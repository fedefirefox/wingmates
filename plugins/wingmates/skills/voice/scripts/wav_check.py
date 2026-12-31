"""Measure peak, RMS, hot samples and seam steps on a local 16-bit PCM WAV.
python wav_check.py cue.wav
Use the seam comparison only for intended loops. This does not edit, play or upload audio.
"""
import argparse
import json
import wave
import numpy as np


def measure(samples, rate):
    """Frames by channels, normalized to [-1, 1]."""
    if samples.ndim != 2 or len(samples) < 2 or rate <= 0:
        raise ValueError('Expected at least two frames of audio')
    step = np.abs(np.diff(samples, axis=0)).max(axis=1)
    usual = float(np.percentile(step, 99))
    seam = float(np.abs(samples[0] - samples[-1]).max())
    return dict(seconds=len(samples)/rate, channels=samples.shape[1],
                rms=float(np.sqrt((samples**2).mean())), peak=float(np.abs(samples).max()),
                hot_samples=int((np.abs(samples) > .999).sum()),
                seam=seam, regular_step_p99=usual, review_loop=seam > 1.5 * usual)


def read(path):
    with wave.open(str(path), 'rb') as w:
        if w.getsampwidth() != 2 or w.getcomptype() != 'NONE':
            raise ValueError('Expected uncompressed 16-bit PCM')
        frames = w.getnframes()
        x = np.frombuffer(w.readframes(frames), '<i2').reshape(-1, w.getnchannels())
        if len(x) != frames:
            raise ValueError('Truncated WAV')
        return measure(x.astype(np.float32)/32768, w.getframerate())


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('path')
    print(json.dumps(read(p.parse_args().path), indent=2))
