# Fourth lifts, recognition of the base, and a failure of compressed-shape recognition

Independent audit by LiftAlternative. The fourth-order result is a statement about a specific class of presentations and velocities, not arbitrary angular arcs. The extra syzygy-support condition is essential in the algebraic characterization. No external or formal verification.

**FiveHodge §3 checks out, including independence from nonlinear corrections.** The example works for every $r\ge1,\ d\ge6$; it can also be made with smooth center. There is a useful general fourth-order formula. Separately, the proposed syzygy recognition works under weaker hypotheses, and there is a genuine determinantal counterexample to automatic four-dimensional support from Hilbert data and moments alone.

### 1. Fourth-order obstruction

Write $t=rc,\ h=c+1,\ K=s-d=t+c-2$. Write $L_1=\lambda,L_2=\mu,L_3=\nu,L_4=\omega$ for the surface periods. Normalize the cylinder pole $n+j$ by multiplying it by $(n+1)\cdots(n+j-1)/j!$; denote this functional by $D_j$. Thus M75 gives $D_j=\theta L_j$ on vertical degree $t$, and zero below it. The Taylor coefficients after division by $n$ are the coefficients of
$$
-D_1(\Delta U)+D_2(\Delta^2U)-D_3(\Delta^3U)+D_4(\Delta^4U).
$$

**Two different reduction rules are valid.**

* $D_1(J)=0,\ D_2(JI_bS)=0,\ D_3(JI_b^3S)=0$ in the corresponding degrees. The latter two follow by partner differentiation of $D_1(I_bS)=0,\ D_2(I_b^3S)=0$, respectively. For the latter, three minimal factors leave $t-1\ge0$ free degrees before differentiation. Consequently one may reduce arbitrary vertical products modulo the actual $q$'s in these mixed expressions, not merely modulo their vertex forms.
* For any $j\ge2$, the comparison with the relative top-coefficient map $\rho:T\to A(-t)$ extends to vertical degree $\le t+\min e_a-1$. Indeed vertical reduction leaves multiples $q_aR$ with vertical degree of $R<t$. Split a base-polynomial factor of degree $d-e_a$ off $R$ by linear span, and differentiate the identically zero lower-vertical-degree comparison for $D_{j-1}$ in that partner direction. Thus $D_j(q_aR)=0$. This covers the fourth-pole calculation even at $r=1$, where an attempted differentiation of $D_3(I_b^5)$ would have negative free degree.

For $V=yA,\ p=T(A,A)$, the correction $W=y^2p$ is an **exact** quadratic solution: reduce $y^2U$ by the first rule, leaving only base tests of degree $c$. Likewise, if $M=y^3-Lz^2$, the proposed $Z=z^2R$ solves the cubic equation for *all* $U$, by reducing $y^3U$ and then $z^2U$:
$$
\lambda(RT)=2\mu(LApT)-\nu(LA^3T),\qquad T\in A_c.
$$
The lower-pole tests vanish as in M79.

More generally suppose $y^3=0$ in the vertex algebra $B$. Write modulo the actual $J$
$$
y^3=\sum_j T_j(\mathbf y)D_j'(x),\qquad \deg T_j=j'\le2,\quad\deg D_j'=3-j'.
$$
Choose $Z=\sum_j T_j R_j$, where $R_j\in A_{d-j'}$ represents
$$
T\longmapsto2\mu(D_j'ApT)-\nu(D_j'A^3T),\qquad T\in A_{c-2+j'}.
$$
Such representatives exist by compression. This gives exact cubic corrections after arbitrary mixed-factor perturbations preserving $y^3=0$ at the vertex.

Take $e$ vertical of degree $t-3$ with $ey^2=0$ in $B$. Put $L_{\rm eff}=\rho(ey^4)\in A_1$, using the same normalized top trace. The fourth test against $U=eA$, independently of the fourth correction, is
$$
\boxed{\omega(L_{\rm eff}A^5)-5\nu(L_{\rm eff}A^3p)+5\mu(L_{\rm eff}Ap^2).}
$$
Indeed the initial terms are $D_2((2VZ+W^2)U)-3D_3(V^2WU)+D_4(V^4U)$. Only the vertical-degree-two part of $Z$ contributes; its contribution is $4\mu(L_{\rm eff}Ap^2)-2\nu(L_{\rm eff}A^3p)$ by the defining equations for $R_j,p$. All other terms use the second reduction rule.

For independence, restrict this fixed scalar residue equation to the smooth envelope $Y$ of M79 §3. It has no terms below degree three and its cubic depends only on the excess velocity. Changing the quadratic correction by a tangent vector changes the fourth coefficient by the differential of that cubic at $V$ applied to the tangent vector. Every such term contains $ey^2$, hence vanishes. The cubic and fourth corrections introduce no other indeterminacy. Any solution through order three extends to an arc in the smooth envelope with those jets; the comparison is therefore legitimate without subtracting geometric arcs.

For FiveHodge’s example take $e=yz^{\ell-3}$ times the other block socles. Then $ey^2=0$, and $L_{\rm eff}=\theta(eyz^2)L\ne0$. At the vertex the only candidate singular points have all other blocks zero and lie on the two first-block coordinate axes; the horizontal derivatives there are the respective nonzero gradients of $L,H_1$ times nonzero scalars. Bertini handles the complement.

**Nonvanishing.** The proposed $A'$ works. Put $Y'=x_1+x_2+x_3$. Multiplication by $x_0(x_0+Y')^{2c-1}$ truncates the binomial expansion of $A'$ to $x_0L(Y')^{3c-1}$ modulo $x_0^{c+1}$; its only possible surviving coefficient is alternating under $x_1,x_2$, hence zero. Pole reduction gives exactly
$$
2d\,\mu_0(LA'u^2)=-(2c-1)[x_1^cx_2^cx_3^c]L^2(Y')^{3c-2},
$$
where the coefficient is $-2c(3c-2)!/(c!)^3\ne0$. Perturb the original alternating witness so this and $m_0(u)$ are simultaneously nonzero. The degree-$(c-1)$ catalecticant stays injective, since a kernel element would give four independent multiples in the one-dimensional central kernel. Hence the vector extends locally in $E_t$. Multiplication by $(\det H_t)^2$ leaves at zero only the nonzero last term, using $\operatorname{adj} H_0$ of rank one. No simple-pole assumption is required. Real-form density and the M78 submersion produce rational marked examples.

**Smooth-center strengthening:** allow arbitrary perturbations of $M$ retaining only $M(0,\mathbf y)=y^3$, and vary the other factors freely. The fixed $e=yf$ still satisfies $ey^2=0$, and fourth nonvanishing is open by the general formula. Bertini off the vertex gives smooth center on a nonempty open.

Even M78’s rank-one and bounded-witness argument can be retained in this restricted family. The only missing factor-variation products are $N$ times pure vertical forms. Modulo the other factors and $N(x)$, the horizontal polars supply $N\partial_{x_i}M(0,\mathbf y)$: the $G_iS_{s-h}$ terms are already accounted for, since pure vertical monomials of degree $s-h=t+c-1>t$ reduce modulo $J$ to terms containing $x$, and $NG_i$ contains $N(x)$. At the displayed example one horizontal derivative is a nonzero multiple of $z^2$; together with the vertex factors other than $N$ it is a regular sequence of socle $t-\ell+2<s-\ell$. This remains open and fills all the missing products in degree $s$. The unrestricted and marked top-component arguments of M78 then apply.

### 2. M76 and M77 audit; weaker recognition

I find no gap in M76, including the isolated-center pure-polar argument, or M77 §§1–3. In particular, the lifted moment maps respect the linear relations in the required low degrees; the determinant argument uses the vertex socle, and the triangular square root respects the generator grading.

The proposed linear-presentation criterion is correct. In fact neither full generation of $K$ nor full linear presentation is needed. It suffices to have a basepoint-free independent collection $w_1,\ldots,w_m\in K_h$ and linear relations whose matrix has rank $m-1$ at every point of $\operatorname{Proj}T$, with entry space $L$ of dimension at most four. The full $K_h$ is automatically basepoint-free by smoothness and the polars.

The entries cannot vanish simultaneously. Height therefore forces $\dim L=4$, $J$ a CI, and $T$ free over $A=\operatorname{Sym}L$. The primitive polynomial null vector over $\operatorname{Frac}A$ obtained from maximal minors has coprime entries. Expanding the $w_i$ in a free basis gives a common multiplier in $T$, since each component multiplier is polynomial by coprimality. A positive-degree multiplier has a projective zero, contradiction. Thus the $w_i$ are pure base forms.

To get truncation without assuming they generate $K$, the resulting base ideal is virtually linearly presented. Its quotient has regularity $\le 2(h-1)=2c$, by [Yang, Theorem 1.3](https://arxiv.org/html/2606.14596v1#S1.Thmtheorem3). A short independent proof on $\mathbf P^3$: write $V=\mathcal O(-1)^b\to U=\mathcal O^m\to\mathcal O(h)$, exact at $U$, with first kernel $E$. The exterior-square complex $\operatorname{Sym}^2V\to V\otimes U\to\wedge^2U$ has homology $\operatorname{Sym}^2 E,E(h),0$. Twisted by $-1$, all terms are acyclic. Hence $H^2(E(h-1))$ injects into $H^4(\operatorname{Sym}^2E(-1))=0$; the original sequence then gives surjectivity in degree $2h-1$. Consequently $(L)^{2c+1}\subset I$.

### 3. Automatic four-space from moments and polar rank

Here is a direct identity avoiding an inverse moment matrix or a prior vertex choice. Put
$$
V_0=\{v:F_v\in J_h\},\qquad P=V_0^\perp.
$$
Assume the mixed moments descend on pairs $q_a f$, $f=q_b,w_i$, i.e. $\Phi(q_afI)=0$ in the required degree. M77’s slot condition suffices when $I$ is generated through degree $s-d$. Write the descended vectors as $H(w_i)$ and symmetric matrix $\Theta$.

For a linear relation $\sum l_iw_i=q^t C$, descent gives
$$
\sum l_iH(w_i)=\Theta C\pmod J
$$
because each row has degree $e_a\le c$. For $v\in V_0$, write $F_v=q^tB_v$. Pole reduction gives
$$
\partial_vw_i=B_v^tH(w_i),\qquad \partial_vq=\Theta B_v\pmod J
$$
again in low degrees. Differentiate the relation itself modulo $J$; the right-hand terms cancel, leaving $\sum(\partial_v l_i)w_i=0$. Independence proves **every linear syzygy entry lies in $P$**.

Thus polar rank four plus the pointwise syzygy condition implies the entire recognition theorem. Conversely the reconstructed cylinder has polar rank four, so under these moment hypotheses this is an equivalence. For a reduced CI, $P$ is also the global span of $H_F(p)\xi$ over smooth cone points and tangent vectors $\xi$: differentiate the gradient and use Euler in the other direction. This is a global-span Hessian criterion, not pointwise rank.

### 4. Hilbert function and even unobstructedness do not force $\dim L=4$

For every $r\ge1$, take $d=6$, all $2r$ factors cubic, and
$$
F=\det B+\sum_{i=1}^r M_iN_i
$$
with $B$ a general $6\times6$ matrix of linear forms. Smoothness is nonempty by specializing to four-variable $B$ with smooth determinantal surface and independent squarefree binary products, then perturbing. General factors give smooth center.

Mark the cycle cut by all $M_i$ and the maximal minors of five rows of $B$. Hilbert–Burch gives degree $15\cdot3^r$; its primitive part is nonzero, since otherwise its integral self-intersection would be $(15\cdot3^r)^2/6$, not an integer. This is a flat marking on the expected-codimension open.

Differentiating the presentation family shows $I\supset(q,I_5(B))$. The [Gulliksen–Negård resolution, Example 5.3](https://repository.essex.ac.uk/34006/1/1311.0327.pdf) has shifts $0,5,6,7,12$, ranks $1,36,70,36,1$; general linear specialization and then the regular cubic sequence preserve exactness. The resulting quotient is Artinian Gorenstein of socle $12+6r-(2r+4)=4(r+2)=s$, so equality holds. Thus it has exactly the cylinder Hilbert data and linearly presented relative ideal.

All of $I_6$ is realized by parameter derivatives. A constant-rank slice at a general point therefore fills the period tangent, giving actual smoothness and all-order lifting, in particular full mixed and cube vanishing. Yet the off-diagonal relations in $B\,\operatorname{adj}B=(\det B)\mathbf1$ show that the linear entry space contains every matrix entry; its dimension is $\min(2r+4,36)>4$. Restricting $B$ to five independent variables even gives rank exactly five. This is a rational algebraic counterexample, not merely an abstract apolar algebra.
