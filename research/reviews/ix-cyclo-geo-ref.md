# IX.30 — Independent geometric half-twist and mixed-correspondence audit

**Verdict: the arguments in §§1 and 4 are correct.** The valuation has the right sign, the coniveau argument supplies actual correspondences, the generalized inverse is algebraic for the stated reason, and the ordinary partial trace is exactly the desired Hodge morphism.

There are substantial extensions:

1. The geometric construction works for **every purely non-symplectic automorphism of odd order at least five**, without a fixed-curve hypothesis, after changing the diagonal generator. In particular this settles the isolated-point cases of orders \(5,7,11,17,19\).
2. The original diagonal quotient, with the original generator, is uniruled **if and only if** the generator fixes a curve. Thus simply dropping the hypothesis from the existing valuation argument would be incorrect.
3. A low-age criterion characterizes exactly when the cyclic-curve quotient method can work, allowing replacement of the cyclic subgroup and auxiliary curve.
4. The uniruled quotients used here are in fact rationally connected. This gives a separate upgrade to Chow motives of abelian type and Kimura finite-dimensionality, without assuming that arbitrary Hodge splittings lift to Chow splittings.
5. The Gaussian and Eisenstein cases, and the common-CM-factor mechanism, have much closer predecessors than the manuscript currently acknowledges. The relevant comparisons are recorded in §9 below.

All algebraicity statements below use rational coefficients. The initial proof concerns correspondences acting on cohomology; the Chow-motivic upgrade is separately justified.

## 1. The cyclotomic curve and the precise half twist

Let \(Y\) be a projective complex K3 surface, with a purely non-symplectic automorphism \(g\) of order \(m\ge3\). Normalize
\[
g^*\Omega_Y=\zeta_m\Omega_Y,\qquad \zeta_m=e^{2\pi i/m}.
\]

The transcendental structure \(T=T(Y)\) is simple: a rational Hodge substructure containing the holomorphic line has orthogonal complement of type \((1,1)\), and \(T\) contains no nonzero rational \((1,1)\)-class. In particular the endomorphism field acts faithfully on \(H^{2,0}\). It follows that \(g^*|_T\) has minimal polynomial \(\Phi_m\).

For every \(m\ge3\), not only primes, put
\[
D_m:\quad v^2=u^m-1,\qquad t(u,v)=(\zeta_m u,v)
\]
on the smooth complete model. Then
\[
g(D_m)=\left\lfloor\frac{m-1}{2}\right\rfloor.
\]
The holomorphic characters of \(t^*\) are precisely
\[
1,\ldots,\left\lfloor\frac{m-1}{2}\right\rfloor,
\]
each once, with basis \(u^{j-1}du/v\). Their conjugates give the antiholomorphic characters. Thus every primitive character occurs exactly once in \(H^1(D_m)\).

For \(m=4\) this is the Gaussian elliptic curve with the indicated order-four action, equivalently the elliptic curve in the manuscript.

For composite \(m\) one must distinguish
\[
L_m=\ker\Phi_m(t^*)\subset H^1(D_m)
\]
from the entire \(H^1\): only the former is necessarily a rank-one \(\mathbf Q(\zeta_m)\)-space. Its projector is algebraic, being a rational polynomial in \(t^*\).

Choose an integer \(k\) coprime to \(m\) with \(0<k<m/2\). Set
\[
e_k=\frac1m\sum_{j=0}^{m-1}((g^*)^k\otimes t^*)^j,\qquad
W_k=e_k(T\otimes L_m).
\]
Writing \(T_a\) for the \(\zeta_m^a\)-eigenspace of \(g^*\), one obtains
\[
(W_k)_{\mathbf C}=\bigoplus_{a\in(\mathbf Z/m)^\times}T_a\otimes (L_m)_{-ka}.
\]

Every second factor on the right has dimension one. In particular
\[
\dim_{\mathbf Q}W_k=\dim_{\mathbf Q}T.
\]
The summand containing \(H^{2,0}(Y)\) uses the antiholomorphic character \(-k\), since \(0<k<m/2\). Its conjugate uses the holomorphic character \(k\). Every other contribution from \(T\) is of type \((1,1)\). Consequently \(W_k(1)\) is an effective weight-one Hodge structure.

The original manuscript uses \(k=1\). Changing \(k\) changes the marked CM type of the half twist in general. It does **not** change the underlying auxiliary curve \(D_m\). One must use the same \(k\) when comparing two surfaces by this construction.

This is precisely the positive-half-twist mechanism of [van Geemen, Proposition 2.8](https://arxiv.org/pdf/math/0008076) and [van Geemen–Izadi, Proposition 1.6 and §2.1](https://arxiv.org/pdf/math/0008170). The important extra assertion here will be geometric coniveau for this specific subspace, not its abstract Hodge type.

## 2. The original uniruledness calculation

Let \(Z\) be a smooth projective resolution of
\[
Q=(Y\times D_m)/\langle(g,t)\rangle .
\]

### 2.1. Pullback of pluricanonical forms

Any nonzero section of \(bK_Z\), \(b>0\), pulls back to a nonzero regular section of \(bK_{Y\times D_m}\). Indeed one resolves the dominant generically finite rational map to \(Z\) and uses birational invariance of pluricanonical sections on the smooth source.

Since \(K_Y\) is trivial, the pullback is
\[
\Omega_Y^{\otimes b}\otimes s,\qquad
s\in H^0(D_m,bK_{D_m}).
\]

This argument does not assert that pluricanonical forms on the singular quotient automatically extend to its resolution.

### 2.2. The valuation and its sign

Suppose \(g\) fixes a curve pointwise. At a general point of that curve the tangent action on \(Y\) is \((1,\zeta_m)\), because the determinant is \(\zeta_m\).

At either of the two points \(P_\pm\) over \(u=0\), the tangent action on \(D_m\) is \(\zeta_m\). In local coordinates the diagonal action has weights
\[
(0,1,1)\pmod m.
\]

Write the coordinates as \((x,y,z)\), with \(z\) the curve coordinate and \(y=z=0\) the fixed curve upstairs. On the blowup chart \(y=r,\ z=rw\), one has
\[
dx\wedge dy\wedge dz=r\,dx\wedge dr\wedge dw.
\]
The group acts by \(r\mapsto\zeta_m r\), fixing \(x,w\). Thus at the generic exceptional point the quotient is smooth with \(R=r^m\), and
\[
dx\wedge dR\wedge dw
=m r^{m-1} dx\wedge dr\wedge dw.
\]

If \(c=\operatorname{ord}_{P_\pm}s\), the pullback of the original pluriform has order \(b+c\) along \(r=0\). A regular downstairs pluriform has pullback order at least \((m-1)b\). Therefore
\[
b+c\ge(m-1)b,\qquad c\ge(m-2)b.
\]

The manuscript's sign and constant are correct. The regularity comparison is valid because the quotient of this blowup is smooth at the generic point in question and birational to \(Z\); a common resolution compares the pluriform there.

Now
\[
\deg K_{D_m}=
\begin{cases}
m-3,&m\text{ odd},\\
m-4,&m\text{ even}.
\end{cases}
\]
Even the inequality at one of \(P_\pm\) is impossible for a nonzero \(s\).

It follows that \(\kappa(Z)=-\infty\). The appropriate result is indeed [Miyaoka, *Abundance conjecture for 3-folds: case \(\nu=1\)*, Introduction, p. 203](https://www.numdam.org/article/CM_1988__68_2_203_0.pdf), which states that a complex algebraic threefold has Kodaira dimension \(-\infty\) if and only if it is uniruled.

The proof is valid without a canonical-singularity assumption on \(Q\). In particular the fixed-curve calculation extends unchanged to every \(m\ge3\) with the hyperelliptic curve above.

## 3. Exact extension to isolated fixed points

The following is a useful replacement for the fixed-curve hypothesis.

### 3.1. The low-age criterion

Call a fixed point of \(g^k\) **low** if the tangent eigenvalues are \(\zeta_m^a,\zeta_m^b\) with
\[
0\le a,b<m,\qquad a+b=k.
\]
The other possible sum is \(m+k\). A point on a pointwise fixed curve is automatically low.

**Proposition.** Suppose \(k\) is coprime to \(m\), \(0<k<m/2\), and \(g^k\) has a low fixed point. Then
\[
Z_k\longrightarrow (Y\times D_m)/\langle(g^k,t)\rangle
\]
is uniruled.

**Proof.** At the indicated point and either \(P_\pm\), the weights are \((a,b,1)\). For a pullback pluriform as above, let \(c_\pm=\operatorname{ord}_{P_\pm}s\). The quotient valuation gives
\[
ba+bb+(b+c_\pm)\ge bm
\]
where the repeated letter \(b\) in the weights is better avoided by writing the tangent weights as \(a_1,a_2\). Explicitly, the inequality is
\[
b(a_1+a_2+1)+c_\pm\ge bm.
\]
Consequently
\[
c_\pm\ge(m-k-1)b.
\]

Here is the local justification, also useful below. For a diagonal cyclic quotient the toric lattice is
\[
\mathbf Z^3+\mathbf Z\frac{(a_1,a_2,1)}m.
\]
A pluriform with leading coefficient \(z^c\), written using logarithmic differentials, has exponent vector \((b,b,b+c)\). Its order at a primitive toric ray \(v\) is the pairing of that vector with \(v\), minus \(b\). Testing the indicated fractional vector yields the displayed inequality. If a ray is nonprimitive, its primitive generator gives at least the same necessary inequality. This is also the local calculation in [IX. \(K3\)-twist, §3](../proofs/ix-k3-twist.md).

Adding the two distinct valuations,
\[
\deg(bK_{D_m})\ge 2(m-k-1)b.
\]
But \(k<m/2\) gives \(2(m-k-1)>m-3\), a contradiction. Apply Miyaoka. \(\square\)

The use of **both** points of \(D_m\) over \(u=0\) is important.

If \(k\) is not coprime to \(m\), let \(d=m/\gcd(m,k)\) and write \(k/m=k'/d\) in lowest terms. Apply the same argument to the subgroup generated by \(g^k\), with \(D_d\) and the primitive character \(k'\). The relevant fixed field is then \(\mathbf Q(\zeta_d)\).

### 3.2. Every odd order at least five has a usable generator

**Theorem.** For every purely non-symplectic automorphism of odd order \(m\ge5\), taking
\[
k=\frac{m-1}{2}
\]
gives a low fixed point of \(g^k\). Thus \(Z_k\) is uniruled and the geometric half-twist construction applies without any fixed-curve hypothesis.

**Proof.** The chosen \(k\) is coprime to \(m\). Put
\[
\alpha=k/m,\qquad c=\cos(\pi\alpha)=\sin\frac{\pi}{2m}>0.
\]
Suppose that there is neither a fixed curve nor a low isolated fixed point. Every fixed point is then isolated with tangent fractions \(x,y\in(0,1)\) satisfying \(x+y=1+\alpha\).

Holomorphic Lefschetz for \(\mathcal O_Y\), multiplied by \(e^{\pi i\alpha}\), gives
\[
2c=\sum_{P\in\operatorname{Fix}(g^k)}
\frac{1}{4\sin(\pi x_P)\sin(\pi y_P)}.
\]
Indeed the determinant factor in the denominator is
\[
(1-e^{2\pi i x})(1-e^{2\pi i y})
=-4e^{\pi i(x+y)}\sin(\pi x)\sin(\pi y),
\]
and the high sum \(x+y=1+\alpha\) makes the rotated contribution positive.

Since
\[
\sin(\pi x)\sin(\pi y)\le
\cos^2(\pi\alpha/2)=\frac{1+c}{2},
\]
the number \(N\) of fixed points must satisfy
\[
0<N\le4c(1+c).
\]
For \(m\ge9\) this upper bound is less than one.

For \(m=5,7\) it is less than two. But for an odd prime \(p\), writing \(r\) for the multiplicity of \(\Phi_p\) in degree two, the topological Lefschetz number is
\[
N=24-pr.
\]
Its least positive possibility is four for \(p=5\), and three for \(p=7\).

All cases contradict the assumed absence of low points. \(\square\)

This proof uses only the two Lefschetz formulas, not the classification of automorphisms. Compare the rotated estimate already derived in [IX. \(K3\)-twist, §3](../proofs/ix-k3-twist.md) and the fixed-point formulas of [Artebani–Sarti–Taki, Lemma 2.3 and Theorem 2.4](https://arxiv.org/pdf/0903.3481).

For the prime-order cases the following table gives concrete checks against that classification. The isolated type \(j\) means weights \((j+1,p-j)\) for the normalized generator. The displayed type is one available when there is no fixed curve.

| \(p\) | Isolated type | \(k\) | Weights of \(g^k\) |
|---:|---:|---:|---|
| 5 | 2 | 2 | \((1,1)\) |
| 7 | 2 | 3 | \((2,1)\) |
| 11 | 4 | 5 | \((3,2)\) |
| 17 | 8 | 8 | \((4,4)\) |
| 19 | 4 | 9 | \((7,2)\) |

The order-thirteen case already has a fixed rational curve. See [Artebani–Sarti–Taki, Theorems 5.3, 6.3, 7.3, 8.4 and Tables 2–7](https://arxiv.org/pdf/0903.3481).

For a pair of surfaces with the same normalized order \(p\), this argument uses the **same** \(k=(p-1)/2\) regardless of whether either fixes a curve. Thus the mixed comparison is valid between an isolated-fixed-point member and a curve-fixed member as well.

### 3.3. Further orders

The same estimate works for every \(m\) divisible by four with \(m\ge16\), using
\[
k=m/2-1,\qquad c=\sin(\pi/m).
\]
Here \(\gcd(k,m)=1\), \(k<m/2\), and \(4c(1+c)<1\).

If \(m\equiv2\bmod4\) and \(m\ge34\), one can use \(k=m/2-2\) in exactly the same way.

More simply, for a purely non-symplectic automorphism of any order divisible by an odd prime, one can use its prime-order subgroup. Order three, including its isolated-point case, is supplied by the unconditional Eisenstein transfer in the manuscript.

These arguments cover in particular every purely non-symplectic order \(m\ge3\) except potentially \(4\) and \(8\), allowing the auxiliary curve to be chosen for an appropriate subgroup. The existing Gaussian range still applies to those remaining orders.

## 4. Why the original quotient fails without a fixed curve

The preceding extension requires changing the generator; this is a genuine geometric distinction.

### 4.1. Exact converse for the original diagonal

**Proposition.** For \(m\ge3\), a smooth projective model of
\[
(Y\times D_m)/\langle(g,t)\rangle
\]
is uniruled if and only if \(g\) fixes a curve pointwise.

The forward construction when there is a curve is §2. Suppose now there is no fixed curve.

For \(m\ge4\) consider the following bicanonical form upstairs:
\[
\eta=\Omega_Y^{\otimes2}\otimes
u^{m-4}(du/v)^{\otimes2}.
\]

It is nonzero and regular. Indeed \(du/v\) has zero divisor \((m-3)P_\infty\) when \(m\) is odd, and \((m/2-2)(P_\infty^++P_\infty^-)\) when \(m\) is even. The function \(u\) has a pole of order two at the odd-degree infinity and simple poles at the two even-degree infinities. Thus the curve factor of \(\eta\) vanishes to order \(m-4\) at both \(P_\pm\), to order two at the odd-degree infinity, and to order zero at both even-degree infinities.

The diagonal multiplier is
\[
\zeta_m^2\zeta_m^{m-4}\zeta_m^2=1.
\]

It remains to prove extension, not just invariance. At a point fixed by the \(j\)-th power of the group, write \(x,y\) for the two tangent fractions on \(Y\), and \(z\) for that on the curve. If the upstairs curve factor of a \(b\)-canonical form has order \(d\), the local extension inequalities are
\[
x+y+(1+d/b)z\ge1
\]
for all the nontrivial stabilizer powers. These suffice by toric resolution: all lattice vectors in the half-open unit cube arise from group elements, and adding nonnegative integral coordinates only increases the pairing. A local unit multiplying the monomial does not change its orders.

At \(P_\pm\) we have \(z=j/m\), \(d/b=(m-4)/2\), and \(x+y\ge j/m\). For \(j\ge2\) the left side is at least \(j/2\). For \(j=1\), absence of a fixed curve implies \(x+y=1+1/m\), so the inequality also holds.

At the odd-degree infinity the tangent multiplier of \(t\) is \(\zeta_m^{(m-1)/2}\): use that \(u\) has pole order two there. Therefore
\[
x+y+2z\ge
\frac{j+2[(m-1)j/2]_m}{m}\ge1,
\]
where \([\,]_m\) is the least nonnegative residue. The numerator is a positive multiple of \(m\).

At either even-degree infinity only even powers stabilize the point, and the local curve character is the inverse of the multiplier of the two-form on \(Y\). Thus \(x+y+z\ge1\).

There are no other curve points with nontrivial stabilizer. Consequently \(\eta\) descends and extends to every smooth projective resolution, proving \(P_2(Z)>0\).

For \(m=3\) use instead
\[
(\Omega_Y\otimes du/v)^{\otimes3}.
\]
The three fixed points on \(D_3\) all have tangent character one. The generator is high at each isolated point of \(Y\), and the second power already has tangent-fraction sum at least \(2/3\) on \(Y\), plus \(2/3\) on \(D_3\). Thus the tricanonical form extends.

This proves the converse. \(\square\)

In particular it would be incorrect to argue that the presence of a fixed point, without examining its weights and the diagonal pairing, suffices in the original construction.

### 4.2. The exact obstruction for arbitrary cyclic auxiliary curves

Here is a more general statement describing the reach of this method. It concerns existence of an uniruled **whole diagonal quotient**, not necessity of such a quotient for algebraicity of a subspace.

**Proposition.** The following are equivalent for a purely non-symplectic cyclic action generated by \(g\):

1. Some nonidentity power has a fixed point whose two tangent fractions have sum less than \(1/2\).
2. For some cyclic subgroup, there exists a smooth connected projective curve of positive genus, with a faithful action of that subgroup, such that a smooth model of the diagonal product quotient is uniruled.

The implication \(1\Rightarrow2\) follows from §3.1 by reducing the fraction \(k/m\) and using \(D_d\).

For the converse, suppose every nonidentity power has tangent-fraction sum at least \(1/2\) at all its fixed points. This property is inherited by all cyclic subgroups. Normalize one such subgroup to order \(d\) and two-form multiplier \(\zeta_d\). Let its auxiliary curve be \(C\), with quotient \(B\).

If \(g(B)>0\), a covering family of rational curves on the threefold would have to be vertical over \(B\), impossible on a general K3 fibre. Thus suppose \(B=\mathbf P^1\).

At the branch values \(b_i\), write \(g^{k_i}\) for the local inertia generator chosen with positive tangent rotation \(1/e_i\) on \(C\), where \(e_i\) is the ramification order. Put
\[
\alpha_i=k_i/d,\qquad 0<\alpha_i<1.
\]
The integers \(e_i\alpha_i\) are positive, and \(\sum_i\alpha_i\) is an integer by the product-one relation for the cyclic cover. There are \(r\ge3\) branch values because \(C\) has positive genus.

Choose \(b>0\) sufficiently divisible. Consider a rational \(b\)-canonical differential on \(B\) allowed poles of orders \(b\beta_i\), with either
\[
\beta_i=\alpha_i\ \text{for all }i,
\qquad\text{or}\qquad
\beta_i=1-\alpha_i\ \text{for all }i .
\]
One of these choices has \(\sum_i\beta_i\ge2\), since \(\sum_i\alpha_i\) is integral and \(r\ge3\). Therefore a nonzero differential with those pole bounds exists on \(\mathbf P^1\).

Its pullback to \(C\) has order at least \(b(e_i(1-\beta_i)-1)\) over \(b_i\), which is nonnegative. Tensor with \(\Omega_Y^{\otimes b}\). The result is invariant.

To verify extension, at any fixed point of the \(j\)-th inertia power, let \(x,y\) be the tangent fractions on \(Y\). Necessarily \(x+y\ge\{j\alpha_i\}\). The required inequality is
\[
x+y+j(1-\beta_i)\ge1.
\]
For \(\beta_i=\alpha_i\) this follows from
\[
\{j\alpha_i\}+j(1-\alpha_i)=j-\lfloor j\alpha_i\rfloor\ge1.
\]
For \(\beta_i=1-\alpha_i\), if \(x+y<1\), then
\[
x+y=\{j\alpha_i\}\ge\tfrac12,\qquad j\alpha_i\ge\tfrac12.
\]
If \(x+y\ge1\) it is immediate.

Thus the nonzero pluriform extends, ruling out uniruledness. This proves the proposition.

For order three with isolated fixed points, the generator has tangent weights \((2,2)\); its inverse has weights \((1,1)\), of sum \(2/3\). For order four with isolated fixed points, the generator has weights \((2,3)\), its inverse \((2,1)\), and the involution has low sum exactly \(1/2\) along any fixed curve. Neither case admits a cyclic-curve uniruled quotient of the above kind.

The Eisenstein transfer is therefore doing real work in the isolated order-three case.

## 5. Algebraic coniveau and splitting: verification of §1

Write \(X=Y\times D_m\), \(Q=X/G\), \(r:Z\to Q\), with \(Z\) uniruled by one of the preceding arguments.

### 5.1. Quotient transfer

For the finite quotient \(\pi:X\to Q\), rational cohomology satisfies
\[
\pi^*:H^3(Q,\mathbf Q)\xrightarrow{\sim}H^3(X,\mathbf Q)^G.
\]
This follows by proper base change for finite pushforward and the exactness of taking invariants over \(\mathbf Q\).

Take a common resolution
\[
p:R\to X,\qquad q:R\to Z,
\qquad \pi p=rq,
\]
where \(p\) is birational. For \(v=\pi^*w\),
\[
p^*v=q^*r^*w,\qquad p_*q^*r^*w=v.
\]

Thus the algebraic correspondence \(p_*q^*:H^3(Z)\to H^3(X)\) supplies every invariant class. There is no assertion that exceptional cohomology vanishes.

### 5.2. Uniruled threefolds supply curve cohomology

A smooth projective uniruled threefold is dominated generically finitely by a rational map \(B\times\mathbf P^1\dashrightarrow Z\), with \(B\) a smooth projective surface: cut a dominating family of parametrized rational curves down to the appropriate dimension and resolve a projective compactification of its parameter space.

Resolve indeterminacies by blowups along smooth centers. In degree three the blowup formula adds only copies of \(H^1\) of smooth curves with twist \((-1)\). The initial degree three is
\[
H^3(B)\oplus H^1(B)(-1).
\]
For a smooth ample curve \(F\subset B\), the restriction \(H^1(B)\to H^1(F)\) is injective and has an algebraic retraction, via the corresponding morphism of Picard varieties and an isogeny complement. Its transpose gives the required Gysin surjection onto \(H^3(B)\).

Pushforward following pullback along the resolved dominance multiplies by its generic degree. Hence there is an algebraic surjection from a finite sum of \(H^1(C_i)(-1)\)'s onto \(H^3(Z)\).

Combining with quotient transfer and the algebraic orthogonal projector onto \(W_k\) yields
\[
f:U=\bigoplus_i H^1(C_i)(-1)\twoheadrightarrow W_k.
\]
The projector is algebraic because the degree-one curve projector, the K3 transcendental projector, and the averaging projector are algebraic and commute on the relevant cohomology. The pairing on \(W_k\) is nondegenerate: the averaging projector for isometries is self-adjoint, as are the other projectors.

### 5.3. Why semisimplicity really yields an algebraic section here

The manuscript's generalized-inverse argument is valid. Here are the missing identities explicitly.

Let \(f^t:W_k\to U\) be the transpose for the indicated nondegenerate pairings. It is algebraic and injective, since \(f\) is surjective. Write \(A=f^tf\). Then
\[
\ker A=\ker f,\qquad \operatorname{im}A=\operatorname{im}f^t.
\]
Semisimplicity in polarizable rational Hodge structures gives a generalized inverse \(b:U\to U\) satisfying
\[
AbA=A.
\]
For example, choose complements of the kernel and image and invert on the resulting isomorphic summands.

Here, and only here, we use that **every** Hodge endomorphism of \(U\) is algebraic, by Lefschetz \((1,1)\) on the curve products after canceling the Tate twists. This makes \(b\) algebraic.

Set \(s=bf^t\). Then
\[
f^t(fs-1)=Abf^t-f^t=0,
\]
because \(\operatorname{im}f^t=\operatorname{im}A\). Injectivity of \(f^t\) gives \(fs=1_{W_k}\).

Consequently \(W_k(1)\) is an algebraically split summand of curve \(H^1\). An abelian variety realizing it up to isogeny can be obtained as the image of the corresponding weight-one idempotent on the product of Jacobians.

No standard conjecture, algebraicity of an arbitrary Hodge retraction from a K3 tensor, or full Kuga–Satake correspondence is needed.

## 6. Partial trace and the mixed Hodge maps: verification of §4

### 6.1. Compatibility

For any nonzero rational Hodge morphism \(\phi:T\to T'\), simplicity makes \(\phi\) invertible. If the cyclotomic actions are labelled by the same eigenvalue on the respective holomorphic lines, then
\[
\phi g^*=g'^*\phi.
\]

One proof is to identify the two endomorphism fields by \(\phi\) and use their faithful action on the holomorphic line. Alternatively, the difference of the two sides above is a Hodge map vanishing on types \((2,0),(0,2)\), and its image is pure \((1,1)\) inside \(T'\), hence zero.

If only one action is initially specified, conjugation by \(\phi\) gives the other action as a Hodge action. Its algebraicity is obtained from the independent donor argument, not presumed as a consequence of this conjugation.

### 6.2. Algebraicity before taking the trace

Choose the same \(m,k,D_m\) for the two inputs. Let
\[
f:U\to W_k,\quad s:W_k\to U,\qquad
f':U'\to W_k',\quad s':W_k'\to U'
\]
be the algebraic splittings. Then
\[
B=s'(\phi\otimes1)|_{W_k}f:U\to U'
\]
is a rational Hodge map between sums of curve \(H^1\)'s with a common twist, so it is algebraic by \((1,1)\).

Composing back shows that the map
\[
A=(\phi\otimes1)e_k:T\otimes L_m\to T'\otimes L_m
\]
is algebraic. Explicitly it is \(f'Bs e_k\), with the inclusion of the target summand understood.

There is no circularity here. In particular one does not tensor an unknown algebraic cycle representing \(\phi\) with a diagonal and then assume the result is algebraic.

### 6.3. The ordinary trace is exactly \(\phi\)

On \(T_a\otimes (L_m)_j\), \(e_k\) acts by \(1\) if \(j=-ka\) and by \(0\) otherwise. For every primitive \(a\) exactly one one-dimensional eigenspace survives. Therefore
\[
\operatorname{Tr}_{L_m}(e_k)=1_T,\qquad
\operatorname{Tr}_{L_m}((\phi\otimes1)e_k)=\phi.
\]

The trace does not introduce a factor of \([K:\mathbf Q]\), \(m\), or the genus of the auxiliary curve.

The sign deserves an explicit formula. Let \(B_L(x,y)=\int_{D_m}x\wedge y\), and identify \(L_m(1)\) with \(L_m^\vee\) by \(w\mapsto B_L(w,-)\). With a basis \(v_i\) and left-dual elements \(v_i^\#\) satisfying \(B_L(v_i^\#,v_j)=\delta_{ij}\), take
\[
\operatorname{coev}(1)=\sum_i v_i\otimes v_i^\#,\qquad
\operatorname{ev}_{\rm ord}(x\otimes w)=B_L(w,x).
\]
The first tensor is the relevant component of the curve diagonal, and the second is **minus** the cup contraction in the displayed order. These are algebraic correspondences. The composite
\[
(1\otimes\operatorname{ev}_{\rm ord})(A\otimes1)
(1\otimes\operatorname{coev})
\]
is the ordinary partial trace.

Equivalently, in the category of Chow motives with its usual symmetry, the trace of an endomorphism of \(h^1(D_m)\) realizes the negative of its ordinary Betti trace. One inserts a minus sign to pass to the ordinary trace. The manuscript's sign qualification is correct.

### 6.4. Explicit split inclusion

The two adjunction maps are
\[
\begin{aligned}
\iota&=(s e_k\otimes1)(1\otimes\operatorname{coev}):
T\longrightarrow U\otimes L_m^\vee,\\
\rho&=(1\otimes\operatorname{ev}_{\rm ord})(f\otimes1):
U\otimes L_m^\vee\longrightarrow T.
\end{aligned}
\]
Since \(fs=1\) on \(W_k\),
\[
\rho\iota=\operatorname{Tr}_{L_m}(e_k)=1_T.
\]
Using \(U=\bigoplus H^1(C_i)(-1)\) and \(L_m^\vee=L_m(1)\) gives
\[
T\ \longrightarrow\ \bigoplus_i H^1(C_i)\otimes L_m
\ \subset\ H^1(C_S)\otimes H^1(D_m)
\]
with an algebraic retraction.

The assertion concerns the cross-product summand on \(C_S\times D_m\), not a complement to all products of one-forms.

### 6.5. Consequences and an easy cross-row extension

Once the transcendental Hodge morphisms have been algebraized, the remaining Künneth contributions to the rational Hodge conjecture on the K3 product are algebraic by points and divisors.

If \(T\simeq T'\), transport all transcendental factors in mixed powers to one chosen surface using the proved algebraic isomorphism and inverse. The known CM-endomorphism-field theorem for self-powers then gives the claimed result; see [Varesco, Theorem 2.2 and Corollary 2.3](https://arxiv.org/pdf/2203.09778). This reasoning also treats any finite collection of inputs with mutually isomorphic transcendental Hodge structures and the requisite pairwise transfers.

The table can in fact allow **different rows** for the two K3s. If either is in its unconditional range, its theorem already permits an arbitrary partner. The remaining restricted ranks are
\[
16\ (m=4),\quad20\ (m=5),\quad18\ (m=7),\quad20\ (m=11).
\]
Different rational transcendental ranks preclude nonzero mixed Hodge maps. The sole equal-rank cross-row possibility \(m=5,11\) would require an endomorphism field containing \(\mathbf Q(\zeta_{55})\) of degree \(40\), impossible in dimension \(20\).

Similarly, the direct odd-prime result allows any two K3s admitting non-symplectic automorphisms of odd prime orders, not necessarily the same prime. An order-three input uses the unconditional Eisenstein result. For distinct odd primes \(p,q\ge5\), a nonzero Hodge map would force
\[
\mathbf Q(\zeta_{pq})\subseteq\operatorname{End}_{\rm HS}(T),
\qquad (p-1)(q-1)\ge24,
\]
which is impossible.

None of these deductions gives arbitrary joint powers of nonisomorphic transcendental structures merely from the pair theorem.

## 7. What the isolated-point cases give for the original marked half twist

The changed-generator construction in §3 is sufficient for the stated split inclusion and mixed theorem. There is a second useful observation for the original \(k=1\) half twist in the odd-prime table.

**Lemma.** Two full nontrivial cyclotomic degree-two parts of K3 surfaces with purely non-symplectic automorphisms of the same odd prime order \(p\), the same \(K\)-rank, and the same labelling have equal rational Hermitian determinant class.

**Proof.** Write \(K=\mathbf Q(\zeta_p)\), \(F=K^+\). At every rational prime \(\ell\ne p\), the primitive projector
\[
1-\frac1p\sum_{j=0}^{p-1}(g^*)^j
\]
is an integral orthogonal projector over \(\mathbf Z_\ell\). Its image is a unimodular summand of the K3 lattice. Since \(K/\mathbf Q\) is unramified away from \(p\), the trace pairing at such a place identifies the inverse different with the integral local ring. The corresponding Hermitian lattice is therefore unimodular in local integral bases.

At a nonsplit place of \(F\) away from \(p\), the determinant ratio is a norm because it is a unit modulo a change-of-basis norm and the extension is unramified. At split places norm surjectivity is automatic. At every real place the ratio is positive by the common signature. Exactly one finite place of \(F\) lies above \(p\); Hilbert reciprocity forces the remaining norm symbol to be trivial there as well. The local-global norm theorem for this quadratic extension, equivalently Hasse–Minkowski for its binary norm equation, gives global equality of determinant classes. \(\square\)

For \(p=5,7,11\), any actual transcendental structure at the maximum table rank is the **full** primitive part: the rational rank bound in §3 leaves no room for further primitive algebraic lines. Hence its Hermitian determinant agrees with that of the fixed-curve donor. At lower ranks the spare-line argument already applies.

It follows that all actual automorphism cases \(p=5,7,11\), including the isolated fixed loci, are also covered for the original \(k=1\) half twist **by transfer**, independently of §3.2. For \(p=3\) the manuscript has the stronger unconditional result.

This determinant lemma must not be applied to a proper transcendental summand of a larger primitive lattice without accounting for the removed algebraic Hermitian lines.

### 7.1. The Gaussian obstruction is real

If a purely non-symplectic order-four automorphism fixes only isolated points, the original quotient has a nonzero bicanonical form by §4.1, and the cyclic-curve obstruction in §4.2 applies to the whole group.

Moreover, a fixed-curve order-four donor cannot have Gaussian rank greater than eight. To see this, let \(r,\ell\) be the dimensions of the \(+1,-1\) eigenspaces of the order-four action on \(H^2\), and \(R=r+\ell\) the invariant rank of its square. Gaussian rank at least nine means \(R\le4\). By the involution classification the square fixes one curve of genus at least seven and at most two rational curves. Set
\[
\alpha=\sum_{C\subset\operatorname{Fix}(g)}(1-g(C)).
\]
The order-four Lefschetz relations give
\[
n_{\rm isolated}=4+2\alpha,\qquad r-\ell=2+4\alpha.
\]
If the high-genus curve is fixed pointwise, then \(\alpha\le-4\), contradicting nonnegativity of the first expression. If only rational curves are fixed pointwise, then \(\alpha\ge1\), contradicting \(r-\ell\le4\).

These are the formulas of [Artebani–Sarti, Theorem 1.1 and Proposition 1](https://arxiv.org/pdf/1102.4436).

The obstruction is not a vacuous exceptional rank. Their Examples 6.3–6.4 give Gaussian rank-ten primitive spaces with four isolated points. Example 6.4 is the smooth double cover of \(\mathbf P^1\times\mathbf P^1\) branched along an anti-invariant \((4,4)\)-curve for simultaneous sign change on the two affine coordinates. The lift multiplies the covering coordinate by \(\pm i\).

In fact this example also shows why the rank-eight determinant condition cannot simply be declared automatic for actual order-four automorphisms. The anti-invariant \((4,4)\)-system has vector-space dimension \(12\), and the centralizer has dimension two. The resulting marked periods contain a nine-ball open: the pullback of \(\mathcal O(1,1)\) recovers the double-quadric map by its complete linear system and the same countability/local-Torelli argument as in IX.30 applies. The square is the deck involution, with invariant rank two.

The Gaussian Hermitian space
\[
h=\langle1,-3,-1,-1,-1,-1,-1,-1\rangle
\]
embeds rationally into that ten-dimensional donor by the spare-line argument. A general positive line in its active eigenspace gives exact transcendental Gaussian rank eight, and rational unitary density puts such a period in the double-quadric open. Its determinant is \(-3\), with \(3\) not a Gaussian norm. The order-four fixed-curve donor of IX.30 has \(-\det h_0\) a Gaussian norm, since its full primitive rank-eight lattice is unimodular away from two and the determinant has negative sign.

Thus there are actual purely non-symplectic order-four inputs of rank eight missing the fixed-curve donor's rational determinant class. This does not disprove their half-twist algebraicity. It proves that the stated fixed-curve transfer cannot cover them merely by forgetting the determinant condition.

## 8. A stronger geometric consequence: rational connectedness and Chow motives

There is a useful strengthening of the uniruled quotient argument. It is separate from the proof of the manuscript's cohomological theorem.

### 8.1. Rational connectedness of the successful diagonal quotients

**Proposition.** Let \(Y\) be a K3, \(D\) a smooth projective curve, and \(G\) a cyclic group acting diagonally, faithfully on \(D\), with \(D/G\simeq\mathbf P^1\). Suppose its two-form character on \(Y\) has order greater than two. If a smooth resolution \(Z\) of \((Y\times D)/G\) is uniruled, then it is rationally connected.

**Proof.** Pullback to the product gives
\[
H^{1,0}(Z)\subseteq H^{1,0}(Y\times D)^G
=H^{1,0}(D)^G=0.
\]

Let \(Z\dashrightarrow B\) be the maximal rationally connected fibration, with smooth projective base model. Since \(Z\) is uniruled, \(\dim B\le2\); by [Graber–Harris–Starr, Corollary 1.4](https://arxiv.org/pdf/math/0109220) the base is not uniruled. A curve base is impossible since its genus would be positive but \(H^{1,0}(Z)=0\).

Suppose \(\dim B=2\). Consider the dominant invariant rational map
\[
H:Y\times D\dashrightarrow B.
\]
On a general slice \(Y\times\{d\}\) its image cannot have dimension zero, since otherwise the total image would have dimension at most one. If the image has dimension one, its normalization is rational: a rational map from a K3 onto a positive-genus curve would pull back a nonzero holomorphic one-form. These rational image curves cover \(B\), contradicting non-uniruledness. Therefore a general slice dominates \(B\) generically finitely.

We have \(q(B)=0\). By [Castelnuovo's rationality criterion](https://public.websites.umich.edu/~mmustata/lecture5_rationality.pdf), a non-uniruled such surface has a nonzero section \(\omega\) of \(2K_B\).

Pull back \(\omega\) as a symmetric square of two-forms on the product. The pullback is regular: pullback on the domain of the rational map extends over codimension two on the smooth source. Project to the relative two-form component for \(Y\times D\to D\). This produces a nonzero section of
\[
\operatorname{pr}_Y^* K_Y^{\otimes2},
\]
nonzero because the general slices dominate \(B\). It must be a constant multiple of \(\Omega_Y^{\otimes2}\). But it is \(G\)-invariant, whereas this tensor has nontrivial character by hypothesis. Contradiction.

The MRC base is therefore a point. \(\square\)

All the successful \(Z_k\) above satisfy these hypotheses. This argument also gives rational connectedness of the Gaussian quotient without a separate weighted-model analysis.

### 8.2. The graph identity in rational Chow correspondences

Let \(X=Y\times D_m\), and let \(\Gamma\subset X\times Z_k\) be the closure of the quotient graph over the free locus. Then
\[
{}^t\Gamma\circ\Gamma=\sum_{\gamma\in G}\Gamma_\gamma
\quad\text{in }\mathrm{CH}^3(X\times X)_{\mathbf Q}.
\]

Indeed the refined intersection defining the composition pushes forward from a cycle supported on \(X\times_Q X\). This fibre product is finite over \(X\) and its maximal-dimensional components are precisely the group graphs. Their generic multiplicities are one by restriction to the finite étale free locus. There is no possible further three-dimensional component over the boundary.

In particular, the invariant Chow summand split by the group average is a direct summand of \(h(Z_k)\).

By rational connectedness, the degree-zero Chow group of zero-cycles on \(Z_k\) vanishes over a universal algebraically closed domain. Thus the group \(A^3(Z_k)\) of algebraically trivial zero-cycles is rationally representable. [Gorchinskiy–Guletskii, Theorem 8 and Corollary 9](https://arxiv.org/pdf/0806.0173) imply that \(h(Z_k)\) is of abelian type and Kimura finite-dimensional, with its middle summand of the form \(h^1(J)(-1)\).

This step requires more than uniruledness alone, which was why rational connectedness was proved separately.

### 8.3. Partial trace at the Chow level

For this argument use the *whole* \(P=h^1(D_m)\), with equivariant degree-one projector, and let \(M=h(Y)\). Put
\[
E=\frac1m\sum_{j=0}^{m-1}(g^{kj})^*\otimes(t^j)^*
\]
on \(M\otimes P\). The image of \(E\) is a direct summand of the invariant Chow motive just obtained.

The categorical trace of \((t^j)^*|_P\) is the negative of its ordinary degree-one trace. The trace is a scalar in \(\operatorname{End}(\mathbf1)=\mathbf Q\), so its Betti computation determines it exactly. For \(m\) odd the degree-one characters are all the nontrivial characters; for \(m\) even they are all except the trivial and quadratic characters. Consequently the categorical partial trace is
\[
\operatorname{tr}_P(E)=
\begin{cases}
-(1-e_{\langle g\rangle}),&m\text{ odd},\\
-(1-e_{\langle g^2\rangle}),&m\text{ even},
\end{cases}
\]
where \(e_H=|H|^{-1}\sum_{h\in H}h^*\) denotes subgroup averaging. Here \(k\) is coprime to \(m\). In the even case the subgroup is generated by \(g^2\), because its fixed characters are the trivial and quadratic characters.

By coevaluation and minus evaluation, the complementary summand \(1-e_H\) of \(h(Y)\) is therefore a direct summand of \(\operatorname{im}(E)\otimes P^\vee\). This is an exact identity of Chow correspondences, not merely a Betti equality: the group operator expression and the scalar traces are exact.

It remains to treat \(e_Hh(Y)\). A smooth projective resolution of \(Y/H\) has irregularity zero. If the order of the two-form multiplier of \(H\) exceeds two, its second plurigenus vanishes by pullback, and the surface is rational by Castelnuovo. The possible order-two exception here is \(m=4\). Its involution \(g^2\) has a fixed curve, because \(g\) has a fixed point by holomorphic Lefschetz and a non-symplectic involution is locally a reflection at every fixed point. Ramification along this curve excludes a nonzero bicanonical form on a resolution. This quotient surface is rational as well.

The same Chow graph argument makes \(e_Hh(Y)\) a summand of the motive of that rational resolution. It is therefore Tate.

We have proved:

**Chow-motivic strengthening.** Every K3 \(Y\) to which the successful low-age diagonal construction applies has rational Chow motive of abelian type and is Kimura finite-dimensional.

By [Huybrechts, *Motives of isogenous K3 surfaces*, Theorem 0.2](https://arxiv.org/pdf/1705.04063), this conclusion transports through the rational Hodge isometries used in IX.30 §2. It thus also applies throughout the manuscript's table.

Finally, the cohomological inclusion and retraction onto the curve tensor from §6 can be made into an actual split inclusion of rational Chow motives after projection to \(t_2(S)\). Their composite on the source differs from the identity by a homologically trivial endomorphism of a finite-dimensional motive. Kimura nilpotence makes the composite invertible by a finite geometric series. Correct the retraction by this inverse. See [Kahn–Murre–Pedrini, §14.6](https://webusers.imj-prg.fr/~bruno.kahn/preprints/kmp.pdf) for the nilpotence statement and the transcendental surface projector.

The proof does not require a general assertion that Hodge splittings are algebraic, or that cohomological identities on arbitrary motives lift unchanged to rational equivalence.

### 8.4. Optional removal of a symplectic kernel

If a finite-order automorphism \(a\) has two-form multiplier of order \(m\) strictly less than its own order, the subgroup \(H=\langle a^m\rangle\) acts symplectically. The minimal resolution \(Y'\) of \(Y/H\) is a K3, with induced purely non-symplectic automorphism of order \(m\); see [Frantzen, Theorem 1.4](https://webdoc.sub.gwdg.de/ebook/dissts/Bochum/Frantzen2008.pdf).

The quotient and resolution graphs identify \(T(Y)\) and \(T(Y')\) algebraically, with a degree normalization in one direction. Indeed \(H\) is trivial on \(T(Y)\) by fidelity on the holomorphic line, and the exceptional contributions of the surface resolutions are algebraic. Thus the cohomological results extend to these actions wherever the pure quotient is covered.

For the motive refinement, [Huybrechts, Theorem 0.1](https://arxiv.org/pdf/1205.3433) states that a finite-order symplectic automorphism acts trivially on \(\mathrm{CH}_0\) of a complex projective K3. The complementary summand \((1-e_H)t_2(Y)\) has vanishing Chow groups over a universal domain: for the transcendental surface motive only degree-zero zero-cycles contribute, and the same theorem applies after choosing a field of definition and embedding the algebraically closed extension into a complex universal domain of the requisite transcendence degree. The vanishing criterion [Gorchinskiy–Guletskii, Lemma 1](https://arxiv.org/pdf/0806.0173) makes this summand zero. The invariant part retracts from the resolution motive by the graph identity. This yields the same abelian-type consequence.

## 9. Primary literature and necessary attribution

The manuscript should distinguish the following results explicitly.

### 9.1. Classical half twists

- [B. van Geemen, *Half twists of Hodge structures of CM-type*, Proposition 2.8](https://arxiv.org/pdf/math/0008076): abstract negative and positive half twists as matching or conjugate-matching tensors with a rank-one CM structure.
- [B. van Geemen–E. Izadi, *Half twists and the cohomology of hypersurfaces*, Proposition 1.6, Theorem 3.4 and §§4–5](https://arxiv.org/pdf/math/0008170): cyclotomic eigencharacter construction, geometric realizations, including cyclic quartic surfaces. Their displayed half-twist factorization should not be identified without additional proof with the specified operator on the entire even Clifford module.

### 9.2. Prime-order product-quotient predecessors

[Garbagnati–Penegini, *K3 surfaces with a non-symplectic automorphism and product-quotient surfaces with cyclic groups*, published version, Rev. Mat. Iberoam. 31 (2015), 1277–1310](https://ems.press/content/serial-article-files/38571) is directly relevant.

Its Theorem 1.1 already uses the same rigid hyperelliptic curve \(D_p\), up to an elementary sign change in the equation. The published theorem assumes trivial action on the Picard group and the fixed-curve count:

- at least two curves for \(p=3\);
- at least one for \(p=5,7,11,13\);
- zero for \(p=17,19\).

Their Theorems 5.1 and 6.1 formulate generic family converses, and Proposition 8.1 and Remark 8.3 identify the corresponding half twists.

The published qualifications matter: the [earlier arXiv version](https://arxiv.org/pdf/1303.1653) has broader wording in Theorem 1.1. The present manuscript should cite the published version and not derive a universal statement about all Picard jumps from the early wording.

The uniruled threefold argument is different: it constructs correspondences on every input satisfying the valuation condition, without asserting the existence of a dominant map from the product of two curves onto that K3.

### 9.3. Existing fixed-factor and Gaussian/Eisenstein arguments

Two particularly close public manuscripts must be acknowledged.

1. [rStation 14 v2, *Hodge correspondences through fixed CM curve factors*, Lemma 10, Theorem 11 and Corollary 14](https://rstation.ai/problems/hodge_conjecture/papers/14/v2). Its general theorem already proves algebraicity of compatible maps between surface blocks having algebraic injections and surjections through a common rank-one CM curve factor. The proof uses the weight-one coefficient maps and Lefschetz \((1,1)\); Corollary 14 applies it to compatible prime-order product-quotient K3s. The partial-trace argument of IX.30 is a direct alternative proof for the specific split half-twist setting, not a previously absent common-factor principle.

2. [rStation 164, *Algebraic half twists and mixed Hodge classes for Gaussian and Eisenstein K3 surfaces*, §§1–5, 9 and 11.1](https://rstation.ai/problems/hodge_conjecture/papers/164). This gives the same Gaussian double-plane model, the same Gaussian rank range and norm condition, the same rational-unitary transfer, and the unrestricted Eisenstein donor argument, including the rank-twenty determinant argument. It gives Chow-motivic results for those rows. Its §11.1 explicitly observes that arbitrary \(K\)-linear Hodge maps between Eisenstein transcendental structures are algebraic via the two positive halves, without equality of their cup forms.

These are public manuscript comparisons, not dependencies needed to validate the arguments above. The overlap is nevertheless too substantial to describe the Gaussian/Eisenstein transfer and fixed-factor principle solely as consequences of classical half-twist literature.

### 9.4. The distinction from full Kuga–Satake and general K3 HC

[Bolognesi–Laterveer, *A 9-dimensional family of K3 surfaces with finite dimensional motive*, Theorem 4.4 and §6](https://arxiv.org/pdf/2310.11981v2) treats order-three families with a curve in the fixed locus. Remark 6.7 discusses the separate three-isolated-points component. Their stated Kuga–Satake conclusions should be reported as such, not silently used here to identify a prescribed full Clifford operator. The distinction is articulated in [rStation 36 v3, §7.1](https://rstation.ai/problems/hodge_conjecture/papers/36/v3), and the six-point versus twelve-point distinction in [rStation 60, §§1 and 7](https://rstation.ai/problems/hodge_conjecture/papers/60).

The self-power result for K3s with CM endomorphism field is established in [Varesco, Corollary 2.3](https://arxiv.org/pdf/2203.09778), following Ramón Marí and the algebraicity of rational Hodge isometries. [Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852) supplies exactly the full rational Hodge isometry required for donor transfer.

No general mixed-product theorem is being invoked. In particular the [October 2026 withdrawal notice](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-products-of-K3-surfaces-October-4-2026/README.md) rules out treating that manuscript as an established input.

## 10. Recommended strengthened statement

The following formulation is supported by the preceding proofs and the existing donor argument.

> For every K3 in the rational transfer ranges of IX.30, its transcendental Hodge structure is an algebraically split summand of \(H^1(C_S)\otimes H^1(D_m)\). Every rational Hodge morphism between the transcendental structures of two such inputs is algebraic, even when the inputs come from different rows.
>
> The direct geometric assertion applies more generally to every purely non-symplectic automorphism of odd order \(m\ge5\), with no fixed-curve hypothesis: in the diagonal quotient use \((g^{(m-1)/2},t)\), where \(g\) is normalized to act on \(H^{2,0}\) by \(\zeta_m\). For order three use the unrestricted Eisenstein transfer. In particular the Hodge conjecture holds for the product of any two K3s admitting non-symplectic automorphisms of odd prime orders, including isolated fixed loci.
>
> Whenever the transcendental structures of the two covered surfaces are Hodge isomorphic, all joint powers of the two surfaces satisfy the rational Hodge conjecture.
>
> The same geometric and transfer constructions give rational Chow motives of abelian type, by the additional rational-connectedness, quotient-graph and categorical-trace arguments. These motivic conclusions do not assert algebraicity of the specified full Kuga–Satake correspondence.

The order-four fixed-curve condition must not be removed from the direct quotient theorem without a different construction. The remaining Gaussian rank and determinant restrictions are not refuted by the positive odd-order results.

## 11. Boundary with the intended real-cubic problem

All these constructions exploit a nonreal cyclotomic Hodge action. Such an action is impossible on a rational transcendental space of dimension \(21\): its dimension would be divisible by the even number \(\varphi(m)\) for \(m\ge3\).

The cubic-domain applications can therefore give genuine algebraic mixed linear inputs, and actual algebraic return maps on the full marked space after correcting its Tate summands, only at the indicated extra-divisor periods. The argument supplies no cycle on the rank-\(21\), Picard-one, totally-real-cubic K3 square and no deformation principle carrying these cycles to that point.

**Overall correctness: correct.** The existing geometric and partial-trace proofs pass. The strongest useful additions are the changed-generator theorem for isolated odd-order fixed loci, the exact obstruction for the original quotient, and the independent rational-connectedness/Chow-motive strengthening. The attribution to Garbagnati–Penegini and rStation papers 14 and 164 should be explicit.
