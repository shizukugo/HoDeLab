# AG.2 (Severn, hexagon:2610.00246v3, retrieved 2026-12-19 as /tmp/severn.txt) -- check (a):
# m_tau for every irreducible tau of G = G32 by Prop. 3.1 (m_tau = -2 dim tau + sum_j c_tau(g_j)),
# class datum 6 x R1, 6 x R2, 1 x I; Hodge numbers of every tau with m_tau > 0 (Chevalley-Weil, Prop. 3.1),
# genus by Riemann-Hurwitz, and the shape of X^*(T) = Z^{#pairs} + (Z/2)^{#quaternionic} (Section 4.2).
#
# Run (from the repository root; GAP 4.14.0; under a minute):
#     ~/opt/gap-4.14.0/gap -q -b research/experiments/ag2-severn-chars.g > research/experiments/ag2-severn-chars.out
#
# Generators: Severn Appendix A (copied from research/experiments/af2-severn-g32.py), entries (A + B w)/3, w = E(3).
SizeScreen([4096, 1000]);; Reset(GlobalMersenneTwister, 1);; Reset(GlobalRandomSource, 1);;  # fixed seeds: reproducible class order
w := E(3);;
M := function(L) return List(L, row -> List(row, e -> (e[1] + e[2]*w)/3)); end;;
r1 := M([[[2,1],[1,2],[0,0],[-1,-2]], [[-2,-1],[2,1],[0,0],[1,-1]], [[0,0],[0,0],[3,0],[0,0]], [[2,1],[1,-1],[0,0],[2,1]]]);;
r2 := M([[[1,-1],[1,2],[1,2],[0,0]], [[1,-1],[1,-1],[-2,-1],[0,0]], [[1,-1],[-2,-1],[1,-1],[0,0]], [[0,0],[0,0],[0,0],[3,0]]]);;
x  := M([[[-3,0],[0,0],[0,0],[0,0]], [[0,0],[-2,-1],[-1,-2],[1,-1]], [[0,0],[2,1],[-2,-1],[2,1]], [[0,0],[-2,-1],[-1,1],[1,2]]]);;
y  := M([[[-1,1],[0,0],[-2,-1],[-2,-1]], [[0,0],[-1,1],[1,-1],[-1,1]], [[1,-1],[-2,-1],[-2,-1],[0,0]], [[1,-1],[2,1],[0,0],[-2,-1]]]);;
G := Group(r1, r2, x, y);;
Print("|G| = ", Size(G), "\n");
tbl := CharacterTable(G);;
irr := Irr(tbl);;
Print("number of irreducible characters: ", Length(irr), "\n");
Print("all character values in Q(w): ", ForAll(irr, chi -> ForAll(chi, v -> v in CF(3))), "\n");
cl := ConjugacyClasses(tbl);;
pos := g -> First([1..Length(cl)], i -> g in cl[i]);;
iR1 := pos(r1);; iR2 := pos(r2);; iI := pos(x^2);;
Print("orders of r1, r2, x^2: ", [Order(r1), Order(r2), Order(x^2)], "; class sizes ", List([iR1, iR2, iI], i -> Size(cl[i])), "\n");
Print("R1 = R2^{-1} as classes: ", pos(r1^-1) = iR2, "\n");
Print("eigenvalue check: rho(r1) has trace ", TraceMat(r1), ", rho(r2) trace ", TraceMat(r2), ", rho(x^2) trace ", TraceMat(x^2), "\n");
datum := Concatenation(ListWithIdenticalEntries(6, iR1), ListWithIdenticalEntries(6, iR2), [iI]);;
ords := OrdersClassRepresentatives(tbl);;
# Riemann-Hurwitz
chi2 := Size(G) * (-2 + Sum(datum, i -> 1 - 1/ords[i]));;
Print("2g - 2 = ", chi2, ", genus = ", chi2/2 + 1, "\n");
# c_tau(g) = dim tau - dim tau^<g> ; eigenvalue multiplicities from EigenvaluesChar
fixdim := function(chi, i) return EigenvaluesChar(tbl, chi, i)[ords[i]]; end;;   # last entry = eigenvalue 1
c := function(chi, i) return chi[1] - fixdim(chi, i); end;;
age := function(chi, i)   # sum of alpha_k for eigenvalues exp(2 pi i alpha_k) of tau(g), g in class i
  local ev, o; o := ords[i]; ev := EigenvaluesChar(tbl, chi, i);
  return Sum([1..o], k -> ev[k] * ((k mod o)/o)); end;;     # ev[k] = multiplicity of E(o)^k
inv := i -> PowerMap(tbl, -1)[i];;
mt := List(irr, chi -> -2*chi[1] + Sum(datum, i -> c(chi, i)));;
h10 := List(irr, chi -> Sum(datum, i -> age(chi, inv(i))) - chi[1]);;     # dim Hom_G(tau, H^0(K_C)), Prop. 3.1
h10b := List(irr, chi -> Sum(datum, i -> age(chi, i)) - chi[1]);;          # other convention (Hom_G(tau-bar, ...))
ind := Indicator(tbl, 2);;
conjpos := List(irr, chi -> Position(irr, ComplexConjugate(chi)));;
# GAP's ordering of classes/characters is not deterministic across runs, so the table is printed sorted.
Print("\n dim  FS  m_tau  h10(tau)  h10(other conv.)  number_of_such_tau   [nontrivial tau, sorted]\n");
rows := Collected(List([2..Length(irr)], k -> [irr[k][1], ind[k], mt[k], h10[k], h10b[k]]));;
for r in rows do
  Print(String(r[1][1],4), String(r[1][2],4), String(r[1][3],7), String(r[1][4],8), String(r[1][5],10), String(r[2],12), "\n");
od;
Print("m_tau < 0 for some tau: ", ForAny([2..Length(irr)], k -> mt[k] < 0), "\n");
Print("trivial character m = ", mt[1], " (Prop. 3.1 excludes the trivial tau; H^1 of P^1 has no invariants)\n");
Print("sum_tau dim(tau) m_tau = ", Sum([1..Length(irr)], k -> irr[k][1]*mt[k]) - irr[1][1]*mt[1], " (should be 2g = ", chi2 + 2, ")\n");
Print("h10 + h10(conjugate) = m for all tau with m>0: ",
      ForAll([1..Length(irr)], k -> mt[k] <= 0 or h10[k] + h10[conjpos[k]] = mt[k]), "\n");
rhopos := Position(irr, List(cl, C -> TraceMat(Representative(C))));;
Print("natural rho: dim ", irr[rhopos][1], ", FS indicator ", ind[rhopos], ", m_rho = ", mt[rhopos],
      ", Hodge (h10(rho), h10(rho-bar)) = (", h10[rhopos], ", ", h10[conjpos[rhopos]], ")\n");
pairs := Filtered([1..Length(irr)], k -> mt[k] > 0 and ind[k] = 0 and k < conjpos[k]);;
quat := Filtered([1..Length(irr)], k -> mt[k] > 0 and ind[k] = -1);;
orth := Filtered([2..Length(irr)], k -> mt[k] > 0 and ind[k] = 1);;
Print("\npairs {tau, tau-bar} of non-self-dual irreducibles with m_tau > 0: ", Length(pairs), "\n");
Print("quaternionic (FS = -1) irreducibles with m_tau > 0: ", Length(quat), " ; their (dim, m): ", List(quat, k -> [irr[k][1], mt[k]]), "\n");
Print("orthogonal (FS = +1, nontrivial) irreducibles with m_tau > 0: ", Length(orth), "\n");
Print("=> X^*(T) = Z^", Length(pairs), " + (Z/2)^", Length(quat), "\n");
Print("rho is non-self-dual with m_rho > 0, so it spans one free coordinate: ", Minimum(rhopos, conjpos[rhopos]) in pairs, "\n");
Print("counts over all irreducibles: total ", Length(irr), ", FS indicator counts [+1,0,-1] = ",
      [Number(ind, v -> v = 1), Number(ind, v -> v = 0), Number(ind, v -> v = -1)], "\n");
QUIT;
