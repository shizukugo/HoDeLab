# IX.73a · Audit of the higher-trace criterion, §§1 and 3

Review of [IX.73](../proofs/ix-higher-trace.md). The return lemma and examples below are additional arguments.
**Verdict.** The local criterion, including nonzero rational adjustment, rank zero and the fixed-vector version, works. In the proof one must project the *closed total Chern–Weil form* before making any Dolbeault-cohomology assertion about a component. There is no need to claim that the normalized curvature itself is closed at a noncentral point. I give details of these distinctions below. The fourfold rank test needs a trivialization of the canonical bundle preserved by the action, not just an invariant measure. Without this hypothesis one can still use the actual vector-valued quadratic test.

There are several strengthenings:

* The cyclic construction produces **one integral algebraic K-class** with character $\sum n^l w_l$; no coefficient-field descent is necessary (§5).
* The criterion persists under nearby returns to untwisted objects, even with unbounded integral changes to the adjustment (§6). It also allows harmonic degree-one parameters.
* For **every** $r\ge2$ there are ordinary smooth projective $2r$-folds and simple rigid bundles for which the full cone is zero and the tests through power $r-1$ are insufficient (§7). There is a fourfold example with a one-dimensional linear kernel. A separate construction gives non-flat sheaves, including on a K3 pair with symmetry and on ordinary projective varieties without an equivariance restriction (§8). These are strict improvements of the object test, not a construction of the proposed rank-21 similarity.

## 1. Gauge, regularity and the normalization argument

Use total degree (form plus internal degree) throughout. On endomorphism-valued forms the product is $(\alpha f)(\beta g)=(-1)^{|f||\beta|}(\alpha\wedge\beta)fg$. The global bounded bundle model on the central projective variety exists by the ample line bundle resolution property and [Stacks, Lemma 36.37.2, tag 0F8F](https://stacks.math.columbia.edu/tag/0F8F). Its Dolbeault endomorphism complex with differential $D=[A_0,-]$, $A_0=\bar\partial_V+d_V$, computes derived endomorphisms, including their product: take the fine Dolbeault resolution of the internal Hom of bounded locally free complexes. The supertrace computes the derived trace. In particular internal degree zero is necessary for a nonzero trace, but individual factors of a product need not have internal degree zero.

Work in a differentiable local trivialization; see [Popovici, *Non-Kähler Hodge Theory and Deformations of Complex Structures*, Thm. 2.1.1](https://www.math.univ-toulouse.fr/~popovici/hodge-def.pdf). Use the projection of central $(0,1)$ forms onto the new $(0,1)$ space and exterior powers, likewise for $(1,0)$. These are smooth multiplicative identifications near zero; do not identify the differentials. For $A=A_t^0+u$ write
$$
 K_t(u)=\lambda (A_t^0)^2+b^{0,2}_t I+\lambda (D_t^0 u+u^2),\qquad D_t^0=[A_t^0,-],\qquad \lambda=i/(2\pi).
$$
Here $A_t^0$ extends $A_0$, and $b$ is closed and of type $(1,1)$ at zero. Although $A_t^0$ need not square to zero, its square is tensorial since $\bar\partial_t^2=0$. Furthermore $[A,K_t(u)]=0$, since $\bar\partial_t b_t^{0,2}=(d b)^{0,3}=0$.

Use central metrics and central formal adjoints. At every real nonzero covector the symbol complex of $D$ is a finite direct sum of shifts of the exact exterior-multiplication complex for its nonzero $(0,1)$ part. Put $\Delta=DD^*+D^*D$, let $P$ be the harmonic projection, and $G$ the inverse on the orthogonal complement, zero on harmonic forms. The facts used here are the compact-manifold Sobolev estimate and regularity, elliptic Hodge decomposition, and the Green operator; see [Nicolaescu, *Lectures on the Geometry of Manifolds*, Thms. 10.3.11(a), 10.4.29](https://ncatlab.org/nlab/files/NicolaescuGeometryOfManifolds.pdf) and [Popovici, §2.5.1](https://www.math.univ-toulouse.fr/~popovici/hodge-def.pdf#page=120). In particular $G:H^k\to H^{k+2}$ is bounded for integral $k\ge0$ by the elliptic estimate and the positive spectral gap. The identities $DG=GD$, $D^*G=GD^*$ follow from the Laplacian identities and orthogonality. Hence $P,DD^*G,D^*DG$ are complementary bounded projections on each $H^k$; the last has image $D^*H^{k+1}$. This specifies the Sobolev meaning of “image of $D^*$”.

With $s>m+3$ integral, the map $D^*K_t$ goes from the coexact degree-one $H^s$ to the coexact degree-one $H^{s-2}$. Sobolev multiplication here only needs the algebra estimate in orders $k>m$: locally the Fourier weight of a convolution is bounded by a constant times the sum of the weights on the two factors, and $\|\widehat f\|_1\le C\|f\|_{H^k}$ by Cauchy–Schwarz in real dimension $2m$. Thus the map is smooth, holomorphic in $u$, and has derivative $\lambda D^*D=\lambda\Delta$ on the slice at $(0,0)$. Its inverse there is $G/\lambda$. The implicit function theorem gives the unique small solution in this slice, continuously tending to zero in $H^s$.

For bootstrapping, a convenient minor change is to add $\lambda DD^*u$ to the equation, not just $DD^*u$, and divide by $\lambda$. This makes its linear second-order part exactly $D^*D_t^0+DD^*$, equal to $\Delta$ at zero and elliptic nearby. The added term vanishes on the slice. The remaining right side is smooth data plus $-D^*(u^2)$, of class $H^{s-1}$, giving $H^{s+1}$ and then every order by induction. The unscaled addition in the draft is also elliptic at zero: on the exact and coexact symbol spaces it multiplies the Laplacian symbol by $1$ and $\lambda$ respectively. The scaled version avoids any question of strong ellipticity. For convergence in any prescribed higher norm one may repeat the implicit function theorem at that order and use uniqueness at order $s$ on a possibly smaller neighbourhood.

For $z$ of total degree two,
$$
 (1-P)z=DG D^* z+D^*G Dz,\qquad
 \|(1-P)z\|_{H^{s-1}}\le C(\|D^*z\|_{H^{s-2}}+\|Dz\|_{H^{s-2}}).
$$
Take $\epsilon_t=\|K_t\|_{H^{s-1}}>0$, $z_t=K_t/\epsilon_t$, and $D_t=[A_t,-]$ for the solved $A_t$. We have $D^*z_t=0$, $D_t z_t=0$, and $D_t-D=o(1)$ as an operator $H^{s-1}\to H^{s-2}$: the first-order change has smooth small coefficients, and the remaining new commutator is zeroth-order with $u_t\to0$ in $H^s$. The estimate gives $(1-P)z_t\to0$ strongly. The finite-dimensional $Pz_t$ have a convergent subsequence with limit of $H^{s-1}$ norm **one**. No rate of vanishing, base analyticity, vanishing of negative Exts or choice of arc is required. Nor is it necessary that $D_t^2=0$ here.

## 2. Chern–Weil, the Atiyah cocycle, and the type restriction

Extend $A$ to all forms by the $\bar\partial$ Leibniz rule and complete with an ordinary grading-preserving $(1,0)$ connection $P_t'$ using the $\partial$ rule. Put $\mathbb A=A+P_t'$ and
$$
 C=\lambda\mathbb A^2+bI=K+H+R,\quad
 H=\lambda[A,P_t']+b^{1,1}I,\quad R=\lambda(P_t')^2+b^{2,0}I.
$$
All three have total degree two and holomorphic degrees $0,1,2$. In particular $[d_V,P_0']$ must be retained, even though it is not an ordinary curvature of a vector bundle. For an endomorphism-valued tensor $T$, $\operatorname{str}[\mathbb A,T]=d\operatorname{str}T$: the ordinary connection contributes the derivative and the remaining supercommutators have zero supertrace. Since $[\mathbb A,C]=0$, $\omega_l=\operatorname{str}(C^l)/l!$ is closed. The surviving trace has internal degree zero, so its *ordinary* degree is $2l$. Along an affine path with fixed $b$, for $l\ge1$,
$$
 \dot\omega_l=\frac{\lambda}{(l-1)!}d\operatorname{str}(\dot{\mathbb A} C^{l-1}).
$$
Connection differences are tensorial. Comparing with an ordinary graded connection identifies $[\omega_l]=(e^B\operatorname{ch}V)_l=w_l$. Compare [Bondal–Rosly, §4.1, (21)–(22)](https://arxiv.org/pdf/2211.11112); here the integer total grading gives the pure ordinary degree directly. This computation does **not** invoke integrability of the Dolbeault part.

At the centre, $[A_0,H_0]=0$. In the complex of endomorphism-valued forms of holomorphic degree one, $U=[A_0,P_0']$ represents the Atiyah class, with overall sign depending on the jet convention. In detail, split $0\to\Omega^1\otimes V^\bullet\to J^1 V^\bullet\to V^\bullet\to0$ smoothly by the first jet minus a $(1,0)$ connection. In the Dolbeault resolution the failure of this splitting to commute with the total differential has two pieces, the Dolbeault derivative of the connection in holomorphic frames and the signed failure to commute with $d_V$. These are precisely the two pieces of $[\bar\partial_V+d_V,P_0']$ up to the common sign, on putting the cotangent slot into form degree one. A change of connection adds a $D$-boundary. For the exact conventions see [Lepri–Manetti, Definition 2.4, Lemmas 2.5–2.6](https://arxiv.org/pdf/2102.05016#page=6) and [Bandiera–Lepri–Manetti, §6, discussion of $R_1$](https://arxiv.org/pdf/2111.12985). The Dolbeault totalization realizes Yoneda multiplication with exterior product, up to the conventional sign for moving the cotangent slots. Such a sign at each fixed $(p,j)$ does not affect any zero test.

For $Da=0$ and $|a|=2$, the graded Jacobi identity gives
$$
 [H_0,a]=\lambda[A_0,[P_0',a]].
$$
The inner commutator is tensorial. Swapping adjacent $a,H_0$ in any word thus changes its supertrace by a $\bar\partial$-boundary: all other factors are $D$-closed. This is a cohomological, not a pointwise commutativity assertion.

For $l=p+j$, a word contributing to holomorphic degree $p$ with $k,h,q$ copies of $K,H,R$ respectively satisfies $k+h+q=l$, $h+2q=p$, hence $k=j+q$. After division by $\epsilon_t^j$, all terms with $q>0$ tend to zero. Those with $q=0$ converge to the sum of the $\binom{p+j}{j}$ words in $a,H_0$, divided by $(p+j)!$. This convergence is strong in $H^{s-1}$, since only first derivatives of $u$ occur and this Sobolev space is an algebra. The limit is $\bar\partial$-closed and its class is
$$
 \frac{1}{j!p!}\operatorname{tr}(a^j H_0^p)\in H^{p+2j}(\Omega^p).
$$

**Why the harmonic projection vanishes.** A $(p,p+2j)$ component of $\omega_{p+j}$ need not itself be $\bar\partial$-closed. Instead apply the de Rham harmonic projection to the whole closed form. On a Kähler fibre $\Delta_d=2\Delta_{\bar\partial}$, so this projection preserves bidegree and is Dolbeault harmonic projection on each bidegree. Thus on a Hodge fibre its $(p,p+2j)$ component is zero. The de Rham projections vary smoothly on smooth sections, since the nullity is the Betti number: [Popovici, (1.51) and §2.5.1, Thm. C](https://www.math.univ-toulouse.fr/~popovici/hodge-def.pdf#page=123). For limits in $L^2$, apply this first to the smooth limit and use the uniform bounds on the projections from equivalence of the nearby metrics. No separate semicontinuity assertion about individual Hodge numbers is needed. The closed central limit therefore has zero Dolbeault class. For each $j$ successively increasing $p$ removes $b^{1,1}_0 I$ from $H_0=\lambda U+b^{1,1}_0I$ by the ordinary binomial formula with nonzero diagonal $\lambda^p$. The resulting cone excludes the nonzero limit.

In particular the fourfold $(0,4)$ assertion is exactly
$$
 (\omega_2)^{0,4}=\tfrac12\operatorname{str}K^2,\qquad
 \bar\partial\operatorname{str}K^2=0,\qquad
 [\tfrac12\operatorname{str}K^2]_{\bar\partial}=(w_2)^{0,4}.
$$
Here the middle equality also follows directly from Bianchi. Only the *class* must vanish, not the form. The other tests are $j=1$, $p=0,1,2$. There is no mixed bilinear vanishing assertion on the entire linear kernel.

**Useful refinement.** Let $I$ be any subset of admissible pairs $(p,j)$ whose *shifted* equations $\operatorname{tr}(a^j H_0^p)=0$ already cut out zero. Then it suffices to require $(w_{p+j})^{p,p+2j}=0$ for these pairs only. In fact, with harmonic norms on scalar classes, near the centre
$$
 c\|K_t\|_{H^{s-1}}\ \le\ \max_{(p,j)\in I}\|(w_{p+j})^{p,p+2j}\|^{1/j}\ \le\ C\|K_t\|_{H^{s-1}}.
$$
The upper bound follows from $k=j+q$; failure of the lower bound gives a normalized sequence for which all the selected limiting harmonic projections vanish, the same contradiction. If the Ext space vanishes the same estimate argument forces $K_t=0$ directly. For a subset not downward closed in $p$ one must not silently unshift the equations.

## 3. Symmetries and involutions

For a finite fibre-preserving group of biholomorphisms, use an invariant horizontal distribution to trivialize along radial paths; the graded bundle and its action can then be kept constant. Average the central metrics, $b$ and the extensions of the connections and use equivariant type projections. An invariant class $B$ admits the averaged representative with the required central type. Uniqueness on the coexact slice forces $u_t$ to be invariant, so the normalized limit lies in $\operatorname{Ext}^2(E,E)^G$. Strict equivariant bundle models suffice; scalar projective cocycles constant on the fibre are harmless if the induced actions by conjugation on tensors and connections really are actions. An isomorphism of classes in K-theory, or an automorphism of the central fibre not acting on the nearby fibres under consideration, does not provide this argument. For actions covering a base action, one can restrict to the fixed base locus. No equivariant lift of the eventual correcting line is required for ordinary algebraicity.

For a connected fourfold the quadratic maps on the fixed linear kernel $S$ land in $H^4(\mathcal O)^G$. If this target vanishes there is no quadratic improvement. In general a necessary condition for the cone to be zero is $\dim S\le\dim H^4(\mathcal O)^G$, by the height bound for homogeneous equations over $\mathbf C$. If $K_X\simeq\mathcal O_X$ and a holomorphic trivializing volume is preserved, the symmetric Serre form $Q(a,b)=\int_X\Omega\wedge\operatorname{tr}(ab)$ is nondegenerate on fixed vectors: an arbitrary partner of a fixed vector can be averaged. If the volume character is nontrivial then $H^4(\mathcal O)^G=0$ instead. In particular this applies to an involution negating the volume. An invariant Riemannian volume is not enough.

Suppose $V=\operatorname{Ext}^2(E,E)^G$ with this nondegenerate form, and $S=L^\perp$ is the kernel of the linear tests on $V$. In the evaluation formulation one uses the fixed evaluation image, since pairing a fixed vector with any evaluation equals pairing it with its average. Put $h=\operatorname{rank}(Q|_L)$. Then
$$
 \{a\in S:Q(a,a)=0\}=\{0\}\quad\Longleftrightarrow\quad \dim V\le h+1.
$$
Indeed for $d=\dim\operatorname{rad}L$ one has $\dim V-h=\dim S+d$ and $\operatorname{rad}S=\operatorname{rad}L$. A nonzero radical already supplies an isotropic vector, as does every complex quadratic space of dimension at least two. Conversely $\dim S+d\le1$ forces $d=0$ and $\dim S\le1$. This sharpens the rank-plus-one sufficient condition to an equivalence in this setting, conditional only on the given identification of the linear kernel. It does not extrapolate to a general fourfold with a nontrivial canonical bundle.

**A distinct duality variant.** For an involution $g$ of the family one may instead assume a strict graded symmetric or skew, nondegenerate degree-zero pairing identifying $V^\bullet$ with $g^*(V^\bullet)^\vee$, compatible with $A_0$, and $g^*B=-B$. Choose $g^*b=-b$. Write $T$ for pullback followed by the resulting graded transpose, so $T(xy)=(-1)^{|x||y|}T(y)T(x)$ and $T^2=1$ on tensors. On connections use the affine involution $A\mapsto g^*A^\vee$ transported by the pairing. Its linear part is $-T$ and it takes $K$ to $-T(K)$: differentiating the evaluation pairing gives the negative graded transpose for a connection difference and the negative transpose for its curvature. Average in the affine space and take an invariant inner product on the tensor bundles for $-T$. Since $-T$ is a Lie algebra automorphism commuting with the central differential, the same uniqueness argument applies with fixed vectors of **$-T$**, not $T$. For the square the sign disappears, and $\operatorname{tr}(a^2)$ is $g$-invariant. This variant needs the stated chain model; it is not a consequence of an unlifted duality of the numerical tensor.

## 4. From integrable superconnections to algebraic characters

[Bondal–Rosly, Thm. 3.7, Cor. 3.10, Lemma 3.14, §4.1 (22), §4.8 Lemma 4.9 and the paragraph following it](https://arxiv.org/pdf/2211.11112) have the needed scope. Their objects are bounded DG modules locally free of finite rank as graded modules over smooth Dolbeault forms; the square-zero superconnection on a bounded graded smooth bundle is precisely such an object. Their target is the derived category of complexes of analytic modules with bounded coherent cohomology. **Do not** identify this category with bounded complexes of coherent sheaves just by terminology.

Here is a projective comparison that avoids any issue about that distinction. Use [Serre, GAGA](https://numdam.org/articles/10.5802/aif.59/); the exact flatness, coherent equivalence and cohomology statements are also recorded in [Halleck-Dubé, Cor. 5, Prop. 12 and Thm. 13](https://math.berkeley.edu/~chd/expo/GAGA.pdf#page=4). For algebraic perfect complexes analytification is fully faithful: use bounded bundle models, take internal Hom and compare hypercohomology termwise by coherent GAGA. Every analytic coherent sheaf algebraizes and the algebraic sheaf is perfect by smoothness. Induct on cohomological amplitude using truncation triangles; full faithfulness lifts the connecting map and hence the extension. Thus every analytic object needed here is the analytification of an algebraic perfect complex.

Its bundle resolution has the usual Dolbeault model. By Theorem 3.7 that model and the given integrable superconnection are isomorphic in the **homotopy** category. Reducing the two inverse maps and their homotopies modulo positive antiholomorphic forms yields inverse-up-to-homotopy smooth bundle complexes, because the differential preserves the ideal of positive forms. Their alternating classes in topological K-theory agree (the resulting mapping cone is contractible). This proves the comparison of ordinary de Rham characters with the algebraic ones. In particular no holomorphic structure on the individual terms of the original smooth graded bundle has been presumed.

## 5. Cyclic tensor operation: signs and an integral strengthening

When $K_t=0$, $A_t^2=-b^{0,2}I/\lambda$. Take a positive $n$ with $nB$ integral and a smooth line $L$ of a chosen integral lift with connection $\lambda F_L=nb$; adjusting any connection by a one-form gives this curvature. Form the tensor product **over Dolbeault forms**, with the graded tensor differential, on $V^{\otimes n}\otimes L$. Cross terms cancel, so the curvature is $-n b^{0,2}/\lambda+F_L^{0,2}=0$. The whole symmetric group acting on the first $n$ tensor factors with the Koszul signs commutes with the differential. For the $n$-cycle $c$, the eigenspaces are smooth graded subbundles by its constant polynomial idempotents, and their induced superconnections are integrable. Let $F_\zeta$ be the resulting algebraic perfect objects for $\zeta^n=1$.

Use an ordinary grading-preserving connection on $V$, not the curved Dolbeault operator, to compute the common topological character in §4. With $T=\exp(\lambda F_V)$ the tensor character is calculated with $T^{\otimes n}$. All entries are even forms and commute as scalars. In the cyclic supertrace a contributing chain of indices stays in one internal degree $q$, since $T$ preserves that degree. Its supertrace sign is $(-1)^{nq}$ and the cyclic Koszul sign is $(-1)^{(n-1)q^2}$, with product $(-1)^q$. Summing the contracted indices gives $\operatorname{str}(T^n)$. Therefore
$$
 \sum_{\zeta^n=1}\zeta\operatorname{ch}(F_\zeta)
 = e^{nB}\sum_k n^k\operatorname{ch}_k(V)=\sum_l n^l w_l.
$$
The normalized field trace in the draft is valid. Better, all eigenobjects for roots of the same exact order $d\mid n$ are isomorphic: conjugation of $c$ to $c^a$ by a permutation realizes every $a\in(\mathbf Z/n)^\times$, and these units surject onto $(\mathbf Z/d)^\times$ by prime powers and CRT. Such permutations are closed isomorphisms of superconnections; GAGA gives algebraic isomorphisms. The primitive $d$th roots sum to $\mu(d)$ by Möbius inversion. For any one primitive root $\zeta_d$ of each order,
$$
 U_n=\sum_{d\mid n}\mu(d)[F_{\zeta_d}]\in K_0(X_t),\qquad
 \operatorname{ch}_l(U_n)=n^l w_l.
$$
This can be represented by a single perfect complex using direct sums and shifts. In rational cohomology $l!n^l w_l$ is the image of an integral cycle, by the integral Newton polynomials in algebraic Chern classes for each resolution term (see [Stacks, §42.45](https://stacks.math.columbia.edu/tag/02UM)). This is a statement about the image modulo torsion, not an integral Hodge conjecture. There is no division by rank, no extraction of roots and no substitution of the ordinary tensor character for the cyclic character.

## 6. Additional deformation consequences

**Return lemma.** Suppose the original, unrestricted cone is zero. On a sufficiently near Hodge fibre on which $B+\gamma$ is of type $(1,1)$ for some integral $\gamma$, choose a closed $(1,1)$ representative $h$ of $B+\gamma$. Tensor the *single* curved model by a smooth line of class $-\gamma$ and curvature $(b-h)/\lambda$. This is integrable and gives an ordinary algebraic perfect complex $F$ with
$$
 e^{B+\gamma}\operatorname{ch}(F)=w_t.
$$
Moreover **its unrestricted cone is again zero**, uniformly over these returns. No bound on $\gamma$ is needed.

Indeed the endomorphism differential on the untwisted model is just $D_t=[A_t,-]$, independent of the line; it squares to zero because $A_t^2$ is scalar. The normalized Atiyah cocycle is $H_t-hI$ using the line connection also in the $(1,0)$ part. This computation applies to the integrable superconnection even before choosing a holomorphic resolution: for a degree-zero closed homotopy equivalence $f$ between models with operators $A,A'$ and $(1,0)$ parts $P,P'$, one has
$$
 [A',P']f-f[A,P]=d_{\rm Hom}(P'f-fP).
$$
The parenthesis is tensorial. Together with a homotopy inverse and cyclicity of supertrace this identifies all traced products with those on the ordinary Dolbeault resolution. In particular the trace equations for $H_t-hI$ are equivalent, triangularly, to those for $H_t$; $h$ is scalar and $\bar\partial$-closed. This removes potentially unbounded forms before taking limits.

If there were failing returns arbitrarily close, take nonzero $D_t$-harmonic representatives of cone vectors, normalized in $H^{s-1}$ with smoothly varying metrics. Both $D_t-D$ and $D_t^*-D^*$ tend to zero as maps $H^{s-1}\to H^{s-2}$. The estimate of §1 gives a nonzero central harmonic limit. The traced products with $H_t$ converge and their scalar harmonic projections are zero, hence so are the central classes. This contradicts the central cone condition. The same estimate applied to orthonormal systems in each degree bounds nearby Ext dimensions above by their central values. In the fixed-vector-only variant one must keep the symmetry on the endomorphism model and can conclude only the corresponding fixed-vector assertion. This lemma allows repeated ordinary returns of the type used in [the semiregular-seed review, §4](ix-semireg-seed-ref.md) without a chosen family of holomorphic untwisting lines.

**Harmonic parameters.** One can solve with $A=A_t^0+\xi+u$, $\xi\in\mathcal H^1(D)$ and $u$ coexact. The same proof applied to sequences $(t,\xi)\to(0,0)$ gives $K=0$ for *every* small $\xi$ at the specified Hodge points. At fixed $X_0$ the solution is holomorphic in $\xi$ by complex implicit functions and $d_\xi u(0)=0$ since $D\xi=0$. This gives actual unobstructed harmonic parameters, not just a count of equations. To see holomorphic dependence in higher Sobolev orders throughout a small parameter ball, the slice derivative remains invertible at the original order by openness; solutions of its linearized equation with higher-order data gain the missing derivatives by adding $DD^*$ as above and using elliptic regularity. Thus the high-order implicit functions agree locally by uniqueness. At $t=0$ one can add $\bar\partial_{\xi}$ to obtain an integrable superconnection on the product with that ball, since the coefficients are holomorphic in $\xi$. The local statement [Bondal–Rosly, Cor. 3.10](https://arxiv.org/pdf/2211.11112) gives a local analytic perfect family here; no global compactness theorem on the parameter ball is needed. This is not a claim of a fine moduli space or of holomorphic dependence on all complex-structure parameters.

**Spreading cycles.** In the global remark use a smooth projective morphism of complex algebraic varieties over an irreducible base and a *global flat section*. For each codimension take finite fibre products of relative Hilbert schemes for prescribed Hilbert polynomials and fixed rational coefficients; these form a countable collection projective over the base. Cycle classes of the top-dimensional parts of the universal flat subschemes are locally constant in the pulled-back local system. Equivalently, on a smooth resolution of each irreducible parameter component use the universal flat family: its total cycle class restricts to the fibre classes by flatness, and the resolution is surjective. Keep the components on which the specified equality holds. This relative-Hilbert argument is also described in [Voisin, *The Hodge conjecture*, §4.2, after Thm. 6](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/voisinhodge.pdf#page=18). Their proper images are closed; Baire on a nonempty analytic open and irreducibility give one surjective image. This argument gives algebraicity throughout from algebraicity on an open, not from one special fibre alone.

## 7. Strictness in the minimum dimension for **every** power

Fix $r\ge2$. We construct a smooth projective $X$ of dimension $2r$ and a simple rigid bundle $E$ of rank $r$ for which power $r$ cannot be omitted, even when **all** lower-power tests are kept.

Take a smooth connected complete intersection surface $Z$ with a free action of $C_2\times C_r$ and $\chi(\mathcal O_Z)>2r$. Here is the existence argument. In arbitrarily many copies of the regular representation every nonidentity projective fixed locus has codimension greater than two. In the finite projective quotient take successive sufficiently high general hypersurfaces to cut a surface avoiding the bad locus and smooth on the free quotient, and pull them back. These are complete intersections, connected by the Koszul resolution, and smooth by étaleness on the free locus. This is the construction of [Rungtanapirom, Prop. 2.1, Steps 1–4](https://arxiv.org/pdf/1709.01835#page=4) over $\mathbf C$. The degrees upstairs can all be the same sufficiently large $D$. In $\mathbf P^N$, $N\ge4$, adjunction gives $K_Z=\mathcal O_Z((N-2)D-N-1)$; for $D$ large this dominates $\mathcal O_Z(D-1)$ whose sections include all degree-$(D-1)$ polynomials injectively. Also $H^1(\mathcal O_Z)=0$ by the Koszul resolution. This proves the desired Euler bound.

Put $Y=Z/C_2$, let $\tau$ generate the residual free $C_r$-action, and set $W=H^2(\mathcal O_Y)^\tau$. Then $H^1(\mathcal O_Y)=0$ and $W\ne0$: the quotient $Y/\tau$ has $\chi(\mathcal O)=\chi(\mathcal O_Z)/(2r)>1$ by étale Riemann–Roch. The sign line $L$ of $Z\to Y$ has $H^0(Y,L)=H^1(Y,L)=0$ from the eigenspace decomposition of $H^*(\mathcal O_Z)$, and is $\tau$-linearized because the two groups commute.

On $Y^r$ let
$$
 g(y_1,\ldots,y_r)=(y_2,\ldots,y_r,\tau y_1),\qquad g^r=\Delta\tau.
$$
This cyclic group of order $r^2$ acts freely. Indeed if $g^k$ fixes a point, putting $d=\gcd(k,r)$ and iterating $r/d$ times gives $\tau^{k/d}$ fixing every coordinate, so $r\mid k/d$. As $k/d$ and $r/d$ are coprime, $d=r$ and $r^2\mid k$. Form the étale tower
$$
 Y^r\longrightarrow T=Y^r/\langle g^r\rangle\xrightarrow{\pi}X=Y^r/\langle g\rangle.
$$
Descend $\mathrm{pr}_1^*L$ to a line $M$ on $T$ by the linearization and put $E=\pi_*M$. It becomes trivial after the finite étale cover $Z^r\to X$, so $\operatorname{At}(E)=0$ (pullback commutes with Atiyah classes and is injective here by trace).

The pullback $\pi^*E$ is the sum of the $r$ translates $M_i$, which further pull back to $\mathrm{pr}_i^*L$ on $Y^r$. For $i\ne j$ all $\operatorname{Ext}^k(M_i,M_j)$ with $0\le k\le2$ vanish: after pullback the two different factors carrying the sign line each have cohomology only in degree two. Finite étale pullback is injective and descent is by invariants. The deck group acts transitively and freely on the diagonal summands, so
$$
 \operatorname{End}(E)=\mathbf C,\quad \operatorname{Ext}^1(E,E)=0,\qquad
 \operatorname{Ext}^2(E,E)\simeq H^2(\mathcal O_T)=\bigoplus_{i=1}^r W_i,
$$
where $W_i$ is a copy of $W$ in factor $i$. Indeed the data on the first diagonal block determine the translates on every other block. Let $x=\sum x_i$ denote this first block on $Y^r$. The pullback of $\operatorname{tr}(a^j)$ is $\sum_{k=0}^{r-1}(g^{k*}x)^j$; $g^*$ merely cycles the $W_i$. No positive-Atiyah-power tests contribute. The linear kernel is $\sum_i x_i=0$, of dimension $(r-1)\dim W$.

Suppose the traces vanish for $1\le j\le r$. In each $j$-fold Künneth component supported on $j$ distinct factors project to $W^{\otimes j}$ and apply the same functional $\ell\in W^*$ in each slot; add over the subsets of factors. Since $x_i^2=0$ on a surface and the degrees are even, the result is
$$
 r j!\ e_j(\ell(x_1),\ldots,\ell(x_r))=0
$$
with $e_j$ the elementary symmetric polynomial. All roots of the resulting monic polynomial are zero. Varying $\ell$ gives $x_i=0$ for every $i$. Thus the full cone is zero. But for a primitive $r$th root $\zeta$ and $0\ne v\in W$, the choice $x_i=\zeta^{i-1}v$ is a primitive eigenvector for cycling. Its powers through $r-1$ have zero cyclic trace and its $r$th power has nonzero trace in $W^{\otimes r}$. This proves the strictness assertion. The dimension $2r$ is the smallest allowed by the bidegree of the $r$th power.

**Explicit fourfold.** For $r=2$ one can take $Z\subset\mathbf P^6$ cut out by four diagonal quadrics with coefficient matrix any $4\times7$ matrix having every four columns independent (e.g. Vandermonde at seven distinct numbers). Give the coordinates the characters of $C_2^2$ with multiplicities $1,2,2,2$, the first trivial. All nonidentity fixed points have at most four nonzero coordinates, impossible on $Z$ by the column condition. The preimage of the kernel plane by coordinate squaring has dimension two; every point has at least five nonzero coordinates, so the Jacobian has full rank. Adjunction gives $K_Z=\mathcal O_Z(1)$, $p_g=7$, $q=0$, $\chi=8$. Thus $\dim W=1$ and the ordinary fourfold example has $\operatorname{ext}^2=2$ with a **one-dimensional** linear kernel. On that line $(v,-v)$ the square trace pulls back to $-4v\boxtimes v\ne0$ for $v\ne0$.

**Rank zero and nonzero character.** The bundles above themselves have rational character just their rank. For a rank-zero example replace $E$ by $E\boxtimes\mathcal O_p$ on $X\times\mathbf P^1$. Since $\operatorname{Ext}^1(E,E)=0$ and $\operatorname{Ext}^2(\mathcal O_p,\mathcal O_p)=0$ on the curve, second Ext is unchanged. The traced tests are now zero except at cotangent power one, where they give the original traces multiplied by the nonzero point class up to normalization. Indeed $\operatorname{At}(E)=0$, $\operatorname{tr}(1_{\mathcal O_p})=0$, and the trace of the Atiyah class of $\mathcal O_p$ is a nonzero scalar times $[p]$ by its two-term line resolution. This keeps the strict $r$th-power requirement and the character $r\,\mathrm{pr}_2^*[p]$ is nonzero while every ordinary tensor power of order at least two has zero rational character.

More generally $E\boxtimes F$ works for any simple perfect **sheaf** $F$ with injective linear test and $\operatorname{ch}(F)\ne0$. Second Ext splits as the two second Ext spaces, and in the linear tests the two parts have antiholomorphic degree two and zero on $X$ respectively, so cannot cancel. The second part is detected by $r$ times the linear test for $F$; the first is detected by the original trace times the traced Atiyah powers of $F$, at least one of which is nonzero by the Chern character formula. On the remaining kernel the same reasoning applies at every power. This includes the multiplier-two graph ideal of [IX.68, §2](../proofs/ix-semireg-seed.md), using its established linear injectivity. It adds an obstruction-theoretic example, not more negative directions to its Mukai block.

## 8. A non-flat K3 fixed-vector example, and ordinary quotients

Let $S=(x^4+y^4+z^4+w^4=0)\subset\mathbf P^3$. On $(x,y)$ use the quaternion group $Q_8$ generated by $(ix,-iy)$ and $(y,-x)$, fixing $z,w$. It preserves the equation and has determinant one, hence preserves the holomorphic residue. At $p=[0:0:1:\eta]$, $\eta^4=-1$, the tangent representation is the irreducible two-dimensional determinant-one representation $U$ (the $x,y$ coordinates are local parameters). Put $J=I_p$ and on $S\times S$ take $F=J\boxtimes J$ with diagonal action. An equivariant bundle resolution of $J$ is obtained by evaluating a sufficiently positive equivariant twist and taking its kernel, locally free since $J$ has projective dimension one.

One has $\operatorname{Hom}(J,J)=\mathbf C$ by double dual, $\operatorname{Ext}^2(J,J)\simeq H^2(\mathcal O_S)$ via trace by Serre duality, and $\operatorname{Ext}^1(J,J)=U$. For the latter, $\operatorname{Hom}(J,\mathcal O_p)=T_pS$ injects by the exact sequence of the point, as every $J\to\mathcal O_S$ is scalar times the inclusion. Riemann–Roch gives $\chi(J,J)=0$, hence the dimensions agree. The traced Yoneda pairing on $U$ is nondegenerate alternating by Serre duality. Therefore
$$
 \operatorname{Ext}^2(F,F)^{Q_8}=\mathbf C^2\oplus (U\otimes U)^{Q_8}=\mathbf C^2\oplus\mathbf C.
$$
The first two summands are detected by the plain trace since $J$ has rank one. The mixed line is killed by every linear component: on either K3 the traced terms with a degree-one Ext factor land in $H^{k+1}(\Omega^k_S)=0$ for every $k$. Here the Atiyah class of an exterior tensor product is the sum from the two factors, directly by the product connection. For a basis $u,v$ of $U$ the mixed generator is $a=u\boxtimes v-v\boxtimes u$; with the graded product
$$
 \operatorname{tr}(a^2)=-2\operatorname{tr}(uv)\boxtimes\operatorname{tr}(uv)\ne0.
$$
Thus the fixed **linear** test fails and the fixed cone is zero. This example is about the fixed formulation: the unrestricted mixed space includes decomposable isotropic vectors. It is not a nonzero-period kernel.

For an ordinary version take a smooth complete-intersection threefold $T$ with free $Q_8$ action by [Rungtanapirom, Prop. 2.1](https://arxiv.org/pdf/1709.01835#page=4). Then $H^1(\mathcal O_T)=H^2(\mathcal O_T)=0$. Descend $J^{\boxtimes b}\boxtimes\mathcal O_T$ to $(S^b\times T)/Q_8$ for any $b\ge2$. Finite étale descent and Künneth show the **ordinary** second Ext downstairs has $b$ scalar directions and one mixed invariant line per pair of indices. The scalar directions are detected by trace, the $\binom b2$ mixed lines are exactly the entire linear kernel. For a sum of mixed vectors, cross terms from distinct pairs have a singleton degree-one factor with zero trace. Each pair's square has the nonzero coefficient above in its own $H^2(\mathcal O_S)\otimes H^2(\mathcal O_S)$ Künneth slot; all untouched factors have rank one. Pullback on scalar cohomology is injective, so the single vector-valued square test cuts the whole linear kernel down to zero downstairs. These are non-flat rank-one sheaves with nonconstant character (upstairs $\prod_i(1-[p]_i)$) and arbitrarily large linear excess.

The examples distinguish the hypotheses on actual objects. They do not show that the cycle classes exhibited here were inaccessible by other means, or supply a missing multiplier-two seed for Picard rank one.
