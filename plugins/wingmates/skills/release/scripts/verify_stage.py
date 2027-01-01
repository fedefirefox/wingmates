"""Check one idle upload folder against an independently approved JSON inventory.

python verify_stage.py Upload reviewed.json APPROVED_SHA256
Keep verify_copy.py beside this file. No network access or writes.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

from verify_copy import digest, files


def unique(pairs):
    result = {}
    for k, value in pairs:
        if k in result:
            raise ValueError('Duplicate JSON key: ' + k)
        result[k] = value
    return result


def inventory(raw, approved):
    if hashlib.sha256(raw).hexdigest() != approved.lower():
        raise ValueError('Inventory does not match the approved SHA-256')
    items = json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique)
    if not isinstance(items, dict) or not items:
        raise ValueError('Expected a nonempty object keyed by relative file names')
    names = set()
    for name, record in items.items():
        parts = name.casefold().split('/')
        if (name.casefold() in names or re.search(r'[\\:\x00-\x1f]', name)
                or any(not p or p.endswith((' ', '.')) for p in parts)):
            raise ValueError('Ambiguous or unsafe path: ' + name)
        names.add(name.casefold())
        if (set(parts) & {'saved', 'savegames', 'logs', 'crashes', '.git'}
                or parts[-1].endswith(('.sav', '.log', '.dmp'))):
            raise ValueError('Unexpected local data: ' + name)
        if (not isinstance(record, dict) or record.keys() != {'bytes', 'sha256'}
                or type(record['bytes']) is not int or record['bytes'] < 0
                or not isinstance(record['sha256'], str)
                or not re.fullmatch('[0-9a-f]{64}', record['sha256'])):
            raise ValueError('Invalid inventory entry: ' + name)
    return items


def snapshot(root):
    result = {}
    for name, path in files(root):
        meta = path.lstat()
        result[name] = (meta.st_dev, meta.st_ino, meta.st_size, meta.st_mtime_ns)
    return result


def verify(root, manifest, approved):
    root = Path(root).absolute()
    manifest = Path(manifest)
    raw = manifest.read_bytes()
    expected = inventory(raw, approved)
    before = snapshot(root)
    if before.keys() != expected.keys():
        raise ValueError(f'Unexpected files: {sorted(before.keys() - expected.keys())[:3]}. '
                         f'Missing files: {sorted(expected.keys() - before.keys())[:3]}')
    for name, record in expected.items():
        if before[name][2] != record['bytes']:
            raise ValueError('Size mismatch: ' + name)
        if digest(root / name).hex() != record['sha256']:
            raise ValueError('SHA-256 mismatch: ' + name)
    if before != snapshot(root) or raw != manifest.read_bytes():
        raise ValueError('Release inputs changed during verification')
    return len(before), sum(r['bytes'] for r in expected.values())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', type=Path)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('approved_sha256', help='Digest recorded separately at review time')
    try:
        args = parser.parse_args()
        count, size = verify(args.stage, args.manifest, args.approved_sha256)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(f'{count} approved files, {size} bytes. Keep frozen through upload.')
