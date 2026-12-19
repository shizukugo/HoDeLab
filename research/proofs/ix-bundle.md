# Original-base transfer, Hodge lines, and the local budget of a genus-five detector

**Scope.** Internal proof, not externally certified. The conditional input is an *actual* pencil and a nonscalar return, not simply cubic Hodge endomorphisms of a K3. The results below include an integral transfer **without** a section or odd multisection, a local test on any loop, exact conductors (including additive reduction), positivity forcing a maximal unipotent, and an absolute-simplicity and monodromy result. They supply obstructions and a descent criterion, not a nonscalar example. All fields of constants are complex.

## 1. Which action is multiplicative?

Let $S$ be a K3 surface with $\operatorname{Pic}S=\mathbf ZH$, $H^2=2$, and $E=\operatorname{End}_{\rm HS}T(S)_{\mathbf Q}$ totally real cubic. Resolve a pencil after deleting fixed components by $p:Y\to S$ and let $f:Y\to B=\mathbf P^1$ have geometrically connected smooth generic curve $C/K$, $K=\mathbf C(t)$, and Jacobian $J$. Write $F=nH-\sum_{i=1}^r m_i e_i$ for the fibre class, with $H$ pulled back and $e_i$ the **total** exceptional classes, $m_i>0$. Thus
\[
\sum m_i^2=2n^2,\qquad \sum m_i=2g-2.
\]
No assumption of reduced fibres is made. For a second such pencil use primes. The objects are pencils with a common, identified base, not just the surfaces.

Over a finite separable extension giving points on the two generic curves, the Poincaré construction identifies homomorphisms $J\to J'$ with rigidified divisor classes on $C\times C'$ ([Milne, *Jacobian Varieties*, Cor. 6.3](https://www.jmilne.org/math/xnotes/JVs.pdf#page=20)). Removing the rigidifications amounts to dividing out the two pullbacks. Taking norms, then dividing by the extension degree, gives the identification over $K$ with rational coefficients, on both kernel and image: a principal equality modulo pullbacks norms to such an equality and a $K$-homomorphism norms to its degree multiple. Close the divisors in $Y\times_B Y'$ and then use this cycle in $Y\times Y'$. A pullback from a curve factor closes over a curve in one surface; vertical corrections over finitely many base points have both projections of dimension at most one. They kill transcendental cohomology by the degree pairing or its adjoint. Rational equivalences can be closed on the relative product (clear the finitely many bad parameters). Thus this gives actual algebraic correspondences, also after pushing by the two blowdowns. On fibre $H^1$ the covariant convention for $u:J\to J'$ is $(u^\dagger)^*$, not $u^*$; transpose represents the polarization adjoint by Poincaré duality.

Here is an independent multiplicativity check useful for integrality. Take a nonempty affine open $j:U\hookrightarrow B$ of smooth fibres, shrinking to spread the finitely many maps in use, and put $V=R^1 f_{U*}\mathbf Z$. For coefficients $R=\mathbf Z$ or $\mathbf Q$, smooth Leray gives a canonical identification
\[
 \ker[H^2(Y_U,R)\to H^0(U,R^2 f_{U*}R)] = H^1(U,V_R).
\]
Indeed $U$ has the homotopy type of a graph. It works as well over punctured discs. The kernel of restriction to these punctured discs in $H^1(U,V_R)$ is $H^1(B,j_*V_R)$ by Leray for $j$. Write $L$ for the span of all fibre components in $H^2(Y,\mathbf Q)$, including $F$. Classes orthogonal to $L$ restrict to zero over sufficiently small whole discs at the missing values: a proper central fibre computes the cohomology in the shrinking limit by proper base change, and its $H^2$ is measured by evaluation on its reduced components. This holds integrally too. Conversely any parabolic class, viewed on $Y_U$, glues by Mayer–Vietoris to **zero** over those whole discs, because it vanishes over each punctured disc. Such a lift is orthogonal to $L$. Over $\mathbf Q$ the restriction kernel on $H^2(Y)$ is the span of the removed components, by localization (delete their finite singular/intersection locus first). The radical of $L$ is $\mathbf Q F$: the vertical intersection matrix in each fibre is negative semidefinite with kernel the full multiplicity vector. Indeed for $D=\sum N_i D_i$ a connected fibre and $x_i$ rational,
\[
 (\sum x_i D_i)^2=-\sum_{i<j}N_i N_j(D_iD_j)(x_i/N_i-x_j/N_j)^2.
\]
Consequently
\[
 L^\perp/\mathbf Q F\ \xrightarrow{\sim}\ H^1(B,j_*V_{\mathbf Q}). \tag{1}
\]
This is an isomorphism on the indicated quotient, not a choice of a splitting of the decomposition theorem. The direct summand $T(S)_{\mathbf Q}$ injects.

Restriction of the closed correspondence over $U$ acts on the smooth Leray term by the indicated map of local systems: after dropping pullbacks and shrinking one can normalize each dominating correspondence and use pullback and relative trace along its two finite maps. These operations on the Leray edge are just the maps induced by pullback and trace on fibre cochains (equivalently relative cup product with the divisor class and projection). The trace can also be defined by orientation duality for proper maps of smooth families of the same relative dimension; no étaleness of the curve correspondence is needed. An absolute correspondence sends $T$ to $T'$ since its transpose sends divisors to divisors. Thus **injectivity** on $T'$ proves that the action of a composite is the composite of the closure actions: their classes have the same restriction on the common smooth open. The diagonal is the identity. This bypasses any question of a self-intersection of base diagonals. In particular the maps on $T$ are multiplicative even if the representatives on singular fibres are not canonical.

## 2. Integral transfer without a multisection hypothesis

**Claim.** For these degree-two Picard-one targets, any $u\in\operatorname{Hom}_K(J,J')$ sends $T(S)_{\mathbf Z}$ into $T(S')_{\mathbf Z}$ by the rational closure action. The statement does **not** assert existence of an integral divisor representing $u$ on the generic square.

Let $z\in T(S)_{\mathbf Z}$. Its restriction is integral parabolic by §1. The integral $u$ acts integrally on the local systems (the Jacobian polarizations are principal), so its image is still integral parabolic. The integral gluing above gives $x\in H^2(Y',\mathbf Z)$ orthogonal to every vertical component. Put $z'=\Psi(u)z\in T(S')_{\mathbf Q}$. The rational restrictions agree, so by (1)
\[
 x=z'+qF',\qquad q\in\mathbf Q.
\]
The exceptional coefficients $-qm'_i$ of $x$ are integers, by the integral orthogonal blowup decomposition. Let $d=\gcd_i m'_i$. Then $qd\in\mathbf Z$ and $d^2\mid 2(n')^2$, whence $d\mid n'$ prime by prime, **including at 2**. Thus $qF'$ is integral and so is $z'$. This proves the claim. It works more generally for a primitive polarization of squarefree square. A nonsquarefree square does not give the last divisibility by this argument.

Apply also to the transpose. For a self-map the integral closure action preserves both $T_{\mathbf Z}$ and its dual. Unimodularity of the K3 lattice and primitivity of $\mathbf ZH$ give $T_{\mathbf Z}^\vee/T_{\mathbf Z}\simeq\mathbf Z/2$. The action yields a **unital ring character**
\[
 \operatorname{End}_K J\longrightarrow\mathbf F_2. \tag{2}
\]
An integral $K$-endomorphism whose action **on $T$ only** is annihilated by a monic polynomial with no mod-two root is impossible. The polynomial need not kill the other isotypic factors. This removes the need to assume that a particular integral generic homomorphism has an odd-degree divisorial lift in this degree-two setting. It does not make rational projectors integral.

## 3. Selection, the original Hodge bundle and extension of the eigenlines

Polarized isogeny decomposition over $K$ writes $\operatorname{End}^0_K J$ as a product of matrix algebras over division rings. By §1 its homomorphism to $E$ is unital. Exactly one central primitive projector maps to one. Its simple block embeds in a field, hence is a commutative field occurring with multiplicity one. If the return is nonscalar that field is $E$ because the degree is prime. This also applies to both ends of a nonscalar arrow between two pencils on the same surface: the two adjoint composites act by $u^2\notin\mathbf Q$ for $u\in E\setminus\mathbf Q$, since the cup adjoint fixes the totally real cubic. The selected abelian variety has dimension divisible by three by the $E$-action on first homology. For $g=5$ write
\[
 J\sim_K A\times W,\qquad \dim A=3,\quad \operatorname{End}^0_K A=E,\quad \dim W=2.
\]
The summands are orthogonal since nonisogenous. The Rosati action on $E$ is trivial and the polarization is the trace of a nondegenerate alternating $E$-form (use the nondegenerate trace pairing). Every loop on rational cohomology is therefore in $\mathrm{SL}_2(E)\times\mathrm{Sp}(W_{\mathbf Q})$, the last factor of rank four on cohomology. Here and below $V_A,V_W$ denote the corresponding rational local systems. There is no assumption that they split the integral lattice.

Let $\Omega$ generate $H^0(Y,K_Y)$ and write $\Omega=dt\wedge\eta$ in a base coordinate, suppressing pullback signs. For a generic correspondence, fibrewise pull–trace on $\eta$ is the action of its closure on $\Omega$ divided by $dt$, since the two projections have the same base parameter. This follows on the dense locus of distinct sheets and hence for the resulting regular forms. In particular $\eta$ lies in the selected factor and in the single real embedding of $E$ giving the action on $H^{2,0}$. This is a test on an actual differential of the pencil.

The original bundle $\mathcal F=f_*\omega_{Y/B}$ is torsion free, hence a rank-$g$ vector bundle. Write its splitting degrees as $d_i$. We have
\[
 h^0(\mathcal F(-2))=1,\quad h^0(\mathcal F(-1))=g+1.
\]
The first equality is $p_g(Y)=1$. For the second apply $0\to K_Y\to K_Y(F)\to K_F\to0$ at a smooth fibre and $H^1(Y,K_Y)=0$. Thus $\sum\max(d_i-1,0)=1$ and $\sum\max(d_i,0)=g+1$: precisely one degree is two, all others one. This uses no semistability.

The eigenprojectors extend on this very bundle, **not** on an unspecified pullback extension. Locally a holomorphic relative form $\xi$ on the punctured smooth family extends in $\mathcal F$ iff $dt\wedge\xi$ extends as a holomorphic two-form on the total space, iff $\int\|\xi_t\|^2\,d\mathrm{area}(t)$ is locally finite, by Fubini and the fibre Hodge norm. For the last implication, holomorphic coefficients square integrable across a smooth divisor have no negative Laurent terms; remove the remaining isolated points by Hartogs. Multiplicities do not change this argument on the smooth total surface. The real eigenprojectors and block projectors are orthogonal for the fibre Hodge norms, hence preserve this extension. In the real rank-two summands of $A$ the Hodge lines are rank one. Because the unique $\mathcal O(2)$ comes from $\Omega$, the exact splitting is
\[
 \mathcal F_A=L_0\oplus L_1\oplus L_2=\mathcal O(2)\oplus\mathcal O(1)\oplus\mathcal O(1),\qquad
 \mathcal F_W=\mathcal O(1)^2. \tag{3}
\]
In particular $\eta$ is a local **frame** of $L_0$ in every base coordinate, also at bad values. The real projectors are complex-linear on the complexified flat bundle; preservation of the extension gives holomorphic idempotents since one can apply them to a holomorphic frame. This proof does not assume that an extension of the Néron model is abelian.

## 4. Exact parabolic, Mordell–Weil and Euler budgets

Let $c_s$ be the number of distinct irreducible components of the fibre at $s$ minus one, $c=\sum c_s$. The dimension of $L$ is $1+c$ by the vertical intersection formula in §1. The algebraic part of (1) identifies with $J(K)\otimes\mathbf Q$: all generic divisors lift by closures on $Y$, the kernel is vertical by closing a rational function, and $\operatorname{Pic}^0(Y)=0$. Rational Picard-scheme points give divisor classes after a finite extension and norm yields a nonzero multiple, enough rationally. Degree zero imposes orthogonality to $F$; correct by rational vertical components to be orthogonal to each, uniquely modulo $\mathbf Q F$, using their intersection matrix. This identification respects generic endomorphisms. In fact relative closures take components to vertical classes and so do their transposes (all supports lie over equal base parameters), and on degree-zero restrictions the generic divisor action is precisely the Jacobian map. It follows that
\[
 \operatorname{rank} J(K)=r-1-c=3h+b,\qquad h=\dim_E(A(K)\otimes\mathbf Q),\quad b=\operatorname{rank} W(K),
\]
\[
 \dim H^1(B,j_* V_A)=21+3h,\qquad \dim H^1(B,j_* V_W)=b. \tag{4}
\]
Here $b$ is a rank, not the dimension of $W$. Equivalently the algebraic rank is that of the quotient of $\operatorname{NS}(Y)_{\mathbf Q}$ orthogonal to $L$ modulo $F$. The rational parabolic decomposition in (4) uses the algebraic action on this quotient and the action on $T$, not an assumption that every local invariant is algebraic.

There are no global invariant vectors. One elementary proof avoids a fixed-part theorem: if $k$ values are removed, localization and $H^1(Y)=0$ identify $H^1(Y_U,\mathbf Q)$ with the kernel of the map from the span of the $k+c$ formal removed components to $H^2(Y,\mathbf Q)$. Its dimension is $k-1$, precisely the base contribution in smooth Leray. The dual local system has the same vanishing by the polarization. The Euler formula for $j_!\to j_*$ (quotient the point invariant stalks; top cohomology zero by duality) now gives for the local defects $d_{A,s}=\operatorname{rank}(M_s-I)|_{V_A}$ and similarly $d_{W,s}$:
\[
 \sum d_{A,s}=33+3h,\quad \sum d_{W,s}=8+b,\quad \sum(d_{A,s}+d_{W,s}+c_s)=40+r. \tag{5}
\]
Even locally
\[
 e(Y_s)-e(C_t)=c_s+d_{A,s}+d_{W,s}. \tag{6}
\]
For detail, $H^1(Y_s,\mathbf Q)$ injects into the invariant part of the nearby $H^1$. Use a small tube, or take the shrinking limit. Removal of the central divisor is injective in degree one by localization. In the punctured tube the kernel of restriction to a smooth fibre is the pullback of $H^1(\Delta^*)$. A class from the whole tube cannot be a nonzero such pullback, by evaluation on a little meridian at a general point of any component: it bounds in the tube and projects with nonzero degree. Thus $b_1(Y_s)\le 10-d_{A,s}-d_{W,s}$. Since the reduced fibre is connected with $b_2=1+c_s$, this gives $\ge$ in (6). The sum of the left sides is $e(Y)-2e(C_t)=24+r+16=40+r$ by stratification, so equality holds at each point. This also proves local invariant equality rationally without assuming a semistable total family.

Let $u$ count nonidentity unipotents on $A$ with eigenvalue $+1$, and $v$ count all values with no fixed vectors on $A$ (including $-I$ and negative unipotents). The remaining values have identity on $A$. Indeed an $E$-linear $2\times2$ matrix of determinant one has a fixed vector just when its trace is 2, and the rank is the same at all embeddings. Thus
\[
 \boxed{u+2v=11+h.} \tag{7}
\]
In the semistable case $v=0$, exactly $11+h$ fibres use three vanishing dimensions on $A$, and $8+b$ vanishing dimensions altogether belong to $W$ with at most two per fibre. An individual separating node counts on the component side, not on the defect side. For the profiles $(n;m_i)=(2;1^8),(3;3,2,2,1),(4;4,4),(5;7,1)$, the respective $3h+b+c$ are $7,3,1,1$. These are all the partitions by the two equations of §1. In particular $h\le2$ and $h=0$ for the two-centre profiles.

## 5. A trace filter on **every** loop

For any loop $M=(M_A,M_W)$ set $a=\operatorname{tr}_E M_A\in E$. The characteristic polynomials on both rational blocks are integral by intersecting each with the full integral lattice; $a$ is an algebraic integer. Put $D=M+M^{-1}$. Then $D|_A=a$ by Cayley–Hamilton. If $\det(x-M_W)=x^4-sx^3+px^2-sx+1$, the monic polynomial $q(X)=X^2-sX+p-2\in\mathbf Z[X]$ kills $D|_W$ by the same identity, even for nondiagonalizable $M_W$. Hence
\[
 q(D)=(q(a),0),\qquad Dq(D)=(a q(a),0)
\]
are **rational generic endomorphisms**, since $E$ acts over $K$ on the selected summand. We do not claim that $D$ itself is generic. Both displayed endomorphisms are integral: they preserve the original full Betti lattice, and if $Nf$ is an integral $K$-endomorphism for a rational $f$ preserving this lattice, it kills $J[N]$ on a smooth fibre, then on generic torsion by finite étale continuation, and factors through $[N]$ over $K$.

It follows that $\operatorname{Norm}_{E/\mathbf Q}(X-a)$ has a linear factor modulo two. Otherwise $\mathbf Z[a]/2=\mathbf F_8$; $q(a)$ is nonzero there and at least one of $q(a),a q(a)$ is outside $\mathbf F_2$. The characteristic polynomial of multiplication by that element on the order $\mathbf Z[a]$ reduces to an irreducible cubic. It annihilates its action on $T$ (the selected field maps isomorphically, possibly by a different identification), contradicting (2). In addition if $q(a)$ is a unit of the ring of algebraic integers of $E$, a polynomial with integral coefficients and zero constant term takes $q(a)$ to one by its unit minimal polynomial. Then the selected orthogonal projector is integral. A nontrivial integral self-adjoint idempotent would split the principally polarized Jacobian as a polarized product, impossible: its theta divisor is a translate of the irreducible image of the degree-$(g-1)$ symmetric power, whereas a product's unique theta divisor up to translation is reducible (see [Milne §§5–6](https://www.jmilne.org/math/xnotes/JVs.pdf#page=21)).

For a local loop the eigenvalues are roots of unity. One can see this with no reduction assumption: resolve the fibre to normal crossings with multiplicities $N_i$. Writing $D_i^\circ$ for its components minus crossings, the alternating characteristic polynomial is
\[
 \frac{\det(1-tM\mid H^1)}{(1-t)^2}=\prod_i (1-t^{N_i})^{-\chi(D_i^\circ)}. \tag{8}
\]
Indeed on a smooth component stratum the nearby transversal points are cyclically permuted; over a crossing the nearby pieces are annuli and their alternating trace for every iterate is zero. Stratify and add these alternating traces, using compact-support Euler characteristic on each stratum, and exponentiate the power sums. This also follows by cutting out small crossing bidiscs, using the finite coverings of the remaining components and gluing annuli along circles, whose alternating traces are zero. Blowups over the missing fibre do not affect the nearby monodromy. The factors in the denominator are the two trivial actions in degrees zero and two. Thus for the eigenvalue order $m>2$, $[\mathbf Q(\zeta_m+\zeta_m^{-1}):\mathbf Q]=\varphi(m)/2$ divides three on $A$. The cubic cases $m=7,14,9,18$ have trace minimal polynomials $X^3+X^2-2X-1$ and $X^3-3X+1$ and their sign changes, all irreducible modulo two, excluded above. Consequently
\[
 a_s\in\{2,-2,0,1,-1\} \tag{9}
\]
for every local loop. All three real embeddings have the **same** trace here, not necessarily for arbitrary loops.

## 6. Additive correction, forced unipotence, and geometric detection

For $L_i$ of (3), use the squared Hodge norm of a nonvanishing holomorphic frame. Near each value $s$ in local coordinate $t$ it is comparable to
\[
 |t|^{-2\delta_{is}}(1+|\log |t||)^{\epsilon_s}.
\]
The exact possibilities are as follows; a noncentral trace $\pm2$ here means a Jordan block, not the scalar matrix.

| $M_s$ on the $E$-plane | $\delta_{is}$ | $\epsilon_s$ |
|---|---:|---:|
| $I$ | $0$ | $0$ |
| positive unipotent, nonidentity | $0$ | $1$ |
| $-I$ | $1/2$ | $0$ |
| negative unipotent, nonscalar | $1/2$ | $1$ |
| trace $1$ | $1/6$ or $5/6$ | $0$ |
| trace $0$ | $1/4$ or $3/4$ | $0$ |
| trace $-1$ | $1/3$ or $2/3$ | $0$ |

Here is a direct rank-two proof, including the choice of extension. In real symplectic coordinates the Hodge line is a holomorphic map to the upper half-plane, with frame periods $h(1,\tau)$ and norm proportional to $|h|^2\operatorname{Im}\tau$. For finite monodromy take $t=z^m$ killing it. The period map extends to an interior point, by the removable singularity theorem in the disc and the maximum principle. Use a complex linear functional that is an eigenfunctional of the finite monodromy and does not vanish on the limiting line. Its value on the frame transforms by a character and its absolute square is uniformly comparable to the norm on the cover. The $L^2$ condition of §3 forces its leading exponent in $z$ to be an integer $k>-m$ (Jacobian factor $|z|^{2m-2}$). If $k>0$ then division by $t$ is still $L^2$, contradicting that this is a frame. Hence $-m<k\le0$, $\delta=-k/m$, and the eigenvalues give the listed fractions. In the noncentral parabolic case choose coordinates with $\tau\mapsto\tau+\ell$, $h\mapsto\pm h$ after a turn. The bounded nonzero function $\exp(2\pi i\tau/|\ell|)$ extends holomorphically and its winding number $\operatorname{sign}\ell$ must be positive. Thus $\ell>0$, $\tau=(\ell/2\pi i)\log t+\text{holomorphic}$ and the same $L^2$ argument for $h$ on the sign cover gives the two logarithmic rows. Coordinate choices for periods versus cohomology may invert eigenvalues; the unordered alternatives and the positive translation statement use analytic continuation of the period map.

For each real period map $\tau_i$ the metric curvature gives the exact identity
\[
 \deg L_i=\sum_s\delta_{is}+\frac{1}{4\pi}\int_U\tau_i^*\frac{dx\,dy}{y^2}. \tag{10}
\]
Indeed $-\tfrac{i}{2\pi}\partial\bar\partial\log(|h|^2\operatorname{Im}\tau)$ on the smooth locus is the indicated area form. Comparing with a smooth metric on $L_i$ and integrating around small deleted circles gives the correction $\delta_{is}$; the log-log derivative tends to zero in the boundary integral. The preceding local expressions justify this comparison including derivatives, not just growth bounds: after finite cover the nonvanishing finite-case metric factor is smooth, and in the parabolic case the remaining term is log of a positive constant times $-\log|t|$ plus bounded smooth error inside that logarithm. The area vanishes exactly for a constant period map.

Every value counted by $v$ costs at least $1/6$ on **each** degree-one line. Hence $v\le6$. If $v=6$, both degree-one period maps are constant and all six traces are $1$ with their weights $1/6$. Constancy rules out nontrivial unipotents. Moreover a group fixing an interior point is abelian, so by faithfulness of a field embedding the original matrices commute, and the projection at $L_0$ commutes with a noncentral elliptic. It thus lies in a compact circle; since the finitely many local generators are finite order and commute, its image is finite. On a finite cover its period map is a holomorphic map to the disc extending over the compactification and hence constant. Formula (10) on $L_0$ would read $2=1+2j/3$, where $j$ of the six weights are $5/6$, impossible for integral $j$. Therefore
\[
 \boxed{v\le5,\qquad u=11+h-2v\ge1+h.} \tag{11}
\]
In particular there is a nontrivial **positive** unipotent on $A$, even without a semistability hypothesis. All three area terms are now strictly positive. More sharply, for $n_a$ counting trace $a$ additive values (including both negative scalar and negative unipotent for $a=-2$),
\[
 2n_1+3n_0+4n_{-1}+6n_{-2}<12.
\]
The exact weights on each degree-one embedding must satisfy the strict inequality in (10), so the smallest-weight count alone is not sufficient. The attempted simple-pole estimate for all finite nonscalar monodromies is false: the second exponent can be $\delta-1$ when $\delta>1/2$. See the [independent review, §4](../reviews/ix-bundle-ref.md) for the explicit elliptic counterexample $y^2=x^3+t^3x+t^5$ and corrected bound. No Wronskian bound is used in (10)–(12).

**Actual local geometry.** The table is applicable to $\eta=\Omega/dt$ itself by (3). On any normal-crossing resolution write $N_i$ for the fibre multiplicity and $k_i$ for the order of the pulled-back two-form on its component. Then
\[
 \delta_{0s}=1-\min_{N_i>0}\frac{k_i+1}{N_i}. \tag{12}
\]
To see this, integrate the nonnegative density $|t|^{-2\lambda}|\Omega|^2$ near the central fibre. By Fubini and the norm table its threshold for convergence is $\lambda<1-\delta_{0s}$. In normal-crossing coordinates it is exactly $\lambda<(k_i+1)/N_i$ for all vertical components, by integrating monomials. One can resolve the union with the zero divisor of $\Omega$; horizontal zeros impose no condition. In particular every nonreduced component away from the exceptional locus costs at least $1/2$. **Every critical point off the exceptional locus is detected on $A$.** For multiplicity $m>2$, the first blowup gives $(k+1)/N=2/m<1$. At a double point with two distinct tangent lines, the local equation is a node and the fibre norm grows at least logarithmically by integrating $dx/x$ on the plumbing annulus with the nonvanishing two-form coefficient. At a double point with repeated tangent line, blow up once: at the meeting point with the exceptional curve of multiplicity two the strict transform either has multiplicity at least two (next ratio at most $3/4$), or is smooth and tangent to that curve. In the latter case the next exceptional has $(k+1,N)=(3,3)$, and the ensuing triple point has next ratio at most $5/6$. This includes nonisolated double branches in the multiplicity-at-least-two case. Thus identity on $A$ is impossible at any such critical value, regardless of the reduction on $W$. No converse is asserted for singularities over the base cluster, where $\Omega$ has zeros.

## 7. Absolute simplicity and full connected monodromy

The unipotent furnished by (11) has logarithm $N$ on $V_A$ with $\operatorname{im}N=\ker N$ of rational dimension three. Every geometric generic endomorphism is defined over a finite extension and commutes with a power of this loop, hence with $N$. Work on one common cover for a rational basis of the finite-dimensional geometric endomorphism algebra $D=\operatorname{End}^0_{\overline K} A$. Restriction to $\operatorname{im}N$ has square-zero kernel: a kernel element kills $\operatorname{im}N$ and maps all of $V_A$ into $\ker N=\operatorname{im}N$. Since $D$ is semisimple, this ideal vanishes. Thus $E\subset D\subset M_3(\mathbf Q)$ acting irreducibly on the three-space. Its commutant lies in the commutant $E$ of the regular field action, so is $E$ or $\mathbf Q$. By semisimplicity and double centralizer $D=E$ or $M_3(\mathbf Q)$. In the latter case Galois acts through a finite group of matrix algebra automorphisms fixing $E$ pointwise, hence by conjugation through $E^\times/\mathbf Q^\times$. This group has no nontrivial torsion: if $x^m$ is rational, all real conjugates differ by signs, giving at most two distinct conjugates and hence $x\in\mathbf Q$. All endomorphisms would then descend, contradicting $\operatorname{End}^0_K A=E$. Therefore
\[
 \operatorname{End}^0_{\overline K} A=E.
\]
In particular $A$ is absolutely simple; no finite extension can exchange it with a subfactor of the twofold $W$.

In fact the algebraic monodromy on $A$ is $\operatorname{Res}_{E/\mathbf Q}\mathrm{SL}_2$. Here are details to avoid assuming that the monodromy commutant is automatically a Hodge algebra. Each real projection contains a nontrivial unipotent. If its entire group fixed that cusp, all local generators would be upper triangular with diagonal $\pm1$ by quasi-unipotence, hence projective translations. Every nonzero translation for a positively oriented local loop has positive length in those same coordinates, by the winding argument in §6. This contradicts the product-one relation, since one is nonzero. Two unipotents with different fixed lines (conjugate the first) generate a Zariski-dense subgroup: their powers give two distinct root groups, and their nilpotents generate $\mathfrak{sl}_2$. Thus the identity component of the complex closure surjects on all three factors.

A connected subdirect subgroup of $\mathrm{SL}_2^3$ not equal to the product has a pair related by a graph of an inner automorphism: on Lie algebras the radical projects to zero, and each simple target is the image of one simple summand; if a summand is repeated this identifies a pair, and every complex automorphism of $\mathfrak{sl}_2$ is inner. The full group normalizes that graph, so the two projected matrices are conjugate up to central sign for every loop. Their squared traces agree. For $a\in E$ this forces $a^2\in\mathbf Q$ by equality at two embeddings of a cubic and therefore $a\in\mathbf Q$. Thus **all three** real representations would have identical characters on every loop. They are irreducible even over $\mathbf C$, so are conjugate over $\mathbf R$: character equality gives complex equivalence (or apply the trace pairing to their full matrix spans), and a nonzero real or imaginary part of an intertwiner is an isomorphism. The intertwiner has positive determinant since the same oriented nontrivial local unipotent is a positive translation in both representations.

Identify the upper half-planes by this orientation-preserving conjugation. Two equivariant holomorphic period maps with the same monodromy then coincide. Indeed in disc coordinates $z,w$ the descended nonnegative function
\[
 \log\frac{|1-z\bar w|^2}{(1-|z|^2)(1-|w|^2)}
\]
is subharmonic: its mixed derivative is $|z'|^2/(1-|z|^2)^2+|w'|^2/(1-|w|^2)^2-2\operatorname{Re}(z'\overline{w'}/(1-z\bar w)^2)\ge0$. It is bounded at finite-monodromy points by removable extension on a finite cover. At a parabolic cusp the two upper-half-plane maps have the same logarithmic leading term with bounded difference, so their hyperbolic distance tends to zero. The subharmonic function extends on the compact base and is constant, necessarily zero. The real intertwiner now identifies the Hodge lines with their fibre metrics up to constant and hence identifies their $L^2$ extensions of §3. This contradicts the degrees two and one in (3). No graph is possible. Finite covers retain the connected monodromy, so even as local systems there is no exchange with a rank-four complement: the rational six-space is irreducible for this restriction of scalars (over $\mathbf C$ the three inequivalent standard planes are transitively permuted by rational descent).

## 8. Multiple fibres, specialization and descent cautions

For $(n;m_i)=(4;4,4)$, $F=4D$ with $D=H-e_1-e_2$ effective: $h^0(H)=3$ and at most one linear condition is lost per prescribed centre, also for infinitely near centres by sequential subtraction on the blowups. Since $f_*\mathcal O_Y=\mathcal O_B$, $h^0(F)=2$ and $4D$ is an **actual** fibre. Formula (8) gives $P(t)=\det(1-tM)=(1-t)^2 R(t^4)$; the rational function $R$ has no nonzero finite pole (each fourth root set contains roots other than 1), so $R$ is a polynomial. By reciprocity and integrality $R(x)=1-cx+x^2$, $c\in\{-2,-1,0,1,2\}$ since its roots have modulus one. The five reciprocal-pair traces are $2$ and the roots of $X^4-4X^2+2-c$. The quartic has no triple root; a triple trace among the five could only be $2$, but that root, if present in the quartic, is simple. This contradicts (9) on the three selected planes. In fact no irreducible cubic factor of this even quartic is possible either. Thus this profile is excluded without relying on the existence of any section.

A geometric point where the curve Jacobian has extra endomorphisms does not change the $K$-algebra or provide a horizontal correspondence. At a Picard jump of the ambient K3 in a family, a relative orthogonal projector already defined over the family cannot change whether it carries the two-form on a smooth connected parameter open: on the relative $H^{2,0}$ line it is an idempotent with holomorphically varying scalar in $\{0,1\}$, hence constant. This applies when the closed correspondence extends relatively, or directly by the differential test on an open of smooth curve fibres where the forms and projectors extend and the differential is nonzero. It does not prevent new subprojectors on one special member; it does not transport those to the generic point. In (4), changing Picard rank changes both the algebraic rank and $\dim T$; retaining the number 21 at a jump would be incorrect.

There is a useful positive descent test in any genus. If an actual endomorphism $b$ of $J$ up to isogeny over a finite extension satisfies $b_*\eta=\lambda\eta$ with $\lambda\notin\mathbf Q$, its eigenvalue is a constant: after clearing denominators the endomorphism satisfies an integral characteristic polynomial on a connected smooth cover, by its action on the Betti lattice, and hence on differentials. The constants are algebraically closed. Every $K$-conjugate then acts by the same $\lambda$ on the original $\eta$. Average the conjugates over a Galois closure, descend this rational endomorphism over $K$, and close its Poincaré divisor as in §1. The resulting algebraic correspondence acts on the surface form by $\lambda$ and is nonscalar. Merely finding a cubic action after extension, without this eigenline condition or another control on its trace, does not prove descent. Nor may one replace $Y$ by a ramified base change and keep the original parabolic dimension, $p_g$, or Hodge bundle degrees.

## 9. Geometric applications on the double plane

### 9.1. The Mordell–Weil lattice of profile $(2;1^8)$

Every section of $2H$ pulls back from a conic. Let $R$ be the smooth plane branch sextic. The general conic is smooth, and its 12 branch contacts are simple because the general member on the K3 is smooth (all base multiplicities one, genus five). Let $l$ distinct proper plane base points be off $R$, of local plane base lengths $k_i$, and let $j$ others be on $R$. These are counts of **proper** points, not counting multiplicity. A base ideal of length $k$ on a smooth general conic resolves by a chain of $k$ simple centres: locally its generators reduce to $(y,x^k)$ in coordinates with $y$ cutting out a general member. On the double plane this gives two chains of length $k_i$ at an unbranched point and a single chain of twice the plane length at a branch point, by taking the intersection on the smooth general pullback. Only the last exceptional divisor of each chain is horizontal, a section. Write $P_i^+,P_i^-$ for the unbranched pairs and $Q_a$ for the fixed branch points on the generic curve.

In the rational Mordell–Weil space put $D_i=P_i^+-P_i^-$. The involution acts by $-1$ on the generic Jacobian. Every vertical nonexceptional component is invariant: an inverse image of a line is integral by primitivity, and a smooth conic cannot split, for then the two component classes would be $H,H$, each an inverse image of a line. This also accounts for a special double line by taking its support. The anti-invariant exceptional classes come only from pairs of chains off the branch. The earlier exceptional prime divisors are the differences of consecutive total classes, so projecting to their orthogonal complement replaces the last class by the average of the chain. This average difference is orthogonal also to every invariant component. Hence the negative intersection pairing on the corrected degree-zero quotient in §4 gives
\[
 (D_i,D_{i'})_{\rm MW}=(2/k_i)\,\mathbf1_{i=i'}.
\]
There are no further rational generators: $\operatorname{Pic}(Y)$ maps onto the generic divisor classes by closure; the pullback of $H$ restricts to twice the hyperelliptic degree-two class $G=P_i^++P_i^-=2Q_a$ (use whichever pair or point exists), and the other classes restrict to the listed points or zero. In particular $3h+b=l,\ c=7-l$, and $h\le1$. Integrally modulo torsion the lattice is $\bigoplus_i\mathbf Z(D_i/2)$ when $j>0$ and its even-coordinate-sum sublattice when $j=0$: subtract $Q_1$ in the first case; in the second, degree zero is exactly the parity condition on the differences of the two section coefficients in each pair. The torsion is $(\mathbf Z/2)^{\max(j-1,0)}$, generated by $Q_a-Q_1$ when present. Indeed those classes are killed by two, are independent by the even-subset model of hyperelliptic two-torsion (only $j\le4$ among 12 points), and the preceding presentation plus the nondegenerate Gram matrix leaves no other torsion. A section exists here, so generic Picard-scheme points really are line bundles.

### 9.2. Smooth conic critical members, including fixed branch contacts

For an independent local obstruction suppose the return is nonscalar in profile $(2;1^8)$. A contact of order $m\ge2$ of a *smooth* plane member with $R$ is either moving (off the plane base) or fixed (at a base point on $R$). The only possible distributions on a smooth conic with a collision are:

* all collisions are moving doubles or fixed doubles or fixed order four, with at least three collisions in total; or
* four moving triples, using all twelve branch intersections.

This is a local necessary condition, not an existence assertion. Here is a proof which uses the selected differential, not just the characteristic polynomial of the entire curve.

Take the member at $t=0$ and a local coordinate $x$ along its nearby conics. Up to analytic units the local hyperelliptic model and differential are
\[
 \begin{array}{c|cc}
 &w^2&\eta\\ \hline
 \text{moving}&x^m-t& U(x,t)\,dx/w\\
 \text{fixed}&x(x^{m-1}-t)&U(x,t)\,x\,dx/w
 \end{array} \qquad U(0,0)\ne0.
\]
Indeed the incidence is $F_0+tF_1=0$ with $F_0$ smooth here. Solve for the normal coordinate. The derivative with respect to $t$ is a unit times $F_1$ on the conic, so $dx\wedge dy/w$ gives the displayed numerator: $F_1$ is a unit at a moving contact and has a simple zero in $x$ at a fixed contact, since the general conic meets $R$ transversely there. The branch equation restricted to this family is $x^m$ times a unit plus $t$ times a unit, or at a fixed contact $x$ times ($x^{m-1}$ times a unit plus $t$ times a unit). Absorb a unit by taking a root in the $x$ coordinate and a square root in $w$. This computation on the general fibre already uses the pullback of the K3 form; one should not discard the extra $x$ at a fixed point.

A period on the local branched-cover piece has leading power $t^\alpha$ with nonzero coefficient for
\[
 \alpha=1/m-1/2\quad(\text{moving}),\qquad
 \alpha=(4-m)/(2(m-1))\quad(\text{fixed}).
\]
Scale $x=t^{1/m}X$ or $x=t^{1/(m-1)}X$. In the moving model use the double lift of the arc $1\to0\to e^{2\pi i/m}$, whose integral of $dX/\sqrt{X^m-1}$ is nonzero by the rotation factor. In the fixed model use the double lift of $0\to1$, where $X\,dX/\sqrt{X(X^{m-1}-1)}$ has constant phase and nonzero integral. The analytic unit gives a convergent expansion in the indicated fractional power. The coefficient is nonzero, so these are actual periods in the compact fibre too. Since $\eta$ lives in a single rank-two flat summand, continuation of every period satisfies $T^2-a_sT+1=0$ for positive continuation $T$ around the member. Comparing leading powers shows $a_s=2\cos(2\pi\alpha)$. The same $a_s$ must work for every collision. By (9) and $2\le m\le12$ this leaves exactly
\[
 \begin{array}{c|cc}
 a_s&\text{moving }m&\text{fixed }m\\ \hline
 2&2&2,4\\
 1&3&\text{none}\\
 0&4&3,7\\
 -1&6&10 .
 \end{array}
\]

For the multiplicity check, a double cover of a disc branched at $m$ points has first Betti number $m-1$. On this piece the eigenvalues are, for $1\le j'\le m-1$,
\[
 -e^{2\pi i j'/m}\quad(\text{moving}),\qquad
 -e^{\pi i(2j'-1)/(m-1)}\quad(\text{fixed}).
\]
These are the actions of the scaling rotations on $X^{j'-1}dX/W$ in the two scaled models. Each form has nonzero period by the same arcs (in the moving case the factor is $e^{2\pi i j'/m}-1$); distinct eigenvalues exhaust the local dimension. The complement of the collision discs extends topologically over the base disc; boundary circles are fixed in homology, since away from the contacts the cover extends and is unramified near the chosen boundary circles. Thus the non-one eigenvalues in the compact curve come exactly from these pieces by Mayer–Vietoris. After killing finite local rotations by a power, monodromy is a product of twists along the boundary circles: the rotations trivialize the inside family up to boundary isotopy and one interpolates in the boundary annuli. A piece contributes at most one vanishing dimension, since a connected boundary bounds and two boundary circles sum to zero in the homology of the piece.

For trace $-1$ each allowed collision contributes just one required pair, so three such collisions would exceed twelve. For trace $1$ three moving triples alone would give $M_W$ with all eigenvalues one, hence $q(1)=(1-2)^2=1$ in §5, impossible. At least three pairs are needed, leaving exactly four triples. For trace zero each listed collision contributes one order-four pair. With at least three collisions and total at most twelve, fixed order seven is impossible. With only fixed triples the norm of $\eta$ stays bounded: locally it is controlled by the integral of $|x|/|x^2-t|$ against plane area, uniformly bounded by scaling on $|x|\le2|t|^{1/2}$ and comparison to $1/|x|$ outside. This contradicts the positive weight for trace zero. With a moving quadruple there can be only three collisions. Then $M_W$ has only eigenvalue one and $(M_W-I)^2=0$: the boundary twists give square-zero logarithm after taking a power, and $M_W$ is unipotent. Thus $M+M^{-1}=2e_W$ is an integral generic endomorphism by §5. But $1-2e_W$ would be a nonscalar polarized involution of the Jacobian, hence up to sign would come from a $K$-automorphism of the curve by Torelli and uniqueness ([Milne, Thm. 12.1 and Cor. 12.2](https://www.jmilne.org/math/xnotes/JVs.pdf#page=38)). That automorphism extends birationally to $S$ and hence regularly by minimality of the K3. Its only automorphisms are identity and deck: the ample generator is fixed, the Hodge isometry on $T$ is $\pm1$ in the totally real field, and the cohomological action is faithful ([Huybrechts, Ch. 15, Prop. 2.1](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=314)). Both act scalarly on this hyperelliptic Jacobian. This rules out trace zero.

For trace two a moving double gives logarithmic norm divergence by §6, and a fixed quadruple does also by integrating the local model over $2|t|^{1/3}<|x|<\epsilon$, where the differential is comparable in norm to $dx/x$. If all collisions are fixed doubles, the local nodes have positive thickness two ($w^2=x(x-t)$). The monodromy is a sum of positive multiples of commuting rank-one Picard–Lefschetz twists on disjoint vanishing circles. If it fixed the selected plane pointwise, each period on those circles would be zero: pair the nilpotent action on a real vector with that vector to get, up to a common sign, a sum of positively weighted squares, then complexify. This contradicts the nonzero leading period above. Thus the action on $A$ is a nonidentity positive unipotent of rank three, requiring at least three collision pieces as claimed.

### 9.3. A short independent obstruction for pure cubic pullbacks

Suppose profile $(3;3,2,2,1)$ is a pure plane pullback. Its general integral plane cubic is singular at the image $P$ of the proper triple point: away from the branch an integral cubic has at most multiplicity two, and a smooth plane branch pulls back with multiplicity at most two. Thus $P\in R$ and both generating cubics vanish to order at least two there. The normalization of the integral cubic is rational. In coordinates with tangent to $R$ given by $y=0$, the tangent cone of the cubic is divisible by $y$, since otherwise the surface pullback would have a nonzero ordinary quadratic term. If the cubic is nodal, the transverse branch at $P$ has odd contact one with $R$. If cuspidal, its double tangent is $y=0$ and the contact with $R$ is three: the pure $x^3$ term is nonzero by integrality and $R$ has $y=O(x^2)$. At least one branch point of the normalized hyperelliptic cover thus lies over the fixed $P$.

Let $k$ be the fixed divisor length of the restriction of the plane pencil to $R$. At any plane base point it is bounded by the local plane base length; at $P$ the deficit is at least two. In analytic coordinates now taking $y$ to define $R$, choose generators $f,g$ with $f|_R$ of minimal order. Write $g-u(x)f=yB$ using the quotient of the restrictions. Both generators have multiplicity at least two, so $B$ vanishes at $P$. Then
\[
 I_P(f,g)= I_P(f,y)+I_P(f,B)\ge I_P(f,y)+2.
\]
There is no common component. Bézout gives $k\le9-2=7$. Consequently $18-k\ge11$ simple moving intersections constitute a single transitive orbit on the smooth sextic. The normalized genus-five hyperelliptic cover has just twelve branch points, including the fixed one already found, so exactly eleven move. An element of order eleven acts by an eleven-cycle and fixes the remaining point. On the even-subset quotient giving $J[2]$, its characteristic polynomial is $\Phi_{11}$, irreducible modulo two since $2$ has order ten modulo eleven. This contradicts the rank-six invariant summand: saturate it by intersection with the actual integral Betti lattice before reducing. This argument does not require a generic Galois group or an integral isogeny splitting.

For the even-subset description used here and in §9.1, on a hyperelliptic curve of genus five take an even subset of the twelve ramification points, subtract half its size times $G$ and pass to the Jacobian. Doubling gives zero, complement gives the same class, and the kernel consists only of empty and full: reduce a putative relation by complement to size $\le6$; for $k\le3$ all sections of $kG$ are pulled back from the rational quotient (the trace-free direct summand of the double cover is $\mathcal O(-6)$), so distinct single ramification points cannot constitute a divisor in $|kG|$. The quotient already has dimension ten over $\mathbf F_2$.

**Dependencies and failed shortcuts.** The arguments rederive the relevant functoriality of [VIII.3](viii-pencils.md) and its [referee](../reviews/viii-pencil-ref.md); the multiple-fibre calculation uses the same elementary normal-crossing trace method as [VIII.12](viii-genus-four.md). They use standard smooth proper base change, Leray, Poincaré duality, the blowup formula, splitting of bundles on $\mathbf P^1$, and polarized isogeny decomposition. No assertion of integral Leray splitting, integral generic Picard surjectivity without points, simultaneous centrality of $M+M^{-1}$ on a rank-four complement, or stability of Hodge degrees after ramified extension enters. The count $u+2v$ alone need not force $u>0$; the original-base degree-one lines in (3), the integral trace filter, and the equality case of (10) are essential to the argument here. None of these restrictions constitutes a construction of the missing algebraic cycle.
