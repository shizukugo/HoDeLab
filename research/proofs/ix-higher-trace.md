# IX.73 · Algebraizing an adjusted character by higher obstruction traces

**Independent checks:** [IX.73a, §§1–5](../reviews/ix-higher-trace-audit.md) for the analytic argument, integral character refinement and invariant variant; [IX.73b, §§1–2](../reviews/ix-one-excess-audit.md) for the fourfold rank criterion. In §3 the scalar Serre-form argument for fixed vectors requires a preserved trivialization of the canonical bundle. The vector-valued cone criterion does not.
Everything below concerns smooth complex projective fibres and rational classes. The method is local analytic; it does not require a comparison of virtual fundamental classes. We use the trace pairing on the **whole** derived endomorphism complex, not a claim that a numerically computed character has a simple representative.

## 1. A criterion on a single fibre

Let $X_0$ be smooth projective of dimension $m$, $E$ a perfect complex, and $B$ a rational divisor class on $X_0$. Set $w=e^B\operatorname{ch}(E)$. Consider the following cone of complex vectors $a\in\operatorname{Ext}^2(E,E)$:

$$
 \operatorname{tr}(a^j\operatorname{At}(E)^p)=0\quad\text{in }H^{p+2j}(X_0,\Omega^p_{X_0}),
 \qquad j\ge1,\quad p\ge0,\quad p+2j\le m. \tag{1}
$$

The powers use Yoneda composition and exterior multiplication in the cotangent slots. Scalar normalizations of the Atiyah class do not matter. In the trace one can put the $a$'s anywhere, since the Atiyah class is natural for derived maps (or use the commutator calculation below). For $j=1$ these are the usual semiregularity components. For $j>1$ they test a possible obstruction vector, **not** arbitrary mixed products of different obstruction vectors.

**Theorem.** If the cone (1) is zero, then in any smooth projective deformation of $X_0$, on all sufficiently close fibres where parallel transport of $w$ is Hodge, its parallel transport is algebraic. No Hodge condition on $B$ separately on the other fibres is needed. In fact on each such fibre there is a smooth bounded graded bundle of the same underlying topological type as a resolution of $E$, with a Dolbeault superconnection whose square is the prescribed scalar $-(2\pi/i)B^{0,2}$ in the normalization below. If $B=0$ one gets an actual object of the ordinary derived category there. This statement does not require vanishing of negative Exts, simplicity, a prescribed stability condition, or smoothness of the Hodge locus.

A **smooth projective deformation** here may be taken over a small ball in a complex manifold, and the Hodge condition imposed on any subset. The argument equally uses just a smooth local family of integrable complex structures with Kähler metrics varying smoothly and projective fibres at the points in question. In a connected smooth algebraic family with a global flat Hodge class, algebraicity of the class in an analytic neighbourhood suffices on the entire irreducible base: countably many relative Chow spaces for finite rational combinations of cycles suffice, equality to the prescribed class persists on each connected component by constancy of cycle classes, and proper images are closed. One of these images is the entire base by Baire. For a sum of degrees use the argument in each degree separately. This last observation is not needed for the K3 transport below.

### Analytic construction and gauge

Use a bounded holomorphic vector bundle resolution $V^\bullet$ with differential $d$, available on the smooth projective $X_0$, and write $A_0=\bar\partial_{V}+d$ on its Dolbeault resolution with the total grading. Use the standard super tensor sign. In a differentiable trivialization carry the graded smooth bundle along; identify the bundles of $(0,q)$ forms smoothly, by the type projections and their exterior powers. Let $b$ be a fixed smooth closed representative of $B$ of type $(1,1)$ at zero. Let $A_t^0$ be any smooth extension of $A_0$ as a degree-one Dolbeault superconnection, e.g. take the $(0,1)$ projection of a grading-preserving ordinary connection and keep the smooth $d$. Such an operator acts by the graded Leibniz rule over $\bar\partial_t$; differences are endomorphism-valued $(0,*)$ forms. Put $\lambda=i/(2\pi)$. For $A=A_t^0+u$ write

$$
 K=\lambda A^2+b_t^{0,2}I.
$$

This is a tensor of total degree two in the Dolbeault endomorphism complex. It satisfies $[A,K]=0$ by the Bianchi identity and closedness of $b$. On this fixed complex at zero put $D=[A_0,-]$, with a fixed Hermitian adjoint $D^*$. This elliptic complex computes $\operatorname{Ext}^*(E,E)$: its symbol is the Dolbeault symbol on finitely many graded summands. We solve

$$ D^*K=0,\qquad u\in\operatorname{im}D^* \text{ in degree one}. \tag{2} $$

For detail, use Sobolev $H^s$ for $u$ with integral $s>m+3$ and $H^{s-2}$ for (2). The images of $D^*$ in these spaces are the closed coexact summands by elliptic Hodge theory. The derivative in $u$ at zero is $\lambda D^*D$ on the coexact summand, an isomorphism with inverse the Green operator divided by $\lambda$. The products are smooth in these norms. The implicit function theorem gives a small solution $u_t\to0$ for all nearby $t$. It is smooth in the fibre variables: append $DD^*u=0$ to the left side of (2) by addition. The resulting second-order operator in $u$ has smooth leading coefficients close to the elliptic central ones, with nonlinear terms of order at most one, so ordinary elliptic bootstrapping applies. We have not yet assumed integrability.

If $K_t\ne0$ along a sequence of Hodge points tending to zero, divide by $\epsilon_t=\|K_t\|_{H^{s-1}}\to0$. The normalized tensors tend along a subsequence in $H^{s-1}$ to a **nonzero** harmonic representative $a$. Indeed $D^*(K_t/\epsilon_t)=0$ and $D(K_t/\epsilon_t)\to0$ in $H^{s-2}$ by $[A_t,K_t]=0$ and convergence of the coefficients in the operator norm from $H^{s-1}$ to $H^{s-2}$. The central elliptic estimate on the perpendicular to the harmonic space bounds the $H^{s-1}$ norm there by a constant times these two differential norms. The remaining space is finite dimensional. No holomorphic dependence of the gauge on the base or choice of a first nonzero Taylor term is needed.

### The higher trace calculation

Complete $A_t$ to the de Rham superconnection $\mathbb A_t=A_t+\nabla_t^{1,0}$, using a grading-preserving ordinary $(1,0)$ connection smooth in $t$. Split the adjusted total curvature by **holomorphic form degree**:

$$
 \lambda\mathbb A_t^2+bI=K_t+H_t+R_t,\qquad \deg_{\rm hol}=0,1,2\quad\text{respectively}.
$$

All have total degree two. The de Rham form

$$
 \frac{1}{l!}\operatorname{str}\bigl((K_t+H_t+R_t)^l\bigr)
$$

is closed of ordinary degree $2l$ and represents $w_l$. Here $w_l$ denotes the degree-$2l$ component, not the $l$th power of $w$. Indeed the trace discards all nonzero internal degrees; closedness follows by the Bianchi identity. Differentiating along an affine path of superconnections gives the differential of the corresponding trace with one curvature replaced by the connection derivative, times $\lambda/(l-1)!$. At an ordinary grading-preserving connection this is just the alternating sum of Chern–Weil forms times $e^b$ in degree $2l$. This proves the needed de Rham assertion directly, including for a nonintegrable $A_t$.

Take $l=p+j$ with $j,p$ as in (1). Terms of holomorphic degree $p$ must contain **at least** $j$ copies of $K_t$, and equality requires no $R_t$ and exactly $p$ copies of $H_t$. In the $(p,p+2j)$ component divide by $\epsilon_t^j$. In the limit this gives the trace of the sum of all words with $j$ copies of $a$ and $p$ of $H_0$, divided by $(p+j)!$. At zero $[A_0,H_0]=0$ by $A_0^2=0$ and $\bar\partial b^{1,1}=0$ there (at zero $b$ is purely $(1,1)$). In this coefficient complex $H_0$ represents a nonzero conventional scalar times the Atiyah class plus $B I$: a connection splits the graded first jet sequence smoothly, and the commutator with $\bar\partial_V+d$ measures both the Dolbeault and the differential errors of this splitting. Moreover

$$
 [H_0,a]=\lambda[A_0,[\nabla_0^{1,0},a]]
$$

by the super Jacobi identity since $Da=0$; the inner commutator is tensorial. Thus all the words give the same trace in Dolbeault cohomology, and the limit represents $\operatorname{tr}(a^j H_0^p)/(j!p!)$. In particular the limit is $\bar\partial$-closed.

The harmonic projection of the component before passage to the limit is zero: the Kähler harmonic representative of the whole de Rham class has pure type $(l,l)$ and harmonic projection preserves type. The projections vary continuously, by elliptic theory and local constancy of Hodge numbers in a smooth projective family. Passing to the limit shows $\operatorname{tr}(a^j H_0^p)=0$. Inducting in $p$ for each $j$ removes the scalar $B$; the equations are triangular with nonzero diagonal. This proves (1), contrary to $a\ne0$. Hence at all sufficiently close Hodge points $K_t=0$. In dimension four the only test beyond ordinary semiregularity is simply $\operatorname{tr}(a^2)=0$.

### Getting rational cycles, including the rank-zero case

Fix such a fibre. Choose a positive integer $n$ with $nB$ integral and a smooth complex line with a connection satisfying $\lambda F=n b$ (choose an integral lift, and correct any representative by a one-form). On $V^{\otimes n}$ the scalar Dolbeault curvature is $-n b^{0,2}/\lambda$; tensor with this line. The result is an integrable bounded Dolbeault superconnection. The cyclic permutation $c$ of the $n$ factors, with all grading signs included, commutes with this operator. Split into its eigensummands as smooth graded bundles with integrable superconnection. Each gives an object in $D^b_{\mathrm{coh}}$ with ordinary de Rham Chern character equal to its alternating smooth Chern character; see [Bondal–Rosly, Theorem 3.7 and §4.8](https://arxiv.org/pdf/2211.11112). One can see the comparison on projective fibres by representing the corresponding analytic complex by a bounded holomorphic vector-bundle complex using GAGA and resolution, and comparing the two models in the homotopy category of superconnections. Modulo positive-degree forms a homotopy equivalence induces a homotopy equivalence of smooth complexes, so their alternating topological classes agree. In particular the individual Chern characters are algebraic over $\mathbf Q$.

Weight each summand's character by its eigenvalue and add. This gives

$$
 e^{nB}\sum_{k\ge0} n^k\operatorname{ch}_k(V)=\sum_{l\ge0} n^l w_l. \tag{3}
$$

Indeed on a grading-preserving ordinary connection the cyclic supertrace of $T^{\otimes n}$ is $\operatorname{str}(T^n)$ for an even degree-preserving operator $T$: one contracts round the cycle, with total sign $(-1)^q$ for the internal block of parity $q$. Take $T$ the exponential of normalized ordinary curvature. This is the cyclic description of an Adams operation, not division by the rank or taking an $n$th root of a cohomology class. Take normalized field trace of the coefficients in the cyclotomic field, then divide degree by degree by $n^l$. The right side was rational. Thus the rational classes $w_l$ are algebraic, even if $\operatorname{rk}E=0$ and even if the ordinary tensor-power Chern character by itself would vanish. This finishes the proof.

## 2. K3 pairs: one more obstruction dimension

Use the sign and Mukai conventions of [IX.68](ix-semireg-seed.md) and its [independent audit §1](../reviews/ix-semireg-seed-ref.md). On $X\times Y$ for projective K3s, write $M$ for the tensor $v(E)$ with the first index raised using the Mukai pairing $Q((r,d,s),(r',d',s'))=dd'-rs'-sr'$. Suppose the period multiplier is $c>0$, so $M^\dagger M$ acts by $c$ there. Put

$$
 e=\dim_{\mathbf C}\ker(M^\dagger M-cI),\quad h=46-e.
$$

**Corollary.** If $\operatorname{ext}^2(E,E)\le h+1$, then the transport in §1 works. For a gluable simple perfect complex the hypothesis is equivalently

$$
 \chi(E,E)+2\operatorname{ext}^1(E,E)\le 49-e. \tag{4}
$$

No simplicity or gluability is needed if one uses the actual dimension of second Ext. Algebraic exponential adjustments and independent Fourier–Mukai equivalences preserve the numerical test (the exponential is a change to the tensor, not an assertion that there is a line of fractional Chern class).

**Proof.** Let $L$ be the image of evaluation $HH^2\to\operatorname{Ext}^2(E,E)$. Its orthogonal for the Serre pairing is the kernel of the degree-two semiregularity morphism. Indeed the boundary-to-bulk trace is adjoint to evaluation after trivializing the canonical bundle; see [Perry, Lemmas 3.6–3.7](https://arxiv.org/html/2004.03163v3#S3.Thmtheorem7). Its kernel is the common kernel of the $j=1$ components in (1): [Perry, Remark 2.5](https://arxiv.org/html/2604.00511v2#S2.Thmtheorem5) and [Buchweitz–Flenner, §§6.1–6.3, Proposition 6.2.1](https://arxiv.org/pdf/math/0606730). The Todd modification is invertible and does not affect this kernel. The cap composite has rank $h$ by IX.68 §1; equivalently the pairing on $L$ has rank $h$. In particular $\dim L\ge h$. If the ambient dimension is $h$ then $L$ is the whole space. If the ambient dimension is $h+1$, then $L$ cannot have dimension $h+1$ by nondegeneracy of the full Serre pairing. Hence $L$ has dimension $h$, is nondegenerate, and $L^\perp$ is a **nondegenerate line**. For this fourfold the Serre square of any $a$ is obtained by pairing $\operatorname{tr}(a^2)\in H^4(\mathcal O)$ against a nowhere-zero four-form. The $j=2$ test kills that line. The conversion to (4) is Serre duality. This is a use of a quadratic equation on a single vector; arbitrary higher-dimensional residual spaces need not be anisotropic over $\mathbf C$.

**Application to the rank-21 bridge.** A distinct possible numerical target, not covered by full semiregularity, is

$$
 e=21,\qquad c=2,\qquad \chi+2\operatorname{ext}^1=28. \tag{5}
$$

Suppose such a **simple gluable object exists**. Suppose further that in actual ordinary $H^2$ slots, after independent equivalences and rational divisor adjustments, the $21$-space is nondegenerate of signature $(2,19)$, contains the source period, and maps to ordinary $H^2$; require the two orthogonal positive lines to give ample polarizations up to sign and chamber changes. Along its period graph the entire adjusted character stays Hodge: the scaled adjoint identifies the period planes and their perpendicular spaces, and the extra Mukai slots are type $(1,1)$ for the Mukai structure. Use §1 in local polarized K3 families, and factor out the fixed invertible algebraic Todd factors. Then every specified multiplier-two Hodge similarity out of a $T$ embedding isometrically into that $21$-space is algebraic, by the rational approximation, Witt and Buskin argument of IX.68 §1. In particular a source form $U^2\perp(-I_{16})\perp\langle-2\rangle$ would cover the degree-two target. Its double would cover the quartic source instead. Either gives conjugation of an already algebraic quartic cubic-field action whenever that pair of periods is related by the similarity. This is **not** a construction of (5).

For perspective the actual graph ideal of IX.68 has $(e,\chi,\operatorname{ext}^1)=(16,32,0)$. It satisfies the stronger injective criterion. The conclusion for the one-step rank-fifteen transport can also be obtained from §1 directly, without needing an algebraic smoothness theorem for the stack of twisted complexes. Formula (5), in contrast, allows a complex with a nonzero kernel of semiregularity. A numerical $K$-class alone supplies none of the analytic input.

## 3. An invariant variant

If a finite group acts on the entire smooth family, with an equivariant bundle complex at the centre and invariant $B$, it suffices that (1) have no nonzero **fixed** vector. Choose equivariant smooth trivializations by an invariant horizontal distribution, average the initial metric, connections and $b$, and solve (2) by its unique small solution. The normalized sequence then has invariant harmonic limit. This statement needs a genuine equivariant model of the complex and a fibre-preserving action; a central symmetry disappearing transversely to its fixed period locus does not give the improvement. The cyclic summands in (3) do not require a linearization of the line by this group. If also the group preserves the volume on a fourfold the Serre pairing on fixed vectors is nondegenerate by averaging, allowing the same rank-plus-one test on the invariant block using the rank of the restricted pairing on the fixed evaluation image. No such finite group is postulated for the desired degree-two/quartic pair.
