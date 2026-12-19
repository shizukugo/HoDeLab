# IX.99a · Referee report: actual Chow coefficients on the mixed tree

**Verdict.** [IX.99](../proofs/ix-chow-tree.md) works, including the integral presentation, the use of re-rooting and the ball ranks. The minimal polynomial must be taken over $\mathbf Q$, not assumed integral. The radius-two test is an equivalence, not an evaluation of its Chow side. The inputs here are the specific cycles in [IX.80a (6)](ix-isotropic-return-audit.md) and [IX.80b (5)](../proofs/ix-integral-return.md), not arbitrary correspondences with their Hodge realizations.

There are several strengthenings.

* For the very general full-column smoothings of [IX.94b §§1–2](ix-color-words-ref.md) **drop commutativity, Noetherianity and all degree exclusions coming from the Chow action**. Use any sufficiently large prescribed bidegrees allowed by the geometry alone. This works even over the ring of all correspondence actions defined over a fixed countable algebraically closed field **before** choosing the columns. The key fact is that a pair of siblings, dependent over the field of the finished smoothing, is jointly generic over the earlier field.
* For a fixed full tree not assumed very general in a parameter space, the finite-exception proof extends to rings of finite left uniform dimension. Even without that condition there is an exact rational decomposition with explicit one-star obstruction ideals, and a bounded integral saturation rule.
* The integral operator kernel is exactly the ideal of exterior products. The finite-ball change of coordinates to words on retained vertices is unimodular before imposing any operator identities. For the normalized cubic inputs **a single exact sphere** generates the entire centered ball integrally.
* There is a smaller rank test for the missing cubic: use just four packets, of total size $(k_X+1)(k_Y+1)$. Either all these points are independent modulo constants or there is exactly one primitive relation. For equal degrees this support is optimal in the radius-two ball for detecting the pure mixed-product obstruction, as distinguished below from the square obstruction.

## 1. Fields, constants and integral detection

Use $A=\mathrm{CH}_0(S_{\mathbf C})^0$, $A_K$ the image from $K$, and $e_v=[v]-[o]$ modulo $A_K$. Here $K$ is a countable algebraically closed field in $\mathbf C$ defining the finished data, not the root. Divisibility of $A$ and $A_K$ follows by putting the finite support on a smooth connected curve over the respective algebraically closed field and using its Jacobian. [Roitman](https://annals.math.princeton.edu/1980/111-3/p08) removes torsion from $A$ because $\operatorname{Alb}(S)=0$. Thus $A_K$ is a rational subspace and the quotient is a rational vector space. An integral span in it need not be a rational subspace. Correspondences over $K$ preserve $A_K$ and commute with the field action fixing $K$.

Every vertex has transcendence degree two over $K$: the two projections of an edge are finite, so adjoining either vertex to the other is algebraic. All vertex fields have the **same** relative algebraic closure $\Omega$ in $\mathbf C$. At any such $v$, identify $K(v)$ with $K(S)$. On each finite diagram the action over $K(S)$ contains the geometric action over $\mathbf C(S)$ by base change of the splitting diagram. Here $\mathbf C(S)$ is an abstract function field, not a field obtained by evaluating the complex generic coordinate at $v$. The full geometric group of [IX.94](../proofs/ix-saturated-tree.md), [IX.94a](ix-saturated-tree-ref.md) and IX.94b therefore gives the full action over $K(v)$. Automorphisms of $\Omega/K(v)$ extend to $\mathbf C$ by a transcendence basis. When re-rooting at $w$ do **not** also fix the former root. For the deepest-level swap, in contrast, use the original rooted group; it fixes every other vertex through that level. Only finite diagrams are needed. The claims hold simultaneously at roots generic over $K$ since the nongeneric locus is a countable union of proper closed subsets.

There is a direct proof of the first detection lemma. Classes of $K$-generic points generate $\mathrm{CH}_0(S_{\mathbf C})$ integrally. Through any $x$ take a smooth connected very ample curve not contained in any of the countably many excluded sets, by Bertini with a prescribed point and uncountability. On the curve the excluded set is countable. For a sufficiently positive line bundle $L$, choose divisors in $|L(x)|$ and $|L|$ both missing it, by base point freeness and uncountability. Their difference represents $[x]$. Thus **differences** of generic points generate $A$. If $P e_v=0$ modulo constants, then $P([v]-[o])$ is fixed by $\operatorname{Aut}(\mathbf C/K)$. All $K$-generic points are conjugate by extending field embeddings. Subtracting their equal values proves $P=0$ on $A$.

The spread argument in IX.99 gives more. For any complex projective K3 put
\[
 \mathcal I=\mathrm{CH}_0(S)\boxtimes[S]+[S]\boxtimes\mathrm{CH}_0(S)
       +\operatorname{Pic}(S)\boxtimes\operatorname{Pic}(S)\subset\mathrm{CH}^2(S^2),
\]
where products denote the subgroups generated. Then, **integrally**,
\[
 \ker\bigl(\mathrm{CH}^2(S^2)\longrightarrow\operatorname{End}(A)\bigr)=\mathcal I. \tag{1}
\]
Indeed for a representative $C$ subtract $S\times c$ with $c=C_*[o]+c_0$ where $c_0$ is a $K$-representative of the constant value of $C_*([v]-[o])$. This need not be a single effective point. The generic restriction is zero after extension to $\mathbf C$; the rational equivalence uses finite data. Spread over a smooth model over $K(S)$, shrink, restrict to a closed point and push down from its finite residue extension. Localization places a nonzero multiple over a proper closed subset of the first factor. This proves the original moving-lemma argument, with the transfer integer removed on $A$ by torsion freeness. It also places that multiple in $\mathcal I$: a surface over a point is a point product, and one dominating a curve is the pushforward of its strict transform, a divisor on $\widetilde D\times S$ for the normalized curve. Such divisor classes split as the two pullbacks because $\operatorname{Pic}^0 S=0$. Conversely exterior products kill $A$ by the projection formula.

For saturation, $\mathrm{CH}^2(S^2)$ has no torsion by Bloch–Merkurjev–Suslin, e.g. [Alexandrou–Schreieder, Thm. 1.1](https://www.iag.uni-hannover.de/fileadmin/iag/homepages/schreieder/publications/Bloch-map.pdf#page=2), since $H^3(S^2,\mathbf Q_\ell/\mathbf Z_\ell(2))=0$ by comparison and torsion-free even cohomology. Subtract the two integral fibre restrictions at $o$ from a class whose multiple belongs to $\mathcal I$. The remaining multiple is a divisor tensor. The **whole** Néron–Severi lattice is primitive in integral $H^2$ by Lefschetz $(1,1)$; thus its tensor square is primitive in the middle Künneth summand. Divide the tensor coefficients there. The residual Chow class is torsion, hence zero. No Picard-rank restriction is needed. In particular (1) implies equality of the actions over all extensions of $\mathbf C$ on degree-zero cycles, equality on $T(S)$ and compatibility with transpose. It does not assert the converse from $T(S)$.

For comparison, the rational transcendental quotient is [Kahn–Murre–Pedrini (14.1), Thms. 14.4.3, 14.4.8](https://webusers.imj-prg.fr/~bruno.kahn/preprints/kmp.pdf), [Pedrini, Lemma 2.3 and Cor. 2.4](https://arxiv.org/pdf/1510.05832#page=4). Restriction to the generic point also identifies the additive quotient in (1) with $\mathrm{CH}_0(S_{\mathbf C(S)})/\mathrm{im}\,\mathrm{CH}_0(S)$ by closure and the same support calculation; compare [Kahn–Sujatha §2.4](https://arxiv.org/pdf/0902.4902). This is a quotient of correspondences, not the ring of endomorphisms of the Hodge realization.

## 2. Two sibling arguments, including arbitrary noncommuting inputs

Use left actions: $P u_a$ means apply $u_a$ first. An arrow $v\xrightarrow a w$ has $k_a$ choices from $v$ and $k_{\bar a}$ choices back from $w$.

**Fixed full tree.** If $P(e_w-e_{w'})=0$ for distinct neighbors in the same star, conjugation over $K(v)$ makes all their $P$-images equal. Therefore $k_a P e_w=P u_a e_v$. Conjugate now over $K(w)$, varying the predecessor over the full reverse star, and sum. The result is
\[
 P(k_a k_{\bar a}-u_a u_{\bar a})e_w=0,
 \qquad P(k_a k_{\bar a}-u_a u_{\bar a})=0\text{ on } A. \tag{2}
\]
The second equality uses §1. This checks the order of multiplication and the degrees; injectivity of **right multiplication** by the displayed difference suffices. The associated-prime proof in IX.99 is valid: a nonzero integer acts injectively on the actual operator ring, so every associated prime meets $\mathbf Z$ in zero, and each excludes at most one integer for a fixed product of operators. This is a sufficient exclusion, not a necessity statement.

More generally let $g=u_a u_{\bar a}$. The kernels $\{P:Pg=nP\}$ for distinct integers $n$ are left ideals in **direct sum**. For a finite relation apply on the right the product of $g-n$ for all indices but one and use additive torsion freeness. Thus if the ring has finite left uniform dimension (in particular if it is left Noetherian) only finitely many such ideals are nonzero. This even bounds their number by that dimension. Alternatively, if $g$ is algebraic, every exceptional integer is a root of any nonzero annihilating polynomial of $g$. Finite generation of an associative algebra alone would not justify a Noetherian argument.

**Very general columns: no ring hypotheses.** Take a countable algebraically closed $k_0\subset\mathbf C$ defining the surface, inputs, $o$, bundles and affine column systems, including bases but not the future coordinates. Choose the column coordinates algebraically independent over $k_0$ as in IX.94b. Let $K$ as in §1 now contain $k_0$ and those coordinates. Take **any** subring of the actions of $k_0$-correspondences containing the letters. The smoothed actions qualify because their exterior corrections kill $A$.

Write $t$ for the parameters of one color, of affine dimension $N$. For $w\ne w'$ in the $a$-star of $v$, the two physical pairs are $(v,w),(v,w')$, or $(w,v),(w',v)$ for the reverse orientation. Over any fixed triple they are distinct points of $S^2$. Evaluation of the full matrix at these points is jointly surjective. Rank drop for an $r\times(r-1)$ matrix has codimension two; the two drops cost exactly four. Hence
\[
 N+2=\operatorname{trdeg}_{k_0} k_0(t,v,w,w')
 \le \operatorname{trdeg}_{k_0} k_0(v,w,w')+N-4.
\]
Equality on the left uses genericity of $t$, genericity of $v$ over $K$ and finiteness. The triple therefore has transcendence degree six: **it is generic on $S^3$ over $k_0$**. This uses only two-point values, not interpolation at a growing number of vertices. It applies at every star, including a pair involving the old parent.

If $P([w]-[w'])$ belongs to $A_K$, a transposition over $K(v)$ fixes that constant and negates the class. Torsion freeness makes it zero in $A$. Now $w$ is generic over $\overline{k_0(w')}\subset\mathbf C$, and $P$ is defined over $k_0$. Apply §1 with the former field: $P([w]-[o])=P([w']-[o])$ is constant there. Thus $P=0$. It would be wrong simply to assert that the pair is independent over $K$, or to forget that the original constant might involve $t$. The transposition removes it **before** changing the field.

This proves the full sibling test for arbitrary fixed integral inputs and their transposes, simultaneously with the IX.94b geometric and degree conditions. No additional lower bound depending on invisible Chow eigenvalues is needed for these choices. It does not assert that noncommuting K3 Chow actions have been exhibited. Nor does it require all correspondences defined **after** adjoining the parameters to descend to $k_0$. Countably many colors work as in IX.94b by using only finite subcollections in a finite relation.

**Size of the allowable coefficient ring.** Rationally the whole pre-column correspondence action ring is even
\[
 \operatorname{End}_{\operatorname{Aut}(\mathbf C/k_0)}(A).
\]
Here is a direct argument. For an equivariant additive map $P$ (automatically rational linear) and a $k_0$-generic $s$, $z=P([s]-[o])$ is fixed over $F=k_0(s)$. First it descends to $\bar F$. Indeed spread a representative over a smooth irreducible $\bar F$-variety $B$ at a generic complex parameter $b$, shrinking to flat cycle families. Take $b'$ generic over $L=\overline{\bar F(b)}\subset\mathbf C$. The two values are equivalent by conjugation over $\bar F$. Spread this equivalence over a smooth finite-type model dominating $B_L$ in the second parameter, shrinking so the equivalence holds and fibre restriction gives the indicated values. Its image contains an open of $B_L$, which meets $B(\bar F)$ by density. Choose an $L$-point above such a parameter and specialize, keeping $b$ fixed. This gives $z$ from $\bar F$. A representative there descends to a finite extension of $F$; transfer divided by the extension degree gives $z$ over $F$ rationally, since every conjugate has the same class over $\mathbf C$. Close up over $S_{k_0}$ to get a rational correspondence $C$. On every $k_0$-generic $x$, $C_*[x]=P([x]-[o])$ by conjugation. Differences generate $A$ by §1. The reverse inclusion is immediate. Compare the universal-domain representation setting of [Rovinsky §§2.1, 2.3](https://arxiv.org/pdf/math/0507388#page=3); this argument does not assume his Conjecture 2.6. This equality is **rational**: for instance $\tfrac12\mathrm{id}_A$ cannot be an integral correspondence action by (1) and integrality on $T$.

## 3. Unimodular word coordinates and exact filtered ranks

Let $B$ consist of the root and all retained children, with one available child marked in *each* star at *each* vertex. Inverse traversals of the same physical edge are removed when forming children, not in the star equations. In the free abelian group of the vertices let $L_a[v]=\sum_{w\in N_a(v)}[w]$, and put $F=\mathbf Z\langle t_a\rangle$. These are formal symbols here. For word length filtration the map
\[
 \bigoplus_{b\in B,\ |b|\le J} F_{\le J-|b|}\longrightarrow\mathbf Z^{\mathrm{Ball}_J},\qquad
 (f_b)\longmapsto\sum_b f_b(L)[b] \tag{3}
\]
is an **integral isomorphism**. Indeed solve for each marked child by the star sum at its parent minus the retained siblings and possibly the grandparent. Induction on depth gives surjectivity with the indicated filtration, and application of a letter enlarges the ball by at most one. If $V_i$ is the number of vertices at level $i$, $c$ the number of oriented letters and $b_i$ the number retained, then $b_0=V_0=1$ and $b_i=V_i-cV_{i-1}$ for $i>0$. Summing $b_i(1+c+\cdots+c^{J-i})$ telescopes to the target rank. Thus for finitely many colors (3) is unimodular; the unrestricted version follows by union. For countably many colors use finite subsystems containing all letters and prefixes involved, inheriting the markings. A product $t_a t_b$ traverses $b$ first, then $a$.

Put $R=\mathrm{im}(F\to\operatorname{End}(A))$, $I=\ker(F\to R)$ and $R_{\le n}=\mathrm{im}(F_{\le n})$. Under either sufficient sibling test in §2 the actual $R$-module generated by the $e_v$ is free on $B$: in a relation on retained vertices swap a deepest one with the marked sibling, fixing everything else through that level. Subtraction kills its coefficient by the sibling test, and a root-only relation is impossible by §1. This applies also over a larger allowed coefficient ring, with the same basis. For the ring generated by the letters, (3) identifies exactly
\[
 \begin{aligned}
 \ker\bigl(\mathbf Z^{\mathrm{Ball}_J}\to A/A_K\bigr)&=\bigoplus_{b\in B,\ |b|\le J} (I\cap F_{\le J-|b|}),\\
 \mathrm{span}_{\mathbf Z}\{e_v:|v|\le J\}&=\bigoplus_{b\in B,\ |b|\le J} R_{\le J-|b|}\,e_b. \tag{4}
 \end{aligned}
\]
No division or saturation occurs in (4). On the infinite tree the scalar kernel is generated by evaluations of any two-sided ideal generators of $I$ at all vertices and their successive left translates by the $L_a$: right translates are already sums of evaluations at vertices. In the commutative case the finite presentation in IX.99 follows by killing commutators and lifting commutative ideal generators; finite presentation is not asserted for general associative $R$. The rank formula is
\[
 r_J=\sum_{i=0}^J b_i h(J-i),\qquad h(n)=\dim_{\mathbf Q}(R_{\le n}\otimes\mathbf Q).
\]
In particular the ball ranks recover the whole word-growth function recursively, even for noncommuting inputs.

There is also a target-valued version of the moving-column result. Let $T$ be smooth projective over $k_0$, and $M$ the image of $\mathrm{CH}^j(S_{k_0}\times T)$ in additive maps $A\to\mathrm{CH}^j(T_{\mathbf C})$, a right $R$-module by precomposition. Modulo classes from $K$, the subgroup generated by $m([v]-[o])$ is $\bigoplus_{b\in B}M$: the local rule replaces a star with coefficient $m$ by $m u_a$ at the center. In the sibling proof transposition gives $2m([w]-[w'])=0$ if the value is constant. Joint genericity and §1 give $2m=0$ on $A$, hence $m=0$ by divisibility of $A$, without any torsion assumption on the target. This also gives the same deepest-swap proof. Separately, a family of roots jointly generic on each finite product over $K$ gives an internal direct sum of the tree modules: enlarge the constant field by the other finitely many roots and their algebraic closures to isolate each tree.

**Actual points instead of centered classes.** For the point-normalized construction of IX.94b §5 take $o$ the Beauville–Voisin point used in smoothing. Then $Z_{a*}[o]=k_a[o]$ in either orientation, and the star equations for $[v]-[o]$ are exact in $A$ itself. Independence modulo constants implies their span meets $A_K$ trivially. For $\epsilon:F\to\mathbf Z$, $t_a\mapsto k_a$, the subgroup of the raw ball span mapping to zero after centering is exactly
\[
                    \epsilon(I\cap F_{\le J})[o]. \tag{5}
\]
In (3) each evaluation has degree $\epsilon(f_b)$, and the root summand in (4) already realizes all these possible degrees. Thus the raw rational rank is $r_J$ plus one iff this subgroup is nonzero. Without normalization there are extra constants $Z_{a*}[o]-k_a[o]$ and (5) is not automatic.

## 4. Arbitrary fixed full trees, even at exceptional degrees

For completeness take any fixed full tree as in §1 and the actual generated ring, without a generic-parameter or regularity assumption. Define the left ideal
\[
 I_a=\{P\in R:P(e_w-e_{w'})=0\},
\]
using one pair in a full $a$-star. This is independent of the center and pair by field conjugacy and full symmetry; it is saturated since $A/A_K$ is torsion-free. Equation (2) gives an inclusion into a right-multiplication kernel, not a claimed equality.

For each retained nonroot $b$ let $b^*$ be the marked child in its group and $a(b)$ its incoming traversal letter. Then the rational module has the exact direct sum
\[
 R_{\mathbf Q}e_{\rm root}\ \oplus\!
 \bigoplus_{b\in B\setminus\{\rm root\}}
 (R_{\mathbf Q}/I_{a(b),\mathbf Q})(e_b-e_{b^*}). \tag{6}
\]
Indeed for $n$ available children the marked child is the sum over available children minus the sum of retained differences, divided by $n$. The available sum is the full star minus the possible parent. For independence, in a deepest group with coefficients $P_b$ on differences, put $U=\sum P_b$. Swapping $b$ and $b^*$ gives $P_b+U\in I_{a,\mathbf Q}$ for each retained child, hence $nU\in I_{a,\mathbf Q}$ and all $P_b\in I_{a,\mathbf Q}$. Descend and use §1. The same filtration argument as in (4) gives exact ball ranks by using $h(J)$ at the root and at each nonroot $b$ the dimension of the image of $R_{\le J-|b|,\mathbf Q}$ in $R_{\mathbf Q}/I_{a(b),\mathbf Q}$.

Integrally take the star relations and all same-star $P(e_w-e_{w'})$ with $P\in I_a$. The true relation module is their saturation. In fact for finitely many colors put $L=\operatorname{lcm}_a k_a$. Every true relation through depth $J$ is generated by those displayed relations after multiplication by **$L^J$**. First use integral marked-child elimination. A deepest remaining coefficient lies in $I_a$ by swapping with the absent marked child. For that coefficient the displayed relations give $k_a P e_w=P u_a e_v$ with center $v$ (use the *full* star). Multiplication by $L$ therefore removes the top level, after which one eliminates marked vertices again. Induct and use §1. Conversely saturation is valid by torsion freeness. Thus even for such fixed trees the only possible additional local data are already sibling annihilators.

## 5. Cubic rank and integral algebra audit

Write $X,Z=X+1,Y$ for the three actions, with the same action at the opposite letter. In the rational exterior quotient let $r$ be the normalized second-character class of the rank $-26$ kernel in IX.80a §4. The GRR computation in IX.94b §5 uses a lift with leading character $J_M$ **in Chow**. Only $u_{2,1M}u_{2,2M}J_M$ survives the codimension-six calculation modulo exterior terms: $u_0=0$ and $u_1=h+e_M$ splits. This gives symmetry; convolution gives $r^2$ because lower-degree legs on $S^2$ split and the middle correction has constant one. The descended dual tensor products give $Y=52r-104$ and $-c_2(V)=-26r^2+26q r$ in this quotient. Substitution in IX.80b (5), using odd $q$, yields $X=26(-r^2+7r-9)$. Consequently
\[
 D_0=Y^2-156Y+104X-2704=0,\qquad [X,Y]=0
\]
with symmetry for both, integrally by §1. Neither $r$ itself nor division of an arbitrary integral Chow class by $104$ has been asserted integral.

The formal commutative ring $R_0=\mathbf Z[X,Y]/(D_0)$ embeds in $\mathbf Q[Y]$ by $X=(2704+156Y-Y^2)/104$: reduction in the monic variable $Y$ over $\mathbf Z[X]$ leaves the basis $X^i,X^iY$, whose images have distinct leading degrees $2i,2i+1$. Reduction does not increase word length. The actual integral ring is $R_0$ if $Y$ is transcendental, and otherwise its quotient by $R_0\cap f(Y)\mathbf Q[Y]$ for the monic minimal polynomial $f$ over $\mathbf Q$, by torsion freeness. At word length $n$ the spanning list is $X^i$ for $0\le i\le n$ and $X^iY$ for $0\le i<n$; it is an integral basis whenever $2n<m=\deg f$, with $m=\infty$ in the transcendental case. In general its rational rank is $\min(2n+1,m)$, since it spans all powers through $Y^{2n}$ over $\mathbf Q$ before imposing $f$.

The Hodge action is $52b$ with $b^3-5b^2+6b-1=0$, irreducible by the rational root test. By (1), if $f$ exists it is divisible by
\[
 p(T)=T^3-260T^2+16224T-140608.
\]
In particular $1,X,Y$ are independent already on $T(S)$, and $m\ge3$. With $D=\sum_a k_a$, the full level counts are $V_i=D(D-1)^{i-1}$ for $i\ge1$. Six deletions per center, including the star containing the parent, give
\[
 b_0=1,\quad b_1=D-6,\quad b_i=D(D-1)^{i-2}(D-7)\ (i\ge2).
\]
Hence (4) gives exactly IX.99 (3), in particular
\[
 r_1=D-3,\qquad r_2=D(D-7)+3(D-6)+\min(5,m).
\]
The three alternatives correspond to $m=3,4,\ge5$ (including infinity), not to three different possible cubic polynomials. The sequence recovers $m$ by the root coefficient one. The congruence $k\equiv1\pmod{90161}$ is for a separate all-word nonscalarity result, not needed here.

**Exact spheres.** At each vertex choose outward $Z$- and $X$-stars neither containing its parent, possible using opposite orientations. Their difference of sums is $e_v$. Thus the centered integral span of the single sphere of radius $J$ equals the whole centered ball span by descent. With the point normalization this holds in $A$, not only modulo constants. In equal degrees (5) gives $\mathbf Z[o]$ already at radius one by $Z-X-1$, so the raw ball rank is $r_J+1$ for $J\ge1$. For arbitrary sufficiently large degrees the same rank increment holds at $J\ge2$, since $\epsilon(D_0)>0$ for $k_Y\ge172$. In equal degrees the **raw sphere** also spans the raw ball integrally for $J\ge2$: at a vertex of depth $J-1$ subtract its opposite full star sums of the color of the entering edge. They are equal in Chow, and just one contains the parent, so the raw parent is in the sphere span. Subtract its centered class to obtain $[o]$. This last step would not follow from the centered sphere calculation alone.

## 6. One primitive missing relation and a smaller test

Set
\[
 E=XY-104X-26Y+4056,\qquad H=X^2-104X-13Y+2704.
\]
Exact reduction using only $D_0$ gives
\[
                  104 E=-p(Y),\qquad 104^2 H=(Y-52)p(Y). \tag{7}
\]
Thus **$E=0$ is necessary and sufficient** for the cubic on $A$, integrally by torsion freeness. The square relation $H=0$ alone would still allow $f(T)=(T-52)p(T)$. If the cubic holds then $D_0,E,H$ give the full multiplication table on the free abelian basis $1,X,Y$; no higher identities are needed beyond these and the letter identifications and commutators.

There is even a full integral Chow formulation. Write $\widehat C=C-\operatorname{pr}_1^*((C^t)_*o)-\operatorname{pr}_2^*(C_*o)$ for the input cycles, and $\Pi=\widehat\Delta$. Form $E'=\widehat X\circ\widehat Y-104\widehat X-26\widehat Y+4056\Pi$. It has both restrictions at $o$ zero, and vanishes on $T(S)$ in cohomology. If it acts on the polarization line by $\lambda$, its cohomology class is $(\lambda/2)h\otimes h$ since $h^2=2$. Primitivity makes $\lambda/2$ integral. Then
\[
      E=0\text{ on }A\quad\Longleftrightarrow\quad
      E'-(\lambda/2)h\boxtimes h=0\text{ in }\mathrm{CH}^2(S^2)
\]
by (1) and the fibre and divisor tests. The right side concerns one explicit homologically trivial, normalized class, not an arbitrary lift of the Hodge polynomial.

Choose one orientation each for $X,Y$, and at a generic root $v$ take just
\[
 \{v\},\qquad N_X(v),\qquad N_Y(v),\qquad
                \coprod_{w\in N_Y(v)}N_X(w).
\]
There is no reversal in the last step. The rank modulo constants is exactly
\[
                  (1+k_X)(1+k_Y)-\mathbf1_{p(Y)=0\ \mathrm{on}\ A}. \tag{8}
\]
Indeed terminal swaps force one coefficient per $X$-star at $w$. After substitution the operator at each $w$ is $a_w+c_w X$. Swaps of the $Y$-children and independence of $1,X$ make both coefficients constant there. The $X$-children of the root have constant coefficient as well. What remains is one combination of $1,X,Y,XY$; the only Hodge relation up to scale is $E$. It holds in the point group exactly under (7), and is primitive with packet coefficients $(4056,-104,-26,1)$. In the normalized uncentered group subtract $(4056-104k_X-26k_Y+k_X k_Y)[o]$ from this combination. The degree correction generally cannot be omitted.

**What the other finite possibilities would entail.** If $f=p^r q$ with $(q,p)=1$ and $q$ nonconstant, the Chinese remainder projector $0\bmod p^r,\ 1\bmod q$ is a nonzero idempotent in $\mathbf Q[Y]$ acting trivially on $T$. By (1) and the Kahn–Murre–Pedrini quotient it gives a nonzero rational Chow summand of $t_2(S)$ with zero Betti realization. For $m=4$, $q=T-c$ and this projector is $p(Y)/p(c)$. If $f=p^r$ with $r>1$ the obstruction is instead a nonzero nilpotent. Nilpotence alone would not prove the desired identity for the specified $Y$. In this latter case one can correct $Y$ rationally by Newton iteration $y\mapsto y-p(y)/p'(y)$ in $\mathbf Q[Y]$: $p'$ is invertible modulo $p$ and hence modulo $p^r$, and each step squares the error ideal. This constructs a lift satisfying the cubic, not a proof that the lift equals $Y$.

## 7. Sharp radius-two support distinction for equal degrees

Here is a quantitative comparison of (8) with all tests in the ball of radius two, for six degrees equal to $k\ge5$. Work over $\mathbf Q$ and compare the formal point modules obtained from (3) with coefficient rings $R_{0,\mathbf Q}$ and $R_{0,\mathbf Q}/(p(Y))$ respectively. Call a relation **new** if it holds in the second but not the first. This removes the known local identities regardless of the unknown actual answer. Since $1,X,Y$ are independent in both, the change can occur only at the root summand in (4), in word degree two. The two new directions there are $E,H$.

* A new relation with obstruction a nonzero multiple of $E$ has support at least **$k^2+2k+1$**, attained by (8).
* For a nonzero multiple of $H$ the minimum is **$k^2+k+1$**. Use $X$ followed by the opposite $X$-star omitting the parent: the endpoint sum is $(X^2-k)e_v$. Add $-104$ times the first $X$-star, $-13$ times a $Y$-star and $(2704+k)e_v$.
* A combination using both directions costs at least $2k(k-1)>k^2+2k+1$. A lone such combination would allow an extra rational linear factor of the minimal polynomial by (7).

For the proof let $b$ be a first letter, $w$ one of its $k$ children, and $a$ a second letter. Terminal coefficients are constant on each group of $k-\mathbf1_{a=\bar b}$ children by swapping; denote the common value by $c_{wa}$. The same independence argument works in the formal module: choose markings retaining both swapped children and use (3) with the formal coefficient ring. After eliminating those groups the coefficient at $w$ is
\[
 A_b+B_b X+C_b Y,\quad
 A_b=\alpha_w+\sum_{a:Z}c_{wa},\quad B_b=\sum_{a:X,Z}c_{wa},\quad C_b=\sum_{a:Y}c_{wa},
\]
where $\alpha_w$ was its scalar coefficient. These three numbers are independent of $w$ by first-level swaps. The root polynomial is
\[
 \gamma-\sum_{b,w}c_{w\bar b}+\sum_b(A_b+B_bX+C_bY)u_b,
\]
with raw root coefficient $\gamma$. Reduce $Y^2$ by $D_0$. The coefficients of $X^2,XY$ are respectively $\sum_{b:X,Z}B_b$ and $\sum_{b:X,Z}C_b+\sum_{b:Y}B_b$. Each nonzero $B_b$ or $C_b$ requires at least $k(k-1)$ terminal points, disjoint even if both occur at the same $b$. Thus at or below the claimed packet size there is only one such nonzero number. Scale it to one.

For $E$ the mandatory terminal group at each $w$ is cross-family ($X,Z$ versus $Y$), costing $k$ per child; for $H$ it costs at least $k-1$, with equality only for the inverse letter. Comparing the remaining linear coefficients, the sums of $A_b$ in the two families must be $-104,-(26+\delta)$ for $E$, or $-(104+\delta),-13$ for $H$, with $\delta=1$ if the unique active first letter has color $Z$ and $0$ otherwise. Each family therefore costs **at least $k$ extra points**. Indeed an inactive group with $A_b\ne0$ needs at least one point per child. If there is none in that family, its active group must supply the whole negative sum, whereas the mandatory terminal group alone contributes only $0$ or $1$ to $A_b$ at a child. It too needs at least one extra point per child.

At exactly this lower cost, the extras must all be first-level coefficients: an additional terminal group costs at least $k-1$, and in the square case a noninverse instead of the inverse already costs one more per child without supplying a negative $A_b$. More explicitly, if an inactive group provides the adjustment the active group must be at its bare minimum; otherwise a negative active $A_b$ requires a scalar coefficient in addition to the mandatory group, or at least two terminal groups at that child. Hence $\sum_{b:Z}A_b\le1$ (only one negative adjustment in the $X,Z$ family and at most one bare positive contribution), while $-\sum c_{w\bar b}$ is $0$ for $E$ and $-k$ for $H$. Without the root the constant cannot be $4056$ or $2704$. This proves the additional one-point lower bound. This comparison is for **new radius-two relations**, not the shortest relations of the entire tree, which already include the $2k$ opposite-star identities in IX.94b.

The remaining cubic assertion itself is not deduced here. [Voisin, Conjecture 0.1 versus Thm. 0.3](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/JDG-97-1-A8-Voisin.pdf) distinguishes the desired correspondence vanishing from a nilpotence conclusion under further family hypotheses. Neither a theorem for surfaces with $p_g=0$ nor one for [graphs of (anti-)symplectic automorphisms](https://arxiv.org/abs/2610.39368) applies to this normalized class on a $p_g=1$ K3. The unrestricted moving-column theorem, integral detection, filtered presentation and support bounds above use no such conjecture.
