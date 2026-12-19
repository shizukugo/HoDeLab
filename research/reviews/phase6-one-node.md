# M90 · One ordinary tangency suffices for the generic argument

Second independent audit by LinearUpper, with an elementary proof of generic smoothness. It avoids any generation theorem for the generic assertion; the use of Di Gennaro–Franco in the persistent rational case is retained. The alternative perverse calculation is not a premise.

**Verdict: LinearLower §§2–5 establish generic projective smoothness of the quartic and the actual reduced-germ exhaustion claimed for M78.** I found no fatal obstruction. In fact the decisive generic smoothness argument does not require Di Gennaro–Franco, global invariant cycles, or irreducibility of monodromy: **one ordinary tangency suffices.** There is also an independent Radon-transform justification of the stronger monodromy assertion needed for §5.

## 1. The logarithmic continuation is valid

Work in affine equation coordinates, with a fixed flat complex primitive $b\in F^1$. Compression implies the $F^1$-locus is smooth with tangent $(I_b)_d$, exactly as claimed. The self-dual Koszul argument in M77 applies to the apolar algebra of **any** such compressed functional, without a rationality or reality assumption.

The first three steps give
$$
P_1\in(I_b)_{d-1},\qquad P_2=T(P_1,P_1),
$$
and
$$
M_3^{(0)}(R)
=2L_2(P_1P_2R)-L_3(P_1^3R)
=-\tfrac14dQ_{P_1}(R)
$$
on $R\in (I_b)_{d-1}$. Consequently the projective singularity gives the unique $P_3$.

A slightly cleaner verification of the subsequent logarithmic step avoids writing a logarithm at all. Set
$$
\mathcal P=G+\sum_{i=1}^{k-1}w^iP_i,\qquad R\in A_{k-4}.
$$
The quantity
$$
\sum_{i=1}^{k-1}iM_{k-i}(P_iR)
=[w^{k-1}]\int_b\operatorname{Res}
\frac{\mathcal P_w R\Omega}{\mathcal P}
$$
vanishes identically on the chosen open. Differentiate using
$$
\partial_v\frac{\mathcal P_w}{\mathcal P}
=\partial_w\frac{\dot{\mathcal P}}{\mathcal P}.
$$
Taking coefficients *before* residues, the result is
$$
0=k\left(M_k^{(0)}(vR)
+\sum_{i=1}^{k-1}M_{k-i}(\dot P_iR)\right)
=kM_k^{(0)}(vR).
$$
Every term is homogeneous of the correct degree, and a locally fixed tube computes the Gauss–Manin derivative. The identity uses actual holomorphic choices over the marked branch, not a pointwise choice of a jet.

Generation in degree $d-1$ gives
$$
(I_b)_dA_{k-4}=(I_b)_{d-4+k};
$$
the socle degree is $2d-4$, so the unique correcting coefficient is $P_k\in A_{d-k}$. For $k>d$ the test degree exceeds the socle, giving automatic vanishing. No infinite selection of shrinking opens is required; the polynomial has already terminated. Taylor convergence for the graph hyperplanes then follows from the ordinary holomorphic period functions.

**The persistence assumption is essential.** This argument does not integrate isolated singular directions at an individual marking.

## 2. Independent proof of generic smoothness using one nodal meridian

Here is the stronger replacement for LinearLower §3.

Suppose the projectivized critical incidence dominates an open of the compressed total incidence. A smooth submersion point of a dominating reduced component gives the required holomorphic choice. Choose the starting $b$ in this open such that
$$
(b,\delta)\ne0
\quad\text{for every nonzero rational primitive }\delta.
$$
Indeed at a fixed $G$ the fiber contains an open of $F^1_{\rm prim}$, and no proper rational hyperplane contains $F^1_{\rm prim}$, since $F^1+\overline{F^1}=H^2_{\rm prim,\mathbf C}$. Countably many proper linear subspaces cannot cover this open.

Section 1 produces $Y=V(\mathcal P)\subset\mathbf P^4$. Its smooth hyperplane section excludes reducibility, nonreducedness, and positive-dimensional singular locus. It is not a cone: a vertex vector $(a,\tau)$ would give
$$
\sum_i a_iG_i+\tau P_1=0,
$$
impossible by smoothness and $P_1\notin J_{d-1}$.

**The dual is necessarily a hypersurface.** The Gauss map on $Y_{\rm sm}$ is given by the partials of degree $d-1>0$. If a general fiber were positive-dimensional, its projective closure would meet $\operatorname{Sing}Y$: otherwise the ample line bundle $\mathcal O_Y(d-1)$ would be trivial on a positive-dimensional complete fiber. Every point of that closure lies in the corresponding tangent hyperplane. Since the singular locus is finite, irreducibility of the dual would force all tangent hyperplanes to contain one fixed singular point. Its polar derivative would vanish on $Y$, hence identically by degree, making $Y$ a cone.

The Gauss map is therefore generically finite, generically of full rank in characteristic zero. A general tangent hyperplane avoids the finitely many singular points of $Y$, and has precisely one ordinary node:

* Full Gauss rank is nondegeneracy of the second fundamental form, giving the node.
* At a smooth general point $H$ of the dual, the tangent space to the dual is the annihilator of its contact point. Two distinct contact points would give different annihilators. Thus the contact is unique.

These arguments require neither smoothness of the entire dual nor an assertion about the other components of the discriminant.

Now analytically continue the graph $F^1$-condition on the universal cover of the smooth hyperplane locus. At a transverse disc through the ordinary tangency, let $\delta_t$ be the vanishing sphere. It is rational primitive and **not** in $F^1$ on a nearby smooth fiber. Indeed choose a degree-$(d-4)$ numerator nonzero at the node; its holomorphic surface residue has vanishing-sphere period with nonzero leading term proportional to $t^{1/2}$, by the local Morse normal form.

Transport $b$ to this fiber. Both $b_t$ and its meridian return are in $F^1$, so Picard–Lefschetz gives
$$
\pm(b_t,\delta_t)\delta_t\in F^1.
$$
But the pairing is nonzero by the original choice of $b$, whereas $\delta_t\notin F^1$. Contradiction.

This proves generic projective smoothness directly. In fact, on **any** compressed flat branch whose marking is orthogonal to no integral primitive square-$(-2)$ root, the singular directions cannot persist dominantly.

## 3. Di Gennaro–Franco and an independent check of the full monodromy assertion

I checked both [the published Theorem 3.1](https://www.numdam.org/article/ASENS_2009_4_42_3_517_0.pdf#page=7) and [the proof and Corollary 3.7](https://arxiv.org/html/0803.1627v2#S3). The hypotheses are an irreducible, reduced, nondegenerate projective variety of dimension $m+1\ge1$ with isolated singularities and a general hyperplane section. They apply here with $m=2$. No globally smooth dual or smooth ambient threefold is required. Their Proposition 3.4 addresses precisely the additional discriminant hyperplanes associated with singular points.

Their theorem supplies generation of the moving part by standard tangency cycles. Complex absolute irreducibility follows from nondegeneracy and Picard–Lefschetz: a nonzero invariant complex subspace pairs with some standard cycle, hence contains it and its generating orbit.

There is also an independent proof avoiding the local Milnor-neighborhood arguments of Proposition 3.4. Use [Beilinson §2, quoting Brylinski Theorem 3.1](https://arxiv.org/pdf/1011.2446#page=2): projective Radon transformation is a $t$-exact equivalence modulo smooth perverse sheaves.

For $K=i_*IC_Y$ on $\mathbf P^4$, a nonconstant simple perverse sheaf, its transform is $Rq_*p^*K[3]$. Over the hyperplanes transverse to $Y_{\rm sm}$ avoiding $\operatorname{Sing}Y$, this restricts to the smooth-family direct image of $\mathbf Q[6]$. Thus perverse degree zero restricts to $R^2q_*\mathbf Q[4]$. The decomposition theorem and the quotient equivalence give at most one nonconstant simple constituent on this open, of multiplicity one. The nodal meridian above guarantees that such a constituent exists. All other summands are constant. Consequently the entire moving representation is rationally irreducible; the nonzero ordinary vanishing cycle generates it, and the preceding reflection argument gives absolute irreducibility.

For the **rational persistent** case of §5 one can dispense with absolute irreducibility: every transported standard vanishing cycle pairs trivially with $b$ by the very same local holomorphic period calculation. Generation then gives invariance.

## 4. The M78 reduced germ really is exhausted

The real-selection step works on the full holomorphic $F^1$ incidence. The flat-vector projection is a submersion by compression. In its local coordinates the real incidence is a product of a real form with unconstrained complex coordinates, hence a uniqueness set. The bad critical incidence has closed analytic image by projective properness, so its complement is dense also on the real incidence. Rational choices, bounded-witness avoidance and the very general rank-one choice can be imposed in the order of M78.

For the vertex degeneration put $m=2r$. The combinatorial estimate is valid even in the smallest case $m=2,d=6$. Since each quadratic is paired with a factor of degree at least four,
$$
h_2\le m/2,\qquad h_3\le m-2h_2,\qquad
mh_2+h_3\le m^2/2.
$$
Thus at least $m$ dimensions remain in degree three. Disjoint mixed quadratic monomials have independent linear multiples, and there are enough additional mixed cubics to achieve the full required rank while vanishing on every coordinate point. At this special degree-three system,
$$
dQ_{\sum y_iP_i}\equiv0\bmod (J_0)_3
\quad\Longrightarrow\quad dQ_{P_i}=0\quad\forall i.
$$
A projectively smooth quartic forces all $P_i=0$. Properness of the projectivized bad-velocity incidence on the constant-rank parameter open transports emptiness to a general regular vertex system. No smoothness of the special degenerate presentation is assumed.

M79’s uniform normal-cubic calculation is sufficient. Indeed for its residual equations $g$ in adapted coordinates $(z,w)$, one has $g\in(w)^3$. At the selected point the vector of cubic terms has no common projective zero. Compactness of the unit sphere and continuity even give, after shrinking,
$$
\|g(z,w)\|\ge c\|w\|^3
$$
for some $c>0$. Hence the zero set is exactly $w=0$, including all nonlinear arcs.

The resulting conclusion is
$$
\boxed{
(\text{marked Hodge germ})_{\rm red}=Z,\qquad
C=R+2r(d^2-4)
=S_d^*-j_d-2d^2-2-8r .
}
$$
This is genuinely the ambient reduced germ, not just the split presentation locus. It does not assert reducedness of the period equations or smoothness for every individual compressed marking.

## 5. Exceptional rational persistence: simplify the specialization

The asserted divisor construction is valid, with a useful way to retain all scheme multiplicities.

For a resolution $\widetilde Y\to Y$ unchanged over $Y_{\rm sm}$, the resolved universal hyperplane incidence is a projective bundle over $\widetilde Y$. Its extra degree-two generator is pulled back from the dual projective space and restricts trivially to a smooth fixed fiber. Global invariant cycles therefore supply the lift from $H^2(\widetilde Y)$ itself. Hodge splitting and Lefschetz $(1,1)$ give a rational divisor class restricting to $b$.

On the family $T$ cut out by the selected $M_j$ inside $X_\epsilon$, work on the open $U$ where $[x:\epsilon l(y)]$ maps into $Y_{\rm sm}$. The family is flat near zero by expected complete-intersection dimension at zero. Pull the line bundle back to $U$, cap its first Chern class with $[U]$, then extend the resulting Chow class to $T$ by localization and push to the smooth total hypersurface family. This avoids resolving a possibly nonreduced graph and inadvertently dropping multiplicities.

Refined specialization agrees off the central vertex with the M75 transfer of the restricted divisor. The omitted central locus has dimension $r-1<n=r+1$, hence contributes no $n$-cycle. The central class is consequently exactly $Lb$, and the nearby classes are its flat continuation.

**Bottom line:** the generic exhaustion theorem survives independent scrutiny, even without invoking singular-variety monodromy generation. The stronger generation result is applicable and independently recoverable by Radon transformation, and supplies the exceptional rational extension assertion.
