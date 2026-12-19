# IX.86a · Split products: connected monodromy from the period differential, propagation, and fixed pencils

The claims for arbitrary partitions hold on the ordered parameter spaces. There is a proof of **connected monodromy and Hodge exhaustion without a discriminant calculation**, even for the initial fully split families. It needs only the first period differential at one Fermat point in the ordinary case. In the cyclic case the initial group is again a first-order calculation, but some of the old algebraic classes can be invisible to first order at **every** pure split point. Section 6 gives the exact order required at Fermat, including a uniform lower bound elsewhere. In particular the sextic sign character for a cubed quadric really needs order two.

The group calculation below is independent of a separate integral saturation argument. It proves the rational statement and identifies exactly the lattice whose saturation is needed. Section 8 gives the stronger conclusion with general fixed products and only one moving scalar, or even one prescribed coefficient direction.

## 1. Statements and dimensions

Use complex hypersurfaces of degree $d\ge4$ in $\mathbf P^5$. Take either
\[
 F=P+Q+R,\qquad\text{or}\qquad F=P+Q+w^d-A^m,\quad n=d/m,\quad m\mid d.
\]
In the first case each summand is a product of independently variable forms of positive degrees summing to $d$. In the second, $P,Q$ are such products in the five variables other than $w$, and $A$ is an independently variable form of degree $n$ in those five variables. Use the ordered affine tuples on their smooth open. The three lists of factors are $(p_i),(q_j),(r_k)$ of lengths $u,v,s$; cyclically $s=m$ and $r_k=w^n-\xi_k A$, $\xi_k\in\mu_m$. Call their degree lists $a,b,e$.

Use $H=H^4_{\rm prim}(X,\mathbf Q)$ with the middle pairing, $L\subset H$ the span of the primitive projections of $Z_{ijk}=V(p_i,q_j,r_k)$ and $W=L^\perp$ **inside $H$**. Work where these are proper complete intersections; this includes the point below. In fact if all three lengths are at least two, failure of expected height would force a common zero with the three complementary products, a singular point of $X$. If a length is one, its labels on the proper open are ambient and $L=0$. Passing from a smooth connected parameter variety to any nonempty Zariski open surjects on fundamental groups by transversality, so the group statements are unaffected by these conventions. On the proper open regular sequences give flat relative cycles, hence fixed cohomology classes. Write
\[
 B_d=\frac{(d-1)^5+1}{d},\qquad \ell=(u-1)(v-1)(s-1).
\]
Then:

* $\dim H=(d-1)B_d$, $\dim L=\ell$. The maximal finite-monodromy subspace of $H$ is exactly $L$, fixed pointwise. On the ordinary $W$, the connected complex algebraic monodromy is $SO(W_\mathbf C)$.
* Cyclically there is no primitive trivial character; indexing pullback by $w\mapsto\zeta_d w$, the nontrivial character ranks are
\[
 \dim H_j=B_d,\qquad \dim W_j=B_d-(u-1)(v-1)\mathbf 1_{n\mid j}\quad(1\le j<d).
\]
The connected complex group on $W_\mathbf C$ is the **product** of $SL(W_j)$ for $1\le j<d/2$, acting contragrediently on $W_{d-j}$, and $SO(W_{d/2})$ if $d$ is even. No additional separation assumption for repeated ranks is needed.
* At a very general tuple the rational degree-four Hodge group is $\mathbf Qh^2+L$. Its integral version is the saturation of $\mathbf Zh^2+\sum\mathbf Z[Z_{ijk}]$. Consequently a unit-intersection proof of saturation at the fully split equation gives integral exhaustion for every partition, as explained in §2. Neither a finite-index assertion about the arithmetic monodromy group nor trivial monodromy of individual labels on an unordered quotient is intended.

For comparison, [IX.84](../proofs/ix-pfaff-monodromy.md) and [IX.85](../proofs/ix-cyclic-contact.md) use the topology of meridians to get the initial large group. Here the first-order calculation supplies the individual simple Lie algebras already **supported on their own factors**, and is valid even for a family merely having the stated tangents. The contact-surface theorems do not directly apply to a grid of pairwise factor intersections: members sharing a factor can meet in curves.

## 2. The separated point, labels and ranks

Put $c=d-2$ and partition the six coordinates into $(x,y),(r,t),(z,w)$. Use
\[
 P_0=x^d+y^d,\qquad Q_0=r^d+t^d,\qquad R_0=z^d+w^d
\]
ordinarily, and $A_0=z^n$, so the third summand is $w^d-z^d$, cyclically. Group the distinct binary roots in blocks of the prescribed degrees, with the prescribed cyclic blocks in the third pair. This is smooth. In the Fermat Jacobian ring the basis is the monomials with each exponent in $[0,c]$. The primitive cohomology has a basis indexed by
\[
 \mathcal V=\{\alpha\in\{0,\ldots,c\}^6:\ |\alpha|+6\equiv0\pmod d\}.
\]
Degree $(q+1)d-6$ represents type $(4-q,q)$. These statements and the derivative by multiplication below are the Griffiths residue calculation ([Griffiths, *On the periods of certain rational integrals I*, §8](https://doi.org/10.2307/1970746); [Deligne, *Théorie de Hodge III*, §9.2](https://translations.thosgood.net/hodge-theory/hodge-theory-iii/9.2-hodge-theory-of-smooth-hypersurfaces-following-Griffiths.html)). Each monomial line has distinct diagonal phase character $(\alpha_i+1)_i$ modulo $d$, so the actual Hodge decomposition identifies the associated graded lines unambiguously. The Hodge metric makes the lines mutually orthogonal. The bilinear polarization pairs $\alpha$ with $\alpha^*=c\mathbf1-\alpha$ and no other index. In the cyclic case $j=\alpha_w+1$; summing five nonzero residues to $-j$ gives $B_d$ possibilities by the roots-of-unity filter. This also counts the ordinary primitive space by summing over $j$.

Call an index **balanced** if all three pair sums are $c$. Their span $K$ is exactly the span of the primitive planes from the full binary grid. Indeed for a primitive $(2,2)$ class $\gamma$ write
\[
 \lambda_\gamma(D)=\int_\gamma\operatorname{Res}\frac{D\Omega}{F_0^3},\qquad \deg D=3c.
\]
This factors through the Jacobian ring and is injective as a map from primitive $(2,2)$ vectors to functionals. For a grid plane, each defining linear form kills this functional as an ideal generator: vary $F$ by the form times an arbitrary form of degree $d-1$, keeping the plane, and differentiate the pole-two periods with arbitrary numerator of degree $2d-6$. Products span the required degree. Modulo those linear forms and the Fermat partials there are three remaining coordinates each capped at $c$, so the functional vanishes outside balanced degree and on it is proportional to evaluation at the three binary roots. It is nonzero: the primitive square is $[H^2](1+H)^3/(1+dH)-1/d=(d-1)^3/d$. In each pair any $d-1$ evaluations on degree $c$ are independent. This proves the assertion, including the rationality of $K$. In each character its dimension is $(d-1)^2$.

Summing the plane classes in any slot gives the product of the degrees of the other two equations times $h^2$ (for the fully linear grid just $h^2$). Thus modulo $h^2$ the full label module is the tensor product of three copies of the free group $\mathbf Z^d/\mathbf Z\mathbf1$, by the preceding rank calculation. Grouping the factors replaces a generator by the sum over its block, with scheme multiplicities by additivity of Cartier divisors. The block-sum embedding $\mathbf Z^u/\mathbf Z\mathbf1\to\mathbf Z^d/\mathbf Z\mathbf1$ is split over $\mathbf Z$ by selecting a representative in each block, and likewise for the other lists. Tensor the splittings. Thus **if the full grid together with $h^2$ is primitive in integral cohomology**, so is the grouped lattice; one can check the full grid in the ordinary family even for the cyclic Fermat fibre. Transport in the proper smooth open gives the assertion everywhere there. This deduction does not mistake a Gram determinant for saturation.

The primitive rational label space is the tensor of the three block spaces, of dimension $\ell$. Cyclically the third factor is the reduced permutation module on $m$ letters, with deck action factoring through $\mu_m$; it contains precisely $j$ divisible by $n$, each once. For another check, the grouped primitive Gram matrix on the redundant grid is
\[
 \frac1d\bigotimes_{v\in\{a,b,e\}}\left(d\operatorname{diag}(v)-vv^t\right)
\]
with the three factors taken in order, including repetitions. For the linear grid, independent permutations of each list preserve the Gram matrix by reordering the ordinary parameter tuple and transporting along the connected smooth open. The zero-sum relations and the computed diagonal therefore determine all entries; then sum over blocks. In particular $K$ and $L$ are positive definite on real points.

Write $U=K^\perp\subset H$ at Fermat. Its cyclic character dimension is
\[
 B_d-(d-1)^2=(d-2)((d-1)^3-1)\ge52,
\]
and its ordinary dimension is $d-1$ times this number. In particular all orthogonal Lie algebras later used for simplicity have dimension of the standard module at least five. Also $B_d>4(d-1)^2$, since $(d-1)^3>4d$ for $d\ge4$.

## 3. Why infinitesimal period operators lie in the monodromy Lie algebra

Let $G$ denote the identity component of the complex Zariski closure of monodromy on primitive cohomology of a smooth projective family over a smooth connected complex algebraic base. This is semisimple by [Deligne, *Théorie de Hodge II*, (4.2.9)(a)](https://www.numdam.org/item/PMIHES_1971__40__5_0/) (also [translation](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.2-the-semi-simplicity-theorem.html#ii-4.2.9)), applied first to all middle cohomology and then to its primitive image. Pass to the finite étale cover killing components. The $G$-invariants in any tensor construction on $H$ and $H^\vee$ form a constant Hodge structure, by [Deligne (4.1.2)](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html#ii-4.1.2) on fibre powers and the polarization. In particular each Hodge component of an invariant tensor extends flatly with its type unchanged. Differentiation of the Hodge filtration now shows that the Higgs operator $M_\delta$ of any tangent $\delta$, viewed via the Hodge decomposition as a type $(-1,1)$ endomorphism, kills every invariant tensor by the tensor derivation rule.

Thus $M_\delta\in\mathfrak g=\operatorname{Lie}G$. Here is the stabilizer argument explicitly. $G$ is closed in $\operatorname{End}(H_\mathbf C)$ since it preserves a nonsingular form. Take the space $I$ of equations of $G$ of degree at most a bound large enough to generate the vanishing ideal. In the representation by left translation on polynomials of bounded degree, the stabilizer of the line $\bigwedge^{\dim I}I$ is precisely $G$: it is the stabilizer of $I$, hence of $G$ as a subset under left translation. The line is fixed pointwise by semisimplicity. These polynomial and exterior-power representations embed into finite sums of tensor constructions. Their fixed vector is annihilated by $M_\delta$, proving the inclusion. The Hodge-metric adjoint $M_\delta^\dagger$ also belongs: $M_\delta$ is skew for the bilinear polarization and the Weil operator conjugates it to its negative, so its metric adjoint is its complex conjugate for the real structure. The Lie algebra is defined over the reals. Equivalently apply conjugation to the tensor argument.

This step uses an **algebraic** base; nonzero period differentials alone give no such monodromy conclusion on a contractible analytic disc.

## 4. The fully split Lie algebra from one first jet

The argument only needs these equation tangents at the separated point, modulo the Jacobian ideal:

* Ordinary: for each of the three pairs, all monomials of degree $c+1=d-1$ in that pair times **any** one of the six coordinates.
* Cyclic: for the first two pairs the same, but only times one of the five coordinates other than $w$.

Call the indicated pairs and coordinates active. They are present in every partition family: $P_0/L$ for the $d$ distinct roots $L$ form a basis of the binary degree $d-1$ by evaluation; varying the grouped factor containing $L$ by its other factors times a linear form supplies the desired tangent. Similarly for $Q_0,R_0$ when active. No derivative in $A$ is needed here.

For a surviving tangent monomial of exponent $g$, the operator $M_g$ sends the line $\alpha$ to $\alpha+g$ by a nonzero scalar if all caps permit, and to zero otherwise. Indeed differentiation of a pole $q+1$ gives multiplication by $-(q+1)$ times the tangent on the associated graded. For each $g$ the arrows form a matching: a source has active pair sum at most $c-1$ and a target has that sum at least $c+1$. A fixed shift gives at most one predecessor and one successor. All balanced indices are isolated. Complementation gives the dual arrow $\beta^*\to\alpha^*$ to $\alpha\to\beta$; an arrow cannot equal its dual, since its endpoints have consecutive pole orders whereas complementary pole orders sum to six. No nonbalanced index equals its own complement.

The claim is that the $M_g$ and their adjoints generate on $U$ the whole ordinary $\mathfrak{so}(U_\mathbf C)$, or the sum of the separate $\mathfrak{sl}(U_j)$ with the dual actions and the sign $\mathfrak{so}(U_{d/2})$ when present, acting trivially on $K$. Here are details of connectivity, separation of one individual arrow per factor, and enlargement. In particular no assumption of a reflection orbit or of pairwise different character ranks enters.

### 4.1. Connectivity

Disregard the arrow orientation. Ordinarily the graph on the nonbalanced indices is connected. Cyclically it is connected for each fixed $\alpha_w$. To see this let $N=6$ or $5$ be the number of active coordinates, and $D$ their total degree. Its permitted levels in $[0,Nc]$ form a progression of difference $d$. For cyclic indices, if both active pair sums are $c$ the last pair must also sum to $c$: that sum is congruent to $c$ modulo $d$ and lies in $[0,2c]$. Thus every remaining vertex has a low active pair (sum $<c$) or a high one (sum $>c$).

At fixed $D\le Nc-d$ all vertices with a specified pair low are connected, allowing excursions to the next level. An elementary transfer $\alpha'=\alpha-e_i+e_j$ has the common upper neighbour $\alpha+e_j+\rho=\alpha'+e_i+\rho$ if $\rho$ of degree $c+1$ fits in the low pair after adding $e_j$. This is possible if the pair sum after that addition is $\le c-1$. First move units out of the pair until its sum is $\max(0,D-(N-2)c)\le c-2$. At that minimum any two distributions in the pair, and any distributions of the outside total, connect by transfers within each set of coordinates. Reverse the initial moves as needed. All common neighbours have the pair high, not balanced.

The lowest level $D<d$ is connected: there must be a low pair, and the low sets for any two distinct pairs meet since their combined capacity with all remaining coordinates is $Nc-2(c+1)\ge d-1$. Induct up the levels. Every high pair at $D\ge d$ allows a downward arrow: remove $c+1$ in the pair and one more unit anywhere. A specified low set at an intermediate level $d\le D\le Nc-d$ meets the high set of a different pair, since the possible totals cover $[c+1,(N-1)c-1]$. Thus it too attaches to the previous level. At the highest level $D>Nc-d$ every vertex has a high pair, since otherwise $D\le3c$ in either setting, and $3c\le Nc-d$. This proves connectivity.

### 4.2. Isolating an arrow, including its character

Choose a Hodge-orthonormal monomial basis, adjusted by phases so the bilinear pairing between dual nonbalanced basis vectors is one. This is possible since conjugation exchanges the two unit lines and the Weil operator has absolute value one. Put $D_g=[M_g^\dagger,M_g]$. These are commuting diagonal matrices, positive on sources, negative on targets, zero elsewhere. More precisely the relevant diagonal entries are the squared arrow norms and their negatives. For an arrow $\alpha\to\beta$ of $M_h$, attach the numbers $\Delta_g=D_g(\alpha)-D_g(\beta)$. They are the negatives of the simultaneous $\operatorname{ad}D_g$ eigenvalues. Dual arrows have identical numbers by skewness. Joint eigenspace projection of $M_h$ is allowed inside the Lie algebra, by polynomial interpolation in the commuting adjoint operators.

Take $h=x^cyr$, denoting shifts by their monomials, and the following source in the order $(x,y,r,t,z,w)$:
\[
 \alpha=(0,0,p,0,Z,S),\qquad
 \begin{array}{c|ccc}
 &p&Z&S\\\hline
 \text{ordinary}&d-4&c&0\\
 \text{cyclic }1\le j\le d/2&d-3-j&c&j-1\\
 \text{exception }(d,j)=(4,2)&1&0&1
 \end{array}
\]
where the last row replaces the cyclic row in its exceptional case. All have total $2d-6$, $0\le p<c$; write $\beta=\alpha+h$. We show the joint eigenvalues select exactly this arrow and its dual, even when considering **all** characters at once.

For any arrow of $M_h$ the source has $x$ exponent zero, $y$ exponent $a\in[0,c-1]$, and $r$ exponent $<c$. For $g=x^{c+1-i}y^i v$, $1\le i\le c$, with active outsider $v$, write $\Delta_{i,v}$. The source can only contribute as source for $g$, the target only as target. Thus $\Delta_{c,r}>0$ exactly for $a=0$ or $a=c-1$. Interchange with the dual arrow if necessary to take $a=0$. The target now has $(x,y)$ exponents $(c,1)$.

For each active outsider $v\ne r$, $\Delta_{c,v}>0$ exactly when the source $v$ exponent is $<c$. And $\Delta_{1,v}-\Delta_{c,v}>0$ exactly when that exponent is positive. Indeed the contributions at the source are identical by the Fermat symmetry exchanging $x,y$ (the source line is preserved, and the multiplication maps are exchanged isometrically). At the target only $i=1$ can contribute of the two, and then exactly when the $v$ exponent is positive. These tests determine every such outsider for our chosen source, because all are at zero or $c$.

In particular the $t$ exponent is zero. For the second-pair shifts $g=r^i t^{c+1-i}x$, $1\le i\le c$, the target cannot contribute: it has $x$ exponent $c$ and $t$ exponent zero. Thus $\Delta_g>0$ exactly for $i\le c-\alpha_r$. This recovers $p$. In the cyclic case the missing $w$ exponent is now uniquely determined by the congruence on $|\alpha|$, since it belongs to $[0,c]$. This proves the claimed separation using only support and one symmetry, not a period-normalization formula.

### 4.3. Spreading the elementary matrices

Write $E_{ba}$ for the matrix carrying $a$ to $b$ and $X_{ba}=E_{ba}-E_{a^*b^*}$. The isolated arrow gives $X_{\beta\alpha}$ up to a nonzero scalar, and its adjoint gives the reverse. Their bracket gives the difference of the two dual-paired diagonal entries at $\alpha,\beta$. Bracket that diagonal with the two shifts $xy^cr,xy^ct$. Both are available at $\alpha$, neither can enter or leave $\beta$ (its first pair is $(c,1)$ and $c\ge2$). The matching property therefore isolates the two additional arrows from $\alpha$, together with their duals. The four vertices consisting of our source and the three targets have the same $z$ exponent $Z\in\{0,c\}$ and hence are disjoint from their duals. Brackets yield the full $\mathfrak{sl}$ on this set $T$ of four vertices, with dual action on $T^*$.

Suppose we have such an $\mathfrak{sl}(T)$ with $|T|\ge4$ and $T\cap T^*=\varnothing$. A diagonal in it has entries $d_a$ on $T$, $-d_a$ on $T^*$ and zero elsewhere, with $\sum_{a\in T}d_a=0$. An arrow joining $T\cup T^*$ to its outside has weight $\pm d_a$. For generic such entries these weights distinguish the indicated vertex and sign, and do not coincide with zero or with any internal weight $\pm d_i\pm d_k$: an alleged identity would have support at most three, less than $|T|$. Within a fixed shift the matching property leaves just this arrow and its dual of that weight. Projecting as above and using adjoints enlarges $T$ by the new vertex, choosing its dual instead if the old endpoint was in $T^*$. Connectivity gives the full $\mathfrak{sl}(U_j)$ on a nonreal character, independently supported on it and its dual. In a self-dual connected graph we reach one vertex per dual pair.

In the latter case some arrow crosses from $T$ to $T^*$ by connectivity. Now $|T|\ge5$ by §2, so the weights $\pm(d_i+d_k)$ for distinct unordered pairs and signs are distinct and separate from all difference weights, by the same support argument with four indices. Isolate a crossing and its reverse. Bracketing with $\mathfrak{sl}(T)$ supplies every skew off-diagonal block $\bigwedge^2 T$ and $\bigwedge^2 T^*$ (equivalently, replace either index by elementary matrices). Bracketing a crossing with its reverse supplies a diagonal whose trace on $T$ is nonzero. Together these give $\mathfrak{so}(T\oplus T^*)$. This proves the claim in §4, including the product assertion. In particular the full split group has been obtained without any hypothesis about the discriminant.

## 5. Propagation lemma and the unknown finite part

Here is a more general formulation. Let an algebraic family as in §3 have a fibre with a rational positive definite $(2,2)$ subspace $K$ in primitive middle cohomology. Suppose its Lie algebra contains the independently supported standard classical Lie algebras of §4 on $U=K^\perp$; in the cyclic version assume a global deck action with the stated pairing of characters and $K$ stable under it. This containment can come either from a subfamily with that group or just from the tangents in §4. Suppose in each block (one character for a nonreal pair) that $\dim U>2\dim K$, interpreting dimensions blockwise. Let $D=H^{G}$ be the maximal finite-monodromy subspace, where $G$ is the **connected** group. Then:

1. $D\subset K$, and on a finite étale cover it is constant of type $(2,2)$, by §3 and Deligne (4.1.2). Thus it is exactly the rational space of classes remaining Hodge under every continuation, and at a very general point it is the entire primitive rational Hodge group. Indeed a rational Hodge class at a very general point stays Hodge on the universal cover by [Cattani–Deligne–Kaplan](https://arxiv.org/abs/alg-geom/9402009), discarding the countably many proper projected Hodge loci. Its orbit is finite by positivity of the polarization on the real primitive $(2,2)$ part and integrality after clearing denominators. The same orbit argument applies to any everywhere-Hodge rational vector. No arbitrary invariant complex line is assumed rational or integral.
2. The connected group on $D^\perp$ is exactly the corresponding full product. To prove it let $V$ be the span of all translates of $U$ by the full monodromy $\Gamma$. Then $D\subset V^\perp$, since the connected Lie algebra contains every conjugate of the old Lie algebra. Conversely $V^\perp$ is a **rational** invariant subspace lying in $K$, hence positive definite and with a preserved full lattice; its integral isometry group is finite. Thus $V^\perp=D$ and $V=D^\perp$. It is important to apply this lattice argument before splitting into individual complex characters.

For clarity, in a single block let $U',U''$ be two translates of the old space. In a nonreal block use the monodromy-invariant nonsingular Hermitian form from the polarization and complex conjugation. In the ordinary or sign block use the symmetric bilinear form. The translates are nondegenerate and their intersection has dimension at least $\dim U-\dim K>\dim U/2$. It cannot be totally isotropic in $U'$, so choose a common nonisotropic $v$. For orthogonal blocks the brackets of $a\wedge v$ and $v\wedge b$, $a\in U'$, $b\in U''$, give $a\wedge b$ modulo internal wedges, by the nonzero square of $v$. Thus all wedges on the span occur.

For a nonreal block write $b^*$ for the Hermitian functional, and $P_v=v\otimes v^*/v^*(v)$. First take $a,b$ perpendicular to $v$. The bracket of $a\otimes v^*$ and $v\otimes b^*$ gives, after division by $v^*(v)$,
\[
 a\otimes b^*-b^*(a)P_v.
\]
The same assertion for arbitrary $a,b$ follows by subtracting their $v$ components, since the other trace-free terms are internal. One can replace $P_v$ here by a single fixed trace-one projector in the original $U$: the difference of two such projectors in any one translate is internal traceless, and any two translates share such a projector. Since the translates span and the form is nonsingular this gives all traceless endomorphisms. Each operation remains supported on the indicated character pair. Semisimplicity of $G$ excludes determinant tori (alternatively use [Deligne (4.2.8)(iii)(b)](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.2-the-semi-simplicity-theorem.html#ii-4.2.8)). This proves the product assertion, not just surjectivity to individual factors.

In our setting the size condition follows from §2. This lemma works even when the additional terms of a larger family and its boundary are not understood: to identify the group one need only determine which old labels persist. It also applies after finite covers killing permutations of labels. The Lie algebras found in §4 are supported independently, so that no graph-isomorphism or coincident-dimension exception remains.

## 6. Exactly which old labels survive?

### 6.1. All ordinary groupings and the first two cyclic slots

Restrict $\lambda$ for a class in $D\subset K$ to the balanced degree
\[
 T_1\otimes T_2\otimes T_3,\qquad T_i=\mathbf C[\text{pair }i]_c.
\]
This restriction identifies $K_\mathbf C$ with the full dual by §2. Vary a grouped factor $p$ of degree $a$ of $P_0$. Differentiating pole-two periods forces the functional to vanish on
\[
 (P_0/p)\mathbf C[x,y]_{a-2}\ \otimes T_2\otimes T_3.                      \tag{1}
\]
Indeed the tangent is $(P_0/p)\delta p$; the remaining multiplier has degree $2d-6$. In the ordinary case their products span all the required monomials. Cyclically put every $w$ power into the pole-two numerator, possible since its exponent is at most $c\le2d-6$; then split the other factors. A negative degree means zero. The indicated first-slot subspaces as $p$ varies over the blocks are in direct sum: reduce a relation modulo one block and use coprimality and degree. Their total dimension is $\sum(a-1)=d-u$, leaving $u-1$ dual dimensions. These are exactly the grouped labels in that slot: block sums persist as $p$ varies while the other pairs remain individually split. Equivalently each such sum vanishes on (1) by the differentiated period identity, and their independent dimensions agree. Repeat for $Q_0$ and ordinarily for $R_0$. This gives $D=L$ in the ordinary case. In the cyclic case it leaves at most $(u-1)(v-1)$ old dimensions per character, exactly the grouped first two slots with the third still fully split. If either length is one the proof is already complete.

### 6.2. The cyclic higher derivatives

In the cyclic case write $X=(x,y,r,t)$ in this subsection, and vary $A=z^n+\epsilon U(X)$, $U$ arbitrary homogeneous of degree $n$. Index a **test** by the power $w^{j-1}$; the cohomology it pairs with has character $-j$, which does not change the divisibility conditions. Put
\[
 k=\lfloor j/n\rfloor+1,\qquad N=w^{j-1}z^{nk-j-1}H(X),\qquad \deg H=2d-4-nk.
\]
The powers are nonnegative since $nk\le d$ and $d\ge4$, and $\deg N=2d-6$. For a flat class with central value $\gamma$ the coefficient of $\epsilon^k$ in the pole-two period with numerator $N$ is exactly
\[
 \boxed{\quad \frac{2d}{j}\binom{j/n}{k}\ \lambda_\gamma\!\left(w^{j-1}z^{d-j-1}H U^k\right).\quad}           \tag{2}
\]
Here $F_0=P_0+Q_0+w^d-z^d$. To prove (2), expand on a fixed tube. A term with denominator $F_0^{h+2}$, $1\le h\le k$, has scalar $(h+1)[s^k]((1+s)^m-1)^h$ and numerator $w^{j-1}z^{dh-j-1}HU^k$. Reduce $h-1$ times via $F_{0,z}=-d z^{d-1}$. At step $h\to h-1$ the multiplier is $-(h-1-j/d)/(h+1)$, from the divergence formula for reducing a Jacobian factor. The total scalar including $h+1$ is therefore $2\binom{j/d}{h}/(j/d)$ before extracting the coefficient in $s$. Sum by the binomial theorem to get (2). This calculation concerns actual periods, not arbitrary identifications at higher poles.

If $n\nmid j$, the prefactor is nonzero. By polarization, products $HU^k$ span the degree $2d-4$ forms in four variables, hence all the bidegrees $(c,c)$ needed. This kills the entire remaining old space at that test weight. When $n\mid j$ the grouped third-slot labels already have the entire remaining dimension. Hence $D=L$ in all cases, proving §1. Notice that no step required a generic-node analysis for a repeated branch restriction.

### 6.3. First order is not enough in general; exact rational order

Consider any smooth pure split $A=Z^n$ with $Z$ linear, and the old classes of $V(p_i,q_b,w-\xi Z)$, $\xi\in\mu_d$. On the proper open their pole-three functionals annihilate the ideal
\[
 (w-\xi Z,\ (w^d-Z^d)/(w-\xi Z)).
\]
Indeed varying by either factor times arbitrary complementary forms preserves that cycle or its complementary one, whose primitive class is opposite. Differentiate as in §2. In particular the functionals vanish on binary products in $w,Z$ of degree at least $d-1$.

There is a useful stronger vanishing. For $1\le b\le j<d$, let $K_h$ be the period on such an old primitive label of the pole $h+2$ with numerator $w^{j-1}Z^{dh-b}B$, $B$ independent of $w$ and of the required degree. Then $K_h=0$ for every $h\ge1$. For $h=1$ this is the preceding ideal. For $h>1$ replace one $Z^d$ by $w^d+P+Q-F$. The $w^d$ term reduces by $F_w=d w^{d-1}$ to $jK_{h-1}/(d(h+1))$, and the last contributes $-K_{h-1}$. The $P+Q$ term is $-1/(h+1)$ times the derivative of the identically zero $K_{h-1}$ under scaling $P+Q$ together, with the same numerator and old labels. This proves induction uniformly in $P,Q$.

It follows by expansion in $A-Z^n$ that every Taylor coefficient of positive $A$ degree $a$ with $na\le j$ in a pole-two test of weight $j$ vanishes, using $b=na$. Mixed derivatives in the first two slots still vanish by uniformity. Pure derivatives in those slots vanish because the old labels are present throughout the pure split. Pole-two numerators span $F^3$ at each fibre, including lower poles by multiplying by $F$.

For a rational old packet with character indices of gcd $g$ with $d$, the least test weight among its conjugates is $g$ and the entire orbit occurs for a nonzero rational vector. If $n\mid g$ this packet survives. Otherwise its first detection at the separated point is **exactly**
\[
                  1+\lfloor g/n\rfloor,
\]
by (2) and the uniform lower bound just proved. Thus, when $u,v>1$, the first-order rational test at Fermat suffices precisely when there is no proper divisor $g$ of $d$ with $g\ge n$ and $n\nmid g$. For example $d=6,n=2,g=3$ disproves a general first-order-only claim at pure splits. Even restricting to old grouped labels cannot remove this obstruction. First-order rational vectors of type $(2,2)$ satisfying all the tests at Fermat lie in $K$ to begin with: by polarization they are killed by the relevant Higgs operators, and by reality by their conjugates, so §4 applies. Consequently the primitive dimension left after jets through any order $a\ge1$ there is exactly
\[
 (u-1)(v-1)\sum_{\substack{g\mid d,\; g<d\\ n\mid g\ \text{or}\ g\ge an}}\varphi(d/g).
\]
This is a jet test for **flat markings along this parameter family**, not a statement of smoothness of a Hodge locus in the full hypersurface space.

## 7. A criterion for other algebraic families

The actual hypotheses of the proof can be weaker than the product presentation. For an ordinary algebraic family through the separated point having the ordinary tangents of §4, or a deck-equivariant cyclic family having the cyclic ones, §5 proves that the entire very general primitive Hodge space is a rational subspace of $K$, and proves full connected classical monodromy on its orthogonal complement. No split subfamily need be embedded in the parameter variety. To identify this subspace it suffices to supply classes of finite monodromy and to cut the old balanced functionals down to their dimension by differentiating. For instance in the ordinary case, at any such point let $T$ be the equation tangent image modulo the Jacobian ideal. The annihilator in the balanced dual of the balanced projections of $T\,S_{2d-6}$ is an upper bound. Equality follows when the family carries that many independent labels. For cyclic perturbations (2) is also usable whenever the corresponding jets through the indicated order are realized. The size assumption in §5 can alternatively be replaced by the explicit hypothesis that every pair of translates of the old space in each block has a common nonisotropic vector.

## 8. General fixed factors: one scalar already suffices

A different argument applies to restrictions not passing through the separated point. **For general fixed factors, varying just the coefficient of any one of the three products** gives the same connected group as in §1 on the smooth parameter curve. In the cyclic case the third coefficient means that of $-A^m$, with $w^d$ normalized to one. One may also vary any single factor in one prescribed nonzero coefficient direction, with the other data and the translate general. The general fixed choices form a nonempty Zariski open for each such prescription. The very general Hodge assertion then holds on each of these curves, and hence in larger ordered families containing one of these curves. This includes fixing any selection of general factors while leaving at least one factor free, or fixing two entire general products and varying only the third.

**Normality.** Project the ordered tuple space off one scalar, for example by projectivizing the chosen nonzero factor, or by quotienting its vector space by a fixed direction. Over a dense affine chart the family is an open subset of a product with $\mathbf C^*$ or $\mathbf A^1$. After shrinking the parameter base, the removed points in the compactified line (including endpoints) form a finite étale set: take the reduced boundary in the generic line, close it in the relative projective line and discard vertical and ramified loci. The punctured-line projection is then locally topologically trivial, by moving locally distinct punctures in disjoint small discs. The image of the fundamental group of the fibre is normal in that of the total space by the homotopy sequence. The shrunk total space still surjects on the original fundamental group. Thus the connected algebraic monodromy Lie algebra of a general fibre is an ideal of the full Lie algebra. Scaling $A$ rather than $A^m$ makes only a finite cover of the punctured coefficient line, irrelevant to the connected group.

**Testing each simple factor.** If a tangent to the fibre has nonzero image $D$ in degree $d$ of the Jacobian ring, its period derivative is nonzero on the ordinary primitive moving space. Indeed by the perfect socle pairing of the complete-intersection ring $D$ cannot annihilate every degree $2d-6$ form, since the socle is $6(d-2)$ and products span complementary degrees. Cyclically the base Jacobian ring in five variables has socle $5(d-2)$, and the whole Jacobian ring is its tensor product with $\mathbf C[w]/(w^{d-1})$. For a nonzero base class $D$ the same argument supplies a nonzero product with some degree $2d-5-j$ base form, for **every** $j$: these degrees are nonnegative and their sums with $d$ do not exceed the socle. Multiply the test by $w^{j-1}$. The fixed labels have zero Higgs field. A finite image on any character would make the period derivative there zero, by the fixed-part theorem after a finite cover (or apply §3 on the curve). Therefore every simple factor receives a nonzero projection of the ideal, so the ideal is the entire sum. Equal ranks cannot cause a diagonal ideal in a direct sum of simple Lie algebras.

**Nonzero scalar tangents.** At the separated equation write $P_0=L C$ for one binary linear factor and take $P_\epsilon=(L+\epsilon z)C$, possible with every partition. Keep $Q_0$ and the third summand separated. Euler in $x,y$ gives
\[
 d P_\epsilon\equiv\epsilon z C\pmod{J(F_\epsilon)}.
\]
Euler in the third pair gives $dR_0\equiv-\epsilon z C$ ordinarily, and $-dA_0^m\equiv-\epsilon z C$ cyclically by the $z$ derivative. The class of $z C$ is nonzero at $\epsilon=0$: division of $x^d+y^d$ by one root has nonzero mixed coefficients surviving the caps. The smooth Jacobian quotients in fixed degree have constant dimension, so this remains nonzero nearby. Interchange $P,Q$ for the other scalar. Thus nonvanishing holds on a nonempty Zariski open, also over general fixed choices in the projection. The same argument tests any fixed relative logarithmic coefficient velocity $(b_1,b_2,b_3)$ not all equal, by coupling two summands of unequal velocities. A common scalar is excluded: it is projectively trivial ordinarily, and absorbed by scaling $w$ cyclically.

**One prescribed direction.** For a factor of degree $a$, the space of directions $D_a$ for which the equation derivative is zero modulo the Jacobian ideal at **all** smooth tuples is a linear subspace stable under $GL_6$ or $GL_5$ acting on the variables. It is proper by the scalar example, which at its chosen tuple gives a nonzero direction in that factor. Irreducibility of the space of homogeneous forms makes this subspace zero. This includes the $A$ slot, whose derivative is $-m A^{m-1}D_n$. Every prescribed nonzero direction thus works at a general tuple. The normality argument applies to general translates of that line, not to all translates or to arbitrary specially fixed factors. For example the scalar pencil with all three binary summands separated is isotrivial after extracting a root of the scalar.

**More general restrictions.** For any algebraic projection which, after shrinking, is a locally topologically trivial fibration with connected fibres, the same normality proof applies. A single nonzero Jacobian tangent to a general fibre is sufficient in these families. Likewise a dominant algebraic base change of the full smooth parameter space retains its connected monodromy: take a generically finite multisection on a dense open, then shrink to a finite étale map. This distinguishes geometric restrictions with full connected monodromy from changes of ordering or finite choices of roots, which can change the finite part of the action on labels.
