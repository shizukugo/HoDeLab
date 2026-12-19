# IX.83a · Two small integral cubic correspondences on smooth double planes

These integral central correspondences are not transported by the algebraicity of their specializations. Compare the [degree-two realization](ix-nonnormal-hilbert.md) for the field of discriminant 316.
Use ordinary intersection signs. Write $\Lambda=H^2(X,\mathbf Z)$, $h^2=2$, $L=h^\perp$, $S=\mathrm{NS}(X)$ and $T=S^\perp$. Subscripts $\mathbf Q$ denote scalar extension. The square of a middle tensor is $\operatorname{tr}(A^\dagger A)$, raising the first index with intersection. On a self-adjoint map preserving the polarization line and the Hodge decomposition this is also its positive-metric squared norm: the map respects the period plane, the polarization line and their negative definite perpendicular.

**Results.** Both constructions give a smooth projective K3 with an **ample** $h$, $\rho=10$, $\operatorname{rk}T=12$, and a symmetric **integral Chow correspondence** in codimension two with pure middle cohomology. On **all 21** primitive directions its minimal polynomial is the stated irreducible cubic, with signatures $(2,5),(0,7),(0,7)$. The square in the last column includes the polarization line.

|field|polynomial on $L$|$Ah$|square on $L$|square on $\Lambda$|
|---|---|---|---:|---:|
|$\mathbf Q(\zeta_7)^+$|$x^3-x^2-9x+1$|$h$|133|134|
|nonnormal, discriminant 316|$x^3-7x+2$|$0$|98|98|

The first cycle uses just the diagonal, **one actual automorphism and its inverse**, divisor products and point terms. The automorphism need not fix $h$; it is its action on $T$ that has order seven. The second uses four specified rational isometries, with an integral cycle obtained by two coprime denominator constructions from twisted Fourier–Mukai kernels. These are not asserted to be untwisted equivalences on $X$. The second row can instead send $h$ to $2h$ at square 102, or fix $h$ at square 120 by changing the primitive generator to $1+A|_L$. The numbers 98, 102, 120 are the respective minima without a condition on the scalar on $h$, with nonzero scalar, and with scalar one. The first row is optimal among cyclic cubic fields (§7).

This is a special-fibre result. In particular the two examples have **larger** Hodge fields on $T$ than the cubic. There is no inference here of algebraicity on Picard-one fibres from the continued Hodge class.

## 1. The two rank-twelve blocks

The following common formulas give explicit even unimodular lattices $W$ of signature $(2,10)$. Write $E=\mathbf Q(t)$, $O=\mathbf Z[t]$, $K=E(y)$ a CM quadratic extension, $R=O[y]$, $d=y-\bar y$, $D=-d^2$. Use $W=R^2$ with form
$$
 (x,x')=\operatorname{Tr}_{K/\mathbf Q}(\rho_0\,\bar x^{\,t} H x'),\qquad
 H=\begin{pmatrix}-1&c/d\\-c/d&(\eta-c^2)/D\end{pmatrix}.
$$
Here $\rho_0$ generates the trace dual of $O$ and is totally positive. The entries $c,\eta$ are in $O$, $\eta$ a unit and $\eta-c^2\in DO$. The active real place is the unique one with $\eta>0$.

* **Seven.** Set $y=\zeta_7$, $t=y+y^{-1}$, $P(t)=t^3+t^2-2t-1=0$, $D=4-t^2$, $\rho_0=(2-t)^{-2}$, $c=1$, $\eta=t^3$. In fact $P'(t)=(2-t)^2(1+4t+2t^2)$, with last factor a unit by taking norms. Also $2+t$ is a unit and $t^3\equiv 8\equiv1\pmod{2-t}$ since $N(2-t)=7$. The active root is positive. Use $\beta=1+2t$.
* **316.** Set $P(t)=t^3-2t^2-3t+2=0$, $y=(1+\sqrt{-211})/2$, $D=211$. Take
$$
 \epsilon=t^2-t-3=(t+1)/(t-1),\quad \eta=t^2-t-5=(t-2)/t^2,
 \quad \rho_0=\epsilon/P'(t),\quad c=32-27t-52t^2.
$$
The two units have norms $-1,1$. On the roots in $(-3/2,-1),(0,1),(2,3)$, the signs of $\epsilon$ are $+,-,+$, those of $\eta$ are $-,-,+$. At the three distinct roots $27,58,128$ modulo 211 the residues of $c$ are $8,145,2$, whose squares are the residues $64,136,4$ of $\eta$. Use $\beta=t^2-2t-2=1-2/t$.

The polynomials $P$ are irreducible by the rational root test, of discriminants $49,316$ respectively. The orders are maximal: an index greater than one would give field discriminant 1 or $79\equiv3\pmod4$. The primitive polynomials of $\beta$ are those of the table by substitution; their discriminants are $8^2\cdot49$ and $2^2\cdot316$. For the discriminant restrictions see [Milne, *Algebraic Number Theory*, §§2, 4](https://www.jmilne.org/math/CourseNotes/ANT.pdf).

Here are direct duality checks. The trace dual of $O$ is $P'(t)^{-1}O$: Lagrange interpolation identifies $\operatorname{Tr}(x/P'(t))$ with the coefficient of $t^2$ in the degree-at-most-two representative, a perfect multiplication pairing on the power basis. Likewise the relative dual of $R$ is $d^{-1}R$ by the coefficient of $y$. Now $dH$ is integral over $R$ with determinant $\eta$, so the lattice is self-dual. For $x\in R^2$, $\bar x^t Hx\in O$ since the cross term is a difference of conjugates divided by $d$. The trace from $K$ on this real value contributes a factor two, giving evenness. Finally $\det H=-\eta/D$; the Hermitian signatures are $(1,1),(0,2),(0,2)$. Thus $W$ has the required signature. Multiplication by $\beta$ is integral and self-adjoint. The real signatures on its three blocks in $W$ are $(2,2),(0,4),(0,4)$.

## 2. The rank-ten algebraic blocks before removing walls

Let $S_0=\mathbf Ze\oplus\mathbf Zf\perp B(-1)$ with $e^2=f^2=0$, $ef=1$ and $B$ positive even unimodular of rank eight. Put $h=e+f$, $r=e-f$, $N=h^\perp\cap S_0$. We specify the action on $N$ in **positive** coordinates for $-N$, leaving self-adjointness unchanged. The summands $\mathbf Zh$ and $N$ glue by $(h+r)/2$.

**Seven.** Start with nine orthogonal vectors $w_i$ of norm 2, numbered $0,\ldots,8$, $w_8=r$. Enlarge in the first eight by adjoining half the sums on the supports of all affine binary functions on $\mathbf F_2^3$, in binary order $0,\dots,7$. These truth tables form a dimension-four code of weights $0,4,8$; thus the resulting first eight coordinates are an even index-16 enlargement, unimodular. This is $B$. On the consecutive triples use the same matrix
$$
 C=\begin{pmatrix}0&1&0\\1&0&1\\0&1&-1\end{pmatrix},\qquad A_N=I+2(C\oplus C\oplus C).
$$
The symmetric $C$ has characteristic polynomial $P$ of the seven case. Twice the triple operator carries every half-vector to the initial lattice. Take $A_Sh=h$, $A_S|_N=A_N$; it respects the glue since $(A_N-I)r/2$ is integral. In fact $\mathbf Z+2O$ acts on $N$ by this construction.

**316.** Take $B=D_8+\mathbf Z(1/2,\ldots,1/2)$ in standard Euclidean coordinates, $D_8$ the even-sum integer vectors. This is even unimodular. In coordinates $(r,B)$ of Gram $\operatorname{diag}(2,I_8)$ use
$$
 A_N=\begin{pmatrix}0&u^t\\2u&J\end{pmatrix},\qquad u=(1,-1,0,0,0,0,0,0)^t,
$$
$$
 J=\begin{pmatrix}
 0&1&1&1&1\\1&1&-1&0&1\\1&-1&0&1&1\\1&0&1&-1&-1\\1&1&1&-1&0
 \end{pmatrix}\perp
 \begin{pmatrix}-2&-1&-1\\-1&0&-1\\-1&-1&2\end{pmatrix}.
$$
The row sums of $J$ are $(4,2,2,0,2,-4,-2,0)$, so $J$ takes $B$ into $D_8$. Also $u\in B$. These give integrality; symmetry against the Gram matrix is immediate. For a short polynomial check, $v=Ju=(-1,0,2,1,0,0,0,0)^t$, $Jv=3u$, $u^tv=-1$, and multiplication gives $J^3-7J+2I=-2(uv^t+vu^t)$. Thus $A_N^3-7A_N+2I=0$. Take $A_Sh=0$. Since $A_Nr=2u$, this again respects the glue.

In both cases $N_{\mathbf Q}$ is three-dimensional over $E$ by the cubic relation. The unmodified $S_0$ is **not** the desired Picard lattice with this polarization: $N$ contains roots.

## 3. One explicit modification giving an ample degree-two marking

For an even unimodular lattice $M$, odd prime $p$ and nonzero isotropic $z\in M/pM$ set
$$
 M_z=\{x\in M:(x,z)=0\bmod p\}.
$$
It has index $p$, and $D(M_z)=M_z^*/M_z$ is the split plane over $\mathbf F_p$. Indeed choose an integral lift $\tilde z$ of square zero modulo $2p^2$ by adding $p$ times a suitable vector, possible by unimodularity and evenness. The two isotropic axes are $M/M_z$ and the line of $\tilde z/p$; take $x\in M$ with $(x,z)=1\bmod p$ for a generator of the former. They pair to $1/p\bmod\mathbf Z$ and generate by the index. A self-adjoint integral operator with $z$ an eigenvector mod $p$ of eigenvalue $a$ preserves $M_z$; on the old axis and the quotient by it the eigenvalue is $a$ by the pairing. If annihilated by a polynomial with $a$ a simple root mod $p$, it acts on the discriminant by $aI$. An isometry carrying $z$ to $s z$ mod $p$ acts by $s^{-1},s$ on the two axes in the displayed order: it preserves the first, hence also the only other isotropic axis.

Apply this to $S_0$ and $W$ simultaneously. The following choices are in the coordinates of §§1–2:

|case|$p$|$z_S$ in $N$|chosen residue of $(t,y)$|$a$ for $A$|
|---|---:|---|---|---:|
|seven|71|$(1,-19,5,\ 4,-5,20,\ 14,18,-1)$|$(52,20)$|34|
|316|37|$(1;14,7,12,-2,5,3,4,6)$|$(12,(1+14)/2)$|7|

In $W/pW$ take $z_W$ to be the first coordinate vector times the idempotent of the specified residue factor of $R/pR$. This is literal finite algebra: at the indicated simple root of $P$, the two roots for $y$ are distinct and exchanged by conjugation ($20$ has order 7 modulo 71, $20+20^{-1}=52$, and $14^2=-211\bmod37$). Thus $z_W$ is nonzero and isotropic, and $\beta z_W=a z_W$. On the algebraic side the positive squared lengths of the displayed lifts are $2\cdot1349=2\cdot19\cdot71$ and $481=13\cdot37$, respectively. The second lift's last eight entries sum to 49, so **as written it is a residue vector**, not a vector of $D_8$; add 37 to any one of the last eight entries for an integral lift. These norm computations are modulo $p$ and unaffected by that adjustment. In the seven row the successive triples are congruent to $1,4,14$ times $(1,52,5)$, a $C$-eigenvector of eigenvalue 52. In the other row $A_Nz_S$ in the indicated residue coordinates is $(7;24,12,10,23,35,-16,-9,5)\equiv 7z_S$. The two primitive polynomials have simple roots at $a$ modulo their respective $p$, distinct from the corresponding scalar on $h$.

Put $S=(S_0)_{z_S}$ and $T=W_{z_W}$. Glue $S\perp T$ by the graph of the anti-isometry of discriminants taking the old axis generators to one another and the other generators to their negatives. Concretely take the inverse image of this graph in $S^*\oplus T^*$. It is even unimodular by isotropy and index $p^2$, with signature $(3,19)$, hence a K3 lattice $\Lambda$. Both summands are primitive, and $h\in S$ is primitive of square two. The operator
$$
 A=A_S\perp (\text{multiplication by }\beta)
$$
is integral on $\Lambda$ by the scalar discriminant calculation. On $L_{\mathbf Q}=N_{\mathbf Q}\perp W_{\mathbf Q}$ the three equal multiplicities are seven, with signatures as claimed. The exact $E$-multiplier order on $L$ is $\mathbf Z+2O$ in the seven case and $\mathbf Z[\beta]$ in the other. Indeed in the first case each $n+2\gamma$ acts integrally on the initial $N,W$ and extends using scalar $n$ on $h$; at 71 it acts on the affected residue factor by the corresponding scalar, or use that $\mathbf Z_{71}[\beta]=O_{71}$. Since 2 is inert, an overorder strictly larger than $\mathbf Z+2O$ would be maximal by reduction in $\mathbf F_8$. In the other case the monogenic order has index two. The exclusion of the maximal order is [IX.49 §1](ix-det-order.md) applied to $-L$; that lattice argument uses only the signatures and discriminant.

**Wall check.** The perpendicular to $h$ in $S$ is $N\cap S$; no discriminant glue adds vectors to $S_{\mathbf Q}\cap\Lambda$. In the seven case all norm-two vectors in the positive coordinates are $\pm w_i$ and half the signed sums on the fourteen weight-four supports (use the norm and code). No coordinate of $z_S$ vanishes modulo 71. Here is a short check for all half-sums: for $m=1,\ldots,7$ in order, and $b=1,0$ in that order, list $i_1<\cdots<i_4$ with binary dot product $m\cdot i_j=b$ in $\mathbf F_2$. The minima of the absolute least residues of
$$
 z_{i_1}\ \pm z_{i_2}\ \pm z_{i_3}\ \pm z_{i_4}\pmod{71}
$$
over the eight sign choices are respectively $3,10,3,3,8,8,9,7,2,4,12,6,1,1$. In the 316 case $r$ is not perpendicular and the last eight absolute residues are distinct, excluding all $\pm e_i\pm e_j$ roots of $D_8$. A half-root has an even number of minus signs. With the small representatives in the table, the signed sum is odd of absolute value at most 53, so a zero mod 37 would give $\pm37$. By reversing signs take $37$, requiring an even subset of $(14,7,12,-2,5,3,4,6)$ summing to 6. No pair does this and any four or more sum to at least 10. Thus **both** marked polarizations are off every algebraic root wall when the Picard lattice is $S$.

## 4. Central periods and elementary cycle conventions

Use the $K$-eigenspace corresponding to one extension of the active embedding in $W_{\mathbf C}$. It has dimension two. Its vectors are isotropic for the bilinear form since they pair only with the conjugate space. In its coordinates take the period line of $(v,1)$ with
$$
 v=c/d+\xi\sqrt{\eta/D},\qquad 0<\xi<1\ \text{transcendental},
$$
where the constants are evaluated there. Positivity follows from the Hermitian value $\eta/D-|v-c/d|^2$. A rational vector in $W_{\mathbf Q}=K^2$ perpendicular to this line must be zero: its conjugate component gives a linear equation with algebraic coefficients in $v$, and the pairing is nondegenerate. Thus precisely $S$ is algebraic. In fact $\operatorname{End}_{\rm HS}T_{\mathbf Q}=K$. A rational operator preserving this period line has algebraic matrices between the embedding spaces. Off the chosen block the image of $(v,1)$ forces two coefficients per row to vanish; on it the eigenline equation is quadratic in $v$ and forces a scalar matrix. Galois conjugation gives the same block property at all embeddings, so the operator is $K$-linear and scalar on $K^2$.

The period theorem and projectivity criterion give a projective K3. Choose the sign and chamber of the marking to make $h$ ample using §3 and the Weyl group. The big-nef base-point exception $mF+C$ with $m\ge2$, $F^2=0$, $C^2=-2$, $FC=1$ would here force $m=2$ and $hC=0$, impossible. Thus $|h|$ gives a finite flat double plane by vanishing, Riemann–Roch and ampleness, with smooth sextic branch by smoothness and the canonical bundle formula. We use [Huybrechts, *Lectures on K3 Surfaces*, Prop. 1.3.5, Cor. 2.3.15, Thms. 7.4.1, 7.5.3, Ch. 8 §§1–2 and Cor. 14.1.3](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf) for these K3 facts and Torelli below.

Choose a ramification point $o$, let $\iota$ denote the actual deck involution and set
$$
 P_2=\Delta-[o]\times X-X\times[o],\qquad [Z]_2=P_2\circ Z\circ P_2.
$$
This is an integral Chow projector onto the middle degree. On rational cohomology the primitive and transcendental projectors are represented by
$$
 P_L=P_2-\tfrac12 h\times h,\qquad P_T=P_2-\sum_{i,j}(G^{-1})_{ij}D_j\times D_i,
$$
where $D_i$ is any integral basis of $S$, $G=((D_i,D_j))$. A basis can be taken directly from the congruence of §3 by ordinary integer kernel reduction. If a rational middle map $B_0$ agrees with $A$ on $T$ and preserves $S_{\mathbf Q}$, the divisor correction is
$$
 \mathcal C(B_0)=\sum_{i,j}\big((A_S-B_0|_{S_{\mathbf Q}})G^{-1}\big)_{ij}\,D_j\times D_i. \tag{1}
$$
If $B_0$ is integral, **every coefficient in (1) is integral**, despite $|\det G|=p^2$. Indeed the difference is an integral tensor by unimodularity of $\Lambda$ and rationally belongs to $S_{\mathbf Q}\otimes S_{\mathbf Q}$. The primitive submodule $S$ splits as abelian groups, so the intersection is $S\otimes S$. This works also over every localization of $\mathbf Z$. Self-adjointness of the difference gives symmetry of (1).

There is an integral deck identity, not only a cohomological projection. Pull back the diagonal of $\mathbf P^2$ by the two cover maps to get
$$
 \Delta+\Gamma_\iota=2[o]\times X+h\times h+2X\times[o].
$$
The two graph components have generic multiplicity one. Consequently $[\Gamma_\iota]_2=h\times h-P_2$. For a symmetric middle Chow correspondence $Z=[Z]_2$ realizing $A$, its action on $h$ in $\mathrm{CH}^1$ is exactly $\lambda h$ if $Ah=\lambda h$, since $\mathrm{Pic}^0(X)=0$. Thus $\Gamma_\iota\circ Z=Z\circ\Gamma_\iota=\lambda h\times h-Z$ in integral Chow. In particular the cycles below are fixed by simultaneous deck action; for the second row they are anti-invariant in each slot separately.

## 5. Actual corrected graphs in the seven case

On $W$ multiplication by $y$ is an isometry, carrying $z_W$ to $20 z_W$ modulo 71. We give the matching isometry on $S$ explicitly, without assuming it fixes $h$. Write $z_S=a_0 e+b_0 f+u_0$ modulo 71, with $u_0\in B(-1)/71$; $b_0=1$ since the $r$-coordinate is $-1$. For $w\in B(-1)$ use
$$
 T_e(w)x=x+(x,e)w-(x,w)e-\tfrac12 w^2(x,e)e,
$$
and similarly $T_f$. They are integral isometries by direct expansion. With $U=T_e(w)$ for a lift of $-u_0/b_0$, one has $Uz_S=b_0 f$ modulo 71 by isotropy. Take $l=w_0$ a root in $B(-1)$, $j=37\equiv20^4\bmod71$, and an integer $k\equiv-1/j\bmod71$. If $P$ interchanges $e,f$ fixing their perpendicular, use
$$
 F_S=U^{-1} P T_f(kl)T_e(jl) U.
$$
Indeed $T_e(jl)f=f+jl+j^2e$ and $T_f(kl)$ then gives $j^2 e$ modulo 71. Hence $F_S z_S=20 z_S$ modulo 71. It preserves the positive component (the transvections have real paths to the identity, and $P$ fixes $h$). By the axes computation in §3, $F=F_S\perp y$ preserves the glued K3 lattice. It is Hodge by the period choice.

Move $Fh$ into the ample chamber by root reflections on $S$, acting trivially on $T$. Concretely, while an effective $(-2)$-curve pairs negatively with the current vector, reflect in it. The pairing with $h$ strictly decreases among positive integers; there is no boundary equality by regularity. Equivalently use the chamber theorem. Strong Torelli gives an automorphism $g$ with pushforward this adjusted $F$ (take the inverse for the pullback convention). Thus $g_*|_T=y$. Put
$$
 B_0=I+2(g_*+g_*^{-1}),\qquad
 Z_7=P_2+2[\Gamma_g+\Gamma_{g^{-1}}]_2+\mathcal C(B_0).
$$
This is the claimed integral symmetric cycle. The correction matters: $g$ is not required to preserve the double-plane map. The same construction using $g^j$ and $C_j$ given by $C_1=C$, $C_2=C^2-2I$, $C_3=C^3-3C$ on the triples gives all three conjugate generators. The residue-axis calculation still matches for each polynomial. Together with $P_2$ these realize the entire order $\mathbf Z+2O$ on $L$ by integral cycles, using the corresponding scalar parities on $h$.

## 6. Integral cycles at the smaller nonnormal norm

The following control on denominators is useful. It involves actual kernels but **no Ext-deformation assumption**.

**Localized isometry lemma.** For projective complex K3s, let $\phi$ be a rational Hodge isometry of full $H^2$, carrying one integral lattice isomorphically to the other after inverting a finite set $\mathcal P$ of primes. Its pure middle class is algebraic with coefficients in $\mathbf Z[1/\ell:\ell\in\mathcal P]$.

Identify both rational spaces by $\phi$, giving even unimodular lattices $M,M'$ with the same period. If they differ, take an element $x\in M'$ of order a prime $\ell$ in $M'/(M\cap M')$; this prime is in $\mathcal P$. Replace $M$ by
$$
 M_1=\{w\in M:(x,w)\in\mathbf Z\}+\mathbf Z x.
$$
The kernel in braces has index $\ell$ by self-duality, contains $M\cap M'$ and $\ell x$, and $x^2$ is even. Thus $M_1$ is again even unimodular, $M/(M\cap M_1)$ has order $\ell$, and $[M':M_1\cap M']$ strictly decreases. The period theorem gives a marked projective K3 at each step since the rational Hodge structure still has a positive divisor class. At equal lattices an integral Hodge isometry is algebraic integrally by sign, Weyl reflections (a root reflection is $I+ll^*$) and Torelli.

Each remaining step is $\ell$-cyclic. By [Buskin, Definition 3.1, Example 3.2 and Proposition 3.3](https://arxiv.org/html/1510.02852v3#S3.Thmthm3), choose markings making it a reflection in a primitive vector of square $2\ell$ (one exists in a hyperbolic plane). Apply [Huybrechts, *Motives of isogenous K3 surfaces*, Thm. 1.1, §§1.2–1.3 and §2.1](https://arxiv.org/pdf/1705.04063v4#page=4). In the explicit lift (1.4) the point vector goes to a vector of rank $-\ell$, so the twisted Fourier–Mukai kernel $\mathcal E$ has rank $r$ with $|r|=\ell$; the orientation sign is harmless. Use the specified $\mu_\ell$ cocycles, so the derived tensor power $F=\mathcal E^{\otimes\ell}$ is untwisted. With the root convention of those sections, $C=\sqrt[\ell]{\operatorname{ch}(F)}$ has constant $r$ and the $H^2\otimes H^2$ component of $C_2$ induces the step up to sign (the Todd factors have no mixed term in degree four). Explicitly
$$
 C_1=\frac{c_1(F)}{\ell r^{\ell-1}},\qquad
 (C_2)_{\rm mix}=\frac{(\operatorname{ch}_2(F))_{\rm mix}-{\ell\choose2} r^{\ell-2}(C_1^2)_{\rm mix}}{\ell r^{\ell-1}}.
$$
These identities use the rank and the first two terms of $C^\ell$, so do not require integral twisted Chern classes. The mixed term of $\operatorname{ch}_2(F)$ is integral algebraically: write $c_1(F)$ as the sum from the two factors, then $c_1(F)^2/2$ contributes their product and $-c_2(F)$ is integral. Project with the integral middle projectors. Only $\ell$ was inverted. Composition of the resulting correspondences proves the lemma.

**Four explicit isometries.** Use the 316 row, $y^2-y+53=0$. For each row below let
$$
 u_i=\frac{a_i+b_i y}{a_i+b_i\bar y},\qquad
 \tau_i=u_i+u_i^{-1}=2-\frac{211 b_i^2}{a_i^2+a_i b_i+53 b_i^2}.
$$
Extend multiplication by $u_i$ on $T_{\mathbf Q}$ by $+I$ on $S_{\mathbf Q}$ in the first pair and $-I$ in the second pair, obtaining full Hodge isometries $U_i$. The last column is in coordinates $1,t,t^2$. All entries follow by $t^3=2t^2+3t-2$.

|$i$|$a_i$|$b_i$|$m_i$|$m_i\tau_i$|
|---|---|---|---:|---|
|1|$1$|$t$|660431|$(-1095088,90519,-56126)$|
|2|$1$|$t^2$|3174149|$(-3625250,938528,-665705)$|
|3|$-12+8t-2t^2$|$1$|29611|$(15293,-22168,3046)$|
|4|$3-9t-3t^2$|$1$|90197|$(-136305,-62919,61239)$|

The norms $N_{E/\mathbf Q}(a_i^2+a_i b_i+53b_i^2)$ are $m_i$ for the first pair and $211m_i$ for the other pair. These control both $u_i$ and their inverses on $W$. At 211 for the last two, $R\otimes\mathbf Z_{211}$ is a product of three copies of $\mathbf Z_{211}[\sqrt{-211}]$ by the three simple roots in §1. Each is the valuation ring of a ramified quadratic (Eisenstein), so conjugate numerator and denominator have the same valuation. Hence no 211 is needed. At 37 for the last two, $a_i(12)\equiv18$, so $u_i\equiv-1$ at the chosen residue factor. The denominators are units there (the norms reduce to 27 and 25). The isometries act on the two discriminant axes of $T$ by $-1$ and hence match $-I$ on $S$. Consequently $U_1,U_2$ are integral isomorphisms away from $37m_1m_2$, and $U_3,U_4$ away from $m_3m_4$.

For a pair $i,j$ use the lemma to obtain middle cycles $Z_i,Z_j$ for these isometries, and use $Z_i+{}^t Z_i$, $Z_j+{}^t Z_j$ for their traces on $T$. Write $m_i\tau_i=(l_i,v_i,w_i)$, $D_{ij}=v_iw_j-v_jw_i$. In the basis $1,t,t^2$ the generator $\beta$ has coordinates $(-2,-2,1)$. Thus with $a'=-2w_j-v_j$, $b'=v_i+2w_i$ one gets $\beta$ on $T$ from the cycle
$$
 Y_{ij}=\frac{(-2D_{ij}-a'l_i-b'l_j)P_2+a'm_i(Z_i+{}^t Z_i)+b'm_j(Z_j+{}^t Z_j)}{D_{ij}}.
$$
Add (1) for its middle map. The corrected symmetric cycles both induce **exactly** $A$, over $\mathbf Z[1/M_{ij}]$ respectively, where
$$
 D_{12}=-7583128367,\qquad D_{34}=-1165894878,
$$
$$
 M_{12}=37 m_1m_2|D_{12}|=588172739027549595599801,\qquad
 M_{34}=m_3m_4|D_{34}|=3113899283628014226,
 \qquad \gcd(M_{12},M_{34})=1.
$$
Clear the denominators of the two displayed constructions separately, at the level of cycle expressions, giving integral symmetric middle cycles for coprime multiples of $A$. Bézout gives the claimed **integral** Chow representative $Z_{316}$. No integral Hodge conjecture has been invoked. The same two pairs work for every integral target on the full lattice whose restriction to $T$ is a scalar in $O$ and which respects the two rational blocks: use its three integer coordinates in Cramer's rule. In particular the conclusion here is stronger than a rational combination of unspecified isometry cycles with no control of denominators.

## 7. Sharp square bounds and what moves

Let $A$ be any integral self-adjoint operator of the prescribed cubic type on $L$, extending on $h$ by $\lambda$. Put $s=\operatorname{Tr}_{E/\mathbf Q}(\alpha^2)$ for its primitive scalar $\alpha$. Then
$$
 \operatorname{tr}(A^\dagger A)=7s+\lambda^2.
$$
The ordinary square is even: the integral tensor lattice $\Lambda\otimes\Lambda$ is even. Also $\lambda$ is an integer. For the primitive minimization translate $\alpha$ by an integer to minimize $s$ and change sign to put $n=\operatorname{Tr}(\alpha)\in\{0,1\}$. This gives a polynomial $x^3-nx^2+bx+c$, $b=(n^2-s)/2$; if $n=0$ take $c>0$. This normalization does not change the order. A translation from a centered $n=0$ increases $s$ by at least three; from $n=1$ it increases it by at least one.

Here the integral restrictions used are [IX.49 §1](ix-det-order.md) (maximal order impossible) and [the dyadic order proof §§2–3](../reviews/ix-det-dyad-ref.md) (index two requires field discriminant $12\bmod16$ and the **separate** order at $\mathbf Q_2\times F$, $F$ ramified quadratic). The latter order has two distinct residue characters to $\mathbf F_2$. Both restrictions apply to these abstract marked lattices: the determinant-line proof uses just evenness, determinant two and signatures of $-L$. Alternatively deform the period in the active block as below to see the same order on an actual Picard-one lattice. In applying them to $\mathbf Z[\alpha]$, note that if its index is two the full multiplier order would either be that one or be maximal.

For reproducibility here is the entire small enumeration. For each $s\le15$, take $n$ of the same parity, $|c|\le(s/3)^{3/2}$ by AM–GM on the squared roots, and discard integer roots (test $|x|\le\sqrt{s}$ on the positive-discriminant cases). Compute
$$
 D'=n^2 b^2-4b^3+4n^3 c-27c^2-18nbc>0.
$$
Retain $j\ge2$ with $j^2\mid D'$ and $\Delta=D'/j^2\ge21$, $\Delta\equiv0,1\pmod4$. The weak lower bound follows from Minkowski $1\le(2/9)\sqrt{\Delta}$, [Milne, Thm. 4.3](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=72). Entries below are $c:(j,\Delta)$; omitted rows are empty.

|$s$|possibilities|
|---:|---|
|7|$1:(2,37)$|
|8|$2:(2,37)$|
|11|$-1:(2,101);\ 1:(2,148),(4,37);\ 3:(2,141)$|
|12|$1:(3,93);\ 2:(2,189),(3,84),(6,21);\ 3:(3,69)$|
|13|$4:(2,229)$|
|14|$2:(2,316)$|
|15|$-3:(2,197);\ -1:(2,316);\ 1:(2,381);\ 5:(2,349);\ 9:(2,101)$|

For $(11,1)$ the polynomial at $x+1$ is $x^3+2x^2-4x-4$. A root has dyadic valuation $2/3$ by comparing term valuations, ruling out odd field discriminant 37. The three cubics for $s=12$ are 3-Eisenstein after substituting $x-1,x+1,x$, respectively, so their power bases are 3-maximal; see [Milne, ANT §7, Prop. 7.55 and Remark 7.56](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=129) for the local power basis. The index-two restriction eliminates all other rows except the two 316 entries. At $s=15,c=-1$ the polynomial reduces to $(x+1)^3$ at two; the monogenic order cannot have two different residue characters, excluding this case as well.

This proves $s\ge14$ and excludes even an uncentered $s=15$. The 316 construction attains 14 with $\lambda=0$. For nonzero $\lambda$, $s=14$ forces even $\lambda$ by the ordinary square parity, and adding $h\times h$ gives $\lambda=2$, square 102. Fixing $h$ requires odd $s$, hence $s\ge17$; $Z_{316}+P_2$ gives $s=17$, square 120.

For a cyclic cubic, 2 is unramified: a totally ramified cyclic cubic at two would be tame and require a cube root of unity in $\mathbf F_2^\times$ of order three. Maximal local action is impossible: at inert 2 the one-dimensional radical of $L/2L$ cannot be an $\mathbf F_8$-space, and at split 2 three orthogonal odd-rank blocks each give a radical. Thus $D'$ must be an **even square**. The same $(s,n,c)$ loop through $s=19$, retaining positive square discriminants of irreducibles, gives
$$
 (s,D')=(5,49),(6,81),(9,169),(13,361),(14,49),(18,729),(19,3136).
$$
Hence $s\ge19$, and at equality $\lambda$ is odd. This proves the asserted cyclic optimum, also for any generator obtained by rational graph operations in a cyclotomic field since its cubic subfield must be cyclic. For comparison $E_9=\mathbf Q(2\cos(2\pi/9))$ has minimum allowed $s\ge24$: 2 is inert and reduction must be scalar, so in the basis $1,t,t^2-2$ such a scalar is $m+2at+2b(t^2-2)$. Its trace square is $3m^2+24(a^2-ab+b^2)$ by $t^3-3t+1=0$ (the basis is maximal by 3-Eisenstein after shifting and discriminant 81). If one projects off the rational scalar in the primitive tensor as well, the centered squares become $7(s-n^2/3)$, giving $98$ and $392/3$ at the respective minima.

**Boundary.** In each marking the active positive two-planes in $L_{\mathbf R}$ form a five-complex-dimensional type-IV period domain. A nonzero rational vector of $L$ has nonzero active projection by the $E$-vector-space structure. Hence very general nearby periods have Picard number one, with $h$ ample in a local polarized chart. Their full Hodge field is $E$: evaluation on the period embeds the endomorphism algebra of $T_{\mathbf Q}=L_{\mathbf Q}$ in $\mathbf C$ (a map killing the period has rational image of type $(1,1)$), and a larger field would have degree 21 with trivial adjoint by odd degree, leaving only one complex dimension for the period and its conjugate at their shared real character. The integral tensor $A$ stays Hodge there. The graphs and the isometries used above do **not** separately stay Hodge there.

If a numerical perfect-complex seed is wanted, either integral middle cycle also gives an integral algebraic $K_0$ class with pure Mukai tensor $A$. Take signed structure sheaves of the components representing the cycle (the leading character is their fundamental cycle), then subtract the higher rows and columns by exterior products. For integrality of those corrections, the cohomological transform against $1=[\mathcal O]-[\mathcal O_o]$ in Mukai vectors and its transposed transform have integral Mukai vectors by GRR on the two K3s; the extra degree-six entries are divisors times points and degree eight is an integral point product. Pure divisor vectors are realized by $[\mathcal O(D)]-[\mathcal O]-D^2[\mathcal O_o]/2$. Thus one may also prescribe the separate plane terms $1-q[o]\times[o]$ in the Mukai tensor. Taking $q=46,28$ respectively gives numerical square $42$ and period squared-adjoint multiplicity seven (the plane contributes $-q I$ to the squared adjoint). This is a statement about classes, **not** simplicity, rigidity, an obstruction cone, or an actual deformation of a kernel. Neither the integral cycles on these central surfaces nor the numerical adjustment proves algebraicity after moving to Picard number one.
