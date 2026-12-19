# M116 · A single moving diagonal test for the full Lefschetz inverse

**Purpose.** Does an ambient correction on a low-codimension branch disappear automatically? No such implication is assumed. We isolate precisely the open conjecture it would imply. For the origin of the arguments see [the fixed-ambient converse](../reviews/phase6-mixed-ambient.md), [the unequal-weight construction](../reviews/phase6-ambient-inverse.md), and [the diagonal simplification and audit](../reviews/phase6-inverse-diagonal.md). All cohomology is rational Betti; $\operatorname{Alg}^i$ denotes the rational cycle image.

## 1. The test

Let $Z$ be any connected smooth projective complex $m$-fold, $m\ge2$, with very ample $L$. On $Y=Z^2\times\mathbf P^1$ write $H=L_1+s L_2$, $s$ any fixed integer $\ge3$, $h$ the hyperplane on the last factor, $M=H+h$. Let $T=\Delta_Z\times\{o\}$ for a fixed point $o$. For every sufficiently large $d$, take the open of smooth $X\in|\mathcal I_T(dM)|$, inclusion $i:X\hookrightarrow Y$, and set

$$\beta=M^{-1}[T]_Y,\qquad \alpha_X=[T]_X-d^{-1}i^*\beta.$$

The inverse in the definition is only the **linear inverse** from hard Lefschetz. Then the following are equivalent:

1. The correspondence Lefschetz standard conjecture $B(Z,L)$: for every $k\le m$ the inverse of $L^{m-k}:H^k(Z)\to H^{2m-k}(Z)$ is induced by a rational algebraic correspondence.
2. For one such $d$ the specified marking $\alpha_X$ is algebraic for very general $X$ of this system.
3. For every such $d$ the marking is algebraic on every smooth member.

The test concerns nonzero **evanescent** rational Hodge classes lying on actual marked branches of codimension at most $h^0(Z,(s+1)dL)=O(d^m)$ in the full smooth equation space. It is not the assertion that one other algebraic class exists.

## 2. Geometry, spread and extraction

For $d$ large the twisted ideal is generated and generates the twisted conormal along $T$. The conormal rank $m+1$ exceeds $\dim T=m$, so the incidence of sections singular on $T$ is proper. Bertini handles the complement. Flatness of the fixed $T$ and ambient restriction gives the actual codimension bound by restriction of equations. Gysin kills $\alpha_X$. Moreover by the exact normal sequence,

$$[T]_X^2=\int_T c_m(N_{T/X})=(-d)^m\int_T M^m+O(d^{m-1}),\qquad (i^*\beta/d)^2=O(1/d).$$

Thus the evanescent part is nonzero and $\mathbf Q[T]_X$ has zero intersection with the ambient image.

If (2) holds, $i^*\beta$ is algebraic for very general $X$. A countable union of proper closed subsets cannot cover a complex irreducible variety. Apply this to products of relative Hilbert schemes with rational weights, over the smooth open. Being the specified flat class holds on entire connected components by constancy of cycle classes. A dominating component gives, after cutting to a generically finite multisection, pushing forward and dividing by degree, a cycle over an open of the parameter space. Take closure in the universal incidence over the full system. Over $Y\setminus T$ this incidence is a projective bundle with relative hyperplane the parameter hyperplane. Its projective bundle formula writes the cycle as a sum of pullbacks from the open times powers of that hyperplane. On restriction to a general individual $X\setminus T$ only the constant term survives; close that coefficient in $Y$ to obtain $\delta\in\operatorname{Alg}^m(Y)$. Thus $i^*(\beta-\delta)$ is supported on $T$, hence is a multiple of $[T]_X$ by support duality. The intersection just proved trivial and weak Lefschetz give $\beta=\delta$. Conversely algebraic $\beta$ directly implies (3). This step uses neither an inverse correspondence nor a variation conjecture.

## 3. Unequal weights recover odd as well as even inverses

Write $\beta=A+hB$. Comparing the coefficients of $M\beta=h[\Delta_Z]$ gives $HA=0$, $A+HB=[\Delta_Z]$. Hence $\Gamma=B/(1+s)$ satisfies

$$H^2\Gamma=\Delta_* L.\tag{1}$$

It is algebraic if $\beta$ is, by projection along $\mathbf P^1$. Conversely (1) has a unique solution in $H^{2m-2}(Z^2)$ by hard Lefschetz. An algebraic solution gives algebraic $\beta$ by the displayed formulas.

Regard $\Gamma$ as an operator lowering degree by two, acting from the first factor to the second. Equation (1) is $\Gamma L^2+2sL\Gamma L+s^2 L^2\Gamma=L$. On each primitive string $v,Lv,\ldots,L^rv$ ($v$ has degree $m-r$), the solution sends $v$ to zero and $L^jv$ to $a_j L^{j-1}v$, where

$$a_j=\frac{1-(-s)^j(1-j/(r+1))-\frac j{r+1}(-s)^{j-r-1}}{(1+s)^2}.$$

Indeed $a_0=a_{r+1}=0$ and $a_{j+2}+2s a_{j+1}+s^2a_j=1$ for $0\le j<r$, by the double root $-s$ of the homogeneous recurrence. For the top vector the equation is automatic. This defines a rational cohomological operator and hence a class by Künneth and duality; uniqueness in (1) identifies it. For $1\le j\le r$ the second numerator term has modulus at least $3^j/(j+1)\ge3/2$, the last less than $1/3$, so none vanishes. For $s=2,r=j=2$ the coefficient vanishes: symmetric or merely different weights should not be substituted without a check.

On $H^k$, $u=m-k\ge0$, the operator $\Gamma^u L^u$ is invertible since it acts by nonzero scalars on the string decomposition. If $\Gamma$ is algebraic, a rational polynomial $P_k$ in that operator inverts it there by Cayley–Hamilton. Then $P_k(\Gamma^u L^u)\Gamma^u$ induces the required inverse. Nothing required an algebraic projector onto $H^k$ in this direction.

For completeness assume (1) of the list, i.e. $B(Z,L)$. Write $C_i$ for its algebraic inverses on $H^{2m-i}$. The degree projectors are algebraic by induction from the outside. If $Q$ is the identity minus the already constructed outer projectors onto degrees outside $[i,2m-i]$, then $Q L^{m-i} Q$ acts there only from degree $i$ to degree $2m-i$. Compose on the left and on the right with $Q C_i Q$ to obtain the two respective projectors; use the remainder at the middle. On $H^i$, $i\le m$, the primitive projector is $1-L C_{i-2}L^{m-i+1}$ for $i\ge2$, the identity otherwise. For a fixed string start degree $i=m-r$ the operator from degree $i+2j$ to degree $i$ given by the primitive projector after $C_i L^{r-j}$ picks out the coefficient of $L^j P^i$. Indeed contributions of shorter strings die on multiplication and contributions of longer strings land in $LH^{i-2}$. Compose with $a_j L^{j-1}$ and sum over $i,1\le j\le r$, using the degree projectors. This realizes $\Gamma$ algebraically, completing the equivalence.

## 4. Consequence for the precise range of M111

For fixed smooth $(Y^{2n+1},M)$, $n\ge2$, and $d$ sufficiently large, set $a=\lfloor(d-1)/2\rfloor$. Consider the following assertion for **all** such $d$: every rational evanescent Hodge marking on a smooth divisor in $|dM|$ with an actual branch of codimension $c<\binom{a+n+2}{n+2}$ is algebraic. It is equivalent to

$$M\operatorname{Alg}^n(Y)=\operatorname{Alg}^{n+1}(Y).\tag{2}$$

Indeed [M111](vi-mixed-ambient.md) bounds the dimension of degree-$a$ restrictions on the common base by $c$. A component of dimension at least $n+2$ contradicts this by linear Noether normalization. Thus the general class is a supported algebraic class plus an ambient term by resolution, strictness and $(1,1)$. Pushing forward the equality gives the ambient term algebraic by (2) and hard Lefschetz. Specialize algebraicity by proper cycle spaces on the reduced branch. Conversely repeat §2 for every smooth integral $n$-fold in $Y$. The $O(d^n)$ cost lies strictly inside the bound. These classes span $\operatorname{Alg}^{n+1}(Y)$ by [Kollár–Voisin, Theorem 1.2](https://arxiv.org/pdf/2311.04714#page=2). This proves (2). Thus the assertion **for every ambient** implies full $B$ for all smooth projective varieties by §§1–3; conversely universal $B$ implies (2) directly. The ambient fourfold-section case alone does not give arbitrary-dimensional $B$. Neither endpoint is asserted. These obstructions concern ambient correction, not the full Hodge conjecture on complete intersections of projective space.
