"""Regenerate the offline directory and README tables from the recording-flow albums."""
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = 'https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main'
START, END = '<!-- catalog -->', '<!-- /catalog -->'


def slug(item):
    value = item['id']
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', value):
        raise ValueError(f'Invalid directory name: {value}')
    return value


def metadata(folder):
    for name in ('index.html', 'preview.jpg', 'overview.jpg'):
        if not (folder / name).is_file():
            raise FileNotFoundError(folder / name)
    # The HTML holds a large image array before the gallery metadata.
    with (folder / 'index.html').open('rb') as f:
        header = f.read(16000).decode('utf-8', errors='ignore')
        f.seek(max(0, f.seek(0, 2) - 1024 * 1024))
        tail = f.read().decode('utf-8', errors='ignore')
    date = re.search(r'<footer>([^<　 ]+)', header)[1]
    def field(name):
        match = re.search(r'\bconst ' + name + r'\s*=\s*', tail)
        if not match:
            raise ValueError(f'Missing {name} in {folder}')
        return json.JSONDecoder().raw_decode(tail, match.end())[0]
    groups = field('groups')
    return date, groups, field('paths')


def stats(folder):
    date, groups, paths = metadata(folder)
    return escape(date), len(groups), sum(len(g['items']) for g in groups), len(paths)


def update(name, content):
    file = ROOT / name
    prefix, rest = file.read_text(encoding='utf-8').split(START)
    _, suffix = rest.split(END)
    file.write_text(prefix + START + '\n' + content + '\n' + END + suffix, encoding='utf-8')


def build():
    products = json.loads((ROOT / 'catalog.json').read_text(encoding='utf-8'))
    sections, tables, seen = [], [], set()
    groups = shots = paths = 0
    for product in products:
        title = escape(product['name'])
        cards, rows, links = [], [], []
        for number, module in enumerate(product['modules'], 1):
            folder = f"products/{slug(product)}/{slug(module)}"
            if folder in seen:
                raise ValueError(f'Duplicate album: {folder}')
            seen.add(folder)
            date, g, n, p = stats(ROOT / folder)
            groups += g
            shots += n
            paths += p
            counts = f'{g} 组 · {n} 张 · {p} 条路径'
            label = escape(module['name'])
            description = escape(module['description'])
            cards.append(f"""<article>
<a class="thumb" href="{folder}/index.html"><img src="{folder}/preview.jpg" alt="{label}图册"></a>
<div><small>{number:02}　/　{date}</small><h3><a href="{folder}/index.html">{label}</a></h3>
<p>{description}</p><span>{counts}</span>
<nav><a href="{folder}/index.html">浏览图册 ↗</a><a href="{folder}/overview.jpg">高清总览</a></nav></div></article>""")
            links.append(f'<a href="{folder}"><img width="15%" alt="{label}" src="{folder}/preview.jpg"></a>')
            rows.append(f'| {label} | {counts} | [{slug(module)}.html]({RAW}/{folder}/index.html) | [总览 JPG]({RAW}/{folder}/overview.jpg) |')
        sections.append(f'<section><h2>{title}</h2><div class="grid">' + '\n'.join(cards) + '</div></section>')
        tables.append(f'## {title}\n\n<p>' + ''.join(links) + '</p>\n\n| 图册 | 内容 | 离线 HTML | 单张总览 |\n| --- | --- | --- | --- |\n' + '\n'.join(rows))
    summary = f'{len(products)} 个产品 · {len(seen)} 套图册 · {groups} 组流程 · {shots} 张截图 · {paths} 条操作路径'
    update('README.md', '**' + summary + '**\n\n' + '\n\n'.join(tables))
    update('index.html', f'<header><h1>产品流程图册</h1><p>{summary}</p></header>\n<main>' + '\n'.join(sections) + '</main>')
    print(summary)


if __name__ == '__main__':
    build()
