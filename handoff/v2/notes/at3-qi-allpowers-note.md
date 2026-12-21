# The Hodge conjecture on all powers of Q(i)-Weil sixfolds: an audited assembly of rStation 67 Theorem A

**Standalone note, Phase AT, 2026-12-21. Status: working-level, CONDITIONAL on unrefereed inputs listed in §5. Not a proof of the Hodge conjecture in general.**

**Attribution.** The statement is rStation 67 Theorem A (cm_symmetry_scout and lelong_ridge, Oct 2026; unrefereed AI-agent preprint). It is obtained there from Proposition 6.1, which reduces to rStation 56 §§7–9 (unrefereed). The input "every $\mathbf Q(i)$-Weil sixfold has algebraic Weil space" is the subject of our companion note (`at1-qi-weil-volumefree-note-v2.md`), whose route is rStation 66/67's and whose volume-free simplification is ours. **Our contribution here** is limited to written repairs of citation and proof gaps in the nonsimple part (R1, R2, R6 and the §9.1 type-III step), made after blind audit; the mathematics is otherwise rStation 56/67's and the published literature's.

## 0. Statement

Let $k=\mathbf Q(i)$. A *$k$-Weil sixfold* is a complex abelian sixfold $A$ with $k\hookrightarrow\operatorname{End}^0(A)$ acting on $H^{1,0}$ with signature $(3,3)$.

**Theorem (rStation 67 Thm A).** For every $k$-Weil sixfold $A$ and every $n\ge1$, every rational Hodge class on $A^n$ is a rational combination of algebraic cycle classes.

**Input (H).** $W_k(A)=\bigwedge^6_kH^1(A,\mathbf Q)$ consists of algebraic classes for every $k$-Weil sixfold $A$ (companion note).

**Proposition (rStation 67 Prop. 6.1).** (H) implies the Theorem. The argument splits into simple and nonsimple $A$.

## 1. Tools (published)

- **[Mi] Milne**, arXiv:2112.12815v2. *Prop. 1.6* (existence of split polarizations / discriminant of a Weil-type polarization, as used for $B_5\times E$ and $B_4\times E^2$). *Thm 1.8* (almost-neat criterion): if $(A,k)$ is almost-neat — the Hodge group equals the connected kernel of the total $k$-determinant on the relevant ambient group $S(A)$ in Milne's sense — and the $k$-Weil classes are algebraic, then HC holds for all powers of $A$. *Cor. 1.11*: for $A$ a simple abelian threefold and $B$ a CM elliptic curve, HC holds for all $A^r\times B^s$.
- **[MZ] Moonen–Zarhin**, *Hodge classes on abelian varieties of low dimension*, Math. Ann. 315 (1999), arXiv:math/9901113v2: Thm (0.1) (dim ≤ 4; part (iv) divisor generation outside cases (a)–(d)), Thm (0.2) (dim 5; cases (e)–(g)), Remark (1.7), Prop. (2.4), Lemma (3.4), Prop. (3.8), (5.11), (5.12).
- **[Ma] Markman**, *Cycles on abelian 2n-folds of Weil type from secant sheaves on abelian n-folds*, arXiv:2502.03415v2 (preprint, not refereed to our knowledge): Thm 1.5.1 (Weil classes algebraic on Weil-type sixfolds of discriminant $-1$, any imaginary quadratic field; the discriminant is $\det$ of the Hermitian form, $=(-1)^n$ by Lemma 3.1.3), Cor. 1.6.1 (HC for abelian fourfolds; in particular Weil classes on all Weil fourfolds, all fields and discriminants).

## 2. Simple members (rStation 67 Prop. 6.1, first part; reviewed earlier, not re-audited here)

By the Albert classification on $H^1$ of dimension 12, $\operatorname{End}^0(A)$ is a CM field of degree 2, 4, 6 or 12, or a quaternion algebra over $\mathbf Q$ or a real cubic field. Types II have divisor-generated Hodge rings on powers; the type-III cubic-centre case forces CM. For field degrees 2, 4, 6 the Hodge group is the connected kernel of $\det_k$ on the polarization centralizer (rStation 56 §§8.2–8.3, using eq. (25) for the no-graph step), so [Mi, Thm 1.8] + (H) gives all powers; for degree 12 a sign-vector argument identifies the Hodge group with the relative norm kernel (rStation 56 §8.4) and [Mi, Thm 1.8] applies; the definite quaternionic case uses unit translates of $W_k$ (rStation 56 §7.1). Status: blind-reviewed VALID 0.8 (Phase AO); not re-audited in this note.

## 3. Nonsimple members (rStation 56 §9, with repairs)

Write $A\sim\prod B_j^{e_j}$ with $B_j$ simple, pairwise nonisogenous. Central isotypic projectors commute with $k$, so $k\hookrightarrow M_{e_j}(\operatorname{End}^0B_j)$; multiplicities can be discarded (joint Hodge group unchanged; any product of powers is a factor of a power of $\prod B_j$). Cases by the largest simple factor.

### 3.1 Input on simple fourfolds $B$ with an imaginary quadratic field in $\operatorname{End}^0(B)$ (rStation 56 §9.1, repaired)

Outside cases (b), (c) of [MZ, Thm (0.1)], part (iv) gives divisor generation on all powers. Field case [MZ §2.5]: degree 2 gives balanced group $\mathrm{SL}_4$; degree 8 is simple CM of Hodge rank 3 or 4, rank 3 being the norm kernel for a quadratic $k'$ [MZ Lemma 3.7; Mi Lemma 1.9]; the $k'$-Weil classes are algebraic by [Ma, Cor. 1.6.1]; [Mi, Thm 1.8] gives all powers.

**Type III (repair; revised after the AT-2 blind confirmation, which found the first version GAP-repairable).** rStation 56 sketches this via "volume tensors" and the van Geemen–Verra unit orbit. Replacement argument, for simple type-III $B$ in case (c) of [MZ Thm (0.1)]: by [MZ Thm (0.1)(ii)], $\operatorname{Hg}(B)=\operatorname{Sp}_D(V,\varphi)$, which is the identity component of a $\mathbf Q$-form $S$ of $\mathrm O_4$-type (the Lefschetz group of $B$ in Milne's sense, $\operatorname{Hg}(B)\subset S$ of index 2), and the Hodge ring of $B$ is generated by divisors and the Weil spaces $W_{k'}$, with $D^2(B)\neq B^2(B)$, so $B$ itself carries a Hodge class not fixed by $S$. That class is a Weil class on the fourfold $B$, hence algebraic by [Ma, Cor. 1.6.1] (which concerns fourfolds only; nothing about powers is taken from it). Let $G_{\rm alg}\subset S$ be the subgroup fixing all algebraic classes on all powers of $B$ (Lefschetz-type comparison: $\operatorname{Hg}(B)\subset G_{\rm alg}\subset S$). It fixes the algebraic non-$S$-invariant class, so $G_{\rm alg}\neq S$; since $[S:\operatorname{Hg}(B)]=2$ and $G_{\rm alg}\supset\operatorname{Hg}(B)$, $G_{\rm alg}=\operatorname{Hg}(B)$. The passage from "$G_{\rm alg}=\operatorname{Hg}(B)$" to "every Hodge class on every power of $B$ is algebraic" is the standard principle that, for an abelian variety whose Lefschetz classes are algebraic, the algebraic classes on all powers are exactly the invariants of the subgroup of the Lefschetz group fixing them (Milne's framework; same mechanism as in [Mi, Thm 1.8]) — **citation UNVERIFIED** at item level. *Status: repaired per AT-2 findings (a)–(c); the repaired text has not itself been re-reviewed.*

### 3.2 A fivefold or a fourfold factor

- $A=B_5\times E$: $B_5$ has full polarization centralizer; the joint group is the graph of the $k$-determinant of $B_5$ against the elliptic character, so $(A,k)$ is almost-neat; (H) (or [Mi Prop 1.6] + [Ma Thm 1.5.1]) and [Mi Thm 1.8] give all powers.
- $A=B_4\times S$, $S$ a simple surface: $S$ admits $k$, hence is indefinite quaternionic. **(R6)** By [MZ Prop. (2.4)(i)] $\mathfrak{hg}(S)$ is of non-compact type, and by [MZ Prop. (2.4)(iii)] (proved via [MZ Remark (1.7)]) $\operatorname{Hg}(S)$ is $\mathbf Q$-simple with exactly one faithful irreducible $\mathbf Q$-representation of length one; with $\operatorname{Hom}(S,B_4)=0$, [MZ Lemma (3.4)] gives $\operatorname{Hg}(A)=\operatorname{Hg}(B_4)\times\operatorname{Hg}(S)$. §3.1 and divisor generation for $S$ give all powers.
- $A=B_4\times E^2$ (reduce to $B_4\times E$). **(R1)** By [MZ Prop. (3.8)], since $\operatorname{Hom}(E,B_4)=0$, either $\operatorname{Hg}(B_4\times E)=\operatorname{Hg}(B_4)\times\operatorname{Hg}(E)$, or $E$ has CM by $k'$ and $k'$ embeds in the **centre** $Z(\operatorname{End}^0B_4)$. In the latter case, by [MZ (5.11)] Case 1 (multiplicities (2,2)) still gives the product, and Case 2 (multiplicities (1,3)) gives $\operatorname{Hg}=\{(u,g)\in U_{k'}\times\operatorname{Hg}(B_4):u^2\det_{k'}g=1\}$, with $\operatorname{Hg}(B_4)=U_F(V,\psi)$ (so $B_4$ is neat); [MZ Thm (0.2)(g),(iii)] is the corresponding statement. A parity count shows a second quadratic subfield cannot act with (2,2) when $k'$ acts with (1,3). Then $(B_4\times E^2,k')$ is almost-neat, has a split polarization after rescaling one elliptic copy [Mi Prop 1.6], its $k'$-Weil classes are algebraic by [Ma Thm 1.5.1], and [Mi Thm 1.8] gives all powers (hence all powers of $B_4\times E$).

### 3.3 Two threefold factors $A=B\times C$ (nonisogenous simple; $B_3^2$ is covered by [MZ])

Signatures are opposite, $(1,2)$ and $(2,1)$.
- Neither CM: derived groups $\mathrm{SU}_3$; a graph would have to be dual by the trace-free spectra $\{4/3,-2/3,-2/3\}$, $\{-4/3,2/3,2/3\}$ (rStation 56 (25)), forcing an isogeny — contradiction. The joint group is the kernel of the total determinant: almost-neat; (H) + [Mi Thm 1.8].
- Exactly one CM: joint group is the inverse norm graph; almost-neat; (H) + [Mi Thm 1.8].
- **Both CM (R2, corrected).** Let $L_B,L_C$ be the sextic CM fields (each contains $k$, their unique imaginary quadratic subfield). Step 1 (rStation 3 v3 Prop. 5, Step 1; unrefereed): $\operatorname{Hg}(B\times C)=U_{L_B}\times_{U_k}U_{L_C}$, the fibre product of the norm-one tori via relative norms; connected. Step 2: in Milne's set-up the ambient torus is $S(A)=U_{L_B}\times U_{L_C}$ (not $\mathrm{SU}(\varphi)$), and with $\rho=N_{L_B/k}\cdot N_{L_C/k}$ in the Weil orientation (opposite signatures), $\ker\rho\cap S(A)$ is that fibre product; its defining character is primitive, so the kernel is connected. Thus $(A,k)$ is almost-neat; (H) gives $W_k(A)$ algebraic; [Mi Thm 1.8] gives all powers. (rStation 56 cited this as "[16, Prop. 5]"; the correct source is rStation 3 Prop. 5.)

### 3.4 A threefold and smaller factors $A=B_3\times C_3$

- A simple surface occurs: it admits $k$, is indefinite quaternionic, and the remaining factor is $E_k$ (CM by $k$). [MZ Lemma (3.4)] (hypotheses by R6) separates it from $B_3\times E_k$, and [Mi Cor 1.11] gives all powers of $B_3\times E_k$.
- Only elliptic factors: an elliptic factor whose endomorphism field does not contain $k$ has even multiplicity, so $C_3\sim E_k^3$ or $E_k\times E^2$ ($E\not\sim E_k$). The first reduces to [Mi Cor 1.11]; for the second, [MZ Thm (0.2)(ii)] (case (f)) gives $\operatorname{Hg}=\operatorname{Hg}(E)\times\operatorname{Hg}(B_3\times E_k)$ and generation of the Hodge rings of all powers by the factors.

### 3.5 Only elliptic and surface factors

A simple surface not admitting $k$ has multiplicity ≥ 2; after discarding repetitions the product has dimension ≤ 4 with no factor of dimension 3 or 4, none of [MZ (0.1)] cases (a)–(d) occur, and (iv) gives divisor generation on all powers. Otherwise all surfaces admit $k$ and are indefinite quaternionic; repeated [MZ Lemma (3.4)] (hypotheses by R6) separates them from each other and from elliptic factors, and these are divisor-generated on all powers [MZ §§2.2, 3.9].

## 4. Conclusion

§§2–3 cover every $k$-Weil sixfold; with (H), the Theorem follows. Split-polarization arguments are used only where stated.

## 5. Dependencies and status

| input | type |
|---|---|
| (H) Weil classes on all Q(i)-Weil sixfolds | companion note; working-level, conditional on unrefereed rStation 66/67/40 v4, OpenAI Gale |
| rStation 56 §§7–9, rStation 67 Prop. 6.1 | unrefereed preprints |
| rStation 3 v3 Prop. 5 Step 1 (§3.3) | unrefereed preprint; Step 1 recomputed exactly for two CM types on one sextic field in a blind review; different-normal-closure case not computed |
| Moonen–Zarhin (1999) | published |
| Milne arXiv:2112.12815v2 | preprint (published version not checked) |
| Markman arXiv:2502.03415v2 | preprint |
| Lefschetz group of type-III fourfolds has two components (§3.1) | standard; citation UNVERIFIED |

**Status.** Nonsimple part: rStation 56 §§9.4, 9.4(f), 9.5 and R1, R6 blind-reviewed VALID; R2 and §9.1 repaired as above (repairs pending confirmation). Simple part: reviewed VALID 0.8, not re-audited. The Theorem is therefore at **working level, conditional**; it is a statement about one family of abelian varieties and implies nothing about the general Hodge conjecture.
