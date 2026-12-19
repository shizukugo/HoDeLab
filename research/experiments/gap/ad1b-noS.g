# AD.1(b): group data for the faithful K-characters that have no subgroup S with dim rho^S = 1
# (from research/experiments/gap/ad1b-faithful-1.out and -2.out: [168,21], [168,23] over Q(sqrt-7), [96,123] over Q(sqrt-2)).
# Run (from the repo root):
#   ~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ad1b-noS.g > research/experiments/gap/ad1b-noS.out 2> research/experiments/gap/ad1b-noS.err
# Writes research/experiments/gap/ad1b-noS.txt: one record per character (multiplication table, character values,
# all subgroups S with dim rho^S = 2), read by research/experiments/ad1b-disc.py, which tests whether the simple
# component of Q[G] can be M_d(K) (Schur index 1) by looking for a self-adjoint rank-one idempotent in a corner.
LoadPackage("wedderga");
Read("research/experiments/gap/ad1-lib.g");
OUT := "research/experiments/gap/ad1b-noS.txt";
PrintTo(OUT, "");
CASES := [ [168, 21, 7], [168, 23, 7], [96, 123, 2] ];
for cs in CASES do
  G := SmallGroup(cs[1], cs[2]); dK := cs[3];
  K := Field(Rationals, [Sqrt(-dK)]);
  tbl := CharacterTable(G); irr := Irr(tbl);
  chis := Filtered(irr, c -> not ForAll(c, IsRat) and ForAll(c, v -> v in K) and ClassPositionsOfKernel(c) = [1]);
  done := [];
  for chi in chis do
    if ComplexConjugate(chi) in done then continue; fi;
    Add(done, chi);
    red := Reduction(G, chi, dK);
    subs := Concatenation(List(ConjugacyClassesSubgroups(red.Gs), AsList));
    dims := List(subs, S -> ScalarProduct(RestrictedClassFunction(red.chiS, S), TrivialCharacter(S)));
    S2 := subs{Filtered([1 .. Length(subs)], k -> dims[k] = 2)};
    Print("CASE id=", red.id, " deg=", chi[1], " wedderga_schur_index=", SchurIndexByCharacter(Rationals, G, chi),
          " odd_fixed_dims=", Filtered(Set(dims), IsOddInt), " subgroups_with_dim2=", Length(S2),
          " component=", SimpleAlgebraByCharacterInfo(GroupRing(Rationals, red.Gs), red.chiS), "\n");
    AppendTo(OUT, "{\"field\": \"Q(sqrt-", dK, ")\", \"dK\": ", dK, ", \"id\": ", red.id, ", \"chi\": ", red.idx,
      ", \"deg\": ", chi[1], ", \"certificate\": true",
      ", \"S2\": ", List(S2, S -> List(AsSSortedList(S), x -> Position(red.els, x))),
      ", \"chi_re\": ", List(red.els, h -> RatPair((h^red.chiS + ComplexConjugate(h^red.chiS)) / 2)),
      ", \"chi_im\": ", List(red.els, h -> RatPair((h^red.chiS - ComplexConjugate(h^red.chiS)) / (2 * Sqrt(-dK)))),
      ", \"mult\": ", red.mt, "}\n");
  od;
od;
QUIT;
