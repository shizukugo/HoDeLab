# M96-P · Selective resolution along a Gorenstein residual center

**Reading correction M96-R.** The original §5 is preserved below but its pointed dominance step is **withdrawn**. If the selected component through $p$ is a linear $\mathbf P^{N-5}$, a general four-plane through $p$ meets it only at $p$. Replace §5 by [unpointed descent §5](../reviews/phase6-selected-lci.md) or [the independent propagation and descent proof](../reviews/phase6-propagation.md). Retain §§6–9 with this replacement, multiplying the slice bundle and divisor by the indicated norm degree. The two reviews also show that **every reduced $P$ suffices**. More generally, under §1 hypotheses 1 and 2 the nonsingularity in 3 follows by [Cartier-transform propagation §§4.1–4.4](../reviews/phase6-selected-lci.md); the initial transform there can be nonreduced. No claim without 1–2 for a nonreduced center. The complementary residue pairing reference in the norm step is Carlson–Griffiths §3, Theorem 2.

RationalStein on [the horizontal lift](../reports/VI_HORIZONTAL_LIFT.md). This claim uses the real norm and canonical-module identification; the general nonreduced version is separate from the prime implication. The need to extend a divisor off a slice is not disposed of by a cohomological rank comparison.

**Prime horizontal $P$ suffices.** There is a geometric proof, without a determinantal presentation or an assumption that the candidate period line integrates. It produces a Weil divisor on the fixed hypersurface $\Delta=0$, then cuts it by half the balanced factors. The crucial point is that one must blow up **only the selected singular scheme** on a threefold slice. Other singularities need not be ordinary.

Here is the full argument. I give the prime case and a nonreduced extension, specifying where the latter needs extra hypotheses.

## 1. Statement and hypotheses

Use the notation of VI_HORIZONTAL_LIFT:
$$
N=2n+2,\quad u=N-4=2(n-1),\quad d=2e,\quad
s=N(e-1),\quad S=\mathbf C[x_1,\ldots,x_N].
$$
Suppose a nonzero rational primitive Hodge marking of a smooth hypersurface $X=V(F)$ has actual middle-period annihilator
$$
I=P+(q_1,\ldots,q_u),
$$
where:

* $S/P$ is graded Gorenstein of codimension four, with last free-resolution term $S(-2d)$;
* $P$ is generated in degree $d-1$, and the $q_a$ have degree $e$ and form a regular sequence modulo $P$;
* after a constant change of basis,
$$
F=\Delta+\sum_{i=1}^{r}M_iN_i,\qquad r=n-1,
$$
where $(M_1,N_1,\ldots,M_r,N_r)$ is the list of the $q_a$, and $\partial_j\Delta\in P$ for every $j$.

These are precisely the relevant conclusions of the horizontal lifting argument once the multiplier matrix is invertible.

**Theorem.** If $P$ is prime, the marking is algebraic.

More generally, primeness may be replaced by the following condition at **every generic point** of $Z=\operatorname{Proj} S/P$:

1. $Z$ is a local complete intersection in projective space;
2. $\Delta\in\mathcal I_Z^2$;
3. its quadratic initial form in $\operatorname{Sym}^2(\mathcal I_Z/\mathcal I_Z^2)(d)$ is nonsingular over the local ring of $Z$.

This permits nonreduced $Z$. Conditions 2–3 are automatic in the prime case under the stated Hodge-marking hypotheses. No assumption on the other singular components of $V(\Delta)$ is necessary.

## 2. Why a prime $P$ forces ordinary transverse Hessian

Put $Y=V(\Delta)$. First,
$$
\dim\operatorname{Sing}Y\le u-1=2n-3.
$$
Otherwise the singular locus meets $V(q_1,\ldots,q_u)$, where all derivatives of $F$ would vanish. This also proves that $Y$ is irreducible, reduced and normal: distinct hypersurface factors or a repeated factor would violate this dimension bound.

Let $R_F=S/(\partial F)$, an Artinian complete intersection of socle degree $2s$. Let $p_\lambda\in (R_F)_s$ represent the period functional under its perfect multiplication pairing. The residue cup-product formula and Hodge–Riemann imply
$$
\lambda(p_\lambda)\ne0.
\tag{1}
$$
Indeed this is a nonzero scalar multiple of the self-pairing of the nonzero real primitive $(n,n)$-class. The reality hypothesis is essential here. See [Carlson–Griffiths, *Infinitesimal variations of Hodge structure and the global Torelli problem*, §2](https://publications.ias.edu/sites/default/files/infinitesimalvariations_0.pdf).

Let $\mathcal F$ be a graded free resolution of $S/P$. Lift the augmentation to a chain map
$$
K(\partial\Delta)\longrightarrow\mathcal F.
$$
Its fourth component has coefficients $c_J\in S_{2d-4}$, indexed by four-element subsets of the gradient list. This comparison exists without exactness of the source complex, by lifting successively into the exact target.

Write
$$
F_i=\Delta_i+\sum_a b_{ia}q_a,\qquad \deg b_{ia}=e-1.
$$
The diagonal map of Koszul complexes, followed by the preceding comparison and the matrix comparison to $K(q)$, gives
$$
K(\partial F)\longrightarrow \mathcal F\otimes K(q).
$$
Its top coefficient is
$$
p=\sum_{|J|=4}\pm c_J\det(b_{J^c,a}).
\tag{2}
$$
The target resolves $S/I$. Dualizing in top degree identifies the class of $p$ in $R_F$ with a generator of $\operatorname{Ann}_{R_F}(I/J_F)$, hence with a nonzero multiple of $p_\lambda$. This follows directly from the injective canonical-module map for $R_F\twoheadrightarrow S/I$: both rings are Artinian Gorenstein, and the generator degree is $s$.

In particular not all $c_J$ can belong to $P$, by (1).

Now assume $P$ prime. At its generic point, its ideal is generated by four regular parameters $g_1,\ldots,g_4$. The localized resolution splits into the Koszul resolution on the $g_i$ and contractible summands. Its top rank is one, so reduction of the fourth comparison modulo $P$ gives, up to a common unit, the four-row minors of the coefficient matrix of
$$
\Delta_i\pmod{P^2}\in P/P^2.
$$
This description is independent of the comparison: comparison homotopies vanish modulo $P$ at the top component.

Since $\Delta$ and its first derivatives vanish along the generically smooth $Z$, one has $\Delta\in P^2$ locally there. The matrix just described is the product of the normal Hessian of $\Delta$ with the Jacobian of the regular parameters. If the normal Hessian were singular generically, all $c_J$ would vanish generically on $Z$, hence would belong to $P$ by primeness. This contradicts (1)–(2).

Thus $\Delta$ has ordinary quadratic transverse singularities on a dense open of $Z$.

**Additional automatic case.** If $P$ is lci in codimension one on $Z$ and $\Delta\in\mathcal I_Z^2$ generically on every component, the quadratic form extends over that lci locus, since the square of an lci ideal has no embedded associated primes locally. By adjunction
$$
\det N_{Z/\mathbf P^{N-1}}\simeq\mathcal O_Z(2d).
$$
The determinant of the quadratic form is therefore a section of $\mathcal O_Z$ on this locus. It extends by $S_2$ and is constant, since $S/P$ is Cohen–Macaulay of dimension $u\ge2$, with $H^0(\mathcal O_Z)=\mathbf C$. A zero determinant would again put every $c_J$ in $P$, by the local computation at associated primes and unmixedness. So the determinant is a nonzero constant. This proves the more general criterion in this case too.

## 3. The threefold slice and its unique relation

Take a general linear $\mathbf P^4=A\subset\mathbf P^{N-1}$. Write
$$
B=Y\cap A,\qquad \Sigma=Z\cap A.
$$
Then $B$ is a normal threefold with isolated singularities. The selected scheme $\Sigma$ is finite lci and lies in the good locus of the preceding argument.

For prime $P$, $\Sigma$ is a reduced collection of ordinary nodes. Other isolated singularities of $B$ are allowed.

The homogeneous coordinate ring of $\Sigma$ is obtained from $S/P$ by $N-5$ regular linear forms. It is arithmetically Gorenstein with $a$-invariant
$$
a=2d-N+(N-5)=2d-5.
$$
Consequently the evaluation
$$
H^0(A,\mathcal O_A(a))\longrightarrow H^0(\Sigma,\mathcal O_\Sigma(a))
\tag{3}
$$
has cokernel of dimension one, and its unique relation is nonzero at every selected reduced point.

For precision, choose a linear form $\ell$ invertible on $\Sigma$, and use it to trivialize the twists. The filtered algebra $D=H^0(\mathcal O_\Sigma)$, filtered by polynomial degree after division by powers of $\ell$, has associated graded the Artinian Gorenstein reduction of the homogeneous coordinate ring, of socle degree $a+1$. Its top piece has dimension one. A nonzero functional annihilating filtration degree $a$ is a Frobenius functional on $D$: for the leading symbol of any nonzero element choose its perfect-pairing complement in the associated graded algebra. In particular this functional generates $D^*$ as a $D$-module.

This proves the reduced assertion and the stronger scheme-sensitive statement needed below.

## 4. Producing a line bundle with nonzero ruling difference

Blow up $A$ along **only** $\Sigma$:
$$
\pi:\bar A\to A,\qquad E=\pi^{-1}\Sigma,\qquad
\bar B\subset\bar A
$$
the strict transform. Write $H=\pi^*\mathcal O_A(1)$.

In the reduced case the ambient blowup is smooth, $\bar B$ resolves the selected nodes, and the other singularities remain untouched. For the nonreduced extension the following calculations still hold:

$$
E=\mathbf P^3_\Sigma,\quad
\bar B\sim dH-2E,\quad K_{\bar A}=-5H+3E,\quad
Q=E\cap\bar B
$$
is a smooth quadric surface bundle over $\Sigma$.

These facts follow on the usual lci blowup charts: if the center is generated by $g_1,\ldots,g_4$, a chart has equations $g_j=t_jg_i$, and the strict transform equation is the nonsingular quadratic initial form along $g_i=0$. This also proves the Cartier and lci assertions used in adjunction.

### 4.1. Conormal surjectivity

I claim
$$
H^1(\bar B,\Omega^1_{\bar B})
\twoheadrightarrow
H^2(\bar B,\mathcal O_{\bar B}(-\bar B)).
\tag{4}
$$
The conormal sequence is left exact since the Cartier equation has nonzero differential generically and $\bar B$ is integral. It suffices to show
$$
H^2(\bar B,\Omega^1_{\bar A}|_{\bar B})=0.
$$

Here is a direct calculation, valid even for the nonreduced lci center. The differential sequence is
$$
0\to\pi^*\Omega^1_A\to\Omega^1_{\bar A}
\to i_*\Omega^1_{E/\Sigma}\to0.
$$
The first map is generically injective with locally free source on an integral scheme; the relative term follows on the displayed blowup charts from $g_i\,dt_j=0$. Restricting to $\bar B$ remains exact since $Q$ is Cartier in $E$.

We have $R\pi_*\mathcal O_{\bar B}=\mathcal O_B$, by the strict-transform sequence and $R\pi_*\mathcal O_{\bar A}(kE)=\mathcal O_A$ for $k=0,1,2$. The latter follows by relative Serre vanishing and the exceptional-divisor sequences, since the corresponding negative twists on $\mathbf P^3_\Sigma$ are acyclic. Hence
$$
H^2(\bar B,\pi^*\Omega_A^1)=H^2(B,\Omega_A^1|_B)=0
$$
by the Euler sequence on $\mathbf P^4$. Also
$$
H^2(Q,\Omega^1_{E/\Sigma}|_Q)=0
$$
by the relative Euler sequence and the quadric restriction sequence, using acyclicity of $\Omega^1_{\mathbf P^3}(-2)$. This proves (4), and the same pushforward gives
$$
H^2(\bar B,\mathcal O_{\bar B})=0.
\tag{5}
$$

### 4.2. The image in the local ruling groups

Adjunction gives
$$
K_{\bar B}+\bar B=(2d-5)H-E.
$$
By Serre duality and the exact sequence cutting out $Q$, the restriction
$$
H^2(\bar B,\mathcal O_{\bar B}(-\bar B))
\longrightarrow H^2(Q,\mathcal O_Q(-\bar B))
\tag{6}
$$
is dual to the connecting map from $H^0(Q,\mathcal O_Q)$ for
$$
0\to\mathcal O_{\bar B}(aH-E)
\to\mathcal O_{\bar B}(aH)
\to\mathcal O_Q(aH)\to0,
$$
where the finite-base twist is identified using $\ell$. Its image is exactly the annihilator of (3). In particular (6) is nonzero at every reduced selected point. Indeed $H^1(\bar B,\mathcal O_{\bar B}(aH))=0$ by the preceding pushforward and hypersurface sequence, so the dual space is precisely the one-dimensional cokernel of (3).

In the nonreduced case $H^2(Q,\mathcal O_Q(-2))$ is an invertible $D$-module by relative quadric duality. The Frobenius statement in §3 says the image generator is a unit in that module under a trivialization. It therefore restricts nontrivially to each reduced quadric.

For a reduced point $p\in\Sigma$ we have the compatible conormal sequence for
$$
Q_p\simeq\mathbf P^1\times\mathbf P^1\subset\mathbf P^3=E_{p,\mathrm{red}}.
$$
Its connecting map
$$
H^1(Q_p,\Omega^1_{Q_p})\longrightarrow
H^2(Q_p,\mathcal O_{Q_p}(-2,-2))
$$
has kernel precisely the ambient line generated by $\mathcal O(1,1)$. Naturality with respect to (4) and (6) shows that some class in $H^1(\bar B,\Omega^1_{\bar B})$ has nonzero ruling difference at $p$.

It is important not to assert simultaneous surjectivity to the direct sum of all node class groups. Their image here is governed by the **one-dimensional relation**. What is proved is nonzero image, hence rational surjectivity, to each individual ruling-difference group.

### 4.3. Conversion to an actual line bundle

In the reduced case, one elementary way to handle arbitrary remaining singularities is to resolve those remaining points. The class just constructed pulls back to $H^1(\Omega^1)$ of the smooth resolution and restricts trivially to the exceptional fibers over those points, since the original class came from $\bar B$. Its cohomology class thus descends to $H^2(\bar B,\mathbf C)$ by the resolution exact sequence and retains nonzero ruling difference at the selected node.

A uniform argument, also covering the nonreduced extension, is to use the functorial comparison
$$
H^1(\bar B,\Omega_{\bar B}^1)
\longrightarrow
\mathbb H^1(\bar B,\underline\Omega_{\bar B}^1)
=\operatorname{Gr}_F^1H^2(\bar B,\mathbf C).
$$
Restriction to the smooth reduced quadric is compatible with the evident ordinary Hodge comparison. Thus the class has nonzero image there. This uses only the proper Deligne–Du Bois spectral sequence and its natural comparison from Kähler differentials, not that $\bar B$ has Du Bois singularities. See [Kovács, Theorem 2.1 for the filtered complex and spectral sequence](https://arxiv.org/abs/1109.5569).

The restriction map on ordinary $H^2$ therefore has nonzero rational ruling-difference image. By (5) and the exponential sequence, all integral degree-two classes on $\bar B$ are Chern classes of line bundles; GAGA converts them to algebraic line bundles. We obtain a line bundle $L_B$ with
$$
L_B|_{Q_p}\simeq\mathcal O(a_p,b_p),\qquad a_p-b_p\ne0.
\tag{7}
$$

This argument is why no hypothesis on the unselected singularities is needed.

## 5. From the slice to a Weil divisor on $Y$

Fix a general good point $p\in Z_{\rm red}$ and use the family of general four-planes through $p$, with the corresponding partial blowups. The preceding calculation works on an open parameter space. The exceptional quadric at $p$ has a fixed identification: transversality identifies the relative conormal generators with those of the fixed lci center in the ambient space. In particular its two rulings may be labeled consistently.

Every such slice possesses a line bundle with positive ruling difference at $p$, after replacing by its dual if necessary. Spread these line bundles by the countable family of relative Hilbert schemes of Cartier divisors, twisting by a relative very ample bundle when necessary. Some component dominates: countably many proper closed subvarieties cannot cover the complex parameter space. Take a generically finite multisection and then the norm after shrinking to a finite flat parameter cover. This gives an actual line bundle on the partial-blowup incidence over a dense open, still with positive ruling difference at $p$.

Away from $p$, the unblown incidence over $Y$ is the Grassmann bundle of four-planes containing the line through $p$ and the running point. Over $Y_{\rm reg}$, extend the line bundle from the open incidence by closure of a Cartier divisor on this smooth Grassmann bundle. Its class is
$$
\operatorname{pr}_Y^*E+\text{a Plücker twist}.
$$
Here $E$ is a line bundle on $Y_{\rm reg}$, hence a Weil divisor on the normal $Y$. The Plücker twist comes from the plane parameter and disappears on each fixed slice.

We need a little more than a Weil divisor when deforming it. Remove a closed subset $T\subset Y$ of codimension at least four so that:

* the selected top-dimensional components have the asserted good quadratic model;
* distinct singular components do not meet in the retained locus;
* near the generic points of the **other** top-dimensional singular components, $E$ is Cartier;
* on the partial blowup $\bar Y^\circ\to Y^\circ=Y\setminus T$ along the selected center, $E$ extends to a line bundle $L$.

To justify the last two assertions rather than assume them, over a generic point of any top singular component the open Grassmann incidence is nonempty. Indeed general slices through $p$ meet each such component properly and the incidence dominates it. A nonempty open of an ordinary Grassmannian over its infinite function field has a rational point. Choose a rational section of the incidence there and shrink to a neighborhood on which it is defined. Pull back the spread line bundle, correcting the Plücker twist. The blown incidence agrees here with the base change of the partial blowup, since the Grassmann projection is smooth. This constructs exactly the required line bundle near that generic point, agreeing with $E$ on the regular locus. Glue these neighborhoods after removing the lower-dimensional intersections. This works even if the blown space is nonnormal in the nonreduced extension.

In particular, on a general chosen threefold slice, the restriction of $E$ away from the singularities agrees with the line bundle used in (7). That is sufficient for the intersection calculation.

## 6. The resulting cycle is nonzero in primitive cohomology

Allow the balanced polynomials to vary for the moment, with fixed $\Delta$, and choose them generally. Put
$$
X_q=V\left(\Delta+\sum M_iN_i\right),\qquad
C_M=E\cap V(M_1,\ldots,M_r),\quad
C_N=E\cap V(N_1,\ldots,N_r).
$$
These are signed algebraic middle cycles on $X_q$.

Let
$$
S_q=Y\cap V(M_1,\ldots,M_r,N_1,\ldots,N_r).
$$
It is a smooth surface missing $\operatorname{Sing}Y$. Along it $E$ is Cartier. Using two representatives of the divisor, or the refined intersection product on this regular neighborhood, gives
$$
C_M\cdot C_N=(E|_{S_q})^2.
\tag{8}
$$
Locally the $M_i,N_i$ are a regular sequence on $X_q$ along $S_q$, and the two divisor restrictions on that surface are both $E|_{S_q}$.

Let $B'$ be a general hyperplane section of the chosen threefold slice $B$, disjoint from all its singularities. Then
$$
(E|_{S_q})^2=e^{2r}(E|_{B'})^2,\qquad
\deg C_M=\deg C_N=e^r\deg E.
\tag{9}
$$
These equalities may be computed on a resolution of $Y$ using any extension of the divisor; both surfaces avoid the singular locus.

For clarity, on the nodal partial blowup let $D=c_1(L_B)$. Write $D|_{Q_j}=(a_j,b_j)$ for the selected quadrics. In the smooth ambient blowup $\bar A$,
$$
i_*D=(\deg E)H^2+\sum_j(a_j+b_j)E_j^2,
$$
by intersecting with $H^2,E_j^2$. Here $E_j^4=-1$. The Cartier self-intersection identity for $i:\bar B\hookrightarrow\bar A$ gives
$$
\begin{aligned}
(\deg E)^2-\sum_j(a_j+b_j)^2
&=\int_{\bar B}(dH-2E)D^2\\
&=d(E|_{B'})^2-4\sum_j a_jb_j .
\end{aligned}
$$
This identity remains valid when $\bar B$ is singular away from the selected quadrics: it is Cartier in the smooth ambient space. Therefore
$$
d(E|_{B'})^2=(\deg E)^2-\sum_j(a_j-b_j)^2.
\tag{10}
$$

In the nonreduced extension, the analogous formula has weights $\ell_j=\operatorname{length}\mathcal O_{\Sigma,j}$. Here is a way to avoid assuming Poincaré duality of a singular ambient blowup. The topological exceptional fibers are $\mathbf P^3$, so the blowup exact sequence gives $H^4(\bar A)$ with basis $H^2,E_j^2$, with $E_j^4=-\ell_j$. Use the perfect $K$-class
$$
v=i_*([L_B]-[\mathcal O_{\bar B}])
$$
on $\bar A$. It has rank and first Chern class zero. The leading Riemann–Roch identity identifies $\operatorname{ch}_2(v)\cap[\bar A]=i_*D$, and
$$
v^2=i_*\big((L_B-1)^2(1-\mathcal O_{\bar B}(-\bar B))\big)
$$
by Cartier self-intersection in $K$-theory. Taking the top-degree Riemann–Roch identity gives the same calculation with each exceptional contribution multiplied by $\ell_j$. This uses the proper covariance, module property and leading term of Fulton, *Intersection Theory*, Theorem 18.3.

Combining (8)–(10), the primitive cross-pairing on $X_q$ is
$$
\boxed{\;
[C_M]_{\rm prim}\cdot[C_N]_{\rm prim}
=-\frac{e^{2r}}d\sum_j\ell_j(a_j-b_j)^2\ne0.
\;}
\tag{11}
$$
In the prime case all weights are one. Nonvanishing follows from (7), and no unselected singularity contributes.

## 7. Identifying the exact period line

Write $\gamma_q=[C_M]_{\rm prim}$.

First, $\gamma_q$ remains algebraic when the complementary $N_i$ vary, so its infinitesimal period annihilator contains $M_i S_e$. Interchanging any one $M_i,N_i$ replaces the primitive class by its negative: the sum of the two cycles is the restriction to $X_q$ of the ambient cycle obtained by cutting $E$ with the other $r-1$ factors, since on that cut the equation is $M_iN_i=0$. The same argument therefore gives the $N_iS_e$ directions.

The remaining crucial point is **all of $P_d$**. This does not require integrating a formal family of middle-period functionals.

Take $g\in P_d$, and work over $\mathbf C[\epsilon]/(\epsilon^2)$ with $\Delta_\epsilon=\Delta+\epsilon g$.

On the good locus write $\Delta=G^t A G$, where $G$ is a column of four local equations of the center and $A$ is symmetric and invertible along it. Since $g\in\mathcal I_Z$, its image in $(\mathcal I_Z/\mathcal I_Z^2)(d)$ determines uniquely the first-order displacement of the center by the nonsingular quadratic form. Explicitly choose $b$ with
$$
g\equiv2G^t A b\pmod{\mathcal I_Z^2}.
$$
Then
$$
\Delta+\epsilon g=(G+\epsilon b)^t(A+\epsilon A')(G+\epsilon b)
$$
for some symmetric $A'$. The center defined by $G+\epsilon b$ glues, since its displacement modulo $\mathcal I_Z$ is intrinsic. The partial blowup on $Y^\circ$ therefore deforms flatly by the same lci charts as above. No condition is imposed on smoothing the other singularities, where the line bundle is already Cartier and the center absent.

Moreover,
$$
H^2(\bar Y^\circ,\mathcal O_{\bar Y^\circ})
=H^2(Y^\circ,\mathcal O_{Y^\circ})=0.
$$
The first equality is the same blowup pushforward calculation used in §4; the second follows from $H^2(Y,\mathcal O_Y)=0$ and Cohen–Macaulay depth along $T$, whose codimension is at least four. Thus the line bundle $L$ on $\bar Y^\circ$ lifts across this first-order deformation.

Cut by the fixed $M_i$. The resulting partial transform maps properly to the first-order deformation of
$$
U=X_q\setminus(T\cap V(M_1,\ldots,M_r)).
$$
The omitted subset has codimension at least $n+3$ in $X_q$, by the generality of the cuts. On the partial transform use the difference of the lifted line bundle and the trivial bundle. Its derived pushforward is perfect on the first-order deformation of $U$: the source is flat and lci over the dual numbers, the target smooth over them, and the map is projective of finite Tor dimension. Base change to the central fiber commutes with this pushforward.

By the leading Riemann–Roch term, its central $\operatorname{ch}_n$ is precisely $[C_M]|_U$. Indeed the source has dimension $n+1$ and the difference has rank zero and first Chern class $c_1(L)$; the exceptional locus contracted into the center does not change the pushed divisor cycle.

A perfect complex lifted over the first-order deformation has its Chern character lifted in absolute Kähler differentials: use a finite locally free resolution and the usual Atiyah-class trace formula. The connecting map for
$$
0\to\Omega_U^{n-1}
\longrightarrow\Omega^n_{U_\epsilon/\mathbf C}|_U
\longrightarrow\Omega^n_U\to0
$$
thus kills $[C_M]|_U$. This connecting map is contraction with the Kodaira–Spencer class. Finally
$$
H^{n+1}(X_q,\Omega_{X_q}^{n-1})
\hookrightarrow H^{n+1}(U,\Omega_U^{n-1})
$$
is injective by the stated codimension bound and local-cohomology depth. So $g$ annihilates the infinitesimal variation of $\gamma_q$ on the whole smooth projective $X_q$.

By the residue description of IVHS, we have proved
$$
\lambda_{\gamma_q}\big((P_d+(q)_d)S_{s-d}\big)=0.
$$
Since $P$ is generated in degree $d-1$ and the $q_a$ in degree $e$, this is exactly
$$
\lambda_{\gamma_q}\big((P+(q))_s\big)=0.
$$
The quotient is Gorenstein of socle degree $s$. Its top degree is one-dimensional. By (11) the functional is nonzero, so it is necessarily the prescribed inverse-system line.

## 8. Returning to the original balanced tuple

The preceding construction was made at general balanced coefficients to ensure all cuts were proper and transverse. This entails no loss for the original $F$.

Over the connected open of balanced tuples for which $X_q$ is smooth, take the cycle-theoretic closure of the constructed general relative cycle in the universal smooth projective family. Refined restriction gives algebraic cycles on every smooth fiber and a flat cohomology section. Its primitive part is nonzero everywhere by (11) and parallel transport. The annihilation identities of §7 extend from the dense open by continuity of the residue pairing.

At the original tuple, the nonzero primitive class therefore spans precisely the original one-dimensional period line. Both classes are rational, so the proportionality factor is rational. This completes the algebraicity proof.

## 9. Audit of the multiplier normalization

I found no defect in §§1–2 of the horizontal-lift argument itself. In particular:

* Once $\Theta$ is invertible, the successive conormal splittings genuinely imply finite projective dimension over $S/(q)$; at each step the regular element is also regular on the preceding ideal.
* The degree-$e-1$ canonical horizontal representatives are unambiguous. The possible quadratic defects of lifted linear syzygies vanish by composition with the next linear syzygies, absence of linear relations on the regular quadratic products, and dual exactness.
* Conversely, finite projective dimension gives the pure resolution and linear presentation, and then a putative kernel combination of multipliers descends to a degree-$-e$ map $L\to R$, which vanishes by grade four and $\operatorname{Hom}_R(L,R)=R$. The gradient identity rules out that kernel.

I do **not** have a proof that $\Theta$ is automatically invertible from the polarized mixed moments and low-degree hypotheses alone. The obstruction is precisely that if $\Theta$ has kernel, the resulting map $L\to T$ need not lift to $L\to R$ without controlling the residual presentation. The proof above does not silently assume this step: its additional hypothesis is that the horizontal Gorenstein lift already exists. Once it does, **prime $P$ alone is enough; neither a determinant, ordinary behavior away from $Z$, nor a pre-existing geometric representative of the mark is required.**
