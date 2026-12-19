# M113 · Affine degeneracy and sharpened sextic estimates

RationalStein, independent affine-drop argument and proposed numerical applications. §3 is an additional proof attempt (M117) using the odd prime-degree Hilbert comparison. The unconditional qualitative statements M105–M112 use no such comparison.

**Both refinements pass**, with the affine determinantal locus and generic-branch qualifications below. I get a stronger restricted-column inequality, quadratic support through sextic codimension **50**, and, separately, a new **actual codimension 85** algebraicity bound by combining the pencil trick with M49. The latter does not claim quadratic support.

### 1. Rank and degree audit

For any holomorphically varying subspace $D\subset S_a$ on a general branch open, set
$$
m=\dim D/(D\cap H_a),\qquad
p=\dim(D S_b+W)/W .
$$
If $m>0$, the refinement holds with $c,r_a$ replaced by $p,m$:
$$
\boxed{p\ge m+L-1.}
$$
Use a local complement of $D\cap H_a$, and the $p\times m$ multiplication matrix on **affine** $S_b$. M105 gives generic injectivity. Its rank-drop locus contains the origin; the dimension theorem applied to its graph and the universal rank-$<m$ variety gives codimension at most $p-m+1$, even when the projective rank-drop locus is empty. No estimate for zero columns ($m=0$) is intended.

If a component of codimension $<L$ existed generically, take a reduced dominating relative component, then the kernel incidence over its constant-rank smooth open, and use generic submersion vertically and over the branch. The horizontal lift need not keep $u$ fixed. The M105 numerators do not depend explicitly on $u$. Its argument gives $T_j(V S_{K-a})=0$ for the vertical multiplier tangent $V$; thus the degree-$b$ rank is at most $\operatorname{codim}V$. Pole reduction retains enough $g,h$ factors for the preceding vanishing, so each $T_j$ kills $J$. Induction gives the contradiction. This proof does **not** justify the estimate at an exceptional fixed fiber where the incidence does not move over the branch.

For the unconditional floor put $r=s-2a,\ p_0=r-b=K-a$. Then $p_0\ge d-2$ and $p_0+1\ge b+n-1$. For an apolar Hilbert function $t$, if $t_{p_0}>p_0$ we are done. Otherwise M44's strict drop applies successively from $p_0$ through $r-1$: the required base-point-free system is in degree $d-1\le p_0+1$. Symmetry gives $t_b\ge t_1+b-1$. Restrict the polars modulo the linear annihilator and choose $t_1$ general ones forming a regular sequence; their socle gives $t_1\ge\lceil r/(d-2)\rceil$. Thus one may use
$$
L=\min\{p_0+1,\ b-1+\lceil r/(d-2)\rceil\}\ge b+n-1.
$$
In particular the small-value hypothesis in the Macaulay/Green argument cannot simply be omitted; the separate $t_{p_0}>p_0$ case supplies it.

The degree assertion is correct. An integral $k$-fold $Y\subset X$, $k>n$, has integral class a positive multiple of $h^{2n-k}$ by integral weak Lefschetz, hence degree a positive multiple of $d$. Successive general hyperplanes give Hilbert-function **inequalities**, not necessarily equalities after saturation; the final distinct points project injectively to a line, giving the stated binomial lower bound. Equality for any $a\ge1,\ a<d$ forces $Y$ to span only $\mathbf P^{k+1}$: a larger span already increases the degree-one contribution to the iterated inequalities. Consequently $Y=X\cap\mathbf P^{k+1}$ by degree, and if $h_Z(a)$ achieves equality then $Z=Y$ since the degree-$a$ ideals coincide. Exact ambient support for $k>n$ follows by multiplying the component class by $h^{k-n}$; the $k=n$ ambient qualification remains indispensable.

### 2. Stronger apolar-column obstruction

For $D\subset I_a$ the rank floor can be replaced by
$$
\boxed{\max\{L_b(s-a),\ L_b(s+d-2a)-h_a\},}
$$
where $L_b(t)$ is any Jacobian-killed degree-$t$ rank floor. In particular $p\le q=c-h_d$.

For the first term repeat the induction with moments $\mathcal L_{n+1+j}(g^{2j+1}h^j\,\cdot)$ on $S_{s-a}$; the zeroth identity holds since $g\in I_a$. For the second use
$$
T_j=\mathcal L_{n+1+j}(g^{2j}h^{j-1}\,\cdot),\qquad j\ge1,
$$
on $S_{s+d-2a}$. For $v\in V$ lift vertically with $gv+u\eta\in W,\ \eta\in I_a$. Differentiating the apolar identity on the branch gives $\mathcal L_{n+2}(gwP)=0$ for $w\in W,\ P\in I_{s-a}$, and likewise for $\eta$. Thus $T_1(vP)=0$ there, losing at most $h_a$ ranks. For $j\ge2$ the ordinary vertical differentiation and the two horizontal numerators $g^{2j-1}h^{j-1}P,\ g^{2j-2}\eta h^{j-1}P$ give vanishing on $V S_{s-a}$ without further loss. The first Jacobian reduction retains $g$, the later ones retain the preceding moment. Both systems imply the full square moments and hence M105 support.

For sextics $a=2$, EQ3 gives floors $5,12,31$ respectively by packing $(4,4),(4,4,2),(4,4,4,2)$ in degree four. Hence if $I_2\ne H_2$,
$$
q\ge\dim(I_2/H_2)-1+\max(12,31-h_2).
$$
In particular $H_2=0,\ I_2\ne0$ forces $c\ge56$: for $z=h_2=6,\dots,20$ the lower bounds for $h_6=h_{12-6}$ from the degree-ten capped shadow are
$$
19,28,32,32,35,35,35,37,37,37,37,42,46,46,49.
$$
Add $20-z+\max(12,31-z)$. If $I_2=0$, the first 21 capped degree-ten monomials require at least 50 degree-seven divisors, so $h_5\ge50$. The strict middle inequality below makes $h_6\ge51$ in the relevant range. Thus **$c\le50$ forces an actual quadratic divisor support**, and through 55 it suffices that $I_2\ne0$ generically. This is stronger than the unrestricted $21+5-1=25$ obstruction.

### 3. Separate sextic improvement: algebraicity through actual codimension 85

Use M49's ordinary extension with $g_1\in I_5/J_5$, supplemented by V5.39's maximal-rank pencil savings. Write $\gamma_i=\dim(S/(W))_i$, $p_8=\dim S_8/(I_7 S_1)$. The sufficient inequality becomes
$$
\boxed{h_5+q+p_8+\sum_{i=9}^{24}\gamma_i<456.}
$$
Indeed restrict $g_1$ to the kernel of $g_1\mapsto[g_1u]$ for a maximal-rank linear $u$, costing at most $q$. For any $v$, $F^v(g_1)\in\operatorname{im}F^u$. The map $C_g([w])(P)=\mathcal L_{n+2}(wgP)$ on $I_7$ descends by differentiating the apolar identity. Symmetry $C_gF^u(k)=C_kF^u(g)$ gives $\mathcal L_{n+2}(g_1^2 S_1 I_7)=0$. Thus charge only $p_8-h_4$ for order two. Retain all free correction kernels and use M49's reduced dominating incidence for later orders. The parameter count is $455-\sum_{i=1}^5h_i-q$ or greater; subtracting the costs gives exactly the displayed strict sufficient inequality. No full period-scheme smoothness is needed.

Here are reproducible bounds for $c\le85$. Write $G(i,j,t)$ for the largest number of capped degree-$i$ standard monomials when the degree-$j$ count is $t$. Use EQ3 followed by [Clements–Lindström](https://doi.org/10.1016/S0021-9800(69)80016-5), i.e. count vectors in $[0,4]^6$ whose lexicographically largest degree-$j$ divisor lies among the first $t$. Adjoin $J$ to $(W)$ and $(I_7)$; this does not change their pieces from degrees six and seven respectively. The same comparison applies to the inverse systems below, which all kill $J$.

* $h_5+q\le84$. For general $\ell$, put $z_i=\dim(A/\ell)_i$. [Green's theorem](https://doi.org/10.1007/BFb0085925) gives $z_6\le28$ from $85=\binom96+\binom55$. V5.39's commuting multiplication proof excludes $z_6=0$. For $1\le t\le28$, capped growth gives $G(7,6,t)<t$. The restricted quintics remain base-point-free. Thus $h_6-h_5=z_6-z_7\ge1$.
* The upper bounds for $\gamma_9,\ldots,\gamma_{16}$ from $G(i,6,85)$ are $91,74,55,36,20,10,4,1$, and later values vanish. Also $p_8\le G(8,7,h_5)$.
* If $\gamma_r>0$, take $0\ne\beta\in\Gamma_r^*$ with apolar ideal $B$ and sixth value $t$. For $\Delta=B_5\lambda$ the degree-six value of its common apolar quotient is $\dim S_1\Delta\le\dim B_6/W\le85-t$. Consequently
$$
h_5\le \dim(S/B)_5+\dim\Delta
\le G(r-5,r-6,t)+G(7,6,85-t).
$$
The first term uses apolar symmetry of $\beta$, not symmetry of the common apolar quotient. For $r=14$, packed divisors give $52\le t\le85$, and the maximum of the right side is 80. For $r=15$, $62\le t\le85$, maximum 71.

Therefore when $h_5\le71$, the cost is at most $84+71+291=446$. For $72\le h_5\le80$, $\gamma_{15}=0$ and the cost is at most $84+85+286=455$. For $81\le h_5\le84$, $\gamma_{14}=0$ and it is at most $84+87+276=447$. Here $G(8,7,71),G(8,7,80),G(8,7,84)=71,85,87$. M49 constructs the noncone extension, then M48 gives the rational surface combination and specialization. This uses the project's EQ3 and geometric extension theorems, not a conjectural unrestricted EGH comparison. The cap counts were computed directly by finite exponent enumeration.

### 4. High relative codimension is genuine

Use M78/M90 with **strict** pair degrees $a=\lfloor(d-1)/2\rfloor,\ b=d-a$, not balanced ones. For fourfolds the compressed surface transfer has $I_a=H_a=\langle M\rangle$, since the surface ideal starts at $d-1$ and varying the partner fills $M S_b$. Its actual codimension is
$$
C=D_d-D_a-D_b-2d^2-9,\qquad q=2(d^2-4).
$$
For sextic $(2,4)$, $C=234,\ q=64$, well outside the codimension-only bounds. As $d\to\infty$, $C/D_d\to15/16$. In dimension $2n$ take all $n-1$ pairs strict of this type; their low factors cut joint support of dimension $n+1$, and the limiting proportion is $1-2(n-1)/2^{2n+1}\to1$. The M78 choice retains rational Hodge rank one and exclusion of bounded-degree nonambient witnesses. These are examples of the structural support criterion at high codimension, not a universal claim that large codimension forces a nonzero colon.
