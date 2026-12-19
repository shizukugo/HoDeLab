# IX.111 · Realizing every cubic CM boundary, and finiteness of the boundaries that can detect

## 1. Result

Consider a smooth genus-two curve $C$, a non-Weierstrass point $U$, and distinct points $Q,R$ with
\[
                       3U\sim 2Q+R,\qquad U\notin\{Q,R\}.
\]
Use the open set where $P=\iota U,Q,R$ have distinct hyperelliptic images and none is Weierstrass; $\iota$ denotes the hyperelliptic involution. Let $h$ have divisor $2Q+R-3U$ and let $X$ be the normalization of $z^3=h$. This is the smooth reduction curve at the triple line of the ordinary marked cubic of [IX.108](ix-short-arc.md). The quotient curve and the ordered marks, not a choice of scaling of $h$, are the parameters. Let $D$ denote the four-dimensional Prym with its induced polarization and deck action by $K=\mathbf Q(\zeta_3)$.

* In this four-dimensional marked family the polarized Prym period map to the signature $(2,2)$ unitary domain, locally with marking, is everywhere a local isomorphism.
* For **each** totally real cubic $E$, normal or not, analytically densely in this family one has a $K$-equivariant isogeny
\[
                    D\sim A_{EK}\times D_0
\]
where $A_{EK}$ is simple with mixed CM type and endomorphism field $EK$, and $D_0$ is an equianharmonic elliptic curve. Any choice of the single exceptional real place and either orientation of the mixed type may be prescribed. These marked centres occur on degree-two Picard-one K3 surfaces with the required ordinary cubic pencils.
* In contrast, up to isomorphism of marked curves, only **finitely many** centres can occur in a detecting Picard-one pencil on this stratum, even allowing all fields and varying the K3. They are defined over $\overline{\mathbf Q}$. The same finiteness holds without imposing ordinariness at $Q$ if the proper profile, the three marks on the smooth line and the stated stable-cover/selected-threefold conclusion of [IX.102a](../reviews/ix-six-nonplane-ref.md) hold on the stratum.

This realizes the *unmarked CM splitting of the Prym*, not the further positions of the differential of the two-form or of the elliptic quotient, and not an endomorphism of the generic Jacobian. Neither density nor the finiteness argument claims that even one centre detects.

## 2. Differential of the period map

Work locally with level or Teichmüller markings. First forget $U$ and deform the two-pointed curve $(C,Q,R)$ with its triple cover. Taking the cube root of $\mathcal O(2Q+R)$ in degree one is étale with discrete choices, and the branch weights are fixed. This gives the five-dimensional tangent space $H^1(T_C(-Q-R))$. At our point the chosen root is $\mathcal O(U)$. The primitive cotangent multiplication for the period map is
\[
 H^0(K_C+U)\otimes H^0(K_C+Q+R-U)
       \longrightarrow H^0(2K_C+Q+R).                              \tag{1}
\]
Indeed the two eigenforms are $z^{-1}\alpha$ with $\alpha\in H^0(K_C+U)$ and $z\beta$ with $\beta\in H^0(K_C+Q+R-U)$. This follows by taking orders at the two ramification points and the unbranched pole. Their products descend literally to $\alpha\beta$. For the infinitesimal period formula one contracts the deformation cocycle with the first form and pairs by Serre duality with the second. This is the pairing with their product, times the covering degree downstairs. To see that the downstairs pairing is the pointed one, the invariant vector fields upstairs at a branch point in the chart $y=v^3$ descend to multiples of $y\partial_y$, and invariant quadratic differentials descend with at most simple poles. The pairing also follows using deformation representatives supported away from the marks, by duality against the meromorphic quadratic differentials. Only opposite characters pair. The target domain has cotangent the tensor of the two two-dimensional spaces, by the polarization identifying the other Hodge plane with the annihilator of the first.

The first pencil has fixed point $U$ and moving part $K_C$. The second, of class $K_C+2U-Q$, is base point free: otherwise $2U\sim Q+V$ for a point $V$, impossible since $U$ is not Weierstrass and $Q\ne U$. The canonical evaluation sequence therefore gives zero kernel in (1), since $H^0(2U-Q)=0$. Its image is the hyperplane of quadratics vanishing at $U$, by dimension. The tangent kernel is exactly the Schiffer direction represented at $U$ by $r^{-1}\partial_r$ in a local coordinate $r$, by the residue pairing.

We check **transversality**, essential because a base point has just appeared. Restore the point $U$ and impose $\mathcal O(2Q+R-3U)=1$. Its differential to $H^1(\mathcal O_C)$ in the $U$ motion is a nonzero multiple of evaluation on $H^0(K_C)$ at $U$. Lift the Schiffer direction by doing the coordinate gluing on a punctured disk about $U$ and keeping the mark fixed in the inside disk. Choose $r$ so that $h=r^{-3}$. The obstruction to lifting the trivialization by $h$ is represented, up to sign, by
\[
                     r^{-1}\partial_r\log h=-3r^{-2}.
\]
Indeed compare the unchanged meromorphic function on the outside to $r^{-3}$ inside across the first-order gluing, dividing their difference by the original function. The residue pairing now gives the derivative of the coefficient of a holomorphic form. This is independent of evaluation because the canonical map is unramified at $U$ (equivalently $H^0(K_C-2U)=0$). Thus the constraint is smooth of codimension two in the six-dimensional three-pointed space; forgetting $U$ is immersive and its image misses the Prym kernel on tangent spaces except at zero. This proves the assertion by the inverse function theorem.

The marked open is nonempty. For example take $C:w^2=(y^3+1)^2+y^2(y-1)$, $Q,R$ on $w=y^3+1$ at $0,1$, and $U$ the pole of $w-(y^3+1)$ at infinity. The sextic is squarefree (modulo 3 it is $y^6-y^2+1$ with derivative $y$), with two unramified infinities. The normalization of the cover is connected by the branch weights.

## 3. Actual polarized rational splittings in every period chart

The polarized rational space with its deck action is a four-dimensional Hermitian space over $K$. Here one recovers its Hermitian form by writing the alternating form as the trace of the Hermitian form times a fixed purely imaginary element of $K$, using trace duality and deck invariance. Fix the sign convention at a complex place. The signatures are $(2,2)$, and the possible Hodge structures are parametrized by the positive two-planes there, the conjugate-place filtration being determined by orthogonality and conjugation.

Pick a nonisotropic $K$-line of the desired sign for the elliptic factor, possible by density. Its perpendicular $W$ has signature $(2,1)$ or $(1,2)$. On the $K$-space $EK$ take
\[
                H(x,y)=\operatorname{Tr}_{EK/K}(a x\bar y),\qquad a\in E^\times,
\]
with precisely the desired signs by weak approximation. This form and the form on $W$ are isometric after a **positive rational rescaling of the trace form**. In fact each splits a Hermitian hyperbolic plane: its underlying rational quadratic form is indefinite of dimension six and has a nonzero rational zero by Meyer's theorem. A partner with pairing one can be made isotropic by subtracting half its norm times the first vector. The remaining lines have rational coefficients of equal sign, so multiplying the trace form by their positive ratio matches the lines without changing the isometry class of the hyperbolic plane. This avoids an integral embedding or an unverified local determinant condition.

Use the positive coordinate directions of the trace form and the prescribed elliptic line if positive for the Hodge plane. It gives a compatible polarized rational Hodge structure on the *same lattice*, since the original integral alternating form has not changed. On the ternary block the coordinate prescription gives the mixed CM type. To see simplicity, in a splitting field a rational Hodge endomorphism can have an entry between two embeddings only if every simultaneous Galois conjugate of the pair has equal Hodge type. A three-cycle on the real embeddings and independent conjugation of $K$ rule out every off-diagonal pair: a mixed sign vector of length three has neither a nontrivial cyclic period nor a shift equal to its negative. The diagonal algebra descends to $EK$. Semisimplicity and the isogeny theorem for complex abelian varieties in weight one give the asserted simple threefold and elliptic product.

The unitary group of the original rational Hermitian form has rational elements dense in the real group. The Cayley transform of skew-adjoint matrices gives density near the identity, and $U(2,2)$ is connected. Acting by these rational isometries preserves the rational splitting type and gives a dense set of periods, since the real group acts transitively. By §2 each marked open therefore contains such centres. This does not require a dense orbit of *integral* isometries.

## 4. Realization on actual Picard-one surfaces

Use the canonical double cover of the line for $C$ and its binary sextic $F_0$. The divisor $3P+2Q+R$ belongs to $|3K_C|$ since $P+U\sim K_C$. It is not hyperelliptically invariant. Thus a section with this divisor can be written $w-A_0$ with $A_0$ a binary cubic, by the double-cover decomposition. Extend $F_0$ to a very general plane sextic $F$. The resulting double plane has Picard number one: use [IX.102a §8](../reviews/ix-six-nonplane-ref.md) on the affine subfamily varying the sextic by $x^5$ times arbitrary plane linear forms. Its leading binary sextic in the chart $x=1$ is the fixed squarefree restriction. That argument gives irreducible primitive monodromy, hence very general Picard rank one. The polarization is primitive by its square.

Extend $A_0$ by $xA_1+x^2 A_2+x^3 A_3$. Match the first transverse coefficient of $w$ along the line to two jets at $P$ and one at $Q$ by the binary quadratic $A_1$, and its second coefficient at $P$ by the binary linear $A_2$. These use unramified sheets. The remaining value of $A_2$ at $Q$ makes the double ordinary for all but one choice, since the pure along-line quadratic coefficient there is nonzero. The multiplicities are exact by the restrictions. This is the profile of [IX.102a](../reviews/ix-six-nonplane-ref.md); the pencil with $x^3$ has the advertised smooth reduction after cubic base change. Thus these are not merely abstract polarized vector spaces.

## 5. Finiteness of extendible centres

Use the finite algebraic stratification of the pencil parameters in [IX.102](ix-six-nonplane.md), separating the ordered proper marks. On a connected smooth stratum the punctured-sphere monodromy representation up to base identification is locally constant. In particular the numerical representation test of IX.102 is constant. Refine to irreducible smooth locally closed pieces, allowing finite covers for ordering. All parameters and the algebraic stratification can be taken over $\overline{\mathbf Q}$: one may stratify by the resolved family, smooth locus and puncture configurations, using the open of distinct punctures finite étale over each piece and noetherian induction on the complement. The smooth proper family over the punctured bases gives the required local identifications. No Hodge locus needs to be cut out in this stratification.

Take a piece containing a detecting Picard-one point. In a connected marked analytic chart, Picard-one points are comeagre and dense: each extra rational divisor condition is closed analytic and has empty interior by continuation to the given point along the piece. At every such point the same representation test gives detection. By IX.102a the Prym is then CM. With a fixed marking, polarized CM Hodge structures of this form constitute a **countable** set: there are countably many fields and rational embeddings and finitely many CM types on the simple block and elliptic line. The marked Prym map must be constant on the chart. Otherwise each fibre over that countable set is nowhere dense, contradicting Baire. Section 2 now forces the marked centre itself to be locally constant, hence constant in coarse moduli on the piece. Its value is algebraic by evaluation at a closed algebraic point of that piece, whether or not that point is Picard one. Finitely many pieces prove finiteness.

In particular an open chart with the finitely many possible detecting centres removed still contains the full range of prescribed cubic CM splittings of §3, realized on actual K3 pencils by §4. These give failures of sufficiency of the splitting for every cubic field. The argument does not enumerate the finite set and does not rule out that it is empty.
