#!/usr/bin/env python3
"""AY-3: Hurwitz components of the Q(sqrt-2) descent class (e) G'' = W(E8).mu8 = (W(E8) x mu8)/<(-1,-1)> of rStation 115
Thm 3 (U of dimension 8, F = Q(zeta8)), all 11 configurations of rStation 115 Table 1, and Theorem A certificates.

Notation.  Elements of G'' are zeta8^s * w (w in W = W(E8), s mod 8, zeta8^4 = -1 in W).  A configuration lists its
non-reflection ("special") classes as (W-class, s).  C8 is the W-class with characteristic polynomial (x^4+1)^2
(|C8| = 3 628 800); L1 = zeta8 * C8, L2 = zeta8^3 * C8 are the classes of spectrum (0_2,1/4_2,1/2_2,3/4_2) in the cosets
s = 1, 3.  Braid convention (as AX-1/AM-3): sigma_i (.., a, b, ..) = (.., a b a^-1, a, ..).

What is computed (exact: integer numpy arrays of root permutations, python-flint, GAP integers/cyclotomics):
 P0  W(E8) on its 240 roots (root coordinates, Bourbaki labels); the 112 classes (GAP: size, order, rank(w-1),
     characteristic polynomial, key = fixed-root counts of w^k, k = 1..30, asserted to separate the classes); for each
     class whether it is parabolic quasi-Coxeter (pqC): one deterministic reduced reflection factorization (Carter
     lemma: next root orthogonal to the fixed space) is tested to generate the parabolic closure (exact test by DL24
     Prop. 6: for pqC elements every reduced factorization generates W_g).
 P1  Identification of the 11 configurations of Table 1 by coset and spectrum (spectra recomputed from the
     characteristic polynomials), class sizes.
 P2  Pair graphs.  For (e)(I) [L1, L2, R^10] and the four W-level problems of (e)(III) [L, L', R^9] (each serving two
     configurations related by the Galois automorphism zeta8 -> zeta8^3), the ordered pairs of specials in normal
     position, modulo simultaneous conjugation, are enumerated as the orbits of C_W(u0) on C8 (u0 = W-part of the
     second special, anchored); completeness is asserted by sum of orbit sizes = |C8|.  For each pair: x =
     (product of specials)^-1 in W, its class, pqC status; "good" = x pqC and <w, u0, reflections of W_x> transitive on
     the 120 reflections (node lemma of the note: then all Nielsen tuples with this pair form one braid orbit).
     Union-find over good pairs along the moves sigma_2^{-2}, sigma_2^{2} (all 120 reflections as first block entry);
     escape analysis of the other pairs (criteria A, B, C of the note, iterated to a fixed point, moves m, p, q).
 P3  (e)(II): the analogous single-pair analysis ("Stage 2") for the anchor pair P0: all triples (P0, c), c in the
     class of the third special; the full (e)(II) count is not attempted (see the note).
 P4  Representative tuples for all 11 configurations (explicit, product one, generating, classes asserted) and
     Theorem A certificates computed in GAP with the AX-1 cocycle code (copied verbatim): dim H^1_par = 6,
     Chevalley-Weil Hodge numbers (3,3), stabilizer braid gamma = T_A^oA T_B^oB, P0 != sigma(P0), test B2 (flint
     factorization of the norm resultant, no cyclotomic factor) and B1 data.
 P5  Question 4 inputs: absolute irreducibility of the reductions of U modulo a prime above 5 (GAP MeatAxe).
Run (repository root): python3 research/experiments/ay3-e-we8mu8-components.py > research/experiments/ay3-e-we8mu8-components.out
Dependencies: Python 3.9, numpy (integer arrays only), python-flint 0.6.0, GAP 4.14.0 (path via environment variable GAP).
Determinism: random.Random / GAP Mersenne twisters with fixed seeds; GAP output only through invariants and sorted
sets; at most 3 processes (this one + 2 GAP certificate jobs); timings go to stderr only.
"""
import os, sys, time, random, subprocess, tempfile, json
from collections import Counter
import numpy as np
import flint

T0 = time.time()
def log(*a): print('[%7.1fs]' % (time.time() - T0), *a, file=sys.stderr, flush=True)
GAP = os.environ.get('GAP', os.path.expanduser('~/opt/gap-4.14.0/gap'))
def out(*a): print(*a, flush=True)

# =============================================================================== P0: roots and permutations
CART = [[2,0,-1,0,0,0,0,0],[0,2,0,-1,0,0,0,0],[-1,0,2,-1,0,0,0,0],[0,-1,-1,2,-1,0,0,0],[0,0,0,-1,2,-1,0,0],
        [0,0,0,0,-1,2,-1,0],[0,0,0,0,0,-1,2,-1],[0,0,0,0,0,0,-1,2]]
CA = np.array(CART, dtype=np.int64)
U8 = np.uint8

def build_roots():
    E = [tuple(int(i == j) for j in range(8)) for i in range(8)]
    seen = set(E); q = list(E)
    while q:
        v = q.pop(); va = np.array(v, dtype=np.int64)
        for i in range(8):
            c = int(va @ CA[:, i]); w = list(v); w[i] -= c; w = tuple(w)
            if w not in seen: seen.add(w); q.append(w)
    return np.array(sorted(seen), dtype=np.int64)

R = build_roots(); NR = len(R); assert NR == 240
ENC = np.array([13 ** k for k in range(8)], dtype=np.int64)
RK = (R + 6) @ ENC; ORDK = np.argsort(RK); RKS = RK[ORDK]
def vidx(V):
    k = (np.asarray(V, dtype=np.int64) + 6) @ ENC
    p = np.searchsorted(RKS, k); assert np.all(RKS[p] == k)
    return ORDK[p]
ID = np.arange(NR, dtype=U8)
SIMPLE = vidx(np.eye(8, dtype=np.int64))
NEG = vidx(-R).astype(U8)
POS = [i for i in range(NR) if i < NEG[i]]
LINE = np.minimum(np.arange(NR), NEG.astype(np.int64))
LINEIDX = {p: j for j, p in enumerate(POS)}
L120 = np.array([LINEIDX[int(LINE[i])] for i in range(NR)])        # root -> line index 0..119
def refl_perm(b):
    beta = R[b]; return vidx(R - np.outer(R @ CA @ beta, beta)).astype(U8)
REFL = np.array([refl_perm(b) for b in range(NR)])
REFL_POS = REFL[POS]
SPERM = REFL[SIMPLE]
for b in range(NR): assert (REFL[b][REFL[b]] == ID).all() and (REFL[b] == REFL[NEG[b]]).all()

def mul(g, h): return h[g]                       # group product g*h (row action v -> v g h)
def inv(g):
    r = np.empty_like(g); r[g] = ID; return r
def cj(a, b): return inv(a)[b[a]]                # a b a^-1
def mat(g): return R[g[SIMPLE]]                  # root-coordinate matrix (rows: images of the simple roots)
def from_mat(M): return vidx(R @ np.asarray(M, dtype=np.int64)).astype(U8)
def isid(g): return bool((g == ID).all())
def r2w(M):     # root-coordinate matrix -> weight-coordinate matrix C^-1 M C (the AX-1 model)
    Cf = flint.fmpq_mat(CART); X = Cf.inv() * flint.fmpq_mat([[int(x) for x in row] for row in M]) * Cf
    assert all(X[i, j].q == 1 for i in range(8) for j in range(8))
    return [[int(X[i, j].p) for j in range(8)] for i in range(8)]
def w2r(M):
    Cf = flint.fmpq_mat(CART); X = Cf * flint.fmpq_mat(M) * Cf.inv()
    assert all(X[i, j].q == 1 for i in range(8) for j in range(8))
    return np.array([[int(X[i, j].p) for j in range(8)] for i in range(8)], dtype=np.int64)
# sanity: simple reflections in weight coordinates are the AX-1 generators s_i = I with row i replaced by e_i - C_i
for i in range(8):
    Mw = r2w(mat(SPERM[i])); Ex = [[int(a == b) for b in range(8)] for a in range(8)]; Ex[i] = [Ex[i][j] - CART[i][j] for j in range(8)]
    assert Mw == Ex

def key30(g):
    out_ = []; y = g.copy()
    for k in range(30): out_.append(int((y == ID).sum())); y = g[y]
    return tuple(out_)
def key30_batch(G):
    B = G.shape[0]; o = np.empty((B, 30), dtype=np.int16); Y = G.copy()
    for k in range(30):
        o[:, k] = (Y == ID).sum(axis=1); Y = np.take_along_axis(G, Y, axis=1)
    return o
def order(g):
    y = g.copy(); k = 1
    while not isid(y): y = g[y]; k += 1
    return k
def par_mask(g):   # roots orthogonal to Fix(g) = roots of the parabolic closure W_g (Carter / DL24 Lemma 2)
    o = order(g); S = np.zeros((NR, 8), dtype=np.int64); y = ID.copy()
    for k in range(o): S += R[y]; y = g[y]
    return ~np.any((R @ CA @ S.T) != 0, axis=1)
def greedy_reduced(g):
    fac = []; x = g.copy()
    while not isid(x):
        b = int(np.flatnonzero(par_mask(x))[0]); b = min(b, int(NEG[b]))
        fac.append(b); x = x[REFL[b]]               # x <- r_b x
    y = ID.copy()
    for b in fac: y = mul(y, REFL[b])
    assert (y == g).all()
    return fac
REFL_L = np.array([L120[REFL_POS[j][POS]] for j in range(120)])     # reflection j acting on the 120 lines
def line_perm(g): return L120[g[POS]]
def line_orbits(gens, extra_lines):
    """orbit labels (min line index) on the 120 lines of <gens (perms on roots), reflections in extra_lines>"""
    P = [line_perm(g) for g in gens] + [REFL_L[j] for j in extra_lines]
    P += [np.argsort(p) for p in P[:len(gens)]]
    lab = np.arange(120)
    while True:
        old = lab.copy()
        for p in P: lab = np.minimum(lab, lab[p])
        lab = lab[lab]
        if (lab == old).all(): return lab
def is_pqc(g):
    fac = greedy_reduced(g)
    P = set(int(L120[b]) for b in np.flatnonzero(par_mask(g)))
    if not fac: return True, 0
    lab = None
    # closure of the factor lines under the factor reflections
    S = set(int(L120[b]) for b in fac); fr = [REFL_L[int(L120[b])] for b in fac]; front = list(S)
    while front:
        nf = []
        for s in front:
            for p in fr:
                t = int(p[s])
                if t not in S: S.add(t); nf.append(t)
        front = nf
    assert S <= P
    return S == P, len(fac)

# =============================================================================== GAP helpers
GAP_HEAD = r'''
SetPrintFormattingStatus("*stdout*", false);
Reset(GlobalMersenneTwister, 20261222);; Reset(GlobalRandomSource, 20261222);;
C := [[2,0,-1,0,0,0,0,0],[0,2,0,-1,0,0,0,0],[-1,0,2,-1,0,0,0,0],[0,-1,-1,2,-1,0,0,0],[0,0,0,-1,2,-1,0,0],
      [0,0,0,0,-1,2,-1,0],[0,0,0,0,0,-1,2,-1],[0,0,0,0,0,0,-1,2]];
I8 := IdentityMat(8);
W := Group(List([1..8], function(i) local M; M := List(I8, ShallowCopy); M[i] := I8[i] - C[i]; return M; end));
roots := Orbit(W, C[1], OnRight);
hom := ActionHomomorphism(W, roots, OnRight); P := Image(hom);
key30 := p -> List([1..30], k -> 240 - NrMovedPoints(p^k));
'''
def gap_start(code, tag):
    fd, path = tempfile.mkstemp(prefix='ay3-%s-' % tag, suffix='.g')
    with os.fdopen(fd, 'w') as f: f.write(GAP_HEAD + code + '\nPrint("END\\n");\nQUIT;\n')
    p = subprocess.Popen([GAP, '-q', '--quitonbreak', '-o', '8g', path], stdin=subprocess.DEVNULL,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return (p, path, tag)
def gap_finish(job):
    p, path, tag = job
    o, e = p.communicate(); os.unlink(path)
    lines = o.split('\n')
    if p.returncode != 0 or 'END' not in lines:
        sys.stderr.write(e[-3000:] + o[-3000:]); raise SystemExit('GAP job %s failed' % tag)
    log('GAP job', tag, 'done')
    return lines
def run_gap(code, tag): return gap_finish(gap_start(code, tag))

GAP_CLASSES = r'''
cc := ConjugacyClasses(P);
for c in cc do
  p := Representative(c); m := PreImagesRepresentative(hom, p);
  Print("CL ", Size(c), " ", Order(p), " ", RankMat(m - I8), " ", CoefficientsOfUnivariatePolynomial(CharacteristicPolynomial(m)), " ", key30(p), "\n");
  Print("REP ", key30(p), " ", m, "\n");
od;
# Question 4: reductions modulo a prime above 5 (residue field GF(25), zeta8 -> Z(25)^3)
red25 := function(x)
  local cs, z, k, r;
  cs := CoeffsCyc(x, 8); z := Z(25)^3; r := 0 * Z(5);
  for k in [1..8] do r := r + (NumeratorRat(cs[k]) * Z(5)^0 / (DenominatorRat(cs[k]) * Z(5)^0)) * z^(k-1); od;
  return r;
end;
gensE := Concatenation(GeneratorsOfGroup(W), [E(8) * I8]);
ME := GModuleByMats(List(gensE, M -> List(M, row -> List(row, red25))), GF(25));
Print("Q4 e: W(E8).mu8 reflection lattice mod (prime above 5), dim 8 over GF(25): absolutely irreducible ", MTX.IsAbsolutelyIrreducible(ME), "\n");
refl := function(a) return IdentityMat(4) - (2/(a*ComplexConjugate(a))) * TransposedMat([ComplexConjugate(a)]) * [a]; end;
rootsD := [[1,0,0,0],[1,-1,0,0],[0,1,-1,0],[0,0,1,-1],[0,0,1,E(4)],[1,1,1,1]];
gensD := Concatenation(List(rootsD, refl), [E(8) * IdentityMat(4)]);
Print("Q4 d: |G31.mu8| = ", Size(Group(gensD)), "\n");
MD := GModuleByMats(List(gensD, M -> List(M, row -> List(row, red25))), GF(25));
Print("Q4 d: G31.mu8 lattice Z[zeta8,1/2]^4 mod (prime above 5), dim 4 over GF(25): absolutely irreducible ", MTX.IsAbsolutelyIrreducible(MD), "\n");
Print("Q4 orders: |W(E8)| = ", Size(W), " = ", Collected(Factors(Size(W))), " ; |G31.mu8| = ", Collected(Factors(Size(Group(gensD)))), "\n");
'''
GAP_CENT = r'''
for M in LM do
  CZ := Centralizer(P, Permutation(M, roots, OnRight));
  Print("CENT ", Size(CZ), " ", Set(List(AsList(CZ), p -> PreImagesRepresentative(hom, p))), "\n");
od;
'''
# ---- AX-1 cocycle model and certificate code (research/experiments/ax1-q2-certificates.py, lines 75-81 and 328-463, verbatim)
GAP_CERTLIB = r'''
spectrum := function(g, u)   # sorted exponents j/o (with multiplicity) of the eigenvalues e^{2 pi i j/o} of g
  local o, I, res, j;
  o := Order(g); I := IdentityMat(u); res := [];
  for j in [0..o-1] do Append(res, ListWithIdenticalEntries(u - RankMat(g - E(o)^j * I), j/o)); od;
  return res;
end;
agesp := function(sp, a) return Sum(sp, q -> (a * q) - Int(a * q)); end;
applyword := function(g, w, n, V)
  # pull back the cocycles (rows of V, stacked u_1..u_r) along the positive braid word w:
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
RQ := PolynomialRing(CF(8), 1);; XQ := IndeterminatesOfPolynomialRing(RQ)[1];;
galpol := function(f, a) return Value(UnivariatePolynomial(CF(8), List(CoefficientsOfUnivariatePolynomial(f), c -> GaloisCyc(c, a))), XQ); end;
iscyclo := function(q)
  local d, k;
  d := Degree(q); q := q / LeadingCoefficient(q);
  for k in Filtered([1..Maximum(6, 2*d*d+2)], k -> Phi(k) = d) do
    if CoefficientsOfUnivariatePolynomial(CyclotomicPolynomial(Rationals, k)) = CoefficientsOfUnivariatePolynomial(q) then return true; fi;
  od;
  return false;
end;
isroufac := function(f)   # f irreducible over Q(zeta8): its roots are all roots of unity or none
  local nf, cs;
  nf := Product(PrimeResidues(8), a -> galpol(f, a));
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
sqrt2coords := function(t)   # t in Q(sqrt2): [a, b] with t = a + b sqrt2 (sigma = GaloisCyc(., 3) maps sqrt2 -> -sqrt2)
  local a, b;
  a := (t + GaloisCyc(t, 3)) / 2; b := (t - GaloisCyc(t, 3)) / (2 * Sqrt(2));
  if not (a in Rationals and b in Rationals) then return fail; fi;
  return [a, b];
end;
printtuple := function(name, idx, tup)
  local g, k, s;
  if Length(tup[1]) = 8 then
    Print("TUPLE ", name, " ", idx, " [scalar exponent s of zeta8, integer matrix w] per entry (entry = zeta8^s * w): ");
    Print(List(tup, function(g) local s; s := First([0..3], s -> ForAll(Flat(E(8)^-s * g), IsInt)); return [s, E(8)^-s * g]; end), "\n");
  else
    Print("TUPLE ", name, " ", idx, " matrices over Q(zeta8): ", tup, "\n");
  fi;
end;

certify := function(name, tup0, u, idx, ex, maxcand)
  # invariants; stabilizer braids gamma = T_A^{o_A} T_B^{o_B} (block full twists), first candidate with sigma(P0) <> P0
  local hp, r, I, ivs, pairs, c, w, res, A, cp, fac, P0, kr, Rp, NR, nroot, found, ntried, att, tup, rs, mv, hodge, tau, sp, oA, oB;
  r := Length(tup0); I := IdentityMat(u); rs := RandomSource(IsMersenneTwister, 9000 + idx);
  tup := tup0; found := 0;
  for att in [0..6] do
    if att > 0 then
      mv := List([1..40], k -> Random(rs, [1..r-1]));
      tup := applyword(tup, mv, u, [])[1];
      if Product(tup) <> I then Error("braid move"); fi;
    fi;
    hp := H1par(tup, u);
    if Length(hp[3]) <> 6 then Error("dim H1par"); fi;
    hodge := Set(PrimeResidues(ex), a -> [-u + Sum(tup, g -> agesp(spectrum(g, u), a)), 6 - (-u + Sum(tup, g -> agesp(spectrum(g, u), a)))]);
    Print("H1PAR ", name, " tuple ", idx, " braid-move ", att, " dim Z^1_par = ", hp[1], " dim B^1 = ", hp[2],
          " dim H^1_par = ", Length(hp[3]), " ; CW Hodge numbers (h10,h01) of U^a over all a in (Z/", ex, ")^x: ", hodge, "\n");
    if hodge <> [[3, 3]] then Error("Hodge numbers"); fi;
    ivs := Filtered(Concatenation(List([1..r-1], i -> List([i+1..Minimum(r, i+7)], j -> [i, j]))),
                    a -> RankMat(Product(tup{[a[1]..a[2]]}) - I) < u);
    pairs := Filtered(Cartesian(ivs, ivs), p -> p[1][1] < p[2][1] and p[2][1] <= p[1][2] and p[1][2] < p[2][2]);
    ntried := 0;
    for c in pairs do
      if found >= 1 or ntried >= maxcand then break; fi;
      ntried := ntried + 1;
      oA := Order(Product(tup{[c[1][1]..c[1][2]]})); oB := Order(Product(tup{[c[2][1]..c[2][2]]}));
      w := Concatenation(stabtwist(tup, c[1][1], c[1][2]), stabtwist(tup, c[2][1], c[2][2]));
      res := applyword(tup, w, u, hp[3]);
      if res[1] <> tup then Error("braid does not fix tuple"); fi;
      A := monmat(hp, res[2], u);
      cp := Value(CharacteristicPolynomial(A), XQ);
      fac := Factors(RQ, cp);
      P0 := Product(Filtered(fac, f -> not isroufac(f)), One(RQ));
      if Degree(P0) = 0 or galpol(P0, 3) = P0 then continue; fi;
      found := found + 1;
      nroot := Degree(cp) - Degree(P0);
      kr := KroneckerProduct(comp(galpol(P0, 3)), comp(P0)^-1);
      Rp := Value(CharacteristicPolynomial(kr), XQ);
      NR := Product(PrimeResidues(8), a -> galpol(Rp, a));
      Print("MON ", name, " tuple ", idx, " braid-move ", att, " gamma = T_", c[1], "^", oA, " T_", c[2], "^", oB,
            " (braid word length ", Length(w), ", fixes the tuple: true) ; root-of-unity eigenvalues ", nroot,
            " ; deg P0 = ", Degree(P0), " ; P0 = ", P0, " ; sigma(P0) = ", galpol(P0, 3), " ; P0 = sigma(P0): false\n");
      if Degree(P0) = 2 then
        tau := -CoefficientsOfUnivariatePolynomial(P0)[2];
        if CoefficientsOfUnivariatePolynomial(P0)[1] = 1 and tau = ComplexConjugate(tau) then
          sp := sqrt2coords(tau);
          Print("B1DATA ", name, " ", idx, " ; ", sp, "\n");
        fi;
      fi;
      Print("NORMRES ", name, " ", idx, " ", att, " ; ", CoefficientsOfUnivariatePolynomial(NR), "\n");
      printtuple(name, idx, tup);
    od;
    Print("MONSUM ", name, " tuple ", idx, " braid-move ", att, " candidate intervals ", Length(ivs), " overlapping pairs ",
          Length(pairs), " tried ", ntried, " ; certificates found: ", found, "\n");
    if found > 0 then break; fi;
  od;
  if found = 0 then Print("NOCERT ", name, " tuple ", idx, "\n"); fi;
end;
'''

def gap_list_parse(s):
    return json.loads(s.replace(' ', ''))

# =============================================================================== canonical forms, BFS, moves
def pack(K):
    K = K.astype(np.uint64); o = np.zeros(K.shape[:-1], dtype=np.uint64)
    for j in range(8): o |= K[..., j] << np.uint64(8 * j)
    return o
class Canon:
    """canonical form of w modulo conjugation by the elements of cent (key = images of the simple roots, packed)"""
    def __init__(self, cent):
        self.c = cent; self.ci = np.array([inv(c) for c in cent]); self.n = len(cent)
        self.cs = self.c[:, SIMPLE]; self.rows = np.arange(self.n)[None, :, None]
    def keys(self, Ws, chunk=None):
        B = Ws.shape[0]; ch = max(1, 2000000 // (self.n * 8)) if chunk is None else chunk
        ks = np.empty(B, dtype=np.uint64); st = np.empty(B, dtype=np.int64)
        for a in range(0, B, ch):
            Wg = Ws[a:a + ch][:, self.cs]                     # (b, n, 8)
            Kc = self.ci[self.rows, Wg]                       # (b, n, 8): c^-1 w c on the simple roots
            P = pack(Kc); m = P.min(axis=1)
            ks[a:a + ch] = m; st[a:a + ch] = (P == m[:, None]).sum(axis=1)
        return ks, st
def eff_cent(cent):   # one of each {c, -c}  (-1 is central and acts trivially by conjugation)
    seen = set(); o = []
    for c in cent:
        if c.tobytes() in seen or c[NEG].tobytes() in seen: continue
        seen.add(c.tobytes()); o.append(c)
    return np.array(o, dtype=U8)

def all_conj(Ws, kind, u0):
    """targets of the moves for all 120 reflections r (rows of Ws are W-parts w of the first special; u0 anchored):
       'm' (sigma_2^-2): r w r ;  'p' (sigma_2^2): (u0 r)^-1 w (u0 r) ;  'q' (sigma_2^-1 sigma_1^2 sigma_2^-1): (rwr) w (rwr)^-1"""
    B = Ws.shape[0]; o = np.empty((B, 120, NR), dtype=U8); ar = np.arange(B)[:, None]
    for j, r in enumerate(REFL_POS):
        if kind == 'm':
            o[:, j, :] = r[Ws[:, r]]
        elif kind == 'p':
            g = r[u0]; gi = inv(g); o[:, j, :] = g[Ws[:, gi]]
        else:
            g = r[Ws[:, r]]; gi = np.empty_like(g); gi[ar, g] = ID[None, :]
            o[:, j, :] = np.take_along_axis(gi, np.take_along_axis(Ws, g, axis=1), axis=1)
    return o

def bfs_orbits(w0, CN, chunk=1500):
    k0, s0 = CN.keys(w0[None, :])
    keys = [k0]; reps = [w0[None, :]]; stabs = [s0]
    known = k0.copy(); frontier = w0[None, :]
    while len(frontier):
        nk, nr, ns = [], [], []
        for a in range(0, len(frontier), chunk):
            F = frontier[a:a + chunk]
            NB = all_conj(F, 'm', None).reshape(-1, NR)
            ks, sts = CN.keys(NB)
            u, first = np.unique(ks, return_index=True)
            m = ~np.isin(u, known, assume_unique=True)
            if m.any():
                nk.append(u[m]); nr.append(NB[first[m]]); ns.append(sts[first[m]])
                known = np.union1d(known, u[m])
        if nk:
            K = np.concatenate(nk); Rr = np.concatenate(nr); S = np.concatenate(ns)
            u, first = np.unique(K, return_index=True)
            keys.append(u); reps.append(Rr[first]); stabs.append(S[first]); frontier = Rr[first]
        else:
            frontier = frontier[:0]
    keys = np.concatenate(keys); reps = np.concatenate(reps); stabs = np.concatenate(stabs)
    o = np.argsort(keys)
    return keys[o], reps[o], stabs[o]

# ---- small-tuple braid machinery (entries (s mod 8, perm, tag, conjugator)); used for move verification and tuples
def br(tup, i, e):
    t = list(tup); a, b = t[i], t[i + 1]
    if e == 1:
        nb = (b[0], cj(a[1], b[1]), b[2], None if b[3] is None else mul(a[1], b[3]))
        t[i], t[i + 1] = nb, a
    else:
        bi = inv(b[1]); na = (a[0], cj(bi, a[1]), a[2], None if a[3] is None else mul(bi, a[3]))
        t[i], t[i + 1] = b, na
    return t
def brword(tup, word):
    for (i, e) in word: tup = br(tup, i, e)
    return tup
MOVEWORDS = {'m': [(1, -1), (1, -1)], 'p': [(1, 1), (1, 1)], 'q': [(1, -1), (0, 1), (0, 1), (1, -1)]}

def lines_closure_all(tup):
    """True iff the reflections of tup, closed under conjugation by all entries, give all 120 lines (then W <= <tup>)"""
    gens = [line_perm(e[1]) for e in tup]
    S = set()
    for e in tup:
        if e[0] % 8 == 0 and order(e[1]) == 2 and int((e[1] == ID).sum()) == 126:    # a reflection entry
            S.add(int(L120[int(np.flatnonzero(par_mask(e[1]))[0])]))
    front = list(S)
    while front:
        nf = []
        for s in front:
            for p in gens:
                t = int(p[s])
                if t not in S: S.add(t); nf.append(t)
        front = nf
    return len(S) == 120

# =============================================================================== main
def main():
    out('AY-3: Hurwitz components of the Q(sqrt-2) descent class (e) W(E8).mu8 of rStation 115 Thm 3 (all 11 Table-1')
    out('configurations) and Theorem A certificates.  All values exact (COMPUTED); see research/notes/ay3-e-we8mu8-components.md.')
    out()
    # ------------------------------------------------------------------ P0 classes
    L = run_gap(GAP_CLASSES, 'classes')
    cls = []; reps = {}; q4 = []
    for l in L:
        if l.startswith('CL '):
            a = l[3:].split(' ', 3); rest = a[3]; i = rest.index(']') + 1
            cp = tuple(int(x) for x in rest[1:i - 1].replace(' ', '').split(','))
            k = tuple(gap_list_parse(rest[i:].strip()))
            cls.append(dict(size=int(a[0]), order=int(a[1]), ell=int(a[2]), cp=cp, key=k))
        elif l.startswith('REP '):
            s = l[4:]; i = s.index(']') + 1
            reps[tuple(gap_list_parse(s[:i]))] = from_mat(w2r(gap_list_parse(s[i:])))
        elif l.startswith('Q4 '): q4.append(l)
    cls.sort(key=lambda d: (d['ell'], d['order'], d['size'], d['cp'], d['key']))
    assert len(cls) == 112 and len({d['key'] for d in cls}) == 112 and sum(d['size'] for d in cls) == 696729600
    KEY = {d['key']: d for d in cls}
    for d in cls:
        g = reps[d['key']]; assert key30(g) == d['key'] and order(g) == d['order']
        q, l = is_pqc(g); assert l == d['ell']; d['pqc'] = q
    out('=' * 110); out('P0  W(E8): 240 roots, 112 conjugacy classes'); out('=' * 110)
    out('  the key (fixed-root counts of w^k, k = 1..30) separates the 112 classes: True ; class sizes sum to |W(E8)| = 696729600')
    npq = sum(d['pqc'] for d in cls); ne = [d for d in cls if d['ell'] == 8]
    out('  parabolic quasi-Coxeter classes (deterministic reduced factorization generates W_g; exact by DL24 Prop. 6): %d of 112' % npq)
    out('  elliptic classes (no eigenvalue 1): %d ; quasi-Coxeter among them (size, order): %s'
        % (len(ne), [(d['size'], d['order']) for d in ne if d['pqc']]))
    assert npq == 67 and len(ne) == 30 and sum(d['pqc'] for d in ne) == 9
    # ------------------------------------------------------------------ P1 configurations
    X_ = flint.fmpz_poly([0, 1])
    def cyc(n): return flint.fmpz_poly.cyclotomic(n)
    def cpt(p): return tuple(int(c) for c in p.coeffs())
    CPS = {'C8': cpt(cyc(8) ** 2), 'A': cpt(cyc(1) * cyc(2) * cyc(4) * cyc(8)),
           'B': cpt(cyc(1) * cyc(2) * cyc(8) * cyc(3)), 'Bp': cpt(cyc(1) * cyc(2) * cyc(8) * cyc(6)),
           '2A1': cpt(cyc(1) ** 6 * cyc(2) ** 2), 'A2': cpt(cyc(1) ** 6 * cyc(3))}
    def cl(cpname, size):
        r = [d for d in cls if d['cp'] == CPS[cpname] and d['size'] == size]; assert len(r) == 1; return r[0]
    C8 = [d for d in cls if d['cp'] == CPS['C8']]; assert len(C8) == 1; C8 = C8[0]
    WA1, WA2 = cl('A', 10886400), cl('A', 43545600); WB, WBp = cl('B', 14515200), cl('Bp', 14515200)
    K2A1, KA2 = cl('2A1', 3780), cl('A2', 2240)
    def spectrum(d, s):   # exponents of zeta8^s * w, from the cyclotomic factorization of the characteristic polynomial
        f = flint.fmpz_poly(list(d['cp'])); ex = []
        for n in range(1, 31):
            while True:
                q, r = divmod(f, cyc(n))
                if r != 0 or f.degree() < cyc(n).degree(): break
                f = q; ex += [flint.fmpq(k, n) for k in range(n) if np.gcd(k, n) == 1]
        assert f.degree() == 0
        o = []
        for e in ex:
            t = e + flint.fmpq(s, 8); t = t - flint.fmpq(t.p // t.q)
            o.append(t)
        o.sort(key=lambda t: (t.p * 10000 // t.q, t.p, t.q))
        return o
    def fsp(sp):
        c = Counter(sp); ks = sorted(c, key=lambda t: (t.p * 10000 // t.q, t.p, t.q))
        return '(' + ','.join(str(k) + ('_%d' % c[k] if c[k] > 1 else '') for k in ks) + ')'
    S2 = '(0_2,1/4_2,1/2_2,3/4_2)'
    CONFIGS = [  # name, specials [(W-class, s)], number of reflections, expected Table-1 spectra
        ('(e)(I)', [(C8, 1), (C8, 3)], 10, [S2, S2]),
        ('(e)(II)+3780', [(C8, 1), (C8, 3), (K2A1, 0)], 8, [S2, S2, '(0_6,1/2_2)']),
        ('(e)(II)+2240', [(C8, 1), (C8, 3), (KA2, 0)], 8, [S2, S2, '(0_6,1/3,2/3)']),
        ('(e)(III) L1+10886400(s=3)', [(C8, 1), (WA1, 3)], 9, [S2, '(0,1/8,1/4,3/8,1/2,5/8,3/4,7/8)']),
        ('(e)(III) L1+43545600(s=3)', [(C8, 1), (WA2, 3)], 9, [S2, '(0,1/8,1/4,3/8,1/2,5/8,3/4,7/8)']),
        ('(e)(III) L1+14515200(s=3;1/24)', [(C8, 1), (WB, 3)], 9, [S2, '(0,1/24,1/4,3/8,1/2,17/24,3/4,7/8)']),
        ('(e)(III) L1+14515200(s=3;5/24)', [(C8, 1), (WBp, 3)], 9, [S2, '(0,5/24,1/4,3/8,1/2,13/24,3/4,7/8)']),
        ('(e)(III) L2+10886400(s=1)', [(C8, 3), (WA1, 1)], 9, [S2, '(0,1/8,1/4,3/8,1/2,5/8,3/4,7/8)']),
        ('(e)(III) L2+43545600(s=1)', [(C8, 3), (WA2, 1)], 9, [S2, '(0,1/8,1/4,3/8,1/2,5/8,3/4,7/8)']),
        ('(e)(III) L2+14515200(s=1;11/24)', [(C8, 3), (WB, 1)], 9, [S2, '(0,1/8,1/4,11/24,1/2,5/8,3/4,19/24)']),
        ('(e)(III) L2+14515200(s=1;7/24)', [(C8, 3), (WBp, 1)], 9, [S2, '(0,1/8,1/4,7/24,1/2,5/8,3/4,23/24)']),
    ]
    out(); out('=' * 110); out('P1  the 11 configurations of rStation 115 Table 1 for (e)'); out('=' * 110)
    for name, sp, nref, exp in CONFIGS:
        got = [fsp(spectrum(d, s)) for d, s in sp]
        rk = sum(8 - sum(1 for t in spectrum(d, s) if t == 0) for d, s in sp) + nref
        assert got == exp and rk == 22 and sum(s for _, s in sp) % 4 == 0
        out('  %-34s specials %s ; W-class sizes %s ; reflections %d ; rank sum 22 ; spectra agree with Table 1: True'
            % (name, ['s=%d %s' % (s, g) for (d, s), g in zip(sp, got)], [d['size'] for d, s in sp], nref))
    out('  C8 = W-class of (x^4+1)^2: size %d, order %d, pqC %s ; |C_W| = %d' % (C8['size'], C8['order'], C8['pqc'], 696729600 // C8['size']))
    # ------------------------------------------------------------------ anchors and centralizers
    def find_in_class(key, seed):
        rng = random.Random(seed); n = 0
        while True:
            n += 1; g = ID.copy()
            for j in range(rng.randrange(1, 31)): g = mul(g, REFL_POS[rng.randrange(120)])
            if key30(g) == key: return g
    PROBS = [('I', C8, 10, ['(e)(I)']),
             ('III-A', WA1, 9, ['(e)(III) L1+10886400(s=3)', '(e)(III) L2+10886400(s=1)']),
             ('III-B', WA2, 9, ['(e)(III) L1+43545600(s=3)', '(e)(III) L2+43545600(s=1)']),
             ('III-C', WB, 9, ['(e)(III) L1+14515200(s=3;1/24)', '(e)(III) L2+14515200(s=1;11/24)']),
             ('III-D', WBp, 9, ['(e)(III) L1+14515200(s=3;5/24)', '(e)(III) L2+14515200(s=1;7/24)'])]
    anchors = [find_in_class(d['key'], 101 + i) for i, (nm, d, m, cf) in enumerate(PROBS)]
    LM = [r2w(mat(u)) for u in anchors]
    Lc = run_gap('LM := ' + str(LM) + ';\n' + GAP_CENT, 'cent')
    cents = []
    for l in Lc:
        if l.startswith('CENT '):
            n, rest = l[5:].split(' ', 1); Ms = gap_list_parse(rest); assert len(Ms) == int(n)
            cents.append(np.array([from_mat(w2r(M)) for M in Ms]))
    assert len(cents) == 5
    for u, c, (nm, d, m, cf) in zip(anchors, cents, PROBS):
        assert len(c) == 696729600 // d['size']
        for g in c: assert (cj(g, u) == u).all()
    w8 = find_in_class(C8['key'], 99)
    # Lemma 3.1(c) of the note, asserted on samples: a pair (p, p) passes an entry unchanged, and the full twist of
    # (g, p, p) is (g, g p g^-1, g p g^-1)
    rv = random.Random(3)
    for t_ in range(8):
        g = cj(REFL_POS[rv.randrange(120)], w8) if t_ % 2 else REFL_POS[rv.randrange(120)]
        p = REFL_POS[rv.randrange(120)]
        t3 = [(1, g, 'L', None), (0, p, None, None), (0, p, None, None)]
        a = brword(t3, [(0, -1), (1, -1)]); assert [(e[0], e[1].tobytes()) for e in a] == [(0, p.tobytes()), (0, p.tobytes()), (1, g.tobytes())]
        a = brword(t3, [(0, 1), (1, 1)] * 3); q_ = cj(g, p)
        assert [(e[0], e[1].tobytes()) for e in a] == [(1, g.tobytes()), (0, q_.tobytes()), (0, q_.tobytes())]
    # ------------------------------------------------------------------ P4a representative tuples (built first; GAP certificates run in background)
    def xof(w, u):   # x = (product of the two specials)^-1 = -(w u)^-1 for s1 + s2 = 4
        return NEG[inv(mul(w, u))]
    def good_pair(w, u):
        x = xof(w, u); d = KEY[key30(x)]
        if not d['pqc']: return False
        ex = [LINEIDX[int(LINE[b])] for b in np.flatnonzero(par_mask(x))]
        return bool((line_orbits([w, u], ex) == 0).all())
    def scramble(tup, seed, n=40):
        rng = random.Random(seed)
        for k in range(n): tup = br(tup, rng.randrange(len(tup) - 1), 1)
        return tup
    def check_tuple(tup, sp, nref):
        y = (0, ID.copy())
        for e in tup: y = ((y[0] + e[0]) % 8, mul(y[1], e[1]))
        prod1 = (y[0] % 8 == 0 and isid(y[1])) or (y[0] % 8 == 4 and (y[1] == NEG).all())
        got = Counter()
        for e in tup:
            s = e[0] % 8; g = e[1]
            if s >= 4: s -= 4; g = NEG[g]
            got[(s, key30(g))] += 1
        exp = Counter([(s, d['key']) for d, s in sp]); exp[(0, cls[1]['key'])] += nref
        return prod1 and got == exp and lines_closure_all(tup) and any(e[0] % 2 == 1 for e in tup)
    assert cls[1]['size'] == 120
    rep_tuples = {}
    rng = random.Random(7)
    for (nm, d, m, cfs), u in zip(PROBS, anchors):
        # a good pair (w, u): w a conjugate of w8 by seeded random reflections
        while True:
            g = ID.copy()
            for j in range(rng.randrange(1, 40)): g = mul(g, REFL_POS[rng.randrange(120)])
            w = cj(g, w8)
            if good_pair(w, u): break
        x = xof(w, u); f0 = greedy_reduced(x); k = (m - len(f0)) // 2; p0 = POS[0]
        for ci, cf in enumerate(cfs):
            sp = [c for c in CONFIGS if c[0] == cf][0]
            s1, s2 = sp[1][0][1], sp[1][1][1]
            tup = [(s1, w, 'L', None), (s2, u, 'M', None)] + [(0, REFL[b], None, None) for b in f0] + [(0, REFL[p0], None, None)] * (2 * k)
            tup = scramble(tup, 1000 + 10 * len(rep_tuples))
            assert check_tuple(tup, sp[1], sp[2])
            rep_tuples[cf] = [tup]
            if nm == 'I':   # a second, independent representative for (e)(I)
                t2 = scramble(tup, 5555); assert check_tuple(t2, sp[1], sp[2]); rep_tuples[cf].append(t2)
    # (II) witnesses: (zeta8 w, zeta8^3 u0, c, reduced factorization of x_c) with x_c elliptic quasi-Coxeter
    u0 = anchors[0]
    II_w = {}
    for (cname, kd) in (('(e)(II)+3780', K2A1), ('(e)(II)+2240', KA2)):
        sp = [c for c in CONFIGS if c[0] == cname][0]
        cfound = []
        rng2 = random.Random(11 if kd is K2A1 else 12)
        while len(cfound) < 2:
            while True:
                g = ID.copy()
                for j in range(rng2.randrange(1, 40)): g = mul(g, REFL_POS[rng2.randrange(120)])
                w = cj(g, w8) if not cfound else II_w[cname]
                if good_pair(w, u0): break
            c = find_in_class(kd['key'], rng2.randrange(10 ** 6))
            xc = NEG[inv(mul(mul(w, u0), c))]
            dx = KEY[key30(xc)]
            if not (dx['ell'] == 8 and dx['pqc']): continue
            f = greedy_reduced(xc)
            tup = [(1, w, 'L', None), (3, u0, 'M', None), (0, c, 'C', None)] + [(0, REFL[b], None, None) for b in f]
            if not cfound: II_w[cname] = w
            tup = scramble(tup, 2000 + len(cfound) + (0 if kd is K2A1 else 10))
            assert check_tuple(tup, sp[1], sp[2])
            cfound.append(tup)
        rep_tuples[cname] = cfound
    # launch GAP certificate jobs (two processes)
    def gap_tuple(tup):
        o = []
        for e in tup:
            s = e[0] % 8; g = e[1]
            if s >= 4: s -= 4; g = NEG[g]
            o.append([s, r2w(mat(g))])
        return o
    order_cf = [c[0] for c in CONFIGS]
    GN = {cf: 'cfg%02d' % (i + 1) for i, cf in enumerate(order_cf)}
    jobs_in = [[], []]; idx = 0
    for ci, cf in enumerate(order_cf):
        for j, tup in enumerate(rep_tuples[cf]):
            idx += 1; jobs_in[idx % 2].append((cf, 100 * (ci + 1) + j + 1, gap_tuple(tup)))
    certjobs = []
    for jj, lst in enumerate(jobs_in):
        code = GAP_CERTLIB
        for cf, ix, gt in lst:
            code += 'TT := %s;;\ntup := List(TT, e -> E(8)^e[1] * e[2]);;\nPrint("WIT %s ", %d, " product 1: ", Product(tup) = IdentityMat(8), "\\n");\ncertify("%s", tup, 8, %d, 24, 300);\n' % (
                json.dumps(gt), GN[cf], ix, GN[cf], ix)
        certjobs.append(gap_start(code, 'cert%d' % jj))
    log('certificate jobs started', [len(l) for l in jobs_in])
    # ------------------------------------------------------------------ P2 pair graphs
    out(); out('=' * 110); out('P2  pair graphs for (e)(I) and (e)(III): one Hurwitz component per configuration?'); out('=' * 110)
    results = {}
    for (nm, d, m, cfs), u, cent in zip(PROBS, anchors, cents):
        res = solve(nm, d, m, u, cent, KEY)
        results[nm] = res
        out('  [%s] configurations %s' % (nm, cfs))
        for line in res['lines']: out('    ' + line)
    # ------------------------------------------------------------------ P3 (II) single-pair analysis
    out(); out('=' * 110); out('P3  (e)(II): the triples (P0, c) over one anchor pair P0 (Stage 2 only; covering of all components OPEN)'); out('=' * 110)
    st2 = {}
    for (cname, kd) in (('(e)(II)+3780', K2A1), ('(e)(II)+2240', KA2)):
        res2, ok2 = stage2(cname, kd, II_w[cname], u0, KEY, cents[0])
        for line in res2: out('  ' + line)
        st2[cname] = ok2
    # ------------------------------------------------------------------ P4b certificates
    out(); out('=' * 110); out('P4  representative tuples and Theorem A certificates (GAP, AX-1 cocycle code)'); out('=' * 110)
    outs = [gap_finish(j) for j in certjobs]
    allL = outs[0] + outs[1]
    cert = {}; tuples = {}; b1 = {}; wits = []; nocert = []
    for l in allL:
        key = l.split(' ', 1)[0]
        if key == 'WIT': assert l.endswith('product 1: true'); wits.append(l)
        if key == 'H1PAR': assert 'dim H^1_par = 6' in l and l.endswith('[ [ 3, 3 ] ]')
        if key == 'B1DATA':
            head, cf_ = l.split(';', 1); f = head.split(); b1[f[2]] = [flint.fmpq(*[int(t) for t in (x.split('/') + ['1'])[:2]]) for x in cf_.strip()[1:-1].replace(' ', '').split(',')]
        if key == 'NORMRES':
            head, cf_ = l.split(';', 1); f = head.split()
            co = [int(x) for x in cf_.strip()[1:-1].replace(' ', '').split(',')]
            pz = flint.fmpz_poly(co); fac = pz.factor()[1]
            cert[f[2]] = (f[1], pz.degree(), len(fac), sum(1 for g, e in fac if g.is_cyclotomic()), [(g.degree(), e) for g, e in fac])
        if key == 'TUPLE': tuples[l.split()[2]] = l
        if key == 'NOCERT': nocert.append(l)
    def sgn2(p, q):   # sign of p + q sqrt2
        if p >= 0 and q >= 0: return 0 if p == 0 and q == 0 else 1
        if p <= 0 and q <= 0: return -1
        if p > 0: return 1 if p * p > 2 * q * q else -1
        return 1 if 2 * q * q > p * p else -1
    def gt2(a, b): return sgn2(a * a + 2 * b * b - 4, 2 * a * b) > 0
    for l in allL:
        if l.split(' ', 1)[0] in ('WIT', 'MON', 'MONSUM', 'H1PAR'): out('  ' + l)
    out('  configuration names: ' + ' ; '.join('%s = %s' % (GN[cf], cf) for cf in order_cf))
    out(); out('  B2 test (N = prod over (Z/8)^x of the Galois conjugates of R, factored over Z by flint) and B1:')
    assert not nocert, nocert
    summ = Counter()
    for ix in sorted(cert, key=int):
        nmx, deg, nf, nc, degs = cert[ix]
        okb2 = nc == 0 and deg > 0; s1 = 'n/a'
        if ix in b1:
            a, b = b1[ix]; g1, g2 = gt2(a, b), gt2(a, -b)
            def f2(a_, b_): return '%s %s %s*sqrt2' % (a_, '+' if b_ >= 0 else '-', abs(b_))
            s1 = 'tau = %s, sigma(tau) = %s: %s' % (f2(a, b), f2(a, -b), 'holds' if g1 != g2 else 'not applicable (|tau| > 2 and |sigma tau| > 2)' if g1 else 'not applicable (both <= 2)')
        out('    %-36s tuple %5s : deg N = %3d, distinct irreducible factors %d %s, cyclotomic %d -> B2 %s ; B1: %s'
            % (nmx, ix, deg, nf, degs, nc, 'HOLDS' if okb2 else 'inconclusive', s1))
        assert okb2
        summ[nmx] += 1
    out(); out('  Certified tuples (exact, exportable):')
    for ix in sorted(tuples, key=int): out('  ' + tuples[ix])
    assert sorted(cert) == sorted(tuples) and len(cert) == len(wits) == sum(len(v) for v in rep_tuples.values())
    # ------------------------------------------------------------------ P5 Question 4
    out(); out('=' * 110); out('P5  Question 4 inputs (q = 5)'); out('=' * 110)
    for l in q4: out('  ' + l)
    assert all(l.endswith('true') for l in q4 if 'absolutely irreducible' in l)
    # ------------------------------------------------------------------ summary
    out(); out('=' * 110); out('SUMMARY'); out('=' * 110)
    for (nm, d, m, cfs) in PROBS:
        r = results[nm]
        for cf in cfs:
            out('  %-36s Ni(C) is ONE B_%d-orbit (PROVED from the COMPUTED pair graph [%s] + DL24 Prop. 6/8, LR16 Cor. 1.4); certificate (B2) on %d tuple(s): True'
                % (cf, 2 + m, nm, summ[GN[cf]]))
            assert r['components'] == 1
    for cname in ('(e)(II)+3780', '(e)(II)+2240'):
        V2, g2, e2, r2 = st2[cname]
        out('  %-36s component count OPEN; over the anchor pair P0: %d triple classes, %d good (one class) + %d escaped, %d undecided (P3);'
            % (cname, V2, g2, e2, r2))
        out('  %-36s certificate (B2) on the %d witness tuple(s) (pair class P0): True' % ('', summ[GN[cname]]))
    out('ALL ASSERTIONS PASSED')
    log('done')

# =============================================================================== P2 solver
def solve(nm, d, m, u0, cent, KEY):
    lines = []
    ce = eff_cent(cent); CN = Canon(ce)
    w_start = None
    # start: any element of C8 (the class of the first special's W-part)
    rng = random.Random(4242)
    C8key = [k for k, v in KEY.items() if v['cp'] == (1, 0, 0, 0, 2, 0, 0, 0, 1)][0]
    while True:
        g = ID.copy()
        for j in range(rng.randrange(1, 31)): g = mul(g, REFL_POS[rng.randrange(120)])
        if key30(g) == C8key: w_start = g; break
    keys, vreps, stabs = bfs_orbits(w_start, CN)
    V = len(keys); tot = int((len(ce) // stabs).sum())
    log(nm, 'V', V, 'sum', tot)
    assert tot == 3628800
    lines.append('anchor: second special has W-part u0 in the class of size %d (|C_W(u0)| = %d, %d modulo -1); pairs of specials in normal'
                 % (d['size'], len(cent), len(ce)))
    lines.append('position modulo simultaneous conjugation = C_W(u0)-orbits on C8: %d (sum of orbit sizes %d = |C8|: True)' % (V, tot))
    def lookup(ks):
        p = np.searchsorted(keys, ks); assert np.all(keys[p] == ks); return p
    # classification
    ell = np.empty(V, dtype=np.int64); pq = np.empty(V, dtype=bool); tr = np.empty(V, dtype=bool); cid = np.empty(V, dtype=np.int64)
    clist = list(KEY.values()); cidx = {c['key']: i for i, c in enumerate(clist)}
    for a in range(0, V, 20000):
        Wb = vreps[a:a + 20000]; B = len(Wb)
        WU = u0[Wb]; Xb = np.empty_like(WU); Xb[np.arange(B)[:, None], WU] = ID[None, :]; Xb = NEG[Xb]
        K = key30_batch(Xb)
        for i in range(B):
            c = cidx[tuple(int(t) for t in K[i])]; cid[a + i] = c; ell[a + i] = clist[c]['ell']; pq[a + i] = clist[c]['pqc']
        # transitivity of <w, u0> on lines
        lab = np.broadcast_to(np.arange(120), (B, 120)).copy()
        WL = L120[Wb[:, POS]]; WLi = np.empty_like(WL); WLi[np.arange(B)[:, None], WL] = np.arange(120)[None, :]
        UL = line_perm(u0); ULi = np.argsort(UL)
        while True:
            old = lab.copy()
            lab = np.minimum(lab, np.take_along_axis(lab, WL, axis=1)); lab = np.minimum(lab, np.take_along_axis(lab, WLi, axis=1))
            lab = np.minimum(lab, lab[:, UL]); lab = np.minimum(lab, lab[:, ULi])
            lab = np.take_along_axis(lab, lab, axis=1)
            if (lab == old).all(): break
        tr[a:a + B] = (lab == 0).all(axis=1)
    if True:
        par = (m - ell) % 2
        assert (par == 0).all() and (ell <= m - 2).all()
    lines.append('x = (product of the specials)^-1: reflection length distribution %s (block length %d: at least one pair by LR16 Cor. 1.4)'
                 % (sorted(Counter(ell.tolist()).items()), m))
    good = pq & tr
    aug = 0; PX = {}
    def xv(v): return NEG[inv(mul(vreps[v], u0))]
    for v in np.flatnonzero(pq & ~tr):
        ex = [LINEIDX[int(LINE[b])] for b in np.flatnonzero(par_mask(xv(v)))]; PX[int(v)] = ex
        if (line_orbits([vreps[v], u0], ex) == 0).all(): good[v] = True; aug += 1
    lines.append('x pqC: %d ; <w,u0> transitive on the 120 reflections: %d ; good (pqC and <w,u0,W_x> transitive): %d (%d of them need W_x)'
                 % (int(pq.sum()), int(tr.sum()), int(good.sum()), aug))
    # verify the move formulas on sample vertices against explicit braid words
    rngv = random.Random(77)
    for t in range(6):
        v = rngv.randrange(V); j = rngv.randrange(120); r = REFL_POS[j]
        t0 = [(1, vreps[v], 'L', ID.copy()), (3, u0, 'M', ID.copy()), (0, r, None, None), (0, r, None, None)]
        for kind in 'mpq':
            tt = brword(t0, MOVEWORDS[kind]); assert [e[2] for e in tt[:2]] == ['L', 'M']
            gi = inv(tt[1][3]); assert (cj(gi, tt[1][1]) == u0).all()
            wv = cj(gi, tt[0][1])
            k1, _ = CN.keys(wv[None, :]); k2, _ = CN.keys(all_conj(vreps[v][None, :], kind, u0)[0, j][None, :])
            assert k1[0] == k2[0]
            y = (0, ID.copy())
            for e in tt: y = ((y[0] + e[0]) % 8, mul(y[1], e[1]))
            assert y[0] == 4 and (y[1] == mul(vreps[v], u0)).all()   # product of the 4-tuple preserved
    # union-find over good pairs (moves m, p from good pairs; all 120 reflections available)
    lab = np.arange(V, dtype=np.int64)
    def compress(lab):
        while True:
            n2 = lab[lab]
            if (n2 == lab).all(): return lab
            lab = n2
    gid = np.flatnonzero(good); nedges = 0
    for a in range(0, len(gid), 400):
        Bv = gid[a:a + 400]
        for kind in 'mp':
            T = all_conj(vreps[Bv], kind, u0).reshape(-1, NR)
            ks, _ = CN.keys(T); tid = lookup(ks)
            src = np.repeat(Bv, 120); msk = good[tid]; s_, d_ = src[msk], tid[msk]; nedges += len(s_)
            while True:
                rs, rd = lab[s_], lab[d_]; dif = rs != rd
                if not dif.any(): break
                hi = np.maximum(rs[dif], rd[dif]); lo = np.minimum(rs[dif], rd[dif])
                np.minimum.at(lab, hi, lo); lab = compress(lab)
    lab = compress(lab)
    comps = Counter(lab[gid].tolist())
    lines.append('union-find over the good pairs along the moves sigma_2^{-2}, sigma_2^{2} (%d good-good edges): %d class(es)' % (nedges, len(comps)))
    assert len(comps) == 1
    # escape analysis for the other pairs
    bad = np.flatnonzero(~good); nb = len(bad)
    tgt = np.empty((nb, 3, 120), dtype=np.int32)
    for a in range(0, nb, 400):
        Bv = bad[a:a + 400]
        for ki, kind in enumerate('mpq'):
            T = all_conj(vreps[Bv], kind, u0).reshape(-1, NR)
            ks, _ = CN.keys(T); tgt[a:a + len(Bv), ki, :] = lookup(ks).reshape(len(Bv), 120)
    ok = good.copy(); why = {}
    for v in bad:
        if pq[v] and int(v) not in PX:
            PX[int(v)] = [LINEIDX[int(LINE[b])] for b in np.flatnonzero(par_mask(xv(v)))]
    orbcache = {}
    rounds = 0
    while True:
        rounds += 1; ch = 0
        for i, v in enumerate(bad):
            v = int(v)
            if ok[v]: continue
            rg = ok[tgt[i]].any(axis=0)
            ex = PX.get(v, [])
            if pq[v] and rg[ex].any(): ok[v] = True; why[v] = 'A'; ch += 1; continue     # (A) first entry of a reduced factorization
            if tr[v]:
                if rg.any(): ok[v] = True; why[v] = 'B'; ch += 1; continue              # (B) pair conjugated by <w,u0> (transitive)
            else:
                if v not in orbcache: orbcache[v] = line_orbits([vreps[v], u0], ex if pq[v] else [])
                lb = orbcache[v]
                if all(rg[lb == o].any() for o in np.unique(lb)): ok[v] = True; why[v] = 'B'; ch += 1; continue
            badr = np.flatnonzero(~rg)                                                    # (C) some block entry escapes
            if len(badr) == 0 or not (line_orbits([vreps[v], u0], list(badr)) == 0).all():
                ok[v] = True; why[v] = 'C'; ch += 1; continue
        log(nm, 'escape round', rounds, ch, int((~ok).sum()))
        if not ch: break
    rem = int((~ok).sum())
    lines.append('pairs that are not good: %d ; escaped (criteria A/B/C of the note, %d rounds): %s ; not escaped: %d'
                 % (nb, rounds - 1, sorted(Counter(why.values()).items()), rem))
    comp = 1 if rem == 0 else None
    lines.append('=> every Nielsen tuple braids to a good pair, and all good pairs lie in one class: exactly %s Hurwitz component(s)'
                 % ('ONE' if comp == 1 else 'UNDECIDED'))
    return dict(lines=lines, components=comp, V=V)

# =============================================================================== P3 stage 2 for (II)
def stage2(cname, kd, w, u0, KEY, cent):
    """(e)(II) over the single pair P0 = (zeta8 w, zeta8^3 u0): triples (P0, c), c in the W-class kd (third special, s = 0),
    normal position (L1, L2, c, block of 8).  Node lemma: x_c = (L1 L2 c)^-1; good = [x_c elliptic quasi-Coxeter] or
    [x_c pqC, l(x_c) <= 6 and <w, u0, c, W_x> transitive].  Moves on c with first block entry r: 'm' c -> r c r
    (sigma_3^-2), 'p' c -> (c r) c (c r)^-1 (sigma_3^2).  Escapes A/B/C as in P2 (B only when l(x_c) <= 6)."""
    lines = []
    stab = np.array([g for g in cent if (cj(g, w) == w).all()], dtype=U8)
    # all elements of the class kd: closure of one element under conjugation by the simple reflections
    rng = random.Random(31 if kd['size'] == 3780 else 32)
    while True:
        g = ID.copy()
        for j in range(rng.randrange(1, 31)): g = mul(g, REFL_POS[rng.randrange(120)])
        if key30(g) == kd['key']: break
    seen = {g.tobytes(): g}; front = [g]
    while front:
        nf = []
        for h in front:
            for sp in SPERM:
                t = sp[h[sp]]; k = t.tobytes()
                if k not in seen: seen[k] = t; nf.append(t)
        front = nf
    assert len(seen) == kd['size']
    allc = np.array([seen[k] for k in sorted(seen)], dtype=U8)
    CNs = Canon(eff_cent(stab)); ks, st = CNs.keys(allc)
    u, first = np.unique(ks, return_index=True); keys = u; vreps = allc[first]; V = len(keys)
    assert int((len(eff_cent(stab)) // st[first]).sum()) == kd['size']
    lines.append('%s: P0 = (zeta8 w, zeta8^3 u0) with |C_W(w) cap C_W(u0)| = %d ; third special in the class of size %d ; triples (P0, c) modulo the stabilizer: %d'
                 % (cname, len(stab), kd['size'], V))
    def lookup(k_):
        p = np.searchsorted(keys, k_); assert np.all(keys[p] == k_); return p
    wu = mul(w, u0)
    clist = list(KEY.values()); cidx = {c_['key']: i for i, c_ in enumerate(clist)}
    xs = [NEG[inv(mul(wu, c))] for c in vreps]
    info = [clist[cidx[key30(x)]] for x in xs]
    ell = np.array([d_['ell'] for d_ in info]); pq = np.array([d_['pqc'] for d_ in info])
    PX = [[LINEIDX[int(LINE[b])] for b in np.flatnonzero(par_mask(x))] for x in xs]
    good = np.zeros(V, dtype=bool); tr = np.zeros(V, dtype=bool); orbl = []
    for v in range(V):
        lb = line_orbits([w, u0, vreps[v]], PX[v] if pq[v] else []); orbl.append(lb); tr[v] = bool((lb == 0).all())
        good[v] = bool(pq[v] and (ell[v] == 8 or tr[v]))
    lines.append('  l(x_c) distribution %s ; x_c pqC: %d ; good triples: %d' % (sorted(Counter(ell.tolist()).items()), int(pq.sum()), int(good.sum())))
    def targets(kind):
        T = np.empty((V, 120, NR), dtype=U8)
        for j, r in enumerate(REFL_POS):
            if kind == 'm': T[:, j, :] = r[vreps[:, r]]
            else:
                for v in range(V):
                    g_ = mul(vreps[v], r); T[v, j, :] = cj(g_, vreps[v])
        k_, _ = CNs.keys(T.reshape(-1, NR)); return lookup(k_).reshape(V, 120)
    # verify the two move formulas against explicit braid words on (L1, L2, c, r, r)
    rv = random.Random(5)
    for t_ in range(4):
        v = rv.randrange(V); j = rv.randrange(120); r = REFL_POS[j]
        t0 = [(1, w, 'L', ID.copy()), (3, u0, 'M', ID.copy()), (0, vreps[v], 'C', ID.copy()), (0, r, None, None), (0, r, None, None)]
        for kind, word in (('m', [(2, -1), (2, -1)]), ('p', [(2, 1), (2, 1)])):
            tt = brword(t0, word)
            assert (tt[0][1] == w).all() and (tt[1][1] == u0).all() and tt[2][2] == 'C'
            exp_ = r[vreps[v][r]] if kind == 'm' else cj(mul(vreps[v], r), vreps[v])
            assert (tt[2][1] == exp_).all()
    TG = np.stack([targets('m'), targets('p')], axis=1)          # (V, 2, 120)
    lab = np.arange(V)
    def find(a):
        while lab[a] != a: lab[a] = lab[lab[a]]; a = lab[a]
        return a
    for v in np.flatnonzero(good):
        for t_ in TG[v].reshape(-1):
            if good[t_]:
                a, b = find(v), find(int(t_))
                if a != b: lab[max(a, b)] = min(a, b)
    comps = Counter(find(v) for v in np.flatnonzero(good))
    lines.append('  union-find over good triples along sigma_3^{-2}, sigma_3^{2} (all 120 first block entries): %d class(es)' % len(comps))
    giant = max(comps, key=lambda k_: (comps[k_], -k_))
    ok = np.array([bool(good[v] and find(v) == giant) for v in range(V)]); why = Counter(); rounds = 0
    n_out = V - int(ok.sum())
    while True:
        rounds += 1; ch = 0
        for v in range(V):
            if ok[v]: continue
            rg = ok[TG[v]].any(axis=0)
            if pq[v] and len(PX[v]) and rg[PX[v]].any(): ok[v] = True; why['A'] += 1; ch += 1; continue
            if ell[v] <= 6:
                lb = orbl[v]
                if all(rg[lb == o].any() for o in np.unique(lb)): ok[v] = True; why['B'] += 1; ch += 1; continue
            badr = np.flatnonzero(~rg)
            if len(badr) == 0 or not (line_orbits([w, u0, vreps[v]], list(badr)) == 0).all():
                ok[v] = True; why['C'] += 1; ch += 1
        if not ch: break
    rem = int((~ok).sum())
    lines.append('  triples not in the giant good class: %d ; escaped (criteria A/B/C, %d rounds): %s ; not escaped: %d'
                 % (n_out, rounds - 1, sorted(why.items()), rem))
    assert len(comps) == 1
    undec = Counter((int(ell[v]), bool(pq[v])) for v in np.flatnonzero(~ok))
    lines.append('  undecided triples by (l(x_c), x_c pqC): %s' % sorted(undec.items()))
    lines.append('  => every (e)(II) Nielsen tuple whose normal position (L1, L2, c, ...) has pair class P0 and a triple class that is good or')
    lines.append('     escaped lies in ONE Hurwitz component (the one of the two certified witnesses below); %d triple classes stay undecided;' % rem)
    lines.append('     tuples with other pair classes are not analysed (covering of all (e)(II) components: OPEN)')
    return lines, (V, int(good.sum()), sum(why.values()), rem)

if __name__ == '__main__':
    main()
