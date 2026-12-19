# VB · Loss of a singularity on special parameter spaces

**Result for review.** A change of parameters can lose a nonzero primitive restriction as a rational normal-function singularity only over a **divisor of detecting parameters**. This holds with singular total incidence, including nonisolated and nonreduced special members. For a large but completely arbitrary linear system we identify all such divisors: they are hyperplanes cutting out fixed detecting subvarieties. There is a second obstruction on a fourfold: **no** linear system of codimension $O(d^2)$ meeting the smooth locus can split the global invariant rationally, even when it loses local singularities. This last assertion uses a uniform bound on simultaneous contact of two possibly singular surfaces with a smooth divisor. It is not a bound on orders of torsion or on numbers of nodes.

These are obstructions, not a proof of nonemptiness. No algebraic representative is assumed. The examples and the conditional description of the optimal cost of *losing* a singularity do not provide the first detecting point.

## Setup

Let $X$ be smooth connected complex projective of dimension $2n$, $n\ge2$, $A$ very ample, $h=c_1(A)$, $P_d=\mathbf P H^0(X,A^d)$ (lines), $N_d=\dim P_d$, $U_d$ the open of smooth divisors. Work over $\mathbf Q$. Put
$$
P_X=\ker(h:H^{2n}(X)\to H^{2n+2}(X)),\qquad
Z_d(\alpha)=\{t:\alpha|_{D_t}\ne0\},\qquad \alpha\in P_X.
$$
Restrictions are in ordinary cohomology of the underlying spaces. They vanish on smooth sections by weak Lefschetz and duality. Their nonvanishing locus is Zariski closed: it is the nonzero-germ locus of a section of the constructible higher direct image under the proper universal incidence projection, hence constructible and classically closed. A proper surjection to a projective subvariety preserves nonvanishing of the restriction of an ambient class. Indeed the class is detected on the resolutions of the components by strictness of weights; over each such resolution one can take a smooth projective generically finite cover dominating it by base change, cutting and resolving, and pullback to this cover is injective by trace. See [Voisin, *Hodge and generalized Hodge conjectures, coniveau and algebraic cycles*, Thm. 4.4](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/JOMP_V01N01P02Paper.pdf#page=25) and [F6](../foundations/scope.md). In particular a product of equations detects iff one factor detects.

For a map $f:S\to P_d$ from a smooth connected quasi-projective variety of dimension $m>0$, assume $S^o=f^{-1}U_d\ne\varnothing$. Write $p:W\to S$, $q:W\to X$ for the pulled-back incidence and $j:S^o\hookrightarrow S$. Set $\mathcal H=R^{2n-1}p^o_*\mathbf Q$ on $S^o$. The smooth-family Leray class
$$
\ell_f(\alpha)\in H^1(S^o,\mathcal H)
$$
is the $(1,2n-1)$ piece of $q^*\alpha$; the $(0,2n)$ piece vanishes. Write $\Sigma_f$ for the nonzero-germ locus of this class in $R^1j_*\mathcal H$. This is constructible and closed as above. For a rational Hodge input, after the Tate twist and clearing denominators, these are the underlying global class and rational singularity locus of the pulled-back admissible normal function, independent of the constant ambiguity. See [BFNP, §§1–2, 6](https://www.math.umd.edu/~pbrosnan/Papers/gg-current.pdf#page=2), [Schnell, §1](https://arxiv.org/html/0904.0235v2#S1) and [NF1](iv-normal.md). The arguments with $\ell_f$ itself do not require Hodge type.

## VB1 · Divisorial loss, including a singular total space

Write $Z_f=f^{-1}Z_d(\alpha)$, and $Z_f^{[1]}$ for the union of its codimension-one components, with the empty union allowed. Then
$$
\boxed{\quad Z_f=\Sigma_f\ \cup\ Z_f^{[1]},\qquad \operatorname{codim}_S\Sigma_f\ge2.\quad} \tag{1}
$$
There is no disjointness assertion. In addition, if $\ell_f(\alpha)=0$ and $Z_f^{[1]}$ is empty, then
$$
q^*\alpha=0\quad\text{on } W_{\rm reg}. \tag{2}
$$
Here the regular locus is that of the **total space**, not just the inverse image of $S^o$. This distinction will matter.

**Proof.** Use the primitive-filtration argument of [de Cataldo–Migliorini, §§2–3, especially Lemma 3.1, (3.3)–(3.5) and Prop. 3.6](https://www.math.stonybrook.edu/~mde/MyPublishedPapers/SingularitiesOfPrimitiveClasses.pdf#page=4), but with the intersection complex of the *changed* incidence. The details of that change and of the divisor term follow.

The incidence is a hypersurface of dimension $a=m+2n-1$ in $X\times S$. All fibers have dimension $2n-1$, so there are no vertical components; a general fiber is smooth connected, hence the total space is irreducible and generically reduced, and a hypersurface has no embedded components here. Write $IC_W$ in perverse normalization. Map the ordinary class to
$$
b\in IH^{2n}(W)=\mathbb H^{1-m}(S,K),\qquad K=Rp_*IC_W,
$$
using $\mathbf Q_W[a]\to IC_W$ (constants into its lowest cohomology sheaf, then the truncation map). Its stalk image $b_s\in\mathcal H^{1-m}(K)_s$ is zero **iff** $\alpha|_{D_{f(s)}}=0$. One direction is proper base change and functoriality. For the other take a projective resolution $\rho:M\to W$. By decomposition there is a summand inclusion $IC_W\to R\rho_*\mathbf Q_M[a]$ equal to the identity on the smooth dense open where $\rho$ is an isomorphism. Its composite from constants is the ordinary unit: the morphism group from $\mathbf Q_W[a]$ to $R\rho_*\mathbf Q_M[a]$ is $H^0(M)=\mathbf Q$ and the restriction fixes the scalar. Thus $b_s$ maps to the ordinary pullback on $M_s$, which detects nonzero ambient restrictions by the proper-surjection observation. This does **not** identify the restriction of $IC_W$ with the intersection complex of the fiber.

Use [the decomposition theorem and relative hard Lefschetz, de Cataldo–Migliorini, Thms. 1.6.1, 1.6.3](https://arxiv.org/html/0712.0349v2#S1.SS6) for $p$. The class $q^*h$ is relatively ample. Equivalently, add a very ample class from $S$ to get a hyperplane class on $W$; a class from the base acts trivially on the maps between perverse cohomology sheaves two indices apart, as it vanishes locally on the base. In both global and stalk degree $1-m$, a summand $IC_T(\mathcal L)[-i]$ with $\operatorname{codim}_S T=c$ contributes in **unshifted** degree
$$1-c-i.$$
Negative unshifted degrees vanish. For $i=1$ only $c=0$ is possible and the contribution is degree zero, determined on the smooth dense open. It is zero for our class by vanishing on smooth fibers. Thus $b,b_s$ are in perverse filtration $\le0$.

For either class, nonvanishing is detected by its **whole** grade zero. Indeed, if its highest nonzero graded component had index $i<0$, taking the $(-i)$-th power of cup with $q^*h$ would map that component isomorphically to the corresponding grade $-i$ in the higher total degree. This follows on applying hypercohomology or stalk cohomology to the relative hard Lefschetz isomorphism: the filtrations split by decomposition, and the induced maps on grades are those of perverse cohomology. But $h\alpha=0$ already kills the class under one cup, since the map from ordinary to intersection cohomology is compatible with the ordinary cohomology action.

At $i=0$ there are just two possibilities:

* $c=0$: the unshifted degree-one class for $IC_S(\mathcal H)$. Globally and locally the maps to $H^1(S^o,\mathcal H)$ and $(R^1j_*\mathcal H)_s$ are injective by [BFNP, Lemma 2.3](https://www.math.umd.edu/~pbrosnan/Papers/gg-current.pdf#page=5). The images are precisely $\ell_f(\alpha)$ and its germs. Indeed over the smooth open the perverse filtration is the shifted Leray filtration, with perverse index $i$ corresponding to $R^{2n-1+i}p^o_*$. Restricting a decomposition to that open, also inside each shrinking neighborhood, gives the stated edge maps for a class with zero fiber term. The strict support condition for $\mathcal H^{1-m}(IC_S(\mathcal H))$ puts the nonzero germs in codimension at least two.
* $c=1$: unshifted degree zero on a divisor $T$. A nonzero global section or a nonzero germ here is nonzero on an open part of the dense smooth stratum of $T$: the lowest cohomology sheaf of an intersection complex embeds in the ordinary direct image from that stratum. For a germ, restrict the same decomposition and class to a neighborhood; the section remains the component of the nearby stalk classes. Hence $b_s$ is nonzero on a dense subset of $T$, forcing $T\subset Z_f$ by closedness. This also explains why it is the detecting divisor, not just some component of the discriminant, that matters.

Consequently a nonzero $b_s$ outside the indicated divisors gives a nonzero singularity, and a nonzero singularity forces $b_s\ne0$. This proves (1). Globally, in the hypotheses of (2) both grade-zero terms vanish, so $b=0$; on the regular locus the map to intersection cohomology is ordinary restriction. This proves (2). It would not suffice to apply relative hard Lefschetz to the pullback of $h$ on an arbitrary resolution: there it need not be relatively ample.

**A first-degree consequence.** If $d>1$ is the first detecting degree, $Z_d$ is disjoint from the projective multiplication image of $P_1\times P_{d-1}$, of dimension $N_1+N_{d-1}$ (a divisor has finitely many effective subdivisors). Thus $\dim Z_d\le N_d-N_1-N_{d-1}-1$. By (1), on **every** quasi-finite parameter map as above with
$$\dim S\ge N_d-N_1-N_{d-1}+1,$$
all detecting points survive as singularities. There is no general-position assumption. On a fourfold this dimension threshold is $\frac16(\int_X h^4)d^3+O_X(d^2)$. The dimension count alone, as in [L1](detecting-families.md), would not show that the singularity survives the change of parameters.

## VB2 · All divisorial losses in a large linear system are fixed bases

Let $L=\mathbf P(V)\subset P_d$ meet $U_d$, with codimension $c$. Put $B_j(u)=\binom{u+j}{j}$ for $u\ge0$, zero otherwise, $b=2n+1$, and
$$F_E(d)=B_{n+1}(d)-B_{n+1}(d-E).$$
Suppose
$$c+b(d+1)<B_{n+1}(d). \tag{3}$$
For an integral $n$-fold $Y\subset X$, put $w(Y)=\operatorname{rank}(V\to H^0(Y,A^d))$, and let $L(Y)$ be the subsystem containing $Y$. Call $Y$ detecting if $\int_Y\alpha\ne0$. Then:

1. The list $\mathcal F$ of **all** integral $n$-folds with $w(Y)\le b$ is finite. Its sum of degrees $E$ satisfies $E\le d$ and $F_E(d)\le c+b|\mathcal F|$.
2. The divisorial components of $L\cap Z_d$ are precisely the distinct hyperplanes $L(Y)$ for **detecting** $Y\in\mathcal F$ with $w(Y)=1$.
3. Off those hyperplanes, the restricted rational singularity locus is exactly $L\cap Z_d$. On a dense open of each of those hyperplanes the restricted singularity is zero. For the full system a detecting point is a nonzero singularity under (3), by taking $c=0$ in the argument.

**Proof of the list bound.** A reduced union of integral $n$-folds of total degree $e$ imposes at least $F_e(d)$ conditions in the full system. Indeed a general linear projection to $\mathbf P^{n+1}$ is finite birational on each component and separates the images. For a general point of one component the cones of secants to all components have dimension at most $n+1$, so a general projection center misses them; finiteness follows from ampleness of the pulled-back hyperplane. The image is a hypersurface of degree $e$, giving the bound already on polynomial sections. For a component of dimension $\ge n+1$ one has at least $B_{n+1}(d)$ conditions by dominant projection. See also [N1](sparse-support.md). For $r$ distinct members of the list, of total degree $e$, we therefore have
$$F_e(d)\le c+br.$$
If a finite list first reaches degree $\ge d+1$ on adding its last term then $r\le d+1$, contradicting (3). This gives finiteness and the bound. In particular $E=O_{n,C}(1)$ if $c\le C d^n$ for fixed $C$ and $d$ is large: $F_E(d)$ is a sum of the first $E$ entries of the decreasing list $B_n(d),\ldots,B_n(0)$, whose average is $B_{n+1}(d)/(d+1)$.

**The fixed-base fact used below.** For a linear system $M=\mathbf P(V')$ of dimension $r\ge1$ with reduced base $B$ of dimension $\le n$, if every member detects then some integral $n$-dimensional component of $B$ detects. Here is the argument of [B1](linear-base.md) in this range. Resolve the reduced incidence over $M$, with projections $u$ to $X$ and $v$ to $M$. Off $B$ it is the projective bundle of lines in the evaluation kernel of rank $r$. Thus, writing $\xi=v^*c_1(\mathcal O_M(1))$ and $H=u^*(dh)$, the class $\sum_{i=0}^r(-1)^i H^i\xi^{r-i}$ is supported over $B$ by the projective bundle relation. If $\alpha|_B=0$, multiplication by $u^*\alpha$ kills it (cup product with supports, or a retracting neighborhood). Primitivity leaves $u^*\alpha\,\xi^r=0$. On a general smooth resolution fiber a nonzero restriction of $u^*\alpha$ would have a monodromy-invariant dual test class: the invariant cohomology is a sub-Hodge structure, nondegenerate for a flat polarization from a relative ample class, and Poincaré duality identifies the dual. By the [global invariant cycle theorem, Voisin, Thms. 5.10–5.11](https://www.cmls.polytechnique.fr/perso/voisin/Articlesweb/hodgeloci.pdf) the test lifts to the total resolution, contradicting the displayed vanishing by integration over a regular fiber. But that fiber surjects onto the member, so it detects whenever the member does. Finally the top homology of $B$ is generated by the $n$-dimensional components. This proof does not suppose the general member smooth.

**The singular-point argument.** Let $T$ be an irreducible divisor in $L\cap Z_d$, of codimension one in $L$. It is a component of the proper closed discriminant in $L$. Choose $t$ general on it, on no other component, and take **any** singular point $x$ of $D_t$. The entire linear system
$$M_x=\mathbf P\ker(V\longrightarrow J^1_x A^d)$$
through $t$ is in the discriminant and hence in $T$ by irreducibility. Its codimension in $L$ is at most $b$. It has positive dimension by (3) and $h^0(X,A^d)\ge B_{2n}(d)$. Its base has dimension at most $n$ by the preceding projection bound and $c+b<B_{n+1}(d)$. The fixed-base fact gives a detecting $Y$ in this base. Now $w(Y)\le b$, since all of $M_x$ vanishes on $Y$. As $t$ varies, only the finite list in part 1 can occur. Thus $T$ is contained in a single $L(Y)$ for such a detecting $Y$. This subsystem is proper since a smooth member cannot contain it as a subvariety $Y$. Therefore $T=L(Y)$ and $w(Y)=1$. Conversely every rank-one restriction with detecting $Y$ gives a hyperplane in $Z_d$. Part 3 follows from (1); in the full system the restriction rank is at least $B_n(d)>1$.

The argument uses neither deformations of an individual singularity nor a classification of small Noether–Lefschetz loci. In particular a hypersurface of exceptional parameters with worse-than-nodal general member cannot avoid the conclusion by having a moving positive-dimensional singular set.

## VB3 · A sharp cost for special slices, in the opposite direction from a general slice

In the range (3), to lose even one detecting point on passing to $L$ one needs
$$c\ge B_n(d)-1. \tag{4}$$
Indeed a hyperplane in $L$ containing a detecting $Y$ costs at least $F_{\deg Y}(d)\ge B_n(d)$ in $P_d$. For large $d$, equality forces a linear $\mathbf P^n$ and forces $V$ to consist of **all** equations through it plus one independent equation. Conversely, given a detecting plane, take that system with the extra equation smooth. It has the stated codimension; on a general point of its hyperplane of equations through the plane the singularity is lost by VB2. For example on the smooth $Q^4$ the difference of the two ruling classes pairs nontrivially with a ruling plane, as in [G1](../counterexamples/quadric-and-grid.md). This proves sharpness on the two target ranks, not existence of a plane on every target.

More generally, if $\dim\operatorname{Bs} L<n-1$, **every** detecting point survives throughout (3): a rank-one restriction to $Y$ forces the zero divisor of one nonzero section of $A^d|_Y$ into the base. In dimension four this covers arbitrary finite-base and base-point-free systems up to codimension $\binom{d+3}{3}-5(d+1)-1$. Any failure on another system in that range exhibits a fixed surface in a hyperplane subsystem. To obtain a sufficient list of candidates for **divisorial loss**, look at the bases of first-jet kernels along divisorial discriminant components and test rank one and the actual pairing. This need not recover the whole list $\mathcal F$ of VB2.

There is also an asymptotic exact cost conditional on the existence of a detecting $n$-fold. Let $s$ be its minimum possible degree, and $P_{\min}$ the eventually smallest Hilbert polynomial of integral detecting $n$-folds of degree $s$. Then the minimum codimension of a linear $L$ meeting $U_d$ on which **some** detecting point is lost is
$$P_{\min}(d)-1\qquad(d\gg_{X,A,\alpha}1).$$
For the upper bound take all equations through a minimizer plus one smooth equation. For the lower bound it now suffices to consider $c=O(d^n)$, so VB2 bounds the degree of the fixed detecting $Y$. In bounded degree there are finitely many Hilbert polynomials and a uniform threshold for restriction surjectivity and Hilbert-polynomial evaluation, by boundedness, the Hilbert scheme and relative Serre vanishing ([D-H](../lemmas/transport.md)). The leading coefficient is $\deg Y/n!$, so the stated polynomial is minimal for large $d$. If there is no detecting $n$-fold, VB2 prohibits losses in (3), not necessarily detections in higher dimension. This cost concerns passage to an exceptional system *through* a point, not the dimension of a general system required to *hit* the locus.

## VB4 · Two bounded surfaces cannot both have unbounded contact along one curve

For the rest of the proof $\dim X=4$. The following fact about **formal cycles**, not cohomology classes, will prevent cancellation in a global splitting argument.

Fix $B\ge1$. For $d\gg_{X,A,B}1$, every smooth $D=(g=0)\in P_d$ and all distinct integral surfaces $Y_i$ with $\sum_i\deg Y_i\le B$ have the following property:
$$
\sum_i a_i[D\cap Y_i]=0\quad\text{as a rational one-cycle on }D
\quad\Longrightarrow\quad a_i=0\ \text{for all }i. \tag{5}
$$
Multiplicities are Cartier intersection multiplicities. The assertion would be false with cohomological equality in place of equality of cycles. None of the surfaces lies in $D$ for $d>B$: an integral surface in the smooth threefold $D$ is a divisor, with integral cohomology class restricted from $H^2(X,\mathbf Z)$ by weak Lefschetz, hence degree divisible by $d$.

**Contact bound.** For two such distinct surfaces $Y,Z$ and an integral curve $C\subset Y\cap Z$ put $m_Y=\operatorname{mult}_C(D|_Y)$, and similarly $m_Z$. We prove $\min(m_Y,m_Z)\le Q_B$ uniformly for $d$ large. Only curves contained in $D$ need consideration.

At the generic point of $C$ let $R=\mathcal O_{X,\eta_C}$, a regular local ring of dimension three with maximal ideal $\mathfrak m$, and let $I_Y,I_Z$ denote the two primes there. Choose a polynomial of degree at most $\deg Z$ vanishing on $Z$ but not on $Y$ by linear projection separating a point of $Y\setminus Z$ (as in [N1](sparse-support.md)). Its intersection with $Y$ has degree at most $B^2$. In particular
$$\operatorname{length}R/(I_Y+I_Z)\le B^2.$$
On the normalization of $Y$, let $P$ range over the prime curves over $C$, with valuations $v_P$ and residue degrees $f_P$. Then $m_Y=\sum_P f_P v_P(g)$ using a local trivialization, by [the finite birational order formula, Stacks 02MJ](https://stacks.math.columbia.edu/tag/02MJ). The same computation on the separating equation shows $\sum f_P\le B^2$ and $1\le w_P:=v_P(\mathfrak m)\le B^2$, where elements vanishing identically have infinite value. The analogous bounds hold over $Z$.

Set $l=B^4+1$ for integer $B$ (round $B$ up if needed). For any branches $P$ over $Y$, $Q$ over $Z$ let $J_P=\{u\in R:v_P(u)\ge l\}$ and similarly $J_Q$. The image of $J_P\cap J_Q$ in $\mathfrak m/\mathfrak m^2$ has dimension at most one. Otherwise take two elements with independent linear parts. Their quotient ring, meaning $R$ modulo the two elements, is a discrete valuation ring. Both ideals descend to this ring and hence are nested. But $\operatorname{length} R/J_P\ge\lceil l/w_P\rceil>B^2$ by taking powers of an element of valuation $w_P$ (its last power of valuation $<l$ is still nonzero), and likewise for $J_Q$. Thus the quotient by their sum has length $>B^2$, although the sum contains $I_Y+I_Z$. This proves the dimension bound.

**Uniformity of the gradient test.** On $X$ use the ideal sheaf
$$
\mathcal J=\ker\left(\mathcal O_X\longrightarrow
 (\pi_Y)_*(\mathcal O_{\bar Y}/\mathcal I_P^l)\ \oplus\
 (\pi_Z)_*(\mathcal O_{\bar Z}/\mathcal I_Q^l)\right),
$$
where the finite maps are from the normalizations to $X$, and the ideals are those of the reduced marked curves. Its stalk at $\eta_C$ is $J_P\cap J_Q$; ordinary powers suffice there. It is contained in $\mathcal I_C$. For the argument it suffices that the finite models be normal over the generic point of $C$. There is a fixed $r=r(X,A,B)$ so that for every tuple one can use such models with $\mathcal J\otimes A^r$ generated by global sections.

Here are details to justify uniformity, including singular $Y,Z$. The triples $(Y,Z,C)$ range over a finite-type parameter space: $\deg C\le B^2$ by the separating equation; use [Rossi–Trung–Valla, Thm. 3.4](https://arxiv.org/pdf/math/0407398) and the [projective Hilbert scheme, Nitsure, Thm. 5.1](https://arxiv.org/html/math/0504590v1) with the incidence conditions and integral loci. On each irreducible piece take finite normalizations on the geometric generic fiber and mark all reduced curve components over the indicated curve. These finitely presented data descend to a finite extension of the function field. Spread out after this extension and shrink to a dense open. The maps can be kept finite birational on integral fibers: spread their finite algebras and isomorphism opens, retaining density there. The models can be kept smooth outside finitely many points on each surface fiber, since this is true generically and the relative nonsmooth locus is closed with upper semicontinuous fiber dimension for the projective families. Thus over the generic point of each marked curve the models are indeed the normalizations. Keep the marked curves integral and accounting for all components dominating $C$ by shrinking: the complement of their union in the inverse image has generic fiber of dimension at most zero, so contributes no curve on the chosen open. These uses of generic spreading are as in [Stacks, generic fibers](https://stacks.math.columbia.edu/tag/054V), [reduced fibers](https://stacks.math.columbia.edu/tag/0574) and [irreducible fibers](https://stacks.math.columbia.edu/tag/0559). The new parameter space covers a dense open of the old one. Finite pushforward commutes with base change; quotient by the indicated ideal power is the thickening defined by the same power on fibers. Generic flatness of images and cokernels ensures formation of the kernel commutes with passage to fibers. Relative Serre generation on these finite-type families gives a common twist. Noetherian induction on the remaining parameters gives the asserted uniform $r$. No simultaneous normalization across a bad specialization is being assumed.

If both $m_Y,m_Z\ge B^2 l$, choose a branch on each with order at least $l$. Then $g$ locally belongs to $J_P\cap J_Q$ at $\eta_C$. Its differential is nonzero everywhere on $C$ by smoothness of $D$. The conormal space at the generic point embeds by differentiation in $\Omega_X^1|_{\eta_C}$ (the curve is generically smooth). By generation, some section $F$ of $\mathcal J\otimes A^r$ has nonzero differential there. Both differentials are well defined along $C$ with their respective twists since the sections vanish on $C$. By the dimension bound they are generically proportional. But $dg$ defines a line subbundle $A^{-d}|_C\subset\Omega_X^1|_C$ since it is nowhere zero, so $dF$ factors through this subbundle everywhere: the quotient is locally free on the integral curve. This gives a nonzero section of $A^{r-d}|_C$, impossible for $d>r$. This proves the contact bound with $Q_B=B^2 l$.

**Cancellation.** Suppose (5) fails and take $i$ with $|a_i|$ maximal and nonzero. Every curve in $D|_{Y_i}$ is shared with another surface. Their total reduced degree is at most $\sum_{j\ne i}\deg Y_i\deg Y_j\le B\deg Y_i$, by the separating equations. Along each such curve, if the multiplicity for $Y_i$ exceeds $Q_B$, every other contributing multiplicity is at most $Q_B$. Cancellation and maximality of $|a_i|$ then bound the first multiplicity by $B Q_B$ as well. Consequently $d\deg Y_i\le B^2 Q_B\deg Y_i$, impossible in high degree. No bound on coefficients or denominators was used.

## VB5 · No global rational splitting on any linear system of quadratic codimension

For every fixed $C_0>0$ and $d\gg_{X,A,C_0}1$, every linear $L\subset P_d$ of codimension $\le C_0 d^2$ meeting $U_d$ satisfies
$$
\boxed{\quad P_X\ \xrightarrow{\ \ell_L\ }\ H^1(L\cap U_d,R^3p^o_*\mathbf Q)\quad\text{is injective}.\quad} \tag{6}
$$
Here $p^o$ is for the restricted incidence. This is a statement for all classes on the fixed primitive space simultaneously, not just a lower bound for the codimension of a locus in the full system. The full incidence over $L$ may be singular.

**Proof.** Suppose $\ell_L(\alpha)=0$. Remove from $L$ the divisorial components of $L\cap Z_d(\alpha)$, obtaining $S$. VB2 applies for large $d$; the removed components are hyperplanes, numbering $O_{C_0}(1)$. By (2) the ambient class vanishes on the smooth locus of the incidence over $S$. Let $K_0\subset V$ be the intersection of the vector hyperplanes removed; if none were removed, take instead any one vector hyperplane. Write $B=\operatorname{Bs}\mathbf P(K_0)$ with reduced structure. Since $K_0$ has codimension $\le C_0 d^2+O_{C_0}(1)$ in the complete space, $\dim B\le2$ and its integral surface components $Y_i$ have **bounded total degree**, by the union projection bound of VB2 applied to their common vanishing space.

Pick $g\in V$ smooth as an equation, outside those hyperplanes and $K_0$, and write $D=(g=0)$. All parameters $[g+k]$, $k\in K_0$, lie in $S$. Consider
$$
M=\{(x,k)\in X\times K_0:g(x)+k(x)=0\},\quad
\lambda:M\to X,\qquad M'=\lambda^{-1}(X\setminus B).
$$
Over $X\setminus B$ evaluation of $K_0$ is surjective, so $M'$ is an affine bundle and $H^*(X\setminus B)\to H^*(M')$ is an isomorphism. Its image in the incidence over $S$ lies in the smooth locus by the same surjectivity. The copy $D\times\{0\}$ also maps into that smooth locus because $D$ is smooth. Let $M_1$ be the inverse image in $M$ of this smooth locus. Then $M'\subset M_1$, $D\times\{0\}\subset M_1$ and $\lambda^*\alpha|_{M_1}=0$.

There is a lift $z\in H^4(X,X\setminus B)$ of $\alpha$ **whose image in $H^4(M_1,M')$ is zero**. Indeed $\alpha$ vanishes off $B$ by the affine bundle isomorphism. Any supported lift maps into the image of the boundary from $H^3(M')$. Lift that preimage to $H^3(X\setminus B)$ by the same isomorphism and subtract its boundary. Restricting this corrected lift along $D\times\{0\}$ gives
$$ z|_D=0\quad\text{in }H^4(D,D\setminus(B\cap D)). \tag{7}$$
Merely knowing $\alpha|_D=0$ in absolute cohomology would give no such conclusion.

Duality with supports identifies the source of $z$ with $H_4(B)$, freely generated by the integral surface components. None is contained in $D$ by the integral weak Lefschetz degree argument in VB4, so the target of (7) is $H_2(B\cap D)$, freely generated by the curve components. Under these identifications the map takes $[Y_i]$ to the **cycle** $[D\cap Y_i]$ with its multiplicities. Indeed this is cap with the Thom class of $D$ on the supported homology. On a resolution of $Y_i$ it gives the zero divisor of the pulled-back section, since the local degree transverse to a prime divisor is the vanishing order; pushforward adds the orders with residue degrees over each generic curve and contracts curves over points. The order formula of VB4 gives exactly Cartier multiplicity (compare [Stacks 02TB](https://stacks.math.columbia.edu/tag/02TB) for the algebraic intersection). Thus (7) is precisely a relation of the kind ruled out in (5). We obtain $z=0$, hence $\alpha=0$. All degree thresholds used depend only on $X,A,C_0$.

**Consequences.** No nonzero primitive Hodge input has a rationally split normal-function class on such a system, even on a nonempty Zariski open of its smooth members. Restriction to a smaller dense open is injective on degree-one local-system cohomology by surjectivity on fundamental groups and the crossed-homomorphism description. Even a dominant algebraic reparametrization cannot split it: cut the source to a generically finite dominant multisection, shrink to a finite étale cover, and use trace. In particular a strategy of producing singularities by a positive-dimensional torsion or zero family as in [Schnell, Prop. 1](https://arxiv.org/html/0904.0235v2#S1) cannot take that family to be open in a linear system of **any fixed quadratic codimension budget**. Indeed the zero sets of positive integral multiples are closed analytic; if their union contains an open, Baire and analytic continuation give a single vanishing multiple on the connected smooth parameter open. Along such linear examples in unbounded degrees the ratio of the required codimension to $d^2$ would have to tend to infinity. This conclusion is independent of the multiplier, local monodromies, and singularity types. It does not exclude nonlinear zero families, or small pencils in a much larger ambient system.

## What remains

On a fourfold with $b_2=1$ and one primitive rational Hodge direction, the fixed surface forced by VB2 in a loss hyperplane already gives the direction after subtracting its $h^2$ projection. Thus forcing a codimension-one detecting boundary in these special systems cannot bypass the construction of a fixed support. On the other hand VB5 gives an abundance of **nonzero global** invariants even in deliberately exceptional systems; (1) says where a *given* restriction must remain visible, not that the global invariant has a nonzero germ. All the inequalities and injectivity statements are compatible with $Z_d(\alpha)=\varnothing$ for every $d$ for an as-yet undetected input. No argument here rules that out, proves rational HC, or supplies a counterexample. The proofs do not use the optional small-Hodge-locus input in NF6 or any sparse-node theorem.