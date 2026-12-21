"""AU-3: exact checks for the global divisor obstruction note.
(1) Lemma T: no codim-1 complex subspace V of M_3(C) is closed under the
    Jordan triple product {X,Y,Z} = X Y* Z + Z Y* X (the Lie-triple structure
    of p^+ for SU(3,3)/S(U(3)xU(3))).  We check the three explicit witnesses
    of the proof on a grid of normalized B = diag(b1,b2,b3), b1>=b2>=b3>=0,
    b1>0, and on 200 seeded random rational B (no normalization), by brute
    force over a basis of V = {X : tr(X B^*) = 0}.
All arithmetic: Fractions (Gaussian rationals as pairs not needed: real B
samples suffice for the brute-force cross-check; the proof covers all B)."""
from fractions import Fraction as Fr
import random, itertools
random.seed(20261221)
n = 3
def mat(f): return [[Fr(f(i, j)) for j in range(n)] for i in range(n)]
def E(a, b): return mat(lambda i, j: 1 if (i, j) == (a, b) else 0)
def mul(A, B): return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
def T(A): return [[A[j][i] for j in range(n)] for i in range(n)]  # real => adjoint
def add(A, B): return [[A[i][j]+B[i][j] for j in range(n)] for i in range(n)]
def trip(X, Y, Z): return add(mul(mul(X, T(Y)), Z), mul(mul(Z, T(Y)), X))
def pair(X, B): return sum(X[i][j]*B[i][j] for i in range(n) for j in range(n))  # tr(X B^T)
def diag(*d): return mat(lambda i, j: d[i] if i == j else 0)

def witness(b1, b2, b3):
    if b1 != b2:
        X, Z, Y = E(0, 1), E(1, 0), diag(b2, -b1, 0)
    elif b1 != b3:
        X, Z, Y = E(0, 2), E(2, 0), diag(b3, 0, -b1)
    else:
        X, Y, Z = E(0, 1), E(2, 1), E(2, 0)
    return X, Y, Z

B_count = 0
vals = [Fr(k, 3) for k in range(0, 10)]
for b1, b2, b3 in itertools.product(vals, repeat=3):
    if not (b1 >= b2 >= b3 >= 0 and b1 > 0):
        continue
    B = diag(b1, b2, b3)
    X, Y, Z = witness(b1, b2, b3)
    assert pair(X, B) == 0 and pair(Y, B) == 0 and pair(Z, B) == 0
    assert pair(trip(X, Y, Z), B) != 0
    B_count += 1
print("Lemma T witnesses verified on", B_count, "normalized diagonal B")

def nullbasis(B):
    # basis of {X : pair(X,B)=0} in the 9-dim space, B != 0 real
    flat = [B[i][j] for i in range(n) for j in range(n)]
    p = next(k for k in range(9) if flat[k] != 0)
    basis = []
    for k in range(9):
        if k == p: continue
        v = [Fr(0)]*9; v[k] = Fr(1); v[p] = -flat[k]/flat[p]
        basis.append([[v[3*i+j] for j in range(n)] for i in range(n)])
    return basis

rand_ok = 0
for t in range(200):
    B = mat(lambda i, j: random.randint(-5, 5))
    if all(B[i][j] == 0 for i in range(n) for j in range(n)): continue
    bas = nullbasis(B)
    assert all(pair(X, B) == 0 for X in bas)
    found = any(pair(trip(X, Y, Z), B) != 0 for X in bas for Y in bas for Z in bas)
    assert found
    rand_ok += 1
print("random rational B: V not triple-closed in", rand_ok, "of", rand_ok, "samples")

# (2) dimension bookkeeping
h10 = h01 = 3; N = 12; rk = 3
assert N*1 - 2*rk == 6                       # dim H^1_par, 12 rank-1 reflections
assert h10*h01 == 9 == N - 3                 # dim I_{3,3} = dim H = codim bound of Hom-Hodge locus
print("dim H1par = 6, (h10,h01) = (3,3), dim I_{3,3} = 9 = dim Hurwitz = h^{-1,1}(Hom(U,U^s))")
# Riemann-Hurwitz genus of the Galois G27-cover (|G27|=2160, 12 involution branch points)
G = 2160; g = (G*(-2) + N*(G - G//2)) // 2 + 1
assert 2*g - 2 == G*(-2) + N*(G//2)
print("genus of Galois cover C:", g)
print("ALL ASSERTIONS PASSED")
