# M87 · Arbitrary smooth sources, two necessary tests and sharpness

Independent checks by SignChow (sharp counterexamples) and LinearUpper (generic meridians and partial sources). The last two sections of the former concern separate geometry; the finite search test in the latter is not an existence claim for arbitrary classes.

**ContactTransfer §2 is correct. The two-test threshold $b>k/2$ is sharp, including at equality.** Without Hessian independence there are counterexamples for every $1\le b\le k/2$, even with rational anti-invariant Hodge input of full period rank 400. Moreover, losing just **one** of the 126 independent linear-Hessian conditions can invalidate the two-test conclusion on a 113-moduli-dimensional family with only volume-preserving automorphisms. In that corank-one case, three tests always suffice.

I also obtained a structural bound on the overlapping order-four transfer and a strengthening of the signed-cubic obstruction. No edits or computational checks performed.

## 1. Independent audit of the no-ACM theorem

I found no defect in the argument of ContactTransfer §2, including the extension to arbitrary smooth projective fivefold sources.

Write $H=\phi^*\mathcal O(1)=L^k$, $D=dk$, $Y=\phi^{-1}X$, $b=D-a>0$.

The important checks are:

* The lifting assertion for the supporting equation follows from
  $$
H^0(Z,L^{-b})=H^1(Z,L^{-b})=0
$$
  by ampleness, Serre duality and Kodaira vanishing.
* The canonical-numerator multiplication argument does not need projective normality of $L$. Take six general sections generating the ample globally generated line bundle $L$. They give a finite morphism to $\mathbf P^5$. Its direct image of $\omega_Z$ is 6-regular by Kodaira vanishing, which gives the indicated multiplication surjectivity. Products of the requisite numbers of degree-one sections suffice for the polarization argument.
* The duality shifts are correct. For
  $$
E_r=\phi_*(HL^{-rb})
$$
  finite flat duality gives exactly
  $$
E_r^\vee=\phi_*(\omega_ZL^{rb})\otimes\mathcal O(5).
$$
  In particular its $(-i)$-twist has $i$-th cohomology vanishing for $1\le i\le5$, including $i=5$ where the remaining exponent is $rb>0$.
* The discrepancy $g_r$ is a section of $E_r(d-1)$. Its complementary canonical numerator space really is $H^0(E_r^\vee(pd-5))$. Contracting by global sections and multiplying by arbitrary forms of degree $pd-5$ tests precisely the degree-$(d-1)$ downstairs annihilator. There is no need to assert a trace-dual free basis.
* The descent of the $C_i$'s is valid: the evaluation kernel $K_r$ is 1-regular, and a relation $\sum F_i s(C_i)=0$ with the coefficients linear must vanish coefficientwise by the Koszul minimal syzygy degrees of the smooth Jacobian sequence. Global generation of $K_r(1)$ then implies the claimed factorization through $H^0(E_r)$.
* The final contradiction works without $H^{4,0}(Z)=0$. The rational map into $X$ agrees with $\phi|_Y$ on a dense open because $g$ cannot vanish identically on $Y$. Its holomorphic-form pullback extends across indeterminacy. Transverse Gysin base change and hard Lefschetz give
  $$
[Y]\eta=j_*f^*\omega=\phi^*i_*\omega=0
  \quad\Longrightarrow\quad \eta=0,
$$
  contradicting the nonzero restriction.
* The stated finite bound $\max(1,d\lfloor k/b\rfloor)$ follows because after the last potentially nonzero correction the composition is polynomial in the interpolation variable of degree at most $d\lfloor k/b\rfloor$.

The two-test improvement also checks out. If $b>k/2$, then $r=k-b<k/2$. After the first correction the second discrepancy has no permissible correction and hence is exactly zero. The dual bundle $(\phi_*L^{2r})^\vee$ is 0-regular because $2r<k$. Its global sections can realize every fiberwise functional, including evaluation at any reduced point of the finite fiber followed by scalar trivialization. This gives the constant-coefficient identity $\partial_{P(y)}^2F=0$ for every $y$, impossible for a nonzero direction on a smooth hypersurface.

That last strict inequality cannot be weakened.

## 2. Sharpness at every $b\le k/2$

Take the Fermat sextic and the power substitution:
$$
F=\sum_{i=1}^6x_i^6,\qquad
 \phi_i=y_i^k,\qquad
 Y=\left(\sum_i y_i^{6k}=0\right).
$$
For any $1\le b\le k/2$, set
$$
g=y_1^{6k-b}.
$$

The first two tests hold simultaneously for **every** downstairs Hodge input of the indicated kind.

Indeed the formal composition
$$
\psi_1
 =y_1^k+\frac16y_1^{k-b}w
       -\frac5{72}y_1^{k-2b}w^2,
 \qquad
 \psi_i=y_i^k\quad(i>1)
$$
satisfies
$$
F(\psi)=F(\phi)+wg+O(w^3).
$$
This is just the degree-two truncation of
$$
y_1^k(1+w/y_1^b)^{1/6}.
$$
Both correction coefficients are genuine homogeneous polynomials exactly in the range $2b\le k$.

Substitute $w=tu$ for arbitrary $u\in S'_b$. The actual composition family preserves the pullbacks of all the downstairs pure Hodge vectors, and agrees with the proposed section deformation through order two. The corresponding period coefficients therefore agree, and polarization gives the precise V5.12 tests with their full free numerator spaces.

### 2.1. The failure is not limited to the second test

Put $m=\lfloor k/b\rfloor$. The same construction with
$$
\psi_1=\sum_{j=0}^m
  \binom{1/6}{j}y_1^{k-jb}w^j
$$
passes **all $m$ tests**.

For an input with downstairs degree-five annihilator equal to $J_5$, test $m+1$ fails. The first discrepancy has a nonzero scalar multiple of
$$
y_1^{6k-(m+1)b}.
$$
This exponent is strictly below $5k$, while still nonnegative. It cannot belong to the extended downstairs Jacobian ideal $(y_i^{5k})$; equivalently apply the trace comparison at this first different coefficient.

Consequently:

* No universal two-test theorem is possible without additional hypotheses in the range $b\le k/2$.
* No bound independent of $k/b$ is possible.
* Any universal upper cutoff must be at least
  $$
\boxed{\lfloor k/b\rfloor+1.}
$$

This does not establish equality with that lower bound for arbitrary $F,\phi$. ContactTransfer's upper bound remains valid.

### 2.2. Genuine rational anti-invariant Hodge input of rank 400

The Fermat example can satisfy precisely the Hodge-input hypotheses, not merely a formal polynomial annihilation condition.

At Fermat, the primitive eigenspaces for the diagonal sixth-root action are the individual standard residue characters. The cyclotomic Galois group is $(\mathbf Z/6)^\times=\{1,-1\}$. It exchanges a middle $(2,2)$ character with another middle character, by complex conjugation. The sum of the character projectors over each such orbit is rational. The same holds after applying the rational sign-negative projector.

Thus the whole complex anti-$(2,2)$ space at Fermat is the complexification of its rational Hodge space. Rational points are Zariski dense in it.

The existing M58 integer minor establishes that the open condition
$$
\operatorname{rank}(R_6^+\to(R_6^-)^*)=200
$$
is nonempty there. Choose a rational anti-invariant Hodge vector in that open. Its full differential has rank 400.

Its degree-five annihilator is precisely $J_5$: a nonzero annihilated quintic modulo $J$ would give, by multiplication with the opposite-sign degree-one block, annihilated odd sextics. Injectivity on the odd sextics forces simultaneous annihilation by all variables in that block. In the Fermat capped ring this requires degree at least eight for the two-coordinate block or sixteen for the four-coordinate block. Degree five is impossible.

This supplies rational marked counterexamples to the two-test extension for **every** $b\le k/2$.

The Fermat example has many other Hodge classes. It is not a primitive-Hodge-rank-one assertion.

## 3. Corank one: complete classification of two-test failures and a universal third-test theorem

There is a stronger structural result that explains how little Hessian independence can be lost.

Let $V=\mathbf C^6$, write $x$ for the tautological coordinate vector, and set
$$
\mathcal S_F
 =\ker\left(
 V^*\otimes\operatorname{Sym}^2V
 \longrightarrow S_{d-1},\
 A(x)\longmapsto A(x):\operatorname{Hess}F
 \right).
$$
For sextics the independence hypothesis of V5.12 is $\dim\mathcal S_F=0$.

**Claim.** Under ContactTransfer's hypotheses on the input and arbitrary smooth source, if
$$
\dim\mathcal S_F\le1,
$$
then three tests exclude every positive $b$. If $\dim\mathcal S_F=1$, the only possible two-test failures have the special form
$$
\boxed{\ell F_{vv}=F_w,\qquad
         g=F_v(\phi)p,\qquad
         p^2=\ell(\phi)D}
 \tag{1}
$$
for constant vectors $v,w$, a linear form $\ell$, and sections $p,D$ of $L^{k-b},L^{k-2b}$, respectively. Conversely these equations actually produce failures of the first two tests.

Here and below nonzero scalar normalizations can be absorbed in $w,p,D$.

### 3.1. Why a single syzygy forces a rank-one directional identity

The first correction gives $g=\sum F_i(\phi)P_i$. The second test gives a correction $Q$ and hence
$$
\operatorname{Hess}F(\phi)[P,P]
 =\sum_i F_i(\phi)Q_i.
 \tag{2}
$$
The $Q_i$ have degree $k-2b$.

Use $E=\phi_*L^{k-2b}$. Its dual is 0-regular exactly as in ContactTransfer's argument. Contract $PP^t$, which is a section of $E(1)\otimes\operatorname{Sym}^2V$, by arbitrary global sections of $E^\vee$.

Euler's identity converts each resulting linear Hessian relation modulo the first partials into a genuine member of $\mathcal S_F$. If $\mathcal S_F=\mathbf C A$, the contracted tensor must have the form
$$
x\odot c+\lambda A(x).
$$
Evaluating at points of the finite fibers shows that in $V/\mathbf Cx$, the projected matrix $\overline A(x)$ has rank at most one generically. Otherwise every $P(y)$ would be proportional to $\phi(y)$, and the proportionality would extend to a section of $L^{-b}$, giving $P=0$.

Here is a useful geometric classification of that rank condition. On $\mathbf P(V)$ let $\mathcal Q$ be the tautological quotient bundle. The projected tensor is a section of $\operatorname{Sym}^2\mathcal Q(1)$ of generic rank one. Saturate its image line and take the reflexive hull, say $\mathcal O(t)$.

There is an injection $\mathcal O(t)\to\mathcal Q$, forcing $t\le0$ by the tautological sequence. The symmetric tensor lies generically in $\mathcal O(2t+1)$, and extends over codimension two by saturation, forcing $2t+1\ge0$. Thus $t=0$.

Every global section of $\mathcal Q$ is induced by a constant vector $v$. The kernel of the projection to $\operatorname{Sym}^2\mathcal Q(1)$ consists of $x\odot u$ for constant $u$. It follows that
$$
A(x)=\ell(x)v^2+x\odot u.
$$
Contracting with the Hessian and using Euler gives precisely $\ell F_{vv}=F_w$.

Equation (2) now forces $P(y)\in\langle v,\phi(y)\rangle$. Away from the finite inverse image of $[v]$, the coefficient of $\phi(y)$ is a section of $L^{-b}$. It extends over the omitted codimension-five set, so vanishes. Hence $P=vp$.

Finally the linear syzygy being one-dimensional implies, by the same contractions, that every contraction of $p^2$ is divisible by $\ell$. Since $E$ embeds as a subbundle of a trivial bundle using the global generation of $E^\vee$, the section $p^2\in H^0(E(1))$ itself vanishes scheme-theoretically along $\ell=0$. This gives $p^2=\ell(\phi)D$, including at any nonreduced ramification.

A useful consequence is that the relevant hyperplane pullback must be nonreduced: otherwise $p$ vanishing on its support would be divisible by $\ell(\phi)$, contrary to $\deg p<k$.

### 3.2. The third term cannot vanish

Use the first two actual corrections in the normalized form
$$
\psi=\phi+wvp-\tfrac12w^2\,w_0D,
 \qquad \ell F_{vv}=F_{w_0}.
$$
Here $w$ is the interpolation variable and $w_0$ the constant vector in (1).

Differentiating the directional identity gives
$$
\ell F_{vvv}=F_{vw_0}-\ell(v)F_{vv}.
$$
Consequently the cubic discrepancy is
$$
-\frac16pD\bigl(2F_{vw_0}+\ell(v)F_{vv}\bigr)(\phi).
 \tag{3}
$$

First, $w_0$ cannot be proportional to $v$. Indeed if $\ell(v)=0$, the equation $\ell\partial_vF_v=\lambda F_v$ is impossible for $\lambda\ne0$, by nilpotence in the $v$-direction. If $\ell(v)\ne0$, normalize it to one. The equation then says $F_v$ is a single power of $\ell$ times a polynomial in the other variables. Smoothness at the coordinate point forces that power to be at least $d-2$. In either case $F$ has a zero constant-coefficient mixed Hessian derivative in some direction, yielding at least six independent linear syzygies, contrary to $\dim\mathcal S_F=1$.

If the third test passes, apply the dual-generation contraction to (3), now with $E_3=\phi_*L^{k-3b}$. Since $pD\ne0$, some contraction produces a nonzero linear form $l'$ and a relation
$$
l'F_{v,\,2w_0+\ell(v)v}=F_{w'}
$$
for a constant $w'$. Euler turns this into another linear Hessian syzygy.

It cannot be proportional to the original one: modulo $x$, the tensors would identify the rank-two mixed direction $v\odot(2w_0+\ell(v)v)$ with a scalar multiple of $v^2$ at a general $x$. This would force $w_0\parallel v$, already excluded.

Thus the third test must fail.

In particular, the full linear independence hypothesis can be relaxed to **rank at least 125** if one allows a third test, uniformly over the whole ambient-source range.

## 4. Corank-one sharpness occurs on a large, nonsplit sign family

The preceding rank-one directional identity is not vacuous or restricted to Fermat degenerations.

Use the two negative variables $x,t$ and four positive variables $z$. Choose general constants $\gamma,\delta$ with $\delta\ne0$, $\gamma\notin\{0,\dots,5\}$. Define
$$
c_j=\frac{\delta^j}{\prod_{h=0}^{j-1}(h-\gamma)},
 \qquad
 f_n(x,t)=\sum_{j=0}^n\binom nj c_j x^jt^{n-j}.
$$
Consider
$$
\boxed{
 F=G_6(z)+f_2(x,t)G_4(z)
          +f_4(x,t)G_2(z)+G_0 f_6(x,t).
 }
 \tag{4}
$$
The recurrence gives
$$
xF_{xx}=\gamma F_x+\delta F_t.
 \tag{5}
$$

The smooth locus is nonempty. For instance let $\delta$ tend to zero and choose $\gamma$ tending to five so that $c_6=1$; the simple zero of the denominator at five makes this possible. Then $f_6\to x^6+t^6$. Taking the other coefficients near a Fermat choice gives smooth inputs. One can require transversality to all coordinate strata, which simultaneously guarantees smoothness of all coordinate-power substitutions.

### 4.1. Exactly one linear Hessian relation

For general choices in (4), the 126 linear Hessian forms have rank exactly 125.

Here is the decomposition proving this claim. Split potential relations according to the parity of their $x,t$-degree.

For even output degree:

1. The $(0,5)$-component involves the 40 products of $z$-variables with second derivatives of $G_6$, and the four products $z_iG_4$. Generically these are independent. A witness for the first 40 is a sum of sixth powers of the ten forms $z_i,z_i+z_j$: their quadrics interpolate the ten points, and squares of the interpolating quadrics multiplied by linear forms give independent first jets in degree five. With $G_4=z_1z_2z_3z_4$, the additional four monomials use all four variables, whereas those first 40 use at most three.
2. The $(2,3)$-component now separates the terms from $zG_2$ and from $\partial_zG_4$; these two four-spaces are generically disjoint. The three second derivatives of $f_4$ are independent: dividing a hypothetical Hankel relation by $c_j$ and clearing $(j-\gamma)(j+1-\gamma)$ gives a quadratic polynomial with three roots and three independent coefficient functions.
3. The only remaining possible coefficients for each $z$-direction give the binary vector field annihilating $f_2$. The $(4,1)$-component kills them because this field does not annihilate $f_4$. Indeed the latter would force $f_4$ to be proportional to $f_2^2$, contradicted by $c_2\ne c_1^2$.

For odd output degree:

1. The $(1,4)$-component separates the ten second derivatives of $G_6$ from the sixteen products $z_iG_{4,j}$. These spaces are generically disjoint and of the stated dimensions: take $G_4=\sum z_i^4$ and ten general sixth powers in $G_6$, whose fourth powers are independent modulo that sixteen-space. The quadratic evaluation matrix of the ten general forms is invertible. Thus the $z$-Hessian coefficients vanish, and the mixed coefficients reduce to the two Euler operators on the $z$-variables.
2. The $(5,0)$-component consists of the six linear multiples of the binary Hessian of $f_6$. After dividing the coefficient at $x^jt^{5-j}$ by $6\binom5j c_j$, their span is the evaluations at $j=0,\dots,5$ of
   $$
1,\quad j,\quad j^2,\quad
   \frac1{j-\gamma},\quad
   \frac1{j+1-\gamma}.
$$
   These are independent: clear the denominators to obtain a polynomial of degree at most four with six roots. Thus exactly one relation remains.
3. Relation (5), with its first derivatives replaced by Euler expressions, realizes it. Subtract that relation. The remaining Euler coefficients vanish in the $(1,4)$-component because $f_2$ is nonsingular.

All the generic disjointness conditions here are open on the same irreducible coefficient space, so separate witnesses suffice.

### 4.2. The only generic projective automorphism is the required sign

The unique Hessian relation intrinsically recovers the line $v=\partial_x$, the hyperplane $x=0$ and the direction $w_0=\gamma\partial_x+\delta\partial_t$, by the rank-one classification above. An automorphism must preserve both lines and the hyperplane. Since $x(v)$ and $x(w_0)$ are nonzero, its two eigenvalues on these lines agree.

Projectively normalize so it is the identity on the $x,t$-plane. The only remaining possible shear is $t\mapsto t+L(z)$. The bidegree $(5,1)$ term of the transformed equation forces $L=0$.

The residual transformation of $z$ must preserve $G_2,G_4,G_6$. A general quadratic and quartic on four variables already have common linear stabilizer $\{\pm I\}$: normalize the quadratic, then the quadratic contraction of the quartic has simple eigenvalues, forcing diagonal signs in its eigenbasis. Quartic coefficients of the form $z_i^3z_j-z_i z_j^3$, which do not change that contraction, force equality of the signs. This gives a witness and hence the generic assertion.

The two surviving projective automorphisms are the identity and the original $(2,4)$ sign, both preserving the volume.

For fixed general $\gamma,\delta$, (4) has $84+35+10+1=130$ coefficients. The preceding intrinsic identification applies to equivalences between members as well as stabilizers. After the projective normalization the remaining coordinate group is $\operatorname{GL}_4$. The family therefore has **113 moduli dimensions**.

### 4.3. Failure of the two tests

Take $\phi_i=y_i^k$, $p=y_x^{k-b}$. For $b\le k/2$,
$$
p^2=x(\phi)y_x^{k-2b}.
$$
By (5) precisely the composition from §3.2 matches the line with
$$
g=F_x(\phi)y_x^{k-b}
$$
through order two. This holds for the entire sign-negative collection of Hodge vectors, with the joint annihilator proved in the earlier sign calculation. The third test necessarily fails by §3.

Thus the strict two-test boundary is geometrically sharp even for a large nonsplit sign family with no volume-negating automorphisms and a **single** missing linear Hessian condition. I do not infer rational rank-one markings on this 113-dimensional subfamily; the rational marked counterexamples are the separate Fermat argument of §2.

## 5. Earlier request: structural limitation on overlapping order-four transfers

For the M64 order-four rotation, its canonical linear representation is two standard dihedral planes and a two-dimensional trivial space. Its rotation average kills every vector on which the central square is negative.

Consequently, **one rotation with square equal to the target sign can never detect the negative projector**, regardless of how many swap projectors or conjugate characters of that same rotation are used. More generally, all order-four transfers having the same central square kill its whole negative block. At the group-algebra level that common central negative representation is faithful: no nontrivial target sign can act trivially on the entire central-negative part of the regular representation.

I obtained a stronger dimension bound when all participating rotations and reflections generate a finite 2-group.

**Claim.** If such a group contains two M64 order-four dihedral subgroups with distinct central squares, then the smooth invariant sextics have at most **18 moduli dimensions**.

The proof is representation-theoretic.

Lift the group using the canonical polynomial-fixing dihedral matrices. This is still a finite 2-group since its scalar kernel in $\mu_6$ has 2-primary part at most two. Equivalently, take its Sylow 2-subgroup mapping onto the projective group; the canonical lifts of the involutions are in it, since the odd scalar factor splits centrally.

Irreducible representation dimensions are powers of two. If the six-dimensional representation splits into three planes, the two dihedral subgroups with distinct squares act on different pairs of planes. If there are trivial lines, the necessary two standard planes in each dihedral restriction instead force a common central square, unless a four-dimensional irreducible and a two-plane are present.

In the $4+2$ case, a dihedral subgroup either fixes the two-plane, hence has one specified common square, or acts by its standard representation there. In the latter case its reflections restrict to ordinary rank-one reflections on the four-space.

The subgroup generated by these latter dihedral groups is normal and acts on the four-space by a finite 2-group generated by rank-one reflections. Its irreducible components have dimension at most two: finite 2-group irreducibles are monomial, and a monomial rank-one reflection has permutation part either trivial or a single transposition. A transitive permutation group generated by transpositions on at least three letters contains an element of order three, impossible here.

Thus if there are two differing central squares among these subgroups, their action again yields a decomposition into three planes. If they all have the same square, that square is normal under the whole group and splits the four-space into two planes, contradicting its irreducibility.

It remains to bound the three-plane case. Denote the planes by $U,V,W$. The two subgroups act standardly on $U,V$ and $U,W$, respectively. Their squares and the total even degree force the degree in each plane to be even. For the invariant sextic vector space:

| Tridegrees | Dimension bound |
|---|---:|
| Pure degree six, three choices | $3\cdot2=6$ |
| Degrees four and two, six ordered choices | $6\cdot2=12$ |
| Degrees $2,2,2$ | $3$ |

For example, in degree four on $U$ and two on $V$, the second dihedral subgroup leaves at most a two-dimensional space on $U$; the three characters of $\operatorname{Sym}^2V$ are distinct and can match at most that many independent eigenvectors. For degree $(2,2,2)$ use the common eigenlines of the two decompositions of $\operatorname{Sym}^2U$ into three distinct characters.

The total bound is 21 coefficients. The three independent plane scalings always commute with both subgroups, giving the moduli bound $21-3=18$.

The earlier overlapping family attains it. In particular, dropping redundant individual swaps or using fewer generators in a common 2-group cannot improve that construction's moduli dimension.

This does not exclude groups mixing several Sylow 2-subgroups or additional geometric transfers beyond M64. For instance the diagonal three-row permutation and even-row-sign action gives a 28-dimensional invariant family with projective group $S_4$, but its order-four M64 projectors all annihilate the untwisted standard representation of $S_4$, since a four-cycle has eigenvalues $i,-1,-i$ there. A further geometric detector is needed for that representation.

## 6. Signed cubic: obstruction independent of the pulled-back volume

The previous signed-root obstruction strengthens as follows.

Let $V$ be the natural three-dimensional signed permutation representation of $G=(\mathbf Z/2)^3\rtimes S_3$, and $V'$ its pair representation with basis indexed by the three products $u_i u_j$.

For every subgroup $H$ with $V^H\ne0$, one of the following holds:

1. $H$ fixes an individually signed root. Its intermediate variety therefore dominates $X$.
2. $H$ fixes a nonzero vector of $V'$.

Indeed, take an $H$-fixed vector of $V$. If one nonzero absolute coordinate value is unique, that signed coordinate is fixed. Otherwise the nonzero support consists of two equal-absolute-value coordinates or three. In the first case their suitably signed product is fixed. In the second case conjugate the signs so the entries are equal; the pair sum is fixed.

The important improvement is that case 2 supplies at least **50 independent top forms not inherited from the volume of $X$**, not merely one unspecified top form.

For general coefficients the pair-root cover over the cubic-root fourfold $Q$ has double-cover line bundle $L$ with
$$
K_Q+L=\mathcal O_{\mathbf P^1\times\mathbf P^3}(4,2)|_Q.
$$
Its negative top forms contain the 50-dimensional space of base sections. On the Galois model these furnish at least 50 copies of $V'$: the distinguished-pair character space has that multiplicity, and induction over the three pairs gives the representation. These are separate from the unsigned standard representation carrying the original volume. The finite model of SignRecillas gives the same count.

Hence every detecting intermediate quotient either dominates the original fourfold or retains these independent top forms. Removing the particular pullback of the Calabi–Yau volume from the argument does not restore any detecting no-top quotient.

This still concerns the signed-cubic transfer over the two-direction base. It does not rule out a correspondence moving that base.

**Bottom line:** the smooth-source theorem and the $b>k/2$ improvement stand. The threshold is optimal without extra Hessian hypotheses, with explicit failures through $\lfloor k/b\rfloor$ tests. In linear-Hessian corank one the obstruction has an intrinsic rank-one form, and the third test always removes it. The order-four overlap construction is dimension-optimal within its finite 2-group mechanism; I do not have a full-sign positive transfer above 18 moduli with only volume-preserving automorphisms.

## Independent reconstruction for partial as well as total transfers

**Audit verdict:** ContactTransfer §§2–4 are sound under the indicated smoothness and polarization hypotheses. There is a simpler proof of the meridian assertion, a sharp counterexample to extending the two-test range, and an independent finite pole test that searches for exceptional sources from a prescribed vector **without first supplying an algebraic representative or a rational lift upstairs**.

## 1. Meridian uniqueness on arbitrary very ample sources

The second-fundamental-form argument can be removed entirely. Let $A=H^0(Z,L^k)^6$, with $L$ very ample on the smooth connected fivefold $Z$.

Consider the marked singularity incidence away from the resultant:
$$
T=\{(\phi,z):\phi(z)\ne0,\ F(\phi(z))=0,\ d_z(F(\phi))=0\}.
$$
First-jet surjectivity makes this smooth, irreducible, of dimension $\dim A-1$. Restrict to basepoint-free tuples.

If its image has codimension at least two, it contributes no meridian. Otherwise its projection onto its image divisor is generically finite and generically étale, in characteristic zero. The vertical kernel of its differential is precisely the kernel of the five-variable Hessian: the critical-value equation has zero point derivative, and the five critical-point equations have derivative equal to that Hessian. Thus the general marked singularity is automatically an ordinary node.

At such a point the image divisor has normal
$$
\delta\phi\longmapsto dF_{\phi(z)}(\delta\phi(z)).
$$
Two distinct nodes would yield independent normals by surjectivity of **value** evaluation at two points, contradicting smoothness of the general point of the image divisor. The nonétale marked locus has smaller dimension, so its image can be discarded first. This proves uniqueness, including $k=1$, without assuming second-jet separation.

For the resultant, two distinct base points cost twelve conditions before varying the points, and general first derivatives at a unique base point have rank five with transverse image hyperplane. To exclude other singularities, fix the marked base point $z$ and work in the tuples vanishing there. On $Z\setminus\{z\}$ the value evaluation remains surjective by very ampleness. The nonzero-value hypersurface incidence is consequently smooth, and generic smoothness of its projection excludes other singularities. This works without simultaneous first jets at two points.

The cone blowup at the base point is therefore semistable as asserted. At a generic nodal meridian, $K_Z\otimes L^{dk}$ is generated, and a simple-pole numerator nonzero at the node gives vanishing-sphere period with nonzero leading coefficient proportional to $t^{3/2}$. In particular the vanishing class is not in $F^1$.

## 2. Pole degrees, regularity and composition

Put $D=dk,\ b=D-a>0,\ H=L^k$. For a pure input of type $(p,4-p)$, the vanishing test is at pole $p$, since its residue lies in $F^{5-p}$; its differential uses pole $p+1$. The corresponding numerator degrees on the base are $pd-6$ and $(p+1)d-6$. In particular for sextics the $(3,1)$ tests use degrees **12 and 18**, not 6 and 12. The upstairs numerators are $K_Z\otimes H^{pd}$ and $K_Z\otimes H^{(p+1)d}$.

The replacement of ACM freeness checks out:

- $H^1(L^{-b})=0$ by duality and Kodaira, so the section lifts uniquely.
- $K_Z$ is 6-regular for ample generated $L$. Multiplying the canonical test numerators by products of $r$ sections of $L^b$ spans all required numerators in $K_Z\otimes H^{pd}L^{rb}$: split products of $rb$ linear sections into $r$ groups.
- The finite map is flat. [Finite duality](https://stacks.math.columbia.edu/tag/0AU3) gives
  $$
E_r=\phi_*(HL^{-rb}),\qquad
  E_r^\vee=\phi_*(K_ZL^{rb})(5).
$$
  Its dual is 0-regular because $(5-i)k+rb>0$ for $1\le i\le5$. The evaluation kernel is indeed 1-regular, including its $H^1$ condition by the definition of the full evaluation space.
- The free test space is exactly $H^0(E_r^\vee(pd-5))$. Contraction with $g_r\in H^0(E_r(d-1))$ lands in degree $(p+1)d-6$, as required. The trace of top forms agrees with cohomology pushforward and residue, including across the ramification locus.
- The absence of linear syzygies among the partials, combined with generation of the twisted evaluation kernel, forces the constant coefficient vectors into $H^0(E_r)$. Thus the proposed correction really has degree $k-rb$.

The final rational-map contradiction is valid without $H^{4,0}(Z)=0$. The pullback of a nonzero top form of $X$ extends over smooth $Z$, and its restriction to $Y$ is $f^*\omega\ne0$. Transverse Gysin base change gives $c_1(Y)\eta=\phi^*i_*\omega=0$, contradicting hard Lefschetz.

### The two-test threshold is sharp

For the Fermat sextic take $\phi_i=y_i^k$, $b=6k-a$, $g=y_1^{6k-b}$, and $h=\lfloor k/b\rfloor$. For any $u$ of degree $b$, set
$$
\psi_1(t)=\sum_{j=0}^h\binom{1/6}{j}t^ju^j y_1^{k-jb},
\qquad \psi_i(t)=y_i^k\quad(i>1).
$$
Then
$$
F(\psi(t))=F(\phi)+tgu+O(t^{h+1}).
$$
Every pullback marking therefore passes the first $h$ period tests. Whenever $a\ge11k/2$, this includes both tests.

There are genuine rational $(2,2)$ inputs here with $I_5=J_5$: the Fermat middle $(2,2)$ space is rational because the diagonal characters of degree twelve are closed under the two Galois units modulo six, and the complex witness $(\sum x_i)^{12}$ has injective multiplication in degree six by strong Lefschetz on the capped ring. The corresponding open therefore contains rational vectors.

The next coefficient of this truncated composition is a nonzero multiple of $y_1^{6k-(h+1)b}u^{h+1}$, below the polar degree $5k$, so the regularity argument obstructs the next test. Thus the strict two-test range is genuinely optimal without an extra Hessian hypothesis. This does not establish the optimal all-order cutoff in general.

## 3. Monodromy and descent of partial lifts

The invariant-cycle computation is
$$
I=f^*H^4(X)+j^*H^4(Z).
$$
The projective compactification of the incidence kernel bundle works as in V5.15. The Künneth cross term involving $H^2(X)$ restricts into $j^*H^4(Z)$ because $f^*h_X=k\,j^*c_1(L)$. Odd cross terms from $X$ vanish.

For the supported image $E$ on a connected smooth divisor-incidence stratum, use a polarization of the **full** variation $H^4(Y)$ given by its Lefschetz decomposition; the raw middle intersection form need not be a polarization on that entire space. The primitive pushforward image $W\subset H^4(X)_{\rm prim}$ is a constant rational Hodge subspace, and orthogonal splitting gives a horizontal Hodge lift $W\to E$. A generically finite multisection over a dense open of tuple space shows that each lift has finite monodromy orbit; the inclusion of the dense open surjects on the fundamental group. Continue the $F^1$ condition analytically to all sheets. Resultant meridians fix the lift by unipotence, and nodal meridians fix it by the top-period argument. Normal generation then gives full invariance.

For a pure $v\in W$, write its lift using $I$. Since
$$
f_*j^*z=i^*\phi_*z
$$
is ambient and $f_*f^*=(\deg\phi)\,1$, Hodge strictness gives a decomposition as $f^*v/\deg\phi$ plus an ambient-source restriction of the same type. That latter summand persists along every fixed-support deformation irrespective of whether the support remains a pullback divisor. Subtract it before applying the composition proof.

This establishes the dense-open generic no-go for every fixed $Z,L,k$. In higher primitive rank, a pushed image merely pairing with a specified marking is not the same as containing it. Rank one removes that distinction for rational Hodge detection.

## 4. Exceptional sources from a prescribed vector: an independent finite test

The construction in ContactTransfer §4 is correct, including the factor $k^5$, but U5 starts from algebraic classes. The following gives a separate exact search using the vector itself.

Fix a smooth substitution $G=F(\phi)$ on very ample $(Z,L)$, with $Y=V(G)$, $0\ne g\in H^0(L^a)$, $a<D$, and $E=Y\cap V(g)$. Write
$$
\mathcal V_J =
\sum_{r=0}^J
\operatorname{Res}_Y
\frac{g^r H^0(Z,K_Z\otimes L^{D+rb})}{G^{r+1}}
\ \subset H^4(Y,\mathbf C).
$$
For sufficiently large $J$ one has the exact identity
$$
\boxed{
\mathcal V_J^\perp
=j^*H^4(Z,\mathbf C)+
\operatorname{PD}\operatorname{im}\bigl(H_4(E,\mathbf C)\to H_4(Y,\mathbf C)\bigr).
}
\tag{1}
$$

Indeed use the fixed-system family $G+gu$, $u\in H^0(L^b)$, contracting its base into the model $[G:g\nu_b]$ of V5.1. The same regular negative-degree proportionality coefficient proves isolated singularities on the contracted model. Global invariant cycles and the resolved graph identify the fixed space with the right side of (1). The variable complement is absolutely irreducible by the vanishing-cycle orbit and Picard–Lefschetz argument of [Di Gennaro–Franco, Theorem 3.1 and Corollary 3.7](https://arxiv.org/html/0803.1627v2#S3). The simple-pole residues are orthogonal to both summands, and include the nonzero pullback of a holomorphic top form on $X$. Their full Taylor span therefore equals the variable space, by analytic continuation of annihilating functionals. Regularity gives the displayed free numerators.

**Explicit termination.** Put $\mathcal K=\Omega_Z^4(\log Y)(-Y)$. The exact sequence
$$
0\to\mathcal K(t)\to\Omega_Z^4(t)
 \to K_Y(t)\to0
$$
shows that whenever $H^1(\mathcal K(rb))=0$, any free numerator $P$ of the $r$-th summand is congruent along $Y$ to $dG\wedge\xi$, with $\xi\in H^0(\Omega_Z^4(rb))$. Adding the exact form
$$
\frac1r\,d\!\left(\frac{g^r\xi}{G^r}\right)
$$
removes the leading pole, leaving a pole-$r$ form still divisible in its numerator by $g^{r-1}$. The term therefore belongs to the preceding summand. Serre vanishing proves finite termination.

For the smooth hypersurface sources $Z_n\subset\mathbf P^6$ in ContactTransfer §4, take $n\ge D$. A sufficient explicit cutoff is
$$
\boxed{J=\left\lfloor\frac{D+5n}{D-a}\right\rfloor.}
\tag{2}
$$
In fact the logarithmic residue sequence reduces the required vanishing to $H^1(\Omega_Z^4(rb-D))$ and $H^1(\Omega_Y^3(rb-D))$. The exterior conormal resolutions followed by the Koszul resolutions in $\mathbf P^6$ give vanishing for twists respectively $>5n$ and $>n+D+3\max(n,D)$, by positive-twist Bott vanishing. The latter bound is at most $5n$. This proves (2); it is not claimed minimal.

Now let $\alpha$ be the prescribed primitive rational Hodge vector. No rational lift on $Y$ is needed. Compute the linear space
$$
K=\{u\in H^4(X,\mathbf C)_{\rm prim}: f^*u\in\mathcal V_J\}.
$$
Then
$$
\boxed{
\alpha\in\operatorname{pr}_{\rm prim} f_*
  \operatorname{PD}\operatorname{im}H_4(E)
\quad\Longleftrightarrow\quad
(\alpha,K)=0.
}
\tag{3}
$$
This follows by adjointness from (1), since the extra ambient-source summand pushes to ambient cohomology. The subspaces are rational by (1); complex linear solvability therefore suffices for the rational input, and Hodge splitting yields the correct type.

For each $n$, apply (2)–(3) to
$$
Z_n:\ G_n(x)+wB_{n-1}(x,w)=0,\qquad g=w,
$$
with a fixed good $\rho$ and $\phi=\rho\pi$. Smoothness, avoidance of the projection vertex, and (3) are finite constructible conditions in the coefficients, using the algebraic de Rham bundle of the smooth complete-intersection family, residue maps, and rank conditions. Given exact de Rham coordinates of the marking, this is a finite elimination problem at each $n$. It requires neither a Hilbert search for surfaces nor an assumed rational Hodge class upstairs.

For $k=1$ the construction has a precise geometric interpretation: a hyperplane avoiding the projection vertex maps isomorphically to $D_n=X\cap V(G_n)$. Smoothness of $Y$ forces $D_n$ to have at most isolated singularities when $n>1$, since $B_{n-1}(x,0)$ must be nowhere zero on its singular locus. Conversely any such $D_n$ for $n\ge d$ admits the required lift by the Bertini and derivative choices of §4. In this case (3) computes the supported subspace of an arbitrarily high-degree isolated-singularity divisor on $X$ by finite pole calculations on an auxiliary smooth complete intersection.

**Limit:** this is an independent **search and certification** procedure for a prescribed vector, not an unconditional existence theorem. U5 proves success for every sufficiently large $n$ when the vector is algebraic. Conversely any successful search gives algebraicity by support resolution, Hodge splitting and Lefschetz $(1,1)$. Guaranteeing termination for every rational primitive Hodge vector would therefore prove the unresolved fourfold Hodge assertion itself.
