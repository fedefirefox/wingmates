"""Require a process exit code, ordered gameplay events, a terminal pass line and a clean log.
python check_run.py process.json report.txt game.log --mode Walk --event Spawn --event Land --pass-line "PASS stage 2"
Use an isolated run folder. Process JSON must have integer exit and string mode fields.
"""
import argparse
import json
from pathlib import Path

FATAL = ('Fatal error!', 'Unhandled Exception:', 'LowLevelFatalError', 'Assertion failed:')


def audit(process, report, log, mode, events, end):
    if not mode or not end.strip() or not events or not all(s.strip() for s in events):
        raise ValueError('Specify a mode, nonempty markers and a final line')
    errors = []
    if process.get('mode') != mode:
        errors.append('Wrong process mode')
    if type(process.get('exit')) is not int or process['exit'] != 0:
        errors.append('Missing or unsuccessful exit')
    lines = report.rstrip().splitlines()
    if not lines or lines[-1].strip() != end.strip():
        errors.append('Missing terminal pass line')
    pos = 0
    for i, marker in enumerate(events, 1):
        at = report.find(marker, pos)
        if at < 0:
            errors.append(f'Missing or out-of-order marker {i}')
            break
        pos = at + len(marker)
    for n, line in enumerate(log, 1):
        if any(m in line for m in FATAL):
            errors.append(f'Fatal log marker at line {n}')
            break
    return errors


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('process', 'report', 'log'):
        p.add_argument(key, type=Path)
    p.add_argument('--mode', required=True)
    p.add_argument('--event', action='append', required=True)
    p.add_argument('--pass-line', required=True)
    args = p.parse_args()
    record = json.loads(args.process.read_text(encoding='utf-8-sig'))
    with args.log.open(encoding='utf-8-sig', errors='replace') as stream:
        issues = audit(record, args.report.read_text(encoding='utf-8-sig'), stream,
                       args.mode, args.event, args.pass_line)
    if issues:
        raise SystemExit('\n'.join(issues))
    print('Run markers passed. Review gameplay and frame pacing separately.')
