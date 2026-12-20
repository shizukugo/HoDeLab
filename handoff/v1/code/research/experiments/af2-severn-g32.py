"""AF.2 -- exact checks of B. Severn, 'Algebraicity of Weil classes on abelian sixfolds of Weil type for
Q(sqrt-3) with discriminant -2' (hexagon:2610.00246v3, draft 0.16, 21 Oct 2026; unrefereed), retrieved 2026-12-19
from https://hexagonmath.org/pdf/2610.00246v3 .

Run (from the repository root; Python 3.9 + python-flint 0.6.0; about 2 minutes):
    python3 research/experiments/af2-severn-g32.py > research/experiments/af2-severn-g32.out

Part A (discriminant, Prop. 6.3 of the preprint), independent of Severn's cup-product formula (his Lemma 6.2):
  A1  the group G = <r1, r2, x, y> of Severn's Appendix A: order, centre, reflections, absolute irreducibility;
  A2  Chevalley-Weil: multiplicity 6 and Hodge numbers (3,3) of rho for 6 x R1, 6 x R2, 1 x I;
  A3  the G-set of the 240 roots (S = Stab(v), |S| = 648), an orbital (Hecke) operator A with
      A = -9 sqrt(-3) on rho, and the proof (charpoly) that dim rho^S = 1;
  A4  the four classes of permutation monodromies of the degree-6 map phi;
  A5  for each class, an explicit cell complex of the curve C_0/S (degree 1440 over P^1_z, six branch points),
      an integral homology basis with its intersection form, the Hecke action, V = rho + rho-bar part of
      H_1(C_0/S, Q) (Q-dim 12, = H_1(A_rho(C_0)) up to isogeny and a positive rational multiple of the polarization),
      and det_K of h(x, y) = E(theta x, y) + sqrt(-3) E(x, y) with its class modulo norms from K;
  A6  controls of the same pipeline on two cyclic covers with known answers (nonsplit / split).
Part B (period-map rank, Prop. 5.9 of the preprint): Severn's isomonodromic jet computation re-implemented
  from the text of Section 5, in exact arithmetic modulo primes p at which P5 and P-7 split completely
  (reduction at a degree-1 prime of the splitting field; every inversion is checked to be of a p-unit, so a
  nonzero coefficient mod p is nonzero in characteristic 0).  Outputs: rank M(0) mod p, the theta-adic Smith
  invariants of M(theta), the valuations of the ten 9 x 9 minors, the base-independent ratios c_j / c_0
  compared with Severn's exact values, and the first-order Schur complement along the pullback tangent.
All arithmetic is exact (Fractions, flint fmpz/fmpq/nmod).  Deterministic (no randomness).
"""
import sys, time, itertools, importlib.util, math
from fractions import Fraction as Fr
from collections import Counter, defaultdict
import flint

T0 = time.time()
def stamp():
    # elapsed time goes to stderr only, so that stdout is byte-for-byte reproducible
    print('[elapsed %.1fs]' % (time.time() - T0), file=sys.stderr)
    return ''

# ---------------------------------------------------------------------------------------------
# Q(w), w = e^{2 pi i/3}, w^2 = -1 - w.  Elements: pairs (a, b) = a + b w with Fraction entries.
# Group elements are stored scaled by 3: 32-tuples of ints (A_ij, B_ij) with entry (A + B w)/3.
# ---------------------------------------------------------------------------------------------
ZK = (Fr(0), Fr(0)); ONEK = (Fr(1), Fr(0)); WK = (Fr(0), Fr(1))
def kadd(x, y): return (x[0] + y[0], x[1] + y[1])
def ksub(x, y): return (x[0] - y[0], x[1] - y[1])
def kmul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0] - x[1]*y[1])
def kconj(x): return (x[0] - x[1], -x[1])
def knorm(x): return x[0]*x[0] - x[0]*x[1] + x[1]*x[1]
def kinv(x):
    n = knorm(x); c = kconj(x)
    return (c[0]/n, c[1]/n)
def to_sqrt(x):
    """a + b w  ->  (re, im) with a + b w = re + im sqrt(-3)."""
    return (x[0] - x[1]/2, x[1]/2)

# Severn, Appendix A (p. 30-31): r1, r2, x, y with entries written (A + B w)/3 as (A, B).
R1 = [[(2,1),(1,2),(0,0),(-1,-2)], [(-2,-1),(2,1),(0,0),(1,-1)], [(0,0),(0,0),(3,0),(0,0)], [(2,1),(1,-1),(0,0),(2,1)]]
R2 = [[(1,-1),(1,2),(1,2),(0,0)], [(1,-1),(1,-1),(-2,-1),(0,0)], [(1,-1),(-2,-1),(1,-1),(0,0)], [(0,0),(0,0),(0,0),(3,0)]]
XM = [[(-3,0),(0,0),(0,0),(0,0)], [(0,0),(-2,-1),(-1,-2),(1,-1)], [(0,0),(2,1),(-2,-1),(2,1)], [(0,0),(-2,-1),(-1,1),(1,2)]]
YM = [[(-1,1),(0,0),(-2,-1),(-2,-1)], [(0,0),(-1,1),(1,-1),(-1,1)], [(1,-1),(-2,-1),(-2,-1),(0,0)], [(1,-1),(2,1),(0,0),(-2,-1)]]
GENS = {'r1': R1, 'r2': R2, 'x': XM, 'y': YM}

def enc(M): return tuple(c for row in M for e in row for c in e)
def gmul(P, Q):
    """product of two scaled-by-3 matrices (32-tuples)."""
    out = []
    for i in range(4):
        for j in range(4):
            A = B = 0
            for k in range(4):
                a1, b1 = P[8*i + 2*k], P[8*i + 2*k + 1]
                a2, b2 = Q[8*k + 2*j], Q[8*k + 2*j + 1]
                A += a1*a2 - b1*b2
                B += a1*b2 + b1*a2 - b1*b2
            assert A % 3 == 0 and B % 3 == 0
            out += [A // 3, B // 3]
    return tuple(out)
def dec(P): return [[(Fr(P[8*i + 2*j], 3), Fr(P[8*i + 2*j + 1], 3)) for j in range(4)] for i in range(4)]
ID = enc([[(3, 0) if i == j else (0, 0) for j in range(4)] for i in range(4)])

def kmat_mul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    out = []
    for i in range(n):
        row = []
        for j in range(p):
            s = ZK
            for k in range(m): s = kadd(s, kmul(A[i][k], B[k][j]))
            row.append(s)
        out.append(row)
    return out
def kmat_rank(M):
    M = [list(r) for r in M]; rows, cols = len(M), len(M[0]); r = 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c] != ZK), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        iv = kinv(M[r][c]); M[r] = [kmul(iv, e) for e in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != ZK:
                f = M[i][c]; M[i] = [ksub(M[i][j], kmul(f, M[r][j])) for j in range(cols)]
        r += 1
    return r
def kmat_kernel(M):
    M = [list(r) for r in M]; rows, cols = len(M), len(M[0]); r = 0; piv = []
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c] != ZK), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        iv = kinv(M[r][c]); M[r] = [kmul(iv, e) for e in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != ZK:
                f = M[i][c]; M[i] = [ksub(M[i][j], kmul(f, M[r][j])) for j in range(cols)]
        piv.append(c); r += 1
    out = []
    for f in [c for c in range(cols) if c not in piv]:
        v = [ZK] * cols; v[f] = ONEK
        for i, c in enumerate(piv): v[c] = (-M[i][f][0], -M[i][f][1])
        out.append(tuple(v))
    return out
def kdet(M):
    M = [list(r) for r in M]; n = len(M); d = ONEK
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != ZK), None)
        if p is None: return ZK
        if p != c: M[c], M[p] = M[p], M[c]; d = (-d[0], -d[1])
        d = kmul(d, M[c][c]); iv = kinv(M[c][c])
        for i in range(c + 1, n):
            if M[i][c] != ZK:
                f = kmul(M[i][c], iv); M[i] = [ksub(M[i][j], kmul(f, M[c][j])) for j in range(n)]
    return d
def eye_minus(M, lam):
    return [[ksub(M[i][j], lam) if i == j else M[i][j] for j in range(4)] for i in range(4)]

ae1 = None
def load_ae1(root):
    global ae1
    spec = importlib.util.spec_from_file_location('ae1', root + '/research/experiments/ae1-invariants.py')
    ae1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(ae1)

def perm_cycles(p):
    seen = [False] * len(p); out = []
    for s in range(len(p)):
        if seen[s]: continue
        L, t = 0, s
        while not seen[t]: seen[t] = True; t = p[t]; L += 1
        out.append(L)
    return out
def compose(p, q):            # (p o q)(i) = p(q(i))
    return [p[q[i]] for i in range(len(q))]
def pinv(p):
    out = [0] * len(p)
    for i, j in enumerate(p): out[j] = i
    return out

# ============================== A1: the group ==============================
def part_group():
    print('== A1. The group G = <r1, r2, x, y> (Severn Appendix A matrices) ==')
    g = {k: enc(v) for k, v in GENS.items()}
    M = {k: dec(v) for k, v in g.items()}
    prod = gmul(gmul(gmul(g['r1'], g['r2']), g['x']), g['y'])
    assert prod == ID
    print('r1 r2 x y = 1:', prod == ID)
    I4 = dec(ID)
    for k, A in M.items():
        Ah = [[kconj(A[j][i]) for j in range(4)] for i in range(4)]
        assert kmat_mul(Ah, A) == I4
    print('all four matrices unitary for the standard Hermitian form: True')
    W2 = kmul(WK, WK)
    # eigen-structure, exactly over Q(w)
    r1m, r2m, xm, ym = M['r1'], M['r2'], M['x'], M['y']
    x2 = kmat_mul(xm, xm)
    facts = {
        'rank(r1-1)=1, det r1 = w': kmat_rank(eye_minus(r1m, ONEK)) == 1 and kdet(r1m) == WK,
        'rank(r2-1)=1, det r2 = w^2': kmat_rank(eye_minus(r2m, ONEK)) == 1 and kdet(r2m) == W2,
        'x^2 has eigenvalues (1,1,-1,-1): x^4=1, rank(x^2-1)=2, rank(x^2+1)=2': kmat_mul(x2, x2) == I4 and kmat_rank(eye_minus(x2, ONEK)) == 2 and kmat_rank(eye_minus(x2, (Fr(-1), Fr(0)))) == 2,
        'x has eigenvalues (i,-1,-1,-i): rank(x+1)=2 and tr x = -2 (with x^2 as above)': kmat_rank(eye_minus(xm, (Fr(-1), Fr(0)))) == 2,
        'y has eigenvalues (w,w,w^2,w^2): y^3=1, rank(y-w)=2, rank(y-w^2)=2': kmat_mul(kmat_mul(ym, ym), ym) == I4 and kmat_rank(eye_minus(ym, WK)) == 2 and kmat_rank(eye_minus(ym, W2)) == 2,
    }
    trx = ZK
    for i in range(4): trx = kadd(trx, xm[i][i])
    assert trx == (Fr(-2), Fr(0))
    for k, v in facts.items():
        print('  %s: %s' % (k, v)); assert v
    # conjugacy-class dimensions in GL_4(C): 16 - sum (eigenvalue multiplicities)^2
    cd = {'r1': 16 - (9 + 1), 'r2': 16 - (9 + 1), 'x': 16 - (1 + 4 + 1), 'y': 16 - (4 + 4)}
    print('  GL4 class dimensions r1, r2, x, y:', cd, 'sum', sum(cd.values()), '= 2(4^2-1) = 30:', sum(cd.values()) == 30)
    assert sum(cd.values()) == 30
    # absolute irreducibility: the Q-span of the group generated is M_4(K) (Q-dimension 32)
    def qvec(P): return [Fr(c) for c in P]
    basis = []; piv = {}
    def add(vec):
        v = list(vec)
        for c, (row) in piv.items():
            if v[c]:
                f = v[c]; v = [a - f*b for a, b in zip(v, row)]
        nz = next((i for i, a in enumerate(v) if a), None)
        if nz is None: return False
        f = v[nz]; v = [a / f for a in v]
        for c in list(piv):
            if piv[c][nz]:
                ff = piv[c][nz]; piv[c] = [a - ff*b for a, b in zip(piv[c], v)]
        piv[nz] = v; return True
    frontier = [ID]; add(qvec(ID)); seen = {ID}
    while frontier and len(piv) < 32:
        nxt = []
        for P in frontier:
            for k in ('r1', 'r2', 'x'):
                Q = gmul(P, g[k])
                if Q not in seen:
                    seen.add(Q)
                    if add(qvec(Q)): nxt.append(Q)
        frontier = nxt
    print('  Q-dimension of the Q-algebra generated by r1, r2, x:', len(piv), '(= dim_Q M_4(K) = 32: absolutely irreducible)')
    assert len(piv) == 32
    # enumerate the group
    elems = {ID}; frontier = [ID]
    while frontier:
        nxt = []
        for P in frontier:
            for k in ('r1', 'r2', 'x', 'y'):
                Q = gmul(P, g[k])
                if Q not in elems:
                    elems.add(Q); nxt.append(Q)
        frontier = nxt
    order = len(elems)
    scal = [P for P in elems if all(P[2*(4*i + j)] == 0 and P[2*(4*i + j) + 1] == 0 for i in range(4) for j in range(4) if i != j) and len({(P[2*5*i], P[2*5*i + 1]) for i in range(4)}) == 1]
    def is_refl(P):
        A = dec(P)
        if P == ID: return False
        B = eye_minus(A, ONEK)
        return all(ksub(kmul(B[i][j], B[k][l]), kmul(B[i][l], B[k][j])) == ZK for i in range(4) for k in range(i + 1, 4) for j in range(4) for l in range(j + 1, 4))
    refl = [P for P in elems if is_refl(P)]
    orders = Counter()
    for P in refl:
        Q, o = P, 1
        while Q != ID: Q = gmul(Q, P); o += 1
        orders[o] += 1
    print('  |G| =', order, '; centre (scalar matrices) order', len(scal), '; |G/Z| =', order // len(scal))
    print('  reflections in G:', len(refl), 'by order', dict(orders))
    assert order == 155520 and len(scal) == 6 and len(refl) == 80
    # subgroup generated by the reflections
    sub = {ID}; frontier = [ID]
    rg = sorted(refl)[:8]
    while frontier:
        nxt = []
        for P in frontier:
            for Rr in rg:
                Q = gmul(P, Rr)
                if Q not in sub:
                    sub.add(Q); nxt.append(Q)
        frontier = nxt
    print('  order of the subgroup generated by 8 of the reflections:', len(sub), '(= |G|: G is a complex reflection group generated by order-3 reflections)')
    assert len(sub) == order
    print(stamp())
    return g, M, elems

# ============================== A2: Chevalley-Weil ==============================
def part_cw():
    print('== A2. Multiplicity and Hodge numbers of rho on H^1(C) (13 branch points: 6 x R1, 6 x R2, 1 x I) ==')
    # c_rho(g) = rank(rho(g) - 1); ages from eigenvalues e^{2 pi i a}, 0 <= a < 1
    data = [('R1', 6, 1, [Fr(1, 3), 0, 0, 0]), ('R2', 6, 1, [Fr(2, 3), 0, 0, 0]), ('I', 1, 2, [0, 0, Fr(1, 2), Fr(1, 2)])]
    d = 4
    m = -2 * d + sum(k * c for _, k, c, _ in data)
    age = lambda ev: sum(Fr(a) for a in ev)
    inv = lambda ev: [(-Fr(a)) % 1 for a in ev]
    h_age_ginv = sum(k * age(inv(ev)) for _, k, _, ev in data) - d
    h_age_g = sum(k * age(ev) for _, k, _, ev in data) - d
    print('  m_rho = -2d + sum_j rank(g_j - 1) =', m)
    print('  sum_j age(g_j^{-1}) - d =', h_age_ginv, '; sum_j age(g_j) - d =', h_age_g, '(the two Chevalley-Weil conventions; they agree)')
    assert m == 6 and h_age_ginv == 3 and h_age_g == 3
    print('  => rho has multiplicity 6 with Hodge numbers (3,3) in either convention; Weil type (3,3) for K = Q(sqrt-3)')
    gC = 1 + Fr(155520, 2) * (-2 + 12 * Fr(2, 3) + Fr(1, 2))
    print('  genus of C (Riemann-Hurwitz, |G| = 155520):', gC)
    assert gC == 505441
    return m

# ============================== A3: roots, Hecke operator ==============================
def part_roots(M):
    print('== A3. The G-set of roots, the subgroup S = Stab(v), and the Hecke operator ==')
    def mv(A, v):
        return tuple(kadd(kadd(kmul(A[i][0], v[0]), kmul(A[i][1], v[1])), kadd(kmul(A[i][2], v[2]), kmul(A[i][3], v[3]))) for i in range(4))
    ker = kmat_kernel(eye_minus(M['r1'], WK))
    assert len(ker) == 1
    v0 = ker[0]
    idx = {v0: 0}; roots = [v0]; i = 0
    while i < len(roots):
        for k in ('r1', 'r2', 'x', 'y'):
            u = mv(M[k], roots[i])
            if u not in idx: idx[u] = len(roots); roots.append(u)
        i += 1
    n = len(roots)
    P = {k: [idx[mv(M[k], u)] for u in roots] for k in ('r1', 'r2', 'x', 'y')}
    P['x2'] = compose(P['x'], P['x'])
    print('  v = eigenvector of r1 for w:', [tuple(map(str, c)) for c in v0])
    print('  |G.v| =', n, '; so |S| = |Stab_G(v)| =', 155520 // n)
    assert n == 240
    for k in ('r1', 'r2', 'x2', 'x', 'y'):
        print('  cycle type on roots of', k, dict(sorted(Counter(perm_cycles(P[k])).items())))
    def h(u, w):
        s = ZK
        for a, b in zip(u, w): s = kadd(s, kmul(kconj(a), b))
        return s
    target = (Fr(1), Fr(2))                 # orbital {(u, w) : h(u, w) = 1 + 2w}
    A = [[j for j in range(n) if h(roots[i], roots[j]) == target] for i in range(n)]
    assert all(len(r) == 27 for r in A)
    # A commutes with the generators (h is G-invariant)
    for k in ('r1', 'r2', 'x', 'y'):
        p = P[k]
        assert all(sorted(p[j] for j in A[i]) == sorted(A[p[i]]) for i in range(n))
    # eigenvalue of A on the copy of rho: Psi(w) = (h(u, w))_u
    wv = (ONEK, (Fr(2), Fr(1)), (Fr(-1), Fr(3)), (Fr(5), Fr(0)))
    psi = [h(u, wv) for u in roots]
    img = []
    for i in range(n):
        s = ZK
        for j in A[i]: s = kadd(s, psi[j])
        img.append(s)
    i0 = next(i for i in range(n) if psi[i] != ZK)
    lam = kmul(img[i0], kinv(psi[i0]))
    assert all(img[i] == kmul(lam, psi[i]) for i in range(n))
    print('  orbital operator A (h(u,w) = 1 + 2w, 27 entries per row) commutes with G; on the copy Psi(K^4) of rho it is lambda =',
          lam, '= %s + %s sqrt(-3)' % tuple(map(str, to_sqrt(lam))))
    assert to_sqrt(lam) == (0, -9)
    Am = flint.fmpz_mat(n, n)
    for i in range(n):
        for j in A[i]: Am[i, j] = 1
    fac = Am.charpoly().factor()[1]
    print('  charpoly of A on Q[roots]: ' + ' * '.join('(%s)^%d' % (f, e) for f, e in fac))
    mult = [e for f, e in fac if str(f) == 'x^2 + 243']
    assert mult == [4]
    print('  (x^2 + 243) has multiplicity 4: the lambda-eigenspace of A on C[roots] has dim 8 = 4 + 4, so rho and rho-bar each occur once,')
    print('  i.e. dim rho^S = 1, and on any H_1(C/S) the operator theta = -A/9 acts on the rho + rho-bar part by +-sqrt(-3).')
    print(stamp())
    return roots, P, A

# ============================== A4: permutation monodromy of phi ==============================
def part_phi_perms():
    print('== A4. Product-one transitive tuples (pi0, pi1, pi2, pi_inf) in S6 of types [4,2], [2,1^4], [2,1^4], [3,3] ==')
    S6 = list(itertools.permutations(range(6)))
    ctype = lambda p: tuple(sorted(perm_cycles(list(p))))
    c42 = [list(p) for p in S6 if ctype(p) == (2, 4)]
    tr = [list(p) for p in S6 if ctype(p) == (1, 1, 1, 1, 2)]
    tuples = []
    for a in c42:
        for b in tr:
            ab = compose(a, b)
            for c in tr:
                d = pinv(compose(ab, c))           # a o b o c o d = id
                if ctype(d) != (3, 3): continue
                # transitivity
                orb = {0}; fr = [0]
                while fr:
                    i = fr.pop()
                    for p in (a, b, c):
                        if p[i] not in orb: orb.add(p[i]); fr.append(p[i])
                if len(orb) == 6: tuples.append((tuple(a), tuple(b), tuple(c), tuple(d)))
    seen = set(); reps = []
    for t in tuples:
        if t in seen: continue
        reps.append(t)
        for s in S6:
            si = pinv(list(s))
            seen.add(tuple(tuple(compose(compose(list(s), list(p)), si)) for p in t))
    print('  labelled tuples:', len(tuples), '; classes under simultaneous S6-conjugation:', len(reps), '; orbit sizes all 720:', len(tuples) == 720 * len(reps))
    assert len(tuples) == 2880 and len(reps) == 4
    def cyc(p):
        p = list(p); seen = set(); out = []
        for s in range(6):
            if s in seen or p[s] == s: continue
            c = [s]; seen.add(s); t = p[s]
            while t != s: c.append(t); seen.add(t); t = p[t]
            out.append('(' + ','.join(str(z + 1) for z in c) + ')')
        return ''.join(out)
    for t in reps: print('  class rep (pi0, pi1, pi2, pi_inf) =', tuple(cyc(p) for p in t))
    return reps

# ============================== A5: cell model of C/S over P^1_z ==============================
def surface(tup):
    """tup: permutations g_0..g_{r-1} of range(n) with g_0 o g_1 o ... o g_{r-1} = id.
    Base: polygon through p_0..p_{r-1}; inner disc (sheet labels x), outer disc (labels tau_j(x) across edge j),
    tau_j = g_0 o ... o g_j; local monodromy at p_j is g_j.  Returns genus, integral cycle basis (walks),
    the push-off cochain matrix X (as sparse rows) and the intersection matrix G = A X."""
    r, n = len(tup), len(tup[0])
    acc = list(range(n))
    for g_ in tup: acc = compose(acc, g_)
    assert acc == list(range(n))
    tau = []; acc = list(range(n))
    for g_ in tup: acc = compose(acc, g_); tau.append(acc)
    taui = [pinv(t) for t in tau]
    orbit_id = []
    vid = {}
    for j in range(r):
        lab = [-1] * n
        for s in range(n):
            if lab[s] >= 0: continue
            t = s
            while lab[t] < 0: lab[t] = s; t = tup[j][t]
        orbit_id.append(lab)
        for s in range(n): vid.setdefault((j, lab[s]), len(vid))
    E = r * n
    eid = lambda j, x: j * n + x
    start = [0] * E; end = [0] * E
    for j in range(r):
        for x in range(n):
            start[eid(j, x)] = vid[(j, orbit_id[j][x])]
            end[eid(j, x)] = vid[((j + 1) % r, orbit_id[(j + 1) % r][x])]
    faces = [[(eid(j, x), 1) for j in range(r)] for x in range(n)]
    faces += [[(eid(j, taui[j][yy]), -1) for j in range(r - 1, -1, -1)] for yy in range(n)]
    for f in faces:                                # boundary is a closed walk
        L = len(f)
        for t in range(L):
            e1, s1 = f[t]; e2, s2 = f[(t + 1) % L]
            assert (end[e1] if s1 == 1 else start[e1]) == (start[e2] if s2 == 1 else end[e2])
    Vn, Fn = len(vid), 2 * n
    chi = Vn - E + Fn
    genus = (2 - chi) // 2
    harr = lambda e_, s: (e_, 1) if s == 1 else (e_, 0)
    hlea = lambda e_, s: (e_, 0) if s == 1 else (e_, 1)
    succ = {}
    for f in faces:
        L = len(f)
        for t in range(L):
            ho, hi = hlea(*f[(t + 1) % L]), harr(*f[t])
            assert ho not in succ
            succ[ho] = hi
    vert = lambda hh: end[hh[0]] if hh[1] else start[hh[0]]
    seen, per_vertex = set(), Counter()
    for hh in succ:
        if hh in seen: continue
        z = hh
        while z not in seen:
            seen.add(z); assert vert(z) == vert(hh); z = succ[z]
        per_vertex[vert(hh)] += 1
    assert len(per_vertex) == Vn and all(c == 1 for c in per_vertex.values())   # each vertex link is one circle: closed surface
    adj = [[] for _ in range(Vn)]
    for e_ in range(E):
        adj[start[e_]].append((e_, end[e_], 1)); adj[end[e_]].append((e_, start[e_], -1))
    parent, order = {0: None}, [0]
    for v in order:
        for e_, w, s in adj[v]:
            if w not in parent: parent[w] = (e_, v, s); order.append(w)
    assert len(parent) == Vn                       # connected
    tree = {p[0] for p in parent.values() if p}
    edge_faces = defaultdict(list)
    for fi, f in enumerate(faces):
        for e_, s in f: edge_faces[e_].append(fi)
    fparent, forder = {0: None}, [0]
    for fi in forder:
        for e_, s in faces[fi]:
            if e_ in tree: continue
            other = [z for z in edge_faces[e_] if z != fi][0]
            if other not in fparent: fparent[other] = e_; forder.append(other)
    cotree = {z for z in fparent.values() if z is not None}
    left = [z for z in range(E) if z not in tree and z not in cotree]
    assert len(left) == 2 * genus
    depth = {0: 0}
    for v in order[1:]: depth[v] = depth[parent[v][1]] + 1
    def tree_path(u, w):
        up, down = [], []
        while u != w:
            if depth[u] >= depth[w]:
                e_, pu, s = parent[u]; up.append((e_, -s)); u = pu
            else:
                e_, pw, s = parent[w]; down.append((e_, s)); w = pw
        return up + down[::-1]
    basis = [[(z, 1)] + tree_path(end[z], start[z]) for z in left]
    g2 = len(basis)
    Xrows = defaultdict(lambda: defaultdict(int))       # X[e][b]
    for b, walk in enumerate(basis):
        L = len(walk)
        for t in range(L):
            hi, ho = harr(*walk[t]), hlea(*walk[(t + 1) % L])
            z = succ[ho]
            while z != hi:
                Xrows[z[0]][b] += 1 if z[1] else -1
                z = succ[z]
    Gm = flint.fmpz_mat(g2, g2)
    for a, walk in enumerate(basis):
        acc = defaultdict(int)
        for e_, s in walk:
            for b, val in Xrows.get(e_, {}).items(): acc[b] += s * val
        for b, val in acc.items():
            if val: Gm[a, b] = val
    assert Gm.transpose() == -Gm
    dG = Gm.det()
    assert abs(dG) == 1
    return dict(genus=genus, n=n, r=r, E=E, V=Vn, basis=basis, X=Xrows, G=Gm, eid=eid)

def hecke_on_H1(S, A, nroots, nsheet):
    """Matrix (rows = images of basis classes) of the correspondence A (x) id_sheets on H_1, in the cycle basis."""
    basis, Xr, Gm, eid, n = S['basis'], S['X'], S['G'], S['eid'], S['n']
    g2 = len(basis)
    W = flint.fmpz_mat(g2, g2)
    for a, walk in enumerate(basis):
        chain = defaultdict(int)
        for e_, s in walk:
            j, xx = divmod(e_, n)
            u, k = divmod(xx, nsheet)
            for u2 in A[u]:
                chain[eid(j, u2 * nsheet + k)] += s
        acc = defaultdict(int)
        for e_, c in chain.items():
            if c:
                for b, val in Xr.get(e_, {}).items(): acc[b] += c * val
        for b, val in acc.items():
            if val: W[a, b] = val
    # row a of W = (E(A basis_a, basis_b))_b ;  A basis_a = sum_k alpha_k basis_k  =>  W = Alpha G
    Gq = flint.fmpq_mat(Gm)
    Alpha = flint.fmpq_mat(W) * Gq.inv()
    for i in range(g2):
        for j in range(g2):
            assert Alpha[i, j].q == 1
    return flint.fmpz_mat([[int(Alpha[i, j].p) for j in range(g2)] for i in range(g2)])

def lin_rank(rows):
    if not rows: return 0
    return flint.fmpq_mat(len(rows), len(rows[0]), [x for r_ in rows for x in r_]).rank()

def weil_form(S, THq, Nm):
    """V = left kernel of the integer matrix Nm on H_1 (row vectors); theta = THq (rational, rows = images) acts on V
    with theta^2 = -3.  Returns det_K h for h(x, y) = E(theta x, y) + sqrt(-3) E(x, y), the K-signature and the
    signature of the Q-form E(theta x, y)."""
    Gm = S['G']; g2 = Gm.nrows()
    K, nul = Nm.transpose().nullspace()
    Vb = [[int(K[i, c]) for i in range(g2)] for c in range(nul)]
    assert nul == 12, nul
    Gq = flint.fmpq_mat(Gm)
    row = lambda v: flint.fmpq_mat(1, g2, v)
    th = lambda v: [x for x in (row(v) * THq).entries()]
    Ef = lambda u, v: (row(u) * Gq * row(v).transpose())[0, 0]
    for v in Vb:
        assert th(th(v)) == [-3 * x for x in v]
    # theta skew-adjoint for E
    for u in Vb[:4]:
        for v in Vb[:4]:
            assert Ef(th(u), v) == -Ef(u, th(v))
    kb, cur = [], []
    for v in Vb:
        trial = cur + [v, th(v)]
        if lin_rank(trial) == len(trial): cur = trial; kb.append(v)
        if len(kb) == 6: break
    assert len(kb) == 6
    F = lambda q: Fr(int(q.p), int(q.q))
    # h(x, y) = E(theta x, y) + sqrt(-3) E(x, y), as pairs (re, coefficient of sqrt(-3))
    H = [[(F(Ef(th(kb[i]), kb[j])), F(Ef(kb[i], kb[j]))) for j in range(6)] for i in range(6)]
    for i in range(6):
        for j in range(6):
            assert H[i][j][0] == H[j][i][0] and H[i][j][1] == -H[j][i][1]     # Hermitian
    # det over K: convert sqrt(-3)-pairs to w-pairs: a + b sqrt(-3) = (a + b) + 2b w
    Hw = [[(a + b, 2 * b) for a, b in rowh] for rowh in H]
    d = to_sqrt(kdet(Hw))
    assert d[1] == 0
    det = d[0]
    # signature of the symmetric Q-form S(x, y) = E(theta x, y) on V (Q-dim 12) = 2 x Hermitian signature
    Sm = [[F(Ef(th(u), v)) for v in Vb] for u in Vb]
    pos = neg = 0
    Sm = [r_[:] for r_ in Sm]; nn = len(Sm)
    idxs = list(range(nn))
    while idxs:
        piv = next((i for i in idxs if Sm[i][i] != 0), None)
        if piv is None:
            i, j = next((i, j) for i in idxs for j in idxs if Sm[i][j] != 0)
            for k in range(nn): Sm[i][k] += Sm[j][k]
            for k in range(nn): Sm[k][i] += Sm[k][j]
            continue
        d0 = Sm[piv][piv]
        if d0 > 0: pos += 1
        else: neg += 1
        idxs.remove(piv)
        for i in idxs:
            f = Sm[i][piv] / d0
            if f:
                for k in range(nn): Sm[i][k] -= f * Sm[piv][k]
                for k in range(nn): Sm[k][i] -= f * Sm[k][piv]
    return det, (pos // 2, neg // 2), (pos, neg)

def part_disc(roots, P, A, reps):
    print('== A5. Discriminant of A_rho(C_0) from the topology of C_0/S (independent of Severn Lemma 6.2) ==')
    print('  C_0/S -> P^1_s -> P^1_z has degree 240 x 6 = 1440, branched over z = 5, -7, 0, c1, c2, inf with monodromy')
    print('  (r1 x 1, r2 x 1, x x pi0, 1 x pi1, 1 x pi2, y x pi_inf) on roots x {1..6} (C_0 is the pullback of C_L along phi).')
    n = len(roots)
    gS = 1 + Fr(1, 2) * (-2 * n + 6 * (n - len(perm_cycles(P['r1']))) + 6 * (n - len(perm_cycles(P['r2']))) + (n - len(perm_cycles(P['x2']))))
    print('  genus of C_0/S by Riemann-Hurwitz over P^1_s (13 points, 240 sheets):', gS)
    results = []
    idp6 = list(range(6))
    for t in reps:
        pi0, pi1, pi2, pinf = (list(p) for p in t)
        def tens(g_, s):
            return [g_[u] * 6 + s[k] for u in range(n) for k in range(6)]
        idn = list(range(n))
        tup = [tens(P['r1'], idp6), tens(P['r2'], idp6), tens(P['x'], pi0), tens(idn, pi1), tens(idn, pi2), tens(P['y'], pinf)]
        # transitivity of the 1440-point action
        orb = {0}; fr = [0]
        while fr:
            i = fr.pop()
            for p in tup:
                if p[i] not in orb: orb.add(p[i]); fr.append(p[i])
        S = surface(tup)
        AH = hecke_on_H1(S, A, n, 6)
        g2 = AH.nrows()
        Nm = AH * AH + flint.fmpz_mat(g2, g2, [243 if i == j else 0 for i in range(g2) for j in range(g2)])
        det, sig, qsig = weil_form(S, flint.fmpq_mat(AH) * flint.fmpq(-1, 9), Nm)
        cls = ae1.class_label(det)
        split = ae1.is_norm_K3(-det)
        print('  pi-class %d: transitive=%s genus(cell model)=%d (V=%d, E=%d, F=%d) det(G)=+-1  dim V=12  K-signature=%s (Q-form %s)  det_K h = %s  class [%s]  split=%s  %s'
              % (len(results) + 1, len(orb) == 6 * n, S['genus'], S['V'], S['E'], 2 * S['n'], sig, qsig, det, cls, split, stamp()))
        assert len(orb) == 6 * n and S['genus'] == gS and sig == (3, 3)
        results.append((det, cls, split))
        sys.stdout.flush()
    return results

def part_controls():
    print('== A6. Controls of the A5 pipeline on cyclic Z/6-covers (sheets Z/6, theta = 2 sigma - 1, sigma the deck generator) ==')
    out = []
    for expo, expect in (((1, 3, 3, 3, 3, 3, 4, 4), False), ((1, 1, 1, 1, 5, 5, 5, 5), True)):
        tup = [[(u + e) % 6 for u in range(6)] for e in expo]
        S = surface(tup)
        sig_ = hecke_on_H1(S, [[(u + 1) % 6] for u in range(6)], 6, 1)
        g2 = sig_.nrows()
        I_ = flint.fmpz_mat(g2, g2, [int(i == j) for i in range(g2) for j in range(g2)])
        TH = 2 * sig_ - I_
        det, sig, qsig = weil_form(S, flint.fmpq_mat(TH), TH * TH + 3 * I_)
        split = ae1.is_norm_K3(-det)
        why = ('five exponents 3 (odd); AE.1 computed class -2 for this datum by an independent method' if not expect
               else 'exponents pair off as a, -a (Schoen-simple) and no exponent 3: split by Silaev Cor. 1.1(1)-(2)')
        print('  y^6 exponents %s: genus %d, K-signature %s, det_K h = %s, class [%s], split=%s (expected split=%s: %s)'
              % (expo, S['genus'], sig, det, ae1.class_label(det), split, expect, why))
        assert split == expect and sig == (3, 3)
        out.append(split)
    return out
# ============================== Part B: period-map rank of the rho-factor ==============================
NSER = 13          # power series in theta modulo theta^13 (orders 0..12), as in Severn Appendix C

# Severn, Appendix A / Section 5.2 / Proposition 5.9 (data as printed)
U1 = [Fr(1), Fr(1), Fr(0), Fr(1)]
V1 = [Fr(119, 648), Fr(28, 135), Fr(-41472, 289), Fr(-187, 3240)]
U2 = [Fr(-5598720, 14161), Fr(0), Fr(1), Fr(5598720, 22253)]
V2 = [Fr(-2648107, 3627970560), Fr(-1090397, 755827200), Fr(56, 135), Fr(-2648107, 18139852800)]
B0d = [Fr(-3, 4), Fr(-1, 2), Fr(-1, 2), Fr(3, 4)]
DIR_V5 = [Fr(-2, 7), Fr(1, 7), Fr(3, 7), Fr(3, 7), Fr(3, 7), Fr(-3, 7)]      # V_5(s) coefficients of s^0..s^5
DIR_V7 = [Fr(-1, 7), Fr(-3, 7), Fr(0), Fr(3, 7)]                           # V_-7(s)
# Severn's exact leading coefficients c_j of the ten 9x9 minors (dropped column j), from his certificate archive
# doi:10.5281/zenodo.23549518, file g32-certificates/dominance-exact/minor_coeffs.json (common denominator 2^72).
SEVERN_CJ_NUM = [
    -4869337150302392927709794715527302500429442156335511356109310625,
    7596011921295980687968418677734361058422804162374513230686325625,
    -8031567381696073201619756878663625301916270884493744988013939375,
    9189346966238503651023074878796829174367408021762385876990893125,
    -12144626237087478025213549197944371129697774590282727563690591875,
    19599083786909001624461312858207394185490251278023845345523200625,
    -37442719276978271054764066454304442570530789263713805531367564375,
    77985607011438380838289834074825950082123773036330849259648268125,
    -159507828522699203476841419460468710279352741704528784657317216875,
    286039938949875973636175499134857402672317883952752374087636575625]

def qmat(rows): return [[Fr(x) for x in r] for r in rows]
def qmm(A, B): return [[sum((A[i][k] * B[k][j] for k in range(len(B))), Fr(0)) for j in range(len(B[0]))] for i in range(len(A))]
def qrank(A):
    A = [r[:] for r in A]; r = 0
    for c in range(len(A[0])):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                f = A[i][c] / A[r][c]; A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        r += 1
    return r
def qkernel(A):
    A = [r[:] for r in A]; r = 0; piv = []
    for c in range(len(A[0])):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]; f = A[r][c]; A[r] = [a / f for a in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                g_ = A[i][c]; A[i] = [a - g_ * b for a, b in zip(A[i], A[r])]
        piv.append(c); r += 1
    out = []
    for f in [c for c in range(len(A[0])) if c not in piv]:
        v = [Fr(0)] * len(A[0]); v[f] = Fr(1)
        for i, c in enumerate(piv): v[c] = -A[i][f]
        out.append(v)
    return out

def rational_setup():
    print('== B1. The rigid system L and the cover C_0 (exact over Q) ==')
    B5 = [[U1[i] * V1[j] for j in range(4)] for i in range(4)]
    B7 = [[U2[i] * V2[j] for j in range(4)] for i in range(4)]
    B0 = [[B0d[i] if i == j else Fr(0) for j in range(4)] for i in range(4)]
    Binf = [[-(B0[i][j] + B5[i][j] + B7[i][j]) for j in range(4)] for i in range(4)]
    tr = lambda A: sum(A[i][i] for i in range(4))
    I4 = [[Fr(int(i == j)) for j in range(4)] for i in range(4)]
    sh = lambda A, c: [[A[i][j] - (c if i == j else 0) for j in range(4)] for i in range(4)]
    Bm, Bp = sh(Binf, Fr(-2, 3)), sh(Binf, Fr(2, 3))
    ok = (tr(B5) == Fr(1, 3) and tr(B7) == Fr(2, 3) and qmm(Bm, Bp) == [[Fr(0)] * 4 for _ in range(4)]
          and qrank(Bm) == 2 and qrank(Bp) == 2)
    print('  tr B5 = %s, tr B-7 = %s; B_inf diagonalizable with eigenvalues -2/3, 2/3 each twice: %s' % (tr(B5), tr(B7), ok))
    assert ok
    s = flint.fmpq_poly([0, 1])
    num = s**2 * (s - 3)**4; den = (s - 1)**3 * (s + 2)**3
    P5 = num - 5 * den; P7 = num + 7 * den
    dphi_num = num.derivative() * den - num * den.derivative()
    target = 3 * s * (s - 3)**3 * (5 * s**2 - 3 * s + 4) * (s - 1)**2 * (s + 2)**2
    ok2 = dphi_num == target
    print('  phi(s) = s^2 (s-3)^4 / ((s-1)^3 (s+2)^3); numerator of phi\' = 3 s (s-3)^3 (5s^2-3s+4) (s-1)^2 (s+2)^2:', ok2)
    assert ok2
    # critical values of the two extra critical points: resultant-free check that 729 z^2 - 3674 z + 5120 vanishes there
    q = 5 * s**2 - 3 * s + 4
    crit = (729 * num**2 - 3674 * num * den + 5120 * den**2) % q
    print('  extra critical values are the roots of 729 z^2 - 3674 z + 5120:', crit == 0)
    assert crit == 0
    print('  P5 =', P5, '; P-7 =', P7)
    return dict(B0=B0, B5=B5, B7=B7, Binf=Binf, P5=P5, P7=P7, dphi=dphi_num, den=den)

def find_primes(P5, P7, count, start=10**7):
    c5 = [int(P5.numer()[i]) for i in range(7)]
    c7 = [int(P7.numer()[i]) for i in range(7)]
    out, p = [], start
    while len(out) < count:
        p += 1
        if not flint.fmpz(p).is_prime(): continue
        f5 = flint.nmod_poly([x % p for x in c5], p); f7 = flint.nmod_poly([x % p for x in c7], p)
        if len(f5.roots()) == 6 and len(f7.roots()) == 6: out.append(p)
    return out

class Fp:
    def __init__(self, p):
        self.p = p
    def q(self, x):
        x = Fr(x); p = self.p
        assert x.denominator % p != 0, 'denominator divisible by p'
        return x.numerator % p * pow(x.denominator, -1, p) % p
    def inv(self, a):
        assert a % self.p != 0, 'division by zero mod p'
        return pow(a, -1, self.p)

def run_jets(R, p, V5c, V7c, label, report=True):
    """Exact computation modulo the prime p (P5, P-7 split completely mod p) of the jets of
    mu_{C_theta}: D_rho (x) D_rhobar -> H^0(K^2(B)) along t -> t + theta V(t) at the 12 reflection poles."""
    F = Fp(p); N = NSER
    pr = lambda *a: print(*a) if report else None
    def ser(c=0):
        out = [0] * N; out[0] = c % p; return out
    def s_add(a, b): return [(x + y) % p for x, y in zip(a, b)]
    def s_sub(a, b): return [(x - y) % p for x, y in zip(a, b)]
    def s_scale(a, c): return [x * c % p for x in a]
    def s_mul(a, b):
        out = [0] * N
        for i, x in enumerate(a):
            if x:
                for j in range(N - i): out[i + j] += x * b[j]
        return [x % p for x in out]
    def s_inv(a):
        i0 = F.inv(a[0]); out = [0] * N; out[0] = i0
        for k in range(1, N):
            out[k] = -i0 * sum(a[i] * out[k - i] for i in range(1, k + 1)) % p
        return out
    def lin_inv_pow(c, d, e):
        """(c + d theta)^(-e) as a series."""
        base = s_inv([c % p, d % p] + [0] * (N - 2))
        out = ser(1)
        for _ in range(e): out = s_mul(out, base)
        return out
    # 4x4 matrix series: list over orders of flat 16-lists
    def m_zero(): return [[0] * 16 for _ in range(N)]
    def m_const(Mq): return [[F.q(Mq[i][j]) for i in range(4) for j in range(4)]] + [[0] * 16 for _ in range(N - 1)]
    def mm16(a, b):
        return [sum(a[4 * i + k] * b[4 * k + j] for k in range(4)) for i in range(4) for j in range(4)]
    def m_mul(A, B):
        out = [[0] * 16 for _ in range(N)]
        for i in range(N):
            if not any(A[i]): continue
            for j in range(N - i):
                if not any(B[j]): continue
                c = mm16(A[i], B[j]); o = out[i + j]
                for t in range(16): o[t] += c[t]
        return [[x % p for x in o] for o in out]
    def m_add(A, B): return [[(x + y) % p for x, y in zip(a, b)] for a, b in zip(A, B)]
    def m_sub(A, B): return [[(x - y) % p for x, y in zip(a, b)] for a, b in zip(A, B)]
    def m_sscale(A, s_):          # matrix series times scalar series
        out = [[0] * 16 for _ in range(N)]
        for i in range(N):
            if not any(A[i]): continue
            for j in range(N - i):
                if s_[j]:
                    o = out[i + j]; a = A[i]; c = s_[j]
                    for t in range(16): o[t] += a[t] * c
        return [[x % p for x in o] for o in out]
    def m_cscale(A, c): return [[x * c % p for x in a] for a in A]
    def m_T(A): return [[a[4 * j + i] for i in range(4) for j in range(4)] for a in A]
    def m_inv(A):
        A0 = flint.nmod_mat(4, 4, A[0], p); I0 = A0.inv()
        i0 = [int(I0[i, j]) for i in range(4) for j in range(4)]
        out = [i0] + [[0] * 16 for _ in range(N - 1)]
        for k in range(1, N):
            acc = [0] * 16
            for i in range(1, k + 1):
                c = mm16(A[i], out[k - i])
                acc = [x + y for x, y in zip(acc, c)]
            out[k] = [(-x) % p for x in mm16(i0, [y % p for y in acc])]
        return out
    def mvec(A, v):   # matrix series times vector (list of 4 series)
        return [ [sum(A[i][4 * r + c] * v[c][j] for i in range(N) for j in range(N) if i + j == k for c in range(4)) % p for k in range(N)] for r in range(4)]
    ID16 = [int(i == j) for i in range(4) for j in range(4)]

    # ---- poles ----
    roots5 = sorted(int(r_) for r_, m_ in flint.nmod_poly([int(R['P5'].numer()[i]) % p for i in range(7)], p).roots())
    roots7 = sorted(int(r_) for r_, m_ in flint.nmod_poly([int(R['P7'].numer()[i]) % p for i in range(7)], p).roots())
    assert len(roots5) == 6 and len(roots7) == 6
    ev = lambda coeffs, t: coeffs(t, p) if callable(coeffs) else sum(F.q(c) * pow(t, i, p) for i, c in enumerate(coeffs)) % p
    poles = []        # (t, V, residue at theta = 0 (rational matrix), kind)
    for t in roots5: poles.append((t, ev(V5c, t), R['B5'], 'R1'))
    for t in roots7: poles.append((t, ev(V7c, t), R['B7'], 'R2'))
    fixed = [(0, qmat([[2 * x for x in row] for row in R['B0']])), (3, qmat([[4 * x for x in row] for row in R['B0']])),
             (1, qmat([[3 * x for x in row] for row in R['Binf']])), (-2, qmat([[3 * x for x in row] for row in R['Binf']]))]
    for fp_, res in fixed: poles.append((fp_ % p, 0, res, 'F'))
    npl = len(poles)
    assert len({pl[0] for pl in poles}) == 16
    A = [m_const(pl[2]) for pl in poles]
    tot = [sum(A[i][0][t] for i in range(npl)) % p for t in range(16)]
    assert tot == [0] * 16                      # sum of residues is 0 at theta = 0
    # ---- Schlesinger: dA_p/dtheta = sum_{q != p} [A_q, A_p] d/dtheta log(t_p(theta) - t_q(theta)) ----
    Lser = {}
    for i in range(npl):
        for j in range(npl):
            if i == j: continue
            c = (poles[i][0] - poles[j][0]) % p; d = (poles[i][1] - poles[j][1]) % p
            if d == 0: continue
            Lser[(i, j)] = s_scale(lin_inv_pow(c, d, 1), d)
    comm = {}
    for k in range(N - 1):
        newA = [[0] * 16 for _ in range(npl)]
        for (i, j), L in Lser.items():
            key = (min(i, j), max(i, j))
            cs = comm.setdefault(key, [])
            while len(cs) <= k:                  # coefficient m of [A_a, A_b], a = key[0], b = key[1]
                m = len(cs); acc = [0] * 16
                a_, b_ = key
                for u in range(m + 1):
                    x1 = mm16(A[a_][u], A[b_][m - u]); x2 = mm16(A[b_][m - u], A[a_][u])
                    acc = [acc[t] + x1[t] - x2[t] for t in range(16)]
                cs.append([x % p for x in acc])
            sign = 1 if (j, i) == key else -1          # [A_j, A_i] = sign * [A_key0, A_key1]
            for m in range(k + 1):
                c = L[k - m]
                if c:
                    cm = cs[m]; o = newA[i]
                    for t in range(16): o[t] += sign * c * cm[t]
        for i in range(npl):
            A[i][k + 1] = [x * F.inv(k + 1) % p for x in newA[i]]
    # checks: sum of residues 0, power sums of each residue constant
    for k in range(N):
        assert [sum(A[i][k][t] for i in range(npl)) % p for t in range(16)] == [0] * 16
    for i in range(npl):
        Pw = A[i]
        for e in range(1, 5):
            trs = [sum(Pw[k][5 * r_] for r_ in range(4)) % p for k in range(N)]
            assert trs[1:] == [0] * (N - 1)
            Pw = m_mul(Pw, A[i])
    pr('  [%s] Schlesinger jets to order %d: sum of residues = 0 and tr(A_p^e), e = 1..4, constant for all 16 poles: True' % (label, N - 1))
    tq = [[pl[0], pl[1]] + [0] * (N - 2) for pl in poles]          # t_q(theta) as series

    # ---- normal form at the fixed poles ----
    KMAX = 6
    NF = {}
    for idx in range(12, 16):
        pval = fixed[idx - 12][0]; res0 = fixed[idx - 12][1]
        evs = sorted(set(res0[i][i] for i in range(4))) if all(res0[i][j] == 0 for i in range(4) for j in range(4) if i != j) else None
        if evs is not None:
            lam = [res0[i][i] for i in range(4)]; P0 = [[Fr(int(i == j)) for j in range(4)] for i in range(4)]
        else:
            cols = []; lam = []
            for e_ in (Fr(-2), Fr(2)):
                for v in qkernel([[res0[i][j] - (e_ if i == j else 0) for j in range(4)] for i in range(4)]):
                    cols.append(v); lam.append(e_)
            assert len(cols) == 4
            P0 = [[cols[j][i] for j in range(4)] for i in range(4)]
        distinct = sorted(set(lam))
        Ap = A[idx]
        proj = {}
        for l_ in distinct:
            Pm = [ID16[:]] + [[0] * 16 for _ in range(N - 1)]
            for mu in distinct:
                if mu == l_: continue
                sh = [x[:] for x in Ap]
                for d_ in range(4): sh[0][5 * d_] = (sh[0][5 * d_] - F.q(mu)) % p
                Pm = m_mul(Pm, m_cscale(sh, F.inv(F.q(l_ - mu))))
            proj[l_] = Pm
        P0f = [F.q(P0[i][j]) for i in range(4) for j in range(4)]
        Pser = []
        for k in range(N):
            M_ = [0] * 16
            for j in range(4):
                col = [P0f[4 * i + j] for i in range(4)]
                Pk = proj[lam[j]][k]
                for i in range(4): M_[4 * i + j] = sum(Pk[4 * i + c] * col[c] for c in range(4)) % p
            Pser.append(M_)
        Pinv = m_inv(Pser)
        Lam = [F.q(l_) for l_ in lam]
        D_ = m_mul(m_mul(Pinv, Ap), Pser)
        assert D_[0] == [Lam[i] if i == j else 0 for i in range(4) for j in range(4)] and all(not any(x) for x in D_[1:])
        # Taylor coefficients C_k(theta) = - sum_{q != p} A_q(theta) (t_q(theta) - p)^{-(k+1)}
        Ct = []
        for k in range(KMAX):
            acc = m_zero()
            for q_ in range(npl):
                if q_ == idx: continue
                sc = lin_inv_pow((poles[q_][0] - pval) % p, poles[q_][1], k + 1)
                acc = m_sub(acc, m_sscale(A[q_], sc))
            Ct.append(m_mul(m_mul(Pinv, acc), Pser))
        H = [[ID16[:]] + [[0] * 16 for _ in range(N - 1)]]
        for k in range(1, KMAX + 1):
            Rk = m_zero()
            for i in range(k): Rk = m_add(Rk, m_mul(Ct[i], H[k - 1 - i]))
            Hk = m_zero()
            for a_ in range(4):
                for b_ in range(4):
                    den = k + lam[b_] - lam[a_]
                    if den == 0:
                        assert all(Rk[o][4 * a_ + b_] == 0 for o in range(N)), 'logarithmic obstruction'
                        continue
                    di = F.inv(F.q(den))
                    for o in range(N): Hk[o][4 * a_ + b_] = Rk[o][4 * a_ + b_] * di % p
            H.append(Hk)
        Hinv = [[ID16[:]] + [[0] * 16 for _ in range(N - 1)]]
        for k in range(1, KMAX + 1):
            acc = m_zero()
            for i in range(1, k + 1): acc = m_sub(acc, m_mul(H[i], Hinv[k - i]))
            Hinv.append(acc)
        Grho = [m_mul(Hinv[k], Pinv) for k in range(KMAX + 1)]              # (P H)^{-1}, coefficient of (s-p)^k
        Gbar = [m_mul(m_T(H[k]), m_T(Pser)) for k in range(KMAX + 1)]       # (P H)^T
        NF[pval] = dict(lam=lam, Grho=Grho, Gbar=Gbar)
    pr('  [%s] normal forms at s = 0, 3, 1, -2 (eigenvalues 2B0, 4B0, 3B_inf, 3B_inf): logarithmic obstructions vanish to order %d: True' % (label, N - 1))

    # ---- left eigenvectors at the reflection poles: w = 3 A^T v1 (lambda = 1/3), w = (3/2) A^T v2 (lambda = 2/3) ----
    wv = []
    for i in range(12):
        v = V1 if i < 6 else V2
        cf = 3 if i < 6 else Fr(3, 2)
        vq = [ser(F.q(c)) for c in v]
        w = mvec(m_cscale(m_T(A[i]), F.q(cf)), vq)
        assert [w[c][0] for c in range(4)] == [F.q(c) for c in v]
        wv.append(w)
    # ---- unknowns and order conditions ----
    FP = [0, 3, 1, -2]
    def build(bar):
        Mp = {}
        for pv in FP:
            fl = [math.floor(-l_ if bar else l_) for l_ in NF[pv]['lam']]
            Mp[pv] = max(0, -min(fl))
        unk = [(pv, k, c) for pv in FP for k in range(1, Mp[pv] + 1) for c in range(4)]
        nfix = len(unk)
        if bar: unk += [('beta', i) for i in range(12)]
        nu = len(unk); uid = {u: i for i, u in enumerate(unk)}
        rows = []
        for pv in FP:
            G_ = NF[pv]['Gbar' if bar else 'Grho']; lam = NF[pv]['lam']
            fl = [math.floor(-l_ if bar else l_) for l_ in lam]
            mtop = max(fl) - 1
            # Laurent coefficients of the vector of linear forms near pv, orders -Mp .. mtop
            lo = -Mp[pv]
            coef = {m: [defaultdict(lambda: [0] * N) for _ in range(4)] for m in range(lo, mtop + 1)}
            for (pp, k, c) in unk[:nfix]:
                if pp == pv:
                    if -k >= lo and -k <= mtop: coef[-k][c][uid[(pp, k, c)]][0] = 1
                else:
                    dlt = F.q(pv - pp)
                    for m in range(0, mtop + 1):
                        b = math.comb(k + m - 1, m) * (-1) ** m
                        coef[m][c][uid[(pp, k, c)]][0] = (coef[m][c][uid[(pp, k, c)]][0] + b * F.inv(pow(dlt, k + m, p))) % p
            if bar:
                for i in range(12):
                    for m in range(0, mtop + 1):
                        sc = lin_inv_pow((poles[i][0] - pv) % p, poles[i][1], m + 1)
                        for c in range(4):
                            term = s_mul(sc, wv[i][c])
                            cur = coef[m][c][uid[('beta', i)]]
                            coef[m][c][uid[('beta', i)]] = [(x - y) % p for x, y in zip(cur, term)]
            for j in range(4):
                for m in range(lo, fl[j]):
                    row = defaultdict(lambda: [0] * N)
                    for i_ in range(0, m - lo + 1):
                        Gi = G_[i_]
                        for l_ in range(4):
                            g_ser = [Gi[o][4 * j + l_] for o in range(N)]
                            if not any(g_ser): continue
                            for u, sv in coef[m - i_][l_].items():
                                row[u] = s_add(row[u], s_mul(g_ser, sv))
                    rows.append(row)
        for c in range(4):                       # coefficient of s^{-1} at infinity
            row = defaultdict(lambda: [0] * N)
            for pv in FP:
                if Mp[pv] >= 1: row[uid[(pv, 1, c)]] = ser(1)
            if bar:
                for i in range(12): row[uid[('beta', i)]] = s_add(row[uid[('beta', i)]], wv[i][c])
            rows.append(row)
        Phi = [[row.get(u, [0] * N) for u in range(nu)] for row in rows]
        return unk, Phi
    def kernel_series(Phi, expect_rank):
        nr, nu = len(Phi), len(Phi[0])
        P0m = flint.nmod_mat(nr, nu, [Phi[i][j][0] for i in range(nr) for j in range(nu)], p)
        rank = P0m.rank()
        assert rank == expect_rank, (rank, expect_rank)
        rr, rk = P0m.rref()
        pivc = []
        for i in range(rk):
            pivc.append(next(j for j in range(nu) if int(rr[i, j]) != 0))
        freec = [j for j in range(nu) if j not in pivc]
        # choose independent rows on the pivot columns
        T = flint.nmod_mat(len(pivc), nr, [Phi[i][j][0] for j in pivc for i in range(nr)], p)
        tr_, tk = T.rref()
        pivr = [next(j for j in range(nr) if int(tr_[i, j]) != 0) for i in range(tk)]
        assert tk == len(pivc)
        def blk(o, rws, cls_): return flint.nmod_mat(len(rws), len(cls_), [Phi[i][j][o] for i in rws for j in cls_], p)
        B0m = blk(0, pivr, pivc); B0i = B0m.inv()
        n_ = len(pivc)
        Inv = [B0i]
        Bk = [blk(o, pivr, pivc) for o in range(N)]
        for k in range(1, N):
            acc = flint.nmod_mat(n_, n_, p)
            for i in range(1, k + 1): acc += Bk[i] * Inv[k - i]
            Inv.append(-(B0i * acc))
        basis = []
        for f in freec:
            colf = [flint.nmod_mat(n_, 1, [Phi[i][f][o] for i in pivr], p) for o in range(N)]
            sol = []
            for k in range(N):
                acc = flint.nmod_mat(n_, 1, p)
                for i in range(k + 1): acc += Inv[i] * colf[k - i]
                sol.append(acc)
            vec = [[0] * N for _ in range(nu)]
            vec[f][0] = 1
            for t_, j in enumerate(pivc):
                for k in range(N): vec[j][k] = (-int(sol[k][t_, 0])) % p
            basis.append(vec)
        for vec in basis:                        # Phi x = 0 on all rows, to order N-1
            for i in range(nr):
                acc = [0] * N
                for j in range(nu):
                    if any(Phi[i][j]) and any(vec[j]): acc = s_add(acc, s_mul(Phi[i][j], vec[j]))
                assert acc == [0] * N
        return basis, rank, len(Phi)
    unk_r, Phi_r = build(False)
    unk_q, Phi_q = build(True)
    Kr, rk_r, nr_r = kernel_series(Phi_r, len(unk_r) - 3)
    Kq, rk_q, nr_q = kernel_series(Phi_q, len(unk_q) - 3)
    pr('  [%s] D_rho: %d unknowns, %d nontrivial rows, rank at theta=0 %d, kernel dim 3; D_rhobar: %d unknowns, %d rows, rank %d, kernel dim 3; Phi x = 0 on all rows to order %d'
       % (label, len(unk_r), nr_r, rk_r, len(unk_q), nr_q, rk_q, N - 1))
    # ---- the 9 x 10 matrix of mu in numerator coordinates ----
    pts = [11 + e for e in range(15)]
    assert all(all((pt - pl[0]) % p for pl in poles) for pt in pts)
    def r_at(vec, s0):
        out = [[0] * N for _ in range(4)]
        for u, (pv, k, c) in enumerate(unk_r):
            sc = F.inv(pow((s0 - pv) % p, k, p))
            out[c] = s_add(out[c], s_scale(vec[u], sc))
        return out
    def q_at(vec, s0):
        out = [[0] * N for _ in range(4)]
        for u, key in enumerate(unk_q):
            if key[0] == 'beta':
                i = key[1]
                sc = lin_inv_pow((s0 - poles[i][0]) % p, (-poles[i][1]) % p, 1)
                fac = s_mul(vec[u], sc)
                for c in range(4): out[c] = s_add(out[c], s_mul(fac, wv[i][c]))
            else:
                pv, k, c = key
                out[c] = s_add(out[c], s_scale(vec[u], F.inv(pow((s0 - pv) % p, k, p))))
        return out
    def D_at(s0):
        out = ser(s0)
        for i in range(12): out = s_mul(out, [(s0 - poles[i][0]) % p, (-poles[i][1]) % p] + [0] * (N - 2))
        return out
    vals = {}
    for e_, s0 in enumerate(pts):
        Dv = D_at(s0)
        rv = [r_at(v, s0) for v in Kr]; qv = [q_at(v, s0) for v in Kq]
        for a_ in range(3):
            for b_ in range(3):
                acc = [0] * N
                for c in range(4): acc = s_add(acc, s_mul(qv[b_][c], rv[a_][c]))
                vals[(a_, b_, e_)] = s_mul(acc, Dv)
    V13 = flint.nmod_mat(13, 13, [pow(pts[e_], j, p) for e_ in range(13) for j in range(13)], p).inv()
    Mrows = []
    for a_ in range(3):
        for b_ in range(3):
            coeffs = []
            for j in range(13):
                coeffs.append([sum(int(V13[j, e_]) * vals[(a_, b_, e_)][o] for e_ in range(13)) % p for o in range(N)])
            assert all(c == [0] * N for c in coeffs[10:]), 'numerator degree > 9'
            for e_ in (13, 14):
                pv_ = [sum(coeffs[j][o] * pow(pts[e_], j, p) for j in range(10)) % p for o in range(N)]
                assert pv_ == vals[(a_, b_, e_)]
            Mrows.append(coeffs[:10])
    pr('  [%s] q^T r * D_theta is a polynomial of degree <= 9 in s (checked by 13-point interpolation and 2 extra points) for all 9 pairs, to order %d' % (label, N - 1))
    return Mrows, p

def val(sr):
    return next((i for i, x in enumerate(sr) if x), None)

def smith_vals(Mrows, p):
    """invariant-factor valuations of a matrix over F_p[[theta]] / theta^N (min-valuation pivoting)."""
    N = NSER
    M = [[c[:] for c in row] for row in Mrows]
    nr, nc = len(M), len(M[0]); out = []
    def s_mul(a, b):
        o = [0] * N
        for i, x in enumerate(a):
            if x:
                for j in range(N - i): o[i + j] += x * b[j]
        return [x % p for x in o]
    for k in range(min(nr, nc)):
        best = None
        for i in range(k, nr):
            for j in range(k, nc):
                v = val(M[i][j])
                if v is not None and (best is None or v < best[0]): best = (v, i, j)
        if best is None:
            out += [None] * (min(nr, nc) - k); break
        v, i, j = best
        M[k], M[i] = M[i], M[k]
        for row in M: row[k], row[j] = row[j], row[k]
        piv = M[k][k]; u = piv[v:] + [0] * v
        ui = [0] * N; ui[0] = pow(u[0], -1, p)
        for t in range(1, N): ui[t] = -ui[0] * sum(u[s] * ui[t - s] for s in range(1, t + 1)) % p
        for i2 in range(k + 1, nr):
            a = M[i2][k]
            if val(a) is None: continue
            f = s_mul(a[v:] + [0] * v, ui)
            M[i2] = [[(x - y) % p for x, y in zip(M[i2][c], s_mul(f, M[k][c]))] for c in range(nc)]
        out.append(v)
    return out

def det_series(Mq, p):
    """determinant of a square matrix over F_p[[theta]]/theta^N: (valuation, leading coefficient)."""
    N = NSER
    M = [[c[:] for c in row] for row in Mq]; n = len(M); sign = 1; v_tot = 0; lead = 1
    def s_mul(a, b):
        o = [0] * N
        for i, x in enumerate(a):
            if x:
                for j in range(N - i): o[i + j] += x * b[j]
        return [x % p for x in o]
    for k in range(n):
        best = None
        for i in range(k, n):
            for j in range(k, n):
                v = val(M[i][j])
                if v is not None and (best is None or v < best[0]): best = (v, i, j)
        if best is None: return None, 0
        v, i, j = best
        if i != k: M[k], M[i] = M[i], M[k]; sign = -sign
        if j != k:
            for row in M: row[k], row[j] = row[j], row[k]
            sign = -sign
        piv = M[k][k]; u = piv[v:] + [0] * v
        ui = [0] * N; ui[0] = pow(u[0], -1, p)
        for t in range(1, N): ui[t] = -ui[0] * sum(u[s] * ui[t - s] for s in range(1, t + 1)) % p
        for i2 in range(k + 1, n):
            a = M[i2][k]
            if val(a) is None: continue
            f = s_mul(a[v:] + [0] * v, ui)
            M[i2] = [[(x - y) % p for x, y in zip(M[i2][c], s_mul(f, M[k][c]))] for c in range(n)]
        v_tot += v; lead = lead * u[0] % p
    assert v_tot < N
    return v_tot, sign * lead % p

def schur_first_order(Mrows, p):
    """rank of S_1, the theta-coefficient of the Schur complement of an invertible 5x5 block of M(0) (rank M(0) = 5)."""
    nr, nc = len(Mrows), len(Mrows[0])
    M0 = flint.nmod_mat(nr, nc, [Mrows[i][j][0] for i in range(nr) for j in range(nc)], p)
    M1 = flint.nmod_mat(nr, nc, [Mrows[i][j][1] for i in range(nr) for j in range(nc)], p)
    rr, rk = M0.rref()
    pc = [next(j for j in range(nc) if int(rr[i, j]) != 0) for i in range(rk)]
    T = flint.nmod_mat(rk, nr, [Mrows[i][j][0] for j in pc for i in range(nr)], p)
    tr_, tk = T.rref()
    prw = [next(j for j in range(nr) if int(tr_[i, j]) != 0) for i in range(tk)]
    orow = [i for i in range(nr) if i not in prw]; ocol = [j for j in range(nc) if j not in pc]
    sub = lambda Mx, R_, C_: flint.nmod_mat(len(R_), len(C_), [int(Mx[i, j]) for i in R_ for j in C_], p)
    A11 = sub(M0, prw, pc); A11i = A11.inv()
    # S = M22 - M21 M11^{-1} M12; S(0) = 0; S_1 = d/dtheta at 0
    S0 = sub(M0, orow, ocol) - sub(M0, orow, pc) * A11i * sub(M0, prw, ocol)
    assert S0.rank() == 0
    S1 = (sub(M1, orow, ocol) - sub(M1, orow, pc) * A11i * sub(M0, prw, ocol) - sub(M0, orow, pc) * A11i * sub(M1, prw, ocol)
          + sub(M0, orow, pc) * A11i * sub(M1, prw, pc) * A11i * sub(M0, prw, ocol))
    return rk, S1.rank()

def main():
    import os
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    load_ae1(root)
    print('AF.2 exact checks of Severn hexagon:2610.00246v3 (G32 family). python-flint', flint.__version__)
    print()
    g, M, elems = part_group(); print()
    part_cw(); print()
    roots, P, A = part_roots(M); print()
    reps = part_phi_perms(); print()
    res = part_disc(roots, P, A, reps)
    print('  RESULT A: all four pi-classes give a nonsplit class:', all(not s for _, _, s in res), '; classes', sorted({c for _, c, _ in res}), stamp())
    print()
    part_controls(); print(stamp()); print()

    print('== B0. Dimension count ==')
    print('  branch points 13 => Hurwitz family dimension 13 - 3 = 10; target: SU(3,3) domain H_3 of dimension 3^2 = 9;')
    print('  D_rho (x) D_rhobar has dimension 3 x 3 = 9; H^0(P^1, K^2(B)) has dimension 13 - 3 = 10 (numerators of degree <= 9).')
    print('  => rank of the codifferential mu_C <= 9 everywhere; dominance onto a component <=> rank 9 at one point.')
    print()
    R = rational_setup(); print()
    primes = find_primes(R['P5'], R['P7'], 2)
    print('== B2. Jets modulo primes with P5, P-7 split completely: first two primes > 10^7:', primes, stamp())
    two72 = 2 ** 72
    for p in primes:
        Mrows, _ = run_jets(R, p, DIR_V5, DIR_V7, 'p=%d, Severn direction' % p)
        sv = smith_vals(Mrows, p)
        rk0, rS1 = schur_first_order(Mrows, p)
        mins = []
        for j in range(10):
            sub = [[row[c] for c in range(10) if c != j] for row in Mrows]
            mins.append(det_series(sub, p))
        print('  [p=%d] rank M(0) mod p = %d; theta-adic Smith invariants (valuations) = %s; rank S_1 = %d' % (p, rk0, sv, rS1))
        print('  [p=%d] (valuation, leading coefficient mod p) of the 9x9 minor omitting column j:' % p, mins)
        c0 = mins[0][1]
        mine = [m[1] * pow(c0, -1, p) % p for m in mins]
        sev = [(SEVERN_CJ_NUM[j] % p) * pow(SEVERN_CJ_NUM[0] % p, -1, p) % p for j in range(10)]
        print('  [p=%d] ratios c_j/c_0 mod p, this computation:' % p, mine)
        print('  [p=%d] ratios c_j/c_0 mod p, Severn exact values  :' % p, sev, ' equal:', mine == sev)
        assert rk0 == 5 and sv == [0, 0, 0, 0, 0, 1, 2, 2, 2] and rS1 == 1
        assert all(m[0] == 7 and m[1] != 0 for m in mins) and mine == sev
        # pullback tangent direction: V_5(t) = 1/phi'(t), V_-7 = 0
        F = Fp(p)
        dn = [int(R['dphi'].numer()[i]) for i in range(R['dphi'].degree() + 1)]; dd = R['dphi'].denom()
        de = [int(R['den'].numer()[i]) for i in range(R['den'].degree() + 1)]
        def Vpb(t, p_, dn=dn, de=de, dd=dd):
            num = sum(c * pow(t, i, p_) for i, c in enumerate(dn)) * pow(int(dd), -1, p_) % p_
            den = sum(c * pow(t, i, p_) for i, c in enumerate(de)) % p_
            return den * den * pow(num, -1, p_) % p_
        Mpb, _ = run_jets(R, p, Vpb, [Fr(0)], 'p=%d, pullback tangent' % p, report=False)
        rkp, rSp = schur_first_order(Mpb, p)
        print('  [p=%d] pullback tangent (z = 5 -> 5 + theta to first order): rank M(0) = %d, rank S_1 = %d (Remark 5.12 predicts 0)' % (p, rkp, rSp))
        assert rkp == 5 and rSp == 0
        Mt, _ = run_jets(R, p, [Fr(1)], [Fr(0)], 'p=%d, translation of the R1 points' % p, report=False)
        print('  [p=%d] second direction (V_5 = 1, V_-7 = 0): Smith invariants %s' % (p, smith_vals(Mt, p)), stamp())
    print()
    print('SUMMARY')
    print('  (a) det_K h of A_rho(C_0) is in the class of -2 modulo Nm K^*, nonsplit, signature (3,3), for each of the 4 possible permutation classes of phi')
    print('  (b) rank mu_{C_theta} = 9 for small theta != 0 along the direction of Prop. 5.9 (minor of order exactly 7 with nonzero coefficient mod p => nonzero over Q);')
    print('      rank M(0) = 5 mod p (so >= 5 over Q); Smith invariants (0,0,0,0,0,1,2,2,2) and minor ratios agree with the certificate of Severn')
    print('all assertions passed', stamp())

if __name__ == '__main__':
    main()
