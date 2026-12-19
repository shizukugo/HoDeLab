# Phase VIII · looking for one nonscalar algebraic cycle

**No non-scalar algebraic correspondence was constructed on the specified Picard-one cubic-RM K3 square.** The strongest result on the actual target rules out a geometric construction: on the degree-two surface, no geometrically connected pencil of genus at most four can provide such a correspondence through its generic Jacobian. This is an internally reviewed obstruction, not evidence against the Hodge conjecture.

## From a numerical test to a geometric restriction

For $T=\mathrm{NS}(S)_{\mathbf Q}^\perp$ of rank 21 and real cubic endomorphism field, an actual correspondence $Z$ acting by $u$ is nonscalar exactly when
\[
21(Z^2-2ab-k^2)-(Z\cdot\Delta-a-b-k)^2>0,
\qquad k=Z\cdot(h\boxtimes h)/(h,h).
\]
Here $a,b$ are the two projection degrees extended linearly to cycles. The left side is $49\sum_{i<j}(\sigma_i u-\sigma_j u)^2$. One positive example would give all of the field by rational combinations of the identity, $u$ and $u^2$, and hence all rational Hodge classes on this self-square, not on every power. [Intersection proof and controls](../proofs/viii-intersection.md).

[Closing a generic Jacobian homomorphism](../proofs/viii-pencils.md) produces an actual cycle. A nonscalar would select a multiplicity-one simple factor with generic endomorphism field the cubic. [The genus bound](../proofs/viii-genus-four.md) excludes every such return in genus at most four on the degree-two target. In genus four the conic system fails by permutation monodromy; the cubic system forces a triple fibre. Its rational spectrum still permits the conductor-nine cubic. Only after taking a norm down an **odd-degree multisection** does the impossible mod-two action appear. No rational section or semistability is assumed. The [primitive quartic result](../proofs/viii-quartic-local.md) concerns a different polarization and requires a transverse pencil axis.

A [finite generic orbit](../proofs/viii-orbits.md) for a proposed correspondence gives a common finite quotient, impossible for a nonscalar with **nonnormal** cubic multiplication. For regular normal abelian cover groups, only the conductor-nine cubic and degrees divisible by 36 survive the first test; [degree 36 fails geometrically](../reviews/viii-36-ref.md). A [nonabelian degree-28 profile](../reviews/viii-maps.md) passes numerical and lattice tests but has no proposed finite realization to a smooth base. These results do not rule out arbitrary surfaces with two projections.

## Positive constructions and their missing inputs

- [Real twists](../proofs/viii-twist.md): infinitely many actual nonsimilar partners for the given Hodge structure. The identity Hodge map between two differently polarized partners is not known to be algebraic.
- [Twistor geometry](../reviews/viii-twistor-ref.md): an actual OG10 Kähler path connects to an algebraic CM seed. The ordinary K3 final-segment obstruction does not survive this enlargement. The argument does not transport a signed algebraic class; the proposed bundle must exist and be stable for the actual initial Kähler class.
- [Clifford calculation](../proofs/viii-spin.md): two abelian endomorphism insertions in the canonical Kuga–Satake tensor separate embeddings. A different, simple 24-dimensional abelian target exists. The needed mixed K3–abelian cycle is not supplied by its Hodge representation.
- [Geometric rank-210 cylinders](../proofs/viii-cylinder.md) give both self fields in the two-sided nonsimilar case. An [Albanese-visible matched adjoint](../proofs/viii-mixed.md) gives an actual mixed cycle by ordered triple contraction, including for a directed cyclic configuration. Below the stated full-spin size bound this yields all mixed classes and the split-sextic transfer. No such visible cylinder was constructed for arbitrary marked K3s.
- [Relative descent](../proofs/viii-relative.md) preserves a nonscalar rather than averaging it to a scalar: monodromy must fix the unique positive-index embedding. On a curve an uncountable set of qualifying fibres with actual cycles suffices without a uniform degree bound. A single seed, or countably many dense special fibres, does not.
- [Independent fourfold result](../proofs/viii-rigids.md): on smooth cyclic sextics two auxiliary quotients give actual detection for primitive markings of infinitesimal rank at least 341. The bound is sharp for those tests. The non-Galois triple-map construction has a separate, local rank-one density result with actual Hodge codimension 261. A nonzero pairing need not reconstruct all Hodge directions in higher rank.

## Sources and status

[Buskin](https://arxiv.org/abs/1510.02852) proves algebraicity of rational Hodge **isometries** of K3 second cohomology. Cubic self-isometries here are only $\pm1$. [Varesco, Thm. 0.1](https://arxiv.org/html/2304.02519) uses $\sqrt p$, $p=2,3$, and the specified symplectic-automorphism hypothesis. [Van Geemen](https://arxiv.org/abs/math/0609839), [Schlickewei](https://arxiv.org/abs/0907.2503), and the [actual dihedral cycles](https://doi.org/10.1017/fms.2024.146) separate representation-theoretic results from algebraicity in special families. [Bayer-Fluckiger–van Geemen–Schütt](https://arxiv.org/abs/2401.04072) supplies target periods, not nonscalar algebraic endomorphisms. The [withdrawal audit](../reviews/viii-sign.md) compares all three official notices to the original proofs and [Lekili–Sheridan](https://arxiv.org/abs/2610.30976). None of the withdrawn conclusions is used. The cited rStation material is unreviewed comparison material, not an external certificate. No claim of priority or Lean certification.

## Next substantive target

Construct an actual two-projection surface outside the excluded finite quotients and evaluate its intersection profile. On the pencil route, construct a curve family of genus **at least five** and exhibit its selected simple factor and nonzero relative differential trace *on the specified surface*. A higher-genus pencil, a CM seed, or a spin target alone does not meet the requirement. There is no known terminating search in this record. [Recovery checkpoint](../checkpoints/147-pencil-frontier.md).

**中文。** 二次极化、皮卡数一且全实三次实乘的 K3 曲面上，亏格至多四的曲线铅笔都不能通过一般纤维雅可比簇的对应给出非标量作用；这包括无有理截面的情形。某些辅助对应确实能提取所需的三次域作用，但还没有在任意目标曲面上构造出其几何输入。没有证明或否定该自积的有理 Hodge 猜想，更没有解决一般猜想。
