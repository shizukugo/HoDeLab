# M79 · Independent normal-cone audit and grid refinement

CrossProof on the JetCrossRef and FiveHodge calculations. The all-dimensional comparison is incorporated into M79. The sharper bounds in §§4–5 below require all vertex generator degrees at least four; they are supplementary to, not assumptions of, the main dimension statement. They use a projective cone bound in the parameter space of the surface period, not smoothness of the whole Hodge locus.

**Verdict.** JetCrossRef §§2–5 check out for the binary split presentation. The converse is a statement about **third jets**, not integration of a tangent vector. In fact the third-jet equivalence extends to nonsplit M75 presentations. Section 6 establishes a geometric singular subspace but, by itself, does not rule out an identically zero quartic on that family. The explicit degeneration below repairs this, gives rational geometric examples with a **nonzero square-free singular quartic**, and improves the generic binary codimension gain from four to **six**.

### 1. Primitive kernels and the original degeneration

For $B_0=x_0x_1L^{2c-2}$, the colon quotient has socle $4c-2$; multiplication by $L^{2c-2}$ from degree $c$ to degree $3c-2$ is an isomorphism. Thus the original central kernel really is $\langle x_0^c,x_1^c\rangle$. The lower kernel is zero: otherwise its four independent linear multiples lie in this two-space.

In
$$
R'=\mathbf C[x_1,x_2,x_3]/(x_1^c,x_2^{c+1},x_3^{c+1}),
$$
the socle is $3c-1$, so the primitive kernel in degree $c$ is exactly $\ker L'^c$, of dimension
$$
\binom{c+2}{2}-1-\binom{c+1}{2}=c.
$$
For such $p$, each term of $x_0^2x_1L^{2c-2}p$ either exceeds the $x_0$ cap or contains $x_1L'^cp$. Hence $x_0p\in I_{0,c+1}$. On these vectors the $u=x_0^c$ quadric is
$$
m_u(x_0p,x_0q)=
\frac{\binom{2c-2}{c-1}}{2d}
\operatorname{Tr}_{R'}(L'^{c-1}pq),
$$
a perfect primitive Lefschetz pairing. These Lefschetz assertions follow directly by interpreting the rings as cohomology of products of projective spaces; see [Stanley](https://math.mit.edu/~rstan/pubs/pubfiles/42.pdf).

For the alternating $p$ in $x_2,x_3$, the other quadric vanishes also by a simpler character argument: under $x_1\mapsto\zeta_dx_1$, its pole numerator including volume has character $\zeta_d^{-1}$, whereas every monomial representing $b_0$ has character $\zeta_d^{a+1}$ with $1\le a\le c$. Thus no pairing survives. This avoids any inference from a capped Jacobian representative to an actual higher-pole period.

The first variation of the central pairing on the two-dimensional kernel has invertible off-diagonal matrix as claimed. Schur complementation gives the indicated simple inverse pole and a nonzero product of distinct irreducible quadrics.

### 2. Exact third jets, including nonsplit presentations

Use M75 notation, $r=n-1$, and let $C=rc$ be the vertex socle degree. Write $E=\sum y_iP_i$, $P_i\in I_{b,c+1}$. The relevant three pole comparison factors, after normalizing the first one to one, are
$$
1,\qquad \frac2{n+1},\qquad\frac6{(n+1)(n+2)}.
$$
They agree with JetCrossRef's binary formulas. The quartic derivative and its descent are correct: pole reduction gives
$$
3L_3(G_iP^3)=3L_2(P^2\partial_iP),\qquad
2L_2(G_iPT)=\lambda(T\partial_iP),
$$
the omitted second term in the latter identity vanishing by $P\in I_b$. Hence $dQ_P(G_i)=0$ everywhere.

For nonsplit factors, use the filtration $F_j$ by vertical degree at most $j$ on $B=S/I_{Lb}$. Freeness in M75 gives
$$
\operatorname{gr}B=(A/I_b)\otimes \mathbf C[y]/(q(0,y)).
$$
The two socle pairings imply
$$
(F_{C-2}B_{s-d})^\perp=F_1 B_d.
$$
Indeed the inclusion follows from vertical-degree vanishing, and equality from the two complementary Hilbert functions.

Take $H_2=T(E,E)$ coefficientwise. The second-order discrepancy
$$
U\longmapsto \tfrac{n+1}{2}\mu(E^2U)-\Lambda(H_2U)
$$
descends to $B_{s-d}$ by M75's cube vanishing and kills $F_{C-2}$ by the actual pole comparison. Thus one can choose the second correction $H=H_2+H_{\le1}$ with the added part of vertical degree at most one.

At third order the cokernel tests are
$$
n(n+1)\mu(EHU)-\frac{n(n+1)(n+2)}6\nu(E^3U),
\qquad U\in I_{Lb,s-d}.
$$

* For $U\in I_bS$, its vertical degree is at most $C-3$. Only degree $C-3$ contributes, with $U=R V$, $R\in I_{b,c+1}$. The answer is exactly
  $$
-\frac n4\,\theta\bigl(VdQ_E(R)\bigr).
$$
  The lower-degree correction cannot contribute.
* For $U\in J$, the first term vanishes by M75's mixed identity. For the second differentiate $\mu(E^3U_0)=0$, $U_0\in S_{s-2d}$, varying the partner of $q_a$ by an arbitrary polynomial of its degree. The fixed $E$ remains in $I_bS$ throughout. This gives $\nu(q_a E^3 R U_0)=0$; products span all required complementary degrees since $s-2d=rc-4\ge0$.

At lower poles the only possibly surviving terms involve $\Lambda(I)$ or $\mu(I^3)$, hence vanish. Perfectness of the middle pairing supplies the cubic correction when all cokernel tests vanish. Changing the quadratic lift by a tangent vector does not affect these tests, again by cube vanishing.

**Consequently, for all M75 presentations with every factor degree at least four, a third lift exists exactly when $dQ_{\sum y_iP_i}=0$ identically.** Without that degree hypothesis the criterion is its image modulo the vertex ideal in degree three. Neither criterion asserts fourth-order or actual lifting.

### 3. Mixed terms and higher-contact arcs

The argument in §4 is valid. Compression gives a smooth marked surface germ by surjectivity of its period differential. Modulo the factor ideal the geometric differential is $I_{b,d}\oplus\sum y_i J_{G,d-1}$, by freeness and the coordinate-change derivative. It has constant rank. The full period differential has constant rank along this geometric germ by the period-ideal Hilbert series.

In an independent-equation envelope $Y$, the remaining equations $g$ therefore have $dg|_Z=0$. The uniform second-lift statement implies $d^2g|_Z=0$: the second-order differential lies in the image of the full differential but projects to zero on its independent rows. Thus $g\in\mathcal I_{Z/Y}^3$.

In adapted coordinates $(z,w)$, an arc with $w=t^a w_a+\cdots$ has coefficient at $3a$ exactly $g_3(0,w_a)$. Terms involving movement in $z$ occur later. This is the essential reason geometric velocities may be removed from the leading obstruction; subtracting them directly from a nonlinear arc would not suffice.

### 4. Stronger geometric degeneration

Take Fermat, grouping coordinates $X=(x_0,x_1)$, $Z=(x_2,x_3)$. The grid lines of §6 have period functionals spanning the dual of the entire bidegree $(c,c)$ space, extended by zero elsewhere: PS3 reduces each line to evaluation on the corresponding pair of binary directions, and the two degree-$c$ evaluation matrices have full rank.

Inside this span take
$$
\lambda_t(x_0^ix_1^{c-i}x_2^jx_3^{c-j})=\delta_{ij}w_i,
\qquad w_c=t,
$$
with $w_0,\ldots,w_{c-1}$ general nonzero constants.

The degree-$c$ pairing between bidegrees $(a,c-a)$ and $(c-a,a)$ breaks into square Hankel blocks $w_{i+i'}$, indexed by $i-j=j'-i'$. The row and column index intervals are translates. Each block determinant has the unique anti-diagonal monomial $w_{\min i+\max i'}^{\,h}$, where $h$ is its size. This index is $<c$ unless the block is a singleton with $i=a,i'=c-a,j=c-a,j'=a$. For $0<a<c$ this cannot be a singleton, since decreasing both row indices by one gives another row. Thus at zero the kernel is exactly
$$
u=x_0^c,\qquad v=x_2^c,
$$
and its derivative pairing has off-diagonal entries one. Again $W_t$ extends and $tQ_t\to-4m_um_v$.

Here one gets **disjoint nondegenerate blocks** of dimension $2c$. Put
$$
P_i=x_0^ix_1^{c+1-i}\quad(1\le i\le c),
$$
$$
R_1=x_0x_3^c/w_0,\qquad
R_i=\frac{x_0x_2^{i-1}x_3^{c-i+1}}{w_{i-1}}
-\frac{x_1x_2^{i-2}x_3^{c-i+2}}{w_{i-2}}\quad(i\ge2).
$$
All belong to $I_{t,c+1}$: for $R_i$ the only complementary tests are pure $X$-forms, and the two normalized evaluations cancel. Their classes are independent modulo the four Jacobian directions.

Let $L_X$ be their span, $L_Z$ its swapped copy. Fermat reduction gives
$$
2d\,m_u(P_i,R_j)=\delta_{ij}.
$$
Indeed the two derivative factors for $j\ge2$ are $i$ and $i-1$. All other entries on $L_X\oplus L_Z$ vanish for $m_u$ except these and their transposes; for $m_v$ the result swaps. To check vanishing, the grid is invariant under $X\mapsto\zeta_dX$, so the two input $X$-degrees for $m_u$ must sum to zero or $d$. Sum zero means two pure $Z$-forms, whose pole reduction retains $x_0^c$ and is killed by $w_c=0$. The remaining bidegrees give exactly the stated cross block.

Thus the limiting restricted quartic is a nonzero multiple of
$$
\left(\sum_{i=1}^c a_ib_i\right)
\left(\sum_{i=1}^c a'_ib'_i\right)
$$
on disjoint coordinates. In particular it is square-free. This is open on the grid span; rational combinations of the actual grid lines are Zariski dense there. We obtain rational algebraic compressed Fermat markings with square-free, nonzero quartic.

For these same markings the singular linear subspace of §6 is genuine. Replace the line factors by $L_i+tA_i(y),K_j+tB_j(y)$, where the $A_i,B_j$ are arbitrary linear forms. The cycles cut by these two factors and the cylinder factors remain flat complete intersections on the deformed hypersurface. At zero their primitive classes are the transferred line classes: the incidence is generically an isomorphism off the vertex, and the vertex preimage has smaller dimension. Thus these are actual cylinder arcs, not merely graph-section tests. The two binary cofactor spans have total dimension $2d$, and quotienting by four independent partials gives the claimed $2d-4$ singular directions.

### 5. Improved codimension

For the binary case restrict the cubic obstruction cone to $(L_X\oplus L_Z)^2$ in the degeneration above. A pencil contained in the singular locus of the product of two disjoint nondegenerate quadrics lies either in both quadrics or in one of the coordinate kernels. The simultaneous-quadric case imposes three independent isotropy conditions in each block: for the first nonzero isotropic vector the second belongs to its orthogonal hyperplane and satisfies one nonzero quadric there. The kernel cases have still higher codimension. Thus the restricted bad cone has codimension six.

A homogeneous cone has codimension at least that of its restriction to a linear subspace through the origin, by the intersection dimension inequality. Projectivizing the bad tuples and using [proper fiber upper semicontinuity](https://stacks.math.columbia.edu/tag/0D4I) propagates this bound to the general quartic in the family. The tangent cone argument of §4 therefore gives **actual Hodge codimension at least differential rank plus six**, with rational geometric witnesses.

More generally for $m=2r$ excess coefficients the same argument gives a gain of at least
$$
\begin{cases}
m(m+1),&m\le c,\\
2cm-c(c-1),&m\ge c.
\end{cases}
$$
Indeed the rank-$j$ locus of mutually isotropic $m$-tuples in a nondegenerate $2c$-space has dimension $j(2c-j)-j(j+1)/2+mj$, maximized at $j=\min(m,c)$; apply this independently to the two blocks. The coordinate-kernel cases impose $2cm$ conditions.

These genericity statements are Zariski-open statements on the fixed Fermat period-parameter space and its grid span, with the usual nearby analytic persistence. They do not assert openness on every individual rational Hodge component or smoothness of the generic quartic.
