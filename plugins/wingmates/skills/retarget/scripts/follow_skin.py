"""Carry separate detail vertices along with a sculpt edit. Python, NumPy, SciPy.

python follow_skin.py layers.npz moved.npy --reach 0.05
NPZ keys: rest, sculpt, detail (XYZ arrays), influence (one weight per detail).
Rest and sculpt need identical topology and vertex order. Limit search to one body part.
"""
import argparse
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree


def follow(rest, sculpt, detail, influence, reach, neighbors=16):
    body, edited, layer, mask = [np.asarray(a, dtype=float) for a in (rest, sculpt, detail, influence)]
    if (body.ndim != 2 or body.shape[1] != 3 or body.shape != edited.shape or not len(body)
            or layer.ndim != 2 or layer.shape[1] != 3 or mask.shape != (len(layer),) or not len(layer)):
        raise ValueError('Check rest/sculpt alignment, detail coordinates and influence count')
    if (not all(np.isfinite(a).all() for a in (body, edited, layer, mask))
            or np.any((mask < 0) | (mask > 1)) or not np.isfinite(reach) or reach <= 0
            or not isinstance(neighbors, int) or neighbors < 1):
        raise ValueError('Use finite data, positive reach and weights between zero and one')
    tree = cKDTree(body)
    delta = edited - body
    out = layer.copy()
    k = min(neighbors, len(body))
    for start in range(0, len(layer), 8192):
        chunk = slice(start, start+8192)
        d, idx = tree.query(layer[chunk], k=list(range(1, k+1)))
        # Hard cutoff beyond reach, smooth drop to zero at its boundary.
        t = np.minimum(d/reach, 1)
        weights = (1-t)**2 * (1+2*t)
        total = weights.sum(axis=1, keepdims=True)
        shift = np.einsum('ij,ijk->ik', weights, delta[idx])
        blend = weights[:, 0]*mask[chunk]
        out[chunk] += shift * blend[:, None]/np.where(total > 0, total, 1)
    return out


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source')
    cli.add_argument('output', type=Path)
    cli.add_argument('--reach', type=float, required=True)
    args = cli.parse_args()
    with np.load(args.source, allow_pickle=False) as f:
        result = follow(f['rest'], f['sculpt'], f['detail'], f['influence'], args.reach)
    with args.output.open('xb') as fp:
        np.save(fp, result, allow_pickle=False)
