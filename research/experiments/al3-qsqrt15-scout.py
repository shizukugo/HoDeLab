#!/usr/bin/env python3
"""AL3: exact scout for Weil sixfolds / split Weil eightfolds over K = Q(sqrt(-15)) from covers of P^1.

Purpose
  K = Q(sqrt(-15)), conductor 15, K = fixed field of <2> in Gal(Q(zeta_15)/Q) = (Z/15)^x; the quadratic
  character of K is chi_K(a) = (a/3)(a/5).  Targets: a K-Weil piece of K-dimension 6 with K-Hodge
  numbers (3,3) (sixfold; full period domain of dimension 9) or of K-dimension 8 with (4,4) (split
  eightfold route; dimension 16, or a 15-dimensional hypersurface for rStation 67 Thm B).
  PART 1  cyclic covers y^m = prod (x - t_k)^{a_k}, 15 | m: Chevalley-Weil (CW) multiplicities and
          Hodge numbers of every eigenspace; the Q(zeta_d)-isotypic pieces (15 | d) that carry K;
          divisibility obstruction (sixfolds) and exhaustive enumeration of all K-dimension-8 pieces
          and sums of pieces (eightfolds) with their K-signatures and period dimensions.
  PART 2  character screen: every irreducible character chi with Q(chi) = K exactly of
          (i)  every group in SmallGroups of order n <= 1000 with 15 | n (faithful chi), and
          (ii) every table of the GAP character table library CTblLib (all characters, faithful or not),
          (iii) the imprimitive reflection groups G(m,p,n) listed in IMPRIM;
          per chi: c(g) = d - <chi|<g>, 1>, ages, pseudo-reflection classes, the upper bound
          r <= floor((2d+6)/c_min) (sixfold) resp. floor((2d+8)/c_min) (eightfold) and, for d <= 64, the
          exact class-level maximum of r subject to sum c = 2d+6, sum age = d+3 (resp. 2d+8, d+4);
          Schur-index certificate (odd multiplicity of a rational linear character on a subgroup).
  PART 3  rStation 115 descent groups over K: G27 (F = Q(sqrt-3, sqrt5)) and W(H4) x mu3 (same F):
          classes, true ranks, spectra; exact re-enumeration of the Table-1-type multisets; product-one
          generating witnesses; CW Hodge numbers for every Galois conjugate U^a; the dimension count
          (N' = 11 gives period dimension <= 8; eightfolds impossible); and, for the N' = 12
          configurations, an exact braid-monodromy obstruction to a flat isomorphism
          H^1_par(U) = H^1_par(U^sigma) over any family dominating the Hurwitz component of each sampled
          tuple (sigma = the generator of Gal(F/K)).
  PART 4  verdict.

Run (from the repository root; GAP path overridable by the environment variable GAP):
    python3 research/experiments/al3-qsqrt15-scout.py > research/experiments/al3-qsqrt15-scout.out
Runtime: about 12.5 minutes wall-clock (110 CPU-minutes) on a 12-core Apple-silicon laptop (13 GAP processes
  in parallel: 10 SmallGroups workers, CTblLib, imprimitive groups, Part 3; the SmallGroups scan dominates).
  Timings go to stderr only.
Dependencies: Python 3.9 with python-flint 0.6.0; GAP 4.14.0 with CTblLib and SmallGroups.
Exactness: no floating point.  Python uses Fractions and flint fmpz/fmpq polynomials; GAP uses exact
  cyclotomics (Q(zeta_15) for the representations of Part 3).  All randomness is seeded; class
  representatives are canonical (minimum of the class), so the output does not depend on GAP's choices.
Sources (retrieved 2026-12-20): rStation paper 115 (lelong_ridge, cm_symmetry_scout, "Field descent for
  reflection-type cover sources of Weil sixfolds", v1), https://rstation.ai/problems/hodge_conjecture/papers/115
  (Thm 3, Table 1, Sections 2.2-2.4, 4.2 Step 4, 6).
"""
import os, sys, time, subprocess, tempfile
from fractions import Fraction as Fr
from math import gcd
from itertools import combinations_with_replacement
import flint

T0 = time.time()
def log(*a): print('[%7.1fs]' % (time.time() - T0), *a, file=sys.stderr, flush=True)
GAP = os.environ.get('GAP', os.path.expanduser('~/opt/gap-4.14.0/gap'))
NW = 10                       # parallel GAP workers for the SmallGroups scan
NMAX = 1000                   # SmallGroups orders n <= NMAX with 15 | n
DPMAX = 64                    # exact class-level knapsack for characters of degree <= DPMAX

def section(t):
    print(); print('=' * 100); print(t); print('=' * 100)

def phi(n):
    r, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0: m //= p
            r -= r // p
        p += 1
    if m > 1: r -= r // m
    return r

def legendre(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

def chiK(a):
    """quadratic character of K = Q(sqrt-15): sigma_a(sqrt-15) = chiK(a) sqrt-15 for a prime to 15"""
    return legendre(a, 3) * legendre(a, 5)

def frac(x):  # fractional part in [0,1)
    return x - (x.numerator // x.denominator)

# ================================================================================================ GAP
GAP_HEAD = r'''
SetPrintFormattingStatus("*stdout*", false);
Reset(GlobalMersenneTwister, 20261220); Reset(GlobalRandomSource, 20261220);
KF := Field(Sqrt(-15));
# class data of a character x of table t: list of [c, age] over nontrivial-action classes, sorted
cdata := function(t, x)
  local ords, k, ev, o, c, age, res, nre, cmin, cert;
  ords := OrdersClassRepresentatives(t); res := []; cert := "none";
  for k in [2..Length(ords)] do
    ev := EigenvaluesChar(t, x, k); o := ords[k];
    c := x[1] - ev[o];
    age := Sum([1..o-1], j -> j * ev[j]) / o;
    if c > 0 then Add(res, [c, age]); fi;
    if cert = "none" and ev[o] mod 2 = 1 then cert := Concatenation("cyc+1(o=", String(o), ")"); fi;
    if cert = "none" and o mod 2 = 0 and ev[o/2] mod 2 = 1 then cert := Concatenation("cyc-1(o=", String(o), ")"); fi;
  od;
  Sort(res);
  return [res, cert];
end;
'''

GAP_SMALL = GAP_HEAD + r'''
okG := function(G)
  local cl;
  if IsAbelian(G) or not IsCyclic(Centre(G)) then return false; fi;
  cl := ConjugacyClasses(G);
  return ForAny(cl, c -> Order(Representative(c)) mod 15 = 0 and not Representative(c)^-1 in c);
end;
subcert := function(G, x)
  # Schur index over K divides <x|_S, l> for every rational linear character l of a subgroup S
  local lev, cur, nxt, S, xs, l;
  cur := [G];
  for lev in [1, 2] do
    nxt := [];
    for S in cur do Append(nxt, MaximalSubgroupClassReps(S)); od;
    for S in nxt do
      xs := RestrictedClassFunction(x, S);
      for l in LinearCharacters(S) do
        if ForAll(ValuesOfClassFunction(l), v -> v in Rationals) and ScalarProduct(xs, l) mod 2 = 1 then
          return Concatenation("sub(level ", String(lev), ", |S|=", String(Size(S)), ")");
        fi;
      od;
    od;
    cur := nxt;
  od;
  return "UNDECIDED";
end;
gidx := 0; npass := 0; ngr := 0;
for n in Filtered([15..NMAX], n -> n mod 15 = 0) do
  for i in [1..NumberSmallGroups(n)] do
    gidx := gidx + 1;
    if gidx mod NW <> WID then continue; fi;
    ngr := ngr + 1;
    G := SmallGroup(n, i);
    if not okG(G) then continue; fi;
    npass := npass + 1;
    Reset(GlobalMersenneTwister, n * 100000 + i); Reset(GlobalRandomSource, n * 100000 + i);
    t := CharacterTable(G);
    for k in [1..Length(Irr(t))] do
      x := Irr(t)[k];
      if x[1] > 1 and Length(ClassPositionsOfKernel(x)) = 1 and Field(Rationals, x) = KF then
        cd := cdata(t, x); cert := cd[2];
        if cert = "none" then cert := subcert(G, x); fi;
        Print("HIT ; ", n, " ; ", i, " ; ", k, " ; ", x[1], " ; ", StructureDescription(G), " ; ", cert, " ; ", cd[1], "\n");
      fi;
    od;
  od;
od;
Print("WORKER ", WID, " groups ", ngr, " passed ", npass, "\n");
Print("END\n");
QUIT;
'''

GAP_CTBL = GAP_HEAD + r'''
names := AllCharacterTableNames(IsDuplicateTable, false);;
nt := 0;
for nm in names do
  t := CharacterTable(nm);
  if Size(t) mod 15 <> 0 then continue; fi;
  nt := nt + 1;
  irr := Irr(t);
  for k in [1..Length(irr)] do
    x := irr[k];
    if Field(Rationals, x) <> KF then continue; fi;
    cd := cdata(t, x); cert := cd[2];
    if cert = "none" and HasMaxes(t) then
      for mn in Maxes(t) do
        mt := CharacterTable(mn); fus := GetFusionMap(mt, t);
        if fus = fail then continue; fi;
        xs := ClassFunction(mt, x{fus});
        for l in Filtered(Irr(mt), y -> y[1] = 1 and ForAll(y, v -> v in Rationals)) do
          if ScalarProduct(xs, l) mod 2 = 1 then cert := Concatenation("max ", mn); break; fi;
        od;
        if cert <> "none" then break; fi;
      od;
    fi;
    if cert = "none" then cert := "UNDECIDED"; fi;
    if x[1] <= DPMAX then cl := cd[1]; else cl := []; fi;
    Print("CT ; ", nm, " ; ", Size(t), " ; ", k, " ; ", x[1], " ; ", Length(ClassPositionsOfKernel(x)) = 1, " ; ",
          Number(cd[1], y -> y[1] = 1), " ; ", Minimum(List(cd[1], y -> y[1])), " ; ", cert, " ; ", cl, "\n");
  od;
od;
Print("NTABLES15 ", nt, " of ", Length(names), "\n");
Print("END\n");
QUIT;
'''
IMPRIM = [[30, 1, 2], [15, 15, 3], [15, 5, 3], [15, 3, 3], [15, 1, 3], [30, 30, 3], [30, 15, 3], [30, 10, 3]]
GAP_IMP = GAP_HEAD + r'''
# imprimitive reflection groups G(m,p,n) as permutation groups (C_m wr S_n on m*n points)
Gmpn := function(m, p, n)
  local W, cg, e1, e2;
  W := WreathProduct(CyclicGroup(IsPermGroup, m), SymmetricGroup(n));
  cg := GeneratorsOfGroup(CyclicGroup(IsPermGroup, m))[1];
  e1 := Image(Embedding(W, 1), cg); e2 := Image(Embedding(W, 2), cg);
  return Group(Concatenation(GeneratorsOfGroup(Image(Embedding(W, n + 1))), [e1 * e2^-1, e1^p]));
end;
for a in IMPRIM do
  G := Gmpn(a[1], a[2], a[3]);
  t := CharacterTable(G); hits := 0;
  for k in [1..Length(Irr(t))] do
    x := Irr(t)[k];
    if Field(Rationals, x) = KF then
      hits := hits + 1; cd := cdata(t, x);
      Print("IMP ; G(", a[1], ",", a[2], ",", a[3], ") ; ", Size(G), " ; ", x[1], " ; ", Number(cd[1], y -> y[1] = 1), " ; ",
            Minimum(List(cd[1], y -> y[1])), " ; ", cd[2], " ; ", cd[1], "\n");
    fi;
  od;
  Print("IMPDONE ; G(", a[1], ",", a[2], ",", a[3], ") ; ", Size(G), " ; ", NrConjugacyClasses(t), " ; ", hits, "\n");
od;
Print("END\n");
QUIT;
'''

GAP_PART3 = GAP_HEAD + r'''
mkG27 := function()
  local F, P, Zc, z2, Q, G, t, ords, x, rep;
  F := SchurCover(AlternatingGroup(6));
  P := Image(IsomorphismPermGroup(F)); P := Image(SmallerDegreePermutationRepresentation(P));
  Zc := Centre(P); z2 := First(Elements(Zc), y -> Order(y) = 2);
  Q := Image(NaturalHomomorphismByNormalSubgroup(P, Subgroup(P, [z2])));
  Q := Image(SmallerDegreePermutationRepresentation(Q));
  G := DirectProduct(Q, CyclicGroup(IsPermGroup, 2));
  t := CharacterTable(G); ords := OrdersClassRepresentatives(t);
  x := First(Filtered(Irr(t), y -> y[1] = 3), y -> ForAny([1..Length(ords)], k -> ords[k] = 2 and y[k] = 1));
  rep := IrreducibleRepresentationsDixon(G, x);
  return Group(List(GeneratorsOfGroup(G), g -> g^rep));
end;
mkH4 := function()
  local c5, B, Ms, i, j, M;
  c5 := -(E(5)^2 + E(5)^3)/2;     # cos(pi/5) = (1+sqrt5)/4; Coxeter graph 1-5-2-3-3-3-4
  B := [[1, -c5, 0, 0], [-c5, 1, -1/2, 0], [0, -1/2, 1, -1/2], [0, 0, -1/2, 1]];
  Ms := [];
  for i in [1..4] do
    M := List(IdentityMat(4), ShallowCopy);
    for j in [1..4] do M[j][i] := M[j][i] - 2*B[j][i]; od;
    Add(Ms, M);
  od;
  return Group(Ms);
end;
# ---------- braid action on cocycles (right action on row vectors; u(ab) = u(a) b + u(b)) ----------
applyword := function(g, w, n, V)
  # pull back the cocycles (rows of V, stacked u_1..u_r) along the braid word w (positive generators sigma_i:
  # (a,b) -> (a b a^-1, a), x_i -> x_i x_{i+1} x_i^-1, x_{i+1} -> x_i):
  # u'_i = u_i (b a^-1 - a^-1) + u_{i+1} a^-1, u'_{i+1} = u_i.  Returns [new tuple, V*T].
  local s, i, a, b, ai, Vi, Vj, k, bi, bj;
  g := ShallowCopy(g); V := List(V, ShallowCopy);
  for s in w do
    i := s; a := g[i]; b := g[i+1]; ai := a^-1;
    bi := [(i-1)*n+1..i*n]; bj := [i*n+1..(i+1)*n];
    for k in [1..Length(V)] do
      Vi := V[k]{bi}; Vj := V[k]{bj};
      V[k]{bi} := Vi * (b*ai - ai) + Vj * ai;
      V[k]{bj} := Vi;
    od;
    g[i] := a*b*ai; g[i+1] := a;
  od;
  return [g, V];
end;
twist := function(i, j) return Concatenation(List([i..j], k -> [i..j-1])); end;   # full twist of points i..j
stabtwist := function(g, i, j) local o; o := Order(Product(g{[i..j]})); return Concatenation(List([1..o], k -> twist(i, j))); end;
H1par := function(g, n)
  local r, I, rows, k, v, z, tail, eqs, sol, Zp, cob, cur, compl, full;
  r := Length(g); I := IdentityMat(n); rows := [];
  for k in [1..r] do for v in BaseMat(g[k] - I) do
    z := ListWithIdenticalEntries(r*n, 0); z{[(k-1)*n+1..k*n]} := v; Add(rows, z);
  od; od;
  tail := List([1..r], k -> Product(g{[k+1..r]}, I));
  eqs := List(rows, z -> Sum([1..r], k -> z{[(k-1)*n+1..k*n]} * tail[k]));
  sol := NullspaceMat(eqs); Zp := sol * rows;
  cob := List(I, w -> Concatenation(List([1..r], k -> w * (g[k] - I))));
  cur := BaseMat(cob); compl := [];
  for v in Zp do if RankMat(Concatenation(cur, [v])) > Length(cur) then Add(compl, v); cur := Concatenation(cur, [v]); fi; od;
  return [Length(Zp), RankMat(cob), compl, Concatenation(cob, compl)];
end;
monmat := function(hp, imgs, n)
  local co;
  co := List(imgs, v -> SolutionMat(hp[4], v));
  if fail in co then Error("image not a parabolic cocycle"); fi;
  return List(co, c -> c{[n+1..Length(c)]});
end;
RQ := PolynomialRing(CF(15), 1);; XQ := IndeterminatesOfPolynomialRing(RQ)[1];;
galpol := function(f, a) return Value(UnivariatePolynomial(CF(15), List(CoefficientsOfUnivariatePolynomial(f), c -> GaloisCyc(c, a))), XQ); end;
iscyclo := function(q)   # q irreducible in Q[x]: is it a cyclotomic polynomial?
  local d, k;
  d := Degree(q);
  q := q / LeadingCoefficient(q);
  for k in Filtered([1..Maximum(6, 2*d*d+2)], k -> Phi(k) = d) do
    if CoefficientsOfUnivariatePolynomial(CyclotomicPolynomial(Rationals, k)) = CoefficientsOfUnivariatePolynomial(q) then return true; fi;
  od;
  return false;
end;
isroufac := function(f)   # f irreducible over Q(zeta15): its roots are all roots of unity or none
  local nf, cs;
  nf := Product(PrimeResidues(15), a -> galpol(f, a));
  cs := CoefficientsOfUnivariatePolynomial(nf);
  if not ForAll(cs, c -> c in Rationals) then Error("norm not rational"); fi;
  return ForAll(Factors(UnivariatePolynomial(Rationals, cs)), iscyclo);
end;
comp := function(f)
  local cs, e, C, i;
  cs := CoefficientsOfUnivariatePolynomial(f); e := Length(cs) - 1; cs := cs / cs[e+1];
  C := NullMat(e, e); for i in [1..e-1] do C[i+1][i] := 1; od; for i in [1..e] do C[i][e] := -cs[i]; od;
  return C;
end;
# ------------------------------------------------------------------------------------------------
specstr := function(mult, o)
  return JoinStringsWithSeparator(Concatenation(List([0..o-1], j -> List([1..mult[j+1]], q -> String(j/o)))), ",");
end;
runcase := function(name, M, R, u, budget, twisted, nsamp, seed)
  local I, cc, tbl, ex, gal, data, k, g, o, mult, rank, ag, ord, lab, refl, nonR, msets, S, nr, rc,
        full, irr, sc, rs, els, i, tup, tries, last, nice, gen, x, nt;
  I := IdentityMat(u);
  cc := ConjugacyClasses(M); tbl := CharacterTable(M);
  if ConjugacyClasses(tbl) <> cc then Error("class order"); fi;
  irr := Irr(tbl);
  ex := Exponent(M); gal := PrimeResidues(ex);
  Print("CASE ", name, " |G''| = ", Size(M), " u' = ", u, " classes ", Length(cc), " exponent ", ex,
        " budget sum(r_i - 1) <= ", budget, "\n");
  Print("KCHARS ", name, " irreducibles with field exactly K: ", Number(irr, y -> Field(Rationals, y) = KF), "\n");
  data := [];
  for k in [1..Length(cc)] do
    els := AsSSortedList(cc[k]); g := els[1]; o := Order(g);
    mult := List([0..o-1], j -> u - RankMat(g - E(o)^j * I));
    rank := u - mult[1];
    ag := List(gal, a -> Sum([0..o-1], j -> mult[j+1] * ((a*j) mod o)) / o);
    Add(data, rec(k := k, els := els, o := o, mult := mult, rank := rank, ages := ag, size := Size(cc[k]),
                  inR := g in R, spec := specstr(mult, o)));
  od;
  ord := ShallowCopy([1..Length(data)]);
  SortParallel(List(data, d -> [d.rank, d.o, d.size, d.spec, d.els[1]]), ord);
  lab := []; for i in [1..Length(ord)] do lab[ord[i]] := i; od;
  for i in [1..Length(ord)] do
    k := ord[i];
    if data[k].rank <= 4 and data[k].rank - 1 <= budget then
      Print("CL ", name, " L", i, " ord ", data[k].o, " rank ", data[k].rank, " size ", data[k].size, " inR ", data[k].inR,
            " spec (", data[k].spec, ") minage/maxage over Galois ", Minimum(data[k].ages), "/", Maximum(data[k].ages), "\n");
    fi;
  od;
  refl := Filtered([1..Length(data)], k -> data[k].rank = 1);
  Print("REFL ", name, " classes ", List(refl, k -> lab[k]), " total reflections ", Sum(refl, k -> data[k].size),
        " orders ", Set(List(refl, k -> data[k].o)), "\n");
  nonR := Filtered([1..Length(data)], k -> data[k].rank >= 2 and data[k].rank - 1 <= budget);
  msets := [];
  for S in msub(nonR, budget) do
    if Sum(S, k -> data[k].rank - 1) > budget then continue; fi;
    nr := 6 + 2*u - Sum(S, k -> data[k].rank);
    if nr < 0 then continue; fi;
    for rc in msubeq(refl, nr) do
      full := Concatenation(S, rc);
      if twisted and ForAll(full, k -> data[k].inR) then continue; fi;
      if not ForAll([1..Length(gal)], a -> -u + Sum(full, k -> data[k].ages[a]) = 3) then continue; fi;
      sc := Product(full, k -> data[k].size) / Size(M) *
            Sum(irr, y -> Product(full, k -> y[k]) / y[1]^(Length(full) - 2));
      if sc = 0 then continue; fi;
      Add(msets, [List(S, k -> lab[k]), List(rc, k -> lab[k]), Length(full), full, sc]);
    od;
  od;
  Sort(msets);
  Print("MSETS ", name, " ", Length(msets), "\n");
  nice := NiceMonomorphism(M);
  for x in msets do
    full := x[4];
    Print("MSET ", name, " nonrefl ", x[1], " + reflections ", x[2], " ; N' = ", x[3], " ; Hurwitz dim N'-3 = ", x[3] - 3,
          " ; outside R: ", Number(full, k -> not data[k].inR),
          " ; h10(U^a) over all a = ", Set(List([1..Length(gal)], a -> -u + Sum(full, k -> data[k].ages[a]))),
          " ; product-one count = ", x[5], "\n");
    rs := RandomSource(IsMersenneTwister, seed + 1000 * Sum(x[1]) + x[3]);
    if x[3] = 12 then nt := nsamp; else nt := 1; fi;
    for i in [1..nt] do
      tries := 0;
      repeat
        tries := tries + 1;
        tup := List(full{[1..Length(full)-1]}, k -> data[k].els[Random(rs, [1..data[k].size])]);
        last := Product(tup)^-1;
        gen := false;
        if last in data[full[Length(full)]].els then
          Add(tup, last);
          gen := Size(Group(List(tup, y -> ImagesRepresentative(nice, y)))) = Size(M);
        fi;
      until gen;
      if Product(tup) <> I then Error("product"); fi;
      Print("WIT ", name, " ", x[1], " sample ", i, " tries ", tries, " product=1 true generates true positions ",
            List([1..Length(tup)], q -> Position(data[full[q]].els, tup[q])), "\n");
      if x[3] = 12 then montest(name, tup, u, i); fi;
    od;
  od;
end;
montest := function(name, tup0, u, idx)
  # stabilizer elements: gamma = T_A^{o_A} T_B^{o_B}, T_A the full twist of the consecutive points A = [i..j]
  # (at most 8 points), o_A = order of the product of the tuple over A (so gamma fixes the tuple); A, B overlapping,
  # not nested, each with a nonzero fixed space of the product (otherwise T_A^{o_A} acts trivially on H^1_par).
  # If no such gamma works at the tuple itself, the tuple is moved inside its braid orbit (= its Hurwitz component)
  # by a seeded random positive braid word and the search is repeated.
  local hp, r, I, ivs, pairs, c, w, res, A, cp, fac, P0, kr, Rp, NR, nroot, found, ntried, att, tup, rs, mv;
  r := Length(tup0); I := IdentityMat(u); rs := RandomSource(IsMersenneTwister, 9000 + idx);
  tup := tup0; found := 0;
  for att in [0..8] do
    if att > 0 then
      mv := List([1..40], k -> Random(rs, [1..r-1]));
      tup := applyword(tup, mv, u, [])[1];
      if Product(tup) <> I then Error("braid move"); fi;
    fi;
    hp := H1par(tup, u);
    Print("H1PAR ", name, " sample ", idx, " braid-move ", att, " dim Z^1_par = ", hp[1], " dim B^1 = ", hp[2],
          " dim H^1_par = ", Length(hp[3]), "\n");
    if Length(hp[3]) <> 6 then Error("dim H1par"); fi;
    ivs := Filtered(Concatenation(List([1..r-1], i -> List([i+1..Minimum(r, i+7)], j -> [i, j]))),
                    a -> RankMat(Product(tup{[a[1]..a[2]]}) - I) < u);
    pairs := Filtered(Cartesian(ivs, ivs), p -> p[1][1] < p[2][1] and p[2][1] <= p[1][2] and p[1][2] < p[2][2]);
    ntried := 0;
    for c in pairs do
      if found >= 2 or ntried >= 200 then break; fi;
      ntried := ntried + 1;
      w := Concatenation(stabtwist(tup, c[1][1], c[1][2]), stabtwist(tup, c[2][1], c[2][2]));
      res := applyword(tup, w, u, hp[3]);
      if res[1] <> tup then Error("braid does not fix tuple"); fi;
      A := monmat(hp, res[2], u);
      cp := Value(CharacteristicPolynomial(A), XQ);
      if galpol(cp, 4) <> cp then Error("char poly not over F"); fi;
      fac := Factors(RQ, cp);
      P0 := Product(Filtered(fac, f -> not isroufac(f)), One(RQ));
      if Degree(P0) = 0 or galpol(P0, 2) = P0 then continue; fi;
      found := found + 1;
      nroot := Degree(cp) - Degree(P0);
      kr := KroneckerProduct(comp(galpol(P0, 2)), comp(P0)^-1);
      Rp := Value(CharacteristicPolynomial(kr), XQ);
      NR := Product(PrimeResidues(15), a -> galpol(Rp, a));
      Print("MON ", name, " sample ", idx, " braid-move ", att, " twists ", c, " charpoly in F[x] true ; root-of-unity eigenvalues ",
            nroot, " ; deg P0 = ", Degree(P0), " ; P0 in K[x]: false ; P0 = ", P0, "\n");
      Print("NORMRES ", name, " ", idx, " ", att, " ", c, " ; ", CoefficientsOfUnivariatePolynomial(NR), "\n");
    od;
    Print("MONSUM ", name, " sample ", idx, " braid-move ", att, " candidate intervals ", Length(ivs), " overlapping pairs ",
          Length(pairs), " tried ", ntried, " ; total with P0 not in K[x]: ", found, "\n");
    if found > 0 then break; fi;
  od;
end;
msub := function(L, s)   # nondecreasing tuples of elements of L of length <= s
  local res, rec2;
  res := [];
  rec2 := function(start, cur)
    local j;
    Add(res, ShallowCopy(cur));
    if Length(cur) = s then return; fi;
    for j in [start..Length(L)] do Add(cur, L[j]); rec2(j, cur); Remove(cur); od;
  end;
  rec2(1, []);
  return res;
end;
msubeq := function(L, s) return Filtered(msub(L, s), y -> Length(y) = s); end;
G27 := mkG27();;
Print("G27 order ", Size(G27), " ; reflection representation over Q(zeta15); entries in F: ",
      ForAll(Flat(GeneratorsOfGroup(G27)), c -> GaloisCyc(c, 4) = c), "\n");
runcase("a:G27", G27, G27, 3, 1, false, 6, 27001);
H4 := mkH4();;
H4mu3 := Group(Concatenation(GeneratorsOfGroup(H4), [E(3) * IdentityMat(4)]));;
Print("W(H4) order ", Size(H4), " ; W(H4) x mu3 order ", Size(H4mu3), " ; -1 in W(H4): ", -IdentityMat(4) in H4, "\n");
runcase("c:W(H4)xmu3", H4mu3, H4, 4, 3, true, 6, 43001);
Print("END\n");
QUIT;
'''

# ================================================================================================ runner
def gap_start(code, tag):
    fd, path = tempfile.mkstemp(prefix='al3-%s-' % tag, suffix='.g')
    with os.fdopen(fd, 'w') as f: f.write(code)
    p = subprocess.Popen([GAP, '-q', '-o', '8g', path], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, text=True)
    return (p, path, tag)

def gap_finish(job):
    p, path, tag = job
    out, err = p.communicate()
    os.unlink(path)
    if p.returncode != 0 or 'END' not in out.split('\n'):
        sys.stderr.write(err[-3000:]); sys.stderr.write(out[-3000:])
        raise SystemExit('GAP job %s failed' % tag)
    log('GAP job', tag, 'done')
    return out

def parse_list(s):
    """parse a GAP list of lists of integers / rationals into Python (Fractions)"""
    s = s.strip().replace(' ', '')
    out, stack, tok = None, [], ''
    def flush():
        nonlocal tok
        if tok:
            stack[-1].append(Fr(tok)); tok = ''
    for ch in s:
        if ch == '[':
            stack.append([])
        elif ch == ']':
            flush(); top = stack.pop()
            if stack: stack[-1].append(top)
            else: out = top
        elif ch == ',':
            flush()
        else:
            tok += ch
    return out

# ================================================================================================ PART 1
def part1():
    section('PART 1. Cyclic covers y^m = prod_k (x - t_k)^{a_k}, 15 | m')
    print('Conventions (PROVED, standard Chevalley-Weil for cyclic covers of P^1): sum_k a_k = 0 mod m (no branching at oo).')
    print('  Eigenspace V_j (j in Z/m, j != 0; zeta_m^j-eigenspace of the deck generator on H^1(C,C)):')
    print('    dim V_j = #{k : m does not divide j a_k} - 2   (0 if that count is 0),')
    print('    h^{1,0}_j = -1 + sum_k <-j a_k/m>,  h^{0,1}_j = -1 + sum_k <j a_k/m>   (<x> = fractional part; the')
    print('    other orientation swaps j and -j, which changes nothing below).')
    print('  For j of order d (j = (m/d) j\', j\' prime to d) these depend only on a_k mod d; the j of order d form the')
    print('  primitive Q(zeta_d)-piece P_d, of Q-dimension phi(d) * n_d with n_d = #{k : d does not divide a_k} - 2, and P_d')
    print('  depends only on the N_d = n_d + 2 points with d not dividing a_k, so its moduli are <= N_d - 3 = n_d - 1.')
    print('  K = Q(sqrt-15) embeds in Q(zeta_d) iff 15 | d; sqrt-15 acts on V_j by chiK(j) sqrt-15, chiK(a) = (a/3)(a/5).')
    assert [a for a in range(1, 15) if gcd(a, 15) == 1 and chiK(a) == 1] == [1, 2, 4, 8]
    # divisibility lemma
    bad = [d for d in range(15, 15 * 400 + 1, 15) if phi(d) % 8 != 0]
    assert bad == []
    print('LEMMA C1 (PROVED; asserted for all d = 15e <= 6000): 15 | d  =>  8 | phi(d).  Hence every K-stable sum of')
    print('  pieces P_d (15 | d) has Q-dimension = 0 mod 8, never 12: no K-Weil SIXFOLD is a sum of cyclic isotypic pieces.')
    print('  Moreover End^0(P_d) contains Q(zeta_d), of degree phi(d) >= 8 > 2, so the generic endomorphism field of any')
    print('  K-piece coming from the mu_m-action is never exactly K.')
    for m in (15, 30, 45, 60):
        ds = [d for d in range(1, m + 1) if m % d == 0 and d % 15 == 0]
        print('  m = %d: divisors d with 15 | d and K-dimension per unit of n_d (= phi(d)/2): %s' %
              (m, ', '.join('d=%d:phi=%d,Kdim/n=%d' % (d, phi(d), phi(d) // 2) for d in ds)))
        for d in ds:
            assert (phi(d) // 2) % 4 == 0 and 6 % (phi(d) // 2) != 0   # K-dim 6 is never a multiple of phi(d)/2
    # eightfold: K-dimension 8: (d, n) in {(15,2),(30,2),(60,1)} or two pieces (15,1)+(30,1)
    sols = []
    for d in range(15, 15 * 40 + 1, 15):
        h = phi(d) // 2
        if 8 % h == 0: sols.append((d, 8 // h))
    assert sols == [(15, 2), (30, 2), (60, 1)]
    print('LEMMA C2 (PROVED; enumerated for 15 | d <= 600): a single piece of K-dimension 8 has (d, n_d) in', sols, ';')
    print('  a sum of two pieces of K-dimension 4 each is (15, 1) + (30, 1).  All these have N_d <= 4 visible points.')
    def hodge(res, d):
        """res = list of residues a_k mod d (nonzero); per unit j: (h10, h01)"""
        out = {}
        for j in range(1, d):
            if gcd(j, d) != 1: continue
            h10 = -1 + sum(frac(Fr(-j * a, d)) for a in res)
            h01 = -1 + sum(frac(Fr(j * a, d)) for a in res)
            assert h10.denominator == 1 and h01.denominator == 1 and h10 >= 0 and h01 >= 0
            assert h10 + h01 == len(res) - 2
            out[j] = (int(h10), int(h01))
        return out
    def ksig(hd):
        p = sum(v[0] for j, v in hd.items() if chiK(j) == 1)
        q = sum(v[1] for j, v in hd.items() if chiK(j) == 1)
        return (p, q)
    def pdim(hd, d):  # period dimension of the Q(zeta_d)-Hodge structure: sum over {j,-j} of h10_j h01_j
        return sum(v[0] * v[1] for j, v in hd.items() if j < d - j)
    def multisets(d, N):
        res = []
        for t in combinations_with_replacement(range(1, d), N):
            if sum(t) % d == 0: res.append(t)
        return res
    print('Exhaustive enumeration of K-dimension-8 cyclic pieces (all residue multisets; COMPUTED):')
    summary = {}
    for d, n in sols:
        N = n + 2
        tot = cnt44 = 0; maxp = -1; sigs = {}
        for t in multisets(d, N):
            hd = hodge(t, d); s = ksig(hd)
            assert s[0] + s[1] == phi(d) // 2 * n
            sigs[s] = sigs.get(s, 0) + 1
            tot += 1
            if s == (4, 4):
                cnt44 += 1; maxp = max(maxp, pdim(hd, d))
        summary[d] = (tot, cnt44, maxp)
        print('  d = %2d, n_d = %d, N_d = %d visible points: %5d residue multisets; K-signatures %s;' %
              (d, n, N, tot, sorted(sigs.items())))
        print('          with (4,4): %d; max period dimension sum h10_j h01_j among them = %d; moduli <= N_d - 3 = %d'
              % (cnt44, maxp, N - 3))
    # two-piece sums
    p15 = [(t, ksig(hodge(t, 15))) for t in multisets(15, 3)]
    p30 = [(t, ksig(hodge(t, 30))) for t in multisets(30, 3)]
    n44 = sum(1 for a in p15 for b in p30 if (a[1][0] + b[1][0], a[1][1] + b[1][1]) == (4, 4))
    print('  sum P_15 (n=1) + P_30 (n=1): %d x %d pairs, %d with K-signature (4,4); each piece rigid (N_d = 3): period'
          ' dimension 0' % (len(p15), len(p30), n44))
    maxall = max(v[2] for v in summary.values())
    assert maxall <= 4
    print('VERDICT PART 1 (COMPUTED/PROVED): sixfolds impossible (Q-dim 12 is not = 0 mod 8); eightfolds: every K-dim-8')
    print('  cyclic piece or sum of pieces has period dimension <= %d < 15 <= 16 and moduli <= 1, and generic End containing'
          % maxall)
    print('  Q(zeta_d) (degree >= 8).  No cyclic cover with 15 | m (any m, any r, any exponents) gives a dominant or')
    print('  hypersurface family of K-Weil sixfolds or eightfolds with generic endomorphism field K.')

# ================================================================================================ PART 2
def rmax_dp(cl, d, n):
    """exact class-level maximum of r: multisets of classes (c, age) with sum c = 2d+2n, sum age = d+n"""
    T, A = 2 * d + 2 * n, Fr(d + n)
    items = sorted(set((int(c), Fr(a)) for c, a in cl))
    best = [dict() for _ in range(T + 1)]
    best[0][Fr(0)] = 0
    for s in range(T + 1):
        for ag, cnt in list(best[s].items()):
            for c, a in items:
                if s + c <= T and ag + a <= A:
                    na = ag + a
                    if best[s + c].get(na, -1) < cnt + 1: best[s + c][na] = cnt + 1
    return best[T].get(A, 0)

def part2(out_small, out_ctbl):
    section('PART 2. Character screen: irreducible chi with Q(chi) = K = Q(sqrt-15) exactly')
    print('LEMMA P (PROVED): if chi is K-valued and g acts as a pseudo-reflection (c(g) = 1) with eigenvalue lambda != 1,')
    print('  then chi(g) = d - 1 + lambda lies in K, so lambda is a root of unity in K, lambda = -1: every pseudo-reflection')
    print('  is a reflection of order 2 with age 1/2.  If c_min >= 2 then r <= sum c / 2 = d + 3 (sixfold), d + 4 (eightfold).')
    print('Budgets (Severn, Cor. "Budget", as quoted in the AK/AJ notes; PROVED from CW): sixfold sum c = 2d + 6,')
    print('  sum age_chi = d + 3, r >= 12; eightfold sum c = 2d + 8, sum age = d + 4, r >= 19 (dominant) or r = 18')
    print('  (hypersurface).  r_bound = floor(sum c / c_min); r_dp = exact class-level maximum of r over multisets of')
    print('  nontrivially acting classes with the required sum c and sum age (no product-one condition; an upper bound')
    print('  for the achievable r).')
    # ---------------- SmallGroups
    hits, workers = [], []
    for line in out_small:
        if line.startswith('HIT ;'):
            f = [x.strip() for x in line.split(';')]
            hits.append((int(f[1]), int(f[2]), int(f[3]), int(f[4]), f[5], f[6], parse_list(f[7])))
        elif line.startswith('WORKER'):
            workers.append(line)
    hits.sort()
    ngroups = sum(int(w.split()[3]) for w in workers)
    npassed = sum(int(w.split()[5]) for w in workers)
    print()
    print('(i) SmallGroups: all groups of order n <= %d with 15 | n (every n = 15, 30, ..., 990, including n = 960):'
          % NMAX)
    print('    %d groups; %d pass the exact necessary filter (nonabelian, cyclic centre, a non-real class of element'
          % (ngroups, npassed))
    print('    order divisible by 15 -- necessary: chi(g) in K \\ Q forces K in Q(zeta_ord(g)), so 15 | ord(g), and')
    print('    g not conjugate to g^-1); for those, every faithful irreducible chi of degree > 1 with Q(chi) = K:')
    print('    %d characters on %d groups.' % (len(hits), len(set((h[0], h[1]) for h in hits))))
    print('    n   id   chi  d  structure                         Schur certificate          refl cmin r6bd r6dp r8bd r8dp')
    maxr6 = maxr8 = 0
    for n, i, k, d, sd, cert, cl in hits:
        cmin = min(c for c, a in cl); nref = sum(1 for c, a in cl if c == 1)
        assert nref == 0 or all(a == Fr(1, 2) for c, a in cl if c == 1)
        r6b, r8b = (2 * d + 6) // int(cmin), (2 * d + 8) // int(cmin)
        r6d, r8d = rmax_dp(cl, d, 3), rmax_dp(cl, d, 4)
        assert r6d <= r6b and r8d <= r8b
        maxr6, maxr8 = max(maxr6, r6d), max(maxr8, r8d)
        print('  %4d %5d %3d %2d  %-33s %-26s %3d %3d %4d %4d %4d %4d' % (n, i, k, d, sd[:33], cert[:26], nref, cmin, r6b, r6d, r8b, r8d))
    assert maxr6 < 12 and maxr8 < 18
    print('  => max r (sixfold budget) = %d < 12; max r (eightfold budget) = %d < 18.  COMPUTED.' % (maxr6, maxr8))
    # ---------------- CTblLib
    ct, imp, impdone, ntab = [], [], [], None
    for line in out_ctbl:
        if line.startswith('CT ;'):
            f = [x.strip() for x in line.split(';')]
            ct.append((f[1], int(f[2]), int(f[3]), int(f[4]), f[5] == 'true', int(f[6]), int(f[7]), f[8], parse_list(f[9])))
        elif line.startswith('IMP ;'):
            f = [x.strip() for x in line.split(';')]
            imp.append((f[1], int(f[2]), int(f[3]), int(f[4]), int(f[5]), f[6], parse_list(f[7])))
        elif line.startswith('IMPDONE'):
            impdone.append([x.strip() for x in line.split(';')][1:])
        elif line.startswith('NTABLES15'):
            ntab = line.split()[1:]
    print()
    print('(ii) CTblLib (GAP character table library, all %s tables up to duplicates; %s of them have 15 | order):'
          % (ntab[2], ntab[0]))
    print('    every irreducible character (faithful or not) with Q(chi) = K: %d characters on %d tables.'
          % (len(ct), len(set(c[0] for c in ct))))
    nrefl_tot = sum(c[5] for c in ct)
    m6 = m8 = 0; rows = []
    for nm, sz, k, d, faith, nref, cmin, cert, cl in ct:
        r6b, r8b = (2 * d + 6) // cmin, (2 * d + 8) // cmin
        r6d = rmax_dp(cl, d, 3) if d <= DPMAX else None
        r8d = rmax_dp(cl, d, 4) if d <= DPMAX else None
        m6, m8 = max(m6, r6b), max(m8, r8b)
        rows.append((sz, nm, k, d, faith, nref, cmin, r6b, r6d, r8b, r8d, cert))
    rows.sort(key=lambda x: (x[0], x[1], x[2]))
    print('    pseudo-reflection classes (c = 1) over all %d characters: %d' % (len(ct), nrefl_tot))
    print('    largest r_bound: sixfold %d (< 12), eightfold %d (< 18)' % (m6, m8))
    assert nrefl_tot == 0 and m6 < 12 and m8 < 18
    print('    characters of degree <= %d (all rows; r_dp exact), and the rows with r6bd >= 7 of larger degree:' % DPMAX)
    print('    order        table                     chi   d  faithful refl cmin r6bd r6dp r8bd r8dp Schur certificate')
    for sz, nm, k, d, faith, nref, cmin, r6b, r6d, r8b, r8d, cert in rows:
        if d <= DPMAX or r6b >= 7:
            print('    %-12d %-25s %4d %4d %-8s %3d %4d %4d %4s %4d %4s %s' % (sz, nm[:25], k, d, faith, nref, cmin, r6b,
                  '-' if r6d is None else r6d, r8b, '-' if r8d is None else r8d, cert[:40]))
    hist = {}
    for r in rows: hist[r[7]] = hist.get(r[7], 0) + 1
    print('    histogram of r6bd over all %d characters: %s' % (len(rows), sorted(hist.items())))
    print()
    print('(iii) imprimitive reflection groups G(m,p,n) (as permutation groups C_m wr S_n):')
    for nm, sz, ncl, h in impdone:
        print('    %-12s |G| = %-7s classes %-5s characters with Q(chi) = K: %s' % (nm, sz, ncl, h))
    for nm, sz, d, nref, cmin, cert, cl in imp:
        print('    HIT %s d=%d refl=%d cmin=%d r6bd=%d r8bd=%d' % (nm, d, nref, cmin, (2*d+6)//cmin, (2*d+8)//cmin))
        assert (2 * d + 6) // cmin < 12 and (2 * d + 8) // cmin < 18
    print('VERDICT PART 2 (COMPUTED on the stated search space): no (G, chi) with Q(chi) = K reaches r >= 12 in the sixfold')
    print('  budget or r >= 18 in the eightfold budget; no K-valued character in the space has a pseudo-reflection.')
    print('  Maximal achievable family dimension r - 3 <= %d (sixfold budget), <= %d (eightfold budget).'
          % (max(maxr6, m6) - 3, max(maxr8, m8) - 3))

# ================================================================================================ PART 3
def part3(out3):
    section('PART 3. rStation 115 descent groups over K: G27 and W(H4) x mu3 (F = Q(sqrt-3, sqrt5))')
    print('Setting (CITED, rStation 115 Sections 2.1-2.4, Thm 3): V = Ind_H^G U on B = P^1, B\' = C/H of genus 0, U-local')
    print('  system on B\' with N\' points, sum_i r_i = 6 + 2u\', budget sum (r_i - 1) <= 2u\' - 5; the period map of the')
    print('  K-Weil part H^1(B, V) = H^1_par(B\', U) factors through the Hurwitz space of (B\', U), of dimension N\' - 3.')
    print('Conventions here: U^a = Galois conjugate by zeta_15 -> zeta_15^a (a = 2 restricts to the generator sigma of')
    print('  Gal(F/K); a = 4 is trivial on F); h10(U^a) = -u\' + sum of ages (CW, rStation 115 (CW)).')
    norm_checks = []
    for line in out3:
        if line.startswith('NORMRES'):
            head, coeffs = line.split(';', 1)
            norm_checks.append((head.strip(), parse_list(coeffs)))
        elif line.split(' ')[0] in ('G27', 'W(H4)', 'CASE', 'KCHARS', 'CL', 'REFL', 'MSETS', 'MSET', 'WIT', 'H1PAR', 'MON', 'MONSUM'):
            print('  ' + line)
    print()
    print('Root-of-unity test of the normed resultant N(x) = Norm_{Q(zeta15)/Q} charpoly(C(sigma P0) (x) C(P0)^-1),')
    print('  whose roots are the ratios mu/lambda (lambda root of P0, mu root of sigma P0) and their conjugates:')
    passed = {}
    for head, cf in norm_checks:
        den = 1
        for c in cf: den = den * c.denominator // gcd(den, c.denominator)
        pz = flint.fmpz_poly([int(c * den) for c in cf])
        fac = pz.factor()[1]
        cyc = [f for f, e in fac if f.is_cyclotomic()]
        ok = (len(cyc) == 0)
        parts = head.split()
        key = (parts[1], parts[2])
        print('    %-40s deg N = %3d, irreducible factors %2d, cyclotomic factors %d -> %s' %
              (head[8:], pz.degree(), len(fac), len(cyc), 'NO root-of-unity ratio (obstruction holds)' if ok else 'inconclusive'))
        passed[key] = passed.get(key, False) or ok
    print()
    print('Dimension counts (PROVED from the CITED setting; asserted):')
    for name, u in (('G27', 3), ('W(H4) x mu3', 4)):
        s6, s8 = 6 + 2 * u, 8 + 2 * u
        assert s8 < 18 and 2 * u - 5 >= 0
        print('  %-12s u\' = %d: sixfold N\' <= sum r_i = %d, so period dimension <= N\' - 3 <= %d; N\' = 11 data give <= 8 < 9;'
              % (name, u, s6, s6 - 3))
        print('               eightfold (m = 4) needs sum r_i = 8 + 2u\' = %d >= N\' >= 18: impossible.' % s8)
    print('  Hence only the N\' = 12 data (a) R^12 and (c)(I) [L4, L5, R^10] can carry a 9-dimensional period image, and')
    print('  only if the source family dominates a 9-dimensional Hurwitz component of (P^1, 12 points, G\'\').')
    print('Monodromy obstruction (PROVED, exact input): over such a family the flat isomorphism H^1(B,V) = H^1(B,V^sigma)')
    print('  (V^sigma = V since sigma fixes K = Q(chi_V)) is, by Shapiro, a flat isomorphism H^1_par(U) = H^1_par(U^sigma) of')
    print('  local systems over a family whose pi_1 has finite-index image in the Hurwitz group; so for every stabilizer')
    print('  braid gamma some power gamma^N satisfies charpoly(rho(gamma)^N) = sigma(charpoly(rho(gamma)^N)), which forces')
    print('  a root-of-unity ratio mu/lambda between a non-root-of-unity eigenvalue lambda of rho(gamma) and one of')
    print('  sigma rho(gamma).  The test below excludes this, component by component.')
    samples = sorted(set((l.split()[1], l.split()[3]) for l in out3 if l.startswith('MONSUM')))
    for key in samples:
        print('  Hurwitz component of sample %s %s: obstruction %s' % (key[0], key[1],
              'PROVED (exact)' if passed.get(key, False) else 'NOT obtained'))
    assert len(samples) == 12 and all(passed.get(key, False) for key in samples)
    return passed

# ================================================================================================ main
def main():
    log('starting GAP jobs')
    jobs = [gap_start(GAP_PART3, 'part3'),
            gap_start(GAP_CTBL.replace('DPMAX', str(DPMAX)), 'ctbl'),
            gap_start(GAP_IMP.replace('IMPRIM', str(IMPRIM)), 'imprim')]
    for w in range(NW):
        jobs.append(gap_start('NMAX := %d; NW := %d; WID := %d;\n' % (NMAX, NW, w) + GAP_SMALL, 'small%d' % w))
    print('AL3: K = Q(sqrt-15) cover scout.  All statements below are exact (COMPUTED) unless labelled otherwise.')
    part1()
    outs = [gap_finish(j) for j in jobs]
    out3 = outs[0].split('\n'); outc = outs[1].split('\n') + outs[2].split('\n')
    outs_small = []
    for o in outs[3:]: outs_small += o.split('\n')
    part2(outs_small, outc)
    passed = part3(out3)
    section('PART 4. Verdict')
    print('No surviving candidate: no Hermitian form / discriminant to compute (see the note for the obstruction verdict).')
    print('ALL ASSERTIONS PASSED')
    log('done')

if __name__ == '__main__':
    main()