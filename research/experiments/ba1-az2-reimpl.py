#!/usr/bin/env python3
"""BA-1: independent exact reimplementation for the two (e)(II) configurations of W(E8).mu8.

Configurations: [L1, L2, c, R^8], L1 in zeta8*C8, L2 in zeta8^3*C8, c in K3780 (spectrum (0_6,1/2_2))
or K2240 (spectrum (0_6,1/3,2/3)), 8 reflections.  Claim checked: Ni(C) is one B_11-orbit, and
Theorem A certificates (test B2 over Q(zeta8); test B1 where tau in Q(sqrt2)).

Own choices (independent of the note under review): doubled-coordinate E8 roots sorted
lexicographically; group elements = permutations of the 240 roots (uint8 numpy arrays, composition
(gh)[i] = g[h[i]]); canonical key = images of the 8 Bourbaki simple roots; class identification by the
invariant (traces of g^1..g^8 on V, number of fixed roots); anchor u0 = the signed permutation
e1->e2->e3->e4->-e1, e5->e6->e7->e8->-e5; pair-class representative = minimal key in the
C_W(u0)-orbit; stuck-subgroup search = top-down DFS with closure pruning (see the review).
Section P6 is run twice: with my own rule set (cmove into OKP, pair, hyp, gen, genY, gen6, rankY, D)
and with exactly the note's six rules; rule D is used only in a round that follows a round without
progress (in the recorded runs it is never triggered).  P6 uses 6 forked worker processes (deterministic, ordered results).

Exact arithmetic only (integers, Fraction, python-flint fmpz/fmpq types); numpy only on integer and
boolean arrays.  stdout is deterministic; timings go to stderr.
Run from the repository root:
    python3 research/experiments/ba1-az2-reimpl.py > research/experiments/ba1-az2-reimpl.out
Needs GAP 4.14.0 at ~/opt/gap-4.14.0/gap (class list, centralizer of u0, conjugators; all GAP output
is verified or enters only through canonical invariants) and writes GAP scratch files under /tmp/ba-BA1.
"""
import sys, os, time, math, itertools, subprocess, collections, ast, tempfile, shutil
import multiprocessing as mp
from fractions import Fraction
import numpy as np
import flint

T_START = time.time()
GAPBIN = os.path.expanduser('~/opt/gap-4.14.0/gap')
SCRATCH_ROOT = '/tmp/ba-BA1'


def tlog(msg):
    print('[%7.1fs] %s' % (time.time() - T_START, msg), file=sys.stderr, flush=True)


def out(*a):
    print(*a, flush=True)


NCHECK = [0]


def req(cond, msg):
    NCHECK[0] += 1
    if not cond:
        raise AssertionError(msg)


# =====================================================================================================
# 0. Root system E8, W(E8) as permutations of the 240 roots
# =====================================================================================================
def build_roots():
    R = []
    for i, j in itertools.combinations(range(8), 2):
        for si in (2, -2):
            for sj in (2, -2):
                v = [0] * 8; v[i] = si; v[j] = sj
                R.append(tuple(v))
    for signs in itertools.product((1, -1), repeat=8):
        if sum(1 for s in signs if s < 0) % 2 == 0:
            R.append(tuple(signs))
    R.sort()
    return R


ROOTS = build_roots()
RIDX = {r: i for i, r in enumerate(ROOTS)}
RV = np.array(ROOTS, dtype=np.int64)          # doubled coordinates, norm 8
NEG = np.array([RIDX[tuple(-x for x in r)] for r in ROOTS], dtype=np.uint8)
GRAM = RV @ RV.T
SIMPLE_V = [(1, -1, -1, -1, -1, -1, -1, 1), (2, 2, 0, 0, 0, 0, 0, 0), (-2, 2, 0, 0, 0, 0, 0, 0),
            (0, -2, 2, 0, 0, 0, 0, 0), (0, 0, -2, 2, 0, 0, 0, 0), (0, 0, 0, -2, 2, 0, 0, 0),
            (0, 0, 0, 0, -2, 2, 0, 0), (0, 0, 0, 0, 0, -2, 2, 0)]
SIMPLE = np.array([RIDX[s] for s in SIMPLE_V], dtype=np.int64)
IDP = np.arange(240, dtype=np.uint8)


def frac_solve(A, b):
    n = len(A)
    M = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(b[i])] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]; M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]


_SM = [[SIMPLE_V[j][i] for j in range(8)] for i in range(8)]
COORD = np.zeros((240, 8), dtype=np.int64)       # coordinates in the simple-root basis
for _i, _r in enumerate(ROOTS):
    _x = frac_solve(_SM, list(_r))
    COORD[_i] = [int(q) for q in _x]
    assert all(q.denominator == 1 for q in _x)
POSITIVE = np.array([bool((COORD[i] >= 0).all() and (COORD[i] > 0).any()) for i in range(240)])
HEIGHT = COORD.sum(axis=1)
ADD = np.full((240, 240), 255, dtype=np.uint8)
for _a in range(240):
    for _b in range(240):
        if GRAM[_a, _b] == -4:
            ADD[_a, _b] = RIDX[tuple(int(x) for x in RV[_a] + RV[_b])]
POSROOTS = [i for i in range(240) if POSITIVE[i]]
LINE_OF = np.zeros(240, dtype=np.int64)
for _k, _i in enumerate(POSROOTS):
    LINE_OF[_i] = _k; LINE_OF[NEG[_i]] = _k
LROOT = np.array(POSROOTS, dtype=np.int64)
LV = RV[LROOT]
CHAIN = []
for i in sorted(POSROOTS, key=lambda i: (HEIGHT[i], i)):
    if HEIGHT[i] == 1:
        continue
    for k in range(8):
        s = SIMPLE[k]
        if GRAM[i, s] == 4:
            j = RIDX[tuple(int(x) for x in RV[i] - RV[s])]
            if POSITIVE[j]:
                CHAIN.append((i, j, k)); break
NEGPOS = NEG[np.array(POSROOTS)].astype(np.int64)
POSARR = np.array(POSROOTS)


def full_from_simple(S):
    """(N,8) images of the simple roots -> (N,240) full root permutations (linear extension)."""
    S = np.asarray(S, dtype=np.uint8)
    F = np.zeros((S.shape[0], 240), dtype=np.uint8)
    F[:, SIMPLE] = S
    for t, s, k in CHAIN:
        F[:, t] = ADD[F[:, s], F[:, SIMPLE[k]]]
    F[:, NEGPOS] = NEG[F[:, POSARR]]
    return F


def refl_perm(i):
    img = RV - np.outer(GRAM[:, i] // 4, RV[i])
    return np.array([RIDX[tuple(int(x) for x in v)] for v in img], dtype=np.uint8)


REFL = np.array([refl_perm(LROOT[k]) for k in range(120)], dtype=np.uint8)
LPERM = np.array([LINE_OF[REFL[t][LROOT]] for t in range(120)], dtype=np.int64)
GRAM_LS = GRAM[np.ix_(LROOT, SIMPLE)]
NONORTH = (GRAM[np.ix_(LROOT, LROOT)] != 0)
NONORTH_i = NONORTH.astype(np.int32)
MINUS1 = NEG.copy()


def mul(g, h):
    """(g h)(x) = g(h(x)); g, h of equal batch shape (N,240) or (240,)."""
    if g.ndim == 1 and h.ndim == 1:
        return g[h]
    if g.ndim == 1:
        return g[h]
    if h.ndim == 1:
        return g[:, h]
    return np.take_along_axis(g, h.astype(np.int64), axis=-1)


def inv(g):
    o = np.empty_like(g)
    if g.ndim == 1:
        o[g] = IDP
    else:
        np.put_along_axis(o, g.astype(np.int64), np.broadcast_to(IDP, g.shape).copy(), axis=-1)
    return o


def keys_from_simple(S):
    S = np.asarray(S).astype(np.uint64)
    kk = np.zeros(S.shape[:-1], dtype=np.uint64)
    for j in range(8):
        kk = (kk << np.uint64(8)) | S[..., j]
    return kk


def key_of(F):
    return keys_from_simple(F[..., SIMPLE])


def simple_of_key(k):
    k = np.asarray(k, dtype=np.uint64)
    o = np.zeros(k.shape + (8,), dtype=np.uint8)
    for j in range(7, -1, -1):
        o[..., j] = (k & np.uint64(255)).astype(np.uint8)
        k = k >> np.uint64(8)
    return o


def lookup(keys_sorted, kk):
    pos = np.searchsorted(keys_sorted, kk)
    posc = np.minimum(pos, len(keys_sorted) - 1)
    req(bool((pos < len(keys_sorted)).all() and (keys_sorted[posc] == kk).all()), 'lookup: element not found')
    return pos


def lines_of(F):
    return LINE_OF[F[..., LROOT].astype(np.int64)]


def amat(F):
    """integer matrix of g in the simple-root basis."""
    return COORD[F[SIMPLE].astype(np.int64)].T.copy()


def nullspace_int(A):
    n = len(A[0]); m = len(A)
    M = [[Fraction(x) for x in row] for row in A]
    piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, m) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]; M[r] = [x / pv for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == m:
            break
    basis = []
    for f in [c for c in range(n) if c not in piv]:
        v = [Fraction(0)] * n; v[f] = Fraction(1)
        for i, pc in enumerate(piv):
            v[pc] = -M[i][f]
        den = 1
        for x in v:
            den = den * x.denominator // math.gcd(den, x.denominator)
        basis.append([int(x * den) for x in v])
    return basis


def wg_lines_mask(F):
    """lines of the parabolic closure W_g: roots orthogonal to Fix(g)."""
    N = nullspace_int((amat(F) - np.eye(8, dtype=np.int64)).tolist())
    if not N:
        return np.ones(120, dtype=bool)
    Nm = np.array(N, dtype=np.int64).T
    return ~(GRAM_LS @ Nm != 0).any(axis=1)


def rank_lines(mask):
    idx = np.nonzero(mask)[0]
    if len(idx) == 0:
        return 0
    rows = [[Fraction(int(x)) for x in LV[i]] for i in idx]
    rank = 0
    for c in range(8):
        p = next((i for i in range(rank, len(rows)) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[rank], rows[p] = rows[p], rows[rank]
        for i in range(rank + 1, len(rows)):
            if rows[i][c] != 0:
                f = rows[i][c] / rows[rank][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def closure_mask(mask):
    """reflection closure of a line set (the lines of the reflection subgroup it generates)."""
    cur = np.zeros(120, dtype=bool)
    todo = [int(x) for x in np.nonzero(mask)[0]]
    members = []
    while todo:
        x = todo.pop()
        if cur[x]:
            continue
        cur[x] = True; members.append(x)
        for a in members:
            for y in (LPERM[a][x], LPERM[x][a]):
                if not cur[y]:
                    todo.append(int(y))
    return cur


def powers(F, K):
    o = [F]; P = F
    for _ in range(K - 1):
        P = mul(F, P); o.append(P)
    return o


def inv_rows(F):
    Ps = powers(F, 8)
    trs = np.stack([COORD[P[:, SIMPLE].astype(np.int64), np.arange(8)].sum(axis=1) for P in Ps], axis=1)
    f1 = (F == IDP).sum(axis=1)
    return np.concatenate([trs, f1[:, None]], axis=1)


def inv_code(I):
    """injective integer code of the invariant vector (traces in [-8,8], fixed roots in [0,240])."""
    c = np.zeros(I.shape[0], dtype=np.int64)
    for j in range(8):
        c = c * 17 + (I[:, j] + 8)
    return c * 241 + I[:, 8]


# G'' = W . mu8 elements: (s, perm) meaning zeta8^s * w, s in {0,1,2,3}
def gmul(a, b):
    s1, p1 = a; s2, p2 = b
    s = s1 + s2; p = mul(p1, p2)
    if np.ndim(s) == 0:
        if s >= 4:
            p = MINUS1[p]
        return (s % 4, p)
    over = s >= 4
    return (s % 4, np.where(over[:, None], MINUS1[p], p))


def ginv(a):
    s, p = a; pi = inv(p)
    if np.ndim(s) == 0:
        return ((-s) % 4, MINUS1[pi] if s else pi)
    return ((-s) % 4, np.where((s != 0)[:, None], MINUS1[pi], pi))


def geq(a, b):
    return bool(np.all(a[0] == b[0]) and np.all(a[1] == b[1]))


def braid(T, word):
    """Hurwitz action, sigma_i(..,a,b,..) = (.., a b a^-1, a, ..); letters +-i (1-based), applied in order."""
    T = list(T)
    for g in word:
        i = abs(g) - 1
        a, b = T[i], T[i + 1]
        if g > 0:
            T[i], T[i + 1] = gmul(gmul(a, b), ginv(a)), a
        else:
            T[i], T[i + 1] = b, gmul(gmul(ginv(b), a), b)
    return T


# =====================================================================================================
# GAP helpers (GAP class order / representatives / conjugators only enter through verified data)
# =====================================================================================================
def gap_perm(p):
    return 'PermList([' + ','.join(str(int(x) + 1) for x in p) + '])'


def run_gap(body, tag):
    d = tempfile.mkdtemp(prefix='gap-', dir=SCRATCH_ROOT)
    try:
        fn = os.path.join(d, tag + '.g')
        body = body.replace('@OUT@', os.path.join(d, 'out'))
        with open(fn, 'w') as f:
            f.write(GAP_GENS + body + '\nQUIT;\n')
        r = subprocess.run([GAPBIN, '-q', '-b', '-o', '4g', fn], capture_output=True, text=True)
        req(r.returncode == 0, 'GAP failed: ' + r.stderr[-500:])
        files = {}
        for name in sorted(os.listdir(d)):
            if name.startswith('out'):
                with open(os.path.join(d, name)) as f:
                    files[name] = f.read()
        return r.stdout, files
    finally:
        shutil.rmtree(d, ignore_errors=True)


def parse_gap_list(s):
    s = s.replace(' ', '')
    req('..' not in s, 'GAP list printed as a plain list')
    return np.array(ast.literal_eval(s), dtype=np.int64) - 1


def parse_perm_lines(txt):
    res = []
    for line in txt.splitlines():
        line = line.strip()
        if line:
            res.append(parse_gap_list(line))
    return np.array(res, dtype=np.uint8)


SREFL = np.array([REFL[LINE_OF[s]] for s in SIMPLE])
GAP_GENS = 'gens := [' + ',\n'.join(gap_perm(g) for g in SREFL) + '];;\nW := Group(gens);;\n'


# =====================================================================================================
def main():
    os.makedirs(SCRATCH_ROOT, exist_ok=True)
    out('BA-1 independent reimplementation: (e)(II)+3780 and (e)(II)+2240 for W(E8).mu8')
    out('exact arithmetic only (int, Fraction, flint fmpz/fmpq); numpy on integer/boolean arrays only')
    out('')
    # ------------------------------------------------------------------ P0: W(E8)
    out('== P0. W(E8) as permutations of 240 roots ==')
    cart = (GRAM[np.ix_(SIMPLE, SIMPLE)] // 4)
    E8CART = [[2, 0, -1, 0, 0, 0, 0, 0], [0, 2, 0, -1, 0, 0, 0, 0], [-1, 0, 2, -1, 0, 0, 0, 0],
              [0, -1, -1, 2, -1, 0, 0, 0], [0, 0, 0, -1, 2, -1, 0, 0], [0, 0, 0, 0, -1, 2, -1, 0],
              [0, 0, 0, 0, 0, -1, 2, -1], [0, 0, 0, 0, 0, 0, -1, 2]]
    req(cart.tolist() == E8CART, 'Cartan matrix')
    req(len(ROOTS) == 240 and int(POSITIVE.sum()) == 120 and len(CHAIN) == 112, 'roots')
    req(bool((full_from_simple(REFL[:, SIMPLE]) == REFL).all()), 'rebuild of reflections')
    req(all(bool((REFL[k][REFL[k]] == IDP).all()) for k in range(120)), 'reflections are involutions')
    # -1 as a product of 8 mutually orthogonal reflections (a D8 frame)
    frame = [(2, 2, 0, 0, 0, 0, 0, 0), (2, -2, 0, 0, 0, 0, 0, 0), (0, 0, 2, 2, 0, 0, 0, 0), (0, 0, 2, -2, 0, 0, 0, 0),
             (0, 0, 0, 0, 2, 2, 0, 0), (0, 0, 0, 0, 2, -2, 0, 0), (0, 0, 0, 0, 0, 0, 2, 2), (0, 0, 0, 0, 0, 0, 2, -2)]
    m1 = IDP.copy()
    for v in frame:
        m1 = mul(REFL[LINE_OF[RIDX[v]]], m1)
    req(bool((m1 == MINUS1).all()), '-1 is in W (product of 8 orthogonal reflections)')
    u0 = np.array([RIDX[(-r[3], r[0], r[1], r[2], -r[7], r[4], r[5], r[6])] for r in ROOTS], dtype=np.uint8)
    gap_body = ('u0 := ' + gap_perm(u0) + ';;\n'
                'Print("SIZE ", Size(W), "\\n");\nPrint("U0INW ", u0 in W, "\\n");\n'
                'cc := ConjugacyClasses(W);;\nPrint("NCLASSES ", Length(cc), "\\n");\n'
                'out := OutputTextFile("@OUT@1", false);; SetPrintFormattingStatus(out, false);;\n'
                'for c in cc do AppendTo(out, Size(c), " ", ListPerm(Representative(c), 240), "\\n"); od;\nCloseStream(out);\n'
                'C := Centralizer(W, u0);;\nPrint("CSIZE ", Size(C), "\\n");\n'
                'out := OutputTextFile("@OUT@2", false);; SetPrintFormattingStatus(out, false);;\n'
                'for c in Elements(C) do AppendTo(out, ListPerm(c, 240), "\\n"); od;\nCloseStream(out);\n')
    so, files = run_gap(gap_body, 'classes')
    info = dict(l.split(' ', 1) for l in so.strip().splitlines())
    WORDER = 696729600
    req(int(info['SIZE']) == WORDER == 2 * 8 * 12 * 14 * 18 * 20 * 24 * 30, '|W(E8)| = product of degrees')
    req(info['U0INW'].strip() == 'true', 'u0 in W')
    cls_sizes = []; cls_reps = []
    for line in files['out1'].splitlines():
        if line.strip():
            sz, rest = line.split(' ', 1)
            cls_sizes.append(int(sz))
            cls_reps.append(parse_gap_list(rest))
    cls_reps = np.array(cls_reps, dtype=np.uint8)
    req(len(cls_sizes) == 112 and sum(cls_sizes) == WORDER, '112 classes, sizes sum to |W|')
    I = inv_rows(cls_reps)
    codes = inv_code(I)
    req(len(set(codes.tolist())) == 112, 'invariant (traces of g^1..g^8, #fixed roots) separates the 112 classes')
    # canonical class numbering: sort by (size, invariant vector)
    order = sorted(range(112), key=lambda i: (cls_sizes[i], tuple(int(x) for x in I[i])))
    CL = []      # canonical classes
    for new, i in enumerate(order):
        rep = cls_reps[i]
        tr = [int(x) for x in I[i][:8]]
        e = [Fraction(1)]
        for k in range(1, 9):
            e.append(sum(((-1) ** (j - 1)) * e[k - j] * tr[j - 1] for j in range(1, k + 1)) / k)
        req(all(x.denominator == 1 for x in e), 'charpoly integral')
        cp = [int(x) for x in e]          # det(x-g) = sum_k (-1)^k e_k x^(8-k)
        nul = len(nullspace_int((amat(rep) - np.eye(8, dtype=np.int64)).tolist()))
        ell = 8 - nul
        # one reduced reflection factorization; pqC iff its factors generate W_g (definition + DL24 Prop. 6)
        g = rep.copy(); fac = []
        while not (g == IDP).all():
            t = int(np.nonzero(wg_lines_mask(g))[0][0]); fac.append(t); g = REFL[t][g]
        req(len(fac) == ell, 'greedy factorization has length l(g) (Carter)')
        pqc = bool((closure_mask(np.isin(np.arange(120), fac)) == wg_lines_mask(rep)).all())
        P = rep.copy(); ordr = 1
        while not (P == IDP).all():
            P = rep[P]; ordr += 1
        CL.append(dict(idx=new + 1, size=cls_sizes[i], cp=cp, ell=ell, pqc=pqc, order=ordr, rep=rep,
                       code=int(codes[i]), nfix=int(I[i][8])))
    # pqC is a class property (DL24 Prop. 6); check it on 3 random conjugates of every GAP representative
    rng0 = np.random.RandomState(112)
    for c in CL:
        for _ in range(3):
            g = IDP.copy()
            for k in rng0.randint(0, 8, 40):
                g = SREFL[k][g]
            x = mul(mul(g, c['rep']), inv(g)); h = x.copy(); fac = []
            while not (h == IDP).all():
                t = int(np.nonzero(wg_lines_mask(h))[0][0]); fac.append(t); h = REFL[t][h]
            req(bool((closure_mask(np.isin(np.arange(120), fac)) == wg_lines_mask(x)).all()) == c['pqc'], 'pqC independent of the representative')
    # the author's internal claim: fixed-root counts of g^1..g^9 determine (pqC, l)
    fx9 = np.stack([(P == IDP).sum(axis=1) for P in powers(np.array([c['rep'] for c in CL]), 9)], axis=1)
    m9 = collections.defaultdict(set)
    for c, f in zip(CL, fx9):
        m9[tuple(int(a) for a in f)].add((c['ell'], c['pqc']))
    det9 = all(len(s) == 1 for s in m9.values())
    code_sorted = np.array(sorted(c['code'] for c in CL), dtype=np.int64)
    code_to_cl = {c['code']: k for k, c in enumerate(CL)}
    CODE2CL = np.array([code_to_cl[int(c)] for c in code_sorted], dtype=np.int64)
    CI_ell = np.array([c['ell'] for c in CL]); CI_pqc = np.array([c['pqc'] for c in CL])
    CI_ord = np.array([c['order'] for c in CL]); CI_size = np.array([c['size'] for c in CL])

    def class_of(F):
        c = inv_code(inv_rows(F))
        pos = np.searchsorted(code_sorted, c)
        posc = np.minimum(pos, 111)
        req(bool((code_sorted[posc] == c).all()), 'class identification')
        return CODE2CL[posc]

    def class_of_one(g):
        return int(class_of(g[None])[0])

    nell = collections.Counter((c['ell'], c['pqc']) for c in CL)
    out('  |W| = %d (GAP Size = product of degrees 2.8.12.14.18.20.24.30); 112 classes, sizes sum to |W|' % WORDER)
    out('  class invariant (traces of g^1..g^8 on V, number of fixed roots) separates all 112 classes: True')
    out('  classes numbered 1..112 by (size, invariant); elliptic classes %d, of which quasi-Coxeter %d'
        % (sum(v for (l, p), v in nell.items() if l == 8), nell[(8, True)]))
    out('  -1 = product of the 8 reflections of a D8 frame: True ; u0 in W: True')
    out('  pqC (one greedy reduced factorization generates W_g) re-tested on 3 random conjugates of each class representative: consistent')
    out('  (note, section 3 remark) fixed-root counts of g^1..g^9 determine (pqC, l) of the class: %s (%d distinct count vectors)' % (det9, len(m9)))
    out('')

    # ------------------------------------------------------------------ P1: setting and class data
    out('== P1. G\'\' = W.mu8 and the class data of (e)(II) ==')
    # pseudo-reflections of G'': zeta8^s w has rank(g-1) = 8 - (multiplicity of zeta8^-s as eigenvalue of w)
    x = flint.fmpz_poly([0, 1])

    def cpoly(c):
        return flint.fmpz_poly([((-1) ** (8 - d)) * c['cp'][8 - d] for d in range(9)])

    def cyc_mult(c, d):
        p = cpoly(c); Phi = flint.fmpz_poly.cyclotomic(d); m = 0
        while True:
            q, r = divmod(p, Phi)
            if r != 0:
                return m
            p = q; m += 1
    npseudo = 0
    for c in CL:
        for s in range(4):
            dd = {0: 1, 1: 8, 2: 4, 3: 8}[s]
            rk = 8 - cyc_mult(c, dd) * (1 if dd == 1 else 1)
            # multiplicity of a single primitive dd-th root equals the multiplicity of Phi_dd
            if rk == 1:
                npseudo += c['size']
                req(s == 0 and c['size'] == 120 and c['ell'] == 1, 'pseudo-reflections only the 120 reflections')
    req(npseudo == 120, 'exactly 120 pseudo-reflections in G\'\'')
    out('  zeta8^4 = -1 in W ; mu8 meets W in {+-1} ; |G\'\'| = 4|W| = %d' % (4 * WORDER))
    out('  pseudo-reflections of G\'\' (rank(g-1)=1, over all 4 cosets and 112 classes): %d = the reflections of W' % npseudo)
    C8cl = [k for k, c in enumerate(CL) if c['cp'] == [1, 0, 0, 0, 2, 0, 0, 0, 1]]
    req(len(C8cl) == 1 and CL[C8cl[0]]['size'] == 3628800, 'C8 unique class with charpoly (x^4+1)^2, size 3628800')
    C8i = C8cl[0]

    def cp_of(poly):
        co = poly.coeffs()   # low to high, degree 8
        return [((-1) ** k) * int(co[8 - k]) for k in range(9)]
    p3780 = (x - 1) ** 6 * (x + 1) ** 2; p2240 = (x - 1) ** 6 * (x ** 2 + x + 1)
    K3 = [k for k, c in enumerate(CL) if c['cp'] == cp_of(p3780)]
    K2 = [k for k, c in enumerate(CL) if c['cp'] == cp_of(p2240)]
    req(len(K3) == 1 and CL[K3[0]]['size'] == 3780, 'K3780 unique')
    req(len(K2) == 1 and CL[K2[0]]['size'] == 2240, 'K2240 unique')

    def exponents(c, s):
        """eigenvalue exponents (in [0,1)) of zeta8^s * w for w in class c."""
        p = cpoly(c); ex = []
        for d in range(1, 31):
            Phi = flint.fmpz_poly.cyclotomic(d)
            while True:
                q, r = divmod(p, Phi)
                if r != 0 or p.degree() < Phi.degree():
                    break
                p = q
                ex += [Fraction(k, d) for k in range(1, d + 1) if math.gcd(k, d) == 1]
        req(p.degree() == 0, 'charpoly is a product of cyclotomics')
        return sorted((e + Fraction(s, 8)) % 1 for e in ex)

    def spec_str(ex):
        cnt = collections.Counter(ex)
        return '(' + ', '.join('%s_%d' % (str(e) if e else '0', m) for e, m in sorted(cnt.items())) + ')'
    exL1 = exponents(CL[C8i], 1); exL2 = exponents(CL[C8i], 3)
    base = sorted([Fraction(0)] * 2 + [Fraction(1, 4)] * 2 + [Fraction(1, 2)] * 2 + [Fraction(3, 4)] * 2)
    req(exL1 == base and exL2 == base, 'base spectrum (0_2,1/4_2,1/2_2,3/4_2) for both L-points')
    ex3 = exponents(CL[K3[0]], 0); ex2 = exponents(CL[K2[0]], 0)
    req(ex3 == sorted([Fraction(0)] * 6 + [Fraction(1, 2)] * 2), 'spectrum of K3780')
    req(ex2 == sorted([Fraction(0)] * 6 + [Fraction(1, 3), Fraction(2, 3)]), 'spectrum of K2240')
    rk = lambda ex: sum(1 for e in ex if e != 0)
    req(rk(exL1) + rk(exL2) + rk(ex3) + 8 == 22 == rk(exL1) + rk(exL2) + rk(ex2) + 8 == 6 + 2 * 8, 'rank sum 22')
    req(CL[C8i]['cp'][8] == 1 and CL[K3[0]]['cp'][8] == 1 and CL[K2[0]]['cp'][8] == 1, 'det = 1')
    out('  C8: unique W-class with charpoly (x^4+1)^2: canonical class %d, size %d, order %d, l = %d, pqC %s'
        % (CL[C8i]['idx'], CL[C8i]['size'], CL[C8i]['order'], CL[C8i]['ell'], CL[C8i]['pqc']))
    out('  L1 in zeta8*C8 (coset s=1): spectrum %s ; L2 in zeta8^3*C8 (s=3): spectrum %s' % (spec_str(exL1), spec_str(exL2)))
    out('  K3780: canonical class %d, size %d, spectrum %s, l = %d ; K2240: canonical class %d, size %d, spectrum %s, l = %d'
        % (CL[K3[0]]['idx'], CL[K3[0]]['size'], spec_str(ex3), CL[K3[0]]['ell'], CL[K2[0]]['idx'], CL[K2[0]]['size'], spec_str(ex2), CL[K2[0]]['ell']))
    out('  rank sum 6 + 6 + 2 + 8*1 = 22 = 6 + 2*dim U ; det w = det c = 1 for w in C8, c in K_s, so det x\' = 1 and l(y_c) is even')
    out('')

    # ------------------------------------------------------------------ P2: pair classes
    out('== P2. Pair classes (C_W(u0)-orbits on C8) and the x\'-class decomposition ==')
    req(class_of_one(u0) == C8i, 'u0 in C8')
    # BFS of the conjugacy class of u0, with transporters t (t u0 t^-1 = x)
    def bfs_class(x0):
        X = x0[SIMPLE][None].copy(); T = SIMPLE.astype(np.uint8)[None].copy()
        vis = keys_from_simple(X); allX = [X]; allT = [T]
        while len(X):
            Fx = full_from_simple(X)
            NX = []; NT = []
            for k in range(8):
                s = SREFL[k]
                NX.append(s[Fx[:, s[SIMPLE].astype(np.int64)]]); NT.append(s[T])
            NX = np.concatenate(NX); NT = np.concatenate(NT)
            kk = keys_from_simple(NX)
            u, ix = np.unique(kk, return_index=True)
            pos = np.minimum(np.searchsorted(vis, u), len(vis) - 1)
            new = vis[pos] != u
            X = NX[ix[new]]; T = NT[ix[new]]
            allX.append(X); allT.append(T)
            vis = np.sort(np.concatenate([vis, u[new]]))
        X = np.concatenate(allX); T = np.concatenate(allT)
        kk = keys_from_simple(X); o = np.argsort(kk)
        return kk[o], X[o], T[o]
    C8keys, C8X, C8T = bfs_class(u0)
    req(len(C8keys) == 3628800, '|C8| = 3628800 by BFS')
    rng = np.random.RandomState(20261223)
    smp = rng.randint(0, len(C8keys), 2000)
    Tf = full_from_simple(C8T[smp])
    req(bool((mul(mul(Tf, u0), inv(Tf)) == full_from_simple(C8X[smp])).all()), 'transporters')
    tlog('C8 enumerated')
    Cel = parse_perm_lines(files['out2'])
    req(int(info['CSIZE']) == len(Cel) == 192 == WORDER // 3628800, '|C_W(u0)| = |W|/|C8| = 192')
    Cel = Cel[np.argsort(key_of(Cel))]
    req(len(set(key_of(Cel).tolist())) == 192, 'centralizer elements distinct')
    req(all(bool((mul(c, u0) == mul(u0, c)).all()) for c in Cel), 'centralizer elements commute with u0')
    ck = np.sort(key_of(Cel))
    prod_keys = key_of(np.take_along_axis(np.repeat(Cel, 192, axis=0), np.tile(Cel, (192, 1)).astype(np.int64), axis=1))
    req(bool(np.isin(prod_keys, ck).all()), 'centralizer closed under products')
    Cinv = inv(Cel)
    # canonical representative of each C-orbit = minimal key; Burnside count as independent check
    N8 = len(C8keys)
    canon = np.full(N8, np.iinfo(np.uint64).max, dtype=np.uint64); canh = np.zeros(N8, dtype=np.uint8)
    fixcount = 0
    CH = 200000
    for s0 in range(0, N8, CH):
        Fx = full_from_simple(C8X[s0:s0 + CH])
        own = C8keys[s0:s0 + CH]
        b = canon[s0:s0 + CH]; hh = canh[s0:s0 + CH]
        for hidx in range(192):
            img = Cel[hidx][Fx[:, Cinv[hidx][SIMPLE].astype(np.int64)]]
            kk = keys_from_simple(img)
            fixcount += int((kk == own).sum())
            better = kk < b
            b[better] = kk[better]; hh[better] = hidx
    pc_keys, pc_inv, pc_cnt = np.unique(canon, return_inverse=True, return_counts=True)
    NPC = len(pc_keys)
    req(NPC == 39248, '39248 pair classes')
    req(int(pc_cnt.sum()) == 3628800 and fixcount == 192 * NPC, 'orbit sizes sum to |C8|; Burnside count')
    tlog('pair classes')
    G_full = np.empty((N8, 240), dtype=np.uint8)       # g with g x g^-1 = u0, for x = C8[i]
    for s0 in range(0, N8, 400000):
        G_full[s0:s0 + 400000] = inv(full_from_simple(C8T[s0:s0 + 400000]))
    Wv = full_from_simple(simple_of_key(pc_keys))
    Xp = MINUS1[inv(mul(Wv, u0))]                      # x' = -(w u0)^-1
    LP_u0 = lines_of(u0)

    def orbit_labels(gens, extra=None, init=None):
        """labels (min line) of the orbits on the 120 lines of <gens, s_b (extra[c,b])>, row-wise."""
        n = gens[0].shape[0]
        L = np.broadcast_to(np.arange(120, dtype=np.int64), (n, 120)).copy() if init is None else init.copy()
        if extra is not None:
            cs, bs = np.nonzero(extra); E = LPERM[bs]
            if len(cs):
                uc, starts = np.unique(cs, return_index=True)
        while True:
            L0 = L
            for g in gens:
                L = np.minimum(L, np.take_along_axis(L, g, axis=1))
            if extra is not None and len(cs):
                M = np.take_along_axis(L[cs], E, axis=1)
                red = np.minimum.reduceat(M, starts, axis=0)
                L[uc] = np.minimum(L[uc], red)
            L = np.take_along_axis(L, L, axis=1)
            if (L == L0).all():
                return L
    Lab = orbit_labels([lines_of(Wv), np.broadcast_to(LP_u0, (NPC, 120)).copy()])
    trans = (Lab == 0).all(axis=1)
    xcls = class_of(Xp)
    ntr = int(trans.sum())
    xt = sorted(set(xcls[trans].tolist())); xn = sorted(set(xcls[~trans].tolist()))
    req(ntr == 34064 and NPC - ntr == 5184, '34064 transitive / 5184 non-transitive pair classes')
    req(len(xt) == 54 and len(xn) == 65, '54 / 65 W-classes of x\'')
    out('  anchor u0 = signed permutation e1->e2->e3->e4->-e1, e5->e6->e7->e8->-e5 (in C8)')
    out('  |C8| = %d by BFS ; |C_W(u0)| = %d ; C_W(u0)-orbits on C8: %d (sum of orbit sizes = %d ; Burnside: sum_h |Fix(h)| = %d = 192*%d)'
        % (N8, len(Cel), NPC, int(pc_cnt.sum()), fixcount, NPC))
    out('  orbit sizes: %s' % sorted(collections.Counter(pc_cnt.tolist()).items()))
    out('  <w_v,u0> transitive on the 120 lines: %d pair classes in %d W-classes of x\' ; not transitive: %d in %d W-classes of x\''
        % (ntr, len(xt), NPC - ntr, len(xn)))
    out('  x\'-classes of transitive pairs contained in those of non-transitive pairs: %s ; distinct x\'-classes overall: %d'
        % (set(xt) <= set(xn), len(set(xt) | set(xn))))
    out('  transitive x\'-classes (canonical index:size:l:#pairs): %s'
        % ' '.join('%d:%d:%d:%d' % (CL[k]['idx'], CL[k]['size'], CL[k]['ell'], int(((xcls == k) & trans).sum())) for k in xt))
    out('')

    # ------------------------------------------------------------------ braid toolkit assertions
    def g_at(F, idx):
        if F.ndim == 1:
            return F[idx]
        return np.take_along_axis(F, idx.astype(np.int64), axis=1)

    def pclass_fast(u_simple, wapply):
        iu = lookup(C8keys, keys_from_simple(u_simple))
        wt = wapply(C8T[iu].astype(np.int64))
        w2 = np.take_along_axis(G_full[iu], wt.astype(np.int64), axis=1)
        return pc_inv[lookup(C8keys, keys_from_simple(w2))]

    u0i = inv(u0)

    def moves_fast(wF, wiF, xF, xiF):
        """anchored pair classes after m, p, q on (zeta8 w, zeta8^3 u0, x): closed formulas (asserted below)."""
        N = xF.shape[0]; S8 = np.broadcast_to(SIMPLE, (N, 8))
        o = np.zeros((N, 3), dtype=np.int64)
        um = g_at(xiF, g_at(u0, g_at(xF, S8)))
        o[:, 0] = pclass_fast(um, lambda R: g_at(wF, R))
        upp = g_at(u0, g_at(xF, g_at(u0, g_at(xiF, g_at(u0i, S8)))))
        o[:, 1] = pclass_fast(upp, lambda R: g_at(wF, R))
        o[:, 2] = pclass_fast(um, lambda R: g_at(wF, g_at(xF, g_at(wF, g_at(xiF, g_at(wiF, R))))))
        return o
    MOVES = {'m': [-2, -2], 'p': [2, 2], 'q': [-2, 1, 1, -2]}

    def anchor(wp, up):
        iu = lookup(C8keys, key_of(up))
        g = G_full[iu]; t = inv(g)
        w2 = mul(mul(g, wp), t)
        iw = lookup(C8keys, key_of(w2))
        k = mul(Cel[canh[iw]], g)
        return pc_inv[iw], k

    def moves_explicit(vs, xF):
        n = len(vs); o = np.zeros((n, 3), dtype=np.int64)
        for j, kn in enumerate(('m', 'p', 'q')):
            T = [(np.ones(n, np.int64), Wv[vs]), (np.full(n, 3), np.broadcast_to(u0, (n, 240)).copy()), (np.zeros(n, np.int64), xF)]
            T = braid(T, MOVES[kn])
            req(bool((T[0][0] == 1).all() and (T[1][0] == 3).all() and (T[2][0] == 0).all()), 'cosets after move')
            vp, k = anchor(T[0][1], T[1][1])
            req(bool((mul(mul(k, T[1][1]), inv(k)) == u0).all() and (mul(mul(k, T[0][1]), inv(k)) == Wv[vp]).all()), 'anchoring')
            o[:, j] = vp
        return o
    # sample tests of the braid toolkit
    ns = 400
    vs = rng.randint(0, NPC, ns)
    KDummy = REFL[rng.randint(0, 120, ns)]
    req(bool((moves_fast(Wv[vs], inv(Wv[vs]), KDummy, inv(KDummy)) == moves_explicit(vs, KDummy)).all()), 'pair-move formulas (third entry a reflection)')
    # random tuples of G'' for the pair lemma, fibre moves, first entry
    def rand_elem(n, s=None):
        a = full_from_simple(C8X[rng.randint(0, N8, n)])
        b = REFL[rng.randint(0, 120, n)]
        p = mul(a, b)
        return (np.full(n, s) if s is not None else rng.randint(0, 4, n), p)
    g1 = rand_elem(ns); pp = (np.zeros(ns, np.int64), REFL[rng.randint(0, 120, ns)])
    TT = braid([g1, pp, pp], [-1, -2])          # (g,p,p) -> (p,p,g)
    req(geq(TT[0], pp) and geq(TT[1], pp) and geq(TT[2], g1), 'a pair passes an entry unchanged')
    TT = braid([g1, pp, pp], [1, 2] * 3)        # full twist of 3 strands
    gp = gmul(gmul(g1, pp), ginv(g1))
    req(geq(TT[0], g1) and geq(TT[1], gp) and geq(TT[2], gp), 'full twist of (g,p,p) = (g, gpg^-1, gpg^-1)')
    cc_ = (np.zeros(ns, np.int64), REFL[rng.randint(0, 120, ns)]); rr = (np.zeros(ns, np.int64), REFL[rng.randint(0, 120, ns)])
    TT = braid([g1, g1, cc_, rr], [-3, -3])
    req(geq(TT[2], gmul(gmul(rr, cc_), rr)), 'sigma3^-2 replaces c by rcr')
    TT = braid([g1, g1, cc_, rr], [3, 3])
    cr = gmul(cc_, rr)
    req(geq(TT[2], gmul(gmul(cr, cc_), ginv(cr))), 'sigma3^2 replaces c by (cr)c(cr)^-1')
    TT = braid([g1, g1, cc_, rr], [-3])
    req(geq(TT[2], rr) and geq(TT[3], gmul(gmul(rr, cc_), rr)), 'sigma3^-1 (c,r) = (r, rcr)')
    out('== braid toolkit (asserted on %d random samples each) ==' % ns)
    out('  pair moves m=s2^-2, p=s2^2, q=s2^-1 s1^2 s2^-1: closed formulas = explicit braids ; (p,p) passes entries ;')
    out('  full twist (g,p,p) -> (g,gpg^-1,gpg^-1) ; s3^-2, s3^2: c -> rcr, (cr)c(cr)^-1 ; s3^-1 (c,r) = (r,rcr): True')
    out('')

    # ------------------------------------------------------------------ P3: fibre analysis per x'-class
    out('== P3. Fibre problem per W-class of x\' over transitive pairs (rules: good, giant, edge, B, D) ==')
    def build_K(c):
        kk, KX, KT = bfs_class(c)
        F = full_from_simple(KX)
        return dict(keys=kk, F=F, Finv=inv(F), LP=lines_of(F))
    la = int(LINE_OF[RIDX[(2, 2, 0, 0, 0, 0, 0, 0)]]); lb = int(LINE_OF[RIDX[(2, -2, 0, 0, 0, 0, 0, 0)]])
    lc = int(LINE_OF[RIDX[(0, 2, -2, 0, 0, 0, 0, 0)]])
    KD = {'3780': build_K(mul(REFL[la], REFL[lb])), '2240': build_K(mul(REFL[lb], REFL[lc]))}
    for nm, ci in (('3780', K3[0]), ('2240', K2[0])):
        req(len(KD[nm]['keys']) == int(nm) and class_of_one(KD[nm]['F'][0]) == ci, 'K_s enumerated')
        F = KD[nm]['F']; n = len(F)
        FM = np.zeros((n, 120, 2), dtype=np.int32)
        for r in range(120):
            c1 = mul(mul(REFL[r][None].repeat(n, 0), F), REFL[r])
            crr = mul(F, REFL[r])
            c2 = mul(mul(crr, F), inv(crr))
            FM[:, r, 0] = lookup(KD[nm]['keys'], key_of(c1)); FM[:, r, 1] = lookup(KD[nm]['keys'], key_of(c2))
        KD[nm]['FM'] = FM

    class Searcher:
        """All reflection subgroups W'=<b>, b in Red_T(y), with every line of W' in S (top-down DFS)."""
        def __init__(self, hitting=True, stable=True):
            self.hitting = hitting; self.stable = stable; self.cache = {}; self.nodes = 0

        def wg(self, g):
            k = g[SIMPLE].tobytes()
            m = self.cache.get(k)
            if m is None:
                m = wg_lines_mask(g); self.cache[k] = m
            return m

        def search(self, y, S):
            self.found = {}; self.memo = set(); self.S = S
            self._dfs(y, np.zeros(120, dtype=bool))
            return [np.frombuffer(k, dtype=bool).copy() for k in sorted(self.found)]

        def _dfs(self, g, A):
            self.nodes += 1
            mk = (g[SIMPLE].tobytes(), A.tobytes())
            if mk in self.memo:
                return
            self.memo.add(mk)
            S = self.S; ci = class_of_one(g); ell = int(CI_ell[ci])
            if ell == 0:
                self.found[A.tobytes()] = 1; return
            Wg = self.wg(g)
            if CI_pqc[ci]:
                m = closure_mask(A | Wg)
                if not (m & ~S).any():
                    self.found[m.tobytes()] = 1
                return
            cand = S & Wg; clos = {}
            for t in np.nonzero(cand)[0]:
                t = int(t)
                if A[t]:
                    m = A
                else:
                    mm = A.copy(); mm[t] = True; m = closure_mask(mm)
                if (m & ~S).any():
                    cand[t] = False
                else:
                    clos[t] = m
            if self.stable:
                gl = LINE_OF[g[LROOT].astype(np.int64)]
                while True:
                    new = cand & cand[gl]
                    if (new == cand).all():
                        break
                    cand = new
            if rank_lines(cand) < ell:
                return
            if self.hitting:
                wl = np.nonzero(Wg)[0]
                nz = (GRAM[np.ix_(LROOT[wl], LROOT)] != 0) & cand[None, :]
                branch = np.nonzero(nz[int(np.argmin(nz.sum(axis=1)))])[0]
            else:
                branch = np.nonzero(cand)[0]
            for t in branch:
                self._dfs(REFL[int(t)][g], clos[int(t)])
    searcher = Searcher()

    def components(mask, FM):
        n = len(mask); L = np.where(mask, np.arange(n), n).astype(np.int64); nb = FM.reshape(n, -1)
        while True:
            L0 = L.copy()
            Ln = np.where(mask[nb], L[nb], n)
            L = np.where(mask, np.minimum(L, Ln.min(axis=1)), n)
            np.minimum.at(L, nb[mask].ravel(), np.repeat(L[mask], nb.shape[1]))
            L = np.where(mask, L, n)
            L = np.where(mask, L[np.minimum(L, n - 1)], n)
            if (L == L0).all():
                return L

    def fibre_solve(xprime, K):
        F, Fi, FM = K['F'], K['Finv'], K['FM']; n = len(F)
        Y = mul(Fi, xprime)
        cl = class_of(Y); ell = CI_ell[cl]; good = CI_pqc[cl]
        res = dict(elldist=sorted(collections.Counter(ell.tolist()).items()), ngood=int(good.sum()), Y=Y)
        if good.sum() == 0:
            res.update(ncomp=0, undec=n, byD=0, ok=np.zeros(n, bool), stuck=[], ell=ell, good=good)
            return res
        L = components(good, FM)
        labs, cnts = np.unique(L[good], return_counts=True)
        res['ncomp'] = len(labs)
        ok = good & (L == labs[np.argmax(cnts)])
        elig = good | (ell <= 6)

        def saturate(ok):
            while True:
                new = ok | (elig & ok[FM].any(axis=(1, 2)))
                if (new == ok).all():
                    return ok
                ok = new
        ok = saturate(ok)
        res['undec'] = int((~ok).sum()); nD = 0; fcache = set()
        while True:
            changed = False
            for c in np.nonzero(~ok & (ell == 8) & ~good)[0]:
                S = ~ok[FM[c, :, 0]] & ~ok[FM[c, :, 1]]
                if (int(c), S.tobytes()) in fcache:
                    continue
                if not searcher.search(Y[c], S):
                    ok[c] = True; changed = True; nD += 1
                else:
                    fcache.add((int(c), S.tobytes()))
            ok2 = saturate(ok)
            if not changed and (ok2 == ok).all():
                break
            ok = ok2
        res['byD'] = nD
        stuck = []
        for c in np.nonzero(~ok)[0]:
            req(ell[c] == 8 and not good[c], 'every non-ok vertex is D-stuck with l = 8')
            S = ~ok[FM[c, :, 0]] & ~ok[FM[c, :, 1]]
            Wl = searcher.search(Y[c], S)
            req(len(Wl) > 0, 'stuck vertex has a stuck W\'')
            stuck.append((int(c), Wl, S))
        res.update(ok=ok, stuck=stuck, ell=ell, good=good)
        return res
    rep_of = {}
    for v in range(NPC):
        if trans[v] and int(xcls[v]) not in rep_of:
            rep_of[int(xcls[v])] = v
    FIB = {}
    for nm in ('3780', '2240'):
        FIB[nm] = {}
        out('  (e)(II)+%s: columns = canonical x\'-class : |class| : l(x\') : #transitive pair classes : l(y_c) distribution : good : good classes : undecided after good/edge/B : decided by D : stuck vertices [sorted |T\'| of their stuck W\']' % nm)
        for X in xt:
            r = fibre_solve(Xp[rep_of[X]], KD[nm])
            FIB[nm][X] = r
            if r['ngood']:
                req(r['ncomp'] == 1, 'good vertices form one class')
            out('    %3d : %8d : %d : %5d : %s : %4d : %d : %4d : %4d : %d %s' % (
                CL[X]['idx'], CL[X]['size'], CL[X]['ell'], int(((xcls == X) & trans).sum()), r['elldist'], r['ngood'],
                r['ncomp'], r['undec'], r['byD'], len(r['stuck']), [sorted(int(w.sum()) for w in Wl) for c, Wl, S in r['stuck']]))
        tlog('fibres ' + nm)
    # summaries and comparison with the note's statements (sizes are canonical; class indices are not)
    for nm in ('3780', '2240'):
        st = [(X, FIB[nm][X]) for X in xt if FIB[nm][X]['stuck']]
        ng = [X for X in xt if FIB[nm][X]['ngood'] == 0]
        ntrip = sum(sum(len(Wl) for c, Wl, S in r['stuck']) * int(((xcls == X) & trans).sum()) for X, r in st)
        npairs = sum(int(((xcls == X) & trans).sum()) for X, r in st)
        nact = sum(int(((xcls == X) & trans).sum()) for X in xt if FIB[nm][X]['ngood'] > 0)
        prof = sorted(sorted(int(w.sum()) for c, Wl, S in r['stuck'] for w in Wl) for X, r in st)
        out('  (e)(II)+%s: x\'-classes with stuck vertices %d (stuck vertices per class %s) ; stuck |T\'| profiles %s'
            % (nm, len(st), sorted(len(r['stuck']) for X, r in st), prof))
        out('    x\'-classes without good vertex: %s ; active pair classes %d ; active pairs with stuck triples %d ; stuck triples (pair, c, W\') %d'
            % ([(CL[X]['idx'], CL[X]['size'], int(((xcls == X) & trans).sum())) for X in ng], nact, npairs, ntrip))
        FIB[nm]['_summary'] = (len(st), prof, ng, nact, npairs, ntrip)
    s3 = FIB['3780']['_summary']; s2 = FIB['2240']['_summary']
    req(s3[1] == [[14, 14, 16], [16, 16, 16], [32], [32], [32]] and s3[2] == [] and s3[3] == 34064 and s3[4] == 1610 and s3[5] == 1718, 'note R4/R6 for 3780')
    req(s2[1] == [[19, 19, 19, 19, 19, 19], [39, 39], [39, 39], [39, 39]] and sorted(CL[X]['size'] for X in s2[2]) == [4480, 37800]
        and s2[3] == 34051 and s2[4] == 1378 and s2[5] == 3108, 'note R4/R6 for 2240')
    # the note's P3 statistics: some x'-class reproduces them
    m3 = [X for X in xt if CL[X]['size'] == 5443200 and FIB['3780'][X]['elldist'] == [(4, 110), (6, 2077), (8, 1593)]
          and FIB['3780'][X]['ngood'] == 3569 and FIB['3780'][X]['undec'] == 185 and len(FIB['3780'][X]['stuck']) == 1]
    m2 = [X for X in xt if CL[X]['size'] == 23224320 and FIB['2240'][X]['elldist'] == [(6, 880), (8, 1360)]
          and FIB['2240'][X]['ngood'] == 1980 and FIB['2240'][X]['undec'] == 260 and len(FIB['2240'][X]['stuck']) == 0]
    req(len(m3) == 1 and len(m2) == 1, 'note P3 statistics reproduced by an x\'-class')
    out('  note P3 (3780): the x\'-class of size 5443200 with l-distribution [(4,110),(6,2077),(8,1593)], 3569 good, 185 undecided before D, 1 stuck: class %d' % CL[m3[0]]['idx'])
    out('  note P3 (2240): the x\'-class of size 23224320 with l-distribution [(6,880),(8,1360)], 1980 good, 260 undecided before D, 0 stuck: class %d' % CL[m2[0]]['idx'])
    # independent check of the DFS on the stuck vertices: no hitting set, no stability pruning
    naive = Searcher(hitting=False, stable=False)
    nchk = 0
    for nm in ('3780', '2240'):
        for X in xt:
            for c, Wl, S in FIB[nm][X]['stuck']:
                Wn = naive.search(FIB[nm][X]['Y'][c], S)
                req(len(Wn) == len(Wl) and all(bool((a == b).all()) for a, b in zip(Wn, Wl)), 'naive search agrees')
                nchk += 1
    out('  stuck W\' lists re-derived by the DFS without hitting set and without stability pruning: %d vertices, identical' % nchk)
    # structure of the stuck subgroups (the note's UNVERIFIED development observations)
    def wtype(mask):
        idx = [int(i) for i in np.nonzero(mask)[0]]; seen = set(); comps = []
        for s0 in idx:
            if s0 in seen:
                continue
            comp = []; stack = [s0]; seen.add(s0)
            while stack:
                a = stack.pop(); comp.append(a)
                for b in idx:
                    if b not in seen and NONORTH[a, b]:
                        seen.add(b); stack.append(b)
            nl = len(comp); r = rank_lines(np.isin(np.arange(120), comp))
            if nl == r * (r + 1) // 2:
                comps.append('A%d' % r)
            elif nl == r * (r - 1):
                comps.append('D%d' % r)
            else:
                comps.append({(36, 6): 'E6', (63, 7): 'E7', (120, 8): 'E8'}[(nl, r)])
        cnt = collections.Counter(comps)
        return '+'.join(('%d%s' % (m, t) if m > 1 else t) for t, m in sorted(cnt.items(), key=lambda z: (-int(z[0][1:]), z[0])))
    for nm in ('3780', '2240'):
        for X in xt:
            for c, Wl, S in FIB[nm][X]['stuck']:
                cF = KD[nm]['F'][c]; xF = Xp[rep_of[X]]
                comm = bool((mul(cF, xF) == mul(xF, cF)).all())
                desc = []
                for w in Wl:
                    tl = np.nonzero(w)[0]
                    allc = all(bool((mul(REFL[t], cF) == mul(cF, REFL[t])).all()) for t in tl)
                    esc = sum(1 for t in tl if not (S[t]))
                    desc.append('%s (%d lines, all commute with c: %s)' % (wtype(w), len(tl), allc))
                    req(esc == 0, 'stuck W\' lies in S(c)')
                out('    %s x\'-class %d: stuck c commutes with x\': %s ; stuck W\': %s ; |S(c)| = %d' % (nm, CL[X]['idx'], comm, '; '.join(desc), int(S.sum())))
    tlog('naive check')
    out('')

    # ------------------------------------------------------------------ P4: pair graph (Lemma 2.6)
    out('== P4. Pair graph: giants of all active pair classes in one B_11-orbit (Lemma 2.6) ==')
    def is_pqc_rows(F):
        return CI_pqc[class_of(F)]
    ACT = {}
    for nm in ('3780', '2240'):
        K = KD[nm]
        active = trans & np.array([FIB[nm][int(x)]['ngood'] > 0 if int(x) in FIB[nm] else False for x in xcls])
        act = np.nonzero(active)[0]
        c0 = np.full(len(act), -1); j = 0
        while (c0 < 0).any():
            todo = np.nonzero(c0 < 0)[0]
            g = is_pqc_rows(mul(K['Finv'][j], Xp[act[todo]]))
            c0[todo[g]] = j; j += 1
        parent = list(range(NPC))

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]; a = parent[a]
            return a
        tested = 0; merges = 0
        for r in range(120):
            for kn in ('m', 'p', 'q'):
                root = find(int(act[0]))
                sel = np.array([find(int(v)) != root for v in act]) if tested else np.ones(len(act), bool)
                rows = act[sel]
                if len(rows) == 0:
                    break
                n = len(rows)
                T = [(np.ones(n, np.int64), Wv[rows]), (np.full(n, 3), np.broadcast_to(u0, (n, 240)).copy()),
                     (np.zeros(n, np.int64), K['F'][c0[sel]]), (np.zeros(n, np.int64), np.broadcast_to(REFL[r], (n, 240)).copy())]
                T = braid(T, [-3] + MOVES[kn] + [-3])
                req(bool((T[0][0] == 1).all() and (T[1][0] == 3).all() and (T[2][0] == 0).all()), 'cosets')
                vp, k = anchor(T[0][1], T[1][1])
                c1 = mul(mul(k, T[2][1]), inv(k))
                okt = active[vp]
                gd = np.zeros(n, bool)
                if okt.any():
                    gd[okt] = is_pqc_rows(mul(inv(c1[okt]), Xp[vp[okt]]))
                tested += n
                for a, b in zip(rows[gd], vp[gd]):
                    ra, rb = find(int(a)), find(int(b))
                    if ra != rb:
                        parent[max(ra, rb)] = min(ra, rb); merges += 1
            roots = set(find(int(v)) for v in act)
            if len(roots) == 1:
                break
        req(len(roots) == 1 and merges == len(act) - 1, 'one class of giant parts')
        ACT[nm] = (active, act, c0)
        out('  (e)(II)+%s: active pair classes %d ; edges tested %d (lines used %d, moves m,p,q, first good c of each pair) ; merges %d ; classes of giant parts: %d'
            % (nm, len(act), tested, r + 1, merges, len(roots)))
    tlog('pair graph')
    out('')

    # ------------------------------------------------------------------ P5: stuck triples (Lemma 2.7)
    out('== P5. Stuck triples of active pair classes (Lemma 2.7) ==')
    for nm in ('3780', '2240'):
        K = KD[nm]; active = ACT[nm][0]
        stX = [X for X in xt if FIB[nm][X]['stuck']]
        vs_ = [v for v in range(NPC) if active[v] and int(xcls[v]) in stX]
        body = ('out := OutputTextFile("@OUT@1", false);; SetPrintFormattingStatus(out, false);;\n'
                'L := [\n' + ',\n'.join('[%s,%s]' % (gap_perm(Xp[rep_of[int(xcls[v])]]), gap_perm(Xp[v])) for v in vs_) + '];;\n'
                'for pr in L do g := RepresentativeAction(W, pr[1], pr[2]); AppendTo(out, ListPerm(g, 240), "\\n"); od;\nCloseStream(out);\n')
        so, fl = run_gap(body, 'conj' + nm)
        G = parse_perm_lines(fl['out1'])
        req(len(G) == len(vs_), 'conjugators returned')
        stuckset = {}; triples = []
        for v, g in zip(vs_, G):
            a = Xp[rep_of[int(xcls[v])]]
            req(bool((mul(mul(g, a), inv(g)) == Xp[v]).all()), 'GAP conjugator verified')
            gi = inv(g); gl = LINE_OF[g[LROOT].astype(np.int64)]
            sv = set()
            for c, Wl, S in FIB[nm][int(xcls[v])]['stuck']:
                ci = int(lookup(K['keys'], key_of(mul(mul(g, K['F'][c]), gi)[None]))[0])
                sv.add(ci)
                for Wm in Wl:
                    Wt = np.zeros(120, bool); Wt[gl[np.nonzero(Wm)[0]]] = True
                    triples.append((v, ci, Wt))
            stuckset[v] = sv
        # own-frame re-verification for one pair class per stuck x'-class (the first in canonical order)
        nre = 0
        for X in stX:
            v = min(u for u in vs_ if int(xcls[u]) == X)
            r = fibre_solve(Xp[v], K)
            req(sorted(c for c, Wl, S in r['stuck']) == sorted(stuckset[v]), 'own-frame stuck vertices')
            own = sorted((c, w.tobytes()) for c, Wl, S in r['stuck'] for w in Wl)
            tr_ = sorted((ci, Wt.tobytes()) for (u, ci, Wt) in triples if u == v)
            req(own == tr_, 'own-frame stuck W\'')
            nre += 1
        stats = collections.Counter(); bym = collections.Counter(); okcls = collections.Counter()
        for (v, ci, Wm) in triples:
            tl = np.nonzero(Wm)[0]; n = len(tl)
            fg = False; fo = False; firstk = None
            for kn in ('m', 'p', 'q'):
                T = [(np.ones(n, np.int64), np.broadcast_to(Wv[v], (n, 240)).copy()), (np.full(n, 3), np.broadcast_to(u0, (n, 240)).copy()),
                     (np.zeros(n, np.int64), np.broadcast_to(K['F'][ci], (n, 240)).copy()), (np.zeros(n, np.int64), REFL[tl])]
                T = braid(T, [-3] + MOVES[kn] + [-3])
                vp, k = anchor(T[0][1], T[1][1])
                c1 = mul(mul(k, T[2][1]), inv(k))
                c1i = lookup(K['keys'], key_of(c1))
                okt = active[vp]
                gd = np.zeros(n, bool)
                if okt.any():
                    gd[okt] = is_pqc_rows(mul(inv(c1[okt]), Xp[vp[okt]]))
                for w in vp[okt]:
                    if int(xcls[w]) in stX:
                        req(int(w) in stuckset, 'target in a stuck class has a transported stuck set')
                okk = np.array([bool(a) and ((int(w) not in stuckset) or (int(cc) not in stuckset[int(w)])) for w, cc, a in zip(vp, c1i, okt)])
                if gd.any() and firstk is None:
                    firstk = kn
                fg |= bool(gd.any()); fo |= bool(okk.any())
            if fg:
                stats['good'] += 1; bym[firstk] += 1
            elif fo:
                stats['ok'] += 1; okcls[(CL[int(xcls[v])]['idx'], CL[int(xcls[v])]['size'])] += 1
            else:
                stats['fail'] += 1
        req(stats['fail'] == 0, 'every stuck triple escapes')
        out('  (e)(II)+%s: GAP conjugators %d (all verified g a g^-1 = b ; transported stuck sets re-derived in the own frame of %d pair classes: identical)'
            % (nm, len(G), nre))
        out('    active pairs with stuck triples %d ; stuck triples %d ; with an escape into a good target %d (first move found: m %d, p %d, q %d) ;'
            % (len(vs_), len(triples), stats['good'], bym['m'], bym['p'], bym['q']))
        out('    only into ok (non-good) targets %d (x\'-classes %s) ; not escaped %d'
            % (stats['ok'], sorted(okcls.items()), stats['fail']))
    tlog('stuck triples')
    out('')

    # ------------------------------------------------------------------ P6: non-active pair classes
    out('== P6. Pair classes outside the active set (rules cmove, pair, hyp, gen, genY, gen6, rankY, D; rounds) ==')
    def stable_subset(mask, ylp):
        while True:
            new = mask & np.take_along_axis(mask, ylp, axis=1)
            if (new == mask).all():
                return mask
            mask = new

    def wy_lines(Y, ordy):
        n = Y.shape[0]
        S = np.broadcast_to(RV[LROOT][None, :, :], (n, 120, 8)).copy()
        P = Y
        for k in range(1, int(ordy.max())):
            sel = ordy > k
            S[sel] += RV[P[sel][:, LROOT].astype(np.int64)]
            P = mul(Y, P)
        return (S == 0).all(axis=2)

    def group_transitive_with(Hlab_row, extra_lines):
        par = list(range(120))

        def f(a):
            while par[a] != a:
                par[a] = par[par[a]]; a = par[a]
            return a
        for t in extra_lines:
            for a, b in set(zip(Hlab_row.tolist(), Hlab_row[LPERM[int(t)]].tolist())):
                if a != b:
                    ra, rb = f(a), f(b)
                    if ra != rb:
                        par[max(ra, rb)] = min(ra, rb)
        return len(set(f(int(a)) for a in set(Hlab_row.tolist()))) == 1

    def analyze(v, K, OKPm, E1, rc, useD, note, ACTm):
        """own rule set (note=False) or exactly the note's six rules (note=True: cmove only into active
        pair classes, hyp with a root beta, no genY/rankY)."""
        n = len(K['F'])
        cmT = moves_fast(Wv[v], inv(Wv[v]), K['F'], K['Finv'])
        ok = (ACTm if note else OKPm)[cmT].any(axis=1)
        rc['cmove'] += int(ok.sum())
        R = np.nonzero(~ok)[0]
        if len(R) == 0:
            return ok
        nr = len(R)
        Y = mul(K['Finv'][R], Xp[v])
        cl = class_of(Y); ell = CI_ell[cl]; ordy = CI_ord[cl]
        ylp = lines_of(Y)
        Hg = [np.broadcast_to(lines_of(Wv[v]), (nr, 120)).copy(), np.broadcast_to(LP_u0, (nr, 120)).copy(), K['LP'][R].astype(np.int64)]
        Hlab = orbit_labels(Hg)
        FM = K['FM'][R]; okR = np.zeros(nr, bool); rows = np.repeat(np.arange(nr), 120)
        WY = None; dcache = {}
        while True:
            E2 = ok[FM[:, :, 0]] | ok[FM[:, :, 1]]
            Esc = E1[None, :] | E2; Bad = ~Esc
            has = np.zeros((nr, 120), bool)
            np.logical_or.at(has, (rows, Hlab.ravel()), Esc.ravel())
            hasl = np.take_along_axis(has, Hlab, axis=1)
            und = ~okR
            r_pair = und & (ell <= 6) & hasl.all(axis=1)
            r_hyp = und & (ell == 8) & ((Bad.astype(np.int32) @ NONORTH_i.T) == 0).any(axis=1)
            newok = r_pair | r_hyp
            rc['pair'] += int(r_pair.sum()); rc['hyp'] += int(r_hyp.sum())
            idx = np.nonzero(und & ~newok)[0]
            if len(idx):
                Lg = orbit_labels([h[idx] for h in Hg], Bad[idx], init=Hlab[idx])
                rg = ~(Lg == 0).all(axis=1)
                rc['gen'] += int(rg.sum()); newok[idx[rg]] = True; idx = idx[~rg]
            if len(idx):
                e8a = ell[idx] == 8
                cand = ~e8a if note else np.ones(len(idx), bool)
                if cand.any():
                    ii = idx[cand]; e8 = e8a[cand]
                    if (~e8).any() and WY is None:
                        WY = wy_lines(Y, ordy)
                    ext = stable_subset(Bad[ii], ylp[ii])
                    if (~e8).any():
                        ext[~e8] = (~hasl[ii][~e8]) | (Bad[ii][~e8] & WY[ii][~e8])
                    Lg = orbit_labels([h[ii] for h in Hg], ext, init=Hlab[ii])
                    rg = ~(Lg == 0).all(axis=1)
                    rc['genY'] += int((rg & e8).sum()); rc['gen6'] += int((rg & ~e8).sum())
                    newok[ii[rg]] = True
                    idx = np.sort(np.concatenate([ii[~rg], idx[~cand]]))
            if newok.any():
                okR |= newok; ok[R[newok]] = True
                continue
            changed = False
            for j in idx:
                if ell[j] == 8:
                    ck_ = (int(j), Bad[j].tobytes())
                    if ck_ in dcache:          # Bad(c) unchanged since a failed attempt: same outcome
                        continue
                    if not note:
                        By = stable_subset(Bad[j][None], ylp[j][None])[0]
                        if rank_lines(By) < 8:
                            okR[j] = True; ok[R[j]] = True; changed = True; rc['rankY'] += 1; continue
                    if not useD:
                        dcache[ck_] = False
                        continue
                    Wl = searcher.search(Y[j], Bad[j])
                    if all(not group_transitive_with(Hlab[j], np.nonzero(Wm)[0]) for Wm in Wl):
                        okR[j] = True; ok[R[j]] = True; changed = True; rc['D'] += 1; continue
                    dcache[ck_] = False
            if not changed:
                return ok

    global _P6
    OKP_final = {}
    TIDS = {}
    for mode, nm in (('own', '3780'), ('own', '2240'), ('note', '3780'), ('note', '2240')):
        note = (mode == 'note')
        if note and nm == '3780':
            out('  -- cross-check: the same rounds with exactly the note\'s six rules (pair, hyp, gen, gen6, cmove into active pair classes, D) --')
        K = KD[nm]; active = ACT[nm][0]
        OKPm = active.copy()
        todo = np.nonzero(~OKPm)[0]
        nnt = int((~trans[todo]).sum()); ntg = int(trans[todo].sum())
        req(nnt == 5184 and ntg == (0 if nm == '3780' else 13), 'pair classes outside the active set')
        out('  [%s rules] (e)(II)+%s: pair classes outside OKP at start: %d (non-transitive %d, transitive without good vertex %d) ; (pair, c) to decide: %d'
            % (mode, nm, len(todo), nnt, ntg, len(todo) * len(K['F'])))
        # E1 targets: TID[v, r, kappa]
        if nm not in TIDS:
            TID = np.zeros((len(todo), 120, 3), dtype=np.int64)
            for r in range(120):
                Rr = np.broadcast_to(REFL[r], (len(todo), 240)).copy()
                TID[:, r, :] = moves_fast(Wv[todo], inv(Wv[todo]), Rr, Rr)
            TIDS[nm] = TID
        TID = TIDS[nm]
        rnd = 0; useD = False
        while len(todo):
            rnd += 1
            rc = collections.Counter(); join = []; rem_pc = 0
            _P6 = (analyze, todo, TID, OKPm, K, useD, note, active)
            chunks = [list(range(a, min(a + 4, len(todo)))) for a in range(0, len(todo), 4)]
            if NWORK > 1 and len(todo) > 50:
                with mp.get_context('fork').Pool(NWORK) as pool:
                    results = pool.map(_p6_worker, chunks, chunksize=1)
            else:
                results = [_p6_worker(ch) for ch in chunks]
            for chunk_res, nchk_ in results:
                NCHECK[0] += nchk_
                for i, allok, nrem, rci in chunk_res:
                    rc.update(dict(rci))
                    if allok:
                        join.append(i)
                    else:
                        rem_pc += nrem
            req(len(join) > 0 or not useD, 'progress in every round that uses rule D')
            OKPm[todo[join]] = True
            keep = np.ones(len(todo), bool); keep[join] = False
            todo = todo[keep]; TID = TID[keep]
            out('    round %d (rule D %s): pairs processed %d ; fully escaped %d ; remaining pairs %d (remaining (pair, c) %d) ; rule counts %s'
                % (rnd, 'used' if useD else 'not used', len(keep), len(join), len(todo), rem_pc, sorted(rc.items())))
            tlog('round %d %s %s' % (rnd, nm, mode))
            useD = (len(join) == 0)          # rule D only when the cheaper rules stall
        req(bool(OKPm.all()), 'every pair class in OKP')
        OKP_final[(mode, nm)] = OKPm
        out('  => [%s rules] (e)(II)+%s: all %d pair classes are in OKP after %d rounds' % (mode, nm, NPC, rnd))
    out('')

    # ------------------------------------------------------------------ P7: theorem
    out('== P7. Assembly ==')
    for nm in ('3780', '2240'):
        out('  (e)(II)+%s: every Nielsen tuple braids to normal position (L1,L2,c,b) with L2 = zeta8^3 u0, L1 = zeta8 w_v ;'
            ' every pair class v is in OKP ; hence Ni(C) is ONE B_11-orbit (argument: review, section 4)' % nm)
    out('')
    return dict(CL=CL, class_of=class_of, Wv=Wv, Xp=Xp, u0=u0, xcls=xcls, trans=trans, KD=KD, ACT=ACT, FIB=FIB, rng=rng,
                C8i=C8i, K3=K3[0], K2=K2[0])


NWORK = 6
_P6 = None


def _p6_worker(idx_list):
    """worker for P6 (forked; reads the round context from the global _P6)."""
    analyze, todo, TID, OKPm, K, useD, note, ACTm = _P6
    n0 = NCHECK[0]; res = []
    for i in idx_list:
        rc = collections.Counter(); t0 = time.time()
        ok = analyze(int(todo[i]), K, OKPm, OKPm[TID[i]].any(axis=1), rc, useD, note, ACTm)
        if time.time() - t0 > 20:
            tlog('slow pair class %d: %.1fs %s' % (int(todo[i]), time.time() - t0, sorted(rc.items())))
        res.append((i, bool(ok.all()), int((~ok).sum()), sorted(rc.items())))
    return res, NCHECK[0] - n0


# =====================================================================================================
# P8: Theorem A certificates
# =====================================================================================================
from fractions import Fraction as _F
QZ0 = (_F(0),) * 4
QZ1 = (_F(1), _F(0), _F(0), _F(0))


def zadd(x, y): return tuple(a + b for a, b in zip(x, y))
def zsub(x, y): return tuple(a - b for a, b in zip(x, y))
def zneg(x): return tuple(-a for a in x)
def zscal(q, x): return tuple(_F(q) * a for a in x)
def ziszero(x): return all(a == 0 for a in x)


def zmul(x, y):
    r = [_F(0)] * 4
    for i in range(4):
        if x[i] == 0:
            continue
        for j in range(4):
            if y[j] == 0:
                continue
            k = i + j
            if k < 4:
                r[k] += x[i] * y[j]
            else:
                r[k - 4] -= x[i] * y[j]
    return tuple(r)


def zinv(x):
    M = flint.fmpq_mat(4, 4)
    for j in range(4):
        e = [_F(0)] * 4; e[j] = _F(1)
        col = zmul(x, tuple(e))
        for i in range(4):
            M[i, j] = flint.fmpq(col[i].numerator, col[i].denominator)
    sol = M.solve(flint.fmpq_mat(4, 1, [1, 0, 0, 0]))
    return tuple(_F(int(sol[i, 0].p), int(sol[i, 0].q)) for i in range(4))


def zgal(x, a):
    r = [_F(0)] * 4
    for i in range(4):
        k = (i * a) % 8
        if k < 4:
            r[k] += x[i]
        else:
            r[k - 4] -= x[i]
    return tuple(r)


def ptrim(p):
    p = list(p)
    while len(p) > 1 and ziszero(p[-1]):
        p.pop()
    return p


def pmul(p, q):
    r = [QZ0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if ziszero(a):
            continue
        for j, b in enumerate(q):
            r[i + j] = zadd(r[i + j], zmul(a, b))
    return ptrim(r)


def pdivmod(p, q):
    p = ptrim(p); q = ptrim(q); li = zinv(q[-1])
    quo = [QZ0] * max(1, len(p) - len(q) + 1); r = list(p)
    while len(r) >= len(q) and not (len(r) == 1 and ziszero(r[0])):
        if ziszero(r[-1]):
            r.pop(); continue
        c = zmul(r[-1], li); d = len(r) - len(q); quo[d] = c
        for i, b in enumerate(q):
            r[i + d] = zsub(r[i + d], zmul(c, b))
        r.pop()
    return ptrim(quo), ptrim(r if r else [QZ0])


def pmonic(p):
    p = ptrim(p); c = zinv(p[-1])
    return [zmul(c, a) for a in p]


def pgcd(p, q):
    p = ptrim(p); q = ptrim(q)
    while not (len(q) == 1 and ziszero(q[0])):
        _, r = pdivmod(p, q); p, q = q, r
    return pmonic(p)


def pgal(p, a): return [zgal(c, a) for c in p]


def zdot(a, b):
    s = QZ0
    for x, y in zip(a, b):
        if not (ziszero(x) or ziszero(y)):
            s = zadd(s, zmul(x, y))
    return s


def zmat_charpoly(M):
    """Faddeev-LeVerrier over Q(zeta8)."""
    n = len(M)
    def mm(A, B):
        return [[zdot([A[i][k] for k in range(n)], [B[k][j] for k in range(n)]) for j in range(n)] for i in range(n)]
    co = [QZ0] * (n + 1); co[n] = QZ1
    Mk = [[QZ1 if i == j else QZ0 for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        if k > 1:
            AM = mm(M, Mk)
            Mk = [[zadd(AM[i][j], co[n - k + 1]) if i == j else AM[i][j] for j in range(n)] for i in range(n)]
        AMk = mm(M, Mk)
        tr = QZ0
        for i in range(n):
            tr = zadd(tr, AMk[i][i])
        co[n - k] = zscal(_F(-1, k), tr)
    return co


def zmat_inv(M):
    n = len(M); A = [row[:] + [QZ1 if i == j else QZ0 for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if not ziszero(A[r][c])); A[c], A[p] = A[p], A[c]
        iv = zinv(A[c][c]); A[c] = [zmul(iv, x) for x in A[c]]
        for r in range(n):
            if r != c and not ziszero(A[r][c]):
                f = A[r][c]; A[r] = [zsub(x, zmul(f, y)) for x, y in zip(A[r], A[c])]
    return [row[n:] for row in A]


def zkron(A, B):
    n = len(A); m = len(B)
    return [[zmul(A[i // m][j // m], B[i % m][j % m]) for j in range(n * m)] for i in range(n * m)]


def companion(p):
    p = pmonic(p); d = len(p) - 1
    C = [[QZ0] * d for _ in range(d)]
    for r in range(1, d):
        C[r][r - 1] = QZ1
    for r in range(d):
        C[r][d - 1] = zneg(p[r])
    return C


def zstr(x):
    names = ['', 'z', 'z^2', 'z^3']
    terms = []
    for a, nm in zip(x, names):
        if a == 0:
            continue
        if nm == '':
            terms.append(str(a))
        elif a == 1:
            terms.append(nm)
        elif a == -1:
            terms.append('-' + nm)
        else:
            terms.append('%s*%s' % (a, nm))
    return '(' + ' + '.join(terms).replace('+ -', '- ') + ')' if terms else '0'


def pstr(p):
    return ' + '.join('%s*x^%d' % (zstr(c), i) for i, c in reversed(list(enumerate(p))) if not ziszero(c))


ZC = np.array([[0, 0, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]], dtype=np.int64)


def Umat(s, perm):
    Zs = np.linalg.matrix_power(ZC, int(s)) if s else np.eye(4, dtype=np.int64)
    return np.kron(Zs, amat(perm))


def fq_from_np(M):
    M = np.asarray(M)
    return flint.fmpq_mat(M.shape[0], M.shape[1], [int(x) for x in M.ravel()])


def fq_eye(n):
    M = flint.fmpq_mat(n, n)
    for i in range(n):
        M[i, i] = 1
    return M


def fq_block(M, r0, r1, c0, c1):
    o = flint.fmpq_mat(r1 - r0, c1 - c0)
    for i in range(r0, r1):
        for j in range(c0, c1):
            o[i - r0, j - c0] = M[i, j]
    return o


def fq_hstack(mats):
    mats = [m for m in mats if m.ncols()]
    n = mats[0].nrows(); o = flint.fmpq_mat(n, sum(x.ncols() for x in mats)); off = 0
    for x in mats:
        for i in range(n):
            for j in range(x.ncols()):
                o[i, off + j] = x[i, j]
        off += x.ncols()
    return o


def fq_vstack(mats):
    m = mats[0].ncols(); o = flint.fmpq_mat(sum(x.nrows() for x in mats), m); off = 0
    for x in mats:
        for i in range(x.nrows()):
            for j in range(m):
                o[off + i, j] = x[i, j]
        off += x.nrows()
    return o


def fq_pivots(R, r):
    piv = []; row = 0
    for c in range(R.ncols()):
        if row < r and R[row, c] != 0:
            piv.append(c); row += 1
    return piv


def fq_nullspace(M):
    R, r = M.rref(); n = M.ncols(); piv = fq_pivots(R, r)
    free = [c for c in range(n) if c not in piv]
    B = flint.fmpq_mat(n, len(free))
    for j, f in enumerate(free):
        B[f, j] = 1
        for i, pc in enumerate(piv):
            B[pc, j] = -R[i, f]
    return B


def fq_colspace(M):
    R, r = M.transpose().rref()
    B = flint.fmpq_mat(M.nrows(), r)
    for i in range(r):
        for j in range(M.nrows()):
            B[j, i] = R[i, j]
    return B


class H1par:
    """H^1_par(P^1 - 11 points, U) by cocycles, U = Q(zeta8)^8 restricted to Q^32 (basis zeta^a e_j)."""
    def __init__(self, T):
        self.T = T; N = len(T); self.N = N
        self.G = [fq_from_np(Umat(s, p)) for s, p in T]
        I = fq_eye(32); self.I = I
        self.B = [fq_colspace(g - I) for g in self.G]
        self.d = [b.ncols() for b in self.B]
        self.off = [0]
        for d in self.d:
            self.off.append(self.off[-1] + d)
        self.Linv = [(b.transpose() * b).inv() * b.transpose() for b in self.B]
        P = [I]
        for g in self.G:
            P.append(P[-1] * g)
        req(P[-1] == I, 'product one (matrices)')
        C = fq_hstack([P[i] * self.B[i] for i in range(N)])
        self.Zb = fq_nullspace(C)
        Bb = fq_vstack([self.Linv[i] * (self.G[i] - I) for i in range(N)])
        self.Zl = (self.Zb.transpose() * self.Zb).inv() * self.Zb.transpose()
        X = self.Zl * Bb
        req(self.Zb * X == Bb, 'coboundaries are parabolic cocycles')
        self.dimZ = self.Zb.ncols(); self.dimB = X.rank()
        R, r = X.transpose().rref(); piv = fq_pivots(R, r)
        comp = [j for j in range(X.nrows()) if j not in piv]
        E = flint.fmpq_mat(X.nrows(), len(comp))
        for k, j in enumerate(comp):
            E[j, k] = 1
        self.Bas = fq_hstack([X, E]); self.Basinv = self.Bas.inv(); self.r = r; self.h = len(comp)
        self.Hlift = self.Zb * fq_block(self.Bas, 0, self.Bas.nrows(), r, self.Bas.ncols())

    def to_u(self, x):
        return [self.B[i] * fq_block(x, self.off[i], self.off[i + 1], 0, x.ncols()) for i in range(self.N)]

    def from_u(self, u):
        return fq_vstack([self.Linv[i] * u[i] for i in range(self.N)])

    def hcoords(self, x):
        z = self.Zl * x
        req(self.Zb * z == x, 'image is a parabolic cocycle')
        y = self.Basinv * z
        return fq_block(y, self.r, y.nrows(), 0, y.ncols())

    def op_on_H(self, fn):
        return self.hcoords(self.from_u(fn(self.to_u(self.Hlift))))

    def zeta_op(self, u):
        Zk = fq_from_np(np.kron(ZC, np.eye(8, dtype=np.int64)))
        return [Zk * ui for ui in u]

    def twist(self, i, j, o):
        """pullback along Delta^2 (positions i..j, 0-based) raised to o: gamma_k -> gamma_A^o gamma_k gamma_A^-o."""
        G = self.G; I = self.I
        GA = I
        for k in range(i, j + 1):
            GA = GA * G[k]
        Lam = I
        for _ in range(o):
            Lam = Lam * GA
        NA = flint.fmpq_mat(32, 32); Gp = I
        for _ in range(o):
            NA = NA + Gp; Gp = Gp * GA

        def fn(u):
            Pre = I; zA = None
            for k in range(i, j + 1):
                t = Pre * u[k]; zA = t if zA is None else zA + t; Pre = Pre * G[k]
            w = NA * zA; o_ = list(u)
            for k in range(i, j + 1):
                o_[k] = (I - Lam * G[k] * Lam.inv()) * w + Lam * u[k]
            return o_
        return fn


def certificates(ctx):
    out('== P8. Theorem A certificates (U: zeta8^s w -> zeta8^s * w on Q(zeta8)^8 ; sigma: zeta8 -> zeta8^3) ==')
    CL, class_of = ctx['CL'], ctx['class_of']; Wv, Xp, u0 = ctx['Wv'], ctx['Xp'], ctx['u0']
    xcls, trans, KD, ACT = ctx['xcls'], ctx['trans'], ctx['KD'], ctx['ACT']
    # (1) the closed form of the full twist on cocycles versus explicit braid words (random free-group cocycle values)
    def braid_cocycle(T, Z, word):
        T = list(T); Z = list(Z)
        for g in word:
            i = abs(g) - 1; a, b = T[i], T[i + 1]
            A = fq_from_np(Umat(*a))
            if g > 0:
                aba = gmul(gmul(a, b), ginv(a)); ABA = fq_from_np(Umat(*aba))
                Z[i], Z[i + 1] = Z[i] + A * Z[i + 1] - ABA * Z[i], Z[i]
                T[i], T[i + 1] = aba, a
            else:
                Bi = fq_from_np(Umat(*ginv(b)))
                Z[i], Z[i + 1] = Z[i + 1], Bi * (Z[i] - Z[i + 1]) + Bi * A * Z[i + 1]
                T[i], T[i + 1] = b, gmul(gmul(ginv(b), a), b)
        return T, Z

    def full_twist_word(i, j):          # 1-based positions i..j
        return list(range(i, j)) * (j - i + 1)

    def central_order(T, i, j):
        P = (0, IDP.copy())
        for k in range(i - 1, j):
            P = gmul(P, T[k])
        X = P; o = 1
        while not ((X[1] == IDP).all() or (X[1] == MINUS1).all()):
            X = gmul(X, P); o += 1
        return o

    def build_tuple(v, cperm):
        y = mul(inv(cperm), Xp[v]); g = y.copy(); fac = []
        while not (g == IDP).all():
            t = int(np.nonzero(wg_lines_mask(g))[0][0]); fac.append(t); g = REFL[t][g]
        while len(fac) < 8:
            fac += [fac[0], fac[0]] if fac else [0, 0]
        return [(1, Wv[v].copy()), (3, u0.copy()), (0, cperm.copy())] + [(0, REFL[t].copy()) for t in fac], fac

    def generates(T):
        lab = np.arange(120)
        gens = [LINE_OF[p[LROOT].astype(np.int64)] for s, p in T]
        while True:
            l0 = lab.copy()
            for g in gens:
                lab = np.minimum(lab, lab[g])
            lab = lab[lab]
            if (lab == l0).all():
                break
        return bool((lab == 0).all()) and any(s % 2 == 1 for s, p in T) and any(s == 0 and CL[class_of(p[None])[0]]['size'] == 120 for s, p in T)

    def cw_hodge(T):
        res = []
        for a in [a for a in range(1, 24) if math.gcd(a, 24) == 1]:
            h10 = -8; h01 = -8
            for s, p in T:
                c = CL[class_of(p[None])[0]]
                for e in exps(c, s):
                    f = (a * e) % 1
                    if f != 0:
                        h10 += f; h01 += 1 - f
            res.append((a, h10, h01))
        return res

    def exps(c, s):
        p = flint.fmpz_poly([((-1) ** (8 - d)) * c['cp'][8 - d] for d in range(9)]); ex = []
        for d in range(1, 31):
            Phi = flint.fmpz_poly.cyclotomic(d)
            while p.degree() >= Phi.degree():
                q, r = divmod(p, Phi)
                if r != 0:
                    break
                p = q; ex += [_F(k, d) for k in range(1, d + 1) if math.gcd(k, d) == 1]
        return [(e + _F(s, 8)) % 1 for e in ex]

    def over_qz(M, Zh):
        n = M.nrows(); k = n // 4
        req(M * Zh == Zh * M, 'monodromy is Q(zeta8)-linear')
        req(Zh * Zh * Zh * Zh == -fq_eye(n), 'zeta^4 = -1 on H')
        cur = None; rank = 0
        for e in range(n):
            v = flint.fmpq_mat(n, 1); v[e, 0] = 1
            cand = v if cur is None else fq_hstack([cur, v])
            if cand.rank() > rank:
                blk = [v, Zh * v, Zh * Zh * v, Zh * Zh * Zh * v]
                cur = fq_hstack(blk if cur is None else [cur] + blk)
                rank = cur.rank(); req(rank == cur.ncols(), 'Q(zeta8)-basis')
                if rank == n:
                    break
        Mq = cur.inv() * M * cur
        return [[tuple(_F(int(Mq[4 * r + a, 4 * c].p), int(Mq[4 * r + a, 4 * c].q)) for a in range(4)) for c in range(k)] for r in range(k)]

    def norm_poly(p):
        o = [QZ1]
        for a in (1, 3, 5, 7):
            o = pmul(o, pgal(p, a))
        req(all(c[1] == c[2] == c[3] == 0 for c in o), 'norm is rational')
        return [c[0] for c in o]

    def to_fmpz(coefs):
        den = 1
        for c in coefs:
            den = den * c.denominator // math.gcd(den, c.denominator)
        return flint.fmpz_poly([int(c * den) for c in coefs])

    def sgn_q2(a, b):          # sign of a + b sqrt2, exact
        if a >= 0 and b >= 0:
            return 0 if a == 0 and b == 0 else 1
        if a <= 0 and b <= 0:
            return -1
        return 1 if (a * a > 2 * b * b) == (a > 0) else -1

    def abs_gt2(a, b):          # |a + b sqrt2| > 2
        return sgn_q2(a - 2, b) > 0 or sgn_q2(a + 2, b) < 0

    def certify(h, T, A, B):
        (i1, j1), (i2, j2) = A, B
        oA = central_order(T, i1, j1); oB = central_order(T, i2, j2)
        fA = h.twist(i1 - 1, j1 - 1, oA); fB = h.twist(i2 - 1, j2 - 1, oB)
        M = h.op_on_H(lambda u: fB(fA(u))); Zh = h.op_on_H(h.zeta_op)
        cpQ = M.charpoly()
        cont, facs = to_fmpz([_F(int(c.p), int(c.q)) for c in cpQ.coeffs()]).factor()
        P0Q = flint.fmpz_poly([1])
        for f, e in facs:
            if not f.is_cyclotomic():
                P0Q = P0Q * f ** e
        if P0Q.degree() == 0:
            return None
        m = over_qz(M, Zh)
        cpz = zmat_charpoly(m)
        req(to_fmpz(norm_poly(cpz)) == to_fmpz([_F(int(c.p), int(c.q)) for c in cpQ.coeffs()]), 'N(charpoly over Q(zeta8)) = charpoly over Q')
        P0 = pgcd(cpz, [(_F(int(c)), _F(0), _F(0), _F(0)) for c in P0Q.coeffs()])
        sP0 = pgal(P0, 3)
        neq = len(sP0) != len(P0) or any(not ziszero(zsub(a, b)) for a, b in zip(sP0, P0))
        R = zmat_charpoly(zkron(companion(sP0), zmat_inv(companion(P0))))
        Nz = to_fmpz(norm_poly(R))
        cont, nf = Nz.factor()
        b2 = neq
        for f, e in nf:
            d = f.degree()
            phis = [k for k in range(1, 2 * d * d + 1) if flint.fmpz_poly.cyclotomic(k).degree() == d]
            if f.is_cyclotomic() or any(f == flint.fmpz_poly.cyclotomic(k) for k in phis):
                b2 = False
        rec = dict(A=A, B=B, oA=oA, oB=oB, P0=P0, cpQ=facs, R=R, Nf=nf, B2=b2, sigma_neq=neq, M=M)
        # B1 scope: P0 = x^2 - tau x + 1 with tau in Q(sqrt2)  (sqrt2 = z - z^3)
        b1 = 'n/a (P0 not of the form x^2 - tau x + 1, tau in Q(sqrt2))'
        if len(P0) == 3 and P0[0] == QZ1:
            t = zneg(P0[1])
            if t[2] == 0 and t[3] == -t[1]:
                a_, b_ = t[0], t[1]
                g1 = abs_gt2(a_, b_); g2 = abs_gt2(a_, -b_)
                rec['tau'] = (a_, b_)
                b1 = 'holds' if g1 != g2 else 'n/a (|tau|>2: %s, |sigma(tau)|>2: %s)' % (g1, g2)
        rec['B1'] = b1
        return rec

    # closed-form check on a fixed tuple below
    cands = []
    for i1 in range(1, 12):
        for j1 in range(i1 + 1, 12):
            for i2 in range(i1 + 1, 12):
                for j2 in range(max(j1 + 1, i2 + 1), 12):
                    if i2 <= j1:
                        cands.append(((i1, j1), (i2, j2)))
    allcert = {}
    first_check = True
    for nm in ('3780', '2240'):
        K = KD[nm]; active, act, c0 = ACT[nm]
        picks = []
        # tuple 1: the first active pair class (canonical order) and its first c with y_c elliptic quasi-Coxeter
        v1 = int(act[0])
        Y = mul(K['Finv'], Xp[v1]); cl = class_of(Y)
        c1 = int(next(i for i in range(len(K['F'])) if CL[cl[i]]['pqc'] and CL[cl[i]]['ell'] == 8))
        picks.append(('transitive pair class', v1, c1))
        # tuple 2: the first non-transitive pair class having c with y_c elliptic quasi-Coxeter
        for v2 in np.nonzero(~trans)[0]:
            v2 = int(v2); Y = mul(K['Finv'], Xp[v2]); cl = class_of(Y)
            qc = [i for i in range(len(K['F'])) if CL[cl[i]]['pqc'] and CL[cl[i]]['ell'] == 8]
            if qc:
                picks.append(('non-transitive pair class', v2, int(qc[0]))); break
        for kind, v, c in picks:
            T, fac = build_tuple(v, K['F'][c])
            P = (0, IDP.copy())
            for e in T:
                P = gmul(P, e)
            req(P[0] == 0 and bool((P[1] == IDP).all()), 'product one')
            clm = [(s, CL[class_of(p[None])[0]]['size']) for s, p in T]
            req(clm[0] == (1, 3628800) and clm[1] == (3, 3628800) and clm[2] == (0, int(nm)) and all(x == (0, 120) for x in clm[3:]), 'class multiset')
            req(generates(T), 'tuple generates G\'\'')
            if first_check:
                Zr = [fq_from_np(ctx['rng'].randint(-3, 4, (32, 2))) for _ in range(11)]
                for (i, j) in ((3, 5), (1, 3)):
                    o = central_order(T, i, j)
                    T2, Z2 = braid_cocycle(T, Zr, full_twist_word(i, j) * o)
                    req(all(geq(a, b) for a, b in zip(T2, T)), 'Delta^2o fixes the tuple')
                    hh = H1par(T)
                    req(hh.twist(i - 1, j - 1, o)(Zr) == Z2, 'closed form of the full twist = explicit braid word on cocycles')
                first_check = False
            h = H1par(T)
            req(h.dimZ == 56 and h.dimB == 32 and h.h == 24, 'dim Z1par/B1/H1par = 14/8/6 over Q(zeta8)')
            cw = cw_hodge(T)
            req(all(a[1] == 3 and a[2] == 3 for a in cw), 'Chevalley-Weil (3,3)')
            found = []
            for A, B in cands:
                rec = certify(h, T, A, B)
                if rec is not None and rec['B2']:
                    found.append(rec)
                    if rec['B1'] == 'holds' or len(found) >= 6:
                        break
            req(len(found) > 0, 'a certificate exists')
            first = found[0]
            b1rec = next((r for r in found if r['B1'] == 'holds'), None)
            for (i1, j1), (i2, j2) in [(first['A'], first['B'])]:
                o1 = first['oA']; o2 = first['oB']
                Tg = braid(T, full_twist_word(i1, j1) * o1 + full_twist_word(i2, j2) * o2)
                req(all(geq(a, b) for a, b in zip(Tg, T)), 'gamma fixes the tuple')
            out('  (e)(II)+%s, %s %d (x\'-class %d of size %d), c = K[%d] (y_c elliptic quasi-Coxeter, class %d), block lines %s'
                % (nm, kind, v, CL[int(xcls[v])]['idx'], CL[int(xcls[v])]['size'], c, CL[class_of(mul(inv(K['F'][c]), Xp[v])[None])[0]]['idx'], fac))
            out('    product 1, classes [(s,|class|)] %s, generates G\'\': True ; dim Z1_par / B1 / H1_par over Q(zeta8) = %d / %d / %d'
                % (clm, h.dimZ // 4, h.dimB // 4, h.h // 4))
            out('    Chevalley-Weil (h10, h01) for a in (Z/24)^x: %s' % [(a, int(x), int(y)) for a, x, y in cw])
            for tag, rec in (('first B2 certificate', first), ('first B2 certificate with B1 in scope and holding', b1rec)):
                if rec is None:
                    out('    %s: none among the first %d B2 certificates' % (tag, len(found)))
                    continue
                Tg = braid(T, full_twist_word(*rec['A']) * rec['oA'] + full_twist_word(*rec['B']) * rec['oB'])
                req(all(geq(a, b) for a, b in zip(Tg, T)), 'gamma fixes the tuple')
                out('    %s: gamma = T_%s^%d T_%s^%d (fixes the tuple: True)' % (tag, list(rec['A']), rec['oA'], list(rec['B']), rec['oB']))
                out('      charpoly(M) over Q = %s' % ' * '.join('(%s)^%d' % (str(f), e) for f, e in rec['cpQ']))
                out('      P0 = %s ; sigma(P0) != P0: %s' % (pstr(rec['P0']), rec['sigma_neq']))
                if 'tau' in rec:
                    a_, b_ = rec['tau']
                    out('      tau = %s + %s*sqrt2 ; sigma(tau) = %s - %s*sqrt2' % (a_, b_, a_, b_))
                out('      R = %s ; N = prod_a a(R) = %s ; B2 (no cyclotomic factor): %s ; B1: %s'
                    % (pstr(rec['R']), ' * '.join('(%s)^%d' % (str(f), e) for f, e in rec['Nf']), rec['B2'], rec['B1']))
            allcert[(nm, kind)] = first['B2']
            out('    TUPLE %s %s: %s' % (nm, kind, [(int(s), [int(t) for t in amat(p).ravel()]) for s, p in T]))
    req(all(allcert.values()) and len(allcert) == 4, 'certificates')
    out('')
    return allcert


if __name__ == '__main__':
    ctx = main()
    tlog('main done')
    certs = certificates(ctx)
    tlog('certificates done')
    out('== SUMMARY ==')
    for nm in ('3780', '2240'):
        out('  (e)(II)+%s: Ni(C) is exactly ONE B_11-orbit (from P2-P6 and the cited DL24/LR16/BGRW17 results) ;'
            ' Theorem A certificate (B2) on 2 own tuples: %s' % (nm, certs[(nm, 'transitive pair class')] and certs[(nm, 'non-transitive pair class')]))
    out('  assertions checked: %d' % NCHECK[0])
    out('ALL ASSERTIONS PASSED')
