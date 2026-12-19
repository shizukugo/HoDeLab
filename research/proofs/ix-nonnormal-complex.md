# IX.83d · Nonnormal cubic kernels: a return obstruction, and actual bundles with the full primitive block

Numerical targets and actual central objects are distinguished from movement. The isolated attachments in this construction prevent the required transport.
All surfaces here are complex projective K3 surfaces. Use the positive-period cup and Beauville signs. Unless specified, spaces are over $\mathbb Q$ and Chern subscripts are complex codimension. Two different residual expressions occur: the **trace** on a K3 product and the **centered square trace** on a Hilbert square.

## Results and scope

1. **The suggested two-constituent ordered gluing cannot have negative residual trace.** Allow an arbitrary Fourier–Mukai equivalence kernel as one constituent, and an arbitrary perfect object supported on the ordered graph of a generically degree-two rational map as the other, with independent exterior Fourier–Mukai equivalences and shifts before gluing. Even the *numerical* tensor, if it has the nonnormal cubic on a K3 seven-space, has residual spectrum consisting of two eigenvalues strictly above the middle conjugate and one in $[0,1]$. Its self-Euler number is at least **46**, too large for the unrestricted complex trace test on a simple gluable object. The proof uses the graph's **kernel**, not an assumption that a return preserves the nef cone or that the crossing schemes are transverse.
2. **With extra geometric constituents one can actually achieve the full numerical targets.** On a single smooth double plane $S$ of Picard number 16 from `research/proofs/ix-nonnormal-hilbert.md`, with $W=h^\perp\subset H^2(S)$, $h^2=2$, there exist simple rank-one ideals of **pure two-dimensional subschemes**, and also simple locally free sheaves obtained by genuine equivalences, with the following properties. Here $b^3-7b+2=0$ generates the nonnormal field of discriminant 316, acting on the full $(2,19)$ space $W$.
   * On $S\times S$, the squared adjoint on $W$ is $N^2(3+b)$, with $N$ a positive integer. The two graph constituents are the diagonal and a single degree-two graph, both thickened. There is also an unscaled version using the diagonal, graph and transpose, giving $(1+b)^2$. In either version $e=7$, $\chi(F,F)=42$, and the ternary residual trace is respectively $42-63N^2$ or $-77$.
   * On $S^{[2]}$, a self-adjoint representative of the extended character, up to sign and scalar, acts by $2b$ on the **ordinary** $W$. It has $e=7$, $\chi(F,F)=20$, and the centered residual square expression is **$-352$**. There must be a nonreal pair. Doubling cannot just be discarded for the particular integral operator and ordinary placement used here.
   * In each case the entire character is Hodge along the corresponding five-dimensional local period graph or quadric. No arbitrary point summands, signed virtual correction or choice of a splitting of a numerical character is used to get the Euler numbers. The extra surfaces can meet the graph surfaces in finite schemes only; the high Euler contributions come from line quotients in a second conormal power.
3. **These are not unobstructed objects.** Their first self-Ext can be arbitrarily large. In fact there is a stronger geometric obstruction: not even one nonzero tangent to the indicated five-dimensional germ lifts with the object. This holds also for the locally free realizations. Section 7 proves a general isolated-attachment obstruction that explains the failure. Thus these constructions separate *actual sheaf, full cubic block, negative residual and correct Euler number* from *deformability*; they do not prove algebraicity at a rank-21 transcendental period.

## 1. Why a graph and an arbitrary equivalence are not enough

On a K3 use $V=\mathbb Q\oplus H^2\oplus\mathbb Q$, $Q((r,x,s),(r',x',s'))=xx'-rs'-sr'$, with the outside axes of Mukai type $(1,1)$. Raise the first index of $v=\operatorname{ch}\sqrt{\operatorname{td}}$ to obtain $M:V_X\to V_Y$. Its convention differs from the integral transform by the fixed isometry $(-1,1,-1)$ on the input. In particular a kernel of equivalence gives an integral Hodge isometry. By product RR, $\chi(F,F)=\operatorname{tr}L$ for $L=M^\dagger M$. The cap rank at nonzero period multiplier with squared modulus $\mu$ is $46-e$, $e=\dim\ker(L-\mu)$; see [IX.68 §1](ix-semireg-seed.md) and [IX.73 §2](ix-higher-trace.md). Thus a simple gluable object can pass the unrestricted complex linear-plus-quadratic trace test only if $\chi+2\operatorname{ext}^1\le49-e$. Indeed the Serre form on the evaluation image has rank $46-e$, and zero common cone forces its orthogonal to have dimension at most one and be nondegenerate if nonzero.

Consider $M=U+K$ with $U$ a full integral Mukai Hodge isometry; $K$ is the graph term after independent integral Hodge isometries. This includes arbitrary extension triangles and any choice of the crossing morphism. One can also conjugate the resulting tensor externally by rational Hodge isometries. Take the underlying graph from a K3 $X_0$ to a K3 $Y_0$. The argument equally covers a transpose (interchange the factors, transporting the positive-multiplier subspace by $M$). In fact it suffices that before the isometries the graph constituent have $\operatorname{ch}_0=\operatorname{ch}_1=0$, $\operatorname{ch}_2=r[\Gamma]$ for an integer $r$; this includes lower-dimensional modifications and arbitrary generic rank on any thickening. If $r=0$ the period squared multiplier is 1. Otherwise absorb a sign and take $r\ge1$.

The ordinary graph map $G=f_*$ is a multiplier-two Hodge similarity on $T(X_0)$ onto $T(Y_0)$. Its ordinary kernel contains the eight negative anti-invariant directions of the deck involution. Indeed the deck involution is regular by minimality, symplectic by pullback of a target two-form, and the target is the resolved quotient. Its cohomological transfer gives $G^\dagger G=1+\iota^*$; see [van Geemen–Sarti §§1.3–1.8](https://arxiv.org/pdf/math/0602015#page=3) or `research/proofs/ix-nikulin-trace.md` §3. In the point flag the graph tensor sends the point to a nonzero multiple of the point and acts by $rG$ on the middle quotient. Thus each of the eight kernel directions lifts uniquely in that flag to an actual kernel vector by adding a point coordinate, whatever the sixth character. This gives a negative definite **algebraic eight-space** $D\subset\ker K$, still such after the independent isometries. On it
\[
              Q((L-I)x,y)=0\qquad(x,y\in D).                         \tag{1}
\]

On the transcendental part $U^{-1}K/r=\lambda$ is an integral Hodge similarity of multiplier two (the exterior equivalences identify the integral transcendental lattices). Evaluation on the period embeds its Hodge endomorphism field in $\mathbb C$: simplicity follows by polarization and the absence of rational $(1,1)$ classes, and a map killing the period has rational $(1,1)$ image. One has $\lambda^\dagger=2/\lambda$. Write
\[
        \theta=\lambda+2/\lambda,\qquad \mu=1+2r^2+r\theta .
\]
Assume $\mu$ generates a totally real nonnormal cubic. All conjugates of $\lambda$ have modulus $\sqrt2$: for example apply the Hodge metric to the similarity on $T$, whose sign is reversed on its negative $(1,1)$ part. Hence $|\theta_i|<\sqrt8$, strictly by cubic irrationality. The quadratic equation for $\lambda$ is imaginary at every embedding, so $t=\dim T$ is a multiple of six. All three $\mu_i$ are positive and integral as algebraic numbers.

Suppose there is a nondegenerate rational 21-space $W$ of signature $(2,19)$ containing the period with $L$ acting by this field element. Then $T\subset W$ (the rational perpendicular is algebraic), and $W_{\rm alg}=W\cap T^\perp$ is negative definite with each real eigenspace of dimension $7-t/3\le5$. Set $C=W^\perp$ of signature $(2,1)$. The image $MW$ is nondegenerate of the same signature by positivity at all embeddings, and $MC\subset(MW)^\perp$.

For $r\ge2$ all $\mu_i>1$, impossible by (1): $D$ meets $W_{\rm alg}$ in dimension at least five. For $r=1$ at most one $\mu_i$ is below one, and $s=\operatorname{Tr}\mu\ge6$. Here is a short exact arithmetic check. If two roots are below one then $s<2+3+\sqrt8<8$. For a positive integral cubic with $s\le7$, write $P=X^3-sX^2+aX-n$; by AM–GM, $1\le a\le s^2/3$, $1\le n\le s^3/27$, $s\ge3$. Among irreducible positive nonsquare discriminants the least trace is 6, and the only row with $P(1)<0$ is $(7,6,1)$. But $P(3+\sqrt8)=-(3+\sqrt8)<0$ in this row, impossible. Two roots below one imply $P(1)<0$ since $s\ge6$. Reproducible integer check:

```js
let least=8, negative=[];
for(let s=3;s<=7;s++) for(let a=1;3*a<=s*s;a++) for(let n=1;27*n<=s**3;n++) {
  let d=s*s*a*a-4*a**3-4*s**3*n-27*n*n+18*s*a*n;
  if(d<=0 || Number.isInteger(Math.sqrt(d))) continue;
  let p=x=>x**3-s*x*x+a*x-n;
  if(Array.from({length:s},(_,i)=>i+1).some(x=>p(x)===0)) continue;
  least=Math.min(least,s); if(p(1)<0) negative.push([s,a,n]);
}
console.log(least,negative); // 6, [[7,6,1]]
```

All roots are positive in this check since $P(-x)<0$ for $x\ge0$. Thus the rational-root test has the displayed range. The all-above-one case is again impossible by (1), so label $\mu_1<1<\mu_2<\mu_3$. Write $V_i\subset W_{\rm alg,\mathbb R}$ for the three eigenspaces. Projection $D_{\mathbb R}\to V_1\oplus C_{\mathbb R}$ is injective by strict negativity of $Q((L-I)-,-)$ on $V_2\oplus V_3$. Necessarily $t=6$ and the projection is an isomorphism. In particular for each nonzero $c\in C_{\mathbb R}$ there is $v\in V_2\oplus V_3$ with $c+v\in D$. Then
\[
 Q((L-I)c,c)=-Q((L-I)v,v)\ge(\mu_2-1)(-Q(v,v))>(\mu_2-1)Q(c,c).
\]
The last inequality uses **negative definiteness of $D$**. Thus $Q(L-\mu_2 I)$ on $C$ is positive definite and $Q(L-I)$ there is positive semidefinite. By diagonalizing $Q$ with respect to the former, $L_C$ has two positive-direction eigenvalues $>\mu_2$ and one negative-direction eigenvalue $\le1$. The latter is nonnegative, since otherwise $Q(M- ,M-)$ on $C$ would be positive definite in a target of positive index two. This proves the asserted spectrum, in particular $e=7$, and
\[
                \chi=7s+\operatorname{tr}L_C>42+2\mu_2>44.
\]
It is even: the two self-pairings are 24 and $32r^2$ by the flag and the graph transfer (the outside graded pieces contribute $4r^2$), and the cross term is twice an integral Euler pairing. Equivalently the graph square is 32. Hence $\chi\ge46$. No positivity of the whole algebraic Mukai space was used.

## 2. The common projective input and a surface thickening

Use the following precise input of `research/proofs/ix-nonnormal-hilbert.md` §§1–4. There is a smooth degree-two double plane $S$, $\rho=16$, with primitive ample $h$, $W=h^\perp$, and an integral self-adjoint operator $B$ killing $h$, acting on $W$ by $b$ with $b^3-7b+2=0$, of signatures $(2,5),(0,7),(0,7)$ over $E=\mathbb Q(b)$. There is a dominant rational degree-two self-map $f$ with $(f_*+f^*)|_T=b$. We may ensure the positive sign: if necessary compose with the covering involution of the smooth double plane, which is $-1$ on $T$ since the invariant rational second cohomology is pulled back from the plane. The deck involution $\iota$ of **$f$** is instead symplectic. The field has discriminant 316; $t_0=2/(1-b)$ satisfies $(t_0-1)^2=3+b$. All that follows uses the integral extension at this **one** Picard-16 centre, not a putative cycle at a Picard-one period.

Here is a device for making the corrections geometric. Let $Q$ be a smooth surface in a smooth fourfold, with ideal $I$ and normal bundle $N_Q$. For a surjection
\[
                 \operatorname{Sym}^2 N_Q^\vee\longrightarrow A
\]
to a line bundle, take the kernel $J$ of $I^2\to I^2/I^3\to A$, viewing $A$ as pushed forward. This is an ideal, and $Q_A=V(J)$ fits into
\[
             0\longrightarrow A\longrightarrow\mathcal O_{Q_A}
                 \longrightarrow\mathcal O_{V(I^2)}\longrightarrow0.      \tag{2}
\]
It is Cohen–Macaulay of pure dimension two and multiplicity four, by the filtration with factors $\mathcal O_Q,N_Q^\vee,A$ and the depth lemma. Such a surjection exists whenever $\operatorname{Sym}^2N_Q\otimes A$ is globally generated: its rank is three, so a general section has no zero on a surface by the incidence dimension count. We take sufficiently high powers of an ample line, or on $C\times D$ exterior products of sufficiently high powers on both curves. For the latter use Serre generation after a common twist and globally generated remaining factors. Variation of $A$ changes the sixth character by the pushforward of the variation of $c_1(A)$ by GRR, and changes $\chi(\mathcal O_{Q_A})$ by the variation of $\chi(A)$.

All unions below are *scheme-theoretic unions*, i.e. intersections of ideal sheaves. Powers of a smooth codimension-two ideal are pure Cohen–Macaulay, by the same symmetric-power filtration. Unions of pure surfaces remain pure, since their structure sheaves embed in the sums of the component structure sheaves. We make each added surface meet the previous ones only at finitely many points, on smooth parts of the reduced supports, transversely there, away from triple points. This phrase does not impose such an assumption on the initial graph surfaces among themselves. At an added intersection the local component schemes are Cohen–Macaulay (on the initial graphs take their smooth single-sheet opens). Their intersection length equals the cycle intersection number. Indeed the diagonal equations on their product form a system of parameters at the isolated intersections, hence a regular sequence. In particular lengths are independent of the choices in (2). Alternatively one may compute by the diagonal Koszul resolution. Thus sixth characters add unchanged and structure-sheaf Euler numbers add with subtraction of the finite intersection lengths. The initial union contributes a single fixed Euler number even if its internal meetings are not proper.

## 3. Ordered product: a negative ternary trace on a simple sheaf

Let $G=f_*$. On $H^2(S)=T\perp(W\cap\mathrm{NS}_{\mathbb Q})\perp\mathbb Qh$ prescribe the rational operator
\[
        P=(I+G)|_T\ \perp\ (t_0-1)|_{W\cap\mathrm{NS}_{\mathbb Q}}\ \perp\ 0.
\]
In the second slot the field acts via $B$. Since $G^\dagger G=2$ on $T$, $P^\dagger P|_W=3+B$. Choose $k$ so $N=k(k+1)/2$ clears the denominators of $P$ (take $k$ twice a common denominator). The integral tensor $N(P-I-G)$ belongs to $\mathrm{NS}\otimes\mathrm{NS}$: it is there rationally by the block decomposition, and the Picard subgroup is primitive in the unimodular K3 lattice. Start with the union of $V(I_\Delta^k)$ and $V(I_\Gamma^k)$, where $\Gamma$ is the closed graph. It is smooth as a graph surface before thickening: the blowup of the eight fixed points embeds by the blowdown and quotient, since each exceptional maps isomorphically to a branch curve and the differential kernels are transverse; see [van Geemen–Sarti](https://arxiv.org/pdf/math/0602015#page=3). Both powers have multiplicity $N$ by the symmetric-power filtration. The mixed ordinary cycle thus acts by $N(I+G)$.

We give the correction details since imposing just the ordinary fourth block would not suffice. Write $H=m h$ for a very ample multiple, enlarging it as necessary. Choose integral representatives $d_i$ for a basis of $\mathrm{NS}/\mathbb Zh$. Reserve thickenings (2) of products with curve classes
\[
        (H\pm d_i,H),\quad(H,H\pm d_i),\qquad (H,H)\text{ twice}.       \tag{3}
\]
Choose different general smooth members each time. Their mixed tensors have coefficient four. Subtract these tensors from the required correction. Every remaining integral Picard tensor is a sum of tensors of very ample classes **up to a multiple of $h\otimes h$**. Indeed for arbitrary $u,v$ take $a,b'$ large and use
\[
 (ah+u)\otimes(b'h+v)+(ah-u)\otimes b'h+ah\otimes(b'h-v)
                 =u\otimes v+3ab' h\otimes h .                         \tag{4}
\]
Use $-u$ for a negative summand. Add the corresponding ordinary products. We can add arbitrarily many further general products in classes $(H,H)$. Their meetings have the required properties by independent very ample Bertini cuts on the two factors; on a fixed bad curve the two point conditions have total codimension two in the parameter space. The mixed ordinary block on $W$ is now $NP$, without coupling to $h$ in either direction.

For a surface union $Z$ the two degree-six endpoints $(p_i)_*\operatorname{ch}_3(\mathcal O_Z)$ are integral divisor classes by GRR: these are $c_1(Rp_{i*}\mathcal O_Z)$ since $c_1$ of the ambient tangent and lower characters of the surface vanish. On a product $C\times D$ take $A=\mathcal O_C(a p)\boxtimes\mathcal O_D(d q)$ for closed points. Increasing $d$ by one changes the first endpoint by $[C]$ and increasing $a$ by one changes the second by $[D]$. In (3) the independent plus and minus choices therefore put both endpoints in $\mathbb Q h$, with all exponents sufficiently large: start with large exponents and increase the required side of each pair. The $(H,H)$ products and their thickenings have both endpoints along $h$ by the normal filtration and GRR. Thus one may keep adding or varying them. This proves the full Mukai placement: for $F=I_Z$ the two point axes couple to no vector of $W$, and $M|_W=-NP|_W$, $L|_W=N^2(3+B)$.

It remains to choose the Euler number. For any such ideal on the product, RR gives
\[
        \chi(I_Z,I_Z)=4+[Z]^2-2\chi(\mathcal O_Z).                     \tag{5}
\]
Indeed the self-pairing of a surface sheaf is the intersection of its leading characters. The square $[Z]^2$ is even: the diagonal and graph have squares 24 and 32, a product has square $C^2D^2$, and the cross terms are doubled. The desired $\chi(\mathcal O_Z)$ is $([Z]^2-38)/2$. With the two final line contributions in (3) left out of the computation of $\chi(\mathcal O_Z)$, the gap to this target tends to $+\infty$ as we add general $(H,H)$ products: their mutual intersection $H^2 H^2>0$ contributes quadratically with opposite signs to target and current Euler number. On the two reserved products take $d+1-g(D)$ to be consecutive sufficiently large positive integers $u,u+1$. Varying $a$ gives line contributions $(a+1-g(C))u$ and $(a'+1-g(C'))(u+1)$. Every sufficiently large integer occurs with both first factors sufficiently large, by choosing the second in a fixed interval of $u$ consecutive admissible integers modulo $u$. This attains (5) equal to **42**.

The complementary trace is $42-7N^2\operatorname{Tr}_E(3+b)=42-63N^2<0$. A further copy of the cubic would exhaust the three remaining dimensions with positive trace, so $e=7$. The same recipe works with **unthickened** $\Delta,\Gamma,{}^t\Gamma$ as the initial union: now prescribe $I+B$ on $W$ with the integral correction $B-G-G^\dagger$. The three surfaces are distinct by their projection degrees. The squared multiplier is $(1+b)^2$, of trace $3+14=17$ and degree three, so the residual trace is $42-119=-77$. The corrections, not a formal choice of a negative ternary operator, produce these numbers.

## 4. Hilbert square: a full block already in the ordinary slots

Use $X=S^{[2]}$, $2\delta$ the effective exceptional divisor, and $H^2(X)=H^2(S)\perp\mathbb Q\delta$, $q(\delta)=-2$. For a surface class $Z$ let $q(B_Z x,y)=\int_X [Z]xy$. We specify the ordinary K3 block and the projection of $B_Z\delta$ to that block. Use the maps $f_1=f$, $f_2=\iota\circ f$. Their actions $G_j=(f_j)_*$ agree on $T$, and the maps are distinct by dominance. Let $Y_j$ be the closures of $x\mapsto\{x,f_j(x)\}$. These are distinct since the inverse image on the ordered open is the graph and its transpose, which have different first projection degrees. Begin with the reduced union of the two $Y_j$.

The needed surface formulas are

|surface|ordinary block|ordinary column of $B_Z\delta$|
|---|---|---|
|$Y_j$|$3I+G_j+G_j^\dagger$|$2C_j$ for an integral divisor $C_j$|
|$Q_D=D^{[2]}$ for a smooth curve|$DD^*$|$D$|
|$R(D,E')$, unordered pairs on distinct transverse smooth curves|$DE'^*+E'D^*$|$0$|

Here $D^*=(D,-)$. To check the first row, lift the ordered graph on a resolution to the blowup of the diagonal. Its map to $Y_j$ is birational because generic double ordering would give $f_j^2=1$. Incidence pulls back to the sum of the two projections, of degrees one and two, giving the ordinary formula. The pullback of $\delta$ is the pullback of the blowup exceptional divisor. On that divisor the two maps to $S$ agree, so its pushforwards against the two summands agree and are integral; their common divisor class is $C_j$. This does not require a proper graph–transpose intersection. For the second row use $D^2\to\operatorname{Sym}^2D$ of degree two: $\delta$ pulls back to the diagonal and incidence to the sum. For the last row blow up $D\times E'$ at the transverse meeting points. The lifted map is generically one-to-one and the exceptional curves contract to points under both projections. These computations use [Taelman §§7–8](https://arxiv.org/html/1906.08081v5#S7) for the ordered cover.

Every added $Q_D$ through a given length-two scheme imposes two linear conditions on its very ample system. For $R(D,E')$ there is one condition per system in each ordering off the exceptional divisor; on it both curves must pass through the specified point. Consequently general such corrections avoid every fixed bad curve and meet previous surfaces only in finitely many smooth, transverse, reduced-support points off the exceptional divisor. More explicitly the ordered incidences on the open of distinct points are smooth projective-bundle incidences over the smooth part of the preceding surface, so generic smoothness gives transversality there. Both orderings for a new $R$ would require four conditions, hence are avoided in those meetings. Each $R$ itself is generically smooth, which is all that is needed: include its singular set among the avoided loci on subsequent choices. The initial $Y_j$ are generically smooth and not contained in the exceptional divisor. Intersections on either of their bad loci or on their mutual intersection are therefore avoided. This proves the geometric conditions of §2, including absence of new triple points.

**Correcting the fourth character.** Add two distinct $Q_D$ with $D$ in a sufficiently ample class $a h-C_1-C_2$. This puts the ordinary $\delta$ column in $\mathbb Zh$. Reserve multiplicity-four thickenings (2) of $Q_D$ for $D$ in each of the classes $H\pm d_i$ as in §3, and eight further such thickenings in class $H$, using distinct general curves. Their total column is also along $h$. The desired ordinary block, up to $hh^*$, is
\[
                              6I+2B.                                 \tag{6}
\]
Before the $Q$ corrections its difference from the current block is $2B-\sum_j(G_j+G_j^\dagger)$. This is integral in $\mathrm{NS}^{\otimes2}$ by primitivity, symmetric, and evaluates evenly on the diagonal of the dual Picard group: integral functionals on the primitive Picard subgroup extend to the unimodular K3 lattice. The two equal-class copies and all fourfold copies preserve this parity. Hence the remaining difference is a sum of symmetrizations $u\otimes v+v\otimes u$, by expanding in an integral basis. Symmetrize (4) and add the corresponding $R$ surfaces. We now have (6) on $W$ with no coupling to $h,\delta$. Further ordinary $Q_D$ with $D\in|H|$ do not change this assertion.

**Correcting the sixth character.** For any current union $Z$, let $c$ be the ordinary K3 vector representing $x\mapsto\int_X\operatorname{ch}_3(\mathcal O_Z)x$. Then
\[
                      c-\tfrac12 (B_Z\delta)_{S}\in\mathrm{NS}(S).      \tag{7}
\]
Indeed let $a:\widetilde{S^2}\to S$ be the first projection after the blowup, $q_0:\widetilde{S^2}\to X$ the finite flat double cover. Apply GRR to $Ra_*q_0^*\mathcal O_Z$. The first Todd correction on the blowup is $-E_{\rm exc}/2=-q_0^*\delta/2$; pairing the first Chern class of that pushforward against $x$ gives (7) since $q_{0*}a^* x$ is incidence. This controls denominators even on the nonunimodular Picard lattice. The column in (7) is already in $\mathbb Qh$.

On $Q_D$ take $A=\mathcal O_D(jp)^{(2)}$, the descent of the exterior square product to $\operatorname{Sym}^2D$, equivalently $\mathcal O(j(p+D))$. The underlying degree-one divisor $p+D$ is ample by finite pullback. Increasing $j$ by one changes $c$ by $D$, since the curve of pairs with one fixed point pairs with incidence by $D$. Thus the reserved $H\pm d_i$ correct $c$ modulo $\mathbb Q h$ exactly, using sufficiently large exponents. For $D\in |H|$ the contributions are always along $h$: the restriction of any ordinary incidence $x$ to $Q_D$ depends only on $(D,x)$ by the degree-two cover. This applies also to the normal filtration in (2). We have placed $W$ in an invariant block of the **whole** extended character, not merely of its middle projection.

**Euler interpolation.** Now take $H=m h$ with $m$ sufficiently large and odd. Each added ordinary $Q_D$ for $D\in|H|$ has odd square
\[
            Q_D^2=\chi_{\rm top}(\operatorname{Sym}^2D)=m^2(2m^2-1).
\]
It is smooth Lagrangian (the symplectic form restricts to zero on the distinct-pair open), so its normal bundle is its cotangent bundle. The Euler number follows by counting the fixed diagonal in the twofold quotient, using $g(D)=1+m^2$. Take arbitrarily many such additions with parity chosen so $[Z]^2$ is odd. Since $\chi(\mathcal O_X)=3$, the target for $\chi(I_Z,I_Z)=20$ is
\[
                            \chi(\mathcal O_Z)=([Z]^2-17)/2 .          \tag{8}
\]
Leaving out the eight reserved line contributions, the gap to (8) is an arbitrarily large integer: again mutual intersections of the new surfaces contribute quadratically with opposite signs. For the reserved $Q_D$ the line contribution is $u(u+1)/2$, $u=j+1-g(D)$, by vanishing for large $j$ on $D$ and the invariant symmetric square of sections. Every sufficiently large gap $G_0$ is a sum of eight such contributions with all $u$ as large as needed. Choose the largest $n$ with $4n(n+1)\le G_0$. By [Lagrange's four-square theorem](https://link.springer.com/article/10.1007/s40329-014-0052-2) write $G_0-4n(n+1)=\sum_{i=1}^4 a_i^2<8(n+1)$. Take the four pairs $u=n\pm a_i$; their minimum tends to infinity. This proves (8) with an actual ideal.

**Residual calculation.** In the conventions of [IX.75 §§2–4](ix-hilbert-cubic.md), take the extended self-adjoint representative of $-v(I_Z)$, adding the rational scalar that makes its ordinary block $B_Z$. This is possible since the Todd correction is scalar there. The rank and top character have no ordinary cross term, the first character is zero, and the sixth annihilates $W$ by (7) and the correction. Subtract $6I$ on the full 25-space and denote the result by $A_F$. Its restriction to $W$ is $2B$. The half-trace pairing on trace-free representatives gives
\[
  20=\tfrac12\left(\operatorname{tr} A_F^2-(\operatorname{tr} A_F)^2/25\right).
\]
For this pairing see [Taelman Proposition 3.5](https://arxiv.org/html/1906.08081v5#S3.Thmtheorem5) and the calculation of `research/proofs/ix-nonnormal-hilbert.md` §5. Since $\operatorname{Tr}b=0$, $\operatorname{Tr}b^2=14$, the four residual eigenvalues, with algebraic multiplicity, satisfy
\[
                 \sum d_i^2-(\sum d_i)^2/25=40-7\cdot4\cdot14=-352.   \tag{9}
\]
They cannot all be real. Another copy of the cubic would leave just one real eigenvalue, so $e=7$ exactly. This escapes the real-spectrum and bare-orbit numerical obstructions, **not** the first-Ext part of the simple-object test.

## 5. A parity reason for doubling in this placement

For any integral surface class $Z$ and integral algebraic $x\in H^2(S)$ one has
\[
                       \int_X[Z](x^2-\delta x)\equiv0\pmod2,           \tag{10}
\]
where $x$ on $X$ is incidence. For a line bundle $L$ of class $x$, pull its tautological rank-two bundle back to the ordered blowup. Projection to the first point has kernel the second line twisted by $-E_{\rm exc}$: off the divisor this is evaluation on the other point, and on the divisor the difference of the two values vanishes to first order (equivalently use the local free algebra on $1,t$ with ordered values $t=\pm s$). Thus its second Chern class pulls back to $x_1(x_2-E_{\rm exc})$. Consequently $x^2-\delta x$ is twice this second Chern class plus $(x,x)$ times incidence of a point: check by pullback, using $x_1E_{\rm exc}=x_2E_{\rm exc}$ and injectivity over $\mathbb Q$. The cup lattice is even, proving (10).

In the rank-nine coordinates of `research/proofs/ix-nonnormal-hilbert.md` §2 take the $E_8$ root $(1,1,0,\ldots,0)$, multiplied by the odd neighbour prime $p$. This gives $x\in W\cap\mathrm{NS}$ with $(x,Bx)=-3p^2$ by the displayed $J$ there. If $B_Z$ preserved this ordinary $W$ with restriction $B+cI$, then $c$ would be integral (the K3 block is integral by unimodularity and $W$ is primitive), and $\int [Z]\delta x=0$. This contradicts (10). This argument fixes $B$ and the ordinary placement; it does not forbid a different lattice or an extended change of point coordinates.

## 6. Locally free realizations and Hodge germs

Every ideal above is simple since its double dual is $\mathcal O$ and scalar endomorphisms are all that extend across the codimension-two complement. It is gluable because it is a sheaf. The following construction also gives **vector bundles**, retaining the ordinary $W$ and self-Ext dimensions.

On $S$ take $L$ a high power of $h$. On $S\times S$ put $G_0=I_\Delta\otimes p_2^*L$. The evaluation $p_1^*p_{1*}G_0\to G_0$ is onto, with no higher direct images: $I_pL$ is generated and higher acyclic at every $p$ by very ampleness and Kodaira vanishing. The kernel $P_0$ is locally free, since $I_\Delta$ has local projective dimension one. As a transform from first to second its functor is
\[
         T_{\mathcal O_S}\circ(-\otimes L)\circ T_{\mathcal O_S}[-2].
\]
Indeed $I_\Delta[1]$ is the kernel of the spherical twist, and the second evaluation cone gives $P_0[1]$ before the first shift. This is an equivalence by [Seidel–Thomas Theorem 1.2](https://arxiv.org/pdf/math/0001043#page=3). Its Mukai action fixes $W$ pointwise, as both the reflection in $1+[\mathrm{pt}]$ and the line twist do.

For the ordered case first twist the ideal by a sufficiently high exterior power of the polarization on both factors, then use the exterior product of these two equivalences. The result is a bundle in degree zero by relative Serre vanishing and flat base change for the family of locally free kernels: the sheaf on input times output is flat over output, so the remaining $H^0$ has constant dimension by RR. The two resulting Mukai isometries fix $W$ pointwise.

For the square write $p:\widetilde{S^2}\to S^2$ for blowdown. First twist by $\mathcal O_X(-n\delta)$, $n\gg0$. Under the McKay functor $Rp_*q_0^*$ this gives an equivariant **sheaf**, by flatness of $q_0$ and relative Serre vanishing for $-E_{\rm exc}$. Apply the same large exterior twist and $P_0\boxtimes P_0$ equivariantly, obtaining an equivariant vector bundle by the preceding paragraph. The inverse McKay functor takes that bundle to a bundle: it is an eigensummand of $q_{0*}p^*$ tensored with a line, and $q_0$ is finite flat. These are equivalences, not just operations on topological $K$-classes; see [Taelman §8.1, Proposition 8.1](https://arxiv.org/html/1906.08081v5#S8.SS1). By [Theorem 9.4 there](https://arxiv.org/html/1906.08081v5#S9.Thmtheorem4) the induced extended action is the included K3 Mukai action conjugated by the half-exceptional exponential, up to a global sign. It is therefore scalar $\pm1$ on $W$, as is the initial twist there. The symmetric-square action up to overall sign retains (9) and the same cubic placement.

In either case take the five-dimensional quadric of positive period lines in the active seven-space of $W$, locally about the original period. On the product pair the first period $z$ with $Mz$ on the second side. These are isotropic positive by $Lz=\mu z$ with $\mu>0$, and the full tensor stays Hodge since both period and adjoint-period conditions hold. On the Hilbert squares take the same K3 deformation and its Hilbert square: the extended operator preserves the period line and its conjugate and, by self-adjointness, their perpendicular. Thus again the entire Mukai character stays Hodge; the Todd classes stay Hodge as well. These are honest polarized projective local deformations by K3 local Torelli and openness of ampleness; see [Huybrechts, Chapters 6–8](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). At a very general point $T=W$, as a nonzero rational vector in an $E$-space has nonzero active projection, and the active quadric spans. **Hodge here does not mean algebraic.**

## 7. The isolated-attachment obstruction

The constructions have arbitrarily large $\operatorname{ext}^1$: take arbitrarily many of the final ordinary surfaces before Euler interpolation. Moving their general defining curves independently gives independent infinitesimal deformations of the union, detected at general points of the respective components. In the square case move a curve normally at one of the two distinct points of a general pair, and in the ordered case at a general point of one factor. The families of unions are flat after shrinking: the smooth varying surfaces are flat and the finite intersection schemes have constant lengths by §2, hence are flat over the reduced smooth parameter open; use the union sequence. Their Hilbert tangents inject into $\operatorname{Ext}^1(I_Z,I_Z)$ by the ideal sequence, since $\operatorname{Hom}(I_Z,\mathcal O)=\mathbb C$ acts trivially on the quotient. Thus on the product $\operatorname{ext}^2=40+2\operatorname{ext}^1$, on the square $18+2\operatorname{ext}^1$, both too large. No rigidity is implicit in (5) or (8).

There is a first-order obstruction independent of this Euler count. Suppose on a smooth fourfold an ideal $I_Z$ of a codimension-two subscheme deforms as a perfect object over a first-order deformation of the fourfold. Then a Cohen–Macaulay surface subscheme $Q'$ which is a union constituent of $Z$ and meets all other constituents only in finitely many points must itself deform embedded. Indeed:

* The deformed perfect object is a flat sheaf, by the derived fibre criterion over the dual numbers (locally split off the exact top of a free complex and use the local flatness criterion at degree zero). It is a line off $Z$ by Nakayama and flatness. Its identity there into its determinant extends to a map into that line on the whole deformation: push forward across the complement, since a line on the first-order smooth family has depth at least two along the missing set, locally also clear from its two copies of the special-fibre line. Modulo the parameter the map is the ordinary inclusion, hence it stays injective with flat cokernel by the local flatness criterion. After twisting by the inverse determinant we have an embedded flat deformation.
* Away from the finite attaching set, restrict this deformation near $Q'$. At each missing point trivialize the ambient deformation locally, possible by smoothness. Embedded first-order deformations in this trivialization are sections of $\mathcal Hom(I_{Q'},\mathcal O_{Q'})$. They extend uniquely across the point: take a finite presentation, extend the values on generators by depth two of $\mathcal O_{Q'}$, and the relations continue to hold by uniqueness. The extensions agree on overlaps, proving the assertion. No smoothness of the thickening is needed.

For an embedded first-order deformation its fourth fundamental class must satisfy the infinitesimal Hodge condition: the Atiyah class paired with Kodaira–Spencer vanishes for a lift, hence the contraction of the second character vanishes by the traced square. See [Huybrechts–Thomas](https://arxiv.org/abs/0805.3527) for the obstruction formula, or use the local connection calculation of [IX.75t §1](ix-hilbert-traces.md).

Apply this to the isolated multiplicity-four components (3) or their square counterparts. On a product the mixed class of $4(C\times D)$ forces the two divisor classes to remain Hodge infinitesimally **separately**: the two contractions against the periods lie in different Künneth positions with nonzero other factor. On the square $4[Q_D]$ forces $(D,x)=0$ for the K3 period tangent $x$: its K3 block is $4DD^*$, killing the original period, and differentiation against incidence $(1,1)$ classes gives exactly this equation. The reserved $H\pm d_i$ together with the fixed $h$ force the source tangent into $T_{\mathbb C}$. Inside the active eigenspace the latter has dimension two and is precisely the period pair, since $\dim_E T=2$. A tangent perpendicular to that pair is zero. This proves that **no nonzero tangent of the prescribed Hodge germ lifts with the ideal**.

It also proves the assertion for the bundles: the inverse operations in §6 exist on any of these first-order polarized K3 deformations. Use the same evaluation kernels (or their dual adjoint kernels with the surface shift), the lifted powers of the polarization and exceptional line, and the relative blowup/finite-cover functors with the inverse eigensummand formula. Pullbacks and proper perfect pushforwards here commute with derived reduction to the central fibre, by flatness over the base of the smooth families and the usual derived base-change formula; eigensummands commute by averaging. Applying these operations to a putative lift gives a perfect lift of the original ideal. One only needs the inverse identities on the central fibre. In particular a positivity test that actually lifted the unadjusted bundle on the full germ could not hold for these examples.

The obstruction in §1 needs no isolated-attachment assumption. Conversely §7 explains what is lost in repairing that obstruction by many independently chosen algebraic surfaces, even when one uses a bundle rather than the ideal. A deformable rank-21 nonnormal cubic object remains missing.
