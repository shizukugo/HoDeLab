# AD.1(b): structure descriptions of the groups carrying faithful K-characters in the full faithful scan.
# Run (from the repo root):
#   ~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ad1b-names.g > research/experiments/gap/ad1b-names.out
IDS := [ [21,1], [42,2], [126,8], [168,11], [168,20], [168,21], [168,23], [168,42],
         [16,8], [48,29], [64,41], [64,46], [64,152], [64,258], [96,120], [96,123],
         [128,91], [128,134], [128,137], [128,141], [128,142], [128,962], [128,2023] ];
for id in IDS do
  G := SmallGroup(id);
  Print("NAME id=", id, " structure=", StructureDescription(G), " center_order=", Size(Centre(G)), "\n");
od;
QUIT;
