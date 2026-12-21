#!/usr/bin/env python3
"""AV3 -- (H1)/(H2) of AU-2 criterion X on the 96 X-obstructed types, and enumeration of R6 two-node strata.
Code copied from research/experiments/au2-g27-silent-infinitesimal.py (itself copied from AN-5); parts E, D, G, M
unchanged; part X re-run with constituent filters; new part R6 (reads AN-5 certificate list from an5-divisor-boundary.out).
Run: python3 research/experiments/av3-h1h2-r6-check.py > research/experiments/av3-h1h2-r6-check.out
Original AU2 docstring follows.
AU2 -- exact infinitesimal (IVHS / limiting-MHS) criteria on the 1 660 SILENT boundary types of AN-5
(rStation 115 Thm 3 (a): G27 = 2 x 3.A6, U = 3-dim reflection rep, 12 reflections, sigma = GaloisCyc(., 17)).

Parts (all exact; GAP cyclotomics, Python integers / Fractions; no floating point):
  E  GAP export of G27, reflections, the 494 reflection subgroups (copied verbatim from AN-5).
  D  AN-5 dynamic programme over reflection blocks (copied); re-derives the 2 733 fine types, the verdicts and the
     1 660 SILENT types, asserting the AN-5 counts.
  G  Criterion G (graded log-IVHS at a boundary point, all orders along S, first order in the normal direction):
     for every silent fine type, an explicit witness of the existence of a graded isomorphism intertwining the
     graded Kodaira-Spencer maps on EVERY tangent hyperplane; asserts it on every type (so G rules out 0 types).
  M  Criterion M (semisimple local monodromy around S, i.e. normal weights): order of the node class; shows the
     test is vacuous for contact orders divisible by it.
  X  Criterion X (gluing / extension level, r >= 1): for EVERY Nielsen split pair (J_A, g, J_B, constituent data)
     occurring in a silent type with r >= 1, GAP decides exactly whether the gluing datum of U and of U^sigma on
     K = Gr_2 can be matched (linear system over cyclotomics; generic invertibility tested symbolically).
Run (repository root):
  python3 research/experiments/au2-g27-silent-infinitesimal.py > research/experiments/au2-g27-silent-infinitesimal.out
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


GAP_GLUE = GAP_COMMON + r'''
Q := mkQ();; G := DirectProduct(Q, CyclicGroup(IsPermGroup, 2));;
t := CharacterTable(G);; ords := OrdersClassRepresentatives(t);;
x := First(Filtered(Irr(t), y -> y[1] = 3), y -> ForAny([1..Length(ords)], k -> ords[k] = 2 and y[k] = 1));;
xs := GaloisCyc(x, 17);;
ELG := AsSSortedList(G);; N := LargestMovedPoint(G);;
rep := IrreducibleRepresentationsDixon(G, x);;
M := List(ELG, g -> g^rep);; MS := List(M, m -> List(m, row -> GaloisCyc(row, 17)));;
I3 := IdentityMat(3);;
Print("GLUECHECK elements identical to export: ", List(ELG, g -> ListPerm(g, N)) = ELTS_EXPORT,
      " ; traces of M = chi_U and of MS = GaloisCyc(M,17) = chi_U^sigma: ",
      ForAll([1..Length(ELG)], i -> TraceMat(M[i]) = ELG[i]^x and TraceMat(MS[i]) = ELG[i]^xs),
      " ; MS is a representation: ", ForAll([1..40], k -> MS[k]*MS[k+1] = MS[Position(ELG, ELG[k]*ELG[k+1])]), "\n");
SUBEL := SUBEL_EXPORT;; SUBRF := SUBRF_EXPORT;; SUBCR := SUBCR_EXPORT;;
DEC := [[], []];; ITW := [];;
# decomposition U = U^J + sum of nontrivial constituents (row-vector convention v -> v*M[h]); projectors
decomp := function(side, j)
  local MM, Jel, fix, Ws, T, Ti, P, off, k, D, i;
  if IsBound(DEC[side][j]) then return DEC[side][j]; fi;
  if side = 1 then MM := M; else MM := MS; fi;
  Jel := SUBEL[j];
  fix := NullspaceMat(List([1..3], i -> Concatenation(List(SUBRF[j], h -> (MM[h] - I3)[i]))));
  Ws := List(SUBCR[j], r -> BaseMat(Concatenation(List(Jel, h -> (MM[r] - I3) * MM[h]))));
  T := Concatenation(Concatenation([fix], Ws));
  if Length(T) <> 3 or RankMat(T) <> 3 then Error("decomposition"); fi;
  Ti := T^-1; P := []; off := 0;
  for k in Concatenation([fix], Ws) do
    D := NullMat(3, 3); for i in [off+1..off+Length(k)] do D[i][i] := 1; od;
    Add(P, Ti * D * T); off := off + Length(k);
  od;
  DEC[side][j] := P; return P;
end;
# a J-intertwiner alpha: U -> U^sigma (M[h] * alpha = alpha * MS[h] for the reflections h of J), generic invertible element
intertw := function(j)
  local rows, a, b, h, i, jj, sol, c, A, l, tries;
  if IsBound(ITW[j]) then return ITW[j]; fi;
  rows := [];
  for a in [1..3] do for b in [1..3] do
    Add(rows, Concatenation(List(SUBRF[j], h -> Concatenation(List([1..3], i -> List([1..3], jj ->
        (M[h][i][a] * (1 - AbsInt(SignInt(jj - b)))) - ((1 - AbsInt(SignInt(i - a))) * MS[h][b][jj])))))));
  od; od;
  sol := NullspaceMat(rows);
  for tries in [1..50] do
    c := List([1..Length(sol)], l -> l^tries + tries);
    A := Sum([1..Length(sol)], l -> c[l] * sol[l]);
    A := List([1..3], i -> A{[3*i-2..3*i]});
    if DeterminantMat(A) <> 0 then ITW[j] := A; return A; fi;
  od;
  Error("no invertible intertwiner");
end;
kern := function(F, PA, PB)
  local A, c;
  if F = [] then return []; fi;
  A := List([1..Length(F)], i -> Concatenation((F * PA)[i], (F * PB)[i]));
  c := NullspaceMat(A);
  if c = [] then return []; fi;
  return c * F;
end;
# key = [ja, g, jb, consA (positions in SUBCR[ja]), consB, r]
glue := function(key)
  local ja, g, jb, cA, cB, r, PA, PAs, PB, PBs, al, be, Fg, Fgs, Kb, Ksb, cons, nv, coef, i, j, q, pos, side, P, Ps, it,
        blk, col, v, sol, F, R, tv, gen, Phi, det, okc, rel;
  ja := key[1]; g := key[2]; jb := key[3]; cA := key[4]; cB := key[5]; r := key[6];
  PA := decomp(1, ja); PAs := decomp(2, ja); PB := decomp(1, jb); PBs := decomp(2, jb);
  Fg := NullspaceMat(M[g] - I3); Fgs := NullspaceMat(MS[g] - I3);
  Kb := kern(Fg, PA[1], PB[1]); Ksb := kern(Fgs, PAs[1], PBs[1]);
  if Length(Kb) <> r or Length(Ksb) <> r then Error("dim K <> r"); fi;
  cons := Concatenation(List(cA, p -> [1, p]), List(cB, p -> [2, p]));
  if cons = [] then return [r, 0, "unconstrained", true, []]; fi;
  rel := [];
  for q in [1..Length(cons)] do
    if cons[q][1] = 1 then P := PA[cons[q][2] + 1]; else P := PB[cons[q][2] + 1]; fi;
    if Kb * P <> 0 * Kb then Add(rel, q); fi;
  od;
  nv := r * r + Length(cons);
  coef := List([1..nv], v -> []);
  for i in [1..r] do for q in [1..Length(cons)] do
    side := cons[q][1]; pos := cons[q][2] + 1;
    if side = 1 then P := PA[pos]; Ps := PAs[pos]; it := intertw(ja); else P := PB[pos]; Ps := PBs[pos]; it := intertw(jb); fi;
    for v in [1..nv] do
      if v > (i-1)*r and v <= i*r then blk := Ksb[v - (i-1)*r] * Ps;
      elif v = r*r + q then blk := -(Kb[i] * P * it);
      else blk := [0, 0, 0]; fi;
      Append(coef[v], blk);
    od;
  od; od;
  sol := NullspaceMat(coef);
  if sol = [] then return [r, 0, "no-solution", false, rel]; fi;
  F := CF(Lcm(List(Flat(sol), Conductor)));
  R := PolynomialRing(F, Length(sol)); tv := IndeterminatesOfPolynomialRing(R);
  gen := Sum([1..Length(sol)], l -> tv[l] * sol[l]);
  Phi := List([1..r], i -> gen{[(i-1)*r+1..i*r]});
  det := DeterminantMatDivFree(Phi);
  okc := ForAll(rel, q -> gen[r*r + q] <> Zero(R));
  if IsZero(det) then return [r, Length(sol), "Phi-never-invertible", false, rel]; fi;
  if not okc then return [r, Length(sol), "some-scalar-forced-zero", false, rel]; fi;
  return [r, Length(sol), "matched", true, rel];
end;
for key in KEYS_EXPORT do Print("GLUE ", glue(key), "\n"); od;
Print("END\n");
QUIT;
'''

def gap_run(code, tag):
    fd, path = tempfile.mkstemp(prefix='au2-%s-' % tag, suffix='.g')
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

    # ------------------------------------------------------------------------------------------ silent types
    def piece(m, st, node):
        J, p, c = st
        hU = hodge(J, c, node, 'U'); hS = hodge(J, c, node, 'S')
        npts = m + (0 if node == e else 1)
        return dict(cls=SUBL[J]['cls'], m=m, nodecls=GC[node], hU=hU, hS=hS, sym=clsym[SUBL[J]['cls']],
                    zero=tot(hU) == (0, 0), definite=definite(hU, hS), hdim=npts - 3, J=J)
    def active(P): return not (P['sym'] or P['zero'] or P['definite'] or P['hdim'] <= 0)
    types = {}
    pairs_of = defaultdict(list)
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
                key = (k, GC[g], A['cls'], B['cls'], A['hU'], A['hS'], B['hU'], B['hS'], r)
                if key not in types: types[key] = (A, B)
                pairs_of[key].append((A, B, g))
    verdict = {}
    for key, (A, B) in types.items():
        c2 = Counter([tot(key[4]), tot(key[6])]) == Counter([tot(key[5]), tot(key[7])])
        verdict[key] = 'INCOMPATIBLE' if not c2 else ['SILENT', 'ONE-ACTIVE', 'TWO-ACTIVE'][sum(1 for P in (A, B) if active(P))]
    silent = sorted(k for k in types if verdict[k] == 'SILENT')
    print('fine boundary types:', len(types), '; verdict counts:', dict(sorted(Counter(verdict.values()).items())))
    print('SILENT types by r:', dict(sorted(Counter(k[8] for k in silent).items())))
    assert len(types) == 2733 and len(silent) == 1660
    assert dict(Counter(k[8] for k in silent)) == {0: 444, 1: 643, 2: 454, 3: 119}
    print('asserted: identical to AN-5 (2733 fine types, 1660 SILENT, r-distribution {0: 444, 1: 643, 2: 454, 3: 119})')

    # ------------------------------------------------------------------------------------------ G: graded criterion
    section('G. Criterion G (graded log-IVHS): explicit witness on every silent type')
    print('Witness codes per piece: S = sigma-symmetric group (V(U) = V(U^s) as VHS over the whole piece space; constituentwise')
    print('  Hodge numbers equal), Z = H^1_par = 0, D = definite (theta = 0 on both sides; equal total Hodge numbers),')
    print('  R = rigid (no tangent direction; equal total Hodge numbers). Gr_0, Gr_2: rank N = r on both sides.')
    wit = Counter(); straight_ok = 0
    for key in silent:
        A, B = types[key]; code = ''
        for P in (A, B):
            if P['sym']:
                assert sorted(P['hU']) == sorted(P['hS']); code += 'S'
            elif P['zero']: code += 'Z'
            elif P['definite']:
                assert tot(P['hU']) == tot(P['hS']); code += 'D'
            else:
                assert P['hdim'] <= 0 and tot(P['hU']) == tot(P['hS']); code += 'R'
        g = pairs_of[key][0][2]
        rU = dimfix(g) - SUBL[A['J']]['triv'] - SUBL[B['J']]['triv']
        rS = sum(1 for a, b in GX[GC[g]][1] if a == 0) - SUBL[A['J']]['triv'] - SUBL[B['J']]['triv']
        assert rU == rS == key[8]
        straight_ok += 1
        wit[''.join(sorted(code))] += 1
    print('silent types with a criterion-G witness:', straight_ok, 'of', len(silent), '; witness patterns (unordered pieces):',
          dict(sorted(wit.items())))
    assert straight_ok == 1660
    print('=> criterion G rules out 0 of 1660 silent types (asserted: every type has a witness).')

    # ------------------------------------------------------------------------------------------ M: normal weights
    section('M. Criterion M (semisimple local monodromy around S): orders of the node class on silent types')
    om = Counter(GX[key[1]][2] for key in silent)
    stab = Counter(sorted(map(tuple, GX[key[1]][0])) == sorted(map(tuple, GX[key[1]][1])) for key in silent)
    print('order of g_I on silent types:', dict(sorted(om.items())), '; spectrum of g_I sigma-stable (U vs U^s):', dict(stab))
    print('Contact order e divisible by lcm of these orders makes T^e unipotent on both sides: criterion M rules out 0 types.')

    # ------------------------------------------------------------------------------------------ X: gluing criterion
    # ------------------------------------------------------------------------------------------ AV3 part 1: H1 / H2
    section('X. AU-2 criterion X recomputed, then restricted to constituents where (H1) is PROVED / (H2) is not refuted')
    def constrained(P, J):
        if not (P['sym'] and P['hdim'] >= 1): return ()
        return tuple(i + 1 for i, h in enumerate(P['hU']) if h != (0, 0))
    # h^{0,1}-carriers among ALL constituents of Gr_1 (both pieces), U side and U^sigma side
    def carriers(key, side):
        hA, hB = (key[4], key[6]) if side == 'U' else (key[5], key[7])
        return [('A', i + 1, h) for i, h in enumerate(hA) if h[1] > 0] + [('B', i + 1, h) for i, h in enumerate(hB) if h[1] > 0]
    for key in silent:
        for side in ('U', 'S'):
            hs = (key[4] + key[6]) if side == 'U' else (key[5] + key[7])
            assert sum(b for a, b in hs) == 3 - key[8] and sum(a for a, b in hs) == 3 - key[8]
    print('asserted on all 1660 silent types: h^{1,0}(Gr_1) = h^{0,1}(Gr_1) = 3 - r on both sides')
    def h1_ok(key, which, i):
        # (H1) PROVED for constituent i of piece `which` (form used by X: on Gr_1/F^1 = Gr_1^{0,1}):
        # h^{0,1}(psi) = 1 and psi is the only h^{0,1}-carrier of Gr_1 on the U side and there is exactly one on the U^s side.
        cu = carriers(key, 'U'); cs = carriers(key, 'S')
        return len(cu) == 1 and cu[0][0] == which and cu[0][1] == i and cu[0][2][1] == 1 and len(cs) == 1
    def h01(key, which, i): return (key[4] if which == 'A' else key[6])[i - 1][1]
    VARS = ['orig', 'h01pos', 'h1proved']
    def filt(key, which, cons, var):
        if var == 'orig': return cons
        if var == 'h01pos': return tuple(i for i in cons if h01(key, which, i) > 0)
        return tuple(i for i in cons if h1_ok(key, which, i))
    keyset = {}; fine_keys = {v: defaultdict(set) for v in VARS}; orig_cons = {}
    for key in silent:
        if key[8] == 0: continue
        for A, B, g in pairs_of[key]:
            cA0 = constrained(A, A['J']); cB0 = constrained(B, B['J'])
            for v in VARS:
                gk = (A['J'], g, B['J'], filt(key, 'A', cA0, v), filt(key, 'B', cB0, v), key[8])
                keyset.setdefault(gk, len(keyset)); fine_keys[v][key].add(gk)
    KEYS = sorted(keyset)
    print('distinct exact gluing keys over all three variants:', len(KEYS), '; original-variant keys:',
          len(set().union(*fine_keys['orig'].values())))
    subl_used = sorted(set(k[0] for k in KEYS) | set(k[2] for k in KEYS))
    jmap = {j: i + 1 for i, j in enumerate(subl_used)}
    SUBEL = [sorted(v + 1 for v in SUBL[j]['els']) for j in subl_used]
    SUBRF = [sorted(v + 1 for v in SUBL[j]['els'] if v in reflset) for j in subl_used]
    SUBCR = [[min(c['refl']) + 1 for c in SUBL[j]['cons']] for j in subl_used]
    gk_list = [[jmap[k[0]], k[1] + 1, jmap[k[2]], list(k[3]), list(k[4]), k[5]] for k in KEYS]
    code = (GAP_GLUE.replace('ELTS_EXPORT', json.dumps([list(p) for p in EL])).replace('SUBEL_EXPORT', json.dumps(SUBEL))
            .replace('SUBRF_EXPORT', json.dumps(SUBRF)).replace('SUBCR_EXPORT', json.dumps(SUBCR)).replace('KEYS_EXPORT', json.dumps(gk_list)))
    out = gap_run(code, 'glue')
    res = []
    for line in out:
        if line.startswith('GLUECHECK'): print(line); assert line.count('true') == 3
        if line.startswith('GLUE '): res.append(json.loads(line[5:]))
    assert len(res) == len(KEYS)
    RES = {k: res[i] for i, k in enumerate(KEYS)}
    for k in KEYS: assert RES[k][0] == k[5]
    def classify(v):
        co = {}
        for key in silent:
            if key[8] == 0: co[key] = 'r=0'; continue
            oks = set(RES[gk][3] for gk in fine_keys[v][key])
            co[key] = 'matched' if oks == {True} else ('obstructed' if oks == {False} else 'mixed')
        return co
    CO = {v: classify(v) for v in VARS}
    for v in VARS:
        print('variant %-9s' % v, dict(sorted(Counter(CO[v].values()).items())),
              '; obstructed by r:', dict(sorted(Counter(k[8] for k in silent if CO[v][k] == 'obstructed').items())))
    assert Counter(CO['orig'].values()) == Counter({'r=0': 444, 'matched': 983, 'mixed': 137, 'obstructed': 96})
    print('asserted: variant orig reproduces AU-2 (96 obstructed / 137 mixed / 983 matched / 444 r=0)')
    obs96 = [k for k in silent if CO['orig'][k] == 'obstructed']
    # relevant constrained constituents (pi_psi(K) != 0) on the original keys
    def relevant(key):
        out = set()
        for gk in fine_keys['orig'][key]:
            cons = [('A', p) for p in gk[3]] + [('B', p) for p in gk[4]]
            for q in RES[gk][4]: out.add(cons[q - 1])
        return out
    stat = Counter(); rows = []
    for key in obs96:
        rel = relevant(key)
        vac = sorted(c for c in rel if h01(key, *c) == 0)
        h1 = sorted(c for c in rel if h1_ok(key, *c))
        h1all = bool(rel) and len(h1) == len(rel)
        stat['some relevant constituent has h01 = 0 (H2 FAILS for it)'] += bool(vac)
        stat['all relevant constituents have h01 = 0'] += (len(vac) == len(rel))
        stat['H1 PROVED for every relevant constituent'] += h1all
        stat['H1 PROVED for some relevant constituent'] += bool(h1)
        stat['still obstructed using only h01>0 constituents'] += CO['h01pos'][key] == 'obstructed'
        stat['still obstructed using only H1-PROVED constituents'] += CO['h1proved'][key] == 'obstructed'
        rows.append((key, sorted(rel), vac, h1, CO['h01pos'][key], CO['h1proved'][key]))
    print()
    print('On the 96 AU-2 X-obstructed types:', dict(sorted(stat.items())))
    print('Per type: k | g-class | A cls | B cls | r | hU(A) | hU(B) | relevant constrained (piece,idx) | h01=0 among them |'
          ' H1-PROVED among them | verdict(h01>0 only) | verdict(H1-proved only)')
    for key, rel, vac, h1, v1, v2 in rows:
        print('  k=%d g=c%d A=%s B=%s r=%d hA=%s hB=%s rel=%s vac=%s h1=%s | %s | %s' % (key[0], key[1], gname(key[2]), gname(key[3]),
              key[8], key[4], key[6], rel, vac, h1, v1, v2))

    # ------------------------------------------------------------------------------------------ AV3 part 2: R6
    section('R6. Two-node strata: chains A - C - B, k_A + k_C + k_B = 12, k_A, k_B >= 2, k_C >= 1 (dim 7)')
    an5out = 'research/experiments/an5-divisor-boundary.out'
    import hashlib, re, ast
    raw = open(an5out, 'rb').read(); print('read', an5out, 'sha256', hashlib.sha256(raw).hexdigest())
    clsnum = {}; PK = {}; nocert = set()
    for line in raw.decode().split('\n'):
        mm = re.match(r'  (P\d+) group (\S+)\(#(\d+)\)\s+m=(\d+)\s+node c(\d+)\s+\(order \d+\) Hodge U (.*) U\^s (.*) VHS-dim', line)
        if mm:
            PK[mm.group(1)] = (int(mm.group(3)), int(mm.group(4)), int(mm.group(5)), ast.literal_eval(mm.group(6)), ast.literal_eval(mm.group(7)))
        mm = re.match(r'  NOCERT (P\d+)', line)
        if mm: nocert.add(mm.group(1))
    assert len(PK) == 155 and len(nocert) == 19
    CERT = set(v for n, v in PK.items() if n not in nocert); TESTED = set(PK.values())
    print('AN-5 active piece types parsed: 155 ; certified (one component each): %d' % len(CERT))
    def pkey(P): return (P['cls'], P['m'], P['nodecls'], P['hU'], P['hS'])
    def pstatus(P):
        if not active(P): return 'silent'
        k = pkey(P)
        return 'cert' if k in CERT else ('nocert' if k in TESTED else 'untested')
    OUT = {}
    for m in range(2, 10):
        d = defaultdict(set)
        for st in states[m]:
            P = piece(m, st, inv[st[1]]); d[pkey(P) + (pstatus(P),)].add((st[1], SUPS[st[0]]))
        OUT[m] = d
    MID = {}
    for m in range(1, 9):
        d = defaultdict(set)
        for st in states[m]: d[st[1]].add(SUPS[st[0]])
        MID[m] = d
    R6 = {}
    for kA in range(2, 10):
        for kB in range(kA, 11 - kA):
            kC = 12 - kA - kB
            if kC < 1: continue
            for ka, sa in OUT[kA].items():
                for kb, sb in OUT[kB].items():
                    if kA == kB and kb < ka: continue
                    ok = False
                    for pA, mA in sa:
                        for pB, mB in sb:
                            mAB = mA & mB
                            q = MT[inv[pA]][inv[pB]]
                            for mC in MID[kC].get(q, ()):
                                if not (mAB & mC): ok = True; break
                            if ok: break
                        if ok: break
                    if ok: R6[(kA, kC, kB, ka, kb)] = True
    log('R6 enumeration done')
    def verdict6(t):
        s = (t[3][-1], t[4][-1])
        if 'cert' in s: return 'EXCLUDED (outer certified active piece; R5 caveat)'
        if 'nocert' in s or 'untested' in s: return 'RESIDUAL: outer active piece uncertified'
        return 'RESIDUAL: both outer pieces silent'
    V6 = Counter(verdict6(t) for t in R6)
    print('R6 outer types (k_A, k_C, k_B, A-piece key, B-piece key; up to chain reversal) realised by a middle block that')
    print('  closes the product and jointly generates G27:', len(R6))
    print('R6 verdicts:', dict(sorted(V6.items())))
    print('R6 by (k_A,k_C,k_B):')
    byk = defaultdict(Counter)
    for t in R6: byk[t[:3]][verdict6(t).split(':')[0].split(' ')[0]] += 1
    for kk in sorted(byk): print('  ', kk, dict(sorted(byk[kk].items())))
    print('outer-piece status counts over R6 types:', dict(sorted(Counter(tuple(sorted((t[3][-1], t[4][-1]))) for t in R6).items())))
    assert sum(V6.values()) == len(R6)

    section('SUMMARY')
    print('H1/H2 on the 96:', dict(sorted(stat.items())))
    print('X variants (obstructed on all pairs):', {v: Counter(CO[v].values())['obstructed'] for v in VARS})
    print('R6:', len(R6), 'outer types;', dict(sorted(V6.items())))
    log('done')

if __name__ == '__main__':
    main()
