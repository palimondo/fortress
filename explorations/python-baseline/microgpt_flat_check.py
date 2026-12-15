# microgpt_flat_check -- the full check of the scalar-Python microGPT: the 40
# checks of explorations/run-c4/src/MicroGptFlatCheck.fss, as
# explorations/java-baseline/MicroGptFlatCheck.java makes them, against the
# same reference files with the same tolerances.  Any FAIL ends the run with
# status 1.  Run from explorations/run-c4/src.

import math
import time

import flat_data
import microgpt_flat as mg
import microgpt_flat_quick as q

goldens_dir = q.goldens_dir
tol_loss, tol_grad, tol_fd = 1e-12, 1e-12, 1e-8
report = q.report
max_abs_diff = q.max_abs_diff


# central differences, eps 1e-6, at the golden indices
def check_fd(tag, path, bk, g, p0):
    eps = 1e-6
    scratch = [0.0] * len(p0)
    worst = 0.0
    for row in flat_data.read_lines(path):
        nums = flat_data.numbers_of(row)
        idx = int(math.ceil(nums[0]))
        pp = list(p0); pp[idx] = p0[idx] + eps
        pm = list(p0); pm[idx] = p0[idx] - eps
        lp = mg.step(pp, bk, scratch)
        lm = mg.step(pm, bk, scratch)
        fd = (lp - lm) / (2 * eps)
        diff = abs(fd - g[idx])
        worst = max(worst, diff)
        report('%s P[%d] backprop %r fd %r (golden fd %r)' % (tag, idx, g[idx], fd, nums[2]), diff, tol_fd)
    report(tag + ' worst |fd - backprop|', worst, tol_fd)


def run():
    print('MicroGptFlat checks (scalar Python) | threads 1 | tolerances: loss %r grad %r fd %r' % (tol_loss, tol_grad, tol_fd))
    wall0 = time.perf_counter()
    corpus = mg.corpus
    np_ = mg.n_params()
    p0 = flat_data.load_params('../../apl/reference/dzaima/w', mg.mat_name, 9, np_)
    report('loader: max |P - P0| over 4192', max_abs_diff(p0, flat_data.read_vector(goldens_dir + '/P0.txt', 4192)), 0.0)
    report('corpus: max |row - golden| over documents 0..15', q.corpus_diff(flat_data.read_lines(goldens_dir + '/corpus_first16.txt')), 0.0)
    # 1. batch 1, five Adam steps from the committed weights on documents 0..4
    losses = flat_data.read_vector(goldens_dir + '/losses_batch1_5steps.txt', 5)
    p = list(p0); m = [0.0] * np_; v = [0.0] * np_; g = [0.0] * np_; g0 = [0.0] * np_
    for s in range(5):
        t0 = time.perf_counter()
        l = mg.step(p, [s], g)
        if s == 0:
            g0[:] = g
        mg.adam(p, m, v, g, s + 1, mg.learning_rate(s))
        if s == 0:
            report('step 0 batch 1: max |gradient - golden| over 4192', max_abs_diff(g0, flat_data.read_vector(goldens_dir + '/grad_step0.txt', 4192)), tol_grad)
            report('step 0 batch 1: max |P after Adam - golden| over 4192', max_abs_diff(p, flat_data.read_vector(goldens_dir + '/P_after_adam.txt', 4192)), tol_grad)
            report('step 0 batch 1: zero gradient entries - 464', abs(1.0 * q.zero_count(g0) - 464.0), 0.0)
        report('batch 1 step %d loss %r vs %r (%s ms)' % (s + 1, l, losses[s], (time.perf_counter() - t0) * 1e3), abs(l - losses[s]), tol_loss)
    # 2. batch 4 on documents 0..3 from the initial weights
    b4 = flat_data.read_vector(goldens_dir + '/batch4.txt', 9)
    g4 = [0.0] * np_; gd = [0.0] * np_
    t4 = time.perf_counter()
    l4 = mg.step(p0, [0, 1, 2, 3], g4)
    report('batch 4 loss %r vs golden %r (%s ms)' % (l4, b4[0], (time.perf_counter() - t4) * 1e3), abs(l4 - b4[0]), tol_loss)
    singles = [0.0] * 4
    for d in range(4):
        ld = mg.step(p0, [d], gd)
        singles[d] = ld
        report('batch 4: single-document loss %r vs golden %r (document %d)' % (ld, b4[1 + d], d), abs(ld - b4[1 + d]), tol_loss)
    num = 0.0; den = 0.0
    for d in range(4):
        num += singles[d] * (1.0 * corpus.length(d)); den += 1.0 * corpus.length(d)
    weighted = num / den
    report('batch 4 loss vs token-weighted mean of single-document losses %r' % weighted, abs(l4 - weighted), tol_loss)
    # 3. finite differences at the eleven golden indices, central, eps 1e-6
    check_fd('fd doc 0', goldens_dir + '/fd_doc0.txt', [0], g0, p0)
    check_fd('fd batch 4', goldens_dir + '/fd_batch4.txt', [0, 1, 2, 3], g4, p0)
    print('total %s ms' % ((time.perf_counter() - wall0) * 1e3))
    q.verdict('microgpt_flat_check')


if __name__ == '__main__':
    run()
