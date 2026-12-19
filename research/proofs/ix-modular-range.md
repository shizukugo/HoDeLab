# IX.135 · Reaching the first determinant on modular cuts: the integral theorem strictly below rank

Choose the level in [IX.134](ix-modular-cuts.md) to act trivially on the integral coefficient lattice modulo two. Fix the base and any even $N\ge8$. Set
\[
         m=N-2,\quad g=g(B),\quad u=m+2g,\quad d=2u.
\]
Take the two ample cuts sufficiently positive that the vanishing lattice has at least $d+5$ positive and negative directions. Then for **all $k<d$** the integral Hodge conjecture holds on $X^k$. More generally any integral Hodge component on any power with fewer than $d$ degree-two positions is algebraic. Thus the first new rational invariant in the cubic sector, the orthogonal determinant, is the first slot count not covered by this integral result. No maximal-order or local-freeness hypothesis is used.

This uses the residual argument of [IX.133a §§3–4](../reviews/ix-isotropic-testing-ref.md). The needed change in passing to the ambient fourfold is that its integral cohomology lattice in degree two has no supplied unimodular self-pairing. We construct integral functionals on it with the correct restrictions, and verify the residual selection directly.

## 1. The parabolic lattice

Use the notation of IX.134 §§3–4. Write $P$ for the image of integral compactly supported degree-one cohomology of the punctured base with coefficients $V_{\mathbf Z}\otimes\chi$ in ordinary degree one. There are no old punctures. This is the integral cocycle group with meridian values even, modulo coboundaries. After normalizing the first meridian value to zero, the $m$ other free values divided by two and the $2g$ handle values identify $P$ with $V_{\mathbf Z}^u$. Indeed the last meridian is forced and even by triviality of every transport modulo two. This gives a free lattice with no torsion. We claim $W_{\mathbf Z}\simeq P$.

The restriction from $W_{\mathbf Z}$ has integral fibre-zero edge, with even meridians as in IX.134 §4(i), and is injective by rational Leray and torsion-freeness. For surjectivity represent a class by relative degree-one cohomology on the base with the puncture disks excised, relative to its boundary. This lifts to relative degree two of the total bundle on that compact surface with boundary, by the relative Leray filtration: the term $(1,1)$ has no possible incoming or outgoing differential and is the quotient of filtration one by filtration two. Extension by zero gives an integral class vanishing in the branch neighborhoods and on smooth fibres, hence rationally in the sum of the base and $W$ as in IX.134. Subtract the integer section value times the base class. The resulting class is in $W_{\mathbf Z}$ with precisely the requested restriction. This proves the identification. The form $Q$ on $P$ is integral by the compactly supported cup product.

## 2. An integral map from the parabolic lattice to the ambient dual

For every $t\in P$, the rational functional $Q(t,-)$ extended by zero on divisors is integral on $M_2$. Here one must allow arbitrary integral classes on the fourfold, not just the parabolic ones. We supply the global replacement of the constant-torus calculation in IX.134 §4(ii).

On the smooth open the torus bundle is the real local system of the first homology lattice $\Gamma$ tensored with $\mathbf R$ modulo $\Gamma$, using the zero section. Let $E_0$ be the invariant integral alternating form on $\Gamma$ supplied by the smooth-fibre restriction of the test class. Choose a quadratic refinement $q$ of $E_0$ modulo two; it exists by choosing a basis and taking the sum of the upper off-diagonal coefficients times the corresponding quadratic monomials. It is invariant because the transport is the identity modulo two. On the real vector cover of each torus use the factors of automorphy
\[
        (x,z)\mapsto (x+a,\,(-1)^{q(a)}\exp(\pi i E_0(a,x))z),
                              \quad a\in\Gamma .
\]
These satisfy the lattice law by the polar identity and commute with the transition maps in flat coordinates. They give a topological line bundle on the entire open family. Its first class on the fibre is $E_0$ up to the universal sign (use its dual if necessary): the invariant connection has form $-\pi i E_0(x,dx)$ in these coordinates and curvature the constant form $-2\pi i E_0$. In particular the class is purely vertical in the flat splitting over the reals. Under multiplication by two on the torus its de Rham class is multiplied by four, so the rational mixed component vanishes, since that component has eigenvalue two.

Subtract this integral lift. The remaining open class lies on the integral fibre-zero edge. Its cup contraction with a relative lift of $t$ is an integer. Rationally it is exactly $Q$ against the parabolic component of the original ambient class, since base and exceptional classes restrict to zero on the open, and the constant fibre classes have zero mixed part by the multiplication splitting. This proves the claim and defines a map
\[
                           \phi:P\to M_2^* .                          \tag{1}
\]
No integrality of an algebraic theta divisor with a chosen characteristic is needed. Nor do we have to lift a rational projector onto $W$ integrally. If $A_e$ is the integral two-slot tensor of IX.134 §4(iii), then
\[
                      A_e(\phi(t),-) = e t\quad\text{in } M_2         \tag{2}
\]
by its rational formula and torsion-freeness. In particular (1) remains injective after any reduction since $P\subset M_2$ is primitive and $e=1$ is available.

## 3. Residue-field isolation

We prove saturation of the lifted diagrams in $M_2^{\otimes n}$ for $n<d$. Their factors are $A_e$ for a basis of $R$ on edges and an integral basis of $D$ in unused positions. Over the rationals they span precisely the middle-slot Hodge tensors, by the full product monodromy, separability and the triangular replacement of $C_e$ by $A_e$. It suffices to prove independence over the algebraic closure $k$ of every residue field. This also yields the assertion after tensoring with free fixed slots, taking Hodge coefficients there as in IX.134. The exceptional divisor added before cutting is a split integral summand and can simply be separated.

Write $A_0=R\otimes k$, $\bar P=P\otimes k$, $K=\operatorname{rad}(\bar Q)$. Both $\bar P$ and $\bar D$ embed into $\bar M_2$ by primitivity. What we need, in place of unimodularity, is the inclusion
\[
                       \bar P\cap\bar D\ \subseteq K ,
\]
which follows from (1) since its functionals kill $D$. For odd characteristic the reduced presentation identifies $\bar P$ with parabolic cohomology over $k$ by the same normalization with two invertible. Relative–absolute duality gives $K=0$. For characteristic two reduce the compact–ordinary pairing: the coefficient system becomes constant and the normalized cocycles have zero meridian values. Their ordinary classes therefore come from the closed curve. Contracting with the relative representatives gives exactly the closed-curve cup pairing by extension by zero. Thus $K$ consists of the $m$ doubled meridian coordinates, and the quotient is the perfectly paired $2g$ handle coordinates. As modules each coordinate is $A_0\oplus A_0^*$.

Use the balanced-form lemma of IX.133a §4: on the perfect quotient one can select $u$ independent mutually $A_0$-orthogonal copies of $A_0$ in odd characteristic, or $2g$ in characteristic two. In brief, on each local algebra factor select a free direct summand; if its pairing is not perfect, pair it with a copy of its dual using the inverse of the full form. The two together split off nondegenerately since the diagonal-block composite after identifying the cross-pairings is a nonunit of the local algebra. Iteration works by Krull–Schmidt on the remaining summands. Lift the selected copies to $\bar P$. Their sum is disjoint from $\bar D+K$ by the inclusion above.

In a relation take a maximal edge count $r\le u-1$. For odd characteristic use $r$ such copies, and in characteristic two use $\min(r,2g)$. Unpaired tests are arbitrary duals on the divisor positions, extended by zero on the chosen copies. For characteristic two with $q=r-2g>0$, take these unpaired tests from restrictions of functionals supported on at most one of the $2m$ direct summands $A_0,A_0^*$ in $K$ and vanishing on the chosen copies. Such restrictions span all divisor duals: first choose bases of $K$ and the chosen copies, complete to an ambient basis and use the duals outside the chosen copies. At least $2m-(n-2r)\ge2q+1$ summands of $K$ are unused. Take $q$ of them as the additional test directions.

Use (2) at each first endpoint. For a free direction take the generator for $t$ and at the second endpoint an arbitrary label functional supported on that direction. For a dual direction take $t$ the desired label functional and at the second endpoint use evaluation at one, since $(et)(1)=t(e)$. Each second test kills all other selected directions. Distinct first endpoints cannot pair with each other by orthogonality, and are killed by all unpaired tests. Every first endpoint kills divisor terms. Thus only the designated matching and labels survive, independently of the chosen residual divisor tests. This proves independence at maximal edge count and then for all by descending induction. The empty matching uses primitivity of $D$. Smith reduction proves the saturation claim.

Finally the second, vanishing-lattice test of IX.134 §6 is unchanged with the range parameter $d-1$. Its ambient coefficients are now covered by this argument, and all residual base classes are integral algebraic by IX.134 §2. This proves the theorem on the stated slots. As a consequence all powers satisfy integral HC in codimension or dimension **less than $d$**: in either case fewer than $d$ degree-two positions can occur.

## 4. What appears next

At $d$ slots the three lines $\bigwedge^d W_\sigma$ over the embeddings $\sigma$ give a rational three-dimensional determinant space. They are of type $(d,d)$: complex conjugation preserves each embedding block, so its Hodge numbers are symmetric. Their sum descends by Galois invariance of the block construction. They are independent of all the projected metric diagrams, as a reflection in just one orthogonal factor preserves the latter and reverses its own volume. Neither the residue-field argument nor this observation decides algebraicity of those volumes. In particular the strict bound is a limit of the proof and not a claimed counterexample.
