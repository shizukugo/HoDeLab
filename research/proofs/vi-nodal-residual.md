# Closed representatives by restriction, pole filtration and sharp Koszul vanishing

LinearLower, independent proof of [the nodal case](../reports/VI_RESIDUAL_FORM.md). Here $N\ge6$, $E$ homogeneous of degree $d$ with gradient ideal of height four, and **every** generic height-four component is transversely nodal. A general four-plane slicing the projective hypersurface gives a threefold with nodes. The pole inclusion is used only in the direction $F^2\subset P^2$. Section 3 is an additional explicit description, not needed to transport a closed four-form.

**§3 checks out, but the matrix-factorization argument can be removed entirely.** There is a shorter proof by pole-order comparison and the sharp nodal Koszul vanishing theorem. It proves the stronger statement that **every class in $H^4(K_E)_{2d}$ has a closed representative**.

## 1. Restriction to the nodal threefold is injective

Write $Z=V(E)\subset\mathbf P^{N-1}$ and $Y=Z\cap L$, $L=\mathbf P^4$ general, defined by $f=E|_L$. General linear sections avoid the higher-codimension singular loci and meet the ordinary transverse strata transversely. Thus $Y$ has only nodes.

Two precisely graded results apply:

- [Dimca–Sticlaru, Theorem 2.1(ii)](https://arxiv.org/pdf/1111.1533#page=5) gives $H^4(K_f)_j=0$ for $j<2d$.
- [Dimca–Sticlaru, Theorem 1.5](https://arxiv.org/pdf/1108.3976#page=4), with $n=4,\ k=2d-5$, gives
  $$
\dim H^4(K_f)_{2d}=h^1(\mathcal I_{\operatorname{Sing}Y}(2d-5))
  =b_4(Y)-1=:\delta
$$
  by [P3D1, projective equality](phase3-direct.md). Their grading is exactly $\deg x_i=\deg dx_i=1$.

For one general hyperplane $l=0$, write $E'$ for the restriction. In the complex $K_E\otimes S/(l)$, the subcomplex of forms divisible by $dl$ is a shifted copy of $K_{E'}$; the quotient is $K_{E'}$. Since $H^3(K_{E'})=0$ by gradient height four, restriction induces an injection
$$
H^4(K_E)_j/l H^4(K_E)_{j-1}
 \hookrightarrow H^4(K_{E'})_j.
$$
Here the first injection, into the cohomology of the tensor complex, follows from the multiplication-by-$l$ exact sequence.

Induct backwards along a general flag, starting at $Y$. The vanishing below $2d$ propagates to every preceding space, and restriction becomes injective at $2d$. In particular
$$
H^4(K_E)_{<2d}=0,\qquad \dim H^4(K_E)_{2d}\le\delta. \tag{A}
$$

## 2. Produce $\delta$ independent closed global forms

Put $U=\mathbf P^{N-1}\setminus Z$. The projective hypersurface-complement Lefschetz theorem gives
$$
H^3(U)\simeq H^3(L\setminus Y)
$$
as mixed Hodge structures; see [Huh, §2, opening Hamm–Lê statement](https://arxiv.org/pdf/1210.2690#page=4). Each cut has ambient dimension at least five.

By the cohomology sequence with supports,
$$
H^3(L\setminus Y)\simeq
 \ker\big(H_4(Y)(-4)\longrightarrow H_4(\mathbf P^4)(-4)\big).
$$
This is $\delta$-dimensional and entirely of type $(2,2)$: on the point resolution $h^{2,0}=0$ by B1, and the divisor classes there surject onto $H_4(Y)$.

Now apply **only the inclusion** $F^2H^3(U)\subset P^2H^3(U)$, not equality of filtrations. [Dimca–Sticlaru, Theorem 2.1 and equations (2.3)–(2.5)](https://arxiv.org/pdf/1108.3976#page=6) explicitly record the Deligne–Dimca comparison, the pole convention and the Bott acyclicity. Every basis class therefore has a global closed representative
$$
\alpha/E^2,\qquad
 \alpha\in\Omega_S^3{}_{2d},\qquad \iota_{\rm Euler}\alpha=0.
$$
In fact the pole-filtered sheaf complex computes its hypercohomology by global sections.

The closure identity $E\,d\alpha=2\,dE\wedge\alpha$ implies $dE\wedge d\alpha=0$. Hence **$d\alpha$** is a closed Koszul four-form of weight $2d$.

These $\delta$ classes are independent in Koszul cohomology. Indeed, for a linear combination suppose
$$
d\alpha=dE\wedge\psi,\qquad\psi\in\Omega^3_d.
$$
Then $dE\wedge d\psi=0$. By (A), $H^4(K_E)_d=0$, and its boundaries would come from weight-zero three-forms, so $d\psi=0$. Cartan’s identity gives the explicit primitive
$$
\frac{\alpha}{E^2}
   =\frac1{2d}\,d\!\left(\frac{\iota_{\rm Euler}\psi}{E}\right).
$$
Thus the original cohomology combination was zero. By (A) these forms span the full weight-$2d$ Koszul cohomology. In particular the canonical $\chi$ has a closed representative, proving §3 through §1 without Clifford modules or local orientation arguments.

## 3. Direct geometric representatives and push–pull

There is a further concrete simplification of the cycle conclusion. For general hyperbolic factors $M_i,N_i$ let
$$
D_M=Z\cap V(M_1,\dots,M_r),\qquad
 K=Z\cap V(M_1,\dots,M_r,N_1,\dots,N_r).
$$
The first is normal of dimension $n+1$; the second is a smooth complete-intersection surface avoiding the singular locus of $Z$.

By [Ravindra–Srinivas, Theorem 1](https://arxiv.org/pdf/math/0511134#page=1), applied successively to the basepoint-free ample degree-$e$ systems, $\operatorname{Cl}(Z)\to\operatorname{Cl}(D_M)$ is an isomorphism. Hence §1’s supported representatives are precisely rational combinations of
$$
v_M(A)=[A\cap V(M_1,\ldots,M_r)]_{\rm prim},
 \qquad A\text{ a Weil divisor on }Z .
$$
No extra divisors on resolutions are needed in the final description: exceptional divisors push either to Weil divisors or to zero.

There is an effective pairing check. Replacing one $M_i$ by $N_i$ negates the primitive class, because the sum is the restriction of the corresponding ambient cycle with that factor omitted. Intersecting the two opposite choices gives
$$
\langle v_M(A),v_M(B)\rangle_X
 =(-1)^r\left\langle
 (A|_K)_{\rm prim},(B|_K)_{\rm prim}\right\rangle_K .
$$
The intersection has no excess along $K$: on $X$ the full list of $M_i,N_i$ cuts $K$ regularly, and $A,B$ are Cartier near $K$. The ambient correction agrees because $\deg K=d e^{2r}$.

The final dimension-three-to-surface restriction on class groups is injective by the same Ravindra–Srinivas theorem. Since $H^1(K,\mathcal O_K)=0$, Hodge index makes this pairing nondegenerate modulo the hyperplane. Thus a basis of lifted defect divisors supplies explicit independent cycles and a Gram matrix for recovering the coefficients.

For exceptional initial factors, use the universal incidence of each fixed $A$ with the moving $M_i$, inside the smooth factor family. Over $A$ the unrestricted incidence is a vector bundle given by independent evaluation equations. Its cycle class restricts by refined Gysin to every smooth fiber, including improper special intersections. This transports the explicit representatives without needing a fresh countable Chow argument.

## 4. Audit of the original matrix proof

I found no fatal flaw, but the following details should be explicit if retaining it:

- The Ext degree really is $-2d$: the polynomial Koszul complex in form degree $i$ is shifted by $id$. Local duality over five variables gives degree $2d-5$, not $2d-4$.
- The class-group lifting theorem is applied only while the source dimension is at least four; the final threefold occurs as target, so surjectivity holds.
- A sufficiently high graded syzygy is MCM. Its polynomial-ring presentation has equal free ranks, and the companion map has the complementary degree shift. In a term of $\operatorname{str}((d\delta)^4)$ the individual module shifts telescope, leaving exactly weight $2d$.
- At a node, write $D_0=\delta(p)$, $D_i=\partial_i\delta(p)$. The fourfold products induce even chain maps on the two-periodic fiber complex. Their supertraces equal their supertraces on $\ker D_0/\operatorname{im}D_0$, rigorously eliminating contractible summands **even under coordinate-dependent basis changes**. Differentiating twice gives the Clifford relations on that homology. The ordinary complex Clifford algebra is $M_4(\mathbf C)$; the two graded simples have ranks $2|2$, exchanged by parity. In orthonormal coordinates the alternating supertraces are $\pm4!\,4$, up to the common normalization. Ordinary trace would be wrong.
- The scaling homotopy of the minimal factorization works on the punctured Morse quadric: differentiation in a direction with $dE(v)\ne0$ contracts the two-periodic complex, so the cokernels there form vector bundles with constant ranks. The determinant model gives opposite ruling classes, and syzygy replacement contributes the expected sign.

The pole-order argument above is preferable: it removes all these local character comparisons and proves closedness for the entire graded space.
