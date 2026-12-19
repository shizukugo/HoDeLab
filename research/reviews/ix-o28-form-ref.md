# IX · Independent review of the Macbeath form and integral K3 realizations

**Verdict on `ix-o28-higher.md`, §§5–6: correct. Confidence: 0.97.**

The rational degree-two realization survives the audit. There is a shorter proof at seven that also gives the monodromy-invariant integral lattice needed there. The real obstruction to an integral realization on the original parameter sphere is at **two**, and it differs substantially from the obstruction for the rigid systems of IX.26b.

I obtain the following stronger results. Degrees of polarizations below mean their primitive squares.

| Polarization | Minimum parameter-cover degree over \(c\) | Genus of the attaining cover | Rational parameter cover possible? |
|---|---:|---:|---|
| Two | **585** | **79** | No |
| Four | **9** | **0** | Yes |

These minima allow arbitrary positive trace rescalings, not merely the particular rational form of §5. The obstructions are insensitive to quadratic sign twists and to extra branching of the parameter map. In fact every admissible cover factors through the corresponding indicated cover.

There is **no integral primitive K3 realization of any degree over the original \(c\)-line**. Degree four is the smallest polarization degree admitting a rational parameter cover. The degree-nine cover has passport
\[
(7\,1^2,\ 2^4 1,\ 7\,1^2)
\]
at \(c=0,1,\infty\); its group is \(\mathrm{SL}_2(8)\). It is not the original Macbeath map, whose first passport is \(3^3\).

One must distinguish the natural parameter \(c\) of the variation from the coefficient parameter \(k\) in \(c=\alpha^2k^3\). Over the latter sphere the corresponding minimum covers have genera **334** and **4**, respectively. In particular the degree-four rational-cover statement is about the variation on the \(c\)-line, not a rational further pullback of the coefficient ray.

I also obtain the upper Hodge-line data on the \(c\)-line:
\[
\boxed{\quad
\delta=\frac17,\qquad
(\alpha_0,\alpha_1,\alpha_\infty)=
\left(\frac57,0,\frac17\right).
\quad}
\]
The attaining quartic cover has upper Hodge degree three. Consequently the whole-threefold uniruledness step of IX.32b does **not** transfer to this Macbeath system, even after allowing other finite covers or sign twists.

All these conclusions concern integral realizations of the rational variation. They do not supply an algebraic correspondence between the auxiliary surface and a K3 surface.

## 1. The parabolic pairing and the rational realization

Write
\[
F=\mathbf Q(\theta),\quad
\theta=\zeta+\zeta^{-1},\quad K=\mathbf Q(\zeta),\quad
O=\mathbf Z[\theta],\quad \pi=2-\theta.
\]
Here \(\zeta\) is a primitive seventh root. We have
\[
\theta^3+\theta^2-2\theta-1=0,\qquad
\operatorname{disc}(F)=49,\qquad
\mathfrak D_F=(\pi)^2.
\]

Use the rank-nine principal representation \(P\), the rank-two system \(V\), and
\[
B_F=H^1(\mathbf P^1_r,j_*(P(r)\otimes V(cr)))
\]
of the manuscript. The four fibre invariant dimensions \(6,10,9,4\) and absence of global and dual invariants give
\[
\dim_F B_F=36-29=7.
\]
In particular the extra two invariants at infinity in the matched sector are essential. The character alignment at this puncture is also used in the integral calculation below.

The alternating pairing on \(V\) and symmetric pairing on \(P\) induce a symmetric parabolic pairing \(b\). Its geometric Hodge interpretation is legitimate: the intersection cohomology of the polarized weight-one coefficient variation on the curve is pure of weight two, with the compact-to-ordinary image realizing the parabolic term. See [Peters–Saito, Corollary 3.5 and Theorem 3.7](https://arxiv.org/pdf/0812.2132#page=12). For the cocycle model and the actual cup pairing see [Dettweiler–Wewers, §§1–2, especially Theorem 2.5](https://arxiv.org/pdf/math/0411119#page=12).

### Integral duality used in this report

Over a DVR \(R\), suppose the coefficient lattices are in perfect duality, the global invariants and their residual counterparts vanish on both sides, and all local coinvariants are free. Then the two lattices of parabolic cohomology are in perfect duality, and their formation commutes with reduction.

Indeed, remove discs at the punctures. Ordinary cohomology is free by the reduction exact sequence; the relative group is its perfect dual by Poincaré–Lefschetz duality. The image of relative in ordinary cohomology is saturated because its quotient embeds into the free boundary cohomology. The relative kernel is the annihilator of the parabolic image on the other side. The perfect parabolic duality follows, and reduction follows either from the boundary sequences or the free cocycle model.

This justification matters: nondegeneracy over a field by itself would not prove the claimed unimodularity.

### The local principal model

On the monomial \(K_v\)-basis \(e_x\) of the manuscript let
\[
Je_x=c_0\sum_{y\ne x}
       \chi(\det(v_x,v_y))^{-1}e_y,
\qquad c_0\bar c_0=\frac18,
\]
with \(J\) semilinear. I checked both the transformation law and the normalization. The off-diagonal entries in \(J^2\) vanish by the sum of a nontrivial multiplicative character over \(\mathbf F_8^\times\); the diagonal entries have eight contributions. The analogous calculation gives antiunitarity for the standard Hermitian form. Thus its fixed form is symmetric.

At odd primes away from seven the required unit \(c_0\) exists by unramified or split norm surjectivity. Étale descent gives the unimodular coefficient model. At residue characteristic three the exceptional finite inertia is nevertheless harmless: the three regular triples at zero stay regular after tensoring with the order-three coefficient action, by changing the basis along each orbit. At the moving transvection \(1+\theta\) is a unit, since its norm is a unit.

The residual global-invariant argument works also: the moving transvection forces the second tensor factor onto its fixed line \(e\), whereas \(A_0\) carries that line to a different line.

This proves the odd-unramified assertion of §5, including at three.

## 2. A shorter integral proof at seven

The supplied norm-plane computation is correct, but one can prove a stronger statement without it.

Work over
\[
R=O_{F,7},\qquad S=O_{K,7}.
\]
Take the integral monomial model over \(S\) and its standard Hermitian form. Choose
\[
c_0=-1/\sqrt8,\qquad \sqrt8\equiv1\pmod7.
\]
Such a square root exists in \(\mathbf Q_7\).

The local coinvariants remain torsion-free. Only infinity needs a new check. Modulo the uniformizer of \(S\), the principal inertia is the permutation action
\[
k[C_7]\oplus k\oplus k,\qquad k=\mathbf F_7.
\]
The matrix \(A_\infty\) reduces to a nonidentity unipotent Jordan block of size two. The tensor of the regular module with that block is free of rank two over \(k[C_7]\), and the two remaining blocks each have one fixed vector. Thus the residual fixed dimension is \(2+1+1=4\), exactly the generic dimension. This proves the required freeness at infinity by elementary divisors.

The parabolic \(S\)-lattice \(H\) is therefore Hermitian unimodular and commutes with reduction.

Now reduce \(J\). Since the seventh roots all reduce to one, it acts on the nine-letter permutation representation by
\[
I-\mathbf1\mathbf1^t.
\]
This is \(+1\) on the augmentation eight-space and \(-1\) on the constant line. The decomposition is direct in characteristic seven because nine is a unit.

The constant principal factor contributes **zero** to residual parabolic cohomology. Indeed its four invariant dimensions with \(V\) are \(0,2,1,1\), so its parabolic dimension is \(4-4=0\). There are no global invariants.

Consequently \(J\) reduces to the identity on \(H\), notwithstanding the nontrivial residual action on the coefficient lattice. Lift a residual basis of \(H\) and average each lift by \((1+J)/2\). The resulting fixed vectors still form an \(S\)-basis. They form an \(R\)-basis of \(H^J\), and their Hermitian Gram determinant is a unit in \(R\).

We have proved:

> At seven the seven-dimensional parabolic form is similar to a **monodromy-invariant unimodular \(O_{F,7}\)-lattice**.

In particular its Witt index is three: reduce over the finite residue field, split off three hyperbolic planes, and lift.

This is stronger than a rational Witt-index calculation. It also avoids the mistake of assuming that tame ramified descent automatically preserves the unimodularity of the original rank-nine lattice. Here the ramified descent becomes unimodular **after taking parabolic cohomology**.

### Independent check of the manuscript's calculation

For comparison, the collar separating \(0,1\) from \(1/c,\infty\) is acyclic because the second factor has primitive cubic eigenvalues and the principal factor has seventh-root eigenvalues. The two three-point parabolic spaces are orthogonal.

On the second side, with \(\xi=\zeta^m\), the cocycle \((0,e,-e)\) obeys the left-cocycle relation. The boundary primitives have second coordinates
\[
\frac1{1+\theta},\qquad -\frac1{\theta_m-\theta},
\quad \theta_m=\zeta^m+\zeta^{-m}.
\]
The prefix terms vanish; hence the Gram factor, up to common orientation, is
\[
b_m=\frac1{1+\theta}+\frac1{\theta_m-\theta}
=\frac{\theta_m+1}{(\theta+1)(\theta_m-\theta)}.
\]
In particular
\[
\frac{b_2}{b_3}\equiv\frac{9-1}{4-1}
=5\pmod\pi.
\]
Its negative is a square. The common scaling of the two norm planes really is the same, from the Fourier vectors of norm seven. The cancellation and the Witt-index conclusion in §5 are valid.

## 3. Rational degree two

Having fixed the real signs of \(b\), put
\[
b'=\frac{-2}{\det b}\,b.
\]
Both the choice of basis and an initial scalar multiple of \(b\) change the resulting form only by a square. The determinant class is \(-2\) over \(F\); its signs remain those required.

The rational trace determinant is
\[
\operatorname{disc}(F)^7 N_{F/\mathbf Q}(\det b')
\equiv -2\pmod{\mathbf Q^{\times2}}.
\]

At every odd prime the normalized form has an invariant unimodular \(O_{F,v}\)-model: the normalizing scalar differs from a unit by a square in any local unimodular presentation. At seven multiply the lattice by \(\pi^{-1}\) before taking trace, to remove the different. Thus at every odd rational prime the trace has an invariant unimodular model.

Over an odd local field, rank and determinant determine a unimodular quadratic space. The target
\[
L_2=2U\perp 2E_8(-1)\perp\langle-2\rangle
\]
has these same odd-place invariants. Signatures and determinants agree globally, so Hilbert reciprocity determines the remaining dyadic Hasse invariant. Hasse–Minkowski gives
\[
\boxed{\operatorname{Tr}_{F/\mathbf Q}b'\simeq (L_2)_{\mathbf Q}.}
\]

The manuscript's explicit Kummer-basis computation of the trace at seven is also valid: the ramified cyclic cubic extension has a Kummer basis since \(\mu_3\subset\mathbf Q_7\), and the trace line is \(H+\langle6\rangle\) for the indicated scalar. Here \(6/(-2)=-3\) is a square.

The marked K3 period theorem therefore gives the asserted degree-two Picard-one realization at a very general parameter. See [Todorov](https://doi.org/10.1007/BF01390067), or [Huybrechts, Theorem 5.5 and §6.3](https://arxiv.org/pdf/1106.5573). No integral monodromy conclusion follows from this rational isometry alone.

## 4. The level-two assertion in §6

The operator \(p_*\sigma p^*\) is integral and self-adjoint, with the displayed cubic minimal polynomial. The order it generates is all \(O\). At two the completion is the unramified cubic DVR \(R\), with residue field \(k=\mathbf F_8\).

The genus-three integral local system is free of rank two over \(R\): it is torsion-free over the order and has the prescribed rational rank. The matrix model reduces to a pair generating \(\mathrm{SL}_2(8)\). Indeed the three orders are \(3,2,7\), with the order-seven eigenvalues distinct in \(k\). The subgroup argument in §1 applies.

The reduced two-dimensional natural module is irreducible. Consequently any stable lattice in the rational two-dimensional model is homothetic to the displayed one: scale into that lattice with nonzero reduction, use irreducibility and then Nakayama.

This justifies identifying the actual two-torsion cover of the genus-three Jacobians with the Macbeath cover, not merely identifying an abstract characteristic-zero monodromy quotient.

The alternating pairing on \(k^2\) is \(\operatorname{tr}_{k/\mathbf F_2}(a\det)\) for some nonzero \(a\). On identifying \(k^2\) with \(\mathbf F_{64}\), the corresponding norm refinement has
\[
1+3\cdot9=28
\]
zeros, hence is odd. Its stabilizer is the norm-one torus extended by conjugation, of order eighteen. This gives an orbit of all 28 odd theta characteristics. For the precise quadratic-refinement identification see [Mumford, *Theta characteristics of an algebraic curve*](https://doi.org/10.24033/asens.1209) and [Bruin–Poonen–Stoll, Theorem 5.1](https://www.mathe2.uni-bayreuth.de/stoll/papers/genus3-May2012.pdf#page=7).

Nothing in §6 incorrectly identifies \(J_r\) and \(J_{cr}\).

## 5. The dyadic discriminant of the rank-seven system

This is the main new calculation. Write \(R=O_{F,2}\), \(k=\mathbf F_8\). Since \(K/F\) splits at two, take the monomial principal lattice \(P_R=R^9\), choosing the seventh-root character whose reduction is the identity on \(\mathbf F_8^\times\).

Use the symmetric, invariant coefficient matrix
\[
H_{xy}=
\begin{cases}
\chi(\det(v_x,v_y)),&x\ne y,\\
0,&x=y.
\end{cases}
\]
For the contragredient monomial representation use \(H^-\) defined with \(\chi^{-1}\). Direct character orthogonality gives
\[
HH^-=8I.
\]
Let \(N\) denote the integral parabolic cohomology for \(P_R\otimes V_R\), and \(\Phi\) the form induced by \(H\).

At two the local coinvariants are free. In particular the involution in the principal representation consists of a fixed letter and four regular pairs; the reduced rank of \(g_1-1\) is still four. The residues at zero and infinity have orders prime to two, and the moving transvection has unit parameter.

The parabolic lattices for \(P_R\) and its contragredient are perfectly paired. The maps induced by \(H,H^-\) compose to multiplication by eight.

I obtain the following elementary divisors of \(\Phi\) on \(N\):
\[
\boxed{\quad (1,2,2,3,3,3,3)\quad}
\]
where the entries are valuations at two, not the divisors themselves. In particular
\[
v_2(\det\Phi)=17.
\]

Here is a direct calculation that avoids modular decomposition tables for \(\mathrm{SL}_2(8)\).

### 5.1. The order-21 splitting

Call the three parameter monodromies \(A,C,B\), of orders \(21,2,7\), with \(ACB=1\). Their spectra are those of §9.

The collar at \(c=0\) is acyclic integrally at two, because the cubic and seventh-root spectra are disjoint also after reduction. We get the orthogonal three-point splitting over \(R\).

The first summand has rank two, with \(A\)-eigenvalues \(\omega^{\pm1}\). The second has rank five, with eigenvalues
\[
1,\quad \zeta^{\pm2},\quad \zeta^{\pm3}.
\]

All seven eigenvalues are distinct in an unramified splitting extension. The splitting is therefore integral. On the second side the three-point pairing factors \(b_m\) of §2 are units at two, including \(m=0\). The elementary divisors come from the torus Fourier pairing on the principal coefficient lattice.

### 5.2. The Fourier calculation

On the regular seven-orbit use
\[
f_a=\sum_{x\in\mathbf F_8^\times}\chi(x)^a e_x.
\]
The weight of \(f_a\) is \(-1-2a\) modulo seven. Its only possible nonzero pairings within that orbit are with \(f_b\) satisfying \(a+b+1=0\), and the pairing is \(7J_b\), where
\[
J_b=\sum_{t\in\mathbf F_8\setminus\{0,1\}}
          \chi(t)^b\chi(1+t).
\]

Take a generator \(\alpha\) satisfying \(\alpha^3+\alpha+1=0\), and put
\[
D=\zeta+\zeta^2+\zeta^4,\qquad
\bar D=\zeta^3+\zeta^5+\zeta^6.
\]
Choose the local factor so that \(D\) reduces to zero. Then
\[
D+\bar D=-1,\quad D\bar D=2,\quad
v_2(D)=1,\quad v_2(\bar D)=0.
\]

The six-term sums give
\[
J_1=J_5=2D,\qquad
J_3=2\bar D,\qquad
J_2=J_4=3+\bar D.
\]
The last identity gives valuation three because
\((3+D)(3+\bar D)=8\) and \(3+D\) is a unit.

Thus the \(A\)-eigenline 1 has valuation one, the pair \(\zeta^{\pm3}\) has valuation two, and the pair \(\zeta^{\pm2}\) has valuation three.

### 5.3. The cubic eigenpair

For the first rank-two summand use the inverse-character model. Modulo two its Gram matrix \(H^-\) factors through the four-dimensional representation
\[
U_6=k^2{}^{(2)}\otimes k^2{}^{(4)},\qquad
 e_x\longmapsto v_x^{(2)}\otimes v_x^{(4)}.
\]
The superscripts denote Frobenius twists. Indeed the determinant pairing on the tensor product is \(\det(v_x,v_y)^6\). The vectors span: on the finite letters the four coordinate functions have distinct monomial exponents \(0,2,4,6\).

At the involution \(U_6\) is free of rank two over \(k[C_2]\), as the tensor product of two regular two-dimensional modules. At order three its fixed dimension is two, with the two nontrivial characters once each. After a nontrivial cubic Kummer twist the three-point parabolic rank is
\[
4-1-2=1
\]
for each twist; the collar has no fixed vector.

The principal quotient onto \(U_6\) induces a surjection on these parabolic spaces. For example, lift the local cocycle values at the two interior loops and solve for the third using the invertible collar operator. Both source and target have dimension one at each cubic character. Thus \(H^-\) is unimodular on the first rank-two parabolic summand.

Since the two coefficient maps compose to eight, \(\Phi\) has valuation three on the cubic pair. This finishes the elementary-divisor computation.

## 6. Two neighbouring integral lattices and their residual groups

Two canonical enlargements of \(N\) are useful:
\[
M=N+\frac12\{x\in N:\Phi(x,N)\subset4R\},
\]
\[
N_4=N+\frac12\{x\in N:\Phi(x,N)\subset8R\}.
\]

They are monodromy-invariant. An orthogonal Jordan decomposition using §5 gives the following table.

| Lattice and form | Unit block | Valuation-one block |
|---|---|---|
| \(M,\Phi\) | rank 2 | rank 5 |
| \(N_4,\Phi/2\) | rank 5 | rank 2 |

In particular \(N_4\subset M\), and \(N_4\) is precisely the preimage of the radical of \(\Phi\bmod2\) on \(M\).

Let
\[
W_2=M/N_4,\qquad D=M^\vee/M,
\]
where \(D\) uses \(\Phi\). Their \(k\)-dimensions are two and five.

### 6.1. The two-dimensional group

On \(W_2\) the spectrum of \(A\) is \(\bar\zeta^{\pm3}\). Its invariant bilinear form is nondegenerate alternating: the self-norm functional must vanish because \(A\) has no fixed vectors.

The order-seven generator \(B\) cannot be trivial there, since otherwise \(A\) would be the inverse of an involution. Its spectrum is therefore \(\bar\zeta^{\pm1}\). It follows also that \(C\) is a nonidentity involution and that the representation is irreducible, since a common line would force inverse eigenvalues at \(A,B\).

The image is the full \(\mathrm{SL}_2(8)\). One may use [Dickson's classification in Giudici, Theorem 2.1](https://arxiv.org/pdf/math/0703685#page=3): irreducibility excludes the Borel, and the distinct order-seven classes of \(A,B\) together with the involution relation exclude the torus normalizer. The other maximal subgroups do not contain the necessary elements.

Explicitly, up to conjugacy the residual triple can be taken as
\[
 A_2=\operatorname{diag}(\lambda,\lambda^{-1}),
 \quad\lambda=\bar\zeta^3,\quad
 C_2=\begin{pmatrix}a&1\\a^2+1&a\end{pmatrix},
\]
\[
 a=\frac{\bar\zeta+\bar\zeta^{-1}}
          {\lambda+\lambda^{-1}},\qquad
 B_2=(A_2C_2)^{-1}.
\]
This supplies a finite permutation prescription for the degree-nine cover below.

### 6.2. The four-dimensional group

The lattice \(M\) is even over \(R\). Indeed its unit quotient is \(W_2\), on which the reduced bilinear form is alternating, and the other block is divisible by two.

The discriminant \(D\) carries the nondegenerate symmetric \(k\)-form
\[
\beta(x,y)=2\Phi(x,y)\bmod2.
\]
An odd-dimensional nondegenerate symmetric space in characteristic two splits canonically as a nonalternating fixed line and its alternating perpendicular. Write
\[
D=k\perp W_4 .
\]
The fixed line follows from the characteristic-vector functional for \(\beta\); every isometry fixes its normalized generator.

On \(W_4\) there is a canonical quadratic refinement
\[
Q(x)=\Phi(x,x)\bmod2.
\]
Here \(x\) is lifted to \(M^\vee\). The value is well-defined because the condition \(\beta(x,x)=0\) makes the norm integral and \(M\) is even. Its polar form is \(\beta\).

The residual spectra on \(W_4\) are
\[
 A:\ \omega,\omega^{-1},\bar\zeta^2,\bar\zeta^{-2};
 \qquad
 B:\ 1,1,\bar\zeta,\bar\zeta^{-1}.
\]
These follow from the integral \(A\)-splitting and the complementary spectra of the trivial line and \(W_2\). The cubic eigenpair is an anisotropic quadratic plane over \(k\), whereas the seventh-root pair is hyperbolic. Therefore \(W_4\) is of minus type.

I claim that the residual image here is
\[
\boxed{\quad \Omega^-_4(8)\simeq\mathrm{SL}_2(64).\quad}
\]

For details, realize \(W_4\) as the space of two-by-two Hermitian matrices over \(K_0=\mathbf F_{64}\) with determinant quadratic form, and act by \(X\mapsto gX\bar g^t\). This embeds \(\mathrm{SL}_2(K_0)\) into \(O^-_4(8)\) with index two. The order statement can also be seen by counting the 65 singular lines and the stabilizer of a line, whose Levi factors have orders \(7,18\) and whose unipotent radical has order 64. Both \(A,B\) have odd order, so their images lie in the index-two subgroup.

There \(A\) has order 21 and \(B\) order seven. The subgroup is not contained in a Borel: in such a subgroup the involution projects trivially to the odd diagonal quotient, forcing the two odd orders to agree. The same order argument excludes the split torus normalizer; the nonsplit torus normalizer has no element of order 21. The proper subfield groups in Dickson's list, \(\mathrm{SL}_2(8)\) and \(\mathrm{SL}_2(4)\), have no element of order 21 either. This proves the claim.

The four-space is absolutely irreducible: after splitting the Hermitian model the diagonal torus has four distinct weights \(a^{\pm9},a^{\pm7}\), and the elementary unipotents connect their matrix-unit lines.

### A further check on characteristic-zero irreducibility

These residual calculations give another way of checking the irreducibility input of the manuscript, independent of the reassociation argument for convolution.

Over a splitting field the order-21 spectrum is simple and stays distinct after dyadic reduction. Any characteristic-zero invariant subspace is a sum of its eigenlines. Reduction and the three pairwise distinct simple residual factors force its eigenvalues to be a union of the three blocks
\[
\{1\},\quad\{\zeta^3,\zeta^{-3}\},\quad
\{\omega,\omega^{-1},\zeta^2,\zeta^{-2}\}.
\]
Each such union is nondegenerate, since it is closed under inversion. A proper decomposition would consequently split off one of the three indicated blocks.

The two-dimensional block cannot split off: its odd generators would be in the same rotation torus in \(O_2(\mathbf C)\), and their product would have to be an involution, contrary to their distinct seventh-root eigenpairs.

For the one-dimensional possibility use the ordered fibre loops \(a,l,b,m\) about \(0,1,1/c,\infty\) with \(c\) small. The \(A\)-fixed line is represented by the cocycle
\[
(0,0,u\otimes e,-u\otimes e),
\qquad 0\ne u\in P^{g_\infty}.
\]
The full twist at \(c=1\) conjugates \(l,b\) by \(lb\), leaving \(a,m\) unchanged. A coboundary vanishing at \(a,m\) is zero: a common fixed tensor would give a nonzero principal subspace of dimension at most two invariant under \(g_0,g_\infty\), impossible. Fixing this cocycle would therefore force \(g_1u=u\), also impossible. This excludes the trivial line.

Finally, a four-dimensional summand would leave a three-dimensional orthogonal complement with spectra \(1,\zeta^{\pm3}\) and \(1,\zeta^{\pm1}\) for the two odd generators. At embedding \(i=2\) this is a definite real three-space. Its two rotations have principal angles \(2\pi/7\) and \(4\pi/7\); their product cannot be a half-turn because the sum is less than \(\pi\). The product cannot be the identity either. This excludes the remaining split.

Thus the characteristic-zero active constituent is irreducible, as are its conjugates.

As in IX.26b, irreducibility persists under finite-index restriction by Clifford theory and prime dimension seven: a reducible restriction to a normal core would be scalar or a sum of seven permuted characters. Orthogonal self-duality and oddness would make the latter characters all self-dual. Either possibility would give finite image, contrary to an irreducible indefinite real representation with a compact conjugate. The three factors remain distinct by their signatures and cyclic conjugacy.

In particular the finite-index rational commutant is \(F\), and all invariant rational symmetric forms on any finite cover are trace scalings of the same \(F\)-form. The usual countability and positive-definite type-\((0,0)\) fixed-tensor argument gives the same conclusion for very general Hodge endomorphisms.

## 7. Exact optimum for primitive square four

The determinant parity at two forces the trace scalar relative to \(\Phi\) to have odd valuation for degree four. Up to a square write the local form
\[
q_4=\operatorname{Tr}(u\Phi/2),\qquad u\in R^\times.
\]

The lattice \(N_4\) is integral and has discriminant \(2^6\) for this trace form. Its discriminant space is the six-dimensional \(\mathbf F_2\)-space underlying \(W_2\), with nondegenerate alternating form obtained by trace. It is odd because the unit block has odd rank over \(R\).

Suppose \(L\) is any candidate even primitive degree-four K3 lattice over \(\mathbf Z_2\). Its cyclic discriminant group of order four has a unique subgroup of order two, yielding a monodromy-invariant integral unimodular overlattice \(L^+\). It need not contain \(N_4\).

The following comparison argument removes that restriction. Put
\[
I=L^+\cap N_4,\qquad
S=(L^+\cap N_4^\vee)/I.
\]
The volume comparison gives
\[
[L^+:I]=2^3[N_4:I].
\]
Pairing modulo \(\mathbf Z_2\) embeds \(L^+/(L^+\cap N_4^\vee)\) in the dual of \(N_4/I\). Thus \(S\) has dimension at least three. It is isotropic, so its dimension is exactly three. Any stabilizer of \(L\) must therefore stabilize a trace Lagrangian in \(W_2\).

Let \(H\) be that stabilizer's image in \(\mathrm{SL}_2(8)\). It cannot contain an element of order three: such an element acts without fixed vectors on \(W_2\), and the nontrivial irreducible modules for \(C_3\) over \(\mathbf F_2\) have even dimension. A three-dimensional invariant space is impossible.

If \(H\) contains an element of order seven, the two \(k\)-eigenlines of this element are the two distinct irreducible three-dimensional \(\mathbf F_2\)-modules for its action. The Lagrangian is one of them. Thus \(H\) lies in a Borel subgroup. Without an element of order seven it is a 2-group and still lies in a Borel subgroup.

Hence every admissible cover factors through the degree-nine line cover
\[
\mathrm{SL}_2(8)/\operatorname{Stab}(k\text{-line}).
\]

Conversely choose a \(k\)-line in \(W_2\), and take its inverse image in \(N_4^\vee\). It gives an invariant odd unimodular local lattice. For the global rational form use
\[
q_4=\operatorname{Tr}(b'/2);
\]
the dyadic scaling is in the required class, since \(v_2(\det\Phi)=17\). At odd primes take the invariant trace-unimodular lattices of §§1–3. Patching yields an odd unimodular global lattice \(M_4\) of signature \((2,19)\).

Its even sublattice \(L\) has index two. For a characteristic vector \(v\) of \(M_4\), \(v/2\) generates \(L^\vee/L\), of order four, and
\[
v^2\equiv 2-19\equiv-1\pmod8.
\]
Thus its discriminant quadratic form is \(\langle-1/4\rangle\). Gluing to \(\langle4\rangle\) gives the even unimodular K3 lattice.

### The degree-nine cover and its discriminant action

In the nine-letter action both order-seven elements have passport \(7\,1^2\) and the involution has passport \(2^4 1\). Riemann–Hurwitz gives
\[
2g-2=-18+6+4+6=-2.
\]
The parameter cover is rational.

There is no additional discriminant-sign cover. The two odd-order generators have only odd-order powers above the ends. Above the involution there is exactly one unramified sheet with possible nontrivial local sign; the other four points have trivial inertia. A sign character on the punctured rational curve cannot have just one nontrivial local value. Thus the action on \(L^\vee/L\) is trivial.

The monodromy extends to the glued K3 lattice fixing the degree-four vector, without twisting.

This proves the exact minimum **nine**, with genus zero.

## 8. Exact optimum for primitive square two

Now determinant parity forces even scalar valuation relative to \(\Phi\). Write
\[
q_2=\operatorname{Tr}(u\Phi),\qquad u\in R^\times
\]
after a square rescaling.

The lattice \(M\) is even and has discriminant group of order \(2^{15}\). The integral-valued part of the discriminant quadratic space is
\[
D_0=(W_4)_{\mathbf F_2}\perp C_0,
\]
where the form on the first factor is \(\operatorname{tr}( \bar u Q)\), and \(C_0\) is a trivial nondegenerate two-space over \(\mathbf F_2\).

For the latter assertion, the remaining \(k\)-line has bilinear form \(\operatorname{tr}(dxy)\) for \(d\ne0\). Its integral condition is \(\operatorname{tr}(dx^2)=0\). This cuts out the perpendicular of \(d^{-1/2}\), whose self-pairing is \(\operatorname{tr}(1)=1\); hence the perpendicular is nondegenerate.

The trace four-space has dimension twelve and minus type. Indeed a hyperbolic \(k\)-plane transfers to three hyperbolic planes, and the anisotropic norm plane transfers to a minus six-space, by the same 28-zero count as in §6 of the manuscript.

For any even determinant-two lattice \(L\) in this rational space, the comparison argument with \(I=L\cap M\) gives
\[
[L:I]=2^7[M:I],
\qquad
S=(L\cap M^\vee)/I\subset D_0,
\]
with \(\dim_{\mathbf F_2} S\ge7\). It is totally singular. Nondegeneracy bounds its dimension by seven, so equality holds. This also proves \(D_0\) split and \(C_0\) anisotropic, using the existence of a local determinant-two lattice from the rational isometry when applying the construction to \(b'\).

Conversely, the inverse image of a maximal singular seven-space is an even lattice of determinant two.

Put
\[
T=S\cap (W_4)_{\mathbf F_2}.
\]
The minus type and dimension bound give \(\dim T=5\). The induced action of any stabilizer on \(T^\perp/T\) is trivial, since this two-space is identified by the graph of \(S/T\) with the fixed anisotropic plane \(C_0\).

### The exact stabilizer bound

Use \(G=\mathrm{SL}_2(64)\) in its Hermitian four-space model. For a split torus \(\operatorname{diag}(a,a^{-1})\), the four eigenweights on \(W_4\) are
\[
a^9,\ a^{-9},\ a^7,\ a^{-7}.
\]
The same formula over a splitting extension applies for a nonsplit torus.

Let \(H\) stabilize \(S\).

* An element of order five or thirteen has no fixed vector on the four-space. It cannot act trivially on the necessary nonzero subquotient \(T^\perp/T\), by semisimplicity in odd order.
* An element of order three has moving rank two over \(k\), hence six over \(\mathbf F_2\). On that moving summand the intersection with \(T\) must be its own perpendicular, since the residual quotient is fixed. This would be a three-dimensional fixed-point-free \(C_3\)-module over \(\mathbf F_2\), impossible.
* If an element of order seven occurs, its moving summand again has dimension six over \(\mathbf F_2\). The required invariant three-space in it must be one of its two distinct irreducible \(k\)-eigenlines. Thus \(T\) contains a \(k\)-line. Every \(k\)-subspace contained in \(T\) is totally singular for the \(k\)-quadratic form, by trace nondegeneracy and scalar multiplication. The four-space has Witt index one; hence this line is unique and is preserved by \(H\).

In the last case \(H\) is in the stabilizer of a singular \(k\)-line, a Borel of \(\mathrm{SL}_2(64)\). Its diagonal image cannot have a factor three, so it lies in \(k^\times\subset K_0^\times\). In the absence of order seven the preceding exclusions make \(H\) a 2-group, which is contained in a Sylow unipotent subgroup.

Therefore every eligible subgroup is contained in a conjugate of
\[
H_*=(K_0,+)\rtimes k^\times,\qquad |H_*|=64\cdot7=448.
\]
This yields the index bound
\[
[G:H_*]=\frac{64(64^2-1)}{448}=\boxed{585}.
\]

It is attained. Fix a singular \(k\)-line \(J\) in \(W_4\). The subgroup \(H_*\) acts trivially on \(J^\perp/J\): in the Hermitian presentation the diagonal action on the residual norm plane is \(a/\bar a\), trivial for \(a\in k^\times\), and the unipotent radical acts trivially there as well. Pick a maximal singular trace subspace containing \(J\) in \(D_0\). Its quotient by \(J\) is fixed, so the entire subspace is stabilized by \(H_*\).

For the prescribed global form \(\operatorname{Tr}b'\), take the corresponding local overlattice and patch at the odd places as before. An even lattice of signature \((2,19)\) and determinant \(-2\) has the required discriminant form \(\langle-1/2\rangle\): split off ten even unimodular binary blocks at two, each of determinant \(-1\bmod4\), leaving a line \(2v\) with \(v=-1\bmod4\). Glue to \(\langle2\rangle\). The discriminant action is automatically trivial.

### The genus of the minimum cover

The 585 cosets can be realized as the nonzero vectors of \(K_0^2\) modulo the seven-element scalar group \(k^\times\).

An involution fixes the nine \(k\)-lines in its unique fixed \(K_0\)-line. An order-seven element fixes eighteen such lines in its two eigenspaces. An order-21 element has no fixed lines, and among its nonidentity powers only the six powers of order seven fix lines.

The respective numbers of cycles of \(A,C,B\) are thus
\[
\frac{585+6\cdot18}{21}=33,\qquad
\frac{585+9}{2}=297,\qquad
\frac{585+6\cdot18}{7}=99.
\]
Equivalently the passports are
\[
21^{27}3^6,\qquad 2^{288}1^9,\qquad 7^{81}1^{18}.
\]
Riemann–Hurwitz gives
\[
g=1+\frac{585-33-297-99}{2}=\boxed{79}.
\]

Every admissible parameter cover factors through this positive-genus cover, so no rational parameter change of any degree works for primitive square two.

## 9. Other degrees and the coefficient ray

For a primitive polarization of arbitrary positive even square \(d\), the dyadic discriminant group of its complement is cyclic of order \(2^m\), \(m=v_2(d)\).

If \(m\) is even, its unique subgroup of order \(2^{m/2}\) gives a bilinear unimodular overlattice. The degree-four obstruction of §7 applies.

If \(m\) is odd, the unique subgroup of order \(2^{(m-1)/2}\) gives an even determinant-two overlattice. Evenness follows immediately by evaluating the cyclic discriminant form on the generator of this subgroup. The degree-two obstruction of §8 applies.

These are characteristic subgroups, so passing to these overlattices does not increase the monodromy-stabilizer index.

Thus the original \(c\)-line cannot support a primitive integral K3 realization of **any** degree. Scalar signs do not change the lattice stabilizers. Nor can extra branch values help: remove them from the target before applying the covering-group argument, then compactify the resulting factorization.

For the coefficient parameter \(k\) with \(c=\alpha^2 k^3\), each residual group remains full. The pullback subgroup is normal of index three on the three-punctured sphere, and neither residual simple group has a quotient of order three.

The quarter-degree cover now has two inertia elements of order seven and three involutions in its nine-letter action. Thus
\[
2g-2=-18+2\cdot6+3\cdot4=6,
\qquad g=4.
\]
For the 585-letter cover the two order-seven elements have 99 cycles each, and the three involutions 297 cycles each. Hence
\[
g=1+\frac{3\cdot585-2\cdot99-3\cdot297}{2}=334.
\]
The attaining lattices pull back to these covers; the same subgroup bounds give optimality.

## 10. From the attaining lattices to actual K3 families

The global gluing constructions give integral primitive K3 complements, not only rational quadratic spaces. Their monodromies extend to the unimodular K3 lattice fixing the primitive polarization and preserve the chosen component of the period domain.

The standard finite-level period argument now gives actual smooth projective families over the attaining covers after deleting finitely many additional parameter values.

For clarity:

1. Pass temporarily to a sufficiently deep torsion-free normal level subgroup.
2. The period map extends to the compactified level curve because the endpoint monodromies are finite. After killing them, the local lifts extend by boundedness; a supporting-functional argument keeps the limits in the interior of the period domain.
3. The root arrangement is locally finite. No root is identically orthogonal to the period because the active constituent is irreducible and every nonzero rational vector has nonzero projection there.
4. Delete the finite inverse image of the root arrangement and use the inverse polarized K3 period map at level.
5. Descend by change of marking. The auxiliary level cover is for construction; it is not an additional lattice-orbit cover.

The relevant algebraic level and ample-locus statements are [Madapusi Pera, §§2.1–2.3, Proposition 2.11 and Corollary 4.15](https://arxiv.org/pdf/1301.6326#page=21), together with complex global Torelli and period surjectivity. An obstruction to lifting the relative Picard section to a line bundle vanishes over a smooth complex curve by [Stacks, Theorem 59.68.5](https://stacks.math.columbia.edu/tag/03RM).

Very general Picard number one follows by countable hyperplane avoidance. The Hodge endomorphism field is \(F\) by the commutant argument above, or by [Zarhin's K3-type endomorphism theorem](https://doi.org/10.1515/crll.1983.341.193) and rank. At very general degree-four points the primitive polarization is very ample.

The degree-two and degree-four rational forms used here are \(\operatorname{Tr}b'\) and \(\operatorname{Tr}(b'/2)\). Their determinant classes differ. This comparison is a Hodge similarity, not a rational Hodge isometry and not a Buskin transfer.

## 11. The Hodge degree and the return obstruction

The dyadic result is already enough to separate the Macbeath situation from IX.32b. It is useful to compute the Hodge degree as well.

Use the upper-extension convention of IX.27: if the positive covering generator acts on the limiting two-form by \(\exp(2\pi i\alpha)\), then
\[
d=\deg L=\delta+\sum\alpha_p
\]
for the upper Hodge line. See [Fujino–Fujisawa, §2.14 and Theorem 2.15](https://arxiv.org/pdf/2304.00672#page=10). This is the upper extension with residues in \((-1,0]\).

### Selecting the positive eigenplanes

At the active embedding \(\theta=2\cos(2\pi/7)\), the five-dimensional second collar summand at \(c=0\) has the three Gram factors
\[
b_0>0,\qquad b_2<0,\qquad b_3>0
\]
in the common orientation of §2. The real principal coefficient form can be taken positive definite. The fixed line and the \(m=\pm3\) plane have the same sign. Since the total positive index after polarization is two, that common sign must become negative; the \(m=\pm2\) plane is positive. Thus
\[
\alpha_0\in\{2/7,5/7\}.
\]

At infinity, the fixed three-space is the trivial principal zero-inertia summand in the \(s=cr\) collar. It is the tensor of \(P^{g_0}\) with the same three-point untwisted rank-one parabolic term with factor \(b_0\). It is negative definite. Therefore
\[
\alpha_\infty\in\{1/7,6/7\}.
\]

At one, the four-dimensional negative eigenspace of the involution is negative definite for the polarized form, either by the ordinary double point vanishing cycles, or directly by the cocycles supported on \(l,b\) with values \(w\otimes e,w\otimes e\), \(w\in P^{g_1=-1}\). Their form is a positive coefficient multiple of \(1/(1+\theta)\) in the uncorrected orientation, the sign of \(b_0\). Hence
\[
\alpha_1=0.
\]

### Determining the signs and degree

Take an orbifold cover killing the three inertias with exact orders \(21,2,7\). The compact extended active VHS is nonunitary and irreducible. The weight-two Arakelov bound, applied on this compact cover and divided by its degree, gives
\[
0<\delta\le
-2+(1-1/21)+(1-1/2)+(1-1/7)
=\frac{13}{42}.
\]
See [Viehweg, Corollary 3.2 and Lemma 3.3](https://arxiv.org/pdf/0812.3350#page=5). The hypotheses here are satisfied after filling the finite-monodromy punctures.

Since \(d=\delta+\alpha_0+\alpha_\infty\) is an integer, the only possible choice is
\[
\boxed{(\alpha_0,\alpha_1,\alpha_\infty)=(5/7,0,1/7),\quad
 d=1,\quad \delta=1/7.}
\]

On the nine-letter cover the upper degree becomes
\[
d_9=
9\cdot\frac17+
2\cdot\frac57+
2\cdot\frac17
=3.
\]
On the degree-585 cover the 27 indices of length 21 and 81 indices of length seven kill their respective characters. The six indices of length three over zero contribute \(6/7\), and the eighteen fixed letters over infinity contribute \(18/7\). Thus
\[
d_{585}=\frac{585+6+18}{7}=87.
\]

More generally every integral primitive realization has parameter degree at least nine. Its orbifold Hodge degree is consequently at least \(9/7>1\), unchanged by finite sign twists. Its upper Hodge degree, being integral and at least the orbifold degree, is at least two. For a rational base, a smooth projective threefold model therefore has nonzero holomorphic three-forms already from \(H^0(\omega_{\mathbf P^1}\otimes L)\). It cannot be uniruled. A positive-genus base also precludes uniruledness for a threefold fibred in K3s, since a covering family of rational curves would have to be vertical.

This excludes precisely the **whole-threefold uniruledness** route used in the quartic return construction. It does not exclude a more selective coniveau-one summand, an algebraic correspondence from a different construction, or an isolated coincidence of periods.

## 12. Recommended changes to the manuscript

1. Retain the statement of §§5–6. There is no correction required to the rational determinant, ramified-place calculation, or intrinsic level-two assertion.
2. Replace or supplement the seven-adic norm-plane calculation by the integral residual-descent proof in §2 of this review.
3. State explicitly that the degree-two realization of §5 is initially fibrewise and rational. The minimum integral cover has degree 585 and genus 79.
4. Add the separate quartic realization on the degree-nine rational cover, identifying its residual line action rather than calling it the original Macbeath cover.
5. Distinguish the \(c\)-sphere from the cubic coefficient ray whenever claiming a rational base.
6. Record the Hodge-degree obstruction before attempting the IX.32b return mechanism on these new integral realizations.

**Overall correctness: correct.** The rational and level-two claims under review are valid. The stronger integral calculation gives a sharp distinction between a rational degree-nine quartic realization and the necessarily positive-genus degree-two realization, without resolving the missing algebraicity bridge.
