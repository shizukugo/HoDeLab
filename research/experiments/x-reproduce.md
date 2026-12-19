# Phase X · Reproduction notes

Exact checks to perform by hand. The inequalities below are not a substitute for the geometric arguments or for independent review.

## 1. Arithmetic and monodromy

Use [the manuscript](../manuscripts/elliptic-prym-monodromy.md), §§3–5, 9–14. For a finite list of marks first identify equal **unordered distinct-label** sums. At a collision draw the matching, not a list including loops $2x_i$. On the labelled cover a node with coordinate difference of order $e$ has smoothing of order $2e$. The logarithm is a sum of same-sign rank-one operators on disjoint vanishing classes; pair with a test vector to get a sum of squares over the reals. For single edges reduce the classes in the even-subset space modulo the full set: edges of a spanning tree generate, and incident edges have nonzero intersection modulo two. This checks the input to Lie generation, not integral surjectivity.

On an invertible Betti chart for $P$ write $y$ for its real coordinates, $g(y)$ for a target lift. For a closed disk of radius $r$ and centre $y_0$, each lattice point with $|k-ny_0|<nr-\sup|g|$ gives a unique transverse solution of $ny-g(y)=k$ when $n>\sup\|Dg\|$. The outer radius is $nr+\sup|g|$. Covering lattice points by unit squares bounds the error by a boundary strip of fixed width, hence $\pi r^2 n^2+O(n)$. Do **not** subtract these two asymptotics for consecutive indices; use the separate intersection estimate in §4. For two distinct coordinates one supported nonzero logarithm excludes a Lie graph; repeat pairwise, then use the simple-ideal decomposition. Multiplicity of a common Prym is not another simple projection.

For $t^3-t^2-3t+1=0$ the discriminant is $9+108+4-27+54=148$. Reduce multiplication by $4+t-t^2$ on $(1,t,t^2)$: columns $(4,1,-1),(1,1,0),(0,1,1)$ give determinant 2. Consequently $N(2/\pi^2)=2$, $N(\pi^4)=16$, $N(2\pi^2)=32$. The latter two norms are not rational cubes. On a Jordan chain of length three at eigenvalue one, $T-1$ has image spanned by the first two vectors, explaining the [IX.150 correction](../proofs/ix-bitangent-return.md).

## 2. Full-space sextic check

Use [X.10](../proofs/x-blind-sextic.md) and [the rank strata](../reviews/x-blind-dimension-ref.md). For binary forms modulo degrees 8 and 10 the even Hilbert series has coefficients $1,3,5,7,8,7,5,3,1$. Two free order variables give $7+18+25+28+24+14+5=121$ in degree six. The moment radical leaves $8+14+20+18+7=67$; rank is 54. The off-block determinant is $-t^2(1+\xi^3)$. For rational weight coordinates $(p,q)=(1,0),(1,2),(1,3)$ list $(p,q,q-p,-p,-q,p-q)$ to get respectively three pairs, two pairs with two singletons, and six distinct values. The second example does **not** drop rank.

For nonzero $X$ compute the initial costs $c_X+4\min(r,3)+dr+1$ at $r=1,\ldots,5$ with $c_X=(7,5,3,1,1)$ before trace refinements. This gives $(14,18,22,22,24)$ and $(16,22,28,30,34)$ for $d=2,4$. Retain the order-nine equation when $D=a$ **before** the positive-weight limit. For the full-rank example of the dimension proof use moments $\phi_2=\phi_7=\tau_3=\tau_{13}=1$ and all others zero in the respective lists. Restrict the quartic to the binary slice there: $4(b^4+2a^3 b-2a^4)$. At $a=1$ a repeated root would satisfy $b^3=-1/2$ and $3b/2=2$, impossible; infinity is not a root.

For $X=Y=0$ the cost starts at $8+14$, not $8+7$. Add 5 or 8, then 54. For the geometric check the Hilbert function of the quadric threefold is $h(j)=\binom{j+4}4-\binom{j+2}4$. Thus $h(6)=140$, $h(2)-1=13$, $h(1)-1=4$; subtract $5+14+1$ and the projective section counts to obtain 81, 86, 96. Only the first meets the proved lower bound. Divisor support on the grouped family uses the moving hyperplane, not an arbitrary deformation with the same first jet.

## 3. Negative controls

* In [X.6](../proofs/x-single-seed.md) include determinant as well as pairing prescriptions before comparing squares. The 27-slot test in [the rotor audit §7](../reviews/x-prime-rotor-ref.md) is a Hodge tensor, not an exhibited cycle.
* In [X.7](../proofs/x-ramified-index.md) record the ideal in a smooth slice and compute the leading Hilbert–Samuel coefficient, not the length of its quotient. For $(x,y)^2$ in two variables the length is 3 while $\operatorname{length}(R/(x,y)^{2k})=k(2k+1)$ gives multiplicity 4.
* In [X.9](../proofs/x-norm-incidence.md) distinguish the geometric permutation on the product of lift coordinates from its Koszul sign on degree-one cohomology. Full symmetry selects $\wedge^n W$ on the all-minus part; rank six kills this row for $n>6$. It does not kill boundary classes. For arbitrary high-dimensional resolutions use the fourfold-centre blowup countertest in §4.
