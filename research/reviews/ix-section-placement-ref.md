# IX.79a · Audit: single-section placement, saturation, orders and an integral return

**Verdict.** The placement works with the numerical signs in the note. No shift of the resulting complex is necessary. The two line tensors can flank even the *lower* lift, with their exponents changed as below. Rank one is virtual rank; the construction gives actual perfect complexes, not a rank-one vector bundle or a proved ideal sheaf. The primitive ordinary plane is exactly the displayed lattice, not a smaller-discriminant overlattice. The removed cubic line has the precise type in IX.75 §8. For the degree-two return the exact Brauer order is 26, the least positive multiplier of the chosen generator allowed by integral cohomology is 26, and an **integral algebraic cycle for 52 times that generator** is constructed below. These last two assertions are different.

Write $H=H^2(X,\mathbf Q)$, $L=H^2(X,\mathbf Z)$ with the Beauville pairing, $2\delta$ effective, and $(\alpha,\beta)=-1$. Use $B_j$ for contraction by a fourth class and $B_x$ for an extended exponential when $x$ has degree two. In this audit $M$ is the ordinary divisor lattice, $T=M^\perp\cap L$, and $\mathcal M$ is a moduli fourfold. All claims about the degree-two return concern the rank-two fibres in the specified local deformation, not the original elliptic centre.

## 1. Equation, action and intersections

With the proposed coefficients the discriminant factor, **without** $-16$, has the following coefficients in increasing powers of $u=t^7$:
\[
 (78125/5619712,\ 15159/686,\ 3728384/343,\ -8388608/343).
\]
Its cubic discriminant is $-237664278937600/16807$. The coefficient list for the right side at $R_0$ is
\[
 (-25/896,5/56,-1/4,1,0,0,0,-128/7,-128/7),
\]
which also results by squaring the proposed polynomial times $\nu$. At $t=-1$ this gives $y(R_0(-1))=35\nu/128$, so $y(P)=-35\nu/128$, $y(P)^2=-175/128$. The $t^7$ coefficient at $x(P)$ is zero. The rescaling $\lambda^6=-d$, $c\mu^7=\lambda^6$ gives the normalized family in [Artebani–Sarti–Taki, Example 6.1](https://arxiv.org/html/0903.3481#S6); the generic fibre list there alone would not verify this specialization. Here the 21 finite singular fibres are nodal by simplicity, and $F_0$ is smooth. The fundamental line bundle is $\mathcal O(2)$; the coefficients have the required weights 8 and 12, and at infinity the orders are 1 and 5. The minimal elliptic surface is K3 (no multiple fibres, trivial canonical by the elliptic canonical formula, $H^1(\mathcal O)=0$ by $R^1 f_*\mathcal O=\mathcal O(-2)$).

At infinity the equation in $s=1/t$, $X_0=s^4x$, $Y_0=s^6y$ has ordinary double point with tangent cone $Y_0^2=asX_0$. In the chart $r=Y_0/X_0, v=s/X_0$ the strict equation is
\[
 r^2=X_0+av+b_0X_0^7v^8+cX_0^3v^5+dX_0^{10}v^{12};
\]
$v=0$ and $X_0=0$ are the identity component and $K$, tangent to order two. In the $s$-chart $X_1=X_0/s,Y_1=Y_0/s$ one has
\[
 Y_1^2=sX_1^3+(a+b_0s^7)X_1+cs^3+ds^{10}.
\]
Thus $s,Y_1$ are coordinates at the shared point of $P,R_i$ on $K$. The $R_i$ have slopes $\nu\zeta^{-4i}$ there, $P$ has slope zero. Each meets $K$ simply. At finite distance $R_i,R_j$ for $i\ne j$ meet just at zero with distinct $x$ slopes, since $y\ne0$ there; at the possible finite coincidence with $P$ the $y$ signs are opposite. None meets $O$. Hence $R_i^2=-2$, $R_iR_j=2$ for $i\ne j$, $R_iP=1$, $R_iF=R_iK=1$.

The weights of $g$ on $(X_0,Y_0,s)$ are $(3,1,6)$ mod 7. It fixes $F_0$ pointwise; the three isolated points at infinity have tangent weights $(2,6),(2,6),(5,3)$ at the two section points and the tangency, respectively. Topological Lefschetz gives trace 1 on $H^2$, hence four trivial dimensions and three copies of the rational cyclotomic representation. The form $dt\wedge dx/y$ has eigenvalue $\zeta$. The invariant lattice has basis $F,O,K,P$ by its squarefree determinant $-7$. Pairing the invariant average with this basis gives $7\bar R=12F+6O-3K+P$; the projected orbit has matrix $-4(I-\mathbf1\mathbf1^t/7)$. On it the graph contribution is $2+g+g^{-1}$ and the planes give zero. No extra plane enters the ideal. The above charts and incidences meet all hypotheses of IX.74 and IX.74a, including distinct weights, the nonvanishing of $y(P)$, and the nodal-fibre test for twisted one-forms. In particular the actual ideal is rigid, with self-Ext dimensions $(1,0,17,0,1)$; this is not deduced from the Euler characteristic alone.

**Elliptic monodromy, separately.** With the usual positive-loop convention the local conjugacy classes at $I_1$ and III are those of $\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ and $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ respectively ([Kodaira table, §3](https://arxiv.org/pdf/0802.0005#page=9)). In fact the smooth elliptic fibres have full $\mathrm{SL}_2(\mathbf Z)$ monodromy. On the $j$-line away from $0,1728,\infty$ use $y^2=x^3-3kx-2k$, $k=j/(j-1728)$, whose $j$-map is the identity. It has full monodromy by [Lvovski, Prop. 4.2(i)](https://arxiv.org/pdf/1705.02129); its cusp is a simple nodal degeneration. Delete the other branch values of our degree-21 $j$-map and their inverse images. This leaves a connected covering; deleting finitely many more points downstairs does not shrink the reference monodromy. Every pole of our $j$ is simple, so the cusp loop acts trivially on every sheet. The subgroup of the covering thus contains **all conjugates** of that loop. Their images generate $\mathrm{PSL}_2(\mathbf Z)$, since the upper and lower elementary unipotents already do. The two elliptic families upstairs have the same projective monodromy: locally over the ordinary $j$-locus they are isomorphic with ambiguity $\pm1$ (also Lvovski, Prop. 3.7). A subgroup surjecting projectively contains $-I$ by squaring a lift of the order-two modular generator. This proves fullness. It is neither the action of $g$ on surface cohomology nor a global monodromy assertion about the small marked period chart.

## 2. Independent linear calculation and the signed functor

Put $c_0=F+O-K$, $d_0=c_0+P$. For $y=y_S+j\delta$, independently reconstruct the ordinary block as
\[
 B y=(2+g^*+g^{*-1})y_S+2jF+(3j/2-(F,y_S))\delta
       +\sum_{D_i=F-K,O,P}(D_i-\delta/2)(D_i-\delta/2,y).
\]
Here and below $g^{*-1}$ is the inverse of $g^*$. The graph restricts $y_S$ to $y_S+g^*y_S$ and $\delta$ to $F_0+\sum e_i$ on the blowup; the three plane restrictions are multiples of the line class. The trace of $B$ is 40. In the symmetric-square convention $\Psi(1)=\alpha^2/2$, $\Psi([\mathrm{pt}])=\beta^2$ ([Taelman, Prop. 3.5](https://arxiv.org/html/1906.08081v5#S3.SS2), applying the derivation four times). Thus for **minus** the ideal Mukai vector the scalar addition is $17/10$: the resulting operator has trace $40+5/2=25(17/10)$. Using IX.75 §§2–3 this gives
\[
 A(k,y,l)=(5k/4+l,By+k d_0/2,25k/16-(d_0,y)/2+5l/4).
\]

Let $x=R_0-3F-2O-P$, $h_0=x+\delta/2$, $w=(1,h_0,-5/4)$, $z=Aw$, $t=A^2w$, $r=(1,-c_0+P,5/4)$. Then $x^2=-2$, $h_0^2=-5/2$, and, in order $(F,O,K,P,\delta,R_0,\ldots,R_6)$,
\[
\begin{split}
 z&=(0,(-12,-6,1,-3,5/2,2,1,0,0,0,0,1),1/2),\\
 t&=(1/2,(-89/2,-43/2,11/2,-21/2,15/2,6,4,1,0,0,1,4),25/8).
\end{split}
\]
Directly $Ar=5r/2$; before quotienting the redundant section coordinates, $p(A)w-r/4$ is exactly the relation $\sum R_i-12F-6O+3K-P$. On $(r,w,z,t)$ the matrix of pairings is
\[
 \begin{pmatrix}-13/2&1&5/2&25/4\\1&0&-1&3/2\\5/2&-1&3/2&55/4\\25/4&3/2&55/4&475/8\end{pmatrix}.
\]
For $u_1=r+z$, $u_2=t-z/2-2r$, the restriction is $U(26)$, perpendicular to $w$. Projecting $z$ off this pair leaves its pairing $-1$ with $w$. Thus $P_4$ is split and nondegenerate, and $W'=P_4^\perp$ is an $E=\mathbf Q[b]$-space of dimension seven, $p(b)=0$. The period and conjugate in its largest-root place and total signature $(2,19)$ give exactly $(2,5),(0,7),(0,7)$.

This is also the **specified type** in IX.75 §8. The projection $w_E=w+(2/13)r$ has moments $(w_E,A^j w_E)_{j=0,1,2}=(2/13)(1,-4,16)$. By extracting the quadratic coefficient modulo $p$ in the trace against $1/p'(b)$, its $E$-square is
\[
 \frac{2(b^2-9b+42)}{13p'(b)}
 =\frac{26}{p'(b)}\left(\frac{3b^2-14b+9}{13}\right)^2,
\]
where $(3b^2-14b+9)^2=b^2-9b+42$ modulo $p$. The complement of this line in the original eight-space is therefore the one in that theorem, not merely a complement isometric after taking traces.

Let $J_0(k,y,l)=(l,-y,k)=-s_{\alpha+\beta}(k,y,l)$. In effective-half convention [Beckmann, Def. 5.2, Prop. 7.2](https://arxiv.org/html/2103.13382#S7.SS2) gives the lower action $P_-=B_{-\delta/2}J_0B_{\delta/2}$ for the lift of the twist by $\mathcal O_{S_0}$. It is not a spherical twist by $\mathcal O_X$. The upper action $P_+=B_\delta P_-B_{-\delta}$ is also actual. [Taelman §§7.1–7.2, 8.1 and Thm. 9.4](https://arxiv.org/html/1906.08081v5#S9.SS2) instead takes $\delta_{\rm T}=c_1(\mathcal E)=-\delta$, since $q^*\mathcal E=\mathcal O(-R)$, and his McKay convention gives $P_+$ directly. In dimension 25 the determinant of the negative reflection is $(-1)^{25}(-1)=+1$. Tensor exponentials have determinant one too. Hence the determinant twist in [Taelman, Thm. 4.9 and Remark 4.12](https://arxiv.org/html/1906.08081v5#S4.SS2) is **positive**: there is no residual sign, no need for an odd shift. A line tensor acts as $B_x$ by his Prop. 3.2.

Write $v=z_H$, $D=\delta/2-v$, so $D$ is the displayed integral divisor, $D^2=6$. The two equivalent words on the extended space are
\[
 Q_0=B_{-D}P_+ B_{-x}=B_{\delta-D}P_- B_{-\delta-x}=B_vJ_0B_{-h_0}.
\]
The last expression is a calculation, not tensoring by fractional classes. Since $w=B_{h_0}\alpha$ and $(w,z)=-1$, one gets
\[
 Q_0w=\beta,\quad Q_0z=\alpha-3\beta/4,\quad
 Q_0u_1=-H_1-4\beta,\quad Q_0u_2=-H_2-8\beta.
\]
In fact $B_{-h_0}(k,y,l)$ has last coordinate zero on $w^\perp$, so the ordinary projection is $-y+kh_0$ there. With $A_0=Q_0 A Q_0^{-1}$ the first two entries of $A_0\beta$ are $\operatorname{rk}G,c_1(G)$, from the minus-character convention. They are $1,0$. The integral first class vanishes since $H^2$ is torsion-free. The actual autoequivalence preserves all self-Ext groups.

## 3. The full ordinary plane and the integral fourth class

Now $Q_0 W'$ is ordinary, by orthogonality to $\beta,\alpha-3\beta/4$. Writing $e=H_1$, $l=H_3=H_2+H_1/2$, I get
\[
\begin{split}
 e&=-10F-5O+2K-P+2\delta+R_0+R_1+R_6,\\
 l&=-46F-22O+4K-13P+8\delta+7R_0+4R_1+4R_6+R_2+R_5.
\end{split}
\]
Their Gram matrix is $26\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)$. Pairing the columns $e,l$ against $F,P$ gives $\left(\begin{smallmatrix}-3&-18\\-3&1\end{smallmatrix}\right)$ of determinant $-57$, prime to 26. Since $M=\mathbf Ze+\mathbf Zl$ has dual $M^*=\tfrac1{26}M$, no element of $M^*\setminus M$ pairs integrally with both test vectors. **This proves saturation in the entire $L$**, independently of any assumption on the elliptic Picard group. It also proves surjectivity $L\to M^*$ by projection, since the tests generate $M^*/M$ and $M\subset L$. In particular $H_2$ is not integral. The orthogonal basis $l,l-e$ has squares $26,-26$. Up to signs the primitive nulls are $e,2l-e$; both have divisibility 26 in $M$ and one in $L$. Thus 26 is the least positive pairing available on a rank-two fibre, not just a convenient even integer.

Write $C=\operatorname{pr}_H A_0|_H$. The compact expression for $Q_0$ gives
\[
 C=B+vv^*-h_0h_0^*,\qquad C|_{T_{\mathbf Q}}=b,\qquad
 [C|_M]_{e,l}=D_M=\begin{pmatrix}4&4\\1&5\end{pmatrix}.
\]
For instance $Au_1=(9/2)u_1+u_2-4z$, $Au_2=(17/4)u_1+(9/2)u_2+w-8z$. For $J=c_2(G)$ the negative degree-four Mukai term is $J-c_2(X)/24$. The difference between the ordinary block and the $\beta,\beta$ entry of $A_0$ is exactly its contraction operator; the entry is $-3/4$. Since $B_{c_2(X)}=30I$, this yields the stronger full formula
\[
                 B_J=C+2I.
\]
In particular $\int_X Je^2=26$, $\int_X J(2l-e)^2=442$. The traces of $B_J$ and $B_J^2$ are 90 and 408; hence $\int_X J^2=42$ and $\int_X J c_2(X)=108$. No assertion of an integral endomorphism of the whole Beauville lattice follows from an integral fourth class. More precisely,
\[
                 Cy\equiv (e,y)\delta/2\pmod L\qquad(y\in L).                 \tag{1}
\]
Indeed the graph $3\delta/2$ contribution at $\delta$ cancels that from the three planes. For $y\in H^2(S_0,\mathbf Z)$ the only potentially fractional coefficient is that of $\delta$, congruent to $-(c_0+P+D_S+x,y)/2$, where $D_S$ is the K3 part of $D$. Here $c_0+P+D_S+x=-e_S+2P$. Also $C\delta$ is integral by the displayed formula for $C$. This proves (1), so $b$ preserves $T$ integrally.

**Local extension.** By [local Torelli](https://arxiv.org/pdf/alg-geom/9705025) take the unpolarized chart along the active quadric of $T_{\mathbf Q}$. It has dimension five, contains the given period, and keeps $M$ of type $(1,1)$; $l^2=26$ gives projectivity by [Huybrechts, corrected Theorem 2](https://arxiv.org/pdf/math/0106014). No ampleness of $l$ at the centre is presumed. All operators above are flat in this chart. $\operatorname{ch}_2(G)=-J$ stays Hodge. At the central point the self-adjoint operator $-C-2I$ has active eigenspace of dimension exactly seven, as the rational two-plane cannot carry the cubic eigenvalue. Its intersection with the complex perpendicular to the two period lines has dimension five. Differentiating the pairings against products of the period form with $(1,1)$ classes as in IX.75t gives contraction rank $21-5=16$. With the independent scalar trace this equals $\operatorname{ext}^2(G,G)=17$.

Use the **proof** of IX.75t §1 with $D=0$ and zero curvature adjustment, not just its weaker endomorphism-complex conclusion. The two harmonic limits are the traces of $k$ and $k\operatorname{At}(G)$; harmonic projection is applied to the closed total forms before taking components. Injectivity forces the original Dolbeault superconnection itself to square to zero. Its bounded graded bundle gives an object of [Bondal–Rosly §3.4, Thm. 3.7](https://arxiv.org/html/2211.11112#S3.SS4). By coherent GAGA and induction on truncation triangles, using finite bundle resolutions for Ext comparison, this is an algebraic perfect complex $G_Y$ on every sufficiently near indicated fibre $Y$. The homotopy equivalence with the Dolbeault model of its algebraic resolution reduces modulo positive antiholomorphic form degree to a homotopy equivalence of smooth bundle complexes. Its cone is contractible, so the alternating **integral topological K-classes** agree. Taking the product of total Chern classes with exponents $(-1)^i$ therefore proves integral transport of $J$, not just of $2\operatorname{ch}_2$. This does not require lifting an arbitrary integral Hodge class or a global algebraic family of objects. Virtual rank one and $c_1=0$ persist; a line bundle would have $J=0$, contrary to the calculation. The same elliptic estimate on nearby endomorphism differentials and adjoints bounds self-Ext dimensions above by the central ones; since the Euler characteristic stays 19, all these dimensions persist after shrinking.

For every nonzero rational vector of $T$ the active projection is nonzero (use an $E$-basis), so its orthogonality cuts a proper period sublocus. Off countably many such loci the divisor lattice is exactly $M$ and $T=T(Y)_{\mathbf Z}$. At a jump one still has the flat rank-21 block, not necessarily equality to the transcendental lattice.

## 4. Gluing, exact orders and extensions

Hereafter take a rank-two fibre. The rational Hodge endomorphism field of $T$ is $E$: simplicity follows from polarizability and absence of rational $(1,1)$ classes. Evaluation on the period embeds the division algebra into $\mathbf C$; the only possible strictly larger field has degree 21. Its adjoint involution must be trivial in odd degree, so both period lines would have the same character in a rank-one module, impossible. Also $\mathcal O_E=\mathbf Z[b]$: the polynomial discriminant is 49 and $p(X+4)=X^3+7X^2+14X+7$ is Eisenstein at 7, so there is no local index there. Consequently (1) gives the exact order $\operatorname{End}_{\mathrm{HS},\mathbf Z}T=\mathcal O_E$.

Write $A_N=N^*/N$ for a discriminant group. Projection gives
\[
 [L:M\oplus T]=26^2,\qquad |A_T|=2\cdot26^2.
\]
Indeed $L$ is the graph extension by an anti-isometry $\gamma:A_M\hookrightarrow A_T$: for a lift with components $m,t$, set $\gamma([m])=[t]$. The kernel vanishes by primitivity; the sign of the forms is opposite by evenness. The image is nondegenerate and its orthogonal has order two with the form of $A_L$ (take graph perpendicular modulo graph). Thus $A_T\cong(\mathbf Z/26)^2\oplus\mathbf Z/2$. Adjoin $v_0^2=2$ and glue $A_L$ to $A_{\mathbf Zv_0}$ to obtain the unimodular lattice $\widetilde L$ of the isotropic return. Its algebraic lattice is **exactly** $N=M\perp\mathbf Zv_0$: any algebraic projection into $L^*$ is in $M_{\mathbf Q}\cap L^*=M$, by the same $F,P$ test. Hence no further half-glue in $N$ is possible.

For a primitive ray $e_0=e$ or $2l-e$ use $e_0^\perp/\mathbf Ze_0$ in $L$, equivalently split off $e_0,u$ with $u^2=0,(e_0,u)=1$ in $L$ and use $v_0^\perp$ in the remaining K3 lattice. This is the returned $T_S=T(S)_{\mathbf Z}$ with the period of the isotropic-return proof. In $T_{\mathbf Q}$ it is precisely the overlattice defined by
\[
         T_S/T=\langle \gamma(e_0/26)\rangle\subset A_T.               \tag{2}
\]
Indeed the $M$-projection of an element perpendicular to $e_0$ lies in $\mathbf Qe_0\cap M^*=\mathbf Ze_0/26$, and every such projection occurs. Projection to $T$ kills exactly $\mathbf Ze_0$ on the integral perpendicular. In particular $[T_S:T]=26$, and the twist $B_{\rm tw}=-y/26$ of the return has **exact** order 26: the integral lifts $t+(B_{\rm tw},t)e_0$ are exactly the kernel of $T_S\to\mathbf Q/\mathbf Z$, $t\mapsto(B_{\rm tw},t)$. This character computes the Brauer order by the exponential sequence and unimodularity of the K3 lattice (an integral functional on the primitive $T_S$ extends integrally; the residual $(1,1)$ term is rational algebraic). No Tate statement enters this calculation.

Any integral Hodge endomorphism of $T_S$ is an algebraic integer of $E$; conversely $f(b)\in\mathcal O_E$ preserves $T$ and $T^*$ by self-adjointness. Hence it preserves $T_S$ precisely when it preserves the subgroup (2).

* At 2, $p\bmod2=X^3+X^2+1$ is irreducible. The order-eight 2-part of $A_T$ is a one-dimensional $\mathbf F_8$-space, and a line of order two is preserved exactly by $\mathbf F_2$ scalars.
* At 13, (1) gives integrality on $L_{13}$, so $b$ acts on $A_T[13]$ via $D_M$ under $\gamma$. The characteristic polynomial $X^2-9X+16$ has distinct roots $10,12$ modulo 13. Neither ray is an eigenline: the column determinants with their images are $1,-17$. Preservation of either line by $f(D_M)$ requires and suffices that $f(10)=f(12)$ modulo 13.

Thus for either ray the exact order is
\[
 \boxed{\operatorname{End}_{\mathrm{HS},\mathbf Z}T_S=
 \{n+u b+v b^2:n,u,v\in\mathbf Z,\ u,v\equiv0\pmod 2,\ u+9v\equiv0\pmod {13}\}.}       \tag{3}
\]
It has index 52 and conductor $2\mathfrak p_{10}\mathfrak p_{12}$ with $\mathfrak p_i=(13,b-i)$ (reduce in $\mathbf F_8$ and $\mathbf F_{13}^3$, respectively). Its discriminant action on $A_{T_S}$ of order two is $n\bmod2$, by taking the perpendicular quotient for the isotropic subgroup. An integral Hodge extension to $H^2(S,\mathbf Z)$ is obtained exactly by giving the square-two generator a scalar congruent to $n\bmod2$. This follows from the unimodular gluing with the degree-two line. In particular **26** is the least positive $m$ for which $mb$ is integrally possible, not a proof of an integral Chow representative for that least value.

For comparison, the order on $T$ extendible by *some* integral Hodge endomorphism of $L$ is $\mathbf Z+2\mathcal O_E$. At 2 one must preserve the two-dimensional image of $A_M[2]$ inside $\mathbf F_8$; again precisely the prime-field scalars work, since any other element generates $\mathbf F_8$. On the odd part $f(D_M)$ gives the required action; for even $u,v$ the direct sum of $f(D_M)$ and $f(b)$ preserves the graph at both primes. This distinguishes integral contraction into $L^*$, integral endomorphism of $L$, and integral action after the isotropic return.

**Parity constraint for another universal realization.** For $e=H_1$ choose $a\in L$ projecting to $e/26$; then $(a,e)=0$ and $Ca\in L$ by (1). If $R$ is any integral Hodge endomorphism of $\widetilde L$ acting by $b+c$, $c\in\mathbf Z$, on $T$, then
\[
 R a-(C+c)a=\big(R e-(C+c)e\big)/26\in N.
\]
Therefore $R e\in l+(4+c)e+26N$, and in particular the coefficient of $v_0$ is a multiple of **26**, not just 13. The same argument applies to the adjoint. For a self-adjoint realization $-(R e)^2/26\equiv1\pmod2$; in a composition with a non-self-adjoint realization use $-(R^*e,R e)/26$, also odd. No change of universal presentation with the same integral extension hypotheses can change that parity.

## 5. An integral cycle for $52b$ via cancellation of four twists

Use $e=H_1$ in (2). Work with the returned square-two K3 $S$, its twist, and the projective moduli space $\mathcal M$ of twisted sheaves of vector $(0,h,0)$ in the integral lattice with period $\exp(B_{\rm tw})z_0$. This is the rank-zero, positive-square case of [Bayer–Macrì, §2, Remark 2.14, Theorem 3.6 and its following paragraph](https://arxiv.org/pdf/1301.6968#page=16). The vector is primitive; every support in $|h|$ is integral since $\operatorname{Pic}S=\mathbf Zh$, so pure sheaves of multiplicity one are stable. Use the Mukai isometry $\theta$ from $v_0^\perp$ to $H^2(\mathcal M,\mathbf Z)$, normalized by the similitude of a quasi-universal family. In particular $\beta=(0,0,1)$ corresponds to $e$ before applying $\theta$.

There is no need to push fourth classes through a rational map. Both $Y$ and $\mathcal M$ have divisor lattice $M$ without classes of square $-2$ or $-10$. By [Debarre–Macrì, Theorem 5.1](https://arxiv.org/pdf/1704.01439#page=9) the ample cone is a whole positive component. Choose the overall sign of the specified Hodge isometry to take the ample component to the ample component. This also preserves the positive three-orientation, since a Hodge isometry preserves the orientation of the real period plane. By [Markman, Lemma 9.2 and Theorem 1.3(2)](https://arxiv.org/pdf/1101.4606) this is a parallel transport operator (discriminant of order two) and is realized by an **isomorphism**. Transport $G_Y$ to $\mathcal M$ by this isomorphism, writing $G$ there as well, and put $V=[\mathcal O]-[G]$. Thus $\operatorname{ch}_{<2}V=0$, $\operatorname{ch}_2 V=J$. Writing $d=\pm\theta(\beta)$ one has $\int_{\mathcal M}Jd^2=26$ by §3. On the transcendental part $\theta$ applied to $\exp(B_{\rm tw})t$ identifies $T_{S,\mathbf Q}$ isometrically with $T_{\mathbf Q}$ up to the same harmless sign. This map is the one supplied by the moduli problem, not an assumed algebraic rational Hodge similarity.

Let $\mathcal U$ be the universal sheaf on the twisting gerbe of $S$ times the stable moduli gerbe of $\mathcal M$. Each inertia acts by one scalar character; choosing the dual gerbe reverses that convention. Equivalently take the étale local universals, which differ by line factors from the parameter and the fixed twist on $S$. For existence and descent see [Yoshioka, §§2.3, 3.14 and (3.22)–(3.23)](https://arxiv.org/html/math/0411538v2#S2.SS3), and [the gerbe description preceding (9)](https://arxiv.org/html/2402.13793v2#S2). Yoshioka's displayed positive-rank computation gives the normalization; it is **not** the rank-zero existence theorem being used. On $S_1\times S_2\times\mathcal M_1\times\mathcal M_2$ let $\mathcal U_{ij}$ denote the kernel at $(S_i,\mathcal M_j)$ on the gerbes. The derived product
\[
 \mathcal P=\mathcal U_{11}^{\vee}\otimes\mathcal U_{21}\otimes
             \mathcal U_{12}\otimes\mathcal U_{22}^{\vee}
\]
descends to an ordinary perfect complex: at **each** of the four vertices there is one weight and its opposite. This can be checked étale locally, where the line factors cancel canonically and scalar triple-cocycle factors are one. Let $p$ project to $S_1\times S_2$ and set
\[
 K=p_!\big([\mathcal P]\,V_1 V_2\big)\in K_0(S\times S),\qquad
 Z=c_2(K)-104\Delta_S\in\mathrm{CH}^2(S\times S).
\]
All products in $K$-theory are derived, duals are derived duals, and the push is the alternating derived pushforward. It is integral on the smooth projective base. Neither a universal sheaf on the coarse product nor a division in Chow is required.

Here are details of the normalization for **ordinary** GRR. Choose inverse-weight bundles $A_s,A_m$ of positive ranks $r_s,r_m$ on the two gerbes (on the surface use [Yoshioka, Thm. 3.14](https://arxiv.org/html/math/0411538v2#S3.Thmtheorem14); on the moduli gerbe dualize the bundle of sections after tensoring $\mathcal U$ by $A_s$ and a sufficiently high twist from $S$, by boundedness and base change). Then $U'=\mathcal U\otimes A_s\otimes A_m$ is ordinary. Use the rational cohomology symbol
\[
 U=\operatorname{ch}(U')/(r_s r_m).
\]
It starts in codimension one with $h+d$, $d=\pm\theta(\beta)$, and its codimension-two component paired against $t\in T_S$ on $S$ gives $\pm\theta(\exp(B_{\rm tw})t)$, consistently in each copy. Indeed $\mathcal U\otimes A_m$ is a quasi-universal twisted family of similitude $r_m$; divide its twisted character by this number. In the integral-lattice convention the input $\exp(B_{\rm tw})t$ cancels the surface $B$-field factor in the Mukai pairing. Equivalently first go to the unshifted period by $\exp(-B_{\rm tw})$. The compensating bundle $A_s$ in this latter convention has normalized first class of ordinary rational $(1,1)$ type, so its contribution to this mixed component pairs to zero with $t$. The other possible first-class change from the moduli side is multiplied by $h$ on $S$ and also vanishes. The degree-two moduli component paired with $\beta$ just reads the moduli part of $U_1$, up to sign. This is the quasi-universal Mukai formula; see [Bayer–Macrì, Defs. 2.5–2.7 and Remark 2.17](https://arxiv.org/pdf/1301.6968#page=9), [Huybrechts–Stellari, §3, compatibility (i)](https://arxiv.org/pdf/math/0411541#page=8) for $\operatorname{ch}(A_s\otimes E)=\operatorname{ch}^{-B}(A_s)\operatorname{ch}^{B}(E)$, and Yoshioka (3.22)–(3.23) for the degree-six integration formula. The square-root Todd factors have no codimension-one terms.

Explicitly, put $Q=\operatorname{ch}^{B_{\rm tw}}(\mathcal U\otimes A_m)/r_m$ in the twisted convention of Bayer–Macrì. The first component of $\operatorname{ch}^{-B_{\rm tw}}(A_s)/r_s$ after its rank is $-B_{\rm tw}+a_s$ with $a_s$ rational algebraic. Since $Q_0=0$ here (subscript denoting the rank component), $U_1=Q_1=h+d$ and
\[
   \int_S t\,U_2=\int_S t\,Q_2-(B_{\rm tw},t)d.
\]
The right side is precisely the Mukai pairing in the surface slot against $(0,t,(B_{\rm tw},t))$, with the possible overall convention sign. This subtraction is essential; discarding the $B$-term in just one of the two places would not give the asserted Hodge isometry.

To compute $\operatorname{ch}(\mathcal P)$ use the four $U$ factors with the indicated dual signs, dividing by the four normalized $\operatorname{ch}(\operatorname{End} A)/r^2$ factors, one per vertex. This is an exact ordinary identity from the four $U'$ factors before normalization. Those denominators start with $1+O(\mathrm{codim}\ 2)$ on individual factors. Thus the product begins in codimension four. Including $V_1V_2$ the minimum is eight, the relative dimension. To pair $\operatorname{ch}_2(K)$ with one transcendental class on each $S$ costs two more codimensions: each surface needs a mixed $U_2$ term because $U_1$ has only $h$ on that surface. No denominator, Todd correction, higher part of $V$, or $U_3$ can contribute. If the two mixed terms have different moduli indices the term integrates to zero (in each moduli factor it contains $Jd$ times a transcendental class). If they have the same index, the other vertex supplies $-d^2$ and both $U_2$ signs are positive even for a dual kernel. The two choices give, for $t,t'\in T_{S,\mathbf Q}$,
\[
 \int_{S^2}\operatorname{ch}_2(K)t_1t'_2
   =-2\left(\int_{\mathcal M} J d^2\right)
       \left(\int_{\mathcal M} J\,\theta(e^{B_{\rm tw}}t)\,\theta(e^{B_{\rm tw}}t')\right)
   =-52\,((b+2)t,t').
\]
The first Chern square of $K$ has zero such pairing since $H^1(S)=0$ and the two divisor summands are algebraic. Consequently $c_2(K)$ has the opposite pairing, and $Z$ acts by **$52b$** on the full transcendental space. The cohomological rank of this push is $26^2$ from its lowest terms, not the multiplier on $T_S$. Any other rational Hodge isometry from the graph return differs on $T_S$ by $\pm1$ (the field is totally real and self-adjoint), so it gives the same transported generator. Formula (3) leaves the factor-two gap between this integral construction and the least cohomologically possible multiplier; no claim of minimality of 52 is made.

## 6. Additional saturation statements, including the actual elliptic Picard rank

These refinements are not prerequisites for the placement or return.

**Extended lattice.** With $\Lambda=B_{\delta/2}(\mathbf Z\alpha\oplus L\oplus\mathbf Z\beta)$, one has $Q_0\Lambda=\Lambda$, since integral tensors commute with the shift and the signed exchange is integral in the shifted coordinates. The intersection of $Q_0P_4$ with $\Lambda$ is
\[
      \mathbf Z(2\alpha+\beta/2)\ \perp\
      \mathbf Z(2\alpha-\beta/2)\ \perp\ M,
\]
with first two squares $-2,2$. Indeed $(k,m,s)$ with $m\in M_{\mathbf Q}$ lies in $\Lambda$ iff $k$ is integral, $m-k\delta/2\in L$, and $s-(\delta,m)/2-k/4\in\mathbf Z$. Since $\delta/2\in L^*$, the middle condition forces $m\in M_{\mathbf Q}\cap L^*=M$ and $k$ even. The last reduces to $s-k/4\in\mathbf Z$. The intersection on the transformed perpendicular is just $T$, since $(\delta,L)$ is even. The orthogonal sum of the two intersections has index $2\cdot26^2$ in $\Lambda$ by the determinants. In particular the two axes need not be an unshifted integral hyperbolic summand.

**Primitive elliptic span.** Let $N_0$ be generated in $H^2(S_0,\mathbf Z)$ by $F,O,K,P,R_0,\dots,R_6$. Omit $R_6$ using the relation in §1. Its determinant is
\[
       (-7)(-4)^6\det(I_6-\mathbf1\mathbf1^t/7)=-4^6 .
\]
Thus a proper saturation would give an element of order two in its quotient. The possible halves lie in the radical of $N_0/2N_0$, exactly the six-dimensional even-sum permutation module on $R_0,\ldots,R_6$: the classes $R_i-R_j$ pair evenly with all generators; they span six dimensions since the omitted relation has odd orbit sum, and the invariant four-block is invertible mod 2. The subgroup of possible halves is invariant both under rotation and reversal. For reversal use the antiholomorphic map $(t,x,y)\mapsto(\bar t,\bar x,-\bar y)$ (all coefficients rational and $\bar\nu=-\nu$), which extends to the resolution. Its negative pullback on divisor classes sends $R_i$ to $R_{-i}$ and preserves the four fixed generators. The even-sum module splits under rotation into the two distinct irreducibles for $X^3+X+1$ and $X^3+X^2+1$, interchanged by reversal. Hence any nonzero such subgroup contains everything, in particular $(R_0-R_1)/2$. That class would be algebraic by integral $(1,1)$, of square $-2$ and fibre degree zero. By K3 Riemann–Roch one of its signs would be effective, thus vertical since $F$ is nef. Every vertical class belongs to $\langle F,K\rangle$, contradicting its nonzero anti-invariant part. This proves primitivity without presuming absence of Picard jumps.

**The rank is exactly ten.** Here is a short independent finite-field certificate. It uses only the necessary Frobenius condition on actual divisor classes, not the converse. The $g$-action forces $\rho(S_0)=10$ or 16: the invariants have rank four and each nontrivial rational constituent has dimension six, while $\rho\le20$. Reduce at $q=43$, choosing $\zeta\mapsto4$ in the residue field. The coefficients reduce to $(37,24,15,8)$ and the cubic discriminant to $20\ne0$; its constant is nonzero as well. All the preceding smoothness and resolution charts work over the localization at 43, giving good reduction. Use the action $\Phi$ on untwisted degree-two étale cohomology induced by raising coordinates to the $q$-th power. The cohomological dimension and $g$-decomposition agree with characteristic zero by smooth proper base change and comparison. On specialized divisors $\Phi/q$ acts by inverse Galois Frobenius, of finite order over $\mathbf Q$. See [van Luijk, Prop. 2.2 and Cor. 2.3](https://arxiv.org/html/math/0506416v2#S2). The span of specialized characteristic-zero divisors is stable by equivariance for the decomposition group, as specialization of a divisor by closure commutes with the residue action. All geometric characteristic-zero divisor classes here can be taken over $\overline{\mathbf Q}$: the Picard scheme has zero tangent space since $H^1(\mathcal O)=0$.

Let $\chi$ be the quadratic character of $\mathbf F_{43}$, extended by zero. Put
\[
 A(u)=\sum_{a=0}^{42}\chi(a^3+(37u+24)a+15u+8),\qquad
 s_j=\sum_{u^6=4^j} A(u).
\]
For reproducibility the six summands in increasing nonzero $u$ in each row are
\[
\begin{array}{c|rrrrrr|r}
 j&&&&&&&s_j\\\hline
 0&-4&-7&-8&4&-11&-4&-30\\
 1&-4&-10&-1&10&-4&10&1\\
 2&2&-5&13&-2&-4&-6&-4\\
 3&-1&-11&-12&1&0&-1&-24\\
 4&4&-12&-8&-6&-8&12&-18\\
 5&-1&3&10&-11&-1&6&6\\
 6&13&-9&8&6&-2&0&16
\end{array}
\]
Here $A(0)=10$; the table follows by using $a^{21}$ reduced to $0,1,-1$ to evaluate $\chi(a)$. For the map $g^j\Phi$ the nonzero finite fixed base points solve $t^{42}=4^{-j}$, giving seven choices of $t$ over each $u^6=4^{-j}$. The other coordinates on these fibres are in $\mathbf F_{43}$. At infinity the two rational components each give $q+1$ fixed points, with one shared point (on each component the map is a scaling times Frobenius in a rational parameter). Thus
\[
  \operatorname{Tr}(g^{j*}\Phi\mid H^2)=3q+A(0)+7s_{-j}.
\]
Indeed the graph intersects the diagonal transversely since the differential of Frobenius vanishes; pairing their classes by Künneth and duality gives the alternating trace, with $H^0,H^4$ terms $1,q^2$ and no odd cohomology. This avoids any assumption about Tate classes in the reduction.

On the $\zeta$-eigenspace the trace is $\sum s_j\zeta^j$ by Fourier inversion. One of its three dimensions is supplied by the projected sections, with Frobenius eigenvalue $-q$: $37$ is nonsquare, so Frobenius sends each $R_i$ to its inverse section. Inversion negates the differences modulo the vertical and zero-section classes, and those differences are already in the nontrivial representation. The residual trace is therefore
\[
    \tau=\sum_{j=0}^6 t_j\zeta^j,\qquad (t_j)=(13,1,-4,-24,-18,6,16).
\]
If $\rho=16$, the additional algebraic six-space is a rational rank-one $\mathbf Q(\zeta)$-module, stable under $\Phi/q$ commuting with $g$. On this module $\Phi/q$ is a finite-order field scalar, hence $\eta=\pm\zeta^j$ (the only roots of unity of this cyclotomic field). The remaining single eigenvalues on the conjugate characters would be $\tau-q\eta,\bar\tau-q\bar\eta$. Their product must be $q^2$ by the perfect pairing on the perpendicular to specialized divisors and the Frobenius similitude factor $q^2$. This would imply
\[
   \operatorname{Tr}_{\mathbf Q(\zeta)/\mathbf Q}(\tau\bar\tau)/q
   =2\operatorname{Tr}_{\mathbf Q(\zeta)/\mathbf Q}(\tau\bar\eta).
\]
The left side is $(7\sum t_j^2-(\sum t_j)^2)/43=222$; the right side is among $\pm(202,34,-36,-316,-232,104,244)$ by $2(7t_j-\sum t_i)$. This contradiction proves $\rho=10$. With primitivity this identifies the entire $\operatorname{NS}(S_0)=N_0$. Restriction to the generic fibre modulo $F,O,K$ also gives the free Mordell–Weil basis $R_0,\ldots,R_6$ with $P=\sum_i R_i$ in the group law. Indeed the kernel modulo the zero section is vertical by closing a rational function from the generic fibre, and every point gives a section.
