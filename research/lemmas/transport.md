# D — Transporting a flat Hodge class: which fibers suffice?

**Status.** Research note, not a solution of the Hodge conjecture. D-1 through D-7 have received informal independent review. The D-BEK boundary qualification is recorded in `../reviews/parallel-review.md`. No novelty claim. All cycle coefficients are rational unless explicitly indicated.

**Main distinction.** Bounded degrees of the *individual supports* on a Zariski-dense set suffice; there is no need to bound coefficients, denominators, or the number of summands. The conclusion can be made over the original base with flat integral total spaces, at the price of losing the original degree bound. At a special fiber one can instead use a finite jet test. Its order depends on the scheme structure of the vertical part of a Hilbert scheme. A family of blown-up planes attains the resulting bound exactly.

## D-0. Setup and the missing implication

Let $S$ be a smooth connected complex quasi-projective variety of dimension $m$, and $f:X\to S$ smooth projective of pure relative dimension $n$. Fix a relative projective embedding, $1\le p\le n$, $r=n-p$, and

$$
V=R^{2p}f^{\rm an}_*\mathbf Q,\qquad b=\operatorname{rank}V,\qquad
\alpha\in H^0(S^{\rm an},V),\qquad \alpha_s\in H^{p,p}(X_s)\text{ for all }s.
$$

In particular this is **one monodromy-invariant section**, not a different Hodge class at each point. Codimension zero is immediate from the connected components; $p>n$ is vacuous. Write

$$
\operatorname{Alg}_s=\operatorname{im}\bigl(CH^p(X_s)_{\mathbf Q}\xrightarrow{\rm cl} V_s\bigr),\qquad
A(\alpha)=\{s:\alpha_s\in\operatorname{Alg}_s\}.
$$

The Hodge locus of this section is already $S$. The difficult step is to get from a point of $A(\alpha)$ to a cycle on the general fiber. A **flat relative representative** here means a finite sum $\sum a_i[Z_i]$, with $Z_i\subset X$ integral closed, flat over $S$ of relative dimension $r$, such that $\sum a_i\,\mathrm{cl}([Z_{i,s}]_r)=\alpha_s$ at every complex point. Brackets with a dimension subscript include generic lengths. This does not require smooth or integral fibers, effectivity, or extending any prescribed representative.

### External inputs and boundaries of their use

- **D-CDK.** [Cattani–Deligne–Kaplan, *On the locus of Hodge classes*, Thm. 1.1, Cors. 1.2–1.3](https://arxiv.org/pdf/alg-geom/9402009) ([published article](https://doi.org/10.2307/2152824)). For a polarized integral variation of weight zero on a nonsingular complex algebraic variety, pairs $(s,u)$ with $u$ integral of type $(0,0)$ and polarization $Q(u,u)\le K$ form an algebraic space of pairs finite over the base (in their terminology, an algebraic variety). The local Hodge germ of a specified class is algebraic in their sense, and the locus where **some determination** of a specified integral flat class on the universal cover is Hodge is closed algebraic. Here use the torsion-free cohomology lattice, twist by $p$, polarize using the relative Lefschetz decomposition and clear denominators. A union over integral classes or norm bounds need only be countable. Neither finiteness of the bounded-norm locus nor its defining equations supply a bound on cycle degrees.
- **D-FP.** Deligne's global invariant cycles theorem and its Hodge lifting consequence, [Voisin, *Hodge loci*, Thms. 5.10–5.11 and Remark 4.3](https://www.cmls.polytechnique.fr/perso/voisin/Articlesweb/hodgeloci.pdf). With a smooth projective compactification $\bar X$ of $X$ in this setup, the invariant part of $V_s$ is the image of $H^{2p}(\bar X,\mathbf Q)$. An invariant Hodge class lifts to a rational Hodge class there, by splitting off the kernel in polarized Hodge structures. Thus for a global flat section Hodge type at one point suffices for Hodge type everywhere. Calling that lift *algebraic* would import the problem. Remark 4.3 gives the standard very-general Hilbert-scheme/finite-monodromy argument.
- **D-BF.** [Buchweitz–Flenner, *A Semiregularity Map for Modules and Applications to Deformations*, Thms. 5.1–5.2, Prop. 8.2](https://utoronto.scholaris.ca/server/api/core/bitstreams/889de97e-dd5d-41c8-9ee7-faab841f2326/content), following [Bloch](https://doi.org/10.1007/BF01390023). In the smooth-germ deformation of a compact complex algebraic manifold, with horizontal Hodge sections as in §5, their subspace theorem for $I=\{p\}$ applies if the central value is $\mathrm{ch}_p(\mathcal O_Z)$ and the corresponding semiregularity component is injective. For a codimension-$p$ local complete intersection this value is $[Z]$ and the map is Bloch's $H^1(Z,N_{Z/X_s})\to H^{p+1}(X_s,\Omega^{p-1}_{X_s})$. The conclusion used here is algebraicity near the point. The sheaf theorem instead uses injectivity on $\operatorname{Ext}^2(E,E)$ and $\mathrm{ch}_p(E)$. For a sum one cannot infer horizontality of each Hodge summand from that of the sum.
- **D-BEK.** [Bloch–Esnault–Kerz, *Deformation of algebraic cycle classes in characteristic zero*, Thm. 1.2, Conj. 1.4, App. A and Prop. B.5](https://api.algebraicgeometry.nl/Article/18566/2014-3-015.pdf). For smooth projective $X/ k[[t]]$, $\operatorname{char}k=0$, assuming Chow–Künneth projectors in every even degree on the generic fiber, their theorem identifies the Hodge-filtration condition on the horizontal lift of $\mathrm{ch}(\xi_1)$ with existence in $(\varprojlim K_0(X_j))\otimes\mathbf Q$ of a lift with the same **special Chern character**, $X_j=X\bmod t^j$. This is not existence in $K_0(X)_{\mathbf Q}$, nor a flat family of subschemes. For a constant family over $\mathbf C[[t]]$ from a smooth projective $Y/\mathbf Q$ of **positive even dimension** with $p_g>0$ (in particular an abelian surface), App. B gives non-surjectivity of that algebraization map. This does not disprove algebraicity of the special character by another lift. The global and infinitesimal variational statements in App. A are compared as **conjectures**.

The following arguments use ordinary geometry of cycles, **not** a converse to D-CDK, a standard conjecture, or the variational Hodge conjecture.

## D-1. Finite degree windows and individual dominant components

**Inputs D-H, D-I, D-R.** For fixed degree and dimension, reduced equidimensional projective schemes have only finitely many Hilbert polynomials: apply [Rossi–Trung–Valla, Thm. 3.4](https://arxiv.org/pdf/math/0407398) to their standard graded coordinate rings over $\mathbf C$ (multiplicity the degree, ring dimension $r+1$). For a projective morphism over a Noetherian base and fixed relative very ample bundle and polynomial, use the projective relative Hilbert scheme, [Nitsure, Thm. 5.1](https://arxiv.org/html/math/0504590v1), with quotient source $\mathcal O_X$. For cycle classes use [Voisin, §1.1.4, Prop. 1.1.18 and the following quasi-projective construction](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/weyllectures.pdf); for flat-fiber intersections see [Stacks 02TB](https://stacks.math.columbia.edu/tag/02TB) and [0FF0](https://stacks.math.columbia.edu/tag/0FF0). For proper holomorphic images use [Demailly, *Complex Analytic and Differential Geometry*, II (8.8), Remmert's theorem](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf).

For $d\ge1$ let $\mathcal P_d$ consist of the Hilbert polynomials of nonempty reduced pure $r$-dimensional subschemes of the ambient projective space of degree $\le d$. Set

$$
H_d=\coprod_{P\in\mathcal P_d}\operatorname{Hilb}^P(X/S),\qquad
c(h)=\mathrm{cl}([Z_h]_r),\qquad
L_d(s)=\operatorname{span}_{\mathbf Q}\{c(h):h\in H_{d,s}(\mathbf C)\}.
$$

Use the **full schemes** for these polynomials, including degenerations. The span equals the span of classes of integral $r$-folds of degree $\le d$: all such supports occur, and each top cycle in the window has positive multiplicities and total degree $\le d$. No assertion of boundedness for arbitrary embedded structures of bounded top degree is needed.

**Class constancy.** On any irreducible parameter variety mapping to $H_d$, the classes $c(h)$ form a section of the pulled-back local system. Indeed, pass to a proper surjective smooth resolution of the parameter variety. On that base the total ambient family is smooth; take the top-dimensional cycle of the pulled-back universal subscheme. Its restriction gives the top cycle on each fiber: successive base parameters cut Cartier divisors regularly on the flat family, also after each cut (D-I). Its Betti class therefore gives the asserted section by smooth proper local triviality. The statement descends since the resolution is a proper surjection, hence a quotient map analytically, and values agree over a given point. This also applies to each entry on a fiber product of Hilbert schemes.

**Orbit lemma.** Let $T\subset H_d$ be irreducible, closed and dominant over $S$. Then its class values over every point are exactly the full parallel transports of any one value. These sets are finite. In fact the étalé space $\mathscr V$ of $V$ is a complex manifold locally a disjoint union of copies of the base. The class map $T_{\rm red}^{\rm an}\to\mathscr V$ is holomorphic and proper: over a compact subset it is closed inside the compact preimage of the projected set. Its image lies in one connected component, is analytic by D-R, and contains an open subset by generic submersivity on the smooth locus of $T_{\rm red}$. It is thus that entire component. A compact fiber maps to a finite subset of a discrete fiber. In particular **any** closed irreducible dominant multisection in $T$ realizes exactly the same class sets, including over exceptional points.

Write $C_d(s)$ for the set of values from all dominant irreducible components of $H_d$, and $M_d(s)=\operatorname{span}_{\mathbf Q} C_d(s)$. It is a finite-monodromy local subsystem: parallel transport permutes a finite generating set. Outside the finite union of the proper closed images of the other components, $L_d=M_d$. Even at an exceptional point, a representation using only classes in $C_d(s)$ transports everywhere; there is **no need for the given tuple of subschemes to deform together**.

## D-2. Bounded spread, countability and trace

Let $A_d=\{s:\alpha_s\in L_d(s)\}$. Then $A_d$ is Zariski closed. For nonzero $\alpha$ it suffices to take products $H_d^{\times_S j}$ with $1\le j\le b$, by discarding linearly dependent generators. On each irreducible component the condition that $\alpha$ belong to the rational span is constant by D-1: a rational relation at one point transports with the **same coefficients**. Take the finite union of images of the components with this property. The projections are projective. For $\alpha=0$ use the empty sum.

For fixed $d$ the following are equivalent:

1. $A_d$ is Zariski dense.
2. $A_d=S$.
3. $\alpha_s\in M_d(s)$ at **one** point, equivalently every point.
4. On a proper surjective generically finite cover of $S$ there is one fixed rational combination of flat Hilbert families in this window realizing the pullback of $\alpha$ everywhere.

Indeed (1) gives (2); evaluate (2) off the proper images in D-1 to get (3), and (3) transports. For (2) to (4), one of the finitely many product components above must dominate; take the closure there of a closed point of its generic fiber and resolve. The relation holds everywhere on it. Assertion (4) implies (2) fiberwise.

For the cover $g:B\to S$ in (4) of generic degree $a$, push the total top cycles forward by $X_B\to X$ and divide the combination by $a$. This gives $z\in CH^p(X)_{\mathbf Q}$. On the dense open where $g$ is finite étale the fiber class is the average over the $a$ sheets, hence $\alpha$. On **all** fibers it is $\mathrm{cl}(i_s^*z)=\alpha_s$: restriction of $\mathrm{cl}(z)$ gives a flat section and $S$ is connected. Here $i_s^*$ is refined restriction, not an assertion of proper set-theoretic intersection with every fiber. D-3 below removes this distinction by changing the representative.

Thus $A(\alpha)=\bigcup_d A_d$. If this set is not contained in any countable union of proper closed subvarieties, some $A_d=S$. This applies to a nonmeagre set in an analytic open ball, a set of positive smooth volume, or an uncountable set on a curve. In particular D-BF with the indicated hypotheses suffices, by Baire category. It also suffices to have algebraicity at **one point generic over a countable algebraically closed field of definition of the embedded family**: the finitely many Hilbert components in each window and their images are defined over that field, since irreducible varieties over an algebraically closed field remain irreducible under extension. No such field of definition for $\alpha$ is needed.

Another single-fiber test: $M_d$ increases and stabilizes at a subsystem $M$ by finite dimensionality. Outside countably many proper closed subsets $\operatorname{Alg}_s=M(s)$, and everywhere $M(s)\subseteq\operatorname{Alg}_s$. The complement is nonempty by Baire. Hence at any fiber of **minimum algebraic rank** $\dim\operatorname{Alg}_s$, algebraicity of $\alpha_s$ implies (3) for some $d$. Minimum *Hodge* rank is not being substituted for minimum algebraic rank. No bound on the stabilization index follows from the rank alone.

## D-3. Removing the cover and obtaining genuinely flat supports

**Proposed moving lemma (unverified).** In D-0, $CH^p(X)_{\mathbf Q}$ is spanned by integral closed subschemes flat over $S$ of relative dimension $n-p$. Their total spaces can be taken normal and Cohen–Macaulay, and their fibers over one prescribed $s_0$ reduced and pure. This is a statement about **signed rational combinations**, not about moving an effective cycle inside a fixed Hilbert scheme.

**Inputs D-K and D-CM.** Use the rational Chern character isomorphism for smooth quasi-projective varieties ([Friedlander, Thm. 4.7](https://dornsife.usc.edu/ericmfriedlander/wp-content/uploads/sites/233/2023/06/lectures4.pdf)), the universal maximal-minor ring over a regular domain ([Bruns–Vetter, *Determinantal Rings*, (2.5), (2.8), (2.10)](https://www.home.uni-osnabrueck.de/wbruns/brunsw/detrings.pdf)), [regular section top Chern class](https://stacks.math.columbia.edu/tag/0FA9), [regular intersection with zero excess](https://stacks.math.columbia.edu/tag/0FBM), [miracle flatness](https://stacks.math.columbia.edu/tag/00R4) and [Serre's normality criterion](https://stacks.math.columbia.edu/tag/031S).

**Proof.** Work componentwise on the smooth total space. It suffices by D-K to realize $\mathrm{ch}_p(E)$ for vector bundles. The coefficient of $k$ in the polynomial $c_p(E^{\oplus k})$ equals

$$
[t^p]\log c_t(E)=(-1)^{p-1}(p-1)!\,\mathrm{ch}_p(E)
$$

by the splitting principle. Interpolation reduces to $c_p(G)$; ranks below $p$ give zero. For an absolute very ample $A$ on $X$, $c_p(G\otimes A^l)$ is polynomial in $l$ of degree at most $p$, again by splitting. Interpolate at $p+1$ sufficiently large integers. It remains to treat $F=G\otimes A^l$ for all large $l$.

Put $a=\operatorname{rk}F$, $h=a-p+1$, $N=m+1$. Choose a finite-dimensional section space $W$ of $F$ surjecting onto the fibers at **any $N$ distinct points simultaneously**. Indeed choose finitely many generators of $G\otimes A^{l_0}$ for $l_0$ large by ampleness. Multiply by products of hyperplanes separating a given point from each of the other $N-1$ points, padding by hyperplanes avoiding it. The span of all such products with the generators is finite dimensional for fixed $l\ge l_0+N-1$. Take $P=W^h$, and let $D_\sigma$ be the maximal-minor scheme of $\sigma:\mathcal O_X^h\to F$ for $\sigma\in P$.

*Avoiding excess dimension simultaneously.* Set $j=n-p+1\ge1$. Let $\Lambda$ parametrize $N$ ordered blocks of $j$ ambient hyperplanes each. Consider $(\sigma,s,\lambda,x_1,\ldots,x_N)$ with distinct $x_i\in X_s$, each on its own block of hyperplanes and in $D_\sigma$. The dimension is at most

$$
\dim P+\dim\Lambda+m+Nn-Nj-Np=\dim P+\dim\Lambda+m-N.
$$

For fixed distinct points the hyperplane constraints are independent between blocks and the $N$ matrix rank drops have codimension $Np$ by the evaluation property. If $\dim D_{\sigma,s}\ge j$, general blocks meet a projective component of dimension at least $j$ in points that can be chosen distinct: successive general blocks avoid the finitely many previously chosen points. Thus over each bad pair $(\sigma,s)$ the incidence has fiber dimension at least $\dim\Lambda$. Its bad pairs project into a subset of $P$ of dimension at most $\dim P-1$. For general $\sigma$, **every** fiber has dimension at most $n-p$.

*Flatness and class.* On the total vector bundle $\pi:\mathcal E=\operatorname{Hom}(\mathcal O^h,F)\to X$ the universal rank-drop scheme $D$ is integral Cohen–Macaulay of codimension $p$ by D-CM, locally the generic matrix case. Its intersection with the graph of $\sigma$ is cut on $D$ by $ah$ equations. The preceding bound gives total dimension at most $m+n-p$, so wherever nonempty these equations have full height by the height theorem and form a regular sequence in the Cohen–Macaulay local rings. The same argument on each closed fiber works over $X_s$. Hence $D_\sigma$ and its nonempty fibers are Cohen–Macaulay of the expected pure dimensions. At closed points the local dimensions add, so miracle flatness applies; flatness everywhere follows by generization.

For clarity, $[D]=\pi^*c_p(F)$: on $\mathcal E\times\mathbf P^{h-1}$ impose that the chosen line lies in the kernel. This is a vector subbundle over $X\times\mathbf P^{h-1}$, the regular zero scheme of the tautological evaluation with values in $\pi^*F\otimes\mathcal O(1)$ (pullbacks understood). It maps properly and birationally onto $D$ by the rank-$h-1$ stratum. Pushing its top Chern class down takes the coefficient of $c_1(\mathcal O(1))^{h-1}$, namely $\pi^*c_{a-h+1}(F)$. The regular graph intersection just proved has zero excess, so $[D_\sigma]=c_p(F)$ in Chow.

*Integral components.* We can simultaneously require transversality to all matrix rank strata on $X$ and on $X_{s_0}$, **not** on every fiber. Indeed evaluation on either space times $P$ is a smooth surjective vector-bundle map onto the matrix bundle. The rank-$k$ incidence is smooth of codimension $(a-k)(h-k)$; generic smoothness in characteristic zero for its projection to $P$ gives smooth strata of the expected dimensions or empty strata for general $\sigma$. Thus $D_\sigma$ is smooth along the rank-$h-1$ stratum, and the smaller ranks, if any, have ambient codimension at least $2(p+1)$. The same holds on $X_{s_0}$. Cohen–Macaulay plus regularity in codimension one gives normality in both cases. The integral components of the total scheme are disjoint open and closed, hence individually flat, with reduced pure fibers at $s_0$. A nonempty component surjects by openness and properness. This proves the lemma. $\square$

**Consequence.** For the fixed section the following are equivalent: algebraicity on all fibers; algebraicity on a set not covered by countably many proper closed subvarieties; $A_d=S$ for some $d$; being the restriction of a class in $CH^p(X)_{\mathbf Q}$; having a flat relative representative on $S$. Use D-2, then D-3, then take fibers. There is no preservation of the input Hilbert polynomials in the moving step.

## D-4. A scheme-theoretic obstruction and a finite special-fiber test

Assume $m>0$, fix $s\in U=\operatorname{Spec}R\subset S$ affine open, and restrict $H_d$ to $U$. Remove the union of all dominant components, leaving an **open subscheme** $W_d$ with its nilpotents. Define

$$
I_d=\ker\bigl(R\longrightarrow\Gamma(W_d,\mathcal O_{W_d})\bigr).
$$

This is nonzero: the finitely many nondominant components have proper closed images, so a nonzero function vanishing there pulls back to a nilpotent on $W_d$, of bounded exponent by quasi-compactness. If $W_d$ is empty use $I_d=R$. If $\alpha\notin M_d$ (meaning its value lies outside this subsystem), every representation at a point in $A_d$ needs at least one point of $W_d$. In particular $A_d\cap U\subset V(I_d)$. The ideal is independent of $\alpha$ and uses **single Hilbert factors**, not products.

It can be obtained from finite affine presentations without decomposing the cohomology or tracking monodromy. On a chart $\operatorname{Spec}B$, $B=R[y]/J$, the ideal $T=\ker(B\to B\otimes_R\operatorname{Frac}R)$ cuts out the schematic closure of the generic fiber; its underlying set is the union of dominant components there. To form $T$, clear denominators of a monic Gröbner basis over $\operatorname{Frac}R$ and its expressions in the original generators, inverting a single nonzero $g\in R$. The standard monomials then give a free $R_g$-basis of $B_g$ by division and independence over the fraction field. Thus $T=(J:g^\infty)/J$. If $z_i$ lift generators of $T$, the vertical open is the union of the principal opens $D(z_i)$. Intersect $(J:z_i^\infty)\cap R$ over all these opens and charts to get $I_d$ (an empty intersection gives $R$). This is a finite algebraic construction given the window and equations, not an algorithm for recognizing an arbitrary Betti class.

Take $0\ne F_d\in I_d$, with order $q_d=\operatorname{ord}_s F_d$ and nonzero initial form $G_d$ in regular local coordinates $x=(x_1,\ldots,x_m)$ at $s$. One may minimize the order over generators of $I_d$. Choose $v_d\ne0$ with $G_d(v_d)\ne0$. A jet of order $L$ means a map from $\operatorname{Spec}\mathbf C[u]/(u^{L+1})$. A **Hilbert lift** is a flat embedded subscheme over this jet, in the specified polynomial window, not just a lift of its Chern character.

**D-4a (escape test).** Suppose $\alpha_s$ is a rational sum of top-cycle classes of special subschemes in the window, each admitting a Hilbert lift on a base jet

$$
x=v u^e+O(u^{e+1}),\qquad e\ge1,\quad G_d(v)\ne0,\quad L\ge\max(e,e q_d).
$$

The jets and the $e$'s may differ between summands. Then $\alpha\in M_d$, hence $A_d=S$ and D-3 applies. Indeed a jet centered in $W_d$ factors through that open, so the pullback of $F_d$ would be zero. Its term $G_d(v)u^{e q_d}$ survives, a contradiction. If $q_d=0$, the point alone suffices. This proves the test without passing from a formal $K$-class to a Hilbert point.

**D-4b (exact unbounded-window criterion).** Fix $s$ once and for all. For each $d$ choose $F_d,v_d$ as above. Let $J_d(s)$ be the rational span of special classes admitting lifts along the **single** jet $x=v_d u$ of order $q_d$ (the point if $q_d=0$). The jet exists since the completed local ring is a power series ring. Then

$$
\alpha\text{ has a flat relative representative on }S
\quad\Longleftrightarrow\quad
\exists d:\ \alpha_s\in J_d(s).
$$

The reverse implication is D-4a. Conversely apply D-3 with $s_0=s$ to the global Chow class. Each resulting flat total space has reduced pure special fiber, so its polynomial is in $\mathcal P_d$ for all sufficiently large $d$; restrict the actual families to the specified jet. In particular an order bound depending on the **current** window can suffice even when the supports used to reach larger orders change. There is no assertion that some $d$ passes just because $\alpha_s$ is algebraic.

### D-4c. Fixed window, allowing ramification

One can also recover $C_d(s)$ itself by finite jets, **up to changing a subscheme without changing its class**. For a finite affine chart cover as above put

$$
B_d=\max\left(1,\ \max_{\rm charts}\prod_{f\in\text{chosen generators of }J}\max(1,\deg_y f)\right)
$$

(omit zero equations). The classes obtained by the jets in D-4a with $v=v_d$, $1\le e\le B_d$, $L=e\max(1,q_d)$ are exactly $C_d(s)$. Containment follows from the escape argument, for each summand separately.

For the other inclusion, choose for each dominant component a closed point of its generic fiber of degree at most $B_d$. Here is the bound: over the infinite field $\mathbf C(S)$, in a chart meeting the component's generic point, intersect affine space successively with the equations. On a component not contained in the next hypersurface of degree $a$, the sum of the degrees of the resulting components is at most $a$ times its degree (projective closure and the hypersurface Hilbert-polynomial difference); retain contained components unchanged. This bounds every component's degree by the displayed product. General complementary linear sections defined over this field avoid the boundary at infinity and yield a nonempty zero-cycle of that degree, hence a closed point of at most that degree.

Its closure is a proper multisection with the same orbit of values by D-1. Over a common dense open $U^\circ$ the chosen multisections are finite étale. Use an algebraic curve germ through $s$ obtained in étale coordinates by $x=v_d t+w t^2$, with generic point in $U^\circ$. Indeed for a nonzero local equation vanishing on the complement, of order $a$, the coefficient of $t^{2a}$ has top $w$-degree term its initial form at $w$, so general $w$ works. Pull the multisection back over the good part of the curve, close and normalize the dominating branches. They are proper quasi-finite over the smooth curve, hence [finite](https://stacks.math.columbia.edu/tag/02LS), of total degree at most $B_d$. Any desired orbit value at $s$ is realized on one such branch: trivialize $V$ on a small ball, take nearby good curve points with this transported value on the multisection, and use properness and local constancy to pass to a limit. On the completed branch $t=u^e$ after absorbing a unit by an $e$-th root; $e\le B_d$ by the [DVR degree inequality](https://stacks.math.columbia.edu/tag/09E5). Truncate the resulting Hilbert arc. This proves the assertion; it does not produce a lift through an arbitrarily prescribed Hilbert point.

## D-5. Weighted sampling on the affine line

For $S=U=\mathbf A^1$ take the monic generator $F_d$ of $I_d$. At distinct points $s\in P$ of a finite sample suppose we have representations of a nonzero $\alpha_s$ in the window. Give a plain sample weight $1$; if each term has a Hilbert lift of order $L_i$ along a jet of base order $1\le e_i\le L_i$, give it weight

$$
w_s=1+\left\lfloor\min_i L_i/e_i\right\rfloor .
$$

Then

$$
\alpha\notin M_d\quad\Longrightarrow\quad \sum_{s\in P}w_s\le\deg F_d.
$$

At each sample some term must be centered in $W_d$. Its jet annihilates $F_d$, so $e_i\operatorname{ord}_s F_d>L_i$; a plain sample just forces a root. Sum the multiplicities. Thus exceeding this bound **once** suffices for global transport. A bound on the polarization norm alone does not give these weights or the polynomial.

## D-6. Exact failure at the threshold: a flat Hodge class, honest obstructed jets

Take any nonconstant $P(t)\in\mathbf C[t]$. Blow up $\mathbf P^2\times\mathbf A^1$ at the three disjoint sections

$$
(1:0:0),\qquad(0:1:0),\qquad(1:1:P(t)).
$$

The family is smooth projective (locally the blow-up along a coordinate section). With $H$ the plane class and $E_i$ the exceptional divisors, use $L=4H-\sum E_i$. This embeds the family by the graph of the three pencils through the sections followed by Segre: each individual graph is a blow-up, and the centers are disjoint. Set $\alpha=H-\sum E_i$, a global flat divisor class. In degree window $d=1$ the only curves are the exceptional lines and, precisely at roots, the strict transform $\ell$ of $z=0$. Indeed a nonexceptional integral plane transform of degree $a$ and multiplicities $b_i\le a$ has $L$-degree $4a-\sum b_i\ge a$; equality to $1$ requires a line through all three points. Thus $\alpha\notin M_1$, and $A_1$ is the root set. The unrestricted class is algebraic everywhere, for example by the displayed difference of divisors.

In fact $I_1=(P)$. The Hilbert polynomial in the window is $k+1$ and its geometric points are lines: a degree-one top cycle is a line and any additional zero-dimensional structure would increase the constant term. The exceptional lines are on dominating sections; $W_1$ is supported just at the isolated $\ell$'s. Compute its local functor over a local Artin $\mathbf C$-algebra $A$ with residue $\mathbf C$. In any flat deformation of $\ell$, the global functions on the deformed line equal $A$, by flatness and $H^0(\mathcal O_\ell)=\mathbf C$, $H^1(\mathcal O_\ell)=0$ (induct over small extensions). Each pencil projection is constant over $A$: the special image lies in an affine chart and functions come from $A$. Hence the deformation embeds in the plane in the intersection of the three specified pencil lines. It equals the first line by Nakayama applied to the kernel of the restriction to the deformation, using flatness and equality on the special fiber. The other two lines must coincide with it. The first two centers force $z=0$, so the only condition is $P(t)=0$ in $A$, and conversely this gives the unique deformation in the graph. The Artinian local rings therefore have the root multiplicities of $P$ with precisely that base parameter. This proves the ideal claim.

A root of multiplicity $a$ supplies an unramified jet of order $a-1$ and no such jet of order $a$ through $\ell$. Taking all roots attains equality in D-5. Taking $P=t^a$ with $a$ arbitrarily large defeats a family-independent fixed order, even at degree one. Discarding nilpotents would replace $t^a$ by $t$ and give a false test. Allowing base order $e$ without normalizing the jet length likewise gives spurious long jets. In two base variables one can take $P=t$ independent of the other variable: arbitrarily long lifts along $t=0$ do not imply dominance.

## D-7. Dense special fibers with no generic representative avoiding a divisor

This tests a different tempting inference: that a dense set of highly economical **rational** representatives with a fixed support restriction should spread. The geometry is that of Halphen pencils; compare [Cantat–Dolgachev, Prop. 2.2](https://arxiv.org/pdf/1106.0930). Here is a direct calculation including a lower bound for signed combinations.

Let $E\subset\mathbf P^2$ be a smooth cubic with flex origin $o$. Choose $p_1,\ldots,p_8$ independent modulo torsion in the elliptic group (at each step only countably many choices are forbidden). Over $S=E\setminus\{p_1,\ldots,p_8\}$ blow up the eight fixed points and the moving ninth point $t$. Denote the strict transform of the cubic by $C_t$ and its global class by $\alpha=3H-\sum_{i=1}^9 E_i$. Then $C_t^2=0$ and

$$
N_t=\mathcal O_{C_t}(C_t)=\mathcal O_E(3)(-p_1-\cdots-p_8-t)\in\operatorname{Pic}^0(E).
$$

The map $t\mapsto N_t$ is a translate of inversion, with no torsion values lost by removing the eight points. Fix a relatively very ample polarization and write $c=\deg C_t>0$, constant in the family.

**Claim.** A rational divisor representing $\alpha_t$ with support closed in $X_t$ and disjoint from $C_t$ exists exactly when $N_t$ is torsion. For order $a$, the least possible maximum degree of an individual prime support is exactly $ac$.

If such a rational divisor exists, clear its denominators. On the blown-up plane the Picard group is freely generated by $H,E_i$, with nondegenerate intersection matrix, so equality of these divisor classes in rational cohomology after clearing denominators gives linear equivalence to a positive multiple of $C_t$. Restrict to $C_t$ to get torsion. Conversely for order $a$ use

$$
0\to\mathcal O((j-1)C_t)\to\mathcal O(jC_t)\to N_t^j\to0.
$$

For $1\le j<a$ both cohomology groups of $N_t^j$ vanish. Since $H^1(X_t,\mathcal O)=0$, at $j=a$ a unit section on $C_t$ lifts. Its zero divisor is disjoint from $C_t$ and divided by $a$ represents $\alpha_t$.

For the lower bound, every disjoint prime $D\sim bH-\sum m_i E_i$ has $3b=\sum m_i$ and $\sum_{i\le8}m_i p_i+m_9t=0$ in the elliptic group by trivial restriction. Since $t=-\sum_{i\le8}p_i-N_t$ in the group, independence modulo torsion forces every $m_i=m_9$, and then $a\mid m_9$. Thus $D\sim m_9 C_t$ with $m_9>0$ by ampleness. This bounds every support even with signs, and shows the disjoint divisor just constructed is a single prime of degree $ac$.

Torsion is countable and analytically dense in the complex torus. The constrained locus is therefore dense with empty analytic interior; it contains no Zariski open. Even one prime per successful fiber and a fixed Hodge norm do not make the supports bounded. At cutoff $d$ it is finite, with precisely the torsion orders $\le\lfloor d/c\rfloor$. **This is not a counterexample to rational Hodge transport:** the unconstrained $C_t$ works on every fiber. A genuine counterexample with no extra restriction and a nonalgebraic Hodge value would already refute the rational Hodge conjecture.

## D-8. Dependency and error audit

| Claim or attempted inference | Dependencies and verdict |
|---|---|
| Algebraic Hodge locus implies cycle locus | Rejected. D-CDK concerns type and norm; D-FP supplies a cohomology lift. Neither supplies a cycle. |
| One special algebraic value always transports | Not proved. D-BF is a sufficient case with injectivity and horizontal sections. D-BEK does not supply the embedded lifts in D-4. |
| Dense $\bigcup_d A_d$ implies dense $A_d$ for one $d$ | Invalid set-theoretic inference; countably many proper closed sets can be dense. D-7 realizes the failure under an extra constraint. The unrestricted rational implication is not declared false. |
| Bounded-generator transport and trace | D-1 uses D-H/I/R. D-2 uses D-1, finite rank, properness and rational trace; no norm-to-degree or monodromy-triviality assumption on the summands. |
| Trace closure is automatically flat | Rejected. D-3 uses D-K/CM and a separate simultaneous incidence argument; the change of representatives and the restriction $p\le n$ matter. |
| Finite jets detect transport | D-4a uses D-1 and the vertical scheme ideal; D-4b adds D-2/3; D-4c uses D-1, linear slicing and ramification. No compatibility of arbitrarily many infinitesimal $K$-classes is inferred. D-5 is the curve multiplicity bound; D-6 shows sharpness. |

The remaining mathematical obstacle is to force a successful window or an escaping embedded lift from the Hodge condition and a single algebraic value, without semiregularity or prior degree control. Even that variational implication would still require a way to obtain a starting algebraic value for a general Hodge class. None is assumed here.

**中文摘要。** CDK 证明的是霍奇型条件的代数性，不是代数循环的存在。若同一平坦有理类在稠密纤维上能由各个支撑次数一致有界的循环表示，则无需预先控制系数或分母。经迹映射及行列式退化轨迹的移动论证，可在原底空间上得到平坦的有理相对循环。另给出依赖希尔伯特概形垂直部分非约化结构的有限阶判据，并用平面吹起族算出锐界。九点吹起族反驳了附加避开指定除子条件的稠密推广，未反驳有理霍奇猜想。上述推导经过内部独立复核；从单个特殊纤维无条件推广的关键缺口仍在。
