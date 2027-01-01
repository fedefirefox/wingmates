"""Generate the public agent index from the same approved records as the website."""
import csv
import io
import json
import re
from collections import Counter, defaultdict

SITE = 'https://fedefirefox.github.io/wingmates/'
CAT = SITE + 'catalogue/'
HUB = 'https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets'
FILES = HUB + '/resolve/main/'
LICENSE = 'CC-BY-NC-4.0'
PAGE_SIZE = 32


def encode(data):
    return json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n'


def generate(models, maps, companions):
    """Keep the starting document small. Each page contains complete records."""
    result = {}
    groups = defaultdict(list)
    seen = set()
    counts = Counter()
    table = io.StringIO()
    writer = csv.writer(table, lineterminator='\n')
    writer.writerow(['asset_id','title','collection','category','kind','level','triangles',
                     'bytes','sha256','license','download_url'])

    def file_entry(owner, item, kind, level=None):
        path = item.get('file_name') or item['file']
        if not re.fullmatch(r'[\w-]+/[\w-]+\.(?:glb|png|jpg|csv|hlsl)', path) or path in seen:
            raise ValueError(path)
        seen.add(path)
        counts[kind] += 1
        url = FILES + path
        writer.writerow([owner['id'], owner['title'], owner['collection'], owner['category'],
                         kind, level, item.get('triangles'), item['bytes'], item['sha256'], LICENSE, url])
        info = {k:item[k] for k in ('bytes','sha256','triangles','metres','materials','clips','fps',
                                     'px','breath','blink') if k in item}
        if level is not None:
            info['level'] = level
        if 'preview' in item:
            info['preview_url'] = FILES + item['preview']
        return dict(kind=kind, download_url=url, **info)

    def record(owner):
        return dict(id=owner['id'], title=owner['title'], category=owner['category'],
                    catalogue_url=CAT+'?asset='+owner['id'], license=LICENSE, files=[])

    shared = {f['file_name']:f for f in companions}
    owners = defaultdict(list)
    for model in sorted(models, key=lambda m:(m['collection'], m['title'], m['id'])):
        row = record(model)
        row.update(surface=model['surface'], rigged=model['rigged'])
        if 'bones' in model:
            row['bones'] = model['bones']
        files = row['files']
        files.append(file_entry(model, model, 'base', 0 if model['lods'] else None))
        for i, lod in enumerate(model['lods'], 1):
            files.append(file_entry(model, lod, 'lod', lod.get('level', i)))
        for overlay in model.get('edges', []):
            files.append(file_entry(model, overlay, 'edge'))
        for action in model.get('actions', []):
            files.append(file_entry(model, action, 'action'))
        if 'rest' in model:
            files.append(file_entry(model, model['rest'], 'rest'))
            owners[model['rest']['motion']].append(model['id'])
        if model.get('shader'):
            owners[model['shader']].append(model['id'])
            owners['dragon/wingbeat.csv'].append(model['id'])
        row['companion_urls'] = [FILES+p for p in sorted(shared) if model['id'] in owners[p]]
        groups[model['collection']].append(row)

    for name, textures in sorted(maps.items()):
        owner = dict(id='map-'+name.lower(), title=name, category='Textures', collection='Texture sets')
        row = record(owner)
        row['files'] = [file_entry(owner, tex, 'texture') for tex in textures]
        groups[owner['collection']].append(row)

    if set(owners) != set(shared):
        raise ValueError('Unmatched dragon companion')
    for path, item in sorted(shared.items()):
        kind = 'shader' if path.endswith('.hlsl') else 'curve'
        owner = dict(id=path.split('/')[-1].split('.')[0], title=path.split('/')[-1],
                     category=kind, collection='Dragon companions')
        groups[owner['collection']].append(dict(id=owner['id'], title=owner['title'], license=LICENSE,
            category=kind, applies_to=owners[path], files=[file_entry(owner, item, kind)]))

    index = dict(version=1, dataset=HUB, catalogue=CAT, license=LICENSE,
        license_url=HUB+'/blob/main/LICENSE.md', units='metres', up='Y',
        checksums=FILES+'SHA256SUMS', csv_url=CAT+'assets.csv',
        files_by_kind=dict(counts), collections=[])
    for name, rows in sorted(groups.items()):
        slug = name.lower().replace(' ', '-')
        group = dict(name=name, records=len(rows), pages=[])
        for start in range(0, len(rows), PAGE_SIZE):
            page = rows[start:start+PAGE_SIZE]
            path = f'catalogue/data/{slug}-{start//PAGE_SIZE+1:02}.json'
            if path in result:
                raise ValueError(path)
            result[path] = encode(dict(collection=name, license=LICENSE, records=page))
            group['pages'].append(dict(first=page[0]['title'], last=page[-1]['title'], url=SITE+path))
        index['collections'].append(group)
    result['catalogue/index.json'] = json.dumps(index, indent=2, ensure_ascii=False)+'\n'
    result['catalogue/assets.csv'] = table.getvalue()
    result['llms.txt'] = f"""# WingMates game assets

> {len(models):,} base models, {len(maps)} texture sets and related files. No JavaScript or account required.

- [Start with the JSON index]({CAT}index.json)
- [All {len(seen):,} files in one CSV]({CAT}assets.csv)
- [Human catalogue]({CAT})
- [Setup and credits](https://github.com/fedefirefox/wingmates/blob/main/CATALOGUE.md)
- [Hugging Face dataset]({HUB})
- [SHA-256 list]({FILES}SHA256SUMS)

Choose a collection by name in collections[]. Follow pages[].url for up to {PAGE_SIZE} records.
Each record has an id and files[]. Select kind=base for a complete model, then download only
the chosen download_url. Verify sha256 against the downloaded bytes. GLBs use metres and Y up.
For full-text searches across collections, filter CSV rows by title, collection, category or asset_id.
Group variants by asset_id. A lod replaces the base. An edge is a fitted overlay. A rest file
is a separate pose. An action pack carries a preview rig. Dragon companions list applies_to IDs.
Use the catalogue_url for a human-readable credit link. Leave preview images out of model counts.

WingMates contributions use [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
Credit WingMates, link the source and license and describe changes. Commercial use requires
separate permission. Original CC0 inputs remain CC0. [Scope and exceptions]({HUB}/blob/main/LICENSE.md).
"""
    return result
