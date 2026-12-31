"""Optional local WingMates board for one shared checkout. Python 3.10+, no network."""
import argparse, datetime, hashlib, html, json, os, re, shutil, sqlite3, sys
from pathlib import Path, PurePosixPath

ROOT = Path.cwd().resolve()
HOME = ROOT / ".wingmates"
DB = HOME / "events.sqlite"
LABELS = ["planned", "written", "built", "tested", "released"]
KINDS = ("question", "reply", "finding", "review", "handoff", "decision")

def require(ok, message):
    if not ok:
        raise ValueError(message)

def ident(value):
    require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,47}", value), "Use simple IDs")
    return value

def rel(value):
    if value == "@build":
        return value
    value = value.replace("\\", "/")
    require(value and ":" not in value and not value.startswith("/") and ".." not in value.split("/"), "Use a relative project path")
    path = (ROOT / value).resolve()
    require(path != ROOT and path.is_relative_to(ROOT), "Outside the project")
    return path.relative_to(ROOT).as_posix()

def overlaps(x, y):
    a, b = (PurePosixPath(v.casefold()) for v in (x, y))
    return a == b or a in b.parents or b in a.parents

def proof(value):
    path = rel(value)
    require((ROOT/path).is_file() and (ROOT/path).stat().st_size, "Use a nonempty project evidence file")
    h = hashlib.sha256()
    with (ROOT/path).open("rb") as file:
        for data in iter(lambda: file.read(1048576), b""):
            h.update(data)
    return {"file": path, "sha256": h.hexdigest()}

def put(name, text):
    path = HOME/name
    require(not path.is_symlink(), "Refusing linked output")
    temp = path.with_suffix(path.suffix + "." + str(os.getpid()) + ".tmp")
    with temp.open("x", encoding="utf8", newline="\n") as f:
        f.write(text)
    temp.replace(path)

def display(row):
    return f"{row['n']:04} {row['at']} · {row['who']} · {row['kind']} · {row['key']} · {row['note']}"

def replay(entries):
    tasks, claims, shipped = {}, {}, set()
    for e in entries:
        key, kind = e["key"], e["kind"]
        if kind == "want":
            tasks[key] = dict(e, stage=0, owner=e["who"])
        elif kind == "claim":
            claims[key] = e
            tasks[key]["owner"] = e["who"]
        elif kind == "defer":
            tasks[key]["tag"] = e["tag"]
            tasks[key]["stage"] = 0
            tasks[key].pop("evidence",None)
            tasks[key].pop("result",None)
        elif kind == "release":
            del claims[key]
        elif kind in ("stage", "reopen"):
            tasks[key].update(stage=e["stage"], evidence=e["evidence"], result=e["note"])
        elif kind == "ship":
            shipped.add(key)
            for k in e["included"]:
                tasks[k]["stage"] = 4
    return tasks, claims, shipped

def change(a, events):
    tasks, claims, shipped = replay(events)
    op, key, who = a.cmd, ident(a.key), ident(a.who)
    data = dict(n=len(events)+1, at=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                kind=op, key=key, who=who, note=" ".join(a.note.split()))
    require(data["note"], "Supply an outcome or request")
    if op == "want":
        require(key not in tasks and a.tag not in shipped, "Duplicate task or frozen build")
        require(a.check.strip(), "Specify a test")
        data.update(tag=ident(a.tag), priority=a.priority, check=" ".join(a.check.split()))
    elif op == "post":
        data["kind"] = a.kind
    elif op == "ship":
        selected = {k:t for k,t in tasks.items() if t["tag"] == key}
        require(selected and key not in shipped and a.approved, "Need existing build and explicit approval")
        require(not any(t["priority"] == "P0" and t["stage"] < 3 for t in selected.values()), "P0 still open")
        require(not any(k in claims or v["stage"] < 3 for k,v in selected.items()), "Finish or explicitly defer open work before freezing")
        require(not any("@build" in t["paths"] for t in claims.values()), "Build slot occupied")
        for t in selected.values():
            require(proof(t["evidence"]["file"]) == t["evidence"], "Test evidence changed")
        data.update(included=list(selected), evidence=proof(a.manifest))
    else:
        require(key in tasks and tasks[key]["stage"] < 4, "Use an open ticket. File a new regression for frozen builds")
        if op == "claim":
            require(key not in claims or claims[key]["who"] == who, "Ticket already claimed")
            paths = list(dict.fromkeys([rel(p) for p in a.paths]))
            for k,v in claims.items():
                if k != key and any(overlaps(p,q) for p in paths for q in v["paths"]):
                    raise ValueError(f"Conflict with {v['who']} on {k}")
            data.update(paths=paths, note=", ".join(paths))
        else:
            require(key in claims and claims[key]["who"] == who, "Only the current claimant can do this")
            if op in ("stage", "reopen"):
                level = LABELS.index(a.level)
                old = tasks[key]["stage"]
                require((op == "stage" and level == old+1) or (op=="reopen" and level < old), "Invalid transition")
                data.update(stage=level, evidence=proof(a.file))
                data["note"] = a.level + " · " + data["note"]
            elif op == "defer":
                require(a.tag not in shipped and a.tag != tasks[key]["tag"] and a.approved, "Confirm a new open target with the owner")
                data.update(tag=ident(a.tag), note="Deferred to "+a.tag+" · "+data["note"])
    return data

def render(events):
    tasks, claims, shipped = replay(events)
    esc = html.escape
    def md(s):
        return esc(str(s)).replace("|", "&#124;").replace("[", "&#91;").replace("!", "&#33;")
    lines = ["# Private project tracker", "", "| ID | Build | Priority | Owner | Work | Check | Stage | Last proof |",
             "|---|---|---|---|---|---|---|---|"]
    cards = []
    for k,t in tasks.items():
        state = LABELS[t["stage"]]
        evidence = t.get("evidence",{}).get("file","")
        fields = (k,t["tag"],t["priority"],t["owner"],t["note"],t["check"],state,evidence)
        lines.append("| "+" | ".join(map(md,fields))+" |")
        cards.append(f"<article><small>{esc(t['tag'])} / {k} / {t['priority']} / {t['owner']}</small>"
                     f"<h2>{esc(t['note'])}</h2><progress max='4' value='{t['stage']}'></progress> {state}"
                     f"<p>Check · {esc(t['check'])}</p><p>{esc(t.get('result',''))} {esc(evidence)}</p></article>")
    put("TASKS.md","\n".join(lines)+"\n")
    put("BOARD.md","# Private events\n\n"+"\n\n".join(md(display(e)) for e in events)+"\n")
    put("index.html","<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width, initial-scale=1'>"
        "<title>WingMates · private tracker</title><style>body{font:16px/1.6 system-ui;background:#092020;color:#f6efd9;max-width:62rem;margin:auto;padding:5%;overflow-wrap:anywhere}article{border-top:1px solid #627875;padding:1.3rem 0}h2{font:23px Georgia}small,progress{color:#e7c780;accent-color:#e7c780}</style>"
        "<h1>Private build tracker</h1>"+"".join(cards))
    for e in events:
        if e["kind"] == "ship":
            name = "build-"+e["key"]+".json"
            if not (HOME/name).exists():
                snapshot = replay(events[:e["n"]])[0]
                put(name,json.dumps(dict(release=e,tasks=[snapshot[k] for k in e["included"]]),indent=2))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    sub.add_parser("read").add_argument("--since", type=int, default=0)
    sub.add_parser("refresh")
    for cmd in ("want","claim","post","stage","reopen","release","defer","ship"):
        q=sub.add_parser(cmd)
        q.add_argument("who")
        q.add_argument("key",help="ticket ID, or build tag for ship")
        if cmd in ("want","defer"): q.add_argument("tag")
        if cmd=="want": q.add_argument("priority",choices=("P0","P1","P2","P3"))
        if cmd=="post": q.add_argument("kind",choices=KINDS)
        if cmd=="claim":
            q.add_argument("paths",nargs="+")
            q.set_defaults(note="claim")
        else:
            if cmd in ("stage","reopen"):
                q.add_argument("level",choices=LABELS[:4])
                q.add_argument("file")
            if cmd=="ship": q.add_argument("manifest")
            if cmd in ("ship","defer"): q.add_argument("--approved",action="store_true")
            q.add_argument("note")
            if cmd=="want": q.add_argument("check")
    a=p.parse_args()
    require(HOME.resolve()==HOME and not DB.is_symlink(), "Refusing linked board")
    if a.cmd=="init":
        # Windows 3.13+ treats 0700 as a restricted ACL which can exclude a second agent.
        HOME.mkdir(mode=0o777 if os.name == "nt" else 0o700)
        put(".gitignore","*\n")
        shutil.copyfile(__file__,HOME/"wm.py")
    else: require(DB.is_file(),"Run init in the project root first")
    with sqlite3.connect(DB, isolation_level=None, timeout=10) as conn:
        conn.execute("BEGIN IMMEDIATE")
        conn.execute("CREATE TABLE IF NOT EXISTS events(n INTEGER PRIMARY KEY, body TEXT NOT NULL)")
        events=[json.loads(r[0]) for r in conn.execute("SELECT body FROM events ORDER BY n")]
        if a.cmd=="read":
            tasks,claims,shipped=replay(events)
            for k,c in claims.items(): print("CLAIM",k,c["who"],c["note"])
            for e in events:
                if e["n"]>a.since: print(display(e))
            return
        if a.cmd not in ("init","refresh"):
            e=change(a,events)
            conn.execute("INSERT INTO events VALUES(?,?)",(e["n"], json.dumps(e)))
            events.append(e)
            print(display(e))
        conn.commit()
        # Reacquire before materializing views, including any competing commits.
        conn.execute("BEGIN IMMEDIATE")
        render([json.loads(r[0]) for r in conn.execute("SELECT body FROM events ORDER BY n")])

if __name__=="__main__":
    try: main()
    except (ValueError,OSError,sqlite3.Error) as err: sys.exit(str(err))
