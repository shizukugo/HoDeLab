# M106 · Independent audits, unrestricted tensor slot and a symmetry obstruction

SurfaceDefect and LiftAlternative, separately on [the ramified quotient](../proofs/vi-spare-line.md). Both use effective weight one. Their stronger geometric half-twist prediction is treated by a different direct construction in M107.

**M106 checks out.** It removes the realization hypothesis from M104, including for arbitrary products of distinct CM and non-CM fourfolds over the fixed biquadratic field.

- The seven-point eigendifferentials have dimensions $4,1$. Their products give exactly $x^j(dx)^2/\prod(x-b_i)$, $0\le j\le3$, so the marked period map contains a ball-open. Scaling the spare line corrects the Hermitian discriminant, and rational unitary density gives a rational Hodge isometry, not merely a complex identification.
- Both reflection signs are necessary and correct. The character sums vanish, the reciprocal rotation fixes the tensor, and the two geometric minus signs leave ordinary flip.
- The quotient fields and valuations are correct. The two Jacobian orders are $4-6=-2$ and $2-3=-1$. The residual quadratic extensions exclude cancellation. The resulting bound $m(1+\epsilon)\ge7m/6+5j/6+5k/2$ contradicts pseudoeffectivity as claimed. [BDPP](https://arxiv.org/pdf/math/0405285#page=2) applies on the smooth resolution.
- The graph-transfer boundary correction is legitimate in codimension two. The equal-$F$ determinant summand embeds in (1), so M104's representation and integral tensor-generation arguments apply unchanged.

Minor clarification: require **effective** weight-one Hodge structures, of types $(1,0),(0,1)$.

**Stronger result: the signature restriction on $U$ can be removed entirely.** Realize any effective weight-one $K$-structure $U$ inside a curve with a faithful order-six automorphism as follows. Choose an isogenous abelian model stable under $\mathcal O_K$, take its product with an auxiliary elliptic curve, and let the automorphism act by $\xi^4$ on the first factor and $-1$ on the second. A general complete intersection of sufficiently ample hyperplanes pulled back from the finite quotient is invariant, smooth by Bertini and connected by ampleness. Weak Lefschetz injects the desired $H^1$. Its cyclic quotient is now an arbitrary curve $Z_0$, with Kummer presentation $t^6=h$ over $\mathbf C(Z_0)$.

The entire quotient computation persists: the first intermediate field is $\mathbf C(Z_0)(x,x',w)$, still uniruled; the second is dominated by $T$ times a curve obtained adjoining $\sqrt[3]h$. Nothing requires $Z_0$ rational.

**Consequent geometric half-twist theorem.** Set
$$
P=(\wedge_K^2V\otimes_K L)(1).
$$
This is effective weight one of signature $(3,3)$. Taking $U=P^\vee_K(-1)$ algebraizes its identity coevaluation. Thus the abelian sixfold realizing $P$ admits an algebraic split correspondence into $H^3(A_V\times E_K)(1)$, with image exactly the indicated half-twist. The retraction follows by polarized transpose and inversion on $H^1$. In particular its arbitrary powers can be adjoined to M104's products while preserving full rational HC.

**M106 passes, and its third factor can be completely unrestricted.** This yields a new algebraic half-twist correspondence and removes M104’s realization hypothesis. The complementary cubic triple still encounters a stronger finite-group obstruction.

### 1. Audit

The seven-point holomorphic forms and their products give the stated signature and full four-ball period image. Both reflection signs are correct. The two exceptional valuations have canonical orders $-2,-1$; their inequalities give exactly
$$
b_1+b_2+2j+6k\ge \tfrac76m+\tfrac56j+\tfrac52k.
$$
The noncancellation argument works, as does the pluricanonical pseudoeffectivity contradiction. The reciprocal quotient and transfer modulo boundary-supported Hodge classes are valid. M104’s determinant tensors therefore need no cyclic-realization assumption. I found no further defect in its fixed-field argument.

One minor clarification: explicitly require effective weight-one structures, i.e. types $(1,0),(0,1)$.

### 2. Stronger theorem: arbitrary $U$

In M106 replace the hypothesis on $U$ by **any polarizable effective weight-one $K$-Hodge structure, of any dimension and signature**.

The third cyclic curve need not have rational quotient. Realize $U=H^1(A)$ up to isogeny, with an order-three automorphism $\rho$ acting by $\xi^4$ at $\sigma$. Such a stable lattice exists by summing translates. Take a smooth connected invariant curve $C'\subset A$ obtained by pulling back general sufficiently ample complete intersections from $A/\rho$. They avoid its finite fixed locus in dimension at least two; Bertini and weak Lefschetz give smoothness, connectedness and injectivity on $H^1$. For dimension one take $C'=A$.

Over $B=C'/\langle\rho\rangle$, write its Kummer equation $y^3=h$. Multiplying $y$ by a rational function on $B$, make $h$ nonsquare without changing its noncube class. Then $C_0:t^6=h$ is connected and covers $C'$ by $y=t^2$, yielding exactly the required character-4 summand.

M106 §2 remains unchanged over $\mathbf C(B)$. The first intermediate quotient is now birational to $B\times\mathbf P^3$, still uniruled. The other is dominated by $B'\times T$, where $B'$ adjoins $\sqrt[3]h$ and **the same uniruled threefold $T$** occurs. Everything else in the proof applies verbatim.

### 3. New consequence: an algebraic half twist

Set
$$
A_0=\bigwedge_K^2V\otimes_K L,\qquad H=A_0(1).
$$
Since $V$ has signature $(3,1)$, $H$ is effective weight one of signature $(3,3)$, hence realized by an abelian sixfold. Apply the strengthened theorem to
$$
U=H_K^\vee(-1).
$$
The identity of $H$ is exactly a Hodge tensor in $A_0\otimes_K U$. Therefore the canonical half-twist identification is algebraic, including its inverse via polarized adjoint and inversion on the image.

In particular $\det_K V\otimes_K L^{\otimes2}$ is algebraic: it is a direct summand of $A_0^{\otimes2}$, whose Hodge tensors reduce to divisors on the half-twist sixfold. This also proves HC on all products of powers of pairwise nonisogenous $K$-simple $(3,1)$ fourfolds with $\operatorname{End}_{K,\mathrm{HS}}=K$, their half twists and the CM elliptic curve: the independent derived $\mathrm{SL}_4$ factors leave just pairings and these determinant corrections, as in M104.

### 4. Why a larger finite symmetry cannot isolate the cubic exception

There is a representation-theoretic obstruction stronger than the absence of interchangeable slots.

Let $B_1,B_2,B_3$ be the complementary nonisogenous CM threefolds. On any product of abelian varieties a finite group of Hodge automorphisms acts on each $B_i$-isotypic multiplicity space by matrices over $E=KF_0$. Each group element has trace both in $E$ and in a cyclotomic field. But
$$
E\cap\mathbf Q^{\rm ab}=K.
$$
Consequently the complex multiplicity representations at the three embeddings over a fixed $K$-place are isomorphic: their characters coincide.

Thus on the four-slot tensor with one factor from each $B_i$ and one elliptic factor, **every finite-group-algebra projector has identical ranks at every choice of the three embedding labels**, holding the $K$-places fixed. The same argument applies to factorwise and permutation actions on products of curves: in the direct sum over slot assignments, only fixed assignments contribute to a character trace.

In particular any such rational projector detecting the common-label residual tensor also detects the distinct-label tensor having all four factors holomorphic, by choosing the conjugate $K$-place and each threefold’s distinguished label. Its image therefore has nonzero $H^{4,0}$. It cannot be supported in codimension one or obtained wholesale from uniruled intermediate quotients.

This rules out the entire finite-group-projector version of the proposed extension, including arbitrary multiplicities and product isogenies. Separability projectors over $E$ evade the character argument, but then the geometric support—not the algebraicity of the projector—is still missing.
