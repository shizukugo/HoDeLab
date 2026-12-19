# A ramified Hilbert-scheme test for the nonnormal cubic of discriminant 316

**Verdict.** I obtain a positive reduction, not a Picard-one example. One can work on a single *central* Hilbert scheme and allow an arbitrarily nonreduced complete intersection there. The test uses the scheme structure of the parameter space, not local complete intersection of the surface. There is also a version using only the quadratic equations at one point. In particular an isolated point with one-dimensional tangent suffices in the Euler-20 case. Surjectivity on tangents to the five-dimensional base is not required: the resulting cover can be ramified.

I give explicit nonempty central Hilbert schemes with the required parity, full primitive marking and positive predicted dimensions. They contain smooth surfaces giving irreducible correspondences of arbitrarily large geometric genus. This does **not** prove that a component has the required local dimension and equations. In fact an easily inflated determinantal presentation fails the dimension test.

## 1. The central test

Use the smooth double plane $(S,h)$, $h^2=2$, of [IX.83b §§1–4](../proofs/ix-nonnormal-hilbert.md), with Picard number **16**. Write $W=h^\perp$ in degree two, $b^3-7b+2=0$, and let $B$ be its integral self-adjoint marking: $Bh=0$, $B|_W=b$, with active signature $(2,5)$ and the two other signatures $(0,7)$. Its symmetric pure middle correspondence on $S^2$ is algebraic, integrally, by the degree-two graph, transpose and divisor corrections there. The field has discriminant 316 (the displayed generator has index two) and is nonnormal. One can instead use the Picard-ten centre in [IX.83a](../proofs/ix-cubic-operator.md). The first choice needs no twisted-kernel integrality assertion.

Let $X=S^{[2]}$, with $2\delta$ the exceptional divisor, and let $B_L$ be defined by $q(B_Lx,y)=\int_X Lxy$ for $L\in H^4(X)$. Write $U=\langle h,\delta\rangle_{\mathbf Q}\subset H^2(X)$; incidence identifies $U^\perp=W$. Consider a surface subscheme $Y\subset X$, $I=I_Y$, with

1. $B_{[Y]}|_W=aI_W+cB|_W$ as maps **into the full degree two**, $a,c\in\mathbf Q$, $c\ne0$;
2. the functional $x\mapsto\int_X\operatorname{ch}_3(I)x$ vanishes on $W$;
3. $[Y]^2$ is odd.

For a smooth surface the second test is simply $\int_Y K_Y x=0$ for $x\in W$, by GRR. Define
\[
 D=\chi(\mathcal O_Y)-\frac{[Y]^2-17}{2}=\frac{20-\chi(I,I)}2.
 \tag{1}
\]
The equality follows from $\chi(\mathcal O_X)=3$, duality and the leading character of $\mathcal O_Y$. We require $D\ge0$.

**Sufficient condition.** At $[Y]$ the central Hilbert scheme of $X$ is a local complete intersection of dimension $D$. No smoothness, reducedness, relative-Hilbert calculation or first-order lifting assumption is needed. Equivalently it suffices to find an irreducible component of dimension $D$ with generically complete-intersection scheme structure, having the prescribed class and characters. At a general point one avoids all other components. In particular a component of this dimension with generic tangent dimension $D+1$ works: at its generic point one has a zero-dimensional local ring of embedding dimension one, hence a hypersurface after completion in a minimal regular ambient, and the complete-intersection locus is open. For $D=0$ this says that an isolated point with local ring $\mathbf C[z]/z^j$, **any** $j\ge1$, works.

**Alternative finite test.** Put $k=\operatorname{ext}^1(I,I)$, $m=k-D$. In $\operatorname{Ext}^1(I,I)$ choose a linear $m$-plane $P$. It suffices that
\[
 u\mapsto u\circ u\quad(u\in P)
 \quad\text{span an }m\text{-space in }\operatorname{Ext}^2(I,I)
 \quad\text{and have no zero in }\mathbf P(P).
 \tag{2}
\]
The last phrase means no nonzero zero of the homogeneous map. These are Yoneda squares, not wedge squares of normal sections. Equivalently one may use the quadratic terms of minimal Hilbert equations restricted to $P$: require precisely $m$ independent quadrics and no projective common zero. For $m=1$ one nonzero square suffices. The tests need not be equivalent when equations start above degree two.

**Conclusion of either test.** The full $b$-action is algebraic on the nearby five-dimensional active period germ of polarized K3s. In particular there are K3s with ample primitive square two, transcendental rank 21 and Hodge field exactly this nonnormal cubic satisfying rational HC on their squares.

This differs from the ordinary reduced surface count. Ordinary contractions of $[Y]$ have rank $21-(7-2)=16$ by [IX.75t §2](../proofs/ix-hilbert-traces.md). The reduced dimension for ideal sheaves from [Bae–Kool–Park, Theorems 1.6–1.7](https://arxiv.org/html/2208.09474v2#S1.SS4) would be $D-1/2$. I do not infer a nonzero ordinary reduced virtual cycle. The extra test from the whole character and the use of the quadratic equation **before** taking the zero scheme are essential.

## 2. The geometric and cohomological ranks

Use the smooth local marked chart of degree-two double planes and restrict to the period quadric in the active seven-space. This is the germ of an algebraic Hodge locus with the tensor recorded: take a local transverse slice of the smooth plane sextic family, record the integral Hodge endomorphism $B$ and use [Cattani–Deligne–Kaplan, Theorem 1.1](https://arxiv.org/pdf/alg-geom/9402009#page=2). Equivalently take the smooth branch with this marked tensor on an étale chart. Local Torelli and the eigenline equation give dimension five. Only the ordinary polarized family of Hilbert squares is used. By (1) of the list, self-adjointness, the period criterion for fourth classes and (2) of the list, **every** component of $\operatorname{ch}(I)$ stays Hodge there.

Write $V=\operatorname{Ext}^2(I,I)$ with its symmetric Serre form $s$ from a volume form. Since $I$ is simple by extension to the double dual, $n=\dim V=\chi(I,I)-2+2k$. The evaluation of $HH^2(X)$ has Serre Gram rank **18**. Here is the check. In the 25-dimensional extended representation of [IX.75 §§2–4](../proofs/ix-hilbert-cubic.md) take the self-adjoint representative of $-v(I)$, translating by a scalar so that the ordinary block is $B_{[Y]}$. The first character is zero and the sixth annihilates $W$, so $W$ is an actual invariant block. Subtract $a$ on the whole space. The eigenvalues on $W$ are the three $c b_i$, each seven times. If another active eigenvector occurred, the rational four-dimensional perpendicular would contain all three roots, leaving just one real eigenvalue $d$. The Euler identity would give
\[
 \chi(I,I)=\tfrac12(8\cdot14 c^2+24d^2/25).
\]
For the concrete integral constructions below $c=-2$. In the general test one may instead see that $|c|\ge1$: the K3 block of $B_{[Y]}$ is integral by unimodularity, hence $a+cb$ is an algebraic integer. Its discriminant is $c^6\,4\cdot316$, so $2|c|^3$ is a positive integer, forcing a rational $c$ to be integral. Thus the displayed value contradicts $\chi\le20$. The geometric multiplicity is seven. The cap rank $25-7$ is the Gram rank by the commutator calculation in IX.75 §4 and [IX.73b §1](ix-one-excess-audit.md): evaluation is adjoint to the three linear Atiyah traces, with the Todd-corrected character in the cap composite. In particular there is an 18-dimensional nondegenerate plane $L$ of actual evaluations. We do not assume that the whole evaluation image is nondegenerate.

Consequently
\[
        \dim L^\perp=n-18=2(k-D)=2m.                       \tag{3}
\]
The negative residual square required by [IX.83b §5](../proofs/ix-nonnormal-hilbert.md) has not been ignored; the preceding argument excludes an extra copy precisely because of that budget.

## 3. Why a nonreduced central complete intersection suffices

Here are the formal details, including how to use all $m$ pairs of residual equations rather than saving just one equation by a height bound. Compare the off-shell calculation in [the square-seed audit §5](ix-seed-ref.md). The argument applies unchanged to a simple coherent sheaf with the same full Gram rank, transported Hodge character and a hull of the specified dimension and complete-intersection type.

Let $R=\mathbf C[[t_1,\ldots,t_5,u_1,\ldots,u_k]]$, with $t$ smooth parameters of the marked germ and $u$ self-deformation coordinates. Resolve $I$ by a bounded holomorphic vector bundle complex with Dolbeault differential including its internal differential denoted by $D_0$. On its graded Dolbeault endomorphisms write $\partial=[D_0,-]$ and choose contraction data $i,p,H$ onto cohomology with $1-ip=\partial H+H\partial$, $Hi=pH=H^2=0$. Extend $D_0$ to a trial relative Dolbeault superconnection $D_t^0$ by smooth trivialization and type projection, identifying form spaces by projection on one-forms and its exterior powers. Take Taylor series and discard conjugate base variables. These operations are fibrewise, so preserve identities. Put $R_t=(D_t^0)^2$, $\partial_t=[D_t^0,-]$. Solve recursively
\[
 M=R_t+(\partial_t-\partial)z+z^2,\qquad z=iu-HM,
 \qquad \kappa=pM\in V\otimes R.
\]
The right hand corrections raise order. For $D'=D_t^0+z$, Bianchi and the contraction identity give
\[
 \eta=(D')^2=\partial z+M=i\kappa+H\partial\eta
       =(1+H(\partial_t-\partial+[z,-]))^{-1}i\kappa .       \tag{4}
\]
Thus all curvature terms are linear combinations of the entries of $\kappa$, on the full formal ring. At $t=0$ the map starts with $u\circ u$.

The central ideal generated by these entries gives the completed Hilbert germ in minimal coordinates. Indeed the Dolbeault endomorphism DGLA governs coherent-sheaf deformations by [Fiorenza–Iacono–Martinengo §8](https://arxiv.org/pdf/0904.1301#page=20). At $t=0$ the condition $Hz=0$ puts Maurer–Cartan solutions in the displayed slice: apply $H$ to their equation. This is a hull since at a small extension a lifted representative can first be gauged to the specified reduction by lifting the gauge, then corrected by an infinitesimal gauge in degree zero to kill $Hz$ (use $H\partial H=H$). The tangent map is the identity. Sheaf deformations of $I$ are ideal deformations here. Over an Artin thickening the flat sheaf is a line off the support and maps to its determinant there; the map extends uniquely by depth two of the determinant across the complement, is injective with flat cokernel by reduction and flatness, and the determinant remains trivial since $H^1(\mathcal O_X)=0$. Locally a perfect resolution exists by lifting a free resolution through the Artin filtration. Trivializations differ only by units. Thus the Hilbert functor represents these deformations; a hull with tangent isomorphism is its completion. Equivalently, a formally smooth map to the completion with isomorphic tangent spaces is an isomorphism by successive infinitesimal lifting.

**Exact equations.** Complete $D'$ to a de Rham superconnection with an ordinary $(1,0)$ connection. Write its curvature $F=\eta+F_1+F_2$ by holomorphic degree. The forms $\operatorname{str} F^j$ represent the Chern–Weil multiples of the flat character even before integrability, by interpolation with an ordinary connection and Bianchi. Pair $\operatorname{str} F^{j+1}$ with smooth closed forms of types $(4-j,2-j)$ for $0\le j\le2$, extending central harmonic representatives, and take the same Taylor series. The integrals vanish by the Hodge assumption. Every contributing term has an $\eta$; the terms with one have $j$ factors $F_1$. Thus (4) gives rows $M_1(t,u)\kappa=0$ whose constant terms span the linear trace functionals since $F_1(0,0)$ represents the Atiyah class. Pairing $\operatorname{str} F^2$ with the volume form gives exactly $\kappa^t Q(t,u)\kappa=0$ with $Q(0,0)=s$ after normalization: only $\operatorname{str}\eta^2$ contributes. For the superconnection signs and Hodge pairing see [IX.73 §1](../proofs/ix-higher-trace.md). No coefficient of a purported flat lift was assumed while forming these identities.

Retain 18 linear rows dual to $L$, eliminating 18 entries by a unit minor. The remaining $2m$ equations $v$ have a symmetric relation with nondegenerate constant form $s|_{L^\perp}$. Over the complete local ring this form can be put into any chosen constant split coordinates: after a constant basis change, take the inverse square root series of the endomorphism defined by the varying form relative to the constant one. It is self-adjoint and congruent to the identity. Thus in any chosen initial hyperbolic basis there are coordinates
\[
                   v=(f,g),\qquad \sum_{i=1}^m f_i g_i=0.       \tag{5}
\]
All changes preserve the generated ideal and may be chosen to have prescribed constant part.

**Selecting half the equations.** Let $J$ be the central ideal in $A=\mathbf C[[u]]$. If the Hilbert germ is a complete intersection of dimension $D$, choose $m$ minimal generators $w_i$ forming a regular sequence and write $v(0,u)=C(u)w$. The constant matrix has rank $m$ by minimality. Its image is isotropic: in $J^2/J^3$ the products $w_iw_j$ for $i\le j$ are a free basis over $A/J$ since $w$ is a regular sequence (equivalently use the Koszul relations twice). The quadratic relation reduced there and then at the closed point gives $C(0)^t Q_{\rm res}(0) C(0)=0$. Hence this image is a maximal isotropic subspace. Choose the initial hyperbolic basis in (5) making projection onto $f$ an isomorphism there. Then $f(0,u)$ generates $J$ by Nakayama and is regular.

Under (2) instead, the quadratic map on $P$ remains the leading map after linear elimination, up to a constant isomorphism on its image. Its $m$ independent components have height $m$ on $P$, so form a regular sequence of quadrics. The degree-four term of (5) makes their image span isotropic by the same independence of pairwise products modulo the cube of their ideal. Use the corresponding hyperbolic basis. The leading forms of $f(0,u)$ restricted to $P$ are a regular sequence, hence the entries themselves cut an isolated point there (their initial ideal contains the quadrics). Thus $f(0,u)$ has height $m$ also in $A$, by adding $k-m$ linear slice equations, and is regular. The argument includes $m=0$ with no equations.

**Koszul conclusion.** The $f_i$ are regular over $R$ because they are regular modulo $t$; extend them by $D$ general central linear parameters $\ell$ so $(t,f,\ell)$ is a system of parameters in the regular ring. Equation (5) is a syzygy of a regular sequence. All such first syzygies are Koszul, so **each $g_i$ belongs to $(f)$**, without any base change or restriction to the reduced scheme. In particular the entire relative obstruction ideal is $(f)$. The ring $R/(f,\ell)$ is finite free of positive rank over $\mathbf C[[t]]$: the special fibre has finite positive length, giving finiteness by completeness and lifting a vector-space basis, and the base parameters are regular on this complete intersection, giving freeness by the local flatness criterion. Its rank is that length, $2^m$ for the slice in (2) by the regular initial quadrics. This last length also follows from the Koszul Hilbert series $(1+z)^m$ of the associated graded ring: a cancellation of initial terms in a combination of a regular sequence is removed by lifting a Koszul syzygy, successively in the order filtration.

The argument uses more than isolation. For instance
\[
 \begin{pmatrix}x^2&xy\\xy&y^2\end{pmatrix}
\]
is isotropic for the determinant form, has isolated zero but spans three dimensions, not two, and generates the non-complete-intersection ideal $(x,y)^2$. For an exact warning about the parity, $(x^2,-t^2,xt)$ satisfies $fg+r^2=0$ and at $t=0$ generates $(x^2)$, but has no zero for $t\ne0$. Dropping an unpaired coordinate in (5) would be invalid. Conversely $(f,g)=(u^j-t,0)$ for $j\ge2$ models precisely why the proof does not ask for first-order lifting. These are equation checks, not geometric examples.

**From formal to algebraic.** On every Artin quotient of the finite free ring, (4) gives a flat superconnection. In local holomorphic relative coordinates the Dolbeault resolution with Taylor coefficients modulo $\bar t$ resolves the analytic Artin family, by induction on its Artin filtration. A small-extension lift of a previous local holomorphic-complex gauge can be made holomorphic again: eliminate the top positive antiholomorphic degree of its square-zero error in the *operator* by the Dolbeault lemma (the next degree in the flatness equation says it is closed), and descend in degree, since the commutator with the central internal differential only affects lower degrees. What remains is a holomorphic free complex with square zero. Reduction is a resolution and the Artin filtration shows it is a resolution of a flat sheaf: for each small extension the new degree-zero cohomology is an extension by the central sheaf tensored with the kernel, with that inclusion given by multiplication. This is the flatness criterion. The degree-zero cohomology sheaves glue canonically. The determinant argument works relatively as well. For details of this Artin comparison see also [the square-seed audit §5](ix-seed-ref.md).

By projective GAGA these give compatible points of the relative Hilbert scheme. An affine chart about the closed point gives a morphism from the spectrum of the finite free ring by taking inverse limits. Hence some algebraic component through that point dominates the marked base (completion of the smooth local base is faithfully flat). The component is proper over the base; the fundamental class agrees with the marked flat class along it by flatness of the universal family, or by restriction to normalizations of connecting curves in a simply connected analytic neighbourhood. Equivalently first trace a multisection on an open, then specialize. The finite formal slice need not give an unramified section.

On a nearby Picard-one fibre the transpose of incidence, multiplication by $[Y]$ on the Hilbert square and incidence give the K3-square map $a+c b$ on $T=W$ by the definition of $B_{[Y]}$. Subtract $a$ times the diagonal and divide by $c$. No isometry chain is being used to create the endomorphism. Very general nearby periods have no extra rational divisor since the quadric spans the active block and no nonzero rational vector of $W$ has zero active component. The Hodge field is then exactly $E=\mathbf Q(b)$: by simplicity it embeds by period evaluation in $\mathbf C$, a larger field would have degree 21 with trivial adjoint, and the period and conjugate could not occupy a one-dimensional character space. Composition and the algebraic outer and divisor projectors give rational square HC as in [IX.75 §7](../proofs/ix-hilbert-cubic.md).

## 4. Nonempty central searches with one smooth high-genus correspondence

Here is one way of fixing actual central data rather than merely prescribing the ranks in (3). In the ordered blowup diagram write $p:\widetilde {S^2}\to S^2$, $q_0:\widetilde {S^2}\to X$, and $\kappa_0=q_{0*}p^*$. Let $\gamma$ be the pure middle tensor of $B$, $\Gamma=\kappa_0\gamma$. On $H^2(S)$ the associated operator of $\Gamma$ is $2B$, its $\delta$ column vanishes, and $\Gamma^2=196$. Indeed incidence pulls back to the sum, $q_0^*\delta$ is the exceptional divisor, its pushed-forward square is $-[\Delta]$, and $\int\gamma[\Delta]=\operatorname{tr}B=0$. Also $q_0^*\Gamma=2p^*\gamma$ and $\gamma^2=98$. In particular $\Gamma h=\Gamma\delta=0$ by duality.

There is an **integral algebraic $K_0(X)$ class** with character exactly $\Gamma$. Lift $\gamma$ to a pure Mukai class on $S^2$ by taking signed structure sheaves of representing surfaces and removing the higher entries: GRR against $1=v(\mathcal O_S)-v(\mathcal O_o)$ on either side gives integral divisor and point entries, removable by exterior products of pure divisor and point vectors as in [IX.83a §7](../proofs/ix-cubic-operator.md). Apply $q_{0*}Lp^*$, the induced object functor on classes. By [IX.91 (4)](ix-mckay-symbol.md), its Mukai vector is $e^{-\delta/2}\Gamma=\Gamma$. Also $\int c_2(X)\Gamma=0$ by the trace formula in IX.75 §2, so removal of the Todd factor changes nothing. This step uses no one-arrow simplicity or rigidity.

Let $P\simeq\mathbf P^2\subset X$ be the plane of scheme fibres of the double plane $S\to\mathbf P^2$. It embeds: the map to $\operatorname{Sym}^2\mathbf P^2$ gives the diagonal embedding on this plane. Its incidence pullback on $x\in H^2(S)$ is the cover pushforward of $x$, hence zero for $x\in W$. It is Lagrangian by absence of two-forms on the plane, so $P^2=\int c_2(\Omega^1_P)=3$. All characters of $\mathcal O_P$ stay Hodge in the double-plane family, and its sixth-character functional annihilates $W$ by GRR. Put $\xi=[\mathcal O_P]+[\Gamma]_K$ using the preceding lift.

Choose a very ample $H$ in the integral span of $h,\delta$ (use the relative ampleness of $-2\delta$ over Hilbert–Chow and a high ample multiple from the symmetric product). Write $\xi=[A]-[C]$ with bundles, and choose a surjection $\mathcal O(-sH)^r\to C$, $s\gg0$, $r\ge2$. If $G$ is $A$ plus its kernel, then $G$ has rank $r$ and class $\xi+r[\mathcal O(-sH)]$. For $l\gg0$ put $F=G((l+s)H)$. The rank-drop locus of $r-1$ general sections has sequence
\[
 0\to\mathcal O_X^{r-1}\to F\to I_Y(rlH)\to0,
 \qquad [Y]=\binom r2 l^2H^2-[P]-\Gamma .                    \tag{6}
\]
Indeed generation makes the universal evaluation submersive in matrix entries; the strata of corank one and at least two have codimensions two and at least six. Generic smoothness and the dimension count give a smooth codimension-two locus with no deeper drop, nonempty by its class. Splitting off the full minor locally proves the sequence. Negative twisting in (6), Serre duality and Serre vanishing give $H^1(I_Y)=0$ for large $l$, so the surface is connected and irreducible. The sequence gives the full character as a combination of powers of $H$ and twists of $\xi$, hence the sixth-character condition by $H\Gamma=0$ and the plane restriction. The operator on $W$ is $\binom r2 l^2 q(H)I_W-2B$ by Fujiki. The square is odd by $P^2=3$, $\Gamma^2=196$ and $H^4=3q(H)^2$ even.

For fixed $G$, RR applied to (6) gives
\[
 \chi(\mathcal O_Y)=\frac{(r-1)r^4-r(r-1)^4}{24}l^4\int_X H^4+O(l^3),
 \qquad D=\frac{r(r-1)}{24}l^4\int_X H^4+O(l^3).
\]
Thus $D$ is positive and $p_g(Y)\ge\chi(\mathcal O_Y)-1$ grows without bound. To get a single surface in the **ordered square**, impose transversality also to the smooth branch divisor of $q_0$ by the same matrix argument on that divisor. The intersection is nonempty since $[Y]\,(2\delta)H$ has positive leading term. Thus $\widehat Y=q_0^{-1}Y$ is a smooth connected double cover, irreducible by simple branching, and has at least the same geometric genus. Its image under $p$ is birational to it. By symmetry the two projections have equal degree $d$ (zero if not dominant). Expanding the incidence product upstairs gives the mixed map on $W$ of this single image as
\[
             (\tbinom r2 l^2 q(H)-d)I_W-2B.
\]
Indeed the two pure terms give $dI$ after division by two, and the two equal mixed terms give the correspondence. The mixed map is nonzero on the period, so both projections are dominant. This is not a correspondence supported on products of curves. At the centre its true transcendental rank is still only six; the other fifteen primitive directions are algebraic. The distinction is exactly the one in [VII.19 §§3–4](../proofs/vii-real-multiplication.md).

## 5. What remains to be found

For any fixed choices above, one may take the Hilbert polynomial from (6), or more generally any polynomial and any connected components with these characters. The central tests use only finite data at a time: local dimension, the number of generators of the ideal in a minimal smooth ambient (equivalently the ordinary lci test), or the quadrics of the local equations after eliminating their linear parts. On a fixed Hilbert scheme the characters are constant on connected components. No assertion about an effective uniform cutoff over all Hilbert polynomials is needed.

There is a reason **not** to mistake the large free presentation for the desired point. Pad the surjection in (6) by $M$ zero columns before choosing the general sections. Then $G=G_0\oplus\mathcal O(-sH)^M$, $r=r_0+M$. For large $M$ and subsequently large $l$, the resulting points necessarily fail the dimension test. In fact put $A'=\mathcal O^{r-1}$. The two-column complex $[A'\to F]$ has cross Exts zero in degrees one through three by high twisting and duality, and $\operatorname{Hom}(F,A')=0$. The three-column endomorphism spectral sequence therefore gives
\[
 n=\operatorname{ext}^2(G,G)+(r-1)^2,
 \qquad k=\dim\operatorname{coker}\{\operatorname{End}(A')\oplus\operatorname{End}(F)\to\operatorname{Hom}(A',F)\}+\operatorname{ext}^1(G,G).
\]
Here $H^2(\mathcal O_X)$ is a line and $H^1(\mathcal O_X)=0$; no second differential reaches the stated entries since the left-column sources vanish. The cokernel embeds as the differential image of varying the matrix in the Hilbert scheme, by the same complex (twist the cokernel by the fixed inverse determinant). Consequently local dimension is at least $k-\operatorname{ext}^1(G,G)$, by the rank theorem on the smooth parameter open. But $\operatorname{ext}^1(G,G)=O(M+1)$ since the repeated line has zero self-first-Ext, whereas $k-D=(n-18)/2$ grows at least quadratically. This proves strict excess for these padded points. Nor do the isolated attachments in [IX.83d §7](../proofs/ix-nonnormal-complex.md) verify a central complete-intersection test: their Euler-20 ideals have positive-dimensional moving families. First-order failure alone would not exclude a ramified branch.

The missing input is an actual point satisfying the indicated central scheme or quadratic test. The gain is a sufficient central *scheme* condition even when the linear trace kernel is arbitrarily large and the ordinary reduced dimension is half-integral. There is no deduction of that condition from RR, smoothness of the individual high-genus surface, or algebraicity at the special Hodge centre.
