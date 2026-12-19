# IX.82a · Referee report: the ten-plane donor and the integral obstruction

I use the effective half-exceptional class $\delta$, full squares, $q(\alpha,\beta)=-1$, and the sign of the Hasse invariant $\prod_{i<j}(a_i,a_j)$. The convention on the operator in the placement is **minus** the Mukai character. The donor works; in particular the rank-one placement is an actual composition of equivalences. The statements about return from a local quadric below use the existing [two-trace argument](../proofs/ix-hilbert-traces.md) and [ordinary return](../proofs/ix-hilbert-cubic.md), not a new assertion that transport of a Hodge vector is automatic.

## 1. Geometry and rigidity

The hypotheses $a\ne0$, $4a^3+27b_0^2\ne0$ suffice, including $b_0=0$. The two nonzero distinct roots in $u^7$ of $4a^3+27(b_0+u^7)^2$ give fourteen simple nodal fibres. At zero the only unresolved points after the first blowup have local form $Y^2=uH$ with $H=X^3+aX+b_0+u^7$ an invariant local coordinate. In $u$-direction coordinates $(u,Y/u)$ the exceptional conic has isolated endpoint of weights $(2,6)$; in $H$-direction coordinates $(H,Y/H)$ it meets the fixed curve. The fourth outer component meets the latter at its different point $T=0$ in the $x$-chart and has the zero-section endpoint of weights $(2,6)$. At infinity the $X$-chart is smooth by differentiation in $X$ along $X=0$; the $s$-chart is smooth by differentiation in $Y/s$ at $Y/s=\pm1$. These cover all exceptional directions. In coordinates $U,V$ the three tangents are $V=0$ and $U=\pm V$; the differential there is scalar $\zeta^4$. The other endpoints have weights $(3,5)$, also at the zero section by using $X/Y$ as fibre parameter. The Weierstrass adjunction and crepant double-point blowups give trivial canonical class, and $6+4+14=24$ gives K3 by Noether's formula. Substitution verifies the two nonzero sections, including equivariance since $2\cdot 5\equiv3\pmod 7$. They use different roots at zero and different signs at infinity; both conditions are needed for the stated disjointness.

One determinant check not requiring any spectral calculation: orthonormally resolve the three arm indices into the constant line and the zero-sum plane. In the constant block on $A_i,M_i,C_i$ the diagonal is $(-2,-2,0)$ with adjacent entries 1, determinant 2. The zero-sum block has last diagonal $-3$ instead, determinant $-7$, twice. Together with $D$ one gets $2(-7)^2(-2)=-196$. Adjoining $(C-A-D)/2$ has index two. In fact the resulting rank-ten lattice **is** the invariant lattice: [Artebani–Sarti–Taki, Table 3 and Thm. 6.3](https://arxiv.org/html/0903.3481#S6.T3) give $U(7)\oplus E_8$ of determinant $-49$ for the row with no elliptic curve, one rational fixed component and $(4,3,1)$ isolated point counts. Here the number of rational components includes the genus-zero distinguished curve of their table. The proof of placement needs only the explicit sublattice.

I checked the changes to [the three-plane audit §§2–5](ix-hilbert-union-audit.md). At an isolated point, after straightening a single invariant branch $y=0$, write $z=h-k^2X_c^2$ and $w=Y_c-lmX_c$ in that audit's notation. Then the ideals of graph and plane are $(w,z)$ and $(w,m)$, with union $(w,mz)$. This remains true at $l=1$; the exceptional direction map is the projectivization of $1-dg$. At a fixed curve the ideals are $(m,z)$ and $(m,Y_c)$. Off the fixed points the free graph argument is unchanged. Consequently the double curves are reduced smooth conics, and at the scalar point the three strict transforms meet the exceptional line at **different** points. No two planes meet anywhere: their two original curves have intersection scheme of length at most one. The effective *half* restricts as $\pi^*R+\sum e_i$, not twice this divisor.

In the normal-bundle argument the actual restriction on the fixed curve is important. A displacement in the graph normal has coordinates nonzero constants times $v_y/z_0$ and $z_0 v_{z_0}$ at a generic point of $R=(z_0=0)$ by the fixed-curve chart. It is not legitimate just to impose logarithmic poles there. In the form $\omega=\iota_v\sigma_S$ this permits a simple pole in the $dy$ term but none in the $dz_0$ term. On the moving branches the model $(w,xy)$ gives the tangent polar coefficient and hence logarithmic residues. These divisorial bounds are preserved by pullback; one need not assert the original section is invariant. A section curve $M_i$ meets neither $R$ nor the triple point. At ordinary crossings of moving branches with coordinates $x,y$ the two separate bounds imply membership in $\mathcal O\,dx/x+\mathcal O\,dy/y$ by clearing denominators and extending across codimension two. Thus each section residue is constant and vanishes in the noninvariant remainder. The vertical bound on that remainder is $F_0+F_\infty-R$; wedging with the pullback of $\Omega^1_{\mathbf P^1}$ gives a section of $\mathcal O(4F-R)$ and hence of $\mathcal O(4F)$. Fourteen different critical values force zero. The coefficient of $du$ is then a rational function constant on general complete fibres, so descends; multiplicity-one limbs leave only $\mathbf C\,du/u$, invariant. In the invariant average the possible polar coefficient along $R$ has nontrivial weight, and at the triple point a branch residue has pole order at most two after clearing the other two equations. A pole of order $j$ there would require $4j\equiv0\pmod7$. Thus each of the ten residues is constant. Subtract the corresponding local $d\log$'s, remove codimension-two singularities, and the Čech differences give a zero combination of the ten Chern classes. The determinant computation forces every coefficient zero, and $H^0(\Omega^1_S)=0$ finishes. Plane restrictions vanish as in the cited audit. This works for all nontrivial powers.

For a numerical check the isolated incidences on the attachments number $4+2\cdot6=16$ (not the number of blown-up points). [Anella–Höring (12)](https://jep.centre-mersenne.org/item/10.5802/jep.175.pdf#page=18) gives $c_2(X)N=48-3(-2-8)=78$ and the normal sequence gives $N^2=78-32-8=38$. Conic excess degree is $K_N\widetilde B+K_{\mathbf P^2}(2H)+2=r_B-4$. Thus $[U]^2=38+30-48=20$, $c_2(X)[U]=78-30=48$; $\chi(\mathcal O_U)=2$. The dualizing pushforward on the ordinary summand is $2\sum B-\sum B$, on $\delta$ it is $-8+20-10=2$, exactly the class $q_X(c+d)$. The lci and rigidity then give $(1,0,17,0,1)$ for the ideal.

**Additional consequence.** Every subset of the ten attachments also gives a rigid simple ideal: its allowed normal sections on the graph obey a subset of the same pole bounds. If $s$ of the four one-isolated-endpoint curves and $t'$ of the six two-isolated-endpoint curves are kept, the surface square is $38-3s-t'$, and $\operatorname{ext}^2(I,I)=35-3s-t'$. For the structure sheaf the analogous middle dimension is $36-3s-t'$. Indeed the normalization sequence gives $h^\bullet(\mathcal O_U)=(1,0,1)$ for every subset; lci duality and rigidity give $H^0(\mathcal N)=H^2(\mathcal N)=0$, so self-$\operatorname{Ext}^1$ of the structure sheaf vanishes as well. Use Serre duality and RR, with $\chi(I,I)=[U]^2-1$ and $\chi(\mathcal O_U,\mathcal O_U)=[U]^2$.

## 2. Operator and actual placement

The block on the zero-sum arms is the corresponding Gram factor plus $4I$, because the graph is scalar there and the planes add the Gram factor. For the constant arms the graph's last column is $2R+5\delta$; adding the planes changes it to $M+2C$. The $\delta$-coordinate on $A,D,M,C$ is respectively $-3/2,0,0,-3/2$, as in the proposed matrix. The vector $\eta=A+M+C$ is perpendicular to $c,d$ and has moments $(0,6,24)$; the zero-sum $A_i$-vectors have moments $(-2,-3,-6)$ times the usual scalar product. The projector numerators are therefore $6(x-1)$ and $(3-x)(2x-1)$. The $\beta$ cofactor of the four-block gives exactly the remaining line of (1). The algebraic four-space has signs $(1,3),(0,4),(1,3)$ in decreasing **operator-root** order. For $g^j$ the period of the nontrivial cyclotomic summand stays active at the fixed embedding of $t$; there is no requirement that $2+t_j$ be largest there.

A check that avoids any possible ambiguity about lift signs: put
\[
 u=A_i+2M_i+C_i+(A+D)/2+M+3C/2.
\]
Then $u^2=2$, $uM_i=-2$, and $\mathcal Aw=u-\delta/2-\beta/2$. The pairings in §4 give the asserted moments of $w-2r/13$; in (2) the reduction is $(9-14x+3x^2)^2\equiv x^2-9x+42\pmod p$. The trace of the line is isotropic by interpolation and has determinant class $-26$; adjoining $r$ gives $2H$.

In [Taelman §§7.1, 8.1–8.3, Thm. 9.4, Lemma 9.6](https://arxiv.org/html/1906.08081v5#S9.Thmtheorem4) the line $\mathcal E$ pulls back to $\mathcal O(-E_Y)$, so his class is $-\delta$. Use the **unshifted** K3 twist: the triangle acts by reflection in $\alpha+\beta$, sending $\alpha\mapsto-\beta$, $\beta\mapsto-\alpha$. His Thm. 9.4 therefore gives $-B_{\delta/2}\iota(s)B_{-\delta/2}$, of determinant $(-1)^{25}(-1)=1$. Do not instead use the illustrative sentence in the proof of Thm. 10.2 of that arXiv version: it mentions a shift and uses the opposite half in writing the swapped axes. The sign in Thm. 9.4 is also fixed by his equation (10) and Lemma 9.5. Even interchanging the two choices of half would be repairable by conjugating by the integral line twist $B_\delta$.

Explicitly $B_{-\delta/2}B_{-M_i}$ sends $w$ to $\alpha$ and $\mathcal Aw$ to $u-\delta/2+\beta$. Applying $-\iota(s)$ and then $B_{\delta/2}$ gives respectively $\beta$ and $\alpha-u+\delta-3\beta/4$. Here $L=-u+\delta=R-2F-A_i-M-2M_i-C_i+\delta$ is integral and null. Tensor by $-L$; no fractional tensor operation was used. The resulting representative sends $\beta$ to $\alpha-3\beta/4$, hence the complex has rank one and $c_1=0$. The ordinary block equals $B_{-\mathrm{ch}_2}-5I/4-3I/4$ by the Todd term and the common scalar on the axes; thus $J=-\mathrm{ch}_2-2q_X$ is correct. Orthogonality to $\beta,\alpha-3\beta/4$ puts the entire seven-space in ordinary cohomology. Its two-dimensional rational complement cannot contribute a cubic eigenvalue. This verifies the exact rank $21-5=16$ in the two-trace criterion.

The more general placement needs a **specified primitive K3 trace space** (or, equivalently for this step, rational isotropy of $\mathbf Qr\perp\operatorname{Tr}\langle a\rangle$), not just arbitrary real signatures. Under that hypothesis I find the argument valid. In $p'h$ the first two entries at $x\equiv4\pmod{\mathfrak p_7}$ reduce to $4,1$; the last plane is a uniformizer times a unit plane since $2x-1=7-2(4-x)$ and $4-x$ is a uniformizer. Its Gram factor has determinant 3. Finite-field representation and Hensel on the appropriate plane give the required integral vector after adjusting $a$ by a square. The $\beta$ projection is integral there since its correction is $2r/13$. The transfer determinant has valuation $2+v_{\mathfrak p_7}(a)=0$ or $1$, hence reduction rank at least two, sufficient for representing $13/2$. The local quadric approximations may preserve the unit pairing with $r$ and avoid the vanishing of $q(w,\mathcal Aw)$, since the quadratic equations are not proportional. Divisibility of a primitive null in the lattice of determinant $-98$ is now one (unit pairing at 7; order-two discriminant class of nonzero square at 2). It has divisibility one in the algebraic lattice too. The hyperbolic planes on the shifted axes and $F,F+O$ give Eichler transvections; the transvections along one shifted axis are integral line twists, those at the other are obtained by conjugating with the above lift. This checks the use of an actual equivalence in the general case, without asserting its resulting rank is one.

The exact transvection generation here is [Gritsenko–Hulek–Sankaran, Prop. 3.3(i)](https://arxiv.org/html/0810.1614#S3.SS3), with the first plane on the shifted axes. No extra stable-range hypothesis from their Prop. 3.4 is needed.

## 3. Integral pairing and three reductions

The topological argument is valid, including for nonalgebraic divisor classes. For $\eta:Y\to X$ the ordered cover, $\eta_!(L_1-1)$ has rank zero. Degree two of GRR gives $c_1=x$ and degree four gives $\mathrm{ch}_2=(q(x,x)[S_p]-x\delta)/2$, since $c_1(T_Y)=-\eta^*\delta$. Here one can compute the pushforwards by transfer under the exchange involution. Subtracting $c_1^2/2$ and using evenness on the surface proves $x^2\equiv\delta x\bmod2$ in free cohomology, and adding multiples of $\delta$ is harmless. For topological pushforward and the index see [Taelman §6](https://arxiv.org/html/1906.08081v5#S6); the required equalities are in free cohomology, not claims about torsion.

In fact the pairing $M(v,w)=q(Av,w)$ for a suitable representative on $\Lambda$ is not only integral but satisfies the characteristic congruence
\[
 M(v,v)\equiv M(v,e)\pmod2,\qquad e=B_{-\delta/2}\delta .
 \tag{R}
\]
Use the unshifted coordinates obtained by applying $B_{\delta/2}$, so $e$ becomes $\delta$. A line class is a rank-one pairing from $z=B_y(\alpha+\delta/2+\beta)$, which is integral dual and has $(z,\delta)\equiv1\bmod2$. In the remaining rank- and first-class-zero case let $L,\kappa,s$ be as in §5. For a line twist by $x$ write $\chi_x$ for its index, $\chi=\chi_0$. Then
\[
 \chi_x-\chi=\int(\kappa x+Lx^2/2),\qquad
 \int\kappa' x\equiv0\pmod{\mathbf Z}.
\]
Using [Anella–Höring (13)](https://jep.centre-mersenne.org/item/10.5802/jep.175.pdf#page=18), $c_2=24[S_p]-3\delta^2$, one has the **integer identity**
\[
 2s'=\chi+\chi_\delta-2\int[S_p]L .
\]
Thus $2s'\equiv\int\kappa'\delta\bmod 2$. The pairing on the ordinary block is $\int Lxy$ so satisfies (R) by $x^2\equiv\delta x$; the last displayed congruence gives (R) on $\alpha$ and both entries on $\beta$ are zero. Modulo 2, diagonal evaluation is additive. Integral scalar translation preserves (R) by evenness and the radical property of $e$. This proves and strengthens (3); it still does **not** imply $A\Lambda\subseteq\Lambda$. The leading coefficient argument for $2\det(X-A)$ only uses integrality of the pairing.

For clarity, in the three-reductions proof an eigenspace means the actual kernel, not a generalized eigenspace. Intersecting with the full unramified lattice is saturated, hence loses no dimension on reduction. In the non-integral-operator case the common kernel of the reduced pairings $q,M$ is zero because $M$ does not kill the radical line of $q$. A relation on two distinct eigenspaces vanishes; multiplying a three-term relation by the corresponding residues gives a vector of that line, and this operation on relations is injective by subtracting one of the coefficients times the original relation. The alternative where $M$ kills the radical really does make $A$ integral since $q$ has just one elementary divisor 2. If $e'$ is the dimension of relations and $l$ each reduced radical dimension, every relation has components in the three radicals. Conversely a vector in the radical of the sum lifts to a triple in the radicals by pairwise orthogonality. Hence the radical dimension is exactly $3l-e'$ and $3l\le26-3d+2e'$, $e'\le1$. Alternation forces $(d,l)=(7,1)$ or $(8,0)$. The same proof works over an ambient even lattice of rank $n$ of determinant of valuation one, replacing 26 by $n+1$.

The even unimodular block is a quadratic lattice for **half** the Gram square; the Hasse signs below still refer to the **full** Gram square. [Schulze-Pillot, Thms. 5.26 and 5.30](https://arxiv.org/html/2008.12847v2#Ch5.Thmtheorem26) apply: the finite residue field has order eight, and $X^2+X+1$ has no root there. A regular integral lattice is maximal by self-duality. The four signs in the note follow from $A_2\simeq\langle2,3/2\rangle$, $s(A_2)=-1$, $s(kH)=(-1,-1)^{\binom k2}$. More generally for a rank-seven nondegenerate subform of determinant $-a$ whose norm parameter $Na\sim m$ in $\mathbf Q_2$, the two possible values of $s_2$ from **either** rank calculation are
\[
        -(m,-1)_{\mathbf Q_2},\qquad
        (m,3)_{\mathbf Q_2}=(m,-1)_{\mathbf Q_2}(-1)^{v_2(m)} .
 \tag{S}
\]
Indeed the six-block rows give $-(-1,a)$ and $(3,-a/3)=(3,a)$, the eight-block rows $(-a,-1/a)$ and $-(-a,3/a)$, respectively. Symbols with rational second argument descend by norm (multiply the three conjugate symbols and use odd degree on rational pairs). Thus **every odd dyadic valuation of the primitive degree**, not just degree two, excludes $c\Phi_0$ of the given trace determinant: its sign is $(Nc,-1)$ by the rank-seven scaling rule. In degree two (S) is unconditionally $-1$.

## 4. The bounded eight-space and growth assertions

The Euler identity uses $T_{\beta^2}=2\beta\beta^*$; the rank/point and first/third cross terms after halving the trace are $2ms$ and $-2q(x,z)$, with no contribution from the scalar part. The threefold variance $14(a^2-ac+c^2)/3$ follows by $\operatorname{Tr}(t)=-1$, $\operatorname{Tr}(t^2)=5$, $\operatorname{Tr}(t_1t_2)=-2$. The argument classifies already under the numerical bound $\chi\le20$ for an integral class with the assumed extended eigenspace and signatures. It gives the possibilities $(\chi,\lambda)=(19,5/2),(20,0)$ before the determinant restriction. The rational residual eigenvalue has denominator dividing two by Gauss; the conjugate eigenspaces are semisimple since dimensions exhaust 24 and there is only one rational dimension left.

At 7, $h$-dual of the integral cubic lattice is the different times that lattice by perfect trace pairing and $O_E$-stability. Its valuation is two: multiplying the lattice by a uniformizer therefore makes it self-dual for $h$. At 13 only $t_j=7$ modulo 13 collides with $5/2$; $p(5/2)=-13/8$. The dyadic alternatives in the determinant computation are $1$ and $-3\sim5$, with norms of the same classes. Together with the odd valuations this gives global norm class $1$ or $13$, not their negatives. Reduction of $t^7$ using $f(t)$ gives $-14t^2+14t+9$, not 1 modulo 4, whereas a square unit raised to the seventh power is 1 modulo 4. The three norm-one unit classes are nontrivial and distinct locally (their product is 1); $-1$ is detected by norm. This checks the global squareclass step. If determinant is 1 the real positive indices must all be even, so a K3 seven-subform leaves total positive index just two, impossible with only one rational dimension left. With determinant $\Delta_j$ the real Hasse product is $-1$ regardless of which place is active; the dyadic sign is $-1$ and the remaining possible odd exception is therefore positive. This verifies the claimed isometry to $\Phi_0\perp\langle-\Delta_j\rangle$ and also identifies the new donor's eight-space. **In the actual simple bounded case this forces rigidity**: $\chi=19$ gives $\operatorname{ext}^2=17+2\operatorname{ext}^1$, so $\operatorname{ext}^2\le18$ forces $\operatorname{ext}^1=0$ and $\operatorname{ext}^2=17$.

For §7 one must keep the active period eigenvalue and the chosen field identification fixed. The nonconstant residue assertion is precisely the parity condition for a single cyclic group; all three graphs once give a rational eigenvalue on the period. The rank-four invariant case retaining the whole cyclotomic module uses $s_7=-1$ for that module and $(7,2)_7=1$ (2 is a square modulo 7), so the further obstruction is correct. For doubled cubic residue the bound on the nonreal residual spectrum is a necessary condition only: centering at the real mean adds nonnegative squared real deviations, giving $\sum(\operatorname{Im}\lambda)^2\ge392/3-42$.

For the growth argument $k$ counts **all** rational fixed components, not AST's extra components alone. An occasional elliptic fixed curve contributes neither square nor Euler number. Nontrivial invariant rational curves have two endpoints with opposite characters. Two distinct invariant curves from a common endpoint group have contact exponents at least $5,3,4$ by solving, respectively, $6j=2,2j=6,3j=5$ modulo 7. The scalar point is not the grouping endpoint. The plane classes pair by $\tfrac12((I-1/2)^2-1/4)=I(I-1)/2$, and the graph difference has trace square $2m\cdot14$ and trace zero. Substituting the actual type counts gives $13/3,22/3,35/3$ with the stated correction in the first case at total multiplicity two. This argument is for positive surface coefficients supported on these graphs and planes of smooth rational curves, not for arbitrary Lagrangian replacements, nor for nonreduced ideals where the lower-dimensional data can affect the Euler characteristic.

## 5. Additional result: even an ordinary normalized seven-space

An ordinary fourth-character Hodge locus need not a priori transport the higher components. The following extension is useful when only this ordinary operator is tested. Let $H=H^2(X,\mathbf Z)$, and let $F$ be any integral $K$-class of nonzero rank $m_0$, $c=c_1(F)$. Consider the **ordinary** operator for $\mathrm{ch}_2(F)-c^2/(2m_0)$, up to scalar translation and sign. Assume it has a nondegenerate rank-seven conductor-seven cubic eigenspace. If the eigenvalue after the normalization below has nonconstant residue at 2, the obstruction (S) still holds, for **arbitrary rank and first class**, with **no Ext bound**. In particular the ordinary-operator variant for every ideal is covered independently of any condition on its curve vector. There is no assertion that the normalized fourth class itself is integral.

Indeed, by Fujiki, remove the scalar $(1-1/m_0)q(c,c)/2$. The resulting pairing is
\[
   M_0+(1-1/m_0)\phi_0\phi_0,\qquad
   M_0(x,y)=-\int c_2(F)xy,\quad \phi_0(x)=q(c,x).
\]
The eigenvalue is integral: intersection with $\ker\phi_0$ leaves at least six eigenvectors for the integral pairing $M_0$, so apply the same Gauss argument. For integral dyadic pairing the three-reductions proof applies with ambient rank 23. Otherwise write the pairing on $L=H\otimes\mathbf Z_2$ as $M_0+2^{-h}\tau\phi\phi$ with $\tau$ a unit, $\phi$ primitive in the integral dual, $h\ge1$. We argue by descent on $h$, keeping $L$ even with determinant of valuation one, and keeping $M_0$ integral with $M_0(y,y)\equiv M_0(y,e)\bmod2$ for all $y\in L$, where $e$ lifts the radical of $q\bmod2$ and $q(e,e)\equiv2\bmod4$. Initially $e=\delta$, and the congruence follows from $y^2\equiv y\delta$. Use $O=O_{E_2}$ and residue field $k$. For $x$ in a primitive eigenspace lattice of eigenvalue $\mu_i$, integrality of $M_0$ forces $\phi(x)\in2^h O$ and
\[
 M_0(x,-)+\lambda_i(x)\phi=\mu_i q(x,-),\qquad
 \lambda_i(x)=2^{-h}\tau\phi(x).
\]
The three reductions $U_i$ lie in $D=\ker\bar\phi$. Restricted to $D$ the equations are those of the integral pencil $(M_0,q)$. Any pair intersection lies in $K=\operatorname{rad}(q|_D)$, of dimension at most two. If $\bar\phi(e)\ne0$ then $K=0$; otherwise $K$ is spanned by $\bar e$ and a vector dual to $\bar\phi$. No two $U_i$ can share $\bar e$, since orthogonal lifts of this vector would pair to $2\bmod4O$.

If pairwise intersections vanish, the residue-weighted sum on three-term relations takes values in $K$ and is injective, exactly as in §3. Thus $e'\le2$ and $3l\le24-21+2e'\le7$, so $l=1$ by alternation. This proves (S) by the rank-six rows.

Suppose a pair intersects nontrivially. By Galois symmetry all three pairs intersect, necessarily in lines. Any two different such lines force, by cyclic symmetry, all $U_i$ to contain $K$, impossible. Thus they share one line, with generator $v$ normalized by $q(v,-)=\bar\phi$. This vector is defined over $\mathbf F_2$ by uniqueness, so choose Galois-conjugate lifts $x_i\equiv v$ in the three eigenspaces. Write $\lambda_i=\lambda_i(x_i)$, $y_{ij}=(x_i-x_j)/2$. Then
\[
 \bar\lambda_i-\bar\lambda_j=\bar\mu_i-\bar\mu_j,\qquad
 q(x_i,x_i)/4=q(y_{ij},y_{ik})\in O
\]
for distinct indices. Consequently $\phi(y_{ij})\equiv q(x_i,y_{ij})=q(x_i,x_i)/2\equiv0\bmod2$. This contradicts the first equation if $h=1$.

For $h\ge2$ put $a_i=q(x_i,x_i)/4$ and $\epsilon=\mathbf1_{h=2}$. All $a_i$ have the same residue $a$, since $q(y_{ij},y_{ij})=a_i+a_j$ is even. Also $q(x_i,e)/2$ has common residue $b\in\mathbf F_2$, and $\phi(e)/2$ is integral of residue $d\in\mathbf F_2$. **Over $O$ the correct characteristic congruence is** $\overline{M_0(y,y)}=\overline{M_0(y,e)}^{\,2}$, by expanding in a $\mathbf Z_2$ basis. Now
\[
\begin{aligned}
 M_0(y_{ij},y_{ij})&=\mu_i a_i+\mu_j a_j-2^{h-2}\tau^{-1}(\lambda_i-\lambda_j)^2,\\
 M_0(y_{ij},e)&=\mu_i q(x_i,e)/2-\mu_j q(x_j,e)/2-(\lambda_i-\lambda_j)\phi(e)/2 .
\end{aligned}
\]
Substituting in the congruence gives, with $z=\bar\mu_i-\bar\mu_j$,
\[
 a z+\epsilon z^2=(b+d)^2 z^2
\]
since $\bar\tau=1$. As the $z$ are distinct nonzero elements, this forces $a=0$ and $b+d=\epsilon$.

Now change lattice. Put $s=\sum x_i\in L$, $L_0=\{y\in L:\phi(y)\in2\mathbf Z_2\}$ and
\[
                    L'=L_0+\mathbf Z_2\,s/2 .
\]
Here $s\bmod2=v$, $q(s,-)\equiv\phi\bmod2$, $\phi(s)\in2^h\mathbf Z_2$, and $q(s,s)=4\sum a_i\in8\mathbf Z_2$ by orthogonality and $a=0$. Thus $L'$ is even and both index changes are two, leaving determinant valuation one. Moreover $\phi(L')\subset2\mathbf Z_2$. The restriction of $M_0$ to $L'$ is integral: $M_0(s,L_0)$ is even by the eigenvector equations and
\[
 M_0(s/2,s/2)=\sum_i\mu_i a_i-2^{h-2}\tau^{-1}(\sum_i\lambda_i)^2
 \equiv\epsilon\sum_i\lambda_i\pmod2 ,
\]
where the sum of the $\lambda_i$ lies in $\mathbf Z_2$.

To propagate the characteristic congruence, take $w\in L$ with $\phi(w)=1$ and lift $b$ to $0$ or $1$. Then $e'=e+2bw$ (here a vector, not the count of relations) lies in $L_0$, pairs evenly with $L'$ since $q(s,e)/2\equiv b$, and has square $2\bmod4$; it therefore lifts the new radical. On $L_0$ the congruence is unchanged. For the new generator,
\[
 M_0(s/2,e')\equiv b\sum_i\mu_i+d\sum_i\lambda_i+
 b\sum_i(\mu_i-\lambda_i)
 \equiv(b+d)\sum_i\lambda_i\pmod2 .
\]
This agrees with its diagonal evaluation. Additivity proves the required congruence on all of $L'$. Re-express the perturbation by the primitive functional on $L'$ proportional to $\phi$; the positive denominator exponent drops by at least two, or the pairing is now integral. Descent terminates and proves the assertion. All changes were dyadic lattice arguments on a fixed rational operator; none is a claimed derived operation.

**A separate shortcut when $\operatorname{ext}^2\le18$.** Suppose the normalized ordinary operator of an actual nonzero-rank complex has such a nondegenerate seven-space, containing the period at the centre. Conjugate the extended operator by $B_{-c/m_0}$. With matching scalar shift, its matrix in the order $\alpha,H,\beta$ has shape
\[
 \begin{pmatrix}s&0&m_0\\ z&B&0\\ a&-z^*&s\end{pmatrix}
\]
in the minus convention. On the $\mu$-eigenspace $U$ of the ordinary block $B$, either $z\perp U$ and $U$ itself is in the extended eigenspace, or the extended eigenspace has dimension exactly six. Indeed the second row in the latter case forces the $\alpha$-component of any eigenvector to vanish by pairing against $U$; the first then kills the $\beta$-component and the last cuts $U$ by $z^\perp$. For extended geometric multiplicity $d$ at the period the cap rank of [IX.75 §4](../proofs/ix-hilbert-cubic.md) is $23-(d-2)$ by the commutator calculation, even without semisimplicity (split off the period and conjugate). This is bounded by $\operatorname{ext}^2$. Thus the second alternative is impossible. In this range the ordinary seven-space is already an actual subform of an extended eigenspace, and the original argument applies after transporting the lattice as well. The dyadic argument of this section does not require that additional input.

## 6. Positive result: a further explicit rank-one square-two placement, already on the three-plane donor

The direct-placement phenomenon is not confined to the ten-plane donor or to the central $26/p'$ cut. The following gives another **actual rank-one placement of a different square-two type**, using only the three-plane geometry of [IX.75 §§2–3](../proofs/ix-hilbert-cubic.md), with no preliminary period motion. This is an explicit strengthening of placement, not a claim of a type outside the isometric embedding theorem of [IX.77](../proofs/ix-hilbert-types.md).

Use the **old** basis $F,O,K,P,\delta$ of that proof (so $P$ here denotes its section), $c=F+O-K$, $d=P$, and write $A$ for the old representative of minus the ideal character, $r=\alpha-c+d+5\beta/4$. Set
\[
 w=5\alpha+F+K+4P+7\delta/2-17\beta/4,\qquad
 Aw=2\alpha+19F+7O+15P-5\delta/2+4\beta .
\]
For reproduction put $y=F+K+4P+7\delta/2$. Then $q(y,c)=3,\ q(y,d)=-6$, and the old five-block sends $y$ to $(33F+9O+5K+25P-5\delta)/2$. The extended first coordinate is $5(5/4)-17/4=2$, the middle gains $5(c+d)/2$, and the last coordinate is $2(5/4)-(3-6)/2=4$. Direct pairings are
\[
 w^2=0,\quad q(w,Aw)=-1,\quad q(w,r)=-11,\quad (Aw)^2=519/2 .
\]
In particular $w$ is not a multiple of the null used for the original CM argument.

Let $u=w-22r/13$ be the projection to the cubic block. Its $i$-th moment for $0\le i\le2$ is the corresponding entry of $(0,-1,519/2)$ plus $(242/13)(5/2)^i$. The spectral projector gives
\[
 h(u,u)=\frac{2D(x)}{13p'(x)},\qquad
 D(x)=121x^2-309x+1689,\qquad x=2+t_j .
\]
Here $D$ is positive at every real place by its negative discriminant. To verify $N(D)=69329^2=(13\cdot5333)^2$, the columns of multiplication by $D=c_0+b_0 x+a_0x^2$ in the power basis are
\[
 (c_0,b_0,a_0)^t,\quad (a_0,c_0-6a_0,b_0+5a_0)^t,\quad
 (b_0+5a_0,-6b_0-29a_0,c_0+5b_0+19a_0)^t.
\]
The four-space $\mathcal P=\mathbf Qr\perp Eu$ is nondegenerate. Its determinant class is
\[
 (-13/2)\cdot49\cdot(2/13)^3\,N(D)/(-49)\sim1
\]
by $N(p')=-49$. It contains the rational null $w$, hence splits off $H$; its remaining binary has determinant class $-1$ so is another $H$. Thus the complementary seven-space has the primitive square-two rational trace form and the K3 signatures, with the same period as the original three-plane centre.

Here is the **actual word**. Denote by $S$ the lifted unshifted twist from §2, and put $Y=F+K+4P+\delta$, $Y'=Y+2F$, $Z=19F+7O+15P-7\delta/2$. In the coordinates obtained by applying $B_{-\delta/2}$ one has
\[
 w=(5,Y,-2),\qquad Aw=(2,Z,1),\qquad S:(a,y,b)\longmapsto(b,-y,a).
\]
Use $Q=S B_{-Y'} S B_F S$ (rightmost first). The first vector runs through
\[
 (-2,-Y,5),\quad(-2,-Y',1),\quad(1,Y',-2),\quad(1,0,0),\quad(0,0,1)
\]
since $FY=4$, $(Y')^2=-4$. The second runs through
\[
 (1,-Z,2),\quad(1,F-Z,-20),\quad(-20,Z-F,1),\quad
 (-20,Z-F+20Y',1),\quad(1,-Z+F-20Y',-20)
\]
using $FZ=22$, $q(Y',Z-F)=40$. Return to unshifted coordinates: $Qw=\beta$ and
\[
 QAw=\alpha+L-15\beta/4,\quad
 L=-78F-7O-20K-95P-16\delta,\qquad L^2=252 .
\]
Tensoring finally by $-L$ gives $Q_0Aw=\alpha-519\beta/4$ and $Q_0w=\beta$. Every displayed $B$ in the actual word is an **integral** line twist; the half-shift was only for writing coordinates. Hence the transformed ideal $G$ has rank one, $c_1(G)=0$, and unchanged self-Ext dimensions. Its representative's ordinary block is $B_{-\mathrm{ch}_2(G)}-131I$, by the $5/4$ Todd term and the coefficient $-519/4$ on the axis. Use $J=-\mathrm{ch}_2(G)-131q_X$. The ordinary inclusion of $Q_0\mathcal P^\perp$, the contraction rank 16, and the return via the two-trace criterion are as in §2.

Finally this cut differs from **all three** central types even up to field conjugation. At the three primes over 13 ordered by $x=9,10,12\bmod13$, the residues of $D$ are $12,0,0$. Its norm shows the latter valuations are each exactly one. Thus $h(u,u)$ has odd valuation at the first place only, the same pattern as $\det W'_j=\Delta_j$. The determinant of the new seven-space is even-valued at all three places. For the central cut the line $26/p'$ has odd valuation at all three, leaving the seven-space odd-valued at two. This proves nonisometry by determinants, with no assumption about algebraicity of similarities.

## 7. Positive result: a second direct rank-one cut on the ten-plane donor itself

This smaller word gives yet another square-two type. Return to the **ten-plane** notation of the proposal. Let
\[
 Y=R+D-M_1-M_2,\qquad
 Z=R+3D+5C+A_3+M+2M_3+C_3 .
\]
I claim that with the same ideal and representative as in that construction one may use
\[
 w=3\alpha+Y+3\delta/2-7\beta/4,\qquad
 \mathcal Aw=2\alpha+Z-3\delta/2.
\]
Indeed $Y^2=-6$, $Z^2=24$, $YZ=-9$. To compute the second vector, the ordinary block has $B\delta=M+2C$, $BD=2D$, $BM_i=A_i+2M_i+C_i$, and
\[
 BR=B(C-A-D)/2=2C-A-D .
\]
Consequently $BY+3B\delta/2+3(c+d)/2=Z-3\delta/2$ using $C-A-D=2R$. Also $q(Y+3\delta/2,c)=6$, $q(Y+3\delta/2,d)=-1$; hence the last component is $2(5/4)-(6-1)/2=0$. Directly
\[
 w^2=0,\quad q(w,\mathcal Aw)=-1,\quad q(w,r)=-9,\quad
 (\mathcal Aw)^2=39/2.
\]
For $u=w-18r/13$ the three moments are $(0,-1,39/2)$ plus $(162/13)(5/2)^i$ for $i=0,1,2$. The projector gives
\[
 h(u,u)=\frac{2D_{43}(x)}{13p'(x)},\qquad
 D_{43}(x)=81x^2-209x+139,\qquad x=2+t_j .
\]
The discriminant of this quadratic polynomial is $-1355$, and the determinant recipe in §6 gives $N(D_{43})=559^2=(13\cdot43)^2$. Thus the sign and split-four-space argument there applies without change.

The actual word is especially short: $Q=S B_{-Y} S$ with the lift from §2. In coordinates shifted by $B_{-\delta/2}$ the two input vectors are $(3,Y,-1)$ and $(2,Z-5\delta/2,-2)$. The first successively becomes $(-1,-Y,3),(-1,0,0),(0,0,-1)$. The second becomes
\[
 (-2,-Z+5\delta/2,2),\quad
 (-2,-Z+2Y+5\delta/2,-1),\quad
 (-1,Z-2Y-5\delta/2,-2).
\]
In original coordinates $Qw=-\beta$, so the representative at $\beta$ is **minus** $Q\mathcal Aw$, namely
\[
 \alpha+L-3\beta/4,\qquad L=2Y-Z+3\delta,\qquad L^2=18 .
\]
The final integral twist by $-L$ gives $\alpha-39\beta/4$. This is rank one, first class zero, with $J=-\mathrm{ch}_2(G)-11q_X$. The original period is retained, and the same ordinary seven-space argument gives the local active quadric and return.

At $13$ the three residues of $D_{43}$ in the order of §6 are $9,0,0$, so this is again distinct from every central type. At $43$ the roots of $p$ are $10,17,21$, and the residues of $D_{43}$ there are $0,0,38$. Its norm forces exactly one valuation at each of the first two places. Thus this seven-space has determinant of odd valuation at two places above 43; §6 has none. In particular the two additional rank-one square-two placements are distinct even after allowing field automorphisms. These conclusions concern isometric types; neither supplies the excluded $2\Phi_0$.
