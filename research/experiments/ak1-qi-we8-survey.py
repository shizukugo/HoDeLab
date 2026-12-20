#!/usr/bin/env python3
"""AK1: exact Hermitian-discriminant survey of Q(i) Weil-sixfold class data in G = <W(E8), iI>.

Purpose
  Exact, reproducible replacement of the AJ-3 scratch facts F3/F4/F5
  (research/notes/aj3-next-proving-target.md, scripts never committed) and the full survey:
  (1) G = <W(E8), iI> in the simple-root basis (Bourbaki labels, edges 1-3-4-5-6-7-8, 2-4), as a
      permutation group on the 480 vectors {v, i v : v a root}; |G|, classes, reflections, and for
      every class: order, spectrum, c = rank(g-1), ages, coset, |C_G(g)|, reality, and the lengths
      l_3, l_7 of H^1(<g>, Z[i]^8) (inert primes 3, 7 of Q(i));
  (2) exact enumeration of all class data (multisets of nontrivial classes, r points) with
      m = sum c - 16 = 6, Hodge numbers (3,3), r >= 12, an even number >= 2 of points in the coset iW,
      with the class-level product-one count (Frobenius formula, exact over Z[i]); also the parity prediction of
      Severn's (unproved, quoted) local formula v_q(det h) = sum_j l_q(g_j) mod 2 for the self-dual lattice Z[i]^8;
  (3) for every datum, seeded construction of generating product-one tuples, the parabolic cohomology
      V_par, Severn's cup product S (G34 Lemma 7.2 formula, as in ah1-g34-check.py), h = iS, its
      exact determinant and class in Q^x / N(Q(i)^x); 6 independent tuples per datum (40 for the two
      data with a point of order 28) and one braid-moved image per datum (whose class must agree);
      four unbalanced data (sum age = 10, 12) fix the sign normalization of h against Chevalley-Weil;
  (4) catalogue of the classes reached, with the [-7], [-21], [-11] question;
  (5) F3: the maximal multiplicity of +-i as an eigenvalue of w in W(E8) and the eightfold bound.

Conventions
  Column vectors; s_j = I - e_j (row j of C); invariant Hermitian form h0(x,y) = x^* C y, C the E8
  Cartan matrix (det C = 1, so Lambda = Z[i]^8 is self-dual).  A tuple (g_1..g_r) has g_1...g_r = 1.
  Parabolic cocycles: u_j = (1 - g_j) a_j with sum_j Q_j u_j = 0, Q_j = g_1...g_{j-1};
  S(a,b) = sum_j h0(Q_j^{-1} F^a_j + a_j, u^b_j), F^a_j = sum_{k<j} Q_k u^a_k; h = i S.
  age(g) = sum of a_k over the eigenvalues exp(2 pi i a_k), a_k in [0,1).
  Discriminant class [x] = class of det h in Q^x / N(Q(i)^x); for signature (3,3), det h < 0 and
  delta = -det h > 0; delta is a norm iff every prime q = 3 mod 4 has even v_q(delta).  So the split
  class is [-1] and "[-7]" means delta = 7 mod norms.
  GAP's multiplication is the row action x -> x A; a GAP product-one tuple (A_1..A_r) gives the
  column-convention product-one tuple (A_r^T, ..., A_1^T) (same linear maps, reversed order).

Run (from the repository root; GAP path overridable by the environment variable GAP):
    python3 research/experiments/ak1-qi-we8-survey.py > research/experiments/ak1-qi-we8-survey.out
Runtime: about 2.5 minutes on an Apple-silicon laptop (GAP part 1 ~17 s, GAP tuple search ~65 s, Python
  cohomology ~55 s; timings go to stderr only).
Dependencies: Python 3.9 with python-flint 0.6.0 (fmpz/fmpq matrices, factorization, cyclotomic
  polynomials); GAP 4.14.0 (called twice via subprocess, all randomness seeded).
Exactness: no floating point.  Arithmetic over Q(i) uses pairs of Fractions or pairs of flint fmpz
  matrices; every claimed fact is an assert or a printed exact value.
Sources: B. Severn, "A transfer theorem for Weil classes on Prym-Tyurin factors of Galois covers",
  v0.18, Zenodo 10.5281/zenodo.24172736 (Lemma "Good inert primes", Cor. "Budget", Section on
  W(E8).mu4, local formula quoted in Section "Scope"); retrieved 2026-12-20.
"""
import os, sys, time, random, subprocess, ast, tempfile
from fractions import Fraction as Fr
from math import gcd
import flint
from flint import fmpz_mat, fmpq_mat, fmpz, fmpq_poly, fmpz_poly

T0 = time.time()
def log(*a): print('[%7.1fs]' % (time.time() - T0), *a, file=sys.stderr, flush=True)
GAP = os.environ.get('GAP', os.path.expanduser('~/opt/gap-4.14.0/gap'))
ORDER_G = 1393459200

# ============================================================== GAP code
GAP_SETUP = r'''
SetPrintFormattingStatus("*stdout*", false);
Reset(GlobalMersenneTwister, 20261220); Reset(GlobalRandomSource, 20261220);
edges := [[1,3],[3,4],[4,2],[4,5],[5,6],[6,7],[7,8]];
C := NullMat(8,8);
for i in [1..8] do C[i][i] := 2; od;
for e in edges do C[e[1]][e[2]] := -1; C[e[2]][e[1]] := -1; od;
Ms := List([1..8], i -> MutableCopyMat(IdentityMat(8)));
for i in [1..8] do for s in [1..8] do Ms[i][i][s] := Ms[i][i][s] - C[i][s]; od; od;
As := List(Ms, TransposedMat);
roots := Orbit(Group(As), IdentityMat(8)[1], OnRight);
vecs := Set(Concatenation(roots, E(4)*roots));
NV := Length(vecs);
gens := Concatenation(As, [E(4)*IdentityMat(8)]);
mat2perm := A -> PermList(List(vecs, v -> Position(vecs, v*A)));
P := Group(List(gens, mat2perm));
SZG := Size(P);
bpos := List(IdentityMat(8), v -> Position(vecs, v));
PermToMat := p -> List(bpos, k -> vecs[k^p]);
I8 := IdentityMat(8);
gi := x -> [ (x + ComplexConjugate(x))/2, (x - ComplexConjugate(x))/(2*E(4)) ];
fm := A -> Concatenation(List(Flat(A), gi));
cfix := p -> RankMat(PermToMat(p) - I8);
cyc := p -> Collected(CycleLengths(p, [1..NV]));
bk0 := p -> [Order(p), cyc(p), List(CoefficientsOfUnivariatePolynomial(CharacteristicPolynomial(PermToMat(p))), gi)];
refl := Set(Orbit(P, mat2perm(As[1])));
zI := mat2perm(E(4)*I8);
# pseudo-random elements: a product of 60 or 61 random reflections (all 120 reflections, so that the walk on
# W(E8) mixes quickly; both parities are needed) times a random power of iI, drawn from an explicitly seeded
# Mersenne-twister source (independent of GAP's internal stabilizer chains, hence reproducible)
rword := rs -> Product(List([1..60 + Random(rs, [0, 1])], j -> refl[Random(rs, [1..Length(refl)])])) * zI^Random(rs, [0..3]);
'''

GAP_PART1 = GAP_SETUP + r'''
Print("SIZE ", SZG, "\n");
Print("NROOTS ", Length(roots), " NVECS ", NV, " NREFL ", Length(refl), "\n");
v4 := roots[1] + First(roots, w -> w*C*roots[1] = 0);
n4 := Orbit(Group(As), v4, OnRight);
vecs4 := Set(Concatenation(n4, E(4)*n4));
Print("NNORM4 ", Length(n4), " ", v4*C*v4, " ", Length(vecs4), "\n");
cyc4 := p -> Collected(CycleLengths(PermList(List(vecs4, v -> Position(vecs4, v*PermToMat(p)))), [1..Length(vecs4)]));
cc := ConjugacyClasses(P);
tbl := CharacterTable(P);
if ConjugacyClasses(tbl) <> cc then Error("class order"); fi;
irr := Irr(tbl);
# GAP's class representatives vary between runs; replace them by canonical ones: the first element, in the
# seeded stream x_1, x_2, ... of random words (see rword) and the powers x_n^d (d | Order(x_n), increasing),
# that lies in the class (exact membership test).
keyl := List(cc, c -> bk0(Representative(c)));
canon := List(cc, c -> fail); nleft := Length(cc); nr := 0;
rs := RandomSource(IsMersenneTwister, 777);
while nleft > 0 do
  nr := nr + 1; x := rword(rs);
  for d in DivisorsInt(Order(x)) do
    y := x^d; kk := bk0(y);
    for k in Filtered([1..Length(cc)], k -> canon[k] = fail and keyl[k] = kk) do
      if y in cc[k] then canon[k] := y; nleft := nleft - 1; break; fi;
    od;
  od;
od;
Print("CANON ", nr, "\n");
base := [];
for k in [1..Length(cc)] do
  g := canon[k]; A := PermToMat(g); e := Order(g);
  spec := Filtered(List([0..e-1], j -> [j, e, 8 - RankMat(A - E(e)^j*I8)]), x -> x[3] > 0);
  real := 0; if g^-1 in cc[k] then real := 1; fi;
  c4 := cyc4(g);
  Add(base, [bk0(g), Size(cc[k]), c4]);
  Print("CLASS ", k, " ; ", Size(cc[k]), " ; ", e, " ; ", real, " ; ", fm(A), " ; ", cyc(g), " ; ", c4, " ; ", spec, "\n");
od;
for k in [1..Length(cc)] do
  Print("CHAR ", k, " ; ", Concatenation(List(irr, x -> gi(x[k]))), "\n");
od;
for k in [1..Length(cc)] do
  if Number(base, b -> b = base[k]) > 1 then
    g := canon[k];
    Print("RK ", k, " ; ", SortedList(List(refl, s -> bk0(s*g))), "\n");
  fi;
od;
Print("END\n");
QUIT;
'''

GAP_PART2 = GAP_SETUP + r'''
shuffle := function(rs, l) local n, j, t, k; l := ShallowCopy(l); n := Length(l);
  for k in [n, n-1 .. 2] do j := Random(rs, [1..k]); t := l[k]; l[k] := l[j]; l[j] := t; od; return l; end;
pout := function(tag, D, H, roles, tup)
  Print(tag, " ", D.id, " ; ", H, " ; ", roles, " ; ", List(tup, x -> fm(PermToMat(x))), "\n"); end;
for D in DATA do
  Reset(GlobalMersenneTwister, D.seed); Reset(GlobalRandomSource, D.seed);
  rs := RandomSource(IsMersenneTwister, D.seed);
  I1 := mat2perm(D.I[1]); I2 := mat2perm(D.I[2]);
  Wn := List(D.Wn, mat2perm); Wk := List(Wn, bk0); Wc := List(Wn, cfix);
  Ptot := D.p + Sum(Wc);
  found := 0; tries := 0; fallback := fail;
  while found < D.ntup and tries < D.maxtry do
    tries := tries + 1;
    x1 := I1^rword(rs); x2 := I2^rword(rs);
    y := (x1*x2)^-1;
    k := cfix(y);
    if k > Ptot then continue; fi;
    if (Ptot - k) mod 2 <> 0 then Error("parity"); fi;
    L := []; cur := y;
    while k > 0 do
      cand := Filtered(refl, s -> cfix(s*cur) = k-1);
      if Length(cand) = 0 then Error("no reflection factor"); fi;
      t := Random(rs, cand); Add(L, t); cur := t*cur; k := k-1;
    od;
    if Product(L, ()) <> y then Error("factorization"); fi;
    while Length(L) < Ptot do
      t := Random(rs, refl); pos := Random(rs, [0..Length(L)]);
      L := Concatenation(L{[1..pos]}, [t, t], L{[pos+1..Length(L)]});
    od;
    for round in [1..D.rounds] do
      for mv in [1..3*Ptot] do
        j := Random(rs, [1..Ptot-1]); a := L[j]; b := L[j+1];
        if Random(rs, [1,2]) = 1 then L[j] := b; L[j+1] := a^b; else L[j] := b^(a^-1); L[j+1] := a; fi;
      od;
      ord := shuffle(rs, [1..Length(Wn)]);
      pos := 0; ok := true; pts := [];
      for q in ord do
        b := Product(L{[pos+1..pos+Wc[q]]}, ()); pos := pos + Wc[q];
        if bk0(b) <> Wk[q] or not IsConjugate(P, b, Wn[q]) then ok := false; break; fi;
        Add(pts, [q, b]);
      od;
      if not ok then continue; fi;
      tup := Concatenation([x1, x2], List(pts, x -> x[2]), L{[pos+1..Ptot]});
      roles := Concatenation([-1, -2], List(pts, x -> x[1]), List([pos+1..Ptot], x -> 0));
      if Product(tup, ()) <> () then Error("product"); fi;
      H := Size(Group(tup));
      if H = SZG then found := found + 1; pout("TUP", D, H, roles, tup); break;
      elif fallback = fail then fallback := [H, roles, tup]; fi;
    od;
  od;
  if found = 0 and fallback <> fail then pout("FALLBACK", D, fallback[1], fallback[2], fallback[3]); fi;
  Print("DONE ", D.id, " ; ", found, " ; ", tries, "\n");
od;
Print("END\n");
QUIT;
'''

def run_gap(code, tag):
    t = time.time()
    with tempfile.NamedTemporaryFile('w', suffix='.g', delete=False) as fh:
        fh.write(code); path = fh.name
    try:
        res = subprocess.run([GAP, '-q', '-o', '8g', path], input='', capture_output=True, text=True)
    finally:
        os.unlink(path)
    assert res.returncode == 0, res.stderr[-2000:]
    out = res.stdout
    assert out.rstrip().endswith('END'), (tag, out[-3000:], res.stderr[-2000:])
    log('GAP', tag, 'done in %.1fs' % (time.time() - t))
    return out.splitlines()

# ============================================================== Q(i) scalars: pairs of Fractions
Z0 = (Fr(0), Fr(0)); ONE = (Fr(1), Fr(0)); II = (Fr(0), Fr(1))
def add(x, y): return (x[0] + y[0], x[1] + y[1])
def sub(x, y): return (x[0] - y[0], x[1] - y[1])
def neg(x): return (-x[0], -x[1])
def mul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def conj(x): return (x[0], -x[1])
def inv(x):
    n = x[0]*x[0] + x[1]*x[1]; assert n != 0; return (x[0]/n, -x[1]/n)

def rref(M):
    M = [r[:] for r in M]; piv = []; r = 0
    rows = len(M); cols = len(M[0]) if M else 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c] != Z0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        iv = inv(M[r][c]); M[r] = [mul(iv, x) for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != Z0:
                f = M[i][c]; M[i] = [sub(a, mul(f, b)) for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == rows: break
    return M[:r], piv

def kernel(M, ncols):
    R, piv = rref(M) if M else ([], [])
    free = [c for c in range(ncols) if c not in piv]; basis = []
    for f in free:
        x = [Z0]*ncols; x[f] = ONE
        for i, c in enumerate(piv): x[c] = neg(R[i][f])
        basis.append(x)
    return basis

def det(M):
    M = [r[:] for r in M]; n = len(M); d = ONE
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != Z0), None)
        if p is None: return Z0
        if p != c: M[c], M[p] = M[p], M[c]; d = neg(d)
        d = mul(d, M[c][c]); iv = inv(M[c][c])
        for i in range(c+1, n):
            if M[i][c] != Z0:
                f = mul(M[i][c], iv); M[i] = [sub(a, mul(f, b)) for a, b in zip(M[i], M[c])]
    return d

def herm_signature(H):
    """(n_+, n_-) of a nondegenerate Hermitian matrix over Q(i), by exact congruence diagonalization."""
    H = [r[:] for r in H]; n = len(H); pos = neg_ = 0; idx = list(range(n))
    while idx:
        p = next((i for i in idx if H[i][i] != Z0), None)
        if p is None:
            i, j = next((i, j) for i in idx for j in idx if H[i][j] != Z0)
            for t in (ONE, II):
                d = add(add(H[i][i], H[j][j]), add(mul(t, H[j][i]), mul(conj(t), H[i][j])))
                if d != Z0: break
            for k in range(n): H[i][k] = add(H[i][k], mul(conj(t), H[j][k]))
            for k in range(n): H[k][i] = add(H[k][i], mul(H[k][j], t))
            p = i
        d = H[p][p]; assert d[1] == 0 and d[0] != 0
        if d[0] > 0: pos += 1
        else: neg_ += 1
        for i in idx:
            if i != p and H[i][p] != Z0:
                f = mul(H[i][p], inv(d))
                for k in range(n): H[i][k] = sub(H[i][k], mul(f, H[p][k]))
                for k in range(n): H[k][i] = sub(H[k][i], mul(H[k][p], conj(f)))
        idx.remove(p)
    return pos, neg_

def lcm(a, b): return a // gcd(a, b) * b
def scale_int(v):
    """rational multiple of a Q(i)-vector with Gaussian-integer entries (a rational rescaling)."""
    L = 1
    for x in v: L = lcm(lcm(L, x[0].denominator), x[1].denominator)
    return [(int(x[0]*L), int(x[1]*L)) for x in v]

# ============================================================== Gaussian-integer matrices (flint)
class GM:
    __slots__ = ('re', 'im')
    def __init__(self, re, im): self.re = re; self.im = im
    @staticmethod
    def rows(rows):   # rows of (a, b) integer pairs
        n = len(rows); m = len(rows[0])
        return GM(fmpz_mat(n, m, [x[0] for r in rows for x in r]), fmpz_mat(n, m, [x[1] for r in rows for x in r]))
    @staticmethod
    def cols(cols):
        n = len(cols[0]); m = len(cols)
        return GM(fmpz_mat(n, m, [cols[j][i][0] for i in range(n) for j in range(m)]),
                  fmpz_mat(n, m, [cols[j][i][1] for i in range(n) for j in range(m)]))
    @staticmethod
    def zero(n, m): return GM(fmpz_mat(n, m), fmpz_mat(n, m))
    @staticmethod
    def eye(n):
        E = fmpz_mat(n, n)
        for i in range(n): E[i, i] = 1
        return GM(E, fmpz_mat(n, n))
    def __mul__(s, o): return GM(s.re*o.re - s.im*o.im, s.re*o.im + s.im*o.re)
    def __add__(s, o): return GM(s.re + o.re, s.im + o.im)
    def __sub__(s, o): return GM(s.re - o.re, s.im - o.im)
    def __eq__(s, o): return s.re == o.re and s.im == o.im
    def ct(s): return GM(s.re.transpose(), -s.im.transpose())
    def T(s): return GM(s.re.transpose(), s.im.transpose())
    def times_i(s): return GM(-s.im, s.re)
    def nr(s): return s.re.nrows()
    def nc(s): return s.re.ncols()
    def ent(s, i, j): return (int(s.re[i, j]), int(s.im[i, j]))
    def pairs(s): return [[(Fr(int(s.re[i, j])), Fr(int(s.im[i, j]))) for j in range(s.nc())] for i in range(s.nr())]
    def is_zero(s): return s.re == fmpz_mat(s.nr(), s.nc()) and s.im == fmpz_mat(s.nr(), s.nc())
    def subcols(s, idx):
        n = s.nr()
        return GM(fmpz_mat(n, len(idx), [s.re[i, j] for i in range(n) for j in idx]),
                  fmpz_mat(n, len(idx), [s.im[i, j] for i in range(n) for j in idx]))
    def subrows(s, idx):
        m = s.nc()
        return GM(fmpz_mat(len(idx), m, [s.re[i, j] for i in idx for j in range(m)]),
                  fmpz_mat(len(idx), m, [s.im[i, j] for i in idx for j in range(m)]))
    def krank(s):
        n, m = s.nr(), s.nc()
        B = fmpz_mat(2*n, 2*m)
        for i in range(n):
            for j in range(m):
                a = s.re[i, j]; b = s.im[i, j]
                B[i, j] = a; B[i, m + j] = -b; B[n + i, j] = b; B[n + i, m + j] = a
        r = B.rank(); assert r % 2 == 0
        return r // 2
    def realform(s):
        n, m = s.nr(), s.nc()
        B = fmpz_mat(2*n, 2*m)
        for i in range(n):
            for j in range(m):
                a = s.re[i, j]; b = s.im[i, j]
                B[i, j] = a; B[i, m + j] = -b; B[n + i, j] = b; B[n + i, m + j] = a
        return B
    def trace(s): return (sum(int(s.re[i, i]) for i in range(s.nr())), sum(int(s.im[i, i]) for i in range(s.nr())))

I8 = GM.eye(8)
Cint = [[0]*8 for _ in range(8)]
for i in range(8): Cint[i][i] = 2
for a, b in [(1, 3), (3, 4), (4, 2), (4, 5), (5, 6), (6, 7), (7, 8)]:
    Cint[a-1][b-1] = Cint[b-1][a-1] = -1
CM = GM(fmpz_mat(Cint), fmpz_mat(8, 8))
_Ci = fmpq_mat(fmpz_mat(Cint)).inv()
assert all(_Ci[i, j].q == 1 for i in range(8) for j in range(8))
CinvM = GM(fmpz_mat([[int(_Ci[i, j].p) for j in range(8)] for i in range(8)]), fmpz_mat(8, 8))
assert fmpz_mat(Cint).det() == 1
def ginv(g): return CinvM * g.ct() * CM          # inverse of a C-unitary matrix
def from_flat(fl):   # GAP fm(A) of a row-action matrix A -> column matrix A^T as GM
    A = GM(fmpz_mat(8, 8, fl[0::2]), fmpz_mat(8, 8, fl[1::2]))
    return A.T()

# ============================================================== cyclotomic check of spectra
def power_traces(g, n=8):
    out = []; X = I8
    for _ in range(n): X = X * g; out.append(X.trace())
    return out
def check_spectrum(spec, traces):
    """spec: list of (j, e, mult) meaning eigenvalue E(e)^j with multiplicity mult.  Checks
    sum mult * zeta_e^{j k} = tr(g^k) in Q(zeta_N), N = lcm(e,4), k = 1..8; by Newton's identities this
    determines the characteristic polynomial, hence the spectrum."""
    e = spec[0][1]; N = lcm(e, 4); Phi = fmpq_poly(fmpz_poly.cyclotomic(N))
    for k, (tr_re, tr_im) in enumerate(traces, start=1):
        lhs = fmpq_poly([0])
        for j, ee, m in spec:
            assert ee == e
            mono = [0]*((j*k*(N//e)) % N) + [m]; lhs += fmpq_poly(mono)
        rhs = fmpq_poly([tr_re]) + fmpq_poly([0]*(N//4) + [tr_im])
        assert (lhs - rhs) % Phi == 0, 'spectrum/trace mismatch'
    assert sum(m for _, _, m in spec) == 8

# ============================================================== H^1(<g>, Z[i]^8) lengths at q
def h1_elementary_divisors(g, order):
    """elementary divisors (over Z) of H^1(<g>, Lambda), Lambda = Z[i]^8 = Z^16 (real form)."""
    Gm = g.realform(); n = 16
    Nm = fmpz_mat(n, n); X = fmpz_mat(n, n)
    for i in range(n): X[i, i] = 1
    for _ in range(order): Nm += X; X = X * Gm
    assert X == fmpz_mat([[1 if i == j else 0 for j in range(n)] for i in range(n)])
    # kernel lattice of Nm via HNF of [Nm^T | I]
    Aug = fmpz_mat(n, 2*n)
    NmT = Nm.transpose()
    for i in range(n):
        for j in range(n): Aug[i, j] = NmT[i, j]
        Aug[i, n + i] = 1
    Hn = Aug.hnf()
    kb = [[Hn[i, n + j] for j in range(n)] for i in range(n) if all(Hn[i, j] == 0 for j in range(n))]
    k = len(kb)
    if k == 0: return []
    Kb = fmpz_mat(kb).transpose()                       # n x k, columns = basis of ker Nm (saturated)
    assert (Nm * Kb) == fmpz_mat(n, k)
    Gm1 = Gm - fmpz_mat([[1 if i == j else 0 for j in range(n)] for i in range(n)])
    KbQ = fmpq_mat(Kb)
    Xs = (KbQ.transpose() * KbQ).inv() * KbQ.transpose() * fmpq_mat(Gm1)
    assert all(Xs[i, j].q == 1 for i in range(k) for j in range(n))
    Xz = fmpz_mat([[int(Xs[i, j].p) for j in range(n)] for i in range(k)])
    assert Kb * Xz == Gm1
    snf = Xz.snf()
    divs = [int(snf[i, i]) for i in range(k)]
    assert all(d != 0 for d in divs)
    return [abs(d) for d in divs if abs(d) != 1]
def vq(n, q):
    v = 0
    while n % q == 0: n //= q; v += 1
    return v
def ell_q(divs, q):
    zl = sum(vq(d, q) for d in divs); assert zl % 2 == 0     # O_K (x) Z_q has residue degree 2
    return zl // 2

# ============================================================== discriminant class
def qi_class(x):
    """x > 0 rational.  Returns the sorted primes p = 3 mod 4 with v_p(x) odd (the class of x in
    Q_{>0}/N(Q(i)^x); x is a norm iff the list is empty, by Hasse's norm theorem and the product formula)."""
    assert x > 0
    fn = dict((int(p), e) for p, e in fmpz(x.numerator).factor()) if x.numerator > 1 else {}
    fd = dict((int(p), e) for p, e in fmpz(x.denominator).factor()) if x.denominator > 1 else {}
    return sorted(p for p in set(fn) | set(fd) if p % 4 == 3 and (fn.get(p, 0) - fd.get(p, 0)) % 2)
def factor_str(x):
    s = '-' if x < 0 else ''
    x = abs(x)
    def f(n): return '*'.join('%d^%d' % (int(p), e) if e > 1 else '%d' % int(p) for p, e in fmpz(n).factor()) if n > 1 else '1'
    return s + (f(x.numerator) if x.denominator == 1 else '%s/(%s)' % (f(x.numerator), f(x.denominator)))
def cls_name(S): return '[-%d]' % eval('*'.join(map(str, S))) if S else '[-1] (split)'

# ============================================================== parabolic cohomology and cup product
def analyse(T, shift_seed=0):
    """T: column-convention product-one tuple of GM 8x8.  Returns dict with exact data; asserts all checks."""
    r = len(T)
    Q = [I8]
    for g in T[:-1]: Q.append(Q[-1] * g)
    assert Q[-1] * T[-1] == I8, 'product != 1'
    for g in T: assert g.ct() * CM * g == CM, 'form not invariant'
    Qinv = [ginv(q) for q in Q]
    for q, qi in zip(Q, Qinv): assert q * qi == I8
    piv, Bj, cobco, kerj = [], [], [], []
    for g in T:
        Mp = (I8 - g).pairs()
        R, pv = rref(Mp)
        piv.append(pv)
        Bj.append((I8 - g).subcols(pv))
        cobco.append([[R[t][k] for t in range(len(pv))] for k in range(8)])     # (1-g) e_k = sum_t R[t][k] col_{pv[t]}
        kb = [scale_int(v) for v in kernel(Mp, 8)]
        kerj.append(GM.cols(kb) if kb else None)
    cs = [len(p) for p in piv]
    sc = sum(cs)
    bp = [(Q[j] * Bj[j]).pairs() for j in range(r)]
    relrows = [[x for j in range(r) for x in bp[j][row]] for row in range(8)]
    kerv = kernel(relrows, sc)
    rk = sc - len(kerv)
    assert rk == 8, 'relation rank != 8 (invariants/coinvariants nonzero)'
    kerv = [scale_int(v) for v in kerv]
    cobv = []
    for k in range(8):
        v = [x for j in range(r) for x in cobco[j][k]]
        cobv.append(scale_int(v))
    nz, nb = len(kerv), len(cobv)
    Alpha = GM.cols(kerv + cobv)                             # sc x (nz + nb)
    RelM = GM.rows([[(int(x[0]), int(x[1])) for x in row] for row in relrows])
    assert (RelM * Alpha).is_zero(), 'cocycle relation fails'
    assert Alpha.subcols(list(range(nz))).krank() == nz
    dimB = Alpha.subcols(list(range(nz, nz + nb))).krank()
    assert dimB == 8 and Alpha.krank() == nz, 'coboundaries not inside cocycles or V^G != 0'
    m = nz - dimB
    off = [0]
    for c in cs: off.append(off[-1] + c)
    def build_S(shift):
        F = GM.zero(8, nz + nb); S = GM.zero(nz + nb, nz + nb)
        for j in range(r):
            Aj = Alpha.subrows(list(range(off[j], off[j+1])))
            Uj = Bj[j] * Aj
            # a_j: alpha placed at pivot coordinates
            E = GM.rows([[(1 if piv[j][t] == i else 0, 0) for t in range(cs[j])] for i in range(8)])
            aj = E * Aj
            if shift and kerj[j] is not None:
                kd = kerj[j].nc()
                Tm = GM.rows([[(((j + 2*s + t + shift) % 5) - 2, ((j + s + t*shift) % 3) - 1) for s in range(nz + nb)] for t in range(kd)])
                aj = aj + kerj[j] * Tm
                assert ((I8 - T[j]) * aj) == Uj
            Wj = Qinv[j] * F + aj
            S = S + Wj.ct() * CM * Uj
            F = F + Q[j] * Uj
        return S
    S = build_S(0)
    assert (S + S.ct()).is_zero(), 'S not skew-Hermitian'
    assert S.subrows(list(range(nz, nz + nb))).is_zero() and S.subcols(list(range(nz, nz + nb))).is_zero(), 'S nonzero on coboundaries'
    for sh in (1, 2):
        assert build_S(sh + shift_seed) == S, 'S depends on the preimages a_j'
    Skk = S.subrows(list(range(nz))).subcols(list(range(nz)))
    assert Skk.krank() == m, 'radical of S != coboundaries'
    comp = []; cur = list(range(nz, nz + nb))
    for j in range(nz):
        if Alpha.subcols(cur + [j]).krank() > len(cur): cur.append(j); comp.append(j)
    assert len(comp) == m
    Hm = S.subrows(comp).subcols(comp).times_i()
    H = Hm.pairs()
    for x in range(m):
        for y in range(m): assert H[x][y] == conj(H[y][x])
    sig = herm_signature(H)
    dH = det(H); assert dH[1] == 0 and dH[0] != 0
    return dict(c=cs, m=m, dimZ=nz, dimB=dimB, sig=sig, detH=dH[0])

# ============================================================== main
def main():
    def P(*a): print(*a, flush=True)
    P('AK1 survey: Q(i) Weil-sixfold class data in G = <W(E8), iI>  (all values exact)')
    P('=' * 100)
    lines = run_gap(GAP_PART1, 'part1 (classes, character table)')
    cls = {}; chars = {}; rks = {}
    for ln in lines:
        if ln.startswith('SIZE '): sizeG = int(ln.split()[1])
        elif ln.startswith('NROOTS '):
            t = ln.split(); nroots, nvecs, nrefl = int(t[1]), int(t[3]), int(t[5])
        elif ln.startswith('NNORM4 '):
            t = ln.split(); nn4, norm4, nv4 = int(t[1]), int(t[2]), int(t[3])
        elif ln.startswith('CLASS '):
            f = ln[6:].split(' ; ')
            k = int(f[0])
            cls[k] = dict(size=int(f[1]), order=int(f[2]), real=int(f[3]), flat=ast.literal_eval(f[4]),
                          cyc=ast.literal_eval(f[5]), cyc4=ast.literal_eval(f[6]), spec=ast.literal_eval(f[7]))
        elif ln.startswith('CHAR '):
            f = ln[5:].split(' ; '); v = ast.literal_eval(f[1]); chars[int(f[0])] = [(v[2*t], v[2*t+1]) for t in range(len(v)//2)]
        elif ln.startswith('RK '):
            f = ln[3:].split(' ; '); rks[int(f[0])] = ast.literal_eval(f[1])
    assert sizeG == ORDER_G and nroots == 240 and nvecs == 480 and nrefl == 120 and nn4 == 2160 and norm4 == 4 and nv4 == 4320
    nc = len(cls)
    assert nc == 224 and sum(c['size'] for c in cls.values()) == ORDER_G
    P('|G| = %d = 2 |W(E8)|; roots 240; permutation degree 480 (vectors v, i v); conjugacy classes %d' % (sizeG, nc))
    # ---- per-class exact invariants (Python side)
    for k, c in cls.items():
        g = from_flat(c['flat']); c['g'] = g
        assert g.ct() * CM * g == CM
        c['tr'] = power_traces(g)
        check_spectrum(c['spec'], c['tr'])
        e = c['order']
        X = I8
        for _ in range(e): X = X * g
        assert X == I8
        for d in range(1, e):
            if e % d == 0:
                Y = I8
                for _ in range(d): Y = Y * g
                assert Y != I8
        c['c'] = (I8 - g).krank()
        assert c['c'] == 8 - sum(mm for j, _, mm in c['spec'] if j == 0)
        c['age'] = sum(Fr(j, e) * mm for j, _, mm in c['spec'])
        c['agei'] = sum(Fr((e - j) % e, e) * mm for j, _, mm in c['spec'])
        assert c['age'] + c['agei'] == c['c']
        c['cent'] = ORDER_G // c['size']; assert c['cent'] * c['size'] == ORDER_G
        # the coset: g in W iff g has rational entries; else g = i w with w in W
        rat = all(x == 0 for x in c['flat'][1::2])
        if not rat:                                    # then w = -i g must be rational, i.e. Re(g) = 0
            assert all(x == 0 for x in c['flat'][0::2]), 'element outside W u iW'
        c['itype'] = not rat
        c['multi'] = sum(mm for j, ee, mm in c['spec'] if Fr(j, ee) == Fr(1, 4))   # mult of eigenvalue i
        c['multmi'] = sum(mm for j, ee, mm in c['spec'] if Fr(j, ee) == Fr(3, 4))  # mult of eigenvalue -i
        divs = h1_elementary_divisors(g, e)
        c['l3'] = ell_q(divs, 3); c['l7'] = ell_q(divs, 7)
        assert all(vq(d, 11) == 0 for d in divs)
    # character table: exact orthogonality
    keys = sorted(cls)
    X = GM.rows([[chars[k][t] for k in keys] for t in range(nc)])        # rows = characters
    D = fmpz_mat(nc, nc)
    for a, k in enumerate(keys): D[a, a] = cls[k]['size']
    Dg = GM(D, fmpz_mat(nc, nc))
    Gram = X * Dg * X.ct()
    assert Gram == GM(fmpz_mat([[ORDER_G if a == b else 0 for b in range(nc)] for a in range(nc)]), fmpz_mat(nc, nc)), 'character orthogonality'
    # the natural character (trace) is an irreducible character of the table
    nat = [cls[k]['tr'][0] for k in keys]
    rowsX = [[chars[k][t] for k in keys] for t in range(nc)]
    assert nat in rowsX and [(a, -b) for a, b in nat] in rowsX
    P('character table: 224 irreducible characters, values in Z[i], exact orthogonality sum_k |C_k| chi(g_k) conj(psi(g_k)) = |G| delta: OK;')
    P('  the natural character tr(g) and its conjugate are rows of the table (V is absolutely irreducible).')
    # reflections
    refl = [k for k in keys if cls[k]['c'] == 1]
    assert len(refl) == 1 and cls[refl[0]]['size'] == 120 and cls[refl[0]]['order'] == 2 and not cls[refl[0]]['itype']
    RK = refl[0]
    P('elements with c = 1: exactly one class, of size 120 (the reflections of W(E8)); order 2, age 1/2, real')
    # ---- canonical labels
    def skey(k):
        c = cls[k]
        return (c['itype'], c['c'], c['age'], c['order'], sorted((Fr(j, e), mm) for j, e, mm in c['spec']),
                c['cent'], c['cyc'], c['cyc4'], rks.get(k, []))
    order_keys = sorted(keys, key=skey)
    for a in range(len(order_keys) - 1):
        assert skey(order_keys[a]) != skey(order_keys[a+1]), 'canonical invariants do not separate classes'
    base_count = {}
    for k in order_keys:
        c = cls[k]
        b = '%s%dc%da%s' % ('I' if c['itype'] else 'W', c['order'], c['c'], str(c['age']).replace('/', '_'))
        base_count[b] = base_count.get(b, 0) + 1
        c['label'] = b + ('' if base_count[b] == 1 else chr(ord('a') + base_count[b] - 1))
    lab = {k: cls[k]['label'] for k in keys}
    assert len(set(lab.values())) == nc
    def specstr(c):
        return ' '.join(('%s' % Fr(j, e)) + ('^%d' % mm if mm > 1 else '') for j, e, mm in sorted(c['spec'], key=lambda t: Fr(t[0], t[1])))
    nW = sum(1 for k in keys if not cls[k]['itype'])
    P('classes in W(E8): %d; classes in the coset iW: %d; collisions of (order, spectrum, |C|, cycle types on the 480 and 4320'
      % (nW, nc - nW))
    P('  vectors) resolved by the sorted list of invariants of s*g over the 120 reflections s: %d classes' % len(rks))
    P()
    P('== 1. Class table (label = coset I/W, order, c, age [, suffix]; spectrum = exponents a with eigenvalue exp(2 pi i a)^mult)')
    P('label | order | coset | c | age | age(g^-1) | |C_G(g)| | real | l_3 | l_7 | spectrum')
    for k in order_keys:
        c = cls[k]
        P('%s | %d | %s | %d | %s | %s | %d | %s | %d | %d | %s' % (c['label'], c['order'], 'iW' if c['itype'] else 'W', c['c'], c['age'], c['agei'],
          c['cent'], 'yes' if c['real'] else 'no', c['l3'], c['l7'], specstr(c)))
    P('(l_q = length over O_K (x) Z_q of H^1(<g>, Z[i]^8), q = 3, 7 inert in Q(i); H^1 has no 11-torsion for any class: asserted.)')
    l7 = [k for k in order_keys if cls[k]['l7'] > 0]
    assert not l7
    o7 = [k for k in order_keys if cls[k]['order'] % 7 == 0]
    P('l_7 = 0 for all 224 classes, including the %d classes of order divisible by 7 (%s): Z[i]^8 has no 7-torsion in'
      % (len(o7), ', '.join(lab[k] for k in o7)))
    P('  H^1(<g>, -) for any g in G.')
    l3 = [k for k in order_keys if cls[k]['l3'] % 2]
    assert all(cls[k]['order'] == 12 and cls[k]['c'] == 8 and cls[k]['itype'] for k in l3)
    P('classes with l_3 odd (%d, all of order 12, c = 8, in iW): %s' % (len(l3), ', '.join(lab[k] for k in l3)))
    P()
    # ---- F3
    P('== 2. F3 (excess lemma), exact')
    mi = max(cls[k]['multi'] for k in keys if not cls[k]['itype'])
    mmi = max(cls[k]['multmi'] for k in keys if not cls[k]['itype'])
    assert mi == 4 and mmi == 4
    for k in keys:
        if not cls[k]['itype']: assert cls[k]['multi'] == cls[k]['multmi']
    cmin_i = min(cls[k]['c'] for k in keys if cls[k]['itype'])
    assert cmin_i == 4
    P('max over w in W(E8) of the multiplicity of the eigenvalue i (= that of -i): %d; hence c(g) >= 8 - 4 = 4 for every g in iW;' % mi)
    P('min c over the 112 i-coset classes = %d (attained by: %s).' % (cmin_i, ', '.join(lab[k] for k in order_keys if cls[k]['itype'] and cls[k]['c'] == 4)))
    P('Eightfolds (n = 4, m = 8): sum c = 16 + 8 = 24 and dominance needs r >= n^2 + 3 = 19, so the excess sum (c_j - 1) = 24 - r <= 5;')
    P('  a Q(i) datum needs >= 2 i-coset points, each with c - 1 >= 3, so excess >= 6 > 5: no dominant W(E8).mu4 family of Q(i)-Weil eightfolds.')
    P('Sixfolds (n = 3, m = 6): sum c = 22, r >= 12 gives excess <= 10; i-coset points contribute >= 3 each, so exactly 2 of them')
    P('  (4 would need excess >= 12), r <= 22 - 6 = 16, and the W-type non-reflection points have total excess <= 4.')
    P()
    # ---- enumeration
    P('== 3. Enumeration of class data')
    P('Conditions: multiset of nontrivial classes, r points; m = sum c - 16 = 6 (sum c = 22); Chevalley-Weil Hodge numbers')
    P('  (sum age(g_j) - 8, sum age(g_j^-1) - 8) = (3,3) (both orientation conventions give the same condition since')
    P('  age(g) + age(g^-1) = c(g)); r >= 12 (the image of the period map has dimension <= r - 3, the Weil-sixfold domain has')
    P('  dimension n^2 = 9; Severn Cor. "Budget"); an even number >= 2 of points in iW (product one forces evenness; >= 2 makes')
    P('  the character field Q(i)).')
    nonrefl = [k for k in order_keys if cls[k]['c'] >= 2]
    IT = [k for k in nonrefl if cls[k]['itype']]
    WN = [k for k in nonrefl if not cls[k]['itype']]
    def msets(items, budget, start=0):
        yield []
        for a in range(start, len(items)):
            e = cls[items[a]]['c'] - 1
            if e <= budget:
                for rest in msets(items, budget - e, a):
                    yield [items[a]] + rest
    def enum(target_age):
        res = []
        for Im in msets(IT, 10):
            if len(Im) < 2 or len(Im) % 2: continue
            exI = sum(cls[k]['c'] - 1 for k in Im)
            for Wm in msets(WN, 10 - exI):
                sc = sum(cls[k]['c'] for k in Im + Wm)
                p = 22 - sc
                if p < 0: continue
                r = len(Im) + len(Wm) + p
                if r < 12: continue
                ag = sum(cls[k]['age'] for k in Im + Wm) + Fr(p, 2)
                if ag != target_age: continue
                res.append((tuple(Im), tuple(Wm), p))
        return res
    data = enum(Fr(11))
    for Im, Wm, p in data:
        assert len(Im) == 2
        r = 2 + len(Wm) + p
        assert 12 <= r <= 16
        agi = sum(cls[k]['agei'] for k in Im + Wm) + Fr(p, 2)
        assert agi == 11
    data.sort(key=lambda d: (2 + len(d[1]) + d[2], [order_keys.index(k) for k in d[0] + d[1]]))
    def dname(d):
        Im, Wm, p = d
        return ' '.join(lab[k] for k in Im + Wm) + ' R^%d' % p
    P('number of class data: %d' % len(data))
    from collections import Counter
    rc = Counter(2 + len(d[1]) + d[2] for d in data)
    P('by r: ' + ', '.join('r=%d: %d' % (r, rc[r]) for r in sorted(rc)))
    shape = Counter(len(d[1]) for d in data)
    P('by number of W-type non-reflection points: ' + ', '.join('%d: %d' % (s, shape[s]) for s in sorted(shape)))
    n2 = [d for d in data if not d[1] and d[2] == 10]
    P('data of shape (C1, C2, R^10) (two i-coset points, ten reflections, r = 12): %d; of shape (C1, C2, R^p), any p: %d'
      % (len(n2), sum(1 for d in data if not d[1])))
    seven = [d for d in data if any(cls[k]['order'] % 7 == 0 for k in d[0] + d[1])]
    P('data containing a point of order divisible by 7: %d' % len(seven))
    for d in seven: P('   ', dname(d))
    eleven = [k for k in keys if cls[k]['order'] % 11 == 0]
    assert not eleven
    P('classes of order divisible by 11: none (11 does not divide |G| = 2^15 3^5 5^2 7).')
    assert ORDER_G == 2**15 * 3**5 * 5**2 * 7
    # structure constants
    idk = [k for k in keys if cls[k]['order'] == 1][0]
    def struct(d):
        Im, Wm, p = d
        pts = list(Im) + list(Wm) + [RK]*p
        r = len(pts)
        tot = (Fr(0), Fr(0))
        for t in range(nc):
            v = (Fr(1), Fr(0))
            for k in pts: v = mul(v, (Fr(chars[k][t][0]), Fr(chars[k][t][1])))
            dg = chars[idk][t][0]
            tot = add(tot, (v[0] / dg**(r-2), v[1] / dg**(r-2)))
        assert tot[1] == 0
        N = tot[0]
        for k in pts: N = N * cls[k]['size']
        N = N / ORDER_G
        assert N.denominator == 1
        return int(N)
    P()
    P('== 4. Class-level product-one counts N = (prod |C_j| / |G|) sum_chi prod chi(C_j) / chi(1)^(r-2) (exact)')
    Ns = {}
    for d in data:
        Ns[d] = struct(d); assert Ns[d] > 0
    P('N > 0 for all %d data (no datum is excluded by the class-level obstruction); N has between %d and %d decimal digits.'
      % (len(data), min(len(str(v)) for v in Ns.values()), max(len(str(v)) for v in Ns.values())))
    # local-formula prediction (Severn, quoted, unproved): v_q(det h) = sum_j l_q(g_j) mod 2 for the self-dual lattice Z[i]^8
    def predict(d):
        Im, Wm, p = d
        pts = list(Im) + list(Wm)
        S = [q for q in (3, 7) if sum(cls[k]['l%d' % q] for k in pts) % 2]
        return S
    # ---- unbalanced validation data (sum age = 10 or 12), for the sign convention of h
    val = []
    for ta in (Fr(10), Fr(12)):
        vd = enum(ta)
        vd.sort(key=lambda d: (2 + len(d[1]) + d[2], [order_keys.index(k) for k in d[0] + d[1]]))
        val += [(ta, d) for d in vd if not d[1]][:2]
    wmaxc = max([cls[k]['c'] for d in data for k in d[1]] + [0])
    assert wmaxc <= 5
    # ---- GAP part 2: tuples
    def gmat(k):
        fl = cls[k]['flat']
        rows = []
        for i in range(8):
            ent = []
            for j in range(8):
                a, b = fl[2*(8*i + j)], fl[2*(8*i + j) + 1]
                ent.append('%d+%d*E(4)' % (a, b))
            rows.append('[' + ','.join(ent) + ']')
        return '[' + ','.join(rows) + ']'
    recs = []; dmeta = {}
    for n, d in enumerate(data):
        Im, Wm, p = d
        nt = 40 if d in seven else 6
        recs.append('rec(id := %d, seed := %d, I := [%s, %s], Wn := [%s], p := %d, ntup := %d, maxtry := 400, rounds := 40)'
                    % (n + 1, 100003 + 7919*(n + 1), gmat(Im[0]), gmat(Im[1]), ','.join(gmat(k) for k in Wm), p, nt))
        dmeta[n + 1] = d
    for n, (ta, d) in enumerate(val):
        Im, Wm, p = d
        recs.append('rec(id := %d, seed := %d, I := [%s, %s], Wn := [], p := %d, ntup := 1, maxtry := 400, rounds := 40)'
                    % (1001 + n, 500009 + 104729*(n + 1), gmat(Im[0]), gmat(Im[1]), p))
        dmeta[1001 + n] = d
    code2 = GAP_PART2.replace('for D in DATA do', 'DATA := [' + ',\n'.join(recs) + '];\nfor D in DATA do', 1)
    lines2 = run_gap(code2, 'part2 (tuple construction)')
    tuples = {}; done = {}; fallbacks = {}
    for ln in lines2:
        if ln.startswith('TUP ') or ln.startswith('FALLBACK '):
            tag, rest = ln.split(' ', 1)
            f = rest.split(' ; ')
            i = int(f[0]); H = int(f[1]); roles = ast.literal_eval(f[2]); mats = ast.literal_eval(f[3])
            (tuples if tag == 'TUP' else fallbacks).setdefault(i, []).append((H, roles, mats))
        elif ln.startswith('DONE '):
            f = ln[5:].split(' ; '); done[int(f[0])] = (int(f[1]), int(f[2]))
    log('parsed', sum(len(v) for v in tuples.values()), 'generating tuples')
    def to_column_tuple(i, roles, mats):
        d = dmeta[i]; Im, Wm, p = d
        lab_of = []
        for ro in roles:
            if ro == -1: lab_of.append(Im[0])
            elif ro == -2: lab_of.append(Im[1])
            elif ro == 0: lab_of.append(RK)
            else: lab_of.append(Wm[ro - 1])
        Ms = [from_flat(fl) for fl in mats]
        Tc = list(reversed(Ms)); kc = list(reversed(lab_of))
        # spectrum-level check that each entry lies in its claimed class (power traces j = 1..8)
        for g, k in zip(Tc, kc):
            assert power_traces(g) == cls[k]['tr'], 'tuple entry has the wrong spectrum'
        assert Counter(kc) == Counter(list(Im) + list(Wm) + [RK]*p)
        return Tc, kc
    def genus(H, kc):
        r = len(kc)
        x = Fr(H) * (r - 2 - sum(Fr(1, cls[k]['order']) for k in kc)) / 2 + 1
        assert x.denominator == 1
        return int(x)
    def braid(T, rng, nmoves):
        T = list(T)
        for _ in range(nmoves):
            j = rng.randrange(len(T) - 1)
            a, b = T[j], T[j+1]
            if rng.randrange(2): T[j], T[j+1] = b, ginv(b) * a * b
            else: T[j], T[j+1] = a * b * ginv(a), a
        return T
    # ---- validation of the sign convention on unbalanced data
    P()
    P('== 5. Validation of the cup-product normalization on unbalanced data (sum age = 10 or 12; Hodge numbers (2,4)/(4,2))')
    for n, (ta, d) in enumerate(val):
        i = 1001 + n
        lst = tuples.get(i) or fallbacks.get(i)
        assert lst, 'no validation tuple'
        H, roles, mats = lst[0]
        Tc, kc = to_column_tuple(i, roles, mats)
        res = analyse(Tc)
        h10 = sum(cls[k]['age'] for k in kc) - 8; h01 = sum(cls[k]['agei'] for k in kc) - 8
        assert res['m'] == 6 and res['sig'] == (h01, h10), (res['sig'], h10, h01)
        P('  %s : |<tuple>| = %d ; (sum age(g)-8, sum age(g^-1)-8) = (%s, %s) ; signature of h = iS: %s' % (dname(d), H, h10, h01, res['sig']))
    P('  => in this normalization h = iS has signature (sum age(g_j^-1) - 8, sum age(g_j) - 8): consistent with the')
    P('     Chevalley-Weil prediction (Severn transfer-theorem eq. after Prop. "defect": dims sum age(g^-1) - d and sum age(g) - d).')
    # ---- main survey
    P()
    P('== 6. Survey: one line per datum (tuples generate G unless stated)')
    P('Columns: #, datum, r, family dim r-3, N digits, tuples found / GAP attempts, genus of the G-cover (Riemann-Hurwitz),')
    P('  det h of each tuple (in the computed basis), class of each; local-formula prediction; braid check.')
    allres = {}
    classes_seen = Counter()
    nonsplit_rows = []
    total_tuples = 0
    t_an = time.time()
    for n, d in enumerate(data):
        i = n + 1
        found, tries = done[i]
        lst = tuples.get(i, [])
        Im, Wm, p = d
        r = 2 + len(Wm) + p
        rows = []
        for (H, roles, mats) in lst:
            Tc, kc = to_column_tuple(i, roles, mats)
            res = analyse(Tc)
            assert res['m'] == 6 and res['sig'] == (3, 3) and res['dimZ'] == 14 and res['dimB'] == 8
            assert sum(res['c']) == 22 and res['c'] == [cls[k]['c'] for k in kc]
            dl = -res['detH']; assert dl > 0
            S = qi_class(dl)
            rows.append(dict(H=H, kc=kc, T=Tc, det=res['detH'], S=S, g=genus(H, kc)))
            total_tuples += 1
        # braid image of the first tuple
        bstat = '-'
        if rows:
            rng = random.Random(424242 + i)
            Tb = braid(rows[0]['T'], rng, 4*r)
            resb = analyse(Tb, shift_seed=3)
            assert resb['m'] == 6 and resb['sig'] == (3, 3)
            Sb = qi_class(-resb['detH'])
            assert Sb == rows[0]['S'], 'discriminant class changed under braid moves'
            bstat = 'braid image (%d moves): det %s, same class' % (4*r, factor_str(resb['detH']))
        pred = predict(d)
        seen = sorted(set(tuple(x['S']) for x in rows))
        for x in rows: classes_seen[tuple(x['S'])] += 1
        allres[d] = dict(rows=rows, seen=seen, pred=pred, tries=tries, found=found, bstat=bstat)
        if any(x for x in seen): nonsplit_rows.append(d)
        if not rows:
            fb = fallbacks.get(i)
            P('#%d | %s | r=%d | dim %d | N %d digits | NO generating tuple in %d attempts%s'
              % (i, dname(d), r, r - 3, len(str(Ns[d])), tries, ('' if not fb else ' (fallback subgroup order %d)' % fb[0][0])))
            continue
        gs = sorted(set(x['g'] for x in rows))
        P('#%d | %s | r=%d | dim %d | N %d digits | %d/%d | genus %s | det h: %s | classes: %s | predicted: %s | %s'
          % (i, dname(d), r, r - 3, len(str(Ns[d])), found, tries, ','.join(map(str, gs)),
             ', '.join(factor_str(x['det']) for x in rows), ' '.join(cls_name(x['S']) for x in rows), cls_name(pred), bstat))
    log('analysis of tuples done in %.1fs' % (time.time() - t_an))
    P()
    P('== 7. Summary')
    nd_with = sum(1 for d in data if allres[d]['rows'])
    P('data: %d ; data with >= 1 generating product-one tuple: %d ; generating tuples analysed: %d (+ %d braid images)'
      % (len(data), nd_with, total_tuples, nd_with))
    for S, cnt in sorted(classes_seen.items()):
        P('  class %s : %d tuples' % (cls_name(list(S)), cnt))
    multi = [d for d in data if len(allres[d]['seen']) > 1]
    P('data on which two tuples gave different classes (hence different braid orbits): %d' % len(multi))
    for d in multi: P('   ', dname(d), [cls_name(list(S)) for S in allres[d]['seen']])
    agree = sum(1 for d in data for x in allres[d]['rows'] if x['S'] == allres[d]['pred'])
    P('tuples whose class agrees with the local-formula prediction  v_q(det h) = sum_j l_q(g_j) mod 2 (q = 3, 7; Severn, quoted, unproved;')
    P('  Lambda = Z[i]^8 is self-dual because det C = 1): %d of %d' % (agree, total_tuples))
    assert agree == total_tuples
    predc = Counter(tuple(allres[d]['pred']) for d in data)
    P('local-formula prediction over all %d data: ' % len(data) + ', '.join('%s: %d' % (cls_name(list(S)), c) for S, c in sorted(predc.items())))
    P('nonsplit data found (class observed on a generating tuple):')
    for d in nonsplit_rows:
        P('   %s : %s' % (dname(d), ' '.join(cls_name(list(S)) for S in allres[d]['seen'])))
    hasq = {q: [d for d in data for x in allres[d]['rows'] if q in x['S']] for q in (3, 7, 11)}
    P('tuples with 7 in the class: %d ; with 11: %d ; with 3: %d' % (len(hasq[7]), len(hasq[11]), len(hasq[3])))
    primes = Counter()
    for d in data:
        for x in allres[d]['rows']:
            v = abs(x['det'])
            for n_ in (v.numerator, v.denominator):
                if n_ > 1:
                    for pp, e in fmpz(n_).factor(): primes[int(pp)] += 1
    P('primes dividing some computed det h (numerator or denominator; basis-dependent), with number of tuples: %s'
      % ', '.join('%d: %d' % (pp, primes[pp]) for pp in sorted(primes)))
    P('no point of any datum has l_7 > 0 (no class of G does), so the local formula predicts an even v_7(det h) for every tuple.')
    # ---- order 7
    P()
    P('== 8. The data with a point of order divisible by 7 (targets [-7], [-21])')
    for d in seven:
        A = allres[d]; Im, Wm, p = d
        P('datum %s : r = %d, family dimension %d (= 9), N = %d' % (dname(d), 2 + len(Wm) + p, 2 + len(Wm) + p - 3, Ns[d]))
        for k in Im + Wm:
            c = cls[k]
            P('   point %s : order %d, c %d, age %s, |C_G| %d, real %s, l_3 %d, l_7 %d, spectrum %s' % (c['label'], c['order'], c['c'], c['age'], c['cent'],
              'yes' if c['real'] else 'no', c['l3'], c['l7'], specstr(c)))
        P('   generating tuples: %d (GAP attempts %d); genus %s; signature (3,3), m = 6 for all' % (len(A['rows']), A['tries'], sorted(set(x['g'] for x in A['rows']))))
        P('   det h values: %s' % ', '.join(factor_str(x['det']) for x in A['rows']))
        P('   classes: %s ; local-formula prediction %s ; %s' % (sorted(set(cls_name(x['S']) for x in A['rows'])), cls_name(A['pred']), A['bstat']))
    P()
    P('== 9. Comparison with AJ-3 F4/F5')
    P('F4: total data %d (AJ-3: 257); data with a 7-divisible point: %d (AJ-3: 2)' % (len(data), len(seven)))
    n2res = [allres[d] for d in n2]
    nsplit = sum(1 for A in n2res if A['rows'] and all(not S for S in A['seen']))
    nns = [d for d in n2 if any(S for S in allres[d]['seen'])]
    P('F5: shape (C1,C2,R^10): %d data, all with tuples: %s; all tuples split: %d data; data with a nonsplit tuple: %d'
      % (len(n2), all(allres[d]['rows'] for d in n2), nsplit, len(nns)))
    for d in nns: P('   ', dname(d), [cls_name(list(S)) for S in allres[d]['seen']])
    P('END OF OUTPUT')
    log('total %.1fs' % (time.time() - T0))

if __name__ == '__main__':
    main()
