"""Measure logical bytes in an extracted release. Read-only, never follows links.
python check_size.py Package --limit-gb 20 --require Launcher.exe
Exit 0 within budget, 1 over budget, 2 incomplete. This cannot prove the game launches.
"""
import argparse
import json
import math
from pathlib import Path
import stat


def scan(root, limit, required=()):
    root = Path(root).absolute()
    if limit <= 0:
        raise ValueError('Budget must be positive')
    sizes, problems, seen = {}, [], set()
    total = 0
    pending = [root]
    while pending:
        item = pending.pop()
        try:
            meta = item.lstat()
            if stat.S_ISLNK(meta.st_mode) or getattr(meta, 'st_file_attributes', 0) & 0x400:
                problems.append('Link or reparse point skipped')
            elif stat.S_ISDIR(meta.st_mode):
                pending.extend(item.iterdir())
            elif stat.S_ISREG(meta.st_mode) and item != root:
                seen.add(item.relative_to(root).as_posix())
                total += meta.st_size
                key = item.suffix.lower() or '(none)'
                sizes[key] = sizes.get(key, 0) + meta.st_size
            else:
                problems.append('Expected an ordinary directory tree')
        except OSError as exc:
            problems.append(type(exc).__name__)
    if not seen:
        problems.append('No files')
    for name in required:
        if Path(name).as_posix() not in seen:
            problems.append('Missing required file ' + name)
    status = 'incomplete' if problems else 'over budget' if total > limit else 'within budget'
    return dict(status=status, limit_bytes=limit, bytes_scanned=total, files=len(seen),
                margin_bytes=None if problems else limit-total, bytes_by_extension=sizes,
                problems=problems, exit_code=2 if problems else int(total > limit))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('root', type=Path)
    p.add_argument('--limit-gb', type=float, required=True, help='Decimal GB')
    p.add_argument('--require', action='append', default=[], help='Required path relative to package')
    args = p.parse_args()
    if not math.isfinite(args.limit_gb) or args.limit_gb <= 0:
        p.error('Provide a positive budget')
    report = scan(args.root, int(args.limit_gb * 10**9), args.require)
    print(json.dumps(report, indent=2))
    raise SystemExit(report['exit_code'])
