"""Compare every regular file in two idle, disjoint release folders by SHA-256.
python verify_copy.py Package CleanCopy
Read-only. No hard-linked pairs, symlinks or reparse points. Compare before first launch.
"""
import argparse
import hashlib
import os
from pathlib import Path
import stat


def files(root):
    pending = [root]
    while pending:
        path = pending.pop()
        meta = path.lstat()
        if stat.S_ISLNK(meta.st_mode) or getattr(meta, 'st_file_attributes', 0) & 0x400:
            raise ValueError('Refusing linked entry')
        if stat.S_ISDIR(meta.st_mode):
            pending.extend(path.iterdir())
        elif stat.S_ISREG(meta.st_mode) and path != root:
            yield path.relative_to(root).as_posix(), path
        else:
            raise ValueError('Unexpected file type or invalid root')


def digest(path):
    result = hashlib.sha256()
    with path.open('rb') as handle:
        before = os.fstat(handle.fileno())
        for part in iter(lambda: handle.read(1024*1024), b''):
            result.update(part)
        after = os.fstat(handle.fileno())
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise ValueError('File changed during scan')
    return result.digest()


def verify(source, copy):
    a, b = (Path(p).absolute() for p in (source, copy))
    if a.resolve().is_relative_to(b.resolve()) or b.resolve().is_relative_to(a.resolve()):
        raise ValueError('Use disjoint directories')
    left, right = dict(files(a)), dict(files(b))
    if not left or left.keys() != right.keys():
        raise ValueError('Empty or different file inventory')
    for name in left:
        if left[name].samefile(right[name]):
            raise ValueError('Shared file detected. Use an independent copy.')
        if digest(left[name]) != digest(right[name]):
            raise ValueError('SHA-256 mismatch for ' + name)
    return len(left)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('package')
    p.add_argument('copy')
    args = p.parse_args()
    print(verify(args.package, args.copy), 'matching files. Launch the independent copy next.')
