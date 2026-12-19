# M88 · Divisorial splitting in a plane projection is rigid

**Theorem.** Let $X=V(F)\subset\mathbf P^5_\mathbf C$ be smooth of degree $d\ge3$ and $\ell$ a transverse line, so $\ell\cap X=\{p_1,\ldots,p_d\}$ is reduced. Write $x=(x_0,\ldots,x_3)$ for equations of $\ell$, $y,z$ for two complementary coordinates. Let
$$ f:Y=\operatorname{Bl}_{p_1,\dots,p_d}X\longrightarrow\mathbf P^3 $$
be projection by the planes through $\ell$. Let $D\subset\mathbf P^3$ be **any** integral surface over whose geometric generic point the fiber is reducible. Then:

1. $\deg D=d$ and $D$ is a smooth surface. All the geometric generic components are defined over $\mathbf C(D)$, each with a distinct nonempty set $I_j$ of the $d$ points at infinity. They have degrees $k_j=|I_j|$.
2. After scaling the equation $G$ of $D$, there is an actual polynomial identity
$$ F=G(x)+\prod_j L_j(x,y,z),\qquad \deg L_j=k_j. \tag{1} $$
Each $L_j$ is uniquely determined up to scalar and order. The primitive cohomological contribution of sweeping these components over divisors on $D$ is given by the simultaneous cylinders of M81, with Gram matrix $k_i k_j-dk_i\delta_{ij}$ on the surface factor.
3. For two distinct such surfaces $D,D'$ and respective blocks $I,I'$ one has $|I\cap I'|=|I||I'|/d$. In particular there is at most one surface when $d$ is prime. In general $\sum_D (m_D-1)\le d-1$, with $m_D$ the number of geometric generic components.

There is no assumption that $X$ contains a specified surface or that any class on it is algebraic. The conclusion classifies what **can** be obtained from this geometric mechanism. It does not assert any divisor of reducible fibers exists. The smooth irreducible generic fiber is a plane curve, not a family of lines on $X$.

## 1. Fibers and their boundary markings

The ambient blowup of the line is the plane bundle over $\mathbf P^3$ of directions of $x$. The proper transform of $X$ is its pullback hypersurface, since the center is not contained in $X$; transversality gives the displayed blowup at the points. Equivalently the sections $x_i$ are parameters at each base point, so the local graph is the ordinary blowup. The fibers are the plane curves cut by $F$ in these planes, meeting the line at the same $d$ simple roots of the nonzero binary form $F(0,y,z)$. All have degree $d$, hence form a flat family of plane hypersurfaces. No component can be the line at infinity. Every geometric component meets that line and claims exactly its degree in distinct roots. No fiber component is repeated, and distinct components cannot share a root. At each marked point the fiber is smooth and the exceptional divisor $E_i\simeq\mathbf P^3$ is a section. The general fiber is smooth by Bertini off the base and the transverse roots at the base; smooth plane curves are irreducible by Bézout. The reducible-fiber locus is closed by properness of the multiplication maps on pairs of projective form spaces in the local plane bundles, so has finitely many divisorial components.

Over $\mathbf C(D)$ the Galois action fixes the individual roots. Thus it cannot permute distinct geometric components and each descends, for instance by normalizing one nonzero coefficient of its equation. Let $V\subset Y$ be the closure for a component of degree $k$ with block $I$. Put $e=\deg D$. It is a prime divisor of the smooth fourfold. Since all fibers are reduced and equidimensional, $f^*D$ is the sum with coefficient one of just these divisors, with no vertical divisors over a smaller subset. Indeed components have dimension three so must dominate $D$, and their multiplicities are read off the generic fiber.

Let $H$ be the hyperplane class pulled back from $X$. Weak Lefschetz and the exponential sequence give $\operatorname{Pic}Y=\mathbf ZH\oplus\bigoplus_i\mathbf Z E_i$. Restricting $f^*D$ to a section gives the integral reduced divisor $D$. Each $V$ restricts effectively because it does not contain that section. Exactly one claims the generic marked point in the fiber, so the restriction of $V$ is $D$ for $i\in I$ and zero otherwise. Since $H|_{E_i}=0$ and $E_i|_{E_i}=\mathcal O(-1)$,
$$ [V]=mH-e\sum_{i\in I}E_i. \tag{2} $$
Its degree on a general fiber is zero; $H$ has degree $d$ and each section degree one. Thus $md=ek$.

## 2. A pencil forces the degree

Take a general line $B\subset\mathbf P^3$. It meets $D$ transversely in $e$ smooth points and misses any given proper closed exceptional subset of $D$, which has dimension at most one. In particular the selected generic component spreads to integral plane curves of the specified degree there. The surface $S_B=f^{-1}B$ is the blowup of the smooth degree-$d$ surface in the corresponding three-space along $p_1,\ldots,p_d$: Bertini applies off $\ell$, and a partial derivative on $\ell$ is nonzero at each root. Restriction of $V$ gives the disjoint sum of $e$ such components in distinct fibers, each with multiplicity one by the section or generic reducedness.

Each component before blowup is an integral plane curve $C$ of degree $k$, not necessarily smooth. Its arithmetic genus is $(k-1)(k-2)/2$. Adjunction on the smooth degree-$d$ surface gives $C^2=k(k+1-d)$ since its canonical class is $(d-4)H$. The $k$ simple marked points decrease the square by $k$, giving $-k(d-k)$. Thus
$$ -e k(d-k)=(V|_{S_B})^2=d m^2-e^2 k=-\frac{e^2}d k(d-k). $$
Since $0<k<d$ and $e>0$, it follows that $e=d$, $m=k$. This step excludes exceptional divisors of other degrees, independently of the moduli of the curve components. The calculation does not use ordinary genus in place of arithmetic genus.

## 3. Lifting to equations and orthogonal partitions

The image of $V$ on $X$ is a prime divisor of class $kH$. Its section lifts to an ambient form $L$ of degree $k$ by the hypersurface restriction sequence, uniquely up to scalar since $k<d$. The sum relation in §1 gives equality of the divisors of $G$ and $\prod L_j$ on $X$, hence proportionality of their sections there. Their difference after scaling is a multiple of $F$ by degree. The multiple is nonzero: otherwise the irreducible base equation $G$ would be a product in the polynomial extension. Rescale to obtain (1). The vertex factors are nonzero and pairwise coprime. If $G$ had a projective singular point, two different $L_i,L_j$ would meet in its plane by Bézout, necessarily off the vertex. All derivatives of $F$ vanish at that point by (1), a contradiction. This proves smoothness. For $d\ge6$ the full first-period and rational reconstruction statement is [M81 §3](VI_MULTIPLE_CYLINDERS.md); the cycle composition uses just the positive-degree argument, valid also below degree six.

For two distinct base surfaces, choose $B$ disjoint from their intersection. The respective vertical divisors restrict disjointly, so
$$ 0=dkk'-d^2|I\cap I'|. $$
In the rational vector space of functions on the marked points, functions constant on each block of a partition and with zero sum form an $(m_D-1)$-space. The formula shows these spaces are mutually orthogonal in the ordinary positive definite dot product. This proves the asserted bound. If $d$ is prime, positive $k,k'<d$ cannot have $d\mid kk'$.

## 4. Finite extraction and a limit for hard markings

For a fixed transverse projection, (1) gives a direct finite search without primary decomposition of a six-variable apolar ideal. For each partition solve for forms of those degrees by comparing coefficients of $F$ except pure $x$ terms with a product having those vertex restrictions. In fact any solution is unique after normalizing the individual binary factors. At base order $j>0$, the new coefficients contribute
$$ \sum_i L_i^{(j)}\prod_{h\ne i}L_h^{(0)}. $$
Here the superscript is the homogeneous $x$-degree. If the sum vanishes, reduce modulo $L_i^{(0)}$: coprimality forces $L_i^{(j)}$ divisible by $L_i^{(0)}$, impossible in smaller binary degree unless zero. Thus each step through $\max k_i<d$ is a single injective linear solve followed by consistency checks at the higher orders. Keep the pure base difference $G$. Any resulting split gives a smooth $G$ by the argument above, hence a divisorial reducible locus. The finest partition for each $G$ comes from its geometric generic components, by §1. This recovers all the divisorial families of that projection from $F$ alone. With variable transverse line there are still finite-dimensional algebraic tests by using Grassmannian charts and coefficient comparison, not necessarily finitely many lines admitting a split.

On a fourfold with primitive rational Hodge rank one, if **any** of these swept cylinders pairs nontrivially with the marking, its primitive projection represents a nonzero multiple of that marking. Then an individual binary cylinder suffices: at least one transpose is nonzero and its corresponding injection gives a nonzero rational Hodge vector. By M75 the apolar ideal must contain both factors and hence an equation of degree at most $d/2$. Therefore on rank-one inputs with no equation in that range **no choice of transverse line** and no integral surface of exceptional directions, even of unbounded putative degree, can work by this mechanism. This no-go concerns divisor families of fiber components only. It does not exclude horizontal correspondences, loci of higher codimension, nontame centers or arbitrary algebraic cycles on $X$.
