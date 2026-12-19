# Names and Schur data of the faithful quotients reported in AC.2.
# Run: ~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ac2-names.g > research/experiments/gap/ac2-names.out
LoadPackage("wedderga");
for id in [[21,1], [42,2], [126,8], [168,11], [168,20], [168,21], [168,23], [168,42], [16,8]] do
  G := SmallGroup(id[1], id[2]);
  Print("ID ", id, " ", StructureDescription(G), " normal_subgroup_orders=",
        Set(List(NormalSubgroups(G), Size)), "\n");
od;
for id in [[168,21], [168,23]] do
  G := SmallGroup(id[1], id[2]); tbl := CharacterTable(G);
  for k in [1 .. Length(Irr(tbl))] do
    chi := Irr(tbl)[k];
    if chi[1] = 6 and not ForAll(ValuesOfClassFunction(chi), IsRat)
       and ForAll(ValuesOfClassFunction(chi), v -> v in Field(Rationals, [Sqrt(-7)])) then
      Print("SCHUR ", id, " chi=", k, " deg=6 schur_index_over_Q=", SchurIndexByCharacter(Rationals, G, chi),
            " wedderburn_component=", Filtered(WedderburnDecompositionInfo(GroupRing(Rationals, G)),
              c -> Length(c) > 2 or (c[1] = 3 and c[2] = NF(7, [1, 2, 4]))), "\n");
    fi;
  od;
od;
QUIT;
