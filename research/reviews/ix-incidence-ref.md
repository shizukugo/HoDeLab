# Independent referee report: the incidence inverse

**Verdict.** I find the incidence theorem in `research/proofs/ix-incidence-inverse.md` correct, including the compressed hypothesis (3), the sign in (10), the nontrivial boundary and the algebraic spreading. In the mixed case the input is a **single-valued flat** Hodge map, not just a Hodge map at a very general point. The self case really does give all very-general endomorphisms. The degree-six application is valid with the stated coefficient-by-coefficient bounds, not for an arbitrary two-parameter polynomial family of degree six.

There are useful strengthenings. The boundary calculation permits a shorter proof using **absolute compact supports** and an error term invisible in a *second* parabolic cohomology (§§2–3). There is a second conductor bound. I give a weighted test reaching parameter degree **seven** for double planes, including a Picard-one generic test and a separate nonscalar example, and degree **fourteen** for cubic Dickson graphs (§5). Finally there is a restriction on the degree-six search: **a smooth ambient sextic cannot yield the rank-21 cubic case**, even allowing a tangent axis. I give a necessary condition for isolated ambient singularities as well (§6). None of the examples below establishes a nonscalar endomorphism for a Picard-one degree-two K3.

## 1. Compact intersection and poles of support

Use the notation of the submission, distinguishing the exceptional section from the number field when both occur. A horizontal curve in the inverse image of the marked parameter supplies a section after its normalization and the indicated base change. Work on the component dominating the parameter curve with the prescribed general fibre. Extension of a rational section over a smooth complete curve follows from properness. Resolving the map and the finitely many special fibres by point blowups keeps its strict transform a section. For compactifying the total spaces one can use [Bierstone–Milman, Thms. 1.1, 1.3](https://arxiv.org/pdf/math/0702375#page=2), applying principalization to the boundary ideal with mark one *after* resolution. All centres of the latter procedure lie over the boundary. One may also simply use stratified local triviality on a shrunken parameter curve.

The contracted vertical curves form a finite collection: the exceptional locus of the generically finite map of surfaces has only finitely many curve components. With $N$ their numerical span, $N+\mathbf Q E$ lies in the perpendicular of $g^*H$, of positive square. This proves negative definiteness on that span, not on the whole space of vertical divisors of $\pi$. The required operation is
$$
 E_*=E-\operatorname{pr}_N E,
 \qquad (F_i\cdot F_j)d_j=-F_i\cdot E
$$
(with summation, or a basis). Its degree on a general $\pi$-fibre is still one, so $m=-E_*^2>0$. For example a further blowup on a clean exceptional section of square $-1$ gives a section of square $-2$ and adds an exceptional curve of coefficient $+1$; the corrected square remains $-1$.

The correspondence for $J$ is represented by $X_t\times J$ with its two maps to $X_t,Z$, hence has codimension three. In the composition of its transpose with the correspondence for $L$, the equality of the two points in $Z$ forces equality of the two points of $X_t$. Distinct components give the local intersection numbers. Repeated components give $c_1(\mathcal O_W(J)|_J)$, pulled back to $X_t\times J$; this is the Cartier self-intersection convention of [Stacks, §42.29](https://stacks.math.columbia.edu/tag/02T7). Thus the Chow formula is $E_*^2\Delta=-m\Delta$, with the cross terms counted **twice**. There is no degree of $g$ or covering degree in this calculation.

The boundary argument proves exactly the strong statement (2). Here are the points that matter.

* On a varying smooth K3 curve the invariant sub-Hodge structure is constant by [Deligne II, (4.1.1)–(4.1.2)](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html). A nonzero $(2,0)$ part would fix the period line. Hence the invariant classes at the marked point lie in the **actual** rational NS. In a smooth open threefold over the curve, the compact-support Gysin of $v\in T(X_t)$ pairs with ordinary $H^2$ by restricting the latter to that fibre. Those restrictions are invariant, so the Gysin is zero by open Poincaré duality.
* The disjoint union of component resolutions is smooth proper and surjects onto the reduced omitted set. [Deligne III, (8.2.5), (8.2.7)–(8.2.8)](https://translations.thosgood.net/hodge-theory/hodge-theory-iii/8.2-separated-algebraic-spaces.html) gives precisely equality of the two restriction kernels from the smooth compact ambient variety; alternatively the weight-four image meets the lower-weight kernel trivially. One must not deduce vanishing in the cohomology of an arbitrary singular union just from vanishing on components without this argument.
* Components over $W\setminus W^0$ do not meet the correspondence. At an omitted value in $D$, any component meeting it is the closure of the smooth family over an open of one reduced fibre component $L$ of $\pi$. Smoothness over $W^0$ excludes extra divisors there over a point. If $g(L)=t$, the pullback is $v\otimes c_1(\mathcal O_W(E_*)|_L)$, zero by **degree**, including the self term. If $g(L)$ is another point there is no intersection. Otherwise each intersection is in $L^0$ and the resulting point Gysins vanish by the first bullet, composed with extension from compact supports on the smooth open to the resolution. The no-constant-period-curve condition is used here for the special components, not only for general members. Nilpotent scheme structure and fibre multiplicities do not affect this restriction test.

It follows that $\Gamma_*T(X_t)$ lifts to $H_c^4(G)$ and is orthogonal to the kernel of restriction to $G$. All of this holds on the primed side. If a specific pencil has some isotrivial noncontracted components through $t$, it still suffices that the restrictions of the fixed spaces at the intersection points pair trivially with the actual $T$ there (for instance a sign twist killing the transcendental fixed space). The dummy-variable counterexample in the submission correctly shows why the condition cannot just be omitted: for projection away from $p$, adding the strict transform of $pt$ to the exceptional section at $t$ gives the isotropic class of a fibre of that projection.

## 2. Comparison with the Hodge lift and a shorter return

The product over $W^0$ is smooth projective over a smooth connected base; its closure resolution $R$ is a smooth projective compactification. The tensor is in the $H^2\otimes H^2$ Künneth summand, using the inverse cup matrix on the **source**. Global invariant cycles apply to this whole smooth family, not to a possibly singular relative product at infinity. See also [de Cataldo, Thm. 1.2.2](https://www.math.stonybrook.edu/~mde/MyPublishedPapers/PCMI_2015_Lecture_Notes.pdf#page=5). Restriction onto the invariant part splits in polarizable rational pure Hodge structures. This proves the existence of $b$ of type $(2,2)$, not its algebraicity.

There is a useful compact strengthening of (8). Let $B_Z=(p_2)_*(b\cup p_1^*(-))$ on $Z$. It has degree zero since $\dim R=6,\dim Z'=4$. Then
$$
 B_Z\Gamma_*u=\Gamma'_*a_tu \quad\text{in }H^4(Z'),\qquad u\in T(X_t). \tag{R1}
$$
Indeed the preimage of any $X_t\times J$ in the corrected correspondence is $X_t\times X'_t\times J$, transverse as $p_1$ is smooth there. On this product the only possible extra Künneth term of $b$ beyond the stated fibre tensor is in $H^2(X_t\times X'_t)\otimes H^2(J)$, since the odd K3-product groups vanish. Its coefficient in the first factor is rational of type $(1,1)$ and is a sum of divisor classes from the two surfaces. Pairing the source divisor with $u$ gives zero; the target divisor alone has insufficient source degree. Integration over the source K3 now proves (R1), including for the vertical correction curves. Over affine $U$ even the extra term vanishes as in the submission.

On $G_s$ proper pushforward commutes with restriction because the two preimages of the good open of the base in the correspondence agree. On this open the operator is relative pullback, cup and integration over the smooth K3 product. It acts on $R^2$ by the specified tensor. Ordinary and compact Leray over $C_s$ have just the $(1,2)$ term in degree three, with the canonical identifications compatible with forgetting supports. This proves (4); the induced map on $I_s$ is Hodge by strictness applied to $\rho'_s B_s\mu_s$. There is no absolute Hodge conjecture or choice of algebraic projector here.

Here is an alternative to (6)–(7). It relies on having proved (2) on the **source** as well as the target. Choose $\eta\in H_c^4(G)$ mapping to $\Gamma_*u$ in $H^4(Z)$. On a connected noncomplete smooth curve $U$ a local system has $H_c^0=0$ and $H^2=0$. Consequently compact Leray for $G\to U$ in total degree four has columns $1,2$ and ordinary Leray for $Y\to U$ has columns $0,1$. The comparison factors through extension $H_c^4(G)\to H_c^4(Y)$ followed by forgetting compact supports on $Y$. Only column one can contribute, with no incoming or outgoing differentials there. If $\lambda\in H_c^1(U,\mathscr L)$ is the column-one quotient of $\eta$, then
$$
 (\Gamma_*u)|_Y=H^1(U,\mu)\,\operatorname{forg}(\lambda)
 \quad\text{in } H^1(U,\mathscr M)\subset H^4(Y). \tag{R2}
$$
The section over $U$ is **not itself** a compact support; (2) produces a generally different compactly supported lift. The submitted relative-support argument is also valid: its divisor is proper over $U$ and the edge value is the vanishing fibre Gysin. The two arguments must not be conflated.

The closure of $A$ has codimension four in $Z\times Z'$ (the base diagonal adds one). The action over $Y'$ uses only the source over $U$. The two degree-zero actions, and restriction to $G'$, act on the indicated Leray column by their stalk maps: pullback, cup, graph Gysin and proper trace are morphisms over $U$, with the shifts cancelling. In particular equality of stalk maps would not in general imply equality on the total cohomology; the single common column in (R2) is what is needed. Put $D_A=\rho'(A_*-B)\mu$. The restriction of the error in (9) is the class of
$$
 H_c^1(U,\mathscr L)\xrightarrow{H_c^1(D_A)} H_c^1(U,\mathscr N')
       \xrightarrow{\operatorname{forg}} H^1(U,\mathscr N') . \tag{R3}
$$
This is zero by (3)–(4). Pair on $Z'$ with $\Gamma'_*v$: the error vanishes by (2), and
$$
 \big( ({}^t\Gamma'\circ\bar A\circ\Gamma)_*u,v\big)_{X'_t}
      =-m\,(a_tu,v)_{X'_t} .
$$
There is no alternating-form sign in this last adjunction, which is in even degrees. Both Hodge maps preserve the transcendental parts (a rational map from $T$ to Tate classes is zero). The inverse coefficient is **$-1/m$**. Correct the actual NS block by divisor products with the inverse intersection matrix. This proves the fixed-fibre assertion.

### Less than the full compressed action suffices

It suffices that $D_A$ factor through a local system $J$ on $U$ with
$$H^1_{\rm par}(D,J):=\operatorname{im}(H_c^1(U,J)\to H^1(U,J))=0.$$
This follows directly from (R3). For example on $D=\mathbf P^1$ any error landing in the constant part of $\mathscr N'$ is harmless. A prescribed flat subsystem of allowed errors can be used already at the fibrewise spreading step: equality modulo it is flat. Removing further smooth parameters does not change parabolic cohomology, by its $H^1(D,j_*J)$ description.

For rational $C_s$ (meaning their completions are rational), $H^1(Y_s)=0$: restriction injects into $H^1(G_s)=H^1(C_s)$ of weight two or zero. Thus $H^3(Y_s)$ is primitive, and its alternating pairing polarizes up to the standard sign. Duality gives $\operatorname{im}\mu_s=(\ker\rho_s)^\perp$, and the latter Hodge summand maps isomorphically to $I_s$. Its constant part in the $s$-direction is a nondegenerate sub-Hodge structure by fixed part. When also $D=\mathbf P^1$, one may apply (5) just to the map obtained by first killing the constant part of $I_s$ and leaving its perpendicular unchanged: the discarded map has constant image. This improvement is useful without any uniruledness assumption.

## 3. A second conductor and its sign

Put $\mathscr I=\operatorname{im}(\mathscr L\to\mathscr N)$. On $I_s$ use the form $Q_s(c_sx,c_sy)=\int_{G_s} x\cup c_sy$. It is alternating; its two radicals on $\mathscr L_s$ are exactly $\ker c_s$ by perfect duality. Give $H^1_{\rm par}(D,\mathscr I)$ the symmetric form $Q_D$ obtained by integrating the cup of a compact lift and an ordinary image, using $Q_s$ on coefficients in that order. For $\eta$ as above project $\lambda$ to $H_c^1(U,\mathscr I)$ and forget supports, calling the result $j(\eta)$. Then
$$
 Q_D(j(\eta),j(\theta))=m\,(u,v)_{X_t} \tag{R4}
$$
for *any* two lifts of $\Gamma_*u,\Gamma_*v$. Indeed their compact cup on $G$ integrates to $-m(u,v)$ by the compact intersection. Its only contribution to the top term $H_c^2(U,R^6q^o_!\mathbf Q)$ is the product of the two $(1,3)$ terms. In base-first Leray order this product has sign $(-1)^{3\cdot1}=-1$, giving (R4). This specifies the convention explicitly; it is not an extra sign for (10).

Thus any rational linear choice of lifts embeds the scaled rational space $(T,m(\ ,\ ))$ in the second parabolic space. No canonical splitting is claimed. In the rank-21 flat cubic case one can arrange an $E$-linear embedding. Choose lifts of an $E$-basis of $T$. For an $E$-multiple $a$ of each basis vector use on its lift the compact-support operation for $b_a$ over $P$. Both projections are proper there and the preimages of $G,G'$ in $R$ coincide, so this commutes with extension to the compact models. Equation (R1) gives the right image in $Z$. The induced map on $\mathscr I$ is coefficient multiplication by $a$ by compact and ordinary Leray. Summing on the basis gives the desired linear map after projection. No multiplicative relation among the classes $b_a$ is needed.

In the setting of (11), let $n=\dim I_s$, $k_0=\dim I_s^{\pi_1(U)}$, and let $N_z$ be the monodromies of $\mathscr I$ at $D\setminus U$. For rational parameter members the constant polarization contributes zero and the primitive fixed part vanishes by variation and $\rho(X_t)=1$. The first Euler computation in the submission gives $n=\sum_p\operatorname{rk}(M_p-1)-42$. Self-adjointness follows by comparing the actions of the adjoint and the original operator on the period line: conjugate eigenvalues agree for a totally real element. The $E$-eigenspaces are symplectic of equal even dimension. This applies also to the nondegenerate invariant part in the $s$-direction. The second Euler computation gives
$$
 n,k_0\in6\mathbf Z,\qquad
 \sum_z\operatorname{rk}(N_z-1)+(2g(D)-2)n+2k_0
   =\dim H^1_{\rm par}(D,\mathscr I)\ \ge 21 . \tag{R5}
$$
Here the two end terms in the Euler calculation each have dimension $k_0$ by self-duality. For $D=\mathbf P^1$ necessarily $n-k_0\ge6$, so the first conductor is at least $48+k_0$. In particular a nonzero *constant* first transform alone cannot give a return in a rational pencil.

## 4. Algebraicity, spreading, applications as submitted

On a smooth projective uniruled threefold, resolve a generically finite rational domination by a smooth surface times $\mathbf P^1$ using smooth blowups. Pull-push splits by the degree and [Manin's blowup formula, explicitly Vial §5](https://arxiv.org/pdf/1203.2650#page=12) adds only curve $H^1(-1)$ in degree three. For the product summands, a smooth ample curve in the surface surjects by Gysin onto $H^3$ and admits a Hodge left inverse to restriction from $H^1$; the latter is a divisor correspondence by Lefschetz $(1,1)$. Thus $h$ surjects by actual correspondences. Its transpose is injective by Poincaré duality; with the convention $\int h(x)\cup y=\int x\cup{}^th(y)$ there is no sign to insert, even for alternating pairings. Semisimplicity provides the middle $d$, algebraic by the divisor theorem on products of curves. In (5), ${}^th\mu x=0$ implies $c x$ pairs to zero with the entire perpendicular of the kernel, hence belongs to the kernel by the double-perpendicular identity, without a nondegeneracy assumption on that kernel. The image-map construction and lifting through $\rho'h'$ are then in pure polarizable structures by strictness and (4). This verifies the weaker assertion as well. Here one uses compactifications containing the stated open; between two such models graph closure is the identity on the open and commutes with restriction and, by duality, compact extension. Uniruledness itself needs only a birational model.

There are countably many Hilbert polynomials and finite rational coefficient lists. On each smooth connected stratum of their relative products, the universal flat cycles restrict to locally constant cohomology sections, and the tested correspondence equation is flat. A countable union of closures of nondominating images cannot cover very general points over $\mathbf C$. A closed point in a successful generic fibre has finite separable residue extension; after shrinking one has a finite étale multisection, and normalized trace solves the same linear equation. This works first over the parameter curve and then over $B$, where the tested action is now on **all** of $H^2$ after the NS corrections. No algebraic choice of pencils in $t$ is required. On a smooth continuation, closure and refined Gysin restriction preserve the same flat fibre class. [Cattani–Deligne–Kaplan, Thm. 1.1 and Cor. 1.2](https://arxiv.org/pdf/alg-geom/9402009#page=2) applied also to integral multiples of the tensors implies persistence on the universal cover at a very general point: exclude the images of the proper-dimensional components, then use analytic continuation. The period-line eigenvalue of an extended self-endomorphism is continuous in a fixed finite set. The difference after any loop kills the period line and the generic NS, hence is zero by simplicity of $T$. This indeed avoids a finite cover in the self case; it is not an argument for a mixed Hom with potential character.

A further specialization consequence: if the constructed action is a unital totally real cubic field on the primitive rank 21 system, the square has rational HC on **every** smooth continuation fibre except possibly Picard number four with a totally real sextic endomorphism field. The actual $T$ is stable and nonzero, hence carries the field faithfully. Its $E$-rank is at most seven. A proper totally real overfield of relative degree $d\ge2$ requires $\dim_E T\ge3d$ and divisible by $d$ (real multiplicity two would give CM), leaving only $d=2$, $\dim_E T=6$. See [van Geemen–Schütt, §§2.1–2.6](https://arxiv.org/pdf/2310.05196#page=3). CM endomorphism fields already give HC by [Buskin, as in Huybrechts, Cor. 0.4](https://arxiv.org/pdf/1705.04063#page=3). This observation also applies to the flat cubic actions of IX.32.

For (12) on $t_0=1$, the coefficient of $z^i$ has parameter degree $\le i$; conversely homogenizing it to degree $i$ gives the homogeneous ambient polynomial. A line in the parameter plane sweeps exactly one $\mathbf P^3$, uniquely away from $\Lambda$. A repeated factor on that $\mathbf P^3$ would either vanish identically on the good plane or restrict to a repeated positive-degree factor. Thus the branch is reduced and the normal integral double solid has dualizing line pulled back from $\mathcal O(-1)$. A pluriform on a resolution gives a section on the regular locus of the double solid and extends therefrom by normality and invertibility; it must be zero. No canonical singularity assumption is used. [Miyaoka's theorem on p. 203](https://www.numdam.org/article/CM_1988__68_2_203_0.pdf#page=2) is precisely the needed threefold result. Incidence of general parameters and general lines transfers the very-general condition to a very-general pencil through a very-general parameter.

The two Dickson controls match [van Geemen–Schütt, Thm. 1.1(5),(7), §§4.2, 5.3–5.4, 5.9](https://arxiv.org/pdf/2310.05196#page=15). In the first example $u^6+y^6+yz^5$ is smooth; the two derivatives are independent even after setting $z=0$ in the stated Jacobian quotient. The polarizing class lifts uniquely under a trivial K3 deformation, so the branch-Jacobian check and local Torelli apply. In the second, the nonzero Dickson parameter and leading $x$ coefficient can be normalized by the two scalings. The three normalized parameters really vary in moduli: for the marked elliptic pencil with zero section the unique type III fibre fixes infinity, the missing $z^6$ coefficient kills translation, the ratio of the $z^5,z^7$ coefficients leaves only a finite scaling, and then Weierstrass scaling is finite. A fixed K3 has at most countably many choices of pencil and section. The general quadratic graph has rank two and sweeps the normalized parameter space as the graph varies. Over a general parameter line the conic discriminant indeed has leading term $-4Ax^3$, so smooth geometric generic conics cover the threefold. The cubic case has $\rho=4$, and the degree-two case has $\rho=2$ and a split line; neither supplies the target example.

## 5. Larger positive coefficient ranges

### A weighted double-plane test

On an affine parameter plane with coordinates $u,v$ put
$$
 w^2=\sum_{a+b+c=6} f_{abc}(u,v)x^a y^b z^c.
$$
Assume smooth general branch and period rank two. It suffices that there exist rational $\alpha,\beta$ with, for every nonzero coefficient,
$$
 \deg f_{abc}\le 2+(b-2)\alpha+(c-2)\beta . \tag{R6}
$$
Then the very-general square and the relative actions follow as in the submission. This includes arbitrary quadratics at $(0,0)$ and exactly (12) at $(0,1)$.

To prove this, restrict to a general affine line of coordinate $t$, and take $x=1$. Any regular pluricanonical form on a smooth projective threefold model is generically $h(t)(dt\wedge dy\wedge dz/w)^n$, by the canonical form of the generic K3. At a finite $t_0$ where the equation is not identically zero, test away from the branch, so $h$ has no pole. If the coefficients have minimum order $e\ge1$, put $t=t_0+s^2,w=s^e W$. At a general point of $s=0$ with $W\ne0$ the differential generator has order $1-e\le0$, again forbidding a pole of $h$. These tests are valid on smooth generic divisor charts of generically finite models: a rational map to the proper smooth model is defined at the generic point of such a divisor, so a regular pluriform pulls back without a pole.

At infinity choose $r>0$ with $r,p=r\alpha,q=r\beta$ even integers and set
$$
 D_0=\max(r\deg_t f_{abc}-pb-qc),\qquad
 t=s^{-r},\quad y=s^p Y,\quad z=s^q Z,\quad w=s^{-D_0/2}W.
$$
The transformed right side for $W^2$ is regular with nonzero reduction (distinct $(b,c)$ give distinct monomials). The order of the differential generator at the general nonbranch point over $s=0$ is
$$
 -r-1+p+q+D_0/2\le -1.
$$
A nonzero polynomial $h$ cannot cancel this. All plurigenera vanish, as required. This is a divisorial necessary condition for regularity, not a sufficiency assertion based just on $h^{3,0}=0$.

The largest possible integer coefficient degree in (R6) is seven for a smooth plane sextic. Indeed sort the three variable weights and subtract the minimum, harmless since $\sum(a_i-2)=0$, so $0\le\alpha\le\beta$. Smoothness at $[1:0:0]$ forces $2\alpha+\beta\le2$; not containing $z=0$ forces $\beta\le1+2\alpha$. Hence $2-2\alpha+4\beta\le15/2$. For $(\alpha,\beta)=(2/7,10/7)$ the bounds are
$$
 \deg f_{abc}\le \left\lfloor(2b+10c-10)/7\right\rfloor, \tag{R7}
$$
with negative bounds meaning zero. In particular the $z^6$ coefficient can have degree seven.

**Nonscalar control in (R7).** Take $p(y,z)+z(x^5-5q(y,z)x^3+5q(y,z)^2x)$, with $q$ a fixed binary quadratic and the coefficients of the binary sextic $p$ varying within (R7). All terms are allowed. At $q=0$, take $p=y^6+z^6+u y^3z^3+v y^4z^2+u^7 z^6$. At $u=v=0$ the branch is smooth and the two derivatives are independent modulo $(zx^4,y^5,6z^5+x^5)$. Thus the rank is two on an open. Evaluation at a fixed parameter allows arbitrary binary $p,q$ as these data vary; the cited D5 theorem gives $\rho=2$ and $\mathbf Q(\sqrt5)$ very generally. The degree-seven coefficient can be nonzero. This is a statement about allowed polynomial presentations, not minimal degree after parameter-dependent coordinate changes.

**Independent Picard-one check in (R7).** At a fixed parameter the allowed sextics are precisely
$$
 zG_5(x,y,z)+a xy^5+b y^6.
$$
Very generally they have Picard number one. Here is a two-derivative proof. Consider $F_0=xy^5+x^5z+z^6$, which is smooth by its three partials. The degree-six Jacobian quotient has dimension 19, by the regular sequence of three quintics. The directions $zG_5$ span it except for the two classes $H=x^a y^{6-a}$ with $a=3,4$, as is seen by reducing modulo $z$. In particular the moduli rank is at least 17. To see the missing directions from second derivatives, one may work on the ordinary smooth sextic $P=F_0-W^6=0$ in $\mathbf P^3$ mapping to the double plane by $w=W^3$. The pulled-back period is a nonzero constant times the residue of $W^2\Omega/P$, where $\Omega$ is the Euler contraction of the volume form. On this cover put
$$
 V=H(5x\partial_x-y\partial_y-25z\partial_z).
$$
Then $V(P)=-150 z^6H$ and $\operatorname{div}V=(6a-27)H$. The exact differential $d(W^2\iota_V\Omega/P^2)$ equals
$$
 W^2\left(\frac{\operatorname{div}V}{P^2}-\frac{2V(P)}{P^3}\right)\Omega;
$$
it descends to the projective complement by homogeneity and horizontality. Since $z^6H$ is a product of two degree-six directions divisible by $z$, differentiating periods on a locally fixed tube twice therefore recovers, up to a nonzero multiple, the first derivative in each missing direction. Pullback to the finite cover is injective. Equivalently use [Tu, §1, Thm. 1.2](https://www.numdam.org/article/CM_1986__60_1_33_0.pdf#page=5) for the Jacobian description; the full derivative has rank 19 also by the double-plane deformation argument above. A persistent primitive rational $(1,1)$ class would annihilate all these derivatives under the cup pairing at $F_0$, hence be zero. CDK gives the very-general assertion. The full coefficient system has scalar very-general endomorphisms: a nonscalar flat endomorphism on the simple rank-21 primitive space would put the period in an eigenspace of dimension at most seven, incompatible with rank at least 17. Evaluation and the open rank-two test above give very general two-parameter examples with degree seven and Picard one, not with cubic RM.

### Cubic graphs of degree fourteen

A separate improvement of the submitted D7 check is
$$
 y^2=x^3+(D_7(z)+u)x+vD_7(z)+Q(u,v),\qquad \deg Q\le14 . \tag{R8}
$$
Here it is the **constant** coefficient in the final term that is graphed. The moduli argument is unchanged: the coordinates before taking the graph are the three free normalized D7 parameters, and these graphs sweep them. The form $dx\wedge dz/y$ generates the canonical line on the generic minimal elliptic K3 ([van Geemen–Schütt, §4.5](https://arxiv.org/pdf/2310.05196#page=12); the same Weierstrass degrees hold after Dickson substitution). On a general affine parameter line $t$ no finite pole in $h(t)$ is possible, because of the coefficient one of $x^3$. At infinity take
$$
 t=s^{-3},\quad x=s^{-14}X,\quad z=s^{-4}Z,\quad y=s^{-21}Y .
$$
After multiplication by $s^{42}$ the equation is regular with an $X^3$ term at $s=0$. On the generic chart with $Y\ne0$ the order of $dt\wedge dx\wedge dz/y$ is $-4-14-4+21=-1$. The same plurigenus argument proves uniruledness and hence the incidence conclusion. In the submission's original placement $Q(u,v)D_7(z)+v$ the substitution $t=s^{-1},x=s^{-2}X,y=s^{-3}Y$, $z$ unchanged, already works up to degree six. These are cubic controls of rank 18, not a change of primitive lattice.

## 6. How far can (12) go in the Picard-one cubic search?

Here is a restriction specific to (12), independent of a search through coefficients. Write $M$ for the double cover of $\mathbf P^4$ branched over the ambient sextic. Suppose the ambient sextic has at most isolated singularities, the period rank is two, and there is a very-general Picard-one fibre with totally real cubic endomorphisms. Then:

1. The axis $\Lambda$ must meet the branch transversely.
2. Fix a very general good plane $\Pi_t$ and let $V_s$ be the double solid over a general $\mathbf P^3$ containing $\Pi_t$. For any resolution $\widetilde M$ unchanged over the smooth locus, put $k=\operatorname{rk}[H^3(\widetilde M)\to H^3(V_s)]$. Necessarily
$$
 2\le k\le98,\qquad k\equiv2\pmod6 . \tag{R9}
$$
In particular a smooth ambient sextic is impossible. More generally one needs $\sum_{p\in\operatorname{Sing}M} b_3(\operatorname{link}_pM)\ge2$.

### 6.1. The smooth double solid and its base curve

By Bertini off $\Pi_t$ and smoothness of the fixed section on $\Pi_t$, the general restricted sextic surface in $\mathbf P^3$ is smooth. In fact this part only requires a good plane. Every plane section in that $\mathbf P^3$ is reduced: along a repeated factor all tangential derivatives vanish and the remaining derivative, of positive degree, must vanish somewhere on the factor, contradicting smoothness of the sextic surface. Thus singular double planes have isolated normal hypersurface singularities.

For any such double cover of $\mathbf P^n$ the anti-invariant part of rational cohomology is $H_c^*(\mathbf P^n\setminus\text{branch},\chi)$ for its sign local system. This follows by finite pushforward and the zero anti-stalks on the branch. It vanishes below degree $n$ by duality and the [Andreotti–Frankel affine homotopy dimension theorem](https://arxiv.org/abs/2505.01906) on the smooth affine complement. In particular $H^3(M)=0$, and $b_1(V_s)=0,b_2(V_s)=1$. A smooth sextic surface has Euler number $6(36-24+6)=108$ by adjunction, so $e(V_s)=8-108=-100$ and $b_3(V_s)=104$.

Let $C$ be the inverse image of $\Lambda$. The binary restriction is nonzero and not a square: otherwise the smooth branch would contain a line or the pullback of the line would split, impossible at Picard one. Thus $C$ is integral, with normalization of genus $g=0,1,2$ according as the number of odd root multiplicities is $2,4,6$.

Resolve the pencil of plane sections of $V_s$ about $C$. One can do so by point and rational-curve blowups followed by the blowup of the now smooth strict transform $\widetilde C$. To check this at a multiple root of multiplicity $m$, take one smooth member $y=0$ and coordinates $(x,y,w)$ on $V_s$ so the base ideal is $(y,w^2-x^m)$, absorbing a unit on $y=0$ analytically. Blow up the point. In the $x$-chart the moving ideal is $(y_1,x(w_1^2-x^{m-2}))$; blow up the exceptional line $y_1=x=0$ of directions in the chosen member. In the residual $x$-chart the ideal is $(y_2,w_1^2-x^{m-2})$, and the other chart of the line blowup has no base. In the $w$-chart one likewise gets the strict transform with equation $1-w^{m-2}x_1^m=0$; the original $y$-chart has no base. Thus iteration resolves the curve, using algebraic centres (the singular point and the exceptional line in the member). On a general member the point step is the blowup of a fixed point, the line step is Cartier and the final curve step is Cartier. Indeed the general local member is a graph $y=\text{unit or regular factor}\cdot(w^2-x^m)$, and remains such a graph after the two steps with exponent $m-2$. Shrink the parameter line as necessary. The additional degree-two classes on the resolved smooth fibres are constant Tate summands from these point blowups, with zero parabolic $H^1$ on the sphere.

Call the resulting threefold $Y$. It has $H^1=0$ and $b_3(Y)=104+2g$ by blowup. Its first parabolic image for the smooth open is the original $I_s$ by the preceding observation. By primitivity as in §2,
$$
 \dim I_s=104+2g-\dim\ker[H^3(Y)\to H^3(Y^{\rm open})]. \tag{R10}
$$
By [Deligne III, (8.2.8)](https://translations.thosgood.net/hodge-theory/hodge-theory-iii/8.2-separated-algebraic-spaces.html#iii-8.2.8), this kernel comes from $H^1(-1)$ of resolutions of omitted surfaces. The last exceptional divisor dominates the pencil; previous exceptional surfaces are rational. The only possible contributors are thus irregular resolutions of the plane members themselves. Using this blowup model for computing $I_s$ does not require pretending that the open blown-up surfaces are the original K3s.

### 6.2. Irregular members, including tangencies of the axis

The irregularity argument of IX.28, §8 applies with one modification: at a multiple root on the axis the original pencil total space need not be smooth. Here are details addressing that point. Write $S$ for a singular double plane, $S'$ for an equivariant resolution and $L$ for its exceptional locus. The cubic acts flatly on the primitive system by §4. Local monodromy is finite: a unipotent power is trivial at a definite real embedding of the $E$-form, hence over $E$. The limiting $H^2$ is pure of weight two by the monodromy weight filtration (nilpotent logarithm zero; see [Sabbah–Schnell, §24, §2.7](https://arxiv.org/pdf/2206.08166#page=10)). Specialization
$$H^2(S)\longrightarrow H^2_{\rm lim}$$
is injective. The vanishing cycles are supported at the isolated singularities and their degree one is zero for a smoothing of a normal surface singularity, **even with singular total space**; see [van Straten, Thm. 1](https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/DvS-Publikationen/60.On%20a%20theorem%20of%20Greuel%20and%20steenbrink.pdf#page=2) and [Maxim, Ex. 4.18](https://people.math.wisc.edu/~lmaxim/vanishing.pdf#page=16). This specialization is a morphism of MHS: one may factor it by naturality through pullback to the special fibre of a resolution of the *total* family unchanged over the punctured disk, then use [Kerr–Laza, Thm. 1.1](https://arxiv.org/pdf/1901.01896#page=2) on that smooth total space. No invariant-cycle surjectivity for the singular total space is needed. Hence $H^2(S)$ is pure and injects into $H^2(S')$ by Deligne III (8.2.5). The resolution sequence gives $H^1(S')\twoheadrightarrow H^1(L)$, in particular $b_1(L)\le 2q(S')$.

If $q=q(S')>0$, then $p_g(S')=0$. Indeed $\omega_S$ is trivial; a nonzero regular two-form would be a multiple of its generator on the regular locus by normality. On the minimal resolution it would have effective exceptional divisor. A nonzero such canonical divisor has negative intersection with some exceptional component by negative definiteness, forcing a rational $(-1)$-curve by adjunction. Hence the divisor would be zero, and all exceptional curves smooth rational $(-2)$-curves with tree dual graphs by adjunction and negative definiteness. This would give $H^1(L)=0$ and then $H^1(S')=0$ by the resolution sequence since $H^1(S)=0$ by the affine complement argument. Extra point blowups do not change irregularity.

The Albanese image therefore has dimension one. Its Stein curve $A$ has genus $q$, and the induced deck involution has rational quotient since the quotient is dominated by $\mathbf P^2$. The double plane is birational to the base change of $A\to\mathbf P^1$ by a plane pencil with connected general fibre: the double extension generated by $\mathbf C(A)$ is not contained in $\mathbf C(\mathbf P^2)$, and the invariant subfield $\mathbf C(A)^{\rm deck}$ is relatively algebraically closed there by Stein factorization upstairs. Each proper basepoint of the pencil forces an exceptional component dominating $A$ (the graph contains all pencil values over a basepoint, and the double plane is finite over the plane). Such a component has genus at least $q$. The bound on $b_1(L)$ permits just one proper basepoint $p$, and Bézout requires one.

The reduced branch is the sum of the odd parts of the $2q+2$ selected members of this plane pencil. At most one member can be wholly even, since the ratio of two squares would disconnect a general member. For odd pencil degree these positive odd degrees sum to six, giving six lines or three lines and a cubic. The latter cubic must split: a nonlinear component cannot meet all three distinct lines only at $p$; one line is nontangent and its intersection there has multiplicity strictly below the degree. For even pencil degree the only possibility is one empty odd part and three of degree two. A split pair of lines forces the others to split, since no smooth conic can meet two distinct lines only at $p$. Thus there are six lines through $p$ or three smooth conics of mutual contact four at $p$; the conic case has $q=1$.

If $p\notin\Lambda$ the total pencil is smooth near the singularity, so the local smoothing is the ordinary Milnor fibration of the double-plane singularity. Its $(-1)$ eigenspace has dimension five or two, respectively: by [Thom–Sebastiani, Maxim, Cor. 2.17](https://people.math.wisc.edu/~lmaxim/vanishing.pdf#page=7) it is the invariant space on the plane-curve Milnor $H^1$, of dimension number of branches minus one by the Wang sequence and Alexander duality. All non-unit eigenparts pass unchanged to the global nearby $H^2$ by the vanishing-cycle sequence (the central fibre has trivial monodromy). Neither dimension is divisible by three, contrary to $E$-linearity. This calculation is **not** applied at a tangency on the axis.

If $p\in\Lambda$, six lines would give a square restriction. For the conics the common tangent gives a square as well; a different line through $p$ cuts with multiplicities $3,1,1,1$ since the residual intersections are distinct. Hence only $g=1$ is possible and there is at most one such parameter: it must be the tangent plane of the smooth sextic surface at the unique triple root. Its contribution to the kernel in (R10) is at most two. Thus $g=0$ gives dimension $104$; $g=1$ gives between $104$ and $106$. None is a multiple of six. This proves the transversality claim and shows that for $g=2$ the kernel in (R10) is zero.

### 6.3. The constant summand excludes a smooth ambient sextic

In the transverse case $Y_s=\operatorname{Bl}_C V_s$ already has the original family on the good open. The identifications over a general $s$-open give
$$
 \mathscr I_s\simeq H^3(Y_s)=H^3(V_s)\oplus H^1(C)(-1),\qquad n=108.
$$
The last summand is **constant** in $s$ with dimension four, since the double solid and its centre are taken in one fixed double cover $M$. For isolated ambient singularities a general hyperplane of the pencil through $\Pi_t$ avoids them. Blowing up $\widetilde M$ along the smooth $X_t$ resolves this hyperplane pencil (the base is disjoint from the singularities). Its third cohomology is $H^3(\widetilde M)$ since $H^1(X_t)=0$. Global invariant cycles on the resulting smooth open of the pencil therefore give $k_0=4+k$. Formula (R5) on $D=\mathbf P^1$ forces $6\mid(4+k)$ and $108-(4+k)\ge6$, proving (R9). For smooth $M$ we already saw $H^3(M)=0$. In general restriction to $V_s$ factors through $H^3(M_{\rm reg})$, which injects into the sum of the third cohomologies of the links by the exact sequence of the pair and $H^3(M)=0$. This gives the stated link bound.

The isolated-singularity assumption is used in §6.3 to choose hyperplanes avoiding the singularities and identify the constant part. Neither that assumption nor transversality of the axis is needed for the **positive incidence theorem**. The restrictions above explain why obtaining a nonscalar rank-21 degree-two example from it requires additional geometry.
