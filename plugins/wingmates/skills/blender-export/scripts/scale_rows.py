"""Place staggered surface details around a tapered straight body. Python 3.10+.

python scale_rows.py profile.csv --around 24 --aspect 1.3 > placements.csv
Use increasing x,radius rows. Output centers are on circular sections about X.
Pitch is spacing, not scale length. Adjust mesh overlap separately in the DCC.
"""
import argparse
import csv
from math import cos, expm1, isfinite, log1p, sin, tau
import sys


def rows(profile, around, aspect, max_rows=10000):
    profile = list(profile)
    if (len(profile) < 2 or not isinstance(around, int) or not 3 <= around <= 4096
            or not isfinite(aspect) or aspect <= 0):
        raise ValueError('Use a profile, 3 to 4096 columns and positive aspect')
    if any(not isfinite(x) or not isfinite(r) or r <= 0 for x, r in profile):
        raise ValueError('Use finite positions and strictly positive radii')
    segments = list(zip(profile, profile[1:]))
    if any(a[0] >= b[0] for a, b in segments):
        raise ValueError('Stations must increase along X')
    # Row count integrates 1/r exactly on each linear part of the profile.
    step = aspect*tau/around
    start = 0.
    index = 0
    for (x0, r0), (x1, r1) in segments:
        slope = (r1-r0)/(x1-x0)
        length = log1p((r1-r0)/r0)/slope if slope else (x1-x0)/r0
        while index*step < start+length:
            if index >= max_rows:
                raise ValueError('Too many rows. Check the radius near the end')
            s = index*step-start
            dx = r0*expm1(s*slope)/slope if slope else r0*s
            radius = r0+slope*dx
            for column in range(around):
                angle = tau*(column + .5*(index % 2))/around
                yield (index, column, x0+dx, radius*cos(angle), radius*sin(angle),
                       angle, radius*tau/around, radius*step)
            index += 1
        start += length


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('profile')
    cli.add_argument('--around', type=int, required=True)
    cli.add_argument('--aspect', type=float, default=1.0)
    args = cli.parse_args()
    with open(args.profile, newline='', encoding='utf-8-sig') as f:
        data = [(float(row['x']), float(row['radius'])) for row in csv.DictReader(f)]
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(('row','column','x','y','z','angle_rad','width','pitch'))
    writer.writerows(rows(data, args.around, args.aspect))
