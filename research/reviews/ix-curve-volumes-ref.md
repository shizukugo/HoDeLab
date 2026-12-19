# IX.96a · referee report and extensions

## Verdict and attribution

I find the equal-inertia determinant comparison, the repeated-prime all-products argument, and the two elliptic packets at 3 and 7 correct, subject to the precision points below and the indicated moving-monodromy input. All comparisons here are on rational Betti cohomology over C, with cyclotomic coefficients on individual character summands, by correspondences algebraic in both directions. They do not assert mutually inverse Chow-motive maps modulo rational equivalence.

The closest source is [OpenAI, *Abelian covers, Gale correspondences, and the Hodge conjecture for powers*, October 6 version](https://raw.githubusercontent.com/openai/math/main/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-October-6-2026/paper.pdf). The comparison should be substantially more specific than a reference to the general theorem.

* Theorem 1.1 and §§1.3–1.4 concern Hodge-generic points of the **full marked variation**, allowing the quotient and branch points to vary, and powers with a CM companion. The general conclusion uses the companion CM theorem and a tensor criterion. It is not a licence to restrict to a fixed positive-genus quotient, root and linear system, much less successive such choices: the special subfamily need not meet the ambient Hodge-generic locus. There is actual overlap for full sphere families. Nor does absence of an implication in the fixed-base direction give priority for the construction.
* Proposition 3.3 supplies Fermat cohomology from powers of the Fermat Jacobian. Lemma 3.4, pp. 10–14, is the direct precursor: the faithful cyclic determinant (also unramified), symmetric-power quotient (3.3)–(3.5), Abel localization (3.6)–(3.8), residual Kummer functions, Fermat projective bundle and disjoint lifts (3.9)–(3.11), proper weight descent (3.12), and a resolution with projection-formula pairing and opposite character (3.13). Corollary 3.5, p. 15, passes to nonfaithful characters by cyclic quotients. Watch its inverse-pullback convention. The return direction is already substantially present, not an independent discovery. The useful sharpening is the equivariant **single labelled line**, precise twist, scalar inverse and use in a two-sided all-products reduction, not merely supply from arbitrary powers of a CM source. See also the preprint's attribution to Schoen, *Hodge classes on self-products of a variety with an automorphism*, Compositio 65 (1988), §§1–2, especially Theorem 2.0.
* [*Branch-exponent determinant sources*, Lemma 2.1 and Theorem B](https://rstation.ai/problems/hodge_conjecture/papers/66) explicitly works with an arbitrary common multiple of inertia orders rather than of the group order; it identifies the valuations by transverse winding and repeats the projective-bundle/return argument, then uses Brauer induction. The stated output is supply from the Fermat Jacobian. [Li, balanced cyclic Pryms](https://rstation.ai/problems/hodge_conjecture/papers/38/v6) and [the degree-33 transfer](https://rstation.ai/problems/hodge_conjecture/papers/20/v6) are close antecedents for labelled balanced transfers, especially on the sphere. The join and its scalar are not new: compare [Amichis Luengo, §9, Theorem 3](https://hexagonmath.org/pdf/2612.00291v1#page=8), which has the same blow-up and normal-degree computation, and the Shioda–Katsura construction. These citations concern proof overlap, not acceptance of the preprints' other claims.

The most useful additions below are (i) an elementary packet at **11**, a packet at **19** using only a fourfold theorem, (ii) the precise **odd branch count** criterion for arbitrary composite steps, with **no mixed-lcm obstruction** between separate levels, and (iii) explicit simultaneous elliptic companions. None needs a general CM Hodge conjecture theorem.

## 1. The determinant and its inverse

Write $s=m\ell>0$, $g=g(B)$, $r=2g-2+s$ and use the eigenvalue $\zeta_m^k$ of pullback by $z\mapsto\zeta_m z$. For $0<k<m$ the Hodge dimensions are $g-1+(m-k)\ell,g-1+k\ell$ in that order, by the root algebra and Serre duality. The Fermat middle line $F(m;k^s)$, with coordinate characters for pullback, has type $((m-k)\ell-1,k\ell-1)$. Thus the sign and shift in

$$\det H^1(C)_k\simeq F(m;k^s)(-g)$$

are correct. Here and below an exponent in a tuple denotes repetition. The only rank-zero boundary here is $g=0,m=2,\ell=1$: the target is the reduced line on two points, algebraic.

* For $r>0$ put $Z=C^r/\ker(\mu_m^r\rtimes S_r\to\mu_m)$, using product. Finite-quotient pullback identifies the nontrivial $k$-part with exactly the top exterior power, **only in degree $r$**: each factor has to be in $H^1_k$, and permutation has the Koszul sign. It also proves purity. Over the symmetric power the product of the roots is a section in the product-of-fibres line (norm of $L$); over a moving divisor off the branch points it distinguishes the residual orbits even with coincident entries. No ramification is to be added on the diagonals. At a specified branch point the incidence divisor has multiplicity one in the symmetric power (the constant coefficient of the local root polynomial).
* On a complete linear system the norm equation has branch form a scalar times the product of the labelled evaluation forms, counted with multiplicities. Away from $[K_B(D)]$, evaluation onto the $s$ fibres is surjective by Serre duality in degree zero; the complement is an affine bundle over a torus of dimension $s-1$, with nontrivial character around a coordinate, hence vanishing compactly supported cohomology for $k\ne0$. Branch strata have no such part. At $[K_B(D)]$ the residue exact sequence gives kernel $H^0(K_B)$ and image $R=\{\sum w_i=0\}$. **For $s=2$ the two special hyperplanes coincide when nonempty**: retain both labels, not a reduced equation with one factor. The special open torsor then splits. Ordinary proper base change/localization gives detection on the reduced special fibre $T$; its potentially mixed cohomology is not being declared pure.
* A vector-space splitting gives $Y=\mathbf P_{F_m^{s-2}}(H^0(K_B)\otimes\mathcal O\oplus s_m^*\mathcal O_{\mathbf P(R)}(-1))$, $s_m([u])=[u_i^m]$, relative dimension $g$. The lift uses the product $\prod u_i$ times the correctly scaled tautological coordinate (and a chosen constant root); scaling $u$ diagonally descends, and coordinate phases act on the root by their product. Generically the roots are all obtained; extension follows from normality of the source and finiteness of the target over the linear system. Use all source components when $s=2$. Proper surjectivity from a smooth proper **source**, not smoothness of the morphism, is what is needed in Deligne III, Prop. 8.2.5: kernel on $H^r(T)$ is $W_{r-1}$. The detected pure subspace survives. The all-nonzero coordinate character occurs once in middle degree on the Fermat variety and nowhere else (weak Lefschetz and the residue description; in dimension zero use the nontrivial characters of the points). Hence the projective-bundle formula leaves exactly the indicated all-$k$ line in the top relative summand; integration over the $\mathbf P^g$ fibres selects it.
* To make the arrow algebraic without an inverse to singular pullback, resolve a component of $Y\times_Z C^r$ dominating the chosen component of $Y$, with maps $p$ to $Y$, $q$ to $C^r$. On descended classes $(\deg p)^{-1}p_*q^*$ equals pullback to $Y$. Sum componentwise before the coordinate projector if needed. Compose with integration and projectors. The transpose of the **opposite**-character comparison is nonzero in reverse by the perfect smooth middle pairings, including on the alternating one-dimensional summands. Normalize its composite by the nonzero coefficient-field scalar. Galois translates and traces give rational correspondences on orbits (use traces of scalar multiples to span, not just the trace of one vector). This proves both directions with no standard conjecture.
* For any two nonempty zero-sum labelled blocks $\alpha,\beta$, the join gives $F(m;\alpha\sqcup\beta)\simeq (F(m;\alpha)\otimes F(m;\beta))(-1)$. In the blow-up at the disjoint coordinate axes the strict transform of the join is the line bundle's $\mathbf P^1$-bundle; neither exceptional summand contains the all-nonzero character. Fibre degree of the normal class is $m-m-m=-m$, so the transpose times $-1/m$ inverts the join. This works also for two-letter blocks (points). Coordinate permutations carry the labelled lines isomorphically; no commutation with a permutation mixing the two blocks is needed. A degree lift $d\mid M$ uses $[u_i]\mapsto[u_i^{M/d}]$, pullback and normalized trace. In particular opposite pairs can be inserted **or deleted**.

### Arbitrary inertia version

The same proof extracts a labelled comparison from the preceding sources for any finite abelian curve cover and a nontrivial character. Pass to its faithful cyclic quotient of order $q$. Retain just the $s$ active points, and write the character of their positive meridians as $e^{2\pi i b_i}$, $0<b_i<1$, in the pullback convention above. Then $\sum b_i$ is integral. For any common denominator $M$ of the $b_i$, if $s\ge2$ the line is

$$F(M;M b_1,\ldots,M b_s)(-g).$$

Indeed, on the special projective space the Kummer class modulo $q$th powers is a constant times $\prod_{i>1}(w_i/w_1)^{q b_i}$: a transverse disk has winding one, and projective space has torsion-free Picard group. On $Y$ a root is a constant times $\prod_{i>1}(u_i/u_1)^{M b_i}$. Each chosen lift is equivariant for coordinate phases acting through that character, **even if $q\nmid M$**. Use the disjoint family of all constant translates to cover every component; restriction to at least one copy is nonzero. Handle $s=2$ separately by the split special open and points, or take all lifts on the finite Fermat base and use the same ratios. For $s=0$ the special system is $|K_B|$ and the line is $\mathbf Q(-(g-1))$ after coefficient extension (the rank-zero $g=1$ case is the unit). This extension is a fibrewise comparison, not a monodromy assertion for arbitrary profiles.

## 2. All products and repetitions

Use the full independent equation spaces, or a finite rigidification when working projectively: scaling changes monodromy only by a finite deck factor. At each stage invoke the moving result only on the fibre with the previous tower fixed. The projection onto the previous connected monodromy is surjective after restriction to the appropriate nonempty smooth open with connected fibres; equivalently use the relative open section parameter space and general-position path lifting. The vertical subgroup supplies the full new derived product, so commutators remove a possible scalar ambiguity in lifts from earlier stages. Alternatively each character determinant has finite monodromy: the integral cyclotomic action and the polarization give units of absolute value one at every embedding. Thus repeated degrees and repeated primes do not force a diagonal relation between **different independently moving stages**. Powers of the same chosen curve, in contrast, carry the same action.

Very general means simultaneously outside the countably many Hodge exceptions for the tensor words, retaining all fixed old and auxiliary factors; one can also induct fibrewise with the future fixed Fermat factors already adjoined. A very-general rational Hodge tensor is invariant under connected monodromy (fixed part/Hodge loci and the polarized type-$(0,0)$ subsystem). Apply the $SL$ and $Sp$ tensor invariant theorems. Pairings are projected diagonals, volume slots are alternating degree-one summands, and the rank-one case has its degree-one slot. The character and curve degree projectors and these placements are algebraic. In a spanning sum with possible dependencies, split the resulting **surjection of polarizable Hodge structures** to lift a Hodge class; an algebraic splitting is not required. Keep the old product's whole cohomological degree so no algebraic Künneth projectors on an arbitrary old $P$ are assumed. For the converse insert projected slots in powers of the new curves and apply the algebraic inverse, with both placements and inverses taken over full rational orbits. This explains why the precise projected-slot equivalence is stronger than one-way CM supply.

For $m_i=p$ an odd prime put $U_{p,k}=F(p;k^p)$. The join gives

$$D_{i,k}=U_{p,k}^{\otimes\ell_i}(-(g_i+\ell_i-1)).$$

On the unit group the circle differences are $p-2[uk]_p$. Their translates span all odd functions: the coefficient at any odd character is a nonzero multiple of $B_{1,\chi}$, by primitivity and the functional equation with $L(1,\bar\chi)\ne0$. Here use Galois translates of the **circle cocharacter**, not an assertion that Galois preserves a complex Hodge filtration. CRT separates different primes (average over each independent variable). With the old torus separated, for each $p$ and each pair $\pm k$ it is the **total signed number of $U$ slots**, including the $\ell_i$ multiplicities over all stages, that must vanish. Pairing across different stages is then algebraic by the common $U$ and its opposite. This proves exactly the repeated-prime assertion, not just a statement with distinct primes.

For a useful sharper separation condition take $T_0$ the abelian quotient of the joint old Hodge group (circle convention). It suffices that the complexified rational character module of $T_0$ contain no odd Dirichlet character of conductor dividing any **single** moving level. Indeed the additional projected-line torus has character module a subquotient of a sum of the corresponding odd modules. A proper connected subdirect product would give a common nonzero torus up to isogeny, impossible by finite Galois semisimplicity. A totally real intersection of an old splitting field with the full cyclotomic compositum suffices but is stronger. If extra donors are used below, impose this separation on the **remaining** old part against the moving and donor levels. A CM elliptic companion stipulated in a packet is not part of that remaining old part.

For the sphere boundary $g=0,\ell=1$ the same mixed-signature reasoning extends to every $m$ with $\varphi(m)>2$ if using the mixed-block monodromy input of IX.92a: the only definite labels are $1,m-1$, conjugate to a mixed unit label, and all other labels are mixed. At $m=2$ there is no new $H^1$, at 3 there is a rank-one pair. At 4 and 6 the primitive definite rational summand is isogenous on Jacobians to $E_{-4}^2$ and $E_{-3}^4$, respectively: one of the two field embeddings is entirely holomorphic, and rational weight-one Hodge maps are algebraic up to isogeny. Keep actual elliptic $H^1$ slots there, not just their even determinants, for a two-sided assertion with arbitrary old coefficients. The other labels are mixed. This qualification is unnecessary in the stated sphere range of IX.96.

## 3. Elliptic resonance, including 11 and 19

Let $K=\mathbf Q(\sqrt{-p})$, $p\equiv3\pmod4$, $E$ a CM elliptic curve with this field, $A_+$ its holomorphic line, and $A_-$ the opposite. Write $\eta=(\cdot/p)$, $R$ for the nonzero squares. Let $n_k$ be the net $U$ count against $-k$ for $1\le k<p/2$, and $a$ the net elliptic count. The Fourier argument with the extra character $\eta$ gives precisely

$$n_k=t\eta(k),\qquad a=-t C_p,\qquad C_p=\sum_{k<p/2}\eta(k)(p-2k)=-\sum_{j=1}^{p-1}j\eta(j).$$

Here $t=n_1\in\mathbf Z$. Cancel opposite pairs; it remains to supply $W_p=\bigotimes_{j\in R}U_{p,j}$ against $C_p$ opposite elliptic lines, and its conjugate. For $p>3$, $\sum R=0\pmod p$, so two groupings of the same letters give

$$W_p\simeq F(p;R)^{\otimes p}(-(p-|R|)).$$

For $p=3$, $C_3=1$ and $U_{3,1}=A_+$ by the Fermat cubic; do **not** use a one-letter Fermat block. For $p=7$, $R=\{1,2,4\}$ and $C_7=7$. In the rational six-line orbit of $(1,2,4)$ average the cyclic coordinate rotation. It permutes two triples freely, leaving rational rank two, with nonzero projection to each line. The invariant field of $\langle2\rangle$ in $\mathbf Q(\zeta_7)$ acts and is $K$. This gives an elliptic isogeny factor, whence $F(7;R)=A_+$, $W_7=A_+^{\otimes7}(-4)$. For a single step over $E$, $r=p\ell$ and $|t|$ is a positive multiple of $\ell$ in a resonant word. The first resonant slot length is $r(p-1)/2+\ell |C_p|$, namely $4\ell,28\ell$ as stated. This counts $H^1$ slots for the single step, not a uniform lower bound after arbitrary independent towers. The unconditional packet conclusion concerns the named elliptic base/companions, not uncontrolled additional old factors.

### 11: only surfaces and an elliptic isogeny

Here $R=\{1,3,4,5,9\}$, $C_{11}=11$. There is an elementary algebraic comparison

$$F(11;R)\simeq F(22;1,3,18)(-1)\simeq A_+(-1).$$

Indeed at level 22 the surface words $S=(2,10,11,21)$ and $3S=(6,8,11,19)$ are algebraic by Lefschetz $(1,1)$: every unit multiple has residue sum 44 (for $S$ use $[2u]+[11-u]+11+[-u]$). Join both to $(1,3,18)$ and remove the pairs $(1,21),(3,19),(11,11)$. The remaining letters are exactly $2R$, up to order. The degree lift and inverse joins prove the displayed comparison, including the twist by weights. The holomorphic units of $(1,3,18)$ are $1,3,5,9,15$ modulo 22, precisely those reducing to squares modulo 11. The rational ten-line orbit has $K$-action with one embedding entirely holomorphic, so is $H^1(E)^5$ up to isogeny. Some copy maps nontrivially to the selected line; the opposite transpose returns it. Thus $W_{11}=A_+^{\otimes11}(-17)$ and the single-step length is **$66\ell$**.

### 19: a fourfold, not a general CM theorem

Here $H=\langle7\rangle=\{1,7,11\}$ and $R=H\sqcup4H\sqcup5H$, with the three residue sums $19,19,38$ respectively. $C_{19}=19$. Average cyclic rotation on the rational 18-line orbit of the Fermat-curve triple $H$. The six invariant lines, one per coset, give $H^1(B)$ for an abelian threefold by the rational idempotent in the Jacobian. Each projects nontrivially to any labelled representative of its coset. The field $\mathbf Q(\zeta_{19})^H$ acts (the rotation transports the diagonal field action by $7$ or its inverse), with its six distinct embeddings; it contains $K$. On the three cosets in $R$ the $K$-signature is $(2,1)$. Choose the $K$-action on $E$ so that the same embedding selects $A_-$. The Weil plane $\bigwedge_K^4 H^1(B\times E)$ is of type $(2,2)$ and algebraic by the abelian fourfold theorem, e.g. [Markman, Cor. 1.6.1](https://arxiv.org/pdf/2502.03415#page=9); alternatively [Milne, Prop. 1.6](https://www.jmilne.org/math/articles/tcav2.pdf#page=5) allows rescaling the elliptic polarization to discriminant one, followed by [Floccari–Fu, Thms. 1.1–1.2](https://arxiv.org/pdf/2504.13607#page=2). Compatible polarizations come from the invariant field action or averaging.

Pull the selected embedding component back by addition on three copies of $B$, project onto degree one on each by multiplication eigenprojectors, then onto the three specified distinct coset lines. Exactly one term of the alternating tensor survives, nonzero. Pairing with the elliptic line and using the opposite transpose gives $\bigotimes_{j=1,4,5} F(19;jH)\simeq A_+(-1)$. Two joins give $F(19;R)\simeq A_+(-3)$, whence $W_{19}=A_+^{\otimes19}(-67)$ and first length **$190\ell$**. This does not use a conjectural algebraicity theorem for a higher-dimensional Weil variety.

## 4. Composite steps: an exact reduction, not just sufficient examples

**Statement.** In the monodromy range of the projected-slot theorem take any finite number of independent steps of any orders $m_i$, with $s_i=m_i\ell_i$ simple points. Keep the old products with the separation above. Then the rational Hodge conjecture for **all new mixed powers** is equivalent to:

1. the rational Hodge conjecture for all old mixed powers; and
2. for each individual $m_i$ with **$s_i$ odd**, the rational Hodge conjecture for the Fermat varieties of degree $m_i$ in all dimensions.

In (2) there is no condition on the lcm. Each individual list reduces to one Hodge word for every divisor $q$ that is a product of a nonempty even number of distinct odd primes. All even branch counts, however composite their levels, cost nothing. Odd prime powers cost nothing either. The necessity of (2) is fibrewise and needs neither separation nor moving monodromy. If one adjoins additional Fermat factors of arbitrary levels already known individually in all dimensions, or elliptic donors as in §5, the sufficiency still holds. In particular, for any set of degrees the all-dimensional conjecture separately for each degree implies it for all mixed products of those Fermat varieties, **even when the lcm has new exceptional divisors**.

The following proof spells out the support argument because merely citing the obstruction group at the lcm would not yield the statement. The single-level ingredients are old: Kubert, Yamamoto, Aoki; compare [Anderson, §5.3](https://arxiv.org/pdf/math/9710225#page=37), [Kubert, sign cohomology](https://www.numdam.org/item/10.24033/bsmf.1892.pdf), [MMRV, §§3–4](https://arxiv.org/pdf/2609.27301#page=25), and [Saller, Thm. 2.2, Rem. 2.3 and §9](https://zenodo.org/records/23571028). In particular Saller flags a problem with a literal recursion for four or more primes; no such recursion is used here. Compare [Li, odd-degree fourfolds](https://rstation.ai/problems/hodge_conjecture/papers/104/v4) for more restricted common-support consequences. I make no priority claim for the underlying distribution or parity calculation.

### 4.1 Letters and algebraic relations

Fix a common level $M$. A letter is $[x]$, $0\ne x\in\mathbf Q/\mathbf Z$ of order dividing $M$. Set $\psi(x)=1-2\{x\}$ for nonzero $x$ and $\psi(0)=0$. The joined Fermat word is Hodge on its full rational orbit exactly when

$$\sum_x a_x\psi(ux)=0\quad(u\in G_M=(\mathbf Z/M)^*).$$

Call this balanced. For genuine even-length words balance at 1 implies that the sum of letters is zero modulo 1. Conversely we use actual zero-sum blocks and their joins, not individual fractional letters as motives. The empty word denotes the unit. Degree lifts, permutations, joins, deletion of opposite pairs, conjugation of coefficients and inverse joins imply the following integral rule: if two genuine balanced words differ modulo $[x]+[-x]$ by a signed integral sum of algebraic balanced words, algebraicity of one implies that of the other. Replace negatives by conjugates, insert pairs to get an exact equality of multisets, then remove pairs. This is not a tensor-root inference.

For a finite divisor-closed set $D$ containing 1, form $U(D)$ on letters of orders in $D$, **including** $[0]$, modulo

$$[x]-\sum_{p y=x}[y],\qquad p\text{ prime},\quad p\,\operatorname{ord}(x)\in D.$$

Write $c[x]=[-x]$, $U=U(\{d:d\mid M\})$. For $x\ne0$ the corrected relation

$$\sum_{p y=x}[y]-[x]-\sum_{j=1}^{p-1}[j/p]$$

is algebraic modulo opposite pairs. One geometric proof uses §1 on the normalization of $z^M=1-t^p$ over the sphere. Choose $p b=x$ and the label $M b$. Its active letters are $L=(b^p,-p b)$. But this curve is a quotient of $z^M+v^M=1$ by $t=v^{M/p}$; the selected $H^1$ is the sum of the $p-1$ distinct triples $R_j=(b,j/p,-b-j/p)$, $1\le j<p$. All entries are nonzero since $p b\ne0$. Its determinant is their tensor product by ordinary alternating placement. Thus $L$ joined with the conjugates of the $R_j$ is algebraic by the comparison and perfect pairings. Its class modulo pairs is exactly the corrected relation. Alternatively this is a motivic Hasse–Davenport comparison, [Otsubo–Yamazaki, Thm. 7.2](https://arxiv.org/pdf/2402.06072#page=25). The $x=0$ relation is simply the sum of the nonzero $p$-torsion letters. For odd $p$ the correction is a union of pairs, for $p=2$ it is the single half-letter. Thus for a difference of **even-length** genuine words lying in $(1+c)U+\mathbf Z[0]$, lift the equality to the free letters, discard $[0]$, and use the corrected relations. The residual half-letter coefficient is even by parity and hence a sum of pairs. This proves algebraic equivalence of the words in this situation.

### 4.2 Integral support and odd Fourier detection

Use the bounded complex $C_j(D)$ with basis $[x,I]$ for a $j$-element set of distinct primes and $\operatorname{ord}(x)p_I\in D$, $p_I=\prod_{p\in I}p$. Boundary is the alternating sum, over $p\in I$, of

$$[x,I\setminus p]-\sum_{py=x}[y,I\setminus p].$$

The commuting lift operations give a complex, with $H_0=U(D)$. Filter by $n=\operatorname{ord}(x)p_I$ in any divisors-first order. The graded piece at $n$ is, up to signs, the tensor over $p^a\Vert n$ of the two-term maps

$$\mathbf Z[(\mathbf Z/p^{a-1})^*]\longrightarrow\mathbf Z[(\mathbf Z/p^a)^*]$$

sending a unit to the sum of its primitive lifts, with the group at 1 a singleton. Indeed write $x$ as its primitive numerator at the exact denominator $n/p_I$ and use CRT: only the lifts increasing that denominator by $p$ remain in this grade. These maps have disjoint nonempty supports with coefficients one, hence inject with free cokernel. It follows inductively that the complex resolves $U(D)$, this group is free, and for $D'\subset D$ divisor-closed, $U(D')\subset U(D)$ has free quotient (order $D'$ first). In characteristic zero the same graded calculation gives exactly one occurrence of each unit character of conductor $n$ at grade $n$. In particular $U_{\mathbf C}$ for the full divisor set is the regular $G_M$-module.

The functions $\psi(ux)$ kill the distribution relations by direct summation. At the primitive conductor $f$ of an odd character $\chi$, their Fourier coefficient evaluates at $1/f$ to $\sum_{a\in G_f}\chi(a)(1-2a/f)=-2 B_{1,\chi}\ne0$ up to the nonzero index of the reduction kernel. Thus they span the full odd dual. A word is balanced iff its image in $U$ is $c$-fixed, integrally by freeness. In particular **the double of every balanced word is algebraic**, since twice its class is a norm. This does not assert that the word itself is algebraic.

### 4.3 Necessity and the mixed-level step

For any Fermat Hodge word $\alpha$ at a level $m_i$ with $s_i$ odd, use one determinant slot at stage $i$ per letter. The result is $s_i\alpha$ (each letter repeated $s_i$ times), with Tate shifts, by §1 and joins. If all the curve powers satisfy the conjecture, the projected class is algebraic and the inverse correspondences give algebraicity of $s_i\alpha$. Remove $(s_i-1)/2$ copies of the algebraic double by conjugates and cancellation, leaving $\alpha$. This proves necessity for every primitive Hodge character; ambient cohomology is Tate and Fermat primitive cohomology is exhausted by the all-nonzero zero-sum characters.

Conversely, take $D$ the divisor closure of the odd-$s_i$ levels and all extra Fermat donor levels, together with 1. For any balanced word $w$ arising after the projected-slot reduction, $w\in U(D)+2U$: all other levels contribute even multiplicities. Since $U/U(D)$ is free, $\bar w=2\bar v$ and $c\bar w=\bar w$ imply $c\bar v=\bar v$. Hence for a lift $v$, $w-(1+c)v$ belongs to $U(D)^c$. It remains to see that

$$U(D)^c/(1+c)U(D)$$

is spanned from the individual levels in $D$, not from arbitrary lcms.

Place the resolution $C_j(D)$ in degree $-j$ and use vertically the two-sided Tate complex alternating $1-c$ out of even degrees and $1+c$ out of odd degrees, with the usual total signs. Horizontal boundedness justifies either filtration; resolving first yields the displayed group in total degree zero. Terms with $x\notin\{0,1/2\}$ form a subcomplex (a lift of a nonfixed point is nonfixed), vertically acyclic because they are free $c$-orbits. Discard them. For odd levels only $[0,I]$ remains, with zero horizontal differential. In general fix an odd-prime set $I$, $u=p_I$. The surviving symbols are $[0,I]$ if $u\in D$; $[1/2,I]$ and $[0,I\cup\{2\}]$ if $2u\in D$; also $[1/2,I\cup\{2\}]$ if $4u\in D$. All odd-prime boundaries vanish. The 2-boundary from the last two symbols containing 2 to $[1/2,I]$ has coefficients $-1,+1$ up to common sign. Split off the contractible pair, leaving one extra cycle if $4u\in D$. Thus total degree zero has one $\mathbf F_2$ basis element for each product $q\in D$ of an even number of distinct members of $\{4,3,5,7,11,\ldots\}$, including the empty product. **Naturality** is explicit: $[0,I]$ comes from the divisor set of $u$, and the extra cycle from that of $4u$; the empty case is $[0]$, irrelevant to the letters.

Each nonempty generator can be represented by a genuine Hodge word at its own level $q$. Lift to a $c$-fixed class of $U(\operatorname{div}q)$, delete $[0]$ modulo the empty generator and turn negative letters into opposites modulo norms. If needed at even level append $[1/2]$, zero by the 2-relation at zero; odd level already forces even length by the balance equation at 1. The resulting word is even, balanced and zero-sum. Its algebraicity follows from the single-level hypothesis for an individual level containing $q$, by degree lift and trace. The integral rule of §4.1 now proves algebraicity of $w$. This proves the statement including arbitrary repetitions, without postulating algebraicity at the common level.

## 5. Explicit individual levels and simultaneous elliptic companions

Here are small fully checkable certificates, avoiding any blanket assumption about Fermat fourfolds. In the table $q=bp$, $b=3$ or 4, $p$ an odd prime other than $b$, and $d=q$ or $2q$. Each indicated surface word has sum $2d$ after every unit multiple (check representatives up to sign), hence is algebraic by Lefschetz $(1,1)$.

| $q$ | $d$ | word | detector |
|---:|---:|---|---|
|12|12|$(1,4,9,10)$|$2\bmod4$|
|15|15|$(1,6,10,13)$|$3\bmod6$|
|20|20|$(1,4,17,18)$|$2\bmod4$|
|21|21|$(1,4,18,19)$|$3\bmod6$|
|28|28|$(1,9,21,25)$|$4\bmod8$|
|33|66|$(1,25,44,62)$|$6\bmod12$|
|39|78|$(1,32,61,62)$|$6\bmod12$|

For the detector let $\chi_b$ be the primitive odd character modulo $b$, zero on nonunits. Send $[a/q]$ to $\chi_b(a)$ modulo $p-\chi_b(p)$. This kills norms and $[0]$ and respects distribution: the $p$ lifts have the same residue modulo $b$, and the other prime's lifts run through all residues modulo 3 or cancel in pairs modulo 4. For $d=2q$ with $q$ odd, eliminate odd numerators by $[a/(2q)]=[a/q]-[(a2^{-1})/q]$; even numerators halve. Equivalently the weights are $2\chi_3(a)$ for odd $a$, $\chi_3(a/2)$ for even $a$, which also satisfy the distribution relations directly. The nonzero value detects the unique nonempty generator at $d$, so the algebraic surface supplies it, including its restriction back to $q$. By §4 this proves all-dimensional HC whenever every nonempty exceptional divisor is in the table. For the moving levels with odd branch count this includes arbitrary odd prime powers and all levels supported on a single pair $\{3,p\}$ with $p=5,7,11,13$, in **any mixture across stages**, even with unrestricted even-count steps. The individual low-degree phenomena are not new; compare Saller and the papers linked in §4.

The following elliptic factors can all be kept at once, as base curves or spectators. Write $-D$ for the fundamental discriminant of the imaginary quadratic field. The triples are curve lines at the specified degree.

| $D$ | degree | triple |
|---:|---:|---|
|3|3|$(1,1,1)$|
|4|4|$(1,1,2)$|
|7|7|$(1,2,4)$|
|8|8|$(1,1,6)$|
|11|22|$(1,3,18)$|
|15|15|$(1,2,12)$|
|20|20|$(1,1,18)$|
|24|24|$(1,1,22)$|
|39|39|$(1,16,22)$|

For each row, summing the three least residues after multiplication by $u$ gives the degree precisely when the Kronecker symbol $(-D/u)$ is $+1$; this is a finite check on the units of the indicated degree. The full rational orbit is therefore isotypic for the CM elliptic curve by the field action and weight-one full faithfulness, giving algebraic comparison on a selected copy in both directions. Add $D=19$ by §3 with $F(19;R)$ and its Tate shift. Each donor degree has only exceptional divisors from the preceding table, if any. Replace each elliptic line by its Fermat donor and use §4 on the combined word. Hence there is no need to assume separation between these elliptic fields, or between them and the moving degrees. If the rest of the old part has no torus, no further separation is needed. For example the conjecture holds for all mixed powers of independent towers over these elliptic curves having arbitrary even branch counts and the odd levels just listed, together with any of these elliptic spectators. Distinct imaginary quadratic fields not occurring in a single level can alternatively remain in the separated old part. These are sufficient explicit examples, not a classification of elliptic donors.
