# Old orbit pairings rule out even nonreflection mixing

## Statement and hypotheses

Use the signs of IX.144 and the **full** polar form $b$ of $q$. Write $V=M_E$, $M=R\perp Oe$, $q(Z,a)=\operatorname{nrd}Z+a^2$, and $V^+=V\perp K$ with $K$ totally positive definite of $E$-dimension one or two. The group under consideration consists of $E$-linear isometries of $V^+$ preserving a common full rational integral lattice (a $\mathbf Z$-lattice). It is enough that it contain, up to total signs, the IX.144 monodromies acting as prescribed on $V$ and trivially on $K$. We may adjoin total minus. There is no assumption of an integral $O$-action, a primitive embedding of $M$, an integral splitting, a K3 discriminant condition, or a particular integral presentation after rational transport.

**Conclusion.** If $P,Q$ are negative two-planes in the active $V$ avoiding the unit mirrors of types $1,2,3$, every such group element $g$ with $gP=Q$ preserves $K$ and $V$. In particular this holds for arbitrary symplectic stabilizers, and even for projective stabilizers and identifications between distinct such periods. There is no nonreflection escape under these hypotheses. Neither the dimension of the rational algebraic space inside $V$ nor a genericity assertion at the simultaneous elliptic marks is needed.

The avoidance for the general small smooth source is the one in IX.144 §§3–4: the degrees of each of $B_1,B_2,B_3$ sum to zero in (8)–(9), and the smoothing is not contained in any of them. The proof below uses IX.41 §1 for the field arithmetic and IX.146a (`research/reviews/ix-sixfold-lattice-ref.md`) §§1–3, 5–6 for the particular old monodromy. It does not transfer an integral monodromy group merely from a rational isometry of individual K3 surfaces.

## 1. The old orbit and the two integral tests

Fix a simple **type-zero** normal $v$ of norm one. Its old orbit $\mathcal U$ spans $M$ over $O$. Indeed, at an odd residue field, IX.146a §2 supplies independent projective left and right $\mathrm{SL}_2$ actions on the norm four-space fixing the first axis up to sign. The outer tensor of the two natural modules is absolutely irreducible (the elementary unipotents generate the two matrix algebras linearly). Scalar sign choices do not affect this. The two nonisomorphic simple summands leave only the axis and its perpendicular as possible nonzero proper invariant subspaces. The second limb moves the axis: it corresponds to the trace-one $\gamma$ under conjugation, nonscalar even above three since $\operatorname{nrd}(2\gamma-1)=3$ and three is inert. The orbit is nonzero in every reduction by its norm.

At $\pi$, the polar radical of $M/\pi M$ is the scalar line and the quotient is the natural binary symplectic four-space. IX.146a §§5–6 give the full $\mathrm{Sp}_4(\mathbf F_2)$ there. The orbit therefore covers all fifteen nonzero quotient vectors. A proper linear span would map isomorphically onto that quotient, and its quadratic form would be one on all nonzero vectors. Two independent perpendicular vectors in that four-space then give a contradiction by addition. Nakayama at every prime proves the assertion. The depth-zero qualification is essential for this argument.

Write $r_u(x)=x-b(x,u)u$ for the old unit reflections, extended by identity on $K$. All $r_u$, $u\in\mathcal U$, preserve the ambient integral lattice. Also
\[
                    s=1_V\oplus(-1_K)
\]
preserves it: the product of the seven preferred old operators is $-1_V$ on $V$ and identity on $K$ (IX.146a §1), up to a harmless total sign. This does **not** require a glue computation.

For any group element $h$, the $E$-trace of $r_u h r_{u'} h^{-1}$ is integral. Indeed every eigenvalue of the rational integral operator is an algebraic integer, and the $E$-trace is a sum of eigenvalues in one embedding. The reflection product formula gives
\[
      \dim_E V^+-4+b(u,hu')^2\in O.
\]
Thus $b(u,hu')\in O$, and by the span just proved
\[
       b(M,hM)\subset O,\qquad \operatorname{pr}_V h M\subset M^\#=R\perp Oe/2.                 \tag{1}
\]
Here $\#$ is for $b$ over $O$; the matrix order is polar-unimodular at every finite place.

We will use two dyadic facts. Write $v_\pi(2)=3$. For $d=X+te/2\in M^\#$,
\[
                  4q(d)\equiv t^2\pmod{4O}.
\]
Also $-1$ is not a square even modulo $\pi^4$: a candidate unit $1+a$ with $v_\pi(a)=1$ has square differing from one in valuation two, and one with $v_\pi(a)\ge2$ differs in valuation at least four. Neither gives valuation three. A square modulo $4O$ of valuation below six has even valuation.

## 2. Direct audit of mixed reflections

Suppose a reflection in $w=m+k$ with both components nonzero fixes the negative plane pointwise, and is integral in the ambient presentation. Scale $w$ so that $a=q(w)$ generates a squarefree integral ideal; this uses class number one, and $a$ is totally positive. The same trace formula against each $r_u$ gives $b(m,u)^2/a\in O$. Squarefreeness and the orbit span imply $m/a\in M^\#$. Thus
\[
 z=2m/a\in 2R\perp Oe,\qquad n=q(z),\qquad \gamma=an=4q(m)/a\in O.
\]
Every conjugate of $\gamma$ is strictly between zero and four. Hence $\gamma=1,2,3$: a root of $X^2-(2-\gamma)X+1$ is an algebraic integer all of whose conjugates have modulus one, so a root of unity, and $E$ contains no nonrational real cyclotomic trace (it is a nonnormal cubic). All totally positive units are squares by IX.41 §1.

For $\gamma=1$ the norm $n$ is a unit. For $\gamma=2$ its only possibilities up to square units are $2$ and $2/\pi$; the former is not a square modulo four, the latter is a square unit times $\pi^2$. For $\gamma=3$ inertness gives $n=1$ or $3$ up to square units, and $3\equiv-1\pmod4$ is excluded. In the surviving cases $n=\epsilon^2\pi^{2a_0}$ with $a_0=0$ or $1$ and $\epsilon$ a unit. The scalar coordinate of $z$ is divisible by $\pi^{a_0}$ by its square congruence, and the matrix part is in $2R$. Therefore $z/(\epsilon\pi^{a_0})$ is an integral unit normal of type at least $3-a_0$. This verifies steps 1–2, with no reliance on an ambient reflection label being primitive in $M$.

## 3. Projections of an arbitrary isometry

Now let $gP=Q$. Both $K$ and $gK$ are perpendicular to $Q$ at the active place, so their real span is positive definite there, as it is at the other places. Define
\[
 W=\operatorname{pr}_V(gK),\quad r=\dim_E W,\quad D=M^\#\cap W,\quad
 B=2\operatorname{pr}_V\operatorname{pr}_{gK}|_V=\operatorname{pr}_V(1-gsg^{-1})|_V.
\]
The image of $B$ is $W$ and its kernel is $W^\perp$ in $V$, by positivity on the span just described. If $r=0$ there is nothing to prove. In a basis $d_1,\ldots,d_r$ of $D$, with column map $U$, put $G=(b(d_i,d_j))$, $F=2G$. Write $U^*x=(b(d_i,x))_i$. Since $D$ is saturated in $M^\#$, $U^*:M\to O^r$ is onto. By (1), $B(M)\subset D$. Thus
\[
             B=U C U^*,\qquad C=C^t\in M_r(O),\qquad B|_W\sim C G .                         \tag{2}
\]
The crucial extra constraint, not just integrality, is
\[
              C_{ii}\equiv-\text{a square}\pmod{4O}.                                  \tag{3}
\]
Indeed for $x\in M$, put $y=\operatorname{pr}_V g^{-1}x\in M^\#$ by (1). Then
\[
 b(x,Bx)=4q(\operatorname{pr}_{gK}x)=4q(x)-4q(y)\equiv-b(e,y)^2\pmod{4O}.
\]
Take $U^*x$ a coordinate vector. This argument works in every local basis too. The opposite sign in (3) compared with the diagonal of $F$ is important. In fact if $d_i=X_i+t_i e/2$, then
\[
        F_{ii}=4q(X_i)+t_i^2,\qquad F_{12}=2b(X_1,X_2)+t_1t_2.
\]
Consequently $F$ is integral and, in rank two, $\det F\in4O$, i.e. $\det G\in O$ even before knowing that $G$ is integral.

The product $T=(gsg^{-1})s$ fixes $Q$ pointwise and has finite order: in all embeddings it lies in compact real groups after fixing the active negative plane, and it preserves a full rational integral lattice. In the principal two-planes for $K,gK$ it rotates through twice the principal angles $\theta_i$ (up to orientation). Specifically an orthonormal principal vector of $gK$ is $\cos\theta_i\, k_i+\sin\theta_i\, w_i$ with $k_i\in K$, $w_i\in V$; the nonzero sines give an orthonormal basis $w_i$ of $W$ at the active place. It follows that the eigenvalues of $CF=2CG$ are
\[
                     a_i=4\sin^2\theta_i=2-2\cos(2\theta_i),\qquad 0<a_i\le4.                \tag{4}
\]
The same formula includes a right angle. Each $\mathbf Q(a_i)$ is real cyclotomic and is linearly disjoint from $E$ (abelian Galois, trivial intersection). Thus the degree of $a_i$ over $\mathbf Q$ equals that over $E$, at most $r$.

### Rank one

Here $a_1\in\{1,2,3,4\}$, and $a_1=c n$ with $c=C_{11}$ and $n=4q(d_1)$ totally positive integers. The factors of three and two are as in §2, except that $n$ need not now have squarefree cofactor. If $a_1=3$ the possible nonunit $n$ is again excluded. In the dyadic cases $n$ is a square unit times $\pi^j$, $0\le j\le6$. Its square congruence excludes odd $j$. For $j=6$, $c$ is a totally positive unit, contradicting (3) and the nonsquareness of $-1$ modulo $\pi^4$. Thus $n=\epsilon^2\pi^{2a_0}$ with $0\le a_0\le2$ (including the unit cases). As above, $2d_1/(\epsilon\pi^{a_0})$ is an integral unit of type at least $3-a_0\ge1$ perpendicular to $Q$. This is impossible. In particular rank one is excluded even when the principal angle is a right angle.

### Rank two: reduction to a full exchange

The determinant gives $a_1a_2=\det C\det F\in4O$. If one eigenvalue is quadratic, the two are conjugates. The possibilities from $\varphi(n)=4$, namely orders $5,8,10,12$, give products $5,2,1,1$ respectively, all impossible. Otherwise the $a_i$ are from $1,2,3,4$. The only possibilities are $(2,2)$ or $(4,b_0)$ with $1\le b_0\le4$, up to order. If exactly one is four, apply the rank-one argument to **$T$** in place of $g$: $TK$ has projection rank one because the two sines are now $\sin(2\theta_i)$, exactly one zero. Here $TQ=Q$.

In either equal-eigenvalue case $CF=aI$ by self-adjointness on the definite space. Everything that follows can be done locally at $\pi$. Choose a basis of $D_\pi$ with $t_2=0$ by elementary operations over the DVR, so $v_\pi(G_{22})\ge3$ and $G_{12}$ is integral. Whenever $\det G$ is a global unit it is a totally positive unit, hence a square; changing to this local basis preserves its square class.

* For $a=2$ we have $C=G^{-1}$; since $\det G\in O$ and $C$ is integral, $\det G$ is a unit and $G$ is integral. Thus $F_{11}=2G_{11}$ has valuation at least three and, being a square modulo four, has valuation at least four. Hence $v_\pi(G_{11})\ge1$. Now $\det G\equiv-G_{12}^2\pmod{\pi^4}$ contradicts its unit square class.
* For $a=4$ we have $C=2G^{-1}$, so $\det G$ divides four. Write $j=v_\pi(\det G)$, $0\le j\le6$; in this local basis $\det G=\pi^j u^2$ for a local unit $u$, by total positivity and the global unit calculation. Put $n=F_{11}$. We claim $v_\pi(n)\ge4$. Otherwise this valuation $m$ is zero or two. Since $C_{22}=n/\det G$ is integral and a negative square modulo four, $0\le j\le m$ and $m-j$ is even. Thus $j$ is even. Dividing $n\equiv t_1^2\pmod4$ and $n\equiv-\pi^j u^2 z^2\pmod{4\pi^j}$ by $\pi^m$ would make $-1$ a square modulo $\pi^{6-m}$, impossible. This proves the claim. We again have $v_\pi(G_{11})\ge1$, so $j=0$ is excluded by the same determinant argument. As $G_{12}$ must now be a nonunit, $j\ge2$.

Only $a=4$ remains, and then $W=gK\subset V$ is a complete exchange, not an oblique plane. The following determinant test eliminates it even if $g$ does not fix the period vector.

## 4. The perpendicular determinant test

Put $D_0=M\cap W$ and $l=\operatorname{length}_{O_\pi}(D_\pi/(D_0)_\pi)$. We have
\[
                       v_\pi\det b_{D_0}=j+2l\ge4.                                    \tag{5}
\]
Indeed this follows from $j\ge2$ if $l\ge1$. If $l=0$, both diagonal entries of $G$ are divisible by two. For $j<4$ the determinant formula would force $j=2$ and $v_\pi(G_{12})=1$; dividing by $\pi^2$ gives $u^2\equiv-(G_{12}/\pi)^2\pmod{\pi^4}$, again impossible.

For $L=M^\#\cap W^\perp$ in $V$, we have $\operatorname{pr}_{W^\perp}M=L^\#$ in that perpendicular space, by duality or saturation. Lift a basis of this projection and supplement it by a basis of $D_0$. The triangular change to the orthogonal decomposition gives
\[
 v_\pi\det b_M=v_\pi\det b_{D_0}-v_\pi\det b_L.
\]
The left side is three. Thus $v_\pi\det b_L\ge1$ by (5). But $W'=g^{-1}K\subset V$ as well, since $gK\perp K$. Applying the same calculation to $g^{-1}$ gives $v_\pi\det b_{L'}\ge1$ for $L'=M^\#\cap(W')^\perp$. The isometry $g$ sends $(W')^\perp$ in $V$ onto $W^\perp$ in $V$, and $W'$ onto $K$. Hence (1) gives
\[
                   g((L')^\#)=\operatorname{pr}_V(gM)\subset L.
\]
This is impossible: the left lattice has strictly negative determinant valuation and the right strictly positive, whereas full inclusion can only increase determinant valuation. The exchange and hence every mixing case are excluded.

## 5. The simultaneous elliptic charts and the geometric scope

One can see the obstruction directly on the two marked rows as an extra check. In the coordinates $X=Zw_0^{-1}$ of IX.146a §3 the preferred lift on the norm block is $-\operatorname{Ad}(g_0)$, $g_0^2=-1$, and fixes the sheet axis; its minus plane is $E[g_0]$. With $\beta=(g_0-1)/\pi$, $\eta=2/\pi^2$, $\kappa=2/\pi$, the actual intersections with $M$ have bases $(\pi,\beta)$ and $(\pi,1+\beta)$ and half Grams
\[
 h_1=\begin{pmatrix}\pi^2&-1\\-1&\eta\end{pmatrix},\qquad
 h_2=\begin{pmatrix}\pi^2&\pi-1\\\pi-1&1-\kappa+\eta\end{pmatrix}.
\]
Their reductions inject into the polar quotient by IX.146a §5 (one axial vector and one with nonzero off-diagonal part). Thus on these planes $D=D_0$: any proper enlargement at $\pi$ would give a primitive row vector pairing into $\pi O_\pi$ against all $M_\pi$, and away from two $M$ is already self-dual. A full exchange would have $G=2h_i$ and $C=h_i^{-1}$. Both determinants of $h_i$ are one; for the first chart the diagonal entry $\eta$ of the inverse has valuation one, and for the second $\pi^2$ cannot be a negative square modulo four. Both contradict (3). The general proof also handles different moving planes at enhanced marks; it never splits a simultaneous elliptic generator into two integral scalar reflections.

For the fixed arithmetic quotient and compact nearby maps to which the chart argument of IX.41 §2 applies, the stronger identification statement gives the same local-to-global obstruction. Choose finite quotient charts along the old compact source with old lifts in $V$. By proper discontinuity, shrinking and compactness, any chart change needed sufficiently nearby preserves $K$: otherwise a constant subsequence of changes would identify two old periods in violation of the result. This includes newly split local inertia. The induced arithmetic action on $K$ is finite by definiteness at every embedding and preservation of the lattice intersection. After killing it and the finite chart inertia on a finite cover, projection of the positive-degree holomorphic period line into a constant $K$-bundle vanishes. This is a statement about nearby compact maps with those lifts and positive period degree. It is not an obstruction to arbitrary other degenerations, to changing the old extension action or passing to a subgroup that loses the required old operators, or to identifications outside the $E$-linear group. It does not assert an ample K3 family or a general K3 realization.
