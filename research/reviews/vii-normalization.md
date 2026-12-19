# Referee report: VII.1–2, surface reconstruction and exact normalization

**Verdict.** VII.2 is correct over the rationals under its stated hypothesis on the action of the primitive projector. It changes the correspondence and the surface; it does not normalize the original map by a scalar. VII.1 has a genuine but local error in the proposed choice of a divisor on a disconnected surface. The detection, reconstruction and support conclusions survive. There is a stronger all-degree cohomological projector, an extension not requiring a global primitive projector, and an unconditional Chow idempotent for the detected Tate part. None produces a missing detecting correspondence.

## 1. Detection and support

Write $Q_Y(x,y)=\int_Yxy$ in middle degree. Take $\alpha\in V$ explicitly: a nonzero rational vector of $H^4$ not of Hodge type need not be detectable by divisors after applying the transpose. For $\Gamma\in CH^3(S\times X)_{\mathbf Q}$, the two shifts are $2(3-2)=2$ and $2(3-4)=-2$ in degree, and $\pm(1,1)$ in type. Projection formula gives $Q_S({}^t\Gamma_*v,u)=Q_X(v,\Gamma_*u)$. Thus $f(\alpha)={}^t\Gamma_*\alpha$ lies in $NS(S)_{\mathbf Q}$, and the pairing on that space is nonsingular, including for disconnected $S$ by direct sum.

**Counterexample to the ample-or-self recipe, line 7.** For $S=S_1\sqcup S_2$ with both $S_i=\mathbf P^1\times\mathbf P^1$, write $a,b$ for the rulings. Then $l=(a+b,a+b)$ is ample and $d=(a,-a)\ne0$ has $Q_S(l,d)=Q_S(d,d)=0$. This occurs even under the rank assumptions: take $X=Q^4$ a smooth quadric, $\alpha=[Z]$ the difference of the plane classes of the two rulings. Here $b_2=1$, $V=\mathbf Q\alpha$, $\alpha^2=2$ by the middle intersection matrix $\operatorname{diag}(1,1)$. For $\Gamma=d\times Z$, $f(\alpha)=2d$. A single ample perpendicular on a surface with $r$ components retains $r-1$ positive directions. **Repair:** choose a component on which $f(\alpha)$ is nonzero, run the ample-or-self argument there and extend the resulting divisor by zero. Choose a lift of its $NS_{\mathbf Q}$ class to $CH^1_{\mathbf Q}$ before acting in Chow; no canonical lift is needed. The same lift convention applies to products of divisors on $X$.

For $b_2=1$, $P=(h^2)^\perp$ by duality. The stated $p$ subtracts precisely $Q_X(v,h^2)h^2/\int_Xh^4$ on $H^4$; it need not vanish on other degrees. More generally $H^4=P\oplus^\perp hH^2$ by hard Lefschetz. For a rational Hodge class the second component is in $N=hNS(X)_{\mathbf Q}$: its preimage under $h$ is rational of type $(1,1)$. The form on $N$ is nonsingular by Hodge index for $\int_Xh^2uv$. The inverse-Gram projector $e_N$ therefore makes $1-e_N$ agree with primitive projection on Hodge classes, not necessarily on other classes. In rank one write $[z_0]=t\alpha$; pairing with $\alpha$ gives $t=Q_S(f(\alpha),b)/Q_X(\alpha,\alpha)\ne0$. This verifies the displayed scalar including its direction. The converse $l\times Z$ on $\mathbf P^2\times X$ is exact. The rank-one equivalence in fact needs no $b_2=1$ after the inverse-Gram observation.

For the general list, let $p_H$ denote the rational Hodge orthogonal projection to $P$, whether algebraic or not, $B=\sum p_H\Gamma_{i*}H^2(S_i)$, $W=\sum p_H\Gamma_{i*}NS(S_i)_{\mathbf Q}$. Then

$$W=B\cap V=\left(\bigcap_i\ker(f_i|_V)\right)^{\perp_V}.$$

The first equality uses a finite spanning list and semisimplicity of polarizable rational Hodge structures to lift any rational Hodge class in $B$ to a Hodge class in $\bigoplus_iH^2(S_i)(-1)$. The second follows from adjunction and the perfect divisor pairing, then double orthogonality on the positive definite $V$. The finite descent bound $\dim V$ concerns detection on $V$, not the dimension of the full non-Tate image. Injectivity on a proper subspace only gives surjectivity after orthogonal projection to it; algebraicity of that additional projection is not supplied.

The support argument is sound. Under support duality use $H^4_D(X)\simeq H_4(D)(-4)$, $H^4(X)\simeq H_4(X)(-4)$; the weight $-4$ in the text is before this common twist. Strictness and [Weber, Theorems 1.1(a,c), 1.2(d)](https://arxiv.org/pdf/math/0302340#page=2) apply to the proper surjective disjoint union of smooth projective component resolutions. One obtains exactly the image of $\bigoplus H^2(\widetilde D_i)(-1)$ in $H^4(X)$. A rational Hodge preimage exists by semisimplicity; push forward its divisors. A finite union of supports can be put in one divisor, and conversely every codimension-two cycle has such support. Thus $N^1H^4\cap\operatorname{Hdg}^2=H^4_{\rm alg}$, not an assertion of coniveau for every level-two Hodge substructure. Restricting a resolution threefold to a surface is not an algebraic inverse Lefschetz construction.

## 2. Exact adjoints, rational normalization, connectedness

Extract a finite list spanning $B$ and split all source components, as VII.2 does. If $B=0$ take $\mathbf P^2$ and the zero cycle. For a connected surface let $d=\int_S l^2>0$. The replacement sends $y$ to

$$\left(y-\frac{Q_S(y,l)}d l,\ \frac{Q_S(y,l)}d(a-b)\right).$$

Its blocks are $\Delta_S-l\times l/d$ and $l\times(a-b)/d$. It is injective on $H^2(S)$; the second block has square factor $(a-b)^2=-2$, and is primitive for $a+b$. No claim of preserving the original norm is needed. Apply this to ${}^t\Gamma_{i*}p_H$ using the supplied algebraic action of $p_H$ on $H^4$. Let $g_i$ be the resulting blocks. Their common kernel on $H^4$ is $B^\perp$, and their transpose images span $B$. A representative of $p_H$ need only have the stated action; symmetrizing it by transpose is harmless.

**Sign check.** With $C|_{H^{r,s}}=i^{r-s}$ and Hermitian forms linear in the first argument, the positive metrics on $P$ and primitive surface degree two are $Q_X(Cx,\bar y)$ and $-Q_S(Cx,\bar y)$ respectively. The shift $(-1,-1)$ preserves $r-s$. Consequently $g_i^\dagger=-g_i^t$ on these spaces, not $g_i^t$. The transpose is the bilinear intersection adjoint realized by the transposed cycle. Hence $A=-\sum_i g_i^t g_i$ is self-adjoint for cup and for the positive metric on $P$, with $\langle Ax,x\rangle=\sum_i\|g_ix\|^2$. It kills $P^\perp$, is diagonalizable with nonnegative real spectrum, has kernel $B^\perp$ and image $B$. A rational Hodge substructure of $P$ is polarized by restriction; here cup and metric orthogonal complements agree. There is no Fourier transform in VII.1–2. If using complex Fourier/character blocks, the bilinear transpose pairs inverse characters, whereas the metric adjoint also conjugates coefficients ($-\bar g^t$ for such a complex block in these conventions). For a finite cup-isometric action $e_\chi^t=e_{\chi^{-1}}$. One cannot silently regard a nonreal Fourier projector as a rational self-transposed cycle. The actual rational construction avoids that issue.

**Sum of squares.** The remainder argument is correct: the nonzero squarefree factor is rational, and real consistency of a rational affine linear system gives a rational solution space dense in its real locus. Positive definiteness is open. There is a useful fully explicit replacement. Let $m$ be the monic squarefree nonzero-root factor of $\chi_A$, with roots $\lambda_1,\ldots,\lambda_a>0$ counted once, $u(t)=(1,t,\ldots,t^{a-1})^t$, and $U=(u(\lambda_k))_k$ with these columns. Put

$$H_{rs}=\sum_k\lambda_k^{r+s+1}\quad(0\le r,s<a),\qquad M=H^{-1}.$$

$H=U\operatorname{diag}(\lambda_k)U^t$ is positive definite by Vandermonde, rational by Newton sums of $m$, and $U^t M U=\operatorname{diag}(1/\lambda_k)$. Rational congruence diagonalization gives a sum of rank-one rational forms with positive rational coefficients. For $d=e/f>0$ with positive integers $e,f$, write $ef=\sum_{j=1}^4 n_j^2$ and $d=\sum_j(n_j/f)^2$. Thus $M=\sum_j v_jv_j^t$ with at most $4a$ vectors and $q_j(t)=v_j^tu(t)\in\mathbf Q[t]$. Using the same polynomials for each $i$ gives

$$-\sum_{i,j}(g_iq_j(A))^t(g_iq_j(A))=\sum_j q_j(A)Aq_j(A)=\operatorname{pr}_B.$$

One does not commute $g_i^t g_i$ individually with $A$. At eigenvalue zero the leading $A$ kills the expression. No square root of an algebraic eigenvalue has been declared rational.

**Single connected surface.** Repeat each map in the new list in four different slots, with the identical polarization on replicas. On the product of $m'$ connected surfaces let $L=M_0\sum_k l_k$ be very ample for $M_0\gg0$. A general successive intersection of $2m'-2$ members is smooth by Bertini and connected by weak Lefschetz on $H^0$ at every cut, including the last threefold-to-surface cut. Write $r_k:T\to S_k$. In $[T]=L^{2m'-2}$ the mixed pairing of $r_k^*x,r_j^*y$, $k\ne j$, requires one power on each occupied slot and two on every other slot. It vanishes by primitivity. On the same slot the multiplier is exactly

$$c_k=M_0^{2m'-2}\frac{(2m'-2)!}{(2!)^{m'-1}}\prod_{j\ne k}\int_{S_j}l_j^2.$$

Also $\int_T r_k^*x\,L|_T=0$ for primitive $x$ by the same expansion, so the final image is primitive on $T$. The $c_k$ agree across each group of four. Four rational weights with squared sum $1/c_k$ give total multiplier one; graph pullbacks realize the sum as $F={}^t\Psi_*$. Therefore for **all** $u,v\in H^4$, $Q_T(Fu,Fv)=-Q_X(\operatorname{pr}_B u,v)$, and $\Psi_*{}^t\Psi_*=-\operatorname{pr}_B$. The sign and normalization in VII.2 are exact.

## 3. Stronger projectors

### A. Purity in all degrees, with an explicit polynomial

Insert the middle Künneth projector of each target surface after each $g_i$. This needs no Künneth conjecture on $X$. For clarity, on a connected $S$ cup by $l$ gives $L:H^1\simeq H^3$. The Künneth tensor in $H^1\otimes H^1$ corresponding to $L^{-1}:H^3\to H^1$, zero elsewhere, is rational of type $(1,1)$ on $S\times S$, hence represented by a divisor $R$. Set $\pi_1=R\circ L$ (cup by $l$ is represented by $\Delta_{S*}l$), $\pi_3={}^t\pi_1$, and

$$\pi_2^S=\Delta_S-[s]\times S-S\times[s]-\pi_1-\pi_3.$$

Only cohomological actions are needed. Now $A$ kills every degree other than four. With $m$ as above and the constant polynomial interpreted via $\Delta_X$, the cycle

$$E=1-m(A)/m(0)\in CH^4(X\times X)_{\mathbf Q}$$

is self-transposed, acts as $\operatorname{pr}_B$ in degree four and as zero elsewhere (use $E=0$ for $B=0$). In fact the same insertion in VII.2 makes $-\Psi\circ{}^t\Psi$ have this full cohomology class. It is supported on $D\times D$ for some divisor $D$, by taking a divisor containing the projection of a representative of $\Psi$. This is an idempotent modulo homological equivalence, not yet modulo rational equivalence. Traces of positive powers of the purified $A$ can even be read as intersections with the diagonal: only even degree four contributes to the supertrace.

### B. Arbitrary unprojected images: nondegeneracy suffices for a projector

For **any** fourfold and $D_0=\sum\Gamma_{i*}H^2(S_i)$, with no $p_H$ inserted, suppose only that $Q_X|_{D_0}$ is nondegenerate. Use the primitive surface blocks as before, $G=(g_i)_i:H^4\to U$ with $U$ the sum of the primitive surface spaces; $\ker G=D_0^\perp$. The image of $G$ is a Hodge substructure of a polarized space, so the surface cup form on it is nondegenerate. Hence $\ker(G^tG)=\ker G$, $\operatorname{im}(G^tG)=D_0$. Thus $A=-G^tG$ is invertible on $D_0$ and zero on its complement. In A's formula take $m=\chi_{A|D_0}$, **without** needing any spectral positivity. This gives a pure all-degree algebraic orthogonal projector. If $D_0\subset P$ already, or more generally $Q_X$ polarizes $D_0$ with the primitive sign, the full signed normalization also goes through. This argument does not require a global projector to $P$.

The caveats are necessary. A ruling-plane class $[\mathrm{pt}\times\mathbf P^2]$ on $\mathbf P^2\times\mathbf P^2$ spans an isotropic image via $l\times Z$, with no orthogonal projection to that line. Even a nondegenerate image need not admit the signed isometry: $H^4((\mathbf P^1)^4)$ is generated by such decomposable correspondences and has Tate signature $(3,3)$ (three complementary pairs). Its negative form cannot embed into the divisors of one connected surface, whose positive index is one.

### C. Primitive projected images without an algebraic global $p_H$

Here is a sufficient condition that allows nonzero transcendental ambient contamination. Decompose rationally and orthogonally

$$H^4=P\oplus N\oplus R_X,\qquad N=hNS(X)_{\mathbf Q},\qquad R_X=h(NS(X)_{\mathbf Q}^{\perp_{h^2}}).$$

On $R_X$ it is **minus** cup that polarizes in weight four, since the degree-two antecedents are primitive. Replace each $\Gamma_i$ by $(1-e_N)\Gamma_i$ using the algebraic inverse-Gram projector. Let $D_0$ be the resulting sum of images, $B=p_HD_0$, $C=\operatorname{pr}_{R_X}D_0$. Assume

$$\operatorname{Hom}_{\mathrm{HS}}(B,C)=0,$$

for example no common simple constituent. This is automatic if $C=0$, in particular if every $\Gamma_{i*}H^{2,0}(S_i)$ is primitive: the ambient projected image then has only type $(2,2)$ and was removed by $e_N$. It also covers $h^{2,0}(X)=0$ regardless of $b_2$.

Build $A=-G^tG$ from these modified, **not primitively projected**, maps. It has image $D_0\subset B\oplus C$ by the preceding kernel argument, which did not require nondegeneracy of $D_0$. It annihilates $(B\oplus C)^\perp$. Its off-diagonal blocks on $B\oplus C$ vanish by the Hom hypothesis and cup self-adjointness. Thus $A$ preserves $P,R_X$, its images there are $B,C$, and the two restrictions have respectively nonnegative and nonpositive spectrum by the metric calculation with opposite signs. In particular the nonzero spectra on $B,C$ are strictly positive and strictly negative. Their characteristic polynomials $m_+,m_-$ are rational as these are rational invariant spaces. By the Euclidean algorithm choose

$$e(t)=t m_-(t)\big[(t m_-(t))^{-1}\bmod m_+(t)\big].$$

For $B=0$ take $e=0$; for $C=0$ use $m_-=1$. Then $e(A)$ is the desired algebraic orthogonal projector onto $B$ on total cohomology. Its action on each given image realizes $p_H$ there. Applying VII.2 to these newly projected images gives the connected negative isometry. The same proof works if the block preservation of $A$ is independently known. Do not sort roots by sign without rational invariant summands: Galois conjugates can have opposite signs.

For a failure of the naive omission of $p_H$, take a projective K3 surface $S$, $X=S\times\mathbf P^1\times\mathbf P^1$, $h=h_S+a+b$, and $\Gamma=\Delta_S\times a$ restricted on the source to $NS(S)^\perp$ by the algebraic surface projectors. On this transcendental space $t\mapsto t\otimes a$ has totally isotropic image, while its primitive projection is $t\otimes(a-b)/2\ne0$. The ambient part $t\otimes(a+b)/2$ is isomorphic as a Hodge structure to the primitive part. The unprojected $A$ is nonzero with square zero. This defeats that shortcut, not algebraicity of $p_H$ for this product.

### D. Genuine Chow idempotents

For **every** $b_2$ the detected $W=B\cap V$ in §1 has cycle representatives $z_1,\ldots,z_r$ of a basis. Let $K_{ij}=\deg(z_i\cdot z_j)$, positive definite. Then

$$E_W=\sum_{i,j}(K^{-1})_{ij}z_i\times z_j$$

is an idempotent in rational **Chow**, since composition of these exterior products contracts the middle pair by its degree. It acts only on $H^4$, there as the orthogonal projection to $W$. It even has an exact connected signed factorization in Chow: write $K^{-1}/2=RR^t$ rationally by the same four-square argument, blow up $\mathbf P^2$ at two distinct points per column, and use differences $d_j$ of disjoint pairs of exceptional curves. They satisfy $d_jd_k$ of degree $-2\delta_{jk}$ and are primitive for $M\pi^*H-\sum E_i$, $M\gg0$. For $\Psi=\sum_{i,j}R_{ij}d_j\times z_i$, one has $-\Psi\circ{}^t\Psi=E_W$ in Chow. This projector depends on choices of cycle lifts; it does not identify $W$ with all of $V$.

For a general non-Tate $B$, an optional **conditional** lift preserves the signed square. Start with $E=-\Psi\circ{}^t\Psi$ purified as in A. If $(E^2-E)^n=0$ in the correspondence ring, set $q(t)=t^n\sum_{j=0}^{n-1}\binom{-n-1/2}{j}(t-1)^j$. Then $tq(t)^2$ is zero modulo $t^n$ and one modulo $(t-1)^n$. Thus $E q(E)^2$ is a true Chow idempotent with the original cohomological action and equals $-(q(E)\circ\Psi)\circ{}^t(q(E)\circ\Psi)$ by symmetry. The nilpotence is an extra hypothesis, not a consequence of the normalization.

## 4. Original-source comparison

- [Voisin, J. Math. Sci. Univ. Tokyo 22 (2015), pp. 493–495, Definition 0.3 and Remarks 0.4–0.5](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms220116.pdf#page=3): for $m=4,c=1$ the parameter has dimension two and the correspondence codimension three. Part (a) is injectivity on the indicated domain; (b) is compatibility with cup up to a nonzero rational scalar. Remark 0.5 infers compatibility for the given nonzero map under simplicity, uniqueness of polarization up to multiples and exact Hodge coniveau. Here the correspondence is **replaced**; if $B=P$, VII.2 achieves Definition 0.3 on the primitive part with $N=-1$. For $B\subsetneq P$ this is only a substructure analogue. Compatibility just on a primitive subspace fixes a compressed composite, not all ambient blocks (compare Lemma 1.1). VII.2 kills the ambient blocks explicitly. No general-hypersurface or trivial-Chow conclusion of Voisin's Theorem 0.6 follows from the construction alone.
- [Vial, *Niveau and coniveau filtrations*, §1.1–1.2, especially Proposition 1.1, Lemmas 1.3, 1.6, and proof of Theorem 1](https://www.math.uni-bielefeld.de/~vial/coniveau11.pdf#page=5): after $H_4(X)\simeq H^4(X)$ his $\widetilde N^1H_4$ is the sum of **unprojected** surface images. It lies in $N^1$; taking linear sections does not supply the needed inverse Lefschetz map for arbitrary threefold supports. With algebraic $p_H$, functoriality yields $p_H\widetilde N^1=P\cap\widetilde N^1$. This is not the graded piece modulo $\widetilde N^2$. Vial's Theorem 1 assumes his property involving $B(X)$ and auxiliary conditions (automatic in dimension four **given** $B(X)$), uses source polarizations and a Cayley–Hamilton inverse for graded projectors. Theorem 2 and Lemma 1.10 add a nilpotence hypothesis for Chow lifts. VII.2 does not need that whole theorem; it uses primitive signs and rational sums of squares to get a single transpose-square factorization on a prescribed image.
- [Laterveer–Nagel–Peters, Definitions 3.2, 3.6, Corollary 3.5 and Remark 4.7](https://arxiv.org/pdf/1709.10259#page=10) explicitly distinguish algebraic polarized adjoints with invertible composite from Voisin's scalar transpose pairing. That distinction is precisely why the sign change, rational normalization and connected-source construction require proof. The comparison is not a priority claim.

