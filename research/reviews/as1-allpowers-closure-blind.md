# AS-1 blind referee report: the all-powers chain (repairs R1, R2, R6; rStation 56 §9.1, §9.4, §9.5; rStation 67 Prop. 6.1, nonsimple part)

**This is not a proof of the Hodge conjecture.** rStation 3, 56 and 67 are unrefereed AI-generated preprints. Markman arXiv:2502.03415v2 is an arXiv preprint. This report checks a *conditional* chain at working level.

- Packet: `/tmp/as-packets/as1-allpowers.md`, 1654 lines. sha256 recomputed: `2f41d071c875e3fb35d760af27a116c2c270c0574dcef3f5a7b50d18e5832c06`.
- Isolation: I read only the packet and the sources the packet allows. I opened nothing else under HoDeLab and wrote only this file. I ran no git commands and spawned no sub-agents. Disclosure: when listing `/tmp/as-packets/` I saw the file names `as2-prop-am-note.md` and `as3-qi-note.md`; I did not open them.
- External sources fetched:
  - Markman arXiv:2502.03415v2 abstract: https://arxiv.org/abs/2502.03415v2
  - Markman PDF, sha256 `6e8cb6eb9c01be0246b085a9489e6b1ffa02e24ead76888cccbfee7af92598c1`, saved at `/tmp/as-rev-1/mk.pdf`. I read pp. 1–14.
  - Moonen–Zarhin (MZ) and Milne §1 were used only as excerpted in packet parts [D] and [E].
- Exact computation: `/tmp/as-rev-1/fib.py`, sha256 `c60dcad5fceb7e5ab372df0cc345451277a59b98e1592a84a58d63485cd77c36`. Run with `python3 /tmp/as-rev-1/fib.py`. It uses `Fraction` (exact rational) Gaussian elimination.

## Verdict table

| Item | Verdict | Confidence |
|---|---|---|
| R1 (MZ citation for §9.2, $B_4\times E$) | VALID (one wording fix: "centre") | 0.85 |
| R2 (two CM threefold factors, via Milne Thm 1.8) | GAP (repairable): wording of the almost-neat step and orientation. The mathematics holds; I checked it independently | 0.80 |
| R6 (MZ Lemma 3.4 for quaternionic surfaces) | VALID | 0.90 |
| rSt 56 §9.1 (fourfold all-powers input) | GAP (repairable): the type-III all-powers step is only sketched. The repair is given below. Field cases are valid | 0.80 |
| rSt 56 §9.4 (threefold + smaller factors) | VALID | 0.85 |
| rSt 56 §9.4 case (f) (MZ (0.2)(ii)) | VALID | 0.90 |
| rSt 56 §9.5 (elliptic and surface factors only) | VALID | 0.88 |
| rSt 67 Prop 6.1 / Thm A, nonsimple part, given $W_k(A)$ algebraic for all $\mathbf Q(i)$-Weil sixfolds | **Holds at working level once the R2 and §9.1 repairs are written in**, conditional on Markman Thm 1.5.1 / Cor 1.6.1 | 0.75 |

## Detailed findings

### R1 — VALID (0.85)

1. **MZ Prop. (3.8).** [D] reads: "Suppose Hom(E,X) = 0. Then either Hg(X×E) = Hg(X)×Hg(E) or End0(E) = k is an imaginary quadratic field such that there exists an embedding of k into the center of End0(X)." R1 quotes this correctly, including "centre".
2. **Wording inconsistency in §9.2.** §9.2 ([B]) says "except when $E$ has CM by a field $k'\subset\operatorname{End}^0(B_4)$". The operative condition is $k'$ in the **centre**.
   - If $B_4$ is type III, then $k'\subset D$ is not central, and (3.8) already gives the product group.
   - If $B_4$ is not of Type IV, the situation falls under MZ (5.6)/(5.9), not (5.11).
   - This does not affect the conclusion, but R1 should say "centre of $\operatorname{End}^0(B_4)$ (so $B_4$ is of type IV and (5.11) applies)".
3. **MZ (5.11).**
   - Case 1 (multiplicities (2,2)): [D] gives "Hence Hg(X) = Hg(E)×Hg(Y)."
   - Case 2 (multiplicities (1,3)): [D] gives "H={(u1,u2)∈Uk×UF(VY,ψ) | u1^2·detk(u2)=1} … we conclude that Hg(X)=H."
   - R1's transcription of both cases is correct.
   - MZ Thm (0.2)(g)/(iii) matches R1's summary.
4. **Neatness of $B_4$ (R4), which R1 relies on.** I checked whether a CM octic $F\supset k'$ could have $k'$-multiplicities (1,3) while some other $k''\subset F$ acts with (2,2). If so, $\operatorname{Hg}(B_4)\ne U_F$ and the step "almost-neat by the same group description" would fail.
   - Suppose $k'k''\subset F$. Restrict a CM type to the four embeddings of $k'k''$, choosing $a$ embeddings over $(+,+)$ and $b$ over $(+,-)$.
   - Then the $k'$-signature is $a+b$ and the $k''$-signature is $a+2-b$. The two have the same parity.
   - So (1,3) and (2,2) cannot coexist, and a rank-3 Hodge torus cannot occur here. Non-CM type IV cases with $(1,3)$ are neat by $\gcd(1,3)=1$ ([E], "imaginary quadratic and … $m\rho\oplus n\bar\rho$ with gcd(m,n)=1").
   - Conclusion: $\operatorname{Hg}(B_4)=S(B_4)$.
5. **Almost-neat for $B_4\times E^2$.** $S=S(B_4)\times U_{k'}$ and $\rho(g,u)=\det_{k'}(g)u^2$. The kernel is MZ's $H$, which MZ states is connected. $\rho$ is surjective. So Milne's sequence (1) is exact.
6. **Split polarization.** Apply Milne Prop. 1.6 with $A=B_4\times E$ ($n=5$) and $B=E$. This gives determinant $(-1)^3=-1$. Markman's Thm 1.5.1 (PDF p. 9) reads: "The Hodge-Weil classes of polarized abelian sixfolds of Weil type with complex multiplication by K and with discriminant −1 are algebraic." Markman defines the discriminant as "the determinant of the matrix of H … in $\mathbf Q^\times/Nm(K^\times)$" (p. 3), which is the same normalization as Milne's determinant.
7. **Not checked:** R1's specific citation "Lemma 3.1.3". The theorem statement suffices.

### R2 — GAP (repairable), 0.80

1. **Step 1, cited from [C].** I recomputed the claim independently.
   - Shared field. A sextic CM field contains at most one imaginary quadratic subfield: two would generate a biquadratic subfield of degree 4, which cannot sit inside a degree-6 field. So both fields contain the same $k$.
   - Different normal closures. If $M_B\neq M_C$, the plane constituents $\chi_K\otimes V_0$ have different kernels, so only $\chi_K$ is shared. [INFERENCE, standard]
   - Same normal closure, method. I computed exactly the rank of the Galois span of $(\mu_\Phi,\mu_\Psi)$ in $X_*(\mathrm{Res}_{L}\mathbb G_m)^2$, for all ordered pairs of primitive CM types on $L$.
   - Same normal closure, results:
     - For $G=C_2\times S_3$, $L=FK$: histogram `{4: 12, 6: 24}`.
     - For cyclic $L$, $G=C_6$: `{4: 36}`.
   - Interpretation. Mumford–Tate rank 6 means a Hodge torus of dimension 5, which is the full fibre product. Rank 4 means the graph case. The 12, respectively 36, rank-4 pairs are exactly the pairs related by $\operatorname{Aut}(L)$, i.e. isogenous. No rank-5 case occurs.
   - So for nonisogenous factors, $\operatorname{Hg}=U_{L_B}\times_{U_k}U_{L_C}$, of dimension 5, confirming [C] Step 1.
   - Connectedness. The defining character is $(1,1,1,\pm1,\pm1,\pm1)$ in $X^*\cong\mathbf Z^3\oplus\mathbf Z^3$. It is primitive, so the kernel is connected.
2. **Step 2, wording defect.** R2 says the fibre product is the kernel of the "total $k$-determinant on the polarization centralizer of $(A,k)$ intersected with Hg's ambient torus".
   - The polarization centralizer of $(A,k)$ is $U_k(V,\phi)$. The kernel of $\det$ there is $SU(\phi)$, of dimension 35, not $\operatorname{Hg}$.
   - Milne's definition ([E] §1d) uses $S(A)$, the special Lefschetz group: the centralizer of all of $\operatorname{End}^0(A)=L_B\times L_C$. Here $S(A)=U_{L_B}\times U_{L_C}$ ([E]: "$S(A)=S(A_1)\times\cdots\times S(A_m)$").
   - Orientation. On $W_k(A)=W_k(B)\otimes_kW_k(C)$ in the Weil $k$-structure, $\rho(x,y)=N_{L_B/k}(x)\,N_{L_C/k}(y)$. R2's "$N_{L_C/k}^{-1}$" is correct only in [C]'s convention, where $C$'s $K$-action is re-oriented to excess $+1$. R2 must state which embedding $k\hookrightarrow L_C$ is meant.
   - Fix. Replace Step 2 by: "$S(A)=U_{L_B}\times U_{L_C}$; $\rho=N_{L_B/k}\cdot N_{L_C/k}$ (Weil orientation) is surjective; $\ker\rho$ is connected (primitive character) and equals $\operatorname{Hg}(A)$ by Step 1; hence (1) of Milne §1d is exact."
3. **Step 3.**
   - $(1,2)+(2,1)=(3,3)$, so $(A,k)$ is of Weil type and the hypothesis applies for $k=\mathbf Q(i)$.
   - For general $k$, rescaling the rank-3 form by $q=-d$ multiplies the determinant by $q^3$: $d(-d)^3=-d^4\equiv-1$ modulo norms, since $d^4=\mathrm{Nm}(d^2)$. Markman Thm 1.5.1 then applies.
4. **Step 4.** Milne Thm 1.8 ("If (A,Q) is almost-neat and the Weil classes on A are algebraic, then the Hodge conjecture holds for A and its powers") gives the conclusion.
5. **Paraphrase of Milne's criterion.** R's setting paragraph paraphrases the criterion as "up to the conditions stated there". It should quote the exact sequence (1).

### R6 — VALID (0.90)

1. MZ (2.4)(i): "hg(X) is of non-compact type".
2. MZ (2.4)(iii): "Q-simple … except when dim(X)=3 and End0(X) is an imaginary quadratic field … exactly one faithful irreducible representation of hg(X) over Q which is of length 1."
3. Lemma (3.4) needs that this representation is $V_{X_2}$ itself. This holds: $\operatorname{End}_{\mathfrak{hg}}(V_S)=D$ is a division algebra, so $V_S$ is irreducible, and it is faithful.
4. Why a simple surface admitting $k$ is quaternionic: by MZ (2.2), type IV(2,1) excludes quartic fields containing an imaginary quadratic field, and types I(1), I(2) have no imaginary quadratic subfield. So it is type II, i.e. indefinite quaternionic. This matches §9.2.
5. In each application in §§9.2, 9.4 and 9.5, $\operatorname{Hom}(S,X_1)=0$ because $S$ is simple and not isogenous to any factor of $X_1$.

### rStation 56 §9.1 — GAP (repairable), 0.80

1. **Case split.**
   - Case (d) is excluded, and case (a) is not simple.
   - Outside (b) and (c), MZ (0.1)(iv) gives "Hg(X)=SpD(V,φ) and B(X^n)=D(X^n) for all n". This includes $\operatorname{End}^0$ a quaternion algebra over an imaginary quadratic field.
   - MZ (2.5)(ii) says Weil classes are needed "only for X of Type III, IV(1,1) or IV(4,1)", so the field degree is 2 or 8. This is consistent with the body.
2. **Degree 2 — valid.**
   - $V_{\mathbf C}=W\oplus\bar W$, and the derived group acts irreducibly on $W$ (dimension 4, minuscule).
   - The options are $\mathfrak{sl}_4$, $\mathfrak{sp}_4$ and $\mathfrak{sl}_2^2$. The latter two are self-dual, which forces $W\cong\bar W$ and an enlarged commutant.
   - So $\operatorname{Hg}=SU(\phi)=\ker(\det:S(B)\to U_k)$, which is connected, and the pair is almost-neat.
3. **Degree 8 — valid.**
   - The 8 characters are distinct because the commutant is $F$. Restricting them to $\operatorname{Hg}$ and evaluating on $r$ orbit cocharacters gives distinct vectors in $\{\pm1\}^r$, so $8\le 2^r$ and $r\ge3$.
   - If $r=3$: $\operatorname{Hg}=U_{F/k'}$ by MZ (3.7) and Milne 1.9. $(B,k')$ is then of Weil type, and $\rho=N_{F/k'}$ on $S(B)=U_F$ has connected kernel, so the pair is almost-neat.
   - Markman §1.6, Cor. 1.6.1 (PDF p. 9): "the Hodge-Weil classes are algebraic for every abelian fourfold of Weil-type, for all imaginary quadratic number fields, and for all discriminants", via Schoen [S2, Prop. 10]. This supplies algebraicity in both field cases.
4. **Type III — gap.** The body says only: "the full $\mathrm{SO}_4$ centralizer has pairings and volume tensors as generators. Markman's fourfold theorem … and the van Geemen–Verra unit orbit … make these algebraic."
   - MZ (0.1)(ii) controls the Hodge ring of $B$ only, not of $B^n$.
   - Nothing in the packet shows how the van Geemen–Verra unit orbit produces the mixed volume tensors on $B^n$.
   - Milne Thm 1.8 does not apply, because there is no $U_Q$-valued $\rho$ here.
5. **Repair (two lines, no unit orbit needed).**
   - For type III, $L(B)$ is a form of $\mathrm{GO}_4$ with component group $\mathbf Z/2$, and $\operatorname{MT}(B)=L(B)^\circ$ by MZ (0.1)(ii).
   - The motivic group satisfies $\operatorname{MT}\subseteq M(B)\subseteq L(B)$ ([E] §1b).
   - MZ notes that in case (c) "$D^2(X)\ne B^2(X)$". So some class in $W_k(B)$ is non-Lefschetz, i.e. not fixed by $L(B)$.
   - That class is algebraic by Markman Cor. 1.6.1, so $M(B)\ne L(B)$, hence $M(B)=L(B)^\circ=\operatorname{MT}(B)$. That is HC on all powers of $B$.
   - The citation of vGV [12] should be dropped or replaced by this argument.

### rStation 56 §9.4 — VALID (0.85)

1. **Surface case.**
   - $S$ has multiplicity 1, so it admits $k$ and is quaternionic (R6). The remaining elliptic factor has multiplicity 1, so it has CM by $k$.
   - Lemma 3.4 with $X_2=S$ and $X_1=B_3\times E_k$ gives the product group.
   - Invariants of a product group on $\Lambda(V_1^{n}\oplus V_2^{m})$ are tensor products of invariants, so mixed powers reduce to the separate factors.
   - Milne Cor 1.11 ("A simple abelian threefold and B a CM elliptic curve. The Hodge conjecture holds for all $A^r\times B^s$") covers $B_3\times E_k$. Its proof uses $m=n_1-n_2=1$, which holds because a simple threefold has $n_1,n_2>0$ ([E], remark before Cor 1.11).
2. **Elliptic case — the parity claim is exhaustive.**
   - If $\operatorname{End}^0(E)=\mathbf Q$, then $k\subset M_e(\mathbf Q)$ forces $2\mid e$.
   - If $\operatorname{End}^0(E)=k'\ne k$, then $kk'\subset M_e(k')$ forces $2\mid e$.
   - CM elliptic curves with the same CM field are isogenous.
   - So the elliptic part is $E_k^3$ or $E_k\times E^2$.

### rStation 56 §9.4 case (f) — VALID (0.90)

1. MZ (f): "$X_0\times X_1\times X_2$, where $X_0$ is an elliptic curve, where $X_1$ and $X_2$ are as in (a), and such that $X_0$ and $X_1$ are not isogenous".
2. This applies with $X_0=E$, $X_1=E_k$, $X_2=B_3$.
3. (0.2)(ii) reads: "Hg(X)=Hg(X0)×Hg(X1×X2). For every n≥1 the Hodge ring B(X^n) is generated by the images of B(X0^n) and B(X1^n×X2^n)". Together with Cor 1.11 and Lefschetz for $E^n$, this gives HC on every $E^a\times E_k^b\times B_3^c$, since each is a factor of $X^{\max(a,b,c)}$.
4. MZ notes the imaginary quadratic subfield of a threefold's $\operatorname{End}^0$ is unique (5.11), so $E$ cannot re-enter via a second CM field.

### rStation 56 §9.5 — VALID (0.88)

1. **First paragraph.**
   - A surface without $k$ has multiplicity at least 2, so it occupies at least 4 dimensions. The reduced product then has dimension at most $2+2=4$.
   - That product has no simple fourfold or threefold, so (a)–(d) are impossible. MZ (0.1)(iv) gives "B(X^n)=D(X^n) for all n".
2. **Second paragraph.**
   - Applying Lemma 3.4 iteratively is legitimate, using R6 and $\operatorname{Hom}(S,\cdot)=0$ for nonisogenous factors.
   - MZ §2 gives: for $g\le 3$, "$B(X^n)=D(X^n)$ for all n". MZ (3.9) covers products of elliptic curves.

### rStation 67 Prop. 6.1 / Thm A, nonsimple part — working level reached (0.75)

1. **Coverage.** The decomposition by largest simple factor dimension $d_{\max}$ is exhaustive:
   - $d_{\max}=5$: §9.2, $B_5\times E$.
   - $d_{\max}=4$: §9.2. Two nonisogenous elliptic factors would both be CM by $k$, hence isogenous.
   - $d_{\max}=3$: $B_3^2$ by MZ 2.7; $B\times C$ with opposite signatures $(1,2)/(2,1)$, since simple threefolds have $n_1,n_2>0$, in §9.3; $B_3\times C_3$ in §9.4.
   - $d_{\max}\le2$: §9.5.
2. **§9.3 non-CM pair and one-CM pair.** Equation (25) is not in the packet, so I reconstructed these cases.
   - Take $J_B|_{W_B}=\mathrm{diag}(i,i,-i)$ and $J_C|_{W_C}=\mathrm{diag}(i,-i,-i)$. Their trace-free spectra match only under a dual graph.
   - The Weil relation forces centre $(z,z^{-1})$, which gives $W_C\cong\bar W_B$ and hence a nonzero $\operatorname{Hom}_{\operatorname{Hg}}(V_B,V_C)$, i.e. an isogeny.
   - In the one-CM case, $\{N(x)\det(g)=1\}$ is connected.
   - Both cases are therefore almost-neat. [Reconstruction; consistent with [B].]
3. **Where the hypothesis enters.** The Weil space of the given $\mathbf Q(i)$-sixfold is used only in §9.3 (both subcases) and R2. Elsewhere the chain uses Markman Thm 1.5.1 / Cor 1.6.1, Milne 1.6/1.8/1.11 and MZ.
4. **Overall.** With R1, R2 (as corrected), R6 and the §9.1 type-III repair inserted, the nonsimple part of Prop. 6.1 is a complete working-level argument.
5. **Remaining dependencies:**
   - Markman 2502.03415 (preprint). Thm 1.5.1 rests on his Conjecture 7.3.9, which he proves for abelian varieties in his §7.4; I did not audit it.
   - Schoen's degeneration [S2, Prop. 10], for the fourfold corollary.
   - Milne 2112.12815 (arXiv).
   - The simple part (out of scope here).
6. **Can rStation 3 be removed?** [C] is no longer needed as a source: my exact computation reproduces its Step 1 for the common-closure cases.

## Concrete fixes

1. **R1:** write "embedding of $k'$ into the **centre** of $\operatorname{End}^0(B_4)$". Note that non-type-IV $B_4$ falls under MZ (5.6)/(5.9), with product group. Record the parity argument above that secures R4 (neatness of $B_4$).
2. **R2 Step 2:** replace it with the $S(A)=U_{L_B}\times U_{L_C}$ formulation, fixing the $k$-orientation ($\rho=N_B N_C$ in the Weil orientation). Cite the primitive character for connectedness. Optionally replace the [C] dependency with the exact Galois-span computation (`fib.py`) plus the different-closure kernel argument.
3. **§9.1 type III:** replace the "pairings and volume tensors / vGV unit orbit" sentence with the $M(B)$ argument: component group $\mathbf Z/2$, a non-Lefschetz algebraic Weil class, hence $M=\operatorname{MT}$.
4. **Citation:** cite Markman Thm 1.5.1 and Cor. 1.6.1 explicitly, instead of "[2, Section 1.6]".
5. **Prop. 6.1 text:** "[15, Proposition 5]" may stay as a cross-check, but the proof should rest on R2 as corrected.

## Overall verdict

**All seven items survive.** Each needs only text repairs (R2's almost-neat step and orientation; §9.1's type-III all-powers step); none is structural or FALSE. With those repairs, rStation 67 Prop. 6.1, nonsimple part, holds at working level for $k=\mathbf Q(i)$, given that $W_k(A)$ is algebraic for every $\mathbf Q(i)$-Weil sixfold. It still depends on Markman's preprint and Schoen. This is not a proof of the Hodge conjecture; the simple case is outside this review.

## Undecided / not verified

- Markman Lemma 3.1.3 and the internal proof of Thm 1.5.1, including his §7.4.
- Equation (25) of rStation 56: I reconstructed it rather than read it.
- The different-normal-closure independence in R2 rests on a standard kernel argument, not on a computed case.
- That $L(B)$ has component group exactly $\mathbf Z/2$ for type-III fourfolds is standard (Milne 1999a, cited in [E] §1b), but I did not read it here.
- The original MZ, Milne and van Geemen–Verra PDFs were not re-fetched; I relied on the packet excerpts.
