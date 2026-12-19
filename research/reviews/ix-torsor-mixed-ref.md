# IX.143a · Theta torsors, fixed parts and integral mixed edges

## Verdict

The construction and the free-edge calculation work. For the **square-zero radical** at two, on the stated very general last cut, the rational Hodge ranks of the middle columns are precisely $3,6,3$. Put $F_j=\operatorname{Hom}_\Gamma(\Lambda,M_j)$, $M_j=\bigwedge^j\Lambda^*$, and identify rational middle Hodge classes with $F_{j,\mathbf Q}$ by restriction to the translations. The integral Hodge lattices modulo the torsion of the **middle column** are
\[
 L_1=L_5=\mathfrak m,\qquad L_3=\{f\in F_3:f(z)=0\pmod 2\},
 \quad \mathfrak m=\ker(R\longrightarrow (R/2)/\operatorname{rad}=\mathbf F_2).
\]
All three have index two. Every point of these lattices is attained by the edge of an **integral algebraic class of fibre value zero**. There is no loss at any odd prime, including the conductor primes and the auxiliary prime. The middle torsion groups have dimensions $1,2,1$ over $\mathbf F_2$. Torsion in an edge and torsion of the total cohomology are different issues.

I would scope the second paragraph of IX.143 explicitly to the radical case: the introductory existence assertion for arbitrary $R$ uses different constructions. Even on the theta torsor the index two in degree four is not uniform in $R$; see §7 below. Also $H^1(B,M_j)$ itself is generally much larger than the Hodge space. The unmodified no-middle theorem cannot be used on this new base.

The main improvements below are an all-prime **integral basis without residue-field classification**, explicit cochains proving sufficiency of the obstruction, and global horizontal corrections giving a basis of actual cycles without localization. I also give extensions to sections, arbitrary numbers of mixed summands and the Gorenstein torsor variants. I am not using §§4–5 to deduce any of the free-edge assertions.

## 1. The geometric torsor and its fundamental group

Take the auxiliary level at $q$ only, not the optional torus condition of IX.139 at two. The hypotheses on $q$ in IX.139 §2 suffice. A finite-order stabilizer element has fifth power in the torsion-free principal congruence kernel at $q$; a nonidentity element of order five has trace in the real quadratic field of fifth roots of unity, impossible in $E$. Thus the stated descent from a normal fine level is free on the base. The level has finite index, so the rational algebraic closure is $\operatorname{Res}_{E/\mathbf Q}\mathrm{SL}_2$. The compactification has only finitely many points at infinity. For the surface $S_0$ use [Hamm–Lê, Th. 1.1.3(ii)](https://www.numdam.org/item/10.24033/bsmf.2023.pdf) in the chosen high embedding: the unrestricted general hyperplane comparison attaches cells of index at least three. A smooth imposed-point member avoiding the cusps is connected to such a member in the unrestricted smooth open avoiding the cusps; the proper smooth family there identifies the inclusion maps up to homotopy. Thus $\pi_1(S_0)=\Gamma$. The odd systems over $\mathbf C$ are sums of nontrivial tensor products with each standard plane used at most once. [Müller-Stach–Sheng–Ye–Zuo, Th. 1.1(i) and §2](https://arxiv.org/pdf/1009.2011#page=2) cover nonregular weights too, for the torsion-free group commensurable with the Hilbert modular group. Hence $H^1(\Gamma,M_{j,\mathbf Q})=H^1(S_0,M_{j,\mathbf Q})=0$, $j=1,3,5$. First cohomology with local coefficients depends only on the fundamental group; asphericity of the compact surface is not required.

A precise algebraic definition of $\mathrm{Pic}^{[H_b]}$ is the fibre of the rigidified relative Picard functor over the self-dual homomorphism $\lambda b:A\to A^\vee$, $\lambda$ the given principal polarization. This avoids an implicit constancy assumption on Néron–Severi ranks at the marked points. [Poonen–Rains, §§3.1–3.4, (13), (14), Prop. 3.2](https://arxiv.org/html/1104.2105v1#S3.SS1) give respectively the torsor under $A^\vee$, its symmetric sub-torsor under $A^\vee[2]$, and the quadratic sign with polar pairing $\bar H_b$ and change by the Weil character. Over $\mathbf C$ this last map is a bijection onto refinements: the two sets are torsors under the same character group and the change map is perfect, even when $\bar H_b$ is degenerate. In particular a fixed refinement selects an algebraic symmetric rigidified line, not just an invariant Chern class. Rigidification along zero removes base-line ambiguity and scalar automorphisms, giving the universal line. On $T=\mathrm{Pic}^{[H_1]}$ the maps $t\mapsto2(t-\theta)$ for local symmetric $\theta$ agree, and étale locally are multiplication by two. Thus $T$ is finite étale over $A^\vee$, hence a projective scheme, smooth and connected over the connected base with connected torsor fibres. The **symmetric** choices by themselves form a finite étale cover, not the parameter space being cut.

In real flat coordinates identify $A^\vee$ with $A$ by $\lambda$. On $\widetilde S_0$ choose the branch of symmetric lines with characteristic $q_0$. With left deck actions the universal cover of $T$ is $\widetilde S_0\times\Lambda_{\mathbf R}$, with deck group
\[
 P=\{(g,t):g\in\Gamma,\ t\in\tfrac12\Lambda,\ 2t\bmod2=w(g)=gq_0-q_0\},\qquad
 (g,t)(h,s)=(gh,t+gs).
\]
Indeed the real torus coordinate is the difference from the branch, and the discrepancy of its translates is the locally constant two-torsion character just described. Passing from one action convention to the inverse only changes the corresponding convention for cocycles. This proves the entire extension, not merely its linear quotient. In particular the fibre subgroup is $\Lambda$, $\xi(g,t)=t$ is a cocycle restricting to the identity there, and **every** $g$ fixing $q_0$ has the lift $(g,0)$. The same injection on fibre fundamental groups follows from the doubling map and the zero section of $A^\vee$. There is no assertion that $P$ splits over all of $\Gamma$.

Cut the smooth projective fivefold $T$ successively down to a surface $S$, through points above the finitely many marked points of $S_0$. Jet separation at these distinct points and Bertini off them give smooth ample cuts. Lefschetz gives $\pi_1(S)=P$, and $\pi_1(B)\twoheadrightarrow P$ for the smooth final ample cut. Adjunction gives unbounded genus for increasing last degree. Nonisotriviality follows from the infinite polarized monodromy, not from any needed immersion $B\to S_0$. Geometric generic endomorphisms spread after a finite extension over a nonempty open and centralize a finite-index subgroup; the commutant is $E$ and its lattice stabilizer is precisely $R$ by the first summand. The original marked-fibre spanning argument still applies: changes of marking on passage to the curve are immaterial in the coinvariants since the full $\Gamma$ is obtained. No claim that arbitrary marked-point conditions are harmless in the final Hodge calculation is needed; the full system used next is important.

## 2. Moving the last hyperplane

Blow up $S$ at the imposed points, writing $S'$ for the blowup. Use **all** hyperplanes of the very ample bundle $dH-\sum E_i$ for $d\gg0$ on $S'$; relative very ampleness of $-\sum E_i$ and a large pullback twist suffice. A general member meets each exceptional curve once and is the original smooth pointed curve after blowdown. The pulled-back local systems have unchanged $H^1$ by the isomorphism of fundamental groups.

Let $I$ be the entire incidence variety over $S'$, a projective bundle, and let $X_I$ be the abelian scheme pulled back to it. The total space $X_I$ is smooth projective even though the morphism to the parameter projective space has singular fibres. Above the smooth hyperplane locus $U$ it is smooth projective as a family. In degree $j+1$ the $2^j$-eigenspace of fibrewise $[2]^*$ is $H^1(\text{base},M_{j,\mathbf Q})$, on the whole incidence and on an individual curve. Indeed multiplication acts by $2^r$ in coefficient degree $r$, so differentials vanish rationally and the graded pieces in each total degree have distinct scalars. The resulting rational polynomial projectors are Hodge morphisms and commute with restriction. There is **no** analogous integral projector being assumed. By [Deligne's global invariant cycle theorem, Théorie de Hodge II, §4.1](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf#page=37) the fixed part of this eigenspace on the smooth fibre is exactly the image from
\[
 H^1(I,M_{j,\mathbf Q})=H^1(S',M_{j,\mathbf Q})=H^1(T,M_{j,\mathbf Q}).
\]
Surjectivity of the corresponding fundamental group maps proves injectivity of restriction in first cohomology.

To get **all** very general rational Hodge vectors, take the Tate-shifted polarizable variation with its lattice (intersect the rational eigenspace with integral cohomology modulo torsion). [Cattani–Deligne–Kaplan, Th. 1.1](https://arxiv.org/html/alg-geom/9402009v1) gives finite algebraic parameter spaces for bounded-norm integral Hodge pairs. Outside the countably many proper projected components, a pair through the chosen point has a full-dimensional local Hodge sheet; equivalently its flat continuation on the universal cover stays Hodge by the identity theorem. Clear denominators first. The orbit is finite by the positive definite polarization on type $(0,0)$ and the preserved lattice. This is not yet invariance.

The projective parameter space is simply connected. The dual is irreducible by the conormal incidence; in codimension at least two there are no generators, and for a hypersurface the complement is normally generated by generic meridians. Generic tangency is a single node by biduality and generic smoothness in characteristic zero (equivalently use high jets away from the exceptional curves, whose containing hyperplanes have codimension two). For a local smoothing let $C$ be the nearby curve, $D$ the vanishing annulus. The outside family trivializes over the disk, with coefficients pulled back from the surface; in the Milnor ball the coefficients are constant. Thus $T_{\rm mon}-1$ has image from $H^1(C,C\setminus D^\circ;M_j)$. By excision this is $H^1(D,\partial D;M_j)$, on which the Dehn twist acts trivially by relative duality and identity on the core homology. Consequently $(T_{\rm mon}-1)^2=0$, also for a separating circle. A unipotent fixing a vector after a positive power fixes the vector. All conjugate meridians therefore fix the finite-orbit vectors. This justifies the fixed-part step with nonconstant coefficients.

Restriction to translations in $1\to\Lambda\to P\to\Gamma\to1$ gives
\[
 H^1(T,M_{j,\mathbf Q})\simeq F_{j,\mathbf Q},\qquad f\longmapsto [f\xi]
\]
with the displayed arrow denoting the inverse. Injectivity uses the vanishing on $\Gamma$; the explicit cocycle proves surjectivity without a transgression assumption. This restriction is the Hodge restriction to a torsor fibre, in $H^1(T_s,\mathbf Q)\otimes M_{j,s,\mathbf Q}$. The maps $r\mapsto Q(ar,-)$, $r\mapsto Q(ar,-)\wedge H_b$, $r\mapsto\iota_{ar}\mathrm{vol}$ have types $(1,1),(2,2),(3,3)$, respectively, as maps from homology of weight $-1$. Here $\mathrm{vol}$ is the primitive integral symplectic volume. They span by §3 below. Thus all the invariants actually are Hodge, completing both directions.

## 3. A global six-element basis at once

The principal and volume pairings give $F_1=F_5=R$. In degree three, over a splitting field write the three planes as $V_i$. The only copies of a single plane in $\bigwedge^3$ are $V_i\otimes\bigwedge^2 V_k$ for $i\ne k$; the triple tensor contributes none. Hence the rank is six by density. The following strengthening avoids any local Frobenius or sign issue in the residue argument of IX.143.

Take **any integral basis** $1,x,y$ of $R$. To prescribe the radical pair modulo two, first extend $1$ (primitive since $R\cap\mathbf Q=\mathbf Z$), lift a basis change in $\mathrm{GL}_2(\mathbf F_2)$ to $\mathrm{GL}_2(\mathbf Z)$, and adjust scalar coordinates. Add large even integers to make $x,y$ totally positive without changing the basis. Arbitrary positive lifts need not be a global basis, so make this choice explicitly. Then
\[
 f_{1,1},\ f_{1,x},\ f_{1,y},\ f_{x,1},\ f_{y,1},\ f_{x,y},\qquad f_{a,b}(r)=Q(ar,-)\wedge H_b
\]
are a $\mathbf Z$-basis of $F_3$.

Indeed identify forms via $Q$. For a basis $e_i$ of $R$ and the trace dual $e_i^*$, $H_b=\sum_i be_i\wedge e_i^*$. Evaluate a homomorphism on $1$ of the first summand, take its component in $\bigwedge^2R\otimes R^\vee$ and contract the last factor by $s\in R$. This integral test sends $f_{a,b}$ to $a\wedge bs$. At $s=1$ it separates the $f_{x,y}$ coefficient and the two differences of the coefficients with labels $(1,x),(x,1)$ and $(1,y),(y,1)$. In the kernel remain only
\[
 f_{1,1},\quad f_{1,x}+f_{x,1},\quad f_{1,y}+f_{y,1}.
\]
The $x\wedge y$ coefficients at $s=x,y$ now recover minus the third and the second coefficient respectively; $1\wedge x$ at $s=x$ then recovers the first. These tests work over every residue field, including characteristic two, with no hypotheses on the multiplication table beyond the unit. The rank-six span is primitive in the ambient integral Hom by Smith form, so it equals $F_3$. This proves the saturation required at every prime; it does **not** identify the generally larger space of all equivariant Hom's after reduction.

## 4. The affine integrality test and its exact solution

Let $\mathcal H_j$ be the preimage in $H^1(B,M_j)$ of the rational Hodge subspace. In fact $\mathcal H_j$ is the image of $H^1(T,M_j)$ **integrally**. A cocycle representing such a class agrees rationally with $f\xi$ up to a coboundary. Both terms vanish on the kernel of $\pi_1(B)\to P$; the integral coefficient module is free, so the cocycle descends. Equivalently the quotient by inflation injects into homomorphisms from this kernel to the free module. On translations the coboundary vanishes as well, so $f$ is integral. The remaining test for $f\in F_j$ is that $(g-1)b=f\xi(g,t)\bmod M_j$ for some $b\in M_{j,\mathbf Q}/M_j$ (choose the sign of the coboundary accordingly).

Here are the arithmetic details. Off $2,q$, multiply the global $-I$ by a word in shears trivial at the test prime and correcting the image at $q$, by CRT in $I_R=(R:R^\vee)$ and $R^\vee$. This works also at nonfree odd primes. At $q$ the three independent order-five characters kill all odd wedges since some plane is used singly. At two the same correction gives $-I$ modulo four as a lattice action, not an actual central torsion element. Thus $(M_{j,\mathbf Q}/M_j)^\Gamma$ has no odd torsion and no element of order four. As $2b$ is fixed, $4b=0$. Take the lift $(g,0)$ of $g\equiv-I\bmod4$, possible since $g$ fixes $q_0$. On the odd wedges this forces $2b=0$. The necessary **and sufficient** equation is therefore
\[
 (g-1)c=\bar f\,w(g),\qquad c\in M_j/2.
\]
For sufficiency the integral cocycle is $f\xi(g,t)-(g-1)\widehat c/2$, with $\widehat c$ any integral lift. This proof concerns free coordinates; different choices may change torsion.

For the radical case write $A_0=k\oplus\langle x,y\rangle$, $k=\mathbf F_2$, $e=1$, dual letters $z,u,v$ and use $Q$ to label covectors. The reduced lower entries give $L,K,Z$ of IX.143. Upper entries inject from $I_R/2I_R$ into $\operatorname{Hom}_{A_0}(A_0^*,A_0)$ since mapping the dual into $2R$ means belonging to $2I_R$. They send $u,v$ into the radical and kill $z=xu=yv$; the block is symmetric by the trace pairing, hence all symmetric two-by-two blocks occur by dimension three. These give $P,P',S$. Diagonal units $1+x,1+y$ occur from factoring $U(b)L(c)$ with pivot $1+bc$ as in IX.139d §1; all words can be made trivial at $q$. Conversely the diagonal entries preserve $R,R^\vee$ with multiplier ring $R$ on each. Products of upper and lower entries have radical residue, so the determinant forces unit diagonal entries locally and Gaussian elimination suffices. This proves the generation claim.

For the Boolean $q_0=ez+xu+yv$, the first two lower shears, the off-diagonal upper shear and both diagonal units preserve it. The defects of $Z,P,P'$ are $z,x,y$. Their span $W_0=\langle z,x,y\rangle$ is stable and annihilated by the radical. For completeness the odd fixed spaces modulo two are
\[
 kz,\qquad k zxy\oplus k z\Omega,\qquad k zxyuv,\quad \Omega=xu+yv.
\]
Indeed on $W=\langle x,y,u,v\rangle$ the lower and diagonal generators supply the four translations $e\mapsto e+w$, $h\mapsto h+Q(w,h)z$ for basis $w$. In degree one use $Z$ and these translations; degree five follows by volume. In degree three $Z$ eliminates the terms containing $e$ but not $z$. Write the rest $ezr+z\beta+\tau$ with $r,\beta,\tau$ exterior tensors on $W$. The translations force $w\wedge r+\iota_{Q(w,-)}\tau=0$. Contract again to get $Q(w,r)w=0$, hence $r=\tau=0$. On $\beta$, $P,P'$ remove the $yu,xv,uv$ coefficients and $S$ equates those of $xu,yv$. The claimed bases follow. Since rational fixed vectors vanish, the exact sequence for $M_j\subset M_{j,\mathbf Q}$ identifies the middle torsion with the injective Bockstein of these spaces. Evaluation modulo two on the above $-I\bmod4$ loop detects this torsion subgroup, not arbitrary classes.

For $j=1,5$, scalar residue one would give $(Z-1)c=z$, hence $c_e=1$, contradicting the $u$ coefficient for $L$ with $w(L)=0$. For scalar residue zero the right hand side vanishes. For $j=3$, $\bar f(z)$ is the $f_{1,1}$ coefficient times $z\Omega$. If that coefficient is one, the $Z$ equation forces the part of $c$ containing $e$ but not $z$ to be $e\Omega$. Then $(L-1)c$ contains $ezu$, impossible: terms with $ez$ cannot contribute it, nor can terms with no $e$. Conversely, for the two less immediate generators $f_{1,x},f_{1,y}$ take respectively
\[
 c=zxv,\qquad c=zyu.
\]
Only $P'$ changes the first, only $P$ the second, each by $zxy$, exactly the required defects. The other four generators of the kernel, $2f_{1,1},f_{x,1},f_{y,1},f_{x,y}$, have zero defect. This proves the exact index before invoking any cycles.

In particular the torsor really changes the problem: $T$ has no continuous section over $S_0$ in this case. A section would split $P\to\Gamma$; the resulting crossed homomorphism $\xi|_\Gamma$ would be a rational coboundary by vanishing, and reducing that equality modulo the lattice by the same $4b,2b$ argument would make $w$ a coboundary, just excluded. The torsor class is killed by two since it comes from the symmetric two-torsion torsor.

## 5. Integral cycles, including the horizontal correction

For $a\in\mathfrak m$ the difference from a transported reference, multiplied by $a$, descends to $s_a:T\to A^\vee$ over $S_0$. One must use the finite étale **orbit** of $q_0$, not all symmetric lines: its pairwise differences belong to $W_0$ and are killed by $a$. In lifted coordinates the displacement is exactly $a\xi$, integrally. Pull the section back to $B$. The normalized Poincaré divisor $P_a$ has zero fibre class and first edge $Q(a\xi,-)$ with the consistent choice of sign. For instance local real lifts of the section trivialize the pullback Poincaré line topologically; on overlaps differing by $\ell\in\Lambda$ the fibre transition has character $r\mapsto\exp(2\pi iQ(\ell,r))$. This is the integral Čech edge, with no factor two. For $[s_a]-[0]$, after identifying the dual by $\lambda$, use the local translation homotopies of a zero-section cocycle. On overlaps their primitive differences are slant products of the point class by the winding $\pm\ell$, hence $\pm\iota_\ell\mathrm{vol}$. This proves the degree-six edge integrally, including the analogous formula for torsion sections. These classes realize $L_1,L_5$.

Let $\Theta$ be the tautological first class, $\iota=[-1]$, and $D_0$ in the following formulas denote the symmetric class of **$2H_1$**. Rigidified identities give
\[
 P_2=\Theta-\iota^*\Theta,\qquad D_0=2\Theta-P_2=\Theta+\iota^*\Theta.
\]
Indeed locally $\Theta$ is the symmetric reference plus a degree-zero line, and the reference square descends. Thus the rational mixed part of $\Theta$ is $\xi$ in our convention. For $b=x,y$ take symmetric lines $D_b$ from the invariant signs $x(1+z),y(1+z)$; these are fixed even when the corresponding letter changes by $z$ because $z(1+z)=0$ as a Boolean function. All even-trace $b$ are covered by these residues and the zero refinement of even forms. Here regular trace modulo two is the scalar coefficient. The rational mixed part of every symmetric class vanishes by inversion. Multiplicativity of Leray, or the rational multiplication eigenspaces, now shows that
\[
 P_2\Theta,\quad P_x\Theta,\quad P_y\Theta,\quad P_xD_y
\]
are fibre-zero lifts of $2f_{1,1}, f_{x,1}, f_{y,1}, f_{x,y}$ respectively. Edge labels here and below denote the free coordinates, not a choice of torsion splitting.

The local corrections in IX.143 are valid. Here is a direct global version. For $b=x,y$ use the chosen positive lifts, $r=N(b)$ even. If $\mathcal F_b$ is the ordinary relative Fourier direct image of the symmetric ample line for $H_b$, then it is an algebraic bundle of rank $r$ by ample vanishing and base change. Simultaneous inversion on the normalized Poincaré line gives inversion invariance. On a fibre the biextension identity pulls it under $b$ back to $H^0(L_b)\otimes L_b^{-1}$ up to a constant line. As $b^*H_{b^{-1}}=H_b$ and $H_{b^{-1}}^2=2J_b/r$ by the three area forms,
\[
 c_2(\mathcal F_b)|_F=\binom r2 H_{b^{-1}}^2=(r-1)J_b.
\]
The calculation is rational followed by torsion-freeness of fibre cohomology. Set
\[
 E_1=\Theta^2-P_2\Theta=\Theta\,\iota^*\Theta,\quad
 V_b=\operatorname{Tr}(b)E_1-D_0D_b,\quad
 C_b=\frac{r}{2}V_b-c_2(\mathcal F_b).
\]
All are integral inversion-invariant classes, with restrictions $2J_1,2J_b,J_b$, respectively. Consequently
\[
 Z_b=\Theta D_b-\frac{\operatorname{Tr}(b)}2 E_1+C_b
\]
has fibre value $J_{\operatorname{Tr}(b)-b}-\operatorname{Tr}(b)J_1+J_b=0$ and mixed part exactly $f_{1,b}\xi$. These two classes complete the global basis of $L_3$. No assertion that the residual last filtration vanishes is needed.

One can even take the symmetric horizontal corrections from the **old** family: replace $E_1$ by $2D_0^2-c_2(\mathcal F_2)$, whose value is $16J_1-14J_1=2J_1$. More generally, with $D_{2a}$ symmetric of class $2H_a$ and $a$ totally positive,
\[
 E_a=2N(a)\big(\operatorname{Tr}(a)D_0^2-2D_0D_{2a}\big)-c_2(\mathcal F_{2a})
\]
has value $2J_a$, since the parentheses give $8J_a$ and the last term gives $2(8N(a)-1)J_a$. This does not produce the missing nonsymmetric mixed or torsion classes downstairs.

## 6. Two consequences for the radical case

* **Sections.** In fact $A^\vee(B)\simeq\mathfrak m\oplus\mathbf Z/2$ as an additive group, with the first summand given by $a\mapsto s_a$ and the second by the fixed two-torsion point $z$. The Poincaré edge is injective on sections: if the edge vanishes the first class is pulled up from the base by the last filtration, and is zero by rigidification. The line then lies in $\mathrm{Pic}^0(Y)=f^*\mathrm{Pic}^0(B)$, since $H^1(Y,\mathbf Q)=H^1(B,\mathbf Q)$ by absence of invariant fibre one-forms and there is a section. Rigidification again makes it trivial. The displayed sections exhaust the free edge and the Bockstein of $z$ by the overlap formula. This also shows that the mixed rank is geometric and not a choice of rational projector.
* **Arbitrarily many mixed summands.** For any integer $d\ge1$ cut instead in $T\times_{S_0}(A^\vee)^{d-1}$, equivalently the $d$-fold fibre product of $T$ by subtracting the first coordinate from the others. The same last-hyperplane proof gives ranks $(3d,6d,3d)$. In the deck description add $d-1$ independent integral translation coordinates $\eta_i\in\Lambda$ with the same linear action. The free lattices are $L_j\oplus F_j^{d-1}$, still of index two: the added terms $f_i\eta_i$ are already integral when their translation restrictions are integral. Their generators come from the additional tautological sections multiplied by arbitrary $a\in R$, their graph differences, and their Poincaré divisors times a lift of any $H_b$ (use $\Theta$ and the symmetric radical classes). The odd middle torsion is unchanged. These are assertions about §§1–3; to deduce a full fourfold theorem one must also apply the separate horizontal and torsion arguments, using the lifts with **all** translations zero over the stabilizer of $q_0$.

## 7. Optional extension: the free calculation on the same torsor for every Gorenstein dyadic type

Here one actually takes the new torsor and the same moving cut, **not** the old base of IX.139c. The rational ranks remain $3,6,3$ and §§1–4 through the general affine integrality test still apply. Write $k=\mathbf F_2$, $D_m=k[t]/t^m$, $A_0=R/2$. In the table $L_1=L_5$ is the preimage of the indicated subspace, and $L_3$ contains $2F_3$. These are exact free edges of algebraic fibre-zero classes, not just upper bounds.

| $A_0$ | $L_1,L_5$ modulo $2R$ | $\dim_k L_3/2F_3$ | $[F_3:L_3]$ |
|---|---|---:|---:|
| $k^3$ | $A_0$ | 6 | 1 |
| $k\times\mathbf F_4$ | $k\times0$ | 2 | 16 |
| $\mathbf F_8$ | $0$ | 0 | 64 |
| $D_2\times k$ | $(t)\times k$ | 4 | 4 |
| $D_3$ | $(t)$ | 4 | 4 |
| square-zero radical (comparison) | $(x,y)$ | 5 | 2 |

For the first five rows identify $A_0^*$ with $A_0$ by the perfect functional $\ell$ given by field trace or top coefficient on each local factor. The local lift of a generator of the dual is a generator by Nakayama and equal ranks. Thus CRT for the two shear modules and local elementary generation give the full $\mathrm{SL}_2(A_0)$, independently of $q$, as in IX.139c §1. Use the reference
\[
 q_0(X,Y)=\ell(X^2+XY+Y^2).
\]
It is fixed by the independent constant $\mathrm{SL}_2(k)$'s; on an upper shear $U_b$ the defect evaluated at $(X,Y)$ is $\ell((b^2+b)Y^2)$, with transpose for the lower shear. Thus on a $k$ factor the defect vanishes; on a larger field it is nonzero for $b\notin k$ by bijectivity of squaring; on $D_m$, $m=2,3$, it is supported as a vector on $t^{m-1}k^2$ and spans that plane with the lower defects. Explicitly the coefficient of $Y_0$ is $b_1$ for $m=2$ and $b_1+b_2$ for $m=3$. This also bounds all defects since the indicated subspaces are stable and the shears generate. No nonzero vector is fixed by all the constant groups. Thus in degree one or five the equation forces $c=0$ and $a$ must annihilate the defects, giving the table. Those multipliers yield actual sections by the orbit construction.

For étale $A_0$ extend scalars to $\bar k$ and split the three embedding planes $V_i$ with areas $\omega_i$. The six coordinates of $\bar F_3$ are the maps from $V_i$ wedged with $\omega_l$, $i\ne l$, by the tests of §3 or the embedding idempotents. The projection of $c$ to each $V_i\omega_l$ is fixed by the appropriate constant group and hence zero. These are direct stable summands, so a triple tensor cannot alter this test. On a factor larger than $k$ the nonzero field-valued defect has nonzero projection on each embedding. Thus exactly the source indices belonging to $k$ factors are allowed. This gives $2$ times the number of such factors and is the span of $f_{a,b}$ with $a$ in the allowed first lattice, $b$ arbitrary. Odd invariants vanish also on the triple tensor: on the norm-one torus of a degree-$h$ factor the singly occupied positions have weights $\pm2^i$ for distinct $0\le i<h$, with nonempty signed sum nonzero of absolute value less than $2^h+1$.

For $D_2\times k$ write the four-space $U=D_2^2$ and the two-space $V=k^2$. The six maps split into three two-dimensional spaces: $U\to\bigwedge^3U$ by multiplication then wedging with its principal area form, $U\to U\wedge\bigwedge^2V$ by multiplication times the area of $V$, and $V\to\bigwedge^2U\wedge V$ by wedging with $H_b$ on $U$, $b\in D_2$. Wedging by the nondegenerate two-form on the four-space is an isomorphism $U\simeq\bigwedge^3U$, also in characteristic two, by a symplectic basis. The spaces are independent and exhaust rank six. Independent constants have no invariant vector in any of the three target summands, so $c=0$. In the first two spaces the multiplier must be in $(t)$, and the last is entirely allowed. Again this is the span of $f_{a,b}$ with first multiplier allowed and second arbitrary.

For all four preceding rows every $H_b$ lifts on the torsor. Indeed $\bar b=\bar s^2+\bar d$ with $\bar d$ annihilating all $v^2+v$ (use the field square roots or the constant coordinate in $D_2$). Choose $s\in R$, $d=b-s^2$. The refinement $\ell(\bar d(X^2+XY+Y^2))$ is invariant by the shear formula, so add the corresponding symmetric divisor to $[s]^*\Theta$. Products with the allowed Poincaré divisors give all indicated reductions and all $2F_3$ integrally. Since the criterion is purely modulo two, this suffices globally.

Finally for $D_3$ label the actual vectors $e_i=t^i e,f_i=t^i f$ on its two axes, $0\le i\le2$, using $Q$ also for the covector labels. The stabilizer of $q_0$ contains the constants and $U_{t+t^2}$. Its degree-three invariants vanish: the constant order-three subgroup leaves just the two all-equal-weight wedges over $\mathbf F_4$ and a flip interchanges them, so the constant fixed space is the line of $T'=\sum_{0\ne v\in k^2}v_0v_1v_2$. Under $f_0\mapsto f_0+e_1+e_2, f_1\mapsto f_1+e_2$, the difference on $T'$ has coefficient one at $e_0e_2f_2$ from $e_0f_1f_2$. Thus $c=0$. Here $H_1=e_0f_2+e_1f_1+e_2f_0$, $H_t=e_1f_2+e_2f_1$, $H_{t^2}=e_2f_2$. Testing on the defect $e_2$ gives independent nonzero outputs for $f_{1,1},f_{1,t}$, and the remaining four basis maps kill all defects. With a positive integral basis lifting $1,t,t^2$ denoted $1,x,y$, use $P_x\Theta,P_y\Theta,P_xD_y,Z_y$ of §5 for these four: $y$ admits a symmetric refinement by the annihilator test, has even norm and even trace. For the two doubled maps use $P_2\Theta$ and
\[
 \Theta D_{2x}-\operatorname{Tr}(x)E_1+E_x.
\]
The latter has fibre class zero and mixed coordinate $2f_{1,x}$ by the formula for $E_x$ in §5. It does not require a symmetric $H_x$ lift. This completes the Gorenstein free-edge extension. None of the table's entries asserts an analogous unrestricted horizontal degree-four lattice, nor does it replace the last-cut genericity hypothesis by surjectivity of linear monodromy alone.
