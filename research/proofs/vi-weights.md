# M26 · A second normal moment forces balanced coefficients

**Claim.** In [M23–25](vi-exchange.md), for $d\ge6$ the equal-absolute-value hypothesis is unnecessary. In particular at the first possible node count **every** nonzero meridian difference of a locally Hodge rational marking is represented by a difference of two moving planes, up to a rational multiple. This pertains to a fourfold specializing to a nodal degree-$d$ hypersurface, not to a nodal threefold section of that fourfold.

Use all hypotheses of M23 except the coefficient hypothesis. Write $d=e+1$, $e\ge5$, $N=e(e-1)$. By [M21](vi-branch.md) all $N$ coefficients $b_i$ are nonzero, the central configuration is the complete intersection $S$ described in M23, and all smoothing orders coincide and are odd. We will use the *algebraic smoothing built from the central data*, not assume the original disk moves planes.

## The first-order incidence gives a quadratic approximation to a central configuration

Normalize the weighted roots as $t=b_1\sqrt{\rho_1}$, $a_i=b_i\sqrt{\rho_i}/t$ with $a_1=1$ on a chosen sector. Equations (1) of M24 become
$$ \rho_i(F)=t^2 a_i^2/b_i^2,\qquad \sum a_i\Phi_i(F)=0.\tag{3} $$
The normalized tuple tends to the same unique $a^0$. At $t=0$ these equations are independent of $b_i$. The central slice **itself** is a smooth germ of dimension $b$ in the notation of M23: the tangent bound in M24 without $\dot t$ is $b$, and the immersive central incidence of M23 realizes $b$ dimensions with the uniquely normalized relation, holomorphic by a nonzero minor. This uses neither the equal-weight smoothing result of M25 nor a choice of lifts along the original disk.

In local coordinates take independent defining equations from that slice giving a transverse coordinate system, by the implicit function theorem. At a solution of (3) the values of all those equations are $O(|t|^2)$. Setting these transverse coordinates to zero produces a point $(F^*,a^*)$ in the smooth central slice at distance $O(|t|^2)$ from $(F,a)$. No bound on the tangential speed of the disk is needed. In particular each $p_i(F)$ has distance $O(|t|^2)$ from the corresponding $p_i(F^*)$ on the common plane $\Pi^*$.

## Evaluate on products of two moving normal equations

Choose a continuous local frame $u_j^*$ of the three linear equations of $\Pi^*$ tending to the normal equations $u_j$ of M23. Use one projective affine chart containing the finite set $S$ and fix all equation, volume and polynomial trivializations there. At each solution test the last equation of (3) with
$$ P=u_j^* u_l^* R,\qquad R\in S_{2e-6}. $$
This is legitimate because that equation holds for **every** polynomial of the required degree at that point; no derivative of an unspecified choice enters. At the moving critical point $P(p_i(F))=O(|t|^4)$ and the gradient is $O(|t|^2)$.

Here is the only new period calculation required. For each $i$ the limit along (3) is
$$\frac{\Phi_i(F)(u_j^*u_l^*R)}{t^2}\longrightarrow c_i\,\frac{(a_i^0)^2}{b_i^2}\,K_i(j,l) R(p_i),\tag{4}$$
where $c_i$ is the nonzero simple evaluation coefficient of the *normalized double-pole* integral in M24, and $K_i$ is the normal-normal block of the inverse affine Hessian of $F_0$ at $p_i$, times a nonzero universal scalar (use the same local equation defining $\rho_i$). Indeed write the analytic Morse coordinates as $x=p_i(F)+B_i(F)z+O(z^2)$ with quadratic form $\sum z_a^2$. In the fixed rescaled tube integral the degree-zero term is negligible by the $O(|t|^4)$ bound, odd terms integrate to zero, and all degree-two terms involving a gradient or value of $P$ are negligible after division by $t^2$. The remaining degree-two term is the product of two linear parts of the normals times $R(p_i)$ and the constant Jacobian. By orthogonal symmetry its integral is proportional to the dot product of those two rows of $B_i$. The factor is nonzero: summing the five diagonal integrals inserts $\sum z_a^2$ on the unit model, giving the simple-pole integral plus the double-pole integral, respectively $C$ and $3C/2$ with $C\ne0$. The single diagonal integral is thus $C/2$. Since $B_i^t\operatorname{Hess}(F_0) B_i=2I$ with fixed local equation, this proves (4). The holomorphic expansion and compact tubes give uniform remainders for the bounded polynomials used here.

In the plane-normal splitting the tangent-tangent Hessian block is zero and the mixed block has rank two. Solving the block equations for a right-hand side supported in the normal slots shows the normal block of the inverse is a nonzero multiple of $w_i w_i^t$, $w_i=(0,M(p_i),-L(p_i))$ as in M23: the normal solution is in the kernel line and its coefficient is fixed by pairing with $w_i$. Thus
$$ K_i(j,l)=\kappa_i w_{ij}w_{il},\qquad\kappa_i\ne0.$$
Put $r_i=(a_i^0)^2\kappa_i/b_i^2$, $\mu_i=a_i^0 c_i$. Substituting (4) in (3) now gives
$$ \sum_i\mu_i r_i w_{ij} w_{il} R(p_i)=0\quad\text{for all }R\in S_{2e-6}.\tag{5} $$

## The plane syzygies and a common calibration

The weighted duality of M24 shows that the three functions $r_i L_i^2,r_i L_i M_i,r_i M_i^2$ on $S$ are restrictions of quadrics $U,V,W$ on the plane. In particular $MU-LV$ and $MV-LW$ vanish on $S$. These are cubics; since $e-1\ge4$, both vanish identically. Coprimality of the independent $L,M$ gives $(U,V,W)=c(L^2,LM,M^2)$ for one scalar $c$. Since $L,M$ never vanish simultaneously at a node, all $r_i=c\ne0$.

Finally apply exactly the same calculation to the **constructed** disk in M23 through the *same* central equation. Its plane difference has coefficients $\pm1$, so all $(a_i^0)^2\kappa_i$ are equal and nonzero. The normalized relation $a^0$ and the Hessians are the same in both calculations: use the same labeled charts and the same choices of local sphere signs, absorbing any orientation change into the corresponding coefficients. Dividing gives $b_i^2$ constant, as claimed. This last comparison avoids any identification of a node-dependent Hessian normalization with an arbitrarily scaled smoothing function.

## Consequences and boundary of the result

[M25](vi-exchange.md) now gives unconditional plane reconstruction in this disk problem for $d\ge6$. Thus in **M22** one can allow at most $(d-1)(d-2)$ nodes at the general points of the excluded divisors, with no further condition there. For fewer nodes one obtains invariance. At equality, one obtains an invariant average plus transported plane differences, not necessarily invariance. The positive result requires the indicated projective parameter family, geometric test and local Hodge vector; it does not assert those exist for an arbitrary vector.

At primitive rational Hodge rank one, even the equality meridian must act trivially: the two planes would give independent primitive Hodge directions. Indeed their primitive Gram matrix has diagonal $d^2-3d+3-1/d$ and off-diagonal $1-1/d$, positive definite for $d\ge5$. The recovered plane pair persists along the access path by M25, so this contradiction is on the original member. This also shows why a rank-one marking cannot be certified by assuming the obstructing plane pair already exists.

This argument does not prove the unequal-coefficient assertion at $d=5$: then a cubic through the nodes need not vanish identically. Nor does it control arbitrary larger nodal configurations or nonnodal degenerations.