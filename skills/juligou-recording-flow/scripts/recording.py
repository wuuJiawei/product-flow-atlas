"""Local recording review. Frame numbers always refer to the same FFmpeg fps grid."""
import argparse
import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageStat


def ffmpeg(meta, filters, dest):
    subprocess.run([
        "ffmpeg", "-nostdin", "-v", "error", "-y", "-i", meta["source"],
        "-map", "0:v:0", "-an", "-vf", f"fps={meta['fps']}," + filters,
        "-fps_mode", "vfr", "-q:v", "2", "-start_number", "0",
        str(dest / "%06d.jpg")
    ], check=True)


def sheet(work, frames, path, width, columns, fps):
    with Image.open(work / "thumb/000000.jpg") as first:
        height = round(first.height * width / first.width)
    canvas = Image.new("RGB", ((width + 5) * columns,
                         (height + 24) * ((len(frames)+columns-1)//columns)), "#24242b")
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.load_default(size=14)
    for j, n in enumerate(frames):
        x, y = j % columns * (width + 5), j // columns * (height + 24)
        with Image.open(work / f"thumb/{n:06}.jpg") as im:
            canvas.paste(im.resize((width, height)), (x, y+23))
        draw.text((x+2, y+2), f"{n}   {n/fps:.2f}s", font=font, fill="white")
    canvas.save(path, quality=90)


def brief_states(work, count, fps):
    """Suggest extra frames between whole-second samples, including header-only changes."""
    start = 0
    previous = None
    for n in range(count+1):
        if n < count:
            with Image.open(work / f"thumb/{n:06}.jpg") as image:
                current = image.convert("L").resize((96, 192))
            if previous is None:
                previous = current
                continue
            diff = ImageChops.difference(current, previous)
            previous = current
            if max(ImageStat.Stat(diff.crop(box)).mean[0]
                   for box in [(0, 10, 96, 192), (0, 10, 96, 29)]) < 3:
                continue
        if n-start >= 2 and (start+fps-1)//fps*fps >= n:
            yield (start+n)//2
        start = n


def scan(args):
    work = args.work
    video = args.video.resolve(strict=True)
    if not 1 <= args.fps <= 60:
        raise ValueError("fps 需要在 1 到 60 之间")
    probe = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,duration:format=duration", "-of", "json", str(video)
    ]))
    stream = probe["streams"][0]
    meta = dict(source=str(video), fps=args.fps, size=video.stat().st_size,
                mtime=video.stat().st_mtime_ns,
                duration=float(stream.get("duration") or probe["format"]["duration"]))
    thumb = work / "thumb"
    thumb.mkdir(parents=True, exist_ok=False)
    ffmpeg(meta, "scale=240:-2:flags=area", thumb)
    count = len(list(thumb.glob("*.jpg")))
    if not count:
        raise ValueError("没有可用的采样帧，请提高 fps")
    meta["count"] = count
    (work / "meta.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    frames = list(range(0, count, args.fps))
    if frames[-1] != count-1:
        frames.append(count-1)
    for i in range(0, len(frames), 50):
        sheet(work, frames[i:i+50], work / f"overview-{i:05}.jpg", 135, 10, args.fps)
    extra = list(brief_states(work, count, args.fps))
    for i in range(0, len(extra), 50):
        sheet(work, extra[i:i+50], work / f"brief-{i:05}.jpg", 135, 10, args.fps)
    print(f"{stream['width']} × {stream['height']}, {meta['duration']:.3f}s, "
          f"{count} frames at {args.fps} fps, {work}")


def extract(meta, frames, dest):
    """One decode, sorted samples. Group terms to avoid FFmpeg expression depth limits."""
    video = Path(meta["source"]).stat()
    if (video.st_size, video.st_mtime_ns) != (meta["size"], meta["mtime"]):
        raise ValueError("源文件有变化，请重新扫描")
    ids = sorted(frames)
    terms = ["(" + "+".join(f"eq(n,{n})" for n in ids[i:i+25]) + ")"
             for i in range(0, len(ids), 25)]
    ffmpeg(meta, "select='" + "+".join(terms) + "'", dest)
    files = sorted(dest.glob("*.jpg"))
    if len(files) != len(ids):
        raise ValueError("原图数量与选帧清单不一致")
    return dict(zip(ids, files))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan")
    s.add_argument("video", type=Path)
    s.add_argument("--fps", type=int, default=6)
    d = sub.add_parser("detail")
    d.add_argument("frames", type=int, nargs="+")
    b = sub.add_parser("build")
    b.add_argument("manifest", type=Path)
    b.add_argument("--out", type=Path, required=True)
    for cmd in (s, d, b):
        cmd.add_argument("--work", type=Path, required=True)
    args = cli.parse_args()
    if args.cmd == "scan":
        return scan(args)
    meta = json.loads((args.work / "meta.json").read_text(encoding="utf-8"))
    if args.cmd == "detail":
        for i in range(0, len(args.frames), 24):
            path = args.work / f"detail-{args.frames[i]:06}.jpg"
            sheet(args.work, args.frames[i:i+24], path, 240, 6, meta["fps"])
            print(path)
    else:
        from render import build
        build(args, meta, extract)


if __name__ == "__main__":
    main()
