#!/usr/bin/env python3
"""AN5 -- Method 1 (boundary / limiting-MHS test) for divisors in the Hurwitz space of rStation 115 Thm 3 (a):
G27 = 2 x 3.A6, U = 3-dim reflection representation, 12 reflections, K = Q(sqrt-15), sigma = (zeta15 -> zeta15^2).

What is computed (exact; exhaustive on the stated finite sets):
  E  GAP: G27 as a permutation group (same construction as AM-2), its 45 reflections, all 494 reflection subgroups,
     their 18 conjugacy classes; for every reflection subgroup J: the non-trivial constituents psi of U|J, the
     eigenvalue exponents of every element of J on psi and on psi^sigma (EigenvaluesChar), dim U^J, and which
     reflections act non-trivially on which psi; whether chi_U|J = chi_{U^sigma}|J.
  D  Python: dynamic programming over blocks of m = 1..10 reflections: the exact set of reachable states
     (J = <block>, p = product, c = number of block entries in each constituent of U|J).
     A boundary type of the 12-point Nielsen class (one Delta_I of M_{0,12}-bar, |I| = k in 2..10) is a pair
     (state of length k with product g, state of length 12-k with product g^-1) whose groups generate G27.
     Exhaustive: every tuple of Ni(a) split at a consecutive block gives one, and conversely (pieces can be glued).
     For each type: Chevalley-Weil Hodge numbers of H^1_par of both bubble pieces (constituentwise) for U and
     U^sigma, r = dim Gr^W_0 of the limit, checked against 6 = dim Gr_1 + 2r.
  C  GAP: for every "active" piece (asymmetric group, non-zero, non-definite, Hurwitz dimension >= 1) a seeded
     explicit piece tuple; H^1_par by cocycles; stabilizer braids gamma = T_A^{o_A} T_B^{o_B} on the piece; the B2
     test of AN1-v2 Cor. B2 (norm over Q(zeta15) of charpoly(C(sigma P0) (x) C(P0)^-1), factored over Q).
Run (repository root):  python3 research/experiments/an5-divisor-boundary.py > research/experiments/an5-divisor-boundary.out
Dependencies: Python 3 (stdlib only), GAP 4.14.0 (env GAP overrides the path).  Timings go to stderr only.
"""
import os, sys, time, json, subprocess, tempfile
from fractions import Fraction as Fr
from collections import defaultdict, Counter

T0 = time.time()
def log(*a): print('[%7.1fs]' % (time.time() - T0), *a, file=sys.stderr, flush=True)
GAP = os.environ.get('GAP', os.path.expanduser('~/opt/gap-4.14.0/gap'))
def section(t): print(); print('=' * 100); print(t); print('=' * 100)

GAP_COMMON = r'''
SetPrintFormattingStatus("*stdout*", false);
Reset(GlobalMersenneTwister, 20261221); Reset(GlobalRandomSource, 20261221);
mkQ := function()
  local F, P, Zc, z2, Q;
  F := SchurCover(AlternatingGroup(6));
  P := Image(IsomorphismPermGroup(F)); P := Image(SmallerDegreePermutationRepresentation(P));
  Zc := Centre(P); z2 := First(Elements(Zc), y -> Order(y) = 2);
  Q := Image(NaturalHomomorphismByNormalSubgroup(P, Subgroup(P, [z2])));
  return Image(SmallerDegreePermutationRepresentation(Q));
end;
'''

GAP_EXPORT = GAP_COMMON + r'''
Q := mkQ();; G := DirectProduct(Q, CyclicGroup(IsPermGroup, 2));;
t := CharacterTable(G);; ords := OrdersClassRepresentatives(t);;
x := First(Filtered(Irr(t), y -> y[1] = 3), y -> ForAny([1..Length(ords)], k -> ords[k] = 2 and y[k] = 1));;
ELG := AsSSortedList(G);; N := LargestMovedPoint(G);;
Print("ELTS ", List(ELG, g -> ListPerm(g, N)), "\n");
cl := ConjugacyClasses(t);;
Print("GCLASS ", List(ELG, g -> PositionProperty(cl, c -> g in c)), "\n");
xs := GaloisCyc(x, 17);;
Print("SIGMA fixes sqrt-15: ", GaloisCyc(Sqrt(-15), 17) = Sqrt(-15), " ; moves sqrt5: ", GaloisCyc(Sqrt(5), 17) <> Sqrt(5),
      " ; U^sigma <> U: ", x <> xs, " ; GaloisCyc(x,17) = GaloisCyc(x,47) (choice of lift to Q(zeta60) irrelevant): ", xs = GaloisCyc(x, 47),
      " ; |Z(G27)| = ", Size(Centre(G)), "\n");
ex := function(tb, psi, pos) local n, l, res, k, j; n := OrdersClassRepresentatives(tb)[pos]; l := EigenvaluesChar(tb, psi, pos); res := [];
  for k in [1..n] do for j in [1..l[k]] do Add(res, [k mod n, n]); od; od; return res; end;
Print("GCLEXP ", List([1..Length(cl)], i -> [ex(t, x, i), ex(t, xs, i), ords[i], SizesConjugacyClasses(t)[i]]), "\n");
Print("CHI ", List([1..Length(cl)], i -> String(x[i])), "\n");
refl := Filtered(ELG, g -> g^x = 1 and Order(g) = 2);;
Print("NREFL ", Length(refl), "\n");
seen := Set(List(refl, r -> Set([r, One(G)])));; fr := ShallowCopy(seen);;
while fr <> [] do nf := []; for e in fr do H := Group(e); for r in refl do if not r in e then
  K := Set(Elements(ClosureGroup(H, r))); if not K in seen then AddSet(seen, K); Add(nf, K); fi; fi; od; od; fr := nf; od;
reps := [];;
for e in seen do
  J := Group(e); tJ := CharacterTable(J); clJ := ConjugacyClasses(tJ);
  rx := RestrictedClassFunction(x, J); rxs := RestrictedClassFunction(xs, J);
  cons := Filtered(ConstituentsOfCharacter(rx), c -> c <> TrivialCharacter(J));
  conss := List(cons, c -> GaloisCyc(c, 17));
  if not ForAll(conss, c -> ScalarProduct(c, rxs) = 1) then Error("sigma constituents"); fi;
  if not ForAll(cons, c -> ScalarProduct(c, rx) = 1) then Error("multiplicity"); fi;
  ci := PositionProperty(reps, R -> Size(R) = Size(J) and IsConjugate(G, R, J)); if ci = fail then Add(reps, J); ci := Length(reps); fi;
  Print("SUB ", [List(e, g -> PositionSorted(ELG, g)), ci, ScalarProduct(rx, TrivialCharacter(J)),
     List(e, g -> PositionProperty(clJ, c -> g in c)),
     List([1..Length(cons)], j -> [cons[j][1], List([1..Length(clJ)], i -> ex(tJ, cons[j], i)), List([1..Length(clJ)], i -> ex(tJ, conss[j], i)),
        List(Filtered(e, r -> r in refl and r^cons[j] <> cons[j][1]), r -> PositionSorted(ELG, r))])], "\n");
od;
Print("SUBCLASSES ", List(reps, R -> [Size(R), StructureDescription(R)]), "\n");
Print("END\n");
QUIT;
'''

GAP_CERT_HEAD = GAP_COMMON + r'''
Q := mkQ();; G := DirectProduct(Q, CyclicGroup(IsPermGroup, 2));;
t := CharacterTable(G);; ords := OrdersClassRepresentatives(t);;
x := First(Filtered(Irr(t), y -> y[1] = 3), y -> ForAny([1..Length(ords)], k -> ords[k] = 2 and y[k] = 1));;
ELG := AsSSortedList(G);; N := LargestMovedPoint(G);;
rep := IrreducibleRepresentationsDixon(G, x);;
Print("CERTCHECK elements identical to export: ", List(ELG, g -> ListPerm(g, N)) = ELTS_EXPORT,
      " ; character of the matrices = U: ", ForAll(ELG{[1..Length(ELG)]}, g -> TraceMat(g^rep) = g^x), "\n");
applyword := function(g, w, n, V)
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
twist := function(i, j) return Concatenation(List([i..j], k -> [i..j-1])); end;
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
  return [Length(Zp), RankMat(cob), compl, Concatenation(BaseMat(cob), compl)];
end;
monmat := function(hp, imgs, nb)
  local co;
  co := List(imgs, v -> SolutionMat(hp[4], v));
  if fail in co then Error("image not a parabolic cocycle"); fi;
  return List(co, c -> c{[nb+1..Length(c)]});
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
isroufac := function(f)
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
certify := function(name, idxs, dimexp)
  local tup0, tup, r, I, rs, hp, ivs, pairs, c, w, res, A, cp, fac, P0, kr, Rp, NR, nf, ok, att, mv, ntried, found, nb;
  tup0 := List(idxs, i -> ELG[i]^rep); r := Length(tup0); I := IdentityMat(3);
  if Product(tup0) <> I then Error("piece product"); fi;
  rs := RandomSource(IsMersenneTwister, 5000 + Length(name)); found := false; tup := tup0;
  for att in [0..6] do
    if att > 0 then mv := List([1..30], k -> Random(rs, [1..r-1])); tup := applyword(tup0, mv, 3, [])[1]; fi;
    hp := H1par(tup, 3); nb := RankMat(List(I, w -> Concatenation(List([1..r], k -> w * (tup[k] - I)))));
    if Length(hp[3]) <> dimexp then Error("dim H1par mismatch ", name, " ", Length(hp[3]), " ", dimexp); fi;
    ivs := Filtered(Concatenation(List([1..r-1], i -> List([i+1..r], j -> [i, j]))), a -> a <> [1, r]);
    pairs := Filtered(Cartesian(ivs, ivs), p -> p[1][1] < p[2][1] and p[2][1] <= p[1][2] and p[1][2] < p[2][2]);
    ntried := 0;
    for c in pairs do
      if found or ntried >= 120 then break; fi;
      ntried := ntried + 1;
      w := Concatenation(stabtwist(tup, c[1][1], c[1][2]), stabtwist(tup, c[2][1], c[2][2]));
      res := applyword(tup, w, 3, hp[3]);
      if res[1] <> tup then Error("braid does not fix tuple"); fi;
      A := monmat(hp, res[2], nb);
      cp := Value(CharacteristicPolynomial(A), XQ);
      fac := Factors(RQ, cp);
      P0 := Product(Filtered(fac, f -> not isroufac(f)), One(RQ));
      if Degree(P0) = 0 then continue; fi;
      kr := KroneckerProduct(comp(galpol(P0, 2)), comp(P0)^-1);
      Rp := Value(CharacteristicPolynomial(kr), XQ);
      NR := Product(PrimeResidues(15), a -> galpol(Rp, a));
      nf := Factors(UnivariatePolynomial(Rationals, CoefficientsOfUnivariatePolynomial(NR)));
      ok := not ForAny(nf, iscyclo);
      if ok then
        found := true;
        Print("CERT ", name, " braid-move ", att, " twists ", c, " ; gamma fixes piece tuple: true ; dim H1par ", Length(hp[3]),
              " ; deg P0 = ", Degree(P0), " ; P0 = ", P0, " ; deg N = ", Degree(NR), " ; #Q-factors of N = ", Length(nf),
              " ; cyclotomic factors 0 ; B2 holds\n");
      fi;
    od;
    if found then break; fi;
  od;
  if not found then Print("NOCERT ", name, " (no B2 certificate among the tried stabilizer braids)\n"); fi;
end;
'''

def gap_run(code, tag):
    fd, path = tempfile.mkstemp(prefix='an5-%s-' % tag, suffix='.g')
    with os.fdopen(fd, 'w') as f: f.write(code)
    p = subprocess.run([GAP, '-q', '-o', '8g', path], stdin=subprocess.DEVNULL, capture_output=True, text=True)
    os.unlink(path)
    if p.returncode != 0 or 'END' not in p.stdout.split('\n'):
        sys.stderr.write(p.stderr[-3000:]); sys.stderr.write(p.stdout[-3000:]); raise SystemExit('GAP %s failed' % tag)
    log('GAP', tag, 'done')
    return p.stdout.split('\n')

def main():
    # ------------------------------------------------------------------------------------------ E: export
    lines = gap_run(GAP_EXPORT, 'export')
    L = {}; SUBS = []
    for line in lines:
        tag, _, rest = line.partition(' ')
        if tag == 'SUB': SUBS.append(json.loads(rest))
        elif tag in ('ELTS', 'GCLASS', 'GCLEXP', 'SUBCLASSES', 'NREFL', 'CHI'): L[tag] = json.loads(rest)
        elif tag == 'SIGMA': L['SIGMA'] = rest
    EL = [tuple(p) for p in L['ELTS']]; n = len(EL); idx = {p: i for i, p in enumerate(EL)}
    MT = [[idx[tuple(pb[i - 1] for i in pa)] for pb in EL] for pa in EL]
    e = idx[tuple(range(1, len(EL[0]) + 1))]
    inv = [row.index(e) for row in MT]
    GC = [c - 1 for c in L['GCLASS']]; GX = L['GCLEXP']; SC = L['SUBCLASSES']
    refl = sorted(i for i in range(n) if GX[GC[i]][2] == 2 and sum(1 for a, b in GX[GC[i]][0] if a) == 1)
    reflset = set(refl)
    SUB = {}; SUBL = []
    for s in SUBS:
        els = frozenset(v - 1 for v in s[0])
        cons = [dict(dim=c[0], U=c[1], S=c[2], refl=frozenset(v - 1 for v in c[3])) for c in s[4]]
        SUB[els] = len(SUBL); SUBL.append(dict(els=els, cls=s[1], triv=s[2], cpos=dict(zip(sorted(els), [c - 1 for c in s[3]])), cons=cons))
    G = SUB[frozenset(range(n))]
    SYM = [all(sorted(map(tuple, GX[GC[h]][0])) == sorted(map(tuple, GX[GC[h]][1])) for h in Jd['els']) for Jd in SUBL]
    clsym = {}
    for j, Jd in enumerate(SUBL): clsym.setdefault(Jd['cls'], set()).add(SYM[j])
    assert all(len(v) == 1 for v in clsym.values())
    clsym = {c: v.pop() for c, v in clsym.items()}
    def gname(c): return '%s(#%d)' % (SC[c - 1][1].replace(' ', ''), c)

    section('E. G27, sigma, reflection subgroups (GAP export)')
    print('|G27| =', n, '; reflections:', len(refl), '(GAP count %d)' % L['NREFL'], '; ', L['SIGMA'])
    print('conjugacy classes of G27 (index: order, size, U-exponents, U^sigma-exponents of eigenvalues exp(2 pi i a)):')
    for i, c in enumerate(GX):
        print('  c%-2d order %-2d size %-3d U %-22s U^s %s' % (i, c[2], c[3], [str(Fr(a, b)) for a, b in c[0]], [str(Fr(a, b)) for a, b in c[1]]))
    print('reflection subgroups:', len(SUBL), '; conjugacy classes:', len(SC))
    for c in range(1, len(SC) + 1):
        js = [j for j, Jd in enumerate(SUBL) if Jd['cls'] == c]; Jd = SUBL[js[0]]
        print('  %-28s #conj %-3d dim U^J %d  constituent dims %-8s chi_U|J = chi_U^sigma|J (sigma-symmetric): %s' % (
            gname(c), len(js), Jd['triv'], [cc['dim'] for cc in Jd['cons']], clsym[c]))

    # ------------------------------------------------------------------------------------------ D: DP
    def gen(elts):
        S = set(elts) | {e}; fr = list(S); gens = list(elts)
        while fr:
            nf = []
            for a in fr:
                for g in gens:
                    c = MT[a][g]
                    if c not in S: S.add(c); nf.append(c)
            fr = nf
        return frozenset(S)
    CL = {}
    def clo(J, r):
        if (J, r) not in CL: CL[(J, r)] = SUB[gen([v for v in SUBL[J]['els'] if v in reflset] + [r])]
        return CL[(J, r)]
    def conof(J, r):
        for i, c in enumerate(SUBL[J]['cons']):
            if r in c['refl']: return i
        raise AssertionError
    states = {1: {}}
    for r in refl: states[1][(SUB[frozenset([r, e])], r, (1,))] = (None, r)
    for m in range(2, 11):
        S = {}
        for st in sorted(states[m - 1]):
            J, p, c = st
            for r in refl:
                J2 = clo(J, r); nc = [0] * len(SUBL[J2]['cons'])
                for i, ci in enumerate(c):
                    if ci: nc[conof(J2, min(SUBL[J]['cons'][i]['refl']))] += ci
                nc[conof(J2, r)] += 1
                key = (J2, MT[p][r], tuple(nc))
                if key not in S: S[key] = (st, r)
        states[m] = S
    def tuple_of(m, st):
        out = []
        while st is not None:
            prev, r = states[m][st]; out.append(r); st = prev; m -= 1
        return out[::-1]
    HM = {}
    def hodge(J, c, node, side):
        k = (J, c, node, side)
        if k not in HM:
            res = []
            for i, ci in enumerate(c):
                d = SUBL[J]['cons'][i]['dim']
                al = [Fr(a, b) for a, b in SUBL[J]['cons'][i][side][SUBL[J]['cpos'][node]]]
                h10 = Fr(ci, 2) + sum(al) - d; h01 = Fr(ci, 2) + sum(1 - a for a in al if a) - d
                assert h10.denominator == 1 and h01.denominator == 1 and h10 >= 0 and h01 >= 0
                res.append((int(h10), int(h01)))
            HM[k] = tuple(res)
        return HM[k]
    SUPS = []
    for j, Jd in enumerate(SUBL):
        SUPS.append(sum(1 << i for i, Md in enumerate(SUBL) if i != G and Jd['els'] <= Md['els']))
    def dimfix(g): return sum(1 for a, b in GX[GC[g]][0] if a == 0)
    def tot(h): return (sum(a for a, b in h), sum(b for a, b in h))
    def definite(hU, hS): return all(a == 0 or b == 0 for a, b in hU + hS)

    section('D. Boundary types (exhaustive dynamic programming over reflection blocks)')
    print('reachable block states (J, product, constituent counts) by block length m:', {m: len(states[m]) for m in sorted(states)})
    # piece descriptor: (cls, m, node G-class, hU, hS, sym, zero, definite, hurwitz dim of VHS)
    def piece(m, st, node):
        J, p, c = st
        hU = hodge(J, c, node, 'U'); hS = hodge(J, c, node, 'S')
        npts = m + (0 if node == e else 1)
        zero = tot(hU) == (0, 0)
        return dict(cls=SUBL[J]['cls'], m=m, nodecls=GC[node], hU=hU, hS=hS, sym=clsym[SUBL[J]['cls']], zero=zero,
                    definite=definite(hU, hS), hdim=npts - 3, st=st)
    types = defaultdict(lambda: [0, None, None])
    for k in range(2, 11):
        byp = defaultdict(list)
        for st in states[12 - k]: byp[st[1]].append(st)
        for stA in sorted(states[k]):
            JA, g, cA = stA
            for stB in byp[inv[g]]:
                JB = stB[0]
                if SUPS[JA] & SUPS[JB]: continue
                A = piece(k, stA, inv[g]); B = piece(12 - k, stB, g)
                r = dimfix(g) - SUBL[JA]['triv'] - SUBL[JB]['triv']
                assert sum(map(sum, A['hU'] + B['hU'])) + 2 * r == 6 and sum(map(sum, A['hS'] + B['hS'])) + 2 * r == 6
                key = (k, GC[g], A['cls'], B['cls'], A['hU'], A['hS'], B['hU'], B['hS'], r)
                t = types[key]; t[0] += 1
                if t[1] is None: t[1] = A; t[2] = B
    print('fine boundary types (k, class of g_I, piece groups, constituentwise Hodge numbers, r):', len(types))
    print('total (Nielsen-tuple split) pairs counted with multiplicity of DP states:', sum(v[0] for v in types.values()))

    def active(P): return not (P['sym'] or P['zero'] or P['definite'] or P['hdim'] <= 0)
    rows = []
    for key in sorted(types):
        cnt, A, B = types[key]
        k, gc, ca, cb, hAU, hAS, hBU, hBS, r = key
        c2 = Counter([tot(hAU), tot(hBU)]) == Counter([tot(hAS), tot(hBS)])
        c2straight = tot(hAU) == tot(hAS)
        if not c2: verdict = 'INCOMPATIBLE'
        else:
            na = [P for P in (A, B) if active(P)]
            verdict = ['SILENT', 'ONE-ACTIVE', 'TWO-ACTIVE'][len(na)]
        rows.append((key, cnt, A, B, c2, c2straight, verdict))
    # print aggregated table (k <= 6; k and 12-k are the same divisor with the pieces exchanged)
    print()
    print('Table D1. Boundary types with k = |I| <= 6 (k > 6 is the same list with pieces exchanged; asserted below).')
    print('columns: k | g_I class (order) | piece A group, #pts, Hodge U / U^s, flags | piece B ... | r | compat(swap allowed) | verdict')
    print('flags: s = sigma-symmetric group, 0 = zero H^1_par, d = definite (finite monodromy), dim = VHS Hurwitz dimension')
    def fl(P): return ('s' if P['sym'] else '') + ('0' if P['zero'] else '') + ('d' if P['definite'] else '') + ' dim%d' % P['hdim']
    agg = defaultdict(int)
    for key, cnt, A, B, c2, c2s, v in rows:
        k, gc, ca, cb, hAU, hAS, hBU, hBS, r = key
        agg[(k, gc, gname(ca), gname(cb), tot(hAU), tot(hAS), fl(A), tot(hBU), tot(hBS), fl(B), r, c2, c2s, v)] += 1
    for a in sorted(agg):
        if a[0] <= 6:
            print('  k=%-2d g=c%-2d(o%-2d) | A %-26s %s/%s %-9s | B %-26s %s/%s %-9s | r=%d | %-5s straight=%-5s | %s  [%d fine]' % (
                a[0], a[1], GX[a[1]][2], a[2], a[4], a[5], a[6], a[3], a[7], a[8], a[9], a[10], a[11], a[12], a[13], agg[a]))
    # symmetry k <-> 12-k
    ks = Counter((key[0], v) for key, cnt, A, B, c2, c2s, v in rows)
    assert all(ks[(k, v)] == ks[(12 - k, v)] for (k, v) in ks)
    print('asserted: verdict counts for k and 12-k coincide:', True)
    print()
    print('Table D2. Verdict counts of fine types by k:')
    for k in range(2, 11):
        print('  k=%-2d' % k, dict(sorted(Counter(v for key, cnt, A, B, c2, c2s, v in rows if key[0] == k).items())))
    inc = sorted(set((key[0], key[1]) for key, cnt, A, B, c2, c2s, v in rows if v == 'INCOMPATIBLE'))
    print('INCOMPATIBLE (k, g-class):', inc)
    print('  g-classes involved:', sorted(set(g for k, g in inc)), [(GX[g][2], [str(Fr(a, b)) for a, b in GX[g][0]]) for g in sorted(set(g for k, g in inc))])
    print('types compatible only after swapping pieces:', sorted(set((key[0], key[1]) for key, cnt, A, B, c2, c2s, v in rows if c2 and not c2s)))

    # ------------------------------------------------------------------------------------------ C: certificates
    need = {}
    for key, cnt, A, B, c2, c2s, v in rows:
        if v in ('ONE-ACTIVE', 'TWO-ACTIVE'):
            for P in (A, B):
                if active(P):
                    pk = (P['cls'], P['m'], P['nodecls'], P['hU'], P['hS'])
                    need.setdefault(pk, P)
    section('C. Theorem-A analogue on active pieces: B2 certificates on explicit stabilizer braids')
    print('active piece types (asymmetric group, non-zero, indefinite, Hurwitz dim >= 1):', len(need))
    code = GAP_CERT_HEAD.replace('ELTS_EXPORT', json.dumps([list(p) for p in EL]))
    names = {}
    for i, pk in enumerate(sorted(need)):
        P = need[pk]; J, p, c = P['st']
        tup = tuple_of(P['m'], P['st'])
        node = inv[p]
        idxs = tup + ([node] if node != e else [])
        dimexp = sum(map(sum, P['hU']))
        nm = 'P%02d' % i; names[nm] = pk
        print('  %s group %-26s m=%-2d node c%-2d (order %d) Hodge U %s U^s %s VHS-dim %d ; piece tuple (element indices) %s' % (
            nm, gname(P['cls']), P['m'], P['nodecls'], GX[P['nodecls']][2], P['hU'], P['hS'], P['hdim'], idxs))
        code += 'certify("%s", %s, %d);\n' % (nm, json.dumps([v + 1 for v in idxs]), dimexp)
    code += 'Print("END\\n"); QUIT;\n'
    out = gap_run(code, 'cert')
    certified = set()
    for line in out:
        if line.startswith('CERTCHECK'): print(line); assert line.count('true') == 2
        if line.startswith('CERT ') or line.startswith('NOCERT'):
            print(' ', line)
            if line.startswith('CERT '): certified.add(names[line.split()[1]])
    print('certified piece types:', len(certified), 'of', len(need))

    section('S. Summary by verdict (fine types)')
    summ = Counter()
    for key, cnt, A, B, c2, c2s, v in rows:
        if v in ('ONE-ACTIVE', 'TWO-ACTIVE'):
            act = [P for P in (A, B) if active(P)]
            allc = all((P['cls'], P['m'], P['nodecls'], P['hU'], P['hS']) in certified for P in act)
            v = v + (' all-active-pieces-certified' if allc else ' some-active-piece-uncertified')
        summ[v] += 1
    for v, c in sorted(summ.items()): print('  %-55s %d' % (v, c))
    silent_r = Counter((key[8]) for key, cnt, A, B, c2, c2s, v in rows if v == 'SILENT')
    print('SILENT types by r = dim Gr_0:', dict(sorted(silent_r.items())))
    log('done')

if __name__ == '__main__':
    main()
