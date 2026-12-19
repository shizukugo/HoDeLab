# IX.91a · McKay one-isometry symbols: a signed rank obstruction

Use the two equal signs in [IX.91](ix-mckay-symbol.md). The contraction is not the usual cohomological transform.
## 1. Statement and conventions

Write $V=\widetilde H(S,\mathbf Q)$ for the K3 Mukai space, with $(r,x,s)^2=x^2-2rs$, and $\widehat V=V\perp\mathbf Q\delta$, $\delta^2=-2$. Let $Z$ be the real positive period plane. For an FM autoequivalence kernel, $M$ denotes the map obtained by contracting its ordinary Mukai tensor by the Mukai form (IX.81 convention), **not** the usual cohomological transform. Thus $M=\Phi^H\circ\operatorname{diag}(-1,I,-1)$: on the outside axes the contractions by cup product and by the Mukai pairing differ by a minus sign. The latter diagonal operator reverses one positive direction and preserves the period plane. By [Huybrechts–Macrì–Stellari, Theorem 2](https://arxiv.org/pdf/0710.1645#page=2), $M$ is an integral Hodge isometry reversing orientation on positive four-spaces. It preserves orientation on $Z$, hence reverses orientation on the positive two-spaces of $Z^\perp\subset V_{\mathbf R}$.

I use the **corrected** McKay symbol from the separate character calculation: modulo scalars, for the negative character of $P-\operatorname{Ind}K$ it is
\[
 N=(M+M^{-1})\perp \alpha,\quad \alpha=\tfrac12\operatorname{tr} M,\qquad A=N-uu^*,\quad u=v\pm\delta/2,\quad v^2=-2.
\]
Here $x^*=(x,-)$; for the structure-sheaf leg $v=(1,0,1)$. The sign in front of $M+M^{-1}$ is **plus**. The main obstruction itself also works with its negative, by replacing $M$ by $-M$ and allowing arbitrary $\alpha$.

**Rank theorem.** Suppose $M$ is any integral Hodge isometry as above, $m=\operatorname{tr}(M^2)$ on all 24 dimensions. Let $N=(M+M^{-1})\perp\alpha$ with *any real* $\alpha$, and $A$ self-adjoint with $(A-N)Z=0$ and $\operatorname{rank}(A-N)\le s$. If
\[
                         m+s\le-4,                                      \tag{1}
\]
then $A$ cannot contain a nondegenerate 21-space of signature $(2,19)$ containing $Z$ on which a cubic
\[
 F=X^3-3X\pm1\quad\text{or}\quad F=X^3-\epsilon X^2-2X+\epsilon,\quad \epsilon=\pm1,                 \tag{2}
\]
acts by $F(A)=0$, with each root of multiplicity seven. This is required for a rational seven-space over the indicated real field. The perturbation can have **mixed signs** and need not be a sum of root terms. No discriminant assumption, no bound on the Picard rank and no geometric automorphism assumption enter the theorem. It is enough that the active eigenvalue of the seven-space be the period eigenvalue of $M+M^{-1}$. In fact, for a rational $A$ with period eigenvalue a root of $F$, a different active place on that space would put a negative seven-space and a positive period plane at the same root, forcing multiplicity at least nine at all three roots, impossible in 25 dimensions.

For a projective K3 the list (2) exhausts the *cubic* period eigenvalues of $M+M^{-1}$. Indeed $M$ preserves the integral transcendental lattice. On its realification it preserves the positive period plane and its negative-definite perpendicular, so all conjugates of the period eigenvalue $z$ of $M$ have modulus one. Such an algebraic integer is a root of unity: the monic polynomials formed from all conjugates of its positive powers have bounded integral coefficients, so the powers take finitely many values. For a cubic $z+z^{-1}$ the cyclotomic degree is six, giving orders $7,14,9,18$, respectively the two seven and two nine signs. This observation concerns the one-isometry symbol; it does not constrain arbitrary kernels.

## 2. Immediate applications to the requested traces

For the rank-one formula, $h=(v,Mv)$ and $\chi=27+m-2h$. If $h>0$ and gluing costs at least $h-1$ first Exts, then $\chi+2\operatorname{ext}^1\le20$ forces $m\le-5$. For $h\le0$ even $\chi\le20$ gives $m\le-7$. Thus (1) holds for $s=1$ in either case. A special gluing with positive $h$ and fewer first Exts than the asserted cost would require its own argument.

Here is a short version for a prescribed 18-dimensional primitive summand. On its six-dimensional orthogonal complement $L$ the signature is $(2,4)$ and the isometry reverses positive orientation. Section 3 shows
\[
                        \operatorname{tr}(M^2|_L)\ge -2.                  \tag{3}
\]
On $\Phi_9^3$ the square trace is zero. Hence neither $-6$ nor $-5$ on $L$ is possible, even before imposing the characteristic polynomial of the perturbation. This applies to A1 with the concurrent-line Gram matrix $J_4-3I$, to B, and to A2 with its nontrivial action on the order-three invariant lattice; see [Artebani–Comparin–Valdés, Theorem 0.1, Table 1 and Examples 3.1–3.3](https://arxiv.org/pdf/1904.02045#page=2). On a Picard jump the same short argument applies if the 18-summand is retained. If it is mixed with the algebraic corrections one uses the rank theorem instead.

For $\Phi_7^3$ or $\Phi_{14}^3$ the square trace is $-3$, so only equality in (3) survives. Then $M|_L$ has positive $+1,-1$ lines and a negative definite $\Phi_4^2$ block. Thus $N$ has a negative four-dimensional kernel, and a rank-one change leaves at least three of those negative directions in $\ker A$. They must lie in the perpendicular of the cubic seven-space since $F(0)\ne0$. This perpendicular has signature $(2,2)$, impossible. No restriction on the sign or the vector of this rank-one change was needed.

## 3. Orientation and spectral bookkeeping

Put $T=M+M^{-1}$. On $Z^\perp$ decompose $M$ by real spectral clusters closed under inversion. These are orthogonal and nondegenerate, since the adjoint is the inverse, including on generalized eigenspaces. The clusters of positive real eigenvalues and of negative real eigenvalues have positive indices $p_+,p_-$. The orientation character on this complement is $(-1)^{p_-}$. Indeed on a cluster avoiding the negative real axis the principal real powers $M^t$ join $I$ to $M$ through isometries: use the principal logarithm on its generalized eigenspaces and $\log(M^{-1})=-\log M$. On the negative real cluster apply this argument to $-M$ and then use $-I$. The nonreal part has even positive index: multiplication by $i$ on the upper and $-i$ on the lower generalized eigenspaces gives an orthogonal complex structure. Because $p_-$ is odd and exactly two positive directions are available, $p_-=p_+=1$ and the nonreal part here is negative definite. In particular it is semisimple with eigenvalues on the unit circle. No off-circle nonreal quartet is possible.

Consequently all roots of $T$ are real, and there is at least one $\ge2$ and one $\le-2$, counted on the complement of the period constituent. For any such invariant $n$-space of signature $(2,n-2)$ with orientation reversal,
\[
                  \operatorname{tr} M^2=\tfrac12\operatorname{tr}T^2-n\ge4-n.
\]
Equality needs one $T$-root at each endpoint and all others zero, yielding precisely the structure used for (3). Globally $m+24=\tfrac12\operatorname{tr}T^2$.

Suppose a seven-space as in §1 exists. Let $J$ be the multiplicity in $M$ of the primitive cyclotomic factor determined by the period root. Its contribution to $T$ is $F^{2J}$. We have $1\le J\le3$ by the two real clusters, and $s\ge7-2J$ by comparing the nullities at a cubic root distinct from $\alpha$. All $T$-roots in $(-2,2)$ are semisimple. Put $b=1$ if $\det M=-1$, $b=0$ otherwise. Then
\[
 \det(X-T)=F(X)^{2J}(X^2-4)^b H(X)^2,\qquad H\in\mathbf Z[X]\text{ monic},\quad \ell=\deg H=12-3J-b.       \tag{4}
\]
Indeed non-endpoint roots come in reciprocal pairs for $M$, and the multiplicities of $+1$ and $-1$ in $M$ have the same parity $b$. The remaining monic square root has integral coefficients by Galois invariance and integrality. $H$ has no root of $F$.

Let $D$ be the sum of squares of the roots of $H$ with multiplicity, $u$ their number after omitting zeros. Since their nonzero product is a nonzero integer up to sign, $D\ge u$ by AM–GM. The three roots of $F$ have square sum $c=6$ for nine and $c=5$ for seven. From (1),
\[
         D\le 20-cJ-s-4b\le20-5J-s-4b.                              \tag{5}
\]
There is also a *lower* bound on $u$. The $2(\ell-u)$ zero directions of $T$ are negative definite, since they come from $M$ eigenvalues $\pm i$ off the period. At least $2(\ell-u)-s$ remain in $\ker A$. These are perpendicular to the proposed seven-space, whose perpendicular has negative index two. Thus
\[
                 u\ge \ell-1-\lfloor s/2\rfloor.                    \tag{6}
\]

## 4. Disposing of the determinant and low-trace exceptions

If $b=0$, $H$ has a root $\ge2$ and another $\le-2$. Hence $D\ge8$; (5) and $s\ge7-2J$ leave only $J=1$, $s=5,6,7$. In these three cases the upper bounds on $D$ are $10,9,8$, and (6) gives $u\ge6,5,5$ respectively. The last case is impossible immediately. In the first two the nonzero squared product is at most
\[
                     16\left(\frac{D-8}{u-2}\right)^{u-2}.
\]
This is AM–GM with two coordinates constrained to be at least four: they must both be four at a maximum, since all remaining coordinates sum to at most two. The bound is $<1$ except possibly $D=10,u=6$, where equality one requires squared roots $4,4,1/2,1/2,1/2,1/2$. A rational nonintegral square of an algebraic integer is impossible. This excludes $b=0$.

For $b=1$ equations (5)–(6) give
\[
                0\le D-u\le6-2J-\lceil s/2\rceil .                 \tag{7}
\]
Thus $J=3$ is already excluded. For $J=2$ we have $s=3,4$ and $D=u$, so all nonzero roots of $H$ are $\pm1$. For $J=1$ we have $5\le s\le8$; the same conclusion holds at $s=7,8$. At $s=5,6$ we have $D-u\le1$, and respectively $D\le6,u\ge5$ or $D\le5,u\ge4$. A root of absolute value at least two would bound the nonzero squared product by $4((D-4)/(u-1))^{u-1}<1$, again by constrained AM–GM. So all roots are strictly inside $(-2,2)$.

In the latter cases the only possible departure from $0,\pm1$ is a **single** conjugate pair from $X^2\pm X-1$. Here are the details. For any root $t$ inside this interval all conjugates are inside too. The roots of $z^2-tz+1$ are algebraic integers, all conjugates on the unit circle, hence roots of unity by the argument of §1. For a nonzero $t$ from a primitive $n$th root, put $k=\varphi(n)/2$ and $n'=n/\gcd(2,n)$. Its conjugate square sum is
\[
   2k+\mu(n')\,\frac{\varphi(n)}{\varphi(n')}.
\]
Indeed sum $2+z^2+z^{-2}$ over inverse pairs; the sum of primitive $n'$th roots is $\mu(n')$ by inclusion-exclusion. The ratio is at most two, and is one if $k=3$ (otherwise $4\mid n$ with $\varphi(n)=6$, impossible). Hence the excess over $k$ is at least two for $k\ge3$. Each irreducible factor individually has nonnegative excess by AM–GM. If $k=2$, the monic quadratic $X^2+dX+e$ must have $|e|=1$ and $d^2-2e\le3$; distinct real irrational roots leave only $d=\pm1,e=-1$. Each such factor costs one excess, proving the assertion.

## 5. A quadratic inertia comparison, independent of the signs

Write $t_1<t_2<t_3$ for the roots of $F$. In each of (2), $t_1<-1<1<t_3$ by evaluation at $-1,1$ (or directly by the cosines). Let $r$ count the roots of $H$ outside $[t_1,t_3]$. From §4 we have $r=0$ except possibly for $J=1,s=5,6$, when $r\le1$ because one root of either golden pair has absolute value $<1$. All remaining $M$ spectra are semisimple, with the two $T$ endpoints $\pm2$ simple positive lines and every $H$-direction negative.

Choose $a$ just above $t_1$ and $d$ just below $t_3$, so $a<t_2<d$ and no $H$-root is crossed. Set $\phi(X)=(X-a)(d-X)$. For any $x\in\ker(A-N)$,
\[
                     (x,\phi(A)x)=(x,\phi(N)x)
\]
because $(x,A^2x)=(Ax,Ax)$ and $Ax=Nx$. These quadratic forms therefore have positive indices differing by at most $s$: intersect a maximal positive subspace with this common subspace of codimension at most $s$. Only self-adjointness and the rank matter, not the inertia of the correction.

Let $I=1$ if the active place is an extreme root, $0$ otherwise. The positive index of the first form on the required seven-space is $14-2I+2(1-I)=16-4I$: the extreme eigenvalues reverse the sign and the central one preserves it. For the second form the original $F$-part contributes $4J-2I+2(1-I)$, the positive endpoints contribute zero, the $H$-part contributes $2r$ and the $\delta$-line at most one. We obtain
\[
                         s+4J+2r\ge13.                              \tag{8}
\]
But $J=2$ gives at most $4+8=12$; $J=1,s\le6$ gives at most $6+4+2=12$; $J=1,s\ge7$ gives at most $8+4=12$. This proves the rank theorem.

## 6. When does a multi-leg construction meet (1)?

This is a numerical condition, **not** an assertion that all possible cones satisfy it. For the corrected $\alpha=\operatorname{tr} M/2$, consider the symbol
\[
       A=N-\sum_{i=1}^s\sigma_i u_i u_i^*,\qquad u_i=v_i+\eta_i\delta/2,
       \quad v_i^2=-2,\quad \eta_i,\sigma_i\in\{1,-1\}.
\]
Use $h_i=(v_i,Mv_i)$, $c_{ij}=(v_i,v_j)$. If this is a character in the normalization of IX.75 §3, then
\[
 \chi=24+m+3s-2\sum_i\sigma_i h_i+
              \sum_{i<j}\sigma_i\sigma_j c_{ij}(c_{ij}-\eta_i\eta_j).    \tag{9}
\]
Indeed the character square is $(\operatorname{tr}A^2-(\operatorname{tr}A)^2/25)/2$, unchanged by scalar shifts. This identity follows on fourth classes by IX.75 §2, and on the unit/point and degree-two/six pairs by $\Psi(1)=\alpha_0^2/2$, $\Psi(\mathrm{pt})=\beta^2$, $\Psi(x)=\alpha_0x$, $\Psi(q_Xx)=\beta x$, $(\alpha_0,\beta)=-1$. The $N$-square is $24+m$ since $\operatorname{tr}N=5\operatorname{tr} M/2$. The cross with $u_i$ uses $(u_i,Nu_i)=2h_i-\operatorname{tr} M/4$ and $(u_i,u_i)=-5/2$; the two-leg cross uses $(u_i,u_j)=c_{ij}-\eta_i\eta_j/2$. This gives (9).

For example, if the last sum is nonnegative and $\operatorname{ext}^1\ge\sum_i\sigma_i h_i-s$, the bound $\chi+2\operatorname{ext}^1\le20$ implies (1). The sum is nonnegative for equal $\sigma_i$ and integral $v_i$; it vanishes for pairwise orthogonal legs. For an independent star $B\xrightarrow f D\to C\xrightarrow p B[1]$ with one end simple and the other a direct sum of $s$ mutually Hom-orthogonal simple objects, $\operatorname{Ext}^1(D,B)=0$ and $\dim\operatorname{Hom}(B,D)=\sum_i\sigma_i h_i$, this Ext bound is automatic. Namely $g\mapsto j[1]g[1]p$ for $j:D\to C$ injects $\operatorname{Hom}(B,D)/(f\operatorname{End} B+\operatorname{End}D\,f)$ into $\operatorname{Ext}^1(C,C)$. If the composition vanishes, exactness gives $jg=uf$ for $u:D\to C$, and $u$ lifts to $\operatorname{End}D$ by the assumed vanishing; applying exactness once more gives the quotient asserted. The denominator has dimension at most $s$ by the scalar relation. This is conditional on the stated Hom and Ext hypotheses, with no claim that a proposed equivariant kernel has them. Mixed-sign negative cross terms, more efficient gluings, non-isometric summands or a different obstruction criterion are not excluded unless (1) holds independently.

## 7. Independent one-leg check without using the orientation theorem

For conductor nine only, keep the prescribed $\Phi_9^3$ or $\Phi_{18}^3$ and assume $v\in L$, $h\ge1$, $m\le-5$, using the corrected plus sign. Write $a=\operatorname{tr}(M|_L)$, $\alpha=a/2$. Here $m$ is also the square trace on $L$. This check requires only the cubic characteristic factor on $L\perp\mathbf Q\delta$, not the final signature. In either determinant case the traces on this seven-block are
\[
 \operatorname{tr} A=(5a+5)/2,\qquad
 \operatorname{tr} A^2=2m+12+\alpha^2-4h+\alpha+25/4.
\]
If $\det M|_L=1$, write $\det(X-T|_L)=D^2$ with $D$ monic cubic of root sum $a$, square sum $m+6$. Each root of $D$ has at least its multiplicity in $D$ surviving the rank-one determinant formula: $D(T)=0$ by Cayley–Hamilton applied to $\det(z-M|_L)=z^3D(z+z^{-1})$. Since $D=F$ would require $m=0$, divisibility forces $\det(X-A)=DF(X)(X-(3a+5)/2)$ on this block. Traces therefore give $4h=m-2a^2-7a\le-5+49/8<4$, impossible.

If $\det M|_L=-1$, then $\det(X-T|_L)=(X^2-4)D^2$ with $D=X^2-aX+(a^2-2-m)/2$. Its two roots are nonreal since $m\le-5$. Their real four-space has signature $(2,2)$ (conjugate generalized eigenspaces of a self-adjoint operator with nonreal eigenvalues are mutually orthogonal and have equal complex dimension). Thus the two $T$-endpoint lines are negative. Now the same determinant formula gives $\det(X-A)=DFR$, with
\[
 R=X^2-(3a+5)X/2+(2a^2+7a-4-m+4h)/2
\]
by the traces. Writing $v_+$ for the projection to the $T=2$ line, evaluation at $2$ gives
\[
 F(2)R(2)=4(2-\alpha)D(2)(v_+,v_+).
\]
But $2R(2)=2a^2+a-6-m+4h>0$ for integer $a$, so $\alpha>2$. Evaluation at $\alpha$ gives $F(\alpha)R(\alpha)=-(\alpha^2-4)D(\alpha)/2<0$, impossible since $F(\alpha)>0$ and $2R(\alpha)=a^2+9a/2-4-m+4h>0$. These evaluations follow from $\det(X-A)=\det(X-N)(1+(u,(X-N)^{-1}u))$ after cancelling $D$, so also hold at coinciding poles by polynomial continuation. This excludes even the orientation-free positive-$h$ lattice search at the requested traces.
