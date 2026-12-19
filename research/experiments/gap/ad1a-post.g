# AD.1(a) post-processing, read at the end of research/experiments/gap/ad1a-unverified.g.
# Uses: pending (data without a witness), sample (realized data with witnesses), seenKeys, Reduction, RatPair, SList, OUTNEW.

# Exact number of r-tuples (x_1..x_r), x_j in the G-class ccl[M[j]], with x_1...x_r = 1 and <x_1..x_r> = G:
#   sum over subgroups H of mu(H, G) * N(H),   N(H) = (1/|H|) sum_{psi in Irr(H)} psi(1)^(2-r) prod_j S_j(psi),
#   S_j(psi) = sum of psi over the elements of H lying in ccl[M[j]].
groupData := [];
GroupInfo := function(G, ccl)
  local key, pos, tom, mu, lens, subs, k, H, tblH, irrH, clH, fus, sizesH;
  key := IdGroup(G);
  pos := PositionProperty(groupData, x -> x.key = key);
  if pos <> fail then return groupData[pos]; fi;
  tom := TableOfMarks(G); mu := MoebiusTom(tom).mu; lens := LengthsTom(tom);
  subs := [];
  for k in [1 .. Length(lens)] do
    if IsBound(mu[k]) and mu[k] <> 0 then
      H := RepresentativeTom(tom, k);
      tblH := CharacterTable(H); irrH := Irr(tblH); clH := ConjugacyClasses(tblH);
      fus := List(clH, c -> PositionProperty(ccl, d -> Representative(c) in d));
      sizesH := List(clH, Size);
      Add(subs, rec(mu := mu[k], len := lens[k], size := Size(H), irr := irrH, fus := fus, sizes := sizesH));
    fi;
  od;
  Add(groupData, rec(key := key, subs := subs, order := Size(G)));
  return groupData[Length(groupData)];
end;

ExactGenCount := function(G, ccl, M)
  local info, r, total, s, S, NH;
  info := GroupInfo(G, ccl); r := Length(M); total := 0;
  for s in info.subs do
    S := List(M, c -> List(s.irr, psi -> Sum(Filtered([1 .. Length(s.fus)], t -> s.fus[t] = c),
                                             t -> s.sizes[t] * psi[t])));
    NH := Sum([1 .. Length(s.irr)], p -> s.irr[p][1]^(2 - r) * Product([1 .. r], j -> S[j][p])) / s.size;
    total := total + s.mu * s.len * NH;
  od;
  return total;
end;

BruteGenCount := function(G, ccl, M)
  local r, lists, total, tup, x, lastel;
  r := Length(M); lists := List([1 .. r - 1], j -> AsList(ccl[M[j]])); total := 0;
  for tup in Cartesian(lists) do
    lastel := Inverse(Product(tup));
    if lastel in ccl[M[r]] and Size(Subgroup(G, Concatenation(tup, [lastel]))) = Size(G) then
      total := total + 1;
    fi;
  od;
  return total;
end;

FindWitness := function(G, ccl, M, cap)
  local r, lists, idx, count, tup, lastel, j;
  r := Length(M);
  lists := Concatenation([[Representative(ccl[M[1]])]], List([2 .. r - 1], j -> AsList(ccl[M[j]])));
  idx := List(lists, l -> 1); count := 0;
  while true do
    count := count + 1;
    if count > cap then return "capped"; fi;
    tup := List([1 .. r - 1], j -> lists[j][idx[j]]);
    lastel := Inverse(Product(tup));
    if lastel in ccl[M[r]] and Size(Subgroup(G, Concatenation(tup, [lastel]))) = Size(G) then
      return Concatenation(tup, [lastel]);
    fi;
    j := r - 1;
    while j >= 1 do
      idx[j] := idx[j] + 1;
      if idx[j] <= Length(lists[j]) then break; fi;
      idx[j] := 1; j := j - 1;
    od;
    if j = 0 then return fail; fi;
  od;
end;

# --- validation of ExactGenCount -------------------------------------------------------------
nSample := 0;
for s in sample do
  N := ExactGenCount(s.G, s.ccl, s.M);
  if N < 1 then Error("exact count < 1 for a realized datum"); fi;
  nSample := nSample + 1;
od;
nBrute := 0; BRUTECAP := 30000;
for s in Concatenation(sample, pending) do
  if Product(s.M{[1 .. Length(s.M) - 1]}, c -> Size(s.ccl[c])) <= BRUTECAP then
    if BruteGenCount(s.G, s.ccl, s.M) <> ExactGenCount(s.G, s.ccl, s.M) then
      Error("exact and brute-force generating counts differ");
    fi;
    nBrute := nBrute + 1;
  fi;
od;
Print("AD1A_VALIDATION realized_sample_checked=", nSample, " brute_force_agreements=", nBrute,
      " (brute force where the first r-1 class sizes multiply to <= ", BRUTECAP, ")\n");

# --- decisions ---------------------------------------------------------------------------------
nNot := 0; nReal := 0; nCapped := 0; nNewKey := 0; CAPW := 2000000;
for k in [1 .. Length(pending)] do
  s := pending[k];
  N := ExactGenCount(s.G, s.ccl, s.M);
  if N = 0 then
    nNot := nNot + 1;
    Print("DECIDE ", k, " id=", IdGroup(s.G), " chi=", s.chiIdx, " deg=", s.d, " classes=", s.M,
          " product_one_tuples=", s.cnt, " generating_tuples=0 status=not_realizable\n");
    continue;
  fi;
  wit := FindWitness(s.G, s.ccl, s.M, CAPW);
  if wit = fail then Error("positive exact count but exhaustive search found nothing"); fi;
  if wit = "capped" then
    nCapped := nCapped + 1;
    Print("DECIDE ", k, " id=", IdGroup(s.G), " chi=", s.chiIdx, " deg=", s.d, " classes=", s.M,
          " generating_tuples=", N, " status=realizable_witness_search_capped\n");
    continue;
  fi;
  nReal := nReal + 1;
  red2 := Reduction(s.G, s.chi, 7);
  img := List(wit, x -> Image(red2.hom, x));
  rcls := SortedList(List(img, x -> PositionProperty(ConjugacyClasses(red2.tblS), c -> x in c)));
  key := [red2.id, red2.idx, rcls];
  isNew := not key in seenKeys;
  Print("DECIDE ", k, " id=", IdGroup(s.G), " chi=", s.chiIdx, " deg=", s.d, " schur=", s.schur, " classes=", s.M,
        " generating_tuples=", N, " status=realized reduced_key=", key, " new_key=", isNew, "\n");
  if isNew then
    nNewKey := nNewKey + 1; Add(seenKeys, key);
    AppendTo(OUTNEW, "{\"field\": \"Q(sqrt-7)\", \"dK\": 7, \"id\": ", red2.id,
      ", \"chi\": ", red2.idx, ", \"deg\": ", s.d, ", \"classes\": ", rcls,
      ", \"from\": ", IdGroup(s.G), ", \"tuple\": ", List(img, x -> Position(red2.els, x)),
      ", \"S\": ", SList(red2),
      ", \"chi_re\": ", List(red2.els, h -> RatPair((h^red2.chiS + ComplexConjugate(h^red2.chiS)) / 2)),
      ", \"chi_im\": ", List(red2.els, h -> RatPair((h^red2.chiS - ComplexConjugate(h^red2.chiS)) / (2 * Sqrt(-7)))),
      ", \"mult\": ", red2.mt, "}\n");
  fi;
od;
Print("AD1A total=", Length(pending), " not_realizable=", nNot, " realized=", nReal,
      " realizable_capped=", nCapped, " new_reduced_keys=", nNewKey, "\n");
