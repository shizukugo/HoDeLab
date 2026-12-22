# AW-3 · Transporting the Q(i) volume-free pattern to other K, and non-cover constructions

**Phase AW, worker AW3Transfer, 2026-12-21. Status: working note. It is not reviewed and proves no new case of the Hodge conjecture.** Each claim carries one label: PROVED (argued here, unreviewed), COMPUTED (exact script below), CITED (fetched primary source, quoted), CLAIMED (unrefereed preprint), HEURISTIC, or OPEN. Families of abelian varieties are kept apart from the supply of algebraic cycles. The variational Hodge conjecture is never used as an input.

Script: `research/experiments/aw3-transfer-and-geometric.py` → `.out`. Run from the repo root: exit 0, 154 s wall time (one GAP 4.14 call per case, for group orders over GF(p)). The output is byte-identical on rerun. It uses exact arithmetic only: elements of $\mathbf Q(\sqrt{-D})$ are pairs of Fractions, and a GF(p) reduction is used only for group orders, where it is injective by Minkowski's lemma. Hashes:
- sha256(.py) = `e598d0d8acc5276bf52badba6b12f65cfced04ff922809370bc36d586b14df98`
- sha256(.out) = `e6a1a39a283487ffe7b91162e4cfb80fa8b417a085e702a25c208dca450cbfab`

## 0. Results

| # | Result | Label |
|---|---|---|
| R1 | The cycle source at inertia exponent $M>2$ does **not** need the CM Hodge conjecture. rStation 66 Cor. 2.2 needs only HC for powers of products of CM elliptic curves when $M\mid 8$ or $M\mid 12$; this covers $M=3,4,6$. Cor. 2.3 covers $M\in$ (2.7) via Aoki. For $M>2$ the step is unreviewed in this project. | CLAIMED (rStation 66 v1); input CITED there |
| R2 | **Structure theorem.** Suppose $\dim\rho=d$, the multiplicity space is 8-dimensional of signature (4,4), and the period image of the Hurwitz family has dimension $\ge 15$. Then the base is $\mathbf P^1$ and $d\ge5$. For $5\le d\le 13$, $\rho(G)$ contains $\ge 28-2d$ pseudo-reflection entries; after passing to the inducing datum $\rho$ is primitive, and $\rho(G)$ normalises a primitive irreducible reflection group of rank $d$. | PROVED (§2), modulo the classification inputs C1–C2 |
| R3 | **No such datum exists for $K\ne\mathbf Q(i),\mathbf Q(\sqrt{-3})$ with $d\le 13$.** This covers $\mathbf Q(\sqrt{-2})$, $\mathbf Q(\sqrt{-7})$ and $\mathbf Q(\sqrt{-11})$. For $\mathbf Q(\sqrt{-3})$ the possibilities are $W(E_8)\cdot\mu_6$ and $S_9\times\mu_3$ ($d=8$), $G_{34}$ ($d=6$), $G_{33}$ ($d=5$), and $S_{d+1}\cdot\mu_3$-types. | PROVED modulo C1–C2 |
| R4 | **New $\mathbf Q(\sqrt{-3})$ datum E3.** $G=W(E_8)\times\mu_3$, 18-point tuple $(g,g^{-1},r_1,r_1,\dots,r_8,r_8)$, inertia orders 3 and 2 ($M=6$). Checked: absolutely irreducible, character field $K$, Hodge numbers (4,4), $h$ of signature (4,4), and **15 independent monodromy logarithms at two maximal degenerations**, so the period map has rank 15. | COMPUTED |
| R5 | Consequence of R4, **conditional** on rStation 66 Thm B / Cor. 2.2 at $M=6$ and on rStation 67 Thm B (both unrefereed): every $\mathbf Q(\sqrt{-3})$-Weil sixfold, of any discriminant, has algebraic Weil classes. This is the at1 argument with E3 in place of $T_5$. It is a second route, independent of Severn G34, which claims the same statement. | CONDITIONAL / CLAIMED inputs |
| R6 | Imprimitive candidates fail, as predicted by §2. $G_{12}\wr S_4$ over $\mathbf Q(\sqrt{-2})$ ($M=2$): span 9, which equals the bound. Monomial $G(3,3,8)$ over $\mathbf Q(\sqrt{-3})$: span 10–12, within the bound 12. | COMPUTED + PROVED bound |
| R7 | Non-cover constructions (Kuga–Satake with non-symplectic automorphisms, intermediate Jacobians, Pryms) give no non-circular cycle supply for Weil sixfolds or eightfolds over $\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-7}),\mathbf Q(\sqrt{-11})$ beyond Markman's discriminant $-1$. | CITED where quoted; otherwise HEURISTIC |

**Frontier.** For $K=\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-7}),\mathbf Q(\sqrt{-11})$, Weil sixfolds of discriminant $\neq-1$ are OPEN. Every Galois-cover datum on $\mathbf P^1$ with $\dim\rho\le 13$ is excluded (R3). The only Galois-cover datum not yet excluded has $\dim\rho\ge14$ (OPEN, §2.6).

## 1. What the Q(i) pattern requires, stated for general K

Sources: `research/notes/at1-qi-weil-volumefree-note-v2.md` (at1) and rStation 66 v1, fetched as https://rstation.ai/api/v1/papers/hodge_conjecture_66/versions/1/download (markdown text, sha256 `dc4eefce062b8c26397997d36bfc03402ab3fdebf787102dad5fe3adfe82992e`; versions 2 and 3 return a JSON error).

**(Q1) Group datum** (at1 §1, made K-generic). A finite $G$ and an absolutely irreducible $\rho$, realised over $K$ with character field $K$, so that $\rho\not\simeq\bar\rho$ and the $(\rho\oplus\bar\rho)$-isotypic part of $H^1(Y,\mathbf Q)$ has endomorphism algebra $M_8(K)$. An $r$-point product-one generating tuple $(g_j)$ in $G$ with $c_j=\operatorname{rank}(\rho(g_j)-1)$. By Chevalley–Weil:
- the multiplicity is $-2d+\sum c_j$, which must equal 8;
- the Hodge numbers are $(-d+\sum_j\sum a,\ -d+\sum_j\sum(1-a))$ over the nontrivial eigenvalues $e^{2\pi i a}$, which must equal $(4,4)$.

For involutions both entries equal $\sum c_j/2-d$, so signature (4,4) is automatic.

**(Q2) Cycle source** (rStation 66 Thm B). Quote: "Suppose every inertia order divides an integer $M\geq2$. Every irreducible multiplicity determinant … is supplied from the full cohomology of powers of $J(F_M)$ by algebraic correspondences."
- **$M=2$.** "For $M=2$ the source is a point" (Cor. 2.3 proof). This is unconditional apart from the unrefereed preprint (at1 §3).
- **$M\mid 8$ or $M\mid12$.** Cor. 2.2: "If all inertia orders of a connected finite cover divide eight, or all divide twelve, every rational Hodge class in the supplied span of its multiplicity determinants and their tensor products is algebraic. The source may be chosen to be a product of CM elliptic curves." The HC input is "[8, §3] products of elliptic curves", i.e. Gordon's survey, arXiv alg-geom/9709030. It is cited by rStation 66 and not re-fetched here.
- **Other $M$.** Cor. 2.3 covers "$M$ … of the form $p^e$ or $2p^e$ … or $M=2^a3^b5^c7^d$, $c=0$ or $d=0$" via Aoki (2000, 2002). The degree list was not verified here; the AO-1 review flagged it as unverified.
- **Answer to the task question.** $M=3$ and $M=6$ do **not** need CM-HC. $J(F_3)$ is a CM elliptic curve. $J(F_6)\sim E_{\sqrt{-3}}^{10}$ (COMPUTED: all 20 characters have conductor 3 or 6, and 10 are holomorphic). Both have $M\mid 12$.
- **Caveat (OPEN).** This project blind-reviewed Theorem B only at $M=2$ (AO-1, AP-2). At $M>2$ the following are unreviewed: the torsor splitting over Fermat bundles (rStation 66 (2.4)) and the Hodge-preimage step. The determinant must also be of Hodge type. For E3 the $\rho$-determinant is balanced, because the multiplicity space has type (4,4).

**(Q3) Determinants to Weil space** (at1 Prop. 4.1). This step is K-generic. It needs only that $\rho$ is realised over $K$, with $K$ acting as the centre of $M_8(K)$. In E3 the scalar $\zeta_3I\in G$ plays the role that $iI$ plays for Q(i).

**(Q4) Period rank 15** (at1 Prop. 5.1). One maximal degeneration whose 15 logarithms satisfy (H1), (H2) and are independent. This forces at least 18 *effective* branch points, i.e. with $\rho(g_j)\ne1$: points with $\rho(g_j)=1$ do not enter the local system.

**(Q5) Transfer** (rStation 67 Thm B as reproduced in at1 Thm 6.1). This step is K-generic: "Let $K$ be imaginary quadratic, $m\ge2$, and $(W,h)$ a rational $K$-Hermitian space of signature $(m,m)$ …". A single signature-(4,4) eightfold family with a hypersurface of periods gives all $K$-Weil sixfolds of every discriminant. The proof uses Landherr's classification (exact theorem number UNVERIFIED in at1).

## 2. Structure theorem: which groups can satisfy Q1 + Q4?

Throughout, $\dim\rho=d$, the base curve has genus $g_X$, there are $n$ effective branch points, and the multiplicity is $8=(2g_X-2)d+\sum c_j$ with $1\le c_j\le d$.

**Lemma 2.1 (base genus and $d$; PROVED).** The period image has dimension at most $3g_X-3+n$. Each $c_j\ge1$ gives $n\le\sum c_j=8-(2g_X-2)d$. Then:
- $g_X=0$: dimension $\le 5+2d$;
- $g_X=1$: dimension $\le 8$;
- $g_X\ge2$, $d\ge2$: dimension $\le 9-g_X$;
- $g_X\ge2$, $d=1$: dimension $\le g_X+7$, with $g_X\le5$, so $\le 12$.

Hence period dimension $\ge15$ forces $g_X=0$ and $d\ge5$.

**Lemma 2.2 (pseudo-reflections; PROVED).** With $g_X=0$ and $n\ge18$: $\sum c_j=8+2d$ and $\#\{c_j=1\}\ge 2n-\sum c_j\ge 28-2d$. This gives $\ge12$ pseudo-reflection entries for $d=8$, and $\ge1$ for $d\le13$.

**Lemma 2.3 (imprimitive data; PROVED).** Suppose $\rho=\operatorname{Ind}_H^G\sigma$ with $\dim\sigma=r<d$, and let $C=Y/H$. Then $\operatorname{Hom}_G(\rho,H^1(Y))\simeq\operatorname{Hom}_H(\sigma,H^1(Y))$ (Frobenius). This is the $\sigma$-multiplicity space of the $H$-cover $Y\to C$. Its Hodge structure depends only on that cover, so its period map factors through the Hurwitz space of $(C,\ H\text{-cover})$. By Lemma 2.1 applied to $\sigma$, that space has dimension $\le 5+2r$ when $g_C=0$, and less otherwise.
- For $d=8$: $r\le4$, so the dimension is $\le13<15$.
- **Explicit cases:**
  - Monomial ($r=1$): genus $g_C=5$, étale $\mu_m$-cover, dimension 12.
  - $G_{12}\wr S_4$ ($r=2$): $C=\mathbf P^1$ with 12 branch points, dimension 9.
- **COMPUTED check (R6):** the spans are 9 for $G_{12}\wr S_4$ and 10–12 for $G(3,3,8)$. Both stay within the bounds, and the script asserts this.

**Lemma 2.4 (Clifford; PROVED).** Let $R\trianglelefteq\rho(G)$ be the subgroup generated by pseudo-reflections, with $R\ne1$. Then $V=\bigoplus_{i=1}^tV_i$ with $R=\prod R_i$, each $R_i$ an irreducible reflection group on $V_i$, and $G$ permutes the $V_i$ transitively. $V^R=0$ because the constituents are $G$-conjugate and one of them is nontrivial. If $t\ge2$, $\rho$ is imprimitive, and Lemma 2.3 applies.

So for $d\le13$, $\rho(G)$ normalises an **irreducible** reflection group $R$ of rank $d$. If $R$ is imprimitive (monomial), then $\rho$ is monomial and Lemma 2.3 applies. This uses input C2.

**Classification inputs (CITED as standard, NOT fetched in this phase):**
- **C1.** Shephard–Todd: the primitive irreducible reflection groups of rank $\ge5$ are
  - $S_{d+1}=W(A_d)$, all $d$;
  - rank 5: $G_{33}$;
  - rank 6: $G_{34}$, $G_{35}=W(E_6)$;
  - rank 7: $G_{36}=W(E_7)$;
  - rank 8: $G_{37}=W(E_8)$.

  The character fields are $\mathbf Q$, except $\mathbf Q(\sqrt{-3})$ for $G_{33}$ and $G_{34}$.
- **C2.** A normal irreducible imprimitive reflection subgroup $G(m,p,d)$ with $d\ge5$ has a unique system of imprimitivity, so its normaliser is monomial.

**Proposition 2.5 (PROVED modulo C1–C2).** Let $R$ be a primitive Weyl group of rank $\ge5$ ($A_d$, $E_6$, $E_7$, $E_8$; all simply laced). Then $N_{GL_d(\mathbf C)}(R)=\operatorname{Aut}(\Phi)\cdot\mathbf C^\times$, and $\operatorname{Aut}(\Phi)$ is rational.

Proof sketch. A normalising element permutes the reflections, hence the root lines. It preserves the unique $R$-invariant form up to a scalar. After rescaling it sends roots to $\pm$roots.

For $\lambda w\in\rho(G)$ with $w\in\operatorname{Aut}(\Phi)$: choose a reflection $s$ with $\operatorname{tr}(sw)\ne\operatorname{tr}(w)$. One exists, since otherwise $w$ would pair to 0 with the span of $R$, which is $\operatorname{End}V$. Then $\lambda(\operatorname{tr}(sw)-\operatorname{tr}(w))\in K$ forces $\lambda\in\mu(K)$. For $R=G_{33},G_{34}$ the field is already $\mathbf Q(\sqrt{-3})$. Hence:
- for $K\notin\{\mathbf Q(i),\mathbf Q(\sqrt{-3})\}$, $\mu(K)=\pm1$, all characters are rational, and we have a contradiction;
- this proves R3.

For $\mathbf Q(\sqrt{-3})$ with $R=W(E_8)$: an involution $\lambda w$ needs $w^2=\lambda^{-2}\in\{\pm1\}$, so $\lambda\in\mu_6\cap\mu_4=\{\pm1\}$. So M = 2 is impossible, and $M\ge6$, with order-3 or order-6 inertia.

**2.6 (OPEN).** For $d\ge14$ no pseudo-reflections are forced and the argument stops. A candidate would need an irreducible $\rho$ of dimension $\ge14$ with character field $K$, at least 18 branch points with $\sum c_j=8+2d$ (average $c_j\approx2d/18$), and (4,4) balance. No candidate was searched here.

## 3. Explicit data (COMPUTED, `.out`)

**E3: $K=\mathbf Q(\sqrt{-3})$, $G=\langle W(E_8),\zeta_3I\rangle$, order $2090188800=3\,|W(E_8)|$ (GAP over GF(7)).**
- **Setting.** E8 is taken in the rStation 67 / ak2 convention: Cartan edges $(1,3),(2,4),\dots,(7,8)$, form $h_0=C^{-1}$.
- **The element $g$.** $g=\zeta_3w$, where $w$ is the product of the Coxeter elements of four mutually orthogonal $A_2$'s (explicit roots in the script). $g^3=1$ and $c(g)=4$. The exponent sums are $(8/3,4/3)$ for $g$ and $(4/3,8/3)$ for $g^{-1}$.
- **The tuple.** $(g,g^{-1},r_1,r_1,\dots,r_8,r_8)$ with eight explicit roots, found by a seeded scratch search and fixed in the script.
- **Checks.**
  - $\sum c_j=24$; multiplicity 8; Hodge numbers (4,4).
  - Commutant dimension 1.
  - Non-real trace $2-2\sqrt{-3}$.
  - $\dim_KV_{\rm par}=8$; $h=\sqrt{-3}S$ has signature (4,4); $\det h=324$.
  - Artin invariance holds for all 17 generators.
  - Caterpillar and balanced trees: 16 pants with $H^1_{\rm par}=0$; (H1), (H2), (H3) hold; $\dim_K\operatorname{span}\{N_e\}=\dim_\mathbf Q=15$ for both trees.
- **Consequence.** As in at1 Prop. 5.1 (Schmid), the period map has rank 15 on the Hurwitz component of this tuple, and its image is a hypersurface germ in the 16-dimensional $D(h)$.
- **Inertia.** Orders 2 and 3, so $M=6$, and $6\mid12$ (rStation 66 Cor. 2.2).

**R5 (CONDITIONAL).** Chain the at1 argument: Q2 at $M=6$, then Q3, then Q4 (E3), then Q5. The result is algebraicity of $W_K(A)$ for **every** $\mathbf Q(\sqrt{-3})$-Weil sixfold. The inputs are:
- rStation 66 Thm B and Cor. 2.2 at $M=6$ (CLAIMED; unreviewed for $M>2$);
- rStation 67 Thm B (CLAIMED);
- HC for powers of $E_{\sqrt{-3}}$ (classical; cited by rStation 66 as Gordon §3, not re-fetched).

Relation to known results:
- **Overlap.** This overlaps Severn G34, which is unrefereed and verified at working level in this project (RESEARCH_STATE Phase AJ), and Markman at discriminant $-1$.
- **What is new.** An independent route with an elliptic-curve source, through the same group family as Q(i).
- **Not yet done.** A blind review of rStation 66 Lemma 2.1 and §2.2 at $M=6$ for this tuple. The at1 repair (2.3) was checked only at $M=2$.

**Imprimitive control cases (R6).**
- **Q2-a, Q2-b.** $\mathbf Q(\sqrt{-2})$. $G=G_{12}\wr S_4$, order $48^4\cdot24=127401984$ (GF(11)). $G_{12}$ is generated by three unitary reflections with roots over $\mathbf Z[\sqrt{-2}]$, has order 48 and 12 reflections, and traces include $\pm\sqrt{-2}$. All inertia are involutions ($M=2$). The data pass every check of Q1, and $h$ has signature (4,4). But the span is **9** at both trees. A seeded search over 30 random conjugate tuples also found spans $\le9$ (scratch, not committed). This matches the Lemma 2.3 bound of 9.
- **Q3-a, Q3-b.** $G(3,3,8)$, order 88179840 (GF(7)). Spans are 10 and 12. Two seeded scratch searches of 30 random conjugate tuples each gave spans 9–12, never more than the étale-$\mu_3$-cover bound of 12.

## 4. Non-cover constructions (survey)

**Fetched sources:**
- Markman arXiv:2502.03415v2: https://arxiv.org/pdf/2502.03415v2, sha256 `6e8cb6eb9c01be0246b085a9489e6b1ffa02e24ead76888cccbfee7af92598c1`.
- Milne arXiv:2112.12815: https://arxiv.org/pdf/2112.12815, sha256 `2a2c2787168aac00c24cb970bb7966c212b4d0a48f999123dcf94b5f3962c739`.
- van Geemen arXiv:math/9903146v1: https://arxiv.org/pdf/math/9903146, sha256 `d6edf65f66a67cc4f0fceb81302c9e3dd874a3b0d5492fd58ba608766ee1382d`.

**Markman (CITED).** Thm 1.5.1: "Let d be a positive integer. Set K := Q(√−d). The Hodge-Weil classes of polarized abelian sixfolds of Weil type with complex multiplication by K and with discriminant −1 are algebraic."
- The cycles come from semiregular twisted sheaves (secant sheaves on $X\times\hat X$, $X$ a Jacobian of genus 3). This supply is non-cover and non-circular.
- Cor. 1.6.1 (fourfolds, all $K$ and all discriminants) follows "by degenerating abelian sixfolds of Weil type of discriminant −1 to products".
- Limit, quoted: the construction "is generalized in Example 8.2.3 … for Jacobians X of higher genus curves, but the proof of their semiregularity is special to genus 3". So **no eightfold supply** feeds Q5.
- Milne (CITED, abstract): "When $n=3$, a recent theorem of Markman shows that the Weil classes on $(A\times B,Q)$ are algebraic". Milne uses this for neat $A$, $B$ through the Weil type of $A\times B^m$. This is a consumer of Weil-class algebraicity, not a source.

**Kuga–Satake with an automorphism of a K3 (van Geemen, CITED).**
- §11.1: Voisin's example has "an automorphism φ of order 3 preserving the polarization … gives V the structure of a vector space over K = Q(√−3)".
- Thm 11.2 (for $\dim V=2m$): $C^+(Q)\simeq S^{2m-2}$ and $S\simeq S_0\oplus\dots\oplus S_m$, with $\dim_\mathbf Q S_i=2\binom mi$ and "The $S_i$ are K-vector spaces". Its proof is marked "To appear".
- Thm 9.2 (Lombardo): Weil fourfolds of discriminant 1 are, up to $A^4$, Kuga–Satake varieties of $Q=-X_1^2-X_2^2+X_3^2+X_4^2+X_5^2+dX_6^2$.
- **Families (PROVED, by dimension count).** A transcendental lattice with K-structure has period domain a ball of dimension $m-1\le 9$, since $2m\le 20$ for K3. Thm 11.5 (CITED: $V\hookrightarrow V'\otimes K$ with $V'$ of weight $k-1$) makes $S_i$ governed by a $U(1,m-1)$-type structure. So these Weil-type factors move in families of dimension $\le9$:
  - this cannot provide a 15-dimensional hypersurface in an eightfold domain (Q4);
  - for sixfolds (m = 4, i = 2) it gives at most a 3-dimensional subfamily of the 9-dimensional moduli.
- **Cycle supply (CITED: van Geemen §10.2–10.3).** Algebraicity of the Kuga–Satake correspondence is itself "a special case of the Hodge conjecture". It is known only in examples dominated by products of curves (Paranjape; Example 11.3, $T^4=F$ with $Z=E_i\times C'$). **Circular** in general; known cases are special.

**Intermediate Jacobians (HEURISTIC; primary sources not fetched this phase).**
- Cubic threefolds with an order-3 automorphism (cyclic cubics) give $\mathbf Z[\zeta_3]$-ppav 5-folds of signature $(4,1)$. These are ball-quotient type and not of Weil type (Weil type needs $(m,m)$).
- Cubic fourfolds have K3-type $H^4$, which brings back the Kuga–Satake issue.
- Gushel–Mukai threefolds: the generic intermediate Jacobian has no imaginary quadratic action.
- Cycle supply: Abel–Jacobi gives algebraic correspondences between $X$ and $J(X)$, but the Weil classes of $J(X)$ need Hodge classes on powers of $X$. Not non-circular.
- **No candidate for $K=\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-7}),\mathbf Q(\sqrt{-11})$ identified.**

**Prym constructions (HEURISTIC; not verified).** Pryms of covers with extra automorphisms are Hurwitz-type and fall under §2 when they come from $G$-covers of $\mathbf P^1$. Lemma 2.3 is literally such a Prym factorisation. Pryms over positive-genus bases fall under Lemma 2.1's bound $\le 9-g$. Schoen's $\mathbf Q(\sqrt{-3})$ results are quoted by van Geemen §9.1: "The Hodge conjecture for the general abelian 2n-fold of Weil type with d = 3, δ = 1 is proved by C. Schoen in [S3] for n = 2. The case n = 3 is done in [S5]." That makes them CITED only via van Geemen; the originals were not fetched.

**Verdict on non-cover constructions.** Among non-cover constructions, Markman is the only non-circular cycle supply found. It is limited to discriminant $-1$ sixfolds and does not reach eightfolds.

## 5. Recommendations
1. **Blind review of R4/R5.** Check rStation 66 Lemma 2.1 and (2.3)–(2.4) at $M=6$ for the E3 tuple; the Fermat-sextic source is $E_{\sqrt{-3}}^{10}$. Then check the at1 §§4–6 chain with $K=\mathbf Q(\sqrt{-3})$. The outcome is a second, elliptic-source route for all $\mathbf Q(\sqrt{-3})$ Weil sixfolds, independent of Severn G34.
2. **Stop Galois-cover attempts with $\dim\rho\le13$ for $\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-7}),\mathbf Q(\sqrt{-11})$** (R3). Before relying on R3, fetch Lehrer–Taylor (or Shephard–Todd 1954) for C1–C2.
3. **The remaining cover frontier is $\dim\rho\ge14$ (§2.6).** A useful finite search: groups with an irreducible character of degree 14–30 with field $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$ and a class vector satisfying $\sum c_j=8+2d$, $n\ge18$, (4,4) balance. Candidates include $PSL(2,7)$-, $2.A_7$- and $U_3(3)$-related groups, after character-table screening in GAP.

## Orchestrator erratum (appended 2026-12-22, Phase AX; text above unchanged)
The blind review `research/reviews/ax3-rstation66-m6-e3-blind.md` (AX-3; R1 VALID 0.85, R4 VALID 0.95, R5 VALID as a conditional deduction 0.75) found the following. Each item corrects the text above; the corrected version supersedes it.
1. **R1, first sentence (GAP, wording).** "The cycle source at inertia exponent $M>2$ does not need the CM Hodge conjecture" is false for general $M>2$ (e.g. $M=35$, outside rStation 66 Cor. 2.2–2.3). Corrected: it holds for $M\mid 8$ or $M\mid 12$ (and for $M$ in rStation 66 (2.7), UNVERIFIED), where the only Hodge-theoretic input is HC for powers of products of CM elliptic curves (Gordon's survey §3, published). "Cor. 2.2 at $M=6$" means either Theorem B at $M=6$ with source powers of $J(F_6)\sim E_{\sqrt{-3}}^{10}$, or Cor. 2.2 with $M=12$; both readings are valid (review §4.3).
2. **R5, transport of at1 to $K=\mathbf Q(\sqrt{-3})$ (two GAPs, repairable, trivial).** (a) at1 Prop. 4.1 Step 3 uses $\lambda=2+i$; for $\mathbf Q(\sqrt{-3})$ use $\lambda=2+\sqrt{-3}$ ($\lambda/\bar\lambda=(1+4\sqrt{-3})/7$, not a root of unity). (b) at1 §6 (rStation 67 §1) uses $E'(x,y)=E(x,y)+E(ix,iy)$; for $\mathbf Q(\sqrt{-d})$ use $E'(x,y)=d\,E(x,y)+E(\sqrt{-d}\,x,\sqrt{-d}\,y)$ (review §§4.4, 4.6).
3. **R5, conditions (incomplete list).** Besides rStation 66 Thm B and rStation 67 Thm B, R5 also rests on the unrefereed OpenAI Gale preprint (rev. 1581d4c; Lemma 3.4, Prop. 3.3 for degree 6 or 12) and rStation 40 v4 §§2, 8.2, on which rStation 66 Thm B rests; and on published or standard inputs (Gordon §3; Deligne Hodge III 8.2.5; Schmid; Landherr; semisimplicity of polarizable Hodge structures) (review §5).
4. **Novelty.** rStation 67 §1 states that rStation 56 already claims all Eisenstein sixfolds (unrefereed); R5 is a second conditional route to a statement already claimed, not a first claim (review §5).
