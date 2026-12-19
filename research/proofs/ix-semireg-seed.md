# IX.68 · A glued semiregular kernel, moving its point vectors, and a multiplier-two bridge

Independent check of the graph ideal, arithmetic and conditional implication: [Mukai audit §§1–6](../reviews/ix-semireg-seed-ref.md). The global conclusions use the indicated semiregularity theorem as an external input. No existence is inferred from the numerical criterion in §6.
All surfaces are smooth projective complex K3s. Cohomology is rational unless a lattice or another field is indicated. A similarity of multiplier $c$ multiplies the intersection pairing by $c$. Put $T(S)=\mathrm{NS}(S)_{\mathbf Q}^{\perp}\subset H^2(S,\mathbf Q)$.

**Result.** I obtain an actual simple rigid semiregular kernel, and after two independent Fourier–Mukai transforms an actual *normalized rank-15 middle block* of multiplier two, with negative-definite seven-dimensional kernel. This is not rank 22. The movable part of the original **Mukai** tensor has signature $(4,12)$. Varying the two point vectors before deforming gives the following consequence:

> Let $S,S'$ be projective K3s, $N=\mathrm{NS}(S)_{\mathbf Q}$, $d=\det N$ modulo squares (no extra sign). Every specified Hodge similarity $T(S)\to T(S')$ of multiplier in $2\mathbf Q^{\times2}$ is algebraic if
> 
> * $\rho(S)\ge9$, or
> * $\rho(S)=8$ and $c_p(N)=1$ for every prime $p$ where $d\in\mathbf Q_p^{\times2}$. Here $c_p(\langle a_i\rangle)=\prod_{i<j}(a_i,a_j)_p$ is the Hasse invariant.

No assumption on endomorphism fields is made. This is a statement about a mixed correspondence, not about all Hodge endomorphisms. In particular **it does not reach the Picard-one degree-two target**. Section 6 proves the proposed full numerical seed test (including transport) conditionally on the existence of the full object; the extra condition on the residual block is automatic.

The central cycle is related to [rStation 86 v2, §§2–3, especially Remark 3.3](https://rstation.ai/problems/hodge_conjecture/papers/86/v2): its cyclic-quartic limit is a pair of graphs. The arithmetic comparison is with [rStation 87 v1, §§3–4](https://rstation.ai/problems/hodge_conjecture/papers/87/v1), which uses the ordinary symplectic quotient criterion. Neither note is needed as a theorem. Here the key points are the **ideal of the scheme-theoretic union**, not just the two graph classes, and the freedom to prescribe a positive binary complement using **untwisted integral equivalences on the seed** followed by rational normalization. The arithmetic condition here is $\langle-1\rangle^8\hookrightarrow U\oplus N$, not $\langle-1\rangle^8\hookrightarrow N$.

## 1. Cap rank and local transport

Write $p=[\mathrm{pt}]$, $\widetilde H=H^0\oplus H^2\oplus H^4$, $Q((a,x,b),(a',x',b'))=x x'-ab'-ba'$. Denote $H^0\oplus H^4$ by $U$. Regard $v(K)=\operatorname{ch}(K)(1+p_X)(1+p_Y)$ as a map $M:\widetilde H(X)\to\widetilde H(Y)$ by raising the first index with $Q$. Then
\[
 \chi(K,K)=\operatorname{tr}(M^\dagger M)
\]
by Riemann–Roch, using the product of the two negative Mukai pairings. Applying equivalences with cohomological operators $P_X,P_Y$ **to the two factors of the object** gives $P_YMP_X^{-1}$ by GRR and Künneth. This convention is not the usual operator of the kernel itself. Multiplying the tensor by exponentials of divisor classes on the factors also acts by such a pair of isometries.

Suppose $M$ has nonzero period action of squared ratio $c>0$. The composite
\[
 HH^2(X\times Y)\xrightarrow{\rm ev_K}\operatorname{Ext}^2(K,K)\xrightarrow{\sigma_K}HH_{-2}(X\times Y)
\]
has rank
\[
 46-\dim_{\mathbf C}\ker(M^\dagger M-cI). \tag{1}
\]
Here $\sigma$ is categorical semiregularity. In fact the composite is cap action on the Hochschild Chern character: [Perry, §3.2 and Lemma 4.4](https://arxiv.org/html/2004.03163v3#S4.Thmtheorem4), applied to the identity of $K$; compare [Perry, §2.1](https://arxiv.org/html/2604.00511v2#S2.SS1). Under ordinary homological HKR this character is $\operatorname{ch}(K)$ ([Căldăraru, Thm. 4.5](https://arxiv.org/pdf/math/0308080#page=16)); under the module-compatible HKR it is $v(K)$ and the action is contraction ([Calaque–Rossi–Van den Bergh, Thm. 1.4, (1.8)](https://arxiv.org/html/0904.4890v3#S1.ThmThm4)). For clarity, use periods $z_i$ with $z_i\bar z_i=p_i$, phasing $Mz_X=\sqrt c\,z_Y$. Then $M^\dagger z_Y=\sqrt c\,z_X$. Each factor's degree-two input is identified by action on $z_i$ with $D_i=\langle z_i,\bar z_i\rangle^\perp\subset\widetilde H_{i,\mathbf C}$, dimension 22. The input $x$ sends $u\in D_i$ to $-Q(x,u)\bar z_i$ and kills $\bar z_i$. For ordinary deformations this follows by differentiating $z_i u=0$ on $H^{1,1}$; multiplication by $\bar z_i$ sends $z_i,1$ to $p_i,\bar z_i$, and inverse-volume contraction sends $z_i,p_i$ to $1,\bar z_i$. There are no degree-one cross inputs. Contracting the period terms $\sqrt c(\bar z_X\otimes z_Y+z_X\otimes\bar z_Y)$ and the remaining $D_X\otimes D_Y$ term gives exactly $Mx=\sqrt c\,y$, $M^\dagger y=\sqrt c\,x$ for the kernel. Remove the two period dimensions from the full eigenspace and subtract from 44. This proves (1) without assuming that evaluation has the rank of its composite. In particular equality of (1) with $\operatorname{ext}^2(K,K)$ implies semiregularity. The dimension in (1) is unchanged by algebraic $B$-field normalizations or the independent equivalences above.

Here is the local-to-arbitrary-period argument used below. Suppose a gluable semiregular perfect complex $E$ on $X\times Y$ (gluable means $\operatorname{Ext}^{<0}=0$) has an adjustment $v^*=e^{B_X+B_Y}v(E)$ with $B_i$ rational algebraic classes. Suppose there are nondegenerate rational $W_X\subset H^2(X),W_Y\subset H^2(Y)$ of signature $(2,k)$ containing the respective periods, with $W_i^\perp$ in ordinary $H^2$ containing ample classes. Require that the adjusted tensor has orthogonal blocks
\[
       A:W_X\xrightarrow{\sim}W_Y,\quad A^\dagger A=2I,
       \qquad W_X^{\perp,\widetilde H}\longrightarrow W_Y^{\perp,\widetilde H}. \tag{2}
\]
Then **every** specified multiplier-two Hodge similarity out of a $T(S)$ admitting a rational isometric embedding into $W_X$ is algebraic.

Indeed take polarized local algebraic charts at the two seed surfaces, with primitive ample classes in $W_i^\perp$. One may take the smooth Hilbert atlases with frames of the complete embedding linear systems of a sufficiently high power. By polarized local Torelli the local period maps are submersive onto open pieces of the corresponding polarized domains (a basis lifts locally by base change). For the K3 inputs here and below see [Huybrechts, *Lectures on K3 Surfaces*, Chs. 5–6, especially 6.2.8 and §§6.3–4; Thm. 7.4.1; Cor. 8.2.11](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). Keep bases of $W_i^\perp$ of type $(1,1)$ and the tensor of $A$ (extended by zero) Hodge. Locally the period conditions are precisely
\[
     [z]\in\mathcal D(W_X),\qquad [z_Y]=[Az],
\]
where $\mathcal D$ denotes the positive isotropic period lines. Indeed the similarity also takes perpendiculars to perpendiculars. All the complementary Mukai directions in (2) are then of Mukai type $(1,1)$, so $e^{B_X+B_Y}\operatorname{ch}(E)$ transported **as a single flat class** stays Hodge in every degree. No requirement that the two $B_i$ separately stay Hodge is imposed.

For an algebraic base with sections, include this last tuple of classes too and clear denominators in a direct sum of Tate-twisted integral variations. [Cattani–Deligne–Kaplan, Thm. 1.1](https://arxiv.org/html/alg-geom/9402009v1) gives the algebraic incidence space of the bounded-norm Hodge tuples, finite over the initial charts, with the chosen tuple retained. Its reduced germ at this tuple is the smooth period graph just described, times frame directions. Restrict to a smooth irreducible open through the tuple. Apply [Perry, Thm. 1.1](https://arxiv.org/html/2604.00511v2#S1.Thmtheorem1) to the product family and $B_X+B_Y$. Its hypotheses are gluable semiregularity of the *actual* complex, algebraicity of the rational adjustment on the central fibre, and the global Hodge section just constructed. It gives a twisted perfect deformation étale locally and algebraicity of the adjusted class; hence of $v^*$ by the point factors. In particular this holds on an analytic open of the graph, since an étale neighbourhood has local analytic sections. No assertion about polystability, deformation of a subobject, or untwisted deformation in all directions is needed.

To reach a given $\psi:T(S)\to T(S')$, choose a rational isometric embedding $j:T(S)\hookrightarrow W_X$. The rational orthogonal group of $W_X$ is dense in the real one: express any real isometry as a product of reflections by Cartan–Dieudonné and approximate their nonisotropic vectors rationally. The real group acts transitively on oriented positive two-planes. Thus postcompose $j$ with a rational isometry putting $jH^{2,0}(S)$ **inside** the available open. At this period the new first surface has transcendental space exactly $jT(S)$, since its orthogonal complement is rational of type $(1,1)$ and $jT(S)$ contains no rational $(1,1)$ vector. The second has transcendental space $AjT(S)$. The maps $j$ and $Aj\psi^{-1}$ are rational Hodge isometries from the desired surfaces to the new ones. Each extends over ordinary $H^2$ by Witt cancellation on the divisor spaces, so [Buskin, Thm. 1.1](https://arxiv.org/html/1510.02852v3#S1.Thmtheorem1) makes them algebraic. Compose with the middle class of $v^*$ and the transpose of the second isometry. This gives exactly $\psi$ on $T$, not just some similarity. K3 degree projectors are algebraic using points and the diagonal, and the divisor projector is algebraic by dual bases, so we may remove all other blocks. A rational rescaling deals with the full square class. This density argument chooses a rational embedding for each individual period; it is not a specialization from a dense set of unrelated cycles.

## 2. The central object

Take $S:\ u^4+f_4(x,y,z)=0$ for a smooth plane quartic, $g(u)=iu$, $H$ the hyperplane class. Let
\[
 Z=\Delta\cup\Gamma_g\subset S\times S,\qquad K=I_Z.
\]
The graphs meet along the smooth fixed curve $C=(u=0)\in|H|$. In adapted coordinates $(s,t),(s',t')$, $g(s,t)=(s,it)$, the union has regular equations $s'-s,(t'-t)(t'-it)$. This gives a codimension-two lci and $K$ is perfect. It is simple since rank one with double dual $\mathcal O$, and gluable since a sheaf.

In fact $\operatorname{Ext}^1(K,K)=0$. Locally the two-generator resolution gives $\mathcal Hom(K,K)=\mathcal O$, $\mathcal Ext^1(K,K)=i_*N_{Z/(S\times S)}$: the connecting map from $\mathcal Hom(K,\mathcal O_Z)$ is an isomorphism since $\mathcal Ext^1(K,\mathcal O)\to\mathcal Ext^1(K,\mathcal O_Z)$ is an isomorphism in that resolution. On each graph the map of conormals from the union to the component has local diagonal entries $1$ and a unit times $t$. Inverting the dual map thus embeds the restricted normal bundle of $Z$ into $T_S(C)$. But $T_S(C)\simeq\Omega^1_S(1)$ has no sections: use the Euler sequence restricted from $\mathbf P^3$, then the conormal sequence with $H^1(\mathcal O_S(-3))=0$. A section on the reduced union vanishing on both graphs is zero. Now use $H^1(\mathcal O_{S\times S})=0$ and local-to-global Ext.

There is an exact sequence $0\to\Gamma_{g*}\mathcal O_S(-H)\to\mathcal O_Z\to\mathcal O_\Delta\to0$, not a direct sum. GRR gives $v(\Gamma_{g*}L)=\Gamma_{g*}\exp(c_1(L))$, as the Todd factors cancel. Thus with $B=1+g_*$ on $H^2$,
\[
 v(K)=1-p_X-p_Y-B+H\otimes p_Y+p_X\otimes H-p_Xp_Y,
\qquad M(a,x,b)=(a-b,-aH-Bx,a+Hx+b). \tag{3}
\]

For the integral lattice calculation, $\pi:S\to D=S/g^2$ is the double cover of the smooth degree-two del Pezzo double plane, and $H=\pi^*h$ with $h=-K_D$. Write $J=H^2(D,\mathbf Z)=I_{1,7}$, $h^2=2$ and $h$ characteristic, by the plane blowup description ($h=3l-\sum e_i$; see [the del Pezzo classification, Thm. 2.1](https://arxiv.org/html/2312.14722v2#S2.Thmtheorem1)). The invariant lattice in $H^2(S,\mathbf Z)$ under $g^2$ is $\pi^*J=J(2)$. Rationally use quotient transfer, so invariant integral classes are divisor classes. An invariant line bundle is linearizable, by rescaling the lift to square to one. Its character on the connected ramification curve is constant, and can be made trivial by the sign character. It descends: at a branch point average a local frame with its translate, obtaining a nonvanishing invariant frame there; off the branch use free descent. This proves integral equality. On this lattice $g_*$ fixes $H$ and is minus one orthogonal to $H$, by quotient transfer for $S/g=\mathbf P^2$. On the orthogonal fourteen-space $g_*^2=-1$, so $B^\dagger B=2I$ there.

On $U\oplus\mathbf Q H$ in coordinates $(a,xH,b)$ the matrix of $M$ is
\[
 \begin{pmatrix}1&0&-1\\-1&-2&0\\1&4&1\end{pmatrix}.
\]
It is $Q$-self-adjoint, kills $\nu=(-2,H,-2)$, and its square minus $2I$ is the column $(-2,1,-2)^t$ times $(1,2,1)$. The remaining seven-space in $\pi^*J_{\mathbf Q}$ perpendicular to $H$ is killed. Hence with $D_0$ the integral kernel of $M$, $R=D_{0,\mathbf Q}^\perp$,
\[
   \ker M=\ker M^\dagger=D_{0,\mathbf Q},\qquad M^\dagger M=MM^\dagger=2\operatorname{pr}_{R}.
   \tag{4}
\]
The kernel lattice is primitive and consists precisely of
\[
    (-(h,x),\pi^*x,-(h,x)),\qquad x\in J.
\]
Half its pairing is $(x,y)-(h,x)(h,y)$ on $J$. This form is negative definite, even by characteristicity, and unimodular by the determinant lemma ($1-h^2=-1$). Thus $D_0\simeq E_8(-2)$ by the rank-eight even unimodular classification. Rationally one can dispense with the classification: half the pairing is $h^\perp\oplus\langle-2\rangle$; adding $\langle2\rangle$ yields $I_{1,7}\oplus\langle-2\rangle\simeq\langle-1\rangle^8\oplus\langle2\rangle$ since $\langle1,-2\rangle\simeq\langle-1,2\rangle$. Cancel and use $\langle-2,-2\rangle\simeq\langle-1,-1\rangle$. Consequently
\[
 D_{0,\mathbf Q}\simeq\langle-1\rangle^8,\qquad R\simeq 4U\oplus\langle-1\rangle^8,
 \quad\operatorname{sig} R=(4,12).
\]
Here the rational Mukai lattice is $4U\oplus\langle-1\rangle^{16}$ using $D_8\subset E_8$ of finite index and Witt cancellation.

Equation (4) gives $\chi(K,K)=32$. By simplicity, rigidity and Serre duality $\operatorname{ext}^2(K,K)=30$. Equation (1) gives $46-16=30$, proving semiregularity. A check not needing the bivector correction: the trace and traced Atiyah components of Buchweitz–Flenner semiregularity suffice here ([Perry, Remark 2.5](https://arxiv.org/html/2604.00511v2#S2.Thmtheorem5)). The scalar $H^2(\mathcal O)$ evaluations have trace rank two; ordinary evaluations have trace zero since $c_1=0$. Their traced Atiyah composite is contraction of $\operatorname{ch}_2$ up to sign, by $\operatorname{tr}(\operatorname{At}^2)/2$ and cyclicity. On the 40 ordinary inputs its kernel has dimension $14-2=12$ by the same calculation with $B$ in place of $M$ on ordinary degree two. Thus the two components already detect $2+28=30$ dimensions.

## 3. Two independently chosen integral point vectors

Now specialize to the Fermat quartic $f_4=x^4+y^4+z^4$. Write $T_0=T(S)$ and $L=U_{\mathbf Z}\oplus\mathrm{NS}(S)$, the algebraic Mukai lattice. Here $T_{0,\mathbf Z}=\langle8,8\rangle$, $|\det L|=64$ ([Shimada–Shioda, §3, (3.1)](https://arxiv.org/html/1604.06265v3#S3)). Thus $A_0=R\cap L_{\mathbf Q}$ has signature $(2,12)$; $M$ maps it onto itself. $D_0$ is primitive in $L$.

**Point-vector lemma.** For *any* rational positive line $\ell\subset A_0$, there exists a primitive integral isotropic $w\in D_{0,\mathbf Q}\oplus\ell$ of divisibility one in $L$.

The space is rationally isotropic, for instance by the four-square theorem applied to a positive rational generator norm and $D_{0,\mathbf Q}=\langle-1\rangle^8$. Dominate the only bad prime 2 as follows. The radical of $L/2L$ has dimension at most two, since the discriminant group is dual, up to sign of its form, to that of $T_{0,\mathbf Z}$ in the unimodular Mukai lattice. The injection $D_0/2D_0\hookrightarrow L/2L$ need not land in the radical. On $D_0$ use its halved pairing $b$ and the integral quadratic polynomial $b(x,x)/2$. Modulo two its polar form is nonsingular. It has a totally singular subspace of dimension at least three: split hyperbolic pairs successively in dimensions 8, 6 and 4 (a quadratic form over $\mathbf F_2$ in more than two variables has a nonzero zero, and a paired partner can be made singular by adding that zero). Pick a singular vector outside the radical of $L/2L$. Its gradient for the polynomial is nonzero, so Hensel gives a $2$-adic isotropic vector of $D_0$ still pairing oddly with some vector of $L$. Rational isotropic lines of $D_{0,\mathbf Q}\oplus\ell$ approximate this line over $\mathbf Q_2$: the smooth rational quadric has a dense affine chart by projection from a rational point, and the chart is dense also locally since its complement is a proper hyperplane section of the smooth quadric. A sufficiently close rational line has primitive integral generator pairing oddly (primitive $2$-adic representatives differ only by units). No odd prime divides all its pairings, since $L$ is unimodular there. This proves the lemma. Its projection to $R$ is nonzero by negative definiteness of $D_0$.

Fix $l\in\ell$ with $l^2=a>0$. Apply the lemma to $\ell$ and $M\ell$ separately, obtaining $w_X,w_Y$ with projections $\alpha l,\beta Ml$; choose signs so $\alpha,\beta>0$. Each is the inverse image of a point vector under an **untwisted** Fourier–Mukai equivalence to a projective K3. Indeed, pair $w$ with an element of $L$ to $-1$ and add half the latter's square times $w$ to make that element isotropic. This splits an integral unimodular algebraic $U$ from the Mukai lattice. Its complement is the K3 lattice by even unimodular classification, with the original period and rational positive $(1,1)$ classes. The period theorem and projectivity criterion give a projective K3 with this marked $H^2$. Match the split $U$ to the two axes with $w$ going to the point. If necessary reverse the sign on the entire $H^2$ of the output to preserve the orientation of the four positive directions; this fixes the point and reverses orientation on the three positive $H^2$ directions. [Huybrechts–Stellari, Thm. 0.1, with both fields zero](https://arxiv.org/pdf/math/0411541#page=1), realizes the resulting integral Hodge isometry. There is no assumption that an arbitrary *rational* isometry lifts to an equivalence.

Write $P_X,P_Y$ for these isometries to $X,Y$, and $E$ for the image of $K$ under the product equivalence (the exterior product of the inverse kernels is an inverse by convolution). The rank is
\[
    r=Q(w_Y,Mw_X)=2\alpha\beta a>0.
\]
Simple, rigid, gluable and semiregular all persist, the last also by (1). Set $P_i^0=e^{-c_1(E)_i/r}P_i$ using the divisor components on the respective factors, and $M^0=P_Y^0M(P_X^0)^{-1}$. The normalized operator carries the input point to $(-r,0,u)$ and its adjoint carries the other point to $(-r,0,t)$. Thus $P_X^0$ carries $\langle w_X,l\rangle$ onto $U_X$, and $P_Y^0$ carries $\langle w_Y,Ml\rangle$ onto $U_Y$, since $M^\dagger w_Y=2\beta l$, $Mw_X=\alpha Ml$. The two planes map into each other under $M$ and $M^\dagger$, respectively. Hence there are no mixed plane-to-middle terms after normalization. More precisely,
\[
 e^{-c_1(E)/r}v(E)=r-tp_X-up_Y+z p_Xp_Y-\Phi,\qquad
 tu=rz=\tfrac12,\qquad \Phi^\dagger\Phi=2\operatorname{pr}_{L_X}, \tag{5}
\]
where $L_X=P_X^0(R\cap l^\perp)\subset H^2(X)$ has signature $(3,12)$, $L_Y=P_Y^0(R\cap (Ml)^\perp)$ likewise. Indeed $2ru=2\alpha^2a$, $2rt=4\beta^2a$ by the point squares. The plane block $\left(\begin{smallmatrix}t&-r\\-z&u\end{smallmatrix}\right)$ has rank one, so $rz=tu$. Equation (4) on the orthogonal complement proves the last formula; $-\Phi$ is the middle map and is zero on $L_X^\perp$. The half-integers in (5) are for the **rationally normalized tensor**, not an integral $K$-class. In particular the normalized third character vanishes. The gain from 14 to 15 middle directions is real, but the rank-16 Mukai image did not grow.

## 4. Prescribing the binary complement and avoiding walls

Let $P=\langle a,b\rangle$ be **any** positive rational binary space. It embeds isometrically in $A_0$. One useful general fact is that if signatures permit and the ambient dimension exceeds the smaller dimension $m$ by at least three, there is a rational isometric embedding. In the orthogonal sum of the ambient space and the negative of the smaller, split off $m$ hyperbolic planes using Meyer's theorem: before each split it is indefinite of dimension at least five. Then use Witt cancellation. For the arithmetic inputs compare [Serre, *A Course in Arithmetic*, Ch. IV, §§2–3](https://doi.org/10.1007/978-1-4684-9884-4) and [Schulze-Pillot, Thms. 5.31 and 6.1](https://arxiv.org/html/2008.12847v2#Ch5.Thmtheorem31).

Use the first vector $l$ of this embedding in §3 and keep the two point vectors and equivalences fixed. We may vary the second vector $m$ of norm $b$ in $A_1=A_0\cap l^\perp$ of signature $(1,12)$. Set
\[
   W=R\cap\langle l,m\rangle^\perp,\qquad W_X=P_X^0W,\qquad W_Y=P_Y^0MW.
\]
These two ordinary spaces have signature $(2,12)$, contain the periods, and satisfy (2) with $A=-\Phi|_{W_X}$. We may arrange that neither contains an integral root of the corresponding Néron–Severi lattice. Indeed their algebraic parts are obtained by taking the perpendicular to $P_X^0m$ in $P_X^0A_1$ and to $P_Y^0Mm$ in $P_Y^0MA_1$. The two latter ambient algebraic spaces are fixed and hyperbolic. Roots in either one cut out locally finitely many proper hyperplanes on its positive cone: on a compact neighbourhood of a positive vector the perpendicular negative forms bound the Euclidean norms of perpendicular roots uniformly. The two maps out of $A_1$ are respectively an isometry and a similarity onto these spaces. Thus there are open sets on the norm-$b$ hyperboloid avoiding both wall systems. Rational points on that hyperboloid are dense by the existence of the initial rational vector and the reflection argument of §1. This fixes $m$ as desired, with the same rational binary form.

Now each ordinary $W_i^\perp$ is rational algebraic of signature $(1,7)$, and not contained in any root wall of the full Néron–Severi space. Choose a rational positive vector off all its root walls in the positive component. By the chamber theorem a Weyl product takes it to the ample cone. Apply that product to the corresponding surface factor of **the object** by spherical twists in $\mathcal O_C(-1)$ for smooth rational curves (or by the signed integral lift above); these reflections fix $U$ and conjugate the normalizations in (5). This gives the ample classes required in §1. The two ample vectors need not match under the *partial* map. The construction does not ignore roots in the larger Picard lattice at the Fermat centre.

Consequently every rational embedding $T(S_1)\hookrightarrow R$ suffices for the asserted algebraicity out of $T(S_1)$. Indeed its complement has signature $(2,14-\dim T(S_1))$ and contains a rational positive plane $P$. Realize that binary form as above. By Witt extension the two embeddings of $P$ in $R$ are conjugate over $\mathbf Q$, so $T(S_1)$ embeds in the resulting $W$, hence in $W_X$. Apply §1. This is where allowing **both** point vectors to change matters. The rational rotation used to place a period in the open chart is not an asserted integral marking, nor an equivalence of the two final K3s.

## 5. Exact arithmetic range of this construction

Put $D_-=\langle-1\rangle^8$. Since $\widetilde H_{\mathbf Q}=R\oplus D_-=T(S_1)\oplus(U\oplus N)$, the embedding criterion is equivalent by Witt cancellation to $D_-\hookrightarrow U\oplus N$. It always holds at $\rho\ge9$ by the three-extra-dimensions argument. It cannot hold at $\rho\le7$ by the negative index. At $\rho=8$ consider $H=U\oplus N\oplus(-D_-)$. We need Witt index eight, equivalently an eighth hyperbolic plane after seven splits by Meyer. The remaining four-form $F$ has signature $(3,1)$, determinant $d=\det N$, and
\[
     c_p(F)=c_p(N)(-1,-1)_p.
\]
Indeed $c_p(H)=c_p(N)(-1,d)_p$, while $\det U^7=-1$ and $c_p(U^7)=(-1,-1)_p^{21}$. Over $\mathbf Q_p$ only a square-determinant four-form can be anisotropic; with square determinant an isotropic four-form is hyperbolic and is characterized by Hasse invariant $(-1,-1)_p$. These are the local classification facts in the references of §4. The real place is already isotropic. Hasse–Minkowski proves the criterion stated at the start.

For example, the two even lattices
\[
 N_+=\langle2\rangle\oplus\langle-2\rangle^6\oplus\langle-10\rangle,\qquad
 N_-=\langle2\rangle\oplus\langle-2\rangle^4\oplus\langle-10\rangle\oplus\langle-6\rangle^2
\]
have determinant class $-5$. For $N_+$ this is nonsquare at 2 and 5, and all entries are units at the remaining odd primes. It passes. For $N_-$ it is square at 3, but the two $-6$ factors give $(-6,-6)_3=(-6,-1)_3=-1$, all other contributions cancelling or trivial. It fails this **method**, not the Hodge conjecture. To see realizability without a lattice search, use $3U\oplus E_8(-1)^2$. Put the entries $(2,-2,-10)$, respectively $(2,-6,-6)$, one per $U$, as $e+(n/2)f$ for square $n$. In the first $E_8$ take three roots with ones on disjoint coordinate pairs $(1,2),(3,4),(5,6)$, zero elsewhere. In the second take the first two such roots for $N_+$; for $N_-$ take the first root and $(0,0,3,1,0,0,0,0)$. The embeddings are primitive: the unused coordinates rule out half-integer vectors in each rational span and the displayed vectors have unit maximal minors in the integer coordinates. A generic period perpendicular to the lattice avoids the countably many further rational hyperplanes and yields a projective K3 with exactly that Néron–Severi lattice. The evident square-two vector is not claimed ample.

Partners actually exist: on $\Lambda_{\mathbf Q}=3U\oplus\langle-1\rangle^{16}$ use multiplier two on each hyperbolic plane by scaling one null vector, and on successive negative coordinate pairs by $(x,y)\mapsto(x+y,x-y)$. Transport a given period by this rational map and use period surjectivity; the transported positive algebraic class implies projectivity. For very general period with $N_+$ fixed, $\operatorname{End}_{\mathrm{HS}}T=\mathbf Q$: any nonscalar rational endomorphism would put the period in the finite union of its proper eigenspaces, and the period quadric spans. Thus the bridge here need not be a rational multiple of a Hodge isometry, since 2 is not a rational square.

## 6. What the proposed full numerical test would give

Suppose a gluable simple rigid perfect complex on a projective K3 pair has, after multiplication by the exponential of a rational algebraic divisor, the tensor
\[
   r-tp_X-up_Y+z p_Xp_Y-\Phi,\quad \Phi^\dagger\Phi=2I_{H^2(X)},\qquad tu+rz=-9.
\]
The plane block $C=\left(\begin{smallmatrix}t&-r\\-z&u\end{smallmatrix}\right)$ has
\[
   \det(C^\dagger C-2I)=(tu+rz-2)^2-4(tu)(rz)\ \ge\ 121-81=40.
\]
Thus **no residual eigenvalue hypothesis is necessary**. Riemann–Roch gives $44+2tu+2rz=26$ and duality gives $\operatorname{ext}^2=24$; (1) equals 24, proving semiregularity. For a complex, the negative-Ext hypothesis is genuine; simplicity and $\operatorname{Ext}^1=0$ alone do not give that Euler calculation.

Here is the transport detail even if the seed polarization has the wrong square class. Choose a rational ample $h$ on $X$ with $\Phi h$ off every root wall on $Y$, possible by local finiteness and invertibility. Up to sign choose the positive component there and apply Weyl reflections on the second factor by equivalences so the corresponding vector is ample. Use §1 with $W_X=h^\perp$, $W_Y=(\Phi h)^\perp$. If $h^2$ is in the square class of 2 this already suffices for the degree-two to degree-four bridge. The sign on the map is immaterial.

For completeness one can change polarizations after **one** local deformation. In the proof of [Perry, Thm. 1.1, §6.2](https://arxiv.org/html/2604.00511v2#S6.SS2) choose the $\mu_n$-gerbe with class on the centre given by $nB$ modulo $n$, for $B=B_X+B_Y$ the adjustment. On a small simply connected analytic neighbourhood its fibre classes are the same flat reductions. Choose a nearby rational positive period two-plane in $h^\perp$ on the graph such that $B_X+b_X,B_Y+b_Y$ are algebraic for some integral $b_X,b_Y$. Here is why this simultaneous condition is available. Take two independent real negative vectors spanning a negative plane perpendicular to $h$ and the seed period plane. Approximate large equal multiples of the first and of the $\Phi$-image of the second by integral $b_X,b_Y$ in the two markings, rounding in bases. After division by the large scale, $B_X+b_X$ and $\Phi^{-1}(B_Y+b_Y)$ tend to the two chosen vectors. Their common perpendicular with $h$ is rational, nondegenerate for large scale, and contains a positive plane arbitrarily near the original one by orthogonal projection. Rational positive planes are dense there by rational basis approximation. Take one inside the deformation neighbourhood. The resulting K3s have Picard rank 20. Both gerbe classes now have trivial Brauer image by the Kummer sequence since $n(B_i+b_i)$ are integral divisor classes.

At this point the deformed object is again representable by an ordinary perfect complex, with the same flat adjusted character for the new algebraic adjustment $B+b_X+b_Y$ in a suitable trivialization. More explicitly, the relative rational topological $K$-class section is identified with $e^B\operatorname{ch}(E)$ by [Perry, Thm. 3.2(1)–(2) and Remark 3.1](https://arxiv.org/html/2604.00511v2#S3.SS2); at the new point use the integral lift $n(B+b_X+b_Y)$ of the same $\mu_n$ class and the equivalence of that remark. The twisted object's fibre classes are this section by local constancy. For nonzero rank there is also a direct check independent of the splitting: after a shift make the rank $r>0$; the twisted tensor power $F^{\otimes r}\otimes(\det F)^{-1}$ descends, since the scalar weights cancel. Its character is the $r$-th power of the normalized character at either split point, which determines that character uniquely by the degree-zero value and nilpotence in positive degrees. Simplicity, rigidity and gluability persist after shrinking by upper semicontinuity of the relative self-Ext groups (the endomorphism complex is untwisted and relatively perfect; the nonzero character rules out the zero object). The numerical test therefore applies again.

For any desired projective source $S_1$, take the positive rational number $d_1$ given by the square of an ample class there. The new Picard space of signature $(1,19)$ represents $d_1$ by the excess-dimension argument. By density of rational isometries choose a representing vector as close as desired to the corresponding positive rescaling of $h$, so that it and the appropriately signed image are ample. Apply §1 again to its perpendicular. By Witt extension in the rational K3 lattice this perpendicular contains an isometric copy of $T(S_1)$. This proves the universal implication under the full seed premise. For the specified cubic-field problem an already algebraic quartic operator $a$ would then give the algebraic operator $\psi a\psi^t/2$ on the double-plane transcendental space, where $\psi$ is the specified multiplier-two similarity from the quartic. Conjugation preserves nonscalarity; this does not assert algebraicity of an arbitrary Hodge endomorphism.

**Boundary.** The concrete kernel (3) has Euler square 32, not 26. Its normalized version (5) has $tu+rz=1$, not $-9$. Its entire squared-adjoint two-eigenspace has only twelve negative directions, unchanged by independent equivalences, rational divisor exponentials or flat continuation. A transcendental space on which the map acts by multiplier two and whose image is the corresponding transcendental space must lie in this eigenspace when the adjoint also preserves the transcendental blocks, as it does for a Mukai Hodge map. In particular the $(2,19)$ primitive space cannot occur. The actual semiregular construction and deformations above resolve a lower-rank bridge, not the missing full case.
