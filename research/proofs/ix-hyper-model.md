# IX.38 · The integral weight-one transform: a signed cubic return and actual double-plane specializations

**Independent review and additions.** [Audit](../reviews/ix-hyper-model-ref.md), especially §§1, 4–5, 7. The first residual word is corrected below. The main text's pencil obstruction applies to a rational variation on the given base contributing the two-form; the audit proves the finite-cover interpretation for multiplicity one. In fact the audit strengthens the signed-summand bound to $g\ge17$. Its multiplicity-two argument uses $n\,2\max\delta\le 4+1$ in units where $\delta$ is the original parabolic degree, since the extra finite factor has degree zero and the top grade for one embedding has rank four. This gives $n\le 6$ in I and $n\le10$ in II. For this interpretation one must require the **descended isotypic block** to contribute the two-form, not just that some fibres of the Jacobian have an abelian subvariety of the right dimension. The positive results do not use the pencil obstruction. The exact-jump count in §6 uses a recent preprint as an external theorem; it is not needed in IX.32.
All varieties are complex. Cohomology and correspondences are rational unless a lattice is specified. I use the input proofs `research/proofs/ix-hyper-params.md` (IX.26a), `ix-rigid-period.md` (IX.26b), `ix-multiplicative.md` (IX.32a), `ix-quartic-return.md` (IX.32b) and `ix-quartic-age.md` (IX.32c). In particular the good cover of II in IX.32c §1 can be used in IX.32a just as the cover of I in IX.32b. The field is $E=\mathbf Q(\theta)$, $\theta=2\cos(2\pi/7)$, with $O=\mathbf Z[\theta]$; write $b=\theta^2-2$, $c=1-\theta-\theta^2$. Write $q_1=\operatorname{Tr}\Phi$ for the signed root form of IX.26b §5 and $q_2=2q_1$.

**Results and limitation.**

* The actual abelian sixfold variations obtained from the good covers have the two rank-four spectra in the question. There is also a **signed degree-three** inverse of II, with no old part. Allow arbitrary finite maps from arbitrary smooth projective curves to the abelian parameter line and arbitrary quadratic twists on the source. If the whole parabolic cohomology has just one holomorphic two-form and is to contain a simple rank-21 K3 part, the two given inverses and this signed cubic exhaust the possibilities up to parameter and coordinates. All three give the original rational rank-seven systems over $E$, not a new moving period curve.
* At level two each coefficient system has an irreducible order-13 certificate, which survives every pullback of degree prime to 13. In particular none of the three inverses can realize the required rank-21 transcendental part by a genus-six pencil on a Picard-one double plane, even up to fibrewise isogeny. This holds through genus eleven and with an explicit necessary congruence in higher genus. This obstruction is on the **weight-one side**; it does not use an index for the K3 period lattice.
* Using the arithmetic count of [Baldi–Binyamini–Daw–Urbanik, arXiv:2612.07478v1, Theorem 6.1](https://arxiv.org/pdf/2612.07478v1#page=27) (a preprint), there are analytically dense parameters on **each** quartic curve where the **same smooth surface** admits a primitive ample polarization of square two, has Picard number exactly four, and has transcendental endomorphism field exactly $E$ acting by algebraic correspondences. Its **whole degree-two primitive** rank-21 space admits the prescribed rational self-adjoint $E$-model $(V,q_2)$ with algebraic action. There is an algebraic splitting through the inverse abelian fibration, including a divisor correction. This gives actual degree-two fibres, but their transcendental rank is **18**, not 21. Their periods in the $q_2$ model need not be the original periods with the form doubled. No algebraicity of a multiplier-two Hodge similarity is used.

## 1. A local calculation of the transform

Put $G_d(z)=z^{d-1}(z-1)/k_d$, $k_d=-(d-1)^{d-1}/d^d$, so the new simple branch value is 1. For a local system $D$ on the thrice punctured line write $A,C,B^{-1}$ for the local operators at $0,1,\infty$ with $B=AC$, and assume $\operatorname{rank}(C-1)=1$. Suppose $D$ has no finite-monodromy constituent. Take parabolic $H^1$ of $D_{sG_d(z)}$ on the $z$-sphere, tensored before taking cohomology with the character of common value $\epsilon=\pm1$ at the two zeros and trivial at infinity. In the negative case this is the sign of $\sqrt{z(z-1)}$. Write $m=d-1$ and $R_{l,\epsilon}$ for the multiset of roots of $X^l-\epsilon$. Use brackets for multisets of eigenvalues, with formal subtraction. The spectra at $s=0,\infty$ are respectively
\[
\begin{split}
 &[A]-[A|_{\ker(\epsilon A^m-1)}]-[A|_{\ker(\epsilon A-1)}]
       +R_{d,1}-[B|_{\ker(B^d-1)}],\\
 &[B^{-1}]-[B^{-1}|_{\ker(B^d-1)}]
       +\sum_{l\in(m,1)}\big(R_{l,\epsilon}-[A^{-1}|_{\ker(\epsilon A^l-1)}]\big).
\end{split}\tag{1}
\]
These are actual kernels, not generalized eigenspaces. At $s=1$ the rank of monodromy minus identity is at most one.

Here are details of the Euler calculation. Work with the sheaf $j_*$ on the compact sphere; there is no $H^0$ or $H^2$, since a finite map gives finite-index fundamental group image and taking a finite twist cannot create invariants. Thus use minus the alternating class. Near $s=0$ remove an open disc at the pole, taken in the power coordinate $G_d=y^{-d}$ with $|sG_d|>a$ for a fixed $0<a<1$. The closed remainder is a disc with two marked zeros. On its unmarked part the vertical operator is $A$, and the Euler characteristic with compact supports is $-1$. Add the two stalks at the zeros, obtaining the first three terms of the first line. On the removed disc use $x=sG_d$ as base. Off $\infty$ the sheets give the regular cyclic representation for the parameter loop, keeping $x$ fixed. The region $|x|>a$ with $1,\infty$ removed has compact Euler characteristic $-1$; adding the stalks over 1 leaves one copy of the regular representation in minus Euler since $C-1$ has rank one. At the pole the stalk is $\ker(B^d-1)$ with parameter operator $B$ (loop positively in $s$, hence negatively in $1/x$). This proves the first formula. These counts can be made on a cell decomposition of the $x$-region; only the vertical action on each cell is counted, so horizontal monodromy does not have to be trivial globally.

Near $s=\infty$ remove two open discs at the zeros using $|x|<a'$ with $a'>1$. The closed annulus minus the pole has Euler characteristic $-1$, vertical operator $B^{-1}$, and the pole gives the indicated stalk. Over the two discs the degrees are $m,1$. Returning after $l$ turns on a sheet goes once around the corresponding zero and gives $\epsilon$, so the regular term is $R_{l,\epsilon}$; the central stalk has vertical operator $A^{-1}$. This gives the second formula. Near $s=1$ all variation is topologically trivial off a small disc about the collision, since that restriction extends across the parameter value. The kernel of restriction on $H^1$ is covered by compactly supported $H^1$ of the disc with the two $j_*$ stalks. Its dimension is one: the two local operators can both be taken to be $C$, the compact Euler characteristic is $\operatorname{rank}D-2$, $H^0_c=0$, and $H^2_c$ has dimension $\operatorname{rank}D-1$ by coinvariants. This proves the rank bound, including when $C$ is unipotent.

Apply (1) to the **signed quartic** triple of I with $d=5$, and the triple of II with $d=4$, with $\epsilon=1$ in both. In I the first three terms at zero retain the pairs $\pm3/14,\pm1/6$ and the regular term cancels the pole stalk. At infinity the central terms leave $\pm3/7$ and the two tails each contribute one 1. In II the central terms at zero leave $\pm1/21,\pm8/21$ minus a 1, and the pole adds a 1. At infinity just $\pm3/14,\pm5/14$ remain. The spectra at zero and inverse infinity are disjoint in each row. Consequently the bound at 1 is attained, and determinants make the operator a transvection. By the rank-one perturbation theorem ([Beukers–Heckman, §3](https://doi.org/10.1007/BF01393900), or [Fedorov, Propositions 2.1–2.4](https://arxiv.org/pdf/1505.01704#page=2)) the representations are irreducible at each embedding, unique with these data, and the two eigenvalues 1 at infinity in I form **one Jordan block of size two**. One can also see cyclicity directly: the $A$-span of the image of $C-1$ must be the whole space, since otherwise $A,B$ agree on a nonzero quotient; use the dual to exclude any proper invariant subspace. The same argument applies to $B$.

Write $W$ for this parabolic variation twisted by $(1)$. The compact image in IX.32a §1 is in the $H^3$ of a uniruled threefold, so this is an effective polarizable weight-one variation of rational rank twelve. It has a lattice (take the saturated intersection with the geometric lattice and then the $O$-span); clear denominators of the polarization. The variation and its Hodge action extend over any artificially deleted regular values, by the removable singularity theorem for the bounded period domain after trivializing the monodromy. By [Deligne, Théorie de Hodge II, (4.4.3)](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf) it is $R^1$ of an abelian scheme up to isogeny. This use of weight one is unconditional. The transvection and irreducibility ensure no finite-monodromy constituent, even after further finite pullback: invariants on a normal finite-index subgroup would give a finite constituent before pullback.

## 2. All signed pullbacks with one two-form and room for rank 21

Let $f:D'\to\mathbf P^1_s$ be any finite map from a connected smooth projective curve, of degree $n$, and $\chi$ any sign local system on an open of $D'$. Use $P(f,\chi)=H^1(D',j_*(f^*W\otimes\chi))$. The top Hodge computation will count the **whole** of this object. At the three real embeddings, indexed as in IX.26a, the top $F^1$ fractions at zero and infinity, and the parabolic degree of $\det F^1$, are as follows, all **in units of $1/42$**.

| row, embedding | zero $X$ | infinity $Y$ | $\delta$ |
|---|---|---|---:|
| I, 1 | 9,35 | 0,24 | 16 |
| I, 2 | 35,39 | 0,6 | 4 |
| I, 3 | 27,35 | 0,12 | 10 |
| II, 1 | 2,26 | 33,15 | 8 |
| II, 2 | 32,38 | 9,3 | 2 |
| II, 3 | 22,34 | 15,3 | 10 |

At 1 both fractions are zero. To reproduce the table use [Fedorov, Theorem 3 and Proposition 2.6](https://arxiv.org/pdf/1505.01704#page=7) on the sorted lists $\alpha,\beta$, where infinity has exponents $-\beta$. At zero take the top values of $\#(\alpha\le a)-\#(\beta\le a)$, and at infinity of $\#(\alpha<b')-\#(\beta<b')$, using $-b'$ for the resulting character. At $\beta=0$ in I the primitive of the block occurs once at the top. For example at the first embedding of I the lists in units of $1/42$ are $7,9,33,35$ and $0,0,18,24$. The local grades at zero are $-1,0,-1,0$ and at the distinct inverse-infinity exponents $0,18,24$ they are $0,0,-1$. The other two embeddings replace the pair represented by 9 by 3 and 15, and that represented by 18 by 6 and 12, respectively. In II the two positive representatives at zero are $(2,16),(4,10),(8,20)$, and at inverse infinity $(9,15),(3,9),(3,15)$.

For clarity the degree formula for any such weight-one factor $U$ of Hodge rank two without invariants or coinvariants on a genus-$g$ curve is
\[
 h^{2,0}(H^1(j_*U))=\deg F^1_{\rm up}(U)+2(g-1).\tag{2}
\]
Indeed the top graded de Rham complex for the middle extension is $[0\to K_{D'}\otimes F^1_{\rm up}]$: in [Dettweiler–Sabbah, (2.2.1)](https://arxiv.org/pdf/1209.4185) there are no derivatives from higher filtration terms at this grade. Strictness ([Saito, Theorems 1.3–1.4](https://arxiv.org/pdf/1605.00435)) and vanishing of $H^2(j_*U)$ give vanishing of $H^1$ of the displayed bundle; now use Riemann–Roch. The upper residues are in $(-1,0]$. With the positive-loop conventions a character $a/r$ gives the upper frame $u^{-a}$ times an eigenframe in the unipotent chart $t=u^r$. Thus upper degree equals parabolic degree plus the sum of fractions. This applies to the unipotent part as well: the canonical unipotent extension pulls back under power maps since the logarithm is simply multiplied by the ramification index, and its extended Hodge subbundles pull back by saturation. One can take a common unipotent cover also trivializing the sign to see that the parabolic degree scales by $n$. Compare `research/reviews/ix-twist-age-ref.md` §1. On the original line the rank of $P(\mathrm{id},1)$ over $E$ is $4+3+1-8=0$ in I and $4+4+1-8=1$ in II. In the latter each real one-space has type $(1,1)$. Formula (2) therefore gives original upper degree two, proving the last column by subtraction.

All $\delta$ are positive, so $g\ge1$ would give a nonzero $(2,0)$ contribution at every embedding. Assume $g=0$. Write $A',B'$ for the partitions over zero and infinity with a mark $u=0,1$ at each part $e$ for the sign $(-1)^u$. Let $j$ be the number of negative signs away from those two fibres, including over 1. For each row of data the answer is
\[
 h^{2,0}=\frac{n\delta+\sum_{(e,u)\in A'}\sum_{x\in X}[ex+21u]_{42}+\sum_{(e,u)\in B'}\sum_{y\in Y}[ey+21u]_{42}}{42}+j-2,\tag{3}
\]
with residues $0,\ldots,41$. If the sum of the three answers is one, $n\le7$ in I and $n\le12$ in II by the largest $\delta$.

To impose rank at least seven over $E$, subtract eight from the sum of local codimensions of invariants. At a part $(e,u)$ put $Z_a=[ae+21u]_{42}=0$ as a Boolean condition. The codimensions at zero, infinity in I are $4-2[Z_7]-2[Z_9]$, $4-[u=0]-2[Z_{18}]$; in II they are $4-4[Z_2]$, $4-4[Z_9]$ (the two pairs have identical vanishing conditions). The remaining contribution is at most $n+4j$, because each point above 1 contributes one unless marked, when it contributes four. The resulting list is

| row | $A'$ | $B'$ | $j$ | maximum rank |
|---|---|---|---:|---:|
| I | 5 | 4,1 | 0 | 7 |
| II | 4 | 3,1 | 0 | 8 |
| II | $-2,-1$ | 3 | 0 | 7 |

Here a minus sign denotes a mark. For reproducibility this is a complete finite certificate in Python notation; the bound used for the last column is attained away from collision.

```python
def parts(n, m):
    if not n:
        yield ()
    for a in range(1, min(n,m)+1):
        for t in parts(n-a, a):
            yield (a,) + t

def marked(p):
    if not p:
        yield ()
        return
    for tail in marked(p[1:]):
        for u in (0,1):
            if not tail or p[0] != tail[0][0] or u <= tail[0][1]:
                yield ((p[0],u),) + tail

def age(P,X):
    return sum((e*x+21*u)%42 for e,u in P for x in X)

for I,table in [(True,[((9,35),(0,24),16),((35,39),(0,6),4),((27,35),(0,12),10)]),
                (False,[((2,26),(33,15),8),((32,38),(9,3),2),((22,34),(15,3),10)])]:
    for n in range(1, 8 if I else 13):
        P=[A for p in parts(n,n) for A in marked(p)]
        for A in P:
            for B in P:
                h=[n*d+age(A,X)+age(B,Y)-84 for X,Y,d in table]
                j,r=divmod(42-sum(h),126)
                if r or j<0 or (j+sum(u for e,u in A+B))%2: continue
                if sorted(x+42*j for x in h)!=[0,0,42]: continue
                def z(a):
                    return (a*e+21*u)%42==0
                rank=n+4*j-8
                for e,u in A:
                    rank+=4-2*z(7)-2*z(9) if I else 4-4*z(2)
                for e,u in B:
                    rank+=4-(u==0)-2*z(18) if I else 4-4*z(9)
                if rank>=7: print(I,A,B,j,rank)
```

In each case the three distinct zero/pole points can be normalized by a Möbius transformation. The covers are respectively $s=t/G_5(z)$, $s=t/G_4(z)$ and $s=tG_3(z)$ with the indicated sign on the last one. The only extra critical value is $t$. At $t=1$ the rank drops by one; in II of degree four one must also remove a permanent old $E$-line of type $(1,1)$ pulled back from the original sphere (pullback followed by trace is the degree). Hence a simple rational rank-21 part does not occur at collision.

For the two reciprocal maps apply (1) to $W(1/x)$ with parameter $1/t$, thereby exchanging the endpoints. In I the resulting spectrum at $t=\infty$ is the pair $\pm3/7$ together with $R_{5,1}$, and at $t=0$ the original four zero exponents of $W$ together with $-1,\pm i$ as eigenvalues. This is exactly the signed quartic triple. In II the spectra are the four zero exponents of $W$ plus $R_{3,1}+R_{1,1}$ at zero, and the four infinity exponents plus $R_{4,1}$ at infinity. Subtract the old 1 at both ends. This gives the quartic triple of II. For the **signed cubic** the central contribution at zero is all four zero exponents of $W$, and the pole gives $R_{3,1}$. At infinity the central contribution is all four infinity exponents, the other terms $R_{2,-1}+R_{1,-1}=\{i,-i,-1\}$. This gives exactly II directly, with no old line. In all cases the rank-one bound at 1 and disjoint spectra on the rank-seven part give the reflection and rigidity. The identifications can be made over $E$ since the intertwining equations are linear over $E$. They are Hodge identifications by uniqueness of the irreducible complex polarized VHS up to shift and the real weight-two profiles (alternatively by the fixed-part argument of IX.26b). For the signed cubic the sign uses an actual quadratic cover of the $z$-line, or the abelian twist by $[-1]$. The calculation does not assert that rigidity alone gives any cycle between higher-dimensional varieties.

## 3. A weight-one integral obstruction

Use $R(a)=X^2+aX+1$. In the cyclic basis of the transvection image, the two characteristic polynomials $f,g$ of $A,B$ on $W$ are
\[
\begin{array}{c|cc}
 & f & g\\ \hline
\mathrm I & R(b)R(-1) &(X-1)^2R(-c)\\
\mathrm{II}&X^4+bX^3+(1+c)X^2+bX+1 &R(\theta)R(b).
\end{array}
\]
For a generator $v$ of $\mathrm{im}(C-1)$ the basis is $v,Av,A^2v,A^3v$. Write $Cx=x-\eta(x)v$. Then $\eta(v)=0$ and the coefficients of $X^{-i}$ in $g/f$ are $\eta(A^iv)$ for $i>0$, by the determinant lemma. This gives a stable $O$-lattice. At 2 the residue field is $k=\mathbf F_8$, encoded by bits $1,2,4$ for $1,\theta,\theta^2$, with $\theta^3=\theta^2+1$. The first column below gives $f$ leading first; the second gives the row of $\eta$.

| | $f\bmod 2$ | $\eta\bmod 2$ | word $D$ | $Dv$ |
|---|---|---|---|---|
| I | 1,5,4,5,1 | 0,2,3,5 | $A^4 C A^2 C$ | 1,0,3,3 |
| II | 1,4,6,4,1 | 0,2,6,1 | $A^6 C A C$ | 0,4,1,1 |

In both rows $D^{13}v=v$. For example the first coordinates of $D^iv$, $1\le i\le13$, are $1,3,0,3,1,1,7,3,7,7,3,7,1$ and $0,5,3,7,3,6,1,3,2,1,0,4,1$, respectively. These small identities follow by iterating $Cx=x+(\eta x,0,0,0)$ and $Ax=(x_3,x_0+f_3x_3,x_1+f_2x_3,x_2+f_1x_3)$ with the leading-first coefficients. Thus 13 divides the residual group order. Since $\operatorname{ord}_{13}(2)=12$, any element of order 13 in $\mathrm{GL}_{12}(\mathbf F_2)$ acts irreducibly.

For a cover of degree prime to 13 the index of the residual image divides the degree: first remove additional branch values so the map is a connected covering, then take the image in the finite group. Signs disappear in characteristic two. Hence the pulled-back representation on this lattice is still irreducible modulo two. Every stable $\mathbf Z_2$-lattice in the rational coefficient space is homothetic by a power of two to this one: scale into it with nonzero reduction and apply irreducibility and Nakayama. In particular **all** are $O_2$-stable.

A useful variant: on a tensor product with a finite rational local system $K$ of image order prime to 13 the action of $O_2$ is still integral on every stable lattice. In the kernel of the finite representation the residual coefficient image still has order divisible by 13. Choose a lift $g$ of an element of order 13 there. Its characteristic polynomial on the twelve-space is irreducible modulo two, so $\mathbf Z_2[g]$ is the ring of integers of the unramified degree-twelve field and its fraction field is the whole rational commutant of $g$. This contains $E_2$ and its integers contain $O_2$. On the tensor product $g$ acts trivially on the second slot, proving the claim. For example any finite rational representation of dimension below twelve has image order prime to 13 by the characteristic-zero cyclotomic degree.

### Why an integral coefficient action matters even without a section

Let a connected pencil on a Picard-one K3 of primitive square two be resolved by $Y\to S$, with $f_Y:Y\to\mathbf P^1$, fibre $F$, and let $J$ here denote the integral local system $R^1 f_{Y*}\mathbf Z_2$ on a nonempty affine smooth open $U$. Set $L$ equal to the span in $H^2(Y,\mathbf Z_2)$ of the components over the omitted points. The **free quotient** of $\operatorname{im}(H^1_c(U,J)\to H^1(U,J))$ is canonically
\[
 L^\perp/(\mathbf Q_2 F\cap H^2(Y,\mathbf Z_2)).\tag{4}
\]
Indeed the image of $H^2_c(Y_U)$ in $H^2(Y)$ is exactly $L^\perp$, by restriction to the compact boundary curves, whose degree-two cohomology is freely detected by the components. The restriction kernel to $Y_U$ is spanned by their fundamental classes by cohomology with supports. In compact Leray the only other degree-two term than $H^1_c(U,J)$ is $H^2_c(U,\mathbf Z_2)$, which maps to zero on the open; in ordinary Leray $H^1(U,J)$ injects with quotient the fibre-degree term. No differential affects those base-degree-one terms. This gives the claimed image description, since rationally $L\cap L^\perp$ is just the fibre line by the Hodge index theorem, and taking the free quotient saturates it. The rational pairing is the parabolic cup pairing with the fibre alternating form, up to the uniform Leray sign, by pairing compact lifts with ordinary restrictions. The rational identification is Hodge by the compact image description, or intermediate extension.

The transcendental lattice $T(S)_{\mathbf Z_2}$ is **saturated** in (4). For the primitive fibre direction write $F_0=k h-\sum m_i e_i$ in the pullback of $\mathrm{NS}(S)$ and total exceptional classes. Some $m_i$ is odd: otherwise $2k^2=\sum m_i^2$ forces $k$ even, contradicting primitivity. If an integral class lies in $T(S)_{\mathbf Q_2}+\mathbf Q_2 F_0$, its exceptional coordinates therefore force its coefficient of $F_0$ to be integral, and subtraction proves the assertion. This argument does not require a rational point on the generic fibre or even a primitive actual fibre class.

Suppose one of the signed pullbacks $W'$ contributes the two-form as a rational VHS summand of $J_{\mathbf Q}$ (using rational Betti coefficients before completion). Its parabolic cohomology then contains the simple $T(S)$ and has no other two-forms, so §2 applies. The complementary representation can be chosen orthogonal for the fibre polarization. If the complement has rank less than twelve, the decomposition is already integral at 2. Indeed for any invariant lattice the projection to $W'$ modulo its intersection with $W'$ is isomorphic to the corresponding projection/intersection quotient for the complement. A nonzero such finite quotient has a twelve-dimensional simple reduction on the $W'$ side by the preceding irreducibility, impossible on the smaller side. The same applies whenever the complement has no such residual constituent. Consequently $O_2$ acts integrally on the parabolic image, acting by zero on the complement. Rationally $T(S)$ is preserved, since the rest is Tate. Hence by saturation it acts integrally and unitally on $T(S)_{\mathbf Z_2}$. The adjoints on the cubic field on $T$ are trivial: the Hodge endomorphism field has degree dividing 21, has no nontrivial involution, and the adjoint is an involution on it. Thus $O_2$ acts also on the discriminant group of $T$, which has order two. A unital action of $O_2$ on $\mathbf Z/2$ is impossible since its residue field is $\mathbf F_8$.

This excludes the claimed pencils through genus eleven, and in all genera forces nontrivial dyadic gluing to a complement carrying the same residual constituent. It does not exclude a nonintegral compression through a higher cover of the surface or an arbitrary algebraic correspondence.

## 4. An actual algebraic comparison with the inverse abelian fibration

For the two original reciprocal covers, the rank-seven part is not just an abstract period calculation. Denote the threefolds in IX.32a by $Y_s$, their canonical compact images by $C_s$, and the abelian sixfolds by $A_s$, so that $W_s=C_s(1)=H^1(A_s)$. There are relative correspondences on a smaller parameter open inducing
\[
 H^3(Y_s)\xrightarrow{p_s} H^1(A_s)(-1)\xrightarrow{i_s} H^3(Y_s),
\]
with $i_s$ the given inclusion and $p_s$ its inverse there, zero on the canonical complement. Indeed all Hodge maps of these degrees are algebraic on very general fibres: use the curve splitting of the uniruled threefold in IX.32a §1, and the degree-one abelian isogeny equivalence and divisor theorem. The required twists are implemented by these splittings, and a closed multisection and normalized trace spread both specified maps, exactly as there.

Let $\mathcal A_t$ be a smooth projective compactification of the pullback $s=t/G_d(z)$ of the abelian scheme. Use $Z_t,\Gamma_t$ of IX.32a, with $x=tG_d(w)/G_d(z)$. Close the two relative cycles over $z$ to correspondences $P_t,I_t$ between $Z_t$ and $\mathcal A_t$; they shift degree by $-2,+2$. Then
\[
 P_t\Gamma_t:H^2_{\rm prim}(X_t)\longrightarrow H^2(\mathcal A_t),\qquad
 -{}^t\Gamma_t I_t:H^2(\mathcal A_t)\longrightarrow H^2_{\rm prim}(X_t)
\]
are split on the first space, with primitive projection understood. In fact $I_tP_t\Gamma_t=\Gamma_t$ on the primitive part: on the affine $z$-open this follows from the relative-compact-support calculation of IX.32a §3, since the coefficient of $\Gamma_t$ is in $C_s$. The difference on $Z_t$ has finite-monodromy image by IX.32a §4 and is zero. Now ${}^t\Gamma_t\Gamma_t=-1$. This also intertwines $E$ with the abelian coefficient action on the open, by the same calculation. Rationally the varying image restricts to the parabolic part: it lies in the $H^1$ Leray term and extends over the compactification, so is in the weight-two image there (equivalently use the full-support term of the decomposition theorem over the curve). It has no old constant projection by monodromy. The rank count of §2 therefore identifies it with the rank-seven part. All compact constructions here are over a nonempty parameter open as in IX.32a. This supplies actual cycles; it makes no integral assertion about splitting a principal Jacobian lattice.

Take these closures over the base curve, unchanged over the given smooth open. In degree two the boundary kernel is generated by divisor classes; it cannot carry an image of the infinite irreducible moving constituent. The [cubic resolvent argument](../reviews/ix-hyper-model-ref.md) extends this algebraic splitting to the signed cubic.

## 5. Forcing a second ample polarization on the quartic itself

Fix a local marking of either quartic curve on the open of §4. In $V=h^\perp$, $h^2=4$, the root lattice $N=O^7$ of IX.26b is contained in the quartic integral lattice (its trace norms are even), and at 17 it is the whole primitive lattice. There are two orthogonal $\Phi$-vectors $e,e'$ of norm $-2$ in an $O$-basis of $N$: use $e_0,A^2 e_0$ in I, $e_0,B^2 e_0$ in II. The zero pairings are the second positive-index terms in the $A$-row of I and the $B$-row of II in IX.32c §§4–5; the $B$-basis is triangular with unit diagonal up to signs.

On this plane take the rotation $R(u)$ given by cosine and sine
\[
 \frac{1-u^4}{1+u^4},\qquad \frac{2u^2}{1+u^4},
\]
identity on the orthogonal space, sending $e$ to cosine times $e$ plus sine times $e'$. Take $u=a/b'$ in lowest terms with $a$ even, $b'$ odd, $17\mid a$ and $17\nmid b'$. These parameters are real dense. Every conjugate $g R(u)g^{-1}$ by the original monodromy preserves the lattice at 17 and has denominators dividing $a^4+(b')^4$ on $N$. Indeed the factors of two in sine and cosine minus one cancel the denominators in the two plane projections. Every prime of this odd denominator is $1\bmod 8$, by the order of $a/b'$ modulo it. These assertions use only $gN=N$.

Let $P$ be any word in those conjugated rotations and put
\[
 v=P R(2)e,\qquad R(2)e=(-15e+8e')/17.
\]
Then $\Phi(v,v)=-2$, $Dv\in N$ for an odd $D$ all of whose prime divisors are $1\bmod8$, and
\[
 E_{17}v\cap N_{17}=17O_{17}v.\tag{5}
\]
Indeed $D$ can be taken to be 17 times the product of the denominators above. The prime 17 is inert in $E$ ($17\equiv3\bmod7$), and $17v$ is primitive over $O_{17}$ because it is so before applying $P$.

Assume for the moment a quartic period is perpendicular to $v$ and that the **only** primitive rational algebraic space is $Ev$. The latter is forced to be algebraic once $v$ is, since the period is in just the active embedding. I claim this surface admits an ample class of square two. First choose $m>0$ odd with
\[
 2m^2\equiv1\pmod{(7D)^2}.
\]
This is possible by the quadratic character of 2 at 7 and at primes $1\bmod8$, Hensel lifting and the Chinese remainder theorem. Increase $m$ in its progression as necessary. The positive integer $(2m^2-1)/(7D)^2$ is $1\bmod8$, hence is a sum of three integral squares by [Legendre's three-square theorem](https://isa-afp.org/entries/Three_Squares.html). The lattice $(O,\operatorname{Tr}(x^2))$ embeds as an index-seven sublattice of standard $\mathbf Z^3$: in the basis $\theta,b,c$ the matrix has diagonal 5 and off-diagonal $-2$, realized by cyclic permutations of $(2,-1,0)$. This is an integral basis by the displayed expressions in $1,\theta,\theta^2$. Its image contains $7\mathbf Z^3$. Consequently there exists $\alpha\in DO$ with $\operatorname{Tr}(\alpha^2)=2m^2-1$. Now
\[
 H=m h+\alpha v\in\mathrm{NS}(X),\qquad H^2=4m^2-2\operatorname{Tr}(\alpha^2)=2.
\]
It is primitive and in the positive cone. There is **no root perpendicular to $H$**: at 17 the lattice splits off $h$ since $h^2$ is a unit. Every algebraic vector has the form $l h+\beta v$ with $l\in\mathbf Z_{17},\ \beta\in17O_{17}$ by (5). Its perpendicularity to $H$ forces $l\equiv0\bmod17$ since $m$ is a unit. Its norm cannot be $-2$ modulo 17.

The Weyl group therefore moves $H$ into the ample chamber. Denote the resulting class by $h'$. It is base point free: the nonfree case for big nef line bundles is $m'E+C$ with $E$ elliptic, $C$ a smooth rational curve, $m'\ge2$; square two gives $m'=2$ and $E.C=1$, contradicting ampleness. The resulting finite degree-two map to $\mathbf P^2$ is a smooth double plane, branched along a smooth sextic, by the double-cover formula. See [Huybrechts, *Lectures on K3 surfaces*, Ch. 8 Proposition 2.6 and Corollary 2.11; Ch. 2 Corollary 3.15 and Remark 2.4](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). The role of (5) is to exclude contracted roots; representing two rationally would not suffice.

## 6. Getting the **exact** Picard jump with the prescribed denominators

This step uses a recent theorem as a reference, not a new proof of the arithmetic counting theorem. I give details because bare density of the Noether–Lefschetz locus does not control extra classes, and density with arbitrary Hecke translates does not impose (5).

Pass to a fine cover and take the Kuga–Satake period map to a Siegel variety $\mathcal A_g(N_0)$ of principal level $N_0\ge3$. We use only the Shimura construction, **not** algebraicity of the Kuga–Satake correspondence. The period curve is algebraic over a number field: the isolation argument of IX.26b §4, final paragraph, applies verbatim to the signed quartic lattices (same three punctures, finite inertia and commutant on all finite covers). Explicitly the compactified level curve is a Belyi curve, the period map extends to the interior, and a connected deformation in the Hom scheme identifies the local systems by homotopy. The flat Hom space is then $E$ and a weight-zero Hodge structure by fixed part. Use the original action of $E$ on the source by precomposition. Its real eigenlines are of type $(0,0)$, so the parallel identification preserves the periods, proving isolation. The level quotient is defined over a number field. The spin lift and passage to Siegel level are algebraic over a number field after finite cover; see [Madapusi Pera, §§3.1–3.4, §4](https://arxiv.org/pdf/1301.6326) and compare [Baldi et al., Corollary 8.6](https://arxiv.org/pdf/2612.07478v1#page=36). One may take a rational symplectic basis for the spin representation and shrink the level to preserve the resulting principal lattice.

Use the full Clifford realization; after a fixed finite extension the data of the image curve and fixed special subvarieties are defined over a common number field, by the descent just given and the canonical models of Shimura subdata. See [Madapusi Pera, §§3.1–3.4](https://arxiv.org/pdf/1301.6326). Let $\mathcal V$ be the irreducible image curve (take its closure in the Siegel variety). Its smallest special subvariety $\mathcal S$ has group $G$ the inverse image of $\operatorname{Res}_{E/\mathbf Q}\mathrm{SO}(V,\Phi)$ in $\mathrm{GSpin}(q_1)$ in the faithful Clifford realization, and domain the active five-dimensional type-IV domain. Indeed the very general Hodge group on the primitive space is the displayed special orthogonal group by [Zarhin's theorem, Huybrechts Ch. 3 Theorem 3.9](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=55) and IX.26a–b. The Mumford–Tate group on the spin side projects onto it on the weight-zero primitive representation, and contains the central scalars by the weight. The adjoint group is $\mathbf Q$-simple. Let $\mathcal Z$ be the special subvariety for the subgroup fixing $Ee$ pointwise in the primitive representation. Its domain is the four-dimensional subdomain perpendicular to $e$; this is a Shimura subdatum since it is the analogous spin preimage for the orthogonal complement and contains the defining Hodge morphisms there. The generic period there has precisely $Ee$ as primitive algebraic part and endomorphism field $E$ on its complement: additional rational hyperplanes are proper, and any rational endomorphism preserving all lines in an open of the active quadric is scalar on the active summand by irreducibility of the quadric and its linear span. Rational conjugation then gives exactly $E$ on the three summands. This also verifies the generic group description for the subdatum.

In the notation of [Baldi et al., §§3, 6–7](https://arxiv.org/pdf/2612.07478v1), $\dim\mathcal V+\dim\mathcal Z=\dim\mathcal S$, and the anomalous locus on the curve is empty: a positive-dimensional subvariety would be the curve itself, whose weakly special closure is $\mathcal S$ by the simple-adjoint hypothesis. Their Theorem 6.1 bounds the number of **distinct** atypical intersection points with Hecke degree at most $L$ by $O_\eta(L^\eta)$ for every $\eta>0$. Here atypical means that the smallest special subvariety of the point has dimension strictly below four. In particular any extra primitive rational algebraic class outside the indicated $E$-line makes a point atypical: at the chosen lift the period lies in a further proper hyperplane of that four-dimensional domain. The same holds for any extra endomorphism on its transcendental complement: extend by zero on the algebraic part and use the quadric-span argument above. In both cases the corresponding Hodge tensors are preserved by the Mumford–Tate group at the point, so its domain is strictly smaller. These statements are on the chosen lift; no injectivity of the global map from the orthogonal quotient to the Siegel variety is required.

It remains to produce polynomially many **distinct intersections of the restricted kind** in an arbitrary small parameter open. Work in a marked disc where the period derivative is nonzero and the map to the Siegel variety locally one-to-one, inside that open. Write $\omega(t)$ for a holomorphic period lift. At a chosen interior point $t_0$ take an active real vector $w$ of norm $-2$ perpendicular to the period with $\Phi(w,\omega'(t_0))\ne0$. Such a vector exists because the derivative modulo the period line is nonzero in the complexification of the negative orthogonal space to the real period plane. The equation $\Phi(w,\omega(t))=0$ persists uniquely near $t_0$ under small perturbations of $w$ by the implicit function theorem.

The vectors $P R(2)e$ allowed in §5 are dense on the active norm-$-2$ locus. To see this, the infinitesimal rotation in $e,e'$ and its conjugates by monodromy span $\mathfrak{so}(2,5)$: the span is invariant under the Zariski closure, which contains $\mathrm{SO}$ by IX.26a, and the adjoint Lie algebra is simple. The continuous rotations generate the connected group since a product map using a basis of infinitesimal generators has surjective differential. The allowed rational parameters are dense on each rotation arc and powers give the entire circle in the closure. The connected group acts transitively on this negative norm locus. This proves the assertion without imposing arbitrary denominator conditions on a general rational parametrization of the group.

Choose such an allowed $v$ near $w$ and the resulting transverse period. There is a conjugated infinitesimal rotation $J$ with $\Phi(Jv,\omega)\ne0$, since these infinitesimal vectors span the tangent space to the norm locus. Prepend the corresponding conjugated $R(u)$ to $P$. The intersection parameter depends analytically on $u$ and is nonconstant (its first varying term at zero is of degree two). On a small real interval it is injective. Choose $u_k=u_*+34/(34k+1)$ in that interval for all large $k$, with $u_*$ an allowed interior parameter. These are allowed and of height $O(k)$, and the resulting period points are distinct.

Each word gives an element of $G(\mathbf Q)_+$ with matrix height polynomial in $k$, in a relatively compact real set. Here is an explicit lift, to avoid a rational lifting assumption: a rotation on $e,e'$ is the product of the $E$-reflections in $e+u^2e'$ and $e$ in that order. Each $E$-reflection is the product of three rational reflections in a fixed trace-orthogonal rational basis of $E$ times the indicated vector, since its $\Phi$-norm is rational. The same construction works on the monodromy-conjugated pairs. The six Clifford vectors multiply to a rational even spin similitude inducing that rotation. This expression has polynomial height for our fixed word and rational parameters, is invertible on a neighborhood of the real interval, and its image preserves the period component. The degree is that of the ambient Siegel Hecke graph, not the intrinsic degree of a hyperplane in the orthogonal quotient. By [Baldi et al., Lemma 7.7](https://arxiv.org/pdf/2612.07478v1#page=33) the Hecke degrees are $O(k^a)$ for some fixed $a>0$. Each chosen point lies in the corresponding Hecke translate of $\mathcal Z$, by construction of its lift. Among the first $K$ such points only $O_\eta(K^{a\eta})$ can be atypical, by Theorem 6.1. Choose $a\eta<1$. Thus every initial parameter open contains points of the required kind with **exactly** $Ev$ as primitive algebraic space and $\operatorname{End}_{\rm HS}T=E$. In particular $\rho=4$ and the argument of §5 produces a second ample polarization on the actual surface. The use of the subpolynomial upper bound rather than only their unrestricted density conclusion is essential to maintain the local condition at 17.

## 7. The degree-two primitive action and its period model

At these specializations the original correspondence of IX.32a–c acts on all of $h^\perp$. Its restriction to $T$ is obtained algebraically by removing divisor components; the extra algebraic part has rank three. The $E$-form on $T$ is
\[
 U\simeq\langle\theta,\theta,-1,-1,-1,-2\rangle_E.
\]
Indeed $\Phi\simeq\langle\theta,\theta,-1,-1,-1,-1,-1\rangle$ by IX.26a, and removing a line of norm $-2$ can be done by taking the sum of the last two unit negative vectors, by Witt extension. **This six-space**, unlike the seven-space, is $E$-isometric to twice itself. On the equal pairs use $(x,y)\mapsto((x+y)/2,(x-y)/2)$ into the doubled form; on $(-1,-2)$ use $(x,y)\mapsto(y,x/2)$.

The rational primitive space of $h'$ is isometric to $(V,q_2)$ by IX.26b §5 and Witt extension for a vector of square two. By the preceding six-space isometry the orthogonal complement of $T$ there is rationally isometric to $\operatorname{Tr}\langle-4\rangle_E$, by cancellation. Transport the $E$-action to this algebraic three-space by that isometry. Together with the original action on $T$ it is self-adjoint and has the required rational model on **all** of $(h')^\perp$. Every map between the algebraic spaces is realized by divisor products. Thus the splitting of §4 transports to the degree-two primitive space by using identity on $T$ and an $E$-linear identification of the two algebraic three-spaces, with inverse obtained the same way. It is a splitting by rational cycles, not an isometry of the two polarized rank-21 Hodge structures. The usual Künneth argument gives rational HC for the square at these fibres.

One consequence is analytic density of rank-18 transcendental examples with these cycles in the marked $q_2$ five-domain on the ample locus, not just Picard jumps of smaller transcendental rank. Indeed move one such marked period by $\mathrm{SO}(\Phi)(E)$, dense in the active connected group by the rational Cayley chart. At points away from the locally finite root walls use the marked degree-two period theorem as in IX.26b §3. The rational isometries of the transcendental spaces extend to the full K3 lattices over $\mathbf Q$ by Witt extension and are Hodge, so [Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852) transports the action, with divisor corrections. One can likewise move inside its four-dimensional $E$-hyperplane using the special orthogonal group of the six-space. These are countable sets of points, not a family carrying a common cycle.

**Remaining gap.** For the signed inverse covers the weight-one Tate twist and the compact diagonal recover the quartic action, and the arithmetic construction gives genuine double-plane fibres precisely after a Picard jump. The identification of the rational quadratic model in §7 moves the marked period on the six-space; it is not a Hodge similitude of multiplier two realized by a cycle on the original curve. On the Picard-one locus a second polarization on that quartic is impossible, and the mod-two obstruction rules out the direct small-genus pencil descent just described. I do not have a geometric descent giving the algebraic action at transcendental rank 21 in degree two. The signed-cover exhaustion does not apply to an arbitrary summand of a larger parabolic space with additional holomorphic two-forms.
