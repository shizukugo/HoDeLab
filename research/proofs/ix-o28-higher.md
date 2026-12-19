# IX.36 · The Macbeath specialization of the degree-nine surface: a geometric rank-21 projector

The [geometric review](../reviews/ix-o28-higher-ref.md) corrects the covering-group phrasing (incorporated here), gives the additional incidence and realizes the degree-two form inside the surface. The [integral review](../reviews/ix-o28-form-ref.md) proves the sharp cover degrees for the rational variation on the $c$-line. Projectors here act on the indicated cohomology, not asserted Chow idempotents.
Over $\mathbf C$, with rational cohomology. This construction does **not** assume the proposed necessity arguments of viii-maps §§5–6. Write $F=\mathbf Q(\theta)$, $\theta=\zeta+\zeta^{-1}$, $\zeta$ a primitive seventh root, $K=\mathbf Q(\zeta)$.

**Result.** A one-parameter subfamily of the proposed $M=1$ hypersurfaces is birational to the intermediate quotient by the order-56 graph subgroup $Q$ of a common Galois cover with group $\mathrm{PSL}_2(8)\times D_{14}$, where $|D_{14}|=14$. There is an irreducible **bidegree $(8,8)$** correspondence on the hypersurface, not a dihedral automorphism. It exchanges the two nonconstant canonical eigenlines. A rational combination of it with rotations gives two complementary algebraic projectors. For very general parameter the noninvariant transcendental part is two copies of a rank-21 simple Hodge structure $B$ of K3 type, with the full cubic $F$ acting by algebraic correspondences. There is also an actual degree-28 $\mathrm{PSL}_2(8)$ incidence on another surface realizing $B$ with multiplicity one in the matching sector. Finally, after changing the polarization by a totally positive element of $F$, $B$ is Hodge isometric to the transcendental space of a Picard-one **degree-two** K3 surface.

**Boundary.** The projector and the cubic operators are cycles on the auxiliary surfaces. The final Hodge isometry from a K3 surface has not been realized by a cycle. The indicated degree-28 surface is not K3. In particular one should not invoke the isometry theorem for *two K3 surfaces* on the last bridge.

## 1. The parameter to scale

Use the following polynomials in the affine coordinate $t$, homogenizing in $(t,h)$ when necessary:
\[
 P=t^3+4t^2+10t+6,\quad D=27(t^2+13t/4+8)=L_1 L_2,\quad
 f=P^3/D.
\]
The essential choice is
\[
 A=3c^{1/3}P,\qquad s=\frac{A^3}{27D}=c f(t),\qquad c\notin\{0,1,\infty\}.
\]
The scaling moves the singular fibre $s=1$ **off** the order-two branch value of $f$. Taking $c=1$ would lose the desired rank.

**Scope in the coordinates $L_1=t,L_2=t-h$.** Let $\beta,\gamma=(-13\pm7\sqrt{-7})/8$ in either order and $\alpha=\gamma-\beta$. In these coordinates our locus is
\[
 A(t,h)=kP(\alpha t+\beta h,h),\qquad c=k^3\alpha^2\ne0,1.
\]
Indeed $D(\alpha t+\beta h,h)=27\alpha^2t(t-h)$, and it is the ratio $A^3/(27L_1L_2)$ which must equal $cf$. One can normalize the separate linear coefficients by $p\mapsto a p,q\mapsto a^{-1}q,Z\mapsto bZ$ with $b^6=27\alpha^2$ and suitable $a^7$. This is only a **one-dimensional ray** for each ordering, not a flat identification on the four-dimensional parameter space. In fact if the cubic has simple roots disjoint from the simple poles and is nonzero at infinity, any realization of this degree-nine ratio with the indicated $G$ monodromy forces these rays: after the $3^3,7\,1^2$ fibres only four ramification units remain. The minimum nontrivial index in this action is four, so there must be one remaining branch value of type $2^4 1$. The uniqueness argument below and fixing the triple of poles give the formula. A monic cubic with coefficient $2$ of $ht^2$ is off this locus since our corresponding coefficient is $(3\beta+4)/\alpha$. No equality of the two period systems along transverse parameter directions is asserted. At $c=1$ the four double zeros of $f-1$ each give seven ordinary double points on the open chart (étale Kummer pullback of the elliptic node under a simple quadratic base change); the four regular seven-orbits of exceptional curves alone cost 24 moving dimensions.

Here is a verification of the covering, independent of numerical monodromy. The degree-nine Macbeath map is discussed in [the BIRS slides, pp. 29–31](https://archive.birs.ca/files/2016/16w5009/files/fricke-macbeath-curve.pdf#page=31); the exact normalization follows from
\[
 P^3-D=t(t^4+6t^3+21t^2+35t+63/2)^2.
\]
The denominator is separable and coprime to $P$ (already modulo five). The identity and Riemann–Hurwitz force precisely the passports $3^3,2^4 1,7 1^2$ at $0,1,\infty$. The transitive permutation triple is unique up to simultaneous conjugacy. Regard the three 3-cycles as cyclically ordered trivalent vertices, the transpositions as edges, and the one fixed dart as a loose end. Each fixed point of the product corresponds to a loop at a trivalent vertex. The two loops occupy two different vertices. Connectivity forces the two remaining edges from these vertices to the third vertex, which carries the loose end. Up to exchanging the loop vertices and naming the two ends of each loop the cyclic orders are unique.

For an explicit group triple take $G=\mathrm{SL}_2(\mathbf F_8)=\mathrm{PSL}_2(8)$, $\alpha$ a generator of $\mathbf F_8^*$, $g_\infty=\operatorname{diag}(\alpha,\alpha^{-1})$, and
\[
 g_1=\begin{pmatrix}a&1\\a^2+1&a\end{pmatrix},\quad a=(\alpha+\alpha^{-1})^{-1},\qquad g_0=(g_1g_\infty)^{-1}.
\]
The trace of $g_0$ is one, giving order three. The subgroup generated has order divisible by 42. Among proper divisors of 504 divisible by 42 the indices two and three are impossible by simplicity, and orders $42,84,126$ force a normal Sylow seven, impossible since its normalizer has order 14. The action on $\mathbf P^1(\mathbf F_8)$ has the passports above.

Let $M\to\mathbf P^1_r$ be the Galois closure, $B_0=U\rtimes C_7$ the upper triangular subgroup, $U$ the translation group. Thus $g(M)=7$, $M/B_0=\mathbf P^1_t$, $r=f(t)$. The cover $M/U\to M/B_0$ is cyclic of degree seven branched **only at the two simple poles** of $f$: the inertia-7 orbit of length seven has trivial residual inertia, while the two fixed letters have full residual inertia; the other inertia groups have order prime to seven. Consequently
\[
 M/U=\mathbf P^1_u,\qquad u^7=L_1/L_2.
\]
Indeed one can change the Kummer generator by a power and a rational factor. Let $\eta:B_0\to\mu_7$ be the character on $u$; at a fixed letter of the inertia at infinity its values on the generator and the other fixed letter are $\zeta,\zeta^{-1}$, up to interchanging them, using positive local loops and $\zeta=\exp(2\pi i/7)$.

## 2. The surface and the actual finite cover

Take the minimal resolution $X_c$ of
\[
 Z^3-A(t,pq)Z-L_2(t,pq)p^7-L_1(t,pq)q^7=0\subset\mathbf P(1,1,2,3).
\]
It is quasismooth. On $pq=1$ the only residual sign changes $(p,q,Z)$ simultaneously. Vanishing of the equation and of the $Z,p$ derivatives with $q=p^{-1}$ forces $L_2p^7=L_1p^{-7}\ne0$, $A^3=27D$; vanishing of the $t$ derivative would then give a multiple root of $cf=1$, which does not occur. At $q=0,p=1$ use $Z^3-A(1,0)t^3Z-L_2(1,0)t$: simultaneous vanishing with its $t,Z$ derivatives is impossible since both coefficients are nonzero. The other chart is identical. At $p=q=0$ the $Z$ derivative is nonzero. The only quotient singularity is the $A_1$ at the weight-two vertex. Adjunction and the hypersurface sequence give $K=\mathcal O(2)$ pulled back, $K^2=6,q=0,p_g=4$; the canonical basis is $t,pq,p^2,q^2$. For the rotation normalized to act on $v=p^2$ by $\zeta$ in the $pq=1$ chart (a power of the stated rotation), the last two canonical forms have characters $\zeta^{\pm1}$. The residue multiplier is one. The two coordinate vertices of weight one, the smooth point with $p=q=0, Z\ne0$, and the two fixed directions on the exceptional curve give five fixed points and no fixed curves. Thus $b_2=52$ and the moving rank on $H^2$ is 42 by Lefschetz ($52-7m=3$).

The universal split dihedral family over the $s$-line is the normalization $C_s$ of
\[
 E_s:\ y^2+xy+dy=x^3,\qquad d=1/(27s),\qquad w^7=y/d.
\]
Here $\operatorname{div}(y)=3(0,0)-3(O)$ so $g(C_s)=7$ over $s\notin\{0,1,\infty\}$. On it act
\[
 \sigma:w\mapsto\zeta w,\qquad
 \tau:(x,y,w)\mapsto(dx/y,d^2/y,1/w).
\]
The involution on $E_s$ is negative on differentials: it has fixed points (at $y=d$) and is nonidentity. In particular $J_s=C_s/\tau$ has genus three: the elliptic summand is killed and the remaining six opposite character pairs in $H^1$ are exchanged.

Let $W_c$ be a smooth equivariant projective model of the family $C_{cr}$ pulled back to $M$. The product group $G\times D_{14}$ acts over $r$. For $b\in B_0$ write $\eta(b)=\zeta^{k(b)}$, and put
\[
 Q=\{(b,\sigma^{-k(b)}):b\in B_0\}.
\]
Then **$X_c$ is birational to $W_c/Q$**. Indeed on $pq=1$ put
\[
 x=Zp^7 L_2/A^2,\qquad y=p^{14} L_2^2/A^3,\qquad v=p^2=uw.
\]
These are sign-invariant; they satisfy the equations above and recover the original point up to the sign. First take $U$-invariants and then the graph action: the fixed field is generated by $t,x,y,v$ with $v^7=(L_1/L_2)y/d$. This explains exactly why the constant in the norm is not harmless: inversion in the original $v$ coordinate requires a seventh root of $(L_1/L_2)^2$. Here it is the *nontrivial* base cover $M/U$ that supplies it.

## 3. An eight-valued replacement for the missing reflection

Set $n=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\in G$, $z=(n,\tau)$. The image of $W_c$ in $X_c\times X_c$ via the quotient and its translate by $z$ is an irreducible symmetric correspondence $D_8$. Its bidegree is $(8,8)$ since $Q\cap zQz^{-1}$ is the graph over the split torus, of order seven (both $n$ and $\tau$ invert the corresponding characters). On $Q$-invariants its action is $8e_Q z e_Q$, where $e_Q$ is the group average. These identifications for transcendental cohomology use pullback and normalized pushforward on resolutions: the two compositions over the free open give the group sum and the degree; boundary cycles with a nondominant projection kill transcendental cohomology. The same argument identifies holomorphic forms.

Write $P_i=\operatorname{Ind}_{B_0}^G\eta^i$, $i=1,2,3$, and $R_i$ for the two-dimensional dihedral representation with eigenvalues $\zeta^{\pm i}$ for $\sigma$. The $P_i$ are irreducible and distinct: the nontrivial Bruhat coset compares characters by inversion. $P_i^U$ has weights $\eta^i,\eta^{-i}$ and all nontrivial $B_0/U$ weights of any irreducible with a $U$-fixed vector are accounted for by these inductions. Thus on the moving $Q$-fixed block only $P_i\boxtimes R_i$ occur, each with a **two-dimensional** fixed space. All three are conjugate and realizable over $F$: for $P_i$ this follows also from their multiplicity-one occurrence in the 28-letter action in §7, and $R_i$ is realized on $K/F$ by multiplication and conjugation.

For the action calculation use basis $e_x$ indexed by $\mathbf P^1(\mathbf F_8)$, with $v_x=(x,1)^t$, $v_\infty=(1,0)^t$, $g v_x=a_x v_{gx}$, $g e_x=\chi(a_x)e_{gx}$ for the character $\chi$ giving $\eta^i$ on the diagonal. Let $r_\pm$ be $\sigma$-eigenvectors of weights $\pm i$, exchanged by $\tau$. A basis of the fixed space is
\[
 a=e_\infty\otimes r_+,\qquad b=\sum_{x\in\mathbf F_8}e_x\otimes r_-.
\]
Then $e_Q z a=b/8$, $e_Q z b=a$: the nonzero finite terms in the second formula average to zero. Hence on the moving part of $T(X_c)$
\[
 D_8^2=8,\qquad D_8\sigma=\sigma^{-1}D_8.
\]
Here and below $\sigma$ denotes the residual rotation on $X_c$. Put
\[
 \Gamma=\sigma+\sigma^2+\sigma^4-\sigma^3-\sigma^5-\sigma^6,
 \qquad R=(1+\Gamma)D_8/8.
\]
The quadratic Gauss sum identity (or direct multiplication modulo $1+\sigma+\cdots+\sigma^6$) gives $\Gamma^2=-7$. Thus $R^2=1$, $R^\dagger=R$, and $R$ inverts $\sigma$. The projectors $(1\pm R)/2$ on this block are rational algebraic correspondences. To extend by zero, compose with $1-e_{\langle\sigma\rangle}$ and the transcendental projector of $X_c$ (point, diagonal and inverse Néron–Severi intersection matrix, since $q=0$). They are cohomological projectors; no Chow idempotence is asserted. They are exchanged isomorphically by $\Gamma$. On either summand $\sigma+\sigma^{-1}$ supplies $F$ by cycles. In particular this is not just the existence of an abstract character in a Hecke algebra.

## 4. The matching sector has rank 21, not merely rank at most 21

Let $\mathcal V_i=\operatorname{Hom}_{D_{14}}(R_i,H^1(C_s))$ on the three-punctured $s$-line. It has rank two, also seen as the $i$-eigensummand of the integral real multiplication on $H^1(J_s)$ from $p_*\sigma p^*$ for $p:C_s\to J_s$. The local matrices at $0,1,\infty$ have respectively the following spectra and types:
\[
 (\omega,\omega^{-1}),\qquad J_2(1),\qquad (\zeta^i,\zeta^{-i}),\qquad \omega=e^{2\pi i/3}.
\]
Here are geometric checks, in particular of the last exponents.

* At $s=b^3=0$ use $X=b^2 x,Y=b^3 y$. The elliptic family and its cyclic cover have good reduction; the central equation $Y^2+Y/27=X^3,\ w^7=27Y$ has an order-three action multiplying $X$ by $\omega^2$ with rational quotient $w$. There are no invariants, and the multiplicity space is symplectic.
* At $s=1$ the discriminant $d^3(1-27d)$ has a simple zero. The elliptic node is away from the two Kummer branch points, and the cover has seven nodes with connected rational normalization (the degree-seven cyclic cover of the normalized line branched at just those two points). The seven independent vanishing cycles are permuted regularly by $\sigma$. Picard–Lefschetz gives a nontrivial transvection on each $\mathcal V_i$.
* At $d=0$ use $v'=d^{1/7}w$, so $(v')^7=y$. On the normalization of the nodal cubic, $b=x/y$ gives $y=(1+b)/b^3$. The completed cyclic cover of this component has genus three, branched fully at $0,-1,\infty$; each nontrivial character occurs once in $H^1$. To see the contribution without making a semistable-model assumption, remove small discs at these three points and transport the compact core through the smooth family over this region. Its lifted boundary circles are invariant, so on the nontrivial part the intersection pairing is the nonsingular pairing of the completed cover. This part injects in the nearby fibre. Its $\tau$-image is disjoint for small $d$, since $dx/y,d^2/y$ tend to the node on the core. The two orthogonal copies already account for all 12 noninvariant dimensions. Circling $d=0$ acts by a generator (or its inverse) on the first via the displayed seventh root and oppositely on the second because $\tau$ is defined over the base and inverts $\sigma$. This gives precisely the claimed pair.

Irreducibility follows since no choice of eigenvalues on a common line has product one. In a basis $e,A_0 e$ with $e$ fixed by the unipotent $N$ we have
\[
 A_0=\begin{pmatrix}0&-1\\1&-1\end{pmatrix},\qquad N=\begin{pmatrix}1&1+\theta_i\\0&1\end{pmatrix},\qquad A_\infty=(A_0 N)^{-1},\qquad \theta_i=\zeta^i+\zeta^{-i}.
\]
Indeed $\operatorname{tr}(A_0N)=\theta_i$. This also exhibits the $F$-model.

Let $\mathcal P_i$ be the rank-nine local system from the same principal representation of the Macbeath group over the $r$-line. The matching multiplicity space is
\[
 B_i(c)=H^1\big(\mathbf P^1_r,j_*(\mathcal P_i(r)\otimes\mathcal V_i(cr))\big), \tag{1}
\]
where $j$ omits $0,1,1/c,\infty$ and $j_*$ is ordinary direct image. These are the three embeddings of one $F$-space $B_F(c)$; write $B$ for the rational space by restriction of scalars. In fact the smooth fibres of $W_c$ over $r$ are the disjoint union indexed by the regular cover $M$, and the regular multiplicity local system of $P_i$ is $\mathcal P_i$ or its isomorphic dual. This gives (1) by taking the $P_i\boxtimes R_i$ multiplicity in parabolic cohomology. For a smooth projective surface fibred over a curve the parabolic $R^1$ term is a weight-two Hodge summand in $H^2$ containing all holomorphic two-forms: by projective decomposition the other terms are from $R^0,R^2$ or fibre components, hence algebraic here. Equivalently use the lowest-weight image of open Leray and localization (compare [Peters–Saito, Thm. 3.7](https://arxiv.org/pdf/0812.2132#page=12)). These statements can be taken equivariantly by semisimplicity. The pairing on the multiplicity is parabolic cup using the symmetric form on $P_i$ and alternating form on $\mathcal V_i$, up to the common orientation convention and $F^*$-scaling.

The four invariant dimensions in the rank-18 tensor are
\[
 \begin{array}{c|cccc}
 &0&1&1/c&\infty\\ \hline
 \dim\ker(T-1)&6&10&9&4.
 \end{array}
\]
Indeed $P_i$ has three regular order-three triples at zero, and at one the involution has five plus signs. At infinity it has the regular seven characters plus the two **same** characters $\zeta^{\pm i}$ as in $\mathcal V_i$ (the fixed letters and $u^7=L_1/L_2$). There are no global invariants or dual invariants: the moving unipotent forces the $e$-line and $A_0$ moves it. Thus $\dim B_i=36-6-10-9-4=7$. If $\mathcal P_i,\mathcal V_j$ have $i\ne j$, the last entry is two, giving rank nine instead.

Taking $Q$-fixed vectors and the moving rotation leaves only the diagonal, with multiplicity two as in §3. On holomorphic two-forms these are exactly the two lines of §2. Consequently $B$ has Hodge numbers $(1,19,1)$, not $(2,17,2)$, since the two-dimensional fixed spaces have type $(0,0)$. In the normalization used here $i=1$ is active. On the level of Hodge structures the entire moving transcendental space of $X_c$ is two copies of the non-Tate part of $B$; all other contributions on resolutions are algebraic. We now check there is no rational Tate class in $B$ at very general $c$.

### Irreducibility as the scale moves

Each local system (1) in $c$ is irreducible over $\mathbf C$. Here are details to avoid assuming generic independence of a special one-parameter locus. On $\mathbf G_m$, use perverse middle extensions and multiplicative middle convolution $*_{\rm mid}$, the image from $!$ to $*$. On the general fibre of multiplication this is exactly the image of compact support in ordinary cohomology, i.e. the parabolic $H^1$ above (at the disjoint interior singularities one already has the middle-extension stalks). On replacing $r$ by $1/x$, (1) becomes
\[
 (\operatorname{inv}^*\mathcal P_i)*_{\rm mid}\mathcal V_i.
\]
The rank-two system $\mathcal V_i$ is the hypergeometric system with $\alpha=(1/3,2/3),\ \beta=(i/7,1-i/7)$: the local data just calculated determine the system by the two displayed matrices. It factors as the multiplicative middle convolution of the two rank-one $H_{\alpha_j,\beta_j}$, by [Martin §3, especially Remark 3.4, citing Katz Thm. 5.3.1](https://arxiv.org/pdf/1809.08867#page=7). There is no $\alpha_j=\beta_k$. Each rank-one factor is a Kummer twist of $H_{0,\gamma}$ for $\gamma\ne0\bmod1$ and has nontrivial local monodromy at one.

For clarity, reassociation with the extra rank-nine system is legitimate. For a simple perverse middle extension $L$ on $\mathbf G_m$ singular at an interior point, convolution by $L$ with either $!$ or $*$ is perverse-exact. Indeed for $!$ the lower perverse bound is affine Artin vanishing. For the other bound take simple inputs by devissage; punctual inputs are clear. For two shifted middle-extension sheaves the fibre cohomology vanishes in ordinary degrees $>0$, and in degree zero it is generically zero: top compact cohomology is a quotient of the coinvariants on the common lisse open. A nonzero invariant dual pairing there would identify the irreducible systems up to duality and translated inversion, impossible for generically disjoint interior singularities. This gives the upper bound on a curve; dualize for $*$. Now for three factors with the outside two of this kind, both parenthesizations are the image from triple $!$ to triple $*$, by factoring through the inner image and using exactness of the outside convolutions (the same image argument as [Dettweiler–Sabbah, Prop. 1.2.8](https://arxiv.org/pdf/1209.4185#page=7)).

Convolution by each rank-one factor therefore acts, up to Kummer twists, by extension to $\mathbf A^1$, additive middle convolution by a nontrivial Kummer module and restriction back, by [Martin, Prop. 2.1](https://arxiv.org/pdf/1809.08867#page=3). Here the extension is intermediate, and simultaneous twisting commutes with multiplicative convolution since multiplication pulls a Kummer sheaf back to its external square. Additive middle convolution preserves nonconstant simple objects by [Dettweiler–Sabbah, Props. 1.2.7–8](https://arxiv.org/pdf/1209.4185#page=7). No exceptional scalar or punctual case intervenes: the first input has rank nine, the intermediate generic rank is $18-(2+3+5+0)=8$ by the same four-point computation (the two-dimensional eigenspace at $x=0$ and the three-dimensional one at infinity), and the final rank is seven. Restriction of a simple intermediate extension with positive generic rank remains simple. This proves irreducibility.

The parabolic systems vary as pure weight-two variations on a dense open in $c$ (equivalently take the image of compact-to-ordinary direct image for the smooth four-punctured family with the indicated geometric coefficients). This description uses $c$, not a choice of its cube root. On a simply connected parameter disc omit the countably many proper loci on which a fixed rational flat vector has type $(1,1)$. A remaining rational Tate vector would continue as such on the universal cover, as would its full monodromy orbit. Its projection to the active embedding is nonzero, since a nonzero vector over $F$ has nonzero image at every embedding. Irreducibility would force the entire active block to have type $(1,1)$, impossible. Thus for very general $c$ the rank is genuinely 21, and
\[
 T(X_c)_{\rm mov}\simeq B\oplus B.
\]
$B$ is simple by polarization and the single holomorphic line. Its Hodge endomorphism field is exactly $F$ by the K3-type endomorphism theorem of [Zarhin](https://doi.org/10.1515/crll.1983.341.193): an overfield would have degree 21 and cannot accommodate the real period plane; odd rank excludes CM.

## 5. A rational degree-two period realization

This section concerns forms, not algebraicity of a transport. Write $b$ for the $F$-valued parabolic form on $B_F$ arising from $P$ symmetric and $\mathcal V$ alternating. It is determined up to $F^*$ for our calculation: both coefficient forms are unique up to scalars. The parabolic pairing polarizes up to sign and such scaling, either by the geometric multiplicity pairing in §4, or by comparison with the geometric polarization on the irreducible variations there. Choose signs at the three embeddings to have signatures $(2,5),(0,7),(0,7)$. In particular $\det b$ is totally negative. Put
\[
 b'=\frac{-2}{\det b}\,b.
\]
This is a positive change at all places at infinity. Its isometry class is independent of basis and even of the initial scalar multiple of $b$ (the rank is seven). Its determinant class is $-2$. I claim
\[
 \operatorname{Tr}_{F/\mathbf Q} b'\simeq h^\perp_{\mathbf Q}\quad\text{in the K3 lattice, }h^2=2. \tag{2}
\]
The trace determinant is $-2$ modulo squares since $\operatorname{disc}(F)=49$. We give the finite-place checks, including the ramified prime, since determinant and signature alone do not imply (2).

### A local model for the principal representation

For an odd finite completion $F_v$ put $K_v=K\otimes_F F_v$, with conjugation denoted by a bar (also in the split case). On the monomial basis of §3 take the standard Hermitian form. A commuting semilinear involution is
\[
 J e_x=c_0\sum_{y\ne x}\chi(\det(v_x,v_y))^{-1}e_y,\qquad c_0\bar c_0=1/8.
\]
Indeed the multipliers follow from $\det g=1$. The off-diagonal sums in $J^2$ vanish because the ratios of the two linear determinants traverse $\mathbf F_8^*$, and each diagonal has eight summands. The same calculation makes $J$ antiunitary. Away from seven the extension is unramified or split and $c_0$ can be a unit; at seven, $8$ is a square already over $\mathbf Q_7$. The fixed form is symmetric, giving the local $F_v$-model, unique up to isomorphism and form scaling by absolute irreducibility. At $v\nmid 2\cdot7$ the fixed lattice is unimodular by étale descent.

### Odd places away from seven

Use this lattice and the standard symplectic lattice of the two matrices in §4. At all four punctures the local coinvariants are torsion-free. For finite inertia of order prime to the residue characteristic this follows by averaging. At zero in residue characteristic three, extend étale-locally to the monomial model: the three regular triples remain regular after tensor with the order-three matrix, by changing frames along each triple. At the moving puncture use that $1+\theta$ is a unit. There are no global invariants even after reduction: $N$ forces the $e$-line and $A_0$ sends it to the other basis line, with invertible principal-representation factors.

For a sphere with four discs removed, ordinary $H^1$ over this DVR is therefore free (use the reduction exact sequence), and relative $H^1$ is its perfect dual by Poincaré–Lefschetz duality. The image of relative in ordinary $H^1$ is saturated, being the kernel of restriction to the free boundary $H^1$. The induced parabolic pairing is unimodular: restriction to the saturated image gives its full dual and the kernel is the annihilator of that image. Thus $b$ is locally similar to a unimodular form. Normalization to $b'$ keeps a unimodular model, and trace is unimodular since the different is a unit. At each such rational odd prime this gives the required rational isometry by rank and determinant of unimodular forms.

### The prime seven

Work over $F_v=\mathbf Q_7(\theta)$; write $K_v=F_v(\zeta)$, a ramified quadratic extension. We show the unnormalized seven-form has Witt index three. Cut the four-punctured sphere along a circle separating $0,1$ from $1/c,\infty$ (or choose $c$ small). On the separating circle there are no fixed vectors: the tensor factors have orders seven and three with the second having no eigenvalue one. Thus both $H^0,H^1$ on the collar vanish, so Mayer–Vietoris splits parabolic cohomology orthogonally into the two three-punctured terms. Orthogonality also follows by taking compact representatives off the collar.

On the $0,1$ side $\mathcal V$ splits into the two characters of $A_0$ since $\mu_3\subset\mathbf Q_7$. Each contributes dimension $9-3-5=1$, and each is isotropic by the alternating coefficient form. This is a hyperbolic plane.

On the other side use $s=cr$ so the punctures are the collar at zero, one and infinity. The principal factor is Kummer with eigenvalues $\xi=\zeta^m$ at zero, all seven characters plus extra copies of $\zeta^{\pm1}$. For the summand with matrices
\[
 M_0=\xi A_0,\quad M_1=N,\quad M_\infty=(\xi A_0 N)^{-1}
\]
the parabolic dimension is one except at $m=\pm1$, when it is zero. This leaves a line and the pairs $m=\pm2,\pm3$. In the monomial model each nonexceptional character comes from a Fourier vector on the orbit $\mathbf F_8^*$ of length seven, with coordinate values roots of unity and Hermitian norm seven. For such vector $v_m$, the bilinear pairing with $Jv_m$ is seven. Thus the two conjugate planes on descent are norm planes of $K_v/F_v$ scaled by the **same** constant times the parabolic pairing $b_m$ between a normalized cocycle and its conjugate.

Here is the needed pairing. Put $h_0=1+\theta$, $e=(1,0)^t$. In the left cocycle convention choose values $0,e,-e$ on the ordered loops $g_0,g_1,g_\infty$ with product one. They obey the relation since $Ne=e$ and are parabolic for $m=2,3$. They are nonzero in cohomology since $M_0-I$ is invertible. With $\langle v,w\rangle=\det(v,w)$, the pairing with the conjugate cocycle $g$ of a cocycle $f$ is, up to a common orientation sign,
\[
 \sum_j\langle f(p_{j-1}),p_{j-1} g(g_j)\rangle-\sum_j\langle v_j,g(g_j)\rangle,
 \qquad p_{j-1}=g_0\cdots g_{j-1},\quad f(g_j)=(M_j-I)v_j,
\]
where the prefix is empty at the first loop. Indeed the relative fundamental bar chain is $\sum_j[p_{j-1}|g_j]$ with boundary $\sum_j[g_j]$ and on the boundary $f=\delta v_j$, giving the indicated primitive of the cup product (compare [Dettweiler–Wewers, Thm. 2.5](https://arxiv.org/pdf/math/0411119#page=12) in right conventions). The prefix terms vanish here. The second coordinates of $v_1,v_\infty$ are $1/h_0$ and $-1/(\theta_m-\theta)$, respectively. Thus
\[
 b_m=1/h_0+1/(\theta_m-\theta)=\frac{\theta_m+1}{(\theta+1)(\theta_m-\theta)}.
\]
Modulo the uniformizer $2-\theta$ the unit $b_2/b_3$ is $(3^2-1)/(2^2-1)=5\pmod7$, since $(2-\theta_m)/(2-\theta)\equiv m^2$. Its negative is a square by Hensel. Hence the two scaled norm planes are opposite up to isometry, giving two more hyperbolic planes. This proves the index assertion.

Consequently $b'\simeq\mathbb H^3\perp\langle2\rangle$ locally at seven. Trace of a hyperbolic plane is three hyperbolic planes, and $\operatorname{Tr}\langle2\rangle\simeq\langle6\rangle\perp\mathbb H$: take a cubic Kummer basis $1,z,z^2$ in the cyclic cubic completion, since $\mu_3\subset\mathbf Q_7$. Now $6/(-2)=-3$ is a square there. Thus trace is $\mathbb H^{10}\perp\langle-2\rangle$ at seven, the required form. The remaining place two follows from the Hasse product formula since rank, determinant and all other places agree. Hasse–Minkowski proves (2).

By the K3 period theorem transport the line of $B$ along (2) into the primitive lattice for a primitive vector of square two. At very general $c$ there is no additional rational orthogonal $(1,1)$ vector by §4, so one obtains a Picard-one projective K3 $S_c$ with that degree (choose the ample sign). This is an **actual Hodge realization** of the same factor; changing the polarization as above need not preserve the original ambient intersection form on a chosen copy inside $H^2(X_c)$.

## 6. Why the very same group is intrinsic at level two

There is a second interpretation of the Macbeath cover. The operator $p_*\sigma p^*$ on $H^1(J_s,\mathbf Z)$ restricts under pullback to $\sigma+\sigma^{-1}$, hence gives the full order $\mathbf Z[\theta]$ on the genus-three Jacobian. Modulo two the two matrices in §4 give $\mathrm{SL}_2(8)$: $A_0,N,A_\infty$ have orders $3,2,7$, and the generation argument of §1 applies. This computation is on the actual lattice: at two the integral module is free of rank two over the unramified cubic DVR, and all stable lattices are homothetic to the displayed one. Scale a stable lattice into that one with nonzero reduction, then use irreducibility of the reduction and Nakayama. Its full two-torsion cover is therefore $M$ by the uniqueness of the degree-nine passport and faithfulness. In constructing $W_c$ one uses the level cover of $J_r$ but the curve $C_{cr}$; identifying those arguments instead eliminates the moving parameter.

The 28 letters have a natural meaning here. The mod-two symplectic pairing on $\mathbf F_8^2$ is the trace of a nonzero scalar times the determinant, by self-adjoint real multiplication and trace duality. Identify this plane with $\mathbf F_{64}$ and take the quadratic refinement $q(x)=\operatorname{Tr}_{8/2}(a\operatorname{N}_{64/8}(x))$ with $a\ne0$ chosen for the polarization. It has $1+3\cdot9=28$ zeros, hence odd Arf invariant. If an $\mathbf F_8$-linear map preserves $q$, apply the equality to every scalar multiple of $x$ and use trace duality to see that it preserves the norm. Its stabilizer is the norm-one torus and conjugation, $H=N(C_9)=D_{18}$ (after fixing the image of 1, norm and trace leave only the two conjugates of a generating vector). The orbit has size 28, all the odd theta characteristics. No assertion about a genus-seven curve admitting a fibrewise $G$-action is needed.

## 7. The degree-28 cousin and the precise missing bridge

On the surface with fibres $J_{cr}$ over $r$ take base change by $M/H\to\mathbf P^1_r$ and resolve, obtaining $Y_c=W_c/(H\times\langle\tau\rangle)$ birationally. This is a genuine rational degree-28 cover with group $G$ in the indicated monodromy action: the generic fibre of the original surface is geometrically integral. The base $M/H$ is rational by the cycle shapes $1\,3^9,1^4 2^{12},7^4$. The permutation representation is $1+P_1+P_2+P_3$: the affine group is transitive on conjugate nonrational pairs in $\mathbf P^1(\mathbf F_{64})$ with stabilizer a translation of order two (it acts freely transitively on the 56 individual points); reciprocity and dimensions suffice. Each $R_j$ has a one-dimensional $\tau$-fixed space. Thus all nine pairs $(i,j)$ occur once in this parabolic calculation. The diagonal $B$ is cut out algebraically on transcendental cohomology by the rational simultaneous central projector for the conjugacy orbit of $P_i\boxtimes R_i$, transferred from $W_c$. It corresponds to either copy on $X_c$ by rational group-algebra matrix coefficients: the irreducible $F$-model is split, so the group algebra induces the full matrix algebra on it. In particular the incidence is not merely an abstract occurrence of the same field.

The valency-nine orbitals on $Y_c$ have the nonscalar cubic eigenvalues on $B$. Indeed $C_9$ acts freely away from its own point on the 28 letters and reflections preserve its other three orbits (equivalently use the unordered cross-ratio up to inversion of the two conjugate pairs, in $\mathbf F_8^*\setminus\{1\}$ modulo inversion). The orbitals are symmetric by the same invariant. Zero trace and trace of the square give $\operatorname{Tr}_F x=-1,\ \operatorname{Tr}_F x^2=19$; in the integral basis $\theta_1,\theta_2,\theta_3$ with Gram $7I-2\mathbf 1\mathbf 1^t$ the coefficients have sum one and sum of squares three, i.e. $x=-1-2\theta_i$. The values on a fixed row are distinct by Galois conjugacy and linear independence of the four adjacency matrices.

However $Y_c$ is **not** birational to a K3. The parabolic cohomology just computed has rank at least $3\cdot7+6\cdot9=75$ on its relatively minimal genus-three fibration. If $p_g=1$, contraction to the minimal surface would undo at most four blowups: every centre must have positive moving-fibre multiplicity, since otherwise a last blowup over a zero-multiplicity centre would leave a vertical $(-1)$-curve. Adjunction gives $4=K_{\min}\cdot P+\sum m_i$ with $K_{\min}$ nef. Thus $b_2\le22+4$, impossible. The matched sector contributes a holomorphic form, so $p_g\ge2$.

The remaining task for the degree-two K3 is now concrete: a cycle $S_c\rightsquigarrow X_c$ with nonzero moving transcendental projection, or a cycle to the matched summand on $Y_c$, would suffice. Indeed project to a nonzero copy, compose with the transpose, and also insert $\sigma+\sigma^{-1}$ (or a nontrivial orbital on $Y_c$). The first return is invertible on the simple target by positivity, and division by it inside the rational algebra of returns is polynomial by Cayley–Hamilton; the resulting conjugated cubic is nonscalar. Neither the period realization nor an algebraic projector on a surface with $p_g>1$ by itself supplies that first cycle.

## 8. Explicit equations for the degree-28 construction and its smooth source

There is a convenient plane quartic for the curve denoted by $J_s$ (not its Jacobian). Write
\[
 X=w+w^{-1},\qquad l=\frac{x}{d w^3(w+1)},\qquad
 F_s(X,l)=d(X+2)l^3-l-(X^3-X^2-2X+1).
\]
Both functions are $\tau$-invariant. Substituting $x=d w^3(w+1)l$ and using $(w^7+1)/(w^3(w+1))=X^3-X^2-2X+1$ gives $F_s=0$. Conversely adjoining $w$ recovers $C_s$ by a quadratic extension. Since the normalization has genus three, this plane model of degree at most four is a smooth quartic on the smooth parameter open, by the plane genus formula.

Thus one need not write a large degree-28 rational function to construct the surface. On a dense open $Y_c$ is given by
\[
 F_{cr}(X,l)=0,\qquad
 F_r(z,az+b)=(b_2z^2+b_1z+b_0)^2 \quad\text{identically in }z,
\]
forgetting the common sign of the $b_j$. The second condition is the odd theta (bitangent) cover of $J_r$ in §6. There is no lost generic sheet: the line at infinity has intersection $3+1$, not even, and a vertical bitangent would have to be tangent at the common point $[0:1:0]$ of the vertical lines, so at most one could be vertical. Transitivity on 28 precludes it. The two quartics in the formula are evaluated at **different** parameters.

More explicitly a smooth source can be built as follows. Take as $M$ the smooth normalized closure of one component of the ordered distinct-root scheme for $P(T)^3-rD(T)$. On $M$ form the minimal regular elliptic surface of $E_{cr}$ and normalize it in $w^7=y/d$, then resolve the cyclic quotient points. At zero a cubic base coordinate gives good reduction as in §4. At infinity the multiplicative fibre of type $I_3$ becomes $I_{21}$ since $d$ has order seven. At $1/c$ there are simple nodal fibres and the Kummer extension is étale at their nodes. These assertions also follow directly from $\Delta=d^3(1-27d)$ and $c_4=1-24d$ in the original affine chart. The Kummer divisor is supported on the two disjoint sections $O,(0,0)$ and the fibres over zero and infinity. At zero use the good coordinates of §4, and at infinity the sections meet smooth points of the resolved polygon and are distinct since their Weierstrass images were distinct. This support has normal crossings, so the normalization has only toric cyclic quotient singularities locally (extract a unit root from $w^7=z_1^a z_2^b$), resolved by the usual subdivision. The minimal regular elliptic model is equivariant by uniqueness, and normalization and minimal surface resolution preserve the actions. This gives the smooth $W_c$ of §2.

## 9. Exact local systems on the parameter line

The rank-seven systems are not determined here by a rigidity assertion. Formula (1) together with the following cocycle model specifies the **simultaneous** monodromies. Put $v=1/c$ with reference $0<v<1$ and fibre variable $r$. Choose successive positive meridians $a,b,l$ about $0,v,1$, exterior base point $r_*$ large and real, and $m=(abl)^{-1}$ at infinity. Use loop products traversed left to right and left coefficient matrices equal to inverse parallel transport. The four matrices are
\[
 M_a=P_i(g_0)\otimes A_0,\quad M_b=1\otimes N,\quad
 M_l=P_i(g_1)\otimes 1,\quad M_m=(M_a M_b M_l)^{-1}.
\]
The triples in §1 are taken with the torus character normalized at $g_\infty$ as there. On the four vectors $f_j=f(j)$ impose $f_j\in\operatorname{im}(M_j-1)$ and $f(ablm)=0$ via $f(xy)=f(x)+M_x f(y)$, and divide by $f_j=(M_j-1)u$. This is the seven-space. For positive full twists of the pairs $(a,b)$ and $(b,l)$, drag the two indicated loops by conjugation by their ordered product, keeping the others fixed; call this automorphism $\varphi$. Actual parallel transport on cocycles is
\[
 f'(\varphi g)=T f(g),\qquad
 T=1\otimes(A_0N)\ \text{for }v\circlearrowleft0,\qquad T=1\ \text{for }v\circlearrowleft1 .
\]
Indeed the coefficient path $r_*/v$ goes positively about infinity in the first case and is contractible in the second. The full-twist convention gives $M_{\varphi g}=T M_g T^{-1}$, and the formula follows by transporting paths with their coefficients (cf. [Dettweiler–Wewers, Lemma 2.2 and (7)–(8)](https://arxiv.org/pdf/math/0310139#page=7)). This prescription uses only matrices of sizes nine and two and linear relations, not a numerical connection matrix. The change $v=1/c$ exchanges the two ends.

On the **$c$-line** the full local spectra, with brackets indicating multiplicities, are
\[
\begin{array}{c|l|c}
 c&\operatorname{Spec}(T_c\mid B_i)&\text{order}\\\hline
0 & 1,\ \omega^{\pm1},\ \zeta^{\pm2i},\ \zeta^{\pm3i}&21\\
1 &1[3],\ -1[4]&2\\
\infty &1[3],\ \zeta^{i}[2],\ \zeta^{-i}[2]&7 .
\end{array}
\]
All are semisimple. For instance a unipotent power vanishes after subtracting the identity at a definite conjugate, hence over $F$; one can also see the finite actions directly as follows.

* As $c\to0$, separate $0,1$ from $1/c,\infty$ as in §5. The collar is acyclic. The first side in $r$ contributes one line for each eigenvalue $\omega^{\pm1}$ of $\mathcal V_0$ (here the subscript means the local matrix at zero). On the other side use $s=cr$, so the principal factor is Kummer near infinity; exactly the exponents $0,\pm2i,\pm3i$ survive by the three-point rank calculation in §5. Circling $c$ acts by the constant character on each side, up to inverting a pair: in the fixed $r$ chart only the $cr$ argument moves, in the fixed $s$ chart only $s/c$ moves. The acyclic collar eliminates extensions or contributions from a twist of the gluing.
* As $c\to\infty$, group $0,1/c$ in the $s$ chart and $1,\infty$ in the $r$ chart. The separating matrix again has factors of orders three and seven without a common inverse eigenvalue. In $s$ the principal factor becomes its zero-inertia Kummer system with three copies of each cubic character. Only its trivial character contributes: for a nontrivial character there is one invariant at zero and one at one, leaving rank zero; for the trivial one just the invariant at one, leaving rank one. This yields $1[3]$. In $r$ each infinity eigenvalue of $\mathcal V_i$ gives a Kummer twist of $\mathcal P_i$ with invariant dimensions $0,5,2$, hence two dimensions.
* At $c=1$ the four orbits of seven nodes in §1 are ordinary transverse smoothings as $c$ varies. The Kummer cover at each elliptic node is étale. Their vanishing spheres are disjoint with square $-2$, and Picard–Lefschetz acts as minus one there and trivially on the perpendicular. Each nonconstant rotation character receives four vanishing lines. The identification with the two matching copies is local over the punctured disc (choose a single cube root of $c$ there); over its general point (1) already accounts for the entire moving rank, so this gives the asserted multiplicities. Equivalently, in the two-point collision the negative involution space of $P_i$ has dimension four and each such sign tensored with $N$ contributes one vanishing line.

The centralizer dimensions in $\mathrm{GL}_7$ are $7,25,17$, sum 49 instead of 51. This is **not** either rigid family of `research/proofs/ix-rigid-period.md` §5. The projective orders for rows I and II are respectively $(84,2,35)$ and $(21,2,28)$, by their eigenvalue lists in `ix-hyper-params.md`; their involutions are reflections. Even a direct rational pullback of the rigid systems cannot give ours, up to scalars: normalize each projective orthogonal element in odd rank to determinant $+1$. In row I a power of the order-84 generator of order 21 kills the fourth-root pair, producing repeated eigenvalues, and the other generators cannot give order 21. In row II every order-21 power of the first generator still has primitive 21st roots, whereas our order-21 element has only third and seventh roots. The other two orders do not work. Conversely each rigid system has an order divisible by four, impossible from local powers of ours.

### Stronger comparison: no common finite pullback of the active period systems

Here the finite maps from a common smooth curve may be **different**, and may have additional branch values. The assertion is about an identification of the active polarized periods up to similarity; in particular a flat rational Hodge isomorphism of the rank-21 systems would give such an identification. Indeed the active block is the unique noncompact block, and remains absolutely irreducible on finite covers: Clifford theory for an irreducible orthogonal seven-space gives this, since a proper restriction to a finite-index normal subgroup would be scalar or a sum of seven transitively permuted distinct characters. In the latter case inverse-character duality fixes at least one by oddness and thus all, so the image would be finite in either case, impossible for an irreducible indefinite system. The same reasoning applies to the two rigid rows as in `ix-rigid-period.md` §1. Invariant forms then differ by a real scalar.

Consider the closed lifted period curve in the active type-IV domain $\mathcal D$ of dimension five. Here are details of the quotient argument.

1. The active projective monodromy is discrete: the rational system has an invariant lattice (use the parabolic integral construction up to isogeny), and the other two real embeddings act in compact groups. Boundedness at the active place therefore gives bounded matrices in the rational realization, a finite set on the lattice. The period map to the monodromy quotient extends over the three missing points by taking local finite covers killing inertia and using the bounded domain realization, with values still in the interior by the maximum principle. Its image is a compact analytic curve. The full preimage in $\mathcal D$ is the closed lifted period curve: equivariance realizes every translate and at a puncture take the finite local limit. It is irreducible, being the closure of the image of a connected Riemann surface under the lifted period map (a decomposition into proper analytic components would pull back to a countable union of discrete sets). Finite pullback does not change this closed lifted image: one can lift paths after avoiding finitely many branch values and then take closure. So a common Hodge identification would give the very same curve after a projective isometry.
2. Its full projective isometry stabilizer $\Lambda$ is discrete. Indeed the active algebraic monodromy is Zariski dense in the connected special orthogonal group by [André, §5, Thm. 1](https://www.numdam.org/item/CM_1992__82_1_1_0.pdf#page=12) and Zarhin: at a very general point the derived Mumford–Tate Lie algebra over $\mathbf C$ is $\mathfrak{so}_7^3$, and connected monodromy is normal with nonzero active projection by infinitude. The stabilizer is closed and its Lie algebra is invariant under that monodromy, hence zero or the entire simple $\mathfrak{so}(2,5)$. The latter cannot preserve a curve in $\mathcal D$.
3. Normalize the lifted curve and divide by $\Lambda$. The action remains proper and is effective: a projective transformation fixing the whole curve is scalar since its eigenloci are finite in number and the period lines span the active space. Thus point stabilizers are finite cyclic on the normalization. The quotient $Z$ is a compact hyperbolic orbifold curve. Compactness follows from the original compactified period image, and hyperbolicity from the nonconstant holomorphic map of the universal cover of the normalization to the bounded domain (excluding the sphere and plane). The period map factors through this normalized quotient: lift locally on the inertia-killing discs and use uniqueness of normalization lifts. Its coarse map from the parameter sphere is finite nonconstant, so $Z$ has coarse genus zero.
4. Over a cone of order $n$ at a point of coarse ramification $e$ the projective local monodromy has order $n/\gcd(n,e)$. This is the local cyclic quotient model on the normalization, whose action is effective. In particular $Z$ has a cone of order at least 21. Write $\delta=-\chi_{\rm orb}$. Then $\delta(Z)\ge 5/42$: among hyperbolic sphere signatures with a cone of order at least 21 the smallest lower bound is from $(2,3,21)$. Orbifold Riemann–Hurwitz gives $\delta(\mathrm{source})\ge d\,\delta(Z)$, as the local remainder is $(e-\gcd(n,e))/n\ge0$, also at ordinary points with $n=1$. The Hecke sphere has $\delta=13/42$, so $d\le2$. Degree two is impossible: both points of an unramified pair have the same order, so all three distinct nontrivial orders would have to be at branch points, of which there are only two. Thus $d=1$ and $Z$ itself has orders $21,2,7$. No source over this orbifold can have a projective order divisible by four.

This excludes a matching **family** via finite changes of parameter, not isolated Hodge coincidences or correspondences involving additional non-isomorphic systems.

## 10. All subgroup quotients of this smooth source

There is no intermediate quotient with $p_g=1$ retaining the matched sector. In fact $G\times D_{14}$ is the full birational automorphism group of $W_c$. All holomorphic one-forms come from $M$: on the smooth fibres the $R^1$ systems are the $\mathcal V_i$ and the elliptic system with the same matrices at zero and one but $1+\theta$ replaced by $3$ (multiplicative reduction at infinity). They have no invariant vectors after finite base change, since powers of the transvection and of its $A_0$-conjugate have different fixed lines. By restriction to the generic fibre a remaining one-form must come from the base, and holomorphy forces it to be regular there. Hence the Stein factorization of the Albanese map recovers $M$. Every birational automorphism preserves this fibration and induces an element of $G$ since the Hurwitz bound for $g(M)=7$ is already attained. On the geometric generic fibre the unique trigonal map is $w$ (two independent ones would give a bidegree $(3,3)$ image of genus at most four). Its cubic has discriminant
\[
 d^3w^{14}\big(4w^7-27d(w^7+1)^2\big).
\]
There are two totally ramified values $0,\infty$ (use the divisor of $y$) and 14 simple ones. Thus there is no deck group, and any descended automorphism preserves $\{0,\infty\}$. Modulo inversion it is $w\mapsto a w$. The two roots in $w^7$ of the bracket are neither equal nor opposite at the generic parameter, so $a^7=1$. All these automorphisms are already accounted for.

For a subgroup $L$ of the product put $m_{ij}=\dim(P_i\boxtimes R_j)^L$. We need $m_{11}>0$ to see the holomorphic line of the matched sector. Its multiplicity is $m_{11}$ since $B_1$ has $h^{2,0}=1$. In fact either $m_{11}$ is even or **all nine** $m_{ij}$ are positive.

* If the dihedral projection is trivial or cyclic of order seven, the opposite character contributions come in equal dimensions by reality of $P_i$.
* For projection a reflection subgroup, $R_j$ restricts to trivial plus sign independently of $j$, and conjugacy of the $P_i$ makes every $m_{ij}$ the same.
* For full dihedral projection the kernel in $1\times D_{14}$ must be trivial, since otherwise it contains $C_7$ and kills $R_j$. Thus $L$ is a graph of a surjection from a subgroup of $G$ onto $D_{14}$. Such a subgroup is the split torus normalizer. Indeed its order is a multiple of 14 dividing 504. If the Sylow seven is not normal its number is 8 or 36 by divisibility, leaving only order 56 besides $G$ and the impossible indices two and three. An order-56 subgroup has a Sylow two of order eight; two distinct such groups in $G$ generate $G$ (opposite elementary unipotents), so it normalizes one and equals an affine subgroup. Its abelianization is cyclic of order seven, excluding a dihedral quotient. The simple group itself is excluded as well. On the split normalizer $P_i$ restricts to the sum of the two-dimensional pair on the two fixed letters and the permutation representation on the seven other letters, i.e. $1+R_1+R_2+R_3$ plus one more $R_k$. Any graph isomorphism therefore gives every $m_{ij}\ge1$.

If all nine are present, they already give at least $p_g(Y_c)>1$: the only extra parabolic terms of $Y_c$ are from the trivial principal factor paired with each $\mathcal V_j$, and these have rank one and are real, hence only $(1,1)$. This proves the claim for the actual projector.

### No concealed copy at a very general parameter

One can also exclude a different copy of the *same Hodge structure* on a subgroup quotient with $p_g=1$ for very general $c$. For precision, consider every nontrivial irreducible $G$-factor $L_0$ of rank $n$, using $\mathcal V_0$ now to denote the elliptic system. Write $d_3$ for the fixed dimension of $g_0$, and $a_2$ for the trace of $g_1$. The parabolic rank is
\[
 n+d_3-a_2-I_\infty,\qquad
 I_\infty=\dim\ker(L_0(g_\infty)\otimes \mathcal V_j(g_\infty)-1).
\]
This uses the same moving unipotent argument and Euler calculation as §4. The whole table is
\[
\begin{array}{c|ccc|c|c}
 L_0 &n&d_3&a_2&j=0& j\ne0\\\hline
 P_i&9&3&1&10&7\ (i=j),\ 9\ (i\ne j)\\
 \mathrm{St}&8&2&0&8&8\\
 D_*&7&1&-1&8&7\\
 D' \text{ (three choices)}&7&3&-1&10&9.
\end{array}
\]
Indeed the action on nine letters gives $1+\mathrm{St}$. There are nine conjugacy classes by the split, nonsplit and unipotent alternatives. The four remaining irreducibles have sum of squared dimensions $196$ and dimension at least seven each, since the seven nontrivial characters of $U$ are transitively permuted by the torus and a nontrivial irreducible is faithful. Thus each restricts to precisely those seven distinct characters. Their traces at orders two and seven are $-1,0$. Column orthogonality at order three (centralizer nine) leaves sum of squares seven for the four real integer traces, each of the form $7-3k$. These must be one $-2$ and three $1$'s, giving the asserted rows. The trivial $G$-factor supplies only ranks zero and one.

Each table entry is irreducible as a complex local system by the same convolution argument as §4, also for the elliptic $\beta=(0,0)$ and $\alpha=(1/3,2/3)$. The intermediate rank is $2n-\dim L_0^{g_1}-\operatorname{mult}_{g_\infty}(\beta\text{ character})-\operatorname{mult}_{g_0}(\alpha\text{ character})$, at least seven in the table, so there is no exceptional input. The only other rank-seven row, $D_*\otimes\mathcal V_j$, has infinity spectrum $1[1],\zeta^j[3],\zeta^{-j}[3]$: the split at $c=\infty$ in §9 gives one trivial contribution and $7-3-1=3$ for each of the two others. This is not projectively the infinity spectrum of $B_i$.

To see why this suffices, a rational Hodge map between the geometric systems at very general $c$ extends on the universal cover as a flat Hodge map by the same countability argument. Its orbit has finite monodromy: the rational space spanned by such tensors is of pure type $(0,0)$ with positive definite polarization and a preserved lattice, taking geometric lattices up to isogeny. It is therefore an intertwiner on a finite-index normal subgroup. The active seven-space stays irreducible there as above. By Clifford theory a complex irreducible containing it on restriction has rank divisible by seven, leaving just the rank-seven rows. Two such irreducibles agreeing after restriction differ by a character on the full group, by Schur on the one-dimensional space of intertwiners. Their spectra must then be projectively identical, which excludes the extra rank-seven row. Consequently any subgroup quotient carrying a copy of $B$ at very general $c$ would see the matched sector after all, and so cannot have $p_g=1$. This last conclusion concerns quotients of this $W_c$, not arbitrary additional covers or arbitrary algebraic correspondences.
