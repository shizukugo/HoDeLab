# G3 · A special section violates the general threshold

**Rejected generalization:** “For every nodal section through the smooth plane, retaining $r_1$ prescribed nodes forces the plane to deform in it.” In G2 take $n=2$, $d\ge6$, $m=d-1$, $X=\mathbf P^4$, $Y=\mathbf P^2$, $N=\mathcal O(1)^2$. Thus $r_1=r_0=\binom{d+2}2-6$. Fix $a,b,c\in\mu_m$, $b\ne c$. Add $\epsilon g$ to the grid equation, $\epsilon^2=0$, with
$$ g=\prod_{\lambda\in\mu_m\setminus\{a\}}(x_1-\lambda x_0)(x_2-bx_0)(x_2-cx_0) $$
where the last two factors occur just once. This has degree $d$ and is nonzero on exactly $d-3$ nodes. A node is retained to first order exactly when the perturbing value is zero (invertible Hessian). But
$$ (d-1)^2-(d-3)-r_0=(d-3)(d-6)/2\ge0. $$
A lift of the plane inside the deformed divisor would keep every transverse conormal zero, impossible. This gives loss $d-3$ versus the leading lower scale $d$ in J6. It refutes the omitted-generality version, not J4. The example and formula received internal independent review from ReviewJ. `../experiments/grid.mjs` includes these restrictions for $d=6,9$.