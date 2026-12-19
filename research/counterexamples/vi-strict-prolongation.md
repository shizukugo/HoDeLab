# P257 · Even the strict first prolongation inequality can fail

This strengthens [P15](vi-prolongation.md). Write \(S=\mathbf C[x_1,x_2,x_3,y_1,y_2,y_3]\). For a nonzero degree-\(s\) functional \(\lambda\) killing the Jacobian of a smooth degree-\(d\) fourfold hypersurface, let \(I=\operatorname{Ann}\lambda\), and let \(a<d/2\) be its first annihilator degree.

**Rejected claim.** Jacobian containment alone implies
\[
\dim S_{s+d-2a}/I_{s-a}S_{d-a}<\dim I_a.
\]
The example below has just **one** first annihilator, but a nonzero prolongation. It concerns the numerical input to [V5.9](../proofs/v-jet.md), not the geometric sufficiency of that theorem.

## Construction

Take the Fermat equation of degree \(d=257\), \(a=128\), \(s=765\). Write \(R=\mathbf C[x]\), \(U=\mathbf C[y]\), \(B_j=\binom{j+2}{2}\) for \(j\ge0\) and zero otherwise. Let \(X,Y\) be divided-power dual variables and \(D_X=\prod X_i^{[255]}\). Put \(h=6a+10=778\).

Choose \(h\) general points \(z_i\in\mathbf P_x^2\) and pairwise nonproportional linear forms \(L_i\in\langle y_1,y_2\rangle\). Use the linear space \(\mathcal P\) of maps \(P:U_a\to R_a\) satisfying
\[
P(L_iU_{a-1})(z_i)=0\quad(1\le i\le h).
\]
For general \(P\in\mathcal P\), put
\[
\lambda=\sum_{|\nu|=a}Y^{[\nu]}P(y^\nu)D_X,
\qquad T=Y_3D_X.
\]
As in P15 a polynomial preceding \(D_X\) acts by contraction. Both functionals kill the six Jacobian powers of degree 256. We prove
\[
I_{127}=0,\quad \dim I_{128}=1,\qquad
0\ne T\in(S_{766}/I_{637}S_{129})^*.
\]

Let \(H\) be the homogeneous ideal of the chosen points. Evaluation is onto by degree \(a-1\), so \(R_lH_a=H_{a+l}\) for all \(l\ge0\). Indeed choose a linear form avoiding the points. Reduction of \(H_a\) modulo that form gives every degree-\(a\) class there, by interpolation in degree \(a-1\); reduce modulo that form and induct. Consequently the allowed evaluations of \(P\) are independent arbitrary elements of \((U_a/L_iU_{a-1})^*\), and the kernel of the evaluation map on \(\mathcal P\) is the full space of maps into \(H_a\).

## Incidence calculation

Split the degree-\(a\) contraction by \(x\)-degree \(l\). Different blocks have different output \(Y\)-degrees \(l\). For \(0\le l<a\) there is no truncation because \(a+l\le255\). The block is
\[
F_l(P):R_l\otimes U_{a-l}\longrightarrow R_{a+l}\otimes U_l^*,
\qquad
p=\sum_{|\alpha|=l}x^\alpha u_\alpha
\longmapsto
\left[v\mapsto\sum_\alpha x^\alpha P(vu_\alpha)\right].
\]

For any fixed nonzero \(p\), varying \(P\) into \(H_a\) alone gives parameter rank at least \(B_l(B_a-h)\). Write \(p=\sum_f p_f(x)y^f\) and choose its largest nonzero index \(f_0\) in lexicographic order. Vary the columns \(P(y^{f_0+\gamma})\), \(|\gamma|=l\), independently in \(H_a\). As in P15 these give a triangular block matrix with diagonal multiplication by \(p_{f_0}\), injective on \(H_a\).

This suffices for \(7\le l<a\), since \(B_a-h=7607>B_{121}=7503\). Projectivize the nonzero input: the bad incidence has dimension strictly smaller than \(\dim\mathcal P\).

For \(0\le l\le6\), first discard the inputs for which the \(B_l^2\) products \(y^\gamma u_\alpha\), \(|\gamma|=l\), are linearly dependent. Their affine dimension is at most
\[
(B_l-1)B_{a-l}+B_l^2-1.
\]
Indeed choose a nonzero relation \(\sum v_\alpha u_\alpha=0\) with \(v_\alpha\in U_l\), up to scalar. One nonzero \(v_\alpha\) gives at least \(B_{a-l}\) independent conditions, with at most \(B_l^2-1\) parameters for the relation. For \(l=1,\dots,6\) the preceding parameter rank exceeds this dimension bound respectively by
\[
6301,\ 4967,\ 3962,\ 3631,\ 4307,\ 6311.
\]
For \(l=0\) there is no dependent nonzero input.

For the remaining inputs, independent variation of those columns into \(H_a\) gives the entire space \(H_{a+l}\otimes U_l^*\). At point \(z_i\) the additional parameter rank is \(l+1\) unless \(L_i\mid p(z_i,y)\), in which case it is zero: this is dual to multiplication by \(p(z_i,y)\) in the binary polynomial ring \(U/(L_i)\). If precisely \(t\) points are bad the total rank is therefore
\[
B_lB_{a+l}-(B_l-l-1)h-(l+1)t.
\]
The bad-point conditions cost at least \(B_{a-l}-B_{a-l-t}\ge(l+1)t\) input dimensions. To see the first bound, restrict to inputs \(x_0^l u(y)\) with \(x_0\) avoiding all points. The conditions are then divisibility by the product of the specified distinct \(L_i\)'s. The second inequality holds for \(0\le l\le6,\ 0\le t\le778\).

Before the bad-point debit, the parameter rank minus the input dimension is
\[
\frac{l(l+1)}2\left((l+2)(2a+3)-h\right).
\]
This is zero for \(l=0\), minus one for \(l=1\), and positive for \(2\le l\le6\). Projectivize inputs and apply the incidence bound for each specified subset of bad points. For general \(P\) every block is injective except possibly a one-dimensional kernel at \(l=1\). In that block the incidence dimension is at most the parameter dimension, so its general projective fiber has dimension at most zero.

The integer margins and bad-point inequalities are recorded in [the exact script](../experiments/vi-frontier.mjs).

## The missing direction and prolongation

The \(l=1\) image belongs to the codimension-\(h\) space of triples \(G\in R_{a+1}\otimes U_1^*\) satisfying \(G(L_i)(z_i)=0\); the conditions are independent by interpolation. Its dimension is \(3B_{129}-778=24767\), whereas the source dimension is \(3B_{127}=24768\). Thus the kernel is exactly one-dimensional and the image is that entire constrained space. In particular it contains the \(Y_3\) component freely, since every \(L_i\) uses only \(y_1,y_2\).

The \(l=0\) block makes \(P\) invertible. At \(l=a\) the only truncated monomials in \(R_{2a}\) are the three pure powers \(x_i^{256}\). An input \(0\ne p\in R_a\) cannot annihilate every \(P(y^\nu)D_X\), since \(pR_a\) has dimension \(B_a>3\). This proves \(\dim I_a=1\). A nonzero earlier annihilator would give at least six independent degree-\(a\) multiples, proving minimality.

Finally
\[
S_{129}T=R_{128}D_X+Y_3R_{129}D_X
\subset S_{128}\lambda
\]
by the two surjectivities just proved. Apolarity gives \(T(I_{637}S_{129})=0\), which establishes the counterexample.

## Sharp limitation: not a rational marking or a genuine obstruction

In fact this particular \(\lambda\) cannot come from even a nonzero real primitive Hodge class. Let \(\zeta\) be a primitive 257th root of unity and scale the three \(y\) coordinates by \(\zeta\). The residue numerator, including the volume form, has character \(\zeta^{128+3}=\zeta^{131}\) on the support of \(\lambda\). Primitive residue nondegeneracy therefore makes its corresponding complex primitive class an eigenvector with nonreal eigenvalue. The automorphism acts rationally on Betti cohomology.

There is a further distinction even for that complex class. Its unique first annihilator \(g\) has bidegree \((1,127)\). For its genuine next-pole period \(\mu\), equivariance forces \(\mu(g^2R)=0\) whenever the \(y\)-degree of the monomial \(R\) is at most 128: its character is \(\zeta^{254+3+\deg_yR}=\zeta^{\deg_yR}\), not \(\zeta^{131}\). But every degree-766 monomial of \(y\)-degree greater than 128 has a degree-637 divisor of \(y\)-degree greater than 128, necessarily in \(I_{637}\). Consequently the genuine \(\mu(g^2\,\cdot)\), **if it descends to this prolongation space, must vanish**. The nonzero functional \(T\) is a witness to the dimension obstruction alone.
