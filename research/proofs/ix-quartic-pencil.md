# IX.32d · The integral row-II quartic: its equation, conic bundle and pencil obstruction

The quartic realization uses [IX.32b](ix-quartic-return.md). See the [model audit](../reviews/ix-quartic-model-ref.md) and [period audit](../reviews/ix-quartic-period-ref.md); §6 has the corrected clearing factor. Use the [joint theorem](ix-cubic-quartics.md) for the cycle.
Work over the complex numbers. The input is the polarized row-II period family on the original line: the **unscaled** trace, the even kernel in the odd unimodular lattice of the question, and positive-loop monodromies $A,C,B^{-1}$ at $x=0,1,\infty$. I use the period construction in `research/proofs/ix-rigid-period.md` §§1,3,5–6 with the degree-four gluing of IX.32b, not a rational replacement of its invariant lattice. The Hodge data are $\delta=1/6$, $\alpha=(1/21,0,11/14)$, and the active rank-seven eigenvalue lists of `research/reviews/ix-twist-age-ref.md` §4.

**Equation.** Set $t=-19683x/128$ and $q=X^2+ZW$. The polarized generic family is isomorphic to
\[
\boxed{\quad q^2+2(XZ+YW)q-Z^3W+\frac47 Y^2W^2
 +\frac{16}{49}tY^3Z+\frac{XW^3-W^4/8}{t}=0.\quad}                 \tag{1}
\]
In particular this is a model over $\mathbf Q$; the comparison with the prescribed periods is over $\mathbf C$. No numerical period recognition or identification from the three eigenvalue lists alone is used. Sections 1–5 prove the equation, and §5.1 gives **the entire smooth locus, the six nodal points in the nonzero finite fibres, and the integral monodromy**. In §6 the total space is a conic bundle with a split cubic discriminant factor. In §7 I show that **even after any rational base change** there is no genuine linear quartic pencil giving this polarized generic fibre. The conic ruling is on the threefold, not on its relative square or its moving quadratic pullback; the distinction matters for HC.

## 1. Which section rings can occur?

Write $P$ for the odd unimodular lattice, $L=P_{\rm even}=h^\perp$, and use positive norms on the negative algebraic part, i.e. $[v,w]=-q_1(v,w)$. The relevant degree-four period facts are in [Laza–O’Grady, §§1.3, 2.1–2.2, in particular Proposition 2.2.1, and (4.1.7)](https://arxiv.org/pdf/1607.01324). The branch arrangements upstairs in the period domain are:

* nodal: norm two in $L$;
* hyperelliptic and unigonal: primitive norm four in $L$ of divisibility two and four, respectively.

The latter two together are precisely the hyperplanes of norm-one vectors in $P$: divide the norm-four vector by two and use the unique subgroup of order two of $L^*/L$. Conversely double the norm-one vector. Such a vector $v$ has $2v$ of divisibility four only if $[v,L]\subset2\mathbf Z$, i.e. $v$ is characteristic in $P$ (its pairing mod two is nonzero and vanishes on the even kernel). In a negative definite algebraic part, distinct norm-one lines are orthogonal. Thus as soon as two such lines occur they are all hyperelliptic, none unigonal.

Here is the small amount of endpoint lattice arithmetic needed. The independent calculations in `research/proofs/ix-quartic-age.md` §§2–4 also give the **full** root systems. To reproduce the following shorter input write $a=2\cos(2\pi/7)$, $b=a^2-2$, $c=1-a-a^2$, $\pi=2-a$, $O=\mathbf Z[a]$, $R(d)=D^2+dD+1$ and $p=D^4+bD^3+(1+c)D^2+bD+1$. In cyclic coordinates the two characteristic polynomials are $(D^3-1)p$ and $(D+1)(D^2+1)R(a)R(b)$. Vectors written as polynomials operate on $e_0$. In either basis $D=A,B$, the odd lattice is $\pi^{-1}O[D]e_0$ enlarged by the half $O$-line from the characteristic polynomial divided by $D-1,D+1$, respectively. Indeed the bases differ by a triangular matrix with unit diagonal entries up to sign, and the mod-two radical is the fixed line by cyclicity, determinant one modulo two and the symplectic quotient. The two Toeplitz rows before trace have initial entry 2 and subsequent coefficients of $g/f,f/g$ at infinity, respectively (use $BC=A$ in the second determinant lemma).

* At zero the rational span of the limiting two-form and its conjugate orbit is the single $\Phi_{21}$ block, irreducible over $\mathbf Q$. The primitive algebraic space is $\ker(A^3-1)$. By monic division its intersection with $P$ has $O$-basis $p(A)(1,A,(1+A+A^2)/2)/\pi$. In this basis followed by its multiples by $a,a^2$, the Gram matrix is

```
 6  3  6  4  4  6  8  6 10
 3  6  6  4  4  6  6  8 10
 6  6  9  6  6  9 10 10 15
 4  4  6  8  6 10  6  5  8
 4  4  6  6  8 10  5  6  8
 6  6  9 10 10 15  8  8 12
 8  6 10  6  5  8 14 11 18
 6  8 10  5  6  8 11 14 18
10 10 15  8  8 12 18 18 27
```

  There is no norm one; the nine norm-two lines are three $A_2$ systems cyclically permuted by $A$. Here are exact enumeration details if desired. For $G=U^t\operatorname{diag}(d_i)U$ by ordinary elimination ($U$ upper unitriangular), recurse $i=9,\ldots,1$ starting with remainder $r=2$, choosing each integer $m$ with $d_i(m+\sum_{j>i}U_{ij}m_j)^2\le r$ and subtracting that term. The nonzero results up to sign are the $A$-orbits of
```
 0 0  2  1 0 -1  0  0 -1
 1 0  1  1 0 -1 -1  0  0
 1 0 -1  0 0  0 -1  0  1
```
  on each of the three triples of coordinates the coefficient action being $(i,j,k)\mapsto(-j,i-j,2j+k)$. The three displayed lines form one $A_2$, orthogonal to its two translates. This also follows without enumeration from (2) of `research/proofs/ix-quartic-age.md`.
* At one, $\pi^{-1}Oe_0$ has the trace form $2\operatorname{Tr}(uv/\pi^2)$ in coefficients $u,v$. It contains three orthogonal norm-two lines: take $u=1-a^2,1-a,2-a^2$ (equivalently take differences of consecutive entries and the last entry of $(4-a-2a^2,3-a-a^2,2-a^2)$).
* At infinity put $J=R(a)(B)R(b)(B)/\pi$. The two vectors $J(B+(B^2+1)/2)$ and $J(1-(B^2+1)/2)$ are in $P$ by the radical test. They span the $\Phi_4$ part over $E$, so are perpendicular to the period. They are orthogonal $O$-lines, each with trace form $\operatorname{Tr}(a^2 uv/\pi^2)$. The coefficients $4-a-2a^2,3-a-a^2,2-a^2$ give an orthonormal basis in each. These identities use just $a^3=1+2a-a^2$, $1/\pi=(4+3a+a^2)/7$. On the resulting six-space $B^2=-1$. Thus there are six norm-one lines and the thirty root lines $e_i\pm e_j$ of $D_6$ in their span.

The rational Picard relation, with **coarse** Heegner divisors, is
\[
108\lambda=H_n+14H_h+78H_u.                                      \tag{2}
\]
To compute on a marked disc divide the vanishing orders of the individual hyperplane equations by the inertia order and multiply by **two**: at a generic point of each of these divisors the local period quotient is branched by a reflection (possibly represented by its negative projectively). Equality of divisors after pullback holds at intersections too. Equivalently do this on a compact level cover trivializing inertia; $\deg\lambda$ there divided by its degree is $1/6$. There is no identically vanishing factor by Picard one. The left side has degree 18. The above contributions cost at least
\[
2\cdot9/21+2\cdot3/2+(2\cdot30+28\cdot6)/28=12.
\]
The remaining six cannot pay for any new hyperelliptic or unigonal point away from infinity (zero was checked separately). At infinity, any further norm-one line is perpendicular to the six-space, and on its complement $B^7=-1$. Its projective orbit has size seven or one. Seven costs at least seven. A singleton has eigenvalue $-1$ and hence contact order $22-14=8\bmod28$ on the marked disc, again too costly. For the original six, the only possible orders are $1,15\bmod28$, from $22-21,22-7$; an excess is unaffordable. Here we used the equivariance $\Omega(\zeta u)=\zeta^{22}M^{-1}\Omega(u)$ for the marked period, $M=B^{-1}$. **The six contacts are simple and are the entire hyperelliptic arrangement on the curve.**

## 2. The endpoint projective actions and the order-three square

Use the polarized ADE models, i.e. contract the Weyl roots first. The local period charts are the Weyl quotients, [Alexeev–Engel, §5, especially Theorem 5.5](https://arxiv.org/html/2505.22557v4#S5). The residual orders at $0,1,\infty$ are $21,1,14$: the multipliers force the two nontrivial lower bounds; $C$ and $M^{14}$ are symplectic moving rank three and six and therefore Weyl. In fact passing to a chamber representative cannot increase moving rank, by moving every fixed vector into the closed chamber by one of finitely many Weyl elements. A nonidentity symplectic K3 automorphism moves rank at least eight by the two Lefschetz formulas; see `research/proofs/ix-k3-twist.md` §2. Thus one has a family of polarized ADE models on the two-point orbifold of orders $21,14$, including the extra walls with trivial inertia.

At zero the quartic has three cusps permuted transitively, so the order-seven subgroup fixes all three. Diagonalize the generator. An order-seven eigenspace of dimension at least two contains the three points, since the generator preserves every such eigenspace. Dimension three would make the quartic a cone or reducible (a fixed total degree in the remaining coordinate), impossible. The three points therefore lie on a line with coordinate weights $0,7$ modulo 21, exchanging the two coordinates and shifting all weights if needed. The quartic contains the line by intersection multiplicities. Call its coordinates $X,Y$. One normal coordinate $Z$ occurs to first order times a nonzero binary cubic vanishing at the three points. This cubic is $a_1X^3+a_2Y^3$ with both coefficients nonzero. The other first-order coefficient is zero after a possible basis change. If the quartic weight is $p$, $Z$ has weight $p$, and $W$ has weight 15 by the residue multiplier $1\bmod21$. A nonzero $W^3$ times a linear form along the line is necessary for the $A_2$ singularities: the remaining quadratic part at a cusp pairs the line parameter with $Z$ and can include $ZW,Z^2$, but no $W^2$ (its binary quadratic coefficient would vanish at all three cusps). The cubic on its null direction must be nonzero. Hence $p=3$ or 10. The complete weight-10 support for $(0,7,10,15)$ is $Y W^3,Y^3Z,X^3Z$ and makes the $Z$-vertex an extra singularity. Thus
\[
 (a_X,a_Y,a_Z,a_W)=(0,7,3,15),\qquad
 F_0\text{ has precisely }Z^3W,Y^3Z,XW^3,X^3Z.                     \tag{3}
\]
Each coefficient is nonzero, including that of $Z^3W$ by the vertex test.

At infinity the section ring gives a double cover of a quadric, [Laza–O’Grady, Remark 2.1.3 and Proposition 2.2.1](https://arxiv.org/pdf/1607.01324#page=27). The quadric must be a cone. For a smooth quadric the pullback of the difference of rulings is a norm-four vector $\epsilon$ with $(h+\epsilon)/2$ integral, perpendicular to all contracted roots. But $\epsilon/2$ would be one of the six norm-one lines, in the root span. In the cone case the branch passes through the vertex: otherwise the two points above it are separate $A_1$'s, and the pullback of the negative section on the resolved cone is the sum $\epsilon$ of their two roots, with the same integrality property since the hyperplane is the negative section plus twice a ruling. Those two isolated $A_1$ summands are orthogonal to the irreducible $D_6$ subsystem, again impossible. The branch polynomial has nonzero linear part in the vertex chart; otherwise the two equations there have embedding dimension four, impossible for an ADE singularity.

Write $V=f_*h$ for the four linear coordinates (sections), and $V_j=f_*h^j$. Locally by base change and Nakayama, on the effective infinity disc $v^{14}=1/x$ one has a section ring model
\[
 Q(v)-d(v)U=0,\qquad U^2=G(v),\quad \deg U=2,                    \tag{4}
\]
where $Q,G$ have degrees two and four in the linear coordinates. Indeed these generate the central presentation together with $U$; lift the quadratic relation and the quartic one, complete the square, then compare the free ranks in each degree. All choices can be made in eigenframes by averaging. Here $d$ up to a unit is $\det(\operatorname{Sym}^2V\to V_2)$. In a marked deformation away from the unigonal locus this determinant vanishes precisely on the hyperelliptic arrangement, with multiplicity **one** on each branch: at a generic smooth double quadric cover, the deformation $Q-\eta U=0,\ U^2=G$ has determinant a unit times $\eta$. Local Torelli and this transverse test suffice; Cartier divisors on the smooth marked domain are determined in codimension one. The determinant pulls to the marked family also at ADE points, by crepant resolution and pullback of $h$. On the order-28 disc it therefore has order six by §1, hence $\operatorname{ord}_v d=3$.

Normalize the weight at the cone vertex to zero. Write the three remaining weights as $a',b',c'$ with $a'+c'=2b'$ in coordinates making the cone $Y_1Y_3-Y_2^2$ (the nondegenerate three-space pairs inverse characters after a common shift). Let $U$ have weight $j$. The complete-intersection residue has weight $b'-j=11\bmod14$; the first equation gives $2b'=3+j$. Thus $b'=6,j=9$. The linear part of $G$ at the vertex needs weight $2j=4$, giving weights $(4,6,8,0)$ after ordering. The quartic relation $Q^2-d^2G$ has weight $10\bmod14$. In particular it is a square modulo $v^6$, **not just a double quadric on the central fibre**.

## 3. The global scroll forces a short equation

The line bundle for $h$ may be chosen on the two-point orbifold. For example, lift it on the ordinary open by the Brauer vanishing for a smooth complex curve, locally on the ADE discs by the polarized chart, and linearize on a disc for the finite cyclic action (normalize the power of a generator by a unit root). On a gluing annulus the two lifts differ by a line from the annulus, hence glue; the polarizations and models agree by the separated ADE period chart. Equivalently use analytic descent and GAGA on the finite cover below. One can twist by the endpoint characters to make the two common shifts exactly as in §2. Base change and local freeness follow from the K3 section dimensions, or vanishing on the resolution for positive powers of the big nef class.

In this analytic construction there is no inference that arbitrary holomorphic changes of trivialization on a punctured disc are rational. The finite cover below is compact; its section bundles and multiplication maps are algebraic by GAGA, so the graded presentation gives algebraic models. On the ordinary smooth ample open they agree analytically with the original polarized family. The isomorphism is algebraic after shrinking: the polarized Isom scheme is quasi-finite by $H^0(T_{\\rm K3})=0$ and finite type by the fixed Hilbert polynomial of the graph; shrink to a finite étale scheme and use that a section selects a degree-one component. The same argument applies downstairs. For the relative dualizing comparison at the walls one can pull to the full marked discs, where simultaneous resolution is crepant and the ring is unchanged.

Pull back to $r^{42}=x$ with its cyclic action. The resulting bundle $V$ splits equivariantly: take the sum of the maximal-degree summands of its ordinary Grothendieck splitting, split this invariant subbundle off by averaging a retraction, and diagonalize the multiplicity representation after untwisting, then induct. Let $l_i$ be the four integral degrees upstairs. The weights at zero are distinct, so order by (3); let $b_i$ be the permutation of $(4,6,8,0)$ at infinity. Using pullback weights of sections gives
\[
 l_i\equiv-2a_i-3b_i\pmod{42}.
\]
Indeed the finite-chart frame is $r^{-l_i}$ times the infinite-chart frame. Write $R$ for the saturated line of quartic relations in $\operatorname{Sym}^4V$. The residue identifies the Hodge line with $\det V\otimes R^{-1}$ away from infinity. At (4), the complete-intersection residue is $d$ times the quartic residue up to a unit, by eliminating $U$. The Hodge degree upstairs is $42/6=7$ (the relative dualizing frame of an ADE family is the extended frame by simultaneous crepant resolution); the correction at infinity is $3\cdot3=9$. Thus
\[
 \sum l_i-\deg R=16.                                              \tag{5}
\]
For a quartic exponent vector $I$ let
\[
 D_I=16+(I-\mathbf1)\cdot l,\quad
 u_I=[3-I\cdot a]_{21},\quad v_I=[10-I\cdot b]_{14},
\]
using least nonnegative residues. Its coefficient is a section of degree $D_I$, hence has powers $r^{2u_I+42k}$ for $0\le k\le (D_I-2u_I-3v_I)/42$. In particular the four terms (3) and the three terms of the square of the cone equation require $D_I\ge0$.

Here is the full integer calculation. Normalize $l_X=-3b_X$ by a common twist. In the order of (3), the row weights $(3,7,6,5)/21$ average the exponents to $\mathbf1$, so the four $D_I$ have weighted average 16. Inverting the four rows therefore gives $|l_i-l_X|\le 48$ (use the bounds $0\le D_I\le336/(3,7,6,5)_I$). Enumerate $b$ over permutations and $l_i=-2a_i-3b_i+42k_i$ with $k_X=0$ and $-3\le k_i\le3$. Retaining just the seven inequalities gives

| $b$ | $l$ | consequence |
|---|---|---|
| $4,0,8,6$ | $-12,-14,12,-6$ | no term on the $X,Y$ line by the power test |
| $6,4,8,0$ | $-18,-26,-30,-30$ | $Z^3W$ forced at both ends, absent from the square |
| $6,0,4,8$ | $-18,-14,-18,-12$ | retained |
| $8,4,6,0$ | $-24,-26,-24,-30$ | $XW^3$ forced in order two at infinity, not in a multiple of $Z^2+\beta XY$ |

For the last exclusion the order-two coefficient of a square must be a multiple of the limiting quadric: the order-one coefficient vanishes by parity. In the first, a line on a smooth quartic is impossible at Picard one. For the retained row the following are **all** possible terms, with their orders in the two uniformizers $u=x^{1/21}$ and $v=x^{-1/14}$; there are no free polynomials in $x$ in these coefficients.

| order at $v$ | monomials (order at $u$) |
|---|---|
| 0 | $Z^2W^2(9),YW^3(14),XY^2Z(7),X^2ZW(6),X^4(3)$ |
| 2 | $Y^2Z^2(4),Y^3W(9),XZ^2W(3),XYW^2(8),X^3Z(0)$ |
| 4 | $Z^3W(0),YZW^2(5),XY^3(3),X^2YW(2)$ |
| 6 | $W^4(6),Y^3Z(0)$ |
| 8 | $Y^2W^2(1),XW^3(0)$ |

Normalize the cone equation to $q=X^2+ZW$. Its square root through order four must be
\[
 q+v^2 a_0 XZ+v^4(dYW-a_0^2 Z^2/2).
\]
Indeed the quadratic weights in orders two and four allow only $XZ$ and $YW,Z^2$, and the missing $X^2Z^2$ coefficient fixes the latter scalar. The coefficient $a_0$ is nonzero by (3); scale $Z,W$ inversely to set $a_0=1$. In the zero chart substitute $(X,u^7Y,u^3Z,u^{-6}W)$ and divide by $u^3$ to obtain the descended coordinates. A monomial of order $u_I$ acquires the power $(u_I+I\cdot(0,7,3,-6)-3)/21$ of $x$. Consequently, after rescaling the base by a constant and $Y$ by a constant to normalize the two nonzero coefficients of $XW^3,Y^3Z$, the result is
\[
 F_t=q^2+2(XZ+dYW)q-Z^3W+gY^2W^2+tY^3Z+t^{-1}(XW^3+eW^4).          \tag{6}
\]
Here $t$ is a constant multiple of $x$ and $t_*$ denotes its value at $x=1$. This rescaling is only a choice of the two toric frames; the orders at zero still use $u=t^{1/21}$ after a constant rescaling. In particular the zero-chart equation is $\mathcal F_u=u^3 F_t(X,u^{-7}Y,u^{-3}Z,u^6W)$.

## 4. The scalar period equation, including its normalization

Let $\omega_t$ be the simple-pole residue for (6) using the standard homogeneous numerator. In the zero chart $\omega_t=u^{-1}\omega_{\mathcal F_u}$. At infinity substitute $(v^{-6}X,Y,v^{-4}Z,v^{-8}W)$ in (6), $v=t^{-1/14}$, and multiply by $v^{24}$ for the regular quartic $\mathcal G_v$. Then $\omega_t=v^6\omega_{\mathcal G_v}$, which is $v^3$ times a unit times the complete-intersection frame. At every other finite point it is a regular generating frame on the ADE chart.

The independent periods of $\omega_t$ span seven scalar functions by absolute irreducibility of the active constituent. The possible **least** orders of an adapted solution basis are as follows; full eigenframes are used on marked discs, including the order-28 cover at infinity:
\[
 \begin{array}{c|c}
 0&A_0=(-1,0,1,7,8,13,14)/21\\
 \infty&B_0=(6,22,7,21,14,10,18)/28\\
 t_*&0,1,2,3,4,5,1/2 .
 \end{array}                                                       \tag{7}
\]
Indeed a positive-loop eigenvalue $e^{2\pi i\theta}$ gives order $-\theta\bmod1$ of a period of the downstairs frame, by inverse monodromy of the marked period. The bounds at the endpoints are $-1/21$ and $3/14$, respectively. At the reflection there are six even solutions on the double cover and one odd. The sums of (7) are $2,7/2,31/2$, totalling 21. They are all attained, and there are no extra Wronskian zeros: the determinant of a basis and its first six derivatives times $(dt)^{21}$ has degree $-42$ counting fractional orders (its character is finite, so take a power). At the three points it has orders bounded below by the indicated sums minus 21 each, with total $-42$; elsewhere it is regular. Distinct adapted orders give a nonzero leading Vandermonde.

Thus, with $D=t\partial_t$, the scalar equation is
\[
 \left(P_0(D)-(t/t_*)Q_0(D)\right)y=0,\qquad
 P_0(s)=\prod_{a\in A_0}(s-a),\quad Q_0(s)=\prod_{b\in B_0}(s+b).    \tag{8}
\]
For detail, the monic equation in $D$ has single-valued coefficients by Cramer's rule, regular at both endpoints by (7) and the distinct orders there. At the reflection the six analytic solutions have invertible jets in orders zero through five. Eliminating their rows leaves a sixth-derivative denominator of order $1/2-6$ from the odd solution and a numerator of order at least $1/2-7$, so every coefficient has at most a simple pole. Multiplication by $1-t/t_*$ and the two indicial polynomials now prove (8). In particular this calculation does not assume that the original companion cyclic vector is the geometric Hodge generator.

## 5. Exact torus periods fix all the remaining constants

The central equation is $-Z^3W+Y^3Z+XW^3+2X^3Z$. Let $M$ have the four exponent rows in that order and let $c=(-1,1,1,2)$. Put $p=(3,7,6,5)/21=(M^t)^{-1}\mathbf1$. In $\mathcal F_u$ the other monomials have the following data: their order $k_j$, coefficient $b_j$, and vector $m_j=21(M^t)^{-1}I_j$.

| term | $k_j$ | $b_j$ | $m_j$ |
|---|---:|---:|---|
| $W^4$ | 6 | $e$ | $3,0,27,-9$ |
| $Z^2W^2$ | 9 | 1 | $15,0,9,-3$ |
| $YZW^2$ | 5 | $2d$ | $6,7,12,-4$ |
| $Y^2W^2$ | 1 | $g$ | $-3,14,15,-5$ |
| $XZ^2W$ | 3 | 2 | $12,0,3,6$ |
| $X^2ZW$ | 6 | 2 | $3,0,6,12$ |
| $X^2YW$ | 2 | $2d$ | $-6,7,9,11$ |
| $X^4$ | 3 | 1 | $-9,0,3,27$ |

For $k=0,3,5,6,11,21$, sum over nonnegative tuples with $\sum k_j n_j=k$. Define $\beta=p+\sum n_j m_j/21$, $r=\{(1-k)p\}$ componentwise, $h_i=\beta_i-r_i$. The $h_i$ are integers by the table. Use $(r)_h=\Gamma(r+h)/\Gamma(r)$ also for negative integers $h$. The exact coefficient test is
\[
 S_k=\sum_{n}\prod_j\frac{(-b_j)^{n_j}}{n_j!}
                    \prod_{i=1}^4 c_i^{-h_i}(r_i)_{h_i}.       \tag{9}
\]
The orders $3,5,6,11$ in the **upstairs** residue period are forbidden by (7), hence $S_k=0$ there. The ratio of its order-21 and order-zero coefficients is $S_{21}$, since $r=p$ and $S_0=1$.

Here is a contour proof to check that (9) really tests compact K3 periods despite the three cusps. In the torus take coordinates $y_i$ given by the first three central monomials with coefficients divided by the fourth with its coefficient. This is an étale isogeny up to translation. Set $y_i=-\rho s_i$, $\sum s_i=1$, and take $\rho$ once about 1 in a small circle. For $s_1=z,s_2=(1-z)w,s_3=(1-z)(1-w)$ take the product of two Pochhammer commutator contours about $0,1$ in $z,w$. The cycles lift on the torus since each defining loop has zero winding in every $y_i$. This is a tube over a compact two-cycle in the smooth part of the central quartic. For small $u$ the tube stays away from the divisor and computes a period by residue and isotopy on a compact neighbourhood; no cycle passes through a cusp or toric boundary.

Expanding the rational form on the tube, for $N=1+\sum n_j$ the integral before its multinomial coefficient is up to a common nonzero determinant
\[
 \prod c_i^{-\beta_i}\int\frac{\prod_{i\le3}y_i^{\beta_i}\,d\log y_1d\log y_2d\log y_3}{(1+\sum y_i)^N}.
\]
Use consistent roots from a fixed logarithmic lift. The $\rho$ residue contributes $(-1)^N\binom{N-1-\beta_4}{N-1}$ and the phase $e^{\pi i(N-\beta_4)}$. The two beta integrals contribute $\prod_{i\le3}\Gamma(\beta_i)/\Gamma(N-\beta_4)$ times the four monodromy factors from $\beta_1,\beta_2+\beta_3,\beta_2,\beta_3$. This is Euler's beta integral with its Pochhammer continuation, [DLMF 5.12.12](https://dlmf.nist.gov/5.12.E12). These factors are nonzero for the specified $k$ and depend only on the fractional parts. By reflection, the remaining scalar besides $\prod\Gamma(\beta_i)/(N-1)!$ is proportional to $e^{-\pi i\beta_4}\sin(\pi\beta_4)$, also periodic and nonzero. Multiplication by the signed multinomial leaves precisely (9) times a nonzero factor depending only on $r$. In particular the order-zero coefficient is nonzero.

For reproducibility these are the first three sums with denominators cleared:
\[
\begin{aligned}
12S_3&=-35+12dg+8g^3,\\
252S_5&=-469d-12d^2g-147g^2+260dg^3+104g^5,\\
3780S_6&=-5691-544d^3-18816dg+2112d^2g^2-4928g^3+11088dg^4+3696g^6+22680e.
\end{aligned}
\]
Thus $g\ne0$ and $G=g^3$ satisfies $16G^2-208G+315=0$, i.e. $G=45/4$ or $7/4$. At $45/4$ these equations give $dg=-55/12,e=7245913/5511240$ and $g^4S_{11}=-13984175845/5143824$, excluded. At $7/4$ one gets $d=g^2,e=-1/8$ and
\[
 S_{21}=-155465/476171136,\qquad Q_0(-1/21)/P_0(20/21)=155465/3096576.
\]
A short exact recurrence for reproducing the larger numbers without gamma functions is as follows. Initialize each summand to $1$ and $z=(3,7,6,5)$. For $j$ in table order loop $n_j=0,\ldots,\lfloor k_{\rm remaining}/k_j\rfloor$ recursively, reducing the remaining budget, multiplying by $(-b_j)^{n_j}/n_j!$, and adding $n_jm_j$ to $z$. At a budget-zero leaf, for each $i$ let $a_i=[z_i]_{21}$. While $z_i>a_i$ subtract 21 then multiply by $z_i/(21c_i)$; while $z_i<a_i$ multiply by $21c_i/z_i$ then add 21. Sum the leaves. For $S_{21}$ or $g^4S_{11}$ substitute $d=(dg)/g$ and reduce powers of $g^3$; all remaining exponents are multiples of three.

The first Frobenius recurrence of (8) now gives $t_*=-19683/128$. Replacing $Y$ by $Y/g^2$ in (6) gives (1). All choices of cube root have disappeared. This proves a polarized identification, not only a Picard–Fuchs match: (3)–(6) were forced for the actual period family and (9) determined the coefficients of that family.

### 5.1. Exact bad values, exceptional nodes and integral monodromy

Use the normalized equation (1), **not** (6). In the following formulas $\theta$ runs through the three roots of $\theta^3+\theta^2-2\theta-1=0$; take $W=1$. The nonzero finite singular fibres and points are exactly the following:
\[
\begin{array}{c|c|c}
 &t=-19683/128\quad(x=1)&
 \displaystyle t=t_\theta=\frac{4096}{125653498-31033863\theta-55921075\theta^2}\\ \hline
 X&(-6+4\theta+2\theta^2)/27&(-110+28\theta+49\theta^2)/16\\
 Y&(-84+28\theta+56\theta^2)/729&(384167-94871\theta-170961\theta^2)/512\\
 Z&(20-4\theta-12\theta^2)/81&(-1500+370\theta+667\theta^2)/32
\end{array}                                                     \tag{12}
\]
Thus the left column is a *single* three-node fibre, the right column **three different** one-node fibres. The three $t_\theta$ are distinct, finite, nonzero and different from $t_*$ since their reciprocals are conjugates of a nonrational element of a cubic field.

Here is an exact substitution test and exhaustion proof, not a discriminant sample. Put $y=4Y/7$, $q=X^2+Z$. Reduce modulo the cubic for $\theta$ after inserting either column. The four expressions that vanish are
\[
\begin{split}
 &q^2+2XZq-Z^3+\tfrac74(2yq+y^2+t y^3Z)+(X-1/8)/t,\\
 &4Xq+2Zq+4X^2Z+7Xy+1/t,\qquad 2q+2y+3ty^2Z,\\
 &2q+2X(q+Z)-3Z^2+\tfrac72 y+\tfrac74 t y^3 .
\end{split}
\]
These are the equation and its affine derivatives up to nonzero constants. The three points over $x=1$ are distinct by the formula for $X$. Away from zero and infinity the equations constructed in §§2–3 are ADE models. Each distinct singular point costs at least one positive root, more than one for a worse-than-nodal ADE singularity. On a marked disc each corresponding hyperplane equation vanishes to order at least one. At $x=1$ the three points hence cost at least $2\cdot3/2=3$ in (2), and the other three cost at least $2\cdot3=6$, since the marked monodromy there is trivial. Together with the endpoint costs $2\cdot9/21$ and $(2\cdot30+28\cdot6)/28$ this exhausts (2). Therefore every point in (12) is $A_1$, with no further nonzero finite singular fibres or points. All these hyperplane contacts have marked order one. The transverse smoothing coordinate at an $A_1$ is the square of the marked root coordinate (the local Weyl quotient). At $x=1$ its downstairs order is thus one, and at each $x_\theta=-128t_\theta/19683$ it is two. In particular the three apparent values are genuine singular **quartics**, not additional nontrivial local monodromies. The incidence total is smooth at the first three nodes and has an ordinary threefold node at each of the other three. This argument also forces the full contracted system at infinity to be precisely $D_6$.

Equivalently the ordinary quartic discriminant of the binary quadratic family obtained by homogenizing $tF_t$ from (1) is, up to a nonzero constant, on the finite chart
\[
                t^{114}(t-t_*)^3\prod_{\theta}(t-t_\theta)^2
\]
with multiplicity 93 at infinity. In fact on the stable zero chart the discriminant order is 18: nine marked root hyperplanes, each simple by equality in (2), counted twice. The quartic discriminant and the nodal divisor agree there by the generic one-node test. The ordinary quartic discriminant has degree $4\cdot3^3=108$ by the resultant of partials, and transforms by the 108th power of the coordinate determinant by homogeneity and $\mathrm{SL}_4$-invariance. The substitution at zero in §3 has determinant $u^4$ and rescales the polynomial by $u^{-3}$, giving order $(18+108)/21=6$ in $t$ for the Laurent equation, before multiplying by $t$. Total degree $216$ finishes the count.

For clarity, the integral identification and operators on the open
\[
                  \mathbf P^1_x-\{0,1,\infty,x_a,x_b,x_c\}
\]
are as follows. Put $f=(D^3-1)p,\ g=(D+1)(D^2+1)R(a)R(b)$, $N=O[D]/f$, $e_i=D^i$, and take
\[
 P=\pi^{-1}\big(N+O\,f(D)/(2(D-1))\big),\qquad
 L=\{v\in P:\operatorname{Tr}G(v,v)\in2\mathbf Z\}.
\]
The polynomial quotient in this formula is taken before reduction modulo $f$. Use $G_{ij}=u_{|i-j|}$ with $u_0=2$, $u_j=[D^{-j}]\,g/f$ for $j>0$. Up to a common marking and compatible positive meridians the primitive cup form is $-\operatorname{Tr}G$ and the representation is
\[
 T_0(v)=Dv,\qquad T_1(v)=v-G(v,e_0)e_0,\qquad
 T_\infty=(T_0T_1)^{-1},\qquad T_{x_\theta}=1.                 \tag{13}
\]
It extends fixing $h$ on the glued degree-four K3 lattice. At $1$ this is the product of the three integral nodal reflections in the orthogonal norm-two lines of §1; no labeling of the individual meridian paths to the three simultaneous nodes is needed. The statement follows because (1) was deduced in the actual family, and the coordinate descent was by isomorphisms of the polarized generic models. On their common smooth open the given integral identifications therefore agree after marking; the connected smooth locus extends these local systems uniquely across any further regular points. Rationally the nonscalar action is multiplication by $a$ on $E[D]/f$, extended by zero on $\mathbf Qh$ if viewed as primitive-supported. At a very general member $\rho=1$ and $\operatorname{End}_{\rm HS}T=E$ by the irreducible-period argument of `research/proofs/ix-rigid-period.md` §1. This describes the operator on cohomology; geometric realization of it by a cycle needs a separate argument.
 
One can even specify the generator **without choosing an $E$-basis in the geometric fibre**. For the meridians (13) put $A=T_0$, $P_-=1-T_1$ and $S=\sum_{j=0}^{6}A^jP_-A^{-j}$. Then on primitive cohomology
\[
 m_a=\left(\sum_{j=0}^{6} A^j(P_- A P_- -P_-)A^{-j}\right) S^{-1}.            \tag{14}
\]
Indeed $P_-v=G(v,e_0)e_0$, $P_-Ae_0=(1+a)e_0$, and $S v=\sum G(v,e_j)e_j$ is invertible. Thus the specified word in the actual monodromy operators is a single-valued rational, self-adjoint Hodge action satisfying $m_a^3+m_a^2-2m_a-1=0$. Individual meridians are not asserted to be Hodge endomorphisms of a fixed fibre.

## 6. A conic bundle with three conjugate lines; what it does and does not prove

In the chart $Z=1$ take $u=X$, $r=W$, $T=t/r^3$, $V=TrY$. The equation multiplied by $T^2$ is
\[
 T^2((u^2+r)^2+2u(u^2+r)-r)+T(2V(u^2+r)+u-r/8)+4V^2/7+16V^3/49=0.
\]
Define $H=T(r+u^2+u-1/2)+V-1/16$, $J=u-4(2V-T-9/8)$. Completing squares gives
\[
 H^2+\frac T8 J^2=2D(T,V),\quad
 D=\prod_{a'=a,b,c}\left(T-\frac{2a'+6a'^2}{7}V+\frac{(1+2a')^2}{8}\right).  \tag{10}
\]
For example expanding the product by $a'^3+a'^2-2a'-1=0$ gives $T(2V-T)^2-8V^3/49+19T^2/8-5TV+3V^2/14+83T/64-V/16+1/512$. The inverse is $u=J+4(2V-T-9/8)$, $r=(H-V+1/16)/T-u^2-u+1/2$, then $t=Tr^3,Y=V/(Tr)$. This is a conic ruling over a rational surface of the **original threefold**, with every open restriction specified by the nonzero denominators. In fact adjoining $\sqrt{T}$ gives a rational threefold by factoring the left side; on the open the base function remains $t=Tr^3$.

Consequently the same ruling does not give a conic on the relative product by elimination. On a general projective conic of (10), $r$ has two double poles, hence degree four. After the moving quadratic pullback $w^2=t-s$ the generic curve of that ruling is a double cover of the conic branched in twelve points (three general values of $r$, the poles even), of genus five. On the full relative square the two conic coordinates must satisfy $T_1r_1^3=T_2r_2^3$, not a linear equality in free projective coordinates. Even for an arbitrary linear quartic pencil, elimination of its parameter gives a bidegree $(4,4)$ hypersurface in $\mathbf P^3\times\mathbf P^3$, not a rationality theorem for its relative product.

**Support.** The dominant rational cover just obtained has a smooth projective resolution of its graph; push-pull divided by its generic degree recovers the entire cohomology of the target smooth model. In degree three the extra cohomology in resolving a rational source comes from $H^1(-1)$ of blow-up centres, giving coniveau one **for this threefold**. It gives no such inference for the moving twist. In degree four a comparison of cycles made on common opens of smooth projective models may lose a Hodge class supported on the complements. This difference is algebraic: for a proper closed support in dimension $n$, the pure weight $-(2n-4)$ of its $H_{2n-4}$ comes from resolutions of its components by proper descent and weight strictness, hence contributes divisor Gysin from $H^2$ or codimension-two fundamental classes. Split the pure Hodge map and use Lefschetz $(1,1)$; see also `research/proofs/ix-pencil-square.md` §1. No identification of the open conic computation with a cycle realizing a nonscalar RM operator on the quartic square follows from these corrections alone.

## 7. No linear quartic pencil, including rational pullbacks

Here a pencil means an actual bidegree $(4,1)$ equation over a new parameter line, allowing arbitrary rational changes of projective coordinates on the generic fibre. This includes birational K3 identifications: smooth K3s are minimal and on the geometric generic Picard-one fibre the primitive ample class is unique.

**Hodge bound and determinant normalization.** If a rational pullback of degree $N$ has such a pencil, its upper degree is at most one. The pencil incidence is an integral hypersurface with relative dualizing sheaf pulled back from $\mathcal O(1)$, by adjunction. For a resolution the trace into this dualizing sheaf is injective by generic isomorphism and torsion-freeness, even without normality of the incidence (apply [Stacks, 0B6X](https://stacks.math.columbia.edu/tag/0B6X) to both dualizing complexes in their common dimension). Push forward to the base. The resulting subline is the upper extension by [Fujino–Fujisawa, Theorem 2.15](https://arxiv.org/pdf/2304.00672). Its degree is $N/6+\sum\{e_p\alpha_p\}$ by the finite-monodromy upper-frame calculation. Thus $N\le6$, then $N/6+N/21\le1$, so $N\le4$. For $1\le e\le4$, $\{11e/14\}=1-3e/14$; the degree equals the number of points above infinity. Hence there is just one, and the upper line equals the whole incidence line. Choose the new coordinate with that point at infinity.

At each finite point the pullback of the residue of (1) is an upper generator, since even at zero $e/21<1$. Thus in a hypothetical frame matrix $M$ of point coordinates the pencil polynomial is, up to a **constant**,
\[
                       F_t(M\mathbf X)/\det M.                   \tag{11}
\]
Indeed the two residues generate the same upper line throughout the affine base, so differ by a nowhere-vanishing regular function there. Here $F_t$ denotes the normalized (1), and (11) is invariant under scalar rescaling of the matrix.

We use this elementary version of Smith reduction. For $B=\operatorname{diag}(w^{d_i})M(w^m)$, $M$ over $\mathbf C((w^m))$, one can change the columns by an invertible matrix over $\mathbf C[[w^m]]$ so that $B=U(w)\operatorname{diag}(w^{n_i})$ with $U$ invertible regular and $n_i\equiv d_i\bmod m$ after indexing. The entry $U_{ji}$ has powers congruent to $d_j-d_i\bmod m$; in particular $U(0)$ mixes only equal residues. To see this, filter the reduction of the column lattice modulo $w$ by ambient order, choose a compatible basis, and lift with the indicated orders, averaging the lifts under $v(w)\mapsto\operatorname{diag}(\zeta_m^{-d_i})v(\zeta_m w)$. Original columns are invariant, so the reduction action is trivial and the change of basis is over the coarse ring. The leading vectors are independent: a relation at unequal orders would cancel the leading vector(s) of maximal order by adding multiples of lower-order lifts with positive powers of $w$, contradicting the adapted filtration. This proves the assertion including repeated residues.

**At a preimage of zero.** Choose $t=w^{21e}$, putting the unit into the coarse parameter, and $B=\operatorname{diag}(w^{e(0,7,3,-6)})M(w^{21})$. Formula (11) becomes $w^e\mathcal F_{w^e}(B\mathbf X)/\det B$, with central support (3). For $e=1,2,4$ all row residues are distinct; for each of the four central monomials $I$ the integer $I\cdot n-\sum n_i+e$ must be nonnegative. It is a multiple of 21 by the weights. The positive weighted relation of §3 now expresses $e$ as a nonnegative integral combination of $3,7,6,5$, impossible for each of $1,2,4$.

Only $N=e=3$ remains, so after changing the new parameter $t=z^3$. A regular balanced model at zero is
\[
            F'_z=F_{z^3}(X,z^{-1}Y,Z,zW).
\]
Its weighted orders from the preceding transformation are $(0,0,9,3)$. It is the **unique** balanced lattice there up to homothety. Indeed for a further matrix on $F'_z$, divide the reduced orders by three and normalize the smaller of the first two to zero, obtaining $(0,D,A,B')$ with $D\ge0$ a multiple of seven, $A\equiv3,B'\equiv1\bmod7$. The leading binary variables can mix. In central coordinates the terms are $Z\psi_3(X,Y)+W^3\ell(X,Y)+c Z^3W$ with $\psi_3$ squarefree and prime to $\ell$. Let $p=0$ or 1 be the minimum $Y$-power in $\psi_3$ and $j=0$ or 1 that in $\ell$. The three inequalities are
\[
 2A-D+1\ge0,\qquad B'\le 1-(1-p)D,\qquad A\le2B'+1-(1-j)D.
\]
Since $p+j\le1$, $D\ge7$ is impossible. Thus $D=0$, whence $A=3,B'=1$. The reduced leading exponents coincide with the original ones; here this really gives the same lattice, since their spread $9$ is less than 21 and $U_{ji}$ has the specified congruence. Conjugating $U$ by the original diagonal therefore gives an invertible coarse integral matrix.

At other finite points $F'_z$ is a stable quartic (only ADE singularities, [Laza–O’Grady, around (2.1.4)](https://arxiv.org/pdf/1607.01324#page=27)). Any determinant-balanced local change is integral up to scalar: after Smith reduction nonconstant weights would give a one-parameter subgroup for which every central monomial has nonnegative normalized weight, contradicting stability. Therefore the global matrix on $F'_z$ can be taken polynomial with constant nonzero determinant. Simply clear denominators and divide out the common polynomial gcd of its entries; a determinant zero at a finite point is now impossible.

**At infinity in this last case.** Put $z=\eta^{-14},v=\eta^3$. The regular quartic at infinity for (1) is
\[
 \mathcal G_v=q^2+2v^2XZq+v^4(2YWq-Z^3W)
    +v^6(-W^4/8+16Y^3Z/49)+v^8(4Y^2W^2/7+XW^3).
\]
Then $F'_z(M\mathbf X)=\eta^{-72}\mathcal G_{\eta^3}(B\mathbf X)$ with $B=\operatorname{diag}(\eta^{18},\eta^{14},\eta^{12},\eta^{10})M(\eta^{-14})$. Having degree at most one requires every coefficient on the right before $\eta^{-72}$ to have order at least 58. Apply the reduction above with $m=14$; the four residues are distinct. Write $n_i$ for the reduced orders. Their sum is 54 by the constant determinant. The terms $X^4,Z^2W^2$ give $4n_X\ge58$, $n_Z+n_W\ge29$, hence $n_X\ge18$ and $n_Y\le0$ by congruences.

In the $Y$ column of $U$, the $X,Z,W$ entries have orders at least $4,12,10$. An $X$ entry of exact order four gives order 16 in the pure $Y^4$ coefficient via $X^4$, without cancellation, impossible. Thus that entry has order at least 18. Now the $Y^3Z$ coefficient of $\mathcal G_{\eta^3}(U\mathbf X)$ has exact order 18, supplied by its displayed $v^6$ term: the $Y$ column has $q$-order at least 22 and all terms of smaller $v$-degree give higher orders. It follows $n_Z+3n_Y\ge40$, so $n_W\le -4+2n_Y\le-4$. Finally the $W$ column has $X,Y,Z$ orders at least $8,4,2$. If its $Z$ entry has exact order two, the pure $W^4$ coefficient has order four from $q^2$. Otherwise that entry has order at least 16 and the coefficient has exact order 18 from $-v^6W^4/8$. Neither permits the required order $58-4n_W$. This excludes the last case.

Thus the global equation is short but not a disguised linear pencil. The argument did not use a smooth-total-space assumption on a proposed pencil, and the negative statement is specific to a polarized quartic pencil, not to unrelated correspondences or moving transforms.
