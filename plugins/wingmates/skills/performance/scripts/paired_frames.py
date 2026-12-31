"""Compare two prepared CSVs from the same route, one unique row per matched view.

Required columns are view, scale_pct and frame_ms. Assign view IDs from camera
position, orientation and gameplay state before export. Frame indices alone do
not identify matching views. Keep the same display size and scale precision.
Only aggregate results are printed. Python 3.10+, standard library.
"""
import argparse
import csv
import json
import math
from pathlib import Path
from statistics import fmean


def read_views(stream):
    reader = csv.DictReader(stream)
    required = ('view', 'scale_pct', 'frame_ms')
    if any((reader.fieldnames or []).count(k) != 1 for k in required):
        raise ValueError('Expected unique columns view, scale_pct and frame_ms')
    views = {}
    for row in reader:
        key = (row['view'] or '').strip()
        if not key or key in views or None in row:
            raise ValueError(f'Missing view, duplicate view or extra field at line {reader.line_num}')
        try:
            scale, ms = float(row['scale_pct']), float(row['frame_ms'])
        except (ValueError, TypeError):
            raise ValueError(f'Invalid scale or timing at line {reader.line_num}') from None
        if not all(math.isfinite(v) and v > 0 for v in (scale, ms)):
            raise ValueError(f'Nonpositive or nonfinite value at line {reader.line_num}')
        views[key] = scale, ms
    return views


def timing(samples):
    values = sorted(samples)
    mean = fmean(values)
    return dict(mean_ms=mean, fps=1000/mean,
                p95_ms=values[math.ceil(.95*len(values))-1],
                p99_ms=values[math.ceil(.99*len(values))-1])


def compare(before, after):
    first, second = read_views(before), read_views(after)
    common = first.keys() & second.keys()
    pairs = [key for key in common if first[key][0] == second[key][0]]
    if not pairs:
        raise ValueError('No shared views at equal render scale')
    a = timing(first[key][1] for key in pairs)
    b = timing(second[key][1] for key in pairs)
    return dict(pairs=len(pairs), changed_scale=len(common)-len(pairs),
                only_before=len(first)-len(common), only_after=len(second)-len(common),
                before=a, after=b, gain_fps=b['fps']-a['fps'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('before', type=Path)
    parser.add_argument('after', type=Path)
    args = parser.parse_args()
    try:
        with (args.before.open(encoding='utf-8-sig', newline='') as before,
              args.after.open(encoding='utf-8-sig', newline='') as after):
            print(json.dumps(compare(before, after), indent=2, allow_nan=False))
    except (ValueError, csv.Error) as error:
        parser.error(str(error))
