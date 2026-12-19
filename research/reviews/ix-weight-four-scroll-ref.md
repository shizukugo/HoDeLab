# Referee: the one-exception scroll and its inverse

**Verdict.** Conditional on the introduction and §§1–4 of `research/proofs/ix-weight-four-return.md`, the exclusions of a single non-Weyl point moving six or nine rational dimensions in §8 hold. There is an important sign convention in §8.3, made explicit below. Several tests, including the last unigonal chart, can be shortened. I also obtain the following extension, proved in Part II:

**Theorem.** In the same normalized rank-four return, a sole non-Weyl point moving **twelve** rational dimensions is impossible as well. Thus a putative return needs at least two non-Weyl old points, at least one of nonzero period character. This last statement does not say both characters are nonzero.

This is on the original line, for the integral degree-two model with very general primitive space transcendental and the whole simple output as in the question. I assume the old eigenspace description, period-character and degree formula (2), polarized ADE charts, marked root budget and zero-character theorem of §§1–4. No bound for a merely rational quadratic model, or existence of a Picard-one example, follows. The rank in the extension is the moving rank of the exceptional **output** operator, not an increase in the rank of the Euler source.

## I. Checks on §8

### 1. Limiting lattice and chart

Write $B$ for marked parallel transport, $g$ for its chamber representative, $h^2=2$, $T$ for the transcendental lattice of the resolved limit, $R$ for the rational span of the contracted simple roots. Work in full K3 cohomology, fixing $h$. One must not apply a fixed-point formula to $B$ on the resolution unless it preserves the chamber. The comparison in `research/proofs/ix-k3-twist.md` §2 applies to every power: a fixed vector has its dominant Weyl translate fixed by the chamber representative, and a finite union of translates of a smaller-dimensional subspace cannot cover a larger one. The actions agree on $R^\perp$.

The flat $E$-action remains Hodge on a marked finite chart by continuity. The algebraic and transcendental parts in the primitive space are $E$-subspaces by self-adjointness. When there is just one nonreal pair over $E$, its active real plane is the period plane; a rational vector of this moving pair with zero active projection is zero (use an $E$-basis). This proves the asserted rank six of $T$ even with an extra negative-sign line. For the six-dimensional case $B$ fixes the orthogonal lattice pointwise. In the unimodular full lattice the two primitive orthogonal factors have opposite discriminant forms, the glue being the graph of an isomorphism of their discriminant groups. Thus $(1-B)T^*\subset T$, which gives the **divisibility** $|\det T|\mid |\det(1-B\mid T)|$. For using this argument at rank nine take the chamber lift in the odd case and the indicated square in the even case; do not assert the inclusion for an arbitrary original $B$. The order list is complete since the real pair trace lies in a cubic field. The signatures, cyclotomic evaluations and exclusion of an even unimodular $(2,4)$ lattice in §8.1 are correct.

For a divisibility-two line $\mathbf Qr$, the half-sum and half-difference with $h$ are integral by the index-two glue and form $U$. Such a line really gives the unigonal case: its effective root is irreducible since it is orthogonal to all other perpendicular root lines. Put $F=(h-r)/2$. It is effective by Riemann–Roch and $hF=1$. If $F.C<0$ for an irreducible curve then $C$ is a component and has square $-2$; no perpendicular curve works since $F.r=1$ and $F$ is orthogonal to the others. Thus $h.C=1$ and the effective $F-C$ would be perpendicular with square $-2-2F.C\ge0$, impossible (also $F\ne C$). So $F$ is a primitive nef isotropic pencil, $r$ its section. Conversely the fixed-section obstruction gives exactly this line. This also explains which section is preserved by the chamber lift.

For the rank-fourteen positive complement, the prime-order glues to the stated binary lattice are valid: the two Gauss sums at these primes distinguish the two classes, interchanged by negation. In $E_8^2$ the count leaves the other $E_8$ or at least its root-perpendicular $E_7$. In $D_{16}^+$ a norm-four half-vector has sixteen entries of absolute value $1/2$, so the signed difference system on fourteen unused coordinates suffices. Integral vectors leave at least $D_{10}$ for determinant seven and $D_{13}$ for determinant three. The inequalities still hold with 12 instead of $27/2$: $12+120/7>75(1/2-1/7)$ and $12+177/9>75(1/2-1/9)$. In the order-six rank-nine case $1+B^2+B^4=0$ on $T$, so the discriminant is killed by 3. The signature forces odd length. For length three the glue to $E_6+A_2^2$ has the required opposite form by the elementary three-primary classification (diagonalize and use the Gauss sum). The harmonic quadratic theta estimate is sound: the two upper bounds are $9h'-36,12h'-24$ if the total number of roots is $24h'$, leaving $3h'+60$ roots, not lines. Indeed the weighted theta transformation via the trace-free quadratic gives weight 14 and zero constant term, and $S_{14}=0$. Gluing along the full discriminant makes the perpendicular exactly the specified lattice. At least 30 lines suffice. For any such algebraic root, use the two sign projections of the marked algebraic action, not the chamber action, to bound the contact by $\alpha$ from below; for odd $m$ with a sign block the full marked cover has order $2m$.

At the other endpoint of the $m$-fold scroll cover the projective and squared Hodge actions are trivial. A cyclic lift on the plane bundle exists: a translate of $\mathcal O(1)$ differs by a base line whose $m$th power is trivial in the Picard group, and the residual scalar of a generator lift has an $m$th root. Average the splittings in the degree filtration, then diagonalize multiplicity spaces. A common scalar on the three coordinates cancels in $\operatorname{Sym}^6 V\otimes(\det V)^{-2}$. With $D=d-2a-2b$, write
\[
 d_{ij}=D+ai+bj,\qquad ijk=X^iY^jZ^k,\quad i+j+k=6.
\]
Allowed exponents in $u$ are exactly $d_{ij}-qm\ge0$, $q\ge0$. At the central point the action on **points** can be written $(X,Y,Z)\mapsto(\zeta^{-a}X,\zeta^{-b}Y,Z)$ for $u\mapsto\zeta u$; at an ordinary double-plane limit the square variable has weight $-a-b-l$ for $\alpha=l/m$. The latter sign follows from the residue character, not just its square. In the chart at the ordinary endpoint the coarse variable is $s=u^{-m}$ and the coefficients are polynomials in $s$. No coordinate change there introduces a finite non-ADE value. In particular all the rank exclusions for linear models below apply to this **actual** coarse family. A constant model contradicts variation.

### 2. The inverse in §8.3

Here is a direct justification including arbitrary base lengths; the transversality assumption in `research/proofs/ix-pencil-square.md` §7 cannot simply be cited for this generality. Write $S_t:w^2=F+tG$ and let the level be $F+zG=0$. Fix very general $t$. At a basepoint take $F+tG$ as one regular coordinate and write $G$ modulo that coordinate as $x^I$ times a unit. Upstairs the base ideal is $(w^2,x^I)$, including when the second generator has a nonzero multiple of $w^2$. After each blowup there is a unique remaining centre unless the exponents agree and the pencil is free there; the chart operation is Euclidean subtraction. The deck fixes these centres and every exceptional class. The original invariant $H^2$ is the pullback from the quotient plane, hence the anti part after resolution is precisely the transcendental part. On the good level open the resolved fibre is the normalization of the cover of the level sextic, with anti system $V(z)\chi_{t-z}$ by $w^2=(t-z)G$. This includes a geometrically disconnected cover, with sheet exchange. The Stein top-base term contributes no transcendental class, and restriction to fibre components is zero on the transcendental space. In Leray the middle $E_2^{1,1}$ survives; local invariant cycles give the map of $R^1$ onto the ordinary $j_*$ with punctual kernel. Thus this is **all** the parabolic transform. The identification is natural in $t$ on a good open: the successive unique centres spread there, or restrict to the good level open where parabolic cohomology injects and all identifications are functorial. The same argument gives at least 18 anti dimensions by Riemann–Hurwitz ($18+\#$ branch points in the connected case, 20 in the split case).

The constant part comes from $H^1$ of a smooth model of the double plane of $G$ by global invariant cycles. For the nonsquare case a general line through a general point has connected double cover with at most six branch points, genus at most two. Restriction on holomorphic one-forms is injective: a closed form vanishing on fibres descends over the smooth open by connectedness, and a pole of order $j\ge1$ would still have order $e(j-1)+1$ along a component of multiplicity $e$. The base is rational. For a square the two rational components contribute zero. This bounds the constant rational rank by four. For every finite $a$, twisting $V$ by $\chi_{a-z}$ realizes the same level geometry on a resolution for $F+aG$, with irregularity zero by the ADE assumption. Thus there is no such character constituent. The argument uses [Deligne, Hodge II, §4](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf) for semisimplicity and global invariant cycles, with a smooth projective resolution of the rational level map in each application.

**Sign check.** Move an ordinary value $0$ to the new infinity by $t=1/x,z=1/y$. Since $t-z=(y-x)/(xy)$, the row-normalized coefficient is $V(1/y)\chi_y$ and the output is the affine primitive system at $1/x$ tensored with $\chi_x$. Thus the old infinity is negated on **both** sides, and the new infinity is scalar minus. At every finite old ADE value the affine system agrees with the prescribed one: the only sign ambiguity changes the period character by $1/2$. The sphere relation then gives precisely the negated old affine infinity, not the affine operator unaltered. This qualification matters if one states the conclusion for pencils outside the hypotheses of §8: the finite ordinary signs must be the prescribed normalized ones. In this problem they are, since the positive normalized characters are strictly below $1/2$ and the affine ADE chart has period character zero.

On each irreducible complex constituent the row proof in `research/proofs/ix-conductor-eleven.md` §2 applies. For rank one the only killed case has one nonzero normalized row, necessarily minus. Undoing the coordinate change these are exactly constants and $\chi_{a-z}$; with two or more nonzero rows the other-row span and row injection still work. The target splits into simple rank-seven blocks and has no rank-one summand. Summing the inverse ranks therefore gives at least $18-4=14$ over $\mathbf Q$, whereas the prescribed difference sum gives $33-21=12$. No claim about Prym endomorphisms is needed.

### 3. All ordinary scroll cases

I used this finite enumeration, also for Part II. It is pseudocode with inclusive integer endpoints; the last two tests refer only to ordinary ADE endpoints.

```
for a = 0,...,d and b = 0,...,a:
  require a+2b <= d and 2a-4b <= d
  for a nonlinear alternative require d+4a-2b >= 2m
  S = {(i,j,6-i-j): i,j >= 0, i+j <= 6, d_ij >= 0, d_ij = 0 mod m}
  for each coordinate require maximum exponent in S >= 3
  for each coordinate require minimum exponent in S <= 1
```

The first two inequalities test general smoothness at $Z$ and irreducibility along $X=0$. Empty $S$ fails. For §§8.2, 8.4 the additional distinct-weight conditions when imposed are justified by faithfulness for the odd action (kernel at most the deck involution), and degree six below its order if a weight repeats. A binary form times a single power of the exceptional coordinate cannot be reduced ADE here.

* For $m=3,4$ the splittings are balanced or, for $4$, $(1,0)$, giving degree at most one. For $7$ the only surviving distinct splittings at $d=5$ are $(2,1),(3,1)$; the smaller degrees fail. At $(3,1)$ the only quadratic term is $uX^6$. In fact the first vertex has type $D_5$: $Y^4$ is needed locally to avoid a repeated global $Z$ factor and $YZ^2$ by multiplicity, giving $Y^4+YZ^2$ up to higher weights. A transverse smoothing has Coxeter order eight, impossible both for trivial residual inertia and for the rank-three involution. For $9$, $d=5$ gives the same two splittings, linear; $d=7$ gives $(2,1),(3,1),(4,1),(5,1),(3,2)$. In $(5,1)$ all central terms have first-vertex multiplicity at least four. The only nonlinear ADE candidate is $(4,1)$. The four central terms and leading forms in §8.2 give total ranks $6,12,12$, never the required 15; no off-vertex singularities are allowed because all exceptional classes are fixed. The $Z^3$ tangent at the third vertex with the other cubic missing, after relabelling, would be a triple tangent with no eligible lower $E$-type corrections. More explicitly the germ $Y^3+cX^2Y^4+c'X^5Y$ is either nonisolated or has higher-weight principal part $Y^3+c'X^5Y$ with Milnor number 13 and triple tangent. The listed square divisibilities in the linear cases follow from $d_{ij}\ge m$; none is needed for the inverse.
* For $6,d=4$ only $(2,0)$ can be nonlinear. The square fixes the algebraic lattice and has Lefschetz number 15. In the notation of §8.4 the singular fixed Euler number is $6-k$, hence $\mu=9+k$. The cube acts as the deck since its plane action is trivial and its period sign is negative. Invariant cohomology away from exceptional classes is just the hyperplane. Thus $\mu\ge12$. A double root gives $A_{3j-1}$ by splitting the square with remaining function in $X^3$; reversing the two split factors reverses the chain. The bound of three moved algebraic dimensions allows only ranks 2 and 5 there. Triple roots have three distinct or one triple tangent, hence $D_4$ or $E$ among ADE. A quadruple root must have a nonzero cubic in $X$, giving $E_6$. For $k\ge4$ the rank bounds are too small; for $k=3$ all twelve exceptional dimensions must be invariant, excluding double roots and leaving only $4+1+1$, too small. For $14,18,l>1$ the only nonlinear candidate is $(14,3,6,1)$ in $(m,l,a,b)$ notation, $060,105,321$; the terms are necessary and yield $D_6$ only. The square would have Lefschetz number $4+6$, not 17.
* For $14,18,l=1$ I obtain the following table. In the second column the order is the same as §8.5. The final field gives generic vertex types; $-$ denotes smooth or off branch. These rows also result **without** imposing distinct residues separately.

|$m$|$(a,b)$|$S$|types|
|---|---|---|---|
|14|5,2|015 231 600|$-,D_6,-$|
|14|6,1|024 240 501|$-,A_3,A_4$|
|14|6,2|024 231 303 510|$-,D_5,A_2$|
|14|8,2|042 105 231 420|$A_4,A_3,-$|
|18|6,2|006 231 303 600|$-,D_7,-$|
|18|7,1|006 240 510|$-,A_5,-$|
|18|8,2|024 231 501|$-,D_5,A_4$|
|18|12,2|060 105 231 402|$A_5,-,-$|

For rank nine the square fixes every algebraic class. Thus only vertex exceptional curves occur and the required total is $14-k$ or $15-k$ with $k$ off-branch vertices. Rows 1, 2, 6 and 7 require all terms by reducedness or vertex multiplicity. Row 5 requires $600$ for nonlinearity, then $006,231$ for reducedness and multiplicity, and $303$ is immaterial to the $D_7$. In row 8 only $060$ can avoid a general factor $X$; $105,402$ are necessary, and completing the $Z$ square gives order six or, on cancellation, order fifteen from the fifth power of the shifted $Z$. The latter moves seven deck dimensions. In row 3 require $024,231$: without $303$ the square completion at the third vertex gives $A_9$ if $510$ is present, otherwise the first vertex fails multiplicity. Missing $510$ alone gives $E_7$. In row 4 require $105,420$: with $042$ the split series at the second vertex has order four or, on cancellation, eleven from $XZ^5$, giving $A_{10}$ in the latter case. Without $042$ require $231$, and the weighted initial part $XZ^5+X^2Z$ has weights $(4,1)$ and is $D_{10}$ by completing the square in $X$ inside the factor $Z$. The $A_9,A_{10}$ alternatives move at least four deck dimensions because both plane degrees are even. Thus only the $E_7,D_{10}$ tests remain.

The test in §8.5 is valid. In a miniversal plane presentation suspended by a square, trivial marked monodromy after the stated base change gives an arc on the Weyl cover: the surface vanishing lattice injects by its nonsingular intersection form, the reflection representation is faithful, and a lift over the puncture extends by finiteness. See [Casalaina-Martin–Laza, Fact 2.1 and §5.2](https://arxiv.org/html/1007.0265v2#S5.SS2) ([published version](https://www.jstor.org/stable/23513483)). For the grading one need not rely on a formal identification of residue coordinates: lift the weighted circle action on the discriminant complement after a finite circle cover, then extend by normalization. The connected lifts commute with the finite Weyl group. Simultaneous compact linearization at the unique point over zero gives a scalar on the irreducible reflection space. In downstairs units its weight is one: the minimum quotient tangent weight is two, both by the Jacobian-algebra list and by the invariant quadratic and absence of invariant linear forms. Hence a homogeneous parameter of weight $j$ has order at least $j$ on any lifted arc through zero. This is the argument in `research/reviews/ix-conductor-slope-ref.md` §7. The relevant degree is 18 with plane weights $(4,6)$ and $(8,2)$ respectively. For $v=u^2$, the first $v$-coefficient has no constant or linear terms and the second has no constant term: the Jacobian ideal starts in degree two, and translating by $O(v)$ changes the central cubic-or-higher value only in order at least three, likewise $v$ times a quadratic-or-higher term. Analytic unit changes preserve this assertion. This eliminates $u^4 X^6$ in row 3 and both $u^2Y^5Z,u^4Y^6$ in row 4, exactly as required.

### 4. Unigonal model and a shorter common test

[Thompson, Lemma 4.1, proof pp. 10–11 in the author version](https://arxiv.org/pdf/1101.4763#page=10) ([Canad. J. Math. 65](https://doi.org/10.4153/CJM-2012-037-2)) does lift the relation of degree two and the relation of degree six. This is a local input, not a claim that every global fibration here satisfies all of Thompson's threefold assumptions. Equivalently lift the graded generators by base change and the two relations by flatness in each degree; the central presentation follows from the elliptic pencil with section (quadratic Veronese base coordinates, Weierstrass generators of weights 2 and 3). The conic is smooth and the $y^3$ coefficient a unit. At the contracted section the chart $y=1$ with chosen local square root for $w$ has equation $Q_u=c(u)$ in the three degree-one coordinates, with no residual stabilizer there. Thus $c$ is the $A_1$ deformation parameter up to a unit, and its order is twice the marked root contact: the $A_1$ Weyl quotient squares the transverse root coordinate. Equivalently the local vanishing period for a nondegenerate quadratic equals a unit times $\sqrt c$ by rescaling. This remains true if there is residual Weyl monodromy at disjoint singularities.

More generally if the fixed root contact in the $u$ coordinate is $l$, completing the square and depressing the cubic gives, up to an absorbable unit,
\[
 \mathcal F(u)=Q_u^3+u^{4l}Q_u A_u+u^{6l}B_u,\qquad Q_0\text{ a smooth conic}.
 \tag{1}
\]
Indeed $c$ has order $2l$. The plane square root is multiplied by $u^{3l}$, the transverse differential by $u^{2l}$, so its residue frame has a pole of order $l$ relative to the regular one. The squared plane line therefore has degree $(m-2l)+2l=m$, with trivial action at the other endpoint. Units can be absorbed in $Q,A,B$ by an analytic cube root. For rank nine at the two final characters the contact is exactly one by the cost in §8.5, including the alternative of a negated root.

**Vertex test.** If the coefficient of $Z^6$ vanishes identically then $\operatorname{ord}_u Q_u(0,0,1)\ge2l$: otherwise its cube is the unique lowest term of (1). Differentiating (1) at that vertex shows that $XZ^5,YZ^5$ have order at least $4l$, and strictly greater for a direction in which $\partial Q_0=0$. This works in the actual scroll coordinates without any equivariant choice of the depressed cubic.

For the five conic charts in §8.5 this disposes of all but $(18,6,3)$ immediately: $d_{10}=2$ or, for $(18,10,2)$, four with $Q_0$ proportional after rescaling to $X^2+YZ$ and zero $X$ derivative. The other first-jet coefficients have negative degree. **Even $(18,6,3)$ is linear:** $d_{ij}=6i+3j$ reaches $2m$ only for $600$, and only at central exponent zero. But the conic is $XZ+cY^2$, so its cube has no $600$. Thus no quadratic term exists. The manuscript's longer elliptic test also works: orders below six force $A_0|_{Q_0}=0$, and restriction in order six gives $s^2(c_2+c_8s^6)$, with vanishing degrees 2 and 4 at the ends and six simple zeros. Minimality needs both coefficients. The $IV,IV^*$ fibres give rank eight and hence Mordell–Weil rank six, incompatible with the fibrewise order-three element fixing all sections. See [Schütt–Shioda, Table 1, Theorem 6.3 and Corollary 6.13](https://arxiv.org/html/0907.0298#S6) ([published survey](https://doi.org/10.2969/aspm/06010051)).

## II. The next moving rank: twelve

### 5. Separation into two transcendental ranks

Now $a_i=0,b_i=2$ at the exceptional point. In particular **there is no eigenvalue $-1$ of $B$ anywhere on this fibre**. Put $\alpha=l/m$ in lowest terms with $0<2l<m$. All other old points are pure Weyl and already cost at least $(33-12)/2=21/2$. They cannot include a unigonal line because $21/2+28>75/2$. Ordinary additional points cannot either.

The limiting rational transcendental space is the least rational Hodge subspace containing the period. The $\Phi_m$-kernel contains it, so the characteristic polynomial on $T$ is a power of $\Phi_m$. Its $E$-rank is even (no real eigenvalue there), at least two and at most four. There are two cases:

* **I:** $\dim_{\mathbf Q} T=6$. The other six moving dimensions form an algebraic $E$-pair $A$, of characteristic polynomial $\Phi_n^{6/\varphi(n)}$. Both $m,n$ belong to $3,4,6,7,9,14,18$. This includes coincidences of the two traces. $B^m$ is symplectic and moves at most six dimensions, hence is Weyl by the comparison and the symplectic bound of §§1–4. The chamber automorphism $g$ has order exactly $m$ (its multiplier is primitive). Its order on the algebraic space divides $n$ as well: $B^n$ is the identity there and a chamber-preserving Weyl element is trivial there.
* **II:** $\dim_{\mathbf Q} T=12$. Then $B=g$, fixing the algebraic lattice pointwise. The list $\varphi(m)\mid12$, $m>2$, is
\[
 3,4,5,6,7,8,9,10,12,13,14,18,21,26,28,36,42.
\]
For $m$ not a prime power, $\Phi_m(1)=1$ forces $T$ unimodular. We handle these orders separately in §8 below. The remaining list is $3,4,5,7,8,9,13$.

Consequently both cases have an effective $m$-fold scroll chart, but in I the residual **marked** inertia may be nontrivial. In I, when $m=18$, one further restriction is useful: $n=6$ or $18$. Indeed the alternating form $(x,(B-B^{-1})y)$ on $T$ is nonsingular. Its determinant is a rational square, and $|\det(B-B^{-1})|=|\det(1-B^2)|=3$, so $3\mid |\det T|$. On the nonzero 3-torsion of the discriminant group the action satisfies both $\Phi_{18}$ and $(X-1)\Phi_n$ by unimodular gluing (semisimplicity in characteristic zero gives these annihilators before reduction). But $\Phi_{18}\equiv(X+1)^6\bmod3$. In the list only $n=6,18$ work. The same calculation for $14$ gives $n=14$ using 7, though this is unnecessary below.

### 6. Ordinary endpoints: compute on the contracted surface

Let $S$ be the ADE model and
\[
 J=(\mathbf Q h+R)^\perp\subset H^2(\widetilde S,\mathbf Q).
\]
It has dimension $21-\mu$ for total ADE rank $\mu$; it contains $T$. On $J$ the automorphism is **exactly** $B$, since the Weyl correction acts only on $R$. For every power,
\[
 \chi(\operatorname{Fix}(g^j;S))=3+\operatorname{tr}(B^j\mid J).
 \tag{2}
\]
Indeed on the resolution the remaining terms are the trace on $R$. Over a fixed singularity the exceptional tree has fixed Euler number one plus the number of preserved components, by Lefschetz on the rational curves with their incidence tree (equivalently via an equivariant subdivision). Exchanged singularities contribute zero. This proves (2) by the ordinary finite-order fixed formula on the smooth resolution and additivity. If a power is the deck, it acts as $-1$ on $J$: rational invariant cohomology of the finite quotient is that of the plane, so the hyperplane is the only invariant class on $S$ in degree two. In particular no $-1$ for **$B$ itself** is a strong condition. For powers with three distinct plane weights the fixed sets on $S$ are finite. If this holds for $g,g^2$, their fixed Euler numbers satisfy $L_S(g)\le L_S(g^2)$, independently of any permutation of exceptional curves.

Apply the loop of §3 with $d=m-2l$, **without imposing distinct weights**. For the case-I and prime-power case-II lists the nonlinear survivors are exactly the $6,7,9,14,18$ candidates of §3 (including the $14,l=3$ exception) and

|$m,l$|$(a,b)$|$S$ of central monomials|
|---|---|---|
|8,1|3,1|024 240 312 600|
|8,1|4,1|042 105 240 303 501|
|13,2|6,1|051 303 510|

In particular there is no nonlinear ordinary case for $3,4,5$. Here and below the tests on $S$ are only necessary; a coefficient is not assumed nonzero just because its monomial is available.

* **$6$ (I).** As in §3 the only nonlinear chart has $cX^6$, $c\ne0$, and $g^3$ is the deck. Thus $J$ has only primitive sixth roots: the only other possibility with cube minus is $-1$, unavailable. The square fixes the double cover of the line and the two preimages of the opposite vertex, giving $6-k$ for $k\le6$ distinct roots of the nonzero binary sextic. By (2), $6-k=3-\dim J/2\le0$. Hence $k=6$, so the line has no singular points and neither does the opposite vertex. The fixed Euler number on the resolution is then zero, impossible since $g^2$ has order three and moves at most twelve dimensions, giving Lefschetz number at least $24-18=6$.
* **$7$ (I or II).** The only quadratic term smooths $D_5$ transversally as above, of Coxeter order eight. But $B^7$ has order not divisible by eight in either list. This uses injectivity of the local vanishing lattice, not identity of the whole marked and chamber actions.
* **$9$ (I or II).** At the third vertex of $(4,1)$ the branch has multiplicity three, and $uXZ^5$ is the only available general first jet there since $D=-3$. If the residual $B^9$ has order one or two, take $u=v^2$. The deformation then has a nonzero linear class in order two in $v$ if the general sextic is smooth. This is impossible by the Weyl lift of §3: all linear-parameter weights for multiplicity-three ADE are at least four ($D_j$ has degree $2j-2$ and plane weights $2,j-2$; the $E$ weights give larger bounds). There is no first-order term in $v$ to affect this class. Otherwise in I the list gives $\gcd(n,9)=1$, so $g$ fixes the entire algebraic lattice. The rank count of §3 for order nine then already contradicts Lefschetz. Equivalently the three tangents at $D_4$ would be rotated, not fixed.
* **$8$ (II).** The algebraic lattice is fixed, and $T$ has polynomial $\Phi_8^3$, so $g,g^2$ have equal trace on $J$. In $(3,1)$ only $600$ can give degree two and must be present. The two lifts of the first vertex are exchanged by $g$: in the $X=1$ chart the square variable has weight $-3-1-1+3\cdot3=4\bmod8$. The square has distinct plane weights too and fixes these points, contradicting equality in (2). In $(4,1)$ all vertices lie on the branch, $g$ has only the three vertex fixed points, and $g^2$ fixes in the plane $Y=0$ and the second vertex. Along that line $g^2$ negates the square variable (weight $-6$ for $g$). Thus equality forces the binary $XZ^5,X^3Z^3,X^5Z$ part to have no zero away from the two ends. It cannot vanish identically by reducedness and must be a single monomial. Either end monomial alone gives multiplicity at least four at the opposite end. With only $303$, reducedness requires $042,240$ and both ends are $E_6$. This exceeds the nine algebraic dimensions perpendicular to $h$.
* **$13$ (II).** For the displayed chart $D=-5$ and $d_{10}=1$. At the third vertex $uXZ^5$ is the only general first jet. The central multiplicity is at least three, so this gives a nonzero first-order Jacobian class, impossible because the $u$-monodromy is trivial and all homogeneous invariant degrees are at least two.
* **$14$ (I).** In every candidate the weights are distinct modulo seven. On $J$ the nonfixed eigenvalues have orders 7 or 14, since $g^{14}=1$ and there is no $-1$. Primitive seventh-root blocks have the same trace for $g$ and $g^2$; each primitive fourteenth-root block has traces $+1,-1$. There is at least one, on $T$. This contradicts $L_S(g)\le L_S(g^2)$ and includes $l=3$.
* **$18$ (I).** The weights in all four rows are distinct modulo nine. On $J$ besides fixed vectors only $\Phi_{18}$ and $\Phi_6$ can occur by §5. The latter would give traces $+1,-1$, the former $0,0$. Hence there are no $\Phi_6$ blocks by (2). If $k$ vertices are off the branch, $g^2$ of odd order fixes both lifts there; consequently $\dim J^{g}=k$ and $21-\mu\equiv k\pmod6$. In the three even-even rows $g^9$ is the deck, forcing $k=0$. This rules out $(6,2)$ and $(12,2)$ since $600$ and $060$ respectively are necessary. For $(7,1)$ all three terms are necessary, $k=1$, and the only singularity is $A_5$: the $Z$ derivative forces $Z=0$ and the binary form $X^2Y(cY^3+c'X^3)$ has its only multiple zero at $X=0$. Then $21-5\not\equiv1\pmod6$. In $(8,2)$ the three terms are necessary. The branch is
\[
 Z(cY^2Z^3+c'X^2Y^3+c''X^5).
\]
The three nonvertex intersections on $Z=0$ are simple intersections, hence three nodes. Away from that line there are no other nonvertex singularities by the $Z$ derivative of the residual factor and the coordinate axes. The vertices contribute $D_5,A_4$ as in the table. Thus $\mu=12$, not congruent to 21 modulo six. Including the off-vertex nodes is essential here: $g^2$ need not fix every algebraic class in case I.

This leaves only linear or constant ordinary models, excluded in Part I.

### 7. Unigonal endpoints in I and prime-power II

The unique divisibility-two vector is **fixed** by $B$ (no $-1$). Its contact in $u$ is congruent to $l$ modulo $m$ and cannot be $l+m$ or higher by the root budget. This uses the fixed pairing even when the full marking takes a larger cover. Thus (1) holds, $d=m$, and
\[
 21/2+57\alpha\le75(1/2-\alpha),\qquad \alpha\le9/44.
\]
This removes $3,4$. The central plane action on the conic is a symmetric square up to scalars. Therefore $0,b,a$ in some order are an arithmetic progression modulo $m$. For clarity the nonlinear loop now uses only $a+2b\le m$, $2a-4b\le m$, $4a-2b\ge m$, and one of $2a-b,2b-a,a+b$ zero modulo $m$, with $0\le b\le a$. Repeated weights were **not** discarded. Here are the outputs:

|$m$|$(a,b)$|
|---|---|
|5|2,1; 3,1|
|6|2,1; 3,0|
|7|4,1|
|8|4,2; 4,0|
|9|4,2; 5,1|
|13|6,3; 7,1|
|14|6,3; 8,2; 7,0|
|18|6,3; 8,4; 10,2; 9,0|

At $a=2b,m=6b$ the only quadratic possibility is $600$ at central exponent zero and the conic is $XZ+cY^2$, so the model is linear. For every remaining row with $b>0$, $D<0$, $d_{01}\le0$, and the conic passes through the third vertex. A zero-degree first jet is zero by the central triple conic. The $X$ jet has $d_{10}<4l$ except possibly $d_{10}=4$ at $(13,7,1),(18,10,2)$ in $(m,a,b)$ notation. There $Q_0$ has shape $X^2+cYZ$, so the strict version of the vertex test in §4 applies. The general sextic would be singular.

For $b=0$ the plane action has order two and acts nontrivially on the smooth conic. The square acts fibrewise on the elliptic pencil preserving the zero section. Its order is $m/2$, impossible for 7 or 9 on an elliptic curve with origin. For $m=8$ it has order four, hence the Weierstrass constant term is zero and the other coefficient is a section of degree eight. Its zeros have orders at most three by minimality and all give reducible fibres ($III,I_0^*,III^*$). Since in II $g$ fixes every algebraic class, the corresponding base points are fixed individually. The two fixed points cannot support degree eight.

For $m=6$ the square acts fibrewise of order three. The orthogonal complement of the trivial elliptic lattice (section, fibre, and reducible-fibre components) in full cohomology is exactly $J$: the perpendicular roots of $h=2F+r$ are the section and the vertical roots disjoint from it. Indeed any other irreducible perpendicular curve has both intersections with $F,r$ zero. By [Schütt–Shioda, Theorem 6.3](https://arxiv.org/html/0907.0298#S6.ThmTheorem3), the algebraic part of $J$ is the rational section group, equivariantly. Its $g^2$-invariants vanish: multiplying an invariant modulo torsion by a suitable integer gives a fixed section, and the kernel of a nonidentity origin-preserving endomorphism minus the identity on the generic elliptic curve is finite. On $T$ the square has no invariants either. Since $B|J=g|J$ has no $-1$ and $g$ has order six, $J$ has only primitive sixth roots. Now contract just the vertical roots to the Weierstrass surface, retaining the section. Its fixed Euler number for $g^3$ is
\[
 4-\dim J\le -2
\]
by the same resolution argument as (2), the two invariant degree-two classes being fibre and section. But $g^3$ acts by the nontrivial involution on the base. Its fixed locus lies in two irreducible Weierstrass cubics. On each it is either the whole cubic or a finite set; smooth, nodal and cuspidal cubics all have nonnegative Euler number. This contradiction finishes the repeated-weight case.

### 8. The remaining orders in II: the unimodular limit

Here $\operatorname{NS}$ is unimodular of signature $(1,9)$. In fact
\[
 (h^\perp\cap\operatorname{NS})(-1)\simeq A_1+E_8.
\]
To see it, glue this positive rank-nine determinant-two lattice to $E_7$ by their opposite discriminant forms (the first is the form of $\langle2\rangle$ by the primitive complement calculation). The result is $E_8^2$ or $D_{16}^+$ by [Witt's rank-sixteen classification](https://doi.org/10.1007/BF02940750). The second cannot contain $E_7$ as a root sublattice: a connected system generated by roots $\pm e_i\pm e_j$ generates a lattice of type $A$ or $D$, by changing signs along a spanning tree to give ordinary differences, then adding a sum root if present. In $E_8^2$ the connected $E_7$ lies in one factor with complement of rank one and determinant two. This proves the claim. The $A_1$ root has divisibility two in the primitive lattice (the full lattice splits as $T+\operatorname{NS}$), hence the limit is unigonal by §1. There are 120 other fixed root lines, so
\[
 21/2+177\alpha\le75(1/2-\alpha),\qquad \alpha\le3/28.
\]
In particular order six is out. The elliptic fibration has precisely one $II^*$ reducible fibre: all $E_8$ roots disjoint from the section are vertical up to sign by Riemann–Roch, and the components not meeting the section therefore generate the entire $E_8$, not a proper sub-root-lattice. Use the Kodaira table cited in §4.

Put the $II^*$ fibre at $s=0$ in a coordinate diagonalizing the cyclic action on the base. Write this action as $s\mapsto\eta s$ and the short Weierstrass coordinates as $(x,w)\mapsto(\beta^2x,\beta^3 w)$. The scaling is constant: the minimal Weierstrass line on the base is $\mathcal O(2)$ and a lift of the diagonal base map differs from its standard lift by a scalar. The leading constant coefficient has order five at $II^*$, so $\beta^6=\eta^5$. The two-form has character $\eta/\beta=\zeta_m^l$ by $ds\,dx/w$. Hence $\eta=\zeta_m^{6l}$. The plane characters as an unordered triple up to common translation are thus $0,6l,12l\bmod m$ (negation gives the same translated triple).

For reproducibility take each of these three entries as origin, subtract it modulo $m$, and sort the resulting residues as $0,b,a$. This loses no possibility: $a=m$ would force $b=0$ and violate $2a-4b\le m$. Keep the two scroll inequalities and the nonlinear inequality of §7. The complete non-prime-power list satisfying the fraction bound gives:

|$m$|allowed $l$|nonlinear $(l;a,b)$|
|---|---|---|
|10|1|1;6,2|
|12|1|1;6,0|
|14|1|1;8,2|
|18|1|none|
|21|1,2|2;12,3|
|26|1|1;12,6|
|28|1,3|1;12,6|
|36|1|1;12,6|
|42|1|none|

For $10,14,21,26$ the $Z$ vertex test applies directly: $D,d_{01}<0$ and $d_{10}=0,2,3,2$ respectively, below $4l$. For $36$ use the $m=6b$ linear observation. Two cases remain.

* **$12;6,0$.** The central conic has shape $X^2+cYZ$ after a change of the two equal-weight coordinates. The base involution fixes the two points on $X=0$, so arrange the unique $II^*$ at the $Z$ vertex. All powers in $\mathcal F$ are multiples of six, since $d_{ij}=6i$. In (1) the conic variation starts in order at least four, the quartic restricts to zero in order four, and the order-six coefficient restricted to $Q_0$ is the Weierstrass constant coefficient there. It has order five at this vertex. On $Z=1$, $X$ is a conic parameter and $Y$ proportional to $X^2$, so the $XZ^5$ coefficient at order six is zero. This was its only allowed power. All $i=0$ coefficients are central only, so the general sextic is singular there.
* **$28;12,6$.** Write $Q_0=XZ-Y^2$ by rescaling. Now $d_{ij}=-8+6(2i+j)$. At coarse degree at least two only $u^2 X^5Y$ and $u^8 X^6$ can occur. All powers are even. The order-two term would have to be divisible by $Q_0^2$ by (1), so it vanishes. Consequently $Q_u-Q_0=O(u^4)$. At order four the only available terms are $XZ^5,Y^2Z^4$, giving a multiple of $Q_0 Z^4$ by (1). At order six one has $2i+j=7$, so restriction to $X=1,Y=s,Z=s^2$ is $c s^5$. Here $c\ne0$: the restriction is the central constant coefficient, not identically zero at a $II^*$ fibration. At order eight only $X^6$ is available. Substitute $X=1,Y=s,Z=s^2+u^2y$ and divide the sextic by $u^6$ with the corresponding change of square variable. This is a regular local Weierstrass chart since $Q_u-Q_0=O(u^4)$; it just changes the transverse coordinate by an analytic shift with invertible Jacobian. The central equation is $w^2=y^3+c'ys^8+cs^5$, an $E_8$ point. All coefficients depend on $v=u^2$. A nonzero $u^8 X^6$ coefficient gives a nonzero constant derivative in $v$ at this singularity: the earlier terms vanish at $s=y=0$ identically. This is a transverse smoothing, with Coxeter order 30; after $v=u^2$ its monodromy is still nontrivial. But $B^{28}=1$ on the marked chart and the regular ADE residue leaves no sign. Contradiction. Thus the second possible quadratic term is absent as well.

This exhausts the two transcendental ranks. All remaining coarse models are constant or linear, impossible by variation or §2. The argument does not constrain a configuration with two effective exceptional points by treating one as ordinary: the scroll degrees and endpoint weights used throughout require the stated single-exception hypothesis.
