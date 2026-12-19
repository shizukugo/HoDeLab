# IX.77a · Referee report: the conductor-seven types of the Hilbert orbit construction

Arithmetic review of [IX.77](../proofs/ix-hilbert-types.md); §1 specifies the dyadic reference, §6 includes the simultaneous-rotation extensions.
**Verdict.** The arithmetic in `ix-hilbert-types.md` checks out. In particular the actual square-two systems of [IX.26b §5](../proofs/ix-rigid-period.md) do **not** embed, even with an alternative positive trace scalar giving square two. The ambient seven-space of [the rank-fifteen audit §6](ix-mirror-fifteen-ref.md) **does**: it is the central slice of the third graph, with the original active place. The two conclusions use isometry, not Hodge similarity. The primitive-degree test is an existence test for *some* passing type, not for all types, nor for existence of RM K3s without this construction.

I found two exposition issues. In §3 the initial **ball** has complex dimension two; its vector space has dimension three. Use a different letter for the codifferent generator than for the eigenvalue in [IX.75](../proofs/ix-hilbert-cubic.md). Also one should not use the proof of Schulze-Pillot 7.33 verbatim at 2: a nonsquare unit need not give a nontrivial symbol against a uniformizer (e.g. $(-1,2)_{\mathbf Q_2}=1$). The statement used is true. Use the perfect local norm pairing as below. In the calculation of $s_p(P_m)$ the restriction to **odd** primes matters.

There are useful strengthenings:

* For **every** allowed primitive square and **each** graph there are infinitely many passing seven-spaces, even with compatible finite local prescriptions. Below I determine also when the same type can pass two or all three graphs, and the variant for positive scalings of the rigid systems.
* In square two, with active label fixed, **exactly six** passing types have determinant supported only at 2 and 13 modulo squares. Three pass one graph each, and three pass precisely a pair each. No square-two type passes all three graphs, regardless of support.
* The two previous dihedral six-spaces are respectively $-2\eta(\operatorname{nrd}_B\perp\langle1,7\rangle)$ and $-2\eta(\operatorname{nrd}_B\perp\langle1,3\rangle)$. The first is isometric to the *cyclotomic block itself*. Passing sections in a seven-space can be chosen simultaneously for all three graphs, or for any one graph through any given subform of rank at most five.

All geometric assertions here assume the actual-object and deformation inputs of IX.75 or its [two-trace variant](../proofs/ix-hilbert-traces.md). The review checks how the arithmetic and graph changes enter those inputs, not a new proof of analytic semiregularity.

## 1. Conventions and local facts

Use ordinary K3 cup signs and the matrix of the **full square** $q(x)=B(x,x)$. For a nonsingular form $F$ write $d(F)$ for its determinant modulo squares and $s_v(F)=\prod_{i<k}(d_i,d_k)_v$ in diagonal coordinates. Thus
\[
 s(F\perp G)=s(F)s(G)(d(F),d(G)),\qquad
 s(cF)=s(F)(c,d(F))^{r-1}(c,-1)^{r(r-1)/2},\quad r=\dim F.
\]
In particular the scaling factor is $(c,-1)$ in rank seven and 1 in rank 21. For a finite extension of odd degree the symbol of a base-field pair is unchanged: if the second entry becomes a quadratic norm, transitivity of norms makes its odd power a norm downstairs, hence the entry itself. A base nonsquare remains nonsquare by the same odd-degree argument.

Sources checked: [Schulze-Pillot, Remark 1.2, Thms. 1.32, 1.41 and Cor. 1.42](https://arxiv.org/html/2008.12847v2#Ch1.Thmtheorem32) for reflection generation, extension and cancellation; [Thm. 5.31](https://arxiv.org/html/2008.12847v2#Ch5.Thmtheorem31) for the finite local anisotropic bound four; [Thms. 6.1–6.2](https://arxiv.org/html/2008.12847v2#Ch6.Thmtheorem1) for global isotropy, embedding and isometry from the corresponding local assertions; [Thms. 7.32 and 7.35](https://arxiv.org/html/2008.12847v2#Ch7.Thmtheorem32) for classification at finite places and global existence with a common determinant and the Hasse product condition. For the symbols use [Sharifi, *Algebraic Number Theory*, Prop. 9.3.4(a,b,d–f), Prop. 9.3.6 and Lemma 10.10.7](https://www.math.ucla.edu/~sharifi/notes/algnum.pdf): bilinearity, norm criterion, $n=2$ symmetry and perfectness, the rational dyadic formulas, and global product one. In particular a binary of determinant $D$ has sign $(x,-D)$ and both choices occur unless $-D$ is a square. In dimension at least three choose a binary of determinant different from $-1$ modulo squares and append a line to fix the determinant, padding with ones. This proves the needed existence for both signs without the dyadic shortcut. At odd places with uniformizer $\varpi$ and unit character $\chi$ I use
\[
 (\varpi^n u,\varpi^k w)=\chi(-1)^{nk}\chi(u)^k\chi(w)^n.
\]
Indeed units pair trivially and a nonsquare unit cuts out the unramified quadratic extension, whose norms have even valuation and arbitrary unit part.

Take $f(X)=X^3+X^2-2X-1$, $t=2\cos(2\pi/7)$, $t_1=t,\ t_2=t^2-2,\ t_3=1-t-t^2$ and read indices cyclically. Squaring and subtracting two advances the index. Use $E=\mathbf Q(t)$, $\pi=2-t$, $\eta=\pi/7$ and $\Delta_j=1-4t_j^2$. We have discriminant 49, $f(2-X)=7(1-X)^2-X^3$, hence $O_E=\mathbf Z[t]$ (Eisenstein at the only possible index prime), $\eta=((t-1)/\pi)^2$; 2 is inert and 13 splits. The weighted power traces $\operatorname{Tr}(\eta t^i)$ for $0\le i\le4$ are $1,-1,2,-3,6$. Thus $1,1+t,t^2+t-1$ is orthonormal for $\operatorname{Tr}(\eta xy)$ and the **unweighted rational** trace of $\langle1\rangle$ is $I_3$ too. More generally $d(\operatorname{Tr}F)\sim 49^{\dim_E F}N d(F)$ by diagonalizing and taking determinants of multiplication; cf. [Bayer-Fluckiger–van Geemen–Schütt, Lemmas 4.1, 6.1](https://arxiv.org/pdf/2401.04072). Here $\sim$ means equality of square classes. Self-adjointness and the perfect trace pairing specify $h$ uniquely by $\operatorname{Tr}(u h(x,y))=q(ux,y)$; there is no arbitrary scalar left after fixing cup product.

## 2. Reconstructing the eight-space independently

### The cyclotomic summand

Write $G=g^*$ on the perpendicular $V$ of the invariant lattice on the seed K3. [Artebani–Sarti–Taki, Example 6.1, Table 3 and Thm. 6.3](https://arxiv.org/html/0903.3481#S6) agree with the fixed elliptic curve, three isolated points and rank-four invariant lattice. The explicit Gram determinant $-7$ ensures saturation. Thus $V$ has rational dimension 18, $\Phi_7(G)=0$, $t=G+G^{-1}$ and signatures $(2,4),(0,6),(0,6)$, with the active embedding fixed throughout this report. For $J=G+G^2+G^4-G^3-G^5-G^6$ the cyclotomic relation gives $J^2=-7$, and $J^*=-J$ also for $h$ by testing all trace multiples. A nonisotropic $x$ gives the orthogonal pair $x,Jx$ of norms $d,7d$ and its orthogonal is $J$-stable. Iteration gives determinant class 7, without choosing a Hermitian determinant.

At $p\ne 7$ the integral perpendicular is self-dual, $O_E$-stable and hence perfect over the local integer rings for $h$: its trace dual equals its $h$-dual because the different there is trivial and one can test all $ux$. Thus all odd signs except possibly 7 are positive. At 2, $-7$ is square in $\mathbf Q_2$, so the three pairs are $3H$, of sign $(-1,-1)_2^3=-1$. The real signs multiply to $+1$ and the sole place over 7 has sign $-1$. These invariants prove
\[
 V\simeq\langle t,-1,-1\rangle\otimes\langle1,7\rangle.
\]
Indeed the right side has the same signs by the same unit, dyadic and reciprocity arguments.

### The two cubic lines and rotations

In [IX.75 §§2–3](../proofs/ix-hilbert-cubic.md) the monic cubic factor is $p(X)=f(X-2)$. The rational eigenlines of $B_5$ are perpendicular to $\delta$. The moments of $\delta$ of orders $0,1,2$ are $-2,0,4$, so the spectral projector at $b=2+x$ gives norm $-2(b-1)(b-4)/p'(b)$. For $A_4$ the $\alpha,\beta$ entry of $(bI-A_4)^{-1}$ is $(b-3)(b-2)/((b-5/2)p(b))$ by the cofactor. The minus sign in pairing against $\beta$ gives the second norm by residue. Its projection off $R$ does not alter this residue. Each projected vector generates its $E$-line, and these projected norms are the images under the three embeddings of its single $E$-norm, by trace duality.

For graph $j$, $x=t_j$. The following square reductions shorten the calculation, including at 7:
\[
\begin{aligned}
 D(x)&=\frac{2(x+1)(2-x)}{f'(x)}
      =14x\,\frac{2-x}{7}\left(\frac{x(x+1)}{3x+1}\right)^2,\\
 C(x)&=\frac{-2x(x-1)}{(2x-1)f'(x)}
      =2x\Delta_j\left(\frac{x^2-1}{(2x-1)(3x+1)}\right)^2.
\end{aligned}
\]
Use $x(2x+1)f'(x)=(3x+1)^2$, $x^2(x+1)^2=(x+1)(2x+1)$ and $(x^2-1)^2=x(x-1)$. Therefore
\[
 W'_j\simeq V\perp 2x\langle7,\Delta_j\rangle,\quad
 d(W'_j)=\Delta_j,\quad
 s_v(W'_j)=s_v(V)(7,-2x)_v(2x,-\Delta_j)_v.
\]
Here $N(1-2x)=-13$, $N(1+2x)=-1$ and $N\Delta_j=13$. At 7 the first symbol is $\chi_7(-4)=-1$ and the second is 1. At $(13,x-7)$ the second is $\chi_{13}(14)=+1$, the first 1. Elsewhere at odd places all entries in the symbols are units. The real signs multiply to $-1$ in each case, so **only 2 has negative finite sign**.

Set $\Phi_0=\langle t,t,-1,-1,-1,-1,-1\rangle$. Its determinant class is $-1$ and its signs are positive at every finite place (units at odd places and two negative real signs). Thus
\[
 \boxed{W'_j\simeq \Phi_0\perp\langle-\Delta_j\rangle},\qquad
 s_v(W'_j)=(-1,-\Delta_j)_v\quad(v\text{ finite}).
\]
The latter symbol is trivial at odd places, including those above 13 since $-1$ is square there. For clarity the columns here are **fixed** by decreasing $t$, not reordered by the new eigenvalue:

| graph | active | second | third | signs of $-\Delta_j$ |
|---|---|---|---|---|
| $g$ | $(3,5)$ | $(0,8)$ | $(1,7)$ | $+,-,+$ |
| $g^2$ | $(2,6)$ | $(1,7)$ | $(1,7)$ | $-,+,+$ |
| $g^3$ | $(3,5)$ | $(1,7)$ | $(0,8)$ | $+,+,-$ |

Indeed $G^j+G^{-j}=t_j$ in the **original** field action on $V$. On the invariant and axis blocks the matrices did not change: only the identification of their cubic field with this original field changes, by $A\mapsto 2+t_j$. Do not conjugate $V$ along with the two lines. The unordered graphs of inverse powers coincide; the remaining three are distinct on a free orbit. The charts in [IX.74](../proofs/ix-hilbert-residues.md) and [IX.74a](ix-hilbert-union-audit.md) only require preservation of trivial versus nontrivial and distinct tangent characters and the nonvanishing of $1+\lambda$. Raising to $j$ preserves these. The invariant kernels in the residue sequence are unchanged, the other character $\zeta^{-j}$ is still nontrivial, and the framed variation of $P$ is independent of the graph. The restriction, conductor and normal calculations on the invariant curves consequently give the same $B_5,A_4,R$, with $R=\langle-13/2\rangle$, and the same $\operatorname{ext}^2=17$. In particular
\[
 \operatorname{Tr}W'_j\perp R\simeq H\perp\Gamma_{\mathbf Q}\perp\langle-2\rangle.\tag{A}
\]
This trace identity is a check, not a substitute for the local computation.

## 3. The embedding tests and the actual primitive trace

Suppose $T$ has the K3 signatures $(2,n-2),(0,n),(0,n)$ in the fixed order. Real embeddings exist into every row of the table. For $n=7$ put $a=-d(T)$, totally positive. The complement is forced to be $\langle-\Delta_j/a\rangle$ and $(-a,-\Delta_j/a)=(-a,-\Delta_j)$, so the exact test is
\[
                     s_v(T)=(a,-\Delta_j)_v\qquad(v\text{ finite}).\tag{B}
\]
For $n=6$, $d=d(T)$, the binary remainder has determinant $D=\Delta_j/d$ and required sign $s_v(T)(-1,-\Delta_j)_v(d,-\Delta_j)_v$. If $-D$ is square the two symbols agree, so precisely $s_v(T)=+1$ is needed there. Else both signs are possible. For $n\le5$ there is no finite condition. These are global tests by the local-global **embedding** theorem. In (B) one must use a single $j$ at all places.

For a primitive class of square $m>0$ even, use $h=e+(m/2)f_0$ in an integral hyperbolic plane. Then
\[
 L_m=h^\perp_{\mathbf Q}=2H\perp16\langle-1\rangle\perp\langle-m\rangle,
 \qquad d(L_m)=-m,\qquad s_p(L_m)=(-1,-1)_p.
\]
The trace of $\Phi_0$ is $L_4$: odd unramified places give unit forms, at 7 use $\Phi_0\simeq I_6\perp\langle-1\rangle$ locally and $\operatorname{Tr}\langle1\rangle\simeq I_3$, and at 2 use reciprocity. Determinants and real signatures agree. Hence $\operatorname{Tr}(m\Phi_0)\simeq L_m$ by rank-21 scaling. From now on assume $\operatorname{Tr}T=L_m$ up to isometry; $u=a/m$ has square norm.

**Odd nonsplit primes, including 7.** Restriction on square classes is bijective by odd degree and cardinality four on both sides, with inverse norm. Thus $u$ is square and $\Delta_j\sim13$. At any field place equal transfers and equal determinants over the field imply equal local Hasse signs: on extension back to the cyclic cubic, the transfers are sums of three conjugates; determinant cross terms agree and the ratio of signs is cubed. Compare to $m\Phi_0$. Condition (B) becomes
\[
                         (m,13)_p=+1.\tag{C}
\]
In particular at 7 one needs even $v_7(m)$; $m=14$ fails, while $m=2$ passes all odd nonsplit tests.

**The dyadic place.** Each $\Delta_j$ cuts out the unramified quadratic extension: the reduction of $X^2-X+t_j^2$ is irreducible by the residue trace $\operatorname{tr}_{8/2}(\bar t_j^2)=1$. So $\Delta_j\sim13$ here as well (use $X^2-X-3$). Thus $(a,\Delta_j)_2=(-1)^{v_2(a)}$, and $(a,-1)_2=(N a,-1)_{\mathbf Q_2}$ by multiplying conjugates and odd-degree restriction. The right side of (B) is $(m,-1)_{\mathbf Q_2}(-1)^{v_2(m)}$.

For the **actual** sign there are just two cases. The unit square-class count over $E_2$ is 16: modulo 8 the kernel of squaring on units consists of $1+2c$ with $\bar c\in\{0,1\}$, and there are $2\cdot8$ such elements; $1+8O$ is square by Hensel. Including valuation parity gives 32 classes. Norm is onto the eight rational classes, so its kernel has order four. The three nonidentity elements are one Galois orbit: a fixed class in the kernel would equal the restriction of its norm. If $u$ is square compare to $m\Phi_0$, giving $(m,-1)_{\mathbf Q_2}$. For the nontrivial orbit use $U_1=W'_1\ominus\langle26/f'(t)\rangle$. The line is represented by the signatures and the local dimension bound; its transfer is $H\perp\langle26\rangle$ since $\operatorname{Tr}(1/f'(t))=0$ and $N f'(t)=-49$. Thus $\operatorname{Tr}U_1=L_2$ by (A), and its dyadic sign is $-1$ by (B). Its kernel class must be nontrivial. Multiplying the form by $m/2$ gives the representative of trace $L_m$ with sign $-(m,-1)_{\mathbf Q_2}$, and Galois conjugation covers all three local classes. This proves, with no assumed transfer classification at 2,
\[
 \boxed{\text{dyadic pass}\ \Longleftrightarrow\
 \big[\,u\in E_2^{\times 2}\ \Longleftrightarrow\ v_2(m)\equiv0\pmod2\,\big].}
 \]
In square two the given sign must be negative, equivalently $a/2$ nonsquare.

**Split primes.** Write $a_i=p^{n_i}a_i^\circ$ in the three factors. Away from 13 the required signs are $\chi_p(-\Delta_{j,i})^{n_i}$. At 13, ordered by $x=t_j\equiv7,8,10$, the respective valuation/unit pairs of $\Delta_j$ are $(1,2),(0,5),(0,4)$: the last two are direct and the first unit is $(5\cdot4)^{-1}\bmod13$ by the norm. The required signs are
\[
       \chi_{13}(a_7^\circ)(-1)^{n_7},\quad (-1)^{n_8},\quad +1.
\]
In square two a negative dyadic sign forces at least one negative odd sign by reciprocity, necessarily at a split place.

## 4. Rigid rows, the mirror, and the central slices

### An independent real and determinant check for IX.26b

Write $b'=t_2,c'=t_3$, $z=X+X^{-1}$, and the two pairs of [IX.26b §5](../proofs/ix-rigid-period.md) as $f_i=(X-1)X^3F(z)$, $g_i=(X+1)X^3K(z)$, with
\[
\begin{array}{c|cc}
 &F(z)&K(z)\\ \hline
 a&z(z+1)(z-b')&(z^2-z-1)(z+c')\\
 b&(z+1)(z^2+b'z+c'-1)&z(z+t)(z+b').
\end{array}
\]
At a root $\alpha$ of $f_i$ put $w_\alpha=g_i(\alpha)/(\alpha f_i'(\alpha))$. Partial fractions at infinity give the positive Toeplitz moments $\sum w_\alpha\alpha^k$; at zero $g_i(0)/f_i(0)=-1$ gives $\sum w_\alpha=2$. For $\alpha\ne1$ with $r=\alpha+\alpha^{-1}$,
\[
 w_\alpha=\frac{K(r)}{(r-2)F'(r)},\qquad w_1=2K(2)/F(2)>0.
\]
The equal paired weights give the negative moments too. All reciprocal pairs lie on the unit circle. For a reproducible sign check isolate $t_1,t_2,t_3$ respectively in $(1.246,1.248),(-.446,-.444),(-1.803,-1.801)$ by $f$. In row b the two roots of the quadratic in $F$ lie respectively in $(-1.5,-1.4),(1.9,1.93)$; $(.1,.2),(1.6,1.7)$; $(-2,-1.95),(.7,.8)$ at the three embeddings, by substitution. In increasing order of the three roots of $F$, the weight signs for **both** rows are $+,+,-$ at the first embedding and $+,+,+$ at the other two. The Toeplitz matrix $G$ is a Vandermonde times $\operatorname{diag}(w_\alpha)$ times its conjugate transpose, so $-G$ has the K3 signatures.

The two Vandermonde determinants cancel $\prod f_i'(\alpha)$ since $\prod\alpha=1$, giving
\[
 \det G=\operatorname{Res}(f_i,g_i)=-2F(-2)K(2)\operatorname{Res}(F,K)^2.
\]
Indeed each reciprocal pair contributes $(2+r)K(r)^2$. In row a the prefactor is $4(2+b')(2+c')=4t^2b'^2$, and the resultant of the cubics is $(-c')(c'-1)(b'^2-b'-1)(b'+c')$. In row b the prefactor is $4(1-b')^2c'^2t^2$, and up to sign the resultant is $(c'-1)^2(1-b')(1-t)(t^2-tb'+c'-1)$. Use $t^2-tb'+c'-1=t^2-t-1=t^2b'$ and cyclic translates to get $4(1+t)^2$ and $4(1+3t+t^2)^2$ respectively, four times unit squares. Both signed matrices are therefore unit forms at every odd place. Their real signs force positive dyadic sign, proving **both are $\Phi_0$ over $E$**. The monodromy sign twists do not scale the pairing.

For a totally positive $c$ the signed form $c\Phi_0$ has $a\sim c$, finite signs $(c,-1)_v$ and passes graph $j$ iff $(c,\Delta_j)_v=+1$ everywhere. The unscaled [quartic systems](../proofs/ix-cubic-quartics.md) therefore pass all graphs. The actual degree-two forms $2\Phi_0$ fail exactly at 2 and $(13,t_j-7)$ for each $j$. **Every** alternative scalar giving trace $L_2$ has $N c\sim2$ and hence odd $v_2(c)$, so the dyadic obstruction persists. This does not exclude a different method for those square-two periods. A known cycle at multiplier one on a quartic does not cross a multiplier-two comparison by isometry.

### Ordinary signs for the older mirror models

Let $B$ split at the active and all finite places, ramified at the two compact places. Its norm has square determinant and at finite places is $2H$. Hence $-(\operatorname{nrd}_B\perp I_3)$ has determinant $-1$, the correct signatures and finite sign $(-1,-1)^2=+1$. With the actual full-square normalization of [IX.64](../proofs/ix-mirror-mass.md) and [IX.65](../proofs/ix-mirror-seven.md), $-2\eta(\operatorname{nrd}_B\perp I_3)\simeq2\Phi_0$. Its six-space has determinant 1 and all finite signs positive. Adding any line to that six-space leaves the finite signs positive, so no **square-two** passing seven-space can contain it, although it itself embeds in every $W'_j$.

For $x=t_j$ put $\lambda_j=1+(x^2-2)^2=(2x-1)/x$; $N\lambda_j=13$. For $U_j=W'_j\ominus\langle26/f'(x)\rangle$ we get
\[
 a_j\sim-\Delta_j f'(x)/26\sim26\lambda_j,
 \qquad -\Delta_j f'(x)=\lambda_j(3x+1)^2.
\]
The valuation/unit pairs for $\lambda_j$ at $x=7,8,10$ modulo 13 are $(1,11),(0,10),(0,11)$. Formula (B) gives $+,-,+$ there and positive signs at all other odd places. Compare to
\[
                 -2\eta\big(\operatorname{nrd}_B\perp\langle7,\lambda_j,91\rangle\big).\tag{D}
\]
Its negative determinant class is $2\cdot7\cdot91\lambda_j\sim26\lambda_j$. At odd places scaling contributes $(-2,-1)=1$ and the polynomial signs are $(7,91)(13,\lambda_j)$. At 7 the first symbol is $+1$ since $-13\equiv1$; at 13 it is $-1$ in all factors, the second has signs $-,+,-$. The real signatures agree; reciprocity gives the remaining dyadic sign $-1$. This proves $U_j\simeq$ (D). For $j=3$, $t_3^2-2=t$, so **this is the other specified ambient form with $1+t^2$**, not a simultaneous relabelling of $B$ and the active place. The $j=1$ slice is the literal one of IX.75 §5. At that slice interpolation gives the pairings $q(v,(t^2-3/2)v)=26$, $q((t+1)v)=26$, and $q((t+1)v,A(t+1)v)=78$, so addition of $2r$ gives a null with moment $78-65=13$ as claimed.

## 5. Primitive degrees and infinitely many prescribed local models

For each fixed graph the necessary and sufficient condition for **some** passing rank-seven type of trace $L_m$ is (C) at all odd nonsplit rational primes. Here are details strengthening the global step.

Inside $P_m=H\perp\langle m,-2\rangle$ place $R$ in the displayed hyperbolic plane. Its complement is simply
\[
 C_m=\langle26,m,-2\rangle,\qquad d(C_m)\sim r=-13m.
\]
By (A), a line of coefficient $c$ with the signs of $-\Delta_j$ cuts out a seven-space of trace $L_m$ iff $\operatorname{Tr}\langle c\rangle\simeq C_m$. Any such coefficient can be represented already in the rank-six algebraic space at the CM-line centre (see §8). At a split prime diagonalize $C_m$; at infinity assign its signs in the indicated order. At an odd nonsplit prime the unique possible trace of determinant $r$ is $rI_3$. Comparing the diagonal $C_m$ gives $s_p(C_m)s_p(rI_3)=(m,13)_p$ since $p\nmid26$. At 2 both ternary types occur: $rI_3$ is anisotropic by primitive reduction modulo four, and $\operatorname{Tr}\langle-r/f'(t)\rangle$ has determinant $r$ and a null by interpolation. Thus exactly (C) is required.

**Patching lemma.** Prescribe any compatible local line classes at every place over a finite rational set $S$ containing $2,7,13$ and all divisors of $m$. Choose $c_0$ by weak approximation with these classes and the specified real signs. Write $I$ for the part of $(c_0)$ away from $S$. For a modulus containing all real places and sufficiently high powers of all specified finite places, choose a degree-one prime $\mathfrak l$ in the ray class of $I$, avoiding any further finite list of rational primes. This is possible by [Sutherland, Cor. 22.22](https://math.mit.edu/classes/18.785/2021fa/LectureNotes22.pdf#page=8): each ray class has positive Dirichlet density, whereas prime ideals of absolute residue degree at least two contribute a bounded sum at $s=1$, by $3\sum_p p^{-2}<\infty$. Equivalently use [Sharifi, Thms. 5.2.37, 7.2.2 and 7.4.11–12](https://www.math.ucla.edu/~sharifi/notes/algnum.pdf) for weak approximation, Chebotarev and the ray class field. The rational prime $\ell$ below $\mathfrak l$ splits completely since $E/\mathbf Q$ is cyclic and $\ell\ne7$.

Take $c_1=c_0 z$ where $(z)=\mathfrak l I^{-1}$, $z$ positive and congruent to one as prescribed. Now $c=c_1 r/N(c_1)$ has the same prescribed classes (the rational multiplier is a positive local square there) and norm class $r$. Everywhere outside $S\cup\{\ell\}$ the trace has positive Hasse sign by unimodularity, as does $C_m$. Rational reciprocity forces agreement also at $\ell$. At $\ell$ the three valuations of $c$ are $0,-1,-1$ up to permutation: before scaling they were $1,0,0$. Thus the negative determinant $-\Delta_j/c$ acquires a new pair of odd valuations. Repeating with different $\ell$ proves **infinitely many** passing types, even up to field conjugation, for every allowed $m$ with any such finite local requirements.

The elementary square-two construction also extends whenever $C_m$ is isotropic, equivalently $m/2$ is a norm from $\mathbf Q(\sqrt{13})$ by its displayed diagonal. Then $c=13mN(y)y/f'(t_j)$ for $y=s+t_j$, $s\ge2$ integral, has the required signs, determinant class $r$ and trace zero. Its ternary trace is $H\perp\langle13m\rangle\simeq C_m$. To obtain new classes choose $s$ divisible by all old primes and $2,7,13$; $N(y)=s^3-s^2-2s+1$ is $1$ there. A prime divisor gives a simple root and splits; adjusting $s$ by a multiple of this prime can force valuation one, yielding the claimed two odd valuations. This last explicit family alone would not prove sufficiency for every $m$.

## 6. How many rotations can the same seven-space pass?

Here is a refinement of the existence theorem. Throughout this section $m$ satisfies (C), $n=v_{13}(m)\bmod2$, and $e\in\mathbf F_2$ is 0 or 1 according as $13^{-v_{13}(m)}m$ is a square or nonsquare unit at 13. For an odd split $p\ne13$ let $k_p$ be the number of square entries among the three local values of $\Delta_1$; they are units, and the other graphs cyclically permute them. In the following table only such $p$ with **odd** $v_p(m)$ are tested. Each row asks for a single type that passes **at least** the prescribed graph set. Each allowed case occurs infinitely often.

| prescribed graphs | additional conditions, arbitrary rank-seven type | additional conditions for a type $c\Phi_0$, $c\gg0$ |
|---|---|---|
| one | none | $v_2(m)$ even and $k_p\ge1$ |
| two | $n=0$ or $e=1$ | same 13 condition, $v_2(m)$ even and $k_p\ge2$ |
| three | $n=e=0$ and $k_p\in\{0,3\}$ | $n=e=0$, $v_2(m)$ even and $k_p=3$ |

In the arbitrary column, exactly one specified graph is always attainable. Exactly two are attainable iff the two-graph row holds but the three-graph row fails. The scalar column concerns **rational quadratic types** of the rigid variations, not the integral monodromy problem on a specified parameter curve.

### Local restrictions

At a split odd prime, prescribe the three classes $a_i$ of the negative determinant and write $\Delta_{j,i}$ for the corresponding entries. For the first required graph $j$, the local determinant and trace conditions are exactly
\[
 \prod_i a_i\sim m,\qquad
 \prod_i(a_i,-\Delta_{j,i})_p\prod_{i<l}(-a_i,-a_l)_p=1.\tag{E}
\]
Indeed the rank-seven complements in $W'_j$ of the lines $-\Delta_{j,i}/a_i$ have precisely the signs (B), and at a split prime transfer is orthogonal sum. Other graphs require equality of (B) individually at each $i$. In the scalar column one additionally needs each $(a_i,\Delta_{j,i})=1$ for every required $j$.

For $p\ne13$ equality of (B) is automatic at even valuation slots. At an odd slot it requires the same quadratic character in all named rows, and in the scalar case that character must be positive. Two cyclic shifts of three signs agree somewhere; all three agree somewhere iff they agree everywhere. Two cyclic shifts of a set of square slots have nonempty intersection iff there are at least two such slots. This proves the conditions on $k_p$. Conversely choose all valuations even if $v_p(m)$ is even, and otherwise put the only odd valuation in one allowed slot. In the latter case the cross product in (E) is the character of the product of the two other unit entries. Adjust it to meet (E), then fix the first unit part by the norm. At the nonsplit places §3 supplies the required local choices, identical for all tested graphs. For example at 2 take $a=m$ if $v_2(m)$ is even, and the negative determinant of $(m/2)U_1$ otherwise for the arbitrary column. In the scalar column the dyadic parity restriction is necessary and $a=m$ suffices locally.

At 13 use additive square classes $P=[13]$, $U=[2]$, so the Hilbert exponent is the alternating pairing $\langle P,U\rangle=1$ because $-1$ is square. By cyclically selecting the first required row, any pair can be treated as the first two of
\[
 \begin{array}{c|ccc}
  &7&8&10\\ \hline
 D_1&P+U&U&0\\
 D_2&U&0&P+U\\
 D_3&0&P+U&U .
 \end{array}\tag{F}
\]
The order follows from $7\mapsto8\mapsto10\mapsto7$ under $x\mapsto x^2-2$. For a single row $(0,0,[m])$ works even in the scalar column. Equality of the first two rows of (B) forces
\[
       [a_i]=(xP,yU,z(P+U)),\qquad x=n+z,\quad y=e+z.
\]
The sign exponent of the first product of (E) is $x$, the cross-term exponent $xy+xz+yz$; their sum is $n(1+e)$. This proves the pair restriction and leaves **both** $z$ available for arbitrary types. In the scalar case set $x=0$, hence $z=n$, which suffices if the same restriction holds. Equality for all three graphs forces every $[a_i]=0$, by the two independent differences in each column of (F). This is equivalent for existence to $n=e=0$.

### Global compatibility of the rotations

An extra step is needed: a patching prime must not break the simultaneous tests. Work with the **negative determinant** $a$ instead of the line. At all places over $S$ and at infinity prescribe the preceding compatible choices, with $a$ totally positive. Apply the patching lemma to obtain $a_1$ supported off $S$ only at a new degree-one prime $\mathfrak l$ to exponent one, then $a=a_1 m/N(a_1)$. Write
\[
        \epsilon_j=\prod_{v\mid S}(a_v,\Delta_j)_v.
\]
By Hilbert reciprocity applied to $a_1$, $\epsilon_j$ is exactly the quadratic character of $\Delta_j$ at $\mathfrak l$. Thus if all three $\epsilon_j$ agree, all three $\Delta_j$ have identical characters **at each place above $\ell$**, by conjugation. If all three are positive they are all square there.

For the arbitrary three-graph case the products agree already. For the pair, the first two products agree. In (F) the contribution of 13 to $\epsilon_1\epsilon_3$ is $(-1)^{x+y+z}=(-1)^{n+e+z}$. Choose the free bit $z$ to make the total product positive. This arranges equality of all three products and so preserves the pair at the patching prime. A single graph in the arbitrary column needs no such adjustment. Globally take $W'_j\ominus\langle-\Delta_j/a\rangle$ for the first named graph. Its trace has the required determinant, signatures and prescribed local invariants by construction. Away from $S$ and $\ell$ its finite forms have unit determinants and positive signs, hence unimodular models at these odd unramified primes. Reciprocity on the rational trace settles $\ell$. This proves the arbitrary existence statements and infinitude by the two new odd valuations.

For scalar types one has $\prod_j\epsilon_j=1$, since $\prod_j\Delta_j=13$, $N a_v\sim m$ locally, and $\prod_p(m,13)_p=1$; at field places the projection identity follows by multiplying conjugate symbols and odd-degree restriction. In the two- and three-graph cases all $\epsilon_j$ are therefore positive. For a single graph include 41 in $S$. The three roots there are $14,30,37$ and the residues of $\Delta$ are $37,9,19$ with signs $+,+,-$. In the order for the required graph, when $v_{41}(m)$ is odd one can use either parity vector $(1,0,0)$ or $(0,1,0)$; when even, use $(0,0,0)$ or $(1,1,0)$. For two odd slots the cross product in (E) is $\chi_{41}(-a_1^\circ a_2^\circ)$, adjustable with the third unit fixing the norm. Switching the choice toggles both remaining products and preserves the required graph, so make all three positive. At the patching prime all $\Delta_j$ are now squares. Take $a\Phi_0$; it meets (B) everywhere for the named rows, and its trace is $L_m$ by the same rational reciprocity argument. This proves the scalar column.

For **exactly one** graph in the arbitrary column include 29 in $S$. The three roots are $3,7,18$ and the residues of $\Delta$ are $23,8,10$ of signs $+,-,-$. Put odd valuation in two slots if $v_{29}(m)$ is even, in all three if odd. In the first case adjust the cross product as at 41. In the second, (E) holds automatically: the first product is $\chi_{29}(-13)=1$ and the cross product $\chi_{29}(-1)=1$. The restrictions of any two different rows to any two slots are distinct. This prevents either other graph. Finally, if the three-graph condition holds and a type passes a pair, it passes all three away from 13: where the three unit signs are mixed, the pair permits at most one odd slot and $v_p(m)$ is even there, so all slots are even. At 13 now $n=e=0$, and global reciprocity of $(a,\Delta_1\Delta_3)$ forces $(-1)^z=1$ in (F). Thus it passes the third graph there as well. This proves the assertion about exactly two.

### A small-support complete census at square two

For this field a totally positive element with square ideal is a square. Indeed the Minkowski bound $6\sqrt{49}/27<2$ gives class number one, and the signatures of $t,t_2,-1$ span all eight sign vectors, exhausting the unit square classes by [Sharifi, Thms. 4.3.7 and 4.4.9](https://www.math.ucla.edu/~sharifi/notes/algnum.pdf). Hence for $m=2$ and determinant supported at 2 and 13 the only possible $a$ are $2$ and $26\lambda_i$ for $i=1,2,3$: at 2 the valuation is odd, and at 13 the number of odd slots is zero or two. The class $2$ fails. For $a=26\lambda_i$ in the order for $t_i$ its entries in (F) are $(0,P+U,P)$. The required sign triples are
\[
        (+,-,+)\quad\text{for graph }i,\qquad
        (+,+,-)\quad\text{for both other graphs}.
\]
All other odd signs of a passing form are positive, the dyadic sign negative. The first triple is realized by $U_i$. The second is also explicit: starting with graph $j$ take $y=3+t_j=\lambda_{j+1}$ in §5. Then $N y=13$ and the new negative determinant is $26\lambda_j\cdot13\lambda_{j+1}\sim26\lambda_{j+2}$, since $\prod\lambda_i=13$. It passes exactly graphs $j,j+1$. These six types are distinct by their local invariants, proving the census. In particular the two-graph phenomenon is not merely a permutation of how the active place was named.

If one allows nonpassing types but additionally assumes all odd signs away from 13 positive, there are exactly **sixteen** types with this support and trace. For $a=2$ the product of the three signs at 13 must be $+1$ by (E) with the actual signs in place of the first product. For each $26\lambda_i$ it must be $-1$. Each allows four triples. Set the dyadic sign equal to that product. The fixed determinant and signs give global forms by the classification/existence theorem of §1. Their traces agree with $L_2$ away from 2 by the same unit and odd-field-place checks and (E) at 13, hence also at 2 by reciprocity. Only the six described above pass.

## 7. Sections and older donors

For a seven-space $F$ of K3 signatures, put $a=-d(F)$ and $S_j=\{v\text{ finite}:s_v(F)\ne(a,-\Delta_j)_v\}$. If $z$ is the norm of a totally negative line then $T=F\ominus\langle z\rangle$ has determinant $d=-a/z$. At a place where $-\Delta_j/d$ is square one has $z\sim a\Delta_j$ and
\[
 s_v(T)=s_v(F)(d,z)_v=s_v(F)(a,-\Delta_j)_v.
\]
Thus the only forbidden class of $z$ at each $v\in S_j$ is $a\Delta_j$. At finite places $F$ is universal, and even the union of the three exclusions omits some class since there are at least four square classes. By weak approximation on the vector space, with active component near any prescribed negative normal, **simultaneously passing** sections are dense. If a specified nondegenerate subform $A\subset F$ of rank $\le5$ must lie in the section, choose the normal in $A^\perp$. It has dimension at least two. A nonsingular local binary represents at least two square classes (all, or a coset of a quadratic norm group of index two by the perfect pairing), enough for any fixed graph. In rank $\dim A\le3$ the perpendicular has dimension at least four and is universal locally, enough for all three. These assertions concern the allowable real positions containing $A$, and approximation of incident periods follows by small real orthogonal motions. They do not require a prescribed Picard-one period to lie in a proper section.

For $F=2\Phi_0$ the forbidden classes are $26$ at 2 and $13$ at $(13,t_j-7)$. They coincide at 2 and the three odd places are distinct, so even through rank five one can meet all three tests simultaneously in this example. The section normal $-6$ from the three negative $-2$ coordinates fails all graphs since $-3/13\equiv1\pmod8$; the normal $-2$ passes all. For a fixed rational placement a section may be contained in an integral root wall. Density assertions about ample K3s are local in an ample open; to realize an abstract example with an ample class one can first change the rational placement of the entire primitive form. This distinction is essential.

For completeness the previous donors admit simple models. By [IX.21](../proofs/ix-dihedral-spaces.md), [its saturation audit §6](ix-dihedral-source-ref.md) and [the four-line quartic §5](../proofs/ix-dihedral-construction.md), their rational Picard spaces at rank four are $H\perp\langle-1,-7\rangle$ and $H\perp\langle-6,-2\rangle$, with integral discriminants of absolute value 7 and 27 respectively. The integral adjacency on the actual transcendental lattice yields $O_E$-stability. The $E$-determinants are respectively $d=7,3$: at split places the integral perpendicular is unimodular and trace duality applies; elsewhere parity follows from the norm, and §6's positive square-ideal argument applies. The same gives positive odd split signs. At odd nonsplit primes compare the rational traces with $\operatorname{Tr}\langle1,1,1,1,1,d\rangle=I_{15}\perp dI_3$. At primes other than the indicated determinant prime the local traces are isometric by unimodularity and equal determinant, hence the $E$-signs are positive by the conjugate-sum argument. At the determinant prime the actual rational signs are respectively $+1,-1$, by cancelling the two displayed Picard forms from $\Gamma$; the comparison form has sign $(d,d)_d=-1$ in both cases. Consequently the $E$-signs there are $-1,+1$ respectively. For this comparison of *unequal* signs apply odd-degree restriction before taking the ratio of the three conjugate sums. Reciprocity supplies the same respective signs at 2.

It follows that the donors are
\[
               D_d=-2\eta\big(\operatorname{nrd}_B\perp\langle1,d\rangle\big),\qquad d=7,3,
\]
since the finite signs of this model are $(-1,-1)(-2,-2d)=(-2,d)$ and the determinants and signatures agree. In particular $D_7\simeq V$. For $d=3$ all signs are positive; for $d=7$ the only negative signs are at 7, where $-\Delta_j/d$ has odd valuation, and 2, where this ratio is in the nonsquare class of 13. Both thus pass every graph. There is no contradiction with the earlier obstructions to embedding a whole donor in a **primitive square-two seven-space**: the current ambient space has rank eight and the line discarded need not yield square-two trace.

## 8. Return to geometry, and limitations

1. The initial eigenball is an open of $\mathbf P L$ with $\dim_{\mathbf C} L=3$, using $L=V_{\zeta_7}$ for the **original** action. For every graph $2+t_j$ is scalar there. After removing the positive cyclotomic line $P_0$ its $E$-perpendicular in $W'_j$ has signatures $(1,5),(0,6),(1,5)$ in *decreasing $t_j$ order*. Thus it represents every coefficient of the signs of $-\Delta_j$, by the real test and the finite local bound. This uses no definite real place of the whole $W'_2$, which in fact has none. The actual open of elliptic periods in IX.74a §6 and the two-trace argument use the eigenvalue's degree and multiplicity, not that it is the largest root. The ordinary two-dimensional rational complement cannot have the irrational cubic eigenvalue; the derivative rank remains $21-(7-2)=16$.
2. In rank seven the extended complement of an embedded actual primitive space is $P_m$ by (A) and cancellation. It contains a rational null with nonzero $A$-moment: rational points are dense by projection on the smooth isotropic quadric, and vanishing on all of it would make the second quadratic polynomial proportional to the first, impossible since $A$ on $R$ and on the cubic line is not scalar. For $n\le6$ there is a shorter choice, also as in `ix-hilbert-subforms.md`. Let $C=T^{\perp_E}$ inside $W'_j$. Its rational trace has dimension $\ge6$, signature $(2,3\dim_E C-2)$ and a rational null by local isotropy and Hasse–Minkowski. In decreasing $t_j$ order prescribe component squares $u,-u-w,w$ with $u,w>0$; this is possible at the reals. The moment is $(t_1-t_2)u+(t_3-t_2)w$, nonzero off a single ratio. Approximate on the real projective null quadric by a rational $v$; take $c=h(v,v)$ and $P=R\perp Ev$. Then $v$ already has the required nonzero moment and the remaining seven-space contains $T$. In both constructions re-represent $c$ in the algebraic six-space at $P_0$ and move the **entire embedding** by Witt extension over $E$, fixing $R$. This commutes with $A$ and preserves the moment. The prescribed period need not be Hodge at that centre.
3. The companion adjustment still costs at most one linear equation on $L$, leaving dimension at least two. The shifted lattice, its order-two anisotropic discriminant group, and the algebraic hyperbolic plane on $F,F+O$ are unchanged. The extra integral pairing $-1$ is arranged by the nearby-period argument of [IX.75p §2](ix-hilbert-placement.md), not inferred from full-lattice divisibility. [Gritsenko–Hulek–Sankaran, Prop. 3.3(i)](https://arxiv.org/pdf/0810.1614) applies to the two algebraic hyperbolic planes and the equal primitive null classes of divisibility one. Their Eichler transvections extend and are orientation preserving; [Taelman, Thm. 10.2](https://arxiv.org/html/1906.08081v5#S10.Thmtheorem2) applies to the **actual Hilbert square**, whose Néron–Severi contains a hyperbolic plane. For a general chosen null replace the number $13\lambda^2$ in IX.75 §6 by $\lambda^2 q(w_*,Aw_*)\ne0$; the normalized ordinary perpendicular only needs signature $(1,1)$, not rational splitting. Its positive rational class ensures projectivity by [Huybrechts' corrected Theorem 2](https://arxiv.org/pdf/math/0106014).
4. For a specified target, move the period together with its embedding by an $E$-isometry of the **whole ordinary seven-space**, using reflection approximation at the active place. Extend the resulting isometry on the transcendental part to a full rational Hodge isometry in degree two by Witt extension; both ambient rational forms are $\Gamma_{\mathbf Q}\perp\langle-2\rangle$ and the perpendiculars are of type $(1,1)$. [Markman, Thm. 1.1](https://arxiv.org/pdf/2204.00516#page=2) concerns projective manifolds here, and in the reversing case one precomposes by cup with $c_2$ and divides by the nonzero rational multiple. IX.75 (4) with the inverse divisor Gram projector therefore supplies $2+t_j$ on $T$, hence all of $E$. Additional marked primitive algebraic summands are handled by divisor products. Neither the initial approximation nor a nonisometric similarity is asserted algebraic.
5. To realize a constructed seven-type of trace $L_m$, use the primitive $h$ above and its rational perpendicular. The active positive quadric spans, and each nonzero rational vector has nonzero active component, so a countable hyperplane exclusion yields Picard number one. [Huybrechts, Thm. 7.4.1, Remark 8.1.3 and Cor. 8.2.9](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=134) give marked surjectivity, projectivity and chamber choice off the perpendicular root walls. For an abstract lower-rank example a rational orthogonal motion of the whole primitive marking can first move its period off those walls: their local finiteness follows by uniform boundedness of perpendicular roots over compact sets of positive planes, and rational reflections approximate real ones. Very general rank-six sections have Picard number **four**, not one.
6. At Picard number one the endomorphism field is exactly $E$: evaluation on the period is faithful since an endomorphism killing it has rational image of type $(1,1)$; adjunction acts by conjugation there. A larger field would have degree 21, trivial involution and only a one-dimensional common character space for the two period lines. The same square-HC conclusion holds in ranks $\le5$: a larger field with trivial adjoint leaves relative dimension at most two, and in relative dimension two the skew matrix for a diagonal form $\langle c,d\rangle$, $(x,y)\mapsto(-dy,cx)$, preserves the two active isotropic lines, contradicting fullness. For nontrivial adjoint, the rational span of norm-one elements is a subalgebra containing the skew subspace by the Cayley transform and inversion in a finite-dimensional subalgebra of a field. Products of skew elements span the fixed field. These isometries extend by identity on divisors and [Buskin, Thm. 1.1](https://arxiv.org/pdf/1510.02852#page=2) applies. In rank six the unresolved possibility of a larger self-adjoint sextic field of relative rank three remains: the result gives the cubic cycles, not automatically every sextic cycle. Künneth, divisors and points give the square assertion when the whole endomorphism field has been obtained. Density of passing sections is not algebraicity on the other Picard-one types.
