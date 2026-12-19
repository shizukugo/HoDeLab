# M123–M124 · Independent degenerate-ray and coniveau arguments

**M123 passes, including $(1,3)$ and $(3,1)$.** The restriction to $S$ is primitive by Gysin orthogonality. The limiting index argument gives $W=\operatorname{rad}(B_1|_R)=R\cap\ker B_1$, not nondegeneracy of $B_1|_R$. The three-scale rescaling and $O(t^{-2})$ inverse bound are correct. On $H^{2,0}$ use positive Hermitian forms. The derivative and effective-divisor inequalities hold by continuity from rational ample polarizations.

**The one-variable argument proves all degrees.** For smooth projective $X^n$, nef and big $D$, and $q<n$, put $k=n-q$. Then
$$
\ker(D^k:H^q\to H^{2n-q})\subseteq N^1H^q.
$$
Use the same orthogonal representative $x_t$ for the signed form with $L_t^k$. Restriction to each prime divisor is primitive for $L_t$ by the adjoint IH Gysin test. Thus $f\ge(\epsilon+t)f'/k\ge0$.

The positive Lefschetz metric gives $f(t)\le k!\|\alpha\|_{L_t}^2$, since $x_t$ is also its orthogonal representative. Use the weight-$n$ nilpotent orbit
$$
e^{zL_D}e^{iL_H}F_\infty,\qquad
F_\infty^p=\bigoplus_{n-b\ge p}H^{a,b}(X).
$$
At $z=iy$ its Hodge metric is the Lefschetz metric for $H+yD$, by the standard symmetric-power decomposition of each primitive string. Since $\ker L_D^k\subset W_{k-1}(L_D)$ with zero-centered weights, [Sabbah–Schnell §15](https://arxiv.org/pdf/2206.08166#page=6) gives squared norm $O(y^{k-1})$. Homogeneity gives
$$
\|\alpha\|_{D+tH}^2=t^k\|\alpha\|_{H+D/t}^2=O(t).
$$
Therefore $f\to0$, contradicting monotonicity of $f/(\epsilon+t)^k$ unless $f=0$.

**Further strengthening:** the same argument handles products of distinct nef-big divisors by repeated [Cattani descent, Theorem 3.2](https://arxiv.org/pdf/0707.1352#page=8) on the image of preceding factors, simultaneously on $X$ and the intersection cohomology of each prime divisor. At each step it suffices to treat the single-operator kernel on the descended module and pull back modulo the preceding kernel.

I could not save the separate local artifact under the read-only reviewer restrictions.

## Scope of the last suggestion

The final mixed-product sentence is a proposed generalization, not a dependency or part of M124. One must descend the supported subspace and the singular restrictions along with the pairing and show that lifts of its image have the required supports. No such general assertion is inferred from the one-class proof.

## Explicit metric comparison for the one-variable orbit

# The middle Kähler norm on the kernel of a nef operator

**Verdict.** Yes. Let S be smooth compact Kähler of dimension q, H a Kähler class, D a real nef (1,1) class, and v in the complex total cohomology with Dv=0. For the usual Kähler Hodge metric, `||v||_{H+yD}` is nonincreasing for y≥0 (different cohomological degrees are orthogonal). In particular for v of degree q and every t>0,
\[
 \|P_{D+tH}v\|_{D+tH}\le \|v\|_{D+tH}\le \|v\|_H .                       \tag{1}
\]
Here P is the middle Lefschetz primitive projector. No semiampleness, rationality, bigness, or monodromy lattice is needed for (1). Schmid proves boundedness on the indicated nilpotent orbit; a short independent proof even gives monotonicity. On a smooth projective n-fold Y this yields, unconditionally for a big nef real **divisor** D,
\[
  \ker(D:H^{n-1}(Y,\mathbf C)\longrightarrow H^{n+1}(Y,\mathbf C))
         \subseteq N^1H^{n-1}(Y,\mathbf Q)_{\mathbf C}.                 \tag{2}
\]
The entire kernel is supported on one fixed divisor. In dimension five its rational (2,2) classes are algebraic. In higher dimension (2) is the support assertion, not unrestricted algebraicity. It does not address non-nef big classes or the full higher-codimension formulation of [Fu, Theorem 4.11](https://arxiv.org/pdf/1204.2165#page=17).

## 1. The actual real polarized variation, with signs

Let V be real total cohomology with ordinary complex conjugation. Use Cattani's regrading (see [Mixed Lefschetz Theorems, §§2–3](https://arxiv.org/pdf/0707.1352#page=5)): ordinary H^{a,b} is split type (q-b,q-a), with F the decreasing filtration by its first index. We fix our pairing directly from the usual primitive HR convention: on u homogeneous of ordinary degree d set
\[
  s_d=(-1)^{d(d-1)/2},\qquad B(u,v)=s_d\int_S u v
\]
with zero in noncomplementary degrees. Then B has parity (-1)^q (use graded commutativity), every real divisor multiplication L is B-skew since s_{d+2}=-s_d, and B(F^p,F^{q-p+1})=0. The Hodge metric on a pure weight-q fiber is `B(Cv,conj(v))`, C acting as i^{p-b} on fiber type (p,b). These choices also work for odd q and odd ordinary degrees.

For every Kähler class ω, F_ω=exp(iL_ω)F is a pure B-polarized structure of weight q. Here is the explicit verification, which also identifies its metric. Write L=L_ω and take primitive u of original type (a,b), d=a+b, ℓ=q-d. Its string is the tensor of the usual primitive Hodge space of weight d with Sym^ℓ(E), where E=Re+Rf, Ne=f, Nf=0, and limiting F¹E=Ce. The vector L^j u corresponds to u tensor [ℓ!/(ℓ-j)!]e^{ℓ-j}f^j. In the limiting filtration its first index is a+ℓ-j=q-b-j, exactly as required. At F_ω the E factor has (1,0) line C(e+if) and (0,1) line C(e-if); its Weil operator sends e to -f and f to e. Thus on every string
\[
 C_\omega(L^ju)=i^{a-b}(-1)^{\ell-j}\frac{j!}{(\ell-j)!}\,L^{\ell-j}u .       \tag{3}
\]
This proves purity by the tensor description (the primitive multiplicity spaces collectively have their usual real structure). For the Hermitian norm it gives
\[
 B(C_\omega L^ju,\overline{L^ju})
  =s_d i^{a-b}\frac{j!}{(\ell-j)!}\int_S L^\ell u\bar u>0\quad(u\ne0).        \tag{4}
\]
Indeed the degree of the first argument of B is d+2(ℓ-j), cancelling the sign in (3). Distinct degrees, primitive lengths and Hodge types are mutually orthogonal, by degree, primitive orthogonality, and Hodge type. Formula (4) is exactly the usual Kähler Hodge-star metric, not merely comparable up to constants: the Weil star identity on primitive strings has the same factorial. For q=d+2j (the middle), ℓ=2j and the factorial is 1. Thus C_ω on the jth middle summand is (-1)^ji^{a-b}, giving precisely the alternating Lefschetz signs. Replacing ω by λω changes the metric squared in degree d' by λ^{q-d'}; in particular there is **no scaling in middle degree**. The primitive projector is orthogonal for (4).

On the upper half-plane let
\[
  \Phi(z)=\exp(z L_D)\exp(iL_H)F .
\]
If z=x+iy this is exp(xL_D) applied to F_{H+yD}; H+yD is Kähler and the real transform preserves B. The map is holomorphic and horizontal since L_D lowers F by one and commutes with both exponentials. It is equivariant under z↦z+1 with monodromy exp(L_D), hence gives a real polarized VHS on a punctured disk. This proves admissibility for our one-variable use **without** declaring the boundary element D to be inside the Kähler or polarizing cone. No complex twist of the real form and no choice of an integral structure is involved.

## 2. Why invariant vectors are bounded — two proofs

**Schmid.** With W(L_D) centered at q, every vector in ker L_D is in W_q: each Jordan string contributes its bottom vector, of weight q-ℓ. The one-variable [Schmid norm estimate, Theorem 6.6/6.6′](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/schmid.pdf#page=41) bounds its squared Hodge norm on z=iy by O(1). Equivalently see [Sabbah–Schnell, §2.3, especially ¶17](https://arxiv.org/pdf/2206.08166#page=7), which treats polarized complex variations without a lattice. We apply it to the flat, constant vector v, not exp(iyL_D)v with a non-flat extension. By (4) and middle scaling this is exactly the required bound for D+tH, t=1/y.

**Elementary strengthening; no degeneration theorem required.** For nonzero invariant v, let h(z)=||v||²_{Φ(z)}. It is independent of x since exp(xL_D) is a real isometry between the two fiber metrics and fixes v. The logarithm of the norm squared of a flat section of a polarized VHS is subharmonic. For completeness: write the flat connection as ∇=∇₀+θ+θ†, where ∇₀ is the unitary grading-preserving component and θ is its type-(1,0) component lowering first Hodge index. Transversality, conjugation and flat polarization give this decomposition and the adjoint identity. The index −1 and +1 pieces of flatness in type (1,1) give (∇₀)_{bar z}θ_z=(∇₀)_zθ†_{bar z}=0. Thus for the self-adjoint components A_x,A_y of θ+θ† one has ∇₀,x A_x+∇₀,y A_y=0. Using ∇₀,i v=−A_i v gives
\[
 \Delta\log h=\frac4{h^2}\sum_{i=x,y}\big(h\|A_iv\|^2-|\langle A_iv,v\rangle|^2\big)\ge0.
\]
Now h(iy) is **rational** in y: the bases of F^p_y and its complementary conjugate filtration are polynomial in y (finite exponentials). Their direct-sum inverses, and hence the projections onto each Hodge summand and C_y, are rational; the denominators do not vanish for y≥0. Consequently log h(iy)=O(log y) as y→∞. Since it is convex in y and sublinear from above, it is nonincreasing. Continuity at y=0 gives ||v||_{H+yD}≤||v||_H. For middle degree replace H+yD by D+tH by the scaling just proved. This proves (1), with an explicit uniform bound.

## 3. The coniveau consequence in every dimension

Write q=n-1, and first suppose there is a decomposition D=εH+Σ c_iE_i with ε>0, H very ample and every prime component E_i smooth, c_i>0. This is no restriction after a projective log resolution: start with Kodaira's decomposition on Y, resolve its effective part π:Y'→Y, and choose an effective exceptional G with −G relatively ample. Such G is obtained successively along the resolving blowups, adding their exceptional divisors to sufficiently large multiples of pullbacks of the previous G. Then π*H−δG is rational ample for small rational δ>0. The new effective part consists of total transforms of the original components plus εδG, all with smooth prime components. Scale the new rational ample class to a very ample class and adjust ε. Pullback of D is still nef and big, π* preserves the kernel condition, and proper pushforward of the supported result preserves coniveau one and recovers the original class. This avoids any reliance on intersection cohomology or any claim that a pullback polarization on a resolution is ample.

Choose one smooth S in |H| and write S_0=S, S_i=E_i with maps j_i. Fix the rational Hodge substructure
\[
 A=\sum_i j_{i*}H^{q-2}(S_i,\mathbf Q)\subset N^1H^q(Y,\mathbf Q).
\]
It contains L_tH^{q-2}(Y) for every L_t=D+tH by projection formula. Work on one ordinary type (a,b), a+b=q. For any real divisor T write Q_T(x,w)=s_q i^{a-b}∫_Y T x\bar w. Let x_t=α-a_t with a_t∈A_C be orthogonal to A_C for Q_{L_t} on that type. This exists uniquely and smoothly: L_tH^{q-2} is nondegenerate by hard Lefschetz and its orthogonal complement is the primitive space, positive definite on the given type. The same decomposition therefore restricts nondegenerately to A_C; x_t is primitive. The argument also works for q<2 with the negative degree space interpreted as zero.

For every i, orthogonality to the entire indicated Gysin image gives `j_i^*(L_t x_t)=0` by Poincaré duality. Hence j_i^*x_t is **middle primitive for an ample class on the smooth q-fold S_i**. Usual HR gives Q_H(x_t,x_t)≥0 and Q_{E_i}(x_t,x_t)≥0, with the same sign s_q i^{a-b}. Set f(t)=Q_{L_t}(x_t,x_t)≥0. Differentiation eliminates a'_t∈A_C by orthogonality and gives
\[
 f'(t)=Q_H(x_t,x_t),\qquad f(t)\ge(\epsilon+t)f'(t)\ge0.                \tag{5}
\]
Since Dα=0, f(t)=t Q_H(α,x_t). On S, x_t|_S is primitive, its squared positive norm equals f'(t), and only the primitive component of α|_S contributes. Also D|_S annihilates α|_S. By (1) and Cauchy–Schwarz,
\[
 f(t)\le t\,\|\alpha|_S\|_{H|_S}\sqrt{f'(t)}
       \le t\,\|\alpha|_S\|_{H|_S}\sqrt{f(t)/(\epsilon+t)} .              \tag{6}
\]
Thus f(t)=O(t²) as t→0. By (5), f(t)/(ε+t) is nonincreasing and nonnegative, hence is identically zero. Positivity on the primitive complement forces x_t=0, proving α∈A_C and (2). The support S∪⋃E_i is independent of α; pushing its image down gives one support downstairs. For n=5 any rational (2,2) vector in this image lifts to rational (1,1) vectors on the smooth fourfolds S_i by semisimplicity of polarizable rational Hodge structures; Lefschetz (1,1) gives the algebraic cycles.
