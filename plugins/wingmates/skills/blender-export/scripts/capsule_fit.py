"""Shape a duplicate point set against tapered muscle guides. Python + NumPy.

python capsule_fit.py guides.npz preview.npy --limit 0.02
NPZ keys: points (N,3), weight (N,), guides (M,2,4). Endpoints contain x,y,z,radius.
All distances share one coordinate space. Use a local mask to exclude the other limb.
"""
import argparse
from pathlib import Path
import numpy as np


def fit(points, weight, guides, limit):
    p, w, g = [np.asarray(a, dtype=float) for a in (points, weight, guides)]
    if (p.ndim != 2 or p.shape[1] != 3 or not len(p) or w.shape != (len(p),)
            or g.ndim != 3 or g.shape[1:] != (2, 4) or not len(g)):
        raise ValueError('Expected points, matching weights and endpoint pairs')
    if (not all(np.isfinite(a).all() for a in (p, w, g)) or np.any(g[:, :, 3] <= 0)
            or np.any((w < 0) | (w > 1)) or not np.isfinite(limit) or limit <= 0):
        raise ValueError('Check finite coordinates, weights in [0,1], positive radii and limit')
    distance = np.full(len(p), np.inf)
    normal = np.zeros_like(p)
    for a, b in g:
        axis = b[:3]-a[:3]
        length2 = axis @ axis
        if length2 == 0:
            raise ValueError('A guide needs two distinct endpoints')
        t = np.clip((p-a[:3]) @ axis / length2, 0, 1)
        radial = p - (a[:3] + t[:, None]*axis)
        r = np.linalg.norm(radial, axis=1)
        gap = r - (a[3]+t*(b[3]-a[3]))
        take = gap < distance
        distance[take] = gap[take]
        normal[take] = radial[take]/np.maximum(r[take, None], np.finfo(float).tiny)
    # Approximate radial projection. An on-axis vertex has no preferred direction.
    return p - normal * (w*np.clip(distance, -limit, limit))[:, None]


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source')
    cli.add_argument('output', type=Path)
    cli.add_argument('--limit', type=float, required=True)
    args = cli.parse_args()
    with np.load(args.source, allow_pickle=False) as f:
        result = fit(f['points'], f['weight'], f['guides'], args.limit)
    with args.output.open('xb') as fp:
        np.save(fp, result, allow_pickle=False)
