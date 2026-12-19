# Independent audit of IX.32c — Quartic endpoint actions and canonical corrections

**Verdict: correct. Confidence: 0.98.**

The moving cover in row II works. In particular, the determinant obstruction at infinity is valid for the **actual integral lattice**, and the order-seven fixed-curve argument is legitimate even when the relevant fixed curve is contracted in the polarized ADE model. The proof does not require the uniqueness result, the explicit order-21 quartic, or the longer bad-cover calculations.

I also obtain the stated exact corrections for the optional covers. I found no result that needs mathematical quarantine, although I recommend keeping the longer calculations logically separate from the good-cover theorem. Below are independent calculations and several clarifications that make the proof more robust.

## 1. Local characters and Hodge degrees

I checked [Fedorov, Proposition 2.1 and Theorem 3](https://arxiv.org/pdf/1505.01704), including the negative sign on the exponent at infinity. The top local characters selected by his formulas are indeed

| Row | Unsigned zero | Unsigned infinity | Orbifold degree |
|---|---:|---:|---:|
| I | \(3/4\) | \(1/10\) | \(3/20\) |
| II | \(1/21\) | \(11/14\) | \(1/6\) |

The sign twist of row I produces \(1/4,3/5\). These are characters of the pullback action on the relative two-form, not of the inverse action on the marked period map.

### Independent Wronskian check

There is a useful verification that does not depend on translating Fedorov's nearby-cycle conventions.

Work with the unsigned rank-seven active constituent. Write the increasingly ordered fractions of the monodromies at zero and infinity as \(\lambda_{0,i}\) and \(\lambda_{\infty,j}\). Their sums are respectively \(3\) and \(7/2\). The reflection at 1 fixes the period, since its negative eigenspace in the active constituent is only one-dimensional over the reals.

Let \(i,j\) denote the indices of the limiting top characters, and set
\[
d=\delta+\lambda_{0,i}+\lambda_{\infty,j}.
\]
This is an integer, the degree of the upper Hodge line, and \(\delta>0\) by nonconstancy and curvature of the period line.

The Wronskian of a local period frame and its first six flat derivatives is a nonzero orbifold section of
\[
\det V\otimes(F^2)^{-7}\otimes K_{\rm orb}^{21}.
\]
Nonvanishing follows from irreducibility of the period span. At a simple-spectrum endpoint of order \(r\), its vanishing order downstairs is at least
\[
7\alpha-\sum\lambda+7-i-\frac{21}{r}.
\]
At the reflection, six even component functions and one odd component give the bound
\[
(0+2+4+6+8+10+1-21)/2=5.
\]
Comparing these orders with the total degree gives
\[
7d\le i+j-2.
\]
As \(i,j\le7\), positivity forces \(d=1\), hence \(i+j\ge9\) and the two selected fractions have sum less than one.

Inspection of the ordinary unsigned spectra leaves exactly the pairs

- I: \(i=7,j=2\), giving \(3/4,1/10\);
- II: \(i=2,j=7\), giving \(1/21,11/14\).

This independently verifies both the character conventions and the degrees. It also explains the sharpness of the Wronskian bounds used later in §6.

## 2. The smooth equivariant chart and contracted exceptional curves

The relevant statements of [Alexeev–Engel, Theorems 3.4, 3.9, 4.7 and 5.5](https://arxiv.org/html/2505.22557v4) support the argument. In particular:

- The marked smooth quasipolarized moduli space has local period isomorphisms and universal families.
- Its fibre over a polarized period is a torsor under the finite Weyl group of the roots perpendicular to the polarization.
- The separated polarized ADE stack has local inertia \(\Gamma_x/W_x\), with local deformation base \(U_x/W_x\).

The distinction between these two spaces is essential.

Suppose the actual local monodromy \(M\) preserves a Weyl chamber at the limiting period. Choose that marked central resolution. By Torelli, \(M\) is the pullback of an automorphism of the central K3 preserving the quasipolarization. Its action on the universal deformation exists by functoriality, and the lifted period is equivariant. Consequently the pullback of the marked Kuranishi family gives a smooth proper equivariant family over the full inertia disc.

The group law is not an additional assumption: uniqueness of the deformation action, or faithfulness on marked K3 cohomology, gives it. The action preserves \(h\), and therefore descends under the relative contraction associated with a sufficiently divisible multiple of \(h\).

This construction proves precisely what is needed: **one may use the smooth chart, including its exceptional curves, to compute extension on a resolution of the quotient**. The smooth chart need not be relatively projective.

For completeness, the projective comparison can be justified as follows. The contracted family is projective over the disc, and its finite quotient is projective locally over the original disc. Compare it with the given projective model using the graph of the isomorphism over the punctured disc. The graph defines a section of a relative projective Hilbert scheme for a fixed Hilbert polynomial. At these graph points the relative tangent space is
\[
H^0(X,T_X)=0.
\]
The section therefore lies in a proper horizontal curve component. Normalization and properness give a meromorphic graph extension. Resolve the graph and compare pluricanonical pushforwards. The equivariant contraction from the smooth chart gives a further proper bimeromorphic comparison of quotients.

One can also make the upper-frame comparison explicit when only the ADE chart is available. Pull back to the full monodromy cover and perform simultaneous resolution. Away from the exceptional curves the relative dualizing generator agrees with the smooth two-form frame up to a unit. As the central exceptional curves have codimension two in the smooth total space, the frame and its inverse extend across them. Hence no extra power of the uniformizing parameter appears merely from contraction.

This establishes the necessary comparison without presuming that arbitrary Weyl monodromy admits an equivariant simultaneous resolution on the residual cover.

## 3. Canonical corrections

I checked [Fujino–Fujisawa, §2.14 and Theorem 2.15](https://arxiv.org/pdf/2304.00672). Their upper extension has residue interval \((-1,0]\), and the theorem identifies the corresponding direct image of the relative canonical sheaf with this extension under the hypotheses used here.

For \(T=u^r\), an eigenframe \(\Omega\) of character \(a/r\) has upper frame \(u^{-a}\Omega\). In particular
\[
d=\deg L=\deg(\text{cover})\delta+\sum_p\alpha_p.
\]

On a smooth projective model, the evaluation divisor \(D\) gives
\[
b_p=\min_{E\mid p}\frac{\operatorname{ord}_E D}
{\operatorname{ord}_E f^*p},\qquad 0\le b_p<1.
\]
The strict upper bound follows because otherwise the local generator of \(f_*\omega_{X/B}\) would be divisible by the base parameter.

The exact sheaf identity is
\[
f_*\omega_X^{\otimes n}=
(\omega_B\otimes L)^{\otimes n}
\otimes\mathcal O_B\left(\sum_p\lfloor nb_p\rfloor p\right).
\]
Indeed a pluriform **regular on the generic fibre** is a rational base function times the chosen generator to the \(n\)-th power. The divisorial orders impose exactly the stated pole allowances. This also proves smooth-model independence using a common resolution.

The qualification “regular on the generic fibre” is worth inserting in §1: an arbitrary rational differential form on the total space need not be a rational base multiple. This is a wording repair, not a defect in the formula.

At a smooth equivariant chart, the logarithmic exponent vector for a proposed base pole \(nb\) is
\[
(n(r-a-rb),n,n).
\]
Testing coordinate rays and the cyclic quotient rays \((k/r,x,y)\) gives the stated inequalities
\[
b\le1-\alpha-\frac1r,\qquad
b\le1-\alpha-\frac{1-x-y}{k}.
\]
All stabilizers are accounted for because the half-open cube contains representatives of the quotient lattice modulo its coordinate lattice. Testing primitive rays and then adding nonnegative integral coordinates suffices.

In particular, a generator-fixed curve in a **smooth equivariant chart** gives \(b=0\), even if it is exceptional for the map to the ADE model. In a merely contracted chart the smooth-locus tests are only upper bounds; the document correctly respects this distinction.

## 4. Row II at zero

Here
\[
f=(X^3-1)p,\qquad
p=X^4+bX^3+(1+c)X^2+bX+1.
\]
The primitive order-21 factor is rationally irreducible of rank twelve. The limiting period belongs to that factor. A rational vector perpendicular to the period is perpendicular to its entire conjugate orbit, which spans the factor. Therefore the primitive algebraic space is precisely
\[
\ker(A^3-1),
\]
of rank nine.

This is already sufficient for the good cover. The local monodromy there is \(A^3\), not \(A\). It acts identically on the entire algebraic part, and hence preserves every chamber of the contracted roots. Its invariant rank on the full K3 lattice is ten, and its multiplier is \(1/7\).

By [Artebani–Sarti–Taki, Theorem 6.3 and Table 3](https://arxiv.org/pdf/0903.3481), both possibilities of invariant rank ten have a fixed curve. The zero-dimensional fixed-locus case has invariant rank four, not ten.

Thus the smooth equivariant chart exists and
\[
\boxed{b_0(3)=0.}
\]

No classification of the original order-21 generator is required for this conclusion.

## 5. Row II at infinity: the determinant obstruction independently verified

This is the central arithmetic issue.

The characteristic polynomial of \(B\) is
\[
g=(X+1)R(0)R(t)R(b).
\]
The active period is on \(R(b)\), not \(R(t)\). Although both have rational cyclotomic type \(\Phi_{14}\), they are distinct reciprocal factors over \(E\). The rational conjugate orbit of the active eigenline spans the six-dimensional \(R(b)\)-space.

The order-seven operator \(B^{-4}\) fixes the \(X+1\) and \(R(0)\) parts. Its algebraic moving space is exactly the \(R(t)\)-space, of rational rank six.

Put
\[
k=(X+1)R(0)R(b).
\]
Over each odd prime the intersection with the integral lattice is obtained by divisibility by this monic polynomial in the cyclic model. At 2 the only potential enlargement comes from the radical line generated modulo two by \(g/(X+1)\). This is not divisible by \(k\) modulo two: after comparing the common factors, \(R(t)(1)=t\ne0\) in \(\mathbf F_8\). Thus no dyadic half-vector enters the moving intersection.

Consequently the actual moving lattice is
\[
K=\pi^{-1}k(B)O[B]_{<2}e_0.
\]

### Independent Gram calculation

For a root \(\lambda\) of \(R(t)\), one has \(\lambda+\lambda^{-1}=-t\). The residue of \(f/g\) at \(\lambda\), divided by \(\lambda\), is the pairing of the corresponding eigenprojection of \(e_0\) with \(e_0\). Thus the diagonal coefficient of the \(E\)-Gram matrix before dividing by \(\pi^2\) is
\[
\begin{aligned}
d
&=2(-t)(b-t)(1-t)(t^2-t-1)\\
&=-16-24t+30t^2.
\end{aligned}
\]
The off-diagonal coefficient is
\[
e=-td/2=-15-22t+27t^2.
\]
This reproduces the two blocks in §4 independently.

For the trace determinant the different and the common factor \(\pi^{-1}\) cancel:
\[
\det K
=N_{E/\mathbf Q}(d^2-e^2)
=N_{E/\mathbf Q}\left((d/2)^2(4-t^2)\right).
\]
Now
\[
|N(d/2)|=7,\qquad N(4-t^2)=7.
\]
It follows that
\[
\boxed{\det K=343.}
\]
The lattice is even, as is also immediate from the diagonal coefficient being twice an integral element and the integral trace pairing after division by \(\pi^2\).

### Why a root cannot be hidden in this determinant

There is an even shorter argument than the ADE classification used in the document.

If \(\rho\in K\) were a root, its orbit under \(B^{-4}\) would span the entire rational six-space, since the characteristic polynomial there is the irreducible \(\Phi_7\). Select six linearly independent orbit roots. Their Gram determinant is at most \(2^6=64\) by Hadamard's inequality.

But their span is a full-rank sublattice \(J\subseteq K\), so
\[
\det J=[K:J]^2\det K\ge343.
\]
This is impossible.

Indeed, the argument needs only the 7-adic determinant valuation three. Even a hypothetical dyadic saturation could not evade it.

Thus no root lies perpendicular to the invariant algebraic subspace. A generic invariant vector avoids the finitely many root hyperplanes and determines an invariant chamber.

The actual local monodromy \(B^{-4}\), not merely some chamber-corrected representative of larger invariant rank, therefore acts on a smooth equivariant central resolution. Its full invariant rank is \(3+6+1=10\), and its character is
\[
\{4(11/14)\}=1/7.
\]
AST again guarantees a fixed curve. It follows that
\[
\boxed{b_\infty(4)=0.}
\]

The possibility that this curve is contracted does not invalidate the conclusion, by §2 above.

## 6. The row II moving cover

For
\[
x=sz^3(z-1)
\]
the ramification partitions are \((3,1)\) over zero and \((4)\) over infinity. The sole additional simple branch value is \(-27s/256\), which is smooth for general \(s\).

The upper degree is
\[
d=4\cdot\frac16+\frac3{21}+\frac1{21}+\frac17=1.
\]

At the cubed zero and quadrupled infinity the corrections vanish by the preceding arguments. At each point over 1 the reflection \(C\) is symplectic with moving rank three, hence Weyl. The moving-rank argument in §1 is valid: passage to the chamber lift cannot increase moving rank, and a nonidentity symplectic K3 automorphism moves at least eight dimensions by the holomorphic and topological Lefschetz formulas.

All other ordinary omitted walls have trivial inertia. Thus only the unramified zero can have a positive correction, and its correction is strictly less than one.

For every \(n\ge1\),
\[
P_n=\max(0,1-n+\lfloor nb_0\rfloor)=0.
\]
By [Miyaoka, theorem on p. 203](https://www.numdam.org/article/CM_1988__68_2_203_0.pdf), the smooth projective threefold is uniruled.

The analogous moving-rank calculation for row I is also correct: the order-three and order-seven subgroups of \((-A)^4\) each move six dimensions, and the order-seven power \((-B)^{-5}\) moves six. All are Weyl. The upper degree of the quintic cover is one, with only the unramified zero potentially contributing.

The whole-\(H^3\) conclusion follows from resolving a generically finite dominant map from a surface times \(\mathbf P^1\). The degree-three blowup terms are curve \(H^1(-1)\)'s. For a surface, weak Lefschetz and its dual, together with splitting on Picard varieties, supply the corresponding curve realization of \(H^1\) and \(H^3\). Push-pull by the degree gives a surjective algebraic correspondence from a sum of such curve structures. Its transpose is injective; semisimplicity and the Lefschetz \((1,1)\) theorem then realize every rational Hodge endomorphism of the threefold's \(H^3\).

## 7. Optional uniqueness theorem

The full-monodromy lattice uniqueness argument in §2 is sound, including the fact that the candidate lattice need not initially be \(O\)-stable.

For a candidate \(T\), the trace-scalar description of its pairing follows from the rational commutant. The signature forces a totally positive scalar. The module
\[
I=\{z\in E:ze_0\in T\}
\]
is stable under multiplication by \(\pm(1+t)\), using \((1-C)A\) on the reflecting line, and hence is an \(O\)-ideal. Conjugate reflections give the sandwich
\[
IN\subseteq T\subseteq IN^\#.
\]
The Minkowski bound is less than two, so normalization to \(I=\pi^{-1}O\) is legitimate after transforming the pairing.

At odd primes the sandwich collapses. Any nonunit integral scalar would give seven copies of a nontrivial local trace discriminant group, impossible for a cyclic discriminant.

At 2 the averaging projector for \(J=-B\) in I or \(J=A\) in II is integral. Its complementary summand is already forced by the sandwich. This summand is trace-unimodular before scaling, so integrality and cyclicity force the scalar to be a dyadic unit as well. The signs of \(-1,t,b\) generate all eight signatures, so the totally positive unit is a square.

I independently checked the ternary forms. In the indicated bases they are
\[
5\begin{pmatrix}2&-1&-1\\-1&2&0\\-1&0&3\end{pmatrix},
\qquad 3I_3.
\]
Neither has a primitive vector of norm divisible by four. Thus the fixed lattice inside \(\tfrac12F_2\) is actually inside \(F_2\). Evenness restricts its reduction to the even plane. A reduction of dimension at most one would make every pairing even on the rank-three summand, contradicting cyclic discriminant. Therefore precisely the even kernel occurs.

The characteristic-vector and gluing argument also checks out. The displayed characteristic vectors have signed norm \(-1\bmod8\); the reflecting line is trace-even, and its \(O_2\)-pairing with the characteristic vector can be made zero by adjustment by twice an integral vector. Thus \(C\) fixes the glue, while the odd-order operator \(J\) acts trivially on the cyclic order-four discriminant.

**Scope:** this proves uniqueness up to the stated scalar isometry for the specified **full monodromy group** and compatible invariant form. It does not prove uniqueness after passing to arbitrary finite-index subgroups. In particular it does not exclude the degree-two realizations on the large orbit covers of IX.26b.

The claim concerning a double cover branched at a fresh smooth point and one endpoint is valid: the loop around the fresh point has trivial monodromy image and changes sheets, so the image of the covering subgroup remains the full monodromy group.

## 8. Optional row II exact endpoint calculations

### The original zero generator

The lattice calculation in §3 checks out. In particular, using the eigenprojections at 1 and the primitive third roots gives
\[
d_0+2o_0=4t^2,\qquad
d_0-o_0=12-3t-5t^2.
\]
These reproduce the displayed \(D,Q\), with \(\det D=7\) and \(Q\) Euclidean in the given basis.

The norm enumeration using equation (2) is complete:

- Norm one is impossible: unequal coefficients already contribute at least four to the right side, and equal coefficients give a multiple of nine.
- For norm two, three distinct coefficients would require three minimal differences and a zero final term. The difference of successive differences belongs to \(3O\) and has \(D\)-norm at most eight, forcing equality and then contradicting minimality of the third difference.
- For two equal coefficients, the residue and norm conditions give exactly the three indicated minimal directions and their negatives.

Polarization of the identity gives three mutually orthogonal \(A_2\)'s, permuted cyclically with compatible positive systems. Thus \(A\) itself preserves a chamber.

The full characteristic polynomial is
\[
(X-1)^4\Phi_3^3\Phi_{21}.
\]
The fixed lattices of the prime-order powers have the stated discriminants \(3^3\) and \(7^2\). Applying [AST, Theorems 2.1, 4.1 and 6.3](https://arxiv.org/pdf/0903.3481) gives the genus-three and rational fixed curves used in the proof.

The polarized equation is justified independently of unpolarized classification. An isotropic class of \(h\)-degree one or two would produce a primitive algebraic vector of signed square \(-1\) in the odd lattice, which the enumeration excludes. Basepoint freeness and the section count follow from [Huybrechts, Chapter 2, Proposition 3.1 and Corollary 3.15](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). The quadric alternative would furnish precisely such an isotropic class.

The fixed genus-three curve then supplies the plane quartic, and the weight calculation forces
\[
x_0^3x_1+x_1^3x_2+x_2^3x_0+x_0x_3^3=0,
\qquad
\tau=\operatorname{diag}(\zeta_7,\zeta_7^5,1,\zeta_3).
\]
This agrees directly with [Bell et al., Example 4.6](https://arxiv.org/pdf/2204.05100#page=16), not Example 4.5. The three singularities are indeed \(A_2\)'s, as is seen on \(x_2=1\) by using \(1+x_3^3+x_0^2x_1\) as a local coordinate near each singularity. They are permuted by the generator.

The four smooth coordinate fixed points have exactly the stated tangent pairs. There is no low pair for the generator or its square. For \(3\le k<21\), the age bound is at least \(1-1/k\), and the cube fixes a curve. Hence
\[
\boxed{b_0(1)=2/3.}
\]

### The doubled infinity

I independently checked the two \(\Phi_4\) lines. Their mutual pairing vanishes and each has trace form \(H(t^2)\), giving an orthogonal \(I_6\) in the odd lattice.

The fixed ternary form in the remaining algebraic part can also be checked directly. Before the indicated basis change its matrix is
\[
\begin{pmatrix}
19&3&13\\
3&13&12\\
13&12&17
\end{pmatrix}.
\]
The specified change gives
\[
\begin{pmatrix}3&1&-1\\1&5&2\\-1&2&5\end{pmatrix},
\]
which excludes norms one and two.

The orbit-lattice argument excluding nonfixed short vectors is correct. In rank seven the orbit sum and the sum-zero lattice together have index seven. Its sum has norm divisible by seven, and the orbit lattice has determinant valuation at most one at seven by the rank-seven ADE list, or is unimodular in the norm-one case. Therefore the sum-zero lattice has determinant valuation at most two, impossible in \(K\).

Thus the entire contracted root system is \(D_6\).

The correction of \(B^{-2}\) by the Weyl element \(-1\) on this \(D_6\) leaves a residual order-seven automorphism with multiplier \(4/7\). The generator with multiplier \(1/7\) has four type-one points by AST Table 3. Exactly three occur on the exceptional configuration: the central trivalent component is fixed and the arm contributions are \(1\), \(1\), and \(1,2,3\). An uncontracted type-one point remains.

For the actual multiplier \(4/7\), its tangent weights become \((1,3)\) modulo seven. This is a low point in the smooth locus of the ADE model, so
\[
\boxed{b_\infty(2)=0.}
\]

The ordinary moving double pullback in row II consequently has
\[
P_n=\max(0,1-n+2\lfloor2n/3\rfloor),\qquad \kappa=1.
\]

## 9. Optional row I calculations

### The zero endpoint

I checked the \(A_{15}\) certificate by a different method, decomposing the three displayed vectors \(s_i\) into the eigencomponents of \(A\).

At a primitive seventh root \(\lambda\) in \(R(-b)\), all three vectors evaluate to
\[
\lambda^2b(1-t^2)/\pi.
\]
Their common projection contributes
\[
[7\mid j]-1/7
\]
to the rational correlations.

At eigenvalue 1 the three evaluations are \(n_i/\pi\), with
\[
n=(t-1,\ t^2-3,\ -t-t^2).
\]
The eigenprojection coefficient after division by \(\pi^2\) equals \(1/21\), and the trace products of the \(n_i\) are ten on the diagonal and three off it.

At a primitive third root \(\lambda\) the evaluations are
\[
\big((t-1)\lambda^2,\ 3-2t^2,\ b^2\big)/\pi.
\]
The three real coefficients are orthonormal for the trace weight \((1+t)^2/\pi^2\). This gives the remaining correlation
\[
[i=l]\big([3\mid j]-1/3\big).
\]
Adding the three contributions recovers exactly
\[
[s_i,A^js_l]=[7\mid j]+[i=l][3\mid j].
\]

The connected graph on sixteen letters therefore gives the claimed \(A_{15}\). Its odd integral overlattice has index four; the even intermediate lattice contributes no additional roots. The chain-reversal action of \(-A\) and the involution calculation yield the claimed genus-two and seven rational fixed curves for the square, with no fixed curve for the generator.

For the contracted \(A_{15}\) point, the equivariant relative type-A normal form is justified by the argument in the document; compare [Katz–Morrison, §§3–4 and Theorem 1](https://arxiv.org/pdf/alg-geom/9202002). In the reversing case the \(z\)-weight is \(-1\) modulo four. Consequently \(U+Z\) is a positive integer at every valuation centered over the singular point. Equation (3) proves extension at \(b=1/2\). The generic bound is sharp, giving
\[
\boxed{b_0(1)=1/2.}
\]

### Infinity and the smoothing coefficient

The \(A_6\) certificate at infinity is also consistent with the eigenprojection calculation. The order-seven part acts by a seven-cycle. The fixed complement has form \(5H_0\) with \(\det H_0=7\), and the index of \(A_6\oplus F\) in the odd algebraic lattice is seven. The projection-norm test excludes mixed roots.

Thus the chamber lift has order five and fixes a rank-ten lattice of discriminant \(5^3\). [AST, Theorem 5.3 and Table 2](https://arxiv.org/pdf/0903.3481) give one rational curve and isolated point counts \(5,2\).

The arm computation forces the doubled-chart weights \((1,1,3,4)\) up to exchanging \(x,y\). It also gives uncontracted low points for the undoubled multiplier \(3/5\), hence
\[
b_\infty(1)=0.
\]

The most delicate optional step is the nonzero \(u^2\) smoothing coefficient. The Wronskian calculation is valid: the forced orders at the three marked points are \(2,5,8/5\), exhausting degree \(43/5\). The primitive order-seven component at infinity therefore occurs in the least allowed degree \(1/35\). After doubling and writing \(u=v^7\), every nonzero rational root in the moving \(A_6\) space has exact period order two in \(v\), by irreducibility.

The matching-sphere argument converts this to order two for every pairwise root difference of the depressed monic polynomial. The integration of the unit multiple of \(dz\wedge dx/x\) indeed retains the equal powers of \(x,y\), yielding the difference of a primitive of a unit in \(z\). Therefore the valuation is exactly that of the root difference. The spheres have square \(-2\), and are perpendicular to \(h\), so the calculated root-period bound applies.

Since the roots sum to zero they are all \(O(v^2)\). The coefficient of \(z\) is consequently \(O(v^{12})\), excluding \(uz\). The only remaining term of total degree below seven is \(u^2\). If absent, substituting \(z=uZ\) would force all roots to be \(O(u)\), contradicting the exact order-two differences. This proves the required nonvanishing.

Finally, the lower valuation inequality at \(b=1/2\) follows as written: \(U=1/5\) is impossible because \(X+Y\ge7/5\) while the polynomial has valuation \(2/5\). The exhibited quotient chart \(S=x^5\), \(U'=u/x^2\), \(Z'=z/x^2\) gives a divisor with fibre multiplicity two and canonical evaluation order one. Thus
\[
\boxed{b_\infty(2)=1/2.}
\]

The ordinary moving double cover of signed row I has correction sum \(3/2\) and Kodaira dimension one. The alternative cover \(x=(w^2+s)^{-2}\) has correction sum one and Kodaira dimension zero, with plurigenera one for positive even indices and zero for odd indices.

## 10. Recommended disposition and exact scope

I would retain all the mathematical results, with the following presentation changes:

1. Replace the rank-six ADE determinant comparison in §4 by the Hadamard argument. It is shorter and makes clear why saturation cannot hide a root.
2. State explicitly that the cubed zero argument requires only the algebraic-space identification, not the full classification of \(A\).
3. Add the codimension-two frame comparison and the “regular on the generic fibre” qualification in §1.
4. Keep §§2–6 as independent supplementary calculations, except for the first two sentences of §3 and the short moving-lattice argument in §4. In particular, the lengthy smoothing computation should never become a premise of either good-cover result.

The resulting good-cover data are
\[
\begin{array}{c|c|c|c}
\text{row}&F(z)&d&\sum b_p\\ \hline
\mathrm I&z^4(z-1)&1&1/2\\
\mathrm{II}&z^3(z-1)&1&2/3
\end{array}
\]
and both threefolds are uniruled for general scaling parameter.

For the downstream theorem of IX.32a, both functions have three distinct zeros and poles and therefore interior ramification multiplicity \(r=1\). Thus the row II cover supplies the same whole-threefold algebraicity hypothesis as row I, assuming the separate multiplicative inverse theorem. IX.32c alone proves neither that inverse theorem nor a mixed degree-four/degree-two correspondence.

**Remaining gap relative to the broader research goal:** none of these endpoint or uniqueness calculations transfers the cubic action to degree-two K3s. The full-monodromy uniqueness theorem actually explains why a degree-two replacement on the original parameter line cannot be obtained by changing the invariant primitive lattice or its trace scalar. The degree-two correspondence problem remains separate.
