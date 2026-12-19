# IX.78a · Independent audit: real transport and the fourfold index

**Verdict.** The cone test and the signs and coefficients in (2) of `ix-real-obstructions.md` are correct for the stated **termwise real** model. For scalar definiteness assume the fourfold connected. For the global continuation take a connected smooth base, with the real open of full real dimension in that base; if working on a proper smooth subgerm, first conclude only on that subgerm. Smoothness of a projective morphism over a merely connected reducible base would not by itself give the continuation argument across components. In the gauge, choose the anti-invariant representative **of type $(1,1)$ at the centre**. For the rank-zero step use the cyclic tensor calculation below, not an ordinary tensor or endomorphism character.

The signature proof below bypasses the sign ambiguity of abstract spin lifts. The restricted equivariant symbol is an ordinary **signature symbol on the real locus**, divided by a normal exterior-algebra class. The full twisted signature density in real dimension four starts with **4**, not 1. This determines the coefficient of the nonflat twist. Neither Ricci-flatness nor a spin structure on the real locus is needed.

## 1. Real conventions and the gauge

Write $V^\bullet$ for the given bounded holomorphic bundle model of $F$, $d_V$ for its differential, and $C$ for conjugate pullback, including the antilinear lifts. The lifts commute with $d_V$, preserve degrees, and square to $+1$. On the smooth Dolbeault endomorphism algebra use
\[
 (\alpha f)(\beta g)=(-1)^{\deg_{\rm int}(f)\deg(\beta)}(\alpha\wedge\beta)fg,
 \qquad A_0=\bar\partial_V+d_V,\quad D=[A_0,-].
\]
This fine resolution computes derived endomorphisms with product and supertrace. $C$ is an antilinear **automorphism**, not a transpose; it preserves the bidegrees, commutes with $D$ and respects supertrace. The jet exact sequence is real. Thus its Atiyah class is fixed, whereas multiplying this representative by $\lambda=i/(2\pi)$ gives an anti-fixed representative. The vanishing of each trace row is $C$-stable either way. Correspondingly a normalized Chern character component of degree $2j$ has $C$-sign $(-1)^j$, not necessarily $+1$.

Over the real slice identify fibres by radial parallel transport using an invariant horizontal distribution (take orthogonals for an averaged Riemannian metric). This intertwines the involutions, so one can keep the smooth graded bundle, $d_V$ and its lifts fixed. Type projections of central one-forms and their exterior powers commute with $C$. Take invariant Hermitian metrics on the central tangent and bundle terms, and the termwise Chern connection $\nabla$; its $C$-transform is the same connection by uniqueness. Take a closed real $(1,1)$ representative $b_0$ at zero and set $b=(b_0-c^*b_0)/2$. This still represents $B$, and on real fibres $Cb^{0,2}_t=-b^{0,2}_t$. In particular the following adjusted curvature vanishes at $(0,0)$:
\[
 A=A_t^0+u,\qquad A_t^0=\nabla_t^{0,1}+d_V,\qquad K_t(u)=\lambda A^2+b^{0,2}_t I.
\]
All adjoints and slices for the implicit equation are central. $C$ is antiunitary, hence $CD^*=D^*C$. On real fibres
\[
 K_t(Cu)=-C K_t(u),\qquad D^*K_t(Cu)=-C D^*K_t(u).
\]

Here are the analytic details needed for that equivariance argument. Take integral $s>7$ in real dimension eight. The degree-one coexact spaces in $H^s$ and $H^{s-2}$ are closed by elliptic Hodge decomposition: the symbol of $D$ is a sum of shifted Dolbeault symbols, and $\Delta=DD^*+D^*D$ has the ordinary elliptic Green operator $G$. In these spaces $u\mapsto D^*K_t(u)$ is smooth by Sobolev multiplication; its derivative at $(0,0)$ is $\lambda D^*D=\lambda\Delta$ on the slice, with inverse $G/\lambda$. This maps the real slice isomorphically onto the anti-real target at the linearized level. Equivalently, solve on the full coexact space; the displayed equivariance and local uniqueness give $Cu_t=u_t$. For smoothness in the fibre add $\lambda DD^*u=0$ to the equation and divide by $\lambda$. The leading operator $D^*[A_t^0,-]+DD^*$ is a small perturbation of $\Delta$, and the nonlinear term $D^*(u^2)$ loses only one derivative. Elliptic regularity gives every order.

Suppose real Hodge points tend to zero with $K_t=K_t(u_t)\ne0$. For $z_t=K_t/\epsilon_t$, $\epsilon_t=\|K_t\|_{H^{s-1}}$, one has $Cz_t=-z_t$, $D^*z_t=0$ and $[A_t,z_t]=0$ by Bianchi and $db=0$. Since $[A_t,-]-D=o(1):H^{s-1}\to H^{s-2}$, the identity $1-P=DG D^*+D^*G D$ for central harmonic projection $P$ gives $(1-P)z_t\to0$ in $H^{s-1}$. A subsequence therefore tends strongly to a norm-one harmonic $a$ with $Ca=-a$. No deformation complex at $t\ne0$ has been presumed square-zero.

**The scalar Hodge projections.** Even if smoothly varying Kähler forms were not supplied, they can be chosen here. With any smoothly varying Hermitian metrics each Dolbeault nullity is upper semicontinuous, and their sums in each total degree are constant Betti numbers by Kählerness, hence each is locally constant. For clarity, on a small spectral circle around zero the elliptic resolvents $H^k\to H^{k+2}$ vary smoothly by inversion; the contour projection has constant rank and bounds the nullity above. At constant nullity it is exactly harmonic projection, and $(\Delta_t+P_t)^{-1}-P_t$ gives the smooth Green family. The map from fixed closed real two-form representatives of a cohomology basis to $H^{0,2}_t$ by type and harmonic projection is real-linearly onto by Kähler Hodge decomposition. Using a smooth right inverse, correct a central Kähler form by a small closed real combination so that the corrected $\alpha_t$ has $[(\alpha_t)^{0,2}]=0$. Set $\eta_t=\bar\partial_t^*G_t(\alpha_t)^{0,2}$. Then $\alpha_t-d(\eta_t+\bar\eta_t)$ is real closed of type $(1,1)$ and remains positive. The same spectral argument gives continuity for de Rham harmonic projections, whose nullity is topological. This supplies the required smooth-family input directly; compare [Kodaira–Spencer, *On Deformations of Complex Analytic Structures III*](https://doi.org/10.2307/1969879).

Complete to a de Rham superconnection $\mathbb A_t=A_t+\nabla_t^{1,0}$ and write $W_t=\lambda\mathbb A_t^2+bI=K_t+H_t+R_t$ in holomorphic degrees $0,1,2$. Bianchi and $\operatorname{str}[\mathbb A_t,T]=d\operatorname{str}T$ imply that $\omega_l=\operatorname{str}(W_t^l)/l!$ is closed of ordinary degree $2l$. Varying to an ordinary graded connection at fixed $b$ changes it by the differential of the integrated transgression $\lambda\operatorname{str}(\dot{\mathbb A}W^{l-1})/(l-1)!$, so it represents $w_l=(e^B\operatorname{ch} F)_{2l}$.

For $l=p+j$, in bidegree $(p,p+2j)$ a word with $q$ factors $R_t$ has $j+q$ factors $K_t$. Divide by $\epsilon_t^j$. For the fourfold tests the limits are just
\[
 \frac{1}{p!}\operatorname{str}(aH_0^p)\quad(j=1,\ p=0,1,2),\qquad
 \tfrac12\operatorname{str}(a^2)\quad(j=2,\ p=0).
\]
Indeed all $q>0$ words disappear and the one-$a$ words agree by cyclicity, with total degrees even. All products converge in $H^{s-1}$. At zero $[A_0,H_0]=0$ and $H_0=\lambda[A_0,\nabla_0^{1,0}]+bI$. Subtract the connection from the first jet to split the graded jet sequence smoothly: the defect of commuting with the total differential is the Dolbeault defect plus the defect for $d_V$, precisely the indicated commutator up to the common jet sign after putting the cotangent slot in form degree one. Thus $H_0$ represents a nonzero normalization of the Atiyah class plus $BI$.

Project the **closed total form** first. On a Hodge fibre its harmonic projection is pure $(l,l)$ and Kähler harmonic projection preserves type and agrees there with Dolbeault harmonic projection. The indicated components therefore have zero projection even though an individual component need not yet be closed. Their limits are $\bar\partial$-closed, so their classes vanish. Removing $B$ from the first three tests is triangular, starting with $p=0$. Now $a\in K_F$, and $ia$ is a nonzero **fixed** class still satisfying all equations, contradicting (1). This establishes $K_t=0$ on the required real fibres.

## 2. Algebraic characters and extension from the real slice

Choose once $n>0$ with $nB$ integral modulo torsion. At a real projective fibre just obtained, choose a smooth line with connection of curvature $nb/\lambda$; choose an integral lift and correct the connection by a one-form. On the $n$-fold graded tensor power tensored by this line the Dolbeault square is zero. The symmetric group acts by graded permutations of the first $n$ factors. Its $n$-cycle splits this flat model into smooth eigenbundles with flat Dolbeault superconnections. No real structure on the line is needed.

These summands have algebraic topological characters. [Bondal–Rosly, Theorem 3.7 and §4.8](https://arxiv.org/pdf/2211.11112#page=9) identify the **homotopy category** of these models on a compact complex manifold with the derived category of analytic modules with bounded coherent cohomology. On a smooth projective fibre [Serre, GAGA, Proposition 10 and Theorems 1–3, pp. 17, 19–20](https://www.numdam.org/article/AIF_1956__6__1_0.pdf#page=18) suffice: bundle resolutions and coherent cohomology comparison give full faithfulness for perfect complexes, and algebraizing coherent cohomology sheaves and lifting the connecting maps in truncation triangles gives essential surjectivity here. Algebraic coherent sheaves have finite bundle resolutions by projectivity and regularity. Reduce the homotopy equivalence to the algebraic resolution's Dolbeault model modulo positive antiholomorphic forms. This gives a homotopy equivalence of smooth complexes, hence equality of alternating topological classes. One is not assuming that each smooth bundle term itself became holomorphic.

For the eigensummands $E_\zeta$, the cyclic supertrace of the tensor of an even grading-preserving curvature exponential $T$ is $\operatorname{str}(T^n)$: in degree $q$ the two signs multiply to $(-1)^{nq+(n-1)q^2}=(-1)^q$. Thus
\[
 \sum_{\zeta^n=1}\zeta\operatorname{ch}(E_\zeta)=e^{nB}\sum_j n^j\operatorname{ch}_j(F)=\sum_l n^l w_l.
\]
Conjugating a cycle to its coprime powers by permutations identifies all eigenobjects of each exact order $d\mid n$ (units modulo $n$ surject onto units modulo $d$ by prime powers and CRT). The primitive roots of order $d$ sum to $\mu(d)$ by Möbius inversion. Consequently the right side is the character of **one algebraic $K_0$ class** $\sum_{d\mid n}\mu(d)[E_{\zeta_d}]$ with $\zeta_d$ primitive. This works in rank zero. It does not provide a bundle or derived object with some independently specified cohomological placement or with character $w$ itself.

Here is an alternative to assertions about analytic Chow families or cycle-class continuity on singular Hilbert spaces. Spread **that $K_0$ assertion** for the flat section $u=\sum_l n^l w_l$ with fixed $n$.

* On a small connected complex ball $U$ in the specified smooth germ embed the holomorphic family in $U\times\mathbf P^N$. Its Hilbert polynomial is constant: for each twist the Euler characteristic is the index of the Dolbeault operator, locally constant under smooth perturbation on fixed Sobolev spaces. Let $S$ be the smooth-fibre open of the algebraic Hilbert scheme with that polynomial (the base $S$ need not be smooth). The classifying map $U\to S^{an}$ is holomorphic. Indeed for $m$ uniformly large the Hilbert scheme embeds in the Grassmannian by the quotient on degree-$m$ equations, of constant dimension $P(m)$. Choose $P(m)$ points of the central fibre whose evaluations span the dual quotient, possible because the fibre is reduced. Extend them to local holomorphic sections by submersivity, trivializing $\mathcal O(m)$ there. Their evaluation matrix keeps full rank and its kernel equals the space of vanishing degree-$m$ equations by dimension. This gives the holomorphic Grassmannian map; it factors through the Hilbert scheme since the source is reduced. Pullback of the universal family gives the original embedded family, since both are smooth over $U$ with the same points. For the projective Quot/Hilbert theorem and Grassmannian construction see [Grothendieck, Bourbaki 221, Theorem 3.2 and Lemma 3.3](https://www.numdam.org/article/SB_1960-1961__6__249_0.pdf#page=13): the increasing regularity opens cover, hence one suffices by quasi-compactness, and the immersion is closed by projectivity. See also [Nitsure, §5](https://arxiv.org/pdf/math/0504590).
* Over $S$ take pairs of relative Quot schemes of sums of negative twists on the universal family, with fixed polynomials, and form their fibre product $T$. These countably many choices suffice: every algebraic $K_0$ class of a fibre is a difference of two coherent sheaves, each a quotient of this kind. Each $T$ is projective over $S$. The two universal quotients are flat over $T$ on the pulled-back smooth family $Y_T\to T$.
* Each such quotient has a finite algebraic bundle resolution on $Y_T$ **even if $T$ is singular**. The total space is quasi-projective, so successively take bundle surjections. Kernels stay $T$-flat and formation commutes with base change. The fourth syzygy is locally free on each fibre by regularity in dimension four. Lift a local fibre basis at a point and use Nakayama to obtain a surjection there; flatness of the syzygy makes the reduction of its kernel zero, so a second Nakayama gives freeness. Thus the alternating bundle characters restrict to the desired fibre characters after any analytic parameter pullback.
* Pull $T^{an}$ back to $U$ and take its reduction. Equality of the difference character with $u$ is open and closed: in the differentiable trivialization over $U$, restrictions of a continuous vector bundle on the product with the compact fibre have locally constant topological class. For instance extend the identity from a parameter slice locally in frames and patch by a partition of unity; compactness keeps the resulting comparison invertible nearby. The equality locus is therefore a closed analytic subspace proper over $U$. Its image is closed analytic by [Remmert's proper mapping theorem, as stated and proved in Grauert, §7 Satz 1, p. 60](https://www.numdam.org/article/PMIHES_1960__5__5_0.pdf#page=59). This uses properness **over the ball**, not compactness of the ball.

These images cover a real neighbourhood in the fixed slice, by the preceding tensor argument. Baire gives one image containing a relatively open part of that slice. The antiholomorphic involution is ordinary conjugation in suitable local coordinates: start with coordinates whose differentials are real on the fixed tangent and average with their conjugate pullbacks. A holomorphic function vanishing on a real open in these coordinates vanishes locally by its power series. Thus this image contains a complex open and is all of connected $U$. Each $w_l=n^{-l}\operatorname{ch}_l$ of a fibrewise virtual class is algebraic with rational coefficients. For a global flat $w$ on a connected complex manifold with locally projective family, propagate the same $u$ along overlapping balls, now applying Baire on a **complex open** in each overlap. This proves in particular the connected smooth algebraic base assertion without global cycles or a global $B$. If the full-dimensional real-open hypothesis was imposed only inside a proper subgerm, this argument concerns that germ, not arbitrary transverse directions.

## 3. The real Serre form and a linear lift without spin conventions

Assume henceforth $X$ connected with $K_X\simeq\mathcal O_X$. The antilinear involution on the one-dimensional space of holomorphic volume forms has a fixed nonzero vector $\Omega$, so $c^*\Omega=\bar\Omega$. The real dimension-eight orientation is preserved by $c$ (the sign is $(-1)^4$). Hence
\[
 Q(Ca,Cb)=\overline{Q(a,b)},\qquad Q(a,b)=\int_X\Omega\wedge\operatorname{tr}(ab).
\]
The form is symmetric by graded cyclicity and perfect by Serre duality, and its fixed-real restriction is perfect since that real form complexifies to the whole space. Pairing $H^4(\mathcal O_X)$ with $\Omega$ identifies the one-dimensional target with $\mathbf C$. Thus (1) is precisely definiteness on $K_F^C$, allowing either sign and the zero space. For a disconnected fourfold one must retain the vector-valued test unless extra hypotheses are given: contributions to one scalar integral could cancel.

First suppose $F=V$ is a bundle. Choose invariant Hermitian metrics and conformally rescale the tangent metric to make $|\Omega|=1$ pointwise. This auxiliary metric need not be Kähler. In a unitary coframe $\Omega\wedge\bar\Omega$ is the positive Riemannian volume (the sign is $(-1)^6(-i)^4=+1$). Write $d=\bar\partial_{\operatorname{End}V}$ in this section. Define the antilinear complement $J_p$ by
\[
  \operatorname{tr}(u\wedge J_p v)=\langle u,v\rangle\bar\Omega,
\]
with the Hermitian metric linear in the first variable. This is signed complementary exterior basis times matrix adjoint. It commutes with $C$, and $J_{4-p}J_p=(-1)^{p(4-p)}$. By integration by parts against $\Omega$, on inputs of degree $p+1$,
\[
 J_p d^*=(-1)^{p+1}dJ_{p+1};\qquad
 J_{p+1}d=(-1)^{p+1}d^*J_p
\]
(the second identity follows from the first at $3-p$ and the square rule). In fact the first identity is just moving $d$ in $\int\Omega\operatorname{tr}(du\wedge J_{p+1}v)$ across a degree-$p$ form. Also $C$ commutes with $d,d^*$.

It follows directly that
\[
 T_p=t_p J_p C,\qquad t_p=-(-1)^{p(p+1)/2},\qquad(t_0,\ldots,t_4)=(-,+,+,-,-)
\]
is complex-linear, satisfies $T^2=1$, preserves parity and interchanges $d$ and $d^*$ by intertwining. In particular it acts on the two-term elliptic operator $\sqrt2(d+d^*)^{\rm even\to odd}$; the cokernel identifies equivariantly with the odd harmonic space. It is **not** an action preserving individual Dolbeault degrees. In the harmonic supertrace only degree two remains. There $T_2=J_2 C$ and, on the fixed real harmonic space, $Q(u,v)=(u,J_2v)_{L^2}$. The involution $J_2$ gives positive and negative subspaces according to its eigenvalues. The complex trace of $T_2$ is the trace on that real form. Hence the equivariant index at the nonidentity element equals $\operatorname{sign}Q_V$, with no factor two.

## 4. Localization with all signs and the degree-four twist

Set $L=X^c$, $N=N_{L/X}$. The fixed locus of the isometry is smooth by equivariant exponential charts. At a fixed point the real tangent splits into the $+1$ eigenspace $TL$ and $-1$ eigenspace $N=I TL$, where $I$ is the complex structure. Thus $TL$ is a totally real four-plane. The restriction $\Omega|_{TL}$ is real and nowhere zero; **every component is orientable**, with the orientation it prescribes. Concatenating an oriented frame $e_1,\dots,e_4$ and $Ie_1,\dots,Ie_4$ agrees with complex orientation since $(-1)^6=1$. No assumption on $w_2(TL)$ is involved. Nonorientable real bundles of coefficients or auxiliary nonorientable blowups are not oriented integration domains in this formula.

Use [Atiyah–Segal, *The Index of Elliptic Operators II*, (2.11)–Theorem (2.12), pp. 539–540](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/as2.pdf#page=11). For our cyclic group and symbol $\sigma$ it gives the ordinary topological index on $TL$ of
\[
 \frac{\sigma|_{TL}(c)}{\lambda_{-1}(N_{\mathbf C})(c)}.
\]
Here evaluation subtracts the negative from the positive eigensymbol; the denominator is $\sum_k\Lambda^k N_{\mathbf C}$ since $c$ acts by $-1$ on $N$. If $L$ is empty, the index vanishes.

**Restricted numerator.** At $L$ identify $T^*L\otimes\mathbf C$ with the $(0,1)$ covectors by $e^j\mapsto\sqrt2(e^j)^{0,1}$, extending $e^j$ by zero on $N$. For an oriented orthonormal frame these are $C$-real and their wedge is $\bar\Omega$. Thus the tangential Clifford symbol is the exterior de Rham symbol $i(\varepsilon(\xi)-\iota_{\xi^\sharp})$ and the lift on exterior forms is $S_p=t_p *_L$ with complex-linear Hodge star. On the coefficient it is transpose in a real orthonormal frame, since adjoint follows conjugation. These identifications are intrinsic. As a spin-convention check, the ordered product of the four imaginary generators $i(\varepsilon_j+\iota_j)$ acts on a basis indexed by $A$ with sign $(-1)^{\sum_{j\in A}(4-j)}$ on the complement. Relative to $*_L$ this is $(-1)^{p(p+1)/2}$, so the chosen $S$ is indeed **minus** that product. [Wermelinger, (2.8), (2.10)](https://homeweb.unifr.ch/dessaia/pub/Wermelinger_PhD_Version_13Dez2021.pdf#page=26) leaves a lift-dependent sign in the formula; the following computation fixes it without invoking a normal spin bundle.

Let $P=(-1)^{\deg}$ be parity. $S$ commutes with tangential Clifford multiplication. Evaluating the parity-graded symbol at $S$ keeps the $S=+1$ block and **reverses the grading** of the $S=-1$ block: the reverse Clifford map represents the negative class, being the inverse on the unit sphere up to a scalar. Thus the resulting grading is
\[
 (PS)_p=-(-1)^{p(p-1)/2}*_L=i^{p(p-1)+2}*_L.
\]
This is exactly the ordinary signature grading, positive star in middle degree, in [Atiyah–Singer, *The Index of Elliptic Operators III*, §6, pp. 575–577](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/as3.pdf#page=31). In particular the numerator is the signature symbol times the evaluated coefficient. The sign is fixed on **each** component by the frame with $\Omega|_L>0$.

Write $U=V|_L$. It is the complexification of the real fixed bundle, which need not be orientable. Its real metric gives a complex **bilinear** identification $U^*\simeq U$, so transpose corresponds globally to the flip. Its evaluated virtual coefficient is $\operatorname{Sym}^2U-\Lambda^2U$. For formal roots $y_i$ its character is
\[
 \sum_i e^{2y_i}=r+2c_1(U)+4\operatorname{ch}_2(U)+\cdots,
\]
where $r=\operatorname{rk}V$ and $c_1(U)=0$ rationally by self-duality. This is not $\operatorname{ch}(\operatorname{End}V)$.

**Density.** Write $\pm x_1,\pm x_2$ for the roots of $TL_{\mathbf C}\simeq N_{\mathbf C}$. The **full** signature density is [Atiyah–Singer III, (6.3)–(6.4), p. 577](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/as3.pdf#page=33), $\prod_j x_j/\tanh(x_j/2)$. Twisting the symbol by a class pulled back from the base multiplies the density by its Chern character by multiplicativity and the Thom projection formula. This applies linearly to the evaluated quotient. Replacing the density by the stable $L$-polynomial with constant 1 would preserve the untwisted top term but give a **wrong** degree-four twist. The density divided by the normal character is
\[
 \frac{\prod_j x_j/\tanh(x_j/2)}{\prod_j(1+e^{x_j})(1+e^{-x_j})}
 =\frac14\prod_j\frac{x_j}{\sinh x_j}
 =\frac14-\frac{p_1(TL)}{24}\quad\text{through degree four}.
\]
Equivalently the numerator starts $4+p_1/3$ and the denominator $16+4p_1$. Since $T^{1,0}X|_L\simeq TL_{\mathbf C}$, $c_2(X)|_L=-p_1(TL)$. Multiplying out yields
\[
 \boxed{\operatorname{sign}Q_V=\int_L\left(\operatorname{ch}_2(V)+\frac{r}{24}c_2(X)\right).}
\]
The class is the degree-four part of $\sqrt{\operatorname{td}_X}\operatorname{ch}(V)$ because $c_1(X)=0$. Multiplying this Mukai class by $e^B$ does not change the integral either: $B|_L=-B|_L=0$ rationally. Negating $\Omega$ reverses both the form and all prescribed component orientations.

## 5. Complexes, shifts and an independent nonflat sign check

Filter the total Dolbeault endomorphism complex decreasingly by internal degree $r=j-i$. Integration of $\Omega$ times supertrace is a filtered pairing to degree four with target filtration concentrated at zero. It vanishes on products of filtration indices summing to $>0$, and $\langle Du,v\rangle=(-1)^{|u|+1}\langle u,Dv\rangle$ by Stokes and cyclicity. Hence the page pairings couple $(r,q)$ with $(-r,4-q)$, and the same graded adjoint identity holds for each differential by taking filtered representatives. On the first page the groups are $\bigoplus_{j-i=r}H^q(\mathcal Hom(V^i,V^j))$; the pairings are perfect by bundle Serre duality. Perfectness passes to cohomology by finite-dimensional linear algebra, also over the fixed real forms since the conjugation preserves the filtration and taking real forms is exact.

On a page let $B_2$ be the middle boundaries. They are isotropic and their perpendicular in middle degree is the cycles by adjointness and perfectness in degrees one and three. Passing to the next page therefore replaces the middle space by $B_2^\perp/B_2$; the deleted hyperbolic planes have signature zero. At the limit $(\mathrm{Fil}^1 H^2)^\perp=\mathrm{Fil}^0 H^2$ by inclusion and the dimensions of the perfectly paired graded pieces. Thus the total signature equals that of $\operatorname{gr}^0 H^2$, also the signature of the whole associated graded. On the first page the $r\ne0$ parts pair hyperbolically over $\mathbf R$; the real structure preserves each bundle **degree**. At $r=0$ the summand for $V^i$ has the supertrace factor $(-1)^i$. Consequently
\[
 \operatorname{sign}Q_F=\sum_i(-1)^i\operatorname{sign}Q_{V^i}
 =\int_L\left(\operatorname{ch}_2(F)+\frac{\operatorname{rk}F}{24}c_2(X)\right).
\]
In particular this is linear in the alternating bundle class, not in the self-Euler form. A cohomological shift $[k]$ with the shifted real lifts changes the sign by $(-1)^k$: under the endomorphism identification multiply an internal-degree-$r$ entry by $(-1)^{kr}$ to intertwine the differential $(-1)^k d_V$. This is a real dg-algebra identification, and on internal degree zero the new supertrace is $(-1)^k$ times the old. Definiteness as an unsigned test is unchanged. A quaternionic lift squaring to $-1$ would not give the real-frame transpose computation above.

**Check with nonzero twist.** Let $X=S\times\bar S$ for a projective K3 surface with the exchange real structure, volume $z\boxtimes\bar z$, and take $V=p_1^*A\oplus p_2^*\bar A$ for an ample line $A$, with real lift exchanging the two summands. On $L\simeq S$ the orientation is complex, $\operatorname{ch}_2(V)|_L=h^2$ for $h=c_1(A)$, and $\int_L c_2(X)=48$. Formula (2) predicts $4+\int_S h^2$. Directly the exchanged diagonal blocks of second Ext are a complex form plus its conjugate on the fixed space, of real signature zero (multiplying the first block by $i$ and the second by $-i$ negates it). With $W=H^0(S,A)$, Kodaira vanishing and Serre duality give the off-diagonal blocks $W^*\otimes\bar W$ and $W\otimes\bar W^*$. In dual bases normalized by $z$, real vectors have a first matrix $M$ and conjugate exchanged second block. Their trace square is $2\sum_{ij}M_{ij}\overline{M_{ji}}$: symmetric matrices are positive, skew matrices negative, with real signature $2\dim_{\mathbf C}W=4+\int_S h^2$ by K3 Riemann–Roch. This tests the twist, the orientation, and the need not to discard off-diagonal blocks of a decomposition **exchanged** by the real lift. The same bundle in odd cohomological degree gives the negative answer.
