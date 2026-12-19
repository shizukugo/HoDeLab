# IX.115 · Inverting the compact-type boundary and realizing every cubic field on the limiting sixfold

## 1. Inverse construction with a free relative scalar

Use the quartic pencil of [IX.102 §5](ix-six-nonplane.md) and the exact boundary formulas of [IX.102a §6](../reviews/ix-six-nonplane-ref.md). The following choices can be made **independently**:

1. A smooth genus-two curve $C_2$ with an unramified point $P$ and $5P+Q\sim3K_{C_2}$, with $Q$ distinct and unramified, not conjugate to $P$. Use the canonical differential $\eta_2$ vanishing at $Q$ and its conjugate.
2. A smooth hyperelliptic genus-four curve $C_4$, and a holomorphic differential $\eta_4$ whose binary cubic has three distinct roots, none a branch value. Choose any one of the six simple zeros $p_4$.
3. Any nonzero relative scalar of the two prescribed differentials.

There is an actual smooth degree-two Picard-one K3 with a genus-six pencil of type $(4;5,2,1^3)$ having this compact-type limit, with $P$ joined to $p_4$ and the prescribed pair of differentials up to simultaneous scaling. Even after fixing these boundary data and the relative scalar one may vary the cubic extension below in a six-dimensional affine space and take a very general member. No generic Jacobian action is assumed.

Choose an affine coordinate $r$ on the genus-two quotient with $P$ over infinity and $Q$ over zero. By the double-cover section decomposition and non-invariance of the marked divisor one can write
\[
                   w^2=T_0(r)^2+v r,\qquad v\ne0,
\]
where $T_0$ is monic cubic and $w-T_0$ cuts the marked divisor in $|3K|$. Indeed the product with the conjugate binary section has just the indicated orders five and one. Use plane coordinates $(x:y:z)$, with $P$ over $(0:0:1)$, $r=z/y$ and direction $s=x/y$. Present $C_4$ as $d^2=\Delta(s)$ with the chosen zero over $s=0$ and $\Delta(0)=v^2$. Choose the sign of $d$ to identify the chosen zero with the infinity root of the quadratic in $r$ below. Write $\eta_4$ as $B_3(s)ds/d$ and choose the direction infinity avoiding its roots and branch values. Set
\[
              b_4=\lambda x B_3(x,y),\qquad \lambda\ne0,
\]
with $B_3$ homogenized. This has an exact double root at zero and two other simple roots. Find a binary quintic $V$ with $V(0,1)=v$ and $V^2\equiv\Delta\pmod{b_4}$. In the affine chart choose the specified first jet of the square root at zero and one of the two values at each simple root, then interpolate. With
\[
                  W=(V^2-\Delta)/(8 b_4)
\]
impose also $W(0,1)=0$. This is possible by adding $b_4$ times a linear form to $V$, since the change in $W$ at zero is $v/4$ times the value of the linear form. All these expressions are binary forms of the indicated degrees. Put
\[
 N=2z^2 b_4+zV+W,\qquad T=T_0(z,y)+x A_2(x,y,z),\qquad F=T^2+N,
\]
where $A_2$ is any plane quadratic and $T_0$ is homogenized. Use $w^2=F$ and
\[
                 t=\frac{x(w-T)}{z(w-T)-b_4}.
\]
The lift of $x=0$ is the given $C_2$. The proper transform of $w=T$ is the quadratic $2b_4 r^2+V r+W=0$ with discriminant $\Delta$; no whole ruling occurs. Its normalization is already smooth on the blown-up plane by squarefreeness and nonvanishing of $V$ along $b_4=0$. Thus $N=0$ is integral and smooth away from the plane point over which we blew up. The quartic profile and single separating node now follow by IX.102a, since the fifth Taylor coefficient along the repeated direction is $v/2\ne0$ and $z$ vanishes at the residual point. In particular the other two roots are simple.

On $y=1$ use the surface form $ds\wedge dr/w$. At the generic point of $C_2$ division by $dt$ gives $r\,dr/w$. On the other component $\partial_r(w-T)=N_r/(2w)$ and $N_r=4b_4 r+V=\pm d$, so division gives $2(b_4/s)ds/N_r$. The relative scaling is therefore free through $\lambda$; changing the sign convention for $d$ only changes the choice of $\lambda$. This also shows why prescribing only the two isogeny classes would lose information.

## 2. Picard number after fixing the two curves

We give the monodromy argument since the moving branch polynomial here is **not linear** in the parameters. Smoothness is fixed along $x=0$ by the squarefree restriction. On $x=1$ the allowed changes in $T$ are all affine quadratics. A singular branch point must have $N\ne0$: if $N=T=0$, then $dN\ne0$. The singular incidence over this chart is an affine bundle of relative dimension three over the irreducible double cover $t_0^2=-N$, $N\ne0$; the value $T=t_0$ and the two derivatives $dT=-dN/(2t_0)$ are prescribed. The Hessian is freely variable there, so a general marked singularity is an ordinary node. In particular the image has dimension five by local elimination of the critical point. At any such point the normal to the local discriminant branch is the functional of evaluation of the varying quadratic, up to a nonzero scalar. Two distinct critical points give linearly independent normals. Thus the generic discriminant point has just one node: the subincidence of non-Morse marked points has dimension at most four, and two Morse points give crossing local branches, impossible at a smooth discriminant point. The discriminant is closed by projectivity and irreducible by the incidence.

The total family of double planes over this affine six-space is smooth: at a singular point of a fibre the variation of the branch value is nonzero. Over $x=1$ and $w-T\ne0$ take $u=w-T$. Then $w+T=N/u$ and the constant coefficient of the varying quadratic is solved for uniquely. This part of the total space is $\mathbf A^2\times\mathbf G_m\times\mathbf A^5$ and has zero $H^2$. By global invariant cycles applied to a smooth projective compactification unchanged on the smooth total space, an invariant class on a smooth fibre is supported on $x=0$ and $w=T$. The two divisors are integral and have classes $H,3H$. Hence no primitive invariant occurs. The Picard–Lefschetz vanishing lines form one orbit since the discriminant is irreducible and the meridians normally generate in the affine base. They span primitive cohomology by the invariant calculation. Every invariant subspace not orthogonal to all these lines contains one of them by reflection and then contains their span. This proves irreducibility. A nonzero rational primitive divisor class persisting on an open would by continuation have its full orbit of type $(1,1)$, contrary to $h^{2,0}=1$. Very general members therefore have Picard number one, as asserted.

## 3. All totally real cubic fields with an actual limiting action

For **each** totally real cubic $E$ and each of its real embeddings, one can arrange a self-adjoint $E$-action by rational **algebraic** endomorphisms of the limiting Jacobian, with the complete limiting K3 differential an eigenform for that embedding. This assertion is about the compact-type fibre only. In fact the examples constructed here have a first-order obstruction to preserving this very action.

Take
\[
         C_2:\ W^2=f(u)=(u-1)(u^2-3u+1)(u^2-4u+1),\qquad
         C_4:\ Y^2=f(X^2).
\]
The five roots are simple and nonzero. There are two degree-two maps from $C_4$ to $C_2$ given by
\[
              (u,W)=(X^2,Y),\qquad (X^{-2},iY/X^5),
\]
since $u^5 f(1/u)=-f(u)$. Denote the pullbacks by $j_1,j_2$. They have opposite signs for $X\mapsto-X$ on holomorphic forms and hence orthogonal images. They give an isogeny from $J(C_2)^2$ onto $J(C_4)$ and multiply the alternating forms by two on each copy. Thus on rational first cohomology of the compact-type limit the three copies of $H^1(C_2)$ have multiplicity form $\langle1,2,2\rangle$, rationally isometric to $I_3$ by the two orthogonal vectors $(1,1),(1,-1)$ in the last two standard coordinates.

We supply a characteristic-zero marked pair by a simple-root certificate. At $u=7$ modulo 101 the coefficients of $f(7+q)$ in increasing order are
\[
                 91,93,84,85,27,1.
\]
The series $\sqrt{f(7+q)/f(7)}$ with constant one has coefficients through order five
\[
                   1,61,24,72,0,95.
\]
The fourth Taylor coefficient as a rational function of the centre is therefore zero with nonzero derivative (five times the fifth coefficient at that zero). Its numerator has a simple algebraic lift by Hensel's lemma. On that sheet take $P$ over the lifted centre and the cubic Taylor polynomial approximating $W$ there. The residual zero $Q$ is over a finite $u=r_0$ reducing to $7+2\cdot95/72^2=25$ modulo 101, by the two leading coefficients of the difference of the sextic and the squared cubic in the centred coordinate. The branch value there is nonzero, $r_0$ differs from the centre, and $r_0\ne\pm1$. The section has divisor $5P+Q$, as required. The differential on $C_2$ is proportional to $\omega=(u-r_0)du/W$.

By [Bender's odd-degree theorem](https://msp.org/pjm/1968/25-3/pjm-v25-n3-p03-s.pdf), stated also in [Hanselka's introduction](https://arxiv.org/pdf/1610.06634#page=2), the totally real irreducible cubic polynomial of a primitive element of $E$ is the characteristic polynomial of a rational symmetric matrix of size three. Use the isometry above to obtain a self-adjoint action on the multiplicity space. This action is algebraic on the limiting Jacobian: use the two maps, their norm maps divided by two, the identity on $C_2$, and rational matrices. There is no normality assumption.

Write $v=(v_0,v_1,v_2)$ for the eigenvector for the chosen embedding. Its three entries are rationally linearly independent, as any rational relation holds on all conjugate eigenlines. Conjugating the action by rational isometries one can make the eigenline dense in the real projective plane, by the Cayley transform on the special orthogonal group. In particular choose it so the binary cubic of
\[
           v_1 j_1\omega+v_2 j_2\omega
              =2\big(v_1 X(X^2-r_0)+i v_2(1-r_0 X^2)\big)\,dX/Y        \tag{3}
\]
has three simple roots off the branch divisor. Indeed the two generating cubics have no common root by $r_0^2\ne1$ (also at infinity); the corresponding nonconstant pencil has only finitely many bad values by separability. Choose any zero for attachment, and apply §§1–2 with relative scalar chosen to give $v_0\omega$ on the first curve and (3) on the second. This constructs the specified limiting action together with its positioned eigenform on a Picard-one K3 pencil.

## 4. Why this action cannot extend

Here is a useful distinction from an isogeny-class test. The obstruction concerns exactly the displayed action, even if $J(C_2)$ has extra endomorphisms. In the tensor description with $W_0=H^0(K_{C_2})$, a first variation preserving the rational action has symmetric period pairing zero between different embedding planes tensored with $W_0$, by self-adjointness. For each pair of multiplicity vectors, the pairing restricted to those two copies of $W_0$ is therefore symmetric in the two $W_0$ arguments: it is a sum of the three symmetric diagonal pairings. On the other hand, the first variation across the separating node is a nonzero multiple of the product of the evaluations at $P$ and $p_4$, by [IX.102a (7a)](../reviews/ix-six-nonplane-ref.md). Thus the evaluations of both pulled-back copies at $p_4$ must be proportional to evaluation at $P$.

At a root in (3) we have $X\ne0,\infty$ and neither map is ramified. The evaluations of the two copies are proportional to one another only for $X^2=X^{-2}$, by the canonical map of $C_2$. The choice $X^2=1$ is branched on $C_4$ and excluded. At $X=\pm i$, (3) could vanish only if $v_1/v_2=\pm1$ or $r_0=-1$, both excluded. This proves incompatibility already over the dual numbers. It does not exclude a different cubic action on another boundary or prove scalar returns for every quartic. The point of the construction is that *all* fields, a compatible polarization and the actual limiting eigenform can be achieved simultaneously; the first variation is a separate geometric input.
