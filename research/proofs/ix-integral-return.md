# IX.80b · A sharp integral generator by an opposite product and a convolution

**Independent checks.** [Ordinary block, plane, and order](../reviews/ix-section-placement-ref.md); [two-kernel product and transport](../reviews/ix-isotropic-return-audit.md); [conjugate generator audit](../reviews/ix-conjugate-check.md).
## 1. Which generator, and on which surface?

Use the **explicit marking** of [IX.79](ix-section-placement.md) and [IX.80](ix-isotropic-return.md), with integral $J_Y$, $e=H_1$, $l=H_3$, and Picard rank two on $Y$. Write $L=H^2(Y,\mathbf Z)$ with its Beauville form and $T_0=h^\perp\cap H^2(S,\mathbf Z)$ with the K3 pairing. Here and throughout this note $S$ is the degree-two **Picard-one** partner, not the central elliptic K3. Write $b$ for the operator of IX.79 §3, transported by the marked transcendental isometry, and $p(X)=X^3-5X^2+6X-1$. Its conjugates are $b,(b-2)^2$ and
\[
                    b'=1+3b-b^2.
\]
They are the three distinct $2+\zeta_7^j+\zeta_7^{-j}$ in the field $E$. The minimal positive integer $m$ such that **$mb'$ is induced by an integral algebraic correspondence** is exactly
\[
                               \boxed{26}.
\]
In particular this is optimal even against integral cohomological correspondences for this generator. The conclusion does **not** say that division of a Chow class with even cohomology is possible. Nor is the same minimality asserted for the original $b$ in the Chow problem.

We give a formula in terms of the actual universal family and an integral Chern class. We use [IX.80a §§1–5](../reviews/ix-isotropic-return-audit.md), including its tilted-heart argument at rank zero. Only that note's $52b$ construction and the two-kernel formula, not the claimed result here, are inputs. As in IX.80a §4 the signs of the marked transcendental isometries do not affect $b$.

## 2. A parity calculation before twisting

On $L_\mathbf Q$ put $C=B_{J_Y}-2I$. On $T(Y)$ this is $b$ in the marking. With $\delta$ transported from the elliptic Hilbert square we claim
\[
       C\xi\equiv (e,\xi)\delta/2\pmod L\quad(\xi\in L),\qquad
       Ce=l+4e .                                                        \tag{1}
\]
In particular $C$ need not itself be integral. Here are the details.

Write $X=x+\delta/2$ in IX.79 §2, $Z=z_H$, and $B$ for the ordinary operator of the original union. The ordinary block of $A_0$ on $H^2$ is $C$ on **all** of $H^2$: the scalar adjustment by $2$ in IX.79 (5) did not depend on the eigenspace. It is
\[
                   C=B+Z\otimes Z^*-X\otimes X^*,\qquad d^*=(d,-).
\]
Indeed $Q_0=B_Z E_0 B_{-X}$ where $E_0$ interchanges the two axes and negates the ordinary space. In $Q_0^{-1}\xi$ the first two slots are $-(Z,\xi),-\xi-(Z,\xi)X$. After $A$ they are $-(X,\xi),-B\xi-(Z,\xi)Z$ by $Aw=z$ and $(w,w)=0$. The $\alpha$-slot after $Q_0$ is zero since $A_0\beta=\alpha-3\beta/4$; this gives the formula. For a K3 input the potentially nonintegral part of $B$ comes only from the three $D_i-\delta/2$ squares, $D_i=F-K,O,P$. Twice the resulting $\delta$-coordinate for $C$, modulo two, is pairing with
\[
                -\sum_i D_i+Z_{\rm K3}-x=e-2P-2\delta .
\]
The remaining generator $\delta$ maps integrally: $B\delta=2F+3\delta/2+\sum_i(D_i-\delta/2)$ and $-5Z+X$ is integral. This proves the congruence, which survives flat transport even when its witnesses cease to be algebraic.

For the second equality, $Q_0(r+z)=-e-4\beta$ by IX.79 (4) and pairing with $Q_0z$. Thus $Q_0^{-1}e=-r-z-4w$. We get
\[
 (Ce,e)=26,\qquad (Ce,Ce)=(5r/2+t_2+4z)^2=234 .                         \tag{2}
\]
Indeed $A_0 e$ has no $\alpha$-slot; use $Ar=5r/2$, $(r,A^i w)=(5/2)^i$ and the moments of IX.79. The class $Ce$ is rational algebraic. In the basis $e,l$ with $e^2=0$ and $(e,l)=l^2=26$, (2) forces $Ce=l+4e$.

## 3. Exact integral Hodge order

The pairings with $e,l$ have coprime two-by-two minors $4,57$ by [IX.80a §5](../reviews/ix-isotropic-return-audit.md). Hence the plane is primitive and the pairing map onto $\mathbf Z^2$ is surjective. In the even unimodular Mukai lattice $\widetilde L$ of IX.80, $L=v^\perp$, $v^2=2$, the full algebraic lattice is
\[
                       N=(\mathbf Ze+\mathbf Zl)\perp\mathbf Zv .
\]
To see this, pair an integral rational combination of $e,l,v$ with vectors of $L$ mapping to the two standard basis vectors. The first two coefficients are integral; $v$ is primitive. The rational algebraic rank is three by assumption.

Let $z$ run over $e^\perp\cap L$. Its projection modulo $e$ runs over $T_0$ by the unimodular splitting of IX.80 §1. Set $d_z=(z,l)$ and $t_z=z-d_z e/26$; this is the corresponding rational vector of $T(Y)$. For two such inputs $z,z'$ and $i=1,2$, orthogonality gives
\[
 (C^i t_z,t_{z'})=(C^i z,z')-\frac{d_z d_{z'}}{26^2}(C^i e,e).
\]
The first term is integral by (1), using $(Cz,Cz')$ for $i=2$. The two factors in the last numerator from $e$ are $26,234$. In particular one can take $d_z=d_{z'}=1$. Thus $b$ is not integral at either $2$ or $13$. Every conjugate generates $\mathbf Z[b]$ over $\mathbf Z$ (iterate the polynomial $(X-2)^2$). This gives the same nonintegrality for $b'$, hence the lower bound $26\mid m$.

More precisely, since $\operatorname{End}_{\rm HS}(T_{0,\mathbf Q})=E$ by IX.75 and $\mathcal O_E=\mathbf Z[b]$ by IX.77, the integral Hodge order is exactly
\[
 \big\{n+u b+w b^2:\ n,u,w\in\mathbf Z,\quad 2\mid u,w,\quad u+9w\equiv0\pmod {13}\big\}.             \tag{3}
\]
Indeed a lattice endomorphism is integral over $\mathbf Z$. Away from two the projection pairing on $T_0$ is unimodular; the calculation just made is necessary and sufficient there. At two, $\mathcal O_E/2=\mathbf F_8$ by reduction of $p$. The preserving suborder has image a proper subfield there, since full image would imply the full local order by Nakayama, contrary to the witness. Thus the image is $\mathbf F_2$. For sufficiency at two, the vectors induced by $2b,2b^2$ are integral: project $2Cz,2C^2z$ modulo the $e,u_{\rm hyp}$ plane of IX.80, where $u_{\rm hyp}$ denotes its null partner. They are integral by (1). In subtracting the $d_z e/26$ term first apply $2C^i$ to it; $Ce=l+4e$ is integral, and $C^2e$ integral too since $(Ce,e)=26$ is even. Thus the subtractions are integral at two. Projection of $t_z$ identifies the rational form with $T_0$, proving sufficiency. Each element in (3) is self-adjoint, hence preserves $T_0^\vee$; its discriminant action on the cyclic group of order two is matched by a scalar on $\mathbf Zh$. It therefore extends to an integral Hodge correspondence in cohomology by unimodular gluing. This last step is **not** an algebraization argument.

## 4. The genuine kernel and its second rank

On the two copies of the Kummer gerbe of [IX.80a](../reviews/ix-isotropic-return-audit.md) let $R$ be the perfect class there of weights $(-1,1)$. Explicitly tensor the first universal leg dually with the second ordinary leg over the **same** $M$, cancel the scalar weight on the moduli stack, insert the integral $K$-class $K$ with character starting at $J_M$ in codimension two, and push along that $M$. Then
\[
              \operatorname{rk}R=-26,\qquad R|_T=b+2 .
\]
The notation on $T$ refers to IX.80a (5). Let $P=R\star R$ by cancelling the two weights at the middle surface and pushing along it. Denote its signed rank by $r_P$. We show
\[
                          r_P\equiv26\pmod {52}.                         \tag{4}
\]

Here are the integrality details of the auxiliary cohomological action. Use the continuous weight-minus-one line on the gerbe with rational first class $B_{\rm tw}$ in the convention of IX.80a §1. (This $B_{\rm tw}$ is the $B$-field of the K3, not the operator of the union.) Untwist $R$ topologically by the inverse line on the first leg and that line on the second. Its descended topological class $R_{\rm top}$ defines the usual integral Mukai transform $F_R$ on $\widetilde L$: take the $K$-theoretic pull, product and push and apply $\operatorname{ch}\sqrt{\mathrm{td}_S}$. This is integral because on a K3 the Mukai vectors of a point, line bundles with arbitrary integral first class and the trivial bundle span the entire even integral Mukai lattice, and every topological $K$-class has integral Mukai vector by evenness. Composition agrees with $\star$ by the projection formula and cancellation on the middle leg. In particular for the point vector $e$,
\[
                 r_P=-(F_R^2e,e)=-(F_Re,F_R^\dagger e).
\]
Indeed the degree-zero component on applying the transform to the point is the kernel rank. The adjoint is integral by unimodularity.

The transform preserves the twisted Hodge decomposition, and it restricts to $b+2$ in the identification used above. To check the convention, in rational cohomology $\operatorname{ch}(R_{\rm top})$ is $\exp(-B_{{\rm tw},1}+B_{{\rm tw},2})$ times an algebraic class: from $C(R)$ of IX.80a divide off the two normalized characters of $A,A^\vee$ on the gerbes. These characters are algebraic on the ordinary factors over $\mathbf Q$ (equivalently use the $a$-th tensor power and the unique formal root with constant term one after rank normalization). Their first classes vanish by the trivial determinant. This calculation follows also by pulling back to the gerbes, which does not change rational cohomology for finite bands. Consequently $\exp(-B_{\rm tw}) F_R\exp(B_{\rm tw})$ is the ordinary transform of a rational Hodge class, with only $C_2(R)$ contributing on the degree-two transcendental part. The Mukai Todd factors and single-factor corrections make no contribution there. This proves the assertions, including the same restriction for $F_R^\dagger$ by self-adjointness of $b+2$.

Now take the single integral witness $z$ of §3 with $d_z=1$, so that $z=t_z+e/26$. Since $F_R$ and $C+2I$ agree on $T(Y)$,
\[
 \frac{F_Re-(C+2I)e}{26}=F_R z-(C+2I)z\in N .
\]
The right side is integral by (1), and the left side is algebraic. The same identity holds with $F_R^\dagger$. Both $F_Re$ and $F_R^\dagger e$ are therefore congruent to $l+6e$ modulo $26N$. In fact $(l+6e,N)\subset 26\mathbf Z$ and $(l+6e)^2=26\cdot13$. Thus $r_P\equiv-338\pmod {676}$ as in [IX.80c](../reviews/ix-conjugate-check.md), proving (4). In particular no normalization freedom of a universal family can alter the necessary parity.

## 5. The cycle

Use the ordinary, weight-zero descent $V=(R^\vee\otimes^{\mathbf L}P)_{\rm desc}$, and $Z_{52}$ of IX.80a (6). Set $q=r_P/26$, an **odd integer** by (4). Then the formula is
\[
 \boxed{\displaystyle Z_{26}=-c_2(V)+\frac{7-q}{2}Z_{52}+26(5-2q)\Delta_S\quad\in\mathrm{CH}^2(S\times S).}          \tag{5}
\]
The integer $r_P$ is the rank of a specified class, not a choice of a rational lift. It may depend on choices such as $K$. By IX.80a §4 the first term acts by $-26(b+2)^2+r_P(b+2)$. In particular its sign comes from the **negative** rank of $R$ and $-c_2$, not from taking a transpose. Adding the other two terms gives $26(1+3b-b^2)$ as asserted. All second Chern classes in (5) are of honest ordinary perfect $K$-classes; weight cancellation precedes taking them. No integrality of the individually normalized or twisted character was used.

For perspective, the suborder generated additively by $1,52b,26b'$ has index $26$ in (3): the two respective indices in $\mathcal O_E$ are $52\cdot26$ and $4\cdot13$. These are all realized by integral algebraic cycles. Equivalently the degree-four integral Hodge defect on this square is a quotient of a cyclic group of order $26$: the elementary divisors follow because in the basis $2(b^2-9b),26b$ modulo scalars the two columns have coordinates $(0,2)$ and $(-13,-6)$. To see that no other part was lost, Künneth splits off the two point classes integrally. On the middle summand self-duality of the K3 lattice identifies integral Hodge classes with integral Hodge endomorphisms. Restriction surjects onto (3) by the glue argument in §3. A map restricting to zero has even scalar on $\mathbf Zh$ and is an integral multiple of $h\otimes h$. These remaining generators are algebraic. This bounds the defect, not its actual order.
