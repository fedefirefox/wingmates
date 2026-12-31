"""Check Blender single-take binary FBX timing before Unreal import.
python fbx_timing.py stride.fbx --fps 30 --intervals 24
Intervals count elapsed frame steps (end minus start). This is a targeted probe, not an FBX parser.
"""
import argparse
import json
import math
from pathlib import Path
import struct

TICKS = 46186158000
RATE = b'CustomFrameRateS\x06\0\0\0doubleS\x06\0\0\0NumberS\0\0\0\0D'
TIME = b'S\x05\0\0\0KTimeS\x04\0\0\0TimeS\0\0\0\0L'


def field(data, marker, fmt):
    # Blender can write a zero-valued template before the take.
    offset = data.rfind(marker)
    if offset < 0 or offset + len(marker) + 8 > len(data):
        raise ValueError('Missing or truncated timing field. Inspect the FBX in the editor.')
    return struct.unpack_from('<' + fmt, data, offset + len(marker))[0]


def measure(data):
    if not data.startswith(b'Kaydara FBX Binary'):
        raise ValueError('Expected a Blender binary FBX')
    fps = field(data, RATE, 'd')
    duration = (field(data, b'LocalStop'+TIME, 'q') - field(data, b'LocalStart'+TIME, 'q')) / TICKS
    if not math.isfinite(fps) or fps <= 0 or duration <= 0:
        raise ValueError('Unsupported frame rate or nonpositive length')
    return {'fps': fps, 'seconds': duration, 'intervals': round(duration * fps)}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('clip', type=Path)
    p.add_argument('--fps', type=float, required=True)
    p.add_argument('--intervals', type=int, required=True)
    args = p.parse_args()
    if not math.isfinite(args.fps) or args.fps <= 0 or args.intervals <= 0:
        p.error('Expected positive frame rate and interval count')
    info = measure(args.clip.read_bytes())
    print(json.dumps(info))
    if (abs(info['fps'] - args.fps) > .001 or info['intervals'] != args.intervals
            or abs(info['seconds'] - args.intervals / args.fps) > .00001):
        raise SystemExit('Check frame rate and take length before import')
