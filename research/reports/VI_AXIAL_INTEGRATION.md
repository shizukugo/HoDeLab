# M93 · Moving representatives from persistent critical subspaces

Start at a compressed rational surface pair as in [M78](VI_CYLINDER_MARKS.md). The surface degree is $d\ge6$; $W$ and $Q$ are respectively the normal coefficient space and quartic in [M79](VI_CUBIC_CYLINDER.md). A persistent $m$-plane is a holomorphic subbundle of $W$ on an open of the **actual** smooth surface marking branch such that the whole gradient of $Q$ is zero at its every vector, not just its restriction to the plane. It suffices that the relative Grassmann incidence has a dominating component, restricting to its smooth submersion open. The zero-quartic assertion in §5 concerns an identity over this branch; a zero quartic at one exceptional point does not suffice. The saturation of all surface directions in §6 is a separate structural refinement, not a classification as a determinant.

FiveHodge independently reconstructs the proof, including the cycle class over the whole smooth presentation open. [Second approach and extension](VI_CRITICAL_CONE.md) via the scheme of singular directions. For the block argument use [M55 §§4–5](../proofs/vi-multiaxis.md), not its degree restriction for the quite different covering-line argument.

**M93 passes.** There is a stronger result: a maximal extension gives one fixed homogeneous polynomial whose gradient ideal is codimension-four Gorenstein with the Gulliksen–Negård Betti table. Its linear substitutions and the moving factors realize the full smooth marked germ, without varying the auxiliary extension or choosing simultaneous resolutions.

## 1. Simultaneous continuation is valid

Assume the marking $b$ is rational for the algebraicity assertion. The analytic continuation itself works for complex $b\in F^1$.

A submersive analytic family of $m$-planes $U_G\subset W_G$ admits a local section and holomorphic lifted basis $A_1,\ldots,A_m\in(I_b)_{d-1}$. For each constant $a\in\mathbf C^m$, apply M90 to $P_1(a)=\sum a_iA_i$.

The recursively determined $P_j(a)$ are homogeneous polynomials of degree $j$ in $a$. Indeed the lower-order error is homogeneous of degree $j$, and the inverse Gorenstein pairing used to solve for $P_j$ is linear, independent of $a$. This includes $P_2,P_3$, whose uniqueness uses compression.

Consequently there is a simultaneous polynomial
$$
\mathcal P(x,z)=G(x)+\sum_{j=1}^d P_j(x,z).
$$
For every $k$, the scalar-axis moment $M_k(R;a)$ vanishes identically as a polynomial in $a$. Its coefficients are precisely the mixed multiaxis moments. Taking $R=p\prod_i l_i^{\alpha_i}$ for each multi-index separately proves vanishing of every Taylor coefficient of the graph periods with numerator $p\in A_{d-4}$. Holomorphic dependence on the nearby graph parameters proves actual persistence. No formal convergence theorem or simultaneous formal solution argument is needed.

## 2. Monodromy and lifting

M55 §§4–5 apply with the following small modification: the coefficient in each block is of degree $d-1$, so its nonzero image modulo the surface Jacobian must replace M55's automatic low-degree nonvanishing. This holds by independence of the chosen $A_i$ in $W$, and persists for general choices of the other blocks.

The block threefolds have isolated singularities and are noncones. Jacobian perfectness gives some $l,p$ with $A_i lp\ne0$ in the surface Jacobian ring, so the moving complement has nonzero holomorphic contribution. [Di Gennaro–Franco, Theorem 3.1 and Corollary 3.7](https://arxiv.org/html/0803.1627v2#S3) and the meridian argument of M55 give invariance on the whole smooth graph open, not merely a finite orbit.

The Grassmann incidence over a resolution $\widetilde Y\to Y=V(\mathcal P)$ then gives the required lift. In degree two the only additional Grassmann-bundle generator comes from the parameter Grassmannian and restricts to zero on a section. Global invariant cycles, rational Hodge splitting and the divisor theorem give a rational divisor $D$ on $\widetilde Y$ restricting to $b$.

## 3. A useful stronger geometric fact: $h^3=0$ on $Y_{\rm reg}$

This removes a potential difficulty in the simultaneous moving-cycle construction.

Put $U=Y_{\rm reg}$, $O=\mathbf P^{m+3}\setminus\operatorname{Sing}Y$, and let $j:U\hookrightarrow O$. The smooth linear section $\Sigma$ shows $\dim\operatorname{Sing}Y\le m-1$, hence its ambient codimension is at least four. By [Chow localization](https://stacks.math.columbia.edu/tag/02RX), $CH^i(O)_\mathbf Q=\mathbf Q H^i$ for $i\le3$.

View $D$ on $U$. Restriction to the original linear section and primitivity give
$$
j_*D=0,\qquad j_*(D^2)=b^2 H^3.
$$
The Cartier self-intersection formula gives
$$
dhD=0,\qquad dhD^2=b^2h^3.
$$
Since $b^2\ne0$,
$$
\boxed{h^3=0\quad\text{in }CH^3(U)_\mathbf Q.}
$$
In particular $U$ contains no complete threefold, by intersecting with such a threefold and taking degree. It also follows that $\dim\operatorname{Sing}Y=m-1$: otherwise a general projective four-plane would yield a complete threefold in $U$.

## 4. Actual simultaneous cycles, including mixed factors

In fact use arbitrary linear substitutions $L$, not just $L(x,y)=(x,\eta(y))$:
$$
F_{L,q}(X)=\mathcal P(LX)+\sum M_i N_i.
$$
Work on the entire smooth parameter open.

On $V(J,\mathcal P\circ L)$, the linear projection $LX$ is defined and lands in $U$: a base point or singular image would make $F_{L,q}$ singular. The map is finite onto its image because its hyperplane pullback is ample. The preceding no-complete-threefold result therefore forces this common zero scheme to have dimension at most two. The height bound gives equality. Hence $q_1,\ldots,q_{2r},\mathcal P\circ L$ is a regular sequence, and the selected complete intersection
$$
\mathcal C_{L,q}=V(M_1,\ldots,M_r,\mathcal P\circ L)
$$
has dimension $r+2=n+1$, with a flat relative family.

On this selected intersection the bad locus of the projection to $U$ is disjoint from $V(N_1,\ldots,N_r)$, again by smoothness of $F_{L,q}$. Its dimension is consequently at most $r-1=n-2$ **in every fiber**.

Pull back $D|_U$ on the good open, cap with the relative fundamental cycle and extend by closure with multiplicities. The dimension bound makes the resulting dimension-$n$ cycle class on every fiber unique across the omitted locus. Equivalently, take the total graph closure with its fundamental multiplicities, cap with the pulled-back divisor and push forward. Refined fiber restriction commutes with proper pushforward and agrees with the desired cycle off the bad locus; any discrepancy is supported in dimension $<n$ and therefore zero. This avoids assuming flatness of the graph itself.

At $L_0(x,y)=(x,0)$ this is the original M75 transfer. Thus the global cycle class restricts to the transported marking throughout the smooth parameter open. If actual effective positive and negative representatives are desired locally, use a difference of sufficiently ample general divisors on $\widetilde Y$, meeting every central component properly, and shrink the parameter neighborhood. Their pulled-back Cartier cycles on the good locus specialize uniquely by the same dimension bound.

## 5. When $Q\equiv0$ on the marked branch: one fixed polynomial suffices

Take $U=W$, so $m=d^2-4$ and $\mathcal P$ has $D_0=d^2$ variables. At $L_0$ its directional derivatives restrict to a basis of $(I_b)_{d-1}$: the four derivatives of $G$ and the chosen lifts of $W$.

Hence the differential of the single fixed-$\mathcal P$ presentation map $(L,q)\mapsto F_{L,q}$ has image
$$
S_1(I_b)_{d-1}+J_d=I_d,
$$
because $I_b$ is generated in degree $d-1$. A transverse parameter slice fills the smooth independent-equation envelope by the inverse function theorem. The period scheme is therefore smooth and equals that image germ. The cycles in §4 represent the entire marking there.

This is stronger than assembling separate extensions over varying $G$. It avoids any simultaneous-resolution issue over the marked surface branch.

More generally, a persistent $m$-plane gives a smooth geometric image of dimension at least $\dim Z+2rm$, by adjoining its independent normal velocities to M78’s existing family. Thus
$$
C\le R+2r(\dim W-m).
$$

## 6. Maximal extensions have a codimension-four Gorenstein gradient ideal

Let $V=\mathbf C^{d^2}$, $T=\operatorname{Sym}V^*$, $K=(\partial\mathcal P)$, and denote the original four-space inclusion by $i$. I obtain the following additional rigidity.

**Every linear first syzygy of $(I_b)_{d-1}$ lifts uniquely to a linear infinitesimal symmetry of $\mathcal P$.**

For a nearby embedding $L:\mathbf C^4\to V$ put $f_L=\mathcal P\circ L$. The graph persistence, including changes of the four source coordinates, implies
$$
g_v(L,x)=d\mathcal P_{Lx}(v)\in(I_{b_L})_{d-1}
\quad(v\in V),
$$
by differentiating in directions $v\otimes l$ for all linear $l$. At $i$ the map $v\mapsto g_v$ is an isomorphism onto this generator space.

A linear first syzygy is a map $A:\mathbf C^4\to V$ with $d\mathcal P_{ix}(Ax)=0$. Varying $i$ by $A$ changes $f_i$ and its flat middle functional only to second order. Differentiating the displayed membership therefore shows
$$
\operatorname{Hess}\mathcal P_{ix}(Ax,v)\in(I_b)_{d-1}.
$$
There is a unique endomorphism $B$ of $V$ satisfying
$$
g_{Bv}=-\operatorname{Hess}\mathcal P_{ix}(Ax,v).
$$
Differentiating the original syzygy in the source coordinates gives $Bi=A$.

Now $\mathcal P((1+\epsilon B)X)$ has unchanged zeroth and first transverse coefficients to first order. Its graph sections still carry the appropriate transported marking. Uniqueness of every subsequent moment correction, inductively in transverse degree, forces all subsequent coefficients unchanged to first order too. Hence $d\mathcal P_X(BX)=0$ identically. Uniqueness follows from the same argument or the isomorphism $v\mapsto g_v$.

Since all first syzygies on the four-space are generated by linear ones, this lifting implies
$$
\operatorname{Tor}_1^T(T/K,T/(z))=0
$$
for the transverse coordinates $z$. Koszul regularity makes $z$ regular on $T/K$. Its Artinian reduction is the compressed surface algebra $A/I_b$; consequently $K$ is codimension-four Gorenstein with minimal resolution shifts and ranks
$$
(0,1),\quad(d-1,d^2),\quad(d,2d^2-2),\quad(d+1,d^2),\quad(2d,1).
$$

Two consequences:

* The linear stabilizer Lie algebra of $\mathcal P$ has dimension $2d^2-2$. At every point where its gradient is nonzero the linear syzygies span the kernel of that gradient, by the resolution. Thus the stabilizer is transitive on the smooth zero cone, and with scalars adjoined has a single open orbit on $\{\mathcal P\ne0\}$. This does not by itself classify $\mathcal P$ as a determinant.
* At **every smooth** presentation $F_{L,q}$, the ideal $J+K(LX)$ is Artinian by smoothness. Applying the graph equations and the $q_a$ as a regular sequence to the polynomial extension of $T/K$ gives the same Gorenstein socle $s$. The flat-cycle differentiation argument gives $I=J+K(LX)$. The presentation differential again fills $I_d$, so the full smooth marked-germ assertion holds at every smooth presentation of this fixed maximal extension.

Finally, the converse uniformity is available: if a compressed cylinder has $C=R$ at even one point, its reduced germ fills its smooth independent-equation envelope, hence the period scheme is smooth there. This persists nearby on the geometric family. M79 then gives $dQ_A=0$ for every $A\in W$ throughout the nearby marked surface branch, by testing $E=lA$ with $l^3\ne0$ in the vertex algebra. Thus $Q\equiv0$ on that branch. Combined with the construction above, this gives an equivalence between full period-tangent integration and existence of the maximal extension.
