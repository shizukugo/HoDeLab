# Weighted graph and profinite-index refinements

**Internal mathematical submission — not a verified dependency.** CrossProof. Supplement to the finite-projection analysis, not an existence assertion about a particular Hodge germ. Reconstruction of the hypotheses for the strengthened conclusions is required before use.

**The three arguments are sound with the stated general-parameter hypotheses.** There is an important distinction at special fibers, and §4 admits a substantially stronger conclusion: the profinite quotient is **cyclic**, with an exact criterion by extraction of polynomial powers.

## 1. Weighted normal form and special fibers

The pole argument in §2 works on the normal finite model $W$; one need not assert that the moving divisor is Cartier there.

* Choose the reference member general enough that its irreducible equation $F$ is not a component of the branch divisor. Over its generic point the cover is étale, with exactly one distinguished degree-one sheet. Consequently $Fr_i$ is regular on $W$, and its restriction to the other sheets vanishes. This also explains the trace identity without any assertion of flatness at the higher-codimension branch locus.
* On a resolution of the strict transform of $D$, the comparison section of $\mathcal O(\widetilde D-aH)$ has no pole at divisors dominating divisors of $X$: at their generic points some $a_i$ is a unit. Poles over codimension at least two do not contribute to its intersection against $H^3$. Thus the lower bound in $6a\le\widetilde D^2H^3\le36/m$ is legitimate. The upper bound is the ordinary surface Hodge index inequality for ample approximations to the big nef $H$.
* In the trace case, $b_{ij}$ is regular by cancellation at the sole possible prime pole $D$. The assumption on $H^0(aH-D)$ implies that restriction determines it uniquely as a polynomial. The gcd condition removes every additional divisorial pole of $z$, since finite maps send prime divisors to prime divisors. In the effective case $ma=6$ and ampleness on $W$ indeed force $aH-D\sim0$.
* At a generic point of any base divisor the norm has integral elementary symmetric coefficients except possibly over $F=0$, where only one conjugate has a simple pole. This proves regularity of the coefficients of $F\operatorname{Nm}(1+zw)$. The degree-$m$ field assertion follows from irreducibility by positive-weight specialization at $w=0$, then Gauss’s lemma after dehomogenizing.

For later use one can carry out §2 with **only the linear span of the actual moving divisor sections**, not the complete system on the resolution. This span has dimension at least three by embedded rank at least two. In the resulting presentation its rational sections span
$$
\mathbf C\oplus zL,\qquad L\subset S_a,\quad \gcd L=1.
\tag{10}
$$
Call this the intrinsic presentation. Its weight $a$ is independent of choices. In fact two presentations with the same reference divisor give
$\mathbf C\oplus zL=\mathbf C\oplus z'L'$.
Comparing $zg=c_g+z'g'$ for two independent $g$'s forces $c_g=0$ and $z/z'$ to be downstairs, since $z'\notin K(\mathbf P^5)$. The two gcd conditions exclude all zeros and poles of this ratio, so the weights agree and the ratio is scalar. Changing the reference graph adds a polynomial translation to $w=-1/z$.

### Caveat: $P_1\ne0$ is not automatic at a special smooth fiber

The norm morphism $\nu:\Lambda\to\mathbf P(S_6)$ is finite, and its lift does extend on every normal parameter model by the finite birational graph argument. A smooth coefficient member must have $c\ne0$, because the entire coefficient infinity consists of $P_mg^m$. However, after recentering at a special smooth graph $w=u$, one can have
$$
Q_w(x,u)\equiv0 .
$$
For example $Q=F+w^2$ with $w$ of weight three, and the family $F+(sL+tM)^2$ for two independent cubics. The coefficient member at the origin is smooth and the entire lifted derivative there is zero. A general reference member has the nonzero coefficient required in §2.

There is a precise remedy even for immersed branches of the **coefficient image** rather than just on an étale marking cover. If $j$ is the first nonzero translated coefficient at a preimage of a smooth $F_u$, every limiting tangent direction of that graph branch lies in
$$
\{[\,Q_j(x,u)h^j\bmod F_u\,]:[h]\in\mathbf P(S_a)\}.
\tag{11}
$$
Indeed lift an arc after finite base change and take its leading term. This map has no base points and is injective: an equality would give a multiple of $F_u$ equal to the product of $Q_j$ and a difference of $j$-th powers, impossible by irreducibility unless the difference is zero. For $j>1$ its image contains no projective line: it is finite injective, with polarization $\mathcal O(j)$, so every curve has degree divisible by $j$. The full tangent cone is contained in the finite union of these graph-branch cones. An immersed coefficient family of rank at least two therefore has its linear tangent image in a branch with $j=1$; the common-factor conclusion survives there. This does not identify the Zariski tangent space of a singular coefficient image with the image of its normalization differential.

## 2. Hyperplane perturbation and local monodromy

The perturbation proof is valid, and in fact proves the group-generation assertion before applying the cohomology representation.

For any nonconstant projective curve map $f:C\to\mathbf P^N$ transverse to a reduced discriminant and missing its higher-codimension strata, the endomorphisms $A$ for which $Af$ is defined everywhere and has the same transversality properties form a nonempty Zariski open of the affine space of endomorphisms. It is connected. It contains a rank-two endomorphism: first take a basepoint-free pencil on $f(C)$, then identify its target with a general line so that its finitely many branch values miss the line’s discriminant points. Along a path the finite puncture sets move by isotopy, so the images on fundamental groups are conjugate.

For the resulting finite map to the line, delete also its branch values. The punctures of the discriminant have trivial permutation monodromy, and the branch meridians generate a transitive permutation subgroup. Multiplying any loop by branch meridians until its lift closes proves surjectivity after filling those branch values. The line surjects to the ambient complement by the pencil-through-a-good-point argument: the base loops of its bundle of good punctured lines contract via the constant section, and the image contains a dense open of the ambient complement.

Perturbing a possibly nontransverse $f$ now gives the claimed formula. Take disjoint disks at the original punctures and small ambient neighborhoods of their images; the maps on their compact exterior are homotopic in the complement, while the new loops inside each disk belong to the corresponding local group. In particular, independently of semisimplicity,
$$
J/I\ \hookrightarrow\
\bigoplus_p \left(L_p/\operatorname{im}(T_p-1)\right)^* .
$$
Changing access arms by old loops or local loops does not change the resulting invariant test.

Two relevant refinements:

1. At a smooth reduced discriminant branch with meridian $T$ and contact order $b$, the local defect is zero exactly when $T$ has no nonidentity eigenvalue whose order divides $b$. This follows from $T^b-1=(T-1)(1+\cdots+T^{b-1})$, including the generalized eigenspace at $1$. In particular any positive order works for unipotent local monodromy.
2. **Nodal sections can also be allowed through singularities of $Q$.** If $Q\cap H$ has an ordinary node at $q\in\operatorname{Sing}Q$, the tangent dimension of $Q$ is six, so the germ is a hypersurface. Taking the given hyperplane as $t=0$, the parametric Morse lemma gives coordinates
   $$
z_1^2+\cdots+z_5^2+t^e=0,\qquad e\ge2
$$
   since the singularity of $Q$ is isolated. For nearby hyperplanes write $t=\psi(z,\lambda)$ and $b(\lambda)=\psi(0,\lambda)$. The critical point $z_c$ satisfies $z_c\in(\psi_c^{e-1})$, with $\psi_c=\psi(z_c,\lambda)$; the coefficients of these corrections vanish at the original parameter. Thus $\psi_c$ is a unit times $b$, and the critical value is a unit times $b^e$. The local reduced branch is the hyperplane of sections through $q$, and its meridian acts by the $e$-th power of the nodal reflection. Set $e=1$ for a node at a regular point of $Q$. For simultaneous nodes the exact residual count is therefore **one per node with $e$ odd and reduced contact order even**. If $e$ is even the entire local branch acts trivially.

The disjoint Milnor balls justify that the transported local reflection lines are independent and mutually orthogonal, even if the discriminant branches do not have simple normal crossings.

A boundary distinction is essential: a point with $c=0$ always gives a nonreduced **coefficient sextic**, but the corresponding hyperplane section of $Q$ can be smooth. On $c\ne0$ the graph and coefficient families are identified; the graph local system is the appropriate extension across the smooth hyperplane points at infinity. Invariance of a marked vector there follows since deleting the additional points surjects on fundamental groups. The M33 argument for an **unmarked** curve, by contrast, still requires its changing nontransverse clusters to admit the indicated actual nodal sextic disks; it cannot be invoked at an arbitrary coefficient infinity.

The cycle step checks out: the projective-bundle incidence on a resolution gives the full invariants by the global invariant cycle theorem, and rational connectedness gives the coniveau-one restriction by [Arapura, Lemma 2](https://arxiv.org/pdf/math/0502257#page=1). The unmarked averaging argument uses the correct irreducibility result for isolated singularities, [Di Gennaro–Franco, Theorem 3.1 and Corollary 3.7](https://arxiv.org/html/0803.1627v2#S3). The noncone and weighted twist $5544/a$ are covered by M48, including its weighted resultant calculation.

## 3. Profinite index: stronger exact theorem

Write $\Gamma=\pi_1(P^\circ)$, $H$ for the image of a general opposite component, and $m$ for the original Stein degree. Under the same assumptions I get
$$
\boxed{\widehat\Gamma/\overline H\simeq\mathbf Z/k,\qquad
mk\le6,\qquad k\mid a\ \text{if }m>1}
\tag{12}
$$
where $a$ is the intrinsic weight (10). This works for parameter dimension $r\ge2$ and embedded rank $r$, using M63, not just for surfaces.

The normality and component count in §4 are correct. Over a dense open of the Stein model, the smooth opposite family with its deleted boundary is locally trivial; its fiber subgroup is normal in the total fundamental group. That group surjects onto $\Gamma$ by the simply connected hypersurface fibers and removal of a proper closed subset. This also identifies the images of the different general components up to conjugation, hence as the same normal subgroup. For each finite quotient $A$ the lifted Stein degree is $m[A:H_A]$. One need not choose a point simultaneously general for infinitely many covers: use the fixed fibration open to transport $H$, then choose a point suitable for the particular cover being counted.

### Why the quotient is cyclic

Take a finite Galois parameter cover with group $A$. Its induced Stein cover $W'\to W$ has Galois group $G=A/H_A$ of order $n$: over general opposite fibers the parameter deck transformations act on the connected components of the lifted covering by this quotient. Equivalently this follows from taking relative algebraic closures in the tower of function fields.

For $mn>1$, apply §2 on $W'$, using the span of the actual sections $V=\mathbf C\oplus zL$ as above. The deck transformations permute the moving prime divisors. For $\sigma\in G$ choose $b_\sigma$ with divisor $\sigma D-D$, so that $b_\sigma\sigma(V)=V$. For $g\in L$ write
$$
b_\sigma\sigma(z)g=c_g+zg'.
$$
Comparing two independent $g$'s and using $z\notin K(\mathbf P^5)$ forces every $c_g=0$ and $g'/g$ common. Multiplication by this common rational function preserves the nonzero finite-dimensional space $L$, so it is scalar, by taking an eigenvector. Also $b_\sigma=c+zh$ with $c\ne0$, since the invertible linear transformation preserves $zL$. It follows that on $w=-1/z$ the group acts faithfully by
$$
w\longmapsto \lambda_\sigma w+h_\sigma(x).
$$
A finite translation subgroup in characteristic zero is trivial. Thus the scalar character embeds $G$ into $\mathbf C^\times$, and translating by the average center makes the action multiplication by roots of unity. The equation becomes
$$
Q'(x,w)=R(x,w^n).
$$
In particular the fixed field is generated by $w^n$.

Every finite quotient killing $H$ is consequently cyclic of order at most $\lfloor6/m\rfloor$. A profinite group with uniformly bounded finite quotient orders is finite (take a quotient of maximal order and refine it with every other quotient). This proves the first two assertions of (12).

Let $a'$ be the intrinsic lifted weight. In centered coordinates the graph values $h_t\in S_{a'}$ descend on $W$ as $h_t^n$. Their differences still have gcd one: if an irreducible polynomial divides $h_t^n-h_0^n$ for every $t$, irreducibility of the parameter and the finite possibilities modulo that prime imply $h_t\equiv h_0$ modulo the prime for all $t$. This contradicts the gcd-one property of the lifted differences. Taking the norm of the divisorial sections over $W'/W$ gives the same moving sections on $W$, now represented by $h_t^n-h_0^n$ at weight $na'$. Uniqueness of (10) gives $a=na'$ when $m>1$. Applying this to the maximal quotient proves $k\mid a$. In particular intrinsic weight one forces profinite surjectivity even for nontrivial Stein degree.

For any connected finite étale parameter cover associated to $L_0\le\Gamma$, not necessarily Galois, the lifted Stein degree is exactly
$$
m[\Gamma:HL_0].
$$
Thus the attainable lifted degrees are precisely $m d$, $d\mid k$.

### Exact converse by extracting roots

The following characterizes the possible index in terms of equations on the specified smooth parameter open.

* If $m>1$, write the intrinsic affine graph as $g:P^\circ\to S_a$. Then $n>1$ divides $k$ **if and only if** $n\mid a$ and for some fixed $c\in S_a$, $g+c$ takes values in the cone of $n$-th powers of forms of degree $a/n$, with the divisorial common-zero order of its coefficients divisible by $n$ at every prime of $P^\circ$.
* If $m=1$, replace that condition by a representation
  $$
[F_t]=[P_0+B f_t],\qquad
  f:P^\circ\longrightarrow S_{nb},\qquad nb\le6,
$$
  with fixed $P_0\in S_6,\ 0\ne B\in S_{6-nb}$, and $f$ taking values in $n$-th powers of degree-$b$ forms, with the same divisorial condition.

Necessity follows from the centered deck action above. For sufficiency normalize the extraction of an $n$-th root of the indicated polynomial map. Away from zero, the power map is the usual $\mu_n$-torsor over the punctured power cone (the projective power map is an embedding). At a divisorial zero, write the polynomial as a scalar times the $n$-th power of a primitive form in the DVR. The scalar valuation is its common-zero order, so the divisibility condition gives unramified normalization. [Purity of branch locus](https://stacks.math.columbia.edu/tag/0BMB) gives étaleness everywhere on the smooth open.

Any connected component of this root cover yields on its incidence a graph in
$$
Q(x,w^n-c)=0
$$
or $P_0+B w^n=0$ in the $m=1$ case. This weighted polynomial is irreducible since restriction to the graph of a smooth member is irreducible. The induced Stein degree is therefore at least $mn$, but is at most $m$ times the component degree, itself at most $n$. Equality forces the root cover to be connected and its quotient to have order $n$. This proves the converse. The divisorial qualification is necessary if the chosen open contains rank-drop points; it is automatic where the embedded rank is at least two everywhere, by the absence of lines in the projectivized power cone.

These bounds are sharp. For $mn=r\in[2,6]$, use
$$
F+B(sx_1+t x_2)^r
$$
on a suitable smooth open of $(\mathbf A^2\setminus0)/\mu_n$, with $\mu_n$ acting by scalar multiplication. Upstairs a general opposite fiber is $r$ disjoint punctured affine lines, and downstairs it has $m$ components. The upstairs intrinsic weight is one, so (12) upstairs forces the downstairs quotient to have exactly order $n$. Nonzero KS is witnessed near Fermat by $B=x_3^{6-r}$ and the surviving mixed terms of the radial variation of $(x_1+x_2)^rB$.

Finally the fixed-vector and finite-orbit conclusions of §4 hold for finite-dimensional **complex** linear local systems as well: the finitely many monodromy matrix entries and vector coordinates lie in a finitely generated coefficient ring whose finite residue fields separate any prescribed finite set of distinct vectors. Reduction proves the same orbit bound, and the action on $H$-invariants factors through the cyclic quotient of (12). This is a profinite and linear assertion; it does not prove that the abstract discrete quotient $\Gamma/H$ is finite.

My earlier weighted-line §1 needs no correction: there the monic projection is finite, branch coincidences were removed only in dimension three, and the interpolation bundle is the fiber product, so zero prescribed weighted coordinates introduce no hidden pole or component. That calculation is not an assertion that the generally nonmonic fivefold $Q$ of the Stein construction has a finite weighted projection before normalization.
