#!/usr/bin/env python3
"""steps.py <from> <out-file>...: the step times of the drivers' runs (run.sh steps).

For each file: the first three steps' times, then over the steady steps (step >= <from>)
the quartiles of the step's own time, of Adam's, and of the two together, in microseconds,
and the losses of steps 1 and 2 (the quick check's goldens: 3.365966947584851 and
3.4242727838717717).  A file whose run did not end with rc=0 is reported as such."""
import re, sys

def q(xs, f):
    xs = sorted(xs); h = (len(xs) - 1) * f; lo = int(h); hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (h - lo) * (xs[hi] - xs[lo])

def main():
    frm = int(sys.argv[1])
    for path in sys.argv[2:]:
        rows, rc, head = [], None, []
        for line in open(path, errors='replace'):
            m = re.match(r'step (\d+) loss (\S+) step_us (\d+) adam_us (\d+)', line)
            if m:
                rows.append((int(m.group(1)), float(m.group(2)), int(m.group(3)), int(m.group(4))))
            elif line.startswith('rc='):
                rc = line.strip()
            elif line.startswith(('machine:', 'variant', 'load after')):
                head.append(line.strip())
        name = path.rsplit('/', 1)[-1]
        if not rows:
            print(f'{name}: no steps, {rc}'); continue
        steady = [r for r in rows if r[0] >= frm]
        st = [r[2] for r in steady]; ad = [r[3] for r in steady]; both = [r[2] + r[3] for r in steady]
        first = ' '.join(f'{r[2] + r[3]}' for r in rows[:3])
        fmt = lambda xs: f'q1 {q(xs, .25):.0f} median {q(xs, .5):.0f} q3 {q(xs, .75):.0f} min {min(xs)}'
        l2 = repr(rows[1][1]) if len(rows) > 1 else '-'
        print(f'{name}: {len(rows)} steps, {rc}; first three (us) {first}; losses 1,2 {rows[0][1]!r} {l2}')
        print(f'  steady steps {frm}..{rows[-1][0]} ({len(steady)}): step+adam {fmt(both)}')
        print(f'    step {fmt(st)}; adam {fmt(ad)}')
        for h in head:
            print('  ' + h)

main()
