# M97-I · Intrinsic inverse problem for the joint sextic format

LinearUpper, testing [the actual joint germ](../hypotheses/vi-joint-germ.md). The central numerical ranks are *not* by themselves a recognition theorem. Independent review required for the genericity and covering statements.

**A first-period inverse theorem works generically for the M97 format.** There is no need to recover a symmetry of the eliminated quartic. The dual degree-twelve form already distinguishes the projection, and its **first nonzero normal quartic** determines both partitions of the six points at infinity. A further rank condition on a restriction of the middle catalecticant forces the entire marking to be the sum of the three cylinders, without comparing its higher vertical moments with a proposed representative.

The conditions below are intrinsic tests on $F,\Lambda$. I do **not** derive them just from the two integers $I_5=J_5,\ R=353$.

## 1. Recover the projection with generic degree one

Write $V=S_1$ and consider
$$
p_\Lambda(v)=\Lambda(v^{12}),\qquad
\mathcal A=\{A\in\operatorname{Gr}(4,V): A^{9}S_3\subset\ker\Lambda\}.
$$
These are the projective three-spaces in the multiplicity-four locus of $p_\Lambda$, as in the Fano-scheme approach of M85. Here there is a stronger uniqueness argument.

For $A\in\mathcal A$ put $U=V/A$ and define
$$
q:A\longrightarrow (\operatorname{Sym}^4 U)^*,\qquad
q(x)(w^4)=\Lambda(x^8w^4),\qquad Q=\langle q(A)\rangle .
$$
The formula is independent of the chosen lifts of the $w$'s. Test
$$
\dim Q=3,\qquad
\mathbf P Q\cap \nu_4(\mathbf P U^*)=\varnothing. \tag{1}
$$
Every such $A$ is an **isolated reduced point** of $\mathcal A$. Indeed an infinitesimal motion $\phi:A\to U$ gives
$$
q(x)(\phi(x),w_1,w_2,w_3)=0 .
$$
A nonzero binary quartic has a nonzero first-contraction kernel precisely when it is a pure fourth power. Thus $\phi(x)=0$ on a dense open, hence identically.

Consequently there are at most $9^8$ such candidates, independently of $F$. All the isolated points fit one general affine Grassmann chart; its eight parameters satisfy equations of degree at most nine, so the isolated-component Bézout bound applies.

There is a useful generic improvement. Require that the common zero scheme of the three coefficient octics of $q$ contain no projective line. If $A'\ne A$ is **any** other member of $\mathcal A$, choose $v\in A'\setminus A$. For $x\in A\cap A'$ we have
$$
q(x)(\bar v,w_1,w_2,w_3)=0.
$$
Condition (1) implies $q(x)=0$ throughout $A\cap A'$, of dimension at least two. Contradiction. This proves **unique recovery of the projection from the period alone**.

The no-line condition is genuinely generic for the M97 markings. For example the Fermat surface middle dual system consists of octics with exponents at most four. On a non-coordinate projective line at least three coordinate restrictions are nonzero; its restricted system has dimension at least five. If two are proportional, use their joint cap eight and the third coordinate. Otherwise, writing three restrictions $u,v,\ell$ with $\ell$ independent of $v$, the five forms $u^4v^j\ell^{4-j}$ suffice. The line Grassmannian has dimension four; the finitely many coordinate lines are separately avoided. Thus even one general coefficient octic contains no line. Closed incidence and openness give the assertion on the joint surface parameter space.

## 2. Recover both partitions directly from the quartic

Take the six distinct roots $r_i$ of $f=F|_{\mathbf P(A^\perp)}$, using affine coordinates avoiding infinity. There is a canonical projective isomorphism
$$
\psi:\mathbf C^6/\mathbf C\mathbf1
  \xrightarrow{\sim}(\operatorname{Sym}^4U)^*,\qquad
\psi(w)(P)=\sum_i\frac{w_i P(r_i,1)}{f'(r_i)} .
$$
This is ordinary interpolation. For a block $I$ of roots, $\psi(\mathbf1_I)$ is precisely the socle functional of the binary complete intersection of the block polynomial and its complement, up to scalar: it kills the first factor by evaluation and the second by univariate interpolation on the block.

Compute the four-space $D=\psi^{-1}Q\subset\mathbf C^6$, including the constant vector. Inspect its coordinatewise idempotents — only 64 possibilities.

For M97, $D$ is the space of functions on a $3\times2$ grid of the form
$$
w_{ij}=a_i+b_j .
$$
Every $0,1$-valued such function depends on only one index. Otherwise switching rows and columns gives a rectangle with two nonzero successive differences of the same sign, impossible in $\{0,1\}$. Therefore the minimal nonempty supports of the idempotents are **exactly the three pairs and the two triples**. This recovers the two different partitions, their overlap table, and the three independent active transfer directions. Test this grid property on the supplied tensor; no choice of prior components is involved.

There is also an intrinsic reflection: take the permutation exchanging the two members of each recovered pair. Test whether it is induced by a projectivity of the binary line and exchanges the two triples. Its lift has two eigenlines; choose corresponding coordinates $Y,Z$. For M97 this projectivity is $y/z\mapsto(-p/3)/(y/z)$. It preserves every conic and exchanges the cubic factors.

For a presentation in the required format these binary coordinates lift **uniquely modulo their prescribed scales** to complementary linear forms in $V$ for which $F$ has no base-degree-one term. On arbitrary input first test consistency of the base-degree-one equations. The correction, if it exists, is unique by independence of $f_Y,f_Z$. Thus no search over complementary frames remains.

## 3. Recognize the equation by a critical-value and discriminant test

Here is a convenient rank-and-singularity version, not a search for factorizations. Write $u=Y^2,\ v=Z^2$. Check that $F$ is even in $Y,Z$ separately, that the base-degree-two/vertical-degree-four coefficient matrix has rank one with nondegenerate quadratic base factor $B$, and the base-degree-four/vertical-degree-two coefficients belong to $\mathbf C B^2$. This recovers
$$
F=G_0(x)+H(B,u,v),\qquad H(1,0,0)=0,
$$
with $H$ an ordinary ternary cubic in $b,u,v$.

Test the following:

* Three noncollinear ordinary critical points of $H(1,u,v)$, off $uv=0$, have the same nonzero value $h$.
* Write $H=b^2L+bM+N$, in binary degrees $1,2,3$. Both coefficients of $L$ are nonzero, and $(M^2-4LN)/(uv)$ is a square of a linear form up to scalar.

These yield the two products automatically. Indeed $H-hb^3$ is a cubic singular at three noncollinear points, hence a triangle: putting these at the coordinate vertices leaves only the monomial product. The three linear factors are independent, and none has zero $b$-coefficient. Write this product as $K$.

For the second test normalize $L=c^2u-f^2v$ and $M^2-4LN=4uvD^2$. Choose the sign of $D$ so that $cM/2+fvD$ vanishes modulo $L$. Then
$$
U_0=\frac{cM/2+fvD}{L},\qquad
V_0=\frac{fM/2+cuD}{L}
$$
are linear. Completing the square gives
$$
H=u(cb+U_0)^2-v(fb+V_0)^2.
$$
Thus with $U=cb+U_0,\ V'=fb+V_0$ the cubic pair is $YU\pm ZV'$. Verify that these products induce the recovered grid. Put $G=G_0+hB^3$, so
$$
F=G+K(B,u,v)=G_0+H(B,u,v).
$$
The smoothness arguments of M88 apply, and by its partition-overlap restriction these are exactly the two ordinary splitting surfaces on this line.

For the M97 family all these tests hold generically. In particular the conics in the reflection eigenbasis have the form
$$
B+\frac{3(s-r)^2}{4r}Y^2-\frac{3(s+r)^2}{4r}Z^2,\qquad r^2=-p/3 .
$$
Their coefficient matrix is Vandermonde up to invertible changes. Their three vertices are off the axes for distinct roots. The two cubic factors are exchanged by reflection.

Condition (1) is automatic for this recovered grid. The row socles span the entire odd-odd quartic dual, and the column socle is even-even. If $U_0=au+bv,\ V_0=du+ev$, its values on $u^2,uv,v^2$ are proportional to
$$
(-b/a,\,1,\,-d/e).
$$
Their determinant $bd/(ae)-1$ is nonzero by the distinct vertex roots. A pure power's even-even part has determinant zero and never vanishes, so $Q$ contains no pure power.

## 4. The nontrivial transfer converse

The following avoids assuming that the full supplied period already factors through the three relative socles.

In addition to the recovered data above, test:

1. $\Lambda$ is invariant under simultaneous negation of $Y,Z$.
2. For $A_j=\operatorname{Sym}^j A$, the restriction map
$$
\boxed{
\operatorname{im}\big[S_6\xrightarrow{\Lambda} A_6^*\big]
 \longrightarrow (B A_4)^*
\quad\text{is injective}.} \tag{2}
$$
This is equality of two directly computable matrix ranks. Generically both are 30.
3. At least one off-diagonal coefficient $b,d$ above is nonzero, as holds in M97.

**Then the marking is algebraic, with a signed representative on two conics and one cubic, hence on a divisor of twist at most seven.**

Here is the proof.

Let $\rho_1,\rho_2,\rho_3$ be the relative top maps for two independent rows and one column, with quartic restrictions $q_i$. Their annihilation of the corresponding pairs and freeness over the base are M75. The leading tensor determines unique base octics $\eta_i$ by
$$
\Lambda|_{A_8\operatorname{Sym}^4U}=\sum_i\eta_i q_i.
$$
Do **not** assume that the $\eta_i$ kill the respective surface Jacobians. Put
$$
\widehat\Lambda=\sum_i\eta_i\rho_i,\qquad
\Delta=\Lambda-\widehat\Lambda.
$$
By construction $\Delta$ kills vertical degrees at most four and all odd total vertical degrees. Both functionals kill $F_Y,F_Z$. Write $T=K_b$.

On the row pair ideals $T=0$; on the column pair ideal $T=-3hB^2$ (the sign depends on which translation is called the row product). Using $F_{x_j}=G_{x_j}+B_{x_j}T$ at vertical degree two gives
$$
\Delta(T\,W_2 A_6)=0
$$
for binary quadratics $W_2$, because the $B_{x_j}$ span $A_1$.

### Odd-odd sector

Use the weighted notation $W=\mathbf C[b,u,v]$, all three variables of ordinary weight one in $W$, and substitute $b=B$. In the sector $YZ\,W_2$, $\Delta$ kills the three gradients $K_u,K_v,K_b$, by the preceding identity and $F_Y=2Y K_u,\ F_Z=2ZK_v$. The gradient ideal of a triangle is the ideal of its three vertices. Its quadratic quotient is spanned by $bW_1$, since $b$ is nonzero at all three vertices. All those lower-vertical terms are killed already. Thus the odd-odd degree-six residual vanishes.

At higher degree the same follows by reduction with $K_u,K_v$: modulo $b$ they are a binary regular sequence of quadratics since $K(0,u,v)$ has three distinct linear factors. Its socle is degree two.

### Even-even sector

For a binary even-even quartic $P$, define
$$
L(P)=\Delta(TP\,\cdot)|_{A_4}.
$$
Testing $F_{x_j}$ at vertical degree four shows $L(P)$ is proportional, as a function of $P$, to the column socle $q_3(P)$, since the row socles are odd-odd. This conclusion uses only that the $B_{x_j}$ span $A_1$, not a Jacobian hypothesis on $\eta_3$.

Now consider
$$
C=W/(K_b,uK_u,vK_v).
$$
Its degree-four part has dimension three and is exactly the degree-four coordinate space of the three triangle vertices. In fact the conic $K_b=0$ is smooth (in triangle coordinates it is a combination of the three pairwise products with nonzero coefficients). On this conic the two cubics $uK_u,vK_v$ have common divisor exactly the three reduced vertices: Euler and $K_b=0$ force $K=0$, a smooth point of a triangle has $K_b\ne0$, and the vertices are off the axes. The restrictions are binary sextics with gcd degree three. Their degree-eight multiples have no syzygy with quadratic coefficients, giving $9-6=3$.

In particular
$$
C_4=b^2C_2,\qquad
b^2K_u=K_b P\pmod{(uK_u,vK_v)}
$$
for some $P\in W_2$, since $K_u$ vanishes at the vertices. Likewise for $K_v$.

Apply the column relative top to the latter relation. It kills $uK_u,vK_v$, and $K_b=-3hb^2$ on that quotient. Therefore
$$
-3h\,q_3(P|_{b=0})=q_3(K_u|_{b=0}).
$$
The right side is $q_3(U_0^2)=b(ae-db)/e$ in the displayed socle normalization; the corresponding $K_v$ expression is nonzero when $d\ne0$. Choose one nonzero expression. But applying $\Delta$ to the same relation gives $L(P|_{b=0})=0$, by the lower-degree vanishings. Thus $L=0$.

It follows that $\Delta$ in weighted degree four kills the entire defining ideal of $C$. The equality $C_4=b^2C_2$ proves
$$
\Delta(W_4 A_4)=0,
$$
since its right-hand side has vertical degree at most four. This kills in particular all residual vertical-degree-eight terms and the degree-six terms tested on $BA_4$.

Finally, every contraction $\eta_i(A_2\,\cdot)$ belongs to the image on the left of (2), by choosing dual quartics to the $q_i$. The predicted degree-six contractions likewise belong to that image, because each relative projection of a binary sextic is a scalar multiple of $B$. Therefore all residual degree-six contractions belong to the same image. They vanish on $B A_4$, so (2) kills them identically.

Higher terms reduce by $F_Y,F_Z$, whose binary leading terms form a regular sequence of quintics with socle degree eight. We have proved $\Lambda=\widehat\Lambda$ exactly.

Testing $F_{x_j}$ against dual quartics now forces each $\eta_i$ to kill the Jacobian of its own base surface. M75 identifies their complex images with the three transfers. M92’s mutually orthogonal rational projectors then give actual rational $(1,1)$ lifts of the supplied rational class, and Lefschetz $(1,1)$ supplies the signed cycles.

## 5. The extra rank test is genuinely generic

Specialize $G$ to the Fermat surface and $B$ towards zero along $t\ell^2$, where $\ell$ is a strong Lefschetz element. At the limit all three surface Jacobian systems are the same. Multiplication by $\ell^2:R_6\to R_8$ is injective, so the three restricted functionals $\beta_i=\eta_i(\ell^2\,\cdot)$ vary independently in $R_6^*$.

The joint map
$$
A_2^3\longrightarrow A_4^*,\qquad
(C_i)\longmapsto\sum_i\beta_i(C_i\,\cdot)
$$
is generically injective. For each nonzero triple the condition that its image vanish imposes at least 31 linear constraints on the $\beta_i$: any nonzero quadratic times $A_4$ has rank at least 31 modulo the four Fermat fifth powers, by taking its leading monomial and counting the products retaining the caps. The projective triple space has dimension 29. The bad incidence is therefore proper.

Perturb $B$ to be nondegenerate and nonzero. The rank-30 restricted condition persists. Together with the no-line condition these are nonempty open conditions on the ordinary complex parameter space, compatible with the M97 open rank and quartic arguments and its real/rational selection.

**Scope.** This supplies generic degree-one recovery of the distinguished line and unordered pair of splitting surfaces, a uniform finite bound outside the uniqueness open, and an algebraicity criterion using only the equation and first-period tensor. The new ingredient over M85 is the leading-quartic grid extraction and the degree-six residual elimination. The two numerical ranks alone have not been shown to force the grid, multiplicity locus, or restricted injectivity.
