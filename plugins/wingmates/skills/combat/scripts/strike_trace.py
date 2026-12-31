"""Find a moving planted foot or a weapon jump around impact. Python 3.10+.

python strike_trace.py duel.csv --max-gap 0.04
CSV columns: seconds,planted,foot_x,foot_y,foot_z,tip_x,tip_y,tip_z,impact.
Sample one foot in world space and a weapon tip in one consistent space.
Planted and impact are 0 or 1. Impact marks the event frame only.
"""
import argparse
import csv
from math import dist, isfinite


def measure(samples, max_gap):
    if not isfinite(max_gap) or max_gap <= 0:
        raise ValueError('Choose a positive maximum sample interval')
    previous = anchor = None
    slip = speed = (0., None)
    plants, hits, count = 0, [], 0
    for row in samples:
        t = float(row['seconds'])
        foot, tip = [tuple(float(row[name+'_'+k]) for k in 'xyz') for name in ('foot','tip')]
        planted, impact = str(row['planted']), str(row['impact'])
        if not all(map(isfinite,(t,*foot,*tip))) or any(x not in ('0','1') for x in (planted,impact)):
            raise ValueError('Use finite samples and binary event flags')
        if planted == '0':
            anchor = None
        elif anchor is None:
            anchor = foot
            plants += 1
        if anchor is not None and dist(anchor,foot) > slip[0]:
            slip = dist(anchor,foot), t
        if previous is not None:
            dt = t - previous[0]
            if not 0 < dt <= max_gap+1e-9:
                raise ValueError('Split cuts and check sample times')
            velocity = dist(previous[1], tip)/dt
            if velocity > speed[0]:
                speed = velocity, t
        if impact == '1':
            hits.append(t)
        previous = t, tip
        count += 1
    if count < 2 or not plants:
        raise ValueError('Supply a complete stroke with at least one planted interval')
    return dict(samples=count, plants=plants, impact_times=hits, max_foot_drift=slip[0],
                drift_at=slip[1], max_tip_speed=speed[0], speed_at=speed[1])


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('csv')
    cli.add_argument('--max-gap', type=float, required=True)
    args = cli.parse_args()
    with open(args.csv, encoding='utf-8-sig', newline='') as f:
        print(measure(csv.DictReader(f), args.max_gap))
