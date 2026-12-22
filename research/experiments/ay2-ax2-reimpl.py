#!/usr/bin/env python3
"""AY-2 blind referee: independent reimplementation for the AX-2 note (packet 2).

Discriminants of hypothetical descended sources of types (d) G31.mu8, (e) W(E8).mu8, (f) M.mu4 over
K = Q(sqrt-2); F = Q(zeta8), F+ = Q(sqrt2).  Written from scratch from the packet only.
Exact arithmetic only (Python ints, fractions.Fraction, python-flint fmpz/fmpq, GAP integers).
Deterministic stdout; timings go to stderr.  Last stdout line: ALL ASSERTIONS PASSED.

Run from the repository root:
    python3 research/experiments/ay2-ax2-reimpl.py > research/experiments/ay2-ax2-reimpl.out
Requires python-flint 0.6.0 and GAP 4.14 at ~/opt/gap-4.14.0/gap (one GAP process at a time).
"""
import os
import sys
import time
import random
import re
import subprocess
from fractions import Fraction
from math import gcd

import flint

T0 = time.time()


def out(s=""):
    print(s, flush=True)


def log(s):
    sys.stderr.write("[%7.1fs] %s\n" % (time.time() - T0, s))
    sys.stderr.flush()


def section(s):
    out()
    out("== " + s)


# ---------------------------------------------------------------- arithmetic


class Z8:
    """Element (a0 + a1 z + a2 z^2 + a3 z^3)/d of F = Q(z), z = zeta_8, z^4 = -1."""
    __slots__ = ("a", "d")

    def __init__(self, a, d=1):
        if d < 0:
            a = tuple(-x for x in a)
            d = -d
        g = d
        for x in a:
            if x:
                g = gcd(g, x)
        if not any(a):
            a, d = (0, 0, 0, 0), 1
        elif g > 1:
            a = tuple(x // g for x in a)
            d //= g
        self.a = tuple(a)
        self.d = d

    @staticmethod
    def q(fr):
        fr = Fraction(fr)
        return Z8((fr.numerator, 0, 0, 0), fr.denominator)

    def __add__(s, o):
        if s.d == o.d:
            return Z8(tuple(x + y for x, y in zip(s.a, o.a)), s.d)
        return Z8(tuple(x * o.d + y * s.d for x, y in zip(s.a, o.a)), s.d * o.d)

    def __sub__(s, o):
        if s.d == o.d:
            return Z8(tuple(x - y for x, y in zip(s.a, o.a)), s.d)
        return Z8(tuple(x * o.d - y * s.d for x, y in zip(s.a, o.a)), s.d * o.d)

    def __neg__(s):
        return Z8(tuple(-x for x in s.a), s.d)

    def __mul__(s, o):
        a0, a1, a2, a3 = s.a
        b0, b1, b2, b3 = o.a
        r0 = a0 * b0 - (a1 * b3 + a2 * b2 + a3 * b1)
        r1 = a0 * b1 + a1 * b0 - (a2 * b3 + a3 * b2)
        r2 = a0 * b2 + a1 * b1 + a2 * b0 - a3 * b3
        r3 = a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0
        return Z8((r0, r1, r2, r3), s.d * o.d)

    def __eq__(s, o):
        return s.a == o.a and s.d == o.d

    def __hash__(s):
        return hash((s.a, s.d))

    def is_zero(s):
        return not any(s.a)

    def conj(s):  # complex conjugation z -> z^7 = -z^3
        a0, a1, a2, a3 = s.a
        return Z8((a0, -a3, -a2, -a1), s.d)

    def sig(s, k):  # Galois automorphism z -> z^k, k in {1,3,5,7}
        a0, a1, a2, a3 = s.a
        if k == 1:
            return s
        if k == 3:
            return Z8((a0, a3, -a2, a1), s.d)
        if k == 5:
            return Z8((a0, -a1, a2, -a3), s.d)
        if k == 7:
            return s.conj()
        raise ValueError

    def norm(s):  # N_{F/Q}
        p = s * s.sig(3) * s.sig(5) * s.sig(7)
        assert p.a[1:] == (0, 0, 0)
        return Fraction(p.a[0], p.d)

    def inv(s):
        t = s.sig(3) * s.sig(5) * s.sig(7)
        n = (s * t)
        assert n.a[1:] == (0, 0, 0) and n.a[0] != 0
        return Z8(tuple(x * n.d for x in t.a), t.d * n.a[0])

    def in_Fplus(s):
        a0, a1, a2, a3 = s.a
        return a2 == 0 and a3 == -a1

    def to_Fplus(s):  # returns (x, y) with s = x + y*sqrt2
        assert s.in_Fplus()
        return (Fraction(s.a[0], s.d), Fraction(s.a[1], s.d))

    def in_K(s):  # K = Q(sqrt-2), sqrt-2 = z + z^3
        a0, a1, a2, a3 = s.a
        return a2 == 0 and a3 == a1

    def in_Qi(s):
        return s.a[1] == 0 and s.a[3] == 0

    def is_rational(s):
        return s.a[1:] == (0, 0, 0)

    def rat(s):
        assert s.is_rational()
        return Fraction(s.a[0], s.d)

    def __repr__(s):
        names = ["", "z", "z^2", "z^3"]
        terms = []
        for x, nm in zip(s.a, names):
            if x:
                fr = Fraction(x, s.d)
                terms.append(("%s" % fr) + ("*" + nm if nm else ""))
        return "(" + (" + ".join(terms) if terms else "0") + ")"


ZERO = Z8((0, 0, 0, 0))
ONE = Z8((1, 0, 0, 0))
ZETA = Z8((0, 1, 0, 0))
I_ = Z8((0, 0, 1, 0))
SQ2 = Z8((0, 1, 0, -1))      # z - z^3
SQM2 = Z8((0, 1, 0, 1))      # z + z^3
HALF = Z8((1, 0, 0, 0), 2)


class FieldQ8:
    zero = ZERO
    one = ONE


def make_FF2(l):
    """Finite field F_{l^2} = F_l[t]/(t^2 - n0), n0 a nonresidue; conj = Frobenius."""
    n0 = next(n for n in range(2, l) if pow(n, (l - 1) // 2, l) == l - 1)

    class FF2:
        __slots__ = ("x", "y")
        p = l
        nr = n0

        def __init__(s, x, y=0):
            s.x = x % l
            s.y = y % l

        def __add__(s, o):
            return FF2(s.x + o.x, s.y + o.y)

        def __sub__(s, o):
            return FF2(s.x - o.x, s.y - o.y)

        def __neg__(s):
            return FF2(-s.x, -s.y)

        def __mul__(s, o):
            return FF2(s.x * o.x + n0 * s.y * o.y, s.x * o.y + s.y * o.x)

        def __eq__(s, o):
            return s.x == o.x and s.y == o.y

        def __hash__(s):
            return hash((s.x, s.y))

        def is_zero(s):
            return s.x == 0 and s.y == 0

        def conj(s):
            return FF2(s.x, -s.y)

        def inv(s):
            n = (s.x * s.x - n0 * s.y * s.y) % l
            assert n
            ni = pow(n, l - 2, l)
            return FF2(s.x * ni, -s.y * ni)

        def __pow__(s, e):
            r = FF2(1)
            b = s
            while e:
                if e & 1:
                    r = r * b
                b = b * b
                e >>= 1
            return r

    class Fld:
        zero = FF2(0)
        one = FF2(1)
    Fld.E = FF2
    return Fld


# ---------------------------------------------------------------- linear algebra
def mat_id(n, F):
    return [[F.one if i == j else F.zero for j in range(n)] for i in range(n)]


def mat_mul(A, B, F):
    n, m, p = len(A), len(B), len(B[0])
    Bt = list(zip(*B))
    out = []
    for i in range(n):
        Ai = A[i]
        row = []
        for j in range(p):
            s = F.zero
            for a, b in zip(Ai, Bt[j]):
                if not a.is_zero() and not b.is_zero():
                    s = s + a * b
            row.append(s)
        out.append(row)
    return out


def mat_vec(A, v, F):
    out = []
    for row in A:
        s = F.zero
        for a, b in zip(row, v):
            if not a.is_zero() and not b.is_zero():
                s = s + a * b
        out.append(s)
    return out


def mat_sub(A, B):
    return [[a - b for a, b in zip(r, s)] for r, s in zip(A, B)]


def mat_eq(A, B):
    return all(a == b for r, s in zip(A, B) for a, b in zip(r, s))


def conj_T(A):
    return [[A[j][i].conj() for j in range(len(A))] for i in range(len(A[0]))]


def rref(M, F):
    R = [list(r) for r in M]
    m = len(R)
    n = len(R[0]) if m else 0
    piv = []
    r = 0
    for c in range(n):
        p = None
        for i in range(r, m):
            if not R[i][c].is_zero():
                p = i
                break
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        iv = R[r][c].inv()
        R[r] = [x * iv for x in R[r]]
        for i in range(m):
            if i != r and not R[i][c].is_zero():
                f = R[i][c]
                R[i] = [x - f * y for x, y in zip(R[i], R[r])]
        piv.append(c)
        r += 1
        if r == m:
            break
    return R, piv


def rank(M, F):
    return len(rref(M, F)[1])


def nullspace(M, F):
    """Basis of {x : M x = 0} (column vectors), M given as list of rows."""
    n = len(M[0])
    R, piv = rref(M, F)
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = [F.zero] * n
        v[f] = F.one
        for i, p in enumerate(piv):
            v[p] = -R[i][f]
        basis.append(v)
    return basis


def solve(M, b, F):
    """Unique-or-some solution x of M x = b; asserts consistency."""
    m = len(M)
    n = len(M[0])
    aug = [list(M[i]) + [b[i]] for i in range(m)]
    R, piv = rref(aug, F)
    assert n not in piv, "inconsistent system"
    x = [F.zero] * n
    for i, p in enumerate(piv):
        x[p] = R[i][n]
    return x


def det(M, F):
    A = [list(r) for r in M]
    n = len(A)
    d = F.one
    for c in range(n):
        p = None
        for i in range(c, n):
            if not A[i][c].is_zero():
                p = i
                break
        if p is None:
            return F.zero
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = -d
        d = d * A[c][c]
        iv = A[c][c].inv()
        for i in range(c + 1, n):
            if not A[i][c].is_zero():
                f = A[i][c] * iv
                A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    return d


# ---------------------------------------------------------------- parabolic cohomology and cup form
def h1par(gs, H0, F, check=True, allow_inv=False):
    """Genus-0 cocycle model.  gs = (g_1..g_N), g_1...g_N = 1, H0-unitary.
    A cocycle c on <gamma_1..gamma_N | prod = 1> (c(ab) = c(a) + a c(b)) is
    parabolic iff c(gamma_i) = (1 - g_i) v_i.  Returns dict with basis data
    and the Gram matrix of the cup form
        S(c, c') = sum_i [ H0(v_i, c'_i) + H0(c(Q_i), Q_i c'_i) ],
    Q_i = g_1...g_{i-1}, c(Q_i) = sum_{l<i} Q_l c_l, H0(x, y) = y^* H0 x,
    derived from the Alexander-Whitney cup product on a fan triangulation of
    the 2-cell of S^2 minus N discs (see review, section 4)."""
    u = len(H0)
    N = len(gs)
    Id = mat_id(u, F)
    A = [mat_sub(Id, g) for g in gs]
    J = []
    for Ai in A:
        J.append(rref(Ai, F)[1])
    # column pivots of rref(A_i) index independent columns of A_i
    Q = [Id]
    for g in gs[:-1]:
        Q.append(mat_mul(Q[-1], g, F))
    prod = mat_mul(Q[-1], gs[-1], F)
    assert mat_eq(prod, Id), "product not one"
    cols = [(i, j) for i in range(N) for j in J[i]]
    R = len(cols)
    QA = [mat_mul(Q[i], A[i], F) for i in range(N)]
    Phi = [[QA[i][r][j] for (i, j) in cols] for r in range(u)]
    Zb = nullspace(Phi, F)
    # coboundaries of e_k
    Bb = []
    for k in range(u):
        t = []
        for i in range(N):
            Msub = [[A[i][r][j] for j in J[i]] for r in range(u)]
            rhs = [A[i][r][k] for r in range(u)]
            t.extend(solve(Msub, rhs, F))
        Bb.append(t)
    # split off a complement of coboundaries inside cocycles
    rkB = rank(Bb, F)
    if not allow_inv:
        assert rkB == u, "beta not injective (invariants)"
    cur = []
    rk = 0
    for b in Bb:
        if rank(cur + [b], F) > rk:
            cur.append(list(b))
            rk += 1
    assert rk == rkB
    basis = []
    for z in Zb:
        trial = cur + [z]
        if rank(trial, F) > rk:
            cur = trial
            rk += 1
            basis.append(z)
    dimZ = len(Zb)
    h = len(basis)
    assert rk == dimZ

    def unpack(t):
        v = []
        pos = 0
        for i in range(N):
            vi = [F.zero] * u
            for j in J[i]:
                vi[j] = t[pos]
                pos += 1
            v.append(vi)
        return v

    H0g = [[x for x in row] for row in H0]

    def hform(x, y):  # y^* H0 x
        Hx = mat_vec(H0g, x, F)
        s = F.zero
        for a, b in zip(Hx, y):
            if not a.is_zero() and not b.is_zero():
                s = s + b.conj() * a
        return s

    def cvals(v):
        return [mat_vec(A[i], v[i], F) for i in range(N)]

    def S(v, w):
        c = cvals(v)
        cw = cvals(w)
        tot = F.zero
        cQ = [F.zero] * u
        for i in range(N):
            tot = tot + hform(v[i], cw[i]) + hform(cQ, mat_vec(Q[i], cw[i], F))
            qc = mat_vec(Q[i], c[i], F)
            cQ = [x + y for x, y in zip(cQ, qc)]
        return tot

    Vb = [unpack(t) for t in basis]
    G = [[S(a, b) for b in Vb] for a in Vb]
    res = dict(h=h, G=G, Vb=Vb, S=S, A=A, Q=Q, J=J, dimZ=dimZ, R=R, unpack=unpack,
               Bv=[unpack(t) for t in Bb], Zv=[unpack(t) for t in Zb], cvals=cvals)
    if check:
        # skew-Hermitian
        for a in range(h):
            for b in range(h):
                assert G[a][b] == -(G[b][a].conj()), "not skew-Hermitian"
        # vanishing on coboundaries (both slots), against all cocycles
        for bv in res["Bv"]:
            for zv in res["Zv"]:
                assert S(bv, zv).is_zero() and S(zv, bv).is_zero(), "S not zero on coboundaries"
        # independence of the preimages v_i: shift v_i by ker(1-g_i)
        for i in range(N):
            ker = nullspace(A[i], F)
            if not ker:
                continue
            w = ker[0]
            for a in range(h):
                v2 = [list(x) for x in Vb[a]]
                v2[i] = [x + y for x, y in zip(v2[i], w)]
                for b in range(h):
                    assert S(v2, Vb[b]) == G[a][b], "S depends on preimage"
    return res


def herm_diag(Hm, F):
    """Congruence-diagonalise a Hermitian matrix over a field with conjugation;
    returns the diagonal entries (fixed by conj)."""
    A = [list(r) for r in Hm]
    n = len(A)
    diag = []
    while n:
        k = next((i for i in range(n) if not A[i][i].is_zero()), None)
        if k is None:
            pair = next(((i, j) for i in range(n) for j in range(n) if not A[i][j].is_zero()), None)
            if pair is None:
                diag.extend([F.zero] * n)
                break
            i, j = pair
            done = False
            for t in TRIALS(F):
                # new basis vector e_i + t e_j: congruence A -> P A P^*
                P = mat_id(n, F)
                P[i][j] = t
                B = mat_mul(mat_mul(P, A, F), conj_T(P), F)
                if not B[i][i].is_zero():
                    A = B
                    done = True
                    break
            assert done
            k = i
        # move k to 0
        A[0], A[k] = A[k], A[0]
        for r in A:
            r[0], r[k] = r[k], r[0]
        d0 = A[0][0]
        iv = d0.inv()
        diag.append(d0)
        # eliminate: row_i -= A[i][0]/d0 row_0, col similarly
        newA = []
        for i in range(1, n):
            f = A[i][0] * iv
            newA.append([A[i][j] - f * A[0][j] for j in range(1, n)])
        A = newA
        n -= 1
    return diag


def TRIALS(F):
    if F is FieldQ8:
        return [ONE, I_, ZETA, ONE + ONE]
    E = F.E
    return [F.one, E(0, 1), E(1, 1), E(2, 1)]


def sign_fplus(x, y, place):
    """sign of x + y*sqrt2 at real place 1 (sqrt2>0) or 2 (sqrt2<0); x, y Fractions."""
    if place == 2:
        y = -y
    if x == 0 and y == 0:
        return 0
    if x >= 0 and y >= 0:
        return 1
    if x <= 0 and y <= 0:
        return -1
    # opposite signs: compare x^2 with 2 y^2
    if x > 0:
        return 1 if x * x > 2 * y * y else -1
    return 1 if 2 * y * y > x * x else -1


def signature_F(Hm):
    """Signatures of a Hermitian matrix over F=Q(zeta8) at the two real places of F+."""
    d = herm_diag(Hm, FieldQ8)
    out = []
    for place in (1, 2):
        p = q = z = 0
        for e in d:
            x, y = e.to_Fplus()
            s = sign_fplus(x, y, place)
            if s > 0:
                p += 1
            elif s < 0:
                q += 1
            else:
                z += 1
        out.append((p, q, z))
    return out

# ---------------------------------------------------------------- groups

GAP = os.path.expanduser("~/opt/gap-4.14.0/gap")


def vkey(v):
    return tuple((x.a, x.d) for x in v)


def mkey(M):
    return tuple(vkey(r) for r in M)


def zpow(k):
    r = ONE
    for _ in range(k % 8):
        r = r * ZETA
    return r


def scal(c, M):
    return [[c * x for x in r] for r in M]


def reflection(a):
    """unitary reflection 1 - 2 a a^*/(a^* a) on F^u (standard Hermitian form)."""
    n = len(a)
    aa = ZERO
    for x in a:
        aa = aa + x * x.conj()
    f = (ONE + ONE) * aa.inv()
    return [[(ONE if i == j else ZERO) - f * a[i] * a[j].conj() for j in range(n)] for i in range(n)]


def g31_lines():
    L = []
    for j in range(4):
        L.append([ONE if k == j else ZERO for k in range(4)])
    for j in range(4):
        for l in range(j + 1, 4):
            for k in range(4):
                v = [ZERO] * 4
                v[j] = ONE
                v[l] = zpow(2 * k)
                L.append(v)
    for a in range(4):
        for b in range(4):
            for c in range(4):
                if (a + b + c) % 2 == 0:
                    L.append([ONE, zpow(2 * a), zpow(2 * b), zpow(2 * c)])
    return L


def f4_data():
    e = lambda j: [ONE if k == j else ZERO for k in range(4)]
    def comb(cs):
        return [Z8.q(c) for c in cs]
    roots = [comb([0, 1, -1, 0]), comb([0, 0, 1, -1]), comb([0, 0, 0, 1]),
             comb([Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 2), Fraction(-1, 2)])]
    W = [reflection(a) for a in roots]
    h = [[1, 1, 0, 0], [1, -1, 0, 0], [0, 0, 1, 1], [0, 0, 1, -1]]
    isq2 = SQ2 * HALF          # 1/sqrt2
    tau = [[Z8.q(x) * isq2 for x in r] for r in h]
    return W, tau


def orbit_points(gens, starts):
    pts = []
    idx = {}
    for s in starts:
        k = vkey(s)
        if k not in idx:
            idx[k] = len(pts)
            pts.append(s)
    i = 0
    while i < len(pts):
        v = pts[i]
        for g in gens:
            w = mat_vec(g, v, FieldQ8)
            k = vkey(w)
            if k not in idx:
                idx[k] = len(pts)
                pts.append(w)
        i += 1
    return pts, idx


def perm_of(M, pts, idx):
    return [idx[vkey(mat_vec(M, v, FieldQ8))] + 1 for v in pts]


def mat_from_images(imgs, pts):
    """columns = point vectors of the images of the basis points"""
    cols = [pts[i - 1] for i in imgs]
    n = len(cols)
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def gap_run(code, tag):
    t0 = time.time()
    code = "Reset(GlobalMersenneTwister, 20261222);; Reset(GlobalRandomSource, 20261222);;\n" + code
    r = subprocess.run([GAP, "-q", "-b", "-o", "8g"], input=code + "\nQUIT;\n",
                       capture_output=True, text=True, timeout=1500)
    log("GAP %s: %.1fs" % (tag, time.time() - t0))
    assert r.returncode == 0, r.stderr[-2000:]
    return r.stdout


def gp(perm):
    return "PermList([" + ",".join(map(str, perm)) + "])"


# ---- E8 (Bourbaki labels: 1-3-4-5-6-7-8, 2-4), root coordinates, form C
E8_EDGES = [(1, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (2, 4)]


def e8_cartan():
    C = [[2 if i == j else 0 for j in range(8)] for i in range(8)]
    for a, b in E8_EDGES:
        C[a - 1][b - 1] = C[b - 1][a - 1] = -1
    return C


CART = e8_cartan()


def imat_mul(A, B):
    n = len(A)
    Bt = list(zip(*B))
    return [[sum(a * b for a, b in zip(A[i], Bt[j])) for j in range(n)] for i in range(n)]


def imat_vec(A, v):
    return tuple(sum(a * b for a, b in zip(r, v)) for r in A)


def e8_simple_refl(i):
    # s_i(x) = x - (alpha_i, x) alpha_i, (alpha_i, x) = (C x)_i
    M = [[1 if r == c else 0 for c in range(8)] for r in range(8)]
    for c in range(8):
        M[i][c] -= CART[i][c]
    return M


def e8_roots():
    S = [e8_simple_refl(i) for i in range(8)]
    pts = [tuple(1 if k == j else 0 for k in range(8)) for j in range(8)]
    idx = {p: n for n, p in enumerate(pts)}
    i = 0
    while i < len(pts):
        for s in S:
            w = imat_vec(s, pts[i])
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
        i += 1
    return S, pts, idx


def e8_refl(alpha):
    # s_a(x) = x - (a, x) a with (a, a) = 2
    Ca = [sum(CART[r][c] * alpha[c] for c in range(8)) for r in range(8)]   # (a, e_c) = (C a)_c
    return [[(1 if r == c else 0) - alpha[r] * Ca[c] for c in range(8)] for r in range(8)]


def ineg(M):
    return [[-x for x in r] for r in M]


IID8 = [[1 if r == c else 0 for c in range(8)] for r in range(8)]


class EW:
    """element zeta^s * w of W(E8).mu_n, n = 8 (mod=4) or n = 4 (mod=2): s in [0, mod)"""
    __slots__ = ("s", "w", "mod")

    def __init__(self, s, w, mod):
        if s >= mod:
            s -= mod
            w = ineg(w)
        self.s, self.w, self.mod = s, w, mod

    def __mul__(a, b):
        return EW(a.s + b.s, imat_mul(a.w, b.w), a.mod)

    def inv(a):
        # w orthogonal for C: w^{-1} = C^{-1} w^T C ; compute via integer inverse by powers
        wi = iinv(a.w)
        s = (-a.s) % (2 * a.mod)
        if s >= a.mod:
            return EW(s - a.mod, ineg(wi), a.mod)
        return EW(s, wi, a.mod)

    def key(a):
        return (a.s, tuple(map(tuple, a.w)))

    def is_one(a):
        return a.s == 0 and a.w == IID8

    def zmat(a):
        # as matrix over Q(zeta8): zeta8^(s * 8/(2 mod))
        c = zpow(a.s * (8 // (2 * a.mod)))
        return [[c * Z8.q(x) for x in r] for r in a.w]


def iinv(w):
    M = flint.fmpz_mat(w)
    Mi = M.inv()
    out = [[int(Mi[r, c]) for c in range(8)] for r in range(8)]
    assert imat_mul(out, w) == IID8
    return out


def ew_perm(x, pts, idx):
    m = x.mod
    out = []
    for (k, a) in pts:
        k2 = k + x.s
        b = imat_vec(x.w, a)
        if k2 >= m:
            k2 -= m
            b = tuple(-y for y in b)
        out.append(idx[(k2, b)] + 1)
    return out


def w_perm(w, roots, ridx):
    return [ridx[imat_vec(w, a)] + 1 for a in roots]


# ---- spectra
CYC = {}


def cyclo(n):
    if n not in CYC:
        CYC[n] = flint.fmpz_poly.cyclotomic(n)
    return CYC[n]


def spectrum_int(w):
    """eigenvalue exponents (Fractions in [0,1)) of an integer matrix of finite order."""
    p = flint.fmpz_mat(w).charpoly()
    out = []
    n = 1
    while p.degree() > 0:
        assert n <= 60
        c = cyclo(n)
        while True:
            q, r = divmod(p, c)
            if r != 0:
                break
            p = q
            out.extend(Fraction(j, n) for j in range(n) if gcd(j, n) == 1)
        n += 1
    return sorted(out)


def shift_spec(sp, a):
    return sorted((x + a) - int(x + a) for x in sp)


def mat_order(M, F=FieldQ8, cap=400):
    n = len(M)
    Id = mat_id(n, F)
    P = M
    k = 1
    while not mat_eq(P, Id):
        P = mat_mul(P, M, F)
        k += 1
        assert k <= cap
    return k


def spectrum_z8(M):
    """eigenvalue exponents of a finite-order matrix over Q(zeta8), embedding zeta8 -> e^{2 pi i/8},
    by the trace formula mult(j/m) = (1/m) sum_k tr(M^k) zeta_m^{-jk} evaluated in Q(zeta_L)."""
    m = mat_order(M)
    L = m * 8 // gcd(m, 8)
    n = len(M)
    trs = []
    P = mat_id(n, FieldQ8)
    for k in range(m):
        t = ZERO
        for i in range(n):
            t = t + P[i][i]
        trs.append(t)
        P = mat_mul(P, M, FieldQ8)
    phi = flint.fmpq_poly(list(cyclo(L).coeffs()))
    out = []
    for j in range(m):
        c = [Fraction(0)] * L
        for k in range(m):
            t = trs[k]
            for e in range(4):
                if t.a[e]:
                    ex = (e * (L // 8) - j * k * (L // m)) % L
                    c[ex] += Fraction(t.a[e], t.d)
        den = 1
        for x in c:
            den = den * x.denominator // gcd(den, x.denominator)
        poly = flint.fmpq_poly([int(x * den) for x in c], den)
        r = poly % phi
        assert r.degree() <= 0
        val = Fraction(int(r.numer()[0]) if r.degree() == 0 else 0, int(r.denom()))
        mult = val / m
        assert mult.denominator == 1 and mult >= 0
        out.extend([Fraction(j, m)] * int(mult))
    assert len(out) == n
    return sorted(out), m


def spec_str(sp):
    """compact spectrum string: exponents with multiplicities"""
    parts = []
    i = 0
    while i < len(sp):
        j = i
        while j < len(sp) and sp[j] == sp[i]:
            j += 1
        s = str(sp[i])
        if j - i > 1:
            s += "_%d" % (j - i)
        parts.append(s)
        i = j
    return "(" + ",".join(parts) + ")"


def rk1(sp):
    return sum(1 for x in sp if x != 0)

# ---------------------------------------------------------------- number theory: Q, F+ = Q(sqrt2), F/F+
def vp(n, p):
    n = abs(n)
    assert n != 0
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def is_prime(n):
    if n < 2:
        return False
    k = 2
    while k * k <= n:
        if n % k == 0:
            return False
        k += 1
    return True


def prime_factors(n):
    n = abs(n)
    out = []
    k = 2
    while k * k <= n:
        if n % k == 0:
            out.append(k)
            while n % k == 0:
                n //= k
        k += 1
    if n > 1:
        out.append(n)
    return out


def legendre(a, p):
    a %= p
    assert a
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def hilbert_Q(a, b, p):
    """Hilbert symbol (a, b)_p over Q_p (p = 0 means the real place), a, b nonzero rationals.
    Formulas: Serre, A Course in Arithmetic, Ch. III, Thm. 1."""
    a = Fraction(a)
    b = Fraction(b)
    a = a.numerator * a.denominator
    b = b.numerator * b.denominator
    if p == 0:
        return -1 if (a < 0 and b < 0) else 1
    al, be = vp(a, p), vp(b, p)
    u, v = a // p ** al, b // p ** be
    if p != 2:
        e = (al * be * ((p - 1) // 2)) % 2
        s = (-1) ** e
        if be % 2:
            s *= legendre(u, p)
        if al % 2:
            s *= legendre(v, p)
        return s
    eps = lambda x: ((x - 1) // 2) % 2
    om = lambda x: ((x * x - 1) // 8) % 2
    e = (eps(u) * eps(v) + al * om(v) + be * om(u)) % 2
    return (-1) ** e


def sqrt2_mod(p, K=1):
    """square root r of 2 mod p^K with r mod p the smaller root (p = +-1 mod 8)."""
    r = next(x for x in range(1, p) if (x * x - 2) % p == 0)
    m = p
    for _ in range(K - 1):
        m2 = m * p
        # Hensel: r <- r - (r^2-2)/(2r)
        r = (r - (r * r - 2) * pow(2 * r, -1, m2)) % m2
        m = m2
    return r


class FP:
    """element of F+ = Q(sqrt2): x + y sqrt2 (Fractions)."""
    __slots__ = ("x", "y")

    def __init__(s, x, y=0):
        s.x, s.y = Fraction(x), Fraction(y)

    def __mul__(s, o):
        return FP(s.x * o.x + 2 * s.y * o.y, s.x * o.y + s.y * o.x)

    def __eq__(s, o):
        return s.x == o.x and s.y == o.y

    def norm(s):
        return s.x * s.x - 2 * s.y * s.y

    def inv(s):
        n = s.norm()
        return FP(s.x / n, -s.y / n)

    def sig(s):
        return FP(s.x, -s.y)

    def __pow__(s, e):
        if e < 0:
            return s.inv() ** (-e)
        r = FP(1)
        for _ in range(e):
            r = r * s
        return r

    def __repr__(s):
        if s.y == 0:
            return str(s.x)
        if s.x == 0:
            return "%s*sqrt2" % s.y
        return "%s%s%s*sqrt2" % (s.x, "+" if s.y > 0 else "-", abs(s.y))

    def parts(s):
        """(A, B, D) integers with s = (A + B sqrt2)/D, gcd = 1, D > 0"""
        D = s.x.denominator * s.y.denominator // gcd(s.x.denominator, s.y.denominator)
        A, B = int(s.x * D), int(s.y * D)
        g = gcd(gcd(abs(A), abs(B)), D)
        return A // g, B // g, D // g


EPS = FP(1, 1)
SQ2P = FP(0, 1)
_GEN = {}


def split_gen(p, r):
    """canonical totally positive generator a + b sqrt2 (a minimal) of the prime (p, sqrt2 - r)."""
    if (p, r) not in _GEN:
        a = 1
        found = None
        while found is None:
            for b in range(-a, a + 1):
                if a * a - 2 * b * b == p and (a + b * r) % p == 0:
                    found = FP(a, b)
                    break
            a += 1
        _GEN[(p, r)] = found
    return _GEN[(p, r)]


def fplus_places(xs):
    """places of F+ relevant for the elements xs (all places where some x is not a unit, plus inf, (sqrt2))."""
    ps = set()
    for x in xs:
        A, B, D = x.parts()
        n = A * A - 2 * B * B
        for q in prime_factors(n) + prime_factors(D):
            if q != 2:
                ps.add(q)
    pl = [("inf", 1), ("inf", 2), ("dy",)]
    for q in sorted(ps):
        if q % 8 in (3, 5):
            pl.append(("in", q))
        else:
            r = sqrt2_mod(q)
            pl.append(("sp", q, r))
            pl.append(("sp", q, q - r))
    return pl


def val_fplus(x, place):
    A, B, D = x.parts()
    if place[0] == "in":
        q = place[1]
        va = vp(A, q) if A else 10 ** 9
        vb = vp(B, q) if B else 10 ** 9
        return min(va, vb) - vp(D, q)
    if place[0] == "sp":
        q, r0 = place[1], place[2]
        n = A * A - 2 * B * B
        K = vp(n, q) + 2
        r = sqrt2_mod(q, K)
        if r % q != r0:
            r = (-r) % q ** K
        assert r % q == r0
        t = (A + B * r) % q ** K
        assert t != 0
        return vp(t, q) - vp(D, q)
    if place[0] == "dy":
        va = 2 * vp(A, 2) if A else 10 ** 9
        vb = 2 * vp(B, 2) + 1 if B else 10 ** 9
        return min(va, vb) - 2 * vp(D, 2)
    raise ValueError


def symbol_FFplus(x, place):
    """norm-residue symbol of F = F+(i) over F+ at a place: (x, -1)_v."""
    if place[0] == "inf":
        return sign_fplus(x.x, x.y, place[1])
    if place[0] == "dy":
        # (x, -1)_{F+_v} = (N x, -1)_{Q_2}  (norm compatibility, -1 in Q_2)
        return hilbert_Q(x.norm(), -1, 2)
    v = val_fplus(x, place)
    q = place[1]
    Nq = q * q if place[0] == "in" else q
    return (-1) ** ((v * ((Nq - 1) // 2)) % 2)


def sigma_place(pl):
    if pl[0] == "inf":
        return ("inf", 3 - pl[1])
    if pl[0] == "sp":
        return ("sp", pl[1], pl[1] - pl[2])
    return pl


def symbols(x, places=None):
    if places is None:
        places = fplus_places([x])
    sy = [(pl, symbol_FFplus(x, pl)) for pl in places]
    prod = 1
    for _, s in sy:
        prod *= s
    assert prod == 1, "product formula fails"
    # odd places: also check the valuation-based symbol equals the norm-compatibility value
    for pl, s in sy:
        if pl[0] in ("in", "sp"):
            q = pl[1]
            if pl[0] == "in":
                assert s == hilbert_Q(x.norm(), -1, q) == 1
    return sy


def pl_str(pl):
    if pl[0] == "inf":
        return "iota%d" % pl[1]
    if pl[0] == "dy":
        return "(sqrt2)"
    if pl[0] == "in":
        return "(%d)" % pl[1]
    return "p%d[sqrt2=%d]" % (pl[1], pl[2])


def factor_fplus(x):
    """x = sign * eps^k * (sqrt2)^e * prod pi^n, pi = inert p or canonical split generator."""
    pl = fplus_places([x])
    fac = []
    rest = x
    for p in pl[3:]:
        v = val_fplus(x, p)
        if v == 0:
            continue
        if p[0] == "in":
            pi = FP(p[1])
            nm = "(%d)" % p[1]
        else:
            pi = split_gen(p[1], p[2])
            nm = "(%s)" % pi
        fac.append((nm, v))
        rest = rest * (pi ** (-v))
    e = val_fplus(x, ("dy",))
    if e:
        fac.insert(0, ("(sqrt2)", e))
        rest = rest * (SQ2P ** (-e))
    assert abs(rest.norm()) == 1
    k = 0
    u = rest
    sgn = None
    for kk in range(0, 200):
        for cand in (kk, -kk):
            w = u * (EPS ** (-cand))
            if w == FP(1) or w == FP(-1):
                k = cand
                sgn = 1 if w == FP(1) else -1
                break
        if sgn is not None:
            break
    assert sgn is not None
    # verify
    chk = FP(sgn) * (EPS ** k)
    for nm, v in fac:
        pass
    parts = ["-" if sgn < 0 else ""]
    terms = []
    if k:
        terms.append("eps^%d" % k)
    for nm, v in fac:
        terms.append("%s^%d" % (nm, v) if v != 1 else nm)
    s = (("-" if sgn < 0 else "") + ("*".join(terms) if terms else "1"))
    return s, sgn, k, fac

# ---------------------------------------------------------------- Part 2: groups and class census
def part2():
    section("Part 2. Groups, conjugacy classes, Table-1 slots")
    G = {}
    Id4 = mat_id(4, FieldQ8)
    E4 = [[ONE if k == j else ZERO for k in range(4)] for j in range(4)]
    # (d)
    R31 = [reflection(a) for a in g31_lines()]
    d_gens = R31 + [scal(ZETA, Id4)]
    pts, idx = orbit_points(d_gens, E4)
    G["d"] = dict(name="G31.mu8", gens=d_gens, refl=R31, pts=pts, idx=idx, H0=Id4, u=4)
    # (f), G_F
    WF4, tau = f4_data()
    f_gens = WF4 + [tau, scal(I_, Id4)]
    pts, idx = orbit_points(f_gens, E4)
    G["f"] = dict(name="M.mu4", gens=f_gens, pts=pts, idx=idx, H0=Id4, u=4, tau=tau, WF4=WF4)
    gf_gens = WF4 + [scal(I_, tau)]
    pts, idx = orbit_points(gf_gens, E4)
    G["GF"] = dict(name="G_F", gens=gf_gens, pts=pts, idx=idx, H0=Id4, u=4)
    # E8
    S8, roots, ridx = e8_roots()
    assert len(roots) == 240
    pos = [r for r in roots if all(x >= 0 for x in r)]
    assert len(pos) == 120
    E8R = [e8_refl(a) for a in pos]
    for k in range(8):
        assert e8_refl(roots[k]) == S8[k]
    for M in S8:   # C-orthogonality
        Mt = [list(r) for r in zip(*M)]
        assert imat_mul(imat_mul(Mt, CART), M) == CART
    flint_det = flint.fmpz_mat(CART).det()
    assert int(flint_det) == 1
    out("E8: 240 roots, 120 reflections, Cartan matrix det = %d (Bourbaki labels)" % int(flint_det))
    G["W"] = dict(name="W(E8)", roots=roots, ridx=ridx, S=S8, refl=E8R)
    # point sets for W.mu8 (mod 4) and W.mu4 (mod 2)
    for key, mod in (("e", 4), ("Qi", 2)):
        p = [(k, a) for k in range(mod) for a in roots]
        G[key] = dict(name="W(E8).mu%d" % (2 * mod), mod=mod, pts=p, idx={x: n for n, x in enumerate(p)})
    # ---- GAP census
    code = []
    for key in ("d", "f", "GF"):
        g = G[key]
        bp = [g["idx"][vkey(e)] + 1 for e in E4]
        code.append('G:=Group(%s);; cc:=ConjugacyClasses(G);; Print("GRP %s ", Size(G), " ", Length(cc), "\\n");'
                    % (",".join(gp(perm_of(m, g["pts"], g["idx"])) for m in g["gens"]), key))
        code.append('for C in cc do r:=Representative(C);; Print("CL ", Size(C), " ", Order(r), " ", List(%s, p->p^r), "\\n"); od;'
                    % str(bp))
    code.append('H:=Group(%s);; Print("SUB G31 ", Size(H), "\\n");'
                % ",".join(gp(perm_of(m, G["d"]["pts"], G["d"]["idx"])) for m in R31))
    code.append('H:=Group(%s);; Print("SUB WF4 ", Size(H), "\\n");'
                % ",".join(gp(perm_of(m, G["f"]["pts"], G["f"]["idx"])) for m in WF4))
    code.append('G:=Group(%s);; cc:=ConjugacyClasses(G);; Print("GRP W ", Size(G), " ", Length(cc), "\\n");'
                % ",".join(gp(w_perm(s, roots, ridx)) for s in S8))
    code.append('for C in cc do r:=Representative(C);; Print("CL ", Size(C), " ", Order(r), " ", List([1..8], p->p^r), "\\n"); od;')
    for key in ("e", "Qi"):
        g = G[key]
        mod = g["mod"]
        gens = [EW(0, s, mod) for s in S8] + [EW(1, IID8, mod)]
        code.append('G:=Group(%s);; Print("GRP %s ", Size(G), "\\n");'
                    % (",".join(gp(ew_perm(x, g["pts"], g["idx"])) for x in gens), key))
    txt = gap_run("\n".join(code), "census")
    cur = None
    for line in txt.splitlines():
        f = line.split(None, 4)
        if not f:
            continue
        if f[0] == "GRP":
            cur = f[1]
            G[cur]["order"] = int(f[2])
            if len(f) > 3:
                G[cur]["ncl"] = int(f[3])
                G[cur]["classes"] = []
        elif f[0] == "CL":
            imgs = [int(x) for x in line.split("[")[1].split("]")[0].split(",")]
            G[cur]["classes"].append(dict(size=int(f[1]), order=int(f[2]), imgs=imgs))
        elif f[0] == "SUB":
            G["sub_" + f[1]] = int(f[2])
    assert G["d"]["order"] == 92160 and G["d"]["ncl"] == 118
    assert G["sub_G31"] == 46080
    assert G["f"]["order"] == 4608 and G["f"]["ncl"] == 58
    assert G["sub_WF4"] == 1152
    assert G["GF"]["order"] == 2304 and G["GF"]["ncl"] == 29
    assert G["W"]["order"] == 696729600 and G["W"]["ncl"] == 112
    assert G["e"]["order"] == 4 * 696729600 and G["Qi"]["order"] == 2 * 696729600
    out("|G31| = %d, |G31.mu8| = %d (%d classes); |W(F4)| = %d, |M.mu4| = %d (%d classes); |G_F| = %d (%d classes)"
        % (G["sub_G31"], G["d"]["order"], G["d"]["ncl"], G["sub_WF4"], G["f"]["order"], G["f"]["ncl"],
           G["GF"]["order"], G["GF"]["ncl"]))
    out("|W(E8)| = %d (%d classes); |W(E8).mu8| = %d; |W(E8).mu4| = %d"
        % (G["W"]["order"], G["W"]["ncl"], G["e"]["order"], G["Qi"]["order"]))
    out("orders factored: G31.mu8 %s, W(E8).mu8 %s, M.mu4 %s, G_F %s" % tuple(
        factor_str(G[k]["order"]) for k in ("d", "e", "f", "GF")))
    # ---- class data, 4-dim groups
    def coset_d(M):
        ent = [x for r in M for x in r if not x.is_zero()]
        if all(x.a[1] == 0 and x.a[3] == 0 for x in ent):
            return "G31"
        assert all(x.a[0] == 0 and x.a[2] == 0 for x in ent)
        return "z8G31"

    def coset_f(M):
        ent = [x for r in M for x in r if not x.is_zero()]
        if all(x.is_rational() for x in ent):
            return "W"
        if all(x.a[0] == 0 and x.a[2] == 0 and x.a[3] == -x.a[1] for x in ent):
            return "tW"
        if all(x.a[0] == 0 and x.a[1] == 0 and x.a[3] == 0 for x in ent):
            return "iW"
        assert all(x.a[0] == 0 and x.a[2] == 0 and x.a[3] == x.a[1] for x in ent)
        return "itW"
    G["coset_fn"] = {"d": coset_d, "f": coset_f, "GF": coset_f}
    for key, cf in (("d", coset_d), ("f", coset_f), ("GF", coset_f)):
        g = G[key]
        for c in g["classes"]:
            M = mat_from_images(c["imgs"], g["pts"])
            sp, m = spectrum_z8(M)
            assert m == c["order"]
            c["spec"] = sp
            c["rank"] = rk1(sp)
            c["coset"] = cf(M)
            c["cent"] = g["order"] // c["size"]
            c["pre"] = prekey4(M, cf)
            assert mat_eq(mat_mul(conj_T(M), M, FieldQ8), mat_id(4, FieldQ8))
            del c["imgs"]
        keys = [(c["coset"], c["order"], c["spec"], c["cent"]) for c in g["classes"]]
        assert len(set((a, b, tuple(sp), d) for a, b, sp, d in keys)) == len(keys)
        g["classes"].sort(key=lambda c: (c["coset"], c["order"], c["spec"], c["cent"]))
        nref = sum(c["size"] for c in g["classes"] if c["rank"] == 1)
        nrefcl = sum(1 for c in g["classes"] if c["rank"] == 1)
        out("%s: (coset, spectrum, |C|) separates the %d classes; pseudo-reflections: %d in %d class(es), all of order 2: %s" % (
            g["name"], len(keys), nref, nrefcl, all(c["order"] == 2 for c in g["classes"] if c["rank"] == 1)))
        assert all(c["order"] == 2 for c in g["classes"] if c["rank"] == 1)
        g["nrefl"] = nref
    assert G["d"]["nrefl"] == 60 and G["f"]["nrefl"] == 24
    # cosets of (d): z8 G31 has no reflections
    assert all(c["coset"] == "G31" for c in G["d"]["classes"] if c["rank"] == 1)
    assert all(c["coset"] == "W" for c in G["f"]["classes"] if c["rank"] == 1)
    # ---- class data, W(E8)
    W = G["W"]
    seen = {}
    for c in W["classes"]:
        w = [[roots[c["imgs"][j] - 1][i] for j in range(8)] for i in range(8)]
        c["cent"] = W["order"] // c["size"]
        c["wspec"] = spectrum_int(w)
        cp = tuple(int(x) for x in flint.fmpz_mat(w).charpoly().coeffs())
        c["cp"] = cp
        k = (cp, c["cent"])
        assert k not in seen
        seen[k] = 1
        del c["imgs"]
    W["classes"].sort(key=lambda c: (c["order"], c["wspec"], c["cent"]))
    out("W(E8): (charpoly, |C_W|) separates the 112 classes: True")
    nrefW = sum(c["size"] for c in W["classes"] if rk1(c["wspec"]) == 1)
    assert nrefW == 120
    canonical_reps(G)
    # G'' classes for W.mu8 / W.mu4 : pairs (W-class, s)
    for key in ("e", "Qi"):
        g = G[key]
        mod = g["mod"]
        g["classes"] = []
        for ci, c in enumerate(W["classes"]):
            for s in range(mod):
                sp = shift_spec(c["wspec"], Fraction(s, 2 * mod))
                g["classes"].append(dict(wc=ci, s=s, spec=sp, rank=rk1(sp), cent=mod * c["cent"],
                                         order=order_of_spec(sp), size=g["order"] // (mod * c["cent"])))
        assert sum(c["size"] for c in g["classes"]) == g["order"]
        nref = sum(c["size"] for c in g["classes"] if c["rank"] == 1)
        assert nref == 120
        out("%s: %d classes (pairs (W-class, s), s < %d); pseudo-reflections: %d, all in W" % (
            g["name"], len(g["classes"]), mod, nref))
        assert all(c["s"] == 0 for c in g["classes"] if c["rank"] == 1)
    return G


def order_of_spec(sp):
    m = 1
    for x in sp:
        m = m * x.denominator // gcd(m, x.denominator)
    return m


def factor_str(n):
    f = flint.fmpz(n).factor()
    return "*".join("%d^%d" % (int(p), e) if e > 1 else "%d" % int(p) for p, e in f)


def prekey4(M, cf):
    F = FieldQ8
    P = M
    tr = []
    for k in range(4):
        t = ZERO
        for i in range(4):
            t = t + P[i][i]
        tr.append((t.a, t.d))
        if k < 3:
            P = mat_mul(P, M, F)
    return (cf(M), tuple(tr))


def canonical_reps(G):
    """Class representatives chosen by a seeded deterministic search (GAP's own representatives are
    not reproducible between runs for W(E8)); a candidate is assigned to a class by its canonical
    key (coset, spectrum, |C|) resp. (charpoly, |C_W|), with |C| computed by GAP."""
    rng = random.Random(31415)
    code = []
    plan = []
    for key in ("d", "f", "GF"):
        g = G[key]
        cf = G["coset_fn"][key]
        mult = {}
        for c in g["classes"]:
            mult[c["pre"]] = mult.get(c["pre"], 0) + 1
        kept = {}
        seenm = set()
        order = []

        def offer(M):
            k = mkey(M)
            if k in seenm:
                return
            seenm.add(k)
            pk = prekey4(M, cf)
            lst = kept.setdefault(pk, [])
            if len(lst) < (1 if mult.get(pk, 0) <= 1 else 30):
                lst.append(M)
                order.append((pk, M))
        refl = g["refl"] if key == "d" else f4_reflections()
        for a in range(len(refl)):
            for b in range(a + 1, len(refl)):
                offer(mat_mul(refl[a], refl[b], FieldQ8))
        Id = mat_id(4, FieldQ8)
        x = Id
        gens = g["gens"]
        for step in range(1500):
            x = mat_mul(x, gens[rng.randrange(len(gens))], FieldQ8)
            p = x
            for k in range(4):
                offer(p)
                p = mat_mul(p, x, FieldQ8)
        plan.append((key, order))
        code.append('G:=Group(%s);;' % ",".join(gp(perm_of(m, g["pts"], g["idx"])) for m in g["gens"]))
        code.append('L:=[%s];; Print("CEN %s ", List(L, x->Size(Centralizer(G,x))), "\\n");'
                    % (",".join(gp(perm_of(M, g["pts"], g["idx"])) for pk, M in order), key))
    txt = gap_run("\n".join(code), "centralisers (4-dim groups)")
    cen = {}
    for m in re.finditer(r"CEN (\w+) \[([^\]]*)\]", txt.replace("\\\n", "")):
        cen[m.group(1)] = [int(z) for z in m.group(2).replace("\n", " ").split(",")]
    for key, order in plan:
        g = G[key]
        assert len(cen[key]) == len(order)
        bykey = {}
        specs = {}
        for (pk, M), cz in zip(order, cen[key]):
            if pk not in specs:
                specs[pk] = spectrum_z8(M)[0]
            kk = (pk[0], tuple(specs[pk]), cz)
            if kk not in bykey:
                bykey[kk] = M
        nfound = 0
        for c in g["classes"]:
            kk = (c["coset"], tuple(c["spec"]), c["cent"])
            if kk in bykey:
                c["mat"] = bykey[kk]
                nfound += 1
        g["nrep"] = nfound
    # W(E8): rounds of a seeded walk (with all powers) until every class has a representative
    W = G["W"]
    classes_by_cp = {}
    for c in W["classes"]:
        classes_by_cp.setdefault(c["cp"], []).append(c)
    seenw = set()
    S8 = [flint.fmpz_mat(s) for s in W["S"]]
    I8 = flint.fmpz_mat(IID8)
    x = I8
    Wg = 'W:=Group(%s);;' % ",".join(gp(w_perm(s, W["roots"], W["ridx"])) for s in W["S"])
    R = W["refl"]
    pairs = [imat_mul(R[a], R[b]) for a in range(len(R)) for b in range(a + 1, len(R))]
    rounds = 0
    while True:
        rounds += 1
        assert rounds <= 8
        missing_cp = {}
        for cp, cl in classes_by_cp.items():
            nmiss = sum(1 for c in cl if "w" not in c)
            if nmiss:
                missing_cp[cp] = (len(cl), nmiss)
        if not missing_cp:
            break
        kept = {}
        orderw = []

        def offerw(w):
            k = tuple(map(tuple, w))
            if k in seenw:
                return
            cp = tuple(int(z) for z in flint.fmpz_mat(w).charpoly().coeffs())
            if cp not in missing_cp:
                return
            seenw.add(k)
            lst = kept.setdefault(cp, [])
            if len(lst) < (1 if missing_cp[cp][0] == 1 else 40):
                lst.append(w)
                orderw.append((cp, w))
        if rounds == 1:
            offerw(IID8)
            for w in pairs:
                offerw(w)
        for step in range(3000):
            x = x * S8[rng.randrange(8)]
            p = x
            k = 1
            while True:
                offerw([[int(p[r, c]) for c in range(8)] for r in range(8)])
                p = p * x
                k += 1
                if p == I8 or k > 30:
                    break
        if not orderw:
            continue
        code = [Wg, 'L:=[%s];; Print("CEN W ", List(L, x->Size(Centralizer(W,x))), "\\n");'
                % ",".join(gp(w_perm(w, W["roots"], W["ridx"])) for cp, w in orderw)]
        txt = gap_run("\n".join(code), "centralisers W(E8), round %d" % rounds)
        m = re.search(r"CEN W \[([^\]]*)\]", txt.replace("\\\n", ""))
        cz = [int(z) for z in m.group(1).replace("\n", " ").split(",")]
        assert len(cz) == len(orderw)
        for (cp, w), c0 in zip(orderw, cz):
            for c in classes_by_cp[cp]:
                if c["cent"] == c0 and "w" not in c:
                    c["w"] = w
    W["nrep"] = sum(1 for c in W["classes"] if "w" in c)
    out("canonical class representatives (seeded search, class fixed by GAP centraliser order): "
        "G31.mu8 %d/%d, M.mu4 %d/%d, G_F %d/%d, W(E8) %d/%d classes (%d rounds for W(E8))"
        % (G["d"]["nrep"], len(G["d"]["classes"]), G["f"]["nrep"], len(G["f"]["classes"]),
           G["GF"]["nrep"], len(G["GF"]["classes"]), W["nrep"], len(W["classes"]), rounds - 1))
    assert W["nrep"] == 112 and G["d"]["nrep"] == 118 and G["f"]["nrep"] == 58 and G["GF"]["nrep"] == 29

# ---------------------------------------------------------------- Part 3: configurations and witnesses
def cw_h(specs, u, t):
    """Chevalley-Weil: h(t) = -u + sum_i sum_j <t a_ij>, eigenvalues exp(2 pi i a_ij)."""
    s = Fraction(-u)
    for sp in specs:
        for a in sp:
            x = t * a
            s += x - (x.numerator // x.denominator)
    return s


UNITS24 = [t for t in range(1, 24) if gcd(t, 24) == 1]
REFL_SPEC = {4: [Fraction(0)] * 3 + [Fraction(1, 2)], 8: [Fraction(0)] * 7 + [Fraction(1, 2)]}


class MatOps:
    def __init__(self, g):
        self.g = g
        self.u = 4
        self.Id = mat_id(4, FieldQ8)

    def mul(self, a, b):
        return mat_mul(a, b, FieldQ8)

    def inv(self, a):
        return conj_T(a)

    def is_one(self, a):
        return mat_eq(a, self.Id)

    def rank1m(self, a):
        return rank(mat_sub(self.Id, a), FieldQ8)

    def in_R(self, a):
        return True

    def perm(self, a):
        return perm_of(a, self.g["pts"], self.g["idx"])

    def zmat(self, a):
        return a


class EWOps:
    def __init__(self, g):
        self.g = g
        self.u = 8

    def mul(self, a, b):
        return a * b

    def inv(self, a):
        return a.inv()

    def is_one(self, a):
        return a.is_one()

    def rank1m(self, a):
        assert a.s == 0
        return int(flint.fmpz_mat([[(1 if r == c else 0) - a.w[r][c] for c in range(8)] for r in range(8)]).rank())

    def in_R(self, a):
        return a.s == 0

    def perm(self, a):
        return ew_perm(a, self.g["pts"], self.g["idx"])

    def zmat(self, a):
        return a.zmat()


def f4_reflections():
    lines = []
    for j in range(4):
        lines.append([Z8.q(1 if k == j else 0) for k in range(4)])
    for j in range(4):
        for l in range(j + 1, 4):
            for sg in (1, -1):
                v = [Z8.q(0)] * 4
                v[j] = Z8.q(1)
                v[l] = Z8.q(sg)
                lines.append(v)
    for b in range(8):
        v = [Z8.q(1)] + [Z8.q(-1 if (b >> k) & 1 else 1) for k in range(3)]
        lines.append(v)
    return [reflection(a) for a in lines]


def hurwitz(T, i, ops, inverse=False):
    T = list(T)
    a, b = T[i], T[i + 1]
    if not inverse:
        T[i], T[i + 1] = ops.mul(ops.mul(a, b), ops.inv(a)), a
    else:
        T[i], T[i + 1] = b, ops.mul(ops.mul(ops.inv(b), a), b)
    return T


def scramble(T, ops, rng, moves):
    for _ in range(moves):
        i = rng.randrange(len(T) - 1)
        T = hurwitz(T, i, ops, inverse=rng.random() < 0.5)
    return T


def tuple_product(T, ops):
    P = T[0]
    for x in T[1:]:
        P = ops.mul(P, x)
    return P


def candidate_tuples(ops, reps, conj_gens, refl, k, rng, want):
    """random conjugates of the special classes, remainder factored into reflections
    by rank reduction, padding with pairs (r, r), then a braid scramble."""
    outl = []
    attempts = 0
    while len(outl) < want:
        attempts += 1
        assert attempts < 200, "witness search failed"
        xs = []
        for rep in reps:
            y = rep
            for _ in range(30):
                gj = conj_gens[rng.randrange(len(conj_gens))]
                y = ops.mul(ops.mul(gj, y), ops.inv(gj))
            xs.append(y)
        X = ops.inv(tuple_product(xs, ops))
        assert ops.in_R(X)
        facs = []
        cur = X
        ok = True
        while not ops.is_one(cur):
            r0 = ops.rank1m(cur)
            order = list(range(len(refl)))
            rng.shuffle(order)
            nxt = None
            for j in order:
                c2 = ops.mul(refl[j], cur)
                if ops.rank1m(c2) == r0 - 1:
                    nxt = (j, c2)
                    break
            if nxt is None:
                ok = False
                break
            facs.append(refl[nxt[0]])
            cur = nxt[1]
        if not ok or len(facs) > k or (k - len(facs)) % 2:
            continue
        T = xs + facs
        while len(T) < len(xs) + k:
            r = refl[rng.randrange(len(refl))]
            T = T + [r, r]
        T = scramble(T, ops, rng, 60)
        assert ops.is_one(tuple_product(T, ops))
        outl.append(T)
    return outl


def part3(G):
    section("Part 3. Table-1 configurations, Chevalley-Weil, witnesses")
    Fr = Fraction
    sp = lambda *xs: sorted(Fr(x) for x in xs)
    d, f, e, GF, Qi, W = G["d"], G["f"], G["e"], G["GF"], G["Qi"], G["W"]

    def find(g, cond):
        return [i for i, c in enumerate(g["classes"]) if cond(c)]

    # ---- (d) slots
    def dsl(coset, spec):
        return find(d, lambda c: c["coset"] == coset and c["spec"] == spec)
    L = dsl("z8G31", sp(0, 0, Fr(1, 2), Fr(1, 2)))
    assert len(L) == 1 and d["classes"][L[0]]["cent"] == 384
    slots = []
    slots.append(("d", "II", "G31", sp(0, 0, Fr(1, 2), Fr(1, 2)), 2))
    slots.append(("d", "II", "G31", sp(0, 0, Fr(1, 3), Fr(2, 3)), 1))
    slots.append(("d", "II", "G31", sp(0, 0, Fr(1, 4), Fr(3, 4)), 1))
    slots.append(("d", "III", "z8G31", sp(0, Fr(1, 4), Fr(1, 2), Fr(3, 4)), 2))
    slots.append(("d", "III", "z8G31", sp(0, Fr(1, 8), Fr(1, 2), Fr(7, 8)), 1))
    slots.append(("d", "III", "z8G31", sp(0, Fr(3, 8), Fr(1, 2), Fr(5, 8)), 1))
    configs = []
    configs.append(dict(name="d-I", grp="d", specials=[L[0], L[0]], k=10))
    for (_, form, coset, spec, expect) in slots:
        cl = dsl(coset, spec)
        out("(d) slot %s %s %s: %d class(es), |C| = %s" % (form, coset, spec_str(spec), len(cl),
                                                            sorted(d["classes"][i]["cent"] for i in cl)))
        assert len(cl) == expect
        for i in sorted(cl, key=lambda i: d["classes"][i]["cent"]):
            if form == "II":
                configs.append(dict(name="d-II", grp="d", specials=[L[0], L[0], i], k=8))
            else:
                configs.append(dict(name="d-III", grp="d", specials=[L[0], i], k=9))
    out("(d) L = z8G31:(0_2,1/2_2): unique class, |C| = 384")
    # ---- (e) slots
    def esl(s, spec):
        return find(e, lambda c: c["s"] == s and c["spec"] == spec)
    A = {}
    for s in (1, 3):
        cl = esl(s, sp(0, 0, Fr(1, 4), Fr(1, 4), Fr(1, 2), Fr(1, 2), Fr(3, 4), Fr(3, 4)))
        assert len(cl) == 1 and e["classes"][cl[0]]["cent"] == 768
        A[s] = cl[0]
    assert e["classes"][A[1]]["wc"] == e["classes"][A[3]]["wc"]
    out("(e) A_s = s:(0_2,1/4_2,1/2_2,3/4_2): unique class for s = 1 and s = 3 (same W-class), |C| = 768")
    configs.append(dict(name="e-I", grp="e", specials=[A[1], A[3]], k=10))
    for spec in (sp(0, 0, 0, 0, 0, 0, Fr(1, 2), Fr(1, 2)), sp(0, 0, 0, 0, 0, 0, Fr(1, 3), Fr(2, 3))):
        cl = esl(0, spec)
        out("(e) slot II 0:%s: %d class(es), |C| = %s" % (spec_str(spec), len(cl), [e["classes"][i]["cent"] for i in cl]))
        assert len(cl) == 1
        configs.append(dict(name="e-II", grp="e", specials=[A[1], A[3], cl[0]], k=8))
    oct8 = sp(*[Fr(j, 8) for j in range(8)])
    rows = [(1, 3, oct8, 2), (1, 3, sp(0, Fr(1, 24), Fr(1, 4), Fr(3, 8), Fr(1, 2), Fr(17, 24), Fr(3, 4), Fr(7, 8)), 1),
            (1, 3, sp(0, Fr(5, 24), Fr(1, 4), Fr(3, 8), Fr(1, 2), Fr(13, 24), Fr(3, 4), Fr(7, 8)), 1),
            (3, 1, oct8, 2), (3, 1, sp(0, Fr(1, 8), Fr(1, 4), Fr(11, 24), Fr(1, 2), Fr(5, 8), Fr(3, 4), Fr(19, 24)), 1),
            (3, 1, sp(0, Fr(1, 8), Fr(1, 4), Fr(7, 24), Fr(1, 2), Fr(5, 8), Fr(3, 4), Fr(23, 24)), 1)]
    for (sa, sx, spec, expect) in rows:
        cl = esl(sx, spec)
        out("(e) slot III A_%d + %d:%s: %d class(es), |C| = %s" % (sa, sx, spec_str(spec), len(cl),
                                                                  sorted(e["classes"][i]["cent"] for i in cl)))
        assert len(cl) == expect
        for i in sorted(cl, key=lambda i: e["classes"][i]["cent"]):
            configs.append(dict(name="e-III", grp="e", specials=[A[sa], i], k=9))
    # ---- (f)
    fcl = {}
    for cs in ("tW", "iW", "itW"):
        cl = find(f, lambda c: c["coset"] == cs and c["rank"] == 2 and c["order"] == 2)
        out("(f) rank-2 involutions in coset %s: %d class(es), |C| = %s" % (cs, len(cl), [f["classes"][i]["cent"] for i in cl]))
        assert len(cl) == 1
        fcl[cs] = cl[0]
    assert [f["classes"][fcl[c]]["cent"] for c in ("iW", "itW", "tW")] == [384, 192, 64]
    configs.append(dict(name="f", grp="f", specials=[fcl["iW"], fcl["itW"], fcl["tW"]], k=8))
    assert len(configs) == 21
    out("Table-1 configurations: %d ((d) %d, (e) %d, (f) %d)" % (
        len(configs), sum(1 for c in configs if c["grp"] == "d"), sum(1 for c in configs if c["grp"] == "e"),
        sum(1 for c in configs if c["grp"] == "f")))
    # ---- validation data
    O = find(GF, lambda c: c["coset"] != "W" and c["rank"] == 2)
    assert len(O) == 1 and GF["classes"][O[0]]["size"] == 24 and GF["classes"][O[0]]["cent"] == 96
    assert GF["classes"][O[0]]["coset"] == "itW" and GF["classes"][O[0]]["order"] == 2
    out("G_F: unique rank-2 class outside W(F4): coset i*tau*W, size 24, |C| = 96, order 2")
    vconf = [dict(name="V1-G_F", grp="GF", specials=[O[0], O[0]], k=10)]
    iinv = find(Qi, lambda c: c["s"] == 1 and c["spec"] == sp(0, 0, 0, 0, Fr(1, 2), Fr(1, 2), Fr(1, 2), Fr(1, 2)))
    assert len(iinv) == 1
    out("W(E8).mu4: unique class i*w of spectrum (0_4,1/2_4) (w^2 = -1), |C| = %d" % Qi["classes"][iinv[0]]["cent"])
    bal = {4: [], 8: [], 12: []}
    for i, c in enumerate(Qi["classes"]):
        if c["s"] == 1 and c["rank"] == 8 and c["order"] in bal:
            specs = [Qi["classes"][iinv[0]]["spec"], c["spec"]] + [REFL_SPEC[8]] * 10
            hs = sorted(set(cw_h(specs, 8, t) for t in UNITS24))
            assert all(cw_h(specs, 8, t) == cw_h(specs, 8, 1 if t % 4 == 1 else 23) for t in UNITS24)
            if hs == [3]:
                bal[c["order"]].append(i)
    out("W(E8).mu4 over Q(i): balanced rank-8 classes i*w with data (i-involution, i*w, R^10): order 12: %d, order 8: %d, order 4: %d"
        % (len(bal[12]), len(bal[8]), len(bal[4])))
    for o in (12, 8, 4):
        for i in bal[o]:
            c = Qi["classes"][i]
            vconf.append(dict(name="V2" if o == 12 else "V3", grp="Qi", specials=[iinv[0], i], k=10))
    # ---- Chevalley-Weil for every configuration
    for cf in configs + vconf:
        g = G[cf["grp"]]
        u = 8 if cf["grp"] in ("e", "Qi") else 4
        specs = [g["classes"][i]["spec"] for i in cf["specials"]] + [REFL_SPEC[u]] * cf["k"]
        cf["N"] = len(cf["specials"]) + cf["k"]
        cf["specs"] = specs
        assert sum(rk1(s) for s in specs) - 2 * u == 6
        hs = sorted(set(cw_h(specs, u, t) for t in UNITS24))
        cf["cw"] = hs
        assert hs == [3], (cf["name"], hs)
        cf["label"] = cf["name"] + " " + " + ".join(class_label(G, cf["grp"], i) for i in cf["specials"]) + " + R^%d" % cf["k"]
    out("Chevalley-Weil: h^{1,0}(U^t) = 3 for every t in (Z/24)^x, for all 21 configurations, V1, V2, V3: True")
    ords = sorted(set(G[cf["grp"]]["classes"][i]["order"] for cf in configs for i in cf["specials"]))
    assert all(24 % o == 0 for o in ords)
    out("orders of the special (non-reflection) classes of the 21 configurations: %s (all divide 24); reflections have order 2" % ords)
    # Theorem 4 (b): reflections in a unimodular basis of roots lie in G''
    Id4 = mat_id(4, FieldQ8)
    ej = [reflection([ONE if k == j else ZERO for k in range(4)]) for j in range(4)]
    R31k = set(mkey(m) for m in G["d"]["refl"])
    F4k = set(mkey(m) for m in f4_reflections())
    assert all(mkey(m) in R31k for m in ej) and all(mkey(m) in F4k for m in ej)
    out("Theorem 4 (b) inputs: the reflections in e_1..e_4 (Gram matrix I) lie in G31 and in W(F4); the simple"
        " reflections of E8 have Gram matrix C with det C = 1")
    return configs, vconf


def class_label(G, key, i):
    c = G[key]["classes"][i]
    if key in ("e", "Qi"):
        return "%d:%s,%d" % (c["s"], spec_str(c["spec"]), c["cent"])
    return "%s:%s,%d" % (c["coset"], spec_str(c["spec"]), c["cent"])


def group_ops(G, key):
    g = G[key]
    if key in ("e", "Qi"):
        mod = g["mod"]
        ops = EWOps(g)
        conj_gens = [EW(0, s, mod) for s in G["W"]["S"]]
        refl = [EW(0, r, mod) for r in G["W"]["refl"]]
        reps = {i: EW(c["s"], G["W"]["classes"][c["wc"]]["w"], mod) for i, c in enumerate(g["classes"])
                if "w" in G["W"]["classes"][c["wc"]]}
        gens = conj_gens + [EW(1, IID8, mod)]
    else:
        ops = MatOps(g)
        conj_gens = g["gens"]
        refl = g["refl"] if key == "d" else G["F4R"]
        reps = {i: c["mat"] for i, c in enumerate(g["classes"]) if "mat" in c}
        gens = g["gens"]
    return ops, conj_gens, refl, reps, gens


def is_refl(ops, x):
    if isinstance(x, EW):
        return x.s == 0 and ops.rank1m(x) == 1
    return ops.rank1m(x) == 1


def part3b(G, configs, vconf, ncand=3, nkeep=2):
    G["F4R"] = f4_reflections()
    assert len(G["F4R"]) == 24
    rng = random.Random(20261222)
    allc = configs + vconf
    witnesses = {ci: [] for ci in range(len(allc))}
    W = G["W"]
    head = []
    for key in ("d", "f", "GF", "e", "Qi"):
        ops, cg, refl, reps, gens = group_ops(G, key)
        head.append('G_%s:=Group(%s);; S_%s:=Size(G_%s);;' % (key, ",".join(gp(ops.perm(x)) for x in gens), key, key))
    head.append('W:=Group(%s);;' % ",".join(gp(w_perm(s, W["roots"], W["ridx"])) for s in W["S"]))
    tot = ngen = 0
    for rnd in range(4):
        todo = [ci for ci in range(len(allc)) if len(witnesses[ci]) < nkeep]
        if not todo:
            break
        cands = []
        for ci in todo:
            cf = allc[ci]
            ops, cg, refl, reps, gens = group_ops(G, cf["grp"])
            ts = candidate_tuples(ops, [reps[i] for i in cf["specials"]], cg, refl, cf["k"], rng,
                                  ncand if rnd == 0 else 4 * ncand)
            for T in ts:
                cands.append((ci, T))
        code = list(head)
        for n, (ci, T) in enumerate(cands):
            cf = allc[ci]
            key = cf["grp"]
            ops, cg, refl, reps, gens = group_ops(G, key)
            code.append('T:=[%s];; Print("GEN %d ", Size(Group(T)) = S_%s, "\\n");' % (",".join(gp(ops.perm(x)) for x in T), n, key))
            for j, x in enumerate(T):
                if is_refl(ops, x):
                    continue
                tests = []
                for ei, cl in enumerate(cf["specials"]):
                    r = reps[cl]
                    if key in ("e", "Qi"):
                        if x.s != r.s:
                            tests.append("false")
                        else:
                            tests.append("IsConjugate(W,%s,%s)" % (gp(w_perm(x.w, W["roots"], W["ridx"])), gp(w_perm(r.w, W["roots"], W["ridx"]))))
                    else:
                        tests.append("IsConjugate(G_%s,%s,%s)" % (key, gp(ops.perm(x)), gp(ops.perm(r))))
                code.append('Print("CJ %d %d ", [%s], "\\n");' % (n, j, ",".join(tests)))
        txt = gap_run("\n".join(code), "witness checks round %d" % rnd)
        gen = {}
        cj = {}
        for line in txt.splitlines():
            if line.startswith("GEN"):
                p = line.split()
                gen[int(p[1])] = (p[2] == "true")
            elif line.startswith("CJ"):
                p = line.split(None, 3)
                bools = [b.strip() == "true" for b in p[3].strip()[1:-1].split(",")]
                cj.setdefault(int(p[1]), []).append(bools)
        for n, (ci, T) in enumerate(cands):
            cf = allc[ci]
            rows = cj.get(n, [])
            assert len(rows) == len(cf["specials"])
            used = [False] * len(cf["specials"])
            for b in rows:
                k = next(i for i in range(len(b)) if b[i] and not used[i])
                used[k] = True
            assert all(used)
            if gen[n] and len(witnesses[ci]) < nkeep:
                witnesses[ci].append(T)
        tot += len(cands)
        ngen += sum(1 for n in gen if gen[n])
    for ci, cf in enumerate(allc):
        assert len(witnesses[ci]) == nkeep, ("not enough generating witnesses", cf["label"])
    out("witness search: %d candidates (seeded), %d generate G''; kept %d per datum (%d tuples); every kept tuple has"
        " product 1, the Table-1 class multiset (GAP IsConjugate) and generates G'' (GAP Size)"
        % (tot, ngen, nkeep, nkeep * len(allc)))
    return witnesses

# ---------------------------------------------------------------- Part 1: validation of the cup-form formula
def permmat(p):
    n = len(p)
    M = [[ZERO] * n for _ in range(n)]
    for j in range(n):
        M[p[j]][j] = ONE
    return M


def lcm_den(xs):
    den = 1
    for x in xs:
        den = den * x.denominator // gcd(den, x.denominator)
    return den


def integral_gram_det(gs):
    """Gram determinant of the cup form on the integral parabolic lattice H^1_par(P^1 - N pts, Z^n)
    of a permutation local system Z^n (= H^1 of the compact cover curve, with H0 = I)."""
    F = FieldQ8
    n = len(gs[0])
    res = h1par(gs, mat_id(n, F), F, allow_inv=True)
    A, J, N = res["A"], res["J"], len(gs)
    blocks = []
    for i in range(N):
        Mi = [[A[i][r][j] for j in J[i]] for r in range(n)]
        gens = [[x.rat() for x in solve(Mi, [A[i][r][k] for r in range(n)], F)] for k in range(n)]
        ri = len(J[i])
        den = lcm_den([x for g in gens for x in g])
        Hn = flint.fmpz_mat([[int(x * den) for x in g] for g in gens]).hnf()
        rows = [[Fraction(int(Hn[a, b]), den) for b in range(ri)] for a in range(Hn.nrows())]
        rows = [r for r in rows if any(r)]
        assert len(rows) == ri
        blocks.append(rows)
    R = sum(len(b) for b in blocks)
    Lb = [[Fraction(0)] * R for _ in range(R)]
    pos = 0
    for b in blocks:
        for a, row in enumerate(b):
            for c, x in enumerate(row):
                Lb[pos + a][pos + c] = x
        pos += len(b)
    Qm = res["Q"]
    cols = [(i, j) for i in range(N) for j in J[i]]
    QA = [mat_mul(Qm[i], A[i], F) for i in range(N)]
    Phi = [[QA[i][r][j].rat() for (i, j) in cols] for r in range(n)]
    Psi = [[sum((Phi[r][c] * Lb[s][c] for c in range(R)), Fraction(0)) for s in range(R)] for r in range(n)]
    den = lcm_den([x for r in Psi for x in r])
    aug = [[int(Psi[r][s] * den) for r in range(n)] + [1 if s == t else 0 for t in range(R)] for s in range(R)]
    Hn = flint.fmpz_mat(aug).hnf()
    K = []
    for a in range(Hn.nrows()):
        row = [int(Hn[a, b]) for b in range(n + R)]
        if not any(row[:n]) and any(row[n:]):
            K.append(row[n:])
    kd = len(K)
    assert kd == res["dimZ"]
    KT = [[Z8.q(K[a][c]) for a in range(kd)] for c in range(R)]
    LbT = [[Z8.q(Lb[a][c]) for a in range(R)] for c in range(R)]
    Y = []
    for k in range(n):
        t = []
        for i in range(N):
            Msub = [[A[i][r][j] for j in J[i]] for r in range(n)]
            t.extend(solve(Msub, [A[i][r][k] for r in range(n)], F))
        y = [x.rat() for x in solve(KT, solve(LbT, t, F), F)]
        assert all(x.denominator == 1 for x in y)
        Y.append([int(x) for x in y])
    snf = flint.fmpz_mat(Y).snf()
    for a in range(min(snf.nrows(), snf.ncols())):
        assert int(snf[a, a]) in (0, 1, -1)     # coboundaries saturated: quotient torsion-free
    Pi = nullspace([[Z8.q(x) for x in row] for row in Y], F)
    h = len(Pi)
    assert h == res["h"]
    gensL = [[Pi[a][j].rat() for a in range(h)] for j in range(kd)]
    den = lcm_den([x for g in gensL for x in g])
    Hn = flint.fmpz_mat([[int(x * den) for x in g] for g in gensL]).hnf()
    HB = [[Fraction(int(Hn[a, b]), den) for b in range(h)] for a in range(h)]
    Vq = []
    for a in range(h):
        c = solve([list(p) for p in Pi], [ONE if b == a else ZERO for b in range(h)], F)
        s = [sum((K[r][col] * c[r].rat() for r in range(kd)), Fraction(0)) for col in range(R)]
        t = [sum((s[a2] * Lb[a2][c2] for a2 in range(R)), Fraction(0)) for c2 in range(R)]
        Vq.append(res["unpack"]([Z8.q(x) for x in t]))
    GQ = [[res["S"](a, b) for b in Vq] for a in Vq]
    dQ = det(GQ, F).rat()
    dH = det([[Z8.q(x) for x in r] for r in HB], F).rat()
    return h, dQ * dH * dH


def pcomp(p, q):
    return tuple(p[q[x]] for x in range(len(p)))


def pinv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def part1():
    section("Part 1. Validation of the cup-form formula (independent derivation, review section 4)")
    rng = random.Random(1)
    tests = [[(1, 0)] * 6, [(1, 0)] * 8, [(1, 2, 3, 4, 0)] * 5]
    for n, N in ((4, 5), (5, 5), (4, 6), (5, 6)):
        while True:
            ps = [tuple(rng.sample(range(n), n)) for _ in range(N - 1)]
            prod = tuple(range(n))
            for p in ps:
                prod = pcomp(prod, p)
            tup = ps + [pinv(prod)]
            if any(p == tuple(range(n)) for p in tup):
                continue
            seen = {0}
            st = [0]
            while st:
                x = st.pop()
                for p in tup:
                    if p[x] not in seen:
                        seen.add(p[x])
                        st.append(p[x])
            if len(seen) == n:
                tests.append(tup)
                break
    for tup in tests:
        h, d = integral_gram_det([permmat(p) for p in tup])
        assert d == 1
        out("permutation local system, degree %d, %d branch points: H^1_par(Z^n) = H^1(curve, Z) of rank %d, "
            "Gram determinant of the cup form on a Z-basis = %s (unimodular)" % (len(tup[0]), len(tup), h, d))
    # Hodge-Riemann / Chevalley-Weil test on rank-one systems over Q(zeta8)
    rng = random.Random(5)
    for trial in range(60):
        N = rng.randint(3, 7)
        while True:
            ks = [rng.randint(1, 7) for _ in range(N - 1)]
            last = (-sum(ks)) % 8
            if last:
                break
        ks.append(last)
        gs = [[[zpow(k)]] for k in ks]
        res = h1par(gs, [[ONE]], FieldQ8)
        sig = signature_F([[I_ * x for x in r] for r in res["G"]])
        h = lambda t: cw_h([[Fraction(k, 8)] for k in ks], 1, t)
        assert (sig[0][0], sig[0][1]) == (h(1), h(7)) and (sig[1][0], sig[1][1]) == (h(5), h(3)), (ks, sig)
    out("rank-one systems zeta8^k_i (60 seeded random tuples, N = 3..7): signature of iS at iota1 = (h(1), h(7)), at"
        " iota2 = (h(5), h(3)), h(t) = -1 + sum <t k_i/8> (Chevalley-Weil): True in all cases")

# ---------------------------------------------------------------- Part 0: Proposition 1
def S_K(delta):
    """S(delta) = {p : (delta, -2)_p = -1} for K = Q(sqrt-2), delta a positive rational."""
    delta = Fraction(delta)
    ps = sorted(set(prime_factors(delta.numerator) + prime_factors(delta.denominator) + [2]))
    return [p for p in ps if hilbert_Q(delta, -2, p) == -1] + ([0] if hilbert_Q(delta, -2, 0) == -1 else [])


def S_Qi(delta):
    delta = Fraction(delta)
    ps = sorted(set(prime_factors(delta.numerator) + prime_factors(delta.denominator) + [2]))
    return [p for p in ps if hilbert_Q(delta, -1, p) == -1] + ([0] if hilbert_Q(delta, -1, 0) == -1 else [])


def res_trivial(x):
    """res(x) = 1 in F+^x / N(F^x) iff every local symbol (x, -1)_v is 1 (Hasse norm theorem)."""
    return all(s == 1 for _, s in symbols(FP(x)))


def part0():
    section("Part 0. Proposition 1 (restriction Q^x/N(K^x) -> F+^x/N(F^x))")
    # N_{F/F+} restricted to K is N_{K/Q}
    for (a, b) in ((1, 1), (3, -2), (Fraction(1, 2), 5)):
        y = Z8.q(a) + Z8.q(b) * SQM2
        assert (y * y.conj()).rat() == Fraction(a) ** 2 + 2 * Fraction(b) ** 2
    rows = []
    bound = 400
    qs = [-1] + [p for p in range(2, bound) if is_prime(p)]
    for q in qs:
        sy = symbols(FP(q))
        bad = [pl_str(pl) for pl, s in sy if s == -1]
        triv = not bad
        pred = (q > 0 and q % 8 != 7)
        assert triv == pred
        if q > 0 and q % 8 == 7:
            r = sqrt2_mod(q)
            assert sorted(bad) == sorted([pl_str(("sp", q, r)), pl_str(("sp", q, q - r))])
        if q == -1:
            assert bad == ["iota1", "iota2"]
        if triv:   # explicit norm y * conj(y) = q
            y = None
            if q == 2:
                y = ONE + I_
            elif q % 4 == 1:
                a = next(a for a in range(1, q) if int(round_sqrt(q - a * a)) ** 2 == q - a * a)
                b = round_sqrt(q - a * a)
                y = Z8.q(a) + Z8.q(b) * I_
            else:
                assert q % 8 == 3
                b = next(b for b in range(1, q) if q - 2 * b * b >= 0 and round_sqrt(q - 2 * b * b) ** 2 == q - 2 * b * b)
                y = Z8.q(round_sqrt(q - 2 * b * b)) + Z8.q(b) * SQM2
            assert (y * y.conj()) == Z8.q(q)
        rows.append((q, triv, bad))
    out("res(q) for q in {-1} and the %d primes < %d: trivial exactly for q > 0, q != 7 mod 8: True"
        % (len(qs) - 1, bound))
    out("  for q = 7 mod 8 the symbol -1 sits exactly at the two places above q; for -1 at iota1, iota2;"
        " explicit y with y*conj(y) = q exhibited for every trivial q")
    out("  table (q < 120): " + "; ".join("%d:%s" % (q, "1" if t else ",".join(b)) for q, t, b in rows if q < 120))
    # Prop 1 (1) <=> (2) on all squarefree x <= 3000 (and their products with 4)
    cnt = 0
    for x in range(1, 3001):
        if any(x % (p * p) == 0 for p in prime_factors(x)):
            continue
        r = res_trivial(x)
        c1 = all(vp(x, p) % 2 == 0 for p in prime_factors(x) if p % 8 == 7)
        sk = S_K(x)
        c2 = all(p == 2 or p % 8 == 5 for p in sk)
        assert r == c1 == c2
        cnt += 1
    out("Prop 1 (1)<=>(2)<=>[res trivial] on all %d squarefree x <= 3000: True" % cnt)
    for x in (5, 13, 7, 23, 35, 65, 455, 161):
        out("  delta = %d: S_K = %s, res trivial = %s" % (x, S_K(x), res_trivial(x)))
    assert [x for x in (5, 13, 7, 23, 35, 65, 455, 161) if res_trivial(x)] == [5, 13, 65]
    # Prop 1 (3): symbol vectors of random x in F+; sigma-invariant ones agree with res(y) for the
    # rational y built in the proof; product formula checked for every x (independent check of the dyadic formula)
    rng = random.Random(7)
    ninv = 0
    nprod = 0
    for _ in range(600):
        x = FP(Fraction(rng.randint(-60, 60), rng.randint(1, 9)), Fraction(rng.randint(-60, 60), rng.randint(1, 9)))
        if x.norm() == 0:
            continue
        sy = dict((pl, s) for pl, s in symbols(x))   # asserts product formula
        nprod += 1
        pls = sorted(sy)
        inv = all(sy.get(sigma_place(pl), 1) == s for pl, s in sy.items())
        if inv:
            ninv += 1
            y = Fraction(1)
            if sy[("inf", 1)] == -1:
                y = -y
            for pl, s in sy.items():
                if pl[0] == "sp" and pl[1] % 8 == 7 and pl[2] < pl[1] - pl[2] and s == -1:
                    y *= pl[1]
            allpl = fplus_places([x, FP(y)])
            sx = dict(symbols(x, allpl))
            sy2 = dict(symbols(FP(y), allpl))
            assert sx == sy2
        # sigma-equivariance of the symbol: (sigma x, -1)_{sigma v} = (x, -1)_v
        sx = dict(symbols(x.sig(), [sigma_place(p) for p in sy]))
        assert all(sx[sigma_place(p)] == s for p, s in sy.items())
    out("Prop 1 (3): %d random x in F+: product formula holds (dyadic symbol by norm compatibility); "
        "%d sigma-invariant symbol vectors, each equal to that of res(y), y = +-prod{p = 7 mod 8}: True" % (nprod, ninv))


def round_sqrt(n):
    if n < 0:
        return -1
    r = int(flint.fmpz(n).isqrt())
    return r

# ---------------------------------------------------------------- Part 4: cup forms and discriminants
def zH0(G, key):
    if key in ("e", "Qi"):
        return [[Z8.q(x) for x in r] for r in CART]
    return mat_id(4, FieldQ8)


def zmats(G, key, T):
    ops = group_ops(G, key)[0]
    return [ops.zmat(x) for x in T]


def transport_check(res, gs, H0, i):
    """Hurwitz move sigma_i: (g_i, g_{i+1}) -> (g_i g_{i+1} g_i^-1, g_i); cocycles transported by
    v'_i = g_i v_{i+1} + (1 - g_i) v_i, v'_{i+1} = v_i.  Checks that the Gram matrix is unchanged."""
    F = FieldQ8
    gi, gj = gs[i], gs[i + 1]
    gi_inv = mat_inv_unitary(gi, H0)
    g2 = list(gs)
    g2[i] = mat_mul(mat_mul(gi, gj, F), gi_inv, F)
    g2[i + 1] = gi
    res2 = h1par(g2, H0, F, check=False)
    Id = mat_id(len(H0), F)
    newv = []
    for v in res["Vb"]:
        w = [list(x) for x in v]
        w[i] = [a + b for a, b in zip(mat_vec(gi, v[i + 1], F), mat_vec(mat_sub(Id, gi), v[i], F))]
        w[i + 1] = list(v[i])
        newv.append(w)
    # transported vectors are cocycles of the new tuple
    for w in newv:
        c = res2["cvals"](w)
        tot = [ZERO] * len(H0)
        for k in range(len(g2)):
            tot = [a + b for a, b in zip(tot, mat_vec(res2["Q"][k], c[k], F))]
        assert all(x.is_zero() for x in tot)
    G2 = [[res2["S"](a, b) for b in newv] for a in newv]
    assert all(G2[a][b] == res["G"][a][b] for a in range(len(newv)) for b in range(len(newv)))
    return True


def mat_inv_unitary(g, H0):
    # g^-1 = H0^-1 g^* H0
    F = FieldQ8
    H0i = mat_inverse(H0)
    return mat_mul(mat_mul(H0i, conj_T(g), F), H0, F)


def mat_inverse(M):
    F = FieldQ8
    n = len(M)
    aug = [list(M[i]) + [ONE if j == i else ZERO for j in range(n)] for i in range(n)]
    R, piv = rref(aug, F)
    assert piv == list(range(n))
    return [r[n:] for r in R]


def part4(G, configs, vconf, witnesses):
    section("Part 4. H^1_par, cup form, Hermitian form iS, signatures, det, factorisation, local symbols")
    out("convention: S = cup form on H^1_par(P^1 - N pts, U) built from H0; h = i*S; delta_F = (-1)^3 det(iS) = det S;")
    out("symbols are (delta_F, -1)_v of F = F+(i) over F+ at every place v of F+ where delta_F is not a unit, at iota1, iota2, (sqrt2)")
    allc = configs + vconf
    rng = random.Random(4242)
    summary = []
    for ci, cf in enumerate(allc):
        key = cf["grp"]
        H0 = zH0(G, key)
        out("[%d] %s" % (ci, cf["label"]))
        for wi, T in enumerate(witnesses[ci]):
            t0 = time.time()
            gs = zmats(G, key, T)
            for g in gs:   # H0-unitarity
                assert mat_eq(mat_mul(mat_mul(conj_T(g), H0, FieldQ8), g, FieldQ8), H0)
            res = h1par(gs, H0, FieldQ8, check=(wi == 0))
            assert res["h"] == 6
            Gm = res["G"]
            Hm = [[I_ * x for x in r] for r in Gm]
            sig = signature_F(Hm)
            assert sig == [(3, 3, 0), (3, 3, 0)], sig
            dG = det(Gm, FieldQ8)
            assert dG.in_Fplus()
            x, y = dG.to_Fplus()
            dF = FP(x, y)
            fac = factor_fplus(dF)[0]
            sy = symbols(dF)
            bad = [pl_str(pl) for pl, s in sy if s == -1]
            sdict = dict(sy)
            siginv = all(sdict.get(sigma_place(pl), 1) == s for pl, s in sy)
            # epsilon = sqrt-2 instead of i: delta = 8 det S, same class
            sy8 = symbols(FP(8) * dF)
            assert all(s == 1 for _, s in sy8) == (not bad)
            line = "  %s #%d.%d: dim=6, sig(iS)=(3,3)@iota1,(3,3)@iota2, det S = %s = %s" % (cf["name"], ci, wi + 1, dF, fac)
            if key != "Qi":
                line += "; F/F+ symbols -1 at: %s; sigma-invariant: %s" % (",".join(bad) if bad else "none", siginv)
            extra = ""
            if key == "GF":
                assert all(e.in_K() for r in Gm for e in r)
                dK = 8 * dG.rat()
                extra = "; over K: delta_K = -det(sqrt-2*S) = %s, S_K(delta_K) = %s" % (dK, S_K(dK))
                assert S_K(dK) == []
                cf.setdefault("deltas", []).append(dK)
            if key == "Qi":
                assert all(e.in_Qi() for r in Gm for e in r)
                dQ = dG.rat()
                sq = S_Qi(dQ)
                extra = "; over Q(i): delta = -det(i*S) = %s, S(delta) = %s" % (dQ, sq)
                cf.setdefault("deltas", []).append((dQ, sq))
            if key in ("d", "e", "f"):
                assert not bad and siginv   # Theorem 4 on this tuple
            if wi == 0:
                pos = rng.randrange(len(gs) - 1)
                transport_check(res, gs, H0, pos)
                extra += "; checks: S on coboundaries = 0, preimage-independent, skew-Hermitian, Hurwitz-move isometry"
            out(line + extra)
            summary.append((cf, wi, dF, bad))
            log("  %s #%d.%d %.1fs" % (cf["name"], ci, wi + 1, time.time() - t0))
    sup = set()
    for cf, wi, dF, bad in summary:
        if cf["grp"] in ("d", "e", "f"):
            for pl in fplus_places([dF])[3:]:
                if val_fplus(dF, pl):
                    sup.add(pl_str(pl))
    out("odd places in the support of det S over the 42 Table-1 witnesses: %s" % ", ".join(sorted(sup)))
    # validation summaries
    v2 = [(cf, cf["deltas"]) for cf in vconf if cf["name"] == "V2"]
    non = [cf for cf, dl in v2 if all(sq == [2, 3] for _, sq in dl)]
    spl = [cf for cf, dl in v2 if all(sq == [] for _, sq in dl)]
    assert len(non) + len(spl) == len(v2) == 10
    out("V2 (Q(i), W(E8).mu4, i-involution + order-12 rank-8 point + R^10): %d balanced classes; nonsplit (S = {2,3}) on both"
        " witnesses: %s; the other %d split on both witnesses" % (len(v2), "; ".join(class_label(G, "Qi", cf["specials"][1]) for cf in non), len(spl)))
    want = sorted([sorted(Fraction(x) for x in ("1/6", "1/4", "1/4", "1/3", "7/12", "2/3", "5/6", "11/12")),
                   sorted(Fraction(x) for x in ("1/12", "1/6", "1/3", "5/12", "2/3", "3/4", "3/4", "5/6"))])
    got = sorted([G["Qi"]["classes"][cf["specials"][1]]["spec"] for cf in non])
    assert got == want and all(G["Qi"]["classes"][cf["specials"][1]]["cent"] == 288 for cf in non)
    v3 = [cf for cf in vconf if cf["name"] == "V3"]
    assert len(v3) == 4 and all(sq == [] for cf in v3 for _, sq in cf["deltas"])
    out("V3 (order 4 or 8): %d balanced classes, all %d witnesses split" % (len(v3), 2 * len(v3)))
    v1 = [cf for cf in vconf if cf["name"] == "V1-G_F"][0]
    out("V1 (G_F over K): delta_K = %s on the two witnesses: split" % ", ".join(str(d) for d in v1["deltas"]))
    return summary

# ---------------------------------------------------------------- Part 5: Proposition 3 modulo a prime L | l = 7 mod 8
def reduce_mat(M, Fld, omega):
    E = Fld.E
    pw = [E(1), omega, omega * omega, omega * omega * omega]
    out_ = []
    for r in M:
        row = []
        for x in r:
            assert x.d % Fld.E.p != 0
            v = E(0)
            for k in range(4):
                if x.a[k]:
                    v = v + E(x.a[k]) * pw[k]
            row.append(v * E(x.d).inv())
        out_.append(row)
    return out_


def part5(G, configs, vconf, witnesses, summary):
    section("Part 5. Proposition 3 tested directly: reduction modulo a prime L of F above l = 7 mod 8 (and a control at 3)")
    allc = configs + vconf
    lines = []
    for l in (7, 23):
        Fld = make_FF2(l)
        E = Fld.E
        roots8 = []
        for a in range(l):
            for b in range(l):
                x = E(a, b)
                if not x.is_zero() and (x ** 4) == E(-1):
                    roots8.append(x)
        assert len(roots8) == 4
        w0 = roots8[0]
        for prime_no, om in enumerate((w0, w0 ** 3)):
            assert om.conj() == om ** 7      # Frobenius = complex conjugation on the c-stable prime
            ok = 0
            for ci, cf in enumerate(allc):
                if cf["grp"] == "Qi":
                    continue
                T = witnesses[ci][0]
                key = cf["grp"]
                gs = zmats(G, key, T)
                H0 = zH0(G, key)
                gl = [reduce_mat(g, Fld, om) for g in gs]
                H0l = reduce_mat(H0, Fld, om)
                assert not det(H0l, Fld).is_zero()
                for g, g0 in zip(gl, gs):   # ranks r_i preserved (Prop 3 step 1)
                    Id = mat_id(len(H0), Fld)
                    Id0 = mat_id(len(H0), FieldQ8)
                    assert rank(mat_sub(Id, g), Fld) == rank(mat_sub(Id0, g0), FieldQ8)
                res = h1par(gl, H0l, Fld, check=True)     # asserts: no invariants mod L
                assert res["h"] == 6
                dl = det(res["G"], Fld)
                assert not dl.is_zero()
                ok += 1
            lines.append("l = %d, prime #%d (zeta8 -> %s): %d tuples (first witness of each of the 21 configurations and V1):"
                         " ranks r_i preserved, no invariants mod L, dim H^1_par(k^u) = 6, cup form nondegenerate over k = F_%d^2"
                         % (l, prime_no + 1, "omega" if prime_no == 0 else "omega^3", ok, l))
    for s in lines:
        out(s)
    # parity at primes above l = 7 mod 8 in the characteristic-0 determinants (all 42 + V1 witnesses)
    odd = []
    seen7 = []
    for cf, wi, dF, bad in summary:
        if cf["grp"] == "Qi":
            continue
        for pl in fplus_places([dF]):
            if pl[0] == "sp" and pl[1] % 8 == 7:
                v = val_fplus(dF, pl)
                if v:
                    seen7.append((cf["name"], wi + 1, pl_str(pl), v))
                if v % 2:
                    odd.append(pl)
    assert not odd
    out("characteristic-0 det S of all 44 tuples: valuations at places above l = 7 mod 8 are even; nonzero ones: %s"
        % (seen7 if seen7 else "none"))
    # control: V2 nonsplit data at the inert prime 3 of Q(i), where hypothesis (a) fails (local order 12)
    Fld = make_FF2(3)
    E = Fld.E
    ii = E(0, 1)
    assert ii * ii == E(-1)
    # embedding of Q(i): i -> ii ; entries of W(E8).mu4 tuples lie in Z[i]
    for ci, cf in enumerate(allc):
        if cf["grp"] != "Qi" or cf["name"] != "V2":
            continue
        dlt = cf["deltas"]
        if not any(sq for _, sq in dlt):
            continue
        T = witnesses[ci][0]
        gs = zmats(G, "Qi", T)
        omega_dummy = None
        gl = []
        for g in gs:
            gl.append([[E(x.a[0], x.a[2]) * E(x.d).inv() for x in r] for r in g])
        H0l = [[E(x.a[0]) for x in r] for r in zH0(G, "Qi")]
        Id = mat_id(8, Fld)
        Id0 = mat_id(8, FieldQ8)
        rk_ok = all(rank(mat_sub(Id, a), Fld) == rank(mat_sub(Id0, b), FieldQ8) for a, b in zip(gl, gs))
        res = h1par(gl, H0l, Fld, check=False, allow_inv=True)
        dl = det(res["G"], Fld) if res["h"] else None
        out("control %s: mod 3 (inert in Q(i), divides the local order 12): ranks r_i preserved: %s; "
            "dim H^1_par(F_9^8) = %d (not 6: the base change of Prop. 3 fails); cup form on it %s; delta = %s has odd v_3"
            % (cf["label"], rk_ok, res["h"], "degenerate" if (dl is None or dl.is_zero()) else "nondegenerate",
               dlt[0][0]))
        assert vp(dlt[0][0].numerator * dlt[0][0].denominator, 3) % 2 == 1
        assert not rk_ok and res["h"] != 6
        cf["ctrl"] = (rk_ok, res["h"], dl is None or dl.is_zero())


# ---------------------------------------------------------------- Part 6: the note's 42-row table, internal consistency
NOTE_TABLE = [
    ("d-I#0.1", (5, Fraction(7, 2)), 3, -1, []), ("d-I#0.2", (Fraction(3, 2), 1), 2, -2, []),
    ("#1.1", (Fraction(1, 2), 0), 0, -2, []), ("#1.2", (Fraction(1, 8), 0), 0, -6, []),
    ("#2.1", (Fraction(1, 4), Fraction(1, 8)), 1, -5, []), ("#2.2", (Fraction(1, 18), 0), 0, -2, [((3,), -2)]),
    ("#3.1", (Fraction(7, 8), Fraction(1, 2)), 2, -6, [((17, 11), 1)]), ("#3.2", (Fraction(1, 32), 0), 0, -10, []),
    ("#4.1", (Fraction(1, 4), 0), 0, -4, []), ("#4.2", (Fraction(1, 2), 0), 0, -2, []),
    ("#5.1", (1, Fraction(-1, 2)), -1, -1, []), ("#5.2", (Fraction(1, 4), Fraction(-1, 8)), -1, -5, []),
    ("#6.1", (2, -1), -1, 1, []), ("#6.2", (2, -1), -1, 1, []),
    ("#7.1", (3, -2), -2, 0, []), ("#7.2", (Fraction(1, 2), Fraction(-1, 4)), -1, -3, []),
    ("#8.1", (Fraction(1, 16), 0), 0, -8, []), ("#8.2", (Fraction(3, 8), Fraction(-1, 4)), -2, -6, []),
    ("#9.1", (9, 0), 0, 0, [((3,), 2)]), ("#9.2", (1, 0), 0, 0, []),
    ("#10.1", (1, Fraction(-2, 3)), -2, 0, [((3,), -1)]), ("#10.2", (3, Fraction(-3, 2)), -1, -1, [((3,), 1)]),
    ("#11.1", (1, 0), 0, 0, []), ("#11.2", (6, -4), -2, 2, []),
    ("#12.1", (1, Fraction(1, 2)), 1, -1, []), ("#12.2", (Fraction(23, 2), -7), -2, -2, [((137, 31), 1)]),
    ("#13.1", (12, 8), 2, 4, []), ("#13.2", (1, Fraction(1, 2)), 1, -1, []),
    ("#14.1", (2, 0), 0, 2, []), ("#14.2", (5, Fraction(-7, 2)), -3, -1, []),
    ("#15.1", (1, Fraction(1, 2)), 1, -1, []), ("#15.2", (Fraction(1, 4), 0), 0, -4, []),
    ("#16.1", (34, -24), -4, 2, []), ("#16.2", (2, 0), 0, 2, []),
    ("#17.1", (12, 8), 2, 4, []), ("#17.2", (3, Fraction(1, 2)), 1, -1, [((17, 11), 1)]),
    ("#18.1", (Fraction(6, 5), Fraction(4, 5)), 2, 2, [((5,), -1)]), ("#18.2", (13, Fraction(-13, 2)), -1, -1, [((13,), 1)]),
    ("#19.1", (2, 0), 0, 2, []), ("#19.2", (27, -18), -2, 0, [((3,), 2)]),
    ("#20.1", (Fraction(1, 2), Fraction(-1, 4)), -1, -3, []), ("#20.2", (Fraction(5, 2), Fraction(7, 4)), 3, -3, []),
]


def part6():
    section("Part 6. The note's Section 6.3 table (42 printed values): exact consistency of the printed factorisations")
    assert len(NOTE_TABLE) == 42
    support = set()
    for name, (x, y), k, e, fac in NOTE_TABLE:
        val = FP(x, y)
        prod = (EPS ** k) * (SQ2P ** e)
        for pr, n in fac:
            pi = FP(pr[0]) if len(pr) == 1 else split_gen(pr[0], pr[1])
            prod = prod * (pi ** n)
        assert prod == val, name
        assert all(s == 1 for _, s in symbols(val)), name
        for pl in fplus_places([val])[3:]:
            if val_fplus(val, pl):
                support.add(pl_str(pl))
    out("42/42 printed values equal their printed factorisation (eps = 1+sqrt2, p17 = (5-2sqrt2) [sqrt2 = 11 mod 17],"
        " p137 = (13+4sqrt2) [sqrt2 = 31 mod 137]) and have trivial class in F+^x/N(F^x)")
    out("odd primes in the support of the printed values: %s" % ", ".join(sorted(support)))
    # V1 value printed by the note
    out("note's V1 value delta_K = 8/3: S_K = %s (split)" % S_K(Fraction(8, 3)))
    assert S_K(Fraction(8, 3)) == []


# ---------------------------------------------------------------- Part 7: Section 8 counting (reading of the undefined b)
def part7():
    section("Part 7. Section 8 counting: first degree n of B'->B with a point of type (q, 1^{n-q})")
    out("reading: b = number of branch values of B'->B (not defined in the packet); constraints N_B >= 11, "
        "N_B <= b + N'/2 (CLAIMED input), Riemann-Hurwitz sum_p (n - #fibre) = 2n - 2")
    res = {}
    rng = random.Random(8)
    for Np in (11, 12):
        for q in (5, 7):
            bmin = -(-(2 * 11 - Np) // 2)   # ceil(11 - N'/2)
            n = q
            while not ((q - 1) + (bmin - 1) <= 2 * n - 2):
                n += 1
            # explicit transitive genus-0 tuple: one q-cycle, (2n-2-(q-1)) transpositions, product 1
            k = 2 * n - 2 - (q - 1)
            cyc = tuple(list(range(1, q)) + [0] + list(range(q, n)))
            found = None
            for _ in range(20000):
                ts = []
                prod = cyc
                for _ in range(k - 1):
                    a, b2 = rng.sample(range(n), 2)
                    t = list(range(n))
                    t[a], t[b2] = b2, a
                    t = tuple(t)
                    ts.append(t)
                    prod = tuple(prod[t[x]] for x in range(n))
                inv = [0] * n
                for i2, x in enumerate(prod):
                    inv[x] = i2
                last = tuple(inv)
                moved = [x for x in range(n) if last[x] != x]
                if len(moved) != 2:
                    continue
                tup = [cyc] + ts + [last]
                seen = {0}
                st = [0]
                while st:
                    x = st.pop()
                    for p in tup:
                        if p[x] not in seen:
                            seen.add(p[x])
                            st.append(p[x])
                if len(seen) == n:
                    found = tup
                    break
            assert found is not None
            b = 1 + k   # q-cycle value + k transposition values (distinct points)
            assert b >= bmin and b + Fraction(Np, 2) >= 11
            res[(Np, q)] = n
            out("N' = %d, q = %d: minimal degree n = %d (b_min = %d); explicit transitive tuple: one %d-cycle and %d"
                " transpositions in S_%d with product 1 (genus 0 by Riemann-Hurwitz)" % (Np, q, n, bmin, q, k, n))
    assert res == {(11, 5): 6, (11, 7): 7, (12, 5): 5, (12, 7): 7}



# ---------------------------------------------------------------- main
def main():
    out("AY-2 independent reimplementation for the AX-2 note (packet 2); exact arithmetic; seeded")
    part0()
    log("part 0 done")
    part1()
    log("part 1 done")
    G = part2()
    log("part 2 done")
    configs, vconf = part3(G)
    witnesses = part3b(G, configs, vconf)
    log("part 3 done")
    summary = part4(G, configs, vconf, witnesses)
    log("part 4 done")
    part5(G, configs, vconf, witnesses, summary)
    log("part 5 done")
    part6()
    part7()
    log("parts 6-7 done")
    section("Summary")
    n_tab = sum(1 for cf, wi, dF, bad in summary if cf["grp"] in ("d", "e", "f"))
    assert n_tab == 42 and all(not bad for cf, wi, dF, bad in summary if cf["grp"] in ("d", "e", "f"))
    out("Theorem 4 consistency: [delta_F] = 1 in F+^x/N(F^x) for all %d witnesses of the 21 Table-1 configurations "
        "(signature (3,3) at both real places, no place with symbol -1)" % n_tab)
    out("Proposition 1, Proposition 3 (mod-L test, l = 7, 23), V1, V2, V3, the note's printed table and the Section 8 "
        "counting reproduced as stated above")
    out("ALL ASSERTIONS PASSED")
    log("total wall time %.1fs" % (time.time() - T0))


if __name__ == "__main__":
    main()
