# Referee report: `ix-rigid-period.md`

**Verdict: correct.** I find no mathematical obstruction to the realization, the correspondence descent, or the sharp index \(600\,210\). In particular, the descent genuinely produces an algebraic projector over the original complex base, not merely a projector on the covering curve. It does **not** produce the missing nonscalar real multiplication correspondence.

I give independent arithmetic checks below, including a proof of the residual orthogonal group without the orbit enumeration, and a shorter proof of the lower bound in the difficult \(j=0\) case.

## 1. Hodge-theoretic hypotheses

The fixed-part argument is valid. Schmid's theorem applies to the polarizable variation of endomorphisms after choosing an invariant lattice. Its precise flat-component assertion is recalled in [Frediani–Ghigi–Pirola, Theorem 2.10](https://arxiv.org/pdf/1710.03531#page=4).

The arguments that require attention are as follows.

* The three complex representations are pairwise inequivalent. An equivalence between the active and a definite representation contradicts uniqueness of the invariant Hermitian form up to real scalar. Equivalence between the two definite representations would, by conjugating their matrices in the normal closure of \(E\), give a forbidden equivalence with the active representation.
* The finite-index assertion does not require an algebraic-monodromy classification. For a normal subgroup of finite index, the restriction of the irreducible seven-space is semisimple: sum the translates of any simple submodule. Transitivity on isotypic components and primality of seven leave, in the reducible case, only a scalar representation or seven distinct characters. In the second case the inverse-character involution has a fixed point and commutes with the transitive permutation action, so all characters are self-dual. Both alternatives force finite image, which is impossible for the irreducible indefinite representation. Passing to the normal core handles arbitrary finite-index subgroups.
* Consequently the rational commutant remains \(E\). The Hodge circle acts on this algebra by automorphisms, hence trivially since \(E_{\mathbf R}=\mathbf R^3\). This justifies Hodge compatibility rather than assuming that every flat endomorphism is Hodge.
* At a point with no rational primitive \((1,1)\) vector, simplicity follows by orthogonal decomposition. The endomorphism algebra embeds faithfully into the scalar endomorphisms of \(H^{2,0}\). It is a field containing \(E\), of degree dividing 21. The positive adjoint involution is trivial by odd degree. Degree 21 is impossible because the same real character would have to accommodate both \(H^{2,0}\) and \(H^{0,2}\) in an eigenspace of dimension one.

Thus \(\operatorname{End}_{\mathrm{HS}}T_{\mathbf Q}=E\) at **every** Picard-one member, not just very generally. Comparing two polarizations at one such member gives a totally positive element of \(E\). Since the polarizations and the \(E\)-action are flat, equality at that member extends over the connected base. This also justifies allowing all positive trace scalars in the index lower bound.

## 2. The fixed-form arithmetic criterion

The claimed criterion (1) is correct. In particular, it is a statement about a **fixed** seven-dimensional \(E\)-form up to scalar, stronger than an existence theorem in which the transferred form may be varied arbitrarily.

For the target lattice
\[
L=2H\oplus2E_8(-1)\oplus\langle-2\rangle
\]
one has determinant \(-2\) and Hasse invariant \((-1,-1)\). This follows immediately from the rational diagonalization of \(E_8(-1)\); compare [Bayer-Fluckiger–van Geemen–Schütt, §§3–6](https://arxiv.org/pdf/2401.04072).

For rank 21, the change under a rational scalar is
\[
20(c,\det q)+210(c,c)=0.
\]
At an odd cubic field place, restriction on square classes is an isomorphism, because both groups have order four and norm composed with restriction is cubing. Hence no allowed scalar can alter the Hasse invariant there.

I checked the less immediate sufficiency argument as well. For a local field factor \(K_i/K\) of degree \(d\), the transfer of \(\langle1,-y\rangle\) has rank \(2d\) and determinant \((-1)^dNy\) modulo squares. The difference between its Hasse invariant and that after rescaling by \(c\in K^\times\) is
\[
(c,(-1)^d Ny)+d(c,c)=(c,Ny).
\]
This proves that transfer on \(I^2\) is nonzero and therefore an isomorphism, as asserted. The quadratic function on the norm kernel has polar form the direct sum of the local Hilbert pairings. The kernel is the orthogonal complement of the nondegenerate diagonal copy of the base square classes, so the restricted pairing is nondegenerate. Its dimension is \(2r-2\) at odd primes and \(2r\) at 2 for \(r\) field factors. Thus both Hasse choices occur except at precisely the stated odd cubic field places.

The Witt-index reformulation follows by transferring
\(3H+\langle-\det\Phi\rangle\). Its line transfer is isotropic by the interpolation identity for \(1/f'(z)\) together with the square-class isomorphism. Its transfer is therefore \(10H+\langle b\rangle\), of Hasse invariant zero at an odd prime. The other Witt class changes that invariant.

Finally, the ray-class construction correctly leaves at most one uncontrolled rational prime. Hilbert reciprocity settles that prime before the harmless rational determinant adjustment. No missing local-global assumption is needed.

## 3. Finite level and actual K3 families

The distinction between the lattice-stabilizing cover and the auxiliary level cover is essential and is handled correctly.

The sandwich argument gives a finite orbit of the desired integral lattice. Since its discriminant group is \(\mathbf Z/2\), the lattice stabilizer extends to the full K3 lattice fixing the degree-two class. The period component is preserved.

The auxiliary neat level kills finite peripheral monodromies, so the lifted period map extends to the compactified curve. The bounded convex realization and supporting-functional maximum principle ensure that the extension lands in the domain, not merely its boundary. Algebraicity follows from the graph theorem.

The relevant reference for descent is the **period stack**, not just the coarse orthogonal quotient. In particular:

* [Di Lorenzo–Fringuelli–Vistoli, §§1.7–1.12](https://arxiv.org/pdf/2305.07574#page=3) describe the stack quotient, the representable étale period morphism, and the ample open where it is an isomorphism.
* [Madapusi Pera, §§2.1, 2.10–2.11, 3.1–3.2, 4.2–4.3, Corollary 4.15](https://arxiv.org/pdf/1301.6326) supplies the level construction, tautological integral local system, and open immersion. His orthogonal Shimura formulation uses the determinant cover; the full stack formulation in the submission avoids losing the degree-two ineffective stabilizer.
* [Huybrechts, Chapters 6–7](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf) gives the marked period surjectivity and polarized Torelli statements.

If the connected auxiliary cover has deck group only a subgroup of the full change-of-level group, one simply extends its structure group to obtain the corresponding full finite level torsor. This gives the equivariant map to the stack, with its actual local system. A finite level structure should not be confused with a globally constant integral marking, which would be impossible for these infinite-monodromy examples.

Local finiteness of the root arrangement on compact subsets, compactness of the extended level curve, and exclusion of an identically orthogonal root give finitely many wall parameters. Removing their images downstairs is legitimate. The polarization section lifts to a line bundle by [Stacks, Theorem 59.68.5](https://stacks.math.columbia.edu/tag/03RM), producing a projective family of schemes on the ample open.

The continuation across the walls is also sound. For the representable étale pullback over \(B\), choose one point over each wall and a scheme étale neighborhood containing no other point over that wall. On the self-overlap the two maps agree over the wall by this choice and elsewhere by the unique ample lift. The open diagonal makes this equality an equality of morphisms. Étale descent gives a global section without requiring separatedness of the quasi-polarized moduli stack.

The qualification “smooth proper algebraic spaces” is necessary: an actual wall prevents any relatively ample class in this extension, because its very general class would be a multiple of \(h\).

## 4. Algebraic correspondence descent on the original base

**This is a genuine descent by cycles.**

Let \(P=B^\circ\times_{U^\circ} B^\circ\). On each component of \(P\), the prescribed isometries
\[
m_{cb}=\alpha_c\alpha_b^{-1}\ \text{on primitive cohomology},
\qquad h_b\longmapsto h_c
\]
give one flat rational class in the degree-four cohomology of the relative product. The common scaled polarization is indispensable here.

[Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852#page=2) applies to precisely the pure \(H^2\otimes H^2\) class of a rational Hodge isometry of projective K3s. See also [Huybrechts, Theorems 0.1–0.2](https://arxiv.org/pdf/1705.04063#page=2). Thus the desired class is algebraic on every complex fibre, not just on a distinguished fibre.

The spread argument is valid:

1. Use countably many products of relative Hilbert schemes with rational coefficients, stratified into connected smooth locally closed pieces.
2. On each piece, equality of the universal cycle class with the pulled-back flat class is locally constant and therefore constant.
3. The matching pieces cover the complex points of the pair curve. If none dominated, their images would be a countable union of finite sets.
4. A closed point of the generic fibre of a dominating matching piece gives a finite extension of the function field. Spread over a dense open, push forward, and divide by the extension degree.
5. Take closure over the omitted points. Its global Betti class restricts to a section of the smooth proper local system, so equality on the dense open implies equality everywhere.

This does not use the variational Hodge conjecture. It uses algebraicity on all the fibres and countability of the cycle parameter spaces.

The pair curve already parametrizes every ordered pair of sheets. Therefore its resulting relative cycles are cycles on \(X\times_{U^\circ}X\), with no Galois assumption. Subtracting \(h_b\boxtimes h_c/2\) and dividing by \(d\) gives
\[
e_{cb}=\frac1d\alpha_c\alpha_b^{-1}\pi_b.
\]
Matrix multiplication gives
\[
(e^2)_{cb}
 =\frac1{d^2}\sum_{a\mid u}
 \alpha_c\alpha_a^{-1}\pi_a\alpha_a\alpha_b^{-1}\pi_b
 =e_{cb}.
\]
The image is the diagonal copy of the original \(V\), and the correspondence vanishes in all other degrees.

Moreover, for the relative product over the affine curve the only potentially additional Leray term in degree four would be \(H^1(R^3)\), which vanishes. Hence the edge map \(H^4\to H^0(R^4)\) is an isomorphism. This proves the global Betti correspondence identity, not merely its fibrewise analogue.

Taking closures on the smooth proper algebraic-space continuation gives the same conclusion over all of \(U\). If one insists on projective schemes, the stated middle-extension formulation is exactly the available conclusion at the additional points.

Two distinctions should be retained:

* The diagonal embedding scales the polarization by \(d\); the summand assertion is one of rational VHS, not generally an isometric embedding with its original polarization.
* The construction gives an idempotent modulo homological equivalence, not a Chow-idempotent.

### What remains missing for rational HC

At a Picard-one point, any other rational Hodge isometry between the same two sheets, transported to \(V\), differs from the chosen one by an element \(a\in E\) with \(a^2=1\). Thus the entire algebra generated by these isometries on the primitive blocks is contained in
\[
M_d(\mathbf Q)\otimes 1_E.
\]
Its diagonal averaging corner is just \(\mathbf Qe\). In particular even allowing arbitrary compositions and rational sums of these sheetwise Buskin correspondences gives no nonscalar RM endomorphism.

A genuinely additional algebraic correspondence \(Z\) with nonscalar compressed action \(eZe\) is required. Conversely, if one exists, the proposed extraction by \(d\) times a diagonal block is correct. A nonscalar element generates the cubic field, so this would suffice for the rational Hodge conjecture on the K3 square.

## 5. Independent arithmetic verification of the two forms

Write \(b=t^2-2\), \(c=1-t-t^2\), and \(s=X+X^{-1}\). Then
\[
t+b+c=-1,\qquad tbc=1,\qquad
t^2=b+2,\quad b^2=c+2,\quad c^2=t+2.
\]

The two polynomial pairs are \(f=(X-1)X^3F(s)\), \(g=(X+1)X^3G(s)\), where
\[
\begin{array}{c|cc}
 &F&G\\ \hline
\mathrm I&s(s+1)(s-b)&(s^2-s-1)(s+c)\\
\mathrm {II}&(s+1)(s^2+bs+c-1)&s(s+t)(s+b).
\end{array}
\]

For a root \(\lambda\) of \(f\), put \(r_\lambda=g(\lambda)/(\lambda f'(\lambda))\). The Toeplitz matrix in the submission has entries
\[
G_{ij}=\sum_{\lambda}r_\lambda\lambda^{i-j}.
\]
The two Vandermonde determinants cancel the product of the derivative factors, giving
\[
\det G=\prod_{f(\lambda)=0}g(\lambda)
 =-2G(2)F(-2)\operatorname{Res}(F,G)^2.
\]

Direct substitution gives
\[
\begin{array}{c|ccc}
 &G(2)&F(-2)&\operatorname{Res}(F,G)\\ \hline
\mathrm I&b^2&-2t^2&c(1+t)\\
\mathrm {II}&2(1+t)^2&-(b-1)^2&t(1+t)/(b-1).
\end{array}
\]
For example, the first resultant follows from
\((b^2-b-1)(c-1)=1\); for the second use
\((t^2-t-1)(1-b)=-1\) and \(t^2b=(b-1)^{-1}\).
Consequently
\[
\det G_{\mathrm I}=4(1+t)^2,\qquad
\det G_{\mathrm {II}}=4t^2(1+t)^4
 =4(1+3t+t^2)^2.
\]

There is also a shorter signature check than expanding all the leading minors. For the three nonreal inverse pairs ordered by increasing positive argument, the signs of the respective real two-dimensional blocks are those of
\[
r_\lambda=\frac{G(s)}{(s-2)F'(s)}.
\]
If \(i=1,2,3\) and \(n_i\) counts positive beta arguments smaller than the \(i\)-th positive alpha argument, the sign is \((-1)^{n_i+i}\). The \(+1\) root has positive weight. At the active embedding the \(n_i\) are \((2,2,3)\) and \((0,2,3)\), respectively. At the other embeddings they are \((1,2,3)\). Thus \(-G\) has precisely the stated signatures.

The Hodge numbers themselves agree with [Fedorov, Proposition 2.6 and Theorem 1](https://arxiv.org/pdf/1505.01704#page=4): the active arrays are \((0,-1,0,0,0,1,0)\) and \((1,0,0,0,0,0,-1)\); the two other arrays vanish. The real model and uniqueness up to shift give the required real VHS.

Since \(t,1+t\) are units and \(\Delta_E=49\),
\[
\det(\operatorname{Tr}\Phi)=-64\cdot7^{14}.
\]
At all odd primes one can check the Hasse invariant simultaneously by taking the lattice
\[
(2-t)^{-1}\mathcal O_E^7.
\]
The different is \((2-t)^2\), and the Gram determinant is an odd-place unit, so this lattice is trace self-dual there. Thus all odd Hasse invariants vanish, including the one at 7. Reciprocity settles 2, and rescaling by 2 gives determinant square class \(-2\). Hence
\[
2\operatorname{Tr}\Phi\simeq L_{\mathbf Q}.
\]

## 6. Independent proof of the residual group, without enumeration

Let \(k=\mathbf F_8\), encoded as in the submission by \(1,t,t^2\) represented by bits \(1,2,4\). The powers \(t^0,\ldots,t^6\) have encodings
\[
1,2,4,5,7,3,6.
\]
In the following finite-field computations numerals denote these bit encodings.

The reduced first rows of the polar Gram matrices are
\[
(0,3,0,5,4,4,2),\qquad
(0,3,5,5,4,3,7).
\]
These follow immediately from the recurrence for \(g/f\). The leading six-space is nonsingular in each case. Its vectors \(e_0,\ldots,e_5\) form a basis of \(W\), with \(Q(e_i)=1\).

For reproducibility, orthogonalize successive pairs. For a pair \(x,y\) with \(B(x,y)=a\ne0\), replace each remaining \(z\) by
\[
z+\frac{B(z,y)}a x+\frac{B(z,x)}a y.
\]
The triples \((Q(x),Q(y),B(x,y))\) at the three steps are
\[
\begin{array}{c|ccc}
\mathrm I&(1,1,3)&(0,4,6)&(2,2,3)\\
\mathrm {II}&(1,1,3)&(0,3,4)&(0,6,5).
\end{array}
\]
The respective determinants are \(7,6\) in the bit encoding. The Arf sums \(\sum Q(x)Q(y)/B(x,y)^2\) are \(1,7\); both have absolute trace one. This proves minus type independently.

Here is a group-theoretic verification of fullness. Write \(\sigma_x\) for the characteristic-two symmetry with nonsingular axis \(x\). The group contains all \(\sigma_{e_i}\) by conjugating the initial reflection by \(A\). Every adjacent pair has pairing \(3\), so its span is anisotropic: \(\operatorname{tr}(1/3^2)=1\). The product of the two symmetries has determinant one and trace \(3^2=5\); its order divides nine and is neither one nor three. Hence it has order nine. Each adjacent pair therefore generates its full dihedral plane group of order 18.

The following three-space observation allows induction. Suppose \(P\) is such an anisotropic plane, and \(z\) is nonsingular outside it with \(B(z,P)\ne0\). The symmetries of \(P\), together with \(\sigma_z\), generate all symmetries with axes in \(P+kz\). The restriction statement is the elementary maximality argument of [Brooksbank–Ferrara–Leemans, Lemma 3.4](https://arxiv.org/pdf/1709.02219#page=5). Here are details specialized to \(k\), including the possible ambient radical issue.

* If the radical line is singular, write \(z=p+r\) with \(r\) radical and \(0\ne p\in P\). The product \(\sigma_z\sigma_p\) induces a nonzero shear \(P\to kr\). The rotations of order nine act irreducibly on the six-dimensional \(\mathbf F_2\)-space underlying \(P\), since \(\operatorname{ord}_9(2)=6\). Their conjugates generate all shears, hence all needed symmetries by conjugation.
* If the radical is nonsingular, the induced group on the quotient contains the dihedral group of order 18 and an element outside it in \(\mathrm{SL}_2(8)\). It is the whole group: its number of Sylow 3-subgroups divides 28 and is \(1\bmod 9\), since the rotation group of order nine acts freely on the other Sylow 3-subgroups. The only possibilities are 1 and 28, and 1 is excluded by the extra element. The action is therefore transitive on the nonradical norm-one vectors of the three-space, giving their ambient symmetries by conjugation.
* For the remaining nonsingular radical vector \(r\), normalize \(Q(r)=1\). Choose \(0\ne p\in P\) and three distinct nonzero \(\lambda_i\in k\) summing to zero. Choose \(c_i^2=\lambda_i^{-1}+Q(p)\). Then
  \[
  \prod_{i=1}^3\sigma_{p+c_i r}=\sigma_r.
  \]
  Indeed the axes are mutually polar-orthogonal and the three coefficients in the sum of the rank-one operators are respectively \(\sum\lambda_i=0\), \(\sum\lambda_i c_i=0\), and \(\sum\lambda_i c_i^2=1\).

For the induction let \(D=\langle e_0,\ldots,e_i\rangle\) already support all its nonsingular symmetries, set \(x=e_i\), \(y=e_{i+1}\), and take a nonsingular target \(w=u+\lambda y\), \(\lambda\ne0\), \(u\in D\). If \(B(u,x)\ne0\), choose \(c\) with \(u+cx\) nonsingular and apply the three-space observation to \(\langle x,y\rangle\) and \(u+cx\). If \(B(u,x)=0\), then \(B(w,x)\ne0\). Choose a nonsingular \(v\in D\) pairing nontrivially with both \(x\) and \(w\); this is possible by starting with \(B(v_0,x)\ne0\) and varying \(v_0+cx\), excluding at most three scalars. Reflecting \(w\) in \(v\) reduces to the preceding case. Conjugate back.

This proves the presence of every nonsingular symmetry. These generate \(O^-_6(8)\), either by the stabilizer argument in the submission or the generation theorem cited in the same source. Thus the asserted group does not depend on trusting a computational orbit count.

## 7. Sharp minimum of the lattice orbit

The initial lattice reduction and the argument for arbitrary lattices, not just overlattices, are correct.

The sixth and seventh determinants show that adjoining half the residual radical produces a unimodular \(\mathcal O\)-lattice \(M\). Since 2 is inert, determinant parity forces \(v_2(a)\) odd. After a square adjustment write \(a=2u\) with \(u\) a unit.

The integer-valued part of the resulting discriminant form is the orthogonal sum of the eighteen-dimensional trace space \(W_{\mathbf F_2}\) and a fixed nonsingular two-space \(C_0\). The trace form has minus type: its final norm plane over \(k\) has exactly \(1+3\cdot9=28\) trace-zero vectors, the minus count in dimension six over \(\mathbf F_2\). Scaling by \(\bar u\) is immaterial, by multiplication with its square root.

For any even determinant-two lattice \(T\) let \(I=T\cap M\). The determinant identity and the pairing injection give
\[
[T:I]=2^{10}[M:I],\qquad
[T:T\cap M^*]\le [M:I].
\]
Hence \(S=(T\cap M^*)/I\) is totally singular of dimension at least ten. Nondegeneracy of the twenty-space forces equality. Existence of \(T\) from the rational isometry proves that the twenty-space is split and \(C_0\) anisotropic. Conversely every maximal singular \(S\) gives an even determinant-two overlattice, and the association \(T\mapsto S\) is equivariant. This proves that minimizing the finite orbit really does give the minimum among **all** the local lattices.

Let \(T_0=S\cap W\), of dimension eight over \(\mathbf F_2\). The stabilizer acts trivially on the anisotropic quotient \(T_0^\perp/T_0\), by the graph description in the submission. Let \(J\) be the largest \(k\)-subspace of \(T_0\).

The order and incidence counts are
\[
\begin{aligned}
|G|&=2\cdot8^6(8^3+1)(8^2-1)(8^4-1)\\
&=2^{19}3^7\,5\,7^2\,13\,19,\\
N_1&=(8^3+1)(8^2-1)/7=4617,\\
N_2&=4617\cdot65/9=33345.
\end{aligned}
\]

### Case \(j=2\)

After quotienting by \(J\), the residual \(k\)-plane is anisotropic. Its group is dihedral of order 18. Nonidentity rotations have no fixed vectors and odd order, so cannot act identically on the nonzero residual anisotropic subquotient.

There is a particularly short way to exclude a reflection. Normalize its axis \(v\) to have \(Q(v)=1\). Write \(S'\) for the maximal singular subspace in the residual trace space plus \(C_0\). Put
\[
Y=\{B(x,v):(x,c)\in S'\}\subset k.
\]
Since \(S'=S'^\perp\), its trace annihilator is
\[
Y^\perp=\{\lambda:\;(\lambda v,0)\in S'\}.
\]
Singularity gives \(Y^\perp\subseteq\ker\operatorname{tr}\), hence \(1\in Y\). If the reflection stabilized \(S'\), subtracting the image of a vector with pairing one would put \((v,0)\) in \(S'\), contrary to \(\operatorname{tr}(1)=1\).

Thus the residual stabilizer is trivial. The plane parabolic surjects onto this dihedral group, and its kernel preserves every such \(S\). The orbit length is exactly
\[
33345\cdot18=\boxed{600210}.
\]
Such \(S\) exist by extending the singular six-dimensional trace subspace underlying \(J\) to a maximal singular subspace of the split twenty-space.

### Cases \(j=1,0\): shorter independent lower bounds

In either residual dimension, a Sylow 2-subgroup of the stabilizer fixes a singular \(k\)-line because the number of such lines is odd. Use the first radical \(n_b\) of the submission. For the residual maximal singular trace subspace \(T'\), its last-coordinate image \(Y\) is nonzero when \(T'\) contains no \(k\)-line, and the middle projection \(Z\) of its zero-last-coordinate part has dimension \(\dim_{\mathbf F_2}T'-3\). This follows from \((T')^\perp\cap ke=T'\cap ke\). The condition \(Yb\subseteq Z\) bounds the radical intersection by \(2^{\dim Z}\).

For \(j=1\), the residual space has dimension four over \(k\), and \(\dim T'=5\). The radical intersection has order at most \(2^2\); the remaining anisotropic plane group has 2-part two. The odd part of the stabilizer divides \(|\mathrm{GL}_5(2)|\), since the kernel on \(T'\) is unipotent by the fixed residual quotient and duality. In particular 13 is absent. This gives
\[
[G:\operatorname{Stab}(S)]\ge4617\cdot2^{7-3}\cdot13
=960336>600210.
\]

For \(j=0\), the radical intersection has order at most \(2^5\), and the residual \(O^-_4(8)\) has 2-part \(2^7\). Thus the stabilizer has 2-part at most \(2^{12}\). Its odd part divides \(|\mathrm{GL}_8(2)|\), whose 3-part is \(3^5\) and which lacks 13 and 19.

One extra factor of seven gives a convenient simplification over the submitted case analysis. A Sylow 7-subgroup of \(G\) is the split torus of order \(7^2\) scaling the two hyperbolic pairs independently. If a stabilizer contained one, consider an element scaling just the first pair by \(t,t^{-1}\). Over \(\mathbf F_2\) the two associated three-spaces are inequivalent irreducibles, since the Frobenius orbits of the exponents are \(\{1,2,4\}\) and \(\{6,5,3\}\). The projections to them are polynomials in this element. An invariant \(T_0\) with any nonzero projection therefore contains an entire \(k\)-line. With both projections zero it lies in the remaining nondegenerate twelve-dimensional trace space, whose singular subspaces have dimension at most six. Both alternatives are impossible. Thus the stabilizer lacks at least one factor seven.

Consequently
\[
[G:\operatorname{Stab}(S)]
\ge2^7\cdot3^2\cdot7\cdot13\cdot19
=1991808>600210.
\]
This proves the sharp minimum without the finer Sylow-flag estimates in the submission.

## 8. Attainment and field of definition

Use the invariant odd-place lattices \((2-t)^{-1}\mathcal O_E^7\) and a minimizing dyadic overlattice. Their intersection has determinant \(-2\), is even, and has precisely the asserted orbit. At 2, splitting off ten even unimodular binary blocks leaves \(\langle2v\rangle\) with \(v\equiv-1\bmod4\). The discriminant value is \(-1/2\bmod2\), so gluing with \(\langle2\rangle\) gives the even unimodular K3 lattice and a primitive degree-two vector. The lattice orbit cover therefore attains the geometric bound via the stack construction of §3. Auxiliary neat level need not be retained.

Conversely, any realization on a finite cover gives a stable primitive lattice for one of the permitted positive trace scalars. Removing branch values and mapping fundamental groups back to the original punctured curve cannot increase the subgroup index. Thus branching at additional points cannot lower the minimum.

The optional number-field argument is also valid for the three-puncture examples on a fine cover. In a connected deformation, parallel transport identifies the marked integral local systems. Fixed part makes the flat Hom space a Hodge structure, and its three real eigenspaces for \(E\) are one-dimensional of weight zero, necessarily of type \((0,0)\). The parallel identification is therefore Hodge, so the period maps coincide with their level data. This proves the required isolation. Specialization of cycles on the fixed algebraic relative product preserves the Betti class. This argument does not imply an algebraic parameter with Picard number one, nor descent of a prescribed family to \(\mathbf Q\).

---

**Overall correctness:** correct.  
**Confidence:** 0.98.  
**Remaining mathematical input for Phase IX:** a nonscalar algebraic correspondence on the descended summand, not supplied by the period realization, the finite cover, or the averaging projector.
