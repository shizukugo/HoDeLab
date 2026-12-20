"""AK.2 -- the 18-point eightfold datum (B, B, R^16) in G = <W(E8), iI> over K = Q(i): exact checks.

Context: rStation paper 67 (cm_symmetry_scout, lelong_ridge, 'A divisor source for the Hodge conjecture on powers
of Gaussian Weil sixfolds', v1, 28 Oct 2026, unrefereed; https://rstation.ai/problems/hodge_conjecture/papers/67,
retrieved 2026-12-20) uses the ordered branch datum (B, B, R^16): B = the G-class of b = iB with B its matrix (3.1),
R = the reflections.  rStation 75 v2 (https://rstation.ai/problems/hodge_conjecture/papers/75/v2, retrieved
2026-12-20) states that this source is split.  This script computes, exactly:
  (1) the group in rStation 67's convention (column vectors, s_j = I - C e_j e_j^T, invariant form h0 = C^-1);
      in GAP: |W(E8)|, |G|, 224 classes, B in W(E8), the W(E8)-classes with w^2 = -I (exactly one) and the
      G-classes of i-type involutions (exactly one: B is a single class), sizes and centralizers, 120 reflections;
  (2) tuples: T0 = (b, b, s1, s1, ..., s8, s8) (no search), four seeded pseudo-random product-one tuples T1..T4,
      and T5 = (b, b, r1, r1, ..., r8, r8) for eight explicit linearly independent roots; the
      order of the generated subgroup (GAP); c_j, m = sum c_j - 16 = 8, Hodge numbers (4,4) in both
      Chevalley-Weil conventions, genus of the G-cover (Riemann-Hurwitz);
  (3) V_par = parabolic cocycles / coboundaries, the cup-product form S (Severn G34 Lemma 7.2 formula as in
      research/experiments/ah1-g34-check.py) with its checks (skew-Hermitian, vanishing on coboundaries,
      independence of the preimages a_i, invariance under all 17 Artin generators for T0 and T5), the signature of
      h = iS, det h and its class in Q_{>0} / N(K^x) with an explicit norm certificate;
  (4) maximal degenerations of the Hurwitz components of T0 and T5: fifteen pairwise disjoint-or-nested curves
      (two trees), full twists by Fox calculus on Artin words (cross-checked against the closed formula), the
      logarithms N_e, conditions (H1) N_e N_f = 0, (H2) sum im N_e = I isotropic of K-dim 4 killed by every N_e,
      (H3) S(x, N_e y) semidefinite with definite sum, the pants check (parabolic H^1 of every pair of pants = 0),
      and (H4) dim_K span{N_e} = dim_Q span{N_e}: 15 for T5 (both trees), 14 and 13 for T0.  With Schmid's
      nilpotent orbit theorem this gives rank 15 of the period map on the component of T5 (see the note
      research/notes/ak2-qi-18pt-eightfold.md).
  (5) rStation 67 Section 4 input: the 240 roots on E_+ = ker(b - 1) give 60 hyperplanes, 4 roots each, and
      the flat counts by codimension 1, 60, 710, 1500, 1 (2272 flats); all incidences exact over K.

Run from the repository root (about 5 minutes, 2.3 of them in GAP; Python 3.9 standard library only; GAP 4.14.0 is
called once via subprocess, path ~/opt/gap-4.14.0/gap, overridable by the environment variable GAP):
    python3 research/experiments/ak2-qi-18pt-eightfold.py > research/experiments/ak2-qi-18pt-eightfold.out
All arithmetic exact (K = Q(i) elements are pairs of Fractions).  Deterministic: Python random.Random with fixed
seeds, GAP RNG reset; no GAP class numbers, timings or paths in stdout (elapsed time goes to stderr).
Every claimed fact is an assert or a printed exact value.
"""
import os, sys, time, math, random, subprocess
from fractions import Fraction as Fr

T_START = time.time()
def stamp(label):
    print('[%s: %.1fs]' % (label, time.time() - T_START), file=sys.stderr, flush=True)

# ------------------------------------------------------------------ K = Q(i)
Z = (Fr(0), Fr(0)); ONE = (Fr(1), Fr(0)); IU = (Fr(0), Fr(1))
def K(a, b=0): return (Fr(a), Fr(b))
def add(x, y): return (x[0] + y[0], x[1] + y[1])
def sub(x, y): return (x[0] - y[0], x[1] - y[1])
def neg(x): return (-x[0], -x[1])
def mul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def conj(x): return (x[0], -x[1])
def nrm(x): return x[0]*x[0] + x[1]*x[1]
def inv(x):
    n = nrm(x); assert n != 0; return (x[0]/n, -x[1]/n)
def isrational(x): return x[1] == 0
def ks(x):
    a, b = x
    if b == 0: return str(a)
    if a == 0: return ('' if b == 1 else '-' if b == -1 else str(b)) + 'i'
    return '%s%s%si' % (a, '+' if b > 0 else '-', '' if abs(b) == 1 else str(abs(b)))

def mat(rows): return [[x if isinstance(x, tuple) else K(x) for x in r] for r in rows]
def _dot(r, c):
    s = Z
    for x, y in zip(r, c):
        if x != Z and y != Z: s = add(s, mul(x, y))
    return s
def mm(A, B):
    Bt = list(zip(*B))
    return [[_dot(r, c) for c in Bt] for r in A]
def mv(A, v): return [_dot(r, v) for r in A]
def vadd(u, v): return [add(a, b) for a, b in zip(u, v)]
def vsub(u, v): return [sub(a, b) for a, b in zip(u, v)]
def vsc(c, v): return [mul(c, a) for a in v]
def eye(n): return [[ONE if i == j else Z for j in range(n)] for i in range(n)]
def zeros(n, m=None): return [[Z] * (n if m is None else m) for _ in range(n)]
def madd(A, B): return [[add(a, b) for a, b in zip(r, s)] for r, s in zip(A, B)]
def msub(A, B): return [[sub(a, b) for a, b in zip(r, s)] for r, s in zip(A, B)]
def msc(c, A): return [[mul(c, a) for a in r] for r in A]
def ctr(A): return [[conj(A[j][i]) for j in range(len(A))] for i in range(len(A[0]))]
def tr(A): return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]
def iszero(A): return all(x == Z for r in A for x in r)

def rref(M):
    M = [list(r) for r in M]; rows = len(M); cols = len(M[0]) if rows else 0; r = 0; piv = []
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c] != Z), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        iv = inv(M[r][c]); M[r] = [mul(iv, e) for e in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != Z:
                f = M[i][c]; M[i] = [sub(M[i][j], mul(f, M[r][j])) for j in range(cols)]
        piv.append(c); r += 1
        if r == rows: break
    return M[:r], piv
def rank(M): return len(rref(M)[1]) if M else 0
def kernel(M):
    R, piv = rref(M); cols = len(M[0]); out = []
    for f in [c for c in range(cols) if c not in piv]:
        v = [Z] * cols; v[f] = ONE
        for i, c in enumerate(piv): v[c] = neg(R[i][f])
        out.append(v)
    return out
def solve(cols, b):
    """unique x with sum x_k cols[k] = b (cols linearly independent); asserts solvability."""
    n = len(cols); m = len(b)
    A = [[cols[k][i] for k in range(n)] + [b[i]] for i in range(m)]
    R, piv = rref(A)
    assert n not in piv and piv == list(range(n)), 'not in span / dependent'
    return [R[i][n] for i in range(n)]
def det(M):
    M = [list(r) for r in M]; n = len(M); d = ONE
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != Z), None)
        if p is None: return Z
        if p != c: M[c], M[p] = M[p], M[c]; d = neg(d)
        d = mul(d, M[c][c]); iv = inv(M[c][c])
        for i in range(c + 1, n):
            if M[i][c] != Z:
                f = mul(M[i][c], iv); M[i] = [sub(M[i][j], mul(f, M[c][j])) for j in range(n)]
    return d
def qrank(vecs):
    """rank over Q of a list of rational vectors"""
    M = [list(v) for v in vecs]; r = 0
    if not M: return 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        r += 1
    return r
def hsig(H):
    """(pos, neg, zero) of a Hermitian matrix over K, by exact congruence diagonalisation."""
    H = [list(r) for r in H]; n = len(H)
    for i in range(n):
        assert isrational(H[i][i])
        for j in range(n): assert H[i][j] == conj(H[j][i]), 'not Hermitian'
    pos = negc = 0; idx = list(range(n))
    while idx:
        p = next((i for i in idx if H[i][i] != Z), None)
        if p is None:
            pr = next(((i, j) for i in idx for j in idx if H[i][j] != Z), None)
            if pr is None: break
            i, j = pr; t = conj(H[i][j])            # e_i <- e_i + t e_j : new diagonal 2|H_ij|^2 > 0
            for k in range(n): H[k][i] = add(H[k][i], mul(H[k][j], t))
            for k in range(n): H[i][k] = add(H[i][k], mul(conj(t), H[j][k]))
            p = i
        d = H[p][p]; assert isrational(d) and d != Z
        if d[0] > 0: pos += 1
        else: negc += 1
        dinv = inv(d)
        for i in idx:
            if i != p and H[i][p] != Z:
                f = mul(H[i][p], dinv)
                H[i] = [sub(H[i][k], mul(f, H[p][k])) for k in range(n)]
                for k in range(n): H[k][i] = sub(H[k][i], mul(H[k][p], conj(f)))
        idx.remove(p)
    return (pos, negc, n - pos - negc)

# ------------------------------------------------------------------ number theory: norms from Q(i)
def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def two_squares_prime(p):
    if p == 2: return (1, 1)
    a = 1
    while True:
        bb = math.isqrt(p - a * a)
        if a * a + bb * bb == p: return (a, bb)
        a += 1; assert a * a < p
def norm_certificate(q):
    """for positive rational q: (inert odd-valuation primes, certificate (x, y, z) with q = (x^2+y^2)/z^2 or None)"""
    assert q > 0
    fn, fd = factor(q.numerator), factor(q.denominator)
    bad = sorted(p for p in set(fn) | set(fd) if p % 4 == 3 and (fn.get(p, 0) - fd.get(p, 0)) % 2)
    if bad: return bad, None
    g = (1, 0)
    # numerator * denominator is a sum of two squares; q = (num*den)/den^2
    n = q.numerator * q.denominator
    for p, e in factor(n).items():
        if p % 4 == 3:
            assert e % 2 == 0; zz = p ** (e // 2); g = (g[0] * zz, g[1] * zz)
        else:
            a, b = two_squares_prime(p)
            for _ in range(e): g = (g[0] * a - g[1] * b, g[0] * b + g[1] * a)
    x, y, z = g[0], g[1], q.denominator
    assert Fr(x * x + y * y, z * z) == q
    return [], (x, y, z)

# ------------------------------------------------------------------ (1) E8 in rStation 67's convention
print('== (1) G = <W(E8), iI> in the convention of rStation 67, Section 3 ==')
EDGES = [(1, 3), (2, 4), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8)]
CI = [[2 if i == j else 0 for j in range(8)] for i in range(8)]
for a, b_ in EDGES: CI[a - 1][b_ - 1] = CI[b_ - 1][a - 1] = -1
I8 = eye(8)
CM = mat(CI)
SGEN = [msub(I8, [[CM[a][j] if c == j else Z for c in range(8)] for a in range(8)]) for j in range(8)]   # I - C e_j e_j^T
def minv(A):
    n = len(A); R, piv = rref([list(A[i]) + eye(n)[i] for i in range(n)]); assert piv == list(range(n))
    return [r[n:] for r in R]
H0 = minv(CM)
assert all(isrational(x) and x[0].denominator == 1 for r in H0 for x in r)
print('C = Cartan matrix with edges', EDGES, '; det C =', ks(det(CM)), '; h0 = C^-1 is integral')
for s in SGEN:
    assert mm(tr(s), mm(H0, s)) == H0 and mm(s, s) == I8 and rank(msub(s, I8)) == 1
print('s_j = I - C e_j e_j^T (j = 1..8): involutions of moving rank 1 preserving h0 (s^T h0 s = h0): True')
BPR = mat([[2, 3, 4, 6, 5, 3, 2, 1], [-1, -1, -2, -2, -1, -1, 0, 0], [-1, -1, -2, -3, -3, -2, -1, 0],
           [0, 0, 0, 0, 0, 0, -1, -1], [0, 0, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 0],
           [-1, -2, -2, -3, -3, -3, -2, -1], [1, 2, 2, 4, 3, 3, 2, 1]])          # rStation 67 (3.1)
bM = msc(IU, BPR)
assert mm(BPR, BPR) == msc(K(-1), I8) and mm(bM, bM) == I8 and mm(tr(BPR), mm(H0, BPR)) == H0
assert rank(msub(bM, I8)) == 4 and rank(msub(bM, msc(K(-1), I8))) == 4
print('B of (3.1): B^2 = -I, B^T h0 B = h0; b = iB: b^2 = I, rank(b - 1) = 4, rank(b + 1) = 4 (moving rank four)')
# roots: orbit of the simple roots C e_j (the -1 eigenvectors of s_j)
simple = [[CM[a][j] for a in range(8)] for j in range(8)]
roots = {tuple(v) for v in simple}; frontier = list(roots)
while frontier:
    nxt = []
    for v in frontier:
        for s in SGEN:
            w = tuple(mv(s, list(v)))
            if w not in roots: roots.add(w); nxt.append(w)
    frontier = nxt
ROOTS = sorted(roots)
assert len(ROOTS) == 240
def h0(x, y): return _dot([conj(a) for a in x], mv(H0, y))        # x^* h0 y
assert all(h0(list(v), list(v)) == K(2) for v in ROOTS)
def refl(al): return [[sub(I8[i][j], mul(al[i], _dot([H0[k][j] for k in range(8)], al))) for j in range(8)] for i in range(8)]
POS = [list(v) for v in ROOTS if next(x for x in v if x != Z)[0] > 0]
REFL = [refl(al) for al in POS]
assert len(POS) == 120 and all(mm(r, r) == I8 and rank(msub(r, I8)) == 1 for r in REFL)
assert all(any(r == s for r in REFL) for s in SGEN)
print('240 roots (orbit of the simple roots), all of h0-norm 2; 120 reflections s_a = I - a a^T h0, containing the s_j')

# ------------------------------------------------------------------ (2) tuples
print('\n== (2) product-one tuples of type (B, B, R^16) ==')
def prod(L):
    P = I8
    for g in L: P = mm(P, g)
    return P
def cfix(g): return rank(msub(g, I8))
def conj_by(g, x):          # x g x^-1 for x in W (x^-1 = h0^-1 x^T h0 ; real orthogonal)
    xinv = mm(minv(H0), mm(tr(x), H0))
    return mm(x, mm(g, xinv))
def random_W(rng, length=60):
    x = I8
    for _ in range(length): x = mm(x, SGEN[rng.randrange(8)])
    return x
def reflection_factorisation(x, rng):
    """x in W(E8): reflections r_1..r_c with x = r_1 ... r_c, c = rank(x - 1) (greedy, randomised order)"""
    out = []; c = cfix(x); y = x
    while c > 0:
        order = list(range(120)); rng.shuffle(order)
        k = next(k for k in order if cfix(mm(REFL[k], y)) == c - 1)
        out.append(REFL[k]); y = mm(REFL[k], y); c -= 1
    assert y == I8 and prod(out) == x
    return out
def hurwitz_scramble(tup, rng, moves=200):
    """random Artin moves sigma_i^{+-1} with i = 1 or 3 <= i <= 17 (they keep the class pattern (B, B, R^16))"""
    t = list(tup)
    for _ in range(moves):
        i = rng.choice([0] + list(range(2, 17)))
        if rng.random() < 0.5:   # sigma_i: (g_i, g_{i+1}) -> (g_i g_{i+1} g_i^-1, g_i)
            t[i], t[i + 1] = mm(t[i], mm(t[i + 1], t[i])), t[i]
        else:                    # sigma_i^-1: (g_i, g_{i+1}) -> (g_{i+1}, g_{i+1}^-1 g_i g_{i+1})
            t[i], t[i + 1] = t[i + 1], mm(t[i + 1], mm(t[i], t[i + 1]))
    return t
T0 = [bM, bM]
for s in SGEN: T0 += [s, s]
TUPLES = [('T0', T0)]
for k in range(1, 5):
    rng = random.Random(20261220 + k)
    b1 = conj_by(bM, random_W(rng)); b2 = conj_by(bM, random_W(rng))
    x = mm(b2, b1)                                  # (b1 b2)^-1, real
    assert all(isrational(e) for r in x for e in r)
    L = reflection_factorisation(x, rng)
    assert len(L) % 2 == 0 and len(L) <= 16
    while len(L) < 16:
        rr = REFL[rng.randrange(120)]; L += [rr, rr]
    TUPLES.append(('T%d' % k, hurwitz_scramble([b1, b2] + L, rng)))
# T5: like T0 but with eight roots whose Gram matrix has many nonzero entries (found by a seeded scratch search;
# fixed here explicitly).  Used for the maximal degeneration in (4).
ROOTS5 = [[1, 0, -1, 1, -1, 1, -1, 0], [1, 0, -1, 0, 1, 0, -1, 0], [0, 0, 0, 0, 1, -1, 0, -1],
          [0, 0, 0, 0, 1, -1, -1, 1], [1, 0, 0, -1, 1, 0, -1, 1], [0, 1, 0, -1, 0, 1, 0, 0],
          [1, 0, -1, 0, 1, -1, 0, 0], [1, -1, 0, 0, 1, -1, 0, 0]]
R5 = [[K(x) for x in al] for al in ROOTS5]
assert all(tuple(al) in roots for al in R5) and rank(R5) == 8
T5 = [bM, bM]
for al in R5: T5 += [refl(al), refl(al)]
TUPLES.append(('T5', T5))
for name, t in TUPLES:
    assert len(t) == 18 and prod(t) == I8
    for j, g in enumerate(t):
        assert mm(ctr(g), mm(H0, g)) == H0 and mm(g, g) == I8
        if j < 2: assert all(e[0] == 0 for r in g for e in r) and cfix(g) == 4      # i-type: g = i w, w real
        else: assert all(isrational(e) for r in g for e in r) and cfix(g) == 1
print('T0 = (b, b, s1, s1, s2, s2, ..., s8, s8) (no search); T1..T4: b1, b2 = conjugates of b by random words in the'
      ' s_j (random.Random(20261220 + k)), a greedy reflection factorisation of (b1 b2)^-1, padding by pairs (r, r), then'
      ' 200 random Artin moves sigma_1, sigma_3..sigma_17 (these stay in one braid orbit)')
print('T5 = (b, b, s_a1, s_a1, ..., s_a8, s_a8) with the linearly independent roots a1..a8 (coordinates as for the roots above):')
for al in ROOTS5: print('   ', al)
print('   Gram matrix (a_k^T h0 a_l):', [[int(h0(a, c)[0]) for c in R5] for a in R5])
print('every tuple: product = 1; every entry h0-unitary and an involution; entries 1, 2 purely imaginary (i-type) with'
      ' c = 4; entries 3..18 real with c = 1: True')

# ------------------------------------------------------------------ GAP
GAP = os.environ.get('GAP', os.path.expanduser('~/opt/gap-4.14.0/gap'))
def gapmat(A):
    def ge(x):
        a, b = x; assert a.denominator == 1 and b.denominator == 1
        return '(%d)+(%d)*E(4)' % (a.numerator, b.numerator)
    return '[' + ','.join('[' + ','.join(ge(x) for x in r) + ']' for r in A) + ']'
gapcode = ['Reset(GlobalMersenneTwister, 20261220);',
           'C := %s;' % str(CI).replace(' ', ''),
           'I8 := IdentityMat(8);',
           'gens := List([1..8], j -> I8 - List([1..8], a -> List([1..8], c -> C[a][j]*I8[j][c])));',
           'W := Group(gens); G := Group(Concatenation(gens, [E(4)*I8]));',
           'B := %s;' % gapmat(BPR), 'b := E(4)*B;',
           'Print("GAP |W| ", Size(W), "\\n"); Print("GAP |G| ", Size(G), "\\n");',
           'Print("GAP B in W ", B in W, "\\n");',
           'ccW := ConjugacyClasses(W); XW := Filtered(ccW, c -> Representative(c)^2 = -I8);',
           'Print("GAP W-classes with w^2=-I ", Length(XW), " sizes ", List(XW, Size), " centralizers ", '
           'List(XW, c -> Size(Centralizer(W, Representative(c)))), "\\n");',
           'Print("GAP B in that class ", ForAll(XW, c -> B in c), "\\n");',
           'ccG := ConjugacyClasses(G); Print("GAP G classes ", Length(ccG), "\\n");',
           'itype := g -> not ForAll(Flat(g), x -> x in Rationals);',
           'XG := Filtered(ccG, c -> itype(Representative(c)) and Representative(c)^2 = I8 and Representative(c) <> I8);',
           'Print("GAP G-classes of i-type involutions ", Length(XG), " sizes ", List(XG, Size), " c ", '
           'List(XG, c -> RankMat(Representative(c) - I8)), " b in it ", ForAll(XG, c -> b in c), "\\n");',
           'Print("GAP |C_G(b)| ", Size(Centralizer(G, b)), "\\n");',
           'RC := Filtered(ccG, c -> RankMat(Representative(c) - I8) = 1);',
           'Print("GAP elements with c=1: classes ", Length(RC), " total ", Sum(RC, Size), " real ", '
           'ForAll(RC, c -> not itype(Representative(c))), " order ", List(RC, c -> Order(Representative(c))), "\\n");']
for name, t in TUPLES:
    gapcode.append('tup := [%s];' % ','.join(gapmat(g) for g in t))
    gapcode.append('Print("GAP %s product ", Product(tup) = I8, " |<tuple>| ", Size(Group(tup)), "\\n");' % name)
gapcode.append('QUIT;')
stamp('before GAP')
res = subprocess.run([GAP, '-q', '-o', '8g'], input='\n'.join(gapcode) + '\n', capture_output=True, text=True, timeout=1800)
gout = [l for l in res.stdout.splitlines() if l.startswith('GAP ')]
stamp('after GAP')
for l in gout: print('  ' + l)
need = ['GAP |W| 696729600', 'GAP |G| 1393459200', 'GAP B in W true',
        'GAP W-classes with w^2=-I 1 sizes [ 15120 ] centralizers [ 46080 ]', 'GAP B in that class true',
        'GAP G classes 224', 'GAP G-classes of i-type involutions 1 sizes [ 15120 ] c [ 4 ] b in it true',
        'GAP |C_G(b)| 92160', 'GAP elements with c=1: classes 1 total 120 real true order [ 2 ]']
need += ['GAP %s product true |<tuple>| 1393459200' % name for name, _ in TUPLES]
for s in need: assert s in gout, s
print('=> B is the unique G-class of imaginary (i-type) involutions; it has c = 4, size 15120, |C_G(b)| = 92160, and'
      ' corresponds to the unique W(E8)-class with w^2 = -I. Every tuple generates G (so V^G = 0, q = 0).')

# Chevalley-Weil and genus
print('\nChevalley-Weil (local exponents mu in [0,1); every entry is an involution, so all nonzero mu are 1/2):')
for name, t in TUPLES:
    cs = [cfix(g) for g in t]
    m = sum(cs) - 16
    ages = [Fr(rank(msub(I8, g)), 2) for g in t]            # multiplicity of -1 times 1/2
    ages_inv = [Fr(rank(msub(I8, g)), 2) for g in t]        # g^-1 = g: same spectrum, exponents 1 - 1/2 = 1/2
    h10a, h10b = sum(ages) - 8, sum(ages_inv) - 8
    assert m == 8 and h10a == 4 and h10b == 4
    print('  %s: c = %s, m = sum c - 2*8 = %d, sum age(g) - 8 = %s, sum age(g^-1) - 8 = %s -> Hodge numbers (4,4)'
          % (name, cs, m, h10a, h10b))
ordG = 1393459200
genus = 1 + Fr(ordG, 2) * (-2 + 18 * Fr(1, 2))
assert genus == 4877107201
print('genus of the G-cover (Riemann-Hurwitz, 18 branch points of inertia order 2): 1 + |G|(-2 + 18/2)/2 =', genus)
print('Hurwitz family dimension r - 3 = 15 < 16 = 4^2 = dim of the U(4,4) period domain: never dominant.')
stamp('part 2')

# ------------------------------------------------------------------ (3) V_par and the cup product
print('\n== (3) parabolic cohomology V_par, cup product S, h = iS, discriminant ==')
class Par:
    def __init__(self, tup):
        self.t = tup; self.r = len(tup)
        self.Q = [I8]
        for g in tup[:-1]: self.Q.append(mm(self.Q[-1], g))
        self.Qi = [minv(q) for q in self.Q]
        self.OM = [msub(I8, g) for g in tup]
        # column basis of im(1 - g_i): pivot columns; preimages e_k
        self.piv = []
        for om in self.OM:
            sel = []
            for k in range(8):
                cols = [[om[a][kk] for a in range(8)] for kk in sel + [k]]
                if rank(cols) > len(sel): sel.append(k)
            self.piv.append(sel)
        self.cols = [[[om[a][k] for a in range(8)] for k in sel] for om, sel in zip(self.OM, self.piv)]
        self.n = sum(len(s) for s in self.piv)
        rel = [[mv(self.Q[i], col)[a] for i in range(self.r) for col in self.cols[i]] for a in range(8)]
        self.Zb = kernel(rel)
        self.cob = [self.u_to_lam(self.coboundary([ONE if k == a else Z for k in range(8)])) for a in range(8)]
        assert rank(self.cob) == 8
        comp = []; cur = list(self.cob)
        for z in self.Zb:
            if rank(cur + [z]) > len(cur): cur.append(z); comp.append(z)
        self.basis = comp
        self.dim = len(comp)
        self.BU = [self.lam_to_u(l) for l in comp]
    def coboundary(self, x): return [vsub(x, mv(g, x)) for g in self.t]            # u_i = (1 - g_i) x
    def lam_to_u(self, lam):
        out = []; p = 0
        for cl in self.cols:
            v = [Z] * 8
            for col in cl: v = vadd(v, vsc(lam[p], col)); p += 1
            out.append(v)
        return out
    def lam_to_a(self, lam):
        out = []; p = 0
        for sel in self.piv:
            v = [Z] * 8
            for k in sel: v[k] = add(v[k], lam[p]); p += 1
            out.append(v)
        return out
    def u_to_lam(self, u):
        lam = []
        for ui, cl in zip(u, self.cols): lam += solve(cl, ui)          # asserts u_i in im(1 - g_i) (parabolic)
        return lam
    def relation(self, u):
        s = [Z] * 8
        for i in range(self.r): s = vadd(s, mv(self.Q[i], u[i]))
        return s
    def cup(self, ua, ub, aa):
        """Severn G34 Lemma 7.2: S(a,b) = sum_i h0(Q_i^-1 F_i + a_i, u^b_i), F_{i+1} = F_i + Q_i u^a_i,
        with (1 - g_i) a_i = u^a_i."""
        F = [Z] * 8; s = Z
        for i in range(self.r):
            assert vsub(aa[i], mv(self.t[i], aa[i])) == ua[i]
            s = add(s, h0(vadd(mv(self.Qi[i], F), aa[i]), ub[i]))
            F = vadd(F, mv(self.Q[i], ua[i]))
        return s
    def coords(self, u):
        lam = self.u_to_lam(u)
        x = solve(self.basis + self.cob, lam)
        return x[:self.dim]

def analyse(name, t):
    P = Par(t)
    print('%s: dim parabolic cocycles = %d, dim coboundaries = 8, dim_K V_par = %d' % (name, len(P.Zb), P.dim))
    assert len(P.Zb) == 16 and P.dim == 8
    for z in P.Zb: assert P.relation(P.lam_to_u(z)) == [Z] * 8
    A = [P.lam_to_a(l) for l in P.basis]
    S = [[P.cup(P.BU[x], P.BU[y], A[x]) for y in range(8)] for x in range(8)]
    for x in range(8):
        for y in range(8): assert S[x][y] == neg(conj(S[y][x]))
    cobU = [P.lam_to_u(l) for l in P.cob]; cobA = [P.lam_to_a(l) for l in P.cob]
    for cu, ca in zip(cobU, cobA):
        for y in range(8): assert P.cup(cu, P.BU[y], ca) == Z and P.cup(P.BU[y], cu, A[y]) == Z
    kers = [kernel(om) for om in P.OM]
    for x in range(8):
        sh = []
        for i in range(18):
            kv = kers[i][(i + x) % len(kers[i])]
            sh.append(vadd(A[x][i], vsc(K(i + 1, x - 3), kv)))
        for y in range(8): assert P.cup(P.BU[x], P.BU[y], sh) == S[x][y]
    H = msc(IU, S)
    sig = hsig(H)
    dH = det(H); assert isrational(dH) and dH != Z
    dh = dH[0]
    delta = dh                                                     # (-1)^n det h with n = 4
    bad, cert = norm_certificate(delta) if delta > 0 else ('negative', None)
    print('   S skew-Hermitian; S = 0 on coboundaries (both slots); S independent of the preimages a_i: True')
    print('   h = iS: signature (pos, neg, zero) =', sig, '; det h =', dh, '=', factor(dh.numerator),
          '/', factor(dh.denominator) if dh.denominator > 1 else 1)
    if cert:
        print('   delta = (-1)^4 det h = (x^2 + y^2)/z^2 with (x, y, z) =', cert, '-> a norm from Q(i): SPLIT')
    else:
        print('   delta = (-1)^4 det h is NOT a norm from Q(i): inert primes with odd valuation', bad)
    assert sig == (4, 4, 0)
    return P, S, A, dh, cert is not None

RESULTS = {}
for name, t in TUPLES:
    RESULTS[name] = analyse(name, t)
    stamp('analyse ' + name)
print('det h over the six tuples:', [str(RESULTS[n][3]) for n, _ in TUPLES], '; all split:',
      all(RESULTS[n][4] for n in RESULTS))
assert all(RESULTS[n][4] for n in RESULTS)

# ------------------------------------------------------------------ free group, Artin action, Fox calculus
R = 18
def red(wd):
    out = []
    for x in wd:
        if out and out[-1] == -x: out.pop()
        else: out.append(x)
    return tuple(out)
def winv(wd): return tuple(-x for x in reversed(wd))
def subst(wd, phi):
    out = []
    for x in wd: out.extend(phi[x] if x > 0 else winv(phi[-x]))
    return red(out)
def compose(phi, psi): return {i: subst(psi[i], phi) for i in psi}
IDA = {i: (i,) for i in range(1, R + 1)}
def artin(i):                           # sigma_i: l_i -> l_i l_{i+1} l_i^{-1}, l_{i+1} -> l_i
    phi = dict(IDA); phi[i] = (i, i + 1, -i); phi[i + 1] = (i,); return phi
def full_twist(a, b):
    blk = IDA
    for i in range(a, b): blk = compose(blk, artin(i))
    phi = IDA
    for _ in range(b - a + 1): phi = compose(phi, blk)
    return phi
def rho_word(tup, wd):
    M = I8
    for x in wd: M = mm(M, tup[x - 1] if x > 0 else minv(tup[-x - 1]))
    return M
def fox(tup, u, wd):
    """u(xy) = u(x) + rho(x) u(y), u(x^-1) = -rho(x)^-1 u(x); u[i-1] = u(l_i)"""
    val = [Z] * 8; M = I8
    for x in wd:
        if x > 0: val = vadd(val, mv(M, u[x - 1])); M = mm(M, tup[x - 1])
        else:
            Ti = minv(tup[-x - 1]); val = vsub(val, mv(mm(M, Ti), u[-x - 1])); M = mm(M, Ti)
    return val
def pullback(tup, u, phi): return [fox(tup, u, phi[i]) for i in range(1, R + 1)]
def push_tuple(tup, phi): return [rho_word(tup, phi[i]) for i in range(1, R + 1)]

for tn, tup in (('T0', T0), ('T5', T5)):
    P0, S0 = RESULTS[tn][0], RESULTS[tn][1]
    print('\n%s: Gram matrix S of the cup product in the computed basis of V_par:' % tn)
    for row in S0: print('   ', ', '.join(ks(e) for e in row))
    for i in range(1, R):
        phi = artin(i); tup2 = push_tuple(tup, phi)
        P2 = Par(tup2)
        PB = [pullback(tup, P0.BU[x], phi) for x in range(8)]
        for x in range(8): assert P2.relation(PB[x]) == [Z] * 8
        AP = [P2.lam_to_a(P2.u_to_lam(PB[x])) for x in range(8)]
        for x in range(8):
            for y in range(8): assert P2.cup(PB[x], PB[y], AP[x]) == S0[x][y]
    print('%s: for every Artin generator sigma_1..sigma_17 the pulled-back cocycles are parabolic cocycles of the moved'
          ' tuple and S_{sigma(g)}(u o sigma, v o sigma) = S_g(u, v) on the basis: True' % tn)
    stamp('artin invariance ' + tn)

# ------------------------------------------------------------------ (4) maximal degeneration of the T0 component
print('\n== (4) maximal degenerations of the Hurwitz components of T0 and T5 ==')
BUB = [(2 * k - 1, 2 * k) for k in range(1, 10)]
TREES = {'caterpillar': BUB + [(1, 4), (1, 6), (1, 8), (1, 10), (1, 12), (1, 14)],
         'balanced': BUB + [(1, 4), (5, 8), (9, 12), (1, 8), (9, 14), (15, 18)]}
def par_dim(mons):
    """dim H^1_par of the sphere with len(mons) holes, monodromies mons (product 1)"""
    Pm = prod(mons); assert Pm == I8
    cols = []
    for i, g in enumerate(mons):
        om = msub(I8, g); sel = []
        for k in range(8):
            c2 = [[om[a][kk] for a in range(8)] for kk in sel + [k]]
            if rank(c2) > len(sel): sel.append(k)
        cols += [(i, [om[a][k] for a in range(8)]) for k in sel]
    Q = [I8]
    for g in mons[:-1]: Q.append(mm(Q[-1], g))
    rel = [[mv(Q[i], v)[a] for (i, v) in cols] for a in range(8)]
    zdim = len(cols) - rank(rel) if cols else 0
    cdim = rank([[x for g in mons for x in vsub(mv(g, e), e)] for e in eye(8)])
    return zdim - cdim
def degeneration(tn, tname, curves):
    tup = dict(TUPLES)[tn]; P0, S0 = RESULTS[tn][0], RESULTS[tn][1]
    assert len(curves) == 15 and len(set(curves)) == 15
    for x in curves:
        for y in curves:
            if x != y:
                assert x[1] < y[0] or y[1] < x[0] or (y[0] <= x[0] and x[1] <= y[1]) or (x[0] <= y[0] and y[1] <= x[1])
    # pants decomposition
    nodes = curves + [(1, R)]; pd = []
    for (a, b) in nodes:
        inner = [cv for cv in curves if a <= cv[0] and cv[1] <= b and cv != (a, b)]
        maxi = [cv for cv in inner if not any(o != cv and o[0] <= cv[0] and cv[1] <= o[1] for o in inner)]
        covered = set(i for cv in maxi for i in range(cv[0], cv[1] + 1))
        children = sorted(maxi + [(i, i) for i in range(a, b + 1) if i not in covered])
        nb = len(children) + (0 if (a, b) == (1, R) else 1)
        assert nb == 3
        mons = [prod(tup[p - 1:q]) for (p, q) in children]
        if (a, b) != (1, R): mons.append(minv(prod(mons)))
        pd.append(par_dim(mons))
    assert len(pd) == 16 and all(x == 0 for x in pd)
    Ns = []; ranks = []
    for (a, b) in curves:
        phi = full_twist(a, b); gm = tuple(range(a, b + 1))
        for i in range(1, R + 1):
            assert phi[i] == (red(gm + (i,) + winv(gm)) if a <= i <= b else (i,))
        assert prod(tup[a - 1:b]) == I8                        # boundary product trivial: the twist fixes the tuple
        assert push_tuple(tup, phi) == tup
        cols = []
        for x in range(8):
            u2 = pullback(tup, P0.BU[x], phi)
            # closed formula: u_i -> u_i + (1 - g_i) u(gamma) for a <= i <= b  (rho(gamma) = 1)
            ug = fox(tup, P0.BU[x], gm)
            closed = [vadd(P0.BU[x][i], vsub(ug, mv(tup[i], ug))) if a - 1 <= i <= b - 1 else P0.BU[x][i] for i in range(R)]
            assert u2 == closed
            cols.append(P0.coords(u2))
        T = [[cols[k][rr] for k in range(8)] for rr in range(8)]
        assert mm(mm(ctr(T), S0), T) == S0                      # T preserves S
        N = msub(T, I8)
        assert iszero(mm(N, N))                                 # T unipotent, log T = N
        Ns.append(N); ranks.append(rank(N))
    # (H1)
    for N1 in Ns:
        for N2 in Ns: assert iszero(mm(N1, N2))
    # (H2)
    Nsum = zeros(8)
    for N in Ns: Nsum = madd(Nsum, N)
    colsI = [[N[rr][cc] for rr in range(8)] for N in Ns for cc in range(8)]
    Ibasis = rref([c for c in colsI if any(x != Z for x in c)])[0]
    assert len(Ibasis) == 4 and rank(Nsum) == 4
    assert rank(Ibasis + [[Nsum[rr][cc] for rr in range(8)] for cc in range(8)]) == 4     # im N = sum im N_e
    for N in Ns:
        for v in Ibasis: assert mv(N, v) == [Z] * 8
    for v in Ibasis:
        for w in Ibasis: assert _dot([conj(a) for a in v], mv(S0, w)) == Z
    # skew-adjointness and (H3)
    sigs = []; tot = zeros(8)
    for N in Ns:
        assert madd(mm(ctr(N), S0), mm(S0, N)) == zeros(8)
        beta = mm(S0, N)                                        # Hermitian form (x, y) -> S(x, N y) = x^* S N y
        assert ctr(beta) == beta
        sigs.append(hsig(beta)); tot = madd(tot, beta)
    sig_tot = hsig(tot)
    assert len(set(s[0] == 0 for s in sigs)) == 1 and (sig_tot in [(0, 4, 4), (4, 0, 4)])
    semidef = 'negative' if sig_tot[0] == 0 else 'positive'
    assert all((s[0] == 0) if semidef == 'negative' else (s[1] == 0) for s in sigs)
    # (H4)
    kspan = rank([[x for r in N for x in r] for N in Ns])
    qspan = qrank([[q for r in N for x in r for q in x] for N in Ns])
    print('%s, %s tree, curves %s' % (tn, tname, curves))
    print('   16 pairs of pants, parabolic H^1 of V on each = 0: True')
    print('   every full twist fixes %s (trivial boundary products); Fox-calculus pullback = closed formula; T_e preserves S;'
          ' N_e = T_e - 1 with N_e^2 = 0' % tn)
    print('   rk_K N_e =', ranks)
    print('   (H1) N_e N_f = 0 for all 15 x 15 pairs: True')
    print('   (H2) I = sum im N_e = im(sum N_e) has K-dim 4, is totally isotropic for S, and N_e(I) = 0: True')
    print('   (H3) Hermitian forms S(x, N_e y): signatures', sigs, '; sum:', sig_tot, '(%s semidefinite, sum definite on V/I)' % semidef)
    print('   (H4) dim_K span{N_e} =', kspan, '; dim_Q span{N_e} =', qspan)
    assert kspan == qspan
    return kspan
SPANS = {}
for tn in ('T0', 'T5'):
    for tname, curves in TREES.items():
        SPANS[(tn, tname)] = degeneration(tn, tname, curves)
        stamp('tree %s %s' % (tn, tname))
print('spans of the fifteen logarithms:', SPANS)
assert SPANS == {('T0', 'caterpillar'): 14, ('T0', 'balanced'): 13, ('T5', 'caterpillar'): 15, ('T5', 'balanced'): 15}
print('=> for T5, at both maximal degenerations the fifteen logarithms are linearly independent; with (H1)-(H2) and the'
      ' several-variable nilpotent orbit theorem the period map of the Hurwitz component of T5 has rank 15 at points'
      ' near the boundary (argument in the note); the image is 15-dimensional, a hypersurface germ in the 16-dim domain.'
      ' For T0 these two degenerations only give the lower bounds 14 and 13 (no conclusion about T0 beyond rank >= 14).')
print('   An isotropic K-subspace of dim 4 in the nondegenerate 8-dim space: h is hyperbolic, delta = det h is a norm'
      ' (consistent with (3)).')

# ------------------------------------------------------------------ (5) rStation 67 Section 4: flats on E_+
print('\n== (5) rStation 67, Section 4: hyperplanes and flats on E_+ = ker(b - 1) ==')
Ep = kernel(msub(bM, I8))
assert len(Ep) == 4
funcs = []
for al in ROOTS:
    al = list(al)
    funcs.append([_dot([conj(a) for a in al], mv(H0, e)) for e in Ep])    # alpha^T h0 restricted to E_+
assert all(any(x != Z for x in f) for f in funcs)
def normalize(f):
    p = next(x for x in f if x != Z); ip = inv(p); return tuple(mul(ip, x) for x in f)
hyp = {}
for f in funcs: hyp.setdefault(normalize(f), 0); hyp[normalize(f)] += 1
assert len(hyp) == 60 and set(hyp.values()) == {4}
H = list(hyp)
def key(rows):
    Rr, _ = rref([list(r) for r in rows]); return tuple(tuple(r) for r in Rr)
f2 = {}
for i in range(60):
    for j in range(i + 1, 60):
        k = key([H[i], H[j]]); f2[k] = 1
assert all(len(k) == 2 for k in f2)
f3 = {}
for k in f2:
    for h_ in H:
        if rank(list(k) + [h_]) == 3: f3[key(list(k) + [h_])] = 1
f4 = {key(list(k) + [h_]) for k in f3 for h_ in H if rank(list(k) + [h_]) == 4}
counts = [1, len(H), len(f2), len(f3), len(f4)]
print('the 240 roots restrict to nonzero functionals on E_+ (dim_K 4); distinct hyperplanes:', len(H),
      ', roots per hyperplane:', sorted(set(hyp.values())))
print('flats by codimension 0..4:', counts, '; total', sum(counts))
assert counts == [1, 60, 710, 1500, 1]
stamp('flats')
print('\nALL ASSERTIONS PASSED')
