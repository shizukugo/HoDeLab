# Independent check of the Braun–Valandro sextic flux

**Verdict: the discrepancy is real for the published labels, but it is not a rank discrepancy.** Keeping the 22 positive summands of (5.11) fixed and using the primitive sign in (5.15), I get:

| subtracted plane, encoded as ℓ then σ | intersection with the sum A | (A − plane)² | half the primitive square | normalized determinant mod 1009 |
|---|---:|---:|---:|---:|
| `253021435` (printed in (5.16)) | 10 | 463 | 779/4 | 429 |
| `304021534` (replacement) | 11 | 461 | 775/4 | 905 |

Both matrices have rank 426. The replacement is the unique new plane maximizing intersection with **this** A. It is a mathematical repair; the data do not establish what the authors intended or which input they computed with. No general optimization or Hodge-conjecture conclusion follows.

## Sources and transcription

I checked Braun–Valandro, [JHEP 01 (2021) 207, journal p. 23, PDF sheet 24](<https://link.springer.com/content/pdf/10.1007/JHEP01(2021)207.pdf#page=24>), [arXiv:2009.11873v1, p. 24, PDF sheet 25](https://arxiv.org/pdf/2009.11873v1#page=25), and the [corresponding TeX-rendered §5.4](https://arxiv.org/html/2009.11873v1#S5.SS4). They agree on the digits. **Rank 426 is in the sentence between (5.16) and (5.17); (5.17) is the numerical charge 775/4.** The transcription from (5.11), in reading order and retaining leading zeros, agrees with `research/experiments/vii-orbit.mjs`:

```text
000012345 000021534 001031245
001051324 010041235 101012534
102031425 111021435 114041325
122051234 205012435 214031524
222021435 231041325 323012435
325041325 332051423 343021534
355031245 434041235 533041523
554021534
```

Three convention issues matter:

* [Equation (3.5)](https://arxiv.org/html/2009.11873v1#S3.E5) defines $x_{s_{2j}}=r_j x_{s_{2j+1}}$, $r_j=z^{2\ell_j+1}$, $z=e^{\pi i/6}$, where $s_i=\sigma(i)$ for $0\le i\le5$. The text immediately after (5.11) says $[\ell_i,\sigma_i]$. The **left-hand side** of (5.16) reverses these symbol names; on its right the triple can only be ℓ and the six-tuple σ under (3.5). All six-tuples use canonical pairs: the smaller index comes first in each pair, and the first indices increase. The one-line reading gives 231 disjoint pairs as required. Reading every permutation inversely instead gives 63 *nonempty* pairs among the 22; reading the lists as single cycles gives 54. Neither rescues the stated construction. Permuting whole pairs with their phases, reversing a pair with inversion of its root, or globally conjugating the roots cannot change the intersection numbers.
* With $C=A-P$ and $P$ an unsigned plane, $C\cdot h^2=21$, $h^4=6$. Thus $G=C+nh^2$ in (5.13) requires $n=-7/2$. If $n=m/2$ literally, $m=-7$, not $+7$ as in (5.14) and the following prose. Equation (5.15) itself unambiguously uses $G=C-\frac72h^2$; that is the expression audited. As $c_2(X)=15h^2$, $G+c_2(X)/2=C+4h^2$ is integral.
* [BV (4.35)](https://arxiv.org/html/2009.11873v1#S4.E35) uses different indexing conventions for the phase exponent and the pair test, and the prose after (4.39) applies the latter with the wrong starting index. Use $b_{s_{2j}}+b_{s_{2j+1}}=4$ for $j=0,1,2$, equivalently their shifted pair test with $e=1,2,3$. This is exactly [Movasati–Villaflor Loyola, v1, Theorem 3, (14)](https://arxiv.org/html/1705.00084v1#Thmtheo3), with $n=4,d=6$; the theorem gives positive overall sign $(-1)^2$ times $\operatorname{sgn}(s)$. It also follows from [Villaflor Loyola, v4, Theorem 2](https://arxiv.org/html/1812.03964v4#Thmthm2) with the interlaced $(f_1,g_1,\ldots,f_3,g_3)$ Jacobian.

## Independent point count, without the script's alternating-cycle scoring algorithm

I counted actual projective points over $\mathbf F_{13}$ using $z\mapsto2$. This is an **exact** dimension test here, not an assumption of generic good reduction. Every simultaneous system for two such planes consists of equations $x_i=z^a x_j$. In each connected component, propagation along a spanning tree expresses all coordinates in terms of one; every remaining edge either imposes no condition or kills that parameter. The distinction tests only whether a power of $z$ is 1. The order of 2 modulo 13 is exactly 12 ($2^6=-1$, $2^4\ne1$), so the test does not change under this reduction.

For each label I enumerated $(a,b,c)=(1,u,v),(0,1,v),(0,0,1)$ with the free entries ranging over $\mathbf F_{13}$. Place these three coordinates at $s_0,s_2,s_4$, and place their multiples by $2^{11-2\ell_j}$ at the respective mates. Canonical pair order makes the first nonzero coordinate 1 automatically. In particular the printed and replacement planes have the respective point lists

$$E=(a,b,11a,c,2b,6c),\qquad F=(a,b,6a,c,8c,7b).$$

Each plane gives 183 distinct points. The union of the 22 lists has **4,026 = 22 × 183** points, so each input point has a unique owner and every pair of input planes is disjoint. Counting matches by owner gives the following one-based indices; each listed owner contributes exactly one point, every other owner zero:

* E: **1, 5, 6, 7, 9, 13, 14, 15, 20, 21**.
* F: **2, 4, 5, 7, 9, 10, 13, 16, 18, 21, 22**.

The match counts $0,1,14,183$ mean empty, point, line, or equal plane. The corresponding intersection products $0,1,-4,21$ agree with [BV (3.13)–(3.14)](https://arxiv.org/html/2009.11873v1#S3.E14): a point is transverse; the clean line intersection has excess degree $0-3-3+2=-4$; the self-intersection is $[t^2](1+t)^3/(1+6t)=21$. Thus for either plane $P$ with $u=A\cdot P$,

$$C^2=23\cdot21-2u,\qquad \tfrac12G^2=\tfrac12(C^2-21^2/6)=\frac{819-4u}{4}.$$

The discrepancy is exactly one charge unit. Both values exceed (5.18), $435/4$. For either example $(2G)\cdot P_i$ attains both $35$ and $33$ on the original summands, so $2G$ is indivisible as well as Lefschetz-primitive.

I also enumerated permutations of six symbols filtered by the canonical-pair inequalities above (15 survive), combined each with all $6^3$ triples, and excluded the 22 input labels. For each of the 3,218 remaining point lists, count the hits per owner and sum the corresponding intersection products. The independently obtained histogram is:

```text
u       -4 -3 -2  -1   0   1   2   3   4   5   6   7   8  9 10 11
number   1 16 77 160 279 271 270 331 472 527 428 245 103 31  6  1
```

The unique maximizer is $F=P((3,0,4),(0,2,1,5,3,4))$. The qualification “new plane” is essential: any original summand itself has score 21, but subtracting it leaves at most $21\cdot19=399$ rank. The printed E is one of six score-10 choices, not the score-11 choice.

## Independent matrix certificate by restriction and a small Schur complement

I did not run the original eliminations. I used the separately transcribed labels above, the prime 1009, and $z=160$ modulo 1009, which satisfies $z^4-z^2+1=0$. Write $p_b=2\cdot6^3(2\pi i)^{-2}\int_P\omega_b$ and use the normalization of `vii-orbit.md`, not the unscaled physical Hessian. For a plane $P$ the period is zero unless all three pair sums are 4; otherwise it is $\operatorname{sgn}(s)\prod r_j^{b_{s_{2j}}+1}$. This gives a factorization of the degree-six form, without constructing its entries by lookups of $p_{a+c}$:

* Let $R_P$ be the $19\times426$ restriction matrix substituting $x_{s_{2j}}=r_j t_j$, $x_{s_{2j+1}}=t_j$ in degree 6, modulo $(t_0^5,t_1^5,t_2^5)$. Both bases are in increasing lexicographic exponent order, exponents capped at 4. Each column has at most one entry, namely $\prod r_j^{a_{s_{2j}}}$ at the triple of pair sums if admissible. All 19 rows occur by using only the odd-position variables.
* Put $D_P=\lambda_P J$, $\lambda_P=\operatorname{sgn}(s)\prod r_j$, where $J$ complements triples in $(4,4,4)$, a reversal with nine transpositions. For canonical pairs I computed the sign as $(-1)^{\#\text{ crossing chords}}$. The matrix for $P$ is $R_P^tD_PR_P$ by coefficient extraction at $t_0^4t_1^4t_2^4$; $\det D_P=-\lambda_P^{19}$. Stack the 22 restrictions to form $R_A$ and take $D_A$ block diagonal. The $h^2$ correction contributes zero.
* Append the last eight coordinate rows of the $426\times426$ identity to $R_A$ to obtain $B$. Row reduction of $[R_A^t\mid R_E^t\mid R_F^t]$ on the first 418 columns, taking the first available nonzero pivot, left the last eight original row indices as the complement in order. I obtained $\det B=644$, $(\det B)^2=37$, $\det D_A=634$. Thus $R_A$ is surjective modulo 1009, the form for $A$ has rank 418, and this is also its characteristic-zero rank by the 418 upper bound.
* Write $R_P B^{-1}=[X\ Y]$ with 418 and 8 columns. The two transformed right-hand blocks in the preceding reduction are the transposes of these matrices. For the **subtraction** $A-P$ form the $27\times27$ matrix

$$S_P=\begin{pmatrix}0_{8\times8}&Y^t\\Y&D_P^{-1}-X D_A^{-1}X^t\end{pmatrix}.$$

Taking Schur complements in $\begin{pmatrix}D_A&0&X^t\\0&0&Y^t\\X&Y&D_P^{-1}\end{pmatrix}$ first at the lower-right block, or instead at the upper-left block, gives

$$\det G_{\mathrm{norm},A-P}=(\det B)^2\det D_A\det D_P\det S_P.$$

For E and F, respectively, I obtained $\det D_P=700,700$ and $\det S_P=583,195$. The common prefactor is 134, so the two determinants are **429** and **905** modulo 1009. These are reductions of determinants over $\mathbf Z[z]$; nonvanishing in this residue field suffices in characteristic zero. No use of the general experimental equality (5.10) is needed.

## Cross-checks and code review

The independent moment test also works for **both** vectors. At $b_*=(2,\ldots,2)$ a plane contributes $\lambda_P^3$; at $b_*+e_i-e_j$ for $i\ne j$ it contributes that value times $r$ or $r^{-1}$ on a paired edge in the respective orientation, and zero off its matching. Summing with signs gives central period 611 in both cases. The row sums of the sixth powers, including diagonal, and the raw edge periods in order $01,02,03,05,14$ are:

```text
E   526 922 736 708  469 1005       637 374 635 1008 749
F   526 635 736 562 1004  924       637 375 635 1008 374
```

For a rational line a finite-order rational scalar is $\pm1$, and the residue action of monomial automorphisms permutes indices with sixth-root factors. Hence the sixth-power row sums must be preserved. Within each row of this display the six sums are distinct, ruling out a permutation. Comparison with the center on the indicated spanning tree forces all diagonal entries equal. Thus both rational lines have trivial projective stabilizer in the Fermat projective automorphism group.

I reviewed part II of `research/experiments/vii-orbit.mjs`. Its traversal handles shared pairs as two-edge components; negative multiples of 12 also satisfy its zero test. The generating recursion uses one canonical matching exactly once, so literal label exclusions work. The base-nine encoding has no carries for pairwise addition of capped exponents, missing keys give precisely the forbidden terms, and the signed row swaps and pivot products are correct. The elimination need not overwrite old pivot columns since no later pivot reads them. Number arithmetic stays in the exact integer range. The dual pairing used there can be checked even without an external normalization: orient both matchings from black to white on each alternating component, reversing roots as needed. Reversing an edge negates both the permutation sign and the phase, leaving the period invariant. For $c$ components the product of permutation signs is $(-1)^{3-c}$, from the relative permutation of the three white mates. The complementary exponents in the second period supply another $(-1)^3$. On each component the black exponent plus 1 ranges from 1 to 5 and the remaining sum is $\sum_{a=1}^5 h^a$ with $h$ the product of the first roots divided by the second, a sixth root. This is 5 when consistent and $-1$ otherwise. With $k$ consistent components the whole sum is $(-5)^k=1-6(P\cdot Q)$. Consequently $\sum_b p_b(A)p_{\mathbf4-b}(P)=22-6u$, giving $-38,-44$ for E,F. This agrees with inversion of [Braun–Fortin–Lopez Garcia–Villaflor Loyola (2.6)–(2.7)](https://arxiv.org/html/2401.00470v2#S2.E6).

**Recommended attribution:** cite the sentence following (5.16) for the published full-rank assertion. State the literal-label calculation and the replacement separately, with sign and ordering conventions explicit. Do not attribute the replacement, an admission of error, or any proposed mechanism for the mismatch to the authors.

