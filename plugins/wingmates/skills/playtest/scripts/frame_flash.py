"""Find bright pops and dark dropouts within one clip. Python, NumPy and FFmpeg.

python frame_flash.py lake.mp4 --ffmpeg ffmpeg --threshold 35
Report the strongest tile per flagged frame, counting from zero. The 320 by 180
analysis grid uses complete 8 by 8 tiles. Coordinates are in this grid, not source pixels.
"""
import argparse
from pathlib import Path
import subprocess
import numpy as np


def flashes(frames, threshold):
    if not np.isfinite(threshold) or not 0 < threshold <= 255:
        raise ValueError('Use a threshold between 0 (exclusive) and 255')
    before = middle = None
    count = 0
    for i, frame in enumerate(frames):
        a = np.asarray(frame)
        if a.shape != (180, 320) or a.dtype != np.uint8:
            raise ValueError('Expected 320 by 180, unsigned 8-bit luminance')
        after = a[:176].reshape(22,8,40,8).mean((1,3))
        if before is not None:
            # A spike must be brighter than both neighbours or darker than both.
            left, right = middle-before, middle-after
            score = np.maximum(np.minimum(left,right), np.minimum(-left,-right))
            y, x = np.unravel_index(score.argmax(), score.shape)
            if score[y,x] >= threshold:
                yield i-1, int(x)*8, int(y)*8, float(score[y,x])
        before, middle = middle, after
        count += 1
    if count < 3:
        raise ValueError('Need three consecutive frames')


def decode(path, ffmpeg):
    video = Path(path).resolve(strict=True)
    if not video.is_file() or video.suffix.lower() not in {'.mp4','.mov','.mkv','.webm'}:
        raise ValueError('Choose a local gameplay video')
    cmd = [ffmpeg, '-nostdin', '-loglevel', 'error', '-xerror', '-protocol_whitelist', 'file,pipe',
           '-threads','1','-filter_threads','1','-i',str(video),'-map','0:v:0','-an','-sn','-dn',
           '-vf','scale=320:180:flags=area,format=gray','-fps_mode','passthrough','-f','rawvideo','-']
    size = 180*320
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        try:
            while raw := proc.stdout.read(size):
                if len(raw) != size:
                    raise ValueError('Incomplete frame from FFmpeg')
                yield np.frombuffer(raw, dtype=np.uint8).reshape(180,320)
            if proc.wait():
                raise RuntimeError('FFmpeg could not decode the entire clip')
        finally:
            if proc.poll() is None:
                proc.terminate()


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('clip')
    cli.add_argument('--ffmpeg', default='ffmpeg')
    cli.add_argument('--threshold', type=float, required=True)
    args = cli.parse_args()
    print('frame,x,y,contrast')
    for item in flashes(decode(args.clip, args.ffmpeg), args.threshold):
        print(*item, sep=',')
