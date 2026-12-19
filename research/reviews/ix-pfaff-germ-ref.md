# IX.84c · Pfaffian markings: germ, reconstruction, and a fivefold extension

All varieties are complex. The equality of germs below is in a marked local base, **with the period equations as ideal**, not just an equality of sets. A neighbourhood of a *specified* presentation is meant, not the union over presentations at a special equation. The positive-individual-weight hypersurface germ and its very-general rational Hodge-rank conclusion already appear in [rStation 220](https://rstation.ai/problems/hodge_conjecture/papers/220), and a complete-intersection version in [221](https://rstation.ai/problems/hodge_conjecture/papers/221). The arguments below include independent proofs, a reconstruction and separation result, a Serre-dual fivefold criterion, and a tensor-germ consequence. No priority claim.

## 1. Conventions and the integral marking

Let $Y$ be a smooth connected projective fivefold, $n=2m\ge4$, and $M:E\to E^*\otimes L$ alternating. Write

$$
V=E^*\otimes L,\quad A=\Lambda^2V\otimes L^{-1},\quad D=\det V\otimes L^{-m},\quad T=\operatorname{End}_0 V,\quad B=\operatorname{Sym}^2 V^*\otimes L.
$$

Use multiplicative notation for line bundles. Let $f=\operatorname{Pf}M\in H^0(Y,D)$ cut out a smooth divisor $i:X\hookrightarrow Y$, and suppose $A$ ample. Then $D$ is ample ($\det A=D^{n-1}$). No point has corank $\ge4$, since there all first derivatives of the Pfaffian vanish. On $X$ let $K=\ker M$, and $F=\operatorname{coker}M=K^*\otimes L$. Both are rank two and we have $0\to V^*L\xrightarrow M V\to i_*F\to0$. The nondegenerate form on $E|_X/K$ gives $\det K=L D^{-1}|_X$, hence $\det F=DL|_X$ and $c_2(F)-c_2(K)$ is ambient (in fact $c_1(L)c_1(D)|_X$).

By [Debarre, *Lieux de dégénérescence*, §4, Th. 4.1 and the coefficient convention in the introduction](https://arxiv.org/pdf/math/9812072), with $r=m-1$, $\alpha(r)=4$, the map

$$
H^4(Y,k)\oplus k\longrightarrow H^4(X,k),\qquad (a,b)\longmapsto i^*a+b\,c_2(K)
$$

is injective for $k=\mathbb Q$ and every finite prime field. Indeed the extra partition is $(1)$, doubled to $(1,1)$, and $\Delta_{(1,1)}(1/c(K))=c_2(K)$. Over $\mathbb Z$ this gives a saturated injection: reduce $H^4(-,\mathbb Z)/p\hookrightarrow H^4(-,\mathbb F_p)$; torsion in $H^4(X,\mathbb Z)$ is exactly the image of torsion in $H^4(Y,\mathbb Z)$ by integral homology weak Lefschetz in degree 3 and UCT. Apply the prime-field test on the free quotients (or subtract the common torsion before reducing). The ambient rational subspace is nondegenerate by hard Lefschetz on $Y$; its orthogonal complement is primitive for $D$ by weak Lefschetz in degree 2. Denote the projection of $c_2(K)$ to this complement by $t$. Then $t\ne0$, $t^2>0$ by Hodge–Riemann, and the periods of $t$ in $|D|$ are equivalent to those of either second Chern class. This bypasses any numerical positivity identity.

For $Y=\mathbb P^5$ set $h=c_1(\mathcal O_X(1))$, $D=\mathcal O(d)$, $u=\int_X c_2(K)h^2$, $g=\gcd(d,u)$. The saturated plane is $\mathbb Z h^2+\mathbb Z c_2(K)$, and the primitive integral generator on $\mathbb Qt$ is

$$
\frac{d\,c_2(K)-u h^2}{g},\qquad t=c_2(K)-(u/d)h^2.
$$

It is not legitimate to infer this saturation from a nonzero norm alone. All these integral classes have actual integral cycle representatives along the germ. This statement in degree four gives **no** degree-one integral 1-cycle in degree six.

## 2. A direct six-step calculation

The first three sequences below are also used in [220, §4](https://rstation.ai/problems/hodge_conjecture/papers/220) and [221, Prop. 4.1](https://rstation.ai/problems/hodge_conjecture/papers/221). We include the dual half, so the polynomial-ring argument does not require a generic-specialization assertion about shifts. Let $P=fM^{-1}$ denote the skew adjugate, extended by signed submaximal Pfaffians (the sign convention only fixes the sign of $P$). Put $Z_1=\ker(d\operatorname{Pf}_M)$, $Z_0=\ker(T\to A)$, $G=\operatorname{End}_0 F$. There are exact sequences

$$
0\to Z_1\to A\xrightarrow{\psi}D\to0,\quad
0\to Z_0\to T\xrightarrow{\phi}Z_1\to0,\quad
0\to B\xrightarrow{Q\mapsto MQ} Z_0\to i_*G\to0,
$$

where $\psi=d\operatorname{Pf}_M$ and $\phi(U)=UM+MU^t$. Here $Z_0,Z_1$ are vector bundles. Locally $M=\operatorname{diag}(J,fJ_2)$ up to trivializations, $J$ invertible standard symplectic. On a skew block matrix $(C,R;-R^t,aJ_2)$ the first kernel condition is $a=-fq$, $q=\operatorname{tr}(CJ^{-1})/2$; a trace-zero preimage under $\phi$ has blocks $CJ^{-1}/2,0,(J^{-1}R)^t,-qI_2/2$. In $Z_0$, $U_{22}$ is trace-free, $U_{21}J=-fJ_2U_{12}^t$, and the induced action on $F$ is $U_{22}\bmod f$. It is arbitrary, and if zero then $M^{-1}U$ is regular and symmetric. This proves all three sequences, including off $X$.

Dualize the third and tensor by $D^{-1}$: $0\to Z_0^*D^{-1}\to B^*D^{-1}\to i_*G\to0$, using $\mathcal Ext^1_Y(i_*G,\mathcal O_Y)=i_*(G^*D|_X)$ and the trace pairing. A lift onto the same quotient is $R\mapsto RP\in Z_0$ for $R\in B^*D^{-1}$. Indeed $\phi(RP)=0$ and its induced action is $R_{22}J_2^{-1}\bmod f$ in the block form. Its kernel on the quotient is exactly $Z_0^*D^{-1}$: the transpose of $Q\mapsto MQ$ pairs against $Q_{22}$ only by multiples of $f$, with all other entries unrestricted. Consequently

$$
0\to Z_0^*D^{-1}\to B\oplus B^*D^{-1}\xrightarrow{(Q,R)\mapsto MQ+RP} Z_0\to0.
$$

The kernel projects isomorphically onto the indicated subbundle as a sheaf (not necessarily as a fibrewise subspace of $B^*D^{-1}$). Splicing with the duals of the first two sequences and the first two themselves gives the exact sheaf complex

$$
0\to D^{-2}\to A^*D^{-1}\to T^*D^{-1}\to B\oplus B^*D^{-1}\to T\to A\to D\to0.\tag{1}
$$

The middle incoming map, identifying $T^*=T$ by trace and rescaling by a scalar, is $U\mapsto(PU-U^tP,\,MU^t-UM)$. Both outputs are symmetric, their composite is zero, and the second component is the dual of $Q\mapsto MQ$ up to a nonzero scalar, proving the formula. All nonzero entries of the differentials are linear combinations of entries of $M$ or of $P$.

### Specialization to $\mathbb P^5$

Let $S=\mathbb C[x_0,\ldots,x_5]$. Allow $b_i\in\frac12\mathbb Z$ of common parity modulo $\mathbb Z$ with **all pair sums** $a_{ij}=b_i+b_j$ strictly positive for $i\ne j$. This permits one zero or negative individual weight, beyond the positive-individual-weight convention in [220]. Take $V=\bigoplus_i\mathcal O(c+b_i)$, $L=\mathcal O(2c)$ with $c+b_i\in\mathbb Z$, $d=\sum b_i$, and $M_{ij}\in S_{a_{ij}}$. Every cofactor $C_{ij}$ has degree $d-a_{ij}\in[1,d-1]$, by pairing the remaining indices. Let $I=(C_{ij})$, $J=(\partial_{x_k}f)$. Then $J\subset I$, $f\in I$, and $I$ is irrelevant-primary by smoothness and positive generator degrees. The smooth parameter open is nonempty: globally generated $A$ gives a smooth total evaluation, general sections avoid the codimension-six stratum and are transverse to the codimension-one smooth stratum. The positive divisor cannot be empty.

Tensor (1) by $D^{-1}$ and take global sections in all twists. This is a minimal graded resolution of $S/I$ after appending the cokernel. Exactness up through the term mapping to $S$ follows by dimension shifting from the left using $H^{1,\dots,4}(\mathcal O_{\mathbb P^5}(a))=0$ for all $a$: the last required vanishing is $H^1(Z_0(k))=0$, reducing to $H^4(D^{-2}(k))=0$. No vanishing in degree five is claimed. Minimality follows from the strictly positive entries of $M$ and the strictly positive cofactor degrees, including at boundary weights. The last module is $S(-3d)$. Thus $S/I$ is Artinian Gorenstein, with socle and regularity $s=3d-6$ (last shift minus six), $\operatorname{reg} I=s+1$, and perfect complementary-degree multiplications. This is the submaximal-Pfaffian resolution of Józefiak–Pragacz and Kleppe–Laksov in this case. It also shows that $S/I$ has the same Hilbert series at **every** smooth presentation with these weights.

For later use the first three Betti shift multisets are

1. $d-b_i-b_j$ for $i<j$;
2. $d+b_i-b_j$ for all ordered pairs, less one shift $d$;
3. $d+b_i+b_j$ and $2d-b_i-b_j$ for $i\le j$.

In particular, with $p(v)=\binom{v+5}5$ for $v\ge0$ and zero otherwise,

$$
\dim (S/I)_d=p(d)-\sum_{i<j}p(b_i+b_j)+\sum_{i,j}p(b_i-b_j)-1-\sum_i\{p(-2b_i)+p(2b_i-d)\}.\tag{2}
$$

Indeed for $i\ne j$ the $B$ and $B^*D^{-1}$ shifts do not contribute; $d+b_i-b_j>0$ even for a nonpositive $b_i$ (group the two copies of $b_i$ with two distinct other indices and pair the rest). Hence there is no later contribution. The last two correction terms cover *both* possible diagonal boundaries. None of these arguments assumes a small regularity for a zero surface.

## 3. All residues and all orders in $\mathbb P^5$

Take $d\ge3$. By Griffiths' residue theorem $H^{4-q,q}_{\rm prim}\simeq (S/J)_{(q+1)d-6}$ for $0\le q\le4$, with negative slots zero. For a primitive $(2,2)$ marking $v$ let

$$
\lambda_v(Q)=\left\langle v,\operatorname{Res}(Q\Omega/f^3)\right\rangle,\qquad Q\in S_s.
$$

This functional determines $v$ by the residue isomorphism and nondegenerate polarization on the primitive $(2,2)$ space. The full marked period ideal is the pairing with $F^3$: all simple-pole numerators $S_{d-6}$ and double-pole numerators $S_{2d-6}$ suffice, as their classes span the two associated graded pieces and hence the whole filtration locally. Derivatives of the first group have zero pairing at the centre; those of the second are $-2\lambda_v(gQ)$ for $g\in S_d$, $Q\in S_{2d-6}$. This uses all periods, not an assumption that there are no simple-pole equations at higher order.

The differential of the full tuple map is exactly $I_d=\sum C_{ij} S_{a_{ij}}$, containing $f$ and $J_d$. The relative kernel bundle makes $t$ remain Hodge along every tuple variation. Thus $\lambda_t$ vanishes on

$$
I_d S_{2d-6}=\sum C_{ij} S_{a_{ij}+2d-6}=I_s.
$$

This is the span of products, by standard graded multiplication and $2d-6\ge0$. A cofactor need **not** fit in the double-pole slot (e.g. cubics); it is first multiplied into the degree-$d$ tangent slot. All generators fit there. For a general ideal, generators above $s$ are automatically in the full annihilator; generators of degrees $d+1,\dots,s$ would require a separate argument, but here none exist. Since $t\ne0$, $\lambda_t$ induces a nonzero functional on the one-dimensional $(S/I)_s$. Its complete apolar ideal, with $S_{<0}=0$, is therefore

$$
\{g\in S_j:\lambda_t(g S_{s-j})=0\}_{j\ge0}=I
$$

by Gorenstein duality, including $j>s$. In particular the period tangent is $I_d$ in affine equation coordinates. Conversely, any primitive complex $(2,2)$ vector annihilated to first order along every tuple direction has functional factoring through $(S/I)_s$, so is a multiple of $t$. This proves the one-dimensional common infinitesimal kernel without a formula for a period polynomial or Jacobian-ring multiplication by that polynomial.

Here and below the following germ argument needs **no independent constant-rank assumption**. In the tuple tangent take a linear complement to the kernel of the differential into equation space. Its small affine slice maps immersively and locally as an embedded smooth submanifold of the dimension of the period tangent. All period equations vanish on it. Select as many independent period differentials as their rank; their zero set alone is smooth of that same dimension, so it is exactly the slice image near the point. All other equations, including every higher-order simple-pole condition, vanish on this smooth germ and belong to its ideal. The whole neighbourhood of the original tuple maps into that germ, and the slice supplies a local holomorphic section to it. This proves equality analytically and after completion, with smoothness, reducedness and codimension (2). Constancy of the Hilbert series independently gives constant rank here.

The same holds in the projective equation chart or marked Kuranishi germ. Euler and normal sequences give $H^1(T_{\mathbb P^5}|_X)=H^2(T_{\mathbb P^5}|_X)=0$, $H^1(\mathcal O_X(d))=0$, so embedded deformations map submersively to the smooth abstract base with tangent $(S/J)_d$. One can apply the slice argument directly there. Do not pass from a marked branch to a claim of smoothness of the coarse quotient. For $d=2$ necessarily $n=4$, all entries linear, and the smooth quadric has no $(3,1)$ or $(4,0)$ periods. Its six entries span $S_1$, $I_d=S_d$, so the full-germ conclusion is trivial without the product argument.

As a separate consequence, off a countable union of proper algebraic subvarieties of the smooth tuple open, the primitive rational Hodge space is exactly $\mathbb Qt$: a second class persisting on an open would contradict the common infinitesimal kernel. Use [Cattani–Deligne–Kaplan](https://arxiv.org/abs/alg-geom/9402009) on the rank-jump loci, or Baire locally for the weaker existence statement. Thus the integral degree-four Hodge group at very general tuples is exactly the plane in §1. The same very-general statement holds on a dense smooth open of the irreducible image closure by restricting to the constructible image's dense open and using the same tangent argument there. It is not an assertion about extra classes at special presentations.

## 4. Separation and reconstruction on $\mathbb P^5$

### 4.1 The tangent determines the weights; image closures are incomparable

In fixed equation coordinates, $I_d$ alone determines $I$. For $0\le j\le d$,

$$
I_j=\{u\in S_j:uS_{d-j}\subset I_d\}.
$$

Indeed multiply further by $S_{s-d}$ and use the perfect pairing with $(S/I)_{s-j}$ and polynomial multiplication. Higher degrees follow by generation below $d$. Thus for two presentations of the same smooth $X$ the following are equivalent: proportional primitive markings; equality of their marked analytic germs; equality of their period tangents; equality of their cofactor ideals. In the reverse direction use the one-dimensional dual of the socle. In fact inclusion of one tangent in the other already implies proportionality by the common kernel in §3.

Here is a way to avoid ambiguities of recovering a multiset from its pair sums alone. The number of first generators determines $n$. Write $P_b(z)=\sum_i z^{b_i}$, working in Laurent polynomials in $z^{1/2}$. The first Betti shifts determine the off-diagonal pair sums. The second determine $P_b(z)P_b(z^{-1})$. After subtracting both known off-diagonal contributions, the third shifts, translated by $-d$, determine

$$
P_b(z^2)+z^dP_b(z^{-2}).
$$

The product of these two summands is known from the second shifts. Therefore the unordered pair of summands is determined, since they are the roots of a known monic quadratic over the Laurent fraction field. This recovers the weights up to permutation or the common reflection $b_i\mapsto d/2-b_i$. The latter has sum $(n/2-1)d$, so is possible only for $n=4$. There it is actual: interchange each pair with its signed complementary pair (the four-dimensional skew adjugate), preserving the Pfaffian up to scalar and the cofactor ideal, with the reflected weights. If one imposes individual positivity, retain the reflection only when admissible.

Consequently two inequivalent types represented at one smooth equation give **independent** primitive rational markings and incomparable smooth marked branches there. This also separates their irreducible closures in the smooth equation space, even allowing presentations to degenerate. To see the latter, for each type use the integral primitive vector in §1; its positive square is constant on the connected tuple open. In a small contractible relatively compact chart any integral primitive $(2,2)$ vector of this square lies in a finite set: its Hodge norm is fixed there, and the positive-definite Hodge metrics are uniformly comparable to a fixed Euclidean norm. Hence the analytic closure of that type's image is locally contained in a finite union of marked period loci of this norm. The analytic and algebraic closures agree for a constructible image in the smooth equation base. If the first closure were contained in the second, take a very general presented point of the first with primitive Hodge rank one. Shrinking the chart removes all loci not through that point; those remaining are precisely the same marked germ, of dimension the dimension of the first closure by the constant-rank calculation. Thus the second closure has no larger dimension; irreducibility forces equality. On the intersection of the two dense constructible opens a very general point is then presented in both types and has only one primitive Hodge line, contradicting weight recovery. This rules out strict containment or coincidence for inequivalent types, not just equality of tangent dimensions.

### 4.2 Uniform matrices: recovering the presentation itself

Suppose $M$ is $n\times n$ with entries of one degree $a\ge1$, $n\ge6$. At *every* smooth presentation, the marked period tangent determines $M$ up to constant congruence. No linear independence of its entries is needed. The key is that the cofactor map on $X$ has no quadrics other than the Grassmannian quadrics.

Let $W=\mathbb C^n$, view $M$ as a section with values in $\Lambda^2 W$, and put $H=\operatorname{Gr}(2,W^*)$, with tautological $U$ and quotient $Q$, $l=n-2$. The graph of the kernel plane in $\mathbb P^5\times H$ is the zero scheme of

$$
\mathcal O_{\mathbb P^5}(a)\boxtimes R,\qquad R=(\Lambda^2W\otimes\mathcal O_H)/\Lambda^2 Q^*.
$$

Indeed locally the invertible skew block uniquely determines the candidate plane by elimination, leaving the equation $f=0$ on its residual two-by-two block. The rank is $2n-3$ and the graph is a smooth fourfold of precisely that codimension. Its Plücker coordinates are the signed cofactors $P$, since $MP=0$ on $X$ and $P$ has rank two. We claim that

$$
H^0(H,\mathcal O_H(2))\longrightarrow H^0(X,\mathcal O_X(2(m-1)a))
$$

is injective. In the Koszul resolution twisted by $\mathcal O_H(2)$ it suffices that the term in position $-j$ have no cohomology in degree $j-1$ for $j\ge1$. By Künneth and the negative twist $-ja$ on $\mathbb P^5$, only $j\ge6$ with Grassmannian degree $j-6$ could matter.

Here is the Bott calculation in detail. $R^*$ has pieces $\Lambda^2 U$ and $U\otimes Q$. By the exterior Cauchy formula the graded pieces of $\Lambda^jR^*(2)$ are

$$
\Sigma^{(p,q)}U\otimes\Sigma^{(p,q)^t} Q\otimes(\det U^*)^{2-\epsilon},\quad l\ge p\ge q\ge0,\quad \epsilon=0,1,\quad j=p+q+\epsilon.
$$

In the Borel–Weil–Bott convention for $U^*,Q^*$ add $(n-1,\ldots,0)$ to the concatenated weight. The first two numbers are $x=l+3-\epsilon-q>y=l+2-\epsilon-p$; the tail in increasing order is $k-1-(p,q)^t_k$ for $1\le k\le l$, i.e. all integers $-2,\ldots,l-1$ except $q-2,p-1$. Repetitions give zero. Otherwise each of $x,y$ is at least $l$ or in one of the two gaps. If both are at least $l$, $p\le2-\epsilon$ forces $j<6$. If both are gaps, $x=p-1,y=q-2$ forces $p+q=l+4-\epsilon$, and the inversion count is $(l-p)+(l-q)=l-4+\epsilon\ne j-6=l-2$. If $x\ge l$ and $y=q-2$, then $q\le3-\epsilon$ contradicts $p+q=l+4-\epsilon$. Finally $x\ge l$, $y=p-1$ gives $2p=l+3-\epsilon$ and $q\le3-\epsilon$; since $l$ is even, $\epsilon=1$, and the inversion count $l-p=p-2$ exceeds $j-6=p+q-5$ since $q\le2$. No graded piece contributes in the required degree. This proves the claim by the filtration and Koszul spectral sequence.

Now if $M'$ has the same tangent, §4.1 ensures it is uniform of the same size and degree and has the same $I$. Minimality makes the cofactor lists two bases of $I_{(m-1)a}$, so $P'=gP$ for a constant invertible linear transformation of $\Lambda^2W^*$. Every Plücker quadric pulled back under $g$ vanishes on the cofactor image of $X$ and hence on all of $H$ by the claim. The Plücker quadrics cut out precisely the decomposable cone, so $g$ preserves it. For $n\ge6$ such a transformation is scalar times $\Lambda^2 C$. Indeed a linear space of decomposables corresponds to pairwise intersecting two-planes (wedge of any pair is zero). They either contain a fixed line or are all contained in a fixed three-space: fix two intersecting planes, and a third missing their common line must be inside their sum, forcing every further plane inside that sum. Thus the maximal spaces of dimension $n-1>3$ are exactly $u\wedge W^*$. They identify an algebraic copy of $\mathbb P(W^*)$ (inverse takes the common line), on which $g$ induces a projective linear automorphism. After undoing it, intersections show that every decomposable line is fixed. An irreducible spanning variety of eigenlines forces a scalar. Finally $M=fP^{-1}$ off $X$, and $f'$ is proportional to $f$, so $M'$ is congruent to $M$; a scalar is absorbed over $\mathbb C$. At $n=4$ one must also allow duality. This argument is for **uniform** entries, not a claim for arbitrary unequal weights.

In particular, at a very general member of each uniform type of size at least six there is exactly one congruence class of presentations, even allowing other positive-entry weights. At every smooth member there are at most finitely many congruence classes of that uniform type, by fixed norm in the positive-definite primitive Hodge lattice. These are statements about presentations of a fixed equation, not pairs modulo changes of coordinates of the ambient projective space.

### 4.3 A complementary unequal-weight range

Order $b_1\le\cdots\le b_n$. For $n\ge6$ the same congruence conclusion holds if

$$b_n+b_1>b_{n-1}+b_{n-2}.$$

The lowest generators, with degrees at most $d-b_n-b_1$, are then exactly the deleted-last-row cofactors $G_i=C_{in}$. Hence their ideal $J_0$ is intrinsic, generated by those low slots of $I$. They are the maximal Pfaffians of the odd principal block $N$. On $X$ their common zero scheme is the zero of the section of $F(-c-b_n)$ induced by the last basis vector: $P|_X$ embeds the cokernel into the target of $P$ fibrewise with constant rank two, so this equality is scheme-theoretic, and $f\in J_0$ by expansion. The section is nonzero and there are no sections one twist lower by the minimal two-term presentation and absence of intermediate cohomology. It cannot vanish on a divisor, since $\operatorname{Pic}(X)=\mathbb Zh$ and division would give a lower twist. Nor can it be nowhere zero, since then $F$ is an extension of line bundles, split by $H^1(\mathcal O_X(j))=0$, contradicting §1. Thus the zero is regular of codimension two on $X$, and $J_0$ has grade three in $S$.

The Buchsbaum–Eisenbud grade-three Pfaffian complex is then the minimal resolution of $S/J_0$ with middle matrix $N$; the first generator degrees are $q_i=d-b_i-b_n$ and the last shift is $2(d-b_n)$. Uniqueness of minimal resolutions gives left-right equivalence $N'=U N V_0^t$ with graded automorphisms of the same split module. This gives congruence: $C=U^{-1}V_0$ satisfies $CN=NC^t$; an invertible element of a finite-dimensional complex matrix algebra has a polynomial square root $R$ (interpolate a local square-root branch modulo each primary factor of its minimal polynomial). Then $R N R^t=CN$ and $N'=UR N(UR)^t$. After this change and scaling the last row and column, the odd blocks and Pfaffians agree. The two last columns now differ by a syzygy of the $G_i$, hence by $Nv$ by the same exact resolution, with $v_i$ of degree $b_n-b_i$. A graded elementary congruence adding this combination of old rows and columns to the last one finishes the proof.

## 5. A residue-free theorem over general fivefolds

Use the notation of §1, and the **full** section space $H^0(Y,A)$. Set $P_0=\omega_Y D$ so that $P_0|_X=\omega_X$. The following five cohomology vanishings suffice:

$$
\begin{array}{ll}
\text{(dual)}&H^1(Y,AP_0)=H^2(Y,TP_0)=H^3(Y,BP_0)=0,\\
\text{(direct)}&H^1(Y,T)=H^2(Y,B)=0.
\end{array}\tag{3}
$$

**Conclusion.** For every smooth such $X$, the marked Hodge germ of $c_2(K)$, or equivalently $t$, in $|D|$ is smooth, reduced and exactly the local Pfaffian branch, of codimension

$$\dim\operatorname{coker}\bigl(H^0(Y,A)\xrightarrow{\psi}H^0(Y,D)\bigr).$$

It has a local holomorphic lift to tuples and hence integral representatives of the kernel class. No section-ring generation, Jacobian duality, canonical-ring surjectivity or asymptotics are needed. If the equation base is tangent-surjective onto abstract deformations, the same statement holds on the marked abstract germ for $c_2(K)$; it suffices that $H^1(\mathcal O_Y)=H^1(T_Y|_X)=0$. A morphism from a smooth germ surjective onto the Zariski tangent of a Kuranishi germ forces the target smooth (compose with a minimal smooth embedding and use the submersion theorem). Ambient classes in this situation can be followed locally using a section back to the equation base.

**Proof.** For a line bundle $P_1$ on $Y$ the first three exact sequences of §2, tensored by $P_1$, give a composite

$$
\delta_{P_1}:H^0(Y,DP_1)\to H^1(Z_1P_1)\to H^2(Z_0P_1)\to H^2(X,G\otimes P_1|_X).
$$

For $P_1=\mathcal O_Y$ its kernel is exactly $\psi H^0(A)$ by (direct); for $P_1=P_0$ it is surjective by (dual). These are different directions of implication; the first arrow is not presumed surjective in the untwisted case.

Let $a_F\in H^1(X,\operatorname{End}F\otimes\Omega_X^1)$ be the Atiyah class and let $\kappa_{P_1}(u)\in H^1(T_X\otimes P_1|_X)$ be the twisted normal connecting class of $u|_X$. Then

$$\delta_{P_1}(u)=\pm\kappa_{P_1}(u)\mathbin{\lrcorner} a_F.\tag{4}$$

For clarity, form the square-zero thickening in the ring $\mathcal O_Y\oplus P_1\epsilon$, $\epsilon^2=0$, cut out by $f+\epsilon u$; its ideal over $X$ is $P_1|_X$ because $f$ is a nonzerodivisor. Its extension class is the twisted normal boundary: split it locally by vector fields lifting the normal value. Lift $u$ locally to skew $A_\alpha$ by $\psi$; $M+\epsilon A_\alpha$ has this Pfaffian and a free rank-two cokernel on the local thickening. Lift $A_\beta-A_\alpha$ to $U_{\alpha\beta}$ by $\phi$. Congruence by $1+\epsilon U_{\alpha\beta}$ identifies the local cokernels; the triple discrepancy is the image of $\check\partial U$ in $G\otimes P_1|_X$. This is precisely the composite boundary above. The obstruction for a vector bundle on a square-zero thickening is contraction of its Atiyah class by the extension class (equivalently, in locally split charts with gluing derivations $v_{\alpha\beta}$, the triple error for the lifted transition matrices is $g_{\alpha\beta}v_{\alpha\beta}(g_{\beta\gamma})g_{\gamma\alpha}$). This proves (4) for the twist as well as the ordinary variation; the determinant extends from $Y$, so the result is trace-free. See also [Huybrechts–Thomas, *Deformation-obstruction theory for complexes via Atiyah and Kodaira–Spencer classes*](https://link.springer.com/article/10.1007/s00208-009-0397-6).

By Serre duality and trace, the transpose of

$$\sigma:H^2(X,G)\longrightarrow H^3(X,\Omega_X^1),\quad e\longmapsto\operatorname{tr}(a_F e)$$

is contraction by $a_F$ followed by trace-free projection, from $H^1(T_X\otimes\omega_X)$ to $H^2(G\otimes\omega_X)$. By (4) the image contains $\operatorname{im}\delta_{P_0}$, which is everything. Hence $\sigma$ is injective. This is why incomplete coverage of $H^{3,1}$ by embedded or residue directions causes no problem here. Finally $\operatorname{ch}_2(F)=\operatorname{tr}(a_F^2)/2$ with the usual convention, so its contraction by the ordinary Kodaira–Spencer class is $\pm\sigma\delta_{\mathcal O_Y}(u)$, up to harmless nonzero normalizing factors. The determinant and ambient corrections are fixed. The entire first-order Hodge kernel is therefore $\psi H^0(A)$, containing $f$ by scaling. Apply the slice argument of §3. The proof concerns the full space of skew sections, not an arbitrary smaller jet-generating subsystem.

### 5.1 Concrete ranges

* Uniform entries in an ample line $H$ on **any** smooth projective fivefold: $A=H^{\oplus\binom n2}$, $T$ trivial, $B$ a sum of $H^{-1}$, $D=H^m$. (Dual) follows from Kodaira vanishing for $\omega_Y H^{m+1},\omega_Y H^m,\omega_Y H^{m-1}$; $H^2(B)=0$ by Serre–Kodaira. Thus the entire fixed-ambient germ theorem holds as soon as $h^1(\mathcal O_Y)=0$, without Fano or subcanonical assumptions. The semiregularity conclusion $\sigma$ injective already holds on irregular fivefolds.
* Split aligned powers $H^{b_i+b_j}$, every pair positive, $H$ ample. If all powers of $H$ have no intermediate cohomology, (3) holds also for unbalanced weights: use Serre duality for the dual conditions. This includes every smooth Fano fivefold (Kodaira for nonnegative powers and Serre–Kodaira for negative powers), and every product of projective spaces of total dimension five by Künneth. For a general fivefold the dual conditions automatically hold if $d>2b_i$ for every $i$, by Kodaira and $d+b_i-b_j>0$. In positive-individual-weight cases $H^2(B)=0$ automatically; the remaining direct condition is $H^1(T)=0$. If nonemptiness is wanted, global generation of all entry lines suffices by the same transversality argument as in §2.
* With intermediate vanishing for all powers, (1) gives (2) with $p(v)=h^0(Y,H^v)$: global sections are exact through the term $A$, and all later dual contributions from $T^*D^{-1},A^*D^{-1},D^{-2}$ vanish. For a product $Y=\prod\mathbb P^{e_i}$ of dimension five, every ample $D=\boxtimes\mathcal O(d_i)$ with all $d_i\ge2$ also gives $H^1(T_Y|_X)=0$. Indeed $H^1(T_Y)=0$ and $H^2(T_Y D^{-1})=0$: in a summand with tangent factor $\mathbb P^e$ all other negative factors contribute only in total degree $5-e$ if at all; for $e=3,4,5$ the required $H^{e-3}(T_{\mathbb P^e}(-d_i))$ vanishes by the Euler sequence. Thus these cases give the **abstract** germ theorem.
* A nonaligned Calabi–Yau example: $Y=\mathbb P^2\times\mathbb P^3$, $n=6$, weights $(1/2,1/2)$ five times and $(1/2,3/2)$ once. There are ten entries of degree $(1,1)$ and five of degree $(1,2)$; $D=(3,4)=-K_Y$. Smooth examples exist. Here $P_0$ is trivial, $T$ has differences $(0,0),(0,\pm1)$, and $B$ has strictly negative entries in both coordinates, so (3) holds by Künneth. In (1), $B$, $B^*D^{-1}$ and the three terms to their left are sums of strictly negative-in-both-coordinates line bundles, with no cohomology below degree five. Thus $H^0(T)\to H^0(A)$ is injective with image the kernel on sections of $\psi$. The **exact** codimension is

$$10\cdot35-(10\cdot12+5\cdot30)+(25+5\cdot4)=125.$$

The abstract base has dimension $349-8-15=326$ (no vector fields on $X$ since $K_X=0$, $h^{3,0}=0$, and the restricted ambient fields are the ambient fields). Thus the smooth marked germ has dimension $201$. This uses a rank-six skew presentation, not a three-equation split surface argument; compare the complete-intersection surface scope of [rStation 262](https://rstation.ai/problems/hodge_conjecture/papers/262). It does not require proving geometric noncoincidence with every other locus considered there.

### 5.2 Variational algebraicity without a smooth equation-base model

Under just (dual), $\sigma$ is injective. In any smooth projective algebraic family through $X$ over a smooth complex base, on the possibly singular marked germ preserving **both** $c_1(F)$ and $c_2(F)$ the bundle $F$ itself lifts locally analytically. The identical assertion holds for $K=F^*L$ using the same central trace-free Atiyah map, since dualizing and line twisting preserve its injectivity. If $h^{2,0}(X)=0$, preserving $c_2$ alone suffices. In particular this gives a variational assertion even for abstract families not covered by $|D|$.

Here are details of the all-order input. Apply [Pridham, *Semiregularity as a consequence of Goodwillie's theorem*, first theorem in the Introduction and Cor. 2.25](https://arxiv.org/html/1208.3111v4) to each small Artin extension in the completed period germ. For $p=1,2$ the relevant horizontal Chern characters remain filtered; hence the obstruction maps to zero by trace and by trace against $a_F$, respectively, in the corresponding truncated de Rham cohomologies. For a small extension with ideal $J$ killed by the maximal ideal, the maps from $H^{p+1}(X,\Omega_X^{p-1})\otimes J$ to those truncations are injective: on the central fibre use Hodge–de Rham degeneration and the last Hodge-graded subspace of the quotient by $F^p$, and use local freeness and arbitrary base change for filtered cohomology of the smooth projective family to include the $J$-part. The trace component first vanishes, then $\sigma$ kills only zero on the trace-free part. Thus every lift extends across the next step. A perfect lift of a vector bundle remains a vector bundle by the local flatness criterion or the minimal free complex at a local ring. To pass from a compatible formal lift to a local analytic one, twist sufficiently positively that the central bundle is generated with vanishing higher cohomology, lift a generating basis successively, and use the resulting formal section of a relative Quot space over the completed period germ. Analytic Artin approximation gives a convergent section through the given central quotient (in local equations, also introduce coefficients for membership in the finitely generated ideal of the period germ). Shrink by properness so the universal quotient is locally free, and untwist. Its fibrewise Chern classes are the marked flat classes; GAGA gives algebraic representatives on each projective fibre.

One determinant-free variant is useful when $h^{2,0}\ne0$. Put $\alpha=4c_2(F)-c_1(F)^2=c_2(\operatorname{End}F)$. On its marked Hodge germ $\alpha$ is represented integrally by second Chern classes of bundles, without requiring that the determinant of $F$ stay Hodge. In the preceding argument lift instead the $\operatorname{PGL}_2$-torsor of $F$. The obstruction to gluing across a small extension is in $H^2(G)\otimes J$ (lift local transition functions and take the triple discrepancy); on the associated rank-four bundle $\operatorname{End}F$ the obstruction is its image by $\operatorname{ad}$. The Atiyah class there is $\operatorname{ad}(a_F)$ and $\operatorname{tr}(\operatorname{ad}x\,\operatorname{ad}y)=4\operatorname{tr}(xy)$ for trace-free $x,y$. Pridham for $p=2$ applied to this associated bundle therefore kills $4\sigma$ of the torsor obstruction, so the torsor lifts at every step. The formal associated bundle suffices for Quot approximation; no analytic algebraization of a chosen torsor structure is needed. This proves the assertion for $\alpha$, not division of an integral cycle by four.

For a connected smooth projective family in the sense of a smooth projective morphism over a connected smooth algebraic base, local fibrewise algebraicity of a flat integral marking on a nonempty analytic open propagates to every fibre. Indeed use pairs of relative Chow or Hilbert schemes of the given dimension to encode differences of integral effective cycles. On each connected component the cycle class is locally constant in the pulled-back local system. The matching components have proper closed images; by countability and Baire one dominates, hence surjects, onto the irreducible base. The same argument with common denominators gives rational propagation. This does not by itself pass through arbitrary different components of a reducible Hodge base.

## 6. The germ of a Hodge tensor on a diagonal power

There is a further consequence not requiring a new residue computation. In $\mathbb P^5$ let $U=H^4_{\rm prim}(X,\mathbb Q)$, $W=t^\perp\cap U$, $r=\dim W\ge3$. All nonmoving Künneth pieces are constant Tate. For fixed $Y$ the same proof works with $U=H^4(Y)^\perp$ on $X$ and the other pieces constant Hodge structures, not necessarily Tate, by weak and hard Lefschetz. Let $\lambda$ be a rational Hodge class on $X^k$ invariant by $\operatorname{SO}(W)$ acting trivially on the other factors. Vary the **one** fibre simultaneously in all $k$ slots. This includes every Hodge class at a very general tuple whenever the connected monodromy on $W$ has been shown to be $\operatorname{SO}(W)$: very-general Hodge classes persist locally, their rational span is a sub-local system of type $(p,p)$ with finite monodromy by polarization and an invariant lattice, hence connected monodromy fixes it.

* If $\lambda$ is invariant by $\operatorname{SO}(U)$, the full base is its Hodge germ.
* Otherwise its entire marked scheme-theoretic Hodge germ is exactly that of $t$ whenever the latter is the smooth germ proved above, for **every $k$**.

Indeed along the $t$-germ the moving Hodge circle is contained in $\operatorname{SO}(W_\mathbb R)$, and the fixed part of the Hodge circle already fixes $\lambda$ since it does at the centre after cancelling the moving action. Likewise on the full base for an $\operatorname{SO}(U)$-invariant. The infinitesimal stabilizer of $\lambda$ in $\mathfrak{so}(U_\mathbb C)$ contains $\mathfrak{so}(W_\mathbb C)$, and the quotient of these two orthogonal Lie algebras is the irreducible standard $W_\mathbb C$ via $A\mapsto At$. Thus the stabilizer is exactly $\mathfrak{so}(W_\mathbb C)$ unless $\lambda$ is invariant under the connected larger group. The $(-1,1)$ infinitesimal period operator is an element of $\mathfrak{so}(U_\mathbb C)$ by polarization and acts on tensor powers by derivation. It kills $\lambda$ precisely when it kills $t$ in the second case. Inclusion of the smooth $t$-germ and equality of tangents now give equality of analytic ideals by the same independent-equations argument as before. Thus simultaneous marked germs of any collection of such tensors have the same dichotomy. This is not a statement about independently varying the factors.

In $\mathbb P^5$ for $k<r$, orthogonal invariant theory now gives rational variational algebraicity for every such tensor on its **own** full germ: use the fixed Tate classes, $t$ and the projected inverse pairing on $W$ in the second case, and only the ambient classes and inverse pairing on $U$ in the first. The latter distinction matters because a presentation need not persist on the full base. These pairings are rational cycles by subtracting the ambient pieces and where appropriate $t\otimes t/t^2$ from the diagonal. Any separate integral saturation theorem can be used with the same distinction of the two stabilizers; integral representatives of $H^6$ must not be presumed. For $k\ge r$ the germ dichotomy persists, but it does not algebraize an orthogonal volume tensor.

## Literature boundary

[220](https://rstation.ai/problems/hodge_conjecture/papers/220) already asserts the positive-weight hypersurface germ, the Gorenstein calculation, semiregularity of regular zero surfaces and very-general rational Hodge rank. Its claim ledger does not assert global uniqueness of presentations. [221](https://rstation.ai/problems/hodge_conjecture/papers/221) considers projective complete intersections, including variation of auxiliary equations. [Kloosterman](https://arxiv.org/abs/2104.14845) treats complete-intersection cycles; [Beauville, *Determinantal hypersurfaces*](https://arxiv.org/abs/math/9910030) treats presentations, ACM bundles and the linear fourfold case. [rStation 212](https://rstation.ai/problems/hodge_conjecture/papers/212) concerns reconstructing Pfaffian sections of higher-dimensional cubics, not the matrix-congruence argument in §4. [262](https://rstation.ai/problems/hodge_conjecture/papers/262) treats toric complete-intersection surface loci. The fixed-fivefold argument here uses the obstruction map a second time with the adjunction twist; it does not depend on a residue-surjectivity theorem on that fivefold. Neither the extra results nor these literature comparisons constitute a claim of external priority.
