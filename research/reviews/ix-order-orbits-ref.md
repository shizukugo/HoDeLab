# IX.136a · Real cubic orders: the integral action, a free relation basis and sharp radii

**Verdict.** [IX.136](../proofs/ix-order-orbits.md) works for every order in every totally real cubic, including nonnormal fields and non-Gorenstein orders. Its radius-two assertion is for the **centered** classes $x_v=[v]-o$. Its final degree-zero condition for the **raw** classes $[v]$ is correct, but intersecting a locally generated subgroup with the degree kernel need not preserve the generating radius. In fact, for the six-prime basis of IX.136, the sharp raw radius is **three** for all sufficiently large common degrees. No change to the centered theorem is needed.

Here are stronger results.

* One split prime suffices, with $e_3=e_1+1$. This gives sharp radius **two for both presentations**. The geometric degrees may be prescribed independently. A further refinement recovers the letter counts and the numbers of nonsingleton alternating blocks of each color from a product of actions modulo rational scalars, even at equal degrees.
* The centered integer kernel has a **free abelian basis** of four linear and twelve quadratic rules per vertex. There is an exact finite-ball version, a raw basis, and an explicit obstruction group to raw radius two. One exact sphere spans the centered ball integrally; we compute the index for raw points as well.
* After changing the normalized inputs by integral divisor tensors, the order laws hold **in integral Chow under composition** with unit an integral middle projector. Its minimum possible Betti rank is $24h$. The full middle projector can be the unit exactly when $3\mid h$. In the minimum-rank construction the three positive smooth classes can be made to commute in integral Chow. This is not an assertion of a unital homomorphism into the full correspondence ring with unit the diagonal.

## 1. Realization and the checks on IX.136

**Which inputs.** Use [IX.130](../proofs/ix-cubic-orders.md) for the exact order, [IX.128 §§2–5](../proofs/ix-cubic-products.md) for the joint group and surface, and [IX.129 §§1–2](../proofs/ix-cubic-integral.md) for the lattice and integral representatives. In particular the rational approximation in IX.128 §1 alone would not prescribe $R$. On $R\oplus R^\vee$ the trace determinant is unimodular and the multiplier order is $R$ by evaluation on $(1,0)$. The theta-null argument supplies an immersed surface of periods; the transitive three-factor argument then gives the full restriction of scalars at a very general point. These steps do not require $R^\vee$ to be invertible over $R$; see also [IX.128a](ix-cubic-products-ref.md). Taking the second hyperelliptic curve of genus $h\ge1$ as there gives $q=0$, $p_g=3h$, and the entire integral transcendental lattice $T=(H^1(C,\mathbf Z)\otimes H^1(F,\mathbf Z))(2)$, not a rational isotypic fragment. Each real embedding contributes $h$ holomorphic two-forms. The adjoint on $E$ is the identity by the trace polarization.

The ramification rows and columns on the quotient are rational, and each exceptional line connects its row and column. All their points represent one degree-one class $o$. The integral generation of the divisor lattice in IX.129 is enough **in Picard** because $q=0$ and $H^2(X,\mathbf Z)$ is torsion-free. A branch fibre is twice its strict ramification curve plus the corresponding exceptional curves. Restriction of a second divisor to any rational component thus gives its intersection number times $o$, including self-intersection. In particular $H^2=v_H o$ for $v_H=\deg H^2$.

**Transfer on zero-cycles.** Write $Y=C\times F$, $b:P\to Y$ for the blowdown, $p:P\to X$ for the quotient and $\sigma$ for its involution. For the invariant normalized divisor $D_e$ on $C^2$, let $W_e$ be the strict transform of $D_e\boxtimes\Delta_F$ in source-target order. The **full** $F$ diagonal ensures the two blowup centers are generically avoided on each component, even for vertical or horizontal terms of the divisor. Exchanged components push to the same cycle; on a stable component the nontrivial simultaneous involution fixes the image field, giving even generic degree. Thus $Z_e=(p\times p)_*W_e/2$ is integral as a cycle, not merely after taking its action. See [IX.129a §1](ix-cubic-integral-ref.md).

On zero-cycles $b_*,b^*$ are inverse by the blowup formula, and the projection formula gives
\[
 b_* W_{e*} b^*=(D_e\boxtimes\Delta_F)_*,\qquad
 p^* Z_{e*}=\tfrac12(1+\sigma_*)W_{e*}p^*.
\]
Use rational coefficients for the second calculation. The output before averaging is invariant by simultaneous invariance of $W_e$. Expanding at branch points $c_0,f_0$ and applying the invariant projector kills both one-factor degree-zero terms, since each involution acts by $-1$ there. On the spanning products $([c]-[c_0])\times([f]-[f_0])$ the action is $e$ on the first Jacobian and identity on the second; the transpose uses the Rosati adjoint. This proves the ring laws on the invariant degree-zero group by evaluating on generators, not by claiming a tensor-product decomposition of Chow groups. The identical transfer on $T$ has no Tate cross term.

Put $A=\mathrm{CH}_0(X_{\mathbf C})^0$. It is torsion-free by [Roitman](https://annals.math.princeton.edu/1980/111-3/p08), since the Albanese is zero. It is divisible, by taking a smooth connected curve through the finite support of a cycle and using its Jacobian. The equalities of the integral operators on $A_{\mathbf Q}$ therefore hold on $A$; in fact $A$ is an $E$-vector space. For a countable algebraically closed field $K$ of definition, the image $A_K$ from $K$ is divisible by the same curve argument, hence a rational subspace. It is $R$-stable when the basis cycles are defined there, and then $E$-stable. Thus nonzero order elements are injective also on $A/A_K$. Nonvanishing is checked below. The same operators need not be given by integral correspondences for elements of $E\setminus R$: their action on $T$ would not be integral.

For either direction the normalized class
\[
 G_e=Z_e-X\times Z_{e*}o-(({}^t Z_e)_*o)\times X
\]
kills $o$ and has both degrees zero: the opposite point term acts by zero on point inputs, by dimension. Neither the action on $A$ nor on $T$ is altered.

**Degrees and labels.** Let $a=+i$ mean traversal from the first slot to the second and $a=-i$ its reverse, $k_a$ the source degree. The applicable arbitrary-degree statement is [IX.95a §§3–5](ix-vertex-trees-ref.md), not just the asymmetric twists of [IX.95](../proofs/ix-vertex-trees.md). In dimension two the factorial is one. For independently prescribed large $k_a$, start with
\[
 G_{e_i}+r_i X\times o+s_i o\times X,\qquad
 r_i\equiv k_i,\quad s_i\equiv k_{-i}\pmod{v_H},
\]
using bounded residues. There are only finitely many initial choices. After smoothing the exact class is
\[
 [Z_i]=G_{e_i}+k_i X\times o+k_{-i}o\times X+q_i H\boxtimes H.                 \tag{A}
\]
The forward correction is on the **second** factor. The mixed term kills zero-cycles and $T$. This proves $Z_{a*}o=k_a o$ and $Z_{a*}|_A=e_{|a|}$, with no geometric progression needed. The original choice $r_i=s_i=1$ and enlarging the modulus by $v_H$ works too. The surfaces are smooth irreducible and finite flat in both directions. The full group is the group of the **label-preserving rooted diagram**; it does not mean arbitrary permutations of a whole depth-two endpoint fibre. Each fixed word is transitive on its leaves and gives one irreducible reduced endpoint image of generic path degree one. Smoothness of the initial surfaces does not assert smoothness of all such images.

The two signs must not be identified as geometric letters. Only reversal of the physical edge is forbidden. In the endpoint recurrence of [IX.94b §1](ix-color-words-ref.md), appending the inverse of the last letter $a_j$ subtracts $k_{a_j}-\mathbf1_{j>1,\ a_j=\bar a_{j-1}}$ times the action with that last letter removed. Thus a maximal alternating block starts with a full subtraction and continues with reduced subtractions. Across a noninverse boundary the block product resets. For a **product** of endpoint actions use the blocks of each word separately; do not concatenate across multiplication signs. This verifies IX.136 (3) on both $T$ and $A$ when all $k_a\equiv1$ at the test prime. In the six-prime construction the two specified rows are independent, and completing with the original determinant and lifting the resulting special linear matrices by elementary operations gives a genuine integral basis. A chosen block kills the first row at one of its two primes while every block is a unit on the second. A rational element of the order is an integer and would have equal residues. This proves nonzero nonscalarity, hence generation of $E$ rationally by the cubic degree.

**Generic vertices and siblings.** Fix $K$ after choosing all the data, before the root. Every vertex is generic over $K$ by finiteness and dominance at both ends. The splitting action over the abstract function field $K(X)$ contains the geometric one after base change to $\mathbf C(X)$, and automorphisms over $K(v)$ extend to $\mathbf C$ by a transcendence basis. For the entire star re-root at $v$ without fixing the former root; for a deepest swap keep the original root fixed. Only finite diagrams are needed.

If a generic point is sent by a $K$-correspondence to a rational constant, subtract the target point-cycle term, descend the equivalence to a finitely generated extension of the function field, spread out, specialize at a closed point of that model and transfer. Localization over the source places a nonzero multiple over a proper subset; its pullback on two-forms is zero. The identity and $p_g>0$ give $x_v\ne0$ modulo constants, proving faithfulness as well. In the norm check of IX.136 the two squared norms are $k^2 k$ and $k|\lambda|^2$ times the original norm, since the two finite projections have degree $k$. One eigenform suffices.

There is an alternative with **no eigenvalue size exclusion** (compare [IX.99 §2](../proofs/ix-chow-tree.md)). If two same-star neighbors are equal modulo constants, star symmetry gives $k_a x_w=e_{|a|}x_v$ there. Re-root at $w$, vary $v$ over the reverse star, and sum to get
\[
                 (k_a k_{\bar a}-e_{|a|}^2)x_w=0.
\]
A nonrational cubic element cannot have rational square. Thus the coefficient is invertible on $A/A_K$, a contradiction. Deepest-level transpositions exchanging a retained child with the omitted one now prove independence over $R$ and even $E$ modulo constants. The omitted-child induction costs no division; the star relations themselves hold in $A$, so completeness holds before quotienting by constants as well. This verifies (1) for the entire actual tree. It needs no progression if one omits the all-word arithmetic assertion and takes any nonscalar basis.

## 2. A single split prime and an optional counting refinement

Start from a basis $f_1,f_2,f_3=f_1+1$, possible since $1$ is primitive in $R$. Choose a completely split prime $p>11$ away from the order discriminant, by Chebotarev in the normal closure. It can also avoid any preassigned finite set of moduli. Write $\delta$ for the determinant of the old basis in the three split rows. Prescribe the new rows modulo $p$ as
\[
      (0,0,1),\qquad (-1,-1,0),\qquad (u,v,u+1),\qquad u-v=\delta.
\]
Choose $u$ so $u,v,u+1$ all avoid $0,1,-1$; at most seven residues are excluded. The determinant is $u-v$. The change matrix has determinant one and fixes the column $c=(-1,0,1)^t$ since each row takes $c$ to one. It lifts to an integral special linear matrix **fixing $c$ exactly**. Indeed put this primitive vector first in an integral basis; its stabilizer consists of a free top row off the diagonal and a lower $\mathrm{SL}_2$ block. Elementary reduction over the local rings $\mathbf Z/p^s$ and CRT give simultaneous lifts, including for the prime powers below.

Thus $e_3=e_1+1$. For each color the first two rows contain a zero and a sign. A singleton is killed at the zero, and every longer alternating block is killed at the sign by $(e_i^2-1)e_i^{L-2}$, while the third row is always a unit. This gives the full product conclusion for every sufficiently large tuple $k_a\equiv1\pmod p$, in particular every common $k$ in **one prime progression**, by (A). Additional compatible prior degree conditions can be retained by choosing $p$ fresh. This construction makes the unit rule especially useful for raw points in §4.

**Counting with the same valency in both directions.** Alternatively use six fresh split primes, one for each row of the table below, and take every degree $1$ modulo their cubes. This can be combined with the preceding prime. At the prime in that row, prescribe split row one to be $(a,b,a+1)$ modulo $p^3$ and row two to be $(4,4,5)$. They are distinct modulo $p$ and both evaluate to one on $c$. For a third row $(z,t,z+1)$ the determinant is affine linear in $z,t$ with a unit coefficient, so complete to the old determinant and lift as above. Let $L_i$ be the total number of letters of color $i$ and $B_i$ the number of its alternating blocks of length at least two in a product $U$ of nonempty word actions. Let $\nu$ at each test be valuation at the first split place minus valuation at the second, normalized by $v(p)=1$.

| $a$ | $b$ | $\nu(U)$ |
|---|---|---|
| $1+p$ | $2$ | $B_1$ |
| $2$ | $1+p$ | $B_2$ |
| $-2+p$ | $2$ | $B_3$ |
| $p$ | $2$ | $L_1-2B_1+B_3$ |
| $2$ | $p$ | $L_2-2B_2$ |
| $-1+p$ | $2$ | $L_3-2B_3+B_1$ |

Indeed at a letter value $z\equiv\pm1+p$ the first subtraction $z^2-k_a$ has valuation one, and all longer blocks retain valuation one since subsequent corrections have valuation at least three. At $z\equiv p$ a singleton has valuation one, length two has valuation zero, and length $l\ge2$ has valuation $l-2$: at each later recursion the $z$-multiple has strictly smaller valuation than the correction. All other safe residues are units for every length. This proves the table, including the contributions from the forced neighbor $e_3=e_1+1$. It recovers all six integers from $U$ modulo $\mathbf Q^\times$. No orientation can be read off from a singleton when the two operators coincide; no such assertion is made.

## 3. An integral basis of the relation group, not just generators

Write $V$ for the vertices, $P=\mathbf Z^{(V)}$ for their free abelian group with basis $[v]_{\rm f}$, and $F=\mathbf Z\langle t_a\rangle$ for the free associative algebra on the six oriented letters. Act on $P$ by $t_a=D_a$, the sum over the **full** $a$-star. A product $t_a t_b$ traverses $b$ first. Let $I=\ker(F\to R)$ for $t_a\mapsto e_{|a|}$. These are formal operators before imposing relations, not commuting adjacency matrices.

Mark one outward child per star at every vertex. Write $\mathcal B_j$ for the retained vertices of depth $j$, retaining the root. The filtered integral isomorphism of [IX.99a §3](ix-chow-tree-ref.md) is combinatorial:
\[
 \bigoplus_{j=0}^J\ \bigoplus_{b\in\mathcal B_j} F_{\le J-j}
   \xrightarrow{\ \sim\ } P(\mathrm{Ball}_J),\qquad (f_b)\longmapsto\sum_b f_b(D)[b]_{\rm f}.       \tag{B}
\]
Solving for each marked child by its full star sum minus retained siblings and possibly the grandparent proves surjectivity with the indicated filtration. With $q_* =\sum_a k_a$, depth counts are $n_0=1$, $n_j=q_*(q_*-1)^{j-1}$ for $j\ge1$. Retained counts are $b_0=1$, $b_j=n_j-6n_{j-1}$; the ranks telescope, proving the integral isomorphism. This checks the $6k-7$ term of IX.136 for $j\ge2$. By §1 the centered kernel in these coordinates is the direct sum of the corresponding $I\cap F_{\le J-j}$. The ball's $R$-rank is $\sum_{j\le J}b_j$. Its **integer span** in $A$ is
\[
 \bigoplus_{j<J}\ \bigoplus_{b\in\mathcal B_j} R x_b\quad\oplus\quad
 \bigoplus_{b\in\mathcal B_J}\mathbf Z x_b,                         \tag{C}
\]
since word length one already spans $R$. This distinguishes the two finite-ball ranks.

For a smaller free list of rules, write $1=\sum_i c_i e_i$. Complete the primitive row $(c_i)$ to a unimodular three-row matrix so the other two rows give $x,y$ with $1,x,y$ an integral basis of $R$. Change the six free variables to
\[
 U=1-\sum_i c_i t_i,\quad N_i=t_i-t_{-i}\ (i=1,2,3),\qquad X,Y
\]
where $X,Y$ are the other two linear combinations of the positive letters. This is an invertible affine change preserving the word filtration. Denote the lift of $a+bx+cy\in R$ by $a+bX+cY$, written $\widetilde{\phantom{r}}$ on elements, and let $\bar T$ denote evaluation of a variable in $R$. Use these sixteen polynomials:
\[
 \begin{array}{ll}
 \mathcal L: & U,N_1,N_2,N_3,\\
 \mathcal Q: & S T-\widetilde{\bar S\bar T},\qquad S\in\{X,Y\},\quad T\in\{X,Y,U,N_1,N_2,N_3\}.
 \end{array}                                                         \tag{D}
\]
They are a **free right $F$-basis** of $I$. Every word other than $1,X,Y$ starts with exactly one displayed leading word. Replacing that prefix by its rule and retaining the suffix gives the original word plus terms strictly shorter. The resulting unitriangular abelian basis, together with $1,X,Y$, proves the claim in every filtration degree because those three normal words map to a basis of $R$.

Combining this right basis with (B), a free abelian basis of **all centered integer relations** is
\[
             r(D)[v]_{\rm f},\qquad r\in\mathcal L\cup\mathcal Q,\quad v\in V.                 \tag{E}
\]
On a ball about any chosen root, use exactly the centers of depth $\le J-1$ for $\mathcal L$ and $\le J-2$ for $\mathcal Q$. Indeed a suffix of length at most $J-j-\deg r$ in the copy at $b$ ranges, by (B) again, over the whole vertex group of the smaller ball. This proves both independence and completeness, not just reduction of a single polynomial at one vertex. In particular radius one cannot suffice: all relations supported on any radius-one ball use only its four linear rules, while the quadratic directions in (E) are independent of them globally.

The larger list IX.136 (5)–(6) is also valid. Modulo its evaluations at every vertex the positive operators preserve the relation subgroup: in the products of three positives reduce the leftmost pair then use associativity; in a positive times the unit rule use the unit table. A positive times an orientation rule is exactly (6), and the leftmost pair of positives reduces any further translate of (6) to such rules. A negative on the left can be replaced by its positive on **every** input by linearity. Conversely all these evaluations follow from the $R$-star equations. The extra left translates in (6) address a real issue: merely knowing the orientation relation at every vertex gives its right translates, not all its left translates.

## 4. Raw points: exact radius and sphere index

The raw kernel is the centered kernel intersected with the ordinary augmentation kernel in $P$, since $[v]=x_v+o$ and $\deg o=1$. Put $\epsilon:F\to\mathbf Z$, $t_a\mapsto k_a$, and define nonnegative generators
\[
 d_1\mathbf Z=\sum_{r\in\mathcal L}\epsilon(r)\mathbf Z,\qquad
 d\mathbf Z=\sum_{r\in\mathcal L\cup\mathcal Q}\epsilon(r)\mathbf Z.
\]
Here $d>0$: otherwise $\epsilon$ would factor through a unital $R\to\mathbf Z$, impossible after tensoring with $\mathbf Q$. At each center make an integral unimodular change in the sixteen rules (E), leaving fifteen of degree zero and one $Q_v$ of degree $d$. A **free abelian basis of the raw kernel** consists of these fifteen at every center and $Q_v-Q_w$ for each edge, taken once with any orientation. Indeed the remaining coefficients must have sum zero and on a tree the edge differences freely generate that kernel, by paths and leaf elimination. Every rule has radius at most three. The intersection of the raw ball span with $\mathbf Z o$ is $0$, $d_1\mathbf Z o$, $d\mathbf Z o$ for $J=0,1,\ge2$ respectively, by the ball version of (E).

For the exact obstruction, let $K_2$ be generated by **all** raw relations supported in a radius-two ball about any vertex, and $K_{\rm raw}$ the full raw kernel. Then
\[
 K_{\rm raw}/K_2\ \simeq\ \ker\left((d\mathbf Z/d_1\mathbf Z)^{(V)}
                 \xrightarrow{\ \sum\ }d\mathbf Z/d_1\mathbf Z\right).                     \tag{F}
\]
Assign to a centered relation its degree at each center in the unique expansion (E). For a raw relation in a radius-two ball only its center can have a quadratic contribution; at the other centers all degrees are multiples of $d_1$, so the central degree is too. This defines the map. Any finite residue vector of sum zero lifts to a finite vector in $d\mathbf Z$ of sum zero by adjusting one lift by a multiple of $d_1$; use $Q_v$ to realize it. Conversely, centerwise degree-zero terms are already local. If $d_1>0$, move multiples of $d_1$ between adjacent centers using differences of the same linear combination of linear rules of degree $d_1$; those differences have radius at most two. Paths finish the proof. If $d_1=0$ the remaining centerwise degrees in the kernel are already zero. There are always nonzero degree-zero combinations of the twelve independent quadratics, so the sharp radius is two if $d=d_1$ and three otherwise.

**Common $k$.** Let $s:R\to\mathbf Z$ sum coordinates in the basis $e_i$, $C=s(1)$, $s_{ij}=s(e_i e_j)$. Then
\[
 d_1=|1-kC|,\qquad d=\gcd\bigl(1-kC,\ 1-C s_{ij}\ (1\le i,j\le3)\bigr).                       \tag{G}
\]
Indeed the degrees of IX.136 (5)–(6) give $1-kC$ and $k(k-s_{ij})$, the others zero. Modulo $1-kC$, $k$ is a unit and $k(k-s_{ij})\equiv k^2(1-C s_{ij})$. At least one $1-C s_{ij}$ is nonzero, since otherwise $C=\pm1$ and $Cs$ would be a unital character of $R$. Thus if $C\ne0$, $d$ stays bounded while $d_1$ grows, and raw radius three is necessary for every sufficiently large common $k$. In IX.136 the second row at each test prime is constantly $3$, so $3C\equiv1\pmod p$ and indeed $C\ne0$. This explains precisely why the raw degree proviso is not a local generation statement of radius two.

With $e_3=e_1+1$ from §2 instead, $C=0$ and $d=d_1=1$. The linear rule $(1+D_1-D_3)[v]_{\rm f}$ represents **exactly $o$** on raw points. Subtract the degree times this rule at the center from each of the other fifteen rules, then take adjacent differences of the distinguished rule. This gives the free raw basis entirely in radius two.

**One sphere.** For any basis, at each vertex take one outward orientation per color whose star does not include its parent. The $c_i$ combination of those child sums gives $x_v$, so the exact sphere of radius $J$ spans the whole centered ball integrally, even for unequal degrees. For common $k$ and $J\ge2$, the raw sphere span meets $\mathbf Z o$ in $d_{\rm ev}\mathbf Z o$, with
\[
 d_{\rm ev}=\gcd\bigl(1-k^2 C^2,\ 1-C s_{ij}\ (1\le i,j\le3)\bigr).
\]
Its index in the raw ball span is therefore $d_{\rm ev}/d$.

To prove attainability, take $p_0$ at depth $J-2$. At a child of $p_0$ subtract the two opposite full star sums of the incoming color. Their raw values agree, and just one contains $p_0$, so $[p_0]$ belongs to the raw sphere span. Outward two-step packet sums also give $e_i e_j x_{p_0}+k^2 o$ for every pair (choose the second orientation separately at each child to avoid the parent). Combining with $c_i c_j$ and comparing to $[p_0]$ gives $(1-k^2 C^2)o$ up to sign. Combining with $c_j$ gives $e_i x_{p_0}+k^2 C o$; comparing the product packets with their multiplication-table expansions gives $k^2(1-C s_{ij})o$. The factor $k^2$ is prime to $1-k^2 C^2$.

Conversely, modulo $d_{\rm ev}$ the assignment $e_i\mapsto k^2 C$ is a unital ring character by the two displayed congruences (the unit modulus is trivial). Send a centered generator to $1$ at depths of the same parity as $J$ and to $k C$ at the others, with scalars acting through this character. Both parities satisfy the full star equations because $k^2 C^2\equiv1$. Completeness of the presentation proves that every centered relation supported on the sphere has coefficient sum zero modulo $d_{\rm ev}$. This proves the index assertion. In particular for the basis of §2 even the **raw** exact sphere spans the raw ball integrally for every $J\ge2$.

## 5. An integral Chow lift with a minimum-rank unit

This strengthening uses the particular integral lattice of these surfaces. It does not infer a Chow identity from cohomology alone.

**Detection in the normalized ring.** Let $\mathcal I\subset\mathrm{CH}^2(X^2)$ be generated by point products with the whole surface and by divisor products from opposite factors. As in [IX.99a §1](ix-chow-tree-ref.md), here too
\[
 \ker\bigl(\mathrm{CH}^2(X^2)\longrightarrow\operatorname{End}(A)\bigr)=\mathcal I
 \quad\text{integrally}.                                              \tag{H}
\]
For clarity, if an operator kills $A$, subtract $X\times Z_*o$ and restrict at a generic point over a countable field of definition. Spread, specialize and transfer as in §1. A multiple is supported over points or curves in the first factor. For a component dominating a curve take the strict transform on its normalization times $X$. It is a divisor there; its class splits into factor classes because $\operatorname{Pic}^0 X=0$. Pushing down gives the rational assertion. For saturation, $\mathrm{CH}^2(X^2)$ is torsion-free by the Bloch–Merkurjev–Suslin injection, e.g. [Alexandrou–Schreieder, Theorem 1.1](https://www.iag.uni-hannover.de/fileadmin/iag/homepages/schreieder/publications/Bloch-map.pdf#page=2): $H^3(X^2,\mathbf Q_\ell/\mathbf Z_\ell(2))=0$ by comparison, since simple connectedness, duality and Künneth give torsion-free even cohomology and zero odd cohomology. Subtract the two integral fibre restrictions at $o$ from a class with a multiple in $\mathcal I$. Its multiple is now a divisor tensor. The lattice $N=\mathrm{NS}(X)$ is primitive in $L=H^2(X,\mathbf Z)$, so $N\otimes N$ is primitive in $L\otimes L$. Divide the coefficients there; the residual torsion Chow class vanishes. Conversely all exterior terms kill $A$ by projection formula.

Consequently the order already embeds unitally modulo $\mathcal I$, with transpose acting trivially on this copy. Its identities on degree-zero cycles hold after **every** extension of $\mathbf C$ by base change of (H), without using a torsion theorem over nonclosed fields. For classes normalized to kill $o$ both ways, equality on $A$ and on $L$ implies equality in integral Chow: (H) leaves only a divisor tensor, detected by cohomology. The normalized classes are closed under composition. Write $\Pi_2=\Delta-o\times X-X\times o$ for their unit.

**The lattice constraint.** Set $r=12h=\operatorname{rk}T$, $n=16h+18=\operatorname{rk}N$. By IX.129, $T^\vee=\frac12 T$ and $L$ is unimodular. The inclusion $L\subset T^\vee\oplus N^\vee$ identifies $L/(T\oplus N)$ with the graph of an isomorphism $T^\vee/T\simeq N^\vee/N$: the two projections are onto by primitivity and unimodularity, with zero kernel on this quotient. Thus $N^\vee/N$ is elementary of length $r$, and there are identifications
\[
 T/2T\ \simeq\ T^\vee/T\ \simeq\ N^\vee/N\ \simeq\ \mathfrak r:=\operatorname{rad}(N/2N),
 \qquad [n'/2]\longmapsto n'\bmod 2N
\]
for the last map. Any integral Hodge endomorphism acting as the identity on $T$ preserves $N$ and induces the identity on $\mathfrak r$ by the graph condition. Its rank on $N$ is at least $r$, by reduction modulo two. In particular the unit of any integral middle lift of the prescribed order must have rank at least $2r=24h$ on $L$.

**Attainment.** Choose a free direct summand $W\subset N$ of rank $r$ reducing to $\mathfrak r$, an identification of abelian groups $T\simeq W$ lifting the displayed mod-two identification, and a complement $U_0$. This is integral basis lifting over $\mathbf F_2$; no isometry or $R$-freeness of $T$ is required. Transport the prescribed action of $e$ on $T$ to $W$ and put it zero on $U_0$. Together with $e$ on $T$ these maps preserve $L$: the map on $N$ preserves $N^\vee$ because its reduction preserves $\mathfrak r$, and the two induced discriminant maps agree. This gives additive and multiplicative integral endomorphisms $B_e$ of $L$.

The difference $B_e-G_{e*}|_L$ is an integral tensor in $L\otimes L$ by unimodularity. It lies rationally in $N_{\mathbf Q}^{\otimes2}$, since both maps agree on $T$ and preserve $N$. By primitivity it is in $N^{\otimes2}$. Add that integral divisor tensor to $G_e$, calling the result $\Gamma_e$. It remains normalized, acts as before on $A$, and induces $B_e$ on $L$. The detection statement after (H) proves
\[
 \Gamma_{e+f}=\Gamma_e+\Gamma_f,\qquad
 \Gamma_e\circ\Gamma_f=\Gamma_{ef},\qquad P_*=\Gamma_1=\Gamma_1^2
 \quad\text{in }\mathrm{CH}^2(X^2),
\]
where $P_*$ here denotes the projector class, not a pushforward. Its Betti rank is exactly $24h$. Thus $R$ embeds with unit this projector in its integral Chow corner. More generally act on any $3j\le n-r$ of the complementary basis directions by $j$ regular $R$-modules and set the rest zero. The discriminant condition is unchanged. This realizes every rank $24h+3j$ up to $\operatorname{rk}L=28h+18$; there are no others, since the image of the unit over $\mathbf Q$ is an $E$-space. The unit can be $\Pi_2$ exactly for $3\mid h$, using normalized detection for the equality. The full diagonal is impossible as unit, already by the unital character on $H^0$ it would entail.

**Compatibility with (A).** For the minimum-rank choice one can arrange $H\in U_0$ and $W\subset H^\perp$ simultaneously. Choose a very ample $H$ with odd pairing with a fibre $A_0$: add a section class to a sufficiently high even ample multiple, using the row-column classes of IX.129. Write $(H,N)=d_H\mathbf Z$ with $d_H$ odd, $K_0=N\cap H^\perp$, and $N=K_0\oplus\mathbf Z y_0$ with $(H,y_0)=d_H$. Then $\mathfrak r\subset K_0/2K_0$. Write $H=z+a y_0$, $z\in K_0$. If $a$ is even, $z$ is nonradical modulo two since $H$ is. If $a$ is odd, change $y_0$ by an element of $K_0$ to make $z$ nonradical, possible since $n-1>r$. The primitive generator of the line of $z$ has the same nonradical reduction. Extend it to a basis of $K_0$ including lifts of the prescribed basis of $\mathfrak r$: reduce modulo the primitive generator, lift a basis modulo two by elementary operations, then adjust by the generator. Those $r$ lifts span $W$ and all remaining basis vectors together with $y_0$ span the desired $U_0$.

Both $B_e$ and its adjoint now kill $H$. Since $\operatorname{Pic}^0 X=0$, this holds on divisors in Chow as well. Use $\Gamma_{e_i}$ in place of $G_{e_i}$ in (A). The point projectors and $H\boxtimes H$ annihilate the normalized $\Gamma_{e_i}$ in both composition orders and commute with each other. The three **positive** smooth classes therefore commute in integral Chow, as do their three transposes among themselves. This construction does not assert symmetry or commutation across the two sets: $T\simeq W$ was not an isometry.

Separately, if exact symmetry of each smooth class is desired instead, $G_e-{}^tG_e$ is an integral skew divisor tensor by (H) and normalization. In a divisor basis it equals $D-{}^tD$ with $D$ integral by taking its strict upper triangle. Replace $G_e$ by $G_e-D$ in (A). For equal bidegrees the resulting classes equal their transposes in integral Chow, though their supporting surfaces remain distinct. This last variant does not claim the multiplicative lift simultaneously. None of the arguments requires the vanishing of an arbitrary homologically trivial correspondence.
