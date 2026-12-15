# microgpt_flat_quick -- the quick check of the scalar-Python microGPT: the 7
# checks of explorations/run-c4/src/MicroGptFlatQuick.fss, as
# explorations/java-baseline/MicroGptFlatQuick.java makes them, against the
# same reference files with the same tolerances.  Any FAIL ends the run with
# status 1.  Run from explorations/run-c4/src.

import sys
import time

import flat_data
import microgpt_flat as mg

goldens_dir = '../../run-c/goldens'
tol_loss, tol_grad = 1e-12, 1e-12

passed = 0
failed = 0


def report(name, diff, tol):
    global passed, failed
    ok = diff <= tol
    if ok:
        passed += 1
    else:
        failed += 1
    print('%s: diff %r %s' % (name, diff, 'PASS' if ok else 'FAIL'))


def max_abs_diff(a, b):
    d = abs(a[0] - b[0])
    for i in range(1, len(a)):
        d = max(d, abs(a[i] - b[i]))
    return d


# the line is "name len t0 .. t16"
def corpus_diff(lines):
    worst = 0.0
    for d in range(16):
        nums = flat_data.numbers_of(lines[d][lines[d].index(' ') + 1:])
        row = abs(nums[0] - 1.0 * mg.corpus.length(d))
        for j in range(17):
            row = max(row, abs(nums[1 + j] - 1.0 * mg.corpus.token(d, j)))
        worst = max(worst, row)
    return worst


def zero_count(g):
    return sum(1 for e in g if e == 0.0)


def verdict(name):
    print('VERDICT: %d PASS, %d FAIL of %d%s' % (passed, failed, passed + failed, ' -- ALL PASS' if failed == 0 else ' -- FAILED'))
    if failed > 0:
        print('%s: %d check(s) failed' % (name, failed), file=sys.stderr)
        sys.exit(1)


def run():
    print('MicroGptFlat quick checks (scalar Python, two steps) | threads 1 | tolerances: loss %r grad %r' % (tol_loss, tol_grad))
    wall0 = time.perf_counter()
    np_ = mg.n_params()
    p0 = flat_data.load_params('../../apl/reference/dzaima/w', mg.mat_name, 9, np_)
    report('loader: max |P - P0| over 4192', max_abs_diff(p0, flat_data.read_vector(goldens_dir + '/P0.txt', 4192)), 0.0)
    report('corpus: max |row - golden| over documents 0..15', corpus_diff(flat_data.read_lines(goldens_dir + '/corpus_first16.txt')), 0.0)
    losses = flat_data.read_vector(goldens_dir + '/losses_batch1_5steps.txt', 5)
    g0 = [0.0] * np_
    g1 = [0.0] * np_
    t0 = time.perf_counter()
    l0 = mg.step(p0, [0], g0)
    report('batch 1 step 1 loss %r vs %r (%s ms)' % (l0, losses[0], (time.perf_counter() - t0) * 1e3), abs(l0 - losses[0]), tol_loss)
    report('step 0 batch 1: max |gradient - golden| over 4192', max_abs_diff(g0, flat_data.read_vector(goldens_dir + '/grad_step0.txt', 4192)), tol_grad)
    report('step 0 batch 1: zero gradient entries - 464', abs(1.0 * zero_count(g0) - 464.0), 0.0)
    p1 = list(p0)
    mg.adam(p1, [0.0] * np_, [0.0] * np_, g0, 1, mg.learning_rate(0))
    report('step 0 batch 1: max |P after Adam - golden| over 4192', max_abs_diff(p1, flat_data.read_vector(goldens_dir + '/P_after_adam.txt', 4192)), tol_grad)
    t1 = time.perf_counter()
    l1 = mg.step(p1, [1], g1)
    report('batch 1 step 2 loss %r vs %r (%s ms)' % (l1, losses[1], (time.perf_counter() - t1) * 1e3), abs(l1 - losses[1]), tol_loss)
    print('total %s ms' % ((time.perf_counter() - wall0) * 1e3))
    verdict('microgpt_flat_quick')


if __name__ == '__main__':
    run()
