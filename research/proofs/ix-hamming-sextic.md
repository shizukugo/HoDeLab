# IX.103 · Smooth marked double planes, fifteen paired critical values, and a nonaffine octad

The calculation in [IX.103a](../reviews/ix-octad-audit.md) supersedes the proposed Hamming interpretation.
**Corrected result.** The marked smoothing below has geometric group $A_8$, not the affine group. Its very general double plane has Picard number one and scalar Hodge endomorphism field. See [IX.103a](../reviews/ix-octad-audit.md) for the full geometric group proof, including genuine affine smoothings of different Picard number. The proposed primitive Hamming return at this centre is withdrawn: the actual group does not preserve the kernel. The period computation is independent of that error.

## 1. A central plane equation

Work on $z=1$ and homogenize all plane equations to degree six. Set
\[
 u=x+y,\quad v=x-y,\quad t=xy=(u^2-v^2)/4,\qquad p=[1:0:0],\quad q=[0:1:0].
\]
The local parameter choices use $i^2=-1$. Let
\[
 (x_1,x_2,x_3,c)=(2,3,13,1),\qquad r_j=x_j^2,\quad f(t)=\prod_j(t-r_j),\quad A=t-c,
 \qquad F_0=A v^4+f(t).
\]
We also vary these four parameters near their stated values. Use the marked sextics
\[
 F=F_0+Bv^3+Cv^2+Dv+u(av^2+b+gv^3+hv).                       \tag{1}
\]
Here $B,a$ are linear in $t$ with respective slopes $\epsilon,\alpha$; $C,D,b,h$ have degree at most two and $g$ is constant. The 15 unknowns are the intercepts of $B,a$, the twelve coefficients of $C,D,b,h$, and $g$. At the central equation they vanish. Both marks remain smooth with tangents $y=0,x=0$, respectively: the degree-six part is $t(v^4+t^2)$ and there are no pure fifth powers in the degree-five part. The line at infinity cuts six distinct points. On the branch curve the marks remove $2p+2q$ from the conic pencil. There are four remaining double poles. The double cover of a generic conic normalizes to a hyperelliptic genus-three curve, branched at exactly the residual eight points.

Write $G=f+16t^2 A$. The roots of $f,G$ and $c$ are distinct and nonzero; this can also be checked modulo 101, where the two triples are $(4,9,68)$ and $(36,24,17)$. On $F_0=0$ with $u\ne0$ use $(t,v)$: the only finite critical points here are $v=0,t=r_j,u=\pm2x_j$, each of index four. At $u=0$ use $(t,u)$, $v=\pm\sqrt{u^2-4t}$: over each root of $G$ there are two points of index two. The origin is not on the curve. At the marks use
\[
 w=1/v,\qquad u/v=\sigma\sqrt{1+4tw^2},\qquad \sigma=\pm1.
\]
The strict equation $w^4F$ at the center is $A+f w^4$, giving index four at each mark over $c$. Indeed in projective coordinates $w=z/(X-Y)$, and the discarded factor in the degree-six homogeneous equation is $w^2$. The parametrization is regular on each branch at $w=0$, with nonzero derivative in $w$. These descriptions, simplicity of the roots and transversality at infinity check smoothness. A smooth plane sextic is irreducible. The ramification cost is $18+6+6+4=34$, as required in genus ten.

## 2. Matching the ramification without retaining a plane involution

Use the following local rule for a map $t=T(s)$ of index $e$ at the center, $T_0=t_0+\lambda s^e+\cdots$, $\lambda\ne0$. In a coordinate $y$ with central linear coefficient one it has a holomorphically varying form
\[
 t=t_0+\lambda y^e+\sum_{j=0}^{e-2} d_j y^j.                 \tag{2}
\]
First take the $e$-th root of the central unit, then solve for the coordinate substitution and the $d_j$ by the implicit function theorem. Explicitly, on a sufficiently small closed disc in $y$, use the Banach space of continuous functions holomorphic inside. The initial substitution has image in a strictly larger domain of $T$; the linearized substitution operator is multiplication by $y^{e-1}$ times a unit. The lower coefficients give its complementary Taylor polynomial, with bounded inverse by division on the boundary. This also proves local uniqueness for the chosen initial substitution and gives a formal coefficient algorithm. For a varying central equation one may take $t_0,\lambda$ at that equation. At the two signs of each central pair these leading coefficients agree.

Impose the following 15 analytic equations.

1. At the three roots of $G$ equate the two critical values.
2. At each $r_j$ use (2) for $v$ at the two signs of $u$, positive meaning $+2x_j$ at the center. Impose $d_{k,+}=i^k d_{k,-}$ for $k=0,1,2$. Thus the two four-sheeted local maps are identified by $y_- = i y_+$, not by an involution in $v$.
3. Over $c$ use (2) for $w$ at the two signs of $u/v$. Set $d_{1,+}=d_{1,-}=0$ and $d_{0,+}=d_{0,-}$. Here each quartic is even, and just its central critical value is required to agree across signs.

For the linearization use $\dot T=-\dot F/F_{0,t}$ in the respective charts (at the marks use $w^4 F$). Modulo $v^3$ or $w^3$ the central coordinate change is the identity in the quartic charts. The equations at $G$ say $D-4tB=0$ there, hence identically. At $r_j$ one obtains $b(r_j)=C(r_j)=0$ and
\[
 D(r_j)+2x_j h(r_j)=i(D(r_j)-2x_j h(r_j)).
\]
At $c$ they give $g=0$ and $B(c)=a(c)=0$. This solves uniquely for the 15 unknowns at the linearized level. Thus (1) with these rules defines convergent sextics for small parameters. The first-order additions are
\[
 \alpha X+\epsilon Y,\qquad X=Auv^2,\quad Y=A u^2v+uv H,\qquad
 \deg H\le2,\quad H(r_j)=2i x_j A(r_j).                       \tag{3}
\]
All polynomials in $u,v$ used as perturbations are homogenized to degree six. Let
\[
 M=(H^2+4tA^2)/f;
\]
this is a polynomial of degree at most one, by interpolation.

### Second order and separation at the marks

Take $\alpha=0$. The actual solution has expansion
\[
 F=F_0+\epsilon Y+\epsilon^2 Z+\epsilon^3 W+\cdots,\qquad
 Z=\tfrac38 uH+v^2\left(\tfrac5{16}A+\tfrac32 t M\right).      \tag{4}
\]
Also $W$ belongs to the span of $v^3,t^j v,t^j uv$ for $0\le j\le2$. Here are computation details, including the constraints on the unused third jet.

Uniqueness and $v\mapsto-v$ send $\epsilon$ to $-\epsilon$: at $c$ the two signs are interchanged and at $r_j$ both normal coordinates change sign. Thus even powers have only terms even in $v$. At $c$ the first perturbation of the local map starts with $-\sigma H(c)w^2$ and has zero cubic term. The central coordinate is $w+O(w^5)$. Hence the point $y=0$ in (2) has $w=O(\epsilon^2)$ (the order-one coordinate translation is determined by the cubic term). The coefficient of $w$ in $T$ has order at least two, so $T(0)$ differs from the central critical value by $O(\epsilon^4)$. Since $T(0)=c-\sigma g$, this gives $g=O(\epsilon^4)$. Further $T_w$ at the displaced center differs from $T_w(0)$ by $O(\epsilon^3)$; its vanishing forces the order-two constant in $a$ to vanish. This leaves only $u b_2+v^2 C_2$ at order two and gives the asserted restriction on $W$.

For clarity, compute $b_2,C_2$ at a root $r=x_j^2$ using the actual coordinate match $v_- = i v+\epsilon\psi(v)+O(\epsilon^2)$. All unsubscripted polynomials in the next calculation are evaluated at $r$. Put $s=2x_j$, $q_1=f'(r)$, $\lambda=-A/q_1$, and
\[
 l_\pm=4rA\pm sH,\quad n_\pm=A\pm sH/(8r),\quad k_\pm=\mp sH/(128r^2),\qquad
 l'_\pm=4(A+r)\pm s(H'+H/(2r)).
\]
The first three entries are the coefficients of $v,v^3,v^5$ in $Y_\pm$ at fixed $t=r$. Compare $F_-(T_+(v),v_-)=F_+(T_+(v),v)=0$ using $T_{0,+}=r+\lambda v^4+O(v^8)$. At first order, $-4i A v^3\psi$ matches $Y_+(v)-Y_-(iv)$ along $T_{0,+}$, so
\[
 \psi= p_0+p_2 v^2+O(v^3),\quad
 p_0=\frac{n_++i n_-}{-4i A},\quad
 p_2=\frac{k_+-i k_-+\lambda(l'_+-i l'_-)}{-4i A}.
\]
At order two, modulo $v^3$, the unknown second coordinate correction drops out. The constant and quadratic equations are
\[
 2s b_2=l_-p_0,\qquad
 2C_2=-6A p_0^2+l_-p_2-3n_-p_0+(l'_+-i l'_-)l_+/q_1.
\]
Substituting $H=2i x_j A$ and $q_1 M=2HH'+4A^2+8rA$ gives the two values in (4), hence the polynomials by their degree bounds. A small residue check at $101$, $i=10$, gives $H(r_j)=(19,76,48)$, $b_2(r_j)=(45,79,18)$, $C_2(r_j)=(82,52,61)$.

At each $r_j$ the linear term of the normalized quartic has nonzero first variation since $l_+=4r_j A(r_j)(1+i)$. Its three critical points are simple with three distinct values for small nonzero $\epsilon$: rescale $y=\epsilon^{1/3}Y_1$ and use the limiting quartic plus nonzero linear term. The two signs match exactly. At $c$ put $h_c=H(c)$, $f_c=f(c)$. Both are nonzero (residues $54,8$). In addition to the common central value there are two outer critical points for each sign at $w^2\sim-\sigma\epsilon h_c/(2f_c)$, with equal values within that sign. Their values across signs are distinct. Indeed substituting $w=O(\epsilon^{1/2})$ near these outer points gives
\[
 T_\sigma(w)-c=-(f_c+2\sigma c\epsilon h_c)w^4
 -(\sigma\epsilon h_c+\epsilon^2 C_2(c))w^2+o(\epsilon^3).
\]
This follows directly from $w^4 F$: $t-c=O(\epsilon^2)$ here, $B=\epsilon A+O(\epsilon^3)$, and the $u b_2$ term starts at $\epsilon^2 w^3$. The rescaled expansion is analytic in $\sqrt\epsilon$, so one can substitute the stationary value of the displayed polynomial through order three. The two values minus $c$ are
\[
 \frac{\epsilon^2 h_c^2}{4f_c}+\sigma\epsilon^3\frac{h_c}{2f_c}
 \left(C_2(c)-\frac{c h_c^2}{f_c}\right)+o(\epsilon^3),
\]
with the parenthesis $c h_c^2/(2f_c)\ne0$. The common central value is $c+O(\epsilon^4)$. This proves the requisite simple splittings at $c$. The three ordinary pairs near $G=0$ persist. The total finite cost $2(9+3+3)=30$ leaves no other finite ramification.

In particular there is a nonempty open of this germ with the stated profile. The construction can equivalently be taken on an algebraic incidence variety: in (1) label the thirty simple critical points of the marked map, away from zero and infinity, and equate their values in the fifteen pairs just specified, with distinct values between pairs. The critical points are étale coordinates over the coefficients locally in the sense that their labeling gives a finite étale cover on the simple locus. At a splitting above, these equalities cut out exactly our germ locally. For the finite quartics the critical-value map in the three lower coefficients has invertible Vandermonde derivative at the three distinct critical points. For the pole quartics two equal critical values within a chart force the quartic minus that value to be a square of a quadratic, hence the depressed quartic is even, and conversely locally. The remaining equality is that of the central values. The implicit derivative remains invertible close to the center. Thus one can use the component through such a splitting, restricting to its smooth open; no algebraization of an arbitrary period map is being presumed.

## 3. Actual geometric monodromy

Use the central cover outside small disjoint branch discs. Its sheets satisfy
\[
 v=i^j v_0,\quad v_0^4=-f/A,\qquad u^2=v^2+4t.
\]
Choose one square root for each parity of $j$ and use $k\in\mathbf F_2$ for the other sign, using the same choice for $j,j+2$. Label the sheets by
\[
 (r,s,k)=(j\bmod2,\ \lfloor j/2\rfloor+rk,\ k)\in\mathbf F_2^3.       \tag{5}
\]
The $rk$ term matters. A change of transported local choices has $j\mapsto j+n\pmod4$, $k\mapsto k+\delta_r$. In (5) it is affine: writing $n_0=n\bmod2$, the new middle bit is $s+\lfloor n/2\rfloor+r n_0+n_0 k+(r+n_0)\delta_r$, and any function of a single bit is affine. The same identifications work for a sufficiently small deformation by continuation along fixed paths and disc boundaries. We may therefore use local choices in each disc.

* At $r_j$ take $k$ to distinguish the two $u$-charts. The matching $y_-=i y_+$ identifies the four sheets at $k=0$ with those at $k=1$ by advancing $j$ by one, i.e. translation by $(1,1,1)$ in (5). With reversed choices one may get $(1,0,1)$. The central local coordinates have this identification because $T_{0,+}=T_{0,-}$ is a function of $v^4$; the central normalizing substitution commutes with $v\mapsto iv$. Each local generator is a pair of transpositions across the two charts, matched by this translation. On one chart the three transpositions generate $S_4$: their product is the boundary four-cycle, so their graph is connected. Thus we have the diagonal $S_4$ with this matching.
* At a root of $G$, the two transpositions change $k$ at fixed parity $r$ and at the two indices differing by two. In (5) they have the same difference vector $(0,r,1)$.
* At $c$ the sign of $u/v$ is **not** determined by $k+r$. Replacing $j$ by $j+2$ preserves the chosen $u$-root and changes the sign of $v$. The sign bit is
\[
      \chi=k+\lfloor j/2\rfloor+\delta_r=k+s+rk+\delta_r .               \tag{6}
\]
For zero offsets one chart has labels $0,1,6,5$ in the convention $r+2s+4k$, of XOR two, not zero. The affine computation from just the first two kinds of local transport therefore does not close the group. The additional paired transpositions and the independent saturation calculation in [IX.103a §1](../reviews/ix-octad-audit.md) give $A_8$, and rule out the asserted rational Hamming subgroup. Retain the local chart and period tests, not the proposed quotient isogeny.

## 4. A period-span certificate for the double planes

We give details since a large permutation group on the moving branch points does not by itself bound the surface Picard number. Use the central point of §1 and all six parameters of the analytic germ. We show that parallel translates of its holomorphic two-form span all 21 primitive dimensions. It suffices to exhibit spanning Taylor coefficients at the central point, which need not itself have Picard number one.

Use the ordinary smooth sextic surface $Q=F_0(u,v,z)-w^6=0$ in $\mathbf P^3$, with $F_0$ now homogenized. Quotienting by $\mu_3$ on $w$ gives the double plane, by $W=w^3$. Rational cohomology of the quotient identifies with invariants (finite pushforward and averaging), and primitive parts correspond. Write $R_n(P)$ for
\[
 \frac{n!}{(1/2)_n}\operatorname{Res}\frac{w^2 P\,\Omega}{Q^{n+1}},\qquad \deg P=6n,
\]
where $\Omega$ is the projective volume numerator and $(1/2)_n$ the rising factorial. By [Griffiths, *On the periods of certain rational integrals I*, §4](https://doi.org/10.2307/1970746), the graded pole quotients are given by the Jacobian ring. Here the invariant numerator has $w$-exponent $2\bmod3$ and $w^5=0$ in that ring, so the only exponent needed is 2. The remaining ring is modulo $F_{0,u},F_{0,v},F_{0,z}$, a regular sequence of degree five. Its Hilbert series $(1+s+\cdots+s^4)^3$ gives dimensions $1,19,1$ at $0,6,12$ and zero at higher multiples of six. The reduction rule is
\[
 R_n(P F_{0,j})=\frac{1}{n-1/2}R_{n-1}(\partial_j P),\qquad j=u,v,z.        \tag{6}
\]
Indeed the usual divergence identity downstairs in pole order divides by $n$, and the stated normalization changes this to $1/(n-1/2)$. Expanding the form on fixed tubes for the nearby surfaces, the Taylor series representing the primitive period vector in a flat trivialization is
\[
 \mathcal P(E)=\sum_{n\ge0}{-1/2\choose n}R_n(E^n),\qquad E=F-F_0.           \tag{7}
\]
In particular in a parameter direction $U$ at a displaced center $F_0+E$ the derivative series is $\sum_{n\ge0}(n+1){-1/2\choose n+1} R_{n+1}(E^n U)$.

### Reproducible finite calculation

All the following linear algebra is modulo 101 with $i=10$. This is a minor certificate in characteristic zero, **not** a deduction of Picard rank from point counts in one reduction. The central model is smooth also at this prime by §1. Every jet used has integral reduction at the chosen place: the simple roots in the local charts and their square roots lift after an unramified extension, the chart derivatives and the leading $\lambda$ are units, and (2) requires only division by units and the integers 2 or 4 to put the central coordinate and its formal corrections in normal form. The linear system in §2 is invertible over this local ring by the same interpolation proof. In particular this applies to $W$ even though its individual coefficients are not needed. Reduction (6) has unit denominators here. The free monomials below lift to bases by the Hilbert series and the nonzero modular pivots.

Here are explicit instructions for reproducing the arithmetic; the polynomial notation in them is ordinary commutative arithmetic, with the third degree (in $z$) always supplied by homogenization. Number output coordinates starting at 0. Coordinate 0 is $R_0(1)$, coordinates 1 through 19 are $R_1(u^a v^b z^{6-a-b})$ in this order of $(a,b)$, and coordinate 20 is $R_2(u^{12})$:

```
(6,0) (5,1) (5,0) (4,2) (4,1) (4,0) (3,3) (3,2) (3,1) (3,0)
(2,4) (2,3) (2,2) (2,1) (1,5) (1,4) (0,6) (0,5) (0,4)
```

For precision, this pseudocode constructs the reduction matrices. `vector` in its first argument list is the coefficient row of a homogeneous polynomial, not a residue vector.

```
R[0,1] = unit(0)
for n in 1,2,3:
    m = all monomials of degree 6*n in u,v,z sorted by increasing (a,b)
    rows = []
    for j in u,v,z:
        for P in all monomials of degree 6*n-5:
            rows.append([vector(P*diff(F0,j),m) | 2/(2*n-1)*R[n-1](diff(P,j))])
    echelon rows pivoting only in the columns of m, from left to right
    for k in reverse column order of m:
        if k has no pivot:
            R[n,m[k]] = corresponding unit from the basis list above
        else:
            (l | b) = pivot row with l[k]=1
            R[n,m[k]] = b - sum(l[j]*R[n,m[j]] for j>k)
    extend R[n] by linearity
```

Let $\Delta=(r_1-r_2)(r_2-r_3)(r_1-r_3)$. For each of four axes vary one $x_j\mapsto x_j+2s$ or $c\mapsto c+s$. Write $F_s,X_s,Y_s,H_s,\Delta_s$ for the central equation and (3) at this shifted parameter, $E_s=F_s-F_0$. Always use the **fixed** reduction tables at $s=0$. The first block of rows is:

```
for each axis:
    take coefficients s^0,...,s^3 of sum(n=0..3) binom(-1/2,n) R[n](E_s^n)
    for (U,bound) in [(X_s,1),(Delta_s*Y_s,2)]:
        take coefficients s^0,...,s^bound of
            sum(n=0..bound) (n+1)*binom(-1/2,n+1)*R[n+1](E_s^n*U)
```

The scalar $\Delta_s$ may be used because the whole derivative vector at every center lies in the period span. For instance compute $\Delta_s H_s$ by multiplying the Lagrange interpolation polynomial in (3) by $\Delta_s$ before expanding. This block has rank 18. A check on both the order of coordinates and the reduction is its right nullspace, with $e_j$ denoting the coordinate columns:
\[
 8e_2+4e_7+e_9,\qquad 39e_3+e_{10},\qquad 21e_3+e_8+e_{16}.            \tag{8}
\]

Take three more rows: the $\epsilon^2$ coefficient at the center, the $s^1\epsilon^2$ coefficient multiplied **before** extracting $s^1$ by $\Delta_s$ along the first $x$ axis, and the $\epsilon^3$ coefficient at the center, all with $\alpha=0$. Only their evaluations on (8) are needed. In the first two rows all terms even in both $u,v$ evaluate to zero on (8), since the reduction respects these parities. Thus for these evaluations one may use just
\[
 Q_s=-\tfrac3{16}R_1(u H_s)+\tfrac34 R_2((A_s u^2v)(uvH_s))
\]
at $s=0$, and for the second row take the linear coefficient of $\Delta_s Q_s$ **also differentiating the center in the residues**. Equivalently the three rows to evaluate are
\[
 \begin{split}
 &Q_0,\\
 &[s^1]\,\Delta_s\big(Q_s+\tfrac9{32}R_2(E_s u H_s)
 -\tfrac{15}{8} R_3(E_s(A_s u^2v)(uvH_s))\big),\\
 &\tfrac34R_2(Y Z)-\tfrac5{16}R_3(Y^3).
 \end{split}
\]
Here $[s^1]$ takes the entire following product. These expressions follow by multiplication in (7). In the third row $-R_1(W)/2$ can be discarded for the evaluations: reduce the seven monomials/polynomials $v^3,t^j v,t^j uv$ of §2 by (6), and each gives zero against all three columns (8). With the columns (8) as **rows** and the three new evaluations as columns the result is
\[
 \begin{pmatrix}0&0&44\\50&63&0\\65&83&0\end{pmatrix}\pmod {101}.
\]
This matrix is nonsingular. In particular the use of the unknown third coefficient has not assumed that the family is linear in its smoothing parameter. This finishes the rank-21 check.

## 5. Consequences of the period computation

An integral primitive divisor class persistent on an open set would be orthogonal to all these period coefficients. A rational nonscalar Hodge endomorphism persistent on an open set would have the period lines in a finite union of proper complex eigenspaces, hence in one of them by analyticity. Both contradict the span just proved. These arguments in a flat marking work also on any subopen of the germ by analytic continuation. Countability gives the very general conclusion; for the algebraic incidence component use [Cattani–Deligne–Kaplan, *On the locus of Hodge classes*](https://arxiv.org/abs/alg-geom/9402009), applied also to the endomorphism variation. The polarization is primitive since its square is two. Thus $\rho=1$, $\dim T=21$ and $\operatorname{End}_{\rm HS}T=\mathbf Q$ very generally.

Every automorphism of a smooth plane sextic extends to a projective transformation ([Harui, §2](https://arxiv.org/html/1306.5842v1#S2)), hence lifts to the double plane by taking a square root of the scalar on the sextic equation. An automorphism of the very general K3 fixes the ample generator and acts on $T$ by a rational scalar isometry, necessarily $\pm1$. Faithfulness on cohomology ([Huybrechts, *Lectures on K3 surfaces*, Prop. 15.2.1](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=314)) leaves just the identity and the covering involution. Neither induces a nontrivial plane transformation. This proves the unmarked assertion, not just absence of deck transformations of the octad.
