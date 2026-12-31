"""Preview limb lengths on posed joint landmarks without stretching the whole body.

python resize_chain.py skeleton.npz variant.npy
NPZ has xyz (frames,joints,3) in a common space, parent (joints,) in parent-first
order with -1 for roots, and ratio (joints,) for each incoming segment.
"""
import argparse
from pathlib import Path
import numpy as np


def resize(xyz, parent, ratio):
    p = np.asarray(xyz, dtype=float)
    parents = np.asarray(parent)
    factors = np.asarray(ratio, dtype=float)
    if p.ndim != 3 or p.shape[2] != 3 or not p.size:
        raise ValueError('Expected frames by joints by XYZ')
    if parents.shape != (p.shape[1],) or parents.dtype.kind not in 'iu' or parents.shape != factors.shape:
        raise ValueError('Supply one integer parent and one ratio per joint')
    if not np.isfinite(p).all() or not np.isfinite(factors).all() or np.any(factors <= 0):
        raise ValueError('Check landmark values and positive segment ratios')
    out = p.copy()
    for i, j in enumerate(parents):
        if j == -1 and factors[i] == 1:
            continue
        if j < 0 or j >= i:
            raise ValueError('Parents must precede children. Roots need parent -1 and ratio 1')
        out[:, i] = out[:, j] + factors[i]*(p[:, i]-p[:, j])
    return out


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source')
    cli.add_argument('output', type=Path)
    args = cli.parse_args()
    with np.load(args.source, allow_pickle=False) as f:
        positions = resize(f['xyz'], f['parent'], f['ratio'])
    with args.output.open('xb') as fp:
        np.save(fp, positions, allow_pickle=False)
