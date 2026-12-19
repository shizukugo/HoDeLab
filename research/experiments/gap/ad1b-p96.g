# AD.1(b), the one faithful character with Schur index 1 but no subgroup S with dim rho^S = 1:
# SmallGroup(96,123) over Q(sqrt-2) (from research/experiments/gap/ad1b-faithful-2.out, mode=excluded, schur=1).
# Run (from the repo root):
#   ~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ad1b-p96.g > research/experiments/gap/ad1b-p96.out 2> research/experiments/gap/ad1b-p96.err
# Same enumeration as ad1b-faithful.g for this character (exact realizability, one witness per realizable datum).
# Each record carries, instead of S, the list "S2" of all subgroups S with dim rho^S = 2 (element positions);
# research/experiments/ad1b-disc.py builds from one of them a rational idempotent P with rank 1 on rho.
LoadPackage("wedderga");
Read("research/experiments/gap/ad1-lib.g");
Reset(GlobalRandomSource, 20261221); Reset(GlobalMersenneTwister, 20261221);
CAP := 2000000; TRIES := 300; CAPW := 20000000;
K2 := Field(Rationals, [Sqrt(-2)]);
OUT := "research/experiments/gap/ad1b-p96.txt";
PrintTo(OUT, "");
G := SmallGroup(96, 123); n := 96;
tbl := CharacterTable(G); irr := Irr(tbl); ncl := NrConjugacyClasses(tbl);
ords := OrdersClassRepresentatives(tbl); sizes := SizesConjugacyClasses(tbl); ccl := ConjugacyClasses(tbl);
chis := Filtered(irr, c -> not ForAll(c, IsRat) and ForAll(c, v -> v in K2) and ClassPositionsOfKernel(c) = [1]);
Print("faithful K-characters: ", Length(chis), " (a conjugate pair: ", chis[2] = ComplexConjugate(chis[1]), ")\n");
chi := chis[1]; d := chi[1];
schur := SchurIndexByCharacter(Rationals, G, chi);
red := Reduction(G, chi, 2);
S2 := Filtered(Concatenation(List(ConjugacyClassesSubgroups(red.Gs), AsList)),
               S -> ScalarProduct(RestrictedClassFunction(red.chiS, S), TrivialCharacter(S)) = 2);
Print("schur=", schur, " S_with_dim1=", red.S <> fail, " subgroups_with_dim2=", Length(S2), "\n");
S2pos := List(S2, S -> List(AsSSortedList(S), x -> Position(red.els, x)));
eig := List([1 .. ncl], c -> EigenvaluesChar(tbl, chi, c));
w := List([1 .. ncl], c -> d - eig[c][ords[c]]);
nu := List([1 .. ncl], c -> Sum([1 .. ords[c]], j -> eig[c][j] * ((j mod ords[c]) / ords[c])));
ms := Multisets([2 .. ncl], List([2 .. ncl], c -> w[c]), 6 + 2 * d, CAP);
if ms.over then Error("multiset cap reached"); fi;
cData := 0; cCount := 0; cReal := 0; cNot := 0; cRec := 0;
for M in ms.list do
  r := Length(M);
  if r < 3 or -d + Sum(M, c -> nu[c]) <> 3 then continue; fi;
  cData := cData + 1;
  cnt := Product(M, c -> sizes[c]) / n * Sum(irr, psi -> Product(M, c -> psi[c]) / psi[1]^(r - 2));
  if cnt = 0 then continue; fi;
  cCount := cCount + 1;
  N := ExactGenCount(G, ccl, M);
  if N = 0 then cNot := cNot + 1; continue; fi;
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
  if witness = fail or witness = "capped" then Error("no witness for a datum with positive exact count"); fi;
  cRec := cRec + 1;
  img := List(witness, x -> Image(red.hom, x));
  rcls := SortedList(List(img, x -> PositionProperty(ConjugacyClasses(red.tblS), c -> x in c)));
  AppendTo(OUT, "{\"field\": \"Q(sqrt-2)\", \"dK\": 2, \"id\": ", red.id,
    ", \"chi\": ", red.idx, ", \"deg\": ", d, ", \"classes\": ", rcls,
    ", \"from\": ", IdGroup(G), ", \"mode\": \"direct-P\", \"generating_tuples\": ", N,
    ", \"tuple\": ", List(img, x -> Position(red.els, x)),
    ", \"S\": [], \"S2\": ", S2pos,
    ", \"chi_re\": ", List(red.els, h -> RatPair((h^red.chiS + ComplexConjugate(h^red.chiS)) / 2)),
    ", \"chi_im\": ", List(red.els, h -> RatPair((h^red.chiS - ComplexConjugate(h^red.chiS)) / (2 * Sqrt(-2)))),
    ", \"mult\": ", red.mt, "}\n");
od;
Print("TOTAL id=[ 96, 123 ] deg=", d, " weil_data=", cData, " with_product_one_tuples=", cCount,
      " realizable=", cReal, " not_realizable=", cNot, " records=", cRec, "\n");
QUIT;
