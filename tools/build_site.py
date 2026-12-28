"""Build VitePress pages and loadable JPEGs from the public offline albums."""
import base64
import json
import shutil
from build_catalog import ROOT, metadata, slug

SITE = ROOT / 'site'
SCREENS = SITE / 'public' / 'screens'
PAGES = SITE / 'flows'


def album(product, module):
    key = f'{slug(product)}/{slug(module)}'
    folder = ROOT / 'products' / key
    date, groups, paths = metadata(folder)
    items = [item for group in groups for item in group['items']]
    ids = {int(item['id']) for item in items}
    covers = module.get('cover', [1, (len(items)+1)//2, len(items)])
    if len(covers) != 3 or not ids.issuperset(covers):
        raise ValueError(f'Invalid cover in {key}')
    for title, steps, labels in paths:
        if not steps or len(steps) != len(labels) or not ids.issuperset(steps):
            raise ValueError(f'Invalid path in {key}: {title}')

    html = (folder / 'index.html').read_text(encoding='utf-8')
    start = html.index('id="assets">') + len('id="assets">')
    assets, _ = json.JSONDecoder().raw_decode(html, start)
    if len(items) != len(assets) or ids != set(range(1, len(assets)+1)):
        raise ValueError(f'Screenshot numbering mismatch in {key}')
    images = SCREENS / key
    images.mkdir(parents=True)
    for number, pair in enumerate(assets, 1):
        preview, full = pair
        for suffix, data in [('', preview), ('-full', full)]:
            jpeg = base64.b64decode(data, validate=True)
            if not jpeg.startswith(b'\xff\xd8'):
                raise ValueError(f'Expected JPEG in {key}, screenshot {number}')
            (images / f'{number}{suffix}.jpg').write_bytes(jpeg)

    page = PAGES / key
    page.mkdir(parents=True)
    title = product['name'] + ' · ' + module['name']
    fields = dict(title=title, description=module['description'], album=key)
    (page / 'index.md').write_text('---\n' + json.dumps(fields, ensure_ascii=False) + '\n---\n', encoding='utf8')
    print(key, date, len(items), 'screens')
    return dict(key=key, name=module['name'], description=module['description'],
                cover=covers, date=date, groups=groups, paths=paths, count=len(items))


def build():
    products = json.loads((ROOT / 'catalog.json').read_text(encoding='utf8'))
    for generated in [SCREENS, PAGES]:
        if generated.exists():
            shutil.rmtree(generated)
    for product in products:
        product['modules'] = [album(product, m) for m in product['modules']]
    (SITE / '.vitepress/theme/catalog.generated.json').write_text(
        json.dumps(products, ensure_ascii=False), encoding='utf8')


if __name__ == '__main__':
    build()
