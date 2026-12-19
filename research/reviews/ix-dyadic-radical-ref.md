# IX.139d · The square-zero radical: two levels, torsion and an equivariance obstruction

Compares [IX.139a](ix-abelian-horizontal-ref.md) and [IX.139b](ix-abelian-vertical-ref.md). The obstruction in §7 is to the equivariant constructions, not to arbitrary cycles.
## Verdict and choices

Both proposed existence arguments work in this case, at their **different** levels, conditional on the rational and geometric ingredients of IX.139 §§1–4 and the special-fibre argument of §6. In either construction the degree-four integral Hodge restrictions are exactly the even-trace sublattice of the invariant fibre lattice. The three odd-coefficient middle columns in total degrees $2,4,6$ have torsion $(\mathbf Z/2)^d$ with $d=1,4,1$, respectively. It really must be dealt with. I find no missing conductor or rank exception in either proposed middle calculation.

* For the shortest proof without equivariant Chern classes I would use the **horizontal report's group**, with just its **mod-two** condition: the mod-four restriction there is unnecessary (§4 below). Every middle torsion vector then has an algebraic representative **killed by two on the total space**. Keep the original special-fibre spanning argument, or use four special fibres. Do not import the other report's assertion of free even coinvariants at this level.
* The **vertical report's group** has free even coinvariants and needs only three special fibres. Its Fourier calculation is correct, including the two independent cubic terms not obtained from divisor products. The direct punctured-base Bockstein lemma below replaces the loop detector for cycles and needs no assumption on rational Hodge classes. It also treats the degree-six section. A corrected Chern expression with torsion **middle projection** is not ipso facto torsion as an integral class. There is no need for it to be so in the filtration proof. If actual total-space torsion dimensions are desired, taking the last high system of even degree gives them directly (§6).
* Neither argument proves the integral result at the original unrestricted non-Gorenstein level. In fact the equivariant method hits a genuine obstruction there (§7). This is not a nonalgebraicity conclusion.

## 1. A common convention and the actual arithmetic images

Write $D=R^\vee$, $I=(R:D)$, $A=R/2=\mathbf F_2 e\oplus\langle x,y\rangle$, $e=1$, $(x,y)^2=0$. On the first summand of $\Lambda/2=A\oplus A^*$ take $e,x,y$ and on the second take the corresponding dual basis $z,u,v$. Use the same symbols for fibre covectors via $Q$ modulo two, so for instance $z$ reads the coefficient of $e$, and $x$ reads that of $u$. Thus the horizontal report's covectors $(x,v_1,v_2,d,w_1,w_2)$ are $(z,u,v,e,x,y)$ here. For each displayed involution the substitutions work also on covectors; taking inverses does not change fixed spaces. Products of letters are exterior products unless explicitly called Boolean (then $b^2=b$). Set $W=\langle x,y,u,v\rangle$, $\Omega=xu+yv$. The reduced forms are
\[
 H_1=ez+\Omega,\quad H_x=xz,\quad H_y=yz,\qquad
 J_1=exzu+eyzv+xyuv,\quad J_x=xyzv,\quad J_y=xyzu.
\]
These follow by the determinant pairing and the integral raise-both-indices/duality map; in particular one must not compute $J_1$ by dividing a reduced square by two. When needed, $x,y$ have integral lifts in $R$, made totally positive by adding large even integers. They and $1$ form a dyadic basis, not necessarily a global integral basis.

For $w\in W$ write $N_w:e\mapsto e+w,\ h\mapsto h+Q(w,h)z$ for $h\in W$, with $z$ fixed. Put
\[
 L=N_u,\quad K=N_v,\quad P:u\mapsto u+x,\quad S:u\mapsto u+y,\ v\mapsto v+x.
\]
Unmentioned letters are fixed. The two groups are
\[
 G_H=\langle L,K,P,N_y\rangle,\qquad G_S=\langle L,K,S\rangle.
\]
In $G_H$, conjugating $L$ by $P$ then multiplying by $L$ gives $N_x$ up to $e\mapsto e+z$. In $G_S$, the analogous operations with $S$ and $L,K$ give $N_y,N_x$ with no central term. A central term in $N_w(e)$ does not affect any fixed-space argument below.

Here is a lift argument that covers both groups without dividing by any potentially nonunit local coordinate. Subscript 2 denotes tensoring integral lattices with $\mathbf Z_2$. Let $\mathfrak m$ be the preimage of $(x,y)$ in $R_2$, the unique maximal ideal. Then
\[
 \mathfrak m^2\subset 2\mathfrak m.
\]
Indeed $b\in\mathfrak m$ gives $b^2\in2R_2$ and $N(b)^2\in 8\mathbf Z_2$ by the rank-three multiplication determinant. Hence $N(b)\in4\mathbf Z_2$. For $b,c\in\mathfrak m$, $bc/2\in R_2$ has even norm, so is a nonunit. This works also for norm zero and split local fields. Lower shears by $u,v$ give $L,K$. Multiplication embeds $I_2/2I_2$ in $\operatorname{Hom}_A(A^*,A)$: a map into $2R_2$ has entry in $2I_2$. The images of $u,v$ lie in $(x,y)$ since respectively $yu=xv=0$; the image of $z=xu$ is zero. Symmetry of the resulting $2\times2$ block follows from $\operatorname{Tr}(b\xi\eta)$. The source has dimension three, hence **all** symmetric blocks occur. This gives $P,S$ and the second diagonal block. For the latter take an entry $b$ and the lower entry $c=v$; $t=1+bc$ is a unit reducing to $1+y$. The diagonal $\operatorname{diag}(t,t^{-1})$ gives $N_y$ and is a shear word by
\[
 U(b)L(c)=L(c/t)\operatorname{diag}(t,t^{-1})U(b/t).
\]
All these words are independently realizable at the required precision and trivially at the auxiliary prime by CRT in $I,D$. In the other direction correct $-I$ at the auxiliary prime by shears trivial modulo $2^k$ (and any other prescribed prime). This gives $-I$ to arbitrary dyadic precision, also for the horizontal report's optional mod-four subgroup containing $-I$. No global torsion element is being asserted. Odd-prime control, finite index and the rational construction are unchanged.

## 2. Fixed vectors, Bocksteins and the horizontal bound

Write $M_j=\bigwedge^j V$ integrally. The following table gives **bases** of $(M_j/2)^\Gamma$:

| $j$ | $G_H$ | $G_S$ |
|---|---|---|
| 1 | $z$ | $z$ |
| 2 | $ez+\Omega,xz,yz,zv$ | $ez+\Omega,xz,yz$ |
| 3 | $zxy,zxu,zxv,zyv$ | $zxy,zyu,zxv,z\Omega$ |
| 5 | $zxyuv$ | $zxyuv$ |

For degree one use the four translations. In degree two write $aez+er+zs+\beta$ with $r,s\in W$ and $\beta\in\bigwedge^2 W$. The $ez$ coefficient under the four translations forces $r=0$, and then $\iota_{Q(w,-)}\beta=aw$ gives $\beta=a\Omega$. The remaining $s$ is fixed by $P$ or $S$. In degree three write $e\alpha+z\beta+ezr+\tau$ with $\alpha,\beta\in\bigwedge^2W$, $\tau\in\bigwedge^3W$. The $ezW$ terms give all four contractions of $\alpha$ zero. What remains is $w\wedge r+\iota_{Q(w,-)}\tau=0$; contracting again gives $Q(w,r)w=0$, hence $r=\tau=0$. On $\bigwedge^2W$, $P-1$ sends $yu,uv$ to $xy,xv$ and kills the other four basis wedges. $S-1$ sends $xu,yv$ to $xy$, $uv$ to $\Omega+xy$, and kills $xy,xv,yu$. This proves both degree-three rows. Degree five is dual to degree one via volume and $Q$; degree four has the degree-two dimension by the same integral duality used for $J$.

For odd $j=1,3,5$, $H^0(B,M_j\otimes\mathbf Q)=0$. Thus
\[
 H^1(B,M_j)_{\rm tors}=H^0(B,M_j\otimes\mathbf Q/\mathbf Z)
  =\delta_B (M_j/2)^\Gamma,
\]
with $\delta_B$ injective. Indeed the odd primary parts vanish by the odd-prime images of IX.139; already $-I$ modulo four excludes an invariant element of order four, hence all higher dyadic orders. A loop with this action recovers $w$ from $\delta_B(w)$ by reducing $(\gamma-1)\widehat w/2$ modulo two. This is detection of the **torsion subgroup**, not of arbitrary middle classes.

In Boolean notation invariant refinements for $H_1,H_x,H_y$ are
\[
 q_1=ez+xu+yv+\epsilon u,\qquad q_x=x(1+z),\qquad q_y=y(1+z),
 \qquad \epsilon=1\ (G_H),\ 0\ (G_S).
\]
For example $P$ adds $x^2=x$ to $xu$, canceled by the linear term; $S$ adds $xy+yx=0$. The lower generators add $z+z^2=0$ to the relevant radical refinement. The same works for all lifts by addition and the zero refinement of an even form. IX.135 §2 and IX.139 §5 therefore give algebraic divisors $D_a$ with all specified restrictions. The map $b\mapsto \operatorname{Tr}(b)-b$ has determinant two and image the even-trace sublattice. Products $D_1D_b$ cover this lattice, and no divisor product on fibres goes beyond it since the reduced regular trace is the constant coefficient and $\operatorname{Tr}(ab)\equiv\operatorname{Tr}(a)\operatorname{Tr}(b)$.

Here is a direct proof this is **all** the degree-four Hodge restriction lattice at either level. For an integral Hodge class with restriction $\alpha=J_a$, puncture $B$ once. By the rational no-middle-Hodge assertion of IX.139 §4 and the multiplication eigenspaces, its real class there is represented by the constant vertical four-form of $\alpha$: the last filtration has disappeared and restriction is an isomorphism on the $2^4$ eigenspace. This form $\omega$ has integral periods. Define $\phi(\partial C)=\int_C\omega\bmod\mathbf Z$ on smooth three-boundaries and extend to cycles by divisibility of $\mathbf R/\mathbf Z$. On the three-torus of lattice vectors $a_1,a_2,a_3$ evaluate $\phi$ on its parametrized fundamental cycle, calling the result $h$. Sweeping it around a flat loop has zero integral; permutations and repeated arguments give the usual alternating rule by comparing chains inside the at-most-three-dimensional image torus. The triangle $0,a_1,a_1+b$ times the last two circles gives
\[
 h(a_1+b,r,s)-h(a_1,r,s)-h(b,r,s)=\tfrac12\alpha(a_1,b,r,s)\pmod{\mathbf Z}.
\]
Thus $2h$ is an invariant alternating trilinear character. Its invariant torus subgroup is finite (the real fixed tangent space is zero), so by the torsion calculation above $4h=0$. Additivity on each cyclic direction implies dependence modulo four. Invariance under $-I$ modulo four now gives $h=-h$, so $h$ is half-valued and factors modulo two. In $\mathbf F_2$ notation its defect is exactly $\bar\alpha$. Apply $K$ to $(e,y,z)$: the extra $z$ in $y+z$ contributes nothing, giving $h(v,y,z)=\bar\alpha(e,v,y,z)=\bar a_0$ for the constant coefficient of $a$. Apply $L$ to $(x,y,v)$ to get $h(z,y,v)=\bar\alpha(x,z,y,v)=0$. Hence $\bar a_0=0$, as claimed. This avoids the transfer proof of the horizontal obstruction; no equivariant lift of the Hodge class is assumed.

## 3. A direct edge lemma, including equivariant Chern classes

Let $U=B\setminus\{b\}$, of cohomological dimension one, and consider torus fibres $F$. Suppose $c\in H^j(Y_U,\mathbf F_2)$ has fibre value $w$. Then the ordinary integral Bockstein $\beta c$ has zero fibre class and first edge $\delta_U(w)$. To see it, lift a mod-two cocycle representing $c$ to an integral cochain $C$ and on each contractible base disk choose integral **cocycles** $C_i$ lifting that same cocycle. These exist since the fibre cohomology is free, and a lifted coboundary adjusts the reduction on cochains. The local primitives $(C-C_i)/2$ of $dC/2$ have overlap differences $(C_j-C_i)/2$, giving precisely the connecting cocycle on fibre cohomology, up to an immaterial sign. The restriction $H^1(B,M_j)\to H^1(U,M_j)$ is injective by local cohomology. In particular an invariant covector extends to a character of the split fundamental group, zero on the section, and its Bockstein is an algebraic torsion divisor with this edge. Cup with an integral divisor of fibre class $F_0$ gives $\delta_B(w\wedge\bar F_0)$ by the coefficient sequence. Finite isogeny pushforward over $B$ is compatible with this calculation by local fibre transfer on the same disks.

For inversion $\iota$ let $P_d$ be the Boolean functions of degree at most $d$ on $F[2]$. In Borel cohomology
\[
 H^d_\iota(F,\mathbf F_2)=P_d,\qquad H^d(F,\mathbf F_2)=P_d/P_{d-1}.
\]
In fact the Borel spectral sequence bounds the dimension by $\sum_{j\le d}\binom6j$. Degree-one characters of $\Lambda\rtimes C_2$ from lattice covectors restrict at $\mu/2$ by evaluation on $(\mu,\iota)$, and the base generator $t$ restricts to $t$ everywhere. Products realize all square-free monomials padded with powers of $t$. This attains the bound; forgetting equivariance retains exactly the degree-$d$ symbol. The description is equivariant for monodromy. Integrally all odd total degrees vanish by the cyclic-group cohomology of the free modules with action $(-1)^j$ in fibre degree $j$. For even $d$ the kernel of ordinary fibre restriction in $H^d_\iota(F,\mathbf Z)$ is killed by two by transfer, and is exactly the injective Bockstein image of $H^{d-1}_\iota(F,\mathbf F_2)$. Its fixed-point polynomial after reduction is unchanged from that preimage, since $\beta(t^{d-1})$ reduces to $t^d$.

**Direct detector.** If $Z\in H^d(Y,\mathbf Z)$, $d$ even, has ordinary fibre value zero and an integral equivariant lift, its middle class is $\delta_B(w)$, with $w$ the degree-$(d-1)$ symbol of the lift's fixed polynomial. Indeed the equivariant fibre restriction is $\beta(P)$ for a unique, hence invariant, $P\in P_{d-1}$. Over $U$ it extends in equivariant mod-two cohomology by the one-dimensional base. The Bockstein of the extension equals the given equivariant lift over $U$ because restriction in equivariant integral degree $d$ is injective there ($H^{d-1}_\iota(F,\mathbf Z)=0$). Forget equivariance and apply the preceding disk calculation, then injectivity on $H^1$. This proves the formula without assuming anything about the rational middle part, and avoids a possible confusion between restriction to one loop and detection of a free summand.

For degree six the unique nonzero fixed vector $z$ of $\Lambda/2$ is an algebraic two-torsion section $s$ by the finite étale two-torsion scheme. The equivariant Thom class of $[s]-[0]$ has fixed polynomial the sum of the two point indicators: at the relevant point the Euler class is that of three complex sign representations. Their sum is $(1+x)(1+y)(1+z)(1+u)(1+v)$ since $e$ is the coordinate changing between the two points. The degree-five symbol is $zxyuv$. This proves the desired edge calculation at both levels. In particular it does **not** rely on wedging degree-three invariants with $H_1$ in the $G_S$ case: that operation is zero on its whole table row modulo two.

## 4. The isogeny proof for $G_H$; why level two suffices

Set $\Lambda'=\ker(z:\Lambda\to\mathbf F_2)$, dyadically $\mathfrak m\oplus D_2$. The map $p:Y'\to Y$ with this lattice is algebraic of degree two: quotient by $\Lambda'/2\Lambda\subset Y[2]$ and factor $[2]$. The forms $F_a=p^*H_a/2$ for $a=x,y$ are integral on $\Lambda'$ since $H_a$ reduces to $az$. On $\Lambda'/2\Lambda'$ the vector $z$ in the second summand belongs to the radical of both reductions since $a\mathfrak m\subset2\mathfrak m$ has scalar coefficient divisible by four.

There is a useful strengthening of the local argument. Any lattice endomorphism of the given $E_2$-linear kind has matrix entries in $R_2,I_2,D_2,R_2$, respectively (the multiplier ring of $D_2$ is $R_2$ by duality). It carries $\mathfrak m\oplus D_2$ into itself because $I_2D_2\subset\mathfrak m$. Thus for $g\equiv1\pmod{2\Lambda_2}$ in the sense of endomorphisms, $(g-1)/2$ carries $\Lambda'_2$ into itself. **The action on $\Lambda'/2\Lambda'$ factors through the original mod-two image.** Also $b z\in2\mathfrak m$ for all $b\in I_2$: write $z=xu+2\eta$ with $\eta\in D_2$ and use $\mathfrak m^2\subset2\mathfrak m$. This proves that the upper lift fixes the indicated radical vector directly.

On the quotient by that vector, $L,K$ act trivially since products of radical elements are even and the first scalar input is even. The diagonal lift of $N_y$ acts trivially by $(t-1)\mathfrak m\subset2\mathfrak m$ and the reduced action on $D_2$. Only the single generator $P$ remains. For an automorphism $g$ preserving any alternating form, the defect $q\circ g-q$ of a quadratic refinement is linear and vanishes on $\ker(g-1)$. It equals $\ell\circ(g-1)$ for some linear $\ell$, so $q+\ell$ is fixed. This works without a rank assumption on the quotient form. Pull back the invariant refinements and use the ordinary divisor construction on $Y'$; a principal polarization there is unnecessary.

Write $A_b$ for the Bockstein divisor of the invariant covector $p^*b$ on $Y'$, $b=v,y$; these are fixed by the group modulo $z$. Write $D'_a$ for the divisor of $F_a$. Fibrewise
\[
 p_*(F_a\wedge p^*\widehat b)=H_a\wedge\widehat b
\]
for any integral lift of the fibre covector. This follows by rational pullback/trace and torsion-freeness of integral fibre cohomology, **before** reducing modulo two. The classes $p_*(D'_a A_b)$ for $(a,b)=(x,v),(y,v),(x,y)$ therefore have edges $\delta_B(zxv),\delta_B(zyv),\delta_B(zxy)$. The Bockstein divisor of $z$ downstairs times $D_1$ supplies $\delta_B(zxu+zyv)$. These four algebraic torsion classes span the degree-four middle torsion. The second one times $D_1$ supplies $\delta_B(zxyuv)$ in degree six. These are actual classes killed by two, no extension ambiguity. This proof also works unchanged if the originally proposed mod-four level is retained.

## 5. The Fourier proof for $G_S$

The invariant refinements in §2 now have $\epsilon=0$. One can use algebraic symmetric lines with exactly these fixed signs, including the linear refinement $z$ of the zero form. Indeed the IX.135 topological line has inversion $(r,c)\mapsto(-r,c)$ and sign $(-1)^{q(\mu)}$ at $\mu/2$. Lefschetz gives an algebraic line of the same integral first class. Its inversion quotient lies in $\operatorname{Pic}^0(Y)=f^*\operatorname{Pic}^0(B)$ by the section and $H^1(Y,\mathbf Q)=H^1(B,\mathbf Q)$, and is trivial on zero. Rigidify and normalize inversion there; its square is the identity. Under a topological comparison the two actions differ by $g:Y\to\mathbf C^*$ with $g(-r)g(r)=1$ and $g=1$ on zero. Since $H^1(Y,\mathbf Z)=f^*H^1(B,\mathbf Z)$, it has a continuous logarithm zero on zero. That logarithm is odd and vanishes at fixed points. Hence the prescribed signs are preserved. For the zero form one can equally use the algebraic torsion character line.

The correction
\[
 T_b=\operatorname{Tr}(b)D_1^2-2D_1D_b
\]
has fibre value $2J_b$ and Boolean degree at most two since $q_1^2=q_1$. A product with even fibre value can be corrected by this recipe: $J_R$ is saturated in fibre cohomology as the invariant lattice. The following are the four cubic symbols **after** ordinary fibre-zero correction:

| class before any $T_b$ subtraction | cubic symbol |
|---|---|
| $D_xD_y$ | $xyz$ |
| $D_zD_1$, where $D_z$ is the character line | $z\Omega$ |
| $c_2(\mathcal F_x)-D_1D_x$ | $xyz+z\Omega+xzv$ |
| $c_2(\mathcal F_y)-D_1D_y$ | $xyz+z\Omega+yzu$ |

The first product has even fibre restriction by $(xz)(yz)=0$ in the exterior algebra; its polynomial is $xy(1+z)$ in the Boolean algebra. The second has zero fibre restriction and polynomial $ez+z\Omega$. For the last two take totally positive lifts $a=x,y$, and let $\mathcal F_a$ be the ordinary relative transform of $L_a$ by the normalized Poincaré line, identifying the dual by the principal polarization. It is an algebraic vector bundle of rank $r=N(a)$ by ampleness, vanishing and base change, with inversion linearized by simultaneous inversion. On a fibre pullback by the polarization isogeny $a$ gives $H^0(L_a)\otimes L_a^{-1}$ up to a constant line by translation and the biextension formula. Since $a^*H_{a^{-1}}=H_a$ it follows that
\[
 c_2(\mathcal F_a)|_F=\binom r2 H_{a^{-1}}^2=(r-1)J_a.
\]
Thus the correction index is $b=(r a-\operatorname{Tr}(a)1)/2\in R$. Indeed multiplication by a nonzero radical element has rank **one** modulo two, so $4\mid r$ by the integral elementary divisors, and the trace is even.

At $p\in F[2]$ the trace of inversion on the space of sections is
\[
 2^{-3}\sum_{\nu\in F[2]}(-1)^{q_a(\nu)+Q(p,\nu)}.
\]
This is the holomorphic Lefschetz fixed-point formula, with isolated fixed points, denominator $\det(1-(-1))=8$, no higher cohomology, and the rigidified two-torsion Poincaré character given by the pairing. For $a=x$, $q_x$ vanishes on the four-dimensional radical $x=z=0$. Summing first on this radical gives zero unless $p\in\langle x,z\rangle$; on that plane the remaining rank-two sum is $\pm2$, so the whole trace is $\pm4$. Interchange $x,y$ for the other case. Hence the number of minus lines is $r/2$ off the plane and $r/2\pm2$ on it. The mod-two coefficient of equivariant $c_2$ is the binomial coefficient of this number choose two, namely $r/4$ modulo two plus the plane indicator. This includes $r=4$ and $8\mid r$; only the constant changes. The two indicators are
\[
 I_x=(1+x)(1+y)(1+z)(1+v),\qquad I_y=(1+x)(1+y)(1+z)(1+u).
\]
For instance $q_1q_x=xu+xzu+xyv+xyzv$, while $I_x$ has quartic $xyzv$ and cubics $xyz+xyv+xzv+yzv$. The quartics cancel and the stated cubics follow; the other case exchanges $(x,u)$ and $(y,v)$. Subtracting $T_b$ changes neither cubic. The table is a basis of the $G_S$ degree-three row, so §3 gives all four Bocksteins. This does not infer an algebraic cycle from a calculation of possible signs: the lines, transform bundles and corrections have all been constructed.

## 6. Vertical distinction and actual torsion of the fourfold

For even total degree $2i$, the last column is exactly $H^2(B,M_{2i-2})$ because the sole possible incoming $d_2$ starts at the zero integral odd invariant space. This equals the integral coinvariants by oriented duality on $B$. It is generated algebraically by the special fibres of IX.139, irrespective of freeness. Thus after subtracting the horizontal class, the middle projection of an integral Hodge class is torsion by §4 of IX.139; subtract the middle cycles just computed and use the special fibres. No splitting or assertion that a Chern expression is torsion is needed.

For more precise group calculations the determinant map $(\bigwedge^2\Lambda)_\Gamma\to D$ is surjective. Away from two it has no kernel after localization, as in the vertical report: at the auxiliary prime only the three paired terms survive by the independent weights. At other odd primes lower shears kill pure $D$ wedges and identify $b\otimes t=1\otimes bt$; upper shears kill $R\wedge ID$. To see $R/ID$ is cyclic, choose a global basis $1,X,Y$ with $XY$ scalar by subtracting integer constants, and let $Z,U,V'$ be its trace dual. If $X^2=h+bX+dY$, then $XU=Z+bU$, $XV'=dU$; $X/U$ sends $U,V',Z$ to $X,d,X(X-b)$, hence belongs to $I$. Likewise $Y/V'\in I$, so $X,Y\in ID$. This proves the claim even at bad odd primes. The surjection to a free lattice splits as abelian groups. At two use the degree-two table and duality. The $G_S$ kernel is zero; the $G_H$ kernel is a nonzero cyclic two-group. The same applies in degree four by integral duality.

For **mod-two** $G_H$ that cyclic group is exactly $\mathbf Z/2$: the extra dual invariant $zv$ cannot lift modulo four, since an upper shear of entry $2b$ with second diagonal block for $b$ changes $zv$ by $2zy$ modulo four, independently of any correction twice a form. This shear is available by CRT, and the three ordinary invariants lift. Dualizing the coinvariants gives the assertion. For the **optional mod-four** subgroup the same argument with $4b$ bounds the exponent by four, not by two. This distinction can be real: take $R=\mathbf Z+4\mathcal O_E$, use a normalized basis $1,X,Y$ lifting the radical with $XY$ scalar, and write $X^2=h+bX+dY$, $Y^2=k+fX+gY$. Starting from four times an integral complementary basis, the constants subtracted in normalizing are multiples of four, so $b,d,f,g$ are multiples of four and $h,k,XY$ multiples of sixteen. Choose $P$ lifted by $X/U$, and the diagonal by $1+Y$ using $Y/V'$ and $V'$. Then $P$ fixes $Z,V'$ modulo four since $(X/U)Z=X(X-b)$ and $(X/U)V'=d$. The diagonal acts on $Z,V'$ by $Z,V'-Z$ modulo four since $YZ\equiv0$, $YV'=Z+gV'$. Both lower generators fix the second summand and $-I$ fixes its wedge. Thus $ZV'$ lifts the extra invariant modulo four and the cyclic group is $\mathbf Z/4$ in this example. None of this changes the odd-coefficient middle calculations.

Three special fibres suffice for $G_S$ by the determinant map using $(1,0),(0,d_i)$ for a totally positive basis of $D$ (extend a primitive positive rational-ray generator, then shift the others by large positive multiples). For $G_H$ add $(1,0),(Y,d_1)$ with $Y$ lifting $y$. The difference of its wedge and the first wedge is a determinant-kernel element detected by $zv$ modulo two, hence generates that cyclic kernel. Both determinant values are totally positive. This gives four fibres also at the optional mod-four level.

**Actual torsion, if desired.** For $G_H$ all middle torsion generators lift as order-two classes by §4. Since restriction to the ordinary fibre has torsion-free target, the total torsion in those even degrees is the direct sum of the last-column torsion and the computed middle torsion: choose the exhibited lifts of a basis. For mod-two $G_H$ the dimensions in $H^2,H^4,H^6$ are therefore $1,5,2$ over $\mathbf F_2$. For $G_S$ one can ensure dimensions $1,4,1$ as follows, without analyzing possible integral extensions at an arbitrary cut degree.

Take $B\subset S_0$ in an even multiple of the high linear system on the **unblown-up** surface, with the same simple imposed points. For any mod-two exterior system, invariant fibre classes over $B$ are restrictions of invariants over $S_0$ by the surjection on $\pi_1$. Their Leray $d_2$ over $B$ is the restriction of a class $\xi\in H^2(S_0,M_{j-1}/2)$. Under Poincaré duality, pushing this restriction along $B\hookrightarrow S_0$ in degree-zero homology gives $\xi\cap[B]=0$, since $[B]$ is even. That push is an isomorphism on $H_0$ with these coefficients by the same surjection on $\pi_1$. Thus $d_2=0$ on all these invariants over $B$; no further differential is possible. Every $w$ in the odd rows lifts to ordinary mod-two cohomology, and its ordinary Bockstein is killed by two with edge $\delta_B(w)$ by §3. The last column is free for $G_S$, so these exhaust the actual torsion and are algebraic by the filtration proof. The same even-cut argument also kills the integral $d_2$ from fibre invariants: its value on $S_0$ is killed by two by naturality under inversion, so capping with the even class again gives zero. In particular topological integral lifts of $J_1$ on these cuts do not contradict the proved obstruction to **Hodge** lifts.

## 7. A limitation at the original unrestricted dyadic level

At that level the arithmetic image contains $L,K,P,S$ and the other diagonal upper shear $P':v\mapsto v+y$. The invariant $z\Omega=zH_1$ still exists: all upper entries kill $z$ modulo two, and the lower-right entry acts on this line invertibly, hence trivially. In fact the degree-three invariants are $zxy,z\Omega$ by intersecting the fixed spaces above and observing that $x,y$ can only change by multiples of $z$ (the upper-left scalar residue is one by the determinant). But there is **no invariant Boolean polynomial of degree at most three with cubic symbol $z\Omega$**. Indeed write it as $z(xu+yv)+p_2$. Under $P$ the cubic expression changes by $zx$, forcing the coefficient of $zu$ in $p_2$ to be one; $P'$ similarly forces that of $zv$ to be one. Under $S$ the cubic expression is unchanged and those two coefficients produce $zy+zx$, which cannot be canceled by any other degree-at-most-two term. Adding the invariant $zxy$ to the cubic does not help. By the direct detector no ordinary fibre-zero class with an integral inversion-equivariant lift can realize this missing middle generator. This explains why the modified levels matter; it says nothing against algebraicity by non-equivariant cycles on the unrestricted level.
