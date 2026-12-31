"""Screen an outer garment against samples of the corresponding inner layer.

python layer_gap.py jacket.npz --reach 0.02 --gap 0.002
Input: inner, normal (same shape N,3), outer (M,3). Normals must point outwards.
A local tangent plane is only a screening test, especially at folds or open seams.
"""
import argparse
import numpy as np
from scipy.spatial import cKDTree


def report(inner, normal, outer, reach, gap):
    skin, axes, coat = [np.asarray(x, dtype=float) for x in (inner, normal, outer)]
    if (skin.ndim != 2 or skin.shape[1] != 3 or axes.shape != skin.shape or not len(skin)
            or coat.ndim != 2 or coat.shape[1] != 3 or not len(coat)):
        raise ValueError('Check inner vertices and normals, then outer vertices')
    length = np.linalg.norm(axes, axis=1)
    if (not all(np.isfinite(x).all() for x in (skin,axes,coat,length,[reach,gap]))
            or np.any(length == 0) or not 0 <= gap < reach):
        raise ValueError('Require finite input, nonzero normals and 0 <= gap < reach')
    d, source = cKDTree(skin).query(coat)
    ids = np.flatnonzero(d <= reach)
    if not len(ids):
        raise ValueError('No comparable points within reach')
    base = source[ids]
    signed = np.einsum('ij,ij->i', coat[ids]-skin[base], axes[base])/length[base]
    worst = signed.argmin()
    return dict(compared=len(ids), outside=len(coat)-len(ids), too_close=int((signed < gap).sum()),
                minimum=float(signed[worst]), outer_index=int(ids[worst]), inner_index=int(base[worst]))


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source')
    cli.add_argument('--reach', type=float, required=True)
    cli.add_argument('--gap', type=float, required=True)
    args = cli.parse_args()
    with np.load(args.source, allow_pickle=False) as f:
        print(report(f['inner'], f['normal'], f['outer'], args.reach, args.gap))
