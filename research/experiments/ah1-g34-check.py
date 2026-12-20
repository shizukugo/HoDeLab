"""AH.1 -- exact computational check of the finite data in B. Severn, 'Weil classes on abelian sixfolds and
eightfolds of Weil type for Q(sqrt-3)' (hexagon:2610.00387v2, version 1.5, dated 21 Oct 2026; unrefereed),
PDF retrieved 2026-12-20 (sha256 ee285c82b0a0b864bd63696dc6d701e1fab2c44272afb8747f0beef5d8fcccb4).

Run from the repository root (Python 3.9; GAP 4.14.0 at ~/opt/gap-4.14.0/gap is called once via subprocess):
    python3 research/experiments/ah1-g34-check.py > research/experiments/ah1-g34-check.out

Checks (all arithmetic exact over K = Q(w), w^2 + w + 1 = 0, elements a + b w with Fraction a, b):
  (a) the twenty-reflection tuple g = (s1,s1,...,s10,s10): reflections, order 2, product 1, absolute
      irreducibility (commutant of dimension 1), and in GAP the group order, centre, and conjugacy of the s_i;
  (b) m_sigma and the Hodge numbers by Prop. 3.1 (ages), and dim V_par computed directly;
  (c) V_par = parabolic cocycles / coboundaries; Severn's basis b1..b8 (Appendix A table, read from the
      rendered PDF page 28); the cup product by the formula of Lemma 7.2, its consistency checks
      (skew-Hermitian, independence of the a_i, vanishing on coboundaries, invariance under all 19 Artin
      generators, which move the tuple); comparison with the printed Gram matrix S; signature of h = sqrt(-3) S;
      det and discriminant class with an explicit norm certificate; a totally isotropic 4-dim K-subspace;
  (d) the seventeen full twists as automorphisms of the free group F_20 = <l_1..l_20> built from Artin generators,
      the pulled-back cocycles by Fox calculus (compared with Severn's closed formula 8.1(ii)), the return
      powers k_j, T_j on V_par, m_j, exact logarithms N_j, conditions (H1)-(H4), comparison with the printed
      blocks X_1..X_17 (read from the rendered PDF page 29), and the pants check of Remark 8.6.
Deterministic: no randomness, no timings, no absolute paths in stdout.  Every claimed check is an assert.
"""
import os, subprocess
from fractions import Fraction as Fr

# ------------------------------------------------------------------ K = Q(w)
Z = (Fr(0), Fr(0)); ONE = (Fr(1), Fr(0)); W = (Fr(0), Fr(1))
def K(a, b=0): return (Fr(a), Fr(b))
def add(x, y): return (x[0] + y[0], x[1] + y[1])
def sub(x, y): return (x[0] - y[0], x[1] - y[1])
def neg(x): return (-x[0], -x[1])
def mul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0] - x[1]*y[1])
def conj(x): return (x[0] - x[1], -x[1])
def nrm(x): return x[0]*x[0] - x[0]*x[1] + x[1]*x[1]
def inv(x):
    n = nrm(x); assert n != 0; c = conj(x); return (c[0]/n, c[1]/n)
def sc(q, x): return (Fr(q)*x[0], Fr(q)*x[1])
def re(x): return x[0] - x[1]/2          # real part (w = -1/2 + sqrt(-3)/2)
def isrational(x): return x[1] == 0
SQ = K(1, 2)                               # sqrt(-3) = 1 + 2w
def ks(x):
    a, b = x
    if b == 0: return str(a)
    if a == 0: return ('' if b == 1 else '-' if b == -1 else str(b)) + 'w'
    return '%s%s%sw' % (a, '+' if b > 0 else '-', '' if abs(b) == 1 else str(abs(b)))

# matrices / vectors over K
def mat(rows): return [[x if isinstance(x, tuple) else K(x) for x in r] for r in rows]
def mm(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[_dot(A[i], [B[k][j] for k in range(m)]) for j in range(p)] for i in range(n)]
def _dot(r, c):
    s = Z
    for x, y in zip(r, c):
        if x != Z and y != Z: s = add(s, mul(x, y))
    return s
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
def iszero(A): return all(x == Z for r in A for x in r)
def herm(x, y): return _dot([conj(a) for a in x], y)     # <x,y> = sum conj(x_k) y_k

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
            for k in range(n): H[k][i] = add(H[k][i], mul(H[k][j], t))   # column op
            for k in range(n): H[i][k] = add(H[i][k], mul(conj(t), H[j][k]))  # row op
            p = i
        d = H[p][p]; assert isrational(d) and d != Z
        if d[0] > 0: pos += 1
        else: negc += 1
        dinv = inv(d)
        for i in idx:
            if i != p and H[i][p] != Z:
                f = mul(H[i][p], dinv)                # row_i -= f row_p ; col_i -= conj(f) col_p
                H[i] = [sub(H[i][k], mul(f, H[p][k])) for k in range(n)]
                for k in range(n): H[k][i] = sub(H[k][i], mul(H[k][p], conj(f)))
        idx.remove(p)
    return (pos, negc, n - pos - negc)

def mfmt(A): return '[' + '; '.join(', '.join(ks(x) for x in r) for r in A) + ']'

# ------------------------------------------------------------------ data (Appendix A, pp. 27-29)
w = W; m1w = K(-1, -1)          # -1-w
ROOTS = [
    [1, m1w, 1, w, m1w, w],            # v1
    [1, 0, 0, K(1, 1), 0, 0],          # v2
    [0, 1, K(1, 1), 0, 0, 0],          # v3
    [1, w, m1w, w, m1w, 1],            # v4
    [1, m1w, m1w, m1w, m1w, w],        # v5
    [1, m1w, w, w, w, w],              # v6
    [0, 0, 1, 0, 0, -1],               # v7
    [1, w, w, m1w, 1, m1w],            # v8
    [1, K(0, -1), 0, 0, 0, 0],         # v9
    [0, 1, 0, 0, 0, -1],               # v10
]
ROOTS = [[x if isinstance(x, tuple) else K(x) for x in v] for v in ROOTS]
CURVES = [(1, 8), (1, 18), (2, 8), (3, 8), (4, 8), (5, 6), (5, 8), (7, 8), (9, 10), (9, 12), (9, 16),
          (9, 17), (9, 18), (11, 12), (13, 14), (13, 16), (15, 16)]
TABLE = {  # j: (k_j, m_j, rk N_j, signature of beta_j)   (p. 28)
    1: (1, 1, 4, (0, 4, 0)), 2: (1, 1, 1, (0, 1, 3)), 3: (2, 1, 3, (0, 3, 1)), 4: (1, 1, 3, (0, 3, 1)),
    5: (2, 1, 2, (0, 2, 2)), 6: (1, 1, 1, (0, 1, 3)), 7: (1, 1, 2, (0, 2, 2)), 8: (1, 1, 1, (0, 1, 3)),
    9: (1, 1, 1, (0, 1, 3)), 10: (1, 1, 2, (0, 2, 2)), 11: (1, 1, 4, (0, 4, 0)), 12: (2, 1, 4, (0, 4, 0)),
    13: (1, 1, 4, (0, 4, 0)), 14: (1, 1, 1, (0, 1, 3)), 15: (1, 1, 1, (0, 1, 3)), 16: (1, 1, 2, (0, 2, 2)),
    17: (1, 1, 1, (0, 1, 3))}
F3 = lambda a, b: K(Fr(a, 3), Fr(b, 3))
# basis table b5..b8 (p. 28): {loop index i: lambda_i}
BTAB = {
    5: {1: K(1), 10: K(1, 1), 12: K(1), 16: K(-1, -1), 20: K(-1, 1)},
    6: {3: K(1), 10: K(1, 1), 12: F3(2, -2), 14: K(-1), 16: F3(-2, -1), 20: K(1, 2)},
    7: {5: K(1), 10: F3(-1, -2), 12: F3(-2, -1), 14: K(1, 1), 18: K(1, 1), 20: K(0, -1)},
    8: {7: K(1), 10: K(1, 1), 12: K(1), 14: K(-2, -1), 16: K(-1, -1), 20: K(0, 3)},
}
SPRINT = mat([
    [0, 0, 0, 0, 3, 0, 0, 0], [0, 0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0, 3],
    [-3, 0, 0, 0, K(-3, -6), K(-3, -3), K(4, 5), K(-6, -6)],
    [0, -1, 0, 0, K(0, -3), K(-1, -2), K(1, 4), K(-2, -4)],
    [0, 0, -1, 0, K(1, 5), K(3, 4), K(-2, -4), K(3, 6)],
    [0, 0, 0, -3, K(0, -6), K(-2, -4), K(3, 6), K(-3, -6)]])
XPRINT = {
    1: [[2, F3(1, -1), F3(1, 2), K(0, -1)], [K(2, 1), 2, 0, K(2, 1)], [K(-1, -2), 0, 2, K(-1, 1)],
        [K(1, 1), F3(1, -1), F3(-2, -1), 2]],
    2: [[2, K(0, -2), F3(-2, 2), K(2, -2)], [K(6, 6), 6, K(-4, -2), K(12, 6)], [K(-4, -2), K(-2, 2), 2, -6],
        [K(4, 2), K(2, -2), -2, 6]],
    3: [[0, 0, 0, 0], [0, 3, K(0, -1), K(3, 3)], [0, K(1, 1), 3, K(0, 3)], [0, K(0, -1), K(-1, -1), 3]],
    4: [[0, 0, 0, 0], [0, 2, 0, K(2, 1)], [0, 0, 2, K(-1, 1)], [0, F3(1, -1), F3(-2, -1), 2]],
    5: [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 4, K(-2, 2)], [0, 0, F3(-4, -2), 3]],
    6: [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, 0], [0, 0, 0, 0]],
    7: [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, K(-1, 1)], [0, 0, F3(-2, -1), 2]],
    8: [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 2]],
    9: [[2, 2, F3(-4, -2), 2], [6, 6, K(-4, -2), 6], [K(-2, 2), K(-2, 2), 2, K(-2, 2)], [2, 2, F3(-4, -2), 2]],
    10: [[3, K(2, -1), K(-2, -1), 3], [K(9, 3), 8, K(-5, -4), K(9, 3)], [K(-3, 3), K(-1, 4), 3, K(-3, 3)],
         [3, K(2, -1), K(-2, -1), 3]],
    11: [[5, F3(4, -7), F3(-4, 1), K(3, -2)], [K(11, 7), 8, K(-5, -3), K(11, 4)], [K(-5, -1), K(-2, 3), 4, K(-5, 2)],
         [K(5, 2), F3(7, -4), F3(-7, -2), 5]],
    12: [[7, F3(2, -11), F3(-2, 5), K(3, -4)], [K(13, 11), 9, K(-5, -2), K(13, 5)], [K(-7, -5), K(-3, 2), 5, K(-7, 1)],
         [K(7, 4), F3(8, -5), F3(-8, -1), 7]],
    13: [[5, F3(4, -7), F3(-1, 4), K(3, -2)], [K(11, 7), 8, -3, K(11, 4)], [K(-5, -4), -3, 3, K(-5, -1)],
         [K(5, 2), F3(7, -4), F3(-4, 1), 5]],
    14: [[2, F3(4, -4), F3(-4, -2), 2], [K(8, 4), 8, K(-4, -4), K(8, 4)], [K(-2, 2), K(0, 4), 2, K(-2, 2)],
         [2, F3(4, -4), F3(-4, -2), 2]],
    15: [[0, 0, 0, 0], [0, 2, K(-2, -2), K(4, 2)], [0, K(0, 2), 2, K(-2, 2)], [0, F3(2, -2), F3(-4, -2), 2]],
    16: [[2, K(0, -1), F3(1, 2), K(1, -1)], [K(3, 3), 3, K(-2, -1), K(6, 3)], [K(-1, -2), K(-1, 1), 2, -3],
         [K(2, 1), K(1, -1), -1, 3]],
    17: [[2, F3(2, -2), 0, 2], [K(4, 2), 2, 0, K(4, 2)], [0, 0, 0, 0], [2, F3(2, -2), 0, 2]],
}
XPRINT = {j: mat(X) for j, X in XPRINT.items()}

def refl(v):
    n = herm(v, v); assert isrational(n) and n != Z
    return [[sub(ONE if i == j else Z, mul(sc(2, mul(v[i], conj(v[j]))), inv(n))) for j in range(6)] for i in range(6)]
S_ = [refl(v) for v in ROOTS]
R = 20
TUP = [S_[i // 2] for i in range(R)]          # g_i = s_{ceil(i/2)}, 0-based
VEC = [ROOTS[i // 2] for i in range(R)]

# ================================================================== (a)
print('== (a) the tuple ==')
I6 = eye(6)
for i, (s, v) in enumerate(zip(S_, ROOTS)):
    assert mm(s, s) == I6 and s != I6
    assert rank(msub(s, I6)) == 1 and mv(s, v) == [neg(x) for x in v]
    assert mm(ctr(s), s) == I6                                   # unitary for the standard form
    assert det(s) == neg(ONE)
    nv = herm(v, v); assert nv in (K(2), K(6))
print('s1..s10: s^2 = 1, s != 1, rank(s-1) = 1, s v = -v, unitary, det -1: True')
print('<v_i,v_i> =', [ks(herm(v, v)) for v in ROOTS])
P = I6
for g in TUP: P = mm(P, g)
assert P == I6
print('product g_1 ... g_20 = 1: True')
# absolute irreducibility: commutant {X : X s_i = s_i X} has K-dimension 1
rows = []
for s in S_:
    for a in range(6):
        for b in range(6):            # (X s - s X)[a][b] = sum_k X[a][k] s[k][b] - s[a][k] X[k][b]
            row = [Z] * 36
            for k in range(6):
                row[6*a + k] = add(row[6*a + k], s[k][b])
                row[6*k + b] = sub(row[6*k + b], s[a][k])
            rows.append(row)
comm = 36 - rank(rows)
assert comm == 1
print('K-dimension of the commutant of <s1..s10> in M_6(K):', comm, '(so sigma is absolutely irreducible)')
GAP = os.path.expanduser('~/opt/gap-4.14.0/gap')
gapcode = r'''
w:=E(3);;
vs:=[[1,-1-w,1,w,-1-w,w],[1,0,0,1+w,0,0],[0,1,1+w,0,0,0],[1,w,-1-w,w,-1-w,1],[1,-1-w,-1-w,-1-w,-1-w,w],
[1,-1-w,w,w,w,w],[0,0,1,0,0,-1],[1,w,w,-1-w,1,-1-w],[1,-w,0,0,0,0],[0,1,0,0,0,-1]];;
refl:=function(v) local n; n:=v*ComplexConjugate(v);
  return IdentityMat(6)-2*List(v,x->List(v,y->x*ComplexConjugate(y)))/n; end;;
gens:=List(vs,refl);;
G:=Group(gens);;
Print("GAP Size ",Size(G),"\n");
Print("GAP Centre ",Size(Centre(G)),"\n");
Print("GAP all s_i conjugate to s_1 ",ForAll([2..10],i->IsConjugate(G,gens[1],gens[i])),"\n");
c:=ConjugacyClass(G,gens[1]);;
Print("GAP class size of s_1 ",Size(c),"\n");
Print("GAP reflections (elements with rank(g-1)=1) in that class all of order 2 ",
  ForAll(AsList(c), g->Order(g)=2 and RankMat(g-IdentityMat(6))=1),"\n");
QUIT;
'''
out = subprocess.run([GAP, '-q'], input=gapcode, capture_output=True, text=True, timeout=1200).stdout
print(out.strip())
assert 'GAP Size 39191040' in out and 'GAP Centre 6' in out and 'GAP all s_i conjugate to s_1 true' in out
assert 'order 2 true' in out
print('family dimension r - 3 =', R - 3, '>= n^2 = 16:', R - 3 >= 16); assert R - 3 == 17

# ================================================================== (b)
print('\n== (b) Prop. 3.1 / Chevalley-Weil ==')
d = 6
c_sigma = [rank(msub(g, I6)) for g in TUP]
m_sigma = -2*d + sum(c_sigma)
# eigenvalues of a reflection: -1 once (alpha = 1/2), 1 five times (alpha = 0); same for g^{-1} = g
age = Fr(1, 2)
hodge = sum(age for _ in TUP) - d
assert m_sigma == 8 and hodge == 4
print('m_sigma = -12 + sum c_sigma(g_j) =', m_sigma, '; dim Hom(sigma, H^0(K_C)) = sum age - 6 =', hodge,
      '; same for sigma-bar (g_j^{-1} = g_j) -> Hodge numbers (4,4)')

# ================================================================== (c)
print('\n== (c) parabolic cohomology and the cup product ==')
def Qs(tup):
    Q = [I6]
    for g in tup[:-1]: Q.append(mm(Q[-1], g))
    return Q
def cocycle_rel(tup, u):
    Q = Qs(tup); s = [Z]*6
    for i in range(len(tup)): s = vadd(s, mv(Q[i], u[i]))
    return s
def lam_to_u(lam, vecs=VEC): return [vsc(l, v) for l, v in zip(lam, vecs)]
def coboundary(tup, x): return [vsub(mv(g, x), x) for g in tup]      # u(l) = rho(l) x - x
# parabolic cocycles: u_i = lam_i v_i, sum Q_i u_i = 0
Q0 = Qs(TUP)
relM = [[mv(Q0[i], VEC[i])[a] for i in range(R)] for a in range(6)]
Zpar = kernel(relM)
cob = [coboundary(TUP, [ONE if k == a else Z for k in range(6)]) for a in range(6)]
def u_to_lam(u, vecs=VEC):
    lam = []
    for ui, v in zip(u, vecs):
        k = next(t for t in range(6) if v[t] != Z)
        l = mul(ui[k], inv(v[k])); assert vsc(l, v) == ui, 'value not in K v_i (not parabolic)'
        lam.append(l)
    return lam
cobl = [u_to_lam(u) for u in cob]
print('dim parabolic cocycles =', len(Zpar), '; dim coboundaries =', rank(cobl), '; dim V_par =', len(Zpar) - rank(cobl))
assert len(Zpar) == 14 and rank(cobl) == 6
# Severn's basis
B = []
for k in range(1, 5):
    lam = [Z]*R; lam[2*k - 2] = ONE; lam[2*k - 1] = ONE; B.append(lam)
for k in range(5, 9):
    lam = [Z]*R
    for i, l in BTAB[k].items(): lam[i - 1] = l
    B.append(lam)
for b in B: assert cocycle_rel(TUP, lam_to_u(b)) == [Z]*6
assert rank(B + cobl) == 14
print('Severn basis b1..b8: each satisfies the cocycle relation; b1..b8 + coboundaries span all parabolic cocycles: True')

def cup(tup, ua, ub, avec_a=None):
    """Lemma 7.2: S(a,b) = sum_i h(Q_i^{-1} F^a_i + a_i, c^b_i); reflections: a_i = c_i/2 (+ optional kernel shift)."""
    Q = Qs(tup); F = [Z]*6; s = Z
    for i in range(len(tup)):
        ai = vsc(K(Fr(1, 2)), ua[i]) if avec_a is None else avec_a[i]
        assert vsub(ai, mv(tup[i], ai)) == ua[i]
        Qinv = ctr(Q[i])                                   # unitary
        s = add(s, herm(vadd(mv(Qinv, F), ai), ub[i]))
        F = vadd(F, mv(Q[i], ua[i]))
    return s
BU = [lam_to_u(b) for b in B]
Sg = [[cup(TUP, BU[x], BU[y]) for y in range(8)] for x in range(8)]
for x in range(8):
    for y in range(8): assert Sg[x][y] == neg(conj(Sg[y][x]))
print('computed Gram matrix S(b_x, b_y) (Lemma 7.2):')
for r in Sg: print('   ', ', '.join(ks(e) for e in r))
assert Sg == SPRINT
print('skew-Hermitian: True ; equal to the printed S (p. 28): True')
# independence of the choice of a_i (shift by deterministic vectors of ker(1-T_i) = v_i-perp)
for x in range(8):
    shifted = []
    for i in range(R):
        v = VEC[i]; e = [ONE if t == (i + x) % 6 else Z for t in range(6)]
        k = vsub(e, vsc(mul(herm(v, e), inv(herm(v, v))), v)); assert mv(TUP[i], k) == k
        shifted.append(vadd(vsc(K(Fr(1, 2)), BU[x][i]), vsc(K(i + 1, x), k)))
    for y in range(8): assert cup(TUP, BU[x], BU[y], shifted) == Sg[x][y]
print('S unchanged when a_i is shifted by vectors of ker(1 - T_i): True')
for cu in cob:
    for y in range(8): assert cup(TUP, cu, BU[y]) == Z and cup(TUP, BU[y], cu) == Z
print('S vanishes on coboundaries (both slots): True')

# ------------------------------------------------------------------ free group and Artin action
# words: tuples of nonzero ints, +i = l_i, -i = l_i^{-1} (1-based)
def red(wd):
    out = []
    for x in wd:
        if out and out[-1] == -x: out.pop()
        else: out.append(x)
    return tuple(out)
def winv(wd): return tuple(-x for x in reversed(wd))
def subst(wd, phi):                     # apply homomorphism phi (dict i -> word) to a word
    out = []
    for x in wd: out.extend(phi[x] if x > 0 else winv(phi[-x]))
    return red(out)
def compose(phi, psi): return {i: subst(psi[i], phi) for i in psi}     # (phi o psi)(l_i) = phi(psi(l_i))
IDA = {i: (i,) for i in range(1, R + 1)}
def artin(i):                           # sigma_i: l_i -> l_i l_{i+1} l_i^{-1}, l_{i+1} -> l_i
    phi = dict(IDA); phi[i] = (i, i + 1, -i); phi[i + 1] = (i,); return phi
def gamma(a, b): return tuple(range(a, b + 1))
def full_twist(a, b):
    blk = IDA
    for i in range(a, b): blk = compose(blk, artin(i))       # sigma_a ... sigma_{b-1}
    phi = IDA
    for _ in range(b - a + 1): phi = compose(phi, blk)
    return phi
for (a, b) in CURVES:
    phi = full_twist(a, b); gm = gamma(a, b)
    for i in range(1, R + 1):
        expect = red(gm + (i,) + winv(gm)) if a <= i <= b else (i,)
        assert phi[i] == expect
    assert subst(tuple(range(1, R + 1)), phi) == tuple(range(1, R + 1))
print('\nfor each of the 17 curves [a,b], (sigma_a...sigma_{b-1})^(b-a+1) (Artin convention l_i -> l_i l_{i+1} l_i^-1,'
      ' l_{i+1} -> l_i) maps l_i -> gamma l_i gamma^-1 (a<=i<=b), gamma = l_a...l_b, fixes the others: True')

def rho_word(tup, wd):
    M = I6
    for x in wd: M = mm(M, tup[x - 1] if x > 0 else ctr(tup[-x - 1]))
    return M
def fox(tup, u, wd):
    """value of the cocycle u (u[i-1] = u(l_i)) on a word: u(xy) = u(x) + rho(x) u(y), u(x^-1) = -rho(x)^-1 u(x)"""
    val = [Z]*6; M = I6
    for x in wd:
        if x > 0: val = vadd(val, mv(M, u[x - 1])); M = mm(M, tup[x - 1])
        else:
            Ti = ctr(tup[-x - 1]); val = vsub(val, mv(mm(M, Ti), u[-x - 1])); M = mm(M, Ti)
    return val
def pullback(tup, u, phi): return [fox(tup, u, phi[i]) for i in range(1, R + 1)]
def push_tuple(tup, phi): return [rho_word(tup, phi[i]) for i in range(1, R + 1)]

# invariance of S under the 19 Artin generators (they move the tuple)
for i in range(1, R):
    phi = artin(i); tup2 = push_tuple(TUP, phi)
    for g in tup2: assert mm(g, g) == I6 and rank(msub(g, I6)) == 1
    PB = [pullback(TUP, BU[x], phi) for x in range(8)]
    for x in range(8):
        assert cocycle_rel(tup2, PB[x]) == [Z]*6
        for y in range(8): assert cup(tup2, PB[x], PB[y]) == Sg[x][y]
print('for each Artin generator sigma_1..sigma_19: S_{sigma(g)}(u o sigma, u\' o sigma) = S_g(u, u\') on b1..b8: True')

# signature, determinant, discriminant, isotropic subspace
h = msc(SQ, Sg)
assert ctr(h) == h
sig_h = hsig(h)
dh = det(h); assert isrational(dh)
dS = det(Sg)
print('h = sqrt(-3) S: Hermitian, signature', sig_h, '; det S =', ks(dS), '; det h = (sqrt-3)^8 det S =', ks(dh))
assert sig_h == (4, 4, 0) and dh != Z
def is_norm_cert(q):
    """find integers a, b, z > 0 (small search) with a^2 - ab + b^2 = q z^2 (so q = Nm((a + b w)/z))."""
    for zz in range(1, 50):
        t = q * zz * zz
        if t.denominator != 1: continue
        t = int(t); lim = int(2 * (t ** 0.5)) + 2
        for a in range(0, lim + 1):
            for b in range(-lim, lim + 1):
                if a*a - a*b + b*b == t: return (a, b, zz)
    return None
cert = is_norm_cert(dh[0])
assert dh[0] > 0 and cert is not None
a_, b_, z_ = cert
assert Fr(a_*a_ - a_*b_ + b_*b_, z_*z_) == dh[0]
print('det h > 0 and det h = Nm((%d%+dw)/%d): discriminant class = 1 = (-1)^4 (split)' % (a_, b_, z_))
assert all(Sg[x][y] == Z for x in range(4) for y in range(4))
print('S(b_x, b_y) = 0 for x, y <= 4: I = K<b1..b4> is a 4-dim totally isotropic K-subspace (a rational Lagrangian)')

# ================================================================== (d)
print('\n== (d) twists, logarithms, (H1)-(H4) ==')
def coords(lam):
    x = solve(B + cobl, lam); return x[:8]
def op_matrix(images):           # images[k] = lambda-vector of T(b_k) -> matrix with columns = coords
    cols = [coords(l) for l in images]
    return [[cols[k][r] for k in range(8)] for r in range(8)]
def formula_ii(tup, u, a, b):    # Severn 8.1(ii), one twist
    c = I6
    for i in range(a - 1, b): c = mm(c, tup[i])
    ug = [Z]*6; M = I6
    for i in range(a - 1, b): ug = vadd(ug, mv(M, u[i])); M = mm(M, tup[i])
    out = []
    for i in range(R):
        if a - 1 <= i <= b - 1:
            cgc = mm(mm(c, tup[i]), ctr(c))
            out.append(vsub(vadd(ug, mv(c, u[i])), mv(cgc, ug)))
        else: out.append(u[i])
    return out, [mm(mm(c, g), ctr(c)) if a - 1 <= i <= b - 1 else g for i, g in enumerate(tup)]
I8 = eye(8)
def mpow(A, e):
    M = eye(len(A))
    for _ in range(e): M = mm(M, A)
    return M
Ns = {}; info = {}
for j, (a, b) in enumerate(CURVES, 1):
    phi = full_twist(a, b)
    c = I6
    for i in range(a - 1, b): c = mm(c, TUP[i])
    k = 1; phik = phi
    while push_tuple(TUP, phik) != TUP:
        k += 1; phik = compose(phik, phi); assert k <= 12
    # T_j via Fox calculus on the words phi^k(l_i)
    imgs = []
    for x in range(8):
        u2 = pullback(TUP, BU[x], phik)
        assert cocycle_rel(TUP, u2) == [Z]*6
        # cross-check with Severn's closed formula (ii), iterated k times
        uu, tt = BU[x], TUP
        for _ in range(k): uu, tt = formula_ii(tt, uu, a, b)
        assert tt == TUP and uu == u2
        imgs.append(u_to_lam(u2))
    T = op_matrix(imgs)
    # T preserves S
    assert mm(mm(ctr(T), Sg), T) == Sg
    # order of the semisimple part: least m with T^m unipotent
    m = 1
    while not iszero(mpow(msub(mpow(T, m), I8), 8)):
        m += 1; assert m <= 60
    U = mpow(T, m); Nl = msub(U, I8)
    N = zeros(8); Pw = I8
    for e in range(1, 9):
        Pw = mm(Pw, Nl)
        if iszero(Pw): break
        N = madd(N, msc(K(Fr((-1) ** (e + 1), e)), Pw))
    Ns[j] = N
    info[j] = (k, m, rank(N), c == I6)
print('k_j, m_j, rk_K N_j, boundary product c = 1 ?')
for j in range(1, 18):
    print('  j=%2d [%2d,%2d]  k=%d m=%d rk=%d c=1:%s' % ((j,) + CURVES[j - 1] + info[j]))
print('number of curves with trivial boundary product:', sum(1 for j in info if info[j][3]))
assert sum(1 for j in info if info[j][3]) == 14
print('Fox-calculus pullback = Severn formula 8.1(ii) iterated k_j times, on b1..b8, all 17 curves: True')
print('every T_j preserves S: True')

# block form and comparison with printed X_j
sgn = None; match = True
for j in range(1, 18):
    N = Ns[j]
    assert all(N[r][cc] == Z for r in range(8) for cc in range(8) if not (r < 4 and cc >= 4)), 'not block form'
    X = [[N[r][cc] for cc in range(4, 8)] for r in range(4)]
    if X == XPRINT[j]: s_ = 1
    elif X == msc(K(-1), XPRINT[j]): s_ = -1
    else:
        s_ = 0; match = False
        print('  MISMATCH X_%d computed %s' % (j, mfmt(X)))
    sgn = s_ if sgn is None else (sgn if sgn == s_ else 0)
print('every N_j = [[0, X_j],[0, 0]] in the basis b1..b8: True')
print('computed X_j equal to the printed X_j (p. 29) for all 17 j, with common sign', sgn, ':', match)
assert match and sgn == 1

# (H1)
for i in Ns:
    for j in Ns: assert iszero(mm(Ns[i], Ns[j]))
print('(H1) N_i N_j = 0 for all 17 x 17 pairs: True')
# (H2)
cols = [[Ns[j][r][cc] for r in range(8)] for j in Ns for cc in range(8)]
Ibasis = rref([c for c in cols if any(x != Z for x in c)])[0]
assert len(Ibasis) == 4
E4 = [[ONE if r == k else Z for r in range(8)] for k in range(4)]
assert rank(Ibasis + E4) == 4
for j in Ns:
    for v in E4: assert mv(Ns[j], v) == [Z]*8
print('(H2) sum_j im N_j = K<b1..b4> = I (K-dim 4), totally isotropic (above), N_j(I) = 0: True')
# skew-adjointness, beta_j, (H3)
sigs = {}
for j in Ns:
    N = Ns[j]
    assert madd(mm(ctr(N), Sg), mm(Sg, N)) == zeros(8)          # S(Nx,y) + S(x,Ny) = 0
    beta = mm(Sg, N)                                              # beta(x,y) = S(x, N y) = x* S N y
    assert all(beta[r][cc] == Z for r in range(8) for cc in range(8) if r < 4 or cc < 4)
    b4 = [[beta[r][cc] for cc in range(4, 8)] for r in range(4, 8)]
    D = [[Sg[r][cc] for cc in range(4)] for r in range(4, 8)]
    assert b4 == mm(D, [[N[r][cc] for cc in range(4, 8)] for r in range(4)])
    sigs[j] = hsig(b4)
    if j == 1: print('   D X_1 first row:', [ks(x) for x in b4[0]])
tot = zeros(4)
for j in Ns:
    beta = mm(Sg, Ns[j]); tot = madd(tot, [[beta[r][cc] for cc in range(4, 8)] for r in range(4, 8)])
sig_tot = hsig(tot)
print('N_j skew-adjoint for S (N_j in u(h)); beta_j vanishes on I in both slots; beta_j|V/I = D X_j, D = lower-left block of S')
print('signature (pos, neg, zero) of beta_j on V_par/I:', {j: sigs[j] for j in sorted(sigs)})
print('signature of sum_j beta_j:', sig_tot)
assert all(s[0] == 0 for s in sigs.values()) and sig_tot == (0, 4, 0)
print('(H3) every beta_j negative semidefinite, sum negative definite: True')
for j in Ns:
    t = TABLE[j]
    assert (info[j][0], info[j][1], info[j][2], sigs[j]) == t, ('table row', j)
print('table of p. 28 (k_j, m_j, rk N_j, signature of beta_j) reproduced for all 17 rows: True')
# (H4)
qv = [[q for r in Ns[j] for x in r for q in x] for j in sorted(Ns)]
dq = qrank(qv)
print('(H4) Q-dimension of span{N_1..N_17} =', dq)
assert dq == 16
# printed level: same checks directly on the printed X_j and S
D = [[SPRINT[r][cc] for cc in range(4)] for r in range(4, 8)]
psig = {j: hsig(mm(D, XPRINT[j])) for j in XPRINT}
ptot = zeros(4)
for j in XPRINT: ptot = madd(ptot, mm(D, XPRINT[j]))
assert all(psig[j] == TABLE[j][3] for j in psig) and hsig(ptot) == (0, 4, 0)
assert qrank([[q for r in XPRINT[j] for x in r for q in x] for j in sorted(XPRINT)]) == 16
print('printed level (S and X_j as printed): D X_j Hermitian with the table signatures, sum (0,4,0), Q-rank 16: True')

# ------------------------------------------------------------------ Remark 8.6: pants
def par_dim(mons):
    """dim H^1_par of the r-holed sphere, loops with monodromies mons (product 1), free group on the first r-1 loops"""
    r = len(mons); Pm = I6
    for g in mons: Pm = mm(Pm, g)
    assert Pm == I6
    # unknowns: u_1..u_r in K^6 with sum Q_i u_i = 0 and u_i in im(1 - g_i)
    basis_cols = []
    for i, g in enumerate(mons):
        colsp = rref([[msub(I6, g)[rr][cc] for rr in range(6)] for cc in range(6)])[0]   # row space of (1-g)^T = col space
        for v in colsp: basis_cols.append((i, v))
    Q = Qs(mons)
    rel = [[mv(Q[i], v)[a] for (i, v) in basis_cols] for a in range(6)]
    zdim = len(basis_cols) - rank(rel) if basis_cols else 0
    cdim = rank([[x for g in mons for x in vsub(mv(g, e), e)] for e in eye(6)])
    return zdim - cdim
for x in CURVES:
    for y in CURVES:
        if x != y:
            assert x[1] < y[0] or y[1] < x[0] or (y[0] <= x[0] and x[1] <= y[1]) or (x[0] <= y[0] and y[1] <= x[1])
nodes = CURVES + [(1, 20)]
pd = []
for (a, b) in nodes:
    inner = [cv for cv in CURVES if a <= cv[0] and cv[1] <= b and cv != (a, b)]
    maxi = [cv for cv in inner if not any(o != cv and o[0] <= cv[0] and cv[1] <= o[1] for o in inner)]
    covered = set(i for cv in maxi for i in range(cv[0], cv[1] + 1))
    children = sorted(maxi + [(i, i) for i in range(a, b + 1) if i not in covered])
    nb = len(children) + (0 if (a, b) == (1, 20) else 1)
    assert nb == 3
    mons = []
    for (p, q) in children:
        M = I6
        for i in range(p - 1, q): M = mm(M, TUP[i])
        mons.append(M)
    if (a, b) != (1, 20):
        M = I6
        for g in mons: M = mm(M, g)
        mons.append(ctr(M))
    pd.append(par_dim(mons))
assert all(x == 0 for x in pd) and len(pd) == 18
print('\nRemark 8.6: the 17 curves are pairwise nested or disjoint and cut the sphere into 18 pairs of pants; '
      'parabolic H^1 of sigma on each pants = 0: True')
print('\nALL ASSERTIONS PASSED')
