"""AF.3/AF.4 exact checks for Weil classes on split abelian eightfolds over K = Q(sqrt-3).

Run: python3 research/experiments/af3-eightfold-check.py

Reuses ae1-invariants.py (which imports cover() from ac-validate.py). Integer and Fraction arithmetic
only; every polynomial identity is checked on a grid large enough to determine the polynomial; asserts
stop the run on any inconsistency.

Part 1. Schoen 1988 p. 25-26 moduli count: (3/2) h >= (phi(m)/2) (h/2)^2.
Part 2. Upper bound for the family dimension of any abelian cover of a genus-q curve whose K-isotypic
        Prym piece (a sum of e-primitive parts, 3 | e) is an abelian eightfold.
Part 3. Cyclic covers y^n = prod (x - b_i)^{a_i} of P^1 whose new part is a Weil eightfold for K:
        complete list modulo S_N x (Z/n)^*, Weil signature, Schoen simplicity, det_K h class, family dim.
Part 4. The product loci of AF.4 (i), (ii): recomputed determinants, split test, locus dimensions.
Part 5. Markman's secant-sheaf obstruction in dimension n = 4 (Mukai self-pairing of K-secant classes,
        the formulas of 2502.03415 Example 8.2.3, and the arithmetic of the criterion Lemma 11.3).
Part 6. Chevalley-Weil arithmetic for the G_34 Prym-Tyurin family of Severn 2610.00387v2 (UNVERIFIED
        source; the group-theoretic inputs are taken from it and are not checked here).
"""
import importlib.util
import os
import time
from fractions import Fraction as Fr
from math import comb, factorial, gcd
from itertools import combinations_with_replacement, product

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('ae1', os.path.join(HERE, 'ae1-invariants.py'))
ae1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ae1)
dj, units, cover, part_basis = ae1.dj, ae1.units, ae1.cover, ae1.part_basis
hermitian_det, is_norm_K3, same_class, class_label = ae1.hermitian_det, ae1.is_norm_K3, ae1.same_class, ae1.class_label
canon, schoen_simple = ae1.canon, ae1.schoen_simple


def phi(n):
    return len(units(n)) if n > 1 else 1


WEIL8 = 4 * 4          # n^2 with n = 4: dimension of a moduli component of polarized Weil eightfolds


# ---------------------------------------------------------------- Part 1
def part1():
    print('== Part 1: Schoen 1988 moduli count ==')
    ok = []
    for m in range(3, 61):
        for h in range(4, 41, 2):
            curve, weil = Fr(3, 2) * h, Fr(phi(m), 2) * Fr(h, 2) ** 2
            if curve >= weil:
                ok.append((h, m))
    print('pairs (h, m), h >= 4 even, 3 <= m <= 60, with (3/2)h >= (phi(m)/2)(h/2)^2:', ok)
    assert set(ok) == {(4, 3), (4, 4), (4, 6), (6, 3), (6, 4), (6, 6)}
    h, m = 8, 3
    print('eightfolds over Q(mu_3): h = %d, max curve moduli (3/2)h = %s, Weil moduli (phi/2)(h/2)^2 = %s'
          % (h, Fr(3, 2) * h, Fr(phi(m), 2) * Fr(h, 2) ** 2))
    assert Fr(3, 2) * h == 12 and Fr(phi(m), 2) * Fr(h, 2) ** 2 == WEIL8
    # Schoen's moduli 3q - 3 + 2r with h = 2q - 2 + 2r = 8
    rows = [(q, (8 - (2 * q - 2)) // 2, 3 * q - 3 + (8 - (2 * q - 2))) for q in range(0, 6)]
    rows = [(q, r, mod) for q, r, mod in rows if (q >= 2 or (q == 1 and r >= 1) or (q == 0 and 2 * r >= 4))]
    print('h = 8: (q, r, 3q-3+2r) =', rows, '; max', max(x[2] for x in rows))
    assert max(x[2] for x in rows) == 12
    print()


# ---------------------------------------------------------------- Part 2
def part2():
    print('== Part 2: abelian covers of a genus-q curve with a K-isotypic Prym eightfold ==')
    # A piece = e-primitive part of a cyclic quotient cover of degree e (3 | e), branched at s_e points
    # of the genus-q base; it has dimension phi(e) h_e / 2 with h_e = 2q - 2 + s_e (Schoen Lemma 1.5).
    # The piece depends only on (base, its own branch set B_e), so the moduli map of the sum of pieces
    # factors through the fibre product over M_q of the M_{q, s_e}; its dimension is the bound used:
    #   q = 0: sum (s_e - 3);  q = 1: 1 + sum (s_e - 1);  q >= 2: 3q - 3 + sum s_e.
    D = [e for e in range(3, 513) if e % 3 == 0 and phi(e) <= 16]
    print('conductors e with 3 | e and phi(e) <= 16:', D)
    best, witness, count = -1, None, 0
    qbest = {}
    for q in range(0, 9):            # q >= 6 forces h_e >= 10 > 8, checked below
        smin = 3 if q == 0 else (1 if q == 1 else 0)
        pieces = []
        for e in D:
            for s in range(smin, 40):
                hh = 2 * q - 2 + s
                dim = phi(e) * hh // 2
                if hh >= 1 and dim <= 8:
                    pieces.append((dim, e, s))
        # multisets of pieces with total dimension 8
        def rec(start, left, acc):
            nonlocal best, witness, count
            if left == 0:
                count += 1
                if q == 0:
                    bound = sum(p[2] - 3 for p in acc)
                elif q == 1:
                    bound = 1 + sum(p[2] - 1 for p in acc)
                else:
                    bound = 3 * q - 3 + sum(p[2] for p in acc)
                qbest[q] = max(qbest.get(q, -1), bound)
                if bound > best:
                    best, witness = bound, (q, tuple((p[1], p[2]) for p in acc))
                return
            for i in range(start, len(pieces)):
                if pieces[i][0] <= left:
                    rec(i, left - pieces[i][0], acc + [pieces[i]])
        rec(0, 8, [])
    print('configurations enumerated: %d; max upper bound on family dimension: %d, attained at (q, ((e, s_e),...)) = %s'
          % (count, best, witness))
    assert best == 12 and witness[0] == 5 and len(witness[1]) == 1 and witness[1][0][1] == 0
    assert sorted(qbest) == [0, 1, 2, 3, 4, 5]
    for q in sorted(qbest):
        print('  q = %d: max bound %d' % (q, qbest[q]))
    print('Weil eightfold moduli dimension n^2 = %d > %d: no abelian-cover (Schoen / Patel-Zhang) family is dominant'
          % (WEIL8, best))
    for g in range(2, 7):
        print('  etale Z/3 cover of genus %d: Prym dim 2(g-1) = %d, family dim 3g-3 = %d, Prym-map cotangent '
              'source (g-1)^2 = %d' % (g, 2 * (g - 1), 3 * g - 3, (g - 1) ** 2))
    assert (5 - 1) ** 2 == WEIL8 and 3 * 5 - 3 == 12 and (4 - 1) ** 2 == 3 * 4 - 3
    print()


# ---------------------------------------------------------------- Part 3
def k_signature(n, a):
    s1 = sum(dj(n, a, j) for j in units(n) if j % 3 == 1)
    s2 = sum(dj(n, a, j) for j in units(n) if j % 3 == 2)
    return int(s1), int(s2)


def part3():
    print('== Part 3: cyclic covers of P^1 whose new part is a Weil eightfold for K ==')
    cases = [(n, N) for n in range(3, 121) if n % 3 == 0 for N in range(3, 20) if phi(n) * (N - 2) == 16]
    print('(n, N) with 3 | n and phi(n)(N-2)/2 = 8:', cases)
    assert cases == [(3, 10), (6, 10), (12, 6), (15, 4), (24, 4), (30, 4), (48, 3), (60, 3)]
    total_weil = 0
    split_simple = []
    for n, N in cases:
        data = set()
        for a in combinations_with_replacement(range(1, n), N):
            if sum(a) % n == 0 and gcd(n, *a) == 1:
                data.add(canon(n, a))
        weil = []
        for a in sorted(data):
            assert sum(dj(n, a, j) for j in units(n)) == 8
            if k_signature(n, a) == (4, 4):
                weil.append(a)
        classes = {}
        simple = []
        for a in weil:
            out = cover(n, a)
            d, kd = hermitian_det(out['G'], out['M'], part_basis(out['M'], n), n // 3)
            assert kd == 8
            c = class_label(d)
            assert c is not None
            classes[c] = classes.get(c, 0) + 1
            if n in (3, 6) and schoen_simple(n, a):
                simple.append((a, c))
                if c == 1:
                    split_simple.append((n, a))
        total_weil += len(weil)
        print('n=%d N=%d: data mod S_N x units %d; Weil (4,4) for K %d; family dim %d; det_K h classes '
              '(Jacobian polarization) %s' % (n, N, len(data), len(weil), N - 3, dict(sorted(classes.items()))))
        if n in (3, 6):
            hist = {}
            for _, c in simple:
                hist[c] = hist.get(c, 0) + 1
            print('   Schoen-simple Weil data (K = Q(mu_%d), Schoen 1988 Thm 2.0 / Cor 3.1 apply): %d, classes %s, '
                  'e.g. %s' % (n, len(simple), dict(sorted(hist.items())), simple[0][0]))
    print('total Weil data: %d; max family dimension %d < %d' % (total_weil, max(N - 3 for _, N in cases), WEIL8))
    assert max(N - 3 for _, N in cases) == 7
    print('split Schoen-simple families (Weil classes algebraic by Schoen 1988, refereed): %d, each of dimension 7'
          % len(split_simple))
    print()


# ---------------------------------------------------------------- Part 4
def part4():
    print('== Part 4: product loci (AF.4 (i), (ii)) ==')
    out = cover(18, (1, 4, 4, 9))
    G, M = out['G'], out['M']
    dA1, kA1 = hermitian_det(G, M, part_basis(M, 18), 6)
    dX, kX = hermitian_det(G, M, part_basis(M, 6), 2)
    sA1 = (int(sum(dj(18, (1, 4, 4, 9), j) for j in units(18) if j % 3 == 1)),
           int(sum(dj(18, (1, 4, 4, 9), j) for j in units(18) if j % 3 == 2)))
    sX = (int(dj(18, (1, 4, 4, 9), 3)), int(dj(18, (1, 4, 4, 9), 15)))
    print('T1: A_t K-dim %d sig %s det %s class %s; X_t K-dim %d sig %s det %s class %s'
          % (kA1, sA1, dA1, class_label(dA1), kX, sX, dX, class_label(dX)))
    assert (kA1, kX, sA1, sX) == (6, 2, (3, 3), (1, 1)) and dA1 == -4608 and dX == -72
    print('T1: A_t x X_t: K-dim %d, sig (4,4), det %s, split %s' % (kA1 + kX, dA1 * dX, same_class(dA1 * dX, 1)))
    assert same_class(dA1 * dX, 1)
    o2, ob = cover(6, (1, 3, 3, 3, 3, 3, 4, 4)), cover(6, (1, 3, 4, 4))
    dA2, k2 = hermitian_det(o2['G'], o2['M'], part_basis(o2['M'], 6), 2)
    dB, kb = hermitian_det(ob['G'], ob['M'], part_basis(ob['M'], 6), 2)
    print("T2: A K-dim %d det %s class %s; B' K-dim %d det %s class %s; A x B' det %s split %s"
          % (k2, dA2, class_label(dA2), kb, dB, class_label(dB), dA2 * dB, same_class(dA2 * dB, 1)))
    assert dA2 == -1152 and dB == -8 and same_class(dA2 * dB, 1)
    # any nonsplit sixfold A (class [-2]) times a Weil surface S: split iff det S = det A mod norms
    for dS in (-1, -2, -3, -5, -6, -7):
        print('   det A = -2, det S = %d: A x S split: %s' % (dS, same_class(-2 * dS, 1)))
    assert same_class(4, 1) and not same_class(2, 1)
    print('locus dims: Weil sixfolds 9 + Weil surfaces 1 = %d inside split eightfolds %d' % (9 + 1, WEIL8))
    print()


# ---------------------------------------------------------------- Part 5
def secant_coeffs(n, d, x, y):
    """Coefficients c_k of Theta^k in x Re exp(sqrt(-d) Theta) + y Im exp(sqrt(-d) Theta)/sqrt(d)."""
    c = []
    for k in range(n + 1):
        if k % 2 == 0:
            c.append(Fr(x * (-d) ** (k // 2), factorial(k)))
        else:
            c.append(Fr(y * (-d) ** ((k - 1) // 2), factorial(k)))
    return c


def mukai(n, c):
    """chi(F, F) = int ch(F^dual) ch(F) on a p.p. abelian n-fold (td = 1, int Theta^n = n!)."""
    return factorial(n) * sum((-1) ** k * c[k] * c[n - k] for k in range(n + 1))


def part5():
    print('== Part 5: Markman secant sheaves, n = 3 versus n = 4 ==')
    grid = range(-3, 4)
    for d, x, y in product(range(1, 7), grid, grid):
        assert mukai(2, secant_coeffs(2, d, x, y)) == -2 * (d * x * x + y * y)
        assert mukai(3, secant_coeffs(3, d, x, y)) == 0
        assert mukai(4, secant_coeffs(4, d, x, y)) == 8 * d * (d * x * x + y * y)
        assert mukai(5, secant_coeffs(5, d, x, y)) == 0
    print('identities (grid d=1..6, x,y=-3..3, degree <= 2 in x,y and <= 2 in d):')
    print('  n=2: chi = -2(d x^2 + y^2); n=3: chi = 0; n=4: chi = 8d(d x^2 + y^2); n=5: chi = 0')
    # Example 8.2.3 (n = 4): ch(I_Z(a3 Theta)) and the solution for a2, a1, a0; Theta^4 = 24 [pt]
    for d, a3 in product(range(1, 8), range(-4, 2)):
        a2 = d + a3 * a3
        a1 = 2 * (d + a3 * a3) * (1 - a3)
        a0 = (a3 * a3 + d) * (6 * a3 * a3 - 6 * a3 + 2 * d)
        chIZ = [Fr(1), Fr(0), Fr(-a2, 2), Fr(2 * a2 - a1, 6), Fr(6 * comb(a2, 2) - 3 * a2 + 3 * a1 - a0, 24)]
        twist = [Fr(a3 ** k, factorial(k)) for k in range(5)]
        prod_ = [sum(chIZ[i] * twist[k - i] for i in range(k + 1)) for k in range(5)]
        displayed = [Fr(1), Fr(a3), Fr(a3 * a3 - a2, 2), Fr(a3 ** 3 - 3 * a3 * a2 + 2 * a2 - a1, 6),
                     Fr(a3 ** 4 - 6 * a2 * a3 * a3 + 8 * a2 * a3 - 4 * a1 * a3 + 6 * comb(a2, 2) - 3 * a2 + 3 * a1 - a0, 24)]
        assert prod_ == displayed, (d, a3)
        assert displayed == secant_coeffs(4, d, 1, a3), (d, a3)
    print('Example 8.2.3: exp(a3 Theta) ch(I_Z) = displayed ch(I_Z(a3 Theta)) = alpha + a3 beta, with '
          'a2 = d + a3^2, a1 = 2(d+a3^2)(1-a3), a0 = (a3^2+d)(6a3^2-6a3+2d): checked for d=1..7, a3=-4..1')
    for d in range(1, 8):
        chi = mukai(4, secant_coeffs(4, d, 1, 1))
        assert chi == 8 * d * (d + 1) and -mukai(4, secant_coeffs(4, d, 0, 1)) == -8 * d
    print('  a3 = 1: chi(F_d, F_d) = 8d(d+1) (Markman: "8d(d+1) - 2 + 2 dim Ext^1"); int beta^2 = -8d')
    for n in (3, 4):
        print('  abelian %d-fold: dim HT^2 = C(2n,2) = %d, Weil directions n^2 = %d, rank needed for ev = %d'
              % (n, comb(2 * n, 2), n * n, comb(2 * n, 2) - n * n))
    assert comb(6, 2) - 9 == 6 and comb(8, 2) - 16 == 12
    print('  n=3, F = I_C (Lemma 8.3.2, n=1): ext^1 = 6, chi = 0 => ext^2 = ext^1 = 6 = needed rank')
    print('  n=4: ext^2 = chi - 2 + 2 ext^1 (simple F, Serre duality); ext^1 >= 4 (trace, rank != 0)')
    for d in range(1, 8):
        chibar = Fr(8 * d * (d + 1), d + 1)
        lower = chibar - 2 + 2 * 4
        assert chibar == 8 * d and lower > 12
        if d == 3:
            print('  d=3 (K = Q(sqrt-3)), Example 8.2.3 with |G| = d+1 = 4: chi(Fbar,Fbar) = %s, ext^2 >= %s > 12'
                  % (chibar, lower))
    m = min(mukai(4, secant_coeffs(4, 3, 1, y)) for y in range(-10, 11))
    print('  d=3, rank-1 secant classes alpha + y beta: min chi = %d (y = 0); Lemma 11.3 needs chi/|G| <= 6 if '
          'ext^1 = 4, and is impossible if ext^1 >= 8 (chi/|G| + 14 > 12)' % m)
    assert m == 72
    print()


# ---------------------------------------------------------------- Part 6
def part6():
    print('== Part 6: Chevalley-Weil arithmetic for the G_34 family (inputs CITED from an unrefereed source) ==')
    dim_sigma, r, refl_order = 6, 20, 2      # Severn 2610.00387v2 Sect. 1.4: 6-dim sigma, 20 reflection branch points
    fixed = dim_sigma - 1                    # a reflection fixes a hyperplane
    mult_H1 = -2 * dim_sigma + r * (dim_sigma - fixed)
    hol = -dim_sigma + r * Fr(1, refl_order)  # eigenvalue -1 once, <-1/2> = 1/2
    print('multiplicity of sigma in H^1(C) = %d; in H^{1,0}: %s, in H^{0,1}: %s; Hurwitz dim r - 3 = %d vs %d'
          % (mult_H1, hol, mult_H1 - hol, r - 3, WEIL8))
    assert mult_H1 == 8 and hol == 4 and r - 3 == 17
    print()


if __name__ == '__main__':
    part1()
    part2()
    part3()
    part4()
    part5()
    part6()
    print('runtime %.1f s' % (time.time() - T0))
