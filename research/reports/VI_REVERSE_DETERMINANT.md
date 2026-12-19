# M91 · Recovering a mixed determinantal cycle from the marked residues

**Test.** Let $d=2e\ge6$, $n\ge2$, $r=n-1$, $N=2n+2$, $s=(n+1)(d-2)$ and $S=\mathbf C[X_1,\ldots,X_N]$. Start with a primitive nonzero rational Hodge marking on $V(F)\subset\mathbf P^{N-1}$ smooth of degree $d$. Use $I,\lambda,\Phi$ as in [M77](VI_MOMENT_CYLINDER.md). Suppose $I_e$ has dimension $2r$, with basis $q$, and let $J=(q)$. Require $\Phi((JI^2)_{s+d})=0$. Require also the existence of a $d\times d$ linear matrix $B$ with $P=I_{d-1}(B)$ **the ideal of submaximal minors**, not the homogeneous piece of the period annihilator, such that $\operatorname{ht} P=4$, $P\subset I$, $S/(J+P)$ has finite length and the gradient prolongation below has dimension one. These are finite tests of polynomials and ideals, not tests on cycle classes. Assuming that a particular support moves, or knowing a decomposition of $F$, is not required.

**Intrinsic reduction of the search.** Before searching for any matrix, recover $P_{d-1}$ as the simultaneous kernel of $f\mapsto\Phi(q_a f\,\cdot)$ on $I_{d-1}$. Indeed §1 proves that these maps vanish on the cofactor space, and on $J_{d-1}=\sum q_b S_{e-1}$ they identify the coefficient tuple via the nonsingular constant $\Theta$ and the injective degree-$(e-1)$ pairing. Thus any qualifying matrix has the **very same** cofactor space. The remaining recognition of a matrix spanning it is finite elimination on $Nd^2$ scalar coefficients. Height, a socle test and gradient prolongation are checked on this single recovered ideal. This proves algebraicity and actual deformation on the marked germ under the test. It does not assert that all Gorenstein ideals with the same Hilbert function have this shape.

The following proof, nontriviality calculation and exceptional family are due to FiveHodge within the investigation. The height-four resolution can also be obtained from [Güntürkün–Nagel, Example 5.3](https://repository.essex.ac.uk/34006/1/1311.0327.pdf#page=11) by adjoining the $N$ variables to the generic determinant ring and cutting by the $d^2$ equations $X_{ij}-B_{ij}$. The expected height makes them a regular sequence on the Cohen–Macaulay quotient, so the generic resolution specializes exactly. [Independent proof of the generic test](../proofs/vi-cofactor-prolongation.md); [scope and audit](../reviews/phase6-log-continuation.md).

**The reverse theorem is valid with the prolongation condition.** The determinant cannot vanish identically under the height-four hypothesis. The prolongation condition is generically automatic for $N\ge6$, but cannot be dropped universally: there are genuine rational Hodge counterexamples in every allowed degree, even to recognition by an alternative determinantal presentation.

## 1. The two-pole reconstruction

For arbitrary specialized linear $B$ with $\operatorname{ht}P=4$, the Gulliksen–Negård resolution has shifts and ranks
$$
(0,1),\ (d-1,d^2),\ (d,2d^2-2),\ (d+1,d^2),\ (2d,1).
$$
See [Goryunov–Mond, §3.1, equation (11)](https://wrap.warwick.ac.uk/id/eprint/739/1/WRAP_mond_tjurina_milnor.pdf#page=11), which explicitly states the codimension-four hypothesis and differentials. No general-position assumption is required.

In particular the $d^2$ signed cofactors are linearly independent. If $\det B=0$, its partial derivatives give constant linear relations among those cofactors, forcing every coefficient of every entry of $B$ to vanish. This contradicts height four. Thus
$$
0\ne\det B\in\mathcal G(P):=\{E\in S_d:\partial_iE\in P_{d-1}\ \forall i\}.
$$

The $2r$ generators of $J$ form a system of parameters on the Cohen–Macaulay ring $S/P$, hence a regular sequence there. They also form a regular sequence in $S$, by the dimension inequality applied to $V(P)\cap V(J)$. The combined quotient is Artinian Gorenstein of socle
$$
2d+2re-(2r+4)=(r+2)(d-2)=s.
$$
Consequently $I=J+P$, since the nonzero middle functional factors through the one-dimensional top piece.

Put $T=S/J$. The proposed mixed-moment argument works literally. For $f\in I$, define
$$
\Phi(q_afR)=\lambda(H_a(f)R),\qquad H_a(f)\in(S/I)_{\deg f-e}
$$
in complementary degrees. The assumed vanishing supplies descent and $S$-linearity. On the cofactor generators these values have degree $e-1$. Their linear relations have degree $e$. Both lift uniquely to $T$, since $PT$ starts in degree $2e-1>e$.

The GN presentation remains exact over $T$ because $\operatorname{Tor}^S_{>0}(S/P,T)=0$ by regularity. Thus the lifted values give a map $PT\to T$ of degree $-e$. The sequence $0\to PT\to T\to T/PT\to0$, depth $T=4$, and finite length of $T/PT$ imply
$$
\operatorname{Hom}_T(PT,T)=T.
$$
The negative-degree map vanishes. Hence
$$
\Phi(q_aPS)=0,\qquad
\Phi(q_aq_bR)=\theta_{ab}\lambda(R)
$$
with $\Theta$ constant symmetric.

Write $F_i=p_i+q^tC_i$, $p_i\in P_{d-1}$, $\deg(C_i)_a=e-1$. The pole identity gives
$$
\partial_iq=\Theta C_i
$$
literally, because $I_{e-1}=0$. A left-kernel vector of $\Theta$ would give a constant linear combination of the $q_a$ with zero gradient, impossible by regularity. Therefore
$$
E=F-\tfrac12q^t\Theta^{-1}q,\qquad \partial_iE=p_i.
$$
Moreover $E\ne0$: otherwise $X$ is singular along $V(J)$.

If $\dim\mathcal G(P)=1$, then $E=\gamma\det B$, $\gamma\ne0$. Absorb the scalar into a row and split the constant even-dimensional quadratic form on the $q_a$ into hyperbolic pairs. This proves the claimed presentation.

The weaker direct check $E\in\mathbf C\det B$ suffices, even when the whole prolongation has larger dimension.

## 2. Obtaining the moving cycle at the supplied fiber

One should justify expected codimension at the possibly special input, not just at a general presentation. A generic constant row transformation suffices.

Let $W=V(J)$, of projective dimension three. It is disjoint from $V(P)$. No irreducible three-dimensional component of $W$ can be contained in $V(\det B)$. Indeed on such a reduced component $W'$, the matrix would have constant rank $d-1$, giving an exact sequence of vector bundles
$$
0\to L\to\mathcal O_{W'}(-1)^d\to
\mathcal O_{W'}^d\to M\to0
$$
with $L,M$ invertible. Writing $h=c_1(\mathcal O(1))$, $m=c_1(M)$, the identity $c(L)=(1-h)^d(1+m)$ in degrees two and three gives
$$
\binom d2 h^2-dhm=0,\qquad
-\binom d3h^3+\binom d2h^2m=0.
$$
Taking degrees gives simultaneously $h^2m=(d-1)h^3/2$ and $h^2m=(d-2)h^3/3$, impossible. This argument does not require smoothness of $W'$.

Thus $W\cap V(\det B)$ has dimension two and carries its left-kernel line morphism to $\mathbf P^{d-1}$. Let $K$ be the ideal of maximal minors of $d-1$ general constant row combinations. On this intersection $V(K)$ is precisely the inverse image of a general hyperplane by the kernel morphism. Hence $\dim V(K,J)\le1$.

The determinantal height bound is $\operatorname{ht}K\le2$. Since $J$ contributes only $2r$ equations, the preceding dimension bound forces
$$
\operatorname{ht}K=2,\qquad \operatorname{ht}(K+J)=2r+2.
$$
Hilbert–Burch makes $S/K$ Cohen–Macaulay and $q$ regular there. In particular the scheme
$$
Y=V(K,M_1,\ldots,M_r)\subset X
$$
has the expected dimension $n$ and degree $\binom d2 e^r$. Its Hilbert–Burch resolution tensored with the selected Koszul factors gives constant Hilbert polynomial on the expected-codimension presentation open. This supplies the actual flat cycle family.

**Nonzero primitive class in every degree.** The parameter open just described is irreducible. Specialize within it to a four-variable $B$ defining a smooth degree-$d$ determinant surface $\Sigma$, and disjoint squarefree binary products in the vertical variables. These choices exist by general linear section of the determinant hypersurface and Bertini.

The Hilbert–Burch curve $C\subset\Sigma$ has
$$
\deg C=\frac{d(d-1)}2,\quad
p_a(C)=1+\frac{d(d-1)(2d-7)}6,\quad
C_{\rm prim}^2=-\frac{d(d^2-1)}{12}.
$$
Indeed the first two follow from its resolution and the last from adjunction. At this separated presentation $Y_{\rm prim}=L(C_{\rm prim})$ in M75: a base hyperplane divisor transfers to the ambient class $e^rH^n$, and the vertex contributes no top-dimensional component. Thus
$$
[Y]_{\rm prim}^2
=(-1)^re^{2r}\left(-\frac{d(d^2-1)}{12}\right)\ne0.
$$
Flatness transports this intersection number to the supplied presentation. This replaces the parity shortcut uniformly.

Finally, varying all factors and matrix entries gives exactly $(J+P)_d$ as the image differential of the presentation map. The flat class of $Y$ annihilates that space times $S_{s-d}$, which equals $(J+P)_s$. The nonzero middle functional is therefore proportional to the given $\lambda$. Primitive residue injectivity and rationality give the desired rational multiple. No cycle was assumed initially.

The same argument yields the actual smooth marked period germ: the presentation differential has constant rank on the indicated open and fills the entire period tangent. A constant-rank image slice lies in the period locus and fills its smooth independent-equation envelope.

## 3. Generic prolongation is one-dimensional for $N\ge6$

Here is a direct proof, avoiding any generic Hilbert-scheme dimension conjecture.

For a general $B$, $V(P)$ is reduced, generically transverse to the corank-two stratum, and the determinant hypersurface is irreducible. These follow from general linear section of the corresponding universal determinantal varieties; GN also gives saturation and unmixedness.

Take $E\in\mathcal G(P)$. Euler gives $E\in P_d$, so write
$$
E=\delta_D\det B
$$
for a linear matrix variation $D$. At a transverse corank-two point, the Hessian of the determinant induces the nondegenerate determinant pairing on the four-dimensional normal space of the rank stratum. The equation $dE=0$ there forces $D$ tangent to that stratum, since the coordinate variations of $B$ surject onto its normal space. Thus all differentiated cofactors vanish on a dense open of every component of $V(P)$; by reducedness they belong to $P_{d-1}$.

Write $b_i$ for the rows of $B$ as column vectors in a fixed $d$-space and $p_i$ for the corresponding cofactor vectors, so $b_j^tp_i=\delta_{ij}\det B$. Write
$$
\delta_Dp_d=\sum_i Z_i p_i
$$
with constant matrices $Z_i$. Differentiating $b_j^tp_d=0$, $j<d$, and using the GN description of linear relations gives
$$
U_i b_j=\sum_{k=1}^d c_{ik}^j b_k+R_jb_i,\qquad i,j<d,
\tag{*}
$$
where $U_i=Z_i^t$. We can disregard the GN trace restrictions; the following stronger elementary assertion suffices: for general $B$, every solution of (*) has all $U_i,R_j$ scalar.

To prove it, specialize the evaluations of the rows on six coordinate directions as follows, using distinct $\lambda_i,\theta_i$:
$$
b_i^{(1)}=e_i,\quad b_i^{(2)}=\lambda_i e_i,\quad
b_i^{(3)}=\lambda_i^2 e_i,\quad
b_i^{(4)}=e_d,\quad b_i^{(5)}=\theta_i e_d,\quad
b_i^{(6)}=e_{\sigma(i)} \quad(i<d),
$$
where $\sigma$ is a cycle on $1,\ldots,d-1$; use the same first three prescriptions for $b_d$.

For $i\ne j$, the first three evaluations and the Vandermonde determinant force
$$
U_i e_j=a_{ij}e_j,\qquad R_j e_i=b_{ji}e_i.
$$
The fourth and fifth give $U_i e_d=a_{ij}e_d,\ R_j e_d=b_{ji}e_d$; hence these scalars depend only on $i$ and $j$, respectively. Evaluation six, first with $i=\sigma(j)$ and then $j=\sigma(i)$, forces the remaining self-columns to have the same scalar values. The $c_{ik}^j$ are uniquely determined by evaluation one. So the solution dimension is exactly $2(d-1)$, the scalar solutions which exist for every $B$. Upper semicontinuity proves the assertion generically.

Consequently $\delta_Dp_d$ modulo the span of $p_d$ is a scalar linear combination of the other cofactor rows. Subtracting an infinitesimal change adding multiples of the last row to the other rows realizes exactly these combinations, without changing $\delta_D\det B$. Therefore $E$ lies in the ideal generated by $p_d$.

The assertion holds for general row transformations as well. The union of the corresponding row loci is dense in $V(\det B)$: over the corank-one stratum the incidence of hyperplanes containing the left-kernel line is an irreducible projective bundle, dominant over the hyperplane parameter space by the height-two bound. Thus $E$ vanishes on the irreducible determinant hypersurface, and equal degrees give $E\in\mathbf C\det B$.

This proves nonvacuity of the one-dimensional test on a dense open in every $N\ge6$, $d\ge6$.

## 4. Why the prolongation condition cannot be dropped universally

There is a counterexample even with genuine rational markings and actual mixed-moment vanishing.

Use four base variables in binary blocks $u,v$. Take a cyclic bidiagonal $d\times d$ matrix with diagonal $\ell_i(u)$, cyclic superdiagonal $m_i(v)$, all factors distinct within their block and defined over $\mathbf Q$. Every cofactor is bihomogeneous: deleting one row and column from the cycle graph leaves paths with unique perfect matchings when present.

The pure cofactors include all products omitting one $\ell_i$, and likewise all products omitting one $m_i$. Binary interpolation shows that these span respectively **all** pure binary forms of degree $d-1$. Therefore $P$ is irrelevant-primary in four variables, and its GN quotient has socle degree $2c$, supported at bidegree $(c,c)$. Its top functional $\lambda_B$ is rational up to scalar. In particular the prolongation contains the entire space of binary sums $f(u)+g(v)$.

Now **fix** a smooth surface
$$
\Sigma:\quad f(u)+g(v)=0
$$
with both binary forms squarefree and split over $\mathbf Q$. Every rational functional supported on bidegree $(c,c)$ is realized, up to common scalar, by a rational combination of the $d^2$ grid lines on this fixed surface. Here is the rationality justification: the line at a pair of roots has functional proportional to evaluation at that pair by the complete-intersection period calculation. The sums of the lines in each row and column have zero primitive class. On either binary block the $d$ evaluations in degree $c=d-2$ have exactly one relation, defined over $\mathbf Q$ with all coefficients nonzero. The row and column identities therefore force the individual proportionality factors to be one common scalar times products of rational row and column weights. Interpolation proves the assertion.

Thus each $\lambda_B$ gives a genuine rational primitive divisor marking $b_B$ on this same $\Sigma$, with $I_{b_B}=P$. Choose fixed separated vertical products of degree $e+e$ and set
$$
X:\quad f(u)+g(v)+\sum M_iN_i=0.
$$
M75 gives genuine rational markings $a_B=Lb_B$ on this fixed smooth $X$, with
$$
I_{a_B}=J+P,\qquad \Phi((JI^2)_{s+d})=0.
$$
All the proposed hypotheses except the prolongation condition hold.

They need not yield **any** determinantal presentation of the marking. Indeed varying the $\ell_i$ together by $\mathrm{SL}_2(\mathbf Q)$ produces infinitely many projectively distinct $\lambda_B$: a finite orbit would give an invariant line in the nontrivial symmetric-power representation on the first binary block, which is impossible by Zariski density. M75 preserves distinctness.

But on the fixed $X$, the determinantal cycles of §2 have fixed degree and fixed nonzero primitive square. Their primitive projections lie in a fixed denominator lattice. The Hodge–Riemann form is definite on the real primitive $(n,n)$-space, up to its conventional sign, so only finitely many such lattice classes can occur. Pick one of the infinitely many $a_B$-lines outside this finite set.

This excludes even recognition by another matrix and another set of complementary factors of the specified degrees. It also excludes scheme-theoretic supports of the expected Hilbert–Burch-plus-$r$-factors form: saturation and the defining resolution would express $F$ as a linear combination of the row minors plus the chosen factors times complementary forms, which is precisely such a determinant presentation.

The counterexamples are themselves algebraic by the surface construction. They disprove universal **determinantal recognition**, not the Hodge conjecture or the possibility of some broader algebraicity theorem.
