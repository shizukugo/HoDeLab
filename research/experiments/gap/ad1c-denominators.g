# AD.1 close: denominators used by Corollary C* of research/notes/ad1-close.md.
# Run (from the repo root):
#   ~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ad1c-denominators.g > research/experiments/gap/ad1c-denominators.out 2> /dev/null
# For every faithful irreducible character chi with value field K = Q(sqrt-7) or Q(sqrt-2) on a group of order <= 168
# that has a subgroup S with dim rho^S = 1 (the characters listed by ad1c-scan.g with index1_certified_by_S=true):
#   denom(e)  = least c with c (e_chi + e_chibar) in Z[G];
#   f         = gcd of the omega-coordinates of the class-sum eigenvalues |C| chi(C) / chi(1) in O_K = Z[omega],
#               omega = (1 + sqrt-7)/2 resp. sqrt-2 (the class sums generate the order Z + f O_K on the chi-part);
#   for every conjugacy class of subgroups S with dim rho^S = 1: least c with c (e_chi + e_chibar) a_S in Z[G].
LoadPackage("wedderga");
CASES := [ [7, [[21,1],[42,2],[126,8],[168,11],[168,20],[168,42]]],
           [2, [[16,8],[48,29],[64,41],[64,46],[64,152],[64,258],[96,120],[128,91],[128,134],[128,137],[128,141],
                [128,142],[128,962],[128,2023]]] ];
for cs in CASES do
  dK := cs[1]; K := Field(Rationals, [Sqrt(-dK)]);
  if dK = 7 then omega := (1 + Sqrt(-7)) / 2; else omega := Sqrt(-2); fi;
  for id in cs[2] do
    G := SmallGroup(id); tbl := CharacterTable(G); irr := Irr(tbl); ccl := ConjugacyClasses(tbl);
    n := Size(G); els := AsList(G);
    invcl := List(els, g -> PositionProperty(ccl, c -> g^-1 in c));
    QG := GroupRing(Rationals, G); emb := Embedding(G, QG);
    done := [];
    for chi in Filtered(irr, c -> not ForAll(c, IsRat) and ForAll(c, v -> v in K) and ClassPositionsOfKernel(c) = [1]) do
      if ComplexConjugate(chi) in done then continue; fi;
      Add(done, chi);
      d := chi[1];
      ecoef := List([1 .. n], k -> (d / n) * (chi[invcl[k]] + GaloisCyc(chi[invcl[k]], -1)));
      ce := Lcm(List(ecoef, DenominatorRat));
      ys := List([1 .. Length(ccl)], c -> Size(ccl[c]) * chi[c] / d);
      f := Gcd(List(ys, y -> (y - GaloisCyc(y, -1)) / (omega - GaloisCyc(omega, -1))));
      eel := Sum([1 .. n], k -> ecoef[k] * els[k]^emb);
      dims1 := [];
      for S in List(ConjugacyClassesSubgroups(G), Representative) do
        if ScalarProduct(RestrictedClassFunction(chi, S), TrivialCharacter(S)) = 1 then
          P := eel * (Sum(AsList(S), s -> s^emb) / Size(S));
          cP := Lcm(List(CoefficientsBySupport(P), DenominatorRat));
          Add(dims1, [Size(S), cP]);
        fi;
      od;
      Print("DENOM field=Q(sqrt-", dK, ") id=", id, " chi=", Position(irr, chi), " deg=", d,
            " denom_e=", ce, " primes_e=", PrimeDivisors(ce), " conductor_f=", f,
            " S_dim1_(order,denom_eaS)=", Set(dims1), "\n");
    od;
  od;
od;
QUIT;
