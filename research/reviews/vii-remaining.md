# Remaining split rank-one cases — referee report

**Verdict: the proposed support bound and square formula pass.** Take the **least** admissible \(k\) for the cost, and take \(a\) to generate the saturated integral primitive Hodge line. There is a sharper bound in the divisor-product case:

\[
\boxed{\quad \delta_{\rm supp}(a)\le d_{\rm side}=\min(d_f,d_g)\le 1+\left\lceil (2a^2/3)^{1/4}\right\rceil.\quad}
\]

The first inequality is not asserted to be equality for arbitrary mixed equations. The number \(d_{\rm side}\) is **exactly** the least twist among equations depending on one block only. The rounded upper bound is attained in that restricted problem even for actual rank-one examples (§5). The positive character has one-block minimum exactly six, and an isometry tensor cannot be supported by any single-block equation. These latter conclusions concern nonzero classes.

## 1. Cases and saturation

The rational rank-one primitive Hodge space is stable under the order-six rotation, hence has character \(+1\) or \(-1\). The former is the primitive join packet of VII.8 and the block calculation in `vii-diamond.md` §2, supported on \(f(x)=g(y)=0\) inside \(X\); the two equations there differ by sign and a single one is a twist-six divisor. In the negative packet put \(M=h_f^\perp\), \(N=h_g^\perp\) integrally. If one K3 has Picard number one, the isometry argument of VII.8 applies and forces the same of the other. **Narrow the sentence in VII.13 saying VII.8 supplies an isometry in the negative rank-one case** to this Picard-one branch. In the other branch there can be no isometry: its tensor would be independent of the following rank-one map.

If both Picard numbers exceed one, the space of primitive divisor products has dimension \((\rho_f-1)(\rho_g-1)\), so both numbers equal two. Let \(v,w\) generate the primitive algebraic lines in \(M,N\), with squares \(-2u,-2s\). These are primitive vectors in the lattices by saturation of integral Hodge classes. Hodge index, evenness, and the impossibility of roots orthogonal to an ample class by K3 Riemann–Roch give \(u,s\ge2\). Write \(\delta_f=\operatorname{div}_M(v)\), \(\delta_g=\operatorname{div}_N(w)\). They are one or two because the discriminant groups have order two. If \(\delta_f=2\), the nontrivial discriminant class \(v/2\) has norm \(-1/2\bmod 2\mathbf Z\), so \(u\equiv1\bmod4\) and \(u\ge5\); similarly for \(s\).

Use the assumed saturated equality \(K(L')=P_{\mathbf Z,3}\) of the VII.10 audit, where \(L=M\otimes N\), \(L'=M^\vee\otimes N+M\otimes N^\vee\). Since \(2L'\subset L\) and \(v\otimes w\) is primitive in \(L\), the only possible extra division is by two, even if **both** divisibilities are two. Modulo \(2L\), the image of \(2L'\) is

\[
 R_M\otimes (N/2N)+(M/2M)\otimes R_N,
\qquad R_M=2M^\vee/2M=\operatorname{rad}(M/2M),
\]

and similarly for \(R_N\). After quotienting by both radicals a pure tensor vanishes precisely when one factor does. Hence, setting \(\epsilon=\max(\delta_f,\delta_g)\),

\[
a=\pm K(v\otimes w)/\epsilon,\qquad a^2=24us/\epsilon^2,
\]

using the factor six for \(K\). This is divisibility inside the polarization complement, not in unimodular full K3 cohomology.

## 2. A precise one-block support criterion

Write \(\pi_f:S_f\to\mathbf P^2\) for the double cover, \(R_f\) for its ramification curve, and use \(q,p,m\) of VII.13. For a nonzero homogeneous \(P(x)\) of positive degree \(b\), put \(D_P=X\cap\{P(x)=0\}\), \(Z_f=\pi_f^{-1}\{P=0\}\). Put \(L_f(P)\) equal to the span in \(M_{\mathbf Q}\) of the primitive projections of the irreducible components of \(Z_f\). In fact for any tensor \(T\in M_{\mathbf Q}\otimes N_{\mathbf Q}\),

\[
K(T)\text{ supported on }D_P\quad\Longleftrightarrow\quad T\in L_f(P)\otimes N_{\mathbf Q}.\tag{1}
\]

On the resolved block graph, write the output as \([\lambda x:\eta\mu y]\) with \(\eta^6=-1\), \([\lambda:\mu]\) the local ratio of the two sixth-root coordinates in reversed order. This formula includes the exceptional divisor. The pointwise implications are

\[
(qp)^{-1}(Z_f\times S_g)\subset m^{-1}D_P,\qquad
qp(m^{-1}D_P)\subset (Z_f\times S_g)\cup(S_f\times R_g).
\]

Indeed the only additional possibility is \(\lambda=0\), when the second sixth-root coordinate vanishes also before blowup. In particular the indeterminacy does **not** imply that the reverse support inclusion holds with no ramification term.

For sufficiency, use the first inclusion, functoriality of restriction for pullback and proper pushforward of supported classes. The polarization terms subtracted on the first factor make no contribution: \(K(h_f\otimes N)=0\) by the simultaneous deck action. No effectivity of pullback by the blowup is being asserted. For necessity use \(K^t=q_*p_*m^*/3\), which takes the character-three packet into the anti-deck tensor in both slots by equivariance; the pairing multiplier thus gives \(K^tK=6\,\mathrm{id}\) there on the input tensor space. The second inclusion forces \(T\) to vanish on
\((S_f\setminus Z_f)\times(S_g\setminus R_g)\). By localization, the kernel on \(H^2\) of a surface after deleting curves is spanned by the component classes (top homology of the curves). Here \([R_g]=3h_g\), so restriction is injective on \(N\); on \(M\) the kernel is exactly \(L_f(P)\), since \(bh_f\) itself is supported on \(Z_f\). Künneth proves (1). In particular an isometry, of rank 21, cannot be so supported: the left algebraic primitive space has dimension at most 19. Swap the factors for a \(y\)-only equation.

## 3. The exact one-side cost for a divisor product

On the first side abbreviate \(h=h_f,\delta=\delta_f\). The degree-two discriminant gluing implies that classes of curves in the rank-two Néron–Severi lattice have the form

\[
C=(e h+m v)/2,\qquad e=h\cdot C,\qquad
\begin{cases}e,m\text{ both even}&\delta=1,\\e\equiv m\pmod2&\delta=2.\end{cases}
\]

Indeed the primitive projection lies in \(M^\vee\cap\mathbf Qv=\mathbf Z v/\delta\), and the nontrivial cosets of the two discriminant groups are glued to each other. Conversely these parity conditions give integral classes. Define

\[
d_1(u)=2\lceil\sqrt{u-1}\rceil,\qquad d_2(u)=\min\{k>0:k\text{ odd},\ k^2\ge u-4\}.
\]

With \(k\) least positive satisfying \(k^2\ge u-\delta^2\) and odd in the second case, \(D=(v+kh)/\delta\) is integral, has square \(2(k^2-u)/\delta^2\ge-2\), and positive degree \(2k/\delta=d_\delta(u)\). K3 Riemann–Roch and ampleness make \(D\) effective. Its plane pushforward gives an equation of degree at most that number on the reduced support. Apply (1), or directly \(K(D\otimes w)=K(v\otimes w)/\delta\). Here \(w\) need not be effective. This gives the proposed upper bound on that side.

Conversely any nonambient integral curve \(C\) on this K3 has \(m\ne0\) and by adjunction

\[
e^2\ge u m^2-4.
\]

For \(\delta=1\) this forces \(e\ge d_1(u)\); for \(\delta=2\), odd \(m\) forces \(e\ge d_2(u)\), and even nonzero \(m\) gives \(e^2\ge4u-4\), so already \(e-1\) is an admissible positive odd integer. By (1) a supporting plane equation must pull back to a curve with at least one nonambient component. Such a component maps **birationally** to its plane image: a degree-two component would be the full inverse-image divisor generically with multiplicity one, of class proportional to \(h\), and the ramification curve itself is ambient. Thus its degree \(e\) is a plane component degree, at most \(b\). This proves equality with \(d_\delta(u)\). It also proves that the effective \(D\) above for minimal \(k\) is reduced and irreducible: a nonambient component already uses all its degree.

The proposed bound \(2\lceil(a^2/6)^{1/4}\rceil\) follows directly from \(d_\delta(u)\le2\lceil\sqrt u\rceil\) and \(\epsilon\le2\). More precisely \(d_\delta(u)<2\sqrt u/\delta+2\). Taking the lesser side and using the geometric mean gives

\[
\min(d_f,d_g)<2+\frac{2(us)^{1/4}}{\sqrt{\delta_f\delta_g}}
=2+\sqrt{\frac{2\epsilon}{\delta_f\delta_g}}(a^2/6)^{1/4}
\le2+(2a^2/3)^{1/4},
\]

proving the rounded bound in the verdict. Neither inequality requires a lower bound for a mixed divisor. At primitive Hodge rank one the one-block minima are also unchanged by allowing unions of one-block divisors and measuring maximum component budget: the sum description of support and the rank-one restriction equivalence in VII.12 give a single detecting member.

## 4. Positive packet: six is sharp on one side

For completeness suppose \(a\ne0\) lies in the primitive join packet. If \(f\nmid P\), set \(U=Y_f\setminus\{P(x)=0\}\), \(C_f^\circ=C_f\cap U\); this removes finitely many points of \(C_f\). Write \(E\xrightarrow{\pi} C_f\times C_g\) for the exceptional bundle and \(j:E\hookrightarrow W\). The \(H^1\otimes H^1\) component of \(\pi_*j^*m^*a\) is nonzero by adjunction: the join \(m_*j_*\pi^*\) on that component spans the fixed primitive packet, whose pairing is nondegenerate. The component stays nonzero on \(C_f^\circ\times C_g\) because \(H^1(C_f)\to H^1(C_f^\circ)\) is injective.

Over \(U\times Y_g\), the inverse image of \(D_P\) is set-theoretically just the strict transform \(F\cong U\times C_g\) of the divisor given by the vanishing of the second sixth-root coordinate. This is smooth and meets \(E\) transversely in a section over \(C_f^\circ\times C_g\), by the blowup charts. If \(a\) were supported on \(D_P\), then on this open \(m^*a\) would be the Gysin image of a class in \(H^2(F)\) by localization. Restrict to \(E\) and push down its ruling: transverse intersection with the section says the result is the restriction of that class from \(U\times C_g\). Its cross term must come from \(H^1(U)\otimes H^1(C_g)\). But \(H^1(Y_f)=0\) by weak Lefschetz, so \(H^1(U)\) is pure of weight two (it injects into degree-two cohomology supported on a union of curves, generated by component classes). By strictness this weight-three cross image has zero intersection with the weight-two image from \(H^1(C_f)\otimes H^1(C_g)\), a contradiction. Thus \(f\mid P\); conversely that condition includes the join. This argument needs no claim about the minimum for mixed equations.

## 5. The sharpness examples exist on actual rank-one sextics

For any allowed \(u,\delta\) take a hyperbolic plane with basis \(e,l\) in \(M=2U\oplus2E_8(-1)\oplus\langle-2\rangle\), and the last generator \(d\). Use \(v=e-u l\) for divisibility one, or \(v=d+2(e-((u-1)/4)l)\) for divisibility two. The norms and divisibilities are as prescribed. Work independently on the two period hyperplanes for \(v,w\). A very general period on each has precisely that primitive algebraic line and no primitive roots. The marked K3 existence, ample-chamber choice and double-plane model follow as in VII.15 ([Huybrechts, Chs. 2, 6, 7](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf)). In local smooth plane charts these loci have tangent hyperplanes \(H\subset R_6\) for the ternary Jacobian ring.

Here is a check that there are no forced additional rational packets on the **independent product** of these charts. For every hyperplane \(H\subset R_6\),

\[
 H R_1=R_7,\qquad H R_j=R_{6+j}\ (j\ge1).
\]

Otherwise take a nonzero functional \(\phi\in R_7^*\) killing \(H R_1\). Its three first contractions on \(R_6\) are multiples \(c_i\lambda\) of a single functional with some \(c_i\ne0\), since multiplication spans. Lift to the polynomial ring. Then \(\phi\) kills \(\ell S_6\) for all linear forms vanishing at \([c_i]\), so is proportional to evaluation there. This contradicts vanishing on the degree-seven Jacobian ideal, since smoothness makes the gradient system base-point-free. Multiplication proves the other equalities. There is also no common top kernel: if \(Hz=0\) with \(z\in R_j\), \(j=1,2,3\), then \(z R_{12-j}=z H R_{6-j}=0\), so \(z=0\) by socle duality.

A rational flat Hodge tensor persisting on a product open in the primitive fixed or paired non-3 packets would give a nonzero flat Hodge map on a curve or character-\(1,2\) system, using cup duality and conjugation as in VII.16. The two grades have derivative \(H\otimes R_j\to R_{6+j}\), \(j=3,2,1\), respectively. Vary just the source: compatibility of the derivative forces the map on the lower grade to kill the whole image, hence to vanish. Vary just the target: the map on the top grade lands in the common kernel, also zero. In character three the nondegenerate quadric opens of periods span \(v^\perp\) and \(w^\perp\). With source fixed, a persistent map kills its top and bottom lines and maps its middle grade into the common \((1,1)\) space \(\mathbf C w\); varying source it kills \(v^\perp\). This leaves exactly the divisor product. Countability and Baire give primitive Hodge rank one on a very general such independent pair.

Take both divisibilities one and \(u=s=(m-1)^2+2\), \(m\ge3\). Then \(d_{\rm side}=2m\) and \((2a^2/3)^{1/4}=2\sqrt{(m-1)^2+2}\in(2m-2,2m-1)\). Equality holds in the rounded estimate; the difference before rounding tends to two. This proves sharp leading coefficient and additive loss for the one-side problem only.

## 6. Recursive consequence

For an integral norm ceiling \(N\ge1\) take

\[
F(N)=\max\left(6,\ 1+\left\lceil(2N/3)^{1/4}\right\rceil,\ \max_{126n^2\le N} B(n)\right),
\]

omitting an empty final maximum. Here \(B\) is VII.13; VII.14's \(\Delta\) can replace it. This is a recursive upper bound for support twist, hence also restriction and rational singularity by VII.12, on **all split primitive-Hodge-rank-one sextics** with saturated square at most \(N\). It works for any nonzero integral multiple's square as input by monotonicity, not for arbitrary rational rescalings without first saturating. It bounds detecting twists, not the degree of an arbitrary chosen cycle or a denominator for a representative in the positive packet.

