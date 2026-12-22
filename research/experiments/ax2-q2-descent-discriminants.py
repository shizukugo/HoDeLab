#!/usr/bin/env python3
"""AX-2: discriminant classes of the rStation 115 descent configurations over K = Q(sqrt-2).

Groups (rStation 115 v1, Thm 3 (d)-(f), Table 1; classes identified by spectrum and coset, never by GAP number):
  (d) G'' = G31.mu8   (order 92160),      U = reflection representation of G31 (dim 4) twisted by mu8.
  (e) G'' = W(E8).mu8 (order 2786918400), U = reflection representation of W(E8) (dim 8) twisted by mu8.
  (f) G'' = M.mu4     (order 4608),       M = <W(F4), phi/sqrt2>, U of dim 4.
  F = Q(zeta8) = Q(chi_U), F+ = Q(sqrt2), K = Q(sqrt-2).
Validation:
  (V1) G_F = <W(F4), i phi/sqrt2> (order 2304, character field K): rStation 75 v2 Thm C claims every balanced
       family is split.
  (V2) W(E8).mu4 over Q(i): data (i-type involution, i-type order-12 point of rank 8, 10 reflections).

What is computed (exact):
  PART 0  The fields: Q(zeta8) arithmetic, embeddings, the quadratic subfields; the restriction map
          res: Q^x/N(K^x) -> F+^x/N(F^x): local symbols of res(q) for small primes q, explicit norm certificates.
  PART 1  GAP census of each group (orders, classes, spectra, centralizer orders); the target classes of Table 1.
  PART 2  Witness tuples, built in Python from the census representatives (seeded random conjugates, reflection
          factorization of the remainder, seeded braid scramble); GAP checks generation of the whole group.
          Python checks product one, the class multiset (spectrum + coset + centralizer order from GAP), and the
          Chevalley-Weil balance h^{1,0}(U^t) = 3 for every t in (Z/24)^x.
  PART 3  For every witness: H^1_par(P^1 - pts, U) over F (dim 6) by the cocycle model, the cup form S
          (skew-Hermitian; zero on coboundaries; independent of the preimages), h = i S and h = sqrt(-2) S,
          signatures at both real places of F+, delta_F := (-1)^3 det h in F+, its prime factorization in Z[sqrt2],
          the local symbols (delta_F, -1)_v of F/F+ at every place (dyadic place both by the product formula and
          directly through the norm to Q_2), sigma-invariance (= membership in the image of res), the allowed
          delta_K.  Braid invariance of the class is checked on one braid-moved copy of the first witness of
          every configuration.
  PART 4  Validation (V1), (V2) with the same pipeline over K = Q(sqrt-2), resp. Q(i).

Run (from the repository root; GAP path overridable by the environment variable GAP):
    python3 research/experiments/ax2-q2-descent-discriminants.py > research/experiments/ax2-q2-descent-discriminants.out
Dependencies: Python 3.9, python-flint 0.6.0, sympy 1.14 (integer utilities only), GAP 4.14.0.
Exactness: integers, fractions.Fraction, flint fmpz/fmpq matrices, GAP cyclotomics.  Runtimes go to stderr.
Determinism: random.Random with fixed seeds; GAP output is sorted before use; no iteration over unsorted sets.
"""
import os, sys, time, random, subprocess, ast
from fractions import Fraction as Fr
import flint
import sympy

T0 = time.monotonic_ns()
def stamp(label): print('[%s: %d ms]' % (label, (time.monotonic_ns() - T0) // 1000000), file=sys.stderr, flush=True)
GAP = os.environ.get('GAP', os.path.expanduser('~/opt/gap-4.14.0/gap'))
def section(t):
    print(); print('=' * 110); print(t); print('=' * 110)

# ============================================================================================ Q(zeta8) arithmetic
# x = (a0, a1, a2, a3) means a0 + a1 z + a2 z^2 + a3 z^3, z = zeta8, z^4 = -1.
# sqrt2 = z - z^3, i = z^2, sqrt-2 = z + z^3.  Complex conjugation = Galois element z -> z^7.
# sigma (generator of Gal(F/K)): z -> z^3 (sigma sqrt2 = -sqrt2, sigma i = -i, sigma sqrt-2 = sqrt-2).
def q8(a=0, b=0, c=0, d=0): return (Fr(a), Fr(b), Fr(c), Fr(d))
Z0 = q8(); E1 = q8(1)
ZETA = q8(0, 1); IM = q8(0, 0, 1); SQ2 = q8(0, 1, 0, -1); SQM2 = q8(0, 1, 0, 1)
def nz(x): return x[0] != 0 or x[1] != 0 or x[2] != 0 or x[3] != 0
def add(x, y): return (x[0] + y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3])
def sub(x, y): return (x[0] - y[0], x[1] - y[1], x[2] - y[2], x[3] - y[3])
def neg(x): return (-x[0], -x[1], -x[2], -x[3])
def mul(x, y):
    a0, a1, a2, a3 = x; b0, b1, b2, b3 = y
    return (a0*b0 - a1*b3 - a2*b2 - a3*b1, a0*b1 + a1*b0 - a2*b3 - a3*b2,
            a0*b2 + a1*b1 + a2*b0 - a3*b3, a0*b3 + a1*b2 + a2*b1 + a3*b0)
def smul(c, x): return (c * x[0], c * x[1], c * x[2], c * x[3])
def gal(x, k):
    out = [Fr(0)] * 4
    for j in range(4):
        if x[j]:
            m = (j * k) % 8
            if m < 4: out[m] += x[j]
            else: out[m - 4] -= x[j]
    return tuple(out)
def conj(x): return gal(x, 7)
def inv(x):
    y = mul(gal(x, 3), mul(gal(x, 5), gal(x, 7))); n = mul(x, y)
    assert n[1] == 0 and n[2] == 0 and n[3] == 0 and n[0] != 0
    return smul(1 / n[0], y)
def zpow(s):
    s %= 8
    return q8(*[1 if j == s else 0 for j in range(4)]) if s < 4 else q8(*[-1 if j == s - 4 else 0 for j in range(4)])
def isreal(x): return x[2] == 0 and x[3] == -x[1]
def re2(x):
    assert isreal(x), x
    return (x[0], x[1])                                             # a + b sqrt2
def sgn2(a, b):
    """exact sign of a + b sqrt2 (a, b rational)"""
    if a == 0 and b == 0: return 0
    if a * a > 2 * b * b: return 1 if a > 0 else -1
    return 1 if b > 0 else -1
def signs(x):
    a, b = re2(x)
    return (sgn2(a, b), sgn2(a, -b))                                 # at iota1 (sqrt2 > 0), iota2 (sqrt2 < 0)
def fstr(x):
    names = ['', 'z', 'z^2', 'z^3']; out = []
    for c, nm in zip(x, names):
        if c == 0: continue
        if nm == '': out.append(str(c))
        elif c == 1: out.append(nm)
        elif c == -1: out.append('-' + nm)
        else: out.append('%s*%s' % (c, nm))
    return '+'.join(out).replace('+-', '-') if out else '0'
def r2str(a, b):
    if b == 0: return str(a)
    if a == 0: return '%s*sqrt2' % b
    return '%s%s%s*sqrt2' % (a, '+' if b > 0 else '-', abs(b))

# ---------------------------------------------------------------------------------------- linear algebra over F
def eye(n): return [[E1 if i == j else Z0 for j in range(n)] for i in range(n)]
def mm(A, B):
    Bt = list(zip(*B)); out = []
    for r in A:
        row = []
        for c in Bt:
            s = Z0
            for a, b in zip(r, c):
                if nz(a) and nz(b): s = add(s, mul(a, b))
            row.append(s)
        out.append(row)
    return out
def mv(A, v):
    out = []
    for r in A:
        s = Z0
        for a, b in zip(r, v):
            if nz(a) and nz(b): s = add(s, mul(a, b))
        out.append(s)
    return out
def dot(x, y):
    s = Z0
    for a, b in zip(x, y):
        if nz(a) and nz(b): s = add(s, mul(a, b))
    return s
def vadd(u, v): return [add(a, b) for a, b in zip(u, v)]
def vsub(u, v): return [sub(a, b) for a, b in zip(u, v)]
def vsc(c, v): return [mul(c, a) for a in v]
def msub(A, B): return [[sub(a, b) for a, b in zip(r, s)] for r, s in zip(A, B)]
def msc(c, A): return [[mul(c, a) for a in r] for r in A]
def ctr(A): return [[conj(A[j][i]) for j in range(len(A))] for i in range(len(A[0]))]
def mgal(A, k): return [[gal(a, k) for a in r] for r in A]
def mkey(A): return tuple(tuple(r) for r in A)
def rref(M):
    M = [list(r) for r in M]; rows = len(M); cols = len(M[0]) if rows else 0; r = 0; piv = []
    for c in range(cols):
        p = None
        for i in range(r, rows):
            if nz(M[i][c]): p = i; break
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        iv = inv(M[r][c]); M[r] = [mul(iv, x) if nz(x) else x for x in M[r]]
        for i in range(rows):
            if i != r and nz(M[i][c]):
                f = M[i][c]; Mr = M[r]
                M[i] = [sub(a, mul(f, b)) if nz(b) else a for a, b in zip(M[i], Mr)]
        piv.append(c); r += 1
        if r == rows: break
    return M[:r], piv
def rank(M): return len(rref(M)[1]) if M else 0
def kernel(M):
    R, piv = rref(M); cols = len(M[0]); out = []
    for f in range(cols):
        if f in piv: continue
        v = [Z0] * cols; v[f] = E1
        for i, p in enumerate(piv): v[p] = neg(R[i][f])
        out.append(v)
    return out
def det(M):
    M = [list(r) for r in M]; n = len(M); d = E1
    for c in range(n):
        p = None
        for i in range(c, n):
            if nz(M[i][c]): p = i; break
        if p is None: return Z0
        if p != c: M[c], M[p] = M[p], M[c]; d = neg(d)
        d = mul(d, M[c][c]); iv = inv(M[c][c])
        for i in range(c + 1, n):
            if nz(M[i][c]):
                f = mul(M[i][c], iv); M[i] = [sub(a, mul(f, b)) for a, b in zip(M[i], M[c])]
    return d
def minv(A):
    n = len(A); I = eye(n); R, piv = rref([list(A[i]) + I[i] for i in range(n)]); assert piv == list(range(n))
    return [r[n:] for r in R]
class Echelon:
    """incremental echelon form: add(v) returns True iff v is independent of the vectors added so far"""
    def __init__(self): self.rows = []                                  # (pivot, normalized row)
    def reduce(self, v):
        v = list(v)
        for p, r in self.rows:
            if nz(v[p]):
                f = v[p]; v = [sub(a, mul(f, b)) if nz(b) else a for a, b in zip(v, r)]
        return v
    def add(self, v):
        v = self.reduce(v)
        for p, x in enumerate(v):
            if nz(x):
                iv = inv(x); self.rows.append((p, [mul(iv, a) for a in v])); return True
        return False
def hdiag(H):
    """congruence diagonalization P^* H P = D of a Hermitian matrix over F; returns the diagonal (elements of F+)"""
    n = len(H); H = [list(r) for r in H]; D = []
    for k in range(n):
        if not nz(H[k][k]):
            j = next((j for j in range(k + 1, n) if nz(H[j][j])), None)
            if j is not None:
                H[k], H[j] = H[j], H[k]
                for r in H: r[k], r[j] = r[j], r[k]
            else:
                j = next((j for j in range(k + 1, n) if nz(H[k][j])), None)
                assert j is not None, 'degenerate Hermitian form'
                c = conj(H[k][j])                                        # e_k -> e_k + c e_j
                for r in H: r[k] = add(r[k], mul(c, r[j]))
                H[k] = [add(a, mul(conj(c), b)) for a, b in zip(H[k], H[j])]
        hk = H[k][k]; assert nz(hk) and isreal(hk); D.append(hk); ivk = inv(hk)
        for i in range(k + 1, n):
            if nz(H[k][i]):
                t = mul(H[k][i], ivk)                                    # e_i -> e_i - t e_k
                for r in H: r[i] = sub(r[i], mul(t, r[k]))
                H[i] = [sub(a, mul(conj(t), b)) for a, b in zip(H[i], H[k])]
        for i in range(k + 1, n): assert not nz(H[k][i]) and not nz(H[i][k])
    return D
def signature(H):
    D = hdiag(H); s = [signs(d) for d in D]
    return ((sum(1 for a, _ in s if a > 0), sum(1 for a, _ in s if a < 0)),
            (sum(1 for _, b in s if b > 0), sum(1 for _, b in s if b < 0)))

# ============================================================================== Q(zeta24) (spectra only)
# y = list of 8 Fractions in the power basis of x = zeta24 modulo Phi24 = x^8 - x^4 + 1.
def c24_red(c):
    c = list(c)
    for k in range(len(c) - 1, 7, -1):
        if c[k]: c[k - 4] += c[k]; c[k - 8] -= c[k]; c[k] = 0
    return (c + [Fr(0)] * 8)[:8]
def c24_mul(a, b):
    c = [Fr(0)] * 15
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: c[i + j] += x * y
    return c24_red(c)
PW24 = [c24_red([Fr(0)] * k + [Fr(1)]) for k in range(24)]
def emb24(x): return [x[0], -x[3], Fr(0), x[1], Fr(0), x[3], x[2], Fr(0)]   # z8 = zeta24^3
def spectrum(g):
    """exact spectrum of a finite-order matrix over F with order dividing 24: sorted [(j/o, mult)] (eigenvalue
    exp(2 pi i j/o)), by the trace formula m_j = (1/o) sum_k tr(g^k) zeta_o^(-jk) evaluated in Q(zeta24)."""
    n = len(g); I = eye(n); P = I; o = None
    for k in range(1, 25):
        P = mm(P, g)
        if mkey(P) == mkey(I): o = k; break
    assert o is not None and 24 % o == 0
    traces = []; P = I
    for k in range(o):
        t = Z0
        for i in range(n): t = add(t, P[i][i])
        traces.append(emb24(t)); P = mm(P, g)
    out = []
    for j in range(o):
        s = [Fr(0)] * 8
        for k in range(o):
            e = (-j * k * (24 // o)) % 24
            s = [a + b for a, b in zip(s, c24_mul(traces[k], PW24[e]))]
        assert all(x == 0 for x in s[1:]) and s[0] % o == 0
        m = int(s[0] / o)
        if m: out.append((Fr(j, o), m))
    assert sum(m for _, m in out) == n
    return out
def spec_from_charpoly(cp_int, s, smod=8):
    """spectrum of zeta_smod^s * w for an integral w with characteristic polynomial cp (list of ints, low degree
    first): factor cp into cyclotomic polynomials with flint, shift the exponents by s/smod."""
    P = flint.fmpz_poly(list(cp_int)); c, fac = P.factor(); assert c == 1
    ex = {}
    for f, e in fac:
        d = f.is_cyclotomic(); assert d
        for j in range(d):
            if sympy.igcd(j, d) == 1:
                a = (Fr(j, d) + Fr(s, smod)) % 1; ex[a] = ex.get(a, 0) + e
    return sorted(ex.items())
def spstr(sp):
    return '(' + ','.join(('%s' % a) + ('_%d' % m if m > 1 else '') for a, m in sp) + ')'
def cw_ok(specs, u):
    """Chevalley-Weil: h^{1,0}(U^t) = -u + sum over points of sum_j m_j {t a_j}; return the list over t in (Z/24)^x"""
    vals = []
    for t in [1, 5, 7, 11, 13, 17, 19, 23]:
        vals.append(-u + sum(m * ((t * a) % 1) for sp in specs for a, m in sp))
    return vals

# =================================================================================== number theory in Q, Q(sqrt2)
def vp(n, p):
    n = abs(n); assert n != 0; k = 0
    while n % p == 0: n //= p; k += 1
    return k
def legendre(a, p): return 1 if pow(a % p, (p - 1) // 2, p) == 1 else -1
def hilbert_int(a, b, p):
    """Hilbert symbol (a, b)_p for nonzero integers a, b and a prime p (p = 0 means the real place)"""
    if p == 0: return -1 if (a < 0 and b < 0) else 1
    al, be = vp(a, p), vp(b, p); u, v = a // p ** al, b // p ** be
    if p != 2:
        e = (p - 1) // 2
        return (-1) ** ((al * be * e) % 2) * legendre(u, p) ** (be % 2) * legendre(v, p) ** (al % 2)
    eps = lambda x: ((x - 1) // 2) % 2
    om = lambda x: ((x * x - 1) // 8) % 2
    return (-1) ** ((eps(u) * eps(v) + al * om(v) + be * om(u)) % 2)
def hilbert(a, b, p):
    a, b = Fr(a), Fr(b)
    return hilbert_int(a.numerator * a.denominator, b.numerator * b.denominator, p)
def qprimes(x):
    x = Fr(x); return sorted(set(sympy.factorint(abs(x.numerator))) | set(sympy.factorint(x.denominator)))
def k_class(x, d):
    """S(x) = {p : (x, -d)_p = -1} (p = 0 is the real place): the class of x in Q^x / N(Q(sqrt-d)^x)"""
    ps = sorted(set(qprimes(x)) | set(qprimes(d)) | {2})
    return [0] * (hilbert(x, -d, 0) == -1) + [p for p in ps if hilbert(x, -d, p) == -1]

# Z[sqrt2]: (a, b) = a + b sqrt2, a, b integers.  Primes: ('r',) = (sqrt2); ('i', p) = (p), p = +-3 mod 8;
# ('s', p, t) = the prime above p = +-1 mod 8 in which sqrt2 = t mod p (0 < t < p); sigma maps t to p - t.
def zs_mul(x, y): return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def zs_norm(x): return x[0] * x[0] - 2 * x[1] * x[1]
def zs_div(x, pi):
    """x / pi if it lies in Z[sqrt2], else None"""
    n = zs_norm(pi); y = zs_mul(x, (pi[0], -pi[1]))
    return (y[0] // n, y[1] // n) if y[0] % n == 0 and y[1] % n == 0 else None
SPLIT_GEN = {}
def split_gens(p):
    if p not in SPLIT_GEN:
        d = 0
        while True:
            d += 1
            for sgn in (1, -1):
                c2 = 2 * d * d + sgn * p
                if c2 > 0:
                    c = sympy.integer_nthroot(c2, 2)
                    if c[1]:
                        c = c[0]; out = {}
                        for pi in ((c, d), (c, -d)):
                            t = (-pi[0] * pow(pi[1], -1, p)) % p; assert (t * t - 2) % p == 0; out[t] = pi
                        SPLIT_GEN[p] = out; break
            if p in SPLIT_GEN: break
    return SPLIT_GEN[p]
def zs_factor(x):
    """factorization of a nonzero x in Z[sqrt2]: (unit (sign, k): x = sign (1+sqrt2)^k prod pi^e, {prime: e})"""
    fac = {}; N = abs(zs_norm(x)); assert N != 0
    for p in sorted(sympy.factorint(N)):
        if p == 2: gens = {('r',): (0, 1)}
        elif p % 8 in (3, 5): gens = {('i', p): (p, 0)}
        else: gens = {('s', p, t): pi for t, pi in sorted(split_gens(p).items())}
        for lab, pi in gens.items():
            while True:
                y = zs_div(x, pi)
                if y is None: break
                x = y; fac[lab] = fac.get(lab, 0) + 1
    assert abs(zs_norm(x)) == 1
    k = 0; eps, epsi = (1, 1), (-1, 1)                                    # 1 + sqrt2 and its inverse sqrt2 - 1
    while x[1] != 0:
        if (x[0] > 0) == (x[1] > 0): x = zs_mul(x, epsi); k += 1
        else: x = zs_mul(x, eps); k -= 1
    assert x[0] in (1, -1)
    return (x[0], k), fac
def plabel(lab):
    if lab[0] == 'r': return '(sqrt2)'
    if lab[0] == 'i': return '(%d)' % lab[1]
    return 'p%d[sqrt2=%d]' % (lab[1], lab[2])
def fplus_analysis(x):
    """x = a + b sqrt2 in F+^x (a, b rational).  Factorization, local symbols (x, -1)_v of F = F+(i) over F+,
    sigma-invariance and the K-classes delta_K with res(delta_K) = [x]."""
    a, b = x; D = sympy.ilcm(a.denominator, b.denominator); A, B = int(a * D), int(b * D)
    unit, fac = zs_factor((A, B))
    for p, e in sorted(sympy.factorint(D).items()):                      # divide by the rational denominator
        if p == 2: fac[('r',)] = fac.get(('r',), 0) - 2 * e
        elif p % 8 in (3, 5): fac[('i', p)] = fac.get(('i', p), 0) - e
        else:
            for t in sorted(split_gens(p)): fac[('s', p, t)] = fac.get(('s', p, t), 0) - e
    fac = {k: v for k, v in fac.items() if v != 0}
    sym = {'inf1': sgn2(a, b), 'inf2': sgn2(a, -b)}
    for lab, e in sorted(fac.items(), key=lambda kv: (kv[0][1] if len(kv[0]) > 1 else 2, kv[0])):
        if lab[0] == 'r': continue
        Np = lab[1] ** 2 if lab[0] == 'i' else lab[1]
        sym[lab] = (-1) ** ((e * (Np - 1) // 2) % 2)
    other = 1
    for k, v in sym.items(): other *= v
    sym['dyadic_pf'] = other                                             # product formula
    nrm = a * a - 2 * b * b                                              # N_{F+/Q}(x)
    sym['dyadic_direct'] = hilbert(nrm, -1, 2)                           # (x,-1)_{F+_2} = (N x, -1)_{Q_2}
    assert sym['dyadic_pf'] == sym['dyadic_direct']
    neg_places = [k for k in ('inf1', 'inf2') if sym[k] == -1] + \
        [plabel(k) for k in sym if isinstance(k, tuple) and sym[k] == -1] + \
        (['dyadic'] if sym['dyadic_direct'] == -1 else [])
    sig_inv = sym['inf1'] == sym['inf2']
    for lab in fac:
        if lab[0] == 's':
            tw = ('s', lab[1], lab[1] - lab[2])
            if sym.get(lab, 1) != sym.get(tw, 1): sig_inv = False
    # allowed delta_K (if in the image): v_p(delta_K) = parity forced at every p = 7 mod 8; free at 2, q = 5 mod 8
    forced = sorted(set(lab[1] for lab in fac if lab[0] == 's' and lab[1] % 8 == 7 and sym[lab] == -1))
    return {'unit': unit, 'fac': fac, 'sym': sym, 'neg': neg_places, 'trivial': not neg_places,
            'sigma_inv': sig_inv, 'forced7': forced}
def facstr(unit, fac):
    sg, k = unit
    s = ('-' if sg < 0 else '') + ('(1+sqrt2)^%d' % k if k else '1')
    for lab, e in sorted(fac.items(), key=lambda kv: (kv[0][1] if len(kv[0]) > 1 else 2, kv[0])):
        s += ' * %s^%d' % (plabel(lab), e)
    return s

# ================================================================================================= GAP helpers
def gq(c):
    c = Fr(c); return str(c.numerator) if c.denominator == 1 else '%d/%d' % (c.numerator, c.denominator)
def gapel(x):
    terms = []
    for j, c in enumerate(x):
        if c != 0: terms.append('(%s)%s' % (gq(c), '' if j == 0 else '*E(8)^%d' % j))
    return '+'.join(terms) if terms else '0'
def gapmat(M): return '[' + ','.join('[' + ','.join(gapel(a) for a in r) + ']' for r in M) + ']'
def gapint(M): return '[' + ','.join('[' + ','.join(str(int(a)) for a in r) + ']' for r in M) + ']'
def run_gap(code, label):
    stamp('GAP ' + label + ' start')
    res = subprocess.run([GAP, '-q', '-o', '8g'], input=code + '\nQUIT;\n', capture_output=True, text=True,
                         timeout=1800)
    stamp('GAP ' + label + ' end')
    lines = [l for l in res.stdout.splitlines() if l.startswith(('ORDER ', 'CLASS ', 'GEN ', 'CHK '))]
    assert lines, res.stdout + res.stderr
    return lines
GAP_PRE = r'''
SetPrintFormattingStatus("*stdout*", false);
c8 := function(x) local c; c := CoeffsCyc(x, 8); return List([1..4], k -> [NumeratorRat(c[k]-c[k+4]), DenominatorRat(c[k]-c[k+4])]); end;
m8 := M -> List(M, row -> List(row, c8));
specq := function(g) local n, o, res, j, m; n := Length(g); o := Order(g); res := [];
  for j in [0..o-1] do m := n - RankMat(g - E(o)^j * IdentityMat(n)); if m > 0 then Add(res, [j, o, m]); fi; od;
  return res; end;
mkperm := function(gens, v) local G, orb, hom; G := Group(gens); orb := Orbit(G, v, OnRight);
  hom := ActionHomomorphism(G, orb, OnRight); return [G, hom, Image(hom), Length(orb)]; end;
census := function(name, gens, v, mode) local X, P, c, g, n;
  X := mkperm(gens, v); P := X[3]; n := Length(gens[1]);
  Print("ORDER ", [name, Size(P), X[4], Length(ConjugacyClasses(P))], "\n");
  for c in ConjugacyClasses(P) do
    if mode = 1 then
      g := PreImagesRepresentative(X[2], Minimum(AsList(c)));
      Print("CLASS ", [name, Size(c), Size(P)/Size(c), Order(g), RankMat(g - IdentityMat(n)), specq(g), m8(g)], "\n");
    else
      g := PreImagesRepresentative(X[2], Representative(c));
      Print("CLASS ", [name, Size(c), Size(P)/Size(c), Order(g), RankMat(g - IdentityMat(n)),
            CoefficientsOfUnivariatePolynomial(CharacteristicPolynomial(g)), 0], "\n");
    fi;
  od;
  return X; end;
'''

# ===================================================================================================== groups
class Mat4:
    """subgroup of GL_4(F) given by unitary matrices (H0 = I); elements are tuples of tuples of q8"""
    def __init__(self, name, gens, coset):
        self.name = name; self.u = 4; self.H0 = eye(4); self.gens = [mkey(g) for g in gens]; self.coset_fn = coset
        self.I = mkey(eye(4))
        for g in self.gens: assert self.mul(g, self.inv(g)) == self.I
    def mul(self, a, b): return mkey(mm(a, b))
    def inv(self, a): return mkey(ctr(a))
    def mat(self, a): return [list(r) for r in a]
    def coset(self, a): return self.coset_fn(a)
    def rk(self, a): return rank(msub(self.mat(a), eye(4)))
    def rand(self, rng, length=24):
        x = self.I
        for _ in range(length): x = self.mul(x, rng.choice(self.gens))
        return x
    def gap(self, a): return gapmat(a)
    def export(self, a): return '[' + ';'.join(','.join(fstr(x) for x in r) for r in a) + ']'

C8 = [[2 if i == j else 0 for j in range(8)] for i in range(8)]
for a_, b_ in [(1, 3), (2, 4), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8)]: C8[a_ - 1][b_ - 1] = C8[b_ - 1][a_ - 1] = -1
CM = flint.fmpz_mat(C8)
SIMPLE = []
for j in range(8):
    S = [[(1 if a == k else 0) - (C8[j][k] if a == j else 0) for k in range(8)] for a in range(8)]
    SIMPLE.append(flint.fmpz_mat(S))
ID8 = flint.fmpz_mat([[1 if i == j else 0 for j in range(8)] for i in range(8)])
CINV = CM.inv(); CINV = flint.fmpz_mat([[int(CINV[i, j]) for j in range(8)] for i in range(8)])
assert CM * CINV == ID8
def e8_roots():
    roots = set(); fr = [tuple(1 if i == j else 0 for i in range(8)) for j in range(8)]; roots.update(fr)
    while fr:
        nx = []
        for v in fr:
            for S in SIMPLE:
                w = S * flint.fmpz_mat([[x] for x in v]); w = tuple(int(w[i, 0]) for i in range(8))
                if w not in roots: roots.add(w); nx.append(w)
        fr = nx
    return sorted(roots)
ROOTS8 = e8_roots()
assert len(ROOTS8) == 240
POS8 = [r for r in ROOTS8 if all(x >= 0 for x in r)]
assert len(POS8) == 120
def refl8(al):
    a = flint.fmpz_mat([[x] for x in al]); return ID8 - a * (a.transpose() * CM)
REFL8 = [refl8(a) for a in POS8]
for S in SIMPLE + REFL8: assert S.transpose() * CM * S == CM and S * S == ID8 and (S - ID8).rank() == 1

class E8mu:
    """W(E8).mu_smod with smod in {8, 4}: elements (s, w), meaning zeta8^s w (s mod 8), normalized to 0 <= s < 4
    (zeta8^4 w = -w).  For smod = 4 only even s occur (W(E8).mu4 over Q(i))."""
    def __init__(self, name, smod):
        self.name = name; self.u = 8; self.smod = smod
        self.H0 = [[q8(C8[i][j]) for j in range(8)] for i in range(8)]
        self.I = (0, ID8); self.gens = [(0, S) for S in SIMPLE] + [(8 // smod, ID8)]
    def norm(self, s, w):
        s %= 8
        return (s, w) if s < 4 else (s - 4, -w)
    def key(self, a): return (a[0], tuple(int(x) for x in a[1].entries()))
    def mul(self, a, b): return self.norm(a[0] + b[0], a[1] * b[1])
    def inv(self, a): return self.norm(-a[0], CINV * a[1].transpose() * CM)
    def eq(self, a, b): return a[0] == b[0] and a[1] == b[1]
    def mat(self, a):
        z = zpow(a[0]); return [[smul(int(a[1][i, j]), z) for j in range(8)] for i in range(8)]
    def coset(self, a): return a[0]
    def rk(self, a):
        return (a[1] - ID8).rank() if a[0] == 0 else 8 - self.mult_one(a)
    def mult_one(self, a): return dict(self.spec(a)).get(Fr(0), 0)
    def spec(self, a):
        cp = a[1].charpoly(); return spec_from_charpoly([int(c) for c in cp.coeffs()], a[0])
    def rand(self, rng, length=60):
        w = ID8
        for _ in range(length): w = w * SIMPLE[rng.randrange(8)]
        return (0, w)
    def gap(self, a): return 'E(8)^%d*%s' % (a[0], gapint([[a[1][i, j] for j in range(8)] for i in range(8)]))
    def word(self, w):
        """reduced word for w in W(E8) in the simple reflections 1..8 (w = s_{j1} ... s_{jm})"""
        L = []; x = w
        while x != ID8:
            for j in range(8):
                if all(int(x[i, j]) <= 0 for i in range(8)): x = x * SIMPLE[j]; L.append(j + 1); break
            else: raise AssertionError
        word = L[::-1]; y = ID8
        for j in word: y = y * SIMPLE[j - 1]
        assert y == w
        return word
    def export(self, a): return 'z8^%d*w[%s]' % (a[0], ''.join(str(j) for j in self.word(a[1])))

# ---------------------------------------------------------------------------------------------------- G31
def refl_herm(a):
    """unitary reflection with root a (column vector over F), standard Hermitian form"""
    n = len(a); aa = Z0
    for x in a: aa = add(aa, mul(conj(x), x))
    c = smul(2, inv(aa))
    return [[sub(E1 if i == j else Z0, mul(c, mul(a[i], conj(a[j])))) for j in range(n)] for i in range(n)]
def i_pow(k): return zpow(2 * k)
LINES31 = []
for j in range(4):
    v = [Z0] * 4; v[j] = E1; LINES31.append(v)
for j in range(4):
    for l in range(j + 1, 4):
        for k in range(4):
            v = [Z0] * 4; v[j] = E1; v[l] = i_pow(k); LINES31.append(v)
for a_ in range(4):
    for b_ in range(4):
        for c_ in range(4):
            if (a_ + b_ + c_) % 2 == 0: LINES31.append([E1, i_pow(a_), i_pow(b_), i_pow(c_)])
assert len(LINES31) == 60
REFL31 = [mkey(refl_herm(v)) for v in LINES31]
assert len(set(REFL31)) == 60
def coset_d(a):
    sup = set(j for r in a for x in r for j in range(4) if x[j] != 0)
    if sup <= {0, 2}: return 'G31'
    assert sup <= {1, 3}; return 'z8.G31'
GD = Mat4('d', [list(map(list, r)) for r in REFL31] + [msc(ZETA, eye(4))], coset_d)
GD.refls = REFL31

# ---------------------------------------------------------------------------------------------------- F4 groups
def vrat(v): return [q8(x) for x in v]
F4SIMPLE_ROOTS = [[0, 1, -1, 0], [0, 0, 1, -1], [0, 0, 0, 1], [Fr(1, 2), Fr(-1, 2), Fr(-1, 2), Fr(-1, 2)]]
F4S = [mkey(refl_herm(vrat(a))) for a in F4SIMPLE_ROOTS]
def f4_roots():
    roots = set(tuple(Fr(x) for x in a) for a in F4SIMPLE_ROOTS); fr = sorted(roots)
    while fr:
        nx = []
        for v in fr:
            for S in F4S:
                w = tuple(re2(x)[0] for x in mv(S, vrat(v)))
                if w not in roots: roots.add(w); nx.append(w)
        fr = sorted(nx)
    return sorted(roots)
ROOTSF4 = f4_roots(); assert len(ROOTSF4) == 48
REFLF4 = sorted(set(mkey(refl_herm(vrat(a))) for a in ROOTSF4))
assert len(REFLF4) == 24
HALF_SQ2 = smul(Fr(1, 2), SQ2)                                           # 1/sqrt2
PHI = [[1, 1, 0, 0], [1, -1, 0, 0], [0, 0, 1, 1], [0, 0, 1, -1]]
TAU = [[smul(x, HALF_SQ2) for x in r] for r in PHI]                      # phi / sqrt2
def coset_f(a):
    """the coset of W(F4) in M.mu4: entries in Q (W), sqrt2 Q (tau W), i Q (i W), sqrt-2 Q (i tau W)"""
    tags = set()
    for r in a:
        for x in r:
            if not nz(x): continue
            if x[1] == 0 and x[2] == 0 and x[3] == 0: tags.add('W')
            elif x[0] == 0 and x[2] == 0 and x[3] == -x[1]: tags.add('tauW')
            elif x[0] == 0 and x[1] == 0 and x[3] == 0: tags.add('iW')
            elif x[0] == 0 and x[2] == 0 and x[3] == x[1]: tags.add('itauW')
            else: tags.add('?')
    assert len(tags) == 1 and '?' not in tags, tags
    return tags.pop()
GF_ = Mat4('f', [list(map(list, r)) for r in F4S] + [TAU, msc(IM, eye(4))], coset_f); GF_.refls = REFLF4
GGF = Mat4('GF', [list(map(list, r)) for r in F4S] + [msc(IM, TAU)], coset_f); GGF.refls = REFLF4
GE = E8mu('e', 8); GE.refls = [(0, S) for S in REFL8]
GQI = E8mu('qi', 4); GQI.refls = [(0, S) for S in REFL8]

# ============================================================================================ PART 0: the fields
section('PART 0. Fields: F = Q(zeta8), F+ = Q(sqrt2), K = Q(sqrt-2); the restriction res: Q^x/N(K^x) -> F+^x/N(F^x)')
assert mul(SQ2, SQ2) == q8(2) and mul(SQM2, SQM2) == q8(-2) and mul(IM, IM) == q8(-1) and mul(IM, SQ2) == SQM2
assert gal(SQ2, 3) == neg(SQ2) and gal(IM, 3) == neg(IM) and gal(SQM2, 3) == SQM2 and conj(SQM2) == neg(SQM2)
assert conj(SQ2) == SQ2 and conj(IM) == neg(IM)
print('sqrt2 = z - z^3, i = z^2, sqrt-2 = z + z^3 (z = zeta8); complex conjugation z -> z^7 fixes sqrt2;'
      ' sigma: z -> z^3 fixes sqrt-2 and negates sqrt2, i.  F = F+(i) = F+(sqrt-2), since -2/-1 = 2 = sqrt2^2.')
print('Places of F+ and the local symbols (x,-1)_v of F/F+: real places iota1 (sqrt2 > 0), iota2 (sqrt2 < 0) by sign;'
      ' odd primes by (-1)^(v(x)(Np-1)/2) (nontrivial only above p = 7 mod 8, where Np = p = 3 mod 4);'
      ' the dyadic place (sqrt2) by (N_{F+/Q} x, -1)_{Q_2} and by the product formula.')
print('\nres(q) for primes q < 120 and for -1 (K-class S(q) = {p : (q,-2)_p = -1}; res(q) by its F+-symbols):')
rows = []
for q in [-1] + list(sympy.primerange(2, 120)):
    Sk = k_class(q, 2)
    an = fplus_analysis((Fr(q), Fr(0)))
    nt = an['neg']
    cert = None
    if q > 0 and q % 8 != 7:                                             # explicit norm from F to F+
        for x in range(0, 12):
            for y in range(0, 12):
                if q % 4 != 3 and x * x + y * y == q: cert = add(q8(x), smul(y, IM)); break
                if q % 4 == 3 and x * x + 2 * y * y == q: cert = add(q8(x), smul(y, SQM2)); break
            if cert: break
        assert cert is not None and mul(cert, conj(cert)) == q8(q)
    triv = an['trivial']
    assert triv == (q > 0 and q % 8 != 7)
    if q > 0 and q % 8 == 7:
        assert set(k for k, v in an['sym'].items() if v == -1 and k != 'dyadic_pf') == \
            {('s', q, t) for t in split_gens(q)}
    rows.append((q, Sk, triv, nt, cert))
    print('  q = %4d  q mod 8 = %s  S_K(q) = %-12s res(q) %s%s' % (
        q, '-' if q < 0 else q % 8, Sk, 'TRIVIAL' if triv else 'NONTRIVIAL at ' + ','.join(nt),
        ('  (q = N_{F/F+}(%s))' % fstr(cert)) if cert else ''))
print('=> res(q) is trivial exactly for q > 0, q != 7 mod 8 (norm certificates from Q(i) or K printed), and for'
      ' q = 7 mod 8 it is nontrivial at both primes of F+ above q, which sigma interchanges.')
print('   Kernel of res on Q^x_{>0}/N(K^x): the classes with v_p even for every p = 7 mod 8, i.e. S(delta) inside'
      ' {2} u {q = 5 mod 8}.  The image is the group of sigma-invariant classes.')
for d_ in [5, 13, 7, 23, 35, 65, 5 * 7 * 13, 7 * 23]:
    an = fplus_analysis((Fr(d_), Fr(0)))
    print('  delta_K = %4d: S_K = %-14s res trivial: %s' % (d_, k_class(d_, 2), an['trivial']))
    assert an['trivial'] == all(vp(d_, p) % 2 == 0 for p in qprimes(d_) if p % 8 == 7)
stamp('part 0')

# =========================================================================================== PART 1: GAP census
section('PART 1. GAP census of the groups (classes identified by spectrum, coset and centralizer order)')
code = GAP_PRE
code += 'Xd := census("d", %s, [1,0,0,0], 1);\n' % ('[' + ','.join(GD.gap(g) for g in GD.gens) + ']')
code += 'XW := census("W", %s, %s, 2);\n' % ('[' + ','.join(gapint([[S[i, j] for j in range(8)] for i in range(8)])
                                                         for S in SIMPLE) + ']', str(C8[0]))
code += 'Xf := census("f", %s, [1,0,0,0], 1);\n' % ('[' + ','.join(GF_.gap(g) for g in GF_.gens) + ']')
code += 'XGF := census("GF", %s, [1,0,0,0], 1);\n' % ('[' + ','.join(GGF.gap(g) for g in GGF.gens) + ']')
glines = run_gap(code, 'census')
ORD = {}; CEN = {'d': [], 'W': [], 'f': [], 'GF': []}
def frommat8(M): return mkey([[q8(*[Fr(n, d) for n, d in x]) for x in r] for r in M])
for l in glines:
    if l.startswith('ORDER '):
        v = ast.literal_eval(l[6:]); ORD[v[0]] = v[1:]
    elif l.startswith('CLASS '):
        v = ast.literal_eval(l[6:]); CEN[v[0]].append(v[1:])
assert ORD['d'][0] == 92160 and ORD['W'][0] == 696729600 and ORD['f'][0] == 4608 and ORD['GF'][0] == 2304
print('|G31.mu8| = %d (orbit %d, %d classes); |W(E8)| = %d (orbit %d, %d classes); |M.mu4| = %d (%d classes);'
      ' |G_F| = %d (%d classes)' % (ORD['d'][0], ORD['d'][1], ORD['d'][2], ORD['W'][0], ORD['W'][1], ORD['W'][2],
                                     ORD['f'][0], ORD['f'][2], ORD['GF'][0], ORD['GF'][2]))
assert ORD['d'][2] == 118 and ORD['W'][2] == 112
CLS = {}                                         # group -> list of dicts (coset, spectrum, centralizer, size, rep)
for gname, G in (('d', GD), ('f', GF_), ('GF', GGF)):
    out = []
    for size, cent, o, rk, spq, M in CEN[gname]:
        rep = frommat8(M); sp = sorted((Fr(j, oo), m) for j, oo, m in spq)
        out.append({'coset': G.coset(rep), 'spec': sp, 'cent': cent, 'size': size, 'rank': rk, 'order': o, 'rep': rep})
    out.sort(key=lambda c: (c['coset'], c['rank'], [(a, m) for a, m in c['spec']], c['cent']))
    CLS[gname] = out
WCL = []
for size, cent, o, rk, cp, M in CEN['W']:
    WCL.append({'cp': tuple(cp), 'cent': cent, 'size': size, 'order': o})
WCL.sort(key=lambda c: (c['cp'], c['cent']))
assert len(set((c['cp'], c['cent']) for c in WCL)) == len(WCL)   # (charpoly, centralizer order) separates W-classes
CLS['e'] = []; CLS['qi'] = []
for c in WCL:
    for s in range(4):
        sp = spec_from_charpoly(c['cp'], s)
        ent = {'coset': s, 'spec': sp, 'cent': c['cent'] * 4, 'centW': c['cent'], 'size': c['size'], 'rank':
               8 - dict(sp).get(Fr(0), 0), 'cp': tuple(c['cp']), 'rep': None}
        CLS['e'].append(ent)
        if s % 2 == 0: CLS['qi'].append(dict(ent, cent=c['cent'] * 2))
# checks of the census
for gname in ('d', 'f', 'GF'):
    G = {'d': GD, 'f': GF_, 'GF': GGF}[gname]
    for c in CLS[gname]:
        if c['rank'] >= 1 and 24 % c['order'] == 0: assert spectrum(G.mat(c['rep'])) == c['spec']
nref = {g: [c for c in CLS[g] if c['rank'] == 1] for g in CLS}
assert len(nref['d']) == 1 and nref['d'][0]['size'] == 60 and nref['d'][0]['spec'] == [(Fr(0), 3), (Fr(1, 2), 1)]
assert len(nref['f']) == 1 and nref['f'][0]['size'] == 24 and len(nref['GF']) == 1 and nref['GF'][0]['size'] == 24
assert len([c for c in CLS['e'] if c['rank'] == 1]) == 1
print('reflections: G31.mu8 one class of 60; M.mu4 one class of 24 (phi/sqrt2 fuses the long and the short'
      ' reflections of W(F4)); G_F one class of 24; W(E8).mu8 one class (the 120 reflections, coset 0).')

def find(gname, coset, spec):
    return [c for c in CLS[gname] if c['coset'] == coset and c['spec'] == spec]
def S_(*pairs):
    return sorted((Fr(a), m) for a, m in pairs)
SP = {
    'L76': S_((0, 2), (Fr(1, 2), 2)),
    'd_II_a': S_((0, 2), (Fr(1, 2), 2)), 'd_II_b': S_((0, 2), (Fr(1, 3), 1), (Fr(2, 3), 1)),
    'd_II_c': S_((0, 2), (Fr(1, 4), 1), (Fr(3, 4), 1)),
    'd_III_a': S_((0, 1), (Fr(1, 4), 1), (Fr(1, 2), 1), (Fr(3, 4), 1)),
    'd_III_b': S_((0, 1), (Fr(1, 8), 1), (Fr(1, 2), 1), (Fr(7, 8), 1)),
    'd_III_c': S_((0, 1), (Fr(3, 8), 1), (Fr(1, 2), 1), (Fr(5, 8), 1)),
    'A': S_((0, 2), (Fr(1, 4), 2), (Fr(1, 2), 2), (Fr(3, 4), 2)),
    'e_II_a': S_((0, 6), (Fr(1, 2), 2)), 'e_II_b': S_((0, 6), (Fr(1, 3), 1), (Fr(2, 3), 1)),
    'e8th': S_(*[(Fr(j, 8), 1) for j in range(8)]),
    'e109_3': S_((0, 1), (Fr(1, 24), 1), (Fr(1, 4), 1), (Fr(3, 8), 1), (Fr(1, 2), 1), (Fr(17, 24), 1), (Fr(3, 4), 1), (Fr(7, 8), 1)),
    'e110_3': S_((0, 1), (Fr(5, 24), 1), (Fr(1, 4), 1), (Fr(3, 8), 1), (Fr(1, 2), 1), (Fr(13, 24), 1), (Fr(3, 4), 1), (Fr(7, 8), 1)),
    'e109_1': S_((0, 1), (Fr(1, 8), 1), (Fr(1, 4), 1), (Fr(11, 24), 1), (Fr(1, 2), 1), (Fr(5, 8), 1), (Fr(3, 4), 1), (Fr(19, 24), 1)),
    'e110_1': S_((0, 1), (Fr(1, 8), 1), (Fr(1, 4), 1), (Fr(7, 24), 1), (Fr(1, 2), 1), (Fr(5, 8), 1), (Fr(3, 4), 1), (Fr(23, 24), 1)),
    'inv2': S_((0, 2), (Fr(1, 2), 2)),
}
CONFIGS = []                      # (name, group, [census classes of the special points], number of reflections)
def one(lst):
    assert len(lst) == 1, len(lst); return lst[0]
L76 = one(find('d', 'z8.G31', SP['L76']))
CONFIGS.append(('d-I', 'd', [L76, L76], 10))
dII = find('d', 'G31', SP['d_II_a']); assert len(dII) == 2
for c in dII + [one(find('d', 'G31', SP['d_II_b'])), one(find('d', 'G31', SP['d_II_c']))]:
    CONFIGS.append(('d-II', 'd', [L76, L76, c], 8))
dIII = find('d', 'z8.G31', SP['d_III_a']); assert len(dIII) == 2
for c in dIII + [one(find('d', 'z8.G31', SP['d_III_b'])), one(find('d', 'z8.G31', SP['d_III_c']))]:
    CONFIGS.append(('d-III', 'd', [L76, c], 9))
A1 = one(find('e', 1, SP['A'])); A3 = one(find('e', 3, SP['A']))
CONFIGS.append(('e-I', 'e', [A1, A3], 10))
for key in ('e_II_a', 'e_II_b'): CONFIGS.append(('e-II', 'e', [A1, A3, one(find('e', 0, SP[key]))], 8))
e8a3 = find('e', 3, SP['e8th']); e8a1 = find('e', 1, SP['e8th']); assert len(e8a3) == 2 and len(e8a1) == 2
for c in e8a3 + [one(find('e', 3, SP['e109_3'])), one(find('e', 3, SP['e110_3']))]:
    CONFIGS.append(('e-III', 'e', [A1, c], 9))
for c in e8a1 + [one(find('e', 1, SP['e109_1'])), one(find('e', 1, SP['e110_1']))]:
    CONFIGS.append(('e-III', 'e', [A3, c], 9))
finv = [c for c in CLS['f'] if c['coset'] != 'W' and c['rank'] == 2]
assert sorted(c['coset'] for c in finv) == ['iW', 'itauW', 'tauW'] and all(c['spec'] == SP['inv2'] for c in finv)
CONFIGS.append(('f', 'f', sorted(finv, key=lambda c: c['coset']), 8))
gfO = [c for c in CLS['GF'] if c['coset'] != 'W' and c['rank'] == 2]
assert len(gfO) == 1 and gfO[0]['size'] == 24 and gfO[0]['spec'] == SP['inv2'] and gfO[0]['order'] == 2
VALID = [('V1 G_F', 'GF', [gfO[0], gfO[0]], 10)]
inv_i = [c for c in CLS['qi'] if c['coset'] == 2 and c['spec'] == S_((0, 4), (Fr(1, 2), 4))]
assert len(inv_i) == 1
ord12 = []
for c in CLS['qi']:
    if c['coset'] != 2 or c['rank'] != 8: continue
    lc = 1
    for a, _ in c['spec']: lc = sympy.ilcm(lc, a.denominator)
    if lc != 12: continue
    if set(cw_ok([c['spec'], inv_i[0]['spec']] + [[(Fr(0), 7), (Fr(1, 2), 1)]] * 10, 8)) == {3}: ord12.append(c)
ordgood = []                       # balanced i-type rank-8 classes whose order has no prime factor = 3 mod 4
for c in CLS['qi']:
    if c['coset'] != 2 or c['rank'] != 8: continue
    lc = 1
    for a, _ in c['spec']: lc = sympy.ilcm(lc, a.denominator)
    if any(p % 4 == 3 for p in sympy.factorint(lc)): continue
    if set(cw_ok([c['spec'], inv_i[0]['spec']] + [[(Fr(0), 7), (Fr(1, 2), 1)]] * 10, 8)) == {3}: ordgood.append(c)
print('Q(i) validation: i-type order-12 classes of rank 8 balanced against (i-type involution, 10 reflections):',
      len(ord12), '; balanced i-type rank-8 classes whose order has no prime factor = 3 mod 4:', len(ordgood),
      [sorted(set(a.denominator for a, _ in c['spec'])) for c in ordgood])
for c in ord12: VALID.append(('V2 Q(i)', 'qi', [inv_i[0], c], 10))
for c in ordgood: VALID.append(('V3 Q(i)', 'qi', [inv_i[0], c], 10))

print('\nTarget classes (Table 1 of rStation 115, identified by coset and spectrum; |C| = centralizer order in G\'\'):')
seen = set()
for name, g, cls, k in CONFIGS + VALID:
    for c in cls:
        key = (g, c['coset'], tuple(c['spec']), c['cent'])
        if key in seen: continue
        seen.add(key)
        print('  %-3s coset %-7s spectrum %-44s rank %d  |C| = %-9d class size %d' % (
            g, c['coset'], spstr(c['spec']), c['rank'], c['cent'], c['size']))
print('Same-spectrum pairs are separated by the centralizer order: d-II (0_2,1/2_2) in G31:',
      sorted(c['cent'] for c in dII), '; d-III (0,1/4,1/2,3/4):', sorted(c['cent'] for c in dIII),
      '; e-III (0,1/8,...,7/8) in W(E8):', sorted(c['centW'] for c in e8a3), sorted(c['centW'] for c in e8a1))
assert len(set(c['cent'] for c in dII)) == 2 and len(set(c['cent'] for c in dIII)) == 2
assert len(set(c['centW'] for c in e8a3)) == 2 and len(set(c['centW'] for c in e8a1)) == 2
# hypotheses of the integral lemma (note, Proposition 3): local orders, integrality, unimodular spanning roots
for name, g, cls, k in CONFIGS:
    for c in cls:
        lc = 1
        for a, _ in c['spec']: lc = sympy.ilcm(lc, a.denominator)
        assert 24 % lc == 0
print('Every special point of every configuration of (d), (e), (f) has order dividing 24 (reflections: order 2).')
def dyadic_entries(M): return all(sympy.factorint(Fr(c).denominator).keys() <= {2} for r in M for x in r for c in x)
for G in (GD, GF_, GGF): assert all(dyadic_entries(gm) for gm in G.gens)
assert all(LINES31[j] == [E1 if i == j else Z0 for i in range(4)] for j in range(4))
assert all(tuple(Fr(1 if i == j else 0) for i in range(4)) in ROOTSF4 for j in range(4))
assert flint.fmpz_mat(C8).det() == 1
print('Integrality: all generators of G31.mu8, M.mu4, G_F have entries in Z[zeta8, 1/2]; W(E8).mu8 is integral in'
      ' root coordinates.  Unimodular spanning roots: e_1..e_4 are roots of G31 and of F4 (Gram I); the simple roots'
      ' of E8 have Gram C with det C = 1.')
def commutant_dim_F(mats):
    n = len(mats[0]); rows = []
    for g in mats:
        for a in range(n):
            for b in range(n):
                row = [Z0] * (n * n)
                for c in range(n):
                    row[a * n + c] = add(row[a * n + c], g[c][b])
                    row[c * n + b] = sub(row[c * n + b], g[a][c])
                rows.append(row)
    return n * n - rank(rows)
def commutant_dim_Q(mats):
    n = mats[0].nrows(); rows = []
    for g in mats:
        for a in range(n):
            for b in range(n):
                row = [0] * (n * n)
                for c in range(n):
                    row[a * n + c] += int(g[c, b]); row[c * n + b] -= int(g[a, c])
                rows.append(row)
    return n * n - flint.fmpq_mat(len(rows), n * n, [x for r in rows for x in r]).rank()
cd = (commutant_dim_F([list(map(list, r)) for r in REFL31]), commutant_dim_F([list(map(list, r)) for r in F4S]),
      commutant_dim_Q(SIMPLE))
assert cd == (1, 1, 1)
print('Absolute irreducibility: the commutants of G31 (60 reflections), W(F4) (4 simple reflections) and W(E8)'
      ' (8 simple reflections) have dimension %s; so invariant Hermitian forms on U are unique up to F+ scalars.'
      % (cd,))
# Representatives of the needed W(E8)-classes, found in Python independently of GAP's choices: a seeded random walk
# on the simple reflections (first element per (charpoly, invariant signature)), plus three explicit elements
# (rare classes); GAP then gives each candidate's centralizer order, and (charpoly, centralizer) names the class.
NEED = sorted(set((c['cp'], c['centW']) for name, g, cls, k in CONFIGS + VALID if g in ('e', 'qi') for c in cls))
NEEDCP = set(cp for cp, _ in NEED)
ROOTM = flint.fmpz_mat([[r[i] for r in ROOTS8] for i in range(8)])
def wpow(w, k):
    x = ID8
    for _ in range(k): x = x * w
    return x
def wsig(w):
    out = []
    for k in (1, 2, 3, 4, 6):
        x = wpow(w, k); e = [int(v) for v in ((x - ID8) * ROOTM).entries()]
        out.append((tuple(int(c) for c in x.charpoly().coeffs()),
                    sum(1 for j in range(240) if not any(e[i * 240 + j] for i in range(8)))))
    return tuple(out)
WCAND = {}; HITS = {}
def add_cand(w):
    cp = tuple(int(c) for c in w.charpoly().coeffs())
    if cp in NEEDCP and HITS.get(cp, 0) < 400:                 # at most 400 signature evaluations per charpoly
        HITS[cp] = HITS.get(cp, 0) + 1
        key = (cp, wsig(w))
        if key not in WCAND: WCAND[key] = w
BSTD = [[Fr(1, 2), 1, -1, 0, 0, 0, 0, 0], [Fr(-1, 2), 1, 1, -1, 0, 0, 0, 0], [Fr(-1, 2), 0, 0, 1, -1, 0, 0, 0],
        [Fr(-1, 2), 0, 0, 0, 1, -1, 0, 0], [Fr(-1, 2), 0, 0, 0, 0, 1, -1, 0], [Fr(-1, 2), 0, 0, 0, 0, 0, 1, -1],
        [Fr(-1, 2), 0, 0, 0, 0, 0, 0, 1], [Fr(1, 2), 0, 0, 0, 0, 0, 0, 0]]   # rows e1..e8, columns alpha_1..alpha_8
BQ = flint.fmpq_mat(8, 8, [flint.fmpq(Fr(x).numerator, Fr(x).denominator) for r in BSTD for x in r])
assert BQ.transpose() * BQ == flint.fmpq_mat(8, 8, [x for r in C8 for x in r])           # Bourbaki E8 simple roots
ROT = flint.fmpq_mat(8, 8, [(-1 if (j == i + 1 and i % 2 == 0) else 1 if (i == j + 1 and j % 2 == 0) else 0)
                            for i in range(8) for j in range(8)])                  # rotation by 90 deg in 4 planes
WI = BQ.inv() * ROT * BQ
assert all(WI[i, j].q == 1 for i in range(8) for j in range(8))
WI = flint.fmpz_mat([[int(WI[i, j].p) for j in range(8)] for i in range(8)])
assert WI.transpose() * CM * WI == CM and WI * WI == -ID8                        # in W(D8) inside W(E8), w^2 = -1
def orth_pair(val):
    for a in POS8:
        for b in POS8:
            if int((flint.fmpz_mat([list(a)]) * CM * flint.fmpz_mat([[x] for x in b]))[0, 0]) == val:
                return refl8(a) * refl8(b)
for w in (WI, orth_pair(0), orth_pair(-1)): add_cand(w)
rngw = random.Random(20261222); x = ID8
for step in range(400000):
    x = x * SIMPLE[rngw.randrange(8)]; add_cand(x)
ckeys = sorted(WCAND)
code = GAP_PRE + 'XW := mkperm(%s, %s);\n' % ('[' + ','.join(gapint([[S[i, j] for j in range(8)] for i in range(8)])
                                                             for S in SIMPLE) + ']', str(C8[0]))
for j, key in enumerate(ckeys):
    code += 'Print("CHK ", [%d, Size(Centralizer(XW[3], ImagesRepresentative(XW[2], %s)))], "\\n");\n' % (
        j, gapint([[WCAND[key][a, b] for b in range(8)] for a in range(8)]))
WREP = {}
for l in run_gap(code, 'W centralizers'):
    j, cz = ast.literal_eval(l[4:]); key = ckeys[j]
    WREP.setdefault((key[0], cz), WCAND[key])
for cp, cz in NEED: assert (cp, cz) in WREP, (cp, cz)
for gname in ('e', 'qi'):
    for c in CLS[gname]:
        if (c['cp'], c['centW']) in WREP: c['rep'] = (c['coset'], WREP[(c['cp'], c['centW'])])
for name, g, cls, k in CONFIGS + VALID:
    for c in cls:
        assert c['rep'] is not None
        if g in ('e', 'qi'): assert GE.spec(c['rep']) == c['spec']
print('W(E8) representatives: %d candidate (charpoly, signature) pairs from a seeded walk of 400000 steps and three'
      ' explicit elements; every needed (charpoly, centralizer) class is represented.' % len(ckeys))
print('Configurations: %d for (d), %d for (e), %d for (f); validation data: %d' % (
    sum(1 for c in CONFIGS if c[1] == 'd'), sum(1 for c in CONFIGS if c[1] == 'e'),
    sum(1 for c in CONFIGS if c[1] == 'f'), len(VALID)))
assert [sum(1 for c in CONFIGS if c[1] == x) for x in 'def'] == [9, 11, 1]
stamp('part 1')

# =========================================================================================== PART 2: witnesses
GROUPS = {'d': GD, 'e': GE, 'f': GF_, 'GF': GGF, 'qi': GQI}
def is_id(G, a): return G.key(a) == G.key(G.I) if isinstance(G, E8mu) else a == G.I
def prod(G, L):
    x = G.I
    for a in L: x = G.mul(x, a)
    return x
def hurwitz(G, tup, rng, moves):
    t = list(tup)
    for _ in range(moves):
        i = rng.randrange(len(t) - 1)
        if rng.randrange(2) == 0: t[i], t[i + 1] = G.mul(G.mul(t[i], t[i + 1]), G.inv(t[i])), t[i]
        else: t[i], t[i + 1] = t[i + 1], G.mul(G.mul(G.inv(t[i + 1]), t[i]), t[i + 1])
    return t
def decompose(G, x, k, rng):
    """x = r_1 ... r_m (reflections, m <= k, m = k mod 2), greedy rank reduction with random fallback"""
    word = []; cur = x; rk = G.rk(cur)
    while rk > 0:
        cands = [r for r in G.refls if G.rk(G.mul(r, cur)) < rk]
        r = rng.choice(cands) if cands else rng.choice(G.refls)
        word.append(r); cur = G.mul(r, cur); rk = G.rk(cur)
        if len(word) > k: return None
    assert is_id(G, cur)
    if (k - len(word)) % 2: return None
    while len(word) < k:
        r = rng.choice(G.refls); word += [r, r]
    return word
def build(G, cls, k, seed):
    rng = random.Random(seed)
    while True:
        sp = []
        for c in cls:
            x = G.rand(rng); sp.append(G.mul(G.mul(x, c['rep']), G.inv(x)))
        X = G.inv(prod(G, sp))
        if G.coset(X) not in (0, 'G31', 'W'): continue
        word = decompose(G, X, k, rng)
        if word is None: continue
        tup = hurwitz(G, sp + word, rng, 4 * (len(sp) + k))
        assert is_id(G, prod(G, tup))
        return tup
NW = 2                                                                    # witnesses per configuration
ALL = CONFIGS + VALID
def gap_check(cands):
    code = GAP_PRE
    code += 'Xd := mkperm(%s, [1,0,0,0]);\n' % ('[' + ','.join(GD.gap(g) for g in GD.gens) + ']')
    code += 'Xe := mkperm(%s, %s);\n' % ('[' + ','.join(GE.gap(g) for g in GE.gens) + ']', str(C8[0]))
    code += 'Xqi := mkperm(%s, %s);\n' % ('[' + ','.join(GQI.gap(g) for g in GQI.gens) + ']', str(C8[0]))
    code += 'Xf := mkperm(%s, [1,0,0,0]);\n' % ('[' + ','.join(GF_.gap(g) for g in GF_.gens) + ']')
    code += 'XGF := mkperm(%s, [1,0,0,0]);\n' % ('[' + ','.join(GGF.gap(g) for g in GGF.gens) + ']')
    code += 'Print("ORDER ", [Size(Xd[3]), Size(Xe[3]), Size(Xqi[3]), Size(Xf[3]), Size(XGF[3])], "\\n");\n'
    code += r'''chk := function(id, X, tup, reps, pos) local n, im, ok, cs, cj;
  n := Length(tup[1]); im := List(tup, t -> ImagesRepresentative(X[2], t));
  ok := Product(tup) = IdentityMat(n);
  cs := List(pos, p -> Size(Centralizer(X[3], im[p])));
  cj := List([1..Length(pos)], j -> IsConjugate(X[3], im[pos[j]], ImagesRepresentative(X[2], reps[j])));
  Print("GEN ", [id, ok, Size(Group(im)), cs, cj], "\n"); end;
'''
    for cid, (gname, tup, reps, pos) in enumerate(cands):
        G = GROUPS[gname]; X = {'d': 'Xd', 'e': 'Xe', 'qi': 'Xqi', 'f': 'Xf', 'GF': 'XGF'}[gname]
        code += 'chk(%d, %s, [%s], [%s], %s);\n' % (cid, X, ','.join(G.gap(a) for a in tup),
                                                    ','.join(G.gap(a) for a in reps), str([p + 1 for p in pos]))
    out = run_gap(code, 'generation')
    res = {}
    for l in out:
        if l.startswith('GEN '):
            v = ast.literal_eval(l[4:].replace('true', 'True').replace('false', 'False')); res[v[0]] = v[1:]
        if l.startswith('ORDER '):
            v = ast.literal_eval(l[6:]); assert v == [92160, 2786918400, 1393459200, 4608, 2304], v
    return res
FULL = {'d': 92160, 'e': 2786918400, 'qi': 1393459200, 'f': 4608, 'GF': 2304}
def special_positions(G, tup, cls):
    """positions of the non-reflection entries, matched to the census classes by spectrum, coset (and later by
    GAP conjugacy)"""
    pos = [i for i, a in enumerate(tup) if G.rk(a) != 1 or G.coset(a) not in (0, 'G31', 'W')]
    assert len(pos) == len(cls)
    out = []; used = set()
    for c in cls:
        for i in pos:
            if i in used: continue
            a = tup[i]
            sp = G.spec(a) if isinstance(G, E8mu) else spectrum(G.mat(a))
            if G.coset(a) == c['coset'] and sp == c['spec']: out.append(i); used.add(i); break
        else: raise AssertionError
    return out
WIT = {}                                                                   # config index -> list of tuples
pending = list(range(len(ALL))); seeds = {i: 1000 * (i + 1) for i in range(len(ALL))}
for rnd in range(4):
    cands = []; meta = []
    for i in pending:
        name, g, cls, k = ALL[i]; G = GROUPS[g]
        for _ in range(NW + 1 - len(WIT.get(i, []))):
            seeds[i] += 1; tup = build(G, cls, k, seeds[i]); pos = special_positions(G, tup, cls)
            cands.append((g, tup, [c['rep'] for c in cls], pos)); meta.append((i, tup, pos))
    stamp('built round %d (%d candidates)' % (rnd, len(cands)))
    res = gap_check(cands)
    for cid, (i, tup, pos) in enumerate(meta):
        ok, size, cs, cj = res[cid]; g = ALL[i][1]
        assert ok is True and all(cj)
        assert cs == [c['cent'] for c in ALL[i][2]], (cs, [c['cent'] for c in ALL[i][2]])
        if size == FULL[g] and len(WIT.get(i, [])) < NW: WIT.setdefault(i, []).append((tup, pos))
    pending = [i for i in range(len(ALL)) if len(WIT.get(i, [])) < NW]
    if not pending: break
assert not pending, pending
stamp('part 2 witnesses')

# =============================================================================== PART 3: cohomology and classes
class Par:
    """H^1_par(P^1 - {p_1..p_r}, U) for a product-one tuple (g_1..g_r) in GL(U), U = F^u with an invariant
    Hermitian form H0.  Cocycles: u_i = c(gamma_i) with sum_i Q_i u_i = 0, Q_i = g_1...g_{i-1}; parabolic:
    u_i in im(1 - g_i); coboundaries u_i = (1 - g_i) x.  Cup form (Severn G34 Lemma 7.2, as in ak2):
    S(a, b) = sum_i h0(Q_i^-1 F_i + a_i, u^b_i), F_{i+1} = F_i + Q_i u^a_i, (1 - g_i) a_i = u^a_i."""
    def __init__(self, tup, H0):
        u = len(H0); self.u = u; self.t = tup; self.r = r = len(tup); self.H0 = H0
        I = eye(u); H0i = minv(H0)
        Q = [I]
        for g in tup[:-1]: Q.append(mm(Q[-1], g))
        self.Q = Q
        self.Qi = [mm(H0i, mm(ctr(q), H0)) for q in Q]                   # unitary: Q^-1 = H0^-1 Q^* H0
        assert mm(self.Qi[-1], Q[-1]) == I
        self.OM = [msub(I, g) for g in tup]
        self.RR = []; self.piv = []
        for om in self.OM:
            R, piv = rref(om); self.RR.append(R); self.piv.append(piv)
        self.cols = [[[om[a][k] for a in range(u)] for k in sel] for om, sel in zip(self.OM, self.piv)]
        imgs = [mv(Q[i], col) for i in range(r) for col in self.cols[i]]
        self.n = len(imgs)
        rel = [[v[a] for v in imgs] for a in range(u)]
        self.Zb = kernel(rel)
        assert len(self.Zb) == self.n - u
        self.cob = []
        for a in range(u):                                               # coboundary of e_a in lambda-coordinates
            lam = []
            for R in self.RR: lam += [R[k][a] for k in range(len(R))]
            self.cob.append(lam)
        ech = Echelon()
        for v in self.cob: assert ech.add(v)
        self.basis = [z for z in self.Zb if ech.add(z)]
        self.dim = len(self.basis)
    def lam_to_u(self, lam):
        out = []; p = 0
        for cl in self.cols:
            v = [Z0] * self.u
            for col in cl: v = vadd(v, vsc(lam[p], col)); p += 1
            out.append(v)
        return out
    def lam_to_a(self, lam):
        out = []; p = 0
        for sel in self.piv:
            v = [Z0] * self.u
            for k in sel: v[k] = add(v[k], lam[p]); p += 1
            out.append(v)
        return out
    def relation(self, uu):
        s = [Z0] * self.u
        for i in range(self.r): s = vadd(s, mv(self.Q[i], uu[i]))
        return s
    def left(self, ua, aa):
        """the vectors Q_i^-1 F_i + a_i of the cup formula, conjugated and multiplied by H0 (row vectors)"""
        F = [Z0] * self.u; out = []
        for i in range(self.r):
            assert vsub(aa[i], mv(self.t[i], aa[i])) == ua[i]
            x = vadd(mv(self.Qi[i], F), aa[i])
            out.append([conj(c) for c in x])
            F = vadd(F, mv(self.Q[i], ua[i]))
        return out
    def cup_rows(self, L, ub):
        s = Z0
        for i in range(self.r): s = add(s, dot(L[i], mv(self.H0, ub[i])))
        return s
def analyse(G, tup, label, checks=True):
    P = Par([G.mat(a) for a in tup], G.H0)
    assert P.dim == 6, P.dim
    U = [P.lam_to_u(l) for l in P.basis]; A = [P.lam_to_a(l) for l in P.basis]
    for uu in U: assert P.relation(uu) == [Z0] * G.u
    L = [P.left(U[x], A[x]) for x in range(6)]
    S = [[P.cup_rows(L[x], U[y]) for y in range(6)] for x in range(6)]
    for x in range(6):
        for y in range(6): assert S[x][y] == neg(conj(S[y][x]))
    if checks:
        cobU = [P.lam_to_u(l) for l in P.cob]; cobA = [P.lam_to_a(l) for l in P.cob]
        for cu, ca in zip(cobU, cobA):
            Lc = P.left(cu, ca)
            for y in range(6): assert P.cup_rows(Lc, U[y]) == Z0 and P.cup_rows(L[y], cu) == Z0
        kers = [kernel(om) for om in P.OM]
        for x in range(6):
            sh = [vadd(A[x][i], vsc(q8(i + 1, x - 2, 1, -i), kers[i][(i + x) % len(kers[i])])) if kers[i]
                  else A[x][i] for i in range(P.r)]
            Lx = P.left(U[x], sh)
            for y in range(6): assert P.cup_rows(Lx, U[y]) == S[x][y]
    dS = det(S); assert isreal(dS) and nz(dS)
    hI = msc(IM, S); hK = msc(SQM2, S)
    sig = signature(hI); sigK = signature(hK)
    assert sig == ((3, 3), (3, 3)) and sigK == ((3, 3), (3, 3)), (sig, sigK)
    dI = det(hI); dK = det(hK)
    assert dI == neg(dS) and dK == smul(-8, dS)                         # i^6 = -1, (sqrt-2)^6 = -8
    deltaI = neg(dI); deltaK = neg(dK)                                   # (-1)^3 det h
    assert deltaK == smul(8, deltaI)                                     # 8 = (2 sqrt2)^2: same class
    an = fplus_analysis(re2(deltaI)); an8 = fplus_analysis(re2(deltaK))
    assert an['neg'] == an8['neg']
    return {'S': S, 'delta': re2(deltaI), 'an': an, 'sig': sig}

section('PART 2/3. Witnesses, H^1_par, cup forms, discriminant classes over F+ (h = i S; h = sqrt-2 S gives 8x it)')
print('Hurwitz convention: sigma_i (a, b) -> (a b a^-1, a); tuples (g_1, ..., g_r), g_1 ... g_r = 1.')
print('Export format: (d), (f), G_F: 4x4 matrices over Q(z), z = zeta8, rows separated by ";" (unitary for the'
      ' standard Hermitian form); (e), Q(i): z8^s*w[j1 j2 ...] = zeta8^s s_j1 s_j2 ... in the simple reflections'
      ' of E8 (Bourbaki labels; Cartan matrix C, invariant form C in root coordinates).')
SUMMARY = []
for i, (name, g, cls, k) in enumerate(ALL):
    G = GROUPS[g]
    for wi, (tup, pos) in enumerate(WIT[i]):
        wid = '%s#%d.%d' % (name.split()[0], i, wi + 1)
        specs = [G.spec(a) if isinstance(G, E8mu) else spectrum(G.mat(a)) for a in tup]
        cw = cw_ok(specs, G.u)
        refl_sp = [(Fr(0), G.u - 1), (Fr(1, 2), 1)]
        nrefl = sum(1 for p_ in range(len(tup)) if p_ not in pos)
        assert nrefl == k and all(specs[p_] == refl_sp for p_ in range(len(tup)) if p_ not in pos)
        assert sum(G.rk(a) for a in tup) == 6 + 2 * G.u
        res = analyse(G, tup, wid, checks=(wi == 0))
        an = res['an']; a_, b_ = res['delta']
        print('\n[%s] %s, %d points (%d reflections); special points:' % (wid, name, len(tup), k))
        for c, p_ in zip(cls, pos):
            print('    position %2d: coset %-6s spectrum %-40s |C| = %d' % (p_ + 1, c['coset'], spstr(c['spec']), c['cent']))
        print('  generation of G\'\' (order %d) and product one: GAP true; Chevalley-Weil h^{1,0}(U^t), t in'
              ' (Z/24)^x: %s' % (FULL[g], sorted(set(cw))))
        print('  tuple:', ' '.join(G.export(a) for a in tup))
        assert set(cw) == {3}
        print('  dim H^1_par = 6; S skew-Hermitian%s; signature of iS at iota1, iota2: %s, %s' % (
            ', zero on coboundaries, independent of the preimages' if wi == 0 else '', res['sig'][0], res['sig'][1]))
        print('  delta_F = -det(iS) = det S = %s = %s' % (r2str(a_, b_), facstr(an['unit'], an['fac'])))
        nts = an['neg']
        print('  local symbols (delta_F, -1)_v = -1 at: %s; dyadic: product formula %d, direct %d; sigma-invariant:'
              ' %s; trivial: %s' % (nts if nts else 'none', an['sym']['dyadic_pf'], an['sym']['dyadic_direct'],
                                    an['sigma_inv'], an['trivial']))
        entry = {'id': wid, 'name': name, 'g': g, 'delta': res['delta'], 'an': an, 'specs': [c['spec'] for c in cls],
                 'cents': [c['cent'] for c in cls], 'cosets': [c['coset'] for c in cls]}
        if g == 'GF':                                                    # K = Q(sqrt-2): delta_K = det S (mod norms)
            assert b_ == 0; dK = Fr(a_)
            entry['k'] = k_class(dK * 8, 2); print('  over K: delta_K = -det(sqrt-2 S) = %s, S_K = %s (%s)' % (
                dK * 8, entry['k'], 'SPLIT' if not entry['k'] else 'NONSPLIT'))
            assert k_class(dK, 2) == entry['k']
        if g == 'qi':                                                    # K = Q(i): delta = -det(iS) = det S
            assert b_ == 0; dQ = Fr(a_)
            entry['k'] = k_class(dQ, 1); print('  over Q(i): delta = -det(iS) = %s, S_Q(i) = %s (%s)' % (
                dQ, entry['k'], 'SPLIT' if not entry['k'] else 'NONSPLIT'))
        if wi == 0:                                                      # braid invariance of the class
            rng = random.Random(77 + i)
            tup2 = hurwitz(G, tup, rng, 30)
            res2 = analyse(G, tup2, wid + "'", checks=False)
            same = res2['an']['neg'] == an['neg']
            print('  braid-moved copy (30 random Hurwitz moves): delta_F = %s; same class: %s' % (
                r2str(*res2['delta']), same))
            assert same
            entry['braid'] = res2['delta']
        SUMMARY.append(entry)
        stamp(wid)

# ================================================================================================== summary
section('SUMMARY')
print('%-12s %-6s %-54s %-28s %-12s %s' % ('witness', 'config', 'special points (coset: spectrum, |C|)', 'delta_F',
                                           'symbols', 'allowed delta_K'))
for e in SUMMARY:
    sp = '; '.join('%s:%s,%d' % (c, spstr(s), z) for c, s, z in zip(e['cosets'], e['specs'], e['cents']))
    an = e['an']
    if e['g'] in ('GF', 'qi'):
        allowed = 'delta = %s (K = %s)' % ('SPLIT' if not e['k'] else 'NONSPLIT S=%s' % e['k'],
                                           'Q(sqrt-2)' if e['g'] == 'GF' else 'Q(i)')
    elif not an['sigma_inv']:
        allowed = 'NONE (not in the image of res)'
    elif an['trivial']:
        allowed = 'ker(res): split, or S(delta_K) in {2} u {q=5 mod 8}'
    else:
        allowed = 'S(delta_K) contains exactly the p=7 mod 8: %s (+ q=5 mod 8 free)' % an['forced7']
    print('%-12s %-6s %-54s %-28s %-12s %s' % (e['id'], e['name'].split()[0], sp, r2str(*e['delta']),
                                              '-' if e['g'] in ('GF', 'qi') else
                                              ('trivial' if an['trivial'] else 'nontrivial'), allowed))
DESC = [e for e in SUMMARY if e['g'] in 'def']
print('\nDescent witnesses: %d; delta_F trivial in F+^x/N(F^x) for all: %s; sigma-invariant for all: %s' % (
    len(DESC), all(e['an']['trivial'] for e in DESC), all(e['an']['sigma_inv'] for e in DESC)))
gf = [e for e in SUMMARY if e['g'] == 'GF']
print('G_F (V1): %d witnesses, all split over K: %s' % (len(gf), all(not e['k'] for e in gf)))
qi = [e for e in SUMMARY if e['name'].startswith('V2')]
print('Q(i) (V2): %d witnesses, classes: %s' % (len(qi), sorted(set(tuple(e['k']) for e in qi))))
qi3 = [e for e in SUMMARY if e['name'].startswith('V3')]
print('Q(i) (V3, local orders free of primes = 3 mod 4): %d witnesses, all split: %s' % (
    len(qi3), all(not e['k'] for e in qi3)))
assert all(not e['k'] for e in qi3)
assert all(e['an']['trivial'] and e['an']['sigma_inv'] for e in DESC) and len(DESC) == 42
assert all(not e['k'] for e in gf) and len(gf) == 2
assert sorted(set(tuple(e['k']) for e in qi)) == [(), (2, 3)]
assert sorted(set(e['k'][0] if e['k'] else 0 for e in qi)) == [0, 2]

section('PART 5. Severn screen for descended sources: ramification indices of B\' -> B (counting only)')
print('V = Ind U\': at p in B the cycles of the local monodromy on G/H have lengths e_j (ramification indices of'
      ' B\' -> B), and the V-local monodromy has order lcm_j(e_j o_j), o_j | 24 the U-orders at the points over p.')
print('Counting constraints used: N_B >= 11 (period dimension N_B - 3 >= 8 on B = P^1), N_B <= b + N\'/2 (rStation 75'
      ' Lemma 7.1, CLAIMED), Riemann-Hurwitz sum_p (n - #fibre) = 2n - 2 for B\' = P^1 -> B = P^1 of degree n.')
for Np in (11, 12):
    bmin = 11 - Np // 2
    for q in (5, 7):
        n = q
        while (q - 1) + (bmin - 1) > 2 * n - 2: n += 1
        print('  N\' = %d: b >= %d; a ramification index divisible by %d first fits at degree n = %d'
              ' (one point (%d,1^%d) and %d further simple branch points use %d <= 2n-2 = %d)' % (
                  Np, bmin, q, n, q, n - q, bmin - 1, (q - 1) + (bmin - 1), 2 * n - 2))
        assert n <= 7
print('=> the counts do not exclude V-local orders divisible by 5 or 7 (existence of such covers with the required'
      ' group data is OPEN).')
print('\nALL ASSERTIONS PASSED')
stamp('total')
