# IX.87a · Contact ranks, two mixed branches, and split sums of planes

This also audits [IX.85b](ix-contact-ranks.md). The complementary [quartic proof](../proofs/ix-split-quartic.md) retains the eight-dimensional correction.
All period ranks and codimensions are in the **full affine space of equations** over $\mathbf C$. A general rational marking means a rational point of the indicated space outside a proper complex algebraic subset. Very-general assertions exclude countably many proper Hodge loci, locally analytic for a germ. The minimum codimension is the minimum over reduced branches through the specified point.

* The contact-ranks note's one-surface, transverse two-surface and low-rank arguments withstand review (§1). For the optional nontransverse mixed marking I obtain **single rank 247, minimum actual codimension 255, and also a branch of codimension 256** (§§2–4). The single-marking obstruction used here is quartic in the period potential, not the ordinary second-order obstruction.
* For a general sum of three completely split forms of degree $d\ge6$ in six variables, **one** general rational combination of the $d^3$ planes cuts out precisely the smooth split-sum germ. Its affine dimension is $15d+3$ and the very general primitive Hodge dimension is $(d-1)^3$. For $d\ge7$ no numerical minor is needed (§5).
* For the cyclic sextic specialization with third product $w^6-l^6$, the general single rank drops from **369 to 365**, or to **240** in the common blind space. In the rank-365 case the smooth split germ remains the unique maximum-dimensional branch, of codimension **369**. The support of the tangent cone is the split tangent. Any other reduced branch has codimension at least **374**. In the blind case the split germ is still a branch; I do not claim it has maximal dimension there (§§6–9).

These are calculations with the algebraic markings themselves, not a general variational Hodge conjecture. For the pole and tangent convention see research/proofs/iv-period-square.md, PS1–3. See also [Movasati–Sertöz §2](https://arxiv.org/html/1908.03221#S2), [Villaflor Loyola, Theorems 1–2](https://arxiv.org/html/1812.03964v4#Thmthm1) for complete intersections, [Duque Franco–Villaflor Loyola §§2–4](https://arxiv.org/html/2312.17222v4#S2) for period ideals, second order and joins, and [Kloosterman](https://arxiv.org/html/2401.10775v1#S1) for the distinction between simultaneous and single germs for a pair of linear cycles. The split families below need not be joins in disjoint variables. The coupled quartic argument in §§7–9 incorporates the concurrent-family and tangent-direction argument of the main calculation; the chart residue formula and finite-field data here give an independent computation.

## 1. Referee notes on the contact calculation

1. The generator bound in §1 of the contact note uses **sheaf** generation. A higher row must become redundant on every stalk, hence the syzygies projected to it have no common projective zero. Minimality requires at least five positive entries. In the forced $6\times5$ case the minimum omitted degree is five, every selected degree in that minor is one, and there would be only one generator of degree at most five. This is impossible. The cofactor assertion for a generator of degree above six should indeed use the kernel-line divisor argument, not just degree-six differentiation. The complement of the corank-one open in the threefold is finite; localization preserves the dimension-two cycles. The Artin reduction has socle eight, hence its first half is bounded by the four-variable polynomial ring and the second by symmetry. No Lefschetz assumption is needed.
2. In the partition case the binary common ideal and rank follow by reducing a relation on the complementary products modulo each factor separately. The tangent family gives the whole common kernel, so a slice and independent period equations give equality of **schemes**. In the scroll–Bordiga mixed $012$ versus $123$ case the four cubics span binary degree three: with $x=w_0,y=w_3,a=w_1w_2,c=w_4w_5$ they are $xa,yc,ya,xc$, and coprime quadrics have no linear syzygy. The common quotient ends in degree five. Thus the individual middle forms, of ranks 93 and 150, pull back from a surjective map to their direct sum. Every combination with both coefficients nonzero gives rank and actual codimension 243. The persistent-class test by multiplication with the opposite minors is valid. It does not use the modular certificate for the different common-partition and rank-190 examples. In that certificate the socle systems need only be normalized up to one scalar per packet; a finite-field moment vector need not be a rational Betti marking. For the blind upper bound 190 the three additional radical vectors are independent by their $z^4$ parts modulo $A$, also if one packet is zero.
3. For the low-rank examples the **reduced tangent cone**, not just arcs lifting arbitrary tangent vectors to order two, suffices. In the separated witness, with $p=z-qA$, $18\mu$ on binary degree ten and external degree eight has moments $(j-5)q^j$ for $j\le4$, zero at 5, and $(j-5)q^{j-6}$ for $j\ge6$, times the external trace. On multiplying by $p^3$ only the input exponents 3 and 4 survive, with coefficients $1-q^6$ and $-q(1-q^6)$. This gives exactly the three triangular layers of the note. For the last layer the equations $2xy-qx^2=y^2-2qxy=0$ have no nonzero solution; in the middle layer a nonzero fifth-power binomial with both terms present is squarefree and a single pure fifth power cannot contain $p$. For the blind middle layer the first two tests already give $2a xy=0$ and $a x^2-b' y^2=0$; the last layer has coefficient $2a$. The monomial square lists use isolation only from the current and **later** rows. Their layer counts are $2+3\cdot5+2\cdot5=27$, $2+3\cdot7+2\cdot6=35$, $1+2\cdot7+6=21$, and $1+2\cdot4+4=13$, respectively. The openness step must pass from the monomial Artin ring to smooth separated data before discussing periods, as in the note. The projective dimension argument then gives $62\to\ge89$, $71\to\ge106$, blind $122\to\ge143$ (joint $132\to\ge153$), and blind $62\to\ge75$ on **every** branch. These are bounds, not assertions of exact codimension.

## 2. The 247 marking: a curve with two factorizations

Now $S=\mathbf C[X_0,\ldots,X_3,l,z]$, $V=S_6$, $w_i=z-\zeta^i l$, $\zeta=\exp(\pi i/3)$. Put
\[
 x=w_0,\quad y=w_3,\quad a=w_1w_2=xy+\kappa(x^2-y^2),\quad c=w_4w_5=xy-\kappa(x^2-y^2),\quad \kappa=i\sqrt3/4.
\]
Take general base-variable data: two quadrics $f=(f_1,f_2)^t$, a $4\times3$ linear matrix $B$ with signed maximal-minor vector $r$, and a $2\times4$ linear matrix $M$. Set
\[
 F=f^tMr+z^6-l^6,\qquad U_0=\begin{pmatrix}P&R'\\ S'&Q\end{pmatrix}=\binom{a}{c}(x\ y).
\]
The markings are the primitive parts of $(f,P)$ and $(r,R')$ on $F$, i.e. the two blocks $012$ and $123$. Denote their individual Hodge germs by $Y_1,Y_2$. The first is the local image of $f^th+PQ$, the second of $r^tH+R'S'$, at $h=Mr$, $H=M^tf$, varying all entries independently in **six** variables. These maps are submersions onto smooth germs of codimensions 106 and 150 by the individual CI and determinant proofs. Specifically their differential ideals are $I_1=(f,h,P,Q)$ and $I_2=(\operatorname{cof}[B\mid H],R',S')$. Each middle quotient has a perfect pairing by its period functional. The other cofactors besides $r$ in $I_2$ belong to $(f)$ at the centre.

Write $K_i=(I_i)_6$, $K=K_1\cap K_2$, $R=S/(f,r)$, $\mathfrak b=(x,y)$, $D=R/\mathfrak b$. Transversality, avoidance of $l=0$ on the base intersection, and the tensor product of the Koszul and Hilbert–Burch resolutions give
\[
 H_R(t)=\frac{1+4t+8t^2+8t^3+3t^4}{(1-t)^2},\qquad H_D(t)=(1-t)^2H_R(t).
\]
In particular $R$ is free over the binary polynomial ring. Since $xa,yc,ya,xc$ span all binary cubics,
\[
 E=V/(K_1+K_2)=(R/\mathfrak b^3)_6=\operatorname{Sym}^2\langle x,y\rangle\otimes D_4,\qquad \dim E=9,\qquad \operatorname{codim}K=247.
\]
Use $A=D_2$, $W=D_4$ (dimensions 8,3).

The incidence equating the two parametrizations pulls back $Y_1\cap Y_2$ by a smooth map of constant relative dimension, also on tangent spaces. For nearby $f,B$, the degree-six image of the $(h,H)$ variables in the difference is exactly $(f,r)_6$ of constant dimension. Thus, up to smooth variables, the equations are
\[
                  \det U=0\quad\text{in }R_6,\qquad U=\begin{pmatrix}P&R'\\ S'&Q\end{pmatrix}\in\operatorname{Mat}_2(R_3),
\]
with $R$ varying with $f,B$. All graded spaces here are vector bundles locally. Their dimensions at degrees $1,2,3,6$ are $6,19,40,112$. The matrix part of the linearized kernel has dimension $160-(112-9)=57$.

**An actual family.** Factor $U$ as a column of quadrics times a row of linear forms on this moving curve. The differential has rank $2\cdot19+2\cdot6-1=49$: if the product derivative is zero, cancellation of $a$ gives $y\dot x=x\dot y$, hence just scalar rescaling by regularity of $x,y$. Then both quadric derivatives are forced. Thus a smooth incidence slice has tangent dimension only eight less than the full incidence tangent. Projecting to equations loses at most the relative dimension of the two submersions. There is a smooth subgerm of dimension at least $\dim K-8=207$ in the joint locus, hence in every single-combination locus.

**Second-order incompatibility.** On the common tangent, the difference of two second-order lifts to the individual germs gives a well-defined quadratic map $O:K\to E$ (take coefficients, not second derivatives). On the incidence tangent it is, up to sign, $\det\dot U\bmod\mathfrak b^3$. Indeed $\det U_0=0$ identically; in the moving ring the first derivative is a section of the subbundle $(\mathfrak b^3 R)_6$ vanishing at the centre, so its derivative still belongs to that subspace. This also follows by using free binary bases throughout. Linear corrections to $U$ only add elements of the same subspace.

Choose linear forms $u=x-\kappa y,v=-\kappa x,p=x+\kappa y,q=\kappa x$. Then $yu-xv=a$, $yp-xq=c$, $e=uq-vp=2\kappa x^2$. Freeness over the binary ring and the three linear syzygies on the four independent cubics give
\[
 \dot U\equiv\binom{\alpha}{\gamma}(x\ y)+T\begin{pmatrix}u&v\\p&q\end{pmatrix}\pmod{\mathfrak b^2},\quad
 O= -c\otimes T\alpha+a\otimes T\gamma+e\otimes T^2,\qquad \alpha,\gamma,T\in A.                 \tag{1}
\]
Indeed no constant-binary term can occur, and the three displayed linear syzygies are independent and span (dimension $4\cdot2-5$). Every triple in $A^3$ occurs: lift the three coefficients to quadrics and use the exact syzygies. In particular dimension computations with (1) on $A^3$ apply on $K$ by pulling back to the incidence tangent, with the appropriate free variables. The three binary quadrics $a,c,e$ are a basis.

## 3. Eliminating the two Morse normal spaces

On a sextic the holomorphic period potential $\phi_i(G)=\int_{\alpha_i}\operatorname{Res}(\Omega/G)$ has critical scheme the marked period scheme: its first derivatives are the pole-two equations, its value follows by Euler, and lower tests add nothing. It vanishes with its differential on $Y_i$. Its Hessian gives a nonsingular form $H_i$ on $V/K_i$. Put $\pi_i:V/K_i\to E$ and
\[
 G_i=\pi_i H_i^{-1}\pi_i^*:E^*\to E,\qquad G(s)=G_1+s^{-1}G_2.
\]
For $s\ne0$, the Hessian of $\phi_1+s\phi_2$ has kernel exactly $K$ iff $G(s)$ is invertible. Indeed $V/K$ is the kernel of $\delta=\pi_1-\pi_2$ on $(V/K_1)\oplus(V/K_2)$; the orthogonal complement for $H=H_1\oplus sH_2$ is $H^{-1}\delta^*E^*$ and $\delta H^{-1}\delta^*=G(s)$.

When invertible, solve the 247 normal gradient equations analytically. The remaining potential on $K$ starts in degree four with
\[
                         \tfrac12\langle G(s)^{-1}O,O\rangle .                  \tag{2}
\]
Here is the jet justification. Use local defining maps for $Y_i$ with linear part the quotient map. Each $\phi_i$ is quadratic in these defining functions with analytic coefficients, constant matrix $H_i/2$ at the centre. For a first-order vector in $K$, after arbitrary quadratic correction the two degree-two errors run over a translate of $\ker\delta$ with difference $\pm O$. Solving the normal gradient to order two takes the unique $H$-stationary value there, namely the vector $\pm H^{-1}\delta^*G(s)^{-1}O$. Substitution gives (2). In particular the ordinary second-order period obstruction on the common tangent vanishes for this single marking; the **gradient** of (2) is the next test.

### The first inverse form and the net of quadrics

Let $C_0=\mathbf C[X_0,\ldots,X_3]/(f,h)|_{x=y=0}$, meaning reduction of all four equations modulo $(x,y)$. It is a $(2,2,4,4)$ complete intersection for general data. Indeed the two base curves $(f)$ and $(r)$ in $\mathbf P^3$ are disjoint generally and the two sections $Mr$ have no common zero on the first. The filtered ring $S/I_1$ has associated graded $C_0\otimes T_0$, $T_0=\mathbf C[x,y]/(xa,yc)$, by homogeneous freeness before imposing the cubics. In middle degree the orthogonal of filtration $\ge3$ is filtration $\ge2$ by symmetry and vanishing of binary degrees above four. Its middle subquotient pairing is the tensor of the degree-four pairing on $C_0$ with degree two on $T_0$. Thus $G_1$ is the tensor of the inverse binary form with the inverse middle form on $C_0$ restricted to $W^*\subset (C_0)_4^*$, up to an overall nonzero scalar. Indeed $E$ is a quotient entirely of filtration two, and the trace-duals of its functionals are in filtration $\ge2$.

For general data this restriction is nonsingular. The first three signed maximal minors $d_j$ of $[B\mid M^t]$ modulo $(x,y)$ satisfy $B(d_1,d_2,d_3)^t=0$ in $C_0$ by the cofactor identity. Hence every $r_i$ kills each $d_j$ there by Cramer's rule. They lie in the orthogonal of the kernel of $(C_0)_4\to W$, and their images span $W$ by the small certificate below. This proves nonsingularity. We also use that the net $m_b(u,v)=b(uv)$ on $A$, $b\in W^*$, has **smooth octic discriminant** in $\mathbf P(W^*)$.

Here and below a pivot product means the product of the unnormalized pivots, scanning columns left to right, taking the first available nonzero row, interchanging it with the next pivot row, and eliminating below (no row-swap signs). Exponent tuples are lexicographic ascending. All finite-field calculations use $p=65521$; a stream with seed $s$ returns $(s\leftarrow48271s\bmod2147483647)\bmod p$ each time. The following is exact pseudocode for the net certificate.

~~~
Seed 31. Generate B (4 by 3), M^t (4 by 2), then f1,f2, in four variables,
row-major entries, coefficients in exponent order. Use unsigned deleted minors
for the following spans and for the determinant diagnostic only.
In degree 4, rows: f_i times all quadrics, r_j times all linear forms.
Take the right kernel basis b_1,b_2,b_3 with each free variable successively 1
and the others 0 (leftmost pivots). Basis of A: nonpivot degree-2 monomials
for the rows f1,f2. Form the 8 by 8 matrices m_b in that basis.
det( b_i(d_j) ) = 31827,      det(m_bi) = 22203,17851,42458.
Interpolate H=det(sum u_i m_bi) in degree 8 from (i,j,1), i+j<=8, i,j>=0.
Rows in degree 19: each of the three partials times all degree-12 monomials.
273 by 210 matrix: rank 210, pivot product 47671.
~~~

Interpolation is unisolvent by successive horizontal lines. The last rank excludes a common projective gradient zero. These open conditions lift to characteristic zero: the quotient dimensions are fixed on the expected-height open (the displayed row ranks are maximal, or use the resolutions), with bases obtained by inverting pivot minors. Arbitrary four-variable data are reductions of the five-variable data. Smoothness and the other general-position conditions meet these nonempty opens by irreducibility.

## 4. Exact codimensions and two algebraic branches

Since $G_1$ is nonsingular, $G(s)$ is invertible for general $s$, proving single rank 247 without a large period matrix. To bound the critical cone of (2) from above in dimension it suffices to specialize $s^{-1}=0$: use projective upper semicontinuity on the space of directions in $K$. This is a specialization of the **inverse-form calculation**, not the assertion that a Hessian at a single-packet marking has rank 247.

Let $d_0=x^2-y^2$, $b_0=xy$. In the binary trace form on $(T_0)_2$, $b_0$ is orthogonal to $a,c$, hence to $b_0,d_0$, by multiplying $xa,yc$ by $y,x$. Its pairing with $e$ is nonzero by perfection, and $d_0$ has nonzero square. Changing $e$ by a combination of $d_0,b_0$ makes it orthogonal to $d_0$ and isotropic. This basis change in (1) amounts to an invertible change of $\alpha,\gamma$ and adding multiples of $T$. The limiting quartic is therefore, up to nonzero scalings,
\[
       h(T\alpha,T\alpha)+h(T^2,T\gamma),                     \tag{3}
\]
where $h$ is a nonsingular symmetric form on $W$.

For $T\in A$ let $M_T:A\to W$ be multiplication by $T$. At $T=0$ the critical locus has the full 16-dimensional $(\alpha,\gamma)$ space. If $M_T$ is onto, differentiation in $\alpha,\gamma,T$ successively requires $T\alpha=T^2=T\gamma=0$. Here $T^2=0$ has local codimension three by its derivative, so this part has dimension at most $5+5+5=15$.

If $T\ne0$ and $M_T$ is not onto, some nonzero $b$ has $m_b T=0$. Smoothness of the octic implies rank exactly seven for the singular matrices of the net, and $T^2\ne0$ (the determinant differential is proportional to evaluation on the square of its kernel vector). The octic contains no line, hence $\operatorname{rank}M_T=2$ and such $T$ have affine dimension at most two. The $\alpha$ derivative imposes at least one linear condition since a two-plane is not totally isotropic in $W$. The $T$ derivative, with $T,\alpha$ fixed, has coefficient on $\gamma$ equal to $m_{h(T^2,-)}+2 M_T^t h M_T$, of rank at least $7-2=5$. This part has dimension at most $2+7+3=12$. Thus the critical cone has codimension eight, and for general $s$ the bound of at least eight persists. The initial gradient equations bound the reduced tangent cone. With §2 this gives
\[
 \boxed{c_{\min}(\alpha_1+s\alpha_2)=c_{\min}(Y_1\cap Y_2)=247+8=255.}
\]
The factored family supplies a smooth reduced branch of dimension 207 through the centre: take an immersion slice in its projection, which has just attained the dimension bound. Smoothness of the **entire** marked scheme at the centre is false.

There is also an actual codimension-256 branch. Choose $T\ne0$ with $T^2=0$ and $M_T$ onto: three quadrics in $\mathbf P^7$ have a common locus of dimension at least four and the bad set has dimension at most one. In (1) take $\alpha=\gamma=0$. The derivative of $O$ is onto $E$ at this zero, by the three independent binary coefficients and the surjection from the incidence tangent. For clarity, present the joint locus by the two individual submersive systems, eliminate 247 independent equations, and write the remaining nine on $K$. Their quadratic part is $O$ up to invertible linear change: the obstruction to the second-order correction is exactly the difference of lifts in $E$. Substitute $v=t v'$ and divide by $t^2$. The implicit function theorem at this direction gives arcs of the joint locus with the nine equations independent for $t\ne0$. At these points the two individual tangents are transverse, so the combined Hessian has rank 256 for every nonzero relative coefficient and the single scheme equals the smooth joint germ there. Hence a reduced branch through the centre of codimension 256, distinct from the one of codimension 255, occurs in both loci. To see the branch assertion directly, use the finite local irreducible decomposition at the centre and the smooth points on these arcs; the two localized germs agree on an open piece of such a component, hence on the component. This does not exclude further smaller components.

**Persistent classes.** At a very general central point the original two packets exhaust by IX.85 (the union ideal is generated in degree five, and there are only transverse intersections away from $l=0$). On both just-constructed branches the very general primitive rank is exactly two. In fact the tangent to the factored family includes $P r_i,Q r_i$ and $R'f_j L,S'f_j L$ for any linear $L$. For instance vary $Q$ by $r_i$ and the opposite $H_i$ by $P$; the restriction to the curve is unchanged. The same directions belong to the limiting joint tangent along the transverse arc: this limit on $K$ is the kernel of $dO$ at its initial vector, and these directions have zero matrix variation on the curve. Hence a persistent vector's period kills their products with $S_6$. For the first packet pick $r_i$ nonzero in the first cofactor ring modulo $l$, possible because its socle is eight whereas imposing all $r_i$ leaves socle at most four. Pair it to the socle by degree five and use the spare binary linear factor. The second packet dies on $r_i$ and the first binary functional is forced to kill $P,Q$ times all binary linears, leaving only the marked line. Reverse the roles with a quadratic $f_j$ and a degree-six socle partner, distributing the spare linear factor. This is the relative trace argument of the contact note. Both classes actually move as algebraic cycles on the joint locus.

## 5. Three split summands in every degree

Now $S$ has six variables and $F=\prod_i L_i+\prod_j M_j+\prod_k N_k$ with $d\ge3$ factors per block. Assume $X=(F=0)$ smooth. Write $Q_{Li}=\prod_{s\ne i}L_s$ and similarly for $M,N$. Let $J_L=(Q_{Li})$, $J=J_L+J_M+J_N$, $A=S/J$, $s=3(d-2)$. The primitive classes of the planes $(L_i,M_j,N_k)$ will be denoted $\alpha_{ijk}$.

Smoothness excludes a projective common zero of $J$, since it contains the partials. In particular every choice of two factors in each of the three blocks is a basis of linear forms, and every displayed plane is well defined. In each block the relations on $Q_{Li}$ are generated by $L_i Q_{Li}-L_d Q_{Ld}$: reduce modulo each $L_i$. The three length-two Hilbert–Burch resolutions tensor to a resolution, since successively the height is the sum of the heights (the total height is six) and the previous quotient is Cohen–Macaulay. Thus
\[
 H_A(t)=(1+2t+\cdots+(d-1)t^{d-2})^3,
 \qquad A\text{ is level of socle degree }s\text{ and type }(d-1)^3.     \tag{4}
\]
For the last assertion take the top syzygies, all in shift $3d$, or tensor the resolution with the residue field and compute top Tor also by Koszul. In particular every nonzero ideal of $A$ meets $A_s$.

Summing a label over one index gives zero for primitive classes by the ambient intersection with the other two hyperplanes. These are all the rational relations. For example on the connected smooth open of ordered factors, pairings are unchanged under arbitrary label permutations in each block by transport. The self-pairing is $(d-1)^3/d$ by the plane normal sequence and primitive projection, and the relations then force the Gram matrix $d^{-1}(dI-\mathbf 1\mathbf 1^t)^{\otimes3}$. The plane period ideals contain $J$: in each block a complementary product either is the partner of its defining equation or contains that equation. Independence, (4) and Griffiths' middle residue description identify the complex span of the periods with **all** of $A_s^*$.

The joint infinitesimal Hodge kernel is precisely $J_d$: use the preceding duality and that a nonzero degree-$d$ element of $A$ multiplies nontrivially to the top. The factor family has differential $J_d$ and carries all the planes. An immersion slice therefore equals the full smooth joint period scheme by comparison with independent period equations. It has affine dimension $3(5d+1)$ since no mixed syzygies occur in degree $d$. At very general points the planes exhaust the primitive Hodge space: every persistent functional kills $J_d S_{s-d}=J_s$, and the dimension bound is attained.

**A cyclic exhaustion check independent of global monodromy.** For $d\ge4$ impose $N_k=w-\zeta_d^k l$ and take $L,M$ in the other five variables. Specialize to a Fermat equation by taking the first two blocks in disjoint binary pairs. Continue any persistent rational Hodge class there. Each capped middle monomial (exponents at most $d-2$) of degree $s$ with first pair sum $\ge d-1$ belongs to the product of a permitted tangent and $S_{s-d}$: the binary complementary products span all degree $d-1$ forms and the non-$w$ degree is at least $2d-4\ge d$. Likewise for the second pair. Thus its period vanishes. At Fermat complex conjugation exchanges the character of a capped monomial with that of its coordinatewise complement to $d-2$, by the determinant character on the residue form; these character spaces are one-dimensional. Reality therefore requires the reverse inequalities on any surviving monomial. All three pair sums must equal $d-2$, leaving $(d-1)^3$ possibilities. This proves rational exhaustion for very general cyclic split members as well, even using only variation of $L,M$ with $l$ fixed.

**Single rank in general degree.** For $\lambda\in A_s^*$ the matrix is the product pairing $A_d\times A_{2d-6}$. At the separated binary specialization each block ring is a binary polynomial ring truncated above $n=d-2$. Only complementary multidegrees $(a,b,c)$ and $(n-a,n-b,n-c)$ pair. Each such block has the smaller of the two dimensions as its generic rank: take a sum of that many point evaluations on $(\mathbf P^1)^3$ on the top piece. On each side general evaluations are independent up to its dimension, and the two open conditions meet. The finitely many blockwise opens also meet in the full dual vector space.

For $d\ge7$, $a+b+c=d$ gives
\[
             (a+1)(b+1)(c+1)\le(d-1-a)(d-1-b)(d-1-c).
\]
Indeed set $u_i=a_i+1$, sum $d+3$, largest $u_1$. Only $u_1>d/2$ needs work. Put $r=d-u_1$; then $u_2u_3\le(r+3)^2/4$ and it suffices that $4rd(d-r-3)-(d-2r)(r+3)^2\ge0$. For $r=1,2,3$ this increases from $4,37,48$ at $d=7$; for $r\ge4$ it increases from $8r^2(r-3)$ at $d=2r$. Thus the general single kernel equals the joint kernel, giving the exact smooth split germ, including at general cyclic members for $d\ge7$. For $d=3,4,5$ the smaller side is instead the test side: listing its capped triples up to permutation gives respectively $000$; $200,110$; $310,220,211$. The same argument gives ranks $1,21,111$ respectively. In degree six the separated specialization has rank 357: the only deficits are four each in the permutations of $411$ against $033$. One must leave this specialization.

## 6. Sextics: the full, cyclic, and blind ranks

Equation (4) gives $\dim A_6=462-93=369$. For the last block in a pencil $\langle w,l\rangle$ one has $J_N=(w,l)^5$. Write $D=S/(J_L,J_M,w,l)$, and filter $A_6$ by binary degree. The ring before imposing $J_N$ is finite free over the pencil ring (the two variables are parameters on a Cohen–Macaulay ring), so
\[
 H_D=(1,4,10,20,35,44,46,40,25),\quad
 \operatorname{gr}_j A_6=\operatorname{Sym}^j\langle w,l\rangle\otimes D_{6-j},\quad
 \dim=(46,88,105,80,50).                                              \tag{5}
\]
The top layer pairs only with the first, forcing at least four radical dimensions and rank at most **365**. This works even if the other factors involve $w$.

Now assume the cyclic specialization. In the plane span its common blind space for the order-two and order-three tests consists of the two primitive order-six characters in the last label, of rational dimension $2\cdot25=50$. On a blind marking the only total $w$ exponents contributing to the middle pairing are 0 and 4; at 4 all $l$ multiples die. Writing $B=\mathbf C[X_0,\ldots,X_3,l]/(J_L,J_M)$, the $w^0$ input has dimension $\dim(B/l^5)_6=155$, and the $w^4$ input at most $\dim D_2=10$. The $1,3$ pair contributes at most $2\dim D_3=40$, and block 2 at most $\dim D_4=35$. This gives **240**. Section 9 attains all three upper bounds $369,365,240$ by single rational markings; for the unrestricted member rank 369 is attained even by a vector with the same labelled Fourier constraint as a blind vector at the cyclic point.

Consequently the general unrestricted single scheme equals the smooth joint germ. For a general cyclic marking in either indicated space the smooth split germ is at least a reduced **branch**: the same labelled vector attains 369 on an open dense part of the connected unrestricted family, hence arbitrarily near the centre on this germ. There the single scheme equals the split germ, so no strictly larger irreducible germ can contain it. This argument alone would not exclude other components. In particular the single **scheme** at the cyclic centre cannot be smooth, since the tangent dimension is strictly larger than that of this branch.

## 7. A normalized chart for periods and the required next poles

For the full sextic calculation, and on the cyclic specialization, let
\[
 p_{isjt k}=\times(L_i,L_s,M_j,M_t,N_k),\qquad r(p)=\det(L_i,L_s,M_j,M_t,N_k,r),
\]
where rows are linear forms and $r$ is arbitrary. Put $L_{is}=\prod_{h\ne i,s} L_h$ and similarly $M_{jt}$. For fixed $i,j,k$ a period functional, up to a **universal common scalar**, is
\[
             \lambda_{ijk}(H)=\sum_{s\ne i,\ t\ne j}
               \frac{H(p_{isjt k})}{(L_{is}M_{jt}Q_{Nk})(p_{isjt k})}.             \tag{6}
\]
Use the open where the displayed intersections are simple and denominators nonzero; it suffices throughout. Here is a direct justification. On the plane $L_i=M_j=N_k=0$ the two products $Q_{Li},Q_{Mj}$ cut the 25 points. The formula kills these two products and the defining linears. It also kills $Q_{Nk}$: for a numerator $Q_{Nk}H_7$, sum the ordinary residues on each line $L_s$ in that plane of the differential with denominator $L_{is}Q_{Mj}$ and numerator $H_7$. The degrees differ by two, so this is a differential on the projective line. With the two-dimensional area form induced by the four fixed rows $L_i,L_s,M_j,N_k$, the residues at $M_t=0$ are exactly the terms of (6) after cancellation, up to a common orientation sign (substitute the signed cross product at a simple root). The remaining residues at $L_{s'}=0$ cancel for the two orders $s,s'$ by alternation. This is also the projective complete-intersection residue theorem. The plane CI ideal has a one-dimensional top, so it remains only to normalize. At $p$ the determinant of the Jacobian of $(L_i,Q_{Li},M_j,Q_{Mj},N_k,Q_{Nk})$ equals $5(L_{is}M_{jt}Q_{Nk})(p)$ by Euler in the last row. Thus (6) takes value 125 on this determinant. Its actual period is a universal nonzero constant by [Villaflor Loyola, Theorem 1](https://arxiv.org/html/1812.03964v4#Thmthm1) and the primitive square. This normalization matters when differentiating (6).

For a marking with coefficients $C_{ijk}$ sum over unordered pairs $i<s,j<t$: the coefficient at the point is $\Delta C_k=C_{ijk}-C_{sjk}-C_{itk}+C_{stk}$ by the odd homogeneity of the summand. In the cyclic case take coordinates $(X_0,\ldots,X_3,l,w)$ and $N_k=w-\zeta^k l$. For each of the 225 pairs of pairs use the five-variable cross product $u=\times(L_i,L_s,M_j,M_t)$, $v=u_X/l(u)$, and define
\[
 a_\sigma=\frac{l(u)^7}{(L_{is}M_{jt})(u)},\qquad
 b_\sigma(j)=a_\sigma\sum_k\Delta C_k\zeta^{k(j+1)}.                           \tag{7}
\]
Here $\sigma$ denotes the node, and the argument $j$ in $b_\sigma$ is an exponent, not a label. The homogeneous normalization in (6) gives (7) after absorbing the fixed factor from $Q_{Nk}$ and orientation. Write $\lambda,\mu,\nu$ for the poles three, four, five, normalized together. For a binary monomial $w^j l^{b-j}$ times an external numerator $H(X)$ of complementary degree the following table lists the weights multiplying $H(v)$, summed over the nodes:

|functional|binary degree $b$|weight|
|---|---|---|
|$\lambda$|$0\le b\le4$|$b_\sigma(j)$|
|$\mu$|$9,10$|$(j-5)b_\sigma(j)/18$|
|$\nu$|$16$|$(j-5)(j-11)b_\sigma(j)/(18\cdot24)$|

Above the respective degrees $4,10,16$ the functionals vanish. To justify the bounds even for nearby concurrent data, write $F=G+N$ with $G=\prod L_i+\prod M_j$ and $N$ a squarefree binary sextic. The two binary partials of $N$ generate all binary degrees $\ge9$. For $b\ge11$ reduce by a binary partial written $F_i-G_i$; $3\mu(F_i U)=\lambda(\partial_i U)$ kills the first term. Every $G_i h$ for linear $h$ is a split tangent keeping $N$ fixed. Differentiating $\lambda(U')=0$ in such a direction kills $\mu(G_i h U')$ when $U'$ has binary degree at least five; after removing one factor from binary degree $\ge6$ this applies. For $b\ge17$ repeat using $4\nu(F_i U)=\mu(\partial_iU)$ and differentiation of the preceding uniform vanishing. At the cyclic point, in binary degrees 10 and 16 take an **external** factor $h$ to apply the same vanishing to $G_i h$. The table then follows by reducing $w^5$ or $l^5$ (the sign in $F$ is negative for $l^6$).

At binary degree nine one extra derivative is essential. If $j\ge5$ use $F_w$ directly. Otherwise write the degree-nine external form as $hH_8$, $h$ linear external, and use $6l^5=G_l-F_l$. For the $G_l h$ term vary $G(X,l+t h)$ with $N$ fixed. The cross product transforms as $u\mapsto(u_X,l(u)-t h(u_X))$ since the shear has determinant one. The top moment before normalization of the chart contains $H_8(u_X)/l(u)$; differentiation gives $h(u_X)H_8(u_X)/l(u)^2$. This is precisely the sum (7) applied to $hH_8$ with exponent $j$, also when $j=4$. Since the derivative of $\lambda$ is $-3\mu$, this contributes the additional $-1$ to $-(4-j)$ in the numerator over 18. No unknown variation of a period normalization has been dropped.

## 8. The four excess directions and the residual quartic

Take the general cyclic centre where the open rank conditions in §9 hold. Use $H(u,v)=\lambda(uv)$, **half** the Hessian, and lift the graded pieces in (5) as spaces $V_j$ in $S_6$. The tangent kernel of this single marking is the direct sum of the split tangent $J_6$ and
\[
                 K=\ker(H_{04}: V_4\longrightarrow V_0^*),\qquad \dim K=4.
\]
The complementary first two off-diagonal blocks have ranks 46 and 80, and $H_{22}$ is invertible. Put
\[
 U=\ker(H_{31}:V_1\to V_3^*),\quad \dim U=8,\qquad
 S_U=(H_{11}-H_{12}H_{22}^{-1}H_{21})|_U .
\]
The form $S_U$ is nonsingular by rank 365. Indeed pair off $V_0$ with $V_4/K$, then $V_3$ with a complement of $U$ in $V_1$; the remaining block is on $V_2\oplus U$. For a covector vanishing on grades 3 and 4 the inverse quadratic value uses only this remaining block: solving in the higher test rows kills the grade-zero variable and forces the grade-one variable into $U$. In particular using **only** the inverse of $H_{22}$ can give the wrong quartic.

Inside the smooth 93-dimensional split germ the locus of concurrence of the third block (its factors span a pencil) is smooth of dimension $62+8+7=77$: two split blocks, choice of two-space and a binary sextic. The factor parametrization modulo its elementary scalings is a local immersion by §5. Straighten the split germ as $F(c,a)$, where $c$ comprises those 77 coordinates and $a$ the 16 transverse coordinates in the split germ, chosen by moving the last six factors in the four external directions modulo moving their common pencil. Write $T_a$ for the corresponding linear variation of $F$. Near $a=0$ and with $c$ varying the ranks above hold uniformly by openness and the binary upper bound. Trivialize $K(c)$ analytically there, choosing lifts in the fourth binary filtration, and a normal complement on which $H$ is nonsingular.

Use coordinates $F(c,a)+k+y$, $k\in K(c)$, $y$ normal of dimension 365. Eliminate the normal derivatives of the holomorphic period potential by the implicit function theorem. The resulting potential $g(c,a,k)$ and its first derivatives vanish at $k=0$ for every $(c,a)$. At each $c$ its terms through order four in $(a,k)$ are given by this quartic:
\[
 \begin{split}
 P_0(k)&=\nu(k^4)-\tfrac94 m_2^t H_{22}^{-1}m_2,\\
 A(k)&=(m_1-H_{12}H_{22}^{-1}m_2)|_U,\qquad m_j=\mu(k^2,-)|_{V_j},\\
 B(k,a)&=\mu(kT_a,-)|_U,\\
 P(k,a)&=P_0(k)-\tfrac94 (A(k)+2B(k,a))^t S_U^{-1}(A(k)+2B(k,a)).       \tag{8}
 \end{split}
\]
Here all forms on the right are at $F(c,0)$.

For the jet calculation expand about the moving split point: the terms in $k+y$ start with $\lambda_{c,a}((k+y)^2)-\mu_{c,a}((k+y)^3)+\nu_{c,a}((k+y)^4)$. First, $\lambda_{c,a}(k^2)$ is $O(|a|^4)$. The six complementary quintics of the moved block reduce any original binary quintic to a sum of terms in which loss of $j$ units of binary degree costs at least $j$ powers of $a$; invert the binary degree-five coefficient matrix, which is invertible at the origin. Iterate on the binary degree-eight numerator until degree at most four. Also $\mu_{c,a}(k^3)=O(|a|^2)$ by the vanishing bounds and differentiation: $T_a$ has binary degree at least five, hence $\nu(T_a k^3)=0$. The normal solution starts in order two. Its quadratic forcing is $-3(\mu(k^2,-)+2\mu(T_a k,-))$ since $\dot\lambda=-3\mu$. The first covector vanishes on grades $\ge3$, the second on grades $\ge2$. Completing the square with the preceding inverse-block rule gives (8). The coupling descends from 24 external motions to 16: a motion of the pencil differentiates $K(c)$ into filtration at least three, which pairs trivially with $U$; differentiate the kernel identity. Equivalently one may choose any fixed complement to these eight pencil motions.

The certificate below gives two open properties: $P_0$ has no nonzero critical point, and $B(k,-)$ surjects onto $U^*$ for every $k\ne0$. Thus the quartic has no critical point with $k\ne0$: its $a$ derivatives force $A+2B=0$, and then its $k$ derivatives force $dP_0=0$. In particular the tangent cone support at the centre is just the split tangent, since it contains that whole tangent and the leading normal equations eliminate $y$.

**Stronger branch bound.** Consider a sequence on any other reduced component, outside the split germ, tending to the centre. Necessarily $k\ne0$. If $a=O(k)$ along a subsequence, divide the $a,k$ derivatives by $|k|^3$ and take limits. This contradicts the preceding quartic test. Hence $|k|=o(|a|)$. The remainder after (8) has total $(a,k)$-order at least five and $k$-order at least two, uniformly in $c$; its $a$ derivative is $O(|k|^2(|a|+|k|)^2)$. Divide the $a$ gradient by $|k|^2|a|$ along convergent unit directions. Surjectivity of $B(\hat k,-)$ forces $B(\hat k,\hat a)=0$. The projection of
\[
             \{([k],a)\in\mathbf P^3\times\mathbf C^{16}:B(k,a)=0\}
\]
is a closed cone of dimension at most $3+(16-8)=11$. Thus the tangent cone of every other reduced component lies in the 77 concurrent directions times this cone, with $k=y=0$. Directions with zero $a$ projection are included, and directions approached outside the split germ are dense in the projectivized tangent cone of such a component, by taking its strict transform in the blowup. This proves dimension at most 88, i.e. codimension at least **374**. It does not prove absence of those components or reducedness of the marked scheme.

## 9. Reproducible finite-field certificates for §§6–8

Use the prime, generator, monomial order and pivot convention of §3. All labels run from 0 to 5. In the field take $\zeta=16674$ (a root of $z^2-z+1$). The two unrestricted/open assertions and the cyclic one need no common choice of form coefficients. These algorithms work entirely with residues of the explicit cycles, not abstract random Hessian entries.

### 9.1. Full and blind minors

~~~
Forms: restart seed 57 for each family. Fill the rows of L, then M, then N
in coordinate order X0,X1,X2,X3,l,w (six coefficients each). In the cyclic
family instead fill L,M with FIVE coefficients each and append a zero;
use N_k=w-zeta^k l, no stream for N.

Marking: seed 73 independent of forms. General C: fill i,j,k in nested order,
k fastest. Blind C: restart seed 73; for each i,j take two values a,b and
put C_ijk=a*zeta^(-k)+b*zeta^k. Use this labelled C also off the cyclic locus.

For i<s, j<t and k form p as in (6) by signed minors.
Weight = (C_ijk-C_sjk-C_itk+C_stk)/(L_is M_jt Q_Nk)(p).
Let v(p) list the 462 degree-six monomials. Accumulate weight*v(p)*v(p)^t.
Eliminate the resulting 462 by 462 matrix.
                            rank    pivot product
unrestricted general        369       16489
unrestricted blind labels   369       44037
cyclic general              365         414
cyclic blind                240       59727
~~~

All denominators here are nonzero. The blind parametrization spans the complexification of the rational order-six packet, by the two last-index Fourier characters, and is not being treated as a rational Betti basis itself. Formula (6) proves that these minors lift to a nonempty characteristic-zero open. Smooth equations meet it by irreducibility and the Fermat example. The same reasoning applies to the further tests below, since all changes of basis and denominators are rational operations on open charts. Rational points of the indicated Betti spaces are Zariski dense.

### 9.2. Quartic and coupling certificates

Use the cyclic **general** data above. The calculation uses just the 225 chart nodes (7). In addition to reproducing (8) at $a=0$ it tests the coupling needed for the tangent-cone argument. The following pseudocode specifies the choices of all bases. Lists of monomials in the four $X$ variables and in four kernel variables both use ascending exponent tuples. Right kernel bases set each nonpivot variable successively to 1, the remaining free variables to 0, and solve for the pivots.

~~~
V[j] = list of w^s l^(j-s) m, s=0,...,j, then X-monomials m of degree 6-j.
Use the table of §7 for every pairing below, zero for an excess binary degree.
H(C,D) = matrix of lambda of pairwise products, rows indexed by C.
K = right kernel basis of H(V[0],V[4]), hence four rows on V[4].
For L = V[1] followed by V[2], V[3], select the pivot columns of H(L,L).
Keep the elements of L with these indices as Lp (273 of them).
For the reversed block order V[3],V[2],V[1], do the same selection;
retain just the selected V[1] elements as J1 (88 of them).
U = right kernel basis of H(V[3],J1), hence eight rows on J1.

grade 0--4 rank = 46, grade 3--1 rank = 80, grade 2--2 rank = 105.
The above principal selection is valid: the symmetric form modulo its radical
has the images of the pivot-indexed generators as a basis.

Let k=sum_i t_i K_i, with four formal variables t. Expand k^2=sum t^e Z_e
for all ten exponent tuples |e|=2 (include 2 on mixed terms).
J[e,f]=nu(Z_e Z_f).
For C=Lp and separately C=V[2]:
    D[c,e]=mu(c Z_e) for c in C (use 0 for binary degree of c >=3).
    Q=4J-9 D^t H(C,C)^(-1) D.
    q(t)=sum_{e,f} Q[e,f] t^(e+f).
    Rows: each of the four partials of q times all monomials of degree 6,
          on the 220 columns in degree 9.
                            rank   pivot product    first six coefficients q
    Lp   (corrected)         220      40647         13347 55689 47821 52438 41189 25598
    V[2] (4 P_0)             220      33988         32341 8693 15112 7060 13918 6091

For i=0,...,3 and h=4j+s (j=0,...,5, s=0,...,3):
    B_i[u,h]=mu(K_i U_u X_s Q_Nj), u indexing the eight basis vectors.
Here Q_Nj=sum_{a=0}^5 zeta^(j*(5-a)) w^a l^(5-a).
For each h in order and each monomial m(t) of degree 2, take the vector
    m(t) sum_i t_i B_i[:,h].
Row its coefficients by degree-3 monomials first, u fastest.
240 by 160 matrix: rank 160, pivot product 17083.
~~~

For $C=L_p$ the grade-one representatives may have dependencies in the associated graded. This is harmless: the space used is the entire image of filtration at least one modulo its internal radical (grade four). The inverse quadratic value there is exactly the value of the full inverse on covectors vanishing in grades three and four as shown in §8. For the coupling, by contrast, use the **reverse** pivot order so the 88 selected grade-one classes are independent modulo higher filtration. The last surjection of coefficient spaces implies $B(k,-)$ is onto for every nonzero $k$ by evaluation: any target vector times a cubic nonzero at $k$ belongs to the image. In particular this is not a test of finitely many projective directions. Likewise the degree-nine gradient ranks exclude all nonzero critical points, and all the tests are open in characteristic zero. No choice of a symmetric form on a non-Hodge quotient is being assumed to come from a cycle; (4) and (6) give the actual marked periods.
