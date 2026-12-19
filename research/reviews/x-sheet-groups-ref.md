# Phase X · Referee report on the moving sheet systems (§§3–4)

**Verdict.** The rank tables and the connected complex group (4) are correct for the stated coefficient and the stated covers. The reflection proof works; the triality argument is valid. Below is also a short independent exclusion of *all* graphs by one adjoint trace, so no classification of outer automorphisms is needed. Two precision corrections:

* The cubic marking carries the extra rank **eight** only. Rank **five** occurs on the sign double cover and the splitting line, not on the cubic. The regular representation supplies two copies of rank eight with the **same** group acting on them.
* At either transposition the negative old Jordan plane gives a **size-three** unipotent block on the entire moving system, not a size-two block. The size-two block is on the **difference image**. Correct the literal size-two assertion in [IX.150 §6](../proofs/ix-bitangent-return.md) if used for the entire space. Its infinite-order conclusion is unaffected.

The extra terms have rational Hodge triples $(4,7,4)$ and $(6,12,6)$ respectively. Neither a hidden rank-seven-over-$E$ VHS nor a simple rank-21 K3 Hodge summand can be extracted. The second exclusion holds even at special smooth parameters and without requiring a map to be $E$-linear. See §§5–6 below for split systems and a tensor strengthening.

## 1. Base and ranks

Use $E=\mathbf Q(t)$, $t^3-t^2-3t+1=0$, and the actual threefold $W_s$ of [the ternary calculation §§1–6](x-ternary-ref.md). Its three *chronological* old operators are $T_i=1+w_i\det(w_i,-)$, with $w_1=e$, $w_2=e+cf$, $w_3=af$, $a=1-t$, $c=t^2-t-1$, $\det(e,f)=1$. The product $T_3T_2T_1$ has primitive cube-root eigenvalues. The three planes are independent for connected monodromy, also on the kernel of the finite label action. These inputs do not require the K3 comparison.

The fixed $s$-cover is $s=\xi^3+\xi^{-3}$ with $G=S_3$, not the full two-torsion field. The cubic is $u=\xi+\xi^{-1}$, $s=u^3-3u$; the sign double has coordinate $\xi^3$. The two transposition values are $\{b_1,b_2\}=\{2,-2\}$, $b_3$ is the remaining fixed unipotent value, and infinity has a 3-cycle. The original threefold fixes the cross-ratio. The moving parameter is **$x$**, with the literal local system of $v^2=x-s$ on the configuration open. In parabolic cohomology $s$ is integrated out with $x$ fixed; only then do we move $x$. No varying coefficient cover, substitution $s=x$, pencil parameter, or quartic-descent character is involved. The sign $\epsilon$ below is the permutation sign.

For $\rho=1,\epsilon,D_2$ put $R_k=H^1(\mathbf P^1_s,j_*((W\otimes\rho)\chi_{x-s}))$, $k=3,5,8$ respectively. At a transposition the standard plane has one positive and one negative line. A positive transvection has difference rank one; its negative has rank two. At infinity every old tensor eigenvalue has cube one (including two eigenvalues $1$ for $D_2$), so **after** the moving sign there are no invariants. At $x$ the operator is $-1$. For fibre rank $r$ at an embedding the compact-image dimension is the sum of the local difference ranks minus $2r$; global invariants and coinvariants vanish. Thus

|$k$|$r$|$b_1,b_2,b_3$|$x,\infty$|dimension|
|---:|---:|---|---|---:|
|3|2|$1,1,1$|$2,2$|$7-4=3$|
|5|2|$2,2,1$|$2,2$|$9-4=5$|
|8|4|$3,3,2$|$4,4$|$16-8=8$|

On the common unramified open finite pushforward commutes with compact support, ordinary cohomology and the map between them, hence with its image. This avoids any extra ramification term in the compact answer. The permutation modules for degrees $1,2,3,6$ are $1$, $1+\epsilon$, $1+D_2$, $1+\epsilon+2D_2$. The splitting curve has genus zero by defects $3+3+4=10$; the same is clear for the two intermediate coordinates. The numerical totals are given with Hodge numbers in §5.

## 2. Point pushing and the actual Jordan forms

Write the old tuple in **product** order as in [IX.146b §9](ix-sixfold-bridge-ref.md): if using the displayed chronological $T_i$, order the labels $3,2,1$. Subscripts referring to $b_i$ below keep the original labels. In product order set $K=W_\nu\otimes\rho$, $M_i=T_i\otimes\rho_i$, $N_i=M_i-1$, $K_i=N_iK$, $P=\prod M_i$. The old $K$ is irreducible: on the kernel of the sheet action every submodule is the old plane tensored with a multiplicity subspace, necessarily stable under $G$ for invariance under the full group. The symmetric form on the moving space is from the symplectic coefficient and parabolic duality.

In the affine-cocycle model the moving affine involution can uniquely be recentered at zero. Old translations then range independently over $K_i$: the infinity condition is vacuous since $1+P$ is invertible. Bringing the moving meridian next to the $i$-th one by Hurwitz switches, twisting, undoing the switches and recentering gives exactly (5), $B_i=1+E_i\operatorname{pr}_i$. The observation point for the coefficient can be outside the push disk, so there is no extra scalar sign. One can use inverse parameter generators consistently. To see directly that the columns $E_i$ are a direct-sum isomorphism, write $S=\sum z_i$ for $z_i\in K_i$ with $\sum E_i z_i=0$. The $j$-th equation is
\[
 M_j\Big(S-2\sum_{i\le j}z_i\Big)=S-2\sum_{i<j}z_i.
\]
Iteration gives $PS=-S$, so $S=0$ and then every $z_i=0$. The dimensions agree. This proves both injection of each column and spanning, without a separate generic-infinity assertion.

For a nonzero invariant subspace $A$, some $A_i=E_i^{-1}A$ is nonzero by applying $B_i-1$ to a nonzero coordinate. For $i\ne j$, (5) gives $N_j A_i\subset A_j$; for $j=i$ use $B_i E_i=E_i(-M_i)$. Thus $\sum A_i$ is a nonzero old submodule, hence $K$, and $A_j\supset N_jK=K_j$. This proves absolute irreducibility. In particular this is not an inference from the number of sheets.

The projection to each $K_i$ is onto, so $\operatorname{im}(B_i-1)=E_iK_i$. On it the action is $-M_i|_{K_i}$. A Jordan block at $+1$ of size $m>1$ loses one place upon restriction to the difference image, whereas a block at $-1$ is unchanged. Thus at one embedding, with $J_3$ denoting $J_3(1)$ and exponents indicating multiplicities, the **full** finite inertia is

|system|$x=b_1,b_2$ (each)|$x=b_3$|
|---|---|---|
|$R_3$|$-1,1^2$|$-1,1^2$|
|$R_5$|$J_3,1^2$|$-1,1^4$|
|$R_8$|$-1,J_3,1^4$|$(-1)^2,1^6$|

Consequently the first two rank-eight generators are **not** reflections; their semisimple parts are. The final rank-eight involution is **not** a reflection. The first two in rank five are unipotents, the third a reflection. A single size-two block at $+1$ with only size-one blocks besides would also violate the orthogonal parity rule.

## 3. Density in each projection

For rank three, in the basis $v_i=E_iw_i$ with original labels, (5) gives the reflection coefficients $B_i v_j=v_j-b_{ij}v_i$ for
\[
 b=\begin{pmatrix}2&c&a\\ c&2&a\\ a&a&2\end{pmatrix},\qquad \det b=2.
\]
Indeed the off-diagonal coefficient in (5) is the signed $\det(w_i,w_j)$, with the product order opposite chronological order. The form is indefinite at the negative root of $t$ and definite at the two positive roots: the $1,3$ principal minor is $4-a^2=t(1+(3+t-t^2)^2)$. This also fixes the active embedding independently of any K3 comparison. The product of reflections in $v_1,v_3$ is hyperbolic at the negative root ($a^2>4$); it has infinite order at every embedding by injectivity of the field embeddings on the same matrix word. Hence the closure has nonzero Lie algebra. As a module for the full image $\mathfrak{so}_3\simeq\bigwedge^2 V\simeq V\otimes\det V$ is irreducible, so the Lie algebra is full.

For ranks five and eight the proposed real argument works, including at embeddings without any available arithmetic discreteness. Enlarge the generated group by the Jordan parts of the generators; this stays in the real points of its algebraic closure since the unipotent part is in the connected one-parameter closure of powers of the square. Take the orbit of one actual reflection line under this enlarged group. The reflection in each orbit line is present by conjugation. Normalize representatives to common norm $+1$ or $-1$. They span by irreducibility. The nonorthogonality components span mutually orthogonal nondegenerate subspaces: a radical would be orthogonal to the whole space. These subspaces form a finite direct sum permuted transitively.

A unipotent preserves each component (a power does, and the unipotent is a polynomial in that power). Components of dimension one are impossible since then all these unipotents would be trivial. Exchanging two components of dimension $d$ costs difference rank at least $d$, by restricting the difference map to the first. Hence the reflection parts preserve all components. In rank five nothing else can permute them. In rank eight only the final involution could act; if transitive and nontrivial it exchanges two four-spaces, impossible at difference rank two. This excludes imprimitive splitting **before** the density step.

A nonidentity unipotent moves some root. Its integral powers on the root give an unbounded polynomial sequence, hence unbounded pairing with some member of a fixed root basis. For a pair with absolute pairing $>1$ the reflection product is hyperbolic on the pair's nondegenerate plane, identity on its perpendicular. Its powers have algebraic closure containing the plane rotation torus, giving the wedge of the two roots in the Lie algebra. Every root lies on such a strong edge by transitivity. If $z$ is nonorthogonal to $e$ and $(e,f)$ is strong, the pairings of $z$ with $(s_es_f)^n e$ are unbounded in at least one direction: there are two reciprocal real eigenvalues of unequal absolute values, with not both pairing coefficients zero. The iterates remain in the strong component of $e,f$ since each reflection fixes its own line and preserves the strong graph. Thus every nonorthogonality edge lies within one strong component, giving strong connectivity. Brackets along a path recover all wedges since each intermediate root has nonzero norm. This proves the full orthogonal Lie algebra, not a claim of topological density or arithmetic index.

## 4. Independence, including triality

A subdirect Lie algebra of these simple factors has zero radical by projection, and distinct factors can fail to be independent only by graphs of isomorphisms. The three ranks have different simple Lie algebras. On two embeddings of the same rank a graph must be normalized by every simultaneous monodromy element, by normality of the identity component. Thus its isomorphism intertwines the two **adjoint** actions of every word, including words outside the identity component.

The manuscript's argument is correct: Jordan decomposition gives intertwining for the reflection parts. For unit normals $e,e'$ over $\mathbf C$ the negative conjugation spaces are $e\wedge e^\perp,e'\wedge(e')^\perp$. The Killing form on these is $-2(n-2)$ times the perpendicular form in the usual wedge convention. A Lie isomorphism preserves this form, hence on the negative space agrees with conjugation by the isometry extending $e\mapsto e'$. The brackets of that space generate the rest. This rules out triality automorphisms **not realized on the vector representation**; one need not and should not assume that every automorphism is inner. The scalar ambiguity for the meridians disappears by the nonzero equal traces. Pullback of the difference images then gives $l_j N_j z=N_j' l_i z$ for $z\in K_i$, also at $i=j$. Relations glue because $\bigcap\ker N'_j=0$ and $\sum K_i=K$; equivalence on the old sheet kernel is impossible.

**Short alternative using one word.** This check avoids both the graph automorphism classification and the reconstruction of the old tuple. Use the representatives of (5), and set $C=B_{b_1}B_{b_3}$, $r=a^2-2$. On $E_1K_1\oplus E_3K_3$ the two old sheet actions split simultaneously by the signs of the transposition at $b_1$ (the other sheet action is identity). The quotient is fixed by $C$. In each sign the diagonal actions of the respective generators on their own columns are $-M_1,-M_3$ and the off-diagonal entries are $\pm N_1,\mp N_3$. Thus the trace on the two-column subspace is
\[
 \operatorname{tr}(-M_1|_{K_1})+\operatorname{tr}(-M_3|_{K_3})-\operatorname{tr}(N_1N_3|_K)
\]
within that sign sector. In the positive sector $\operatorname{tr}((T_1-1)(T_3-1))=-a^2$, giving dimension two, trace $r$, determinant $1$. In the negative sector the last trace changes to $+a^2$, giving dimension three, trace $1-a^2$, determinant $-1$. Its characteristic polynomial is reciprocal as a multiset of roots: it is the rank-five orthogonal calculation with two fixed quotient eigenvalues removed. Thus the two polynomials are $p_+(z)=z^2-rz+1$ and $p_-(z)=(z+1)(z^2+rz+1)$. The two sign restrictions in rank eight use exactly these matrices, even though the **whole** sheet representation does not split under all three generators. Therefore

|$k$|characteristic polynomial of $C$|$\operatorname{tr}(\operatorname{Ad} C)$|
|---:|---|---:|
|3|$(z-1)p_+$|$1+r$|
|5|$(z-1)^2p_-$|$-r$|
|8|$(z-1)^3p_+p_-$|$2-r^2$|

Here $\operatorname{Ad}$ on $\mathfrak{so}$ is $\bigwedge^2$, so the trace is $((\operatorname{tr}C)^2-\operatorname{tr}(C^2))/2$. In rank eight the ordinary trace is just $2$ and would not suffice. Since $N_{E/\mathbf Q}(a^2)=4$, $a^2$ is not rational; neither is $r^2$ since $E$ is cubic. Each adjoint trace generates $E$ and distinguishes the three embeddings. This contradicts every graph, **including triality graphs**.

It follows that the connected complex group is $\prod_\nu(\mathrm{SO}_3\times\mathrm{SO}_5\times\mathrm{SO}_8)_\nu$. Passing to any fixed finite parameter cover, after deleting its branch values, preserves this identity component by finite index. On the original $x$-open one can even specify the component group: the determinants are identical across embeddings of a given rank and satisfy $d_3=d_5d_8$. The two sign triples $(-,+,-)$ and $(-,-,+)$ occur at $b_1,b_3$. The algebraic closure is the full inverse image of their four-element subgroup under determinants, because it already contains the product of special groups. Finite pullback need not preserve this disconnected statement.

## 5. All Hodge numbers

Write $\nu_-$ for the negative root and $\nu_+$ for **each** positive root. Use triples $(h^{2,0},h^{1,1},h^{0,2})$ in weight two. Only the anti parabolic part is being counted, not boundary divisors or the fixed quotient surface.

|system or fixed $s$-base|$\nu_-$|each $\nu_+$|rational total|rational rank|
|---|---|---|---|---:|
|$R_3$ (degree 1)|$(1,1,1)$|$(0,3,0)$|$(1,7,1)$|9|
|$R_5$|$(2,1,2)$|$(1,3,1)$|$(4,7,4)$|15|
|$R_8$|$(2,4,2)$|$(2,4,2)$|$(6,12,6)$|24|
|degree 2: $R_3+R_5$|$(3,2,3)$|$(1,6,1)$|$(5,14,5)$|24|
|degree 3: $R_3+R_8$|$(3,5,3)$|$(2,7,2)$|$(7,19,7)$|33|
|degree 6: $R_3+R_5+2R_8$|$(7,10,7)$|$(5,14,5)$|$(17,38,17)$|72|

In primitive surface intersection signs the real signatures of the three irreducible rows are respectively $(2,1),(0,3),(0,3)$; $(4,1),(2,3),(2,3)$; and $(4,4)$ at all three places. In particular the rank-eight group is split at the real places; this is not a splitting of its standard VHS.

Here is a derivation needing no assumption on K3 realization. For an effective weight-one coefficient $U$ with no invariants or coinvariants on a punctured sphere, let $L=F^1_{\rm up} U$ be its upper Hodge bundle (residues in $(-1,0]$). Then
\[
 h^{2,0}H^1(j_*U)=\deg L-\operatorname{rk}L.
\]
Indeed the top filtered de Rham complex of the middle extension is $[0\to K_{\mathbf P^1}\otimes L]$: no derivatives from a higher grade enter, by [Saito (1.3.2), Theorem 1.4](https://arxiv.org/pdf/1605.00435#page=4), or [Dettweiler–Sabbah (2.2.1)](https://arxiv.org/html/1209.4185v3#S2.SS2.E1). Projective strictness and $H^2(j_*U)=0$ kill $H^1(K\otimes L)$, and Riemann–Roch gives the formula. Apply to the rational variation and project to an embedding. Compare [IX.38 §2](../proofs/ix-hyper-model.md). Upper degree is parabolic degree plus the sum of the upper fractions: on a unipotent chart $t=u^m$ the extra pole of an upper frame for fraction $a/m$ is $u^{-a}$. Parabolic degree scales under finite pullback and does not change under a finite line twist, by taking a common cover killing the finite parts.

For untwisted $W_\nu$, the parabolic dimension is $3+2-4=1$, necessarily real type $(1,1)$, so $\deg F^1_{\rm up}W_\nu=1$. Only infinity has a nonzero upper fraction $\alpha\in\{1/3,2/3\}$. The parabolic degree is $\delta=1-\alpha$. Twisting on the original line yields
\[
 h^{2,0}(R_{3,\nu})=\delta+\tfrac12+\{\alpha+\tfrac12\}-1=\mathbf 1_{\alpha=1/3}.
\]
By the rank-three Gram computation, the invariant form is indefinite precisely at $\nu_-$, and is proportional to the polarization by absolute irreducibility. A polarized effective real rank-three weight-two space is indefinite precisely when $h^{2,0}=1$. Hence $(\alpha,\delta)=(1/3,2/3)$ at $\nu_-$ and $(2/3,1/3)$ at both $\nu_+$. This resolves the fraction convention without guessing an eigenline at infinity.

On a degree-$d$ cover in the table all finite old cusps remain unipotent. The $d$ points above $x$ contribute $d/2$, and each point of index $e$ over infinity contributes $\{e(\alpha+1/2)\}$. Thus the total top count is
\[
 d\delta+d/2+\sum_{p\mid\infty}\{e_p(\alpha+1/2)\}-1.
\]
The infinity partitions are $(1),(1,1),(3),(3,3)$ in degree order. Equivalently $R_5$ adds $1$ to the *single* $R_3$ top count by the two extra half-fractions of $\epsilon$; the cubic top count $3\delta+1$ minus the original one gives $2$ for $R_8$ at every embedding. Complex conjugation and the rank table determine all middle numbers.

## 6. Rank-seven test, even allowing splittings

**VHS and very general fibres.** Connected monodromy on each complex standard is irreducible and the standards are mutually inequivalent. On a rational $R_k$ the commutant is exactly $E$ (three complex scalars, already supplied by $E$), and on multiplicities it is the corresponding matrix algebra over $E$. The same holds for very general Hodge maps: a rational Hodge projector persists off countably many exceptional loci on the parameter curve, and its orbit is finite by definiteness on continuing Tate tensors and a stable lattice. Hence it commutes with the connected group. The argument also applies after any finite parameter pullback. Thus every rational subobject of a finite direct sum is, up to isomorphism, a sum of copies of the three rational simples, including possible diagonals among repeats. Its rational rank is $3(3m_3+5m_5+8m_8)$. There is **no** solution of $3m_3+5m_5+8m_8=7$, even for a split subobject; in particular no $8=7+1$ or $5+2$ extraction. Moreover a rational summand with $h^{2,0}=1$ can only be one $R_3$. Adding Tate classes from elsewhere can pad a rank-nine K3-type structure but cannot raise its transcendental rank. Indeed the rank-eight Hodge table already forbids an $E$-rank-seven K3-type hyperplane with an $E$-line complement: a real one-space has no top type.

**Every smooth $x$, no linearity assumption.** A simple rational weight-two K3-type summand $A$ of dimension $n$ in any sum must inject under projection into one single $R_k$. For $n=21$ the only possible target by rank is $R_8$, but $19=h^{1,1}(A)>12=h^{1,1}(R_8)$. More strongly, let $m\ge1$ be the multiplicity of $A$ in that one $R_k$ at the specified point. Its full isotypic component is stable under all Hodge endomorphisms, hence under $E$, whether or not the given injection is $E$-linear. Therefore $3\mid mn$ and $m(n-2)\le12$. If $3\nmid n$ this forces $m\ge3$ and $n\le6$; otherwise $n\le12$. In particular even a simple **rational** rank-seven K3 type is excluded. This uses only polarizability, the sheet splitting and the Hodge numbers, not generic monodromy at a special point. It does not assert absence of extra Tate classes at exceptional parameters.

**Stronger very general tensor statement (sheets only).** In the rational tensor category generated by $R_3(1),R_5(1),R_8(1)$ the only simple non-Tate object of Hodge types $(-1,1),(0,0),(1,-1)$ with top multiplicity one is $R_3(1)$. Here are details to prevent confusing a triality twist or a seven-dimensional symmetric-power representation with a new K3. Every Hodge subobject is stable under the connected product by the same projector argument; conversely the weight-zero Hodge cocharacter belongs to the product since it commutes with $E$ and preserves each form. On the standards it is nontrivial on the single active ternary and on **every** rank-five and rank-eight factor. In a complex irreducible constituent of a tensor subobject, each nontrivially represented such factor contributes maximum cocharacter weight at least one: its simple Lie algebra acts faithfully, weights are integral, and their sum is zero. Maxima add across factors. Thus at most one such factor can occur per constituent. Any use of a new sheet factor forces Galois conjugates using all three embeddings of that rank. They must be different constituents by the preceding bound, so their combined top multiplicity is at least three. Only ternaries remain. A constituent meeting the active ternary has to use its standard (irreducibles of $\mathrm{SO}_3$ have highest cocharacter weights $0,1,2,\ldots$ for this primitive cocharacter). Any additional inactive factor in that constituent multiplies its top multiplicity by at least three. Hence it is the single active standard, whose rational orbit gives $R_3(1)$; equivalently a nonzero group Hom from $R_3(1)$ descends by linear equations and is a Hodge map. Simplicity finishes the claim. The argument concerns the given systems and Tate twists, not arbitrary new covers, extra fixed Hodge inputs or unrelated moving families.
