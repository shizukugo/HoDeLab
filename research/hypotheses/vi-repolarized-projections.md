# Uniform limitations for reducible curves under a varying polarization

ContactTransfer. The fourfold is fixed and the four generating sections vary. The general-polarization thresholds, support-theorem assertions and examples are not necessary for [M88](../reports/VI_PENCIL_RIGIDITY.md). Distinguish a perverse summand with proper support from the entire kernel of restriction to the smooth-fiber locus.

**There is a uniform exclusion theorem, but planes are unavoidable.** For any fixed smooth polarized fourfold $(X,H)$ with $b_2=1$, for all sufficiently large $k$, **every** transverse four-section system of $A=kH$ has geometrically integral general fiber over every irreducible surface of degree at least two in $\mathbf P^3$. The threshold is independent of the four sections.

For a smooth sextic with its hyperplane polarization, my explicit sufficient thresholds are:

| $k$ | Possible degrees of divisorial reducibility |
|---:|---|
| 1 | 6 only |
| 2 | $\le5$ |
| 3 | $\le4$ |
| 4–7 | $\le3$ |
| 8–22 | $\le2$ |
| 23–57 | planes or singular quadric cones |
| $\ge58$ | planes only |

In particular the **primitive proper-support contribution to $H^4(X)$ is zero for every $k\ge23$**. This does not imply vanishing of the entire discriminant-support kernel; that stronger assertion is false.

## 1. Exact partition and pencil identities

Write $\pi:Y\to X$, $B=f^*h=\pi^*A-\sum E_p$, and $N=A^4$. Let $D$ be integral of degree $\delta$, with reducible general fiber.

Every component of every fiber contains a base point: on the original curve the remaining section cuts out precisely the transverse base, and has positive degree on every component. In particular the fibers are reduced, since they are complete intersections and are generically reduced on every component. The labelled base points also destroy component monodromy.

We therefore have a partition into nonempty blocks $S_i$, of sizes $n_i$, and prime vertical divisors $V_i$ with
$$
f^*D=\sum_{i=1}^r V_i,\qquad
V_i\equiv t_i\pi^*A-\delta\sum_{p\in S_i}E_p,\qquad
t_i=\frac{\delta n_i}{N}.
$$
Indeed $B^3V_i=0$ determines $t_i$. At each assigned point $W_i=\pi(V_i)$ has germ exactly the affine cone over $D$: the four sections are local coordinates there, and the homogeneous irreducible equation of $D$ remains analytically irreducible.

This is also an exact factorization criterion: $D=(P=0)$ has reducible general fiber iff the divisor of $P(s_0,\ldots,s_3)$ on $X$ is reducible.

Take a general line in the base, with smooth complete-intersection surface $T\subset X$ before blowing up. For a component $C_i$ of a general fiber over $D$, the intersection identities are
$$
A C_i=n_i,\qquad
C_i^2=n_i(1-\delta+t_i),\qquad
C_iC_j=\frac{\delta n_i n_j}{N}\quad(i\ne j).
$$
For example, the strict transforms of the $\delta$ curves belonging to $V_i$ on the pencil slice are disjoint; squaring their sum gives the second formula after restoring the $n_i$ base points. Consequently, putting $q=K_XA^3/N$,
$$
2p_a(C_i)-2=n_i(3+q-\delta+t_i). \tag{1}
$$

For $X\subset\mathbf P^5$ of degree $d$, $A=H$, these are plane curves of degree $n_i$. Comparing plane adjunction with (1) gives
$$
(d-\delta)(1-n_i/d)=0.
$$
Thus your degree-$d$ assertion holds without a genericity assumption on the system.

There is a second useful identity. For distinct reducibility surfaces with blocks $S_i,S'_j$,
$$
|S_i\cap S'_j|=\frac{|S_i||S'_j|}{N}.
$$
This follows from $B^2V_iV'_j=0$. The centered block-indicator spaces are mutually orthogonal, so
$$
\sum_D(r_D-1)\le N-1. \tag{2}
$$
In degree six this also shows that two different divisorial partitions must have block sizes divisible respectively by two and by three. There cannot be three such partitions.

## 2. The differential bound removes every degree $\ge3$

Write $A=kH,\ K_X\equiv cH,\ W_i\equiv a_iH$, so $a_i=kt_i$. Choose a fixed integer $M$ with $T_X(MH)$ globally generated.

The conormal differential of $W_i$, restricted to $C_i$, vanishes to order at least $\delta-1$ at every assigned base point. It is generically nonzero since these curves sweep the reduced divisor $W_i$. Contracting with a suitable section of $T_X(MH)$ gives
$$
(a_i+M)\frac{n_i}{k}\ge(\delta-1)n_i.
$$
Hence
$$
\boxed{a_i\ge(\delta-1)k-M.} \tag{3}
$$
Since there are at least two blocks and $\sum a_i=\delta k$,
$$
(\delta-2)k\le2M.
$$
This excludes all nonlinear degrees except quadrics, uniformly for $k>2M$.

For the sextic one can take $M=4$, since $T_X(4)=\Omega_X^3(4)$ is generated. In the relevant borderline cases the inequality is strict: if equality holds, the conormal differential after cancelling its base zeros gives a nonzero section of $\Omega_X(-4)|_{C_i}$. Under the Euler–Plücker inclusion
$$
\Omega_X(-4)=\bigwedge^3T_X(-4)
\hookrightarrow \bigwedge^4\mathbf C^6\otimes\mathcal O_X
$$
this is constant on the integral projective curve. Its Plücker plane contains the whole curve, hence its assigned base points.

But for $k>1,\ a_i>1$, these assigned points span $\mathbf P^5$: a hyperplane containing them contains every $C_i$ by degree, since $H C_i=n_i/k<n_i$, and would therefore contain $W_i$. This proves strictness whenever needed for the table above.

## 3. Quadrics: the missing uniform obstruction

Choose a smallest block, so $a=a_i\le k$, and put $v=H^4$. For $\delta=2$,
$$
n_i=\frac{v a k^3}{2}. \tag{4}
$$
By (3), $a=k+O_X(1)$.

If $D$ is smooth, $W_i$ has at least $n_i$ ordinary threefold nodes, namely the assigned base points.

If $D$ is a quadric cone, choose coordinates with its equation independent of $s_3$. The vertex fiber is cut out by $s_0,s_1,s_2$. Its components assigned to $S_i$ have total $H$-degree $n_i/k$; along their general points $W_i$ has transverse ordinary surface nodes, by the local coordinate description at the base points. Intersecting with a general fixed very ample $|mH|$ gives a surface with at least $mn_i/k$ isolated nodes.

In both cases the required node count is asymptotically at least **one half** the top degree of the divisor in its ambient variety. The following eigenspace bound is strictly smaller.

### Uniform node lemma

On a fixed smooth projective $l$-fold, divisors numerically equivalent to $aH$ have at most
$$
\begin{cases}
\displaystyle\left(\frac{11}{24}+o(1)\right)a^4H^4,&l=4,\\[3pt]
\displaystyle\left(\frac{23}{48}+o(1)\right)a^3H^3,&l=3
\end{cases} \tag{5}
$$
isolated ordinary nodes, **even if other singularities are present**.

Here is a proof in the needed generality. Use the cyclic-cover method of [Castor–Deng–Kerr–Pearlstein, §3](https://msp.org/pjm/2023/327-1/pjm-v327-n1-p02-p.pdf#page=12), but compute the eigenspace by Riemann–Roch on the given ambient variety instead of a weighted projective Jacobian ring.

Fix a large cover order $r$. Add a divisor of bounded degree avoiding the counted nodes to make the branch bundle an $r$-th power $L^r$. This is possible uniformly by taking a sufficiently positive bounded padding twist, accounting for the finitely many numerical remainders. Smooth the branch divisor, choosing the perturbation nonzero at all counted nodes.

Each node gives the suspended singularity
$$
x_1^2+\cdots+x_l^2+z^r=0.
$$
For $t=j/r$, choose $t$ close to zero from above if $l=4$, and close to $1/2$ from below if $l=3$. Its local vanishing line in character $j$ has Hodge index $p=2$ and nontrivial smoothing monodromy. These isolated local summands survive independently: on the nonunit monodromy eigenspace the nearby-to-vanishing map is an isomorphism, and isolated support points split off even if other vanishing cycles have positive-dimensional support.

For smooth branch $R$, the nontrivial eigensheaf is
$$
\Omega^2(\log R)\otimes L^{-j}
$$
by [Esnault–Viehweg, Lemma 3.16(d)](https://page.mi.fu-berlin.de/esnault/books/esvibuch.pdf). The corresponding character cohomology is concentrated in middle degree by affine-complement vanishing and duality. The residue sequence, conormal sequence and Riemann–Roch give leading dimension
$$
\frac{(2+t)^l-(l+1)(1+t)^l+\binom{l+1}{2}t^l}{l!}
\,a^lH^l+O_{X,r}(a^{l-1}).
$$
Taking the indicated character limits gives (5). One may simply fix characters sufficiently close to the limits to obtain a strict coefficient below $1/2$.

Comparing (4) with (5) excludes both kinds of quadric. This proves the general uniform theorem.

### Explicit sextic cutoffs

For a smooth sextic fourfold the smaller component has integral degree $k-4\le a\le k$. Use the degree-$a$ cyclic cover itself.

For smooth quadrics, character $j=1$ gives the exact upper bound
$$
h_4(a)=\frac{11}{4}a^4+3a^3+\frac{159}{4}a^2+
\frac{549}{2}a+1686.
$$
For example, this is $1020-6P(a+2)+P(a+7)+P(2a+1)$, where
$P(t)=\chi(\mathcal O_X(t))=(t^4+15t^2+8)/4$.
For $k\ge23$, $h_4(a)<3ak^3=n_i$.

For quadric cones take a smooth hyperplane threefold and character $j=\lfloor(a-1)/2\rfloor$. The same computation gives
$$
h_3(a)=
\begin{cases}
(23a^3+36a^2+353a+2308)/8,&a\text{ odd},\\
(23a^3+51a^2+350a+2560)/8,&a\text{ even}.
\end{cases}
$$
For $k\ge58$ this is strictly less than $3ak^2=n_i/k$. These are sufficient bounds, not claimed optimal.

## 4. Detection bounds

There is a sharper budget than (2). The total Milnor number on the general pencil slice is
$$
\mu=c_2(X)A^2+4K_XA^3+10N,
$$
by computing its Euler characteristic before and after blowing up the pencil base. Each reducible fiber costs at least the sum of the intersections of its distinct components, by the local plane-curve Milnor formula. Thus
$$
\boxed{\sum_D\sum_{i<j}t_it_j
\le10+\frac{4c}{k}+\frac{c_2(X)H^2}{vk^2}.} \tag{6}
$$

For the proper direct-image summands there is an exact description. For this smooth fourfold-to-threefold curve map, the stalk bound and Verdier duality exclude proper supports except surfaces in perverse degree zero. At their general points the component system is constant because of the labelled sections. Their contribution is therefore
$$
\bigoplus_D IH^2(D,\mathbf Q)(-1)^{\,r_D-1}.
$$
Taking the kernel of cup product with $B$ removes the hyperplane direction in each summand. The blowup formula identifies that kernel on $H^4(Y)$ with $H^4_{\mathrm{prim}}(X)$. Hence the primitive proper-support rank is exactly
$$
\sum_D(r_D-1)\bigl(\dim IH^2(D)-1\bigr). \tag{7}
$$
Its $(3,1)$ dimension is at most
$$
\sum_D(r_D-1)\binom{\delta_D-1}{3}. \tag{8}
$$

For sextics, (2), (3), (6) and (8) give the following uniform $(3,1)$ bounds:

| $k$ | Upper bound on proper-support $h^{3,1}$ |
|---:|---:|
| 1 | 50 |
| 2 | 8 |
| 3 | 2 |
| $\ge4$ | 0 |

Indeed the sextic budget is $10+15/k^2$. At $k=2$, a quintic must have two equal blocks $t_i=5/2$, costing $25/4$ and supplying at most four holomorphic two-forms. A quartic costs at least $15/4$ and supplies at most one. At $k=3$ a quartic must have two blocks of weight two and costs four. The other degrees contribute no $(3,1)$.

Thus even allowing arbitrary special systems, the proper-support mechanism cannot supply the full sign summand with $h^{3,1}=200$. For $k\ge23$ it supplies **no primitive cohomology at all**, since planes and rank-three quadric cones both have intersection-cohomology second Betti number one.

## 5. Essential limitation: what cannot be excluded

Planes really occur in every sufficiently high degree: take $s_0=gh$ with nonconstant factors and three general remaining sections. The transverse-base requirement holds by avoiding the intersection of the factors. The corresponding plane in the parameter space has reducible general fiber.

Even more importantly, (7) is **not** a bound on the entire kernel of restriction to the smooth-fiber locus. For any fixed smooth surface $S\subset X$, take $g$ sufficiently positive through $S$, then $s_0=gh$ and the three remaining sections general. The plane reducibility divisor now supports the original class of $S$. A finite set of algebraic representatives can be treated simultaneously by taking $g$ through their union and avoiding its singular locus at the transverse base.

Alternatively, forcing two sections through $S$ realizes it over a line in the base, independently of the divisorial component-count argument.

Thus the new exclusion concerns the **proper perverse summands**, not arbitrary cycles supported over exceptional strata of the full-support term. That distinction survives even in arbitrarily high polarization degree.
