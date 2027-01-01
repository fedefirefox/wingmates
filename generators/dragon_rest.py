"""WingMates resting morph controls, CC BY-NC 4.0.
https://creativecommons.org/licenses/by-nc/4.0/
Use with black-rest.glb or golden-rest.glb. The timing matches WMRestWeights.
"""
import argparse
import csv
import math
import sys

PERIODS = {"black": (12.5, 19.), "golden": (9.5, 13.)}


def smooth(x):
    u = max(0., min(1., x))
    return u*u*(3.-2.*u)


def weights(seconds, dragon, phase=0.):
    period, interval = PERIODS[dragon]
    p = (seconds / period + phase) % 1.
    if p < .40:
        inhale = .5 - .5*math.cos(math.pi*p/.40)
    elif p < .88:
        inhale = .5 + .5*math.cos(math.pi*(p-.40)/.48)
    else:
        inhale = 0.
    t = (seconds / interval + .37) % 1. * interval
    blink = smooth(t/.55) * (1.-smooth((t-.85)/1.05))
    return inhale, blink, 4.*blink*(1.-blink)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dragon", choices=PERIODS)
    parser.add_argument("--seconds", type=int, default=40, choices=range(1, 601), metavar="1..600")
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["seconds", "Inhale", "Blink", "LidArc"])
    for frame in range(args.seconds * 30 + 1):
        t = frame / 30.
        writer.writerow([round(x, 7) for x in (t, *weights(t, args.dragon))])
