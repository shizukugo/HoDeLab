# Referee report: cubic rank-seven hypergeometric systems

**Submission:** `research/proofs/ix-hyper-params.md`  
**Verdict:** The two examples, their quadratic forms, the algebraic monodromy calculation, and the selective Betti operation are correct. The finite-exclusion certificate has the right mathematical structure. One qualification to the exhaustion claim is necessary. The construction does not establish the Hodge conjecture.


## 1. Finding: state the finite-order hypothesis in the exhaustion theorem

**Priority:** P2  
**Confidence:** 0.99  
**Location:** `research/proofs/ix-hyper-params.md`, lines 111–115.

The cyclotomic exhaustion requires finite local monodromies, not just simple-spectrum orthogonality and a totally real cubic field of definition. The subsequent nonhypergeometric exclusion explicitly imposes finiteness, but the hypergeometric exhaustion should do so too. Without this qualification there are infinitely many counterexamples, even preserving the Hodge profiles and the rational quadratic-space target.

Here is a concrete construction. Starting with either example, simultaneously transform all roots of \(f,g\) by
\[
T_c(X)=\frac{X+c}{1+cX},\qquad c\in\mathbf Q,\quad |c|<1.
\]
This rational transformation preserves the unit circle, its orientation, inversion, and the points \(1,-1\). It commutes with the three embeddings of \(E\). Thus disjointness, simplicity and the three cyclic-order/Hodge calculations are unchanged. The transformed polynomials are still defined over \(E\), and their joint coefficient field is exactly \(E\), since \(T_{-c}\) recovers the originals.

The invariant form remains in the same \(E\)-similarity class. Indeed, put
\[
D_f=\prod_{\lambda:f(\lambda)=0}(1+c\lambda),
\qquad
D_g=\prod_{\mu:g(\mu)=0}(1+c\mu).
\]
For the transformed monic polynomials the ratio satisfies
\[
\frac{g_c(T_c(X))}{f_c(T_c(X))}
=\frac{D_f}{D_g}\frac{g(X)}{f(X)}.
\]
Consequently the residue weights in the submission transform by
\[
r^c_{T_c(\lambda)}
=\frac{D_f}{D_g}
\frac{1-c^2}{(1+c\lambda)(1+c\lambda^{-1})}r_\lambda.
\]
Upon identifying the two étale \(E\)-algebras, this is precisely the original form pulled back by \((1+cA)^{-1}\), multiplied by the totally positive scalar \((1-c^2)D_f/D_g\). Rescaling restores the original \(E\)-isometry class.

For \(c=1/2\), the root \(i\) in I transforms to
\[
T_{1/2}(i)=\frac45+\frac35i,\qquad
T_{1/2}(i)+T_{1/2}(i)^{-1}=\frac85.
\]
This is not a root of unity, since its inverse-pair trace is not an algebraic integer.

**Repair:** qualify the theorem as exhaustion of absolutely irreducible orthogonal rank-seven hypergeometric triples over a totally real cubic field with finite local monodromies and the specified Hodge profiles. Alternatively assume quasi-unipotent local monodromies, using the compact embedding to obtain semisimplicity. If integrality and unit-circle spectra at every embedding are already required, Kronecker’s theorem also supplies finiteness.

This issue does not invalidate the intended finite-order examples or the finite-order exclusion.

## 2. Parameters and Hodge numbers

The parameter tables are correct.

Write \(t,u,w\) as in the submission. The identities useful for checking the arithmetic are
\[
t+u+w=-1,\quad tuw=1,\quad
t^2=u+2,\quad u^2=w+2,\quad w^2=t+2,
\]
and
\[
tu=-1-u,\qquad uw=-1-w,\qquad wt=-1-t.
\]

The three rows in each example indeed result from exponent multiplication modulo the relevant denominators, with inverse pairs identified. The orders of the local triples are respectively \((84,2,70)\) and \((21,2,28)\). The special monodromy at \(1\) has eigenvalue multiplicities \(6,1\), giving centralizer dimension \(37\). The rigidity sum is \(7+37+7=51\).

I checked the Hodge convention against [Fedorov, Proposition 2.6 and Theorem 1](https://arxiv.org/pdf/1505.01704#page=4). The duality distinction is also explicitly discussed by [Martin, Lemma 3.7](https://www.journalofsingularities.com/volume23/martin.pdf#page=9).

For the three positive-side beta angles, the numbers
\[
\#\{a\in\alpha^+:a<b_j\}-(j-1)
\]
are:

| Example | \(\sigma_1\) | \(\sigma_2\) | \(\sigma_3\) |
|---|---|---|---|
| I | \(0,-1,0\) | \(0,0,0\) | \(0,0,0\) |
| II | \(1,0,0\) | \(0,0,0\) | \(0,0,0\) |

The full arrays are obtained by adjoining zero and the reverse negatives. This gives exactly \((1,5,1)\), \((0,7,0)\), \((0,7,0)\).

The submission correctly avoids invoking the literal reverse-index hypothesis of Fedorov’s real-structure theorem on an ordering beginning with \(0\). On the independently constructed real model, conjugation and grade reversal produce a second CPVHS with the same extreme nonzero grades. Uniqueness up to shift forces the shift to be zero. This works also at the compact embeddings, where the only grade is \(1\).

## 3. Matrix construction and the \(E\)-quadratic forms

Both cubic pairs \(F,G\) are correct. In particular the second example uses
\[
s^3-3s-t=(s-u)(s^2+us+w-1).
\]

For an independent coefficient check, the descending coefficients of the degree-seven polynomials are:

| | \(f\) | \(g\) |
|---|---|---|
| I | \(1,-u,2,-1-u,1+u,-2,u,-1\) | \(1,w,1,0,0,1,w,1\) |
| II | \(1,u,1+w,u-1,1-u,-1-w,-u,-1\) | \(1,-w,2+t,1+t-w,1+t-w,2+t,-w,1\) |

Thus the expansion coefficients can be reproduced without any cyclotomic arithmetic: if the descending polynomial coefficients are \(f_j,g_j\), set
\[
d_k=g_k-f_k-\sum_{j=1}^{k-1}f_jd_{k-j}\qquad(1\leq k\leq6).
\]
This gives the two printed first rows, with \(d_0=2\) specified separately.

The residue argument is sound. In particular \(f\) is antireciprocal and \(g\) reciprocal, and evaluation of \(g/f\) at zero gives \(\sum r_\lambda=2\). The bilinear form is nondegenerate because every weight is nonzero. In an \(A\)-eigenbasis the rank-one difference \(C-I\) pairs every eigenline nontrivially with the cyclic vector \(v\); this proves absolute irreducibility.

### Determinants

The Vandermonde calculation has the correct sign. The intermediate resultant values are
\[
\operatorname{Res}(F_I,G_I)=w(1+t),
\qquad
\operatorname{Res}(F_{II},G_{II})=-t^3.
\]

For I,
\[
F_I(-2)=-2t^2,\qquad G_I(2)=u^2.
\]
Hence
\[
\det U_I=4t^2u^2w^2(1+t)^2=4(1+t)^2.
\]

For II,
\[
F_{II}(-2)=-(u-1)^2,\qquad
G_{II}(2)=2w^2t^2.
\]
Using \(wt(u-1)=w^2\) gives
\[
\det U_{II}=4w^4t^6
=4t^2(1+t)^4
=4(1+3t+t^2)^2.
\]

The signs of \(\det q=-\det U\), together with the Hodge multiplicities, force precisely the claimed real signatures.

### Local classification

Both \(t\) and \(1+t\) are units. Thus the displayed forms and
\[
q_*=\langle t,t,-1,-1,-1,-1,-1\rangle
\]
have equal determinant square classes and are unimodular at every odd finite place. Their odd-place Hasse invariants are consequently trivial.

The polynomial \(X^3+X^2+1\) modulo \(2\) has no root in \(\mathbf F_2\), hence is irreducible. There is exactly one dyadic place; the product formula therefore determines its Hasse invariant from the already matching places. Hasse–Minkowski establishes the two asserted \(E\)-isometries.

## 4. Trace to the degree-two K3 space

The two trace matrices are correct. For example
\[
\operatorname{Tr}(t^3)=-4,\quad
\operatorname{Tr}(t^2u)=3,\quad
\operatorname{Tr}(tuw)=3.
\]

The trace form of \(1\) is the Euclidean Gram form of the three cyclic permutations of \((2,-1,0)\). For the trace form of \(t\), the submitted basis change gives
\[
\langle-4,-7/4,7\rangle
\simeq \langle-1\rangle\perp H
\simeq\langle-1,-1,1\rangle.
\]
Therefore
\[
\operatorname{Tr}_{E/\mathbf Q}(q_*)
\simeq\langle1,1,-1^{19}\rangle.
\]
Scaling by \(2\) before transfer is essential. Pairing equal entries yields
\[
\operatorname{Tr}_{E/\mathbf Q}(2q_*)
\simeq\langle1,1,-1^{18},-2\rangle,
\]
which is rationally \(U^2\perp E_8(-1)^2\perp\langle-2\rangle\).

The integral-lattice statement is properly limited to commensurability and passage to finite index. It does not assert that the orbit lattice itself is the primitive K3 lattice. The discriminant group of the desired primitive lattice is cyclic of order two, so the gluing obstruction to extending its isometries while fixing the polarization is trivial.

### Important scope distinction

This identifies **one** admissible \(E\)-quadratic space, not every possible cubic-RM \(E\)-quadratic space with this rational transfer.

For example, \(13\equiv-1\pmod7\) splits completely in \(E\). Starting from \(q_*\), change the Hasse invariants at exactly two of the three places above \(13\), keeping the determinant and all signatures unchanged. The local existence and global reciprocity conditions for quadratic forms of dimension seven are satisfied. At \(13\), the transfer is the orthogonal sum of the three local forms over \(\mathbf Q_{13}\); the two Hasse changes cancel, while all determinant cross-terms are unchanged. Thus the transferred rational form is unchanged at every place, but the \(E\)-form is not isometric to \(q_*\).

This matters if the two examples are subsequently used to claim a result for *arbitrary* cubic-RM K3 surfaces. The submission itself does not make that stronger assertion. For the distinction between quadratic-form transfer and geometric realization, see [Bayer-Fluckiger–van Geemen–Schütt, §§10–14](https://arxiv.org/pdf/2401.04072).

## 5. Algebraic monodromy and the generic endomorphism ring

The connected and disconnected group calculations are valid.

At an individual embedding, infinitude follows at the distinguished place from irreducibility and the indefinite invariant form, and at the other embeddings by field conjugation. The unipotent radical of the identity component acts trivially by its nonzero fixed space and normality.

The prime-dimensional isotypic argument then proves irreducibility of the identity component: otherwise its representation would be a sum of characters. Orthogonality pairs each nonzero character with its inverse, forcing a zero character in odd dimension. Normality and irreducibility of the full group would make the connected group act trivially, contradicting infinitude.

For the reflection decomposition, write \(V=\mathbf Cv\oplus v^\perp\). The negative eigenspace of conjugation by \(C\) in the Lie algebra is \(v\wedge W\) for some \(W\subset v^\perp\). The even part preserves \(W\), and the odd part preserves \(\mathbf Cv+W\). Irreducibility forces \(W=v^\perp\); brackets now give the complete \(\mathfrak{so}_7\). The reflection gives the other component.

The restriction-of-scalars result is also correct. The three connected projections are surjective. Goursat’s decomposition and cyclic Galois symmetry leave either three independent factors or a single diagonal block. A diagonal block would induce an isomorphism of the noncompact and compact real Lie algebras, which is impossible. The determinant character is common to all three projections, so the rational algebraic closure is exactly
\[
\operatorname{Res}_{E/\mathbf Q}\mathrm{SO}(q)\times\mu_2,
\]
with simultaneous scalar \(-I\). This is not \(\operatorname{Res}_{E/\mathbf Q}\mathrm O(q)\).

The distinction between algebraic closure and actual scalar membership is correct:

- In I, every eigenvalue of \(B\) has 35th power \(-1\).
- In II, the odd-order \(A\) has trivial spinor norm. A determinant-negative word has spinor norm \(-2\), whereas \(-I\) has spinor norm \(-1\) in the submission’s convention. Their quotient is nonsquare because the cubic field cannot contain \(\sqrt2\).

The very-general Hodge-endomorphism argument is sound as well. The everywhere-Hodge rational endomorphisms form a monodromy-stable rational space carrying a preserved lattice and a positive-definite adjoint trace pairing. Monodromy on that space is finite. Hence its elements centralize connected monodromy, whose commutant is \(E\). The converse follows from the three-embedding Hodge decomposition.

A rational \((1,1)\)-class in the primitive part would give a nontrivial rational orthogonal Hodge projector, impossible in the field \(E\). The period realization follows from [Huybrechts, Theorem 7.4.1](https://ncatlab.org/nlab/files/HuybrechtsLecturesOnK3.pdf#page=134).

## 6. Selective middle convolution

The seven-step procedure is correct **as a procedure on generic local systems after extension of coefficients**.

I checked the sign convention against [Fedorov, §3, Lemma 3.1](https://arxiv.org/pdf/1505.01704#page=10) and the inversion statement against [Dettweiler–Sabbah, Proposition 1.2.8](https://arxiv.org/html/1209.4185v3#S1.SS2).

The reverse-pair identities are
\[
L'_{b,a}=L_{a,b}^{-1},\qquad
L_{b,a}=(L'_{a,b})^{-1}.
\]
Thus the given operation deletes the indicated pair when present, and inserts the reversed pair in the other case. The five common deletions have ranks \(7,6,5,4,3,2\) in every constituent. The two selective steps have ranks:

| Constituent | After common deletions | First selective step | Second selective step |
|---|---:|---:|---:|
| \(\sigma_1\) | 2 | 1 | 0 |
| \(\sigma_2\) | 2 | 3 | 4 |
| \(\sigma_3\) | 2 | 3 | 4 |

None of the inserted parameters collides with the surviving parameters. Intermediate pseudo-reflections need not stay semisimple, but the hypergeometric deletion lemma does not require that stronger property.

For the last rank-one step the remaining system has parameters \(5/7\mid13/14\). Twisting gives exponent \(3/14\) at \(1\) and \(-3/14\) at infinity. The convolution kernel cancels the latter and leaves two inverse nontrivial characters. Their parabolic first cohomology vanishes. The generic result is zero.

The qualification about punctual objects is indispensable: on the full holonomic category the inversion theorem does not say that a nonconstant irreducible object disappears. This operation only kills its generic local-system part.

There are two further useful qualifications for subsequent applications:

1. Selecting a single embedding is not a rational decomposition of the underlying irreducible 21-dimensional rational representation. The twists and selectors use extended cyclotomic coefficients.
2. On Hodge modules, the inverse-convolution composition comes with a Tate twist, as stated in [Dettweiler–Sabbah, Proposition 3.1.1](https://arxiv.org/html/1209.4185v3#S3.SS1). Ignoring this is harmless for the stated Betti calculation, not for a proposed motivic identification.

The submission correctly stops short of claiming an algebraic projector.

## 7. Finite exhaustion and exclusion

### 7.1 Cyclotomic enumeration

Subject to the finite-order hypothesis, the orbit argument is complete. For an inverse-pair orbit, passage to a cubic field either leaves the full orbit or divides it into three equal orbits. Thus the nonrational possibilities have \(\varphi(n)=6,12,18\), giving exactly the orders listed in the submission. The cubic conductors are \(7,9,13,19\). The cube-subgroup construction gives the correct simultaneous conjugation at all three embeddings.

Independent combinatorial checks on the search space are:

| Conductor | Single-pair blocks | Two-pair blocks | Three-pair blocks | Three-pair sets |
|---|---:|---:|---:|---:|
| 7 | 9 | 13 | 2 | 203 |
| 9 | 9 | 7 | 8 | 155 |
| 13 | 3 | 10 | 4 | 35 |
| 19 | 3 | 4 | 10 | 23 |

The last column is \(\binom{s}{3}+sp+q\) for the preceding three counts \(s,p,q\). These give useful reproducibility checks independent of the final Hodge filter.

The first-three-entry test is correct by inverse symmetry. Having squared sum one is exactly the desired distinguished-embedding Hodge condition; squared sum zero is exactly interlacing.

The two additional printed rows really are obtained from II and I respectively by exchanging the two lists and adding \(1/2\) to each angle.

### 7.2 Reduction to six nonhypergeometric shapes

The reduction is correct. After determinant normalization, the Euler formulas give
\[
\sum_i z_i=51,\qquad
\sum_i\frac{z_i-r_i-s_i}{2}=21,
\]
whence \(\sum_i(r_i+s_i)=9\). The adjoint local system is a direct summand of \(\operatorname{End}(V)\), its invariant space is zero, and parabolic \(H^1\) vanishes by linear rigidity.

The pairwise maximum-multiplicity bound and \(\sum_i r_i\leq7\) are necessary. For the latter one has
\[
\dim H^1_{\rm par}(V)=7-\sum_i r_i.
\]

Enumerating the partitions of 9 into three positive odd integers leaves exactly the six shapes in the submission besides the hypergeometric \(37+7+7\) case. In particular, \(17+17+17\) is excluded because it would give nine fixed dimensions.

For an independent count of the raw candidate triples, before rationality and Horn filtering, the six columns A–F have counts
\[
s^2(s-1)^2,\quad
s\left(\binom{s}{3}+sp+q\right),\quad
s^3(s-1),\quad
s^2\left(\binom{s}{2}+p\right),\quad
s^3,\quad s^3.
\]

The resulting numerical checkpoints are:

| Conductor | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| 7 | 5184 | 1827 | 5832 | 3969 | 729 | 729 |
| 9 | 5184 | 1395 | 5832 | 3483 | 729 | 729 |
| 13 | 36 | 105 | 54 | 117 | 27 | 27 |
| 19 | 36 | 69 | 54 | 63 | 27 | 27 |

### 7.3 Horn inequalities and strictness

The seven templates are valid degree-zero inequalities. The indexing and direction agree with [Agnihotri–Woodward, Theorem 3.1](https://arxiv.org/pdf/alg-geom/9712013#page=5) and particularly the coefficient-one formulation in [Belkale, Theorem 1.4.3](https://arxiv.org/pdf/2005.12457#page=6).

For example, the two rank-three templates correspond to the following partitions and complementary targets:

| Template | First | Second | Complement of third |
|---|---|---|---|
| \(267,146,367\) | \((3,0,0)\) | \((4,2,1)\) | \((4,4,2)\) |
| \(167,247,357\) | \((4,0,0)\) | \((3,2,0)\) | \((4,3,2)\) |

The target minus the second partition is a horizontal strip of the required size in each case. The rank-two cases likewise give horizontal strips.

The strictness argument works at repeated spectra: surjectivity of the conjugator derivative follows from the vanishing of the common traceless skew-Hermitian centralizer. The implicit-function theorem then allows sufficiently small changes of all three diagonal lists inside their alcoves. Equality in any of these inequalities would be contradicted by moving toward a violating alcove point. Multiplication by central seventh roots preserves irreducibility.

The translated-inequality implementation has the correct constant term. If \(r\) entries are selected and the three cyclic shifts are \(i,j,k\), the right side becomes
\[
\#\{\text{wrapped selected entries}\}-r(i+j+k)/7.
\]
The code computes just this expression. Dropping tests whose maximum possible left side is strictly smaller than this bound is safe.

### 7.4 Hodge reconstruction

I checked the recurrence against [Dettweiler–Sabbah, §1.4, Proposition 2.3.2, (2.3.5*) and Theorem 3.1.2](https://arxiv.org/html/1209.4185v3#S3.SS1), together with the [2018 erratum, p. 427](https://ems.press/content/serial-article-files/41321). The erratum explicitly leaves Theorem 3.1.2 unchanged.

For a reverse step \(k=1-l\), the scalar infinity exponent of the input is \(k\), and its Deligne residue is \(l\). The finite residue of a nonzero exponent \(x\) is \(1-x\). The output infinity residue is \(k\). In the absence of resonance, a nonzero finite exponent changes to \(\{x+k\}\) and increases Hodge grade precisely when \(x+k>1\). Accordingly
\[
h'_p=\delta_{p-1}-\delta_p-h_p+n_{p-1},\qquad
\delta'_p=\delta_p+h_p-c_{p-1},
\]
as printed. Prop. 2.3.2 justifies the invariance of parabolic degrees under the unitary twists. The submitted rank formula, resonance rejection, fill-in multiplicities, and reverse twists are consistent with these conventions.

The common denominator is correct:
\[
1\,867\,320=2^3\cdot3^3\cdot5\cdot7\cdot13\cdot19.
\]
All relevant orders divide it, and the integer operations are safely within exact JavaScript integer range.

### 7.5 Independent worked check of shape A

A useful manual check covers both conductor-7 and conductor-9 shape-A cases. Write \(x=1/(2d)\), \(d=7,9\), and \(z=1/3\). Use the distinguished spectra
\[
(0^5,(1/2)^2),\quad
(0,(\pm x)^2,\pm2x),\quad
(0,(\pm z)^2,\pm4x).
\]
Exponents below are modulo one. A valid descending chain has the following selected triples:

| Rank | Selected exponents | \(l\) | New rank |
|---|---|---|---|
| 7 | \(0,x,z\) | \(x+z\) | 5 |
| 5 | \(0,z-x,z\) | \(2z-x\) | 3 |
| 3 | \(1/2,2z+2x,4x-2z\) | \(1/2+6x\) | 2 |
| 2 | \(6x,1/2+2x,-8x\) | \(1/2\) | 1 |

The terminal exponents are \(1/2-6x,1/2+2x,4x\). Rebuilding gives the following ordinary Deligne degrees immediately before each convolution and nonzero-exponent counts:

| Input rank | \(\delta\) | \(n\) | Output Hodge multiplicities |
|---|---|---|---|
| 1 | \((-2)\) | \((3)\) | \((1,1)\) |
| 2 | \((-2,-2)\) | \((2,3)\) | \((1,1,1)\) |
| 3 | \((-2,-1,-2)\) | \((3,2,3)\) | \((1,1,2,1)\) |
| 5 | \((-2,-1,-4,-1)\) | \((3,2,5,2)\) | \((1,1,3,1,1)\) |

This confirms the distinction between the five-grade profile and the three-grade K3 profile, despite their equal unordered polarization signatures.

**Verification limit:** I audited the two submitted algorithms and the mathematical implications of their filters, and independently checked the arithmetic above. The reviewer permissions prohibit executing the JavaScript, so I cannot report a fresh execution of the exhaustive survivor counts. The main agent should run both standalone certificates and compare the final tables, as well as the raw candidate counts above. I identified no erroneous filter or Hodge-recurrence convention that would invalidate the claimed finite exclusion.

## 8. Consequences for the Hodge-conjecture problem

The construction supplies genuine polarized K3-type rational variations with cubic real multiplication, including the required rational degree-two primitive quadratic space. It also supplies a selective procedure on the complex Betti constituents.

It does **not** yet supply the algebraic correspondences required on \(X\times X\). The missing input is an algebraic realization of the comparison between the original primitive K3 cohomology and the surviving reconstructed systems, compatible with the required coefficient descent and Tate twists. An abstract local-system isomorphism, even one unique by rigidity, does not provide this.

Nor does the one-dimensional hypergeometric construction by itself imply a result over the full five-dimensional cubic-RM period domain, or for every admissible \(E\)-quadratic form.

**Overall assessment:** Accept the examples, quadratic-space calculation, monodromy, and selective Betti argument. Make the finite-order hypothesis explicit in the exhaustion theorem and independently execute the enumeration certificates before treating their exact final tallies as verified. No Hodge conjecture or standard conjecture is needed for these conclusions.
