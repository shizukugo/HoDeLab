# IX · Residue criterion, odd exterior powers, and fourfolds over curves

**Verdict.** The fourfold criterion passes. The relevant vanishing is for the **parabolic** part, not generally for all open cohomology. The odd exterior-power assertion passes for every **effective** polarized weight-one variation (in particular every geometric $R^1$). If “weight one” is allowed to include other Hodge types, it needs that qualification; see §5. No assertion about arbitrary fourfolds without the Higgs hypothesis, or about arbitrary higher-dimensional compactifications, follows.

## 1. Exact formula on a curve

Let $C$ be a smooth connected complex projective curve, $D$ a nonempty finite reduced divisor, $j:U=C-D\hookrightarrow C$, and $L=K_C(D)$. Let $V$ be a polarizable rational VHS of weight $2p-1$ on $U$ with unipotent local monodromy. Use the Deligne lattice $\mathcal V$ with nilpotent residues and the extended filtration by subbundles. Put $E^a=\operatorname{Gr}^a_F\mathcal V$ and suppose
$$
\theta_p:E^p\longrightarrow E^{p-1}\otimes L
$$
is generically an isomorphism. Write $T=\operatorname{coker}\theta_p$, $T_x$ for its **stalk**, and $\mathfrak m_x$ for the maximal ideal. Then
$$
\begin{aligned}
\operatorname{Gr}^p_F H^1(U,V)_{\mathbf C}&\simeq H^0(C,T),\\
\operatorname{Gr}^p_F H^1_{\rm par}(U,V)_{\mathbf C}
&\simeq H^0(C,\mathcal I_D T)
=\bigoplus_{u\in U}T_u\ \oplus\ \bigoplus_{s\in D}\mathfrak m_sT_s . \tag{1}
\end{aligned}
$$
Here $\mathcal I_D T$ is the **image** of $T\otimes\mathcal O_C(-D)\to T$, not the tensor product itself. If $a_{x,i}$ are the nonnegative Smith exponents, the parabolic dimension is
$$
\sum_{u\in U,i}a_{u,i}+\sum_{s\in D,i}\max(a_{s,i}-1,0)
=\deg\operatorname{div}(\det\theta_p)-\sum_{s\in D}\operatorname{corank}\theta_p(s). \tag{2}
$$
Thus the proposed elementary-divisor condition is **equivalent** to vanishing of this complex graded piece, not necessary for absence of *rational* Hodge classes. A boundary determinant zero need not be simple: the issue is the largest elementary divisor.

Indeed, parabolic cohomology is the image of $H^1_c(U,V)\to H^1(U,V)$, equivalently the kernel of restriction to the direct sum of the punctured-disc groups, by the compact-support localization triangle. It is also $H^1(C,j_*V)$ (ordinary sheaf $j_*$): the low-degree sequence for $Rj_*$ identifies that group with this kernel. On a curve $IC_C(V)=j_*V[1]$ in perverse normalization. By [Peters–Saito, Theorem 3.7, pp. 12–13](https://arxiv.org/pdf/0812.2132#page=12), the image is exactly $W_{2p}H^1(U,V)$, pure of weight $2p$. Consequently vanishing in (1) implies
$$
\operatorname{Hom}_{\rm MHS}(\mathbf Q(-p),H^1(U,V))=0.
$$
Every such morphism factors through the lowest weight and would give a $(p,p)$ vector there.

## 2. The requested residue check

Use the two-term complex in degrees $0,1$
$$
K_*=[\mathcal V\xrightarrow{\nabla}\mathcal V\otimes L],\qquad
F^aK_*=[F^a\mathcal V\to F^{a-1}\mathcal V\otimes L].
$$
Filtered logarithmic comparison and projective strictness give the Hodge filtration on $H^*(U,V)$ and degeneration at $E_1$; see [Arapura, (2.1) and the following paragraph, pp. 8–9, base a point](https://arxiv.org/pdf/2103.05038#page=8), [Saito, *Mixed Hodge Modules*, Prop. 3.11(ii)](https://ems.press/journals/prims/articles/3552). Use the log comparison, not an identification of the zero-residue-eigenvalue lattice with the localized filtered $\mathcal D$-module. The latter has a different generating lattice; compare [Popa–Wu, §4, (4.2)](https://people.math.harvard.edu/~mpopa/papers/WP.pdf#page=7). Since the source is locally free on an integral curve, generic invertibility makes $\theta_p$ injective as a sheaf map. Thus $\operatorname{Gr}^p_F K_*\simeq T[-1]$, giving the first line of (1).

At $s$ use a parameter $t$ and a Deligne frame built from multivalued flat sections. The local differential is $(t\partial_t+R)dt/t$, with $R=-(2\pi i)^{-1}\log M_s$ for the horizontal monodromy convention $M_s=\exp(-2\pi iR)$. For a section $\sum_{m\ge0}b_mt^m dt/t$, every term of positive order is exact: $m+R$ is invertible for $m\ge1$, and its inverse is a finite sum of powers of $R$ divided by powers of $m$, so convergence is preserved. The constant term is taken modulo $\operatorname{im}R$. This identifies restriction to the punctured disc with residue modulo $R$ (up to the Tate normalization); indeed $\operatorname{im}(M_s-1)=\operatorname{im}R$. Equivalently, the quotient complex of $K_*$ by sections vanishing at $D$ is the direct sum of $[\mathcal V(s)\xrightarrow{R_s}\mathcal V(s)]$, the second term with filtration shifted down by one. Here $\mathcal V(s)$ means the **fibre**.

The limiting filtration on that fibre is the Deligne extended filtration in this frame. By [Schmid, §6, Theorem 6.16](https://doi.org/10.1007/BF01389674), the monodromy logarithm has type $(-1,-1)$ on the limit MHS. With the Tate convention $F^a(H(-1))=F^{a-1}H$, the map $N:V_{\lim}\to V_{\lim}(-1)$ is strict. Its complex matrix is $R_s$ up to the comparison scalar/sign. For $Q_s=\operatorname{coker}N$ this gives
$$
\operatorname{Gr}^p_F Q_{s,\mathbf C}
=\operatorname{coker}\bigl(E^p(s)\xrightarrow{\operatorname{res}_s\theta_p}E^{p-1}(s)\bigr)
\simeq T_s/\mathfrak m_sT_s . \tag{3}
$$
Use the residue trivialization $L(s)\simeq\mathbf C$. This is a **cokernel** base change, so no claim about commuting kernels with specialization is necessary. The map of filtered complexes $K_*\to\bigoplus_s (i_s)_*Q_{s,\mathbf C}[-1]$ is zero in degree zero and residue modulo $R_s$ in degree one: $\operatorname{res}_s\nabla v=R_sv(s)$. On $\operatorname{Gr}^p$ its hypercohomology map is precisely
$$
H^0(C,T)\longrightarrow\bigoplus_{s\in D}T_s/\mathfrak m_sT_s,\qquad \sigma\longmapsto(\sigma_s\bmod\mathfrak m_sT_s)_s . \tag{4}
$$
This follows by taking the cokernel in the two-term complex, not by assuming every class has a single global form representative. Naturality of the filtered spectral sequences gives (4) on the graded cohomology. It is onto since $T$ has finite support. Under the stated elementary-divisor condition it is an isomorphism. Hence the induced filtration on the kernel of restriction has zero $p$-graded piece: **injectivity uses no strictness assertion about the global residue map**. Strictness of $N$ is local and is not by itself strictness of the global map.

In fact for this vanishing alone, lift a kernel class in $F^p$ to $\mathbb H^1(F^pK_*)$. Its image in $\mathbb H^1(\operatorname{Gr}^p_FK_*)$ reduces to zero at every boundary point by the filtered residue map. By injectivity of (4) the image vanishes; the long exact sequence for $F^{p+1}\subset F^p$ lifts the class to $F^{p+1}$. This argument only needs computation of the filtration, not degeneration.

## 3. Alternative filtered-complex proof, including equality in (1)

This avoids identifying the local MHS or the Hodge filtration on an intersection complex. Put
$$
K_!=[\mathcal V(-D)\xrightarrow{\nabla}\mathcal V\otimes K_C]\ \subset\ K_*,
$$
with the induced filtration. **Restrict the connection**, rather than tensoring a non-$\mathcal O$-linear differential. The same $m+R$ calculation, now only for $m\ge1$, makes $K_!$ acyclic at every puncture. Thus $j_!V_{\mathbf C}\to K_!$ is a quasi-isomorphism, and inclusion into $K_*$ realizes compact-to-ordinary cohomology.

Here is a verification of the compact-support filtration from ordinary log comparison alone and standard Hodge duality. Pair $K_!(V)$ with $K_*(V^\vee)$ by evaluation and wedge into $K_!(\mathbf C)=[\mathcal O(-D)\to K_C]$. This induces the ordinary Poincaré pairing by restriction to $U$ and extension by zero. The Deligne lattice of the dual is the dual lattice since residues are nilpotent. After passing to graded complexes the two Higgs differentials are negative transposes, with the terms in reverse order and dualized into $K_C$. Serre duality therefore gives
$$
\mathbb H^i(\operatorname{Gr}^{a}_F K_!(V))^\vee
\simeq\mathbb H^{2-i}(\operatorname{Gr}^{1-a}_F K_*(V^\vee)).
$$
Summing dimensions over $a$ gives the compact Betti number in degree $i$ by ordinary $E_1$ degeneration and topological duality. Hence the compact spectral sequence also degenerates. The induced $F^a H_c^i$ annihilates $F^{2-a}H^{2-i}(U,V^\vee)$ because $F^2 K_!(\mathbf C)=0$; the dimensions just calculated give equality with its annihilator. This is exactly the Hodge filtration by MHS Poincaré duality, whose target is $\mathbf Q(-1)$.

On $\operatorname{Gr}^p$ the differential is $\mathcal O_C$-linear, and the inclusion becomes the Higgs complex twisted by $-D$ mapping to the untwisted one. In degree-one hypercohomology it is
$$
H^0(C,T\otimes\mathcal O(-D))\longrightarrow H^0(C,T).
$$
The image is $H^0(C,\mathcal I_DT)$ since all sheaves involved are supported on finitely many points. The compact-to-ordinary map is a morphism of MHS, hence strict, so its graded image **is** the graded parabolic part. This proves (1)–(2), with no assumption about strictness of restriction to an analytic punctured disc. For the fourfold application this proof can replace §2 entirely.

## 4. Odd exterior powers: explicit inverse, multiplicity and sharp criterion

Let $W$ be effective of weight one, with $A=E^1$, $B=E^0$ both of rank $g$, and $\phi:A\to B\otimes L$ generically invertible. For $1\le p\le g$ set $V=\Lambda^{2p-1}W$. Its central map is
$$
\Phi_p:\Lambda^p A\otimes\Lambda^{p-1}B\longrightarrow
\Lambda^{p-1}A\otimes\Lambda^p B\otimes L.
$$
It replaces one $A$-factor at a time by its image under $\phi$, **not** the exterior power of the matrix of $\phi$. Exterior powers of the Deligne lattice have the right nilpotent residue (the derivation induced by the residue), and the exterior filtration extends by subbundles; uniqueness of the lattice and saturation of the filtration give these identifications. Larger odd powers vanish.

Over a local DVR trivialize $L$ and choose independent Smith bases $e_i,f_i$ with $\phi(e_i)=\lambda_i f_i$, $\lambda_i=t^{a_i}$. Group wedge factors by index, in increasing slot order. Empty and doubly occupied slots are inert, since $e_i\wedge f_i$ maps to zero. Fix $d$ double slots and a set $S$ of $2k-1$ single slots, $k=p-d$. The source has $k$ single $e$'s and the target $k-1$. Index basis elements by the subsets occupied by single $e$'s; write $v_I$ for the corresponding wedge. The degree-zero derivation introduces no relative signs in slot order. The block is
$$
D_\lambda v_I=\sum_{i\in I}\lambda_i v_{I-\{i\}}.
$$
For $|I|=k, |J|=k-1$, let $r=|J\setminus I|$, $\lambda_I=\prod_{i\in I}\lambda_i$. Over the fraction field its inverse is
$$
\boxed{(D_\lambda^{-1})_{I J}=\frac{\lambda_J}{\lambda_I}\frac{(-1)^r}{k\binom{k-1}{r}}.} \tag{5}
$$
Indeed $D_\lambda=\operatorname{diag}(\lambda_J^{-1})D_1\operatorname{diag}(\lambda_I)$. For $D_1$ the proposed inverse coefficients $c_r$ give product entry $h c_{h-1}+(k-h)c_h$ at row $J'$ and column $J$, $h=|J\setminus J'|$. This is zero for $h>0$ and $kc_0=1$ for $h=0$. The matrices are square. This proves the central $\mathfrak{sl}_2$ isomorphism directly, including the pole bound.

If $\det\phi$ has only simple zeros, all on $D$, there is at most one nonunit $\lambda_i=t$ at each point. Formula (5) gives $t\Phi_p^{-1}$ integral there, exactly $t\operatorname{coker}\Phi_p=0$. Where $\phi$ is invertible, so is $\Phi_p$. Thus (1) applies simultaneously to every odd exterior power. Moreover
$$
\operatorname{ord}_x\det\Phi_p=M_{g,p}\operatorname{ord}_x\det\phi,\qquad
M_{g,p}=\frac1g\binom gp\binom g{p-1}.
$$
In the diagonal conjugations the exponent of $\lambda_i$ is the number of source basis wedges containing $e_i$ minus the number of target ones containing $e_i$ (double slots cancel). By symmetry these exponents are equal and their sum is the common rank, proving the formula. At one simple zero the new stalk is $(\mathcal O_x/(t))^{M_{g,p}}$. In particular $g=3,p=2$ gives **three** copies, not a cyclic length-three stalk.

**Sharp extension.** Sort $a_1\ge\cdots\ge a_g\ge0$, and let $b=\min(p,g+1-p)$. The largest Smith exponent of $\Phi_p$ is
$$
\sum_{i=1}^b a_i-\sum_{i=g-b+2}^g a_i . \tag{6}
$$
Indeed it is the maximal pole order of an inverse entry. For fixed $k$ the maximum in (5) uses the largest $k$ and smallest $k-1$ indices by valuation, disjoint, with $p-k$ double slots available exactly for $1\le k\le b$. Every coefficient in (5) is nonzero and the maximum is nondecreasing with $k$. For $1<p<g$ the bound $\le1$ is equivalent to all exponents being $0$ or $1$ and the number of ones being $0,1$ or $g$: two ones and a zero already fail at $k=2$. For $p=1,g$ only $a_1\le1$ is needed. In particular a common simple scalar factor $t$ times an invertible matrix works, while merely knowing $t\operatorname{coker}\phi=0$ need not suffice for intermediate odd powers.

## 5. Why effectivity matters if “weight one” is literal

A polarized rational VHS of weight one in the unrestricted sense can have types outside $(1,0),(0,1)$. Take the usual rank-two modular variation on $Y(5)$ and delete one extra ordinary point. Its Higgs map is an isomorphism in the interior and at the original cusps: in the upper half-plane model the Hodge line is generated by $(\tau,1)$, whose derivative modulo the line is $(1,0)d\tau$. In a cusp chart $q=e^{2\pi i\tau/5}$ the two vectors $(1,0),(\tau,1)$ form the Deligne frame and $d\tau=(5/2\pi i)dq/q$. The cusps are conjugate to this local model with unipotent translations. At the extra puncture the log Higgs map has one simple zero. Add constant polarized rational two-planes of types $(3,-2),(-2,3)$ and $(2,-1),(-1,2)$ (use conjugate lines spanned by $v\pm iw$ in a rational basis, choosing the sign of the alternating polarization). The map $E^1\to E^0\otimes L$ is unchanged. But in $\Lambda^3$ the nonzero wedge of types $(3,-2),(-1,2),(0,1)$ has type $(2,1)$ and is killed by the Higgs field. This caveat does not affect any $R^1$ of a smooth projective family.

## 6. All rational Hodge classes on the fourfold

Let $f:X\to C$ be a surjective morphism from a smooth complex projective fourfold, smooth over $U$, and $X_U=f^{-1}U$. Assume unipotent local monodromy on $V=R^3(f_U)_*\mathbf Q$ and the criterion of §1 at $p=2$. No semistability of the omitted fibres or unipotence on other cohomological degrees is needed. The conclusion also follows from [Arapura, Corollary 1.4](https://arxiv.org/pdf/2103.05038#page=7) in its setting; here is a direct transfer.

1. Fix an ample hyperplane class $h$ on $X$ and a rational $(2,2)$ class $\alpha$. On a smooth threefold fibre $Y$, hard Lefschetz gives $h_Y:H^2(Y)(-1)\simeq H^4(Y)$. Thus $\alpha|_Y=h_Y\beta_Y$ for a rational $(1,1)$ class. The inverse commutes with monodromy, so $\beta_Y$ is invariant. By [Deligne, *Théorie de Hodge II*, Th. 4.1.1(ii)](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf#page=39) it lifts to $H^2(X,\mathbf Q)$. Since restriction is a map of polarizable pure Hodge structures, split off its kernel by a rational Hodge complement; this gives a **rational $(1,1)$ lift** $\beta$, hence a rational divisor class by Lefschetz $(1,1)$. No algebraic inverse Lefschetz correspondence is assumed.
2. The difference $\gamma=\alpha-h\beta$ has zero restriction on every smooth fibre over $U$. As $U$ has the homotopy type of a graph, the only Leray columns for local systems are $0,1$. The exact sequence
$$
0\to H^1(U,V)\to H^4(X_U,\mathbf Q)\to H^0(U,R^4(f_U)_*\mathbf Q)\to0
$$
is in MHS, with the first term carrying the VHS cohomology filtration used above ([Arapura, p. 4](https://arxiv.org/pdf/2103.05038#page=4) and pp. 8–9; equivalently apply Hodge-module direct image on the smooth curve, where the local systems shifted by one are perverse). Consequently $\gamma|_{X_U}$ comes from a rational Hodge class in $H^1(U,V)$, zero by §1. There is no Leray splitting assumption here.
3. Take a projective log resolution $\pi:\widetilde X\to X$ of the boundary, unchanged over $X_U$, with reduced SNC boundary $\bigcup_i B_i$. For $b_i:B_i\hookrightarrow\widetilde X$, the sequence
$$
\bigoplus_i H^2(B_i,\mathbf Q)(-1)\xrightarrow{\sum b_{i*}}H^4(\widetilde X,\mathbf Q)\longrightarrow H^4(X_U,\mathbf Q)
$$
is exact at the middle: in [Deligne’s weight spectral sequence, §3.2, (3.2.4.1), Cor. 3.2.13(i)](https://www.numdam.org/articles/10.1007/BF02684692/) the incoming $d_1$ at $(0,4)$ is this Gysin sum and there are no higher differentials. For the individual summands this is also the usual smooth-divisor Gysin map by naturality of the residue sequence. Thus $\pi^*\gamma$ lifts, again by semisimplicity, to rational $(1,1)$ classes on the smooth projective $B_i$ before twisting. Their divisors push to algebraic surfaces on $X$, or to zero if contracted. Since $\pi_*\pi^*\gamma=\gamma$, they supply exactly the remaining class. This handles singular, reducible and multiple original fibres without a naïve purity assertion for a singular divisor.
4. Degrees $0,8$ use the fundamental class and points, degree $2$ uses Lefschetz $(1,1)$, and degree $6$ uses $h^2:H^2(X)(-2)\simeq H^6(X)$. This proves the full rational Hodge conjecture **under the stated fourfold hypotheses**.

In particular the criterion applies to smooth projective fourfold compactifications fibred by abelian threefolds with the weight-one condition, since $R^3=\Lambda^3R^1$ over the smooth locus. In arbitrary relative dimension the odd-power argument removes the $H^1$ term only: algebraicity of even invariant classes and of the necessary boundary classes is a separate question.
