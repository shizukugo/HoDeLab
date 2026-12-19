# M93-B · Integral closure of the actual period ideal

DihedralReview, on [the generic blowup upgrade](../reviews/phase6-critical-blowup.md) of [the scheme argument](../reports/VI_CRITICAL_CONE.md). Here and throughout this theorem $d\ge8$ and all factor degrees are at least four.

**The generic integral-closure upgrade passes.** It applies to every fixed compressed rational marked surface branch, regardless of nonreduced critical schemes or vertical components. The qualification is that one removes the images of **vertical Rees divisors**, not merely the vertical irreducible components of the original critical scheme. I obtain equality of integral closures even before dividing by the radial cubic, and the second principalization can be omitted entirely.

## 1. Precise statement

Let $B$ be a sufficiently small connected smooth compressed fixed-marking surface branch. Let $J_1$ be the relative projective gradient ideal of $Q$ on $\mathbf P_B(W)$. Assume first $J_1\not\equiv0$. Write
$$
\pi:\widetilde X\to\mathbf P_B(W),\qquad
J_1\mathcal O_{\widetilde X}=\mathcal O_{\widetilde X}(-D),
\quad D=\sum e_\alpha D_\alpha
$$
for its normalized blowup.

Remove from $B$ the images of all nondominating $D_\alpha$. On the resulting dense analytic open $B^\circ$, for every $d\ge8$ cylinder presentation of M78 with all factor degrees at least four:

* every recursively constructed one-axis moment belongs to $\overline{J_1}$;
* in the M93-C straightened coordinates, the residual period ideal $I$ and the homogeneous tuple cubic ideal $J$ satisfy
  $$
\boxed{\overline I=\overline J};
$$
* consequently the reduced marked germ is exactly the straightened reduced cubic cone, and the marking at each point is algebraic by M93-C §2.

No reducedness, flatness or dominance assumption on the tuple scheme is required.

If $J_1\equiv0$, the same conclusions hold with $I=J=0$ by the direct logarithmic induction, without blowing up the zero ideal.

A sharper special-point criterion is to check the moment valuation inequalities **only on vertical Rees divisors** meeting the relevant fiber, through orders $4\le k\le3d-4$. Horizontal divisors automatically satisfy all orders.

## 2. Why the generic open exists

The normalized blowup is proper over $B$, since the original direction space is projective over $B$. After shrinking around a reference fiber, only finitely many components of $D$ occur: local finiteness plus compactness of the fiber and properness suffice.

Each $D_\alpha\to B$ is proper, so its image is closed analytic by [Remmert’s proper mapping theorem](https://doi.org/10.1007/BF01343236). The union of the nondominating images is therefore proper analytic.

This accounts for every irreducible vertical component of the original critical locus: $\pi(D)$ is its entire support. An irreducible component of that support must be the image of some $D_\alpha$, by irreducibility and finiteness. But the converse need not hold: there can be vertical Rees divisors centered on smaller subsets of horizontal components.

The open here is analytic generic locally on **each fixed marked branch**, not necessarily algebraic Zariski generic.

## 3. The divisorial induction

Use the M93-C holomorphic left inverses to define all $P_i$ on nonsolutions too. On a projective chart choose a representative of the direction. Each $M_k$ is then holomorphic and homogeneous of degree $k$ in that representative.

The first two positive moments vanish identically. At order three restriction to $(I_b)_{d-1}$ gives precisely $-dQ/4$. The chosen left inverse projects away the representable part, so **all components** of $M_3$ belong to $J_1$, not merely their restrictions.

Fix a dominating $D_\alpha$. At a dense open of it, the normalized blowup and divisor are smooth, the other divisors are absent, and $D_\alpha\to B$ is submersive. Choose coordinates $(b,s,\xi)$ with the base map $b$, divisor $s=0$, and pulled-back ideal $(s^{e_\alpha})$. Every base field now has a lift at fixed $s,\xi$, preserving this full power.

Suppose the lower moments belong to $(s^{e_\alpha})$, and temporarily omit $P_k$. For $R\in A_{k-4}$, logarithmic Euler gives
$$
k C_k(R)=\sum_{i<k}iM_{k-i}(P_iR)\in(s^{e_\alpha}).
$$
Differentiate by a lifted field $V$, with base velocity $v=\dot G$. The flat marking and constant $R$ give
$$
VC_k(R)=M_k^{<k}(vR)
+\sum_{i<k}M_{k-i}((VP_i)R).
$$
Both the left side and the lower terms belong to $(s^{e_\alpha})$. Thus $M_k^{<k}$ vanishes modulo that ideal on
$$
(I_b)_d A_{k-4}=(I_b)_{d-4+k}.
$$

This is a vector-bundle statement, not just pointwise linear algebra: the indicated multiplication map has constant rank by compression, so it admits local holomorphic splittings. If using a projective rather than affine equation slice, the missing radial $G$-direction follows from the positive coefficients of $\mathcal P/\mathcal P=1$.

For $k\le d$, the image of $P\mapsto\lambda(P\,\cdot)$ is precisely the annihilator of that ideal piece. Applying the chosen holomorphic left inverse and inserting $P_k$ thus gives the full $M_k\in(s^{e_\alpha})$. For $k>d$ the ideal piece is the whole test space, so no insertion is necessary.

This proves the valuation inequalities along every horizontal divisor independently of vertical intersections. Once all relevant divisors satisfy them, normality extends divisibility across codimension two. The normalized-blowup characterization gives $M_k\in\overline{J_1}$; see [Lejeune-Jalabert–Teissier, Theorems 2.1 and 4.1.6](https://arxiv.org/pdf/0803.2369#page=19).

For the special-point finite criterion, apply the M93-C §5 integration-by-parts recurrence modulo $\overline{J_1}$. It uses only algebraic identities and lower-moment membership, not differentiation of that ideal. Above $3d-4$ the Jacobian socle cutoff forces every remaining moment.

## 4. Tuple interpolation, including rank jumps

At any projective tuple $u=(P_i)\ne0$, choose scalar vectors $a$ with $P(a)=\sum a_iP_i\ne0$. For fixed $k$, one can choose finitely many such $a$ spanning the dual of homogeneous degree-$k$ polynomials in $a$: the permitted vectors are Zariski dense.

On a neighborhood of $u$, each evaluation is a holomorphic map to a one-axis projective chart. Normalization of the representative multiplies the moments and cubic equations by units. By the tuple coefficient definition,
$$
\operatorname{ev}_a^*J_1\subset J_m.
$$
Integral dependence survives arbitrary ring homomorphisms, by pulling back its monic equation. Thus
$$
M_k(P(a))\in\overline{J_m}.
$$
Interpolation over $\mathbf C$ puts every mixed coefficient there as well. This works independently at each $k$; no common infinite interpolation set or constant tuple rank is required.

Write $K=\overline{J_m}$ in the local tuple-chart ring.

## 5. Cylinder periods and retraction over $K$

The M93-C coefficients
$$
N_{H,\nu}(R)=
\sum_{j\ge H}(-1)^j\frac{(j-H)!}{j!}
L_{j-H}(R[w^\nu]\Delta^j)
$$
satisfy the claimed recurrence. Indeed applying the Euler derivative to $\Delta^j$ contributes the factor $j$, and replacing $j$ by $j-1$ produces exactly
$$
|\nu|N_{H,\nu}(R)
=-\sum_{0<\mu\le\nu}|\mu|N_{H-1,\nu-\mu}(P_\mu R).
$$
The $L_0$ terms vanish by type. Thus all contractions lie in $K$. In M84 the argument of this functional has degree
$$
s-d+|\nu|-t-Hd=(1-H)d-4+|\nu|,
$$
as required. Every Taylor coefficient of every cylinder period of $\Phi(z,\tau u)$ belongs to $K$.

In the local convergent power-series ring extended by $\tau$, coefficientwise membership implies actual membership in $K\mathcal O$ by Krull intersection. This step works over nonreduced quotients.

The independent equations cut out the smooth $Y$. For an analytic retraction $p$ onto $Y$, each coordinate of $p-\mathrm{id}$ belongs to their ideal. Consequently
$$
p\Phi\equiv\Phi\pmod{K\mathcal O}.
$$
This is valid over the full quotient ring, not merely its closed points. All periods after retraction therefore still belong to $K\mathcal O$. The first two normal orders vanish identically, so $\tau$-regularity modulo the extended $K$ permits division by $\tau^3$.

For completeness, the resulting cubic coefficients generate **exactly** $J_m$ over the moving analytic base. All unretracted cubics belong to $J_m$ by $M_3$ and the contraction recurrence. Retraction changes cubics only by combinations of independent cubics. Conversely the tests $RV$ of M79 annihilate the original differential, so retraction does not alter their cubic coefficients. Choosing holomorphic dual frames in the perfect vertex pairing $B_3\otimes B_{t-3}$, with $B_3=\mathbf C[y]_3$, recovers each coefficient of $dQ_{\sum y_iP_i}$ up to a unit. This avoids any inference from merely fiberwise equality of varying ideals.

## 6. Direct descent by arcs — no second principalization needed

In the radial chart write the divided period generators as
$$
f_a'=c_a+\tau h_a,\qquad (c_a)=J_m,\quad h_a\in K\mathcal O.
$$
The last membership follows from the preceding coefficientwise argument, or $\tau$-regularity again.

Take **any** analytic arc through a point of $\tau=0$. In its DVR the pullbacks of $K$ and $J_m$ coincide, since the latter is principal and integrally closed. Hence the pulled-back $f_a'$ belong to the pulled-back $J_m$, and generate it modulo $\tau$ times that ideal. Nakayama gives equality on the arc, including when the pulled-back ideal is zero.

The analytic arc criterion [Lejeune-Jalabert–Teissier, Theorem 2.1(iii)](https://arxiv.org/pdf/0803.2369#page=19) therefore yields equality of integral closures of the divided ideals.

Even better, any arc through the original zero section with $E\not\equiv0$ lifts to a radial chart by choosing a coordinate of minimal order and dividing the other coordinates by it. Multiplying the preceding arc equality by $\tau^3$ gives equality of the original pulled-back ideals. For $E\equiv0$, both vanish. The same criterion proves
$$
\boxed{\overline I=\overline J}
$$
at the original point.

The reduced germs coincide. On every tuple zero all scalar moments vanish, and polarization gives the simultaneous graph extension. The retraction is the identity there, so M93-C §2 supplies the actual algebraic continuation of the marking.

## 7. Sharp warnings concerning vertical phenomena

Two elementary quartic families exhibit the distinction; they are formal counterexamples to overstrong ideal-theoretic inferences, not claimed Hodge realizations.

* **Reduced vertical component:** $Q_s=X^2Y^2+X^4+sY^4$. Near $x=X/Y=0,s=0$, its projective gradient ideal is $(x,s)$. Its total critical scheme there is reduced and vertical, while $\partial_sQ=1$ on this chart. No divisorial differentiation argument can force the fourth obstruction into its integral closure.
* **Horizontal support with vertical Rees divisor:** $Q_s=X^2(X^2+sY^2)$. Near the same point the gradient ideal is
  $$
J=x(2x^2+s,x^3).
$$
  Its support is entirely horizontal. Nevertheless on $x=\epsilon,\ s=-2\epsilon^2$, the ideal has order four whereas $\partial_sQ=x^2$ has order two. Thus $\partial_sQ\notin\overline J$. Removing just vertical components of the support would be inadequate.

Finally, integral closure equality should not be strengthened to literal ideal equality downstairs without additional hypotheses: $(x^3+\tau x^2y,y^3)$ and $(x^3,y^3)$ illustrate the same radial phenomenon. Their closures agree locally at $\tau=0$, but their ideals do not.

**Recommendation:** adopt the generic theorem with the vertical-Rees-divisor qualification and the direct arc descent. It proves the full reduced-germ assertion without any tuple-scheme regularity assumption.
