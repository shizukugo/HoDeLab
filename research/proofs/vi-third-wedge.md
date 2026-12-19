# M115 · A quartic-double-solid method for the third exterior twist

SurfaceDefect. Proposed new period argument, separate from [the elliptic second exterior twist](vi-elliptic-symmetric.md). Distinguish the earlier [eight-point Eisenstein calculation](https://rstation.ai/problems/hodge_conjecture/papers/71) from the proposed Gaussian case. The reference to all Gaussian powers means all exterior twists for the compatible rank-six curve ball, not all abelian varieties over the Gaussian field.

**There is a direct geometric solution for $m=4,\ k=3$, and hence for every $k$ in the Gaussian family.** The same proof works for the Eisenstein eight-point family with multiplicities $2^4 1^4$. For the twelve-simple-point Eisenstein family I obtain the complementary powers $k=8,9,10$, a precise obstruction to the analogous pencil construction, and an exact reduction of the remaining powers to the specified Kuga–Satake correspondence.

The construction below replaces the difficult cubic-fourfold calculation of [rStation 71](https://rstation.ai/problems/hodge_conjecture/papers/71) by a quartic-double-solid pencil and a period calculation. I use the carrier idea, not that paper’s computational assertions.

## 1. The Gaussian exterior cube

Write $P,Q$ for the two products of four osculating planes on $\operatorname{Sym}^3\mathbf P^1=\mathbf P^3$, partitioning the eight roots arbitrarily. Besides $E:y^2=x^3+x$, take the elliptic curve
$$
D:z^4=s^3(s-1)^3.
$$
Its holomorphic differential is $ds/z$. Thus the character $i$ of $z\mapsto iz$ is antiholomorphic. On $E$ use $(x,y)\mapsto(-x,iy)$, whose differential character is $i$.

The matching fourth-root actions and geometric permutations on $C^3\times D\times E$ fix the desired ordinary alternating tensor
$$
W=\bigwedge_K^3 V\otimes_K L^2.
$$
Indeed the geometric permutation already includes the odd Künneth sign. The quotient has Weierstrass equation
$$
Y^2=X^3+P Qs^3(s-1)^3X.
$$
The new coordinate is
$$
X=cP s(s-1)^2,\qquad v=Y/(P s(s-1)^2).
$$
Then
$$
v^2=c\,s(s-1)\big(c^2P(s-1)+Qs\big).
$$
Putting $a=c^2,\ u=a(s-1)/s$, the fixed-$c$ fourfold becomes, up to a nonzero scalar square,
$$
\boxed{\quad Z_a:\quad w^2=u(u-a)(uP+Q).\quad} \tag{1}
$$
The same pencil occurs for the Eisenstein arrangement $P^2Q$: using the elliptic $z^6=s^5(s-1)^4$, take $X=cP s^2(s-1)$, giving $a=c^3$.

The important fact is that **the image of $H^4$ of a smooth resolution of (1) in the open $u\ne0,a,\infty$ is Tate**, for general $a$. Here is an independent proof.

## 2. The quartic-pencil calculation

Let $Y_u:y^2=uP+Q$ be the quartic double solids, and let $\mathbb V=R^3$ on their smooth parameter open, twisted by the quadratic system of $\sqrt{u(u-a)}$.

The finite nonzero singular members are nodal for a general configuration. Indeed away from the base locus,
$$
P/Q=\prod_{j=1}^3 r(x_j),
\qquad
r(t)=\frac{\prod_{i\le4}(t-b_i)}{\prod_{i>4}(t-b_i)}.
$$
For general $r$ its critical points are simple. Distinct critical triples give ordinary Morse points; a repeated root cannot be critical on the symmetric product, since the second elementary-coordinate derivative detects the nonzero second derivative of $\log r$. Along the base locus at most three planes meet, so the two products cannot both have vanishing gradient there.

I claim
$$
F^3 IH^1(\mathbf P^1,\mathbb V)=0. \tag{2}
$$
The smooth $Y_u$ are Fano, and $F^2 H^3(Y_u)$ has basis the ten residues
$$
\omega_q(u)=\operatorname{Res}\frac{q\,\Omega}{(y^2-uP-Q)^2},
\qquad q\in H^0(\mathbf P^3,\mathcal O(2)).
$$
The weighted volume form is for $\mathbf P(1^4,2)$.

Since $F^3\mathbb V=0$, the filtered de Rham complex of the intermediate extension gives every class on the left of (2) as a section
$$
\frac{\omega_{q(u)}(u)\,du}{\sqrt{u(u-a)}},
\tag{3}
$$
where $q(u)$ is a rational quadratic-valued function. The section belongs to $\Omega^1\otimes F^2\mathcal V^{>-1}$, with Deligne residues in $(-1,0]$. In particular every flat period of its coefficient has growth strictly less than a simple pole, allowing logarithms. This is the lowest-piece formula of Saito’s intermediate extension; see [Mihnea Popa, Example 2.9](https://arxiv.org/html/1605.08093v2#SS2) and the [independent frame and endpoint audit](../reviews/phase6-quartic-pencil.md).

**Finite nonzero parameters.** At a smooth member the residue frame is nondegenerate. At a nodal member it remains injective after restriction to the smooth locus. For clarity, pull back to the ordinary quartic
$$
\widehat Y_b: W^4=bP+Q\subset\mathbf P^4.
$$
The numerators become $2Wq$. Its singularities are $W^4+x_1^2+x_2^2+x_3^2$; the sum of weights is $7/4$, and $W$ has weight $1/4$. Hence $I_0=\mathcal O,\ W\in I_1$, by [Zhang, Corollary B](https://arxiv.org/html/1810.06656v3#S1.Thmtheorem2). The $F^3$ complement complex is
$$
\Omega^3_{\mathbf P^4}(4)\longrightarrow
\Omega^4_{\mathbf P^4}(8)\otimes I_1.
$$
Its global differential contributes just the degree-three partial derivatives, none of whose span meets $Wq$ nontrivially. Strictness gives the claimed injection into complement cohomology. Removing the isolated singularities and taking residue remains injective: the ambient $H^4$ restricts to zero on the hypersurface complement. Thus a compact cycle in the smooth locus detects any nonzero limiting numerator. Such a cycle deforms locally, excluding poles of $q$ there. At $u=a$ the additional square-root factor likewise excludes a pole.

**At $u=0$.** If $q(u)=u^d(q_0+\cdots)$, choose a double line of $Q=0$ on which $q_0$ is nonzero. Such a line exists: a quadric containing all six double lines vanishes on each of the four planes. Near this line write
$$
Q=xyA,\qquad P=B.
$$
Take transverse vanishing two-spheres over a closed loop on the elliptic double cover $\eta^2=B|_{\ell}$, avoiding the zeros of $A B$. In coordinates $x'=xA/B,\ y'=y,\ Y'=y_{\rm cover}/\sqrt B$, the transverse equation is exactly $Y'^2-x'y'=u$. The tube integral for the pole-two residue scales by $u^{3/2-2}$; its leading coefficient, up to a fixed nonzero constant, is
$$
\oint \frac{q_0|_\ell\,dz}{A|_\ell\sqrt{B|_\ell}}.
$$
It is nonzero for some loop. If $q_0$ is nonzero at either zero of $A|_\ell$, take a residue loop; otherwise $q_0|_\ell$ is proportional to $A|_\ell$, giving a nonzero holomorphic elliptic differential. The transverse constant is nonzero by differentiating the ordinary vanishing-sphere period proportional to $\sqrt u$.

Consequently (3) has a period of order $u^{d-1}$, requiring $d\ge1$.

**At infinity.** Put $t=1/u$ and rescale the double-cover coordinate by $\sqrt t$. The residue contributes $t^{3/2}$, while $du/\sqrt{u(u-a)}$ contributes $t^{-1}dt$. The same double-line calculation, now on $P=0$, contributes $t^{-1/2}$. Thus a nonzero leading coefficient of a polynomial $q$ of degree $e$ gives a period of order $t^{-e}$, requiring $e\le0$.

This contradicts $q(0)=0$, proving (2).

Pure weight four and conjugation make the parabolic group Tate. On the smooth parameter open the other $H^4$ Leray term is Tate by hard Lefschetz on the double solid. Reinstating the finite nodal fibers adds only Gysin images from $H^2$ of their resolutions, again Tate since nodal Fano double solids are rationally connected. This proves the asserted open-image statement without an isolated-singularity computation on a cubic bundle.

## 3. Actual surfaces and the curve source

Take a projective resolution of the fivefold over the $c$-line preserving the original smooth elliptic open $PQ\ne0,\ s\ne0,1,\infty$. Over a sufficiently small affine open $B$ of the $c$-line, the image variation
$$
\mathcal I=\operatorname{im}(R^4f_*\mathbf Q\longrightarrow R^4 f^\circ_*\mathbf Q)
$$
is Tate by §2. The fixed-$c$ fourfolds are rationally connected by projection to $u$, whose general fibers are smooth quartic double solids, and [Graber–Harris–Starr](https://arxiv.org/abs/math/0109220). The total fivefold is rationally connected as well.

A polarized integral Tate variation has finite monodromy. Each rational fiber class in $\mathcal I$ lifts by semisimplicity to a rational Hodge class of the resolved fourfold; this is algebraic by the uniruled-fourfold theorem (resolve a dominant map from a ruled fourfold and use hard Lefschetz and $(1,1)$ on its threefold base and the blowup centers). Relative Hilbert multisections therefore give actual surface families over finite covers of $B$ surjecting onto $\mathcal I$.

The transfer is particularly simple using this **open image**, rather than a specified exceptional decomposition. Subtract the $R^5$ edge via relative hard Lefschetz and invariant cycles; it comes from a hyperplane times $H^3$ of the rationally connected total space, hence has coniveau two by decomposition of the diagonal. On affine $B$, the remaining Leray term is $H^1(B,R^4)$. Surjectivity onto $H^1(B,\mathcal I)$ and strictness of weights allow subtraction of cylinder classes from the compactified multisection curves. The remainder restricts to zero on the elliptic open over $B$.

The quotient graph followed by the all-degree-one projector kills the original boundary: each component of its inverse image fixes a curve coordinate at a branch point. Vertical components meeting the open are birational to rationally connected fixed-$c$ models; $c=0,\infty$ give the zero-torsion and infinity sections. Their $H^3$ Gysin images have coniveau two. Localization and the projected quotient trace thus give
$$
W\subset N^2H^5(C^3\times D\times E).
$$
Top odd coniveau supplies a curve correspondence; the polarized transpose and polynomial inverse on the primitive image give the algebraic splitting.

The general-configuration argument suffices for every smooth configuration: the primitive period chart is ball-open, its rational unitary group has dense real orbit, and the ordered configuration space is connected with fixed rational Hermitian form. Transport is by weight-one isogenies.

## 4. Higher powers and the remaining Eisenstein obstruction

For $N=2m-2$, the corrected determinant
$$
\Delta=\det_K V\otimes_K L^{N-2}
$$
is algebraic by a short Fermat construction. The determinant quotient is the cyclic arrangement $w^m=\prod_{i=1}^{N+2}L_i$ on $\mathbf P^N$. It is also a finite quotient of the degree-$m$ Fermat $N$-fold via $L_i=X_i^m,\ w=\prod X_i$, after scaling the unique linear relation. The fiber-product correspondence identifies the invariant summands by finite trace. [Shioda–Katsura](https://projecteuclid.org/journalArticle/Download?urlid=10.2748%2Ftmj%2F1178229881) reduces Fermat cohomology to Fermat curves and Tate factors; for $m=4,6$ their Jacobians are isogenous to powers of the respective CM elliptic curve. Thus all corrected determinant classes are algebraic. This is also the special case of the cyclic determinant construction in [§3 of this preprint](https://raw.githubusercontent.com/openai/math/main/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026/paper.pdf#page=9).

The perfect exterior pairing with this determinant transfers geometric $P_k$ to $P_{N-k}$, where
$$
P_k=(\wedge_K^k V\otimes_K L^{k-1})(k-1).
$$
Therefore **all Gaussian powers are now geometric**, and for the simple-root Eisenstein rank ten one gets $k=8,9,10$ in addition to $k=1,2$.

The analogous Eisenstein fixed-coordinate construction has a genuine obstruction. For twelve simple planes, fixing $X=cB(Q,s)$ in the sextic Weierstrass carrier leaves, at fixed general $c,s$, a double solid
$$
Y^2=J+\lambda B^3
$$
with $B$ a rational section of degree four. Every quadric $q$ gives a regular three-form $q\Omega/Y$ on its smooth model for general $\lambda$. Indeed on a common log resolution the branch valuation is $\min(v(J),3v(B))\le v(J)$, apart from the moving reduced member. The SNC arrangement gives discrepancy at least $v(J)-1$, sufficient to absorb $\lfloor v(J)/2\rfloor$. Thus these threefolds have at least ten holomorphic three-forms; rational connectedness of the quartic fibers cannot be imitated by changing the rational monomial.

Finally, the outstanding $k=3,\dots,7$ problem is exactly linked to the **specified** Kuga–Satake correspondence, not merely a half-twist inclusion. For $T=(V\otimes_K L)(1)$ on the isotrivial K3, write $T_K=W_+\oplus W_-$ for the isotropic embedding spaces. In the full even Clifford module $H$, the specified operators $R(x)a=xav_0$ satisfy the Clifford relations up to $q(v_0)$. The vacuum $M=\ker R(W_-)$ is pure holomorphic at the chosen embedding: an antiholomorphic vacuum would also be killed by $W_+^{-1,1}$, contradicting the Clifford pairing. Exterior multiplication gives
$$
H_K\simeq \bigoplus_{k=0}^N\wedge^k W_+\otimes M .
$$
If the prescribed operators are algebraic, composing them on a vacuum elliptic line realizes every $P_k$. Conversely geometric splittings of all $P_k$ realize the operators by exterior multiplication and contraction; the identification of the resulting weight-one models is algebraic. This is the exterior-algebra form of [van Geemen’s spin decomposition](https://arxiv.org/pdf/math/0008076#page=8). It also gives the full Clifford consequence for the Gaussian case.

I have not independently established the remaining rank-ten operators; an unrestricted recent K3 correspondence preprint would imply them, but is not a premise of the construction above.
