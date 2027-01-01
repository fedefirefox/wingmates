"""Locate persistent, local changes during a continuous approach. Requires NumPy.

python lod_steps.py approach.mp4 --fps 60 --ffmpeg ffmpeg
Supply the actual constant capture rate. Coordinates are cell centres in the
160 by 90 analysis grid, normalized from the upper left. Review the original
frames. A score measures image change, not its cause or a universal pass mark.
"""
import argparse
from collections import deque
import heapq
import json
import math
from pathlib import Path
import subprocess

import numpy as np


def decode(path, ffmpeg):
    video = Path(path).resolve(strict=True)
    if not video.is_file() or video.suffix.lower() not in {'.mp4', '.mov', '.mkv', '.webm'}:
        raise ValueError('Choose a local gameplay clip')
    cmd = [ffmpeg, '-nostdin', '-v', 'error', '-xerror', '-protocol_whitelist', 'file,pipe',
           '-threads', '1', '-filter_threads', '1', '-i', str(video), '-map', '0:v:0',
           '-an', '-sn', '-dn', '-vf', 'scale=160:90:flags=area,format=rgb24',
           '-fps_mode', 'passthrough', '-f', 'rawvideo', '-']
    size = 160 * 90 * 3
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        try:
            while raw := proc.stdout.read(size):
                if len(raw) != size:
                    raise ValueError('Incomplete RGB frame')
                yield np.frombuffer(raw, np.uint8).reshape(90, 160, 3)
            if proc.wait():
                raise RuntimeError('FFmpeg failed to decode the complete take')
        finally:
            if proc.poll() is None:
                proc.kill()


def scan(frames, fps, top=8):
    """Keep eight neighboring differences on each side of the tested step."""
    if not math.isfinite(fps) or fps <= 0 or not 1 <= top <= 100:
        raise ValueError('Use a positive frame rate and 1 to 100 results')
    window, diffs = deque(maxlen=18), deque(maxlen=17)
    peaks, total, count, n = [], 0., 0, 0
    for n, raw in enumerate(frames, 1):
        rgb = np.asarray(raw)
        if rgb.dtype != np.uint8 or rgb.shape != (90, 160, 3):
            raise ValueError('Expected a 160 by 90 RGB byte grid')
        grid = rgb.astype(np.float32)
        if window:
            diffs.append(np.abs(grid - window[-1]).max(axis=2))
        window.append(grid)
        if len(window) < 18:
            continue
        # Remove common exposure changes. Reject ordinary motion and flashes.
        delta = window[9] - window[8]
        delta -= np.median(delta, axis=(0, 1))
        jump = np.abs(delta).max(axis=2)
        local = np.stack([d for i, d in enumerate(diffs) if i != 8])
        candidate = (jump > 4) & (jump > 2.2 * local.max(axis=0))
        if not candidate.any():
            continue
        keep = jump[candidate] > 5 * np.median(local[:, candidate], axis=0) + 1
        sustained = sum(window[i][candidate] - window[i-4][candidate] for i in range(9, 13)) / 4
        # The persistent change must have the same direction as the step.
        axis = np.abs(delta[candidate]).argmax(axis=1)
        idx = (np.arange(len(axis)), axis)
        keep &= sustained[idx] * np.sign(delta[candidate][idx]) > .65 * jump[candidate]
        if not keep.any():
            continue
        y, x = (a[keep] for a in np.nonzero(candidate))
        weights = jump[y, x]
        k, strength = weights.argmax(), float(weights.sum())
        total += strength
        count += 1
        # n counts frames already read. The first changed frame is zero-based.
        item = (strength, n - 9, int(x[k]), int(y[k]), len(x))
        heapq.heappush(peaks, item)
        if len(peaks) > top:
            heapq.heappop(peaks)
    if n < 18:
        raise ValueError('Need at least 18 frames, including handles around the transition')
    return dict(frames=n, tested=n-17, flagged=count, score_per_second=total*fps/(n-17),
                peaks=[dict(frame=i, seconds=i/fps, x=(x+.5)/160, y=(y+.5)/90,
                            cells=cells, score=s)
                       for s, i, x, y, cells in sorted(peaks, reverse=True)])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('clip')
    parser.add_argument('--fps', type=float, required=True)
    parser.add_argument('--ffmpeg', default='ffmpeg')
    parser.add_argument('--top', type=int, default=8)
    args = parser.parse_args()
    print(json.dumps(scan(decode(args.clip, args.ffmpeg), args.fps, args.top), indent=2))
