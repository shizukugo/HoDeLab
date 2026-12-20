"""AC.1 exact validation of the AB.1 discriminant method.

Run: python3 research/experiments/ac-validate.py
(Phase AE: cover() also returns the form G, the deck matrix M and the kernel basis K;
the checks run under main(), so ae1-invariants.py can import cover(). Output unchanged.)

For a cyclic cover C: y^n = prod (x - b_i)^{a_i} of P^1 (all b_i on a circle, in
the given cyclic order, sum a_i = 0 mod n), build the cell structure lifted from
P^1 = (upper face) + (lower face) + (N arcs) + (N branch points), compute an
integral basis of H_1(C, Z) (tree-cotree), the intersection form (left push-off
of closed walks through the rotation system), the deck action sigma, the
saturated lattice L_new = ker Phi_n(sigma), and s = sqrt|det E|L_new|.
By Lemma 1 of research/notes/ab-realize.md (extended to K with class number one),
det_K H = -s (mod norms). Integer and Fraction arithmetic only.

Self-checks on every cover: Euler characteristic, one rotation cycle per vertex,
antisymmetry and unimodularity of the form, integrality of sigma, sigma^n = 1,
sigma preserves the form, rank of L_new, s^2 = |det|.
"""
from fractions import Fraction as Fr
from math import gcd, isqrt
from itertools import combinations_with_replacement
import sys

def cyclotomic(n):
    f = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            g = cyclotomic(d)
            q = [0] * (len(f) - len(g) + 1)
            r = f[:]
            for i in range(len(q) - 1, -1, -1):
                q[i] = r[i + len(g) - 1]
                for j, y in enumerate(g):
                    r[i + j] -= q[i] * y
            assert not any(r)
            f = q
    return f

def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
            for i in range(len(A))]
def transpose(A):
    return [list(r) for r in zip(*A)]
def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]
def det_frac(A):
    A = [[Fr(x) for x in r] for r in A]
    n, d = len(A), Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            if A[r][c]:
                t = A[r][c] / A[c][c]
                A[r] = [x - t * y for x, y in zip(A[r], A[c])]
    return d
def inverse_frac(A):
    n = len(A)
    M = [[Fr(x) for x in r] + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        piv = M[c][c]
        M[c] = [x / piv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c]:
                t = M[r][c]
                M[r] = [x - t * y for x, y in zip(M[r], M[c])]
    return [r[n:] for r in M]
def int_kernel(A):
    """Saturated integer kernel basis of A (m x k), as columns, by unimodular column ops."""
    m, k = len(A), len(A[0])
    W = [r[:] for r in A] + identity(k)          # (m + k) x k
    col = 0
    for row in range(m):
        # gcd-reduce columns col..k-1 on this row
        while True:
            nz = [c for c in range(col, k) if W[row][c] != 0]
            if len(nz) <= 1:
                break
            c0 = min(nz, key=lambda c: abs(W[row][c]))
            for c in nz:
                if c != c0:
                    q = W[row][c] // W[row][c0]
                    for r in range(m + k):
                        W[r][c] -= q * W[r][c0]
        nz = [c for c in range(col, k) if W[row][c] != 0]
        if nz:
            c0 = nz[0]
            for r in range(m + k):
                W[r][col], W[r][c0] = W[r][c0], W[r][col]
            col += 1
    return [[W[m + i][c] for c in range(col, k)] for i in range(k)]

def cover(n, a):
    N = len(a)
    assert sum(a) % n == 0 and all(x % n for x in a) and gcd(n, *a) == 1
    g = [gcd(n, x) for x in a]
    S = [sum(a[j + 1:]) % n for j in range(N)]       # S[N-1] = 0
    vid = {}
    for i in range(N):
        for r in range(g[i]):
            vid[(i, r)] = len(vid)
    eid = {(j, k): j * n + k for j in range(N) for k in range(n)}
    start = {eid[(j, k)]: vid[(j, k % g[j])] for j in range(N) for k in range(n)}
    end = {eid[(j, k)]: vid[((j + 1) % N, k % g[(j + 1) % N])] for j in range(N) for k in range(n)}
    faces = []
    for k in range(n):                                # upper sheets, edges traversed forward
        faces.append([(eid[(j, k)], 1) for j in range(N)])
    for m_ in range(n):                               # lower sheets, traversed backward
        faces.append([(eid[(j, (m_ - S[j]) % n)], -1) for j in range(N - 1, -1, -1)])
    V, E, F = len(vid), N * n, 2 * n
    chi = V - E + F
    assert chi % 2 == 0
    genus = (2 - chi) // 2
    # rotation system: succ[h_out] = h_in at each face corner
    def h_arrive(e, s):
        return (e, 'end') if s == 1 else (e, 'start')
    def h_leave(e, s):
        return (e, 'start') if s == 1 else (e, 'end')
    succ = {}
    for f in faces:
        L = len(f)
        for t in range(L):
            ein, sin_ = f[t]
            eout, sout = f[(t + 1) % L]
            hi, ho = h_arrive(ein, sin_), h_leave(eout, sout)
            assert ho not in succ
            succ[ho] = hi
    def vert(h):
        e, side = h
        return start[e] if side == 'start' else end[e]
    seen = set()
    cycles_per_vertex = {}
    for h in succ:
        if h in seen:
            continue
        x, c = h, 0
        while x not in seen:
            seen.add(x)
            assert vert(x) == vert(h)
            x, c = succ[x], c + 1
        cycles_per_vertex[vert(h)] = cycles_per_vertex.get(vert(h), 0) + 1
    assert all(v == 1 for v in cycles_per_vertex.values()) and len(cycles_per_vertex) == V
    # tree-cotree decomposition
    adj = {v: [] for v in range(V)}
    for e in range(E):
        adj[start[e]].append((e, end[e], 1))
        adj[end[e]].append((e, start[e], -1))
    parent = {0: None}
    order = [0]
    for v in order:
        for e, w, s in adj[v]:
            if w not in parent:
                parent[w] = (e, v, s)
                order.append(w)
    tree = {p[0] for p in parent.values() if p}
    edge_faces = {}
    for fi, f in enumerate(faces):
        for e, s in f:
            edge_faces.setdefault(e, []).append(fi)
    fparent = {0: None}
    forder = [0]
    for fi in forder:
        for e, s in faces[fi]:
            if e in tree:
                continue
            other = [x for x in edge_faces[e] if x != fi][0]
            if other not in fparent:
                fparent[other] = e
                forder.append(other)
    cotree = {e for e in fparent.values() if e is not None}
    left = [e for e in range(E) if e not in tree and e not in cotree]
    assert len(left) == 2 * genus
    def tree_path(u, w):          # walk from u to w in the tree, as (edge, sign) list
        def to_root(x):
            p = []
            while parent[x]:
                e, px, s = parent[x]
                p.append((e, -s, x, px))   # step from x to px
                x = px
            return p
        pu, pw = to_root(u), to_root(w)
        nu = [x[2] for x in pu] + [0]
        nw = [x[2] for x in pw] + [0]
        common = next(x for x in nu if x in set(nw))
        up = []
        for e, s, x, px in pu:
            if x == common:
                break
            up.append((e, s))
        down = []
        for e, s, x, px in pw:
            if x == common:
                break
            down.append((e, -s))
        return up + down[::-1]
    def fundamental(e):
        return [(e, 1)] + tree_path(end[e], start[e])
    basis = [fundamental(e) for e in left]
    def chain(walk):
        c = {}
        for e, s in walk:
            c[e] = c.get(e, 0) + s
        return c
    def is_closed(walk):
        for t in range(len(walk)):
            e, s = walk[t]
            e2, s2 = walk[(t + 1) % len(walk)]
            v_end = end[e] if s == 1 else start[e]
            v_start = start[e2] if s2 == 1 else end[e2]
            if v_end != v_start:
                return False
        return True
    assert all(is_closed(w) for w in basis)
    def pairing(Achain, Bwalk):
        """E(A, B): A a cellular cycle, B a closed walk, via the left push-off of B."""
        tot = 0
        L = len(Bwalk)
        for t in range(L):
            ein, sin_ = Bwalk[t]
            eout, sout = Bwalk[(t + 1) % L]
            hi, ho = h_arrive(ein, sin_), h_leave(eout, sout)
            x = succ[ho]
            while x != hi:
                e, side = x
                coef = Achain.get(e, 0)
                if coef:
                    tot += coef * (1 if side == 'end' else -1)
                x = succ[x]
        return tot
    G = [[pairing(chain(A), B) for B in basis] for A in basis]
    r = len(basis)
    assert all(G[i][j] == -G[j][i] for i in range(r) for j in range(r))
    dG = det_frac(G)
    assert abs(dG) == 1, dG
    def sigma_walk(walk):
        out = []
        for e, s in walk:
            j, k = divmod(e, n)
            out.append((j * n + (k + 1) % n, s))
        return out
    Ginv = inverse_frac(G)
    P = [[pairing(chain(A), sigma_walk(B)) for B in basis] for A in basis]   # E(g_a, sigma g_b)
    M = [[Fr(0)] * r for _ in range(r)]
    for i in range(r):
        for j in range(r):
            M[i][j] = sum(Ginv[i][k] * P[k][j] for k in range(r))
    assert all(x.denominator == 1 for row in M for x in row)
    M = [[int(x) for x in row] for row in M]
    Mp = identity(r)
    for _ in range(n):
        Mp = matmul(Mp, M)
    assert Mp == identity(r)
    assert matmul(matmul(transpose(M), G), M) == G
    phi = cyclotomic(n)
    A = [[0] * r for _ in range(r)]
    Mp = identity(r)
    for c in phi:
        for i in range(r):
            for j in range(r):
                A[i][j] += c * Mp[i][j]
        Mp = matmul(Mp, M)
    K = int_kernel(A)
    rank = len(K[0]) if K and K[0] else 0
    Gn = matmul(matmul(transpose(K), G), K)
    d = det_frac(Gn)
    assert d.denominator == 1
    s = isqrt(abs(d.numerator))
    assert s * s == abs(d.numerator)
    return dict(genus=genus, rank_new=rank, s=s, G=G, M=M, K=K)

def val(x, p):
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v
def signature(n, a, inH):
    units = [j for j in range(1, n) if gcd(j, n) == 1]
    def frac(x):
        return x - (x.numerator // x.denominator)
    d = {j: -1 + sum(frac(Fr(-j * x, n)) for x in a) for j in units}
    return (sum(d[j] for j in units if inH(j)), sum(d[j] for j in units if not inH(j)))

def main():
    results = []
    # --- validation: Silaev's nonsplit families over Q(sqrt-3) (2 inert, 3 = N(sqrt-3)) ---
    inH3 = lambda n: (lambda j: j % 3 == 1)
    silaev_6 = [(1,1,1,3,4,4,5,5), (1,1,2,2,3,5,5,5), (1,1,2,3,4,4,4,5), (1,1,3,3,3,4,4,5),
                (1,2,2,2,3,4,5,5), (1,2,2,3,3,3,5,5), (1,2,2,3,4,4,4,4), (1,2,3,3,3,4,4,4),
                (1,3,3,3,3,3,4,4), (2,2,2,2,3,4,4,5), (2,2,2,3,3,3,4,5), (2,2,3,3,3,3,3,5)]
    cases = [(18, (1, 4, 4, 9))] + [(6, a) for a in silaev_6]
    for n, a in cases:
        sig = signature(n, a, inH3(n))
        out = cover(n, a)
        assert out['rank_new'] == 12 and sig[0] == sig[1] == 3, (n, a, sig, out)
        v2 = val(out['s'], 2)
        cls = 'nonsplit' if v2 % 2 else 'split'
        results.append(('Q(sqrt-3)', n, a, out['genus'], out['s'], v2, cls))
        print('VALIDATE n=%d a=%s genus=%d s=%d v2(s)=%d -> %s' % (n, a, out['genus'], out['s'], v2, cls))
        sys.stdout.flush()
    gate = all(r[-1] == 'nonsplit' for r in results)
    print('GATE (all thirteen reported nonsplit):', gate)

    # --- extra test data: rigid CM points over Q(sqrt-7) with n = 21, 42, N = 3 ---
    inH7 = lambda j: (j % 7) in (1, 2, 4)
    for n in (21, 42):
        seen = set()
        for a in combinations_with_replacement(range(1, n), 3):
            if sum(a) % n or gcd(n, *a) != 1:
                continue
            sig = signature(n, a, inH7)
            if sig != (3, 3):
                continue
            out = cover(n, a)
            assert out['rank_new'] == 12
            v3 = val(out['s'], 3)
            cls = 'nonsplit' if v3 % 2 else 'split'
            print('CM n=%d a=%s genus=%d s=%d v3(s)=%d -> %s' % (n, a, out['genus'], out['s'], v3, cls))
            sys.stdout.flush()
    print('all assertions passed')

if __name__ == '__main__':
    main()
