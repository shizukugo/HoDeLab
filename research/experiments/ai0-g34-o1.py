"""AI-0 -- open item O1 of the blind review of B. Severn's G34 eightfold preprint (hexagon:2610.00387v2, unrefereed):
search for a braid fixing the tuple g = (s1,s1,...,s10,s10) whose monodromy on V_par does NOT preserve the
isotropic subspace I = K<b1..b4>.

Run from the repository root (Python 3.9, python-flint 0.6.0 for exact rationals; no GAP call):
    python3 research/experiments/ai0-g34-o1.py > research/experiments/ai0-g34-o1.out

The finite data (roots, Severn's basis b1..b8, the printed Gram matrix S) and the arithmetic of K = Q(w) are copied
from research/experiments/ah1-g34-check.py (Fraction replaced by flint.fmpq, an exact rational type, for speed).
Conventions (those of ah1-g34-check.py):
  * free group F_20 = <l_1..l_20>, rho(l_i) = g_i; Artin generator sigma_i: l_i -> l_i l_{i+1} l_i^-1, l_{i+1} -> l_i;
  * a braid word (a_1..a_n) (a = +i for sigma_i, -i for sigma_i^-1) is the automorphism phi_{a_1} o ... o phi_{a_n};
  * Hurwitz (right) action t.word = rho o phi, so t.sigma_i = (.., t_i t_{i+1} t_i^-1, t_i, ..);
  * cocycles are transported by pullback u -> u o phi (parabolic cocycles for t -> parabolic cocycles for t.word);
  * if g.word = g the monodromy on V_par is u -> u o phi, written in b1..b8 with columns = images;
  * if g.word = h g h^-1, the operator is u -> h^-1 (u o phi) (coefficient twist, Dettweiler-Wewers Thm 1.3).
Everything is exact (no floating point); every claimed check is an assert.  Deterministic: fixed seeds, no timings,
no paths in the output.  Exit code 0 and the final line 'ALL ASSERTIONS PASSED' mean every assert held.
"""
import random
from flint import fmpq as Fr          # exact rationals (python-flint)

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
def isrational(x): return x[1] == 0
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
def msub(A, B): return [[sub(a, b) for a, b in zip(r, s)] for r, s in zip(A, B)]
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

def refl(v):
    n = herm(v, v); assert isrational(n) and n != Z
    return [[sub(ONE if i == j else Z, mul(sc(2, mul(v[i], conj(v[j]))), inv(n))) for j in range(6)] for i in range(6)]
S_ = [refl(v) for v in ROOTS]
R = 20
TUP = [S_[i // 2] for i in range(R)]          # g_i = s_{ceil(i/2)}, 0-based
VEC = [ROOTS[i // 2] for i in range(R)]

# ================================================================== 0. V_par, Severn's basis, the form S (as in ah1-g34-check.py)
I6 = eye(6); I8 = eye(8)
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
def u_to_lam(u, vecs=VEC):
    lam = []
    for ui, v in zip(u, vecs):
        k = next(t for t in range(6) if v[t] != Z)
        l = mul(ui[k], inv(v[k])); assert vsc(l, v) == ui, 'value not in K v_i (not parabolic)'
        lam.append(l)
    return lam
Q0 = Qs(TUP)
relM = [[mv(Q0[i], VEC[i])[a] for i in range(R)] for a in range(6)]
Zpar = kernel(relM)
cob = [coboundary(TUP, [ONE if k == a else Z for k in range(6)]) for a in range(6)]
cobl = [u_to_lam(u) for u in cob]
assert len(Zpar) == 14 and rank(cobl) == 6
B = []
for k in range(1, 5):
    lam = [Z]*R; lam[2*k - 2] = ONE; lam[2*k - 1] = ONE; B.append(lam)
for k in range(5, 9):
    lam = [Z]*R
    for i, l in BTAB[k].items(): lam[i - 1] = l
    B.append(lam)
for b in B: assert cocycle_rel(TUP, lam_to_u(b)) == [Z]*6
BASIS = B + cobl
assert rank(BASIS) == 14
BU = [lam_to_u(b) for b in B]
def cup(tup, ua, ub):
    """Lemma 7.2 with a_i = c_i/2 (reflections), exactly as in ah1-g34-check.py"""
    Q = Qs(tup); F = [Z]*6; s = Z
    for i in range(len(tup)):
        ai = vsc(K(Fr(1, 2)), ua[i])
        assert vsub(ai, mv(tup[i], ai)) == ua[i]
        s = add(s, herm(vadd(mv(ctr(Q[i]), F), ai), ub[i]))
        F = vadd(F, mv(Q[i], ua[i]))
    return s
Sg = [[cup(TUP, BU[x], BU[y]) for y in range(8)] for x in range(8)]
assert Sg == SPRINT
print('== 0. setup ==')
print('dim V_par = 14 - 6 = 8; Severn basis b1..b8; Gram matrix S (Lemma 7.2) equals the printed S (p. 28): True')
print('I = K<b1..b4> (S vanishes on I x I): True' if all(Sg[x][y] == Z for x in range(4) for y in range(4)) else 1/0)
# exact coordinates of a parabolic cocycle at g in the basis b1..b8 (+ coboundaries), with reconstruction certificate
_, PIVC = rref(BASIS)
assert len(PIVC) == 14
def minv(A):
    n = len(A); M = [list(A[i]) + [ONE if i == j else Z for j in range(n)] for i in range(n)]
    Rr, p = rref(M); assert p == list(range(n))
    return [r[n:] for r in Rr]
AINV = minv([[BASIS[k][c] for c in PIVC] for k in range(14)])
def coords14(lam):
    x = [_dot([lam[c] for c in PIVC], [AINV[r][k] for r in range(14)]) for k in range(14)]
    recon = [Z]*R
    for k in range(14):
        if x[k] != Z: recon = vadd(recon, vsc(x[k], BASIS[k]))
    assert recon == lam, 'not a parabolic cocycle'
    return x
def vcoords(u): return coords14(u_to_lam(u))[:8]       # class of u in V_par, Severn coordinates

# ================================================================== 1. braids: conventions and exact transport
# words of braids: lists of nonzero ints a, +i = sigma_i, -i = sigma_i^{-1}, 1 <= i <= 19.
# phi_{+i}: l_i -> l_i l_{i+1} l_i^-1, l_{i+1} -> l_i     (ah1 convention);  phi_{-i} = phi_{+i}^{-1}:
#           l_i -> l_{i+1}, l_{i+1} -> l_{i+1}^-1 l_i l_{i+1}.
# word (a_1, ..., a_n) <-> automorphism phi = phi_{a_1} o ... o phi_{a_n}.
# Right (Hurwitz) action on tuples t (t_i = rho(l_i)): t.word = rho o phi, i.e. a_1 is applied first, with
#   t.sigma_i = (.., t_i t_{i+1} t_i^-1, t_i, ..),  t.sigma_i^-1 = (.., t_{i+1}, t_{i+1}^-1 t_i t_{i+1}, ..).
# Transport of cocycles (ah1 convention): u -> u o phi, a parabolic cocycle for t -> one for t.word.
# For a word with g.word = g, the monodromy operator on V_par is u -> u o phi; its matrix in b1..b8 has
# column k = coordinates of b_k o phi (same as op_matrix in ah1-g34-check.py).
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
def compose(phi, psi): return {i: subst(psi[i], phi) for i in psi}     # (phi o psi)(l_i) = phi(psi(l_i))
IDA = {i: (i,) for i in range(1, R + 1)}
def agen(a):
    i = abs(a); phi = dict(IDA)
    if a > 0: phi[i] = (i, i + 1, -i); phi[i + 1] = (i,)
    else: phi[i] = (i + 1,); phi[i + 1] = (-(i + 1), i, i + 1)
    return phi
def word_aut(wd):
    phi = IDA
    for a in wd: phi = compose(phi, agen(a))
    return phi
def rho_word(tup, wd):
    M = I6
    for x in wd: M = mm(M, tup[x - 1] if x > 0 else ctr(tup[-x - 1]))
    return M
def fox(tup, u, wd):
    val = [Z]*6; M = I6
    for x in wd:
        if x > 0: val = vadd(val, mv(M, u[x - 1])); M = mm(M, tup[x - 1])
        else:
            Ti = ctr(tup[-x - 1]); val = vsub(val, mv(mm(M, Ti), u[-x - 1])); M = mm(M, Ti)
    return val
def pullback(tup, u, phi): return [fox(tup, u, phi[i]) for i in range(1, R + 1)]
def push_tuple(tup, phi): return [rho_word(tup, phi[i]) for i in range(1, R + 1)]

# fast exact transport: every entry of every tuple in the braid orbit is a reflection; store it by its root,
# normalised to have first nonzero coordinate 1 (two reflections are equal iff the normalised roots are equal)
def nroot(r):
    k = next(t for t in range(6) if r[t] != Z); c = inv(r[k]); return tuple(mul(c, a) for a in r)
def rdat(r):
    r = nroot(r); return (r, inv(sc(Fr(1, 2), herm(r, r))))       # (root, 2/<r,r>)
def rapply(rd, x):                                                    # s_r x = x - 2<r,x>/<r,r> r
    r, c2 = rd; c = mul(herm(r, x), c2)
    if c == Z: return list(x)
    return [sub(a, mul(c, b)) for a, b in zip(x, r)]
def step(roots, us, a):
    i = abs(a) - 1; ri, rj = roots[i], roots[i + 1]
    if a > 0:
        new = rdat(rapply(ri, rj[0])); roots[i], roots[i + 1] = new, ri
        for u in us:
            ui, uj = u[i], u[i + 1]
            u[i] = vsub(vadd(ui, rapply(ri, uj)), rapply(new, ui)); u[i + 1] = ui
    else:
        new = rdat(rapply(rj, ri[0])); roots[i], roots[i + 1] = rj, new
        for u in us:
            ui, uj = u[i], u[i + 1]
            u[i] = uj; u[i + 1] = rapply(rj, vadd(vsub(ui, uj), rapply(ri, uj)))
def run(roots, us, wd):
    for a in wd: step(roots, us, a)
G0 = [rdat(v) for v in VEC]
def cp(us): return [list(u) for u in us]
def rkey(roots): return tuple(r[0] for r in roots)
G0KEY = rkey(G0)
def step_mat(tup, a):                      # independent matrix version of the Hurwitz action
    t = list(tup); i = abs(a) - 1
    if a > 0: t[i], t[i + 1] = mm(mm(tup[i], tup[i + 1]), ctr(tup[i])), tup[i]
    else: t[i], t[i + 1] = tup[i + 1], mm(mm(ctr(tup[i + 1]), tup[i]), tup[i + 1])
    return t

print('\n== 1. conventions: fast transport = Fox-calculus pullback of ah1 ==')
rng = random.Random(101)
for trial in range(40):
    wd = [rng.choice([1, -1]) * rng.randint(1, 19) for _ in range(rng.randint(1, 8))]
    phi = word_aut(wd); roots = list(G0); us = cp(BU); run(roots, us, wd)
    tup2 = push_tuple(TUP, phi)
    assert [refl(r[0]) for r in roots] == tup2
    for x in range(8): assert pullback(TUP, BU[x], phi) == us[x]
print('40 random words (seed 101, length 1..8): root-tracked tuple = rho o phi and transported b1..b8 = Fox pullback'
      ' u o phi: True')
print('(right action: for a concatenated word A B the operator matrices compose as M_{AB} = M_B M_A)')


def opm(wd):
    """matrix (basis b1..b8, columns = images) of u -> u o phi_wd on V_par; asserts g.wd = g"""
    roots = list(G0); us = cp(BU); run(roots, us, wd)
    assert rkey(roots) == G0KEY
    cols_ = [vcoords(u) for u in us]; return [[cols_[k][r] for k in range(8)] for r in range(8)]
def Sf(a, b): return _dot([conj(x) for x in a], mv(Sg, list(b)))      # S(a, b) in Severn coordinates

# ------------------------------------------------------------------ an auxiliary subspace U < I used as a diagnostic
# C0 = boundary of a disc containing points 3..12; rho(l_3...l_12) = s2 s2 ... s6 s6 = 1, so its Dehn twist fixes g.
P = I6
for i in range(2, 12): P = mm(P, TUP[i])
assert P == I6
TC0 = opm(list(range(3, 12)) * 10)                     # (sigma_3 ... sigma_11)^10
NC0 = msub(TC0, I8)
assert iszero(mm(NC0, NC0)) and rank(NC0) == 3
U3 = rref([[NC0[r][c] for r in range(8)] for c in range(8)])[0]
assert all(all(x == Z for x in u[4:]) for u in U3) and all(Sf(a, b) == Z for a in U3 for b in U3)
PAIRS = []
for k in range(10):
    lam = [Z]*R; lam[2*k] = ONE; lam[2*k + 1] = ONE; PAIRS.append(coords14(lam)[:8])
assert PAIRS[0] == [ONE] + [Z]*7
OUTP = [PAIRS[k] for k in (0, 6, 7, 8, 9)]
assert rank(OUTP) == 3 and rank(U3 + OUTP) == 3
print('\nauxiliary: C0 = curve around points 3..12, rho(C0) = s2 s2 ... s6 s6 = 1, Dehn twist T_C0 = (sigma_3...sigma_11)^10'
      ' fixes g;')
print('  N_C0 = T_C0 - 1 has N^2 = 0 and rank 3; U := im N_C0 < I is totally isotropic and equals the span of the pair')
print('  classes of pairs 1, 7, 8, 9, 10 (b1 = pair class of pair 1 lies in U); W := U^perp (dim 5) contains I: True')

# ================================================================== 2. systematic search
# gamma = beta . sigma_j^e . beta^-1 (word: beta, then j repeated e times, then beta^-1), where t = g.beta and e >= 1 is
# minimal with t.sigma_j^e = t. Then g.gamma = g exactly, and gamma's monodromy is: transport along beta, local
# operator u -> u o phi_j^e at t, transport back along beta^-1.
def local_e(roots, j):
    rr = [roots[j - 1], roots[j]]; orig = (rr[0][0], rr[1][0]); e = 0
    while True:
        step(rr, [], 1); e += 1
        if (rr[0][0], rr[1][0]) == orig: return e
        assert e <= 12
def vanishing_cocycle(roots, j):           # w_i = r at i = j, j+1 (the arc class of an equal adjacent pair)
    u = [[Z]*6 for _ in range(R)]; u[j - 1] = list(roots[j - 1][0]); u[j] = list(roots[j][0]); return u
def scal_of(x, r):                          # x = c r ; return c (asserts)
    k = next(t for t in range(6) if r[t] != Z); c = mul(x[k], inv(r[k])); assert vsc(c, r) == list(x); return c
def normvec(d):
    k = next(t for t in range(8) if d[t] != Z); c = inv(d[k]); return tuple(mul(c, a) for a in d)
def strand_perm(wd):
    p = list(range(1, R + 1))
    for a in wd:
        i = abs(a) - 1; p[i], p[i + 1] = p[i + 1], p[i]
    return p
def random_word(rng, L):
    wd = []
    while len(wd) < L:
        a = rng.choice([1, -1]) * rng.randint(1, 19)
        if wd and wd[-1] == -a: continue
        wd.append(a)
    return wd
DELTAS = {}            # normalised vanishing class -> (beta, j, delta, c) for its first occurrence
def analyse(wd):
    """every gamma built on beta = wd. For e = 1 the operator is T = 1 + delta c^T exactly (T(b_k) = b_k + c_k delta).
    returns (j, e, kind, flags) with flags = (moves I, moves b1, moves U pointwise, delta not in W)"""
    roots = list(G0); us = cp(BU); run(roots, us, wd)
    out = []; perm = strand_perm(wd)
    for j in range(1, R):
        e = local_e(roots, j)
        r2 = list(roots); u2 = cp(us)
        for _ in range(e): step(r2, u2, j)
        assert rkey(r2) == rkey(roots)                      # t.sigma_j^e = t exactly
        if e > 1:
            assert u2 == us                                 # the local operator is the identity on cocycles
            out.append((j, e, 'e=%d' % e, (False, False, False, False))); continue
        w = vanishing_cocycle(roots, j); cs = []
        for x in range(8):
            dlt = [vsub(a, b) for a, b in zip(u2[x], us[x])]
            c = scal_of(dlt[j - 1], w[j - 1]); assert dlt == [vsc(c, wi) for wi in w]; cs.append(c)
        rb = list(roots); wb = [w]; run(rb, wb, winv(wd))
        assert rkey(rb) == G0KEY                            # g.gamma = g exactly
        d = vcoords(wb[0])                                  # delta = class of the transported vanishing cocycle
        nz = any(x != Z for x in d)
        movI = nz and any(c != Z for c in cs[:4]) and any(x != Z for x in d[4:])
        movb1 = nz and cs[0] != Z
        movU = nz and any(_dot(u, cs) != Z for u in U3)
        offW = any(Sf(d, u) != Z for u in U3)
        same = (perm[j - 1] + 1) // 2 == (perm[j] + 1) // 2
        if nz:
            key = normvec(d)
            if key not in DELTAS: DELTAS[key] = (tuple(wd), j, d, cs)
        out.append((j, e, 'e=1 same-pair' if same else 'e=1 cross-pair', (movI, movb1, movU, offW)))
    return out

print('\n== 2. systematic search over gamma = beta sigma_j^e beta^-1 ==')
STRATA = [('short', 201, 5000, 0, 9), ('medium', 202, 5000, 10, 60), ('long', 203, 1500, 61, 120),
          ('vlong', 204, 1000, 300, 600)]
movers = []; TOT = {}
for name, seed, nb, lo, hi in STRATA:
    rng = random.Random(seed); st = {}; fl = [0, 0, 0, 0]
    for _ in range(nb):
        wd = random_word(rng, rng.randint(lo, hi))
        for (j, e, kind, f) in analyse(wd):
            k = (kind, f[0]); st[k] = st.get(k, 0) + 1
            for q in range(4): fl[q] += f[q]
            if f[0]: movers.append((len(wd), name, tuple(wd), j))
    ng = sum(st.values()); TOT[name] = (ng, fl)
    print('stratum %-6s seed %d: %d braids beta of length %d..%d; gammas tested %d' % (name, seed, nb, lo, hi, ng))
    for k in sorted(st): print('    %-16s moves I: %-5s count %d' % (k[0], k[1], st[k]))
    print('    gammas moving I: %d ; moving b1: %d ; not fixing U pointwise: %d ; with vanishing class outside W: %d'
          % tuple(fl))
NG = sum(v[0] for v in TOT.values()); NM = sum(v[1][0] for v in TOT.values())
print('TOTAL gammas tested: %d ; gammas whose monodromy does not preserve I: %d' % (NG, NM))
assert NM > 0
dl = list(DELTAS)
print('distinct nonzero vanishing classes delta (up to K-scalars): %d ; in I: %d ; outside I: %d ; K-span dimension %d'
      % (len(dl), sum(1 for d in dl if all(x == Z for x in d[4:])), sum(1 for d in dl if any(x != Z for x in d[4:])),
         rank([list(d) for d in dl])))

# ================================================================== 3. the witness, verified independently
print('\n== 3. explicit witness ==')
movers.sort(key=lambda m: m[0])                       # shortest beta first (stable: discovery order on ties)
L0, name0, wd0, j0 = movers[0]
print('shortest moving beta found: stratum %s, length %d' % (name0, L0))
def moving_positions(wd): return [j for (j, e, kind, f) in analyse(wd) if f[0]]
cur = list(wd0); changed = True
while changed:                                        # deterministic greedy shortening (delete one letter)
    changed = False
    for i in range(len(cur)):
        cand = list(red(cur[:i] + cur[i + 1:]))
        if moving_positions(cand): cur = cand; changed = True; break
BETA = cur; J = moving_positions(BETA)[0]
GW = BETA + [J] + list(winv(BETA))
print('after greedy letter deletion: beta of length %d' % len(BETA))
print('beta =', BETA)
print('j = %d, e = 1 ; gamma = beta . sigma_%d . beta^-1 (word of length %d):' % (J, J, len(GW)))
print('gamma =', GW)
roots = list(G0); run(roots, [], BETA)
perm = strand_perm(BETA)
assert roots[J - 1][0] == roots[J][0]
print('t = g.beta has t_%d = t_%d = reflection in the root %s' % (J, J + 1, [ks(x) for x in roots[J - 1][0]]))
print('strands at positions %d, %d of t come from points %d, %d of g (pairs %d and %d)'
      % (J, J + 1, perm[J - 1], perm[J], (perm[J - 1] + 1) // 2, (perm[J] + 1) // 2))
# (a) g.gamma = g with 6x6 matrices (independent of the root bookkeeping)
tup = TUP
for a in GW: tup = step_mat(tup, a)
assert tup == TUP
# (b) the automorphism of F_20 and Fox calculus (independent of the fast transport)
PHI = word_aut(GW)
assert push_tuple(TUP, PHI) == TUP
assert subst(tuple(range(1, R + 1)), PHI) == tuple(range(1, R + 1))
print('g.gamma = g exactly (6x6 matrices, and rho o phi_gamma = rho via the free-group automorphism): True ; h = 1')
print('free-group word lengths of phi_gamma(l_1..l_20):', [len(PHI[i]) for i in range(1, R + 1)])
IMG = [pullback(TUP, BU[x], PHI) for x in range(8)]
for u in IMG: assert cocycle_rel(TUP, u) == [Z]*6
cols = [vcoords(u) for u in IMG]
M = [[cols[k][r] for k in range(8)] for r in range(8)]
roots = list(G0); us = cp(BU); run(roots, us, GW)
assert rkey(roots) == G0KEY and [vcoords(u) for u in us] == cols
print('monodromy matrix of gamma on V_par (basis b1..b8, columns = images), Fox calculus = fast transport: True')
for r in M: print('   ', ', '.join(ks(e) for e in r))
assert mm(mm(ctr(M), Sg), M) == Sg
print('M* S M = S (gamma preserves the form S, hence h = sqrt(-3) S): True')
N = msub(M, I8)
assert rank(N) == 1 and iszero(mm(N, N))
dcol = next([N[r][c] for r in range(8)] for c in range(8) if any(N[r][c] != Z for r in range(8)))
rowS = [_dot([conj(a) for a in dcol], [Sg[x][y] for x in range(8)]) for y in range(8)]   # y -> S(delta, b_y)
p, q = next((p, q) for p in range(8) for q in range(8) if N[p][q] != Z)
cT = mul(N[p][q], inv(mul(dcol[p], rowS[q])))
assert N == [[mul(cT, mul(dcol[a], rowS[b])) for b in range(8)] for a in range(8)]
assert herm(dcol, mv(Sg, dcol)) == Z
print('M = 1 + c delta S(delta, .) : a transvection; delta = %s, c = %s, S(delta,delta) = 0: True'
      % ([ks(x) for x in dcol], ks(cT)))
LL = [[M[r][c] for c in range(4)] for r in range(4, 8)]
dimq = rank(LL)
print('dim_K (gamma(I) + I)/I = rank of the lower-left 4x4 block of M =', dimq)
assert dimq == 1
k0 = next(k for k in range(4) if any(M[r][k] != Z for r in range(4, 8)))
lam_img = u_to_lam(IMG[k0])
print('witness vector: b_%d in I ; gamma(b_%d) has Severn coordinates %s' % (k0 + 1, k0 + 1, [ks(x) for x in cols[k0]]))
print('  cocycle representative of gamma(b_%d): lambda_1..lambda_20 (u_i = lambda_i v_ceil(i/2)) =' % (k0 + 1),
      [ks(x) for x in lam_img])
r10 = rank(B[:4] + cobl); r11 = rank(B[:4] + cobl + [lam_img])
print('  rank_K [b1..b4, 6 coboundaries] = %d ; with gamma(b_%d) appended = %d  =>  gamma(b_%d) not in I + B^1'
      % (r10, k0 + 1, r11, k0 + 1))
assert r10 == 10 and r11 == 11
print('O1 witness: gamma fixes g exactly and its monodromy does NOT preserve I: True')

print('further independent moving gammas (first 5 by length): ',
      [(len(w_), j_) for (L_, n_, w_, j_) in movers[1:6]], '(beta length, j)')


# ================================================================== 4. deeper sampling bias, and absolute irreducibility
print('\n== 4. diagnostics: short braids are biased at deeper levels too; certificate of absolute irreducibility ==')
for name, seed, nb, lo, hi in STRATA:
    ng, fl = TOT[name]
    print('  %-6s (length %3d..%3d): moving I %4d ; moving b1 %4d ; not fixing U pointwise %4d ; delta outside W %4d'
          % (name, lo, hi, fl[0], fl[1], fl[2], fl[3]))
assert all(TOT[n][1][1] == 0 and TOT[n][1][2] == 0 and TOT[n][1][3] == 0 for n in ('short', 'medium'))
assert TOT['vlong'][1][1] > 0 and TOT['vlong'][1][3] > 0
print('  => every gamma built on a braid of length <= 60 fixes b1 and U pointwise and preserves W (I < W), although some')
print('     move I: the same sampling bias recurs one and two levels deeper. Longer, better-mixed braids remove it.')

# certificate: transvections whose vanishing classes span V_par and form a connected S-graph
dw = normvec(dcol); chosen = [dw]; src = {dw: (tuple(BETA), J)}
progress = True
while rank([list(c) for c in chosen]) < 8 and progress:
    progress = False
    for d in DELTAS:
        if d in chosen: continue
        if rank([list(c) for c in chosen] + [list(d)]) > rank([list(c) for c in chosen]) and \
                any(Sf(d, c) != Z for c in chosen):
            chosen.append(d); src[d] = DELTAS[d][:2]; progress = True; break
assert rank([list(c) for c in chosen]) == 8
TS = []
print('  %d stabiliser elements gamma_a = beta_a sigma_{j_a} beta_a^-1, each recomputed from its word:' % len(chosen))
for a, d in enumerate(chosen):
    wd, j = src[d]; gw = list(wd) + [j] + list(winv(wd))
    Mx = opm(gw)                                        # asserts g.gamma_a = g
    assert mm(mm(ctr(Mx), Sg), Mx) == Sg
    Nx = msub(Mx, I8); rS = [Sf(d, [ONE if t == y else Z for t in range(8)]) for y in range(8)]
    p, q = next((p, q) for p in range(8) for q in range(8) if Nx[p][q] != Z)
    c = mul(Nx[p][q], inv(mul(d[p], rS[q])))
    assert c != Z and Nx == [[mul(c, mul(d[x], rS[y])) for y in range(8)] for x in range(8)]
    TS.append(Mx)
    print('    a=%d: |beta| = %3d, j = %2d ; T_a = 1 + c delta_a S(delta_a, .), c = %-3s ; delta_a = %s' %
          (a + 1, len(wd), j, ks(c), [ks(x) for x in d]))
n = len(chosen)
adj = [[Sf(chosen[a], chosen[b]) != Z for b in range(n)] for a in range(n)]
seen = {0}; stack = [0]
while stack:
    a = stack.pop()
    for b in range(n):
        if adj[a][b] and b not in seen: seen.add(b); stack.append(b)
assert len(seen) == n
print('  the delta_a span V_par (rank 8) and the graph {a ~ b : S(delta_a, delta_b) != 0} is connected: True')
print('  lemma: if W\' (in V_par (x) C) is invariant under all T_a then for each a either delta_a in W\' or S(delta_a, W\') = 0;')
print('  connectivity gives all-or-none, so W\' = V_par or W\' is S-orthogonal to V_par, i.e. W\' = 0 (S nondegenerate).')

def alg_dim(gens):
    """K-dimension of the associative algebra generated by gens (and 1), by closure of an echelon basis"""
    rows = []; piv = []; queue = [I8]
    def reduce_add(A):
        v = [x for r in A for x in r]
        for rw, p in zip(rows, piv):
            if v[p] != Z:
                f = v[p]; v = [sub(a, mul(f, b)) for a, b in zip(v, rw)]
        p = next((i for i in range(64) if v[i] != Z), None)
        if p is None: return False
        c = inv(v[p]); rows.append([mul(c, a) for a in v]); piv.append(p); return True
    reduce_add(I8)
    while queue:
        A = queue.pop()
        for Gm in gens:
            Pm = mm(A, Gm)
            if reduce_add(Pm): queue.append(Pm)
    return len(rows)
dA = alg_dim(TS)
print('  independent check (Burnside): the K-algebra generated by T_1..T_%d has dimension %d = dim M_8(K)' % (n, dA))
assert dA == 64
print('  => these elements of Stab(g) act absolutely irreducibly on V_par by braid pullback: no nonzero proper subspace')
print('     of V_par (x) C (I, U, W and K b1 included) is invariant under the braid-pullback action of Stab(g)')
a1, b1_ = next((a, b) for a in range(n) for b in range(n) if adj[a][b])
P2 = mm(TS[a1], TS[b1_]); tr = Z
for i in range(8): tr = add(tr, P2[i][i])
assert tr != K(8)
print('  trace(T_%d T_%d) = %s != 8: the subgroup is not unipotent' % (a1 + 1, b1_ + 1, ks(tr)))
# ================================================================== 5. braids fixing g only up to conjugation by h
print('\n== 5. braids fixing g up to simultaneous conjugation by h (coefficient twist, DW Thm 1.3 / Lemma 8.1) ==')
TW = list(range(2, 20)) * 19                           # full twist about points 2..20, i.e. (sigma_2...sigma_19)^19
rng = random.Random(301)
for trial in range(4):
    beta = [] if trial == 0 else random_word(rng, rng.randint(10, 30))
    roots = list(G0); run(roots, [], beta)
    hroot = roots[0][0]; h = refl(hroot)               # c = t_2...t_20 = t_1^-1 = t_1 at t = g.beta
    gw = beta + TW + list(winv(beta))
    roots = list(G0); us = cp(BU); run(roots, us, gw)
    tw = [refl(r[0]) for r in roots]
    assert tw == [mm(mm(h, x), ctr(h)) for x in TUP] and tw != TUP
    assert any(mm(h, x) != mm(x, h) for x in TUP)        # h not central
    tw_us = [[mv(ctr(h), ui) for ui in u] for u in us]   # u -> h^-1 . (u o phi_gamma), a cocycle for g
    cols_ = [vcoords(u) for u in tw_us]
    Mh = [[cols_[k][r] for k in range(8)] for r in range(8)]
    assert Mh == I8
    print('  beta length %2d: gamma = beta . T_[2,20] . beta^-1 has g.gamma = h g h^-1, h = reflection in %s (not '
          'central); u -> h^-1 (u o phi_gamma) is the identity on V_par: True' % (len(beta), [ks(x) for x in hroot]))
print('(T_[2,20] is the twist about the complement of point 1: trivial as a mapping class of the 20-pointed sphere.)')

print('\nO1 RESOLVED - I MOVES: an explicit braid fixing g has monodromy not preserving I')
print('ALL ASSERTIONS PASSED')
