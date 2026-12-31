"""Measure one continuous stroke sequence in an actor-local, Z-up frame.

CSV columns: seconds,lx,ly,lz,rx,ry,rz. Sample the same pair of landmarks,
using one length unit throughout. Never join across a cut or pause. Set low
and high Z gates inside a known full stroke. Timing uses interpolated upward
crossings of the high gate, armed only after both tips average below low.
"""
import argparse
import csv
import json
import math
import statistics

FIELDS = ('seconds', 'lx', 'ly', 'lz', 'rx', 'ry', 'rz')


def read(path):
    with open(path, encoding='utf-8-sig', newline='') as stream:
        rows = csv.DictReader(stream)
        keys = rows.fieldnames or []
        if len(set(keys)) != len(keys) or not set(FIELDS).issubset(keys):
            raise ValueError('Expected ' + ','.join(FIELDS))
        for row in rows:
            if None in row or any(not row[k] for k in FIELDS):
                raise ValueError('Malformed CSV row')
            yield tuple(float(row[k]) for k in FIELDS)


def measure(samples, low, high, max_gap):
    if not all(map(math.isfinite, (low, high, max_gap))) or low >= high or max_gap <= 0:
        raise ValueError('Expected finite low < high and positive maximum sample gap')
    times, spans, heights, crossings = [], [], [], []
    armed = False
    speed = 0.
    previous = None
    for sample in samples:
        if len(sample) != 7 or not all(map(math.isfinite, sample)):
            raise ValueError('Invalid time or tip coordinates')
        t, *coords = sample
        left, right = coords[:3], coords[3:]
        z = (left[2] + right[2]) / 2
        if previous is not None:
            dt = t - times[-1]
            if dt <= 0 or dt > max_gap + 1e-9:
                raise ValueError('Non-increasing times or gap, split the take')
            speed = max(speed, math.dist(left, previous[0])/dt,
                        math.dist(right, previous[1])/dt)
            if armed and heights[-1] < high <= z:
                crossings.append(times[-1] + dt*(high-heights[-1])/(z-heights[-1]))
                armed = False
        if z <= low:
            armed = True
        times.append(t)
        spans.append(math.dist(left, right))
        heights.append(z)
        previous = left, right
    if len(times) < 2:
        raise ValueError('Need at least two samples')
    periods = [b-a for a, b in zip(crossings, crossings[1:])]
    return dict(samples=len(times), duration_s=times[-1]-times[0], span_max=max(spans),
                span_min=min(spans), max_tip_speed=speed, mean_tip_range=max(heights)-min(heights),
                crossings_s=crossings, cycles=len(periods),
                median_period_s=statistics.median(periods) if periods else None)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('trace')
    for flag in ('low', 'high', 'max-gap'):
        parser.add_argument('--'+flag, type=float, required=True)
    args = parser.parse_args()
    print(json.dumps(measure(read(args.trace), args.low, args.high, args.max_gap),
                     indent=2, allow_nan=False))
