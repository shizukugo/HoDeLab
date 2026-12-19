# IX.107b · Two graph modifications: full primitive rank, and a separate one-step miss

I use the tensor convention of `research/proofs/ix-semireg-seed.md`: raise the first index of the Mukai tensor by $Q((a,x,b),(a',x',b'))=xx'-ab'-ba'$. The resulting operator is $M$, not the usual integral-transform operator. Write $p=(0,0,1)$, $e=\dim\ker(M^\dagger M-2)$, $j=\mathrm{ext}^1(E,E)$, and $c_E=\chi(E,E)$. The proposed isotropic test is treated as a **target**, not an input theorem. All surfaces below are smooth projective complex K3s.

I get two actual simple gluable perfect sheaves. The larger eigenspaces below are *not* assertions of larger deformable families.

| construction | signature of the entire two-eigenspace | $e$ | $c_E$ | $j$ | $c_E+2j$ | target $49-e$ |
|---|---:|---:|---:|---:|---:|---:|
| rank-three elementary transformation (§1) | $(2,19)$ | 21 | 28 | 14 | 56 | 28 |
| two positive-divisor modifications of the cyclic quartic (§3) | $(2,13)$ | 15 | 24 | 6 | 36 | 34 |

In **both** rows I give actual untwisted equivalences, rational adjustments where needed and explicit ample perpendiculars. In the first row the source is precisely the rational primitive degree-two form; the target is its double. In the second row the numerical excess over the proposed test is just **two**, the smallest possible positive excess for this $e$. Neither row passes. In fact one can see a nonzero evaluation on a tangent in the Gram kernel in each row. Merely dropping $j$ would give the wrong conclusion even with the right primitive form, the right Euler number and ample perpendiculars.

Section 2 classifies the extra line for two graph line twists and one exterior term of arbitrary positive factor ranks on the rank-twenty order-four model. At Euler $\le28$ an extra **negative** line is impossible with equal ranks, even for unequal point ideals or after arbitrary changes of the two graph twists. A rank imbalance and a spherical numerical factor are necessary for simple factors. The rank-three example realizes the remaining alternative, not just its rational form.

## 1. A rank-three kernel with $e=21$, Euler 28 and ordinary ample placement

### The surface and the extensions

Take the double cover $S$ of $\mathbf P^1\times\mathbf P^1$ with smooth branch of bidegree $(4,4)$ odd under simultaneous sign change of the two affine coordinates. Write $F,G$ for the ruling pullbacks, $F^2=G^2=0$, $FG=2$, and $g$ for the lift multiplying the cover coordinate by $i$. The odd subsystem has just the four corners as base locus, and the linear terms there span the two cotangent directions. Bertini thus gives smooth choices. All corners are on the branch; $g$ has precisely four isolated fixed points, with no tangent eigenvalue one (the two eigenvalues are $-1$ and a primitive fourth root). Its square is the deck involution. By transfer, its square acts as $-1$ on $T_0=\langle F,G\rangle^\perp\subset H^2(S,\mathbf Q)$. These facts do not require a generic Picard number. Compare `research/proofs/ix-fm-seed.md`, §2.

Set $D=F-2G$ and use the lines $L_0=\mathcal O$, $L_1=\mathcal O(D)$. Take three reduced points $Z$ with distinct images under the $G$-pencil and put $K=I_Z(2G)$. The double-cover splitting gives $h^0(2G)=3$ and evaluation at these three points is invertible. Construct the torsion-free sheaf $W$ by
\[
 0\longrightarrow K\longrightarrow W\xrightarrow{(q_0,q_1)} L_0\oplus L_1\longrightarrow0
\]
with **both** extension classes nonzero. Here
\[
 v(K)=(1,2G,-2),\qquad v(W)=(3,F,-4),\qquad v(W)^2=24.
\]
Indeed $\mathrm{Hom}(K,L_i)=\mathrm{Hom}(L_i,K)=0$. For the first equality use $I_Z^*=\mathcal O$ and for the second use the point condition at $i=0$; all other noneffectivities follow by a negative ruling intersection. The two lines are also Hom-orthogonal. Riemann–Roch and duality give $\mathrm{ext}^1(L_i,K)=1,9$ respectively. The endomorphisms of $W$ preserve $K$, act diagonally on the quotient, and the two nonzero extension entries force all three scalars equal. The Hom vanishings exclude any remaining endomorphism. Also
\[
 \mathrm{Hom}(K,W)=\mathbf C,\quad \mathrm{Hom}(L_i,W)=0,\quad
 \mathrm{Hom}(W,L_i)=\mathbf C q_i,\quad
 \mathrm{ext}^1(W,L_i)=2,10.
\]
The second equality uses the nonzero entries of the extension. For the last one $\chi(W,L_i)=-1,-9$.

On $S\times S$ put $N=\mathcal O\boxtimes W$ and $C=\Delta_*L_0\oplus\Gamma_{g*}L_1$, taking the graph lines from the **second** factor. Define
\[
  0\longrightarrow E\longrightarrow N\xrightarrow{f} C\longrightarrow0
\]
using the two quotients followed by restriction to the respective graphs. This map is onto: it factors through the pulled-back direct sum of the two lines and then the two separate restriction maps. Thus $E$ is a rank-three torsion-free sheaf, perfect and gluable.

### Exact self-Ext calculation, including a lower bound for the whole construction

The graph objects are simple and rigid by the regular immersion calculation ($H^1(\mathcal O_S)=H^0(T_S)=0$), their mutual Ext concentrated in degree two of dimension four by transverse intersection. Thus $\chi(C,C)=56$ and $\mathrm{ext}^0(C,C)=2$, $\mathrm{ext}^1(C,C)=0$. Derived restriction gives $\mathrm{Ext}^*(N,C)=\bigoplus_i\mathrm{Ext}^*(W,L_i)$: the graph projection to the second factor is an isomorphism. In particular $\mathrm{Ext}^{0,1,2}(C,N)=0$ by duality. Hence
\[
 c_E=2(-24)+56-2(-10)=28.
\]

More generally take a simple torsion-free $W$ of rank $>1$, two graph lines and two nonzero maps as above, and take the derived fibre even without surjectivity. Then $\mathrm{Hom}(L_i,W)=0$: otherwise composing with $W\to L_i$ gives a nonzero rank-one endomorphism of $W$. Write $d=\mathrm{hom}(N,C)$, $t=\mathrm{ext}^1(N,C)$, $b=\mathrm{ext}^1(W,W)$. The same triangle calculation gives
\[
 \mathrm{end}(E)=\mathbf C,\qquad j=d-2+b-\operatorname{rank} P,\qquad
 P:\mathrm{Ext}^1(W,W)\longrightarrow\bigoplus_i\mathrm{Ext}^1(W,L_i),
 \quad P=(q_i)_*.
\]
Indeed $\mathrm{Hom}(E,N)$ and $\mathrm{Ext}^1(E,N)$ identify with the corresponding groups out of $N$, by the three vanishings from $C$ to $N$. Also $\mathrm{Hom}(E,C)$ is the quotient of $\mathrm{Hom}(N,C)$ by the two independent graph maps, and $\mathrm{Ext}^1(N,C)\to\mathrm{Ext}^1(E,C)$ is injective. Apply $\mathrm{Hom}(E,-)$ to the triangle; the scalar map to $\mathrm{Hom}(E,C)$ is zero. These give the formula and also no negative self-Ext, since $\mathrm{Hom}(C,C)\to\mathrm{Hom}(N,C)$ is injective. As $\chi(N,N)=4-2b$,
\[
 \boxed{c_E+2j=56+2(t-\operatorname{rank}P)\ \ge 56.}
\]
This also permits a line on the first factor by tensoring it away. It does not apply to a general complex in the same numerical class.

Here $b=26$ and $P$ is onto. In the sequence from $K\to W\to L_0\oplus L_1$, the map $\mathrm{Ext}^2(W,K)\to\mathrm{Ext}^2(W,W)$ is an isomorphism by duality and $\mathrm{Hom}(K,W)=\mathbf C$. Therefore $j=14$, attaining the lower bound. In particular changing the point conditions or the two arrows in this type of construction cannot get down to the proposed test.

### Matrix and ordinary placement

Graph GRR gives $v(\Gamma_{g*}L)=\Gamma_{g*}\exp(c_1L)$ in graph coordinates. On $T_0$ the map is $-(1+g_*)$ of multiplier two. On $U\oplus\langle F,G\rangle$, in $(a,p_1 F+q_1G,b)$ coordinates, the matrix and the form defect are
\[
 M=\begin{pmatrix}-1&0&0&-3\\0&-2&0&-1\\-2&0&-2&0\\0&4&-2&6\end{pmatrix},\qquad
 M^t Q M-2Q=\begin{pmatrix}0&12&-2&12\\12&0&4&12\\-2&4&0&-2\\12&12&-2&36\end{pmatrix}.
\]
The leading $3\times3$ minor is nonzero, and the kernel is generated by
\[
 x=(4,F-6G,-2),\quad x^2=-8,\qquad Mx=2y,\quad y=(1,2G,2),\quad y^2=-4.
\]
Thus $e=21$. The perpendicular primitive isotropic Mukai vectors on the two sides are
\[
 w_X=(1,-G,0),\qquad w_Y=(1,F+G,2).
\]
Both have algebraic divisibility one. Tensor on the two factors by $G$ and $-F-G$ respectively, then apply the spherical twist at $\mathcal O$ on each factor. Its Mukai action is $(r,D,s)\mapsto(-s,D,-r)$. These actual equivalences carry $w_i$ to $-p$ and $x,y$ to
\[
 (0,F-2G,-4),\qquad (0,G-F,-1)
\]
respectively. Finally use rational divisor exponentials with classes $-(F-2G)/2$ and $-(G-F)/4$ on the two sides. They kill the last coordinates and fix $T_0$. The ordinary perpendiculars are generated by
\[
 h_X=F+2G,\qquad h_Y=F+G,
\]
ample by finite pullback, of squares eight and four. No integral lift of a rational rotation was used. In $H^2_{\mathbf Q}\simeq3U\oplus\langle-1\rangle^{16}$ their perpendiculars are $2U\oplus\langle-1\rangle^{16}\oplus\langle-2\rangle$ and its double by cancellation. The adjoint preserves the paired blocks by the eigenvector equation. This is the full requested **placement**, not the missing deformation.

There is even a direct first-order obstruction in the original $T_0$ directions. If evaluation on $E$ of a degree-two Hochschild input vanishes, naturality on $C\to E[1]$ makes evaluation on $C$ factor through a map $C\to N[2]$, which is zero. On a pair of ordinary tangents in $T_0^{1,1}$ this forces both graph periods to be preserved, hence the tangents must be related both by the identity and by the phase-normalized $g_*$. On $T_0^{1,1}$ the two $g_*$ eigenspaces have dimensions nine each (subtract the period and conjugate-period lines). The period graph of $-(1+g_*)$ includes tangents violating this simultaneous condition. Those directions are unchanged by the displayed algebraic operations on $T_0$. In particular even the Euler-28 realization does not give the proposed lift.

## 2. The unequal-rank conic for two graph twists

Here keep the rank-twenty model of §1. Let the class be the difference of $A\boxtimes B$ and two graph lines, with $r_X=\operatorname{rk} A>0$, $r_Y=\operatorname{rk} B>0$, and let all divisor entries be in $\langle F,G\rangle$. It is sufficient to classify the class **within this ansatz**; the statements about Ext in §1 required actual arrows. Set
\[
 \bar n=1+v(A)^2/2,\quad \bar m=1+v(B)^2/2,\quad R=r_Xr_Y,\qquad
 n=1-(1-\bar n)r_Y/r_X,\quad m=1-(1-\bar m)r_X/r_Y.
\]
Apply the rational divisor twists killing both exterior first classes. Write $D_i$ for the two graph divisor classes **after** subtracting the two exterior slopes on the graphs (the action here fixes the plane). Define
\[
 S=R(D_0^2+D_1^2)/2,\qquad D=\sqrt R(D_0+D_1),\quad d=D^2/2,
 \qquad B_0=S-2nm.
\]
Conjugation on both sides by $(a,z,b)\mapsto(a/\sqrt R,z,\sqrt R b)$ is just a computational isometry, not an equivalence. On the four-dimensional remainder the map becomes
\[
 (a,z,b)\longmapsto (U_1 a-b,\ aD-2z,\ -t a-Dz+V_1 b),
 \quad U_1=1+n,\quad V_1=1+m,\quad t=(1-n)(1-m)-S.
\]
Consequently $c_E=52-2B_0$; the entire range $c_E\le28$ is $B_0\ge12$. In this range an extra eigendirection exists **iff**
\[
 \boxed{2(\rho^2+w^2)=L^2,\qquad L=S-2,\quad w=n-m,\quad \rho=d-S-n-m.} \tag{1}
\]
When it exists it is unique, nondegenerate, and **negative iff $S<2$**. No $e=22$ is possible in that Euler range. To pass the rank-21 rational form test its norm must be in $-\mathbf Q^{\times2}$ or $-2\mathbf Q^{\times2}$; the following explicit norm determines which.

Indeed put $k=1-n$. The eigen-equations first force $z=(ka+b)D/2$. The remaining matrix on $(a,b)$ has rows
\[
 (-B_0+kd,\ d-2V_1),\qquad
 (-2U_1t+(k^2-2)d,\ -B_0+kd).
\]
Expansion of its determinant gives (1). Unless the first row is zero, take $a=d-2V_1=L+w+\rho$, $b=B_0-kd$. Undo the computational isometry and divide the vector by $\sqrt R$; this gives rational coordinates $(a,(ka+b)(D_0+D_1)/2,b/R)$. Its norm is
\[
 \frac{a}{2R}\left[L(L+4)-4(n+m)\rho\right]. \tag{2}
\]
For the simplification use $ka+b=L+2w$ and $2(L+w+\rho)(L+w-\rho)=(L+2w)^2$. The bracket is positive: $4(n+m)\rho\le 2((n+m)^2+\rho^2)=L^2+8nm$, so the bracket is at least $4(B_0-2)$. Also $L\ne0$, since otherwise (1) gives $n=m$ and $B_0=2-2n^2$. Thus $L+w$ has the sign of $L$, and so does its nonzero factor $a=L+w+\rho$ by the product identity. If $a=0$ then $L+2w=0$, so the first row is zero. In this case $B_0=2kV_1$, the lower left entry is $-4w\ne0$, and $(a,b)=(0,1)$ gives norm $V_1/R$. Since $kV_1\ge6$ and $w=2-k-V_1$, this too has the sign of $L$.

For simple gluable surface factors $\bar n,\bar m\ge0$ by surface duality. If the extra line is negative we need $2nm<2-B_0\le-10$. Hence one normalized parameter must be negative, forcing the corresponding barred parameter to be zero and its factor rank strictly **smaller** than the other. This excludes equal-rank corrections, including arbitrary twists of two point ideals with unrelated lengths. In the rank-three construction $(\bar n,\bar m)=(0,13)$, $(n,m)=(-2,5)$, $(S,d)=(-8,-4)$, $B_0=12$, and $(L,w,\rho)=(-10,-7,1)$. In particular the negative alternative is realized by genuine graph line twists and a genuine simple exterior factor. One can make both original graph twists nontrivial, even of positive square, by an overall integral line twist without changing (1), (2) or Ext.

## 3. A different actual kernel just two units outside the test

### Geometry on the cyclic quartic

Now $S$ is the cyclic quartic of `research/proofs/ix-semireg-seed.md`, §2. Use $g$, $H$, $\pi:S\to D_7=S/g^2$, $h=-K_{D_7}$ as there; $D_7$ is the degree-two del Pezzo, the blowup of the plane at seven points in general position. Denote the plane and exceptional classes by $l,e_1,\ldots,e_7$, and use upper case for pullbacks of the following classes:
\[
 f=l-e_3,\qquad b=l-e_4,\qquad d=f+b,\qquad p_0=e_1+e_2,
 \qquad (F,B,D,P)=\pi^*(f,b,d,p_0).
\]
In particular $F,B$ are pencils of square zero with $FB=2$; $P$ is a sum of two disjoint smooth rational curves and $FP=0$. Indeed the branch of $\pi$ belongs to $|2h|$; choose the quartic with simple bitangent contacts so the two exceptional pullbacks are smooth double covers of lines branched at two distinct points. Such choices exist: a hyperflex is codimension at least one by counting the four linear contact conditions for a fixed flag versus the three-dimensional flag space. The action induced by $g$ on $D_7$ is the deck involution of its double plane, hence $g^*\pi^*z=\pi^*((hz)h-z)$ by transfer. The pencil identities and section counts below also follow from $\pi_*\mathcal O_S=\mathcal O\oplus\mathcal O(-h)$.

Let $Z=\Delta\cup\Gamma_g$, $I=I_Z$. I use the proved graph calculation of `ix-semireg-seed`, §2: $I$ is simple rigid with $c_I=32$, and its raised tensor is
\[
 M_0(a,x,b_0)=(a-b_0,-aH-(1+g_*)x,a+Hx+b_0).
\]
For any two divisor classes $A,C$ we use the **scheme union** sequence
\[
 0\to \mathcal O_S(A+g^*C-H)\to\mathcal O_Z(A,C)\to \mathcal O_S(A+C)\to0. \tag{3}
\]
Consider the two exterior lines
\[
 N_1=\mathcal O(-F,-D),\qquad N_2=\mathcal O(-P,-F).
\]
They are orthogonal in all Ext degrees since $F-P$ has square $-4$ and degree zero against $H$, so it and its negative have no cohomology by Riemann–Roch. I claim
\[
 \mathrm{Ext}^k(N_i,I)=0\quad(k\ne1),\qquad
 (\mathrm{ext}^1(N_1,I),\mathrm{ext}^1(N_2,I))=(6,2).\tag{4}
\]

For $N_1$ the two surface terms of (3) are $3H-B$ and $2F+B$, with only $H^0$ of dimensions eight and six. The second is big nef. For the first, $3h-b$ is ample: each negative irreducible curve is exceptional by adjunction, and $b$ has degree at most two on such a curve. Indeed project to $h^\perp$: the projections have squares $-2,-3/2$, so the degree differs from one by at most $\sqrt3$. The positive cone handles the nonnegative curves. Use vanishing for big nef divisors on the smooth K3 and Riemann–Roch; also $h^0(F)=2$, $h^0(D)=4$ with no higher cohomology. The eight ambient sections restrict injectively to the union. To see this, a section of $\mathcal O(F,D)$ is a linear combination of the two pencil sections in the first variable with coefficients in the second. On the two graphs over a common second point $y$ the evaluations are at $y$ and $g^{-1}y$. These span for general $y$, because the two maps to the pencil line have distinct line classes $F$ and $2H-F$. Hence both coefficients vanish if the section vanishes on the union. This proves the first calculation.

For $N_2$ the left term of (3) is $P+H-F$, pulled from the conic pencil $2l-e_4-e_5-e_6-e_7$, with cohomology $(2,0,0)$. The right term $P+F$ has cohomology $(2,2,0)$ by restricting to the two components of $P$: both restrictions are $\mathcal O_{\mathbf P^1}(-2)$. Similarly $P$ has cohomology $(1,1,0)$; its $H^1$ maps to a line in $\mathbf C^2$ with both entries nonzero. Indeed the connecting map to $H^2(\mathcal O_S)$ on each component is nonzero by duality to restriction of constants. Multiplication by the two sections of $F$ thus gives an isomorphism
\[
 H^1(P)\otimes H^0(F)\longrightarrow H^1(P+F),
\]
where cohomology here denotes that of the indicated line bundles. The two exceptional components lie in distinct fibres of the pencil of lines through point three. Also the ambient two sections map isomorphically to $H^0(P+F)$ by multiplication by the section of $P$. Applying (3) and then the ideal sequence gives the second calculation of (4).

Choose any extension with both entries nonzero:
\[
 0\longrightarrow I\longrightarrow E'\longrightarrow N_1\oplus N_2\longrightarrow0.\tag{5}
\]
It is a simple torsion-free sheaf: there is no Hom in either direction between $I$ and the quotient, the quotient has just the diagonal scalars, and the two entries force all three scalars equal. It is perfect and gluable. Its Euler number is $32+4+4-2(6+2)=24$. By duality (4) gives no reverse Ext in degrees one or two. The long exact sequences give $\mathrm{Ext}^1(E',E')$ equal to the eight-dimensional space of entries modulo the two independent rescalings: more explicitly $\mathrm{Ext}^1(E',I)$ is the entry space modulo the joint extension line, $\mathrm{Hom}(E',N_1\oplus N_2)=\mathbf C^2$ maps onto one more line there, and $\mathrm{Ext}^1(E',N_1\oplus N_2)=0$. Thus $j=6$. This is an actual $\mathbf P^5\times\mathbf P^1$ family of extension choices, not a virtual subtraction of classes.

### The thirteenth negative direction

The $g^2$-anti-invariant $T_0$ in ordinary $H^2$ now has signature $(2,12)$. On it $M'=M_{E'}$ is unchanged from $M_0$, of multiplier two. On $U\oplus\pi^*H^2(D_7)$ the positive plane
\[
 R=\{z(a,b_0)=(a,-(a+b_0)H/2,b_0)\}
\]
has form $a^2+b_0^2$, and $M_0$ acts on it by $J=\left(\begin{smallmatrix}1&-1\\-1&-1\end{smallmatrix}\right)$, zero on its perpendicular $D_-$. Let $v_i,u_i$ be the Mukai vectors of the first and second factors of $N_i$ and use the same lower-case letters without indices for the two-column maps. Then $M'=M_0+uv^\dagger$. Projection to $R$ gives the matrices
\[
 V=\begin{pmatrix}1&3\\1&1\end{pmatrix},\qquad U_0=\begin{pmatrix}1&1\\3&1\end{pmatrix},\qquad
 K=v_{D_-}^\dagger v_{D_-}=\begin{pmatrix}-4&-4\\-4&-12\end{pmatrix},\qquad
 u^\dagger u=\begin{pmatrix}-2&-2\\-2&-2\end{pmatrix}.
\]
For clarity the $R$ coordinates of $(a,C,b_0)$ are $(-b_0-HC/2,-a-HC/2)$. For an eigenvector $s$ in this ten-space put $\lambda=v^\dagger s$, $\mu=u^\dagger M's$ and $A=V^{-1}J U_0$. Project the equation $(M')^\dagger M's=2s$ onto the two summands. It gives
\[
 \mu=-A\lambda,\qquad 2s_{D_-}=v_{D_-}\mu,\qquad V^ts_R=\lambda-K\mu/2.
\]
The defining equation for $\mu$ now reads
\[
 (A+A^t+u^\dagger u+A^t K A/2)\lambda=
 \begin{pmatrix}-48&-24\\-24&-12\end{pmatrix}\lambda=0.
\]
Thus there is at most one extra direction. Explicitly it is
\[
 x=(-1,F-P,-1),\quad x^2=-6,\quad v^\dagger x=(2,-4)^t,
 \qquad y=M'x=(-2,H+2F-2B,0),\quad y^2=-12.
\]
Substitution gives the eigen-equation, proving $e=15$ and signature $(2,13)$.

### Points, walls and obstruction

Put $L=\pi^*(e_1+e_2-e_3)$ of square $-6$, $C=L-F+P$ and $L'=H+2F-2B$. The primitive isotropic algebraic vectors $(1,C,C^2/2)$ and $(1,0,0)$ are perpendicular to the two active spaces: on the first side $(C+F-P)^2=-6$ gives the required pairing. Tensor on the first side by $-C$, then apply the spherical twist at $\mathcal O$ on both sides. The point vectors go to $-p$, and $x,y$ go to $(0,L,1),(0,L',2)$. The rational divisor adjustments $L/6,L'/6$ make both spaces ordinary, leaving $T_0$ unchanged. Ample perpendiculars are
\[
 3H+L,\qquad 2H+F-B.
\]
Indeed both are pulled from positive classes on the del Pezzo in the ample component, perpendicular to the claimed lines by direct multiplication. For an exceptional curve $E_0$, $(e_1+e_2-e_3)E_0\ge 1/2-\sqrt{(7/2)(3/2)}>-2$ by projection off $h$; also $|(f-b)E_0|\le\sqrt3<2$. Both divisors therefore meet every negative curve positively, and positivity against all others follows by the positive cone. Nakai and finite pullback suffice. No assumption that the marked period is Picard-generic is needed for these perpendiculars.

Here $\mathrm{ext}^2(E',E')=34$ whereas the cap rank is $46-15=31$. The three-dimensional remainder cannot be replaced by the nondegenerate line in the proposed criterion. In fact take the degree-two Hochschild input represented in the period coordinates of `ix-semireg-seed`, §1, by $(x,y/\sqrt2)$ after phasing the periods. It lies in the Gram kernel. If its evaluation on $E'$ vanished, evaluation on the quotient $N=N_1\oplus N_2$ would vanish: the map $\mathrm{Ext}^2(N,N)\to\mathrm{Ext}^2(E',N)$ is injective because $\mathrm{Ext}^1(I,N)=0$, and evaluation is natural. But on $N_1$ the first-factor cap component is nonzero since $Q(v_1,x)=2$ (the two factors land in distinct summands). Thus even at the central Hochschild level there is a genuine missing vanishing. This is not a case where rigidity, twisting or the presence of an extra eigenline implies semiregularity.

## 4. Scope of the remaining problem

The first row supplies an integral tensor of a simple sheaf with the desired primitive form, ordinary ample placement and exact Euler 28. For that class a simple gluable realization with $j=0$ instead of $14$ would meet the numerical target; §1 rules it out for that entire type of one-arrow realization. In §3 a simple gluable realization in the same class would need $j\le5$ instead of $6$; the cap lower bound forces $j=5$ if the test is met. The extensions (5) all have six. Even a successful replacement in §3 would have thirteen, not nineteen, negative directions. These are failures of actual deformation tests, not obstructions to unrelated complexes or to the Hodge conjecture. No cycle on a Picard-one mixed pair is inferred from these calculations.
