# AC.2 setup check. Run: ~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ac2-setup.g
LoadPackage("wedderga");
Print("GAPInfo.Version = ", GAPInfo.Version, "\n");
Print("wedderga version = ", PackageInfo("wedderga")[1].Version, "\n");
info := WedderburnDecompositionInfo(GroupRing(Rationals, SmallGroup(21,1)));
Print("WedderburnDecompositionInfo(QG), G = SmallGroup(21,1): ", info, "\n");
Print("contains [ 3, NF(7,[1,2,4]) ]: ", [3, NF(7,[1,2,4])] in info, "\n");
QUIT;
