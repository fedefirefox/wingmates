"""Read one raw Unreal CSV profile and print timings for a repeatable window.
python profile_summary.py Profile.csv --skip 700 --frames 2500
Choose a window after warm-up. Repeat the same route and settings. No raw metadata is printed.
"""
import argparse
import csv
import json
import math
from pathlib import Path
from statistics import median

DEFAULT = ('GameThreadTime', 'RenderThreadTime', 'GPUTime', 'GPU/Basepass',
           'GPU/ShadowDepths', 'GPU/Postprocessing')


def summarize(stream, skip, count, columns=DEFAULT):
    if skip < 0 or count < 1 or not columns or len(set(columns)) != len(columns):
        raise ValueError('Check frame window and requested columns')
    csv.field_size_limit(16000000)
    rows = csv.reader(stream)
    header = next(rows, [])
    if any(header.count(name) != 1 for name in columns):
        raise ValueError('Missing or ambiguous metric. Select exact CSV headings with --column.')
    indices = [header.index(c) for c in columns]
    samples = {c: [] for c in columns}
    for frame, row in enumerate(rows):
        if frame < skip:
            continue
        if len(row) <= max(indices):
            raise ValueError('Incomplete row in selected window')
        for key, i in zip(columns, indices):
            if not row[i].strip():
                continue
            value = float(row[i])
            if not math.isfinite(value) or value < 0:
                raise ValueError('Invalid timing value')
            samples[key].append(value)
        if frame + 1 == skip + count:
            break
    else:
        raise ValueError('Profile shorter than requested window')
    result = {}
    for key, vals in samples.items():
        if not vals:
            raise ValueError('No samples for ' + key)
        vals.sort()
        result[key] = dict(samples=len(vals), missing=count-len(vals),
                           median=median(vals), p95=vals[math.ceil(.95*len(vals))-1])
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('profile', type=Path)
    p.add_argument('--skip', type=int, default=0)
    p.add_argument('--frames', type=int, required=True)
    p.add_argument('--column', action='append')
    args = p.parse_args()
    with args.profile.open(encoding='utf-8-sig', newline='') as f:
        print(json.dumps(summarize(f, args.skip, args.frames, args.column or DEFAULT), indent=2))
