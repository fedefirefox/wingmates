"""Create the static, offline-capable catalog. Never read game or local tracker files."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT/'plugins/wingmates'
SITE = ROOT/'docs'

def read(path):
    return json.loads(path.read_text(encoding='utf8'))

def outputs():
    editorial=read(ROOT/'editorial/tree.json')
    journal=read(ROOT/'editorial/journal.json')
    groups=editorial['branches']
    skills={}
    nodes=[editorial['root']]+[s for g in groups for s in g['skills']]
    for sid,title,question,story,test in nodes:
        assert re.fullmatch('[a-z-]+',sid) and sid not in skills
        file=PLUGIN/'skills'/sid/'SKILL.md'
        raw=file.read_text(encoding="utf8")
        header=re.match(r'^---\nname: ([a-z-]+)\ndescription: (".+")\n---\n',raw)
        assert header and header[1]==sid and len(raw.split())<250, sid
        refs=[]
        for link in re.findall(r'\]\(([^)]+)\)',raw):
            ref=(file.parent/link).resolve()
            assert ref.is_relative_to(file.parent) and ref.is_file()
            refs.append(ref.relative_to(ROOT).as_posix())
        skills[sid]={"name":sid,"title":title,"description":json.loads(header[2]),
                     "file":file.relative_to(ROOT).as_posix(),"resources":refs}
    assert set(skills)=={p.parent.name for p in (PLUGIN/'skills').glob('*/SKILL.md')}
    assert len(journal)==len(set(row[0] for row in journal))
    assert all(len(row)==6 and row[1] in ('checkpoint','development','playtest','public','trial') for row in journal)
    tree=dict(version=read(PLUGIN/'plugin.json')['version'],repository='https://github.com/fedefirefox/wingmates',
              root=nodes[0][0],branches=[dict(title=g['title'],skills=[s[0] for s in g['skills']]) for g in groups],skills=skills)
    cases=read(ROOT/'editorial/examples.json')
    for sid, example in cases.items():
        assert sid in skills and (SITE/'assets'/example['image']).is_file()
        assert re.fullmatch(r'[a-z]+\.webp',example['image'])
    tree['tools']=[]
    indexed=set()
    for sid, name, host, title, problem, usage, check in read(ROOT/'editorial/tools.json'):
        source=f'plugins/wingmates/skills/{sid}/scripts/{name}'
        assert source in skills[sid]['resources'] and source not in indexed, source
        indexed.add(source)
        tree['tools'].append(dict(skill=sid,name=name,host=host,title=title,problem=problem,
                                  usage=usage,check=check,file=source))
    scripts={p.relative_to(ROOT).as_posix() for p in (PLUGIN/'skills').glob('*/scripts/*')
             if p.is_file() and p.suffix in {'.py','.hpp'}}
    assert indexed==scripts, indexed^scripts
    page=dict(tree=editorial,journal=journal,examples=cases,tools=tree['tools'],version=tree['version'])
    return {'tree.json':json.dumps(tree,indent=2,ensure_ascii=False)+'\n',
            'content.js':'window.wingmates = '+json.dumps(page,separators=(',',':'),ensure_ascii=False)+';\n'}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    for name,body in outputs().items():
        p=SITE/name
        if args.check:
            if p.read_text(encoding="utf8")!=body:
                raise SystemExit("Stale file: "+name)
        else:
            p.write_text(body,encoding="utf8",newline="\n")
