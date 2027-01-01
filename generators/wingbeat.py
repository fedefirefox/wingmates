"""Generate one normalized wingbeat of additive controls. WingMates, CC BY-NC 4.0."""
import argparse
import csv
import math
import sys

# Mean, then three cosine and three sine coefficients in degrees.
ARM = (-.25, (10.02, -4.25, .48), (-3.59, -1.25, .41))
HAND = (5.25, (9.58, 1.5, 3.92), (35.93, -1.5, -.57))
FLEX = (9.62, (-5.51, -4.5, .51), (-13.19, 3.25, .81))


def wave(series, phase):
    mean, cosine, sine = series
    for i, (c, s) in enumerate(zip(cosine, sine), 1):
        angle = math.tau * phase * i
        mean += c * math.cos(angle) + s * math.sin(angle)
    return mean


def sample(phase, weight=1., side=1):
    """Pass an unwrapped cycle phase. Pick side so positive lift raises that wing."""
    if side not in (-1, 1) or not 0 <= weight <= 1 or not math.isfinite(phase):
        raise ValueError("Use side +/-1, a finite phase and a blend weight in [0, 1]")
    clip = phase - .035 * (1 - math.cos(math.tau * phase))
    lift = side * weight * wave(ARM, phase)
    bend = side * weight * wave(HAND, phase)
    draw = weight * max(0, wave(FLEX, phase))
    return dict(phase=phase, clip_phase=clip, arm_lift_deg=lift,
                hand_bend_deg=.55*bend, finger_bend_deg=.25*bend,
                outer_tip_deg=.20*bend, hand_draw_deg=draw, fore_draw_deg=-.45*draw)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--steps", type=int, default=120)
    p.add_argument("--side", type=int, choices=(-1, 1), default=1)
    args = p.parse_args()
    if not 1 <= args.steps <= 100000:
        p.error("steps must be between 1 and 100000")
    writer = csv.DictWriter(sys.stdout, fieldnames=list(sample(0)), lineterminator="\n")
    writer.writeheader()
    for step in range(args.steps + 1):
        writer.writerow({k: round(v, 7) for k, v in sample(step / args.steps, side=args.side).items()})
