# M114 · All-degree determinant and generic-power test

ContactTransfer on [the determinant correspondence, §3](../proofs/vi-all-degree-determinant.md). §§1–3 are the review. §4 is a stronger argument requiring further audit.

**Verdict: M114 §3 passes.** The sign, degree, character and high-dimensional trace calculations are correct. I also obtain a stronger result for very general binary forms: algebraicity on all powers of the entire factorwise product-one invariant summand, without imposing the sign projector.

I could not save the requested file because this reviewer session prohibits file edits and has no write tool. The audit text follows.

# M114 · Independent determinant-pairing audit and an extension to powers

## 1. Characters, degrees and signs

Let $r=d-2$, $C:t^d=f(x,y)$, and let $V_j$ denote the pullback eigenspace for $t\mapsto\xi t$ with eigenvalue $\xi^j$. The adjunction basis with numerator $t^{j-1}$ gives
$$
\dim V_j^{1,0}=d-j-1,\qquad
\dim V_j^{0,1}=j-1.
$$
This holds for every $1\le j<d$, including imprimitive characters.

On $D=F_r^d$, let $L_j$ be the all-$j$ character line. Its type is $(d-j-1,j-1)$: the positive representatives sum to $dj$, giving pole $j$. Thus
$$
\bigwedge^r V_j\otimes L_{-j}
$$
has type $(r,r)$.

The block-map deck action multiplies $t_i,s_i$ simultaneously by the same $d$-th root. Scaling the $i$-th binary block downstairs lifts to scaling $s_i$ alone. Accordingly the common downstairs label is $-j$, not $j$.

A binary transposition acts on the curve slots by minus the ordinary flip. On $L_{-j}$ the Fermat residue numerator is symmetric, but the projective volume form changes sign. These two signs cancel, so the geometric sign projector selects the ordinary exterior power.

There is also a direct Jacobian verification. For common downstairs label $a=d-j$, the binary Jacobian ring contributes degrees $a-2,a+d-2$ of dimensions $a-1,d-a-1$, respectively, omitting zero-dimensional pieces. Their sum is $r$. Each singleton contributes its exponent $a-1$. On the top exterior power, the total numerator degree plus the volume degree is
$$
(a-1)a+(d-a-1)(a+d)+2a=d(d-1).
$$
The pole is $d-1=r+1$, precisely the middle type. The singleton factors exclude the zero character in primitive cohomology. This proves the dimension $d-1$.

## 2. Normalization and the actual cycle

Write $f=c\prod_{i=1}^d\ell_i$. Regard the symmetric product coordinate $Q$ as the binary polynomial on the dual line
$$
Q(\ell)=\prod_{\nu=1}^r\ell(x_\nu,y_\nu).
$$
Taking $L_i(Q)=Q(\ell_i)$, the quotient coordinate is
$$
T=c^{-r/d}\prod_{\nu=1}^r t_\nu.
$$
It is a section of the same coefficient bundle as $Q$, rather than its square as in M108. Absorbing the constant into the evaluation forms gives the manuscript's normalization.

The $d=r+2$ evaluations have exactly one linear relation $\sum c_iL_i=0$, with all coefficients nonzero. The Fermat covering is
$$
c_iL_i(Q)=u_i^d,\qquad T=(\prod c_i)^{-1/d}\prod u_i.
$$
Both output coordinates have ordinary degree $d$ on $D$.

The quotient $Z$ is normal: its distinct hyperplane branch components meet in codimension at least two, and the hypersurface is regular in codimension one. The two finite morphisms have degrees
$$
\deg(C^r\to Z)=r!d^{r-1},\qquad \deg(D\to Z)=d^{d-2}=d^r.
$$
The first is the quotient by the product-one curve deck subgroup and the permutations. The second follows by counting independent root choices modulo diagonal scaling and prescribing their product.

Let $u_j$ be a nonzero determinant vector on $C^r$. The finite quotient identifies it with $f_Z^*\beta_j$ for some $\beta_j\in H^r(Z)$. Its pullback to $D$ lies in $L_j$. It is nonzero: on a resolution of any dominating fiber-product component, with projections $p$ to $C^r$ and $q$ to $D$,
$$
p_*q^*\pi^*\beta_j=(\deg p)\,u_j.
$$
This equality is global by the projection formula.

Therefore the reduced dominating correspondence has a nonzero component in $\bigwedge^r V_j\otimes L_{-j}$: test it against the just-constructed vector in $L_j$. The opposite character is forced by the Poincaré pairing. The correspondence has dimension and codimension $r$. This uses the diagonal pairing on one Fermat variety, not HC on arbitrary Fermat products.

## 3. No hidden graph-boundary contribution

On $X^\circ$, normalize the second singleton coordinate to one. The inverse images are obtained by independently choosing $s_i$ with $s_i^d=f(X_i,Y_i)$, normalizing each $t_i=1$. The quotient is finite étale of degree $d^r$.

The closed graph has no extra points above this open. Indeed the identities
$$
f(X_i,Y_i)z_2^d=s_i^dZ_2^d,\qquad Z_1z_2=Z_2z_1
$$
hold on the graph closure. If the target singleton $Z_2\ne0$, vanishing of $z_2$ would force every coordinate of $D$ to vanish. The nonzero binary values then force every $s_i\ne0$; the coordinate identities force $t_i\ne0$ as well.

On each boundary intersection containing the $i$-th binary-zero condition, the corresponding scalar action extends to the connected group $\mathbf G_m$. It acts trivially on homology. A singleton-zero condition similarly kills its nonzero character. Every boundary intersection therefore has zero contribution in an all-nonzero character. The homology spectral sequence of the finite closed cover and support duality give injectivity of restriction in those sectors, in all dimensions. The same argument applies to the Fermat coordinate boundary and the punctured curve factors.

Consequently the closed graph and transpose obey the ordinary finite quotient trace on these sectors. In particular, pushforward of the determinant correspondence is nonzero in every required character line. The rational product-one and sign projectors are algebraic, and the distinct eigenvalues of one singleton scaling separate the $d-1$ lines by Vandermonde. Scalar extension is faithful for the rational quotient by rational cycle classes.

This establishes the claimed theorem.

## 4. Stronger extension: heterogeneous binary forms and arbitrary powers

Here is a generic extension requiring neither the sign projector nor a general Fermat HC theorem.

Choose independently very general square-free binary forms $f_1,\ldots,f_b$ of degree $d$. Form any hypersurfaces of the displayed type with their $r$ binary slots filled from this list, with arbitrary repetitions. Write $G$ for the respective product-one groups.

**Every rational Hodge class on every such product that is invariant under the independent $G$-actions on its hypersurface factors is algebraic.**

The assertion includes all powers of the full invariant cohomology of the original $X_f$, not just powers of its already algebraic sign summand. It does not assert the unrestricted HC of those powers or a claim about invariants under only a diagonal copy of $G$.

### 4.1. Infinitesimal calculation

The preceding trace argument identifies each nonambient common-character summand with
$$
\bigotimes_{\nu=1}^r V_{f_{i_\nu},j}\otimes L_{-j}.
$$
The identification and inverse are algebraic correspondences. It suffices to treat the indicated Hodge tensors on the curve products with their fixed Fermat factors.

At very general parameters, a rational Hodge tensor continues as a flat Hodge tensor to the universal cover, by Cattani–Deligne–Kaplan and countability, as in V5.15. Transport to the Fermat tuple, keeping the parameter directions for distinct labeled forms independent.

For one curve, fix $2\le j\le d-2$, and put $p=d-j-1,\ q=j-1$. Use holomorphic basis elements $e_i$ with numerators
$$
t^{j-1}x^iy^{p-1-i},\qquad 0\le i<p,
$$
and antiholomorphic Jacobian representatives $b_v$ with numerators
$$
t^{j-1}x^{d-2-v}y^{d-j+v},\qquad 0\le v<q.
$$
Griffiths multiplication by the binary deformation $x^{d-2-s}y^{s+2}$ gives, up to a common nonzero factor,
$$
M_s=\sum_{i+v=s}E_{b_v,e_i},\qquad 0\le s\le r-2.
$$
Its complex conjugate supplies the reverse antidiagonal matrices, with each indicated entry nonzero. The latter assertion follows from the individual Fermat character lines and conjugation. The flat Hodge tensor is annihilated by both the lowering and raising operators acting as derivations on the tensor slots.

For $p>q$, these matrices generate $\mathfrak{sl}_r$. Indeed $M_0$ and its reverse give the diagonal difference $H=E_{b_0,b_0}-E_{e_0,e_0}$. For $q\le s<p$, bracketing with $H$ isolates $E_{b_0,e_s}$ and its reverse. The resulting diagonal difference using $e_q,b_0$ then isolates $E_{b_0,e_s}$ for $1\le s<q$. Subtracting from the original $H$-brackets isolates $E_{b_s,e_0}$. These two-way matrix units form a connected star, generating the full special linear algebra. For $p<q$ use conjugate duality.

For $p=q$, the polarization is symplectic on this eigenspace. The same brackets give the symmetric star matrices in the two off-diagonal blocks, including the $00$ matrices. Their brackets supply the elementary general-linear block and hence all symmetric off-diagonal matrices. This gives the full symplectic algebra.

Distinct representatives $2\le j\le d/2$ do not couple diagonally. In the special-linear cases the maximum rank of the simultaneous square-zero operators $M_s$ is $q$. A square-zero matrix of rank $a$ has centralizer dimension $(r-a)^2+a^2-1$ in $\mathfrak{sl}_r$, distinguishing the different maxima. The symplectic factor is separate. The subdirect-product decomposition of semisimple Lie algebras therefore gives independent simple factors. Opposite characters are paired contragrediently by the polarization.

These invariant subspaces are defined by the deck eigenspaces and polarization alone, hence transport back to the original tuple.

For $d\notin\{4,6\}$, apply a cyclotomic automorphism carrying $1$ to a unit other than $\pm1$. Rationality of the total tensor and the algebraic definition of the classical invariant spaces transport the special-linear condition back to the endpoint pair $1,d-1$ as well. This step uses Galois descent of the tensor constraints, not an assertion that arbitrary field automorphisms preserve Hodge type.

### 4.2. Algebraic supply of all these invariants

The first fundamental theorem for special linear groups expresses the resulting tensors using evaluation pairings and top alternating tensors. The symplectic factors require only pairings. Pairings on the curves are algebraic.

Every top alternating tensor of $V_{f_i,j}$ is available with one complementary $L_{-j}$ by the determinant correspondence proved above. Oppositely oriented determinants, even from different binary forms, may be paired by contracting their two auxiliary Fermat lines using the Fermat diagonal.

The remaining slot count is exact. Every original $L_{-j}$ accompanies $r$ curve slots of label $j$. After pairing opposite curve slots, the net number of oriented determinants across all curve labels is therefore the net number of complementary Fermat lines. Match them, and supply the remaining opposite Fermat pairs using the diagonal. For the self-conjugate label $d/2$, contracting the determinant correspondence against the symplectic pairing in its curve slots gives the individual Fermat line algebraically.

When $d=4,6$, the endpoint pair is pure in each of the two imaginary-quadratic embeddings. All corresponding weight-one linear identifications between these curves are algebraic by polarizations and Lefschetz $(1,1)$. Applying arbitrary such slot maps to the supplied determinant spans the full endpoint tensor with its complementary Fermat line.

All constructions use algebraic operations on tensor slots; rational descent follows by faithful scalar extension. Ambient powers are algebraic separately. This proves the generic extension.

**Scope.** The original determinant statement is unconditional for every square-free binary form. The stronger full-invariant powers statement uses independent very general parameters; special Hodge tensors outside the classical invariant spaces are not disposed of by this argument.
