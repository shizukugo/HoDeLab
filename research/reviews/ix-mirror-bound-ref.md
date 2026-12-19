# The sharp rank-seven mirror mass: audit of §§1–4

Let $E$ be any totally real cubic, $D=d_E$, and $q$ a seven-variable quadratic polynomial of signatures $(5,2),(7,0),(7,0)$. Suppose $2\operatorname{Tr}_{E/\mathbf Q}(bq)$, with $b$ totally positive, is rationally the sign-reversed degree-two primitive K3 space, and let $\Lambda$ be **any** placement of its integral primitive lattice. Write $[x,y]=q(x+y)-q(x)-q(y)$, so that the matrix of this polarization is twice the matrix of $q$. On a neat level of the full five-dimensional domain let $L$ be the period class and $H$ the reduced union of all candidate Weyl mirrors, whether or not a smaller group keeps their reflections.

**Conclusion.** The bound in the draft holds, and the following is the sharp uniform version:

$$
\boxed{\quad \frac{H L^4}{L^5}\ \le\ \mathcal M_*:=\frac{12594219}{10254091}=1.22821408548\ldots .\quad} \tag{A}
$$

The maximum is attained by the discriminant-49 quaternion-plus-three-squares model of §3.2, including its degree-two glues. Every other field gives a ratio below $1.2$. No $O_E$-stability of $\Lambda$, normality of $E$, or uniqueness of a class in an orthogonal genus is needed. There is a small wording hazard in §2.2 about stability under an arbitrary small compact open, explained below; the proposed canonical choice of auxiliary lattice fixes it. I find no counterexample to the actual mass inequality.

The two useful improvements are (i) replacing any auxiliary polarization lattice by an invariant lattice with just scales $0,1$, and (ii) reducing the extremal inert dyadic problem to a nonsingular binary quadratic form over $\mathbf F_8$. In particular, the apparent extra mass at a rank-six odd unimodular block is not available: its integral-value sublattice is of the same type as the standard model. The result is about precisely the stated intersection test, not pseudoeffectivity, uniruledness, or a different incidence class.

## 1. Divisor and measure checks

A rational isometry preserving the active period domain preserves its complex linear span, the active $E$-eigenspace. It preserves the other two eigenspaces by conjugating under the **absolute** Galois group, not by assuming $E$ Galois. It is therefore $E$-linear, and preservation of the $E$-form follows by inserting all $E$-multiples into the trace pairing. A stabilizer element is of finite order by compactness of a point stabilizer and discreteness. A nonreal eigenspace is totally isotropic, of dimension at most three. A real eigenspace meeting the domain is nondegenerate and its quadric has dimension two less than its vector dimension. Consequently fixing a divisor projectively forces a reflection up to sign, apart from the central signs. The moving line $W$ is defined over $E$ and totally positive. At a very general point of its mirror the primitive rational algebraic space is exactly the three-dimensional restriction of scalars of $W$: any other rational vector cuts the mirror properly, and there are countably many.

For the diagonal square, ramification above a base divisor requires trivial action on the generic fibre. In particular the period vector must be fixed; this selects the reflection rather than its negative. The exact stabilizer sequence is given immediately before Definition 5.3 in [Alexeev–Engel, §5](https://arxiv.org/html/2505.22557v4#S5), with the stack statement in Theorem 5.5; [Di Lorenzo–Fringuelli–Vistoli, Lemma 1.12](https://arxiv.org/pdf/2305.07574#page=4) gives the contraction factorization. Thus the applicable kernel is the Weyl group of the roots perpendicular to the polarization. Acting by $-1$ on all of $W$ requires a full rank-three root system. Of $A_3,A_2+A_1,A_1^3$ only the last contains this $-1$ in its Weyl group. Its discriminant form has no nonzero isotropic element (the value of a subset is half its weight modulo $2\mathbf Z$). Conversely the three commuting root reflections give the required integral isometry extending with the polarization fixed. Hence the test is exactly

$$\Lambda\cap W\simeq A_1^3. \tag{B}$$

The normal action has order two. The nontrivial central sign does not fix a divisor on a smooth product fibre, since it acts nontrivially on each factor. Flatness with integral fibres rules out prime divisors over codimension at least two. These facts justify counting the reduced union once.

Here is my normalization check. Choose one represented totally positive value $\alpha$ for each global square class, put $f=q/\alpha$, and count the two labels per line on $f=1$. With additive integral rings of volume one, the normalized local density is

$$|\det A_f|_v^{1/2}|dx/df|_v,$$

where $A_f$ is the matrix of the **polynomial**, in the same coordinates as $dx$. Finite conditions can couple the places over one rational prime. For one sign-symmetric packet the ratio is

$$ C_7(D)\prod_p I_p,\qquad C_7(D)=\frac{\pi^{21/2}}{5D^3\Gamma(5/2)\Gamma(7/2)^2},\qquad 64 C_7(D)=\frac{16384\pi^9}{3375D^3}<1.231(49/D)^3. \tag{C}$$

Indeed $G=\mathrm{SO}(q)$ acts transitively on the represented unit quadric with vector stabilizer $G_1=\mathrm{SO}(w^\perp)$, by Witt extension and a determinant correction. At almost all places the integral unit vectors are also conjugate integrally: at least one of the sum and difference of two such vectors has unit norm at an odd good place, and one can correct the sign and determinant by unit reflections. Unfolding the label sum on the adelic quotient cancels the two Tamagawa numbers, both two ([Belolipetsky–Gan, §3](https://arxiv.org/html/math/0307195v2#S3); only the Tamagawa-number assertion is needed). The quotient differential is the invariant residue differential up to an $E^\times$ scalar. The dimension difference six gives $D^{-3}$, and orthonormalizing at the real places gives the displayed finite determinant factors by the product formula. Each definite integral is $\pi^{7/2}/\Gamma(7/2)$. At the active place restrict the squared negative projection to be less than $\epsilon$; integrating the five positive coordinates first yields $\pi^{7/2}\epsilon/\Gamma(5/2)+O(\epsilon^2)$. In graph coordinates $x_j+i y_j$ of an oriented negative plane the period curvature is $\sum dx_j\wedge dy_j/(2\pi)$ at the origin, since the negative period norm, up to a constant, is $2-\sum |x_j+i y_j|^2+O(\|x+iy\|^4)$. The two normal coordinates to a mirror are the negative projection coordinates to first order. A label therefore contributes $5\epsilon/2$ times its $L^4$-volume in $L^5$-volume, and the two signs contribute $5\epsilon$. This gives (C), with no additional factor of two or factorial. Compactness follows from anisotropy over $E$ at the definite embeddings. Fixed compact finite conditions and bounded real tubes give locally only finitely many rational labels; one integrates indicators with multiplicity, not a union of overlapping tubes.

The mean is an **individual** formula here. For any finite compact open $K$ preserving the conditions, the spinor norm identifies $G(E)\backslash G(\mathbb A_f)/K$ with the quotient of its finite adelic image by the images of $G(E)$ and $K$. Indeed after correcting the spinor norm one can lift the remainder to $\mathrm{Spin}(q)(\mathbb A_f)$, integrally at almost all places by the finite good integral covering, and approximate the lift modulo the required open neighborhood by a rational spin element. This is [Kneser–Platonov, as in Rapinchuk, Theorem 2.3](https://archive.birs.ca/files/2013/13w5019/files/Rapinchuk-StrongApproximation.pdf#page=12): the spin group is absolutely almost simple, simply connected and noncompact at the active real place. The resulting finite quotient is abelian. The perpendicular six-space contains a hyperbolic plane over every finite completion by the local $u$-invariant four, and an integral one at almost all places. Two reflections on such a plane realize every spinor class, integrally for units at good places. Thus $G_1(\mathbb A_f)$ maps onto the finite quotient. Upon inserting a coset indicator in the unfolding, integration over the stabilizer fibre gives the uniform proportion of that coset, independently of the quadric point, by right invariance. This cancels the same proportion on the original group. Conjugation identifies the two orientations for the ratio, and further neat covers preserve it. Non-product $K$ causes no change. For an upper bound it suffices to use necessary local conditions on each packet; no local-to-global converse for (B) is implicit.

## 2. Auxiliary lattices, including placements not stable under the integers

Write $Q=Nv$, $O=O_v$, $\pi$ a uniformizer, $e=v(2)$. At $p$ use $V_{\mathbf Q_p}=\bigoplus_{v\mid p} V_v$. The local version of (B) implies the **simultaneous** reflection is integral on $\Lambda_p$: for a basis of norm-two orthogonal vectors $u_i$ in that intersection the transformation is $x\mapsto x-\sum (x,u_i)u_i$ for the full pairing. This is the negative identity on $W_p$ and the identity on its orthogonal complement. It need not be integral separately on the summands as an operation on $\Lambda_p$. Nevertheless each component preserves

$$ M_v=O_v(\Lambda_p\cap V_v). \tag{D}$$

At a completely split prime this is exactly $\Lambda_p\cap V_v$. The local condition is open and closed on the nonisotropic lines: nearby rational subspaces can be written as small graphs over a given intersection in a lattice splitting, and sufficiently close nonsingular Gram matrices over $\mathbf Q_p$ are integrally equivalent by the local submersion theorem. Compact support of the norm labels also follows from the bounds below.

**Wording caution.** Stability of an auxiliary lattice under just a small $K$ does not by itself imply stability under the reflections. For example at a good odd place of the standard model the first congruence group preserves the inverse image of the residue line spanned by $e_r+e_s$ in the two scalar coordinates; reflection in $e_r$ does not. Use (D), or require stability under the full local lattice stabilizer (in odd dimension one can use the negative of the reflection in $\mathrm{SO}$). This does not restrict the levels at which the mass is computed.

In a Jordan decomposition of the polarization on $M$, let $a_1,\ldots,a_7$ be the scale exponents with multiplicity; the blocks are $\pi^a U_a$ with unimodular symmetric $U_a$. Such a decomposition uses a binary block when only an off-diagonal entry has the minimal valuation. For a primitive generator $w$ of the local line in $M$ put $t=v(q(w))$. Reflection integrality forces $[w,M]\subseteq\pi^tO$. Hence the coordinates in block $a$ are divisible by $\pi^{(t-a)_+}$ and

$$\min a_i-e\le t\le\max a_i,\qquad t\equiv v(\alpha)\pmod 2. \tag{E}$$

The lower bound is from $[w,w]=2q(w)$; the upper bound is from primitivity. At almost all places $t=0$. For a fixed $t$ multiply the label by a fixed power of $\pi$ to make it primitive, normalize the target to one, and impose the coordinate divisibilities. The resulting polynomial $F$ has polarization blocks $\pi^{|a-t|}U_a$ up to a common unit. Put $d_i=|a_i-t|$ and $D_t=\sum d_i$. By coordinate invariance the density is at most

$$Q^{7e/2}\, Q^{-D_t/2}\alpha_t,\qquad \alpha_t=\int_{O^7\cap\{F=1\}} |dx/dF|. \tag{F}$$

Here one can drop primitivity after using any necessary exclusions it gives. For a fixed label there are finitely many primitive scalings by powers of $\pi$, which proves compact support. The two signs are already included in (C).

**Two-scale reduction.** For unrestricted upper estimates we may always arrange

$$\{a_i\}\subseteq\{0,1\}. \tag{G}$$

Take a homothety making the polarization integral. For $M^\#=\{x:[x,M]\subset O\}$ replace $M$ by

$$M+\pi^{-1}(M\cap\pi^2 M^\#).$$

In any Jordan basis this lowers each exponent $a\ge2$ by two, leaving exponents zero and one unchanged. Iteration terminates. The prescription is intrinsic, hence invariant under every isometry preserving the initial lattice, including the local reflections under consideration. This is the essential point: we need only an invariant auxiliary lattice; we do **not** replace $\Lambda$ in (B) by a nicer placement. At split primes where glue information is needed, keep the original (D) instead. Write $m$ for the number of ones, $r=7-m$. When convenient we can interchange $m,r$ by using $M^\#$ for the pair $(\pi q,\pi\alpha)$: the new exponents are $1-a_i$. This leaves $f$ and its measure unchanged. The choice is made once at that place, not separately for different labels. When using the determinant and label parity in §4 below, make no such interchange.

For each tuple of local exponents $t$ there are at most

$$ c_E=|\operatorname{Cl}(E)[2]|\,|O_E^{\times,+}/O_E^{\times2}|\le4|\operatorname{Cl}(E)[2]| \tag{H}$$

global totally positive square classes. Indeed the ideal of a ratio is a square, with its square root in a two-torsion ideal class; the remaining freedom is a totally positive unit modulo squares. Dirichlet's theorem and the sign of $-1$ give the bound. Local interchanges just shift the prescribed parities by fixed amounts. Thus one may sum over the tuples using the product of the local sums of **uniform** bounds, multiplying by $c_E$ only once. Coupled conditions can be discarded for upper bounds, or retained by conditional integration as below. There is no assumption that all local choices can be simultaneously realized.

## 3. General finite estimates

Let $S_v$ be an upper bound for the sum over permissible $t$ of the factors $Q^{-D_t/2}\alpha_t$ in (F), uniformly in the unit target, with primitivity exclusions when stated. Write

$$R=2^{9/2}\prod_{v\mid2}S_v.$$

This normalizes the dyadic product by $64$, since $\sum_{v\mid2} e_v\log_2(Nv)=3$. Using the odd-place bound below gives

$$\frac{H L^4}{L^5}\le 64 C_7(D)\,1.17\,R\, c_E. \tag{I}$$

### 3.1 Odd places

For any exponents, a unit target requires $r_t=\#\{i:a_i=t\}\ge1$ and gives a smooth residual unit equation in $r_t$ variables. Its relative count is at most $1+Q^{-\lfloor r_t/2\rfloor}$ by the finite-field quadratic count (diagonalize and use a quadratic Gauss sum in the additive-character expansion; rank one allows two solutions). In rank seven for target one the exact count relative to $Q^6$ is $1+\chi(-\det A_F)Q^{-3}$ when the matrix is unimodular, with $\chi$ the residue quadratic character.

For a vertex (G), $m=0$ gives $1+Q^{-3}$ as upper bound. For $1\le m\le3$, after possible interchange, the sum for $t=0,1$ is at most

$$Q^{-m/2}(1+Q^{-\lfloor(7-m)/2\rfloor})+Q^{-(7-m)/2}(1+Q^{-\lfloor m/2\rfloor}).$$

All three expressions decrease with $Q$ and are less than $0.68$ already at $Q=3$. Thus at all odd places the bound $1+Q^{-3}$ holds; their total product is at most $((1-2^{-3})\zeta(3))^3<1.17$.

We will also use a loss for a **nonconstant original list** of exponents, without (G). If $\max r_t\le4$, there are at most seven terms, each at most $2Q^{-3/2}$. If the maximum is five, the bound is $Q^{-1}(1+Q^{-2})+4Q^{-5/2}$; if six, it is $Q^{-1/2}(1+Q^{-3})+2Q^{-3}$. In the latter two cases every other $t$ differs from the dominant value by at least one on at least five or six coordinates. In particular

$$S_v<0.76\quad(Q\ge7),\qquad S_v<0.30\quad(Q\ge13) \tag{J}$$

for a nonconstant original list. This avoids any odd-place tail estimate.

### 3.2 Dyadic places, including ramification

For a character of conductor $O$ and $v(y)=-k<0$, squaring the absolute value of $\int_{O^7}\psi(yF(x))dx$ and integrating in the original variable after taking a difference gives the bound $Q^{-\sum_i(k-d_i)_+/2}$. The annihilating differences have volume $Q^{-\sum_i(k-d_i)_+}$ by the block polarization; no assumption of integral polynomial coefficients is needed. Fourier inversion on $v(y)\ge -j$ gives $Q^j\Pr(F(x)-1\in\pi^jO)$; it tends to the residue density by the local submersion theorem on the compact nonsingular fibre. The integral over $y\in O$ is $\Pr(F(x)\in O)$. Since $\sum_i\max(k,d_i)\ge7k$, this proves the single-value bound

$$Q^{-D_t/2}\alpha_t\le Q^{-D_t/2}\Pr(F(x)\in O)+B(Q),\qquad B(Q)=\frac{1-Q^{-1}}{Q^{5/2}-1}. \tag{K}$$

At an unramified dyadic place $\pi=2$ take $m\le3$ by interchange. Write the polarization as $U\perp 2T$ of ranks $r,m$, using $U(x)=x^t U x$ and likewise for $T$. Call a block even if its diagonal is divisible by two. A unimodular block of odd rank is necessarily odd. The three possibilities in (E) give the following bounds, each with an additional $B(Q)$ when it is not excluded:

* $t=-1$: $Q^{-(7+m)/2}$, and impossible when $U$ is even, since the original norm would be integral.
* $t=0$: $Q^{-m/2}$ times $1$ for $U$ even or $Q^{-1}$ for $U$ odd. In the latter case $U(x)=0$ in the residue field is the square of one nonzero linear condition.
* $t=1$: $Q^{-r/2}$ times $1$ for $T$ even or $Q^{-1}$ for $T$ odd. In fact the new polynomial, up to a unit, is $U(X)+T(y)/2$, with original $x=2X$. The vector $y$ has to be primitive, excluding $m=0,1$ altogether.

For transparency the upper envelopes, rounded upwards over the possible parity of the blocks, are

| $Q$ | $m=0$ | $m=1$ | $m=2$ | $m=3$ |
|---:|---:|---:|---:|---:|
|2|0.804|0.815|0.794|0.694|
|4|0.307|0.525|0.169|0.190|
|8|0.136|0.359|0.036|0.056|

For $e=2,3$ the cubic degree forces $Q=2$. Keeping $m\le3$, using probability at most one in (K), and summing $-e\le t\le0$ and possibly $t=1$ gives

$$ S_v\le 2^{-m/2}\sum_{j=0}^e2^{-7j/2}+\mathbf 1_{m>0}2^{-(7-m)/2}+(e+1+\mathbf 1_{m>0})B(2).$$

The maximum among $m=0,1,2,3$ is at zero, below $1.419$ for $e=2$ and $1.527$ for $e=3$. We have proved the following bounds for the normalized **whole** dyadic multiplier:

|decomposition of $2$ in the cubic|$R$ at most|
|---|---:|
|unramified $(1,1,1)$ residue degrees|12.25|
|unramified $(1,2)$|9.70|
|inert|8.13|
|ramified indices $2,1$|26.3|
|totally ramified|36|

These arguments can replace the all-exponent Fourier summation in the draft. I also checked its less sharp estimate: for fixed $k$, $\sum_i\max(k,|a_i-t|)\ge7\max(k,|\bar a-t|)$ by convexity. The tail comparison as the fractional part of $\bar a$ varies is convex on the unit interval because the breakpoints $t\pm k$ are integers. For instance the values of its $J_1$ at $3,5,8,13$ are respectively below $1.022,0.612,0.421,0.305$. The integral over the conductor ball really is the probability of an integral value, not an automatic one.

## 4. The inert dyadic extremum at discriminants 49 and 81

For $E=\mathbf Q(\zeta_7)^+$ or $\mathbf Q(\zeta_9)^+$, put $u=\zeta+\zeta^{-1}$, and choose $b=(2-u)/7$ or $(2-u)^{-4}$ respectively. These generate the codifferent positively: the norms of $2-u$ are $7,3$, the conductor primes are totally ramified, and the different exponents are two and four. Changing from a previous $b$ merely rescales $q$ by a totally positive scalar, leaving the full form and normalized norm quadrics unchanged. The trace pairing $\operatorname{Tr}(bxy)$ on $O_E$ is positive unimodular of rank three, hence $I_3$ (split off norm-one vectors by Minkowski's ball theorem). Both fields have class number one by the cubic Minkowski bound and inertness of two. The conjugates of $u$ together with $-1$ give all unit signatures: there are two negative entries in the first field and one in the second, cyclically permuted. Thus $c_E=1$.

Set $\Delta=\det A_q$ modulo squares. The determinants of the full trace form and of (B) give respectively $N\Delta$ and $N\alpha$ square: with the present $b$ the trace determinant contributes one per scalar coordinate and the factors of two are $2^{21}$ and $2^3$. At the unique dyadic place $Q=8$, both valuations are even. For a vertex (G) **without interchanging**, $m\equiv v(\Delta)+7\pmod 2$ is odd and $t$ is even. Thus $t=0$ is the only possibility. This removes the putative additional tails at neighboring scales.

### 4.1 Square determinant

If $\Delta$ is square, $q$ cannot be split at this dyadic place. A split seven-space of square determinant would be three hyperbolic planes plus $\langle-1\rangle$. Its trace would be nine hyperbolic planes plus $-2I_3$, of Witt index nine since $I_3$ is anisotropic over $\mathbf Q_2$ by reduction modulo four. The primitive K3 space has index ten: it is two hyperbolic planes, two copies of $E_8$, and $\langle2\rangle$, and $E_8$ is rationally $I_8$, hyperbolic over $\mathbf Q_2$ by determinant and Hasse invariant. Scaling $q$ by a unit does not change its Witt index.

Use the polynomial $F$ normalized to target one. Since $2^{9/2}=Q^{3/2}$, the dyadic multiplier is bounded by $Q^{3/2}Q^{-m/2}\alpha_0$. For $m\ge5$, or $m=3$ and $U$ odd, (K) bounds this by $Q^{3/2}(Q^{-5/2}+B(Q))<0.24$. For $m=1$ and $U$ even the space would be split: the nonsingular quadratic reduction of the rank-six even block splits off two hyperbolic planes, lifting integrally by smoothness, and the remaining binary block represents every unit, so cancels the scalar unit line. Indeed a nonsingular binary quadratic form over the finite residue field is either split or a scalar times a quadratic norm, and represents every nonzero value smoothly. An isotropic nonzero reduction lifts to a primitive isotropic vector, and its partner of pairing one can be made isotropic by subtracting a multiple of that vector.

For $m=1$ and $U$ odd, **restrict the rank-six block to its integral-value sublattice**. Here and below units in the normalized polynomial are absorbed into the matrices. In the residue field $k=\mathbf F_Q$ let $\ell(x)^2=\bar U(x,x)$ and let $c$ be its dual for $\bar U$, so $\ell(x)=\bar U(x,c)$. The form is nonalternating and $\ell$ is nonzero. The hyperplane $\ker\ell$ is alternating, of odd dimension five, so is degenerate; its radical is precisely $kc$. Its inverse image $S$ in the rank-six lattice has index $Q$, and $U|_S$ has rank four modulo two and determinant valuation two. Thus its scales are $0^4,1^2$. The polynomial on $S$ is integral, and every solution already lies there, because the other line has integral values. Changing coordinates to $S$ accounts exactly for the factor $Q^{-1}$ in the residue measure, equivalently changing the polarization determinant valuation from one to three for the whole lattice. The resulting case is the same as $m=3$ with the rank-four block even.

It remains to bound the density of an integral polynomial

$$ F=F_4(x)+R_3(v),$$

where $F_4$ has even unimodular polarization and the **matrix** $T$ of $R_3$ is unimodular. On $k^3$ again write $\ell(v)^2=\bar T(v,v)$, with dual $c$. Now $\ell(c)=1$: if it vanished, the alternating two-plane $\ker\ell$ would have a one-dimensional radical, impossible. Also $\ell(c)^2=\ell(c)$, giving the asserted value. Lift $c$ to a vector of norm $\beta\equiv1\pmod 2$ and split it off for $T$. The complement is even unimodular for $T$, hence

$$ R_3(v)=\beta z^2+2G_2(y)$$

with $G_2$ an integral binary polynomial of unimodular polarization. Its quadratic reduction is **anisotropic**. Otherwise $2G_2$ is a rational hyperbolic plane, while $F_4+\beta z^2$ already contains two hyperbolic planes by the same lifting and unit-cancellation argument as above. This contradicts nonsplitness.

Residues with $x\not\equiv0$ contribute exactly $1-Q^{-4}$: for each such $x$ and each $y$ there is a unique $z$ in $k$, and the $x$-gradient is nonzero. If $x\equiv0$ then $z\equiv1$ and lifting modulo four requires

$$ \bar G_2(\bar y)=(1-\beta)/2\pmod2.$$

A nonzero right side gives $Q+1$ residues, all nonzero, and a zero right side gives just the zero residue. For a fixed admissible lift $y_0$, write $x=2X$, $z=1+2Z$, $y=y_0+2Y$. After division by four the equation is

$$F_4(X)+\beta(Z^2+Z)+[y_0,Y]_{G_2}+2G_2(Y)+(\beta+2G_2(y_0)-1)/4=0.$$

It is smooth modulo two by the $Z$-derivative. For $\bar y_0\ne0$ the nonzero linear functional in $Y$ gives relative density one; for $\bar y_0=0$ the relative count is at most two by the quadratic in $Z$. The change of variables and equation multiplies each such density by $Q^{2-7}$. In the present scale type the normalized multiplier is just the density. We obtain

$$R\le1-Q^{-4}+Q^{-5}(Q+1)=1+Q^{-5},\qquad Q=8. \tag{L}$$

This proof does not require the unit target itself to be a square. The standard ternary sum of squares has $c=(1,1,1)$, $\beta=3$, and binary polynomial $y_1^2+y_1y_2+y_2^2$ on the sum-zero complement. It is anisotropic over $\mathbf F_8$ because there is no primitive cube root of unity; $(1-\beta)/2$ is nonzero there. Thus it attains (L).

### 4.2 Nonsquare determinant and coupled split places

A totally positive nonsquare $\Delta$ must have some odd valuation since the class number is one and signatures are full. Since $N\Delta$ is square and the fields are cyclic cubic, this requires a completely split rational prime with two odd determinant valuations. Such a prime is at least $13$ in the first field and $17$ in the second, by the congruences $p\equiv\pm1$ modulo $7,9$ respectively. Take the original $M_i=\Lambda_p\cap V_i$ at all three places. Their polarization is integral because $b_i$ is a unit. If both exceptional lists are nonconstant, (J) gives a product below $0.09$.

If one has constant scale $s$, then $s$ is positive odd and its $t=s$ is forced. Write $M_i^*$ for the dual with respect to the full local pairing. The glue

$$ C=\Lambda_p/(\bigoplus M_j)\subseteq\bigoplus M_j^*/M_j$$

meets each single factor trivially, by the definition of $M_i$. Fix the other two lines. In each other factor the image of $W_j\cap M_j^*$ is cyclic. The elements of $C$ whose other two projections belong to these groups inject into their product, so their image in the $i$th factor has at most two generators. If $w_i$ is primitive in $M_i\cap W_i$, it is primitive in $\Lambda_p\cap W_p$ as well. That latter lattice is unimodular by (B) at odd $p$. Pairing with $w_i$ therefore attains a unit, and its square has valuation $s$. The $i$th projection of a vector attaining a unit must be a unit times $w_i/p^s$. Since $M_i^*=p^{-s}M_i$, multiplying the projected subgroup by $p^s$ and reducing modulo $pM_i$ confines $w_i$ to a subspace of dimension at most two. The normalized smooth count for the $i$th label, conditionally on the other two, is at most $p^2/p^6=p^{-4}$. Integrating the other two unrestricted upper bounds retains this improvement. This joint argument is essential: an independent unrestricted count at a constant odd scale would lose the determinant penalty.

In either case, relative to the unrestricted odd product bound $1.17$ we can insert $0.09$. The unrestricted inert multiplier $8.13$ now suffices: even for $D=49$ the upper bound is $1.231\cdot1.17\cdot8.13\cdot0.09<1.054$.

### 4.3 Completing the two fields

For $D=81$ and square determinant, (I) and (L) give less than $0.32$. For $D=49$ and square determinant, an odd place with nonconstant original list has $Q\ge7$, so (J) gives a bound below $1.095$ after inserting $0.76$ in (I) and using (L). If every odd list is constant, its scale is even since $\Delta$ is square. The label has even valuation everywhere by (E) and the dyadic parity. It is therefore in the unique totally positive square class of one. At each odd place the normalized unimodular polynomial has square determinant, so the exact unrestricted factor is $1+\chi_v(-1)Q^{-3}$. Discarding further restrictions can only increase the integral. Consequently the only bound still needed is

$$ \mathcal M_* =64 C_7(49)(1+8^{-5})\prod_{v\nmid2,\,v<\infty}(1+\chi_v(-1)(Nv)^{-3}), \tag{M}$$

exactly the quantity in §3.2 of the draft.

## 5. The other cubics, including nonnormal fields

For $D\ge550$ use $x=2\sqrt D/9$. By the Minkowski bound, $h_E\le\sum_{n\le x}d_3(n)$: an Euler factor for a rational prime is coefficientwise bounded by $(1-z)^{-3}$. For $5\le x<6$ the sum is $16$. When $2$ is unramified, $R\le12.25$ and (I) with $c_E\le64$ is below $0.80$ at $D=550$. When $2$ ramifies there are at most two ideals of norm two and three of norm four, giving at most $1+2+3+3+3=12$ ideals through norm five. Thus $|\operatorname{Cl}(E)[2]|\le8$ (its order is a power of two), and $R\le36$, $c_E\le32$ give below $1.174$ at $550$. For $6\le x<8$ the sum is at most $28$, hence $c_E\le64$ and $D\ge729$ give below $1.008$ using $R\le36$. For $x\ge8$ the sum is bounded by $x(1+\log x)^2$ by summing over the first two divisors. Then (I) with $c_E\le4x(1+\log x)^2$, $D=81x^2/4$ and $R\le36$ is below $0.86$ at eight and decreases thereafter.

For completeness I independently enumerated the small reduced generators. Project the three-embedding lattice off $1$; its planar covolume is $\sqrt{D/3}$. The reduced-basis bound gives a shortest squared length at most $2\sqrt D/3$. Translate and negate a lift $u$ so $a=\operatorname{Tr}u$ is zero or one. It generates the field since the degree is prime. Put $T=\operatorname{Tr}u^2$ and $P=X^3-aX^2+b_1X+c$. Then $3T-a^2\le2\sqrt D$ and depressing the polynomial gives $d=\operatorname{disc} P\le(3T-a^2)^3/54$. Thus $d/D\le4\sqrt D/27<4$ for $D<550$. This integer square is one, so these polynomials give integral bases. Now $T\le15$, $-7\le b_1\le0$, $|c|\le12$ by the arithmetic-geometric mean. Loop over these bounds and $a=0,1$, reject an integral root in $[-12,12]$, and keep

$$0<d=a^2b_1^2-4b_1^3+4a^3c-27c^2-18ab_1c<550,\qquad 4d\ge(3(a^2-2b_1)-a^2)^2.$$

For $a=0$ one may negate $c$. The two smallest rows are $(1,-2,1)$ and $(0,-3,1)$ for $49,81$. The following are the remaining rows, with rounded-up bounds in the last column from (I). The $c_E$ column is an upper bound, not an assertion of the unit signature rank except when explicitly used.

|$D$|$(a,b_1,c)$|$h_E\le$|$c_E\le$|$R\le$|ratio below|
|---:|---|---:|---:|---:|---:|
|148|$(0,-4,-2),(1,-3,1)$|1|1|21|1.098|
|169|$(1,-4,-1)$|1|4|8.13|1.142|
|229|$(0,-4,-1)$|2|8|9.70|1.095|
|257|$(0,-5,-3),(1,-4,3)$|2|8|8.13|0.650|
|316|$(1,-4,2)$|3|8|26.3|1.130|
|321|$(1,-4,1)$|3|8|8.13|0.334|
|361|$(1,-6,7)$|1|4|8.13|0.118|
|404|$(1,-5,-1)$|2|8|36|0.741|
|469|$(1,-5,4)$|4|16|36|0.947|
|473|$(0,-5,-1)$|2|8|36|0.462|

To check the ideal bounds, the Minkowski cutoffs are $2$ in the first two rows, $3$ through $321$, then $4$. In row order the numbers of distinct roots modulo two and three are $(1,0),(0,0),(1,0),(0,1),(2,0),(0,2),(0,0),(1,1),(1,0),(0,1)$. The two polynomials in either repeated row give the same counts. At $404$ the reduction at two is $(X+1)^3$ and $u+1$ has absolute norm two, so the only ideals of norms two and four are principal. At $469$ there are at most two ideals of norm four. The other rows with cutoff four have inert two. At $148$ two is totally ramified and its prime is principal by $u$ or $u-1$, respectively. The powers of two bounding the two-torsion in these class numbers give (H).

Here is the extra improvement needed at $148$. Unit signatures are actually full. For the first polynomial use $u+1$ and $u/(u+2)$, with minus-sign sets $\{1\}$ and $\{1,2\}$ in increasing root order. For the second use $u$ and $(u-1)/(u+1)$, with minus-sign sets $\{1\}$ and $\{2\}$. The ratios are units because numerator and denominator generate the same prime of norm two. Including $-1$ proves the assertion. Thus the codifferent has a totally positive generator, which we can take for $b$ after rescaling. As in §4, $N\Delta$ and $N\alpha$ are squares. At the single place over two, $e=3$, residue degree one, so in (G) without interchange $m\equiv7e\pmod2$ is odd and $t$ even. Only $t=-2,0$ are possible; $D_{-2}=14+m\ge15$, $D_0=m\ge1$. Hence

$$ R\le2^{9/2}\big(2^{-1/2}+2^{-15/2}+2B(2)\big)<21.$$

This last argument uses no cyclicity. In particular the nonnormal discriminant-148 case, the most dangerous small ramified field in the coarse estimate, does not obstruct (A).

## 6. Attainment and exact evaluation

Take $E=\mathbf Q(\zeta_7)^+$, $b$ as in §4, and the quaternion algebra split at all finite places and the active real place, ramified at the other two. Use $q=\mathrm{nrd}+r^2+s^2+u^2$ on a maximal order plus $O_E^3$. The quaternion part of the trace lattice is even unimodular of signature $(10,2)$ by the finite matrix models and codifferent duality. The scalar trace part is $A_1^9$. Gluing the first eight scalar trace coordinates by the dimension-four binary code of affine functions on $\mathbf F_2^3$ gives $E_8\perp A_1$, hence the required primitive K3 lattice after adjoining the quaternion part. The code has weights $0,4,8$ and is self-dual, so the even index-sixteen assertion follows directly. In particular this is a genuine placement not stable under $O_E$: an index-sixteen enlargement at the inert prime cannot be an inclusion of $O_v$-lattices, whose finite indices are powers of eight.

Every integral vector of $q$-norm one gives (B) by the trace basis on its $O_E$-line and the absence of an even overlattice of $A_1^3$. The norm-one packet is represented and its local odd matrices have square determinant (the determinant of the matrix norm polynomial is $1/16$). The dyadic polynomial has the scale type and exact density in (L), with determinant factor $64$. Its mass therefore equals (M) by (C) on this very component. Using a common neat subgroup for the order lattice and the glue poses no difficulty. This lower bound together with the upper bound proves attainment for every such glue, without having to assume it adds no mirrors.

As a direct check on the no-extra-mirrors argument, in the order lattice $M$ the intersection with a mirror is $O_E v$ by class number one. From (B), $Nq(v)=[\Lambda\cap W:M\cap W]^2$. The quotient is elementary two of rank at most three. By inertness its index is one or eight. At eight the whole $O_Ev/2$ lies in $\Lambda$, forcing the matrix coordinates divisible by two by duality and $v_2(q(v))=2$ in the unramified cubic. The three scalar squares sum to zero modulo four. Thus their residues have sum and pairwise-product sum zero, which forces all three to vanish by anisotropy of $x^2+xy+y^2$ over $\mathbf F_8$. This contradicts primitivity. At index one the totally positive unit is a square. This also checks the draft's direct argument in the local genus model.

Finally (M) can be evaluated without a numerical Euler tail. Let $\chi$ be the primitive odd character modulo four, $\rho$ the even cubic character modulo seven with $\rho(3)=\omega$ a primitive cube root of unity. Matching split, inert and ramified Euler factors gives

$$\prod_{v\nmid2}(1+\chi_v(-1)(Nv)^{-3})=\frac{L(3,\chi)|L(3,\chi\rho)|^2}{\zeta(6)|L(6,\rho)|^2(1-8^{-6})},$$

where the product is over finite places. Indeed $1+\chi_v(-1)z=(1-z^2)/(1-\chi_v(-1)z)$, and the omitted two-factor of the reciprocal Dedekind zeta function is $1-8^{-6}$. At seven only the rational character or zeta factor remains. For a primitive character $\eta$ of conductor $f$ and parity $n$ put $S_n(\eta)=\sum_{a=1}^f\eta(a)B_n(a/f)$. The Fourier series of the Bernoulli polynomial and the Gauss sum of absolute value $\sqrt f$ give

$$|L(n,\eta)|^2=\frac{(2\pi)^{2n}|S_n(\eta)|^2}{4(n!)^2 f}.$$

For reproducibility $\rho(\pm1)=1$, $\rho(\pm3)=\omega$, $\rho(\pm2)=\omega^2$. Substitution in $B_3(X)=X^3-3X^2/2+X/2$ and $B_6(X)=X^6-3X^5+5X^4/2-X^2/2+1/42$ yields

$$ S_3(\chi\rho)=-6/49-(117/392)\omega,\qquad S_6(\rho)=96/2401-(516/16807)\omega.$$

Thus $|L(3,\chi\rho)|^2/\pi^6=1153/1075648$ and $|L(6,\rho)|^2/\pi^{12}=473152/444898517175$. With $L(3,\chi)=\pi^3/32$, $\zeta(6)=\pi^6/945$, and (C), (M) becomes

$$\frac{16384}{3375\cdot49^3}\frac{1+8^{-5}}{1-8^{-6}}\frac{945}{32}\frac{1153}{1075648}\frac{444898517175}{473152}=\frac{12594219}{10254091}.$$

This establishes the sharp comparison in (A). The full-domain, diagonal, reduced Weyl mass therefore cannot reach the threshold seven even after optimizing integral placement, field, local Jordan scales, square-class multiplicity and connected component. No conclusion about a different movable class or a lower-dimensional construction is used or implied.
