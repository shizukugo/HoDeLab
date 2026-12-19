# Q5 · Why the uniform plane reconstruction cannot start at degree five

This is a counterexample to lowering the degree in [M32](../reports/VI_NODAL_RECOVERY.md), **not** to HC-Q. The construction is adapted from independent arguments of PlaneRefVI, MeridianSpreadVI and BalanceVI. Work over $\mathbf C$ with the fifth-degree equation in $\mathbf P^5$ of coordinates $[x:y:z:u:v:w]$
$$ F=u z^4+G(x,y,u,v,w). $$
Take initially
$$ G_0=u(x^4)+ (v x+w y) C(x,y)+R(x,y,u,v,w),\qquad C=\prod_{j=1}^3(y-\lambda_j x), $$
with distinct $\lambda_j$ and general $R\in (u,v,w)^2_5$. Along the plane $u=v=w=0$ the three normal derivatives are $z^4+x^4,x C,y C$. They have twelve common points, four above each $[1:\lambda_j]$, with $z^4=-1$ in the $x=1$ chart. They have mixed rank two; the free quadratic term in the remaining normal direction makes them nodes. At $x=y=0$ on this plane $F_u=z^4\ne0$. Off the plane the varying terms are base-point-free and Bertini applies to the linear span, with coefficient of the prescribed part then normalized to one. Thus there are no other singularities. Small deformations have no other singularities outside these Milnor neighborhoods by compactness.

Let $g$ multiply $z$ by $i=\sqrt{-1}$. Choose one vanishing sphere in each group of four, and transport its orientation by $g$. With $(b_1,b_2,b_3)=(1,1,2)$ consider the rational class
$$ \gamma=\sum_{j=1}^3 b_j\sum_{a=0}^3 g_*^a\delta_j $$
in the smoothing. We construct a holomorphic disk changing only $G$ for which it is Hodge. Indeed $F^3$ is spanned by degree-four double-pole residues by Griffiths, with no $(4,0)$ part. By invariance only the averaged numerators matter. The volume character is $i$, so the relevant numerators are $z^3$ times linear forms in $x,y,u,v,w$; $z^3u=F_z/4$ gives a zero residue class by pole reduction. It suffices to kill the four tests $z^3(x,y,v,w)$. The real class then has type $(2,2)$ by polarization and conjugation.

Use the unscaled holomorphic factors $\Phi_j$ of [M24](../proofs/vi-exchange.md) at the three chosen representatives; the period of each test on one sphere is $\sqrt{\rho_j}\Phi_j$, and the four translates contribute equally. Impose
$$ \rho_j=s a_j^2/b_j^2,\qquad \sum_j a_j\Phi_j(z^3\ell)=0\quad(\ell=x,y,v,w),\qquad a_1=1.$$
At $s=0$ the first two period tests are scaled evaluations at the three distinct collinear points and give a unique normalized relation with nonzero coefficients. The other two are zero there. The seven equations are submersive in $(G,a_2,a_3)$:

* The three values and first $y$-derivatives can be varied freely by binary quintics by Hermite interpolation. Terms $v$ or $w$ times binary quartics vary the other two relevant first derivatives independently at all three points.
* In the affine critical equations the row $4uz^3=0$ forces $\dot u=0$. The remaining Hessian on $(y,v,w)$ is invertible by nodality and the nonzero $u,z$ entry; thus with values fixed one may prescribe both $v,w$ critical velocities at each point. On this subspace the differential of the last two tests consists of their two nonzero weighted sums of these velocities, giving rank two.
* The other two tests have invertible $a_2,a_3$ minor, independently of the three value rows and the two normal tests.

Thus there is an actual analytic solution over $s$ near zero by the implicit function theorem. All smoothing orders are one, so the punctured members are smooth. Choose the square-root branches prescribed by the $a_j/b_j$ and their rotations. Then $\gamma$ is Hodge as claimed, and monodromy sends it to $-\gamma$. Its square is $2\cdot4(1+1+4)=48$. A difference of planes meeting in a point on a quintic has square $24$, a disjoint pair has square $26$, and neither ratio is a rational square. In particular even the difference for the marking $-\gamma/2$ cannot be recovered by either type of pair in M32. The construction does not establish nonalgebraicity; the quintic is Fano, not a new counterexample to rational cycle representability.