# IX.88 · A conductor-nine orbit ideal and an integral primitive cubic action

## 1. Statement and dependencies

Put $E=\mathbf Q(\zeta_9+\zeta_9^{-1})$, $b=2+\zeta_9+\zeta_9^{-1}$, $p=X^3-6X^2+9X-1$. Use cup and Beauville signs (two positive period directions). The real embeddings are in decreasing order of $b$. Use $\zeta_9=\exp(2\pi i/9)$ for the first placement.

**Theorem.** There is a three-dimensional period family of complex projective K3 surfaces with a primitive ample class of square two and, very generally, Picard rank seven and Hodge endomorphism field of the transcendental lattice exactly $E$. At such periods an **integral** Chow correspondence on the square acts by $b$. In fact the ordinary integral Hodge conjecture holds on all their powers through the fourth. We give a cycle formula. The moduli space used to construct it is not fine. The construction also gives a rank-one perfect object on a projective fourfold of $\mathrm{K3}^{[2]}$ type with a flat integral second Chern class realizing $b+2$ on its moving part. This is not the Picard-one theorem of [IX.75](ix-hilbert-cubic.md), nor is the field nonnormal. The rational subform question is treated separately.

Inputs: [IX.74](ix-hilbert-residues.md) for Hilbert charts and log forms; [IX.75 §§2–4](ix-hilbert-cubic.md) and [IX.75t](ix-hilbert-traces.md) for the extended action and analytic criterion; [IX.79 §2](ix-section-placement.md) for the integral lift convention; K3 periods, the projectivity criterion and K3-type Hodge groups as in [IX.76](ix-hilbert-subforms.md). We check the new hypotheses explicitly. The final moduli and cycle steps use [Mattei–Meinsma](https://arxiv.org/html/2404.16652v2#S3), [Markman](https://arxiv.org/html/1101.4606v2#S3) and the two-leg calculation of [IX.80a](../reviews/ix-isotropic-return-audit.md). We need no integral version of a rational Hodge-isometry theorem.

## 2. The surface and its rigid union

Take the minimal elliptic K3 model
\[
       S_0:\quad y^2=x^3+x+t^9+c,\qquad g(x,y,t)=(x,y,\zeta_9 t),
\]
where $4+27c^2\ne0$. This is case D2 in [Artebani–Comparin–Valdés, Table 1 and Example 3.5](https://arxiv.org/html/1904.02045v1#S3). Use the actual discriminant: $4+27(t^9+c)^2$ gives **eighteen** simple finite nodal fibres, not nine zeros of $t^9+c$. At $u=1/t=0$ the minimal coefficients are $u^8$ and $u^3+c u^{12}$, giving $I_0^*$ by the Kodaira table. The fundamental line is $\mathcal O(2)$, giving trivial canonical class and irregularity zero. Write $F$ for a fibre, $O$ for the section, $D$ for the identity outer component, $R$ for the central component and $D_1,D_2,D_3$ for the other outer curves. Thus $F=D+D_1+D_2+D_3+2R$.

The fixed elliptic curve is $F_0$. At infinity the residual cubic of the $I_0^*$ resolution in the coordinate $u^4x/u$ has equation $X^3+1=0$; the action multiplies this coordinate by $\zeta_9^{-3}$. Thus it cyclically permutes the three nonidentity components and acts on $R$ with order three. It preserves $D$ and acts nontrivially since at $O\cap D$ the base and fibre weights in $u$ and a parameter $-u^4x/(u^6 y)$ are $-1$ and $2$ modulo nine. On $R$ one fixed point is $R\cap D$. The only isolated fixed points are this point, $D\cap O$ and the other fixed point of $R$. The symplectic multiplier is $\zeta_9$ by $dt\wedge dx/y$. The invariant lattice of $g^3$ has rank ten and determinant of absolute value $3^4$, with elementary discriminant group, by the fixed-locus classification in the cited table (type D). One can see the fixed locus directly: $F_0$, $R$ and the other endpoints on the four outer components. Topological Lefschetz for $g$ gives trace one on second cohomology. Hence the $g$-representation has rational constituents
\[
       1^4\oplus\Phi_3^3\oplus\Phi_9^2 .                                \tag{1}
\]
The invariant lattice $N$ has basis $(F,O,D,R)$: the Gram matrix has diagonal $(0,-2,-2,-2)$ and consecutive entries one, with all others zero. It is $U\perp A_2(-1)$ in positive-root notation and has square-free absolute determinant three. Write $K$ for the **integral** intersection with the $\Phi_3$ summand, $V$ for the rational $\Phi_9$ summand. The first two constituents are algebraic. $K$ is negative definite and rootless, since it is perpendicular to an invariant ample class and one of the signs of a root is effective by K3 Riemann–Roch.

In $X=S_0^{[2]}$ take the closure $Y$ of the pairs $\{x,gx\}$ and adjoin the three planes $C^{[2]}$ for $C=O,D,R$, forming $U_0$. Each component curve $C$ carries a nonidentity action with no involutory generic orbit. This includes $R$, where the order is **three**, not nine. The local chart argument of IX.74 §1 uses just the absence of eigenvalue $-1$, the equivalence $g^2x=x\iff gx=x$, and the nontrivial non-involutory actions on the curves. Thus $Y$ is the blowup of $S_0$ at the three isolated fixed points, the three attaching curves are conics, and the union is a reduced lci with two smooth branches along each conic. Different planes are disjoint because any two of the curves meet in at most one reduced point. Their incidences at the isolated fixed points have distinct tangent directions.

For $I=I_{U_0}$ the normal sections inject by IX.74 §2 into
\[
           H^0(\Omega^1_{S_0}(\log(O+D+R))(F_0)).
\]
There is only one horizontal residue, on $O$, so it vanishes by the residue theorem on the general elliptic fibre. The other residues are constant since $D,R$ avoid $F_0$. Their boundary is the image of the corresponding linear combination of $c_1(D),c_1(R)$ in $H^1(\Omega^1(F_0))$. On invariants the kernel of the untwisted-to-twisted map is spanned by $c_1(F)$, as in IX.74 §3: the conormal generator $dt/t$ is invariant, the quotient on $F_0$ has character $\zeta_9^{-1}$, and the boundary is the first Chern class of the fibre. Independence in $N$ kills both residues. Finally $j$ is nonconstant, so the restriction of the cotangent sequence on a general fibre is nonsplit; the remaining form is pulled from the base and its restriction by $O$ is a one-form with at most one simple pole on $\mathbf P^1$, hence zero. As $H^1(\mathcal O_X)=0$ this proves $\operatorname{Ext}^1(I,I)=0$.

## 3. The extended operator

Let $2\delta$ be the effective exceptional divisor. Use $q(B_Z x,y)=\int_X Zxy$, and let $B=B_{[U_0]}$. On $K$ and $V$ the operator acts by $1$ and $2+g^*+(g^*)^{-1}$ respectively. On $N\oplus\mathbf Q\delta$ it is
\[
       \begin{pmatrix}4I&2F\\-F^*&3/2\end{pmatrix}
          +\sum_{C=O,D,R}(C-\delta/2)(C-\delta/2)^*,               \tag{2}
\]
where stars are pairings with $q$ and $\delta^2=-2$. Indeed the graph pulls incidence back by $1+g^*$, and $\delta$ to $F_0$ plus the three exceptional curves. The planes give the indicated line functionals. The graph has square 27, each plane has square 3, and graph–plane intersections are $-3,-2,-2$ by polarized Fujiki or the conic normal sequence. Thus
\[
     [U_0]^2=22,\quad \operatorname{tr}B=40,\quad c_2(X)[U_0]=48,
     \quad \chi(\mathcal O_{U_0})=2.
\]
The last equality subtracts the three conics. The dualizing class on the graph is its canonical class plus the transformed attaching curves, and on each plane is a negative line. Against incidence this gives $O+D+R$, and against $\delta$ it gives $-3+6-3=0$. Equivalently $\operatorname{ch}_3(I)=q_X(O+D+R)/2$ in the conventions of IX.75. Riemann–Roch and duality give
\[
                \chi(I,I)=3-4+22=21,\qquad
                \operatorname{ext}^\bullet(I,I)=(1,0,19,0,1).
\]

Take the extended operator $A=T_{\Psi(-v(I))}+17I/10$ as in IX.75 §3, with null axes paired by $-1$. Its ordinary block is $B$ and
\[
 A\beta=\alpha+5\beta/4,\qquad
 A\alpha=5\alpha/4+(O+D+R)/2+25\beta/16;
\]
the remaining entries are fixed by self-adjointness. On the seven-block of these axes and (2) direct multiplication gives
\[
 r=\alpha-O+D-R-3\beta/4,\quad r^2=-17/2,\quad Ar=r/2,
 \quad p(A)=-rr^*/4,\quad \det(X-A)=(X-1/2)p(X)^2.               \tag{3}
\]
In particular on the full space $W'=\ker p(A)$ has dimension 18 over $\mathbf Q$, six over $E$. The discarded space is $K_{\mathbf Q}\perp\mathbf Q r$. The multiplicity of the active eigenvalue is six. The extended cap map has rank $25-6=19$ by the commutator argument of IX.75 §4. This matches the actual second Ext, not merely a numerical Euler target.

## 4. A rank-one placement without a preliminary period change

Set
\[
   w=\alpha-2F+\delta/2-\beta/4,\qquad z=Aw,\quad t_2=A^2w.
\]
In the order $\alpha,F,O,D,R,\delta,\beta$ the last two columns are
\[
 z=(1,-7,-1,1,1,1,9/4),\qquad
 t_2=(7/2,-26,-13/2,7/2,9/2,9/2,63/8).
\]
Thus $w^2=0$, $(w,r)=3$, $(w,z)=-1$, $z^2=3/2$, $p(A)w=-3r/4$. For the $W'$ projection of $w$ the squared length of its real projection to eigenvalue $x$ is
\[
                \frac{18x^2-116x+240}{17p'(x)} .                       \tag{4}
\]
Indeed project off $r$ and use $(A^2+(x-6)A+x^2-6x+9)/p'(x)$ there. The numerator is positive on the real line. The signs are $+,-,+$. Thus $P=\langle w,z,t_2,r\rangle$ is nondegenerate, stable, of signature $(2,2)$. Its perpendicular after also removing $K_{\mathbf Q}$ is an $E$-five-space $W''$ of real signatures $(2,3),(0,5),(0,5)$: it has only two positive directions and contains the period pair. For $g^j$ with $j=2,4$ the same construction labels the active root differently.

Here is an actual equivalence, not an isometry posited to lift. Write $B_a$ for the extended exponential, $\alpha_+=B_{\delta/2}\alpha$. Then $w=B_{-2F}\alpha_+$. Tensor by $2F$ and exchange $\alpha_+,\beta$ by the negative reflection of IX.79 §2 (the lift of the K3 spherical twist, conjugated by the exceptional line for the upper shift, [Beckmann, Prop. 7.2](https://arxiv.org/html/2103.13382#S7)). Call the result $Q$. It sends $w$ to $\beta$. Its image of $z$ has $\alpha$ coefficient one and ordinary part
\[
                 D_0=5F+O-D-R.
\]
Indeed after removing $\delta/2$ the ordinary part of $B_{2F}z$ is $-5F-O+D+R+\delta/2$; exchange negates that part and restores $\delta/2$. Tensor finally by $-D_0$. The resulting $Q_0$ sends $z$ to $\alpha-3\beta/4$ by its square. Choose a shift if needed to absorb the global sign on the symmetric tensor. The transformed actual perfect object $G$ has rank one and first class zero. We have $W=Q_0W''$ ordinary, and $Q_0 K=K$ as a subspace.

The ordinary complementary lattice contains $K$ and the two vectors
\[
 u=-13F-4O+4D+2R+\delta,
 \qquad t=-20F-6O+3D+5R+3\delta,
 \qquad \operatorname{Gram}(u,t)=\begin{pmatrix}14&50\\50&76\end{pmatrix}.  \tag{5}
\]
Indeed project $r+3z$ and $t_2+3z/2$ from $w^\perp$ by sending $(k,y,l)$ to $y-k(-2F+\delta/2)$, up to common sign as in IX.79 §3. They give $u,t+u/2$. This proves the claimed rational perpendicular by dimension.

## 5. Motion on the fourfold

In the local deformation of $X$ take period lines on the open positive quadric of the active five-space in $W$. This has complex dimension three. The positive class in (5) remains of type $(1,1)$ so the members are projective, without claiming that this particular class is ample. The conjugated operator $Q_0 A Q_0^{-1}$ preserves each such period line, its conjugate and their perpendicular. Thus the whole adjusted character and its Todd correction are Hodge. The cap rank is 19 on the central object by §3 and conjugation. Apply the actual unadjusted semiregularity statement of IX.75 §4 and [IX.73 §1](ix-higher-trace.md) to $G$ (no fractional line is needed). We get actual objects on sufficiently nearby fibres $Y'$. In particular $J=c_2(G_{Y'})$ is an **integral algebraic cycle**. The same scalar computation as [IX.79 (5)](ix-section-placement.md) gives
\[
                         B_J|_W=b+2 .                                     \tag{6}
\]
Indeed in the $\beta$ column of the operator for the negative Mukai character the final coefficient is $-3/4$. Subtracting the resulting scalar shift and then adding $c_2(Y')/24$ adds $3/4+5/4$. This is a statement about the second Chern class, not a claim of an integral Mukai vector in every degree.

For very general periods the transcendental space is precisely $W$: no nonzero rational vector in an $E$-space projects to zero in the active real factor, and the open quadric spans that factor. The Hodge field is exactly $E$. For instance a rational endomorphism preserving every line on the active quadric would be scalar there, because its finitely many complex eigenspaces cannot cover that irreducible spanning quadric unless one contains it. In an $E$-basis this forces a single scalar in $E$ and no other matrix components by conjugation (one can extend to the normal closure to separate embeddings). Exclude the proper Hodge loci of the countably many other maps. This generic argument is necessary: rank fifteen alone would allow other endomorphism degrees.

## 6. An untwisted K3 partner, with a non-fine moduli space

Take a very general $Y'$ as in §5. Its Picard lattice is
\[
              M=\mathbf Zu+\mathbf Zt\ \perp\ K .                       \tag{7}
\]
Indeed for a putative integral vector $a u+b't+k$, $k\in K_{\mathbf Q}$, pairing with $O,F,D,R$ and reading the $\delta$ coefficient gives integral values
\[
       -a-5b',\quad -4a-6b',\quad -10a-7b',\quad -7b',\quad a+3b'.
\]
Thus $2b'$ and $7b'$ are integral, so $a,b'$ are integral; then so is $k$ by definition of $K$. Moreover no element of $M$ represents the nonzero discriminant class of $H^2(Y',\mathbf Z)$ upon division by two. Indeed even pairings with $R,O$ force both coefficients even, so its $\delta$ coefficient cannot be odd, whereas the K3 summand is unimodular.

Put $y=5D_1-3D_2-2D_3\in K$, $e=t+y$. We have $y^2=-76$, $e^2=0$. Pairing with $u,t$ gives $50,76$. The lattice $K$ is unimodular at two: $H^2(S_0)^{g^3}$ and $N$ have odd discriminant, and the latter splits orthogonally over $\mathbf Z_2$. If $y$ were in $2K$ its half would have odd square $-19$, impossible. Thus $e$ has divisibility **one in $M$**. Completing by a pairing-one vector made null by subtracting half its square times $e$ exhibits an integral $U\subset M$.

The negative six-lattice $M_0=(e^\perp\cap M)/\mathbf Ze$ has no roots. For $a u+b't+v$ perpendicular to $e$, write $v=(b'+50a/76)y+v_0$ with $v_0\perp y$. Its square is
\[
              -359a^2/19+v_0^2.
\]
A root would have $a=0$; subtracting $b'e$ would leave a root in $K$. This proof of ampleness below does not depend on a uniqueness assumption about the definite lattice.

Glue $H^2(Y',\mathbf Z)$ to $\langle2\rangle=\mathbf Zh$ by the order-two isotropic graph, using $(\delta+h)/2$ in the original marking. This is the even unimodular Mukai lattice of signature $(4,20)$. Make $h$ algebraic. By (7) and the nonexistence of the half-discriminant representative, its entire integral algebraic part is $M\perp\mathbf Zh$. Split off the just constructed $U$ as the two outside Mukai slots. Its perpendicular is a K3 lattice; realize the period by a K3 surface $S$ by surjectivity, with
\[
                    \operatorname{NS}(S)=\langle2\rangle\perp M_0.
\]
The square-two class can be taken ample by choice of chamber because the perpendicular is rootless. Every member of $|h|$ is integral: every nonzero effective divisor has positive **even** $h$-degree, whereas the whole class has degree two. The net is basepoint-free and gives a smooth double plane by the argument in [IX.80a §1](../reviews/ix-isotropic-return-audit.md) (the only needed input there for the net is integrality of the members and ampleness). The K3 partner here is untwisted; that does not mean there is a universal sheaf on the coarse moduli space below.

Take $v=(0,h,0)$ and $M_S=M_h(v)$ of ordinary stable sheaves. All pure sheaves of this class have rank one on their integral supports and every proper nonzero subsheaf has nonzero zero-dimensional quotient, so there are no strictly semistable sheaves. The vector is primitive, effective of square two. By [Mattei–Meinsma, Thms. 3.1 and 3.8, Def. 3.6](https://arxiv.org/html/2404.16652v2#S3), $M_S$ is a projective fourfold of $\mathrm{K3}^{[2]}$ type and its integral $H^2$ is Hodge-isometric to $v^\perp$ by the normalized quasi-universal transform. The obstruction to a fine space has order two by [their Thm. 1.2](https://arxiv.org/html/2404.16652v2#S1), since $h$ has algebraic divisibility two.

The construction identifies $H^2(Y',\mathbf Z)$ integrally with $v^\perp$. Choose the sign of the resulting map to $H^2(M_S)$ for positive orientation. It is a parallel-transport operator by [Markman, Lemma 9.2](https://arxiv.org/html/1101.4606v2#S9) since the discriminant has order two. The marked pairs are inseparable by the marked Torelli theorem, and [Markman, Thms. 2.2, 3.2](https://arxiv.org/html/1101.4606v2#S3) give an integral effective correspondence extending the map by parallel transport, in particular multiplicatively. The cycle is algebraic on this projective product. Transport $J$ by it to $J_M\in\mathrm{CH}^2(M_S)$. We need this correspondence, not multiplicativity of an arbitrary birational graph. With $\tau:T(S)\to T(M_S)$ the Mukai isometry, (6) becomes
\[
                \int_{M_S} J_M\tau(x)\tau(y)=((b+2)x,y)_S.               \tag{8}
\]
Transport of the field is understood through the chosen markings; the common sign cancels.

## 7. An integral cycle, not a divided character

Write $J_M=\sum n_i[Z_i]$ in cycles, $K_J=\sum n_i[\mathcal O_{Z_i}]\in K_0(M_S)$. Let $\mathcal U$ be the actual universal sheaf over the stable scalar gerbe on $M_S$, with the other factor the ordinary $S$. On $S\times M_S\times S$ form
\[
 R=(p_{13})_!\left((\mathcal U_{1M}^{\vee}\otimes^{\mathbf L}\mathcal U_{2M})_{\rm desc}
                                  \otimes p_M^* K_J\right)\in K_0(S^2).
\]
The two weights on the **same** gerbe cancel before pushforward. This is an ordinary integral class; no twisting on either copy of $S$ remains. Our answer is
\[
        \boxed{\ Z_b=-c_2(R)-2\Delta_S\in\mathrm{CH}^2(S\times S),
                           \qquad (Z_b)_*|_{T(S)}=b.\ }                   \tag{9}
\]

For the check, choose an opposite-weight vector bundle $D'$ of rank $a$ on the moduli gerbe making $\mathcal U\otimes D'$ a descended quasi-universal sheaf (for instance use the dual of a sufficiently positive pushforward). Set $u'=\operatorname{ch}((\mathcal U\otimes D')_{\rm desc})/a$ and $d'=\operatorname{ch}(\operatorname{End}(D')_{\rm desc})/a^2$. By tensor compatibility and ordinary GRR,
\[
 \operatorname{ch}(R)=(p_{13})_*\big((u'_{1M})^\vee u'_{2M}\,p_M^*(\operatorname{ch}(K_J)\operatorname{td}(M_S)/d')\big).
\]
The last factor starts with $J_M$ in codimension two. To pair the output with transcendental degree two on both K3 factors, each leg must have codimension at least two, as lower classes are scalars or divisors. Total codimension six upstairs leaves precisely the two second characters and $J_M$, with positive sign on the dual. These second characters act by $\tau$ on $T$, because the Todd corrections to the normalized Mukai map contribute nothing there. Thus the mixed pairing of $\operatorname{ch}_2(R)$ is (8). The square of $c_1(R)$ pairs trivially since every divisor on $S^2$ splits. This proves (9). All rational denominators have been used in verifying the action, **not** in the Chow formula. In IX.80a there was also a twist on the K3, which is why that argument did not already give this conclusion.

## 8. Integral powers through four

We give a slightly more general integral lemma. Let a projective K3 have Hodge endomorphism field $E$ totally real on $T$, $r=\dim_E T\ge3$, and suppose an integral basis of $\mathcal O_E$ acts by integral cycles. Then ordinary integral HC holds on $S^k$ for $k<r$. Indeed every Hodge endomorphism integral on $T_{\mathbf Z}$ is an algebraic integer, and by assumption $T_{\mathbf Z}$ is an $\mathcal O_E$-lattice. Put $L=H^2(S,\mathbf Z)$ and $A=\operatorname{NS}(S)$. In each used middle slot take either a basis divisor or an endpoint of a pair labelled by an integral basis element of $\mathcal O_E$. Use the $(2,2)$ **Künneth bidegree** of its correspondence, i.e. degree two on each surface, obtained integrally by subtracting the point and unit terms. Its fixed $A_{\mathbf Q}\otimes A_{\mathbf Q}$ part need not vanish. The tensor diagrams obtained in this way are algebraic. By Zarhin and the orthogonal first fundamental theorem, as in [IX.76 §4](ix-hilbert-subforms.md), they span rational Hodge tensors below $r$ slots. In particular no determinant is being silently discarded at the first orientation degree.

Here is a saturation argument that does not invert either discriminant. Over $\mathbf Z_p$ the quotient $L/A$ identifies by evaluation with $T_{\mathbf Z}^*$ because $T_{\mathbf Z}$ is primitive and $L$ unimodular. It is free of rank $r$ over $\mathcal O_E\otimes\mathbf Z_p$: use torsion-free modules over the local DVR factors and trace duality with the inverse different, locally principal. On that quotient both a correspondence and its transpose act by the prescribed element, since the adjoint is the identity on the totally real field. This uses the quotient dual to $T$, not a decomposition of $L$ as the direct sum of $T$ and $A$.

Reduce modulo an arbitrary prime and evaluate the diagrams as polynomials in independent input vectors of $L$ using the perfect pairing. The basic functions are the singleton linear forms and the labelled bilinear forms on distinct slots. Their differentials are simultaneously independent at some point: choose lifts of the first $k$ coordinate vectors of the free module just described, reduced modulo $p$. In the gradient at slot $i$ the edge functions involving $i$ give, modulo $A$, all integral basis multiples of the other chosen vectors, independent even at ramified primes. The singleton gradients then give the independent divisor basis. Apply this in each slot to a relation. The resulting Jacobian has full row rank, so the functions are algebraically independent (extend to the algebraic closure and use the smooth projection criterion). Thus distinct diagram monomials are independent modulo every prime. Their integral span is saturated. The integral Künneth decomposition is torsion free, and the remaining cohomology uses only the algebraic unit and point. This proves the lemma in every degree. In fact the same diagram saturation works through $r$ slots, and through $r+1$ by taking $r$ coordinate vectors and their sum; it does not imply rational spanning in those degrees.

Here $\mathcal O_E=\mathbf Z[b]$: cyclotomic integers are generated by $\zeta_9$, and over $\mathbf Z[\zeta_9+\zeta_9^{-1}]$ every element has the form $a+c\zeta_9$ by the quadratic relation, fixed by conjugation only when $c=0$. Apply the lemma to the diagonal, (9), and its composition square, with $r=5$. This proves the theorem.

**Limitations.** The genericity in the final square and power statements excludes larger Hodge fields and Picard jumps. The determinant tensors at five slots are not constructed. The integral statement uses the actual plane (5), not an unspecified rational isometry of K3 transcendental spaces. The threefold period locus is not a model over a number field. No extension to a nonnormal field follows by changing a generator of $E$.
