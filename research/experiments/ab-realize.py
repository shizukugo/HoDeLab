"""AB.1 exact checks. Run: python3 research/experiments/ab-realize.py

Integer and Fraction arithmetic only. The script checks finite statements used in
research/notes/ab-realize.md: norm forms, cyclotomic identities, signatures of
cyclic covers, Chevalley-Weil multiplicities for F21 covers, and prime supports.
It does not compute lattices of curves; the lattice arguments are in the note.
"""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement, product
from math import gcd, isqrt

# ---------- A. Norm forms of the two fields ----------------------------------
def represented(form, n):
    """Exact search: does the positive definite binary form represent n?"""
    hits = []
    for b in range(-isqrt(4 * n) - 1, isqrt(4 * n) + 2):
        for a in range(-isqrt(4 * n) - 2, isqrt(4 * n) + 3):
            if form(a, b) == n:
                hits.append((a, b))
    return hits

norm7 = lambda a, b: a * a + a * b + 2 * b * b       # N(a + b(1+sqrt-7)/2)
norm2 = lambda a, b: a * a + 2 * b * b               # N(a + b sqrt-2)
def legendre(a, p):
    r = pow(a % p, (p - 1) // 2, p)
    return -1 if r == p - 1 else r
table = {}
for name, form, D in [('Q(sqrt-7)', norm7, -7), ('Q(sqrt-2)', norm2, -8)]:
    for p in [2, 3, 5, 7, 11, 13]:
        rep = represented(form, p)
        table[(name, p)] = bool(rep)
        print(name, 'prime', p, 'is a norm of an integer:', bool(rep), rep[:1])
assert table[('Q(sqrt-7)', 2)] and table[('Q(sqrt-7)', 7)]
assert not table[('Q(sqrt-7)', 3)] and not table[('Q(sqrt-7)', 5)]
assert legendre(-7, 3) == -1 and legendre(-7, 5) == -1          # 3, 5 inert
assert table[('Q(sqrt-2)', 2)] and table[('Q(sqrt-2)', 3)]
assert not table[('Q(sqrt-2)', 5)] and not table[('Q(sqrt-2)', 7)]
assert legendre(-2, 5) == -1 and legendre(-2, 7) == -1          # 5, 7 inert

# ---------- B. Cyclotomic identities -----------------------------------------
def pmul(f, g):
    h = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            h[i + j] += x * y
    return h
def pmod(f, m):                 # m monic
    f = f[:]
    while len(f) >= len(m):
        c = f[-1]
        if c:
            for i in range(len(m)):
                f[len(f) - len(m) + i] -= c * m[i]
        f.pop()
    while f and f[-1] == 0:
        f.pop()
    return f
def cyclotomic(n):
    f = [-1] + [0] * (n - 1) + [1]                 # x^n - 1
    for d in range(1, n):
        if n % d == 0:
            g = cyclotomic(d)
            q = [0] * (len(f) - len(g) + 1)        # exact division
            r = f[:]
            for i in range(len(q) - 1, -1, -1):
                q[i] = r[i + len(g) - 1]
                for j, y in enumerate(g):
                    r[i + j] -= q[i] * y
            assert not any(r)
            f = q
    return f
P7, P8 = cyclotomic(7), cyclotomic(8)
eta = [0, 1, 1, 0, 1]                              # zeta + zeta^2 + zeta^4
s7 = [1, 2, 2, 0, 2]                               # 2*(1+zeta+zeta^2+zeta^4) - 1
assert pmod(pmul(s7, s7), P7) == [-7]              # it is sqrt(-7), so O_K in Z[zeta7]
def padd(*fs):
    L = max(map(len, fs))
    return [sum(f[i] if i < len(f) else 0 for f in fs) for i in range(L)]
assert pmod(padd(pmul(eta, eta), eta, [2]), P7) == []
s2 = [0, 1, 0, 1]                                  # zeta8 + zeta8^3
assert pmod(pmul(s2, s2), P8) == [-2]              # sqrt(-2) in Z[zeta8]
print('O_K inside Z[zeta_n] for n=7, 8: checked; class-sum eta satisfies eta^2+eta+2=0')

# ---------- C. Cyclic covers whose new part is a sixfold with K-action --------
def phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)
def frac(x):
    return x - (x.numerator // x.denominator)
def cyclotomic_value_at_1(m):
    return sum(cyclotomic(m))
def norm_one_minus_zeta(n, a):                     # N_{Q(zeta_n)/Q}(1 - zeta_n^a)
    m = n // gcd(n, a)
    return cyclotomic_value_at_1(m) ** (phi(n) // phi(m))
def prime_factors(x):
    ps, d = set(), 2
    while d * d <= x:
        while x % d == 0:
            ps.add(d)
            x //= d
        d += 1
    if x > 1:
        ps.add(x)
    return ps

fields = {'Q(sqrt-7)': lambda n, j: n % 7 == 0 and (j % 7) in (1, 2, 4),
          'Q(sqrt-2)': lambda n, j: n % 8 == 0 and (j % 8) in (1, 3),
          'Q(i)':      lambda n, j: n % 4 == 0 and (j % 4) == 1}
summary = {}
for n in range(3, 61):
    f = phi(n)
    if 12 % f or f == 1:
        continue
    N = 2 + 12 // f
    for K, inH in [(k, v) for k, v in fields.items() if k != 'Q(i)']:
        if not any(inH(n, j) for j in range(1, n) if gcd(j, n) == 1):
            continue
        total = weil = 0
        primes = set()
        for a in combinations_with_replacement(range(1, n), N):
            if sum(a) % n or gcd(n, gcd(*a)) != 1:
                continue
            total += 1
            units = [j for j in range(1, n) if gcd(j, n) == 1]
            d = {j: -1 + sum(frac(Fr(-j * x, n)) for x in a) for j in units}
            assert all(v.denominator == 1 and 0 <= v <= N - 2 for v in d.values())
            assert sum(d.values()) == 6
            sigK = sum(d[j] for j in units if inH(n, j))
            if sigK != 3:
                continue
            weil += 1
            NL = 1
            for x in a:
                NL *= norm_one_minus_zeta(n, x)
            primes |= prime_factors(NL) | prime_factors(n)
            gauss = 'Q(i)' if fields['Q(i)'](n, 1) and sum(
                d[j] for j in units if fields['Q(i)'](n, j)) == 3 else ''
            if gauss:
                summary.setdefault((n, K, 'also Gaussian Weil'), 0)
                summary[(n, K, 'also Gaussian Weil')] += 1
        if total:
            rigid = 'CM, rigid (N=3)' if N == 3 else f'{N - 3}-dimensional family'
            allnorm = all(table[(K, p)] for p in primes)
            summary[(n, K)] = (N, rigid, total, weil, sorted(primes), allnorm)
for k, v in sorted(summary.items(), key=str):
    print('cyclic', k, v)
for (n, K), v in [(k, v) for k, v in summary.items() if len(k) == 2]:
    if v[3] and v[0] >= 4:             # positive-dimensional families only
        assert v[5], (n, K)            # every prime in the support is a norm: split
    if v[3] and v[0] == 3:
        print('rigid CM point, outside the family search:', n, K, 'support', v[4])
assert summary[(7, 'Q(sqrt-7)')][3] > 0 and summary[(14, 'Q(sqrt-7)')][3] > 0
assert summary[(8, 'Q(sqrt-2)')][3] > 0

# ---------- D. Frobenius group F21 = <a, b | a^7, b^3, b a b^-1 = a^2> ------------
def mul(x, y):                       # x = a^k b^e
    (k, e), (l, f) = x, y
    return ((k + l * pow(2, e, 7)) % 7, (e + f) % 3)
G = [(k, e) for k in range(7) for e in range(3)]
I = (0, 0)
def order(x):
    y, n = x, 1
    while y != I:
        y, n = mul(y, x), n + 1
    return n
def generated(gens):
    S, frontier = {I}, [I]
    while frontier:
        x = frontier.pop()
        for g in gens:
            y = mul(x, g)
            if y not in S:
                S.add(y)
                frontier.append(y)
    return len(S)
QR = {1, 2, 4}
def rho_exponents(x):
    """Eigenvalues of rho(x) as fractions in [0,1): e^{2 pi i t}."""
    k, e = x
    if e == 0:
        return [Fr((k * c) % 7, 7) for c in (1, 2, 4)]
    return [Fr(0), Fr(1, 3), Fr(2, 3)]       # trace 0 and rho(x)^3 = 1
def fixed_dim(x):
    return sum(1 for t in rho_exponents(x) if t == 0)
def mu(tup, conj=False):
    s = Fr(-3)
    for x in tup:
        for t in rho_exponents(x):
            s += frac(-t) if conj else t
    return s
assert all(order(x) in (1, 3, 7) for x in G) and len(G) == 21
results = []
for n7, n3 in [(a, b) for a in range(0, 5) for b in range(0, 7)]:
    m_rho = -6 + 3 * n7 + 2 * n3
    if m_rho != 6:
        continue
    o7 = [x for x in G if order(x) == 7]
    o3 = [x for x in G if order(x) == 3]
    found = {}
    for first in product(o7, repeat=n7):
        for mid in product(o3, repeat=max(n3 - 1, 0)):
            pre = I
            for x in first + mid:
                pre = mul(pre, x)
            last = [x for x in o3 if mul(pre, x) == I]
            if not last:
                continue
            tup = first + mid + (last[0],)
            if generated(tup) != 21:
                continue
            key = tuple(sorted('QR' if x[0] in QR else 'NR' for x in first))
            if key not in found:
                found[key] = tup
    for key, tup in sorted(found.items()):
        r = len(tup)
        twog_minus_2 = -2 * 21 + sum(21 - 21 // order(x) for x in tup)
        g = twog_minus_2 // 2 + 1
        g_quot = n3 - 2                     # Z/3 cover of P^1 with n3 branch points
        a_, b_ = mu(tup), mu(tup, True)
        assert a_ + b_ == m_rho == -6 + sum(3 - fixed_dim(x) for x in tup)
        assert 2 * g == 2 * 3 * m_rho + 2 * g_quot
        results.append(((n7, n3), key, r - 3, g, g_quot, (int(a_), int(b_))))
for row in results:
    print('F21 branch type (n7,n3)=%s order-7 classes=%s family dim=%d g(C)=%d g(C/Z7)=%d '
          'rho-signature=%s' % row)
assert any(row[-1] == (3, 3) for row in results if row[0] == (0, 6))
assert any(row[-1] == (3, 3) for row in results if row[0] == (2, 3))
print('3 divides |F21| and is inert in Q(sqrt-7):', 21 % 3 == 0 and not table[('Q(sqrt-7)', 3)])
print('all assertions passed')
