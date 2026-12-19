# IX.91 · McKay symbols on a Hilbert square, and a one-arrow obstruction

Independent cohomological proof and scope of the one-arrow obstruction. For the actual ideals see [IX.75](../proofs/ix-hilbert-cubic.md) and [IX.88](../proofs/ix-nine-orbit.md).
All varieties here are complex and projective. Cohomology is rational unless indicated. I use the cup sign on the K3 middle cohomology and the **positive** half exceptional class $\delta$ of IX.75. The formulas below are for an actual equivalence from the equivariant category, not for a cohomological guess at its image.

**Two conclusions.** For the negative Mukai vector of $P-\operatorname{Ind}K$ the two diagonal blocks contributed by the induced term have the **same** sign: $+(M+M^\dagger)$ and $+\operatorname{tr}(M)/2$. More importantly, any single cone between $P$ and an induced Fourier–Mukai equivalence kernel has second self-Ext of dimension **at least 21**, in either direction and with arbitrary shifts. Thus even an actually rigid such cone cannot pass the IX.75 injective linear trace test for a seven-dimensional cubic eigenspace. This is not an obstruction to a more complicated object with the same class, or a proof that a particular Hodge deformation is impossible.

## 1. Conventions and the full symbol

Write $V=\widetilde H(S)=\mathbf Q\alpha\oplus H^2(S)\oplus\mathbf Q\beta$ with $\alpha=1,\beta=[\mathrm{pt}_S]$, $Q((r,x,s),(r',x',s'))=xx'-rs'-sr'$. Let $\Lambda_{\mathbf Q}=V\perp\mathbf Q\delta$, $\delta^2=-2$, $x^*=Q(x,-)$, $T_{xy}=xy^*+yx^*$. Coordinates in $V$ are included without changing the signs of the outside axes. Set $X=S^{[2]}$, $G=\langle\tau\rangle$ the transposition, and
\[
 S^2\xleftarrow{p}Y=\operatorname{Bl}_{\Delta}S^2\xrightarrow{q}X,
 \qquad i:R\hookrightarrow Y,\quad \pi:R=\mathbf P(T_S)\to S,
 \qquad q^*\delta=R.
\]
Here $R$ is the ramification divisor. Use $\mathcal D(E)=(q_*Lp^*E)^G$. This is the reverse-kernel equivalence, **not** the inverse of $\mathrm{BKR}=Rp_*q^*$; see [Krug, Introduction and §2.4](https://arxiv.org/html/1612.04348v2#S2.SS4). Equivalently [Taelman, §§7.1, 8.1, Prop. 8.1](https://arxiv.org/html/1906.08081v5#S8.Thmtheorem1) gives
\[
 \mathrm{BKR}^{-1}(E)=\mathcal D(E\otimes\mathrm{sgn})\otimes\mathcal O_X(\delta).
\]
Taelman's $c_1(\mathcal E)$ is our $-\delta$. In the first convention use shifted symbol $B_{\delta/2}T_{\Psi(v_X(\mathcal D E))}B_{-\delta/2}$, equivalently $T_{\Psi(e^{\delta/2}v_X(\mathcal D E))}$, where $B$ is the extended exponential of IX.75 and $\Psi$ is its symmetric tensor map. In the inverse-BKR convention use $B_{-\delta/2}$ instead. Both identify the shifted integral lattice with $V_{\mathbf Z}\perp\mathbf Z\delta$. I use $\Psi([\mathrm{pt}_X])=\beta^2$, not $\beta^2/2$.

Given **any** equivariant perfect $E$, let $N$ be the IX.81 index-raising of the underlying $v_{S^2}(E)$: $a\otimes b\mapsto ba^*$. Thus $N=N^\dagger$. Form the fixed-sector character on $S$
\[
 \operatorname{ch}\big((L\Delta^*E)^+-(L\Delta^*E)^-\big)=u+d+k\beta,
 \qquad \ell=u\alpha+d/2+(u+k/4)\beta .
\]
The eigenspaces are taken on the **derived** restriction. With $\epsilon=+1$ for $\mathcal D$ and $-1$ for inverse BKR, define
\[
 A_\epsilon(N,\ell)=\left(N\oplus\tfrac{\operatorname{tr}N}{4}\right)+\tfrac{\epsilon}{2}T_{\ell\delta}.
 \tag{1}
\]
The shifted **positive** symbol is exactly $A_\epsilon-(\operatorname{tr}N/20)1$. Indeed the trace of (1) is $5\operatorname{tr}N/4$ in dimension 25. For the negative character negate the complete expression. Changing only the linearization by sign negates $\ell$, equivalently conjugates the representative by reflection in $\delta$. Neither convention changes the sign on the K3 block alone.

The equivariant Euler pairing is
\[
 \chi_G(E,E')=\tfrac12\big(\operatorname{tr}(NN')-Q(\ell,\ell')\big).       \tag{2}
\]
This follows by applying ordinary RR to the equivalence images. In the IX.75 normalization $\int_X c^\vee c'=\frac12\operatorname{tr}(T_{\Psi(c)}T_{\Psi(c')})$: check $1,[\mathrm{pt}]$, $x,q_X y$, and the polarized fourth-class formula in IX.75 §2. The two shifts cancel in the pairing. Trace subtraction cancels exactly the product of the two scalar $\delta$ entries, and $\operatorname{tr}(T_{\ell\delta}T_{\ell'\delta})=-4Q(\ell,\ell')$.

In particular let $P=(\mathcal O\boxtimes\mathcal O)_+$, $v=\alpha+\beta$ and $M$ the raised underlying vector of $K$. For $P$, $(N,\ell)=(vv^*,v)$; for $\operatorname{Ind}K$, $(N,\ell)=(M+M^\dagger,0)$. Thus for the **negative** character of $P-\operatorname{Ind}K$ a representative is
\[
 \boxed{\left((M+M^\dagger)\oplus\tfrac{\operatorname{tr}M}{2}\right) - (v+\epsilon\delta/2)(v+\epsilon\delta/2)^*.}                     \tag{3}
\]
Subtract $(\operatorname{tr} M+1)/10$ times the identity to make it trace-free. Its self-Euler is $3+\operatorname{tr}(M^\dagger M)+\operatorname{tr}(M^2)-2Q(v,Mv)$, hence
\[
 \boxed{27+\operatorname{tr}(M^2)-2Q(v,Mv)}
\]
for an equivalence. Here $M$ differs from the usual cohomological transform by precomposing with $(-1,1,-1)$ on the three degree slots, an isometry. Alternatively all three Euler terms follow by Frobenius reciprocity: $\chi(P,P)=3$, $\chi(P,\operatorname{Ind}K)=\chi(K)$, $\chi(\operatorname{Ind}K,\operatorname{Ind}K)=\chi(K,K)+\chi(K,\tau^*K)$. The sign in (3) is checked even by the identity equivalence $K=\mathcal O_\Delta$, whose $M$ is $(-1,1,-1)$, or by induction of $\mathcal O_{S^2}$, which is the sum of the two linearizations of $P$.

## 2. GRR proof including the ramified sector

The inputs on the Hilbert square are [Taelman, Prop. 3.5 and §§7.1–7.3](https://arxiv.org/html/1906.08081v5#S7), in particular $\sqrt{\mathrm{td}_X}=1+5q_X/4+25[\mathrm{pt}_X]/32$. Use [Grothendieck–Riemann–Roch, Borel–Serre](https://numdam.org/item/10.24033/bsmf.1500.pdf). Put $w_i=\operatorname{pr}_i^*\beta$ and $D=[\Delta]$ on $S^2$. Then
\[
 R^2=-p^*D,\quad D^2=24w_1w_2,\quad D(w_1+w_2)=2w_1w_2,
 \qquad q^*q_X=p^*\left(\tfrac45(w_1+w_2)+\tfrac1{10}D\right).
\]
For the first identity, the pulled back length-two diagonal Koszul complex has cohomology $\mathcal O_R$ and, in degree $-1$, the kernel of $\pi^*\Omega_S\to\mathcal O_R(1)$, namely $\mathcal O_R(-1)=\mathcal O_R(R)$. Its second character gives $-R^2$. The next two follow from the normal bundle and restriction. For the last, pull back $25q_X=q_{H^2(X)}^\vee$ using $q^*x=p^*(x_1+x_2)$ for incidence and $q^*\delta=R$. The K3 inverse tensor gives $22(w_1+w_2)+2(D-w_1-w_2)$ and the last summand gives $-R^2/2$.

Since $q$ is locally $h\mapsto h^2$ in the normal direction, $[T_Y]-q^*[T_X]=[\mathcal O(R)]-[\mathcal O(2R)]$ by the cotangent sequence. Thus $\mathrm{td}_Y/q^*\mathrm{td}_X=(1+e^{-R})/2$. Now
\[
 \frac{q^*\sqrt{\mathrm{td}_X}}{p^*\sqrt{\mathrm{td}_{S^2}}}=p^*(1+D/8+5w_1w_2/16),\qquad
 \cosh(R/2)=p^*(1-D/8+w_1w_2/16).
\]
Their product is **one**, including top degree. Consequently
\[
 e^{\delta/2}v_X(\mathcal D\operatorname{Ind}K)
 = e^{\delta/2}v_X(q_*Lp^*K)=q_*p^*v_{S^2}(K).                 \tag{4}
\]
This is an identity for every perfect kernel, with no support or transversality hypotheses.

Write $\kappa=q_*p^*$ on cohomology and $h=\kappa(1\otimes\beta)$. Its pullback is $w_1+w_2$ with $p^*$ understood, since $q^*q_*=1+\tau^*$. For $x,y\in H^2(S)$ the images of $1\otimes1$, $1\otimes x$, $x\otimes y$, $x\otimes\beta$, $\beta\otimes\beta$ are, respectively,
\[
 2,\quad x,\quad xy-Q(x,y)h,\quad q_X x,\quad [\mathrm{pt}_X].
\]
The fourth follows by pairing with every divisor cohomology class. Further $B_h$ acts by $1$ on the K3 middle space and $1/2$ on $\delta$, since $\int h\delta^2=-1$. Thus $T_{\Psi(h)}\equiv T_{\alpha\beta}+\delta\delta^*/4$ modulo scalars. These six cases prove
\[
 T_{\Psi(\kappa(a\otimes b))}\equiv T_{ab}\big|_V\oplus Q(a,b)/2 .
\]
This proves the sum-sector formula: $E\oplus E_{\rm sgn}=\operatorname{Ind}(\mathrm{For}\,E)$.

For the difference sector put $F=Lp^*E$ and argue termwise for equivariant vector bundles. The inclusions $q^*(q_*F)^\pm\to F$ have cokernel $i_*((F|_R)^\mp)$ on forgetting the equivariance. Locally a basis of eigenvectors at the fixed divisor lifts to eigenframes by averaging; the mismatched coefficients are precisely the multiples of $h$ in a double-cover chart. Taking the difference gives in ordinary K-theory
\[
 q^*\big[\mathcal D(E)-\mathcal D(E_{\rm sgn})\big]
 =i_*\pi^*\big[(L\Delta^*E)^+-(L\Delta^*E)^-\big].
\]
For $t=R|_R$, GRR multiplies the character on $R$ by
\[
 \frac{e^{t/2}}{\mathrm{td}(t)}\, i^*q^*\sqrt{\mathrm{td}_X}
 =(1+t^2/24)(1+5\pi^*\beta)=1+4\pi^*\beta,
\]
since $t^2=-24\pi^*\beta$. As $q^*(\delta x)=2i_*\pi^*x$ and $q^*(\delta q_X)=4i_*\pi^*\beta$, the shifted character of the difference is $u\delta+\delta d/2+(u+k/4)q_X\delta$. Its symbol is $T_{\ell\delta}$. Half the sum and half the difference give (1). The conversion to inverse BKR follows from §1, and agrees with [Taelman, §8.3, (10)](https://arxiv.org/html/1906.08081v5#S8.SS3) on the difference of the two linearizations of an exterior square.

### Examples of the fixed sector

* For the natural Koszul linearization of $A\boxtimes A$ put $a=v_S(A)$. The restriction trace is the second Adams character: in a line splitting the off-diagonal pairs cancel and each diagonal line is squared, including the Koszul sign for shifts. Thus $(N,\ell)=(aa^*,a)$. For $a^2=-2$ (1) is precisely $(a+\epsilon\delta/2)(a+\epsilon\delta/2)^*$. For other squares add $(a^2+2)/4$ times the projector onto $\delta$ to this expression.
* For $E=(\Delta_*A)_\eta$ with sign $\eta\in\{+1,-1\}$, write $\operatorname{ch}(A)=r+d+k\beta$ and $J=(-1,1,-1)$ by degree. Then
\[
 N=rJ+T_{d\beta}+k\beta\beta^*,\qquad
 \ell=\eta(4r\alpha+2d+(k-2r)\beta).
\]
Indeed $v_{S^2}(\Delta_*A)=\Delta_*\operatorname{ch}(A)$ by Todd cancellation. In the restriction, transposition is $-1$ on the two conormal directions, cancelling the alternating signs in the Koszul terms. The trace multiplier is $1+\operatorname{ch}(\Omega_S)+1=4-24\beta$. With $j=q i$ the branch inclusion, $\mathcal D((\Delta_*A)_+)=j_*\pi^*A$ and $\mathcal D((\Delta_*A)_-)=j_*(\pi^*A\otimes\mathcal O_R(-1))[1]$ by the same excess calculation. Ordinary underived restriction would miss these terms.

## 3. The integral congruence (topological scope only)

Writing a shifted symbol uniquely modulo scalars as (1), its exact lattice for the topological $K^0(X)$-image is
\[
 N=N^\dagger\in\operatorname{End}(V_{\mathbf Z}),\qquad \ell\in V_{\mathbf Z},\qquad
 Q(\ell,x)\equiv Q(Nx,x)\pmod2 \quad(x\in V_{\mathbf Z}).                 \tag{5}
\]
In particular these are necessary for any actual algebraic object. This is **not** an existence statement for an algebraic, simple or rigid object. Uniqueness over $\mathbf Q$ follows since $N=cI_{24}$ would put $6c$ on $\delta$, not $c$ unless $c=0$.

Here is a lattice proof, using the [Atiyah–Hirzebruch differentiable RR theorem](https://hirzebruch.mpim-bonn.mpg.de/id/eprint/158/1/21_Riemann-Roch%20theorem%20for%20differentiable.pdf) in the complex orientation, cf. [Taelman §6.1](https://arxiv.org/html/1906.08081v5#S6.SS1). There is an integral basis $a_i$ of $V_{\mathbf Z}$ consisting of $a_D=\alpha+D+(1+D^2/2)\beta$ for integral $D$. Use $D=0$, a basis of $H^2$ containing a hyperbolic pair $e,f$, and $D=e+f$; the alternating difference recovers $\beta$. In the $\epsilon=+$ coordinates the line classes on $X$ with topological Chern classes $D,D-\delta$ give $(a_Da_D^*,\pm a_D)$ by IX.75's exponential formula for $v(\mathcal O_X)$. For $i<j$, topological $q_!p^*$ on the exterior product of the two line classes on $S$ gives $(T_{a_i a_j},0)$ by (4). These generate all of (5): write the integral symmetric tensor using the diagonal and symmetric mixed basis, then the congruence says exactly that $\ell$ equals the diagonal coefficient vector modulo $2V_{\mathbf Z}$, and differences of signs give all $2a_i$.

The lattice just generated is unimodular for (2). Before dividing the pairing by two, the symmetric tensor lattice has absolute determinant $2^{276}$, since the orthogonal product metric identifies it integrally with the symmetric tensor lattice of the dual basis by unimodularity of $V$, and each of the $\binom{24}2$ mixed generators pairs with its dual by $2$. Adding the $V$ part changes the absolute determinant by one as a factor. Dividing the pairing by two costs $2^{324}$; imposing the congruence has index $2^{24}$ and restores determinant one. Every topological class has integral index pairing with these generators and hence belongs to this lattice. This also gives an intrinsic check on the factors $1/4$ and $1/2$ in (1). For example $\operatorname{tr}N$ is even; $2A_\epsilon$ is integral and its reduction mod two has image contained in the $\delta$ line.

## 4. The one-arrow obstruction

Let $A,B$ be two objects of $D^b_G(S^2)$, $f:A\to B$, $I=\operatorname{Cone}(f)[-1]$. The category is 4-Calabi–Yau: the transposition preserves the product volume form, or use the equivalence with $X$. Use the three-column endomorphism spectral sequence of the twisted sum $A\oplus B[-1]$, with differential on morphisms the original differential plus the commutator with $f$. At total degree $n$ its first page has columns
\[
 L^n=\operatorname{Ext}^{n+1}(B,A),\quad
 D^n=\operatorname{Ext}^n(A,A)\oplus\operatorname{Ext}^n(B,B),\quad
 U^n=\operatorname{Ext}^{n-1}(A,B).
\]
This follows by filtering matrix entries by target column minus source column. The first differential out of the middle is $R_n:D^n\to\operatorname{Ext}^n(A,B)$ given by the two compositions with $f$ with the commutator signs. The first differential into $D^n$ is transpose to $R_{4-n}$ under Serre duality, with the supertrace sign on the shifted summand. Indeed this is cyclicity of trace applied to the commutator. In particular $D^2$ has the orthogonal sum of the two Serre forms with opposite signs. The incoming image $L\subset D^2$ is totally isotropic: $L^\perp=\ker R_2$ and $d_1^2=0$. No later differential touches the middle column. Thus for any nondegenerate subspace $D_0\subset D^2$,
\[
 \operatorname{ext}^2(I,I)\ \ge\ \dim D^2-2\dim L
 \ \ge\ \dim D_0-2\operatorname{rank}(R_2|_{D_0}).                  \tag{6}
\]
For the second inequality project $L$ orthogonally to $D_0$; its image has rank $\operatorname{rank}(R_2|_{D_0})$ and its kernel is isotropic in $D_0^\perp$, of dimension at most half that complement. These arguments require no sheaf or positivity assumptions.

Now take $A=P$ and $B=\operatorname{Ind}K$ for an equivalence kernel $K$. In $D^2$ use
\[
 D_0=\operatorname{Ext}^2_G(P,P)\ \perp\ \operatorname{Ext}^2(K,K)_{\rm diag}.
\]
The first space has dimension one, generated by the sum of the two $H^2(\mathcal O_S)$ actions. In the induced object the diagonal copy acts on $K\oplus\tau^*K$ by $y\oplus\tau^*y$; its Serre pairing is nondegenerate since the trace is twice the ordinary trace up to common normalization, with cross entries orthogonal. Its dimension is 22: convolution with $K$ identifies the self-Ext of $\mathcal O_\Delta$ with that of $K$. For the diagonal the Koszul local Ext sheaves are $\wedge^i T_S$, giving dimensions $1,0,22,0,1$ by the K3 Hodge numbers and the local-to-global sequence. For the kernel calculus see [Căldăraru–Willerton §§1.2, 3.2](https://arxiv.org/html/0707.2052#S3.SS2); the adjoint kernel is inverse here, since the unit and counit are isomorphisms after applying to every point sheaf, so their kernel cones have zero derived restrictions on all source fibres.

Crucially, $\operatorname{rank}(R_2|_{D_0})\le1$, not 2 or 22. Under induction adjunction $f$ is $s:\mathcal O\boxtimes\mathcal O\to K$. Let $\eta\in\operatorname{Ext}^2(\mathcal O_\Delta,\mathcal O_\Delta)$. All $y\in\operatorname{Ext}^2(K,K)$ are obtained by convolution on **one** leg with $\eta$. By interchange, $y\,s$ equals $s[2]$ composed with the action of $\eta$ on that leg of $\mathcal O\boxtimes\mathcal O$. The latter lies in the single line $H^2(\mathcal O_S)$ on that leg, since the opposite factor is untouched. Moreover the line is attained there by $\eta=\Delta_*h$, $h\in H^2(\mathcal O_S)$. Convolution on the **other** leg also gives all $y$. Consequently the spans of the two leg compositions with $s$ are the very same subspace of dimension at most one, containing also the composition with their invariant sum. The argument is unchanged for an arrow in reverse or arbitrary shifts, since degree two is even.

For $P$ no cap theorem is needed for this rank bound. Equation (6) gives the unconditional estimate
\[
 \boxed{\operatorname{ext}^2(I,I)\ge 23-2=21.}                   \tag{7}
\]
The same bound holds for either linearization of $F\boxtimes F$ in place of $P$ when $F$ is spherical. The two images from convolution must coincide by surjectivity onto $\operatorname{Ext}^2(K,K)$. If their common image after composition is nonzero, it contains both leg compositions because each leg space is a line. If it is zero, only the one-dimensional invariant $\operatorname{Ext}^2_G(F\boxtimes F,F\boxtimes F)$ can contribute. More generally if $B$ contains $m$ induced equivalence summands along with arbitrary other direct summands, use only the $m$ diagonal $K_i$ spaces to obtain a lower bound $20m$ for one arrow from $P$; without additional summands include $P$ as well to obtain $20m+1$.

The linear cap rank in IX.75 is $25-e$, $e$ the dimension of the eigenspace of the period eigenvalue (geometric multiplicity). A cubic seven-space gives $e\ge7$, hence rank at most 18. This contradicts injectivity of the outgoing linear trace for every cone in (7), irrespective of numerical Euler coincidences. In particular a simple rigid such cone with no negative self-Ext would have $\chi\ge23$, never the required $20$ or $19$ for $e=7$ or $8$. A second independent gluing, or a genuine fixed-sector correction that **changes the object**, is not covered by (7).

## 5. Actual simplicity and rigidity, distinct from the cap test

For a practical criterion let $A=P$, $B=\operatorname{Ind}K$ as above, $f\ne0$. Put $a_j=\mathbb H^j(S^2,K)=\operatorname{Ext}^j_G(P,B)$, $b_j=\operatorname{Ext}^j(\tau^*K,K)$. Suppose $a_j=0$ outside $0\le j\le2$ and $b_j=0$ for $j\le0$. Then $I$ is simple with no negative self-Ext. Indeed the only relevant term in degree zero is $\ker R_0$ in the two scalar endomorphisms, a line. In degree one the same spectral sequence gives the exact dimension formula
\[
 \operatorname{ext}^1(I,I)=\dim a_0-1+\dim\ker(R_1:b_1\to a_1)
 +\dim\ker\big(d_2:(\operatorname{coker}R_2)^*\to\operatorname{coker}R_1\big).       \tag{8}
\]
Here $R_1$ is composition with $\tau^*s$ in the cross entry. The only possible second differential goes from left to right; it is obtained by choosing nullhomotopies for the two products of a left representative with $f$ and taking the next commutator modulo the first images. There is no reason to assume it zero in general. In particular $\dim a_0=1$, $R_1$ injective and $R_2$ onto are sufficient, and necessary when $R_1$ is onto.

A concrete stability hypothesis is that $K$ and $\tau^*K$ are nonisomorphic stable sheaves of the same reduced Hilbert polynomial for a swap-invariant polarization, or nonisomorphic stable objects of the same phase in a common stability condition. This implies the required $b_{\le0}=0$. If additionally $F=\Phi_K(\mathcal O_S)$ is a pure sheaf with a nonzero section, $a_j=H^j(S,F)$, and $R_2$ is automatically onto. Indeed $F$ is simple. If $\dim\operatorname{supp}F<2$ then $H^2(F)=0$; otherwise $F$ is torsion-free, a nonzero section embeds $\mathcal O_S$, and any nonzero $F\to\mathcal O_S$ would compose with this embedding to a nonzero endomorphism of $F$, forcing $F\simeq\mathcal O_S$. In that case cup on the output leg by $H^2(\mathcal O_S)$ spans $H^2(F)$ via the section. Thus in this situation rigidity is **equivalent** to $h^0(F)=1$ and injectivity of $b_1\to H^1(F)$. These are genuine sufficient conditions on the objects and arrow, not consequences of $M$. Simplicity with no negative self-Ext and rigidity persist locally in perfect families of these cones: the relative endomorphism cohomology is computed locally on the base by a bounded finite free complex, so the upper bounds persist, and the odd rank $1-2\operatorname{rk}(K)$ keeps the identity nonzero.

### Odd-order graphs: an exact result

Let $g\ne1$ have finite odd order, $Z=\Gamma_g$, $Z'=\tau Z=\Gamma_{g^{-1}}$, $K=\mathcal O_{\Gamma_g}\otimes\operatorname{pr}_1^*L$ for a line bundle with section $s\ne0$. The graph sheaves are stable, of distinct support, and $F=g_*L$. Let $C$ be the disjoint union of the fixed curves and $t$ the number of isolated fixed points. The graphs meet on $\Delta(\operatorname{Fix}g)$ scheme-theoretically since $g^2$ has the same fixed set, with reduced equations by finite linearization. The crossing Ext in degree one is $H^0(C,N_{C/S})=\bigoplus H^0(C_i,\omega_{C_i})$. Indeed transverse points have no first Ext; on a curve the Koszul sequence for $Z'$ on $Z$ gives local first Ext $N_{C/Z}$ times the ratio of the two lines, which is trivial along this pointwise fixed locus. There is no sheaf Hom between distinct graph supports. Equivalently all the classes come by pulling back $0\to L\to L(C)\to L(C)|_C\to0$ on $Z$ along a map from the other graph to $L(C)|_C$: this is injective since there is no map to $L(C)$, and the local calculation gives equality of dimensions. After composing with $\tau^*s$ the boundary vanishes: the restrictions of the two sections agree, and every section of $N_{C/S}$ lifts to $\mathcal O_S(C)$ since $H^1(\mathcal O_S)=0$. Therefore $R_1=0$ and (8) gives
\[
 \operatorname{ext}^1(I,I)=h^0(L)-1+\sum_i g(C_i).                      \tag{9}
\]
This excludes even rigidity of the single arrow on the elliptic-fixed examples of IX.75 and IX.88. Conversely, on the smooth Fermat quartic take the cycle of the first three coordinates and $L=\mathcal O$. Its fixed line meets the quartic in four points and the other two eigenpoints lie on the quartic. There are no fixed curves. The cone of the two graph sections is genuinely simple and rigid. Here $\operatorname{tr}(M^2)=6$, $Q(v,Mv)=2$, $\chi=29$ and $\operatorname{ext}^2=27$, in accord with (7). It is not the equivariant ideal of the union.

## 6. What the actual orbit ideal adds; recovery of IX.75 and IX.88

For the same odd-order $g$ write $F_0^{\rm fix}=C\amalg\{t\text{ points}\}$, $a=t-C^2/2$, $l=t-C^2$. Let $Y_g\subset X$ be the closure of the unordered orbits $\{x,gx\}$. The correct equivariant object is
\[
 \mathrm{BKR}(I_{Y_g})=I_{Z\cup Z'},\qquad
 [I_{Z\cup Z'}]=[P]-[\operatorname{Ind}\mathcal O_Z]+[(\Delta_*\mathcal O_{F_0^{\rm fix}})_-].           \tag{10}
\]
The last sign is the difference of the two restriction maps. In particular the correction is forced even when only finitely many points meet. To verify the first identity, take linearizing coordinates near a fixed point and use the mean $m$ and half-difference $n$ of the two ordered points. The two graphs are $n=\pm Lm$ with $L=(1-g)(1+g)^{-1}$ on these coordinates, since $-1$ is not an eigenvalue. In the blowup chart $n=h(1,d)$ the quotient replaces $h$ by $h^2$. At an isolated point impose $(Lm)_2=d(Lm)_1$ and $h^2=(Lm)_1^2$ on the pullback of the orbit image, with the other chart analogous. For a fixed curve diagonalize $L$ with the first eigenvalue nonzero and impose $d=0$, $h^2=(Lm)_1^2$. These are exactly the reduced union of the two strict transforms, crossing along the fixed curves and one exceptional line over each isolated point. Off the ramification this follows from $g^2x=x\iff gx=x$. Pushing the normalization sequence by $p$ gives the two original graph sheaves mapping surjectively by difference to the fixed subscheme sheaf, with no higher direct images: each strict transform is the blowup at the isolated points and each exceptional line has $H^1(\mathcal O)=0$. This proves (10) including the actual kernel, not just its class.

For invariant smooth rational curves $D_i$ with nontrivial actions, pairwise intersection at most one, adjoin their disjoint Hilbert planes to $Y_g$ and write $I_U$ for the ideal. Each plane meets the graph in the conic parametrized by $[x:y]\mapsto[\lambda x^2:(1+\lambda)xy:y^2]$, where $\lambda\ne\pm1$ is the action on the curve. The scheme intersection is reduced: off the fixed points restrict the two ordered curve equations to the graph, and in the charts above take $D_i$ to be the first coordinate axis, so the plane imposes $m_2=d=0$. On the transformed graph this is just $d=0$ in the rank-two case and $m_2=0$ in the rank-one case. The plane contributes $\mathcal O_{\mathbf P^2}(-2)$ to the structure sheaf by restriction to the conic. Its BKR image is the natural positive exterior square of $\mathcal O_{D_i}(-2)$: the pullback plane is the strict transform of $D_i^2$, mapped isomorphically by $p$ to $D_i^2$ because its diagonal is Cartier, and the symmetric quotient pulls the plane line class back to $(1,1)$. Thus in $-[I_U]$ each added term has $a_i=D_i-\beta$ in the spherical-square formula of §2.

Here are explicit checks. For $M=Jg_*$, understood as $-1$ on the outside slots, $\operatorname{tr}(M^2)=l$ and $\operatorname{tr}M=l-4$. The first follows also from the crossing Euler: the local second Ext of the two untwisted graph sheaves is $\mathcal O_{F_0^{\rm fix}}$ by the last Koszul term and trivial determinant of the graph normal bundle; the first is $\omega_C$, giving $t-C^2$. The second uses equality of the rational traces of $g$ and $g^2$ for odd order. The negative graph ideal in (10) has underlying block and fixed vector
\[
 N=M+M^\dagger-vv^*-T_{C\beta}-a\beta\beta^*,\qquad
 \ell=-v+2C+a\beta.
\]
By (2), $\chi(I_{Y_g},I_{Y_g})=23+t-3C^2$. Its **negative** class pairs with each positive exterior square by $-2-C D_i$, the squares have self-Euler 3, and distinct squares pair by $((D_iD_j)^2-D_iD_j)/2=0$. Hence
\[
 \boxed{\chi(I_U,I_U)=23+t-3C^2-\sum_i(1+2C D_i).}               \tag{11}
\]

For a direct sign and offset check put $H_g=2+g_*+g_*^{-1}$ on ordinary K3 degree two, extended by zero elsewhere. Use $\epsilon=-1$ in (1), undo the shift by $B_{\delta/2}$, then add $2I$ to the representative. With $z=\alpha+5\beta/4$ the result for the negative ideal is
\[
 \begin{split}
 A={}&H_g-\tfrac l4\delta\delta^*-T_{C\delta}-\tfrac t4 T_{\delta\beta}
        -\tfrac l4\beta\beta^*-zz^*\\
   &+\sum_i(D_i-\delta/2-\beta/2)(D_i-\delta/2-\beta/2)^* .        \tag{12}
 \end{split}
\]
Indeed $B_{\delta/2}$ sends $\delta$ to $\delta-\beta$, fixes $\beta$ and sends $v-\delta/2$ to $z$. The $C\beta$ terms cancel; $l-2a=-t$ gives the displayed mixed coefficient. In both IX.75 and IX.88, $C$ is the elliptic fibre, $t=l=3$ and there are three planes. The $\delta\beta$ and extra $\beta^2$ terms cancel after expanding the squares. The ordinary block is the one in those proofs, with mixed term $-T_{C\delta}$ and plane vectors $D_i-\delta/2$. The remaining mixed term is $-T_{\sum D_i,\beta}/2$. Before adding $2I$ the total $\operatorname{tr}N=2(-1)+2-6=-6$, so the offset from the trace-free symbol in (12) is exactly $2-6/20=17/10$. Finally $\sum C D_i=2,1$ respectively, and (11) gives $19,21$. This independently accounts for the signs, normalization and for why the known ideals do not contradict the one-arrow bound.
