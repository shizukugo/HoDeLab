# M64 · A biquadratic construction of moving supports on sextic fourfolds

## 1. Statement and independence of the input

Use rational Chow groups and rational Betti cohomology over $\mathbf C$. Let $u,v,z$ be three binary blocks in $\mathbf P^5$. For $m\in\{4,5,6\}$ put
$$r(u,v,z)=(\epsilon u,\epsilon^{-1}v,z),\qquad \tau(u,v,z)=(v,u,z),$$
where $\epsilon$ is a primitive $m$th root. These generate a dihedral group $D_m$ of order $2m$. Both determinants are $+1$. The change of coordinates $x=u-v$, $y=(u+v,z)$ identifies $\tau$ with the two-versus-four sign, not the three-versus-three sign or the interchange of two ternary forms. Let $X$ be **any smooth** sextic whose equation is fixed as a polynomial by these two transformations. Write
$$ B_m=H^4(X,\mathbf Q)_{\rm prim}^{r=1,\ \tau=-1},\qquad
\Pi_m=\frac1{2m}(1-\tau)\sum_{i=0}^{m-1}r^i\in CH^4(X\times X)_{\mathbf Q}.$$
Products are compositions of graph correspondences. This is a symmetric idempotent, since conjugation by $\tau$ inverts $r$. The ambient line is killed. The projector acts by zero on the other cohomology degrees, by weak Lefschetz and duality.

**Theorem.** There exists a proper divisor $E\subset X$ such that $\Pi_m$ is rationally equivalent to a cycle supported on $E\times E$. In particular $B_m$ is geometrically supported in codimension one and **every rational Hodge class in $B_m$ is algebraic**. If a primitive rational Hodge class $a$ has $\Pi_m a\ne0$, the support detects $a$; this last conclusion need not represent its complementary part. For a locally flat rational marking in $B_m$ remaining Hodge on an irreducible algebraic parameter family, one has a relative rational cycle after the finite marking cover, and specialization along that branch. [M65](VI_DIHEDRAL_MARKS.md) gives actual codimension-400 Hodge germs, with primitive Hodge rank one at the selected member, where the resulting construction applies on the **entire** germ.

No supporting surface or parameterizing equation for the desired cycle is prescribed. The method first eliminates a projector on zero-cycles via two different quotient fields, then obtains an algebraic support for the projector itself. Only then is the Hodge condition used to obtain divisors on the support. The argument does not infer a Chow statement from an absence of holomorphic forms.

## 2. Four sheets after dividing by the rotation

Put
$$ Q=(u_0v_0,\ u_0v_1+u_1v_0,\ u_1v_1),\quad \delta=u_0v_1-u_1v_0.$$
With weights two on $Q$ and one on $z$ the equation has exactly the form
$$ F=H(Q,z)+P(u,v,z)+P(v,u,z),\qquad \deg_u P-\deg_v P=m \tag{1}$$
monomial by monomial. Indeed the only allowed differences among sextics are $0,\pm m$. Balanced symmetric polynomials in bidegree $(j,j)$ are freely the degree-$j$ forms in the $Q_i$: the binary quadratic with given coefficients factors over $\mathbf C$, so substitution is injective, and the dimensions on both sides equal $\binom{j+2}{2}$. Write $P'=P\circ\tau$. The possibilities are

| $m$ | tridegrees of $P$ |
|---:|---|
| 4 | $(5,1,0),(4,0,2)$ |
| 5 | $(5,0,1)$ |
| 6 | $(6,0,0)$ |

For $m=4$ the two binary quintics multiplying $v_i$ in $P$ have no common projective zero: at $(u,0,0)$ they are exactly the only possibly nonzero first partials. For $m=5$ use instead the two multiplying $z_i$. For $m=6$ the binary sextic $P$ is squarefree by smoothness on that line. In all cases $g(z)=H(0,z)$ is squarefree by smoothness on $(0,0,z)$. In particular neither $P$ nor $g$ is zero.

Set $J(Q,z)=PP'$, of weight 12, by the same symmetric-factor description. On the chart $z_1=1$ let $K=\mathbf C(Q_0,Q_1,Q_2,z_0)$ and set $s=P-P'$. We claim
$$\mathbf C(X)^{\langle r\rangle}=K(\delta,s),\quad
\delta^2=Q_1^2-4Q_0Q_2,\qquad s^2=H^2-4J. \tag{2}$$
For general $(Q,z)$ there are two orderings of the two factors of $Q$, distinguished by $\delta$. For each, all ordered factorizations are given by $(tu,t^{-1}v)$ with $t\ne0$; equation (1) becomes $P t^{2m}+H t^m+P'=0$. Its discriminant is nonzero generically: $J$ vanishes to order at least $m$ at $Q=0$, where $H=g$ is not identically zero. Each ordering therefore gives two distinct nonzero roots in $t^m$ distinguished by $s$, with $m$ reciprocal scalings over each. This proves dominance and the degree $4m$, as well as (2) by separation of the four rotation orbits. In particular neither square root is extraneous even if its polynomial expression specializes on a divisor. Irreducibility of the smooth projective hypersurface ensures the indicated field is a field, not a split algebra.

On the biquadratic field let $a$ negate $\delta$ alone and $b$ negate $s$ alone. The original swap induces $ab$. The quotient by $b$ has rational field $K(\delta)$: on $Q_0\ne0$ one can solve for $Q_2$ using $\delta$. The quotient by $a$ is the double cover
$$ W:\ s^2=H(Q,z)^2-4J(Q,z)\quad\subset\mathbf P(2,2,2,1,1,6). \tag{3}$$
The rotation quotient itself is **not** being asserted rationally connected. Its two intermediate quotients are what matter.

## 3. All smooth inputs give a log Fano intermediate cover

We prove that (3) is normal klt with $-K_W=\mathcal O_W(2)$ as a rational divisor class. This includes points of coincident factors and the locus $Q=0$; treating a general branch double cover as smooth would not suffice.

Work on the punctured affine cone. A singular point must have $s=0$. If $J\ne0$, choose an ordered factorization and scale so $P=P'=-H/2\ne0$. The pullback identity
$$ H^2-4PP'=(H-P-P')(H+P+P')+(P-P')^2 $$
has derivative $2H\,dF\ne0$ there. This precludes a downstairs critical point, whether or not the factorization map is submersive. If $J=0$, singularity requires $H=0$ and $dJ=0$.

Suppose first $Q\ne0$. Both ordered factors are nonzero. On the zero locus of $P$ the differential $p=dP$ is nonzero: use the basepoint-free pair of quintics in $v$ or $z$, respectively, or for $m=6$ the simple binary roots. The same holds for $p'=dP'$ on its zero locus. Since $dJ$ pulls back to zero, we must have $P=P'=0$. With $h=dH$ upstairs, the entire reciprocal orbit belongs to $X$ and
$$ h+c p+c^{-1}p'\ne0\qquad(c\in\mathbf C^*) \tag{4}$$
by smoothness after the invertible scaling with $t^m=c$. Now $h^2-4pp'$ is a nonzero quadratic polynomial on the tangent space. Otherwise unique factorization forces $p,p'$ proportional to $h$, and taking $cp=c^{-1}p'=-h/2$ contradicts (4). This polynomial is the pullback of the quadratic term of the downstairs discriminant since its first derivative vanishes there. Thus, including the independent $s^2$, the cone equation has Hessian rank at least two. At $Q=0$, necessarily $z\ne0$ and $g(z)=0$. Since $J\in(Q)^m$ and $dg\ne0$, the same rank bound follows directly.

For normality, $P$ and $P'$ are coprime. In the first two cases the primitive affine-linear polynomial in $v$ or $z$ is irreducible by Gauss's lemma and the coprime quintics. Its swap is not an associate by the different block degrees. In the last case the variables are disjoint. Thus their common zero set in affine six-space has dimension at most four. The ordered maps over $Q\ne0$ have at least the one-dimensional scaling orbits in every such fiber. The singular locus in the five-dimensional hypersurface cone has dimension at most three there; at $Q=0$ it has dimension at most one. The irreducible hypersurface is Cohen–Macaulay, so Serre's criterion gives normality on the punctured cone.

Here is the discrepancy check. At a singular point with Hessian rank at least two, analytic splitting puts the equation in the form $AB=\phi(w_1,\ldots,w_k)$ with $\phi\not\equiv0$ by normality. Its dualizing generator up to a unit is
$$\frac{dA}{A}\wedge dw_1\wedge\cdots\wedge dw_k.$$
On a log resolution this has at most simple poles. For any exceptional divisor lying over the singular locus, its map to the $w$-space lands in $\phi=0$, so the pullback of the top $w$-form to the divisor is zero. The possible residue, the order of $A$ times that pullback, is zero. No pole remains. Over the smooth locus the ordinary pullback is regular. This proves canonicity; the computation works analytically on an algebraic resolution. The same holds on the uniformizing charts, since locally on the cone the scaling direction splits off as a smooth factor (normalize one nonzero coordinate by a local root). The nonfree locus in these charts is contained in $z_0=z_1=0$, codimension at least two because the equation is monic in $s$. Thus the finite quotients are étale in codimension one. The quotient is klt: for a divisorial valuation with ramification index $e$ upstairs, the discrepancies satisfy $a_{\rm up}+1=e(a_{\rm down}+1)$ by the canonical divisor ramification formula on the normalizations over a resolution. The canonical class is rationally Cartier by weighted adjunction on the free locus and normality, with weight $12-(2+2+2+1+1+6)=-2$. This proves the assertion.

Consequently a smooth projective model of $W$ is rationally connected by [Zhang, Theorem 1 and Proposition 1](https://arxiv.org/pdf/math/0408301#page=2). This argument requires neither smoothness of the branch divisor nor special positions of its singularities. For the cohomological conclusion alone one could use a uniruled fourfold model and the degree formula from a ruled source, but the rationally connected model gives an actual statement on zero-cycles.

## 4. From two intermediate quotients to a supported Chow projector

Take a smooth projective model $T$ of (2) equivariant for $a,b$, for instance by resolving the projective normalization of the base equivariantly. Work also after extension to any algebraically closed field containing $\mathbf C$. Rational connectedness of the intermediate smooth models persists there: the dominating evaluation family of rational curves base changes. Their degree-zero $CH_0$ vanishes by moving points to the covered open and using rational curves. This is the geometric input in the diagonal argument; compare [Arapura, Lemma 2](https://arxiv.org/pdf/math/0502257#page=1).

For a rational quotient map from a smooth projective variety to a smooth projective model of its finite group quotient, use the closed graph and its transpose. On zero-cycles their compositions are respectively the group sum and multiplication by the degree. Indeed move a cycle to the common dense finite étale open where these identities hold on individual points. The action of an algebraic correspondence on Chow is well-defined on the smooth projective models. This proof does not require the quotient morphism to be finite flat at the singular boundary. The same argument shows compatibility of the induced swap with the transfer between $X$ and $T$.

On degree-zero $CH_0(T)_{\mathbf Q}$ the two independent quotients therefore give $1+a=1+b=0$. Hence $ab$ acts as the identity. It acts identically on all $CH_0(T)_{\mathbf Q}$: its difference with the identity has degree-zero image, is negated by $ab$ by the involution relation, and also fixed on this image. Transferring back gives
$$ \sum_{i=0}^{m-1}[r^i x]=\sum_{i=0}^{m-1}[\tau r^i x]\quad\text{in }CH_0(X)_{\mathbf Q} \tag{5}$$
for all geometric points, **including over an algebraic closure of $\mathbf C(X)$**. Thus the generic restriction of $\Pi_m$ is zero there. The rational equivalence uses finitely many data, so descends to a finite extension; norm and division by its degree give zero over $\mathbf C(X)$. By localization of Chow groups this yields a representative on $E\times X$ for some proper divisor $E$ (enlarge the exceptional closed set if necessary). Transpose to obtain a representative on $X\times E$. Since $\Pi_m$ is idempotent, compose the first with the second, in that order. The refined intersection defining composition is supported where the first and last coordinates are both in $E$. This proves the claimed $E\times E$ support, not just coniveau of one cohomology class.

The Betti image thus vanishes on $X\setminus E$. By support duality the target image lies in the sum of the Gysin images of resolutions of the components of $E$, using purity of $H^4(X)$ and strictness for the weight filtration as in [F6](../foundations/scope.md). Here $\dim E=3$, so a rational Hodge vector lifts by pure Hodge splitting to a tuple of rational $(1,1)$ classes. Lefschetz $(1,1)$ and pushforward give the algebraic representatives. This is the codimension-two support argument, not general algebraicity of the Hodge substructures of the resolutions. For the detection assertion use the orthogonal projector and Hodge–Riemann: $\langle a,\Pi_m a\rangle=\langle\Pi_m a,\Pi_m a\rangle>0$ when the projection is nonzero. A power of the defining section of the support of total degree at least two gives a nonzero complete-system singularity by [NF1](../proofs/iv-normal.md) and the nonzero vanishing-cycle argument of [V5.11](../proofs/v-singularity.md); this particular deduction is pointwise.

## 5. Variation, scope, challenges

The projector is a relative algebraic cycle over the smooth invariant equation space. On an algebraic marking branch, continuation keeps a flat Hodge vector in its image since the group action is flat. After the finite marking cover of [M5](../proofs/vi-opposite.md), the relative Hilbert-scheme and trace argument of [M2](../proofs/vi-evaluation.md) gives one rational relative representative over a dense open and specialization throughout the branch. The orbit by projective changes of coordinates transports both the marking and the cycles. In [M65](VI_DIHEDRAL_MARKS.md) the orbit plus an invariant marking locus fills a full local Hodge germ by an actual submersion, so this last observation has content outside the invariant coordinate chart.

The two-sheet argument uses the **absence of further rotation harmonics**. It need not work with a cubic rotation, for which $\pm6$ and $\pm3$ can both occur, and it does not apply to the general equation with only the sign. Knowing that an individual pair of points $x,\tau x$ is rationally equivalent on a special subvariety would not replace (5) at the generic point. No assertion is made about the complementary cohomology or a uniform degree bound on Chow representatives. The selected rank-one members have all their primitive rational Hodge classes in this one summand; the family as a whole need not.

**Internal provenance.** The order-six quotient calculation originated in SignChow. The larger order-four and order-five families, smooth witnesses and rank-400 tests were pursued here to escape the no-extra-polar and all-degree one-pair obstructions simultaneously. FiveFano and DihedralReview independently checked the critical all-smooth discriminant calculation. No priority claim, external certification or formal verification is implied.
