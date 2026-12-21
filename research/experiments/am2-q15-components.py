#!/usr/bin/env python3
"""AM-2: all Hurwitz components of the two K = Q(sqrt-15), N' = 12 descent Nielsen classes of rStation 115 Thm 3.

Classes (G'' = descent group, U = its representation over F = Q(sqrt-3, sqrt5)):
  (a)    G27 = 2 x 3.A6 (order 2160), U = reflection representation (dim 3), 12 reflections.
  (c)(I) W(H4) x mu3 (order 43200), U = refl (x) omega (dim 4), [L4 (0,0,1/3,1/3), L5 (0,0,2/3,2/3), 10 reflections].
A component is a B_12-orbit on the Nielsen set Ni(C): tuples (t_1..t_12) in G''^12 with t_1...t_12 = 1, generating G'',
in the class multiset C (fine Hurwitz space, marked point over infinity; no quotient by Inn or Aut is taken).
Braid convention (as in AL3): sigma_i: (.., a, b, ..) -> (.., a b a^-1, a, ..) at positions i, i+1; sigma_i^-1:
(a, b) -> (b, b^-1 a b).  A braid word is a list of signed generator indices (+i = sigma_i, -i = sigma_i^-1, 1-based).

What is computed (all exact, finite, exhaustive on the stated sets):
  PART A (class (a)).
    A1  GAP: G27 = Q x C2 with Q = 3.A6 (perm. degree 18), the reflection representation by Dixon's method; the 45
        reflections are exactly the elements (q, c) with q an involution of Q and c the generator of C2, and
        q -> (q, c) is a bijection onto them.  Hence Ni(a) = Ni(Q; 12 involutions) as B_12-sets (proof in the note).
        Schur multipliers M(G27), M(3.A6).
    A2  pair-free analysis: PF_k = set of k-tuples of involutions of Q (any product) whose B_k-orbit contains no tuple
        with two equal adjacent entries.  Computed exactly modulo simultaneous conjugation for k = 1..6: PF_6 is empty
        and PF_4 contains no product-one tuple.
    A3  the braid identities used by the reduction (pair passing, pair conjugation, simultaneous conjugation),
        checked for all relevant elements or on seeded samples.
    A4  doubled tuples (s1,s1,...,s6,s6): the moves s_i -> s_j s_i s_j generate one class on generating 6-multisets;
        checked by a breadth-first search modulo conjugation whose total size equals the number of generating
        6-multisets, computed independently by Moebius inversion over the closed sets of involutions.
    A5  executable reduction of seeded random elements of Ni(a) to doubled tuples (explicit braid words, asserted).
  PART C (class (c)(I)).
    C1  W(H4) as a permutation group on its 120 roots; the classes: 60 reflections; C40 = the 40 elements with
        characteristic polynomial (x^2+x+1)^2; L4 = omega^-1 C40, L5 = omega C40 (GAP checks spectra).
    C2  pair-free analysis for the 60 reflections: PF_5 is empty.
    C3  cores: all product-one 6-tuples of type {L4, L5, R^4}; their B_6-orbits modulo conjugation (5 classes) and
        the group each generates (exactly one class generates W(H4)).
    C4  exchange lemma: for every non-generating core class K and every reflection s outside <K>, the B_8-orbit of
        (K, s, s) contains a tuple with an adjacent equal pair of reflections whose complementary 6-tuple generates a
        strictly larger group.
    C5  braid identities for the mixed tuples; seeded reductions of random elements of Ni(c) to (core, 3 pairs).
  PART M (both classes; GAP, exact cyclotomics in Q(zeta15)): seeded generating product-one tuples, their classes,
    dim H^1_par = 6, Chevalley-Weil Hodge numbers (3,3) for every Galois conjugate, and the B2 test of AM-1
    (stabilizer gamma = T_A^{o_A} T_B^{o_B}, P0 = non-root-of-unity part, norm over Q(zeta15) of the
    ratio polynomial factored over Q by flint, no cyclotomic factor).

Run (from the repository root; GAP path overridable by the environment variable GAP):
    python3 research/experiments/am2-q15-components.py > research/experiments/am2-q15-components.out
Dependencies: Python 3.9 with python-flint 0.6.0; GAP 4.14.0.  Timings go to stderr only.
Exactness: no floating point; permutations and integers in Python, exact cyclotomics in GAP, flint fmpz_poly.
Determinism: Python's random module with fixed seeds, GAP's Mersenne twister with fixed seeds; every iteration over
  a set that influences the output is over a sorted list.
"""
import os, sys, time, json, subprocess, tempfile, random
from fractions import Fraction as Fr
from math import comb, gcd
from collections import deque, Counter, defaultdict
import flint

T0 = time.time()
def log(*a): print('[%7.1fs]' % (time.time() - T0), *a, file=sys.stderr, flush=True)
GAP = os.environ.get('GAP', os.path.expanduser('~/opt/gap-4.14.0/gap'))

def section(t):
    print(); print('=' * 110); print(t); print('=' * 110)

# ============================================================================================== GAP code
GAP_COMMON = r'''
SetPrintFormattingStatus("*stdout*", false);
Reset(GlobalMersenneTwister, 20261221); Reset(GlobalRandomSource, 20261221);
mkQ := function()   # 3.A6 as a permutation group (from the Schur cover 6.A6)
  local F, P, Zc, z2, Q;
  F := SchurCover(AlternatingGroup(6));
  P := Image(IsomorphismPermGroup(F)); P := Image(SmallerDegreePermutationRepresentation(P));
  Zc := Centre(P); z2 := First(Elements(Zc), y -> Order(y) = 2);
  Q := Image(NaturalHomomorphismByNormalSubgroup(P, Subgroup(P, [z2])));
  return Image(SmallerDegreePermutationRepresentation(Q));
end;
mkG27 := function(Q)   # returns [G = Q x C2 (perm), Dixon representation hom, matrix group]
  local G, t, ords, x, rep;
  G := DirectProduct(Q, CyclicGroup(IsPermGroup, 2));
  t := CharacterTable(G); ords := OrdersClassRepresentatives(t);
  x := First(Filtered(Irr(t), y -> y[1] = 3), y -> ForAny([1..Length(ords)], k -> ords[k] = 2 and y[k] = 1));
  rep := IrreducibleRepresentationsDixon(G, x);
  return [G, rep, Group(List(GeneratorsOfGroup(G), g -> g^rep))];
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
'''

GAP_EXPORT = GAP_COMMON + r'''
Q := mkQ();;
Print("QINFO order ", Size(Q), " degree ", NrMovedPoints(Q), " centre order ", Size(Centre(Q)),
      " perfect ", IsPerfectGroup(Q), " Q/Z(Q) isomorphic to A6 ", IdGroup(Q/Centre(Q)) = IdGroup(AlternatingGroup(6)), "\n");
invQ := Filtered(AsSSortedList(Q), y -> Order(y) = 2);;
Print("QINFO involutions ", Length(invQ), " one class ", Size(ConjugacyClass(Q, invQ[1])) = Length(invQ), "\n");
L := mkG27(Q);; G := L[1];; rep := L[2];; MG := L[3];;
I3 := IdentityMat(3);;
refl := Filtered(AsSSortedList(G), g -> g^rep <> I3 and (g^rep)^2 = I3 and RankMat(g^rep - I3) = 1);;
p1 := List(refl, g -> Image(Projection(G, 1), g));; p2 := List(refl, g -> Image(Projection(G, 2), g));;
Print("G27INFO |G27| = ", Size(MG), " (Dixon representation faithful: ", Size(MG) = Size(G), ") ; entries in F = Q(sqrt-3,sqrt5): ",
      ForAll(Flat(GeneratorsOfGroup(MG)), c -> GaloisCyc(c, 4) = c), "\n");
Print("G27INFO reflections ", Length(refl), " ; all of order 2: ", ForAll(refl, g -> Order(g) = 2),
      " ; C2-component nontrivial for all: ", ForAll(p2, c -> c <> One(c)),
      " ; Q-components are the involutions of Q, bijectively: ", Set(p1) = Set(invQ) and Length(Set(p1)) = Length(refl), "\n");
Print("G27INFO elements of Q x 1 are not reflections and det(q,1) = 1: ",
      ForAll(Q, q -> Determinant(Image(Embedding(G, 1), q)^rep) = 1), "\n");
Print("MULT M(G27) = ", AbelianInvariantsMultiplier(G), " ; M(3.A6) = ", AbelianInvariantsMultiplier(Q),
      " ; M(A6) = ", AbelianInvariantsMultiplier(AlternatingGroup(6)), "\n");
Print("INVQ ", List(invQ, y -> ListPerm(y, NrMovedPoints(Q))), "\n");
W := mkH4();;
roots := Orbit(W, [1, 0, 0, 0], OnRight);;
hom := ActionHomomorphism(W, roots, OnRight);;
Print("H4INFO |W(H4)| = ", Size(W), " ; roots ", Length(roots), " ; action faithful ", Size(Image(hom)) = Size(W), "\n");
Print("H4GENS ", List(GeneratorsOfGroup(W), m -> ListPerm(m^hom, Length(roots))), "\n");
Print("END\n");
QUIT;
'''

GAP_CERT = GAP_COMMON + r'''
applyword := function(g, w, n, V)
  # pull back the cocycles (rows of V, stacked u_1..u_r) along the positive braid word w (copied from AL3):
  # u'_i = u_i (b a^-1 - a^-1) + u_{i+1} a^-1, u'_{i+1} = u_i ; tuple (a,b) -> (a b a^-1, a).  Returns [new tuple, V*T].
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
  local r, I, rows, k, v, z, tail, eqs, sol, Zp, cob, cur, compl;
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
iscyclo := function(q)
  local d, k;
  d := Degree(q); q := q / LeadingCoefficient(q);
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
spectrum := function(g, u)   # sorted list of exponents j/o of the eigenvalues of g (with multiplicity)
  local o, I, res, j;
  o := Order(g); I := IdentityMat(u); res := [];
  for j in [0..o-1] do Append(res, ListWithIdenticalEntries(u - RankMat(g - E(o)^j * I), j/o)); od;
  return res;
end;
agea := function(g, u, a)    # age of g in U^a: sum of fractional parts of a * exponent
  return Sum(spectrum(g, u), q -> (a * q) - Int(a * q));
end;
certify := function(name, tup0, u, idx, ex)
  # invariants and the AL3 stabilizer search, stopping at the first B2 candidate (P0 not in K[x])
  local hp, r, I, ivs, pairs, c, w, res, A, cp, fac, P0, kr, Rp, NR, nroot, found, ntried, att, tup, rs, mv, hodge, a, h10;
  r := Length(tup0); I := IdentityMat(u); rs := RandomSource(IsMersenneTwister, 9000 + idx);
  tup := tup0; found := 0;
  for att in [0..8] do
    if att > 0 then
      mv := List([1..40], k -> Random(rs, [1..r-1]));
      tup := applyword(tup, mv, u, [])[1];
      if Product(tup) <> I then Error("braid move"); fi;
    fi;
    hp := H1par(tup, u);
    if Length(hp[3]) <> 6 then Error("dim H1par"); fi;
    hodge := Set(PrimeResidues(ex), a -> [-u + Sum(tup, g -> agea(g, u, a)), 6 - (-u + Sum(tup, g -> agea(g, u, a)))]);
    Print("H1PAR ", name, " sample ", idx, " braid-move ", att, " dim Z^1_par = ", hp[1], " dim B^1 = ", hp[2],
          " dim H^1_par = ", Length(hp[3]), " ; CW Hodge numbers (h10,h01) of U^a over all a in (Z/", ex, ")^x: ", hodge, "\n");
    if hodge <> [[3, 3]] then Error("Hodge numbers"); fi;
    ivs := Filtered(Concatenation(List([1..r-1], i -> List([i+1..Minimum(r, i+7)], j -> [i, j]))),
                    a -> RankMat(Product(tup{[a[1]..a[2]]}) - I) < u);
    pairs := Filtered(Cartesian(ivs, ivs), p -> p[1][1] < p[2][1] and p[2][1] <= p[1][2] and p[1][2] < p[2][2]);
    ntried := 0;
    for c in pairs do
      if found >= 1 or ntried >= 200 then break; fi;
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
      Print("MON ", name, " sample ", idx, " braid-move ", att, " twists ", c, " (gamma = T_A^o_A T_B^o_B fixes the tuple: true) ; charpoly in F[x] true ; root-of-unity eigenvalues ",
            nroot, " ; deg P0 = ", Degree(P0), " ; P0 = ", P0, " ; sigma(P0) = ", galpol(P0, 2), " ; P0 in K[x]: false\n");
      Print("NORMRES ", name, " ", idx, " ", att, " ", c, " ; ", CoefficientsOfUnivariatePolynomial(NR), "\n");
    od;
    Print("MONSUM ", name, " sample ", idx, " braid-move ", att, " candidate intervals ", Length(ivs), " overlapping pairs ",
          Length(pairs), " tried ", ntried, " ; certificates found: ", found, "\n");
    if found > 0 then break; fi;
  od;
  if found = 0 then Error("no certificate"); fi;
end;
sample := function(name, M, firsts, pool, u, idx, seed, ex)
  # seeded tuple (firsts[1] elt, ..., pool elts, last) with product 1 generating M; last must lie in pool
  local rs, tries, tup, last, gen, nice, I, k;
  rs := RandomSource(IsMersenneTwister, seed); nice := NiceMonomorphism(M); I := IdentityMat(u); tries := 0;
  repeat
    tries := tries + 1;
    tup := List(firsts, C -> C[Random(rs, [1..Length(C)])]);
    Append(tup, List([1..12 - Length(firsts) - 1], k -> pool[Random(rs, [1..Length(pool)])]));
    last := Product(tup)^-1; gen := false;
    if last in pool then
      Add(tup, last);
      gen := Size(Group(List(tup, y -> ImagesRepresentative(nice, y)))) = Size(M);
    fi;
  until gen;
  if Product(tup) <> I then Error("product"); fi;
  Print("WIT ", name, " sample ", idx, " seed ", seed, " tries ", tries, " product = 1: true ; generates G'': true ; spectra ",
        List(tup, g -> spectrum(g, u)), "\n");
  certify(name, tup, u, idx, ex);
end;
Q := mkQ();; L := mkG27(Q);; G27 := L[3];;
R45 := Filtered(AsSSortedList(G27), g -> g <> IdentityMat(3) and g^2 = IdentityMat(3) and RankMat(g - IdentityMat(3)) = 1);;
ex27 := Exponent(G27);;
Print("CASE a:G27 |G''| = ", Size(G27), " reflections ", Length(R45), " exponent ", ex27, "\n");
for i in [1..2] do sample("a:G27", G27, [], R45, 3, i, 27100 + i, ex27); od;
W := mkH4();; I4 := IdentityMat(4);;
H4mu3 := Group(Concatenation(GeneratorsOfGroup(W), [E(3) * I4]));;
elW := AsSSortedList(W);;
R60 := Filtered(elW, g -> g^2 = I4 and RankMat(g - I4) = 1);;
C40 := Filtered(elW, g -> Order(g) = 3 and RankMat(g - I4) = 4);;
L4 := List(C40, g -> E(3)^2 * g);; L5 := List(C40, g -> E(3) * g);;
ex43 := Exponent(H4mu3);;
Print("CASE c:W(H4)xmu3 |G''| = ", Size(H4mu3), " reflections ", Length(R60), " |C40| = ", Length(C40),
      " C40 one W-class: ", Size(ConjugacyClass(W, C40[1])) = 40,
      " ; spectra L4 = omega^-1 C40: ", Set(L4, g -> spectrum(g, 4)), " L5 = omega C40: ", Set(L5, g -> spectrum(g, 4)),
      " ; L4, L5 are H4mu3-classes: ", Size(ConjugacyClass(H4mu3, L4[1])) = 40 and Size(ConjugacyClass(H4mu3, L5[1])) = 40,
      " ; exponent ", ex43, "\n");
for i in [1..2] do sample("c:W(H4)xmu3", H4mu3, [L4, L5], R60, 4, i, 43100 + i, ex43); od;
Print("END\n");
QUIT;
'''

def gap_start(code, tag):
    fd, path = tempfile.mkstemp(prefix='am2-%s-' % tag, suffix='.g')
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
    return out.split('\n')

def parse_list(s):
    """parse a GAP list of (lists of) rationals into Python Fractions"""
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

# ============================================================================================== permutation groups
def mul(p, q):   # product p*q in GAP's convention (apply p, then q)
    return tuple(q[i] for i in p)

def pinv(p):
    q = [0] * len(p)
    for i, x in enumerate(p): q[x] = i
    return tuple(q)

def closure(gens):
    e = tuple(range(len(gens[0]))); els = [e]; idx = {e: 0}; fr = [e]
    while fr:
        nf = []
        for g in fr:
            for r in gens:
                h = mul(g, r)
                if h not in idx:
                    idx[h] = len(els); els.append(h); nf.append(h)
        fr = nf
    return els, idx

def gen_size(gens):
    if not gens: return 1
    return len(closure(sorted(set(gens)))[0])

class Labels:
    """A union of conjugacy classes of a permutation group, labelled 0..n-1, with the conjugation action and the
    Hurwitz tables H[a][b] = label of a b a^-1, Hi[a][b] = label of a^-1 b a."""
    def __init__(self, els, elts, kinds):
        self.elts = elts; self.kinds = kinds; self.n = n = len(elts)
        pos = {(kinds[l], elts[l]): l for l in range(n)}
        self.pos = pos
        cj = set()
        for g in els:
            gi = pinv(g)
            cj.add(tuple(pos[(kinds[l], mul(mul(gi, elts[l]), g))] for l in range(n)))
        self.CJ = sorted(cj)                         # the distinct conjugation actions (Inn(G) acting on labels)
        self.H = [[pos[(kinds[b], mul(mul(elts[a], elts[b]), pinv(elts[a])))] for b in range(n)] for a in range(n)]
        self.Hi = [[pos[(kinds[b], mul(mul(pinv(elts[a]), elts[b]), elts[a]))] for b in range(n)] for a in range(n)]
        self.rep = [min(p[l] for p in self.CJ) for l in range(n)]
        self.TO = [[p for p in self.CJ if p[l] == self.rep[l]] for l in range(n)]
    def canon(self, t):
        best = None
        for p in self.TO[t[0]]:
            x = tuple(p[a] for a in t)
            if best is None or x < best: best = x
        return best
    def stab(self, t):   # order of the stabilizer in Inn(G) of a canonical tuple t
        return sum(1 for p in self.TO[t[0]] if tuple(p[a] for a in t) == t)
    def moves(self, t):
        H, Hi = self.H, self.Hi
        for i in range(len(t) - 1):
            a, b = t[i], t[i + 1]
            yield t[:i] + (H[a][b], a) + t[i + 2:]
            yield t[:i] + (b, Hi[b][a]) + t[i + 2:]
    def apply(self, t, word):
        t = list(t)
        for s in word:
            i = abs(s) - 1; a, b = t[i], t[i + 1]
            if s > 0: t[i], t[i + 1] = self.H[a][b], a
            else: t[i], t[i + 1] = b, self.Hi[b][a]
        return tuple(t)
    def prod(self, t):
        g = tuple(range(len(self.elts[0])))
        for a in t: g = mul(g, self.elts[a])
        return g

def pairfree(Lb, cls, kmax):
    """PF_k (k = 1..kmax) for tuples of labels in the conjugacy class cls (a list of labels), modulo conjugation.
    PF_k = canonical forms of k-tuples whose B_k-orbit has no tuple with two equal adjacent entries.  A k-tuple is
    pair-free iff every tuple of its orbit has no equal adjacent entries and has its (k-1)-prefix and (k-1)-suffix
    pair-free.  Every pair-free k-tuple is conjugate to c + (r,) with c a canonical element of PF_{k-1}."""
    PF = {1: {Lb.canon((r,)) for r in cls}}
    rows = []
    for k in range(2, kmax + 1):
        prev = PF[k - 1]; cur = set(); bad = set()
        for c in sorted(prev):
            for r in cls:
                x = Lb.canon(c + (r,))
                if x in cur or x in bad: continue
                seen = {x}; st = [x]
                ok = not any(x[i] == x[i + 1] for i in range(k - 1)) and Lb.canon(x[1:]) in prev
                while st and ok:
                    y = st.pop()
                    for z in Lb.moves(y):
                        z = Lb.canon(z)
                        if z in seen: continue
                        if any(z[i] == z[i + 1] for i in range(k - 1)) or Lb.canon(z[:-1]) not in prev \
                                or Lb.canon(z[1:]) not in prev:
                            ok = False; break
                        seen.add(z); st.append(z)
                if ok: cur |= seen
                else: bad |= seen
        PF[k] = cur
        total = sum(len(Lb.CJ) // Lb.stab(t) for t in cur)
        rows.append((k, len(cur), total))
        log('PF', k, len(cur))
        if not cur: break
    return PF, rows

def find_pair_word(Lb, block, maxnodes=2000000):
    """breadth-first search in the B_k-orbit of an actual tuple for a tuple with two equal adjacent entries;
    returns (braid word, tuple, position)"""
    start = tuple(block)
    for i in range(len(start) - 1):
        if start[i] == start[i + 1]: return [], start, i
    par = {start: None}; dq = deque([start])
    while dq:
        t = dq.popleft()
        for s in [g for i in range(1, len(t)) for g in (i, -i)]:
            z = Lb.apply(t, [s])
            if z in par: continue
            par[z] = (t, s)
            for i in range(len(z) - 1):
                if z[i] == z[i + 1]:
                    w = []; y = z
                    while par[y] is not None:
                        y, s2 = par[y]; w.append(s2)
                    return w[::-1], z, i
            dq.append(z)
        assert len(par) < maxnodes
    raise AssertionError('no pair in orbit')

def shift(word, off):
    return [s + off if s > 0 else s - off for s in word]

def move_pair_to_end(t, i, n):
    """word moving the equal pair at 0-based positions i, i+1 to positions n-2, n-1 (others unchanged)"""
    w = []
    for p in range(i, n - 2):
        w += [p + 2, p + 1]       # (s, s, x) -> (x, s, s) at 0-based positions p, p+1, p+2
    return w

# ============================================================================================== PART A
def part_a(exp_lines):
    section('PART A. Class (a): G27 = 2 x 3.A6, U = reflection representation, 12 reflections')
    for l in exp_lines:
        if l.split(' ')[0] in ('QINFO', 'G27INFO', 'MULT'): print('  ' + l)
    info = '\n'.join(l for l in exp_lines if l.split(' ')[0] in ('QINFO', 'G27INFO'))
    assert 'false' not in info and 'reflections 45' in info and 'order 1080' in info
    invq = [l for l in exp_lines if l.startswith('INVQ ')][0][5:]
    C = [tuple(x - 1 for x in p) for p in json.loads(invq)]
    els, idx = closure(C)
    assert len(els) == 1080 and len(C) == 45
    Lb = Labels(els, C, [0] * 45)
    assert len(Lb.CJ) == 360                       # Inn(3.A6) = A6 acts faithfully on the 45 involutions
    e = tuple(range(18))
    print()
    print('A1. Ni(a) = Ni(Q; 12 involutions), Q = 3.A6 (PROVED in the note from the GAP lines above): a reflection of G27')
    print('    is (q, c), q an involution of Q, c the generator of C2; products of 12 reflections are (q1...q12, 1);')
    print('    <(q_i, c)> = G27 iff <q_i> = Q.  Below, all computations are in Q (45 involutions, Inn(Q) = A6 of order 360).')

    # ---------------- A2: pair-free analysis
    PF, rows = pairfree(Lb, list(range(45)), 7)
    print()
    print('A2. Pair-free sets PF_k (k-tuples of involutions, any product, whose B_k-orbit has no equal adjacent entries):')
    print('      k   classes mod Inn(Q)   tuples')
    for k, nc, tot in rows: print('    %3d %20d %8d' % (k, nc, tot))
    assert rows[-1][0] == 6 and rows[-1][1] == 0
    p1 = [t for t in PF[4] if Lb.prod(t) == e]
    print('    PF_6 is empty: every 6-tuple of involutions of Q is braid-equivalent to one with two equal adjacent entries.')
    print('    product-one tuples in PF_4: %d (so every product-one 4-tuple of involutions is braid-equivalent to one' % len(p1))
    print('    with two equal adjacent entries).')
    assert len(p1) == 0
    assert all(Lb.prod((a, b)) != e for a in range(45) for b in range(45) if a != b)   # (a, b) product one => a = b

    # ---------------- A3: braid identities
    ok1 = all(Lb.apply((s, s, t), [2, 1]) == (t, s, s) for s in range(45) for t in range(45))
    ok2 = all(Lb.apply((t, s, s), [-1, -2, -2, -1]) == (t, Lb.Hi[t][s], Lb.Hi[t][s]) for s in range(45) for t in range(45))
    print()
    print('A3. Braid identities (asserted for all involutions s, t of Q):')
    print('    (s, s, t) --[+2,+1]--> (t, s, s): an equal pair passes any entry, both unchanged: %s' % ok1)
    print('    (t, s, s) --[-1,-2,-2,-1]--> (t, t^-1 s t, t^-1 s t): a pair is conjugated by an adjacent entry: %s' % ok2)
    assert ok1 and ok2

    def is_gen(t):
        return gen_size([C[a] for a in set(t)]) == 1080
    rng = random.Random(20261221)
    def random_ni(rng):
        tries = 0
        while True:
            tries += 1
            t = [rng.randrange(45) for _ in range(11)]
            g = pinv(Lb.prod(t))
            if (0, g) in Lb.pos:
                t.append(Lb.pos[(0, g)])
                if is_gen(t): return tuple(t), tries
    n12 = 12
    wrot = [-i for i in range(1, n12)] + [-i for i in range(n12 - 1, 0, -1)]
    samp = [random_ni(rng)[0] for _ in range(6)]
    ok3 = True
    for T in samp:
        conj = tuple(Lb.Hi[T[0]][a] for a in T)                 # t1^-1 T t1
        ok3 = ok3 and Lb.apply(T, wrot) == conj
        ok3 = ok3 and Lb.apply(T, [-i for i in range(1, n12)]) == T[1:] + T[:1]
    print('    for product-one 12-tuples T (6 seeded elements of Ni(a)): sigma_1^-1...sigma_11^-1 maps T to the cyclic')
    print('    rotation (t2, ..., t12, t1), and sigma_1^-1...sigma_11^-1 sigma_11^-1...sigma_1^-1 maps T to t1^-1 T t1: %s' % ok3)
    assert ok3

    # ---------------- A4: doubled tuples
    pos = {c: i for i, c in enumerate(C)}
    def invset(gl):
        S = {e}; fr = [e]; gs = [C[a] for a in gl]
        while fr:
            nf = []
            for g in fr:
                for h in gs:
                    k = mul(g, h)
                    if k not in S: S.add(k); nf.append(k)
            fr = nf
        return frozenset(pos[g] for g in S if g in pos), len(S)
    closed = {frozenset(): 1}; fr = [frozenset()]
    while fr:
        nf = []
        for X in fr:
            for r in range(45):
                if r in X: continue
                Y, o = invset(sorted(X | {r}))
                if Y not in closed: closed[Y] = o; nf.append(Y)
        fr = sorted(nf, key=lambda s: sorted(s))
    cs = sorted(closed, key=lambda s: (len(s), sorted(s)))
    f = {}
    for X in cs:
        f[X] = comb(len(X) + 5, 6) - sum(f[Y] for Y in cs if len(Y) < len(X) and Y < X)
    top = frozenset(range(45))
    assert closed[top] == 1080
    ngen = f[top]
    log('moebius done', ngen)
    def canonm(S):
        best = None
        for a in sorted(set(S)):
            for p in Lb.TO[a]:
                x = tuple(sorted(p[b] for b in S))
                if best is None or x < best: best = x
        return best
    def stabm(S):
        return sum(1 for a in set(S) for p in Lb.TO[a] if tuple(sorted(p[b] for b in S)) == S)
    start = canonm((0, 0, 0, 0, 3, 15))
    assert invset(sorted(set(start)))[0] == top
    seen = {start}; st = [start]
    while st:
        S = st.pop()
        for i in range(6):
            for j in range(6):
                if S[i] == S[j]: continue
                T = list(S); T[i] = Lb.H[S[j]][S[i]]
                c = canonm(T)
                if c not in seen: seen.add(c); st.append(c)
    tot = sum(360 // stabm(S) for S in seen)
    print()
    print('A4. Doubled tuples (s1,s1,...,s6,s6) generating Q, modulo the moves s_i -> s_j s_i s_j (j != i) (realized by')
    print('    braids: conjugate pair i by the entry s_j of pair j) and simultaneous conjugation (realized by braids):')
    print('    closed sets of involutions (= involution sets of involution-generated subgroups of Q): %d' % len(closed))
    print('    generating 6-multisets of involutions (Moebius inversion over the closed sets): %d' % ngen)
    print('    class of the multiset %s: %d classes mod Inn(Q), %d multisets in total' % (start, len(seen), tot))
    print('    -> every generating 6-multiset lies in this one class: %s' % (tot == ngen))
    assert tot == ngen

    # ---------------- A5: executable reduction of seeded elements of Ni(a)
    print()
    print('A5. Seeded elements T of Ni(a) reduced to doubled tuples by explicit braid words (6 samples):')
    rng = random.Random(27027)
    for k in range(6):
        T, tries = random_ni(rng)
        cur = T; word = []; m = 12
        while m > 0:
            blk = cur[:min(m, 6)]
            w, z, i = find_pair_word(Lb, blk)
            cur = Lb.apply(cur, w); word += w
            assert cur[i] == cur[i + 1]
            w2 = move_pair_to_end(cur, i, m)
            cur = Lb.apply(cur, w2); word += w2
            assert cur[m - 2] == cur[m - 1] and Lb.prod(cur[:m - 2]) == e
            m -= 2
        assert Lb.apply(T, word) == cur
        assert all(cur[2 * j] == cur[2 * j + 1] for j in range(6))
        assert canonm(tuple(cur[2 * j] for j in range(6))) in seen
        print('    sample %d: T = %s (tries %d) -> braid word of length %3d -> doubled tuple %s' %
              (k + 1, list(T), tries, len(word), list(cur)))
    print()
    print('RESULT (a): Ni(a) is a single B_12-orbit, i.e. the Hurwitz space of class (a) has exactly ONE component')
    print('  (PROVED in the note; the finite inputs PF_6 = 0, PF_4 has no product-one tuple, and the A4 count are COMPUTED).')
    return True

# ============================================================================================== PART C
def part_c(exp_lines):
    section('PART C. Class (c)(I): W(H4) x mu3, U = refl (x) omega, [L4, L5, 10 reflections]')
    for l in exp_lines:
        if l.startswith('H4INFO'): print('  ' + l)
    gl = [l for l in exp_lines if l.startswith('H4GENS ')][0][7:]
    gens = [tuple(x - 1 for x in p) for p in json.loads(gl)]
    els, idx = closure(gens)
    assert len(els) == 14400
    e = tuple(range(120))
    def order(p):
        k, q = 1, p
        while q != e: q = mul(q, p); k += 1
        return k
    Rf = sorted(set(mul(mul(pinv(g), gens[0]), g) for g in els))
    def fixed(p): return sum(1 for i, x in enumerate(p) if i == x)
    # C40: elements of order 3 whose class has size 40 (characteristic polynomial (x^2+x+1)^2, checked in GAP)
    o3 = [g for g in els if order(g) == 3]
    classes = []; rem = set(o3)
    while rem:
        g = min(rem); c = set(mul(mul(pinv(h), g), h) for h in els); classes.append(sorted(c)); rem -= c
    C40 = [c for c in classes if len(c) == 40][0]
    assert len(Rf) == 60 and sorted(len(c) for c in classes) == [40, 400]
    assert all(fixed(g) == 0 for g in C40)       # fixed-point-free on the roots (no eigenvalue 1)
    print('  W(H4): %d elements; reflections %d (one class); order-3 classes of sizes %s; C40 acts without fixed roots.'
          % (len(els), len(Rf), sorted(len(c) for c in classes)))
    print('  Ni(c) = { (marked) tuples of W(H4) with one entry x in C40 marked L4 (= omega^-1 x), one entry y in C40 marked')
    print('  L5 (= omega y), ten reflections, product 1, generating W(H4) } as B_12-sets (PROVED in the note).')
    elts = Rf + C40 + C40; kinds = [0] * 60 + [1] * 40 + [2] * 40
    Lb = Labels(els, elts, kinds)
    assert len(Lb.CJ) == 7200                     # Inn(W(H4)) = W(H4)/{+-1}
    REF = list(range(60))

    # ---------------- C2: pair-free analysis for reflections
    PF, rows = pairfree(Lb, REF, 6)
    print()
    print('C2. Pair-free sets PF_k for the 60 reflections of W(H4):')
    print('      k   classes mod Inn(W)   tuples')
    for k, nc, tot in rows: print('    %3d %20d %9d' % (k, nc, tot))
    assert rows[-1][0] == 5 and rows[-1][1] == 0
    print('    PF_5 is empty: every 5-tuple of reflections is braid-equivalent to one with two equal adjacent entries.')

    # ---------------- C3: cores
    pp = defaultdict(list)
    for a in REF:
        for b in REF:
            pp[mul(Rf[a], Rf[b])].append((a, b))
    x0 = Lb.rep[60]
    cores = set()
    for y in range(100, 140):
        z = pinv(mul(elts[x0], elts[y]))
        for u in sorted(pp):
            w = mul(pinv(u), z)
            if w in pp:
                for (a, b) in pp[u]:
                    for (c, d) in pp[w]:
                        cores.add(Lb.canon((x0, y, a, b, c, d)))
    orb = {}; reps = []
    for c in sorted(cores):
        if c in orb: continue
        k = len(reps); reps.append(c); orb[c] = k; st = [c]
        while st:
            t = st.pop()
            for z in Lb.moves(t):
                z = Lb.canon(z)
                if z not in orb: orb[z] = k; st.append(z)
    sz = Counter(orb.values())
    go = [gen_size([elts[a] for a in set(r)]) for r in reps]
    ntot = [sum(7200 // Lb.stab(t) for t in orb if orb[t] == k) for k in range(len(reps))]
    print()
    print('C3. Cores = product-one 6-tuples of type {L4, L5, R^4} (any positions).  Labels: 0..59 reflections,')
    print('    60..99 L4, 100..139 L5.  Canonical cores with L4, L5 first: %d; B_6-orbits modulo Inn(W):' % len(cores))
    print('    class  representative                  canonical forms   tuples   |<core>|')
    for k, r in enumerate(reps):
        print('    %5d  %-30s %10d %12d %8d' % (k, str(list(r)), sz[k], ntot[k], go[k]))
    gen_classes = [k for k in range(len(reps)) if go[k] == 14400]
    print('    classes generating W(H4): %s (exactly one)' % gen_classes)
    assert len(gen_classes) == 1 and len(reps) == 5

    # ---------------- C4: exchange lemma
    def subgroup_set(t):
        gs = sorted(set(elts[a] for a in t)); S = {e}; fr = [e]
        while fr:
            nf = []
            for g in fr:
                for h in gs:
                    k = mul(g, h)
                    if k not in S: S.add(k); nf.append(k)
            fr = nf
        return S
    print()
    print('C4. Exchange lemma: for each non-generating core class K (representative) and each reflection s not in <K>,')
    print('    breadth-first search in the B_8-orbit (mod Inn(W)) of (K, s, s) for a tuple with equal adjacent reflections')
    print('    whose complementary 6-tuple (a core) generates a strictly larger group:')
    print('    class |<K>|  #s   found |<K\'>| (histogram)            max BFS nodes')
    for k, K in enumerate(reps):
        if go[k] == 14400: continue
        Hs = subgroup_set(K)
        hist = Counter(); mx = 0; ns = 0
        for s in REF:
            if Rf[s] in Hs: continue
            ns += 1
            start = Lb.canon(K + (s, s))
            seen = {start}; dq = deque([start]); found = None
            while dq and found is None:
                t = dq.popleft()
                for i in range(7):
                    if t[i] == t[i + 1] and t[i] < 60:
                        g2 = go[orb[Lb.canon(t[:i] + t[i + 2:])]]
                        if g2 > go[k]: found = g2; break
                if found: break
                for z in Lb.moves(t):
                    z = Lb.canon(z)
                    if z not in seen: seen.add(z); dq.append(z)
            assert found is not None
            hist[found] += 1; mx = max(mx, len(seen))
        print('    %5d %5d %4d   %-36s %8d' % (k, go[k], ns, str(sorted(hist.items())), mx))
        assert ns == 60 - sum(1 for s in REF if Rf[s] in Hs)
    print('    every case found (asserted).')

    # ---------------- C5: braid identities and seeded reductions
    ok1 = all(Lb.apply((s, s, t), [2, 1]) == (t, s, s) for s in REF for t in range(140))
    ok2 = all(Lb.apply((t, s, s), [-1, -2, -2, -1]) == (t, Lb.Hi[t][s], Lb.Hi[t][s]) for s in REF for t in range(140))
    print()
    print('C5. Braid identities (asserted for all reflections s and all labels t, including L4/L5 entries):')
    print('    (s, s, t) --[+2,+1]--> (t, s, s): %s ;  (t, s, s) --[-1,-2,-2,-1]--> (t, t^-1 s t, t^-1 s t): %s' % (ok1, ok2))
    assert ok1 and ok2
    # product-one block X passes an entry unchanged, and is conjugated by an adjacent entry
    rng = random.Random(43043)
    okb = True
    for _ in range(200):
        K = reps[rng.randrange(5)]
        K = Lb.apply(K, [rng.choice([1, 2, 3, 4, 5, -1, -2, -3, -4, -5]) for _ in range(30)])
        t = rng.randrange(140)
        okb = okb and Lb.apply(K + (t,), [6, 5, 4, 3, 2, 1]) == (t,) + K
        okb = okb and Lb.apply((t,) + K, [-1, -2, -3, -4, -5, -6] + [-6, -5, -4, -3, -2, -1]) == \
            (t,) + tuple(Lb.Hi[t][a] for a in K)
    print('    product-one 6-blocks K (200 seeded): (K, t) --[+6..+1]--> (t, K) and (t, K) --[-1..-6,-6..-1]--> (t, t^-1 K t): %s' % okb)
    assert okb
    def is_gen(t): return gen_size([elts[a] for a in set(t)]) == 14400
    def random_ni(rng):
        tries = 0
        while True:
            tries += 1
            t = [60 + rng.randrange(40), 100 + rng.randrange(40)] + [rng.randrange(60) for _ in range(9)]
            g = pinv(Lb.prod(t))
            if (0, g) in Lb.pos:
                t.append(Lb.pos[(0, g)])
                if is_gen(t): return tuple(t), tries
    n12 = 12
    wrot = [-i for i in range(1, n12)] + [-i for i in range(n12 - 1, 0, -1)]
    print('    seeded elements T of Ni(c) (specials first) reduced to (core, 3 pairs) by explicit braid words:')
    for k in range(6):
        T, tries = random_ni(rng)
        assert Lb.apply(T, wrot) == tuple(Lb.Hi[T[0]][a] for a in T)      # simultaneous conjugation by t1
        cur = T; word = []; m = 12
        while m > 6:
            w, z, i = find_pair_word(Lb, cur[2:7])
            w = shift(w, 2); cur = Lb.apply(cur, w); word += w; i += 2
            assert cur[i] == cur[i + 1]
            w2 = move_pair_to_end(cur, i, m); cur = Lb.apply(cur, w2); word += w2
            assert cur[m - 2] == cur[m - 1]
            m -= 2
        assert Lb.apply(T, word) == cur and Lb.prod(cur[:6]) == e
        kc = orb[Lb.canon(cur[:6])]
        print('    sample %d: T = %s (tries %d) -> word length %3d -> core %s (class %d, |<core>| = %d) + pairs %s' %
              (k + 1, list(T), tries, len(word), list(cur[:6]), kc, go[kc], list(cur[6:])))
    print()
    print('RESULT (c)(I): Ni(c) is a single B_12-orbit, i.e. the Hurwitz space of class (c)(I) has exactly ONE component')
    print('  (PROVED in the note; the finite inputs PF_5 = 0, the 5 core classes and the exchange searches are COMPUTED).')
    return True

# ============================================================================================== PART M
def part_m(cert_lines):
    section('PART M. Invariants and the B2 monodromy certificate on seeded tuples (one component per class)')
    print('Conventions: sigma = (zeta15 -> zeta15^2) restricted to F (fixes sqrt-15, moves sqrt5); U^a = Galois conjugate by')
    print('  zeta -> zeta^a; h10(U^a) = -u + sum of ages (Chevalley-Weil), h01 = 6 - h10.')
    norm = []
    for l in cert_lines:
        if l.startswith('NORMRES'):
            head, cf = l.split(';', 1); norm.append((head.strip(), parse_list(cf)))
        elif l.split(' ')[0] in ('CASE', 'WIT', 'H1PAR', 'MON', 'MONSUM'):
            print('  ' + l)
    print()
    print('B2 test: N(x) = Norm_{Q(zeta15)/Q} charpoly(C(sigma P0) (x) C(P0)^-1), factored over Q (flint):')
    passed = {}
    for head, cf in norm:
        den = 1
        for c in cf: den = den * c.denominator // gcd(den, c.denominator)
        pz = flint.fmpz_poly([int(c * den) for c in cf])
        fac = pz.factor()[1]
        cyc = [f for f, ex in fac if f.is_cyclotomic()]
        ok = len(cyc) == 0 and pz.degree() > 0
        parts = head.split()
        passed[(parts[1], parts[2])] = ok
        print('    %-44s deg N = %3d, irreducible factors %2d, cyclotomic factors %d -> %s' %
              (head[8:], pz.degree(), len(fac), len(cyc), 'B2 holds (Theorem A hypotheses 1, 2)' if ok else 'inconclusive'))
    keys = sorted(passed)
    assert len(keys) == 4 and all(passed[k] for k in keys)
    hp = [l for l in cert_lines if l.startswith('H1PAR')]
    assert len(hp) == 4 and all('dim H^1_par = 6' in l and '[ [ 3, 3 ] ]' in l for l in hp)
    wit = [l for l in cert_lines if l.startswith('WIT')]
    assert len(wit) == 4 and all('product = 1: true ; generates G\'\': true' in l for l in wit)
    case = '\n'.join(l for l in cert_lines if l.startswith('CASE'))
    assert 'false' not in case
    return passed

# ============================================================================================== main
def main():
    log('starting GAP jobs')
    jcert = gap_start(GAP_CERT, 'cert')
    exp_lines = gap_finish(gap_start(GAP_EXPORT, 'export'))
    print('AM-2: Hurwitz components of the K = Q(sqrt-15), N\' = 12 descent Nielsen classes (a) and (c)(I).')
    print('All statements below are exact outputs (COMPUTED); the deductions are in research/notes/am2-q15-components.md.')
    print('Component = B_12-orbit on Ni(C) = {product-one generating 12-tuples in the class multiset C}.')
    part_a(exp_lines)
    log('part A done')
    part_c(exp_lines)
    log('part C done')
    cert_lines = gap_finish(jcert)
    part_m(cert_lines)
    section('VERDICT')
    print('(a)    G27, 12 reflections:            1 component; B2 certificate on it -> ALL COMPONENTS OBSTRUCTED.')
    print('(c)(I) W(H4) x mu3, [L4, L5, R^10]:     1 component; B2 certificate on it -> ALL COMPONENTS OBSTRUCTED.')
    print('(Statements about descended full-domain sources in the sense of AM-1 Theorem A; conditional on its CITED inputs.)')
    print('ALL ASSERTIONS PASSED')
    log('done')

if __name__ == '__main__':
    main()
