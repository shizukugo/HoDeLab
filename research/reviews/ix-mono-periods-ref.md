# IX · Pure characters, arbitrary split centres and general pencils

**Verdict: correct, with the generality qualifications below.** The common-centre argument works in every dimension. The block version requires taking account of **all integer lifts** of each character in the Jacobian grading, not just their residues modulo \(d\). The proposed vanishing for \(d\ge5\) and a block of at least three variables follows. In fact, for vanishing it suffices that **one such block occurs in one deformation term**, without covering the other blocks.

**Important prior work:** Silaev already states the arbitrary-degree, arbitrary-even-dimension monomial persistence criterion in a [public proof note dated December 8, 2026](https://github.com/chromealex/hodge/blob/5c20c6a0a4646c20a009c0d49f3808054955803a/verification/PERSISTENCE.md), in addition to Proposition 10.1 of his fourfold preprint. His separate [fourfold atlas draft](https://github.com/chromealex/hodge/blob/bcd04d370859ed051d177f5aacc3adeb575b84e6/paper3/monomial-atlas.tex) claims HC for **123 monomial components of sextic fourfolds**, not all supports. The arbitrary prescribed split centre, the Zariski-general single pencil, and the sparse mixed-block deformation are the distinctions to emphasize.

## 1. Statement and precise character test

Let \(N=2n+2\), \(d\ge2\), and partition the variables into \(s\) blocks of sizes \(r_i\ge1\), with \(\sum r_i=N\). Fix smooth homogeneous forms \(p_i(z_i)\) of degree \(d\); for a singleton this means a nonzero multiple of \(z_i^d\). Set

\[
F_0=\sum_i p_i,\qquad
G=\sum_{j=1}^J c_j\prod_i\ell_{ji}(z_i)^{a_{ji}},
\qquad \sum_i a_{ji}=d.
\]

The coefficients and linear forms vary freely. Assume for now that every block occurs in at least one row.

Put

\[
L=\{w\in(\mathbb Z/d)^s:\sum_iw_i=0\},\quad
A=\langle a_j\bmod d\rangle\subset L,
\]

\[
H=\{(\xi_i)\in\mu_d^s:\prod_i\xi_i^{a_{ji}}=1\ \forall j\}/\mu_d.
\]

Then \(\widehat H=L/A\). An **admissible lift** is an integer vector

\[
r_i\le w_i\le (d-1)r_i,\qquad \sum_iw_i\equiv0\pmod d.
\]

It belongs to the character \(\bar w+A\) and contributes type

\[
(2n-q,q),\qquad q=\frac{\sum_iw_i}{d}-1,
\]

with multiplicity

\[
m(w)=\prod_i [x^{w_i-r_i}](1+x+\cdots+x^{d-2})^{r_i}.
\]

Call a character **middle-pure** if every admissible lift belonging to it has sum \((n+1)d\). Call it **rationally middle-pure** if this holds for every conjugate \(\chi^u\), \(u\in(\mathbb Z/d)^\times\).

**Theorem.** For every fixed tuple \((p_i)\), there is a nonempty Zariski-open set of directions \(G\) such that the space \(P\) of primitive rational classes at \(F_0\) persisting as Hodge classes on \(F_0+tG\) satisfies

\[
P_{\mathbb C}=
\bigoplus_{\chi\ \mathrm{rationally\ middle\!-\!pure}}
H^{2n}_{\mathrm{prim}}(X_0,\mathbb C)_\chi.
\]

The open set works **simultaneously** for all rational classes. On every pencil in that open, for very general \(t\), the rational primitive Hodge classes are exactly the transports of \(P\).

The same formula holds for the whole parameter family, with very generality meaning outside a countable union of proper closed algebraic subsets. The open of directions can depend on the prescribed end forms.

For a rational vector with several character components, the criterion applies to every nonzero component. It does not require the entire vector to be an eigenvector.

### Why these are the weights

Write \(R_i=\mathbb C[z_i]/(\partial p_i)\). Smoothness makes the partials a regular sequence, and

\[
R(F_0)=\bigotimes_iR_i,\qquad
\operatorname{Hilb}_{R_i}(x)=(1+\cdots+x^{d-2})^{r_i}.
\]

Every degree between zero and \(\sigma_i=r_i(d-2)\) occurs. Griffiths' residue identification at pole \(q+1\) gives the graded Hodge piece in degree \((q+1)d-N\). A numerator of multidegree \(e\) transforms under block scaling with weight \(e_i+r_i\), the extra \(r_i\) coming from \(\Omega\). This proves the stated character and multiplicity formulas.

For non-Fermat \(p_i\), these are statements about the associated graded Hodge filtration. One should **not** assert that each individual rational differential form of a given pole order represents a pure Hodge vector.

## 2. Common centre: why the direction can be changed

The argument in `research/reviews/ix-cubic-net-ref.md` §3 is sound. Here is a slightly stronger formulation.

Take the irreducible smooth affine parameter space \(D\) of the coefficients and linear forms, and let

\[
U=\{(b,t)\in D\times\mathbb A^1:\ F_0+tG_b\text{ smooth}\}.
\]

The section \(t=0\) is contained in \(U\) and carries the literally constant family \(X_0\).

Over the function field of \(D\), take the squarefree support of the discriminant polynomial in \(t\). Its constant term is nonzero. After shrinking \(D\) to a nonempty connected Zariski open \(D^\circ\), the support specializes correctly, with constant degree and distinct roots never equal to zero. This includes the constant-discriminant case. Repeated singular values counted with multiplicity in the original discriminant cause no difficulty.

Over \(D^\circ\) the pointed affine lines minus their punctures form a topological fibre bundle: locally move the distinct roots in disjoint discs away from \(0\). Its fundamental group is generated by a fibre fundamental group and the section's fundamental group. The latter acts trivially on cohomology. Moreover,

\[
\pi_1(U|_{D^\circ})\longrightarrow\pi_1(U)
\]

is surjective, since the omitted complex algebraic subset has real codimension at least two. Consequently the monodromy image of **each** good pencil equals the monodromy image of the entire family, in the same marked vector space at \(0\).

For a rational Hodge class \(\alpha\) at the centre, persistence along a connected algebraic smooth family is equivalent to having finite monodromy orbit:

* Persistence extends from a germ to the universal cover by holomorphicity of the Hodge filtration. All orbit elements at the centre are primitive Hodge classes of the same polarized norm. Clearing denominators puts them in a lattice on whose real middle Hodge subspace the signed polarization is positive definite. Hence the orbit is finite.
* Conversely, the stabilizer gives a finite étale cover, by Riemann existence, on which \(\alpha\) is a global flat section. [Deligne, *Théorie de Hodge II*, 4.1.2–4.1.3](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html#ii-4.1.2) gives constancy of its Hodge type.

Thus a rational class persistent along **one good pencil** persists along the entire direction family, **with exactly the same marking at the common centre**. In particular one may use every direction in polynomial derivative identities at that centre. No countable intersection of opens is involved.

If “general \(G\)” refers to the polynomials rather than their presentations, the conclusion descends to a nonempty open in the irreducible closure of the image: the image of \(D^\circ\) is dense constructible and contains such an open. Alternatively use the smooth locus of that image closure as direction base.

## 3. Necessity by all-order differentiation

Let \(\alpha\) persist, and write \(\lambda\) for pairing with \(\alpha\). For every \(1\le h\le n\), and every numerator \(B\) of degree \(hd-N\), the pole-\(h\) residue is in \(F^{n+1}\). Its pairing with \(\alpha\) vanishes identically. Differentiating \(K\) times at zero gives

\[
\lambda\left(\operatorname{Res}
\frac{B G^K\Omega}{F_0^{h+K}}\right)=0
\]

after removing the nonzero scalar \((-1)^K(h)_K\).

By §2 this is a polynomial identity in the *same* \(\alpha\) and all direction parameters. For \(k_j\ge0\), \(\sum_jk_j=K\), extracting the coefficient of \(\prod_jc_j^{k_j}\) gives the same vanishing with \(G^K\) replaced by

\[
\prod_{i,j}\ell_{ji}^{k_ja_{ji}}.
\]

Set \(M_i=\sum_jk_ja_{ji}\). These products span the full space of multidegree \(M\): specialize all the linear forms in block \(i\) to one freely varying \(\ell_i\), and use that the powers \(\ell_i^{M_i}\) span the degree-\(M_i\) forms. Consequently **the theorem even works with one shared freely varying linear form per block**, by applying §2 to that smaller parameter space afresh.

Fix a character \(\chi\) containing a nonmiddle lift \(v\) with

\[
\sum_i v_i=hd,\qquad h\le n.
\]

Take any middle lift \(w\) of that same character. Choose \(k_j\ge0\) representing the shift

\[
\sum_jk_j a_j\equiv w-v\pmod d .
\]

Nonnegative choices suffice because the group is finite. Increase individual \(k_j\) by multiples of \(d\), as necessary, until

\[
s_i=\frac{v_i+M_i-w_i}{d}\ge0
\]

for every \(i\). This is exactly where coverage is used. The adjustments do not change the congruence and cannot hurt another block.

Take \(B\) of multidegree \(v_i-r_i\). Varying \(B\) together with the degree-\(M\) factors spans **all polynomials** of multidegree \(w_i-r_i+d s_i\), by ordinary multiplication of polynomial spaces. In particular, it spans

\[
C\prod_i p_i^{s_i}
\]

for every \(C\) of multidegree \(w_i-r_i\).

The block Euler identity is valid in cohomology:

\[
\operatorname{Res}\frac{p_iD\Omega}{F_0^l}
=\frac{r_i+\deg_iD}{d(l-1)}
 \operatorname{Res}\frac{D\Omega}{F_0^{l-1}}.
\]

Indeed \(dp_i=\sum_\nu z_{i\nu}\partial_{i\nu}F_0\), and Griffiths reduction differentiates \(z_{i\nu}D\). All factors are nonzero, including when \(D\) has block degree zero. Since

\[
\sum_i s_i=h+K-(n+1),
\]

the final pole is exactly \(n+1\), not smaller. We obtain

\[
\lambda\left(\operatorname{Res}
\frac{C\Omega}{F_0^{n+1}}\right)=0
\]

for every such \(C\).

This annihilates the entire middle graded piece of \(\chi\): the possible higher-filtration terms already pair trivially with a middle Hodge class. Cup product pairs \(\chi\) perfectly with \(\chi^{-1}\), so the \(\chi^{-1}\)-component of \(\alpha\) vanishes. Reality eliminates the \(\chi\)-component as well. A nonmiddle lift on the other side is handled by replacing \(v_i\) with \(dr_i-v_i\), which reverses Hodge type and inverts the character.

Thus every surviving character is middle-pure. The character projectors act on rational Betti cohomology over \(\mathbb Q(\zeta_d)\); rationality of \(\alpha\) forces its nonzero character support to be Galois-stable. This establishes the necessity of the full orbit condition, without requiring the fixed forms \(p_i\) to be algebraic over a number field.

## 4. Sufficiency and algebraic generality

The finite group \(H\) acts fibrewise. Its eigenspaces are flat sub-local systems, and the character projectors preserve the Hodge filtration. The ranks of their images on each filtration bundle are locally constant. Hence a character middle-pure at the centre is middle-pure on the whole connected smooth base.

The sum over the good Galois orbits is a rational sub-local system, and all its rational vectors are persistent. This proves equality.

For the very-general assertion, apply [Cattani–Deligne–Kaplan, Theorem 1.1 and Corollary 1.3](https://arxiv.org/pdf/alg-geom/9402009#page=2) to the Tate-twisted primitive variation. For a nonpersistent rational vector, clear denominators. The locus where some determination becomes Hodge is algebraic and proper: otherwise, on a simply connected ball, countably many proper analytic loci would cover that ball, contradicting Baire and the identity theorem.

Therefore the exceptional locus is a countable union of proper closed **algebraic** subsets. On a pencil it is at most countable. Analyticity alone yields the pencil assertion but is insufficient for this higher-dimensional algebraic conclusion.

For the smooth locus of the actual image variety, rather than the presentation space, apply CDK on its smooth dense open. A dominating extra Hodge branch would pull back to an extra persistent branch in the presentation family. Merely projecting the exceptional subsets of presentation space would not justify this conclusion.

The theorem distinguishes:

* **Zariski-general direction:** the exact persistent space at the common centre.
* **Very general scalar on each such pencil:** equality with the entire rational Hodge space of that fibre.
* **Very general direction at fixed nonzero scalar:** the same equality, by the full parameter-family assertion and scaling.

The last two should not be promoted to Zariski generality.

## 5. Vanishing and a stronger uncovered-block theorem

If some block satisfies

\[
r_i(d-2)\ge2d-1,
\]

its integer interval \([r_i,(d-1)r_i]\) contains at least \(2d\) consecutive integers. Every residue modulo \(d\) therefore has at least two lifts. Changing just this coordinate of an admissible lift by \(d\) or \(-d\) gives another admissible lift of the **same character** with different Hodge type. No nonzero character is middle-pure.

For \(r_i\ge3\), \(d\ge5\), the inequality follows from \(3(d-2)\ge2d-1\). Thus the very general member has

\[
\operatorname{Hdg}^n(X)=\mathbb Qh^n.
\]

### Strengthening: the remaining blocks need not be covered

Suppose only that \(a_{ji}>0\) for one row \(j\) and a block \(i\) satisfying the inequality. Put

\[
K=d/\gcd(d,a_{j1},\ldots,a_{js}),\qquad
b_\nu=K a_{j\nu}/d.
\]

Then \(b_i\ge1\) and \(\sum b_\nu=K\). Take the pole-\(n\) test, its \(K\)-th derivative, and the coefficient \(c_j^K\). The resulting polynomials span, in particular, all

\[
B\,Q_d(z_i)\prod_\nu p_\nu^{b_\nu-\delta_{\nu i}},
\]

with \(\deg B=nd-N\) and arbitrary \(Q_d(z_i)\). The \(K-1\) Euler reductions give vanishing against every middle numerator whose degree in block \(i\) is at least \(d\).

Let \(M=(n+1)(d-2)\) be the middle Jacobian degree and \(\sigma_i=r_i(d-2)\). By the [Carlson–Griffiths cup-product criterion, §3 Theorem 2](https://publications.ias.edu/sites/default/files/infinitesimalvariations.pdf#page=6) and Gorenstein duality, the Jacobian representative of \(\alpha\) consequently has only block degrees

\[
e_i>\sigma_i-d.
\]

Its square vanishes because \(2(\sigma_i-d+1)>\sigma_i\). Hodge–Riemann rules out a nonzero real primitive Hodge class with square zero. This proves vanishing, even with arbitrary other untouched smooth blocks.

The full characterization, unlike this vanishing assertion, does require control of the unused blocks. An untouched ternary Fermat block and \(G=w^d\) give an isotrivial pencil by scaling \(w\), with extra persistent classes despite the impure block characters.

## 6. Monomial case and normalization

For singleton blocks \(r_i=1\), all admissible coordinates are \(1,\dots,d-1\), each multiplicity is one, and the preceding formula reduces exactly to the Fermat coset criterion.

There is no coverage requirement in this case. In the lifting argument, \(v_i+M_i\) is positive and congruent to \(w_i\in[1,d-1]\), so it is automatically at least \(w_i\), even on an unused variable. Adding pure-power multiples is unnecessary. For the full monomial coefficient family one may take the independent mixed derivatives in the coefficients directly, with no common-centre lemma.

All degree-\(d\) monomials are permissible, including \(x_i^{d-1}x_j\), which are infinitesimally trivial at the Fermat point but need not be trivial to higher order.

Independent nonzero coefficients \(\lambda_i\) of the pure powers cause no change to the very-general conclusion: after the finite étale base extension \(u_i^d=\lambda_i\), use \(y_i=u_ix_i\). The mixed coefficients become \(c_j\prod_i u_i^{-a_{ji}}\), freely varying for fixed \(u_i\). Alternatively include the pure-power rows from the outset; their residue classes in \(A\) are zero.

The restriction to all Galois conjugates is essential. For instance \(d=5\), \(N=4\), \(A=0\), the Fermat character \((1,3,3,3)\) is middle, but its double \((2,1,1,1)\) is not.

Degree one has no primitive cohomology. Quadrics are entirely middle in even dimension, consistently with the formula. In dimension zero take primitive to mean reduced \(H^0\). In odd dimension there is no middle rational Hodge class in the ordinary sense.

## 7. Sharpness of the generality assertions

**Prescribed rather than general linear forms.** Take the Fermat surface of degree \(d\ge5\), blocks \((z_1,z_2,z_3),w\), and \(G=z_1^a w^{d-a}\), \(0<a<d\). Both blocks are covered, but the equation is the sum of two binary forms in \((z_1,w)\) and \((z_2,z_3)\). Joining roots gives lines on the smooth surfaces, varying locally with \(t\). Their primitive rational classes are nonzero. Hence one cannot fix arbitrary linear forms and vary just the coefficients. In particular the open of good directions cannot be chosen uniformly over all prescribed end forms.

**Zariski-general fibre is too strong, even for sextics.** Take

\[
X_t:\quad p(z)+w^6+t\ell(z)^3w^3=0,\qquad
p=z_1^6+z_2^6+z_3^6.
\]

For a general \(\ell\), the theorem just proved gives no persistent primitive rational Hodge class. Nevertheless \(X_t\) maps with degree three to the double-plane K3 surface

\[
Y_t:\quad y^2=\frac{t^2}{4}\ell^6-p,\qquad
y=w^3+\frac t2\ell^3.
\]

Near zero this is a smooth K3 family. Pullback injects primitive rational cohomology and respects the hyperplane polarizations. At zero the preimage on \(Y_0\) of \(z_1=\rho z_2\), \(\rho^6=-1\), splits into two rational curves. In particular \(Y_0\) has a nonzero primitive divisor class. If its period were constant that class would persist and pull back to a contradiction. Thus the K3 family is nontrivial and its very general Picard rank is one.

[Oguiso, *Families of hyperkähler manifolds*, Theorem 1](https://arxiv.org/html/math/9911105v1) gives analytically dense Picard jumps on a small disc. Their extra primitive classes pull back to \(X_t\). The exceptional values are therefore infinite, despite the Zariski-general choice of direction. Scaling \(G\) shows that one cannot assert equality of the entire Hodge space on a Zariski-open set of \(G\) at \(t=1\), either.

This example extends to sextic fourfolds by adjoining a binary sextic block \(q(u,v)+t m(u,v)^6\). On jumping fibres join a primitive divisor of the first surface with the difference of two roots of the binary form. Its primitive class is nonzero by [Duque Franco–Villaflor Loyola, Theorem 1.2](https://arxiv.org/pdf/2312.17222#page=3), since the two nonzero Jacobian representatives multiply in disjoint factors. The extended general pencil still has no persistent primitive rational Hodge classes.

## 8. Additional consequences

**All-binary blocks.** For \(r_i=2\) the interval is \([2,2d-2]\); the only residues with a unique lift are \(-1,0,1\), with lifts \(d-1,d,d+1\). If all blocks are binary, all residues have lifts. Middle purity forces every projected coset in a single coordinate to lie in \(\{-1,0,1\}\). For \(d\ge5\) this set contains no coset of a nontrivial subgroup. Thus **any genuinely mixed row between binary blocks gives vanishing**, provided coverage holds.

If all rows are pure block rows, \(A=0\). For \(d\ge5\), \(d\ne6\), Galois stability leaves only zero residues, giving primitive dimension \((d-1)^{n+1}\). For \(d=6\), the balanced combinations of \(-1,0,1\) survive with respective multiplicities \(4,5,4\), giving precisely Saller's dimension formula. His algebraic generators for these balanced summands apply also on these much smaller general pencils.

**Transfer from a support-wide monomial result.** Enlarge the direction family to the full linear system consisting of all monomials of block multidegrees \(de_i\) and \(a_j\). It contains Fermat and every \(F_0+tG\) considered here. Its common diagonal group is exactly the block group \(H\): the monomials \(z_{i\mu}^{d-1}z_{i\nu}\) force equality of all phases in block \(i\). Its rationally pure-character summand is exactly the one above.

Consequently, a proof of algebraicity of persistent classes on **every smooth member** of arbitrary sextic monomial supports immediately gives algebraicity of the persistent classes of these prescribed-centre pencils, including the cases with singleton and binary blocks. If algebraicity is known only very generally in the enlarged linear family, one first uses the standard relative Hilbert-scheme spreading argument for persistent classes; see [Silaev's sixfold preprint, Lemma 2.1](https://zenodo.org/records/25101928/files/sixfolds-expmath.pdf#page=3). Specializing an unrestricted very-general statement alone would not be legitimate.

## 9. Literature and priority

1. **Exact monomial criterion already stated.** [Silaev, *Hodge classes on monomial deformations of Fermat fourfolds*, §9–10, Proposition 10.1](https://zenodo.org/records/25101923) states it for arbitrary degree and arbitrary monomial support in six variables. His [December 8 proof note](https://github.com/chromealex/hodge/blob/5c20c6a0a4646c20a009c0d49f3808054955803a/verification/PERSISTENCE.md) explicitly gives every even dimension. The note's appeal to analyticity for very generality should be supplemented by CDK, as his fourfold preprint does. Do not claim priority for the monomial characterization.

2. **Fourfold algebraicity overlap is broader than the submitted preprint.** Silaev's [draft Theorem A](https://github.com/chromealex/hodge/blob/bcd04d370859ed051d177f5aacc3adeb575b84e6/paper3/monomial-atlas.tex) and [revision addendum](https://github.com/chromealex/hodge/blob/bcd04d370859ed051d177f5aacc3adeb575b84e6/paper-addendum/part-atlas.tex) concern supports satisfying \(S=T_1(P(\langle S\rangle))\) in the Jacobian monomial slice. They claim coverage of 123 sextic components with 55,428 persistent characters in total. The [supporting notes](https://github.com/chromealex/hodge/blob/bcd04d370859ed051d177f5aacc3adeb575b84e6/verification/atlas-general/TRANSPOSITION.md) separately discuss a catalog of 221 families. The [atlas scope statement](https://github.com/chromealex/hodge/blob/bcd04d370859ed051d177f5aacc3adeb575b84e6/verification/atlas/ATLAS.md) explicitly excludes the general \(T_1>S\) situation. These are not statements of algebraicity for every support subgroup. In particular, enlarging a support to a tangent closure can **lose persistent characters**; coverage of those components does not automatically settle all supports.

3. **Earlier machinery.** [Movasati, Theorem 14](https://arxiv.org/pdf/1602.06607) gives the multivariate Taylor-expansion technique at Fermat for transported linear cycles. [Kloosterman, *The zeta function of monomial deformations of Fermat hypersurfaces*, §§1,6](https://msp.org/ant/2007/1-4/ant-v1-n4-p03-s.pdf) uses strong and weak monomial equivalence and diagonal symmetries in the arithmetic one-monomial setting.

4. **Closest split-centre vanishing precedents.** [Saller, *Linear subspaces and the Hodge classes of very general hypersurfaces \(F(x)+F(y)=0\)*, Theorem C](https://zenodo.org/records/23329495) proves vanishing for two independently very general end forms when \((v+w)(d-2)\ge4d-2\). [Saller, cyclic-cover monodromy, Lemma 7.2 and Theorem 8.11](https://zenodo.org/records/23544709) uses the same block-size threshold \(v(d-2)\ge2d-1\) for the full cyclic-cover variation and treats sums of independent or repeated odd-variable forms. These are genuine precedents for the threshold, not proofs for a sparse single direction through arbitrary prescribed ends.

5. **Binary blocks.** [Lin–Zhang, Corollary 1.2](https://arxiv.org/abs/2609.03784) covers independently very general binary forms in degree at least seven and the indicated dimensions. [Saller, version 2, Proposition 6.3, Theorem 7.1 and Remark 8.7](https://zenodo.org/records/23329273) gives the balanced-character summands, their algebraic generators, and an arbitrary fixed block extension in the stated degrees.

**Recommended claim.** The distinguishing result is the exact purity criterion for **Zariski-general sparse pencils through every prescribed smooth split centre**, with the same rational persistent space as the enlarged monomial family, its one-touched-large-block vanishing consequence, and—subject to the separate geometric and enumeration arguments—the algebraicity result for **every sextic support**, not merely the smooth monomial Hodge-locus components. No exact earlier statement of the prescribed-centre sparse-pencil theorem was located.
