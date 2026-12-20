"""AE.1 exact invariants of Silaev's nonsplit Q(sqrt-3) Weil sixfold data and of the two targets.

Run: python3 research/experiments/ae1-invariants.py > research/experiments/ae1-invariants.out

Reuses cover() of ac-validate.py (cell model of y^n = prod (x - b_i)^{a_i}: integral H_1 basis,
intersection form G, deck matrix M with sigma(g_b) = sum_k M[k][b] g_k, saturated kernel bases).
Integer and Fraction arithmetic only. Every printed number is computed here; asserts stop the run
on any inconsistency.

Conventions.
- d_j = -1 + sum_i <-j a_i / n> is the dimension of the zeta^j-eigenspace of H^0(Omega^1)
  (Moonen 2010, (3.2.2)); the same formula as signature() in ac-validate.py.
- K = Q(sqrt-3). On a sigma-stable sublattice where tau (a power of sigma) acts as a primitive cube
  root of unity, delta = 2 tau + 1 satisfies delta^2 = -3 and gives the K-action.
- h(x, y) = E(delta x, y) + sqrt(-3) E(x, y) (van Geemen / Silaev §2), K-linear in x, Hermitian.
  For K-dimension 2m the structure is split iff det_K h = (-1)^m modulo norms from K.
- q in Q^* is a norm from K iff q > 0 and the Hilbert symbols (q, -3)_p = 1 for all primes p.
"""
import importlib.util
import os
import sys
from fractions import Fraction as Fr
from math import gcd
from itertools import permutations

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('acv', os.path.join(HERE, 'ac-validate.py'))
acv = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(acv)
cover, matmul, transpose, identity = acv.cover, acv.matmul, acv.transpose, acv.identity
cyclotomic, int_kernel = acv.cyclotomic, acv.int_kernel

SILAEV_6 = [(1,1,1,3,4,4,5,5), (1,1,2,2,3,5,5,5), (1,1,2,3,4,4,4,5), (1,1,3,3,3,4,4,5),
            (1,2,2,2,3,4,5,5), (1,2,2,3,3,3,5,5), (1,2,2,3,4,4,4,4), (1,2,3,3,3,4,4,4),
            (1,3,3,3,3,3,4,4), (2,2,2,2,3,4,4,5), (2,2,2,3,3,3,4,5), (2,2,3,3,3,3,3,5)]
SILAEV = [(18, (1, 4, 4, 9))] + [(6, a) for a in SILAEV_6]
T1 = (18, (1, 4, 4, 9))
T2 = (6, (1, 3, 3, 3, 3, 3, 4, 4))

# ---------------------------------------------------------------- arithmetic helpers
def frac(x):
    return x - (x.numerator // x.denominator)

def dj(n, a, j):
    if all((j * x) % n == 0 for x in a):
        return 0
    return -1 + sum(frac(Fr(-j * x, n)) for x in a)

def units(n):
    return [j for j in range(1, n) if gcd(j, n) == 1]

def order(j, n):
    return n // gcd(j, n)

def genus(n, a):
    """Genus of the normalization of y^n = prod (x-b_i)^{a_i}, assumed connected."""
    assert gcd(n, *a) == 1 and sum(a) % n == 0
    t = -2 * n + sum(n - gcd(n, x) for x in a)
    assert t % 2 == 0
    return t // 2 + 1

def canon(n, a):
    """Canonical representative of a datum modulo permutations and units of Z/n."""
    return min(tuple(sorted((u * x) % n for x in a)) for u in units(n))

def schoen_simple(n, a):
    """Schoen 1988, p.11: the tuple splits into pairs {alpha, -alpha}."""
    c = {}
    for x in a:
        c[x % n] = c.get(x % n, 0) + 1
    for x, m in c.items():
        if (2 * x) % n == 0:
            if m % 2:
                return False
        elif c.get((-x) % n, 0) != m:
            return False
    return True

def datum_symmetries(n, a):
    """Permutations pi of the branch points with a o pi = u a for a unit u (as a list of pairs)."""
    out = []
    N = len(a)
    for p in permutations(range(N)):
        for u in units(n):
            if all(a[p[i]] % n == (u * a[i]) % n for i in range(N)):
                out.append((p, u))
                break
    return out

def factor(m):
    m, f, p = abs(m), {}, 2
    while p * p <= m:
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
        p += 1
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f

def legendre(a, p):
    r = pow(a % p, (p - 1) // 2, p)
    return -1 if r == p - 1 else r

def hilbert_int(a, b, p):
    """Hilbert symbol (a, b)_p for nonzero integers a, b and a prime p."""
    def split(x):
        v = 0
        while x % p == 0:
            x //= p
            v += 1
        return v, x
    al, u = split(a)
    be, v = split(b)
    if p == 2:
        eps = lambda x: ((x - 1) // 2) % 2
        om = lambda x: ((x * x - 1) // 8) % 2
        e = (eps(u) * eps(v) + al * om(v) + be * om(u)) % 2
        return -1 if e else 1
    s = -1 if (al * be * ((p - 1) // 2)) % 2 else 1
    return s * (legendre(u, p) ** be) * (legendre(v, p) ** al)

def is_norm_K3(q):
    """q in Q^*: is q a norm from Q(sqrt-3)?"""
    q = Fr(q)
    if q <= 0:
        return False
    primes = set(factor(q.numerator)) | set(factor(q.denominator)) | {2, 3}
    return all(hilbert_int(q.numerator, -3, p) * hilbert_int(q.denominator, -3, p) == 1 for p in primes)

def same_class(q1, q2):
    return is_norm_K3(Fr(q1) / Fr(q2))

def class_label(q):
    """Representative of q modulo norms among small candidates."""
    for r in (1, -1, 2, -2, 5, -5, 10, -10, 7, -7):
        if same_class(q, r):
            return r
    return None

# ---------------------------------------------------------------- linear algebra over Q and K
def rank_q(rows):
    A = [[Fr(x) for x in r] for r in rows]
    rk, cols = 0, len(A[0]) if A else 0
    for c in range(cols):
        p = next((i for i in range(rk, len(A)) if A[i][c] != 0), None)
        if p is None:
            continue
        A[rk], A[p] = A[p], A[rk]
        for i in range(len(A)):
            if i != rk and A[i][c] != 0:
                t = A[i][c] / A[rk][c]
                A[i] = [x - t * y for x, y in zip(A[i], A[rk])]
        rk += 1
    return rk

def matvec(A, v):
    return [sum(A[i][k] * v[k] for k in range(len(v))) for i in range(len(A))]

def bil(G, x, y):
    return sum(x[i] * G[i][j] * y[j] for i in range(len(x)) for j in range(len(y)) if G[i][j])

def kmul(x, y):
    return (x[0] * y[0] - 3 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

def kinv(x):
    nrm = x[0] * x[0] + 3 * x[1] * x[1]
    return (x[0] / nrm, -x[1] / nrm)

def kdet(H):
    n = len(H)
    A = [[(Fr(a), Fr(b)) for a, b in r] for r in H]
    d = (Fr(1), Fr(0))
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != (0, 0)), None)
        if p is None:
            return (Fr(0), Fr(0))
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = (-d[0], -d[1])
        d = kmul(d, A[c][c])
        inv = kinv(A[c][c])
        for r in range(c + 1, n):
            if A[r][c] != (0, 0):
                t = kmul(A[r][c], inv)
                A[r] = [(x[0] - kmul(t, y)[0], x[1] - kmul(t, y)[1]) for x, y in zip(A[r], A[c])]
    return d

def matpow(M, e):
    P = identity(len(M))
    for _ in range(e):
        P = matmul(P, M)
    return P

def poly_at(M, coeffs):
    r = len(M)
    A = [[0] * r for _ in range(r)]
    P = identity(r)
    for c in coeffs:
        for i in range(r):
            for j in range(r):
                A[i][j] += c * P[i][j]
        P = matmul(P, M)
    return A

def part_basis(M, e):
    """Saturated integral basis (columns) of ker Phi_e(sigma) on H_1."""
    K = int_kernel(poly_at(M, cyclotomic(e)))
    return [list(col) for col in zip(*K)] if K and K[0] else []

def hermitian_det(G, M, basis, tau_power):
    """det_K of h on the span of basis, with K acting by delta = 2 sigma^tau_power + 1."""
    T = matpow(M, tau_power)
    r = len(G)
    D = [[2 * T[i][j] + (1 if i == j else 0) for j in range(r)] for i in range(r)]
    for v in basis:
        dv = matvec(D, v)
        assert matvec(D, dv) == [-3 * x for x in v], 'delta^2 != -3 on the part'
    chosen, span = [], []
    for v in basis:
        trial = span + [v, matvec(D, v)]
        if rank_q(trial) == len(trial):
            chosen.append(v)
            span = trial
    assert 2 * len(chosen) == len(basis)
    Hm = [[(bil(G, matvec(D, x), y), bil(G, x, y)) for y in chosen] for x in chosen]
    for i in range(len(chosen)):
        for j in range(len(chosen)):
            assert Hm[i][j][0] == Hm[j][i][0] and Hm[i][j][1] == -Hm[j][i][1], 'not Hermitian'
    d = kdet(Hm)
    assert d[1] == 0, 'det_K h not rational'
    return d[0], len(chosen)

def snf_diag(A):
    """Smith normal form diagonal of an integer matrix."""
    A = [r[:] for r in A]
    m, n = len(A), len(A[0])
    diag = []
    t = 0
    while t < min(m, n):
        nz = [(abs(A[i][j]), i, j) for i in range(t, m) for j in range(t, n) if A[i][j]]
        if not nz:
            break
        _, i, j = min(nz)
        A[t], A[i] = A[i], A[t]
        for r in A:
            r[t], r[j] = r[j], r[t]
        done = False
        while not done:
            done = True
            for i in range(t + 1, m):
                q = A[i][t] // A[t][t]
                if q:
                    A[i] = [x - q * y for x, y in zip(A[i], A[t])]
                if A[i][t]:
                    A[t], A[i] = A[i], A[t]
                    done = False
            for j in range(t + 1, n):
                q = A[t][j] // A[t][t]
                if q:
                    for r in A:
                        r[j] -= q * r[t]
                if A[t][j]:
                    for r in A:
                        r[t], r[j] = r[j], r[t]
                    done = False
            if done:
                bad = [(i, j) for i in range(t + 1, m) for j in range(t + 1, n) if A[i][j] % A[t][t]]
                if bad:
                    i, j = bad[0]
                    A[t] = [x + y for x, y in zip(A[t], A[i])]
                    done = False
        diag.append(abs(A[t][t]))
        t += 1
    return diag

# ---------------------------------------------------------------- orbifold overgroups (Singerman-type test)
def partitions(k, maxpart=None):
    if maxpart is None:
        maxpart = k
    if k == 0:
        yield []
        return
    for p in range(min(k, maxpart), 0, -1):
        for rest in partitions(k - p, p):
            yield [p] + rest

def signatures4(target):
    """Sorted 4-tuples (m1<=..<=m4), m_i >= 2, with sum (1 - 1/m_i) - 2 == target."""
    out = []
    def rec(prefix, lo, c, R):        # R = remaining sum of 1/m over c terms, m >= lo
        if c == 0:
            if R == 0:
                out.append(tuple(prefix))
            return
        if R <= 0:
            return
        m0 = max(lo, -(-R.denominator // R.numerator))      # 1/m <= R
        m1 = (c * R.denominator) // R.numerator             # c/m >= R
        for m in range(m0, m1 + 1):
            rec(prefix + [m], m, c - 1, R - Fr(1, m))
    rec([], 2, 4, 4 - (2 + target))
    return out

def overgroups(cone):
    """Finite-index orbifold covers P^1(cone) -> P^1(cone'), index >= 2, both with 4 cone points.
    Necessary conditions: Riemann-Hurwitz for the orbifold Euler characteristic and for the
    underlying degree-k map (all ramification over cone points, indices dividing the orders),
    and the cone orders of the cover equal to `cone`."""
    mu = -2 + sum(1 - Fr(1, m) for m in cone)
    sols = []
    for k in range(2, int(mu / Fr(1, 6)) + 1):
        for sig in signatures4(mu / k):
            fibres = []
            for m in sig:
                fibres.append([p for p in partitions(k) if all(m % e == 0 for e in p)])
            def rec(i, acc_cones, acc_pts):
                if i == 4:
                    if acc_pts == 2 * k + 2 and sorted(acc_cones) == sorted(cone):
                        sols.append((k, sig))
                    return
                for p in fibres[i]:
                    cones = [sig[i] // e for e in p if e < sig[i]]
                    if len(acc_cones) + len(cones) > len(cone):
                        continue
                    rec(i + 1, acc_cones + cones, acc_pts + len(p))
            rec(0, [], 0)
    return mu, sols

# ---------------------------------------------------------------- main
def main():
    print('AE.1 invariants. Field K = Q(sqrt-3). All data from Silaev Table 1 / Thm B (as used in AC.1).')
    print()
    print('== Census of the thirteen data ==')
    fam = {}
    rows = []
    for n, a in SILAEV:
        g = genus(n, a)
        N = len(a)
        cones = tuple(n // gcd(n, x) for x in a)
        c = canon(n, a)
        fam.setdefault(c, []).append(a)
        sym = datum_symmetries(n, a)
        c3 = sum(1 for x in a if x == n // 2) if n == 6 else None
        rows.append((n, a, g, N - 3, cones, schoen_simple(n, a), len(sym), c3))
        print('DATUM n=%d a=%s genus=%d family_dim=%d cone_orders=%s schoen_simple=%s '
              'datum_symmetries=%d count_of_3=%s family_class=%s'
              % (n, a, g, N - 3, cones, schoen_simple(n, a), len(sym), c3, c))
        if n == 6:
            assert c3 % 2 == 1          # Silaev Cor. 1.1(2): nonsplit iff an odd number of 3's
    print('GEOMETRIC_FAMILIES (classes modulo S_N and (Z/n)^*): %d' % len(fam))
    for c, members in sorted(fam.items()):
        print('  FAMILY %s <- %s' % (c, members))
    # Silaev Prop. 3.1 counts 36 Weil-type families for (N; n) = (8; 3, 4, 6). Recount both conventions.
    from itertools import combinations_with_replacement
    tot_sn, tot_units = 0, 0
    per = []
    for n in (3, 4, 6):
        data = [a for a in combinations_with_replacement(range(1, n), 8)
                if sum(a) % n == 0 and gcd(n, *a) == 1 and dj(n, a, 1) == 3]
        classes = {canon(n, a) for a in data}
        per.append((n, len(data), len(classes)))
        tot_sn += len(data)
        tot_units += len(classes)
    print('N8_WEIL_DATA (n, count modulo S_8, count modulo S_8 x units): %s; totals %d and %d '
          '(Silaev Prop. 3.1 states 36 "up to the action of S_N and of (Z/n)^*")' % (per, tot_sn, tot_units))
    print()

    for name, (n, a) in (('T1', T1), ('T2', T2)):
        print('== %s: n=%d a=%s ==' % (name, n, a))
        out = cover(n, a)
        G, M = out['G'], out['M']
        g = out['genus']
        assert g == genus(n, a)
        N = len(a)
        print('GENUS %d  N=%d  family_dim=%d  cone_orders=%s' % (g, N, N - 3, tuple(n // gcd(n, x) for x in a)))
        print('HODGE d_j (j: d_j, d_{n-j}):', ', '.join('%d:(%s,%s)' % (j, dj(n, a, j), dj(n, a, n - j))
                                                         for j in range(1, n // 2 + 1)))
        # isogeny decomposition by character order
        total = 0
        for e in sorted(d for d in range(2, n + 1) if n % d == 0):
            dim = sum(dj(n, a, j) for j in range(1, n) if order(j, n) == e)
            B = part_basis(M, e)
            assert len(B) == 2 * dim, (e, len(B), dim)
            total += dim
            q = [x % e for x in a]
            qd = [x for x in q if x]
            if qd:
                gq = gcd(e, *qd)
                qdesc = 'quotient C/<sigma^%d>: Z/%d-cover with exponents %s (%d branch points%s)' % (
                    e, e, tuple(qd), len(qd), ', rigid' if len(qd) <= 3 else '')
                if gq != 1:
                    qdesc += ' [disconnected]'
            else:
                qdesc = 'trivial quotient'
            print('PART order=%d dim=%d lattice_rank=%d %s' % (e, dim, len(B), qdesc))
        assert total == g
        # the Weil sixfold factor = new part
        B = part_basis(M, n)
        assert len(B) == 12
        En = [[bil(G, x, y) for y in B] for x in B]
        el = snf_diag(En)
        print('NEWPART rank=12 dim=6; polarization elementary divisors (SNF of E on the saturated new lattice): %s'
              % el)
        tau = n // 3
        det, kd = hermitian_det(G, M, B, tau)
        sgn = (-1) ** (kd // 2)
        print('HERMITIAN K-dim=%d det_K h=%s class=%s split=%s (Lemma 1 via s=%d gives -s, same class: %s)'
              % (kd, det, class_label(det), same_class(det, sgn), out['s'], same_class(det, -out['s'])))
        assert not same_class(det, sgn) and same_class(det, -out['s'])
        Ksig = (int(sum(dj(n, a, j) for j in units(n) if j % 3 == 1)), int(sum(dj(n, a, j) for j in units(n) if j % 3 == 2)))
        Lpairs = sorted({tuple(sorted((j, n - j))) for j in units(n)})
        print('SIGNATURE K=%s; over L=Q(zeta_%d) by conjugate pairs: %s'
              % (Ksig, n, ', '.join('{%d,%d}:(%s,%s)' % (p, q, dj(n, a, p), dj(n, a, q)) for p, q in Lpairs)))
        dimS = sum(dj(n, a, j) * dj(n, a, n - j) for j in range(1, n) if (2 * j) % n) // 2
        if n % 2 == 0:
            k = dj(n, a, n // 2)
            dimS += k * (k + 1) // 2
        dimS_new = sum(dj(n, a, j) * dj(n, a, n - j) for j in units(n)) // 2
        print('MOONEN (3.3.1): dim S(mu_n) = %d versus N-3 = %d (special iff equal, (3.3.2)); '
              'new part alone: sum over unit pairs d_j d_-j = %d' % (dimS, N - 3, dimS_new))
        # generic automorphism group
        cones = tuple(n // gcd(n, x) for x in a)
        if N == 4:
            mu, sols = overgroups(cones)
            print('AUT generic: orbifold Euler mu=%s; 4-cone overgroups of index>=2 satisfying the necessary '
                  'covering conditions: %s' % (mu, sols if sols else 'none'))
            assert not sols
        else:
            mu = -2 + sum(1 - Fr(1, m) for m in cones)
            mu_min = -2 + Fr(N, 2)
            print('AUT generic: mu=%s; an overgroup with the same Teichmueller dimension has >= %d cone points, '
                  'so mu\' >= %s and index <= %s < 2' % (mu, N, mu_min, mu / mu_min))
            assert mu / mu_min < 2
        sym = datum_symmetries(n, a)
        moved = sorted({i for p, u in sym for i in range(N) if p[i] != i})
        print('DATUM_SYMMETRIES count=%d units_used=%s moved_points=%s (permutations pi with a o pi = u a)'
              % (len(sym), sorted({u for p, u in sym}), moved))
        print()

    # special member of T1 with an extra automorphism (x, y) -> (-x, zeta_36 y) at t = -1
    n, a = T1
    # quotient by the order-36 group: branch points x=0 (order 36), x=inf (order 4), x=+-1 -> one point (order 9)
    sig = (4, 9, 36)
    g36 = Fr(36, 2) * (-2 + sum(1 - Fr(1, m) for m in sig)) + 1
    print('T1_SPECIAL t=-1: y^18 = x (x^2-1)^4 has the automorphism (x,y) -> (-x, zeta_36 y) of order 36 '
          '(its square is sigma); quotient signature (0;%s), Riemann-Hurwitz genus %s (expected %d): rigid, CM.'
          % (','.join(map(str, sig)), g36, genus(n, a)))
    assert g36 == genus(n, a)
    print('all assertions passed')

if __name__ == '__main__':
    main()
