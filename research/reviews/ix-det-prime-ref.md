# IX.49 · Referee check of the determinant and odd-prime argument; exact orders and varying fields

**Verdict.** Sections 1–2 of the determinant draft are correct. The sign, different, dyadic parity, rank-one normalization, single finite Hasse change, and index-three example all work. I would spell out the distinction between an order *of a specified index* and a *specified order*, and use the existence theorem over the cubic field, not just Hasse–Minkowski uniqueness. Below are details and two extensions:

* For a fixed totally real cubic field there is a **necessary and sufficient test for each prescribed odd-index multiplier order**, not just prime index. It is a subset-product test in one finite narrow ray class group modulo squares. Odd-index orders exist precisely when 2 ramifies. In that case **a positive density of rational primes** occur as exact indices.
* Allowing the field to vary, **every integer $n>1$ occurs as an exact index**. For each fixed $n$ there are $\gg_n X^{1/3}$ pairwise nonisomorphic totally real **nonnormal** cubic fields of discriminant at most $X$ doing this on degree-two Picard-one complex K3s. This includes infinitely many attaining the absolute minimum two and infinitely many with exact index three. The fields can be chosen monogenic; this last adjective applies to their maximal orders, not automatically to their multiplier orders.

All assertions here are about the Hodge action and the integral lattice. No nonscalar algebraic correspondence on a rank-21 transcendental structure follows. In a claim about an integral correspondence, “nonscalar” needs to mean nonscalar **on the transcendental space**; the divisor part is irrelevant. An individual scalar may generate a proper suborder of the multiplier order.

## 1. Determinant line, including wild dyadic places

Use $L=-h^\perp$ (negate the form, $h^2=2$), of signature $(19,2)$, absolute determinant two. At Picard number one this is the negative transcendental lattice. For $E$ totally real cubic, $O=O_E$, write the rational form as $\operatorname{Tr}_{E/\mathbf Q}\Phi$ with $E$-rank seven. Self-adjointness gives this representation by applying trace duality to $c\mapsto(cx,y)$; the signatures of $\Phi$ are $(5,2),(7,0),(7,0)$, so $\det\Phi$ is totally positive. The endomorphism and period arguments are recalled in §7 below.

For any number field $K$, write $\mathfrak d$ for its different. For a torsion-free finite $O_K$-lattice $M$ of odd rank $m$ with even integral trace of the nondegenerate symmetric $K$-pairing $\Psi$, the asserted line is
\[
 D=\mathfrak d^{(m-1)/2}\bigwedge_{O_K}^{m} M,\qquad b_D=\operatorname{Tr}_{K/\mathbf Q}(\det_K\Psi).
\]
The pairing is restricted to the indicated lattice in the rational exterior line, not the trace of a power of the original trace matrix.

At $v\mid q$ put $R=O_{K,v}$, take $dR=\mathfrak d_v$, and take an $R$-basis of $M_v$. Trace integrality against *all* multiples of each basis vector puts $A=d\Psi$ in $M_m(R)$. The trace dual is $A^{-1}R^m$; its index over $R^m$ is $q^{f_v v(\det A)}$, with $f_v$ the residue degree and $v$ normalized to take value one on a uniformizer. In the induced basis of $D_v$, the pairing coefficient is $d^{m-1}\det\Psi=d^{-1}\det A$, hence the same contribution. This proves absolute discriminant equality. More generally the rational trace determinants agree modulo squares: for any rational $K$-basis the transfer determinant class is $\Delta_K^m N_{K/\mathbf Q}(\det\Psi)$ by diagonalization, whereas the line has exponent one on $\Delta_K$. The same computation works over a rational completion and on any product of its field factors. Alternatively, compare indices after choosing a sufficiently small full-$O$ sublattice: each index enters squared.

For $q=2$ the separate factors of the integral $O_K\otimes\mathbf Z_2$-module are orthogonal by the idempotents, and each is even. Write $B=R/2R=k[t]/(t^e)$, $k$ the finite residue field and $e$ the ramification index. This follows from the unramified subfield and a uniformizer of the totally ramified part. The trace functional $\lambda(z)=\operatorname{Tr}_{K_v/\mathbf Q_2}(z/d)\bmod 2$ is perfect under multiplication, by the dual calculation. The functional $\lambda_0$ given by the $k/\mathbf F_2$ trace of the coefficient of $t^{e-1}$ also gives a perfect pairing (multiply the lowest nonzero term up to the top and use finite-field trace duality). Thus $\lambda(z)=\lambda_0(uz)$ for a unique **unit** $u\in B$. A nonunit would annihilate a nonzero ideal.

Let $N=\{z:\lambda(zs)=0\ \forall s\in B^2\}$, with $B^2$ the Frobenius image. This image is precisely the even powers with arbitrary coefficients, since $k$ is perfect. Hence $uN$ is the sum of the $k t^i$ with $0\le i<e$ and $i\equiv e\pmod 2$: the forbidden degrees are $e-1-2j\ge0$. In particular $N$ is stable under $B^2$ and $NN\subseteq B^2$, since $u^{-2}$ is a square. Evenness on all multiples of the basis vectors says $A_{ii}\bmod 2\in N$. Symmetry cancels each non-involution in the determinant with its inverse in characteristic two. An involution contributes a square times an odd number of diagonal entries, hence an element of $N$. This proves $\det A\bmod2\in N$, exactly evenness of the trace line. No tameness or global principality is needed.

For $m=7$ with full $O$-action the line would give a positive even ternary lattice of determinant two. A closed Euclidean ball of radius sufficiently close to $\sqrt2$ from below has volume $>8\sqrt2$ (at $\sqrt2$ the ratio is $\pi/3$); Minkowski gives a nonzero vector of square $<2$, impossible. Thus **index one is impossible**, for normal as well as nonnormal fields, even with total ramification at two.

References: [A. V. Sutherland, MIT 18.785 (Fall 2019), Lecture 12, Definition 12.2 and Propositions 12.3–12.4](https://math.mit.edu/classes/18.785/2019fa/LectureNotes12.pdf) for the inverse different and localization/completion; [J. S. Milne, *Algebraic Number Theory* v3.08, Proposition 7.50, Corollary 7.51, Proposition 7.55 and Remark 7.56](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=129) for the local presentation, [Theorem 4.19](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=78) for Minkowski. The parity argument above is a direct proof.

## 2. Prime index, and the places at which an odd order can fail to be maximal

Let $A\subset O$ be a unital order of odd index. Write $A_q=A\otimes\mathbf Z_q$, $O_q=O\otimes\mathbf Z_q$. Use $v$ for a prime of $E$ and $q$ for its rational prime. On the determinant line choose a basis with coefficient $\delta=\det_E\Phi$; changing the basis only changes $\delta$ by a square. An $O$-lattice on this line is a fractional ideal $I$. The local defect exponent is
\[
 a_v=v\big((\delta)\mathfrak d I^2\big).
\]
Integrality means $a_v\ge0$, and its contribution to the trace determinant is $q^{f_v a_v}$. At places with full local action use the determinant line of §1, in particular at 2. At each odd $q\mid[O:A]$ choose the local fractional ideals to put every $a_v$ in $\{0,1\}$ by adding even valuations. The sum $\sum_{v\mid q} f_v a_v$ is even by the rational determinant comparison and the unimodularity of $L_q$. It is at most three. Thus it is zero or two. In the latter case the defect is either two distinct degree-one primes or one degree-two prime. In both cases the product of the defective primes is
\[
 B_q=(q)\mathfrak r_q^{-1},\qquad N\mathfrak r_q=q,
\]
with $B_q$ squarefree **as an ideal**. Here $N$ denotes absolute ideal norm. The local lattices patch; directions for patching are given below. The resulting positive even ternary lattice has determinant $2m^2$ for a squarefree $m\mid[O:A]$, and $m\ne1$ by §1.

There is a necessary residue condition for the **given** $A$:
\[
 A\longrightarrow O/B_q\quad\text{has image contained in the scalar }\mathbf F_q. \tag{1}
\]
Indeed the image of $A_q$ in $\prod_{v\mid q}k_v$ is a finite reduced $\mathbf F_q$-algebra, a product of fields. Its idempotents lift into $A_q$: lift a $0,1$-valued vector and iterate $x\mapsto3x^2-2x^3$, which squares the errors at 0 and 1; $A_q$ is closed in $O_q$. Thus $L_q$ splits orthogonally into blocks, each unimodular. If the two degree-one defects were distinguished, the two projections to $\mathbf F_q$ would come from different factors and hence be separated by an idempotent. A block containing only one defect has odd determinant valuation modulo two, impossible by §1 applied to that product of field factors. If the residue-degree-two defect had full image $\mathbf F_{q^2}$, it would be a block by itself (the other factor has degree one), and $e_v=1$. Surjectivity modulo $q$ gives full local integers by Nakayama. Unimodularity of its trace lattice would then force defect zero. This proves (1), including partially ramified $q$.

For $[O:A]=p$ prime the only possible $m$ is $p$. Conversely, start with any positive even ternary lattice of determinant $2p^2$ with unital self-adjoint $O$-action. Rationally it is one-dimensional over $E$; trace duality writes it as $(I,\operatorname{Tr}(\delta xy))$, with $\delta$ totally positive. At $p$ its discriminant group has no nonzero isotropic subgroup, since adjoining such a subgroup gives an even overlattice of determinant two (the dyadic completion is unchanged). A cyclic group of order $p^2$ would have the isotropic subgroup of multiples of $p$; the actual group is $\mathbf F_p^2$ and anisotropic. Also every $a_v\le1$ there: otherwise $f_v=1$, and replacing $I_v$ by $\pi_v^{-1}I_v$ preserves integrality and lowers the determinant to two. Thus the defects above are exactly those obtained from this ternary input. The preimage of the scalar field in $O/B_p$ has index $p$, and is the unique order of that index compatible with (1) for this choice of defect. The full converse, including exactness, is proved next.

For gluing we use $Q(x)=(x,x)/2\bmod\mathbf Z$ on the discriminant group; the draft's $q(x)=(x,x)\bmod2\mathbf Z$ is twice this convention. The inverse image of a totally isotropic subgroup $H$ in the dual is the even overlattice with discriminant form $H^\perp/H$; this follows directly by taking duals. See [Miranda–Morrison, *Embeddings of Integral Quadratic Forms*, II §10](https://web.math.ucsb.edu/~drm/manuscripts/eiqf.pdf#page=79).

## 3. The converse for every odd-index order

**Criterion in ternary form.** A given odd-index $A$ occurs exactly when a totally positive $\delta$ and a fractional $O$-ideal $I$ give an even integral ternary trace lattice with determinant $2m^2$, $m$ squarefree dividing $[O:A]$, all odd $a_v\in\{0,1\}$, and (1) at every $q\mid m$. No anisotropy requirement at each separate prime is necessary. In particular for prime index the draft's existential equivalence holds without any further condition on the input lattice.

**Parity of switches.** For each $q\mid m$ the discriminant part is a nonsingular plane over $\mathbf F_q$. The number of *anisotropic* such planes is odd. Indeed, in the normalized Gauss sum of $Q$, a split plane contributes $+1$ by summing the hyperbolic form $xy/q$, and an anisotropic one contributes $-1$: write it as a nonzero multiple of the norm from $\mathbf F_{q^2}$ divided by $q$, and count $q+1$ preimages of each nonzero value. These descriptions follow by diagonalization of a nonsingular binary form. The dyadic group has order two, and its generator has $Q=\pm1/4$, so contributes $e^{\pm\pi i/4}$. By [Miranda–Morrison, III, Theorem 5.1 (Milgram)](https://web.math.ucsb.edu/~drm/manuscripts/eiqf.pdf#page=96) the product is $e^{3\pi i/4}$ since the ternary lattice is positive. Thus the dyadic sign is negative and the product at odd primes is $-1$.

**Finite changes.** Start over $E$ with $\mathbb H^3\perp\langle-\delta\rangle$; its determinant class is $\delta$. On each cross-pairing plane use $O_v\oplus\mathfrak d_v^{-1}$ and on the last line $I_v$ with negative input pairing. The plane has even unimodular trace because the two summands are exact trace duals. The discriminant plane at $q\mid m$ is the negative of the input one and hence has the same split type. If it is already split, do not change the rational form. Otherwise choose **one** defective $v\mid q$, and multiply the last coefficient by a unit $u$ nonsquare in the residue field. In integral plane coordinates the first cross-pairing plane is $d_v^{-1}\langle1,-1\rangle$ after a unimodular change (use $e\pm f/2$ in the cross-pairing coordinates). Multiply one diagonal coefficient by $u^{-1}$. That trace plane stays unimodular and the $E_v$-determinant stays fixed. If $a,b$ were the two affected coefficients, the Hasse ratio is
\[
 (au,bu^{-1})_v/(a,b)_v=(u,-ab)_v=-1;
\]
all cross terms cancel, and $v(ab)=1-2v(d_v)$ is odd. A nonsquare unit at odd residue characteristic gives the unramified quadratic extension, in which norms have even valuation. For bilinearity and the norm criterion see [Milne, *Class Field Theory* v4.03, VIII, preceding Lemma 6.5 and Lemma 6.5](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=261).

The dual quotient at this place is one $k_v$-line ($\pi_v^{-1}I_v/I_v$), unchanged as a module. On it the pairing with values in $q^{-1}\mathbf Z_q/\mathbf Z_q$ changes by multiplication by $\bar u$ in one argument. Thus its $\mathbf F_q$-determinant changes by $N_{k_v/\mathbf F_q}(\bar u)$, nonsquare since raising this norm to $(q-1)/2$ gives $\bar u^{(|k_v|-1)/2}=-1$. This toggles the plane to split even if $f_v=2$ or the degree-one place ramifies. Adjoin an isotropic line, giving index $q$ over the old lattice and removing the $q$-part. At odd primes bilinear and quadratic isotropy agree.

**Exact stabilizer and suborders.** Before gluing, $O_q$ preserves both the lattice and its dual. In the two-prime case the isotropic line has both coordinates nonzero, as both coordinate lines are nondegenerate. Its scalar stabilizer is the diagonal $\mathbf F_q$. In the field case the stabilizer of any one-dimensional $\mathbf F_q$-subspace of $\mathbf F_{q^2}$ is precisely $\mathbf F_q$. No scalar outside $O_q$ is possible, by the integral characteristic polynomial on the full lattice. Thus the glued lattice has exactly the multiplier ring in (1), and is stable under $A_q$. If this ring is larger than desired, or if $A_q\ne O_q$ at a prime with no defect, replace an unused entire cross-pairing plane over $E\otimes\mathbf Q_q$ by
\[
 A_q\oplus A_q^*,\qquad A_q^*=\{y:\operatorname{Tr}(y A_q)\subseteq\mathbf Z_q\}.
\]
This is even trace-unimodular, $A_q$-stable by multiplication, and $(1,0)$ tests membership exactly. It does not change the rational form or interfere with the glue. This is the spare-plane argument in the previous cubic-order review, and works for arbitrary local orders, not just split ones. At least one more entire plane remains unused.

**Globalization.** The reference has three real signatures $(3,4)$. Target signatures $(5,2),(7,0),(7,0)$ preserve the local determinant classes. For $\epsilon=\prod_{i<j}(a_i,a_j)$ the real sign is $(-1)^{\binom{t}{2}}$ for $t$ negative entries, hence it changes only at the active place. The odd number of finite flips balances this. The prescribed forms have common rank seven, a global determinant class $\delta$, and Hasse signs equal to the global reference almost everywhere with product unchanged. Apply [Milne, *Class Field Theory*, VIII, Theorems 6.10 and 6.12](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=264), **over $E$**. Milne uses $S=\epsilon(-1,\det)$, [Remark 6.6](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=262); all ratios here are unchanged with that convention. Theorem 6.12 is the needed existence statement with all local forms prescribed, not merely local-global uniqueness.

For the lattice step, choose a global $E$-basis of the resulting space. At almost all primes its coordinate $O$-lattice already has unimodular trace: exclude primes dividing 2, the different, the prescribed index, or denominators of the matrix or its inverse. Use this coordinate lattice there; no global simultaneous choice of local isometries is needed. At the other finitely many rational primes transport the specified lattices via the local isometries. If $M_0$ is the coordinate lattice, take a common integer $N>0$ bounding them between $NM_0$ and $N^{-1}M_0$ locally. Take the inverse image of the required finite subgroups in $N^{-1}M_0/NM_0$ by the Chinese remainder decomposition. This patches exactly, even when a local lattice mixes field factors. The same proof works for the determinant line, using a fractional ideal or an arbitrary coordinate lattice as starting point. Integrality, parity, determinant valuations and multiplier membership are all tested on completions. The resulting signed rank-21 trace lattice has absolute determinant two. Section 7 below finishes the geometric realization.

## 4. A finite ray class test and prime density for each field

If 2 is unramified, the parity computation with $e=1$ gives $N=0$ in every factor, so every dyadic $a_v\ge1$ and the determinant exponent is at least $\sum f_v=3$. Thus **no odd index is possible**. This includes all cyclic cubic fields: a ramified cyclic cubic completion at 2 would have to be totally ramified of degree three, and for a uniformizer $\pi$ the unit $\pi^3/2$ has a cube root by Hensel over residue field $\mathbf F_2$. The completion would contain $\sqrt[3]{2}$ but not the primitive cube roots of unity (of local degree two), so could not be Galois.

Suppose now 2 ramifies. Write
\[
 (2)=P^3\quad\text{or}\quad (2)=P^2 Q,\qquad
 \mathfrak b=P\ \text{or}\ Q\quad\text{respectively}.
\]
All these residue fields are $\mathbf F_2$. The unique dyadic defect ideal of norm two compatible with parity is $\mathfrak b$: for $P^2Q$ the unramified line at $Q$ has to carry the defect. Let the finite part of the modulus be $\mathfrak m=P^2$ or $P^2Q$ respectively; include **all real places**. Set
\[
 G=\mathrm{Cl}^+_{\mathfrak m}(E)/\mathrm{Cl}^+_{\mathfrak m}(E)^2.
\]
We take ideals prime to 2 modulo principal ideals with totally positive generator $\equiv1\bmod\mathfrak m$ and modulo squares.

Pick $\delta_0\gg0$ with $I_2=O_2$ locally giving an even trace line and $(\delta_0)\mathfrak d$ of dyadic part $\mathfrak b$. Explicitly at $P$ require $d_P\delta_0\bmod 2$ equal to $u^{-1}t$ for $e=3$, or $u^{-1}$ for $e=2$, with notation from §1. At a separate $Q$ impose $v_Q(d_Q\delta_0)=1$. These open conditions and positivity can be met by [weak approximation, Milne ANT, Theorem 7.20](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=116). With $I_2=O_2$, two such choices differ multiplicatively by a unit $\equiv1\bmod\mathfrak m$: at $P$ divide the difference divisible by $P^e$ by a coefficient of valuation $e-2$; at $Q$ all units are $1\bmod Q$. Conversely these congruences suffice. This normalizes the dyadic condition without assuming a generator of the global different. Define
\[
 c=[(\delta_0)\mathfrak d\mathfrak b^{-1}]\in G.
\]

**Exact test.** For each odd $q\mid[O:A]$, one may select nothing or one degree-one $\mathfrak r_q\mid q$ for which $(q)\mathfrak r_q^{-1}$ is squarefree and (1) holds. Then
\[
 \boxed{\ A\text{ occurs }\iff\text{some selection has }\prod_q[\mathfrak r_q]=c\text{ in }G.\ } \tag{2}
\]
In particular $c\ne1$.

Indeed replace any candidate $I$ by $x^{-1}I$ and $\delta$ by $x^2\delta$ with $x$ chosen by weak approximation so that $I_2=O_2$. The desired identity is
\[
 (\delta)\mathfrak d I^2=\mathfrak b\prod_q (q)\mathfrak r_q^{-1}. \tag{3}
\]
The ratio $\delta/\delta_0$ is totally positive and $1\bmod\mathfrak m$; each odd rational $q$ is likewise $1\bmod\mathfrak m$ since $\mathfrak m\mid (2)$. Thus (3) implies (2). Conversely (2) says that the product on the right after removing $\mathfrak b$, divided by $(\delta_0)\mathfrak d\mathfrak b^{-1}$, is $(\theta)I^2$ for an ideal prime to 2 and a totally positive $\theta\equiv1\bmod\mathfrak m$. Set $\delta=\theta\delta_0$. Equation (3) gives all integrality and defect conditions, and the dyadic congruence gives evenness. Apply §3. If $c=1$, the empty selection gives an impossible positive even determinant-two ternary lattice.

**Odd squarefree index, without fixing $A$.** For $n$ odd squarefree the criterion is: 2 ramifies, no prime $q\mid n$ is inert, and the selection in (2) is possible among $q\mid n$ with the condition on $B_q$ but ignoring (1). At a selected prime take the preimage of scalars on $O/B_q$. At every unselected $q\mid n$ there must just be some order of local index $q$. Such an order contains $qO_q$, hence corresponds to a two-dimensional unital subalgebra modulo $q$. The field $\mathbf F_{q^3}$ has none. For three split primes take a pair equality; for type $(1,2)$ restrict the quadratic factor to $\mathbf F_q$; for $P_1^2 P_2$ take equality of the two residues; for total ramification take $\mathbf F_q+\mathbf F_q t^2$ in $\mathbf F_q[t]/(t^3)$. This proves both directions. A totally ramified odd prime can contribute to the index but never as a defect in (3).

**Abundance for every dyadically ramified field.** At an odd unramified $p$ the occurring index-$p$ orders are in bijection with degree-one primes $\mathfrak r\mid p$ of class $c$: the order is the preimage of scalars on $(p)\mathfrak r^{-1}$. Distinct such primes give distinct orders. By [Milne CFT, V, Definition 1.3 and Theorem 1.7](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=157) and [Theorems 3.5–3.6, Corollary 3.7](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=167), $G$ is the Artin group of a finite abelian extension $H/E$. Apply the ordinary fixed-field Chebotarev asymptotic [Thorner–Zaman, §1.1, immediately following (1.1)](https://arxiv.org/pdf/1803.02823#page=1) ([published article](https://doi.org/10.2140/ant.2019.13.1039)). Only $O(\sqrt X)$ primes of degree greater than one have norm $\le X$ (at most three per rational prime $\le\sqrt X$). Hence the **number of such orders** summed over $p\le X$ is asymptotic to $\operatorname{Li}(X)/|G|$. No unproved equidistribution for non-Galois cubic fields is needed.

The **rational primes** themselves form a Chebotarev set up to finitely many exceptions: take a normal closure $N/\mathbf Q$ of $H$, $\Gamma=\operatorname{Gal}(N/\mathbf Q)$, $J=\operatorname{Gal}(N/E)$. An unramified Frobenius $\sigma$ must fix some $gJ\in\Gamma/J$ with $g^{-1}\sigma g$ mapping to $c$ in $\operatorname{Gal}(H/E)$. This is conjugacy-invariant; the fixed coset is exactly a degree-one prime of $E$ and the restriction gives its Frobenius. Thus the natural density exists. It lies between $1/(2|G|)$ and $1/|G|$: in the split case all three classes cannot equal $c$, since their product is $[(p)]=1$ and $c^3=c\ne1$; in type $(1,2)$ there is just one degree-one prime.

## 5. Numerical example at three

For the matrices of the draft,
\[
 GM=\begin{pmatrix}1&2&6\\2&1&0\\6&0&12\end{pmatrix},\quad
 \det G=18,\quad f(X)=\det(X-M)=X^3-2X^2-5X+4.
\]
The values at $0,1,2,3,4$ modulo 5 are $4,3,4,3,1$, so $f$ is irreducible. Its discriminant is $100+500+128-432+720=1016=8\cdot127$. The Galois closure has group $S_3$ since the discriminant is nonsquare; the roots are real by self-adjointness for a positive form. The only possible nontrivial index in $O$ is two, but $1016/4=254\equiv2\bmod4$ is not a field discriminant. See [Milne ANT, (8) and Proposition 2.40(b)](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=40). At three the reduction is $(X+1)(X^2+1)$, separable of type $(1,2)$. The defective prime is the unique quadratic prime, and the actual order in rank 21 is the preimage of $\mathbf F_3$ there. In particular it is **not** the order generated by $M$ on the auxiliary ternary lattice: that one is maximal.

## 6. Varying the field: every exact index greater than one

Here is a uniform construction, including non-squarefree indices. Fix $n>1$. Choose an anchor $\ell\mid n$, taking $\ell=2$ if $n$ is even, and any prime divisor otherwise. We construct a positive integral ternary lattice $D$, produce many monogenic cubic fields on it by a binary sextic sieve, and then pass to rank 21. The local type at every odd $q\mid n$ will be $(1,2)$, including at an odd anchor.

### 6.1. Ternary input for an arbitrary anchor

For $\ell=2$ take the **odd** $D=\operatorname{diag}(1,1,2)$ of determinant two. For $\ell$ odd we need a positive **even** ternary lattice of determinant $2\ell^2$. Specify its local Gram matrices as follows:

* at 2, $G=A_2\perp\langle6\rangle$ with the positive off-diagonal entry 1 as in §5;
* at $\ell$, $\langle 2/v,\ell,\ell v\rangle$ where $v\in\mathbf Z_\ell^\times$ and $-v$ is nonsquare;
* at every other finite place, $\langle1,1,2\rangle$; at infinity take positive signature.

All determinants have square class two. At 2 the rational diagonalization is $\langle2,6,6\rangle$ up to squares, with Hasse sign $(6,6)_2=(6,-1)_2=-1$. Indeed 6 is not a norm $x^2+y^2$ over $\mathbf Q_2$: removing the common power of two from $x,y$ gives valuation zero or one, so valuation one here would require two odd integral coordinates, whose squares sum to $2$, not $6$, modulo 8. At $\ell$ the sign is $(\ell,-v)_\ell=-1$; all other signs are positive (at odd places unit-unit symbols are trivial, by finite-field norms and lifting). Thus the existence theorem of §3 and lattice patching give $D$. For the convention of Milne's theorem, the determinant is the global class 2 and $(-1,2)=1$ everywhere. Evenness follows from the specified dyadic lattice. This step has no reference to a cubic field.

### 6.2. Producing the maximal cubic action with controlled congruences

Let $\mathcal S\subset\operatorname{End}_{\mathbf Z}D$ be the self-adjoint endomorphisms. This is a full lattice in its six-dimensional rational vector space; formation commutes with completion by the linear kernel description. For $T\in\mathcal S$ put $\Delta(T)=\operatorname{disc}\det(X-T)$, a homogeneous integral polynomial of degree six in the entries. We prescribe an element $A\in\mathcal S$ as follows.

1. At 2, in the given local basis prescribe $A$ modulo 32 to be
\[
 M_2=\begin{pmatrix}0&1&0\\1&0&2\\0&1&2\end{pmatrix}\quad(\ell=2),\qquad
 M_3=\begin{pmatrix}0&1&4\\1&0&-2\\1&0&2\end{pmatrix}\quad(\ell\text{ odd}).
\]
These matrices are self-adjoint in the respective models. Their discriminants are $316=4\cdot79$ and $1016=8\cdot127$. Put $e=2$ or $3$, respectively, for the exact dyadic valuation.
2. At each odd $q\mid n$ prescribe separable characteristic polynomial of type $(1,2)$ modulo $q$. At one further odd prime $r\nmid n$ prescribe irreducible cubic reduction.

For (2), on a nonsingular binary or ternary space over $\mathbf F_q$ use the scaled trace form $\operatorname{Tr}_{\mathbf F_{q^d}/\mathbf F_q}(\lambda xy)$, $d=2$ or $3$. The norm of $\lambda$ gives either determinant class, so it models the given space. Here the finite-field classification follows by diagonalization: two nonzero coefficients represent 1, by intersecting the two sets of size $(q+1)/2$ of a scaled square and one minus a scaled square; split the unit line and repeat. Multiplication by a field generator has separable irreducible characteristic polynomial and is self-adjoint. Lift using the inverse Gram matrix times a lift of the symmetric matrix of pairings. At a unimodular place for type $(1,2)$ split off a unit line first. At $\ell$ odd use the displayed line and the binary plane **before** multiplying its form by $\ell$; block-diagonal self-adjointness survives the scaling. These are open congruences on $\mathcal S$, simultaneously possible by CRT.

We also need a pencil $sA+tB$ whose binary sextic $\Delta(sA+tB)$ has no repeated projective root. This is a nonempty Zariski-open condition on pairs: over $\mathbf C$ all nonsingular ternary forms are congruent, and in the model $\operatorname{diag}(1,1,2)$ the pencil
\[
 T(a,b)=\begin{pmatrix}0&b&0\\b&0&2a\\0&a&2a\end{pmatrix}
\]
has polynomial $(X-2a)(X^2-b^2)-2a^2X$ and discriminant
\[
 4\big(b^6-2a^2b^4+68a^4b^2+12a^6\big).
\]
The cubic $z^3-2z^2+68z+12$ has three distinct nonzero complex roots: its derivative is positive on the real line, and a repeated nonreal root would also repeat its conjugate. Substituting $z=b^2/a^2$ gives six distinct roots, with none at infinity. Consequently the binary discriminant polynomial in $(A,B)$ is not identically zero. Choose $A$ in the above CRT coset such that this polynomial in $B$ is not identically zero (nonvanishing of at least one coefficient suffices). This is possible because each full lattice coset is Zariski dense.

Set $C=32r\prod_{q\mid n,\ q\text{ odd}}q$. At each odd prime dividing $\Delta(A)$ choose $B$ with separable reduction there. Such primes divide neither $C$ nor $\det D$, by (2); the preceding unimodular construction applies. Choose $B$ in this CRT coset still satisfying the nonvanishing condition. The form
\[
 F(s,t)=2^{-e}\Delta(sA+CtB)
\]
is integral: its leading coefficient is integral and all the other coefficients before division contain $C$. Its discriminant is nonzero by the invertible rational change of variables. It has **no fixed prime-square divisor**. At 2 its value at $(1,0)$ is odd. For odd primes outside $\Delta(A)$ this same value is a unit; for odd primes dividing $\Delta(A)$ use $(0,1)$ and the choice of $B$.

Apply [C. L. Stewart–S. Y. Xiao, *On the representation of $k$-free integers by binary forms*, Theorem 1.1, (1.4)–(1.6)](https://arxiv.org/pdf/1612.00487#page=2) ([published article](https://doi.org/10.4171/RMI/1213)). Their $R_{F,k}(Z)$ counts **distinct integers**, not representations. The degree is six, the discriminant is nonzero, the local hypothesis was just verified, and $k=2$ is allowed: the largest irreducible-factor degree $d'\le5$ gives $2>7d'/18$, and $(2,6)$ is explicitly included. Hence $\gg_n Z^{1/3}$ distinct squarefree values of absolute value $\le Z$ occur. This is a binary-form theorem, not a conjectural assertion on squarefree values of a one-variable quartic or sextic.

For every such value, $s$ is a unit at every prime dividing $C$: if $q\mid s,C$, the discriminant of $T=sA+CtB$ is divisible by $q^6$, still giving at least a square in $F$ even when $q=2$. Thus $T$ has the desired odd local types and irreducible cubic characteristic polynomial (use the auxiliary $r$). Its three roots are real and distinct by positive self-adjointness and separability. Moreover $\Delta(T)\equiv s^6\Delta(M_i)\bmod32$, so $v_2(\Delta(T))=e$ and $\Delta(T)/4\equiv3$ or $2\bmod4$ respectively. Since the odd part is squarefree, the only possible nontrivial index of $\mathbf Z[T]$ is two, excluded by the discriminant congruence as in §5. Therefore $O_E=\mathbf Z[T]$, $\Delta_E=2^e F(s,t)$, and $E$ is nonnormal (the discriminant cannot be square). Taking $Z=X/2^e$ proves the asserted lower bound for distinct fields. It remains to check the exact multiplier at the anchor and then impose $n$.

### 6.3. The two anchor constructions

For $\ell$ odd apply the prime criterion of §§2–3 to $D$. The defective place is the unramified quadratic factor at $\ell$; the local ring is $\mathbf Z_\ell\times(\mathbf Z_\ell+\ell O_{\rm quad})$. Away from $\ell$ the action is maximal.

For $\ell=2$ we must not use the even ternary criterion on the odd $D$. Here is the dyadic verification so that the varying-field argument does not assume constancy of unspecified integral data. The characteristic polynomial of $M_2$ is $X^3-2X^2-3X+2$. Thus $T$ has an even simple root over $\mathbf Z_2$ by Hensel (simple modulo 2), and the other factor has discriminant square class $79\sim-1$ since $\Delta(T)/4\equiv7\bmod8$. Hence $E_2=\mathbf Q_2\times K$, $K=\mathbf Q_2(i)$ with $O_K=\mathbf Z_2[i]$ (use $1+i$ Eisenstein). The integral maximal action splits $D_2$ orthogonally. The line for the even root has primitive basis $w=(x,y,1)$ with $x\equiv2$, $y\equiv0\bmod4$. Indeed the upper left two-by-two block of $T-zI$ at the even root $z$ is invertible. Modulo 4 its first two equations are those for $M_2$ at the even parameter $z/s$, giving $x=2/((z/s)^2-1)$, $y=(z/s)x$ modulo 4. Thus $w^2=2e_0$, $e_0\equiv3\bmod8$ (use $x^2\equiv4$, $y^2\equiv0\bmod16$).

The $K$-line is trace-unimodular and odd, since the rational line is even and $D$ is odd. In a basis over $O_K$ its coefficient is $u/(2i)$, $u=a+ib$ a unit, as the different is $(2i)$ by trace duality. The trace Gram matrix $\left(\begin{smallmatrix}b&a\\a&-b\end{smallmatrix}\right)$ forces $b$ odd and $a$ even. Write $D$ globally as an ideal with totally positive coefficient $\delta$ as before. Use the reference $\mathbb H^3\perp\langle-\delta\rangle$ everywhere finite except the $K$-factor. There take two usual cross-pairing planes and the three orthogonal lines
\[
 (\mathbf Z_2[2i],1/(4i)),\qquad (O_K,1/(2i)),\qquad (O_K,iu/(2i)).
\]
The first has trace norm $2xy$ in the basis $1,2i$. Both other lines have even unimodular trace since $1,iu$ are units with even imaginary part. The determinant of the three coefficients is $-u/16\sim u/(2i)$ since $2i=(1+i)^2$ and $-1=i^2$, the reference determinant class. The multiplier ring is exactly $\mathbf Z_2\times\mathbf Z_2[2i]$. If the $K$-Hasse sign were unchanged, local classification and patching on the global reference would give an even trace lattice of absolute determinant two and signature $(9,12)$, contradicting Milgram ($-3\not\equiv\pm1\bmod8$). Thus precisely one finite sign changes; globalization with the target real signatures is as in §3. This establishes index two for every member of this family, not only discriminant 316.

### 6.4. Imposing all of $n$

For odd $q\mid n$, the local algebra is a line times the unramified quadratic field by the separable type $(1,2)$ and maximality. At 2 when $2\mid n$ use the line times $\mathbf Q_2(i)$ just proved. In each product let $O_{q,2}$ be the quadratic ring of integers and prescribe
\[
 A_q=\mathbf Z_q\times\big(\mathbf Z_q+q^{v_q(n)} O_{q,2}\big).
\]
This is a suborder of local index $q^{v_q(n)}$ by extending 1 to a $\mathbf Z_q$-basis of the quadratic ring. At the anchor it is contained in the ring already realized, elsewhere in the maximal ring. Use one unused trace plane $A_q\oplus A_q^*$ as in §3, also valid at 2; the dyadic model has two entire spare planes across the two factors. Keep the maximal order elsewhere. The intersection construction now gives exactly the claimed multiplier order of index $n$. This concerns existence of a K3 with that exact order, not a claim that an arbitrary K3 with the same rational action has it, or that $n$ is the minimum for these fields when $n>2$.

## 7. Passage to Picard-one double planes and boundary

The rank-21 trace lattice of each construction has signature $(19,2)$ and absolute determinant two; Milgram gives $Q=1/4$ on the nonzero discriminant element since $19-2\equiv1\bmod8$. Negate, take the orthogonal sum with $\mathbf Z h$, $h^2=2$, and adjoin the diagonal order-two subgroup. The result is even unimodular of signature $(3,19)$; each summand is primitive since the glue projects injectively on both sides. It is the K3 lattice by [Huybrechts, *Lectures on K3 Surfaces*, Theorem 14.1.1, Corollary 14.1.3](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=284).

Take a very general oriented negative real two-plane at the active embedding before negating. Its period line lies in the five-dimensional domain, with $E$ acting by Hodge endomorphisms because it is self-adjoint and scales the active space. Every nonzero rational vector in $E^7$ has nonzero active projection, hence cuts out a proper orthogonality locus; avoid their countable union. By [Huybrechts, Theorem 7.4.1](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=134) and the integral $(1,1)$ theorem the resulting marked K3 has $\mathrm{NS}=\mathbf Z h$. It is projective, with one sign of $h$ ample by [Theorem 8.1.2 and Remark 8.1.3(i)](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=144). Its degree-two linear system is free by [Corollary 2.3.15](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=34) (no elliptic class), and gives a finite double plane by ampleness and $h^2=2$; see also [Remark 2.2.4(i)](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=26). The branch sextic is smooth by the local double-cover equation and smoothness of the source.

Evaluation on the period embeds $\operatorname{End}_{\mathrm{HS}} T_{\mathbf Q}$ into $\mathbf C$: an element in the kernel kills both period lines and has rational image of type $(1,1)$, hence zero on $T$ by the divisor theorem. The algebra is therefore a field of degree dividing 21; it contains $E$, so has degree three or 21. The adjoint involution, complex conjugation on evaluation, must be trivial on an odd-degree field. Degree 21 is impossible, since a rank-one module over that field has only a one-dimensional complex eigenspace for each embedding, while the period line and its conjugate have the same real character. This also gives the initial self-adjointness assertion. Thus $E$ is the full Hodge field, and the tested order on the signed lattice is exactly its integral multiplier order on $T$.

The spare-plane operation preserves the rational quadratic space and leaves a further plane for the orthogonal-cut argument of the draft. For the additional order test $(1,0)$ one makes the same correction in a disjoint spare plane as for glue vectors. The order conclusions above require no algebraicity assumption. Even if the nearby rank-18 correspondences are used, neither the Hodge action at rank 21 nor the abundance of fields and orders supplies a cycle there.
