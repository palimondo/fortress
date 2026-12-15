# flat_arrays -- the array vocabulary of the scalar-Python microGPT:
# explorations/java-baseline/FlatArrays.java method for method, in plain
# CPython over lists of floats.  A matrix is row-major in a list, at an offset
# where it is one of the nine views of the parameter vector.  Every function
# writes into a list that the caller owns and allocates nothing.
#
# Arithmetic: each element is computed by the operations of the Java (and so
# of the Fortress source), in its order.  Every sum is an explicit loop, left
# to right from 0.0, never the builtin sum(), whose summation of floats is not
# a plain left fold in every CPython.


# x DOT y: the sum of the n products, left to right from 0.0.
def dot(x, xo, y, yo, n):
    s = 0.0
    for j in range(n):
        s += x[xo + j] * y[yo + j]
    return s


# SUM x: left to right from 0.0.
def vsum(x, xo, n):
    s = 0.0
    for j in range(n):
        s += x[xo + j]
    return s


# BIG MAX x, as Java's Math.max on doubles that are not NaN.
def vmax(x, xo, n):
    m = x[xo]
    for j in range(1, n):
        e = x[xo + j]
        if e > m:
            m = e
    return m


# gather(wte, ids) + gather(wpe, pos): out[i,] = A[ka[i],] + B[kb[i],]
def gather_add(out, a, a_off, ka, b, b_off, kb, n, c):
    for i in range(n):
        ra = a_off + ka[i] * c
        rb = b_off + kb[i] * c
        ro = i * c
        for j in range(c):
            out[ro + j] = a[ra + j] + b[rb + j]


# transpose(onehot(ks, width)) dX: G[t,] = the sum of the rows i of dx with ks[i] = t.
def onehot_t_mul(g, g_off, width, ks, dx, n, c):
    for i in range(g_off, g_off + width * c):
        g[i] = 0.0
    for i in range(n):
        rg = g_off + ks[i] * c
        rx = i * c
        for j in range(c):
            g[rg + j] += dx[rx + j]


# "a w^T": out (n x r) = a (n x c) times the transpose of W (r x c).
def mul_t(out, a, n, c, w, w_off, r):
    for i in range(n):
        ra = i * c
        for j in range(r):
            rw = w_off + j * c
            s = 0.0
            for k in range(c):
                s += a[ra + k] * w[rw + k]
            out[i * r + j] = s


# "base + a w^T": the same product, each finished sum added to base's element.
def add_mul_t(out, base, a, n, c, w, w_off, r):
    for i in range(n):
        ra = i * c
        for j in range(r):
            rw = w_off + j * c
            s = 0.0
            for k in range(c):
                s += a[ra + k] * w[rw + k]
            out[i * r + j] = base[i * r + j] + s


# "a w": out (n x c) = a (n x r) times W (r x c); row i of out accumulates
# a[i,k] times row k of W, k ascending.
def mul(out, a, n, r, w, w_off, c):
    for i in range(n):
        ro = i * c
        for j in range(c):
            out[ro + j] = 0.0
        for k in range(r):
            aik = a[i * r + k]
            rw = w_off + k * c
            for j in range(c):
                out[ro + j] += aik * w[rw + j]


# "a^T b": G (r x c) = the transpose of a (n x r) times b (n x c), written into
# the flat gradient at g_off; G[j,] accumulates a[i,j] times row i of b, i ascending.
def t_mul(g, g_off, a, n, r, b, c):
    for i in range(g_off, g_off + r * c):
        g[i] = 0.0
    for i in range(n):
        rb = i * c
        for j in range(r):
            aij = a[i * r + j]
            rg = g_off + j * c
            for t in range(c):
                g[rg + t] += aij * b[rb + t]


# a = a + b, in place
def add_into(a, b, length):
    for i in range(length):
        a[i] += b[i]


# ---------------------------------------------------- the per-head planes ----
# An activation is docs.p rows by nh.k columns; plane q = d nh + h is the p x k
# block of document d's rows and head h's columns.  The attention weights are
# planes x p x p, row-major.

# mask + (h(x) h(y)^T) / s
def heads_mul_t_scale_mask(out, mask, x, y, s, docs, p, nh, k):
    cols = nh * k
    for d in range(docs):
        for h in range(nh):
            po = (d * nh + h) * p * p
            for i in range(p):
                rx = (d * p + i) * cols + h * k
                for j in range(p):
                    ry = (d * p + j) * cols + h * k
                    dt = 0.0
                    for c in range(k):
                        dt += x[rx + c] * y[ry + c]
                    out[po + i * p + j] = mask[i * p + j] + dt / s


# h(x) h(y)^T
def heads_mul_t(out, x, y, docs, p, nh, k):
    cols = nh * k
    for d in range(docs):
        for h in range(nh):
            po = (d * nh + h) * p * p
            for i in range(p):
                rx = (d * p + i) * cols + h * k
                for j in range(p):
                    ry = (d * p + j) * cols + h * k
                    dt = 0.0
                    for c in range(k):
                        dt += x[rx + c] * y[ry + c]
                    out[po + i * p + j] = dt


# u(a h(y)): on every plane, a (p x p) times y's plane (p x k)
def heads_mul(out, a, y, docs, p, nh, k):
    cols = nh * k
    for d in range(docs):
        for h in range(nh):
            po = (d * nh + h) * p * p
            for i in range(p):
                ro = (d * p + i) * cols + h * k
                for c in range(k):
                    out[ro + c] = 0.0
                for j in range(p):
                    aij = a[po + i * p + j]
                    ry = (d * p + j) * cols + h * k
                    for c in range(k):
                        out[ro + c] += aij * y[ry + c]


# u(a^T h(y)): on every plane, the transpose of a (p x p) times y's plane (p x k)
def heads_t_mul(out, a, y, docs, p, nh, k):
    cols = nh * k
    for d in range(docs):
        for h in range(nh):
            po = (d * nh + h) * p * p
            for j in range(p):
                ro = (d * p + j) * cols + h * k
                for c in range(k):
                    out[ro + c] = 0.0
            for i in range(p):
                ry = (d * p + i) * cols + h * k
                for j in range(p):
                    aij = a[po + i * p + j]
                    ro = (d * p + j) * cols + h * k
                    for c in range(k):
                        out[ro + c] += aij * y[ry + c]
