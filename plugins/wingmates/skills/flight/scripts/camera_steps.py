"""Rank velocity and turn-rate discontinuities in one uncut camera or body trace.

python camera_steps.py camera.csv
CSV columns time_s,x_cm,y_cm,z_cm,yaw_deg. Keep sub-centimetre precision.
Split at intentional cuts. Compare the timestamp and neighboring positions
with contact, animation and collision events. Acceleration is not jerk.
"""
import argparse
import csv
import heapq
import json
import math


def measure(rows, top=8):
    if not 1 <= top <= 100:
        raise ValueError('Use 1 to 100 results')
    previous = velocity = None
    linear, angular = [], []
    n = 0
    for n, row in enumerate(rows, 1):
        try:
            sample = tuple(float(row[k]) for k in ('time_s','x_cm','y_cm','z_cm','yaw_deg'))
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f'Invalid trace fields at sample {n}') from exc
        if not all(map(math.isfinite, sample)):
            raise ValueError('Trace must be finite')
        if previous is not None:
            dt = sample[0] - previous[0]
            if dt <= 0:
                raise ValueError('Timestamps must increase')
            speed = tuple((sample[k] - previous[k])/dt for k in (1, 2, 3))
            yaw_rate = ((sample[4] - previous[4] + 180) % 360 - 180) / dt
            if velocity is not None:
                # Velocity samples lie halfway along their respective intervals.
                interval = (dt + last_dt) / 2
                accel = math.dist(speed, velocity) / interval
                turn = abs(yaw_rate - last_rate) / interval
                for heap, value in ((linear, accel), (angular, turn)):
                    if not math.isfinite(value):
                        raise ValueError('Trace exceeds numeric range')
                    heapq.heappush(heap, (value, previous[0]))
                    if len(heap) > top:
                        heapq.heappop(heap)
            velocity, last_rate, last_dt = speed, yaw_rate, dt
        previous = sample
    if n < 3:
        raise ValueError('Need at least three consecutive samples')
    def peaks(heap):
        return [dict(seconds=t, value=v) for v, t in sorted(heap, reverse=True)]
    return dict(samples=n, acceleration_cm_s2=peaks(linear), yaw_acceleration_deg_s2=peaks(angular))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv')
    parser.add_argument('--top', type=int, default=8)
    args = parser.parse_args()
    with open(args.csv, newline='', encoding='utf-8-sig') as handle:
        print(json.dumps(measure(csv.DictReader(handle), args.top), indent=2))
