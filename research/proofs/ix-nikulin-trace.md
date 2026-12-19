# IX.83 · A nonnormal cubic from an actual degree-two K3 self-map

See the [coincidence and local Ext audit](../reviews/ix-nikulin-fibre-audit.md) for the limitation of the proposed subsequent graph gluing.
All surfaces are complex and projective. Lattices are integral unless a scalar extension is indicated. The adjoint on degree two uses the cup form. The notation $L(n)$ multiplies the **form**, whereas $nL\subset L$ multiplies the **vectors**.

## 1. Result and limitations

Put
\[
 g(X)=X^3-X^2-3X+1,\quad E=\mathbf Q(\theta),\quad g(\theta)=0,
 \qquad K=E(u),\quad u^2-\theta u+2=0.
\]
There is a K3 surface $S$ of Picard number 16 with $T(S)_{\mathbf Q}=K$ as a rank-one CM Hodge structure and an **actual dominant rational self-map of degree two** with
\[
 f^*|_{T(S)}=u,\qquad f_*|_{T(S)}=\bar u,\qquad
 (f^*+f_*)|_{T(S)}=\theta.
\]
In particular the sum of the closed graph and its transpose induces the nonnormal cubic generator. There is also a possibly different map inducing $-u$ on the very same surface. Both are quotients by the same symplectic involution followed by genuine isomorphisms of the resolved quotient with $S$. We do not appeal to algebraicity of any conjectural Hodge similarity.

The **ordered graph ideal** is rigid and linearly semiregular on $S\times S$. This is not semiregularity of the trace. Below are fixed-locus formulas, an obstruction to using the bare unordered graph, and a conditional test for producing real multiplication by adjoining the diagonal and using the **full** Mukai operator of the union. Neither a favourable fixed configuration nor semiregularity of that union is asserted. In particular this is not a new positive-dimensional real-multiplication theorem.

## 2. An explicit primitive embedding with the right index

The cubic has no rational root, discriminant 148, and one root in each of $(-3/2,-7/5),(0,1),(2,5/2)$. Thus $E$ is totally real, not normal, and $K$ is a CM field with $\bar u=\theta-u=2/u$. Write $A_0=\mathbf Z[\theta]$, $M=A_0+uA_0$, $\lambda=\theta/g'(\theta)$ and
\[
 T_0=(M,q_0),\qquad q_0(x,y)=\operatorname{Tr}_{K/\mathbf Q}(\lambda x\bar y),\qquad T=T_0(2).
\]
The signs of $\lambda$ in decreasing root order are $(+,-,-)$. The cup form $2q_0$ has signature $(2,4)$. In the basis $a=(\theta,1-\theta,\theta^2-\theta-3)$ of $A_0$, the two matrices of $\operatorname{Tr}_{E/\mathbf Q}(\lambda xy)$ and $\operatorname{Tr}_{E/\mathbf Q}(\lambda\theta xy)$ are
\[
 H=\operatorname{diag}(1,-1,-1),\qquad
 J=\begin{pmatrix}4&-3&-1\\-3&3&1\\-1&1&0\end{pmatrix}.
\]
For instance $\operatorname{Tr}(P(\theta)/g'(\theta))$ is the quadratic coefficient of $P\bmod g$ by Lagrange interpolation. Thus $T_0$ has even integral Gram matrix $\left(\begin{smallmatrix}2H&J\\ J&4H\end{smallmatrix}\right)$ in $(a,ua)$, of determinant $N_{E/\mathbf Q}(8-\theta^2)=151$. Multiplication by $u$ has adjoint $\bar u$ and multiplier two. Moreover
\[
 uM=2A_0+uA_0,\qquad [M:uM]=8.
\]

The useful change of basis is **not** $E$-linear: put $b_1=ua_1+2a_3$, $b_2=ua_2$, $b_3=ua_3$. In $(a,b)$ the Gram matrix of $T_0$ is
\[
 \begin{pmatrix}2H&D\\D^t&-R\end{pmatrix},\qquad
 D=\begin{pmatrix}4&-3&-1\\-3&3&1\\-5&1&0\end{pmatrix},\qquad
 R=\begin{pmatrix}8&-2&0\\-2&4&0\\0&0&4\end{pmatrix}.
\]
Use the usual positive $E_8$ of integral or all half-integral eight-tuples with even coordinate sum. The following vectors have Gram matrix $R$:
\[
 x_1=(-1,0,-1,0,1,0,2,1),\quad
 x_2=(1,1,1,1,0,0,0,0),\quad
 x_3=(1,-1,0,0,1,1,0,0).
\]
Their span is primitive: the seventh coordinate is twice the eighth, so no all-half-integral vector occurs in the rational span; coordinates $8,4,6$ then recover the three integral coefficients.

In $\Gamma=U^3\perp E_8(-1)^2$ let $\iota_0$ interchange the two $E_8$'s. Its fixed lattice $L$ is $U^3\perp E_8(-2)$ with diagonal second factor, and
\[
 L_0=(1+\iota_0)\Gamma=2U^3\perp E_8(-2)\subset L.
\]
Write $e_i,f_i$ for the hyperbolic pairs. Embed $T$ by
\[
 j(a_i)=e_i+2\sum_k H_{ki}f_k,\qquad
 j(b_i)=2\sum_kD_{ki}f_k+(x_i,x_i).
\]
The three Gram blocks are $4H,2D,-2R$. The $e$-coordinates and then primitivity of the $x_i$ prove primitivity in $\Gamma$. The $U^3$ coordinates of $j(\sum s_i a_i+\sum t_i b_i)$ are even exactly when all $s_i$ are even. Hence
\[
                     j(T)\cap L_0=j(uT).                              \tag{1}
\]
This equality of **sublattices**, not just an equality of indices or rational quadratic forms, is the central point.

## 3. Markings, the integral quotient, and the return isomorphism

Take the period line in $K\otimes\mathbf C=\prod_{\tau:K\to\mathbf C}\mathbf C$ supported at either embedding above the largest real root. The complexified form pairs opposite embeddings, so the line is isotropic and positive against its conjugate. Every nonzero rational element has nonzero projection to every embedding. The integral perpendicular to the period in $\Gamma$ is therefore exactly $j(T)^\perp$, of signature $(1,15)$. The [marked period theorem, Huybrechts 7.4.1](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=134) gives a marked K3, projective by the positive-square criterion [ibid. p. 16, note 9](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=16). Its transcendental lattice is precisely $j(T)$. Multiplication by $K$ preserves its Hodge decomposition. In fact $\operatorname{End}_{\rm HS}(T_{\mathbf Q})=K$: evaluation on the period is injective since a Hodge endomorphism killing it and its conjugate has rational $(1,1)$ image, hence zero. The resulting algebra is commutative and the centralizer of $K$ on the rank-one $K$-module is $K$.

The $\iota_0$-fixed part of $\mathrm{NS}_{\mathbf R}$ has signature $(1,7)$. No root hyperplane contains this whole subspace: the integral anti-invariants form $E_8(-2)$ without roots. Pick a fixed positive vector outside all such hyperplanes, in the positive component containing the marked ample cone. Change the marking by algebraic root reflections to put the ample chamber at that vector. These reflections fix $T$ pointwise. The swap now preserves the chamber, so is induced by a symplectic involution $\iota$ by [strong Torelli, Huybrechts 7.5.3](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=136); see also [8.2.6 and 8.2.9–11](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=148) for the Weyl chambers. This argument adjusts the **marking**, so (1) holds in the coordinates of the actual involution.

Write $\pi:R\to S$ for the blowup at the eight fixed points $b_i^0$ of $\iota$, $F_i$ for its exceptional curves, and $p_0:R\to Y$ for the finite double quotient, $Y$ the resolved quotient K3. Write $N_i=p_0(F_i)$ and $N$ for their primitive span. We use [van Geemen–Sarti §§1.3–1.8, in particular Proposition 1.8](https://arxiv.org/pdf/math/0602015#page=3): $p_0^*N_i=2F_i$, $F_i\to N_i$ are isomorphisms and $N=\sum\mathbf Z N_i+\mathbf Z(\sum N_i)/2$, of discriminant order $2^6$. Locally $\iota$ is $-1$ at each fixed point; in blowup coordinates $\pi:(s,t)\mapsto(t,st)$ the quotient has coordinates $(s,t^2)$.

Here is a marking-independent check of the integral image, avoiding a possible mistake with the glue classes of $H^2(Y,\mathbf Z)$. The pullback of $N^\perp$ lies in $\pi^*L$. It contains $\pi^*L_0$, since $p_{0*}\pi^*x\perp N$ for integral $x$, and $p_0^*p_{0*}=1+\widetilde\iota^*$ (the fibre product has the diagonal and involution graph with generic multiplicity one). By unimodularity and primitivity $|\det N^\perp|=2^6$; the pullback multiplies the form by two in rank 14. Thus the image has determinant order $2^{20}$, exactly that of $L_0=U(4)^3\perp E_8(-2)$ as an abstract lattice. Consequently
\[
 p_0^* N^\perp=\pi^*L_0,\qquad
 p_0^* T(Y)=\pi^*j(T)\cap\pi^*L_0=\pi^*j(uT).                  \tag{2}
\]
Indeed pullback and pushforward preserve algebraic classes, and $p_0^*p_{0*}$ doubles $\pi^*T(S)$, proving the transcendental assertion rationally first; intersecting with the integral image proves it integrally. One cannot replace $N^\perp$ by all of $H^2(Y,\mathbf Z)$ in the first equality.

Equation (2) gives the prescribed **integral Hodge isometries**
\[
 \varphi_s:T(S)\longrightarrow T(Y),\qquad p_0^*\varphi_s(x)=\pi^*(s u x),\qquad s=\pm1.
\]
The two multipliers two cancel. Each extends to a full integral Hodge isometry $H^2(S)\to H^2(Y)$: apply [Nikulin 1.14.4 in the form Huybrechts 14.1.12](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=287) to the two **maps** embedding the same lattice $T$ primitively into the K3 lattice. The signatures are strictly smaller on both sides and $\ell(A_T)+2\le8\le16$ in discriminant-group length. Equivalently the complements are determined by signature and discriminant form, and their isometries surject onto the discriminant group isometries by [14.1.5 and 14.2.4](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=291), so that the assigned glue map extends.

For the cone sign, $\mathrm{NS}(Y)$ contains a vector of square $+2$: first embed $T\perp\langle2\rangle$ primitively in $\Gamma$ by [14.1.15](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=288) (signature $(3,4)$, length $\le7<15$), then use uniqueness for $T$. Reflection in this algebraic positive vector reverses the positive component **without changing the prescribed map on $T$**. Follow, if needed, by algebraic root reflections on the target to carry the ample chamber to the ample chamber. Strong Torelli gives an actual $h_s:Y\xrightarrow{\sim}S$ with $h_s^*|_T=\varphi_s$. Multiplying the full isometry by $-1$ indiscriminately would lose the controlled sign.

Put $p=h_s p_0$ and $f=p\pi^{-1}$. The morphism $(\pi,p):R\to S\times S$ embeds the closed graph $G$: it is proper and injective, and the two differential kernels are transverse on each $F_i$. Off the eight base points $f$ is étale; at each of them the exceptional curve maps isomorphically onto the branch curve $C_i=h_s(N_i)$, so the indeterminacy is genuine. If $A=f^*=\pi_*p^*$, then $A^\dagger=p_*\pi^*$, and
\[
 A|_T=su,\qquad A^\dagger|_T=s\bar u,\qquad
 AA^\dagger=1+\iota^*,\qquad A^\dagger A=2I+\sum_i C_i C_i^*,           \tag{3}
\]
where $C_i^*=(C_i,-)$. The last formula follows from $p^*x=\pi^*Ax-\sum(x,C_i)F_i$. Both maps have rank 14 on degree two and rank eight on divisors. The desired graph trace uses $s=+1$.

**A sharp rank limit for this mechanism.** Suppose a nondegenerate rational subspace $V\subset H^2(S)$ is stable under both operators, they are adjoint two-similarities there, and their sum on $V$ has minimal polynomial $g$ or $-g(-X)$. Then $\dim V\le6$. Indeed $V\subset L_{\mathbf Q}$ and $V\perp C_i$ by (3). For $P=V\cap\Gamma$, (2) gives $P\cap L_0=AP$: on the branch perpendicular $A$ is rationally injective and maps its integral lattice onto $L_0$. Since $(L_0,L)$ is even, both $(AP,P)$ and $(A^\dagger P,P)$ are even by adjunction. The sum is an integral automorphism of $P$ (constant term a unit), so $(P,P)$ is even-valued. Now $P/AP$ embeds isotropically in $L/L_0=U^3/2U^3$ with its nonsingular alternating pairing modulo two. Its order is $2^{\dim V/2}$ by the multiplier, hence at most $2^3$. In particular one cannot enlarge this CM space by keeping the two-similarity and its adjoint on extra algebraic copies. This is **not** a bound on the eigenspaces of $A+A^\dagger$ alone.

## 4. Fixed loci, with base-point corrections

Let $F=(\pi,p)^{-1}\Delta$ be the fixed scheme on the graph. Write $t=\operatorname{tr}_{H^2} A$, $v=\operatorname{tr}_{H^2} A^2$. The diagonal and transpose intersection numbers are
\[
 m=G\cdot\Delta=3+t=3+s+\operatorname{tr}_{\mathrm{NS}} A,
 \qquad G\cdot{}^tG=5+v=\operatorname{tr}_{\mathrm{NS}} A^2.             \tag{4}
\]
These are Künneth contractions, including degrees zero and four; $\operatorname{Tr}_K(su)=s$ and $\operatorname{Tr}_K(u^2)=\operatorname{Tr}_E(\theta^2-4)=-5$. The second formula is a graph intersection, not an assertion about functoriality of an unresolved iterate.

The scheme $F$ consists of disjoint smooth reduced curves $D$ (notation for their sum) and an isolated residual scheme of length $k$. In fact $dp-d\pi$ has rank at least one at every coincidence: off the exceptional curves $p^*\sigma=(su)_{\rm act}\pi^*\sigma$ with multiplier of modulus $\sqrt2$, and on them the kernels are different lines. Locally the equality ideal therefore contains a parameter, proving the description. The curves project isomorphically to a disjoint smooth divisor $C=\pi D=p D$ on $S$: at an exceptional coincidence the common tangent map on the kernel of the difference is injective, and at most one point on each $F_i$ can be a coincidence. Such a point exists precisely when $b_i^0\in C_i$. A coincidence curve meets the corresponding exceptional curve transversely. Set
\[
 d=C^2,\qquad r=\sum D\cdot F_i\le8,\qquad D^2=d-r.
\]
The excess line along $D$ is $\pi^*T_S|_D/N_{D/R}$, of degree $-D^2$. Thus
\[
                  m=k+r-d,\qquad d\le2r.                              \tag{5}
\]
For the bound, $p^*C=D+\widetilde\iota D$: each component maps with degree one and the other sheet is different, since the fixed locus of $\iota$ on $S$ is finite. Consequently $D\cdot\widetilde\iota D=r$ and $C\cdot\iota C=2r$. Apply negative definiteness to $C-\iota C$. This argument applies componentwise, so a fixed curve has genus at most $r_{\rm component}+1\le9$. In the absence of fixed curves the length is exactly $3+s+\operatorname{tr}_{\mathrm{NS}} A$; a count on the domain of $f$ must still discard coincidences above the base points. Neither a count from $T$ alone nor automatic transversality is justified. If $G\cap{}^tG$ is finite, its length is (4); away from the diagonal it counts ordered two-cycles with scheme multiplicities.

## 5. Ordered semiregularity and a failure of naive folding

The ordered graph is smooth and the ideal $I_G$ has $\operatorname{Ext}^1=0$. Indeed off the exceptional curves the normal of the graph is $T_S$ via $(a,b)\mapsto df^{-1}b-a$. A section extends over the eight omitted points on $S$ by Hartogs and is zero. The lci ideal has sheaf endomorphisms $\mathcal O$ and first sheaf Ext the normal bundle by the two-generator Koszul resolution. Furthermore
\[
 G^2=\int_R c_2(N_{G/S^2})=72-32-8=32:
\]
$\int_R c_2(T_{S^2}|_R)=24(1+2)$, $c_2(R)=32$, $K_R^2=-8$. Hence $\chi(I_G,I_G)=4-2\chi(\mathcal O_R)+32=32$, and the self-Ext dimensions are $(1,0,30,0,1)$ by simplicity and Serre duality.

For the pair vary the two periods independently. A mixed class with map $B$ taking the second period to $a$ times the first, and adjoint acting by $\bar a$ in reverse for unit-normalized periods, has infinitesimal Hodge equations $By=ax$, $B^\dagger x=\bar a y$ for the two $(1,1)$ variations. These are obtained by differentiating the period-line inclusions in both directions. The kernel dimension is $e_0-2$ where $e_0=\dim\ker(B^\dagger B-|a|^2)$ on ordinary degree two; all pure point terms stay Hodge. For $I_G$ take $B=-A$. Then $e_0=14$ by (3), so the contraction rank is $40-12=28$. With $h^{0,2}=2$, the two Atiyah traces of [IX.75t §1](ix-hilbert-traces.md) are injective by equality $30=2+28$. The semiregular object sees $u$, not a self-adjoint cubic: $A^\dagger A$ on $T$ is scalar.

For the unordered orbit closure $N_f\subset S^{[2]}$ the trace really appears. Use the ordered blowup $\rho:\operatorname{Bl}_\Delta(S^2)\to S^2$ and double quotient $\eta$ to the Hilbert square, $\eta^*\delta=E_{\rm exc}$ as in [the Hilbert charts, IX.74a §2](../reviews/ix-hilbert-union-audit.md). The strict transform $\widehat R=\operatorname{Bl}_F R$ maps birationally and finitely onto $N_f$; generic repeated ordering would give $f^2=1$ despite degree four. The pullback of the incidence class of $x$ is $\pi^*x+p^*x$ pulled up from $R$. Its pairing with $\delta$ is $2(x,C)$. The square of $\delta$ on this surface is $-m$, since $E_{\rm exc}^2=-\rho^*[\Delta]$ by the blowup excess formula and $c_1(T_S)=0$. Thus on $H^2(S)\perp\mathbf Q\delta$, $\delta^2=-2$, the class operator is
\[
 B_{N_f}=\begin{pmatrix}3I+A+A^\dagger&2C\\-C^*&m/2\end{pmatrix}.
\]
The $3I$ uses the finite map $p$; replacing its degree-two contribution by $A^\dagger A$ would be wrong. The traces are $66+2t+m/2$ and $254+2v+12t-4d+m^2/4$ for the operator and its square, using (3). By polarized Fujiki as in [IX.75 §2](ix-hilbert-cubic.md),
\[
          N_f^2=\tfrac12(\operatorname{tr} B_{N_f}^2-(\operatorname{tr} B_{N_f})^2/25)
                 =32+G\cdot{}^tG-2d.                                  \tag{6}
\]

**If $G\cap{}^tG$ is finite, the bare unordered ideal cannot be linearly semiregular.** In this case $d=0$, $N_f^2\ge32$ and $\chi(\mathcal O_{N_f})\le2$. Here are details for the last bound even with nonreduced isolated coincidences. Blowing up an isolated equality ideal is locally the blowup of a regular sequence of length two, one equation in a product with $\mathbf P^1$ of relative degree one. Its structure sheaf pushes down to $\mathcal O$ with no higher images by the sequence with $\mathcal O(-1)$. Thus $\chi(\mathcal O_{\widehat R})=2$. The finite birational map is an isomorphism except at finitely many points: off the exceptional lines this follows from finiteness of reversed orderings. Along such a line use differences $z,w$ of the two point coordinates, slope $l=w/z$ and the two centre coordinates as in the Hilbert chart (the remaining coordinate is $z^2/4$). If the difference has rank two, the centre differential is nonzero along a general difference direction since $dp+d\pi$ is not the zero map. If the difference has rank one, use parameters $(z,t')$ with $w=z b(z,t')+(t')^a$, $a\ge2$, absorbing a unit. For general $l$, $(l-b)z=(t')^a$ can be solved for $z$; the centre derivative along $t'$ is nonzero since $dp=d\pi$ on that direction and the kernels have zero intersection. In either chart the slope and a centre coordinate give an immersion at a general point of the exceptional line, with unique preimage. Hence the cokernel of $\mathcal O_{N_f}\hookrightarrow\nu_*\mathcal O_{\widehat R}$ has finite support. Now $\chi(I_{N_f},I_{N_f})=3-2\chi(\mathcal O_{N_f})+N_f^2\ge31$, so $\operatorname{ext}^2\ge29$, larger even than $1+21+1=23$ for all three linear trace targets on the Hilbert square. This argument does not assume all fixed points are simple.

## 6. A route to a genuinely nonnormal adjoint product

On the **ordered** pair consider instead $Z=G\cup\Delta$ with its reduced union structure and $I=I_Z$. It is important that this is not just a sum of virtual characters. With $B=I_{H^2}+A$ the mixed fourth class of the ideal acts by $-B$. Now
\[
         B^\dagger B|_T=(1+s\bar u)(1+s u)=\mu=3+s\theta,
\]
so no projection to a symmetric summand of an obstruction space would be needed. The normalization sequence and (5) give, writing $h=\operatorname{ext}^1(I,I)$,
\[
 \chi(\mathcal O_Z)=4+d/2-k,\qquad
 \chi(I,I)=52+4k+2r-3d,\qquad n=\operatorname{ext}^2(I,I)=50+4k+2r-3d+2h.    \tag{7}
\]
Indeed $[Z]^2=32+24+2m$, and the rank-one ideal is simple by normality of the ambient fourfold. For a useful sufficient rigidity test when $k=0$, the intersection is clean and the two sheets have common local model $(z,xy)$ for the union: straighten the shared smooth curve, then the two independent normal directions by local coordinates. The comparison of normal bundles on either sheet allows only a simple pole along the attaching curve. On the graph identify its normal by $df^{-1}$ off the base points, and on the diagonal use the usual difference. Hartogs gives an injection of the global normal sections into two copies of $H^0(S,\Omega^1_S(C))$ by contraction with the symplectic form. Vanishing of this space gives $h=0$ via the lci ideal calculation; this test is not asserted necessary.

### 6.1. Full rank test and prescribed extra eigendirection

Write $V=\mathbf Q\alpha\oplus H^2(S)\oplus\mathbf Q\beta$ for the Mukai space with $\alpha=1$, $\beta=[\mathrm{pt}]$, $(\alpha,\beta)=-1$. Raise the **second** index of $v(I)=\operatorname{ch}(I)(1+\beta_1)(1+\beta_2)$ by this form to obtain $M:V_{\rm second}\to V_{\rm first}$. In these conventions
\[
 M(a,x,b)=(a-b,\ -B x-aC,\ 2b+(D_*,x)-a b_*),\qquad
 D_*=C+\tfrac12\sum_i C_i,\qquad b_*=\int v_4(I).
                                                                    \tag{8}
\]
Here $v_4$ means ordinary degree eight. The two point coefficients in degree four are $-2,-1$ by the projection degrees; in degree six the graph contributes $K_R/2$ to the ideal, and the intersection adds $[C]$ on the diagonal. Thus the degree-six pushforwards are $C,D_*$. Also $\chi(I)=\int v(I)(1+\beta_1)(1+\beta_2)=b_*-2$, so $b_*=2+k-d/2$.

Let $e=\dim\ker(M^\dagger M-\mu_{\rm act})$ and $e_0=\dim\ker(B^\dagger B-\mu_{\rm act})$; these are geometric multiplicities. The exact linear semiregularity test for $I$ is
\[
                  e=3d-2r-4k-4-2h.                                  \tag{9}
\]
In particular $e$ is even if the test passes. One always has $e_0\ge e-2$: in $Mx=y$, $M^\dagger y=\mu_{\rm act}x$, impose rank zero on both $x,y$. The ordinary parts then solve the ordinary system and determine the point coefficients by (8).

For clarity, the rank input in (9) is [IX.73b §§1–2](../reviews/ix-one-excess-audit.md): the cap rank is $46-e$. Indeed the two sets of 22 Hochschild degree-two inputs identify with the orthogonals of period and conjugate in the two Mukai spaces. On either space an input takes the normalized period to a vector $x$ in that perpendicular, takes $z$ therein to $-(x,z)$ times the conjugate period, and kills the conjugate. Acting on the tensor gives exactly the two adjoint equations, leaving kernel dimension $e-2$. The corrected character here is justified by [Căldăraru Theorem 4.5](https://arxiv.org/pdf/math/0308080#page=16), [Calaque–Rossi–Van den Bergh Theorem 1.4, (1.8)](https://arxiv.org/pdf/0904.4890#page=7), and [Perry Lemma 4.4](https://arxiv.org/html/2004.03163v3#S4.Thmtheorem4). Cap factors through evaluation into self-$\operatorname{Ext}^2$ and the boundary-to-bulk map. The latter is adjoint to evaluation by fourfold Serre duality and [Perry Lemmas 3.6–3.7](https://arxiv.org/html/2004.03163v3#S3.Thmtheorem7); its kernel is the common linear Atiyah-trace kernel as in IX.73b. Thus injectivity is equivalent to cap rank $n$, giving (9) by (7).

**Conditional return.** It would suffice to find one identification $h_s$ above satisfying (9) for which the algebraic Mukai part of $\ker g(s(M^\dagger M-3I))$ contains an $E$-line negative at all three real places. Here $\theta$ acts by $s(M^\dagger M-3I)$; the line is taken over $E$, not a single rational eigenvector. This gives a rank-three $E$-space $W$ by adjoining the line to $T$, and $W'=M W$ on the other factor. Both have signatures $(2,1),(0,3),(0,3)$ over $E$ since all three $\mu$ are positive. The following argument shows why no extra unproved placement or similarity assertion is hidden in this test.

* On either side, the algebraic Mukai lattice is $U\perp\mathrm{NS}$ of signature $(2,16)$ and discriminant length at most six. The integral perpendicular in it to the **algebraic three-space** of $W$ or $W'$ has signature $(2,13)$ and length at most nine. For the length bound take the primitive rank-three intersection $P$; in the discriminant of $P\perp P^\perp$ the glue subgroup $H$ projects injectively to each factor by primitivity. Then $H^\perp/H$ is the ambient discriminant. More directly $A_{P^\perp}$ has a subgroup, the annihilator of the projected $H$, injecting into the ambient discriminant, with quotient generated by at most $\ell(H)\le3$ elements. By [Huybrechts 14.1.5](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=285) one can subtract $U$ from the signature, keeping the same discriminant form, and uniqueness then splits off $U$. The same argument splits $U$ from $\mathrm{NS}$ of signature $(1,15)$ (only existence is needed for its negative definite residual).
* Choose algebraic nulls $w,w'$ of divisibility one in these respective perpendiculars with $(w',Mw)\ne0$. Such nulls span each perpendicular rationally: in $U\perp J$ use the null basis and $e_U+z-(z^2/2)f_U$ for $z\in J$. If all pairings vanished, $M$ would vanish on the algebraic perpendicular to $W$, since it maps that space into the algebraic perpendicular to $W'$ by adjunction. This is impossible: $M$ on the algebraic part has rank at least eight since $B$ is identity on the eight-dimensional algebraic kernel of $A$, whereas the part in $W$ has dimension three.
* Carry each null to $\beta$ by actual K3 autoequivalences. [Gritsenko–Hulek–Sankaran Proposition 3.3(i)](https://arxiv.org/pdf/0810.1614) gives transvections based at the two axes of the first $U$ since the algebraic Mukai lattice contains two hyperbolic planes and the divided discriminant classes are zero. Those at $\beta$ are line-bundle twists with either sign of the parameter. Conjugate by the twist in $\mathcal O_S$, a spherical object since $H^*(\mathcal O_S)=\mathbf C\oplus\mathbf C[-2]$, to get the other axis: the twist acts by reflection in $\alpha+\beta$ by its cone formula and RR, and is an equivalence by [Seidel–Thomas Theorem 1.2](https://arxiv.org/pdf/math/0001043#page=3). These maps fix $T$. Applying the two equivalences externally to $I$ transforms the tensor by the two isometries, preserving $n,e$. Thus the new object is still linearly semiregular and has nonzero rank $m'=(w',Mw)$.
* Multiply its character by the rational exponential of minus $c_1/m'$ on the product. This is a normalization, not a fractional line-bundle twist. In the new tensor $M_0$, both $M_0\beta$ and $M_0^\dagger\beta$ have ordinary part zero and rank $-m'$. The transformed spaces lie in $\beta^\perp$ on the two sides, and are orthogonal to the respective images of $\beta$ by adjunction. They therefore lie entirely in ordinary degree two. In particular the full normalized tensor retains $M_0^\dagger M_0|_W=3+s\theta$.
* Vary the second period on the active positive quadric of this ordinary $W$, and the first by its $M_0$-image. Both period and adjoint equations hold, hence the entire normalized tensor stays Hodge. These are nearby projective K3 periods by local Torelli and the positive rational complements. Apply [IX.73 §1](ix-higher-trace.md) to the actual transformed object with this rational adjustment. The normalized character is algebraic there, and multiplication by the Todd factor is algebraic. The mixed ordinary component gives a cycle $L$ from the second surface to the first. The action of $s({}^tL\circ L-3\Delta)$ on $W$ is exactly $\theta$. Outside the usual countably many proper hyperplanes the second transcendental part is $W$: no nonzero rational vector of $W$ has zero active projection, and the active conic spans. Thus the test, **if attained**, gives a one-dimensional rank-nine real-multiplication locus. This step uses the original adjusted-character theorem, not an assumption about Hodge similarities.

### 6.2. Why a search should target $e=4$, not larger multiplicity

There are severe numerical restrictions specific to the unmodified union $G\cup\Delta$. In fact if (9) holds and $e\ge4$, then **$e=4$**. Consequently a positive-dimensional return of this union cannot be certified by the ordinary two-trace equality on the original pair: it would require $e_0\ge3$, $n=44-e_0$ and hence $e=e_0+2\ge5$. The full-character/companion route above is different.

Here is the proof. Suppose $e\ge6$. Equations (5), (9) give $3d\ge10+2r+4k$, $d\le2r$, so $d\ge6$ is even and $d>r+k$ since $r\le8$. On the real divisor space of signature $(1,15)$ both $A,A^\dagger$ preserve the future cone and increase positive squared lengths by a factor at least two, by (3) and the ample orientation. Thus $B,B^\dagger$ increase them by at least $\lambda_0=(1+\sqrt2)^2$. For $B^\dagger B$ the $e_0-2\ge2$ algebraic eigenvectors per conjugate of $\mu$ give negative definite eigenspaces: the eigenvalues are strictly below $\lambda_0$, and the following elementary argument also excludes null directions. Perturb $B$ by $\epsilon v w^*$ for future unit timelike $v,w$. On the future unit hyperboloid the squared norm of the perturbed image is proper and has a minimum at least $\lambda_0$. Its minimizer is timelike eigenvector of the adjoint product; on the negative definite perpendicular the remaining eigenvalues are nonnegative, since its image is orthogonal to the timelike image of the minimizer. In the limit there is a future causal eigenvector of eigenvalue $\rho\ge\lambda_0$ (normalize projectively), with all eigenvalues nonnegative. An eigenspace for a different eigenvalue is negative definite, as even in the null case the only null line in the perpendicular is the original eigenline. This applies also to $BB^\dagger$.

On divisors the total trace of $B^\dagger B$ is $32+2\operatorname{tr}_{\mathrm{NS}}A=26-2s+2m\le24-2s$. The algebraic cubic blocks cost $(e_0-2)(9+s)$ and one must also pay $\rho$. Hence $s=+1$ is impossible, and for $s=-1$ one needs $e_0=4$, $e=6$. Remove the two copies of the three roots $3-\theta_i$ on divisors. The ten-dimensional residual has trace $\tau\le10$, with $\tau\le8$ if $d=6$ since then $r+2k\le4$. Its eigenvalue $\rho\ge\lambda_0$ is simple as $2\lambda_0>10$, hence timelike by self-adjointness and nondegeneracy. The other eigenvalues are nonnegative and at most $10-\lambda_0<4.2$.

Write $\lambda=3-\theta_{\min}>4.4$. At this root the extended solution space $Mx=y,\ M^\dagger y=\lambda x$ projects **onto** the two rank coordinates of $x,y$: dimensions are $e=6$ and the zero-rank kernel has dimension at most $e_0=4$. In fact for rank-zero solutions the ordinary parts exhaust the ordinary eigenspaces. Thus $C$ is orthogonal to the ordinary eigenspaces of $BB^\dagger$ at all three roots: substitute $x=(0,h,0)$, $y=(0,h',0)$ in (8) and its adjoint. The point entries really are zero by the rank equations. Now take a solution with ranks $1,0$ respectively. Its point entries are $1,-\lambda$; the ordinary part $h'$ of $y$ satisfies
\[
              (BB^\dagger-\lambda)h'=\lambda C,\qquad (C,h')=2\lambda.
\]
So on the residual divisor space $((BB^\dagger-\lambda)^{-1}C,C)=2$. In an orthonormal eigenbasis the timelike contribution is at least $d/(\rho-\lambda)$, and all other contributions are nonnegative as their eigenvalues are below $\lambda$. Hence $\rho\ge\lambda+d/2$.

For completeness let $l=\dim\ker(B|_{\mathrm{NS}})$. This kernel lies in the eight-dimensional invariant divisor space and is negative definite by the timelike splitting just proved (the two adjoint products have the same characteristic polynomial). In particular $l\le7$ and the residual has $10-l$ positive eigenvalues: on the negative perpendicular of the timelike singular direction the adjoint product has the same kernel as $B$. Their product is at least one since the residual characteristic polynomial is integral by monic division. If $d=6$, the remaining positive eigenvalues after $\rho$ have sum $<8-7.4=0.6$ but number at least two and product at least $1/8$, contradicting AM–GM. For $d\ge8$ the remaining sum is $<1.6$. If $l\le4$, there are at least five such eigenvalues with product $\ge1/10$, again impossible. If $l\ge5$, in the invariant/anti-invariant splitting write $A=\left(\begin{smallmatrix}D_0&E_0\\0&0\end{smallmatrix}\right)$. Then $D_0D_0^\dagger+E_0E_0^\dagger=2I$ and $\dim\ker(1+D_0)=l$. The kernels of $1+D_0$ and $1+D_0^\dagger$ meet nontrivially in dimension eight. For a common nonzero vector $x$, $E_0E_0^\dagger x=x$, and $(x,E_0^\dagger x)$ is an eigenvector of $BB^\dagger$ for 2 by block multiplication. This is a residual eigenvalue, already too large. This proves the restriction.

For $e=4$ the required equality is $3d=8+2r+4k+2h$; in particular $d\ge4$ and some positive-genus fixed geometry is indispensable. These equations are filters, not evidence of existence. The unconditional advance here is the actual nonnormal trace, its precise integral quotient, and the ordered semiregular graph, not a deformation of its trace to higher rank.
