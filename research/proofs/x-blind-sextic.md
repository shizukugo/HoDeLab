# X.10 · Exact quadratic codimension and a maximal algebraic branch for blind sextic markings

## 1. Statement

Take general data in [the moving split-quadric pencil, §§1–2](x-quadric-pencil.md), degree six, and a **smooth affine** fibre. Transport any nonzero rational marking in the exact-order-six sheet space locally in the **full** space $E$ of sextic equations in six variables. Call its analytic Hodge germ $\mathcal H$; codimension means that of the underlying set. An ambient summand does not affect the germ. Label the sheets cyclically; modulo constants the weights are $(p,q,q-p,-p,-q,p-q)$. Call $pq(p-q)=0$ the sine case.

| Equal-weight group sizes | Differential rank | Codimension of common quadratic obstruction in the tangent space | Codimension of $\mathcal H$ in $E$ |
|---|---:|---:|---:|
| $2,2,2$ | 54 | 27 | **81** |
| $2,2,1,1$ | 54 | 30 | 84–86 |
| $1,1,1,1,1,1$ | 54 | 30 | 84–96 |

In the first row a smooth incidence supporting the marking by actual surfaces is a **maximal-dimensional irreducible component** of the reduced germ. We do not assert uniqueness. In the last two rows the part of the reduced tangent cone with both lowest orders zero has codimension at least **85 in $E$**; this does not raise the global lower bound without controlling the other strata. These are local results for specified algebraic classes, not HC on arbitrary sextics.

The proof uses the detailed local computations [Hessian §§1–7](../reviews/x-blind-hessian-ref.md), [dimension §§1–7](../reviews/x-blind-dimension-ref.md) and [grouped incidence §2](../reviews/x-grouped-ref.md) as lemmas. We give their interfaces, the dimension argument and the geometric consequence here. In particular the older count of 15 in the preliminary plan is not used.

**Review scope.** The [independent cross-check](../reviews/x-blind-cross-ref.md) verifies the quadratic dimensions and analytic lower bounds, including alternative fixed-trace counts. Its caution about analytic sharpness concerns the quadratic argument alone. The matching upper bound in the first row uses the separate geometric argument in §4.

## 2. Period equations and free directions

Rescale to $F=z^6-u^6+LM+WJ$. Let $I=(W,L,M,J)$, $A$ the spatial polynomial ring modulo $I$, $U=A/(u^5)$, $V=A/(u)$. The regularity check in [the pencil, §§5–7](x-quadric-pencil.md) gives a free graded $\mathbf C[u]$-basis lifting $V$ and perfect traces $\tau$ on $U_{12}$ and $\tau_V(B)=\tau(u^4B)$ on $V_8$. On the conic, with $B_j$ binary forms of degree $j$,
\[
 V_i=(B/(a^4,n))_{2i},\qquad a=\ell m,\quad n\in B_{10}.
\]
Here $\ell,m$ cut out distinct $P,Q$ and $n$ is a unit at both. We use general $n$ and the cubic cofactor $H$ nonzero at both points. These conditions are available simultaneously: $J$ reduces to the restriction of $N$ modulo the conic equation and $a^4$ up to scale, independently of the affine pencil parameter, and restriction to the conic is onto. On $4P+4Q$ a functional $\lambda$ killing $B_6$ is Frobenius by interpolation at any seven jets. The trace is proportional to $\lambda(-/n)$, hence general among Frobenius traces as $n$ varies. The exceptional trace conditions below are finite incidence estimates, uniform in the marking: after distinguishing matrix ranks the trace tests involve only the binary data.

Write $b_i^6=1$, $c_k=\sum_i w_i b_i^k/(6b_i^5)$ for the zero-sum representative. Only $c_0,c_4$ modulo six survive, both nonzero. Put $\xi=c_4/c_0$; $w_i=c_0/b_i+c_4b_i$. Two different weights coincide exactly when $b_i b_j=1/\xi$; $\xi^3=-1$ gives the three pairs. If $\Lambda_j$ is the weighted unscaled pole-$j$ residue integral, the equations tested by $R\in E$ begin
\[
 -2\Lambda_3(pR)+3\Lambda_4(p^2R)-4\Lambda_5(p^3R)+\cdots=0.
\]
The sheet trace kills $I,z-b_i u,u^5$ at pole three. The ambient sum and Vandermonde relations give $\Lambda_3(z^k B)=C c_k\tau(u^kB)$, $C\ne0$. At pole four $(z-b_i u)^2$ annihilates the individual trace by varying the complementary quintic twice. Thus after removing $b_i^k$ the moments are affine in $k$; reducing by $F_z$ at $k=5,6$ gives
\[
 \Lambda_4(z^k u^{D-k}B)=C(k-5)c_k\tau(u^{D-6}B)/18\qquad(D\ge6).
\]
In particular orders above ten vanish. No assertion at $D<6$ is needed.

The radical $K$ of the first test has codimension 54. Modulo $I_6$, the coefficient spaces by total $(z,u)$-order are

| order | binary part (index = exponent of $z$) | coefficients |
|---|---|---|
| 2 | 1 | $X\in V_4$ |
| 3 | 1,2 | $Y\in V_3^2$ |
| 4 | 1,2,3 and $z^4-\xi u^4$ | $Z\in V_2^4$ |
| 5,6 | all | $V_1^6,V_0^7$ |

Indeed on order $j$ the independent spatial lifts satisfy the moment rows $(c_{h+k})_{0\le k\le j}$ for $0\le h\le4-j$. This gives $8+14+20+18+7=67$ free modulo $I_6$ out of 121. For $R\in K$ the linear term vanishes for every perturbation. Consequently the reduced tangent cone is contained in the common locus $\mathcal Q\subset K$ of $\Lambda_4(p^2R)=0$ for all $R\in K$.

Here $I_6$ is genuinely free in $\mathcal Q$. As in [Hessian §4](../reviews/x-blind-hessian-ref.md), vary one spatial factor at a time, allowing $z$ in its variation. If a second input is in the ideal, deform its presentation too: the derivative of this input pairs to zero with the remaining tangent input. Otherwise the two tangent lifts have order at least five together, killed on every deformed sheet, or product $z^2u^2B$. In the latter case the six deformed traces on $u^4B$ still satisfy the five ambient-sum rows and hence are proportional to $(1/(6b_i^5))_i$. Use $c_2=0$ and differentiate. This avoids assuming that a fourth pole factors through the third-pole ring.

## 3. Bounding the quadratic locus

Fix $X$ **before** taking highest weight with weights $j-2$ on the remaining orders. Retain any necessary equations on $X$ first. The associated graded ideal contains the total-order-ten parts of the tests, so these parts bound each fibre dimension from above. Their spatial trace is $\tau_V$. With $s=-c_4/6,t=c_0/6$, only indices 4 and 6 contribute, with coefficients $s,t$ up to common scale. The cubic whose derivatives give these tests has terms, up to nonzero normalizations,
\[
 hX^2,\quad X(Y_1E_1+Y_2E_2),\quad X M(Z,Z),\quad Y^tL(Z)Y,
\]
where $E_1,E_2$ are independent effective quadratics from order five and $h$ one scalar from order six. In order $(1,3;2,G)$ the symmetric $M$ has zero diagonal blocks and off-block $\left(\begin{smallmatrix}s&t\\t&-\xi s\end{smallmatrix}\right)$. The entries of $L$ are $sZ_2+tZ_G,sZ_1+tZ_3,tZ_2-\xi sZ_G$ in symmetric order. Thus $d=\operatorname{rank}M$ is 2 or 4. For $d=2$ take $y_\pm=Y_1\pm\sqrt{t/s}\,Y_2$ and change $E_i$ dually: the two active quartics diagonalize both forms. For $d=4$ the symmetric matrix $L$ is arbitrary and $M$ is not identically zero on $L(Z)v=0$ for any nonzero column $v$ ([dimension §1](../reviews/x-blind-dimension-ref.md)).

For $X\ne0$ put $\phi=\tau_V(X\cdot)$ on octics, $r$ its middle rank, $b=\min(3,r)$. Binary apolarity gives generator degrees $r,10-r$ and degree-two rank $b$. If $r<5$, the minimal generator $D$ is unique projectively. Imposing $\phi(a^4)=0$ leaves at most $r-1$ parameters over $[D]$, or $r$ for the finitely many $D\mid a^4$. In the former case $X^2=0$ costs one further dimension for general trace: writing $\phi=\lambda(\Phi\cdot)$ and $\tau_V=\lambda(T\cdot)$, the equation $\lambda(\Phi^2/T)=0$ cuts the unit $T$ properly unless $\Phi^2=0$ on the jets, which would force the minimal divisor to divide $a^4$. This argument takes fibres over general trace, not over general $X$.

If $c_X$ denotes the cost in $X$, successive linear costs in $Y,Z,E_i,h$ are $2b,dr,2b,1$. Further costs are measured on the kernels of those rows. The following details specify how the exceptional ranks in [dimension §§2–5](../reviews/x-blind-dimension-ref.md) enter; in particular the initial ranks alone do not imply the theorem.

* $r=1$: $X$ is a last jet at one root. Each projected square is $nh_2$ modulo $\ell^3m^4$, with $h_2$ a multiple of $\ell^2$. If nonzero, the sextic has dimension at most two and the projected order-three rank is four. Otherwise it is in $a^2B_2$; support length $q$ at $Q$ gives dimension at most $q+1$ and rank $q$. With both of the latter type this gains ten over the initial 14 or 16. The residual order-two jets gain at least three or four: at maximum length zero use the split form on four jets at $Q$; at positive length use the second coefficient at $P$, the top $q$ free $E$ jets at $Q$ and the remaining quadratic restrictions there. The independent interpolation and plane restriction are proved also in [Hessian §7](../reviews/x-blind-hessian-ref.md).
* $r=2$: for $D\ne a$ project the square equations on $y=Df$ to $\tau_V(D^3 f^2 B_2)=0$. The quartic $f$ has dimension at most $3,2,1$ at projected variation rank $\ge2,1,0$ respectively by [dimension §3](../reviews/x-blind-dimension-ref.md); each gains four beyond $c_X\ge6$ and the linear costs. For $D=a$ write $X=a^3 f$. **Before degeneration**, order-five test index 2 with spatial coefficient $a$ kills the $XY$ term and requires $\tau_V(a\widetilde X^2/u\bmod u)=0$. The pencil identity $Q=s_0 A-s_0^2$ on $L=0$, $s_0=-t_{\rm pencil}^2u$, gives $A^4/u\equiv-H$ modulo $(u,A_0)$ using $M_{\rm pencil}=0$. Thus the condition is $\tau_V(a^3 f^2 H)=0$, a nontrivial diagonal quadratic in the two values, raising $c_X$ to seven. The two sextics lie in $a^2B_2$ (gain four), then second coefficients at both roots and the last jets modulo $X$ gain three, including the proportional-value exception. This gives at least $7+8+2d+1+4+3$.
* $r=3$: $c_X\ge4$. On $y=Df$ the square and its projected variation gain two per sextic unless $D=\ell^2m$ or the reverse. There $c_X=5$, the two sextics gain one each and the second coefficient at the simple root gains one. Both counts give at least 27 for $d=2$ and 33 for $d=4$.
* $r=4$: only $d=2$ needs more. The restriction to $DB_2$ of the projected square has matrix from $\tau_V(D^3 B_4)$. Rank at least two gains four in the pair with $c_X\ge2$; rank one gives $c_X\ge4$ and gains two. Rank zero requires $D=a^2$. Then use the full four-dimensional kernel: if the square vanishes there, its value on a unit costs one trace parameter, and varying an active quartic by $D$ gains another row in order three or order two, unless both sextics already lie in $DB_2$.
* $r=5$: again only $d=2$ needs more. Eliminating each active quartic leaves the gradient on the sextic kernel of $F(y)=\tau_V(y^2 B_4)^t A_\phi^{-1}\tau_V(y^2 B_4)$, using the middle matrix $A_\phi$. The squarefree, nonzero nonsquarefree and identically zero cases have respective costs in $X$ at least $1,2,4$ and gradient gains at least $4,2,0$ for the pair. Here one needs the **zero polynomial** incidence estimate of [dimension §4](../reviews/x-blind-dimension-ref.md), not just a squarefree example. It separates the two trace blocks on $2P+2Q$ and charges failures of separation to the apolar pencil. The common linear cost is 23.

For $X=0,Y\ne0$ use [dimension §6](../reviews/x-blind-dimension-ref.md). Each square is $nh_2$ on $4P+4Q$, giving dimension at most three. In the diagonal case each nonzero component regains its dimension plus one by the quartic variation, then use the $E$ image and the free square if one component vanishes. For $d=4$ a unit component gives pair dimension at most four by $h h'=g^2$ for the two squares and mixed product. Its multiplication rank on quartics is five for general $n$ (failure forces $n=hf^2$ on the jets, a family of dimension at most seven). The same count holds for nonzero $h$ vanishing at a root. Otherwise both components are in $a^2 B_2$; combined support length $k=2,3,4$ costs $22-2(k-1)+2k=24$ through order three. The $E$ image and bottom jets add at least six, counting the smaller dimension of proportional pairs when $k=4$. These estimates give 27 or 30.

Finally $X=Y=0$ costs **22**. Even without degeneration only $M(Z,Z)=0\bmod a^4$ remains. For $d=2$ a zero factor costs five, and nonzero quartic factors of a scalar multiple of $a^4$ cost eight. For $d=4$ write $AB+CD$; gcd degree $j$ of $A,C$ costs at least $j$ and leaves rank at least $8-j$ on $B,D$ by the binary syzygy. Both zero costs ten. Coprime pairs attain eight. This proves equality for the quadratic locus. Adding 54 gives the lower bounds since the tangent cone has the dimension of the germ.

## 4. Sharpness, support and the third jet

On the quadric threefold in the moving hyperplane require the sextic to restrict to a product of sections, one per weight group, of degrees the group sizes. This is a smooth incidence: 140 restriction coordinates, against $5+14+1$ parameters for the hyperplane, quadric and scale and 13 per quadratic or 4 per linear projective section. Its projection is immersive here. Indeed each grouped surface is a complete intersection of degrees $1,2,j$ with $j\le2$; the three complementary forms of degrees $5,4,6-j$ are a regular sequence on its cone by smoothness of the sextic. There is no degree-six syzygy, so a fixed sextic fixes the surface infinitesimally. Together they recover the hyperplane and quadric, then the projective sections and scale ([grouped §2](../reviews/x-grouped-ref.md)). This works for reducible central divisors. Their flat classes are the grouped sheet sums. The image therefore lies in $\mathcal H$ and has codimension $140-20-(39,34,24)=(81,86,96)$ respectively. In the first case equality of dimensions makes this smooth subgerm a component. On it the weighted cycle is supported on the moving hyperplane section of the fourfold, a divisor. This is a geometric support assertion, not merely an infinitesimal deformation.

For the nonsine refinement use [Hessian §§5–6](../reviews/x-blind-hessian-ref.md). The coprime locus above is dense: positive gcd degree costs strictly more than eight (if the gcd divides $a^4$, its projective choice is finite), and eight equations cannot have a smaller-dimensional component. At general $p=z^2u^2 B+(z^4-\xi u^4)D$ the quadratic rows have rank $8+14+8=30$. After solving the linear rows the correction satisfies $\Lambda_3(qR)=3\Lambda_4(p^2R)/2$. The row $R=z^2u^2 E_2$ has zero quadratic differential there. Its corrected cubic at $D=0$ is $C c_0(\xi^2+\xi^{-1})\tau_V(B^3 E_2)/36$, nonzero for some choices by polarization. This evaluation proves nonvanishing on the family, not smoothness at $D=0$. On the smooth open the cubic must vanish in the cokernel for a tangent-cone direction: divide the rescaled equations by the square of the radial coordinate, solve the 30 independent rows, divide the remaining rows once more and specialize. Thus a dense open of this irreducible stratum is excluded even for ramified arcs. Other strata are not excluded by that calculation.
