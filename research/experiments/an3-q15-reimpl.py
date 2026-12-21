#!/usr/bin/env python3
"""AN3 -- independent from-scratch reimplementation for K = Q(sqrt(-15)).

Only project input: packet /tmp/an-packets/p3-q15-targets.md (claims T3.1-T3.7).
Exact arithmetic only (python-flint fmpq_poly / fmpq, Python ints, GAP integers/cyclotomics).
Deterministic: all iteration over sets is via sorted(); seeded random.Random only.
Run from the repository root:
    python3 research/experiments/an3-q15-reimpl.py > research/experiments/an3-q15-reimpl.out
Timings go to stderr only.
"""
import os
import sys
import time
import random
import subprocess
from math import comb, gcd

from flint import fmpq_poly, fmpq, fmpz_poly

T_START = time.time()


def tlog(msg):
    print("[%9.1fs] %s" % (time.time() - T_START, msg), file=sys.stderr, flush=True)


def out(*a):
    print(*a, flush=True)


def head(s):
    out("")
    out("=" * 78)
    out(s)
    out("=" * 78)


GAP = os.path.expanduser("~/opt/gap-4.14.0/gap")


def run_gap(code):
    r = subprocess.run([GAP, "-q", "-b", "-o", "4g"], input=code + "\nQUIT;\n",
                       capture_output=True, text=True, timeout=3000)
    assert r.returncode == 0, r.stderr
    return r.stdout


def gap_lines(code, tag):
    res = []
    for line in run_gap('SetPrintFormattingStatus("*stdout*", false);\n' + code).splitlines():
        if line.startswith(tag + " "):
            res.append(line[len(tag) + 1:].split())
    return res


# ---------------------------------------------------------------------------
# The field Q(zeta_15) (contains F = Q(sqrt-3, sqrt5)); elements = fmpq_poly mod Phi_15
# ---------------------------------------------------------------------------
PHI = fmpq_poly([int(c) for c in fmpz_poly.cyclotomic(15).coeffs()])
XP = fmpq_poly([0, 1])
F0 = fmpq_poly([])
F1 = fmpq_poly([1])
ZPOW = [(XP ** k) % PHI for k in range(15)]
UNITS15 = [k for k in range(1, 15) if gcd(k, 15) == 1]          # Gal(Q(zeta15)/Q)


def fz(k):
    return ZPOW[k % 15]


def fmul(a, b):
    return (a * b) % PHI


def finv(a):
    g, s, t = a.xgcd(PHI)
    assert g == 1
    return s % PHI


def fgal(a, k):
    """kappa_k : zeta15 -> zeta15^k"""
    return a(ZPOW[k % 15]) % PHI


def fkey(a):
    return tuple((int(c.p), int(c.q)) for c in a.coeffs())


def fq(a):
    """rational number if a is rational, else None"""
    if a.degree() <= 0:
        cs = a.coeffs()
        return fmpq(0) if not cs else cs[0]
    return None


def zeta30(m):
    m %= 30
    v = fz(8 * m)
    return v if m % 2 == 0 else -v


ZETA5 = fz(3)
SQRT5 = (fz(3) - fz(6) - fz(9) + fz(12)) % PHI      # Gauss sum, = +sqrt5 for zeta15 = e^{2 pi i/15}
OMEGA = fz(5)
GOLD = (F1 + SQRT5) * fmpq(1, 2)
assert fmul(SQRT5, SQRT5) == fmpq_poly([5])
assert fmul(GOLD, GOLD) == (GOLD + F1) % PHI
assert fgal(SQRT5, 2) == -SQRT5 and fgal(SQRT5, 4) == SQRT5
SQRTM3 = (2 * OMEGA + F1) % PHI
assert fmul(SQRTM3, SQRTM3) == fmpq_poly([-3])
assert fgal(SQRTM3, 2) == -SQRTM3                    # sigma: sqrt-3 -> -sqrt-3, sqrt5 -> -sqrt5
assert fgal(fmul(SQRT5, SQRTM3), 2) == fmul(SQRT5, SQRTM3)   # fixes sqrt(-15)


# ---------- linear algebra over the field ----------
def mzero(m, n):
    return [[F0] * n for _ in range(m)]


def mid(n):
    M = mzero(n, n)
    for i in range(n):
        M[i][i] = F1
    return M


def mmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    C = []
    for i in range(n):
        Ai = A[i]
        row = []
        for j in range(p):
            s = F0
            for k in range(m):
                if Ai[k] and B[k][j]:
                    s = s + Ai[k] * B[k][j]
            row.append(s % PHI)
        C.append(row)
    return C


def mvec(A, v):
    res = []
    for row in A:
        s = F0
        for a, b in zip(row, v):
            if a and b:
                s = s + a * b
        res.append(s % PHI)
    return res


def vadd(u, v):
    return [a + b for a, b in zip(u, v)]


def vsub(u, v):
    return [a - b for a, b in zip(u, v)]


def msub(A, B):
    return [[a - b for a, b in zip(r, s)] for r, s in zip(A, B)]


def mscal(c, A):
    return [[fmul(c, a) for a in r] for r in A]


def mgal(A, k):
    return [[fgal(a, k) for a in r] for r in A]


def mkey(A):
    return tuple(fkey(a) for r in A for a in r)


def rref(M):
    M = [list(r) for r in M]
    m = len(M)
    n = len(M[0]) if m else 0
    piv = []
    r = 0
    for c in range(n):
        p = None
        for i in range(r, m):
            if M[i][c]:
                p = i
                break
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        iv = finv(M[r][c])
        M[r] = [fmul(iv, a) for a in M[r]]
        for i in range(m):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f * b) % PHI for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == m:
            break
    return M, piv


def rank(M):
    return len(rref(M)[1])


def nullspace(M, n):
    """basis of {x in F^n : M x = 0}"""
    if not M:
        return [[F1 if i == j else F0 for i in range(n)] for j in range(n)]
    R, piv = rref(M)
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        x = [F0] * n
        x[f] = F1
        for i, c in enumerate(piv):
            x[c] = -R[i][f]
        basis.append(x)
    return basis


def solve_coords(cols, v):
    """coordinates of v in the span of the independent vectors cols (asserts membership)"""
    n = len(cols)
    M = [[cols[j][i] for j in range(n)] + [v[i]] for i in range(len(v))]
    R, piv = rref(M)
    assert n not in piv, "vector not in span"
    assert piv == list(range(n))
    return [R[i][n] for i in range(n)]


def charpoly(A):
    """Faddeev-LeVerrier; coefficient list low -> high, monic"""
    n = len(A)
    c = [F0] * (n + 1)
    c[n] = F1
    Mk = mzero(n, n)
    for k in range(1, n + 1):
        Mk = mmul(A, Mk)
        for i in range(n):
            Mk[i][i] = Mk[i][i] + c[n - k + 1]
        AM = mmul(A, Mk)
        tr = F0
        for i in range(n):
            tr = tr + AM[i][i]
        c[n - k] = (tr * fmpq(-1, k)) % PHI
    return c


# ---------- polynomials over the field (lists low -> high) ----------
def ptrim(p):
    p = list(p)
    while p and not p[-1]:
        p.pop()
    return p


def pmul(p, q):
    if not p or not q:
        return []
    r = [F0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if not a:
            continue
        for j, b in enumerate(q):
            if b:
                r[i + j] = r[i + j] + a * b
    return ptrim([x % PHI for x in r])


def pdivmod(p, q):
    p = ptrim(p)
    q = ptrim(q)
    assert q
    iv = finv(q[-1])
    dq = len(q) - 1
    quo = [F0] * max(len(p) - dq, 1)
    p = list(p)
    while len(p) - 1 >= dq and p:
        c = fmul(p[-1], iv)
        s = len(p) - 1 - dq
        quo[s] = c
        for i in range(dq + 1):
            p[s + i] = (p[s + i] - c * q[i]) % PHI
        p = ptrim(p)
    return ptrim(quo), p


def pmonic(p):
    p = ptrim(p)
    iv = finv(p[-1])
    return [fmul(iv, a) for a in p]


def pgcd(p, q):
    p, q = ptrim(p), ptrim(q)
    while q:
        p, q = q, pdivmod(p, q)[1]
    return pmonic(p)


def ppowx_mod(L, P):
    """x^L mod P"""
    res = [F1]
    base = pdivmod([F0, F1], P)[1]
    while L:
        if L & 1:
            res = pdivmod(pmul(res, base), P)[1]
        base = pdivmod(pmul(base, base), P)[1]
        L >>= 1
    return res


def euler_phi(k):
    r, n, p = k, k, 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            r -= r // p
        p += 1
    if n > 1:
        r -= r // n
    return r


def pnorm(P):
    """prod over Gal(Q(zeta15)/Q) of kappa(P), as an fmpq_poly (asserts rationality)"""
    Nn = [F1]
    for k in UNITS15:
        Nn = pmul(Nn, pgal(P, k))
    coeffs = [fq(a) for a in Nn]
    assert all(c is not None for c in coeffs), "norm not rational"
    return fmpq_poly(coeffs)


def cyclotomic_index(f):
    """k if the irreducible fmpq_poly f is (a scalar multiple of) Phi_k, else None; k <= 2 e^2"""
    d = f.degree()
    fm = f * (1 / f.coeffs()[-1])
    for k in range(1, 2 * d * d + 1):
        if euler_phi(k) == d:
            if fmpq_poly([int(x) for x in fmpz_poly.cyclotomic(k).coeffs()]) == fm:
                return k
    return None


def p_nonroot_part(P, m=None):
    """P0: remove all root-of-unity roots (with multiplicity) of P over Q(zeta15).
    A root of unity root z of P is a root of N(P) = prod_kappa kappa(P) in Q[x], so its minimal
    polynomial Phi_k is a cyclotomic irreducible factor of N(P).  Psi := product of those factors
    (squarefree); P0 is obtained by dividing P by gcd(P, Psi) until the gcd is 1."""
    _, facs = pnorm(P).factor()
    ks = sorted(set(k for k in (cyclotomic_index(f) for f, _ in facs) if k is not None))
    Psi = [F1]
    for k in ks:
        Psi = pmul(Psi, [fmpq_poly([int(c)]) for c in fmpz_poly.cyclotomic(k).coeffs()])
    P0 = pmonic(P)
    removed = []
    while len(P0) > 1:
        g = pgcd(P0, Psi)
        if len(g) == 1:
            break
        removed.append(g)
        P0 = pmonic(pdivmod(P0, g)[0])
    return P0, ks


def pgal(p, k):
    return [fgal(a, k) for a in p]


def companion(P):
    P = pmonic(P)
    d = len(P) - 1
    C = mzero(d, d)
    for i in range(1, d):
        C[i][i - 1] = F1
    for i in range(d):
        C[i][d - 1] = -P[i]
    return C


def kron(A, B):
    n, m = len(A), len(B)
    K = mzero(n * m, n * m)
    for i in range(n):
        for j in range(n):
            if not A[i][j]:
                continue
            for k in range(m):
                for l in range(m):
                    K[i * m + k][j * m + l] = fmul(A[i][j], B[k][l])
    return K


def minv(A):
    n = len(A)
    M = [list(A[i]) + [F1 if i == j else F0 for j in range(n)] for i in range(n)]
    R, piv = rref(M)
    assert piv[:n] == list(range(n))
    return [r[n:] for r in R]


# ---------- exact real comparisons in Q(sqrt5) ----------
def qsqrt5_parts(t):
    """t in Q(sqrt5) -> (a, b) with t = a + b sqrt5 (asserts)"""
    for k in (4, 11, 14):
        assert fgal(t, k) == t, "not in Q(sqrt5)"
    a = fq((t + fgal(t, 2)) * fmpq(1, 2) % PHI)
    b = fq(fmul((t - fgal(t, 2)) % PHI, SQRT5) * fmpq(1, 10) % PHI)
    assert a is not None and b is not None
    assert (fmpq_poly([a]) + b * SQRT5) % PHI == t
    return a, b


def sign_qs5(a, b):
    """sign of a + b sqrt5 (real embedding sqrt5 > 0)"""
    if b == 0:
        return (a > 0) - (a < 0)
    if a == 0:
        return (b > 0) - (b < 0)
    if (a > 0) == (b > 0):
        return 1 if a > 0 else -1
    # opposite signs: compare a^2 with 5 b^2
    d = a * a - 5 * b * b
    if d == 0:
        return 0
    return (1 if a > 0 else -1) if d > 0 else (1 if b > 0 else -1)


def abs_gt2(a, b):
    """|a + b sqrt5| > 2"""
    return sign_qs5(a - 2, b) > 0 or sign_qs5(a + 2, b) < 0


def fmt_qs5(a, b):
    return "%s + (%s)*sqrt5" % (a, b)


# ---------------------------------------------------------------------------
# Tests B1 / B2
# ---------------------------------------------------------------------------
def cyclo_check_rational(Np):
    """Np fmpq_poly; returns list of (factor, deg, mult, cyclotomic index k or None)"""
    c, facs = Np.factor()
    return [(f, f.degree(), e, cyclotomic_index(f)) for f, e in facs]


def test_B1(cp):
    """cp: charpoly (list over field). Returns (ok, info)."""
    P0, _ = p_nonroot_part(cp, len(cp) - 1)
    deg = len(P0) - 1
    info = {"degP0": deg, "P0": P0}
    if deg != 2 or P0[0] != F1:
        return False, info
    tau = -P0[1] % PHI
    try:
        a, b = qsqrt5_parts(tau)
    except AssertionError:
        return False, info
    g1 = abs_gt2(a, b)
    g2 = abs_gt2(a, -b)          # sigma(tau) = a - b sqrt5
    info.update(tau=(a, b), abs_tau_gt2=g1, abs_sigma_tau_gt2=g2)
    return (g1 != g2), info


def test_B2(cp):
    P0, _ = p_nonroot_part(cp, len(cp) - 1)
    d = len(P0) - 1
    if d == 0:
        return False, {"degP0": 0, "degR": 0, "degN": 0, "factor_degs": [], "cyclotomic_factors": []}
    sP0 = pgal(P0, 2)
    Kmat = kron(companion(sP0), minv(companion(P0)))
    R = charpoly(Kmat)
    Np = pnorm(R)        # prod over Gal(Q(zeta15)/Q), n = 15
    facs = cyclo_check_rational(Np)
    ok = all(h is None for (_, _, _, h) in facs)
    return ok, {"degP0": d, "degR": len(R) - 1, "degN": Np.degree(),
                "factor_degs": sorted((dd, e) for (_, dd, e, _) in facs),
                "cyclotomic_factors": sorted(h for (_, _, _, h) in facs if h is not None)}


def poly_str(p):
    """polynomial over the field, coefficients printed in the basis 1, sqrt5, sqrt-3, sqrt-15 when in F"""
    terms = []
    for i, a in enumerate(p):
        terms.append("[%s]x^%d" % (fstr(a), i))
    return " + ".join(terms)


def fstr(a):
    """write an element of F = Q(sqrt-3, sqrt5) as r0 + r1 sqrt5 + r2 sqrt-3 + r3 sqrt-15"""
    s15 = fmul(SQRT5, SQRTM3)
    basis = [F1, SQRT5, SQRTM3, s15]
    # coordinates by averaging over Gal(F/Q) = restrictions of kappa_1, kappa_2, kappa_7, kappa_14
    klein = (1, 2, 7, 14)
    vals = {}
    for k in klein:
        vals[k] = fgal(a, k)
    sg = {}
    for k in klein:
        sg[k] = (1 if fgal(SQRT5, k) == SQRT5 else -1, 1 if fgal(SQRTM3, k) == SQRTM3 else -1)
    assert sorted(sg.values()) == [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    r = []
    for idx in range(4):
        acc = F0
        for k in klein:
            e5, e3 = sg[k]
            c = [1, e5, e3, e5 * e3][idx]
            acc = acc + c * vals[k]
        acc = (acc * fmpq(1, 4)) % PHI
        acc = fmul(acc, finv(basis[idx]))
        q = fq(acc)
        if q is None:
            return "<not in F: %s>" % str(a)
        r.append(q)
    s = (fmpq_poly([r[0]]) + r[1] * basis[1] + r[2] * basis[2] + r[3] * basis[3]) % PHI
    if s != a:
        return "<not in F: %s>" % str(a)
    return "%s+%s*s5+%s*sm3+%s*s15" % tuple(r)


# ---------------------------------------------------------------------------
# Hurwitz moves, cocycles, parabolic cohomology
# ---------------------------------------------------------------------------
class GroupFam:
    """abstract: element ids hashable; mul, inv, mat (U), order"""
    pass


def hurwitz(G, T, word):
    T = list(T)
    for (i, e) in word:
        a, b = T[i], T[i + 1]
        if e == 1:
            T[i], T[i + 1] = G.mul(G.mul(a, b), G.inv(a)), a
        else:
            T[i], T[i + 1] = b, G.mul(G.mul(G.inv(b), a), b)
    return tuple(T)


def inv_word(w):
    return [(i, -e) for (i, e) in reversed(w)]


class H1Par:
    def __init__(self, G, T, mats=None):
        self.G = G
        self.T = tuple(T)
        N = len(T)
        A = [G.mat(t) for t in T] if mats is None else mats
        u = len(A[0])
        self.u = u
        self.A = A
        I = mid(u)
        self.Bi = []
        self.r = []
        for Ai in A:
            D = msub(Ai, I)
            cols = [[D[i][c] for i in range(u)] for c in rref(D)[1]]     # pivot columns span Im(A_i - 1)
            self.Bi.append(cols)
            self.r.append(len(cols))
        self.offs = [0]
        for ri in self.r:
            self.offs.append(self.offs[-1] + ri)
        n = self.offs[-1]
        self.n = n
        # relation: sum_i A_1...A_{i-1} B_i c_i = 0
        P = mid(u)
        Rel = mzero(u, n)
        for i in range(N):
            for j, col in enumerate(self.Bi[i]):
                v = mvec(P, col)
                for k in range(u):
                    Rel[k][self.offs[i] + j] = v[k]
            P = mmul(P, A[i])
        assert all(not P[i][j] if i != j else P[i][j] == F1 for i in range(u) for j in range(u)), "product != 1"
        self.Z = nullspace(Rel, n)
        # invariants: common kernel of A_i - 1
        stack = []
        for Ai in A:
            stack += msub(Ai, I)
        self.inv_dim = len(nullspace(stack, u))
        # coboundaries
        self.Bc = []
        for k in range(u):
            w = [F1 if t == k else F0 for t in range(u)]
            self.Bc.append(self.v_to_c([vsub(mvec(Ai, w), w) for Ai in A]))
        self.dimB = rank(self.Bc)
        # H basis: extend B to basis of Z
        cur = [list(b) for b in self.Bc]
        rk = self.dimB
        self.H = []
        for z in self.Z:
            r2 = rank(cur + [z])
            if r2 > rk:
                cur.append(z)
                self.H.append(z)
                rk = r2
        assert rk == len(self.Z)
        assert self.dimB == u
        self.full = self.Bc + self.H        # basis of Z (columns)
        self.dim = len(self.H)

    def v_to_c(self, V):
        c = []
        for i, v in enumerate(V):
            c += solve_coords(self.Bi[i], v) if self.Bi[i] else []
            if not self.Bi[i]:
                assert all(not x for x in v)
        return c

    def c_to_v(self, c):
        V = []
        for i in range(len(self.T)):
            v = [F0] * self.u
            for j, col in enumerate(self.Bi[i]):
                cj_ = c[self.offs[i] + j]
                if cj_:
                    v = [(a + cj_ * b) % PHI for a, b in zip(v, col)]
            V.append(v)
        return V

    def act(self, word, V):
        """pull back the cocycle given by V along the braid word (letter by letter)"""
        G = self.G
        T = list(self.T)
        V = [list(v) for v in V]
        for (i, e) in word:
            a, b = T[i], T[i + 1]
            va, vb = V[i], V[i + 1]
            if e == 1:
                na = G.mul(G.mul(a, b), G.inv(a))
                Aa, Ana = G.mat(a), G.mat(na)
                V[i] = vsub(vadd(va, mvec(Aa, vb)), mvec(Ana, va))
                V[i + 1] = va
                T[i], T[i + 1] = na, a
            else:
                nb = G.mul(G.mul(G.inv(b), a), b)
                Bin = G.mat(G.inv(b))
                Aa = G.mat(a)
                V[i] = vb
                V[i + 1] = mvec(Bin, vsub(vadd(va, mvec(Aa, vb)), vb))
                T[i], T[i + 1] = b, nb
        assert tuple(T) == self.T, "braid does not stabilise T"
        return V

    def rho(self, word):
        cols = []
        nb = len(self.Bc)
        for h in self.H:
            V2 = self.act(word, self.c_to_v(h))
            c2 = self.v_to_c(V2)
            coords = solve_coords(self.full, c2)
            cols.append(coords[nb:])
        d = self.dim
        return [[cols[j][i] for j in range(d)] for i in range(d)]


def chevalley_weil(mats, k):
    """h^{1,0}, using eigenvalue exponents of kappa_k(A(t_i)); orders must divide 30"""
    u = len(mats[0])
    tot = fmpq(0)
    for A in mats:
        Ak = mgal(A, k)
        mult = 0
        for m in range(30):
            D = [[Ak[i][j] - (zeta30(m) if i == j else F0) for j in range(u)] for i in range(u)]
            e = u - rank(D)
            if e:
                tot += fmpq(m, 30) * e
                mult += e
        assert mult == u, "eigenvalues not 30th roots of unity"
    h10 = -u + tot
    return h10


# ---------------------------------------------------------------------------
# generic: pair normaliser and pair-free sets
# ---------------------------------------------------------------------------
def perm_inv(p):
    q = [0] * len(p)
    for i, x in enumerate(p):
        q[x] = i
    return tuple(q)


def pair_normalizer(n, gens, pairs):
    ginv = [perm_inv(g) for g in gens]
    M = {}
    reps = []
    orbsize = {}
    ident = tuple(range(n))
    for p in pairs:
        if p in M:
            continue
        M[p] = ident
        reps.append(p)
        q = [p]
        for x in q:
            mx = M[x]
            for g, gi in zip(gens, ginv):
                y = (g[x[0]], g[x[1]])
                if y not in M:
                    M[y] = tuple(mx[gi[t]] for t in range(n))
                    q.append(y)
        orbsize[p] = len(q)
    return M, reps, orbsize


def pair_free(n, cj, M, reps, orbsize, stabs, kmax, label, prodcheck=None):
    def norm(T):
        a, b = T[0], T[1]
        if a == b:
            return None
        m = M[(a, b)]
        return tuple([m[x] for x in T])

    results = {}
    prev = None
    for k in range(2, kmax + 1):
        if k == 2:
            cand = set(reps)
        else:
            cand = set()
            for T in sorted(prev):
                for x in range(n):
                    if x == T[-1]:
                        continue
                    s = norm(T[1:] + (x,))
                    if s is not None and s in prev:
                        cand.add(T + (x,))
        status = {}
        for T in sorted(cand):
            if T in status:
                continue
            seen = [T]
            seenset = {T}
            bad = False
            idx = 0
            while idx < len(seen) and not bad:
                U = seen[idx]
                idx += 1
                for j in range(k - 1):
                    a, b = U[j], U[j + 1]
                    V = U[:j] + (cj[a][b], a) + U[j + 2:]
                    W = norm(V)
                    if W is None or W not in cand:
                        bad = True
                        break
                    st = status.get(W)
                    if st is not None:
                        if not st:
                            bad = True
                            break
                        continue
                    if W not in seenset:
                        seenset.add(W)
                        seen.append(W)
            for U in seen:
                status[U] = not bad
        good = set(T for T in cand if status[T])
        size = sum(orbsize[(T[0], T[1])] for T in good)
        canon = set()
        for T in good:
            st = stabs[(T[0], T[1])]
            canon.add(min(tuple([g[x] for x in T]) for g in st))
        nprod1 = None
        if prodcheck is not None:
            nprod1 = sum(orbsize[(T[0], T[1])] for T in good if prodcheck(T))
        results[k] = (len(cand), len(good), size, len(canon), nprod1)
        out("  %s k=%d: normalised candidates=%d, normalised PF=%d, |PF_k|=%d, classes mod Inn=%d%s"
            % (label, k, len(cand), len(good), size, len(canon),
               "" if nprod1 is None else ", #(PF_k with product 1)=%d" % nprod1))
        tlog("%s PF_%d done" % (label, k))
        prev = good
        if not good:
            for kk in range(k + 1, kmax + 1):
                results[kk] = (0, 0, 0, 0, 0)
            break
    return results


# ===========================================================================
# PART A : Q = 3.A6 and G27
# ===========================================================================
def part_A():
    head("PART A: G27, Q = 3.A6 (T3.1, T3.2, T3.4, T3.6(a))")
    gapcode = r'''
G := PerfectGroup(IsPermGroup, 1080, 1);
Print("INFO nrperfect1080 ", NrPerfectGroups(1080), "\n");
Print("INFO perfect ", IsPerfect(G), " centre ", Size(Centre(G)), "\n");
Print("INFO quotient_is_A6 ", IdGroup(G/Centre(G)) = IdGroup(AlternatingGroup(6)), "\n");
cl := Filtered(ConjugacyClasses(G), c -> Order(Representative(c)) = 2);
Print("INFO involution_classes ", List(cl, Size), "\n");
t := CharacterTable(G);
chi := First(Irr(t), c -> Degree(c) = 3);
hom := IrreducibleRepresentationsDixon(G, chi);
gens := GeneratorsOfGroup(G);
for g in gens do
  m := Image(hom, g);
  for i in [1..3] do for j in [1..3] do
    Print("MAT ", Position(gens, g), " ", i, " ", j, " ", JoinStringsWithSeparator(List(CoeffsCyc(m[i][j], 15), String), " "), "\n");
  od; od;
od;
'''
    txt = run_gap('SetPrintFormattingStatus("*stdout*", false);\n' + gapcode)
    info = [l for l in txt.splitlines() if l.startswith("INFO")]
    for l in info:
        out("  GAP " + l)
    assert "INFO perfect true centre 3" in info
    assert "INFO quotient_is_A6 true" in info
    assert "INFO involution_classes [ 45 ]" in info
    gm = {}
    for l in txt.splitlines():
        if l.startswith("MAT "):
            w = l.split()
            gi, i, j = int(w[1]), int(w[2]) - 1, int(w[3]) - 1
            cs = [fmpq(int(x.split("/")[0]), int(x.split("/")[1]) if "/" in x else 1) for x in w[4:]]
            assert len(cs) == 15
            val = F0
            for e, c in enumerate(cs):
                if c != 0:
                    val = val + c * ZPOW[e]
            gm.setdefault(gi, mzero(3, 3))[i][j] = val % PHI
    gens = [gm[k] for k in sorted(gm)]
    out("  3-dim representation of 3.A6 over Q(zeta15): %d generators (GAP Dixon), closure computed in Python" % len(gens))

    # closure of Q
    I3 = mid(3)
    elts = [I3]
    keyix = {mkey(I3): 0}
    parent = [(-1, -1)]
    Rm = []
    i = 0
    while i < len(elts):
        row = []
        for gi, g in enumerate(gens):
            p = mmul(elts[i], g)
            k = mkey(p)
            if k not in keyix:
                keyix[k] = len(elts)
                elts.append(p)
                parent.append((i, gi))
            row.append(keyix[k])
        Rm.append(row)
        i += 1
    nQ = len(elts)
    out("  |Q| (closure of the matrices) = %d" % nQ)
    assert nQ == 1080
    tlog("Q closure")
    from array import array
    mult = []
    for a in range(nQ):
        row = array("H", [0] * nQ)
        row[0] = a
        for j in range(1, nQ):
            p, gi = parent[j]
            row[j] = Rm[row[p]][gi]
        mult.append(row)
    inv = [0] * nQ
    for a in range(nQ):
        for b in range(nQ):
            if mult[a][b] == 0:
                inv[a] = b
                break
    # spot check multiplication table against matrices
    rng = random.Random(15)
    for _ in range(200):
        a, b = rng.randrange(nQ), rng.randrange(nQ)
        assert mkey(mmul(elts[a], elts[b])) == mkey(elts[mult[a][b]])
    tlog("Q mult table")
    order = [0] * nQ
    for a in range(nQ):
        x, o = a, 1
        while x != 0:
            x = mult[x][a]
            o += 1
        order[a] = o
    # determinant 1 (Q in SL3) and -I not in Q
    negI = mscal(fmpq_poly([-1]), I3)
    assert mkey(negI) not in keyix
    # centre
    centre = [a for a in range(nQ) if all(mult[a][g] == mult[g][a] for g in range(nQ))]
    scal = all(all((not elts[a][i][j]) if i != j else elts[a][i][j] == elts[a][0][0] for i in range(3) for j in range(3)) for a in centre)
    out("  |Z(Q)| = %d, central elements are scalar matrices: %s, their (1,1) entries: %s"
        % (len(centre), scal, sorted(fstr(elts[a][0][0]) for a in centre)))
    assert len(centre) == 3 and scal
    # perfect: derived subgroup
    comms = set()
    for a in range(nQ):
        for b in range(a + 1, nQ):
            comms.add(mult[mult[a][b]][mult[inv[a]][inv[b]]])
    D = set([0])
    frontier = sorted(comms)
    gensD = sorted(comms)
    Dl = [0]
    j = 0
    while j < len(Dl):
        for g in gensD:
            y = mult[Dl[j]][g]
            if y not in D:
                D.add(y)
                Dl.append(y)
        j += 1
        if len(Dl) == nQ:
            break
    out("  |[Q,Q]| = %d  (Q perfect: %s)" % (len(D), len(D) == nQ))
    assert len(D) == nQ
    invols = [a for a in range(nQ) if order[a] == 2]
    out("  #involutions of Q = %d" % len(invols))
    assert len(invols) == 45
    iidx = {a: k for k, a in enumerate(invols)}
    # one class
    cls = set(mult[mult[g][invols[0]]][inv[g]] for g in range(nQ))
    out("  Q-class of an involution has size %d (all involutions: %s)" % (len(cls), cls == set(invols)))
    assert cls == set(invols)
    # inner automorphisms as permutations of involutions
    innp = set()
    for g in range(nQ):
        innp.add(tuple(iidx[mult[mult[g][s]][inv[g]]] for s in invols))
    innp = sorted(innp)
    out("  Inn(Q) acting on the 45 involutions: %d distinct permutations" % len(innp))
    assert len(innp) == 360

    # G27 = Q x <-I>
    def U27(q, eps):
        return elts[q] if eps == 1 else mscal(fmpq_poly([-1]), elts[q])
    refl = []
    for q in range(nQ):
        for eps in (1, -1):
            if (q, eps) == (0, 1):
                continue
            Mx = U27(q, eps)
            if rank(msub(Mx, I3)) == 1:
                refl.append((q, eps))
    out("  G27 := <Q, -I>, order %d; #reflections (rank(U(g)-1)=1) = %d" % (2 * nQ, len(refl)))
    assert len(refl) == 45
    assert sorted(refl) == sorted((q, -1) for q in invols)
    out("  reflections are exactly {(q, -I) : q involution of Q}: True")
    # generated by reflections
    S = set([(0, 1)])
    L = [(0, 1)]
    j = 0
    while j < len(L):
        for (q, e) in refl:
            y = (mult[L[j][0]][q], L[j][1] * e)
            if y not in S:
                S.add(y)
                L.append(y)
        j += 1
    out("  subgroup generated by the 45 reflections has order %d" % len(S))
    assert len(S) == 2160
    # irreducibility: sum |chi|^2 = |G|
    tot = F0
    for q in range(nQ):
        tr = (elts[q][0][0] + elts[q][1][1] + elts[q][2][2]) % PHI
        tot = tot + 2 * fmul(tr, fgal(tr, 14))
    tot = tot % PHI
    out("  sum_{g in G27} |tr U(g)|^2 = %s  (= |G27| => irreducible)" % fq(tot))
    assert fq(tot) == 2160
    # character field
    chars = {}
    for q in range(nQ):
        tr = (elts[q][0][0] + elts[q][1][1] + elts[q][2][2]) % PHI
        chars[fkey(tr)] = tr
    trl = [chars[kk] for kk in sorted(chars)]
    fixed = [k for k in UNITS15 if all(fgal(t, k) == t for t in trl)]
    out("  Galois elements kappa_k fixing all character values of U: k in %s  (subgroup {1,4} <-> Q(sqrt-3,sqrt5) when it is {1,4})" % fixed)
    assert fixed == [1, 4]
    imp = [(m, p) for m in range(2, 61) for p in range(1, m + 1) if m % p == 0 and 6 * m ** 3 == 2160 * p]
    out("  imprimitive G(m,p,3) of order 2160: %s (none) -> rank-3 irreducible reflection group of order 2160 is ST27 (table)" % imp)
    assert imp == []
    tlog("T3.1 done")

    class GQ:
        ident = 0

        @staticmethod
        def mul(a, b):
            return mult[a][b]

        @staticmethod
        def inv(a):
            return inv[a]

        _mc = {}

        @staticmethod
        def mat(a):
            # elements of tuples are the reflections (a, -I); a = involution index in Q
            m = GQ._mc.get(a)
            if m is None:
                m = mscal(fmpq_poly([-1]), elts[a])
                GQ._mc[a] = m
            return m

    # ---------------- T3.2 pair-free sets ----------------
    head("T3.2: pair-free sets for the 45 involutions of Q = 3.A6")
    n = 45
    cj = [[iidx[mult[mult[invols[a]][invols[b]]][invols[a]]] for b in range(n)] for a in range(n)]
    gensperm = [tuple(cj[a]) for a in range(n)]      # conjugation by involutions generates Inn(Q)
    pairs = [(a, b) for a in range(n) for b in range(n) if a != b]
    M, reps, orbsize = pair_normalizer(n, gensperm, pairs)
    stabs = {P: [g for g in innp if g[P[0]] == P[0] and g[P[1]] == P[1]] for P in reps}
    for P in reps:
        assert len(stabs[P]) * orbsize[P] == 360
    out("  Inn(Q)-orbits on ordered pairs of distinct involutions: %d, sizes %s" % (len(reps), sorted(orbsize[P] for P in reps)))

    def prod1(T):
        x = 0
        for t in T:
            x = mult[x][invols[t]]
        return x == 0
    resQ = pair_free(n, cj, M, reps, orbsize, stabs, 6, "Q", prodcheck=prod1)

    # ---------------- T3.4 generating 6-multisets ----------------
    head("T3.4: generating 6-multisets of involutions of Q")
    invset = set(invols)

    def closure(gl):
        Sx = {0}
        Lx = [0]
        jj = 0
        while jj < len(Lx):
            x = Lx[jj]
            for g in gl:
                y = mult[x][g]
                if y not in Sx:
                    Sx.add(y)
                    Lx.append(y)
            jj += 1
        return Sx
    # Method 1: family of all involution-generated subgroups, exact counting by recursion
    fam = {}          # bitmask -> (gens tuple, set)
    start = 1         # trivial group bitmask (element 0)
    fam[start] = ((), {0})
    work = [start]
    wi = 0
    while wi < len(work):
        hb = work[wi]
        wi += 1
        hg, hs = fam[hb]
        for s in invols:
            if s in hs:
                continue
            Ks = closure(list(hg) + [s])
            kb = 0
            for x in Ks:
                kb |= 1 << x
            if kb not in fam:
                fam[kb] = (tuple(hg) + (s,), Ks)
                work.append(kb)
    out("  Method 1: number of involution-generated subgroups of Q (incl. trivial) = %d" % len(fam))
    tlog("subgroup family")
    keys = sorted(fam, key=lambda b: (len(fam[b][1]), b))
    ninv = {b: len(fam[b][1] & invset) for b in keys}
    fullb = (1 << nQ) - 1
    assert fullb in fam
    # f_j(H) = C(n_H, j) - sum_{K < H} f_j(K)   (j-subsets of involutions generating exactly H)
    fsub = {}
    fms = {}
    for b in keys:
        fj = [comb(ninv[b], j) for j in range(7)]
        fm = comb(ninv[b] + 5, 6)
        for c in keys:
            if c == b:
                break
            if c & b == c and len(fam[c][1]) < len(fam[b][1]):
                for j in range(7):
                    fj[j] -= fsub[c][j]
                fm -= fms[c]
        fsub[b] = fj
        fms[b] = fm
    fQ = fsub[fullb]
    gen_ms_1a = sum(fQ[j] * comb(5, j - 1) for j in range(1, 7))
    gen_ms_1b = fms[fullb]
    out("  Method 1: generating j-subsets of involutions, j=1..6: %s" % fQ[1:])
    out("  Method 1a: generating 6-multisets = sum_j f_j * C(5,j-1) = %d" % gen_ms_1a)
    out("  Method 1b: generating 6-multisets by direct recursion on C(n_H+5,6) = %d" % gen_ms_1b)
    assert gen_ms_1a == gen_ms_1b
    tlog("method 1")
    # Method 2: direct enumeration of non-generating underlying sets inside maximal proper members
    proper = [b for b in keys if b != fullb]
    maxl = [b for b in proper if not any((b & c) == b and c != b for c in proper)]
    mtypes = {}
    for b in maxl:
        kk = (len(fam[b][1]), ninv[b])
        mtypes[kk] = mtypes.get(kk, 0) + 1
    out("  Method 2: maximal proper involution-generated subgroups: %d; (order, #involutions): count = %s"
        % (len(maxl), sorted(mtypes.items())))
    nongen = set()
    for b in maxl:
        il = sorted(iidx[x] for x in fam[b][1] & invset)
        for j in range(1, 7):
            for comb_ in __import__("itertools").combinations(il, j):
                m = 0
                for x in comb_:
                    m |= 1 << x
                nongen.add(m)
    ng_by = [0] * 7
    for m in nongen:
        ng_by[bin(m).count("1")] += 1
    gen_sets2 = [comb(45, j) - ng_by[j] for j in range(7)]
    gen_ms_2 = sum(gen_sets2[j] * comb(5, j - 1) for j in range(1, 7))
    out("  Method 2: non-generating j-subsets j=1..6: %s" % ng_by[1:])
    out("  Method 2: generating j-subsets j=1..6: %s" % gen_sets2[1:])
    out("  Method 2: generating 6-multisets = %d  (total 6-multisets C(50,6) = %d)" % (gen_ms_2, comb(50, 6)))
    assert gen_sets2[1:] == fQ[1:]
    assert gen_ms_2 == gen_ms_1a
    tlog("method 2")
    # Method 3: GAP table of marks + Moebius function (independent of the Python group)
    gcode = r'''
G := PerfectGroup(IsPermGroup, 1080, 1);
tom := TableOfMarks(G);
n := Length(OrdersTom(tom));
mu := [];
for i in [n, n-1 .. 1] do
  if i = n then mu[i] := 1; else
    s := 0;
    for k in [i+1 .. n] do s := s + ContainingTom(tom, i, k) * mu[k]; od;
    mu[i] := -s;
  fi;
od;
len := LengthsTom(tom);
ninv := List([1..n], i -> Number(RepresentativeTom(tom, i), x -> Order(x) = 2));
Print("TOM nclasses ", n, " ordertop ", OrdersTom(tom)[n], "\n");
Print("TOM multisets ", Sum([1..n], i -> mu[i]*len[i]*Binomial(ninv[i]+5, 6)), "\n");
Print("TOM subsets ", JoinStringsWithSeparator(List([1..6], j -> String(Sum([1..n], i -> mu[i]*len[i]*Binomial(ninv[i], j)))), " "), "\n");
'''
    tl = gap_lines(gcode, "TOM")
    for w in tl:
        out("  GAP TOM " + " ".join(w))
    gen_ms_3 = int([w for w in tl if w[0] == "multisets"][0][1])
    sub3 = [int(x) for x in [w for w in tl if w[0] == "subsets"][0][1:]]
    out("  Method 3 (GAP table of marks, Moebius inversion): generating 6-multisets = %d" % gen_ms_3)
    assert gen_ms_3 == gen_ms_1a and sub3 == fQ[1:]
    tlog("method 3")
    # connectivity under s_i -> s_j s_i s_j  (classes are unions of Inn-orbits; see note)
    toS0 = [[g for g in innp if g[m] == 0] for m in range(n)]

    def canon(ms):
        best = None
        cnt = 0
        for m in sorted(set(ms)):
            for g in toS0[m]:
                t = tuple(sorted([g[x] for x in ms]))
                if best is None or t < best:
                    best, cnt = t, 1
                elif t == best:
                    cnt += 1
        return best, cnt
    # start: first generating multiset found deterministically
    gens6 = None
    rng = random.Random(27)
    while gens6 is None:
        cand = tuple(sorted(rng.randrange(n) for _ in range(6)))
        if len(closure([invols[x] for x in cand])) == nQ:
            gens6 = cand
    c0, st0 = canon(gens6)
    vis = {c0: st0}
    q = [c0]
    qi = 0
    while qi < len(q):
        ms = q[qi]
        qi += 1
        dist = sorted(set(ms))
        for a in dist:
            lst = list(ms)
            lst.remove(a)
            for b in dist:
                if b == a:
                    continue
                y = cj[b][a]
                if y == a:
                    continue
                nm = tuple(sorted(lst + [y]))
                cn, st = canon(nm)
                if cn not in vis:
                    vis[cn] = st
                    q.append(cn)
    tot_reach = sum(360 // st for st in vis.values())
    out("  Connectivity: start multiset %s; Inn-orbits reached = %d; multisets reached = %d"
        % (gens6, len(vis), tot_reach))
    assert tot_reach == gen_ms_1a
    out("  => all %d generating 6-multisets lie in ONE class under s_i -> s_j s_i s_j" % tot_reach)
    tlog("connectivity")

    # ---------------- T3.6 (a) certificates ----------------
    head("T3.6(a): certificates on Ni(a) for G27 (12 reflections)")
    rng = random.Random(1512)
    gen6 = None
    while gen6 is None:
        c = rng.sample(range(n), 6)
        if len(closure([invols[x] for x in c])) == nQ:
            gen6 = c
    TA1 = tuple(invols[x] for x in gen6 for _ in range(2))
    TA2 = None
    while TA2 is None:
        c = [invols[rng.randrange(n)] for _ in range(11)]
        x = 0
        for t in c:
            x = mult[x][t]
        last = inv[x]
        if last in invset and len(closure(c)) == nQ:
            TA2 = tuple(c + [last])
    certs = []
    for name, T in (("a1", TA1), ("a2", TA2)):
        certs.append(certify(name, GQ, T, check_tuple_a(T, mult, invset, closure, nQ)))
    return {"pf": resQ, "ms": (gen_ms_1a, gen_ms_2, gen_ms_3, tot_reach, len(vis)), "certs": certs}


def check_tuple_a(T, mult, invset, closure, nQ):
    x = 0
    for t in T:
        x = mult[x][t]
    p1 = (x == 0)
    cls = all(t in invset for t in T) and len(T) == 12
    gen = len(closure(list(T))) == nQ
    # in G27: entries (t,-I); product sign (-1)^12 = +1; generation of G27 from Q x C2 argument + direct check
    S = {(0, 1)}
    L = [(0, 1)]
    j = 0
    while j < len(L):
        for t in T:
            y = (mult[L[j][0]][t], -L[j][1])
            if y not in S:
                S.add(y)
                L.append(y)
        j += 1
    return {"product1": p1, "classes": cls, "generates_Q": gen, "generates_G27(order)": len(S)}


# ---------------------------------------------------------------------------
# stabiliser search + certificate
# ---------------------------------------------------------------------------
def elt_order(G, a, ident):
    x, o = a, 1
    while x != ident:
        x = G.mul(x, a)
        o += 1
    return o


def block_twist(G, V, i, L, ident):
    g = ident
    for t in V[i:i + L]:
        g = G.mul(g, t)
    o = elt_order(G, g, ident)
    return o, [(k, 1) for k in range(i, i + L - 1)] * (L * o)


def stabiliser_candidates(G, T, ident, seed, maxblock=3, nwalk=400, maxpair=24, maxtw=8):
    N = len(T)
    cands = []
    for j in range(N - 1):
        if T[j] == T[j + 1]:
            cands.append(("sigma_%d (equal adjacent pair)" % (j + 1), [(j, 1)]))
    for L in range(2, maxblock + 1):
        for i in range(0, N - L + 1):
            o, word = block_twist(G, T, i, L, ident)
            cands.append(("(full twist on strands %d..%d)^%d" % (i + 1, i + L, o), word))
    # seeded random walks w; stabiliser elements w X w^-1 with X fixing V = w(T):
    # X = sigma_j for an equal adjacent pair of V (source (ii)), or X = (full twist of a 3-block of V)^o (source (i))
    rng = random.Random(seed)
    npair = ntw = 0
    for _ in range(nwalk):
        ell = rng.randint(15, 60)
        w = [(rng.randrange(N - 1), rng.choice((1, -1))) for _ in range(ell)]
        V = hurwitz(G, T, w)
        for j in range(N - 1):
            if V[j] == V[j + 1] and npair < maxpair:
                cands.append(("w sigma_%d w^-1 with w=%s" % (j + 1, wstr(w)), w + [(j, 1)] + inv_word(w)))
                npair += 1
        if ntw < maxtw:
            i = rng.randrange(N - 2)
            o, X = block_twist(G, V, i, 3, ident)
            cands.append(("w (full twist on strands %d..%d of w(T))^%d w^-1 with w=%s" % (i + 1, i + 3, o, wstr(w)),
                          w + X + inv_word(w)))
            ntw += 1
    return cands


def wstr(w):
    return "".join(("s%d" % (i + 1)) if e == 1 else ("S%d" % (i + 1)) for (i, e) in w)


def certify(name, G, T, basic):
    out("")
    out("  --- tuple %s ---" % name)
    out("  T = %s" % (list(T),))
    out("  checks: %s" % sorted(basic.items()))
    assert basic["product1"] and basic["classes"]
    H = H1Par(G, T)
    sr = sum(H.r)
    out("  sum rank(A_i - 1) = %d, u = %d, invariants dim = %d, dim Z1_par = %d, dim B1 = %d, dim H1_par = %d (formula %d)"
        % (sr, H.u, H.inv_dim, len(H.Z), H.dimB, H.dim, sr - 2 * H.u))
    assert H.inv_dim == 0 and H.dim == sr - 2 * H.u == 6
    hod = []
    for k in UNITS15:
        h10 = chevalley_weil(H.A, k)
        hod.append((k, int(h10), H.dim - int(h10)))
        assert h10 == 3
    out("  Chevalley-Weil (h10, h01) for kappa_k, k in %s: %s" % (UNITS15, [(a, b) for (_, a, b) in hod]))
    ident = G.ident
    cands = stabiliser_candidates(G, T, ident, seed=1000 + sum(ord(ch) for ch in name))
    out("  stabiliser candidates generated: %d" % len(cands))
    rhos = []
    seenr = set()
    cands = cands + [("(" + d + ")^-1", inv_word(w)) for (d, w) in cands]
    for desc, w in cands:
        assert hurwitz(G, T, w) == tuple(T)
        R_ = H.rho(w)
        kk = mkey(R_)
        if kk in seenr or kk == mkey(mid(H.dim)):
            continue
        seenr.add(kk)
        rhos.append((desc, w, R_))
    out("  distinct non-identity rho(candidates): %d" % len(rhos))
    tlog("%s: %d rho computed" % (name, len(rhos)))
    chosen = None
    nr_ = len(rhos)

    def trials():
        for i in range(nr_):
            yield (i,)
        for i in range(nr_):
            for j in range(i + 1, nr_):
                yield (i, j)
        for i in range(nr_):
            for j in range(i + 1, nr_):
                for k in range(j + 1, nr_):
                    yield (i, j, k)
                    yield (i, k, j)
        yield tuple(range(nr_))
    ntried = 0
    degstat = {}
    for tr in trials():
        ntried += 1
        Mx = rhos[tr[0]][2]
        for idx in tr[1:]:
            Mx = mmul(Mx, rhos[idx][2])
        cp = charpoly(Mx)
        ok, inf = test_B1(cp)
        degstat[inf["degP0"]] = degstat.get(inf["degP0"], 0) + 1
        if ok:
            chosen = (tr, "B1")
            break
        if 0 < inf["degP0"] <= 4:
            ok2, _ = test_B2(cp)
            if ok2:
                chosen = (tr, "B2")
                break
    out("  products tried: %d ; deg P0 statistics over tried products: %s" % (ntried, sorted(degstat.items())))
    assert chosen is not None, "no certificate found"
    tr, used = chosen
    # recompute rho directly on the concatenated word (rho is an anti-homomorphism for letter-by-letter pull-back)
    word = []
    for idx in reversed(tr):
        word += rhos[idx][1]
    Mdir = H.rho(word)
    Mprod = rhos[tr[0]][2]
    for idx in tr[1:]:
        Mprod = mmul(Mprod, rhos[idx][2])
    assert mkey(Mdir) == mkey(Mprod)
    assert hurwitz(G, T, word) == tuple(T)
    cp2 = charpoly(Mdir)
    ok1, inf1 = test_B1(cp2)
    gamma = " * ".join(rhos[idx][0] for idx in reversed(tr))
    out("  gamma (braid word applied to T left to right) = %s ; word length %d" % (gamma, len(word)))
    out("  gamma word = %s" % (wstr(word) if len(word) <= 400 else wstr(word[:400]) + "..."))
    out("  charpoly(rho(gamma)) = %s" % poly_str(cp2))
    out("  root-of-unity part: cyclotomic indices k with Phi_k | N(charpoly): %s" % p_nonroot_part(cp2)[1])
    out("  P0 = %s  (degree %d)" % (poly_str(inf1["P0"]), inf1["degP0"]))
    tau = inf1.get("tau")
    if tau is not None:
        out("  tau = %s ; |tau|>2: %s ; |sigma(tau)|>2: %s  => Test B1 %s"
            % (fmt_qs5(*tau), inf1["abs_tau_gt2"], inf1["abs_sigma_tau_gt2"], "PASSED" if ok1 else "FAILED"))
    else:
        out("  Test B1 not applicable (P0 not of the form x^2 - tau x + 1 with tau in Q(sqrt5)) => B1 FAILED")
    ok2, inf2 = test_B2(cp2)
    out("  Test B2 (n=15): deg P0=%d, deg R=%d, deg N=%d, irreducible factors of N (deg,mult)=%s, cyclotomic factors=%s => %s"
        % (inf2["degP0"], inf2["degR"], inf2["degN"], inf2["factor_degs"], inf2["cyclotomic_factors"],
           "PASSED" if ok2 else "FAILED"))
    assert (ok1 if used == "B1" else ok2)
    # dual matrix check (Lemma 6.3): (M^-1)^T
    Md = [list(r) for r in zip(*minv(Mdir))]
    cpd = charpoly(Md)
    okd = test_B1(cpd)[0] if used == "B1" else test_B2(cpd)[0]
    out("  Test %s on (M^-1)^T: %s" % (used, "PASSED" if okd else "FAILED"))
    assert okd
    return {"name": name, "T": T, "gamma": gamma, "len": len(word), "tau": tau, "B1": ok1, "B2": ok2,
            "used": used, "degP0": inf1["degP0"], "P0": poly_str(inf1["P0"]), "hodge": hod}


# ===========================================================================
# PART B : W(H4), W x mu3
# ===========================================================================
def zm(x, y):
    a, b = x
    c, d = y
    return (a * c + b * d, a * d + b * c + b * d)


def za(x, y):
    return (x[0] + y[0], x[1] + y[1])


def part_B():
    head("PART B: W(H4) and G'' = W x mu3 (T3.3, T3.5, T3.6(c))")
    # 2B_ij in Z[phi], phi = (1+sqrt5)/2 = 2cos(pi/5)
    m = [[1, 5, 2, 2], [5, 1, 3, 2], [2, 3, 1, 3], [2, 2, 3, 1]]
    twoB = [[None] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            twoB[i][j] = (2, 0) if i == j else {2: (0, 0), 3: (-1, 0), 5: (0, -1)}[m[i][j]]

    def sref(i, v):
        s = (0, 0)
        for j in range(4):
            s = za(s, zm(twoB[i][j], v[j]))
        w = list(v)
        w[i] = (v[i][0] - s[0], v[i][1] - s[1])
        return tuple(w)
    simple = [tuple((1, 0) if j == i else (0, 0) for j in range(4)) for i in range(4)]
    roots = list(simple)
    rix = {r: k for k, r in enumerate(roots)}
    k = 0
    while k < len(roots):
        for i in range(4):
            y = sref(i, roots[k])
            if y not in rix:
                rix[y] = len(roots)
                roots.append(y)
        k += 1
    nr = len(roots)
    out("  roots (orbit of simple roots, coordinates in Z[phi]): %d" % nr)
    assert nr == 120
    sgen = [tuple(rix[sref(i, r)] for r in roots) for i in range(4)]
    ident = tuple(range(nr))

    def pc(p, q):   # p o q
        return tuple([p[x] for x in q])
    Wl = [ident]
    Wix = {ident: 0}
    par = [(-1, -1)]
    k = 0
    while k < len(Wl):
        for i in range(4):
            y = pc(Wl[k], sgen[i])
            if y not in Wix:
                Wix[y] = len(Wl)
                Wl.append(y)
                par.append((k, i))
        k += 1
    nW = len(Wl)
    out("  |W| = %d" % nW)
    assert nW == 14400
    for i in range(4):
        for j in range(4):
            p = pc(sgen[i], sgen[j])
            x, o = p, 1
            while x != ident:
                x = pc(x, p)
                o += 1
            assert o == m[i][j], (i, j, o)
    out("  Coxeter relations (s_i s_j)^m_ij verified, m12=5, m23=m34=3, others 2")
    tlog("W closure")

    def wmat(p):
        cols = [roots[p[e]] for e in range(4)]      # simple roots have indices 0..3
        return [[cols[j][i] for j in range(4)] for i in range(4)]

    def wtrace(p):
        t = (0, 0)
        for e in range(4):
            t = za(t, roots[p[e]][e])
        return t

    def porder(p):
        seenx = [False] * nr
        L = 1
        for s in range(nr):
            if not seenx[s]:
                c = 0
                x = s
                while not seenx[x]:
                    seenx[x] = True
                    x = p[x]
                    c += 1
                L = L * c // gcd(L, c)
        return L
    orders = [porder(p) for p in Wl]
    trs = [wtrace(p) for p in Wl]
    refl = [k for k in range(nW) if orders[k] == 2 and trs[k] == (2, 0)]
    c40 = [k for k in range(nW) if orders[k] == 3 and trs[k] == (-2, 0)]
    out("  reflections (order 2, trace 2 <=> eigenvalues (1,1,1,-1)): %d" % len(refl))
    out("  C40 (order 3, trace -2 <=> no eigenvalue 1): %d" % len(c40))
    assert len(refl) == 60 and len(c40) == 40
    winv = [Wix[perm_inv(p)] for p in Wl]
    # universe: 0..59 reflections, 60..99 C40
    univ = refl + c40
    uix = {w: k for k, w in enumerate(univ)}
    # conj perms on universe for every element (BFS composition)
    sconj = []
    for i in range(4):
        si = Wix[sgen[i]]
        sconj.append(tuple(uix[Wix[pc(pc(sgen[i], Wl[w]), sgen[i])]] for w in univ))
    cperm = [None] * nW
    cperm[0] = tuple(range(100))
    for k in range(1, nW):
        p, i = par[k]
        cperm[k] = pc(cperm[p], sconj[i])
    # check a few against direct conjugation
    rng = random.Random(30)
    for _ in range(50):
        g = rng.randrange(nW)
        for w in (0, 17, 61, 99):
            assert cperm[g][w] == uix[Wix[pc(pc(Wl[g], Wl[univ[w]]), Wl[winv[g]])]]
    innR = sorted(set(tuple(cp[:60]) for cp in cperm))
    out("  Inn(W) acting on reflections: %d distinct permutations" % len(innR))
    assert len(innR) == 7200
    orbR = set(cperm[g][0] for g in range(nW))
    orbC = set(cperm[g][60] for g in range(nW))
    out("  reflections form one W-class: %s ; C40 forms one W-class: %s" % (len(orbR) == 60, len(orbC) == 40))
    assert len(orbR) == 60 and len(orbC) == 40

    # ---------------- T3.3 ----------------
    head("T3.3: pair-free sets for the 60 reflections of W(H4)")
    n = 60
    cj = [[cperm[refl[a]][b] for b in range(n)] for a in range(n)]
    for a in range(n):
        assert cj[a][a] == a
    pairs = [(a, b) for a in range(n) for b in range(n) if a != b]
    gensR = [tuple(sconj[i][:60]) for i in range(4)]
    M, reps, orbsize = pair_normalizer(n, gensR, pairs)
    stabs = {P: [g for g in innR if g[P[0]] == P[0] and g[P[1]] == P[1]] for P in reps}
    for P in reps:
        assert len(stabs[P]) * orbsize[P] == 7200
    out("  Inn(W)-orbits on ordered pairs of distinct reflections: %d, sizes %s" % (len(reps), sorted(orbsize[P] for P in reps)))

    def prod1W(T):
        x = ident
        for t in T:
            x = pc(x, Wl[refl[t]])
        return x == ident
    resW = pair_free(n, cj, M, reps, orbsize, stabs, 5, "W", prodcheck=prod1W)

    # ---------------- G'' = W x mu3 and L4 / L5 ----------------
    head("G'' = <W, omega I>: L4, L5")
    WF = {}

    def wmatF(k):
        mtx = WF.get(k)
        if mtx is None:
            mtx = [[(fmpq_poly([e[0]]) + e[1] * GOLD) % PHI for e in row] for row in wmat(Wl[k])]
            WF[k] = mtx
        return mtx
    I4 = mid(4)
    # sanity: the reflection representation matrices preserve nothing odd: tr computed via F equals trs
    def eigmult(A, lam):
        return 4 - rank(msub(A, mscal(lam, I4)))
    L4set, L5set = [], []
    for c in c40:
        for j in (1, 2):
            A = mscal(fz(5 * j), wmatF(c))
            e1, ew, ewb = eigmult(A, F1), eigmult(A, OMEGA), eigmult(A, fz(10))
            if (e1, ew, ewb) == (2, 2, 0):
                L4set.append((c, j))
            if (e1, ew, ewb) == (2, 0, 2):
                L5set.append((c, j))
    out("  among omega^j * C40 (j=1,2): L4-eigenvalue elements %d (all with j=%s), L5 %d (all with j=%s)"
        % (len(L4set), sorted(set(j for _, j in L4set)), len(L5set), sorted(set(j for _, j in L5set))))
    assert len(L4set) == 40 and len(L5set) == 40
    assert all(j == 2 for _, j in L4set) and all(j == 1 for _, j in L5set)
    out("  hence L4 = omega^{-1} C40 and L5 = omega C40 (the other omega^j w cannot have these eigenvalues: see note)")
    # G''-elements: ids 0..59 reflections (w,0); 60..99 L4 = (c40[k], 2); 100..139 L5 = (c40[k], 1)

    def wpart(x):
        if x < 60:
            return refl[x]
        if x < 100:
            return c40[x - 60]
        return c40[x - 100]

    def idmap(p, x):
        if x < 100:
            return p[x]
        return p[x - 40] + 40
    # conj table on ids
    cjid = [[idmap(cperm[wpart(a)], b) for b in range(140)] for a in range(140)]
    cjinvid = [[idmap(cperm[winv[wpart(a)]], b) for b in range(140)] for a in range(140)]

    # ---------------- T3.5 cores ----------------
    head("T3.5: cores (L4, L5, 4 reflections, product 1) and exchange")
    cpairs = [(a, b) for a in range(60, 100) for b in range(60, 100)]
    gensU = [sconj[i] for i in range(4)]
    Mc, repc, orbc = pair_normalizer(100, gensU, cpairs)
    out("  Inn(W)-orbits on pairs (C40 x C40): %d, sizes %s" % (len(repc), sorted(orbc[P] for P in repc)))

    def normc(T):
        i4 = i5 = None
        for k, x in enumerate(T):
            if 60 <= x < 100:
                i4 = x
            elif x >= 100:
                i5 = x - 40
        p = Mc[(i4, i5)]
        return tuple([(p[x] if x < 100 else p[x - 40] + 40) for x in T])
    # full canonical form under Inn(W): normalise the (L4, L5) pair, then minimise over Stab_Inn(pair)
    innU = sorted(set(cperm))
    assert len(innU) == 7200
    stabc = {}
    for P in repc:
        stabc[P] = [tuple(g) + tuple(g[k] + 40 for k in range(60, 100))
                    for g in innU if g[P[0]] == P[0] and g[P[1]] == P[1]]
        assert len(stabc[P]) * orbc[P] == 7200

    def canonc(T):
        U = normc(T)
        P = (next(x for x in U if 60 <= x < 100), next(x for x in U if x >= 100) - 40)
        best = None
        cnt = 0
        for g in stabc[P]:
            t = tuple([g[x] for x in U])
            if best is None or t < best:
                best, cnt = t, 1
            elif t == best:
                cnt += 1
        return best, cnt
    # seeds: pattern (L4, L5, r1, r2, r3, r4), W-product c4 c5 r1 r2 r3 r4 = 1  (omega parts: 2+1 = 0 mod 3)
    RP = [Wl[refl[r]] for r in range(60)]
    right = {}
    for r3 in range(60):
        for r4 in range(60):
            right.setdefault(pc(RP[r4], RP[r3]), []).append((r3, r4))   # (r3 r4)^{-1} = r4 r3
    seeds = []
    per_pattern = 0
    for P in repc:
        c4 = Wl[c40[P[0] - 60]]
        c5 = Wl[c40[P[1] - 60]]
        c45 = pc(c4, c5)
        cnt = 0
        for r1 in range(60):
            x1 = pc(c45, RP[r1])
            for r2 in range(60):
                x = pc(x1, RP[r2])
                for (r3, r4) in right.get(x, ()):
                    seeds.append((P[0], P[1] + 40, r1, r2, r3, r4))
                    cnt += 1
        per_pattern += orbc[P] * cnt
    seeds.sort()
    out("  product-one tuples with class pattern (L4, L5, r, r, r, r): %d" % per_pattern)
    tlog("core seeds %d" % len(seeds))
    cls = {}
    stabcnt = {}
    ncls = 0
    clsreps = []
    for s0 in seeds:
        assert normc(s0) == s0
        s, st = canonc(s0)
        if s in cls:
            continue
        cid = ncls
        ncls += 1
        clsreps.append(s)
        cls[s] = cid
        stabcnt[s] = st
        q = [s]
        qi = 0
        while qi < len(q):
            U = q[qi]
            qi += 1
            for j in range(5):
                a, b = U[j], U[j + 1]
                V, st = canonc(U[:j] + (cjid[a][b], a) + U[j + 2:])
                if V not in cls:
                    cls[V] = cid
                    stabcnt[V] = st
                    q.append(V)
    total_nodes = 0
    for V in cls:
        assert 7200 % stabcnt[V] == 0
        total_nodes += 7200 // stabcnt[V]
    out("  B6 x Inn(W) classes of cores: %d ; total product-one cores over all 30 patterns: %d (= 30 x %d: %s)"
        % (ncls, total_nodes, per_pattern, total_nodes == 30 * per_pattern))
    assert total_nodes == 30 * per_pattern
    tlog("core classes")

    def wclosure(ws):
        gens_ = [Wl[w] for w in ws]
        S = {ident}
        L = [ident]
        j = 0
        while j < len(L):
            for g in gens_:
                y = pc(L[j], g)
                if y not in S:
                    S.add(y)
                    L.append(y)
            j += 1
        return S
    members = [[] for _ in range(ncls)]
    for V in sorted(cls):
        members[cls[V]].append(V)
    clsinfo = []
    haspair = []
    for cid, K in enumerate(clsreps):
        S = wclosure(sorted(set(wpart(x) for x in K)))
        nref = sum(1 for r in range(60) if Wl[refl[r]] in S)
        clsinfo.append((cid, K, len(S), nref, S))
        hp = any(V[j] < 60 and V[j] == V[j + 1] for V in members[cid] for j in range(5))
        haspair.append(hp)
    # order is a class invariant (spot check: first 3 members per class)
    for cid in range(ncls):
        for V in members[cid][:3]:
            assert len(wclosure(sorted(set(wpart(x) for x in V)))) == clsinfo[cid][2]
    orders_ = sorted(ci[2] for ci in clsinfo)
    byord = {}
    for ci in clsinfo:
        byord[ci[2]] = byord.get(ci[2], 0) + 1
    out("  number of B6 x Inn(W) classes of cores = %d" % ncls)
    for (cid, K, osz, nref, S) in clsinfo:
        out("    class %d: canonical rep %s ; |<K>| = %d ; reflections in <K> = %d (outside: %d) ; canonical members = %d ; some member has an equal adjacent reflection pair: %s"
            % (cid, K, osz, nref, 60 - nref, len(members[cid]), haspair[cid]))
    out("  classes by generated order |<K>| (in W): %s" % sorted(byord.items()))
    out("  reflections inside <K> by order: %s" % sorted(set((ci[2], ci[3]) for ci in clsinfo)))
    # classes with no member having an equal adjacent pair of reflections ("pair-free cores")
    pfc = [ci for ci in clsinfo if not haspair[ci[0]]]
    out("  classes in which NO member has an equal adjacent pair of reflections: %d" % len(pfc))
    # conjugacy classes (under W) of the generated subgroups <K>; <K> is generated by its intersection with
    # R u C40, so <K>, <K'> are conjugate iff these 100-point subsets are in one Inn(W)-orbit
    subsets = {}
    for (cid, K, osz, nref, S) in clsinfo:
        sub = frozenset(k for k in range(100) if Wl[univ[k]] in S)
        subsets.setdefault((osz, len(sub)), set()).add(sub)
    nsubcl = 0
    subcl_orders = []
    for key in sorted(subsets):
        rest = set(subsets[key])
        while rest:
            first = min(rest, key=lambda s_: sorted(s_))
            orb = {first}
            ql = [first]
            for x in ql:
                for g in sconj:
                    y = frozenset(g[t] for t in x)
                    if y not in orb:
                        orb.add(y)
                        ql.append(y)
            rest -= orb
            nsubcl += 1
            subcl_orders.append(key[0])
    out("  W-conjugacy classes of generated subgroups <K> over all core classes: %d, orders %s"
        % (nsubcl, sorted(subcl_orders)))
    gencls = [ci for ci in clsinfo if ci[2] == 14400]
    out("  core classes generating W: %d" % len(gencls))
    # exchange
    exch = []
    exsum = {}
    for (cid, K, osz, nref, S) in clsinfo:
        if osz == 14400:
            continue
        outside = [r for r in range(60) if Wl[refl[r]] not in S]
        okc = 0
        maxd = 0
        targets = {}
        for s in outside:
            start = normc(K + (s, s))
            seen = {start: 0}
            q = [start]
            qi = 0
            hit = None
            while qi < len(q) and hit is None:
                U = q[qi]
                qi += 1
                d = seen[U]
                for j in range(7):
                    if U[j] < 60 and U[j] == U[j + 1]:
                        comp = U[:j] + U[j + 2:]
                        oc = clsinfo[cls[canonc(comp)[0]]][2]
                        if oc > osz:
                            hit = (d, oc)
                            break
                if hit is not None:
                    break
                for j in range(7):
                    a, b = U[j], U[j + 1]
                    for V in (U[:j] + (cjid[a][b], a) + U[j + 2:], U[:j] + (b, cjinvid[b][a]) + U[j + 2:]):
                        V = normc(V)
                        if V not in seen:
                            seen[V] = d + 1
                            q.append(V)
                if len(seen) > 2000000:
                    break
            if hit is not None:
                okc += 1
                maxd = max(maxd, hit[0])
                targets[hit[1]] = targets.get(hit[1], 0) + 1
        exch.append((osz, len(outside), okc, maxd, sorted(targets.items()), haspair[cid]))
        out("  exchange, class %d (|<K>|=%d): reflections s outside <K> = %d ; successes = %d ; max BFS depth = %d ; (larger order reached, #s) = %s"
            % (cid, osz, len(outside), okc, maxd, sorted(targets.items())))
        kk = (osz, haspair[cid])
        e = exsum.get(kk, [0, 0, 0, 0])
        exsum[kk] = [e[0] + 1, e[1] + len(outside), e[2] + okc, max(e[3], maxd)]
        assert okc == len(outside)
    for kk in sorted(exsum):
        e = exsum[kk]
        out("  exchange summary |<K>|=%d, class has equal-pair member=%s: classes=%d, cases (K,s)=%d, successes=%d, max depth=%d"
            % (kk[0], kk[1], e[0], e[1], e[2], e[3]))
    tlog("exchange")

    # ---------------- T3.6 (c) certificates ----------------
    head("T3.6(c): certificates on Ni(c) for W(H4) x mu3 (L4, L5, 10 reflections)")

    class GW:
        ident = (0, 0)

        @staticmethod
        def mul(a, b):
            return (Wix[pc(Wl[a[0]], Wl[b[0]])], (a[1] + b[1]) % 3)

        @staticmethod
        def inv(a):
            return (winv[a[0]], (-a[1]) % 3)

        _mc = {}

        @staticmethod
        def mat(a):
            mtx = GW._mc.get(a)
            if mtx is None:
                mtx = mscal(fz(5 * a[1]), wmatF(a[0]))
                GW._mc[a] = mtx
            return mtx

    def toG(x):
        if x < 60:
            return (refl[x], 0)
        if x < 100:
            return (c40[x - 60], 2)
        return (c40[x - 100], 1)
    Kgen = gencls[0][1]
    gseeds = [s for s in seeds if cls[canonc(s)[0]] == gencls[0][0]]
    K2 = gseeds[len(gseeds) // 2]
    TC1 = tuple(toG(x) for x in Kgen + (0, 0, 1, 1, 2, 2))
    rng = random.Random(4)
    base2 = tuple(toG(x) for x in K2 + (5, 5, 17, 17, 42, 42))
    scr = [(rng.randrange(11), rng.choice((1, -1))) for _ in range(40)]
    TC2 = hurwitz(GW, base2, scr)
    L4ids = set((c, 2) for c in c40)
    L5ids = set((c, 1) for c in c40)
    Rids = set((r, 0) for r in refl)

    def check_c(T):
        x = GW.ident
        for t in T:
            x = GW.mul(x, t)
        cl = (sum(1 for t in T if t in L4ids), sum(1 for t in T if t in L5ids), sum(1 for t in T if t in Rids))
        S = {GW.ident}
        L = [GW.ident]
        j = 0
        while j < len(L):
            for t in T:
                y = GW.mul(L[j], t)
                if y not in S:
                    S.add(y)
                    L.append(y)
            j += 1
        return {"product1": x == GW.ident, "classes": cl == (1, 1, 10), "class_counts(L4,L5,R)": cl,
                "generated_order": len(S)}
    certs = []
    for name, T in (("c1", TC1), ("c2", TC2)):
        b = check_c(T)
        assert b["generated_order"] == 43200
        certs.append(certify(name, GW, T, b))
    return {"pf": resW, "ncls": ncls, "orders": orders_, "exch": exch, "certs": certs,
            "per_pattern": per_pattern, "total_cores": total_nodes,
            "inout": sorted((ci[2], 60 - ci[3]) for ci in clsinfo if ci[2] != 14400)}


def main():
    out("AN3 independent reimplementation, K = Q(sqrt-15); packet p3-q15-targets.md")
    out("python-flint %s; exact arithmetic over Q(zeta15) and Z[phi]" % __import__("flint").__version__)
    A = part_A()
    B = part_B()
    head("SUMMARY (computed value vs packet target)")
    tgtQ = {2: (1980, 8), 3: (81180, 230), 4: (1909440, 5304), 5: (311040, 864), 6: (0, 0)}
    rows = []
    for k in range(2, 7):
        r = A["pf"][k]
        rows.append(("T3.2 |PF_%d| (Q)" % k, tgtQ[k][0], r[2]))
        rows.append(("T3.2 classes mod Inn, k=%d (Q)" % k, tgtQ[k][1], r[3]))
    rows.append(("T3.2 #PF_4 tuples with product 1 (Q)", 0, A["pf"][4][4]))
    tgtW = {2: (3540, 4), 3: (199800, 53), 4: (9563400, 1406), 5: (0, 0)}
    for k in range(2, 6):
        r = B["pf"][k]
        rows.append(("T3.3 |PF_%d| (W)" % k, tgtW[k][0], r[2]))
        rows.append(("T3.3 classes mod Inn, k=%d (W)" % k, tgtW[k][1], r[3]))
    ms = A["ms"]
    rows.append(("T3.4 generating 6-multisets (method 1)", 15330060, ms[0]))
    rows.append(("T3.4 generating 6-multisets (method 2)", 15330060, ms[1]))
    rows.append(("T3.4 generating 6-multisets (method 3, GAP tom)", 15330060, ms[2]))
    rows.append(("T3.4 multisets in one move-class", 15330060, ms[3]))
    rows.append(("T3.5 #core classes under B6 x Inn(W)", 5, B["ncls"]))
    rows.append(("T3.5 generated orders (one per class)", str(sorted([36, 14400, 576, 576, 18])), str(B["orders"])))
    rows.append(("T3.5 #classes generating W", 1, sum(1 for o in B["orders"] if o == 14400)))
    rows.append(("T3.5 (order, #refl outside <K>) per class", str(sorted([(36, 54), (576, 48), (576, 48), (18, 57)])), str(B["inout"])))
    rows.append(("T3.5 exchange succeeds for all (K,s)", "all", "%d/%d cases" % (sum(e[2] for e in B["exch"]), sum(e[1] for e in B["exch"]))))
    for c in A["certs"] + B["certs"]:
        rows.append(("T3.6 %s (test used: %s)" % (c["name"], c["used"]), "B1 or B2 passes", "B1 %s / B2 %s" % (c["B1"], c["B2"])))
    for (name, t, v) in rows:
        if t == "all":
            verdict = "VERIFIED" if all(e[1] == e[2] for e in B["exch"]) else "DISCREPANCY"
        elif t == "B1 or B2 passes":
            verdict = "VERIFIED" if "True" in v else "DISCREPANCY"
        else:
            verdict = "VERIFIED" if str(t) == str(v) else "DISCREPANCY"
        out("  %-48s target=%-28s computed=%-28s %s" % (name, t, v, verdict))
    out("")
    out("ALL ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
