# M81 · Reconstructing a signed sum when the single-pair criterion fails

Let $X=V(F)\subset\mathbf P^5$ be smooth over $\mathbf C$, $d=\deg F\ge6$, $c=d-2$, $s=3c$. Use the nonzero primitive rational Hodge vector $a$, actual middle functional $\lambda$ and annihilator $I$ of [M76](VI_FIRST_CYLINDER.md). This time there is **no** compressedness hypothesis, no prescribed minimal degree of $I$, and no assumption that the whole low ideal is a complete intersection.

## 1. Intrinsic criterion

Test for a four-space $A_1$ of base linear forms $x$ (write $A=\operatorname{Sym} A_1$) and a homogeneous ideal $K\subset I$ such that:

* $(x)^{2c+1}\subset I$, and the line $x=0$ misses $V(K)$;
* $K$ has the resolution [M80 (1)](../proofs/vi-conductor.md), with **all** first relations of total degree $d$;
* $F\bmod K$ belongs to $A$. Write its unique representative as $G(x)$, put $H=F-G$, and apply the linear adjugate test M80 (2) to $H$.

Then $a$ is a signed rational sum of explicit relative plane curves over divisor classes on the smooth surface $\Sigma=V(G)$. In particular this recovers algebraic representatives on one input, without assuming existence of a representing surface, smoothness of a Hodge locus, or second-jet integrability. If $K$ is radical it suffices in the last test to have $\nabla H\subset K$. In general the minors can be checked directly. The criterion does not assert that such a $K$ exists for every input.

These are finite tests from exact data, not an instruction to iterate cycle degrees. In M80, $m\le d$ since $\sum(d-h_i)=d$. For each finite degree list parameterize the four-space on Grassmannian charts and an $m\times(m-1)$ polynomial matrix with row degrees $d-h_i$. Its maximal minors form a perfect ideal of height two if they have no common zero on the vertex: they have height at least two by the projective dimension bound and at most two by the determinantal bound; Hilbert–Burch gives the resolution. Positive entry degrees make it minimal. This is an open condition, testable by the rank of the binary multiples in sufficiently high degree, or projective elimination. Test containment of the minors and $(x)^{2c+1}$ in $I$ on finite spanning sets. Solve $F=G+p^t b$ and the adjugate membership equations using auxiliary coefficient variables of the indicated homogeneous degrees. All conditions are constructible and elimination over the exact coefficient field decides existence over $\mathbf C$; this includes a negative answer for this format. No effectiveness for recognizing zero among approximate periods is claimed.

## 2. The recovered geometry

Equation (1) of M80 makes $S/K$ Cohen–Macaulay of dimension four. The four base forms are parameters by the vertex hypothesis, hence a regular sequence. The quotient is finite graded free over $A$ (lift a homogeneous basis and compare Hilbert series); $A$ injects, explaining the uniqueness in the test. Its basis polynomial is
$$ \frac{1-\sum t^{h_i}+(m-1)t^d}{(1-t)^2}. $$
Its top degree is $c$ with multiplicity $m-1$ since each $h_i<d$. The degree-$d$ polynomial $H$ is nonzero as $F$ is not a cone. If it had a repeated factor, that positive-degree factor would vanish at some point of the vertex line, giving a singular point of $F$ there. Thus $H$ is reduced and M80 applies. Write $H=\prod L_i$ and $D_i=H/L_i$, $k_i=\deg L_i$. Then $K=(D_1,\ldots,D_m)$. The vertex restrictions of the $L_i$ are nonzero and pairwise coprime, since any common vertex root would be singular on $X$. The factors need not themselves be irreducible. In particular $G$ is smooth as a surface equation by M75 applied to any pair $L_i,D_i$.

## 3. A simultaneous transfer, not a union of unrelated existence claims

Let $T_i$ be the corresponding binary cylinder, taking the cut $L_i$ on each plane of directions from $\Sigma$. The sum of their cycles is ambient by restriction of the direction incidence. Thus $\sum T_i=0$ on primitive cohomology. For $i\ne j$, the proof of [M75 §1](VI_CYLINDER.md) gives $T_i^t T_j=k_i k_j$ on primitive cohomology: their intersection avoids the vertex, is the graph of the common direction with $L_i=L_j=0$, and has length $k_i k_j$ over the surface, with the regular-sequence multiplicities. The diagonal entries are $-k_i(d-k_i)$. The resulting matrix has only the constant-vector kernel by the weighted variance identity
$$ \sum_{i,j} v_i v_j (k_i k_j-d k_i\delta_{ij})=-\sum_{i<j}k_i k_j(v_i-v_j)^2 $$
for real scalars. Hence the cylinders together give $m-1$ independent copies of the primitive surface structure. All transposes below are projected to primitive cohomology.

For every primitive $(1,1)$ vector on the surface, the period of $T_i b$ kills $K$ and $(x)^{2c+1}$: each $D_j$ for $j\ne i$ is divisible by $L_i$, and M75 applies. Conversely the middle period of the input factors through the $m-1$ top coefficients of $S/K$ by base truncation. It kills $(F_j)$, and $H_j\in K$ by the product formula for $H$. Each top functional therefore kills $(G_i)$, by testing against each lifted basis vector of degree $c$ times complementary base polynomials. There are at most $(m-1)\dim (R_G)_{2c}$ independent such functionals. The simultaneous cylinder image on $(1,1)$ already attains this dimension, proving equality since the middle pairing detects primitive Hodge vectors.

There is a direct rational formula, without choosing complex coefficients of an expansion:
$$ \boxed{a=-\frac1d\sum_{i=1}^m\frac1{k_i} T_i T_i^t a.} $$
Indeed apply the right side to each $T_j$ and use the matrix and the sum relation. Every transpose gives a rational $(1,1)$ vector. The class-dependent finite divisor construction of M75 §3 now supplies a representative of each term. The whole class is supported on the union $X\cap V(G)$; deleting any one factor from the list of supports also suffices by the sum relation, giving a twist at most $d-\max k_i$. Its restriction there is nonzero by primitive Hodge–Riemann. By [NF1](../proofs/iv-normal.md) and the vanishing-cycle argument of [V5.11](../proofs/v-singularity.md), this gives a nonzero rational normal-function singularity in that complete system, not necessarily on a pencil. The supports themselves can vary: on the locally ordered parameter space of the factors the transposes are horizontal. A flat marking satisfying the tests stays in their span, and the resulting divisor classes extend locally after a positive twist as in M75. This does not assert dominance on an unspecified Hodge component.

## 4. Genuine repair of the nonreduced example

Use [M76-R](../counterexamples/vi-nonreduced-cylinder.md), $U=y_1^2+q(x)$, $z=y_2$. Although the binary center $J=(U-z^2,z^4)$ fails, take
$$ K=(U^2,Uz^2,z^4)\subset J. $$
Its three quartics have two degree-six relations with columns $(z^2,-U,0)^t,(0,z^2,-U)^t$; their minors generate the ideal. It misses the vertex and the same base truncation holds. The complementary products of the three $U-\rho z^2$, $\rho^3=-1$, span those three quartics by Vandermonde. Their product is $H=U^3+z^6$. M80 verifies the adjugate test, even though the generic square test fails. Thus M81 gives a signed reconstruction using the same rational Hodge vector for which the recovered low CI could not possibly have been a single-product presentation. This is not merely a second algebraic example where the first criterion would already work.
