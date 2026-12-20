"""AG.2 -- exact check of the Lie-algebra dimension 35 in A. Silaev, 'Non-split Weil sixfolds from cyclic covers',
Prop. 6.1 (sketch), for the twelve N = 8, n = 6 families of Silaev's Table 1 (unrefereed preprint; text layer /tmp/silaev.txt).

Run (from the repository root; Python 3.9, standard library only, 10 worker processes; about 2-3 minutes):
    python3 research/experiments/ag2-silaev-dim35.py > research/experiments/ag2-silaev-dim35.out

Model.  Family y^6 = prod_{i=1}^{7} (x - b_i)^{a_i} over the configuration space Conf_7(C) of ordered distinct
b_1..b_7 in C, with exponent a_8 = -sum a_i (mod 6) at infinity (this is Silaev's own normalisation:
'y^6 = prod_{i=0}^6 (x - b_i)^{a_i} (exponent a_7 at infinity)').  pi_1(C - {b}) = F_7 = <x_1..x_7>,
rho(x_i) = zeta^{a_i}, zeta = zeta_6 = 1 + w, w = e^{2 pi i/3}.  The pure braid group P_7 acts on F_7 by the
Artin automorphisms; rho o phi = rho for pure phi.  The monodromy on H^1(F_7, Q(w)_rho)
(crossed homomorphisms f(uv) = f(u) + rho(u) f(v), modulo principal ones; dim 7 - 1 = 6) is the matrix
M[j][k] = rho(d phi(x_j) / d x_k) (Fox calculus), acting on (f(x_1), ..., f(x_7)), passed to the quotient by
the principal line p = (rho(x_k) - 1)_k.  All arithmetic is exact in Q(w) (pairs of Fractions); no floating point.

Seeds: pure braids A_ij (i < j finite) with a_i + a_j = 0 mod 6; then rho(x_i x_j) = 1 and T = M(A_ij) is checked
to satisfy (T - 1)^2 = 0, rank(T - 1) = 1, so log T = T - 1 exactly.  Closure: the Q(w)-span of the logs is closed
under Ad(M(A_kl)^{+-1}) for all 21 pairs k < l and under brackets until it stops growing; the final span is then
re-checked to be closed under all 42 Ad's and all brackets of basis elements.  Also computed: the invariant
Hermitian form (space of solutions of g^* H g = H for all 21 generators), its signature, det of every generator
(a root of unity), tracelessness of the span, and skew-Hermitianity (X^* H + H X = 0) of every raw spanning element.
"""
import itertools, sys
from fractions import Fraction as Fr

# ---------------- Q(w), w^2 = -1 - w ----------------
Z = (Fr(0), Fr(0)); ONE = (Fr(1), Fr(0))
def add(x, y): return (x[0] + y[0], x[1] + y[1])
def sub(x, y): return (x[0] - y[0], x[1] - y[1])
def mul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0] - x[1]*y[1])
def conj(x): return (x[0] - x[1], -x[1])
def inv(x):
    n = x[0]*x[0] - x[0]*x[1] + x[1]*x[1]; c = conj(x)
    return (c[0]/n, c[1]/n)
def isz(x): return x[0] == 0 and x[1] == 0
ZETA = (Fr(1), Fr(1))   # zeta_6 = 1 + w
ZPOW = [ONE]
for _ in range(5): ZPOW.append(mul(ZPOW[-1], ZETA))
assert mul(ZPOW[5], ZETA) == ONE and all(not isz(sub(ZPOW[k], ONE)) for k in range(1, 6))

# ---------------- matrices over Q(w) ----------------
def mmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[ _dot(A[i], B, j, m) for j in range(p)] for i in range(n)]
def _dot(row, B, j, m):
    s0 = Fr(0); s1 = Fr(0)
    for k in range(m):
        a = row[k]; b = B[k][j]
        if (a[0] or a[1]) and (b[0] or b[1]):
            s0 += a[0]*b[0] - a[1]*b[1]; s1 += a[0]*b[1] + a[1]*b[0] - a[1]*b[1]
    return (s0, s1)
def msub(A, B): return [[sub(a, b) for a, b in zip(r, s)] for r, s in zip(A, B)]
def madd(A, B): return [[add(a, b) for a, b in zip(r, s)] for r, s in zip(A, B)]
def eye(n): return [[ONE if i == j else Z for j in range(n)] for i in range(n)]
def zero(n): return [[Z]*n for _ in range(n)]
def ctrans(A): return [[conj(A[j][i]) for j in range(len(A))] for i in range(len(A[0]))]
def iszero(A): return all(isz(x) for r in A for x in r)
def rank(A):
    M = [list(r) for r in A]; r = 0; rows = len(M); cols = len(M[0])
    for c in range(cols):
        piv = next((i for i in range(r, rows) if not isz(M[i][c])), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; ip = inv(M[r][c])
        M[r] = [mul(ip, x) for x in M[r]]
        for i in range(rows):
            if i != r and not isz(M[i][c]):
                f = M[i][c]; M[i] = [sub(x, mul(f, y)) for x, y in zip(M[i], M[r])]
        r += 1
    return r
def det(A):
    M = [list(r) for r in A]; n = len(M); d = ONE
    for c in range(n):
        piv = next((i for i in range(c, n) if not isz(M[i][c])), None)
        if piv is None: return Z
        if piv != c: M[c], M[piv] = M[piv], M[c]; d = sub(Z, d)
        d = mul(d, M[c][c]); ip = inv(M[c][c])
        for i in range(c+1, n):
            if not isz(M[i][c]):
                f = mul(M[i][c], ip); M[i] = [sub(x, mul(f, y)) for x, y in zip(M[i], M[c])]
    return d
def trace(A): 
    s = Z
    for i in range(len(A)): s = add(s, A[i][i])
    return s

# ---------------- free group, Artin action, Fox calculus ----------------
NF = 7
def winv(w): return [-g for g in reversed(w)]
def freered(w):
    out = []
    for g in w:
        if out and out[-1] == -g: out.pop()
        else: out.append(g)
    return out
def apply(phi, w):   # phi: dict i -> word (image of x_i)
    out = []
    for g in w: out += phi[g] if g > 0 else winv(phi[-g])
    return freered(out)
def compose(phi, psi):   # (phi o psi)(x) = phi(psi(x))
    return {i: apply(phi, psi[i]) for i in range(1, NF+1)}
IDA = {i: [i] for i in range(1, NF+1)}
def sigma(i, e):
    s = dict(IDA)
    if e == 1: s[i] = [i, i+1, -i]; s[i+1] = [i]
    else: s[i] = [i+1]; s[i+1] = [-(i+1), i, i+1]
    return s
def word_aut(letters):   # letters: list of (i, +-1); returns composite sigma_{l1} o sigma_{l2} o ...
    phi = IDA
    for (i, e) in letters: phi = compose(phi, sigma(i, e))
    return phi
def A_letters(i, j):   # A_ij = s_{j-1} ... s_{i+1} s_i^2 s_{i+1}^{-1} ... s_{j-1}^{-1}
    up = [(k, 1) for k in range(j-1, i, -1)]
    return up + [(i, 1), (i, 1)] + [(k, -1) for k in range(i+1, j)]
def inv_letters(L): return [(i, -e) for (i, e) in reversed(L)]

def magnus(phi, a):
    """7x7 matrix M[j][k] = rho(d phi(x_j)/d x_k), rho(x_i) = zeta^{a_i}."""
    M = [[Z]*NF for _ in range(NF)]
    for j in range(1, NF+1):
        w = phi[j]; e = 0   # e = exponent of rho(prefix)
        for g in w:
            k = abs(g)
            if g > 0:
                M[j-1][k-1] = add(M[j-1][k-1], ZPOW[e % 6]); e += a[k-1]
            else:
                e -= a[k-1]; M[j-1][k-1] = sub(M[j-1][k-1], ZPOW[e % 6])
    return M

def quotient(M, a):
    """Action on Z^1 / principal, coordinates u_i = f(x_i) - (p_i/p_7) f(x_7), i = 1..6."""
    p = [sub(ZPOW[ai % 6], ONE) for ai in a]
    ip7 = inv(p[6]); c = [mul(p[i], ip7) for i in range(6)]
    # check M p = p
    Mp = mmul(M, [[x] for x in p]); assert all(Mp[i][0] == p[i] for i in range(7)), 'principal line not fixed'
    QM = [[sub(M[i][k], mul(c[i], M[6][k])) for k in range(7)] for i in range(6)]
    return [row[:6] for row in QM]

# ---------------- echelon span over Q(w) of 6x6 matrices (36-vectors) ----------------
class Span:
    def __init__(self): self.rows = []; self.pivs = []; self.raw = []
    def reduce(self, v):
        v = list(v)
        for r, pv in zip(self.rows, self.pivs):
            f = v[pv]
            if not isz(f): v = [sub(x, mul(f, y)) for x, y in zip(v, r)]
        return v
    def add(self, X):
        v = self.reduce([x for row in X for x in row])
        pv = next((i for i, x in enumerate(v) if not isz(x)), None)
        if pv is None: return False
        ip = inv(v[pv]); v = [mul(ip, x) for x in v]
        for t in range(len(self.rows)):
            f = self.rows[t][pv]
            if not isz(f): self.rows[t] = [sub(x, mul(f, y)) for x, y in zip(self.rows[t], v)]
        self.rows.append(v); self.pivs.append(pv); self.raw.append(X)
        return True
    def contains(self, X):
        return all(isz(x) for x in self.reduce([x for row in X for x in row]))
    def dim(self): return len(self.rows)

def bracket(X, Y): return msub(mmul(X, Y), mmul(Y, X))

def charpoly(A):
    """Faddeev-LeVerrier: coefficients c_0..c_n of det(tI - A) = sum c_k t^k (exact)."""
    n = len(A); c = [Z]*(n+1); c[n] = ONE; Mk = zero(n)
    for k in range(1, n+1):
        Mk = madd(mmul(A, Mk), [[c[n-k+1] if i == j else Z for j in range(n)] for i in range(n)])
        t = trace(mmul(A, Mk)); c[n-k] = (-t[0]/k, -t[1]/k)
    return c

def hermitian_form(gens):
    """Solve g^* H g = H for all gens, H Hermitian. Returns list of basis forms (over Q)."""
    n = 6; basis = []
    for i in range(n): 
        H = zero(n); H[i][i] = ONE; basis.append(H)
    for i in range(n):
        for j in range(i+1, n):
            for z in (ONE, (Fr(1), Fr(2))):   # 1 and sqrt(-3) = 1 + 2w
                H = zero(n); H[i][j] = z; H[j][i] = conj(z); basis.append(H)
    cols = []
    for H in basis:
        col = []
        for g in gens:
            D = msub(mmul(mmul(ctrans(g), H), g), H)
            for r in D:
                for x in r: col += [x[0], x[1]]
        cols.append(col)
    # nullspace over Q of the matrix with these columns
    m = len(cols[0]); nb = len(cols)
    R = [[cols[c][r] for c in range(nb)] for r in range(m)]
    piv = []; r = 0
    for c in range(nb):
        p = next((i for i in range(r, m) if R[i][c] != 0), None)
        if p is None: continue
        R[r], R[p] = R[p], R[r]; f = R[r][c]; R[r] = [x/f for x in R[r]]
        for i in range(m):
            if i != r and R[i][c] != 0:
                g = R[i][c]; R[i] = [x - g*y for x, y in zip(R[i], R[r])]
        piv.append(c); r += 1
    free = [c for c in range(nb) if c not in piv]
    sols = []
    for fc in free:
        coef = [Fr(0)]*nb; coef[fc] = Fr(1)
        for t, pc in enumerate(piv): coef[pc] = -R[t][fc]
        H = zero(n)
        for k, cf in enumerate(coef):
            if cf: H = madd(H, [[(cf*x[0], cf*x[1]) for x in row] for row in basis[k]])
        sols.append(H)
    return sols

def signature(H):
    c = charpoly(H)
    assert all(x[1] == 0 for x in c), 'charpoly of Hermitian matrix not rational'
    co = [x[0] for x in c]   # c_0..c_6
    z = next(k for k in range(7) if co[k] != 0)   # multiplicity of root 0
    seq = [x for x in co[z:] if x != 0]
    pos = sum(1 for s, t in zip(seq, seq[1:]) if (s > 0) != (t > 0))
    return pos, 6 - z - pos, z

def run(fam, a, full_check=True, one_seed=False):
    """a: 7 finite exponents (in order of b_1..b_7); a8 at infinity = -sum mod 6."""
    a8 = (-sum(a)) % 6
    assert a8 != 0 and all(x % 6 for x in a)
    pairs = [(i, j) for i in range(1, NF+1) for j in range(i+1, NF+1)]
    G = {}; Ginv = {}
    for (i, j) in pairs:
        L = A_letters(i, j); phi = word_aut(L); phii = word_aut(inv_letters(L))
        assert compose(phi, phii) == IDA
        # pure: phi(x_k) is a conjugate of x_k; product x_1..x_7 fixed
        for k in range(1, NF+1):
            w = phi[k]; m = len(w)//2
            assert len(w) % 2 == 1 and w[m] == k and w[:m] == winv(w[m+1:])
        assert apply(phi, list(range(1, NF+1))) == list(range(1, NF+1))
        G[(i, j)] = quotient(magnus(phi, a), a); Ginv[(i, j)] = quotient(magnus(phii, a), a)
        assert mmul(G[(i, j)], Ginv[(i, j)]) == eye(6)
    gl = [G[p] for p in pairs] + [Ginv[p] for p in pairs]
    # determinants: roots of unity
    # Menet-Nguyen (arXiv:2310.10401v3, Thm 2.5 / Cor 2.7): rho_q(alpha_ij) - 1 has rank 1 and
    # det rho_q(alpha_ij) = q^{k_i + k_j}.  Check the Magnus matrices against this, pair by pair.
    dets = set(); detrule = True; rank1 = True
    for p in pairs:
        d = det(G[p]); k = next((k for k in range(6) if d == ZPOW[k]), None)
        assert k is not None, 'det not a 6th root of unity'; dets.add(k)
        detrule = detrule and k == (a[p[0]-1] + a[p[1]-1]) % 6
        rank1 = rank1 and rank(msub(G[p], eye(6))) == 1
    # invariant Hermitian form
    Hs = hermitian_form([G[p] for p in pairs])
    sig = signature(Hs[0]) if len(Hs) == 1 else None
    H = Hs[0] if len(Hs) == 1 else None
    # seeds
    seeds = [(i, j) for (i, j) in pairs if (a[i-1] + a[j-1]) % 6 == 0]
    if one_seed: seeds = seeds[:1]   # only the first such pair (Silaev: 'an adjacent pair ... gives a transvection')
    S = Span(); I6 = eye(6); seedinfo = []
    for p in seeds:
        N = msub(G[p], I6)
        ok = iszero(mmul(N, N)) and rank(N) == 1
        seedinfo.append(ok); assert ok
        S.add(N)
    # closure: Ad-closure by BFS, then brackets of all basis pairs, repeated until nothing new
    adpairs = list(zip(gl, gl[len(pairs):] + gl[:len(pairs)]))
    queue = list(S.raw)
    while True:
        while queue:
            new = []
            for X in queue:
                for g, gi in adpairs:
                    Y = mmul(mmul(g, X), gi)
                    if S.add(Y): new.append(Y)
            queue = new
        if S.dim() == 35 and all(isz(trace(X)) for X in S.raw):
            break   # span = sl_6 (traceless, dim 35): closed under everything; re-checked below if full_check
        queue = [B for X, Y in itertools.combinations(list(S.raw), 2) for B in [bracket(X, Y)] if S.add(B)]
        if not queue: break
    # final closure re-check (independent of the shortcut above)
    if full_check:
        closedAd = all(S.contains(mmul(mmul(g, X), gi)) for X in S.raw for g, gi in adpairs)
        closedBr = all(S.contains(bracket(X, Y)) for X, Y in itertools.combinations(S.raw, 2))
    else:
        closedAd = closedBr = 'not re-checked'
    traceless = all(isz(trace(X)) for X in S.raw)
    skew = all(iszero(madd(mmul(ctrans(X), H), mmul(H, X))) for X in S.raw) if H is not None else None
    line = ('%s finite a=%s a_inf=%d seeds=%d%s (all (T-1)^2=0, rk 1: %s) dets=zeta^%s '
          'det(A_ij)=zeta^(a_i+a_j) all pairs: %s, rk(A_ij-1)=1 all pairs: %s, inv_herm_forms=%d sig(+,-,0)=%s '
          'dim_Q(w)=%d closedAd=%s closedBr=%s traceless=%s skewHerm_raw=%s'
          % (fam, tuple(a), a8, len(seeds), ' %s' % (seeds,) if one_seed else '', all(seedinfo), sorted(dets),
             detrule, rank1, len(Hs), sig, S.dim(),
             closedAd, closedBr, traceless, skew))
    return line, S.dim()

def job(args): return run(*args)

TABLE1 = [(1,1,1,3,4,4,5,5), (1,1,2,2,3,5,5,5), (1,1,2,3,4,4,4,5), (1,1,3,3,3,4,4,5), (1,2,2,2,3,4,5,5),
          (1,2,2,3,3,3,5,5), (1,2,2,3,4,4,4,4), (1,2,3,3,3,4,4,4), (1,3,3,3,3,3,4,4), (2,2,2,2,3,4,4,5),
          (2,2,2,3,3,3,4,5), (2,2,3,3,3,3,3,5)]

if __name__ == '__main__':
    import multiprocessing as mp
    T2runs = [('T2[task order]', (3,3,3,3,3,1,4), True), ('T2[Silaev order]', (1,3,3,3,3,3,4), True),
              ('T2[inf=3]', (1,3,3,3,3,4,4), True), ('T2[inf=1]', (3,3,3,3,3,4,4), True),
              ('T2[task order, single seed]', (3,3,3,3,3,1,4), True, True),
              ('T2[Silaev order, single seed]', (1,3,3,3,3,3,4), True, True)]
    for fam in TABLE1: assert sum(fam) % 6 == 0
    P2 = [(str(fam), fam[:7], True) for fam in TABLE1]
    P3 = []
    for fam in TABLE1:
        for v in sorted(set(fam)):
            rest = list(fam); rest.remove(v)
            P3.append(('%s inf=%d' % (str(fam), v), tuple(rest), False))
    with mp.Pool(10) as pool:   # deterministic: results printed in job order
        out = pool.map(job, T2runs + P2 + P3, chunksize=1)
    o1, o2, o3 = out[:len(T2runs)], out[len(T2runs):len(T2runs)+len(P2)], out[len(T2runs)+len(P2):]
    print('Part 1: T2 = (1,3,3,3,3,3,4,4); several legitimate placements of the points')
    for line, _ in o1: print(line)
    print('Part 2: the twelve families of Silaev Table 1 (sorted; last exponent at infinity, as in Table 1)')
    for line, _ in o2: print(line)
    print('Part 3: same twelve families, each distinct exponent value placed at infinity (rest in sorted order)')
    for line, _ in o3: print(line)
    print('SUMMARY (Table 1 placement): ' + '; '.join('%s -> %d' % (f, d) for f, (_, d) in zip(TABLE1, o2)))
