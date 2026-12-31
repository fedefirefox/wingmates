"""Compare abrupt changes in strand curvature before touching the hair material.

Input is a numeric .npy array [strand, ordered point, xyz] with matching point
spacing across comparisons. Score = norm of the second difference of three unit
tangents. This dimensionless score is neither an angle nor a beauty threshold.
"""
import argparse
import json
import numpy as np


def measure(points, limit, epsilon=1e-8):
    p = np.asarray(points)
    if (p.ndim != 3 or p.shape[2] != 3 or p.shape[1] < 4 or not len(p)
            or p.dtype.kind not in 'iuf'):
        raise ValueError('Expected numeric [strands, at least four points, 3]')
    if not 0 < limit <= 4 or not np.isfinite(epsilon) or epsilon < 0:
        raise ValueError('Expected a score limit in (0, 4] and nonnegative minimum length')
    count = flagged = skipped = 0
    peak, strand, start = -1., None, None
    for offset in range(0, len(p), 1024):
        block = p[offset:offset+1024].astype(float)
        if not np.isfinite(block).all():
            raise ValueError('Invalid coordinate')
        delta = np.diff(block, axis=1)
        lengths = np.linalg.norm(delta, axis=2)
        valid = np.flatnonzero(lengths.min(axis=1) > epsilon)
        skipped += len(block) - len(valid)
        if not len(valid):
            continue
        tangents = delta[valid] / lengths[valid, :, None]
        scores = np.linalg.norm(np.diff(tangents, n=2, axis=1), axis=2)
        if not np.isfinite(scores).all():
            raise ValueError('Coordinate range too large')
        count += scores.size
        flagged += int(np.count_nonzero(scores > limit))
        if scores.max() > peak:
            row, col = np.unravel_index(scores.argmax(), scores.shape)
            peak = float(scores[row, col])
            strand, start = offset + int(valid[row]), int(col)
    if not count:
        raise ValueError('All strands contain collapsed segments')
    return dict(strands=len(p), skipped_strands=skipped, windows=count, flagged=flagged,
                percent=100*flagged/count, limit=limit, peak=peak,
                worst_strand=strand, first_point=start)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('points')
    parser.add_argument('--limit', type=float, required=True)
    parser.add_argument('--epsilon', type=float, default=1e-8)
    args = parser.parse_args()
    print(json.dumps(measure(np.load(args.points, allow_pickle=False, mmap_mode='r'),
                             args.limit, args.epsilon), indent=2, allow_nan=False))
