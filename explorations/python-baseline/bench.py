# bench -- the step's time of the scalar-Python microGPT, by the method of
# explorations/java-baseline/python-comparison.md, section 4, for the pure
# Python row: train from the committed weights at batch 1 on documents 0, 1,
# 2, ... with a timer (time.perf_counter) around each step and its Adam
# update; drop the first `dropped` steps; report the mean of the rest, with
# the median, quantiles and extremes beside it.  Every step computes the 16
# padded positions.  Run from explorations/run-c4/src.
#   python3 bench.py [steps] [dropped]     default 320 and 20

import sys
import time

import flat_data
import microgpt_flat as mg


def main():
    steps = int(sys.argv[1]) if len(sys.argv) > 1 else 320
    dropped = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    np_ = mg.n_params()
    p = flat_data.load_params(mg.weights_dir, mg.mat_name, 9, np_)
    m = [0.0] * np_
    v = [0.0] * np_
    g = [0.0] * np_
    times = []
    losses = []
    clock = time.perf_counter
    for s in range(steps):
        b = mg.keys_from(1, s)
        lr = mg.learning_rate(s % mg.n_steps)
        t0 = clock()
        l = mg.step(p, b, g)
        mg.adam(p, m, v, g, s + 1, lr)
        t1 = clock()
        times.append((t1 - t0) * 1e3)
        losses.append(l)
    print('first five losses: ' + ' '.join(repr(x) for x in losses[:5]))
    print('loss at step %d: %r' % (steps, losses[-1]))
    kept = times[dropped:]
    srt = sorted(kept)
    q = lambda f: srt[min(len(srt) - 1, int(f * len(srt)))]
    print('steps %d, first %d dropped, %d timed, positions 16' % (steps, dropped, len(kept)))
    print('first %d steps: mean %.3f ms' % (dropped, sum(times[:dropped]) / max(1, dropped)))
    print('MEAN step with Adam: %.3f ms' % (sum(kept) / len(kept)))
    print('median %.3f, p05 %.3f, p25 %.3f, p75 %.3f, p95 %.3f, min %.3f, max %.3f ms'
          % (q(0.5), q(0.05), q(0.25), q(0.75), q(0.95), srt[0], srt[-1]))


if __name__ == '__main__':
    main()
