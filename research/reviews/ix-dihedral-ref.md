# Independent referee report: the ordinary dihedral quartics

**Target:** `research/proofs/ix-dihedral-construction.md`  
**Verdict:** Correct, with the clarifications below.  
**Confidence:** 0.98.

The two quartic constructions work. I independently recovered both parameter-minor determinants, all nine point counts at conductor seven, the Frobenius polynomial, and both integral Picard lattices. I found no blocking error in the character calculations or in the local equivariant deformation obstruction.

There are several substantial strengthenings:

* The explicit conductor-seven member in the manuscript has **exactly** the stated cubic endomorphism field, not merely an action by it.
* At conductor nine one can give another explicit smooth quartic over \(\mathbf Q\), prove its geometric Picard number is ten using one reduction, and prove its endomorphism field is **exactly** the conductor-nine cubic.
* The two integral line lattices have particularly simple decompositions, and the rational forms **over their respective cubic fields** can be identified explicitly.
* The conductor-seven ordinary quartic type embeds in the **degree-four** marking of IX.32b. It does not embed in any of the degree-two rank-seven-over-\(E_7\) markings.
* Nevertheless, in every degree-two conductor-seven marking there are dense, transported **two-dimensional germs with very general Picard number seven**, of types that the weighted septic donor of IX.21 cannot reach. There are analogous curves of Picard number ten. At conductor nine there are dense full two-dimensional orthogonal sections of Picard number ten.
* If the extra algebraic directions need not carry the prescribed cubic action, the ordinary sevenfold donor also gives actual degree-two polarized K3 families of Picard number four. This does not contradict the marked obstruction.

None of these results transports a correspondence to the original degree-two Picard-one point.

## 1. Dihedral characters, integrality and normalization

Let \(P\) denote the cyclic sheet permutation and \(A=P+P^{-1}\). The two identities in the manuscript are exact:

\[
\begin{aligned}
A^3+A^2-2A-1&=\sum_{j=-3}^3P^j &&(n=7),\\
A^3-3A+1&=1+P^3+P^{-3} &&(n=9).
\end{aligned}
\]

In the second case multiplication by \(A+1\) gives the all-ones matrix.

The passage from these identities to transcendental cohomology is legitimate for rational coverings. Restrict to a common finite étale open, compose there, and take closures. Every discrepancy has a nondominant projection and acts trivially on transcendental cohomology. This also applies to the compositions involving a smooth model of the intermediate quotient. The latter need only have geometric genus zero, since its rational second cohomology is then algebraic.

The generic adjacent-pair incidence is one irreducible surface, with both projection degrees two. On the equivariant resolved closure \(W\), the map from the graph of \(r\) to the incidence has generic degree one. The two points over a general point on the first quartic have distinct images on the second quartic. In particular
\[
Z_*=\pi_*r_*\pi^*,\qquad
\pi^*Z_*=(r_*+r_*^{-1})\pi^*
\]
on \(T\). One should not insert an additional factor of two into the first formula.

This agrees with the graph normalization in [van Geemen–Schütt, §§4.6–4.8](https://arxiv.org/html/2310.05196#S4.SS6) and [rStation 140, Proposition 3.1](https://rstation.ai/problems/hodge_conjecture/papers/140). The calculation here does not require treating that online manuscript as a theorem.

The integral exclusion at rank one is correct. The two minimal polynomials reduce modulo two to
\[
x^3+x^2+1,\qquad x^3+x+1,
\]
both irreducible. The primitive transcendental lattice of a Picard-one K3 has cyclic discriminant group of even order. Self-adjoint integral multiplication would preserve its dual and hence act on its one-dimensional discriminant quotient modulo two, which is impossible.

The distinction between \(D_7\) and \(D_9\) matters: the rational full quotient excludes \(D_7\) itself, whereas at conductor nine the primitive action is excluded and the scalar \(-1\) can remain unless the intermediate quotient is also controlled.

The index-four lower bound on a proper local order at two is also correct. Its residue image has to be \(\mathbf F_2\), since the only subfields of \(\mathbf F_8\) are \(\mathbf F_2,\mathbf F_8\), and a full image gives the full order by Nakayama.

## 2. Canonical ratios and the double-cover obstruction

The reflection-invariant holomorphic two-forms on the resolved closure have dimension one. There is no trivial constituent, and every nontrivial two-dimensional dihedral constituent contributes a one-dimensional reflection-fixed space. Consequently exactly one such constituent occurs; one-dimensional sign summands do not affect this assertion.

For \(n=7\) the form ratio, invariant functions and canonical factorization check:

\[
y=\frac{\alpha}{\beta},\qquad
u=y+y^{-1},\qquad z=y^7+y^{-7},
\]
\[
\alpha=\frac{y^4}{1+y^7}\eta,\qquad
\beta=\frac{y^3}{1+y^7}\eta,\qquad
\omega_S=\frac{\eta}{u^3-u^2-2u+1}.
\]

Nonconstancy follows from the different characters. No nonidentity rotation fixes \(y\); a reflection fixing it would force \(y^2\) constant. Thus the stated generation of the two function fields follows from the stabilizer calculation, without a connected-pencil assumption.

The local valuation formulas are correct. At \(-2\), the double branches contribute
\[
ea+e-1-em/2;
\]
at infinity they contribute
\[
ea+e-1+3m/\gcd(7,m).
\]
The simple branch at either finite special value is important. In particular the stated lower bounds allow precisely the possibility of exceptional zeros on a resolution. For conductor nine the same calculation works with \(4\) in place of \(3\), retaining \(e=9/\gcd(9,m)\).

### Canonical-ring exclusion

The double-cover argument is sound under its stated hypotheses. In particular it should not be applied to a singular branch model with noncanonical double-cover singularities.

Here is a way of keeping the representation argument precise.

Write \(R_0=R(S,L)\). Then
\[
R(W,K_W)=R_0[w]/(w^2-F),\qquad \deg w=1,
\]
and the canonical action of the reflection is \((-1)^d\) on \(R_{0,d}\), with \(w\) invariant.

The bound on relations of \(R_0\) follows from the regular sequence of three degree-one sections described in the manuscript. On the smooth connected canonical curve section, a base-point-free canonical pencil has Artinian quotient vanishing in degrees at least four by Koszul and Serre duality. The lifted quotient basis consequently gives a free module basis in degrees at most three over the three-variable polynomial subring. Its multiplication table presents the ring in relation degrees at most six.

The spaces of indecomposables above degree one and of minimal relations in degree \(d\) have scalar reflection \((-1)^d\). A representation of an odd dihedral group with scalar reflection has trivial rotation. The unique nontrivial rotation pair in degree one must be faithful, since otherwise a nonidentity rotation would act trivially on the canonical ring and therefore on the function field.

**Clarification:** in §2, line 51, replace “choose invariant relation lifts” by “choose rotation-invariant, reflection-equivariant relation lifts.” An odd-degree sign relation need not itself be fixed by the reflection. Averaging over rotations and splitting the representations equivariantly gives exactly the lifts needed. Every monomial of degree less than \(n\) in the resulting relations then has equal exponents in the two primitive-weight variables. The inverse torus scaling descends and contradicts finiteness of automorphisms of the canonical model.

This is a wording correction, not a failure of the obstruction.

## 3. Verification of the quartics and the canonical model

Put \(d=3,4\) respectively. The elementary identities are
\[
sR_d(s,1)^2=D_{2d+1}(s-2)+2.
\]
They follow equally from
\[
(U+V)R_d((U+V)^2,UV)=U^{2d+1}+V^{2d+1}.
\]

Writing \(t=sb^2\) and \(\lambda=c,1\), the equation gives
\[
sR_d(s,1)^2=\frac{t(t+g)^2}{\lambda^2},
\qquad
b=-\frac{\lambda R_d(s,1)}{t+g}.
\]
No quadratic ambiguity remains.

The disjointness argument is valid. The Galois extension \(k(x)/k(f)\) has degree \(2n\). The degree-three extension defined by \(t(t+g)^2/\lambda^2=f\) is automatically disjoint at seven. At nine, a nontrivial intersection would imply containment of that degree-three extension in the dihedral extension. This contradicts its branch value
\[
-\frac{4g^3}{27\lambda^2}
\]
outside \(0,4,\infty\). The argument works in particular for the two explicit members used below.

For nine, the intermediate field really is rational:
\[
v=s(s-3)^2,\quad q=\frac{t+g}{v-3},
\qquad
v=tq^2,\quad t(q^3-1)=g+3q.
\]
It is the degree-three intermediate field because the outer Dickson map is \(D_3\) and the base change is disjoint. This removes the imprimitive character, as required in [van Geemen–Schütt, §5.6](https://arxiv.org/html/2310.05196#S5.SS6).

The neighbor equation and the differential computation also check. In particular
\[
dt\wedge dc
=-\lambda b(R_d+2sR_d')\Omega
=\frac{\lambda^2f'(s)}{t+g}\Omega,
\]
hence
\[
\Omega=
\frac{x-x^{-1}}{n(x^n-x^{-n})}
\,\frac{t+g}{\lambda^2}dt\wedge dc.
\]
The canonical ratio is \(-x^2\), not \(x\). The scalar relating the two base forms is \(-1/7\) at seven and \(1/9\) at nine with the displayed conventions.

There is also a quick reason these maps cannot be morphisms to a smooth projective plane with the stated degree: the pullback of a line under such a morphism would have odd self-intersection \(7\) or \(9\) in the even K3 lattice.

### The equivariant deformation obstruction

The normal-closure hypersurface
\[
M_7:\ W^3+WG(C,UV)+C(U^7+V^7)=0
\]
in \(\mathbf P(1,1,2,3)\) is the correct model. The open \(U+V\ne0\) is the indicated quadratic cover; on its complement the derivative tests in the manuscript exclude singularities of the affine cone for general coefficients. At the \(C\)-vertex the local surface is an \(A_1\), since \(W\) is eliminated and the residual action is scalar \(-1\) on \(U,V\).

Adjunction gives
\[
K=\mathcal O(2),\quad K^2=6,\quad p_g=4,\quad q=0.
\]
The canonical image is the quadric cone and the degree is three. The same statements hold for \(M_9\) with last term \(U^9+V^9\).

The representation calculation is particularly effective. If \(V_i\) denotes the two-dimensional dihedral representation of weights \(\pm i\), then
\[
H^0(K)=V_2\oplus 2\,\mathrm{sign},
\qquad
H^0(2K)=3\,\mathbf1\oplus 2V_2\oplus V_4\oplus V_1.
\]
The residue character is essential in the first equality. The invariant dimensions of the symmetric square and target of multiplication are four and three. Thus a quadratic relation persists in a small smooth equivariant deformation. The canonical map remains base-point-free, and its image cannot have dimension one because \(K^2=6\). Its degree over the quadric must be three.

A smooth quadric is impossible: the pullback \(F\) of a ruling would have \(F^2=0\), \(KF=3\), contrary to adjunction parity.

The classification invoked in the manuscript applies here: see [Bauer–Catanese–Pignatelli, introduction, Remark 1.1, Lemmas 2.4–2.6](https://pignatelli.maths.unitn.it/papers/k26pg4.pdf#page=5). To make the section-ring consequence explicit, Lemma 2.6 gives the birational nonic model and Lemma 2.4 gives exactly the Hilbert function of
\[
\frac{1-t^9}{(1-t)^2(1-t^2)(1-t^3)}.
\]
The subring generated by the indicated four sections therefore exhausts the semicanonical ring.

The linearization argument is valid because the ruling Weil class is intrinsic, the sheaf's scalar automorphisms are detected on the degree-one space, and squaring permutes the odd-order rotation roots. The reflection sign on \(C\) is forced by the trace on \(H^0(K)\). The sign of \(W\) can be adjusted by the indicated degree character.

The invariant nonics at seven are exactly
\[
aW^3+WG(C,UV)+(bC+dUV)(U^7+V^7).
\]
At nine they are exactly
\[
aW^3+WG(C,UV)+b(U^9+V^9).
\]
The coefficient of \(W^3\) cannot vanish for a base-point-free canonical model. The coordinate normalizations and residual dimensions therefore give the claimed deformation bound. The argument is local in smooth equivariant deformation of the specified resolution, not a classification of all possible dihedral K3 coverings.

## 4. Independent parameter-rank calculations

I obtain the following **integer determinants** for exactly the rows and columns listed in §4, in the listed order:

| Family | Determinant | Check |
|---|---:|---:|
| \(X_7\) | \(59\,295\,096\) | \(1\bmod5\) |
| \(X_9\) | \(38\,263\,752\) | \(2\bmod7\) |

For \(X_7\), the two identical two-by-two blocks after eliminating the singleton columns have determinant \(14\); the three-by-three block is
\[
\begin{pmatrix}
14&14&-21\\
3&1&-7\\
-14&-7&28
\end{pmatrix}
\]
of determinant \(49\). The remaining factors give \(49\cdot14^3\cdot147\cdot3\).

For \(X_9\), first expand
\[
R_4=A^4-9A^3D+27A^2D^2-30AD^3+9D^4.
\]
The two nontrivial two-by-two determinants remaining after singleton eliminations are \(486\) and \(27\); the full determinant is \(3\cdot9\cdot4\cdot27\cdot486\cdot27\).

Thus the characteristic-zero lower bounds on period ranks do not rely on smoothness of the auxiliary reductions.

The rank bounds in the opposite direction follow respectively from the effective rescaling at seven and the affine coordinate group on \(C/D\) at nine. Local Torelli plus recovery of the complete quartic embedding from its marked hyperplane class justifies passing from coordinate-orbit estimates to the period map. The dimensions are exactly three and two.

For statements about a *fixed* generic transcendental space, take the flat line-lattice complement on a marked open and project the relative incidence to it on both sides. Its class is flat after shrinking. Once the generic rank has been established, the polynomial identities hold on this whole fixed space, including on special periods, by flatness. This avoids treating the actual transcendental lattice itself as a local system across Picard jumps.

For algebraic rather than merely locally analytic “very general” statements, one can use [Cattani–Deligne–Kaplan](https://arxiv.org/abs/alg-geom/9402009) on the resulting weight-zero tensor variations. The period bounds used in §6 are the standard bounds in [van Geemen–Schütt, §§2.3–2.6](https://arxiv.org/html/2310.05196#S2.SS3).

## 5. Conductor seven: independent count and exact endomorphism field

Take \(G=C^3+D^3\).

The smoothness argument modulo two is correct, including geometrically. Here is an independent count which does not enumerate the manuscript's three-dimensional affine chart.

Work with \(q=2^j\). On \(C=0\) there are \(2q+1\) points. On \(C=1,B=0\) there are
\[
1+3(q-1)[3\mid j].
\]
For \(C=1,B\ne0\), put \(B=t^2,D=d,A=X+d\), with \(t\ne0\). The equation becomes
\[
X^3+(d+t^3)^2X+t^6d+(1+t^2)d^3+t^2=0.
\]
For \(d=t^3\), count the solutions of \(X^3=t^2(t^9+1)\). Otherwise put
\[
k=\frac d{d+t^3},\qquad x=\frac X{d+t^3}.
\]
The equation is
\[
x^3+x=k+t^2k^3+t^{-7}(1+k)^3,\qquad k\ne1.
\]
Precompute the histogram of \(x^3+x\), and sum it over \(t\ne0,k\ne1\). Frobenius orbits of \(t\) can be used to shorten the count.

I independently evaluated this formula in the indicated finite fields. The contributions are:

| \(j\) | \(C=0\) | \(C=1,B=0\) | \(d=t^3\) | \(k=0\) | Other \(k\) | Total |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 1 | 1 | 0 | 0 | 7 |
| 2 | 9 | 1 | 3 | 2 | 6 | 21 |
| 3 | 17 | 22 | 7 | 21 | 42 | 109 |
| 4 | 33 | 1 | 15 | 14 | 210 | 273 |
| 5 | 65 | 1 | 31 | 30 | 930 | 1057 |
| 6 | 129 | 190 | 63 | 35 | 3792 | 4209 |
| 7 | 257 | 1 | 127 | 126 | 16002 | 16513 |
| 8 | 513 | 1 | 255 | 254 | 64770 | 65793 |
| 9 | 1025 | 1534 | 511 | 525 | 261942 | 265537 |

The line trace is \(1+3[3\mid j]\). The resulting twisted traces on the eighteen-space are
\[
0,0,\frac32,0,0,-\frac94,0,0,\frac{21}8.
\]
Newton and reciprocity give exactly
\[
\det(1-zF)=\frac12P(z^3),\qquad
P(X)=2X^6-X^5+X^4-X^3+X^2-X+2.
\]

There is a much shorter exclusion of roots of unity than the cyclotomic remainder table. Set \(u=X+X^{-1}\). Then
\[
X^{-3}P(X)=2u^3-u^2-5u+1.
\]
This primitive cubic is irreducible by the rational-root test, and is not monic. Its roots are not algebraic integers. But \(X+X^{-1}\) is an algebraic integer whenever \(X\) is a root of unity. This proves the required exclusion.

The specialization argument thus proves \(\rho=4\) without the Tate conjecture. The only possible proper saturation index is three, and the resulting discriminant group of order three is incompatible with the integral self-adjoint action, since \(m_7\) has no root modulo three. Consequently the integral lattice is exactly as claimed.

### Strengthening: the explicit member has full endomorphism field \(E_7\)

Let \(F=\operatorname{End}_{\rm HS}T\). A proper totally real enlargement of the cubic field would have degree six or eighteen. Degree eighteen is impossible from the active plane. Degree six would leave \(T\) of odd relative dimension three. The finite-index commutation of the Hodge endomorphism field with the \(\ell\)-adic Galois representation of a K3 over a number field implies that a power of twisted Frobenius preserves the three-dimensional orthogonal blocks. Squaring if necessary gives an eigenvalue one. This contradicts the polynomial above.

For this argument use the commutation assertion in [Charles, §2.2, pp. 7–8](https://msp.org/ant/2014/8-1/ant-v8-n1-p01-p.pdf#page=9), or the K3 Mumford–Tate theorem there. Do **not** apply his specialization Theorem 1(2) directly at characteristic two.

The CM possibility can also be excluded, by the following useful arithmetic observation.

**CM observation.** For a K3 over \(\mathbf Q\) whose full Hodge endomorphism field \(F\) is CM, view \(F\) inside \(\mathbf C\) through its faithful action on \(H^{2,0}\). Then \(F/\mathbf Q\) is Galois, is unramified at good primes, and a nonzero trace of the \(j\)-th power of twisted Frobenius on \(T\) implies that its restriction to \(F\) has \(j\)-th power the identity.

Indeed the norm-one elements of \(F\) are Hodge isometries, so are algebraic by [Buskin's theorem](https://arxiv.org/abs/1510.02852), after extension by the identity on the algebraic part. Their rational span is the full CM field: differentiating the rational Cayley family \((1+tz)/(1-tz)\) for skew \(z\) proves that the span contains the skew subspace, and products supply the real subfield. Such cycles may be specialized to \(\overline{\mathbf Q}\) without changing their cohomology classes, using connected Hilbert-scheme families. Conjugation acts on their de Rham eigenvalues on the rationally defined holomorphic line by the corresponding field automorphism. Faithfulness on that line gives both Galois stability of the embedded field and compatibility with conjugation in étale cohomology. Good-reduction inertia consequently acts trivially on \(F\). A nonidentity field automorphism permutes the embedding blocks without a fixed block, hence has trace zero on the corresponding semilinear representation.

Now a CM field of degree six or eighteen which is Galois has an imaginary quadratic subfield: a Sylow three-subgroup has index two, and complex conjugation of order two does not belong to it. Write the subfield as \(\mathbf Q(\sqrt{-d})\). The rational cup form is a trace of a Hermitian form of rank nine over that field, hence has determinant square class \(d^9=d\). The determinant of \(T\) has class \(3\), so this quadratic field must be \(\mathbf Q(\sqrt{-3})\).

But two is inert in this quadratic field, whereas the third twisted Frobenius trace is \(3/2\ne0\). The CM observation gives a contradiction.

Thus for the explicit quartic itself,
\[
\boxed{\operatorname{End}_{\rm HS}T=E_7,\qquad
\rho=4,\qquad |\det\operatorname{NS}|=27.}
\]
In particular rational HC holds for its square, with its nonscalar action supplied by the actual incidence.

## 6. Conductor nine: integral saturation and a new explicit member

The line construction and incidence matrix in §6 are correct. In a plane \(B=\epsilon(3D-A)\) the residual equation after removing \(A-3D\) is
\[
-3D^3-\epsilon G(C,D).
\]
The intersection claims hold when the three residual cubics have simple roots.

There is a convenient integral normal form for the line lattice at **both** conductors. Use \(e,F,u_i,v_i\) as in the manuscript, with \(r=1\) residual pair at seven and \(r=4\) at nine. Set
\[
e'=e+\sum_{i=1}^r(u_i+v_i)-\frac{r-1}{3}F.
\]
This is an integral triangular basis change in both cases, and
\[
(e')^2=F^2=0,\quad e'F=3,\quad
e'u_i=e'v_i=Fu_i=Fv_i=0.
\]
Hence the generated line lattices are
\[
\boxed{
N_7=U(3)\perp A_2(-1),\qquad
N_9=U(3)\perp A_2(-1)^4.
}
\]
Their discriminant groups are respectively \((\mathbf Z/3)^3\) and \((\mathbf Z/3)^6\).

The saturation proof at nine works. The linear system through the line gives exactly two sections of \(F\), and the Riemann–Roch argument proves its primitivity. In the reduction modulo three of a prospective divisible class, pairing with the root pairs gives \(r_i+s_i=-a\). Cycling one moving triple and subtracting gives
\[
a(u_i-v_i)+s_i F\pmod3.
\]
Its square after division by three has fractional part \(-2a^2/3\), forcing \(a=0\). Primitivity of \(F\) then kills the moving coefficients, and the same square test followed by primitivity kills the remaining fixed-triple and fibre coefficients.

Independent triple monodromy can be obtained on a general additive-constant line of cubics. Its six simple branch values are distinct, and removing the other singular-surface parameters does not remove the local loops giving these permutations. The saturation subgroup is a local-system invariant, not an assertion of constant Picard rank.

### A rational quartic with exact rank and field

Take
\[
\boxed{G(C,D)=C^3-3CD^2-2D^3.}
\]

Reduction modulo two gives \(G=C^3+CD^2\) and
\[
R_4=A^4+A^3D+A^2D^2+D^4.
\]
At a proposed singular point with \(B\ne0\), the \(C\)-derivative forces \(C=D\). Then \(G=0\), the \(B\)-derivative forces \(A=0\), and the \(A\)-derivative is \(B^3\ne0\). On \(B=0\) use the simple binary roots and the nonzero \(B\)-derivative at the common vertex. This proves good reduction at two.

In fact there is good reduction at every prime outside \(3,37\). For an odd prime different from three, the only additional case to check is \(B,D\ne0\), where we use \(D=1\). At a singularity,
\[
g'=0,\quad g=-3sb^2,\quad
R_4=2sb^3,\quad R_4+2sR_4'=0.
\]
Here \(s\) and \(R_4\) cannot vanish. By the derivative of the Dickson identity, \(sR_4^2=4\), whence \(g^3=-27\). But the two critical values of \(g=c^3-3c-2\) are \(0,-4\). Neither can have cube \(-27\) outside \(3,37\). The omitted \(D=0\) chart is immediate from the \(C,B,A\) derivatives.

For an independent point count put
\[
H_q(y)=\#\{c:c^3-3c-2=y\},\quad
K_q(y)=\#\{c:c^3=y\},
\]
and let \(r_q\) count the roots of \(R_4(a,1)\) in \(\mathbf F_q\). The total is
\[
N_q=
1+\sum_a K_q(-a^4-a)
+q r_q+
\sum_{a,\ b\ne0}H_q(-R_4(a,1)/b-ab^2).
\]
The first two terms count the plane \(D=0\). The line-space trace is
\[
r_q+\sum_{\epsilon^3=1}H_q(-3/\epsilon)-\#\mu_3(\mathbf F_q).
\]

I evaluated these finite sums independently:

| \(q\) | \(D=0\) | \(D=1,B=0\) | \(D=1,B\ne0\) | \(N_q\) | Line trace |
|---:|---:|---:|---:|---:|---:|
| 2 | 3 | 2 | 0 | 5 | 0 |
| 4 | 5 | 4 | 8 | 17 | 0 |
| 8 | 9 | 32 | 48 | 89 | 6 |
| 16 | 17 | 16 | 288 | 321 | 4 |
| 32 | 33 | 32 | 960 | 1025 | 0 |
| 64 | 113 | 256 | 4112 | 4481 | 6 |
| 19 | 14 | 76 | 328 | 418 | 5 |

The twisted traces on the twelve-space over the first six extensions of \(\mathbf F_2\) are
\[
0,0,-3,0,0,0.
\]
Newton and orthogonality yield
\[
\det(1-zF)=1+z^3+\tfrac12z^6+z^9+z^{12}.
\]
For the reciprocal quartic \(2X^4+2X^3+X^2+2X+2\), division by \(X^2\) gives the irreducible nonmonic polynomial
\[
2u^2+2u-3,\qquad u=X+X^{-1}.
\]
Again there are no roots of unity. Thus the geometric Picard number is exactly ten and the saturation proof gives absolute discriminant \(729\).

For the exact endomorphism field, a larger totally real field would leave relative dimension at most two, impossible by [van Geemen–Schütt, Lemma 2.5](https://arxiv.org/html/2310.05196#S2.SS5). A CM enlargement would have degree six or twelve, and by the CM observation would be Galois over \(\mathbf Q\). It must contain a quadratic subfield: in degree six this is immediate; in degree twelve the totally real Galois subfield has degree six and contains the cyclic cubic field, so its Galois group has a quotient of order three with central kernel of order two, and is cyclic of order six.

Any such quadratic subfield is unramified outside \(3,37\). Its only possible fundamental discriminants are
\[
-3,\quad 37,\quad -111.
\]
The nonzero third trace at two forces two to split in the quadratic subfield, leaving only \(-111\). But \(19\) is inert in this field, whereas the nontrivial Frobenius trace at \(19\) is
\[
418-1-19^2-5\cdot19=-39\ne0.
\]
This contradicts the CM observation.

Consequently this second explicit member satisfies
\[
\boxed{\operatorname{End}_{\rm HS}T=E_9,\qquad
\rho=10,\qquad |\det\operatorname{NS}|=729.}
\]
It provides an alternative proof of the very general Picard number in §6 as well.

## 7. The actual rational forms over \(E_7,E_9\)

The quadratic spaces can be determined more precisely than their rational discriminants. Let \(\Psi_n\) be the form over \(E_n\) obtained from trace duality with the self-adjoint incidence action. Label the active embedding by the holomorphic two-form.

Choose a unit \(w_n\) with signs \((+,-,-)\) at the active and two compact places. One may take \(w_7=2\cos(2\pi/7)\) after labelling, and the appropriate negative conjugate of \(2\cos(2\pi/9)\) at nine. Define
\[
D_n=\langle w_n,w_n,-1,-1\rangle_{E_n}.
\]
Then
\[
\boxed{\Psi_7\simeq D_7\perp\langle-2,-6\rangle,\qquad
\Psi_9\simeq D_9.}
\]
Here \(D_n\) in this display denotes a quadratic form, not the dihedral group.

### Proof

The integral incidences give actions of the full cyclotomic real integer rings. Both rings have class number one by Minkowski: the bounds are \(14/9\) and \(2\), with two inert in the latter case. Their totally positive units are squares. Indeed the signatures of the conjugate cyclotomic units and \(-1\) generate all sign vectors; the unit group modulo squares has size eight.

Thus the transcendental lattice is free over the appropriate integer ring. For an integral field basis and a module basis,
\[
\det q=\Delta_E^{\,m}N_{E/\mathbf Q}(\det\Psi).
\]
Away from the field discriminant and the transcendental discriminant the form over the integer ring is perfect. Therefore its determinant has no valuations there. At seven the norm of the determinant is \(3^3/7^{12}\), and at nine it is \(3^{-10}\). The prime three is inert in \(E_7\), and the primes dividing the conductors are totally ramified. Positivity of the determinant at the real places and the unit calculation give
\[
\det\Psi_7=3,\qquad \det\Psi_9=1
\]
modulo field squares.

The forms \(D_n\) are hyperbolic at every finite place. At odd finite places this follows from unimodularity and square determinant in dimension four. At two there is a unique place, and reciprocity finishes the comparison with two hyperbolic planes: the relative real signs differ at exactly two places.

At odd places away from \(3,7\), the required comparison for \(\Psi_7\) now follows from the unimodular classification. At three and seven, every square class of the local cubic extension comes from the underlying rational local field, by odd-degree injectivity and equality of the four-element square-class groups. Moreover the unweighted trace forms of both cubic number fields are \(I_3\) over \(\mathbf Q\):

* At seven the conjugates of \(\theta\) have trace Gram matrix \(7I-2J\), which is the Gram matrix of \((2,-1,0),(0,2,-1),(-1,0,2)\).
* At nine the power basis diagonalizes to \(\langle3,6,9/2\rangle\simeq\langle3,6,2\rangle\), realized by \((1,1,1),(1,1,-2),(1,-1,0)\).

Consequently local trace on descended forms multiplies the Witt class by three, an injective operation at these odd primes.

The rational K3 lattice is locally hyperbolic at odd primes. The rational line lattices computed in §6 give the required Witt classes for their complements:
\[
[T_7]=-[\langle-2,-6\rangle],\qquad
[T_9]=-4[\langle-2,-6\rangle]=0
\]
there. These agree with the traces of the proposed forms, since the Witt groups of the odd local fields are killed by four. Injectivity settles the remaining odd primes. At two use reciprocity over each cubic field, since signatures and all other invariants already agree.

This proves the two asserted forms by Hasse–Minkowski. The underlying quadratic-form formalism agrees with [Bayer-Fluckiger–van Geemen–Schütt, §§2–6](https://arxiv.org/html/2401.04072).

In particular the conductor-nine ordinary quartic has the **same rational cubic type** as the maximal elliptic conductor-nine donor, not just the same underlying rational quadratic form. Compare the independently calculated type in [Saller, Corollary 10.2](https://zenodo.org/records/23606970). The derivation above does not depend on that preprint or on any claims about powers of K3 surfaces.

## 8. Degree-four comparison and limits of the degree-two obstruction

The manuscript's obstruction at three is correct. Cancelling a square-two direction in the rational line lattice leaves
\[
\langle-2,-2,-6\rangle.
\]
Over \(\mathbf Q_3\) this is anisotropic: reduction of \(x^2+y^2+3z^2=0\) forces both unit-block coordinates divisible by three, and then forces the last one divisible by three. A trace of an \(E_{7,3}\)-line is isotropic, by removing a rational power of three and using the unimodular ternary form over the residue field followed by Hensel.

Thus **no degree-two marking with a self-adjoint \(E_7\)-action on the entire primitive 21-space can contain the full ordinary quartic donor**. This obstruction does not require the proposed isometry to respect the action initially if its image is required to be an \(E\)-subspace.

### The degree-four marking of IX.32b

There is a positive comparison at square four:
\[
\boxed{\Phi_{\rm IX.32b}\simeq \Psi_7\perp\langle-3\rangle.}
\]
This holds for both root forms in IX.32b, using the signatures and determinant/unimodularity calculations of IX.26b.

Indeed the proposed right side has determinant \(-1\) modulo squares and the required real signatures. At odd places outside three it is unimodular, hence of local type \(3\mathbb H+\langle1\rangle\). At three the final ternary part
\[
\langle -2,-6,-3\rangle
\]
is a hyperbolic plane plus \(\langle1\rangle\), since \(-2\) is square locally. The IX.32b form also has this local type at all odd primes by its unimodular root form of determinant minus a square. Reciprocity deals with the unique dyadic place. Therefore the forms agree over \(E_7\).

This places the ordinary quartic family in the same **rational degree-four cubic marking** as the proposed rank-21 constructions. It does not say that either of their one-dimensional period images contains or intersects this three-dimensional family, nor that a cycle extends off an extra-Picard locus.

### Unmarked degree-two transfer

If one drops the requirement that the entire primitive space carry the fixed cubic action, the conclusion is quite different.

Since \(N_{7,\mathbf Q}\) contains a hyperbolic plane, it represents \(2\). Choose such a vector, identify it rationally with a fixed primitive square-two vector \(h\) of the K3 lattice by Witt extension, and transport the donor periods. Rational orthogonal motions of \(h^\perp\) approximate any required real motion, so a small donor germ can be placed in an ample period chart. Period realization and [Buskin's theorem](https://arxiv.org/abs/1510.02852) transfer the entire transcendental action.

This gives genuine degree-two polarized three-dimensional germs with very general Picard number four and endomorphism field \(E_7\). Their algebraic complementary three-space is not an \(E_7\)-line. This distinction must be maintained when interpreting the obstruction.

## 9. Additional marked Picard loci at conductor nine

Here the ordinary donor has a full period open in a rank-four-over-\(E_9\) space. The standard isometric transfer applies without a similarity.

For a fixed degree-two target form \(\Phi\) of \(E_9\)-rank seven, the form \(\Phi\perp(-\Psi_9)\) has dimension eleven. At every finite place its anisotropic part has odd dimension at most three, so its Witt index is at least four. The real indices are also at least four. Successive Hasse–Minkowski gives a global isotropic four-plane, whose two projections are injective because the global forms are anisotropic at a compact real place. Its graph yields a common rank-four subform.

By Witt extension and weak approximation one can arrange the active real graph arbitrarily close to any desired graph of the same signatures. Thus full rank-four orthogonal sections, of complex dimension two, approach every point in every target marking.

At every realized period of such a section the full prescribed cubic action on the primitive space is algebraic. To see this, move its image period by a rational donor orthogonal motion into the genuine geometric period open. Extend the isometry by Witt to the full rational K3 lattices and apply Buskin. The remaining rational \((1,1)\)-space is corrected by divisor products. This preserves the conclusion at Picard jumps.

The exact unmarked embedding tests are especially simple with the form of §7:

* E-rank four: the input must have square determinant and be hyperbolic at every finite place.
* E-rank three: the input ternary form must be isotropic at every finite place.
* E-rank two: there is no further condition.

The rank-three criterion follows because every ternary subspace of a split four-space is isotropic and, conversely, \(\mathbb H+\langle b\rangle\) embeds in \(\mathbb H^2\). The binary assertion follows from embedding \(B\) into \(B\perp(-B)\). The prescribed real signatures are understood.

The rank-two cases are CM. In ranks three and four the full endomorphism field is either the given cubic or CM, since a larger totally real field would leave relative dimension at most two. Consequently these transfers give HC for the square at **every** realized member, not only very generally.

In addition every fixed admissible binary centre in the target lies on such sections, and their union through that centre is dense: extend its isometric embedding using the orthogonal complements and apply the relative approximation argument. A real positive plane together with the fixed two-space spans dimension at most four.

## 10. New marked conductor-seven loci outside the weighted donor

The ordinary sevenfold donor fills a smooth three-dimensional germ \(Y\) of a four-dimensional type-IV period domain. It is not legitimate to apply the full-open transfer theorem directly. However, **transverse linear sections of its actual geometric period image** give additional loci.

Let \(\Psi=\Psi_7\), and let \(\Phi\) be any degree-two target of \(E_7\)-rank seven.

### A local type excluded by the weighted source

At the unique place \(v\mid7\),
\[
\Phi_v\simeq3\mathbb H+\langle2\rangle,\qquad
\Psi_v\simeq3\mathbb H,
\]
whereas the weighted septic of IX.21 has
\[
\Psi_{\mathrm w,v}\simeq2\mathbb H+\langle-1,-7\rangle.
\]
For \(\Psi_v\) this also follows immediately from §7 since \(-3\) is square at seven. The other two forms follow from local trace descent, as in the Witt comparison of IX.21.

Choose a prospective common five-space of local type
\[
B_{5,v}=2\mathbb H+\langle1\rangle .
\]
It embeds in both \(\Phi_v,\Psi_v\), but not in \(\Psi_{\mathrm w,v}\). Indeed the latter would require \(\langle-1,-7\rangle\) to represent \(1\). The two possible term valuations have opposite parity because \(v(7)=3\); reduction would require \(-1\) square in the residue field.

Globally, \(\Phi\perp(-\Psi)\) has dimension thirteen and Witt index at least five everywhere by the same local bound as in IX.21. Choose a global isotropic five-plane and move it by rational orthogonal transformations approximating simultaneously the desired active real graph and the specified local graph at seven. This is legitimate by Witt extension and approximation by products of reflections, padding the reflection products by cancelling pairs and adjusting determinant on the residual complement when needed.

The resulting common global form \(B_5\) has the required active signature \((2,3)\) and cannot embed in the weighted donor.

There is a similar common four-space inside it with local type
\[
B_{4,v}=\mathbb H+\langle1,7\rangle.
\]
Choose this local subspace inside \(B_{5,v}\) and approximate a basis globally, with the active signature \((2,2)\). It cannot embed in the weighted donor because
\[
\Psi_{\mathrm w,v}\perp(-B_{4,v})
\simeq3\mathbb H+\langle-1,-7,-1,-7\rangle,
\]
and the quaternary remainder is anisotropic by the two anisotropic residue blocks of opposite valuation parity.

### Why the geometric intersections have the asserted generic rank

For completeness, the transversality argument needs a small extra point: an intersection of the expected dimension must not automatically be another rational Noether–Lefschetz section.

Let \(U\) be the rank-six donor space and \(Y\subset D(U)\) a smooth hypersurface germ of periods with very general transcendental space \(U\). Let \(k=5\) or \(4\), and suppose a fixed \(E_7\)-form \(B_k\) embeds isometrically in \(U\).

At a period plane \(P\), put \(N=P^\perp\) in the active real six-space, of real dimension four. After choosing a local generator of the period line, the domain tangent is \(N_{\mathbf C}\). Let \(\nu\) be a complex normal to \(Y\).

If \(\nu\) is not projectively real at some point, choose a real subspace \(R\subset N\) of dimension \(6-k\) such that the images of \(\operatorname{Re}\nu,\operatorname{Im}\nu\) remain independent modulo \(R\). The real \(k\)-space \(R^\perp\) then cuts \(Y\) transversely, and the resulting tangent hyperplane within its smaller period domain is not the complexification of a real hyperplane. Consequently the intersection cannot be contained in an additional rational period hyperplane. These properties persist under small perturbations.

There is also a direct argument for the exceptional case in which the normal is projectively real everywhere. Locally choose a real unit normal \(n\). For a holomorphic period lift \(\omega\), the relations
\[
(n,\omega)=(n,\partial\omega)=0
\]
and their conjugates imply, on differentiation, that \(\bar\partial n\) is perpendicular to the period plane, the whole tangent hyperplane and \(n\) itself. Hence \(\bar\partial n=0\), and reality makes \(n\) constant. Thus \(Y\) is open in a fixed real hyperplane section.

That hyperplane cannot be \(E_7\)-rational, by the very general rank eighteen. Let \(C\) be the smallest \(E_7\)-defined real subspace containing \(n\); its dimension \(t\) is at least two. A general \(R\subset N\) of dimension one or two satisfies
\[
\dim(C\cap R)<t-1.
\]
In particular \(R+\mathbf R n\) cannot be \(E_7\)-defined when \(R\) is \(E_7\)-defined and close to this choice. The transverse intersection therefore cannot be contained in a further independent rational hyperplane: if it were, its real normal span \(R+\mathbf R n\) would be rational. Here one uses that an open of the smaller period quadric spans its underlying space.

In either case, rational orthogonal motions of the fixed embedding of \(B_k\) approximate the selected real embedding. The transverse intersection persists by the implicit function theorem, and countable hyperplane avoidance shows that its very general transcendental space has exactly \(E_7\)-rank \(k\).

This proves that the actual ordinary quartic donor supplies, in each such common quadratic type:

| Common \(E_7\)-rank | Dimension of transferred germ | Very general \(\rho\) |
|---:|---:|---:|
| 5 | 2 | 7 |
| 4 | 1 | 10 |

The germs can be moved densely in the relevant smaller period domain by its rational orthogonal group, and densely in the target by rational target orthogonal motions.

The same full-lattice Witt extension and Buskin argument transfers the incidence and corrects the algebraic complement. No algebraicity of a Hodge similarity or variation of an unknown Hodge class is used. All members satisfy HC for their squares by the small-relative-rank argument in §9.

For the rank-five type the very general full endomorphism field is precisely \(E_7\), by odd degree. For the indicated rank-four type a CM quadratic extension of \(E_7\) acting with relative rank two would force the \(E_7\)-determinant to be square, contrary to the local type \(\mathbb H+\langle1,7\rangle\). A rank-one CM extension gives only countably many periods. Thus here too the very general field is exactly \(E_7\).

These loci are genuinely additional to those obtained by the weighted source through the isometric embedding method of IX.21. They do not constitute full three-dimensional period opens in the new five-space: their dimension is two.

## 11. Recommended manuscript changes and boundary

1. Clarify the rotation-invariant relation lifts in §2.
2. Include the semicanonical Hilbert-series comparison when invoking the nonic classification.
3. Replace the cyclotomic remainder calculation by the irreducible nonmonic cubic test if a shorter finite-reduction proof is preferred.
4. State the integral decompositions \(U(3)\perp A_2(-1)^r\), which make the discriminant groups transparent.
5. Add the two exact-field arithmetic examples and the explicit \(E\)-forms as separate strengthenings.
6. Distinguish the marked degree-two obstruction, the unmarked degree-two transfer, and the degree-four comparison with IX.32b.
7. If adding the new conductor-seven lower-dimensional transferred loci, retain the transversality and generic-rank argument rather than treating the ordinary threefold image as an open period domain.

**Final assessment.** The stated results of the audited manuscript are correct. The ordinary quartics supply actual algebraic cubic multiplication in two explicitly verified rational examples and yield further geometric extra-Picard loci. The rank-one incidence obstruction and the rank-eighteen marked degree-two transfer obstruction remain intact. No argument here proves algebraicity at a degree-two Picard-one point.
