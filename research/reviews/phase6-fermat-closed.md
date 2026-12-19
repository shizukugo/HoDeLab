# M128 · Rigid orbit and the failure of nodal compactification

**Additional independent challenge: upstairs versus downstairs.** FiveHodge verified that for the open of stabilizer-free markings the pulled-back finite automorphism torsor has a section on the smooth orbit part of the single-valued marking curve. The main horizontal incidence is birational to a product; exceptional vertical components do not change its top forms. This conclusion **does not descend through a marking cover**: the family \(t x_0^6+\sum_{i=1}^5x_i^6=0\) has rational total space on the affine parameter chart by solving for \(t\); after adjoining \(t^{1/6}\) it becomes an isotrivial product. [Precisely qualified statement](../counterexamples/vi-rigid-boundary.md).

FiveHodge, independent audit of the sextic argument:

**Fermat obstruction passes.** Strong Lefschetz gives the isomorphism $(\sum x_i)^{12}:R_6\to R_{18}$. The Fermat character argument makes the entire middle-type space rationally defined, so its nonempty maximal-rank open contains rational markings. The transverse marked germ is isolated.

A simpler GIT proof gives **stability** of every smooth or nodal sextic. Suppose all occurring monomials have nonnegative weight for nontrivial weights $w_0\le\cdots\le w_5$, sum zero. At $p=[1:0:\cdots:0]$, the constant term vanishes. A linear term requires $w_i\ge-5w_0$, forcing equality and five equal minimal weights; then the form is divisible by the remaining variable, impossible. Hence $p$ is singular. A nonzero Hessian determinant term requires
$$
2\sum_{i=1}^5w_i\ge-20w_0,
$$
contradicting $w_0<0$. Thus the smooth orbit is closed among semistables; an irreducible complete marked curve lies in its closure and cannot meet the discriminant nodally.

**Rank one alone does not suffice.** The same exclusion holds for any moduli-isolated marking, but a very general sextic containing a fixed plane has primitive Hodge rank one and admits a complete nodal pencil through it. Indeed persistent marking functionals annihilate $I_P(6)S_6$; modulo the Jacobian the remaining quotient is the degree-12 socle of three basepoint-free plane quintics, hence one-dimensional. A general pencil avoids the codimension-two nonnodal locus by free jets off the plane and the rank-two mixed Hessian plus free normal quadratic terms on it. Every nonzero primitive marking there is proportional to the plane class.
