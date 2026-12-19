# IX · Referee report on the flagged pencil converse

**Target:** `research/reviews/ix-linear-solver-ref.md`, §§2–7.  
**Comparison:** `research/proofs/ix-pencil-square.md`, especially §§7–9, and `research/reviews/ix-prym-rank-ref.md`.

## Verdict

**The proposed converse is correct, with two repairs to the written proof of §7.** The ADE period-derivative argument, the nodal evaluation formula, the reconstruction from the critical scheme, the finite algebraic Picard gate, and the general transverse Prym filtration all survive the audit.

The two repairs are:

1. Before applying the nonconstant-period commutant result in §7, prove nonconstancy under the Picard and irregularity gates. The proof takes one paragraph and works without ADE hypotheses.
2. Replace the assertion concerning tangency to *every* branch of a cubic by the Bézout argument already corrected in the companion proof.

There are several constructive strengthenings:

- On the ADE chart, only the **upper half of the pole-weight flags** must be imposed. With \(b\) distinct singular members, **\(b-2\) smooth samples** suffice for the simultaneous matrix equations.
- The full period derivative gives the trace-free coordinate-change constraint directly, without constructing a Prym correspondence.
- On the 25-trinodal chart, weighted averaging closure can be replaced by two **unweighted rank calculations**, together with the nonvanishing of the 25 weight sums.
- The enormous quantified Picard gate of §6 can be replaced by an exact **degree-eight symmetric-tensor test**, using only linear equations after the three proposed blocks have been recovered. In the 25-trinodal case one can instead use **two degree-six tests on rank-seven bundles**.

These are conditional recognition and rejection results. They exhibit neither a Picard-one cubic pencil nor a pencil with a prescribed cubic field.

Throughout, the base field is \(\mathbb C\); the underlying local systems and actual Hodge endomorphism fields are over \(\mathbb Q\).

---

## 1. The K3 period derivative and the global quotient

Write \(H_t=F+tG\), with \(G\) smooth, and suppose first that the pencil has 36 transverse basepoints and only ADE singular members. Let \(J_t\) be the homogeneous Jacobian ideal of \(H_t\). Write \(V=h^\perp_{\mathbb Q}\) for the primitive K3 cohomology.

The weighted hypersurface \(w^2=H_t\) lies in \(\mathbb P(1,1,1,3)\). Its weighted Jacobian ring is the plane Jacobian ring, since the derivative in \(w\) is \(2w\). The three degree-five partials of a smooth sextic form a regular sequence. The resulting ring has socle degree 12, with dimensions \(1,19,1\) in degrees \(0,6,12\).

The residue description and compatibility of infinitesimal variation with multiplication are precisely the facts needed here; see [Tu, Theorem 1.2 and the discussion following it](https://www.numdam.org/article/CM_1986__60_1_33_0.pdf#page=5).

For the residue form \(\omega\), put
\[
d_t^\sharp(P)=\nabla_P\omega,\qquad
d_t(P)=d_t^\sharp(P)\bmod F^2.
\]
The latter induces an isomorphism
\[
S_6/(J_t)_6\longrightarrow \operatorname{Gr}_F^1 V_{\mathbb C}.
\]
Differentiating the polarization identity
\[
(\omega,\nabla_Q\omega)=0
\]
shows that \((d_t(P),d_t(Q))\) is a nonzero scalar multiple of the socle pairing \(B_t(P,Q)\). The second derivative has pole-three numerator \(2PQ\), and the degree-12 Jacobian ideal reduces to lower pole order. Nondegeneracy on the quotient proves that the entire radical is \((J_t)_6\).

### The quotient extends over the whole parameter sphere

The sequence
\[
0\longrightarrow\mathfrak{gl}_3\otimes\mathcal O(-1)
\xrightarrow{X\mapsto XH_t}
S_6\otimes\mathcal O
\longrightarrow Q\longrightarrow0
\]
is exact as a sequence of vector bundles, including at the ADE members.

Indeed, an infinitesimal projective stabilizer of an ADE branch curve would lift, after the finite scalar ambiguity, to an infinitesimal automorphism of the minimal resolution of its double plane. That resolution is K3 and has no nonzero vector fields. The scalar Euler vector field does not annihilate the defining sextic. Thus the map on the left has constant rank nine.

Consequently
\[
\operatorname{rk}Q=19,\qquad
\deg Q=9,\qquad
H^0(Q)=S_6.
\]
In particular,
\[
\bigcap_{t\ {\rm smooth}}(J_t)_6=0.
\]
A constant section of \(S_6\otimes\mathcal O\) vanishing in the quotient on the smooth open vanishes in the global quotient and hence comes from \(H^0(\mathcal O(-1)^9)=0\).

This also proves that the pencil period is nonconstant: otherwise \(d_t(G)\) vanishes identically.

The distinction between this argument and the companion's Prym argument matters. The quotient \(Q\) has rank 19, not 27, and the extension used below is recovered from the K3 derivative itself.

## 2. The ADE pole filtration is exact

At a singular point of \(H_a\), transversality gives \(G(p)\ne0\). Write
\[
f=-H_a/G,\qquad s=t-a.
\]
After the harmless local square-root change in the double-cover coordinate, the smoothing is
\[
w'^2+f=s.
\]
The analytic ADE normal forms have weights \(q_x,q_y\) and degree one. For a homogeneous Milnor-algebra term of weight \(b\), put
\[
\alpha=\frac32-q_x-q_y-b.
\]

### Local computation

The local residue is a unit times \(dx\,dy/w'\). In differentiating with respect to the ambient sextic direction \(P\), the pole-two term is the \(s\)-derivative of the pole-one period with numerator \(CP/G\), where \(C\) is an analytic unit independent of \(s\).

A term divisible by \(f_x\) or \(f_y\) reduces to pole one by integration by parts on the closed residue tube. For example, the integral of
\[
\partial_x\left(\frac{A}{w'^2+f-s}\right)
\]
vanishes. The remaining homogeneous pole-one term scales as
\[
s^{q_x+q_y-1/2+b}.
\]
Its derivative has the claimed pole weight.

All weights are strictly between zero and one. Explicitly, the smallest positive value of \(q_x+q_y-1/2\) occurs for \(E_8\) and is \(1/30\). The weighted socle degree is \(2-2q_x-2q_y\); complementary Milnor weights add to one. The sum of all pole weights at a critical point is therefore \(\mu_p/2\).

Multiplication by the analytic unit \(C\) is filtration preserving, with filtration-preserving inverse. The elements of \((J_a)_6\) map to zero in the Milnor algebra by the product rule and the weighted Euler identity.

The finite-jet argument for computing these filtrations in the target is also valid. The length bound implies \(\mathfrak m^\mu\subset J(f_0)\), and the stated high-order coordinate correction can be obtained by the indicated analytic vector field. No global choice of normal forms or square roots is required.

### Why the extending sections are a basis

The total Milnor number is 75. Indeed, the three homogeneous partials form a zero-dimensional complete intersection of bidegrees \((5,1)\) on \(\mathbb P^2\times\mathbb P^1\). There are no basepoint zeros; eliminating the parameter near a critical point gives the gradient ideal of the local ratio. Hence
\[
(5h+s)^3=75h^2s.
\]
This argument also applies to arbitrary transverse pencils with smooth \(G\).

On a cover clearing local inertia, write \(s=u^e\). The ADE links are rational homology spheres. Thus the vanishing and exterior pieces of the middle homology separate, with the exterior periods regular and the vanishing periods given by weighted scaling. The period line extends without zero: its norm has a positive lower bound on a fixed smooth patch of the central member. The extended middle graded bundle \(W\) is nondegenerately self-dual and has degree zero.

For a basis of \(Q_a\) adapted to the pullback filtration, with constant lifts \(P_i\) and weights \(\alpha_i\), the preceding local calculation gives holomorphic sections
\[
u^{e\alpha_i}d_t(P_i)
\]
of \(W\). Here weight zero is allowed for the kernel of Milnor evaluation.

The determinant argument is sound. At each finite singular value,
\[
\sum_i\alpha_i\le\mu_a/2.
\]
At infinity, writing \(z=1/t\), the smooth comparison equation is \(G+zF\). The holomorphic form contributes \(z^{1/2}\), and the ambient variation contributes a further \(z\), so
\[
d_t(P)=z^{3/2}d_{G+zF}(P).
\]
The actual degree of the determinant of the meromorphic derivative map from the pullback of \(Q\) to \(W\), divided by the degree of the cover, is \(-9\). The established local lower bound is
\[
-\frac{75}{2}+\frac{3\cdot19}{2}=-9.
\]
Therefore every local inequality is an equality and no extra determinant zeros occur. This proves simultaneously:

- the modified sections are local bases;
- every positive-weight multiplicity is realized;
- \(Q_a\to\bigoplus_pR_p\) is surjective;
- the nontrivial inertia rank on primitive cohomology is \(\mu_a\).

The conclusion about Milnor evaluation is not an assumed independence of singularity conditions; it follows from the determinant saturation.

### Descent

In these local bases an endomorphism entry is multiplied by \(u^{e(\alpha_j-\alpha_i)}\). All differences have absolute value strictly less than one. Consequently a downstairs holomorphic map extends on the modified bundle precisely when its value at the center does not increase the filtration weight. Conversely a descended holomorphic endomorphism of the modified bundle cannot acquire a downstairs pole of positive integral order. The common factor at infinity cancels.

This proves both directions of the claimed endomorphism descent.

## 3. Flatness, recovery of the field, and stronger finite equations

The curvature calculation in §4 is valid. For a holomorphic Higgs section killed by \(\theta\), the identity
\[
\partial_{\bar z}\partial_z\|s\|^2
=\|D_zs\|^2+\|\theta_z^*s\|^2
\]
follows from the flat decomposition and the Chern curvature equation. In the punctured case, applying the same calculation to \(\log(1+\|s\|^2)\) and using Cauchy–Schwarz gives the requisite subharmonic function. Growth bounded by powers of logarithms gives a removable upper singularity via the annular barrier argument in the target. Constancy then forces both nonnegative terms to vanish.

A solution of (3) preserves the Jacobian radical and hence acts on \(Q\). The flags give a regular map on \(W\). On the top and bottom take its common pencil scalar \(\lambda\). The first Higgs arrow is represented by \(d_t(G)\); the second is its negative transpose under polarization. The scalar restriction on \(L\) and symmetry for \(B_t\) make both arrows commute.

This supplies a flat self-adjoint Hodge map, not merely a pointwise symmetric operator.

Conversely, a flat self-adjoint Hodge map on the primitive variation descends to \(Q\) by the preceding argument. Taking global sections gives its unique constant matrix on \(S_6\). The Higgs arrow implies \((A-\lambda)G\in (J_t)_6\) for all smooth \(t\); the zero-intersection result gives equality to zero. The same applies to \(F\).

In particular the following stronger identification does **not** require Picard one:
\[
\boxed{\;
\mathcal A \simeq
\{\text{complex flat cup-self-adjoint Hodge endomorphisms of }V\}.
\;}
\tag{A}
\]
This is an identification of vector spaces. Without Picard one, the self-adjoint subspace need not be an associative algebra.

### Picard one

At very-general Picard one the primitive structure is simple. Its endomorphism field is totally real by odd rank, and has degree \(1,3\), or \(7\). The generic Hodge endomorphisms centralize monodromy pointwise by continuation and faithfulness of their action on the period line.

For the reverse inclusion in the commutant one uses [André, §5, Theorem 1](https://www.numdam.org/article/CM_1992__82_1_1_0.pdf), together with [Zarhin's group computation, stated in Schlickewei, Theorem 2.4.1](https://arxiv.org/pdf/0907.2503#page=6). The connected monodromy is normal in the derived generic group. The latter has rationally simple Lie algebra: its absolutely simple orthogonal factors are permuted transitively by Galois. Nonconstant periods exclude finite monodromy by fixed part. The connected group is therefore the full derived group, and its complex commutant consists of the individual embedding scalars. Thus
\[
\operatorname{End}_{\Gamma}(V)=E.
\]

Since \(E\) is totally real, its involution is trivial. All of \(E_{\mathbb C}\) is recovered by (A). Moreover each \(\mu_a\) is divisible by \([E:\mathbb Q]\). Their sum is 75, which excludes degree seven.

The claimed isomorphism and nonscalar criterion follow.

### The block ranks

Let \(k_i\) denote the constant ranks on \(\mathfrak{gl}_3\), and \(q_i\) the middle ranks \(5,7,7\). Constancy follows because the map on \(\mathfrak{gl}_3\otimes\mathcal O(-1)\) is a bundle endomorphism, hence a constant matrix after untwisting.

The \(i\)-th quotient bundle has degree \(k_i\). By field linearity the nontrivial inertia rank in each embedding is \(\mu_a/3\). The induced modified middle bundle is nondegenerate, and reciprocal inertia characters have complementary weights. Hence its total finite-point pole weight is \(75/6\). The determinant calculation blockwise gives
\[
-k_i=-75/6+3q_i/2,
\qquad 2k_i=25-3q_i.
\]
This gives exactly
\[
\begin{array}{c|ccc}
 &0&1&2\\ \hline
S_6&10&9&9\\
\mathfrak{gl}_3&5&2&2\\
Q_t&5&7&7.
\end{array}
\]
The five-dimensional active middle space is the tangent space to the marked cubic period domain under the ambient period derivative.

### Strengthening 1: the full derivative intertwines

Let \(\Phi\) denote the flat map corresponding to \(A\) in (A). The quotient calculation implies
\[
\Phi d_t^\sharp(P)-d_t^\sharp(AP)=c_P(t)\omega_t.
\]
The same local residue estimates before passing modulo the top line show that the right-hand scalar has growth strictly smaller than a simple pole at every finite singular value. The period line is nonvanishing there. The scalar is single-valued downstairs and therefore extends holomorphically.

At infinity the full ambient derivative has the same \(z^{3/2}\) scaling as its quotient, while \(\omega_t\) has \(z^{1/2}\) scaling. Thus \(c_P=O(z)\). It follows that \(c_P=0\) identically.

Consequently
\[
\boxed{\Phi d_t^\sharp(P)=d_t^\sharp(AP).}
\]
For a linear vector field \(X\), changing coordinates by \(\exp(\epsilon X)\) gives
\[
d_t^\sharp(XH_t)=-\operatorname{tr}(X)\omega_t.
\]
The exact kernel of the full derivative is \(\mathfrak{sl}_3H_t\). In particular the constant operator \(D\) satisfying \(A(XH_t)=(DX)H_t\) obeys
\[
\operatorname{tr}(DX)=\lambda\operatorname{tr}(X).
\]
This recovers the trace-free constraint of `ix-prym-rank-ref.md` directly from the period derivative. The trace-free block ranks are \(4,2,2\).

### Strengthening 2: fewer samples and only upper-half flags

Write \(b\) for the number of distinct finite singular values. Every entry of the actual pairing \(B_t^K\) is single-valued, with pole order strictly less than two by the local weight estimates. Hence it has at most simple poles, even at non-nodal ADE members. At infinity it vanishes to order at least three.

Therefore
\[
\prod_a(t-a)\, B_t^K
\]
is a polynomial matrix of degree at most \(b-3\). Since its smooth values are nonzero scalar multiples of the prescribed Jacobian matrices, **any \(b-2\) distinct smooth affine samples suffice**. This improves both the 91-sample elementary bound and the uniform 73-sample bound of the earlier Prym review when singular values have coalesced. For 25 trinodal members the bound is 23.

There is also substantial redundancy in the flags. Let \(R_a=\operatorname{Res}_a B_t^K\). In the modified local basis, the pairing at the center is perfect between complementary positive weights. The residue vanishes between weights whose sum is less than one, and its pairing on complementary weights is perfect. Its positive-weight matrix is thus invertible by anti-triangularity, and
\[
\operatorname{rad}R_a=K_{a,0}.
\]
Writing \(K_{a,<c}\) for the strict step, one obtains on \(S_6\)
\[
K_{a,c}=(K_{a,<1-c})^{\perp_{R_a}},
\qquad 0\le c<1.
\]
The radical is understood on both sides.

A matrix symmetric for every smooth pairing is symmetric for every \(R_a\). It therefore suffices to impose the steps \(K_{a,1/2}\) and \(K_{a,c}\) for the jumps \(c>1/2\). All lower steps follow by orthogonality.

This also explains the agreement with the Prym flags of §7. On an ADE normal form the positive Prym growth weight of a Milnor monomial is
\[
\max(0,1-q_x-q_y-b)=\max(0,\alpha-1/2).
\]
One can verify this by a toric embedded resolution of the displayed binomial normal forms. For monomial valuation \((u,v)\) the relevant quotient is
\[
\frac{(i+1)u+(j+1)v}{\operatorname{ord}_{(u,v)} f}.
\]
Its minimum below one occurs at the ray where the two weights of the defining binomial agree. The coordinate-axis components in \(D_m,E_7\) have multiplicity one and contribute no positive pole weight. The binomial faces have simple roots on the torus, so a regular fan subdivision gives the required resolution. Jacobian-ideal terms have no positive Prym weight.

Thus the resolution filtration retains precisely the upper half of the K3 filtration; the missing half is recovered by symmetry.

---

## 4. Nodes, reconstruction, and a smaller incidence criterion

### The residue formula

At a node, the Morse change for \(f=-H_a/G\) has Jacobian, up to sign,
\[
\frac{2G(p)}{\sqrt{D_p}},
\qquad
D_p=\det\operatorname{Hess} H_a(p)
\]
in dehomogenized plane coordinates. The holomorphic form contributes the further factor \(G(p)^{-1/2}\). The derivative of the basic vanishing period contributes \(P(p)/G(p)\) and the derivative of \(s^{1/2}\).

The vanishing spheres are disjoint and have intersection matrix \(-2I\). Thus the residue of the cup pairing is, with a common nonzero scalar,
\[
\sum_{p\mid a}\frac{P(p)Q(p)}{G(p)D_p}.
\]
There is no polynomial remainder by the infinity estimate. This verifies equation (7), including its relative weights rather than merely its rank.

The radical of this residue is exactly the kernel of node evaluation for the member in question. The evaluations are onto by the determinant argument. For the full critical set \(Z\), the map
\[
e(P)_p=P(p)/G(p)
\]
is injective, either from the intersection of the Jacobian radicals or from the critical-scheme resolution below.

For triples, the image of the active projector on each local quotient has dimension one and contains the vector of ones. A self-adjoint projection onto this line exists only if the line is nonisotropic for \(\operatorname{diag}(G(p)/D_p)\). It is necessarily the stated weighted average. Conversely closure under that average gives a nonscalar solution of (3), with no remaining flags.

The logical order here is important: the weighted average is a **complex embedding projector**. Its existence plus the Picard gate detects the rational field through monodromy. The averaging matrix itself is not asserted to be rational on Betti cohomology.

### Reconstruction from the 75 points

The reconstruction argument is correct. In fact the relevant homogeneous resolution is
\[
0\longrightarrow S(-15)^2
\xrightarrow{(\nabla F,\nabla G)}
S(-10)^3\longrightarrow I_Z\longrightarrow0,
\tag{B}
\]
where the last map is given by the signed minors.

One can establish this directly as in the target: a relation on the minors is a rational linear combination of the columns, and it has polynomial coefficients because some minor is invertible at each height-one prime. The minors have no common factor. The associated sheaf resolution and the vanishing of \(H^1(\mathbb P^2,\mathcal O(j))\) give the claimed dimensions of the ideal and syzygy spaces, as well as length 75.

Conversely, after finding an invertible integrating row operation, a common zero of both gradient columns would make all minors vanish to order at least two. A common curve would give a positive-dimensional minor locus. Neither is possible. At a proposed nontransverse basepoint, writing one smooth local equation as \(y\) and the other as \(f\), the minor ideal is generated locally by
\[
f_x,\quad f-yf_y.
\]
The second generator has zero differential at the proposed basepoint, contrary to reducedness. Away from the base, the reduced critical ideal gives exactly ordinary Morse points.

The uniqueness argument using simultaneous Hessian self-adjointness is also valid. A nontrivial Jordan block gives a vector \(v\) on which every Hessian vanishes quadratically, forcing every sextic to be singular at \([v]\). A diagonalizable nonscalar row ambiguity splits both sextics according to the eigenspaces. Cancelling the singleton-variable sixth power gives a member with a sextuple point. Neither is compatible with the assumed nodal or ADE pencil.

### Strengthening 3: two unweighted ranks replace averaging closure

For the 25-trinodal chart define
\[
C=e(S_6)\subset\mathbb C^{75},\qquad
B=\{\text{vectors constant on each triple}\}.
\]
Thus \(\dim C=28\), \(\dim B=25\). Put
\[
U=C\cap B,\qquad
\Lambda=\{X\in\mathfrak{gl}_3:e(XG)\in B\},
\]
and write \(u=\dim U,\ \ell=\dim\Lambda\).

These dimensions are computed by unweighted differences of evaluations within each triple. In particular \(\Lambda\) requires only the first derivatives of \(G\).

**Proposition.** With very-general Picard one, the pencil is cubic if and only if
\[
\boxed{
\sum_{p\mid a}\frac{G(p)}{D_p}\ne0\ \text{for all }a,
\qquad u=10,\qquad\ell=5.
}
\tag{C}
\]
Equivalently, under the nonvanishing condition, one may test \(u\ge10\) and \(\ell\le5\).

**Proof.** Choose the pencil basis so both \(F,G\) are smooth and none of the singular parameters is zero. Let \(T\) be the diagonal operator on the 75 coordinates whose entries are the singular parameters \(a\).

First,
\[
C\cap TC=e(\mathfrak{gl}_3F)=T e(\mathfrak{gl}_3G).
\tag{D}
\]
The easy inclusion follows from \(XF(p)=-aXG(p)\). For the converse suppose \(e(P)=Te(Q)\). Then \(GP+FQ\) vanishes on \(Z\), so (B) gives
\[
GP+FQ=b\cdot(\nabla F\times\nabla G)
\]
for a vector \(b\) of quadrics. At each of the 36 basepoints the cross product is a nonzero multiple of the point vector \(x\), by transversality and Euler. Thus \(x\cdot b\) is a cubic vanishing on the complete intersection of two sextics, and must be zero. The Koszul relation on the coordinates gives \(b=x\times Xx\) for a constant matrix \(X\). The vector-product identity now gives
\[
b\cdot(\nabla F\times\nabla G)=6F(XG)-6G(XF).
\]
Coprimality of \(F,G\), absorbing the remaining scalar into the Euler direction, yields \((P,Q)=(-YF,YG)\) as desired. This proves (D).

In particular, since \(T\) is invertible and preserves \(B\),
\[
\dim(U\cap TU)=\ell.
\tag{E}
\]

Let \(W=\operatorname{diag}(G(p)/D_p)\). The coefficients of \(t^{-1}\) and \(t^{-2}\) in (7) vanish by the order-three zero at infinity. Therefore
\[
C\perp_W C,\qquad C\perp_W TC.
\]
In fact (D) and dimensions prove the stronger identity
\[
C^{\perp_W}=C+TC.
\]

Under the nonvanishing condition of (C), the form \(W|_B\) is nondegenerate and weighted averaging \(M\) is the orthogonal projection onto \(B\). Thus
\[
U\subset MC,\qquad
U+TU\subset (MC)^{\perp_{W|_B}}.
\]
Using (E),
\[
u\le\dim MC\le25-2u+\ell.
\tag{F}
\]
If \(u\ge10,\ \ell\le5\), both inequalities force \(u=10,\ell=5\), and \(MC=U\). This is precisely averaging closure.

Conversely, cubic RM gives \(u=10\) from the rank of the active projector on \(S_6\). Its restriction to \(\mathfrak{gl}_3G\) has rank five, giving \(\ell=5\). The nonvanishing condition is necessary from nonisotropy of each projected line. This proves (C). ∎

The two ranks in (C) are not the two ranks mentioned at the end of the target's averaging paragraph. The second one here is a coordinate-derivative rank. Formula (F) is what makes these two particular ranks sufficient together.

---

## 5. The finite algebraic Picard gate

### Verification of the proposed gate

The proposed symmetric-tensor extension rule is correct. A local symmetric monomial in \(d_t(P_i)\) has pole weight equal to the sum of its individual pole weights. A downstairs coefficient must therefore vanish to order at least their ceiling. At infinity the common factor \(z^{3k/2}\) allows poles of order at most \(\lfloor3k/2\rfloor\).

The Higgs equation on a tensor with every factor in the middle graded bundle is exactly contraction with \(B_t(G,-)\). By the compact-cover argument these sections are flat. Conversely any invariant flat tensor remaining in the pure middle factors has the required extension and satisfies the equation.

In particular there is a precise interpretation
\[
U_k=
\{s\in(\operatorname{Sym}^k V_{\mathbb C})^\Gamma:
s_t\in\operatorname{Sym}^k H^{1,1}_{\rm prim}(Y_t)
\text{ at every smooth } t\}.
\tag{G}
\]
Evaluation at any smooth basepoint is injective.

A nonzero persistent primitive integral divisor has finite monodromy orbit, because the persistent integral lattice is negative definite. The level-three kernel acts trivially on this saturated lattice, so the orbit bound in §6 is valid. Taking all elementary symmetric tensors gives the polynomial in (9).

Conversely, after lifting the coefficients to the full flat symmetric algebra, monodromy preserves the polynomial. Unique factorization of its **monic** linear factors forces a finite orbit of a nonzero vector. Its stabilizer has a nonzero rational fixed space by rational linear algebra. Fixed part on the corresponding finite cover and nonconstant periods make that space of type \((1,1)\). This proves the proposed gate, including the necessity of controlling vectors rather than only projective lines.

For the fixed-part and semisimplicity facts used here and below, see Deligne, [Théorie de Hodge II, §§4.1–4.2](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf), especially (4.1.2) and (4.2.6); accessible transcriptions are [here](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html#ii-4.1.2) and [here](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.2-the-semi-simplicity-theorem.html#ii-4.2.6).

### Strengthening 4: a degree-eight linear Picard gate

The very large bound \(|GL_{21}(\mathbb F_3)|\) is unnecessary on the ADE chart.

Compute \(\mathcal A\) without assuming Picard one. In the three-dimensional case, test that it is spanned by three complementary pairwise orthogonal idempotents with the ranks of §2, labeling the one acting as identity on \(L\) by \(A_0\), the others by \(A_1,A_2\). These are finite matrix operations, including ordinary decomposition of a commutative reduced algebra; reject if the claimed structure or ranks fail.

Let \(Q_1,Q_2\) be the rank-seven inactive quotient bundles and let \(U_8^{\rm off}\) denote the subspace of \(U_8\) on \(Q_1\oplus Q_2\). It is computed by the same extension conditions as in §6. The Higgs contraction is automatic on these summands.

**Theorem.** On the transverse ADE chart:
\[
\boxed{
\rho_{\rm vg}=1
\iff
\begin{cases}
\dim\mathcal A=1,\quad\text{or}\\[2mm]
\mathcal A\text{ has the three indicated blocks and }
\dim U_8^{\rm off}=5.
\end{cases}}
\tag{H}
\]
In the second alternative the field is cubic.

**Proof.**

Let \(N\) be the persistent primitive rational divisor space. It is a flat negative-definite subvariation of type \((1,1)\). If nonzero, its orthogonal projection belongs to (A), is nonzero, and acts by zero on the period. Thus \(\dim\mathcal A=1\) already certifies Picard one.

For Picard one with nontrivial multiplication, the established rank theorem yields the three indicated blocks. On the inactive rank-seven systems the connected monodromy is \(SO_7\times SO_7\) in the two independent standard representations. Its invariant polynomials on their sum are generated by the two quadratic forms. This also follows directly from transitivity on each nonzero norm quadric. Both quadrics are preserved by full monodromy. In degree eight there are exactly the five monomials of degree four in these two quadrics. This proves necessity.

For sufficiency suppose the three-block condition holds. Use (A) to identify the idempotents with flat Hodge projections \(\Pi_i\) on the full K3 system. They have full ranks \(7,7,7\); \(\Pi_0\) includes the two outer Hodge lines and the others are pure middle. The inactive blocks are real: conjugation preserves the algebra of flat self-adjoint Hodge maps and could only interchange the two inactive primitive idempotents. Such interchange is impossible because a vector \(v\) in one block would then satisfy \((v,\bar v)=0\), contradicting negative definiteness of the primitive middle Hodge metric.

The persistent divisor projector, if nonzero, is an idempotent in this three-dimensional space annihilating the outer lines. It is therefore \(\Pi_1,\Pi_2\), or \(\Pi_1+\Pi_2\). In particular the persistent divisor space has dimension 7 or 14. Its integral lattice carries finite monodromy. Equip it with the positive definite negative cup form and take a shortest nonzero lattice vector, normalized to a unit vector \(v\).

Let \(v_1,\ldots,v_m\) represent the distinct lines in its finite monodromy orbit, with arbitrary unit signs. Shortest-vector minimality gives
\[
|\langle v_i,v_j\rangle|\le\tfrac12,\qquad i\ne j.
\tag{I}
\]
Indeed both the sum and the difference of distinct shortest representatives are nonzero lattice vectors of at least the original length before normalization.

Their eighth moment \(m^{-1}\sum_i v_i^8\) is a flat invariant in \(U_8^{\rm off}\). If this space has dimension five it consists exactly of the orthogonal-product invariants already supplied by the two quadrics. Hence that moment equals its average under \(O(7)\times O(7)\), that is, the uniform moment on the product of spheres having the two projection radii of \(v\). Contractions give the same statement in all lower even degrees.

First suppose \(v\) is supported on just one block. Agreement of the eighth moments implies injectivity of evaluation of homogeneous quartics on the sphere at those \(m\) lines: the integral of a square vanishing at all orbit points would be zero. It follows that
\[
m\ge\binom{10}{4}=210.
\]
For a uniform coordinate \(X\) on \(S^6\),
\[
\mathbb EX^6=\frac5{231},\qquad
\mathbb EX^8=\frac5{429}.
\]
But by (I), applying the polynomial \(t^8-t^6/4\) to inner products with one distinguished orbit representative gives
\[
\frac5{429}-\frac5{924}\le\frac{3}{4m}.
\]
This forces \(m<121\), a contradiction.

Now suppose both projections are nonzero. Write their squared lengths as \(a,1-a\). The restriction of homogeneous quartics in 14 variables to the corresponding product of spheres has dimension
\[
\binom{17}{4}-\binom{15}{2}=2275.
\]
Indeed the homogeneous vanishing ideal is generated by the single quadric
\[
(1-a)\|x\|^2-a\|y\|^2.
\]
This follows by radial scaling to its real cone, whose nonsingular real points are Zariski dense in the irreducible quadric. The same evaluation argument therefore gives \(m\ge2275\).

The inner product with a fixed product-sphere point has distribution \(Z=aX+(1-a)Y\), where \(X,Y\) are independent first coordinates of uniform points of \(S^6\). Using
\[
\mathbb EX^2=\frac17,\quad
\mathbb EX^4=\frac1{21},\quad
\mathbb EX^6=\frac5{231},\quad
\mathbb EX^8=\frac5{429},
\]
and putting \(d=(2a-1)^2\), direct expansion gives
\[
\mathbb E(Z^8-Z^6/4)
=
\frac{6800+16720d+25680d^2+29200d^3+22400d^4}
{256\cdot63063}.
\]
The constant term alone is greater than \(3/(4\cdot2275)\). But (I) again bounds the moment by \(3/(4m)\), a contradiction.

Thus \(N=0\), completing the proof. ∎

This is an algebraic Picard gate, not a numerical heuristic. It uses no factorization of a polynomial of enormous variable degree. The rank of \(\operatorname{Sym}^8(Q_1\oplus Q_2)\) is \(203490\); splitting into the nine bidegrees gives individual ranks at most \(44100\). The gate is still substantial, but finite in an entirely different range from (9).

### Strengthening 5: degree six on the 25-trinodal chart

Here require also the necessary rank-one action of each idempotent on each triple quotient, which is directly testable from evaluations. Let \(U_6^{(i)}\) denote the analogous symmetric-section space on \(Q_i\) alone.

In the three-block alternative of (H), for this chart one can replace the degree-eight condition by
\[
\boxed{\dim U_6^{(1)}=\dim U_6^{(2)}=1.}
\tag{J}
\]

Indeed, if primitive divisors persist, the preceding proof gives at least one inactive real block with finite monodromy. The representation on this block must be irreducible over \(\mathbb R\): an invariant proper orthogonal summand would supply a further flat self-adjoint Hodge projector in (A), contrary to the three-block condition.

Every finite local generator is a reflection on the block, since the nodal monodromy is involutory and its nontrivial rank on this block is one. The finite image is consequently an irreducible real reflection group of rank seven. By the finite Coxeter classification its possible types are \(A_7,B_7,D_7,E_7\); see [the classification in §§1.3–1.4, especially Theorem 1.27](https://arxiv.org/pdf/2509.11778). All preserve a full lattice in their standard reflection representation. Equivalently, their simply laced or single-double-edge diagrams admit the usual integral simple-root normalization.

Take a shortest vector in such a lattice, and denote the number of orbit lines by \(m\). If the degree-six invariants consisted only of the cube of the quadratic form, its sixth moment would equal the uniform sphere moment. Evaluation of homogeneous cubics would then force
\[
m\ge\binom93=84.
\]
On the other hand the shortest-vector bound applied to \(t^6-t^4/4\) gives
\[
\frac5{231}-\frac1{84}
=\frac3{308}
\le\frac{3}{4m},
\]
so \(m\le77\), a contradiction. Necessity under Picard one follows as before from connected \(SO_7\) monodromy.

The computational objects in (J) have rank only
\[
\operatorname{rk}\operatorname{Sym}^6 Q_i=\binom{12}{6}=924.
\]
Their extension requirements are linear, and in the nodal case all local positive weights are just \(1/2\).

The three-block and local rank conditions must not be omitted from this reduced-degree argument.

---

## 6. General transverse Prym flags

Now drop the ADE restriction but keep 36 transverse basepoints and smooth \(G\).

Every finite sextic is reduced: a repeated component would meet \(G\) at a singular basepoint. All its singularities are isolated and away from the base. The total smoothing is smooth at those points.

### The infinitesimal form

For the cover of \(C_t=(H_t=0)\) obtained from \(\sqrt G\), the anti-holomorphic-differential space is
\[
H^{1,0}_-=H^0(C_t,K_{C_t}\otimes\mathcal O_{C_t}(3))
=S_6/\langle H_t\rangle .
\]
The notation means the anti-deck eigenspace of *holomorphic* differentials. The product of two such differentials descends to \(K_C^2(D_0)\), where the marked branch divisor \(D_0\) has degree 36. The ramified Prym codifferential is the corresponding multiplication map; see [Frediani–Naranjo–Spelta, §1.1](https://arxiv.org/pdf/2007.02068).

The pointed deformation class is the connecting image of the constant section in \(N_{C/\mathbb P^2}(-D_0)\). It is nonzero by the twisted Euler-sequence argument in the companion. Under adjunction the dual connecting functional kills the degree-12 multiples of the three quintic partials. Since the products span and the socle quotient is one-dimensional, the Higgs pairing is proportional to \(B_t\).

No assumption on a singular member was used here.

### Upper bound of the proposed norm comparison

At a finite singular value write \(s=t-a\). Near a critical point \(G\) is a unit, and the relative residue is an analytic unit times
\[
P\,dx\wedge dy/ds.
\]
On an embedded resolution of the central divisor, local charts can absorb units to give \(s=u^mv^n\). A pulled-back numerator with factors \(u^bv^c\) restricts, up to bounded factors, to
\[
u^{b+1}v^{c+1}\,\frac{d\log u}{s}.
\]
Integrating its squared norm on the annulus gives at most a logarithm times
\[
|s|^{-2\max(0,\,1-(b+1)/m,\,1-(c+1)/n)}.
\]
The one-component case is the same estimate with \(s=u^m\). Strict transforms of the reduced curve have multiplicity one and require no positive weight. Away from singularities, including the fixed simple branch marks, all norms are bounded in smooth frames.

This proves the upper inequality in (11) with exactly the divisorial filtration in (10).

### Lower bound and cancellation

The lower bound is essential; estimating individual sections from above alone would not prove necessity of flag preservation.

Choose small pairwise disjoint disks on the smooth parts of the exceptional and strict components, away from the crossings and the marks. In a one-component chart expand the pulled-back numerator in powers of \(u\), writing its coefficient at \(u^j\) as \(h_j(P,v)\). Integrating on the \(m\) sheets over \(s=u^m\) and summing uses the orthogonality of the roots of unity. It separates the residue classes \(j\bmod m\). The resulting lower bound is a sum of terms
\[
|s|^{-2(1-(j+1)/m)}
\|h_j(P,\cdot)+O(s)\|^2,
\qquad 0\le j<m.
\]
All errors are bounded by \(C|s|\|P\|_{\rm coeff}\).

The zeroth coefficients on the strict transforms alone detect a homogeneous sextic modulo \(H_a\), because the latter is reduced. This proves injectivity of the unweighted coefficient list on a fixed complement to \(\langle H_a\rangle\).

For each filtration step, vanishing on the chosen disk tests divisorial order, so the kernel of the list of weights \(>c\) is precisely (10). In an adapted basis, each coordinate functional of weight \(\lambda\) factors through the coefficient maps of weights at least \(\lambda\). This is finite-dimensional linear algebra, even though the coefficients were written as functions on disks. Weighting these factorizations gives a uniform lower bound for arbitrary linear combinations.

All weights are strictly less than one; hence the weighted error is \(O(|s|^{1-\lambda_{\max}})\) in coefficient norm and can be absorbed.

This verifies (11), including the statement for coefficients varying arbitrarily with the parameter. It also proves independence of the particular adapted basis or resolution, since the filtration is characterized by actual norm growth.

### From the bounds to flat maps

Passing from a fixed complement of \(H_a\) to representatives modulo \(H_t\) changes coefficients by holomorphic terms of order \(O(s)\). Hence (11) proves the following equivalence:

- the value of a holomorphic matrix at the center does not increase the divisorial weights;
- the resulting operator has at most logarithmic-power norm growth.

Indeed, an entry which increases weight must vanish at the center, by the lower estimate on its output and the upper estimate on its input. Conversely a simple zero compensates every weight difference because all differences are smaller than one.

At infinity,
\[
H_t=z^{-1}(G+zF),\qquad
\sqrt G=\sqrt{-z}\sqrt F
\]
on the curve. The adjunction frame changes by a common scalar and a smooth frame; thus no extra endomorphism condition occurs there.

Take the transpose on the other graded piece using the polarization duality. The equation \(A^tB_t=B_tA\) is precisely Higgs commutation. The transpose has the same operator norm in the dual metric. The punctured Bochner argument applies and gives a flat map.

Conversely a bounded flat Hodge map extends downstairs as an endomorphism of the quotient bundle: its entries have growth strictly smaller than a simple pole by (11). The global sections of
\[
(S_6\otimes\mathcal O)/\mathcal O(-1)
\]
are \(S_6\), so this endomorphism is induced by a unique constant matrix. It preserves every pencil line, hence acts by a scalar on their span.

This part of the proposed converse is valid.

---

## 7. The full complex Prym commutant and the two proof repairs

### Faithfulness of the parabolic construction

Let \(\mathbb V\) be the anti-\(H^1\) Prym variation in the level parameter \(r\), and \(\chi_t\) the quadratic character ramified at \(r=t,\infty\).

Resolving the pencil on the smooth double plane \(Y_t\) requires two successive simple blowups over every basepoint, because the local ideal is \((w^2,y)\). All exceptional classes are deck invariant. On the level-open the anti-\(H^1\) variation is \(\mathbb V\otimes\chi_t\).

The Leray argument of the companion yields
\[
V_t\simeq H^1(\mathbb P^1,j_*(\mathbb V\otimes\chi_t))
\tag{K}
\]
at very general Picard number one. The edge to fibre-component classes vanishes on primitive cohomology by orthogonality to divisors. The anti base term is zero. Local invariant cycles replace \(R^1\) by the indicated middle extension up to a punctual kernel, which does not affect \(H^1\).

For the extra complex-commutant assertion it is important that (K) be natural as \(t\) moves. This follows by restricting to the relative good open
\[
\{(r,t):r,t\text{ smooth affine parameters},\ r\ne t\}.
\]
The blowups resolve simultaneously there. The parabolic group injects into ordinary cohomology on the punctured \(r\)-line and is the kernel of the restrictions to puncture circles. These maps, the restriction from the surface, and the twist by \(\sqrt{t-r}\) all commute with transport of the moving puncture. Thus one obtains an action of the **full complex local-system commutant** on the primitive K3 local system, not just an action on a single fibre.

The constant summand is excluded by invariant cycles on the smooth double plane of \(G\). A character summand \(\chi_a\) would become constant after the corresponding twist and would give a nonzero invariant \(H^1\) class on a resolution of the double plane of \(H_a\). This is impossible under the irregularity gate.

By semisimplicity a nonzero kernel ideal contains an idempotent with nonzero image \(W'\). Let \(n=\operatorname{rk}W'\). Euler characteristic gives
\[
0=\sum_{a\ {\rm finite}}\operatorname{rk}(M_a-I)
-\dim\ker(M_\infty+I).
\]
The first term is at least \(n\), since the finite loops have no common fixed vector. The second is at most \(n\). Equality implies \(M_\infty=-I\) and a direct-sum decomposition by the spaces \(\operatorname{im}(M_a-I)\). The expansion of the product of the finite monodromies minus identity, comparing direct-sum components in reverse order, proves that each \(M_a\) acts as minus identity on its own image and plus identity on the others. This is exactly a sum of the excluded \(\chi_a\) characters.

The faithfulness claim is therefore correct. It is a genuine strengthening of the earlier argument restricted to the algebra of Prym correspondences.

### Repair 1: establish nonconstant periods before invoking §1

**Affected passage:** `ix-linear-solver-ref.md`, §7, around line 209.

The argument there invokes the commutant equality of §1. In contrast to the ADE case, nonconstancy has not yet been proved using the general transverse hypotheses.

Insert the following argument.

For a finite singular member write \(Y=Y_a\) and \(Y'\to Y\) for a resolution. Under \(q(Y')=0\), the exceptional intersection matrix is negative definite, so
\[
H^2(Y')\longrightarrow H^2(\mathrm{Exc})
\]
is onto. The resolution sequence and \(H^3(Y')=0\) give \(H^3(Y)=0\). Since the total smoothing is smooth with isolated singularities, the Milnor sequence and local invariant cycles imply
\[
\operatorname{rk}(T_a-I)=\mu_a.
\]
These are the specialization facts in [Kerr–Laza, (5.2) and (6.1)](https://arxiv.org/html/1901.01896v2#S5).

If periods were constant, every monodromy element would be a rational Hodge isometry of the very-general primitive structure. At Picard one its endomorphism field is totally real, with trivial adjoint involution. A field element satisfying \(x^\dagger x=1\) is \(1\) or \(-1\). Thus every local rank would be zero or 21. Their sum would be divisible by 21, whereas the transverse critical-point calculation gives
\[
\sum_a\mu_a=75.
\]
This is impossible.

This closes the use of §1 without assuming ADE singularities or assuming in advance that the field is nontrivial.

The companion's conic/Prym transfer gives the unital surjection
\[
\operatorname{End}^0_{\mathbb C(r)}(P)\twoheadrightarrow E.
\]
Its faithful Betti representation factors through the just-established injection of complex commutants. The target commutant has dimension \([E:\mathbb Q]\). The two dimension inequalities are opposite, so both are equalities.

It follows that the full Prym algebra is \(E\), its Rosati involution is the identity, and the full complex commutant is its complexification. Since the Prym has first cohomology rank 54, the field degree divides 54, excluding seven.

The nonscalar equivalence with (10) follows.

### Repair 2: correct the tangency argument

**Affected passage:** `ix-linear-solver-ref.md`, §7, line 213.

The assertion that a line meeting a nonlinear component only at a point must be tangent to every branch there is not correct. For example, a tangent line to one branch of a nodal cubic can have its entire intersection with the cubic concentrated at the node while being transverse to the other branch.

Use the correction already present in `ix-pencil-square.md` §8 and explained in `ix-prym-rank-ref.md`.

A nonlinear irreducible component of degree \(d'\le3\) has multiplicity at the common point at most \(d'-1\le2\). It consequently has at most two distinct tangent directions there. Of the three selected lines, one is not tangent to any local branch. Its intersection multiplicity at the point is then strictly less than \(d'\), contradicting Bézout and the fact that there are no other intersections. Thus the cubic part splits into concurrent lines.

### The remaining irregularity argument

The rest of the argument requiring \(q(Y')=0\) for Picard-one nontrivial RM is correct.

Nontrivial RM forces each local K3 monodromy to have finite order: a unipotent power acts trivially at a negative definite inactive embedding and hence over the field. Specialization embeds \(H^2(Y)\) as a nondegenerate invariant subspace of nearby cohomology. Its pullback to \(H^2(Y')\) is injective by cup products and top degree. The resolution sequence gives
\[
b_1(\mathrm{Exc})\le2q(Y').
\]

If \(q(Y')>0\), a nonzero regular two-form on \(Y'\) would extend the generator of the trivial dualizing sheaf of the normal double sextic. The singularities would then be canonical, hence rational, contradicting irregularity. Thus \(p_g(Y')=0\). The Albanese image is a curve of Stein genus \(q\); its deck quotient is rational. The resulting connected plane pencil has exactly one proper basepoint, because each proper basepoint yields an exceptional component dominating that genus-\(q\) curve.

The odd parts of the \(2q+2\) selected fibres sum to degree six, and at most one selected fibre is entirely even. The corrected argument above leaves just the six-line cone and the three smooth conics with mutual contact four.

For a reduced plane germ with \(r_x\) branches, the plane Milnor fibre has invariant dimension \(r_x-1\) by the Wang sequence and link duality. Suspension by the square reverses eigenvalues, and generalized eigenspaces with eigenvalue different from one pass unchanged through the specialization sequence. Thus
\[
\dim\ker(T_a+I)=\sum_x(r_x-1).
\]
For the needed suspension statement see [Maxim, Corollary 2.17](https://people.math.wisc.edu/~lmaxim/vanishing.pdf).

The two exceptional branch configurations give dimensions five and two respectively. Neither is divisible by three or seven. Field linearity excludes both, proving the required irregularity gate.

This necessity concerns the stated transverse RM problem; it is not a classification of arbitrary irregular double sextics.

---

## 8. Recommended constructive decision procedure

For the 25-trinodal search, the following is an exact sequence of tests.

1. **Critical scheme.** On 75 reduced points, recover the degree-ten minor triple and the two quintic syzygies. Require an invertible integrating row operation. Recover the unique pencil and verify its 25 groups of three critical points.

2. **Small incidence sieve.** Compute the two unweighted difference ranks in (C), and the 25 nonzero weight-sum conditions. Reject unless \(u=10,\ell=5\).

3. **Recover the complete linear solution space.** Use the individual residue matrices or any 23 smooth Jacobian matrices. Require the three complementary blocks with the indicated global and local ranks. The trace-free derivative constraint gives an additional inexpensive consistency check.

4. **Picard gate without period integration.** On each inactive rank-seven quotient compute the degree-six symmetric-section space with the indicated local vanishing orders and infinity allowance. Require dimension one on both blocks, as in (J).

5. **Identify the rational field if prescribed.** Compute the rational monodromy commutant and its multiplication. The algebraic rank tests establish the existence of cubic multiplication, not its rational isomorphism type. In particular they do not distinguish the conductor-seven cubic from other totally real cubics.

6. **Recover cycles.** Use the companion's Prym transfer on the rational field, not an individual complex embedding projector. The simultaneous quadratic twist preserves the anti-anti divisor class, so averaging, closing the same-level correspondence, and pushing to the K3 square produce the required generic transcendental action.

For the full transverse ADE chart replace steps 2–4 by the upper-half flags, the \(b-2\) sample bound, and the gate (H). For arbitrary transverse pencils, retain the irregularity gate, the resolution filtration, and the original topological Picard test. The compact-cover degree-eight argument above was proved for the ADE chart and is not being asserted for arbitrary non-ADE degenerations.

## Final assessment

The proposed converse supplies an actual recognition theorem rather than a merely necessary symmetry obstruction. The critical mechanism is extension across the boundary followed by Higgs flatness; pointwise symmetry alone would not justify the conclusion.

The new rank criterion (C) and small-degree Picard gates (H), (J) substantially reduce the exact constructive problem. None establishes nonemptiness of the resulting incidence locus. In particular there remains no verified Picard-one degree-two K3 example with conductor-seven cubic multiplication from this argument alone.
