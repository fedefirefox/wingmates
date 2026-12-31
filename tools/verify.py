"""Check repository boundaries, derived files and cross-host skill discovery."""
import json, re, subprocess
from pathlib import Path
from build import outputs, ROOT, SITE, PLUGIN, read

def main():
    for name, text in outputs().items():
        assert (SITE/name).read_text(encoding="utf8")==text, "Run tools/build.py"
    tree=read(SITE/'tree.json')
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
    page=(SITE/'index.html').read_text(encoding='utf8')
    for url in re.findall(r'(?:src|href)="([^"]+)"',page):
        if url.startswith('#'): assert 'id="'+url[1:]+'"' in page,url
        elif not url.startswith('https://'): assert (SITE/url).is_file(),url
    for path in re.findall(r'\]\(([^)]+)\)',(ROOT/'README.md').read_text(encoding='utf8')):
        if not path.startswith("https://"): assert (ROOT/path).exists(),path
    for path in (ROOT/'editorial').glob("*.json"):
        for value in re.findall(r'"((?:[^"\\]|\\.)*)"',path.read_text(encoding='utf8')):
            assert not re.search(r'https?://|[<>]|[/\\]Users[/\\]',value),value[:18]
    shots={"city","duel","flight","portrait","sunrise","voice"}
    assert {p.stem for p in (SITE/'assets').glob('*.webp')}==shots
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
        if path.suffix=='.webp':
            assert name=='docs/assets/'+path.name and path.stem in shots
            assert raw[8:12]==b'WEBP' and all(tag not in raw for tag in (b'EXIF',b'XMP '))
            continue
        assert path.suffix.lower() in ('','.json','.css','.md','.py','.js','.html','.svg','.txt'),name
        text=raw.decode('utf8')
        assert not re.search(r'(?i)(?:\b[a-z]:[\\/](?!/)|file:/{2}|(?:gh[pousr]_|github_pat_)[a-zA-Z0-9_]{20,}|BEGIN [A-Z ]*PRIVATE KEY|[\w.-]+@[\w.-]+\.[a-z]{2,})',text),name
        if path.suffix=='.json': json.loads(text)
    print(len(files)-1,"files,",total,"bytes,",len(tree["skills"]),"skills,",len(read(ROOT/'editorial/journal.json')),"journal entries")
if __name__=='__main__': main()
