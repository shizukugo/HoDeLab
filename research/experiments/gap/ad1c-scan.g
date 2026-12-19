# AD.1 close (AD.1a): faithful scan with exact realizability, every realizable datum recorded.
# Mirrors research/experiments/gap/ac2-faithful.g, but for every order n <= 168 with 7 | n (FIELDNO 1, Q(sqrt-7))
# or 8 | n (FIELDNO 2, Q(sqrt-2)), and with realizability decided exactly (no random test as the final word).
# Run (from the repo root), one process per field:
#   ~/opt/gap-4.14.0/gap -q -b -c 'FIELDNO := 1;' research/experiments/gap/ad1c-scan.g > research/experiments/gap/ad1c-scan-1.out 2> /dev/null
#   ~/opt/gap-4.14.0/gap -q -b -c 'FIELDNO := 2;' research/experiments/gap/ad1c-scan.g > research/experiments/gap/ad1c-scan-2.out 2> /dev/null
#   then gzip -9 research/experiments/gap/ad1c-scan-1.txt research/experiments/gap/ad1c-scan-2.txt (committed as .txt.gz)
# Writes research/experiments/gap/ad1c-scan-<FIELDNO>.txt: one record per realizable Weil datum, in the format read by
# research/experiments/ac2-disc.py ("S": [] when no subgroup has dim rho^S = 1, which ac2-disc reports as not computed).
# Output lines: CLASSMAP (class position of every element of AsSSortedList(G)), CHAR (one per faithful K-character),
# DATUM (one per Weil datum: classes, product-one count, exact generating count, record number or -), TOTAL.
# Exact count of generating product-one tuples: Moebius inversion over the subgroup lattice with the Frobenius count in
# each subgroup (ExactGenCount in research/experiments/gap/ad1-lib.g); checked against brute force where the first r-1
# class sizes multiply to at most BRUTECAP. Schur index: wedderga's value is printed, and index 1 is certified
# independently by a subgroup S with dim rho^S = 1 (the Schur index divides that multiplicity).
LoadPackage("wedderga");
Read("research/experiments/gap/ad1-lib.g");
Reset(GlobalRandomSource, 20261222); Reset(GlobalMersenneTwister, 20261222);
BOUND := 168; CAP := 2000000; TRIES := 300; CAPW := 50000000; BRUTECAP := 30000;
K7 := Field(Rationals, [Sqrt(-7)]); K2 := Field(Rationals, [Sqrt(-2)]);
FIELDS := [ rec(name := "Q(sqrt-7)", dK := 7, K := K7, divisor := 7),
            rec(name := "Q(sqrt-2)", dK := 2, K := K2, divisor := 8) ];
F := FIELDS[FIELDNO];
OUT := Concatenation("research/experiments/gap/ad1c-scan-", String(FIELDNO), ".txt");
PrintTo(OUT, "");
nGroups := 0; nChars := 0; nData := 0; nCount := 0; nReal := 0; nNot := 0; nRec := 0; nBrute := 0;
nRealCert := 0; nRealUncert := 0;

for n in [1 .. BOUND] do
  if n mod F.divisor <> 0 then continue; fi;
  for i in [1 .. NumberSmallGroups(n)] do
    G := SmallGroup(n, i); nGroups := nGroups + 1;
    tbl := CharacterTable(G); irr := Irr(tbl); ncl := NrConjugacyClasses(tbl);
    ords := OrdersClassRepresentatives(tbl); sizes := SizesConjugacyClasses(tbl); ccl := ConjugacyClasses(tbl);
    els := fail; done := [];
    for idx in [1 .. Length(irr)] do
      chi := irr[idx]; vals := ValuesOfClassFunction(chi);
      if ForAll(vals, IsRat) or not ForAll(vals, v -> v in F.K) then continue; fi;
      if ClassPositionsOfKernel(chi) <> [1] then continue; fi;            # faithful
      if ComplexConjugate(chi) in done then continue; fi;
      Add(done, chi); nChars := nChars + 1;
      if els = fail then
        els := AsSSortedList(G);
        mt := List(els, x -> List(els, y -> Position(els, x * y)));
        cmap := List(els, x -> PositionProperty(ccl, c -> x in c));
        Print("CLASSMAP id=", IdGroup(G), " map=", cmap, "\n");
      fi;
      d := vals[1];
      schur := SchurIndexByCharacter(Rationals, G, chi);
      eig := List([1 .. ncl], c -> EigenvaluesChar(tbl, chi, c));
      w := List([1 .. ncl], c -> d - eig[c][ords[c]]);
      nu := List([1 .. ncl], c -> Sum([1 .. ords[c]], j -> eig[c][j] * ((j mod ords[c]) / ords[c])));
      cl := [2 .. ncl];
      if ForAny(cl, c -> w[c] < 1) then Error("faithful character with a nontrivial class fixing rho"); fi;
      ms := Multisets(cl, List(cl, c -> w[c]), 6 + 2 * d, CAP);
      if ms.over then Error("multiset cap reached"); fi;
      S := fail;
      for sub in List(ConjugacyClassesSubgroups(G), Representative) do
        if ScalarProduct(RestrictedClassFunction(chi, sub), TrivialCharacter(sub)) = 1 then
          if S = fail or Size(sub) > Size(S) then S := sub; fi;
        fi;
      od;
      Sl := []; if S <> fail then Sl := List(AsSSortedList(S), x -> Position(els, x)); fi;
      cData := 0; cCount := 0; cReal := 0; cNot := 0; cRec := 0;
      for M in ms.list do
        r := Length(M);
        if r < 3 or -d + Sum(M, c -> nu[c]) <> 3 then continue; fi;      # K-signature (3,3)
        cData := cData + 1;
        cnt := Product(M, c -> sizes[c]) / n * Sum(irr, psi -> Product(M, c -> psi[c]) / psi[1]^(r - 2));
        N := 0;
        if cnt <> 0 then
          cCount := cCount + 1;
          N := ExactGenCount(G, ccl, M);
          if Product(M{[1 .. r - 1]}, c -> sizes[c]) <= BRUTECAP then
            if BruteGenCount(G, ccl, M) <> N then Error("exact and brute-force generating counts differ"); fi;
            nBrute := nBrute + 1;
          fi;
        fi;
        if N = 0 then
          cNot := cNot + 1;
          Print("DATUM id=", IdGroup(G), " chi=", idx, " deg=", d, " classes=", M, " product_one=", cnt,
                " generating=0 record=-\n");
          continue;
        fi;
        cReal := cReal + 1;
        witness := fail;
        for t in [1 .. TRIES] do
          Mp := Permuted(M, Random(SymmetricGroup(r)));
          xs := List([1 .. r - 1], k -> Random(ccl[Mp[k]]));
          lastel := Inverse(Product(xs));
          if lastel in ccl[Mp[r]] and Size(Subgroup(G, Concatenation(xs, [lastel]))) = n then
            witness := Concatenation(xs, [lastel]); break;
          fi;
        od;
        if witness = fail then witness := FindWitness(G, ccl, M, CAPW); fi;
        if witness = fail then Error("positive exact count but exhaustive search found nothing"); fi;
        if witness = "capped" then Error("witness search capped"); fi;
        nRec := nRec + 1; cRec := cRec + 1;
        Print("DATUM id=", IdGroup(G), " chi=", idx, " deg=", d, " classes=", M, " product_one=", cnt,
              " generating=", N, " record=", nRec, "\n");
        AppendTo(OUT, "{\"field\": \"", F.name, "\", \"dK\": ", F.dK, ", \"id\": ", IdGroup(G), ", \"chi\": ", idx,
          ", \"deg\": ", d, ", \"classes\": ", M, ", \"from\": ", IdGroup(G), ", \"generating_tuples\": ", N,
          ", \"tuple\": ", List(witness, x -> Position(els, x)), ", \"S\": ", Sl,
          ", \"chi_re\": ", List(els, h -> RatPair((h^chi + ComplexConjugate(h^chi)) / 2)),
          ", \"chi_im\": ", List(els, h -> RatPair((h^chi - ComplexConjugate(h^chi)) / (2 * Sqrt(-F.dK)))),
          ", \"mult\": ", mt, "}\n");
      od;
      nData := nData + cData; nCount := nCount + cCount; nReal := nReal + cReal; nNot := nNot + cNot;
      if S <> fail then nRealCert := nRealCert + cReal; else nRealUncert := nRealUncert + cReal; fi;
      Print("CHAR id=", IdGroup(G), " chi=", idx, " deg=", d, " wedderga_schur=", schur,
            " index1_certified_by_S=", S <> fail, " S_order=", Length(Sl),
            " weil_data=", cData, " with_product_one_tuples=", cCount, " realizable=", cReal,
            " not_realizable=", cNot, " records=", cRec, "\n");
    od;
  od;
od;
Print("TOTAL field=", F.name, " groups_scanned=", nGroups, " faithful_K_characters=", nChars, " weil_data=", nData,
      " with_product_one_tuples=", nCount, " realizable=", nReal, " not_realizable=", nNot,
      " realizable_index1_certified=", nRealCert, " realizable_without_S=", nRealUncert,
      " records=", nRec, " brute_force_agreements=", nBrute, "\n");
QUIT;
