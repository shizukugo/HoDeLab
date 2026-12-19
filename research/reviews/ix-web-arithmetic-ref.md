# IX.142a · Arithmetic sheets, stabilizers and high directions

**Verdict.** The type-one sheet, the second sheet at the attachment, the color test, the orbifold normalizer argument and the dyadic K3 glue work. I find no arithmetic defect in the proposed web. Below are shorter proofs of existence and discriminant triviality, an exact description of the sheet groups, and several restrictions on trying to enlarge the construction. The last restrictions concern specific methods, not algebraicity itself. A web with generically finite evaluation is not the incidence pencil of IX.39.

Write $[x,y]=q(x+y)-q(x)-q(y)$, $F=E_\pi$, $A=O_\pi$, $v(\pi)=1$. I use $k$ for a vector's divisibility and $j$ for the congruence depth of its sheet; they go in **opposite** directions. The parameter $c+c^{-1}$ of the six-point configuration will be denoted $\kappa$.

## 1. The field, K3 lattice and reflections

The shift at 1 gives $X^3+2X^2-2X-2$, Eisenstein at 2, and the discriminant $148=4\cdot37$ has no other square divisor. The rational-root test, total reality and nonsquare discriminant give the nonnormal cubic. Direct reduction gives $d=f'(t)(t^2-2)$, $(t^2-2)^{-1}=t^2-2t$, $N(\pi)=2$, and $2=\pi^3(1-3t+t^2)^2$. In particular $\pi$ is totally positive. The trace of $(a+bt+ct^2)/d$ is $a-b+2c$, giving $I_3$ on $1,1+t,2-t^2$; in particular $d$ is totally positive. The Minkowski bound is below 3, and the unique norm-two prime is principal. The signatures of $-1,t,t-2$ are independent, proving narrow class number one and $O_+^*=O^{*2}$. The quaternion entries are units at odd finite places, so those places split; the two positive roots give the Hamilton places and reciprocity gives dyadic splitting.

For the trace polar form $\operatorname{Tr}([\ ,\ ]/d)$ the matrix order is self-dual at every finite place, including 2, by the two hyperbolic pairs and codifferent duality. The quaternion lattice is even of signature $(10,2)$, hence $II_{10,2}$. The scalar gives $2I_3$. In $D_4^*/D_4$ distinct nonzero classes have product $1/2$ modulo one and square $1$ modulo two. Adding the generator of the $A_1$ discriminant to each gives three orthogonal independent classes of square $-1/2$ modulo two. Graph glue with $U\perp D_4\perp A_1$ therefore gives primitive summands in $II_{19,3}$. In the ordinary signs local finiteness of root walls in the positive cone permits a primitive integral class off every wall of this companion.

**Simplification for both sheets and §6.** In fact *every* integral $E$-isometry of $M$ acts trivially on $M^*/M$, not just the individual lifts checked there. The discriminant is generated over $O$ by $e/2$, $e=(0,1)$. Write $g e=(X,b)$. Since $[e,M]=2O$, perfect matrix pairing gives $X\in2R$. Thus $1-b^2\in4O$. If $v(b-1)<3$ then $v(b+1)=v(b-1)$, impossible. Hence $b\equiv1\pmod{2O}$ and $g(e/2)-e/2\in M$. This works in any rationally isometric marked model by conjugation. It does **not** identify the two signs as linear actions on periods. The draft's direct computation is also right: $A'-A\in\pi^3R_2$ implies $[A,A'-A]/2=-\det(A'-A)/2\in2A$.

A nonreal eigenspace in the active five-space is totally isotropic, of dimension at most two, so its projectivization cannot support a surface. A real eigenspace of a finite isometry is nondegenerate; to support such a surface the noncentral isometry must be a reflection up to sign. The reflection line is over $E$ and totally positive. Choose a primitive global generator $w$ by class number one. If $q(w)$ is a nonunit at some prime then the matrix part has a unit entry (otherwise the scalar is a unit and so is the norm). Thus $[w,M]$ contains a local unit, contrary to integrality of $x\mapsto x-[x,w]w/q(w)$. Totally positive units are squares, giving norm one. Conversely the three vectors obtained by multiplying $w$ by the trace-orthonormal basis are perpendicular roots and their commuting reflection product is exactly this reflection, without an integral splitting assumption.

For distinct unit lines meeting in the domain every real conjugate of $[w,w']$ has absolute value strictly below 2, by definiteness on the perpendicular and independence over $E$. Kronecker applied to $X^2-[w,w']X+1$ gives $0,\pm1$, since $E$ has no nontrivial abelian subfield. If either type is positive the product is divisible by $\pi$ and hence zero. Moreover in $M$, if both types are positive, their scalar coordinates are units; orthogonality forces the two matrix parts to have pairing of valuation exactly 3. Thus
\[
                         k(w)+k(w')\le3.                         \tag{A}
\]
In particular a type-one sheet never meets a type-three sheet in this five-space.

The square-two placement at the end of IX.142 is valid. The same proof gives every primitive ample degree $2n$ at rank 15: in the three ordinary hyperbolic planes use $e_1+nf_1,e_2-9nf_2,e_3-9f_3$, and the primitive $(3x,4x)$ coordinate $D_4$ in the two negative $E_8$'s. The first two entries are rationally hyperbolic and the remaining entries are rationally $\langle-2\rangle\perp(-I_4)$, with no perpendicular integral root. This is only a pointwise change by rational isometry.

## 2. Marked orbits and the actual stabilizer

Here is a uniform computation for $0\le k\le3$. For $k<3$ put $j=3-k$ and, **locally** at 2, put
\[
 s=1-\pi^k,\quad m=2/\pi^k-1,\quad T=\operatorname{diag}(1,m),\quad A_0=\pi^kT,\quad w=(A_0,s).
\]
Then $m\equiv1\bmod\pi^j$, $q(w)=1$, and $w$ has type $k$. For any vector $(X,b)$ of this type the matrix ideal is $\pi^k$ and $v(b-1)\ge k$ by $1-b^2=\det X$ (the assertion is vacuous for $k=0$). Determinant-one row and column operations place $\pi^k$ in the first entry. The shear in the draft on the diagonal pair and the scalar, with $u=(s-b)/\pi^k$, adjusts $b$ to $s$; the second diagonal entry remains divisible by $\pi^k$. Clear the two off-diagonal entries. The norm determines the last entry, giving $w$. Type 3 is the orbit of $e$: $X\in2R_2$ and $b\equiv1\bmod2$ as above. If all matrix entries have valuation $>3$, a shear with unit parameter first makes one entry of valuation 3. Place 2 in the first entry, adjust $b$ to 1, clear the off-diagonals, and eliminate the remaining 2 by the opposite shear using the zero second entry. No larger type is possible because $[w,w]=2$.

The reflection $r_{e-w}$, with denominator $q(e-w)=2\pi^k$, gives
\[
 Z=X+bA_0-[A_0,X]T/2,\qquad a=sb+[A_0,X]/2,
\]
so $C=Z+aT=X+bT$, $a-[A_0,C]/2=-b$. In particular the possible $a$ fill $\pi^{-j}A$, and the section $a=0$ is
\[
 H_j=\{Z\in M_2(A):\operatorname{tr}Z\in\pi^j A\}.
\]
This is a **sublattice of the order**, not generally a ring (use $E_{12}E_{21}$). For $k=3$ use the original lattice with $j=0$. Away from 2 all models are the original one. The distinguished vector after transport is $e$.

**Existence without any global choice of $s$.** For $k=1$ the local rotation $r_{e-w}r_e$ has spinor class $2\pi=(\pi^2(1-3t+t^2))^2$. It sends the original lattice to the modified one. Lift to $\operatorname{Spin}(V)(F)$ and use strong approximation with the open condition of sending the lattice to this lattice at 2 and stabilizing the original lattices elsewhere. The spin group is simply connected absolutely almost simple, noncompact at the active real place. The resulting rational rotation preserves the component and pulling back $e$ gives a global type-one vector. In particular the local $(A_0,s)$ need not itself have a global representative with these same entries and signs. For other $k$ the same existence argument works after the spinor correction below in dimension five.

**Uniqueness with a mark.** At odd places the norms of the sum and difference of two unit vectors add to 4; use the unit one, correcting a possible minus by reflection in the target and the determinant by a unit reflection in its perpendicular. That perpendicular is unimodular at odd primes. At two the preceding reduction is integral. Start with a rational Witt identification sending the given vector to $e$, correcting determinant and real component as needed. The local lattice transporters can now be taken in $\mathrm{SO}(e^\perp)=\mathrm{SO}(B)$, not merely in $\mathrm{O}(V)$: correct determinants locally by a reflection in the perpendicular (in the modified model $-\bar Z$ works). For every local unit $u$, conjugation by $\operatorname{diag}(u,1)$ preserves the model because it commutes with $T$; its spinor class is $u$, visibly on the off-diagonal hyperbolic pair. The original model has the same property.

Choose a totally positive generator of the product of primes at which the transporter spinor valuations are odd. It is a reduced norm by the reduced norm theorem, or Hasse–Minkowski for the norm equation since all finite places split and the sign restrictions hold. Conjugation by this quaternion gives the required rational spinor class (on the split matrix space, conjugation by a diagonal matrix has spinor norm its determinant, and the determinant-one factors are spin). It preserves the real component. If needed first change real component by conjugation of negative norm at the active place and positive norms at the other two, then compute the finite corrections. After the rational rotation and the local stabilizer units, the transporter is in the image of Spin. Use strong approximation on $B^1\times B^1$, separately on the two simply connected factors noncompact at the active place. The rational rotation obtained with the prescribed open conditions sends the marked lattice to the model. In the unmarked five-space the identical correction uses the original or conjugated stabilizer's unit spinor classes and the same rational conjugations. These are applications of [Kneser–Platonov, as stated in Rapinchuk, Theorem 2.3](https://archive.birs.ca/files/2013/13w5019/files/Rapinchuk-StrongApproximation.pdf#page=12), not strong approximation for an adjoint group. Hence **each type is a single orbit**, in the component-preserving group. This argument works anew on the other sheet at any meeting.

**Exact sheet group.** In fact the source used in §3 exhausts the effective stabilizer of the marked sheet. Here is a useful way of excluding extra normalizers. For the matrix norm polarization,
\[
 H_j^\#=M_2(A)+\pi^{-j} A I,\qquad
 M_2(A)=\{Z\in H_j^\#: \det Z\in A\}.
\]
Indeed the first equality is duality with the trace congruence. If $Z=Y+uI$ with $Y$ integral and $v(u)<0$, $u^2$ strictly dominates $u\operatorname{tr}Y$ and $\det Y$. Thus preserving the section $H_j$ already preserves the maximal matrix order. At all odd places that is automatic.

Choose the representative fixing $e$ and compose, if needed, with $Z\mapsto-\bar Z$ to have determinant one on $B$. A rational rotation of the norm space is $Z\mapsto gZh^{-1}$ with equal reduced norms: multiply on the left by the inverse of the image of 1 and use conjugation on the trace-zero ternary (or multiply pairs of norm reflections). Since the image of 1 is in $R^1$, $h$ normalizes $R$. In a split matrix algebra the normalizer is the order units times the scalars, by the homothety class of the stable rank-two lattice. Class number one removes the finite scalar ideals simultaneously. Component preservation gives positive norm at the active place, hence the remaining common norm is a totally positive unit and removing its square root puts $g,h$ in $R^1$.

For $T'=gTh^{-1}$ the new first condition is $C'=gCh^{-1}+a(T-T')\in R_2$. Because the possible $a$ fill $\pi^{-j}A$, this **requires** $T'\equiv T\bmod\pi^j$, i.e. $g\equiv h\bmod\pi^j$. It suffices as well: in the pairing condition the first difference uses $g^{-1}Th-T\in\pi^j R_2$, and the second uses $[T,T-T']=\det(T-T')\in\pi^{2j}A$ times $a$. Multiplication by $\pi^k/2$ loses only $j$ steps. The exchange works by the same proof since $-\bar T\equiv T\bmod\pi^j$. For $j=0$ use the original lattice. Thus, modulo the pointwise sign, the normalization is the quotient by congruent pairs and swap, denoted here $D_j$; for $j=2$ this is exactly $D$ of IX.142. In particular no unaccounted generically acting stabilizer is needed on either sheet. For $k=0$ this is a statement about normalization, not an assertion excluding nonorthogonal ambient roots.

## 3. Cone colors, normalizer, attachment and vertex

One can get the signature without relying on a table row. By [Voight, corrected paper, (1)–(2)](https://jvoight.github.io/articles/shimbound-mcom-fixed-errata.pdf#page=3) the compact norm-one quotient has area in $2\pi$ units
\[
 0<\mathcal A=4\cdot148^{3/2}\zeta_E(2)/(2\pi)^6
 \le 148^{3/2}/6144 <1/3.
\]
Here $\zeta_E(2)\le(9/16)\zeta(2)^3$ by the single totally ramified prime above 2. Any noncentral elliptic lift has trace $0,\pm1$ by the abelian-subfield argument, hence projective order 2 or 3. The area forces genus zero and $3e_2+4e_3=13$, giving $(e_2,e_3)=(3,1)$ and $\mathcal A=1/6$.

Strong approximation for $B^1$ gives the stated reductions (over a local ring the special linear group is generated by elementary matrices). Signs disappear through level $\pi^3$. The order-three lift has nonzero trace modulo $\pi$ and hence nontrivial image. Parity and the product relation force exactly two distinct transpositions. Thus $X_1$ has six order-two points, a free $S_3$ orbit, and genus zero. For the remaining involution $Y$, $\det(Y-I)=2$, $\operatorname{tr}(Y-I)=-2$ imply that $(Y-I)/\pi$ reduces to a nonzero nilpotent. Hence $X_2$ is torsion free of genus 5 (orbifold area $48/6=8$). The three nilpotents $E_{12},E_{21},I+E_{12}+E_{21}$ are a basis of the trace-zero binary matrices, permuted transitively, each occurring twice. Their dual characters give (2). Freeness excludes $\kappa^2=1,4$.

For $\kappa=0$ the transformation $z\mapsto-z$ descends on $z^3+z^{-3}$ to negation, exchanging the two transposition values $\pm2$ and fixing the other cone values $0,\infty$. An oriented orbifold automorphism lifts to the normalizer in $\mathrm{PSL}_2(\mathbf R)$. The full preimage of $\Gamma$ in $\mathrm{SL}_2(\mathbf R)$ is $R^1$. Its $O$-span is $R$: locally, by strong approximation it contains in its closed span the elementary matrices and their products, which linearly span the matrix order also in residue characteristic two. Equality at every finite place implies global equality. Thus a lift normalizes the embedded $E$-algebra $B$ and the order (it centralizes the scalar copy of $E$). By Skolem–Noether it is a quaternion up to a real scalar. The order-normalizer and positive-unit argument in §2 reduces it to $R^1$. This contradicts the nontrivial permutation and proves $\kappa\ne0$.

All unit mirrors meeting the type-one sheet are orthogonal, hence are the graphs of norm-one $Z\in R$ with $\operatorname{tr}Z\equiv0\bmod\pi^2$. The formula $X\mapsto-Z\bar X Z$ is the norm reflection. Conversely for a graph exchange the diagonal label in $G$ has square 1, equivalent to trace zero by Cayley–Hamilton, since the ring has characteristic two and the label is invertible. The congruent-pair group contains the exchange in every one of these graphs.

In the inverse coordinates of (1) the new vector is $(Z-bT,b)$ with $b=Z_{11}+\pi(Z_{22}-Z_{11})/2$. For $Z=I+\pi J'$ one has
\[
 Z_{22}-Z_{11}=-\pi^2\det J'-2\pi J'_{11}.
\]
Thus $b\bmod\pi=1+\det J$ for $J=J'\bmod\pi$. The complete table in this sheet is:

| reduction of graph label | type in $M$ |
|---|---:|
| nonidentity transposition mod $\pi$ | 0 |
| two colors or three colors ($J$ invertible) | 0 |
| one color ($J$ nonzero nilpotent) | 1 |
| zero colors ($Z\equiv I\bmod\pi^2$) | **2** |

For a transposition the matrix reduction cannot be scalar. For one color $Z-bT$ vanishes modulo $\pi$ but is nonscalar at the next step. For zero colors write $Z=I+\pi^2W$; the diagonal difference has valuation at least 4, so $Z-bT$ vanishes modulo $\pi^2$. Equality of the type follows from (A), or from $v(\operatorname{tr}T)=2$ and $v(\operatorname{tr}Z)=3$. Pair sums of the nilpotents are invertible and the sum of all three is $I$.

At a general one-color crossing the ordered pair above the same $X_1$-point has a **unique** relative deck element: the $S_3$ stabilizer below and $K$ stabilizers above are trivial. There is just the one graph mirror besides the initial one. There is no hidden generic sheet exchange in the point stabilizer. Indeed a very general point of their disk has just the two-dimensional rational $E$-annihilator, and a stabilizer on the orthogonal ternary is projectively scalar by the spanning disk and countability. An exchange on the normal plane is a signed permutation; composing with a normal sign if needed gives a reflection in $w\pm w'$, whose norm 2 cannot be made a unit by an $E$-square since $v(2)=3$. Thus only the two signs occur. Equivalently one can remove finitely many exceptional stabilizers on the compact disk normalization. In the opposite sheet the orbit theorem puts its first vector back at $e$, and the table forces **one color again**, not identity or a three-color lift. In each normalization the common disk maps nonconstantly to the one-color curve, irreducible because $S_3$ permutes the three nilpotents. These are finite maps of compact curves after common level refinement. The inverse images of both required nonempty Zariski opens therefore intersect. This verifies the simultaneous generality used in §5 without needing an involution exchanging the two branches.

At the vertex the two $X_1$ points of one color are distinct, so a pure $K$ swap cannot stabilize. The simultaneous diagonal $K$ stabilizer has order two. There is no residual permutation: in the coordinates of (3) the pair $[1:\kappa:1]$ has $Z_0=0$, $Z_1=-Z_2$, $Z_1^2=3(\kappa^2-1)$ on the vertex branch, and the three $u$ roots are distinct as in the draft. The nonzero invariant $A$ prevents projective rescaling. Thus there is no exchange mirror and no additional ambient element moving the original sheet (it would give another unit mirror). The simultaneous involution survives the ambient reflection quotient and has the stated $(-1,-1)$ characters on the bidisk. Its lift using two trace-zero matrices is integral, since a sign is invisible modulo $\pi^2$, and acts trivially on the discriminant by §1. These checks apply after changing the distinguished sheet.

## 4. How much freedom is left at degree one on a sheet?

Here degree means $\deg L^2$ on a limb, not $\deg L$. Consider rational limbs on $D_2$ with trivial $L^2$ inertia. **Every degree-one limb not contained in $M_0=0$ is a ruling of (5)**. In particular none reaches a general zero- or three-color attachment. This excludes using the shallower type-two surface as the partner of a different moving degree-one curve on this type-one surface.

For the line-bundle point in this assertion, on $X_2$ set $\eta=dz/(y_0y_1y_2)$. Its divisor is the inverse image of infinity: at a branch point the zero of $dz$ cancels one $y_i$, and at infinity the order is one. Thus $\eta,z\eta,y_i\eta$ are canonical sections. On the product use $\eta\boxtimes\eta$ as the frame for the affine formulas of (3). These products have the $L^2$ linearization (positive exchange on the diagonal). Diagonal $K$ signs cancel. Under rotation choose $y_j\mapsto\omega y_{j-1}$, so $\eta\mapsto\omega\eta$; under inversion use $y_j\mapsto\omega^j y_{-j}/z$, so $\eta\mapsto-z\eta$. Hence $A,D_0$ are invariant sections of $L^2$, and $M_0,C,F$ of its second and third powers respectively. This gives actual sections on the coarse rational limb, not just numerical degrees.

Write $D=D_0$, and use $a=C/M_0$, $b=F/M_0$ as meromorphic degree-one sections with $ab=M_0$. If one has a pole, the other vanishes to order at least two there, so must have a pole somewhere else. Since $M_0$ has degree two these are two distinct simple zeros. In coarse coordinates $[x:y]$ at them we must have $a=\gamma x^2/y$, $b=\beta y^2/x$, $\gamma\beta\ne0$. At $y=0$ all $u_i$ are nonzero and all $v_i$ vanish, and conversely at $x=0$, so $A=\alpha x$, $D=\delta y$. Comparing the three coefficients in (4) gives
\[
 \gamma\delta=h\alpha^2,\quad \beta\alpha=h\delta^2,\quad j_{\rm eq}\alpha\delta=l\gamma\beta,
\]
where $j_{\rm eq}=(\kappa^2+2)/(3\kappa^2)$. This forces $lh^2=j_{\rm eq}$, impossible since their difference is $3/(\kappa^2(\kappa^2-4))$. Thus no poles occur. All four coordinates $A,D,a,b$ are linear and have no simultaneous zero, since the elementary functions of both triples would vanish, impossible projectively in (3). They give a line on the cone. The two exceptional ruling parameters with $A=D$ would have $la=A$ or $lb=D$; at the zero of $A$ all elementary functions of the two triples would again vanish. In particular a general attachment in $M_0=0$ on such a line must be a one- or two-color point, as in §4 of IX.142.

There is **no sweeping family of degree-one, trivial-$L^2$-inertia limbs on $D_3$**. Indeed $X_3\to X_2$ is étale and $D_3\to D_2$ is finite with the same period line by pullback. A sweeping family would project to general rulings. At a general two-color crossing the involutive label $g=I+\pi J$ modulo $\pi^2$ has $\det J=1$ and $J^2=I$ over $\mathbf F_2$. Every lift modulo $\pi^3$ squares to $I+\pi^2 I\ne I$. Thus no graph exchange upstairs can stabilize a lift of a general point there; a nonidentity diagonal square would fix only finitely many points. All branches ramify with index two above the two-color divisor. A ruling transverse there cannot lift with degree one. This addresses the normalization of the type-zero surface, not arbitrary curves moving off a nonorthogonal cusp.

## 5. Changing the compact group at the node

There is also a local obstruction independent of the standard lattice. Suppose two norm bidisks in a common five-space are $v^\perp,w^\perp$ for distinct unit lines meeting in the period domain. Assume one arithmetic compact group contains the full local spin images of the two congruent-pair groups at depths $j,j'$ respectively. This holds for the full global pairs by strong approximation; it is **not** automatic if only a particular curve subgroup is retained. Then
\[
 j+j'\ge3 \quad([v,w]=0),\qquad j+j'\ge6 \quad([v,w]=\pm1).       \tag{B}
\]
For integral unit reflections the displayed possibilities exhaust the products, by the integral trace of their product and Kronecker. The proof also applies inside a larger ambient group when the two pairs act in this same five-space and fix its complement.

Use the spin representation over $F$. Equivalently the even Clifford algebra of the split five-space is $M_4(F)$, and $\mathrm{Cl}^+(v^\perp)=M_2(F)\oplus M_2(F)$ acts by its two diagonal blocks. Normalize the central odd volume $\Omega$ of the five-space by $\Omega^2=1$, possible since its determinant is square. The two block projectors are $(1\pm\Omega v)/2$. A compact preimage in Spin preserves an $A$-lattice on the spin space. For $P_v=(1+\Omega v)/2$, the operator $\pi^jP_v$ preserves that lattice: subtract identity from the one-sided upper and lower elementaries of level $\pi^j$ and multiply by the opposite simultaneous elementary differences to obtain $\pi^j E_{11},\pi^j E_{22}$ on that block alone. Likewise for $P_w$. The Clifford relation gives
\[
 P_vP_wP_v=\frac{2+[v,w]}4 P_v.
\]
Thus $\pi^{j+j'}(2+[v,w])/4$ is an eigenvalue of an integral operator, proving (B). In particular **two depth-one groups cannot coexist at such an attachment**, even after changing parahoric.

There is a useful refinement for $j=2,j'=1$. In the first spin splitting take $\Omega v=\operatorname{diag}(I,-I)$; by orthogonality $\Omega w$ exchanges the blocks by $Z,Z^{-1}$, with $Z$ the determinant-one matrix of the norm label in these coordinates (the standard Clifford matrix is off-diagonal $Z,\operatorname{adj}Z$). Let $\Lambda$ be a common invariant spin lattice and $L_i$ its projections. They are homotheties of $A^2$ by simultaneous $\mathrm{SL}_2(A)$, and $\pi^2L_i$ lie in $\Lambda$ separately. Applying $\pi P_w$ to these pure sublattices gives $Z L_2=L_1$ since $\pi^3/2$ is a unit. Thus the scales agree and $Z\in\mathrm{SL}_2(A)$. Applying $\pi P_w$ to general $(x,y)\in\Lambda$ now gives $x+Zy\equiv0\bmod\pi^2L_1$. Invariance under the simultaneous elementary matrices and surjectivity of the projections force $Z$ scalar modulo $\pi^2$. In the depth-two colors this is **zero or three colors**, both excluded at a general attachment by §4 above when the graph is a global norm-one order label. Consequently lowering one depth does not produce a new general ordinary-node partner in this full-pair setup. This does not classify twisted nodes or proper subgroups of curve monodromy.

## 6. Higher rank by combining copies: a persistent set of axes

In the natural rank-18 and rank-21 models $M_r=R\perp O^r$, $q=\mathrm{nrd}+\sum s_i^2$ ($r=2,3$), attach the rank-15 construction in the first scalar direction. Call a norm-one mirror high if its pairing ideal is divisible by $2O$. At **every** point of either limiting type-one sheet the entire set of high lines is exactly the $r-1$ extra scalar axes. Indeed they are high, and any other high line at the point must be orthogonal to each, since $2s_i$ is divisible by 2 and is $0,\pm1$ by Kronecker. It therefore lies in the original five-space, contradicting (A). The same property holds on sufficiently close smoothed curves inside the five-space by compactness and local finiteness of the unit arrangement. This argument does not need a classification of the possibly additional nonunit mirrors of $M_r$.

Any integral $E$-linear identification between such points carries the complete high set to the complete high set. Thus a tree of copies in these positions or their arithmetic translates can only attach with the same definite $E$-span of extra axes. As in IX.41 §2, use relatively compact lift charts on the limiting curves and one common chart at each neck; by proper discontinuity, a transition possible arbitrarily close to the limit has a subsequence identifying the limiting lifts. It must preserve this span. On a finite cover of a nearby compact period curve the action on the definite lattice is trivial. Projection of the positive-degree extended Hodge line to that constant space vanishes. Hence this operation cannot free rank 18 or 21. Independently, for ordinary nodes and trivial $L^2$ characters on each limb, positivity and integrality allow at most two nonconstant limbs at total $L$-degree one.

This obstruction also holds for explicit K3 glues with the **full** integral $E$-linear group of the enlarged lattice. In the trace basis above the socle of $O/2O$ is the class of $\pi^2$, the binary pair in positions 1 and 3. If the glue code in $(O/2O)^r$ misses the socle subspace except at zero, the original $M_r$ is the largest $O$-submodule of the enlargement (any nonzero submodule of the quotient would contain a socle vector). Thus the enlarged group's $E$-linear isometries preserve $M_r$. For $r=2$ use the weight-four word consisting of the whole first triple and the first position of the second, as in the index-two type of IX.64. For $r=3$ use the affine-function code on eight coordinates giving $E_8\perp A_1$, omitting position 3 of the last triple. Label the first two socle pairs by $000,001$ and $010,100$ in $\mathbf F_2^3$; their union is not an affine plane. These are the only two complete pairs available and a codeword must have weight 4 or 8 if nonzero, proving the claim. The rank-21 statement here is an obstruction in this degree-two primitive placement, not a claim that the limiting polarization is ample.

## 7. A separate parahoric bound: even the single-factor mirror threshold is missed

For this **fixed five-space** $q=\mathrm{nrd}+s^2$, over the discriminant-148 field, varying finite compact stabilizers cannot improve the full-domain intersection test of IX.64/IX.66 to the required value. In fact for the union $H$ of all possible projective reflection hyperplanes of one integral arithmetic group on a neat level,
\[
                  H L^2/L^3 < 3.82 <4<5.                       \tag{C}
\]
This allows non-$O$-stable placements and counts even reflections that may fail a K3 Weyl-lift test. It says nothing against the moving web: it is an intersection with $L^2$, not with all movable curves.

### Local compact groups without a building classification

Every finite completion of this five-space is split. Write the local uniformizer as $p$, residue size $Q$. Up to local coordinates and a common scaling of the polynomial, any compact subgroup of $\mathrm{SO}_5$ stabilizes a lattice of one of the following shapes:
\[
 T_0:xy+zu+s^2,\qquad T_1:xy+pzu+s^2,\qquad T_2:xy+zu+p s^2.     \tag{D}
\]
Here scaling is only for testing primitive reflection lines; record its valuation when labeling global norm square classes. The following proof includes groups that exchange adjacent lattice vertices. Use $\mathrm{PGSp}(W)\simeq\mathrm{SO}_5$ for a symplectic four-space in the primitive exterior square, with action $\wedge^2g/\nu(g)$ and $\nu$ the symplectic multiplier. Indeed the Pfaffian with the negative sign giving $s^2$ is the split five-form on the kernel of symplectic contraction, the kernel on the group is central scalars, and dimensions agree; scalar Hilbert 90 gives surjectivity on field points.

The preimage with unit multiplier is a bounded group $K_0$ (the remaining scalar ambiguity is compact), preserving a lattice $P\subset W$. In the odd multiplier-valuation case select a lift $g$ with valuation 1; then $g^2\in pK_0$, $g$ normalizes $K_0$, and replacing $P$ by $P+gP$ gives $pP\subset gP\subset P$. For alternating elementary divisors of valuations $a\le b$ with $b-a\ge2$, replace $P$ by $P+p^{b-1}P^\#$, decreasing $b$ by two before reordering. This preserves all conditions since $gP^\#=\nu(g)(gP)^\#\subset P^\#$. Iterate. Normalize the common alternating scale, so the final elementary valuations are $(0,0)$ or $(0,1)$.

In case $(0,1)$ the primitive wedge lattice has polynomial $p(xy+zu)+p^2s^2$, giving $T_2$: take the mixed wedges of the two symplectic pairs and $p e_1\wedge f_1-e_2\wedge f_2$ for pairings $1,p$. Without $g$ this suffices. With $g$, let $R_0=pP^\#/pP$ be the radical and $J=gP/pP$, both planes in $P/pP$. The latter is totally isotropic, so meets the radical. If equal, $gP=pP^\#$, whose primitive wedge lattice is $p$ times that of $P$ by the same basis. The normalized action therefore preserves it. Otherwise the intersection is a $K_0$-stable line; enlarge $P$ by $p^{-1}$ times a lift of this line. This gives a unimodular alternating lattice still mapped into itself by $g$, since $gJ=0$ modulo $pP$.

In case $(0,0)$ without $g$ use the primitive wedge lattice, giving $T_0$. With $g$, $gP/pP$ is Lagrangian; choose a symplectic basis with $gP$ spanned by $e_1,e_2,pf_1,pf_2$. Intersect the primitive wedge of $P$ with $p^{-1}$ times the primitive wedge of $gP$; the normalized action exchanges the two. Only the $f_1\wedge f_2$ coordinate is constrained to be divisible by $p$, giving $T_1$. This proves (D).

### Densities and global normalization

For a primitive line generator $w$, integrality requires $[w,T]\subset q(w)O_v$. In $T_0$ this forces a unit. In $T_1$ the only other possibility is valuation 1 with $x,y,s$ divisible by $p$; in $T_2$ it is valuation 1 with all four hyperbolic coordinates divisible by $p$. These follow from the paired coordinates and the norm equation, also at 2. Substituting the divisibilities and dividing the polynomial by $p$ gives respectively $zu+p(xy+s^2)$ and $s^2+p(xy+zu)$. There is at most one global positive square class per tuple of local valuation parities by narrow class number one and the positive-unit square property.

Use the residue-measure formula of IX.66 §1, equivalently IX.65 §2 with dimension five. Factor out $|1/4|_v$ from the square root of the local polynomial determinant; its product is 64. The remaining determinant multipliers for the unit and valuation-one tests are respectively
\[
 T_0:(1,0),\qquad T_1:(Q^{-1},Q^{-3/2}),\qquad T_2:(Q^{-1/2},Q^{-2}).
\]
They multiply the normalized densities of the indicated polynomials at a unit target. At odd $Q$ the resulting sums are bounded by
\[
 1+Q^{-2},\qquad Q^{-1}(1+Q^{-1})+Q^{-3/2}(1-Q^{-1}),\qquad Q^{-1/2}(1-Q^{-2})+2Q^{-2}.
\]
These are the smooth finite-field counts for the unscaled blocks (split quaternary, ternary, binary or scalar as applicable); the first bound dominates both others.

At 2, the density of $xy+zu$ at any fixed integral value is at most $3/2$: conditional on $x,z$ the linear density in $y,u$ is bounded by $2^{\min(vx,vz)}$, with expectation $3/2$. Similarly $xy+\pi zu$ has bound $2$ using $\min(vx,1+vz)$. For $T_1$ at a unit target, even $s$ gives density $1/2$ and odd $s$ at most 2, hence at most $5/4$ overall; the other packet has density $1/2$. For $T_2$ the first packet has density $3/4$ and the second at most $3/2$ (odd $s$ required, division by $\pi$ cancels the probability $1/2$). Both weighted sums are below one.

For $T_0$ and any unit target the smooth nonzero matrix residues give $15/16$. In the singular residue the matrix is divisible by $\pi$ and the scalar has one prescribed residue. Substitute those residues plus $\pi$ times new coordinates and divide by $\pi^2$ if possible, giving factor $1/8$. The linear coefficient of the new scalar has valuation 2, then 1, then 0 at the successive steps: it is $2s_0/\pi^i$ with $s_0$ the accumulated unit lift. With coefficient a unit the reduced scalar polynomial is $u^2+u$ and there are at most $2\cdot10$ solutions in all five residues, all smooth. Failure of a divisibility test only drops a term. Consequently the bound, attained for target 1, is
\[
 \alpha_2\le(15/16)(1+1/8+1/64)+(5/4)/512=2195/2048.
\]

For clarity, this is componentwise. Enlarge to the stabilizer of the selected local lattices (standard at almost all places); the original projective group is contained, using $-r_w$ in odd dimension. All these stabilizers contain every unit spinor class from a hyperbolic pair, by taking a product of two reflections in that pair (its common scale squares out). The rational positive spinor correction and five-space strong approximation of §2 therefore give one oriented class for the lattice genus. The full counted arrangement pulls back unchanged to a common neat level and majorizes the original one. Thus the Tamagawa mean applies to this upper arrangement on the given component, without assuming equality of arbitrary smaller-level averages.

Finally the prefactor after extracting 64 is $32(4\pi_{\rm circ}^2/3)^3/148^2$, where $\pi_{\rm circ}$ denotes the circular constant. From the area above, $\zeta_E(2)=8\pi_{\rm circ}^6/(3\cdot148^{3/2})$, and
\[
 \prod_{v\nmid2}(1+Q_v^{-2})=\frac45\frac{\zeta_E(2)}{\zeta_E(4)}\le\frac34\zeta_E(2)
\]
using the single dyadic factor of $\zeta_E(4)$. Multiplying gives at most $4390\pi_{\rm circ}^{12}/(27\cdot148^{7/2})<3.82$ (e.g. use $\pi_{\rm circ}<3.1416$ and $\sqrt{148}>12.16$). This proves (C). Thus neither adding these full-group packets nor combining the indicated standard sheets supplies a nonscalar correspondence on a very general rank-15 square, or a higher-rank transport theorem.
