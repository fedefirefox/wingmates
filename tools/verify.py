"""Check repository boundaries, derived files and cross-host skill discovery."""
import argparse, json, re, subprocess
from urllib.request import urlopen
from pathlib import Path
from build import outputs, ROOT, SITE, PLUGIN, read

def verify_assets(live):
    import csv
    import asset_index as api
    index = read(SITE/'catalogue/index.json')
    with (SITE/'catalogue/assets.csv').open(encoding='utf8', newline='') as f:
        rows = list(csv.DictReader(f))
    files = {r['download_url']:r for r in rows}
    assert index['parquet_url'] == api.PARQUET and index['query_url'] == api.CAT+'query/'
    assert len(rows) == len((SITE/'catalogue/assets.csv').read_text(encoding='utf8').splitlines()) - 1
    ids = {r['asset_id'] for r in rows}
    for r in rows:
        assert set(r['applies_to'].split('|')) <= ids
        assert r['format'] == r['download_url'].split('.')[-1].upper()
        if r['kind'] == 'texture':
            assert r['texture_map'] and int(r['width_px']) > 0 and int(r['height_px']) > 0
        if r['kind'] == 'lod':
            assert int(r['level']) >= 1 and int(r['triangles']) > 0
        if r['kind'] in ('action','curve','rest') or r['clips']:
            assert r['motion']
    assert {'base','lod','rest','curve','shader'} <= {
        r['kind'] for r in rows if 'black-dragon' in r['applies_to'].split('|')}
    import hashlib
    for r in rows:
        if r['kind'] == 'shader':
            shader = ROOT/'generators'/r['download_url'].split('/')[-1]
            source = shader.read_text(encoding='utf8')
            # Hugging Face preserves the original line endings. Git normalises text on checkout.
            assert r['sha256'] in {hashlib.sha256(source.replace('\n', ending).encode()).hexdigest()
                                   for ending in ('\n', '\r\n')}, shader
    assert len(files) == len(rows) == sum(index['files_by_kind'].values())
    seen = set()
    pages = set()
    for group in index['collections']:
        count = 0
        for page in group['pages']:
            assert page['url'].startswith(api.CAT+'data/')
            path = SITE/page['url'].removeprefix(api.SITE)
            pages.add(path)
            data = read(path)
            assert data['collection'] == group['name'] and 0 < len(data['records']) <= api.PAGE_SIZE
            count += len(data['records'])
            for record in data['records']:
                assert set(record.get('companion_urls', [])) <= files.keys()
                for entry in record['files']:
                    url = entry['download_url']
                    assert url.startswith(api.FILES) and url not in seen, url
                    seen.add(url)
                    row = files[url]
                    assert row['kind'] == entry['kind'] and row['collection'] == group['name']
                    assert row['asset_id'] == record['id'] and row['license'] == record['license'] == api.LICENSE
                    assert int(row['bytes']) == entry['bytes'] and row['sha256'] == entry['sha256']
        assert count == group['records']
    assert pages == set((SITE/'catalogue/data').glob('*.json'))
    assert seen == files.keys()
    if live:
        with urlopen(index['checksums'], timeout=35) as response:
            pairs = [line.decode().strip().split('  ', 1) for line in response]
        expected = {api.FILES+path:digest for digest,path in pairs
                    if not path.startswith(('previews/', 'land-previews/', 'props-previews/', 'workshop-previews/'))
                    and path not in ('catalogue.json', 'textures-index.json', 'metadata.csv')}
        assert files.keys() == expected.keys(), list(files.keys() ^ expected.keys())[:5]
        for url, row in files.items():
            assert expected[url] == row['sha256'], url
        print('Hugging Face file list and SHA-256 values match.')
    print(len(files), 'files across', len(pages), 'agent pages checked')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', help='Game build tag expected in the journal')
    parser.add_argument('--stage', choices=['checkpoint','trial','development','playtest','public'])
    parser.add_argument('--live', action='store_true', help='Verify deployed site against local files')
    args = parser.parse_args()
    if args.stage and not args.build:
        parser.error('--stage requires --build')
    if args.build:
        rows = [r for r in read(ROOT/'editorial/journal.json') if r[0] == args.build]
        if len(rows) != 1:
            parser.error('Expected one journal entry for '+args.build)
        if args.stage and rows[0][1] != args.stage:
            parser.error('Unexpected stage for '+args.build+': '+rows[0][1])
        print('Journal:',args.build,rows[0][1])
    generated=outputs()
    verify_assets(args.live)
    for name, text in generated.items():
        assert (SITE/name).read_text(encoding="utf8")==text, "Run tools/build.py"
    tree=read(SITE/'tree.json')
    historical=re.compile(r"(?i)\b(?:Wings of Alaga[eë]sia|build [0-9]+|the (?:old|older|new|newer) (?:face|head|body|model|style)|in our trial)\b")
    for guide in list((PLUGIN/'skills').rglob('*.md'))+[ROOT/'editorial/tree.json', ROOT/'editorial/tools.json']:
        assert not historical.search(guide.read_text(encoding='utf8')),guide
    for manifest in ('plugin.json','.codex-plugin/plugin.json','.claude-plugin/plugin.json'):
        m=read(PLUGIN/manifest)
        assert m['version']==tree['version'] and m['name']=='wingmates'
    for path in ('.agents/plugins/marketplace.json','.claude-plugin/marketplace.json'):
        market=read(ROOT/path)
        assert market['name']=='wingmates-lab'
        entry=market['plugins'][0]
        src=entry['source']
        if isinstance(src,dict): src=src['path']
        assert entry['name']=='wingmates' and (ROOT/src).resolve()==PLUGIN
        assert entry.get('version',tree['version'])==tree['version']
    pages={(SITE/name).resolve():html for name,html in generated.items() if name.endswith('.html')}
    assert set(pages)=={p.resolve() for p in SITE.rglob('*.html')}, 'Check for stale pages'
    page=generated['index.html']
    hero=page.split('<section class="hero"',1)[1].split('</section>',1)[0]
    for url in ('https://github.com/fedefirefox/wingmates',
                'https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets',
                'catalogue/index.html','catalogue/index.json','catalogue/query/index.html'):
        assert f'href="{url}"' in hero, url
    assert '{{' not in hero and 'CC BY-NC 4.0' in hero
    latest = next(r[0] for r in read(ROOT/'editorial/journal.json') if r[1] == 'public')
    cta = f'Play Build {latest[1:]} free on itch.io'
    for name, html in generated.items():
        if name == 'index.html' or (name.startswith('journal/') and name.endswith('.html')):
            assert cta in html and '{{PUBLIC_BUILD}}' not in html, name
            assert 'Build '+latest[1:]+' · Private playtest' not in html, name
    assert f'Build {latest[1:]} · Public playtest' in page
    tool_ids={Path(t['name']).stem for t in tree['tools']}
    for path, html in pages.items():
        ids=re.findall(r'\sid="([^"]+)"',html)
        assert len(set(ids))==len(ids),(path,[x for x in set(ids) if ids.count(x)>1])
        assert set(re.findall('data-tool="([^"]+)"',html)) <= tool_ids, path
        assert set(re.findall('data-skill="([^"]+)"',html)) <= set(tree['skills']), path
        for url in re.findall(r'\s(?:src|href|poster|data-clip)="([^"]+)"',html):
            if url.startswith('https://'): continue
            name, marker, fragment=url.partition('#')
            name=re.sub(r'\?v=[0-9a-f]{12}$','',name)
            dest=(path.parent/name).resolve() if name else path
            assert dest.is_relative_to(SITE) and dest.is_file(),(path,url)
            if marker:
                assert 'id="'+fragment+'"' in pages[dest],(path,url)
    for _,poster,clip,route,*_ in read(ROOT/'editorial/showcase.json'):
        assert (SITE/'assets/journal'/poster).is_file() and (SITE/'assets/journal'/(clip+'.mp4')).is_file()
        assert 'journal/'+route+'/index.html' in generated
    assert all('skills/'+skill+'/index.html' in generated for skill in tree['skills'])
    print(len(pages),'linked pages checked')
    for path in re.findall(r'\]\(([^)]+)\)',(ROOT/'README.md').read_text(encoding='utf8')):
        if not path.startswith("https://"):
            target, marker, fragment = path.partition('#')
            assert (ROOT/target).exists(),path
            if marker:
                headings = re.findall(r"^#+ (.+)$", (ROOT/target).read_text(encoding='utf8'), re.M)
                assert fragment in {re.sub(r'[^\w -]', '', s.lower()).replace(' ', '-') for s in headings}, path
    for path in (ROOT/'editorial').glob("*.json"):
        for value in re.findall(r'"((?:[^"\\]|\\.)*)"',path.read_text(encoding='utf8')):
            assert not re.search(r'https?://|[<>]|[/\\]Users[/\\]',value),value[:18]
    shots={"city","duel","flight","portrait","sunrise","voice"}
    assert {p.stem for p in (SITE/'assets').glob('*.webp')}==shots
    stills={'saphira','glaedr','shruikan','parry','eragon','arya','durza','water','ceris','library'}
    clips=stills-{'saphira'}|{'flight','turn','bow'}
    plates=stills|{'early-legs','new-legs','early-durza','home','inn','bank','bow'}
    plates.update(f'{view}-{frame}' for view in ('early','revised','full') for frame in (168,175,222))
    gallery={'assets/journal/'+stem+'.webp' for stem in plates}|{'assets/journal/'+stem+'.mp4' for stem in clips}
    studies={'airborne','cathedral','cavern','daylight','dive','expressions','eyes','fire',
             'king','knees','raiders','saddle','tunnels','wingbeat','wingspans'}
    gallery.update('assets/journal/'+name+'.jpg' for name in studies)
    gallery.update('assets/journal/'+name+'.jpg' for name in
                   ('body','claw','plate','door','collar','groom','outfit','smoke','bridge'))
    assert set(re.findall(r'assets/journal/[a-z0-9.-]+',page))==gallery, 'Check journal links'
    assert {p.relative_to(SITE).as_posix() for p in (SITE/'assets/journal').iterdir()}==gallery
    assert 'sunrise.webp' in page and 'In-game capture' in page
    files=subprocess.check_output(['git','ls-files','-z','--cached','--others','--exclude-standard'],cwd=ROOT).decode().split('\0')
    total=0
    for name in filter(None,files):
        path=ROOT/name
        assert path.is_file() and path.resolve()==path and not name.startswith('.qa/'),name
        raw=path.read_bytes()
        total+=len(raw)
        assert len(raw)<750000,name
        if name=='docs/assets/Cinzel.ttf':continue
        if name.startswith('docs/assets/journal/'):
            assert name[5:] in gallery
            if path.suffix=='.mp4':
                assert raw[4:8]==b'ftyp' and b'avc1' in raw and b'vide' in raw
                assert b'soun' not in raw and b'mp4a' not in raw and b'com.apple.quicktime.location' not in raw
            elif path.suffix=='.jpg':
                assert raw.startswith(b'\xff\xd8\xff') and raw.endswith(b'\xff\xd9')
                assert b'Exif' not in raw and b'http://ns.adobe.com' not in raw
            else:
                assert raw[:4]==b'RIFF' and raw[8:12]==b'WEBP'
                assert all(tag not in raw for tag in (b'EXIF',b'XMP '))
            continue
        if path.suffix=='.webp':
            assert name=='docs/assets/'+path.name and path.stem in shots
            assert raw[8:12]==b'WEBP' and all(tag not in raw for tag in (b'EXIF',b'XMP '))
            continue
        assert name in ('docs/catalogue/assets.csv','generators/ember-grain.hlsl','generators/dragon-surface.hlsl','generators/edge-wear.hlsl') or path.suffix.lower() in ('','.json','.css','.md','.py','.js','.html','.svg','.txt','.hpp','.cpp'),name
        text=raw.decode('utf8')
        assert not re.search(r'(?i)(?:\b[a-z]:[\\/](?!/)|file:/{2}|(?:gh[pousr]_|github_pat_)[a-zA-Z0-9_]{20,}|BEGIN [A-Z ]*PRIVATE KEY|[\w.-]+@[\w.-]+\.[a-z]{2,})',text),name
        if path.suffix=='.json': json.loads(text)
    published=set(files)
    models=read(ROOT/'editorial/catalogue.json')
    for part in ('workshop','landforms'):
        models.extend(read(ROOT/'editorial'/(part+'.json')))
    maps=read(ROOT/'editorial/textures-index.json')
    ids=[item['id'] for item in models]+['map-'+key.lower() for key in maps]
    assert len(set(ids))==len(ids) and 'ember' in ids and 'map-wing' in ids
    assert all(re.fullmatch('[a-z0-9-]+',key) for key in ids)
    assert all(item['license']=='CC-BY-NC-4.0' and item['preview']=={'terrain':'land-previews','build':'workshop-previews','piece':'props-previews'}.get(item['id'].split('-')[0],'previews')+'/'+item['id']+'.jpg' for item in models)
    assets=[f for item in models for f in [item,*item['lods'],*item.get('edges',[]),*item.get('actions',[])]]+[f for group in maps.values() for f in group]
    assert len({f.get('file_name') or f.get('file') for f in assets})==len(assets)
    assert sum(len(r.get('edges',[])) for r in models)==223
    assert sum(len(r['lods']) for r in models)==152
    assert sum(len(a['clips']) for r in models for a in r.get('actions',[]))==22
    assert {'EdgeStone','EdgeIron','EdgeWood'} <= maps.keys()
    assert 'generators/edge-wear.hlsl' in published
    trio=[item for item in models if item['id'] in ('blue-dragon','black-dragon','golden-dragon')]
    assert len(trio)==3 and sum('rest' in item for item in trio)==2
    for item in trio:
        assert len(item['lods'])==2 and len(item['clips'])==14 and item['bones']==109
        assert item['shader']=='dragon/dragon-surface.hlsl'
        key=item['id'].removesuffix('-dragon')
        if key!='blue':
            rest=item['rest']
            assert rest['file_name']==f'dragon/{key}-rest.glb' and rest['preview']==f'previews/{key}-rest.jpg'
            assert rest['motion']==f'dragon/{key}-motion.csv'
            assets.append(rest)
    assert {'generators/dragon-surface.hlsl','generators/dragon_maps.py','generators/dragon_rest.py'} <= published
    for item in assets:
        filename=item.get('file_name') or item['file']
        assert re.fullmatch(r'(models|dragon|textures|edging|props|levels|motion|workshop|landforms)/[\w-]+\.(glb|png|jpg)',filename),filename
        assert re.fullmatch('[a-f0-9]{64}',item['sha256']) and item['bytes']>0
    assert {'docs/catalogue/catalogue.js','docs/catalogue/catalogue.css','CATALOGUE.md','generators/README.md',
            'generators/wingbeat.py','generators/materials.py','generators/wing_mask.py','generators/ember-grain.hlsl'}<=published
    guide=(ROOT/'CATALOGUE.md').read_text(encoding='utf8')
    assert set(re.findall(r'catalogue/\?asset=([\w-]+)',guide))==set(ids)
    print(len(models),'models,',len(maps),'texture sets')
    assert {'docs/'+name for name in gallery}<=published
    assert {'docs/journal.js','docs/journal.css'}<=published
    assert {'docs/'+path for path in generated} <= published
    assert {p.relative_to(ROOT).as_posix() for p in (ROOT/'editorial').rglob('*.html')} <= published
    for item in tree['tools']:
        assert item['file'] in published and item['name'] in (ROOT/'TOOLKIT.md').read_text(encoding='utf8'), item
    for p in (PLUGIN/'skills').rglob('*'):
        if p.is_file() and p.suffix in {'.md','.py','.hpp'}:
            assert p.relative_to(ROOT).as_posix() in published,p
    print(len(tree['tools']),'portable tools')
    print(len(files)-1,"files,",total,"bytes,",len(tree["skills"]),"skills,",len(read(ROOT/'editorial/journal.json')),"journal entries")
    if args.live:
        for name in ('llms.txt','catalogue/index.json','catalogue/assets.csv','catalogue/data/dragons-01.json','catalogue/index.html','catalogue/catalogue.js','catalogue/library.js','catalogue/workshop.js','catalogue/landforms.js','catalogue/catalogue.css',
                     'catalogue/query/index.html','catalogue/query/style.css','catalogue/query/search.js',
                     'index.html','content.js','tree.json','app.js','site.css','journal.js','journal.css',
                     'journal/index.html','journal/flight/index.html','journal/workshop/index.html','skills/index.html','skills/flight/index.html','skills/release/index.html'):
            local=(SITE/name).read_bytes().replace(b'\r\n',b'\n')
            with urlopen('https://fedefirefox.github.io/wingmates/'+name,timeout=20) as response:
                deployed=response.read().replace(b'\r\n',b'\n')
            if deployed!=local:
                raise SystemExit('Live site differs: '+name)
        print('Live Pages matches the journal, skill tree, HTML, JavaScript and CSS.')
if __name__=='__main__': main()
