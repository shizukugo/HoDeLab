# The order-nine packet: exact orbital orders and exclusion by a quotient pencil

All surfaces and curve covers in the geometric arguments are over $\mathbf C$. Write $q=Q$, $G=\mathrm{SL}_2(q)=\mathrm{PSL}_2(q)$, $U$ for the translation group, and $T_0$ for a nonsplit torus of order $q+1$. I use the character notation of [the even-group argument](../proofs/ix-sl-even.md). The letter $T$ without subscript denotes transcendental cohomology.

**Verdict.** The exclusions in §§3–4 of that argument hold, including $q=8$. The remaining cubic-subfield case is **also impossible**. The reason is geometric, not separation mod two. In fact, if $s=2^f$, $q=s^3$, $f$ odd, and the cuspidal parameter has order nine, the image of the integral orbital algebra in $E=\mathbf Q(\zeta_9)^+$ is exactly
\[
\begin{array}{c|c}
 H& A_H\\ \hline
 T_0 &\mathbf Z+2O\\
 \text{index-three dihedral subgroup of }N_G(T_0)&O\\
 \mathrm{SL}_2(s),\quad 3\nmid f&O\\
 \mathrm{SL}_2(s),\quad f=3b&\mathbf Z+2^{2b}O
\end{array}\qquad (O=\mathcal O_E).
\tag{1}
\]
This is a calculation on the permutation modules; it does not postulate a surface realizing them. The rational projection is $E$ in all four rows. Even all the **central integral class sums** together give only $\mathbf Z+qO$. Thus neither the abstract field nor just the center computes (1).

Section 2 below eliminates the final row independently of this exact conductor calculation. Together with the principal-series result in the even-group argument, this leaves only the nonsplit 28-letter action at $q=8$ and the conductor-seven cubic as a possibility for a nonscalar orbital on a Picard-one K3 with totally real cubic Hodge field. No degree restriction on the primitive polarization is used. This is not an existence argument in degree 28 or a statement that arbitrary algebraic correspondences come from finite sheet actions.

## 1. Audit of the cuspidal reduction

Let $W$ be a smooth projective model of the Galois closure, $S$ a K3 model of $W/H$. For forms and rational transcendental cohomology use invariants, as in [the pair argument, §1](../proofs/ix-seven-quotient.md). In particular $H^{1,0}(W)^H=0$ and $H^{2,0}(W)^H$ is a line. Under the nonscalar hypothesis the contributing $V$ is multiplicity one both in the sheet module and in the top forms; its character field is $E$. These assertions follow also by evaluating the rational orbital algebra on the line: the trace formula in §3 below gives containment in the character field, and central class sums give the reverse containment. Evaluation on the period is faithful on the Hodge field. The three conjugates of $V$ each have multiplicity seven in $T(W)_{\mathbf C}$: projection to any other visible rational packet kills the period and hence all of $T(S)$ by simplicity, and the three multiplicities agree by rationality. If every $K$-visible simple is $H$-visible and $m=\dim V^K\ge2$, a minimal model of $W/K$ would have $p_g=m$ and $b_2\ge21m+1>10+12m$ by Noether's formula and $K^2\ge0$. Here visible means having nonzero fixed vectors.

For the cuspidal $V=C_\theta$, the odd parameter order $n$ must satisfy $\varphi(n)=6$, hence $n=7,9$. Since the powers of two mod seven are $1,2,4$, only nine divides $q+1$ among these two possibilities. The powers of two mod nine have period six with $2^3=-1$, so $q=2^{3f}$ with $f$ odd. Use the subgroup alternatives proved in §2 of the even-group argument.

* For $H$ affine, $u=|H\cap U|$ gives $\dim C_\eta^H=(q-u)/|H|$ for every cuspidal. If there are multipliers, choose an origin fixed by a lift of a generator of the cyclic multiplier group. A nonidentity multiplier minus one acts bijectively on the translation subgroup, so outside that subgroup the $H$-orbits on the affine line are free. The same lower bound on free-orbit contributions to every $P_\chi$ holds for translations alone. The Steinberg is visible since infinity is fixed. Thus multiplicity one for $V$ would make every simple visible; take $K=1$. This covers split rotations too. Split dihedral with rotation order $l$ gives $((q-1)/l-1)/2$ by summing the identity and the $l$ involutions. Equality to one would require $3\mid q-1$, false.
* In the nonsplit normalizer put $d=(q+1)/l$ and $\epsilon=[\theta|_{C_l}=1]=[9\mid d]$. The sum of $\theta+\theta^{-1}$ over nonidentity rotations is $2l\epsilon-2$. The cyclic multiplicity is $d-2\epsilon$; adjoining the $l$ reflections gives $(d-1)/2-\epsilon$. Thus the only choices are $d=1$ cyclic or $d=3$ dihedral: the alternatives $d=3$ cyclic and $d=5$ dihedral with $\epsilon=1$ are impossible, regardless of higher powers of three dividing $q+1$. For the full torus all principals and cuspidals have multiplicity one and Steinberg zero. For the index-three dihedral group the principal multiplicities are two, Steinberg one, and the only invisible simple is the order-three cuspidal.
* For $q=s^l$ with a proper subfield, $l$ is odd. If $l\ge5$, $q-1>3s(s^2-1)$ even at $s=2$, and the absolute off-identity character bound two gives multiplicity greater than one. For $l=3$, the nonsplit $s$-tori stay nonsplit, and summing over the $s^2-1$ involutions and $s(s-1)/2$ nonsplit tori gives
\[
\dim C_\eta^H=\frac{s^3-1-(s^2-1)+s(s-1)(1-(s+1)[\eta|_{C_{s+1}}=1])}{s(s^2-1)}=1-[\eta|_{C_{s+1}}=1].
\]
Here $s\equiv-1\pmod3$ and $s^2-s+1\equiv3\pmod9$, so $\theta$ restricts with order three, not one. On the rational $q$-line there are two $H$-orbits: the subline and its complement, the latter regular since an element fixing a point of degree three is scalar. Thus $\mathrm{St}^H$ has dimension one and $\dim P_\chi^H=1+[\chi|_{C_{s-1}}=1]$. This visibility of **all noncuspidals** is important below. When $s=2$, the group is exactly the index-three dihedral subgroup at $q=8$. The first $3\mid f$ gives $s=8$, $[G:H]=s^2(s^4+s^2+1)=266304$.

**Full torus.** The normalizer has no fixed line in $V$, so the involution of $S$ acts by $-1$ on the period and on $T$; it fixes the primitive ample generator. Unimodular gluing on the cyclic discriminant forces the polarization square to divide two. For square two the ample system exhibits a smooth double plane: it has three sections by Riemann–Roch and vanishing, every member is irreducible and reduced by Picard rank one and primitivity, and it cannot be composite with a pencil. A base point would reduce the moving square to at most one and give a birational map to the plane. Thus the system is free, finite by ampleness, and the branch is a smooth sextic by smoothness and the canonical formula. The deck acts negatively on the period. Any automorphism acts by $\pm1$ on $T$ by self-adjointness and the isometry condition, so Torelli faithfulness gives precisely the deck and identity. The sextic has no automorphism: any such automorphism preserves the line series and hence lifts. For the line-series assertion, a general six points of the transformed series impose four conditions on cubics by adjunction and Riemann–Roch; if not collinear they contain five not all collinear, which impose five independent conditions (for each point cover the other four by three lines avoiding it).

There is only one ramified plane valuation of positive residual genus in this quadratic extension: any divisorial valuation centered at a point is obtained by point blowups and has rational residue. At a prolongation above the restriction of the sextic valuation to the full quotient, inertia $I$ is cyclic of even order, so is generated by an involution. Its normalizer is the translation group $U$, containing the decomposition group $D$. The ramification indices on the unordered and ordered nonsplit pairs are the inertia orbit lengths; the valuations correspond to $D$-orbits and the residue actions to $D/I$ on those inertia orbits. This follows by applying [Stacks 09ED](https://stacks.math.columbia.edu/tag/09ED), [09EE](https://stacks.math.columbia.edu/tag/09EE), [09EH](https://stacks.math.columbia.edu/tag/09EH) to the closure and to letter stabilizers. Precisely the fixed unordered pairs have ramification in the further quadratic extension. For translation by $a_0\ne0$ they are $\{z,z+a_0\}$ with $z^q-z=a_0$, a regular $U/I$-set of size $q/2$. A nontrivial $D/I$ would act regularly on each of its orbits there, giving nontrivial automorphisms of the sextic residue. If $D=I$, all $q/2>1$ fixed pairs have the same positive-genus residue, again impossible. This verifies the argument also with rational maps and contracted centers.

## 2. Elimination by the ramification of involutions

Here is a more general obstruction, using only the location of the holomorphic representations. **For $q=2^e\ge512$ with $e$ odd, no smooth projective complex surface with a faithful birational $G$-action and $p_g>0$ has both $H^{1,0}$ and $H^{2,0}$ sums purely of cuspidals.** The zero sum for $H^{1,0}$ is allowed. For the cubic-subfield row the hypothesis follows from §1: all noncuspidals are visible on $S$, and its one top form comes from a cuspidal. In particular this obstruction applies to every outstanding $f=3b$.

### 2.1. Curves and the minimal model

The group is centerless and simple. For example it is doubly transitive, so any nontrivial normal subgroup is transitive and $G=NB$ for that subgroup and the affine stabilizer. All conjugates of $U$ then have the same abelian image modulo $N$ and generate $G$; $G$ is perfect since the translations are commutators with dilations. Nonidentity element orders are two or odd divisors of $q-1,q+1$; in particular orders four, five and six are absent for odd $e$.

There is **no faithful $G$-curve $C$ with $C/U$ rational**. In genus zero an elementary abelian two-group of rank at least three cannot act faithfully: the centralizer of $z\mapsto-z$ consists of scalings and scaled inversions. In genus one the finite group of automorphisms is solvable. Otherwise put $g_0=g(C/G)$ and $\delta=2g_0-2+\sum(1-1/r_i)$ for its inertia orders. Riemann–Hurwitz gives $\delta>0$, hence $\delta\ge1/42$ (the classical Hurwitz bound, or minimize over the ordered triples starting with $(2,3,7)$ and the signatures of length at least four). On $G/U$ of size $n_0=q^2-1$ each involution fixes $q-1$ letters by the centralizer count, and all nonidentity odd elements are fixed-point free. If $a_2$ is the number of order-two branch values then
\[
2g(C/U)-2=n_0\delta-a_2(q-1)/2\ \ge\ (n_0-q+1)/42-2(q-1)>0,
\]
using $a_2/2\le\delta+2$. This proves the claim.

Now $H^{1,0}(W)^U=0$ since the cuspidal character on $U$ is the regular character minus one. A curve with nontrivial $G$-action dominated equivariantly by $W$ would be faithful by simplicity and have rational $U$-quotient by pullback of forms. Thus no such curve exists. Since $p_g\ge q-1$, the canonical map is nonconstant. Its image cannot be a curve: the induced action on the normalization would have to be trivial, forcing a scalar action on canonical sections since the image is irreducible and spans the ambient projective space. Hence $W$ is of general type. From now on take its smooth minimal model, on which the action is regular by uniqueness of the minimal model of a nonruled surface. Forms are unchanged.

### 2.2. A pencil extraction inequality

For a smooth minimal surface $W$ of general type with a faithful finite group of order $n$, put $k=K_W^2$, $v=k/n$, and let $R$ be the full divisorial ramification of $p:W\to Y_0=W/G$. Suppose the irregularity of a smooth resolution $Y\to Y_0$ is zero. The useful inequality is:
\[
\boxed{\qquad 3/\sqrt v<t< K_W R/k-1\qquad} \tag{2}
\]
forces a rational pencil on $Y$ with $d<2/t$ as defined below. If the lifted pencil on $W$ has connected general fibre of geometric genus $g$, then
\[
0<\frac{2g-2}{n}\le d+\frac{d^2}{v}<\frac2t+\frac4{vt^2}. \tag{3}
\]

Indeed, let $D_0=K_{Y_0}+B$ where the branch coefficient is $1-1/r$ for inertia order $r$. The quotient has $\mathbf Q$-Cartier Weil divisors (locally take a norm from the smooth finite cover), $K_W=p^*D_0$, and $R=p^*B$. Pull $D_0$ to $D$ on $Y$. This is nef and big with $D^2=v$, and, since exceptional terms pair to zero,
\[
(K_Y+tD)D=((1+t)k-K_WR)/n<0.
\]
The smooth cone theorem gives an irreducible rational curve $J$ with $(K_Y+tD)J<0$, $0<-K_YJ\le3$: see [Andreatta–Mella, Theorem 1.1.2](https://arxiv.org/pdf/math/0205224#page=6). Indeed $D$ is in the closed effective cone and $K_Y+tD$ is nonnegative on its $K_Y$-nonnegative part. Positive $J^2$ is impossible by index, since $DJ<3/t<\sqrt v$. A negative $J$ is a smooth $(-1)$-curve by adjunction. Contract it, writing $D=\pi^*D'-aJ$ with $a=DJ\ge0$, $ta<1$. The pushforward $D'$ stays nef by total transform, $(D')^2\ge D^2$, and
\[
(K_Y+tD)D=(K_{Y'}+tD')D'+a-ta^2.
\]
Thus strict negativity persists and the same argument applies. Picard number decreases, so one obtains $J^2=0$. It is smooth rational with $KJ=-2$. The sequence of $\mathcal O(J)$ restricted to $J$, and $H^1(\mathcal O)=0$, give a free pencil with connected general member. Pull it back through the contractions to $Y$. For its general member $F$, $d=DF<2/t$.

On $W$ take the moving curve $L$ of the lifted pencil. Resolving the map to $Y$ and using the projection formula gives $K_WL=n d$ (the pullback of $K_W$ there is also the pullback of $D$). For a resolution of the pencil by point blowups with base multiplicities $m_i$, including infinitely near ones, one has
\[
 L^2=\sum m_i^2,\qquad 2g-2=K_WL+\sum m_i,
\]
when the general fibre is connected. Since $K_W$ is nef and big, $K_WL>0$ for this moving class. By index $\sum m_i\le L^2\le (nd)^2/k$, giving (3). In particular one must not simply equate the fibre's canonical degree to $nd$ before resolving base points.

### 2.3. Applying the inequality

Write $P,A$ for the total complex multiplicities in $H^{2,0}(W),H^{1,0}(W)$, respectively, and $M=P-A$. Then
\[
 n=q(q^2-1),\qquad \chi(\mathcal O_W)=1+(q-1)M,\qquad
 n/1764\le k\le9(1+(q-1)M). \tag{4}
\]
The lower bound uses G. Xiao, *Bound of automorphisms of surfaces of general type II*, J. Algebraic Geom. **4** (1995), 701–793, as stated explicitly in [Hacon–McKernan–Xu, p. 1078, just after Theorem 1.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n3-p06-p.pdf#page=2): on a smooth projective surface of general type $|\mathrm{Aut}|\le42^2\operatorname{vol}(K)$, with volume $K^2$ on the minimal model. The upper bound is complex Miyaoka–Yau and Noether, $K^2\le3c_2$, $12\chi=K^2+c_2$; see [Gu–Sun–Zhou, introductory (1)–(2)](https://arxiv.org/pdf/1903.04158#page=1). In particular $M\ge q(q+1)/(9\cdot1764)-1/(q-1)>16$, so $M\ge17$.

For each involution $u$ the holomorphic Euler trace is $1-M$, since every cuspidal has trace $-1$ there. Write $R_u$ for its fixed curves and $N_u$ for the number of isolated fixed points. Then
\[
 K_WR_u=4(M-1)+N_u.
\]
For a direct derivation blow up the isolated fixed points. The quotient of the blowup by the involution is smooth, with double cover branched in a divisor of class $2L_0$ on the quotient $Z$. The Euler trace is $\chi(\mathcal O_Z)-\chi(\mathcal O_Z(-L_0))=-L_0(K_Z+L_0)/2$ by Riemann–Roch. By the double-cover canonical formula this is minus one quarter of canonical degree of the fixed curves upstairs, now $K_WR_u-N_u$. This derivation takes account of exceptional fixed curves. Distinct involutions share no fixed curve, by cyclicity of divisorial inertia. Nefness therefore gives
\[
 K_WR\ge4(q^2-1)(M-1),\qquad
 \frac{K_WR}{k}\ge\frac{4(q+1)(M-1)}{9(M+1/(q-1))}\ge\frac{4\cdot513\cdot16}{9(17+1/511)}>214.
\]
The quotient has irregularity zero by pullback, and $v\ge1/1764$. Thus $t=213$ works in (2). The lifted pencil has connected general fibre: its Stein base has a $G$-action, necessarily trivial by §2.1, and the invariants of its function field equal the pencil base field since the quotient pencil has geometrically connected general fibre. More explicitly, the relative algebraic closure of $\mathbf C(\mathbf P^1)$ in $\mathbf C(W)$ is $G$-stable, and its invariants are contained in $\mathbf C(Y)$ where the base field is relatively algebraically closed. Consequently the general fibre is a faithful connected $G$-cover of the rational quotient fibre and
\[
 0<\delta=\frac{2g-2}{n}<\frac{2}{213}+\frac{4\cdot1764}{213^2}=\frac{7482}{45369}<\frac16. \tag{5}
\]

**The terminal contradiction.** Riemann–Hurwitz now gives exactly three branch points. With four, the first positive degree is at least $1/6$ (replace one two by a three); five or more give at least $1/2$. The three orders are distinct: two twos give negative degree, two threes with a third $\ge7$ give at least $4/21$, and two orders $\ge7$ give at least $3/14$ even with a two. The missing orders four, five and six matter here.

The branch points on the generic rational quotient fibre are individually rational over the pencil field, distinguished by their orders. Use them as $0,1,\infty$ and shrink the smooth base open $B^\circ\subset\mathbf P^1$. Normalizing the quotient family in $\mathbf C(W)$, the cover off the sections is finite étale over $(\mathbf P^1\setminus\{0,1,\infty\})\times B^\circ$ after shrinking: this holds on the generic fibre and all extra vertical loci can be removed. Its monodromy to $G$ on the first fundamental-group factor is surjective by connectedness of the general fibre. The second factor commutes with the first, hence maps into the trivial center. The cover is therefore pulled back from one fibre, algebraically as well as topologically by finite étale comparison (equivalently take the connected component giving the graph in the fibre product). The field of $W$ is the field of a product of a curve with $\mathbf P^1$, impossible for general type. This finishes the exclusion, without assuming an initial pencil, an equivariant double plane, or finiteness on the original K3 model.

## 3. Rational and integral algebras, and the modular checks

For the remainder work purely in the permutation modules. Let $O=\mathbf Z[x]$, $x=\zeta_9+\zeta_9^{-1}$, $x^3-3x+1=0$. This is the full ring: the polynomial has discriminant $81$ and translating $x=y-1$ gives an Eisenstein polynomial at three. The reduction mod two is irreducible, so $O/2O=\mathbf F_8$. Write $R_c=\mathbf Z+2^c O$. The integral algebra here means $\mathrm{End}_{\mathbf Z G}(\mathbf Z[G/H])$, with the individual orbital matrices as its $\mathbf Z$-basis; $A_H$ is its image on the indicated multiplicity-one packet, **not** the entire commuting algebra. Over $\mathbf C$ the latter has matrix factors of sizes the fixed dimensions in §1, including a trivial factor. Over $\mathbf Q$ the conjugate order-nine scalar packet gives $E$. No Schur-index assumption is needed for this statement: use the rational orbit sum of its idempotents and complexify.

For a representative $g$ put $d_g=|H\cap gHg^{-1}|$. The exact scalar and the raw sum are
\[
 \lambda_g=\frac{a_g}{d_g},\qquad a_g=\sum_{h\in H}\chi_V(gh).
 \tag{6}
\]
Indeed the valency is $|H|/d_g$ and the matrix coefficient is the trace of $g$ times the averaging projector. Taking the transpose convention gives the same result since the character is real. The scalar is integral over $\mathbf Z$ and the raw sum is also in $A_H$. The central class sums give $1,-(q+1),0,-q(\theta(z)+\theta(z)^{-1})$ for the four types, by class size divided by degree. They span $\mathbf Z+qO$ since $1,x,x^2-2$ is an integral basis. Thus only two is at issue. The projected order is Galois-stable: entrywise squaring preserves the stabilizer up to conjugacy and squares the torus eigenvalues. All nonsplit tori are conjugate and the index-three dihedral subgroups in a fixed normalizer are conjugate by rotations since the rotation order is odd. Consequently $A_H=R_c$ once one knows $A_H\subseteq R_c$ and finds $y\in A_H$ with $(y-n_1)/2^c\bmod2\notin\mathbf F_2$ for some integer $n_1$. Indeed the order-three Frobenius on $\mathbf F_8/\mathbf F_2$ is irreducible (a fixed class would have $z^2+z\in\mathbf F_2$, forcing $z\in\mathbf F_2$); lift the two independent residual classes by Nakayama on $O_2/\mathbf Z_2$ and use $qO\subset A_H$.

On a Picard-one K3 an integral orbital preserves the primitive integral lattice $L$ and, by self-adjointness on $T$, its dual. The cyclic group $L^\vee/L$ has nonzero quotient by two. Thus the entire image order has a unital ring map to $\mathbf F_2$; in particular it cannot be $O$. Equivalently, a non-prime-field residue has three distinct Frobenius conjugates, none a root in the prime field. This argument neither assumes a maximal multiplier order nor divides an integral correspondence by an even integer.

### 3.1. Checking the separations of the draft

Reduce the parameter with $a=(q+1)/9$ and $k=a,2a$. In characteristic two on the defining module $D$, set $S_n=\operatorname{Sym}^nD$, $S_{-1}=0$. The character modulo two is the trace on $S_{k-2}\oplus S_{q-1-k}$: for eigenvalues $z,z^{-1}$ use $(z^{n+1}-z^{-n-1})/(z-z^{-1})$ away from one; at one use dimensions. On the nonsplit torus the integer weight multisets reduce modulo $q+1$ to one of every residue except $\pm k$. Indeed each interval in steps of two is injective modulo $q+1$, and the opposite parities cannot collide as the two maxima sum to $q-3$; $\pm k$ are omitted by parity and size. The convention for $k=1$ is essential at $q=8$.

For $0\le j<q$ let $D_j$ be the tensor of the twists of $D$ at the one-bits of $j$. The upper translations act by polynomials in the translation variable of degree at most $j<q$, so fixed vectors are killed by each individual raising operator (coefficient of $t^{2^i}$). Their line is the highest tensor. Every nonzero submodule has a fixed vector for this two-group, and lower translations of the highest tensor generate all basis tensors by coefficient extraction. The highest torus character separates the labels except $0,q-1$, distinguished by dimension. For the symmetric powers the odd step gives $D\otimes S_l^{(1)}$ in degree $2l+1$, and the even step has factors $S_l^{(1)},S_{l-1}^{(1)}$ in degree $2l$, by even-even monomials and the odd-odd quotient (determinant one). Therefore $D_j$ occurs once in $S_n$ precisely for $n=j+2b'$ with $b'\ge0$ bitwise disjoint from $j$, and not otherwise: at a one-bit of $j$ the odd step forces the current bit of $b'$ to be zero; at a zero-bit the two choices specify that bit. This is a composition calculation, not a direct-sum claim in even degree.

If one label has different multiplicity parity and nonzero norm $N_j=\sum_{h\in H}D_j(h)$, the two reduced sums on $gH$ differ somewhere. Indeed the group algebra over $\overline{\mathbf F}_2$ surjects onto the product of the matrix algebras of the distinct simples by passage to the semisimple quotient, and the matrix trace pairing is nondegenerate. The two functions are squares of one another, giving a residue outside $\mathbf F_2$.

* For the index-three dihedral subgroup put $m=(q+1)/3$. The only relevant torus weights for the rotation norm are $0,\pm m$, each occurring once. Only the trivial simple has zero weight: sums of signed distinct binary powers are nonzero and of absolute value at most $q-1$ unless empty. An inversion interchanges the two nontrivial weight spaces, so precisely one simple carries both and its norm is nonzero. For $k=a$ that label is even, for $k=2a$ odd: the small term cannot contain $\pm m$, and the large term has the stated weight parity **before** reduction modulo $q+1$. Each simple has integer weights all of the label's parity. The two labels cannot reappear in the opposite module since they carry those weights. This proves the second row of (1).
* For $3\nmid f$ take $j=6(q-1)/7$, repeating $110$. In $S_{q-1-a}$, $b'=(q-8)/63=8(1+64+\cdots+64^{(f-3)/2})$ for $f\ge3$, zero for $f=1$. These bits are disjoint from $j$. The two small terms are below $j$, and $q-1-2a$ is odd. Modulo $f$, each digit occurs twice among the one-bits of $j$, since $0,f,2f$ have different residues mod three. The coefficient $x_0^{s-1}w_0^{s-1}$ on matrices $\left(\begin{smallmatrix}x_0&y_0\\z_0&w_0\end{smallmatrix}\right)$ then sums to one: for nonzero $x_0,w_0$ the equation $y_0z_0=x_0w_0-1$ has $s-1$ or $2s-1$ solutions, both odd. This proves the third row. It does not extend to $3\mid f$.

### 3.2. The full torus really gives conductor two

Set $K=\mathbf F_q$, $K'=\mathbf F_{q^2}$, and identify $T_0=\mu_{q+1}$ acting by multiplication on $K'$. Define
\[
 F(t)=-\sum_{z\in T_0,\,z+z^{-1}=t}\theta(z),\qquad
 \chi_V(g)=F(\operatorname{tr} g)+q[ g=1]. \tag{7}
\]
In particular $F(0)=-1$. Write a determinant-one $K$-linear map as $y\mapsto uy+vy^q$; its determinant is $N(u)+N(v)$ and its trace $\operatorname{Tr}(u)$, by the two conjugate coordinates. Write $u=c z_0$ with $c\in K^\times,z_0\in T_0$ if nonzero; every $c$ is possible by norm surjectivity. For the full torus the raw sum is
\[
 a_g=-1+2\sum_{t\in\mathcal N} F(ct)+q[g\in T_0],\quad
 \mathcal N=\{t\ne0:\operatorname{Tr}_{K/\mathbf F_2}(1/t)=1\}.
\]
Indeed the nonzero traces from $T_0$ occur twice and are exactly the nonsplit quadratic traces, by the Artin–Schreier criterion. For $u=0$ the sum is $-(q+1)$. Since $d_g$ is odd, this proves containment in $R_1$.

Modulo two the middle sum without its factor two is the additive polynomial
\[
 U(c)=\sum_{x_0\in K^\times}\operatorname{Tr}_{K/\mathbf F_2}(c/x_0)\overline F(x_0).
\]
Write $p_n(X)=\sum_j\binom{n-j}{j}X^{n-2j}$ in characteristic two for the symmetric-power trace polynomial, with $p_{-1}=0$. Thus $\overline F=p_{a-2}+p_{q-1-a}$ on $K$. By summing powers over $K^\times$, the coefficient of $c^{2^i}$ in $U$ is the coefficient of $X^{2^i}$ in that polynomial of degree $<q-1$. For $X$ this is zero ($a\equiv1\bmod8$, including $a=1$); for $X^4$ it is one since $n=q-1-a\equiv6\bmod16$ also at $q=8$, and $\binom{(n+4)/2}{4}$ is odd. The coefficients are in $\mathbf F_2$ and not all equal, so $U^2\ne U$ as functions on $K$ by cyclically shifting the powers of two. Hence $(a_g+1)/2$ has non-prime residue for some $g$, proving the first row.

## 4. The last subfield: computing the actual conductor

Assume henceforth $f=3b$ odd, $s=2^f$, $q=s^3$, $k_0=\mathbf F_s\subset K$ and $H=\mathrm{SL}_2(k_0)$. We will show
\[
 a_g\in 2^{2b}O\quad\text{for all }g,\qquad
 \lambda_g\equiv\begin{cases}0&d_g\text{ odd},\\-1&d_g=s,\\1&g\in H\end{cases}\pmod{2^{2b}O}. \tag{8}
\]
The last two cases require computing orbitals, not reducing a raw sum and cancelling a power of two. There is a non-prime leading residue after subtracting $-1$ and dividing by $2^{2b}$ for some $d_g=s$.

### 4.1. Fourier expansions and a digit lemma

Choose Teichmüller lifts $[z]$ in the unramified dyadic extension with residue field $K'$ and take $\theta(z)=[z]^{-a}$, up to conjugacy. For a finite binary field $L$ let $\psi_L$ be the additive character from the absolute trace and set
\[
 G_L(r)=\sum_{x_0\in L^\times}[x_0]^{-r}\psi_L(x_0),\qquad
 G_L(r)/2^{w(r)}\equiv1\pmod2,
\tag{9}
\]
where $w$ is binary weight of the least nonnegative representative modulo $|L|-1$. For completeness $G_L(0)=-1$. For $|L|>2$, expanding $\psi_L(x_0)=1-2\operatorname{Tr}(x_0)$ with trace as a bit gives $G_L(1)/2\equiv1$ by summing $x_0^{-1}\sum_i x_0^{2^i}$. Frobenius gives all single bits. For nonzero disjoint $r_1,r_2$ with $r_1+r_2<|L|-1$, the product of the Gauss sums equals $G_L(r_1+r_2)$ times the Jacobi sum, by grouping by the sum of the two arguments (zero contributes zero). Mod two the latter sum is $\binom{|L|-1-r_2}{r_1}=1$ by expanding $(1+x_0)^{|L|-1-r_2}$ and summing against $x_0^{|L|-1-r_1}$. This proves (9) by induction.

Let $\mathcal R$ consist of the integers $0<r<q^2-1$ congruent to $a$ modulo $q+1$. They run bijectively through the residues modulo $q-1$. The decomposition $(K')^\times=K^\times\times T_0$ gives, for $t\ne0$,
\[
 B(t)=\sum_{z\in T_0}\theta(z)\psi_K(t(z+z^{-1}))
 =\frac{1}{q-1}\sum_{r\in\mathcal R}G_{K'}(r)[t]^r. \tag{10}
\]
Indeed multiplication by $[t]^{-r}$ and summation gives the corresponding Gauss sum. Also $B(0)=0$.

We need two inequalities:

1. If $r\in\mathcal R$, then $w(r)\ge f$. If also $s-1\mid r$ then $w(r)\ge5b$.
2. For $i,j$ modulo $q-1$ and $l$ modulo $s-1$, if
\[
 r+2i+(s+1)j\equiv0\pmod{q-1},\qquad l\equiv i+j\pmod{s-1},
\]
then $w(r)+w(i)+w(j)+w(l)\ge8b$.

Here are the digit details, including the equality needed later. Write $r=L+qU_0$ with two $3f$-bit halves. Delete every common bit from both halves, obtaining $r'=L'+qU'$ still in $\mathcal R$. First work with disjoint halves. Then $L'-U'\equiv a=\sum_{h=0}^{f-1}(-1)^h8^h\pmod{q+1}$. Put $N=q-1-L'-U'$. Its bits are exactly the unused positions of the signed representation $L'-U'$. In successive three-bit blocks, read low bit first, $N$ is a cyclic concatenation of
\[
 011,\quad 001,\quad 000,\quad\text{or the two-block piece }000,111.
\tag{11}
\]
To see this, let $d_h$ be the signed digit in a block, a sum of $1,2,4$ with coefficients $0,\pm1$. Writing $L'-U'-a=t_0(q+1)$ gives $t_0=0$ or $-1$. The base-eight carries $C_0=-t_0$, $C_{h+1}=(C_h+d_h-(-1)^h)/8$ are integral by the congruence and $C_f=t_0$. Thus $c_h=(-1)^h C_h$ is cyclic and $(-1)^h d_h=1-c_h-8c_{h+1}$. From $c_h=0$ the possibilities are $1,-7$, from $c_h=1$ only zero. The representations of one are $(1,0,0),(-1,1,0),(-1,-1,1)$, and $-7$ forces zero in the next block. This proves (11) and $w(r)\ge w(r')\ge f$.

Fold the bits of $N$ modulo $f$, writing $m_u\in\{0,1,2,3\}$ for the count in position $u$ and $p(N)=\#\{u:m_u\ge2\}$. Put $w_0=w(N\bmod(s-1))$. The useful sharper estimates are
\[
 p(N)-w_0\le b,\qquad w(N)-2w_0\le4b. \tag{12}
\]
For a short finite arithmetic certificate group the $f$ positions in $b$ triples $(x,y,z)$, low first. By (11), $0\le x\le y\le z\le3$ and the next $x'$ satisfies $x'\le3-z$. In folding modulo $8^b-1$, take the cyclic carries $h,h'$ so $x+2y+4z+h=u+8h'$, $0\le u<8$. They lie in $0,1,2$: start with the quotient of $\sum (x+2y+4z)8^j$ by $8^b-1$, which is at most two since the all-three pattern is forbidden, and ordinary carrying ends with this same quotient. The output digits give the least residue, including zero.

Use potential $P(x,h)$, rows $x=0,1,2,3$ and columns $h=0,1,2$, and put $V=\#\{\text{entries of }(x,y,z)\ge2\}-w(u)-1$, $W_0=x+y+z-2w(u)-4$. The two right-hand matrices give the maxima of $V+P(x',h')$ and $W_0+P(x',h')$ respectively:
\[
 P=\begin{pmatrix}1&0&0\\0&1&0\\2&0&2\\1&1&0\end{pmatrix},\quad
 M_V=\begin{pmatrix}1&0&0\\0&0&-1\\1&0&2\\0&0&-1\end{pmatrix},\quad
 M_W=\begin{pmatrix}1&-1&0\\0&1&-1\\2&0&2\\1&1&-1\end{pmatrix}.
\]
These small tables can be computed entrywise by taking $z=x,\ldots,3$, $y=x,\ldots,z$, $h'=\lfloor(x+2y+4z+h)/8\rfloor$, and adding $\max_{0\le x'\le3-z}P(x',h')$ to each score. Both are bounded by $P$, proving (12) by telescoping. For the second score equality transitions all end at $(0,2)$ except the additional possibility $(2,2)\xrightarrow{222}(1,2)$; state $(1,2)$ has strict inequality. From $(0,2)$ the equality triples are exactly $013,033$, both returning to $(0,2)$. Thus equality in the second estimate requires precisely those triples, with output digits $0,4$ respectively.

If $r$ had $c$ common bits removed at indices $a_1,\ldots,a_c$ and $s-1\mid r$, then $N\equiv2\sum 2^{a_i}\pmod{s-1}$, so $w_0\le c$ by cyclic carrying. Hence $w(r)=3f-w(N)+2c\ge5b$. For inequality 2 above, deleting a common bit at index $a_i$ and adding $2^{a_i}$ to both $i$ and $l$ preserves the congruences and cannot increase the total weight. We may therefore assume disjoint halves. Now $N\equiv2i+(s+1)j\bmod(q-1)$ and $w(l)=w_0$. Each bit of $i$ supplies one bit and each bit of $j$ two in the same folded position. Carrying two bits to the next position cannot increase the sum of the ceilings of half the folded counts (one term drops by one, the next increases by at most one). Reducing an all-ones zero residue to zero can only decrease it. Hence
\[
 w(i)+w(j)\ge\sum_u\lceil m_u/2\rceil=w(N)-p(N).
\]
Using $w(r)=3f-w(N)$ now gives inequality 2 by (12).

### 4.2. All raw sums

Let $M(t)=\operatorname{Tr}_{K/k_0}(tg)$ entrywise. Fourier inversion of (7) yields
\[
 a_g=q[g\in H]-\frac1q\sum_{t\in K^\times} B(t)\sum_{h\in H}\psi_{k_0}(\operatorname{tr}(M(t)h)).
\]
For any two-by-two $M$ over $k_0$ the inner matrix sum is
\[
 s^3[M=0]+s\sum_{v\in k_0^\times}\psi_{k_0}(v+\det M/v).
\]
Indeed impose determinant one by additive orthogonality; for nonzero multiplier $v$ summing the two pairs of entries in the determinant gives $s^2\psi_{k_0}(\det M/v)$ before the orthogonality divisor $s$. The zero-matrix term after division by $q=s^3$ is divisible by $2^f$ by (9)–(10). Also
\[
 \det M(t)=\operatorname{Tr}_{K/k_0}(t^2+\gamma t^{s+1}),\qquad \gamma=\operatorname{tr}(g^{-1}g^{(s)}),
\]
by the three diagonal and three mixed terms of the determinant; $g^{(s)}$ means entrywise $s$-power.

In the remaining term substitute $t=vx_0$. Apart from $s^{-2}$ and sign we sum
\[
 B(vx_0)\psi_{k_0}(v)\psi_K(vx_0^2)\psi_K(v\gamma x_0^{s+1})
\]
over $v\in k_0^\times,x_0\in K^\times$. Expand $B$ using (10) with exponent $r$, and the three additive characters by multiplicative Fourier inversion with exponents $l,i,j$ respectively (if $\gamma=0$ the last factor is simply one, $j=0$). The coefficients are Gauss sums divided by odd orders, times units. Summing the powers forces
\[
 r+2i+(s+1)j=0\bmod(q-1),\qquad r+l+i+j=0\bmod(s-1),
\]
so $l=i+j\bmod(s-1)$. The second digit inequality and (9) give valuation at least $8b-2f=2b$. This proves the first assertion of (8), and suffices when $d_g$ is odd.

### 4.3. Even intersections and sharpness

For $g\notin H$, the intersection defining $d_g$ is the centralizer in $H$ of $g(g^{(s)})^{-1}\ne1$. If it has even order, conjugate an involution in it by $H$ to be an upper translation. The centralizer of that involution in $G$ consists of translations, so $g(g^{(s)})^{-1}$ is a nonidentity translation and $d_g=s$. The bottom row of $g$ then lies in $k_0$; matching it by a matrix of $H$ shows that the double coset is represented by $u(c)=\left(\begin{smallmatrix}1&c\\0&1\end{smallmatrix}\right)$, $c\notin k_0$.

For $h=\left(\begin{smallmatrix}x_0&y_0\\z_0&w_0\end{smallmatrix}\right)$ with $z_0\ne0$, each $z_0$ and $x_0+w_0$ occurs $s$ times; $z_0=0$ contributes $-s$ to the sum since only $x_0=w_0=1$ contributes. Also $\sum_{t\in k_0}F(t)=0$ by the nontrivial restriction of $\theta$ to $\mu_{s+1}$. Consequently, with $L_c=k_0+k_0c=\ker\operatorname{Tr}_{K/k_0}(\alpha\,\cdot)$,
\[
 \lambda_{u(c)}=-1+\sum_{t\in L_c}F(t)
 =-1-\frac{s-1}{s(q-1)}\sum_{\substack{r\in\mathcal R\\s-1\mid r}}G_{K'}(r)[\alpha]^r. \tag{13}
\]
Here $\alpha$ ranges over nonzero trace-zero elements up to $k_0^\times$, since the planes contain one. The first digit inequality now gives valuation at least $5b-f=2b$ after subtracting $-1$. For $g\in H$ the scalar is one. This establishes all of (8). In particular every orbital scalar reduces to its valency mod two.

For sharpness, by (9) the leading residue of $(\lambda_{u(c)}+1)/2^{2b}$ is the sum of $\alpha^r$ over precisely the weight-$5b$ terms of (13). Equality in the proof of the digit bound requires triples $013$ or $033$ for the disjoint complement and $c_{\rm del}=w_0$ deleted pairs. There are no carries among the $c_{\rm del}$ shifted pair positions modulo $f$, since each carry drops weight. Hence exactly one pair was deleted at a middle position of each $033$ triple (the output digit there is four), and none elsewhere. With $x=0$ in every triple there are no $111$ blocks in (11), so all signed digits are uniquely determined by the unused bits, with the prescribed alternating sign. For $013$ one row has unused bits $011$ and the other two $001$; for $033$ all three have $011$ and the middle pair is reinserted in one of them. All choices are independent.

Explicitly put $D_0'=1+s+s^2$. In each block $h=0,\ldots,b-1$, the contributions to $r\bmod(q-1)$ are $8^h$ times
\[
 3D_0'-2s^j\quad\text{or}\quad D_0'+4s^j,\qquad j=0,1,2.
\]
Indeed $r\equiv L+U_0$ and these are exactly the low and middle bits just listed, including both copies of a reinserted bit. Conversely every such choice gives $s-1\mid r$ since both expressions are seven mod $s-1$ before weighting and $7\sum_h8^h=s-1$. Write $\alpha_0,\alpha_1,\alpha_2$ for the $s$-conjugates of $\alpha$, and $e_2,e_3$ for the second and third elementary symmetric functions. The one-block sum equals
\[
 e_3^3\sum_j\alpha_j^{-2}+e_3\sum_j\alpha_j^4=e_3 e_2^2
\]
since the first symmetric function vanishes. Therefore the leading residue is
\[
 (e_3 e_2^2)^{(s-1)/7}\in\mathbf F_8. \tag{14}
\]
This is nonzero: $e_2=0$ would imply $\alpha^3\in k_0$ and hence $\alpha\in k_0$ since cubing is bijective on both fields ($f$ odd), contrary to nonzero trace-zero. It is not always one. Take a $k_0$-basis $p_0,p_1$ of the trace-zero plane and substitute $\alpha=p_0+tp_1$ for $t\in k_0$. Its three conjugates are linear in $t$; the polynomial $e_3 e_2^2$ has degree exactly seven by nonvanishing at $p_1$. The polynomial in (14) has degree $s-1$ and cannot be one at all $s$ arguments. A residue outside $\mathbf F_2$ is thus attained. The Galois-stability argument of §3 proves $A_H=R_{2b}$, completing (1).

This last calculation explains the limit of the modular method: even after all even stabilizer intersections are divided out correctly, the last subfield does not violate the dyadic character test. It is the geometry of the whole Galois closure in §2 that rules it out.
