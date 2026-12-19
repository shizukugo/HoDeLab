# IX.30 · Independent audit of the high-rank Gaussian construction

**Reviewed:** `research/proofs/ix-gaussian-high.md`, against `research/proofs/ix-cyclotomic-mixed.md`, `research/reviews/ix-cyclo-lattices-ref.md`, and the crossed construction in `research/proofs/vii-mixed-unitary.md`.

**Verdict: correct.** I find no blocking mathematical defect in the three stated results. There is, however, a substantially simpler geometric proof of the principal positive result, and the diagonal obstruction admits an exact general formulation and sharper consequences.

The principal additions are:

1. A **single order-twelve K3 quotient with a fixed genus-five curve** proves the Gaussian half twist for every \(T\) containing \(\mathbf Q(\zeta_{12})\), including Gaussian rank ten. It avoids the crossed three-curve construction entirely.
2. At Gaussian ranks nine and ten, a K3 admits some uniruled diagonal curve quotient retaining a nonzero transcendental tensor **if and only if it admits an automorphism of order three or eleven**. This is a criterion on the actual K3, not merely its Hodge field.
3. The order-eleven isolated-point case really does admit such a quotient. More generally, changing the generator in IX.30 gives direct geometric curve supply for **every actual purely nonsymplectic automorphism of prime order \(p\ge5\)**, including 17 and 19.
4. There is an exact branch-by-branch Kodaira-dimension formula for faithful cyclic diagonal quotients. It accounts for the deficient order-eight singularities without treating noncanonical singularities as sufficient for uniruledness.
5. For the single-surface criterion, the degree over the K3 must be at least three, and the general connected fibre over the elliptic curve must have genus at least ten.

All assertions below concern rational cohomology and rational algebraic correspondences over \(\mathbf C\). None uses a general CM Hodge-conjecture theorem.

## 1. The maximal Gaussian donor

### Geometry and periods

The odd \((4,4)\) double quadric is precisely the construction in [Artebani–Sarti, Example 6.4](https://arxiv.org/pdf/1102.4436#page=22). Their calculation gives the invariant lattice of the covering involution as \(U(2)\), with order-four multiplicities \(r=2,\ell=0,m=10\).

The manuscript's independent count is correct:

- There are twelve odd monomials \(x^a y^b\), \(0\le a,b\le4\), \(a+b\) odd.
- The base locus consists of the four corners.
- The two linear terms at each corner are independent in local coordinates.
- Bertini and the corner calculation give a nonempty smooth open.
- The centralizer of the simultaneous sign involution has dimension two; factor exchange and the disconnected components do not affect this count.

The two ruling pencils recover the degree-two morphism to the quadric up to its base automorphisms. On a fixed K3 there are countably many choices of the two pencil classes and the finite automorphism. Thus the local period image has dimension at least \(11-2=9\), which is the maximum possible dimension of the Gaussian period domain. At a maximum-rank point the holomorphic constant-rank theorem gives an actual open image. This is the same legitimate use of [local Torelli, Huybrechts, Chapter 6, Proposition 2.8](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=107) as in IX.30.

The proposed correction of the holomorphic character is essential and is already correctly incorporated:

\[
g^*\frac{dx\wedge dy}{w}
  =\frac{dx\wedge dy}{iw}
  =-i\frac{dx\wedge dy}{w}.
\]

Use \(s=g^{-1}\) with \([i]\) on the elliptic curve.

### Rational Hermitian transfer

Write \(G=\mathbf Q(i)\). A Hermitian diagonal entry \(c\) has rational trace form \(2c\langle1,1\rangle\). In Gaussian rank ten the trace determinant is therefore a square. The complementary binary form in the K3 lattice has determinant a negative square and signature \((1,1)\), hence is hyperbolic.

Witt cancellation gives an isometry of the rational trace forms. One can recover the Hermitian isometry particularly simply: represent the first diagonal coefficient of one Hermitian form in the other using the rational trace isometry, split the corresponding Gaussian lines, cancel the isometric trace planes and continue.

In lower ranks the spare negative lines give the embedding exactly as in IX.30. No Gaussian determinant condition remains for transfer **to the marked rank-ten donor space**.

The unitary-density and full-transcendental-image arguments are correct. The extension from an isometry of transcendental structures to an isometry of full rational \(H^2\) uses the complementary rational quadratic spaces, and [Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852#page=2) applies to these full Hodge isometries of projective K3 surfaces.

This transfers a geometric splitting when one exists. It does not manufacture such a splitting by itself.

### Resolution and its degree-three cohomology

Let \(B\) be the branch curve. Its genus is nine. The product action of \((s^2,[-1])\) fixes the four curves \(B\times E_i[2]\). The two normal eigenvalues are both \(-1\), so blowing up these curves and taking the quotient gives a smooth threefold \(P\). The exceptional vanishing and ramification orders cancel for the volume form, giving \(K_P\simeq\mathcal O_P\).

The residual involution has sixteen fixed points:

- Four fixed points on \(B\) for \(s\).
- Two fixed points of \([i]\) on \(E_i[2]\).
- Two fixed eigenlines in each exceptional normal projective line.

The local weights before the first blowup are \((-1,-i,i)\). The quotient radial coordinate is squared, so the residual weights at each of the two fixed eigenlines are \((-1,-1,-1)\).

Blowing up these isolated points and dividing gives the claimed smooth projective \(X\). The residual involution negates the volume form of \(P\), but the square extends: the point blowup contributes order four to the squared form and ramification consumes order two. Thus \(\kappa(X)\ge0\). Pullback of pluriforms to \(P\) gives the opposite inequality.

The genus of \(B'=B/\langle\iota\rangle\) is four, since

\[
16=2(2g(B')-2)+4.
\]

The exchanged two-torsion points contribute one copy of \(H^1(B)\); the individually fixed ones contribute two copies of \(H^1(B')\). The exceptional hyperplane-class contribution is unchanged by the finite actions. Point blowups give no \(H^3\).

Consequently the manuscript's algebraic decomposition is correct:

\[
H^3(X)=
 W\oplus H^1(B)(-1)\oplus H^1(B')(-1)^{\oplus2},
\]

at transcendental rank twenty, with

\[
b_3(X)=20+18+16=54.
\]

At Picard jumps the correct unreduced invariant space uses \(V\), not just \(T(Y)\); the excess comes from divisor classes tensored with the elliptic \(H^1\). The manuscript already makes this distinction.

## 2. A simpler proof of the Gaussian second twist

Here is an alternative proof of the central positive result. It uses IX.30's unconditional Eisenstein theorem, but neither the crossed-unitary threefold nor a change of polarization on the K3 to which Buskin is applied.

Put

\[
F=\mathbf Q(\zeta_{12}),\qquad R=F^+=\mathbf Q(\sqrt3),
\qquad G=\mathbf Q(i).
\]

For this section label \(F\) by its embedding on \(H^{2,0}\), with \(\zeta=\exp(2\pi i/12)\).

### 2.1. An order-twelve donor with four-dimensional period image

Take

\[
Y_f:\qquad y^2=x^3+t f(t^2),
\]

where \(f\) is a squarefree polynomial of degree five with nonzero constant term. Use the projective minimal Weierstrass model with fundamental line \(\mathcal O_{\mathbf P^1}(2)\).

The coefficient of the constant Weierstrass term has twelve simple zeros, including zero and infinity. The fibres there are type II; the total surface is smooth. The usual Weierstrass formulas give a K3.

There is a purely nonsymplectic order-twelve automorphism

\[
a(x,y,t)=(\zeta^{-2}x,\zeta^3y,-t).
\]

Indeed all three terms in the equation are multiplied by \(-1\), and

\[
a^*(dt\wedge dx/y)=\zeta^{6-2-3}dt\wedge dx/y
=\zeta\,dt\wedge dx/y.
\]

Its fourth power is an order-three fibre automorphism. Its third power is the order-four elliptic action of the type in [Artebani–Sarti, Example 6.3](https://arxiv.org/pdf/1102.4436#page=21), after the appropriate choice of generator.

The fibre and zero section supply a rank-two invariant lattice. Thus

\[
V_{12}=\ker\Phi_{12}(a^*)
\]

has \(F\)-rank at most five. The family has four parameters after Weierstrass scaling and dilation of \(t\). More intrinsically, its twelve singular values are \(0,\infty\) and five pairs interchanged by the labelled base involution. The choices of the elliptic fibration, zero section and automorphism on a fixed K3 are countable, and the residual continuous base equivalence is one-dimensional.

Local Torelli therefore gives period-image dimension at least four. This forces \(F\)-rank five and an open image in the corresponding four-ball. The very general transcendental rank is twenty.

### 2.2. A fixed curve whose primitive part is Gaussian

Take the fixed genus-five curve

\[
D:\quad v^2=u^{12}-1,\qquad
\tau(u,v)=(\zeta u,v).
\]

The holomorphic differentials \(u^jdu/v\), \(0\le j\le4\), have characters \(1,2,3,4,5\).

The primitive twelfth-root summand

\[
L=\ker\Phi_{12}(\tau^*)\subset H^1(D)
\]

has rank one over \(F\). Its holomorphic characters are \(1,5\), and its antiholomorphic characters are \(7,11\). Both holomorphic characters restrict to the same Gaussian embedding. Hence

\[
L\simeq F\otimes_G H^1(E_i)
\]

as \(F\)-Hodge structures, where \(i\) acts on \(L\) through \(\tau^{3*}\). In particular this is a two-copy Gaussian elliptic isogeny factor.

Both the primitive projector and the identification with the Gaussian weight-one structure are algebraic: the first is a rational polynomial in the deck transformation, the latter follows from weight-one algebraicity.

### 2.3. Uniruledness from two isolated fixed points on the curve

Consider

\[
Z \dashrightarrow (Y_f\times D)/\langle(a^5,\tau)\rangle
\]

with \(Z\) a smooth projective resolution.

At the cusp over \(t=0\), the variables \(x,y\) are local coordinates on \(Y_f\), since the coefficient \(tf(t^2)\) has nonzero derivative there. The weights of \(a^5\) are

\[
(-10,15)\equiv(2,3)\pmod{12}.
\]

The two points of \(D\) over \(u=0\) both have tangent character one. Thus the product has a local cyclic quotient of type

\[
\tfrac1{12}(2,3,1)
\]

at each of these two points paired with the cusp.

A pluricanonical form of degree \(k>0\) on \(Z\) pulls back to

\[
\Omega_{Y_f}^{\,k}\otimes s,\qquad
s\in H^0(D,kK_D).
\]

If \(s\) vanishes to order \(b\) at either of the two curve points, the toric ray \((2,3,1)/12\) gives the necessary condition

\[
\frac{b+k(2+3+1)}{12}-k\ge0,
\]

or \(b\ge6k\).

The two points together require \(12k\) zeros. But \(\deg(kK_D)=8k\). This is impossible.

Hence \(\kappa(Z)=-\infty\), and \(Z\) is uniruled by the complex projective threefold theorem stated in [Miyaoka, p. 203](https://www.numdam.org/article/CM_1988__68_2_203_0.pdf#page=2).

This proof is deliberately a pluricanonical vanishing argument, not the invalid implication “age below one implies uniruledness.”

### 2.4. The invariant is exactly the requested Gaussian half twist

Write \(T_f=T(Y_f)\). The relevant invariant summand is

\[
W_{12}=(T_f\otimes L)^{(a^5,\tau)}.
\]

For a primitive \(F\)-character \(k\) on \(T_f\), it retains the unique line of \(L\) of character \(-5k\pmod {12}\). In particular that line has Gaussian character \(-k\pmod4\).

Choose the algebraic \(F\)-identification of \(L\) above. The \(G\)-linear trace map \(F\to G\), tensored with the elliptic line, induces an algebraic map

\[
W_{12}\longrightarrow
  (T_f\otimes H^1(E_i))^{(a^3,[i])}.
\]

On each primitive \(F\)-character it is an isomorphism of the retained elliptic lines. Its inverse is obtained by the inclusion \(G\hookrightarrow F\) and the invariant projector; the scalar normalization can equivalently be checked after extension of scalars to the four embeddings. These maps require no unproved Hodge class.

By the same finite-quotient transfer and ruled-source argument as IX.30 §1, the invariant summand of \(H^3(Y_f\times D)\) comes by correspondences from a sum of curve \(H^1(-1)\)'s. Project to \(W_{12}\). The nondegenerate pairing on the projected summand and the weight-one generalized-inverse argument split this surjection algebraically.

Consequently the specified **Gaussian** half twist of \(T_f\) is algebraically supplied by curves. This is stronger than merely obtaining a twist for some different elliptic factor.

### 2.5. Transfer to every \(F\)-input

Let \(\dim_F T=d\le5\), with the matching active label.

For \(d<5\), add totally negative \(F\)-lines and correct the determinant on the last one. For \(d=5\), let \(\delta\in R^\times\) be the ratio of the donor Hermitian determinant to the input determinant. The signatures make \(\delta\) totally positive. Replace the comparison form \(h_T\) by \(\delta h_T\). The remaining determinant ratio is

\[
\delta^{-4}=N_{F/R}(\delta^{-2}).
\]

The signatures and determinant criterion therefore give the required Hermitian isometry of the comparison spaces; see [Shimura, *Arithmetic of Hermitian Forms*, Theorem 2.2](https://ems.press/content/serial-article-files/26038?nt=1).

Rational unitary density moves the period into the actual open image of the order-twelve family. The image of the input is the actual transcendental part, since it contains the extremal Hodge lines and no rational Tate vector.

At \(d=5\) this is in general only a Hodge isomorphism of the **original** transcendental structures. One must not apply Buskin to that nonisometry. Instead apply IX.30's already proved unconditional Eisenstein mixed-map theorem: both structures contain \(\mathbf Q(\zeta_3)\), so the Hodge isomorphism and its inverse are algebraic. The labelled \(F\)-actions agree by faithful action on the holomorphic line.

This transfers the Gaussian half twist just constructed. Tensor-contraction gives the desired split inclusion

\[
T(S)\ \longrightarrow\ H^1(C_S)\otimes H^1(E_i).
\]

This proves the entire positive result of the manuscript by a direct two-factor quotient. There is no circular invocation of the high-rank Gaussian theorem.

## 3. Audit of the original crossed construction

The original proof is also valid and has independent interest.

### Embedding labels and signatures

With the manuscript's convention that label 1 is active on \(T^{0,2}\), the equal-\(K\)-embedding labels are \(1,7\). The Gaussian restrictions are opposite at these two labels.

For \(M=H^1(E_i)\) and \(U=F\otimes_G M\), the two signature rows really are

\[
\begin{array}{c|cc}
 &1&7\\\hline
U&(1,0)&(0,1)\\
V_E&(d-1,1)&(d,0).
\end{array}
\]

The identity \(T=V_E\otimes_K L^-\) uses the identification of \(L^+\otimes_KL^-\) with the rank-one \(K\)-Tate structure by elliptic evaluation. It is a cohomological correspondence identity, not a naked identification of abstract fields.

The equal-embedding separability projector and the elliptic evaluation give precisely

\[
V_G=\big((U\otimes_FV_E)\otimes_KL^-\big)(1).
\]

### Curves and the rank-five endpoint

For \(C\) the exponents \((5,1,2,2,2)\) sum to 12 and their residues after multiplication by 7 sum to 24. For \(D\) the exponents \((7,7,2,2,2,2,2)\) give 24 and 12 respectively.

The primitive ranks and signatures follow. At the mixed character the minority space has dimension one, and multiplication with the opposite-character differentials gives the complete quadratic-differential space on the pointed projective line. The explicit numerators have degrees \(0,\ldots,r-4\) for \(r\) branch points, all with the same simple-pole denominator. Thus the period codifferential has rank \(r-3\), as required.

The odd-rank endpoint trick is correct. The change \(h\mapsto\delta h\) at rank five preserves the polarized weight-one Hodge type and changes the determinant by \(\delta^5\). The residual ratio is a norm. This operation does not assume algebraicity of a nonisometric K3 map.

In fact the same argument raises the corresponding crossed transfer in VII.3 to

\[
\operatorname{rank}_F U\le3,\qquad
\operatorname{rank}_F V\le5
\]

with the indicated opposite minority places. Both endpoint ranks are odd, so the scaling argument can be applied independently if both spare lines disappear.

### Quotient and adjunction

The group has order 72. The stated invariants determine a general orbit, since one chooses \(p\) in twelve ways and \(pq\) in six ways, after which the remaining variables are determined.

The boundary orders of \(T_0=x^2y^3zA(x)B_5(y)\) are as claimed. In particular the exceptional orders are

\[
6,\ -6,\ -2,\ -14,
\]

with residues \(0,0,4,4\). The ramification-line residues are \((5,1)\) and \((1,1)\).

Subtracting the downstairs pullback contribution gives

\[
K_Z+\mathcal L\equiv
 \tfrac12(E_{\infty0}+E_{\infty\infty}-E_{00}-E_{0\infty}).
\]

As each exceptional curve has square \(-2\), the intersection with \(m(H_x+H_y)-E_{00}\) is indeed \(-1\). The proposed intermediate blowup proves nefness for sufficiently large \(m\).

The projective Weierstrass model is a hypersurface, hence Cohen–Macaulay; its possible singularities occur in codimension at least two because the constant section vanishes only over a proper divisor and the singular point in a singular fibre is isolated. Thus normality and the adjunction calculation are justified.

After resolution the exceptional corrections push to zero against the two pulled-back test classes. An ample divisor on the Weierstrass model has strictly positive generic fibre degree, so the negative intersection persists. This gives non-pseudoeffectivity on the **smooth resolution**, exactly the hypothesis of [BDPP, Corollary 0.3](https://arxiv.org/pdf/math/0405285#page=2).

The quotient-cohomology and curve-splitting argument then works as written.

### Density and exact scope

The determinant of the displayed \(F/R\) form on restriction to \(G\) is

\[
12^5N_{R/\mathbf Q}(\sqrt3)=-3\cdot12^5.
\]

Its negative is a rational square. The Gaussian donor has determinant class \(-1\), so the signatures and determinant agree modulo Gaussian norms.

The four-ball and its rational Gaussian unitary translates are dense as a union. A nonzero rational vector has nonzero coordinates at the active \(F\)-embedding, so orthogonality to the entire varying period space is impossible. Avoiding the countable proper loci gives actual transcendental rank twenty at very general points of these balls.

This proves density of genuine rank-twenty examples. It does not prove the Gaussian half twist at a very general point of the nine-ball.

## 4. Exact general diagonal-quotient test

The following gives a useful generalization of the manuscript's order-eight argument.

Let \(S\) be a projective K3, \(D\) a smooth projective connected curve, and let a cyclic group of order \(m\) act faithfully on both factors. Write \(B=D/\Gamma\).

For each branch point \(b\in B\), let \(e=e_b\) be its inertia order. Choose the inertia generator \(h\) so its tangent character on the curve is \(\zeta_e\).

For \(1\le j<e\), and each \(x\in S\) fixed by \(h^j\), write the two tangent characters of \(h^j\) on \(S\) as

\[
\zeta_e^{a_{j,x}},\quad\zeta_e^{b_{j,x}},
\qquad 0\le a_{j,x},b_{j,x}<e.
\]

Define

\[
d_b=
\max\left(
0,\
\max_{j,x}
\frac{e-a_{j,x}-b_{j,x}-j}{j}
\right),
\qquad
w_b=\frac{e-1-d_b}{e}.
\]

The maximum over the empty set contributes nothing. For a smooth projective resolution \(X\) of the diagonal quotient, put

\[
\Delta=K_B+\sum_b w_b[b].
\]

Then for all sufficiently divisible \(k>0\),

\[
\boxed{H^0(X,kK_X)\simeq H^0(B,k\Delta).}
\]

In particular,

\[
\boxed{
\kappa(X)=
\begin{cases}
-\infty&\deg\Delta<0,\\
0&\deg\Delta=0,\\
1&\deg\Delta>0.
\end{cases}}
\]

Thus the quotient is uniruled exactly when \(\deg\Delta<0\).

### Proof

A regular pluriform on a resolution pulls back to a regular form \(\Omega_S^k\otimes s\) on the product, by resolution and birational invariance. For \(k\) divisible by \(m\), the K3 factor is invariant, so the curve form is the pullback of a meromorphic \(k\)-differential on \(B\).

At a point upstairs over \(b\), suppose \(s\) has order \(n\). In local toric coordinates the fractional vector associated with \(h^j\) is

\[
v=\frac1e(a_{j,x},b_{j,x},j).
\]

The order of the descended pluriform along a primitive toric divisor of vector \(v\) is

\[
k(v_1+v_2+v_3-1)+n v_3.
\]

This follows immediately by writing the volume form as the product of the coordinate functions and logarithmic differentials. It is also the usual monomial-valuation discrepancy calculation; compare [Reid, *McKay correspondence*, §3](https://www.maths.ed.ac.uk/cheltsov/quotient/pdf/reid4.pdf#page=10).

Nonprimitive fractional representatives cause no difficulty: the required inequalities for primitive rays imply those for positive multiples, and conversely the primitive representatives occur among the fractional lattice points or their integral translates. Integral additions cannot worsen the inequality when \(n\ge0\).

Thus regularity on a toric resolution is equivalent to \(n\ge k d_b\). This checks each stabilizer and each of its powers, including fixed curves on the K3.

If the downstairs differential has order \(c\), then

\[
n=ec+k(e-1)
\]

by ramification. Substitution gives \(c\ge-kw_b\).

Since the action on the K3 is faithful, a nonidentity finite-order element fixing a point cannot have both tangent weights zero. Hence \(d_b\le e-2\) and \(w_b\ge1/e>0\). Degree zero is therefore possible only over the rational base, where a degree-zero rational divisor becomes principal after clearing denominators, or over an unbranched elliptic base, where the canonical bundle is trivial.

This proves the formula and its Kodaira-dimension consequences. The negative-degree implication for uniruledness uses the threefold theorem cited above.

This criterion concerns the entire quotient. It says nothing by itself about the geometric coniveau of an isolated direct summand of its \(H^3\).

## 5. The high-rank Gaussian obstruction and its sharp form

Suppose now that \(G\subset\operatorname{End}_{\rm HS}T\) and \(n=\dim_G T\ge9\).

### Reduction to a faithful cyclic action

The manuscript's reduction is valid. Since the retained tensor is nonzero, \(D\) has positive genus. Every automorphism of the product splits: the map to \(D\) is constant on the K3 fibres, and the resulting family of automorphisms of \(S\) is constant by discreteness.

There is no nonidentity finite symplectic automorphism of \(S\). Such an automorphism would be the identity on \(T\), by the faithful field embedding on the holomorphic line. Its fixed locus would be isolated, with at most eight points by holomorphic Lefschetz. The topological trace on \(H^2\) would be at most six. But a fixed subspace of dimension at least eighteen in a 22-dimensional finite-order representation forces trace at least fourteen.

Consequently the projected finite K3 group embeds in the roots of unity of the Hodge field and is cyclic.

Divide out the kernel of its K3 projection on the curve. The new curve still has positive genus because a nonzero invariant tensor survives. The remaining group acts faithfully on it: an element acting trivially there would act by a nonidentity root of unity on \(T\), leaving no nonzero tensor invariant.

### Possible orders

If the K3 action has order \(m\), then

\[
[\mathbf Q(i,\zeta_m):G]
=\frac{\varphi(\operatorname{lcm}(4,m))}{2}
\mid n.
\]

At \(n=9\) the only possibility is \(m\mid4\). At \(n=10\) the possible compositum conductors are \(4,8,12,44\).

Hence if the projected group has no element of order three or eleven, its order divides eight. This is a slightly stronger formulation than excluding those roots from the entire Hodge field.

### Orders two and four

For a purely nonsymplectic order-four automorphism the Lefschetz identities

\[
n_{\rm iso}=4+2\alpha,\qquad
r-\ell=2+4\alpha
\]

hold without an assumption that its square acts trivially on the full Picard lattice; see [Artebani–Sarti, Proposition 1](https://arxiv.org/pdf/1102.4436#page=4).

The high-rank condition gives \(r+\ell\le4\). The square has fixed Euler number at most \(-12\), hence fixes a unique curve of genus at least two and possibly rational curves. If the original generator fixed the high-genus curve, then \(\alpha\le-6\), impossible. If it fixed only rational curves, any nonempty such collection would give \(r-\ell\ge6\), also impossible.

There are exactly four isolated fixed points. The product stabilizer weights at orders two and four all have age at least one. Equivalently \(d_b=0\) in the preceding formula, so the adjusted canonical degree on the curve upstairs is simply \(\deg K_D\ge0\).

Neither order gives a uniruled quotient in the retained-tensor situation.

### Order eight

Choose \(a^*\Omega=\xi^3\Omega\), \(\xi=\exp(2\pi i/8)\).

Because \(a^2\) has only the four isolated order-four fixed points described above, the possible \(a\)-fixed tangent types are \((1,2)\) and \((5,6)\). The holomorphic Lefschetz equation in the manuscript is correct. Solving its real and imaginary components gives zero points of the first type and two points of the second type.

The four primitive powers have weights

\[
(5,6),\quad(7,2),\quad(1,6),\quad(3,2).
\]

Only the last can contribute a deficient age on the product. It does so precisely with curve tangent weight one for \(a^7\).

At those points the singularity of type \(\frac18(3,2,1)\) has exact required curve vanishing \(2k\) for a degree-\(k\) pluriform. All other powers and all smaller stabilizers give no further condition.

Let \(P\) be the reduced set of such curve points. The branch formula therefore specializes to the upstairs adjusted degree

\[
\deg(K_D-2P).
\]

The manuscript's Hurwitz estimate is correct, including the boundary three-branch cases. A shorter calculation is available by using the generator \(g=a^3\), for which \(g^*\Omega=\xi\Omega\).

For a rational quotient curve and branch monodromy \(g^c\), the adjusted coefficients are

| \(c\) | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| \(w_c\) | \(7/8\) | \(3/4\) | \(7/8\) | \(1/2\) | \(5/8\) | \(3/4\) | \(7/8\) |

Each \(w_c\ge c/8\). The excess over \(c/8\) is at least \(1/2\) for \(c=1,2,3\), and zero otherwise.

If \(\sum w_c<2\), the congruence \(\sum c\equiv0\pmod8\) forces \(\sum c=8\) and at most one exponent among \(1,2,3\). But a positive-genus connected cyclic cover of a rational curve needs at least three branch points, and two of these would then have exponents at least four. This contradicts the sum eight.

For positive-genus quotient base the adjusted degree is automatically nonnegative.

Thus every retained-tensor quotient of order eight is non-uniruled. A deficient age alone is genuinely insufficient.

### The deficient case really occurs

One need not leave the order-eight calculation hypothetical.

On the quadric use \(h(x,y)=(y,-x)\), so \(h^2=\iota\), and choose a branch polynomial satisfying \(h^*f=if\). The eigensystem has dimension six: the twelve odd monomials form six two-element \(h\)-orbits. Away from the corners the four points of an \(h\)-orbit can be separated by \(\mathcal O(4,4)\), and the eigenprojection consequently gives no additional base points. At the corners the linear jets give a nonzero allowed derivative; this follows also by independently prescribing the first jets at the four corners before eigenprojection. Bertini supplies smooth members.

Lift \(h\) by \(w\mapsto\xi^5w\). The determinant of the base differential is one, so the holomorphic multiplier on the K3 is \(\xi^3\). The space of branch equations has projective dimension five; the centralizer of \(h\) on the quadric has dimension one. The same marked-pencil count and local Torelli give a four-ball of order-eight periods with very general transcendental rank twenty.

For \(b=a^7\), take the cyclic curve

\[
D:\quad z^8=t(t-1),\qquad b(z)=\xi z.
\]

The branch exponents are \(1,1,6\). This smooth completion has genus three, and the primitive eighth-root characters occur in its \(H^1\). The invariant transcendental tensor is nonzero. The two deficient points give

\[
\deg(K_D-2P)=4-4=0.
\]

The quotient has \(\kappa=0\), despite its noncanonical singularities.

## 6. The exceptional orders and a new direct prime-order construction

There is a simple way to use isolated K3 fixed points that improves the fixed-curve hypothesis of IX.30.

Let \(p\ge5\) be prime and let \(g\) be a purely nonsymplectic order-\(p\) automorphism labelled by \(g^*\Omega=\zeta_p\Omega\). As in IX.30 take

\[
D_p:\quad v^2=u^p-1,\qquad t(u,v)=(\zeta_pu,v),
\qquad j=(p-1)/2.
\]

Use the diagonal generator **\((g^j,t)\)**.

Suppose \(g\) fixes a curve, or has an isolated point of even local type \(2r\). The local-type convention in [Artebani–Sarti–Taki, §2](https://arxiv.org/pdf/0903.3481#page=5) is that type \(k\) has weights \((-k,k+1)\).

At an even-type point the weights of \(g^j\) are

\[
(-2rj,(2r+1)j)\equiv(r,j-r)\pmod p.
\]

Their sum is \(j\). At a fixed curve the two weights are instead \(0,j\), also of sum \(j\).

There are two fixed points of \(t\) over \(u=0\), each of tangent weight one. At both points the local pluricanonical valuation forces vanishing of at least

\[
(p-j-1)k=jk
\]

for a degree-\(k\) curve pluriform. This requires a total of \((p-1)k\) zeros, whereas \(\deg(kK_{D_p})=(p-3)k\).

The quotient is therefore uniruled, and the same transfer and splitting argument as IX.30 supplies its entire invariant transcendental summand from curves.

The needed fixed locus is guaranteed for every actual prime order \(p\ge5\):

| \(p\) | If no fixed curve, an available even type | Source |
|---|---:|---|
| 5 | 2 | [Theorem 5.3](https://arxiv.org/pdf/0903.3481#page=14) |
| 7 | 2 | [Theorem 6.3](https://arxiv.org/pdf/0903.3481#page=17) |
| 11 | 4 | [Theorem 7.3 and Table 4](https://arxiv.org/pdf/0903.3481#page=18) |
| 13 | A fixed curve exists | [Theorem 8.4, Table 5](https://arxiv.org/pdf/0903.3481#page=20) |
| 17 | 6 | [Theorem 8.4, Table 6](https://arxiv.org/pdf/0903.3481#page=20) |
| 19 | 4 | [Theorem 8.4, Table 7](https://arxiv.org/pdf/0903.3481#page=21) |

These are all the possibilities by the K3 rank bound.

This gives direct algebraic split inclusions into \(H^1(C_S)\otimes H^1(D_p)\) for these actual automorphisms, not merely a proof of their mixed Hodge maps by comparison with a different K3.

The invariant projector has changed in comparison with IX.30, but this is harmless: the power \(j\) is invertible modulo \(p\), and for each primitive character of the K3 exactly one line of \(H^1(D_p)\) survives. With the same generator convention on both surfaces, the partial trace still recovers the original Hodge map.

This does not contradict the lattice audit. Its caution concerns the displayed, unmodified generator in the original proof.

### Sharp existence criterion on the actual Gaussian K3

Combining the preceding argument with §5 gives:

> Let \(S\) have Gaussian transcendental rank nine or ten. There exists a smooth connected curve \(D\) and a finite diagonal quotient of \(S\times D\) which is uniruled and retains a nonzero invariant in \(T(S)\otimes H^1(D)\) if and only if \(S\) admits an automorphism of order three or eleven.

Necessity follows from the order classification and the order-two, four and eight obstruction.

For sufficiency:

- At order three the transcendental rank must be twenty. The trace on \(T\) is \(-10\), whereas the rank-two Néron–Severi part is fixed. The fixed Euler number is \(-6\), forcing a fixed curve. Apply IX.30's original order-three construction.
- At order eleven apply the changed-generator construction above. It works whether the invariant lattice is \(U\) or \(U(11)\).

The order-eleven exception is not vacuous in the Gaussian setting. The K3

\[
X_0:\quad y^2=x^3+x+t^{11}
\]

has the order-44 automorphism

\[
(x,y,t)\mapsto(-x,iy,\zeta_{44}^{34}t)
\]

of [Oguiso–Zhang, Example 1.2](https://arxiv.org/pdf/math/9907020#page=2). Its holomorphic character has order 44, so the primitive degree-twenty cyclotomic summand exhausts the transcendental space. In particular its Hodge field contains \(G\).

**Important distinction:** the order-eleven construction gives the order-eleven curve factor, not automatically the Gaussian elliptic factor.

## 7. How far the exceptional diagonal method transfers

### Some invariant versus the Gaussian invariant

There is a useful additional obstruction.

Suppose a faithful cyclic quotient is uniruled and its invariant transcendental summand maps nontrivially to \(T\otimes H^1(E_i)\) by a correspondence on the curve factor. Then the primitive \(m\)-part of \(H^1(D)\) must contain a Gaussian elliptic isogeny factor.

The full \(E_i\)-isotypic part of \(H^1(D)\) is invariant under the group. Its endomorphism algebra is a matrix algebra over \(G\). If \(4\nmid m\), the cyclotomic polynomial \(\Phi_m\) is irreducible over \(G\). Consequently a nonzero primitive representation on this isotypic part contains **every** primitive character on its holomorphic subspace, including the inverse of the K3 holomorphic character.

That gives a nonzero invariant holomorphic three-form, impossible on a smooth uniruled quotient. An invariant top form extends to a resolution here: locally its monomials give integral toric orders strictly greater than \(-1\), hence nonnegative.

Thus this direct way of obtaining the Gaussian factor requires \(4\mid m\). Together with the high-rank obstruction, the only possible orders are 12 and 44.

Order twelve genuinely works by §2. The order-eleven uniruled quotient alone must not be advertised as the missing order-44 Gaussian half twist.

### Hodge-isometric replacements

For the weaker question of retaining **some** nonzero transcendental tensor, an exact isometric-replacement criterion is available.

At Gaussian rank ten:

- If the Hodge field contains \(\zeta_3\), the unrestricted Eisenstein transfer gives a Hodge-isometric donor with an actual order-three automorphism fixing a curve.
- If it contains \(\zeta_{11}\), then it is \(\mathbf Q(\zeta_{44})\), and the \(K_{11}=\mathbf Q(\zeta_{11})\)-rank is two. The donor determinant condition of the lattice audit is necessary and sufficient for transfer to an actual order-eleven K3.

Necessity in the second case follows because any such actual automorphism has full primitive order-eleven space of rational dimension twenty. Its integral primitive lattice is self-dual away from eleven, so its Hermitian determinant has the even-inert-valuation property from the lattice audit. Sufficiency is IX.30 with the changed generator above, or with its fixed-curve order-eleven donor.

The determinant condition is **not automatic** even after imposing Gaussian rank ten. Here is an example specific to this joint setting.

Start with the order-44 surface \(X_0\) above and write

\[
P=\mathbf Q(\zeta_{44}),\quad J=P^+,\quad
J_0=\mathbf Q(\zeta_{11})^+.
\]

The prime 43 is \(-1\bmod44\). It splits completely in \(J\), and the primes over it are inert in \(P/J\). Choose a totally positive \(z\in J\) with valuation one at one prime over 43 and zero at all the other primes over 43. Choose \(\sigma\in\operatorname{Gal}(J/\mathbf Q)\) acting nontrivially on \(J_0\), and put

\[
d=z/\sigma(z).
\]

Modify the polarization by \(q_d(x,y)=q(dx,y)\), leaving the Hodge decomposition unchanged. The Gaussian determinant ratio is \(N_{J/\mathbf Q}(d)=1\), so the rank-ten Gaussian realization argument gives a projective K3 with this polarized transcendental structure.

Its order-eleven Hermitian determinant ratio is \(N_{J/J_0}(d)\), with odd valuation at two distinct primes over 43. These are inert in \(K_{11}/J_0\). The ratio is not a norm. Thus this new K3 has the full order-44 Hodge field but cannot be transferred by a rational Hodge isometry to any actual order-eleven donor.

This is a genuine distinction between the field exception, the existence of an actual automorphism, and the existence of a suitable isometric replacement. It is not a counterexample to algebraicity of a nonisometric Hodge map.

## 8. The single-surface criterion and stronger necessary conditions

Let \(M=Y\times E_i\) at transcendental rank twenty.

The argument that \(W(1)\) is simple as an ordinary rational Hodge structure is valid. It is \(G\)-simple by the inverse elliptic balancing operation. For a proper nonzero rational Hodge substructure \(J\), both \(J+iJ\) and \(J\cap iJ\) would be \(G\)-stable, forcing

\[
W(1)=J\oplus iJ.
\]

The two Gaussian eigenspaces would then have equal holomorphic multiplicities, contrary to the signature \((1,9)\).

The projection formula identifies

\[
u_*(\alpha\wedge v^*\eta)\ne0
\]

with nonzero detection of the \(H^{2,0}(Y)\otimes H^{0,1}(E_i)\) component of the Gysin image. That component survives the algebraic \(W\)-projector. Simplicity gives the surjection, and weight-one algebraicity gives the split.

Conversely, a surface component of a curve-to-threefold correspondence detecting this coefficient must project to a divisor; images of dimension at most one give no degree-three Gysin contribution. Resolving the component and its projection yields the stated test.

The elliptic pullback is killed by the projected Gysin, giving \(q(\widetilde A)\ge11\).

For \(\operatorname{End}_{\rm HS}T=G\), the exclusion of the isotropic divisor case is also correct. In particular the relative Jacobian argument uses an actual dominant generically finite rational map obtained from a multisection, so it supplies the required Hodge isomorphism of transcendental structures without assuming the original genus-one fibration has a section. A constant-\(j\) ruling of Picard rank two would give the excluded order-three Hodge action.

When \(H\) is ample, the external bundle defining \(A\) is ample on \(M\). Kodaira vanishing and the divisor sequence give \(h^1(\mathcal O_A)=1\). Thus the irregularity defect of at least ten is genuine.

Two further restrictions follow.

### Degree over \(Y\) is at least three

Degree one is impossible: then \(\widetilde A\) is birational to a K3, hence has irregularity zero.

In degree two, let \(\iota_A\) be the birational deck involution. It acts by \(-1\) on every holomorphic one-form, since the invariant one-forms descend to the K3. Every wedge of two such one-forms is therefore invariant. The invariant holomorphic two-forms are the pullbacks of the one-dimensional \(H^{2,0}(Y)\).

The test gives two forms with nonzero wedge. They span the cotangent space at the generic point. Every other holomorphic one-form is a linear combination of them over the function field, and the coefficients are ratios of the corresponding invariant wedges. These ratios are constants, because the invariant two-form space is one-dimensional.

This forces \(q(\widetilde A)\le2\), contradicting \(q(\widetilde A)\ge11\).

Therefore

\[
\boxed{\deg(\widetilde A\to Y)\ge3.}
\]

### Genus of the moving curves is at least ten

Take the Stein factorization

\[
\widetilde A\longrightarrow B\longrightarrow E_i
\]

of \(v\), with connected general fibre \(C\).

The projected Gysin kills \(H^1(B)\): its holomorphic forms wedge trivially with \(v^*\eta\), and by simplicity its projected Hodge image cannot be a proper nonzero part of \(W\).

Choose a Hodge splitting of the surjection to \(W(1)\). Its image has trivial intersection with \(H^1(B)\). Restriction to a smooth general fibre is injective on this summand, because the kernel of restriction on \(H^1(\widetilde A)\) is the pullback from \(B\). Equivalently, on holomorphic one-forms this follows from closedness and descent of forms vanishing in the relative cotangent direction.

It follows that

\[
\boxed{g(C)\ge10.}
\]

At the Picard-rank-two double quadric the Néron–Severi lattice is \(U(2)\), generated by the ruling classes \(F_1,F_2\). Write \(H=aF_1+bF_2\). For an effective ample class \(a,b\) are positive integers, and

\[
p_a(H)=1+\frac{H^2}{2}=1+2ab.
\]

The genus of a connected moving component cannot exceed this arithmetic genus. Hence

\[
\boxed{ab\ge5,\qquad H^2\ge20.}
\]

These conditions further narrow the proposed search for a single surface without asserting that they suffice.

## 9. Specialization and mixed multipliers

### Supported projectors

The relative projector in the manuscript correctly cuts out degree three, even over Picard jumps:

\[
e=
\left(\frac14\sum_{j=0}^3(s^*\otimes[i]^*)^j\right)
\left(\frac{1-s^{2*}}2\otimes\pi^1_{E_i}\right).
\]

The second factor removes the irrelevant K3 degrees; the first is the invariant average. Both are commuting self-adjoint algebraic projectors.

If \(f\) is the curve supply projected by \(e\), then \(fbf^t\), with \(b\) a generalized inverse on the curve group, acts as \(e\). The support argument uses the projections of the surface components of \(f\), which have dimension at most two in \(M\). Conversely, after transposition if necessary, a correspondence supported over a divisor factors through the \(H^1\) of its resolution by Gysin.

The relative Chow-space incidence argument is legitimate. For fixed degrees and denominator the parameter space is proper over the smooth family base, and the prescribed cohomological equality is locally constant on connected components. There are countably many such parameter spaces and components.

Consequently a geometrically very general successful fibre implies one dominating component and hence the supported-projector property throughout the smooth family. Projection to each actual transcendental structure handles Picard jumps. The distinction from a countably dense collection of unrelated successful fibres is essential and correctly retained.

### Multipliers

For \(P=\operatorname{End}_{\rm HS}T\), the multiplier of a Hodge isomorphism belongs to \((P^+)^\times_{>0}\). A Hodge isometry exists precisely when its multiplier is a norm from \(P\). The norm-one elements span \(P\) rationally, so a single isometric bridge suffices for all mixed Hodge maps.

At Gaussian rank ten the determinant change is

\[
N_{P^+/\mathbf Q}(a)^{10/[P:G]},
\]

and the partner-realization condition is exactly membership in \(N_{G/\mathbf Q}G^\times\). In particular every positive rational multiplier occurs when \(P=G\), including rational primes \(3\bmod4\), which are not Gaussian norms.

The quadratic-real-part reduction in the manuscript is correct. The local Hilbert signs above each rational prime have product \(+1\) when the rational norm is a Gaussian norm. At nonsplit primes of the real quadratic field this forces the unique sign to be positive; at split primes the two signs coincide. The chosen product of odd split primes corrects the odd signs. If necessary one further prime inert in the real quadratic field and \(3\bmod4\) corrects the dyadic signs without changing the odd signs upstairs. Chebotarev applies to the two distinct quadratic fields. Hasse–Minkowski for the norm conic finishes.

The countable-Chow-space specialization along local period graphs of rational similarities is also a valid conditional reduction. It does not prove that the requested cycles exist at very general points of those graphs.

The remaining unsolved distinctions are exactly the important ones:

- Algebraicity of the Gaussian half twist on the entire nine-ball.
- Scalar nonsquare-norm similarity correspondences at ordinary Gaussian periods.
- Non-scalar, non-norm multipliers for the larger fields when no separate theorem handles them.
- A Gaussian factor construction for the order-44 field beyond the results explicitly proved here.

## 10. Final scope

The high-rank manuscript is mathematically sound as a partial advance. Its most useful positive theorem can be stated without the longer crossed construction:

> **Gaussian–Eisenstein second-twist theorem.** If \(S\) is a projective complex K3 surface with \(\mathbf Q(\zeta_{12})\subset\operatorname{End}_{\rm HS}T(S)\), then its Gaussian half twist is algebraically split from curve cohomology. In particular \(T(S)\) splits algebraically into \(H^1(C_S)\otimes H^1(E_i)\). There is no additional determinant hypothesis, including at transcendental rank twenty.

The order-twelve model and the fixed genus-five curve in §2 prove this directly using the established Eisenstein mixed-map theorem.

The strongest clean obstruction on the high-rank Gaussian K3 itself is:

> **Diagonal-quotient criterion.** For Gaussian rank nine or ten, an uniruled finite diagonal curve quotient retaining a nonzero transcendental tensor exists exactly when the K3 admits an automorphism of order three or eleven. For direct projection to a Gaussian elliptic factor, the faithful quotient order must furthermore be divisible by four, leaving only orders twelve and forty-four.

Neither density nor these finite-group constructions proves the general nine-dimensional Gaussian statement. All these transcendental structures have even rational dimension. They do not supply multiplication on the odd-dimensional rank-21 totally-real-cubic target or a transfer from a degree-four Picard-one family to a degree-two Picard-one family.

**Overall correctness:** correct.  
**Confidence:** 0.98.

*The review environment permits read-only operations, so this is the full Markdown report for `research/proofs/ix-gaussian-high-ref.md`; I could not create the artifact directly.*
