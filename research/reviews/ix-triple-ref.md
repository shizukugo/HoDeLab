# Three elliptic pencils: a boundary check and an independent proof

**Verdict.** The formula is correct with the *reduced multiplicative-reduction loci* of the relatively minimal models, and with the *whole zero divisors on the complete base* of the three individual logarithmic Kodaira–Spencer maps. The vanishing criterion proves the rational Hodge conjecture for every smooth projective resolution. It does not assert that all complex classes of type $(2,2)$ are rational or algebraic. No isogeny, independence of monodromy, very-generality, or simultaneous semistable resolution hypothesis is needed.

## 1. Statement and conventions

Let $C$ be a connected smooth projective complex curve. For three nonisotrivial semistable elliptic surfaces with section $f_i:S_i\to C$, use their relatively minimal regular models. Write $D_i$ for the reduced set of fibres of type $I_n$, $n\ge1$, $D=\bigcup_i D_i$, $U=C-D$, $j:U\hookrightarrow C$, $V_i=(R^1 f_{i*}\mathbf Q)|_U$, and $V=V_1\otimes V_2\otimes V_3$. Put $s_r=\#\{x\in D:\#\{i:x\in D_i\}=r\}$. With $L_i=f_{i*}\omega_{S_i/C}$, put
$$
\theta_i\in H^0(C,K_C(D_i)L_i^{-2}),\qquad
d_i=\deg\operatorname{div}(\theta_i)=2g(C)-2+|D_i|-2\deg L_i.
$$
Then, in unshifted intersection-cohomology notation,
$$
\boxed{\ h^{2,2}H^1(C,j_* V)=d_1+d_2+d_3+s_1.\ } \tag{1}
$$
Here $j_*$ is the ordinary sheaf direct image **after tensoring on $U$**, not $Rj_*$ or the tensor of the three direct images. Simultaneous degeneration can give extra invariant tensors. For example, two nonzero rank-one nilpotents acting on two standard factors give a two-dimensional kernel on their tensor product, not a one-dimensional one.

On the Deligne extensions the Hodge graded bundles are $L_i\oplus L_i^{-1}$ by semistability and polarization. The Higgs arrows are nonzero since the period maps are nonconstant in characteristic zero. At an $I_n$ point in parameter $z$ the period can be chosen with $q=e^{2\pi i\tau}=z^n u(z)$, $u(0)\ne0$: the minimal $j$-invariant has pole order $n$, $j(q)=q^{-1}+744+\cdots$, and the local monodromy is unipotent, not its negative. In a normalized period frame the Higgs arrow is a nonzero constant times $d\tau$ with a change of frame by units. Thus $dq/q=n\,dz/z+du/u$ gives a **nonzero logarithmic residue**, even for $n>1$. In particular the zeros counted by $d_i$ occur at smooth fibres of that pencil. See [Hain, Lectures, §§4–5](https://arxiv.org/pdf/0812.1803), [Hain, KZB, Example 5.2 and §12](https://arxiv.org/pdf/1309.0580), [Schütt–Shioda, §§4.3–4.5](https://arxiv.org/pdf/0907.0298), and [Arapura, §2 following Lemma 2.1](https://arxiv.org/pdf/2103.05038v2).

The tensor of the three canonical extensions is canonical: its residues are sums of commuting nilpotents, and the tensor Hodge filtration is the extended one (subbundles with the prescribed restriction). Enlarging $D_i$ to $D$ does not change the Hodge lines. It changes the arrow to $a_i$ in $K_C(D)L_i^{-2}$ by the natural inclusion. Therefore
$$
\operatorname{div}(a_i)=\operatorname{div}(\theta_i)+D-D_i. \tag{2}
$$
A zero of $\theta_i$ at another pencil's cusp must be retained **in addition** to this extra simple zero.

## 2. Independent proof by compact to ordinary supports

For a polarizable unipotent variation $W$ of weight $w$ on $U$, the image of $H_c^1(U,W)\to H^1(U,W)$ is $H^1(C,j_*W)=\mathrm{IH}^1(C,W)$, pure of weight $w+1$, and is $W_{w+1}H^1(U,W)$ (here the subscript denotes the global weight filtration). Indeed $j_!W\to j_*W$ has skyscraper cokernel, so it gives a surjection on $H^1$; the edge map $H^1(C,j_*W)\to H^1(U,W)$ is injective. For the Hodge assertions use [Peters–Saito, main theorem and Cor. 3.5](https://arxiv.org/pdf/0812.2132) or [Zucker, 1979, §13](https://doi.org/10.2307/1971221). The support-forgetting map is strict for $F$.

For the canonical extension $\mathcal W$ the two filtered complexes, in degrees $0,1$, are
$$
[\mathcal W(-D)\xrightarrow{\nabla}\mathcal W\otimes K_C]
\ \lhook\joinrel\longrightarrow\
[\mathcal W\xrightarrow{\nabla}\mathcal W\otimes K_C(D)]. \tag{3}
$$
Use $F^{p-k}$ on coefficients in degree $k$. These compute compact and ordinary supports respectively with $E_1$ degeneration. For the filtered logarithmic comparison see [Wei, Thm. 1, pp. 1–2](https://arxiv.org/pdf/1710.07407) (smooth boundary; residue intervals $(0,1]$ and $[0,1)$ respectively), [Popa–Wu, (4.2)](https://people.math.harvard.edu/~mpopa/papers/WP.pdf), and [Arapura, (2.1) and the following strictness statement](https://arxiv.org/pdf/2103.05038v2). The compact lattice is the twist by $-D$ precisely because monodromy is unipotent. Locally its de Rham complex is acyclic at a puncture: in a logarithmic flat frame the coefficient maps are $kI+\operatorname{Res}\nabla$ for $k\ge1$, all invertible. Inclusion gives the usual map, being the identity on $U$ under $j_!\dashv j^*$. One can also check the compact filtration by duality: evaluation with the ordinary complex for $W^\vee$ lands in $[\mathcal O_C(-D)\to K_C]$ and realizes Poincaré duality. On associated gradeds the two complexes for indices $p,1-p$ are Serre dual, with the two terms reversed, so the $E_1$ pairing in complementary total degrees is perfect. Ordinary degeneration and Poincaré duality then force compact degeneration and identify its filtration with the dual Hodge filtration.

Write $E^{p,q}=\operatorname{Gr}^p_F\mathcal V$ for the tensor VHS. For $p=2$ the right graded complex is
$$
[A=E^{2,1}\xrightarrow{M} B=E^{1,2}\otimes K_C(D)].
$$
Index the columns by the unique $L_i^{-1}$ slot and the rows by the unique $L_i$ slot. In compatible frames the tensor rule gives
$$
M=\begin{pmatrix}0&a_3&a_2\\a_3&0&a_1\\a_2&a_1&0\end{pmatrix},\qquad
\det M=2a_1a_2a_3.
$$
The Higgs rule here has no alternating tensor signs. The determinant is a section of $K_C(D)^3(L_1L_2L_3)^{-2}$. It is generically nonzero, so the map of bundles is injective as a sheaf and its cokernel $Q$ is torsion. Over a DVR its length is the determinant order. The graded compact complex is exactly $([A\to B])(-D)$: differentiation of a local defining equation drops out on passing to the Higgs grading. Thus $\operatorname{Gr}_F^2$ of (3) on $H^1$ is
$$
H^0(C,Q(-D))\longrightarrow H^0(C,Q).
$$
Its image is $H^0(C,\mathcal I_D Q)$, since taking sections is exact for finite-support sheaves. At $x\in D$ the loss is $\dim Q_x/zQ_x=3-\operatorname{rank} M(x)$. Exactly $r$ of the $a_i(x)$ are nonzero at an $s_r$ point. The ranks for $r=1,2,3$ are $2,2,3$: any nonzero $a_i$ gives a nonzero $2\times2$ minor, and the determinant detects full rank. Consequently
$$
\dim\operatorname{Gr}_F^2 H^1(U,V)=\operatorname{length}Q=\sum_i d_i+2s_1+s_2,
\quad h^{2,2}\mathrm{IH}^1(C,V)=\operatorname{length}Q-(s_1+s_2),
$$
proving (1). This proof requires neither vanishing of a global $H^2$ obstruction nor irreducibility of the tensor product. It also explains why the full logarithmic complex alone gives the wrong answer.

## 3. Direct check of the proposed $L^2$ lattices

The curve prescription is $W_0+zE$ in degree zero and $(W_{-2}+zE)\otimes K_C(D)$ in degree one, interpreted as inverse images of residue-fibre subspaces. Here $W$ is the monodromy filtration of the **Higgs residue centered at zero**, not the limit weight filtration centered at three. See [del Angel–Müller-Stach–van Straten–Zuo, §§1–2](https://arxiv.org/pdf/0911.0277) for the prescription, not their subsequent rank-four case list. The present rank is eight. Each bad slot has grading $+1$ on the upper line and $-1$ on the lower, with nonzero lowering residue; each good slot has both weights zero. Add the grades: this is the required filtration by the diagonal $\mathfrak{sl}_2$ action, after rescaling each nonzero lowering map. Equivalently the squared norms on the two bad lines grow as $|\log|z||^{\pm1}$; against the Poincaré metric integrability gives grade $\le0$ for sections and $\le-2$ for logarithmic one-forms.

Let $c_0,c_1$ be the colengths in $A,B$ of the two allowed lattices. The local counts are

| bad slots | grades in $E^{2,1}$ | grades in $E^{1,2}$ | $c_0$ | $c_1$ | $3-r+c_0-c_1$ |
|---:|:---|:---|---:|---:|---:|
| 1 | $-1,1,1$ | $1,-1,-1$ | 2 | 3 | 1 |
| 2 | $0,0,2$ | $0,0,-2$ | 1 | 2 | 0 |
| 3 | $1,1,1$ | $-1,-1,-1$ | 3 | 3 | 0 |

Changing the source lattice multiplies the determinant by $z^{c_0}$ and changing the target divides by $z^{c_1}$. The last column adds the $3-r$ forced zeros of (2); any actual orders of the individual maps are still to be added. The modified determinant is still generically nonzero, so hypercohomology in degree one is exactly the torsion length. This reproduces (1), including the double-cusp case where the target has one allowed logarithmic direction.

## 4. Rational Hodge cycles on the fourfold

Take first a projective resolution $X$ isomorphic over $U$. The fibre product is integral: the factors are flat over the smooth curve and the generic product is geometrically integral, so there are no vertical components or vertical nilpotents. The map $X\to C$ has connected fibres by Stein factorization (geometrically connected generic fibre and normal base). Write $F$ for the smooth projective restriction over $U$. Künneth as variations gives
$$
R^3F_*\mathbf Q=V\ \oplus\ \bigoplus_{i=1}^3 V_i(-1)^{\oplus2}.
$$
The six terms have degree patterns $(1,2,0)$ and permutations. Applying (3) to just one elliptic factor on $C-D_i$, in grade one, gives $h^{1,1}\mathrm{IH}^1(C,V_i)=d_i$: the map is $\theta_i$ and the residue is nonzero at all its punctures. Puncturing further at good places leaves $j_*V_i$ unchanged. In particular
$$
h^{2,2} W_4H^1(U,R^3F_*\mathbf Q)=3\sum_i d_i+s_1.
$$
If (1) is zero, every $d_i$ and $s_1$ vanishes, so the **entire** target $\operatorname{Hom}_{\rm MHS}(\mathbf Q(0),H^1(U,R^3F_*\mathbf Q)(2))$ is zero. A morphism from a pure weight-zero source lands in weight zero after twisting; one must not require $\operatorname{Gr}^2_F$ of the open group to vanish. [Arapura, Cor. 1.4, p. 7](https://arxiv.org/pdf/2103.05038v2) applies with $(\dim X,\dim C)=(4,1)$ and proves rational HC for $X$.

For clarity, the actual cycle argument is also short. The affine curve $U$ has cohomological dimension one for local systems ($D\ne\varnothing$ because the $j$-maps are nonconstant). Leray for the smooth projective family yields an exact sequence of mixed Hodge structures
$$
0\to H^1(U,R^3F_*\mathbf Q)\to H^4(X_U,\mathbf Q)\to H^0(U,R^4F_*\mathbf Q)\to0.
$$
A rational Hodge class restricted from $X$ has a fibrewise image. Relative hard Lefschetz in dimension three writes that image as a relative ample class times a flat rational $(1,1)$ class in $H^0(U,R^2F_*\mathbf Q)$. This last class lifts to a divisor on $X$: the global invariant cycle theorem gives surjectivity from $H^2(X)$ onto the monodromy invariants of a smooth fibre, semisimplicity gives a rational Hodge lift, and Lefschetz $(1,1)$ realizes it. Subtract the product of the two divisors. The restriction of the difference is zero by the vanishing just proved. The boundary has dimension at most three; localization and HC in dimension at most three supply algebraic boundary cycles ([Arapura, Thm. 1.1 and Lemma 1.2](https://arxiv.org/pdf/2103.05038v2)). Likewise, even without vanishing, a rational Hodge class in one of the six $V_i(-1)$ pieces comes from a divisor on $S_i$ times the zero section of the degree-two slot: use $H^1(U,V_i)\hookrightarrow H^2(S_{i,U})$, lift its weight-two class to $H^2(S_i)$ by the lowest-weight restriction theorem and semisimplicity, and take closure of the product from the smooth open. This supplies no cycle for an arbitrary rational tensor class when (1) is positive.

For a resolution that changes even the smooth locus, use a common dense open with $X$: HC passes to the open and back to any smooth projective fourfold compactification by the same localization results, since both boundaries have dimension at most three. This avoids assuming every resolution preserves the given family after shrinking the base. The classical assertion is for smooth **projective** resolutions. If one also means the analogous cycle-surjectivity assertion for smooth proper algebraic models, dominate such a model by a smooth projective one via Chow's lemma and resolution, and use pullback and degree-one pushforward.

## 5. Explicit three different pencils

Over $\mathbf P^1_u$ take the minimal regular model of $y^2=x(x-1)(x-u^2)$. On the finite chart
$$
\Delta=16u^4(1-u^2)^2,\qquad c_4=16(1-u^2+u^4).
$$
At $s=1/u$ set $X=s^2x$, $Y=s^3y$; the equation becomes $Y^2=X(X-s^2)(X-1)$. Thus $c_4$ is a unit at every zero of the minimal discriminant, with fibres $I_4$ at $0,\infty$ and $I_2$ at $1,-1$. In particular the starred fibre of the original Legendre pencil at infinity does not persist ([Schütt–Shioda, §§4.3, 7.11](https://arxiv.org/pdf/0907.0298)). The invariant differential transforms as $dx/y=s\,dX/Y$ in relative differentials, giving $L=\mathcal O(1)$, also seen from total discriminant degree $12$. The $j$-map has poles, and $d=-2+4-2=0$.

Take $u_1=t$, $u_2=it$, $u_3=i(t-1)/(t+1)$ and in each case use the parameter $\lambda=u_i^2$. Their reduced bad sets are respectively $\{0,\infty,\pm1\}$, $\{0,\infty,\pm i\}$, $\{\pm1,\pm i\}$. At each of the six points exactly two pencils degenerate. The three generic elliptic curves remain pairwise nonisogenous even after finite extension: at a point of different reduction their local monodromies are identity versus nontrivial unipotent, a distinction preserved by positive powers but incompatible with a rational isogeny. Thus this is not a self-cube disguised by base change over $C$.

On regular semistable models a nodal factor is locally $xy=z$. At a tuple with one nodal slot the product is smooth; two give $xy=uv$ times a smooth curve; three give $xy=uv=ab$ in six coordinates. The Jacobian criterion in the last model gives the union of the six coordinate axes as singular locus, not an isolated ordinary double point. In the example no triple occurs. The singular locus consists of $2(4\cdot4+2\cdot4+2\cdot2)=56$ disjoint smooth elliptic curves (pairs of nodes times the remaining smooth fibre). Blowing up that locus resolves projectively: transversally this is the vertex blowup of a cone over a smooth quadric surface. No small or crepant resolution is required.

As a numerical cross-check, the open tensor $\operatorname{Gr}_F^2$ has dimension six, yet (1) gives zero. The parabolic Hodge vector in order $(4,0)$ through $(0,4)$ is $(2,2,0,2,2)$. Indeed the graded open complex in degree zero shows no global invariants: the top Higgs arrow and $M$ are generically injective, and the two lower coefficient bundles have negative line summands. Intersection duality kills $H^2$ as well. Each double cusp has invariant dimension four (two standard slots split as a length-three block plus a length-one block, tensored with a smooth rank two), so $\chi(C,j_*V)=8(2-6)+6\cdot4=-8$. Grade four of (3) gives $h^{4,0}=h^0(K_C L_1L_2L_3)=2$; now use symmetry. The vanishing is not vanishing of the whole tensor cohomology.

## 6. Scope checks and overlap

* If “zeros on $D_i$” literally means zeros **supported** there, that reading is false. Pull the above pencil back by $u=t^2+2$ and take its self-cube. The new reduced cusp count is seven, $\deg L=2$, and $d=1$; the extra zero is over the smooth value $u=2$. Formula (1) gives three, not zero. The degree calculation is on $C$ using the log allowance $D_i$.
* If arbitrary reduced nodal nonminimal models are allowed, do not count artificial bad points. Blowing up a smooth point of a good fibre of one pencil away from all three bad sets adds a rational tail and no monodromy. Counting that fibre would increase its $d_i$ by one and $s_1$ by one while leaving the parabolic group unchanged. With the standard relatively minimal convention this problem does not arise.
* On $\mathbf P^1$, [Dettweiler–Sabbah, Prop. 2.3.3](https://ems.press/content/serial-article-files/41214?nt=1#page=20) already express parabolic Hodge numbers for irreducible nonconstant systems by degrees and local Hodge data. The calculation here uses a generically invertible middle arrow, with no irreducibility restriction and arbitrary base genus. [Gordon](https://doi.org/10.1090/S0002-9947-1993-1097167-2) treats modular Kuga self-products; [Arapura, Cor. 2.3 and Lemma 2.6](https://arxiv.org/pdf/2103.05038v2) includes extremal elliptic self-cubes, the equal-pencil vanishing case. His Cor. 1.4 is the general fourfold criterion, not itself the mixed tensor calculation. [Tankeev (2019)](https://geodesic.mathdoc.fr/item/IM2_2019_83_3_a8/) treats standard conjecture $B$ with **pairwise disjoint** discriminants, a different conclusion and opposite configuration. I did not locate an explicit statement of (1) or the six-point mixed example in these sources; that is not a claim of novelty.
