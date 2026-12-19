# Rank-seven orthogonal rigidity: census and higher-point review

**Verdict.** The four higher-point shapes and the exclusions in `ix-linear-high.md` and `ix-orth-four.md` stand. The proposed filters give **14 triples**, or **13 if the hypergeometric triple is counted separately**. There is no additional untreated triple. In fact the first two numerical conditions already give $m\le5$. Below I give a hand enumeration, an independent real-linear-algebra check of the higher-point signature obstructions (without middle convolution), and a check of the convolution, descent and finite-cover claims.

## 1. The census

Assume absolute irreducibility and semisimple local monodromy with the indicated reciprocal spectra. A definite place suffices for the local compact descriptions. In odd rank the twist $M_i\mapsto (\det M_i)M_i$ is a product-one character twist; omit all resulting identities. This changes neither invariant subspaces nor the adjoint problem. There must be at least three remaining points: two inverse matrices preserve an eigenline over $\mathbf C$.

For clarity, the elementary rank inequality used throughout is the following. If $g_1\cdots g_m=1$ on an $n$-space $W$, use
\[
 W\longrightarrow\bigoplus_i(1-g_i)W\longrightarrow W,
 \quad x\mapsto((1-g_i)x)_i,\qquad (y_i)\mapsto\sum_i g_1\cdots g_{i-1}y_i.
\]
The composite vanishes, the first kernel is $W^G$, and the annihilator of the second image is $(W^*)^G$ (test the summands successively). Thus
\[
 \sum_i\dim\ker(1-g_i)\le n(m-2)+\dim W^G+\dim(W^*)^G. \tag{1}
\]
This proves the needed [Scott inequality](https://doi.org/10.2307/1970920), including for twists by **any** scalars of product one. On the original space and all such twists both last terms vanish. Taking the scalars to be signs gives the even-minus-word test. On $\operatorname{End}$ the last terms are both one. On $\mathfrak{so}$ both are zero by Schur and trace duality; equality there is the adjoint rigidity hypothesis, not a consequence of irreducibility alone.

Write a label as $k$ followed by the decreasing partition $(t_j)$ of nonreal-pair multiplicities. Put $p=\sum_j t_j$, $s=2k$, $r=7-2k-2p$, $M=\max(r,s,t_j)$. The local skew centralizer has dimension
\[
 z=\binom r2+\binom s2+\sum_j t_j^2,
\]
since each nonreal isotypic block contributes $\mathfrak u(t_j)$ at a definite place. The linear centralizer has dimension $2z+r+s$. Accordingly $\sum z=21(m-2)$ and (1) on $\operatorname{End}$ give $\sum(r+s)\le7(m-2)+2$, or $\sum p\ge6$. Also $\sum M_i-\min_i M_i\le7(m-2)$: otherwise largest eigenspaces for all but one matrix have nonzero intersection, and the omitted matrix also preserves each line therein by the product relation. This is **not** a pairwise test at more than three points.

Set $e=(15-z)/2$. The entire local table is below; each entry is `label: (p,M)`.

| $e$ | classes |
|---:|---|
| 0 | `3: (0,6)` |
| 2 | `1: (0,5)`; `01: (1,5)` |
| 3 | `2: (0,4)`; `03: (3,3)` |
| 4 | `21: (1,4)`; `02: (2,3)` |
| 5 | `11: (1,3)`; `011: (2,3)`; `12: (2,2)`; `021: (3,2)` |
| 6 | `111: (2,2)`; `0111: (3,1)` |

The identity is omitted; the table comes from $0\le k\le3$, $0\le p\le3-k$. In particular $p\le e$, hence
\[
 6\le\sum p\le\sum e=21-3m.
\]
The adjoint condition alone gives $m\le7$; the linear bound improves it to five. At five every class must have $p=e$, leaving just `03,03,3,3,3`.

At four the partitions of 9 using four table entries are `6300, 5400, 5220, 4320, 3330, 3222`. Imposing $\sum p\ge6$ gives respectively `0111,03,3,3`; none; none; `02,03,01,3`; `03,03,03,3` or `03,03,2,3`; and `03,01,01,01`. The first and last have omitted-point maximum 15, too large. Here are all higher survivors; the last column maximizes $\sum r_i$ or $s_i$ according to an even-minus word.

| labels | linear index $\sum(r+s)-7(m-2)$ | omitted-point maximum | even maximum |
|---|---:|---:|---:|
| `01,02,03,3` | 2 | 14 | 14 |
| `03,03,2,3` | 2 | 13 | 12 |
| `03,03,03,3` | −4 | 12 | 8 |
| `03,03,3,3,3` | 2 | 21 | 19 |

At three the partitions of 12 are `660, 642, 633, 552, 543, 444`, contributing respectively $1,1,3,4,7,1$ rows after $\sum p\ge6$. Delete `01,02,0111` and `01,011,021` by omitted-point maximum 8, then `02,02,02` by the all-plus sum 9. To check the sign test directly, start with $\sum\max(r_i,s_i)$; if an odd number of maxima use $s_i$, subtract $\min_i|r_i-s_i|$. The resulting list, grouped solely to reconcile the counts with the existing work, is:

| grouping | triples |
|---|---|
| hypergeometric | `0111,0111,3` |
| six other linear rows | `1,021,021`; `2,03,0111`; `01,12,021`; `21,011,03`; `21,12,03`; `11,02,03` |
| five other orthogonal rows | `01,021,021`; `02,011,03`; `02,03,021`; `02,03,12`; `03,021,21` |
| two repeated-rotation rows | `03,03,0111`; `03,03,111` |

These are the groups in `ix-hyper-params.md`, `ix-orth-other.md`, and `ix-complex-pairs.md`; no reassessment of their classifications is involved. In particular the hypergeometric row satisfies the stated tests: $\sum z=3+3+15=21$, $\sum(r+s)=9$, omitted maximum 7 and even maximum 7. An independent multiset enumeration gave the following successive counts:

| $m$ | adjoint | then linear | then omitted point | then even signs |
|---:|---:|---:|---:|---:|
| 3 | 57 | 17 | 15 | 14 |
| 4 | 44 | 5 | 3 | 3 |
| 5 | 13 | 1 | 1 | 1 |
| 6 | 2 | 0 | 0 | 0 |
| 7 | 1 | 0 | 0 | 0 |

## 2. Two short definite-place exclusions

Write $z_x=\exp(2\pi i x)$ and $c_x=\cos(2\pi x)$, with pair angles in $(0,1/2)$. Order the classes by product-preserving braid moves, which preserve the generated group. In `03,03,2,3` and `03,03,3,3,3` let $A,B$ be the first two rotations of angles $a,b$. The common minus space of the remaining factors has dimension at least $4+6-7=3$ or $18-14=4$, respectively. There $AB$ acts by $\varepsilon=+1$ or $-1$, respectively. At a definite place choose a nonzero vector $x$ in that space perpendicular to both rotation axes. Since $Bx=\varepsilon A^{-1}x$, pairing with $x$ gives $c_b=\varepsilon c_a$.

In the first case $a=b$, so the eigenvalues $z_a,z_{-b},-1,-1$ have product one; twisting by their inverses violates (1), since $3+3+4+6=16>14$. In the second case $a+b=1/2$; now use $z_a,z_b,-1,-1,-1$, giving $24>21$. This checks B and C of `ix-linear-high.md` without convolution or angle rationality.

## 3. The merged product and `03,03,03,3`

For both remaining rows write $ABCD=1$, $C,D$ of shape `03,3`, and $H=AB=DC^{-1}$. At the definite place let $p,w$ be unit axes of $C,D$, let $c$ be the angle of $C$, and put $u=1/2-c$. If the axes agree then $H$ fixes their axis and has just the triple pair of angle $u$ on its perpendicular. Its skew centralizer commutes with $C,D$. In the four-rotation problem of `ix-orth-four.md` the bound (1) for $A,B,H^{-1}$ on skew operators gives $2z(A,B)\ge9+9+9-21=6$, a contradiction to irreducibility. When $A,B$ are `01,02`, their fixed spaces meet in a line fixed by $H$, also giving reducibility in this coincident-axis case.

Otherwise let $y=w-(w,p)p$ and write $C=c_c I+\sin(2\pi c)J_C$ on $p^\perp$. The three-space $R=\langle p,y,J_C y\rangle$ and its orthogonal complement $U$ are $C,D$-stable. On $U$, $D=-I$, $H=-C^{-1}$; on $R$, $H$ has determinant one and trace $2(1-c_c)(w,p)^2-1$. Consequently $R=L\perp T$ with $L$ the fixed line and $T$ a rotation plane of angle $t$ satisfying
\[
 c_t=(1-c_c)(w,p)^2-1<-c_c=c_u,\qquad u<t\le1/2. \tag{2}
\]
This includes $T$ negated when the axes are perpendicular. The skew centralizer of $H$ is $\mathfrak u(2)_U\oplus\mathfrak{so}(T)$ of dimension five; the first summand commutes with $C,D$. For either row $z(A)+z(B)=18$, so $2z(A,B)\ge18+5-21=2$. If the common skew centralizer is zero, restriction to $T$ injects the simultaneous skew centralizer of $A,B$ into $\mathfrak{so}(T)$. It must therefore be a line generated by $X$, nonzero on $T$.

For `03,03,03,3`, $X$ kills the axes of $A,B$ by skewness. On $S_X=\operatorname{im}X$ of dimension $2k$, each of $A,B$ has skew centralizer of dimension $k^2$, and $H$ has dimension $1+(k-1)^2\ge k$ since $T\subset S_X$. Thus (1) on $\mathfrak{so}(S_X)$ gives $2z(A|_{S_X},B|_{S_X})\ge2k$. Extension by zero forces $k=1$, hence $S_X=T$. On the complementary five-space the three individual dimensions are $4,4,4$; (1) gives a nonzero simultaneous skew operator there, contradicting the injection. This confirms the stronger common-centralizer conclusion of `ix-orth-four.md`, including both possible degeneracies. A nonzero skew operator in odd Euclidean dimension has a proper nonzero kernel.

## 4. Independent signature check for `01,02,03,3`

Continue with $A,B$ of shapes `01,02` and angles $a,b$. Their fixed spaces meet in exactly $L$ by (2). Set $S=L^\perp=U\perp T$. The same one-dimensional skew centralizer now produces a complex structure on $S$.

Indeed $K=\ker X\cap S$ lies in $U$, is $A,B$-invariant and has dimension 0, 2 or 4. In dimension two the restrictions of $A,B$ are plane rotations (neither has eigenvalue $-1$), so a nonzero skew operator on $K$ extends by zero, contrary to the injection. In dimension four $K=U$ and the skew centralizer dimensions there for $A,B,H$ are at least $2,2,4$, whose sum exceeds six. Again (1) contradicts injectivity. Thus $X$ is invertible on $S$. If $X^2=-dI$ on $T$, the skew operator $X(X^2+dI)$ commutes with $A,B$ and vanishes on $T$, so $X^2=-dI$ on $S$. Here $d>0$.

Use $J=X/\sqrt d$ to regard $S$ as a unitary three-space, reversing $J$ if necessary so $A$ acts by $z_a$ on its moving complex line and by one on a hyperplane. Neither $B$ nor $H$ has a repeated **complex** eigenvalue: a repeated eigenspace would meet that hyperplane in a complex line invariant under both $A,B$. Multiplication by $i$ there, extended by zero, would be a rank-two skew operator in the line generated by the rank-six $X$. Hence $B$ has spectrum $1,z_b,\bar z_b$ and $H|_U$ has $z_u,\bar z_u$. The complex determinant gives $H|_T=z_a$, so $t=a$.

Write $h$ for the Hermitian form, $P$ for orthogonal projection on the moving line of $A$ spanned by $v$, and $v_j$ for the projection of $v$ to the $j$-eigenline of $H$. With $f,g$ the characteristic polynomials of $H,B$ on the complex three-space, the rank-one determinant identity for $B=(I+(\bar z_a-1)P)H$ gives
\[
 \frac{g(Z)}{f(Z)}=1+(1-\bar z_a)\sum_{j=z_a,z_u,\bar z_u}\frac{j\,p_j}{Z-j},
 \qquad p_j=\frac{h(v_j,v_j)}{h(v,v)}.
 \tag{3}
\]
At the definite place no $v_j$ vanishes, or that eigenline would be fixed by $A$ and invariant under $B$. Thus $0<p_{z_a}<1$. Taking the residue at $z_a$ gives
\[
 0<\frac{c_a-c_b}{c_a-c_u}<1.
\]
Since $a=t>u$, this proves the strict order $0<u<b<a<1/2$ independently, including exclusion of the walls.

For the cubic classification, the pair traces lie in the field by subtracting the fixed trace and dividing by the multiplicity. Finite order gives $\varphi(n)/2=1$ or 3, hence $n=3,4,6$ or $7,9,14,18$. The two possible nonrational fields are distinct since the conductors 7 and 9 are coprime. I enumerated the two definite inequalities in integer units of $1/252$: use the constant triples $42,63,84$ (each repeated in all three coordinates) together with all cyclic shifts of $(36,72,108)$ or $(28,56,112)$ and their entrywise complements in 126. For each of $a,b,c$ choose a triple from the same list and impose $126-c_i<b_i<a_i$ for $i=2,3$. The first-coordinate triples are exactly
\[
 (84,63,84),\ (84,63,V),\ (V,63,84),\ (V,63,V),
 \qquad V=36\text{ or }14
\]
respectively. The rational row is compact at all embeddings by linear rigidity (see below). Every other row satisfies $a<u$ at the remaining place.

To use (3) there, take the invariant symmetric form $Q$ and the generator $X$ over the cubic field: both are obtained by linear equations, and $L,U,T$ are defined by the factors of the minimal polynomial of $H$ with pair traces $2c_u,2c_a$. The scalar $d$ is positive at every real embedding: $X$ preserves the moving plane of $A$ and is invertible there, and $Q$ on that plane is definite up to sign because it is nondegenerate and invariant under a nonreal plane rotation. The complex three-space calculation transports by taking the $\sqrt{-d}$-eigenspace of $X$ over the quadratic extension. The displayed characteristic polynomials transport with it, up to simultaneous conjugation; choose the sign giving $z_a$ on the moving line. In real terms $J$ is still an orthogonal complex structure and $h$ has real part $Q|_S$, now possibly indefinite. The three simple unit-modulus eigenspaces of $H$ are mutually orthogonal and nondegenerate, as is the moving line of $A$.

At this active place multiply the residues in (3) at $z_u,\bar z_u$ to obtain
\[
 p_{z_u}p_{\bar z_u}=
 \frac{|g(z_u)|^2}{-8\sin^2(\pi a)(c_a-c_u)|z_u-\bar z_u|^2}<0.
\]
Here $a<u$ and $b\ne u$. Thus $U$ has real signature $(2,2)$. Also (2), written homogeneously for arbitrary nonzero axis vectors $p,w$, transports as
\[
 \frac{Q(p,w)^2}{Q(p,p)Q(w,w)}=\frac{1+c_a}{1-c_c}>1.
\]
The axes lie in $R=L\perp T$, have nonzero norms, and their Gram determinant is negative. Thus $R$ is indefinite, and the total unordered signature is **$\{3,4\}$**, not $\{2,5\}$. No spectral theorem for an indefinite skew operator was assumed here.

## 5. Convolution and arithmetic checks on `ix-linear-high.md`

I checked the source conventions in Dettweiler–Sabbah, [§§1.1–1.4](https://arxiv.org/html/1209.4185v3#S1.SS1), [§§2.2–2.3](https://arxiv.org/html/1209.4185v3#S2.SS2) and [Theorem 3.1.2](https://arxiv.org/html/1209.4185v3#S3.SS1.E2); the [published erratum, p. 427](https://ems.press/content/serial-article-files/41321) expressly leaves that theorem unchanged. With exponent $x$ the residue is $\{-x\}$, and the parameter $l$ has residue $1-l$. For a nonzero finite exponent the output residue lies in $(1-l,1)$ exactly for $x+l>1$, giving the grade increase. Equality produces a size-two block at one, by the finite vanishing/nearby conversion, not a semisimple zero. The sum of nearby dimensions in each grade is its generic Hodge number even with resonance. The scalar infinity hypothesis is met **after twisting**, and the rank-one starting character for inversion is nontrivial at three finite points after the correction is undone. All convolution outputs have positive rank.

For a grade-zero unitary input the degree is minus the residue sum $S$ including infinity. Formula (2.3.5*) gives $(S-n,n+N-S)$. I obtain $(n,N,S)=(7,5,9)$ for B and $(7,4,5)$ or $(7,4,12)$ for C off the zero-parameter wall. The wall in C violates (1). For A the two successive values are $(7,4,7)$ and $(4,2,6)$ after shifting the single grade. The outputs are unitary, so the resonant walls really are excluded. The descending ranks $7,4,2,1$ and final exponents $(1/2+a,0,b-a,1/2-b)$ check by removing the selected spectra, translating the others and filling to rank before the last correction.

I recomputed the inverse Hodge data in units of $1/252$ on all six rows at all three places and on the rational row. As a separate check on the parabolic-degree bookkeeping, I used ordinary degrees throughout: for a twist of residues $\beta_i$ including infinity, add to $\delta_p$ the quantity
\[
 -h_p\sum_i\beta_i+\sum_i\sum_{x\text{ in grade }p\text{ at }i}\lfloor\{-x\}+\beta_i\rfloor
\]
by Proposition 2.3.2. At convolution use $h'_p=\delta_{p-1}-\delta_p-h_p+f_{p-1}$ and $\delta'_p=\delta_p+h_p-g_{p-1}$, with $f$ counting finite nonzero exponents and $g$ counting strict carries. Fill the missing local grade dimensions at eigenvalue one and give infinity the inverse scalar. This recovers all entries of the report's degree/count table and the original four spectra. The rank $2,4,7$ grade strings are respectively `2,4,7` at the compact places and on the rational row, and `2,22,232`; `11,121,232`; `11,22,232` in the three active cases. The alternating polarization signs in [§2.1](https://arxiv.org/html/1209.4185v3#S2.SS1) agree with the independent signature computation above.

For existence, the nonresonant inverse operations preserve irreducibility by Proposition 1.2.8. The block-row convention and quotient in [Dettweiler–Reiter, §2.1](https://arxiv.org/pdf/math/0305311#page=6) agree with [their Theorem 4.4](https://arxiv.org/pdf/math/0305311#page=15). Each changed row has invertible integral diagonal block $\lambda A_i$ with integral inverse, and integral off-diagonals; the image lattice in the field-vector-space quotient is full and stable. The correction twists are units. This proves the claimed lattice over a cyclotomic splitting field.

For uniqueness, apply (1) to $\operatorname{Hom}$ between two irreducibles with equal classes. Their linear index two forces a nonzero intertwiner in one direction, hence an isomorphism. In particular rational spectra with a definite embedding stay compact at the other embeddings. Normalizing the Galois intertwiners on the simple fixed line of the last generator gives descent, equivalently by the basis of seven orbit translates used in the report. Intersecting the cyclotomic lattice with the descended space is full (clear denominators on a field basis). Duality and odd rank give a symmetric form over the descended field. In the rational compact case the integral image is finite.

Finally the six active representations cannot become reducible on finite covers. On a finite-index normal core the translates of one simple submodule span and give semisimplicity; transitive isotypic decomposition in dimension seven leaves, in the reducible case, only scalars or seven distinct characters. Orthogonality makes the scalars signs; in the other case inversion permutes the characters and fixes one by oddness, then all by transitivity. Either case gives finite image, impossible by the active signature and uniqueness of an invariant Hermitian form. Thus on every finite-index subgroup the active summand stays irreducible and cannot pair with the compact summands, since that would make it unitary. A nondegenerate invariant real form on the restricted 21-space has at least three positive directions on the active summand alone. This is enough to exclude signature $(2,19)$, independently of integral discriminant tests.
