"""Measure named patches on two sRGB images with Pillow. Do not feed linear EXRs.
python portrait_metrics.py studio.png game.png --point cheek 122 88 140 92 --radius 7
Use a separate pair of pixel coordinates for each landmark. Outputs linear values.
"""
import argparse
import json
import math
from PIL import Image


def linear(byte):
    v = byte / 255
    return v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4


def spot(image, x, y, r=7):
    if image.mode != 'RGB' or r < 0 or x-r < 0 or y-r < 0 or x+r >= image.width or y+r >= image.height:
        raise ValueError('Expected an RGB patch fully inside the frame')
    n = (2*r+1)**2
    pixels = image.load()
    red, green, blue = (math.fsum(linear(pixels[i, j][c])
                               for i in range(x-r, x+r+1) for j in range(y-r, y+r+1)) / n
                        for c in range(3))
    return dict(Y=.2126*red + .7152*green + .0722*blue,
                rg=red/green if green else None, bg=blue/green if green else None)


def compare(a, b, points, radius):
    results = {}
    for name, ax, ay, bx, by in points:
        if name in results:
            raise ValueError('Use unique patch names')
        ref = spot(a, int(ax), int(ay), radius)
        test = spot(b, int(bx), int(by), radius)
        delta = {k: test[k]-v if v is not None and test[k] is not None else None for k, v in ref.items()}
        results[name] = dict(reference=ref, gameplay=test, delta=delta)
    return results


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('reference')
    p.add_argument('gameplay')
    p.add_argument('--point', action='append', nargs=5, required=True, metavar=('NAME','AX','AY','BX','BY'))
    p.add_argument('--radius', type=int, default=7)
    args = p.parse_args()
    with Image.open(args.reference) as a, Image.open(args.gameplay) as b:
        print(json.dumps(compare(a.convert('RGB'), b.convert('RGB'), args.point, args.radius), indent=2))
