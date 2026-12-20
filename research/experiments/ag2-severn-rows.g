# AG.2 (Severn, hexagon:2610.00246v3) -- check (c): recompute all 51 rows of Appendix B (Tables 1 and 2)
# from the group, using only DATA from the certificate archive (Zenodo 10.5281/zenodo.23549518,
# g32-certificates-v1.0.zip, retrieved 2026-12-20; file certificate/A/witness51.json, sha256 1b8a06d8...eac540):
# for each row the generating words of H'_i in f1..f4, the values lambda of chi_i on those words, and the values of
# rho on those words.  None of the archive's code is run.  The generators f1..f4 are the four reflections
# Refl(v, w), v = roots 40, 17, 35, 39 of the archive's root list (its file sources/rlemmap/cwlib.g, lines 19-24:
# the 4 unit vectors, then for z = 1..4, {o1,o2,o3} = {1..4} - {z}, a, b in 0..2: v[o1] = 1, v[o2] = -w^a, v[o3] = w^b),
# re-implemented here; we check below that they generate the same matrix group as Severn's Appendix A matrices.
# The class datum is used through class representatives only (6 x R1, 6 x R2, 1 x I): the branch data
# H'\G/<g_j> depend only on the classes (Severn Section 4.1), so no Nielsen tuple is needed.
#
# Run (from the repository root; GAP 4.14.0; about 30 seconds, deterministic output):
#     ~/opt/gap-4.14.0/gap -q -b research/experiments/ag2-severn-rows.g > research/experiments/ag2-severn-rows.out
# then compare with the printed tables:
#     python3 research/experiments/ag2-severn-match.py > research/experiments/ag2-severn-match.out
SizeScreen([4096, 1000]);;
w := E(3);;
Refl := function(v, z) local n, vv;
  n := Length(v); vv := Sum([1..n], i -> ComplexConjugate(v[i]) * v[i]);
  return IdentityMat(n) + (z - 1)/vv * List([1..n], i -> List([1..n], j -> v[i] * ComplexConjugate(v[j]))); end;;
roots := List(IdentityMat(4), ShallowCopy);;
for z in [1..4] do o := Difference([1..4], [z]);
  for a in [0..2] do for b in [0..2] do
    v := [0, 0, 0, 0]; v[o[1]] := 1; v[o[2]] := -w^a; v[o[3]] := w^b; Add(roots, v);
  od; od;
od;
F := List(roots{[40, 17, 35, 39]}, v -> Refl(v, w));;
G := Group(F);;
# Severn Appendix A matrices (entries (A + B w)/3), as in ag2-severn-chars.g
Mx := function(L) return List(L, row -> List(row, e -> (e[1] + e[2]*w)/3)); end;;
r1 := Mx([[[2,1],[1,2],[0,0],[-1,-2]], [[-2,-1],[2,1],[0,0],[1,-1]], [[0,0],[0,0],[3,0],[0,0]], [[2,1],[1,-1],[0,0],[2,1]]]);;
r2 := Mx([[[1,-1],[1,2],[1,2],[0,0]], [[1,-1],[1,-1],[-2,-1],[0,0]], [[1,-1],[-2,-1],[1,-1],[0,0]], [[0,0],[0,0],[0,0],[3,0]]]);;
xx := Mx([[[-3,0],[0,0],[0,0],[0,0]], [[0,0],[-2,-1],[-1,-2],[1,-1]], [[0,0],[2,1],[-2,-1],[2,1]], [[0,0],[-2,-1],[-1,1],[1,2]]]);;
yy := Mx([[[-1,1],[0,0],[-2,-1],[-2,-1]], [[0,0],[-1,1],[1,-1],[-1,1]], [[1,-1],[-2,-1],[-2,-1],[0,0]], [[1,-1],[2,1],[0,0],[-2,-1]]]);;
GS := Group(r1, r2, xx, yy);;
Print("|<f1..f4>| = ", Size(G), " ; |Severn G| = ", Size(GS), " ; literally the same set of matrices: ",
      Size(G) = Size(GS) and ForAll(F, f -> f in GS) and ForAll([r1, r2, xx, yy], g -> g in G), "\n");
EigMult := function(M, lam) return Length(M) - RankMat(M - lam * IdentityMat(Length(M))); end;;
Print("f1..f4 are reflections with eigenvalue w (class R1): ", ForAll(F, f -> EigMult(f, w) = 1 and EigMult(f, 1) = 3), "\n");
iso := IsomorphismPermGroup(G);;
P := Image(iso);;
f1 := Image(iso, F[1]);; f2 := Image(iso, F[2]);; f3 := Image(iso, F[3]);; f4 := Image(iso, F[4]);;
tbl := CharacterTable(P);; irr := Irr(tbl);; cl := ConjugacyClasses(tbl);;
mat := g -> PreImagesRepresentative(iso, g);;
rhochar := ClassFunction(tbl, List(cl, c -> TraceMat(mat(Representative(c)))));;
Print("rho in Irr: ", rhochar in irr, "\n");
rhopos := Position(irr, rhochar);; rhobarpos := Position(irr, ComplexConjugate(rhochar));;
# class representatives of the datum
gR1 := f1;; gR2 := f1^-1;;
# Is there a group isomorphism <f1..f4> -> Severn's G that preserves the trace (i.e. the two natural
# representations are equivalent, so the matrix groups are conjugate in GL_4(C) and eigenvalue-defined classes
# correspond)?  Search: one isomorphism phi, then twist by outer automorphism representatives.
isoS := IsomorphismPermGroup(GS);; PS := Image(isoS);;
phi := IsomorphismGroups(P, PS);;
AP := AutomorphismGroup(P);;
outer := RightTransversal(AP, InnerAutomorphismsAutomorphismGroup(AP));;
traceS := g -> TraceMat(PreImagesRepresentative(isoS, g));;
good := Filtered(outer, al -> ForAll(cl, c -> traceS(Image(phi, Image(al, Representative(c)))) = TraceMat(mat(Representative(c)))));;
Print("|Out(G)| = ", Length(outer), " ; trace-preserving isomorphisms <f1..f4> -> Severn's G found (mod inner): ", Length(good), "\n");
psi := CompositionMapping(phi, good[1]);;
Iclasses := Filtered([1..Length(cl)], i -> Order(Representative(cl[i])) = 2 and
              EigMult(mat(Representative(cl[i])), 1) = 2 and EigMult(mat(Representative(cl[i])), -1) = 2);;
Print("classes with eigenvalues (1,1,-1,-1): ", Length(Iclasses), " ; Severn's x^2 corresponds to it under psi: ",
      Length(Iclasses) = 1 and PreImagesRepresentative(psi, Image(isoS, xx^2)) in cl[Iclasses[1]], "\n");
Print("Severn's r1, r2 correspond to reflections with eigenvalue w, w^2: ",
      EigMult(mat(PreImagesRepresentative(psi, Image(isoS, r1))), w) = 1 and EigMult(mat(PreImagesRepresentative(psi, Image(isoS, r1))), 1) = 3 and
      EigMult(mat(PreImagesRepresentative(psi, Image(isoS, r2))), w^2) = 1 and EigMult(mat(PreImagesRepresentative(psi, Image(isoS, r2))), 1) = 3, "\n");
gI := Representative(cl[Iclasses[1]]);;
Print("R1 rep: eigenvalue w once: ", EigMult(mat(gR1), w) = 1, " ; R2 rep: eigenvalue w^2 once: ", EigMult(mat(gR2), w^2) = 1, "\n");
datum := [[gR1, 6], [gR2, 6], [gI, 1]];;
ords := OrdersClassRepresentatives(tbl);;
fixdim := function(chi, i) return EigenvaluesChar(tbl, chi, i)[ords[i]]; end;;
posP := g -> PositionProperty(cl, c -> g in c);;
mt := List(irr, chi -> -2*chi[1] + Sum(datum, d -> d[2] * (chi[1] - fixdim(chi, posP(d[1])))));;
ind := Indicator(tbl, 2);;
conjpos := List(irr, chi -> Position(irr, ComplexConjugate(chi)));;
nonreal := Filtered([2..Length(irr)], k -> mt[k] > 0 and conjpos[k] <> k);;
quat := Filtered([2..Length(irr)], k -> mt[k] > 0 and ind[k] = -1);;
Print("non-real irreducibles with m > 0: ", Length(nonreal), " ; quaternionic with m > 0: ", Length(quat), "\n");
ROWS := [
  rec(pos := 1, n := -1, Hsize := 155520, o := 3, words := [ "(f2*f3^-1)^2*f1^-1*f2*f1^-1*f4^-1*f1*f4^-1*f3", "f1*f2^-1*(f3*f4^-1)^2*f2*f1^-1" ], lambda := [ "E(3)^2", "1" ], chirho := [ "E(3)^2", "0" ]),
  rec(pos := 2, n := -1, Hsize := 3456, o := 6, words := [ "f4*f1^-1*f3*f4*f2^-1*f1*f3^-1*f2^-1", "f2^-1*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1*f3*f4", "f3*f1^-1*f2^-1*f3*f4^-1*f3^-1*f2*f3^-1", "f3^-1*f4*f1^-1*f4*f3^-1*f2*f1^-1*f2*f3^-1", "f2^-1*f1*f2^-1*f4^-1*f1*f4^-1*f2^-1*f1*f2^-1" ], lambda := [ "1", "E(3)^2", "E(3)^2", "E(3)^2", "-1" ], chirho := [ "0", "4*E(3)^2", "-2*E(3)", "E(3)^2", "0" ]),
  rec(pos := 3, n := 1, Hsize := 4320, o := 6, words := [ "f2*f1^-1*f3*f4*f1^-1*f2^-1*f3*f2^-1*f1^-1*f2", "f2*f3^-1*f4*f3^-1*f1^-1*f4*f2*f3^-1*f1^-1*f4*f1*f4*f3*f2^-1*f3*f4" ], lambda := [ "-1", "E(3)" ], chirho := [ "0", "0" ]),
  rec(pos := 4, n := 1, Hsize := 1728, o := 3, words := [ "f1*f2*f1^-1*f4*f3^-1*f1^-1*f4*f2^-1*f1^-1*f2*f3^-1", "f3*f1^-1*f2^-1*f3*f4^-1*f3^-1*f2*f3^-1", "f3^-1*f4*f1^-1*f4*f3^-1*f2*f1^-1*f2*f3^-1" ], lambda := [ "E(3)^2", "1", "E(3)" ], chirho := [ "0", "-2*E(3)", "E(3)^2" ]),
  rec(pos := 5, n := -1, Hsize := 486, o := 3, words := [ "f2*f1*f4^-1*f1^-1*f2", "f3^-1*f2^-1*f4*f3^-1*f4*f1*f2*f3^-1*f2*f1^-1*f2*f3" ], lambda := [ "E(3)", "1" ], chirho := [ "-2*E(3)-E(3)^2", "E(3)^2" ]),
  rec(pos := 6, n := 1, Hsize := 144, o := 6, words := [ "f2*f3*f4*f2^-1*f1^-1*f2^-1*f3^-1*f2", "f2*f3^-1*f1^-1*f4*f1*f2^-1", "f2*f3^-1*f2*f4^-1*f3*f1*f4^-1*(f2^-1*f3*f1)^2", "f3^-1*f1*f2*f3^-1*f2*f4^-1*f3^-1*f2*f3^-1*f4^-1*f1^-1", "f1*f2^-1*(f3*f4^-1)^2*f2*f1^-1" ], lambda := [ "-E(3)", "1", "-1", "1", "-1" ], chirho := [ "2", "2", "-2", "-E(3)+2*E(3)^2", "0" ]),
  rec(pos := 7, n := 1, Hsize := 1944, o := 3, words := [ "f2*f4^-1*f3*f1*f4^-1*f2^-1*f3*f1*f2^-1*f4^-2", "f1*f4^-1*f1^-1", "f2*f3*f4^-1*f3*f1*f4^-1*f2^-1*f3*f1*f2*f4^-2*f3^-1*f1^-1*f4^-1", "f2^-1*f3*f2*f1^-1*f2^-1*f4*f3*f2*f1^-1*f4" ], lambda := [ "E(3)^2", "E(3)^2", "E(3)^2", "E(3)^2" ], chirho := [ "0", "-3*E(3)-2*E(3)^2", "3*E(3)+E(3)^2", "E(3)^2" ]),
  rec(pos := 8, n := -1, Hsize := 648, o := 6, words := [ "f3*f1*f2*f3^-1*f2*f4^-1*f3*f4^-1*f2*f3*f1^-1*f2^-1", "f1*f2^-1*f3*f4*f1^-1*f4*f3^-1*f1^-1*f2*f1^-1*f3*f2", "f1*f2*f4*f1^-1*f3*f4*f3*(f1^-1*f2)^2*f3", "f4^-1*f3^-1*f1*f4^-2*f2*f3*f1*f4^-1*f2^-1*f1*f3*f4^-1*f2^-1*f3*f2^-1" ], lambda := [ "-E(3)^2", "E(3)^2", "-1", "E(3)" ], chirho := [ "0", "-E(3)^2", "0", "E(3)" ]),
  rec(pos := 9, n := -2, Hsize := 486, o := 6, words := [ "f3^-1*(f2^-1*f1)^2*f3^-1*f4^-1*f1*f4^-1*f2^-1*f1", "f2^-1*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1*f3*f4", "f3*f4*f3*f1*f4^2*f1*f3^-1*f4*f2*f3*(f1^-1*f2)^2*f3*f2" ], lambda := [ "-1", "E(3)^2", "E(3)" ], chirho := [ "-E(3)", "4*E(3)^2", "3*E(3)+E(3)^2" ]),
  rec(pos := 10, n := -3, Hsize := 486, o := 6, words := [ "f3^-1*(f2^-1*f1)^2*f3^-1*f4^-1*f1*f4^-1*f2^-1*f1", "f2^-1*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1*f3*f4", "f3*f4*f3*f1*f4^2*f1*f3^-1*f4*f2*f3*(f1^-1*f2)^2*f3*f2" ], lambda := [ "-1", "E(3)^2", "1" ], chirho := [ "-E(3)", "4*E(3)^2", "3*E(3)+E(3)^2" ]),
  rec(pos := 11, n := -1, Hsize := 486, o := 6, words := [ "f3^-1*(f2^-1*f1)^2*f3^-1*f4^-1*f1*f4^-1*f2^-1*f1", "f2^-1*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1*f3*f4", "f3*f4*f3*f1*f4^2*f1*f3^-1*f4*f2*f3*(f1^-1*f2)^2*f3*f2" ], lambda := [ "-E(3)", "E(3)^2", "E(3)" ], chirho := [ "-E(3)", "4*E(3)^2", "3*E(3)+E(3)^2" ]),
  rec(pos := 12, n := -2, Hsize := 486, o := 6, words := [ "f3^-1*(f2^-1*f1)^2*f3^-1*f4^-1*f1*f4^-1*f2^-1*f1", "f2^-1*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1*f3*f4", "f3*f4*f3*f1*f4^2*f1*f3^-1*f4*f2*f3*(f1^-1*f2)^2*f3*f2" ], lambda := [ "-E(3)^2", "E(3)^2", "1" ], chirho := [ "-E(3)", "4*E(3)^2", "3*E(3)+E(3)^2" ]),
  rec(pos := 13, n := -1, Hsize := 24, o := 12, words := [ "f2*f1^-1*f2^-1*f3", "f2^-1*f4^-1*f1*f3^-1*f4^-2*f2*f3*f1*f4^-1*f2^-1*f1*f3*f4^-1*f2^-1", "f2^-1*f3*(f2^-1*f1)^2*f3^-1*f2*f4^-1*f3*f1^-1*f4^-2*f1^-1*f3^-1*f4^-1*f3^-2*f4^-1" ], lambda := [ "-E(4)", "E(3)", "-1" ], chirho := [ "2", "2*E(3)-E(3)^2", "-4" ]),
  rec(pos := 14, n := -1, Hsize := 24, o := 12, words := [ "f2*f1^-1*f2^-1*f3", "f2*f3^-1*(f2^-1*f1)^2*f3^-1*f2^-1*f4^-1*f3*f1^-1*f4^-2*f1^-1*f3^-1*f4^-1*f3^-1*f2", "f2^-1*f3*(f2^-1*f1)^2*f3^-1*f2*f4^-1*f3*f1^-1*f4^-2*f1^-1*f3^-1*f4^-1*f3^-2*f4^-1" ], lambda := [ "-E(4)", "E(3)", "-1" ], chirho := [ "2", "E(3)+3*E(3)^2", "-4" ]),
  rec(pos := 15, n := -1, Hsize := 96, o := 12, words := [ "f2^-1*f3*f2*f1*f2^-1*f1*f3*f2^-1*f4^-1*f1*f4^-1*f2^-1*f1", "f2*f3^-1*f2*f1*f2^-1*f3^-1*f4^-1*f3^-1*f2^-1", "f2*f4^-1*f1*f3^-1*f4^-1*f2*f1^-1*f3" ], lambda := [ "-E(12)^7", "E(4)", "-E(4)" ], chirho := [ "0", "2", "0" ]),
  rec(pos := 16, n := 1, Hsize := 15, o := 15, words := [ "f2^-1*f3*f1^-1*f2*(f3*f4^-1)^2*f2^-1" ], lambda := [ "E(15)^4" ], chirho := [ "-E(3)^2" ]),
  rec(pos := 17, n := -1, Hsize := 1296, o := 6, words := [ "f2*f3^-1*f1^-1*f2^-1*f4*f1*f2*f3^-1", "f2*f3^-1*f2^-1*f1*f2^-1*f3^-1*f4^-1*f1*f4^-1*f3^-1*f2*f1^-1", "(f2*f3^-1)^2*f1*f2^-1*f1*f3*f4^-1*f1*f4^-1*f3^-1*f2*f1^-1", "f2*f4*f3^-1*f4*f1*f2*f3^-1*f2*f1^-1*f3^-1*f2^-1" ], lambda := [ "-1", "E(3)^2", "1", "E(3)" ], chirho := [ "0", "0", "-1", "E(3)" ]),
  rec(pos := 18, n := -1, Hsize := 36, o := 6, words := [ "f2^-1*f3^-1*f2*f1^-1*f2*f3^-1*f2*f4^-1*f1*f4^-1*f3^-1*f2^-1", "(f2*f3^-1)^2*f4^-1*f1*f3*f4^-1*f3*f1*f4^-1*f2*f4^-1*f1^-1*f2^-1*f3", "f2^-1*f3*(f2^-1*f1)^2*f3^-1*f2*f4^-1*f3*f1^-1*f4^-2*f1^-1*f3^-1*f4^-1*f3^-2*f4^-1" ], lambda := [ "-1", "E(3)", "1" ], chirho := [ "0", "-2", "-4" ]),
  rec(pos := 19, n := -1, Hsize := 1152, o := 6, words := [ "f1*f4^-1*f3*f2*f1^-1*f2^-1*f3^-1*f2^-1", "f2*f3^-1*f2*f1^-1*f2*f3^-1*f2*f4^-1*f1*f4^-1*f3^-1", "f2^-1*f3^-1*f2^-1*f4^-1*f3*f1*f4^-1*f2^-1*f3*f1*f3*f2", "f2^-1*f3*(f2^-1*f1)^2*f3^-1*f2*f4^-1*f3*f1^-1*f4^-2*f1^-1*f3^-1*f4^-1*f3^-2*f4^-1" ], lambda := [ "E(3)", "-E(3)^2", "E(3)", "1" ], chirho := [ "-2*E(3)", "0", "-2", "-4" ]),
  rec(pos := 20, n := 1, Hsize := 144, o := 6, words := [ "f3*f2*f1*f2^-1*f1*f3^-1*f2*f4^-1*f3*f1^-1*f4^-2*f1^-1*f3^-1*f4^-1*f3^-3*f2^-1*f1^-1", "f3*f2*f1*f2*f3^-1*f4^-1*f1^-1*f2", "f2^-1*f3^-1*f2*f3^-1*f4^-1*f3*f1*f4^-1*f2^-1*f3*f1*f2^-1*f1*f3*f4", "f2^-1*f3*(f2^-1*f1)^2*f3^-1*f2*f4^-1*f3*f1^-1*f4^-2*f1^-1*f3^-1*f4^-1*f3^-2*f4^-1" ], lambda := [ "1", "-1", "E(3)^2", "1" ], chirho := [ "2*E(3)", "-2*E(3)^2", "E(3)+3*E(3)^2", "-4" ]),
  rec(pos := 21, n := 1, Hsize := 972, o := 3, words := [ "f2^-1*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1*f3*f4", "f3*f4*f3*f1*f4^2*f1*f3^-1*f4*f2*f3*(f1^-1*f2)^2*f3*f2", "f3*f2^-1*f4*f1^-1*f3*f4*f1*f2*f3^-1*f2*f1*f3^-1", "f2*f1*f2*f4^-1*f1*f4^-1*f2^-1*f1^-1", "f2^-1*f3*(f2^-1*f1)^2*f3^-1*f2*f4^-1*f3*f1^-1*f4^-2*f1^-1*f3^-1*f4^-1*f3^-2*f4^-1" ], lambda := [ "E(3)^2", "1", "E(3)", "1", "1" ], chirho := [ "4*E(3)^2", "3*E(3)+E(3)^2", "E(3)", "0", "-4" ]),
  rec(pos := 22, n := -1, Hsize := 576, o := 6, words := [ "f3^-1*f2^-1*f1^-1*f2*f3*f4*f3^-1*f1*f2^-1", "f2^-1*f3*f1*f2^-1*f3^-1*f4^-1*f1*f4^-1*f2^-1*f1^-1", "f2*f3^-1*f2*f1^-1*f2*f3^-1*f2*f4^-1*f1*f4^-1*f3^-1", "f2^-1*f3^-1*f1^-1*f3^-1*f2*f4*f1^-1*f3^-1*f4*f2*f3*f2" ], lambda := [ "-E(3)^2", "E(3)^2", "E(3)^2", "1" ], chirho := [ "0", "0", "0", "-2" ]),
  rec(pos := 23, n := 1, Hsize := 108, o := 3, words := [ "f2^-1*f3^-1*f2*f1^-1*f2*f3^-1*f2*f4^-1*f1*f4^-1*f3^-1*f2^-1", "f3*f2*(f4^-1*f3*f1)^2*f4^-1*f2*f1^-1*f4^-1*f3^-1*f1^-1*f4^-1", "(f2*f3^-1)^2*f4^-1*f1*f3*f4^-1*f3*f1*f4^-1*f2*f4^-1*f1^-1*f2^-1*f3", "f2^-1*f3*(f2^-1*f1)^2*f3^-1*f2*f4^-1*f3*f1^-1*f4^-2*f1^-1*f3^-1*f4^-1*f3^-2*f4^-1" ], lambda := [ "1", "1", "E(3)", "1" ], chirho := [ "0", "3*E(3)+E(3)^2", "-2", "-4" ]),
  rec(pos := 24, n := -1, Hsize := 1152, o := 6, words := [ "f2^-1*f1^-1*f4*f3^-1*f4*f3*f2^-1*f1*f2^-1*f3^-1*f2", "f1*f2*f4*f1^-1*f3*f4*f1*f2^-1*f3*f2", "f2*f1^-1*f2*f4^-1*f1*f4^-1", "f2^-1*f1*f2^-1*f4^-1*f1*f4^-1*f2^-1*f1*f2^-1" ], lambda := [ "E(3)^2", "1", "1", "-1" ], chirho := [ "0", "0", "1", "0" ]),
  rec(pos := 25, n := -1, Hsize := 576, o := 6, words := [ "f3^-1*f2^-1*f1^-1*f2*f3*f4*f3^-1*f1*f2^-1", "f2^-1*f3*f1*f2^-1*f3^-1*f4^-1*f1*f4^-1*f2^-1*f1^-1", "f2*f3^-1*f2*f1^-1*f2*f3^-1*f2*f4^-1*f1*f4^-1*f3^-1", "f2^-1*f3^-1*f1^-1*f3^-1*f2*f4*f1^-1*f3^-1*f4*f2*f3*f2" ], lambda := [ "-E(3)^2", "E(3)^2", "-E(3)^2", "1" ], chirho := [ "0", "0", "0", "-2" ]),
  rec(pos := 26, n := -1, Hsize := 576, o := 6, words := [ "f2^-1*f3^-1*(f2^-1*f1)^2*f3*f4^-1*f3^-1*f1*f4^-1*f2^-1", "f3*f2*f1^-1*f2^-1*f3^-1*f4^-1*f3*f2^-1", "f2*f3^-1*f2*f4^-1*f3*f1*f4^-1*f2^-1*f3*f1*f2^-1*f1*f2", "f1^-1", "f2^-1*f3*(f2^-1*f1)^2*f3^-1*f2*f4^-1*f3*f1^-1*f4^-2*f1^-1*f3^-1*f4^-1*f3^-2*f4^-1" ], lambda := [ "E(3)^2", "-E(3)", "-1", "E(3)", "1" ], chirho := [ "2*E(3)^2", "-2*E(3)", "-2", "-3*E(3)-2*E(3)^2", "-4" ]),
  rec(pos := 27, n := -1, Hsize := 486, o := 3, words := [ "f3^-1*(f2^-1*f1)^2*f3^-1*f4^-1*f1*f4^-1*f2^-1*f1", "f2^-1*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1*f3*f4", "f3*f4*f3*f1*f4^2*f1*f3^-1*f4*f2*f3*(f1^-1*f2)^2*f3*f2" ], lambda := [ "1", "E(3)^2", "E(3)" ], chirho := [ "-E(3)", "4*E(3)^2", "3*E(3)+E(3)^2" ]),
  rec(pos := 28, n := -1, Hsize := 486, o := 6, words := [ "f3^-1*(f2^-1*f1)^2*f3^-1*f4^-1*f1*f4^-1*f2^-1*f1", "f2^-1*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1*f3*f4", "f3*f4*f3*f1*f4^2*f1*f3^-1*f4*f2*f3*(f1^-1*f2)^2*f3*f2" ], lambda := [ "-E(3)", "1", "E(3)" ], chirho := [ "-E(3)", "4*E(3)^2", "3*E(3)+E(3)^2" ]),
  rec(pos := 29, n := -1, Hsize := 486, o := 3, words := [ "f3^-1*(f2^-1*f1)^2*f3^-1*f4^-1*f1*f4^-1*f2^-1*f1", "f2^-1*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1*f3*f4", "f3*f4*f3*f1*f4^2*f1*f3^-1*f4*f2*f3*(f1^-1*f2)^2*f3*f2" ], lambda := [ "1", "E(3)^2", "1" ], chirho := [ "-E(3)", "4*E(3)^2", "3*E(3)+E(3)^2" ]),
  rec(pos := 30, n := -1, Hsize := 324, o := 6, words := [ "f1*f2^-1*f3*f1*f4^-1*f2^-1*f1*f3*f4^-1*f2*f3", "f2^-1*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1^-1*f3*f4", "f1*f2^-1*f4*f1*f3^-1*f4*f3*(f1^-1*f2)^2*f3*f2^-1", "f2*f3^-1*f2*f1*f4^-1*f1^-1*f2^-1*f3", "f2*f1*f2*f4^-1*f1*f4^-1*f2^-1*f1^-1" ], lambda := [ "-1", "E(3)", "1", "1", "1" ], chirho := [ "-1", "-E(3)+2*E(3)^2", "2*E(3)-E(3)^2", "1", "0" ]),
  rec(pos := 31, n := 1, Hsize := 18, o := 6, words := [ "f2^-1*f3^-1*f2*f1^-1*f2*f3^-1*f2*f4^-1*f1*f4^-1*f3^-1*f2^-1", "(f2*f3^-1)^2*f4^-1*f1*f3*f4^-1*f3*f1*f4^-1*f2*f4^-1*f1^-1*f2^-1*f3" ], lambda := [ "-1", "E(3)" ], chirho := [ "0", "-2" ]),
  rec(pos := 32, n := -1, Hsize := 648, o := 3, words := [ "f4*f1^-1*f3*f4*f1^-1*f2^-1", "f2*f1*f2*f4*f1^-1*f3*f4", "f2^-1*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1*f3*f4" ], lambda := [ "1", "E(3)^2", "E(3)^2" ], chirho := [ "0", "-E(3)^2", "4*E(3)^2" ]),
  rec(pos := 33, n := -1, Hsize := 432, o := 3, words := [ "f3^-1*f2^-1*f1*f2*f3^-1*f2*f4^-1*f3^-1*f2*f3^-1*f4^-1*f1^-1", "f2*f3*f4*f2^-1*f1^-1*f2^-1*f3^-1*f2", "f2*f1^-1*f4*f1*f2^-1" ], lambda := [ "E(3)^2", "E(3)", "1" ], chirho := [ "2*E(3)^2", "2", "-2*E(3)-3*E(3)^2" ]),
  rec(pos := 34, n := -1, Hsize := 480, o := 15, words := [ "f1*f2*f4*f1^-1*f3*f4*f3^-1*f2^-1*f1^-1*f3*f2^-1", "f2^-1*(f1*f4^-1)^2*f2" ], lambda := [ "E(15)^11", "1" ], chirho := [ "E(3)", "0" ]),
  rec(pos := 35, n := -1, Hsize := 432, o := 3, words := [ "f3^-1*f2^-1*f1*f2*f3^-1*f2*f4^-1*f3^-1*f2*f3^-1*f4^-1*f1^-1", "f2*f3*f4*f2^-1*f1^-1*f2^-1*f3^-1*f2", "f2*f1^-1*f4*f1*f2^-1" ], lambda := [ "E(3)^2", "E(3)^2", "E(3)" ], chirho := [ "2*E(3)^2", "2", "-2*E(3)-3*E(3)^2" ]),
  rec(pos := 36, n := -1, Hsize := 384, o := 6, words := [ "f1^-1*f2*f3*f1^-1*f3^-1*f2*f4*f1^-1*f3^-1*f4*f2*f3*f2^-1", "f2*f3*f2*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2*f1^-1*f2^-1*f3*f4^-1*f1^-1*f2^-1", "f2*f3^-1*f2*f1^-1*f2*f3^-1*f2*f4^-1*f1*f4^-1*f3^-1" ], lambda := [ "-E(3)", "E(3)^2", "-E(3)^2" ], chirho := [ "2*E(3)", "0", "0" ]),
  rec(pos := 37, n := -1, Hsize := 144, o := 6, words := [ "f3*f1*f2^-1*f1*f3*f2^-1*f4^-1*f3^-1*f1*f4^-1*f2^-1", "f2*f3^-1*f1^-1*f4*f1*f2^-1", "f2*f3^-1*f2*f4^-1*f3*f1*f4^-1*(f2^-1*f3*f1)^2", "f2*f1^-1*f4*f1*f2^-1", "f1*f2^-1*(f3*f4^-1)^2*f2*f1^-1" ], lambda := [ "-E(3)^2", "1", "-1", "1", "-1" ], chirho := [ "2*E(3)^2", "2", "-2", "-2*E(3)-3*E(3)^2", "0" ]),
  rec(pos := 38, n := -1, Hsize := 144, o := 3, words := [ "f2*f3*f2*f4^-1*f3*f1*f4^-1*f2*f3*f1*f4^-2*f1*f2^-1", "f2*f3^-1*f1^-1*f4*f1*f2^-1", "f2*f3^-1*f2*f4^-1*f3*f1*f4^-1*(f2^-1*f3*f1)^2", "f1^-1*f2^-1*f3*f4*f3*f1*f4^2*f1*f3^-1*f4*f2^-1*f3*(f1^-1*f2)^2*f3*f2^-1", "f1*f2^-1*(f3*f4^-1)^2*f2*f1^-1" ], lambda := [ "E(3)^2", "1", "1", "1", "1" ], chirho := [ "2*E(3)", "2", "-2", "3*E(3)+E(3)^2", "0" ]),
  rec(pos := 39, n := 1, Hsize := 144, o := 6, words := [ "f2*f3*f2*f4^-1*f3*f1*f4^-1*f2*f3*f1*f4^-2*f1*f2^-1", "f2*f3^-1*f1^-1*f4*f1*f2^-1", "f2*f3^-1*f2*f4^-1*f3*f1*f4^-1*(f2^-1*f3*f1)^2", "f1^-1*f2^-1*f3*f4*f3*f1*f4^2*f1*f3^-1*f4*f2^-1*f3*(f1^-1*f2)^2*f3*f2^-1", "f1*f2^-1*(f3*f4^-1)^2*f2*f1^-1" ], lambda := [ "-E(3)^2", "1", "-1", "1", "-1" ], chirho := [ "2*E(3)", "2", "-2", "3*E(3)+E(3)^2", "0" ]),
  rec(pos := 40, n := 1, Hsize := 144, o := 3, words := [ "f3*f1*f2^-1*f1*f3*f2^-1*f4^-1*f3^-1*f1*f4^-1*f2^-1", "f2*f3^-1*f1^-1*f4*f1*f2^-1", "f2*f3^-1*f2*f4^-1*f3*f1*f4^-1*(f2^-1*f3*f1)^2", "f3^-1*f1*f2*f3^-1*f2*f4^-1*f3^-1*f2*f3^-1*f4^-1*f1^-1", "f1*f2^-1*(f3*f4^-1)^2*f2*f1^-1" ], lambda := [ "E(3)^2", "1", "1", "1", "1" ], chirho := [ "2*E(3)^2", "2", "-2", "-E(3)+2*E(3)^2", "0" ]),
  rec(pos := 41, n := 1, Hsize := 54, o := 6, words := [ "f3*f4*f1^-1*f4*(f1*f2^-1)^2*f3", "f3*f1*(f4^-1*f1*f3)^2*f1*f3*f4", "f2^-1*f3*(f2^-1*f1)^2*f3^-1*f2*f4^-1*f3*f1^-1*f4^-2*f1^-1*f3^-1*f4^-1*f3^-2*f4^-1" ], lambda := [ "E(3)^2", "E(3)", "-1" ], chirho := [ "E(3)", "E(3)", "-4" ]),
  rec(pos := 42, n := 1, Hsize := 576, o := 3, words := [ "f2^-1*f3^-1*(f2^-1*f1)^2*f3*f4^-1*f3^-1*f1*f4^-1*f2^-1", "f3*f2*f1^-1*f2^-1*f3^-1*f4^-1*f3*f2^-1", "f2*f3^-1*f2*f4^-1*f3*f1*f4^-1*f2^-1*f3*f1*f2^-1*f1*f2", "f1^-1", "f2^-1*f3*(f2^-1*f1)^2*f3^-1*f2*f4^-1*f3*f1^-1*f4^-2*f1^-1*f3^-1*f4^-1*f3^-2*f4^-1" ], lambda := [ "E(3)^2", "E(3)", "1", "E(3)", "1" ], chirho := [ "2*E(3)^2", "-2*E(3)", "-2", "-3*E(3)-2*E(3)^2", "-4" ]),
  rec(pos := 43, n := -1, Hsize := 432, o := 6, words := [ "f3^-1*f2^-1*f1*f2*f3^-1*f2*f4^-1*f3^-1*f2*f3^-1*f4^-1*f1^-1", "f2*f3*f4*f2^-1*f1^-1*f2^-1*f3^-1*f2", "f2*f1^-1*f4*f1*f2^-1" ], lambda := [ "E(3)^2", "-E(3)^2", "1" ], chirho := [ "2*E(3)^2", "2", "-2*E(3)-3*E(3)^2" ]),
  rec(pos := 44, n := -1, Hsize := 432, o := 3, words := [ "f3^-1*f2^-1*f1*f2*f3^-1*f2*f4^-1*f3^-1*f2*f3^-1*f4^-1*f1^-1", "f2*f3*f4*f2^-1*f1^-1*f2^-1*f3^-1*f2", "f2*f1^-1*f4*f1*f2^-1" ], lambda := [ "E(3)^2", "1", "1" ], chirho := [ "2*E(3)^2", "2", "-2*E(3)-3*E(3)^2" ]),
  rec(pos := 45, n := -1, Hsize := 486, o := 3, words := [ "f2*f1*f4^-1*f1^-1*f2", "f3^-1*f2^-1*f4*f3^-1*f4*f1*f2*f3^-1*f2*f1^-1*f2*f3" ], lambda := [ "E(3)^2", "E(3)^2" ], chirho := [ "-2*E(3)-E(3)^2", "E(3)^2" ]),
  rec(pos := 46, n := -2, Hsize := 432, o := 6, words := [ "f1^-1*f2*f4*f1^-1*f4*f3^-1", "f2^-1*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1*f3*f4", "f2*f4*f3^-1*f4*f1*f2*f3^-1*f2*f1^-1*f3^-1*f2^-1", "f1*f2^-1*(f3*f4^-1)^2*f2*f1^-1" ], lambda := [ "1", "E(3)^2", "E(3)", "-1" ], chirho := [ "0", "4*E(3)^2", "E(3)", "0" ]),
  rec(pos := 47, n := -1, Hsize := 432, o := 3, words := [ "f3^-1*f2^-1*f1*f2*f3^-1*f2*f4^-1*f3^-1*f2*f3^-1*f4^-1*f1^-1", "f2*f3*f4*f2^-1*f1^-1*f2^-1*f3^-1*f2", "f2*f1^-1*f4*f1*f2^-1" ], lambda := [ "E(3)^2", "1", "E(3)^2" ], chirho := [ "2*E(3)^2", "2", "-2*E(3)-3*E(3)^2" ]),
  rec(pos := 48, n := -1, Hsize := 384, o := 6, words := [ "f1^-1*f2*f3*f1^-1*f3^-1*f2*f4*f1^-1*f3^-1*f4*f2*f3*f2^-1", "f2*f3*f2*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2*f1^-1*f2^-1*f3*f4^-1*f1^-1*f2^-1", "f2*f3^-1*f2*f1^-1*f2*f3^-1*f2*f4^-1*f1*f4^-1*f3^-1" ], lambda := [ "-E(3)", "-E(3)^2", "E(3)^2" ], chirho := [ "2*E(3)", "0", "0" ]),
  rec(pos := 49, n := -1, Hsize := 324, o := 12, words := [ "f4^-1*f2^-1*f4^-1*f1*f3*f4^-1*f3*f1*f4^-1", "f2^-1*f3^-1*f2*f3^-1*f1*f2*f4*f3*f1^-1*f4*f1^-1*f2", "f2*f3*f2*f1^-1*f2*f3^-1*f4*f3*f1^-1*f4*f1^-1*f2", "f3^-1*f2*f1*f4^-1*f1*f3*f2*f4^-1*f1*f3*f4^-2*f1*f2*f3^-1" ], lambda := [ "-E(12)^11", "E(3)", "E(3)", "1" ], chirho := [ "0", "-2*E(3)^2", "E(3)", "-2" ]),
  rec(pos := 50, n := 1, Hsize := 243, o := 3, words := [ "f2*f3*f2*f4*f1^-1*f3^-1*f4*f3^-1*f1^-1*f4*f2^-1*f4^-1*f1*f4^-1*f2^-1*f1", "f2^-1*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1*f3*f4", "f3*f4*f3*f1*f4^2*f1*f3^-1*f4*f2*f3*(f1^-1*f2)^2*f3*f2", "f2*f3^-1*f2*f4*f3^-1*f1^-1*f2*f4*f1^-1*f3^-1*f2^-1*f4^2*f1^-1*f3*f4" ], lambda := [ "E(3)^2", "1", "E(3)^2", "1" ], chirho := [ "E(3)", "4*E(3)^2", "3*E(3)+E(3)^2", "E(3)^2" ]),
  rec(pos := 51, n := -1, Hsize := 216, o := 3, words := [ "f2*f3*f2*f1*f2*f3^-1*f2*f4^-1*f3*f1^-1*f4^-2*f1^-1*f3^-1*f4^-1*f3^-2*f4^-2", "f3^-1*f2^-1*f1*f2*f3^-1*f2*f4^-1*f3^-1*f2*f3^-1*f4^-1*f1^-1", "f2*f1^-1*f4*f1*f2^-1", "(f2*f3)^2*f1*f4^-1*f2^-1*f1*f3*f4^-1*f2*f3^-1*f2^-1" ], lambda := [ "1", "1", "E(3)", "1" ], chirho := [ "2*E(3)", "2*E(3)^2", "-2*E(3)-3*E(3)^2", "-2" ])
];;

vals := [];;   # vals[i][k] = < tau_k |_{H_i}, chi_i >
gens := [];; lam := [];; val := 0;; m := 1;; tH := 0;; H := 0;; chi := 0;;   # declared before use inside functions
allok := true;;
for row in ROWS do
  gens := List(row.words, s -> EvalString(s));
  H := Subgroup(P, gens);
  tH := CharacterTable(H);
  okH := Size(H) = row.Hsize;
  okrho := List(gens, g -> rhochar[posP(g)]) = List(row.chirho, EvalString);
  lam := List(row.lambda, EvalString);
  lin := Filtered(Irr(tH), x -> x[1] = 1);
  matches := Filtered(lin, x -> List(gens, g -> g^x) = lam);
  if Length(matches) <> 1 then Print("ROW ", row.pos, " : ", Length(matches), " linear characters match lambda\n"); allok := false; continue; fi;
  chi := matches[1];
  m := Order(chi);
  ram := [];   # [ell, exponent, multiplicity]
  for d in datum do
    for dc in DoubleCosetRepsAndSizes(P, H, Subgroup(P, [d[1]])) do
      x := dc[1]; l := dc[2] / Size(H); y := x * d[1]^l * x^-1;
      if not y in H then Error("double coset rep"); fi;
      val := y^chi;
      e := First([0..m-1], k -> E(m)^k = val);
      Add(ram, [l, e, d[2]]);
    od;
  od;
  q := (-2 * Index(P, H) + Sum(ram, r -> r[3] * (r[1] - 1)) + 2) / 2;
  ex := Collected(Concatenation(List(Filtered(ram, r -> r[2] <> 0), r -> ListWithIdenticalEntries(r[3], r[2]))));
  s := Sum(ex, p -> p[2]);
  if s > 0 then dd := Gcd(Concatenation([m], List(ex, p -> p[1]))); else dd := "-"; fi;
  Add(vals, List(irr, tau -> ScalarProduct(tH, RestrictedClassFunction(tau, H), chi)));
  Print("ROW ", row.pos, " n=", row.n, " H=", Size(H), " m=", m, " q=", q, " s=", s, " h=", 2*q - 2 + s, " d=", dd,
        " exps=", ex, " |H|ok=", okH, " rho_on_gens_ok=", okrho, " order_matches_archive=", m = row.o, "\n");
  allok := allok and okH and okrho and m = row.o;
od;
Print("all rows: |H|, rho on generators, order of chi agree with the archive data: ", allok, "\n");
n := List(ROWS, r -> r.n);;
S := List(nonreal, k -> Sum([1..Length(ROWS)], i -> n[i] * (vals[i][k] - vals[i][conjpos[k]])));;
expected := function(k) if k = rhopos then return 1; elif k = rhobarpos then return -1; else return 0; fi; end;;
Print("identity, free part: sum_i n_i (<tau|H_i,chi_i> - <tau-bar|H_i,chi_i>) = +1 at rho, -1 at rho-bar, 0 elsewhere: ",
      ForAll([1..Length(nonreal)], j -> S[j] = expected(nonreal[j])), "\n");
Print("nonzero values of that sum: ", Filtered(List([1..Length(nonreal)], j -> [nonreal[j] = rhopos, nonreal[j] = rhobarpos, S[j]]), t -> t[3] <> 0), "\n");
Q := List(quat, k -> Sum([1..Length(ROWS)], i -> n[i] * vals[i][k]));;
Print("identity, torsion part: sum_i n_i <tau|H_i,chi_i> for the quaternionic tau: ", Q, " ; all even: ", ForAll(Q, IsEvenInt), "\n");
# columns for comparison with Table 2 (one member of each pair: rho for the pair of rho, else the lower index)
# (printed sorted, since GAP's order of Irr is not reproducible across runs; the sign of each non-rho column
#  depends on which member of the pair is listed, and is normalised so that the first nonzero entry is positive)
normsign := function(v) local f; f := First(v, x -> x <> 0); if f <> fail and f < 0 then return -v; fi; return v; end;;
cols := [];;
for k in nonreal do
  if k = rhopos then
    Add(cols, [irr[k][1], true, List([1..Length(ROWS)], i -> vals[i][k] - vals[i][conjpos[k]])]);
  elif k < conjpos[k] and conjpos[k] <> rhopos then
    Add(cols, [irr[k][1], false, normsign(List([1..Length(ROWS)], i -> vals[i][k] - vals[i][conjpos[k]]))]);
  fi;
od;
Sort(cols);
for c in cols do Print("COLFREE ", c[1], " ", c[2], " ", c[3], "\n"); od;
qcols := List(quat, k -> [irr[k][1], List([1..Length(ROWS)], i -> vals[i][k] mod 2)]);;
Sort(qcols);
for c in qcols do Print("COLQUAT ", c[1], " ", c[2], "\n"); od;
QUIT;
