#!/usr/bin/env python3
"""Reads packages.txt and prints a live-build package list.

For each line, picks the first available package of 'a|b|c' alternatives and skips packages that do not
exist in the target Debian release (printing a warning to stderr).

Usage: filter-packages.py packages.txt [--check] [-- apt-cache options...]
Without --check, no availability test is made and the first alternative is used.
"""
import subprocess, sys

args = sys.argv[1:]
src = args[0]
check = '--check' in args
opts = args[args.index('--') + 1:] if '--' in args else []


def available(pkg):
    r = subprocess.run(['apt-cache'] + opts + ['policy', pkg], capture_output=True, text=True)
    for line in r.stdout.splitlines():
        if line.strip().startswith('Candidate:'):
            return line.split(':', 1)[1].strip() not in ('', '(none)')
    return False


kept, skipped = [], []
for raw in open(src):
    line = raw.strip()
    if not line or line.startswith('#'):
        continue
    alts = [a.strip() for a in line.split('|')]
    if not check:
        kept.append(alts[0])
        continue
    for a in alts:
        if available(a):
            kept.append(a)
            break
    else:
        skipped.append(line)

print('\n'.join(kept))
for s in skipped:
    sys.stderr.write('W: package not available in this release, skipped: %s\n' % s)
sys.stderr.write('Package list: %d kept, %d skipped\n' % (len(kept), len(skipped)))
