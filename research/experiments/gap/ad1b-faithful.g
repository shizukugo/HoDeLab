# AD.1(b): full faithful-character scan, |G| <= 168, both fields, with exact realizability.
# Run (from the repo root), one process per field:
#   ~/opt/gap-4.14.0/gap -q -b -c 'FIELDNO := 1;' research/experiments/gap/ad1b-faithful.g > research/experiments/gap/ad1b-faithful-1.out 2> research/experiments/gap/ad1b-faithful-1.err
#   ~/opt/gap-4.14.0/gap -q -b -c 'FIELDNO := 2;' research/experiments/gap/ad1b-faithful.g > research/experiments/gap/ad1b-faithful-2.out 2> research/experiments/gap/ad1b-faithful-2.err
# FIELDNO 1 = Q(sqrt-7), 2 = Q(sqrt-2). Writes research/experiments/gap/ad1b-faithful-<FIELDNO>.txt (records for
# research/experiments/ac2-disc.py).
# Why this covers branch points in ker rho: a datum on any G with |G| <= 168, with some branch points whose local
# monodromy lies in N = ker chi, has the class of the (G/N)-cover C/N (Lemma A), and over those points C/N -> P^1 is
# unramified. So its class is the class of a realizable datum for the faithful character of G/N, with those points
# deleted; |G/N| <= 168, and Q(sqrt-7) (resp. Q(sqrt-2)) in the character field forces 7 | |G/N| (resp. 8 | |G/N|).
# Scope: every group of these orders, every faithful irreducible character with value field K (conjugate pairs once),
# every multiset of nontrivial classes with Chevalley-Weil multiplicity 6 and K-signature (3,3).
# Realizability is decided exactly (Moebius inversion, ad1-lib.g); brute force cross-checks small cases, and for
# every datum with no generating tuple TRIES0 random tries must also fail.
# Classes: "direct" characters get one record per realizable datum (one witness tuple each) for ac2-disc.py.
# "lemmaC" characters (every prime dividing |G|, and 2 if dK = 3 mod 4, is a norm from K; Schur index 1; a subgroup S
# with dim rho^S = 1 exists) are split by Corollary C of research/notes/splitness-note.md; for them only the first
# SAMPLE realizable data get records, as a check. QD16 and GL(2,3) (|G| <= 48) are computed directly in full.
# "excluded" characters (Schur index 2, or no such S) are counted only.
LoadPackage("wedderga");
Read("research/experiments/gap/ad1-lib.g");
Reset(GlobalRandomSource, 20261220); Reset(GlobalMersenneTwister, 20261220);
BOUND := 168; CAP := 2000000; TRIES := 300; TRIES0 := 20; CAPW := 20000000; BRUTECAP := 30000; SAMPLE := 20;
DIRECTMAX := 48;
K7 := Field(Rationals, [Sqrt(-7)]); K2 := Field(Rationals, [Sqrt(-2)]);
FIELDS := [ rec(name := "Q(sqrt-7)", dK := 7, K := K7, divisor := 7, normPrime := p -> p = 2 or Legendre(-7, p) <> -1),
            rec(name := "Q(sqrt-2)", dK := 2, K := K2, divisor := 8, normPrime := p -> p = 2 or Legendre(-2, p) <> -1) ];
F := FIELDS[FIELDNO];
OUT := Concatenation("research/experiments/gap/ad1b-faithful-", String(FIELDNO), ".txt");
PrintTo(OUT, "");
nGroups := 0; nChars := 0; nData := 0; nCount := 0; nReal := 0; nNot := 0; nCapped := 0; nRec := 0; nBrute := 0;
nRealByMode := rec(direct := 0, lemmaC := 0, excluded := 0);

for n in [1 .. BOUND] do
  if n mod F.divisor <> 0 then continue; fi;
  for i in [1 .. NumberSmallGroups(n)] do
    G := SmallGroup(n, i); nGroups := nGroups + 1;
    tbl := CharacterTable(G); irr := Irr(tbl); ncl := NrConjugacyClasses(tbl);
    ords := OrdersClassRepresentatives(tbl); sizes := SizesConjugacyClasses(tbl); ccl := ConjugacyClasses(tbl);
    done := [];
    for chi in irr do
      vals := ValuesOfClassFunction(chi);
      if ForAll(vals, IsRat) or not ForAll(vals, v -> v in F.K) then continue; fi;
      if ClassPositionsOfKernel(chi) <> [1] then continue; fi;
      if ComplexConjugate(chi) in done then continue; fi;
      Add(done, chi); nChars := nChars + 1;
      d := vals[1];
      schur := SchurIndexByCharacter(Rationals, G, chi);
      eig := List([1 .. ncl], c -> EigenvaluesChar(tbl, chi, c));
      w := List([1 .. ncl], c -> d - eig[c][ords[c]]);
      nu := List([1 .. ncl], c -> Sum([1 .. ords[c]], j -> eig[c][j] * ((j mod ords[c]) / ords[c])));
      cl := [2 .. ncl];
      if ForAny(cl, c -> w[c] < 1) then Error("faithful character with a nontrivial class fixing rho"); fi;
      ms := Multisets(cl, List(cl, c -> w[c]), 6 + 2 * d, CAP);
      if ms.over then Error("multiset cap reached"); fi;
      red := Reduction(G, chi, F.dK);
      if red.kernelSize <> 1 then Error("not faithful"); fi;
      primes := PrimeDivisors(n);
      if F.dK mod 4 = 3 then primes := Union(primes, [2]); fi;
      hypC := ForAll(primes, F.normPrime);
      if schur <> 1 or red.S = fail then mode := "excluded";
      elif hypC and n > DIRECTMAX then mode := "lemmaC";
      else mode := "direct"; fi;
      cData := 0; cCount := 0; cReal := 0; cNot := 0; cRec := 0; cCap := 0;
      for M in ms.list do
        r := Length(M);
        if r < 3 or -d + Sum(M, c -> nu[c]) <> 3 then continue; fi;      # K-signature (3,3)
        cData := cData + 1;
        cnt := Product(M, c -> sizes[c]) / n * Sum(irr, psi -> Product(M, c -> psi[c]) / psi[1]^(r - 2));
        if cnt = 0 then continue; fi;
        cCount := cCount + 1;
        N := ExactGenCount(G, ccl, M);
        if Product(M{[1 .. r - 1]}, c -> sizes[c]) <= BRUTECAP then
          if BruteGenCount(G, ccl, M) <> N then Error("exact and brute-force generating counts differ"); fi;
          nBrute := nBrute + 1;
        fi;
        if N = 0 then
          cNot := cNot + 1;
          for t in [1 .. TRIES0] do
            Mp := Permuted(M, Random(SymmetricGroup(r)));
            xs := List([1 .. r - 1], k -> Random(ccl[Mp[k]]));
            lastel := Inverse(Product(xs));
            if lastel in ccl[Mp[r]] and Size(Subgroup(G, Concatenation(xs, [lastel]))) = n then
              Error("random witness for a datum with exact count 0");
            fi;
          od;
          continue;
        fi;
        cReal := cReal + 1;
        if mode = "excluded" or (mode = "lemmaC" and cRec >= SAMPLE) then continue; fi;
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
        if witness = "capped" then
          cCap := cCap + 1;
          Print("CAPPED n=", n, " id=", IdGroup(G), " deg=", d, " classes=", M, " generating_tuples=", N, "\n");
          continue;
        fi;
        cRec := cRec + 1;
        img := List(witness, x -> Image(red.hom, x));
        rcls := SortedList(List(img, x -> PositionProperty(ConjugacyClasses(red.tblS), c -> x in c)));
        AppendTo(OUT, "{\"field\": \"", F.name, "\", \"dK\": ", F.dK, ", \"id\": ", red.id,
          ", \"chi\": ", red.idx, ", \"deg\": ", d, ", \"classes\": ", rcls,
          ", \"from\": ", IdGroup(G), ", \"mode\": \"", mode, "\", \"generating_tuples\": ", N,
          ", \"tuple\": ", List(img, x -> Position(red.els, x)),
          ", \"S\": ", SList(red),
          ", \"chi_re\": ", List(red.els, h -> RatPair((h^red.chiS + ComplexConjugate(h^red.chiS)) / 2)),
          ", \"chi_im\": ", List(red.els, h -> RatPair((h^red.chiS - ComplexConjugate(h^red.chiS)) / (2 * Sqrt(-F.dK)))),
          ", \"mult\": ", red.mt, "}\n");
      od;
      nData := nData + cData; nCount := nCount + cCount; nReal := nReal + cReal; nNot := nNot + cNot;
      nCapped := nCapped + cCap; nRec := nRec + cRec;
      nRealByMode.(mode) := nRealByMode.(mode) + cReal;
      Print("CHAR n=", n, " id=", IdGroup(G), " field=", F.name, " deg=", d, " schur=", schur,
            " S_order=", (function() if red.S = fail then return 0; fi; return Size(red.S); end)(),
            " primes=", primes, " all_norms=", hypC, " mode=", mode,
            " weil_data=", cData, " with_product_one_tuples=", cCount, " realizable=", cReal,
            " not_realizable=", cNot, " records=", cRec, " witness_capped=", cCap, "\n");
    od;
  od;
od;
Print("TOTAL field=", F.name, " groups_scanned=", nGroups, " faithful_K_characters=", nChars,
      " weil_data=", nData, " with_product_one_tuples=", nCount, " realizable=", nReal,
      " not_realizable=", nNot, " realizable_direct=", nRealByMode.direct,
      " realizable_lemmaC=", nRealByMode.lemmaC, " realizable_excluded=", nRealByMode.excluded,
      " records=", nRec, " witness_capped=", nCapped, " brute_force_agreements=", nBrute, "\n");
QUIT;
