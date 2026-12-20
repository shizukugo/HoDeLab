# Bigonal Pryms, Galois covers and Weil classes: a joint monodromy theorem, a splitness boundary, and exact findings from an audit of recent claims

*HoDeLab research project. Handoff version v1, 2026-12-20. Unrefereed working manuscript.*

> **Scope and attribution.**
> - **Our own results:**
>   - Part I, the bigonal Prym monodromy paper (Phase Y);
>   - Part II, the splitness boundary for Weil sixfolds from small Galois covers over $\mathbf Q(\sqrt{-7})$ and $\mathbf Q(\sqrt{-2})$;
>   - from Part III, the Schoen (1988) composite-$m$ finding, the written repairs, the exact computations and the explicit braid of §III.4.
> - **Not ours:** the theorems of A. Silaev and B. Severn discussed in Part III are their authors' unrefereed claims. We report only the status of our audit of them.
> - **Hodge conjecture:** no part of this document proves the Hodge conjecture. Where a case of it is stated, it is stated for explicitly described varieties under explicit hypotheses.

**Abstract.**
- **Part I.** We prove full joint connected symplectic monodromy for families of hyperelliptic curves obtained from different pencils on one marked nonisotrivial elliptic curve. Consequences include the rational Hodge conjecture for every finite mixed product, at a very general base value, in an explicit arithmetic tower (Theorem C there).
- **Part II.** Every Weil sixfold over $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$ that arises as the $\chi$-part of a Galois cover of $\mathbf P^1$, with Schur index 1 and faithful quotient of order at most 168, has split Hermitian discriminant. The proof combines lattice lemmas with an exhaustive exact computation. Its consequence is that small Galois covers cannot reach the nonsplit Weil sixfolds over these fields.
- **Part III.** We record exact findings from an independent audit of recent unrefereed claims about Weil classes over $\mathbf Q(\sqrt{-3})$:
  - the printed proof of Schoen's Lemma 2.8 (1988) is complete only for prime $m$, and we record a repair valid for all $m$;
  - written repairs of the gaps found in the audited preprints;
  - exact checks of every finite input those preprints use;
  - an explicit braid showing that the monodromy of Severn's $G_{34}$ family is not confined to the isotropic subspace $I$, which removes an apparent obstruction to its dominance claim.

**Reading guide.**
- Part I is reproduced unchanged from the project's Phase Y manuscript.
- Parts II and III were written for this handoff.
- Proofs of the audited preprints' steps, the full repair texts and the verdict tables are in `../proof-steps/`.
- All computations are in `../code/`.

---

# Part I. Joint symplectic monodromy for bigonal Prym constructions (Phase Y manuscript, reproduced unchanged)

*Status: our own result. Unrefereed. The manuscript was reviewed internally by five independent blind units (Phase Y ledger, `research/reviews/phase-y.md` in the source repository). Its marked errata were incorporated at consolidation. The text between the two markers below is byte-for-byte `research/manuscripts/elliptic-prym-monodromy.md` (sha256 `f7f1c2a2a96d49ea06f1ec0de33852e2c92bf156571add1d17875767046c8962`). A LaTeX version of Part I is `part1-phase-y-en.tex`, and a PDF is `part1-phase-y-en.pdf`.*

<!-- BEGIN PART I (verbatim) -->

# Joint Symplectic Monodromy and Rational Hodge Classes for Infinite Families of Bigonal Prym Constructions

**Abstract.** Can the hyperelliptic curves obtained from different pencils on the same marked elliptic curve have independent monodromy? Over a complex function field, assume that the elliptic curve is nonisotrivial and that the pairs of marks with unique sum form a connected graph. We prove full joint connected symplectic monodromy for every finite selection of distinct sufficiently large positive multiples of a fixed nontorsion section, with one threshold for all selections. In the division hull of a fixed finitely generated group there are only finitely many individual failures and, among individually full sections, only finitely many exceptional pairs outside explicit marked symmetries. We construct a six-mark example with cubic real multiplication of discriminant 148 and no such symmetries. For each such hull, after finite deletion, the lower Jacobians are pairwise nonisogenous at a very general common base value, as are the upper Jacobians. We determine the smooth Prym fibre at the specified polarized threefold and, under the stated endomorphism hypothesis, distinguish the Jacobian polarization. Divisor generation for the corresponding mixed products, hence their rational Hodge conjecture, follows from Moonen–Zarhin and Hazama applied to the individual endomorphism algebras.

**Keywords.** Bigonal construction; ramified Prym; Betti map; Picard–Lefschetz transformation; Hodge group; division points.

## 1. Introduction and results

The issue is independence along a prescribed sequence, not just largeness of the group of one generic pencil. Even if each quotient Jacobian has full symplectic monodromy, two factors can be linked by a graph. For positive multiples we separate every pair by a collision seen by just one member. For division points we must also treat bounded sequences with unbounded denominators. There we pass a necessary condition on period maps to pencils on one fixed elliptic fibre. Theorem B counts exceptional pairs, not merely sections whose deletion happens to remove all exceptional pairs.

Throughout, monodromy means the identity component of the Zariski closure of **geometric topological** monodromy on rational homology, or dually cohomology. All geometric ground fields have characteristic zero. A complex function field here is the function field of a connected smooth complex algebraic curve. All uses of a finite extension include the option of the original field. Write $JY$ for a Jacobian with its canonical principal polarization. The rational Hodge conjecture means algebraicity with rational coefficients of rational classes of type $(p,p)$ in every degree $2p$.

Let $B$ be an elliptic curve over such a field $k$, with origin and nonconstant $j$. Fix $2g+2$ distinct geometric points $x_i$ on $B$, with $g\ge2$. Work after one finite extension labelling them. For an edge $e=ij$ with $i\ne j$ set $Q_e=x_i+x_j$. Let $\mathcal Q$ be the set of distinct such sections, $r_0=|\mathcal Q|$. An edge is single if its sum occurs only once. Our graph hypothesis is that the single edges connect the vertices.

The pencil of sum $S$ is the degree-two linear system $|0_B+S|$. Its involution is $z\mapsto S-z$. For $S\notin\mathcal Q$, write $D_S$ for the double cover of the quotient line branched at the images of the marks. It has genus $g$. This description determines it up to quadratic twist, immaterial for connected monodromy. When a double cover $C\to B$ branched at the marks is specified, the bigonal construction gives a particular $D_S$ and a double cover $X_S\to D_S$. For $g=2$ the genera of $C$ and $X_S$ are four and five. A parameter is a **section**, not a point of one fixed complex fibre.

**Theorem A (positive tail).** Under the graph hypothesis, fix a nontorsion $P\in B(k')$ for a fixed finite extension $k'/k$. There exists $N=N(P)$, with the marked family fixed, such that for every finite list of distinct positive integers $n_i\ge N$, the connected monodromy on the cohomology of a common smooth complex fibre satisfies
\[
 \operatorname{Mon}^{\circ}\left(\bigoplus_{i=1}^r H^1(D_{[n_i]P},\mathbf Q)\right)
                 =\mathrm{Sp}_{2g}^{\,r}.
\]
In particular it is $\mathrm{Sp}_4^r$ for six marks. The open curve of simultaneous good reduction can depend on the list; the threshold does not. A local count proves more: on one fixed disk the larger of two large indices has quadratically many collisions missed by the smaller.

**Theorem B (division points).** Let $\Delta\subset B(\bar k)$ be the division hull of a finitely generated subgroup, that is, all $S$ some positive multiple of which belongs to that subgroup. In particular $\Delta$ contains all torsion points. Under the graph hypothesis all but finitely many $S\in\Delta$ have smooth generic $D_S$ and connected monodromy $\mathrm{Sp}_{2g}$. Among distinct individually full sections in $\Delta$ only finitely many unordered pairs fail to have product monodromy, apart from pairs related by
\[
 T=\epsilon S+2c,\qquad \epsilon\in\{1,-1\},\qquad
                    \{\epsilon x_i+c\}_i=\{x_i\}_i .                 \tag{1}
\]
Such a relation really does identify the two quotient families after finite extension. After a finite deletion any finite collection in the remainder from distinct orbits of (1) in $B(\bar k)$ has full product. The assertions apply in particular to the whole group over any **fixed** finite extension. No bound uniform in the rank or in unrelated new directions is meant.

**Theorem C (an arithmetic tower and its classes).** There is such a tower with $g=2$ over $k=\mathbf C(s)$, with a rational origin, in which $k(B[2])=\mathbf C(\xi)$, $s=\xi^3+\xi^{-3}$. Each of two branch triples is indexed equivariantly by the three nonzero points of $B[2]$. At least one triple consists of nontorsion points, each with exact field a conjugate of $\mathbf C(u)$, $u=\xi+\xi^{-1}$, $s=u^3-3u$. All fifteen pair sums are distinct and (1) has no nonidentity symmetry. With
\[
 E=\mathbf Q(t),\quad t^3-t^2-3t+1=0,\qquad O=\mathbf Z[t],\quad
 \pi=4+t-t^2,\qquad \mu=2/\pi^2,
\]
there is a principally polarized abelian threefold $A$ of geometric endomorphism ring $O$. The Pryms of the two towers are both isomorphic to $A$ as abelian varieties, with polarizations $\mu$ and $\pi^2$ relative to its principal one. In particular
\[
               JC\sim B\times A,\qquad JX_S\sim JD_S\times A.
\]
For a fixed $\Delta$ as in Theorem B, after its finite deletion, at a very general common base value every finite mixed product of $C$, the $X_S$, the $D_S$, $B$ and their Jacobians, allowing arbitrary repetitions, satisfies the rational Hodge conjecture. Its rational Hodge classes are generated by divisor classes. The $JD_S$ are simple, have rational endomorphism ring $\mathbf Q$, and are pairwise nonisogenous. The $JX_S$ are pairwise nonisogenous as well, so the genus-five curves are pairwise nonisomorphic. In particular these conclusions hold throughout the positive tail of Theorem A, increasing the threshold if necessary. For this example they also hold on the signed tail after the symmetry analysis.

**What the results distinguish.** Theorem A has a direct counting proof in Sections 2–5. Theorem B uses the same local and comparison lemmas, then relative periods, simultaneous phase orbits and holomorphic rank conditions in Sections 6–8. For the abstract transvection and product criteria compare Lawrence–Venkatesh [LV, Lemmas 2.14 and 2.12]. The work here is to produce the required loops along prescribed sections and recover the labels of collisions from a putative link. The Betti-map and torsion-count results [ACZ, CDMZ] do not compare the supports for two nearby indices. We use André's integral relative monodromy theorem [An] in Section 6.

Sections 9–13 construct the tower in Theorem C. In Sections 14–15 the individual endomorphism algebras already put the simple factors in Albert type I, of dimension at most three. Moonen–Zarhin [MZ, Theorem (0.1)(iv)] and Hazama's product theorem [Ha; MZ, Theorem (3.2)(i)] therefore give generation by divisors on every finite product of these factors, including powers. Isogenies and Abel maps give the stated Hodge consequence. Joint monodromy supplies different information: the cross-Hom vanishings between distinct lower factors and the nonisogeny assertions. The upper Jacobians still share a threefold.

Bigonal duality [Pa; FNS, Theorem 1.8] and the fifteen-puncture description for a **general** polarized threefold [FNS, Theorem 5.2] are classical. In Section 16 the point is to prove the fibre description at the **specified** real multiplication point, including the exclusion of singular reverse configurations. We use global inversion for the elliptic cover [Ik, NO], not just generic inversion [MN]. The residual pair in Section 11 and the cubic–conic diagram in Section 17 have precedents in [DL, Section 6] and [Le, Theorems 1.8 and 4.7]. We check the geometry and identifications for this tower. We make no priority claim.

## 2. The bigonal family and the membership divisor

Suppose $\tau:C\to B$ is a smooth double cover with branch section $b$ of $\eta^2$, where $\deg\eta=g+1$. Denote the deck transformation by $\sigma$. Over a general fibre of the pencil $l_S:B\to\mathbf P^1$, there are four choices of one lift on each side. The simultaneous reversal $\delta$ pairs opposite choices. Take the **smooth projective model**, or use the following actual family on the good locus:
\[
 X_S=\{p+q\in C^{(2)}:\tau p+\tau q=S\},\qquad
 \delta(p+q)=\sigma p+\sigma q,\qquad D_S=X_S/\delta .            \tag{2}
\]
The map $C^{(2)}\to B^{(2)}$ is finite flat of degree four: it is proper with finite fibres between smooth surfaces, so flat by the local Cohen–Macaulay criterion. The sum map on $B^{(2)}$ is a projective-line bundle by Riemann–Roch. In particular these fibres do not require an assumption about simultaneous normalization.

At distinct points the sum map is critical precisely when both are ramification points. At $2p$ use additive coordinates on $B$ and take the local cover to be $z$ or $z^2$ after centering. In symmetric parameters $e_1=z_1+z_2$, $e_2=z_1z_2$ the sum is $e_1$ or $e_1^2-2e_2$, both submersive. At two distinct ramification points above $x_i,x_j$ it is
\[
 z_1^2+z_2^2=\lambda,\qquad \lambda=S-x_i-x_j
\]
in additive coordinates. In suitable complex coordinates this is $uv=\lambda$ with simultaneous negation, so the quotient has equation $UV=\lambda^2$. These calculations work relatively over smooth base disks, using local logarithms and square roots of units.

Equivalently the quotient double cover has equation $y^2=\operatorname{Nm}_{l_S} b$ in $\operatorname{Nm}_{l_S}\eta$. On separate sides the product of the two square roots is invariant, and its square is the displayed norm. The norm line has degree $g+1$ and the norm divisor is the pushforward of the branch divisor. This gives the asserted smooth double cover when the images are distinct, by equality of function fields and smooth projective completion. Even at $S=2x_i$ a lone fixed mark contributes **one** branch value, not a repeated one. The model also gives an intrinsic construction of $D_S$ from the distinct images alone, up to a scalar twist.

For $S\notin\mathcal Q$, $D_S$ is connected of genus $g$. The four-sheet cover is connected as well. A loop around an ordinary unpaired upper branch flips one bit; conjugation by a side exchange flips the other. A branch common to both stages already gives a four-cycle, since going twice around flips both bits. There are only four lower ramification points. At each lower ramification point there is exactly one fixed choice for $\delta$ on the smooth curve: the pair of opposite lifts, or twice the ramification point in the common case. There are no others. Thus $X_S$ has genus $2g+1$ and $C$ has genus $g+2$.

**Polarizations.** For either branched double cover the quotient Jacobian embeds by pullback: a nonzero element of its kernel would be two-torsion by norm, and the corresponding connected étale double cover would be trivialized upstairs, impossible by degree and branching. Dualizing gives a connected norm kernel. In the principally polarized Jacobian the pullback subvariety and the Prym are orthogonal complements, and their intersection is precisely the pulled-back two-torsion, the kernel of each restricted polarization. Indeed the adjoint of the pullback is the norm, with composite $[2]$, and dualizing an inclusion of abelian subvarieties gives connected kernel. The two Pryms $P_0,P_S$ have dimension $g+1$ and induced types $(1^g,2)$ and $(1,2^g)$ respectively.

Let $J_S:JC\to JX_S$ be induced by membership of a lift in a choice, taking the closure of the ordinary incidence. Dagger denotes transpose under principal polarizations. Counting common flags in each direction gives
\[
 J_S^\dagger J_S=1-\sigma,\qquad J_S J_S^\dagger=1-\delta.        \tag{3}
\]
Indeed on each four-set the count is two on the diagonal, zero at the opposite member, one elsewhere. The all-ones matrix factors through the line and vanishes on the Jacobian. Differences of points on the ordinary open generate, so there is no correction on the Jacobians at a special fibre. Membership kills $\tau^*JB$ by summing the two choices above either side. Indeed the sum is a whole fibre over the line. Incidence gives $J_S\sigma=\delta J_S$, so $J_S(P_0)\subset P_S$. On $P_0$ the first identity of (3) gives multiplication by two, hence finite kernel. By equal dimension the restriction $j_S:P_0\to P_S$ is onto, and
\[
 j_S^*\lambda_S=2\lambda_0,\qquad
 \deg j_S=2^{g+1}\,2/2^g=4,\qquad
 \ker j_S=\tau^*JB[2].                                        \tag{4}
\]
Here the product of elementary divisors multiplies by the degree of an isogeny under pullback. Therefore $j_S$ factors through $\lambda_0$ by an isomorphism $P_0^\vee\simeq P_S$ identifying $\lambda_S$ with the exponent-two dual polarization. This proves the needed bigonal duality, including the field and normalization, directly; compare [Pa; FNS, Theorem 1.8]. Twisting the original cover by its deck sign twists the anti part throughout and does not change the quotient branch set.

## 3. Local inertia and the labelled symplectic space

Work on a smooth labelled disk avoiding bad elliptic fibres and accidental equalities of different sum sections. A collision means $S=Q_e$ at a point, with $S$ not identically a collision section. At one sum the edges form a matching: a repeated vertex forces the other vertex to agree by cancellation. Different pairs have distinct images since a lower fibre has length two. For six marks there can be one, two or three pairs. If a collision has multiplicity $h$ as an intersection of sections, the distance in a local line coordinate between the two images vanishes to order $h$: translate locally by $-S/2$ and quotient by negation, which is étale at the distinct members of the pair. Near that image the double cover, after centering the coordinate and removing a unit, reads
\[
                  y^2=x^2-z^{2h}a(z),\qquad a(0)\ne0,            \tag{5}
\]
where $z$ is a base coordinate. This follows also from (2). A scalar twist of the double-cover equation may contribute the hyperelliptic involution; it is removed by an even power. At any noncollision the double cover with these branch sections extends smoothly locally by the norm model or a choice of affine coordinate off all marks. The only possible extra inertia is this finite twist. This includes the case of an individual fixed mark, independently of other degenerations in the original tower.

For use below we recall the topology. The inverse image of an arc joining two branch points is a simple closed curve. It is nonseparating: cutting along it leaves the double cover of the cut sphere connected by the remaining branch points. Its integral class $v$ is nonzero and primitive. A simple positive circuit of the smoothing parameter of a node is a Dehn twist: in $uv=t$, the annulus $|t|/r\le |u|\le r$ has boundary identifications in the two charts differing by one turn as $t$ goes around zero. A crossing arc picks up one core curve with its intersection sign. This is the Picard–Lefschetz formula on homology. Choose the sign convention $N_v(x)=\langle x,v\rangle v$. In (5) the parameter makes $2h$ turns. All signs are the same since the smoothing parameters are holomorphic of positive order and the base circuit is positive. Reversing the chosen orientation of $v$ does not change $N_v$.

In the untwisted model remove disjoint plumbing neighbourhoods of the nodes. The complement is a proper smooth family with boundary over the disk; horizontal lifts tangent to the boundary trivialize it. Thus only the annuli contribute relative turns. Choose disjoint small arcs around the collision images. Their lifted cycles are orthogonal, so all products $N_{v_i}N_{v_j}$ vanish. After the same even power $m$ the local monodromy is $1+N$, where, up to one common sign,
\[
 N=\sum_i 2mh_i N_{v_i},\qquad N^2=0,\qquad
 \pm\langle x,Nx\rangle=\sum_i2mh_i\langle x,v_i\rangle^2.     \tag{6}
\]
Over the reals the rank equals the dimension of the span of the vanishing cycles. In particular there is no cancellation, even for a dependent maximal matching. Every collision is detected by infinite local monodromy. With six marks the ranks for one, two and three pairs are respectively one, two and two: the first two pair classes of a matching are independent modulo two, and an isotropic space has dimension at most two. We do not infer this from singularity of an upstairs fibre. The combinatorics of semistable hyperelliptic types is studied in [DDMM]; formula (6) is a local complex calculation.

**Binary labels.** There is an isometry
\[
 H_1(D_S,\mathbf F_2)\simeq
 W=\{a\in\mathbf F_2^{2g+2}:\textstyle\sum a_i=0\}/\langle\mathbf1\rangle
\]
with the dot product. A lifted arc from $i$ to $j$ gives $p_{ij}=e_i+e_j$. Indeed interior crossings of two arcs lift twice, and each shared endpoint contributes once after perturbation. A chain of successive arcs through the $2g+2$ points has intersection matrix the adjacency matrix of a path on $2g+1$ vertices, of rank $2g$ over $\mathbf F_2$ (the radical alternates one and zero). The corresponding pairs span $W$ with exactly that form. This proves the assertion on the chain and then on every arc by testing against the chain. In particular transport on the labelled base does not change this description, even for paths winding around other punctures or changing the labelling sheet of additional sections. A twist acts trivially modulo two. This argument also gives the classical even-subset description of hyperelliptic two-torsion: a lifted arc represents the difference of its endpoint ramification points modulo periods after division by two.

**Generation.** Suppose a family has a transverse collision for every single edge. Based loops to those collisions give the $N_v$ in the connected Lie algebra: powers of a nontrivial unipotent $1+N$ with $N^2=0$ are Zariski dense in $1+\mathbf G_a N$. The corresponding integral vectors span over $\mathbf Q$ since the edge classes of a connected graph span $W$ (add along paths). Their nonorthogonality graph is connected: incident edges pair oddly, and the line graph of a connected graph with edges is connected. Identify $\mathfrak{sp}(V)$ with $\operatorname{Sym}^2 V$ by $v^2\mapsto N_v$. The bracket of two squares gives their mixed product times a nonzero constant if the pairing is nonzero. Inductively, if all symmetric products on a span $U$ are present and $v$ pairs nontrivially with $u\in U$, brackets with $u^2$ and $(u+az)^2$ for generic $a$ give $uv$ and $zv$ for every $z\in U$. Together with $v^2$ these give the enlarged symmetric square. Thus the Lie algebra is full. In particular varying $S$ on a fixed smooth elliptic fibre with the same graph gives full connected monodromy, since each sum is then crossed transversely.

## 4. A fixed Betti disk and the positive tail

Shrink the smooth labelled base once, removing accidental coincidences of the different sections in $\mathcal Q$. The generic identities and inequalities of sections are unaffected by a finite field extension. The elliptic period image has finite index in $\mathrm{SL}_2(\mathbf Z)$: after adding a level at least three the nonconstant classifying map to the fine modular curve is finite étale over a smaller open. Removing further points surjects on the old fundamental group. In local normalized periods $1,\tau$ with $\Im\tau>0$, write the holomorphic logarithm of $P$ as $z=u+v\tau$, $u,v$ real. Then
\[
                du+\tau\,dv=dz-v\,d\tau .                      \tag{7}
\]
Thus the real Betti map has rank zero or two. If constant on a disk it is flat everywhere by analytic continuation. Its value in the real torus is fixed by powers of both elementary shears and so rational, contrary to nontorsion. This proves the needed rank assertion directly; compare [ACZ, Theorem 2.3.1].

Choose one **closed** Euclidean ball $U$ of centre $w_0$ and radius $R>0$ in coordinates $w=(u,v)$, with a neighbourhood of its closure inside the chart. Put $A_U=\pi_{\rm circ}R^2$ for its area, where $\pi_{\rm circ}$ is the circle constant. For each distinct target choose a real period lift $q(w)$ on that larger chart, with common bounds $|q|\le M$, $\|Dq\|\le L$ on $U$. The latter gives the Lipschitz bound by convexity, even though the chart need not be holomorphic.

**Counting lemma.** For every $n>L$, the map $F_n(w)=nw-q(w)$ is injective with singular values of its derivative in $[n-L,n+L]$. It has lower and upper Lipschitz bounds $n-L,n+L$ by the triangle inequality. A lattice point $m$ with $|m-nw_0|\le nR-M$ has a unique inverse in the ball by contraction of $w\mapsto(m+q(w))/n$. Conversely the image lies within radius $nR+M$ of $nw_0$. Each solution is holomorphically transverse: in the lattice-adjusted logarithm $L_{\tau(w)}(F_n(w)-m)$ with $L_\tau(a,b)=a+\tau b$, the derivative of the frame multiplies zero. The real derivative is invertible, hence the holomorphic zero in a complex base coordinate is simple.

Unit squares centred at the lattice points of a disk of radius $r$ cover the concentric disk of radius $\max(0,r-\sqrt2/2)$ up to a possible centre of measure zero and lie inside radius $r+\sqrt2/2$. Consequently, uniformly in the centre and in our fixed finite target list,
\[
 \#\{w\in U:[n]P(w)=Q(w)\}=A_U n^2+O(n).
\]
For example the two area bounds use radii $nR\pm(M+\sqrt2/2)$ once the lower one is positive. Different targets have disjoint solution sets by the choice of disk. Therefore, as **sets** including boundary points,
\[
 C_n=\bigcup_{Q\in\mathcal Q}\{[n]P=Q\}\cap U,
 \qquad |C_n|=r_0 A_U n^2+O(n).                                \tag{8}
\]
A double sum contributes one target, not two weighted intersections. This is a local moving-target estimate; [CDMZ, Proposition 2.4 and Theorem 3.2] concern multiplicities and a global Betti integral in the elliptic setting, not this separation assertion.

At most one $n$ per target can give identical sections, by nontorsion. The same holds for every doubled mark $2x_i$ if those parameters are also discarded. For all large $n$, each single edge has transverse solutions, so Section 3 gives the individual full group. The same individual argument uses $|n|$ for negative multiples; this alone says nothing about **joint** independence across signs.

**Separation.** Fix an error bound $Kn$ for (8). If $m>n$ are large and $C_m=C_n$, then
\[
    r_0 A_U(m^2-n^2)\le K(m+n),\qquad 1\le m-n\le K/(r_0 A_U).
\]
For each possible difference $k$ choose $Q_k$ with $Q_k+[k]P\notin\mathcal Q$ as sections. Otherwise translation permutes a nonempty finite set, making a positive multiple of $P$ zero. The union over $Q'$ of equalizers $Q_k+[k]P=Q'$ on $U$ is finite: accumulation even on the circle implies a holomorphic identity on the larger chart, hence equality of sections. The quadratically many solutions to $[n]P=Q_k$ cannot all belong to this finite set. This proves separation for all sufficiently large $n$, simultaneously for the finitely many $k$, without moving the disk.

In fact $|C_m\setminus C_n|\ge c_0m^2$ with a fixed $c_0>0$ on the positive tail. Choose $Q$ with $Q-[k]P\notin\mathcal Q$ for $k=m-n$. Overlaps for this target of $m$ require $[k]P=Q-Q'$ for some $Q'$. The same bound for the finite difference list gives at most $Ck^2$ overlaps for large $k$, and the chosen nonidentities allow increasing $C$ for bounded $k$. For $k\le\varepsilon m$ subtract this from $A_U m^2-O(m)$, choosing $C\varepsilon^2<A_U/2$. Otherwise subtract $|C_n|$ from $|C_m|$ using (8). This gives at least $r_0 A_U(2\varepsilon-\varepsilon^2)m^2-O(m)$ for $0<\varepsilon<1$, so one positive $c_0$ works in both ranges. Neither argument requires a single puncture separating a factor from all others at once.

## 5. From pairs to products and from links to labels

A common smooth open for a finite list is enough. Deleting finitely many extra points surjects on the earlier fundamental group; passing to a connected finite cover gives a subgroup of finite index after deleting branch values. A finite-index subgroup has the same connected Zariski closure by the finite coset decomposition. Thus each projection of the joint Lie algebra is the previously computed one. We can work over $\mathbf C$ on Lie algebras throughout; equality after extension implies equality over $\mathbf Q$.

A point of the symmetric difference in Section 4, even on the boundary, has a small positive meridian in the ambient base. By (6) a common positive power acts trivially on one factor and nontrivially unipotently on the other. The Zariski closure of its powers provides a nonzero element supported on exactly one side. The supported kernel projects to an ideal of the full simple $\mathfrak{sp}_{2g}$ on that side and hence is the entire summand. Surjectivity gives the other summand. For an arbitrary finite list assume inductively that the first factors give their full product. If the kernel supported on the last factor is zero, the last projection is a surjective Lie map from that product. Its summand images are commuting ideals, so exactly one summand maps onto the simple algebra and the others map to zero. This contradicts pairwise fullness. Otherwise the kernel is the last summand and we have the product. Equality of Lie algebras gives equality of connected groups inside the connected product. This proves Theorem A, with no dependence of $N$ on list length.

We next give the more rigid comparison needed for Theorem B. Say two individually full factors are **linked** if their connected joint monodromy is proper. By the same kernel argument their complex Lie algebra is the graph of an isomorphism. Such an isomorphism is conjugation by a complex symplectic matrix $C$ between the two standard spaces. Here is one verification. In $\operatorname{Sym}^2 V=\mathfrak{sp}(V)$ the nonzero squares are exactly those $A$ with $(\operatorname{ad} A)^2$ of rank one. A nonzero eigenvalue and its opposite give at least two nonzero directions on squares. A nilpotent chain $z\mapsto y\mapsto x\mapsto0$ gives independent images $2zx+2y^2,2x^2$ of $z^2,y^2$. For $A^2=0$ the image is $\operatorname{Sym}^2(\operatorname{im}A)$; rank-one symplectic Lie elements are multiples of a square. Thus the isomorphism preserves the projective Veronese locus and induces a projective linear map there (it preserves the ample generator on projective space). Undoing its symmetric square leaves a linear map fixing every square line, hence a scalar by irreducibility and spanning of the locus. Comparing brackets shows the underlying map is a similitude with the corresponding scalar factor. Absorbing a square root over $\mathbf C$ gives the asserted $C$.

**Matching lemma.** Compare on a labelled region where all visible crossings are transverse, using the same based paths for both factors, and suppose every single edge on the first side occurs. Include regions joined by arbitrary paths on the common smooth base if needed. An even meridian power has a logarithm in the graph. Dividing by the common factor $2m$ of (6) in characteristic zero gives
\[
                   \sum_{e\in I} N_{Cv_e}=\sum_{f\in J} N_{w_f},  \tag{9}
\]
where $I,J$ are the matchings at that point; an empty side is allowed. Ranks force singles to correspond to singles, since two different disjoint pair classes are independent modulo two when $2g+2\ge6$. At a single, $Cv_e=\pm w_f$, not just proportionality. Choose $2g$ single cycles giving a binary basis. Their integral column determinant is odd. Thus $C$ has entries in $\mathbf Z_{(2)}$, and so does its inverse by symplecticity. No other prime is asserted.

Modulo two $I+N_{p_{ij}}$ acts as the transposition $(ij)$ on $W$. The symmetric group acts faithfully since distinct pairs are distinguished. The binary comparison conjugates single-edge transpositions to transpositions. They generate the whole symmetric group by connectivity, so it normalizes this group and preserves every transposition by conjugacy. It preserves noncommutation, that is, sharing a vertex. The largest pairwise intersecting edge sets are the stars: a nonstar is contained in a triangle, and $2g+1>3$. Stars and their intersections therefore recover one permutation $\rho$ of the marks, including for six letters. Taking the image of each transposition minus identity shows that the binary comparison acts as $\rho$ on $W$.

Now reduce the **divided** identity (9), add the identity and use orthogonality within each matching. This identifies the product of disjoint transpositions on $\rho I$ with that on $J$. Faithfulness and uniqueness of disjoint cycle decomposition give $J=\rho I$ at every comparison point. In particular every edge's zero set, not just the support of a discriminant, is transported. Reducing the original meridian modulo two before division would have lost this information.

**Vertical test.** On one fixed elliptic curve compare pencils $S_0+[a]z,T_0+[b]z$ for nonzero integers $a,b$, varying $z$ on the elliptic curve. Each projection is full. A link would match the inverse images of each paired edge sum; their sizes are $a^2,b^2$, so $|a|=|b|$. Put $\epsilon=b/a$ and $R=T_0-\epsilon S_0$. Then $Q_{\rho e}=\epsilon Q_e+R$ for every edge. The values $x_{\rho i}-\epsilon x_i$ have pairwise sums $R$, hence are all equal to some $c$ with $2c=R$. Conversely (1) conjugates the lower involutions and matches the branch sets on the lines. The resulting double covers are isomorphic after at most a quadratic twist. The same necessity proof works using only based loops around one lift of every collision to the complex plane of $z$, **including every inverse image on the torus**: all uses of spanning, generation and (9) involve just this finite list.

## 6. Division sections: the unbounded directions

First take one fixed finite extension $K$ carrying the marks and the given generators. From now on $U_0$ denotes a connected smooth open **of the curve with function field $K$**, on which $B$ is an elliptic scheme, the marks and generators are sections, the marks are disjoint, and distinct sum sections do not meet. We make this replacement also if the fixed extension ramifies over good fibres of the original base. By Section 5 it does not affect any connected monodromy group under consideration. Enlarge the division hull by the marks; proving a finite-exception statement for the larger set suffices. Choose independent sections $P_1,\ldots,P_d$ spanning the resulting rational group modulo torsion. Take the basis from the enlarged generators. For a tuple use the normalization in the actual compositum $K(S_1,\ldots,S_r)\subset\bar k$, the component of the simultaneous division equations selected by the tuple. It is finite étale over $U_0$: clear denominators and kill torsion to obtain pullbacks of multiplication by positive integers. Choose compatible points over a basepoint in these covers, equivalently a point in the inverse limit. Germs and continuations of a tuple are simultaneous. Further finite extensions or deletions for individual families do not change connected monodromy by Section 5. On any simply connected chart with Betti matrix $F$ whose columns are the lifts of the $P_i$, the lift of a division section has the form
\[
              F a+r,\qquad a\in\mathbf Q^d,\qquad
              r\in(\mathbf Q/\mathbf Z)^2.                         \tag{10}
\]
Use a constant real lift of the phase $r$ when needed. The free vector $a$ is intrinsic in this basis. For $d=0$ only the bounded case below is needed.

**Relative periods.** For real independence modulo constants compare the proof of [CDMZ, Theorem 2.10]. On the kernel of period monodromy the translations of the $d$ logarithms contain $M_0\mathbf Z^{2d}$ for some positive integer $M_0$. Indeed, for a single nonzero integral combination the relative translations are a lattice by [An, Theorems 1.1.1 and 1.2.1]. The scheme has no fixed part after finite covers by nonconstant $j$, the multiples are Zariski dense by infinitude on the generic elliptic curve, and the integral period image is of finite index by Section 4. Here the relative integral group acts on a lift of $1$ in [An, (1.1)] by adding a period: this is exactly the change of a chosen elliptic logarithm along a loop with trivial linear action. Theorem 1.1.1 identifies the ambient translation space, whereas Theorem 1.2.1 gives finite index for the actual kernel. Taking a Zariski closure alone would not suffice. For the simultaneous assertion the rational span of the translations is invariant under this linear image, so has the form $\mathbf Q^2\otimes W$ for a subspace $W\subset\mathbf Q^d$ (the two elementary nilpotents generate the matrix algebra). A proper $W$ would give a nonzero integral combination with zero translations. Full rank gives the stated inclusion. In particular a real combination $Fa$ constant on any disk has $a=0$: continue the constant germ around pure translations. This is stronger than checking only rational directions.

Over any fixed finite extension the entire group of sections is finitely generated in this situation. For completeness, compactify to a smooth projective elliptic surface $Y$. Sending $P$ to the divisor class of its closure minus the zero section in $\operatorname{NS}(Y)$ modulo vertical divisors is additive: a principal relation on the generic fibre extends up to vertical divisors. This map is injective. In its kernel the line bundle after vertical adjustment belongs to $\operatorname{Pic}^0Y$. Restriction from this fixed abelian variety to the varying elliptic fibres is zero except possibly on countably many fibres: it has only countably many elliptic quotients up to isomorphism, by the rational homology subspace of the connected kernel and the remaining finite kernel. Nonconstant $j$ has finite fibres on the base. Hence the section in the kernel agrees with zero identically. Finally $\operatorname{NS}(Y)$ embeds by first Chern class in finitely generated integral cohomology.

**Simultaneous charts.** For any finite list of sequences of nonzero free vectors, take subsequences on which all unit directions converge. By (7), real analyticity and relative periods, each limiting unit direction has invertible differential on a dense open. Choose a common small closed coordinate ball with interior where each normalized derivative is as close as desired to its invertible value at the centre. For every late term the normalized lift there, up to an additive constant, is uniformly bi-Lipschitz: subtract its centre linearization and bound the derivative of the remainder by half the smallest singular value. Its image contains a ball of fixed radius about the centre value by contraction with the inverse linearization. The same conclusion holds on smaller balls with radius scaled accordingly. Thus a lift of size $H=\|a\|\to\infty$ sees $\gg H^2$ transverse lattice points in every fixed interior subball; a bounded one on such a chart sees $O(1)$, even if its free vector tends to zero. A nonzero pure torsion section never vanishes on a smooth base. These claims apply to differences from every fixed target, simultaneously, on any one chosen lift of the chart.

In particular individual failures cannot have unbounded free norm. If there were linked pairs of unbounded larger norm, pass to a sequence and pick these charts for the target differences on both sides. A bounded smaller norm cannot match the growing number of crossings. Otherwise Section 5 applies, and after subselection there is one permutation $\rho$ giving equal zero sets on the chart for each
\[
                   R_j=S_j-Q_e,\qquad R'_j=T_j-Q_{\rho e}.        \tag{11}
\]
Choose the first section with the larger norm. We give the exact rigidity step since equality in the limit would not suffice.

Write $H_j$ for the free norm of $R_j$ and $f_j,g_j$ for the two Betti lifts in (11). Their derivatives divided by $H_j$ tend uniformly to $df,dg$, with $f=Fa_*$ for a unit direction and $g=Fb_*$ with $\|b_*\|\le1$. For any interior point choose three nearby preimages under $f_j$ of $m,m+e_1,m+e_2$ in the lattice, using nearest lattice points and the local ball bounds. They tend to the chosen point with separations $O(1/H_j)$. Integrating along the short connecting segments, their successive differences from the first, multiplied by $H_j$, tend to $(df)^{-1}e_i$. The corresponding differences of $g_j$ are integral and tend to $dg(df)^{-1}e_i$. Thus $dg(df)^{-1}$ is a constant integral matrix on the interior. It cannot be zero: both integral differences would eventually vanish, violating injectivity of $g_j$. By (7) it is complex linear in the period coordinate $L_\tau$ at every point. For entries $p,q;r,s$ this gives
\[
                          r\tau^2+(p-s)\tau-q=0.
\]
Thus the matrix is $kI$ with nonzero integral $k$. Relative periods give $b_*=ka_*$, so $k=\epsilon=\pm1$. The two limiting vectors are independent of the finite target shifts; hence the sign is common to all edges.

At one such triple the integral differences are eventually **exactly** $\epsilon e_i$. If the free part of $R'_j-\epsilon R_j$ is nonzero along a subsequence, include its normalized direction too in the simultaneous chart, passing to a smaller ball if necessary and repeating the triple there. Its lift would take equal values at distinct points, impossible. If the difference is torsion, one common zero kills it. Thus (11) gives $R'_j=\epsilon R_j$ as actual sections for all late terms and all edges. Subtracting as in the vertical test proves (1). This proof is uniform in denominators; it leaves the bounded, possibly dense set of free vectors to be handled separately.

## 7. Bounded coefficients and the distribution of phases

The following statements concern simultaneous continuation of germs, never independent choices of unrelated sheets. With fixed conventions for continuation we can write $F\mapsto MF+C$ with $M$ integral unimodular and $C$ integral. Reexpressing (10) in the original period basis gives the phase transformation
\[
                    r\longmapsto M^{-1}(r+Ca).
\]
One can equivalently reverse all path conventions. The linear parts form a finite-index subgroup, and the pure translations are those of Section 6. Put the uniform measure on the finite continuation orbit of one phase or of a pair of phases on the same cover. Projection onto the orbit of an integer combination gives the uniform measure there, by equivariance and transitivity.

**One phase.** For distinct sections with bounded free coefficients, these measures tend to Haar measure on $\mathbf T^2=\mathbf R^2/\mathbf Z^2$. If the least common denominator $D$ of a free vector goes to infinity, the pure translations contain the full square grid of order $D/\gcd(D,M_0)$, where $M_0$ is the fixed translation multiplier of Section 6. This follows by Bézout on the numerators together with $D$. All cosets of these grids become equidistributed, uniformly in the shift. For bounded denominators pass to a fixed free vector. A fixed finite-index subgroup acts linearly on the phase by reducing the integral affine representation modulo that denominator. The distinct phases have orders tending to infinity, also after the finitely many coset changes.

For the linear assertion the full $\mathrm{SL}_2(\mathbf Z)$ orbit of order $n$ consists of the primitive grid points of denominator $n$ by elementary column operations. They tend to Haar measure: Möbius inversion gives size $n^2\prod_{p\mid n}(1-p^{-2})\gg n^2$, and at a fixed nonzero Fourier frequency $h$ the unnormalized character sum is bounded by $\sum_{d\mid\gcd(h_1,h_2)}d^2$. A finite-index subgroup orbit is at least the reciprocal index fraction of the full orbit, so any weak limit has bounded density relative to Haar and is invariant under that subgroup. Its nonconstant Fourier coefficients vanish by square summability and infinitude of each nonzero dual orbit. This also treats the mixtures from the coset changes. The two subsequence arguments prove the assertion for arbitrary sequences as stated.

**Two phases.** Suppose both sequences have distinct entries separately and bounded free coefficients. Pass to limits of the two coefficient vectors. If a fixed nonzero integral combination takes a fixed value infinitely often, restrict to those indices and proceed to (12). Otherwise each value of each fixed nonzero combination occurs only finitely often. For any such combination the one-phase measures tend to Haar: a subsequence outside a neighbourhood of Haar would itself have a further subsequence with pairwise distinct values. Every nonzero integer combination of the phases has Haar marginal in every joint weak limit. The limit is invariant under the diagonal action of an upper and a lower elementary shear of nonzero step, each followed by a fixed translation on the two tori: take the limits of the affine actions for these two fixed loops. For a Fourier character with nonzero pair of horizontal frequencies $(u,v)$, its pullbacks by distinct powers of the upper affine shear are orthogonal. Their ratio is, up to a unit constant, the character with argument $l(uy+vy')$ for a nonzero integer $l$, where $y,y'$ are the second coordinates. The marginal just proved gives zero integral. Indeed, writing $\nu$ for the limit measure and $\chi$ for the character, the first $N$ pullbacks are orthonormal in $L^2(\nu)$ and have equal integrals. Bessel's inequality against the constant function gives $N|\int\chi\,d\nu|^2\le1$ for every $N$. Use the lower shear for the remaining nonconstant characters. The limit is full product Haar. Merely asserting pairwise equidistribution of marginal values would not give this conclusion.

In the fixed-relation case, dividing that relation and choosing among finitely many division points gives, on a subsequence,
\[
                    p S_j+q T_j=R,\qquad \gcd(p,q)=1,\quad pq\ne0.   \tag{12}
\]
Pass once to a fixed finite extension carrying $R$. Keep the old basis of logarithms; finite index preserves the relative lattice condition. The phases now satisfy $pr+qr'=c_R$ for the fixed phase of $R$. Complete $(p,q)$ to a unimodular matrix. The other combination is distinct since the transformation is invertible, so the one-phase argument gives Haar measure on this **single translated subtorus**. Without the primitive relation or the fixed extension this conclusion about the component would not follow. In both cases every point of the indicated support can be approximated by phases on the corresponding connected covers, by positive measure of its neighbourhoods.

## 8. Holomorphic rank conditions and vertical pencils

We now prove that the bounded sequences of Section 7 cannot give infinitely many monodromy failures. The point is to continue a rank condition, **not** to take a limit of algebraic monodromy groups.

**A local necessary condition.** Put $V=H^1(D,\mathbf Q)$, $L=F^1V_{\mathbf C}$ and $W=\operatorname{Sym}^2 V$. In flat coordinates on a disk $L$ is a holomorphic family of Lagrangians. An individually deficient algebraic family admits a nonzero constant traceless complex endomorphism $A$ of $W$ satisfying
\[
                       A(\operatorname{Sym}^2L)\subseteq\operatorname{Sym}^2L.  \tag{13}
\]
For a linked pair there is a nonzero constant complex map $A:W_1\to W_2$ satisfying
\[
                       A(\operatorname{Sym}^2L_1)\subseteq\operatorname{Sym}^2L_2. \tag{14}
\]
Either direction is allowed in (14). Indeed, for a polarizable integral variation over a smooth connected complex algebraic curve, connected algebraic monodromy is normal in the derived generic Mumford–Tate group [And, Theorem 1], hence normalized by the generic Hodge circle. Indeed the pure generic group is connected reductive and is generated by its derived group and its connected centre; the latter centralizes the monodromy subgroup contained in the former. Apply this to the smooth families, or their direct sum, on a common algebraic open. Under $\mathfrak{sp}(V)\simeq W(1)$ the nonzero proper monodromy algebra is a Hodge subspace at very general points. The orthogonal projector for the tensor polarization is a constant Hodge map there: the subspace is flat locally and the polarization restricts nondegenerately. Subtract its scalar trace part. This gives (13) everywhere by holomorphicity. With zero Lie algebra the monodromy is finite. On a finite cover the period map takes values in a bounded realization of Siegel space, hence is constant by removable singularities and compactness; (13) follows immediately. For a graph the isomorphism of the Lie algebras commutes with the Hodge circles on the two adjoints by stability of the graph. It gives (14), again extending from very general points. This use of normality is only for the algebraic approximating families.

No solution of (13) exists on a germ whose continuation has full connected monodromy. A constant solution continues on the universal cover by the identity theorem. At the starting point it must preserve $\operatorname{Sym}^2L$ for every monodromy translate, hence for every Lagrangian by Zariski density. Two Lagrangians meeting in a prescribed line give that square line by intersection of their symmetric squares. Thus $A$ fixes every square line and is scalar, contrary to nonzero trace-free choice. Likewise product monodromy excludes (14): one can vary the two Lagrangians independently, their symmetric squares span the source and have zero common intersection in the target.

**Continuing the equations.** Choose the period $t=\tau$ as holomorphic base coordinate near a regular $t_0$. This is possible by nonconstant $j$. Use holomorphic logarithms $z_i(t)$ of the fixed sections. The limiting leaves in (10) have logarithm
\[
           z(t)=\sum a_i z_i(t)+u+vt,\qquad r=(u,v)\pmod{\mathbf Z^2} .   \tag{15}
\]
In the two-factor relation case the two phases satisfy (12), using compatible local lifts so that the linear phase relation is literal. Work near any limiting real phase or pair in the support giving smooth central values, avoiding only finitely many forbidden central values per factor. On small product charts of the base and pencil parameters, the smooth family of quotient curves is holomorphic: choose a coordinate on the line bundle of pencils locally, and square roots of units as needed. Its periods in a flat marking depend holomorphically on all variables. On overlaps the identifications over the marked quotient line differ at most by the deck involution, trivial on $\operatorname{Sym}^2 H^1$. Thus the bundles and rank conditions continue along all smooth pencil paths.

In these coordinates (13) or (14) is a system $M(t,z,\ldots)A=0$ linear on a **fixed** complex vector space of dimension $d_0$ (trace-free in (13)). Use frames of the holomorphic subbundles and projections to their quotients. A nonzero constant solution along a germ exists exactly if every $d_0$-row determinant of the matrix of all Taylor coefficients at $t_0$ vanishes. Indeed this is the common kernel criterion in finite dimension, followed by analyticity. Each determinant uses only finitely many jets. For a sequence of failures the determinants vanish along its continuation branches, hence by Section 7 and continuity at every real phase in the support with these good central values. They are holomorphic in the complexified phases; their vanishing continues from a real open set of full real dimension in these complex coordinates. In the relation case use the single free phase from the unimodular parametrization.

Hold the central values fixed and perturb $(u,v)$ by $(-t_0\lambda,\lambda)$ times an integer slope. Take slope one for an individual family, slopes $(1,2)$ in the full-support pair case and $(q,-p)$ in (12). This respects the complexified phase constraints. For comparison with complex Betti leaves see [UV, Section 4.1]. Here the logarithmic term is retained and the slopes can be coupled. In a fixed local flat frame put $h=t-t_0$. The change in each input logarithm is exactly $k\lambda h$ for its slope $k$. Substitution in the convergent ambient Taylor series makes a row of order $j$ polynomial of degree at most $j$ in $\lambda$: a term with $b$ perturbed factors contains $h^b$. A minor using row orders $j_i$ thus has degree at most $\sum_i j_i$. It vanishes for small $\lambda$, thus for every $\lambda$. This argument needs no global analytic continuation through moving singularities of the leaves.

Set $w=\lambda(t-t_0)$ and let positive $\lambda$ tend to infinity. The reparametrized holomorphic germs converge with all jets to the **vertical** pencils at $t_0$ with the chosen integer slopes and central values, in the period coordinate of $B_{t_0}$. Indeed each input becomes $z(t_0+w/\lambda)+kw$, with $z$ the unperturbed logarithm. On a sufficiently small fixed $w$-disk the centres stay in the chosen smooth chart, and convergence of the jets follows from uniform convergence there. A row of order $j$ is rescaled by $\lambda^{-j}$, so every finite minor still vanishes and vanishes in the limit. The common-kernel criterion applies anew; there is no need to take a limit of nonzero solution matrices. Section 3 excludes (13). Section 5 excludes (14) in the full-support case because the absolute slopes differ. In the relation case it forces $|p|=|q|=1$, hence $T_j=\epsilon S_j+R'$ for a fixed section $R'$. The vertical test also forces $Q_{\rho e}=\epsilon Q_e+R'$ at $t_0$ for all edges. We can choose $t_0$ anywhere on an open disk of regular periods and good fibres. Since there are finitely many permutations, the identity theorem gives one permutation with all these identities as sections. This is exactly (1).

**A fixed full partner.** To obtain finiteness of exceptional pairs, not only a finite vertex deletion, consider also links of a varying bounded sequence to one fixed full factor. First pass once to the finite extension carrying the chosen fixed partner with its given germ. The period image still has finite index and the relative translations contain a full sublattice since the subgroup in the old kernel has finite index. Use the one-phase assertion over this base with the partner literally fixed; fullness and linkage are unchanged by Section 5. Use (14) from the fixed to the moving factor. Complexify only the moving phase, as above. For all sufficiently large **finite** $\lambda$, on a bounded region in the $w$-plane the fixed side is smooth with trivial local system, whereas the moving side has full connected monodromy. Indeed choose paths and small loops to one lift of a transverse vertical collision for each single edge, all in a bounded disk. On this disk the varying logarithm tends uniformly on compact sets to the vertical one, with derivatives; the simple crossings persist and the labels remain distinct. Section 3 applies. A nonzero constant solution on the germ would continue along those loops. At each nearby starting point its image of the fixed $\operatorname{Sym}^2L$ lies in the intersection of all symplectic translates of the moving one, hence is zero. The fixed $\operatorname{Sym}^2L$ on any open germ spans the entire fixed $W$: any linear functional annihilating it continues and kills the full symplectic orbit by fullness of that algebraic partner. This contradicts (14).

Any infinite set of bad pairs either contains infinitely many with one fixed member or a sequence disjoint in vertices (successively discard all edges incident to the chosen vertices if every degree is finite). The preceding arguments and Section 6 exclude both possibilities off the stated symmetries. Individual exceptional sections are likewise finite. Removing them and the endpoints of exceptional pairs, the Lie algebra induction of Section 5 proves Theorem B. The argument does not change when the free rank is zero.

## 9. A signed triangle of discriminant 148

We now construct the example. The next two sections are included to specify the actual period and lattice input; an abstract real multiplication field or an abstract polarization type does not determine the branch arithmetic.

Set $f(X)=X^3-X^2-3X+1$, $E=\mathbf Q[t]/(f)$, and
\[
     a=1-t,\quad c=t^2-t-1,\quad d=5+4t+t^2,\quad \pi=4+t-t^2.
\]
The cubic is irreducible by the rational-root test, with nonsquare discriminant 148 and roots in $(-3/2,-\sqrt2),(0,1),(2,9/4)$. The translate $f(X+1)$ is Eisenstein at two and no odd prime square divides 148, so $O=\mathbf Z[t]$ is maximal. Direct reduction gives
\[
 \begin{gathered}
 N(a)=-2,\quad N(c)=-5,\quad N(\pi)=2,\quad (2)=(\pi)^3,\quad(a)=(\pi),\\
 2a^2+c^2-a^2c=3,\qquad d=f'(t)(t^2-2)=(t+2)^2+1.
 \end{gathered}                                                     \tag{16}
\]
Here $t^2-2$ is a unit, so $d$ generates the different and is totally positive. The pairing $\operatorname{Tr}(xy/d)$ has orthonormal basis $1,1+t,2-t^2$; one can compute $\operatorname{Tr}(x/d)$ by taking the coefficient of $t^2$ in $x/(t^2-2)$ modulo $f$, by Lagrange interpolation. In particular $\mu=2/\pi^2=2-7t+3t^2$ has ideal $(\pi)$ and $\operatorname{Tr}(\mu/d)=15$.

On an $E$-space $T$ with basis $r_1,r_2,r_3$ use the symmetric form $b$ of matrix
\[
               B_0=\begin{pmatrix}2&c&a\\c&2&a\\a&a&2\end{pmatrix}.
\]
Its determinant is two by (16). At the negative root it has signature $(1,2)$, and at the others it is positive definite, by the leading minors. Put $M_i=1-r_i b(r_i,-)$. These integral reflections have product $U=M_3M_2M_1=-D$, with $D$ of determinant one and trace zero by (16). Its eigenvalues are $1,\zeta_3,\zeta_3^{-1}$ by orthogonality. At the first real place the projective $M_i$ act on the hyperbolic plane as half-turns $H_i$ about the distinct positive lines $r_i$; the product is a rotation of order three.

Here is a realization giving actual peripheral paths, rather than prescribing arbitrary positions for four punctures. Let $X$ be the fixed point of $H_3H_2H_1$, $Y=H_1X$, $Z=H_2Y$, so $H_3Z=X$. Coincident vertices would make a product of two distinct half-turns fix an interior point, whereas that product is a nontrivial translation. The vertices are not collinear since their side midpoints are the three independent positive lines. Orient the plane so $X,Y,Z$ run counterclockwise. Starting with the ray $XY$, apply $H_1$, turn clockwise through the interior angle at $Y$ to $YZ$, and repeat at $Z,X$. The final ray is $XY$. Since the half-turns preserve oriented angles, the rotation angle of $H_3H_2H_1$ at $X$ is the sum of the interior angles modulo $2\pi_{\rm circ}$. This sum is in $(0,\pi_{\rm circ})$; order three forces $+2\pi_{\rm circ}/3$.

Glue the halves of each side by its half-turn. The surface has one face, three edges and four vertices, with cone orders $2,2,2,3$, hence is an oriented sphere. The sectors develop to ordinary hyperbolic charts across the seams, cones of angle $\pi_{\rm circ}$ at midpoints and $2\pi_{\rm circ}/3$ at the identified vertex. This defines the complex orbifold and its developing charts; near each cone use the indicated finite uniformizer. Write $b_1,b_2,b_3,\infty$ for the coarse points on the $z$-sphere. From an interior basepoint draw disjoint spokes to the side midpoints in counterclockwise order $1,2,3$, with the gap between $3$ and $1$ towards $X$. Use positive meridians $p_i$, written chronologically, so $p_\infty=(p_1p_2p_3)^{-1}$. Continued developing charts compose on the right by the half-turns, hence continuation around $p_\infty$ acts by $(H_1H_2H_3)^{-1}=H_3H_2H_1$, the positive cone rotation just computed. In flat coordinates continuation acts by inverse parallel transport. Prescribe parallel transport $M_i$ at the finite meridians on the punctured sphere; freeness forces $(M_3M_2M_1)^{-1}=-D^{-1}$ at infinity. The projectivization therefore agrees with the charts. Choose the component of the isotropic conic for which the oriented identification is holomorphic. This linear system has order six at infinity; it is not a linear system on the order-three orbifold.

Give $T_{\mathbf Q}=\operatorname{Res}_{E/\mathbf Q}T$ a weight-two variation using the complex isotropic line of the oriented negative plane at the active place; take the holomorphic component of the conic. The conjugate is its $(0,2)$ line and the orthogonal remainder, including both compact places, is $(1,1)$. Polarize in intersection signs by $-\operatorname{Tr}(b/d)$. Transversality follows by differentiation of isotropy. At a midpoint the limiting line is perpendicular to $r_i$, so $M_i$ fixes its vector, not merely its projective class. The finite cone stabilizers therefore need no character correction on this line.

**Compact transform.** For the related passage from three reflections to unipotents by middle convolution compare [Re, Theorem 4.11]. Here we also need the principal integral lattice and its reductions, which we compute below. Let $s$ vary outside these four points. The punctures $b_i$ here are unrelated to the branch-triple letters used later. Denote by $j$ the inclusion also omitting $s$ in the $z$-sphere and take the sign $\chi$ of $w^2=z-s$. Form
\[
                 W_s=H^1(\mathbf P^1_z,j_*(T_{\mathbf Q}\otimes\chi))(1).   \tag{17}
\]
Take a finite normal cover $C_0$ of degree $l$ killing the four linear inertias with exact ramification indices $2,2,2,6$, for instance by reducing the integral representation modulo a prime separating their finitely many powers. The variation extends across the completed curve by the cone charts. On $C_0$ let $L$ be the extended period line and $Q=L^\perp/L$ in the active summand; $Q^{\otimes2}\simeq\mathcal O$ by the quadratic form. The developing differential $T_{C_0}\to L^\vee\otimes Q$ is an isomorphism off the points over infinity, including at the midpoints. At each point over infinity the coarse coordinate is $v^6$ and the cone coordinate is $v^2$, so the differential has a simple zero. Consequently $\deg K_{C_0}=l/3$ and $\deg L=l/3-l/6=l/6$. Normalize after adjoining $w$. This gives a smooth projective family $C_s$ of connected double covers of $C_0$, with $l$ simple moving zeros and poles of even order six removed by squares. The Galois group of $C_0$ acts fixing $w$; the double cover is independent by the new simple branch.

Before Tate twist, (17) is the invariant part for the first group and the negative part for the deck sign in $H^1(C_s,T_{\mathbf Q})$. Finite pushforward gives precisely the inertia invariants at all missing points. The compact Hodge theorem with polarized coefficients gives weight three, strictness of the filtered de Rham complex and the cup polarization; here the coefficients are nonsingular on smooth projective curves [Sa, Théorèmes 2 and 1(i),(iii), Sections 5.4.3 and 5.3.1; Wu, Theorem 3.3]. The shift by the curve dimension puts ordinary $H^1$ in the degree-zero direct image of a weight-three module; all of it is primitive because $H^3$ vanishes. The finite projector is a Hodge projector. Top type comes from the period line tensored by $K_{C_s}$, of degree $2l/3+l+2l/6=2l$ in total. At the $3l$ points above the three finite cones an invariant section must vanish: the stabilizer has derivative $-1$ but acts by $+1$ on the limiting period line. Hence there is no $(3,0)$ or $(0,3)$.

For clarity the filtration varies holomorphically. Apply relative hypercohomology to the filtered piece $F^2$ of the de Rham complex and then the finite projector. The direct images are coherent by the termwise proper direct image spectral sequence, with differentials linear over the base. Filtered injectivity on each compact fibre gives zero projected fibre cohomology in degrees zero and two because the moving sign kills invariants and dually coinvariants. Multiplication by a base parameter and the restriction exact sequence now give vanishing of the degree-two direct image by Nakayama and a torsion-free degree-one sheaf commuting with restriction. Its map to the flat bundle is fibrewise injective, hence a holomorphic subbundle. After the twist this is $F^1$ of a polarized weight-one variation; transversality is automatic.

## 10. The integral plane and the labelling field

We compute (17) over $E$ first, using parabolic homology, identified with the compact-to-ordinary image by duality. On the affine punctured sphere take chronological loops $p_1,p_2,p_3$ followed by the moving loop $p_*$ of action $-1$. Put $N_i=M_i-1$. A loaded cycle on this free graph has old loads $v_i$ and moving load $\sum_i N_i v_i/2$ by its boundary. Passing to the image in relative homology of the surface with boundary quotients out the invariant peripheral cycles. At old points this leaves labels $N_iv_i=x_i r_i$; there is none at the moving point. Infinity gives the relation
\[
       (x_i r_i)_i=(N_iM_{i-1}\cdots M_1 y)_i,
                  \quad y\in\ker(1+U)=\ker(1-D).
\]
The labels sum to $-2y$, so this is one nonzero relation. Thus the rank is two over $E$.

Here and in (18)–(19) we use homology with the self-dual coefficient system; dualization by the flat pairings gives the cohomological convention. Here is the moving-meridian calculation. Place the moving loop immediately after $p_i$. A positive full twist conjugates both chronological words by $h=p_i p_*$. A conjugate $hph^{-1}$ with load $v$ gives the chain $h(v)+p(M_hv)-h(M_pv)$ since the two actions commute. Using $M_h=-M_i$ and the moving load gives the new old load $-M_i v_i+\sum_{j\ne i}N_jv_j$ in this adjacent ordering. To reach that order the changes $(p_j,p_*)\mapsto(p_*,p_*^{-1}p_jp_*)$ for $j>i$ change the corresponding old loads by a sign. Take a distinguished system $p_1,p_2,p_3,p_*$ in a disk, based outside the supports of the pushes, with the old system as above after forgetting $*$. Put $q=p_*$. In the $i$th reordered system the later old loops are $q^{-1}p_jq$ and $q$ is unchanged. The push $P_i$ is the positive full turn of the adjacent pair, fixing all other loops in this reordered system. In the original system $P_i(q)=p_i q p_i^{-1}$ and $P_i(p_j)=p_j$ for $j<i$; filling $*$ gives the identity on the old group. The conjugator of $q$, after filling $*$, records the trajectory of $*$ based along the access arc of $q$ (transport the arc under the isotopy; the ambiguity is a power of $q$). Thus these are the old positive meridians with a common change of basepoint. In particular the chronological composite sends $q$ to $(p_1p_2p_3)q(p_1p_2p_3)^{-1}$ and the moving meridian at infinity has matrix $(T_3T_2T_1)^{-1}$. The fixed observation point outside the disk gives no extra sign from $\sqrt{z-s}$. Thus with $w_i$ the unit label rows, the operators are
\[
 T_i z=z-\psi(w_i,z)w_i,\qquad
 \psi(w_i,w_j)=\begin{cases}b(r_i,r_j)&j<i,\\-b(r_i,r_j)&j>i,\\0&j=i.\end{cases}     \tag{18}
\]
To check the relation, let $G_0$ be lower unitriangular with entries of $B_0$ below the diagonal. The alternating matrix is $G_0-G_0^t$. In the basis $r_i$ consecutive reflections subtract $y$ with $G_0 y=B_0 x$, by forward substitution. Hence $D=G_0^{-1}G_0^t$ in this basis. The infinity relation is the radical by the label sum. Explicitly $aw_1-aw_2+cw_3=0$.

Take $e=w_1$, $f_0=(w_2-w_1)/c=w_3/a$. Since $(a,c)=O$, the row sum is $\Lambda=Oe+Of_0$, and $\psi(e,f_0)=-1$. This chooses a principal lattice in the rational variation; we do not assert that an unprojected integral cup lattice is self-dual. We obtain
\[
 T_1=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad
 T_2=\begin{pmatrix}1-c&1\\-c^2&1+c\end{pmatrix},\quad
 T_3=\begin{pmatrix}1&0\\-a^2&1\end{pmatrix}.                        \tag{19}
\]
The product $R=T_3T_2T_1$ has determinant one and trace $2-c^2-a^2(2-c)=-1$. Thus $R^2+R+1=0$ integrally. The Lie algebra contains the two elementary directions $E_{12}$ and $a^2E_{21}$ by powers of the unipotents. Brackets give all positive powers of $a^2$ times both directions. These powers span $E$ since $N(a^2)=4$ precludes rationality and $[E:\mathbf Q]=3$. The connected group is $\operatorname{Res}_{E/\mathbf Q}\mathrm{SL}_2$, with commutant $E$.

The pairing $\operatorname{Tr}(\psi/d)$ is unimodular by the different. Any rational flat polarization has the form $\operatorname{Tr}(h\psi/d)$, $h\in E^\times$, by the commutant. All real signs of $h$ agree. Indeed at the first cusp use the upper half-plane convention for the polarized line on each plane. With $Q_\nu=(h_\nu/d_\nu)\psi_\nu$, take $Q_\nu(u,w_1)=1$ and $F^1_\nu=\mathbf C(u+\tau w_1)$ in the convention $iQ_\nu(\ell,\bar\ell)>0$. Then $T_1u=u+(d_\nu/h_\nu)w_1$ and inverse transport continues $\tau$ by $-d_\nu/h_\nu$. For a holomorphic upper half-plane coordinate with real translation $b\ne0$ around a positive loop, its exponential $\exp(2\pi_{\rm circ} i\tau/|b|)$ descends to a bounded nonzero function on the punctured disk with winding $\operatorname{sign} b$. The removable extension excludes negative winding. Since $E$ acts by Hodge maps, rescaling the orthogonal real planes by positive scalars preserves polarization. Thus one overall sign of the unimodular form works.

By [Del, (4.4.3)] applied to the dual integral homological data there is a principally polarized abelian scheme $F$ on this punctured sphere with the self-adjoint $O$-action. Its geometric generic endomorphisms spread after finite cover and shrinking and so commute with the connected group. Consequently $\operatorname{End}^0 F_{\bar k}=E$ and $\operatorname{End} F_{\bar k}=O$ by maximality. It is absolutely simple, since a proper abelian subvariety would give an idempotent up to isogeny.

Use the unimodular form to identify the dual lattice modulo two with $\Lambda/2\Lambda$; by Riemann existence the finite monodromy action is the generic Galois action. On $M=F[2]=\Lambda/2\Lambda$, $U=F[\pi]=\pi^2M$ is a binary isotropic plane with $U^\perp=\pi M$. On $U\simeq\Lambda/\pi\Lambda$, (19) gives two different transpositions and identity, with a three-cycle at infinity. The completed splitting curve has degree six and total defect $3+3+0+4=10$, so genus zero. On it put the three-cycle and one transposition in coordinates $\xi\mapsto\omega\xi,1/\xi$ by using the two fixed points of the rotation. Making an affine change of the coarse coordinate (and the same change in $z$) gives $s=\xi^3+\xi^{-3}$, and the fixed field of inversion has $u=\xi+\xi^{-1}$ with $s=u^3-3u$. The remaining puncture $b_3$ is the image of a free orbit, not a freely specified cross ratio.

On $M$ the third operator is the symplectic transvection in $\pi^2 f_0$: $a^2$ generates $(\pi^2)$ and $x\mapsto\operatorname{Tr}(\pi^2x/d)$ modulo two is the nonzero functional on the residue field by perfection. Its conjugates give all three nonzero directions of $U$. On $M/U$, $T_3$ dies and the other two involutions have product of order dividing three; the quotient $M/\pi M$ still sees $S_3$. Thus $M/U$ has the **same** splitting field as $U$. This is not the full field of $M$, on which $T_3$ acts nontrivially.

## 11. From a plane quartic to the genus-four cover

By the classical genus-three Schottky theorem an indecomposable principally polarized threefold is geometrically a Jacobian [LRZ, Section 1]. A hyperelliptic genus-three Jacobian has the even-subset module on eight letters. An order-three permutation fixes at least two letters and hence a nonzero pair. This is impossible for $R$ on $M$, since $R^2+R+1=0$ and its action has order three even modulo two. The permutation model is faithful since each pair represents its class uniquely in size two. In this excluded case the hyperelliptic clause of [LRZ, Theorem 1.1.1] gives the curve over $k$; a descent sign would not affect two-torsion anyway. By Serre's descent theorem [LRZ, Theorem 1.1.1], there is a smooth plane quartic $H/k$ with $A=JH$ the possible quadratic twist of $F$. The central twisting sign commutes with $O$, so the self-adjoint $O$-action on $A$ remains defined over $k$. The sign changes neither two-torsion nor its pairing. The geometric automorphism group of $H$ is trivial: a polarized unit of a totally real field with identity Rosati involution is $\pm1$, projectively trivial on the canonical plane. Retain $M,U$ for the unchanged two-torsion data.

**The residual pair.** Use additive notation in the Picard torsors. The theta divisor $\Theta=W_2(H)$ in $\operatorname{Pic}^2 H$ is the smooth symmetric square, since no degree-two divisor moves. At $Z$ its conormal is $H^0(K_H-Z)$, by restriction of differentials, also for a nonreduced length two. Consider
\[
                       \bigcap_{0\ne h\in U}(\Theta+h).             \tag{20}
\]
For a theta characteristic $d'$ the function $q_{d'}(x)=h^0(d'+x)+h^0(d')\bmod 2$ refines the binary Weil form, has Arf invariant $h^0(d')\bmod2$, and changes by pairing with the translating point [Mu, Fa]. Its restriction to $U$ is linear. An even characteristic in (20) would require all three nonzero values to be one, impossible. An odd characteristic belongs exactly when the restriction is zero. In a symplectic basis starting with the two isotropic directions, the last symplectic pair must then have both values one for odd parity, leaving two free bits. The four solutions form a single $U$-torsor. Each transvection in $h\in U\setminus0$ acts there by translation by $h$, since it adds $(1+q_{d'}(h))\langle h,-\rangle$.

These four bitangents contain no concurrent triple. A centre of two distinct bitangents is off $H$ by uniqueness of the tangent. With centre $[0:0:1]$ depress the monic equation in $z$ to $z^4+a_2z^2+a_3z+a_4$. Along a bitangent through the centre this is the square of a quadratic with zero linear coefficient, so the binary cubic $a_3$ vanishes in that direction. Four concurrent lines force $a_3=0$, giving a forbidden involution. Three would give another triple by a **Galois element acting as** a nonzero translation of this torsor, with two shared lines and the same centre. It follows that the three conormals in (20) at each of the four points are independent, so these are transverse isolated points.

For any nonconstant map from a smooth projective curve $Y$ to $A$, with induced homomorphism $v:JY\to A$, the degree of the theta class pulled back is
\[
         \tfrac12\operatorname{Tr}_{H_1(A)}(vv^\dagger)
           =\operatorname{Tr}_{E/\mathbf Q}(vv^\dagger)\ge3.       \tag{21}
\]
Indeed integrate the pullback of the sum of the dual symplectic basis wedges: the two trace blocks for the symplectic adjoint give equal contributions. The rational space is of rank two over $E$. Simplicity makes $v$ surjective, so $vv^\dagger$ is totally positive by the polarization metric and is integral; its three eigenvalues have positive integral product. Apply the arithmetic-geometric mean. The complex calculation applies over the geometric function field by descent to a finitely generated subfield and embedding in $\mathbf C$.

Two of the translates meet properly since $\Theta$ is irreducible with trivial translation stabilizer. Their intersection cycle has theta degree six. Components not in the third already spend at least four units there at the transverse points. A component in the third would cost at least three more by (21). Thus (20) is a complete intersection of length six. Residuation $d'\mapsto K_H-d'$ preserves it by Riemann–Roch; all fixed points have been counted with multiplicity one. The residual length two is therefore a reduced pair $D,D'=K_H-D$ with $2D\ne K_H$.

**The normalized pair curve.** The pencil $|2D|$ has two sections by Riemann–Roch. For $0\ne h\in U$ let $Z_h$ be the unique effective divisor of class $D+h$. The three $2Z_h$ are members. Two $Z_h$ cannot share a point: the remaining two distinct points would differ by two-torsion and give a degree-two map. Thus this pencil is base-point-free. On an ordinary four-letter fibre take the six pairs and the three complementary partitions, and normalize the associated covers of the line. Complement gives a double cover $C_D\to B_D$ with involution $\sigma$. The four-letter group is transitive and primitive, since a system of two-element blocks would give a degree-two map from $H$ and an involution. It therefore acts transitively on the three partitions and has order divisible by twelve, so is $A_4$ or $S_4$, transitive also on pairs.

The four possible inertia types $211,31,22,4$ give defects $(2,1),(4,2),(2,0),(4,1)$ on the six and three sheets, respectively, by applying the permutations to pairs and partitions. The total original defect is twelve. If $e$ counts the last two types, precisely the even fibres, the two defects total $24-2e,12-2e$. Thus $g(C_D)=7-e$, $g(B_D)=4-e$. At each even fibre $2Z_i$ the two complement-stable inertia orbits give two distinct fixed points **on the normalization**, both limiting to $Z_i$ in the symmetric square, including when $Z_i=2p$. For $(12)(34)$ the two stable orbits are $\{13,24\}$ and $\{14,23\}$; for $(1234)$ they are the sides and the diagonals. The orbits, not their limiting effective divisors, index normalization points. The other types have none.

The letter-in-pair incidence $I:A\to JC_D$ satisfies
\[
         I^\dagger I=2,\qquad II^\dagger=1-\sigma,\qquad \sigma I=-I.     \tag{22}
\]
Indeed the two products of flag matrices are $2\operatorname{Id}+\mathbf1$ and $\operatorname{Id}-\sigma+\mathbf1$, with the all-ones correspondences through the line. The image is the Prym. Its type is $(1^{e-1},2^{4-e})$ by the branched calculation of Section 2. Thus the kernel lies in $M$ and has order $2^{e-1}$. It contains all differences $Z_i-Z_j$: on the normalized flag with maps $a_0,b_0$ to $H,C_D$ and $g_0:C_D\to\mathbf P^1$, the equality $(b_0)_*a_0^*(2Z_i)=2g_0^*y_i$ follows by pullback of the even member at $y_i$ and $\deg b_0=2$. Cancel two in the free divisor group, not in a Jacobian.

**Descent.** The pair curve is the normalization of the reduced $\Theta\cap(2D-\Theta)$. Indeed each effective pair there has a unique residual pair and determines its member; every subdivision at a special member is a limit by separating the sheets locally. The pair map to the Picard torsor induces $I^\dagger$. Residuation $z\mapsto K_H-z$ to the other model would change sign; composing with the other complement instead gives translation $z\mapsto z+D'-D$. This preserves the centered map $f:C\to A$, $z\mapsto z-D$, and both involutions correspond to negation. Translation differences satisfy the cocycle condition. Equivalently normalize the reduced $ (\Theta-D)\cap-(\Theta-D)$ in $A$. So $C,B=C/\sigma,f,I$ descend to $k$ with $f_*=I^\dagger$, without a chosen rational pencil.

Now $3\le e\le4$. If $e=4$ the kernel is a Galois-stable binary three-space, impossible since $R^2+R+1=0$ makes every stable space a vector space over $\mathbf F_4$. Thus $e=3$, $\ker I=U$ by the differences, and the genera are four and one. The six ramification points are in three equivariant two-point blocks indexed by $h\ne0$ in $U$, on which $f$ takes the value $h$.

Write $\eta$ for the branch half-bundle on $B$ of degree three. The doubled principal class on $A$ has a rational line bundle via the Poincaré bundle along $(1,\lambda_A)$. Its pullback by $t f$ has degree $4\operatorname{Tr}(t^2)=28$ by (21),(22). Taking the norm to $B$ preserves degree, so subtracting $9\eta$ gives degree one and a rational origin by Riemann–Roch. Since $U=A[\pi]$, the map $I$ factors as $i_0\pi$ for an isomorphism onto the Prym. Thus $i_0^\dagger i_0=\mu$. By (4) we can choose $i_S:A\hookrightarrow JX_S$ onto the second Prym with $J_S i_0=i_S\mu$ and $i_S^\dagger i_S=2/\mu=\pi^2$. In these identifications $J_S I=i_S\circ[2/\pi]$, of degree $N(2/\pi)^2=16$ onto the second Prym, whereas $j_S$ in (4) has degree four. The polarization pullback is $(J_S I)^\dagger(J_S I)=(2/\pi)^2\pi^2=4$.

## 12. The branch triples and the odd-primary correction

The intersection of the complementary factors of $JC$ identifies $B[2]$ with $\ker\lambda_0=A[\pi]=U$. In particular $j(B)$ is nonconstant: an isotrivial elliptic curve over complex constants is an origin-preserving twist of a constant curve by a cyclic group, not giving this $S_3$ image. We explain why block labelling gives two triples, a fact not implied by the polarization type.

The binary symplectic space $P_0[2]/\ker\lambda_0=M/U$ has the pairing induced by $\langle x,\mu y\rangle$ in the principal notation. It is equivariantly the even subsets of the six branch points modulo complements. Indeed, take the ramification subdivisor of a subset and subtract the pullback of a half of the corresponding divisor class on $B$. Its norm is zero, it is two-torsion, and changing the half changes the result by a pullback from $B[2]$. Addition is symmetric difference modulo these pullbacks. The full subset vanishes by the branch half-bundle. If a subdivisor class comes from $B$, the stabilizer signs of its natural linearization must be constant at all fixed points: two linearizations of a line bundle differ by a common character. But the signs are negative exactly on the chosen subset. This proves injectivity modulo complements and equality by dimension. For the pairing take a path joining two branch points. The difference of its two lifts is an anti cycle; its half represents the pair class modulo pullbacks, by subtracting half the transfer from one lift in Abel coordinates. Indeed the transferred path represents pullback of the endpoint difference, and changing the half is the indicated two-torsion ambiguity. Interior crossings contribute twice and common endpoints once. This gives the dot product on the generating pairs.

The action on six letters is faithful on pair classes. By Section 10 its image is $S_3$, mapping isomorphically to the block action. A transposition reversing the two letters of the fixed block would be three swaps. Then every even subset has even intersection with its translate. But for $T_1$ choose $x$ with $\psi(w_1,x)=1$; the pairing with its transform is $\operatorname{Tr}(\mu/d)=15$ modulo two. Hence the fixed block is pointwise fixed. We obtain two equivariant triples $a_i,b_i$ with exact fields of the corresponding labels, over the same $L=k(B[2])$.

Three disjoint pairs cannot have a common sum $S$. Otherwise $3[0_B+S]=2\eta$ in $\operatorname{Pic}^6B$. The involution $z\mapsto S-z$ preserves the branch divisor and pulls $\eta$ back to $3S-\eta=\eta$. It lifts over the algebraic closure since the identifying scalar on the branch section has a square root. Its action on the polarized Prym is $\pm1$ by the totally real endomorphism field. Adjusting by $\sigma$ gives a nonidentity automorphism fixing the three anti differentials. The quotient by the finite cyclic group it generates would have genus at least three, contradicting $6\ge2(2\cdot3-2)$ in Riemann–Hurwitz. In particular the diagonal sums $a_i+b_i$ are distinct, since two equal ones would force all three equal by $S_3$.

**Torsion over the splitting field.** The next argument works whenever there are two such triples and distinct diagonal sums. If a point of order four were defined over $L$, its conjugates would double onto generators of $B[2]$, hence generate $B[4]$ by reduction. The action lifts the binary one to $\mathrm{SL}_2(\mathbf Z/4)$ by the Weil pairing, as the constants contain the roots of unity. A transposition lifts to an involution $g$ with $2I=(\operatorname{tr}g)g$ by Cayley–Hamilton. Reduction first gives even trace; trace zero modulo four is impossible and trace two forces trivial reduction. Thus the two-primary part over $L$ is exactly $B[2]$.

For each odd prime $p$, write $H_j=B(L)[p^j]$ for any finite layer. If $H_1=0$, all layers vanish. If it has dimension one, a transposition acts on it by a sign. If dimension two, the full $p$-torsion is present; the determinant is one and an involution in odd characteristic is diagonalizable with equal signs. All transpositions have the same sign $\epsilon$ by conjugacy. On **each** $H_j$ the complementary projectors
\[
                       (1+\epsilon\tau)/2,\qquad(1-\epsilon\tau)/2
\]
are defined for a transposition $\tau$, without any freeness assumption. A nonzero opposite summand contains a point of order $p$, by multiplying a point of order $p^h$ by $p^{h-1}$. This contradicts its action on $H_1$. Thus the sign persists at every layer and $A_3$ acts trivially on all odd torsion. This includes $p=3$, where lifting the identity for an order-three automorphism by a coprime-order argument would be invalid.

If both triples were torsion, their odd parts would each be constant. Their two-parts must each be the identically indexed triple of nonzero binary labels: the stabilizer fixes only one nonzero label and the triple is not constant. The diagonal sums would agree. Hence at least one triple is nontorsion. Its trace is either nontorsion over $k$ or its span modulo torsion is the standard rational $S_3$ plane by the permutation module. In the latter case rank grows by at least one over the indicated cubic and two over $L$. This does not decide the rank over $k$.

This reasoning does **not** say that differences of nontorsion conjugates cannot be torsion. On $\mathbf Z P\oplus(\mathbf Z/3)T$ the maps $r(P)=P+T$, $r(T)=T$, $s(P)=P$, $s(T)=-T$ satisfy $r^3=s^2=1$, $srs=r^{-1}$. The subgroup $A_3$ acts trivially on the odd torsion, but $s$ negates $T$ and the affine orbit of $P$ is not trivial.

**Single graph even without the stronger lattice test.** Assume the two triples and the preceding no-three condition. Two competing edges have the same individual stabilizer since a competitor is unique. A competitor of $a_i b_j$, $i\ne j$, must therefore also be off-diagonal. Among disjoint alternatives only $a_j b_i$ avoids three equal sums by cycling labels. That equality forces $b_i=a_i+c$ for all labels with $0\ne c\in B(k)$. Otherwise the six off-diagonal edges form a connected hexagon. In the translate case competition among the two triangles and the matching can only be among $a_i a_j,b_i b_j,a_k b_k$ with $k$ the third index. Equality of the first two would give $2c=0$, impossible over $k$. An equality involving the last gives $a_i+a_j-2a_k=\pm c$ for all permutations with one fixed sign, hence $3(a_i-a_j)=0$. Since $A_3$ fixes these differences, the three cyclic increments agree; the left side is zero. This contradicts $c\ne0$. Thus the two triangles and the matching are single in this case.

## 13. The fifteen targets and the absence of reflections

We give the extra integral argument for the actual example. Suppose two pairs collide identically at a pencil $S$. There are exactly two by Section 12. If the stabilizer of each of these two edges is trivial they are $a_i b_j,a_j b_i$ with unused pair $a_k b_k$. Otherwise they are two of $a_i a_j,b_i b_j,a_k b_k$. In both cases the matching completed by the unused pair contains exactly one diagonal pair, and the stabilizer of the sum has order two. In the first case the exchanging transposition doubles the trivial stabilizer; in the second the group contains the order-two stabilizer with index at most two, and $S_3$ has no order-four subgroup.

Normalize the four choices and their quotient at this pencil, writing the resulting curves $Y,Z$. The two unused branches remain simple on the quotient line. More explicitly the local defects on $Y,Z$ are $(2,1)$ for an ordinary unpaired upper branch, $(1,0)$ for a lower branch alone, $(3,1)$ for a common branch and $(2,0)$ for a paired ordinary value (both bits flip). These exhaust the possibilities. There is transitivity by an ordinary flip and side exchange, or a four-cycle. With $h$ unused marks at common branches, the total defects are
\[
          (2-h)(2,1)+(4-h)(1,0)+h(3,1)+2(2,0)=(12,2).
\]
Thus $Y$ has genus three and is hyperelliptic over a genus-zero quotient. This normalization is defined over the sum field.

Membership still gives $j^*\lambda_Y=2\lambda_0$ on $P_0$, by the same count on a dense open, now with $j:P_0\to JY$ of degree sixteen. Indeed for the full incidence $J:JC\to JY$ the ordinary count gives $J^\dagger J=1-\sigma$. On $P_0$ this is twice the inclusion in $JC$, even though $\lambda_0$ is not principal. Thus the kernel of $j$ lies in $P_0[2]$ and contains $U$. In $V=M/U$ the kernel plane $W$ contains the two colliding pair classes. Indeed membership of the pullback of a point of $B$ is the whole four-sheet fibre, first on the ordinary locus and then on all effective divisors by continuity on symmetric powers. Twice the image of either ramification point of a colliding pair is that same fibre. Cancel two on divisors, so the sum of the two images is the whole fibre; subtracting a pullback of degree one gives zero in the Jacobian. Thus the three nonzero classes of $W$ are precisely the completed matching.

Write $\mathcal O=O\otimes\mathbf Z_2$, so $V=\Lambda_2/\pi^2\Lambda_2$ with $\Lambda_2=\Lambda\otimes\mathbf Z_2$. In the even-subset model choose the representative even on both triples. This writes $V$ as the orthogonal sum of two standard binary planes. The stable isotropic plane $\pi V$ is the diagonal: it is simple, neither projection can vanish by nondegeneracy on a summand, and the equivariant isomorphism is unique since $S_3=\mathrm{GL}_2(\mathbf F_2)$. Its nonzero classes are the diagonal pairs by complements. Hence $W\cap\pi V$ and the image of $W$ modulo $\pi V$ are lines. Multiplication by $\pi$ identifies the quotient with $\pi V$; the two lines so compared coincide, because both are fixed by the transposition stabilizing the sum. Indeed a transposition fixes exactly one nonzero vector on either simple binary plane. For $w\in W\setminus\pi V$ we have $0\ne\pi w\in W\cap\pi V$, so $w,\pi w$ are a binary basis. Thus $W$ is a free line over $\mathcal O/\pi^2$, not just a binary plane.

Choose a symplectic basis $e_1=w_1,e_2=w_2/h$ with $h=\psi(w_1,w_2)$. Conjugate the collision if necessary to put the residual line at $e_1$. Its lift modulo $\pi^2$ is generated by $f_1=e_1+\epsilon\pi e_2$, $\epsilon=0$ or $1$. In the rational plane identified by $j$, the target lattice is
\[
               \tfrac12(\mathcal O f_1+\pi^2\mathcal O e_2).
\]
Here $M=\Lambda_2/2\Lambda_2$ via $z\mapsto z/2$, and the preimage in $\Lambda_2$ of $W\subset\Lambda_2/\pi^2\Lambda_2$ is $\mathcal O f_1+\pi^2\mathcal O e_2$. As $j$ is defined over the label splitting field, it identifies the rational representations there, so elements fixing all labels act on this very over-lattice. We need only the conjugates of $T_3$ to be defined over this field, not the conjugating words. In these coordinates its principal form is the trace determinant divided by $d$ up to the common sign since $(2\mu)\pi^2/4=1$.

Write $w_3=\pi(xe_1+ye_2)$. In $\mathcal O/\pi^2=\mathbf F_2[\pi]/(\pi^2)$, the entries $x,y$ form a binary basis. To see this multiply the transvections in (18) and use trace $-1$:
\[
                h^2+\pi^2(h^2x^2+y^2-h^2xy)=3.
\]
Write $h=1+\pi r$, subtract one and divide by $\pi^2$. Modulo $\pi^2$ this yields $r^2+x^2+y^2-xy=\pi$, because $2r/\pi\equiv0$ and $2/\pi^2=\mu\equiv\pi$ modulo $\pi^2$. Only $xy$ can contribute a linear term, proving independence. The first two operators reduce modulo $\pi^2$ to the constant elementary matrices, since $h^2=1$ there. They generate $\mathrm{GL}_2(\mathbf F_2)$, transitive on ordered binary bases. Conjugating $T_3$ by their words realizes directions $(x,y)=(\pi,1),(\pi,1+\pi)$ modulo $\pi^2$. All these conjugates lie in the kernel on the labels and hence act over the splitting field. We may delete further bad values before lifting loops.

In the basis $f_1,e_2$ replace $y$ by $y'=y-\epsilon\pi x$, which has the same residue here since both chosen images have $x\equiv\pi$. On the target lattice the matrices have the form
\[
        \begin{pmatrix}1+\pi^2xy'&-\pi^4x^2\\(y')^2&1-\pi^2xy'\end{pmatrix}.
\]
Modulo two they therefore give lower shears of parameters $1$ and $1+\pi^2$, hence also $\pi^2$. Signs from a twist disappear. Put $\ell(z)=\operatorname{Tr}(z/d)\bmod2$ on $O/2$, so $\ell(\pi^2)=1$ by perfection. An invariant quadratic refinement would satisfy $q(0,vX)=\ell(vX^2)$ under the lower shear of parameter $v$, by evaluation at $(X,0)$. Taking $(v,X)=(1,\pi^2)$ and $(\pi^2,1)$ gives contradictory values for $q(0,\pi^2)$. But the unique geometric hyperelliptic pencil of $Y$ is a theta characteristic, so its parity refinement is invariant. Equivalently on even subsets of the eight Weierstrass points, $I\mapsto |I|/2\bmod 2$ is unchanged by complements and permutations, and its polar form is the dot product by symmetric difference. This contradiction proves that all fifteen sums are distinct.

Finally a translation preserving the six marks has order dividing six. An order-two subgroup would duplicate sums of pairs from different orbits; an order-three subgroup gives three equal cross sums of the two three-orbits. A reflection $x\mapsto c-x$ has at most four fixed marks. With zero or two fixed marks it repeats a pair sum. With four, these form a coset of $B[2]$ and again give repeated sums. Thus (1) is trivial. This is a separate argument for signed indices. In general, for marks $0,h,P,-P,10P,-10P$ with $h$ nonzero two-torsion and $P$ nontorsion, only the two opposite pairs have repeated sum; the single graph is connected, but negation links $S,-S$. Such sections exist after finite extension of a nonisotrivial elliptic example: on a good complex fibre choose an infinite-order point and use its fixed affine abscissa in a Weierstrass chart, adjoining the ordinate. Torsion would specialize to torsion. A branch half-bundle can also be acquired by finite extension. Hence the signed conclusion is not a formal consequence of positive growth.

## 14. Hodge groups, isogenies and divisor classes

Fix a finite list of distinct eligible sections in Theorem C. All assertions here are at a very general common base point unless stated otherwise. Work first over a common finite cover. Write $A_i=JD_{S_i}$ and use the Hodge group generated over $\mathbf Q$ by the Hodge circle, not the group of similitudes. The joint Hodge group of $B,A,A_1,\ldots,A_r$ is
\[
       \mathrm{SL}_2\ \times\ \operatorname{Res}_{E/\mathbf Q}\mathrm{SL}_2
                            \ \times\ \prod_{i=1}^r\mathrm{Sp}_4 .        \tag{23}
\]
Indeed the elliptic projection has connected monodromy $\mathrm{SL}_2$ by nonconstant $j$. For $A$ it is the group in Section 10, unchanged by the descent sign. The last projections collectively give the product of Theorem B, or of A on the positive tail. No simple Lie factor of type $C_2$ links to one of type $A_1$. Over $\mathbf C$ a link of the elliptic plane to one of the three planes of $A$ would by rationality and Galois transitivity link it to all three, impossible since those three already have full product. This proves the full connected monodromy assertion by the Lie argument of Section 5. Normality [And] gives containment in the very general Hodge group. Conversely the polarizations and the self-adjoint $E$-action bound that group by (23): the three eigenspaces are mutually orthogonal symplectic planes. This gives equality. A joint Mumford–Tate group in weight one also has the common weight homotheties; it does not have unrelated multipliers.

The decompositions of Section 2 give (23) on the Jacobians by restriction to the factors present. Repeated copies of a simple factor have diagonal action on those copies, in particular **all** copies of $A$ share the same group. The commutant and the weight-one equivalence with abelian varieties up to isogeny give
\[
 \operatorname{End}^0(B)=\mathbf Q,\quad \operatorname{End}^0(A)=E,\quad
 \operatorname{End}^0(A_i)=\mathbf Q,\quad
 \operatorname{Hom}(A_i,A_j)\otimes\mathbf Q=0\quad(i\ne j).
\]
All simple types here are pairwise nonisogenous and each $A_i$ is simple by the idempotent criterion. For multiplicities $m_0,m,m_i$ the rational endomorphism algebra of the corresponding product is
\[
          M_{m_0}(\mathbf Q)\times M_m(E)\times\prod_i M_{m_i}(\mathbf Q),
\]
omitting zero multiplicities. For products of the $A_i$ alone the integral ring is $\prod_i M_{m_i}(\mathbf Z)$, since the only order in $\mathbf Q$ is $\mathbf Z$. These formulas apply also at the geometric generic point by spreading over finite covers. In particular distinct $JX_{S_i}$ cannot be isogenous: the simple two-dimensional constituent is different. This implies nonisomorphism of the curves without a uniqueness assumption on principal polarizations.

**What needs joint monodromy?** Divisor generation alone also follows from earlier results. The individual monodromy groups already give the individual endomorphism fields above, by the same upper and lower bounds on each Hodge group. Thus the simple factors are of Albert type I and have dimension at most three. Each satisfies condition (D) of [MZ, (1.8), Theorem (0.1)(iv)]: rational Hodge classes on every power are generated by divisors. Hazama's product theorem [Ha], in the form [MZ, Theorem (3.2)(i)], preserves (D) under products of such varieties, since neither side has a type IV factor. Part (ii) also allows adjoining a CM variety satisfying (D) to such a product satisfying (D); we need only (i). Pullback along an isogeny and a quasi-inverse shows that (D) is isogeny invariant. This argument allows isogenous factors and hence does not establish $\operatorname{Hom}(A_i,A_j)=0$ for $i\ne j$. The joint calculation proves that vanishing and identifies the separate factors in (23), giving the following direct proof as well.

For the Hodge classes, cohomology of each abelian product is the exterior algebra on degree one. Over $\mathbf C$ distribute tensor slots among the independent standard symplectic representations in (23), with their multiplicity spaces. By the first fundamental theorem for the symplectic group [We], invariants are spanned by complete pair contractions on matching slots. Passing to exterior powers by alternation gives products of degree-two invariants. These individual complex contractions need not be rational. Invariants commute with scalar extension, being the kernels of the rational Lie algebra action for a connected group. In each degree the image of multiplication of rational degree-two invariants therefore spans after complexification and so is the entire rational invariant space. Degree-two rational Hodge classes are algebraic by Lefschetz $(1,1)$. This proves generation and rational algebraicity on all those abelian products.

For each curve use an Abel map to its Jacobian. Pullback is an isomorphism in degree one, and surjective in degree two by the positive degree of the theta restriction; degree zero is immediate. Künneth gives surjectivity for mixed products, retaining any abelian factors. A surjection of polarizable pure rational Hodge structures splits by an orthogonal complement for a polarization. Thus rational Hodge classes lift to rational Hodge classes, and the divisor products pull back algebraically. No conjectural Hodge projector on general varieties is used.

A division hull as above is countable. There are only countably many finite lists with repetitions, finite covers needed to spread them, and tensor degrees. For each list remove its finitely many bad base points and the countable Hodge exceptional set (on a curve one can also use the proper analytic zero sets of rational flat Hodge conditions in countably many charts). Finite images of these exceptional sets downstairs remain countable. Choosing compatible lifts of a very general common base point gives the simultaneous conclusion, and including all compatible conjugate choices requires only countably many more lists. This need not be a single open set: on a regular Betti disk the rational Betti values are dense. There $P$ specializes to torsion and different large indices can yield the same pencil, if the corresponding fibre is good. Field-of-definition statements for a section are not assertions of genericity of an arithmetic specialization.

## 15. Correspondences and limitations

Retain the distinct eligible sections and the very general common fibre (or geometric generic point) of Section 14. Use $J_0=JC$, $J_i=JX_{S_i}$ for $i>0$, with $i_j:A\hookrightarrow J_j$ the embeddings of Section 11. Write $d_0=\mu$, $d_i=\pi^2$ for $i>0$, and $Y_0=B$, $Y_i=A_i$. In this section the symbol $J_j$ denotes an abelian variety, not the membership homomorphism $J_S$ of (3). One has the **integral** formulas
\[
 \begin{aligned}
 \operatorname{End}J_j
    &=\{(a,n)\in O\times\mathbf Z:a\equiv n\pmod{d_jO}\},\\
 \operatorname{Hom}(J_i,J_j)&=i_j O i_i^\dagger\quad(i\ne j).
 \end{aligned}                                                  \tag{24}
\]
The addition isogeny $A\times Y_j\to J_j$ has graph kernel matching $A[d_j]$ to $Y_j[2]$. Endomorphisms preserve both embedded factors by nonisogeny, and integral pairs descend precisely by preservation of this graph. The annihilator of $A[d_j]$ is $d_jO$, by factorization through the isogeny $[d_j]$. A cross map kills $Y_i$ and lands in $A$ inside $J_j$. The quotient by the connected $Y_i$ is $A$ via $i_i^\dagger$ by duality, proving (24). In particular the restriction ideal on the common factor depends on the **source**. For a product of these full Jacobians the integral endomorphism ring is the corresponding block matrix ring in these Hom groups with ordinary composition.

All the cross maps are actual curve correspondences. For $a\in O$ put $C_{ji}(a)=i_j a i_i^\dagger$. Use $\lambda_L(x)=t_x^*L\otimes L^{-1}$ and let $\mathcal P$ be the normalized universal bundle on $A\times A^\vee$. On $A\times A$ put $b(x,y)=(x,-\lambda_A y)$. Pull back $b^*\mathcal P$ along the two Abel maps composed with $a i_i^\dagger$ and $i_j^\dagger$, respectively. Since pullback by the target Abel map composed with $\lambda_{J_j}$ is $-1$ [Ik, Lemma 4.1], the homomorphism induced by this divisor is $i_j a i_i^\dagger$. Changing basepoints only adds factor divisors. One has
\[
 C_{kj}(b)C_{ji}(a)=C_{ki}(b d_j a),\qquad C_{ji}(a)^\dagger=C_{ij}(a).
\]
Membership is $C_{i0}(1)$ by (3),(4) and Section 11. For distinct $i,j>0$ the composite through the genus-four curve is $C_{ji}(\mu)$. Its $O$-multiples form a sublattice of index two in $\operatorname{Hom}(J_i,J_j)$, since $N(\mu)=2$. The primitive comparison $C_{ji}(1)$ uses the principal class on the underlying threefold, not just repeated membership. Its transpose product acts by $d_i d_j=\pi^4$ on the shared threefold for $i,j>0$, nonrational since its norm is $16$, not a rational cube. By contrast each membership return is twice the identity there. This distinction produces a non-scalar algebraic operation on the common factor without identifying independent genus-two factors.

For clarity, principal polarizations on an individual $J_j$ up to isomorphism can also be counted. Rosati for the canonical one is the identity on $E\times\mathbf Q$. A principal polarization relative to it is a positive symmetric unit $(a,1)$ of (24), by the Riemann bilinear relations, modulo $(u^2,1)$ with $u\in O^\times$ congruent to one modulo $d_j$. The signs of $-1,t,t-2$ are independent at the three real places, so by the unit theorem every totally positive unit is a square. All such squares are one modulo $\pi^2$. The unit image modulo $\pi^2$ has order two since $N(t-1)=2$, and the kernel of squaring on $O^\times$ is $\{\pm1\}$, both of which reduce to one modulo $\pi^2$. Hence there is one class on $J_0$ and two on $J_j$ for $j>0$, represented by $(1,1)$ and $(t^2,1)$. Neither splits as a polarized product since the order has no nontrivial idempotent. Counting polarizations by itself does not decide the Schottky problem for a second class.

Finally, consider a Picard-one K3 surface with transcendental space $T$ of rank 21 and totally real cubic Hodge endomorphism field $E'$. The Hodge group on $T(1)$ has complex Lie algebra $\mathfrak{so}_7^3$ by [Za]. It cannot be a subquotient construction from the finite product Hodge structures above: a faithful action on such an object would make its Hodge Lie algebra a quotient of a Lie algebra with only simple factors of types $A_1,C_2$. In particular the matched adjoint of dimension $3\binom72=63$ cannot be obtained either. Tate twists do not alter this obstruction. A shared real multiplication field does not give a Hodge identification. This concerns a tensor category of fixed fibres, not all cohomology of total spaces varying over a base. We assert neither full integral nor arithmetic monodromy, nor the rational Hodge conjecture for general K3 products or general varieties.

## 16. The special Prym fibre and a second polarization

We record two geometric refinements over $\bar k$. Neither is needed for Theorem B. Write $P_0=(A,\mu)$ and $P_*=(A,\pi^2)$, suppressing the principal identification. The fibre of the **coarse** Prym map of smooth double covers of genus-two curves ramified in four points over $P_*$ is isomorphic to
\[
                           B\setminus\mathcal Q .                    \tag{25}
\]
In particular this special real multiplication example has the fifteen deletions familiar for a generic fibre [FNS, Theorems 0.1(d) and 5.2, Remark 5.1]. The assertion is about covers up to isomorphism, with neither labels nor a specified identification of their Pryms. It is not an assertion about the compactified Prym map.

**Three principal quotients.** For $0\ne h\in A[\pi]$ the order-two quotient of $P_0$ by $h$ has a principal polarization pulling back to $\mu$: extend the alternating form to the over-lattice of index two given by that isotropic cyclic subgroup. None is a hyperelliptic Jacobian. By conjugacy use $h=e/\pi$ modulo the original lattice of Section 10. In the enlarged basis $e/\pi,f_0$ put $R_2=O/2=\mathbf F_2[\pi]/(\pi^3)$ and $\ell(z)=\operatorname{Tr}(\mu z/(\pi d))\bmod2$. The pairing $\ell(xy)$ is perfect, $\ell(\pi)=\ell(\pi^2)=1$ by (16) and perfection on the socle. Both $T_1,T_3$ fix the label, and on this lattice their binary actions are upper and lower shears of parameter $\pi$, since $a^2/\pi=\mu\equiv\pi\bmod2$. An invariant quadratic refinement $\ell(xy)+\ell(rx)+\ell(sy)$ must have $r,s\equiv\pi\bmod\pi^2$: invariance requires $\ell(r\pi y)=\ell(\pi y^2)$ and similarly for $s$, evaluated at $1,\pi$. Its Arf invariant is $\ell(rs)=1$ by translating the split form. There is no invariant even refinement. A hyperelliptic genus-three Jacobian would have the invariant even refinement from the unique degree-two pencil, by Torelli and parity, whether or not a divisor representative had descended.

**The reverse construction.** Apply the four-choice construction to any such $X\to D$ over the hyperelliptic line of $D$. Let $m$ be the number of conjugate pairs among its four branch points. At an ordinary fibre with two upper branches the choice curve is $z_1^2=z_2^2$ with simultaneous negation, one node with two fixed points on normalization, and likewise a node on its quotient. At each of the six lower ramification points the upper involution has one smooth fixed point. With no upper branching this is the mixed pair; the two diagonal choices are exchanged. At common ramification use $z^2=d'$, $(d')^2=t'$: the symmetric equation is $e_1^2-2e_2=0$, $t'=-e_1^4/4$, with $e_1$ negated, again smooth. At an ordinary value with one upper branch the two choices of the unbranched lift give two copies of $z^2=t'$, exchanged by simultaneous reversal. This contributes one branch to the quotient over the line and none to the upper double cover. These local descriptions exhaust the possibilities. The normalized quotient has $4-2m$ branch values on the line. For $m=0$ the normalized tower has genera four and one; for $m=1$ three and zero. For $m=2$ the quotient splits into two lines. Each line maps with degree one to the pencil line, so each receives a branch from each paired node and carries a connected double cover; the total number of upper branch points is $6+2m=10$, so the upper genera sum to three.

In all cases membership from $JX$ on the normalizations kills the pulled-back $JD$ and pulls the target anti polarization back to twice that of $P_*$. This is the ordinary flag count of (3), now with a product Jacobian if necessary. The target anti dimension is three; the isogeny has degree $8\cdot4/2=16$ for $m=0$ and $8\cdot4=32$ otherwise. Write the reverse membership on the Prym as $j'=h\lambda_*$, since it kills the pulled-back $JD[2]=\ker\lambda_*$. From $(j')^*\lambda_{\rm tar}=2\lambda_*=\lambda_*^*\widehat\lambda_*$ and injectivity of pullback on polarization homomorphisms along an isogeny, $h^*\lambda_{\rm tar}=\widehat\lambda_*=\mu$. If $\deg h=2$ then $\ker h\subset\ker\mu=A[\pi]$. For $m>0$ this gives a degree-two map from $P_0$ to a principally polarized product with pullback $\mu$. Simplicity forces a single positive genus, thus a hyperelliptic Jacobian of genus three. Its kernel is one of the forbidden $h$. Therefore $m=0$.

The recovered elliptic cover is isomorphic to $C\to B$ by global Prym–Torelli [Ik, Theorem 1.2; NO, Theorem 1.1]. Its only automorphisms as a cover are identity and deck: the action on the polarized Prym is a sign, so the induced projective action on the anti differentials is trivial; these on $B$ give the embedding by the degree-three $\eta$. Consequently the recovered pencil is unique. The construction is involutive: on ordinary fibres each original letter maps to the pair of choices containing it, one in each complement class. This is an equivariant identification of the four letters after the second construction, compatible with complement, and extends by normalization. The recovered six images are distinct, since each comes from a distinct hyperelliptic branch value. This proves the pointwise assertion in (25).

For the scheme statement write $\eta'$ for the half-bundle on $D$. It cannot equal $K_D$, since all members of $|2K_D|$ come from the line and a reduced one would give $m=2$. The degree-four system $|K_D+\eta'|$ is base-point-free of dimension two by Riemann–Roch. Its nondegenerate plane image is a quartic birational to $D$: the conic alternative would give the hyperelliptic pencil twice. Thus a cover automorphism acts trivially on $D$ by the same sign argument, and the only upper automorphisms over the tower are deck and identity. This also proves $X$ nonhyperelliptic, since its central hyperelliptic involution would be another cover automorphism.

Local coarse deformation charts here are smooth: order the branches, add level three on the base Jacobian and take the finite étale choice of a square-root class; the deck sign acts trivially on the deformation parameters. A base automorphism preserving the branch divisor and the square-root class lifts: rescale the isomorphism of roots by a square root of the constant discrepancy of the branch sections. Thus no effective stabilizer remains on the branch and root data. On the polarized target use level three, prime to the type; only the central sign acts as a stabilizer, trivially on the Siegel chart. On these charts the codifferential is multiplication [NO, Section 2.1]
\[
       \operatorname{Sym}^2 H^0(K_D+\eta')\longrightarrow H^0(2K_D+2\eta').
\]
It is injective since no conic contains the plane quartic. The dimensions are six and seven; the fibre is smooth of dimension one. The family (2) gives a morphism from (25) to this fibre, since the quotient is flat by the invariant summand and all fibres are smooth there. It factors scheme-theoretically through the fibre since the source is reduced and the polarized Prym is constant on geometric points. A geometrically bijective morphism between smooth curves in characteristic zero is an isomorphism by quasi-finiteness, birationality and normality. The forward morphism is defined over $k$, so the isomorphism descends.

**Forgetting the marking.** The map $S\mapsto D_S$ to unlabelled moduli is generically injective on this particular elliptic parameter. In labelled moduli the cross ratio of any quartet has two simple zeros at one matching of the four, and two simple poles at another, by Section 3 and distinct sums. Its degree-two involution is $S\mapsto\sum_{i\text{ in quartet}}x_i-S$. Two quartets sharing three marks have different involutions, so the joint labelled map is birational to its image. A permutation preserving that image induces an automorphism $S\mapsto\epsilon S+b$ of its smooth projective model $B$ (nonconstant $j$ excludes the extra automorphisms). It transports the edge sums by that permutation: intersect the two-element zero sets of cross ratios with one prescribed edge and two different complementary edges. Section 13 excludes this unless it is the identity. Distinct image curves intersect in only finitely many points. This proves the injectivity claim off a finite set, and all fibres are finite.

By contrast the unmarked **genus-five curves** determine the parameter everywhere on (25). An isomorphism of their polarized Jacobians preserves the threefold and the complementary surface since the threefold is simple of larger dimension. It thus intertwines the deck involutions, which have signs $(-1,1)$ on these factors. A curve isomorphism is then an isomorphism of covers by faithfulness on the Jacobian. Hence distinct good parameters give nonisomorphic $X_S$ even without fullness for $D_S$; every such $X_S$ has just its deck group as automorphism group. This is over the geometric function field of the original elliptic family. In particular the family is not a collection of distinct pencils on one fixed genus-five curve.

## 17. Which principal classes are Jacobians?

We prove that if $\operatorname{End}(JD_S)=\mathbf Z$, only the canonical one of the two classes in Section 15 is a Jacobian. More generally, for **any** good geometric $S$ and unit $v\in O^\times$, the form $(v^2,1)$ can be a smooth Jacobian polarization only if it is isomorphic to the canonical one. We do not classify unrelated forms on a surface with extra endomorphisms.

**The labelled graph.** Denote by $R_i$ the ramification points above $x_i$ on $C$ and by $W_i$ the corresponding Weierstrass points on $D_S$. In the identifications of Section 11 the gluing of $JD_S[2]$ to $A[\pi^2]$ is
\[
           [W_i-W_j]\longmapsto \mu[R_i-R_j-\tau^*N],\qquad
                                2N\sim x_i-x_j .                  \tag{26}
\]
The bracket on the right is taken in $P_0[2]$ by norm. Membership sends $\tau^*x_i=2R_i$ to the four-sheet fibre, twice the upper pullback of $W_i$ by the norm quotient. Cancelling on divisors as in Section 13 gives (26), including at a common ramification value. The half ambiguity is killed by $\mu$. Thus the labelling is independent of $S$. On the target a unit acts as $1$ or $t$ modulo $\pi^2$. Its square is trivial there, so the action preserves the pairing by self-adjointness. Via (26) and $\mathrm{Sp}_4(2)=S_6$ (faithfulness and equal order 720), $t$ induces the permutation $\gamma$ exchanging the two triples letter by letter. Indeed it is nonidentity by the annihilator ideal and commutes with their simultaneous $S_3$, whose centralizer consists exactly of $1,\gamma$. This comparison uses the action on $P_0[2]/U$ before enlarging the base for $S$. Standardizing the threefold by $v$ therefore changes the marking by $\rho=1$ or $\gamma$.

Suppose the new form is a Jacobian. The sign $(-1,1)$ preserves it and by strong Torelli [Mi, Theorem 12.1] either this sign or its negative comes from a curve involution. The quotient has genus two or three by the invariant dimensions. In genus two the lower Jacobian embeds by pullback, its polarization being the original principal one times two. By (25) we obtain some $X_T\to D_T$ and by Torelli a projectivity on the lines taking $l_S(x_i)$ to $l_T(x_{\rho i})$. Indeed the polarized threefold identification is unique up to sign and the differences (26) determine all six letters. For $\rho=1$ the labelled cross ratios of Section 16 force $S=T$ even at special good pencils: equality at two different arguments would require two different degree-two involutions to take $S$ to $T$. For $\rho=\gamma$, identify the two lines by the projectivity. If $S\ne T$, the map $(l_S,l_T)$ embeds $B$ as a smooth $(2,2)$ curve: neither a common pair nor simultaneous ramification is possible. Its transpose shares the six distinct off-diagonal marks and the entire length-four intersection scheme with the diagonal. This exceeds intersection number eight. Equality to the transpose would instead give an automorphism of $B$ exchanging the triples, impossible by Section 13. So $S=T$ and the form is isomorphic to the original.

**The étale alternative.** Compare the Del Centina–Recillas diagram recalled in [MN, Section 3], the cubic and conic [Le, Theorem 1.8], the paired bitangents [LR, Theorems 2.10 and 2.15] and the genus-two model [Br, Theorem 5.1]. Here an unlabelled Prym isomorphism is insufficient: we must match the six labels with the gluing. In genus three the putative cover $r:\widetilde H\to H'$ is étale, given by $0\ne\alpha\in JH'[2]$. Its Prym is the surface $JD_S$ with twice the principal class induced. The standardized pullback onto the invariant threefold is $u:JH'\to A$ with kernel $\langle\alpha\rangle$ (the defining sign bundle). For principal adjoints $u^\dagger\pi^2u=2$, so $uu^\dagger=\mu$. Thus $u^\dagger:A\to JH'$ has degree two with pullback $\mu$. Hence $H'$ is a plane quartic by the three-quotient test of Section 16. It has no automorphism by the same polarized-unit argument as for $H$, since its Jacobian is isogenous to $A$.

Take the complete pencil $L=|K_{H'}+\alpha|$. Riemann–Roch gives two sections and no base point, since a base point would make $\alpha$ a difference of two points. The monodromy is primitive as in Section 11. On the normalized pair curve $Z$ of this pencil there are commuting involutions
\[
          a:z\mapsto z+\alpha,\qquad b:z\mapsto K_{H'}-z,\qquad c=ab .
\]
Indeed the reduced pair locus is $\Theta\cap(\Theta+\alpha)$ by residuation and $c$ is complement. The involution $a$ is free. If there are $e$ even fibres, $gZ=7-e$ and $c$ fixes $2e$ points as before. Exactly twelve points are fixed by $b$: odd characteristics $\kappa$ with $\kappa+\alpha$ odd. In a symplectic basis beginning with $\alpha$, the corresponding odd refinements vanish there, giving $2\cdot6$ choices. Each such split has disjoint supports by nonhyperellipticity, hence one continuation on the normalization, by following all points in the respective disjoint neighbourhoods. The two fixed sets are disjoint. Riemann–Hurwitz gives $g(Z/b)=1-e/2$, so $e=0$ or $2$. Write $Y=Z/a$, $B'=Z/\langle a,b\rangle$. Then $gY=4-e/2$ and $Y\to B'$ has $6+e$ branch points.

Let $l:JZ\to JH'$ be induced by the pair divisor, $q:Z\to Y$. The flag count gives $ll^\dagger=2$. The map into $A$ given by $u$ of the pair difference from a base pair factors through $Y$ and induces $w:JY\to A$ with $wq_*=ul$, and we can compute its adjoint. Since $q_*q^*=2$ and $ll^\dagger=2$, $2ww^\dagger=2uu^\dagger=2\mu$. Residuation $b$ negates pair differences, so $w$ kills the invariant part for the involution induced on $Y$; $w^\dagger$ has rank three by this identity. Here $g(B')=1-e/2$. For $e=2$, $w^\dagger:A\to JY$ has degree two and pulls the principal class back to $\mu$; for $e=0$ its degree onto the Prym is one. The former case is excluded since $Y$ would be hyperelliptic, contradicting Section 16. After the cover identification by global Prym–Torelli in the latter case, $w^\dagger=\pm i_0$ since the polarized automorphisms of $(A,\mu)$ are signs. Therefore $Y\to B'$ is $C\to B$, and we label the six branch points accordingly. Since $w$ kills the invariant part and restricts to $\pm\mu$ on the anti part, we have, using (26),
\[
          u(\kappa_i-\kappa_j)=w[R_i-R_j]=\mu[R_i-R_j-\tau^*N].      \tag{27}
\]
The pairs $\{\kappa_i,\kappa_i+\alpha\}$ label the six ramification points; signs disappear on two-torsion.

**The conic with its labels.** The genus-four curve $F'=Z/c$ carries the degree-three partition map $g':F'\to L$ and the involution $d'$ induced by $a$. The maps $g',g'd'$ are not projectively equivalent. Otherwise $a$ maps the six pairs of an ordinary member to those of another, respecting complement. The complement-preserving group has order $2^3 3!=48$ and consists of the four-letter bijections and their composites with complement. Both changes of labelling act through the index-two subgroup of letter bijections. The alternative is therefore locally constant under continuation, and the unique bijection after a possible complement descends from the finite étale cover ordering the letters. Thus $a$ or $ca$ recovers a unique four-letter bijection varying algebraically, hence an automorphism of $H'$. Identity would force $a$ to be identity or complement, both impossible. Thus $(g',g'd')$ embeds $F'$ as a smooth $(3,3)$ curve: the degree onto the image divides three, and in degree one the arithmetic genus is already four. Passing to the swap quotient embeds $B'$ as a smooth cubic in $\operatorname{Sym}^2 L$, by exactness of finite invariants and pullback of a line to $(1,1)$. Its intersection with the diagonal conic consists of the six points $2y_i$, where $y_i\in L$ is the divisor sum of the two effective representatives of $\kappa_i,\kappa_i+\alpha$. They are the six fixed points after taking complements, distinct by the embedding and transverse by Bézout.

To check the actual coordinate and not only a bijection of sets, use Mumford's theorem for this connected étale cover [Do, Theorem 1.1]. On the even component of the norm fibre of $K_{H'}$ the theta divisor restricts to $2\Xi$, where $\Xi$ gives the principal polarization of the Prym. Thus $\Xi$ is a translate of the smooth genus-two Abel curve. The $r^*\kappa_i$ give six distinct points there with two sections each, one of each sign. Their differences are two-torsion, so these are precisely the Weierstrass points, by uniqueness of the moving degree-two system. Their differences in the invariant factor are (27). Moreover the canonical map of $\Xi$ is its tangent-line map into $\mathbf P(H^0(K_{H'}+\alpha)^*)$. By cohomology and base change a tangent to $\Xi$ at $r^*\kappa_i$ lifts both sections since their dimension is locally two by parity, effectivity and semicontinuity. Its cup product with either is zero. Pair with the other by Serre duality: the mixed product is the anti differential with downstairs divisor $y_i$. The tangent is its annihilator. In dimension two this is a projectivity, proving the claimed identification of the six canonical values.

Denote the map in (26) by $G_S$, and put $p_i=r^*\kappa_i\in\Xi$. Identify the Prym with the surface $JD_S$ with its original principal class, by dividing the induced class by two. Under this identification $\Xi$ is a translate of the Abel curve (up to inversion), so for some permutation $\sigma$ the point $p_{\sigma i}$ corresponds to $W_i$. The same difference $p_{\sigma i}-p_{\sigma j}$, read in the threefold standardized by $v$, is both $vG_S([W_i-W_j])$ by (26) and $u(\kappa_{\sigma i}-\kappa_{\sigma j})=G_S([W_{\sigma i}-W_{\sigma j}])$ by (27). The fifteen nonzero pair classes are distinct; hence $\sigma=\rho$. The tangent-line calculation therefore identifies $l_S(x_i)$ with $y_{\rho i}$ by a single projectivity. Every degree-two pencil on a smooth plane cubic is projection from a point on it, by subtracting the pencil class from the line class. If the centre is off the conic, restriction to it is a degree-two self-map of $L$ whose second iterate fixes six points, impossible in degree four. If it is on the conic, it is one of the six points. The restriction after cancelling the centre is a projectivity matching the other five. At least four of those lie in complete $\rho$-orbits, so its square is identity and it must match the last point too (for $\rho=1$ it is identity). But the base-point-removed values at the centre are the distinct tangent lines of the cubic and the conic. This final contradiction excludes the étale case.

## References

- **[ACZ]** Y. André, P. Corvaja and U. Zannier, with an appendix by Z. Gao. The Betti map associated to a section of an abelian scheme. Theorem 2.3.1. [Source](https://arxiv.org/abs/1802.03204)
- **[And]** Y. André. Mumford–Tate groups of mixed Hodge structures and the theorem of the fixed part. Compositio Math. 82 (1992), 1–24, Section 5, Theorem 1. [Source](https://www.numdam.org/item/CM_1992__82_1_1_0/)
- **[An]** Y. André. On relative integral monodromy of abelian logarithms and normal functions. Theorems 1.1.1 and 1.2.1. [Source](https://arxiv.org/abs/2501.07691)
- **[Br]** N. Bruin. The arithmetic of Prym varieties in genus 3. Theorem 5.1. [Source](https://arxiv.org/abs/math/0408069)
- **[CDMZ]** P. Corvaja, J. Demeio, D. Masser and U. Zannier. On the torsion values for sections of an elliptic scheme. Proposition 2.4 and Theorem 3.2. [Source](https://arxiv.org/abs/1909.01253)
- **[DDMM]** T. Dokchitser, V. Dokchitser, C. Maistret and A. Morgan. Semistable types of hyperelliptic curves. Theorems 1.1–1.2. [Source](https://arxiv.org/abs/1704.08338)
- **[Del]** P. Deligne. Théorie de Hodge II. Publ. Math. IHÉS 40 (1971), 5–57, Sections 4.2 and 4.4. [Source](https://www.numdam.org/item/PMIHES_1971__40__5_0/)
- **[DL]** R. Donagi and R. Livné. The arithmetic-geometric mean and isogenies for curves of higher genus. Section 6. [Source](https://arxiv.org/abs/alg-geom/9712027)
- **[Do]** R. Donagi. The fibers of the Prym map. Theorem 1.1 and Sections 2.3–2.4. [Source](https://arxiv.org/abs/alg-geom/9206008)
- **[Fa]** G. Farkas. Theta characteristics and their moduli. Section 1. [Source](https://arxiv.org/abs/1201.2557)
- **[FNS]** P. Frediani, J. C. Naranjo and I. Spelta. The fibres of the ramified Prym map. Theorems 0.1(d), 1.8 and 5.2. [Source](https://arxiv.org/abs/2007.02068)
- **[Ha]** F. Hazama. Algebraic cycles on nonsimple abelian varieties. Duke Math. J. 58 (1989), 31–37. Product theorem as stated in [MZ, Theorem (3.2)]. [Source](https://doi.org/10.1215/S0012-7094-89-05803-1)
- **[Ik]** A. Ikeda. Global Prym–Torelli theorem for double coverings of elliptic curves. Theorems 1.2 and 3.1, Lemma 4.1. [Source](https://arxiv.org/abs/1812.07837)
- **[Le]** D. Lehavi. Any smooth plane quartic can be reconstructed from its bitangents. Theorems 1.8 and 4.7. [Source](https://arxiv.org/abs/math/0111017)
- **[LRZ]** G. Lachaud, C. Ritzenthaler and A. Zykin. Jacobians among abelian threefolds: a formula of Klein and a question of Serre. Section 1 and Theorem 1.1.1. [Source](https://arxiv.org/abs/0802.4017)
- **[LV]** B. Lawrence and A. Venkatesh. Diophantine problems and $p$-adic period mappings. Section 2.7, Lemmas 2.12 and 2.14. [Source](https://arxiv.org/abs/1807.02721)
- **[MN]** V. O. Marcucci and J. C. Naranjo. Prym varieties of double coverings of elliptic curves. Theorems 1.1 and 3.1. [Source](https://arxiv.org/abs/1111.3340)
- **[LR]** D. Lehavi and C. Ritzenthaler. Formulas for the arithmetic geometric mean of curves of genus 3. Theorems 2.10 and 2.15. [Source](https://arxiv.org/abs/math/0403182)
- **[Mu]** D. Mumford. Theta characteristics of an algebraic curve. Ann. Sci. École Norm. Sup. (4) 4 (1971), 181–192. [Source](https://doi.org/10.24033/asens.1209)
- **[MZ]** B. J. J. Moonen and Yu. G. Zarhin. Hodge classes on abelian varieties of low dimension. Theorem (0.1)(iv), condition (1.8), Theorem (3.2)(i)–(ii). [Source](https://arxiv.org/pdf/math/9901113)
- **[NO]** J. C. Naranjo and A. Ortega. Global Prym–Torelli for double coverings ramified in at least 6 points. Theorem 1.1 and Section 2.1. [Source](https://arxiv.org/abs/2005.11108)
- **[Re]** S. Reiter. Halphen's transform and middle convolution. Theorem 4.11. [Source](https://arxiv.org/abs/0903.3654)
- **[Sa]** M. Saito. Modules de Hodge polarisables. Publ. RIMS 24 (1988), 849–995. Projective direct image and strictness. [Source](https://ems.press/content/serial-article-files/42460)
- **[UV]** D. Ulmer and J. F. Voloch. New unlikely intersections on elliptic surfaces. Section 4.1, Lemma 4.2(4) and Proposition 4.7. [Source](https://arxiv.org/abs/2508.06680)
- **[We]** H. Weyl. The Classical Groups: Their Invariants and Representations. Princeton University Press, 1939. Theorem (6.1A), first fundamental theorem for symplectic invariants. [Publisher](https://press.princeton.edu/books/paperback/9780691057569/the-classical-groups)
- **[Wu]** L. Wu. Vanishing and injectivity theorems for Hodge modules. Theorem 3.3 (Saito). [Source](https://arxiv.org/abs/1505.00881)
- **[Za]** Yu. G. Zarhin. Hodge groups of K3 surfaces. J. Reine Angew. Math. 341 (1983), 193–220. Theorem 2.2.1. [Source](https://doi.org/10.1515/crll.1983.341.193)
- **[Mi]** J. S. Milne. Jacobian varieties. In Arithmetic Geometry (1986), 167–212. Corrected version 2021, Theorem 12.1. [Source](https://www.jmilne.org/math/xnotes/JVs.pdf)
- **[Pa]** S. Pantazis. Prym varieties and the geodesic flow on SO(n). Math. Ann. 273 (1985/86), 297–316. [Source](https://eudml.org/doc/164057)

<!-- END PART I (verbatim) -->

---

# Part II. A splitness boundary for Weil sixfolds from Galois covers of the projective line

*Status.* The theorem below is our own result. It was proved and internally checked in Phase AD (2026-12-19), and every number comes from exact computations in committed scripts. Lemmas 1, 2, A, B and Corollary C passed one blind review (Phase AD.3). Lemma E and Corollary C\* are internally checked only and have not been blind-reviewed. It is unrefereed.

## II.1 Set-up

Let $K=\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$. Let $\pi:C\to\mathbf P^1$ be a connected Galois cover with finite group $G$. Let $\chi$ be an irreducible character of $G$ with $\mathbf Q(\chi)=K$, afforded by $\rho$, and write $\bar G=G/\ker\chi$ for its faithful quotient.

Assume $\rho$ is realized over $K$ (Schur index 1). The *$\chi$-part* is the abelian variety $B$ with
$$H_1(B,\mathbf Q)=W=\operatorname{Hom}_{K[G]}(\rho_K,U),\qquad U=(e_\chi+e_{\bar\chi})H_1(C,\mathbf Q),$$
where $K$ acts through the centre of $\mathbf Q[G]$. $B$ carries the polarization induced from the principal polarization of $JC$ through any embedding $W\hookrightarrow U$, $w\mapsto v\otimes w$; its class does not depend on $v$.

$B$ is a *Weil sixfold* when $\rho$ has multiplicity 6 in $H_1(C,\mathbf C)$ and the $K$-signature is $(3,3)$. Its Hermitian form $H_B$ has a discriminant $\det H_B\in\mathbf Q^\times/N(K^\times)$. The class is *split* when it equals $-1=(-1)^3$.

## II.2 Theorem

**Theorem II.1.** Every Weil sixfold over $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$ that arises as the $\chi$-part of a $G$-cover of $\mathbf P^1$, with Schur index 1 and faithful quotient $\bar G$ of order at most 168, is split. Here $G$ may be any finite group, and branch points may lie anywhere, including where the local monodromy lies in $\ker\chi$.

**Exclusions.** These are the characters of Schur index 2, where $\rho$ is not realized over $K$. The $\chi$-part then carries a quaternion algebra over $K$, and Theorem II.1 says nothing about them.

| Faithful quotient | Field | $\chi(1)$ | Realizable data | Certificate |
|---|---|---|---|---|
| SmallGroup(168,21) $=Q_8\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 14 | anisotropic at 2 |
| SmallGroup(168,23) $=Q_8\rtimes(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 30 | anisotropic at 2 |
| SmallGroup(96,123) | $\mathbf Q(\sqrt{-2})$ | 4 | 86 | anisotropic at 3 |

For SmallGroup(96,123), the GAP package wedderga 4.10.5 reports Schur index 1. The anisotropy certificate shows the index is 2.

**Not covered:**
- faithful quotients of order above 168;
- other fields;
- Weil structures in which $K$ does not act through the centre of $\mathbf Q[G]$;
- sums of several isotypic parts;
- covers of curves of positive genus;
- polarizations other than the induced one.

## II.3 Lemmas

**Lemma 1 (discriminant from the lattice).** Let $O_K=\mathbf Z[\omega]$, where $\omega=(1+\sqrt{-7})/2$ resp. $\sqrt{-2}$; this is a PID. Let $\Lambda$ be a free $O_K$-module of rank $\ell$ with a nondegenerate alternating form $E$ satisfying $E(ax,y)=E(x,\bar ay)$. Let $H(x,y)=E(x,\sqrt{-D}y)+\sqrt{-D}E(x,y)$, of signature $(p,q)$. Then
$$\det{}_KH\equiv(-1)^q\sqrt{|\det{}_{\mathbf Z}E|}\pmod{N(K^\times)},$$
and the square root is rational.

*Proof.* In an $H$-orthogonal $K$-basis $f_i$ with $H(f_i,f_i)=h_i$, the Gram determinant of $E$ on $\mathbf Zf_i+\mathbf Z\omega f_i$ is $(h_i\theta)^2$. Here $\theta=\kappa(\omega-\bar\omega)\in\{\tfrac12,1\}$ and $\kappa=1/(2\sqrt{-D})$. A change to an $O_K$-basis by $g$ multiplies $\det_{\mathbf Z}E$ by $N(\det g)^{-2}$ and $\det_KH$ by $N(\det g)^{-1}$. So $|\det_KH|=\theta^{-\ell}\sqrt{|\det_{\mathbf Z}E|}$, and $\theta^{-\ell}$ is a norm: $2=N(\omega)$ for $D=7$, and $\theta=1$ for $D=2$. The sign comes from the signature. ∎

**Lemma 2 (prime support).** Let $L$ be unimodular, $P$ a self-adjoint idempotent, and $c\ge1$ with $cP(L)\subset L$. Then $\Lambda=L\cap PL_{\mathbf Q}$ satisfies $c\Lambda^\vee\subset\Lambda$, so $|\det E|_\Lambda|$ has only prime factors dividing $c$.

*Proof.* For $\lambda\in\Lambda^\vee$, the functional $x\mapsto E(\lambda,cPx)$ is integral on $L$. So it equals $E(y,\cdot)$ for some $y\in L$, and self-adjointness gives $y=c\lambda$. ∎

**Lemma A (faithful reduction).** Let $\Gamma=\ker\chi$ and $f:C\to C/\Gamma$. The transfer $f^!$ identifies the $\chi$-part of $C/\Gamma$, for the faithful character of $\bar G$, with that of $C$. The identification is $G$-equivariant and compatible with $K$, and it multiplies the intersection form by $|\Gamma|$. So the classes agree, since $\det$ changes by $|\Gamma|^6$, a norm. A branch point whose monodromy lies in $\Gamma$ is unramified for $C/\Gamma\to\mathbf P^1$. ∎

**Lemma B.** Suppose $S\le G$ satisfies $\dim\rho^S=1$; this forces Schur index 1. Then $V=(e_\chi+e_{\bar\chi})a_SH_1(C,\mathbf Q)$, with $a_S$ the averaging idempotent of $S$, is a 6-dimensional $K$-space, and $H_U|_V=\gamma h_W$ with $\gamma\in\mathbf Q_{>0}$. Hence the class of $B$ is $\delta=\det_K(H_U|_V)$.

*Proof.* By Schur's lemma $H_U=h_\rho\otimes h_W$, and $a_S$ projects $\rho_K$ onto a line. ∎

**Lemma E (the class is a topological invariant of the cover).** If two generating product-one tuples of the same Nielsen class differ by a braid and a simultaneous conjugation, they give the same class $\delta$.

*Proof.* A braid move is induced by an orientation-preserving homeomorphism of $\mathbf P^1$ preserving the branch set. It lifts to a $G$-equivariant homeomorphism of the covers, which preserves the intersection form and the $G$-action on $H_1$.

Simultaneous conjugation by $h$ fixes $\chi$, $e_\chi$ and the central element $T=\sqrt{-D}(e_\chi-e_{\bar\chi})$. It replaces $S$ by $hSh^{-1}$, and by Lemma B the class does not depend on $S$.

By the Riemann existence theorem, one tuple per braid orbit modulo $\operatorname{Inn}(G)$ therefore decides every cover with a given branch datum. ∎

**Corollary C (no inert prime).** Let $(G,\chi,\mathbf g)$ be a Weil datum with a subgroup $S$ such that $\dim\rho^S=1$. If no prime dividing $|G|$ is inert in $K$, then $B$ is split for every tuple.

*Proof.* $P=(e_\chi+e_{\bar\chi})a_S$ is self-adjoint with $|G||S|P\in\mathbf Z[G]$, so Lemma 2 applies. $|G|T\in\mathbf Z[G]$ controls the passage to an $O_K$-lattice. Lemma 1 with $\ell=6$ and $(p,q)=(3,3)$ gives $\delta\equiv-r$, where $r>0$ is supported on primes of $2|G|$. None of these primes is inert (for $\mathbf Q(\sqrt{-7})$, 2 splits), so $r$ is a norm. ∎

**Corollary C\* (odd degree).** Let $(G,\chi,\mathbf g)$ be a Weil datum with $d=\chi(1)$ odd and Schur index 1. Let $c\ge1$ satisfy $c(e_\chi+e_{\bar\chi})\in\mathbf Z[G]$. Let $f$ be the conductor of the order generated by the class-sum eigenvalues $|C|\chi(C)/d$. If every prime dividing $cf$ is a norm from $O_K$, then $B$ is split for every tuple.

*Proof.* Apply Lemma 2 to $P=e_\chi+e_{\bar\chi}$. Class sums act on $\Lambda_U=L\cap U$ through $\mathbf Z+fO_K$, so $f\cdot O_K\Lambda_U\subset\Lambda_U$. $H_U=h_\rho\otimes h_W$ has signature $(3d,3d)$ with $3d$ odd, so Lemma 1 gives $\det_KH_U\equiv-1$. Since $d$ is odd, $\det_KH_U=\det(h_\rho)^6\det(h_W)^d\equiv\det h_W$ modulo squares. ∎

## II.4 Proof of Theorem II.1 (by exhaustive exact computation)

The proof has four steps:
1. **Reduction.** Lemma A reduces to faithful data on $\bar G$.
2. **Enumeration.** A GAP scan lists every group of order at most 168 that has a faithful $K$-character. Realizability of each branch datum is decided exactly by a Möbius-inversion count of generating product-one tuples.
3. **Schur index.** Index 1 is certified by a subgroup $S$ with $\dim\rho^S=1$; index 2 by anisotropy.
4. **Classes.**
   - For $\mathbf Q(\sqrt{-2})$, Corollary C covers every tuple. All primes dividing the orders are 2 and 3, and both are norms; this was checked as well on one tuple per datum.
   - For $\mathbf Q(\sqrt{-7})$, every braid orbit of every realizable datum was enumerated exactly. One tuple per orbit was computed, which suffices by Lemma E. Corollary C\* gives an independent proof for the three characters of degree 3.

| Field | Groups scanned | Faithful $K$-characters | Weil data | Realizable | On index-1 characters | Classes computed | Nonsplit found |
|---|---|---|---|---|---|---|---|
| $\mathbf Q(\sqrt{-7})$ | 203 | 8 | 3 767 | 173 | 129 | 129 data, 147 braid orbits | 0 |
| $\mathbf Q(\sqrt{-2})$ | 3 727 | 20 | 127 043 | 1 596 | 1 510 | 1 510 data (and Corollary C for all tuples) | 0 |

Two checks on the method:
- **Search bound.** The braid-orbit search stopped exactly when the orbits covered the exact size of the Nielsen class modulo $\operatorname{Inn}(G)$, on which $\operatorname{Inn}(G)$ acts freely.
- **Detector self-test.** Every run of the discriminant program starts with a self-test on a known nonsplit datum, Silaev's $(1,1,1,3,4,4,5,5)$ over $\mathbf Q(\sqrt{-3})$. It reports NONSPLIT, $\det_KH=-18432$, in every run.

*Meaning.* For these two fields, this way of producing Weil sixfolds, from small Galois covers, cannot reach a nonsplit discriminant. A nonsplit target over $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$ needs one of the following:
- larger groups;
- Schur-index-2 characters;
- Weil structures not coming from the centre of $\mathbf Q[G]$;
- other constructions.

*Reproduction.* See `code/run_all.sh full`; the scripts are listed in `code/MANIFEST.md`.

---

# Part III. Exact findings from an audit of recent unrefereed claims on Weil classes

*Attribution.* The theorems discussed in this part belong to their authors and are **unrefereed preprints**:
- A. Silaev, Zenodo 25101941;
- B. Severn, hexagon:2610.00246v3 ("G32": Weil sixfolds over $\mathbf Q(\sqrt{-3})$ of discriminant $-2$);
- B. Severn, hexagon:2610.00387v2 ("G34": split Weil eightfolds over $\mathbf Q(\sqrt{-3})$, and from them all Weil sixfolds over $\mathbf Q(\sqrt{-3})$).

This part records only what *we* add:
- a gap in a refereed source (§III.1) and its repair;
- written repairs of gaps found in the preprints (§III.2);
- exact computations that check their finite inputs (§III.3);
- an explicit braid that settles a consistency question about the G34 dominance certificate (§III.4).

The audit was carried out by independent blind reviewers working from fixed text packets, together with exact computations. Nothing here is a proof of the Hodge conjecture, and nothing here should be read as endorsing the preprints beyond the audit status stated in §III.5.

## III.1 Schoen's Lemma 2.8 for composite $m$

Let $C'\to X$ be a $\mathbf Z/m$-cover of curves with $2r$ branch points and simple exponents ($\alpha_{2i}=-\alpha_{2i-1}$). Schoen [Sch88, Thm 2.0] constructs algebraic cycles spanning the Weil-type subspace of $H^h(C'^h)$. The nonvanishing of their classes is reduced in [Sch88, Lemma 2.8] to the statement

> $(\ast)$ no primitive character of $\mathbf Z/m$ occurs in $H^*(F_i,\mathbf C)$, $1\le i\le r$,

where $F_i$ is the preimage of the $i$-th exceptional divisor $E_i$ (a $\mathbf P^1$-bundle) in the normalized cover.

**Finding (blind-reviewed twice; confidence 0.95 and 0.85).** The printed proof of $(\ast)$ [Sch88, Sublemma 2.9 and the display on p. 19] chooses a prime $p\mid m$ such that the $\mathbf Z/p$-quotient is ramified over $b_{2i-1}$, and concludes
$$H^\cdot(F_i)^{\mathbf Z/m}\simeq H^\cdot(E_i)\simeq H^\cdot(\bar F_i)\simeq H^\cdot(F_i)^{\mathbf Z/(m/p)}.$$
This identifies invariants under the subgroup of order $m/p$ with invariants under $\mathbf Z/m$. So it excludes only nontrivial characters of order dividing $p$. Two consequences:
- **Scope.** The printed proof is complete only for prime $m$.
- **No suitable prime.** When every exponent is $m/2$ and $4\mid m$, no prime with the required property exists.

Composite $m$ is within the paper's stated scope (p. 5) and is not treated elsewhere: not in §1, the remarks, §3, or the 1998 Addendum. Schoen's own applications ([Sch88, Thm 3.2]; [Sch98]) use $m=3$ with étale covers, so they do not depend on Lemma 2.8.

**Proposition III.1 (the repair; the argument is Severn's G32 Lemma 4.3 = G34 Lemma 4.4).** $(\ast)$ holds for every $m$, every $i\le r$ and every primitive $\chi$.

*Proof.* Let $\beta_i:F_i\to E_i$ be the finite map.
1. **Reduction to $E_i$.** $H^*(F_i)_\chi=H^*(E_i,(\beta_{i*}\mathbf C)_\chi)$.
2. **Vanishing at inertia.** The stalk of $\beta_{i*}\mathbf C$ is the permutation module on the fibre, and its $\chi$-part vanishes wherever the stabilizer contains nontrivial inertia, since $\chi$ is faithful.
3. **$E_i$ is not branch.** Its branch multiplicity is $\alpha_{2i-1}+\alpha_{2i}\equiv0$ [Sch88, Lemma 2.5]. So $(\beta_{i*}\mathbf C)_\chi=j_!\mathcal L$, where $\mathcal L$ is a rank-one local system on the complement of the strict transforms $S_{j,i}$, with monodromy $\chi(\alpha_j)\ne1$.
4. **Fibrewise vanishing.** A fibre of $p:E_i\to K_{i-1}$ either lies in some $S_{j,i}$, $j\ne 2i-1,2i$, so that the restriction of $j_!\mathcal L$ vanishes; or it meets $S_{2i-1,i}$ and $S_{2i,i}$ transversally once each. In the second case the restriction is $j_!$ of a rank-one system on $\mathbf C^\times$ with nontrivial monodromy, whose compactly supported cohomology vanishes.
5. **Conclusion.** Proper base change gives $Rp_*j_!\mathcal L=0$. ∎

For Severn's suppliers this matters as follows:
- **G32.** 45 of the 51 suppliers are ramified. Those with composite $m\in\{6,12,15\}$ are not covered by Schoen's printed proof.
- **G34.** Every ramified supplier has all exponents $m/2$ with $m$ even, $m\ge4$. None of them is covered by Schoen's printed proof.

Both preprints applied the replacement only when $4\mid m$. The repairs R-4.2 (G32) and R-G34-4.3 (G34) extend it to every ramified supplier. Both repairs were blind-reviewed VALID.

## III.2 Written repairs (full texts in `proof-steps/02-repairs-and-findings.md`)

| Repair | Target | Content | Blind review |
|---|---|---|---|
| R-4.2 | G32 Lemma 4.2 | Lemma 4.3 for all 45 ramified suppliers | VALID |
| R-5.1(a) | G32 Lemma 5.1 | the codifferential of the $A_\rho$ period map is $\mu_C$ (cited sources: Ghigi; Frediani; Mohajer) | VALID |
| R-5.1(b) | G32 Lemma 5.1 | rank 9 on a Zariski-open set, via the pointed Hurwitz space and the algebraic bundle map $\mu$ | VALID |
| F-4.6, F-6.2 | G32 Prop. 4.6, Lemma 6.2 | Milne's Remark 1.6 (from $\bar{\mathbf Q}$ to $\mathbf C$); a conjugation typo | write-up fixes |
| R-G34-4.3 | G34 Lemma 4.3 | Lemma 4.4 for every ramified supplier (all have even $m\ge4$) | VALID |
| R-G34-10 | G34 Prop. 10.2 | $w_j$ is orthogonal to the mixed part of $H^2(E\times\bar E)$, by eigenvalues of $\mathcal O_K$; hence $\epsilon_j\ne0$ | VALID |
| R1–R3 | Silaev Cor. 5.2, Prop. 6.1 | Gysin/Pontryagin degree fix; Galois conjugates via $\mathrm{Alg}\otimes\mathbf C$; Goursat + compact/non-compact | VALID (CLOSED) |

## III.3 Exact computations (committed scripts; see `code/MANIFEST.md`)

| Claim checked | Result | Script |
|---|---|---|
| Silaev, $N=8$, $n=6$: connected monodromy of all 12 families | $\dim=35=\dim SU(3,3)$, exact over $\mathbf Q(\omega)$ | `ag2-silaev-dim35.py` |
| Severn G32: discriminant and period-map rank | class $[-2]$ (nonsplit, signature (3,3)); rank 9 (exact mod two primes with checked divisions) | `af2-severn-g32.py` |
| Severn G32: character group and 51-supplier identity | $X^*(T)=\mathbf Z^{44}\oplus(\mathbf Z/2)^4$; all 51 rows recomputed; identity holds | `ag2-severn-*.{g,py}` |
| Severn G34: finite data of the degeneration certificate | $\vert G\vert=39\,191\,040$; $17\ge16$; $m_\sigma=8$, (4,4); Gram matrix split; 17 $N_j$ equal the printed ones; (H1)–(H4) hold, $\mathbf Q$-span 16 | `ah1-g34-check.py` |
| Severn G34: 84-supplier identity | all 84 rows recomputed from the group; $X^*(T)=\mathbf Z^{60}$; identity holds | `ai1-g34-84suppliers.py` |
| Severn G34: monodromy of the stabilizer (§III.4) | an explicit braid moves $I$; irreducibility certificate | `ai0-g34-o1.py` |

## III.4 An explicit tuple-fixing braid for the G34 family

Severn's G34 family consists of $G_{34}$-covers of $\mathbf P^1$ branched at 20 points with the doubled reflection tuple $\mathbf g=(s_1,s_1,\dots,s_{10},s_{10})$. $V_{\rm par}$ is the 8-dimensional $K$-space of parabolic cohomology of the $\sigma$-local system. It carries a Hermitian form of signature (4,4) and a totally isotropic 4-dimensional $I=K\langle b_1,\dots,b_4\rangle$ (notation of [Sev-G34, App. A]). At a maximal degeneration all 17 monodromy logarithms have image in $I$ and kill $I$. Dominance requires the global monodromy to act irreducibly, by André's theorem and the absolute simplicity of $SU(h)$. A first audit sample of about 450 tuple-fixing braids, built from short braid words, found every one of them preserving $I$.

**Proposition III.2 (COMPUTED, exact over $\mathbf Q(\omega)$).** With the right Hurwitz action and the cocycle pullback $u\mapsto u\circ\varphi$, let
$$\gamma=\beta\,\sigma_4\,\beta^{-1},\qquad \beta=\sigma_{10}\sigma_9^{-1}\sigma_8\sigma_7^{-1}\sigma_6^{-1}\sigma_5^{-1}$$
(words read left to right, as in `ai0-g34-o1.py`: $\gamma=[10,-9,8,-7,-6,-5,4,5,6,7,-8,9,-10]$).
Then:
1. $\gamma$ fixes $\mathbf g$ exactly.
2. Its action on $V_{\rm par}$ is a transvection preserving the Hermitian form.
3. This action maps $b_2\in I$ outside $I$: the rank rises from 10 to 11 modulo coboundaries.
4. Eight explicit tuple-fixing transvections have vanishing vectors spanning $V_{\rm par}$, with a connected pairing graph. They generate a group acting absolutely irreducibly on $V_{\rm par}$; independently, they generate the matrix algebra $M_8(K)$, and $\operatorname{tr}(T_1T_2)=7$.

Of 237 500 conjugated twists $\beta\sigma_j^e\beta^{-1}$ tested, 349 move $I$. None with $\beta$ of length at most 9 does, which explains the earlier sample. A second blind reviewer independently found another such braid. The proposition removes the apparent obstruction to dominance. It does not by itself prove dominance. The identification of braid-pullback operators with the geometric monodromy is Dettweiler–Wewers [DW, Thm 1.3].

## III.5 Audit status (as of 2026-12-20)

| Claim (author) | Status after our audit |
|---|---|
| Silaev: Weil classes algebraic on every member of the families $T_1=(18;1,4,4,9)$, $T_2=(6;1,3,3,3,3,3,4,4)$; Hodge conjecture for the Hodge-generic member | positively reviewed (two blind reviews of the repaired Cor. 5.2 and Prop. 6.1; exact dim 35); not verified (Prop. 5.3 has one review; one standard citation unverified) |
| Severn G32 Theorem A ($\mathbf Q(\sqrt{-3})$, discriminant $-2$) | **verified at working level**: every step positively blind-reviewed, new steps twice; all finite inputs exact; repairs reviewed. Unrefereed |
| Severn G34 Theorems A and B (split $\mathbf Q(\sqrt{-3})$ eightfolds; all $\mathbf Q(\sqrt{-3})$ sixfolds) | **verified at working level**: every audited step positively blind-reviewed, the degeneration criterion (§8) twice; the two substantive repairs reviewed VALID; all finite inputs exact; the stabilizer braid of §III.4 found independently twice. Minor presentation repairs outstanding (§§2–3 conventions; the common-sign argument in §8). §§11–12 (Theorem C) not audited. Unrefereed |

"Verified at working level" is this project's internal standard: independent blind review of every step plus exact computation of every finite input. It is not a referee's acceptance.

### References for Parts II–III
- [Sch88] C. Schoen, Hodge classes on self-products of a variety with an automorphism, Compositio Math. 65 (1988) 3–32.
- [Sch98] C. Schoen, Addendum, Compositio Math. 114 (1998) 329–336.
- [Mil99] J. S. Milne, Lefschetz classes on abelian varieties, Duke Math. J. 96 (1999) 639–675.
- [Sch73] W. Schmid, Variation of Hodge structure: the singularities of the period mapping, Invent. Math. 22 (1973).
- [DW] M. Dettweiler, S. Wewers, Variation of parabolic cohomology and Poincaré duality, arXiv:math/0411119.
- [vG94] B. van Geemen, An introduction to the Hodge conjecture for abelian varieties, LNM 1594 (1994) 233–252.
- [Gh] A. Ghigi, On some differential-geometric aspects of the Torelli map, arXiv:1809.06315.
- [Fr] P. Frediani, Abelian covers and the second fundamental form, arXiv:2105.07947.
- [Mo] A. Mohajer, On the Prym map of Galois coverings, arXiv:2004.09678.
- [Sil] A. Silaev, Zenodo 25101941 (unrefereed).
- [Sev-G32] B. Severn, hexagon:2610.00246v3 (unrefereed).
- [Sev-G34] B. Severn, hexagon:2610.00387v2 (unrefereed).
