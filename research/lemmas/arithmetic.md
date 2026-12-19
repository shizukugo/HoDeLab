# One comparison, one reduction, and the cost of new cycles (C, E)

**AR-0 · Scope and status.** For a smooth projective complex variety $X$ of dimension $n$ and $0\le p\le n$, write

$$
V=H_B^{2p}(X,\mathbf Q(p)),\qquad
A=\operatorname{im}\bigl(CH^p(X)_{\mathbf Q}\xrightarrow{\mathrm{cl}_B} V\bigr),\qquad
B=V\cap V_{\mathbf C}^{0,0}.
$$

The Tate twist just makes type $(p,p)$ into type $(0,0)$. The question is $A=B$, **over $\mathbf Q$**. AR-2 through AR-6 have received informal independent review with the prime-component qualification in AR-5. They are not a novelty claim or a solution of the Hodge conjecture. The recent preprints in AR-P are not inputs to any proof here.

**Main finding.** One comparison in characteristic zero suffices if it sees an algebraic cycle span there. A single *finite-field* fiber can also suffice, even with a congruence instead of equality, if one controls degrees and excludes specified vertical Hilbert components. For a Weil determinant space it suffices to detect a single nonzero projection. The degree risk is real: on one fixed elliptic square the two new directions at inert primes first appear at product-polarization degree exactly $\lceil\sqrt{q+1}\rceil$, where $q$ is the residue prime.

**中文摘要。** 特征零中，只要一个 $\ell$ 进实现落在同一几何纤维的代数循环张成空间内，有理 Betti 类就可下降。有限域上的 Tate 类不能直接这样处理。本文给出一个带次数界、排除垂直 Hilbert 分支的单纤维判据；对 Weil 行列式空间，只需检出一个非零投影。椭圆曲线自积的计算显示，新方向所需的最低次数可随素数增长。这里没有证明一般 Hodge 猜想；文中新论证及所列近期预印本均需独立核查。

## AR-1 · What the abelian results actually supply

### Established inputs and their boundaries

- **AR-D (Deligne).** [*Hodge cycles on abelian varieties*, LNM 900 (1982), notes by Milne, revised text](https://www.jmilne.org/math/Documents/Deligne82.pdf), Proposition 2.9, Main Theorem 2.11, Theorems 2.12 and 2.15, Corollary 6.2. For an abelian variety over an algebraically closed subfield of $\mathbf C$, a compatible de Rham and finite-adelic class Hodge for one embedding is absolute Hodge. In particular every rational Betti Hodge class on a complex abelian variety is absolute. On a model over a finitely generated $K\subset\mathbf C$, the Galois action on the space of absolute classes over $\bar K$ factors through a finite quotient. Thus the twisted $\ell$-adic class becomes invariant over a finite extension. Principle B transports **absolute Hodge** classes: for instance, a rational sub-local system of type $(0,0)$ after twist in a smooth proper family over a smooth connected complex base, absolute at one fiber, is absolute throughout. It does not assert transport of algebraic cycles. Corollary 6.2 uses Tate over a **finitely generated characteristic-zero field**, not just over finite fields.
- **AR-A (André).** [*Pour une théorie inconditionnelle des motifs* (1996), Théorème 0.6.2, §6.3](https://www.numdam.org/article/PMIHES_1996__83__5_0.pdf#page=6); see also [André's own formulation, §§2.2, 2.4, Théorème 2.2](https://www.bourbaki.fr/TEXTES/1104.pdf#page=11). Every Hodge class on a complex abelian variety is **motivated**. The construction allows sums of $\operatorname{pr}_{X*}(a\cup *_L b)$ with $a,b$ algebraic on $X\times Y$ and $*_L$ a cohomological Lefschetz involution. The auxiliary varieties can involve total spaces of abelian schemes over complete smooth curves, not just abelian varieties. If the involutions used on the products are algebraic correspondences, the displayed classes are algebraic by composition. Knowing Lefschetz inverses for individual abelian varieties does not give this hypothesis on the auxiliary total spaces. See [Milne, §5, Proposition 1 and Theorem 4](https://www.jmilne.org/math/articles/HAV.pdf#page=5) for the conditional implication from the Lefschetz standard conjecture over $\mathbf C$ to Hodge for abelian varieties. This is not the standard conjecture of **Hodge type** (positivity).
- **AR-M (two different reductions).** A CM abelian variety has an action by a commutative semisimple $\mathbf Q$-algebra of dimension $2\dim A$. For a complex CM abelian variety, André's earlier reduction writes Hodge classes as sums of pullbacks of split Weil classes along homomorphisms to auxiliary abelian varieties; see [Milne's proof of André's 1992 result, Theorem 1](https://www.jmilne.org/math/articles/HAV.pdf#page=3). The acting CM fields can have degree greater than two. Separately, [Milne, *Lefschetz motives and the Tate conjecture* (1999), Theorem 7.1 and introductory Remark (a)](https://jmilne.org/math/articles/1999bP.pdf) proves **all CM Hodge over $\mathbf C$ $\Rightarrow$ Tate for abelian varieties over finite fields** (in particular, spanning geometric classes fixed by a power of Frobenius for $\ell$ different from the characteristic). This is not the converse and is not a lifting theorem for a given abelian scheme.

For clarity, an imaginary quadratic action on a $2r$-fold of Weil type has signature $(r,r)$ on $H^{1,0}$. A compatible polarization induces conjugation on the field under Rosati. *Split* means the rational Hermitian form has an isotropic subspace of half its rank; the determinant convention here gives class $(-1)^r$ modulo norms in this case. An imaginary quadratic action alone need not be full CM. The Weil plane is $\bigwedge_K^{2r}H^1$ inside rational degree $2r$ cohomology, not generally the entire Hodge space.

- **AR-W (published scope).** [Markman, JEMS 25 (2023), Theorem 1.5 = 13.4](https://ems.press/content/serial-article-files/32789#page=6) proves algebraicity of the span of the polarization square and the Weil plane for **every** polarized Weil fourfold of discriminant $1$, giving Hodge for the generic such fourfold. [Floccari–Fu, JMPA 210 (2026), 103876](https://doi.org/10.1016/j.matpur.2026.103876), [author text, Theorems 1.1–1.2](https://arxiv.org/html/2504.13607v2#S1), give a geometric proof for all powers of any such discriminant-$1$ fourfold.
- **AR-W6 (publication versus proof location).** [Markman's published ICM 2026 proceedings article](https://doi.org/10.1137/25M1803796), [author version, Theorem 1.2 and Corollary 1.3](https://arxiv.org/html/2509.23403v2#S1.SS1), states algebraicity of Weil classes for all imaginary-quadratic Weil fourfolds and **split** imaginary-quadratic Weil sixfolds, and Hodge for individual abelian varieties of dimension at most five. The account explicitly gives a **sketch** and points to [the detailed manuscript, Theorem 1.5.1, Corollary 1.6.1 and §9.3](https://arxiv.org/html/2502.03415v2#S1.SS5), where the sixfold determinant is $-1$. This separates the published announcement/account from independent verification of the full argument. It is not a statement for arbitrary sixfolds, all powers, or all CM fields. None of AR-W or AR-W6 is needed below.

### AR-P · Recent claims, reported rather than assumed

1. **AR-P1.** [OpenAI, *The rational Hodge conjecture for CM abelian varieties*, 6 October 2026, Theorem 1.1](https://raw.githubusercontent.com/openai/math/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf) claims rational Hodge in every codimension for all complex CM abelian varieties, hence their finite products and powers. Its reduction uses four-factor CM tensors, a nonvanishing surface period, and identification of rational CM sources for the forms. [Van Hoften–Sempliner, v2, Theorem I and §§1.2–1.4](https://hexagonmath.org/pdf/2610.00259v2) give a variant using theta lifts and the doubling method; they expressly distinguish this from checking the details of the original argument. [Milne's report, §§1–3](https://hexagonmath.org/pdf/2611.00244v3) is further context, not substituted for proof verification. Even granting AR-P1, going from a CM point to a prescribed non-CM fiber still needs a geometric transport argument, not AR-D alone.
2. **AR-P2.** [OpenAI, *Milne's rationality conjecture for abelian varieties*, Theorem 1.1 and Corollary 6.4](https://raw.githubusercontent.com/openai/math/main/preprints/Milnes-rationality-conjecture-for-abelian-varieties-September-23-2026/paper.pdf) concerns an abelian variety over $\overline{\mathbf Q}$ with good reduction at a fixed place. It claims a common rational trace for the specialization of a rational Hodge class paired with any complementary product of divisors on the reduction, across all prime-to-residue-characteristic and the stated crystalline realizations. Corollary 6.4 **additionally uses AR-P1** to claim one rational cycle on that **special fiber** realizing the class simultaneously. Neither assertion supplies a cycle on the given generic fiber or bounds the degrees as the place varies.
3. **AR-P3.** [OpenAI, *Weil classes and Hodge classes on abelian powers*, Theorems 1.1–1.2 and §1.2](https://raw.githubusercontent.com/openai/math/main/preprints/Weil-classes-and-Hodge-classes-on-abelian-powers-October-6-2026/paper.pdf) invokes AR-P1 and claims all self-powers for a sixfold with an imaginary quadratic action and a compatible polarization with hyperbolic rational form of signature $(3,3)$, or in dimension at most five **with an imaginary quadratic action**. A different [Severn manuscript, v3](https://hexagonmath.org/2610.00246v3) claims algebraic Weil classes for $K=\mathbf Q(\sqrt{-3})$ and nonsplit sixfold discriminant $-2$; its all-powers assertion assumes full special unitary special Mumford–Tate group. These are not all Weil types.

## AR-2 · The one-$\ell$ descent that does work

**Dependencies:** Betti–étale comparison, compatibility of algebraic cycle classes, scalar extension; AR-D only in the abelian application. Let $X=X_K\otimes_K\mathbf C$, $K$ finitely generated over $\mathbf Q$, and choose $\bar K\subset\mathbf C$. For $v\in V$ and any one prime $\ell$,

$$
v\in A\quad\Longleftrightarrow\quad
v_\ell\in\operatorname{span}_{\mathbf Q_\ell}\{\mathrm{cl}_\ell(Z): Z\subset X_{\bar K},\ \operatorname{codim} Z=p\}.
$$

**Proof.** A complex integral subvariety lies in a flat family obtained by spreading its equations over an integral finite-type $\bar K$-scheme and shrinking by generic flatness. A $\bar K$-point gives the same Betti class after base change: the family is connected and its classes in the constant cohomology of $X$ are locally constant. Equivalently use the Hilbert scheme as in AR-3. The degree is unchanged. Therefore the right-hand span identifies with $A\otimes\mathbf Q_\ell$. A nonzero vector of $V/A$ stays nonzero under scalar extension. This descends **membership**, not the individual $\ell$-adic coefficients. See also [Maulik–Poonen, §9.1](https://arxiv.org/html/0907.4781v3#S9.SS1). $\square$

Consequently, for an abelian variety it would suffice that, for one $\ell$, the classes fixed by an open subgroup of $G_K$ in this degree are spanned by **geometric characteristic-zero** cycles, by AR-D. For a general $X$, even the passage $B\to$ potential invariants does not follow from AR-D. For any $X$, an actual algebraic correspondence from a variety satisfying Hodge carries its Hodge classes to algebraic classes. Replacing “algebraic correspondence” by “motivated morphism” in this last inference would assume the missing step.

**Failed inference.** Smooth proper base change gives an isomorphism of cohomology at a good reduction. It gives an inclusion of the transported generic algebraic span into the special algebraic span, **not equality**. Even if the specialized vector has rational cycle coefficients, descending scalars in the *special* span is the wrong quotient argument. AR-6 computes the discrepancy. To attack it, put a filtration on the spans before comparing them.

## AR-3 · Bounded-degree specialization, simultaneously for all auxiliary primes

**Dependencies:** standard comparison and smooth proper base change, projectivity of Hilbert schemes, boundedness for reduced equidimensional subschemes, leading term of the Chern character. No Galois-invariance hypothesis on the tested vector.

Take an integral normal affine scheme $S$ of finite type over $\mathbf Z$, with characteristic-zero fraction field $K\subset\mathbf C$, and a smooth projective $f:\mathcal X\to S$ of pure relative dimension $n$, embedded in $\mathbf P^N_S$. Write $X=\mathcal X_K\otimes_K\mathbf C$, $h=c_1(\mathcal O(1))$. Such models are available after spreading and shrinking. For $D\ge1$ let

- $A_D\subset V$ be the rational span of integral codimension-$p$ subvarieties of degree at most $D$;
- $A_{D,\bar s,\ell}$ be the corresponding $\mathbf Q_\ell$-span on a geometric fiber above a closed point $s$ of residue characteristic different from $\ell$.

Use comparison at the geometric generic point and an étale path in $S[1/\ell]$ to transport cohomology to $\bar s$; denote the resulting isomorphism by $t_{s,\ell}$. Choices are allowed. In particular a non-invariant vector is not presumed to have a canonical specialization.

**Claim.** There is a proper closed $E_D\subset S$ depending on the embedding, $p,D$, **not** on $\ell$ or a vector, such that for every such path

$$
t_{s,\ell}(A_D\otimes\mathbf Q_\ell)\subseteq A_{D,\bar s,\ell},
\qquad \text{with equality if } s\notin E_D.
$$

Consequently, for $v\in V$, $v\in A$ iff there is a single $D$ for which $t_{s,\ell}(v)$ lies in the special bounded-degree span on a Zariski-dense set of closed points, allowing even $\ell=\ell(s)$ and arbitrary $\mathbf Q_{\ell(s)}$ coefficients. On a number ring localized at finitely many places, infinitely many distinct places suffice. For higher-dimensional $S$, infinitude alone does not suffice.

**Proof.** Set $k=n-p$. In fixed projective space, integral $k$-folds of degree at most $D$ have just finitely many possible Hilbert polynomials, uniformly in the field. For $k>0$, use the field-independent regularity bound in [Hoa, Theorems 0.1–0.2](https://arxiv.org/pdf/math/0608118): the homogeneous coordinate ring is reduced equidimensional of dimension $k+1$ and arithmetic degree equal to degree. Beyond a common bound, $k+1$ consecutive values of the Hilbert function determine the polynomial and are bounded by the ambient values. For $k=0$ geometric integral points have degree one. We do **not** assert boundedness for arbitrary nonreduced schemes of given degree.

Let $H_D$ be the disjoint union of the relative Hilbert schemes for this finite list (a finite overlist with the same dimension and degree bound also works). It is projective over $S$ by [Grothendieck's theorem, Nitsure, Theorem 5.1 applied to $\mathcal O$](https://arxiv.org/pdf/math/0504590#page=24). Set $E_D$ equal to the union of the images of its irreducible components not dominating $S$. This is closed and proper. Nonintegral limit points cause no problem: their top cycles are sums with positive integral multiplicities, with each component of degree at most $D$.

Here is the compatibility used even at singular points of $H_D$. A flat universal subscheme $\mathcal Z\subset\mathcal X_T$ over a Hilbert parameter scheme $T$ as above supplies, over $T[1/\ell]$, a section of the pulled-back $R^{2p}f_*\mathbf Q_\ell(p)$ whose value is the top cycle class. Indeed $\mathcal O_{\mathcal Z}$ is perfect on $\mathcal X_T$: both ambient space and sheaf are flat over $T$, so Tor against a residue field is computed on the smooth fiber by derived base change, and vanishes in degrees $>n$. Locally this bounds the length of a free resolution by the residue-field criterion; globally there are vector bundle resolutions since the schemes are projective over an affine base. Take the étale $\mathrm{ch}_p$ of such a resolution and restrict to fibers. Flatness gives the actual fiber sheaf and the leading-term formula on the smooth fiber gives its top cycle, including generic lengths ([Fulton, *Intersection Theory*, §§15.3, 18.3](https://doi.org/10.1007/978-1-4612-1700-8)). Restriction of a global cohomology class gives the asserted section. In particular a linear relation or a rank among such sections is constant on any connected parameter space, by transport in a lisse sheaf.

By AR-2 the geometric generic $\ell$-adic span is $A_D\otimes\mathbf Q_\ell$. It is $G_K$-stable since conjugation preserves degree. Normality gives a surjection $G_K\to\pi_1(S[1/\ell])$: a connected finite étale cover of the normal integral base is integral and remains connected at its generic point. Hence this span gives a sub-local system $\mathcal V_D$ and its fiber is independent of the path.

Choose a basis of $A_D$ given by geometric generic cycles. Take the closure of their tuple in the corresponding fiber power of $H_D$ over $S$. It is irreducible, proper and surjects onto $S$. The universal classes on it are in $\mathcal V_D$ (their images in the quotient vanish at one geometric point) and stay linearly independent after inverting $\ell$. This proves inclusion at every permitted $s$; the zero-rank case is immediate. Conversely, outside $E_D$ each Hilbert point lies on a dominating irreducible component. Its universal class modulo $\mathcal V_D$ vanishes on that component after inverting $\ell$, since it vanishes at a $\bar K$-point of the generic fiber and the component stays connected. Thus every special generator belongs to the transported span. Finally a dense set meets $S\setminus E_D$ and AR-2's scalar argument applies to $V/A_D$. $\square$

**Comparison with earlier work.** [Brünjes–Serpé, Definition 1.2, Theorem 1.3](https://arxiv.org/html/0901.4853v1#S1) discuss lifting a fixed $\ell$-adic class over $\mathbf Q$ from almost all $\mathbf F_q$ with uniform bounds on number of terms, coefficient norms and degrees. Here the target is the **geometric** rational Betti span, not a Chow representative over $K$. The statement is about entire degree-filtered subspaces; there is no coefficient, field-of-definition or term-count bound. Compare also the Hilbert-locus method in [Maulik–Poonen, Lemma 9.12](https://arxiv.org/html/0907.4781v3#S9.SS4).

## AR-4 · A single finite-precision test and an effectivity reformulation

**Dependencies:** AR-3, integral comparison modulo torsion, elementary determinant bounds. Let $L=H_B^{2p}(X,\mathbf Z(p))/\mathrm{tors}$ with basis, rank $b>0$, and take $v\in L$ by clearing denominators of the rational vector under test. Use the transported free $\mathbf Z_\ell$-lattice in special cohomology, equivalently integral étale cohomology modulo torsion. All congruences below are in that lattice, not assertions about surjectivity of an integral cycle map.

Untwist to choose smooth real closed forms $\omega_1,\ldots,\omega_b$ representing the Poincaré dual coordinate functionals on $L$. Fix a Kähler representative $\theta$ of $h$. For $k=n-p$ put

$$
C=\max\left(1,\max_{j,x,\Pi}\left|\frac{\omega_j|_\Pi}{\theta^k|_\Pi}\right|\right),\qquad
R_D(v)=b!\,(CD)^b\max(1,\|v\|_\infty),
$$

where $\Pi\subset T_xX$ ranges over complex $k$-planes. Compactness makes $C$ finite. Integration over the regular part of an integral $Z$ gives $\|[Z]\|_\infty\le C\deg Z$, since $\int_Z\theta^k=\deg Z$.

**Single-fiber criterion.** Fix $s\notin E_D$ and $\ell\ne\operatorname{char}\kappa(s)$. Suppose, for $M=\ell^a>R_D(v)$, $a\ge1$, that $t_{s,\ell}(v)$ modulo $M$ belongs to the $\mathbf Z/M$-span of classes of geometric integral codimension-$p$ subvarieties of degree $\le D$ on the special fiber. Then $v\in A_D$. If $\ell>R_D(v)$, the converse holds as well, even for $a=1$ alone.

**Proof.** Take the integral column matrix $U$ of a basis of $A_D$ from the proof of AR-3; let its rank be $r$. Every column of a special cycle in the test, transported back, lies in $L\otimes\mathbf Z_\ell$ and in the $\mathbf Q_\ell$-column span of $U$. Lift the congruence coefficients to $\mathbf Z_\ell$. All $(r+1)$-minors of $[U\mid v]$ are consequently divisible by $M$; the determinants with a special cycle as final column vanish exactly, even if it has denominators in the basis $U$. If $r<b$, their absolute values are bounded by $(r+1)!(CD)^r\|v\|_\infty\le R_D(v)<M$. They vanish over $\mathbf Z$, proving the claim. For $r=b$ the conclusion is automatic. Conversely, when $r>0$ some nonzero $r$-minor of $U$ has absolute value $\le r!(CD)^r<\ell$. Its columns therefore generate the saturated local lattice in their rational span. The closure-of-a-tuple argument in AR-3 transports these columns along some path to actual integral sums of special cycles of degree $\le D$ per component. Transport preserves the ambient lattice, and the saturated lattice of the subspace is path-independent. Thus any $v\in A_D\cap L$ passes the test for every path and every $a$; $r=0$ is trivial. $\square$

This is a sufficient test at **one** auxiliary prime, not an algorithm for finding $D$, an effective bound on the excluded places, or a method for computing comparison matrices. If $D$ is fixed, congruences with unbounded precision on every nonempty open suffice without evaluating $C$. Mere congruences with no size control do not justify the determinant step.

**Effectivity variant.** For $p\ge1$ and $v\in V$, $v\in A$ iff there are fixed integers $N>0$, $m\ge0$ and, on a dense set of closed fibers, effective integral-coefficient cycles $Z_s$ (zero allowed) with

$$
[Z_s]_\ell=N t_{s,\ell}(v)+m h_s^p
$$

for some allowed comparisons there. In fact intersect with $h_s^{n-p}$: all degrees equal the same rational number $N\int_X v h^{n-p}+m\int_X h^n$. It must be a nonnegative integer, so AR-3 applies to $Nv+mh^p$ (use $D\ge1$ even for degree zero). Conversely, represent $Nv$ by an integral-coefficient signed cycle over $\bar K$ using AR-2. For each negatively occurring integral $Y$, take $p$ sufficiently high equal-degree hypersurfaces vanishing on $Y$ and cutting properly on $X$. Indeed the twisted ideal is globally generated for large degree and at each step before the last no component of the previous intersection is contained in $Y$; avoid finitely many proper linear subspaces of sections. The resulting complete intersection contains $Y$ with multiplicity at least one, so $d^p h^p-[Y]$ is effective as a class for some $d$. Summing, obtain an effective representative for $Nv+mh^p$. Its constituents spread over a finite extension on an open set and specialize with the equality, for compatible paths. This proves the variant. **The common integers matter:** rational cycles supplied separately at each place produce no such bound by clearing denominators separately.

## AR-5 · A weaker detector for a Weil determinant space

**Dependencies:** AR-3 and elementary linear algebra of abelian cohomology. Let the generic variety now be an abelian variety $A_0$ (here $A_0$ denotes the characteristic-zero variety), and let a CM field $F$ act by rational endomorphisms, with $d=\dim_F H^1(A_0,\mathbf Q)=2p>0$. Suppose every embedding $\sigma:F\hookrightarrow\mathbf C$ has multiplicity $p$ on $H^{1,0}$. For $H=H^1(A_0,\mathbf Q)$ set

$$
W=\bigwedge_F^d H\ \subset H^{d}(A_0,\mathbf Q),\qquad
W_{\mathbf C}=\bigoplus_\sigma \bigwedge^d H_\sigma.
$$

The right side specifies the rational embedding by descent of the sum of the pure embedding summands. Each is of type $(p,p)$ by balance. We suppress the twist in the formula.

Choose a nonzero $u\in F$ inducing an actual endomorphism for which the numbers $\prod_\sigma\sigma(u)^{e_\sigma}$ are pairwise distinct over all exponent vectors with $0\le e_\sigma\le d$, $\sum e_\sigma=d$. Indeed after splitting $F$ these are distinct monomials in independent coordinates; finitely many proper equality loci cannot cover the rational points of the affine space underlying $F$. Clearing a common denominator preserves distinctness. Spread out this endomorphism with the abelian scheme. Put $T=u^*$ on degree $d$. Its pure eigenvalues $\sigma(u)^d$ form one Galois orbit of size $[F:\mathbf Q]$. The remaining eigenvalues form a disjoint Galois-stable set. By polynomial interpolation, or the Chinese remainder theorem over $\mathbf Q$, there is a rational polynomial $P$ equal to one on the first set and zero on the second. Thus $P(T)$ projects onto $W$ and is an algebraic correspondence: powers of $T$ are pullbacks by endomorphisms. Moreover $W$ is simple as a $\mathbf Q[T]$-module: its dimension equals the degree of the irreducible minimal polynomial of $u^d$.

**Claim.** All of $W$ is algebraic iff for some $D$ and a single geometric closed fiber $\bar s$ outside $E_D$ there exists a geometric integral codimension-$p$ subvariety $Z$ of degree $\le D$ with

$$
P(T_s)\,\mathrm{cl}_\ell(Z)\ne 0
$$

for one allowable $\ell$. Equivalently one may ask for such witnesses of uniformly bounded degree on a dense set of closed fibers. No specified Weil vector, equality of classes, polarization discriminant or full CM assumption is needed.

**Proof.** The transported endomorphism commutes with comparison. AR-3 makes the nonvanishing equivalent to $P(T)A_D\ne0$. This rational image lies in the algebraic classes, as does its $\mathbf Q[T]$-span, which is all of $W$ by simplicity. Conversely if $W$ is algebraic, a nonzero vector in it belongs to some $A_D$; the inclusion in AR-3 shows that at every allowed special fiber some individual generator has nonzero projection. For sufficiency one can even replace $s\notin E_D$ by the particular Hilbert point lying on a component dominating $S$, by the same universal-section argument. $\square$

**Why the missing degree estimate is substantial.** AR-D makes $W_\ell$ a finite-monodromy subspace, so a positive finite-field Tate result would give some nonzero projected cycle on each good reduction, after a finite residue extension. It does not bound its degree. A tempting normalization by the polarization fails even for genuine Weil classes. In the imaginary quadratic case with compatible polarization $h$, $g=\dim A_0=2p$, write $c=\operatorname{Nm}(u)$. Then $Th=c h$, $\deg u=c^g$, and

$$
\lambda(Tz)=c^p\lambda(z),\qquad \lambda(z)=\int z h^{g-p}.
$$

But $c^p$ is a mixed eigenvalue, distinct from the two pure ones, so $\lambda P(T)=0$. Every nonzero Weil class has degree zero and cannot itself be an effective cycle, even up to nonzero scalar; the same calculation holds after specialization. If the generic divisor space is $\mathbf Q h$, products of divisors with **uniformly bounded degrees of every prime component** on a dense set cannot help either: outside the AR-3 exceptional set for **divisors**, each component has class in $\mathbf Q_\ell h_s$, so the products are multiples of $h_s^p$ and project to zero. A bound on the signed degree alone is insufficient. The shift in AR-4 addresses positivity, not uniformity.

## AR-6 · Exact degree threshold on a fixed elliptic square

**Dependencies:** elementary facts on elliptic curves, the see-saw principle, Künneth and Poincaré duality, surface Riemann–Roch. Independent of Tate, AR-P and the degree-filtration proof. The model choice in the half-Frobenius construction matters; compare [Stange, *Frobenius and the endomorphism ring of $j=1728$*](https://math.colorado.edu/~kstange/papers/1728.pdf).

Take $E:y^2=x^3-x$ over $\mathbf Q$, $X=E^2$, $U=E\times\{0\}$, $V_0=\{0\}\times E$, and $H_0=U+V_0$, the product polarization. In this section degree means intersection with $H_0$; use $3H_0$ for a projective embedding and multiply the thresholds by three. For a rational prime $q\equiv3\pmod4$ reduce over $\overline{\mathbf F}_q$ and fix any $\ell\ne q$. Let $O_\ell$ be the transported characteristic-zero divisor span, and $J_e$ the $\mathbf Q_\ell$-span of integral curves on the reduction of degree $\le e$ in $H^2_{\rm et}(X_{\bar q},\mathbf Q_\ell(1))$.

**Claim.** With $e_q=\lceil\sqrt{q+1}\rceil$,

$$
\dim O_\ell=4,\qquad J_e\subseteq O_\ell\ (e<e_q),\qquad
J_{e_q}=H^2_{\rm et}(X_{\bar q},\mathbf Q_\ell(1))\quad(\dim=6).
$$

Thus every vector outside the old span has the very same minimum possible maximum component degree, even with arbitrary $\mathbf Q_\ell$ coefficients.

**Proof, old and new directions.** Write $i(x,y)=(-x,\sqrt{-1}\,y)$, $F(x,y)=(x^q,y^q)$ on the reduction. Then $i^2=[-1]$ and $Fi=-iF$. In the Künneth decomposition, remove the two axis components. The cross term identifies by duality with endomorphisms of $H^1(E,\mathbf Q_\ell)$ via $D\mapsto (\operatorname{pr}_1)_*([D]\cup\operatorname{pr}_2^*(-))$, sending $\Gamma_g$ to $g^*$. The same description holds in Betti cohomology. The axes and graphs of $1,i$ are independent in characteristic zero, and $h^{1,1}(E^2)=4$ gives the upper bound. Their span transports to $O_\ell$ (changing $i$ to $-i$ preserves it). In the reduction $I=i^*$ has two distinct eigenvalues over $\overline{\mathbf Q}_\ell$: the invertible $F^*$ interchanges their eigenspaces. The matrices $1,I$ span the centralizer of $I$, and $F^*, F^*I$ span the complementary off-diagonal space. In particular all six directions are algebraic on the geometric special fiber.

**Lower bound.** Let $D$ be an integral curve there, $a=D\cdot V_0$, $b=D\cdot U$. Its class is

$$
[D]=a[U]+b[V_0]+\xi_g,\qquad
\xi_g=[\Gamma_g]-[U]-(\deg g)[V_0]
$$

for some endomorphism $g$ of $E$ (set $\deg 0=0$). Indeed the restrictions of $\mathcal O(D)$ to $\{x\}\times E$, normalized by the restriction at $0$, define a morphism $E\to\operatorname{Pic}^0(E)\simeq E$ taking zero to zero, hence a homomorphism $g$. The graph gives the same normalized morphism. The difference of the line bundles is a product of pullbacks by see-saw: after removing the restriction at zero every fiber restriction is trivial, so evaluation of the direct image along the first projection is an isomorphism. Intersections with the axes give the displayed coefficients.

A graph has self-intersection zero by translation, and $\xi_g$ is orthogonal to both axes. Therefore $D^2=2ab-2\deg g\ge0$, the inequality following by intersecting with a distinct translate. If $[D]\notin O_\ell$, then $g$ does not commute with $i$. The endomorphism $w=gi-ig$ is nonzero and its differential vanishes, since endomorphisms of a one-dimensional tangent space commute. It is an inseparable isogeny, hence $q\mid\deg w$. Degree is a quadratic form: on $H^1$ pullback is additive in the endomorphism by the group law and Künneth, and its determinant is the degree by cup product. Thus the parallelogram identity gives

$$
q\le\deg(gi-ig)\le4\deg g,\qquad ab\ge\deg g\ge (q+1)/4.
$$

The last step uses $q\equiv3\pmod4$ and integrality. Hence $H_0\cdot D=a+b\ge\sqrt{q+1}$.

**Upper bound.** All of $E[2]$ is rational over $\mathbf F_q$, so $1+F$ factors through $[2]$, giving $g=(1+F)/2\in\operatorname{End}(E)$. Anticommutation forces $\operatorname{tr}F^*=0$, so $\deg g=\det(1+F^*)/4=(q+1)/4=:m$. The two choices $u=g,ig$ have degree $m$ and their cross terms span the two missing directions modulo $O_\ell$. Set $a=\lfloor e_q/2\rfloor$, $b=\lceil e_q/2\rceil$; then $ab\ge m$.

- If $ab>m$, the actual divisor $D_u=(a-1)U+(b-m)V_0+\Gamma_u$ has square $2(ab-m)>0$ and degree $e_q$. Riemann–Roch on the abelian surface gives $\chi(\mathcal O(D_u))=ab-m$. The negative divisor class has no section by ampleness of $H_0$, so Serre duality and triviality of the canonical bundle give $h^0(D_u)>0$. Each component of an effective representative has degree $\le e_q$.
- If $ab=m$, use the image curve $C_u$ of $t\mapsto([a]t,u(t))$. Its parametrization has degree $r=|E[a]\cap\ker u|\ge a$: $m$ is prime to $q$, and a finite abelian group of order $m$ divisible by $a$ contains a subgroup of order $a$, killed by $a$. Thus $H_0\cdot C_u=(a^2+m)/r\le a+b$. Its cross operator is $[a]_*u^*/r=(a/r)u^*$ by the projection formula, so it supplies the required direction.

The two axes and the graphs of $1,i$ have degrees $\le2\le e_q$. This proves the upper bound and the claim. $\square$

**What this disproves, and what it does not.** Fix $0\ne x\in H_B^1(E,\mathbf Q)$. The rational class $x\boxtimes x$ has nonzero $(2,0)$ component, hence is not algebraic. Its twisted comparison at every inert prime is in the geometric algebraic span, but requires degree at least $e_q$. Thus even infinitely many reductions with $\mathbf Q_\ell$-cycle representatives cannot detect arbitrary rational Betti algebraicity without a further hypothesis. This is **not** a counterexample for a Hodge class, nor a claim of rational coefficients for the special representatives of this vector. For a genuine fixed Hodge class, the identity

$$
[V_0]=\frac{[\Gamma_F]+[\Gamma_{-F}]-2[U]}{2q}
$$

shows that even a rational special representative of a liftable class can contain terms whose classes cannot lift on the given model. The cancellations invalidate term-by-term lifting. The class itself of course has a degree-one representative. Finally for the $3H_0$ embedding over $\mathbf Z[1/2]$, each such $q$ with $3e_q\le D$ must belong to $E_D$ of AR-3 in codimension one: otherwise equality of the degree-filtered spans would contradict the dimensions above.

## AR-7 · Dependency and failure ledger

- **Characteristic zero:** AR-D + Tate spanning for the relevant $G_K$-potential invariants at one $\ell$ + AR-2 would prove the abelian case. AR-A offers a different conditional route through algebraicity of the required auxiliary Lefschetz operations. Neither route follows from absolute Hodge rationality alone.
- **Reduction:** AR-P1, if correct, plus AR-M supplies finite-field Tate for abelian varieties. Even AR-P2's stronger simultaneous special representative does not remove the vertical components of AR-3. The sharpened target for a balanced determinant is a **nonzero projection of bounded degree on a dense set**, or one witness on a dominating Hilbert component (AR-5). A bound uniform over varieties is not required. No such bound for general determinants is established here.
- **General $X$:** AR-3 and AR-4 apply without abelian hypotheses, but require the indicated witnesses. To deduce the general conjecture just from the abelian case one would still need, for example, generation of $B$ by images of abelian Hodge classes under **algebraic** correspondences. With a point allowed as a source, that extra condition together with abelian Hodge is equivalent to the target by pushforward and the cycle class map; it is not supplied by the formal equivalence (compare [Bhattacharjee–Bhattacharya, v2, §1.1, (F3′)](https://hexagonmath.org/pdf/2610.00315v2)). No general generation, transfer, or uniformity statement is being assumed.
