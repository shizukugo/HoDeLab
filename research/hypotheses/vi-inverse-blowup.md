# The inverse-Lefschetz blowup: the cubic, linkage, and an asymptotic obstruction

**Verdict.** The proposed signs are correct, and the test is exact for the *entire* degree-four kernel. Equality does happen, even with a big nef boundary, but ordinary large links and the standard high-twist determinantal realization of arbitrary surface classes cannot force it. There is a uniform obstruction even to combining arbitrarily many disjoint high-rank determinantal centers with independently chosen weights (§3). A separate consequence of the same intersection calculation is numerical-to-homological vanishing for third Chern classes of nef bundles on fivefolds (§6). None of this proves the full Lefschetz standard conjecture.

## 1. Exact diagonalization; a necessary volume gap

Let Y be smooth projective of dimension five, H ample integral, V=∫H⁵, S a smooth connected surface with normal N, i:S→Y. Write h=H|S, n=c₁N, and use the numbers
\[
 A=\int_S h^2,\quad B=\int_Sh n,\quad C=\int_S c_2N,\quad R=\int_S(n^2-c_2N),\qquad W=\int_YH\beta^2=\int_S\beta,
 \quad H\beta=[S].
\]
On the blowup π let E=P_lines(N), ξ=c₁O_E(1), j:E→M, p:E→S, Jb=j_*p^*b. In particular j*E=−ξ (here j* denotes restriction), p_*ξ²=1, p_*ξ³=−n. Put s=1/t, L_s=sπ*H−E. Then
\[
 P_S(s)=As^3-Bs^2+Cs-W,\qquad x_s=\pi^*\beta+sE^2+J(s^2h-sn),
 \qquad L_s x_s=P_S(s)J[\mathrm{pt}].                     \tag{1}
\]
Indeed π*[S]=E³+j_*(ξ p*n+p*c₂N) by excess intersection. In the direct sum H⁴(M)=π*H⁴(Y)⊕JH²(S)⊕ℚE², the first two blocks for the form ∫L_s uv are orthogonal, nondegenerate, respectively s∫Huv and −∫_Suv. Their common orthogonal line is x_s, of square sP_S(s). Thus (1) characterizes all kernel vectors up to scalar, not just candidates of the displayed shape. For a real root with L_s big nef, M125's **rational** fixed support still suffices: β belongs to its pushforward after complexification, hence rationally; a rational Hodge lift and (1,1) finish. It is unnecessary to claim x_s itself rational.

Let μ=1/ε(H;S). Then P_S(s)>0 for s>μ by HL and the leading sign, P_S(μ)≥0. Since L_s|E is the tautological class for Nᵛ(sh),
\[
 P'_S(s)=\int_S c_2(N^\vee(sh)),\qquad P''_S(s)=2\int_S h c_1(N^\vee(sh)).
\]
These are nonnegative on the nef ray by Schur positivity. Thus the relevant root can only be the largest real root. A second independent necessary condition there is
\[
 L_s^5=Vs^5-10As^2+5Bs-R>0.                              \tag{2}
\]
At equality in (1), x_s² is a numerical curve class nonnegative against **every** nef divisor: for any ample T, L_s+δT is ample for δ>0 and has fixed signature. The first two nondegenerate blocks already account for every negative direction (compare at large s); their complement stays positive for δ>0. Its first derivative at zero is ∫T x_s², since x_s is radical at zero. Moreover ∫π*H x_s²=sP'_S(s). Thus a simple root supplies a nonzero supporting curve class, whereas a multiple root has numerically zero square (π*H+L_s is ample).

Example: for a smooth complete intersection of degrees a≤b≤c in |multiples of H| one has P_S(s)=A(s−a)(s−b)(s−c) and μ=c (restriction to E and generation in degree c, or nefness of the twisted conormal presentation on the blowup). If a<c the boundary is big: a subsystem contains a fixed effective divisor plus (c−a)π*H. Here β=abc H² was already algebraic. If H is not globally generated use the bundle quotient of the direct sum of the three nef line bundles of degrees c−a,c−b,0 to justify nefness.

## 2. Disjoint centers: the exact replacement for the cubic

For disjoint smooth connected S_i and D=π*H−Σt_iE_i, t_i>0, set s_i=1/t_i, W_ij=∫Hβ_iβ_j, F_i(s)=A_i s³−B_i s²+C_i s. Replace E_i² by the vector x_{i,s_i} in (1), using the corresponding β_i. The remaining orthogonal block of ∫Duv is exactly
\[
 K=\operatorname{diag}(F_i(s_i))-(W_{ij}).                 \tag{3}
\]
Indeed the pullback blocks and the J_i blocks are nondegenerate as before; for i≠j the residual cross term is −W_ij. For D nef, K is positive semidefinite by following π*H−λΣt_iE_i from small positive λ (ample) to 1. A kernel coefficient vector a recovers precisely Σa_iβ_i by pushforward. A singular matrix alone need not recover any prescribed individual summand. Also
\[
 D^5=V-\sum_i A_i t_i^3\left(10-5B_it_i/A_i+R_it_i^2/A_i\right).      \tag{4}
\]
In particular if the F_i are positive, the strict inequality
\[
 \sum_i F_i(s_i)^{-1}|W_{ij}|\,b_i/b_j<1\quad\text{for every }j
\]
for some positive b_i excludes a kernel (weighted column norm of diag(1/F_i) W, with the indices as displayed). The proof below uses the symmetric scaled form instead.

## 3. Uniform no-go for large twists of determinantal representatives, even on disjoint unions

Fix a finite list of vector bundles F of ranks r≥5 on Y. For each center choose one bundle and a sufficiently high integer l. Let S_l be a smooth expected surface rank-drop locus of
\[
 \mathcal O^{r-2}\longrightarrow F_l=F(lH)
\]
with no deeper rank drop. These hold generically by generation and the deeper expected codimension 8. **For every disjoint finite collection of these centers and every choice t_i>0 making D nef, (3) is positive definite.** The bound on l depends on the fixed bundles, not on how many centers are used. Even dropping bigness cannot rescue this construction.

This is a class-recovery obstruction, not merely an example in an already algebraic class. For any given smooth surface S₀ resolve O_{S₀} through three surjections from sums of negative twists of H on Y; the terminal syzygy F is locally free since the local projective dimension is three. Add trivial summands to ensure rank ≥5. Then ch₁(F), ch₂(F) are multiples of H,H², and ch₃(F) is a multiple of H³ minus [S₀]. Hence c₃(F_l)=−2[S₀]+a_l H³. The inverse class of a single S_l would recover the desired one up to known algebraic terms.

**Chern computation.** The incidence in Y×P^{r−3} is the regular zero locus of F_l⊠O(1), mapping isomorphically to S_l. Put z=c₁O(1). Then i_*z^j=c_{3+j}(F_l). For large l this surface is connected: Koszul terms ∧^j Fᵛ(−jlH)⊠O(−j), j>0, have cohomology only possibly in ambient top degree r+2, by duality and Serre vanishing. The normal is kernel-dual tensor cokernel for the rank drop, with kernel O(−1); hence
\[
 n=c_1(F_l)+2z,\quad c_2N=c_2(F_l)+zc_1(F_l)+z^2.
\]
Put h₀=r−1, u=h₀^{-2}≤1/16, g=binom(r,3), z₀=h₀lt. As l→∞,
\[
 A\sim gVl^3,\quad \frac B{A h_0 l}\to\frac32,\quad
 \frac C{A h_0^2 l^2}\to\frac{4-u}{5},\quad
 \frac R{A h_0^2 l^2}\to\frac{7+2u}{5},\quad
 \frac{V\beta}{A}\to H^2 .                                \tag{5}
\]
All are immediate by taking leading coefficients in the Chern formulas, e.g. i_*c₂N=c₂(F_l)c₃(F_l)+c₁(F_l)c₄(F_l)+c₅(F_l).

**Uniform positivity margin.** First z₀<3/2 for every center: otherwise stop the ample-to-nef path at z₀=3/2 for that center. The diagonal of K times t³/A there tends to
\[
 1-\tfrac32 z_0+\tfrac{4-u}5 z_0^2-\tfrac{1-u}{6}z_0^3
   =(-1+9u)/80<0,
\]
contradicting semidefiniteness. On the whole compact interval 0≤z≤3/2,
\[
 \left(1-\tfrac32z+\tfrac{4-u}5z^2\right)
 \left(10-\tfrac{15}2z+\tfrac{7+2u}5z^2\right)>1                 \tag{6}
\]
with a uniform strict margin. An exact certificate: subtract one, use concavity in u to test u=0,1/16, put z=(a+bw)/(1+w), w≥0, and multiply by 819200(1+w)^4. For intervals [a,b]=[0,5/4],[5/4,3/2] respectively the ascending coefficient lists are

- u=0: (7372800,6451200,1548800,275200,44800), (44800,160000,250880,168960,36864);
- u=1/16: (7372800,6451200,1420800,109200,11175), (11175,31800,74760,67680,17136).

Both original factors are positive, by continuity from z=0. Consequently for all large l with one uniform η>0,
\[
 F_i>0,\quad \frac{A_i^2}{F_i}(1+\eta)\le
 A_i t_i^3(10-5B_it_i/A_i+R_it_i^2/A_i),\qquad
 |W_{ij}|\le (1+\eta/2) A_i A_j/V.
\]
Summing the first inequality gives Σ A_i²/F_i ≤ V/(1+η) by (4). Cauchy now bounds the absolute W-square on any vector a by
\[
 (1+\eta/2)V^{-1}(\sum |a_i|A_i)^2\le
 \frac{1+\eta/2}{1+\eta}\sum F_i a_i^2.
\]
This gives the promised positive gap in (3).

## 4. Large direct linkage also misses

Let S,S' be smoothly directly linked in a complete intersection of degrees a≤b≤c, meeting in a clean double curve Γ (locally a normal crossing in a smooth threefold). These are the conditions for general sufficiently high degree links: along S the three normal equations give a general matrix, with smooth determinant locus and no rank≤1 points by the codimension-four count. Let α=a+b+c, γ=ab+bc+ca, δ=abc. Then
\[
 P_{S'}(s)=P_S(s)+(A'-A)(s-a)(s-b)(s-c).                  \tag{7}
\]
Indeed β'=δH²−β, A'+A=δV, W'−W=δ(A'−A). Adjunction gives n=αh−Γ and similarly on S', so B'−B=α(A'−A). The normal-equation map N→⊕O_S(a_i H) has cokernel the same line sheaf on Γ from either side: the quotient of ⊕O_Γ(a_i H) by the rank-two image of the differentials from T_Y|Γ. Its ch₂ degree on S is deg(line)−Γ_S²/2. Comparing ch₂ and using n=αh−Γ gives γA−C=α∫_Γh−deg(line), identical for S', proving C'−C=γ(A'−A).

Moreover nefness on the blowup of S' restricts on the unchanged S to sh−Γ, so s≥a+b+c−B/A. If a+b>B/A, c≥μ(S), and A'≥A, then s>c and (7) is strictly positive. Thus no large general direct link can produce the root. This does not exclude arbitrarily chosen small or iterated links.

## 5. Rank-three duality and an obstruction to the natural twisted nef certificate

If S is a regular zero surface of a rank-three bundle F, put G=Fᵛ(sH) with formal Chern classes if s is real. Then
\[
 P_S(s)=\int_Y c_3(F)\,H^{-1}c_3(G).                    \tag{8}
\]
If G also has a regular zero surface T, then P_T(s)=P_S(s). If F is ample and G globally generated, nonzero c₃(G) makes T nonempty and sH−E_T ample, being a line quotient of the pullback of F on the blowup *relatively positive on the exceptional fibers*. More explicitly the blowup embeds over Y into P_quot(F) by the ideal presentation Gᵛ(sH)→I_T(sH); its tautological restriction is sH−E_T. Thus P_T(s)>0 (for disconnected T use the all-ones quadratic form of (3)). If G has a nowhere-zero section then c₃(G)=0 and H^{-1}c₃(F)=s³H²−s²Hc₁(F)+s c₂(F) already.

More generally fix rank-three F₀ and let F=F₀(lH), s=l+τ, where τ is the least real twist making G=F₀ᵛ(τH) nef. The same projective embedding guarantees this nef value. If ∫H²c₃(G)>0 then (8) has strictly positive leading coefficient in l, hence no root for large l at or above this value. If ∫H²c₃(G)=0 then c₃(G)=0 cohomologically by §6 (or its rank-three computation directly), so the inverse was already algebraic. This does not rule out a smaller nef threshold on the blowup than on the entire bundle.

## 6. A positive consequence: nef third Chern classes of degree zero on a fivefold

**Claim.** If G is a nef vector bundle of any rank on a smooth projective fivefold Y and ∫H²c₃(G)=0, then c₃(G)=0 in rational cohomology. This assertion uses ordinary HL and HR, not M125. It also applies to a formally real-twisted nef bundle; choose the compensating dual twist below so the resulting section bundle is honest.

First c₃(G) is numerically trivial. By [Fulton–Lazarsfeld's Schur positivity theorem](https://www.math.stonybrook.edu/robert.lazarsfeld/Reprints/Fulton.Laz.PPAVB.pdf) and passage to the nef limit, it is nonnegative on every effective threefold. Any given threefold occurs with positive multiplicity in an effective intersection of two sufficiently high multiples of H, by cutting properly with hypersurfaces through it. Hence every such pairing vanishes. All c_j(G), j≥3, are numerically trivial inductively, since c₁c_j−c_{j+1} and c_{j+1} are Schur-nonnegative. In the nef-limit argument one may take small positive rational ample twists and clear roots by finite covers (base change by coordinate powering after a projective embedding); the corresponding twists are ample, and degrees descend by the degree formula. For a real twist take rational twists strictly above it.

Let r=rank G≥3. Work on X=Y×P^{r−3} of dimension r+2, with A ample integral of the form H+z, z the second hyperplane, and still write G for its pullback. For every sufficiently large integer s take a general smooth zero surface T of F=Gᵛ(sA). It is nonempty by its leading Chern degree and connected by the Koszul resolution and Serre duality. On B=Bl_T X the class L=sA−E is nef: the ideal presentation embeds B into P_quot(G). Write β=(A^{r−2})^{-1}[T]. For the pairing ∫_B L^{r−2}uv on H⁴, the pullback block is s^{r−2}∫_X A^{r−2}uv, the J-block is −∫_T bc, and they are orthogonal. Completing the square in E² gives the nonnegative Schur complement
\[
 \int_T\left[\binom{r-1}2s^2 A^2-(r-2)sA n+c_2N\right]
       -s^{-(r-2)}\int_X A^{r-2}\beta^2\ge0.               \tag{9}
\]
For clarity, the cross-pairings of E² against π*u and Jb are −∫_T u and ∫_T((r−2)sA−n)b; its diagonal is −∫_T[binom(r−2,2)s²A²−(r−2)sA n+n²−c₂N]. This proves the coefficients. The sign follows by increasing s in the polarization with T fixed: all larger values are ample, the two blocks stay nondegenerate, HL forbids a zero, and the leading sign at infinity is positive.

Here N=F|T; substituting its Chern classes, the bracket in (9) becomes s²A²−sA c₁G+c₂G. Put
\[
 B_0=s^rA^2-s^{r-1}A c_1G+s^{r-2}c_2G,\qquad w=B_0-\beta.
\]
Then
\[
 A^{r-2}w=\sum_{j=3}^r(-1)^{j+1}s^{r-j}A^{r-j}c_j(G)
\]
is numerically trivial. In particular w is orthogonal to B₀ for the A^{r−2} pairing and primitive: A^{r−1}w pairs trivially with divisors and is a rational Hodge class dual to H², so (1,1) and HL give its vanishing. Inequality (9) multiplied by s^{r−2} is therefore
\[
 0\le\int_X A^{r-2}\beta w=-\int_X A^{r-2}w^2\le0.
\]
HR forces w=0. Comparing coefficients for all large s gives A^{r−3}c₃(G)=0 in cohomology. Push down X→Y to get exactly c₃(G)=0. For a real twist on the original fivefold use the real-twisted rank-three argument directly when r=3. For general r, if G=G₀(τH), take X as above and replace A by the ample real class H+z only in the following way: take the actual integral twist lA of G₀ᵛ, and replace sA throughout (9) by the ample class P=lA+τH, writing the pairing as P^{r−2}, i.e. s=1. The resulting F is honest, F=Gᵛ(P). Then ∑_{j≥3}(−1)^{j+1}P^{r−j}c_j(G)=0 for each l. Primitivity for real P follows by (1,1) on the real span of rational Hodge classes and nondegenerate real ample HR restricted to NS. The leading coefficient in l again gives the result.

**Scope.** The positivity hypotheses in §6 concern G itself, not its class after arbitrary differences in K-theory. Numerically trivial virtual Chern combinations need not admit such a nef realization by anything proved here. The high-twist gap and linkage obstruction are no-go results for those constructions, not a general impossibility theorem for every presentation of a surface class.

## Appendix. The single-center rank-four determinantal twist is also obstructed

For rank four the limiting margin in §3 fails. Nevertheless no **single** smooth rank-drop surface of the same type has a big nef root for all sufficiently large twists of a fixed rank-four F. Here are the extra details, including the instability issue.

Put λ=∫H⁴c₁(F)/(4V), Δ=c₁(F)/4−λH, R₀=∫H³Δ²≤0, U=∫H³(c₂(F)−3c₁(F)²/8), and m=l+λ. The leading rank-four cubic after s=mx and division by Am³ is x³−(9/2)x²+7x−4. Its derivative is everywhere positive; its sole root is 2. At the actual root,
\[
 s=2m+\frac{4R_0}{Vm}+O(m^{-2}),\qquad
 L_s^5=(120R_0-8U)m^3+O(m^2).
\]
For verification, expanding the formulas in §3 around the common mean root mH of the Chern roots gives the leading coefficient and the coefficient two places lower for A,B,C,R,W respectively:
\[
 (4V,12R_0+2U),\ (18V,108R_0+10U),\
 (28V,280R_0+20U),\ (52V,520R_0+28U),\
 (16V,240R_0+16U)
\]
in degrees 3,4,5,5,6. The intermediate coefficients vanish by ∫H⁴Δ=0. Thus P(2m)=−16R₀m⁴+O(m³), P′(2m)=4Vm⁵+O(m³), and the volume follows from (2).

If F is slope semistable for H, Bogomolov gives U≥0. Only U=R₀=0 remains. Then c₁(F)=4λH by Hodge index, and ch(F)=4exp(λH) by the semistable equality case. Explicitly apply [Simpson, Higgs bundles and local systems, Theorem 2](https://www.numdam.org/item/PMIHES_1992__75__5_0/) with zero Higgs field to F^{⊗4}⊗det(F)^{-1}, semistable by characteristic-zero tensor semistability, with c₁=0 and ∫H³ch₂=0. All its positive-degree Chern characters vanish; take the fourth root in the graded cohomology ring. Now the leading terms above are exact and L_{2m}⁵=0.

If F is unstable let T⊂F be a saturated destabilizing subsheaf of rank a, and b=∫H⁴c₁(T)>aλV. Use the Grassmann bundle of two-dimensional quotients of F, with tautological quotient Q. The blowup is the incidence where both defining sections map to zero in Q(lH). Indeed off the surface there is one quotient, and near a rank-one point elementary row and column operations leave the graph of three regular parameters generating the ideal. Thus its class is c₂(Q(lH))², and
\[
 L_s=c_1Q-c_1F+(s-2l)H
\]
on the incidence, since the determinant of the map from the two trivial summands to the twisted tautological kernel vanishes simply on E.

For a=1,2 use the closed family of quotients factoring through F/T. For a=3 use the family of quotients admitting F/T as a further quotient. More precisely, take the closures from the bundle locus, whose complement downstairs has codimension at least two. The relative dimensions d are 2,0,2 respectively. Intersect this closure with the graph for a general defining pair: Q(lH) is generated by the sections under consideration, so a proper effective cycle of dimension d+1 results, with class given by the top Chern intersection. The leading coefficient of the integral of L_s^{d+1} on this cycle, divided by l⁴, is
\[
 \int H^4(c_1Q-c_1F+2\lambda H)^{d+1}
   =\begin{cases}2\lambda V-2b & a=1,\\2\lambda V-b & a=2,\\6\lambda V-2b & a=3.\end{cases}
\]
The integral on the left is over the closure. To compute it one may cut the base by four general high hyperplanes, avoiding the omitted locus, and use the projective bundle formula. For a=1 the quotient of F/T has a kernel line, and for a=3 it is the chosen quotient line of T extended by F/T. All three numbers are strictly negative, contradicting nefness. The argument for general pairs suffices even for special smooth expected pairs: in the smooth projective family of incidences, if a given fixed real class is nef on one member it is nef on very general members by the countably many proper relative Hilbert schemes of curves and constancy of intersection degrees on connected components. Here s depends only on l and F, not on the pair. This completes the single-center obstruction.
