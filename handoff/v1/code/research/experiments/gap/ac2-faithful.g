# AC.2 faithful enumeration for K = Q(sqrt-2).
# Run (from the repo root):
#   ~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ac2-faithful.g > research/experiments/gap/ac2-faithful.out 2> research/experiments/gap/ac2-faithful.err
# Writes research/experiments/gap/ac2-faithful-2.txt, read by research/experiments/ac2-disc.py.
#
# Why: every survivor (G, data) of ac2-search.g has the same discriminant class as its faithful
# reduction (Gbar = G/ker chi, image data), see research/state/ac-run.md. A survivor needs 8 | |G|
# and an inert prime of Q(sqrt-2) (5, 7, 13, ...) dividing |G| <= 168, so |G| is one of
# 40, 56, 80, 104, 112, 120, 160, 168 and |Gbar| divides one of these with 8 | |Gbar|.
# This script lists every Weil datum (Chevalley-Weil multiplicity 6, K-signature (3,3)) for every
# faithful irreducible chi with value field Q(sqrt-2) on every such Gbar, with a witness tuple.
LoadPackage("wedderga");
Reset(GlobalRandomSource, 20261219); Reset(GlobalMersenneTwister, 20261219);
TRIES := 3000; CAP := 2000000;
SURV_ORDERS := [40, 56, 80, 104, 112, 120, 160, 168];
ORDERS := Filtered([1 .. 168], m -> m mod 8 = 0 and ForAny(SURV_ORDERS, s -> s mod m = 0));
OUT := "research/experiments/gap/ac2-faithful-2.txt";
PrintTo(OUT, "");
K := Field(Rationals, [Sqrt(-2)]); dK := 2;
nGroups := 0; nChars := 0; nData := 0; nCount := 0; nNoGen := 0; nReal := 0; nUnver := 0;
RatPair := q -> [NumeratorRat(q), DenominatorRat(q)];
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
Print("ORDERS=", ORDERS, "\n");
for n in ORDERS do
  for i in [1 .. NumberSmallGroups(n)] do
    G := SmallGroup(n, i); nGroups := nGroups + 1;
    tbl := CharacterTable(G); irr := Irr(tbl); ncl := NrConjugacyClasses(tbl);
    ords := OrdersClassRepresentatives(tbl); sizes := SizesConjugacyClasses(tbl); ccl := ConjugacyClasses(tbl);
    els := fail; done := [];
    for idx in [1 .. Length(irr)] do
      chi := irr[idx]; vals := ValuesOfClassFunction(chi);
      if ForAll(vals, IsRat) or not ForAll(vals, v -> v in K) then continue; fi;
      if ClassPositionsOfKernel(chi) <> [1] then continue; fi;            # faithful
      if ComplexConjugate(chi) in done then continue; fi;
      Add(done, chi); nChars := nChars + 1;
      d := vals[1]; schur := SchurIndexByCharacter(Rationals, G, chi);
      eig := List([1 .. ncl], c -> EigenvaluesChar(tbl, chi, c));
      w := List([1 .. ncl], c -> d - eig[c][ords[c]]);
      nu := List([1 .. ncl], c -> Sum([1 .. ords[c]], j -> eig[c][j] * ((j mod ords[c]) / ords[c])));
      cl := Filtered([2 .. ncl], c -> w[c] >= 1);
      ms := Multisets(cl, List(cl, c -> w[c]), 6 + 2 * d, CAP);
      S := fail;
      for sub in List(ConjugacyClassesSubgroups(G), Representative) do
        if ScalarProduct(RestrictedClassFunction(chi, sub), TrivialCharacter(sub)) = 1 then
          if S = fail or Size(sub) > Size(S) then S := sub; fi;
        fi;
      od;
      cData := 0; cCount := 0; cReal := 0;
      for M in ms.list do
        r := Length(M);
        if r < 3 or -d + Sum(M, c -> nu[c]) <> 3 then continue; fi;
        cData := cData + 1;
        cnt := Product(M, c -> sizes[c]) / n * Sum(irr, psi -> Product(M, c -> psi[c]) / psi[1]^(r - 2));
        if cnt = 0 then continue; fi;
        cCount := cCount + 1;
        if Size(NormalClosure(G, Subgroup(G, List(M, c -> Representative(ccl[c]))))) < n then
          nNoGen := nNoGen + 1; continue;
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
          Print("UNVERIFIED id=", IdGroup(G), " chi=", idx, " deg=", d, " classes=", M, " count=", cnt, "\n");
          continue;
        fi;
        cReal := cReal + 1;
        if els = fail then els := AsSSortedList(G); mt := List(els, x -> List(els, y -> Position(els, x * y))); fi;
        Sl := []; if S <> fail then Sl := List(AsSSortedList(S), x -> Position(els, x)); fi;
        AppendTo(OUT, "{\"field\": \"Q(sqrt-2)\", \"dK\": 2, \"id\": ", IdGroup(G), ", \"chi\": ", idx,
          ", \"deg\": ", d, ", \"classes\": ", M, ", \"from\": ", IdGroup(G),
          ", \"tuple\": ", List(witness, x -> Position(els, x)), ", \"S\": ", Sl,
          ", \"chi_re\": ", List(els, h -> RatPair((h^chi + ComplexConjugate(h^chi)) / 2)),
          ", \"chi_im\": ", List(els, h -> RatPair((h^chi - ComplexConjugate(h^chi)) / (2 * Sqrt(-dK)))),
          ", \"mult\": ", mt, "}\n");
      od;
      nData := nData + cData; nCount := nCount + cCount; nReal := nReal + cReal;
      Print("FAITHFUL id=", IdGroup(G), " chi=", idx, " deg=", d, " schur=", schur, " multisets_capped=", ms.over,
            " weil_data=", cData, " with_tuples=", cCount, " realized=", cReal, " has_S=", S <> fail, "\n");
    od;
  od;
od;
Print("TOTAL groups_scanned=", nGroups, " faithful_K_characters=", nChars, " weil_data=", nData,
      " with_product_one_tuples=", nCount, " in_proper_normal_subgroup=", nNoGen,
      " realized=", nReal, " unverified=", nUnver, "\n");
QUIT;
