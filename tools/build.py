"""Create the static, offline-capable catalog. Never read game or local tracker files."""
import argparse
import hashlib
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT/'plugins/wingmates'
SITE = ROOT/'docs'

def read(path):
    return json.loads(path.read_text(encoding='utf8'))


def chapters(catalog, visible):
    """Keep one editable article per topic, with static links that work offline."""
    source = ROOT/'editorial'
    latest = next(r[0] for r in read(source/'journal.json') if r[1] == 'public')
    if not re.fullmatch(r'A[0-9]+[a-zA-Z]*', latest):
        raise ValueError('Expected a public build tag')
    public_build = 'Build ' + latest[1:]
    home = (source/'index.html').read_text(encoding='utf8').replace('{{PUBLIC_BUILD}}', public_build)
    groups = read(source/'topics.json')
    topics = [row for _,entries in groups for row in entries]
    routes = [row[1] for row in topics]
    assert len(set(routes)) == len(routes)
    assert {p.stem for p in (source/'journal').glob('*.html')} == {row[0] for row in topics}
    head = home[:home.index('<main id="main">')]
    foot = home[home.index('<footer>'):]
    for anchor in ('top','skills','workflow','toolkit','journal','install'):
        head = head.replace('href="#'+anchor+'"','href="../../index.html#'+anchor+'"')
    head = head.replace('href="assets/', 'href="../../assets/').replace('src="assets/', 'src="../../assets/')
    head = re.sub(r'((?:src|href)=")(site\.css|journal\.css|content\.js|app\.js|journal\.js)"',
                  r'\1../../\2"',head)
    head = re.sub(r'  <link rel="preload" as="image".*\n','',head)
    foot = foot.replace('href="assets/', 'href="../../assets/').replace('src="assets/', 'src="../../assets/')
    web = 'https://fedefirefox.github.io/wingmates/'
    def top(title, summary, image, route):
        page_head = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', head)
        page_head = re.sub(r'(name="description" content=")[^"]+',lambda m:m[1]+summary,page_head)
        canonical = web+route
        for prop,value in [('title',title),('description',summary),('url',canonical),
                           ('image',web+'assets/journal/'+image)]:
            page_head = re.sub(f'property="og:{prop}" content="[^"]+"',
                               f'property="og:{prop}" content="{value}"',page_head)
        return page_head.replace('</head>',f'  <link rel="canonical" href="{canonical}">\n</head>')

    tree = ['<div class="task-tree">']
    feed = []
    outputs = {}
    n = 0
    for group,entries in groups:
        tree.append(f'<details open class="task-group"><summary>{escape(group)}</summary><ul>')
        for key,route,title,image,summary in entries:
            assert re.fullmatch('[a-z-]+', route) and re.fullmatch('[a-z-]+',key)
            source_path = source/'journal'/(key+'.html')
            story = source_path.read_text(encoding='utf8')
            assert f'<article id="{key}"' in story
            assert (SITE/'assets/journal'/image).is_file()
            url = f'journal/{route}/index.html'
            title, summary = escape(title), escape(summary)
            tasks = re.findall(r'<figure data-tab="([^"]+)" id="([^"]+)">', story)
            if key=='study':
                tasks = [('Compare frames','comparison'),('Replay the turn','playback')]
            if key=='combat':
                tasks.insert(0,('Raiders','raiders'))
            if key=='world':
                tasks.append(('Performance','speed'))
            links = []
            for task,anchor in tasks:
                assert f'id="{anchor}"' in story
                links.append(f'<a href="{url}#{anchor}">{escape(task)}</a>')
            tree.append(f'<li><a class="task-main" data-topic="{key}" href="{url}">'
                        f'<img src="assets/journal/{image}" loading="lazy" width="160" height="90" alt="">'
                        f'<span><b>{title}</b><small>{summary}</small></span><i data-i="arrow"></i></a>'
                        f'<div class="task-links">{"".join(links)}</div></li>')
            page_head = top(title+' · Wings of Alagaësia · WingMates', summary, image, f'journal/{route}/')
            story = re.sub(r'<div class="kicker">\d+ &nbsp; / &nbsp; [^<]+</div>',
                           f'<div class="kicker">{n+1:02d} &nbsp; / &nbsp; {title}</div>',story,count=1)
            feed.append(story.replace(f'{title}</div>', f'<a href="{url}">{title} ↗</a></div>',1))
            story = story.replace('="assets/journal/','="../../assets/journal/')
            story = re.sub('href="#(toolkit|install)"',r'href="../../index.html#\1"',story)
            story = story.replace('<h3>', '<h1>', 1).replace('</h3>', '</h1>', 1)
            back = '<a href="../../journal/index.html">← All topics</a>'
            previous = topics[n-1] if n else None
            following = topics[n+1] if n+1<len(topics) else None
            prev = f'<a rel="prev" href="../{previous[1]}/index.html">← {escape(previous[2])}</a>' if previous else back
            nxt = (f'<a rel="next" href="../{following[1]}/index.html">{escape(following[2])} →</a>'
                   if following else '<a href="../index.html#archive">Build archive →</a>')
            all_topics = ''.join(f'<a href="../{item[1]}/index.html">{escape(item[2])}</a>'
                                 for item in topics if item[1]!=route)
            outputs[url] = (page_head+'<main id="main" class="chapter"><div id="journal" class="journal">\n'
                '<div class="wrap"><div class="topic-line">'+back+'<span>Wings of Alagaësia &nbsp; / &nbsp; '
                +escape(group)+'</span><details class="topic-menu"><summary>Jump to</summary><div>'+all_topics+
                '</div></details></div>\n'+story+'<div class="chapter-pager">'+prev+nxt+'</div>\n'
                '<div class="play-foot"><a href="../../journal/index.html">Explore the journal</a>'
                f'<a href="https://fedefirefox96.itch.io/wings-of-alagaesia#download">Play {public_build} free on itch.io ↗</a>'
                '</div></div></div></main>\n'+foot)
            n += 1
        tree.append('</ul></details>')
    tree.append('</div>')
    branch_menu, directory = [], []
    for group in visible['branches']:
        items = ''.join(f'<a href="skills/{sid}/index.html">{escape(label)}</a>'
                        for sid,label,*_ in group['skills'])
        heading = f'<i data-i="{group["icon"]}"></i>{escape(group["title"])}'
        branch_menu.append(f'<details><summary>{heading}</summary><div>{items}</div></details>')
        directory.append(f'<section><h2>{heading}</h2>{items}</section>')
    shelf = ('<main id="main" class="skill-index wrap"><a class="line" href="index.html#journal">← Journal</a>'
             '<h1>WingMates skill tree</h1><a class="btn primary" href="skills/guide/index.html">Start with the team guide →</a>'
             '<div class="skill-directory">'+''.join(directory)+'</div></main>')
    shell = top('AI skill tree · WingMates','Explore all 21 skills and their tests.','body.jpg','skills/')
    outputs['skills/index.html'] = (shell.replace('../../','../')+
        shelf.replace('href="index.html#journal"','href="../journal/index.html"').replace('href="skills/','href="')+
        foot.replace('../../','../'))
    chapters_by_skill = {
        'guide':'workshop','asset-intake':'workshop','blender-export':'workshop','unreal-import':'workshop',
        'materials':'workshop','retarget':'flight','faces-hair':'cast','clothing':'workshop','locomotion':'combat',
        'combat':'combat','voice':'cast','terrain-water':'world','cities':'architecture','tunnels':'architecture',
        'lighting':'cast','effects':'workshop','flight':'flight','controls':'combat','playtest':'study',
        'performance':'world','release':'study'}
    files = catalog['skills']
    nodes = [visible['root']]+[record for g in visible['branches'] for record in g['skills']]
    for sid, label, question, method, test in nodes:
        info = files[sid]
        label, question, method, test = map(escape,(label,question,method,test))
        _, target, subject, cover, _ = next(row for row in topics if row[0]==chapters_by_skill[sid])
        github = catalog['repository']+'/blob/main/'
        src = github+info['file']
        references = ''.join(f'<a class="line" href="{github+ref}">{Path(ref).stem.capitalize().replace("-"," ")} ↗</a>'
                             for ref in info['resources'] if ref.endswith('.md'))
        tools = ''.join(f'<button data-tool="{Path(t["name"]).stem}">{escape(t["name"])}</button>'
                        for t in catalog['tools'] if t['skill']==sid)
        steps = re.findall(r'^\d+\. (.+)$',(ROOT/info['file']).read_text(encoding='utf8'),re.M)
        def prose(s):
            s = re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s)
            return re.sub(r'`([^`]+)`',r'<code>\1</code>',escape(s)).replace('**','')
        sequence = ''.join('<li>'+prose(step)+'</li>' for step in steps)
        toolblock = '<h2>Run a check</h2><div class="recipe">'+tools+'</div>' if tools else ''
        doc = (f'<main class="skill-page wrap" id="main"><div class="topic-line">'
               '<a href="../index.html">← All 21 skills</a><a href="../../journal/index.html">Game journal →</a></div>'
               f'<div class="skill-lead"><div><div class="kicker">{label}</div><h1>{question}</h1><p>{method}</p></div>'
               f'<a href="../../journal/{target}/index.html"><img src="../../assets/journal/{cover}" alt="">'
               f'Open the {escape(subject.lower())} study →</a></div><div class="instruction"><div>'
               f'<h2>Working method</h2><ol>{sequence}</ol></div><aside><h2>What to check</h2><p>{test}</p>'
               f'{toolblock}<div class="skill-files"><a class="line" href="{src}">Read SKILL.md on GitHub ↗</a>'
               f'{references}</div></aside></div></main>')
        outputs[f'skills/{sid}/index.html'] = top(label+' · WingMates',question,cover,f'skills/{sid}/')+doc+foot
    buttons = []
    for i, (label, poster, clip, route, *_) in enumerate(read(source/'showcase.json')):
        assert route in routes and re.fullmatch('[a-z]+',clip)
        buttons.append(f'<button data-reel="{i}" aria-pressed="{str(i==0).lower()}">'
                       f'<img src="assets/journal/{poster}" loading="lazy" alt="">{escape(label)}</button>')
    for marker, content in [('TOPIC TREE',tree),('ALL STORIES',feed),('CLIP BUTTONS',buttons),
                            ('SKILL BRANCHES',['<div class="skill-branches">',*branch_menu,'</div>'])]:
        token = '<!-- '+marker+' -->'
        assert home.count(token)==1
        home = home.replace(token,'\n      '.join(content))
    outputs['player-terms/index.html'] = (source/'player-terms.html').read_text(encoding='utf8')
    outputs['index.html'] = home.replace('</head>',
        '<link rel="alternate" type="application/json" title="WingMates 3D asset index" href="catalogue/index.json">\n</head>')
    # Keep the opening links legible when returning visitors have the previous CSS.
    style = hashlib.sha256((SITE/'site.css').read_bytes()).hexdigest()[:12]
    outputs['index.html'] = outputs['index.html'].replace('href="site.css"', f'href="site.css?v={style}"')
    models = read(source/'catalogue.json')
    maps = read(source/'textures-index.json')
    library = dict(models=models, maps=maps)
    import asset_index
    all_models = list(models)
    for part in ('workshop', 'landforms'):
        extra = read(source/(part+'.json'))
        all_models.extend(extra)
        data = json.dumps(extra,separators=(',',':'),ensure_ascii=False)
        outputs['catalogue/'+part+'.js'] = 'window.library.models.push(...'+data+');\n'
    for key, total in [('SKILLS',len(catalog['skills'])), ('TOOLS',len(catalog['tools'])),
                       ('MODELS',len(all_models)), ('MAPS',len(maps))]:
        outputs['index.html'] = outputs['index.html'].replace('{{'+key+'}}', f'{total:,}')
    outputs.update(asset_index.generate(all_models, maps, read(source/'companions.json')))
    outputs['catalogue/query/index.html'] = (source/'query.html').read_text(encoding='utf8').replace(
        '{{PARQUET}}', asset_index.PARQUET)
    count = f'{len(all_models):,} models and {len(maps)} texture sets'
    outputs['catalogue/index.html'] = (source/'catalogue.html').read_text(encoding='utf8').replace('{{COUNT}}',count)
    outputs['catalogue/library.js'] = 'window.library = '+json.dumps(library,separators=(',',':'),ensure_ascii=False)+';\n'
    # Refresh cached resources whenever the library or its renderer changes.
    for filename in ('library.js','workshop.js','landforms.js','catalogue.js','catalogue.css'):
        key = 'catalogue/'+filename
        body = outputs[key] if key in outputs else (SITE/key).read_text(encoding='utf8')
        version = hashlib.sha256(body.encode('utf8')).hexdigest()[:12]
        outputs['catalogue/index.html'] = outputs['catalogue/index.html'].replace(
            '"'+filename+'"', '"'+filename+'?v='+version+'"')
    # A short URL with game-specific link previews. Keep the original #journal link working.
    start = home.index('<section class="section journal"')
    article = home[start:home.index('<section class="section install"',start)]
    article = re.sub(r'((?:src|href|data-clip|poster)=")(assets/|skills/)',r'\1../\2',article)
    article = article.replace('href="journal/', 'href="')
    article = re.sub(r'href="#(toolkit|install|workflow|skills)"',r'href="../index.html#\1"',article)
    article = article.replace('<h2>WingMates AI skill tree</h2>','<h1>WingMates AI skill tree</h1>')
    intro = top('Wings of Alagaësia · WingMates development journal',
                'Fly over the Beors, cross swords with Brom and see how Claude Code and Codex tested Build 23.',
                'bank.webp','journal/').replace('../../','../')
    intro = intro.replace('href="../index.html#journal"', 'href="#journal"')
    outputs['journal/index.html'] = (intro+'<main id="main">'+article+'</main>\n'+foot.replace('../../','../'))
    return outputs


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
    page=dict(tree=editorial,journal=journal,examples=cases,tools=tree['tools'],version=tree['version'],
              showcase=read(ROOT/'editorial/showcase.json'))
    return {**chapters(tree,editorial),'tree.json':json.dumps(tree,indent=2,ensure_ascii=False)+'\n',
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
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_text(body,encoding="utf8",newline="\n")
