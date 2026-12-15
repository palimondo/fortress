# microgpt_flat -- the flat microGPT program in scalar CPython: the twin of
# explorations/java-baseline/MicroGptFlat.java, which is
# explorations/run-c4/src/MicroGptFlat.fss line for line.  Floats in lists,
# plain loops, one thread, the hand-written backward pass, 16 padded positions,
# the same Adam and hyperparameters; no NumPy, no array module, no C
# extension.  Each function is named after the Java method (and so the model
# line) that it stands for.  Run from explorations/run-c4/src: the paths are
# those of the Fortress program, relative.

import math
import sys
import time

import flat_arrays as fa
import flat_data

sqrt = math.sqrt

# ---------------------------------------------------- hyperparameters ----
n_embd, block_size, n_head, head_dim, vocab_size, bos_id = 16, 16, 4, 4, 27, 26
epsilon, lr0, beta1, beta2, epsilon_A = 1e-5, 0.01, 0.85, 0.99, 1e-8
n_steps = 1000
corpus_path = '../../apl/reference/dzaima/docs.txt'
weights_dir = '../../apl/reference/dzaima/w'


# ------------------------------------- rmsn, sm and their backward ----
# Each works on one row: n elements of x at xo, written to out at oo.

def rmsn(out, oo, x, xo, n):
    r = sqrt(epsilon + fa.dot(x, xo, x, xo, n) / n)
    for j in range(n):
        out[oo + j] = x[xo + j] / r


# out may be z itself.
def sm(out, oo, z, zo, n):
    mx = fa.vmax(z, zo, n)
    exp = math.exp
    for j in range(n):
        out[oo + j] = exp(z[zo + j] - mx)
    s = fa.vsum(out, oo, n)
    for j in range(n):
        out[oo + j] /= s


mask = [(-1e10 if j > i else 0.0) for i in range(block_size) for j in range(block_size)]


# out holds y between the two loops, so it must not be dy or x.
def rmsn_b(out, oo, dy, dyo, x, xo, n):
    r = sqrt(epsilon + fa.dot(x, xo, x, xo, n) / n)
    for j in range(n):
        out[oo + j] = x[xo + j] / r
    c = fa.dot(out, oo, dy, dyo, n) / n
    for j in range(n):
        out[oo + j] = (dy[dyo + j] - out[oo + j] * c) / r


# with the "/ SQRT (1.0 headDim)" of line 66 applied to each element as written
def sm_b(out, oo, p, po, dy, dyo, n, s):
    pdy = fa.dot(p, po, dy, dyo, n)
    for j in range(n):
        out[oo + j] = (p[po + j] * (dy[dyo + j] - pdy)) / s


# rows(f, m): f on every row, the results stacked.
def rows_rmsn(out, x, n, d):
    for i in range(n):
        rmsn(out, i * d, x, i * d, d)


def rows_sm(out, z, n, d):
    for i in range(n):
        sm(out, i * d, z, i * d, d)


def rows_rmsn_b(out, dy, x, n, d):
    for i in range(n):
        rmsn_b(out, i * d, dy, i * d, x, i * d, d)


def rows_sm_b(out, p, dy, n, d, s):
    for i in range(n):
        sm_b(out, i * d, p, i * d, dy, i * d, d, s)


# --------------------------------------------- one vector, nine views ----
def mat_name(i):
    return ('wte', 'wpe', 'lm_head', 'attn_wq', 'attn_wk', 'attn_wv', 'attn_wo', 'mlp_fc1')[i] if i < 8 else 'mlp_fc2'


def mat_rows(i):
    return vocab_size if (i == 0 or i == 2) else 4 * n_embd if i == 7 else n_embd


def mat_cols(i):
    return 4 * n_embd if i == 8 else n_embd


def mat_count(i):
    return mat_rows(i) * mat_cols(i)


def mat_offset(i):
    s = 0
    for j in range(i):
        s += mat_count(j)
    return s


WTE, WPE, LM, WQ, WK, WV, WO, F1, F2, N_PARAMS = (mat_offset(i) for i in range(10))


def n_params():
    return N_PARAMS


# ------------------------------- the corpus as one padded integer matrix ----
corpus = flat_data.load_corpus(corpus_path, block_size, bos_id)


# ----------------------------------------------------------- the step ----
# The lists of one step at one batch size, allocated once and reused.
class Work:
    def __init__(self, docs):
        self.docs = docs
        n = self.n = docs * block_size
        planes = docs * n_head * block_size * block_size
        E, M, V = n_embd, 4 * n_embd, vocab_size
        self.ids = [0] * n; self.tg = [0] * n; self.pos = [0] * n
        self.vm = [0.0] * n; self.lp = [0.0] * n
        for name in ('x', 'xp', 'x1', 'q', 'k', 'v', 'hc', 'x2', 'x3', 'x4',
                     'dX4', 'dX3', 'dX2', 'dh', 'dV', 'dQ', 'dK', 'dX1', 'tn', 'dXp', 'dX'):
            setattr(self, name, [0.0] * (n * E))
        for name in ('a', 't3', 'dS'):
            setattr(self, name, [0.0] * planes)
        for name in ('m0', 'mr', 'dM0'):
            setattr(self, name, [0.0] * (n * M))
        self.pr = [0.0] * (n * V); self.dL = [0.0] * (n * V)


_work = None


def work(docs):
    global _work
    if _work is None or _work.docs != docs:
        _work = Work(docs)
    return _work


# MicroGptFlat.fss:51-72, step: keys -> loss, and the flat gradient written
# into g in the layout of p.  One statement for each statement of the Java.
def step(p, b, g):
    w = work(len(b))
    n, docs, E, T, H, K, V, M = w.n, w.docs, n_embd, block_size, n_head, head_dim, vocab_size, 4 * n_embd
    sqrtK = sqrt(1.0 * head_dim)
    # :52  ids, tg, vm, nv, pos
    corpus.tokens(b, 0, w.ids); corpus.tokens(b, 1, w.tg); corpus.valid(b, w.vm); corpus.positions(b, w.pos)
    nv = fa.vsum(w.vm, 0, n)

    # -- forward --
    # :57
    fa.gather_add(w.x, p, WTE, w.ids, p, WPE, w.pos, n, E)
    rows_rmsn(w.xp, w.x, n, E)
    rows_rmsn(w.x1, w.xp, n, E)
    # :58
    fa.mul_t(w.q, w.x1, n, E, p, WQ, E)
    fa.mul_t(w.k, w.x1, n, E, p, WK, E)
    fa.mul_t(w.v, w.x1, n, E, p, WV, E)
    # :59
    fa.heads_mul_t_scale_mask(w.a, mask, w.q, w.k, sqrtK, docs, T, H, K)
    rows_sm(w.a, w.a, docs * H * T, T)
    fa.heads_mul(w.hc, w.a, w.v, docs, T, H, K)
    # :60
    fa.add_mul_t(w.x2, w.xp, w.hc, n, E, p, WO, E)
    rows_rmsn(w.x3, w.x2, n, E)
    fa.mul_t(w.m0, w.x3, n, E, p, F1, M)
    m0, mr = w.m0, w.mr
    for i in range(n * M):
        e = m0[i]
        mr[i] = e if e > 0.0 else 0.0
    fa.add_mul_t(w.x4, w.x2, w.mr, n, M, p, F2, E)
    # :61
    fa.mul_t(w.pr, w.x4, n, E, p, LM, V)
    rows_sm(w.pr, w.pr, n, V)
    log = math.log
    for i in range(n):
        w.lp[i] = log(w.pr[i * V + w.tg[i]])
    loss = -fa.dot(w.vm, 0, w.lp, 0, n) / nv

    # -- backward --
    # :63
    dL, pr = w.dL, w.pr
    for i in range(n):
        di = w.vm[i] / nv
        tgi = w.tg[i]
        for j in range(V):
            dL[i * V + j] = di * (pr[i * V + j] - (1.0 if j == tgi else 0.0))
    fa.t_mul(g, LM, w.dL, n, V, w.x4, E)
    fa.mul(w.dX4, w.dL, n, V, p, LM, E)
    # :64
    fa.t_mul(g, F2, w.dX4, n, E, w.mr, M)
    fa.mul(w.dM0, w.dX4, n, E, p, F2, M)
    dM0 = w.dM0
    for i in range(n * M):
        dM0[i] *= (1.0 if m0[i] > 0.0 else 0.0)
    fa.t_mul(g, F1, w.dM0, n, M, w.x3, E)
    fa.mul(w.dX3, w.dM0, n, M, p, F1, E)
    # :65
    rows_rmsn_b(w.dX2, w.dX3, w.x2, n, E)
    fa.add_into(w.dX2, w.dX4, n * E)
    fa.t_mul(g, WO, w.dX2, n, E, w.hc, E)
    fa.mul(w.dh, w.dX2, n, E, p, WO, E)
    # :66
    fa.heads_t_mul(w.dV, w.a, w.dh, docs, T, H, K)
    fa.heads_mul_t(w.t3, w.dh, w.v, docs, T, H, K)
    rows_sm_b(w.dS, w.a, w.t3, docs * H * T, T, sqrtK)
    # :67
    fa.heads_mul(w.dQ, w.dS, w.k, docs, T, H, K)
    fa.heads_t_mul(w.dK, w.dS, w.q, docs, T, H, K)
    # :68
    fa.t_mul(g, WQ, w.dQ, n, E, w.x1, E)
    fa.t_mul(g, WK, w.dK, n, E, w.x1, E)
    fa.t_mul(g, WV, w.dV, n, E, w.x1, E)
    fa.mul(w.dX1, w.dQ, n, E, p, WQ, E)
    fa.mul(w.tn, w.dK, n, E, p, WK, E)
    fa.add_into(w.dX1, w.tn, n * E)
    fa.mul(w.tn, w.dV, n, E, p, WV, E)
    fa.add_into(w.dX1, w.tn, n * E)
    # :69
    rows_rmsn_b(w.dXp, w.dX1, w.xp, n, E)
    fa.add_into(w.dXp, w.dX2, n * E)
    rows_rmsn_b(w.dX, w.dXp, w.x, n, E)
    # :70
    fa.onehot_t_mul(g, WTE, V, w.ids, w.dX, n, E)
    fa.onehot_t_mul(g, WPE, T, w.pos, w.dX, n, E)
    # :71  every gradient above was written at its matrix's offset in g
    return loss


# ------------------- Adam: three whole-vector expressions over p, m, v ----
# Updates p, m and v in place, element by element by the Java's expressions.
def adam(p, m, v, g, t, lr):
    c1 = 1 - math.pow(beta1, t)
    c2 = 1 - math.pow(beta2, t)
    for i in range(len(p)):
        gi = g[i]
        mi = beta1 * m[i] + (1 - beta1) * gi                        # :77
        vi = beta2 * v[i] + (1 - beta2) * (gi * gi)                 # :78
        p[i] = p[i] - (lr * (mi / c1)) / (sqrt(vi / c2) + epsilon_A)  # :79
        m[i] = mi
        v[i] = vi


def learning_rate(s):
    return lr0 * (1 - (1.0 * s) / n_steps)


def keys_from(n, first):
    return [(first + i) % corpus.size() for i in range(n)]


# ----------------------------------------------------------- training ----
# MicroGptFlat.fss:85-97, run: five steps at batch 1, each with its time in ms.
def run():
    print('microgpt flat | params %d | corpus %d x %d | batch 1, 5 steps' % (n_params(), corpus.size(), block_size + 1))
    bsz = 1
    p = flat_data.load_params(weights_dir, mat_name, 9, n_params())
    m = [0.0] * n_params()
    v = [0.0] * n_params()
    g = [0.0] * n_params()
    for s in range(5):
        t0 = time.perf_counter()
        l = step(p, keys_from(bsz, s * bsz), g)
        adam(p, m, v, g, s + 1, learning_rate(s))
        print('step %d loss %r  (%s ms)' % (s + 1, l, (time.perf_counter() - t0) * 1e3))


if __name__ == '__main__':
    run()
    sys.stdout.flush()
