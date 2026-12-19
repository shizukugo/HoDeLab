# VII.7 — independent referee report

**Verdict: pass.** The rank-twelve calculation, the prescribed Hilbert polynomial, and recovery of all of $B$ by **one and the same component for a fixed sufficiently large integer $m$** are valid. This means *at least one*, not uniqueness or a distinguished component given before the proof. The resolution can be chosen arbitrarily before constructing a witness. The manuscript's argument for escape from the ordinary matrix closure uses $B^{3,1}\ne0$. Under that hypothesis the escaping curves are in the very family witnessing fullness. Below I also give an elementary, unconditional escape criterion and construction, even for $B=0$; that separate construction is not asserted to witness fullness.

## 1. Single witness: VII.2 is stronger than necessary

Choose finitely many connected surfaces $S_i$ and correspondences $\Gamma_i$ spanning $B$ after projection. This is legitimate by finite dimensionality, not a means to find them. Put $Z=\prod S_i$ and take a smooth connected complete-intersection surface $j:T\hookrightarrow Z$ by general very ample cuts (identity for one surface). Write $g_i:T\to S_i$. For

$$\Psi=\sum_i (g_i\times 1_X)^*\Gamma_i,$$

we have ${}^t\Psi_*x=j^*\sum_i\operatorname{pr}_i^*{}^t\Gamma_{i*}x$. The $H^2(S_i)$ summands in $H^2(Z)$ are independent by Künneth and $j^*$ is injective there by weak Lefschetz. Thus on $P$ the kernel is exactly $B^\perp$ by adjunction, since $p$ is self-adjoint. The primitive intersection form restricts nondegenerately to the Hodge substructure $B$ by polarization, so the transpose is injective on $B$. This bypasses all sign normalization and rational sums of squares in VII.2. The zero case uses $\mathbf P^2$ and zero.

Subtracting $[T]\times i_{t_0}^*\Psi$ is legitimate with refined Chow restriction. This exterior product has zero middle forward action and zero transpose on $H^4$ by degrees. All cohomological restrictions are now zero since the inclusions of slices are homotopic. There is no requirement that the Chow restrictions be constant. Retaining the pure Chow character in the next step is important: using structure sheaves of representative cycles without controlling their fourth characters would not automatically preserve $Q_m$.

## 2. Stabilization and the exact polynomial

Let $F=c_1(L)$, and take $[A]-[C]$ with pure character $N\Psi$. Equalize and pad to common rank $r\ge6$. In a generated rank-$r$ bundle the bad locus for $r-6$ sections at a marked point costs $r-(r-6)+1=7>\dim W$; for $r=6$ strip nothing. Both quotients are locally free and the same number of trivial summands cancels. For the rank-six $C'^\vee(a)$, failure of twelve sections to span costs $(12-5)(6-5)=7$ again. Dualizing and twisting gives a subbundle, not merely a sheaf injection. In integral $K_0$,

$$[D]=12[L^a]+([A]-[C])[L^b].$$

All of $A,C,b,a,D$ are fixed before $m$ varies. Consequently $E_m=D(m-a)$ has character $12e^{mF}+N\Psi e^{(b+m-a)F}$, $c_3(E_m)=220m^3F^3+2N\Psi$, and on every $X_t$ its full Betti character is $12e^{mh}$. This is enough; the bundle need not split. The fixed-bundle hypotheses of VII.3 apply at every sufficiently large $m$, and $c_3(E_m|_{X_t})\cdot h=220m^3\int h^4>0$. The family is flat and its transpose on $P$ is $2N{}^t\Psi_*$. The bound depends on the chosen witnesses, so taking a finite maximum proves existence for fixed $X,H$, not effectivity.

On $X_t\times\mathbf P^9$ the regular rank-twelve zero locus is a curve and is the kernel-line graph scheme-theoretically. The splitting principle (or the Adams-operation formula for exterior powers) gives $\operatorname{ch}(\bigwedge^j E_m^\vee|_{X_t})=\binom{12}j e^{-jmh}$. By Riemann–Roch and Künneth the $j$th term contributes $(-1)^j\binom{12}j\chi_X(t-jm)\chi_{\mathbf P^9}(-j)$. The last factor vanishes for $1\le j\le9$, then equals $-1,-10,-55$. The signed coefficients are indeed $-66,120,-55$.

An independent check, also a shorter formula, with $V=\int_Xh^4$ and $K=\int_X c_1(\omega_X)h^3$:

$$Q_m(t)=220Vm^3t-1815Vm^4-110Km^3.$$

The moments of weights $(1,-66,120,-55)$ at $(0,10,11,12)$ through order four are $(0,0,0,-1320,-43560)$. In $\chi_X(t)$ only $Vt^4/24-Kt^3/12$ survives. Alternatively the curve has degree $220Vm^3$ and adjunction gives canonical degree $220Km^3+(12\cdot220+2\cdot495)Vm^4$: the projective hyperplane degree is $\int_X c_4(E_m|_{X_t})=495Vm^4$. This checks the constant and its sign. Ordinary matrices give the same polynomial, regular incidence and connected general smooth curve. For these single-fiber assertions even $m\ge1$ suffices by first-jet generation of a very ample line bundle and Kodaira vanishing for negative twists by duality.

## 3. Why one component and every resolution work

The Hilbert map of the flat embedded family on integral $T$ has irreducible closed image, contained in a reduced irreducible component $M$ meeting the smooth connected locus. The morphism factors through it because $T$ is reduced. In fact **every component containing this image works**, even when the whole witness lies in an intersection of components or in a singular stratum.

For any such $M$ and any projective smooth resolution $R\to M$, the fiber product with $T$ is proper surjective over $T$. A closed point over $\mathbf C(T)$ has finite residue-field degree; closing and resolving it gives $u:T'\to T$ proper generically finite dominant and $v:T'\to R$. No dominance over $R$ is needed. The two pullbacks of the universal flat family coincide. On smooth products one can use $\operatorname{ch}_3(\mathcal O_{\mathcal C})$: base flatness rules out higher Tor under arbitrary base change, and the leading character is the codimension-three cycle. This works even if other Hilbert fibers have embedded points. Künneth then gives $u^*\phi_T=v^*\phi_R$, and $u_*u^*=\deg(u)$ gives $\ker\phi_R\subseteq\ker\phi_T$ on $P$. Weak Lefschetz through the final threefold-to-surface step preserves the kernel; padding by a product does too. The upper inclusion of the projected forward image in $B$ holds for every cut by definition. Its annihilator on $P$ is the transpose kernel by Poincaré duality on the cut. Thus the witness gives equality, not merely a spanning union over different components.

**Simpler intrinsic component criterion.** For any $m,M$, define $B(M)$ as the span of projected images of families over all smooth projective surfaces mapping to $M$. The argument just given applies separately to every such map. Hence the image of *any one* cut of *any* resolution equals $B(M)$, and the kernel on $P$ is $B(M)^\perp$. Indeed every such surface's forward image is contained in that of the cut by the kernel inclusion, and the cut itself is one such surface. This removes any dependence on choices and tests fullness by $\ker(\phi_R|_P)=B^\perp$.

For the actual witness, $T\to M$ is even finite birational onto its image: any parameters giving the same curve lie over a given point of that curve under the finite $Y\to X$, so the fibers are finite. Generic degree greater than one would give two parameters through a dense subset of $Y$ with identical curves, contradicting generic injectivity of $Y\to X$. In particular at least one witness component is at least two-dimensional, though padding is harmless for the general list.

## 4. Forms and the non-Tate obstruction

The bidegree $(-1,-1)$ gives $B^{3,1}\hookrightarrow H^{2,0}(R)$ before cutting. A resolution of a unirational subvariety is unirational, hence has no holomorphic two-forms. The closure of the good ordinary matrix locus is irreducible and unirational: evaluation on the open of expected smooth rank drop is a flat embedded family (the pivot equations are relatively transverse), so it is a rational image of the matrix space. If that closure contained the generic witness, it would contain its whole image. Apply the same fiber-product lifting argument to a resolution of the closure, not necessarily of a component. This contradicts the injection when $B^{3,1}\ne0$. Equivalently any closed irreducible subset containing the witness must have at least $h^{3,1}(B)$ two-forms on a resolution. Smoothness is open, so smooth witness members escape. The proof does not assert that the ordinary closure itself is a component or that every component is non-unirational.

For the exchange example, conditional only on the surface-image inclusion of VII.4, the numerical bound checks independently: the trace of polynomial parity on Fermat Jacobian degree six is the coefficient of $z^6$ in $(1-z^{10})^3/(1-z^2)^3$, namely $10$. The total dimension is $\binom{11}5-6\cdot6=426$. The determinant reverses parity on residues, giving invariant dimension $(426-10)/2=208$. The exchange has three positive and three negative eigenvalues, and the smooth locus in the invariant linear system is connected. No extension to nonsplit invariant equations of the *algebraic correspondence* is implied.

## 5. Stronger independent escape criterion, without $B^{3,1}\ne0$

The phrase “for each such $m$” could be read unconditionally. The supplied proof is conditional, but the following gives the unconditional existence of smooth integral curves outside the ordinary closure for **every $m\ge1$**. It does not put these particular curves in a component witnessing $B$.

**Test.** For an ordinary smooth curve $C$, the kernel-line Koszul complex twisted by $H^m$ gives $h^0(C,H^m)=h^0(X,H^m)$. The negative columns $j=1,\ldots,9$ are acyclic on $\mathbf P^9$, and for $10\le j\le12$ the negative twist $H^{(1-j)m}$ has cohomology only in degree four by dual Kodaira; total degrees are at least one. Upper semicontinuity on the universal family therefore forces

$$h^0(C,H^m)\ \ge\ h^0(X,H^m)$$

throughout the ordinary closure. We construct a smooth example with exactly one section less.

**An explicit space curve.** On the smooth Fermat quintic surface $S\subset\mathbf P^3$, write $A$ for the hyperplane class, $L:\ x_0+x_1=x_2+x_3=0$, and $F=A-L$. The pencil of planes through $L$ residual to $L$ is basepoint free, since the two linear equations generate the invertible ideal of $L$ on $S$. For four distinct $\beta_i^5=-1$ take lines $E_i:\ x_0=\beta_i x_2,\ x_1=\beta_i x_3$. They are pairwise skew, meet $L$ once, and occur in distinct pencil fibers, in planes $x_0+x_1=\beta_i(x_2+x_3)$. Write $R_i$ for the residual plane cubic in the fiber $E_i+R_i\in|F|$. No $E_i$ is repeated: the Fermat tangent plane varies along that line, whereas a repeated component would make that plane tangent all along it. The $R_i$ are disjoint and $\mathcal O_{R_i}(A+R_i)$ is trivial: $F$ restricts trivially, and $E_i$ cuts a line section on the plane cubic.

For any subset $I$, $A+\sum_{i\in I}R_i$ is basepoint free. Off the cubics use sections of $A$ times their equations; on them lift the constant sections of the trivial restrictions using $H^1(S,A)=0$ from the hypersurface sequence. Set

$$D=51F+6A-4E_1-4E_2-3E_3-3E_4=37F+2A+3(A+R_1+R_2+R_3+R_4)+(A+R_1+R_2).$$

Both $D$ and $D-A$ are very ample. Here $K_S=A$, $F^2=0$, $A\cdot F=4$, $F\cdot E_i=0$, $E_i^2=-3$. Hence $A\cdot D=220$ and $D^2=2310$. A general $C_0\in|D|$ is smooth connected of genus $1266$ by adjunction. It is linearly normal in $\mathbf P^3$: $H^1(S,A-D)$ is dual to $H^1(S,D)=0$ by Kodaira since $D-A$ is ample, and $H^0(S,A-D)=0$. Thus as a curve in a hyperplane of $\mathbf P^4$ it has exactly four sections of $\mathcal O(1)$, all induced by linear forms.

**Transfer to $X$.** Five general independent sections of $H^m$ are basepoint free by dimension and define a finite surjection $f:X\to\mathbf P^4$ (ampleness excludes positive-dimensional fibers), of degree $Vm^4$. It is flat by miracle flatness. Move $C_0$ by a general projective transformation; $C=f^{-1}(C_0)$ is smooth by generic smoothness applied to the incidence, since $\mathrm{PGL}_5\times X\to\mathbf P^4$, $(g,x)\mapsto g f(x)$, is smooth. Its degree is $220Vm^3$ and the normal bundle is pulled back from $C_0$, whose normal degree is $2\cdot1266-2+5\cdot220=3630$. Adjunction gives exactly $Q_m$ above.

For connectedness and the section test use the graph $C\subset X\times C_0$, the regular zero locus of $H^m\boxtimes Q|_{C_0}$ with $Q$ the rank-four tautological quotient on $\mathbf P^4$. Its negative Koszul terms are $H^{-jm}\boxtimes\bigwedge^j Q^\vee|_{C_0}$. Untwisted, dual Kodaira leaves only a possible total degree zero term for $j=4$, which vanishes since $\det Q^\vee=\mathcal O(-1)$. Thus $H^0(\mathcal O_C)=\mathbf C$, giving integrality. Twisting by $H^m$, the same vanishing applies for $j\ge2$. For $j=1$ the maps in cohomological degrees zero and one into column zero are induced by

$$0\longrightarrow Q^\vee|_{C_0}\longrightarrow (\mathbf C^5)^*\otimes\mathcal O_{C_0}\longrightarrow\mathcal O_{C_0}(1)\longrightarrow0$$

and the five independent sections on $X$. In degree zero the image is the one-dimensional space of the hyperplane equation. In degree one the map is injective because all sections of $\mathcal O_{C_0}(1)$ lift and $H^1(X,\mathcal O_X)=0$ (from $b_2=1$: a nonzero holomorphic one-form would yield a nonzero degree-two class of square zero). There are no remaining incoming terms or other total degree zero terms. Thus $h^0(C,H^m)=h^0(X,H^m)-1$, as required. This proves strict escape by a Hilbert-function test alone, independently of any Hodge or Chow-group premise.
