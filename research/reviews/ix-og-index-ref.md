# Referee note: the CM index, exceptional divisor, and twisted bundles

**Scope:** `ix-og-trial.md`, §§3, 5.2 and the existence assertions of §4.

## Verdict

The principal assertions in these sections are correct over \(\mathbf C\), subject to the stated finite exclusions on the prime. In particular, the lower index bound does **not** require the maximal Mumford–Tate group, an integral Hodge conjecture, or a standard conjecture. The upper bound has an independent proof using the indicated product of five K3 surfaces.

There are several useful strengthenings:

1. The congruence \(B\in p^3\operatorname{End}(V_{\mathbf Z_p})\) in §3.3 holds for **every** minimal-rank representative, even when its Brauer residue occupies only one split CM pair.
2. Complete splitting of \(p\) is unnecessary after excluding finitely many bad primes.
3. On the exceptional divisor there is an actual twisted bundle of rank \(p^4\) on the entire smooth ruling open \(D^\circ\), with projectively trivial ruling restrictions. This strengthens the generic index assertion.
4. A minimal bundle is geometrically polystable on the generic smooth support fibre, for a polarization defined over the base function field. This does not imply projective flatness.
5. The constructions can be made over a suitable number field after enlargement, for each fixed period and finite collection of prescriptions. There is no corresponding assertion for arbitrary Brauer classes over a fixed number field.

None of these results removes the ample-square error of §4.

## 1. CM splitting and the integral Brauer lift

Write \(n=p^m\), with \(m\ge1\); the original note takes \(m=1\). Let \(L=H^2(Y,\mathbf Z)\), \(M_{\mathbf Z}=\mathrm{NS}(Y)\) and \(F_{\mathbf Z}=M_{\mathbf Z}^{\perp}\).

After the finite exclusions in §3, there is an orthogonal decomposition into unimodular lattices
\[
L_{\mathbf Z_p}=M_{\mathbf Z_p}\perp F_{\mathbf Z_p}.
\]
Kummer comparison and the absence of \(p\)-torsion in \(H^3(Y,\mathbf Z)\) yield
\[
\operatorname{Br}(Y)[n]\simeq L/(M_{\mathbf Z}+nL)
\simeq F_{\mathbf Z}/nF_{\mathbf Z}.
\]
Here the second isomorphism uses the prime-to-\(p\) gluing index and is meant modulo \(n\), not as an assertion of an integral direct-sum decomposition at every prime.

Consequently an exact-period-\(n\) class admits an integral lift \(b\in F_{\mathbf Z}\) primitive modulo \(p\). A lift in the full lattice with primitive transcendental projection works equally well.

For a \(\mu_n\)-gerbe representing the lift, choose a smooth untwisting, with sign chosen so that
\[
z=b/n,\qquad A(G)=e^{-z}\operatorname{ch}(\widehat G)
\]
is of Hodge type in every degree. Indeed, the \(n\)-fold tensor of the algebraic twisted bundle descends, whereas the smooth line used for untwisting has \(n\)-th power an ordinary smooth line. The \(n\)-th power of the displayed character is thus algebraic, and taking its root with prescribed positive rank proves the statement. This extends additively to twisted algebraic K-classes.

In particular, with \(s=\operatorname{rk}G\),
\[
A_1=c_1(\widehat G)-sz\in M_{\mathbf Q},\qquad
u=c_1(\widehat G)/s=z+A_1/s.
\]
Thus the \(F\)-projection of \(u\) has the required denominator, independently of its algebraic projection.

[De Jong's proof of Gabber's theorem, Theorem 1.1](https://www.math.columbia.edu/~dejong/papers/2-gabber.pdf) applies because the schemes in question have ample line bundles. It supplies an Azumaya representative, equivalently a twisted bundle of some rank; it does not itself supply the minimal rank.

### The CM torus argument

The three conjugate \(E\)-planes of \(F\) become three orthogonal hyperbolic pairs after splitting. The Hodge circle rotates only the distinguished plane. Its algebraic Lie line and conjugates span the Lie algebra of the three-dimensional norm-one torus. Equivalently, a rational polynomial on \(V\) invariant under that circle is invariant under each of the three plane rotations after scalar extension.

For a rational Hodge class \(Z\) of degree \(2i\), this applies to the polynomial
\[
x\longmapsto \int_Y Zx^{10-i}
\]
and its polarization: the stabilizer of the polynomial is a rational algebraic subgroup containing the Hodge circle. A nonzero evaluation must balance the two weights of each pair separately. No action on the full cohomology ring has to be constructed.

One minor precision concerning §1: multiplication by \(a\in K^\times\) is a similitude of the **\(E\)-valued** form with multiplier \(N_{K/E}(a)\). It is generally not a similitude of its rational trace form unless that multiplier is rational. The norm-one subgroup does preserve the rational form, which is all that is needed.

### Complete splitting can be dispensed with

For a prime outside the fixed finite set, enlarge \(\mathbf Q_p\) to a finite unramified splitting field for the CM decomposition, with valuation ring \(\mathcal O\). The integral idempotents and unimodular hyperbolic pairs then exist over \(\mathcal O\). Primitivity of \(b\) persists under this faithfully flat extension. All the integral pairing tests can be performed there, and the resulting divisibilities descend to \(\mathbf Z_p\).

Thus the complete-splitting hypothesis is a convenient sufficient condition rather than an essential one. Retaining it in the original note is harmless.

## 2. Lower bound for the index

Choose a weight vector \(w\) in one of the pairs with
\[
q(z,w)=p^{-m}\cdot\text{unit}.
\]
Such a vector exists by unimodularity and primitivity. In
\[
\operatorname{ch}_5(\widehat G)=
\sum_{i=0}^5 A_i\,\frac{z^{5-i}}{(5-i)!},
\]
all the positive-degree \(A_i\) terms vanish when paired with \(w^5\): they have fewer than five available opposite weights. The OG10 Fujiki constant \(945=9!!\) gives the coefficient-one sum over pairings, and hence
\[
\int_Y\operatorname{ch}_5(\widehat G)w^5
=\frac{s}{5!}\int_Y z^5w^5
=sq(z,w)^5.
\]
The left side is integral at \(p>5\), since \(5!\operatorname{ch}_5\) is an integral polynomial in Chern classes. It follows that
\[
p^{5m}\mid s.
\]

This argument also proves the same divisibility for the rank of any topological K-class obeying the indicated twisted Hodge condition. In particular it is stronger than a calculation restricted to algebraic bundles.

The transfer from bundle ranks to the generic index in the note is necessary and correct. A simple module representing the division-algebra index at the generic point extends to a coherent module for a fixed Azumaya representative. Under Morita equivalence this gives a coherent twisted sheaf. The evaluation construction with a fixed twisted bundle resolves it in finitely many steps, because the underlying scheme is regular of dimension ten and the assertion can be checked after étale trivialization of the twist. Its rank is consequently an integral linear combination of locally free twisted ranks. The reverse divisibility follows at the generic point.

[Bottini–Huybrechts, Theorem B](https://arxiv.org/pdf/2512.15131) has additional generality and nonspeciality hypotheses. It is not an applicable black box at this CM point; the independent calculation above avoids that problem.

## 3. Upper bound and the support fibration

### The actual birational model

For \(v=(0,2h,2)\), any proper equal-reduced-polynomial factor of a semistable pure one-dimensional sheaf must have Euler characteristic strictly between \(0\) and \(2\), hence equal to \(1\). Its support class and complementary support class are effective with bounded degree. There are finitely many such classes: decompose into irreducible curves of bounded degree, use the lower bound \(-2\) for each irreducible curve's square, and use negative definiteness on the orthogonal of an ample class.

Avoid the resulting nontrivial hyperplanes and choose a primitive integral polarization in the complement. For the half-vector \((0,h,1)\) a proper equal-polynomial factor is already impossible by integrality of the Euler characteristic. These are genuine OLS triples in the sense of [Perego–Rapagnetta, Definition 1.5 and Theorems 1.6–1.7](https://arxiv.org/pdf/1008.0190).

The general smooth member of \(|2h|\) is a double cover of a smooth conic, of genus five. Its fibre consists of degree-six line bundles, because \(\chi=2\). No Picard-one assumption is needed for this smooth-fibre description.

The composition of tensoring by \(e^h\) and exchanging the degree-zero and degree-four Mukai coordinates takes
\[
(1,0,-1)\longmapsto(1,h,0)\longmapsto(0,h,1).
\]
It is an integral Mukai Hodge isometry. In particular it identifies a unimodular K3 \(H^2\)-summand inside the respective OLS lattices.

For a particularly direct justification of the extension to the resolved lattice, use [Perego–Rapagnetta, *Factoriality properties*, Theorem 3.4 and its proof, arXiv version](https://arxiv.org/pdf/1103.3957). Their lattice \(\Gamma_v\) adjoins the exceptional direction with the parity gluing determined by the discriminant group of \(v^\perp\). The Mukai isometry preserves precisely that gluing, so extends by carrying the exceptional generator to the exceptional generator. This produces an integral Hodge isometry of the resolutions.

[Onorati, Theorem 5.4 and the global Torelli corollary](https://arxiv.org/pdf/2002.04129) then give birationality. No identification of the Kähler cones is required for this purpose.

### The degree of the product cover is 480

The proposed rational map
\[
(S')^5\dashrightarrow R,\qquad
(x_1,\ldots,x_5)\longmapsto
(C,\mathcal O_C(2x_1+x_2+\cdots+x_5))
\]
is valid. On a general smooth \(C\), five general points impose independent conditions on its canonical sections, even though \(C\) is hyperelliptic. The weighted Abel map is generically étale there, since its differential scales the first evaluation column by \(2\).

One can remove the unspecified prime exclusion for the degree of this map. On a fixed smooth curve, identify the Picard torsors with its Jacobian by translations. The ordinary Abel map from \(C^5\) has degree \(5!\), since \(\operatorname{Sym}^5 C\to\operatorname{Pic}^5 C\) is birational. Weighting the first coordinate by \(2\) replaces its homology class by \([2]_*[C]=4[C]\) in degree two. The Pontryagin product consequently multiplies the degree by four. The incidence variety of five ordered points on a varying curve is birational to \((S')^5\) over the open where those points determine the curve uniquely. Therefore the total degree is
\[
4\cdot5!=480.
\]
It is prime to every \(p>5\).

The pullback of an unramified Brauer class extends across the indeterminacy locus of the rational map to the smooth product. Equivalently, extend its finite-coefficient Kummer class by purity, using the fact that a rational map from a normal variety to a proper one is defined in codimension one. The Künneth formula and \(H^1(S',\mathbf Z/n)=0\) identify the pullback as a sum of five surface classes.

The surface period-index theorem applies over the algebraically closed constant field; see also [Starr–de Jong, Theorem 1.0.2](https://www.math.columbia.edu/~dejong/papers/5-torsor.pdf). Tensoring representatives gives index dividing \(n^5\) on the product. For a finite extension of degree \(480\), the original index divides \(480\) times the extended index. As the original index is \(p\)-primary, this proves
\[
\boxed{\operatorname{ind}(\alpha)=n^5.}
\]

This proof is independent of [Huybrechts, Theorem 0.3](https://arxiv.org/pdf/2411.17604), which supplies a second upper bound after excluding a fixed integer. The unrestricted hyperkähler period-index conjecture should not be invoked: [Belmans–Hotchkiss, Theorem B](https://arxiv.org/pdf/2608.09436) gives genuine fourfold counterexamples.

## 4. Stronger integral filters

The argument in §3.3 works. The following formulation removes the exception concerning a Brauer residue supported on one pair, and makes the intermediate integrality assertions independent of the rank normalization.

Continue with \(A=e^{-z}\operatorname{ch}(\widehat G)\). We already know \(n^5\mid s\).

First pair \(\operatorname{ch}_5(\widehat G)\) with \(w^4y\), where \(y\in M_{\mathbf Z_p}\). The rank contribution is integral because \(nz\) is integral and \(n^5\mid s\). The terms of degree \(i\ge2\) vanish by weights. The only remaining contribution is
\[
q(z,w)^4q(A_1,y).
\]
Unimodularity gives
\[
A_1\in n^4 M_{\mathbf Z_p}.
\]
In particular \(c_1(\widehat G)\in n^4 L_{\mathbf Z_p}\) and, at minimal rank, \(nu\) is integral.

Write \(A_2=C(B)\), where \(B\) is rational, self-adjoint and Hodge. It preserves \(M\) and is a scalar \(\lambda_j\) on each CM plane \(F_j\). In the following tests both the rank and \(A_1\) contributions are integral by the divisibilities just proved.

For \(y\) integral in \(M\) or another CM pair, pairing with \(w^3y^2\) eliminates all \(A_i\) with \(i\ge3\). The \(A_2\)-term is
\[
q(z,w)^3\Bigl((\operatorname{tr}B+6\lambda_j)q(y)
+2q(By,y)\Bigr).
\]
This gives exactly the congruence of (8).

**Additional test.** Choose the opposite weight vector \(v\) in the same pair as \(w\), normalized by \(q(w,v)=1\). Pair instead with \(w^4v\). Again the terms of degree at least three vanish: the four copies of \(w\) have at most three available opposite weights, counting \(v\). For the degree-two term,
\[
\frac1{3!}\int_Y C(B)z^3w^4v
=4q(z,w)^3(\operatorname{tr}B+8\lambda_j).
\]
Indeed all four pairs in the eight-argument polarization of (1) contain one copy of \(w\); whichever pair is distinguished, \(B\) acts on that \(w\) by \(\lambda_j\). There are \(4!\) pairings before division by \(3!\).

As \(p>5\), this yields
\[
\operatorname{tr}B+8\lambda_j\in n^3\mathbf Z_p.
\]
Subtracting this times \(q(y)\) from (8) shows that
\[
2q((B-\lambda_j I)y,y)\in n^3\mathbf Z_p
\]
on all the other summands. Polarization and unimodularity therefore imply
\[
B-\lambda_j I\in n^3\operatorname{End}(L_{\mathbf Z_p}).
\]
Taking the trace and using the preceding congruence gives \(32\lambda_j\in n^3\mathbf Z_p\). Thus
\[
\boxed{B\in n^3\operatorname{End}(L_{\mathbf Z_p}).}
\]

This argument applies to \(A_2\) for every algebraic twisted K-class, not just the minimal-rank ones. At minimal rank \(r=n^5\),
\[
\beta(G)=\frac{A_1^2}{2r}-A_2,
\]
and the first term also has associated operator divisible by \(n^3\). Consequently
\[
\boxed{\begin{aligned}
c_1(\widehat G)&\in n^4 H^2(Y,\mathbf Z_p),\\
C^{-1}(\beta(G))&\in n^3\operatorname{End}(L_{\mathbf Z_p}),\\
c_2(\widehat G)&\in n^3 H^4(Y,\mathbf Z_p).
\end{aligned}}
\]
The second line uses the raised-index operator convention for \(C^{-1}\). In the special case \(\beta=C(a)\), the corresponding local condition is \(a\in n^3(\mathcal O_E\otimes\mathbf Z_p)\) after the fixed order exclusions. This is a local divisibility condition, not an assertion that arbitrary rational \(a\) is integral away from \(p\).

In particular the qualification in §3.3 requiring nonzero residues in two pairs can be deleted.

## 5. Actual minimal bundles and the constructions of §4

### Realizing the index

A rank-\(r\) twisted K-class can be written \([P]-[Q]\) with both terms locally free by the preceding resolution argument. For \(k\) sufficiently large,
\[
\mathcal H om(Q,P)(kH)
\]
is an ordinary globally generated bundle. In each fibre the failure of full rank for \(Q(-kH)\to P\) has codimension \(r+1\), greater than ten. The incidence correspondence therefore misses a general global section. The quotient is a locally free twisted sheaf of rank \(r\).

The negative twist changes the K-class. The note correctly warns about this; the argument is not a realization theorem for an arbitrary prescribed rank-\(r\) K-class.

At the generic point every nonzero twisted sheaf has rank divisible by the index. Hence there is no twisted subsheaf of strictly intermediate rank in any rank-\(r\) torsion-free twisted sheaf. This proves slope stability for every Kähler class, using the usual slope-stability convention. Analytic subsheaves give no further tests: the Azumaya-module formulation and GAGA apply on the projective manifold.

### Formula (9) and fixed determinant

For an integral algebraic codimension-two cycle \(T_*\), the negative of its signed structure-sheaf K-class has rank and first Chern class zero and second character \(-T_*\). Resolve and separate positive and negative terms to obtain \([A]-[B']\).

The determinant of the virtual class is trivial: away from its codimension-two support it is canonically trivial, and a line bundle on the smooth variety is determined off codimension two. Thus the two determinants agree as lines, not merely in rational cohomology. Adding their common inverse determinant to both makes them trivial.

One must take a **general map in the full ordinary Hom bundle** between the two twisted bundles in
\[
U\otimes B'(-kH)\longrightarrow U\otimes(A\oplus\mathcal O).
\]
Restricting to maps of the form \(1_U\otimes f\) would lose the codimension-\(r+1\) estimate. The note's stated general-map construction is correct.

For the ordinary K-multiplier \(W=[A]+\mathcal O-[B'(-kH)]\),
\[
\operatorname{rk}W=1,\quad
c_1(W)=NkH,\quad
\operatorname{ch}_2(W)=-T_*-\tfrac12Nk^2H^2.
\]
It follows that
\[
\beta(V_{T_*})
=\beta(U)+rT_*+\tfrac12rN(N+1)k^2H^2.
\]
The actual determinant is
\[
\det V_{T_*}=\det U\otimes\mathcal O(rNkH).
\]
For any finite family of prescriptions one may equalize \(N\) and choose a common sufficiently large \(k\). This proves the same-rank, same-twist, same-determinant difference assertion.

### Formula (10) and stability of the factors

[Markman, Proposition 6.6](https://arxiv.org/pdf/1105.3223) applies to stable twisted reflexive sheaves on compact Kähler manifolds, not just to special modular examples. It gives polystability of the ordinary endomorphism bundles used here.

For \(m=2r^2\), taking one prescription \(T_*-D_U\) and \(m-1\) zero prescriptions gives
\[
c_2(J)
=mD_U+2r^2(T_*-D_U)+mr^2N(N+1)k^2H^2,
\]
as claimed. At a generic active ray the stable summands of this slope-zero polystable bundle have first class zero, and hence one has nonscalar transcendental coefficient whenever the target does.

In fact the stable factor so obtained remains stable at every Kähler class: it is a direct summand of a bundle polystable at every class and has zero first class. It is consequently polystable at every class, and its indecomposability, implied by stability at the initial ray, rules out a nontrivial polystable decomposition elsewhere.

These are genuine stable bundles. The positive error term remains a genuine obstruction to applying the equality criterion.

## 6. The exceptional divisor index

Let \(D\subset Y\) or \(D\subset R\) be the reduced exceptional divisor, with \(M'\) the corresponding four-dimensional primitive-vector moduli space.

The relevant fibre geometry is the local OLS geometry of [Lehn–Sorger](https://arxiv.org/pdf/math/0504182); it is also recorded explicitly in [de Cataldo–Rapagnetta–Saccà, Fact 4.1.1](https://arxiv.org/pdf/1905.03217). The latter paper treats a Picard-one model in much of its detailed fibration analysis, so the local OLS result, not a tacit extension of all its Picard-one calculations, is the justification here.

Off the diagonal the ruling is an analytic \(\mathbf P^1\)-bundle; over the diagonal the fibre is a smooth quadric threefold. The omitted locus has dimension seven. Since \(D\) is Cartier and smooth in codimension one, it is normal by Serre's criterion. Adjunction on the ruling open gives \(D\cdot C=-2\) on a ruling. The identification of the exceptional generator and its square \(-6\) on both models follows from the general OLS lattice theorem cited above.

For \(R\), the birational identification of \(M'\) with \((S')^{[2]}\) follows from the degree-two Abel map: two general points determine their unique genus-two member of \(|h|\), and a general degree-two line bundle on that member has a unique effective divisor.

### Restriction in degree two

The assertion
\[
H^2(Y,\mathbf Q)\xrightarrow{\sim}H^2(D^\circ,\mathbf Q)
\]
is correct. Remove the codimension-three omitted locus from the tenfold. Its removal does not affect \(H^4\). Gysin followed by restriction gives multiplication by \(D\), which is injective on degree two because the degree-four cup map is an isomorphism from the symmetric square.

The ordered base has second Betti number \(46\): removing the diagonal of complex codimension four does not affect degree two, and \(H^1(M')=0\). Taking transposition invariants gives \(23\); the ruling adds at most one. The injective map from a space of dimension \(24\) is therefore an isomorphism. It is an isomorphism of Hodge structures, since it is an algebraic restriction morphism. In particular the conclusion that these divisor corrections cannot alter the \(F\)-block is justified.

### Upper bound

Put
\[
B=(M'\times M')\setminus\Delta,\qquad
D_o=D^\circ\times_{B/\mathfrak S_2}B.
\]
The ruling \(D_o\to B\) has a fibre generator modulo \(n\) supplied by \(-D/2\), since \(n\) is odd. Leray–Hirsch with finite coefficients and Kummer comparison show that the pulled-back Brauer class is the pullback of a sum of classes from \(M'\times M'\). Indeed the fibre generator is algebraic, removal of the diagonal does not change \(H^2(-,\mathbf Z/n)\), and the degree-one cross term vanishes.

Moreover, the two classes can be taken equal. The Kummer lift and fibre generator pulled from \(D^\circ\) are invariant under the deck transformation. Uniqueness of the Leray–Hirsch decomposition and the Künneth decomposition therefore gives a class \(\gamma\in\operatorname{Br}(M')[n]\) such that the pullback equals
\[
\operatorname{pr}_1^*\gamma+\operatorname{pr}_2^*\gamma
\]
pulled further to the ordered ruling.

[Huybrechts, Corollary 3.7](https://arxiv.org/pdf/2411.17604) applies to every Brauer class on the Hilbert square of a K3 surface. Birational invariance gives \(\operatorname{ind}\gamma\mid n^2\) also on the second model. Alternatively one can use the degree-two product cover from \((S')^2\) and the surface theorem, which suffices since \(n\) is odd.

The tensor-product bound on the ordered cover and descent of the index through a degree-two extension give
\[
\operatorname{ind}(\alpha|_{\mathbf C(D)})\mid n^4.
\]

### Lower bound

For any prime divisor with \(q(D,H_0)\) a \(p\)-unit, choose a projective resolution \(f:\widetilde D\to Y\). Pull back the original smooth untwisting, rather than needing a new torsion hypothesis on \(H^3(\widetilde D)\). For a twisted bundle \(J\) of rank \(k\) there, write
\[
A(J)=e^{-f^*z}\operatorname{ch}(\widehat J).
\]
Each \(f_*(A_i(J)f^*H_0)\) is a rational Hodge class on \(Y\). In the test with four copies of \(w\), the terms for \(i>0\) have at most three copies of the lift available as opposite weights. They vanish. Thus
\[
\begin{aligned}
\int_{\widetilde D}\operatorname{ch}_4(\widehat J)f^*(w^4H_0)
&=\frac{k}{4!}\int_Y DH_0z^4w^4\\
&=kq(D,H_0)q(z,w)^4.
\end{aligned}
\]
The factorial is a \(p\)-unit. The rank-gcd argument on the smooth resolution now gives \(n^4\mid\operatorname{ind}(\alpha|_{\mathbf C(D)})\). Taking \(H_0=D\) on the exceptional divisor, where \(q(D)=-6\), proves
\[
\boxed{\operatorname{ind}(\alpha|_{\mathbf C(D)})=n^4.}
\]

This is a calculation in the function field of the possibly singular divisor. No regularity assumption on the entire divisor was used to identify the index with a rank gcd.

### Strengthening: an actual bundle on the ruling open

The preceding proof provides more than a generic rank.

The class \(\gamma\) on \(M'\) has index dividing \(n^2\). As \(n^2>4\), the same resolution and incidence argument as in §3 realizes an actual degree-\(n^2\) Azumaya algebra \(\mathcal A\) on \(M'\), using an appropriate multiple of a generic minimal module if necessary.

On \(B\), the algebra
\[
\operatorname{pr}_1^*\mathcal A\otimes
\operatorname{pr}_2^*\mathcal A
\]
has the canonical transposition linearization by exchange of the two factors. Because the transposition acts freely on \(B\), it descends to an Azumaya algebra of degree \(n^4\) on \(B/\mathfrak S_2\). Pull this algebra back to \(D^\circ\).

Its class agrees with \(\alpha|_{D^\circ}\) after the ordered double cover. The difference is killed by \(2\) by restriction-corestriction, and is of odd order since both classes have odd degree representatives. Thus it is zero already on \(D^\circ\).

Consequently there exists a rank-\(n^4\) twisted vector bundle \(P_D\) on \(D^\circ\) with
\[
\mathcal End(P_D)
\quad\text{pulled back from the unordered base}.
\]
Its projective restriction to each ruling is trivial, so after any compatible untwisting on that ruling its splitting degrees are all equal.

One can extend it reflexively across the omitted codimension-two locus on the normal divisor. This does **not** prove that the extension is locally free over the diagonal. Local freeness on \(D^\circ\) is already sufficient for the codimension-two correction calculation and the general-map construction in §5.3.

## 7. Smooth fibres versus the generic function field

A distinction worth making explicit is
\[
\operatorname{ind}(\alpha|_{\mathbf C(R_\eta)})=n^5,\qquad
\alpha|_{R_{\bar\eta}}=0,
\]
where \(\eta\) is the generic point of the support base and \(\bar\eta\) a geometric generic point.

The first equality is simply \(\mathbf C(R_\eta)=\mathbf C(R)\). For the second, each smooth closed fibre \(A\) is Lagrangian. The rational Hodge restriction
\[
F\longrightarrow H^2(A,\mathbf Q)
\]
kills \(H^{2,0}(R)\), hence is zero by simplicity of the transcendental Hodge structure. As \(H^2(A,\mathbf Z)\) is torsion-free, the integral transcendental lift \(b\) restricts to zero. Its Kummer class consequently vanishes on every smooth fibre, and proper smooth base change gives the same vanishing on the geometric generic fibre.

Thus the minimal-rank argument does not give geometric stability on a fibre by itself. It does yield **geometric polystability on the generic fibre** for a fixed polarization defined over the base function field:

* A geometric Harder–Narasimhan destabilizing subsheaf would be canonical and descend, contradicting the generic index.
* After semistability, the maximal saturated polystable subsheaf of the same slope is likewise canonical. One can construct it by taking a maximal independent sum of saturated stable subsheaves of that slope. For a reflexive ambient sheaf the sum is saturated: semistability excludes a divisorial defect and reflexivity excludes the remaining codimension-two defect. The sum is unique by the stable-subobject slope argument.
* This construction is independent of the chosen geometric untwisting, since changing that untwisting tensors everything by a line. The canonical subsheaf descends as a twisted subsheaf. The index forces it to have full rank, hence to be the whole sheaf.

There is still no implication of projective flatness. Indeed the bundles of (9), constructed on \(R\), have for large \(k\) a strictly positive restriction of \(\beta\) paired with \(H^3\) on a general fibre, by their positive \(k^2H^2\) term.

## 8. Number-field scope

The arithmetic of the auxiliary splitting field and the field of definition of the geometric varieties are separate matters.

The CM seed K3 has transcendental rank one over the degree-six CM field \(K\), so it descends to a number field by [Rizov, Corollary 3.19](https://arxiv.org/pdf/math/0508018), with the rank-one qualification explained in [Matsumoto, Remark 6.2](https://arxiv.org/pdf/1401.1261). This qualification is satisfied here.

After enlarging the field, the polarization, the chosen moduli polarizations, the OLS resolutions and the exceptional divisors can all be defined over it. For a fixed \(n\), finite-coefficient étale cohomology comparison and descent of finite data allow the chosen geometric Kummer lifts and gerbes to be defined over a further finite extension.

Existence of the required bundles and cycles can also be realized over \(\overline{\mathbf Q}\), and hence over some number field, by spreading out finite-presentation data and specializing in a connected parameter space. Local freeness, the subbundle conditions, ranks and determinant identifications can be retained after shrinking. The cohomology classes of cycles or bundles on the fixed geometric variety remain constant in such a connected family. The generic indices over the enlarged field then have the same lower bounds by extension to \(\mathbf C\) and the same upper bounds by the descended representatives.

One must not claim either that every particular complex bundle descends or that a single prescribed number field works for all periods.

In particular, the statement “every period-\(p\) class has index \(p^5\)” is **false if silently reinterpreted as a statement about the arithmetic Brauer group over an arbitrary number field**. For example, take a field of definition \(k\) enlarged so that \(Y(k)\ne\varnothing\), and a constant division-algebra class of period \(p\) over \(k\). Evaluation at the rational point injects the constant Brauer group into \(\operatorname{Br}(Y)\). Regularity then injects it into \(\operatorname{Br}(k(Y))\). The constant class therefore has period and index \(p\) over \(k(Y)\), while its geometric class is zero.

The original note's geometric interpretation avoids this counterexample.

## Conclusion

The index mechanism and the existence of the stable twisted bundles are sound. The extra \(w^4v\) test and the symmetric Azumaya construction on the ordered exceptional ruling give useful improvements to the proposed arguments.

The resulting accomplishment is an actual minimal-rank stable bundle with a controlled nonscalar coefficient, an exact generic index drop on the exceptional divisor, and actual minimal-rank twisted bundles on its ruling open. It is not an exact zero-defect construction, and it does not yet produce the sought nonscalar algebraic correspondence on the original real-multiplication K3.
