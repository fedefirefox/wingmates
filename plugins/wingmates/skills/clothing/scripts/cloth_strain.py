"""Compare a posed garment with its rest mesh. Input NPZ keys: rest, pose, faces.

Use matching vertex order, units and object scale. Supply consistently wound
triangles. Strain uses unique indexed edges. Fold change measures the difference
in angle between neighboring triangle normals. Separate seam vertices stay split.
This diagnoses stretch and creases, not cloth-body collision.
"""
import argparse
import json
import numpy as np


def normals(x, faces):
    a, b, c = x[faces.T]
    n = np.cross(b-a, c-a)
    length = np.linalg.norm(n, axis=1)
    if not np.isfinite(length).all() or (length == 0).any():
        raise ValueError('Invalid or collapsed triangle')
    return n / length[:, None]


def measure(rest, pose, faces, fold_degrees=45.):
    r, p, f = map(np.asarray, (rest, pose, faces))
    if (r.ndim != 2 or r.shape != p.shape or r.shape[1] != 3
            or any(v.dtype.kind not in 'iuf' or not np.isfinite(v).all() for v in (r, p))):
        raise ValueError('Expected matching finite [vertex, xyz] arrays')
    if (f.ndim != 2 or f.shape[1] != 3 or not len(f) or f.dtype.kind not in 'iu'
            or f.min() < 0 or f.max() >= len(r) or not 0 < fold_degrees <= 180):
        raise ValueError('Check triangle indices and angle limit')
    if len(np.unique(np.sort(f, axis=1), axis=0)) != len(f):
        raise ValueError('Duplicate triangle')
    r, p = r.astype(float), p.astype(float)
    nr, np_ = normals(r, f), normals(p, f)
    pairs = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]])
    edges, index, counts = np.unique(np.sort(pairs, axis=1), axis=0,
                                    return_inverse=True, return_counts=True)
    if (counts > 2).any():
        raise ValueError('More than two triangles share an edge')
    a, b = edges.T
    ratio = np.linalg.norm(p[b]-p[a], axis=1) / np.linalg.norm(r[b]-r[a], axis=1)
    if not np.isfinite(ratio).all():
        raise ValueError('Invalid edge length')
    interior = counts == 2
    peak = crease = None
    changed = 0
    if interior.any():
        order = index.ravel().argsort() % len(f)
        last = counts.cumsum()[interior] - 1
        u, v = order[last-1], order[last]

        def angle(n):
            dot = np.einsum('ij,ij->i', n[u], n[v])
            return np.degrees(np.arccos(np.clip(dot, -1, 1)))

        delta = abs(angle(np_) - angle(nr))
        peak = float(delta.max())
        crease = edges[interior][delta.argmax()].tolist()
        changed = int(np.count_nonzero(delta > fold_degrees))
    return dict(edges=len(edges), stretch_p95=float(np.percentile(ratio, 95)),
                max_ratio=float(ratio.max()), min_ratio=float(ratio.min()),
                longest_relative_edge=edges[ratio.argmax()].tolist(),
                shortest_relative_edge=edges[ratio.argmin()].tolist(),
                interior_edges=int(interior.sum()), fold_limit=fold_degrees,
                changed_folds=changed, max_fold_change=peak, worst_fold_edge=crease)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('garment')
    parser.add_argument('--fold-degrees', type=float, default=45.)
    args = parser.parse_args()
    with np.load(args.garment, allow_pickle=False) as mesh:
        print(json.dumps(measure(mesh['rest'], mesh['pose'], mesh['faces'],
                                 args.fold_degrees), indent=2, allow_nan=False))
