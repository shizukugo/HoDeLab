# Quotient pencils: audit, a sharper inequality, and bounds for the 28 letters

All surfaces are complex and projective; all group actions on fields are faithful unless specified otherwise. Smooth models are understood when taking Hodge structures. The claims below concern finite sheet actions, not arbitrary algebraic correspondences.

**Verdict.** The large-group proof in [the order-nine analysis, §2](ix-sl-mod-ref.md) works, including the strict inequalities at 512. Its use in [the even-group reduction](../proofs/ix-sl-even.md) is valid. No new assumption on the original rational map is needed. The exclusion of the cubic-subfield row is independent of the conductor computation. The oddness restriction on the exponent can in fact be dropped from the *geometric* large-group theorem.

**Additional results.** The ruled model of the extracted pencil gives a stronger bound than the cone step alone. For the remaining 28-letter possibility, suppose the K3 has Picard number one, primitive square two, totally real cubic Hodge field, and a nonscalar orbital. Write $W$ for the smooth minimal Galois closure, $U$ for a Sylow two, $X$ for the smooth minimal model of $W/U$, and $p=p_g(W/N_G(U))$. Let $M$ be the total cuspidal multiplicity in $H^{2,0}(W)$ **minus** the total cuspidal multiplicity in $H^{1,0}(W)$. Then, using the auxiliary rows of [the pair argument, §§1–3](../proofs/ix-seven-quotient.md), I obtain the following necessary bounds:

| $p$ | $K_X^2$ | $M$ at most | $K_W^2$ at most |
|---:|---:|---:|---:|
| 2 | 6 | 15 | 1060 |
| 3 | 16 | 17 | 1268 |

The bounds use the whole Galois closure, not just the order-seven surface. A key distinction from a pullback of a pencil by a degree-28 **base** map is that here the group may act on the **fibres**. In particular a rational quotient pencil with connected lifted general fibre has normalized genus $(2g-2)/504\ge 2/3$. The proof treats a possible disconnected lift separately. I do **not** rule out all the cases within the bounds.

## 1. Audit of the large-group argument

Use $q=2^e$, $G=\mathrm{SL}_2(q)$, $n=q(q^2-1)$, $U$ the translations. The simplicity proof via the doubly transitive action, normal closure of $U$, and perfectness works for $q\ge4$. A nonidentity unipotent has order two and centralizer $U$ up to conjugacy; odd element orders divide $q\pm1$. The character table and the visibility calculation used here can be found in [the even-group reduction, §§1–3](../proofs/ix-sl-even.md).

### Curves and minimality

If $q\ge16$, a faithful smooth $G$-curve $C$ cannot have $C/U$ rational. In genus zero the rank of an elementary abelian two-subgroup of $\mathrm{PGL}_2(\mathbf C)$ is at most two (centralize a nonidentity involution); a finite elliptic automorphism group is solvable. In higher genus write $a$ for the number of branch values of order two and $\delta=(2g(C)-2)/n$. In the action on $G/U$ an involution fixes $q-1$ points by the centralizer count, and every nonidentity odd element acts freely. Hence
\[
 2g(C/U)-2=(q^2-1)\delta-(q-1)a/2.
\]
If $C/U$ is rational then $C/G$ is rational. For three branch values $a\le1$ and $\delta\ge1/42$; for $q=16$ the order list $2,3,5,15,17$ gives $\delta\ge1/10$. For four values $\delta\ge1/6$ and $a\le3$; for $r\ge5$ values $\delta\ge r/2-2$. In each case $(q+1)\delta>a/2$. This also verifies, with room to spare, the original coarser bound for $q\ge512$.

In particular if $H^{1,0}(W)^U=0$, no nontrivial $G$-curve can be dominated equivariantly by $W$: pull back differentials and use simplicity. With nontrivial $G$-action on canonical sections, the canonical image cannot be a point or a curve. In the curve case use the normalization and note that a projective transformation fixing pointwise an irreducible spanning set is scalar, and $G$ has no nontrivial character. Thus $W$ is of general type. The action is regular on its smooth minimal model by uniqueness of that model. For pure cuspidals in the two spaces of forms and $p_g>0$, these hypotheses hold: restriction of a cuspidal to $U$ is regular minus trivial.

### Numerical and fixed-set inputs

Write $k=K_W^2$, $v=k/n$, $R$ for full divisorial ramification of $W\to W/G$, and $A=K_WR$. In the pure cuspidal case put $M$ as above. Then
\[
 \chi=1+(q-1)M,\qquad n/1764\le k\le9\chi.
\]
The precise lower-bound input is Xiao's bound on the automorphism group of a smooth surface of general type, explicitly restated in [Hacon–McKernan–Xu, p. 1078](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n3-p06-p.pdf#page=2); on the minimal model the volume is $k$. The upper bound uses complex Miyaoka–Yau and Noether, not a positive-characteristic inequality; see e.g. [Gu–Sun–Zhou, introduction (1)–(2)](https://arxiv.org/pdf/1903.04158#page=1).

If $u$ is an involution, let $R_u$ be its fixed curves, $N$ its isolated fixed point count and $\ell$ the alternating structure-sheaf trace. Then
\[
 K_WR_u=N-4\ell.
\]
Indeed blow up the $N$ isolated points to get a double cover of a smooth quotient $Z$, branched in $2L$. The trace is $\chi(\mathcal O_Z)-\chi(\mathcal O_Z(-L))=-L(K_Z+L)/2$. Upstairs the ramification is the pullback of $L$, and its canonical degree is $K_WR_u-N$. This verifies the sign and the isolated-point correction. For pure cuspidals $\ell=1-M$ since the nonidentity translation trace is $-1$. The $q^2-1$ involutions have no common divisorial components in pairs (generic inertia is cyclic); nefness gives $A\ge4(q^2-1)(M-1)$.

For $q\ge512$, the lower and upper volume bounds give $M\ge q(q+1)/(9\cdot1764)-1/(q-1)>16$. Thus
\[
 A/k\ge\frac{4(q+1)(M-1)}{9(M+1/(q-1))}\ge\frac{4\cdot513\cdot16}{9(17+1/511)}>214.
\]
Also $3/\sqrt v\le126$, so $213$ is permissible in the original proof. The strict upper bound for the lifted excess there is $7482/45369<1/6$. The Stein base argument is sound: the relative algebraic closure of the pencil field in $\mathbf C(W)$ is $G$-stable, and its invariants equal the pencil field by connectedness on the quotient. A nontrivial Stein extension would give a nontrivial $G$-curve.

### Three branch values, including repeated orders

For $0<\delta<1/6$ there are exactly three branch values on the rational quotient curve. When $e$ is odd the orders are distinct as asserted in the draft. The monodromy argument on the three-section complement is valid: a connected regular cover on a fibre has surjective monodromy and the commuting base factor lands in the trivial center. In the unmarked case, after finite base change splitting the branch points and using them as coordinates, the same product argument applies. Finite étale comparison is the Riemann existence theorem (SGA 1, XII, Théorème 5.1); one may also descend the graph of the resulting isomorphism by connected components of the fibre product.

More generally, for constant marked-sphere moduli and at least three branch values, after such a Galois base change $W$ is birational to $(C\times B')/L$, where the descent group $L$ acts diagonally and its image on $C$ centralizes $G$. Indeed the coordinate changes permuting the fixed branch set are constant, and lifts between the same connected covers form a finite set, so are constant over the connected base. The quotient $C/L$ is a faithful $G$-curve (the kernel is contained in $G\cap\operatorname{im}(L)=1$) dominated equivariantly by $W$. This contradicts the curve argument above **without** distinguishing the orders. It proves the same pure-cuspidal exclusion for all $q=2^e\ge512$, even or odd $e$.

### Passage from the transitive-action result

For the outstanding cubic-subfield row $q=s^3$, $s=2^{3b}$, $b$ odd, $H=\mathrm{SL}_2(s)$ has two orbits on the rational $q$-line, the complement of the subline regular: a projectivity fixing an element of degree three is scalar. Hence $\dim\mathrm{St}^H=1$ and all principal series have $H$-fixed vectors by the free orbit and induction from the affine group. The trivial character is visible too. On the K3 model of $W/H$ the only top form comes from the multiplicity-one cuspidal, and there are no one-forms. Thus *both* spaces upstairs are sums of cuspidals. The smallest $q$ is 512. This is the needed implication; knowing only that the active packet is cuspidal would not suffice. It does not use the precise order of the integral orbital image. For the reductions before this row I use the hypotheses and conclusions of [the even-group analysis](../proofs/ix-sl-even.md) and [the auxiliary audit](ix-seven-aux-ref.md), not an assertion that every algebraic correspondence gives a finite sheet action.

## 2. A stronger quotient-pencil estimate

Let $W$ be any smooth minimal surface of general type with finite faithful group $G$ of order $n$ acting regularly. Let a smooth resolution $Y$ of $Y_0=W/G$ have irregularity zero. Keep $A,k,v$ as above. Put
\[
 \tau=(A-k)/k,\qquad u=\tau\sqrt v=(A-k)/\sqrt{nk}.
\]
**If $u>3$**, there is a rational pencil on $Y$, with connected rational general fibre $F$, such that on its lift to $W$ the moving divisor $L$ satisfies
\[
 d=K_WL/n\le d_0=\frac{2k}{A-k+\sqrt{(A-k)^2-8nk}},\qquad L^2\le n^2d^2/k. \tag{1}
\]
If the lift has connected general fibre of geometric genus $g$, then
\[
 0<\frac{2g-2}{n}\le d+d^2/v\le d_0+d_0^2/v. \tag{2}
\]
In particular the test involves the *smaller* quadratic root. The following proof also audits the unsharpened extraction.

Let $D$ be the pullback to $Y$ of $K_{Y_0}+B$ with branch coefficients $1-1/e$. Weil divisors on the quotient are $\mathbf Q$-Cartier by the local norm argument. The two relevant pullbacks to $W$ are $K_W$ and $R$, respectively, for $K_{Y_0}+B$ and $B$. Therefore $D$ is nef and big, $D^2=v$ and $-K_YD=(A-k)/n=\tau v$; exceptional discrepancies pair to zero. For $t=3/\sqrt v$ we have $(K_Y+tD)D<0$. The smooth cone theorem ([Andreatta–Mella, Thm. 1.1.2](https://arxiv.org/pdf/math/0205224#page=6)) supplies a rational $J$ with $0<-K_YJ\le3$ and $(K_Y+tD)J<0$: the nef big class $D$ is in the closed curve cone and the functional is nonnegative on its $K$-nonnegative part. Index excludes $J^2>0$ since $DJ<\sqrt v$. For $J^2<0$, adjunction gives a smooth $(-1)$-curve. Contract it, writing $D=\pi^*D'-aJ$, $0\le ta<1$. Then $D'$ is nef by total transform, $(D')^2\ge v$, and
\[
 (K_Y+tD)D=(K_{Y'}+tD')D'+a-ta^2.
\]
This preserves negativity. Picard rank decreases and one reaches $J^2=0$, $KJ=-2$. The smooth rational $J$ has trivial normal bundle and $H^1(\mathcal O)=0$ on the surface, so its linear system is a free pencil (restrict $\mathcal O(J)$ to $J$). Its smooth irreducible reduced member implies connected general fibre. Pull this back through the contractions. Then $d=DF<2\sqrt v/3$.

**Ruled-model improvement.** Contract all vertical $(-1)$-curves of this pencil on $Y$. The result $V\to\mathbf P^1$ is smooth with rational fibres. Indeed in a reducible fibre every component has negative square by connectedness, and some component has negative canonical degree, hence is a $(-1)$-curve; an irreducible multiple fibre is impossible by square zero, canonical degree $-2$ and parity. The final surface has $b_2=2$, $K_V^2=8$ (e.g. the smooth fibration has Euler number four and $p_g=q=0$). In the basis of $K_V$ and a fibre, for the pushed class $D_V$ one has $-K_V D_V=D_V^2/d+2d$. For each contraction let $a_i$ be the then-current nef degree on the exceptional curve. Because that curve is a component of a fibre, $0\le a_i\le d$. Consequently
\[
 \tau v=-K_YD=\frac{v}{d}+2d+\sum_i(a_i^2/d-a_i)\le \frac v d+2d. \tag{3}
\]
The function $1/d+2d/v$ decreases up to $\sqrt{v/2}$ and the cone step already gave $d<2\sqrt v/3<\sqrt{v/2}$. Hence (1) follows.

On a common resolution of $W\dashrightarrow Y$, the two pulls of $K_W,D$ coincide and the projection formula gives $K_WL=nd$. Resolving the pencil by point blowups, with moving multiplicities $m_i$ in the total-transform convention, gives $L^2=\sum m_i^2$ and, for a connected general fibre, $2g-2=K_WL+\sum m_i$. Nefness, bigness and index give $0<K_WL$, $\sum m_i\le L^2\le n^2d^2/k$. This proves (2); the base-point term cannot simply be omitted.

A useful check on monotonicity: write $z=d_0/\sqrt v=2/(u+\sqrt{u^2-8})$. Then $d_0=(1+2z^2)/\tau$, and the right side of (2) is $d_0+z^2$. Thus one can use a lower bound for $A$ and an upper bound for $k$ simultaneously, with $u>3$ tested at those endpoints.

### Smaller even groups: one further consequence

For pure cuspidals as in §1 the following thresholds on $M$ already imply impossibility; no lower bound on $k$ is needed for these rows. The last column gives rational witnesses (finite decimals, not estimates).

| $q$ | impossible if $M\ge$ | $b$ |
|---:|---:|---:|
|16|84|0.1576|
|32|14|0.091|
|64|10|0.049|
|128|9|0.026|
|256|9|0.013|

Indeed at the listed $M$ put $k_0=9(1+(q-1)M)$ and $A_0=4(q^2-1)(M-1)$. In each row $(A_0-k_0)^2>9nk_0$, $(A_0-k_0)b>k_0+2nb^2$, $b+nb^2/k_0<1/6$. Thus $d_0<b$ at the endpoints. Both $u$ and $\tau$ there increase with $M$ by substitution. Use (2) and the curve and three-value exclusions of §1. The same numerical test works for other canonical characters whenever $H^{1,0}(W)^U=0$, the canonical representation is nontrivial, $q\ge16$, and the bounds substituted for $A,k$ satisfy $u>3$, $d_0+d_0^2/v<1/6$ at those bounds. For example one may use $A_0=-4(q^2-1)\ell$ and $k_0=9\chi$ when $\ell<0$.

## 3. The last 28 letters: small genus and constant moduli

Now $G=\mathrm{SL}_2(8)$, $n=504$, $H=N_G(C_9)$ the nonsplit pair stabilizer. For §§3–5 assume $W$ is a smooth minimal surface of general type with this action and $S$ a Picard-one K3 model of $W/H$ of primitive square two with totally real Hodge field. Here $q(W/G)=0$ by pullback. Consider a rational pencil of rational curves on a smooth quotient resolution. For a connected lifted general fibre $C$ the $G$-action is faithful: the general fibre meets the free locus. Let $h=g(C/H)$ and use $a,b,c,e$ for the counts of orders $2,3,7,9$ on the sphere. Then
\[
 \delta=\frac{2g(C)-2}{504}=-2+a/2+2b/3+6c/7+8e/9,\qquad
 h=-27+6a+9b+12(c+e). \tag{4}
\]
The latter uses the cycle indices $12,18,24,24$ in the pair action. In particular $h$ is divisible by three and positive since the K3 cannot be ruled.

### A genus-three obstruction that does not use deck descent

A genus-three pencil on this K3 cannot carry a flat self-adjoint action of a totally real cubic on the rational first cohomology of its smooth curves. Here the action is required on the original smooth base open, not merely after a finite base change.

Indeed write a general member as $mH_S$, $H_S^2=2$, and let $b_i$ be all positive base multiplicities, including infinitely near. Resolving gives
\[
 \sum b_i=4,\qquad \sum b_i^2=2m^2.
\]
The partitions of four have square sums $16,10,8,6,4$, so only $m=2$, $(b_i)=(2,2)$ is possible. On the resolution the fibre class is twice $D=H_S-E_1-E_2$ in pullback and total exceptional notation. This is an effective class: choose a member of $|H_S|$ through the two successive simple conditions ($h^0(H_S)=3$; subtract the first exceptional before imposing the second). Alternatively $D^2=0$, $KD=2$ and Riemann–Roch give $\chi(D)=1$, $h^0(K-D)=0$. Connected fibres imply the complete fibre system is the given pencil. Thus there is a fibre all of whose multiplicities are even.

Its local monodromy $T$ has $\operatorname{tr}(T\mid H^1)=2$. Here are details of the trace step. Take an embedded resolution of the fibre; all multiplicities remain even. Away from small discs about crossings a nearby smooth fibre consists of finite normal-circle sheet covers of the punctured components, with monodromy cyclically shifting the sheets by one, hence zero Lefschetz number. At the crossings the remaining pieces are annuli from $x^i y^j=t$; the annuli are permuted and any returning one preserves the core orientation, hence also contributes zero. Boundary circles give zero by the same argument. This is the normal-crossing proof of the first-iterate A'Campo formula (compare [Denef–Loeser, §1](https://arxiv.org/html/math/0001105v1#S1)); the cut can be made using normal disc bundles with the crossing bidiscs removed, and additivity follows from Mayer–Vietoris. Applying the same decomposition to iterates, or the monodromy theorem, gives root-of-unity eigenvalues: on the pieces and their common circles some power acts trivially on cohomology. Since $H^0,H^2$ have trace one, the claim follows.

The $H^1$ has dimension two over the cubic $F$. The three embedding planes are mutually orthogonal for the cup pairing by self-adjointness, hence each symplectic. The $F$-trace is $s=\lambda+\lambda^{-1}$ at one embedding for a root of unity $\lambda$. If $s$ is rational, the rational trace is a multiple of three. Otherwise $F=\mathbf Q(s)$ at this embedding and $\mathbf Q(\lambda)$ has degree six; the rational trace is the sum of all primitive roots of that order, $0$ or $\pm1$. Neither gives two.

For (4) this flat field action is automatic. The sheet module is $1+P_1+P_2+P_3$ with the three multiplicity-one conjugate principal series and field $\mathbf Q(\zeta_7)^+$. Hence the rational orbital algebra is $\mathbf Q\times F$. On $H^1(C)^H=H^1(C/H)$ the first factor is absent because $C/G$ has genus zero. The field acts self-adjointly (the orbital involution on this cubic is trivial), and the action is flat because the global $G$-action commutes with family monodromy. All identifications can be made over a common smooth open; the family on $S$ has this same geometric generic curve. Therefore **$h\ge6$**.

### Constant branch moduli

Constant branch moduli are impossible here even with twists. By the product and descent argument in §1, $S$ would be birational to $(D\times B')/L$, $D=C/H$, with a finite group acting diagonally. For clarity the following argument applies to any such product quotient. Pullback identifies the transcendental part with invariants, by finite transfer on a free open and localization (discarded degree-two kernels are algebraic); the two extreme Künneth terms are algebraic. The invariant top line is in $H^{1,0}(D)\otimes H^{1,0}(B')$. Exactly one dual pair $V,V^*$ of irreducible complex $L$-types contributes, once each. Any class sum on the first curve commutes with diagonal $L$, so acts on the invariant transcendental part by a rational Hodge endomorphism. Its scalar on the top line is real. This forces the character of $V$ to be real-valued, thus $V\simeq V^*$. In the full first cohomologies its multiplicities are two on each side. Every character conjugate has these same multiplicities by rationality, and is also real-valued, so contributes to the top line too unless it is the same type. Thus the character is rational-valued. Its rational central idempotent on the first factor contains the period, hence all of the simple $T(S)$, but the invariant tensor there has dimension just four. This contradicts rank 21. In particular all three-point signatures are excluded.

## 4. Four moving branch values with one distinguished

We need a finite Hurwitz calculation. The base of the pencil is rational; the four branch values move on the rational quotient fibre. In each use below one point is distinguished over the base field, either by its unique order or by an exceptional orbit. Use this point as infinity. The other three are unordered finite points modulo affine transformations. The calculation must be **inner**, not modulo outer automorphisms: the deck group upstairs is the single global group $G$, and changing a chosen point in a regular fibre conjugates the monodromies by an inner automorphism only.

Use generating tuples $(x,y,z,w)$ of product one in $G$ with prescribed nonidentity classes, modulo simultaneous conjugation, with $w$ the distinguished class. Allow the first three classes in any order. Let $Q_i$ act on adjacent finite entries by $(x,y)\mapsto(xyx^{-1},x)$. The three branch permutations on the coarse parameter line have cycle counts those of
\[
 Q_1Q_2,\qquad Q_1Q_2Q_1,\qquad Q_1.
\]
Here the first two have orders dividing three and two, respectively. One way to see this is to center the three points and write their polynomial as $Z^3+uZ+v$. Divide $(u,v)$ by scalings of weights two and three. The coarse line has an order-three point for $u=0$, order-two point for $v=0$, and collision cusp $4u^3+27v^2=0$. The rotations of a triangle and of a collinear triple are the two indicated braids up to conjugacy or inversion; a simple collision is a half-twist. The full twist acts by simultaneous conjugation since the last entry is the inverse product. This is also the usual reduced four-point braid calculation (compare [Fried, §2.2.2, Prop. 2.12](https://arxiv.org/html/2509.08904v2#S2.SS2.SSS2)); with one marked point we retain it at infinity, not quotienting by any permutation moving it. Off these three values there is a finite covering with fibre the tuples, by continuation of ordinary branch loops. A family gives a lift to it: choose affine coordinates locally and continue its monodromy tuples, which are unchanged up to the braid transports and inner equivalence. A nonconstant coarse parameter is rational on the pencil line, and its lift extends across the omitted points to the compactification by the local finite branched-cover model. Thus a component of positive genus is impossible by Riemann–Hurwitz.

Here is a reproducible finite certificate. In $\mathbf F_8=\mathbf F_2[t]/(t^3+t+1)$ encode coefficients in bits, $t=2$. Traces $0,1,3/5/7,2/4/6$ of nonidentity matrices give orders $2,3,7,9$ respectively, as seen from the eigenvalues or by multiplying matrices. Trace fixes the conjugacy class: for nonzero trace use the rational canonical form and rescale the conjugator to determinant one; the lone nonidentity unipotent class is similar. All rows have **one** orbit. $N$ is its size, $f_3,f_2$ the numbers fixed by the first two permutations, $c_\infty$ the number of cycles of $Q_1$. The last column is
\[
 1+\tfrac12\big(N-(N+2f_3)/3-(N+f_2)/2-c_\infty\big).
\]

| finite traces ; last trace | $N$ | $f_3$ | $f_2$ | $c_\infty$ | genus |
|---|---:|---:|---:|---:|---:|
|111 ; 0|48|0|0|6|2|
|001 ; 3|189|0|1|23|5|
|001 ; 2|135|0|1|18|3|
|011 ; 3|168|0|0|18|6|
|011 ; 2|120|0|0|16|3|
|003 ; 3|210|0|0|29|4|
|005 or 007 ; 3|231|0|1|28|6|
|003, 005 or 007 ; 2|189|0|1|25|4|
|002 ; 2|162|0|0|25|2|
|004 or 006 ; 2|135|0|1|18|3|

The following pseudocode suffices to verify the entries. All products are ordinary two-by-two products over the eight-element field. `components` takes orbits by repeatedly adjoining images until stable. The key can be the tuple itself minimized lexicographically over all conjugators; no trace-coordinate separation theorem is needed.

```
G = all (a,b,c,d) in {0,...,7}^4 with a*d+b*c = 1 in F8
C[j] = [x in G with x != identity and tr(x) = j]
key(T) = min((g*x*g^-1 for x in T) as a tuple for g in G)
for each row (i,j,l ; h):
    R = empty dictionary
    for (r,s,t) in distinct permutations of (i,j,l):
        x = first(C[r]); Z = [g in G with g*x = x*g]
        for y in C[s], z in C[t]:
            if (y,z) != min((g*y*g^-1,g*z*g^-1) for g in Z): continue
            w = (x*y*z)^-1
            if w == identity or tr(w) != h: continue
            S = orbit of identity under right multiplication by x,y,z
            if size(S) != 504: continue
            T = (x,y,z,w); R[key(T)] = T
    P_i(k) = key(Q_i(R[k])) for i = 1,2
    for O in components(keys(R), [P_1,P_2]):
        report size(O), fixed counts on O of P_1 P_2 and P_1 P_2 P_1,
               number of components(O,[P_1])
```

Simultaneous field squaring cycles each order-seven and each order-nine trace triple. It just relabels the calculation, not the orbit equivalence. Hence these rows account for all trace choices in the applications that follow.

## 5. The ramification ceiling at 28 letters

With $A=K_WR$, define
\[
 f(k)=\begin{cases}69\sqrt k,& k\le1024,\\ 3k/2+672,&k\ge1024.\end{cases}
\]
Then
\[
 \boxed{A\le k+f(k).} \tag{5}
\]
First, any connected lifted general fibre as in §3 must have $\delta\ge2/3$. Indeed for $\delta<2/3$, $h\ge6$ and at least four branch values, the only possibilities from (4) are $2333,2237,2239$ (strings list the orders); five values would have to be all twos, giving $h=3$. The first three rows of §4 exclude these moving configurations, and §3 excludes constant ones.

Suppose (5) fails. Then $u>3$ since $69>3\sqrt{504}$ and $f(k)\ge69\sqrt k$ for $k\ge1024$. Apply (1). For $b=\min(2/3,\sqrt k/48)$ one has $k/b+2nb=f(k)$, so $(A-k)b>k+2nb^2$ and $d\le d_0<b$. Thus $L^2<504^2/48^2=441/4$.

The lift is connected. Otherwise its Stein base has a faithful $G$-action by simplicity and the invariant-field argument of §1, and maps to the pencil line with degree 504. It cannot be rational or elliptic. A rational map from smooth $W$ to such a curve is a morphism, since the exceptional rational curves of a resolution are contracted. Thus $L$ is a sum of 504 fibres and $d=2l-2\ge2$ where $l$ is the connected fibre genus, by adjunction and positivity for a moving curve on minimal general type. This is impossible.

There must be base points since otherwise $\delta=d<2/3$. Point stabilizers embed into $\mathrm{GL}_2(\mathbf C)$ by finite linearization; they have order at most 18. Indeed the proper-subgroup list from [the even-group argument, §2](../proofs/ix-sl-even.md) leaves the two torus normalizers and subgroups of the affine group (the subfield group of order six is harmless). Inside the affine group a nontrivial order-seven multiplier preserves no proper nonzero translation subspace; the full affine group is excluded by its rank-three elementary two-group. Thus every proper base-point orbit has size at least 28. A general multiplicity of at least two costs at least 112 in $L^2$, impossible. At a simple centre the tangent line of a general member is invariant under the stabilizer, so by complete reducibility the stabilizer is abelian. The centralizer list bounds its order by nine. Hence the orbit has size at least 56. A second orbit, even infinitely near, would again cost at least 112. The sole orbit has size 56 or 72, with cyclic stabilizer of order $j=9$ or $7$; the abelian alternatives of order at most four are too small. Each exceptional curve is a section and the stabilizer acts trivially on it since the pencil is fixed on the base. Consequently there is a distinguished rational branch point of order $j$ in the generic quotient fibre, and
\[
 \delta=d+1/j<2/3+1/7=17/21.
\]
Five or more values with such a point give $\delta\ge6/7$. The four-value possibilities with $h\ge6$ are $2237,2239,2337,2339,2277,2279,2299$. These are precisely covered by §4. In the equal-order pairs $2277$ and $2299$ the exceptional orbit is what permits distinguishing one of the two large orders; in $2279$ use the unique nine. Constant moduli are already impossible. This proves (5), including the cases where the pencil fails to be free upstairs.

## 6. A second inequality from a Sylow quotient

Now assume also the nonscalar hypothesis. Write $w=K_X^2$. The auxiliary input used below is exactly $(p,w)=(2,6),(3,16)$ and that $C_7=N_G(U)/U$ acts trivially on $\mathrm{NS}(X)_{\mathbf Q}$. The latter follows because the entire noninvariant $H^2(X)$ has rank 42 and the noninvariant transcendental part already has rank at least 42. See [the pair argument, §3](../proofs/ix-seven-quotient.md) and [the independent auxiliary check, I.3–5](ix-seven-aux-ref.md). In particular $W$ is of general type by domination of $X$ and $k\ge8w$ by pullback of pluricanonical volume.

The holomorphic two-forms on $W$ have one active principal, $p$ Steinbergs and the cuspidals; one-forms are pure cuspidal by $q(X)=0$. Thus
\[
 \chi=10+8p+7M,\qquad \ell=2-M,\qquad D=K_WR_u=4(M-2)+N,
 \quad 63D\le A. \tag{6}
\]
Here $N$ again denotes the isolated fixed-point count of one involution, and let $J=R_u^2$ (the same for all involutions). Let $c$ count the points of $W$ with stabilizer of order four **in $U$**. Let $X'$ be the minimal resolution of the finite quotient $W/U$, and $b$ the number of blowups from $X$ to $X'$, so $K_{X'}^2=w-b$.

The nontrivial stabilizers in $U$ are reflections, isolated scalar involutions, or four-groups acting by independent signs. At a four-group point two fixed curves cross transversely and the third involution is scalar. The quotient is smooth there; the only singular quotients are ordinary double points for scalar stabilizers of order two, with crepant resolution. In particular $R_U=\sum_{1\ne u\in U}R_u$ is simple normal crossing, $R_U^2=7J+2c$, and the canonical formula gives
\[
 8(w-b)=k-14D+7J+2c. \tag{7}
\]
The group $U$ acts on the isolated fixed points of any one $u\in U$, with orbit sizes two or four. Thus $N$ is even, and $N=2$ forces $c=14$ by counting the seven scalar labels at four-group points.

The logarithmic Bogomolov–Miyaoka–Yau inequality for a smooth projective complex surface and reduced simple normal crossing boundary with $K+R_U$ $\mathbf Q$-effective gives $(K_W+R_U)^2\le3e(W\setminus R_U)$. For precisely this version see [Sabatino, Thm. 1.1(i) at $\alpha=0$ and Remark 1.1, referring to Sakai (7.6)](https://arxiv.org/pdf/1901.02541v1#page=2). Here $K_W$ is big; no nefness of $K_W+R_U$ is assumed. By adjunction and additivity $e(W\setminus R_U)=12\chi-k+7(D+J)+c$. Therefore $4k\le36\chi+7D+14J+c$. Eliminate $J$ by (7) to get
\[
 6k\le36\chi+35D+16(w-b)-3c
     =C_p+98D-63N-16b-3c,\quad
 (C_2,C_3)=(1536,1984). \tag{8}
\]
The constants use $C_p=36(24+8p)+16w$. This binds $k$ even when (5) by itself would not force a small value.

### The price of a negative branch square

For $1\ne u\in U$ write $B_u$ for the image of $R_u$ on $X'$. The images avoid the quotient nodes, and pull back to $2R_u$ on $W$. Thus $B_u^2=J/2$, and the seven $B_u$ are cyclically permuted with no common components in pairs. If $J<0$ the action on their classes is nontrivial, as equal negative classes cannot have nonnegative mutual intersection. The resolution and the minimalization are equivariant under $C_7$. More explicitly one contracts orbits of disjoint exceptional $(-1)$-curves of the morphism to the unique minimal model; disjointness follows from negative definiteness. In reverse, the total exceptional classes are permuted in orbits of size one or seven. As $\mathrm{NS}(X)_{\mathbf Q}$ is fixed, **$J<0$ forces $b\ge7$**.

We record the extra constraint when $N=0$, $7\le b<14$, $J<0$. Then $c=0$, $X'=W/U$ is smooth and the branch divisors are pairwise disjoint. Intersect the canonical formula with $R_u$ to obtain
\[
 K_{X'}B_u=(D-J)/4.
\]
In particular $4\mid J$ since $4\mid D$. Put $a=-J/2>0$. There is just one seven-cycle of total exceptional classes. Write
\[
 B_u=\pi^*\bar B_u-\sum_{i=0}^6 m_i E_i-\sum_{j=1}^{b-7}t_j F_j
\]
with $E_i$ cyclic and $F_j$ fixed. This is a numerical expression using total transforms, $\pi:X'\to X$. The $\bar B_u$ are numerically the same on $X$ and the vectors $m$ are cyclic shifts. Subtracting the off-diagonal intersections from the diagonal, or summing the seven inner products with one row, gives with $s=\sum_i m_i$
\[
 7\sum_i m_i^2-s^2=6a,\qquad
 \bar B_u^2=(s^2-a)/7+\sum t_j^2. \tag{9}
\]
In particular $s^2\equiv a\bmod7$. For $a=24,26$ this is impossible.

For $a=28$ all $m_i$ are nonnegative and all $t_j\ge1$. To justify the signs, no invariant irreducible exceptional curve is a component of any $B_u$ by disjointness and permutation. The seven exchanged exceptional curves are terminal: a further centre on one of them would produce a second free orbit, as a point infinitely near projects equivariantly to its centre. If such a $(-1)$-curve occurred in a branch, its degree on that branch would be $-1$ and on the other six zero, forcing $a=1$ by (9). Hence there are no exceptional components in the branch. Every terminal exceptional curve must meet some branch: otherwise its inverse image under $W\to X'$ splits into eight $(-1)$-curves by étaleness over the simply connected curve, contradicting minimality. A fixed total exceptional class contains a terminal exceptional component and has the same intersection with every branch. This proves the signs even for infinitely near blowups.

Now $7\mid s$ and $s\ge14$: zero fails (9), while $s=7$ would require a partition of seven of square sum 31 (largest part $\ge6$ gives $\ge37$, largest $\le5$ gives $\le29$). Consequently
\[
 \bar B_u^2\ge24+(b-7),\quad
 0\le K_X\bar B_u=(D-J)/4-s-\sum t_j\le (D+56)/4-14-(b-7). \tag{10}
\]
Use $w\bar B_u^2\le(K_X\bar B_u)^2$ by index.

## 7. Numerical elimination and scope

For $k<1024$, (5) gives $63D<3232$, so $D\le50$ by parity. For $k\ge1024$, (5) and (8) imply
\[
 k\ge(126D-1344)/5,\qquad
 266D+315N+80b+15c\le 5C_p+8064=\begin{cases}15744,&p=2,\\17984,&p=3.\end{cases} \tag{11}
\]
Initially $D\le58,66$ respectively. When $k\ge1024$, (7) forces $J<0$ for these ranges except possibly $p=3$, $D\ge64$; there (11) already gives $k\ge1344$ and again $J<0$. Thus $b\ge7$ and $D\le56,64$ respectively.

For $D=54,62$ respectively, $N\equiv2\bmod4$. Inequality (11) forces $N=2$, whence $c=14$. For $p=2$ the left hand side is then at least $15764$, impossible. For $p=3$ it gives $b=7,8$; (8), (11) give $1294\le k\le1296$ when $b=7$ and $k=1294$ when $b=8$. Equation (7) requires $k\equiv968-8b\bmod7$, impossible in both ranges.

For $D=56,64$ respectively, (11) forces $N=0$. We also check $D=52,60$ respectively for $k>1060,1268$ respectively. In this latter check $N$ is a multiple of four, and $N\ge4$ already violates (8) since $b\ge7$. Here are all remaining triples with $N=c=0$ in these checks, before (9)–(10). The last entry is $a=-J/2$.

| $p$ | $D$ | triples $(k,b,a)$ |
|---:|---:|---|
| 2 | 56 | $(1144,10,28)$ |
| 3 | 64 | $(1344,9,28),(1352,8,28)$ |
| 2 | 52, $k>1060$ | $(1064,13,28),(1068,9,26),(1072,12,28),(1076,8,26),(1084,7,26)$ |
| 3 | 60, $k>1268$ | $(1272,11,28),(1276,7,26),(1280,10,28)$ |

The table is obtained by iterating $b\ge7$ while $6k_{\min}+16b\le C_p+98D$, taking integers $k_{\min}\le k\le(C_p+98D-16b)/6$ with $8(w-b)+14D-k\equiv0\bmod28$ and setting $a=(k-8(w-b)-14D)/14$. Here $k_{\min}$ is the ceiling in (11) increased to 1061 or 1269 for the indicated strict cutoffs. Every retained row has $b<14$. Equation (9) eliminates $a=26$, and (10) contradicts index for each $a=28$ (in the first row already $6\cdot27>11^2$; in the second $16\cdot25>15^2$).

Thus $D\le52,60$ and (6) gives $M\le15,17$. For $D\le50,58$ respectively and $k\ge1024$, (8) with $b\ge7$ gives $k\le1054,1260$ respectively. The remaining checks just made give the announced upper bounds of 1060 and 1268. These are exclusions, not sharpness or existence claims. For instance the discrepancy between the two rows is not a prediction of an actual family of K3 returns. No Hodge conjecture, passage from an abstract Hodge realization to a cycle, or assertion of priority is used.
