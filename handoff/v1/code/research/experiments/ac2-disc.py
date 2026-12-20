"""AC.2 exact discriminant classes for the faithful reductions found by ac2-search.g.

Run (from the repo root, after the GAP searches; inputs may be gzip-compressed):
    python3 research/experiments/ac2-disc.py research/experiments/gap/ac2-reduced-1.txt.gz research/experiments/gap/ac2-faithful-2.txt > research/experiments/ac2-disc.out

For a G-cover C -> P^1 with branch tuple (g_0, ..., g_{r-1}), product 1, generating G:
cell structure lifted from two faces and r arcs (sheets = elements of G, monodromy by
right multiplication, deck group by left multiplication), tree-cotree integral basis of
H_1(C, Z), intersection form by left push-off through the rotation system, deck matrices
M_h. Then V = image of (e_chi + e_chibar) * a_S on H_1(C, Q), where a_S averages over a
subgroup S with dim rho^S = 1, so V carries the K-Hermitian form of the Weil sixfold B up
to a square factor. With J the rational operator acting as sqrt(-d) on V, van Geemen's
H(x, y) = E(x, J y) + sqrt(-d) E(x, y) gives det_K H in Q; the class is split iff
-det_K H is a norm from K, decided by Hilbert symbols.

Self-test first (must pass): Silaev's nonsplit family y^6 = (1,1,1,3,4,4,5,5) over
Q(sqrt-3), as a Z/6-cover with d = 1 and S = 1, must come out nonsplit.
"""
import json, re, sys
from fractions import Fraction as Fr
import flint

# ---------- arithmetic in K = Q(sqrt(-D)): pairs (a, b) = a + b sqrt(-D) ----------
def kmul(x, y, D):
    return (x[0] * y[0] - D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def kinv(x, D):
    n = x[0] * x[0] + D * x[1] * x[1]
    return (x[0] / n, -x[1] / n)
def kdet(M, D):
    M = [[(Fr(a), Fr(b)) for a, b in row] for row in M]
    n, det = len(M), (Fr(1), Fr(0))
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != (0, 0)), None)
        if p is None:
            return (Fr(0), Fr(0))
        if p != c:
            M[c], M[p] = M[p], M[c]
            det = (-det[0], -det[1])
        det = kmul(det, M[c][c], D)
        inv = kinv(M[c][c], D)
        for r in range(c + 1, n):
            if M[r][c] != (0, 0):
                t = kmul(M[r][c], inv, D)
                M[r] = [(a[0] - kmul(t, b, D)[0], a[1] - kmul(t, b, D)[1]) for a, b in zip(M[r], M[c])]
    return det

# ---------- Hilbert symbols and norm test ----------
def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1
def split_val(x, p):
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v, x
def hilbert(a, b, p):
    """(a, b)_p for nonzero integers a, b and a prime p."""
    al, u = split_val(a, p)
    be, v = split_val(b, p)
    if p != 2:
        eps = (p - 1) // 2
        s = (-1) ** (al * be * eps)
        s *= legendre(u, p) ** be if be % 2 else 1
        s *= legendre(v, p) ** al if al % 2 else 1
        return s
    e = lambda t: ((t - 1) // 2) % 2
    w = lambda t: ((t * t - 1) // 8) % 2
    return (-1) ** ((e(u) * e(v) + al * w(v) + be * w(u)) % 2)
def primes_of(x):
    x, ps, q = abs(x), set(), 2
    while q * q <= x:
        while x % q == 0:
            ps.add(q)
            x //= q
        q += 1
    if x > 1:
        ps.add(x)
    return ps
def is_norm(q, D):
    """Is the positive rational q a norm from Q(sqrt(-D))? (Hasse norm theorem.)"""
    if q <= 0:
        return False
    a = q.numerator * q.denominator              # same class modulo squares
    for p in primes_of(2 * D * a):
        if hilbert(a, -D, p) != 1:
            return False
    return True

# ---------- the cover ----------
def analyse(rec, label):
    D = rec['dK']
    mt = [[x - 1 for x in row] for row in rec['mult']]
    n = len(mt)
    e = next(x for x in range(n) if all(mt[x][y] == y for y in range(n)))
    inv = [next(y for y in range(n) if mt[x][y] == e) for x in range(n)]
    tup = [x - 1 for x in rec['tuple']]
    r = len(tup)
    prod = e
    for g in tup:
        prod = mt[prod][g]
    assert prod == e
    gen, frontier = {e}, [e]
    while frontier:
        x = frontier.pop()
        for g in tup:
            y = mt[x][g]
            if y not in gen:
                gen.add(y)
                frontier.append(y)
    assert len(gen) == n
    P = [e] * r
    for j in range(r - 2, -1, -1):
        P[j] = mt[tup[j + 1]][P[j + 1]]
    cyc = []
    for g in tup:
        H, x = [e], g
        while x != e:
            H.append(x)
            x = mt[x][g]
        cyc.append(H)
    coset = lambda x, i: min(mt[x][h] for h in cyc[i])
    vid = {}
    for i in range(r):
        for x in range(n):
            vid.setdefault((i, coset(x, i)), len(vid))
    E_ = r * n
    eid = lambda j, x: j * n + x
    start = [0] * E_
    end = [0] * E_
    for j in range(r):
        for x in range(n):
            start[eid(j, x)] = vid[(j, coset(x, j))]
            end[eid(j, x)] = vid[((j + 1) % r, coset(x, (j + 1) % r))]
    faces = [[(eid(j, x), 1) for j in range(r)] for x in range(n)]
    faces += [[(eid(j, mt[m][inv[P[j]]]), -1) for j in range(r - 1, -1, -1)] for m in range(n)]
    V_, F_ = len(vid), 2 * n
    chi = V_ - E_ + F_
    genus = (2 - chi) // 2
    harr = lambda e_, s: (e_, 1) if s == 1 else (e_, 0)      # 1 = end, 0 = start
    hlea = lambda e_, s: (e_, 0) if s == 1 else (e_, 1)
    succ = {}
    for f in faces:
        L = len(f)
        for t in range(L):
            ho, hi = hlea(*f[(t + 1) % L]), harr(*f[t])
            assert ho not in succ
            succ[ho] = hi
    vert = lambda h: end[h[0]] if h[1] else start[h[0]]
    seen, per_vertex = set(), {}
    for h in succ:
        if h in seen:
            continue
        x = h
        while x not in seen:
            seen.add(x)
            assert vert(x) == vert(h)
            x = succ[x]
        per_vertex[vert(h)] = per_vertex.get(vert(h), 0) + 1
    assert len(per_vertex) == V_ and all(c == 1 for c in per_vertex.values())
    adj = [[] for _ in range(V_)]
    for e_ in range(E_):
        adj[start[e_]].append((e_, end[e_], 1))
        adj[end[e_]].append((e_, start[e_], -1))
    parent, order = {0: None}, [0]
    for v in order:
        for e_, w, s in adj[v]:
            if w not in parent:
                parent[w] = (e_, v, s)
                order.append(w)
    tree = {p[0] for p in parent.values() if p}
    edge_faces = {}
    for fi, f in enumerate(faces):
        for e_, s in f:
            edge_faces.setdefault(e_, []).append(fi)
    fparent, forder = {0: None}, [0]
    for fi in forder:
        for e_, s in faces[fi]:
            if e_ in tree:
                continue
            other = [x for x in edge_faces[e_] if x != fi][0]
            if other not in fparent:
                fparent[other] = e_
                forder.append(other)
    cotree = {x for x in fparent.values() if x is not None}
    left = [x for x in range(E_) if x not in tree and x not in cotree]
    assert len(left) == 2 * genus
    depth = {0: 0}
    for v in order[1:]:
        depth[v] = depth[parent[v][1]] + 1
    def tree_path(u, w):
        up, down = [], []
        while u != w:
            if depth[u] >= depth[w]:
                e_, pu, s = parent[u]
                up.append((e_, -s))
                u = pu
            else:
                e_, pw, s = parent[w]
                down.append((e_, s))
                w = pw
        return up + down[::-1]
    basis = [[(x, 1)] + tree_path(end[x], start[x]) for x in left]
    g2 = len(basis)
    A = flint.fmpz_mat(g2, E_)
    for a, walk in enumerate(basis):
        for e_, s in walk:
            A[a, e_] += s
    X = flint.fmpz_mat(E_, g2)
    for b, walk in enumerate(basis):
        L = len(walk)
        for t in range(L):
            hi, ho = harr(*walk[t]), hlea(*walk[(t + 1) % L])
            x = succ[ho]
            while x != hi:
                X[x[0], b] += 1 if x[1] else -1
                x = succ[x]
    G = A * X
    assert G.transpose() == -G
    assert abs(G.det()) == 1
    Ginv = G.inv()                                        # fmpq_mat
    Xnz = [(e_, b, int(X[e_, b])) for e_ in range(E_) for b in range(g2) if X[e_, b] != 0]
    perms = [[eid(j, mt[h][x]) for j in range(r) for x in range(n)] for h in range(n)]
    # deck h maps edge eid(j, x) to eid(j, h x); since eid(j, x) = j n + x, perms[h][eid(j, x)] is that image.
    def combo(coef):
        """sum_h coef[h] M_h, with M_h = Ginv * A * X_h and X_h the h-permuted X (rotation system is G-invariant)."""
        acc = {}
        for h in range(n):
            c = coef[h]
            if c:
                ph = perms[h]
                for e_, b, v in Xnz:
                    key = (ph[e_], b)
                    acc[key] = acc.get(key, 0) + c * v
        Xc = flint.fmpq_mat(E_, g2)
        for (e_, b), v in acc.items():
            if v:
                Xc[e_, b] = flint.fmpq(v.numerator, v.denominator)
        return Ginv * (flint.fmpq_mat(A) * Xc)
    one = flint.fmpq_mat(g2, g2, [int(i == j) for i in range(g2) for j in range(g2)])
    Gq = flint.fmpq_mat(G)
    for h in set(tup) | {e}:
        Mh = combo([Fr(int(k == h)) for k in range(n)])
        assert all(Mh[i, j].q == 1 for i in range(g2) for j in range(g2))
        assert Mh.transpose() * Gq * Mh == Gq
        if h == e:
            assert Mh == one
    d = rec['deg']
    re_ = [Fr(a, b) for a, b in rec['chi_re']]
    im_ = [Fr(a, b) for a, b in rec['chi_im']]
    eK = combo([Fr(2 * d, n) * re_[h] for h in range(n)])
    assert eK * eK == eK
    S = [x - 1 for x in rec['S']]
    aS = combo([Fr(1, len(S)) if h in S else Fr(0) for h in range(n)])
    Pproj = eK * aS
    assert Pproj * Pproj == Pproj
    # basis of V = image(Pproj): columns of Pproj, row-reduced
    cols = Pproj.transpose().rref()[0]
    rank = Pproj.rank()
    Vb = [[cols[i, j] for j in range(g2)] for i in range(rank)]
    assert rank == 12, rank
    Y = combo(im_)
    # Y acts on the chi-part by lam = (1/d) sum_h y_h chi(h) = a + b sqrt(-D)
    a = sum(im_[h] * re_[h] for h in range(n)) / d
    b = sum(im_[h] * im_[h] for h in range(n)) / d
    J = (Y - one * flint.fmpq(a.numerator, a.denominator)) * flint.fmpq(b.denominator, b.numerator)
    vec = lambda v: flint.fmpq_mat(g2, 1, v)
    for v in Vb:
        assert J * (J * vec(v)) == vec(v) * (-D)
    # K-basis of V
    kb = []
    cur = []
    for v in Vb:
        trial = cur + [v, [x for x in (J * vec(v)).entries()]]
        if flint.fmpq_mat(len(trial), g2, [x for row in trial for x in row]).rank() == len(trial):
            cur = trial
            kb.append(v)
        if len(kb) == 6:
            break
    assert len(kb) == 6
    Ev = lambda x, y: (vec(x).transpose() * Gq * vec(y))[0, 0]
    Jv = [[x for x in (J * vec(v)).entries()] for v in kb]
    H = [[(Fr(int(Ev(kb[i], Jv[j]).p), int(Ev(kb[i], Jv[j]).q)),
           Fr(int(Ev(kb[i], kb[j]).p), int(Ev(kb[i], kb[j]).q))) for j in range(6)] for i in range(6)]
    det = kdet(H, D)
    assert det[1] == 0
    delta = det[0]
    split = is_norm(-delta, D)
    print('%s genus=%d dimV=%d det_K(H)=%s sign=%s class=%s' % (
        label, genus, rank, delta, '-' if delta < 0 else '+', 'split' if split else 'NONSPLIT'))
    sys.stdout.flush()
    return dict(genus=genus, delta=delta, split=split)

def cyclic_record(m, a, D, j):
    """Z/m cover with exponents a; chi = character k -> zeta_m^(j k), field Q(sqrt -D)."""
    import cmath
    mult = [[(x + y) % m + 1 for y in range(m)] for x in range(m)]
    # zeta_6 = (1 + sqrt(-3))/2: chi(k) = zeta_6^(j k); values in Q(sqrt-3) as pairs (re, coef of sqrt-3)
    assert m == 6 and D == 3
    table = {0: (1, 0), 1: (Fr(1, 2), Fr(1, 2)), 2: (Fr(-1, 2), Fr(1, 2)), 3: (-1, 0),
             4: (Fr(-1, 2), Fr(-1, 2)), 5: (Fr(1, 2), Fr(-1, 2))}
    vals = [table[(j * k) % 6] for k in range(m)]
    frac = lambda q: [Fr(q).numerator, Fr(q).denominator]
    return {'dK': D, 'deg': 1, 'mult': mult, 'tuple': [x % m + 1 for x in a], 'S': [1],
            'chi_re': [frac(v[0]) for v in vals], 'chi_im': [frac(v[1]) for v in vals]}

if __name__ == '__main__':
    # self-tests
    t1 = analyse(cyclic_record(6, (1, 1, 1, 3, 4, 4, 5, 5), 3, 1), 'SELFTEST Z/6 Silaev (1,1,1,3,4,4,5,5)')
    assert not t1['split']
    recs = []
    import gzip
    for path in sys.argv[1:]:
        opener = gzip.open if path.endswith('.gz') else open
        raw = opener(path, 'rt').read().replace('\\\n', '')
        recs += [json.loads(chunk) for chunk in re.split(r'\n(?=\{"field")', raw.strip()) if chunk.strip()]
    print('reduced records:', len(recs))
    results = []
    per = {}
    for k, rec in enumerate(recs):
        key = (rec['field'], tuple(rec['id']), rec['deg'])
        row = per.setdefault(key, [0, 0, 0, 0])
        row[0] += 1
        if not rec['S']:
            row[3] += 1
            print('RECORD %d field=%s id=%s chi=%s deg=%s classes=%s from=%s: no subgroup with dim rho^S = 1, class not computed'
                  % (k, rec['field'], rec['id'], rec['chi'], rec['deg'], rec['classes'], rec['from']))
            continue
        out = analyse(rec, 'RECORD %d field=%s id=%s chi=%s deg=%s classes=%s from=%s' % (
            k, rec['field'], rec['id'], rec['chi'], rec['deg'], rec['classes'], rec['from']))
        results.append(out['split'])
        row[1 if out['split'] else 2] += 1
    for (field, gid, deg), (tot, sp, ns, nc) in sorted(per.items()):
        print('GROUP field=%s id=%s deg=%s records=%d split=%d nonsplit=%d not_computed=%d'
              % (field, list(gid), deg, tot, sp, ns, nc))
    print('SUMMARY records=%d computed=%d split=%d nonsplit=%d' % (
        len(recs), len(results), sum(results), len(results) - sum(results)))
