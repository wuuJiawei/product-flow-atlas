"""Fixed visual grid. Only the number of bands and source aspect ratio change."""
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BG, INK, SUB, RED, WHITE, LINE = "#eeefed", "#192024", "#505960", "#da2144", "#ffffff", "#dadfe1"
TILE, GAP, PAD, SPACE, MARGIN = 412, 28, 38, 36, 84
PANEL = 4*TILE + 3*GAP + 2*PAD
WIDTH = 2*MARGIN + 3*PANEL + 2*SPACE
BASE = 258
FILTER = Image.Resampling.LANCZOS


@lru_cache(None)
def font(size, bold=False):
    for path, index in [
        ("/System/Library/Fonts/Hiragino Sans GB.ttc", 2 if bold else 0),
        (f"/usr/share/fonts/opentype/noto/NotoSansCJK-{'Bold' if bold else 'Regular'}.ttc", 2),
        ("C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc", 0),
    ]:
        if Path(path).is_file():
            return ImageFont.truetype(path, size, index=index)
    raise ValueError("缺少中文字体，请安装 Noto Sans CJK（Linux fonts-noto-cjk）")


def draw_poster(doc, images, size, destination):
    groups, paths = doc["groups"], doc["paths"][:2]
    h = round(TILE * size[1] / size[0])
    row = h + 172
    header = 736 if len(paths) == 2 else 598
    bands = [groups[i:i+3] for i in range(0, len(groups), 3)]

    def rows(group):
        slots = len(group["items"])
        if group.get("compare"):
            slots += 3 if slots % 4 == 1 else 4
        return (slots + 3) // 4

    # Leave enough room for the two full-width crops on shorter phone screens.
    detail_height = max(row, 1068)
    def panel_height(g):
        extra = detail_height - row if g.get("compare") else 0
        return BASE + row * rows(g) + extra

    heights = [max(map(panel_height, band)) for band in bands]
    height = header + sum(heights) + SPACE * len(bands) + 112
    if height > 65500:
        raise ValueError("超出 JPEG 单边限制，先合并重复状态，勿截断录屏")
    canvas = Image.new("RGB", (WIDTH, height), BG)
    draw = ImageDraw.Draw(canvas)

    def label(x, y, s, sz, color=INK, bold=False, limit=9999, anchor="lm"):
        while font(sz, bold).getlength(s) > limit:
            sz -= 1
            if sz < 18:
                raise ValueError(f"文字过长，请精简：{s}")
        draw.text((x, y), s, font=font(sz, bold), fill=color, anchor=anchor)

    def box(x, y, width, height, color, radius=0):
        draw.rounded_rectangle((x, y, x+width, y+height), radius, fill=color)

    def wrap(x, y, text, sz, limit, leading, bottom):
        line = ""
        for c in text:
            if font(sz).getlength(line+c) > limit:
                label(x, y, line, sz, SUB)
                y += leading
                line = ""
            line += c
        if y >= bottom:
            raise ValueError(f"说明过长，请精简：{text}")
        label(x, y, line, sz, SUB)

    box(0, 0, WIDTH, header-42, WHITE)
    box(MARGIN, 75, 26, 132, RED, 8)
    label(MARGIN+75, 134, doc["title"], 116, INK, True, 955)
    label(MARGIN+1070, 155, "页面与操作流程", 68, SUB)
    right = WIDTH-MARGIN
    stats = f"{len(groups)} 组流程    /    {len(images)} 张截图    /    {doc['minutes']:02} 分 {doc['seconds']:02} 秒"
    label(right, 118, stats, 53, INK, True, anchor="rm")
    date = doc.get("date", "")
    stamp = f"录屏日期  {date}      ·      " if date else ""
    label(right, 204, stamp+"编号与 HTML 一致      ·      时间标记为视频位置", 35, SUB, anchor="rm")
    label(MARGIN, 284, "按业务分组，组内从左到右阅读。并列入口和不同状态分别保留，重复返回合并展示。", 39, SUB)
    for i, (name, nodes) in enumerate(paths):
        y = 370 + i*138
        box(MARGIN, y, 462, 91, INK, 16)
        label(MARGIN+231, y+44, name, 39, WHITE, True, 430, "mm")
        x = MARGIN+550
        unit = (WIDTH-2*MARGIN-550)//len(nodes)
        for j, (num, text) in enumerate(nodes):
            label(x, y+44, num, 38, RED, True)
            label(x+116, y+44, text, 38, INK, True, unit-242)
            if j < len(nodes)-1:
                end = x+unit-59
                draw.line((end-70, y+46, end, y+46), RED, 5)
                draw.line((end-18, y+30, end, y+46, end-18, y+62), RED, 5)
            x += unit

    def tile(item, x, y):
        label(x, y+26, item["id"], 27, RED, True)
        label(x+66, y+26, item["name"], 28, INK, True, TILE-195)
        label(x+TILE, y+26, item["time"], 22, SUB, limit=126, anchor="rm")
        with Image.open(images[item["frame"]]) as im:
            canvas.paste(im.resize((TILE, h), FILTER), (x, y+62))
        draw.rectangle((x-1, y+61, x+TILE, y+62+h), outline=LINE, width=2)
        desc = item["desc"]
        limit = int(TILE*.78) if font(23).getlength(desc) > TILE else TILE
        wrap(x, y+h+98, desc, 23, limit, 34, y+row-10)

    def compare(x, y, data):
        title, pair, note = data
        wide = 3*TILE+2*GAP
        box(x, y+5, wide, detail_height-42, "#f6f6f4", 18)
        label(x+44, y+84, title, 47, INK, True, wide-88)
        for j, (frame, top, text) in enumerate(pair):
            xx = x+44+j*614
            label(xx, y+198, text, 32, RED, True, 563)
            with Image.open(images[frame]) as im:
                crop = im.crop((0, top, im.width, top+round(im.width*523/568)))
                canvas.paste(crop.resize((568, 523), FILTER), (xx, y+250))
        wrap(x+44, y+869, note, 34, wide-105, 58, y+detail_height-66)

    y = header
    for band, ph in zip(bands, heights):
        for col, g in enumerate(band):
            x = MARGIN+col*(PANEL+SPACE)
            box(x, y, PANEL, ph, WHITE, 26)
            x += PAD
            box(x, y+36, 104, 76, RED, 15)
            label(x+52, y+71, g["index"], 43, WHITE, True, 99, "mm")
            label(x+136, y+71, g["title"], 51, INK, True, PANEL-400)
            label(x+PANEL-2*PAD, y+78, f"{len(g['items'])} 张", 29, SUB, anchor="rm")
            label(x, y+157, g["route"], 33, RED, True, PANEL-2*PAD)
            label(x, y+212, g["summary"], 27, SUB, False, PANEL-2*PAD)
            draw.line((x, y+245, x+PANEL-2*PAD, y+245), LINE, 2)
            for j, item in enumerate(g["items"]):
                tile(item, x+j%4*(TILE+GAP), y+BASE+j//4*row)
            if g.get("compare"):
                offset = TILE+GAP if len(g["items"]) % 4 == 1 else (TILE+GAP)//2
                compare(x+offset, y+BASE+(rows(g)-1)*row, g["compare"])
        y += ph+SPACE
    label(MARGIN, height-68, "范围仅限本次录屏出现的页面、弹窗和关键状态。未展示的步骤及操作结果不作推断。", 32, SUB)
    label(right, height-68, doc["title"]+("    /    "+date if date else ""), 32, INK, True, 2200, "rm")
    canvas.save(destination, quality=93, subsampling=0)
    print(f"{WIDTH} × {height} px")
