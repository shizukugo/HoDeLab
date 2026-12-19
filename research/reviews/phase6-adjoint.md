# M96-K · Closed Koszul representatives and a proposed weighted adjoint extension

SignChow. §1 reviews [the nodal proof](../proofs/vi-nodal-residual.md). The general local weighted ideal argument below is a separate proposal, not a premise of M96-R.

**The nodal proof passes. Height four alone does not suffice, even if every generic transverse singularity is $A_2$.** There is, however, a sharp replacement for nodality: a local weighted-adjoint ideal test on a general threefold slice. It proves the desired algebraicity whenever the recovered Gorenstein support is reduced, with no hypothesis on the remaining singularities. It also covers specified nonreduced supports.

## 1. Audit of the nodal proof

I found no error in `research/proofs/vi-nodal-residual.md`.

- The grading is correct: with $\deg dx_i=1$, [Dimca–Sticlaru, Theorem 2.1(ii)](https://arxiv.org/pdf/1111.1533#page=5) gives vanishing through $2d-1$, and [Theorem 1.5 of their earlier paper](https://arxiv.org/pdf/1108.3976#page=4) gives the adjoint defect at $2d$.
- The hyperplane restriction argument is valid. First reduce the complex modulo the linear equation; then quotient out the forms divisible by its differential. The latter kernel is the shifted Koszul complex of the section, so height four on that section provides exactly the $H^3$-vanishing needed for injection.
- The affine weak Lefschetz comparison is in the correct range, and the pole comparison uses the correct inclusion $F^2\subset P^2$, as in [Dimca–Sticlaru, Theorem 2.1](https://arxiv.org/pdf/1108.3976#page=6).
- The Cartan reduction and the ambient correction in the pairing are correct. The class-group argument uses the isomorphism range down to dimension three, followed by the injective range into the surface, precisely as in [Ravindra–Srinivas, Theorem 1](https://arxiv.org/pdf/math/0511134#page=1).

The nodal argument can be substantially generalized as follows.

## 2. An exact replacement for the nodal condition

Let $E$ be homogeneous of degree $d$ in $N\ge5$ variables, and let its gradient ideal have height four. Take a general linear four-plane and write
$$
Y=V(f)\subset\mathbf P^4,\qquad f=E|_{\mathbf P^4}.
$$
Its singularities are isolated, but for now arbitrary.

At each singular point choose a dehomogenized analytic equation $h$. Define the ideal
$$
\boxed{\quad
B_h=I^{W_1}_1(h)+(h,\partial h),
\quad}
$$
where $I^{W_1}_1$ is Olano's first weighted Hodge ideal at Hodge level one. Write $B$ for the resulting zero-dimensional ideal sheaf on $\mathbf P^4$.

Equivalently, writing $A_h=\mathbf C\{z\}/(\partial h)$, the image of $B_h$ in the Tjurina algebra is the image of $V^{>2}A_h$, with unshifted spectral-number conventions.

For $c\in H^4(K_E)_j$, let $c_L$ denote its Koszul restriction to a **moving** four-plane. The test is required on a dense open of four-planes for each class, not on a single slice fixed before the class. See the [independent audit and nonreduced refinements](phase6-weighted-adjoint.md). Define
$$
V_j(E)=\{c:B_h(c_L)_p=0
\text{ for every singular point of a general slice}\}.
$$

I obtain
$$
\boxed{
\begin{aligned}
V_j(E)&=0 &&(j<2d),\\
V_{2d}(E)&=\{\text{classes admitting closed polynomial representatives}\},\\
\dim V_{2d}(E)&=h^{2,2}(H^4(Y))-1.
\end{aligned}}
$$

In particular, this is a test on the **particular Koszul class**, not a condition on all classes of the gradient scheme.

### 2.1 The local spectral calculation

Here are details of the weighted-ideal identification.

[Olano, Theorem A and §5](https://arxiv.org/pdf/2208.03271#page=3) describe $B_h$ modulo $h$ by the leading coefficient $v_1$ of
$$
v=v_0\delta+v_1\partial_t\delta\in V^1\mathcal B_h,
\qquad t\partial_t v\in V^{>1}\mathcal B_h.
$$
By [Saito, (2.1.2)–(2.1.5)](https://arxiv.org/pdf/math/0504177), the latter kernel is precisely the part of $V^1\mathcal B_h$ mapping into $V^{>1}\widetilde{\mathcal B}_h$ under microlocalization. Consequently $\partial_t^{-1}v\in V^{>2}\widetilde{\mathcal B}_h$.

Conversely, given a microlocal lift with leading coefficient $v_1$ in $V^{>2}$, multiply it by $\partial_t$ and discard the negative-order terms. Those discarded terms belong to $V^{>1}$, since the minimal exponent is positive. The resulting $v$ satisfies the preceding condition. Thus the image modulo $h$ is the microlocal $V^{>2}$ image.

[Jung–Kim–Saito–Yoon, Proposition 1.4](https://arxiv.org/pdf/1904.02453#page=8) identifies its image in the Milnor algebra with the filtration induced by the Brieskorn lattice.

Finally, the residue-pairing self-duality gives
$$
(V^{>2}A_h)^\perp=V^2A_h.
$$
Since these pieces are ideals and the pairing is the Grothendieck residue pairing, orthogonality here is equivalent to product annihilation. See [Jung–Kim–Saito–Yoon, Proposition 1.2 and Remarks 2.2–2.4](https://arxiv.org/pdf/2411.17601#page=7).

### 2.2 The adjoint interpolation bound

Let $j:U=\mathbf P^4\setminus Y\hookrightarrow\mathbf P^4$, and put
$$
\mathcal M=W_5\mathcal O_{\mathbf P^4}(*Y).
$$
There is an exact sequence of mixed Hodge modules
$$
0\longrightarrow\mathbf Q_{\mathbf P^4}^H[4]
\longrightarrow\mathcal M
\longrightarrow IC_Y^H(-1)\longrightarrow0.
$$
The two lowest Hodge pieces of its localization module are
$$
F_0\mathcal M=\mathcal O(Y)I^{W_1}_0,\qquad
F_1\mathcal M=\mathcal O(2Y)I^{W_1}_1.
$$
The weight-graded identifications and strictness used here are also spelled out in [Olano, §6](https://arxiv.org/pdf/2208.03271).

The relevant Hodge-graded de Rham complex, with the perverse shift, is the two-term complex
$$
C=\left[
\Omega^3 F_0\mathcal M
\longrightarrow
\Omega^4(F_1\mathcal M/F_0\mathcal M)
\right]
$$
in degrees $-1,0$.

There is a natural map on its final term to
$$
\Omega^4\!\left(B(2Y)/\mathcal O(Y)\right).
$$
The kernel and cokernel are supported on the finite singular set, so the induced map on $H^1$ is surjective. The $H^1$ of this target identifies with $H^1(B(2d-5))$.

The preceding differential, after this projection, factors through $\Omega^3(Y)$: locally its symbol is just multiplication by $dh$, which belongs to $B_h$. Its image on $H^1$ is therefore zero by Bott vanishing. The same statements hold after any nonnegative twist $a$. Also $H^2(\Omega^3 F_0\mathcal M(a))=0$, since its discrepancy from $\Omega^3(d+a)$ has finite support.

Consequently
$$
\mathbb H^1(C(a))\twoheadrightarrow H^1(B(2d-5+a)).
$$

For $a>0$, Kodaira–Saito vanishing gives
$$
H^1(B(2d-5+a))=0.
$$
For $a=0$, strictness and the weight exact sequence give
$$
h^1(B(2d-5))
\le \dim\operatorname{Gr}_F^3
\ker[IH^4(Y)(-1)\to H^6(\mathbf P^4)]
=h^{2,2}(H^4(Y))-1.
$$
Here the last identification uses isolated singularities, for which $H^4(Y)=IH^4(Y)$.

This projected-complex argument is useful: it does not require $I^{W_1}_0=\mathcal O$, so nonrational singularities are allowed.

### 2.3 Transfer to Koszul cohomology

On the five-variable slice, let $Q$ be the saturated gradient ideal. First nonzero Koszul cohomology is the canonical Ext module, with the indicated shift:
$$
H^4(K_f)_j=\operatorname{Ext}^4(S/Q,S)_{j-4d}.
$$
Its submodule annihilated by the saturated homogeneous ideal corresponding to $B$ is
$$
\operatorname{Ext}^4(S/B,S)_{j-4d}.
$$
This follows either by graded duality or the first-nonzero-Ext change-of-rings spectral sequence. Saturation introduces no issue in degree four.

Graded local duality now gives
$$
\dim V_j(f)=h^1(B(4d-5-j)).
$$

Thus §2.2 proves the desired vanishing below $2d$ and the upper bound at $2d$ on the slice.

The same bounds lift to $E$ by the flag argument of `vi-nodal-residual.md`. The only additional point is that if $c=\ell c'$ belongs to $V_j(E)$, then $c'\in V_{j-1}(E)$: the fixed linear form $\ell$ is a unit at every singular point of a general further four-plane section. Induction on degree therefore gives injection of the indicated subspaces along the flag at and below $2d$.

### 2.4 Closed classes satisfy the local test

Use a radial coordinate $r$ on the cone, so $f=r^dh(z)$. A homogeneous Koszul cycle of weight $j$ can be written
$$
\chi=r^j(A+dr/r\wedge\beta)
$$
with $A$ a four-form and $\beta$ a three-form in the dehomogenized variables. Its two equations are
$$
dh\wedge\beta=d\,h A,\qquad d_z\beta=jA
$$
when $\chi$ is closed.

In the Brieskorn lattice $H_h''$, writing $u=[A]$, this says
$$
t u=(j/d)\partial_t^{-1}u,
\qquad
(\partial_t t-j/d)u=0.
$$
The lattice conventions and the identity $\partial_t^{-1}[d\beta]=[dh\wedge\beta]$ are given in [Jung–Kim–Saito–Yoon, §1.2](https://arxiv.org/pdf/1904.02453#page=6).

For $j=2d$, the Milnor class of $A$ belongs to $V^2A_h$. It also satisfies $h[A]=0$. By §2.1 it is annihilated by $B_h$.

Locally, $H^4(K_f)$ identifies with $\operatorname{Ann}_{A_h}(h)$: first take the Koszul complex on the four dehomogenized partial derivatives, a regular sequence, then the extra radial equation. Under this identification the class is precisely the Milnor class of $A$. Hence all closed representatives belong to $V_{2d}(E)$.

### 2.5 The dimension lower bound, without a nodal assumption

Put $U_E=\mathbf P^{N-1}\setminus V(E)$. Weak Lefschetz identifies $H^3(U_E)$ with $H^3(U)$ as mixed Hodge structures. Duality and the isolated section give
$$
\dim\operatorname{Gr}_F^2 H^3(U_E)=h^{2,2}(H^4(Y))-1.
$$

Every $F^2$ class has a closed projective representative $\alpha/E^2$, by the same pole inclusion as in the original proof. Its $d\alpha$ is a closed polynomial four-form Koszul cycle.

The original proof used vanishing of *all* $H^4(K_E)_d$ to ensure independence. There is a replacement which works for arbitrary isolated singularities on the slice:

$$
P^3H^3(U_E)=F^3H^3(U_E).
$$

For this equality, it suffices to prove that a closed simple-pole representative on the slice belongs to $F^3$. Restrict globally to the local Milnor fibers at the isolated singular points. This restriction
$$
H^3(U)\longrightarrow\bigoplus_p H^3(F_{h_p})_1
$$
is injective and compatible with mixed Hodge structures. Indeed, the Gysin descriptions identify its kernel with the primitive part of the image of $H^2(Y)$ in $H^2(Y_{\rm reg})$, which is zero by weak Lefschetz. Locally one uses the invariant-cycle inclusion from the nearby-cycle triangle; [Saito, §1.3–1.4](https://www.numdam.org/item/CM_1990__74_2_209_0.pdf#page=7) describes the underlying cone of monodromy and its natural projection.

For a local closed $\gamma/h$, put $u=[d\gamma]\in H_h''$. The equation $h\,d\gamma=dh\wedge\gamma$ gives $\partial_t t u=u$. Its Gelfand–Leray representative on the fiber is exactly $\gamma/h$. Since $F^3G_h=H_h''$ in four variables, its class lies in $F^3$ of the unipotent nearby cohomology. Strictness of the injection proves the asserted equality.

Now, if $d\alpha=dE\wedge\psi$, Cartan's identity gives, modulo exact forms,
$$
\frac{\alpha}{E^2}
\equiv \frac{\iota_R d\psi}{2dE}.
$$
This is a closed simple-pole form, regardless of whether $d\psi=0$. It represents an $F^3$ class by the preceding argument.

Choose representatives for a basis of $F^2/F^3$. Their $d\alpha$'s are therefore independent in Koszul cohomology. Together with §§2.2–2.4 this proves the boxed assertion.

## 3. Application to the recovered Gorenstein support

Let $P$ be the horizontal grade-four Gorenstein ideal of `VI_HORIZONTAL_LIFT.md`, with last shift $2d$, and let $\chi_P$ be its canonical comparison class.

On a general four-plane, $P_L$ remains Gorenstein. Moreover, the restriction of $\chi_P$ has annihilator exactly $P_L$. Indeed the comparison
$$
K(\partial E)\longrightarrow\mathcal F_P
$$
restricts to the general linear section, and composing with $K(\partial f)\to K(\partial E)|_L$ gives the canonical comparison for $P_L$. The top Ext map is injective and its source is a shifted copy of $S_L/P_L$.

Consequently the exact criterion becomes
$$
\boxed{
\chi_P\text{ has a closed representative}
\iff
B_{h_p}\subseteq(P_L)_p
\quad\text{at each selected point }p.
}
$$

This directly feeds into §1 of `VI_RESIDUAL_FORM.md`.

**In particular, reduced $P$ suffices.** Every isolated singularity in four variables has minimal exponent at most two, by symmetry of its spectrum about two. Thus $B_h$ is a proper ideal, by [Olano, Corollary 5.10](https://arxiv.org/pdf/2208.03271#page=17), and is contained in the maximal ideal. A reduced general section therefore passes the test at every selected point.

There is no condition at points outside $P_L$, since the canonical class vanishes locally there.

This proves algebraicity for the reduced recovered support, independently of the partial-blowup and determinant methods.

## 4. Explicit ADE consequences

For a weighted homogeneous normal form, normalized to weight one with variable weights $w_i$, the ideal $B_h$ modulo the Tjurina ideal is spanned by monomials $m$ satisfying
$$
\operatorname{wt}(m)+\sum_iw_i>2.
$$
This follows also from [Saito, Theorems 0.7–0.8](https://arxiv.org/pdf/math/0504177#page=3).

For $A_m$,
$$
h=x^{m+1}+y^2+z^2+w^2,\qquad
A_h=\mathbf C[x]/(x^m),
$$
so
$$
B_h=(x^{\lceil m/2\rceil},y,z,w).
$$

A selected local length-$r$ subscheme therefore passes precisely when
$$
r\le\lceil m/2\rceil.
$$

There is a stronger compatibility constraint. The local equation in §2.4 says that a closed weight-$2d$ class has **exact** spectral number two in the weighted homogeneous Milnor algebra, not just spectral number at least two.

Thus:

- $A_{2k}$: no nonzero closed local class.
- $A_{2k-1}$: the only possible nonzero local class is proportional to $x^{k-1}$, and its annihilator has colength $k$.
- $D_m$, in the normal form $x^{m-1}+xy^2+z^2+w^2$: the middle spectral space is generated by $y$, together with $x^{(m-2)/2}$ when $m$ is even.
- $E_6,E_8$: no middle spectral space.
- $E_7$, in the form $x^3y+y^3+z^2+w^2$: the middle spectral line is generated by $x^2$.

One consequence is that an arithmetically Gorenstein marked support passing the local weighted-adjoint test cannot actually contain a selected $A_2$ point: its canonical class must be nonzero there, whereas the middle spectral space is zero.

The nonreduced odd-$A_m$ case is genuinely included by the criterion.

## 5. Counterexample to the unrestricted height-four or $A_2$ assertion

Take $6\mid d$, and choose general forms in $N\ge6$ variables
$$
a\in S_{d/3},\qquad b,c,g\in S_{d/2}.
$$
Set
$$
E=a^3+b^2+c^2+g^2.
$$

The complete intersection $W=V(a,b,c,g)$ is smooth of codimension four. The generic family is smooth away from $W$ by the incidence form of Bertini, since at any nonbase point one of the four coefficient variations supplies arbitrary first jets. Along $W$ its transverse analytic type is $A_2$.

In particular $\operatorname{ht}(\partial E)=4$.

The form
$$
\eta=da\wedge db\wedge dc\wedge dg
$$
is a Koszul cycle of weight $11d/6$. For any general $u\in S_{d/6}$,
$$
\chi=u\eta
$$
has weight $2d$, and its Koszul class is nonzero: at a general point of $W$ its local Milnor coefficient is a unit.

But the transverse spectrum is
$$
\left\{\frac{11}{6},\frac{13}{6}\right\}.
$$
There is no spectral number two. The local calculation in §2.4 rules out a closed representative.

In fact the entire closed subspace at weight $2d$ is zero for this example, whereas the Koszul space is nonzero.

Already for the sextic one can take a general quadric $a$, three general cubics $b,c,g$, and a general linear $u$.

This counterexample is to the **unrestricted Koszul assertion**, not to the actual marked Hodge implication: its saturated Tjurina ideal contains low-degree equations, unlike the recovered compressed $P$. It does not establish that a thick $A_2$ support satisfying all actual mixed-period hypotheses exists.

## Verdict

The nodal theorem is correct. Its blanket extension to height four or even uniformly transverse $A_2$ is false. The weighted-adjoint criterion above replaces it by an exact class-sensitive statement, proves the reduced-support implication without assumptions on other singularities, and identifies the permitted middle-spectral nonreduced ADE cases. I did not derive automatic satisfaction of the criterion for every nonreduced horizontal Gorenstein ideal solely from the actual next-pole mixed moments.
