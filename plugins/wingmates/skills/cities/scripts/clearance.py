"""Check sampled local passage bounds for a rider or vehicle. Python 3.10+.

python clearance.py passage.csv --margin 0.1
CSV columns: station,left,right,ceiling,x,width,height. X increases to the right.
Use one distance unit throughout. Height and ceiling are relative to the same floor.
"""
import argparse
import csv
from math import isfinite


def report(samples, margin):
    if not isfinite(margin) or margin < 0:
        raise ValueError('Choose a nonnegative side and overhead margin')
    worst, count, failures = None, 0, 0
    for sample in samples:
        left, right, ceiling, x, width, height = (
            float(sample[k]) for k in ('left','right','ceiling','x','width','height'))
        if (not all(map(isfinite, (left,right,ceiling,x,width,height))) or
                left >= right or min(ceiling,width,height) <= 0):
            raise ValueError('Invalid opening or traveller dimensions')
        gaps = {'left':x-width/2-left, 'right':right-x-width/2, 'top':ceiling-height}
        side = min(gaps, key=gaps.get)
        gap = gaps[side]
        count += 1
        failures += gap < margin
        if worst is None or gap < worst['gap']:
            worst = dict(gap=gap, station=sample['station'], side=side)
    if not count:
        raise ValueError('No stations')
    return dict(count=count, below_margin=failures, worst=worst)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('csv')
    cli.add_argument('--margin', type=float, required=True)
    args = cli.parse_args()
    with open(args.csv, encoding='utf-8-sig', newline='') as f:
        results = report(csv.DictReader(f), args.margin)
    print(results)
    raise SystemExit(1 if results['below_margin'] else 0)
