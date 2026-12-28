"""Normalize one editorial manifest for both outputs; keep source frames private."""
import base64
import html
import io
import json
import re
import tempfile
from pathlib import Path

from PIL import Image, ImageChops, ImageStat

from poster import draw_poster


def line(value):
    if not isinstance(value, str) or not value.strip() or not value.isprintable():
        raise ValueError(f"需使用非空单行文本：{value!r}")
    return value.strip()


def normalize(spec, meta):
    title = line(spec["title"])
    if re.search(r'[/\\:*?"<>|]', title) or len(title) > 48:
        raise ValueError("请用简短且适合作为文件名的标题")
    minutes, seconds = divmod(round(meta["duration"]), 60)
    date = spec.get("date", "")
    if date and not re.fullmatch(r"\d{4}\.\d{2}\.\d{2}", date):
        raise ValueError("日期格式为 YYYY.MM.DD，未知请省略")
    groups, frames, paths = [], {}, []
    for index, raw in enumerate(spec["groups"], 1):
        group = {k: line(raw[k]) for k in ("title", "route", "summary")}
        group.update(index=f"{index:02}", items=[])
        for n, name, desc in raw["items"]:
            if type(n) is not int or not 0 <= n < meta["count"] or n in frames:
                raise ValueError(f"帧号越界或重复：{n}")
            frames[n] = f"{len(frames)+1:03}"
            m, s = divmod(n / meta["fps"], 60)
            group["items"].append(dict(frame=n, id=frames[n], name=line(name),
                                       desc=line(desc), group=group["index"], time=f"{int(m):02}:{s:04.1f}"))
        if not group["items"]:
            raise ValueError("不能包含空分组")
        groups.append(group)

    def ref(n):
        if type(n) is not int or n not in frames:
            raise ValueError(f"流程或对照引用了未收录的帧：{n}")
        return frames[n]

    for title_path, steps in spec["paths"]:
        if not 1 <= len(steps) <= 10:
            raise ValueError("每条主路径需 1–10 个节点")
        paths.append([line(title_path), [[ref(n), line(caption)] for n, caption in steps]])
    if not paths or not groups:
        raise ValueError("至少需要一组页面和一条路径")
    for group, raw in zip(groups, spec["groups"]):
        if "compare" in raw:
            head, pair, note = raw["compare"]
            if len(pair) != 2:
                raise ValueError("对照需要两个截图区域")
            crops = [[n, top, ref(n)+"   "+line(text)] for n, top, text in pair]
            group["compare"] = [line(head), crops, line(note)]
    return dict(title=title, date=date, minutes=minutes, seconds=seconds,
                groups=groups, paths=paths), frames


def script_json(value):
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")


def gallery(doc, images, size, source, destination):
    template = (Path(__file__).resolve().parents[1] / "assets/gallery.html").read_text(encoding="utf8")
    w, h = size
    paths = [[name, [int(i) for i, _ in steps], [label for _, label in steps]]
             for name, steps in doc["paths"]]
    values = dict(TITLE=html.escape(doc["title"]), DATE=doc["date"] or "本次",
                  GROUPS=len(doc["groups"]), COUNT=len(images), SOURCE=html.escape(source),
                  WIDTH=w, HEIGHT=h, PREVIEW=round(470*h/w),
                  DURATION=f"{doc['minutes']:02}:{doc['seconds']:02}",
                  DATA=script_json(doc["groups"]), PATHS=script_json(paths))
    # Stream the arrays in business order, even when the recording was non-linear.
    start, end = template.split("%%ASSETS%%")
    def substitute(text):
        return re.sub(r"%%([A-Z]+)%%", lambda match: str(values[match[1]]), text)
    with destination.open("w", encoding="utf8") as out:
        out.write(substitute(start)+"[")
        for group in doc["groups"]:
            for item in group["items"]:
                if item["id"] != "001":
                    out.write(",")
                path = images[item["frame"]]
                with Image.open(path) as img:
                    preview = io.BytesIO()
                    img.resize((470, values["PREVIEW"]), Image.Resampling.LANCZOS).save(
                        preview, "JPEG", quality=88, optimize=True)
                json.dump([base64.b64encode(buf).decode("ascii")
                           for buf in (preview.getvalue(), path.read_bytes())], out)
        out.write("]"+substitute(end))


def check_frames(work, images, groups):
    size = None
    for n, path in images.items():
        with Image.open(path) as im, Image.open(work / f"thumb/{n:06}.jpg") as thumb:
            size = size or im.size
            if size != im.size:
                raise ValueError("录屏分辨率中途变化，请先统一方向和尺寸")
            diff = ImageChops.difference(im.resize(thumb.size), thumb)
            if max(ImageStat.Stat(diff).mean) > 10:
                raise ValueError(f"帧 {n} 与预览不符，请检查视频和采样率")
    for g in groups:
        if "compare" in g:
            for n, top, _ in g["compare"][1]:
                if (type(top) is not int or top < 0 or top+round(size[0]*523/568) > size[1]):
                    raise ValueError(f"帧 {n} 对照区域超界或画面偏宽，请调整 top 或去掉 compare")
    return size


def build(args, meta, extract):
    doc, frames = normalize(json.loads(args.manifest.read_text(encoding="utf8")), meta)
    args.out.mkdir(parents=True, exist_ok=True)
    names = [doc["title"]+suffix for suffix in ("-页面流程.html", "-流程总览.jpg")]
    if any((args.out / name).exists() for name in names):
        raise FileExistsError("同名产物已存在，请使用新输出目录")
    with tempfile.TemporaryDirectory(dir=args.out) as tmp:
        stage = Path(tmp)
        images = extract(meta, frames, stage)
        size = check_frames(args.work, images, doc["groups"])
        draw_poster(doc, images, size, stage / names[1])
        with Image.open(stage / names[1]) as poster:
            poster.verify()
        gallery(doc, images, size, Path(meta["source"]).name, stage / names[0])
        for name in names:
            print((stage / name).rename(args.out / name))
    print(f"{len(doc['groups'])} groups, {len(frames)} screenshots verified")
