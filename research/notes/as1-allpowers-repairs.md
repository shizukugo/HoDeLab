# Repairs R1, R2, R6 to the all-powers chain (rStation 67 Prop. 6.1 via rStation 56 §9)

**Status: citation repairs (orchestrator, Phase AS, 2026-12-21); awaiting blind review. Not a proof of the Hodge conjecture.** rStation 56, 67 and 3 are unrefereed AI-agent preprints. Moonen–Zarhin = B. Moonen, Yu. Zarhin, *Hodge classes on abelian varieties of low dimension*, Math. Ann. 315 (1999), arXiv:math/9901113v2 (cited "MZ"). Milne = J. S. Milne, *The Tate and standard conjectures for certain abelian varieties*, arXiv:2112.12815v2. Markman = E. Markman, *Cycles on abelian 2n-folds of Weil type from secant sheaves on abelian n-folds*, arXiv:2502.03415v2.

**Setting.** rStation 67 Prop. 6.1 reduces "Hodge conjecture on all powers of every $\mathbf Q(i)$-Weil sixfold" for nonsimple members to rStation 56 §9 (written for an arbitrary imaginary quadratic $k$). Throughout, $k=\mathbf Q(i)$ and the Weil space $W_k(A)$ of every $k$-Weil sixfold $A$ is taken as algebraic (the volume-free theorem, `research/notes/ar3-qi-weil-volumefree-note.md`). Within rStation 56, reference [13] is rStation 55, [14] is MZ, [16] is Milne, [17] is rStation 3 v3.

Milne's criterion used below (Milne Thm 1.8, as quoted in the packet): if $(A,k)$ is *almost-neat* — the Hodge group of $A$ is the kernel of the total $k$-determinant on the polarization centralizer, up to the conditions stated there — and the $k$-Weil classes on $A$ are algebraic, then the Hodge conjecture holds on all powers of $A$. Cor. 1.11: for $A$ a simple abelian threefold and $B$ a CM elliptic curve, the Hodge conjecture holds for all $A^r\times B^s$.

## R1 · rStation 56 §9.2, case $B_4\times E$

**Defect.** "The product-group results of [13, Theorem 0.2, Proposition 3.8 and Section 5.11]": in rStation 56's bibliography [13] is rStation 55.

**Repair.** Read **MZ** throughout:
- MZ Prop. (3.8): for an abelian variety $X$ and an elliptic curve $E$ with $\operatorname{Hom}(E,X)=0$, either $\operatorname{Hg}(X\times E)=\operatorname{Hg}(X)\times\operatorname{Hg}(E)$, or $\operatorname{End}^0(E)=k'$ is imaginary quadratic and there is an embedding of $k'$ into the centre of $\operatorname{End}^0(X)$.
- MZ Thm (0.2), case (g) and part (iii): $X_1$ an elliptic curve with CM by $k'$, $X_2$ a simple fourfold with $k'\hookrightarrow\operatorname{End}^0(X_2)$ acting on $T_{X_2,0}$ with multiplicities $(1,3)$.
- MZ (5.11): Case 1 (multiplicities $(2,2)$) gives the product group; Case 2 (multiplicities $(1,3)$) gives $\operatorname{Hg}(X)=H=\{(u,g)\in U_{k'}\times U_F(V_Y,\psi):u^2\det_{k'}(g)=1\}$ (rStation 56 (27)), the text stating that $\operatorname{Hg}(Y)=U_F(V_Y,\psi)$ there, i.e. $B_4$ is neat in this case (this is R4).

So the dichotomy of rStation 56 §9.2 ("separate the two factors except when $E$ has CM by $k'\subset\operatorname{End}^0(B_4)$ acting with signature $(1,3)$ or $(3,1)$; then (27)") is exactly MZ (3.8) + (5.11), with (0.2)(g) the statement-level summary. The rest of §9.2 (almost-neat via (27); split polarization by Milne Prop. 1.6 after rescaling one elliptic copy; Markman's split-sixfold theorem for the $k'$-Weil classes of $B_4\times E^2$, Markman Thm 1.5.1 with discriminant $(-1)^n$ by his Lemma 3.1.3; Milne Thm 1.8) is unchanged.

## R2 · rStation 56 §9.3, two CM threefold factors

**Defect.** "For two CM factors the needed statement is already [16, Proposition 5]": Milne has no Proposition 5; the intended source is rStation 3 v3 Prop. 5 ([17]).

**Repair (chosen route: torus computation + Milne Thm 1.8 directly).** Let $A\sim B\times C$ with $B,C$ nonisogenous simple CM threefolds, CM fields $L_B,L_C$ (sextic, each containing $k$, which is then their unique imaginary quadratic subfield), and opposite $k$-signatures $(1,2)$, $(2,1)$.
1. *(Joint Hodge torus; CITED, unrefereed: rStation 3 v3 Prop. 5, Step 1.)* $\operatorname{Hg}(B\times C)=U_{L_B}\times_{U_k}U_{L_C}$, the fibre product of the full norm-one tori over $U_k$ via the relative norms (oppositely oriented), and it is connected.
2. *(Almost-neat.)* The fibre product is the kernel of $\rho=N_{L_B/k}\cdot N_{L_C/k}^{-1}$ restricted to $U_{L_B}\times U_{L_C}$, i.e. of the total $k$-determinant on the polarization centralizer of $(A,k)$ intersected with $\operatorname{Hg}$'s ambient torus; this is the almost-neat condition of Milne Thm 1.8 for $(A,k)$.
3. *(Weil classes.)* $A$ is a $k$-Weil sixfold, so $W_k(A)$ is algebraic by the hypothesis of this note (for $k=\mathbf Q(i)$: the volume-free theorem). For an arbitrary $k$ (as in rStation 56) use instead the split rescaling of §9.3 ($q=-d$, determinant $dq^3=-d^4\equiv-1$ mod norms) and Markman Thm 1.5.1.
4. Milne Thm 1.8 gives HC on all powers of $B\times C$.

The alternative in rStation 56 (contract Weil-fourfold classes on $B\times E_k$ and $C\times E_k$ given by Milne Cor. 1.11) is not needed. The only unrefereed input of R2 is rStation 3 Prop. 5 Step 1.

## R6 · quaternionic surfaces in MZ Lemma (3.4) (rStation 56 §§9.2, 9.4, 9.5)

**Defect.** rStation 56 applies MZ Lemma (3.4) (product Hodge group for $X_1\times X_2$ when $\operatorname{Hom}(X_1,X_2)=0$ and the Hodge Lie algebra of one factor is $\mathbf Q$-simple of non-compact type with a unique length-one faithful representation, as stated in MZ (3.4)) to an indefinite quaternionic surface $S$ without justifying the hypothesis.

**Repair.** For a simple abelian surface $S$ (so $g=2\le3$):
- MZ Prop. (2.4)(i): $\mathfrak{hg}(S)$ is of non-compact type;
- MZ Prop. (2.4)(iii): $\operatorname{Hg}(S)$ is $\mathbf Q$-simple (the exception in (iii) concerns $\dim=3$ only), and then it has exactly one faithful irreducible representation over $\mathbf Q$ of length one (proof of (iii) via MZ Remark (1.7), the type-$C_\ell$ statement).

Hence MZ Lemma (3.4) applies to $S\times X$ for any $X$ with $\operatorname{Hom}(S,X)=0$, which is how rStation 56 uses it (§9.2: $B_4\times C_2$; §9.4: $S\times(B_3\times E_k)$; §9.5: distinct surfaces and elliptic factors).

## Unchanged and still to audit
rStation 56 §9.1 (type-III fourfold volume tensors on all powers), §9.4 case (f) (MZ (0.2)(ii)), and §9.5 (MZ (0.1)(iv) and the multiplicity argument) — proof bodies under blind review in Phase AS.

## Errata (appended 2026-12-21 after the AS-1 blind review, `research/reviews/as1-allpowers-closure-blind.md`; text above unchanged; not re-reviewed)

1. **R1.** The exceptional case requires $k'$ to embed in the **centre** of $\operatorname{End}^0(B_4)$ (MZ (3.8)); rStation 56 §9.2's "$k'\subset\operatorname{End}^0(B_4)$" must be read that way. The reviewer's parity count shows a second quadratic subfield cannot act with $(2,2)$ when $k'$ acts with $(1,3)$, so $B_4$ is neat as required.
2. **R2 Step 2 (wrong group).** Replace by: in Milne's set-up the relevant ambient torus is $S(A)=U_{L_B}\times U_{L_C}$ (not $\mathrm{SU}(\varphi)$); with $\rho=N_{L_B/k}\cdot N_{L_C/k}$ in the Weil orientation (the two $k$-signatures being opposite), $\ker\rho\cap S(A)$ is the fibre product of Step 1, and it is connected because the defining character is primitive. This is the almost-neat condition of Milne Thm 1.8. The reviewer recomputed Step 1 exactly for two CM types on the same sextic field (pair ranks only 4 = isogenous or 6 = full fibre product in the relevant sense; no intermediate case); the case of different normal closures remains standard but uncomputed.
3. **rStation 56 §9.1, type III (repair of a sketched step).** The van Geemen–Verra citation is not needed. For a simple type-III fourfold $B$ with imaginary quadratic subfield: the Lefschetz group $L(B)$ has two components with identity component $\operatorname{MT}(B)$ (Hodge group; Milne 1999, standard, not re-read); a non-Lefschetz Weil class is algebraic by Markman Cor. 1.6.1 (Weil classes on Weil fourfolds); hence the motivic (algebraic-cycle) group is a proper closed subgroup of $L(B)$ containing $\operatorname{MT}(B)$, so equals $\operatorname{MT}(B)$, giving HC on all powers of $B$.
