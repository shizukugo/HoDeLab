"""AE.3 exact structure checks on the targets T1 = (18;1,4,4,9) and T2 = (6;1,3,3,3,3,3,4,4).

Run: python3 research/experiments/ae3-structure.py > research/experiments/ae3-structure.out

Imports the helpers of ae1-invariants.py (which imports cover() from ac-validate.py).
Fraction/integer arithmetic only; asserts stop the run on any inconsistency.

Part 1. The finite steps of Silaev's algebraicity argument (Zenodo 25101941, Prop. 5.1-5.3):
  Fermat characters, Hodge types, inductive-structure splittings, Hodge-pair matchings (T1)
  and decompositions into Hodge sub-characters of even length (all twelve n = 6 rows, T2 included).
  Conventions (Shioda-Katsura): a character alpha = (alpha_0..alpha_{r+1}) of the Fermat variety X^r_n
  (all alpha_i != 0 mod n, sum = 0 mod n) spans a line of type (p, r-p), p = sum <alpha_i/n> - 1.
  A curve character is holomorphic iff sum <alpha_i/n> = 1. alpha, beta form a Hodge pair iff for every
  unit u exactly one of u.alpha, u.beta is holomorphic.
Part 2. Two-point collisions (stable limits of the Hurwitz families): local monodromy type on the new
  part, components of the admissible cover, dual graph, toric and abelian parts of the limit of the
  new part, and the hermitian discriminants of the abelian parts (computed from their own lattices).
Part 3. Witt index of the nonsplit (3,3) form, and pairing with Weil surfaces into split eightfolds.
"""
import importlib.util
import os
from fractions import Fraction as Fr
from math import gcd
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('ae1', os.path.join(HERE, 'ae1-invariants.py'))
ae1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ae1)
frac, dj, units, cover, part_basis = ae1.frac, ae1.dj, ae1.units, ae1.cover, ae1.part_basis
hermitian_det, is_norm_K3, same_class, class_label = ae1.hermitian_det, ae1.is_norm_K3, ae1.same_class, ae1.class_label
T1, T2, SILAEV_6 = ae1.T1, ae1.T2, ae1.SILAEV_6

def fsum(n, alpha):
    return sum(frac(Fr(x % n, n)) for x in alpha)

def holomorphic(n, alpha):
    return fsum(n, alpha) == 1

def hodge_pair(n, al, be):
    return all(holomorphic(n, [u * x for x in al]) != holomorphic(n, [u * x for x in be]) for u in units(n))

def is_hodge_block(n, blk):
    """Character of a Fermat variety of even dimension len(blk)-2 is of type (m,m) for all conjugates."""
    L = len(blk)
    return L % 2 == 0 and sum(blk) % n == 0 and all(x % n for x in blk) and \
        all(fsum(n, [u * x for x in blk]) == Fr(L, 2) for u in units(n))

def perfect_matchings(items):
    if not items:
        yield []
        return
    a = items[0]
    for i in range(1, len(items)):
        rest = items[1:i] + items[i + 1:]
        for m in perfect_matchings(rest):
            yield [(a, items[i])] + m

def set_partitions(seq):
    if not seq:
        yield []
        return
    first, rest = seq[0], seq[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p

def genus_any(n, D):
    """Total genus data of the normalization of y^n = prod (x-b)^{D}: list of component genera."""
    D = [x % n for x in D if x % n]
    if not D:
        return [0] * n                      # n copies of P^1
    g0 = gcd(n, *D)
    m = n // g0
    Dm = [x // g0 for x in D]
    t = -2 * m + sum(m - gcd(m, x) for x in Dm)
    return [t // 2 + 1] * g0

def part1():
    print('== Part 1: finite steps of Silaev Prop. 5.1-5.3 ==')
    n, a = T1
    J = [j for j in units(n) if j % 3 == 1]
    print('T1: Gamma_K-coset J = %s (units fixing sqrt-3)' % J)
    assert J == [1, 7, 13]
    tot = 0
    chars = {}
    for j in J:
        ja = tuple((j * x) % n for x in a)
        p = fsum(n, ja) - 1
        h10 = sum(frac(Fr(j * x, n)) for x in a) - 1        # Silaev §3: h^{1,0} on V_j
        assert p == h10
        tot += p
        chars[j] = ja
        print('  j=%d Fermat surface character ja=%s type (%s,%s) = type of wedge^2 V_j' % (j, ja, p, 2 - p))
    assert tot == 3
    # all inductive-structure splittings and all perfect matchings into Hodge pairs
    splits = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    good = []
    for choice in product(range(3), repeat=3):
        curve = []
        ok = True
        for j, s in zip(J, choice):
            (i1, i2), (k1, k2) = splits[s]
            ja = chars[j]
            c = (-(ja[i1] + ja[i2])) % n
            if c == 0:
                ok = False
                break
            curve += [(ja[i1], ja[i2], c), (ja[k1], ja[k2], (-c) % n)]
        if not ok:
            continue
        for m in perfect_matchings(curve):
            if all(hodge_pair(n, x, y) for x, y in m):
                good.append((choice, m))
    print('  splitting choices x perfect matchings with all pairs Hodge pairs (for every unit u): %d; '
          'distinct splitting choices among them: %d of 27; matchings per choice: %s'
          % (len(good), len({c for c, _ in good}), sorted({sum(1 for c2, _ in good if c2 == c) for c, _ in good})))
    silaev = [((1, 4, 13), (10, 9, 17)), ((4, 9, 5), (13, 16, 7)), ((7, 10, 1), (16, 9, 11))]
    assert all(hodge_pair(n, x, y) for x, y in silaev)
    assert any(sorted(map(tuple, map(sorted, m))) == sorted(map(tuple, map(sorted, silaev))) for _, m in good)
    print('  Silaev Example 5.4 matching %s: all Hodge pairs, and it is among those found' % silaev)
    for x, y in silaev:
        hol = [(u, holomorphic(n, [u * t for t in x]), holomorphic(n, [u * t for t in y])) for u in units(n)]
        print('    pair %s | %s : (u, hol(u.x), hol(u.y)) = %s' % (x, y, hol))
    print()
    print('N = 8 rows (J = {1}, Fermat sixfold X^6_6): decompositions into Hodge blocks of even length')
    for row in SILAEV_6:
        n6 = 6
        assert is_hodge_block(n6, list(row))
        decs = []
        for P in set_partitions(list(range(8))):
            blks = [[row[i] for i in b] for b in P]
            if len(P) > 1 and all(is_hodge_block(n6, b) for b in blks):
                decs.append(sorted(tuple(sorted(b)) for b in blks))
        uniq = sorted(set(tuple(d) for d in decs))
        lens = sorted(set(tuple(sorted(len(b) for b in d)) for d in uniq))
        elem = [list(d) for d in uniq if sorted(len(b) for b in d) == [2, 2, 4]]
        print('  a=%s whole character Hodge: True; proper decompositions (as multisets): %d; block-length '
              'patterns %s; a (2,2,4) decomposition (points, points, Fermat-surface (1,1) class): %s'
              % (row, len(uniq), lens, elem[0] if elem else None))
        assert elem
    print()

def collision(n, a, i, k):
    c = (a[i] + a[k]) % n
    main = [a[t] for t in range(len(a)) if t not in (i, k)] + ([c] if c else [])
    bubble = [a[i], a[k]] + ([(-c) % n] if c else [])
    gm, gb = genus_any(n, main), genus_any(n, bubble)
    nodes = n if c == 0 else gcd(n, c)
    V = len(gm) + len(gb)
    b1 = nodes - V + 1
    pg = sum(gm) + sum(gb) + b1
    return dict(c=c, main=tuple(main), bubble=tuple(bubble), gm=gm, gb=gb, nodes=nodes, b1=b1, pa=pg)

def part2():
    print('== Part 2: two-point collisions ==')
    results = {}
    for name, (n, a) in (('T1', T1), ('T2', T2)):
        g = ae1.genus(n, a)
        seen = set()
        for i in range(len(a)):
            for k in range(i + 1, len(a)):
                key = tuple(sorted((a[i], a[k])))
                if key in seen:
                    continue
                seen.add(key)
                r = collision(n, a, i, k)
                assert r['pa'] == g, (name, key, r)
                uni = r['c'] == 0
                tor = 1 if uni else 0
                ab = {}
                for j in units(n):
                    ab[j] = dj(n, r['main'], j) + dj(n, r['bubble'], j)
                    assert dj(n, a, j) == ab[j] + tor, (name, key, j)
                ab_dim = sum(ab.values())
                print('%s collide %s: c=%d unipotent_on_new=%s main=%s (component genera %s) bubble=%s (%s) '
                      'nodes=%d b1=%d arithmetic_genus=%d; new part limit: torus C-dim %d, abelian dim %d'
                      % (name, key, r['c'], uni, r['main'], r['gm'], r['bubble'], r['gb'], r['nodes'], r['b1'],
                         r['pa'], tor * len(units(n)), ab_dim))
                results[(name, key)] = r
    print()
    # discriminants of the abelian parts in the unipotent T2 degenerations
    n, a = T2
    outA = cover(n, a)
    dA, _ = hermitian_det(outA['G'], outA['M'], part_basis(outA['M'], n), 2)
    B = (1, 3, 3, 3, 4, 4)
    Bp = (1, 3, 4, 4)
    outB, outBp = cover(n, B), cover(n, Bp)
    dB, kB = hermitian_det(outB['G'], outB['M'], part_basis(outB['M'], n), 2)
    dBp, kBp = hermitian_det(outBp['G'], outBp['M'], part_basis(outBp['M'], n), 2)
    sigB = (int(dj(n, B, 1)), int(dj(n, B, 5)))
    sigBp = (int(dj(n, Bp, 1)), int(dj(n, Bp, 5)))
    print('T2 one 3+3 collision: abelian part B = new part of (6;%s), genus %d, K-dim %d, signature %s, '
          'det_K h=%s class %s, split=%s' % (','.join(map(str, B)), outB['genus'], kB, sigB, dB, class_label(dB),
                                             same_class(dB, 1)))
    print('T2 two 3+3 collisions: abelian part B\' = new part of (6;%s), genus %d, K-dim %d, signature %s, '
          'det_K h=%s class %s, split=%s' % (','.join(map(str, Bp)), outBp['genus'], kBp, sigBp, dBp,
                                             class_label(dBp), same_class(dBp, -1)))
    assert kB == 4 and kBp == 2 and sigB == (2, 2) and sigBp == (1, 1)
    assert same_class(dA, -dB) and same_class(dB, -dBp)
    print('Hyperbolic-plane bookkeeping: det(A) = -det(B) = det(B\') modulo norms: True')
    print()
    return dA, dB, dBp

def part3(dA, dB, dBp):
    print('== Part 3: Witt index and eightfold pairing ==')
    # nonsplit (3,3): split off isotropic planes; residual binary form has det = det_A modulo norms
    res = dA
    aniso = not is_norm_K3(-res)
    print('Residual binary form of a (3,3) form with det %s: det class %s; anisotropic (i.e. -det not a norm): %s; '
          'hence Witt index 2 and K-toric rank of any degeneration <= 2' % (dA, class_label(res), aniso))
    assert aniso
    print('B\' (Weil surface, det class %s) is anisotropic: %s' % (class_label(dBp), not is_norm_K3(-dBp)))
    # T2 x B' and T1 x X_t
    print('A(T2) x B\': eightfold det class %s, split (det = +1 mod norms): %s'
          % (class_label(dA * dBp), same_class(dA * dBp, 1)))
    assert same_class(dA * dBp, 1)
    n, a = T1
    out = cover(n, a)
    G, M = out['G'], out['M']
    dA1, _ = hermitian_det(G, M, part_basis(M, 18), 6)
    dX, kX = hermitian_det(G, M, part_basis(M, 6), 2)
    sigX = (int(dj(n, a, 3)), int(dj(n, a, 15)))
    print('T1: order-6 part X_t of J(C_t) (new part of the Z/6-cover (1,4,4,3)), K via sigma (delta = 2 sigma^2 + 1): '
          'K-dim %d, signature %s, det_K h=%s class %s' % (kX, sigX, dX, class_label(dX)))
    print('T1: A_t x X_t inside J(C_t) is an eightfold of Weil type, signature (4,4), det class %s, split: %s'
          % (class_label(dA1 * dX), same_class(dA1 * dX, 1)))
    assert kX == 2 and sigX == (1, 1) and same_class(dA1 * dX, 1)
    print()

def part4():
    print('== Part 4: the CM point t = -1 of T1 ==')
    # y^18 = x (x^2-1)^4; u = x^2 gives y^36 = u (u-1)^8, i.e. the Z/36-cover with exponents (1, 8, 27)
    n, a = 36, (1, 8, 27)
    g = ae1.genus(n, a)
    assert g == ae1.genus(*T1)
    U = units(n)
    dims = {k: dj(n, a, k) for k in U}
    assert sum(dims.values()) == 6 and all(v in (0, 1) for v in dims.values())
    Phi = sorted(k for k in U if dims[k] == 1)
    stab = [u for u in U if sorted((u * k) % n for k in Phi) == Phi]
    print('t=-1: Z/36-cover (1,8,27), genus %d; rho^2 = sigma, and the sigma-new part is the rho-new part '
          '(units of Z/18 lift to all %d units of Z/36), dimension %d, L-rank 1' % (g, len(U), sum(dims.values())))
    print('CM type Phi = %s; stabilizer {u : u Phi = Phi} = %s; primitive: %s' % (Phi, stab, stab == [1]))
    assert stab == [1]
    print('all assertions passed')

def main():
    part1()
    dA, dB, dBp = part2()
    part3(dA, dB, dBp)
    part4()

if __name__ == '__main__':
    main()
