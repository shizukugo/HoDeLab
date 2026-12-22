import sys, time, os, subprocess
from fractions import Fraction as Fr
import numpy as np

T0 = time.time()
def elog(*a):
    print('[%7.1fs]' % (time.time() - T0), *a, file=sys.stderr, flush=True)

# ---------------- Q(zeta8): a0 + a1 z + a2 z^2 + a3 z^3, z^4 = -1 ----------------
F0 = (0, 0, 0, 0); F1 = (1, 0, 0, 0); ZETA = (0, 1, 0, 0); IU = (0, 0, 1, 0)
SQ2 = (0, 1, 0, -1)          # z + z^7 = z - z^3
SQM2 = (0, 1, 0, 1)          # z + z^3
def fadd(a, b): return (a[0]+b[0], a[1]+b[1], a[2]+b[2], a[3]+b[3])
def fsub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2], a[3]-b[3])
def fneg(a): return (-a[0], -a[1], -a[2], -a[3])
def fmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0 - a1*b3 - a2*b2 - a3*b1,
            a0*b1 + a1*b0 - a2*b3 - a3*b2,
            a0*b2 + a1*b1 + a2*b0 - a3*b3,
            a0*b3 + a1*b2 + a2*b1 + a3*b0)
def fscal(q, a): return (q*a[0], q*a[1], q*a[2], q*a[3])
def fgal(a, t):
    r = [0, 0, 0, 0]
    for i in range(4):
        e = (i*t) % 8
        if e < 4: r[e] += a[i]
        else: r[e-4] -= a[i]
    return tuple(r)
def fconj(a): return fgal(a, 7)
def fsig(a): return fgal(a, 3)
def finv(a):
    p = fmul(fmul(fgal(a, 3), fgal(a, 5)), fgal(a, 7))
    n = fmul(a, p)
    assert n[1] == n[2] == n[3] == 0 and n[0] != 0
    return tuple(Fr(x) / n[0] for x in p)
def fiszero(a): return a[0] == 0 and a[1] == 0 and a[2] == 0 and a[3] == 0
def fnorm(a):  # canonical hashable form
    return tuple(Fr(x) for x in a)

# matrices: tuple of rows
def mident(n): return tuple(tuple(F1 if i == j else F0 for j in range(n)) for i in range(n))
def mmul(A, B):
    n = len(A); m = len(B[0]); k = len(B)
    out = []
    for i in range(n):
        row = []
        for j in range(m):
            s = F0
            for l in range(k):
                if not fiszero(A[i][l]) and not fiszero(B[l][j]):
                    s = fadd(s, fmul(A[i][l], B[l][j]))
            row.append(s)
        out.append(tuple(row))
    return tuple(out)
def mvec(A, v):
    out = []
    for row in A:
        s = F0
        for a, x in zip(row, v):
            if not fiszero(a) and not fiszero(x):
                s = fadd(s, fmul(a, x))
        out.append(s)
    return tuple(out)
def mgal(A, t): return tuple(tuple(fgal(x, t) for x in r) for r in A)
def mscal(c, A): return tuple(tuple(fmul(c, x) for x in r) for r in A)
def msub(A, B): return tuple(tuple(fsub(x, y) for x, y in zip(r, s)) for r, s in zip(A, B))
def vnorm(v): return tuple(fnorm(x) for x in v)

def rank_F(rows):
    """rank of a list of row vectors over Q(zeta8)"""
    M = [list(r) for r in rows]
    if not M: return 0
    nr, nc = len(M), len(M[0]); r = 0
    for c in range(nc):
        piv = None
        for i in range(r, nr):
            if not fiszero(M[i][c]): piv = i; break
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = finv(M[r][c])
        M[r] = [fmul(inv, x) for x in M[r]]
        for i in range(nr):
            if i != r and not fiszero(M[i][c]):
                f = M[i][c]
                M[i] = [fsub(x, fmul(f, y)) for x, y in zip(M[i], M[r])]
        r += 1
        if r == nr: break
    return r

def refl(v):
    """unitary reflection of order 2 with root v (column-vector convention)"""
    n = len(v)
    vv = F0
    for x in v: vv = fadd(vv, fmul(fconj(x), x))
    assert vv[1:] == (0, 0, 0)
    c = Fr(2) / vv[0]
    return tuple(tuple(fsub(F1 if i == j else F0, fscal(c, fmul(v[i], fconj(v[j])))) for j in range(n)) for i in range(n))

# ---------------- permutation representation on an orbit of vectors ----------------
class PermGroupRep:
    def __init__(self, gens, v0, name):
        self.name = name; self.gens_mat = gens; n = len(v0)
        pts = [vnorm(v0)]; idx = {pts[0]: 0}; i = 0
        while i < len(pts):
            for g in gens:
                w = vnorm(mvec(g, pts[i]))
                if w not in idx:
                    idx[w] = len(pts); pts.append(w)
            i += 1
        self.pts = pts; self.idx = idx; self.deg = len(pts)
        self.gens = [np.array([idx[vnorm(mvec(g, p))] for p in pts], dtype=np.int16) for g in gens]
        # base: standard basis vectors
        self.base = []
        for j in range(n):
            e = tuple(F1 if k == j else F0 for k in range(n))
            self.base.append(idx[vnorm(e)])
        self.dim = n
    def key(self, P):
        """P: (m, deg) array of perms -> int64 keys from images of the base"""
        d = np.int64(self.deg); k = np.zeros(P.shape[0], dtype=np.int64)
        for b in reversed(self.base):
            k = k * d + P[:, b].astype(np.int64)
        return k
    def enumerate(self):
        ident = np.arange(self.deg, dtype=np.int16)[None, :]
        allP = [ident]; keys = self.key(ident); frontier = ident
        known = np.sort(keys)
        while frontier.shape[0]:
            cand = np.concatenate([g[frontier] for g in self.gens])  # g o x
            ck = self.key(cand)
            ck_u, first = np.unique(ck, return_index=True)
            new = ~np.isin(ck_u, known)
            frontier = cand[first[new]]
            if frontier.shape[0]:
                allP.append(frontier)
                known = np.sort(np.concatenate([known, ck_u[new]]))
        P = np.concatenate(allP)
        K = self.key(P)
        order = np.argsort(K, kind='stable')
        self.P = P[order]; self.K = K[order]; self.order = P.shape[0]
        self.Pinv = np.empty_like(self.P)
        rows = np.arange(self.order)[:, None]
        self.Pinv[rows, self.P] = np.arange(self.deg, dtype=np.int16)[None, :]
        self.inv = self.lookup(self.key(self.Pinv))
        self.ident = int(self.lookup(self.key(ident))[0])
    def lookup(self, keys):
        i = np.searchsorted(self.K, keys)
        assert np.all(i < self.order) and np.all(self.K[np.minimum(i, self.order - 1)] == keys)
        return i
    def mat(self, i):
        """matrix of element index i (columns = images of basis vectors)"""
        cols = [self.pts[self.P[i, b]] for b in self.base]
        return tuple(tuple(cols[j][r] for j in range(self.dim)) for r in range(self.dim))
    def mul_left(self, gidx, xidx):
        """indices of g o x (matrix product g*x) for arrays gidx, xidx (broadcast)"""
        gidx = np.asarray(gidx); xidx = np.asarray(xidx)
        img = self.P[xidx][..., self.base]  # images of base under x
        out = np.take_along_axis(self.P[gidx], img.reshape(img.shape[0], -1), axis=1) if img.ndim == 2 else None
        return out
    def mul(self, a, b):
        """vectorized product a*b for equal-length index arrays"""
        a = np.asarray(a); b = np.asarray(b)
        imgs = self.P[b][:, self.base]                     # (m,4)
        res = np.take_along_axis(self.P[a], imgs.astype(np.int64), axis=1)  # (m,4)
        d = np.int64(self.deg); k = np.zeros(len(a), dtype=np.int64)
        for j in reversed(range(len(self.base))):
            k = k * d + res[:, j].astype(np.int64)
        return self.lookup(k)
    def conj_map(self, g):
        """array c with c[x] = index of g x g^-1, for all x"""
        gp = self.P[g]; gi = self.Pinv[g]
        imgs = self.P[:, gi[self.base]]          # x(g^-1 b)
        res = gp[imgs]                            # g x g^-1 (b)
        d = np.int64(self.deg); k = np.zeros(self.order, dtype=np.int64)
        for j in reversed(range(len(self.base))):
            k = k * d + res[:, j].astype(np.int64)
        return self.lookup(k)

def components(n, maps, extra_init=None):
    """connected components (min label) of the graph on range(n) with edges x -- m[x]"""
    lab = np.arange(n, dtype=np.int64)
    while True:
        old = lab.copy()
        for m in maps:
            np.minimum.at(lab, m, lab)          # lab[m[x]] <= lab[x]
            lab = np.minimum(lab, lab[m])       # lab[x] <= lab[m[x]]
        while True:
            l2 = lab[lab]
            if np.array_equal(l2, lab): break
            lab = l2
        if np.array_equal(lab, old): return lab

# ---------------- GAP interface ----------------
GAP = os.path.expanduser('~/opt/gap-4.14.0/gap')
def run_gap(code, timeout=1800):
    r = subprocess.run([GAP, '-q', '-b', '--quitonbreak', '-o', '8g'], input=code + '\nQUIT;\n',
                       capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0 or 'Error' in r.stdout or 'Error' in r.stderr:
        raise RuntimeError('GAP failed: ' + r.stdout[-2000:] + r.stderr[-2000:])
    return r.stdout
def gap_perm(p):  # numpy perm (0-based images) -> GAP PermList
    return 'PermList([' + ','.join(str(int(x) + 1) for x in p) + '])'
def gap_cyc(a):
    terms = []
    for k, c in enumerate(a):
        c = Fr(c)
        if c != 0: terms.append('(%s)*E(8)^%d' % (str(c), k))
    return '+'.join(terms) if terms else '0'
def gap_mat(A):
    return '[' + ','.join('[' + ','.join(gap_cyc(x) for x in r) + ']' for r in A) + ']'

def subgroup_mask(G, gidx):
    mask = np.zeros(G.order, dtype=bool); mask[G.ident] = True
    front = np.array([G.ident]); gidx = np.array(gidx)
    while len(front):
        a = np.repeat(front, len(gidx)); b = np.tile(gidx, len(front))
        c = np.unique(G.mul(a, b))
        c = c[~mask[c]]
        mask[c] = True; front = c
    return mask


def setup_d():
    roots = [(1,0,0,0), (1,-1,0,0), (0,1,-1,0), (0,0,1,-1), (0,0,1,'i'), (1,1,1,1)]
    def tof(x): return IU if x == 'i' else (Fr(x), 0, 0, 0)
    gens = [refl(tuple(tof(x) for x in r)) for r in roots] + [mscal(ZETA, mident(4))]
    G = PermGroupRep(gens, tuple(F1 if k == 0 else F0 for k in range(4)), 'd'); G.enumerate()
    G.gen_idx = [int(x) for x in G.lookup(G.key(np.array(G.gens)))]
    G.W = subgroup_mask(G, G.gen_idx[:6])
    return G
def setup_f():
    h = Fr(1, 2)
    def fr(x): return (Fr(x), 0, 0, 0)
    gens = [refl((fr(0), fr(1), fr(-1), fr(0))), refl((fr(0), fr(0), fr(1), fr(-1))), refl((fr(0), fr(0), fr(0), fr(1))),
            refl((fr(h), fr(-h), fr(-h), fr(-h)))]
    s2 = fscal(Fr(1, 2), SQ2)
    tau = ((s2, s2, F0, F0), (s2, fneg(s2), F0, F0), (F0, F0, s2, s2), (F0, F0, s2, fneg(s2)))
    gens += [tau, mscal(IU, mident(4))]
    G = PermGroupRep(gens, tuple(F1 if k == 0 else F0 for k in range(4)), 'f'); G.enumerate()
    G.gen_idx = [int(x) for x in G.lookup(G.key(np.array(G.gens)))]
    G.W = subgroup_mask(G, G.gen_idx[:4])
    return G

def class_data(G):
    cm = [G.conj_map(g) for g in G.gen_idx]
    lab = components(G.order, cm)
    reps = np.unique(lab)
    sizes = np.bincount(lab, minlength=G.order)[reps]
    G.cls_lab = lab; G.cls_reps = [int(r) for r in reps]; G.cls_size = [int(s) for s in sizes]
    G.cls_of = {r: i for i, r in enumerate(G.cls_reps)}
    mats = [G.mat(r) for r in G.cls_reps]
    G.cls_mat = mats
    I = mident(4)
    G.cls_rank = [rank_F(msub(m, I)) for m in mats]
    code = 'SizeScreen([4096,4096]);;\nreps := [' + ',\n'.join(gap_mat(m) for m in mats) + '];;\n' + '''
for g in reps do
  o := Order(g);
  m := List([0..o-1], j -> Sum([0..o-1], k -> TraceMat(g^k)*E(o)^(-k*j))/o);
  Print(o, " ", JoinStringsWithSeparator(List(m, String), " "), "\\n");
od;'''
    out = run_gap(code).strip().split('\n')
    assert len(out) == len(mats)
    G.cls_spec = []; G.cls_order = []
    for line in out:
        a = [int(x) for x in line.split()]
        o = a[0]; m = a[1:]; assert len(m) == o and sum(m) == 4 and all(x >= 0 for x in m)
        spec = []
        for j, mu in enumerate(m): spec += [Fr(j, o)] * mu
        G.cls_spec.append(tuple(sorted(spec))); G.cls_order.append(o)
    for i in range(len(mats)):
        assert G.cls_rank[i] == 4 - sum(1 for x in G.cls_spec[i] if x == 0)
    tr = []
    for m in mats:
        t = F0
        for k in range(4): t = fadd(t, m[k][k])
        tr.append(t)
    G.cls_trace = tr
    return G

def spec_str(sp):
    out = []; i = 0
    while i < len(sp):
        j = i
        while j < len(sp) and sp[j] == sp[i]: j += 1
        s = '0' if sp[i] == 0 else '%d/%d' % (sp[i].numerator, sp[i].denominator)
        out.append(s if j - i == 1 else '%s_%d' % (s, j - i)); i = j
    return '(' + ','.join(out) + ')'


from math import gcd
from itertools import combinations_with_replacement

def gap_group_code(G):
    return 'G := Group([' + ','.join(gap_perm(g) for g in G.gens) + ']);;\n'

def struct_consts(G, multisets):
    """exact number of tuples (in the given order of classes) with product 1, via GAP character table"""
    code = 'SizeScreen([4096,4096]);;\n' + gap_group_code(G)
    code += 'reps := [' + ','.join(gap_perm(G.P[r]) for r in G.cls_reps) + '];;\n'
    code += 'sizes := [' + ','.join(str(s) for s in G.cls_size) + '];;\n'
    code += 'mss := [' + ','.join('[' + ','.join(str(i + 1) for i in ms) + ']' for ms in multisets) + '];;\n'
    code += '''
cc := ConjugacyClasses(G);; ct := CharacterTable(G);; irr := Irr(ct);;
Assert(0, Size(G) = %d);
pos := List([1..Length(reps)], i -> First([1..Length(cc)], j -> Size(cc[j]) = sizes[i] and Order(Representative(cc[j])) = Order(reps[i]) and reps[i] in cc[j]));;
Assert(0, Set(pos) = [1..Length(cc)]);
Print("NCLASSES ", Length(cc), "\\n");
for ms in mss do
  s := Sum(irr, chi -> Product(ms, i -> chi[pos[i]]) / chi[1]^(Length(ms)-2));
  s := s * Product(ms, i -> sizes[i]) / Size(G);
  Print("SC ", s, "\\n");
od;
''' % G.order
    out = run_gap(code)
    lines = [l for l in out.split('\n') if l.startswith('SC ')]
    assert len(lines) == len(multisets)
    nc = [l for l in out.split('\n') if l.startswith('NCLASSES')][0]
    assert int(nc.split()[1]) == len(G.cls_reps)
    return [int(l.split()[1]) for l in lines]

def exponent(G):
    e = 1
    for o in G.cls_order: e = e * o // gcd(e, o)
    return e

def enumerate_multisets(G, u=4):
    """class multisets with sum of ranks 6+2u, N >= 11, CW balance for all Galois conjugates"""
    e = exponent(G)
    ts = [t for t in range(1, e) if gcd(t, e) == 1]
    nontriv = [i for i in range(len(G.cls_reps)) if G.cls_rank[i] >= 1]
    rank1 = [i for i in nontriv if G.cls_rank[i] == 1]
    special = [i for i in nontriv if 2 <= G.cls_rank[i] <= 4]
    assert len(rank1) == 1
    R = rank1[0]
    def age(i, t): return sum((t * x) - ((t * x).numerator // (t * x).denominator) for x in G.cls_spec[i])
    ages = {i: [age(i, t) for t in ts] for i in nontriv}
    cands = []
    total = 6 + 2 * u
    for k in range(0, 4):
        for ms in combinations_with_replacement(special, k):
            exc = sum(G.cls_rank[i] - 1 for i in ms)
            if exc > 3: continue
            nR = total - sum(G.cls_rank[i] for i in ms)
            N = k + nR
            assert N >= 11
            full = list(ms) + [R] * nR
            ok = all(sum(ages[i][j] for i in full) == u + 3 for j in range(len(ts)))
            if ok: cands.append((tuple(ms), nR))
    return R, cands, e


import flint

# ---------------- polynomials over Q(zeta8): lists low -> high ----------------
def ptrim(p):
    p = list(p)
    while p and fiszero(p[-1]): p.pop()
    return p
def pmul(p, q):
    if not p or not q: return []
    r = [F0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if fiszero(a): continue
        for j, b in enumerate(q):
            if not fiszero(b): r[i + j] = fadd(r[i + j], fmul(a, b))
    return ptrim(r)
def pdivmod(p, q):
    p = list(ptrim(p)); q = ptrim(q); dq = len(q) - 1; inv = finv(q[-1])
    if len(p) < len(q): return [], p
    quo = [F0] * (len(p) - dq)
    for k in range(len(p) - 1 - dq, -1, -1):
        c = fmul(p[k + dq], inv); quo[k] = c
        if not fiszero(c):
            for j in range(dq + 1): p[k + j] = fsub(p[k + j], fmul(c, q[j]))
    return ptrim(quo), ptrim(p[:dq])
def pmonic(p):
    p = ptrim(p); inv = finv(p[-1]); return [fnorm(fmul(inv, a)) for a in p]
def pgcd(p, q):
    p = ptrim(p); q = ptrim(q)
    while q:
        _, r = pdivmod(p, q); p, q = q, r
    return pmonic(p)
def pgal(p, t): return [fgal(a, t) for a in p]
def pnorm_Q(p):
    """prod over Gal(Q(z8)/Q) of kappa_t(p), as an fmpq_poly"""
    r = [F1]
    for t in (1, 3, 5, 7): r = pmul(r, pgal(p, t))
    for a in r: assert a[1] == a[2] == a[3] == 0
    return flint.fmpq_poly([flint.fmpq(Fr(a[0]).numerator, Fr(a[0]).denominator) for a in r])
def charpoly_F(A):
    """Faddeev-LeVerrier; returns monic coefficient list low->high"""
    n = len(A); c = [F0] * (n + 1); c[n] = F1
    Mk = tuple(tuple(F0 for _ in range(n)) for _ in range(n)); I = mident(n)
    for k in range(1, n + 1):
        AM = mmul(A, Mk)
        Mk = tuple(tuple(fadd(AM[i][j], fmul(c[n - k + 1], I[i][j])) for j in range(n)) for i in range(n))
        AMk = mmul(A, Mk)
        tr = F0
        for i in range(n): tr = fadd(tr, AMk[i][i])
        c[n - k] = fscal(Fr(-1, k), tr)
    return [fnorm(a) for a in c]
def companion(p):
    p = pmonic(p); d = len(p) - 1
    return tuple(tuple((F1 if i == j + 1 else F0) if j < d - 1 else fneg(p[i]) for j in range(d)) for i in range(d))
def minv(A):
    n = len(A); M = [list(A[i]) + [F1 if i == j else F0 for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if not fiszero(M[i][c]))
        M[c], M[piv] = M[piv], M[c]
        inv = finv(M[c][c]); M[c] = [fmul(inv, x) for x in M[c]]
        for i in range(n):
            if i != c and not fiszero(M[i][c]):
                f = M[i][c]; M[i] = [fsub(x, fmul(f, y)) for x, y in zip(M[i], M[c])]
    return tuple(tuple(r[n:]) for r in M)
def kron(A, B):
    return tuple(tuple(fmul(A[i][j], B[k][l]) for j in range(len(A)) for l in range(len(B))) for i in range(len(A)) for k in range(len(B)))

def euler_phi(k):
    r = k; m = k; p = 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0: m //= p
            r -= r // p
        p += 1
    if m > 1: r -= r // m
    return r
def is_cyclo_factor(f):
    """f: primitive irreducible fmpz_poly; returns k if f = Phi_k (k <= 2 e^2), else 0"""
    e = f.degree(); hits = [k for k in range(1, 2 * e * e + 1) if euler_phi(k) == e and flint.fmpz_poly.cyclotomic(k) == f]
    assert len(hits) <= 1
    k = hits[0] if hits else 0
    assert bool(k) == bool(f.is_cyclotomic())
    return k
def q_factors(qp):
    """irreducible factors over Q (primitive integer polynomials) with multiplicities"""
    _, facs = qp.numer().factor()
    return facs

def P0_of(chi):
    """non-root-of-unity part of chi in F[x] (monic)"""
    facs = q_factors(pnorm_Q(chi))
    cyc = [f for f, m in facs if is_cyclo_factor(f)]
    rem = pmonic(chi)
    for f in cyc:
        fF = [(Fr(int(c)), 0, 0, 0) for c in f.coeffs()]
        while True:
            g = pgcd(rem, fF)
            if len(g) == 1: break
            rem, r = pdivmod(rem, g); assert not r
            rem = pmonic(rem)
    # remaining roots are not roots of unity: its norm has no cyclotomic factor
    assert all(not is_cyclo_factor(f) for f, m in q_factors(pnorm_Q(rem))) if len(rem) > 1 else True
    return rem

def sign_ab(x, y):
    """sign of x + y*sqrt2 (x, y rational)"""
    if x >= 0 and y >= 0: return 0 if (x == 0 and y == 0) else 1
    if x <= 0 and y <= 0: return -1
    if x > 0: return 1 if x * x > 2 * y * y else -1
    return 1 if 2 * y * y > x * x else -1
def realquad_ab(t):
    """t in Q(sqrt2) inside F: returns (a, b) with t = a + b sqrt2"""
    a0, a1, a2, a3 = t
    assert a2 == 0 and a1 == -a3
    return Fr(a0), Fr(a1)

def b2_test(P0):
    """Lemma 6.2: returns (holds, degree of N, list of factor degrees)"""
    C1 = companion(P0); C2 = companion(pgal(P0, 3))
    R = charpoly_F(kron(C2, minv(C1)))
    Nq = pnorm_Q(R)
    facs = q_factors(Nq)
    holds = all(not is_cyclo_factor(f) for f, m in facs)
    return holds, Nq.degree(), sorted((f.degree(), m) for f, m in facs), R

# ---------------- cocycles and the braid action ----------------
class Cocycle:
    def __init__(self, mats):
        self.T = mats; self.N = len(mats); I = mident(4)
        # prefix products t_1...t_{i-1}
        pre = [I]
        for m in mats: pre.append(mmul(pre[-1], m))
        assert pre[-1] == I, 'product not 1'
        self.pre = pre
        # parabolic bases
        self.imgs = []; unknown_vecs = []
        for i, t in enumerate(mats):
            D = msub(t, I); cols = []
            for j in range(4):
                col = tuple(D[r][j] for r in range(4))
                if rank_F(cols + [col]) > len(cols): cols.append(col)
            self.imgs.append(cols)
            for c in cols: unknown_vecs.append((i, c))
        self.r = [len(c) for c in self.imgs]
        # constraint: sum_i pre[i] u_i = 0 ; columns of the 4 x n system
        cols = [mvec(pre[i], c) for i, c in unknown_vecs]
        n = len(cols)
        rows = [[cols[j][r] for j in range(n)] for r in range(4)]
        ns = nullspace_F(rows, n)
        self.basis = []
        for v in ns:
            u = [(F0, F0, F0, F0) for _ in range(self.N)]
            for coef, (i, c) in zip(v, unknown_vecs):
                if not fiszero(coef):
                    u[i] = tuple(fadd(u[i][k], fmul(coef, c[k])) for k in range(4))
            self.basis.append(u)
        self.dimZ = len(self.basis); self.dimB = 4  # V^G = 0 checked by caller
    def block_data(self, i, j, o):
        T = self.T; I = mident(4)
        Q = []; P = I
        for l in range(i, j + 1):
            Q.append(P); P = mmul(P, T[l])
        S = (tuple(tuple(F0 for _ in range(4)) for _ in range(4)))
        Pq = I
        for q in range(o):
            S = tuple(tuple(fadd(a, b) for a, b in zip(r1, r2)) for r1, r2 in zip(S, Pq)); Pq = mmul(Pq, P)
        assert Pq == I, 'block product order'
        D = [mmul(msub(I, T[m]), S) for m in range(i, j + 1)]
        return (i, j, Q, D)
    def twist(self, u, bd):
        """pull-back of cocycle values u along the o-th power of the full twist of block i..j (0-based)"""
        i, j, Q, D = bd
        cX = (F0, F0, F0, F0)
        for l in range(i, j + 1):
            cX = tuple(fadd(a, b) for a, b in zip(cX, mvec(Q[l - i], u[l])))
        out = list(u)
        for m in range(i, j + 1):
            out[m] = tuple(fadd(a, b) for a, b in zip(u[m], mvec(D[m - i], cX)))
        return out
    def coords(self, u):
        """coordinates of a cocycle in self.basis"""
        if not hasattr(self, '_piv'):
            flat = [[x for vec in b for x in vec] for b in self.basis]  # dimZ x 4N
            self._flat = flat
            # choose pivot columns
            n = len(flat[0]); piv = []; cur = []
            for c in range(n):
                cand = piv + [c]
                sub = [[row[k] for k in cand] for row in flat]
                if rank_F([list(x) for x in zip(*sub)]) == len(cand): piv.append(c)
                if len(piv) == self.dimZ: break
            self._piv = piv
            B = tuple(tuple(flat[r][c] for r in range(self.dimZ)) for c in piv)  # square: rows piv, cols basis
            self._Binv = minv(B)
        fu = [x for vec in u for x in vec]
        rhs = tuple(fu[c] for c in self._piv)
        x = mvec(self._Binv, rhs)
        # verify
        for c in range(len(fu)):
            s = F0
            for r in range(self.dimZ):
                if not fiszero(x[r]) and not fiszero(self._flat[r][c]): s = fadd(s, fmul(x[r], self._flat[r][c]))
            assert fnorm(s) == fnorm(fu[c])
        return x
    def monodromy(self, blocks):
        """matrix (columns = images of basis) of pull-back along prod of twists; blocks = [(i,j,o),...] applied in order"""
        cols = []; bds = [self.block_data(*b) for b in blocks]
        for b in self.basis:
            u = b
            for bd in bds: u = self.twist(u, bd)
            cols.append(self.coords(u))
        n = self.dimZ
        return tuple(tuple(cols[c][r] for c in range(n)) for r in range(n))

def nullspace_F(rows, n):
    M = [list(r) for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if not fiszero(M[i][c])), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; inv = finv(M[r][c]); M[r] = [fmul(inv, x) for x in M[r]]
        for i in range(len(M)):
            if i != r and not fiszero(M[i][c]):
                f = M[i][c]; M[i] = [fsub(x, fmul(f, y)) for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    free = [c for c in range(n) if c not in piv]
    out = []
    for fc in free:
        v = [F0] * n; v[fc] = F1
        for i, pc in enumerate(piv): v[pc] = fneg(M[i][fc])
        out.append(v)
    return out


# ---------------- free group check of the braid conventions ----------------
def fg_reduce(w):
    out = []
    for x in w:
        if out and out[-1] == -x: out.pop()
        else: out.append(x)
    return out
def fg_inv(w): return [-x for x in reversed(w)]
def sigma_aut(i, sign):
    """automorphism (dict gen -> word) of sigma_i^{sign}, generators 1..N, i 0-based"""
    a, b = i + 1, i + 2
    if sign > 0: return {a: [a, b, -a], b: [a]}
    return {a: [b], b: [-b, a, b]}
def fg_apply(aut, w):
    out = []
    for x in w:
        if abs(x) in aut: out += aut[x] if x > 0 else fg_inv(aut[abs(x)])
        else: out.append(x)
    return fg_reduce(out)
def braid_image(word, x):
    """image of generator x under automorphism s1 o s2 o ... o sk of word [(i,sign),...]"""
    w = [x]
    for (i, s) in reversed(word): w = fg_apply(sigma_aut(i, s), w)
    return w
def full_twist_word(i, j):
    k = j - i + 1
    return [(l, 1) for l in range(i, j)] * k
def check_twist_convention(N=7):
    for (i, j) in [(0, 1), (1, 3), (2, 6), (0, N - 1)]:
        X = list(range(i + 1, j + 2))
        for m in range(1, N + 1):
            img = braid_image(full_twist_word(i, j), m)
            exp = fg_reduce(X + [m] + fg_inv(X)) if i + 1 <= m <= j + 1 else [m]
            assert img == exp, (i, j, m, img, exp)
    # product x1...xN is fixed by every generator
    for i in range(N - 1):
        for s in (1, -1):
            img = []
            for m in range(1, N + 1): img += braid_image([(i, s)], m)
            assert fg_reduce(img) == list(range(1, N + 1))
    return True

def tuple_act(T, word, conj, inv):
    """right action of a braid word on a tuple of group elements; conj(a,b) = a b a^-1"""
    T = list(T)
    for (i, s) in word:
        a, b = T[i], T[i + 1]
        if s > 0: T[i], T[i + 1] = conj(a, b), a
        else: T[i], T[i + 1] = b, conj(inv(b), a)
    return T

def fox_cocycle_value(word, mats, u, invmats):
    """c(word) for cocycle with values u on generators, c(xy) = c(x) + x c(y)"""
    res = (F0, F0, F0, F0); P = mident(4)
    for x in word:
        if x > 0:
            res = tuple(fadd(a, b) for a, b in zip(res, mvec(P, u[x - 1]))); P = mmul(P, mats[x - 1])
        else:
            Pi = mmul(P, invmats[-x - 1])
            res = tuple(fsub(a, b) for a, b in zip(res, mvec(Pi, u[-x - 1]))); P = Pi
    return res
def check_twist_formula(C, blocks):
    """compare the closed formula with Fox calculus on the explicit braid word"""
    mats = C.T; inv = [minv(m) for m in mats]
    word = []
    for (i, j, o) in blocks: word += full_twist_word(i, j) * o
    imgs = [braid_image(word, m) for m in range(1, C.N + 1)]
    for b in C.basis[:3]:
        u = b
        for blk in blocks: u = C.twist(u, C.block_data(*blk))
        v = [fox_cocycle_value(w, mats, b, inv) for w in imgs]
        assert [vnorm(x) for x in u] == [vnorm(x) for x in v]
    return True

from itertools import permutations

# ---------------- groups with a full multiplication table ----------------
class TabGroup:
    def __init__(self, MT, name):
        self.MT = MT; self.n = MT.shape[0]; self.name = name
        idr = np.nonzero(np.all(MT == np.arange(self.n)[None, :], axis=1))[0]
        assert len(idr) == 1; self.ident = int(idr[0])
        self.inv = np.argmax(MT == self.ident, axis=1)
        assert np.all(MT[np.arange(self.n), self.inv] == self.ident)
    def conj(self, g, x):
        """g x g^-1 (broadcasting)"""
        return self.MT[self.MT[g, x], self.inv[g]]
    def order_of_subgroup(self, gens):
        gens = np.unique(np.asarray(gens, dtype=np.int64))
        mask = np.zeros(self.n, dtype=bool); mask[self.ident] = True
        front = np.array([self.ident])
        while len(front):
            c = np.unique(self.MT[front[:, None], gens[None, :]].ravel())
            c = c[~mask[c]]; mask[c] = True; front = c
        return int(mask.sum())
    def centralizer(self, x):
        return np.nonzero(self.MT[x, :] == self.MT[:, x])[0]

def tabgroup_from_perm(G):
    MT = np.empty((G.order, G.order), dtype=np.int32)
    allidx = np.arange(G.order)
    for a in range(G.order):
        MT[a] = G.mul(np.full(G.order, a), allidx)
    return TabGroup(MT, G.name)

def components_perm(n, maps):
    """connected components (min label) for a family of bijections of range(n)"""
    lab = np.arange(n, dtype=np.int64)
    while True:
        old = lab.copy()
        for m in maps:
            t = np.minimum(lab, lab[m]); lab = t; lab[m] = np.minimum(lab[m], t)
        while True:
            l2 = lab[lab]
            if np.array_equal(l2, lab): break
            lab = l2
        if np.array_equal(lab, old): return lab

def closure_reach(n, maps, start_mask):
    """set of points reachable from start_mask under the maps and their inverses"""
    inv_maps = []
    for m in maps:
        im = np.empty_like(m); im[m] = np.arange(n); inv_maps.append(im)
    reach = start_mask.copy(); front = np.nonzero(reach)[0]
    while len(front):
        nb = np.unique(np.concatenate([m[front] for m in maps + inv_maps]))
        nb = nb[~reach[nb]]; reach[nb] = True; front = nb
    return reach

# ---------------- braid moves on arrays of tuples ----------------
def apply_sigma(TG, arr, i, s):
    """arr: (m, k) element indices; right action of sigma_i^s (s = +1 / -1), returns new array"""
    a = arr[:, i]; b = arr[:, i + 1]; out = arr.copy()
    if s > 0:
        out[:, i] = TG.conj(a, b); out[:, i + 1] = a
    else:
        out[:, i] = b; out[:, i + 1] = TG.conj(TG.inv[b], a)
    return out
def apply_word(TG, arr, word):
    for (i, s) in word: arr = apply_sigma(TG, arr, i, s)
    return arr

# ---------------- pair-free sets ----------------
def pair_free(TG, refl, k, conj_gens):
    """B_k x Inn orbits on k-tuples of the class refl; returns (#classes, #tuples) of pair-free orbits"""
    r = len(refl); n = r ** k
    pos = -np.ones(TG.n, dtype=np.int64); pos[refl] = np.arange(r)
    codes = np.arange(n, dtype=np.int64)
    digits = np.empty((n, k), dtype=np.int64); c = codes.copy()
    for p in reversed(range(k)): digits[:, p] = c % r; c //= r
    arr = refl[digits]
    def enc(a):
        d = pos[a]; assert np.all(d >= 0)
        out = np.zeros(a.shape[0], dtype=np.int64)
        for p in range(k): out = out * r + d[:, p]
        return out
    maps = [enc(apply_sigma(TG, arr, i, 1)) for i in range(k - 1)]
    maps += [enc(TG.conj(g, arr)) for g in conj_gens]
    has_pair = np.zeros(n, dtype=bool)
    for i in range(k - 1): has_pair |= digits[:, i] == digits[:, i + 1]
    reach = closure_reach(n, maps, has_pair)
    pf = np.nonzero(~reach)[0]
    if len(pf) == 0: return 0, 0, 0
    idx = -np.ones(n, dtype=np.int64); idx[pf] = np.arange(len(pf))
    sub = [idx[m[pf]] for m in maps]
    for m in sub: assert np.all(m >= 0)
    lab = components_perm(len(pf), sub)
    lab_inn = components_perm(len(pf), sub[k - 1:])
    return len(np.unique(lab)), len(np.unique(lab_inn)), len(pf)


# ---------------- fast certificate engine (regular representation over Q, flint) ----------------
def reg_scalar(a):
    """4x4 rational matrix of multiplication by a in basis 1,z,z^2,z^3 (column j = a z^j)"""
    cols = []; zj = F1
    for j in range(4):
        cols.append(fmul(a, zj)); zj = fmul(zj, ZETA)
    return [[Fr(cols[j][i]) for j in range(4)] for i in range(4)]
def fq(x):
    x = Fr(x); return flint.fmpq(x.numerator, x.denominator)
def reg_mat(A):
    n = len(A); m = len(A[0]); out = [[0] * (4 * m) for _ in range(4 * n)]
    for r in range(n):
        for c in range(m):
            if fiszero(A[r][c]): continue
            R = reg_scalar(A[r][c])
            for i in range(4):
                for j in range(4): out[4 * r + i][4 * c + j] = R[i][j]
    return flint.fmpq_mat(4 * n, 4 * m, [fq(x) for row in out for x in row])
def vec_to_q(v):
    """F-vector -> list of Q coordinates"""
    return [Fr(c) for x in v for c in x]

class CertEngine:
    def __init__(self, mats):
        self.C = Cocycle(mats); C = self.C
        self.N = len(mats); self.mats = mats
        self.reg = [reg_mat(m) for m in mats]
        self.I16 = reg_mat(mident(4))
        # Q-basis: z^a b_j, column 4j+a
        n = C.dimZ; N = self.N
        cols = []
        for b in C.basis:
            zb = b
            for a in range(4):
                cols.append([c for v in zb for c in vec_to_q(v)])
                zb = [tuple(fmul(ZETA, x) for x in v) for v in zb]
        self.ncol = len(cols)
        self.X0 = [flint.fmpq_mat(16, self.ncol, [fq(cols[c][16 * m + r]) for r in range(16) for c in range(self.ncol)]) for m in range(N)]
        C.coords(C.basis[0])  # sets F pivots
        prow = [4 * (p // 4) * 4 // 4 for p in C._piv]  # F-row index p -> Q rows 4p..4p+3
        self.qpiv = [4 * p + a for p in C._piv for a in range(4)]
        B = flint.fmpq_mat(len(self.qpiv), self.ncol, [fq(cols[c][rw]) for rw in self.qpiv for c in range(self.ncol)])
        self.Binv = B.inv()
    def block(self, i, j):
        """returns (q, z, regQ list, regD list) for the minimal q with P^q scalar"""
        P = self.I16; Q = []
        for l in range(i, j + 1):
            Q.append(P); P = P * self.reg[l]
        Pq = P; q = 1; S = self.I16
        while True:
            # P^q scalar?  test on the F-matrix level via the regular representation
            z = self.scalar_of(Pq)
            if z is not None: break
            S = S + Pq; Pq = Pq * P; q += 1
            assert q <= 200
        D = [(self.I16 - self.reg[m]) * S for m in range(i, j + 1)]
        return (i, j, q, z, Q, D, reg_mat(mscal(z, mident(4))))
    def scalar_of(self, Pq):
        """if the 16x16 regular matrix is a scalar F-matrix z*I return z, else None"""
        e = [[Pq[r, c] for c in range(16)] for r in range(16)]
        z = tuple(Fr(int(e[a][0].p), int(e[a][0].q)) for a in range(4))
        Z = reg_mat(mscal(z, mident(4)))
        return z if Z == Pq else None
    def apply(self, X, bd):
        i, j, q, z, Q, D, Zr = bd
        cX = Q[0] * X[i]
        for l in range(i + 1, j + 1): cX = cX + Q[l - i] * X[l]
        out = list(X)
        for m in range(i, j + 1): out[m] = Zr * X[m] + D[m - i] * cX
        return out
    def monodromy_Q(self, bds):
        X = self.X0
        for bd in bds: X = self.apply(X, bd)
        rows = []
        for rw in self.qpiv:
            m, r = divmod(rw, 16)
            rows.append([X[m][r, c] for c in range(self.ncol)])
        Y = flint.fmpq_mat(len(self.qpiv), self.ncol, [x for row in rows for x in row])
        MQ = self.Binv * Y
        # verify invariance: full reconstruction equals X
        for m in range(self.N):
            assert self.X0[m] * MQ == X[m]
        return MQ
    def F_matrix(self, MQ):
        n = self.C.dimZ
        return tuple(tuple(tuple(Fr(int(MQ[4 * i + a, 4 * j].p), int(MQ[4 * i + a, 4 * j].q)) for a in range(4)) for j in range(n)) for i in range(n))

def has_noncyclotomic_factor(qp):
    return any(not is_cyclo_factor(f) for f, m in q_factors(qp))


# ---------------- core analysis (AM-2 style normal form), generic over a TabGroup ----------------
class CoreSpace:
    """product-one tuples (specials first, then c reflections) modulo Inn, with restricted braid moves"""
    def __init__(self, TG, cls, special_marks, refl_mark, c, conj_gens, rot=False):
        self.TG = TG; self.cls = cls; self.refl = refl_mark; self.c = c
        self.m = len(special_marks); self.k = self.m + c
        self.shapes = sorted(set(permutations(special_marks)))
        self.shapes = [tuple(s) + (refl_mark,) * c for s in self.shapes]
        self.shape_id = {s: i for i, s in enumerate(self.shapes)}
        self.pos = {}; self.toRep = {}; self.cent = {}
        for mk, el in cls.items():
            p = -np.ones(TG.n, dtype=np.int64); p[el] = np.arange(len(el)); self.pos[mk] = p
            rep = int(el[0]); toRep = -np.ones(len(el), dtype=np.int64); toRep[0] = TG.ident
            front = [rep]
            while front:
                nf = []
                for x in front:
                    g = int(toRep[p[x]])
                    for h in conj_gens:
                        y = int(TG.conj(h, x))
                        if toRep[p[y]] < 0:
                            toRep[p[y]] = int(TG.MT[g, TG.inv[h]]); nf.append(y)
                front = nf
            assert np.all(toRep >= 0)
            assert np.all(TG.conj(toRep, el) == rep)
            self.toRep[mk] = toRep
            cen = TG.centralizer(rep)
            allel = np.unique(np.concatenate(list(cls.values())))
            sig = TG.conj(cen[:, None], allel[None, :])
            _, first = np.unique(sig, axis=0, return_index=True)
            self.cent[mk] = cen[np.sort(first)]
        self.radix = {s: [len(cls[mk]) for mk in s] for s in self.shapes}
        self.offset = []; off = 0
        for s in self.shapes:
            self.offset.append(off); sz = 1
            for r in self.radix[s]: sz *= r
            off += sz
        self.offset = np.array(self.offset + [off], dtype=np.int64)
        assert off < 2 ** 62
        self.rot = rot
    def encode(self, arr, sid):
        s = self.shapes[sid]; code = np.zeros(arr.shape[0], dtype=np.int64)
        for p, mk in enumerate(s):
            d = self.pos[mk][arr[:, p]]; assert np.all(d >= 0)
            code = code * len(self.cls[mk]) + d
        return code + self.offset[sid]
    def decode(self, codes):
        sids = np.searchsorted(self.offset, codes, side='right') - 1
        out = []
        for sid in np.unique(sids):
            sel = np.nonzero(sids == sid)[0]; s = self.shapes[sid]
            c = codes[sel] - self.offset[sid]
            arr = np.empty((len(sel), self.k), dtype=np.int64)
            for p in reversed(range(self.k)):
                r = len(self.cls[s[p]]); arr[:, p] = self.cls[s[p]][c % r]; c //= r
            out.append((int(sid), sel, arr))
        return out
    def p0(self, s):
        """first position whose marked class has more than one element"""
        return next(p for p, mk in enumerate(s) if len(self.cls[mk]) > 1)
    def canon(self, arr, sid):
        s = self.shapes[sid]; p0 = self.p0(s); mk = s[p0]
        g = self.toRep[mk][self.pos[mk][arr[:, p0]]]
        a1 = self.TG.conj(g[:, None], arr)
        best = None
        for cc in self.cent[mk]:
            code = self.encode(self.TG.conj(cc, a1), sid)
            best = code if best is None else np.minimum(best, code)
        return best
    def enumerate(self):
        TG = self.TG; allc = []
        for sid, s in enumerate(self.shapes):
            p0 = self.p0(s)
            choices = [np.array([self.cls[s[p]][0]]) if p == p0 else self.cls[s[p]] for p in range(self.k - 1)]
            pc = next(p for p in range(self.k - 1) if len(choices[p]) > 1)
            for y in choices[pc]:
                ch = list(choices); ch[pc] = np.array([y])
                arr = ch[0][:, None].astype(np.int64)
                prod = ch[0].astype(np.int64)
                for p in range(1, self.k - 1):
                    el = ch[p]
                    arr = np.concatenate([np.repeat(arr, len(el), axis=0), np.tile(el, arr.shape[0])[:, None]], axis=1)
                    prod = TG.MT[np.repeat(prod, len(el)), np.tile(el, len(prod))]
                last = TG.inv[prod]
                ok = self.pos[s[-1]][last] >= 0
                if not np.any(ok): continue
                arr = np.concatenate([arr[ok], last[ok][:, None]], axis=1)
                allc.append(np.unique(self.canon(arr, sid)))
        self.codes = np.unique(np.concatenate(allc))
        return len(self.codes)
    def moves(self):
        m, k = self.m, self.k; mv = []
        for i in range(m - 1): mv += [[(i, 1)], [(i, -1)]]
        mv += [[(m - 1, 1), (m - 1, 1)], [(m - 1, -1), (m - 1, -1)]]
        for i in range(m, k - 1): mv += [[(i, 1)], [(i, -1)]]
        return mv
    def apply_move(self, codes, word):
        out = np.empty(len(codes), dtype=np.int64)
        for sid, sel, arr in self.decode(codes):
            s = list(self.shapes[sid])
            for (i, sg) in word:
                arr = apply_sigma(self.TG, arr, i, sg); s[i], s[i + 1] = s[i + 1], s[i]
            nsid = self.shape_id[tuple(s)]
            out[sel] = self.canon(arr, nsid)
        return out
    def classes(self):
        maps = []
        for w in self.moves():
            img = self.apply_move(self.codes, w)
            idx = np.searchsorted(self.codes, img)
            assert np.all(self.codes[np.minimum(idx, len(self.codes) - 1)] == img)
            maps.append(idx)
        lab = components_perm(len(self.codes), maps)
        reps = np.unique(lab)
        out = []
        for r in reps:
            (sid, sel, arr), = self.decode(self.codes[[r]])
            order = self.TG.order_of_subgroup(arr[0])
            out.append(dict(rep=arr[0].copy(), sid=sid, size=int(np.sum(lab == r)), order=order))
        self.lab = lab
        return out

def exchange_search(TG, core, core_marks, s, refl_mark, target, max_states=400000):
    """BFS over B_{k+2} from (core, s, s): find a tuple with an adjacent equal reflection pair whose
    complementary core generates a group of order > target. Returns (word, new core, new marks, order)."""
    start = tuple(int(x) for x in core) + (int(s), int(s))
    marks0 = tuple(core_marks) + (refl_mark, refl_mark)
    k2 = len(start)
    seen = {(start, marks0): None}; front = [(start, marks0)]
    order_cache = {}
    while front:
        arr = np.array([f[0] for f in front], dtype=np.int64)
        nf = []
        for i in range(k2 - 1):
            for sg in (1, -1):
                new = apply_sigma(TG, arr, i, sg)
                for row, (old, mk) in zip(new.tolist(), front):
                    mk2 = list(mk); mk2[i], mk2[i + 1] = mk2[i + 1], mk2[i]
                    key = (tuple(row), tuple(mk2))
                    if key in seen: continue
                    seen[key] = ((old, mk), (i, sg))
                    nf.append(key)
                    for p in range(k2 - 1):
                        if row[p] == row[p + 1] and mk2[p] == refl_mark and mk2[p + 1] == refl_mark:
                            comp = tuple(row[:p] + row[p + 2:])
                            ck = tuple(sorted(set(comp)))
                            if ck not in order_cache: order_cache[ck] = TG.order_of_subgroup(list(ck))
                            if order_cache[ck] > target:
                                word = []; cur = key
                                while seen[cur] is not None:
                                    prev, w = seen[cur]; word.append(w); cur = prev
                                word.reverse()
                                cm = tuple(mk2[:p] + mk2[p + 2:])
                                return word, comp, cm, order_cache[ck], p
        front = nf
        if len(seen) > max_states: return None
    return None


# ---------------- (d): O_2, the quotient S6 and the base ----------------
def d_structure(G):
    code = 'SizeScreen([4096,4096]);;\n' + gap_group_code(G) + '''
K := PCore(G, 2);;
Print("SIZEK ", Size(K), "\\n");
Print("IDQ ", IdGroup(G/K), " ", IdGroup(SymmetricGroup(6)), "\\n");
for g in GeneratorsOfGroup(K) do Print("KGEN ", JoinStringsWithSeparator(List(ListPerm(g, %d), String), " "), "\\n"); od;
''' % G.deg
    out = run_gap(code)
    lines = out.split('\n')
    sizeK = int([l for l in lines if l.startswith('SIZEK')][0].split()[1])
    idq = [l for l in lines if l.startswith('IDQ')][0]
    kg = [np.array([int(x) - 1 for x in l.split()[1:]], dtype=np.int16) for l in lines if l.startswith('KGEN')]
    kidx = [int(x) for x in G.lookup(G.key(np.array(kg)))]
    Kmask = subgroup_mask(G, kidx)
    Kel = np.nonzero(Kmask)[0]
    assert sizeK == 128 and len(Kel) == 128
    # normality
    for g in G.gen_idx:
        cm = G.conj_map(g)
        assert np.all(Kmask[cm[Kel]])
    return Kel, Kmask, idq

def d_base(G, Kel, Kmask, Rcls):
    refl = np.nonzero(G.cls_lab == G.cls_reps[Rcls])[0]
    assert len(refl) == 60
    # fibres: r ~ r' iff r^-1 r' in K
    pr = G.mul(np.repeat(G.inv[refl], 60), np.tile(refl, 60)).reshape(60, 60)
    same = Kmask[pr]
    fib = -np.ones(60, dtype=np.int64); nf = 0
    for a in range(60):
        if fib[a] < 0:
            fib[same[a]] = nf; nf += 1
    assert nf == 15 and np.all(np.bincount(fib) == 4)
    frep = np.array([refl[np.nonzero(fib == f)[0][0]] for f in range(15)])
    rpos = -np.ones(G.order, dtype=np.int64); rpos[refl] = np.arange(60)
    # action of every element on the 15 fibres: g r_f g^-1
    allg = np.arange(G.order)
    act = np.empty((G.order, 15), dtype=np.int64)
    for f in range(15):
        c = G.mul(G.mul(allg, np.full(G.order, frep[f])), G.inv[allg])
        assert np.all(rpos[c] >= 0)
        act[:, f] = fib[rpos[c]]
    bar_perms, pibar = np.unique(act, axis=0, return_inverse=True)
    pibar = pibar.ravel()
    assert len(bar_perms) == 720
    ident_bar = int(np.nonzero(np.all(bar_perms == np.arange(15)[None, :], axis=1))[0][0])
    assert np.array_equal(np.sort(np.nonzero(pibar == ident_bar)[0]), Kel)
    # multiplication table of Gbar
    pk = np.zeros(len(bar_perms), dtype=np.int64)
    for f in range(15): pk = pk * 15 + bar_perms[:, f]
    order_ = np.argsort(pk); pks = pk[order_]
    MT = np.empty((720, 720), dtype=np.int32)
    for a in range(720):
        comp = bar_perms[a][bar_perms]          # (a o b)[f] = a[b[f]]
        kk = np.zeros(720, dtype=np.int64)
        for f in range(15): kk = kk * 15 + comp[:, f]
        MT[a] = order_[np.searchsorted(pks, kk)]
    TB = TabGroup(MT, 'Gbar')
    # homomorphism check on generators x random elements
    rng = np.random.RandomState(12345)
    xs = rng.randint(0, G.order, 2000); ys = rng.randint(0, G.order, 2000)
    assert np.all(pibar[G.mul(xs, ys)] == MT[pibar[xs], pibar[ys]])
    return TB, pibar, bar_perms

import random

# ---------------- (d): the fibre over a base normal form ----------------
def base_act(TB, gbar, marks, word):
    g = list(gbar); m = list(marks)
    for (i, s) in word:
        a, b = g[i], g[i + 1]
        if s > 0: g[i], g[i + 1] = int(TB.conj(a, b)), a
        else: g[i], g[i + 1] = b, int(TB.conj(TB.inv[b], a))
        m[i], m[i + 1] = m[i + 1], m[i]
    return g, m
def winv(w): return [(i, -s) for (i, s) in reversed(w)]

def local_stabilizers(TB, g, m, N, maxblock=5):
    """braid words s with g.s = g (base level), at a tuple g with marks m"""
    opts = []
    for i in range(N - 1):
        if g[i] == g[i + 1] and m[i] == m[i + 1]: opts.append([(i, 1)])
        q = 1; w = [(i, 1), (i, 1)]
        while base_act(TB, g, m, w * q) != (g, m):
            q += 1; assert q < 400
        opts.append(w * q)
    for ln in range(3, maxblock + 1):
        for i in range(N - ln + 1):
            ft = full_twist_word(i, i + ln - 1); q = 1
            while base_act(TB, g, m, ft * q) != (g, m):
                q += 1; assert q < 400
            opts.append(ft * q)
    return opts

class Fibre:
    def __init__(self, G, TB, pibar, gbar, marks, cls_of_mark, Kel):
        """gbar: base tuple (Gbar indices); marks: list of mark names; cls_of_mark: mark -> G'' class index"""
        self.G = G; self.TB = TB; self.N = N = len(gbar); self.gbar = list(gbar); self.marks = list(marks)
        # S = union of relevant classes and inverse classes
        cl = sorted(set(cls_of_mark[mk] for mk in marks))
        Sel = np.unique(np.concatenate([np.nonzero(G.cls_lab == G.cls_reps[c])[0] for c in cl]))
        Sel = np.unique(np.concatenate([Sel, G.inv[Sel]]))
        self.S = Sel; nS = len(Sel)
        sidx = -np.ones(G.order, dtype=np.int64); sidx[Sel] = np.arange(nS); self.sidx = sidx
        # conjugation table on S: CT[a, b] = a b a^-1
        CT = np.empty((nS, nS), dtype=np.int32)
        PS = G.P[Sel]
        for a in range(nS):
            g = Sel[a]
            v = G.Pinv[g][G.base]                 # a^-1 (base)
            w = PS[:, v]                          # b a^-1 (base)
            img = G.P[g][w].astype(np.int64)      # a b a^-1 (base)
            kk = np.zeros(nS, dtype=np.int64)
            for j in reversed(range(len(G.base))): kk = kk * G.deg + img[:, j]
            ix = sidx[G.lookup(kk)]; assert np.all(ix >= 0)
            CT[a] = ix
        self.CT = CT; self.invS = sidx[G.inv[Sel]]
        # lifts
        self.Lam = []
        for p in range(N):
            c = cls_of_mark[marks[p]]
            el = np.nonzero((G.cls_lab == G.cls_reps[c]) & (pibar == gbar[p]))[0]
            self.Lam.append(el)
        self.lsz = [len(l) for l in self.Lam]
        self.posS = []
        for p in range(N):
            ps = -np.ones(nS, dtype=np.int64); ps[sidx[self.Lam[p]]] = np.arange(self.lsz[p]); self.posS.append(ps)
        self.LamS = [sidx[l] for l in self.Lam]
        # K-conjugation actions on each Lambda_p (distinct actions)
        acts = []
        for k in Kel:
            row = []
            for p in range(N):
                c = G.mul(G.mul(np.full(self.lsz[p], k), self.Lam[p]), np.full(self.lsz[p], G.inv[k]))
                row.append(self.posS[p][sidx[c]])
            acts.append(np.concatenate(row))
        acts = np.unique(np.array(acts), axis=0)
        self.Kacts = []
        off = np.cumsum([0] + self.lsz)
        for a in acts: self.Kacts.append([a[off[p]:off[p + 1]] for p in range(N)])
        self.radix = np.array(self.lsz, dtype=np.int64)
    def encode(self, L):
        code = np.zeros(L.shape[0], dtype=np.int64)
        for p in range(self.N): code = code * self.radix[p] + L[:, p]
        return code
    def decode(self, codes):
        L = np.empty((len(codes), self.N), dtype=np.int64); c = codes.copy()
        for p in reversed(range(self.N)): L[:, p] = c % self.radix[p]; c //= self.radix[p]
        return L
    def canon(self, L):
        best = None
        for act in self.Kacts:
            c = np.zeros(L.shape[0], dtype=np.int64)
            for p in range(self.N): c = c * self.radix[p] + act[p][L[:, p]]
            best = c if best is None else np.minimum(best, c)
        return best
    def halves(self, h, choices):
        G = self.G; N = self.N; b = np.array(G.base)
        # left: H1 = t_0 ... t_{h-1}; base images by left multiplication from position h-1 down
        ch = choices[h - 1]
        idxL = ch[:, None].astype(np.int8); wL = G.P[self.Lam[h - 1][ch]][:, b].astype(np.int64)
        for p in range(h - 2, -1, -1):
            n0 = idxL.shape[0]; ch = choices[p]
            lift = np.repeat(ch, n0)
            idxL = np.concatenate([lift[:, None].astype(np.int8), np.tile(idxL, (len(ch), 1))], axis=1)
            wL = G.P[self.Lam[p]][lift[:, None], np.tile(wL, (len(ch), 1))].astype(np.int64)
        # right: H2^-1 = t_{N-1}^-1 ... t_h^-1
        ch = choices[h]
        idxR = ch[:, None].astype(np.int8); wR = G.Pinv[self.Lam[h][ch]][:, b].astype(np.int64)
        for p in range(h + 1, N):
            n0 = idxR.shape[0]; ch = choices[p]
            lift = np.repeat(ch, n0)
            idxR = np.concatenate([np.tile(idxR, (len(ch), 1)), lift[:, None].astype(np.int8)], axis=1)
            wR = G.Pinv[self.Lam[p]][lift[:, None], np.tile(wR, (len(ch), 1))].astype(np.int64)
        def keyof(w):
            k = np.zeros(w.shape[0], dtype=np.int64)
            for j in reversed(range(w.shape[1])): k = k * G.deg + w[:, j]
            return k
        return idxL, keyof(wL), idxR, keyof(wR)
    def enumerate(self):
        G = self.G; N = self.N
        # K-orbit representatives on Lambda_0 (every K-orbit of tuples meets them)
        r0 = np.min(np.stack([a[0] for a in self.Kacts]), axis=0)
        reps0 = np.unique(r0)
        choices = [reps0] + [np.arange(self.lsz[p]) for p in range(1, N)]
        sizes = [len(c) for c in choices]
        hs = sorted((max(int(np.prod(sizes[:h])), int(np.prod(sizes[h:]))), h) for h in range(1, N))
        h = hs[0][1]; h2 = hs[1][1]
        idxL, kL, idxR, kR = self.halves(h, choices)
        oL = np.argsort(kL, kind='stable'); kLs = kL[oL]
        lo = np.searchsorted(kLs, kR, side='left'); hi = np.searchsorted(kLs, kR, side='right')
        cnt = hi - lo; tot = int(cnt.sum())
        ridx = np.repeat(np.arange(len(kR)), cnt)
        start = np.repeat(lo, cnt); offs = np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        lidx = oL[start + offs]
        L = np.concatenate([idxL[lidx], idxR[ridx]], axis=1)
        del lidx, ridx, start, offs
        # independent recount with a different split point
        _, kL2, _, kR2 = self.halves(h2, choices)
        kL2s = np.sort(kL2)
        tot2 = int((np.searchsorted(kL2s, kR2, side='right') - np.searchsorted(kL2s, kR2, side='left')).sum())
        assert tot2 == tot
        self.n_product_one = tot; self.n_reps0 = len(reps0)
        # verify product one on a sample (exact, via full multiplication)
        rs = np.random.RandomState(7)
        smp = rs.randint(0, tot, min(tot, 2000))
        prod = np.full(len(smp), G.ident)
        for p in range(N): prod = G.mul(prod, self.Lam[p][L[smp, p].astype(np.int64)])
        assert np.all(prod == G.ident)
        self.codes = np.unique(self.canon(L.astype(np.int64) if L.shape[0] < 2000000 else L))
        return tot, len(self.codes)
    def to_S(self, L):
        return np.stack([self.LamS[p][L[:, p]] for p in range(self.N)], axis=1)
    def from_S(self, A):
        L = np.stack([self.posS[p][A[:, p]] for p in range(self.N)], axis=1)
        assert np.all(L >= 0)
        return L
    def act_S(self, A, word):
        CT = self.CT; invS = self.invS; A = A.copy()
        for (i, s) in word:
            a = A[:, i].copy(); b = A[:, i + 1].copy()
            if s > 0: A[:, i] = CT[a, b]; A[:, i + 1] = a
            else: A[:, i] = b; A[:, i + 1] = CT[invS[b], a]
        return A
    def braid_map(self, word):
        A = self.to_S(self.decode(self.codes))
        B = self.act_S(A, word)
        img = self.canon(self.from_S(B))
        idx = np.searchsorted(self.codes, img)
        assert np.all(self.codes[np.minimum(idx, len(self.codes) - 1)] == img)
        return idx
    def tuple_G(self, code):
        L = self.decode(np.array([code]))[0]
        return [int(self.Lam[p][L[p]]) for p in range(self.N)]

class UnionFind:
    def __init__(self, n): self.par = list(range(n)); self.n = n; self.ncomp = n
    def find(self, x):
        par = self.par
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    def union(self, a, b):
        a = self.find(a); b = self.find(b)
        if a == b: return False
        if a < b: self.par[b] = a
        else: self.par[a] = b
        self.ncomp -= 1; return True

# =====================================================================================
# ---------------- driver ----------------
# =====================================================================================
import hashlib, multiprocessing

def fstr(a):
    names = ['', 'z', 'z^2', 'z^3']; out = ''
    for k, c in enumerate(a):
        c = Fr(c)
        if c == 0: continue
        mag = abs(c); sgn = '-' if c < 0 else '+'
        body = (str(mag) if (mag != 1 or k == 0) else '') + (('*' if mag != 1 else '') + names[k] if k else '')
        out += sgn + body
    if not out: return '0'
    return out[1:] if out[0] == '+' else out
def pstr(p): return '[' + ', '.join(fstr(c) for c in p) + ']'
def qsqrt2_str(a, b):
    a = Fr(a); b = Fr(b)
    if b == 0: return str(a)
    return '%s%s%s*sqrt2' % (str(a) if a != 0 else '', '-' if b < 0 else ('+' if a != 0 else ''), str(abs(b)))

def b1_status(P0):
    """B1 (corrected scope): P0 = x^2 - tau x + 1, tau real in Q(sqrt2); exactly one of |tau|, |sigma tau| > 2"""
    if len(P0) != 3 or fnorm(P0[0]) != fnorm(F1) or fnorm(fconj(P0[1])) != fnorm(P0[1]): return 'n/a(form)', None
    tau = fneg(P0[1]); a, b = realquad_ab(tau)
    s1 = sign_ab(a * a + 2 * b * b - 4, 2 * a * b)        # tau^2 - 4
    s2 = sign_ab(a * a + 2 * b * b - 4, -2 * a * b)       # sigma(tau)^2 - 4
    big = (s1 > 0) + (s2 > 0)
    return ('holds' if big == 1 else 'n/a(both>2)' if big == 2 else 'n/a(none>2)'), (a, b)

def certify_tuple(T, matf, maxtries=4000):
    E = CertEngine([matf(x) for x in T]); N = len(T)
    assert E.C.dimZ == 10 and E.C.dimZ - 4 == 6
    pairs = sorted((j2 - i1, i1, j1, i2, j2) for i1 in range(N) for j1 in range(i1 + 1, N)
                   for i2 in range(i1 + 1, j1 + 1) for j2 in range(j1 + 1, N))
    bcache = {}
    def bd(i, j):
        if (i, j) not in bcache: bcache[(i, j)] = E.block(i, j)
        return bcache[(i, j)]
    tries = 0
    for (_, i1, j1, i2, j2) in pairs:
        tries += 1
        if tries > maxtries: break
        MQ = E.monodromy_Q([bd(i1, j1), bd(i2, j2)])
        cp = MQ.charpoly()
        if not has_noncyclotomic_factor(cp): continue
        M = E.F_matrix(MQ); chi = charpoly_F(M)
        assert pnorm_Q(chi) == cp
        q4 = pmul(pmul([fneg(F1), F1], [fneg(F1), F1]), pmul([fneg(F1), F1], [fneg(F1), F1]))
        _, r = pdivmod(chi, q4); assert not r          # trivial action on B^1 (dim 4)
        P0 = P0_of(chi)
        assert len(P0) > 1                              # (H-a)
        h, dN, fd, R = b2_test(P0)
        if not h: continue
        b1, tau = b1_status(P0)
        A = bd(i1, j1); B = bd(i2, j2)
        word = full_twist_word(i1, j1) * A[2] + full_twist_word(i2, j2) * B[2]
        return dict(tries=tries, blocks=((i1, j1, A[2], fstr(A[3])), (i2, j2, B[2], fstr(B[3]))), P0=P0, sP0=pgal(P0, 3),
                    Ndeg=dN, Nfac=fd, b1=b1, tau=tau, word=word)
    return None

def certify_with_retries(T, matf, conjf, invf, seed):
    """certificate on T or, failing that, on T.beta for seeded random 40-letter braids beta (same B_N-orbit)"""
    N = len(T); Tc = list(T); retries = 0; cert = certify_tuple(Tc, matf)
    brng = random.Random(seed)
    while cert is None:
        retries += 1; assert retries <= 8
        bw = [(brng.randrange(N - 1), brng.choice((1, -1))) for _ in range(40)]
        Tc = tuple_act_G(Tc, bw, conjf, invf); cert = certify_tuple(Tc, matf)
    assert tuple_act_G(Tc, cert['word'], conjf, invf) == list(Tc)     # gamma in Stab(T)
    return Tc, retries, cert

def tuple_act_G(T, word, conjf, invf):
    T = list(T)
    for (i, s) in word:
        a, b = T[i], T[i + 1]
        if s > 0: T[i], T[i + 1] = conjf(a, b), a
        else: T[i], T[i + 1] = b, conjf(invf(b), a)
    return T

def cert_line(tag, c):
    s = '%s tries=%d gamma=T[%d..%d]^%d(z=%s)*T[%d..%d]^%d(z=%s) P0=%s sigmaP0=%s B2:deg(N)=%d factors(deg,mult)=%s B1=%s' % (
        tag, c['tries'], c['blocks'][0][0] + 1, c['blocks'][0][1] + 1, c['blocks'][0][2], c['blocks'][0][3],
        c['blocks'][1][0] + 1, c['blocks'][1][1] + 1, c['blocks'][1][2], c['blocks'][1][3], pstr(c['P0']), pstr(c['sP0']),
        c['Ndeg'], c['Nfac'], c['b1'])
    if c['tau'] is not None: s += ' tau=%s sigma(tau)=%s' % (qsqrt2_str(*c['tau']), qsqrt2_str(c['tau'][0], -c['tau'][1]))
    return s

def check_L3(T, conjf, invf):
    """product-one T: full twist on strands 2..N acts as conjugation by t_1^-1; rho = s_1...s_{N-1} gives t_1 (t_2..t_N,t_1) t_1^-1"""
    N = len(T)
    T2 = tuple_act_G(T, full_twist_word(1, N - 1), conjf, invf)
    assert T2 == [conjf(invf(T[0]), x) for x in T]
    T3 = tuple_act_G(T, [(i, 1) for i in range(N - 1)], conjf, invf)
    assert T3 == [conjf(T[0], x) for x in list(T[1:]) + [T[0]]]
    return True

def fox_blocks(E):
    """two overlapping short blocks, the first with a non-trivial scalar z (if any), keeping the braid word short"""
    cand = []
    for ln in (2, 3):
        for i in range(E.N - ln + 1):
            bd = E.block(i, i + ln - 1)
            cand.append((bd[3] == F1 or fnorm(bd[3]) == fnorm(F1), bd[2] * ln * (ln - 1), i, i + ln - 1))
    cand.sort()
    b1 = cand[0]
    nxt = [c for c in cand if c[2] < b1[2] <= c[3] or b1[2] < c[2] <= b1[3]]
    nxt.sort(key=lambda c: c[1])
    return [(b1[2], b1[3]), (nxt[0][2], nxt[0][3])]

def fox_check(E, blocks_ij):
    """compare the closed twist formula with Fox calculus on the explicit braid word; also Stab check"""
    bds = [E.block(i, j) for (i, j) in blocks_ij]
    MQ = E.monodromy_Q(bds); M = E.F_matrix(MQ)
    zs = [fstr(bd[3]) for bd in bds]
    word = []
    for bd in bds: word += full_twist_word(bd[0], bd[1]) * bd[2]
    imgs = [braid_image(word, m) for m in range(1, E.N + 1)]
    inv = [minv(m) for m in E.mats]
    C = E.C
    for col in range(C.dimZ):
        v = [fox_cocycle_value(w, E.mats, C.basis[col], inv) for w in imgs]
        exp = []
        for m in range(E.N):
            acc = (F0, F0, F0, F0)
            for r in range(C.dimZ):
                acc = tuple(fadd(x, fmul(M[r][col], y)) for x, y in zip(acc, C.basis[r][m]))
            exp.append(vnorm(acc))
        assert [vnorm(x) for x in v] == exp
    return len(word), zs

# ---------------- (d) per-configuration pipeline (runs in worker processes) ----------------
D = {}   # globals shared with forked workers

D_CONFIGS = [
    ('(d)(I)', [('L', (240, '(0_2,1/2_2)', False))] * 2, 10, [6], 12),
    ('(d)(II) c=(30;0_2,1/2_2)', [('L', (240, '(0_2,1/2_2)', False))] * 2 + [('c', (30, '(0_2,1/2_2)', True))], 8, [4, 6], 11),
    ('(d)(II) c=(360;0_2,1/2_2)', [('L', (240, '(0_2,1/2_2)', False))] * 2 + [('c', (360, '(0_2,1/2_2)', True))], 8, [4], 11),
    ('(d)(II) c=(640;0_2,1/3,2/3)', [('L', (240, '(0_2,1/2_2)', False))] * 2 + [('c', (640, '(0_2,1/3,2/3)', True))], 8, [4], 11),
    ('(d)(II) c=(180;0_2,1/4,3/4)', [('L', (240, '(0_2,1/2_2)', False))] * 2 + [('c', (180, '(0_2,1/4,3/4)', True))], 8, [4], 11),
    ("(d)(III) L'=(1440;0,1/4,1/2,3/4)", [('L', (240, '(0_2,1/2_2)', False)), ('P', (1440, '(0,1/4,1/2,3/4)', False))], 9, [5], 11),
    ("(d)(III) L'=(2880;0,1/4,1/2,3/4)", [('L', (240, '(0_2,1/2_2)', False)), ('P', (2880, '(0,1/4,1/2,3/4)', False))], 9, [5], 11),
    ("(d)(III) L'=(720;0,1/8,1/2,7/8)", [('L', (240, '(0_2,1/2_2)', False)), ('P', (720, '(0,1/8,1/2,7/8)', False))], 9, [5], 11),
    ("(d)(III) L'=(720;0,3/8,1/2,5/8)", [('L', (240, '(0_2,1/2_2)', False)), ('P', (720, '(0,3/8,1/2,5/8)', False))], 9, [5], 11),
]

def merge_labels(lab, m):
    a = lab; b = lab[m]; d = a != b
    if not d.any(): return lab, 0
    pairs = np.unique(np.stack([a[d], b[d]], axis=1), axis=0)
    inv_ = np.unique(pairs); par = {int(x): int(x) for x in inv_}
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    for x, y in pairs.tolist():
        rx, ry = find(x), find(y)
        if rx != ry:
            if rx < ry: par[ry] = rx
            else: par[rx] = ry
    newl = np.array([find(int(x)) for x in inv_])
    si = np.searchsorted(inv_, lab)
    hit = (si < len(inv_)) & (inv_[np.minimum(si, len(inv_) - 1)] == lab)
    lab2 = lab.copy(); lab2[hit] = newl[si[hit]]
    return lab2, len(inv_) - len(np.unique(newl))

def run_d_config(ci):
    t_start = time.time()
    name, specs, nR, cs, Nn = D_CONFIGS[ci]
    G = D['G']; TB = D['TB']; pibar = D['pibar']; reflbar = D['reflbar']; cls_by = D['cls_by']; Rc = D['Rc']; cgb = D['cgb']
    lines = []
    def members(c): return np.nonzero(G.cls_lab == G.cls_reps[c])[0]
    def bar(key): return np.unique(pibar[members(cls_by[key])])
    cls = {mk: bar(key) for mk, key in specs}; cls['R'] = reflbar
    cls_of_mark = {mk: cls_by[key] for mk, key in specs}; cls_of_mark['R'] = Rc
    lines.append('CONFIG %s N=%d specials=%s reflections=%d' % (name, Nn, [k for _, k in specs], nR))
    gen = None
    for c in cs:
        CS = CoreSpace(TB, cls, [mk for mk, _ in specs], 'R', c, cgb)
        ncan = CS.enumerate(); cl = CS.classes()
        gcl = [x for x in cl if x['order'] == TB.n]
        lines.append('  BASECORE c=%d canonical_forms_mod_Inn=%d restricted_classes=%d generating=%d (size,order)=%s' % (
            c, ncan, len(cl), len(gcl), sorted((x['size'], x['order']) for x in cl)))
        if not gcl: continue
        assert len(gcl) == 1
        ncase = 0; found = []
        for x in cl:
            if x['order'] == TB.n: continue
            core = x['rep']; marks = CS.shapes[x['sid']]
            for s in reflbar:
                if TB.order_of_subgroup(list(core) + [int(s)]) > x['order']:
                    ncase += 1
                    r = exchange_search(TB, core, marks, s, 'R', x['order'])
                    assert r is not None
                    word, comp, cm, o2, p = r
                    # replay the braid word and check
                    arr = np.array([list(core) + [int(s), int(s)]], dtype=np.int64)
                    arr = apply_word(TB, arr, word)[0].tolist()
                    assert arr[p] == arr[p + 1] and tuple(arr[:p] + arr[p + 2:]) == tuple(comp)
                    assert TB.order_of_subgroup(list(comp)) == o2 > x['order']
                    found.append(o2)
        lines.append('  BASEEXCHANGE c=%d cases=%d all_succeeded=True new_core_orders=%s' % (c, ncase, sorted(set(found))))
        gen = (CS, gcl[0], c); break
    assert gen is not None
    CS, g0, c = gen
    core = [int(v) for v in g0['rep']]; shape = CS.shapes[g0['sid']]
    npairs = (nR - c) // 2
    tau0 = int(reflbar[0])
    gbar = core + [tau0] * (2 * npairs); marks = list(shape) + ['R'] * (2 * npairs)
    assert len(gbar) == Nn
    p = TB.ident
    for x in gbar: p = int(TB.MT[p, x])
    assert p == TB.ident and TB.order_of_subgroup(gbar) == TB.n
    lines.append('  BASEFORM gbar_marks=%s' % (''.join(marks)))
    FB = Fibre(G, TB, pibar, gbar, marks, cls_of_mark, D['Kel'])
    tot, nfib = FB.enumerate()
    lines.append('  FIBRE lifts_per_position=%s distinct_K_actions=%d K-orbit_reps_at_position_1=%d product_one_tuples_with_that_first_entry=%d fibre_mod_K=%d' % (
        FB.lsz, len(FB.Kacts), FB.n_reps0, tot, nfib))
    # Gamma': braids fixing gbar (conjugated local stabilizers)
    rng = random.Random(7919 + 31 * ci)
    N = Nn; lab = np.arange(nfib, dtype=np.int64); since = 0; nb = 0; used = 0
    while since < 30 and nb < 300:
        nb += 1
        L = rng.randint(0, 14)
        w = [(rng.randrange(N - 1), rng.choice((1, -1))) for _ in range(L)]
        g2, m2 = base_act(TB, gbar, marks, w)
        opts = [o for o in local_stabilizers(TB, g2, m2, N) if len(o) <= 150]
        s = opts[rng.randrange(len(opts))]
        word = w + s + winv(w)
        assert base_act(TB, gbar, marks, word) == (gbar, marks)
        mp = FB.braid_map(word)
        lab, merged = merge_labels(lab, mp)
        since = 0 if merged else since + 1
    reps = np.unique(lab)
    lines.append('  GAMMA braids_used=%d orbits=%d' % (nb, len(reps)))
    # generation and certificates
    conjf = lambda a, b: int(G.mul(G.mul(np.array([a]), np.array([b])), np.array([G.inv[a]]))[0])
    invf = lambda a: int(G.inv[a])
    ngen = 0; ncert = 0; nb1 = 0; taus = {}
    for j, r in enumerate(reps):
        T = FB.tuple_G(int(FB.codes[r]))
        gsz = int(subgroup_mask(G, T).sum())
        if gsz != G.order:
            lines.append('  REP %d non-generating (order %d)' % (j + 1, gsz)); continue
        ngen += 1
        Tc, retries, cert = certify_with_retries(T, G.mat, conjf, invf, 104729 + 1000 * ci + j)
        ncert += 1
        if cert['b1'] == 'holds': nb1 += 1
        lines.append('  REP %d generates=True braid_retries=%d %s' % (j + 1, retries, cert_line('CERT', cert)))
        lines.append('    TUPLE %s' % (','.join(str(x) for x in Tc)))
        lines.append('    MATRICES ' + ' | '.join(gap_mat(G.mat(x)) for x in Tc))
    lines.append('  SUMMARY %s fibre_mod_K=%d orbits=%d generating=%d certified=%d B1_holds=%d' % (name, nfib, len(reps), ngen, ncert, nb1))
    assert ngen == ncert
    return name, lines, dict(nfib=nfib, U=len(reps), ngen=ngen, ncert=ncert, nb1=nb1), time.time() - t_start

def main():
    out = []
    def P(*a):
        s = ' '.join(str(x) for x in a); out.append(s); print(s, flush=True)
    P('AY-1 blind reimplementation: Hurwitz components and Theorem A certificates for Q(sqrt-2) classes (d), (f)')
    P('Conventions: z = zeta8, F = Q(z), K = Q(sqrt-2), sigma = kappa_3 (z -> z^3); matrices act on COLUMN vectors (A = U);')
    P('  braid sigma_i: (..,a,b,..) -> (..,a b a^-1, a,..); cocycles c(xy)=c(x)+x.c(y); monodromy = pull-back c -> c o gamma.')
    # ---------- field facts ----------
    assert fsig(SQM2) == SQM2 and fsig(SQ2) == fneg(SQ2) and fmul(SQ2, SQ2) == (2, 0, 0, 0) and fmul(SQM2, SQM2) == (-2, 0, 0, 0)
    assert fgal(SQM2, 5) == fneg(SQM2) and fgal(SQM2, 7) == fneg(SQM2) and fsig(IU) == fneg(IU)
    P('FIELD sigma(sqrt-2)=sqrt-2, sigma(sqrt2)=-sqrt2, sigma(i)=-i; Gal(F/K)={1,kappa_3}: True')
    # ---------- groups ----------
    Gd = setup_d(); class_data(Gd); Gf = setup_f(); class_data(Gf)
    elog('groups and classes ready')
    for G, nm, Wn in ((Gd, 'd', 'G31'), (Gf, 'f', 'W(F4)')):
        # irreducibility and character field
        s = F0
        for i, t in enumerate(G.cls_trace): s = fadd(s, fscal(G.cls_size[i], fmul(t, fconj(t))))
        assert fnorm(s) == fnorm((G.order, 0, 0, 0))
        for tt in (3, 5, 7): assert any(fnorm(fgal(t, tt)) != fnorm(t) for t in G.cls_trace)
        P('GROUP (%s) |G\'\'|=%d |%s|=%d index=%d perm-degree=%d classes=%d <chi_U,chi_U>=1 Q(chi_U)=Q(zeta8) (no kappa_3,5,7 fixes all traces)' % (
            nm, G.order, Wn, int(G.W.sum()), G.order // int(G.W.sum()), G.deg, len(G.cls_reps)))
    Rd = [i for i in range(len(Gd.cls_reps)) if Gd.cls_rank[i] == 1]; Rf = [i for i in range(len(Gf.cls_reps)) if Gf.cls_rank[i] == 1]
    assert len(Rd) == 1 and Gd.cls_size[Rd[0]] == 60 and len(Rf) == 1 and Gf.cls_size[Rf[0]] == 24
    assert all(Gd.W[x] for x in np.nonzero(Gd.cls_lab == Gd.cls_reps[Rd[0]])[0])
    assert Gd.order == 92160 and int(Gd.W.sum()) == 46080 and Gf.order == 4608 and int(Gf.W.sum()) == 1152
    Mmask = subgroup_mask(Gf, Gf.gen_idx[:5]); assert int(Mmask.sum()) == 2304
    P('GROUP (d) rank-1 elements: one class of 60 order-2 reflections, contained in G31; (f) |M|=|<W(F4),tau>|=%d, rank-1: one class of 24 reflections' % int(Mmask.sum()))
    gap_out = run_gap('SizeScreen([4096,4096]);;\n' + gap_group_code(Gd) + 'Print("ABd ", AbelianInvariants(G), "\\n");\n' + gap_group_code(Gf) + 'Print("ABf ", AbelianInvariants(G), "\\n");')
    abd = [l for l in gap_out.split('\n') if l.startswith('ABd')][0]; abf = [l for l in gap_out.split('\n') if l.startswith('ABf')][0]
    assert abd.replace(' ', '') == 'ABd[2,2]' and abf.replace(' ', '') == 'ABf[2,2,2]'
    P('GROUP abelianizations (GAP): (d) %s, (f) %s' % (abd[4:], abf[4:]))
    # (f): long/short reflections, cosets
    TGf = tabgroup_from_perm(Gf)
    i_idx = Gf.gen_idx[5]; tau_idx = Gf.gen_idx[4]; Wel = np.nonzero(Gf.W)[0]
    cos = -np.ones(Gf.order, dtype=np.int64)
    for ci_, q in enumerate((TGf.ident, i_idx, tau_idx, int(TGf.MT[i_idx, tau_idx]))): cos[TGf.MT[q, Wel]] = ci_
    assert np.all(cos >= 0)
    COS = ['W', 'iW', 'tauW', 'i*tauW']
    reflf = np.nonzero(Gf.cls_lab == Gf.cls_reps[Rf[0]])[0]
    Wg = np.array(Gf.gen_idx[:4])
    wl = components_perm(len(reflf), [np.searchsorted(reflf, TGf.conj(g, reflf)) for g in Wg])
    wcl = np.unique(wl); assert len(wcl) == 2 and sorted(np.bincount(np.searchsorted(wcl, wl)).tolist()) == [12, 12]
    tl = wl[np.searchsorted(reflf, TGf.conj(tau_idx, reflf))]
    assert np.all(tl != wl)
    P('F4 reflections: two W(F4)-classes of 12 (long/short); conjugation by tau swaps them: True')
    # ---------- class multisets ----------
    tables = {}
    for G, nm in ((Gd, 'd'), (Gf, 'f')):
        R, cands, e = enumerate_multisets(G)
        sc = struct_consts(G, [list(ms) + [R] * nR for ms, nR in cands])
        good = [(c, s) for c, s in zip(cands, sc) if s != 0]
        for c, s in good: assert s > 0
        tw = [(c, s) for c, s in good if any(not G.W[G.cls_reps[i]] for i in c[0])]
        P('MULTISETS (%s) exponent=%d rank-sum=14, N>=11, CW balanced for all t prime to exponent: %d; nonzero structure constant: %d; twisted: %d; untwisted: %d' % (
            nm, e, len(cands), len(good), len(tw), len(good) - len(tw)))
        tables[nm] = (R, tw, G)
        for (ms, nR), s in sorted(tw, key=lambda x: (len(x[0][0]) + x[0][1], [Gd.cls_spec[i] if nm == 'd' else Gf.cls_spec[i] for i in x[0][0]])):
            desc = []
            for i in ms:
                cs_ = 'zeta8*G31' if (nm == 'd' and not G.W[G.cls_reps[i]]) else ('G31' if nm == 'd' else COS[cos[G.cls_reps[i]]])
                desc.append('(%d;%s;%s)' % (G.cls_size[i], spec_str(G.cls_spec[i]), cs_))
            P('  ROW (%s) N=%d specials=%s reflections=%d structure_constant=%d' % (nm, len(ms) + nR, ' '.join(desc), nR, s))
    # comparison with rStation 115 Table 1, (d)
    R_, twd, _ = tables['d']
    L = (0, 0, Fr(1, 2), Fr(1, 2))
    exp_rows = sorted([(12, sorted([L, L]))] + [(11, sorted([L, L, x])) for x in [L, L, (0, 0, Fr(1, 3), Fr(2, 3)), (0, 0, Fr(1, 4), Fr(3, 4))]] +
                      [(11, sorted([L, x])) for x in [(0, Fr(1, 4), Fr(1, 2), Fr(3, 4))] * 2 + [(0, Fr(1, 8), Fr(1, 2), Fr(7, 8)), (0, Fr(3, 8), Fr(1, 2), Fr(5, 8))]])
    got_rows = sorted((len(ms) + nR, sorted(Gd.cls_spec[i] for i in ms)) for (ms, nR), s in twd)
    assert got_rows == exp_rows
    got_sizes = sorted(tuple(sorted(Gd.cls_size[i] for i in ms)) for (ms, nR), s in twd)
    assert got_sizes == sorted([(240, 240), (30, 240, 240), (240, 240, 360), (240, 240, 640), (180, 240, 240), (240, 1440), (240, 2880), (240, 720), (240, 720)])
    P('TABLE1 (d): the 9 twisted rows agree with rStation 115 Table 1 (N, spectra) and with the note\'s class sizes: True')
    R_, twf, _ = tables['f']
    genrows = [(ms, nR) for (ms, nR), s in twf if len(set(cos[Gf.cls_reps[i]] for i in ms)) == 3]
    other = [(ms, nR) for (ms, nR), s in twf if len(set(cos[Gf.cls_reps[i]] for i in ms)) < 3]
    for ms, nR in other:
        cs_ = set(cos[Gf.cls_reps[i]] for i in ms) - {0}; assert len(cs_) == 1   # all specials in W u qW
    assert len(genrows) == 1 and len(other) == 20
    (msf, nRf), = genrows
    assert sorted((Gf.cls_size[i], COS[cos[Gf.cls_reps[i]]]) for i in msf) == [(12, 'iW'), (24, 'i*tauW'), (72, 'tauW')] and nRf == 8
    assert all(Gf.cls_spec[i] == L for i in msf)
    P('TABLE1 (f): exactly 1 of the 21 twisted multisets has special cosets generating G\'\'/W(F4)=C2xC2: A=(12;iW) B=(72;tauW) C=(24;i*tauW), 8 reflections; the other 20 lie in W u qW for one q: True')
    # ---------- conventions ----------
    assert check_twist_convention(7)
    P('CHECK free group: full twist of block i..j maps x_m -> X x_m X^-1 (X=x_i...x_j); generators fix x_1...x_N: True')
    # ---------- (f): Theorem F ----------
    cg = np.array(Gf.gen_idx)
    for k in range(2, 6):
        a, b_, c_ = pair_free(TGf, reflf, k, cg)
        P('(f) PF_%d: pair-free B_%dxInn-orbits=%d, Inn-orbits=%d, tuples=%d' % (k, k, a, b_, c_))
        assert (a, b_, c_) == {2: (4, 4, 552), 3: (6, 26, 11520), 4: (12, 199, 181440), 5: (0, 0, 0)}[k]
    A_, B_, C_ = [i for i in msf if cos[Gf.cls_reps[i]] == 1][0], [i for i in msf if cos[Gf.cls_reps[i]] == 2][0], [i for i in msf if cos[Gf.cls_reps[i]] == 3][0]
    mem = lambda c: np.nonzero(Gf.cls_lab == Gf.cls_reps[c])[0]
    clsf = {'A': mem(A_), 'B': mem(B_), 'C': mem(C_), 'R': reflf}
    CS = CoreSpace(TGf, clsf, ['A', 'B', 'C'], 'R', 4, cg)
    ncan = CS.enumerate(); cl = CS.classes()
    P('(f) cores (A,B,C in any order, then 4 reflections; product 1) modulo Inn: %d canonical forms' % ncan)
    P('(f) restricted-move classes: %d, (size, |<core>|) = %s' % (len(cl), sorted((x['size'], x['order']) for x in cl)))
    gcl = [x for x in cl if x['order'] == Gf.order]; assert len(gcl) == 1
    assert ncan == 62976 and sorted((x['size'], x['order']) for x in cl) == [(384, 64), (1152, 256), (6144, 256), (55296, 4608)]
    for x in sorted(cl, key=lambda y: (y['order'], y['size'])):
        if x['order'] == Gf.order: continue
        core = x['rep']; marks = CS.shapes[x['sid']]; nc = 0; found = []
        for s in reflf:
            if TGf.order_of_subgroup(list(core) + [int(s)]) > x['order']:
                nc += 1
                r = exchange_search(TGf, core, marks, s, 'R', x['order']); assert r is not None
                word, comp, cm, o2, p = r
                arr = apply_word(TGf, np.array([list(core) + [int(s), int(s)]], dtype=np.int64), word)[0].tolist()
                assert arr[p] == arr[p + 1] and tuple(arr[:p] + arr[p + 2:]) == tuple(comp) and TGf.order_of_subgroup(list(comp)) == o2
                found.append(o2)
        P('(f) exchange: class of size %d, |<K0>|=%d: %d reflections outside <K0>, all exchanges succeed, new orders %s' % (x['size'], x['order'], nc, sorted(set(found))))
    P('(f) THEOREM F inputs verified: PF_5 empty; unique generating core class; exchange lemma for all non-generating classes')
    K1 = [int(v) for v in gcl[0]['rep']]; s0 = int(reflf[0])
    T1 = K1 + [s0] * 4
    p = TGf.ident
    for x in T1: p = int(TGf.MT[p, x])
    assert p == TGf.ident and TGf.order_of_subgroup(T1) == Gf.order
    conjf = lambda a, b: int(TGf.conj(a, b)); invf = lambda a: int(TGf.inv[a])
    rng = random.Random(4608)
    T2 = tuple_act_G(T1, [(rng.randrange(10), rng.choice((1, -1))) for _ in range(40)], conjf, invf)
    for nmT, T in (('T1=(K1,s0,s0,s0,s0)', T1), ('T2=T1.(seeded 40-letter braid)', T2)):
        T, retries, c = certify_with_retries(T, Gf.mat, conjf, invf, 4609)
        P('(f) WITNESS %s in Ni(f): product 1, generates G\'\' (order 4608): True; certified after %d seeded 40-letter braid(s)' % (nmT, retries))
        P('  ' + cert_line('CERT', c))
        P('    TUPLE ' + ' | '.join(gap_mat(Gf.mat(x)) for x in T))
    # Fox check on a (f) tuple
    E = CertEngine([Gf.mat(x) for x in T1])
    fb = fox_blocks(E); ln, zs = fox_check(E, fb)
    P('CHECK closed twist formula == Fox calculus on the explicit braid word (f tuple T1, blocks %s, scalars z=%s, word length %d): True' % (
        [(a + 1, b + 1) for a, b in fb], zs, ln))
    assert check_L3(T1, conjf, invf) and check_L3(T2, conjf, invf)
    P('CHECK L3 on T1, T2: full twist on strands 2..N = conjugation by t_1^-1; sigma_1...sigma_{N-1} = t_1 (rotated tuple) t_1^-1: True')
    # ---------- (d) structure ----------
    Kel, Kmask, idq = d_structure(Gd)
    assert idq.replace(' ', '').count('[720,763]') == 2
    TB, pibar, bp = d_base(Gd, Kel, Kmask, Rd[0])
    P('(d) K=O_2(G\'\')=PCore(G,2) order %d, normal; G\'\'/K order %d, IdGroup = IdGroup(S6) = [720,763]; kernel of the action on the 15 fibres = K' % (len(Kel), TB.n))
    cls_by = {(Gd.cls_size[i], spec_str(Gd.cls_spec[i]), bool(Gd.W[Gd.cls_reps[i]])): i for i in range(len(Gd.cls_reps))}
    memd = lambda c: np.nonzero(Gd.cls_lab == Gd.cls_reps[c])[0]
    reflbar = np.unique(pibar[memd(Rd[0])])
    for key in [(240, '(0_2,1/2_2)', False), (30, '(0_2,1/2_2)', True), (360, '(0_2,1/2_2)', True), (640, '(0_2,1/3,2/3)', True), (180, '(0_2,1/4,3/4)', True),
                (1440, '(0,1/4,1/2,3/4)', False), (2880, '(0,1/4,1/2,3/4)', False), (720, '(0,1/8,1/2,7/8)', False), (720, '(0,3/8,1/2,5/8)', False), (60, '(0_3,1/2)', True)]:
        m = memd(cls_by[key]); im = np.unique(pibar[m])
        P('(d) class %s: image in S6 has %d elements, %d lifts each' % (str(key), len(im), len(m) // len(im)))
    cgb = np.unique(pibar[np.array(Gd.gen_idx)])
    for k in range(2, 7):
        a, b_, c_ = pair_free(TB, reflbar, k, cgb)
        P('(d) base PF_%d (reflection images in S6): pair-free B_%dxInn-orbits=%d, Inn-orbits=%d, tuples=%d' % (k, k, a, b_, c_))
        assert (a, b_, c_) == {2: (2, 2, 210), 3: (3, 8, 2610), 4: (3, 44, 25920), 5: (1, 216, 155520), 6: (0, 0, 0)}[k]
    # Fox check on a (d) tuple: a generating base-normal-form lift is not needed; use a witness from the (I) data later
    D.update(G=Gd, TB=TB, pibar=pibar, reflbar=reflbar, cls_by=cls_by, Rc=Rd[0], cgb=cgb, Kel=Kel)
    elog('starting (d) pool')
    ctx = multiprocessing.get_context('fork')
    with ctx.Pool(4) as pool:
        res = pool.map(run_d_config, range(len(D_CONFIGS)), chunksize=1)
    total = 0; tot_cert = 0
    EXPECT_FIB = [262144, 491520, 131072, 262144, 65536, 131072, 131072, 32768, 32768]
    EXPECT_U = [5, 2, 3, 3, 1, 2, 1, 6, 1]
    for ci, (name, lines, summ, dt) in enumerate(res):
        assert summ['nfib'] == EXPECT_FIB[ci] and summ['U'] == EXPECT_U[ci]
        elog('config %s took %.1fs' % (name, dt))
        for l in lines: P(l)
        total += summ['U']; tot_cert += summ['ncert']
        assert summ['ngen'] == summ['U'] == summ['ncert']
    P('(d) TOTAL representatives over the 9 configurations: %d, all generating and all certified (B2): True' % total)
    P('(d) configurations with exactly one representative (hence exactly one Hurwitz component, since Ni is non-empty): %s' % (
        [D_CONFIGS[ci][0] for ci in range(len(res)) if res[ci][2]['U'] == 1]))
    # Fox check on the first certified (d) representative
    first = [l for l in res[0][1] if l.strip().startswith('TUPLE')][0]
    Td = [int(x) for x in first.split()[1].split(',')]
    E = CertEngine([Gd.mat(x) for x in Td])
    fb = fox_blocks(E); ln, zs = fox_check(E, fb)
    P('CHECK closed twist formula == Fox calculus on the explicit braid word (first (d)(I) representative, blocks %s, scalars z=%s, word length %d): True' % (
        [(a + 1, b + 1) for a, b in fb], zs, ln))
    # Fox check on the exact gamma of the first (d) certificate that uses a non-real scalar z
    import re as _re
    done = False
    for name, lines, summ, dt in res:
        for a, b in zip(lines, lines[1:]):
            mm = _re.search(r'gamma=T\[(\d+)\.\.(\d+)\]\^(\d+)\(z=([^)]*)\)\*T\[(\d+)\.\.(\d+)\]\^(\d+)\(z=([^)]*)\)', a)
            if mm and not done and any(z not in ('1', '-1') for z in (mm.group(4), mm.group(8))) and b.strip().startswith('TUPLE'):
                Tz = [int(x) for x in b.split()[1].split(',')]
                Ez = CertEngine([Gd.mat(x) for x in Tz])
                bl = [(int(mm.group(1)) - 1, int(mm.group(2)) - 1), (int(mm.group(5)) - 1, int(mm.group(6)) - 1)]
                ln, zs = fox_check(Ez, bl)
                P('CHECK closed twist formula == Fox calculus for the exact certificate braid of the first %s representative using a non-real z (blocks %s, z=%s, word length %d): True' % (
                    name, [(x + 1, y + 1) for x, y in bl], zs, ln))
                done = True
    assert done
    conjd = lambda a, b: int(Gd.mul(Gd.mul(np.array([a]), np.array([b])), np.array([Gd.inv[a]]))[0]); invd = lambda a: int(Gd.inv[a])
    assert check_L3(Td, conjd, invd)
    P('CHECK L3 on that (d) representative: True')
    P('ALL ASSERTIONS PASSED')

if __name__ == '__main__':
    main()
