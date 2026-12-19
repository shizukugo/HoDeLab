# Independent review: the graph ideal, movable Mukai subspaces and quotient kernels

The independently rederived parts concern [the graph construction](../proofs/ix-semireg-seed.md). Sections 5–8 also contain additional arguments: in particular (6) is a test on an **existing** object and the prime-order quotient kernels are distinct from the graph ideal.
All K3 surfaces below are smooth, complex and projective. Cohomology and quadratic spaces are rational unless specified. Write $T_X=\mathrm{NS}(X)_{\mathbf Q}^\perp\subset H^2(X)$, $p_X=[\mathrm{pt}]$, $U=H^0\oplus H^4$, and $V_X=\widetilde H(X)$ with pairing $Q((a,x,b),(a',x',b'))=xx'-ab'-ba'$. Thus $V_X\simeq 4U\oplus\langle-1\rangle^{16}$, by the K3 lattice and the common finite-index $D_8$ in $E_8$ and the coordinate lattice. A similarity of multiplier $c$ multiplies the bilinear form by $c$.

**Verdict.** The ideal, Ext dimensions, rank-15 normalized block, Picard-rank-eight boundary and conditional full-seed implication in `ix-semireg-seed` survive the audit. Stability is not used. The integral point step admits a shorter local proof. The class transported nonlinearly is the *whole adjusted character*, not necessarily the character of an untwisted object throughout the family. The rank-15 operator has only twelve negative directions; it does not solve the Picard-one problem.

There are two extensions:

* **Mukai subspace criterion (§5).** A gluable semiregular complex with multiplier $c$ on the period suffices for every specified $c$-similarity whose source $T$ embeds in a nondegenerate rational $c$-eigenspace block of $M^\dagger M$ containing the period, provided this block has at least eight negative directions. The block need not already be in ordinary $H^2$. In particular the full test can be replaced by a rank-two defect, an Euler/Ext equality, and a binary representation test (§6). The latter does not require an ordinary full middle matrix or a vanishing third character at the seed.
* **Other actual sheaves (§7).** The universal clusters for symplectic quotients of prime order $q=2,3,5,7$ are simple rigid semiregular sheaves. They give movable Mukai blocks of signatures $(4,12),(4,8),(4,4),(4,2)$, respectively, with explicit quartic centres and exact rational embedding criteria. At $q=2$ this is different geometry, not a larger block. A single exterior correction cannot increase the negative index of the projected seeds while retaining simplicity, gluability and semiregularity (§8).

For context, the pair of graphs occurs in the cyclic limit of [rStation 86 v2, §3](https://rstation.ai/problems/hodge_conjecture/papers/86/v2); the arithmetic ranges for $2,3,5$ agree with [rStation 88 v2, Theorems A–B](https://rstation.ai/problems/hodge_conjecture/papers/88), which uses fixed loci in Hilbert schemes. Neither is needed as an input below.

## 1. What the Hochschild calculation proves

Raise the first tensor index of $v(E)=\operatorname{ch}(E)(1+p_X)(1+p_Y)$ by $Q$, obtaining $M:V_X\to V_Y$. The usual cohomological integral transform is $MJ_X$, $J_X(a,x,b)=(-a,x,-b)$. In particular $M_{\mathcal O_\Delta}=J$. Riemann–Roch gives
$$
 \chi(E,E)=\operatorname{tr}(M^\dagger M),
$$
since the Euler pairing on each surface is $-Q$. Acting on the object by independent equivalences with usual Mukai isometries $P_X,P_Y$ replaces $M$ by $P_YMP_X^{-1}$ (GRR and exterior products). Rational divisor exponentials act by the same rule. For integral transforms and convolution see [Căldăraru, §§2.1–2.4](https://arxiv.org/pdf/math/0308080#page=5).

Suppose $M$ acts nontrivially on the periods, with squared ratio $c>0$. Put $e=\dim\ker(M^\dagger M-cI)$ over $\mathbf C$. On this product one has the **equivalence**
$$
 E\text{ semiregular}\quad\Longleftrightarrow\quad
 \operatorname{ext}^2(E,E)=46-e. \tag{1}
$$
Indeed the composite of evaluation $HH^2\to\operatorname{Ext}^2$ and semiregularity $\sigma^2:\operatorname{Ext}^2\to HH_{-2}$ is cap action on the Hochschild Chern character, by [Perry, §3.2 and Lemma 4.4](https://arxiv.org/html/2004.03163v3#S4.Thmtheorem4) and [Perry, Remark 2.1 and Definition 2.4](https://arxiv.org/html/2604.00511v2#S2.SS1). Ordinary HKR sends the character to $\operatorname{ch}(E)$ by [Căldăraru, Thm. 4.5](https://arxiv.org/pdf/math/0308080#page=16). The module-compatible homology map is ordinary HKR followed by **multiplication** by $\sqrt{\mathrm{td}}$, and identifies cap action with contraction, [Calaque–Rossi–Van den Bergh, Thm. 1.4, diagram (1.8)](https://arxiv.org/pdf/0904.4890#page=7). The corresponding change of coordinates on cohomological inputs is invertible; no uncorrected bivector identification is needed.

Choose $z_i\bar z_i=p_i$ and phases with $Mz_X=\sqrt c\,z_Y$. As $M$ is real and Hodge for the Mukai structures, $M^\dagger z_Y=\sqrt c\,z_X$. Each factor contributes 22 inputs identified by their action on $z_i$ with $D_i=\langle z_i,\bar z_i\rangle^\perp$ in $V_{i,\mathbf C}$; there are no $HH^1$ cross terms. The input $x$ acts on $u\in D_i$ by $-Q(x,u)\bar z_i$ and kills $\bar z_i$. For ordinary tangents use contraction on $z_i u=0$ for $(1,1)$ classes. For the other two coordinates, multiplication by $\bar z_i$ sends $(z_i,1)$ to $(p_i,\bar z_i)$, and contraction by the normalized inverse two-form sends $(z_i,p_i)$ to $(1,\bar z_i)$. Applying these rules to the period tensor $\sqrt c(\bar z_X\otimes z_Y+z_X\otimes\bar z_Y)$ and the remaining $D_X\otimes D_Y$ term gives kernel equations
$$
 Mx=\sqrt c\,y,\qquad M^\dagger y=\sqrt c\,x.
$$
Their solution space has dimension $e-2$, so the composite has rank $44-(e-2)$. Equality with $\operatorname{ext}^2$ suffices. Conversely [Perry, Lemmas 3.6–3.7](https://arxiv.org/html/2004.03163v3#S3.Thmtheorem7) identify the dual of $\sigma^2$, under the Mukai and Serre pairings, with evaluation from $HH_2\simeq\operatorname{Ext}^{-2}(\mathrm{id},\mathrm S)=HH^2$, after trivializing the canonical bundle ($\mathrm S=[4]$). Injectivity therefore implies surjectivity of evaluation and the same equality. This does not assume evaluation and the composite have equal rank for general objects.

For a **gluable** complex ($\operatorname{Ext}^{<0}=0$), Serre duality gives $\operatorname{ext}^2=\chi-2\operatorname{ext}^0+2\operatorname{ext}^1$. Thus for simple gluable objects (1) becomes
$$
 \chi+2\operatorname{ext}^1=48-e. \tag{2}
$$
In particular the rank-882 bundle in `research/proofs/ix-fm-seed.md`, with $\chi=148$ and simplicity, cannot be semiregular. This is independent of its slope obstruction. Conversely neither product stability nor one-sided calibration as in `ix-seed-transport.md` is a hypothesis of (1).

## 2. The glued object and its integral kernel

Let $S=(u^4+f_4(x,y,z)=0)$ with smooth plane quartic, $g:u\mapsto iu$, $C=(u=0)$ and $H=[C]$. The isolated coordinate point of the ambient action is not on $S$. At $C$ choose local parameters $s,t$ with $g(s,t)=(s,it)$. Modulo $s'-s$, the two relatively prime equations $t'-t,t'-it$ generate principal ideals with intersection their product ideal. Thus $Z=\Delta\cup\Gamma_g$ is a reduced codimension-two complete intersection locally, also away from $C$. Its ideal $I$ has $I^{**}=\mathcal O$, hence $\mathcal Hom(I,I)=\mathcal O$ by restriction and extension across codimension two; in particular it is simple. It is a perfect sheaf and gluable.

For a regular pair $a,b$ the resolution has syzygy $(-b,a)$. It shows that $\mathcal Ext^1(I,\mathcal O)\to\mathcal Ext^1(I,\mathcal O_Z)$ is an isomorphism. The map $\mathcal Hom(I,\mathcal O)\to\mathcal Hom(I,\mathcal O_Z)$ is zero, since the former maps factor through the inclusion. The connecting map therefore identifies $\mathcal Ext^1(I,I)$ with the normal sheaf of $Z$. On either component the conormal comparison has diagonal entries $1$ and a unit times $t$ in the displayed equations. The inverse normal comparison extends with at most a simple pole, embedding $N_Z|_{\Gamma}$ into $N_\Gamma(C)\simeq T_S(H)$, with the graphs parametrized by their first projections. Contraction with a holomorphic two-form identifies this with $\Omega^1_S(1)$. The restricted Euler sequence has zero kernel on global sections ($H^0(\mathcal O_S)^{\oplus4}\to H^0(\mathcal O_S(1))$ is an isomorphism), and the conormal sequence uses $H^1(\mathcal O_S(-3))=0$. Thus both restrictions have zero sections. Local freeness on the reduced union implies the same for $N_Z$. Local-to-global Ext and $H^1(\mathcal O_{S\times S})=0$ give $\operatorname{Ext}^1(I,I)=0$.

It matters that the quotient in $0\to I\to I_\Delta\to\Gamma_{g*}\mathcal O_S(-H)\to0$ includes $-H$. The graph GRR identity is $v(\Gamma_{f*}L)=\Gamma_{f*}\exp(c_1L)$, since the pulled-back Todd factors cancel. Putting $B=1+g_*$ on ordinary degree two gives
$$
 v(I)=1-p_X-p_Y-B+H\otimes p_Y+p_X\otimes H-p_Xp_Y,
 \qquad M(a,x,b)=(a-b,-aH-Bx,a+Hx+b). \tag{3}
$$
Here and below a displayed middle operator in a tensor means its cup-dual tensor. As an independent Euler check, $\chi(\mathcal O_Z)=2+(2+H^2/2)=6$, and $[Z]^2=24+24+2(-4)=40$ since the mixed graph intersection is the Lefschetz number $\chi_{\rm top}(C)=-4$. Thus $\chi(I,I)=4-12+40=32$.

The quotient $\pi:S\to D=S/g^2$ is a double cover of the degree-two del Pezzo double plane, $H=\pi^*h$, $h=-K_D$. By the blowup description ([Theorem 2.1(iii)](https://arxiv.org/html/2312.14722v2#S2.Thmtheorem1)), $J=H^2(D,\mathbf Z)=I_{1,7}$ and $h=3l-\sum e_i$ is characteristic of square two. Invariant rational cohomology is pulled back by transfer. An integral invariant class is thus a divisor, and its line bundle is invariant since $\mathrm{Pic}^0(S)=0$. Rescale the lift of the involution to have square one and use the sign character to trivialize the action on the fibres along the connected ramification curve. Averaging a local frame there and using ordinary descent elsewhere gives a descended line bundle. Consequently the integral invariant lattice is $\pi^*J=J(2)$. Since $S/g=\mathbf P^2$, on this lattice $g_*$ fixes $H$ and is $-1$ on $H^\perp$. On its orthogonal fourteen-space $g_*^2=-1$ and $B^\dagger B=2I$.

On $U\oplus\mathbf QH$ the coordinate matrix of (3) in $(a,xH,b)$ is
$$
 L=\begin{pmatrix}1&0&-1\\-1&-2&0\\1&4&1\end{pmatrix},\qquad
 L^2-2I=\begin{pmatrix}-2\\1\\-2\end{pmatrix}(1,2,1).
$$
It is self-adjoint, killing $(-2,H,-2)$. It follows that $\ker M=\ker M^\dagger=D_{0,\mathbf Q}$, where the saturated integral kernel is
$$
 D_0=\{(-(h,x),\pi^*x,-(h,x)): x\in J\},\qquad
 M^\dagger M=MM^\dagger=2\operatorname{pr}_{R},\quad R=D_{0,\mathbf Q}^\perp. \tag{4}
$$
Half the form on $D_0$ is $J-h^*\otimes h^*$, even by characteristicity, negative definite by the splitting off of $h$, unimodular by $1-h^2=-1$. So $D_0\simeq E_8(-2)$. Rationally the half-form is $h^\perp\oplus\langle-2\rangle$. Adding $\langle2\rangle$ gives $I_{1,7}\oplus\langle-2\rangle\simeq\langle-1\rangle^8\oplus\langle2\rangle$ (in $\langle1,-2\rangle$ take $(1,1),(2,1)$). Cancel and scale, using $\langle2,2\rangle\simeq\langle1,1\rangle$. Thus
$$
 D_{0,\mathbf Q}\simeq\langle-1\rangle^8,\qquad R\simeq4U\oplus\langle-1\rangle^8.
$$
The Euler check, rigidity and duality give $\operatorname{ext}^2=30=46-16$, proving semiregularity.

## 3. Integral points and the actual normalized block

The following local argument avoids any need to put the entire kernel modulo two in a radical. Let $S$ have Picard rank 20, $L=U_{\mathbf Z}\oplus\mathrm{NS}(S)$. For each prime $v$ the radical of $L/vL$ has dimension at most two: $L$ is primitive with rank-two orthogonal complement in the unimodular Mukai lattice, so after reduction its radical lies in the two-dimensional perpendicular. Suppose $D\subset L_{\mathbf Q}$ is negative definite and has local Witt index $\ge3$ at all primes dividing $\det L$, and $\ell\subset D^\perp\cap L_{\mathbf Q}$ is a positive rational line with $D\oplus\ell$ rationally isotropic. Then there is a primitive integral isotropic $w\in D\oplus\ell$ of divisibility one in $L$.

Indeed, intersect a local totally isotropic three-space in $D$ with $L\otimes\mathbf Z_v$. This is saturated of rank three; its reduction cannot lie in the radical. Pick a line generated by a vector pairing to a unit. On the projective quadric of $D\oplus\ell$ approximate these finitely many lines simultaneously by a rational line. This uses only a rational parametrization by projection from a rational point and weak approximation of affine coordinates: the parametrized open is dense locally on the smooth quadric, and the unit-pairing property for primitive local representatives is open. A primitive integral generator pairs to a unit at all the bad places and automatically at the other places by unimodularity. Its projection to $\ell$ is nonzero by definiteness of $D$.

For (4), $\langle-1\rangle^8$ is split at **every** finite place: it and $4U$ have determinant one and Hasse invariant one. At the Fermat centre rank 20 is established in [Shimada–Shioda, §3, (3.1)](https://arxiv.org/html/1604.06265v3#S3) ($T_{\mathbf Z}=\langle8,8\rangle$), and isotropy after adding $\ell$ follows by Meyer. Thus the point assertion needs neither the particular discriminant 64 nor a separate Hensel calculation.

A primitive $w$ of divisibility one in $L$ has an algebraic integral companion $u$ pairing to $-1$. Replace $u$ by $u+(u^2/2)w$ to split a unimodular algebraic $U$. Its complement is the K3 lattice, with the original period and a positive rational algebraic class. Period surjectivity and the projectivity criterion give an ordinary projective K3 with that marked $H^2$. Map $w$ to its point vector; if necessary negate the output $H^2$ to preserve the orientation of the four positive directions. The resulting signed integral Hodge isometry is induced by an **untwisted** equivalence by [Huybrechts–Stellari, Thm. 0.1](https://arxiv.org/pdf/math/0411541#page=1), with both fields zero. This does not lift arbitrary rational isometries. For the lattice, periods and chambers used here and below see [Huybrechts, *Lectures on K3 Surfaces*, Ch. 1 §3, Chs. 5–6, Ch. 7 §4, Ch. 8 §2 and Ch. 14](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

More generally suppose $M$ is zero on $D_X$ and a similarity of multiplier $c$ from $R_X=D_X^\perp$ to $R_Y=D_Y^\perp$, with both $D_i$ negative. For $l\in R_X$ algebraic of norm $a>0$ find two points as above in $D_X\oplus\mathbf Ql$ and $D_Y\oplus\mathbf QMl$, with projections $\alpha l,\beta Ml$ and $\alpha,\beta>0$. If $P_X,P_Y$ are the two equivalences, the image object $F$ has rank $r=Q(w_Y,Mw_X)=c\alpha\beta a$. Put $P_i^0=e^{-c_1(F)_i/r}P_i$. The normalized map sends $p_X$ to $(-r,0,u)$ and its adjoint sends $p_Y$ to $(-r,0,t)$. Since $Mw_X=\alpha Ml$ and $M^\dagger w_Y=c\beta l$, the two planes $\langle w_X,l\rangle,\langle w_Y,Ml\rangle$ are sent by $P_i^0$ onto the two $U$'s. Both $M$ and its adjoint respect the pair of planes and their perpendiculars. The normalized tensor is therefore
$$
 e^{-c_1(F)/r}v(F)=r-tp_X-up_Y+zp_Xp_Y-\Phi,
 \qquad tu=rz=c/4. \tag{5}
$$
Indeed $2ru=c\alpha^2a$, $2rt=c^2\beta^2a$, and the plane matrix $\left(\begin{smallmatrix}t&-r\\-z&u\end{smallmatrix}\right)$ has rank one. The middle similarity acts on $P_X^0(R_X\cap l^\perp)$ and vanishes on its orthogonal complement. In (4) this has signature $(3,12)$ and negative kernel of rank seven in $H^2$; $tu=rz=1/2$ is a **rational normalization**, not an integral character. There are no mixed point-to-divisor terms, so the normalized third character vanishes. The Mukai rank is still 16.

## 4. Local deformation, including a return to an untwisted centre

Let $E$ be gluable semiregular, $B=B_X+B_Y$ a rational algebraic adjustment at the centre and $M^*$ the tensor map of $e^B v(E)$. Suppose $W\subset H^2(X)$ is nondegenerate of signature $(2,k)$ containing the period, $M^*W=W'\subset H^2(Y)$, $(M^*)^\dagger M^*|_W=cI$, and both ordinary perpendiculars contain ample classes. Then $A=M^*|_W$ is a similarity, and the perpendicular **Mukai** blocks also map into one another by adjunction. In local polarized period charts the graph
$$
 [z]\in\mathcal D(W),\qquad [z_Y]=[Az]
$$
keeps $e^B\operatorname{ch}(E)$ Hodge, as a single flat even class. Indeed the complements are Mukai $(1,1)$ and the period plus its perpendicular are preserved. The point factors in $v$ are flat. One must not impose that $B_X,B_Y$ separately remain algebraic.

For the algebraic base use smooth local Hilbert charts of high complete polarized embeddings (the extra frame directions have smooth fibres); polarized local Torelli gives submersive period maps. In a direct sum of integral polarizable weight-zero variations, with denominators cleared and Tate twists included, retain a basis of each ordinary perpendicular, the tensor of $A$ extended by zero, and the adjusted character. Apply [Cattani–Deligne–Kaplan, Thm. 1.1](https://arxiv.org/html/alg-geom/9402009v1) to the **pairs of points and Hodge tuples**, with a norm bound containing the chosen tuple. Locally a fixed tuple is a separate sheet: the reduced germ on that sheet is precisely the smooth period graph, with the frame directions. In particular one can take a smooth irreducible algebraic neighbourhood there, on which the tuple furnishes global flat sections. A projected Hodge locus without a chosen lift would not by itself provide these sections.

[Perry, Thm. 1.1](https://arxiv.org/html/2604.00511v2#S1.Thmtheorem1) applies to this smooth proper product family. It gives algebraicity of the adjusted class and, étale locally, a **twisted perfect complex**. This is the nonlinear input; (1) alone is not an unobstructedness theorem. An étale neighbourhood supplies an analytic open at the tuple. When $B=0$ take $n=1$ in [the proof, §6.2](https://arxiv.org/html/2604.00511v2#S6.SS2) for an untwisted deformation.

Here is the precise return operation for $k\ge2$. Shrink analytically to a simply connected open with a local section of the étale neighbourhood. Perry's proof uses a $\mu_n$-gerbe with central class the reduction of $nB$, in the convention of [Theorem 3.2, (3.2)–(3.3), and Remark 3.1](https://arxiv.org/html/2604.00511v2#S3.SS2). Its fibre classes are the flat reductions. Near **any** chosen period in this open, take two independent vectors spanning a negative plane in $W_\mathbf R$ perpendicular to that positive period plane. Approximate large multiples of the first and the $A$-image of the second by integral classes $b_X,b_Y$ in the two full markings. Dividing by the large scale, the two functionals on $W$ defined by $B_X+b_X$ and $A^*(B_Y+b_Y)$ tend to the two negative vectors' functionals, the second up to $c$. Their common kernel in $W$ is rational and contains positive planes arbitrarily close to the chosen one, by orthogonal projection and rational basis approximation. Choose such a rational plane. Both $n(B_i+b_i)$ are now integral of type $(1,1)$. By Kummer, the gerbe has trivial Brauer image, and both K3 surfaces have Picard rank 20.

Under the splitting of Remark 3.1 for this particular lift, Theorem 3.2 identifies the class of the ordinary fibre $E_1$ by
$$
 e^{B+b_X+b_Y}\operatorname{ch}(E_1)=\text{flat translate of }e^B\operatorname{ch}(E).
$$
Here one uses the relative rational topological $K$ section of the actual twisted object, locally constant and agreeing at the starting point, not an arbitrary splitting of its Brauer class. This argument includes rank zero. Negative Ext vanishing persists after shrinking, and $\operatorname{ext}^2$ cannot increase, by upper semicontinuity for the untwisted relative endomorphism complex. At the new split point (1)'s cap rank is unchanged by flat transport and the divisor adjustment; hence $\operatorname{ext}^2$ cannot decrease either, and the new object is semiregular. This avoids assuming a global untwisted splitting, or rigidity of every object in the moduli problem.

**Wall and target details.** If $W$ contains no integral algebraic $(-2)$-vector, $W^\perp\subset H^2$ is algebraic with positive index one and not contained in any root wall. Root walls are locally finite in the positive cone: perpendicular negative forms over a compact positive neighbourhood uniformly bound the Euclidean norms of perpendicular roots. Choose a rational positive class away from all walls, in the ample component, and use the Weyl group to make it ample. The reflections can be applied to the **object** on that factor by equivalences: [Huybrechts–Stellari, Example 1(v) and proof, first step](https://arxiv.org/pdf/math/0411541#page=4). They fix $U$ and carry the adjustment along. Do this independently on both sides.

If $j:T_S\hookrightarrow W$ is any rational isometric embedding and $\psi:T_S\to T_{S'}$ a specified $c$-similarity of Hodge structures, postcompose $j$ with a rational orthogonal transformation so its period lies inside the available open. The real group acts transitively on oriented positive planes and its rational points are dense by factoring into reflections and approximating nonisotropic vectors rationally. The resulting K3 pair has transcendental spaces exactly $jT_S$ and $AjT_S$: the orthogonal complements are rational of type $(1,1)$, and the displayed spaces have no nonzero rational $(1,1)$ vector. Both $j$ and $Aj\psi^{-1}$ are Hodge isometries on these spaces. Extend to the whole ordinary $H^2$ by Witt cancellation on the divisor parts and apply [Buskin, Thm. 1.1](https://arxiv.org/html/1510.02852v3#S1). Compose the first isometry, the transported middle class, and the transpose of the second isometry. This induces exactly $\psi$; degree and divisor projectors are algebraic by the diagonal, points and dual divisor bases. Rational rescaling handles $c\mathbf Q^{\times2}$. The density step places each given period in an actual open of algebraicity; it is not a specialization from a countable dense set.

## 5. A general movable-subspace lemma

**Theorem.** Let $E$ be a gluable semiregular perfect complex on $X\times Y$. Suppose there is a nondegenerate rational $R\subset V_X$ of signature $(a,b)$, $b\ge8$, containing the period of $X$, with $M^\dagger M|_R=cI$, $c>0$ rational, and $M$ nonzero on the period. Then every specified Hodge similarity of multiplier in $c\mathbf Q^{\times2}$ out of a $T_S$ embedding isometrically into $R$ is algebraic.

We use two elementary facts. Whenever signatures permit and the dimension difference is at least three, a rational quadratic space embeds isometrically in the larger one: split the required hyperbolic planes from the larger plus the negative of the smaller by Meyer (indefinite of dimension at least five before the last split), then cancel. For the local and global inputs see [Schulze-Pillot, Thms. 5.31, 6.1 and 7.32](https://arxiv.org/html/2008.12847v2#Ch5.Thmtheorem31). Also, every nondegenerate subspace containing the period plane of a Mukai K3 structure is Hodge, since its orthogonal complement is of type $(1,1)$.

**Proof.** Rescale the desired similarity to $c$. Choose a rational subspace $W\subset R$ containing a copy of $T_S$, of signature $(2,m)$ with $m=\max(8,\dim T_S-2)$. If necessary enlarge by negative directions in the orthogonal complement. Both $W^\perp\subset V_X$ and $(MW)^\perp\subset V_Y$ contain a rational hyperbolic plane. If $W$ is a copy of $T_S$, use Witt cancellation and the given target $T_{S'}\simeq W(c)$, where $(c)$ scales the form. In the enlargement case the perpendiculars have signature $(2,12)$ and Meyer suffices.

Choose ample $h_X,h_Y$ at the original point. In $R$ impose
$$
 x\in H^2(X),\quad x\perp h_X,\quad Mx\in H^2(Y),\quad Mx\perp h_Y.
$$
The resulting rational $V_0$ has codimension at most six in $R$ and contains the period. It is nondegenerate of positive index exactly two, being inside a polarized primitive space. Section 4 with $B=0$ gives actual untwisted deformation over a period open in $\mathcal D(V_0)$. Choose a rational positive two-plane $P$ in this open. It embeds into $W$ by the excess-dimension fact. Move $W$ by a rational isometry of $R$ using Witt extension so $P\subset W$. We do not assert this isometry comes from an equivalence. Now
$$
 J=V_0\cap W\supset P,\qquad \dim J\ge m+2-6\ge4.
$$
Fix primitive integral isotropic vectors $w_X,w_Y$ in the two Mukai perpendiculars of $W,MW$, possible by their hyperbolic planes. They need not have algebraic companions yet.

Choose independent negative directions $x,y$ in $J_\mathbf R\cap P^\perp$. In the two full unimodular Mukai lattices choose integral $u_i$ with $Q(u_i,w_i)=-1$, approximating large equal multiples of $x,My$, respectively, with bounded error. This is possible by translating the lattice of $w_i^\perp$ by one integral solution. On $J$, the rescaled equations $Q(u_X,z)=Q(u_Y,Mz)=0$ tend to the independent equations for $x,y$ up to the factor $c$. Their common kernel therefore contains a rational positive plane near $P$, still inside the chosen open. At this period $w_i,u_i$ are simultaneously algebraic of pairing $-1$, on both sides. This solves divisibility **by moving the centre**, even when the algebraic lattice at the original centre has a large radical modulo a prime. The deformed object is ordinary, gluable and semiregular as in §4.

Use §3 to move both $w_i$ to point vectors. After these actual equivalences $W,MW$ lie in the respective $p_i^\perp$. A nondegenerate subspace there projects injectively and isometrically to $H^2$ and is a graph $(0,x,f(x))$. The rational functional $f$ is represented on that ordinary subspace by a rational class $D$; it annihilates the periods, so $D$ is algebraic. Multiplication by $e^{-D}$ makes the subspace ordinary. This is an allowed adjustment even for a rank-zero object. The two ordinary blocks are now adjoint-compatible as in §4.

There may initially be roots in these blocks. In the algebraic part of $W$ at this Picard-20 centre choose a rational negative vector $d$ neither perpendicular nor parallel to any root in $W$ or inverse image of a root in $MW$. These are finite lists by negative definiteness of the algebraic parts. Then $W_1=W\cap d^\perp$ and its image contain no algebraic roots. Arrange ample perpendiculars by §4 and deform along $W_1$. In a neighbourhood of the central plane, only finitely many integral roots in **the whole $W$** or its image can be perpendicular to a varying period, since these spaces have positive index two and the plane perpendiculars are uniformly negative definite locally. None of their walls contains $\mathcal D(W_1)$, by the nonparallel choice of $d$. In a small open avoiding them, use the return operation of §4 ($m-1\ge2$) to get another ordinary gluable semiregular object with the same adjusted tensor. Now $W$ and its image have no algebraic roots. Make their perpendiculars ample and apply §4 on all of $W$. This proves the theorem. $\square$

This proof needs no initial normalized middle block, no compatibility between the two chosen ample squares, no lifting of a rational orthogonal change to an integral one, and no stability premise. In particular it applies to (4).

## 6. The full test and a weaker numerical sufficient condition

For the displayed full seed in the proposal, the adjusted tensor is $r-tp_X-up_Y+zp_Xp_Y-\Phi$, with $\Phi^\dagger\Phi=2I$ on ordinary $H^2$ and $tu+rz=-9$. The residual plane matrix $C=\left(\begin{smallmatrix}t&-r\\-z&u\end{smallmatrix}\right)$ satisfies
$$
 \operatorname{tr}C^\dagger C=2(tu+rz),\qquad
 \det(C^\dagger C-2I)=(tu+rz-2)^2-4(tu)(rz)\ge121-81=40.
$$
Hence $e=22$, $\chi=26$, and a **simple rigid gluable** complex passes (1). Its rational eigenspace is isometric to the whole K3 space. Every projective source $T$ embeds, so §5 proves the universal implication, including when the original polarization has the wrong square class. This also explains why an additional residual eigenvalue hypothesis would be redundant.

Here is a test without the block hypothesis. Suppose an **actual simple gluable** complex on a projective pair has
$$
 \operatorname{rank}(M^\dagger M-2I)\le2,
 \qquad \chi(E,E)+2\operatorname{ext}^1(E,E)=26. \tag{6}
$$
Then the kernel $R$ of that defect is nondegenerate of signature $(3,19)$, the period multiplier is two, and the complex is semiregular. Put $C_X=R^\perp\subset V_X$, a rational indefinite binary space. All the specified multiplier-two similarities with
$$
 C_X\hookrightarrow U\oplus\mathrm{NS}(S)_{\mathbf Q} \tag{7}
$$
are algebraic. One may instead use $C_Y\simeq C_X(2)$ in (7) by interchanging the factors. Consequently all sources with $\rho\ge3$ are covered; **at Picard one of degree two it suffices that $C_X$ represent $2$ or $1$**. A split $C_X$ covers all sources. This is conditional on (6), not a construction of it.

To check the signature assertion, write $e=\dim R$, $f=24-e\le2$, and $L=\operatorname{rad}R$, $k=\dim L$. The adjoint equations identify $R$ by $M$ with $\ker(MM^\dagger-2I)$, scaling by two, and identify the radicals. The maps preserve the corresponding filtrations $L\subset L^\perp\subset V$ on both sides. On $L$ and on $V/L^\perp$ the squared adjoint is $2I$. In $L^\perp/L$ the block $R/L$ is nondegenerate; the remaining spaces on both sides have the same signature and dimension $f-k$. If they are definite or zero the remaining squared-adjoint trace is nonnegative, implying $\chi\ge 2e+2k\ge44$, impossible. Thus $f=2,k=0$ and the remainder has signature $(1,1)$. The resulting $R$ is Hodge and has three positive directions, so cannot be wholly Mukai $(1,1)$, whose real positive index is two. It contains the period. Equations (1)–(2) apply, giving the assertion. Witt cancellation gives (7) exactly as the embedding $T_S\hookrightarrow R$; the rational Mukai space admits multiplier two by scaling one axis in each $U$ and applying $(x,y)\mapsto(x+y,x-y)$ to coordinate pairs. This also gives $C_Y\simeq C_X(2)$.

For Picard one of degree $d$, an indefinite binary space $C=\langle a,-aD\rangle$, $D>0$, embeds in $U\oplus\langle d\rangle$ iff it represents $d$. Indeed the necessary complement has square class $dD$; $C\oplus\langle dD\rangle$ is isotropic iff $C$ represents $-dD$ (automatic for split $C$), equivalently $d$ since $(x,y)\mapsto(Dy,x)$ scales $C$ by $-D$. Isotropy and determinant then give the required ternary space. For $\rho=2$ (7) is equivalent to $\mathrm{NS}(S)_{\mathbf Q}\oplus(-C_X)$ being isotropic, by cancelling $U$. For $\rho\ge3$ use the excess-dimension fact.

In particular, if the kernel in (6) existed with the stated binary representation property, an algebraic nonscalar $a$ on one of the quartics of `research/proofs/ix-cubic-quartics.md` would transfer by $\psi a\psi^t/2$ for a multiplier-two similarity from that quartic to the double plane. This is conjugation on $T$ and preserves nonscalarity. No such complex is exhibited by (3) or (5).

## 7. Another family of simple rigid semiregular sheaves

Let $G$ be cyclic of prime order $q=2,3,5,7$ acting symplectically on a K3 $X$. Explicit centres in $\mathbf P^3$, with diagonal action by weights modulo $q$ in coordinates $x,y,z,w$, are

|$q$|quartic equation|weights|
|---|---|---|
|2|$x^4+y^4+z^4+w^4=0$|$(1,1,0,0)$|
|3|$x^3z+y^3w+z^4+w^4=0$|$(1,2,0,0)$|
|5|$x^3y+y^3z+z^3w+w^3x=0$|$(1,2,4,3)$|
|7|$x^3y+y^3z+z^3x+w^4=0$|$(1,4,2,0)$|

The first two are smooth by their partial derivatives. For the loops in the last two, a vanishing coordinate at a critical point forces its predecessor to vanish; with all coordinates nonzero the logarithmic derivatives give an invertible cyclic linear system on the monomials (matrix $3I+$ cyclic shift). The separate $w^4$ in the last row causes no singularity. The equations are invariant and the weights sum to zero modulo $q$, so the residues are invariant. The fixed points number $n=8,6,4,3$ respectively: intersect the two fixed lines, count the two axes and four binary roots, then count the coordinate points on the last two surfaces. The same counts $n=24/(q+1)$ hold generally: the local determinant-one action has isolated fixed points with quotient of type $A_{q-1}$, and the quotient resolution has Euler number $(24+(q-1)n)/q+(q-1)n=24$.

Let $Y=G\text{-Hilb}(X)$ and $F=\mathcal O_{\mathcal Z}$ on $Y\times X$ for the universal cluster. By [Bridgeland–King–Reid, Thm. 1.2](https://arxiv.org/pdf/math/9908027#page=4), $Y$ is the crepant resolution and $F$ with its linearization gives an equivalence to $D^G(X)$. The canonical form descends and extends; irregularity is zero by pullback of one-forms on the free locus and extension across finitely many points, so $Y$ is K3. Forgetting the linearization gives the ordinary functor $\mathcal F$ with kernel $F$. Its right adjoint is induction followed by the inverse equivalence. Hence the convolution kernel of $\mathcal F\mathcal F^R$ is
$$
 \bigoplus_{g\in G}\mathcal O_{\Gamma_g}.
$$
This is a kernel identity: before forgetting, the evaluation with the inverse equivalence is the equivariant identity by adjunction. Its cone acts as zero and is zero, as can be tested by induced skyscrapers and derived fibres. Forgetting after induction is the displayed sum. Kernel adjunction (compose with the counit, invert using the unit) gives
$$
 \operatorname{Ext}^*(F,F)=\bigoplus_{g\in G}\operatorname{Ext}^*(\mathcal O_{\Gamma_g},\mathcal O_\Delta).
$$
The identity summand has dimensions $(1,0,22,0,1)$ by HKR. Every nonidentity graph meets the diagonal transversely at the $n$ fixed points, giving $n$ copies of the ground field in degree two by the local Koszul complex. Thus $F$ is simple, rigid, gluable and $\operatorname{ext}^2=22+(q-1)n$.

Write $M:V_Y\to V_X$ for the tensor map of $F$. The usual transform is $MJ_Y$, and its right adjoint has the adjoint cohomological map by duality and GRR. Consequently
$$
 MM^\dagger=\sum_g g_*=q\operatorname{pr}_{R_X},\qquad R_X=V_X^G.
$$
The image of $M$ is invariant by the linearization, so equals $R_X$. This space is nondegenerate of dimension $r=(24+(q-1)n)/q=2n$ by Lefschetz and signature $(4,r-4)$ by the periods, invariant ample class and $U$. Hence $M^\dagger M=q\operatorname{pr}_{R_Y}$ with $R_Y=M^\dagger R_X$, and $22+(q-1)n=46-r$. Formula (1) proves semiregularity of the **ordinary** sheaf. This argument is not a claim that equivariant semiregularity alone implies ordinary semiregularity.

The rational kernel $D_Y=\ker M$ is isometric to $A_{q-1}(-1)^n$. Indeed the middle map kills the exceptional curves, by support over the fixed points, and $M p_Y=-q p_X$ since the cluster length is $q$. For each exceptional class its image has at most a point component, which can be cancelled by adding a multiple of $p_Y$ without changing the pairing. These classes already account for $24-r=(q-1)n$ dimensions. Since the rational Mukai space admits multiplier $q$ (on each negative coordinate four-space use quaternion multiplication by a quaternion of norm $q$, and scale one axis of each $U$), $D_X=R_X^\perp\simeq D_Y(q)$ by cancellation. In fact both kernels have the same rational form $D_q$:
$$
\begin{array}{c|c|c|c}
 q&\operatorname{sig}R_X&D_q&k=\dim D_q\\\hline
 2&(4,12)&\langle-1\rangle^8&8\\
 3&(4,8)&\langle-1\rangle^{10}\oplus\langle-3\rangle^2&12\\
 5&(4,4)&\langle-1\rangle^{16}&16\\
 7&(4,2)&\langle-1\rangle^{17}\oplus\langle-7\rangle&18
\end{array}
$$
For $3$, use $A_2\simeq\langle2,6\rangle$ and pair equal entries. Four equal positive coefficients can be replaced by four ones by the four-square identity, also proving the $5$ row after diagonalization. For $7$, add $\langle-7\rangle^3$ to $A_6(-1)^3$ to obtain $\langle-1\rangle^{21}$, and cancel using $\langle-7\rangle^4\simeq\langle-1\rangle^4$. The same identities verify $D_q(q)\simeq D_q$ in every row.

**Reaching the full embedding range, including the small blocks.** For $2,3$ use §5 on the transpose, with $R_X$ as source. For completeness the following direct construction works for all four rows and also produces normalized blocks of (5). Suppose $T_S\hookrightarrow R_X$. Its perpendicular there has positive index two, so contains a rational positive plane of some form $\langle a,b\rangle$. Let $N=M^\dagger:V_X\to V_Y$ be the tensor map of the transposed sheaf. Choose an invariant ample class $h$ pulled back from an ample class on $X/G$. On
$$
 V_0=R_X\cap H^2(X)\cap h^\perp,\qquad \operatorname{sig}V_0=(2,r-5),
$$
$N$ takes values in ordinary $H^2(Y)$. Indeed rank and first class vanish for a codimension-two cluster sheaf. On $X$ off the fixed points the transpose is a graph and its third character vanishes there by GRR ($c_1(T_Y)=0$). Restriction is injective on $H^2(X)\otimes H^4(Y)$, so this component vanishes globally. The image of $V_0$ is perpendicular to the exceptional curves and to the quotient polarization pulled back to $Y$: the ordinary middle map of $M$ pulls the latter class back to $h$ off finitely many points, hence on $X$. An ample class in their span is obtained by adding a small rational exceptional combination positive on each contracted curve to the pulled-back polarization. Such a combination exists by the invertible negative exceptional matrix and is relatively ample by the fibre criterion. Section 4 now gives ordinary deformation along an open of $\mathcal D(V_0)$.

Take $l\in U_X$ of norm $a$. In $R_X\cap l^\perp$ choose rational $m$ of norm $b$ so that $V_0\cap m^\perp$ has a positive plane in this open. To see existence, $R_X\cap l^\perp$ has signature $(3,r-4)$ and contains a vector of norm $b$ by the excess-dimension argument. Rational points are dense on its norm quadric by reflections. Approximate the positive rescaling to norm $b$ of $h+\epsilon d$, where $d$ is a nonzero negative vector in $V_{0,\mathbf R}$ orthogonal to the original period plane ($r\ge6$). The projection to $V_0$ remains negative and the positive plane can be kept nearby by projection. Choose a rational positive plane there. This furnishes a Picard-20 centre where $l,m,Nl,Nm$ are algebraic. The rational kernels stay algebraic by orthogonality to the moving periods.

Apply §3 on each side with $D_X\oplus\mathbf Ql$ and $D_Y\oplus\mathbf QNl$. The local Witt-index hypothesis holds for $2$ as proved there, and for $3,5,7$ by dimension and the local anisotropic bound four. Meyer gives rational isotropy. After moving the two points and normalizing, (5) gives a rank-$(r-1)$ ordinary block of signature $(3,r-4)$. To get ample perpendiculars keep the two equivalences fixed and vary $m$ of norm $b$ in the algebraic part of $R_X\cap l^\perp$ of signature $(1,r-4)$. The two ordinary images of this algebraic space are fixed hyperbolic spaces, and the two maps onto them are an isometry and a similarity. Roots in either cut locally finitely many proper walls on its positive cone. Choose rational $m$ off both wall systems by density on the norm quadric. Then the images of $W=R_X\cap\langle l,m\rangle^\perp$ and $NW$ contain no algebraic roots. Witt extension applied to the original chosen binary form puts a copy of $T_S$ in $W$. Apply §4. This realizes the full asserted range without a claim of semiregularity for any abstract projector.

**Exact arithmetic.** In all four rows the embedding of $T_S$ in $R_X$ is equivalent by cancellation to
$$
 D_q\hookrightarrow U\oplus N_S,\qquad N_S=\mathrm{NS}(S)_{\mathbf Q}.
$$
It is impossible for $\rho<k$ by negative index, automatic for $\rho\ge k+1$ by the three-extra-dimensions lemma, and at $\rho=k$ equivalent to
$$
 c_v(N_S)=c_v(D_q)\quad\text{at each finite prime }v\text{ where }\det N_S\det D_q\in\mathbf Q_v^{\times2}. \tag{8}
$$
Here determinants are unsigned Gram determinants modulo squares, and $c_v(\langle a_i\rangle)=\prod_{i<j}(a_i,a_j)_v$. Indeed $N_S\oplus(-D_q)$ must have Witt index at least $k-1$. Split $k-2$ hyperbolic planes by Meyer. The remaining four-form has signature $(3,1)$ and determinant $\det N_S\det D_q$ since $k$ is even. Over a finite completion a nonsquare-determinant four-form is isotropic; for square determinant isotropy is equivalent to hyperbolicity, hence to $N_S\simeq D_q$ locally by cancellation. The local classification and Hasse–Minkowski give (8). For $q=2$ this is precisely the reviewed condition, since $c_v(D_2)=1$. This is a boundary for these spaces, not a necessary condition for algebraicity by other means.

As a check, $N_+=\langle2\rangle\oplus\langle-2\rangle^6\oplus\langle-10\rangle$ and $N_-=\langle2\rangle\oplus\langle-2\rangle^4\oplus\langle-10\rangle\oplus\langle-6\rangle^2$ have determinant class $-5$. For $N_+$ the bad primes $2,5$ see a nonsquare; elsewhere the entries are odd-place units. For $N_-$, $-5$ is square at 3 while the two $-6$ entries contribute $(-6,-1)_3=-1$ and the crossed terms cancel. Both embed primitively in the K3 lattice: put $(2,-2,-10)$ or $(2,-6,-6)$ one per $U$ as $e+(n/2)f$; put three disjoint coordinate-pair roots in the first $E_8(-1)$ and in the second use two such roots, respectively a root on $(1,2)$ and $(0,0,3,1,0,0,0,0)$. The unused coordinates exclude half-integral points and the integer spans are saturated by unit minors. A generic orthogonal period gives these Néron–Severi lattices. Partners of multiplier two exist at the level of periods by the ordinary rational K3 similitude and period surjectivity, independently of the mixed cycle question.

## 8. Why one exterior correction does not increase the negative index here

This test allows arbitrary extension maps or complexes, and does not appeal to stability. Suppose $M$ is a projected similarity as in (4) or §7, with multiplier $c$, rank $r$, negative kernels $D_X,D_Y$, and $cr=48-r$. On the same pair consider any actual **simple gluable semiregular** object with tensor
$$
 M'=M+u\otimes v^*,\qquad v^*(x)=Q(v,x),
$$
where $u,v$ are algebraic Mukai classes (rational coefficients and signs allowed). Its period multiplier is unchanged. The negative index of $\ker(M'^\dagger M'-cI)$ cannot exceed that of $R_X=D_X^\perp$.

Discard a zero correction. Write $v=v_R+v_D$, $u=u_R+u_D$, $w=M^\dagger u$, and for a kernel vector $x$ set $\lambda=Q(v,x)$, $\mu=Q(w,x)$. The equation is
$$
 -c x_D+\lambda w+(\mu+u^2\lambda)v=0. \tag{9}
$$
If $v_R,w$ are independent then $x_D=0$. If just one vanishes, say $w=0$, $u$ is strictly negative, and the $R$-part forces $\lambda=0$, hence $x_D=0$. The other case follows by transposition, since $M'$ identifies the two nonzero-$c$ eigenspaces up to a positive scale. If both vanish, a new direction requires $u^2v^2=c$, increasing $\chi$ by $c$ while $e$ increases by one, contrary to (2).

It remains that $w=a v_R\ne0$. Let $s=Q(v_R,x_R)$. Equation (9) becomes
$$
 x_D=-a\lambda v_D/c,\qquad s=(1+a v_D^2/c)\lambda,
 \qquad (2a+u^2+a^2v_D^2/c)\lambda=0.
$$
Unless the last coefficient vanishes the eigenspace is inside $R_X$. If it vanishes, the first two equations give dimension $r$ (also when the factor multiplying $\lambda$ in the second equation vanishes). Using $u_R^2=a^2 v_R^2/c$, one finds
$$
 \chi'-\chi=2a v_R^2+u^2v^2=v_D^2u_D^2\ge0.
$$
By (2) the difference must be nonpositive. Thus $v_D=0$ or $u_D=0$. In the first case (9) gives $x_D=0$, and in the second use the same argument for the adjoint. This proves the test. In particular, merely attaching one exterior-product term to either concrete multiplier-two seed cannot raise twelve negative directions to thirteen under these hypotheses. The test does not rule out multiple corrections, different objects, or other deformation mechanisms.

**Scope.** The positive geometry here produces mixed algebraic similarities within the stated rational ranges. Neither the graph ideal nor a quotient sheaf has the nineteen negative directions required by a Picard-one transcendental space of rank 21. The weakened test (6)–(7) remains a sufficient criterion on an actual object, not a proof of the missing double-plane correspondence.
