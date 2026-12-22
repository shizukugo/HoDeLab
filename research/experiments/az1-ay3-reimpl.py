#!/usr/bin/env python3
"""AZ-1: independent reimplementation for the blind review of the note on the Hurwitz components of the
W(E8).mu8 configurations (e)(I) and (e)(III) (rStation 115 Thm 3), with Theorem A certificates.

Run from the repository root:
    python3 research/experiments/az1-ay3-reimpl.py > research/experiments/az1-ay3-reimpl.out

Exact arithmetic only: Python integers, fractions.Fraction, python-flint (fmpz/fmpq polynomials),
GAP integers/permutations; numpy is used only for integer/boolean arrays.  No floating point.
Wall-clock timings go to stderr.  stdout is deterministic (fixed seeds, sorted iteration).

Sections of the output:
  P0  W(E8): roots, order, the 112 conjugacy classes (GAP), parabolic quasi-Coxeter (pqC) classification
  P1  G'' = W(E8).mu8, reflections of G'', the nine in-scope configurations: class data, spectra,
      rank sums, Chevalley-Weil Hodge numbers, the twin automorphism, the parity m - l(x) >= 2
  P2  pair problems I, III-A, III-B, III-C, III-D: complete pair-class enumeration, good pairs,
      connectivity of the good pair classes, escape rounds (Lemma 3.4), braid checks of the moves
  P3  independent Burnside count of the pair classes (GAP, class-wise; does not use the P2 enumeration)
  P4  own representative Nielsen tuples for the nine configurations and Theorem A certificates
      (H^1_par over Q(zeta8), Chevalley-Weil, stabilizer braid, P0, sigma(P0), test B2, test B1)
"""
import os
import sys
import re
import time
import random
import subprocess
from fractions import Fraction
from math import lcm, gcd

import numpy as np
import flint

T_START = time.time()


def tlog(msg):
    sys.stderr.write("[%8.1fs] %s\n" % (time.time() - T_START, msg))
    sys.stderr.flush()


def out(*a):
    print(*a)
    sys.stdout.flush()


GAP = os.path.expanduser("~/opt/gap-4.14.0/gap")


def run_gap(prog):
    p = subprocess.run([GAP, "-q", "-b"], input=prog, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    return p.stdout.replace("\\\n", "")


# =====================================================================================================
# Root system E8 (Bourbaki labels: chain 1-3-4-5-6-7-8, node 2 attached to 4), simple-root coordinates
# =====================================================================================================
EDGES = [(1, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (2, 4)]
CART = np.zeros((8, 8), dtype=np.int64)
for _i in range(8):
    CART[_i, _i] = 2
for _a, _b in EDGES:
    CART[_a - 1, _b - 1] = -1
    CART[_b - 1, _a - 1] = -1


def build_roots():
    simple = [tuple(int(i == j) for j in range(8)) for i in range(8)]
    pos = set(simple)
    frontier = list(simple)
    while frontier:
        new = []
        for b in frontier:
            bv = np.array(b, dtype=np.int64)
            for i in range(8):
                if int(CART[i] @ bv) == -1:   # (alpha_i, beta) = -1  =>  beta + alpha_i is a root
                    c = list(b)
                    c[i] += 1
                    c = tuple(c)
                    if c not in pos:
                        pos.add(c)
                        new.append(c)
        frontier = new
    pos = sorted(pos, key=lambda v: (sum(v), v))
    return np.array(pos + [tuple(-x for x in v) for v in pos], dtype=np.int64)


R = build_roots()
IDX = {tuple(int(t) for t in r): i for i, r in enumerate(R)}
SIMPLE = np.array([IDX[tuple(int(i == j) for j in range(8))] for i in range(8)], dtype=np.int64)
NEG = np.array([IDX[tuple(int(-t) for t in r)] for r in R], dtype=np.int64)
LINE = np.array([i if i < 120 else NEG[i] for i in range(240)], dtype=np.int64)  # root -> its line (pos. root)
GRAM = R @ CART @ R.T
ID = np.arange(240, dtype=np.int64)
RT = R.T.copy()


def refl_perm(b):
    ips = GRAM[:, b]
    return np.array([IDX[tuple(int(t) for t in (R[a] - ips[a] * R[b]))] for a in range(240)], dtype=np.int64)


REFL = np.array([refl_perm(b) for b in range(120)], dtype=np.int64)  # reflection in positive root b
SGEN = REFL[SIMPLE]
RL = np.array([LINE[REFL[b][:120]] for b in range(120)], dtype=np.uint8)  # action of reflections on lines
NEG8 = NEG.astype(np.uint8)
LINE8 = LINE.astype(np.uint8)
ID120 = np.arange(120, dtype=np.uint8)


def comp(g, h):
    return g[h]


def inv(g):
    o = np.empty_like(g)
    o[g] = np.arange(len(g))
    return o


def mat(g):
    """matrix of g in the simple-root basis (column vectors): column j = g(alpha_j)"""
    return R[g[SIMPLE]].T.copy()


def gap_perm(g):
    return "PermList([" + ",".join(str(int(v) + 1) for v in g) + "])"


def charpoly_int(M):
    """exact integer characteristic polynomial (Faddeev-LeVerrier), high-first coefficient tuple"""
    n = M.shape[0]
    A = [[int(M[i, j]) for j in range(n)] for i in range(n)]
    coeffs = [1]
    c = 1
    Mk = None
    for k in range(1, n + 1):
        if k == 1:
            Mk = [[int(i == j) for j in range(n)] for i in range(n)]
        else:
            Mk = [[sum(A[i][t] * Mk[t][j] for t in range(n)) + (c if i == j else 0) for j in range(n)]
                  for i in range(n)]
        tr = sum(sum(A[i][t] * Mk[t][i] for t in range(n)) for i in range(n))
        assert tr % k == 0
        c = -tr // k
        coeffs.append(c)
    return tuple(coeffs)


def nullspace_Q(A):
    m, n = len(A), len(A[0])
    M = [[Fraction(x) for x in row] for row in A]
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, m) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == m:
            break
    basis = []
    for fc in [c for c in range(n) if c not in piv]:
        v = [Fraction(0)] * n
        v[fc] = Fraction(1)
        for i, pc in enumerate(piv):
            v[pc] = -M[i][fc]
        basis.append(v)
    return basis


def phi_x(g):
    """mask of the roots orthogonal to the fixed space V^g (= root system of the parabolic closure W_g),
    and l(g) = codim V^g (Carter)"""
    M = mat(g)
    V = nullspace_Q([[int(M[i, j]) - int(i == j) for j in range(8)] for i in range(8)])
    mask = np.ones(240, dtype=bool)
    for v in V:
        cv = [sum(int(CART[i, j]) * v[j] for j in range(8)) for i in range(8)]
        for a in range(240):
            if mask[a] and sum(int(R[a, i]) * cv[i] for i in range(8)) != 0:
                mask[a] = False
    return mask, 8 - len(V)


def reduced_factorization(g, choose="first"):
    """Carter: repeatedly multiply on the left by the reflection in a root of Phi_g; g = s_b1 s_b2 ... s_bl"""
    roots = []
    cur = g.copy()
    while not np.array_equal(cur, ID):
        mask, _ = phi_x(cur)
        cand = [a for a in range(120) if mask[a]]
        b = cand[0] if choose == "first" else cand[-1]
        roots.append(b)
        cur = comp(REFL[b], cur)
    return roots


def closure_roots(rootlist):
    """roots of the reflection subgroup generated by the reflections in rootlist"""
    S = set()
    for b in rootlist:
        S.add(int(b))
        S.add(int(NEG[b]))
    gens = [REFL[LINE[b]] for b in rootlist]
    frontier = sorted(S)
    while frontier:
        new = []
        for a in frontier:
            for gp in gens:
                c = int(gp[a])
                if c not in S:
                    S.add(c)
                    new.append(c)
        frontier = new
    m = np.zeros(240, dtype=bool)
    m[sorted(S)] = True
    return m


def is_pqc(g, choose="first"):
    """g pqC iff a (deterministic) reduced factorization generates W_g; exact by DL24 Prop. 6"""
    mask, l = phi_x(g)
    f = reduced_factorization(g, choose)
    assert len(f) == l
    prod = ID.copy()
    for b in f:
        prod = comp(prod, REFL[b])
    assert np.array_equal(prod, g)
    cl = closure_roots(f)
    assert not (cl & ~mask).any()
    return bool(np.array_equal(cl, mask)), l, mask, f


def cycle_type(g):
    seen = np.zeros(240, dtype=bool)
    ct = []
    for a in range(240):
        if not seen[a]:
            L = 0
            b = a
            while not seen[b]:
                seen[b] = True
                b = g[b]
                L += 1
            ct.append(L)
    return tuple(sorted(ct))


# cyclotomic factorisation of an integer characteristic polynomial ----------------------------------
def cyclo_exponents(cp):
    """cp high-first integer tuple, product of cyclotomic polynomials -> dict k -> multiplicity"""
    P = flint.fmpz_poly(list(reversed(cp)))
    res = {}
    for k in range(1, 61):
        Ck = flint.fmpz_poly.cyclotomic(k)
        while P.degree() >= Ck.degree():
            q, r = divmod(P, Ck)
            if r != 0:
                break
            P = q
            res[k] = res.get(k, 0) + 1
    assert P == 1
    return res


def spectrum(cp, s):
    """exponents mu in [0,1) of the eigenvalues exp(2 pi i mu) of zeta8^s * w, cp = charpoly of w"""
    ex = cyclo_exponents(cp)
    mus = []
    for k in sorted(ex):
        for j in range(k):
            if gcd(j, k) == 1:
                for _ in range(ex[k]):
                    mus.append((Fraction(s, 8) + Fraction(j, k)) % 1)
    assert len(mus) == 8
    return sorted(mus)


def fmt_spec(mus):
    from collections import Counter
    c = Counter(mus)
    return "(" + ",".join(("%s" % q) + ("_%d" % c[q] if c[q] > 1 else "") for q in sorted(c)) + ")"


def cp_str(cp):
    return str(flint.fmpz_poly(list(reversed(cp))))


# =====================================================================================================
# Batched machinery (numpy integer arrays)
# =====================================================================================================
def pack_keys(imgs):
    k = np.zeros(imgs.shape[0], dtype=np.uint64)
    for j in range(8):
        k = (k << np.uint64(8)) | imgs[:, j].astype(np.uint64)
    return k


SIMPLE_P = SIMPLE.astype(np.intp)


def bfs_class(w0):
    """the W-class of w0 by breadth-first search under conjugation by the simple reflections;
    elements stored as root permutations (uint8), sorted by key = images of the simple roots"""
    s_list = [s.astype(np.intp) for s in SGEN]
    k0 = pack_keys(w0[SIMPLE][None, :])
    visited = k0.copy()
    perms = [w0.astype(np.uint8)[None, :]]
    keys = [k0]
    frontier = w0.astype(np.uint8)[None, :]
    while frontier.shape[0]:
        ck, cs, css = [], [], []
        for si, s in enumerate(s_list):
            imgs = s[frontier[:, s[SIMPLE_P]].astype(np.intp)]
            ck.append(pack_keys(imgs))
            cs.append(np.arange(frontier.shape[0]))
            css.append(np.full(frontier.shape[0], si))
        ck = np.concatenate(ck)
        cs = np.concatenate(cs)
        css = np.concatenate(css)
        uk, ui = np.unique(ck, return_index=True)
        pos = np.searchsorted(visited, uk)
        pos[pos == len(visited)] = 0
        new = visited[pos] != uk
        uk, ui = uk[new], ui[new]
        nf = np.empty((len(uk), 240), dtype=np.uint8)
        for si, s in enumerate(s_list):
            sel = np.nonzero(css[ui] == si)[0]
            if len(sel):
                f = frontier[cs[ui[sel]]]
                nf[sel] = s[f[:, s].astype(np.intp)].astype(np.uint8)
        perms.append(nf)
        keys.append(uk)
        visited = np.sort(np.concatenate([visited, uk]))
        frontier = nf
    keys = np.concatenate(keys)
    perms = np.concatenate(perms)
    order = np.argsort(keys, kind="stable")
    keys = keys[order]
    perms = perms[order]
    assert np.all(keys[1:] > keys[:-1])
    return keys, perms


def lookup(keys, k):
    pos = np.searchsorted(keys, k)
    assert np.all(pos < len(keys))
    assert np.array_equal(keys[pos], k)
    return pos


def conj_index(keys, perms, g):
    """index of g w g^-1 for every w of the enumerated class"""
    cols = inv(g)[SIMPLE].astype(np.intp)
    return lookup(keys, pack_keys(g[perms[:, cols].astype(np.intp)]))


# decompositions beta = gamma + delta of positive roots (for simple systems of Phi_x^+)
_DEC = []
for _b in range(120):
    for _g in range(120):
        _d = IDX.get(tuple(int(t) for t in (R[_b] - R[_g])))
        if _d is not None and _d < 120 and _g < _d:
            _DEC.append((_b, _g, _d))
DEC = np.array(_DEC, dtype=np.intp)


def x_perms(Wrep, u0):
    """x = -(w u0)^{-1} as root permutations"""
    n = Wrep.shape[0]
    wu = Wrep[:, u0.astype(np.intp)]
    invwu = np.empty_like(wu)
    invwu[np.arange(n)[:, None], wu.astype(np.intp)] = np.arange(240, dtype=np.uint8)[None, :]
    return NEG8[invwu.astype(np.intp)]


def mats(P):
    return np.ascontiguousarray(R[P[:, SIMPLE].astype(np.intp)].transpose(0, 2, 1))


def charpoly_batch(X):
    """Newton identities from tr(X^k), exact integers; low-first coefficients"""
    n = X.shape[0]
    p = [None] * 9
    P = X.copy()
    p[1] = np.trace(P, axis1=1, axis2=2)
    for k in range(2, 9):
        P = P @ X
        p[k] = np.trace(P, axis1=1, axis2=2)
    e = [np.ones(n, dtype=np.int64)]
    for k in range(1, 9):
        s = np.zeros(n, dtype=np.int64)
        for i in range(1, k + 1):
            s += (-1) ** (i - 1) * e[k - i] * p[i]
        assert np.all(s % k == 0)
        e.append(s // k)
    c = np.zeros((n, 9), dtype=np.int64)
    for k in range(9):
        c[:, 8 - k] = (-1) ** k * e[k]
    return c


def fixed_data(X):
    """charpoly, multiplicity of the eigenvalue 1, and the mask of roots orthogonal to V^x.
    With charpoly = (t-1)^e h(t), h(1) != 0, h(X) = h(1) P_1 (spectral projector onto V^x, X diagonalisable),
    and alpha^T C h(X) alpha = h(1) |P_1 alpha|^2 vanishes iff alpha is orthogonal to V^x."""
    n = X.shape[0]
    c = charpoly_batch(X)
    h = c.copy()
    mult = np.zeros(n, dtype=np.int64)
    for _ in range(8):
        div = h.sum(axis=1) == 0
        if not div.any():
            break
        rc = np.cumsum(h[:, ::-1], axis=1)[:, ::-1]
        q = np.zeros_like(h)
        q[:, :-1] = rc[:, 1:]
        h[div] = q[div]
        mult[div] += 1
    assert np.all(h.sum(axis=1) != 0)
    I = np.eye(8, dtype=np.int64)[None]
    H = h[:, 8][:, None, None] * I
    for j in range(7, -1, -1):
        H = H @ X + h[:, j][:, None, None] * I
    T = (CART[None] @ H) @ RT[None]
    val = (RT[None] * T).sum(axis=1)
    hs = h.sum(axis=1)[:, None]
    assert np.all(hs * val >= 0)            # positivity of h(1)|P_1 alpha|^2 with the sign of h(1)
    return c, mult, val == 0


def simple_of_phi(phi):
    pp = phi[:, :120]
    dec = np.zeros_like(pp)
    for b, g, d in DEC:
        dec[:, b] |= pp[:, g] & pp[:, d]
    simp = pp & ~dec
    cnt = simp.sum(axis=1)
    o = np.full((phi.shape[0], 8), -1, dtype=np.int64)
    rows, cols = np.nonzero(simp)
    start = np.searchsorted(rows, np.arange(phi.shape[0]))
    o[rows, np.arange(len(rows)) - start[rows]] = cols
    return o, cnt


def line_orbits(gens):
    """orbit-minimum labels on the 120 root lines of the group generated by the given line permutations"""
    n = gens[0].shape[0]
    lab = np.tile(ID120, (n, 1))
    while True:
        old = lab
        for G in gens:
            lab = np.minimum(lab, np.take_along_axis(lab, G.astype(np.intp), 1))
        lab = np.take_along_axis(lab, lab.astype(np.intp), 1)
        if np.array_equal(lab, old):
            return lab


# =====================================================================================================
# Q(zeta8) arithmetic: 4-tuples of Fractions a0 + a1 z + a2 z^2 + a3 z^3, z^4 = -1
# =====================================================================================================
Z0 = (Fraction(0),) * 4
O1 = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))


def fe(x):
    if isinstance(x, tuple):
        return tuple(Fraction(t) for t in x)
    return (Fraction(x), Fraction(0), Fraction(0), Fraction(0))


def fadd(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def fsub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3])


def fneg(a):
    return (-a[0], -a[1], -a[2], -a[3])


def fmul(a, b):
    c = [Fraction(0)] * 4
    for i in range(4):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(4):
            bj = b[j]
            if bj == 0:
                continue
            k = i + j
            if k >= 4:
                c[k - 4] -= ai * bj
            else:
                c[k] += ai * bj
    return tuple(c)


def fscal(q, a):
    return (q * a[0], q * a[1], q * a[2], q * a[3])


def fzpow(s):
    s %= 8
    v = [Fraction(0)] * 4
    if s < 4:
        v[s] = Fraction(1)
    else:
        v[s - 4] = Fraction(-1)
    return tuple(v)


def gal(a, k):
    """the automorphism z -> z^k of Q(zeta8), k odd; sigma = gal(., 3)"""
    c = [Fraction(0)] * 4
    for j in range(4):
        if a[j] != 0:
            e = (j * k) % 8
            if e < 4:
                c[e] += a[j]
            else:
                c[e - 4] -= a[j]
    return tuple(c)


def fiszero(a):
    return a[0] == 0 and a[1] == 0 and a[2] == 0 and a[3] == 0


def finv(a):
    assert not fiszero(a)
    p = fmul(fmul(gal(a, 3), gal(a, 5)), gal(a, 7))
    n = fmul(a, p)
    assert n[1] == 0 and n[2] == 0 and n[3] == 0
    return fscal(1 / n[0], p)


def fstr(a):
    terms = []
    names = ["", "z", "z^2", "z^3"]
    for j in range(4):
        if a[j] != 0:
            terms.append("(%s)%s" % (a[j], ("*" + names[j]) if j else ""))
    return "+".join(terms) if terms else "0"


def rref(M):
    M = [list(r) for r in M]
    m = len(M)
    n = len(M[0]) if m else 0
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, m) if not fiszero(M[i][c])), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        iv = finv(M[r][c])
        M[r] = [fmul(iv, x) for x in M[r]]
        for i in range(m):
            if i != r and not fiszero(M[i][c]):
                f = M[i][c]
                M[i] = [fsub(a, fmul(f, b)) for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == m:
            break
    return M, piv


def nullspace(M, n):
    Rm, piv = rref(M)
    basis = []
    for fc in [c for c in range(n) if c not in piv]:
        v = [Z0] * n
        v[fc] = O1
        for i, pc in enumerate(piv):
            v[pc] = fneg(Rm[i][fc])
        basis.append(v)
    return basis


def rank(vectors):
    return len(rref(vectors)[1]) if vectors else 0


def matmul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    o = []
    for i in range(n):
        row = []
        for j in range(m):
            s = Z0
            for t in range(k):
                if not fiszero(A[i][t]) and not fiszero(B[t][j]):
                    s = fadd(s, fmul(A[i][t], B[t][j]))
            row.append(s)
        o.append(row)
    return o


def charpoly(A):
    """Faddeev-LeVerrier over Q(zeta8); low-first, monic"""
    n = len(A)
    c = [Z0] * (n + 1)
    c[n] = O1
    Mk = None
    for k in range(1, n + 1):
        if k == 1:
            Mk = [[O1 if i == j else Z0 for j in range(n)] for i in range(n)]
        else:
            AM = matmul(A, Mk)
            Mk = [[fadd(AM[i][j], c[n - k + 1]) if i == j else AM[i][j] for j in range(n)] for i in range(n)]
        AMk = matmul(A, Mk)
        tr = Z0
        for i in range(n):
            tr = fadd(tr, AMk[i][i])
        c[n - k] = fscal(Fraction(-1, k), tr)
    return c


def ptrim(p):
    p = list(p)
    while len(p) > 1 and fiszero(p[-1]):
        p.pop()
    return p


def pdivmod(a, b):
    a, b = ptrim(a), ptrim(b)
    if len(a) < len(b):
        return [Z0], a
    q = [Z0] * (len(a) - len(b) + 1)
    r = list(a)
    ib = finv(b[-1])
    for k in range(len(a) - len(b), -1, -1):
        coef = fmul(r[k + len(b) - 1], ib)
        q[k] = coef
        if not fiszero(coef):
            for j in range(len(b)):
                r[k + j] = fsub(r[k + j], fmul(coef, b[j]))
    r = ptrim(r[:len(b) - 1] if len(b) > 1 else [Z0])
    return ptrim(q), r


def pmonic(p):
    p = ptrim(p)
    iv = finv(p[-1])
    return [fmul(iv, x) for x in p]


def pgcd(a, b):
    a, b = ptrim(a), ptrim(b)
    while not (len(b) == 1 and fiszero(b[0])):
        a, b = b, pdivmod(a, b)[1]
    return pmonic(a)


def pmul(a, b):
    o = [Z0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if not fiszero(x):
            for j, y in enumerate(b):
                o[i + j] = fadd(o[i + j], fmul(x, y))
    return o


def pgal(p, k):
    return [gal(x, k) for x in p]


def to_Q(p):
    o = []
    for x in p:
        assert x[1] == 0 and x[2] == 0 and x[3] == 0
        o.append(x[0])
    return o


def pstr(p):
    return "[" + ", ".join(fstr(x) for x in p) + "]"


GAL8 = (1, 3, 5, 7)


def norm_poly(p):
    o = [O1]
    for k in GAL8:
        o = pmul(o, pgal(p, k))
    return to_Q(o)


def fmpq_poly_of(coeffs):
    return flint.fmpq_poly([flint.fmpq(c.numerator, c.denominator) for c in coeffs])


def cyclotomic_index(f):
    """f irreducible in Z[x]; k if f = +-Phi_k (search over k <= 2 deg^2, since phi(k) >= sqrt(k/2)), else 0"""
    e = f.degree()
    for k in range(1, 2 * e * e + 1):
        cp = flint.fmpz_poly.cyclotomic(k)
        if cp.degree() == e and (cp == f or cp == -f):
            return k
    return 0


def factor_Q(coeffs):
    num = fmpq_poly_of(coeffs).numer()
    _, facs = num.factor()
    return [(f, int(m), cyclotomic_index(f)) for f, m in facs if f.degree() >= 1]


def companion(p):
    d = len(p) - 1
    C = [[Z0] * d for _ in range(d)]
    for i in range(1, d):
        C[i][i - 1] = O1
    for i in range(d):
        C[i][d - 1] = fneg(p[i])
    return C


def finv_mat(A):
    n = len(A)
    Ra, pv = rref([A[i] + [O1 if i == j else Z0 for j in range(n)] for i in range(n)])
    assert pv == list(range(n))
    return [row[n:] for row in Ra]


def kron(A, B):
    n, m = len(A), len(B)
    return [[fmul(A[i // m][j // m], B[i % m][j % m]) for j in range(n * m)] for i in range(n * m)]


def sign_qsqrt2(a, b):
    """exact sign of a + b sqrt(2)"""
    if a >= 0 and b >= 0:
        return 0 if (a == 0 and b == 0) else 1
    if a <= 0 and b <= 0:
        return -1
    d = a * a - 2 * b * b
    if d == 0:
        return 0
    if a > 0:
        return 1 if d > 0 else -1
    return -1 if d > 0 else 1


def abs_gt2(a, b):
    return sign_qsqrt2(a - 2, b) > 0 or sign_qsqrt2(a + 2, b) < 0


def qs2(a, b):
    return "%s%s%s*sqrt2" % (a, "+" if b >= 0 else "-", abs(b))


def analyse(M):
    """characteristic polynomial data of M (6x6 over Q(zeta8)); tests B2 and B1 (theoremA-propAM.md 2.4-2.5)"""
    chi = charpoly(M)
    facs = factor_Q(norm_poly(chi))
    cyc_orders = sorted(set(k for _, _, k in facs if k))
    P0 = pmonic(chi)
    for k in cyc_orders:
        Phik = [fe(int(c)) for c in flint.fmpz_poly.cyclotomic(k).coeffs()]
        while True:
            g = pgcd(P0, Phik)
            if len(g) == 1:
                break
            P0, r = pdivmod(P0, g)
            assert len(r) == 1 and fiszero(r[0])
    P0 = pmonic(P0)
    rest, r = pdivmod(chi, P0)
    assert len(r) == 1 and fiszero(r[0])
    res = dict(chi=chi, P0=P0, rest=rest, normfacs=facs, B2=False, B1=None)
    if len(rest) > 1:
        assert all(k > 0 for _, _, k in factor_Q(norm_poly(rest)))   # removed part: roots of unity only
    if len(P0) == 1:
        return res
    assert all(k == 0 for _, _, k in factor_Q(norm_poly(P0)))        # P0: no root of unity among its roots
    sP0 = pgal(P0, 3)
    res["sP0"] = sP0
    res["sigma_differs"] = any(not fiszero(fsub(a, b)) for a, b in zip(P0, sP0))
    Rp = charpoly(kron(companion(sP0), finv_mat(companion(P0))))  # roots mu/lambda
    NR = norm_poly(Rp)
    fN = factor_Q(NR)
    res.update(R=Rp, N=NR, Nfacs=fN, B2=all(k == 0 for _, _, k in fN))
    if len(P0) == 3 and P0[0] == O1:
        tau = fneg(P0[1])
        if tau[2] == 0 and tau[3] == -tau[1]:                # tau = a + b (z - z^3) = a + b sqrt2, real
            a, b = tau[0], tau[1]
            assert gal(tau, 3) == (a, -b, Fraction(0), b)    # sigma(tau) = a - b sqrt2, real
            g1, g2 = abs_gt2(a, b), abs_gt2(a, -b)
            res["tau"] = (a, b)
            res["B1"] = (g1 != g2)
            res["B1_detail"] = (g1, g2)
    return res


# =====================================================================================================
# G'' = W.mu8 elements (s, w) = zeta8^s * w, s in {0,1,2,3}; parabolic cohomology and braid action
# =====================================================================================================
def gnorm(s, p):
    s %= 8
    return (s - 4, NEG[p]) if s >= 4 else (s, p)


def gmul(a, b):
    return gnorm(a[0] + b[0], comp(a[1], b[1]))


def ginv(a):
    return gnorm(-a[0], inv(a[1]))


def gid():
    return (0, ID.copy())


def geq(a, b):
    return a[0] == b[0] and np.array_equal(a[1], b[1])


def fmat(g):
    s, p = g
    M = mat(p)
    z = fzpow(s)
    return [[fscal(Fraction(int(M[i, j])), z) for j in range(8)] for i in range(8)]


def act_int(g, V, Mcache):
    s, p = g
    key = p.tobytes()
    Wm = Mcache.get(key)
    if Wm is None:
        Wm = mat(p)
        Mcache[key] = Wm
    Y = V @ Wm.T
    if s == 0:
        return Y
    o = np.empty_like(Y)
    for j in range(4):
        e = j + s
        if e < 4:
            o[..., e, :] = Y[..., j, :]
        else:
            o[..., e - 4, :] = -Y[..., j, :]
    return o


def hurwitz(T, i):
    """sigma_i (0-based): (.., a, b, ..) -> (.., a b a^-1, a, ..)"""
    T = list(T)
    a, b = T[i], T[i + 1]
    T[i] = gmul(gmul(a, b), ginv(a))
    T[i + 1] = a
    return T


def hurwitz_inv(T, i):
    """sigma_i^-1: (.., a, b, ..) -> (.., b, b^-1 a b, ..)"""
    T = list(T)
    a, b = T[i], T[i + 1]
    T[i] = b
    T[i + 1] = gmul(gmul(ginv(b), a), b)
    return T


def apply_word(T, word):
    """word: list of (i, e) with e = +1 (sigma_i) or -1 (sigma_i^-1), applied left to right"""
    for i, e in word:
        T = hurwitz(T, i) if e > 0 else hurwitz_inv(T, i)
    return T


def move_with_cocycles(T, C, i, Mcache):
    """sigma_i on the tuple and on cocycles C (K, N, 4, 8): c' = c o alpha, alpha(g_i) = g_i g_{i+1} g_i^-1,
    alpha(g_{i+1}) = g_i:  c'_i = c_i + g_i c_{i+1} - (g_i g_{i+1} g_i^-1) c_i,  c'_{i+1} = c_i"""
    a, b = T[i], T[i + 1]
    anew = gmul(gmul(a, b), ginv(a))
    ci = C[:, i].copy()
    C[:, i] = ci + act_int(a, C[:, i + 1], Mcache) - act_int(anew, ci, Mcache)
    C[:, i + 1] = ci
    T = list(T)
    T[i] = anew
    T[i + 1] = a
    return T


def move_with_cocycles_inv(T, C, i, Mcache):
    """sigma_i^-1: alpha^-1(g_i) = g_{i+1}, alpha^-1(g_{i+1}) = g_{i+1}^-1 g_i g_{i+1}:
    c'_i = c_{i+1},  c'_{i+1} = -b^-1 c_{i+1} + b^-1 c_i + b^-1 a c_{i+1}  (a = g_i, b = g_{i+1})"""
    a, b = T[i], T[i + 1]
    bi = ginv(b)
    ci = C[:, i].copy()
    cj = C[:, i + 1].copy()
    C[:, i] = cj
    C[:, i + 1] = act_int(bi, ci - cj, Mcache) + act_int(gmul(bi, a), cj, Mcache)
    T = list(T)
    T[i] = b
    T[i + 1] = gmul(gmul(bi, a), b)
    return T


def tuple_product(T):
    p = gid()
    for g in T:
        p = gmul(p, g)
    return p


def h1_setup(T):
    """Z^1_par, B^1, a complement (integral over Z[zeta8]) of B^1 in Z^1_par, and a solver"""
    N = len(T)
    Fm = [fmat(g) for g in T]
    Id = [[O1 if i == j else Z0 for j in range(8)] for i in range(8)]
    imgs = []
    for i in range(N):
        At = [[fsub(Fm[i][a][b], Id[a][b]) for a in range(8)] for b in range(8)]
        Rm, piv = rref(At)
        imgs.append([Rm[k] for k in range(len(piv))])     # basis of Im(g_i - 1)
    ranks = [len(b) for b in imgs]
    prefix = []
    p = gid()
    for i in range(N):
        prefix.append(fmat(p))
        p = gmul(p, T[i])
    cols = []
    for i in range(N):
        for bvec in imgs[i]:
            v = []
            for a in range(8):
                s = Z0
                for t in range(8):
                    if not fiszero(prefix[i][a][t]) and not fiszero(bvec[t]):
                        s = fadd(s, fmul(prefix[i][a][t], bvec[t]))
                v.append(s)
            cols.append((i, bvec, v))
    nun = len(cols)
    ker = nullspace([[cols[k][2][a] for k in range(nun)] for a in range(8)], nun)  # sum_i g_1..g_{i-1} c_i = 0
    Z = []
    for y in ker:
        c = [[Z0] * 8 for _ in range(N)]
        for k, (i, bvec, _) in enumerate(cols):
            if not fiszero(y[k]):
                for a in range(8):
                    c[i][a] = fadd(c[i][a], fmul(y[k], bvec[a]))
        Z.append([x for ci in c for x in ci])
    B = [[fsub(Fm[i][a][l], Id[a][l]) for i in range(N) for a in range(8)] for l in range(8)]
    dimZ, dimB = rank(Z), rank(B)
    assert rank(Z + B) == dimZ
    compl, cur, r = [], list(B), dimB
    for z in Z:
        if rank(cur + [z]) > r:
            cur.append(z)
            compl.append(z)
            r += 1
    assert len(compl) == dimZ - dimB
    compint = []
    for z in compl:
        L = 1
        for x in z:
            for q in x:
                L = lcm(L, q.denominator)
        arr = np.zeros((N, 4, 8), dtype=object)
        for i in range(N):
            for a in range(8):
                for j in range(4):
                    v = z[i * 8 + a][j] * L
                    assert v.denominator == 1
                    arr[i, j, a] = int(v)
        compint.append(arr)
    basis = [[fe(tuple(int(arr[i, j, a]) for j in range(4))) for i in range(N) for a in range(8)]
             for arr in compint] + B
    nb = len(basis)
    _, piv = rref([[basis[k][c] for c in range(8 * N)] for k in range(nb)])
    assert len(piv) == nb
    Sinv = finv_mat([[basis[k][c] for k in range(nb)] for c in piv])
    return dict(N=N, ranks=ranks, dimZ=dimZ, dimB=dimB, compint=compint, basis=basis, piv=piv, Sinv=Sinv)


def h1_matrix(T, data, word):
    """matrix over Q(zeta8) of the map induced on H^1_par by the braid word (positive generators; the tuple
    must return to itself, which is asserted)"""
    N = data["N"]
    C = np.stack(data["compint"]).astype(object)
    Mcache = {}
    cur = list(T)
    for i, e in word:
        cur = (move_with_cocycles if e > 0 else move_with_cocycles_inv)(cur, C, i, Mcache)
    for g, h in zip(cur, T):
        assert geq(g, h)
    k = len(data["compint"])
    nb = len(data["basis"])
    M = [[None] * k for _ in range(k)]
    for col in range(k):
        img = [fe(tuple(int(C[col, i, j, a]) for j in range(4))) for i in range(N) for a in range(8)]
        rhs = [img[c] for c in data["piv"]]
        coef = []
        for r in range(nb):
            s = Z0
            for t in range(nb):
                if not fiszero(data["Sinv"][r][t]) and not fiszero(rhs[t]):
                    s = fadd(s, fmul(data["Sinv"][r][t], rhs[t]))
            coef.append(s)
        for c in range(8 * N):     # the image lies in Z^1_par and equals the solved combination
            s = Z0
            for r in range(nb):
                if not fiszero(coef[r]) and not fiszero(data["basis"][r][c]):
                    s = fadd(s, fmul(coef[r], data["basis"][r][c]))
            assert s == img[c]
        for r in range(k):
            M[r][col] = coef[r]
    return M


def full_twist(a, b):
    k = b - a + 1
    return [i for _ in range(k) for i in range(a, b)]


def block_order(T, a, b):
    P = gid()
    for g in T[a:b + 1]:
        P = gmul(P, g)
    k, Q = 1, P
    while True:
        Qi = ginv(Q)
        if all(geq(gmul(gmul(Q, g), Qi), g) for g in T[a:b + 1]):
            return k
        Q = gmul(Q, P)
        k += 1


# =====================================================================================================
# Pair problems (P2)
# =====================================================================================================
def per_rep_data(Wrep, u0, table, chunk=40000):
    n = Wrep.shape[0]
    D = dict(ell=np.zeros(n, dtype=np.int64), pqc=np.zeros(n, dtype=bool), phi=np.zeros((n, 240), dtype=bool),
             lab0=np.zeros((n, 120), dtype=np.uint8), labP=np.zeros((n, 120), dtype=np.uint8))
    ul = LINE8[u0[:120]]
    for s in range(0, n, chunk):
        e = min(n, s + chunk)
        Wc = Wrep[s:e]
        X = mats(x_perms(Wc, u0))
        c, mult, ph = fixed_data(X)
        kc = np.concatenate([c[:, ::-1], ph.sum(axis=1)[:, None]], axis=1)
        uk, iv = np.unique(kc, axis=0, return_inverse=True)
        iv = iv.reshape(-1)
        info = [table[(tuple(int(v) for v in row[:9]), int(row[9]))] for row in uk]
        pq = np.array([d["pqc"] for d in info])[iv]
        el = np.array([d["ell"] for d in info])[iv]
        assert np.array_equal(el, 8 - mult)
        sm, cnt = simple_of_phi(ph)
        assert np.array_equal(cnt, el)                      # a simple system of Phi_x^+ has l(x) roots
        wl = LINE8[Wc[:, :120].astype(np.intp)]
        ulb = np.broadcast_to(ul, wl.shape)
        l0 = line_orbits([wl, ulb])
        gens = [wl, ulb]
        for j in range(8):
            col = sm[:, j]
            gens.append(np.where((col >= 0)[:, None], RL[np.maximum(col, 0)], ID120[None, :]))
        lP = line_orbits(gens)
        D["ell"][s:e] = el
        D["pqc"][s:e] = pq
        D["phi"][s:e] = ph
        D["lab0"][s:e] = l0
        D["labP"][s:e] = lP
    D["trans0"] = (D["lab0"] == 0).all(axis=1)
    D["transP"] = (D["labP"] == 0).all(axis=1)
    return D


def move_targets(keys, Wrep, u0, cls_of_index, chunk=60000):
    """T[v, r, k]: pair class reached from the representative of v with first block entry the reflection in
    the positive root r by the move k (0: m = sigma_2^-2, w -> r w r; 1: p = sigma_2^2, w -> (u0 r)^-1 w (u0 r);
    2: q = sigma_2^-1 sigma_1^2 sigma_2^-1, w -> (r w r) w (r w r)^-1)"""
    n = Wrep.shape[0]
    T = np.zeros((n, 120, 3), dtype=np.int32)
    u0i = inv(u0)
    for s in range(0, n, chunk):
        e = min(n, s + chunk)
        Wc = Wrep[s:e].astype(np.intp)
        Winv = np.empty_like(Wc)
        Winv[np.arange(e - s)[:, None], Wc] = np.arange(240)[None, :]
        for r in range(120):
            rp = REFL[r]
            T[s:e, r, 0] = cls_of_index[lookup(keys, pack_keys(rp[Wc[:, rp[SIMPLE]]]))]
            g = rp[u0i]
            gi = u0[rp]
            T[s:e, r, 1] = cls_of_index[lookup(keys, pack_keys(g[Wc[:, gi[SIMPLE]]]))]
            a3 = rp[Winv[:, rp[SIMPLE]]]
            a4 = np.take_along_axis(Wc, a3, 1)
            a5 = rp[np.take_along_axis(Wc, rp[a4], 1)]
            T[s:e, r, 2] = cls_of_index[lookup(keys, pack_keys(a5))]
    return T


def good_connectivity(T, good):
    n = len(good)
    gi = np.nonzero(good)[0]
    edges = int(good[T[gi][:, :, :2]].sum())
    seen = np.zeros(n, dtype=bool)
    seen[gi[0]] = True
    frontier = np.array([gi[0]])
    while len(frontier):
        nb = np.unique(T[frontier][:, :, :2].reshape(-1))
        nb = nb[good[nb] & ~seen[nb]]
        seen[nb] = True
        frontier = nb
    return edges, int(seen.sum())


def uf_transitive(perms_on_lines):
    par = list(range(120))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    for G in perms_on_lines:
        for a in range(120):
            ra, rb = find(a), find(int(G[a]))
            if ra != rb:
                par[max(ra, rb)] = min(ra, rb)
    return len(set(find(a) for a in range(120))) == 1


def escape_rounds(T, D, u0, good, Wrep):
    """Lemma 3.4, applied in synchronous rounds (each round uses only the classes certified before it);
    priority (A) > (B) > (C) for the counts"""
    O = good.copy()
    rounds = []
    ul = LINE[u0[:120]]
    while True:
        rem = np.nonzero(~O)[0]
        if len(rem) == 0:
            break
        esc = O[T[rem]].any(axis=2)
        A = D["pqc"][rem] & (esc & D["phi"][rem][:, :120]).any(axis=1)
        lab = np.where(D["pqc"][rem][:, None], D["labP"][rem], D["lab0"][rem]).astype(np.intp)
        has = np.zeros((len(rem), 120), dtype=bool)
        rr, cc = np.nonzero(esc)
        has[rr, lab[rr, cc]] = True
        B = np.take_along_axis(has, lab, 1).all(axis=1)
        Cc = np.zeros(len(rem), dtype=bool)
        for i in np.nonzero(~A & ~B)[0]:
            bad = np.nonzero(~esc[i])[0]
            if len(bad) == 0:
                Cc[i] = True
            else:
                wl = LINE[Wrep[rem[i], :120].astype(np.intp)]
                Cc[i] = not uf_transitive([wl, ul] + [RL[b] for b in bad])
        cert = A | B | Cc
        rounds.append((len(rem), int(A.sum()), int((~A & B).sum()), int((~A & ~B & Cc).sum())))
        if not cert.any():
            break
        O[rem[cert]] = True
    return rounds, int((~O).sum())


def escape_sequential(T, D, u0, good, Wrep):
    """the same criteria applied sequentially (Gauss-Seidel): classes in increasing canonical index, every
    certification immediately added to the certified set; passes repeated until nothing changes"""
    O = good.copy()
    ul = LINE[u0[:120]]
    order = np.nonzero(~good)[0]
    rounds = []
    while True:
        rem = [int(v) for v in order if not O[v]]
        if not rem:
            break
        cnt = [0, 0, 0]
        for v in rem:
            esc = O[T[v]].any(axis=1)
            if D["pqc"][v] and (esc & D["phi"][v][:120]).any():
                cnt[0] += 1
                O[v] = True
                continue
            labv = (D["labP"][v] if D["pqc"][v] else D["lab0"][v]).astype(np.intp)
            has = np.zeros(120, dtype=bool)
            has[labv[esc]] = True
            if has[labv].all():
                cnt[1] += 1
                O[v] = True
                continue
            bad = np.nonzero(~esc)[0]
            if len(bad) == 0 or not uf_transitive([LINE[Wrep[v, :120].astype(np.intp)], ul] + [RL[b] for b in bad]):
                cnt[2] += 1
                O[v] = True
        rounds.append((len(rem), cnt[0], cnt[1], cnt[2]))
        if sum(cnt) == 0:
            break
    return rounds, int((~O).sum())


def pick_generators(els):
    gens = []
    group = {tuple(ID)}
    for g in els:
        if tuple(g) in group:
            continue
        gens.append(g)
        while True:
            new = set()
            for t in sorted(group):
                a = np.array(t)
                for h in gens:
                    c = tuple(comp(a, h))
                    if c not in group:
                        new.add(c)
            if not new:
                break
            group |= new
    assert len(group) == len(els)
    return gens


def class_labels(keys, perms, gens):
    lab = np.arange(len(keys), dtype=np.int64)
    pis = [conj_index(keys, perms, g) for g in gens]
    while True:
        old = lab
        for pi in pis:
            lab = np.minimum(lab, lab[pi])
        lab = lab[lab]
        if np.array_equal(lab, old):
            return lab


def refl_root(p):
    c = [a for a in range(120) if p[a] == NEG[a]]
    assert len(c) == 1
    return c[0]


def generates_Gpp(T):
    """line-closure test: the reflection entries, closed under conjugation by all entries, give all 120
    reflections (so <T> contains W), and some entry has odd s (so <T> contains zeta8): <T> = G''"""
    S = set(refl_root(g[1]) for g in T if g[0] == 0 and not np.array_equal(g[1], ID))
    frontier = sorted(S)
    while frontier:
        new = []
        for a in frontier:
            for g in T:
                b = int(LINE[g[1][a]])
                if b not in S:
                    S.add(b)
                    new.append(b)
        frontier = new
    return len(S) == 120 and any(g[0] % 2 == 1 for g in T)


def find_certificates(T, data, trng):
    """stabilizer braids gamma: all two-block products T_A^oA T_B^oB (overlapping blocks, shuffled), then seeded
    products of conjugated block twists; returns the first B2 certificate and the first B2+B1 certificate"""
    N = len(T)
    cands = []
    for la in range(2, N):
        for a in range(0, N - la + 1):
            b = a + la - 1
            for c in range(a + 1, b + 1):
                for d in range(b + 1, N):
                    cands.append((a, b, c, d))
    trng.shuffle(cands)
    cands = [[([], (a, b)), ([], (c, d))] for (a, b, c, d) in cands]
    n2 = len(cands)
    for _ in range(2000):            # phase 2: products of 2 or 3 conjugated block twists (seeded)
        fac = []
        for _ in range(trng.choice([2, 2, 3])):
            beta = [(trng.randrange(N - 1), trng.choice([1, -1])) for _ in range(trng.randrange(21))]
            a = trng.randrange(N - 1)
            b = trng.randrange(a + 1, N)
            if (a, b) == (0, N - 1):
                b = N - 2
            fac.append((beta, (a, b)))
        cands.append(fac)
    found_b2 = None
    found_b1 = None
    ntested = 0
    for fac in cands:
        ntested += 1
        word = []
        desc = []
        for beta, (a, b) in fac:
            o = block_order(apply_word(T, beta), a, b)
            word += beta + [(i, 1) for i in full_twist(a, b)] * o + [(i, -e) for (i, e) in reversed(beta)]
            tw = "T_[%d,%d]^%d" % (a + 1, b + 1, o)
            if beta:
                bw = ".".join("s%d%s" % (i + 1, "" if e > 0 else "^-1") for i, e in beta)
                tw = "(%s)*%s*(%s)^-1" % (bw, tw, bw)
            desc.append(tw)
        M = h1_matrix(T, data, word)
        res = analyse(M)
        if res["B2"] and res["sigma_differs"]:
            if found_b2 is None:
                found_b2 = (" ".join(desc), len(word), res, ntested)
            if res["B1"] and found_b1 is None:
                found_b1 = (" ".join(desc), len(word), res, ntested)
        if found_b2 is not None and (found_b1 is not None or ntested >= max(300, found_b2[3] + 100)):
            break
    return found_b2, found_b1, n2, ntested


# =====================================================================================================
# Claims of the note under review (ay3-note.md), for comparison only
# =====================================================================================================
NOTE = {
    "I": dict(pairs=39248, ell={0: 1, 2: 9, 4: 446, 6: 14477, 8: 24315}, pqc=28492, trans0=34064, good=27008,
              needWx=1451, edges=5031924, notgood=12240, ABC=(1465, 10696, 79)),
    "III-A": dict(pairs=113688, ell={1: 1, 3: 103, 5: 8747, 7: 104837}, pqc=101630, trans0=99776, good=93460,
                  needWx=1316, edges=19703716, notgood=20228, ABC=(8126, 12015, 87)),
    "III-B": dict(pairs=453648, ell={1: 1, 3: 267, 5: 33215, 7: 420165}, pqc=408616, trans0=440464, good=402068,
                  needWx=2474, edges=87971624, notgood=51580, ABC=(6533, 45026, 21)),
    "III-C": dict(pairs=151584, ell={1: 1, 3: 105, 5: 11015, 7: 140463}, pqc=136154, trans0=147456, good=133990,
                  needWx=528, edges=29272620, notgood=17594, ABC=(2156, 15415, 23)),
    "III-D": dict(pairs=151584, ell={1: 1, 3: 105, 5: 11015, 7: 140463}, pqc=136154, trans0=147456, good=133990,
                  needWx=528, edges=29272620, notgood=17594, ABC=(2147, 15406, 41)),
}

F_ = Fraction
SPEC_EXPECTED = {
    ("C8", 1): [F_(0), F_(0), F_(1, 4), F_(1, 4), F_(1, 2), F_(1, 2), F_(3, 4), F_(3, 4)],
    ("C8", 3): [F_(0), F_(0), F_(1, 4), F_(1, 4), F_(1, 2), F_(1, 2), F_(3, 4), F_(3, 4)],
    ("A", 3): [F_(j, 8) for j in range(8)], ("B", 3): [F_(j, 8) for j in range(8)],
    ("A", 1): [F_(j, 8) for j in range(8)], ("B", 1): [F_(j, 8) for j in range(8)],
    ("C", 3): sorted([F_(0), F_(1, 24), F_(1, 4), F_(3, 8), F_(1, 2), F_(17, 24), F_(3, 4), F_(7, 8)]),
    ("D", 3): sorted([F_(0), F_(5, 24), F_(1, 4), F_(3, 8), F_(1, 2), F_(13, 24), F_(3, 4), F_(7, 8)]),
    ("C", 1): sorted([F_(0), F_(1, 8), F_(1, 4), F_(11, 24), F_(1, 2), F_(5, 8), F_(3, 4), F_(19, 24)]),
    ("D", 1): sorted([F_(0), F_(1, 8), F_(1, 4), F_(7, 24), F_(1, 2), F_(5, 8), F_(3, 4), F_(23, 24)]),
}
SIZE_EXPECTED = {"C8": 3628800, "A": 10886400, "B": 43545600, "C": 14515200, "D": 14515200}

CONFIGS = [  # name, problem, s1 (C8 point), s2 (second special), m (number of reflections)
    ("(e)(I) [L1,L2,R^10]", "I", 1, 3, 10),
    ("(e)(III) L1+A", "III-A", 1, 3, 9), ("(e)(III) L1+B", "III-B", 1, 3, 9),
    ("(e)(III) L1+C", "III-C", 1, 3, 9), ("(e)(III) L1+D", "III-D", 1, 3, 9),
    ("(e)(III) L2+A", "III-A", 3, 1, 9), ("(e)(III) L2+B", "III-B", 3, 1, 9),
    ("(e)(III) L2+C", "III-C", 3, 1, 9), ("(e)(III) L2+D", "III-D", 3, 1, 9),
]
PROBLEMS = [("I", "C8", 10), ("III-A", "A", 9), ("III-B", "B", 9), ("III-C", "C", 9), ("III-D", "D", 9)]


def main():
    tlog("start")
    # ------------------------------------------------------------------------------------------------- P0
    out("== P0: W(E8), its 112 conjugacy classes, parabolic quasi-Coxeter classification ==")
    out("P0 roots: %d (positive %d) in simple-root coordinates, Cartan matrix of E8 (Bourbaki labels)" % (len(R), 120))
    assert len(R) == 240 and np.array_equal(R[:120].sum(axis=1) > 0, np.ones(120, dtype=bool))
    assert max(R[:120].sum(axis=1)) == 29                      # height of the highest root = h - 1
    gens = ",".join(gap_perm(s) for s in SGEN)
    prog = """
W := Group(%s);;
Print("ORDER ", Size(W), "\\n");
cls := ConjugacyClasses(W);;
for c in cls do Print("CL ", Size(c), " ", ListPerm(Representative(c), 240), "\\n"); od;
QUIT;
""" % gens
    txt = run_gap(prog)
    order = int(re.search(r"ORDER (\d+)", txt).group(1))
    cls = [(int(sz), np.array([int(v) - 1 for v in lst.split(",")], dtype=np.int64))
           for sz, lst in re.findall(r"CL (\d+) \[([^\]]*)\]", txt)]
    assert order == 696729600
    assert len(cls) == 112 and sum(sz for sz, _ in cls) == order
    out("P0 |W(E8)| = %d (GAP); number of conjugacy classes = %d; sum of class sizes = |W|" % (order, len(cls)))
    tlog("GAP classes")
    rng = random.Random(9001)
    table = {}
    table_ct = {}
    rows = []
    for sz, g in cls:
        cp = charpoly_int(mat(g))
        pq, l, mask, f = is_pqc(g)
        pq2 = is_pqc(g, "last")[0]
        h = ID.copy()
        for _ in range(30):
            h = comp(h, REFL[rng.randrange(120)])
        g3 = comp(comp(h, g), inv(h))
        pq3 = is_pqc(g3)[0]
        assert pq == pq2 == pq3        # consistency with DL24 Prop. 6 (every reduced factorization works)
        key = (cp, int(mask.sum()))
        assert key not in table
        table[key] = dict(size=sz, pqc=pq, ell=l, rep=g)
        ct = cycle_type(g)
        assert (cp, ct) not in table_ct
        table_ct[(cp, ct)] = sz
        rows.append((l, cp, int(mask.sum()), sz, pq))
    rows.sort()
    out("P0 (charpoly, |Phi_x|) separates the 112 classes: True; (charpoly, cycle type on roots) also: True")
    out("P0 per class: l = codim V^w, |Phi_w| = roots of W_w, size, |C_W(w)|, pqC, charpoly")
    for k, (l, cp, nphi, sz, pq) in enumerate(rows):
        out("P0 class %3d: l=%d |Phi|=%3d size=%9d |C|=%9d pqC=%d charpoly=%s" %
            (k + 1, l, nphi, sz, order // sz, int(pq), cp_str(cp)))
    npqc = sum(1 for r in rows if r[4])
    nell = sum(1 for r in rows if r[0] == 8)
    nqc = sum(1 for r in rows if r[0] == 8 and r[4])
    assert (npqc, nell, nqc) == (67, 30, 9)
    out("P0 SUMMARY: pqC classes %d of 112; elliptic classes %d; quasi-Coxeter (elliptic and pqC) %d" % (npqc, nell, nqc))
    out("P0 quasi-Coxeter charpolys: " + "; ".join(cp_str(r[1]) for r in rows if r[0] == 8 and r[4]))
    tlog("P0 done")

    # ------------------------------------------------------------------------------------------------- P1
    out("== P1: G'' = W(E8).mu8, reflections, the nine in-scope configurations ==")
    x = flint.fmpz_poly([0, 1])

    def cp_of(p):
        return tuple(int(c) for c in reversed(p.coeffs()))
    CP = {"C8": cp_of((x ** 4 + 1) ** 2), "x8-1": cp_of(x ** 8 - 1),
          "C": cp_of((x - 1) * (x + 1) * (x ** 4 + 1) * (x ** 2 + x + 1)),
          "D": cp_of((x - 1) * (x + 1) * (x ** 4 + 1) * (x ** 2 - x + 1)),
          "refl": cp_of((x - 1) ** 7 * (x + 1))}
    byname = {}
    for nm in ["C8", "C", "D", "refl"]:
        ks = [k for k in table if k[0] == CP[nm]]
        assert len(ks) == 1, nm
        byname[nm] = ks[0]
    ks = sorted([k for k in table if k[0] == CP["x8-1"]], key=lambda k: table[k]["size"])
    assert len(ks) == 2
    byname["A"], byname["B"] = ks
    assert table[byname["refl"]]["size"] == 120
    for nm in ["C8", "A", "B", "C", "D"]:
        d = table[byname[nm]]
        assert d["size"] == SIZE_EXPECTED[nm]
        out("P1 W-class %-2s: charpoly %s, unique class with this charpoly: %s, size %d, |C_W| = %d, l = %d, pqC = %d"
            % (nm, cp_str(byname[nm][0]), "yes" if nm not in ("A", "B") else "no (A, B share it)",
               d["size"], order // d["size"], d["ell"], int(d["pqc"])))
    # classes of -w
    for nm in ["C8", "A", "B", "C", "D"]:
        g = NEG[table[byname[nm]]["rep"]]
        m_, _ = phi_x(g)
        kk = (charpoly_int(mat(g)), int(m_.sum()))
        other = [n2 for n2 in ["C8", "A", "B", "C", "D"] if byname[n2] == kk]
        out("P1 -(%s) = %s" % (nm, other[0]))
        assert other[0] == {"C8": "C8", "A": "A", "B": "B", "C": "D", "D": "C"}[nm]
    # reflections of G'': rank(zeta^s w - 1) = 1 only for s = 0 and w a reflection
    nrefl = 0
    for k in sorted(table):
        for s in range(4):
            sp = spectrum(k[0], s)
            if sum(1 for q in sp if q == 0) == 7:
                nrefl += 1
                assert s == 0 and k == byname["refl"]
    assert nrefl == 1
    out("P1 the only G''-class (W-class, s) of rank one is (reflections, 0): the reflections of G'' are the 120 reflections of W")
    # configurations
    for name, prob, s1, s2, m in CONFIGS:
        X = {"I": "C8", "III-A": "A", "III-B": "B", "III-C": "C", "III-D": "D"}[prob]
        sp1 = spectrum(byname["C8"][0], s1)
        sp2 = spectrum(byname[X][0], s2)
        assert sp1 == SPEC_EXPECTED[("C8", s1)] and sp2 == SPEC_EXPECTED[(X, s2)]
        assert (s1 + s2) % 4 == 0
        r1 = 8 - sp1.count(0)
        r2 = 8 - sp2.count(0)
        assert r1 + r2 + m == 22 and r1 == 6 and r2 == (6 if prob == "I" else 7)
        mus = [sp1, sp2] + [spectrum(byname["refl"][0], 0)] * m
        hodge = set()
        for a in range(24):
            if gcd(a, 24) != 1:
                continue
            h10 = sum(((a * q) % 1) for sp in mus for q in sp) - 8
            h01 = sum((1 - (a * q) % 1) for sp in mus for q in sp if (a * q) % 1 != 0) - 8
            hodge.add((h10, h01))
        assert hodge == {(3, 3)}
        out("P1 %-20s specials (C8,s=%d) spec %s rank %d ; (%s,s=%d) spec %s rank %d ; %d reflections ; "
            "rank sum %d ; CW Hodge (3,3) for all a in (Z/24)^x" %
            (name, s1, fmt_spec(sp1), r1, X, s2, fmt_spec(sp2), r2, m, r1 + r2 + m))
    out("P1 twin automorphism phi(zeta^s w) = zeta^{3s} w: (C8,1)<->(C8,3), (X,3)->(X,1), (X,1)->(X,3) [3*3=9=1 mod 8], "
        "reflections fixed: maps L1+X onto L2+X and (e)(I) onto itself")
    out("P1 parity: det x = (-1)^m and det x = (-1)^{l(x)}, so l(x) = m mod 2 and m - l(x) >= 2 (asserted for every pair class in P2)")
    tlog("P1 done")

    # ------------------------------------------------------------------------------------------------- P2
    out("== P2: pair classes, good pairs, moves, escapes ==")
    rng = random.Random(20261222)
    while True:
        g = ID.copy()
        for _ in range(40):
            g = comp(g, REFL[rng.randrange(120)])
        if charpoly_int(mat(g)) == CP["C8"]:
            break
    w0 = g
    keys, perms = bfs_class(w0)
    assert len(keys) == SIZE_EXPECTED["C8"]
    out("P2 C8 enumerated by BFS under conjugation by simple reflections: %d elements (= |W|/192)" % len(keys))
    tlog("C8 BFS")
    anchors = {"C8": w0}
    for nm in ["A", "B", "C", "D"]:
        while True:
            g = ID.copy()
            for _ in range(40 + rng.randrange(2)):
                g = comp(g, REFL[rng.randrange(120)])
            cp = charpoly_int(mat(g))
            if cp != byname[nm][0]:
                continue
            m_, _ = phi_x(g)
            if (cp, int(m_.sum())) == byname[nm]:
                break
        anchors[nm] = g
    # GAP: centralizers of the anchors and a class-wise Burnside count of the pair classes (independent of P2)
    prog = """
W := Group(%s);;
cls := ConjugacyClasses(W);;
cyc := List(cls, c -> CycleStructurePerm(Representative(c)));;
ident := function(g) local cs, cand; cs := CycleStructurePerm(g);
  cand := Filtered([1..Length(cls)], i -> cyc[i] = cs);
  if Length(cand) = 1 then return cand[1]; fi;
  return First(cand, i -> g in cls[i]); end;;
w0 := %s;;
Cw := Centralizer(W, w0);;
cnt := ListWithIdenticalEntries(Length(cls), 0);;
for y in Elements(Cw) do i := ident(y); cnt[i] := cnt[i] + 1; od;
sz8 := Size(cls[ident(w0)]);;
burn := function(u) local Cu, S, K, i;
  Cu := Centralizer(W, u); S := 0;
  for K in ConjugacyClasses(Cu) do i := ident(Representative(K));
    S := S + Size(K) * sz8 * cnt[i] / Size(cls[i]); od;
  return S / Size(Cu); end;;
""" % (gens, gap_perm(w0))
    for nm in ["C8", "A", "B", "C", "D"]:
        prog += """u := %s;; C := Centralizer(W, u);;
Print("ANCHOR %s ", Size(C), " ", Size(ConjugacyClass(W, u)), " ", burn(u), "\\n");
for c in Elements(C) do Print("EL %s ", ListPerm(c, 240), "\\n"); od;
""" % (gap_perm(anchors[nm]), nm, nm)
    prog += "QUIT;\n"
    txt = run_gap(prog)
    tlog("GAP centralizers + Burnside")
    cent = {}
    burnside = {}
    for nm in ["C8", "A", "B", "C", "D"]:
        mm = re.search(r"ANCHOR %s (\d+) (\d+) (\d+)" % nm, txt)
        csz, clsz, bc = int(mm.group(1)), int(mm.group(2)), int(mm.group(3))
        assert csz * clsz == order and clsz == SIZE_EXPECTED[nm]
        els = [np.array([int(v) - 1 for v in s.split(",")], dtype=np.int64)
               for s in re.findall(r"EL %s \[([^\]]*)\]" % nm, txt)]
        els.sort(key=lambda h: tuple(h[SIMPLE]))
        assert len(els) == csz
        u = anchors[nm]
        for h in els:
            assert np.array_equal(comp(h, u), comp(u, h))
        assert any(np.array_equal(h, NEG) for h in els)
        cent[nm] = els
        burnside[nm] = bc
    results = {}
    store = {}
    for prob, X, m in PROBLEMS:
        tlog("problem " + prob)
        u0 = anchors[X]
        els = cent[X]
        out("-- P2 problem %s: second special in class %s (|C_W(u0)| = %d), m = %d reflections" % (prob, X, len(els), m))
        gens_c = pick_generators(els)
        lab = class_labels(keys, perms, gens_c)
        reps = np.unique(lab)
        cls_of_index = np.searchsorted(reps, lab).astype(np.int32)
        sizes = np.bincount(cls_of_index)
        assert int(sizes.sum()) == len(keys)
        assert np.all((len(els) // 2) % sizes == 0)          # -1 in C_W(u0) acts trivially
        npairs = len(reps)
        out("P2 %s pair classes (C_W(u0)-orbits on C8): %d ; sum of orbit sizes = %d = |C8| ; lower bound |C8|/(|C|/2) = %d"
            % (prob, npairs, int(sizes.sum()), len(keys) // (len(els) // 2)))
        Wrep = perms[reps]
        D = per_rep_data(Wrep, u0, table)
        tlog("per-rep data")
        assert np.all((D["ell"] - m) % 2 == 0) and np.all(m - D["ell"] >= 2)
        ells = {int(k): int(v) for k, v in zip(*np.unique(D["ell"], return_counts=True))}
        good = D["pqc"] & D["transP"]
        res = dict(pairs=npairs, ell=ells, pqc=int(D["pqc"].sum()), trans0=int(D["trans0"].sum()),
                   good=int(good.sum()), needWx=int((good & ~D["trans0"]).sum()), notgood=int((~good).sum()))
        out("P2 %s l(x) distribution %s ; parity l(x) = m mod 2 and m - l(x) >= 2: all classes" % (prob, ells))
        out("P2 %s x pqC: %d ; <w,u0> transitive on reflections: %d ; good (x pqC and <w,u0,W_x> transitive): %d "
            "(of which %d need W_x) ; not good: %d" % (prob, res["pqc"], res["trans0"], res["good"], res["needWx"],
                                                        res["notgood"]))
        # direct per-element check of the class-table lookup on a sample of pair classes
        srng = random.Random(len(reps))
        for _ in range(25):
            v = srng.randrange(npairs)
            w = Wrep[v].astype(np.int64)
            xx = NEG[inv(comp(w, u0))]
            pq, l, mask, f = is_pqc(xx)
            assert pq == D["pqc"][v] and l == D["ell"][v] and np.array_equal(mask, D["phi"][v])
        out("P2 %s sample check (25 classes): batched Phi_x, l(x), pqC agree with the direct per-element computation" % prob)
        T = move_targets(keys, Wrep, u0, cls_of_index)
        tlog("moves")
        # braid-word check of the three move formulas on a sample
        s1, s2 = 1, 3
        for _ in range(30):
            v = srng.randrange(npairs)
            r = srng.randrange(120)
            w = Wrep[v].astype(np.int64)
            S1, S2, rr = (s1, w), (s2, u0), (0, REFL[r])
            tup = [S1, S2, rr, rr]
            for k, word in enumerate([[(1, -1), (1, -1)], [(1, 1), (1, 1)], [(1, -1), (0, 1), (0, 1), (1, -1)]]):
                nt = apply_word(tup, word)
                assert geq(tuple_product(nt), tuple_product(tup))
                assert nt[2][0] == 0 and nt[3][0] == 0
                c = (0, REFL[r]) if k != 1 else ginv(gmul(S2, rr))
                assert geq(gmul(gmul(c, nt[1]), ginv(c)), S2)
                a1 = gmul(gmul(c, nt[0]), ginv(c))
                assert a1[0] == s1
                rp = REFL[r]
                if k == 0:
                    wf = comp(comp(rp, w), rp)
                elif k == 1:
                    ur = comp(u0, rp)
                    wf = comp(comp(inv(ur), w), ur)
                else:
                    v_ = comp(comp(rp, w), rp)
                    wf = comp(comp(v_, w), inv(v_))
                assert np.array_equal(a1[1], wf)
                idx = lookup(keys, pack_keys(wf[SIMPLE][None, :]))[0]
                assert cls_of_index[idx] == T[v, r, k]
        out("P2 %s move formulas m, p, q (table of note 3.3) checked against the braid words on 30 sampled (class, r)" % prob)
        edges, reach = good_connectivity(T, good)
        assert reach == res["good"]
        res["edges"] = edges
        out("P2 %s good-good directed edges (good class, r, move in {m,p}) with good target: %d ; good classes reached "
            "from one good class along m,p edges: %d of %d -> the good classes form ONE class" %
            (prob, edges, reach, res["good"]))
        rounds, left = escape_rounds(T, D, u0, good, Wrep)
        assert left == 0
        res["rounds"] = rounds
        tot = tuple(sum(rd[i] for rd in rounds) for i in (1, 2, 3))
        res["ABC"] = tot
        for i, rd in enumerate(rounds):
            out("P2 %s escape round %d: uncertified before %d ; certified by (A) %d, (B) %d, (C) %d" % ((prob, i + 1) + rd))
        out("P2 %s escapes total (A/B/C) = %d/%d/%d ; rounds %d ; not certified: %d" %
            ((prob,) + tot + (len(rounds), left)))
        # comparison with the note
        nt_ = NOTE[prob]
        for key in ["pairs", "ell", "pqc", "trans0", "good", "needWx", "edges", "notgood"]:
            ok = res[key] == nt_[key]
            out("P2 %s compare-with-note %-8s mine=%s note=%s %s" % (prob, key, res[key], nt_[key], "MATCH" if ok else "DIFFER"))
        out("P2 %s compare-with-note A/B/C split mine=%s note=%s (procedure-dependent; not a claim checked here)" %
            (prob, tot, nt_["ABC"]))
        srounds, sleft = escape_sequential(T, D, u0, good, Wrep)
        assert sleft == 0
        stot = tuple(sum(rd[i] for rd in srounds) for i in (1, 2, 3))
        out("P2 %s sequential variant (Gauss-Seidel, increasing class index): rounds %s ; totals (A/B/C) = %d/%d/%d ; "
            "passes %d ; not certified: %d" % ((prob, srounds) + stot + (len(srounds), sleft)))
        results[prob] = res
        cand = sorted(srng.sample(range(npairs), 400))
        store[prob] = dict(u0=u0, reps=[Wrep[v].astype(np.int64) for v in cand])
        del T, D, Wrep, lab, cls_of_index
    # III-C and III-D: negation isomorphism
    same = all(results["III-C"][k] == results["III-D"][k] for k in ["pairs", "ell", "pqc", "trans0", "good", "needWx",
                                                                    "edges", "notgood", "rounds"])
    assert same
    out("P2 III-C and III-D give identical data, including the per-round escape splits (w -> -w, u0 -> -u0 is an "
        "isomorphism of the two pair problems since D = -C, C8 = -C8)")
    tlog("P2 done")

    # ------------------------------------------------------------------------------------------------- P3
    out("== P3: independent Burnside count of the pair classes (GAP, class-wise) ==")
    for prob, X, m in PROBLEMS:
        assert burnside[X] == results[prob]["pairs"]
        out("P3 %s: (1/|C_W(u0)|) sum_{c in C_W(u0)} |C8 cap C_W(c)| = %d = number of pair classes of P2" %
            (prob, burnside[X]))
    del keys, perms

    # ------------------------------------------------------------------------------------------------- P4
    out("== P4: own representative Nielsen tuples and Theorem A certificates ==")
    table_key = {}
    for k, d in table.items():
        table_key[k] = d["size"]
    name_of_key = {byname[nm]: nm for nm in ["C8", "A", "B", "C", "D", "refl"]}

    def class_of(g):
        mk, _ = phi_x(g[1])
        return name_of_key.get((charpoly_int(mat(g[1])), int(mk.sum())), "other"), g[0]

    tuples_done = 0
    for ci, (name, prob, s1, s2, m) in enumerate(CONFIGS):
        reps_ = [(ci, 0)] + ([(ci, 1)] if prob == "I" else [])
        for (cj, sub) in reps_:
            tlog("certificate " + name)
            X = {"I": "C8", "III-A": "A", "III-B": "B", "III-C": "C", "III-D": "D"}[prob]
            trng = random.Random(1000 * cj + 17 * sub + 5)
            u0 = store[prob]["u0"]
            tries = 0
            while True:
                tries += 1
                w = store[prob]["reps"][trng.randrange(len(store[prob]["reps"]))]
                xx = NEG[inv(comp(w, u0))]
                f = reduced_factorization(xx)
                block = [(0, REFL[b]) for b in f]
                for _ in range((m - len(f)) // 2):
                    t = trng.randrange(120)
                    pos = trng.randrange(len(block) + 1)
                    block[pos:pos] = [(0, REFL[t]), (0, REFL[t])]
                T = [(s1, w), (s2, u0)] + block
                assert geq(tuple_product(T), gid())
                # Lemma 3.1(c) on (g, p, p) with g = S1 and p = a pair reflection: the pair passes g unchanged,
                # and the full twist of (g, p, p) is conjugation by g
                pr = [j for j in range(2, len(T) - 1) if geq(T[j], T[j + 1])][0]
                g3 = [T[0], T[pr], T[pr]]
                assert all(geq(a_, b_) for a_, b_ in zip(apply_word(g3, [(0, -1), (1, -1)]), [T[pr], T[pr], T[0]]))
                tw = apply_word(g3, [(i, 1) for i in full_twist(0, 2)])
                cj = gmul(gmul(T[0], T[pr]), ginv(T[0]))
                assert geq(tw[0], T[0]) and geq(tw[1], cj) and geq(tw[2], cj)
                T = apply_word(T, [(trng.randrange(len(T) - 1), trng.choice([1, -1])) for _ in range(60)])
                if generates_Gpp(T):
                    break
            N = len(T)
            assert geq(tuple_product(T), gid())
            # Lemma 3.1(b): the full twist of the points 2..N acts as simultaneous conjugation by g_1^{+-1}
            tw = apply_word(T, [(i, 1) for i in full_twist(1, N - 1)])
            g1, g1i = T[0], ginv(T[0])
            assert (all(geq(a_, gmul(gmul(g1, b_), g1i)) for a_, b_ in zip(tw, T)) or
                    all(geq(a_, gmul(gmul(g1i, b_), g1)) for a_, b_ in zip(tw, T)))
            ms = sorted([class_of(g) for g in T])
            want = sorted([("C8", s1), (X, s2)] + [("refl", 0)] * m)
            assert ms == want
            data = h1_setup(T)
            assert (data["dimZ"], data["dimB"], sum(data["ranks"])) == (14, 8, 22)
            hod = set()
            specs = [spectrum(charpoly_int(mat(g[1])), g[0]) for g in T]
            for a in range(24):
                if gcd(a, 24) == 1:
                    h10 = sum(((a * q) % 1) for sp in specs for q in sp) - 8
                    h01 = sum((1 - (a * q) % 1) for sp in specs for q in sp if (a * q) % 1 != 0) - 8
                    hod.add((h10, h01))
            assert hod == {(3, 3)}
            out("-- P4 %s tuple %d (pair class drawn from problem %s; %d draw(s)); N = %d" % (name, sub + 1, prob, tries, N))
            for i, g in enumerate(T):
                if g[0] == 0 and not np.array_equal(g[1], ID):
                    out("P4   entry %2d: s=0 reflection in root %s" % (i + 1, tuple(int(t) for t in R[refl_root(g[1])])))
                else:
                    out("P4   entry %2d: s=%d W-part %s, images of simple roots %s" %
                        (i + 1, g[0], class_of(g)[0], [tuple(int(t) for t in R[a]) for a in g[1][SIMPLE]]))
            out("P4   product 1: yes ; class multiset = configuration: yes ; generates G'' (line closure + odd s): yes")
            out("P4   Z^1_par / B^1 / H^1_par = %d / %d / %d ; Chevalley-Weil (h10,h01) = (3,3) for all a in (Z/24)^x" %
                (data["dimZ"], data["dimB"], data["dimZ"] - data["dimB"]))
            found_b2, found_b1, n2, ntested = find_certificates(T, data, trng)
            assert found_b2 is not None
            out("P4   gamma search: %d two-block candidates, then seeded products of conjugated block twists; tested %d" % (n2, ntested))
            for tag, fd in [("B2", found_b2), ("B1", found_b1)]:
                if fd is None:
                    out("P4   no B1 certificate among the first %d candidate braids (B1 not needed: B2 holds)" % ntested)
                    continue
                if tag == "B1" and fd[3] == found_b2[3]:
                    continue
                gdesc, glen, res, nt = fd
                out("P4   CERT[%s] gamma = %s (T_[i,j]^o: full twist of the points i..j raised to the order of the "
                    "block product; s_i = sigma_i, words read left to right; %d letters; candidate #%d) fixes the tuple: yes"
                    % (tag, gdesc, glen, nt))
                out("P4     charpoly(M) norm-factors over Q: %s" %
                    " * ".join("(%s)^%d%s" % (f, mm, " [Phi_%d]" % k if k else "") for f, mm, k in res["normfacs"]))
                out("P4     P0 = %s (low-first, z = zeta8)" % pstr(res["P0"]))
                out("P4     sigma(P0) = %s ; sigma(P0) != P0: %s" % (pstr(res["sP0"]), res["sigma_differs"]))
                out("P4     R = charpoly(C(sigma P0) (x) C(P0)^-1) = %s" % pstr(res["R"]))
                out("P4     N = prod_kappa kappa(R) = %s ; irreducible factors: %s ; cyclotomic factors: %d -> B2 %s" %
                    (fmpq_poly_of(res["N"]), ", ".join("(%s)^%d" % (f, mm) for f, mm, k in res["Nfacs"]),
                     sum(1 for f, mm, k in res["Nfacs"] if k), "HOLDS" if res["B2"] else "fails"))
                if "tau" in res:
                    ta, tb = res["tau"]
                    out("P4     P0 = x^2 - tau x + 1, tau = %s, sigma(tau) = %s ; |tau|>2: %s, |sigma(tau)|>2: %s -> B1 %s" %
                        (qs2(ta, tb), qs2(ta, -tb), res["B1_detail"][0], res["B1_detail"][1],
                         "HOLDS" if res["B1"] else "n/a"))
                else:
                    out("P4     P0 is not of the form x^2 - tau x + 1 with tau in Q(sqrt2): B1 not applicable")
            tuples_done += 1
    out("P4 SUMMARY: %d tuples (2 for (e)(I), 1 for each of the eight (e)(III) configurations), all certified by B2" % tuples_done)
    # internal consistency of the note's section 5 tau column (in-scope rows): the B1 label must be
    # "holds" iff exactly one of |tau|, |sigma(tau)| exceeds 2 (exact arithmetic in Q(sqrt2))
    note_tau = [("cfg01/101", -16, -12, True), ("cfg01/102", -22, 12, False), ("cfg04/401", -52, 36, True),
                ("cfg05/501", -16, -9, False), ("cfg06/601", -4, 3, True), ("cfg07/701", -10, 6, True),
                ("cfg08/801", -4, -4, True), ("cfg09/901", -4, -3, True), ("cfg10/1001", -10, -6, True),
                ("cfg11/1101", -40, -21, False)]
    for nm, a, b, lab in note_tau:
        g1, g2 = abs_gt2(F_(a), F_(b)), abs_gt2(F_(a), F_(-b))
        assert (g1 != g2) == lab
        assert b != 0 and a != 0          # sigma(tau) != +-tau, consistent with B2 (mu/lambda real, not +-1)
    out("P4 note section 5 (in-scope rows): the B1 labels holds/n-a agree with the printed tau, sigma(tau) in all %d rows"
        % len(note_tau))
    tlog("P4 done")
    out("ALL ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
