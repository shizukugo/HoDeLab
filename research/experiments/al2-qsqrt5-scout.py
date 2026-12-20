"""AL-2 -- exact scout for K = Q(sqrt-5): cover sources of K-Weil sixfolds (K-dim 6, (3,3)) and split-route eightfolds
(K-dim 8, (4,4)) over P^1, and the rStation 115 descent case (b) W(H4).mu4.

Purpose (all exact; zero floating point):
  Part 1  Cyclic covers y^m = prod (x - t_j)^{a_j} (m = 20, 40, 60): Chevalley-Weil Hodge numbers of every eigenspace
          (checked against Riemann-Hurwitz), the Q(zeta_d)-pieces with 20 | d (exactly those carrying K), their Q- and
          K-dimensions, K-Hodge numbers and period-domain dimensions; the divisibility obstruction.
  Part 2  Character screen: finite groups G with a faithful irreducible chi, Q(chi) = Q(sqrt-5) exactly.  Search space:
          (A) SmallGroups of every order n <= 500 with 20 | n, filtered by 20 | exp(G) and Z(G) cyclic (both necessary);
          (B) every non-duplicate ordinary table of CTblLib having an element order divisible by 20;
          (C) G(20,p,2) for p | 20, G(20,1,3) = C20 wr S3, W(H4).mu4 and its Galois-twisted extension (W(H4).mu4):<alpha>.
          For every such chi: c(g), ages (eigenvalue multiplicities from chi on powers), the number of classes with c = 1, 2,
          a Schur-index certificate (gcd of eigenvalue-(+-1) multiplicities on cyclic subgroups), and the exact maximum of
          r over class multisets with sum c = 2d+6, sum age = d+3 (sixfold) and sum c = 2d+8, sum age = d+4 (eightfold).
  Part 3  rStation 115 Thm 3 (b): G'' = W(H4).mu4 (|G''| = 28800), F = Q(sqrt5, i), K = Q(sqrt-5).  Reconstructs Table 1 (b)
          (all class multisets with sum rank = 14, N' >= 11, twisted, Chevalley-Weil h^{1,0}(U^t) = 3 for all t, nonzero
          product-one count); product-one generating witnesses; parabolic H^1 (dim 6), Hodge numbers per embedding of F, the
          cup-product Hermitian form (signature at both real places of Q(sqrt5), det); and, on the Hurwitz component of each
          witness, an exact monodromy certificate: an element gamma of the braid stabiliser whose powers are never
          conjugate to their sigma'-conjugates (sigma' = the automorphism of F fixing K), which excludes a flat isomorphism
          H^1(B',U) = H^1(B',U^sigma') over any finite-index subgroup.
  Part 4  Survivors: none (the obstruction verdict is printed).

Run from the repository root (about 10-13 minutes wall clock; the Part 2 GAP scan, ~9 min, runs in parallel with Parts 1 and 3):
    python3 research/experiments/al2-qsqrt5-scout.py > research/experiments/al2-qsqrt5-scout.out
Dependencies: Python 3.9 standard library; GAP 4.14.0 with SmallGrp and CTblLib, called via subprocess with code on
stdin (path ~/opt/gap-4.14.0/gap, overridable by the environment variable GAP).  Deterministic: Python random.Random with
fixed seeds; no GAP class numbers, timings or paths in stdout (timings go to stderr).
Sources: rStation paper 115 (lelong_ridge, cm_symmetry_scout, 'Field descent for reflection-type cover sources of Weil
sixfolds', v1, 6 Nov 2026, unrefereed; https://rstation.ai/problems/hodge_conjecture/papers/115, retrieved 2026-12-20),
Theorem 3 and Table 1; the parabolic-cohomology / cup-product / Fox-calculus code pattern of
research/experiments/ak2-qi-18pt-eightfold.py (adapted from Q(i) to F = Q(sqrt5, i)).
"""
import os, sys, time, random, subprocess
from fractions import Fraction as Fr
from math import gcd
from itertools import combinations_with_replacement as cwr
from collections import Counter

T_START = time.time()
def stamp(label): print('[%s: %.1fs]' % (label, time.time() - T_START), file=sys.stderr, flush=True)
GAP = os.environ.get('GAP', os.path.expanduser('~/opt/gap-4.14.0/gap'))
import threading
def gap_start(code):
    """start GAP on `code` (fed on stdin) in a background thread; returns a handle for gap_finish"""
    p = subprocess.Popen([GAP, '-q', '-o', '8g', '--quitonbreak'], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, universal_newlines=True)
    res = {}
    def run(): res['out'], res['err'] = p.communicate(code)
    th = threading.Thread(target=run); th.start()
    return (p, th, res)
def gap_finish(h, code, tag):
    p, th, res = h
    th.join()
    out, err = res['out'], res['err']
    assert p.returncode == 0, (tag, err[-2000:], out[-2000:])
    assert 'Error' not in out and 'Syntax' not in out, (tag, out[-3000:])
    assert ('%s DONE' % tag) in out, (tag, out[-2000:])
    return out
def phi(n): return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)
def chiK(k):
    """the quadratic character of K = Q(sqrt-5) (conductor 20): sigma_k fixes sqrt-5 iff chiK(k) = 1 (k prime to 20)"""
    assert gcd(k, 20) == 1
    return 1 if k % 20 in (1, 3, 7, 9) else -1

# =====================================================================================================================
GAP_P2 = r'''
SetPrintFormattingStatus("*stdout*", false);;
SGMAX := 500;;
IsKChar := function(chi)
  local N, gens, j0, Hg, k;
  N := Conductor(chi);
  if N mod 20 <> 0 then return false; fi;
  if chi = ComplexConjugate(chi) then return false; fi;
  gens := Flat(GeneratorsPrimeResidues(N).generators);
  j0 := First(gens, k -> Jacobi(-5, k) = -1);
  Hg := Concatenation(Filtered(gens, k -> Jacobi(-5,k) = 1), List(Filtered(gens, k -> Jacobi(-5,k) = -1), k -> (k*j0) mod N), [j0^2 mod N]);
  for k in Hg do if GaloisCyc(chi,k) <> chi then return false; fi; od;
  return true;
end;;
NTABLES := 0;;
ReportTable := function(src, label, tbl)
  local irr, ords, sizes, pm, maxo, t, idx, chi, d, Tmax, i, o, vals, m1, mm1, c, mults, age, j, out, sg, nc1, nc2, cj;
  ords := OrdersClassRepresentatives(tbl);
  if ForAll(ords, o -> o mod 20 <> 0) then return; fi;
  NTABLES := NTABLES + 1;
  irr := Irr(tbl); sizes := SizesConjugacyClasses(tbl);
  pm := []; maxo := Maximum(ords);
  for idx in [1..Length(irr)] do
    chi := irr[idx];
    if Length(ClassPositionsOfKernel(chi)) > 1 then continue; fi;
    if not IsKChar(chi) then continue; fi;
    if Field(Rationals, ValuesOfClassFunction(chi)) <> Field(Rationals, [Sqrt(-5)]) then Error("field test"); fi;
    if Length(pm) = 0 then pm := List([1..maxo], t -> PowerMap(tbl, t)); fi;
    d := chi[1]; Tmax := 2*d + 8; out := []; sg := d; nc1 := 0; nc2 := 0;
    cj := Position(irr, ComplexConjugate(chi));
    for i in [2..Length(ords)] do
      o := ords[i];
      vals := List([0..o-1], function(t) if t = 0 then return d; else return chi[pm[t][i]]; fi; end);
      m1 := Sum(vals) / o;
      sg := Gcd(sg, m1);
      if o mod 2 = 0 then mm1 := Sum([0..o-1], t -> vals[t+1] * (-1)^t) / o; sg := Gcd(sg, mm1); fi;
      c := d - m1;
      if c = 1 then nc1 := nc1 + 1; fi;
      if c = 2 then nc2 := nc2 + 1; fi;
      if c > Tmax then continue; fi;
      mults := List([0..o-1], j -> Sum([0..o-1], t -> vals[t+1] * E(o)^(-j*t)) / o);
      if not ForAll(mults, x -> IsInt(x) and x >= 0) then Error("mults"); fi;
      age := Sum([0..o-1], j -> mults[j+1] * j / o);
      Add(out, Concatenation(String(o), ":", String(c), ":", String(NumeratorRat(age)), "/", String(DenominatorRat(age)), ":", String(sizes[i])));
    od;
    Print("CHI ", src, " ", label, " ", Size(tbl), " ", d, " ", idx, " ", cj, " ", Length(ords), " ", sg, " ", nc1, " ", nc2, " ", JoinStringsWithSeparator(out, " "), "\n");
  od;
end;;
for n in [20, 40 .. SGMAX] do
  NTABLES := 0;
  for k in [1..NrSmallGroups(n)] do
    G := SmallGroup(n, k);
    if Exponent(G) mod 20 <> 0 then continue; fi;
    if not IsCyclic(Centre(G)) then continue; fi;
    ReportTable("SG", Concatenation("SmallGroup(", String(n), ",", String(k), ")"), CharacterTable(G));
  od;
  Print("ORDER ", n, " ", NrSmallGroups(n), " ", NTABLES, "\n");
od;
names := AllCharacterTableNames(IsDuplicateTable, false);;
NTABLES := 0;;
for nm in names do
  tbl := CharacterTable(nm);
  if tbl = fail then continue; fi;
  ReportTable("CTblLib", ReplacedString(nm, " ", "_"), tbl);
od;
Print("CTBLLIB ", Length(names), " ", NTABLES, "\n");
GmpnPerm := function(m, p, n)
  local pt, gens;
  pt := function(i, a) return (i-1)*m + (a mod m) + 1; end;
  gens := List([1..n-1], i -> PermList(List([1..n*m], function(x) local j, a; j := QuoInt(x-1, m)+1; a := (x-1) mod m;
            if j = i then return pt(i+1,a); elif j = i+1 then return pt(i,a); else return x; fi; end)));
  Add(gens, PermList(List([1..n*m], function(x) local j, a; j := QuoInt(x-1, m)+1; a := (x-1) mod m;
            if j = 1 then return pt(1,a+p); else return x; fi; end)));
  Add(gens, PermList(List([1..n*m], function(x) local j, a; j := QuoInt(x-1, m)+1; a := (x-1) mod m;
            if j = 1 then return pt(1,a+1); elif j = 2 then return pt(2,a-1); else return x; fi; end)));
  return Group(gens);
end;;
for p in DivisorsInt(20) do
  G := GmpnPerm(20, p, 2);
  if Size(G) <> 800 / p then Error("Gmpn order"); fi;
  ReportTable("NAMED", Concatenation("G(20,", String(p), ",2)"), CharacterTable(G));
od;
ReportTable("NAMED", "G(20,1,3)=C20wrS3", CharacterTableWreathSymmetric(CharacterTable("Cyclic", 20), 3));
tau := (1+Sqrt(5))/2;;
A := [[2,-tau,0,0],[-tau,2,-1,0],[0,-1,2,-1],[0,0,-1,2]];;
S := List([1..4], function(i) local M; M := List(IdentityMat(4), ShallowCopy); M[i] := M[i] - A[i]; return M; end);;
GH := Group(Concatenation(S, [E(4)*IdentityMat(4)]));;
hom := IsomorphismPermGroup(GH);; P := Image(hom);;
tblP := CharacterTable(P);;
Print("WH4MU4 ", Size(P), " ", NrConjugacyClasses(tblP), " ", JoinStringsWithSeparator(List(Collected(List(Irr(tblP), x -> Field(Rationals, ValuesOfClassFunction(x)))), x -> Concatenation(String(x[1]), "=", String(x[2]))), ";"), "\n");
ReportTable("NAMED", "W(H4).mu4", tblP);
ccP := ConjugacyClasses(tblP);;
U := ClassFunction(tblP, List(ccP, c -> TraceMat(PreImagesRepresentative(hom, Representative(c)))));;
if not U in Irr(tblP) then Error("U"); fi;
Ug := GaloisCyc(U, 3);;
aut := AutomorphismGroup(P);;
al := First(aut, a -> Order(a) = 2 and ForAll([1..Length(ccP)], i -> U[PositionProperty(ccP, d -> Representative(ccP[i])^a in d)] = Ug[i]));;
if al = fail or IsInnerAutomorphism(al) then Error("alpha"); fi;
SD := SemidirectProduct(Group(al), P);;
ReportTable("NAMED", "(W(H4).mu4):<alpha>", CharacterTable(SD));
Print("P2 DONE\n");
'''

GAP_P3 = r'''
SetPrintFormattingStatus("*stdout*", false);;
sp := 0;; full := 0;;
tau := (1+Sqrt(5))/2;;
A := [[2,-tau,0,0],[-tau,2,-1,0],[0,-1,2,-1],[0,0,-1,2]];;
S := List([1..4], function(i) local M; M := List(IdentityMat(4), ShallowCopy); M[i] := M[i] - A[i]; return M; end);;
W := Group(S);;
G := Group(Concatenation(S, [E(4)*IdentityMat(4)]));;
if Size(W) <> 14400 or Size(G) <> 28800 then Error("orders"); fi;
cc := ConjugacyClasses(G);;
tbl := CharacterTable(G);;
if ConjugacyClasses(tbl) <> cc then Error("class order"); fi;
irr := Irr(tbl);;
ex := Exponent(G);;
units := PrimeResidues(ex);;
BF := Basis(Field(Rationals, [Sqrt(5), E(4)]), [1, Sqrt(5), E(4), E(4)*Sqrt(5)]);;
Print("P3HEAD ", Size(W), " ", Size(G), " ", Length(cc), " ", ex, "\n");
Spec := function(g)
  local o, tr, j, t, m;
  o := Order(g); tr := List([0..o-1], t -> TraceMat(g^t));
  m := List([0..o-1], j -> Sum([0..o-1], t -> tr[t+1]*E(o)^(-j*t))/o);
  return Filtered(List([0..o-1], j -> [j/o, m[j+1]]), x -> x[2] <> 0);
end;;
info := [];;
for i in [1..Length(cc)] do
  g := Representative(cc[i]);
  sp := Spec(g);
  Add(info, rec(o := Order(g), rk := RankMat(g - One(g)), inW := g in W, size := Size(cc[i]), cent := Size(G)/Size(cc[i]), sp := sp,
     ages := List(units, t -> Sum(sp, x -> x[2] * ((t * NumeratorRat(x[1])) mod DenominatorRat(x[1])) / DenominatorRat(x[1]))),
     cp := List(CoefficientsOfUnivariatePolynomial(CharacteristicPolynomial(g)), x -> Coefficients(BF, x))));
od;
SpecStr := sp -> JoinStringsWithSeparator(List(sp, x -> Concatenation(String(x[1]), "x", String(x[2]))), ",");;
for i in [1..Length(cc)] do
  Print("CLS ", i, "|", info[i].o, "|", info[i].rk, "|", info[i].inW, "|", info[i].size, "|", info[i].cent, "|",
        SpecStr(info[i].sp), "|", JoinStringsWithSeparator(List(info[i].cp, v -> JoinStringsWithSeparator(List(v, String), ",")), ";"), "\n");
od;
refl := Filtered([1..Length(cc)], i -> info[i].rk = 1);;
FrobCount := function(cls)
  local s;
  s := Sum(irr, chi -> Product(cls, i -> chi[i]) / chi[1]^(Length(cls)-2));
  return Product(cls, i -> info[i].size) / Size(G) * s;
end;;
nonref := Filtered([2..Length(cc)], i -> info[i].rk >= 2);;
cands := [];;
for k in [0..3] do
  for M in Combinations(Concatenation(List(nonref, i -> List([1..3], j -> i))), k) do
    if Sum(M, i -> info[i].rk - 1) > 3 then continue; fi;
    nR := 14 - Sum(M, i -> info[i].rk);
    if nR < 0 or nR + k < 11 then continue; fi;
    if ForAll(M, i -> info[i].inW) then continue; fi;
    full := Concatenation(M, List([1..nR], j -> refl[1]));
    if not ForAll([1..Length(units)], u -> Sum(full, i -> info[i].ages[u]) - 4 = 3) then continue; fi;
    N := FrobCount(full);
    if N = 0 then continue; fi;
    Add(cands, [M, nR, N]);
  od;
od;
Print("NREFLCLASSES ", Length(refl), "\n");
for c in Set(cands) do Print("TAB1 ", c[2], "|", JoinStringsWithSeparator(List(c[1], String), ","), "|", c[3], "\n"); od;
Print("P3 DONE\n");
'''

# start the long GAP scan of Part 2 in the background
P2PROC = gap_start(GAP_P2)
P3PROC = gap_start(GAP_P3)

# =====================================================================================================================
print('AL-2 exact scout for K = Q(sqrt-5) (discriminant -20; ramified primes 2, 5; K in Q(zeta_20)).')
print('Conventions: sixfold target = K-dim 6, Hodge (3,3), r_eff >= 12 (family dim >= 9); eightfold target = K-dim 8, (4,4),')
print('r_eff >= 19 (dominant, dim >= 16) or r_eff = 18 (hypersurface, dim 15).')
print('\n== Part 1: cyclic covers y^m = prod (x - t_j)^{a_j} ==')
print('Chevalley-Weil: on the eigenspace where y -> zeta_m y acts on forms by zeta^k: h10_k = -1 + sum_j <-k a_j/m>,')
print('h01_k = -1 + sum_j <k a_j/m> (when some k a_j != 0 mod m), dim = N_k - 2, N_k = #{j : m does not divide k a_j}.')
H20 = [k for k in range(1, 20) if gcd(k, 20) == 1 and chiK(k) == 1]
assert H20 == [1, 3, 7, 9]
print('Gal(Q(zeta_20)/K) = {1,3,7,9} mod 20 (exactly the k with sigma_k(sqrt-5) = sqrt-5): True')

def cw_eigen(m, a, k):
    N = sum(1 for x in a if (k * x) % m)
    if N == 0: return (0, 0)
    s1 = sum((-k * x) % m for x in a); s2 = sum((k * x) % m for x in a)
    assert s1 % m == 0 and s2 % m == 0
    h10, h01 = s1 // m - 1, s2 // m - 1
    assert h10 + h01 == N - 2 and h10 >= 0 and h01 >= 0
    return (h10, h01)
def genus(m, a):
    t = -2 * m + sum(m - gcd(m, x) for x in a); assert t % 2 == 0; return 1 + t // 2
def piece(d, b, m=None, a=None):
    """the Q(zeta_d)-piece; b = residues mod d not divisible by d (from a cover of degree m, or standalone)"""
    prim = [k for k in range(1, d) if gcd(k, d) == 1]
    if m is None: hk = {k: cw_eigen(d, b, k) for k in prim}
    else: hk = {k: cw_eigen(m, a, k * (m // d)) for k in prim}
    N = len(b)
    if N == 0: return None
    for k in prim: assert sum(hk[k]) == N - 2
    qdim = sum(sum(hk[k]) for k in prim)
    assert qdim == phi(d) * (N - 2)
    Kp = (sum(hk[k][0] for k in prim if chiK(k) == 1), sum(hk[k][1] for k in prim if chiK(k) == 1))
    Km = (sum(hk[k][0] for k in prim if chiK(k) == -1), sum(hk[k][1] for k in prim if chiK(k) == -1))
    assert Kp == (Km[1], Km[0])
    pdom = sum(hk[k][0] * hk[k][1] for k in prim); assert pdom % 2 == 0
    return dict(N=N, qdim=qdim, Kdim=qdim // 2, Khodge=Kp, pdom=pdom // 2)

# (1a) divisibility: K in Q(zeta_d) iff 20 | d, and then 8 | phi(d)
for d in range(1, 241):
    Hd = set((k % d) for k in range(1, 20 * d + 1) if gcd(k, 20 * d) == 1 and chiK(k) == 1)
    units_d = set(k for k in range(d) if gcd(k, d) == 1) if d > 1 else {0}
    contains_K = (Hd != units_d)            # the image of Gal(./K) in (Z/d)^x is proper iff K is inside Q(zeta_d)
    assert contains_K == (d % 20 == 0), d
    if d % 20 == 0: assert phi(d) % 8 == 0
print('For 1 <= d <= 240: K is contained in Q(zeta_d) iff 20 | d, and then 8 | phi(d) (in general: 20 | d => phi(20) | phi(d)): True')
print('Hence the K-carrying part of H^1 of ANY cyclic cover of P^1 is a sum of Q(zeta_d)-pieces with 20 | d, each of Q-dim')
print('phi(d)(N_d - 2) = 0 mod 8.  A K-Weil sixfold has Q-dim 12, not = 0 mod 8: impossible (PROVED, any m).')
print('An eightfold piece needs Q-dim 16 = phi(d)(N_d - 2): (d, N_d) in {(20, 4), (40, 3), (60, 3)} (phi(d) = 8, 16, 16).')

# (1b) enumeration of all covers with small r: Riemann-Hurwitz check and K-carrying pieces
for (m, rmax) in ((20, 6), (40, 5), (60, 4)):
    ncov = 0; kd_seen = Counter(); w44 = []; ds = [d for d in range(20, m + 1, 20) if m % d == 0]
    for r in range(3, rmax + 1):
        for a in cwr(range(1, m), r):
            if sum(a) % m or gcd(m, gcd(*a) if len(a) > 1 else a[0]) != 1: continue
            ncov += 1
            g = genus(m, a)
            assert sum(cw_eigen(m, a, k)[0] for k in range(1, m)) == g
            tot = 0
            for d in ds:
                b = tuple(x % d for x in a if x % d)
                p = piece(d, b, m, a)
                if p is None: continue
                tot += p['qdim']
                if p['Kdim'] == 8 and p['Khodge'] == (4, 4): w44.append((m, a, d, p))
            assert tot % 8 == 0 and tot != 12
            kd_seen[tot // 2] += 1
    print('m = %d, 3 <= r <= %d: %d connected covers (exponent multisets); sum of h10_k = genus for all: True;'
          ' K-dims of the K-carrying part that occur: %s; K-dim 6 occurs: False' % (m, rmax, ncov, sorted(kd_seen)))
    if w44:
        print('   pieces of K-dim 8 with K-Hodge (4,4): %d; their (d, N_d, period-domain dim) values: %s' % (
            len(w44), sorted(Counter((x[2], x[3]['N'], x[3]['pdom']) for x in w44).items())))
# standalone pieces: all residue patterns of the three eightfold-sized types
for d, N in ((20, 4), (40, 3), (60, 3)):
    res = []
    for b in cwr(range(1, d), N):
        if sum(b) % d: continue
        res.append(piece(d, b))
    w = [p for p in res if p['Khodge'] == (4, 4)]
    assert all(p['Kdim'] == 8 for p in res)
    mx = max(p['pdom'] for p in w)
    print('d = %d, N_d = %d: %d residue patterns, %d with K-Hodge (4,4); max period-domain dim of the Q(zeta_d)-structure'
          ' = %d; moduli of the N_d points = %d; both < 16' % (d, N, len(res), len(w), mx, N - 3))
    assert mx < 16 and N - 3 < 16
print('Part 1 verdict (PROVED + COMPUTED): no cyclic cover of P^1 of any degree has a K-Weil sixfold as a sum of isotypic pieces;')
print('a K-dim 8 (4,4) piece exists (d = 20, N = 4; d = 40, 60, N = 3) but carries Q(zeta_d) (degree 8 or 16 > 2), so its generic')
print('endomorphism field is not K, and its period image has dimension <= N_d - 3 <= 1 < 16.')
stamp('part 1')

# =====================================================================================================================
# Part 3 first (Python + small GAP run), Part 2 collected afterwards
FZ = (Fr(0),) * 4; F1 = (Fr(1), Fr(0), Fr(0), Fr(0)); FI = (Fr(0), Fr(0), Fr(1), Fr(0))
def fr(a, b=0, c=0, d=0): return (Fr(a), Fr(b), Fr(c), Fr(d))
def fadd(x, y): return (x[0]+y[0], x[1]+y[1], x[2]+y[2], x[3]+y[3])
def fsub(x, y): return (x[0]-y[0], x[1]-y[1], x[2]-y[2], x[3]-y[3])
def fneg(x): return (-x[0], -x[1], -x[2], -x[3])
def fmul(x, y):
    a1, b1, c1, d1 = x; a2, b2, c2, d2 = y
    return (a1*a2 + 5*b1*b2 - c1*c2 - 5*d1*d2, a1*b2 + b1*a2 - c1*d2 - d1*c2,
            a1*c2 + 5*b1*d2 + c1*a2 + 5*d1*b2, a1*d2 + b1*c2 + c1*b2 + d1*a2)
def fconj(x): return (x[0], x[1], -x[2], -x[3])                 # complex conjugation i -> -i
def fsigp(x): return (x[0], -x[1], -x[2], x[3])                 # sigma': sqrt5 -> -sqrt5, i -> -i ; fixes sqrt-5 = i sqrt5
def finv(x):
    a, b, c, d = x
    n0 = a*a + 5*b*b + c*c + 5*d*d; n1 = 2*a*b + 2*c*d
    mm_ = n0*n0 - 5*n1*n1; assert mm_ != 0
    return fmul(fconj(x), (n0/mm_, -n1/mm_, Fr(0), Fr(0)))
def fs(x):
    """a + b sqrt5 + i (c + d sqrt5), printed with s = sqrt5"""
    names = ['', 's', 'i', 'i*s']; out = []
    for v, nm in zip(x, names):
        if not v: continue
        mag = abs(v); sgn = '-' if v < 0 else '+'
        body = (str(mag) if (mag != 1 or not nm) else '') + (('*' if mag != 1 else '') + nm if nm else '')
        out.append((sgn, body))
    if not out: return '0'
    s = ('-' if out[0][0] == '-' else '') + out[0][1]
    for sg, b in out[1:]: s += ' %s %s' % (sg, b)
    return s
assert fs(fr(-5, -1)) == '-5 - s' and fs(fr(Fr(-3, 2), Fr(3, 2))) == '-3/2 + 3/2*s'
assert fmul(fr(0, 1), fr(0, 1)) == fr(5) and fmul(FI, FI) == fr(-1)
assert fsigp(fr(0, 0, 0, 1)) == fr(0, 0, 0, 1) and fmul(fr(0, 0, 0, 1), fr(0, 0, 0, 1)) == fr(-5)
def dot(r, c):
    s = FZ
    for x, y in zip(r, c):
        if x != FZ and y != FZ: s = fadd(s, fmul(x, y))
    return s
def mm(A, B):
    Bt = list(zip(*B)); return [[dot(r, c) for c in Bt] for r in A]
def mv(A, v): return [dot(r, v) for r in A]
def vadd(u, v): return [fadd(a, b) for a, b in zip(u, v)]
def vsub(u, v): return [fsub(a, b) for a, b in zip(u, v)]
def vsc(c, v): return [fmul(c, a) for a in v]
def eye(n): return [[F1 if i == j else FZ for j in range(n)] for i in range(n)]
def msub(A, B): return [[fsub(a, b) for a, b in zip(r, s)] for r, s in zip(A, B)]
def msc(c, A): return [[fmul(c, a) for a in r] for r in A]
def mapm(f, A): return [[f(a) for a in r] for r in A]
def mtr(A): return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]
def trace(A):
    s = FZ
    for i in range(len(A)): s = fadd(s, A[i][i])
    return s
def rref(M):
    M = [list(r) for r in M]; piv = []; rr = 0
    nc = len(M[0]) if M else 0
    for c in range(nc):
        p = next((i for i in range(rr, len(M)) if M[i][c] != FZ), None)
        if p is None: continue
        M[rr], M[p] = M[p], M[rr]
        iv = finv(M[rr][c]); M[rr] = [fmul(iv, x) for x in M[rr]]
        for i in range(len(M)):
            if i != rr and M[i][c] != FZ:
                f = M[i][c]; M[i] = [fsub(x, fmul(f, y)) for x, y in zip(M[i], M[rr])]
        piv.append(c); rr += 1
        if rr == len(M): break
    return M, piv
def rank(M): return len(rref(M)[1]) if M else 0
def kernel(M):
    nc = len(M[0]); R, piv = rref(M); free = [c for c in range(nc) if c not in piv]; out = []
    for f in free:
        v = [FZ] * nc; v[f] = F1
        for i, p in enumerate(piv): v[p] = fneg(R[i][f])
        out.append(v)
    return out
def solve(cols, b):
    n = len(b); m = len(cols)
    M = [[cols[k][i] for k in range(m)] + [b[i]] for i in range(n)]
    R, piv = rref(M); assert m not in piv
    x = [FZ] * m
    for i, p in enumerate(piv): x[p] = R[i][m]
    return x
def det(M):
    M = [list(r) for r in M]; n = len(M); dd = F1
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != FZ), None)
        if p is None: return FZ
        if p != c: M[c], M[p] = M[p], M[c]; dd = fneg(dd)
        dd = fmul(dd, M[c][c]); iv = finv(M[c][c])
        for i in range(c + 1, n):
            if M[i][c] != FZ:
                f = fmul(M[i][c], iv); M[i] = [fsub(x, fmul(f, y)) for x, y in zip(M[i], M[c])]
    return dd
def minv(A):
    n = len(A); M = [list(A[i]) + eye(n)[i] for i in range(n)]
    R, piv = rref(M); assert piv[:n] == list(range(n))
    return [r[n:] for r in R]
def charpoly(M):
    """ascending coefficients [c0..cn] of det(xI - M), via Newton's identities (exact)"""
    n = len(M); p = []; P = M
    for k in range(n):
        p.append(trace(P)); P = mm(P, M)
    e = [F1]
    for k in range(1, n + 1):
        s = FZ
        for i in range(1, k + 1):
            t = fmul(e[k - i], p[i - 1])
            s = fadd(s, t) if i % 2 == 1 else fsub(s, t)
        e.append(fmul(s, fr(Fr(1, k))))
    return [e[n - j] if (n - j) % 2 == 0 else fneg(e[n - j]) for j in range(n + 1)]
def sgn5(x, emb=1):
    """sign of a + b sqrt5 (x real, in Q(sqrt5)) under sqrt5 -> emb*sqrt5"""
    assert x[2] == 0 and x[3] == 0
    a, b = x[0], emb * x[1]
    if b == 0: return (a > 0) - (a < 0)
    if a >= 0 and b >= 0: return 1
    if a <= 0 and b <= 0: return -1
    if a > 0: return 1 if a * a > 5 * b * b else -1
    return 1 if 5 * b * b > a * a else -1

print('\n== Part 3: rStation 115 Thm 3 (b): G\'\' = W(H4).mu4, F = Q(sqrt5, i), K = Q(sqrt-5) ==')
print('Model: W(H4) in the root basis, column action, s_i = I - e_i (row i of the Cartan matrix A), A = [[2,-t,0,0],[-t,2,-1,0],')
print('[0,-1,2,-1],[0,0,-1,2]], t = (1+sqrt5)/2; invariant Hermitian form h0 = A (positive definite); G\'\' = <W, iI>.')
tau_ = fr(Fr(1, 2), Fr(1, 2))
A0 = [[fr(2), fneg(tau_), FZ, FZ], [fneg(tau_), fr(2), fr(-1), FZ], [FZ, fr(-1), fr(2), fr(-1)], [FZ, FZ, fr(-1), fr(2)]]
I4 = eye(4)
def simple_refl(i):
    M = [list(r) for r in I4]; M[i] = [fsub(a, b) for a, b in zip(I4[i], A0[i])]; return M
SR = [simple_refl(i) for i in range(4)]
for M in SR: assert mm(mm(mtr(M), A0), M) == A0
E4 = [[F1 if k == j else FZ for k in range(4)] for j in range(4)]
roots = [tuple(E4[0])]; ridx = {roots[0]: 0}; q = 0
while q < len(roots):
    for M in SR:
        v = tuple(mv(M, list(roots[q])))
        if v not in ridx: ridx[v] = len(roots); roots.append(v)
    q += 1
assert len(roots) == 120
SP = [tuple(ridx[tuple(mv(M, list(v)))] for v in roots) for M in SR]
def pmul(p, q_): return tuple(p[x] for x in q_)
ID = tuple(range(120))
Wl = [ID]; Ws = {ID}; q = 0
while q < len(Wl):
    for s_ in SP:
        Pp = pmul(s_, Wl[q])
        if Pp not in Ws: Ws.add(Pp); Wl.append(Pp)
    q += 1
assert len(Wl) == 14400
EJ = [ridx[tuple(E4[j])] for j in range(4)]
def pmat(p): return mtr([list(roots[p[EJ[j]]]) for j in range(4)])
NEG = tuple(ridx[tuple(fneg(x) for x in v)] for v in roots)
assert NEG in Ws
def gmul(x, y):
    p = pmul(x[0], y[0]); k = x[1] + y[1]
    if k >= 2: k -= 2; p = pmul(NEG, p)
    return (p, k)
def pinv(p):
    r = [0] * 120
    for a, b in enumerate(p): r[b] = a
    return tuple(r)
def ginv(x):
    p = pinv(x[0])
    return (pmul(NEG, p), 1) if x[1] == 1 else (p, 0)
GID = (ID, 0)
MATC = {}
def gmat(x):
    if x not in MATC:
        M = pmat(x[0]); MATC[x] = msc(FI, M) if x[1] else M
    return MATC[x]
print('Python model: |W(H4)| = %d (permutations of the 120 roots), -I in W: True, |G\'\'| = 2|W| = 28800' % len(Wl))
def gen_order(gens):
    seen = {GID}; fr_ = [GID]
    while fr_:
        nxt = []
        for x in fr_:
            for g in gens:
                y = gmul(x, g)
                if y not in seen: seen.add(y); nxt.append(y)
        fr_ = nxt
    return len(seen)
assert gen_order([(p, 0) for p in SP] + [(ID, 1)]) == 28800

out3 = gap_finish(P3PROC, GAP_P3, 'P3')
stamp('part 3 GAP')
head = [l for l in out3.splitlines() if l.startswith('P3HEAD')][0].split()
assert head[1:] == ['14400', '28800', '68', '60']
CLS = {}
for l in out3.splitlines():
    if not l.startswith('CLS '): continue
    f = l[4:].split('|')
    i, o, rk, inW, size, cent = int(f[0]), int(f[1]), int(f[2]), f[3] == 'true', int(f[4]), int(f[5])
    sp = [(Fr(x.split('x')[0]), int(x.split('x')[1])) for x in f[6].split(',')]
    cp = tuple(tuple(Fr(y) for y in v.split(',')) for v in f[7].split(';'))
    CLS[i] = dict(o=o, rk=rk, inW=inW, size=size, cent=cent, sp=sp, cp=cp)
assert len(CLS) == 68
keyset = Counter((c['inW'], c['cp']) for c in CLS.values())
assert all(v == 1 for v in keyset.values())
print('GAP: |W| = 14400, |G\'\'| = 28800, 68 classes, exponent 60; every class of G\'\' is determined by (coset of W, characteristic'
      ' polynomial over F): True')
nrefcl = int([l for l in out3.splitlines() if l.startswith('NREFLCLASSES')][0].split()[1])
assert nrefcl == 1
def spstr(sp): return '(' + ','.join(('%s' % a) + ('_%d' % mlt if mlt > 1 else '') for a, mlt in sp) + ')'
def clsname(c): return '%s%s|C|=%d' % ('W' if c['inW'] else 'iW', spstr(c['sp']), c['cent'])
REFL = [i for i in CLS if CLS[i]['rk'] == 1][0]
print('reflection classes: 1, size %d, spectrum %s' % (CLS[REFL]['size'], spstr(CLS[REFL]['sp'])))
TAB = []
for l in out3.splitlines():
    if not l.startswith('TAB1 '): continue
    f = l[5:].split('|')
    TAB.append((int(f[0]), [int(x) for x in f[1].split(',')], int(f[2])))
TAB.sort(key=lambda t: (-t[0] - len(t[1]), sorted(clsname(CLS[i]) for i in t[1])))
print('Table 1 (b) reconstruction: class multisets of G\'\' with sum rank(g - 1) = 14 = 6 + 2u\', N\' >= 11, a point outside W')
print('(twisted), h^{1,0}(U^t) = -4 + sum ages(U^t) = 3 for all 16 units t mod 60, nonzero product-one count:')
units60 = [t for t in range(1, 60) if gcd(t, 60) == 1]
def age_t(c, t): return sum(mlt * (Fr((t * a.numerator) % a.denominator, a.denominator)) for a, mlt in c['sp'])
for nR, M, N in TAB:
    form = 'I' if (len(M) == 2 and all(CLS[i]['rk'] == 2 and not CLS[i]['inW'] for i in M)) else ('II' if len(M) == 3 else 'III')
    print('   form %-3s N\' = %2d: %s + %d reflections ; product-one count %d' % (
        form, nR + len(M), ', '.join(sorted(clsname(CLS[i]) for i in M)), nR, N))
    full = M + [REFL] * nR
    for t in units60: assert -4 + sum(age_t(CLS[i], t) for i in full) == 3
assert len(TAB) == 6
def SPx(*pairs): return tuple((Fr(a), m_) for a, m_ in pairs)
BASE = (False, SPx((0, 2), ('1/2', 2)))
EXPECTED = sorted([
    (10, sorted([BASE, BASE])),
    (8, sorted([BASE, BASE, (True, SPx((0, 2), ('1/2', 2)))])),
    (8, sorted([BASE, BASE, (True, SPx((0, 2), ('1/5', 1), ('4/5', 1)))])),
    (8, sorted([BASE, BASE, (True, SPx((0, 2), ('2/5', 1), ('3/5', 1)))])),
    (8, sorted([BASE, BASE, (True, SPx((0, 2), ('1/3', 1), ('2/3', 1)))])),
    (9, sorted([BASE, (False, SPx((0, 1), ('1/4', 1), ('1/2', 1), ('3/4', 1)))]))])
GOT = sorted([(nR, sorted([(CLS[i]['inW'], tuple(CLS[i]['sp'])) for i in M])) for nR, M, N in TAB])
assert GOT == EXPECTED
LCLS = [i for i in CLS if not CLS[i]['inW'] and CLS[i]['rk'] == 2 and CLS[i]['sp'] == [(Fr(0), 2), (Fr(1, 2), 2)]]
assert len(LCLS) == 1 and CLS[LCLS[0]]['size'] == 60
print('Matches rStation 115 Table 1 (b) (by spectra): I = 2 x [(0_2,1/2_2)] + 10 refl; II = the same pair + one of (0_2,1/2_2),')
print('(0_2,1/5,4/5), (0_2,2/5,3/5), (0_2,1/3,2/3) in W + 8 refl; III = [(0_2,1/2_2)] + [(0,1/4,1/2,3/4)] + 9 refl: 6 multisets: True')
for nR, M, N in TAB:
    full = M + [REFL] * nR
    emb = {}
    for t in units60:
        key_ = ('i' if t % 4 == 1 else '-i', 'sqrt5' if (t % 5) in (1, 4) else '-sqrt5')
        h10 = -4 + sum(age_t(CLS[i], t) for i in full); h01 = -4 + sum(age_t(CLS[i], 60 - t) for i in full)
        emb.setdefault(key_, set()).add((h10, h01))
    assert len(emb) == 4 and all(v == {(3, 3)} for v in emb.values())
print('Hodge numbers (h^{1,0}, h^{0,1}) of H^1_par(U^t) for the 4 embeddings of F (i -> +-i, sqrt5 -> +-sqrt5), each realised by')
print('4 of the 16 units t mod 60: (3,3) for every embedding and every one of the 6 data (Chevalley-Weil, exact);')
print('dim H^1_par(P^1, U) = sum rank - 2 dim U = 14 - 8 = 6 for each datum.')

# --- explicit class element lists
def cp_of(x):
    return tuple(charpoly(gmat(x)))
def class_elems(ci):
    c = CLS[ci]
    pool = Wl if c['inW'] else Wl
    rep = None
    for p in pool:
        x = (p, 0 if c['inW'] else 1)
        if cp_of(x) == c['cp']: rep = x; break
    assert rep is not None
    els = [rep]; st = {rep}; q = 0
    while q < len(els):
        for s_ in SP:
            y = (pmul(pmul(s_, els[q][0]), s_), els[q][1])
            if y not in st: st.add(y); els.append(y)
        q += 1
    assert len(els) == c['size']
    return els
CE = {}
for nR, M, N in TAB:
    for i in M + [REFL]:
        if i not in CE: CE[i] = class_elems(i)
CESET = {i: set(v) for i, v in CE.items()}
stamp('class lists')

# --- parabolic cohomology over F
H0 = A0
def h0(x, y): return dot([fconj(a) for a in x], mv(H0, y))
class Par:
    def __init__(self, tup):
        self.t = tup; self.r = len(tup); n = 4
        self.M = [gmat(g) for g in tup]
        self.Q = [I4]
        for g in self.M[:-1]: self.Q.append(mm(self.Q[-1], g))
        assert mm(self.Q[-1], self.M[-1]) == I4
        self.Qi = [minv(q_) for q_ in self.Q]
        self.OM = [msub(I4, g) for g in self.M]
        self.piv = []
        for om in self.OM:
            sel = []
            for k in range(n):
                cols = [[om[a][kk] for a in range(n)] for kk in sel + [k]]
                if rank(cols) > len(sel): sel.append(k)
            self.piv.append(sel)
        self.cols = [[[om[a][k] for a in range(n)] for k in sel] for om, sel in zip(self.OM, self.piv)]
        rel = [[mv(self.Q[i], col)[a] for i in range(self.r) for col in self.cols[i]] for a in range(n)]
        self.Zb = kernel(rel)
        self.cob = [self.u_to_lam(self.coboundary(E4[a])) for a in range(n)]
        assert rank(self.cob) == n
        comp = []; cur = list(self.cob)
        for z in self.Zb:
            if rank(cur + [z]) > len(cur): cur.append(z); comp.append(z)
        self.basis = comp; self.dim = len(comp)
        self.BU = [self.lam_to_u(l) for l in comp]
    def coboundary(self, x): return [vsub(x, mv(g, x)) for g in self.M]
    def lam_to_u(self, lam):
        out = []; p = 0
        for cl in self.cols:
            v = [FZ] * 4
            for col in cl: v = vadd(v, vsc(lam[p], col)); p += 1
            out.append(v)
        return out
    def lam_to_a(self, lam):
        out = []; p = 0
        for sel in self.piv:
            v = [FZ] * 4
            for k in sel: v[k] = fadd(v[k], lam[p]); p += 1
            out.append(v)
        return out
    def u_to_lam(self, u):
        lam = []
        for ui, cl in zip(u, self.cols): lam += solve(cl, ui)
        return lam
    def relation(self, u):
        s = [FZ] * 4
        for i in range(self.r): s = vadd(s, mv(self.Q[i], u[i]))
        return s
    def cup(self, ua, ub, aa):
        """Severn G34 Lemma 7.2 formula as in ak2-qi-18pt-eightfold.py"""
        F = [FZ] * 4; s = FZ
        for i in range(self.r):
            assert vsub(aa[i], mv(self.M[i], aa[i])) == ua[i]
            s = fadd(s, h0(vadd(mv(self.Qi[i], F), aa[i]), ub[i]))
            F = vadd(F, mv(self.Q[i], ua[i]))
        return s
    def coords(self, u):
        x = solve(self.basis + self.cob, self.u_to_lam(u)); return x[:self.dim]

def hdiag(H):
    """congruence-diagonalise a Hermitian matrix over F; returns the diagonal (entries in Q(sqrt5))"""
    H = [list(r) for r in H]; n = len(H); out = []
    while n:
        k = next((i for i in range(n) if H[i][i] != FZ), None)
        if k is None:
            pr = next(((a, b) for a in range(n) for b in range(n) if H[a][b] != FZ), None)
            if pr is None: out += [FZ] * n; break
            a, b = pr; c = fconj(H[a][b])
            # e_a <- e_a + c e_b
            H[a] = [fadd(x, fmul(fconj(c), y)) for x, y in zip(H[a], H[b])]
            for r_ in range(n): H[r_][a] = fadd(H[r_][a], fmul(H[r_][b], c))
            k = a
            assert H[k][k] != FZ
        piv = H[k][k]; assert piv[2] == 0 and piv[3] == 0
        out.append(piv); ip = finv(piv)
        keep = [i for i in range(n) if i != k]
        H = [[fsub(H[i][j], fmul(fmul(H[i][k], ip), H[k][j])) for j in keep] for i in keep]
        n -= 1
    return out
def signature(H, emb):
    dg = hdiag(H); s = [sgn5(x, emb) for x in dg]
    return (s.count(1), s.count(-1), s.count(0))

def analyse(name, T):
    P = Par(T)
    assert len(P.Zb) == 10 and P.dim == 6
    for z in P.Zb: assert P.relation(P.lam_to_u(z)) == [FZ] * 4
    A = [P.lam_to_a(l) for l in P.basis]
    S = [[P.cup(P.BU[x], P.BU[y], A[x]) for y in range(6)] for x in range(6)]
    for x in range(6):
        for y in range(6): assert S[x][y] == fneg(fconj(S[y][x]))
    cobU = [P.lam_to_u(l) for l in P.cob]; cobA = [P.lam_to_a(l) for l in P.cob]
    for cu, ca in zip(cobU, cobA):
        for y in range(6): assert P.cup(cu, P.BU[y], ca) == FZ
    H = msc(FI, S)
    assert H == mapm(fconj, mtr(H))
    s1 = signature(H, 1); s2 = signature(H, -1)
    dH = det(H); assert dH[2] == 0 and dH[3] == 0
    assert s1 == (3, 3, 0) and s2 == (3, 3, 0)
    print('   %s: dim H^1_par(U) = 6; cup product S skew-Hermitian, zero on coboundaries; h = iS has signature (3,3) at both'
          ' real places of Q(sqrt5); det h = %s' % (name, fs(dH)))
    return P

def tmove(t, i, sg):
    a, b = t[i - 1], t[i]
    if sg == 1: na, nb = gmul(gmul(a, b), ginv(a)), a            # l_i -> l_i l_{i+1} l_i^-1, l_{i+1} -> l_i
    else: na, nb = b, gmul(gmul(ginv(b), a), b)                    # l_i -> l_{i+1}, l_{i+1} -> l_{i+1}^-1 l_i l_{i+1}
    return t[:i - 1] + (na, nb) + t[i + 1:]
def cmove(t, u, i, sg):
    """u o phi for the Artin automorphism phi = sigma_i^sg (Fox calculus; only entries i, i+1 change)"""
    ga, gb = gmat(t[i - 1]), gmat(t[i]); ua, ub = u[i - 1], u[i]
    if sg == 1:
        gai = gmat(ginv(t[i - 1]))
        na = vsub(vadd(ua, mv(ga, ub)), mv(mm(mm(ga, gb), gai), ua)); nb = ua
    else:
        gbi = gmat(ginv(t[i]))
        na = ub; nb = vadd(vsub(mv(gbi, ua), mv(gbi, ub)), mv(mm(gbi, ga), ub))
    return u[:i - 1] + [na, nb] + u[i + 1:]
def loop_matrix(P, word):
    us = [list(b) for b in P.BU]; cur = P.t
    for (i, sg) in word:
        us = [cmove(cur, u, i, sg) for u in us]
        cur = tmove(cur, i, sg)
    assert cur == P.t
    for u in us: assert P.relation(u) == [FZ] * 4
    return mtr([P.coords(u) for u in us])
def is_refl(x): return x[1] == 0 and x in CESET[REFL]
def classify(t):
    if sgn5(fsub(t, fr(2))) > 0 or sgn5(fadd(t, fr(2))) < 0: return 'hyperbolic'
    if t in (fr(2), fr(-2)): return 'parabolic'
    return 'elliptic'
def certificate(name, P, seed, walks=80, length=40):
    """transvections sigma_j at adjacent equal reflections, transported to T; look for a pair with gamma = N_a N_b
    hyperbolic at one of tau, sigma'(tau) and not at the other"""
    rng = random.Random(seed); I6 = eye(6); gens = []; keys = set(); r = len(P.t)
    for w_ in range(walks):
        w = []; Y = P.t
        for step in range(length):
            i = rng.randrange(1, r); sg = rng.choice((1, -1))
            w.append((i, sg)); Y = tmove(Y, i, sg)
        js = [j for j in range(1, r) if Y[j - 1] == Y[j] and is_refl(Y[j])]
        if not js: continue
        j = js[0]
        word = w + [(j, 1)] + [(i, -sg) for (i, sg) in reversed(w)]
        G = loop_matrix(P, word)
        N_ = msub(G, I6)
        assert rank(N_) == 1 and mm(N_, N_) == [[FZ] * 6 for _ in range(6)]       # a transvection
        k = tuple(x for row in G for x in row)
        if k in keys: continue
        keys.add(k)
        for (Gb, wb) in gens:
            g = mm(G, Gb)
            if rank(msub(g, I6)) != 2: continue
            cp = charpoly(g)
            t_ = fsub(trace(g), fr(4))
            # cp must be (x-1)^4 (x^2 - t x + 1)
            target = [F1]
            for fac in ([fr(-1), F1],) * 4 + ([F1, fneg(t_), F1],):
                nt = [FZ] * (len(target) + len(fac) - 1)
                for a, x in enumerate(target):
                    for b, y in enumerate(fac): nt[a + b] = fadd(nt[a + b], fmul(x, y))
                target = nt
            assert cp == target
            if t_[2] != 0 or t_[3] != 0: continue
            tp = fsigp(t_)
            c1, c2 = classify(t_), classify(tp)
            if (c1 == 'hyperbolic') != (c2 == 'hyperbolic'):
                print('   %s: CERTIFICATE on this Hurwitz component: gamma = product of two stabiliser transvections'
                      ' (braid words of lengths %d and %d); charpoly(gamma) = (x-1)^4 (x^2 - tau x + 1) with tau = %s (%s)'
                      ' and sigma\'(tau) = %s (%s).' % (name, len(word), len(wb), fs(t_), c1, fs(tp), c2))
                return True
        gens.append((G, word))
    print('   %s: no certificate found within %d walks (%d distinct stabiliser transvections)' % (name, walks, len(gens)))
    return False

def find_tuple(classes, rng, tries=200000):
    """seeded random search: g_1..g_{r-1} random in their classes, g_r = (g_1...g_{r-1})^-1 must lie in its class; must generate"""
    for _ in range(tries):
        t = [rng.choice(CE[c]) for c in classes[:-1]]
        x = GID
        for g in t: x = gmul(x, g)
        last = ginv(x)
        if last in CESET[classes[-1]]:
            T = tuple(t + [last])
            if gen_order(list(set(T))) == 28800: return T
    return None

print('\nProduct-one generating witnesses (seeded search in Python; product, classes and generation <G\'\'> = 28800 checked)')
print('and parabolic cohomology of U (Fox calculus; cup product as in AK-2):')
WIT = []
for idx, (nR, M, N) in enumerate(TAB):
    form = 'I' if (len(M) == 2 and all(CLS[i]['rk'] == 2 and not CLS[i]['inW'] for i in M)) else ('II' if len(M) == 3 else 'III')
    order = [REFL] * nR + sorted(M, key=lambda i: CLS[i]['size'])   # last position: the largest non-reflection class
    T = find_tuple(order, random.Random(1000 + idx))
    assert T is not None
    x = GID
    for g in T: x = gmul(x, g)
    assert x == GID
    for g, c in zip(T, order): assert g in CESET[c]
    name = '(b)(%s) %s' % (form, '+'.join(sorted(clsname(CLS[i]) for i in M)))
    print(' witness for %s + %d refl: generating, product one: True' % (name, nR))
    WIT.append((form, name, T))
# extra (I) tuples: the 'doubled' tuple and two more seeded random ones
s5 = None
for p in Wl:
    if (p, 0) in CESET[REFL] and p not in SP: s5 = p; break
Lw = sorted(CE[LCLS[0]])[0]
TD = []
for p in SP + [s5]: TD += [(p, 0), (p, 0)]
TD = tuple(TD + [Lw, Lw])
x = GID
for g in TD: x = gmul(x, g)
assert x == GID and gen_order(list(set(TD))) == 28800
extra = [('(b)(I) doubled tuple (s1,s1,s2,s2,s3,s3,s4,s4,s5,s5,L,L)', TD)]
for sd in (2001, 2002):
    T = find_tuple([REFL] * 10 + [LCLS[0], LCLS[0]], random.Random(sd)); assert T is not None
    extra.append(('(b)(I) random tuple seed %d' % sd, T))
stamp('witnesses')

print('\nCohomology and monodromy certificates (sigma\' = the automorphism of F with sqrt5 -> -sqrt5, i -> -i; it fixes K):')
CERTS = []
for k, (form, name, T) in enumerate(WIT):
    P = analyse(name, T)
    CERTS.append((form, name, certificate(name, P, 3000 + k)))
    stamp('cert ' + name)
for k, (name, T) in enumerate(extra):
    P = analyse(name, T)
    CERTS.append(('I', name, certificate(name, P, 4000 + k)))
    stamp('cert ' + name)
nI = sum(1 for f, n, c in CERTS if f == 'I'); cI = sum(1 for f, n, c in CERTS if f == 'I' and c)
print('Certificates: %d of %d form-(I) witness tuples, %d of %d form-(II)/(III) witness tuples.' % (
    cI, nI, sum(1 for f, n, c in CERTS if f != 'I' and c), sum(1 for f, n, c in CERTS if f != 'I')))
print('Meaning (argument in the note): for gamma as printed, charpoly(gamma^k) = (x-1)^4 (x^2 - P_k(tau) x + 1),')
print('P_k(tau) = lambda^k + lambda^-k; |P_k(tau)| > 2 >= |P_k(sigma\'(tau))| for every k >= 1 (or vice versa), so no power of gamma')
print('has rho_U(gamma^k) conjugate to sigma\'(rho_U(gamma^k)): rho_U and its sigma\'-conjugate are non-isomorphic on every')
print('finite-index subgroup of the stabiliser of the tuple, i.e. of pi_1 of that Hurwitz component.')
assert cI == nI
stamp('part 3')

# =====================================================================================================================
print('\n== Part 2: character screen for faithful chi with Q(chi) = Q(sqrt-5) ==')
# (2a) local facts on eigenvalue orbits
for o in range(1, 241):
    L_ = o * 20 // gcd(o, 20)
    Ho = sorted(set(k % o for k in range(1, L_ + 1) if gcd(k, L_) == 1 and chiK(k) == 1))
    Uo = sorted(set(k % o for k in range(1, L_ + 1) if gcd(k, L_) == 1))
    for j in range(o):
        if gcd(j, o) != 1 and o > 1: continue
        orb = set((j * k) % o for k in Ho)
        if o % 20 == 0: assert len(orb) == phi(o) // 2 >= 4
        else: assert len(orb) == phi(o)                       # full Galois orbit: rational orbit sum
        if len(orb) == 1: assert o in (1, 2)
        if len(orb) == 2: assert o in (3, 4, 6)
print('For every root of unity of order o <= 240: its orbit under Gal(Q(zeta)/K) is the full Galois orbit when 20 does not')
print('divide o, and has size phi(o)/2 >= 4 when 20 | o; orbit size 1 only for o in {1,2}, size 2 only for o in {3,4,6}: True.')
print('Consequences (PROVED): (i) a K-valued chi takes an irrational value only at g with an eigenvalue of order divisible by 20,')
print('whose whole orbit (>= 4 eigenvalues) occurs: d >= 4 and c(g) >= 4 there; (ii) every pseudo-reflection (c = 1) of a')
print('representation with Q(chi) = K has eigenvalue -1; (iii) every class with c = 2 has a spectrum closed under inversion,')
print('age = 1 = c/2.  With no pseudo-reflections, Sigma c = 2d + 6 forces r <= d + 3 (sixfold needs d >= 9) and')
print('Sigma c = 2d + 8 forces r <= d + 4 (eightfold r >= 18 needs d >= 14).')

out2 = gap_finish(P2PROC, GAP_P2, 'P2')
stamp('part 2 GAP')
out2 = out2.replace('\\\n', '')
def parse_chi(text):
    recs = []
    for line in text.splitlines():
        if not line.startswith('CHI '): continue
        f = line.split()
        rec_ = dict(src=f[1], label=f[2], order=int(f[3]), d=int(f[4]), idx=int(f[5]), cj=int(f[6]), ncl=int(f[7]),
                    sg=int(f[8]), nc1=int(f[9]), nc2=int(f[10]), cls=[])
        for tok in f[11:]:
            o, c, age, size = tok.split(':')
            rec_['cls'].append((int(o), int(c), Fr(age), int(size)))
        recs.append(rec_)
    return recs
RECS = parse_chi(out2)
orders = [l.split() for l in out2.splitlines() if l.startswith('ORDER ')]
nsg = sum(int(x[2]) for x in orders); ntab = sum(int(x[3]) for x in orders)
assert [int(x[1]) for x in orders] == list(range(20, 501, 20))
ct = [l.split() for l in out2.splitlines() if l.startswith('CTBLLIB ')][0]
wh = [l.split(' ', 3) for l in out2.splitlines() if l.startswith('WH4MU4 ')][0]
print('Search space: (A) SmallGroups of orders 20, 40, ..., 500: %d groups; %d pass 20 | exp(G), Z(G) cyclic and have an'
      ' element of order divisible by 20 (character tables computed); (B) CTblLib: %s non-duplicate tables, %s with an element'
      ' order divisible by 20; (C) G(20,p,2) (p | 20), G(20,1,3), W(H4).mu4, (W(H4).mu4):<alpha>.' % (nsg, ntab, ct[1], ct[2]))
print('W(H4).mu4: order %s, %s classes; character fields with multiplicities: %s (no field equal to K: the Galois-twisted'
      ' extension is needed).' % (wh[1], wh[2], wh[3]))
assert 'NF(20,[ 1, 3, 7, 9 ])' not in wh[3]

def maxr(cls, T, Aage):
    items = sorted(set((c, a) for (_, c, a, _) in cls if c <= T))
    if not items: return None
    best = {0: {Fr(0): 0}}
    for s in range(0, T + 1):
        if s not in best: continue
        for a, n in best[s].items():
            for (c, ag) in items:
                s2 = s + c; a2 = a + ag
                if s2 > T or a2 > Aage: continue
                d2 = best.setdefault(s2, {})
                if d2.get(a2, -1) < n + 1: d2[a2] = n + 1
    return best.get(T, {}).get(Aage)
def maxr_c(cls, T):
    """max number of classes (with repetition) with sum c = T exactly, ages ignored: an upper bound for maxr"""
    cv = sorted(set(c for (_, c, _, _) in cls if c <= T))
    dp = [None] * (T + 1); dp[0] = 0
    for s in range(1, T + 1):
        for c in cv:
            if c <= s and dp[s - c] is not None and (dp[s] is None or dp[s - c] + 1 > dp[s]): dp[s] = dp[s - c] + 1
    return dp[T]
def binom(n, k):
    out = 1
    for j in range(k): out = out * (n - j) // (j + 1)
    return out
def max_r(cls, T, Aage, need):
    """('exact', value) when the age-constrained DP is run, else ('<=', bound from sum c alone)"""
    items = set((c, a) for (_, c, a, _) in cls if c <= T)
    if not items: return ('exact', None)
    cmin = min([c for (c, a) in items])
    if T > 5000:
        assert T // cmin < need
        return ('<=', T // cmin)
    ub = maxr_c(cls, T)
    small = cmin is not None and binom(len(items) + T // cmin, T // cmin) <= 200000
    if (ub is not None and ub >= need) or small:
        return ('exact', maxr(cls, T, Aage))
    return ('<=', ub)
rows = []
for r in RECS:
    if r['cj'] < r['idx'] and any(q['src'] == r['src'] and q['label'] == r['label'] and q['idx'] == r['cj'] for q in RECS):
        continue                      # chi-bar gives the same covers; keep one of each conjugate pair
    d = r['d']
    m6 = max_r(r['cls'], 2 * d + 6, d + 3, 12); m8 = max_r(r['cls'], 2 * d + 8, d + 4, 18)
    cmin = min([c for (_, c, _, _) in r['cls']], default=None)
    rows.append((r['src'], r['label'], r['order'], d, r['sg'], r['nc1'], r['nc2'], cmin, m6, m8))
srcorder = {'SG': 0, 'NAMED': 1, 'CTblLib': 2}
rows.sort(key=lambda x: (srcorder[x[0]], x[3], x[2], x[1]))
print('Faithful K-characters found (one per conjugate pair chi, chi-bar): %d  [SG %d, NAMED %d, CTblLib %d]' % (
    len(rows), sum(1 for x in rows if x[0] == 'SG'), sum(1 for x in rows if x[0] == 'NAMED'), sum(1 for x in rows if x[0] == 'CTblLib')))
print('Columns: source | group | |G| | d | Schur index over K: "1" = certified (the gcd over all g of the multiplicities of the')
print('eigenvalues +1, -1 of rho(g) is 1; the index divides each), else "undecided (gcd)" | #classes c=1 | #classes c=2 | min c over')
print('nontrivial classes with c <= 2d+8 | max r, sixfold budget (sum c = 2d+6, sum age = d+3) | max r, eightfold budget (2d+8, d+4).')
print('"r=N": exact maximum (age-constrained DP); "r<=N": bound from sum c = T alone (the age DP is only run when this bound reaches')
print('the threshold or the DP is small); "-": no multiset meets the budget.')
def fmt(v):
    if isinstance(v, tuple):
        if v[1] is None: return '-'
        return ('r=%d' if v[0] == 'exact' else 'r<=%d') % v[1]
    return '-' if v is None else str(v)
for x in rows:
    print('  %-7s | %-32s | %-14d | %4d | %-15s | %d | %d | %s | %s | %s' % (
        x[0], x[1], x[2], x[3], '1' if x[4] == 1 else 'undecided (%d)' % x[4], x[5], x[6], fmt(x[7]), fmt(x[8]), fmt(x[9])))
assert all(x[5] == 0 for x in rows)
best6 = max([x[8][1] for x in rows if x[8][1] is not None], default=None)
best8 = max([x[9][1] for x in rows if x[9][1] is not None], default=None)
print('Classes with c = 1 (pseudo-reflections): 0 for every chi found.')
print('Maximum over all chi of the (exact or upper-bound) r: sixfold budget %s (need >= 12), eightfold budget %s (need >= 18).' % (best6, best8))
assert best6 is not None and best6 < 12 and best8 < 18
top = sorted(rows, key=lambda x: (-(x[9][1] or 0), -(x[8][1] or 0), x[3], x[1]))[:6]
print('Largest values (eightfold, sixfold):', '; '.join('%s d=%d: %s, %s' % (x[1], x[3], fmt(x[9]), fmt(x[8])) for x in top))
print('Hence no (G, chi) in the search space carries a K-Weil sixfold family with r_eff >= 12 or a K-Weil eightfold family')
print('with r_eff >= 18; no product-one count needs to be evaluated (the budget already fails).')
stamp('part 2')

print('\n== Part 4: survivors ==')
print('None.  Part 1: no cyclic cover (any degree) has a K-Weil sixfold piece; eightfold-sized pieces carry Q(zeta_d) and have')
print('period image dimension <= 1.  Part 2: every faithful K-character in the search space misses the budget (max r above).')
print('Part 3: (b)(I) is the only full-domain-dimensional configuration (N\' = 12); on the Hurwitz component of every')
print('tested tuple the exact monodromy certificate rules out the flat isomorphism that a descended K-Weil source requires.')
print('No Hermitian form on a K-Weil piece was computed: there is no candidate to compute it on.')
print('ALL ASSERTIONS PASSED')
stamp('total')
