# AD.1(a): exact decision for the AC.2 data without a witness (Q(sqrt-7) only).
# Run (from the repo root):
#   ~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ad1a-unverified.g > research/experiments/gap/ad1a-unverified.out 2> research/experiments/gap/ad1a-unverified.err
# The main loop is the AC.2 search (research/experiments/gap/ac2-search.g with FIELDNO = 1), unchanged, so that it
# reproduces the same random stream, the same survivors and the same 377 data without a witness. Those data are
# stored and decided only after the loop ends: the number of generating tuples with product 1 is computed exactly
# by Moebius inversion over the subgroup lattice (TableOfMarks, MoebiusTom) and the Frobenius formula in each
# subgroup. If it is positive, a witness is found by exhaustive search with x_1 fixed to the class representative.
# Writes research/experiments/gap/ad1a-reduced-1.txt (main loop, should equal the AC.2 file) and
# research/experiments/gap/ad1a-new-1.txt (reductions of newly realized data with a new key).
FIELDNO := 1;
LoadPackage("wedderga");
Reset(GlobalRandomSource, 20261219); Reset(GlobalMersenneTwister, 20261219);
BOUND := 168; TRIES := 3000; CAP := 2000000;
OUT := "research/experiments/gap/ad1a-reduced-1.txt"; OUTNEW := "research/experiments/gap/ad1a-new-1.txt";
PrintTo(OUTNEW, "");
pending := []; sample := [];
PrintTo(OUT, "");
K7 := Field(Rationals, [Sqrt(-7)]); K2 := Field(Rationals, [Sqrt(-2)]);
FIELDS := [ rec(name := "Q(sqrt-7)", dK := 7, K := K7, divisor := 7, inert := p -> Legendre(-7, p) = -1),
            rec(name := "Q(sqrt-2)", dK := 2, K := K2, divisor := 8, inert := p -> Legendre(-2, p) = -1) ];
FIELDS := [FIELDS[FIELDNO]];
nGroups := 0; nChars := 0; nData := 0; nCount := 0; nSurvClasses := 0; nRealized := 0; nUnver := 0; nNoGen := 0;
seenKeys := [];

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

# Faithful reduction of (G, chi): data shared by all survivors of this character.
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

for F in FIELDS do
 for n in [1 .. BOUND] do
  if n mod F.divisor <> 0 or not ForAny(PrimeDivisors(n), F.inert) then continue; fi;
  for i in [1 .. NumberSmallGroups(n)] do
    G := SmallGroup(n, i); nGroups := nGroups + 1;
    tbl := CharacterTable(G); irr := Irr(tbl); ncl := NrConjugacyClasses(tbl);
    ords := OrdersClassRepresentatives(tbl); sizes := SizesConjugacyClasses(tbl);
    nsubs := ClassPositionsOfNormalSubgroups(tbl); ccl := ConjugacyClasses(tbl);
    done := [];
    for chi in irr do
      vals := ValuesOfClassFunction(chi);
      if ForAll(vals, IsRat) or not ForAll(vals, v -> v in F.K) then continue; fi;
      if ComplexConjugate(chi) in done then continue; fi;
      Add(done, chi); nChars := nChars + 1;
      d := vals[1];
      schur := SchurIndexByCharacter(Rationals, G, chi);
      eig := List([1 .. ncl], c -> EigenvaluesChar(tbl, chi, c));
      w := List([1 .. ncl], c -> d - eig[c][ords[c]]);
      nu := List([1 .. ncl], c -> Sum([1 .. ords[c]], j -> eig[c][j] * ((j mod ords[c]) / ords[c])));
      cl := Filtered([2 .. ncl], c -> w[c] >= 1);
      ms := Multisets(cl, List(cl, c -> w[c]), 6 + 2 * d, CAP);
      cData := 0; cCount := 0; cSurv := 0; cReal := 0; red := fail;
      for M in ms.list do
        r := Length(M);
        if r < 3 or -d + Sum(M, c -> nu[c]) <> 3 then continue; fi;      # K-signature (3,3)
        cData := cData + 1;
        cnt := Product(M, c -> sizes[c]) / n * Sum(irr, psi -> Product(M, c -> psi[c]) / psi[1]^(r - 2));
        if cnt = 0 then continue; fi;
        cCount := cCount + 1;
        mult := List(irr, psi -> -2 * psi[1] + Sum(M, c -> psi[1] - EigenvaluesChar(tbl, psi, c)[ords[c]]));
        comp := Filtered([2 .. Length(irr)], k -> irr[k] <> chi and irr[k] <> ComplexConjugate(chi) and mult[k] > 0);
        surv := [];
        for p in Filtered(PrimeDivisors(n), F.inert) do
          pcl := Filtered([2 .. ncl], c -> IsPrimePowerInt(ords[c]) and ords[c] mod p = 0);
          acts := ForAny(comp, k -> not IsSubset(ClassPositionsOfKernel(irr[k]), pcl));
          carried := ForAny(nsubs, N -> Sum(N, c -> sizes[c]) mod p <> 0
                     and ForAll(comp, k -> IsSubset(ClassPositionsOfKernel(irr[k]), N))
                     and Sum(N, c -> sizes[c] * chi[c]) = 0);
          if acts and not carried then Add(surv, p); fi;
        od;
        if surv = [] then continue; fi;
        cSurv := cSurv + 1;
        # exact necessary condition: the classes must not all lie in a proper normal subgroup
        if Size(NormalClosure(G, Subgroup(G, List(M, c -> Representative(ccl[c]))))) < n then
          nNoGen := nNoGen + 1;
          continue;
        fi;
        witness := fail;
        for t in [1 .. TRIES] do
          Mp := Permuted(M, Random(SymmetricGroup(r)));
          xs := List([1 .. r - 1], k -> Random(ccl[Mp[k]]));
          lastel := Inverse(Product(xs));
          if lastel in ccl[Mp[r]] and Size(Subgroup(G, Concatenation(xs, [lastel]))) = n then
            witness := Concatenation(xs, [lastel]); break;
          fi;
        od;
        if witness = fail then
          nUnver := nUnver + 1;
          Print("UNVERIFIED n=", n, " id=", IdGroup(G), " field=", F.name, " deg=", d, " classes=", M,
                " count=", cnt, " inert_primes=", surv, "\n");
          Add(pending, rec(G := G, ccl := ccl, chi := chi, chiIdx := Position(irr, chi), M := ShallowCopy(M),
                           n := n, d := d, cnt := cnt, schur := schur, surv := surv));
          continue;
        fi;
        cReal := cReal + 1;
        if cReal <= 2 then Add(sample, rec(G := G, ccl := ccl, M := ShallowCopy(M), witness := witness)); fi;
        if red = fail then red := Reduction(G, chi, F.dK); fi;
        img := List(witness, x -> Image(red.hom, x));
        rcls := SortedList(List(img, x -> PositionProperty(ConjugacyClasses(red.tblS), c -> x in c)));
        key := [red.id, red.idx, rcls];
        Print("SURVIVOR n=", n, " id=", IdGroup(G), " field=", F.name, " deg=", d, " schur=", schur,
              " r=", r, " orders=", List(M, c -> ords[c]), " inert_primes=", surv,
              " reduced_key=", key, "\n");
        if not key in seenKeys then
          Add(seenKeys, key);
          AppendTo(OUT, "{\"field\": \"", F.name, "\", \"dK\": ", F.dK, ", \"id\": ", red.id,
            ", \"chi\": ", red.idx, ", \"deg\": ", d, ", \"classes\": ", rcls,
            ", \"from\": ", IdGroup(G), ", \"tuple\": ", List(img, x -> Position(red.els, x)),
            ", \"S\": ", SList(red),
            ", \"chi_re\": ", List(red.els, h -> RatPair((h^red.chiS + ComplexConjugate(h^red.chiS)) / 2)),
            ", \"chi_im\": ", List(red.els, h -> RatPair((h^red.chiS - ComplexConjugate(h^red.chiS)) / (2 * Sqrt(-F.dK)))),
            ", \"mult\": ", red.mt, "}\n");
        fi;
      od;
      nData := nData + cData; nCount := nCount + cCount; nSurvClasses := nSurvClasses + cSurv; nRealized := nRealized + cReal;
      Print("CHAR n=", n, " id=", IdGroup(G), " field=", F.name, " deg=", d, " schur=", schur,
            " multisets_capped=", ms.over, " weil_data=", cData, " with_tuples=", cCount,
            " survivor_class_data=", cSurv, " realized_survivors=", cReal, "\n");
    od;
  od;
 od;
od;
Print("TOTAL groups_scanned=", nGroups, " K_characters=", nChars, " weil_branch_data=", nData,
      " with_product_one_tuples=", nCount, " survivor_class_data=", nSurvClasses,
      " realized_survivors=", nRealized, " unverified=", nUnver, " in_proper_normal_subgroup=", nNoGen,
      " distinct_reductions=", Length(seenKeys), "\n");
Read("research/experiments/gap/ad1a-post.g");
QUIT;
