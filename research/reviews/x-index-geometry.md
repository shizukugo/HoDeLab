# Geometric filters for the ramified K3 test

**Verdict.** I do not have a horizontal non-isometric cycle. I get three restrictions on actual central objects. First, a line-bundle cohomology test can force **every isolated-slice spin index to vanish**, for every choice of slice and residual split basis. It excludes all the high-twist free-column points of [the seed, §4](x-k3-seed.md), even from non-lci spin tests. It also excludes a different class: regular subcanonical surfaces with ample ambient canonical lift. Second, even a single nonzero cup product in that test imposes a severe *additional* Euler constraint, with a sign depending on the cohomological degree. Third, an effective surface with the required fourth character and no component in the exceptional divisor or the double-fibre plane has square at least $49c^2+d^2/2$, where $d$ is its incidence degree. This works even for curve contacts with the plane. In particular a dimension-two sheaf with such support cannot supply the small Euler budget; a smooth connected surface supplying an **ideal** in that budget has large geometric genus.

Throughout, $X=S^{[2]}$ is the Picard-16 double-plane centre of [IX.83b §§1–4](../proofs/ix-nonnormal-hilbert.md), $W=h^\perp\subset H^2(S)$, $U=\langle h,\delta\rangle$, and $B$ denotes that integral cubic marking. Use $2\delta$ effective and $q(\delta)=-2$. For ideals impose the three character conditions and $D\ge0$ of [the seed, §1](x-k3-seed.md). Thus $B_{[Y]}|_W=a+cB$ into full degree two, $c\ne0$, and $\chi(I,I)=20-2D$. Here $a\in\mathbf Z$ and $c\in2\mathbf Z$ by [the seed audit, §2](x-seed-ref.md) and [IX.83d §5](../proofs/ix-nonnormal-complex.md). These integrality statements on fourth classes do not require an Euler bound.

## 1. A non-isotropic obstruction annihilator kills the spin index

Let $E$ be a simple sheaf in the seed setup, $V=\operatorname{Ext}^2(E,E)$, with its symmetric Serre form, and $G_E$ the Gram form on $HH^2(X)$ from evaluation. Assume $\operatorname{rank}G_E=18$ and write $\dim V=18+2m$, $k=\operatorname{ext}^1(E,E)$, $D=k-m$. In the central minimal regular ambient $R=\mathbf C[[u_1,\ldots,u_k]]$ write $J$ for the obstruction ideal, $\mathfrak n$ for the maximal ideal, $\kappa$ for the full central curvature map. Define
\[
 M=\operatorname{im}\big((J/\mathfrak nJ)^*\xrightarrow{\kappa} V\big),\qquad C=M^\perp.
\]
That is, use only the coefficients of the minimal equations, **not** just the coefficients of the quadrics. The whole evaluation image is in $C$ by the off-shell trace rows of [the seed, §3](x-k3-seed.md). Write $18+q_0$ for the rank of the restricted form on $C$, not its dimension.

**If $q_0>0$, every residual spin index with isolated central zero is zero.** Also if the central germ is lci its dimension is at least $D+\lceil q_0/2\rceil$.

Indeed eliminate any nondegenerate 18-plane of evaluation rows. The constant residual space is isometric to its perpendicular; the new minimal coefficient image is $M$ under this identification. The annihilator in the residual space has a non-isotropic vector $v_0$ if $q_0>0$. After flattening the symmetric form, write $v$ for the residual equations. Then $(v_0,v)\in\mathfrak n J$. Since the entries of $v$ generate $J$, subtract from $v_0$ a vector with entries in $\mathfrak n$ to obtain $w$ with $(w,v)=0$ identically and $(w,w)$ a unit. In the exterior spin complex, Clifford multiplication by $w$ anticommutes with the differential and squares to a unit (up to the fixed normalization of the quadratic form). It gives an isomorphism between even and odd cohomology, still after any formal central slice. This is stronger than merely not satisfying a sufficient criterion. If $J$ is lci, the coefficient image $M$ is totally isotropic of dimension $\operatorname{ht} J$ by the regular-generator argument of the seed. It lies perpendicular to a nondegenerate $(18+q_0)$-plane, giving the dimension bound. Neither conclusion says there is no horizontal component at an index-zero point.

## 2. A cup-product obstruction in three degrees

Normalize $\alpha\in H^2(\mathcal O_X)$ so that $\int_X\Omega\alpha^2=1$ for the chosen volume form; this is possible on a Hilbert square. For **any** line bundle $A$ and $p=0,1,2$ put
\[
 T=E\otimes A^{-1},\quad \epsilon=(-1)^p,\quad
 r=\operatorname{rank}\{\alpha\cup-: H^p(T)\to H^{p+2}(T)\}.
\]
Suppose $H^{p+1}(T)=0$. Then, for $r>0$,
\[
 \boxed{\quad 18+q_0\ \ge\ r^2+\operatorname{rank}(G_E-\epsilon r G_A)\ \ge\ r^2+17.\quad} \tag{1}
\]
In particular **rank two suffices for vanishing**. If $r=1$, nonzero spin requires the Gram rank of $E-\epsilon A$ to drop to 17. These are necessary tests, not sufficient ones. Use the same assertions with any positive number $\le r$ in place of $r$.

Here are details linking the cohomological calculation to the actual central equations. Choose $w_j\in\operatorname{Ext}^p(A,E)$ and $e_i\in\operatorname{Ext}^{2-p}(E,A)$ with $e_i w_j=\delta_{ij}\alpha$; this is exactly the rank condition by Serre duality against $\alpha w_j$. Products denote graded composition, shifts understood. Every $w_j e_i\in V$ lies in $C$. Indeed the $w_j$ lift over the formal central deformation modulo $J$, since their next Ext vanishes. More explicitly use the Dolbeault model of [the seed, §3](x-k3-seed.md): in each Artin small step the differential on Hom from the constant $A$ squares to zero, and the error of a lifted cocycle is closed of degree $p+1$, hence correctible. Take the small extension
\[
 R/(\mathfrak nJ+\mathfrak n^N)\longrightarrow R/(J+\mathfrak n^N),
\]
with $N$ so large that $J\cap\mathfrak n^N\subset\mathfrak n J$ by Artin–Rees. Its kernel is $J/\mathfrak nJ$. Lift the chosen cocycle as a cochain. Its differential takes values in that kernel, so its second differential is a central coboundary there. On the other hand the second differential is curvature composed with $w_j$. Formula (4) of the seed identifies its class with $(\kappa\bmod\mathfrak nJ)w_j$ since all the nonconstant corrections are killed by the small kernel. Thus $M w_j=0$ and tracing after composition with $e_i$ proves the assertion. This argument is on the fixed fibre; the line bundle need not extend along the period germ.

Write $\ell(x)\alpha=\operatorname{ev}_A(x)$ for a Hochschild input $x$. By naturality in the graded category (the input has even degree) and supertrace cyclicity, the Gram entries for $L_{ji}=w_j e_i$ are
\[
 (L_{ji},L_{lk})=\epsilon\delta_{il}\delta_{kj},\qquad
 (L_{ji},\operatorname{ev}_E(x))=\epsilon\delta_{ij}\ell(x).
\]
In particular the $r^2$ new vectors have nondegenerate trace pairing, and their orthogonal elimination leaves $G_E-\epsilon r\ell\ell^t$. The latter is the Gram of the indicated virtual character by additivity of the cap pairing, and $G_A=\ell\ell^t$ has rank one (already the scalar evaluation is nonzero). This proves (1); see [IX.75 §§3–4](../proofs/ix-hilbert-cubic.md) and [the one-excess audit §1](ix-one-excess-audit.md) for the Gram/cap convention. No realization of the virtual difference as a simple sheaf is used.

For ideals, the resulting lower bound persists on a neighbourhood in the central Hilbert scheme. The middle vanishing is open. Represent the derived pushforward of the twisted universal ideal locally by a finite free complex, and cup with $\alpha$ by a degree-two chain map. Split off unit differentials until the fibre differentials vanish at the point. The term in degree $p+1$ is then zero on the neighbourhood. The map of free terms from $p$ to $p+2$ kills boundaries and lands in cycles, with *all* degree-$p$ elements cycles and *no* degree-$(p+2)$ boundaries. Hence its fibre matrix rank is exactly the cohomological rank, lower semicontinuous. The characters, hence the Gram ranks in (1) for fixed choice of the number of pairs, are constant there. This also excludes a generically lci dimension-$D$ component through a point satisfying the strict bound.

### The rank-one exception is very constrained

Specialize to $E=I_Y$, $A=\mathcal O_X(-L)$. If even one cup product as above is nonzero, a nonzero index requires **all** of
\[
 L\in U,\qquad r=1,\qquad
 \chi(I,I)+3-2\epsilon\chi(I(L))=56c^2+3n^2\quad(n\text{ odd in }\mathbf Z). \tag{2}
\]
In particular $-\epsilon\chi(I(L))\ge102+D$. This holds separately for every line and degree passing the vanishing and positive-rank hypotheses.

In fact, a rank drop for the rank-one update requires $\ell$ to vanish on the radical of $G_I$ (otherwise adjoining a radical input with nonzero $\ell$ increases rank by one). That radical is exactly the five active ordinary directions by [the seed audit §3](x-seed-ref.md). For a line this vanishing is precisely the infinitesimal Hodge condition on $L$, by the Atiyah evaluation. Its rational $W$-component already pairs to zero with the period pair and now with all five remaining active directions. Injectivity at one embedding of the $E_{\rm cub}=\mathbf Q(b)$-space $W$ forces this component to vanish. With $L\in U$, the character of $I-\epsilon A$ still has the same cubic coefficient on $W$ up to the sign convention, with no cross terms there. Rank 17 means an eighth period eigenvector in the extended model. Subtract the scalar part on the whole extended space: the cubic roots are now $\pm c b_i$ with a common sign, each eight times, and there is one rational residual eigenvalue $d'$. The half-trace Euler formula gives $56c^2+12(d'/5)^2$. Since $12(d'/5)^2$ is integral, $d'/5\in\frac12\mathbf Z$ by reducing the denominator. The Euler pairing of the virtual difference is the left hand side of (2) by duality, and is odd. This proves (2) and the inequality since $|c|\ge2$.

There is a separate useful exclusion for $p=1$: if
\[
 \operatorname{ch}_3(I)=L[Y]/2,
 \tag{3}
\]
then (under the same vanishing and positive-rank hypotheses) the index is zero, **without any Euler estimate for $I(L)$**. Indeed $L\in U$ is already necessary. Multiply $v(I+A)$ by $e^{L/2}$, a rational extended orthogonal conjugation fixing the period by the multiplication derivation in [IX.75 §3](../proofs/ix-hilbert-cubic.md). Its first and third characters vanish: the rank pair contributes $e^{L/2}+e^{-L/2}$ and the remaining odd degree-six term cancels by (3). Consequently the two null axes together and $U$ are separate rational invariant two-planes in the four-dimensional complement of $W$. Neither can contain a cubic eigenvalue. This contradicts the required rank drop. This is only a rational calculation of a Gram rank, not a half-line-bundle twist of sheaves.

## 3. Actual geometric applications of the cup test

* **All the free-column seed points.** In (6) of [the seed](x-k3-seed.md), set $b_0=\operatorname{rk} F-1$ and $T=I_Y(\operatorname{rk}(F)lH)$. The exact sequence $0\to\mathcal O^{b_0}\to F\to T\to0$ and high-twist vanishing in every positive degree identify $H^1(T),H^3(T)$ with $H^2(\mathcal O)^{b_0},H^4(\mathcal O)^{b_0}$, and $H^2(T)=0$. The identifications commute with cup by $\alpha$, which is an isomorphism between these groups. The rank calculation of [the seed audit §4](x-seed-ref.md) gives $b_0\ge3$ even without padding. Thus $q_0\ge b_0^2-1$ and every spin index is zero. The proof only uses the displayed cohomology afterwards, not a choice of determinantal matrix. In particular changing to unrelated Hilbert presentations preserving this cohomological obstruction cannot help.
* **Subcanonical surfaces.** Let $Y$ be smooth connected, $H^1(\mathcal O_Y)=0$, $K_Y=L|_Y$ for an ample line $L$ on $X$. Then $H^2(I(L))=H^1(K_Y)=0$, and $H^3(I(L))=H^2(K_Y)$ by Kodaira vanishing. The cup map in degree one is induced by $H^0(K_Y)\xrightarrow{\alpha|_Y}H^2(K_Y)$, factoring through the cokernel of ambient sections by naturality. It is nonzero: the restriction of the symplectic form $z$ is nonzero since $\int_Y z\bar z=(a+c b_{\rm act})q(z,\bar z)\ne0$, and $\alpha$ is proportional to $\bar z$. GRR gives (3). Thus these points and their neighbourhoods fail the index and predicted-dimension lci tests. This includes regular smooth zero surfaces of rank-two bundles with ample determinant when they have the prescribed characters. It does not exclude irregular zero surfaces on the same argument.
* More generally, for smooth $Y$ and $L$ ample, the degree-one calculation is entirely on the surface: require $H^1(\mathcal O_Y(L))=0$, then use the rank of $(s,t)\mapsto\int_Y s t\,\alpha|_Y$ on $H^0(\mathcal O_Y(L))\times H^0(K_Y-L)$. Ambient restrictions on the first side are in the kernel. This is a test using **actual multiplication of sections** and a trace, not a replacement of Yoneda squares by wedge squares.

## 4. A lower bound for effective fourth characters, including excess contacts

Here let $Z$ be an effective surface cycle with $B_Z|_W=a+cB$ into full degree two, $c\ne0$. Suppose no component lies in $2\delta$ or equals the plane $P$ of fibres of $S\to\mathbf P^2$. No smoothness, transversality, sixth character or Hilbert assumption is needed. Denote by $S_o$ the incidence surface of a general point, $d=Z\cdot S_o$, and set
\[
 A_0=Zh^2/2,\quad b_0=Zh\delta/2,\quad C_0=-Z\delta^2/2,
 \quad r_0=A_0-d,\quad u=d-a,\quad t=Z\cdot c_2(\mathcal O_S(h)^{[2]}).
\]
Then
\[
 \boxed{\quad Z^2\ge 49c^2+\tfrac12 d^2+\tfrac12 t^2 .\quad} \tag{4}
\]
The point is to control the **negative** $h,\delta$ off-diagonal square; reality of the ordinary residual spectrum is not being assumed.

Here are the intersection identities. The block on $(h,\delta)$ is $\left(\begin{smallmatrix}A_0&b_0\\-b_0&C_0\end{smallmatrix}\right)$. For $S_o$ this block is $\operatorname{diag}(1,1/2)$ and the rest is identity, by pulling back to $\operatorname{Bl}_o S$ where $\delta$ restricts to the exceptional curve. For $P$ the block has entries $(A_0,b_0,C_0)=(2,3,-9/2)$ and the rest is zero: incidence restricts $h$ to twice the line and $2\delta$ cuts the branch sextic. The polarized trace formula of [IX.75 §2](../proofs/ix-hilbert-cubic.md) and the tautological identity in [IX.83d §5](../proofs/ix-nonnormal-complex.md) yield
\[
 20d=21a+A_0-4C_0,\qquad t=r_0-b_0,\qquad
 2ZP=r_0+2d+21u-6b_0,
\]
\[
 Z^2=49c^2+d^2+\tfrac{21}{2}u^2+\tfrac12 r_0^2-b_0^2
 =49c^2+d^2+\tfrac{21}{2}u^2-\tfrac12(b_0-t)^2+t^2.
 \tag{5}
\]
We have $b_0\ge0$ by effectivity of $2\delta$ and nefness of $h$. The key geometric inequalities are
\[
 t\ge0,\qquad ZP\ge-2t. \tag{6}
\]
Here is a proof allowing arbitrary curve contacts. Work componentwise on a smooth resolution $g:T\to X$ of each surface factoring through $\operatorname{Bl}_P X$, and let $E$ be the effective Cartier inverse image of $P$. Let $H_P$ denote the line class on $P$. The evaluation of the three sections of $h$ in the rank-two tautological bundle $V_h$ has rank at least one, with maximal-minor ideal precisely $I_P$. Indeed locally one section is a unit on the length-two scheme, and rank one means its two affine coordinate ratios are scalars in the finite flat algebra. This says the map to the plane is constant on that family of pairs, so the family is contained in a fibre family, hence equals it by equal flat length. This proves the scheme statement, including nonreduced test bases.

On $T$ the image $V'$ of evaluation in $g^*V_h$ is a globally generated rank-two bundle: after splitting off the unit entry the remaining image ideal is $\mathcal O_T(-E)$. Its quotient is a line on $E$, pulled back from $\mathcal O_P(-2)$ because $V_h|_P=\mathcal O_P(1)\oplus\mathcal O_P(-2)$ by the double-plane algebra, with image the first summand. In particular $c_1(g^*V_h)|_E=-g^*H_P$. The elementary modification gives
\[
 \int_T c_2(g^*V_h)=\int_T c_2(V')+\int_E g^*H_P\ \ge\ \int_E g^*H_P.
\]
For example take the degree-two character of the quotient, $-2\int_E g^*H_P-E^2/2$, and use $c_1(V')=c_1(g^*V_h)-E$; equivalently use the Cartier-divisor GRR formula, valid also for nonreduced $E$. The pulled-back intersection with $P$ is $\int_E(c_1(g^*N_{P/X})-c_1(\mathcal O_E(E)))$ by the excess formula (or the blowup formula). Now $N_{P/X}=\Omega_P^1$ and $\mathcal O_E(E)$ is the tautological subline of its pullback. The Euler sequence embeds this subline in $g^*\mathcal O_P(-1)^3$ as a subbundle. On every reduced curve of $E$ this gives degree at most minus the $H_P$-degree. Thus the excess number is at least $-2\int_E g^*H_P$. Summing with multiplicities proves (6).

Consequently $5(b_0-t)\le 2d+21u$. If $b_0\ge t$, Cauchy gives
\[
 25(b_0-t)^2\le (2d+21u)^2\le 50\big(d^2/2+21u^2/2\big),
\]
so (5) gives even the full $+t^2$ in (4). If $0\le b_0<t$, then $(b_0-t)^2\le t^2$. This proves (4).

### Consequences and degree bounds

The incidence degree is the degree of either projection of the ordered pullback cycle (nondominant components contribute zero). In particular $0<a+c b_{\rm act}<2d$: the sum and difference of the two pulled-back holomorphic two-forms have nonnegative squared norms on resolutions of the ordered components; the sum has squared norm $2(a+c b_{\rm act})q(z,\bar z)$, and the sum of both norms is $4d q(z,\bar z)$. Equality at an endpoint would give a rational value of $a+c b_{\rm act}$. This reasoning uses the finite double cover of the Hilbert square, not the raw image in the ordered product at diagonal contacts.

For integral $Z$, every $a+c b_i>0$: on a resolution, pullbacks of the $(1,1)$ directions in each $W$-eigenspace are perpendicular to the nef and big incidence $h$, so use Hodge index and irrationality. The active space too has $(1,1)$ directions. If the ordered pullback is irreducible then also $a+c b_i<2d$ for every $i$, by the same argument with the **difference** of the two pulled-back classes; it is perpendicular to the sum of the two polarizations by exchange symmetry. These arguments apply on projective resolutions since the symmetrized ample class from the symmetric product is big on a surface not contracted by Hilbert–Chow. Since $b_{\max}>2.4$, $b_{\min}<-2.7$, and $0<b_{\rm act}<0.3$ by the cubic, one gets $d\ge3$ for integral $Z$, and $d\ge6$ when its ordered pullback is irreducible. Indeed the first follows from $2d>a+c b_{\rm act}>4$ by comparing with the extremal root of the opposite sign contribution; the second from $2d>|c|(b_{\max}-b_{\min})>10$.

* For any coherent **dimension-two sheaf** with such fundamental cycle (allowing reducible support in (4)), its Euler square is $Z^2\ge196$, since RR sees just the middle character. This rules out the small Euler setup regardless of lower-dimensional modifications of that sheaf.
* For a smooth connected $Y$ as in the seed, the parity and $D\ge0$ give $[Y]^2\ge201$, $\chi(\mathcal O_Y)\ge92$, $p_g(Y)\ge91$. If its ordered pullback is irreducible these improve to $215,99,98$. Indeed $\chi(\mathcal O_Y)=D+([Y]^2-17)/2$. Smooth connected surfaces with the cubic block cannot be $P$ or contained in $2\delta$: push to the symmetric product or use the projective bundle description of $2\delta$ over $S$, where the restriction of an incidence class is twice the pullback, giving a scalar K3 block. The genus bound is a necessary condition only.

## 5. Scope of the remaining search

The formal three-variable spin examples are not surface examples. The direct degree-two orbit with the specified root corrections and proper graph–transpose intersection already fails the Euler bound by [IX.83b §6](../proofs/ix-nonnormal-hilbert.md). The corrected Euler-20 unions of [IX.83d §§4–7](../proofs/ix-nonnormal-complex.md) are worse than just index-zero candidates: [the seed audit §5](x-seed-ref.md) extends their isolated Cohen–Macaulay constituents along any hypothetical Artin lift, prohibiting even ramified movement. The high-twist smooth points instead have the cup obstruction above, not a proved absence of all movement. Neither argument excludes arbitrary curve attachments, irregular surfaces, or other higher-rank sheaves. The tests here require no first-order lift along the five period directions, but do not establish a point with a positive test, or any Picard-one algebraicity assertion.
