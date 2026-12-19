# An adjoint chamber with a single moving block, and a two-sided charge law for its links

All surfaces are complex projective. Cycle classes and lattice splittings are rational unless specified; coherent cohomology and Ext are over $\mathbf C$. I use the Kummer pair $X,Y$ and the **actual** rank-two bundle $V$ of [IX.50, §§1–2](../proofs/ix-kummer-seed.md), with the signs of [the joined construction](../proofs/ix-kummer-joined.md). Write $R=\ker(\operatorname{tr}:\mathcal End V\to\mathcal O)$, not the entire endomorphism bundle. Let $h,k=Mh$ be the small rational ample wall perturbations of IX.50, $k^2=2h^2$. The involutions $\tau_X,\tau_Y$ are the translations by the nonzero two-torsion radicals modulo inversion. Their anti-invariant lattices are $K_X,K_Y$. These letters do **not** denote the canonical bundles. For any bundle $D$ put
$$
 B(D)=\left[-\operatorname{ch}_2(D)+\frac{c_1(D)^2}{2\operatorname{rk}D}\right]_{22},\qquad
 \kappa(D)=e^{-c_1(D)/\operatorname{rk}D}\operatorname{ch}(D).
$$
Here $22$ is cohomological bidegree; tensors act by contracting against $X$. Thus $B(V)=M$, $M^\dagger M=2\operatorname{pr}_{K_X^\perp}$ and $MM^\dagger=2\operatorname{pr}_{K_Y^\perp}$. Let $\Phi$ be the full multiplier-two completion in §1 of the joined construction.

**Positive result.** There are algebraic bundles $E$ of unbounded rank with
$$
 \det E=\mathcal O,\qquad B(E)=4\Phi,\qquad \kappa_3(E)=0.
$$
They are semistable on **every** fibre in each direction at the wall, semistable at every positive product combination of the wall polarizations, and **stable on the product in an open nonmatching chamber accumulating at this wall**. In the entire two-level presentation there is just **one** non-exterior stable factor, a line twist of the rank-three adjoint $R$. There is no $V$ factor. In particular the scale here is the period contribution of one adjoint, not that of two oppositely twisted adjoints. See §§5–7 for the construction, including the nonzero link from the moving block, the integral correction, and a positive flow proving stability.

**Direct-link test.** Suppose $F,G$ are stable bundles at the two wall polarizations of slope zero, of ranks $a,b$, with **both** $c_1(F)\in K_X\setminus0$ and $c_1(G)\in K_Y\setminus0$. Put $d=h^1(F)$, $e=h^1(G)$. Then
$$
 m=\dim\operatorname{Ext}^1(R,F\boxtimes G)>0
 \quad\Longrightarrow\quad
 de=8ab,\qquad mb\le d,\qquad ma\le e.                         \tag{1}
$$
The same holds in the reverse direction, with the same multiplicity. In particular $m\le2$, $b\le d\le 8b$, $a\le e\le 8a$. This is an equality of ordinary Euler charges, not a sufficient numerical criterion. The proof in §§3–4 uses the trace pairing of the isolated eight-point part of a derived adjunction; it does **not** discard the exceptional fibres of a Dirac transform. I do not infer an example with both deviations nonzero from (1). The positive result above is the outside-wall alternative: its actual moving arrow changes one reduced first class, and it has genuine exterior blocks with both deviations nonzero. No matching stable seed or Picard-one correspondence is claimed.

## 1. Checking the original carrier and the adjoint

Use $p_X,p_Y$ for projections and $o_X,o_Y$ for point classes. Put $\beta_X=-\sum e_a/4$, $\beta_Y=-\sum f_b/4$ in terms of the exceptional curves, $\beta=\beta_X+\beta_Y$. The normalized Mukai tensor of $V$ is
$$
 e^{-\beta}v(V)=2-M+o_Xo_Y,\qquad v(D)=\operatorname{ch}(D)\sqrt{\operatorname{td}}.
$$
Indeed the restriction at a free parameter is the pushdown of a flat line from the double cover of a Kummer surface by the blowup of the abelian surface. Its Euler characteristic is zero; with $c_1=2\beta_i$ and $\beta_i^2=-2$ this gives the normalized triple $(2,0,0)$. All restrictions have the same triple. The opposite normalized Chern roots give $\kappa_2(V)=-2o_X-2o_Y-M$, $\kappa_3(V)=0$ and $\int\kappa_4(V)=(8+\operatorname{tr}(M^\dagger M))/12=3$. The square roots of the Todd classes give the displayed corner. If the normalized roots are $z,-z$, the roots of $R$ are $2z,0,-2z$. Thus
$$
 v(R)=3-5o_X-5o_Y+35o_Xo_Y-4M,\qquad B(R)=4M.                  \tag{2}
$$
In particular $\operatorname{ch}_4(R)$ integrates to $48$, not $35$. The trace pairing identifies $R$ with $R^\vee$.

At the wall, $V$ is stable with projectively hyperholomorphic connection by IX.50, §2: the normalized mixed tensor carries the positive triples into one another and their perpendiculars into perpendiculars, so the trace-free Hermite–Einstein curvature attains the rotation equality. This argument works for nearby invariant matched rays too. One can use directly the primitive curvature comparison of [IX.52, §1](../proofs/ix-seed-transport.md) or [Buskin, Theorem 5.2 and Remark 5.5](https://arxiv.org/abs/1510.02852). The determinant curvature is harmonic and splits between the factors. Restricting to either surface gives a polystable bundle, since trace-free curvature restricts to an anti-self-dual form. The closure of the projective holonomy on the simply connected product is connected and must be $\mathrm{PU}(2)$: a proper connected closed subgroup is contained in a torus, which would give parallel lines in $V$, contradicting stability. The irreducible adjoint representation therefore gives stability of $R$ by the Hermite–Einstein correspondence. The same argument gives stability of $R_x$ or $R_y$ whenever the corresponding restriction of $V$ is stable.

### Adjunction and the fixed points

Here is an independent way to keep track of the shifts and signs in [the adjoint calculation](../proofs/ix-kummer-adjoint.md). Write $l:B\to\widehat A$ for the degree-two isogeny of abelian surfaces, $P=(1,l)^*\mathcal P_A$, and $p_A,q_A$ for blowdown and quotient of the blowup at $A[2]$, likewise on $B$. For the transform with kernel $V$ the factorization, from input to output, is
$$
 Rp_{A*}q_A^*,\quad \Phi_{\mathcal P_A},\quad l^*,\quad (q_{B*}Lp_B^*(-))^{\langle-1\rangle}.
$$
The inner categories carry inversion equivariance; projection formula and base change give precisely simultaneous invariants on the product. The two outside functors are equivalences by [Krug–Ploog–Sosna, Theorem 3.1](https://arxiv.org/abs/1701.01331) (order and fixed codimension two, just the sign on the normal space). The normalized Poincaré equivalence is equivariant by simultaneous inversion: the ordinary adjunction isomorphisms are equivariant, and forgetting equivariance is conservative. For inversion and translation formulas see [Schnell, §§1–3](https://arxiv.org/abs/1905.13287) and [Bhatt, §6.3](https://www.math.ias.edu/~bhatt/teaching/mat731f17/lectures.pdf#page=43). The étale step has $l_*l^*=1\oplus(-\otimes\mathcal P_{a_*})$, $l^*l_*=1\oplus t_{b_*}^*$, for the nonzero dual and ordinary kernel points. The flat summand has positive inversion sign at zero since both points over zero are fixed. The rigidification therefore conjugates this tensor operation to translation by $a_*$ with its ordinary equivariance. The blowup diagrams commute with these translations. For $V^\vee$ the two extra twists are the inverse determinant lines, invariant under the respective translations; these cancel in adjunction.

Consequently, for either kernel, composing with the right adjoint gives the identity and the corresponding translation, in both orders. This holds at the kernel level: the equivalence adjunctions are kernel maps whose cones vanish on derived restriction at every input point and hence vanish; the étale step is the direct-sum computation just made. In particular $\dim\operatorname{End}V_x=1+\mathbf1_{\tau_Xx=x}$ and analogously on $Y$, by applying adjunction to skyscrapers. The eight fixed points on each side solve $2z=a_*$ or $2z=b_*$ modulo sign, away from the nodes; the derivative is $-I$. At such an $x$ the two sheets of $V_x$ are interchanged by the lift of $\tau_X$. This lift comes from the rigidified translation isomorphism for $P$; it squares to one. The trace-zero involution on $V_x$ will be denoted $S_x$. Its two eigenlines have classes $\beta_Y\pm t$ with $t^2=-2$, $t\in K_{Y,\mathbf Q}$. Indeed the label of the flat line on the second torus is a two-torsion point outside the image of two-torsion under the dual isogeny (both preimages are of order four). Its character is odd on the radical. The eigenline formula follows by evaluating the pulled-back line at the ramification divisors, with a simple zero where odd functions are required, as in IX.50, §3. Thus the two eigenlines are exchanged by $\tau_Y$; equivalently $\tau_Y$ acts by $-1$ on $S_x$. The action on $R_x$ induced by $\tau_X$ fixes the diagonal $\mathcal O S_x$ and negates both off-diagonals, which are lines of square $-8$. The same descriptions hold with $X,Y$ exchanged. They use the actions on endomorphisms, so no choice of a simultaneous commuting lift to $V$ is needed.

The right adjoint contributes a shift $[2]$. Derived restriction along the diagonal of the convolution, followed by $[-2]$, computes $Rp_{X*}\mathcal End V$. The diagonal summand gives the three sheaves $\mathcal O,\Omega_X^1,\Omega_X^2$ in reverse order in degrees $0,1,2$ by the Koszul resolution and the symplectic trivialization; the graph summand gives $\mathcal O_{Z_X}$ in degree two by transversality, $Z_X=\operatorname{Fix}\tau_X$. The two scalar direct images split off by trace: in degree two a split copy of $\mathcal O$ projects isomorphically to the free quotient, since a torsion sheaf has no nonzero map to $\mathcal O$. Hence
$$
 R^0p_{X*}R=0,\qquad R^1p_{X*}R\simeq T_X,\qquad R^2p_{X*}R\simeq\mathcal O_{Z_X}.      \tag{3}
$$
Here and below an identification of a skyscraper with $\mathbf C$ can involve a choice of generator. Ordinary fibre cohomology at a fixed point should **not** be read off just from the ranks of (3).

### The Kodaira–Spencer entries, including their normalization

The traceless Atiyah class of $V$ in the $X$ direction induces $T_X\to R^1p_{X*}R$. It is the Kodaira–Spencer map on restrictions by the transition-function definition. Fix nonzero holomorphic forms $\sigma_X,\sigma_Y$ and write
$$
 M^\dagger\sigma_Y=\mu_X\sigma_X,\qquad M\sigma_X=\mu_Y\sigma_Y,\qquad \mu_X\mu_Y=2.
$$
Use algebraic Serre traces $\int_i$ throughout the coherent pairings, and Atiyah classes giving $\operatorname{ch}=\operatorname{tr}\exp(\operatorname{At})$ in Hodge cohomology. This is the same correspondence convention as the cycle class followed by pushforward: the Tate factors of the Chern character and integration cancel. For the two Kodaira–Spencer classes $A_i$ at $x$ in directions $v_i$ with $\sigma_X(v_1,v_2)=1$,
$$
 \int_Y\sigma_Y\operatorname{tr}(A_1 A_2)=\pm\mu_X.                   \tag{4}
$$
In fact take the $H^0(\Omega_X^2)\otimes H^2(\mathcal O_Y)$ entry of $\tfrac12\operatorname{tr}(\operatorname{At}^0 V)^2$, then contract with the two directions and integrate against $\sigma_Y$. The two terms from antisymmetrizing give the same trace by graded cyclicity, cancelling the $1/2$; the mixed entry is $-M$. The sign depends only on the order of the form and cochain factors, not on $x$. Formula (4) holds also at a split fibre. In particular the map is nonzero; as $T_X$ is stable by irreducible Ricci-flat K3 holonomy, (3) makes it an isomorphism. This also checks the two one-dimensional groups $\operatorname{Ext}^1(R,p_i^*\Omega_i^1)$ and their specified generators. In $\operatorname{Ext}^1(V,V\otimes p_i^*\Omega_i^1)$ these are the **traceless** classes, not the scalar summands.

The $\tau_Y$ action on $R^1p_{X*}R$ is positive by naturality of that isomorphism. On $R^2p_{X*}R$ it is negative: top-degree base change and Serre duality identify the fibre action with the dual action on $\mathbf C S_x$, and $\tau_Y$ is symplectic. Thus with $K=Rp_{X*}R$ the *minus part* is
$$
 K^-\simeq\mathcal O_{Z_X}[-2].                                  \tag{5}
$$
The choice of linearization on $R$ here is conjugation, not that action multiplied by a sign.

## 2. The original $V$ graph and higher towers

These checks distinguish the new construction from the rank-two mechanisms. For the original $V$, use $v'(F)=e^{-\beta_X}v(F)=(a,x,-u)$, with $F$ stable at the slope of $\beta_X$ and $x\in K_{X,\mathbf Q}$, similarly $G$. At a generic invariant matched pair the rational divisor perpendiculars are exactly the two anti-spaces. The charges are integers by $\beta_i^2=-2$ and orthogonality to $x,y$; stability gives $x^2+2au\ge-2$. In rank one each of the sixteen exceptional coefficients of $x$ is a nonzero odd multiple of $1/4$ (intersect the integral class with the curves), so $x^2\le-2$. Thus $u\ge0$. The summands of split restrictions have charge zero by the eigenline calculation.

If $u=0$, the fibre Euler characteristic against $V_y$ is zero and the two Hom jumps are isolated. For rank two this follows directly from adjunction: nonisomorphic parameter orbits have zero Hom between the restrictions, so a given rank-two summand occurs in at most one orbit. In rank one use just the eight split parameters, in higher rank there is no jump. The perfect transform in degrees $[0,2]$ with finite-support cohomology has no degree zero or one: locally its first differential is injective and the cokernel has depth at least one, hence no finite-length subsheaf. This gives zero first Ext even after tensoring on the other side. For $u>0$ the two fibre Hom groups vanish everywhere. The degree-one direct image $A_F$ for $V^\vee\otimes p_X^*F$ is locally free, and GRR gives
$$
 e^{\beta_Y}v(Rp_{Y*}(V^\vee\otimes p_X^*F))=-2u-Mx+a o_Y,
 \qquad v'(A_F^\vee)=(2u,-Mx,-a).
$$
The dual is polystable by the projected-connection argument in §5 below, with the additional harmonic scalar on $Y$ subtracted locally and restored, as in [the joined construction, §3](../proofs/ix-kummer-joined.md). The first Ext is $\operatorname{Hom}(A_F^\vee,G)$. For $x\ne0$, adjunction gives $\dim\operatorname{End} A_F=1$ since $F$ and $\tau_X^*F$ are distinct stable bundles of the same slope. Thus $G$ is then the entire transform, with zero deviation. In reverse one can use the barred dual $F^\vee(2\beta_X)$ and its analogue on $Y$; the rank-two identity for $V$ reverses the arrow.

For completeness, at the generic invariant wall the positive-charge transforms give precisely the three-vertex rule of [the Dirac calculation](../proofs/ix-dirac-fusion.md). Stable summands cannot have zero charge by the preceding zero-link argument applied on the other side. Each transform's rank and charge send the weights $a+\sqrt2 u$ to $\sqrt2$ times the input weight in sum, with multiplicities the same first Ext in either computation. Iterating, the squared multiplicities at a vertex sum to at most two, and equality allows no nonreturning two-step walk. Thus a degree-two vertex has two leaves, and a pair of degree-one vertices is impossible by the weight equation. The middle is the full transform of a leaf. This argument does not apply to (2), whose two corner coefficients on the axes are nonzero.

### Why arbitrary towers of just the allowed twists of $V$ do not help

For this assertion the needed cohomology input is [the adjoint twist calculation, §§1–2, (1)](../proofs/ix-kummer-adjoint.md): $H^j(R\otimes(L\boxtimes N))=0$ for $j=0,1,3,4$ and $c_1(L)\in K_X,c_1(N)\in K_Y$. Here are checks on the scope of that input. With one trivial twist use (3) and stability of $T_X\otimes L$ or its counterpart. With both nontrivial the evaluation inclusion upstairs, tensored as in (3) of that calculation, has middle term $(p^*P^2\oplus\mathcal O)(J_A\boxtimes J_B)$. Along each ramification divisor both projections to the quotient line are isomorphisms on restriction; the local cokernels at crossings are $\mathcal O/(zw)$ and $\mathcal O/(z)\oplus\mathcal O/(w)$ for the two signs. A side with $H^0(J)\ne0$ requires trivial flat part and exponents $0,2$ on each radical pair by parity and antisymmetry. The zero exponents include a radical representative with a full positive row or column. Thus the identity term supplies all sections of the quotient (at most one dimension, and none if just one side has a section).

For the degree-one test with neither side special, pushing to the tori leaves only the product of the two fat-point ideals: higher images are punctual on one side and have no sections on the other. Poincaré-square inversion gives the boundary of sections of the union of the two fat loci. At a centre of multiplicity $j$ a nonzero restriction is a socle jet (the second Tor of the reduced isogeny fibre with $\mathcal O/\mathfrak m^j$). Its restriction test on the exceptional divisor is the obstruction to lifting one order, multiplication by $s\eta_1+t\eta_2$ in degree $j$, with independent $\eta_i$ because the label map is étale. Restriction away from finitely many points on the opposite torus is injective on $H^1(\mathcal O)$, so this detects every nonzero restriction. With only one special side, blowing it down and pulling the isogeny-fibre Koszul resolution back to the other blowup gives the tautological syzygy $\mathcal O(-1)\subset\mathcal O^2$ on each exceptional curve before the remaining twist. This detects the Poincaré-square contribution; the identity contribution is zero on those tests and injects on a zero-exponent curve of the special side. With two special sides, the possible polar terms are length one at the eight positive representatives on each side. Each single boundary is nonzero by the same Koszul calculation (exponent two gives $\mathcal O(-3)$), and is supported on the corresponding coordinate of the isogeny fibre. The two spans have zero intersection: the squared lift of first-radical translation permutes the first coordinate lines in pairs, fixing each second-side polar line pointwise, since its two-torsion label descends through the first radical as a two-torsion line. No fixed vector is supported on just the positive representatives of the first pairs. This checks the injectivity step including the odd-parity case; the identity term is detected on opposite zero-exponent curves. Taking the simultaneous invariant summand and using Serre duality gives the stated input. No vanishing for arbitrary stable surface factors follows from this line calculation.

Let $\mathcal L$ be the extension closure of these exterior lines. Duals and tensor products stay in $\mathcal L$ by filtrations. Applying the input successively to $A^\vee\otimes B$ gives
$$
 \operatorname{Ext}^j(A,B)\xrightarrow{\sim}\operatorname{Ext}^j(V\otimes A,V\otimes B),\quad
 A,B\in\mathcal L,\quad j=0,1,3,4,
$$
by trace splitting. The degree-one **isomorphism of actual extension groups** inductively identifies every such tower with $V\otimes A$, without assuming its graded pieces split. No degree-two isomorphism is used. If $V\otimes A$ is semistable for some product $h'+k'$, then $A$ is semistable there, by tensoring a destabilizing subsheaf. Its mixed map has zero period action, and $(B(A)h',k')\ge0$: apply the Hermite–Einstein/defect comparison of IX.52, §1 to stable slope factors and sum with one common real period phase. The period terms sum to zero. The centering difference for each factor of rank $r_i$ and reduced first differences $a_i,b_i$ contributes $-r_i(a_i,h')(b_i,k')\ge0$ by $k'^2(a_i,h')+h'^2(b_i,k')=0$. Under **one-sided** semistability at a separating $h'$, the same nonnegativity holds for every ample $k'$ by splitting at equal first slope as in IX.52: the first classes then agree after reduction, so there are no centering differences, and strict pieces are stable for $h'+t k'$ with $t\gg1$.

But $B(V\otimes A)=\operatorname{rk}(A)M+2B(A)$ and $(Mh')^2=2(h'^2-(h'_{K_X})^2)>2h'^2$ off the invariant wall. The positive component is fixed by pairing with $k=Mh$. Reverse Schwarz is therefore strict relative to the period bound for the tensor product. This excludes the one-sided sharp test there, and excludes a full matching stable tower (perturb a putative matching stable pair to a separating one by openness, IX.52, §3). This says nothing about towers with other vertices. In particular $R$ is not a line twist of the original moving factor.

## 3. An isolated-point trace pairing for the adjoint

This section gives the local calculation behind (1). Let $F$ be any bundle on $X$. On $H^2(X\times Y,R\otimes p_X^*F)^-$ the minus sign means pullback by $\tau_Y$ with its conjugation action. By (5) this space is the direct sum over $Z_X$ of copies of $F_x$ up to scalar lines. A specific coordinate is
$$
 b_x(u)=\int_Y\sigma_Y\operatorname{tr}(S_x u|_{x\times Y})\in F_x.
$$
It is an isomorphism in sum by derived base change in top degree and the nonzero pairing of $S_x$ with $H^2(R_x)$. For the Serre pairing on the product, using $\sigma_X\sigma_Y$ and trace, one has
$$
 \langle u,u'\rangle=\frac{\pm1}{4\mu_X}\sum_{x\in Z_X} b_x(u)b_x(u'),\qquad
 u'\in H^2(R\otimes p_X^*F^\vee)^-.                                 \tag{6}
$$
The sign is uniform, and the contractions on the right are the ordinary $F_x,F_x^\vee$ pairings. A computation with only the reduced skyscrapers and their underived product would not give (6).

**Proof.** Trace followed by relative Serre duality with $\sigma_Y$ gives a perfect pairing $K^-\otimes^L K^-\to\mathcal O_X[-2]$; the two characters are orthogonal because the involution preserves the form. At a fixed point take parameters $s,t$ with $ds\wedge dt=\sigma_X$ at the point. Use the minimal Koszul model in degrees $0,1,2$ with basis $e_0; f_1,f_2; z$ and
$$
 D e_0=s f_1+t f_2,\qquad D f_1=-t z,\qquad D f_2=s z.
$$
Scale the model so $e_0$ in the derived fibre is $S_x$. The two $f_i$ in that fibre are the obstructions to extending $S_x$ along the two coordinate directions, by taking the connecting map over dual numbers. Differentiating $g S g^{-1}$ in transition frames gives these obstructions as $[A_i,S_x]$ up to the common sign. They lie in the minus part since $S_x$ is negative and the class of the family is positive for $\tau_Y$. The $A_i$ are off-diagonal for $S_x$: $\tau_X$ has derivative $-I$ at $x$ and acts on $V_x$ by $S_x$. Thus $A_i S_x=-S_x A_i$, $S_x^2=I$, and the value of the fibre pairing on $f_1,f_2$ is
$$
 -4\int_Y\sigma_Y\operatorname{tr}(A_1 A_2)=\pm4\mu_X.
$$
The value $C$ on $e_0,z$ equals this up to the universal Koszul sign, by applying compatibility with $D$ to $e_0,f_2$ and comparing the coefficient of $s$ modulo $\mathfrak m^2$. This is a chain calculation: on an affine neighborhood the derived pairing can be represented by a chain map from the free tensor complex. Its value in the minimal fibre is independent of chain homotopies. In particular $C$ is the same at every point in these coordinates; changing $S_x$ to $-S_x$ does not change it.

For clarity on the last duality factor, the adjoint map to $R\mathcal Hom(K^-,\mathcal O_X[-2])$ sends the degree-two class $z$ to $\pm C e_0^\vee$ in $\mathcal Ext^2(\mathcal O_x,\mathcal O_X)$. The Koszul dual generator evaluates against $1\in\mathcal O_x$ with value $\pm1$ for the trace with $\sigma_X$: the two-parameter residue of $ds\wedge dt/(st)$ is one, equivalently two successive one-parameter residues. This computes the global Serre pairing on these point summands, with no cross terms since their supports are disjoint. Hence the pairing in the coefficient of $z$ has factor $\pm C$, while $b_x(z)=C$. Passing to the $b_x$ coordinates divides by $C^2$. Tensor with the locally free $F$ and its dual to obtain (6). This uses only the Koszul form of Serre duality for a regular point of a surface.

## 4. Proof of the two-sided charge law

Let $F,G$ satisfy the hypotheses of (1), and $H=R\otimes(F\boxtimes G)$. All the connections here are genuinely hyperholomorphic: a slope-zero stable surface bundle has primitive $(1,1)$ curvature, hence anti-self-dual, and $R$ has the rotation-invariant connection of §1. Stability and the nonzero first classes imply $H^0(F)=H^2(F)=H^0(G)=H^2(G)=0$. In ordinary triples $v(F)=(a,x,-u)$, $v(G)=(b,y,-v)$ one has $d=u-a$, $e=v-b$. These are **not** the $\beta$-normalized triples for the original $V$.

Take $f\in H^1(H)$, $g\in H^1(H^\vee)$. Cup and contract the $R$ factors by trace and the $F$ factors by duality, integrating along $X$ with $\sigma_X$. This gives $c_X(f,g)I_G$, by simplicity. Define $c_Y(f,g)I_F$ analogously. Mixed pairings across $G,\tau_Y^*G$ after the first integration, or across $F,\tau_X^*F$ after the second, vanish: these are maps between distinct stable bundles of equal slope, since their first classes are opposite and nonzero.

**Nondegeneracy needed here.** For each nonzero $f$ some $g$ has at least one of $c_X,c_Y$ nonzero. Here is a direct proof to specify the hyperkähler input. Let $L$ be wedge by the parallel antiholomorphic symplectic form of the product triple, a sum of nonzero multiples of the conjugate factor forms. It preserves harmonic $H$-valued forms. Indeed put $D=\bar\partial_H$, $D'=J^{-1}\nabla^{1,0}J$ for a perpendicular parallel complex structure $J$ acting on form indices. Rotation-invariance gives $DD'+D'D=0$: the square of the derivative on rotated antiholomorphic vectors $v+\zeta Jv$ is zero, using the torsion-free parallel action on the form slots. In a unitary symplectic frame parallel at the point, $D=\sum e_i\nabla_{\bar i}$, $D'=\sum S_{ij} e_i\nabla_j$ for the real skew orthogonal matrix $S$ of $J$ and exterior multiplications $e_i$. Commuting $\Lambda=L^*$, a constant multiple of $\frac12\sum S_{ij}e_j^*e_i^*$, through $D$ gives a signed constant times $(D')^*$, and it commutes with $D^*$. Taking the adjoint anticommutator gives $[\Lambda,\Delta_D]=0$, hence also $[L,\Delta_D]=0$. Compare [Meazzini–Onorati, §3](https://arxiv.org/abs/2204.04075) and [the joined tangent audit, §5.1](ix-joined-tangent-ref.md); this computation uses the bundle connection, not multiplication in an endomorphism algebra. Wedge by the symplectic form is pointwise injective from degree one to three in complex dimension four. Thus $Lf$ pairs nontrivially with some $g$ by Serre duality. Expanding the two summands of $L$, this pairing is a linear combination of $b c_X$ and $a c_Y$, proving the assertion. The same reasoning applies interchanging $H,H^\vee$.

At $x\in Z_X$ put
$$
 U_x(f)=\operatorname{tr}(S_x f|_{x\times Y})\in F_x\otimes H^1(G),\qquad
 U_x(g)\in F_x^\vee\otimes H^1(G^\vee).
$$
Pairing their cohomology slots using $\sigma_Y$ gives
$$
 \langle U_x(f),U_x(g)\rangle_Y=c_Y(f,g) I_{F_x}.                 \tag{7}
$$
Indeed the positive projection for the **parameter** involution $\tau_X$ on $R_x$ is $T\mapsto S_x\operatorname{tr}(S_xT)/2$. Pair the projected $f|_x$ with $g|_x$. The translated term is zero by the vanishing of the mixed map between $F$ and $\tau_X^*F$; the unprojected term is $c_Y I/2$. The projection formula just displayed cancels the $1/2$. Interchanging $X,Y$ gives the other equality. These arguments are equalities of restricted cup products, not claims of fibrewise WIT at a jumping parameter.

For $\eta\in H^1(G^\vee)$ and $\eta'\in H^1(G)$ form
$$
 u=(1-\tau_Y^*)(f\cup\eta)\in H^2(R\otimes p_X^*F)^-,\qquad
 u'=(1-\tau_Y^*)(g\cup\eta')\in H^2(R\otimes p_X^*F^\vee)^-,
$$
contracting $G$ with $G^\vee$ first. Pairing by integration over $X$ first gives $\pm 2c_X\langle\eta,\eta'\rangle_Y$: the two equal terms add, the crossed terms vanish between $G,\tau_Y^*G$. On the other hand $b_x(u)=2\langle U_x(f),\eta\rangle_Y$ since $S_x$ is negative for $\tau_Y$, and similarly for $u'$. By (6) we have an equality of pairings, with one uniform sign,
$$
 2 c_X\langle\eta,\eta'\rangle_Y
 =\frac{\pm1}{\mu_X}\sum_{x\in Z_X}
 \langle U_x(f),\eta\rangle_Y\,\langle U_x(g),\eta'\rangle_Y.          \tag{8}
$$
Take the trace relative to the nondegenerate Serre pairing of $H^1(G^\vee)$ with $H^1(G)$. Each summand on the right has trace $\pm a c_Y$ by (7): in dual bases it is the trace of the product in the opposite order. Again the sign is the same at all eight points. Exchanging the surfaces now yields
$$
 2 e |c_X|=\frac{8a}{|\mu_X|}|c_Y|,\qquad
 2 d |c_Y|=\frac{8b}{|\mu_Y|}|c_X|.                               \tag{9}
$$
Choose $g$ as in the nondegeneracy argument for a nonzero $f$. Equations (9) force **both** scalars nonzero. Multiplication gives $de=8ab$. The same argument from the dual side makes each scalar pairing nondegenerate, in particular the two arrow spaces have equal dimension. At any fixed $x$, (7) with dual bases for the $c_Y$ pairing gives an injection $H^1(H)\otimes F_x^\vee\hookrightarrow H^1(G)$, by applying each dual map to a putative relation. The exchanged formula gives $H^1(H)\otimes G_y^\vee\hookrightarrow H^1(F)$. These prove (1).

For example two rank-two factors would require $(d,e)$ among $(2,16),(4,8),(8,4),(16,2)$. Raising the second Chern classes arbitrarily with fixed ranks cannot create mixed arrows. A line of square $-4$ has $d=0$ and forces all opposite stable partners of anti-invariant determinant to have **zero** determinant class. In contrast, the original $V$ excludes both transverse deviations at every charge by a different mechanism. The full vanishing for two lines against $R$ in §2 is stronger than the charge equation alone.

## 5. An actual adjoint arrow with prescribed root deviation

Let $g\in K_X$ have $g^2=-4$, and use $L_t=\mathcal O_X(t)$, $Q_t=\mathcal O_Y(t)$ for integral divisor classes on their respective surfaces. Consider
$$
 A=R^1p_{Y*}(R\otimes p_X^* L_{-g}),\qquad D=A^\vee.
$$
There are no other direct images. At a stable restriction of $V$ the adjoint restriction is stable of rank three; at the other eight parameters it is a sum of $\mathcal O$ and two lines of square $-8$. No summand can give a Hom in either direction with $L_{\pm g}$, by equal slope and the distinct classes. Thus the two outside fibre groups vanish. More generally for $v(F)=(a,x,-u)$, $x\in K_X$, whenever both outside groups vanish, (2) and GRR give
$$
 v((R^1p_{Y*}(R\otimes p_X^*F))^\vee)=(5a+3u,0,-35a-5u).
$$
In particular $v(D)=(8,0,-40)$.

For clarity on polystability, the connection on the twisting line is anti-self-dual, and the connection of $R$ is hyperholomorphic. The coupled spin Dirac operator along $X$ has zero positive kernel, and its negative kernel is the harmonic $(0,1)$ space by the Kähler spin formula with a parallel trivialization of the canonical square root. Its dimension is constant by the preceding vanishings and Riemann–Roch. Use the projected unitary connection on this smooth kernel bundle, differentiating in $Y$ and projecting orthogonally. It induces the direct-image Dolbeault operator: differentiating a fibrewise closed representative in a parameter antiholomorphic direction is closed modulo the vertical differential, by integrability; exact changes project to zero. The same spin operator and projection work for all simultaneous rotations, the spinor identifications along $X$ being independent of the parameter $y$. Thus the projected curvature is of type $(1,1)$ for all rotations, hence anti-self-dual on $Y$. This proves polystability, including for $D$. This is the no-scalar case of [the joined calculation, §3](../proofs/ix-kummer-joined.md); for the Kähler spin identity see [Jardim–Leão, §2](https://arxiv.org/abs/0706.0878). In the original $V$ transform the harmonic scalars on $X$ cancel up to the primitive deviation; on $Y$ subtract the residual scalar connection locally for the rotation argument, then restore it. Projection commutes with that scalar addition.

Every stable summand $G$ of $D$ has $c_1(G)\in K_Y$. Indeed the same holomorphic direct image is polystable for all sufficiently nearby invariant matched rays by the same proof, since $V$ stays stable, the matched triples are preserved and $g$ stays primitive of type $(1,1)$ in the metric sense. The summand and its complement must both have slope zero for every such $k'$, which range over an open set of the invariant divisor space. Hence the determinant is anti-invariant. In fact $c_1(G)=0$: the nonzero projection $D\to G$ is an actual class
$$
 \operatorname{Ext}^1(R,L_{-g}\boxtimes G)=\operatorname{Hom}(D,G)              \tag{10}
$$
by Leray, so apply (1) with $d=0$. There is also a short independent check: at each $\tau_Y$-fixed parameter, the positive part of $A_y$ is $H^1(L_{-g})=0$ by the diagonal/off-diagonal description. Thus the involution acts by a scalar on that fibre. Distinct stable summands of types $G$ and $\tau_Y^*G$ interchanged under the action would give an exchanged pair of nonzero disjoint subspaces there, impossible. This proves the same invariant determinant conclusion independently of the point-pairing formula.

No summand is trivial: $H^0(A)=H^1(R\otimes p_X^*L_{-g})=H^0(T_X\otimes L_{-g})=0$ by (3) and stability. A rank-one summand would be trivial since $\operatorname{Pic}^0(Y)=0$. Choose **one** stable summand $G$ with rank $b\ne3$, possible since the total rank is eight. Thus $2\le b\le8$, $c_1(G)=0$. All projections and the extension classes here are algebraic by projectivity and GAGA. Independently fix $C=R_x$ on $Y$ for a nonfixed $x\in X$. It is stable of triple $(3,0,-5)$ by §1 and is not isomorphic to $G$. The arrow (10) is not the tangent-bundle or a zero-deviation arrow on the first side; it is available for **every** integral square-$-4$ direction, and symmetrically on the second side.

## 6. One adjoint, integral completion, and an algebraic extension

Recall the orthogonal frames of [the joined construction, §1](../proofs/ix-kummer-joined.md): $x_i^2=-2$, $y_i^2=-4$, $\Phi x_i=y_i$, and $\Phi=M-\frac12\sum_i x_i\otimes y_i$. The $x_i$ are quarter character sums on the first exceptional curves, odd on its radical; $\beta_X\pm x_i$ are line classes. The $y_i$ are signed differences on the eight distinct radical pairs on $Y$. Write $y_*=\sum_i y_i$. Use the following two, now **integral**, bases over $\mathbf Q$ of the anti-spaces:
$$
 p_1=2x_1,\quad p_i=x_i-x_1\ (2\le i\le8),\qquad
 q_1=y_*/2,\quad q_i=y_i\ (2\le i\le8).
$$
Indeed $2x_1$ and the differences are differences of line classes, and $y_*/2$ is the full exceptional half minus a subset of curves. Direct expansion gives
$$
 \sum_i p_i\otimes q_i=\sum_i x_i\otimes y_i.                      \tag{11}
$$
Here $p_1^2=q_1^2=-8$ and the other squares are $-4$. Set
$$
 g=-p_2,\qquad D_0=-3p_3,\qquad r=D_0-g=p_2-3p_3.
$$
Use $G$ from §5 for this choice of $g$. Letters $+$ and $-$ below denote quotient and subbundle vertices, respectively, not dualization of the second surface factor. Define
$$
 \begin{array}{c|l}
 T^+ & R\otimes p_X^* L_{D_0}\\
 T^- & L_{-D_0}\boxtimes C\\
 P^\pm & L_{\mp r}\boxtimes G\\
 N_{i,J}^\pm & L_{\mp p_i}\boxtimes J\quad (J=G,C)\\
 S_i^\pm & L_{\pm p_i}\boxtimes Q_{\pm q_i}\quad(1\le i\le8).
 \end{array}                                                     \tag{12}
$$
Every entry is a stable bundle of slope zero at $h+k$. For products this follows from the irreducible product holonomy representation of the separate Hermite–Einstein connections, and for the twist from §1. They are pairwise nonisomorphic: distinguish the two nonline rows by rank, compare the first classes in each row using independence of the $p_i$, and distinguish the sole moving block by its nonzero period action.

Take a **single** extension of the sum of the plus vertices by the sum of the minus vertices. Put nonzero entries on the following arrows and no others:
$$
 \begin{array}{ll}
 T^+\to P^-, & P^+\to P^-,\\
 P^+\to N_{i,G}^-, & N_{i,C}^+\to T^-,\\
 N_{i,J}^+\to N_{i,J}^-, & S_i^+\to N_{i,J}^-,\quad N_{i,J}^+\to S_i^- .
 \end{array}                                                     \tag{13}
$$
The first is (10) twisted by $L_{D_0}$. For the $X$-only arrows the nonzero line differences are $2r,r+p_i,-D_0+p_i,2p_i$, each of square at most $-8$. For example in the orthogonal $x_i$ coordinates the coefficient of $x_3$ in $r+p_i$ is $-3$ or $-2$, and in $-D_0+p_i$ it is at least three. Thus both outside cohomologies vanish by the wall degree, and $h^1=-2-\tfrac12(\text{difference})^2>0$. For the $Y$-only arrows, $J$ is stable nontrivial with $v(J)=(b_J,0,-v_J)$ and $v_J\ge b_J$ by vanishing of $H^0,H^2$. The Euler characteristic against a line of class $\pm q_i$ is $b_J(1+q_i^2/2)-v_J<0$, in either order. Künneth gives the arrows. This produces an algebraic locally free extension $E$, of rank $70+18b$ before the enlargement below. Since this is one extension no composability or Maurer–Cartan condition on a longer chain is being assumed.

**Chern calculation.** In the Mukai tensor, $T^+$ contributes first class $3D_0$, odd higher entry $-5 D_0\otimes o_Y$, and middle block $-4M$ by (2); the other possible odd higher term from the mixed block is zero since $M D_0=0$. The vertex $T^-$ contributes exactly the opposite first and odd higher entries, with zero middle block. This is why the stable restriction $C$ is used, rather than an arbitrary same-rank bundle. Each $P$ or $N$ pair cancels its first and odd higher entries and has zero middle block. Each $S_i$ pair cancels its first and odd higher entries and contributes $2p_i\otimes q_i$ to the middle. Consequently $c_1(E)=0$, $\kappa_3(E)=0$ (the Todd correction vanishes with $c_1$), and
$$
 B(E)=4M-2\sum_i p_i\otimes q_i=4\Phi.
$$
The determinant is trivial since the product has $\operatorname{Pic}^0=0$. The restrictions of the extension are exact on every fibre, with all entries polystable of the same slope there. Thus both wall fibre semistabilities hold, as does semistability at all positive product combinations of the two wall rays.

## 7. An explicit stable chamber and its precise boundary

Choose $a_0\in K_{X,\mathbf Q}$, $b_0\in K_{Y,\mathbf Q}$ by the independent conditions
$$
 (p_i,a_0)=-w_i,\qquad (q_i,b_0)/2=w_i+13/8,\qquad
 w_2=10,\quad w_i=1\ (i\ne2).
$$
For small $t>0$ use the ample product polarization $H(t)=(h+t a_0)+(k+t b_0)$. Divide the rank-weighted first slope derivative by $3k^2$. Since $c_1(E)=0$ and the two initial degrees vanish, the weight of a vertex with first classes $u,v$ is $(u,a_0)+(v,b_0)/2$. The plus weights of $T,P,N_{i,G},N_{i,C},S_i$ are respectively
$$
 9,\qquad 7b,\qquad b w_i,\qquad 3w_i,\qquad 13/8;
$$
the minus weights are their negatives. Put $\alpha=9/8$, $\epsilon=1/4$. Give (13) the following positive amounts:

| Arrow | Amount |
|---|---:|
| $T^+\to P^-$ | $9$ |
| $P^+\to P^-$ | $7b-9$ |
| $P^+\to N_{i,G}^-$ and $N_{i,C}^+\to T^-$ | $\alpha$ each |
| $S_i^+\to N_{i,G}^-$ and $N_{i,C}^+\to S_i^-$ | $\epsilon$ each |
| $S_i^+\to N_{i,C}^-$ and $N_{i,G}^+\to S_i^-$ | $\alpha+\epsilon$ each |
| $N_{i,J}^+\to N_{i,J}^-$ | $b_J w_i-\alpha-\epsilon$ |

All are strictly positive since $b\ge2$. The net outgoing minus incoming amount equals the specified weight at each vertex: $8\alpha=9$ and $\alpha+2\epsilon=13/8$. The graph is connected.

Here is the stability argument to make clear that these numbers are not a formal quiver ansatz. A saturated equal-wall-slope subsheaf intersects the subbundle and maps to the quotient with equality in both semistability inequalities. Its intersection and the saturation of its image are sums of vertices: a saturated equal-slope subsheaf in a polystable bundle is parallel by the Hermite–Einstein splitting, and these vertices are pairwise nonisomorphic. The image differs from its saturation only in codimension at least two, since any divisorial discrepancy increases its wall degree on saturation. Each selected quotient vertex must have every target selected. Otherwise, pushing out to an unselected target and pulling back to that quotient vertex gives a split extension off codimension two by the given subsheaf. Its splitting extends as a map of bundles by reflexivity, contradicting the nonzero entry. Hence a proper nonempty selection has no outgoing edge and, by connectedness, a positive incoming flow. Its weight is strictly negative. Its first classes are exactly the sum of the selected first classes, so the first derivative indeed tests this subsheaf. There are finitely many selections.

For lower wall slopes, the bound is uniform: determinants of rank-$s$ subsheaves embed in a sum of a fixed positive line $\mathcal O(mH(0))$ by global generation of a twist of $(\Lambda^s E)^\vee$ after clearing denominators. Thus $mH(0)-c_1$ is effective. For $0\le t\le t_0$ with $H(t_0)$ ample, its intersection with $H(t)^3$ is at least $(1-t/t_0)^3$ times its intersection with $H(0)^3$, by positive interpolation. Together with the rational strict wall gap this preserves negativity for all sufficiently small positive $t$. This proves slope stability. It is open in a neighborhood by the same determinant bound (or the usual openness theorem). In particular the polarizations may be chosen separating individually, though they are not matched. The underlying single-extension criterion agrees with [the geometric review, §4](ix-joined-geo-ref.md).

**Unbounded rank without adding a moving copy.** For any number of extra indices choose distinct integers $n_j\ge2$ and add $U_j^\pm=L_{\mp n_jp_1}\boxtimes G$. Use the three arrows $P^+\to U_j^-$, $U_j^+\to P^-$, $U_j^+\to U_j^-$. The first-line differences are $r+n_jp_1$ or $2n_jp_1$, of square at most $-8$. Give the first two arrows a common amount $\delta_j>0$ with $\sum_j\delta_j<1$, the third $b n_j-\delta_j$, and subtract $\sum_j\delta_j$ from $P^+\to P^-$. The new vertices remain pairwise distinct, the graph connected and the balances unchanged. Each pair cancels all first, odd higher and mixed corrections, and adds $2b$ to the rank. Hence the same conclusion holds in unbounded ranks, with the chamber width allowed to depend on the bundle.

**Why this is not a seed.** At any putative one-sided $X$-semistable polarization $h'$, the actual targets $N_{i,G}^-$ and $S_i^-$ force both $(p_i,h')\le0$ and $-(p_i,h')\le0$. Thus $h'\perp K_X$, never separating. On the other axis $S_i^-$ and the quotient $S_i^+$ alone impose a sign, not both signs; no symmetry of this particular graph is assumed. For product semistability at a matching pair $k'=c\Phi h'$, $c>0$, set $z_i=(p_i,h')$ and $Q=((q_i,q_j))$. The same two sets of targets give
$$
 z_i\le0,\qquad z_i-\frac1{4c}(Qz)_i\ge0,
$$
since $k'^2=2c^2 h'^2$ and $(q_i,\Phi h')=-\tfrac12(Qz)_i$ by (11). Their scalar product yields $z^t(I-Q/(4c))z\le0$, impossible unless $z=0$ since $Q$ is negative definite. Then the targets have equal slope with $E$ and strict stability fails. This excludes every matching stable polarization for these examples, not just the displayed perturbation.

The cycle class $B(E)/4$ is algebraic on this special product. The chamber proof uses actual extensions and only the original algebraic Kummer kernel and its adjoint, not a similarity theorem to supply a missing correspondence. It gives neither the separating sharp one-sided premise nor the matching stable premise of [IX.52](../proofs/ix-seed-transport.md). In particular neither the outside-wall bundle nor the charge equation in (1) transports an algebraic operator to the open Picard-one degree-two target.
