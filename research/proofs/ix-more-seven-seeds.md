# IX.82 · A second actual order-seven orbit ideal, a rank-one placement, and the dyadic obstruction

For the general placement require the specified K3 trace complement, not just its real signs. See the [independent audit and further cuts](../reviews/ix-more-seven-ref.md).
All quadratic forms use the full cup/Beauville squares, not half-squares. The determinant is unsigned. Write $t=\zeta_7+\zeta_7^{-1}$, $t_1=t,t_2=t^2-2,t_3=1-t-t^2$, $E=\mathbf Q(t)$, $b=2+t$, $p(X)=X^3-5X^2+6X-1$, and $\Delta_j=1-4t_j^2$. Identify the active embedding by $t>0$. Use the extended space, effective exceptional half $\delta$, and operator convention of [IX.75 §§2–3](ix-hilbert-cubic.md). The arithmetic here is independent of the local transport theorem.

**Conclusions.**

* There is another simple rigid ideal with Ext dimensions $(1,0,17,0,1)$: the graph on an elliptic K3 with fibres $I_0^*,IV$, **one fixed rational curve, eight isolated points including a scalar point, and ten attached planes**. This includes a triple concurrence on the K3, not a triple locus in the Hilbert square. There is an explicit rank-one integral placement of the central $26/p'(b)$ slice using a section, a line twist and a lifted spherical twist. No CM centre, varying companion or fractional normalization is needed for this slice. All admissible rank-seven complements can also be placed at this same geometric centre.
* There is **no second dyadic determinant for an eight-space reaching a K3 seven-space by the stated Ext bound**. In fact for *any* actual simple perfect complex without negative self-Exts on a K3 Hilbert square, with $\operatorname{ext}^2\le18$, a multiplicity-eight conductor-seven cubic eigenspace containing a K3-signature seven-space is necessarily one of the three old $\Phi_0\perp\langle-\Delta_j\rangle$, $\Phi_0=\langle t,t,-1,-1,-1,-1,-1\rangle$. The bound includes one excess. Thus the new geometry cannot give the standard mirror or either rigid degree-two system.
* **Multiplicity seven does not evade the obstruction for a reduced order-seven orbit ideal.** At either multiplicity, if the integral eigenvalue is nonconstant modulo 2, a primitive degree-two seven-space occurring this way must have dyadic Hasse sign $-1$. In particular $2\Phi_0$ is excluded. This needs no Ext bound. It allows arbitrary plane classes and multiplicities, and changes of all curve and point data, not just the structure sheaf gluing. An odd generic multiplicity on a single graph, or any nonempty proper subset of the three power graphs with multiplicities one, has the required nonconstant residue. A rank-seven attempt outside this result must use an eigenvalue in $\mathbf Z+2O_E$, with nonreal residual spectrum under the Ext bound. More limitations are in §7. None of this is an obstruction to HC itself.

## 1. Explicit elliptic surface and ten curves

Take $a\ne0$, $4a^3+27b_0^2\ne0$, for example $(a,b_0)=(1,0)$. With base coordinate $u$, compactify and resolve
\[
 y^2=x^3+a u^2x+u^3(b_0+u^7),\qquad
 g(u,x,y)=(\zeta^2u,\zeta^2x,\zeta^3y),\quad \zeta=\zeta_7.
\]
Use the projective Weierstrass cubic with $x,y$ in degrees $4,6$ on the base, and zero section $O$. The form $du\wedge dx/y$ has character $\zeta$. The discriminant away from $0,\infty$ is proportional to $4a^3+27(b_0+u^7)^2$ with fourteen simple roots, giving nodal fibres and smooth total space there. Here are the resolution and incidence checks; no classification of possible fibrations is required.

At zero blow up the origin. With $x=uX,y=uY$ one gets $Y^2=u(X^3+aX+b_0+u^7)$. The central exceptional line $R$ is pointwise fixed, of multiplicity two in the fibre. At each of the three roots $d$ of $d^3+ad+b_0=0$ an ordinary double point remains. Blowing them up gives outer components $A_d$; the strict original component $A_O$ is seen in $u=xT,y=xY'$ as $T=0$, where $Y'^2=x(1+aT^2+b_0T^3+x^7T^{10})$. Thus the fibre is $2R+\sum A_i$, four disjoint outer components intersecting $R$ once each. At each double point the exceptional conic in $[X-d:Y:u]$ has fixed directions the first and third coordinate axes, with the first on $R$. The other point has weights $(6,2)$ on $(Y/u,u)$, as does $O$ in a fibre parameter and $u$. These give four isolated fixed points.

At infinity take $s=1/u$, $X=s^4x$, $Y=s^6y$. The equation is $Y^2=X^3+as^6X+b_0s^9+s^2$, with weights $(1,5,5)$ on $(X,Y,s)$. Blow up once. In $U=Y/X,V=s/X$ the equation is
\[
 U^2=X+aX^5V^6+b_0X^7V^9+V^2.
\]
The three components are the strict transform $V=0$ and the two exceptional lines $U=\pm V$ at $X=0$. They meet pairwise transversely at the same point with weights $(4,4)$. The remaining fixed points are $O$ and the points $X/s=0,Y/s=\pm1$ on the exceptional lines; all have weights $(3,5)$. There are no other fixed points. This is precisely the rational-fixed rank-ten row of [Artebani–Sarti–Taki, Table 3 and Thm. 6.3](https://arxiv.org/html/0903.3481#S6.T3), but with a different fibration.

For completeness, the Weierstrass hypersurface has trivial dualizing bundle by adjunction: in the bundle of lines of $\mathcal O\oplus\mathcal O(4)\oplus\mathcal O(6)$ the equation has class $3H+12F$, opposite the ambient canonical class. Every resolution blowup above is at a double point in a smooth threefold and hence crepant by adjunction. The resolved surface is smooth including at the zero section. The two special fibres have Euler numbers $6,4$ by the descriptions above. The fourteen nodal fibres therefore give $e(S)=24$ in total. Noether's formula gives $\chi(\mathcal O_S)=2$ and $h^1=0$, proving that $S$ is K3.

Choose two distinct roots $d_+,d_-$ and take the three invariant sections
\[
 O,\qquad (x,y)=(d_+u,u^5),\qquad (x,y)=(d_-u,-u^5).
\]
At zero the latter two approach the $u$-axes of the corresponding double points, and at infinity $X/s=d_\pm s^2, Y/s=\pm1$. Thus the sections are disjoint, meeting three **different** outer limbs at zero and three different components at infinity, transversely away from the nodes. Label them $M_i$, $1\le i\le3$, and the limbs they meet $A_i,C_i$ respectively. Write $D$ for the fourth outer limb at zero. Put $A=\sum A_i$, $M=\sum M_i$, $C=\sum C_i$, and $F=C=2R+A+D$ the fibre class. The ten curves $D,A_i,M_i,C_i$ have only the following nonzero off-diagonal intersections, all one:
\[
 A_iM_i=M_iC_i=C_iC_j=1\quad(i\ne j\text{ in the last expression}).
\]
Their squares are $-2$. Their Gram determinant is $-196$ (also follows from the symmetric and zero-sum blocks below). Adding $R=(C-A-D)/2$ gives determinant $-49$. Topological Lefschetz gives invariant rank ten: $e(S^g)=10$, trace on $H^2$ is 8, and each nontrivial rational constituent has dimension six and trace $-1$. We use only the indicated explicit sublattice, so saturation is not required.

## 2. The actual union and embedded rigidity

Set $X=S^{[2]}$, $N=\overline{\{\{x,gx\}\}}$, and let $U$ be its reduced union with the ten planes $L_B=B^{[2]}$, for $B=D,A_i,M_i,C_i$. The resolved graph is the blowup $\pi:N\to S$ at the eight isolated points. The ordered-cover proof and charts of [IX.74a §2](../reviews/ix-hilbert-union-audit.md) apply, including the scalar point: for eigenvalues $\lambda,\mu\ne1$ the equations in centre, slope and squared half-difference coordinates are
\[
 h=((1-\lambda)/(1+\lambda))^2 X_c^2,\qquad
 Y_c=\frac{(1+\mu)(1-\lambda)}{(1-\mu)(1+\lambda)}mX_c.
\]
For $\lambda=\mu$ the second coefficient is one, and $X_c,m$ are still independent coordinates on the image. The exceptional line maps by the invertible projectivization of $1-dg$. At $R$ use $m=0, h=((1-\lambda)/(1+\lambda))^2X_c^2$ with transverse character $\lambda$. Each of the ten curves is invariant with nonidentity restriction; one may straighten any *one* such curve equivariantly by averaging a defining equation. Each plane meets the graph in the smooth conic obtained by pairing points on that curve, with the local union ideal $(w,xy)$ in smooth coordinates, exactly as in the cited charts. The planes are mutually disjoint because pairwise intersections of the curves have length at most one. The triple point on $S$ causes no triple point on $U$: the three directions on the exceptional line are distinct. In particular $U$ is lci. On $N$,
\[
 x|_N=\pi^*(1+g^*)x\quad(x\in H^2(S)),\qquad \delta|_N=\pi^*R+\sum e_i .
\]

Here is a residue argument also treating the concurrency. A section of $\mathcal N_{U/X}|_N$, on the free ordered graph, gives a meromorphic vector $v=dg^{-1}v_2-v_1$ on $S$. Write $\omega=\iota_v\sigma_S$. At generic points of the ten curves there are at worst simple logarithmic poles: dividing the displacement of $xy$ by the other parameter allows a simple pole only in the other sheet's tangent direction, hence in the curve's tangent direction on $S$. At a generic point of $R=(z=0)$, with invariant coordinate $y$ along $R$, the two graph-normal coordinates are nonzero constants times $v_y/z$ and $zv_z$. Thus $v_y=O(z)$ and $zv_z$ is regular. These are statements on divisors; meromorphic forms with the stated divisorial pole bounds extend across finitely many points after multiplying by the allowed local equations. In particular **no SNC hypothesis at the triple point** is implicit.

Separate $\omega$ into its invariant average and the remainder. All the preceding generic bounds are $g$-stable. On each section $M_i$ the residue is regular: the intersections with the other curves are ordinary double crossings, the sections miss $R$, and locally at a crossing of axes the generic log conditions force the form to be a regular combination of $dx/x,dy/y$. Hence these residues are constants and vanish for the remainder. The remainder $\omega'$ has poles only on vertical components, bounded by
\[
 R+A+D+C=F_0+F_\infty-R.
\]
Wedge $\omega'$ with the differential of the fibration to get a section of $\mathcal O_S(2F+R+A+D+C)\subset\mathcal O_S(4F)$. This comes from the base by connectedness of fibres and vanishes at the fourteen distinct critical values of the nodal fibres. It is zero. Hence on the general smooth fibre the form annihilates the vertical tangent and is pulled back from a rational base form (the coefficient of $du$ is regular, hence constant, on general complete fibres). The only possible poles downstairs are simple at zero and infinity by the multiplicity-one limbs. The form is therefore a multiple of $du/u$, invariant, so $\omega'=0$.

For the invariant part the possible term $dy/z$ along $R$ has nontrivial character, and the $dz$ coefficient is regular by the stronger $v_y$ bound. There is no pole on $R$. At the triple point a residue on a limb can have pole order at most two: after using local equations of the three branches as the denominator, the other two have simple zeros on that limb. Invariance and tangent character $\zeta^4$ imply that any pole order would be a multiple of seven. All ten residues are now constants. Subtracting their local multiples of $d\log f_i$ for individual branch equations removes all divisorial poles; the remainders are holomorphic by extension on the smooth surface. Their differences on overlaps show that the sum of the residues times the ten first Chern classes vanishes in $H^1(\Omega^1_S)$. The nonzero Gram determinant forces all residues to vanish. Finally $H^0(\Omega^1_S)=0$.

This kills the section on $N$. On each plane the remaining section vanishes along the conic, so by the $(w,xy)$ model lies in $H^0(\mathcal N_{L_B/X})=H^0(\Omega^1_{\mathbf P^2})=0$ since the plane is Lagrangian. The union is reduced. For $I=I_U$ the truncated Koszul resolution gives $\mathcal End(I)=\mathcal O_X$, $\mathcal Ext^1(I,I)=\mathcal N_{U/X}$, hence simplicity and $\operatorname{Ext}^1(I,I)=0$ by local-to-global and $H^1(\mathcal O_X)=0$. These arguments work for $g^j$, $j=1,2,3$, by raising all characters to that power.

## 3. Numerical and extended operators

Write $q(B_Lx,y)=\int_X Lxy$. The graph has $c_2(X)N=48-3(R^2-8)=78$ by [Anella–Höring, §5.B (12)](https://jep.centre-mersenne.org/item/10.5802/jep.175.pdf#page=18). Since $c_2(N)=32$ and $K_N^2=-8$, the normal sequence gives $N^2=38$. A plane has square 3 and $c_2(X)L_B=-3$. For $r_B$ isolated endpoints the conic has excess line of degree $r_B-4$ by the normal sequence along the two sheets. Equivalently use the polarized Fujiki formula with the operators below. Four outer limbs have $r_B=1$, the other six curves $r_B=2$. Thus
\[
 [U]^2=38+30+2(-12-12)=20,\qquad c_2(X)[U]=48.
\]
Gluing subtracts ten conics, so $\chi(\mathcal O_U)=2$. Consequently
\[
 \chi(I,I)=3-4+20=19,\qquad \operatorname{ext}^\bullet(I,I)=(1,0,17,0,1).
\]
The dualizing class restricts to $K_N+\sum\widetilde B$ on $N$ and to $-H$ on each plane, by the local double crossing. Its pushforward pairs against $x\in H^2(S)$ as $2\sum B-\sum B$, and against $\delta$ as $-8+2\cdot10-10=2$ (each conic has $\delta$-degree two). It is $q_X(A+D+M+C-\delta)$ in the notation $B_{q_X}=1$. Thus $\operatorname{ch}_3(I)=q_X(A+D+M+C-\delta)/2$ and $\int v_4(\mathcal O_U)=2-48/24=0$.

Denote the extended representative of $-v(I)$ by $\mathcal A$, with ordinary block $B=B_{[U]}$ as in IX.75 §3. On $V=(H^2(S)^g)^\perp$ this is $2+g^*+(g^*)^{-1}$, cubic multiplicity four, with signatures $(2,2),(0,4),(0,4)$. On the ten-dimensional invariant block plus $\delta$ the graph contributes
\[
 \begin{pmatrix}4I&2R\\-R^*&5\end{pmatrix},
\]
and each plane contributes $(B_i-\delta/2)(B_i-\delta/2)^*$. Here $x^*=q(x,-)$. Split the three arms into their sums and their zero-sum parts. On the latter $B$ acts on the three coordinates $A_i,M_i,C_i$ by
\[
 \begin{pmatrix}2&1&0\\1&2&1\\0&1&1\end{pmatrix}
\]
tensored with the identity of the zero-sum two-space. The characteristic polynomial of the displayed matrix is $p$, and the form there is negative definite (subtract $4I$ from this matrix for its Gram factor). In $(A,D,M,C,\delta)$ the form and operator are
\[
 G_5=\begin{pmatrix}-6&0&3&0&0\\0&-2&0&0&0\\3&0&-6&3&0\\0&0&3&0&0\\0&0&0&0&-2\end{pmatrix},\qquad
 B_5=\begin{pmatrix}2&0&1&0&0\\0&2&0&0&0\\1&0&2&1&1\\0&0&1&4&2\\-3/2&0&0&-3/2&0\end{pmatrix}.
\]
Its characteristic polynomial is $(X-2)(X-3)p(X)$. The rational directions $c=A+M+C-\delta$, $d=D$ have squares $-2,-2$, are orthogonal and have eigenvalues 3,2. In particular $\operatorname{tr} B=40$, $\operatorname{tr}B^2=104$. The point normalization $\Psi([\mathrm{pt}])=\beta^2$ gives the same last block as in IX.75 §3, since the curve vector is $(c+d)/2$:
\[
 \mathcal A|_{(\alpha,c,d,\beta)}=
 \begin{pmatrix}5/4&0&0&1\\1/2&3&0&0\\1/2&0&2&0\\25/16&1&1&5/4\end{pmatrix}.
\]
The characteristic polynomial here is $(X-5/2)p(X)$, with $r=\alpha-c+d+(5/4)\beta$ of eigenvalue $5/2$ and square $-13/2$. Thus $W'=r^\perp=\ker p(\mathcal A)$ has $E$-rank eight. The representative differs from the trace-free one by $17/10$ times the identity.

For the $E$-form $h$ defined by trace duality, the following explicit orthogonal decomposition of the **algebraic** four-space $V^\perp\cap W'$ will be useful. Write $x=b$ (or $2+t_j$ for the power graph). The first line is generated by $\eta=A+M+C$ with moments $q(\eta,B^i\eta)=0,6,24$ for $i=0,1,2$; the second by the projection of $\beta$ off $r$. The zero-sum arm vectors $\sum a_i A_i$ have moments $(-2,-3,-6)\sum a_i^2$. Applying the cubic spectral projector $[B^2+(x-5)B+(x^2-5x+6)I]/p'(x)$ and taking the $\alpha,\beta$ resolvent entry for the second line gives
\[
 \left\langle\frac{6(x-1)}{p'(x)},\frac{-(x-2)(x-3)}{(x-5/2)p'(x)}\right\rangle
 \ \perp\ \frac{(3-x)(2x-1)}{p'(x)}\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.                 \tag{1}
\]
These nonzero coefficients also verify generation. In decreasing $x$ order the algebraic signatures are $(1,3),(0,4),(1,3)$. With the active period in the largest root this gives $(3,5),(0,8),(1,7)$ overall. A power changes the ordering of the algebraic part, not the active place in the original labeling of $V$.

## 4. Placement without a preliminary period move

**An explicit rank-one central placement.** For any of the three sections use
\[
 w=\alpha+M_i+\delta/2-5\beta/4=B_{M_i}B_{\delta/2}\alpha.
\]
Here $B_y$ is the extended line-bundle transformation of IX.75 §5. The formulas above give
\[
 w^2=0,\quad (w,r)=-1,\quad(w,\mathcal Aw)=-1,\quad(\mathcal Aw,\mathcal Aw)=3/2.
\]
Indeed $\mathcal Aw=A_i+2M_i+C_i+(A+D)/2+M+3C/2-\delta/2-\beta/2$. Project $w$ off $r$ to $v=w-2r/13$. Its three moments are $2/13,-8/13,32/13$. Therefore
\[
 h(v,v)=\frac{2(x^2-9x+42)}{13p'(x)}
       =\frac{26}{p'(x)}\left(\frac{9-14x+3x^2}{13}\right)^2,                 \tag{2}
\]
by reduction mod $p$. This is the exact central line. Its trace is $H\perp\langle26\rangle$: interpolation gives $\operatorname{Tr}(26/p'(x))=0$ and the trace determinant is $-26$ modulo squares. Hence $P=\mathbf Q r\perp Ev$ is $2H$, and $P^\perp$ has the K3 signatures.

Use the lift of the spherical twist in $\mathcal O_S$, whose K3 action is reflection $s$ in $\alpha+\beta$ by the twist triangle. **Taelman's $\delta$ is minus the effective half used here.** [Taelman, Thm. 9.4 and Lemma 9.6](https://arxiv.org/html/1906.08081v5#S9.Thmtheorem4) give the extended lift $-B_{\delta/2}\iota(s)B_{-\delta/2}$, interchanging $B_{\delta/2}\alpha$ and $\beta$ and negating the shifted middle. This operator has determinant one, so the symmetric-square action has no sign. First tensor by $-M_i$, then use this lift; call the resulting extended action $Q$. Thus $Qw=\beta$. Directly
\[
 Q\mathcal Aw=\alpha+L-3\beta/4,\qquad L=R-2F-A_i-M-2M_i-C_i+\delta,\quad L^2=0.
\]
For the representative of **minus** the character, these first two coordinates are the rank and first Chern class. Finally tensor by $-L$, an actual integral twist. This gives an actual rank-one complex $G$ with $c_1=0$ and the same Ext groups. For $Q_0=B_{-L}Q$ the space $Q_0P^\perp$ lies in ordinary $H^2$: it is orthogonal to both $\beta$ and $Q_0\mathcal Aw=\alpha-3\beta/4$. On it $B_{-\operatorname{ch}_2(G)}=x+2$: the $\beta,\beta$ coefficient of the representative is $-3/4$, whereas a rank-one complex with $c_1=0$ has $5/4$ in the representative with ordinary block $B_{-\operatorname{ch}_2}$. In particular the class to use is simply $J=-\operatorname{ch}_2(G)-2q_X$, with $q_X=c_2(X)/30$.

The ordinary perpendicular is hyperbolic by cancellation. The active eigenspace in ordinary cohomology has dimension seven (a rational two-space cannot contribute a cubic eigenvalue). Thus the contraction rank is $21-(7-2)=16$, and $17=1+16$ gives the [two-trace criterion](ix-hilbert-traces.md). The local five-dimensional active quadric and the algebraic return by ordinary rational Hodge isometry now work as in [IX.75 §§6–8](ix-hilbert-cubic.md), with no similarity premise. This proves an independent geometric realization of the old central slice, not of $2\Phi_0$.

**All admissible seven-subforms.** Suppose a specified K3 seven-form embeds in $W'$; the complementary coefficient $a$ has signs $(+,-,+)$ in decreasing $x$ order. The algebraic four-space (1) represents $a$: after adjoining $-a$ it is isotropic at every real place and at finite places by dimension five, hence globally; the original form is anisotropic because of the definite place. Here and below use [Schulze-Pillot, Thms. 5.31, 6.1 and 7.32–35](https://arxiv.org/html/2008.12847v2#Ch5.Thmtheorem31) for the finite dimension bound, local-global theorem, classification and reciprocity. We may arrange an integral representation at 7 in the following precise sense. Let $\mathcal L$ be the integral lattice generated by the ten curves, $R,\delta$ and the two axes with the full $B_{\delta/2}$ shift. Its determinant has absolute value $98$ and it contains two integral hyperbolic planes (use $F,F+O$ in addition to the axes). At 7 the shift is integral. The subspace (1) has the displayed generators in $\mathcal L_7$, and their $O_{E,7}$-span is still there: $\mathcal A$ preserves $\mathcal L_7$ by the graph and plane formulas and $O_{E,7}=\mathbf Z_7[x]$. In $p'(x)h$ the first two coefficients in (1) are units, and the binary part is a uniformizer times a unimodular binary, since $x\equiv4$ and $2x-1$ has valuation one. Change $a$ by a square so $p'(x)a$ has valuation 0 or 1. A nonsingular binary over the residue field of odd order represents every nonzero value (split plane or finite-field norm), and these representations lift by the nonvanishing differential. Using the appropriate binary gives an integral local vector. Approximate it by a global vector $v$ of norm $a$ in (1): the smooth affine quadric with a rational point is rational by projection, giving weak approximation (avoid the exceptional tangent section in the local open).

The transfer of $O_{E,7}v$ has determinant valuation $0$ or $1$ over $\mathbf Z_7$, since $v_7(\operatorname{disc}E)=2$ and $v_{E,7}(p')=2$. It is integral by the preceding construction, and its reduction has a nonsingular binary subspace. Hence it represents $13/2$ integrally. Then $r+yv$ for a local representing scalar $y$ is null and pairs to a unit with $r$. The rational four-space $P=\mathbf Qr\perp Ev$ is isotropic over $\mathbf Q$ by ordinary cancellation against the specified primitive K3 space: $P\simeq H\perp\langle h_S^2,-2\rangle$. Witt extension over $E$ permits our new placement of the line. Approximate the local null by a rational null with $q(w,\mathcal Aw)\ne0$ (projection on the smooth projective quadric; this second polynomial is not proportional to $q$ on $P$). Its primitive generator in $\mathcal L$ has unit divisibility at 7 by the open pairing condition; at 2 the sole nonzero discriminant class has nonzero square and cannot come from a divided null. Thus the divisibility is one also in the full algebraic lattice. [Gritsenko–Hulek–Sankaran, Prop. 3.3(i)](https://arxiv.org/html/0810.1614#S3.SS3) gives a word in transvections at the shifted axes carrying the generator to $\beta$. These transvections are line twists and their conjugates by the preceding lift, or use [Taelman, Thm. 10.2](https://arxiv.org/html/1906.08081v5#S10.Thmtheorem2). Their formulas extend to the full lattice. Apply IX.75 §6 and the two-trace argument; rank is nonzero, but not necessarily one for this general choice. This proof needs no initial motion in a ball of dimension two.

## 5. Why varying the gluing cannot repair the dyadic defect

Here the only geometric input is that the class belongs to actual integral topological $K^0$ of a K3 Hilbert square. Work in
\[
 \Lambda=B_{-\delta/2}(\mathbf Z\alpha\oplus H^2(X,\mathbf Z)\oplus\mathbf Z\beta),\quad
 q(\alpha,\beta)=-1.
\]
The plus shift gives the same lattice. It is even, determinant $-2$, and has one-dimensional radical modulo 2.

**Integral pairing lemma.** The self-adjoint operator of an integral $K$-class, in the convention $T_{xy}=xy^*+yx^*$ applied to $\Psi(v)$, has a representative $A$ modulo scalar with
\[
                         q(A\Lambda,\Lambda)\subset\mathbf Z .            \tag{3}
\]
This does **not** assert $A\Lambda\subset\Lambda$.

First an integral relation on $X$ is
\[
                    x^2+\delta x\ \in 2H^4(X,\mathbf Z)_{\rm free}
                    \quad(x\in H^2(X,\mathbf Z)).                         \tag{4}
\]
For $x$ from $S$, apply topological Riemann–Roch on the ordered cover $\eta:Y=\mathrm{Bl}_\Delta(S^2)\to X$ to $\eta_!(L_1-1)$ for a topological line of first class $x$ pulled from the first factor. Its first class is $x$ on $X$, and its second character is $(q(x,x)[S_p]-\delta x)/2$, since $c_1(T_Y)=-\eta^*\delta$, $\eta_*x_1=x$ and $\eta_*[\mathrm{pt}]_1=[S_p]$ (the incidence surface through $p$). For the pushforward and Riemann–Roch formalism see [Taelman §§6.1–6.2](https://arxiv.org/html/1906.08081v5#S6); for the cover, [Anella–Höring §§5.A–B](https://jep.centre-mersenne.org/item/10.5802/jep.175.pdf#page=17). Since $q(x,x)$ is even and $\operatorname{ch}_2-c_1^2/2$ integral, this gives (4), which extends by additivity modulo 2 and the immediate case $x=\delta$.

A line bundle with first class $y$ contributes, modulo scalar, $zz^*$ with $z=B_y(\alpha+5\beta/4)$ by the square root of Todd and the exponential action. Its image under $B_{\delta/2}$ for $y=0$ is $\alpha+\delta/2+\beta$, integral-dual, and $B_y$ preserves $\Lambda$; this proves (3) for all lines. Subtract line classes to reduce to rank and first Chern class zero. Write $L=\operatorname{ch}_2$ integral, $\kappa=\operatorname{ch}_3$, and $s=\int v_4=\chi-\int c_2(X)L/24$, where $\chi$ is the index. After the $B_{\delta/2}$ shift the fourth component still gives $B_L$ (extended by zero, up to scalar), and the remaining data are
\[
 \kappa'=\kappa+\delta L/2,\qquad 2s'=2s+\int\delta\kappa+\tfrac14\int\delta^2 L.
\]
Riemann–Roch for the difference after twisting by $x$ gives $\int(\kappa x+Lx^2/2)\in\mathbf Z$. By (4) $\kappa'$ pairs integrally with $H^2$. Also $2s'$ is integral: modulo integers it is $-\int(c_2(X)/12+\delta^2/4)L=-2\int[S_p]L$ by [Anella–Höring (13)](https://jep.centre-mersenne.org/item/10.5802/jep.175.pdf#page=18). Now $T_{\beta z'}$ for $q_Xz'=\kappa'$ and $2s'\beta\beta^*$ have integral pairing, as does $B_L$. This proves the lemma.

Consequently $2\det(XI-A)$ has integral coefficients by the Gram determinant. A cubic eigenvalue of multiplicity at least two is an algebraic integer: the primitive integral polynomial of that eigenvalue raised to this power divides $2\det(XI-A)$ over $\mathbf Z$ by Gauss's lemma, so its leading coefficient must be one. If the operator is subsequently conjugated by a rational isometry such as a rational exponential, conjugate the lattice too. Arbitrary rescaling of a rational operator does **not** preserve (3).

**Three reductions lemma.** Let $\mu\in O_E$ be an eigenvalue of $A$ whose reduction at 2 does not lie in $\mathbf F_2$. Put $K=E_2$ (unramified cubic), $k=\mathbf F_8$. Its three conjugates $\mu_i$ have distinct residues. Suppose each has geometric multiplicity $d=7$ or $8$. Over $O_K$ intersect each rational eigenspace with the full lattice; these intersections are primitive, so their reductions $U_i\subset\Lambda\otimes k$ have dimension $d$. They are mutually orthogonal and cyclically conjugate. Denote the ambient radical by $Z$, a line. The map $\bigoplus U_i\to\Lambda\otimes k$ by addition has kernel of dimension at most one:

* If the integral pairing $q(A-,-)$ kills $Z$ modulo 2, then $A$ is integral on the lattice at 2. Indeed in the decomposition unimodular $\perp\langle-2\rangle$ the last row of the pairing matrix is divisible by 2. Ordinary distinct eigenvalues then give independence.
* Otherwise two $U_i$ intersect trivially: a common vector would lie in $Z$ by subtracting the two pairing equations, and be killed there by $q(A-,-)$. For a relation $\sum u_i=0$ the weighted sum $\sum\bar\mu_i u_i$ lies in $Z$ by (3). If this weighted sum vanishes as well, subtracting one coefficient times the first relation gives a relation on two spaces, hence all $u_i=0$.

If the kernel dimension is $e\le1$ and each $U_i$ has radical dimension $l$, the span has radical dimension $3l-e$. It is bounded by $25-(3d-e)+1$ using the ambient radical. Thus $3l\le26-3d+2e$. Evenness gives alternating reductions. For $d=7$ this forces $l=1$; for $d=8$ it forces $l=0$. In particular the relevant $E_2$-space contains an even unimodular lattice of rank six in the first case and is even unimodular in the second. Indeed lift a nonsingular submatrix over the residue field. The form on one conjugate eigenspace is exactly the corresponding $h$ by splitting the trace over $K$.

Here are the signs explicitly. For the quadratic lattice with polynomial $q(v,v)/2$ an even unimodular block over $O_K$ splits off hyperbolic planes down to dimension two, and a nonsplit binary is represented by the Gram matrix $A_2=\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$; its reduction as a quadratic polynomial is anisotropic since $X^2+X+1$ has no root in $\mathbf F_8$. See [Schulze-Pillot, Thms. 5.26 and 5.30](https://arxiv.org/html/2008.12847v2#Ch5.Thmtheorem26) for the lifting and uniqueness. For $s=\prod_{i<j}(a_i,a_j)$ the possibilities are

| rank | form | determinant | $s_2$ |
|---|---|---|---|
|6|$3H$|$-1$|$-1$|
|6|$2H\perp A_2$|$3$|$+1$|
|8|$4H$|$1$|$+1$|
|8|$3H\perp A_2$|$-3$|$-1$|

Indeed $A_2\simeq\langle2,3/2\rangle$, and the rational symbols $(-1,-1),(-1,3),(2,3)$ are negative, $(2,-1)$ positive, unchanged in the odd extension. For any rank-seven $T$ with determinant $-a$, $N a\sim2$, the required remaining line in rank six-to-seven or seven-to-eight is determined by determinants. In **all four rows** the sum rule forces $s_2(T)=-1$. To check it, replace $a$ by 2 in symbols with rational arguments: multiplying the three Galois conjugates shows $(a,c)_K=(N a,c)_{\mathbf Q_2}$ for rational $c$. The six-space rows give $-(-1,2)$ and $(3,-2/3)$; the eight-space rows give $(-2,-1/2)$ and $-(-2,3/2)$. All are $-1$.

In contrast $s_2(2\Phi_0)=+1$: the unscaled form has sign $(t,-1)_K=1$ by norm one, and scaling in dimension seven changes the sign by $(2,-1)=1$. The same applies to any totally positive scalar $c\Phi_0$ with $Nc\sim2$. For the identification of the rigid and mirror systems with these forms see [the Hilbert types calculation, §4](ix-hilbert-types.md). The obstruction concerns an isometric subform, not arbitrary rational similarities.

## 6. Classification of the bounded eight-space

Assume an actual simple perfect complex with negative self-Exts zero and $\operatorname{ext}^2\le18$, whose extended operator has a conductor-seven cubic eigenspace of geometric multiplicity eight. Assume it contains a nondegenerate rank-seven $E$-form of K3 signatures. There is only one remaining rational eigenvalue, so the cubic part is semisimple, nondegenerate, and orthogonal to that line.

The Euler identity in these normalizations is
\[
 \chi(G,G)=\tfrac12\big(\operatorname{tr} A^2-(\operatorname{tr} A)^2/25\big).              \tag{5}
\]
Indeed for $v=m+x+L+q_X z+s[\mathrm{pt}]$ the RHS expands as $2ms-2q(x,z)+\int L^2$, Riemann–Roch, by the symmetric tensor map in IX.75 §3. It is invariant under scalar translation and overall sign. Serre duality gives $\chi=2-2\operatorname{ext}^1+\operatorname{ext}^2\le20$.

Write the integral eigenvalue from (3) as $n+a t_1+c t_2$. These give an integral basis since $t_2=t^2-2$, the polynomial of $t$ has discriminant 49 and its translate at 2 is Eisenstein at 7. The sum of squares of the three conjugates about their mean is $\frac{14}3(a^2-ac+c^2)$. By (5), $\chi\ge\frac{56}3(a^2-ac+c^2)$. Hence the binary norm is one, giving, after sign and integral translation, exactly $x=2+t_j$. The remaining eigenvalue $\lambda$ is half-integral by (3). Now
\[
 \chi=20-8\lambda/5+12\lambda^2/25\ge56/3.
\]
Only $19,20$ are possible. The roots $5/6,10/3$ are excluded by half-integrality, leaving $\lambda=5/2,0$ respectively.

Let $\Delta$ denote the determinant of the cubic eight-form. At every odd prime the lattice is unimodular and $A$ integral. Where $p(\lambda)$ is a unit the two blocks split integrally by Bézout. This excludes only 13 for $\lambda=5/2$ since $p(5/2)=-13/8$, and no prime for $\lambda=0$. At 13 the three roots lie in $\mathbf Z_{13}$, with $t_j$ reducing to $7,8,10$; the two roots not colliding with $5/2$ split integrally even there. At an unramified split-off place the $E$-form has unimodular lattice: the action generates $O_E$, and test all $O_E$-multiples in trace duality. At 7 the trace dual is $p'(x)^{-1}O_{E,7}$ with $p'$ of valuation two (also immediate from Lagrange interpolation in the power basis). Multiplying the lattice by a uniformizer therefore gives a unimodular lattice for $h$. Thus valuations of $\Delta$ are even and odd Hasse signs positive except possibly at $\mathfrak q=(13,t_j-7)$ in the $5/2$ case. At 2 the preceding lemma gives determinant $1$ or $-3\sim5$.

The norm of $\Delta$ is now $\pm1$ or $\pm13$ modulo squares, and the dyadic alternatives force $+1$ or $+13$, respectively. These give **globally** $1$ or $\Delta_j$. Indeed $1-4t_j^2$ has norm 13, the indicated unique prime, and dyadic class 5 since $X^2-X+t_j^2$ has irreducible reduction (residue trace one) and defines the unramified quadratic extension. The quotient by the prescribed representative has square ideal and is square at 2. The class number is one by the Minkowski bound $6\sqrt{49}/27<2$ ([Sutherland Thm. 14.20](https://math.mit.edu/classes/18.785/2021fa/LectureNotes14.pdf#page=7)). The unit classes are generated by $-1,t_1,t_2$ by their independent signs and [the unit rank theorem, Prop. 15.11](https://math.mit.edu/classes/18.785/2021fa/LectureNotes15.pdf#page=7). They inject into dyadic squareclasses: $t^7=-14t^2+14t+9\not\equiv1\bmod4$, impossible for a square of a unit since the residue group has order seven. Its three conjugate classes are all nontrivial with product one, hence pairwise distinct. The class of $-1$ is separated by norm. This proves the assertion.

If $\Delta=1$, all positive indices are even. A K3 seven-subform already has even indices and can acquire at most one further positive direction at each place, so no positive direction is added. This leaves only two positives for the eight-space, impossible inside the extended space of index four with a line as complement. Therefore $\lambda=5/2$, $\chi=19$, and $\Delta=\Delta_j$. The real signatures are forced by the proposed K3 subform and the signs of $\Delta_j$. The local invariant at 2 is $-1$; the possible odd exception at $\mathfrak q$ is positive by reciprocity, since the real Hasse signs multiply to $-1$ (the K3 seven-form has real signs $+,-,-$ and the extra line is positive at two places). Equivalently compare with $\Phi_0\perp\langle-\Delta_j\rangle$: this has the required signatures and determinant, positive signs at all odd places since $-1$ is square at 13, and negative sign at 2. Local classification and the local-global theorem prove the claimed isometry. In particular this applies to (1)–(2).

## 7. Scope of the no-go and additional multiset bounds

For any order-seven non-symplectic $g$, each power graph contributes $2+t_j$ on the active line after the field identification. A plane of a rational curve contributes zero there; more generally a Lagrangian surface gives zero by restriction of the symplectic form. Algebraic line terms and Todd normalizations can only add rational scalars there. Thus for an integral class with graph coefficients $a_1,a_2,a_3$ and only these other contributions, the residue test applies unless **all three coefficients have the same parity**: the classes of $t_1,t_2$ span $\mathbf F_8/\mathbf F_2$ and $t_1+t_2+t_3=-1$. The rational translation in the integral representative is integral by the repeated-root argument. This addresses all reduced unions from the three graphs of a fixed $g$, since taking all three makes the operator rational on the period. The calculation is unaffected by different derived gluing, by rank-one ideal versus a cone with the same ordinary non-scalar part, or by finite and curve corrections: (3) was for the entire integral class, not a presumed character of the reduced support.

For a rank-four invariant surface, if the whole six-dimensional $E$-module $V$ is retained, there is also an obstruction **even for doubled eigenvalues** at multiplicity seven. The skew-adjoint cyclotomic operator with square $-7$ splits $V$ into three scaled copies of $\langle1,7\rangle$, so $\det V\sim7$. At 2 it is $3H$ and at odd primes other than 7 it is unimodular by the prime-power invariant discriminant and trace duality. Its real Hasse signs multiply to $+1$, hence $s_7(V)=-1$. These facts also follow by taking $J=g+g^2+g^4-g^3-g^5-g^6$ on the nontrivial summand; compare the rank-six computation in [Hilbert types §2](ix-hilbert-types.md). To get $2\Phi_0$ the remaining line would have class $-14$, but $s_7(V\perp\langle-14\rangle)=-(7,2)_7=-1$ whereas $s_7(2\Phi_0)=+1$.

For a simple gluable seven-space attempt with $\operatorname{ext}^2\le19$ and eigenvalue in $\mathbf Z+2O_E$ generating $E$, the binary norm in §6 is at least four. If the remaining four eigenvalues were all real then (5) would give $\chi\ge 196/3>21$, impossible. In fact the sum of the squares of their imaginary parts must be at least $392/3-42=266/3$ by centering at the full real mean. Self-adjointness on an indefinite four-space alone does **not** rule this out.

There is a further bound for **dimension-two sheaves**, including arbitrary positive multiplicities on the graphs and curve planes of the same $g$, arbitrary gluing and lower-dimensional corrections. It does not require the graph to be reduced. Write $n$ for the isolated point count, $k$ the number of fixed rational curves, and $m$ the cyclotomic multiplicity on $H^2(S)$ (over $\mathbf Q(\zeta_7)$). By [AST Table 3](https://arxiv.org/html/0903.3481#S6.T3), $(n,k,m)$ is $(3,0,3),(8,1,2),(13,2,1)$, with type counts $n_1=2+2k,n_2=1+2k,n_3=k$ for weights $(2,6),(3,5),(4,4)$. Each graph has square $24+n+6k$ by the normal sequence of §3. Distinct power graphs pair to this number minus $7m$, since their difference acts only on the nontrivial cyclotomic part and $\operatorname{Tr}_E(t_i-t_j)^2=14$. With total graph multiplicity $a=\sum a_j$, their square contribution is at least $(24+n+6k-14m/3)a^2$, using $\sum_{i<j}a_i a_j\le a^2/3$.

Only invariant, non-pointwise-fixed rational curves can have negative plane/graph intersections: otherwise intersection is proper or empty. A nontrivial invariant rational curve has opposite endpoint characters. There are three possibilities: one point on a fixed curve paired with weight 6, or the pair $2,5$, or the pair $3,4$. The graph/plane intersections are respectively $-3,-2,-2$. Group the planes by the endpoint with weight $6,2,3$ respectively. Distinct curves in a group have local intersection at least $5,3,4$ respectively: in equivariant coordinates the second curve is a graph over the common tangent and its first nonzero exponent times the tangent weight equals the other weight mod seven. The two plane classes pair to $I(I-1)/2$ for K3 intersection $I$ by the rank-one operator formula. Thus within a group their pairings are at least three, across groups nonnegative. A group of total plane multiplicity $u$ and graph intersection $-j$ costs at least $3u^2-2jau\ge-j^2a^2/3$. There are at most $n_1,n_1,n_2$ groups of the three kinds, and the last kind is absent if $k=0$. The resulting lower bound for the surface square divided by $a^2$ is
\[
 24+n+6k-14m/3-3n_1-4(n_1+\mathbf1_{k>0}n_2)/3,
\]
namely $13/3,22/3,35/3$ in the three cases. For the first case and $a=2$ with equal parities necessarily only one power occurs, so restore the subtracted $14m/3$. In every nonrational equal-parity case the square is $>21$ (for $a=3$ equal parity would give all three once). For a dimension-two sheaf this square is the entire self-Euler characteristic, so it cannot meet the stated simple Ext bound.

The last growth bound is **not** a bound on arbitrary positive-rank complexes or on all ideals of nonreduced surfaces, where the Euler term changes. The remaining nonprimitive seven-space route would have to escape the specific obstructions above. No assertion of nonalgebraicity, nor algebraicity of non-isometric similarities, is made.
