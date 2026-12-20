# Functions for research/experiments/gap/ad1b-faithful.g (Phase AD.1(b)).
# Multisets, RatPair, SList and Reduction are copied unchanged from research/experiments/gap/ac2-search.g.
# GroupInfo, ExactGenCount, BruteGenCount and FindWitness compute the same quantities as in
# research/experiments/gap/ad1a-post.g; GroupInfo here also caches, for every subgroup H with mu(H,G) <> 0,
# the sums S_c(psi) = sum of psi over the elements of H in the G-class c, for all classes c at once.

Multisets := function(cl, w, target, cap)
  local res, rec_, over;
  res := []; over := false;
  rec_ := function(start, rest, acc)
    local k;
    if over then return; fi;
    if rest = 0 then Add(res, ShallowCopy(acc)); if Length(res) > cap then over := true; fi; return; fi;
    for k in [start .. Length(cl)] do
      if w[k] <= rest then Add(acc, cl[k]); rec_(k, rest - w[k], acc); Remove(acc); fi;
    od;
  end;
  rec_(1, target, []);
  return rec(list := res, over := over);
end;

RatPair := q -> [NumeratorRat(q), DenominatorRat(q)];
SList := function(red)
  if red.S = fail then return []; fi;
  return List(AsSSortedList(red.S), x -> Position(red.els, x));
end;

Reduction := function(G, chi, dK)
  local N, hom, Q, id, Gs, iso, tblS, irrS, els, chiS, idx, sub, S, mt, vals;
  N := KernelOfCharacter(chi);
  hom := NaturalHomomorphismByNormalSubgroup(G, N);
  Q := Image(hom); id := IdGroup(Q); Gs := SmallGroup(id);
  iso := IsomorphismGroups(Q, Gs);
  tblS := CharacterTable(Gs); irrS := Irr(tblS);
  els := AsSSortedList(Gs);
  vals := List(ConjugacyClasses(tblS), c -> chi[PositionProperty(ConjugacyClasses(CharacterTable(G)),
                 cc -> PreImagesRepresentative(CompositionMapping(iso, hom), Representative(c)) in cc)]);
  idx := Position(irrS, ClassFunction(tblS, vals));
  chiS := irrS[idx];
  S := fail;
  for sub in List(ConjugacyClassesSubgroups(Gs), Representative) do
    if ScalarProduct(RestrictedClassFunction(chiS, sub), TrivialCharacter(sub)) = 1 then
      if S = fail or Size(sub) > Size(S) then S := sub; fi;
    fi;
  od;
  mt := List(els, x -> List(els, y -> Position(els, x * y)));
  return rec(hom := CompositionMapping(iso, hom), id := id, Gs := Gs, tblS := tblS, idx := idx, chiS := chiS,
             els := els, S := S, mt := mt, dK := dK, kernelSize := Size(N));
end;

# Exact number of r-tuples (x_1..x_r), x_j in the G-class ccl[M[j]], with x_1...x_r = 1 and <x_1..x_r> = G:
#   sum over subgroups H of mu(H, G) * N(H),   N(H) = (1/|H|) sum_{psi in Irr(H)} psi(1)^(2-r) prod_j S_{M[j]}(psi).
groupData := [];
GroupInfo := function(G, ccl)
  local key, pos, tom, mu, lens, subs, k, H, tblH, irrH, clH, fus, sizesH, SV;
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
      SV := List([1 .. Length(ccl)], c -> List(irrH, psi -> Sum(Filtered([1 .. Length(clH)], t -> fus[t] = c),
                                                            t -> sizesH[t] * psi[t])));
      Add(subs, rec(mu := mu[k], len := lens[k], size := Size(H), degs := List(irrH, psi -> psi[1]), SV := SV));
    fi;
  od;
  Add(groupData, rec(key := key, subs := subs, order := Size(G)));
  return groupData[Length(groupData)];
end;

ExactGenCount := function(G, ccl, M)
  local info, r, total, s, NH;
  info := GroupInfo(G, ccl); r := Length(M); total := 0;
  for s in info.subs do
    NH := Sum([1 .. Length(s.degs)], p -> s.degs[p]^(2 - r) * Product(M, c -> s.SV[c][p])) / s.size;
    total := total + s.mu * s.len * NH;
  od;
  return total;
end;

BruteGenCount := function(G, ccl, M)
  local r, lists, total, tup, lastel;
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
