# IX.44c · Higher-point linear rigidity in rank seven

An [independent check](../reviews/ix-orth-higher-ref.md) also proves the signature obstruction by real linear algebra.
**None of the three shapes has the requested signatures.** This is a real obstruction, before the degree-two discriminant or any local lattice tests. More precisely, in the SO normalization with product one:

| shape | result for absolutely irreducible systems |
|---|---|
| A: `01,02,03,3` | There are six nonrational cubic spectral rows with two definite places. All exist, but the third place has Hodge multiplicities **(2,3,2)** and unordered signature **{3,4}**. |
| B: `03,03,2,3` | No definite place, even without the cubic restriction. |
| C: `03,03,3,3,3` | No definite place, even without the cubic restriction. |

The six systems in A preserve lattices over their cubic fields, but not even a rational form of signature (2,19) on restriction of scalars, including after finite cover. There is also one all-rational compact row in A, necessarily compact at every embedding. No assertion about merely orthogonal rigidity or about nonrigid systems is used. In particular, there is **no** pairwise bound on largest multiplicities in this proof.

## 1. A definite-place test that includes resonances

Write `e(x)=exp(2πix)` and `H=1/2`. A shape `0j` has one inverse pair of exponents `±a` of multiplicity `j` each, `0<a<H`, with the remaining `7−2j` exponents zero. Shape `j` has `2j` copies of `H`, the others zero. Finite order ensures semisimplicity.

Treat all `r` punctures as finite and start with identity monodromy at infinity. At rank `n` choose exponents `d_i` of multiplicities `m_i`, twist at the finite points by `−d_i` and put `l={Σ d_i}`. The new infinity exponent is `l`. When `l≠0` convolve by the Kummer character `e(l)`. For a semisimple input the output rank is

\[
 N=\sum_i(n-m_i)-n.
\]

Infinity now has exponent `−l`. At each finite point an unselected twisted exponent `0<x<1` goes to `{x+l}`; if `x+l=1`, it gives a **size-two Jordan block at 1**, not a semisimple zero exponent. Fill the remaining dimension locally with size-one blocks at 1. We can restore trivial infinity by twisting at the last finite point by `−l`. At a step with `l=0`, irreducibility in rank `n>1` requires `Σ(n−m_i)≥2n`: the twisted system on the punctured sphere has no global invariants or dual invariants, and the Euler characteristic of its ordinary direct image under the open immersion is `2n−Σ(n−m_i)`.

For the test suppose the input is unitary, as at a definite embedding. Give it Hodge grade zero, unchanged by unitary twists. With all residues in `[0,1)`, let

\[
 S=\sum_{\text{finite }x\ne 0}(1-x)+n(1-l),
\]

including multiplicities. The ordinary Deligne degree is `−S`. The output Hodge numbers are exactly

\[
 h'_0=S-n,\qquad h'_1=n+N-S. \tag{1}
\]

Every `x+l<1` contributes to grade zero of the indicated nontrivial local eigenspace, and every `x+l>1` to grade one. Thus, **at each point separately**, the counts cannot exceed these respective dimensions. If the output is supported in just one grade it is itself unitary, so equality `x+l=1` is impossible by the Jordan rule. These arguments do not assume local semisimplicity of a resonant output.

Here and below the sources are Dettweiler–Sabbah, [Prop. 1.2.8](https://arxiv.org/html/1209.4185v3#S1.SS2.E8) (irreducibility and inversion), [Prop. 1.3.11](https://arxiv.org/html/1209.4185v3#S1.SS3.E11), [Cor. 1.4.1 and (1.4.2)](https://arxiv.org/html/1209.4185v3#S1.SS4) (rank and local data), [Rem. 1.1.9](https://arxiv.org/html/1209.4185v3#S1.SS1.E9) (conversion of vanishing to nearby cycles), [(2.3.5*)](https://arxiv.org/html/1209.4185v3#S2.SS3.Ex22), [Prop. 3.1.1 and Thm. 3.1.2](https://arxiv.org/html/1209.4185v3#S3.SS1) (polarizable complex variations and their Hodge data). The [published erratum, p. 427](https://ems.press/content/serial-article-files/41321) explicitly leaves Thm. 3.1.2 unchanged. The convention `e(x)` means residue `{−x}`. We use regular singular middle extensions of nonconstant irreducible local systems, unitary twisting characters, and convolution parameter equal to the nonidentity scalar monodromy at infinity. All convolutions used have positive output rank, so a punctual output is not at issue. For the inverse construction below, even the rank-one input after twisting is nontrivial at three finite points.

## 2. Shapes B and C

**B.** Label the pair angles `a≥b`, interchanging the two classes by a braid if needed. Select `(a,b,H,H)`. Then `l=a+b`, `N=5`. The first two points contribute `7a,7b` to `S` (for example `1−2a` three times and `1−a` once as nonzero twisted exponents). The involutions contribute `3H,H`. Thus `S=9`, and (1) gives `(2,3)`. If `a>b`, then `1−2a+l=1−a+b<1` three times, exceeding grade zero. If `a=b`, these three resonances would require three size-two blocks in rank five. Both cases are impossible.

**C.** Select `(a,b,H,H,H)`. Now `N=4`, `l={a+b+H}`. At `a+b=H` the rank sum `11<14` rules out irreducibility. Otherwise

\[
 S=7(a+b)+3H+7(1-l)=\begin{cases}5&a+b<H,\\12&a+b>H.\end{cases}
\]

The first case makes `h'_0` negative, the second `h'_1` negative. This excludes C.

## 3. Shape A: a strict order at every definite place

Use pair angles `(a,b,c)` in shape order, and set `u=H−c`. Select `(0,0,c,H)`, so `l=1−u`, `N=4`, and

\[
 S=1+2+7c+H+7u=7.
\]

Thus the output is unitary with `(h'_0,h'_1)=(0,4)`. Every nonzero finite twisted exponent must be **strictly** greater than `u`; in particular `a>u` and `b>u`. Equality is excluded even when there is room for the Jordan block: a unitary output cannot have it. After the last-point correction by `−l` the four local exponent rows are, modulo one, with superscripts indicating multiplicity,

\[
 (0^2,a-u,-a-u),\quad ((b-u)^2,(-b-u)^2),\quad (u^3,H),\quad (u^3,H). \tag{2}
\]

Shift the unique Hodge grade to zero. Select `(0,b−u,u,u)` in (2). Then `l=b+u`, `N=2`. The nonzero twisted exponents are `(a−u,1−a−u)`, `(1−2b)^2`, `c`, `c`. This time

\[
 S=(1+2u)+4b+2(1-c)+4(1-b-u)=6.
\]

The output has `(2,0)`, hence every nonzero twisted exponent satisfies `x+l<1` strictly. In particular `1−a−u+b+u<1`. The necessary order is therefore

\[
 \boxed{\quad 0<u<b<a<H.\quad} \tag{3}
\]

This includes the exclusion of the resonant walls `a=u`, `b=u`, `a=b` without trying to apply semisimple inverse formulas through a Jordan block.

## 4. Cubic possibilities for the two compact places

The trace of the single moving pair of order `m` is in `E`: subtract the fixed contribution from the matrix trace and divide by its multiplicity. Its degree is `φ(m)/2`, hence 1 or 3, giving exactly `m=3,4,6` or `7,9,14,18`. If any trace is nonrational, `E=Q(ζ_d)^+` with `d=7` or `9`; the other nonrational angles must use the same field (the fields of conductors 7 and 9 are distinct). The possible values of `u` are in the same list as the angles themselves, since complementing an angle by `H` negates the pair trace.

For a short explicit enumeration, use the three fixed values `1/6,1/4,1/3` and one of the cycles below **together with its termwise complement** `H−x`:

| `d` | cyclic list under the chosen field generator |
|---|---|
| 7 | `1/7, 2/7, 3/7` |
| 9 | `1/9, 2/9, 4/9` |

The generator is exponent doubling on the odd-order roots. Take the displayed embedding as the prospective noncompact one. Associate to each possible angle the pair of its next two entries in its cycle (fixed values give a diagonal pair). Comparing these nine pairs in both coordinates, the only possible middle value in a strict three-term chain is `b=1/4`: every other pair has either no strictly smaller or no strictly larger pair. The pairs strictly below and above `1/4` are indexed as follows by their values at the displayed embedding:

| `d` | possible `u` | possible `a` |
|---|---|---|
| 7 | `1/6, 5/14` | `1/3, 1/7` |
| 9 | `1/6, 4/9` | `1/3, 1/18` |

Equivalently, writing `v=1/7` or `1/18` respectively, the three nonrational rows for each field have `b=1/4` and

\[
 \mathrm{I}:(a,c)=(1/3,v),\qquad
 \mathrm{II}:(a,c)=(v,1/3),\qquad
 \mathrm{III}:(a,c)=(v,v). \tag{4}
\]

If all angles are rational-trace, (3) forces `(a,b,c)=(1/3,1/4,1/3)`. Equal local conjugacy classes determine at most one absolutely irreducible system here. Indeed the sums of GL centralizer dimensions are `27+17+19+37=100`, `19+19+25+37=100`, `19+19+3·37=149`, respectively. For two irreducibles with matching classes, the Euler characteristic of `j_* Hom` on the sphere is consequently `(2−r)·49+Σz_i=2`; if inequivalent, both `H⁰` and `H²` vanish by Schur and compact-support duality, impossible. In particular all-rational spectra cannot give a different signature at the third embedding: conjugates are isomorphic, and their invariant Hermitian forms are unique up to real scalar.

## 5. The rank-one construction and active Hodge calculation

For all rows (4), including at their conjugate places, `a,b,u` are pairwise distinct. Continue using (2) at every place, interpreting exponents modulo one, **not** assuming the inequalities (3) at the active place. The entire descending chain, with correction `−l` at the last finite point each time, is

| input rank | selected `d` | `l` | output rank |
|---|---|---|---|
| 7 | `(0,0,c,H)` | `1−u` | 4 |
| 4 | `(0,b−u,u,u)` | `b+u` | 2 |
| 2 | `(b−a,u−b,0,c)` | `H−a` | 1 |

The rank-two rows are `(a+b,b−a)`, `((u−b)^2)`, `(0,H+b)`, `(c,−b−u)`. The rank-one character is

\[
 (H+a,\ 0,\ b-a,\ H-b). \tag{5}
\]

Indeed at each step remove the selected copies, send every other exponent `y` to `y−d_i+l`, fill with `m_i+N−n` zeroes and apply the last-point correction. No unselected exponent maps to zero before correction: at step one this uses `a,b≠u`, at step two `a≠b` and `b≠u`, and at step three the three images are `H+a,b−a,−a−b`. In particular these are honest nonresonant steps. Conversely start at (5), undo each last-point correction, convolve by `e(k)` with `k=1−l`, and twist at the finite points by `d_i`. Before the three convolutions in this direction the total numbers of nonzero finite exponents are `3,6,11`, yielding ranks `2,4,7`. The scalar at infinity is `e(k)` as required. The local rules recover the prescribed semisimple classes and inversion preserves irreducibility. This constructs the systems on any sphere with the specified distinct points.

Here are details of the grade computation to distinguish signature from mere irreducibility. Start (5) in grade zero with parabolic degree zero. At an inverse step, after undoing the last-point correction, subtract all residues in each grade (including infinity, residue `l`) from its parabolic degree to get `δ_p`. Write `f_p` for the number of nonzero finite exponents in grade `p` and `g_p` for the number with `x+k>1`. Use

\[
 h'_p=\delta_{p-1}-\delta_p-h_p+f_{p-1},\qquad
 \delta'_p=\delta_p+h_p-g_{p-1}.
\]

Move each nonzero exponent to `{x+k}`, raising its grade by one exactly for a carry. Fill each local row to the new grade dimensions by zero exponents. Add back all residues including the new infinity residue `k` to obtain parabolic degrees, unchanged by the final twist. These are Thm. 3.1.2 cited above with `μ_1=0` on the semisimple inputs; invariance of parabolic degrees under unitary line twists follows from [Prop. 2.3.2 and (2.2.13)](https://arxiv.org/html/1209.4185v3#S2.SS3).

In the table each entry is `(δ ; f ; g) → h′`. A string of digits lists grade dimensions or counts, not an integer; zero end grades are suppressed in the output and the lowest occupied grade renumbered zero for the next input. The same table works for both values of `v`.

| place/row | `1→2` | `2→4` | `4→7` |
|---|---|---|---|
| either definite | `(−1 ; 3 ; 3) → 2` | `(−2 ; 6 ; 6) → 4` | `(−11 ; 11 total ; 0) → 7` |
| I | `(−1 ; 3 ; 3) → 2` | `(−4 ; 6 ; 3) → 22` | `(−4,−4 ; 56 ; 12) → 232` |
| II | `(−2 ; 3 ; 2) → 11` | `(−2,−1 ; 42 ; 31) → 121` | `(−3,−5,−2 ; 362 ; 010) → 232` |
| III | `(−2 ; 3 ; 2) → 11` | `(−3,−2 ; 42 ; 20) → 22` | `(−4,−4 ; 56 ; 12) → 232` |

For example at the first inverse step the finite nonzero exponents are `H+a,{b−a},1−a−b`, with infinity `H+a`. Their total residue is 1 if `a>b`, 2 otherwise. The first and last finite exponents carry, the middle one carries exactly if `a>b`. The compact line of the table also works for the all-rational row, which satisfies (3).

By [Dettweiler–Sabbah §2.1](https://arxiv.org/html/1209.4185v3#S2.SS1), the flat polarizing Hermitian form has opposite signs on successive grades. Hence `232` means signature `{4,3}`, **not** `{2,5}`. Absolute irreducibility makes this unordered signature compulsory for any invariant real symmetric form by Hermitian extension and Schur. The Hodge profile itself is unique up to shift by [ibid., Prop. 2.4.2](https://arxiv.org/html/1209.4185v3#S2.SS4.E2). Thus neither the prescribed signature nor the K3 profile `151` is possible.

## 6. Field, lattices and the persistent real obstruction

For clarity, the six near misses just constructed are actual orthogonal systems over `E`, not just formally possible spectra. The inverse construction gives matrices over a cyclotomic field `K` containing the characters, preserving a full `O_K`-lattice: use [Dettweiler–Reiter, §2.1, Def. 2.1 and Thm. 4.4](https://arxiv.org/pdf/math/0305311#page=6) for the tuple quotient and [its cohomological identification](https://arxiv.org/pdf/math/0305311#page=15), equivalently [Dettweiler–Sabbah, Prop. 1.2.9](https://arxiv.org/html/1209.4185v3#S1.SS2.E9) on the regular singular middle extensions. Indeed the convolution block matrices act on the direct sum of copies of the old lattice: their changed block row consists of `λ(A_j−1)` for `j<i`, `λ A_i` on the diagonal and `A_j−1` for `j>i`, with `λ` a root of unity. Their inverses preserve it as well. Take its image in the quotient by the indicated kernel spaces. All twists are by units.

The local polynomials are in `E`, so rigidity identifies each `Gal(K/E)` conjugate with the original representation. There is a simple `+1` eigenline at the last puncture. Choose a nonzero `K`-vector there; normalize every intertwiner from a conjugate to send the conjugate vector to this vector. Intertwiners exist over `K` by linear algebra, and uniqueness by Schur gives the descent cocycle. Equivalently, choose a basis of seven monodromy translates of that vector by irreducibility: the normalized intertwiners match these bases, so all matrices in the basis are over `E`. Intersecting the invariant `O_K`-lattice with this `E`-space gives an invariant full `O_E`-lattice. The contragredient has the same local classes and hence is isomorphic; the invariant bilinear form is defined over `E` by the linear equations and is symmetric by odd dimension. The determinant is one at every generator. The same argument over `Q` for the rational compact row gives finite image, since a positive definite integral lattice has finite isometry group.

For the nonrational rows the active group is infinite: otherwise averaging would give a definite Hermitian form there. It remains absolutely irreducible on any finite-index subgroup. In fact on a finite-index normal core a simple submodule and its translates span, so restriction is semisimple and the isotypic pieces are transitively permuted. In prime rank seven a reducible restriction would be scalar, or a sum of seven distinct characters. The scalar case is finite by orthogonality; in the other case inverse pairing fixes at least one character by oddness, hence all by transitivity, again giving finite image. Both contradict infinitude.

It follows that even on such a subgroup the active real summand cannot pair with the compact summands under an invariant form: a nonzero map to their dual would embed it into a unitary representation. Thus any nondegenerate invariant real form on the restricted 21-space is nondegenerate on the active seven-space, with at least **three** positive directions there, whichever sign is chosen. This excludes every rational degree-two primitive form, and a fortiori a stable even lattice of signature `(2,19)` and discriminant two, without any finite-prime analysis.
