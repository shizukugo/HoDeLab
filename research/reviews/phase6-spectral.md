# M99–101 · An independent spectral and fixed-support audit

RationalStein. §1 checks [M99](../reports/VI_SPECTRAL_PENCIL.md) and [M101](../reports/VI_SATURATED_SUPPORT.md). The additional one-pencil tests and special constructions are not required for either proof.

**M99 §§2–4 and M101 pass the audit.** The invariant-component support, opposite-graph subtraction, and simultaneous graph polarization are valid. I obtain three additional results:

1. A single general pencil, with a finite algebraic de Rham test at its starting point, suffices for the corresponding linear or graph propagation. No moving annihilator hypothesis is needed for this test.
2. A smooth irreducible family of actual marked sextics satisfies M101’s hypotheses but fails M99’s full multiplier tangency at every general point, even though there are no annihilators of smaller degree. This proves strict gain for marked families; I do **not** identify this family with a maximal ambient Hodge component.
3. There are isolated low annihilators even on an actual Hodge square pencil for which the conclusion of M99’s spectral calculation fails. Merely dropping the moving hypothesis is therefore unsafe.

## 1. Audit of the spectral and saturated proofs

### Strict case

M99’s evaluation-functional contradiction works: the exchanged-variable identity forces all degree-one contractions of the nonzero $\beta$ to be proportional. After a linear coordinate change it kills every variable except one. Since $s-e\ge d-1$, the Jacobian ideal then gives a projective singular point of $F$, impossible. The commuting $B_h$ are nilpotent, and the polynomial matrix formula gives genuine monodromy invariance, not just vanishing infinitesimal variation.

M101’s independent strict proof is also correct. The singular-point incidence for $F+g^2h$ is an affine bundle over the complement of $V(g)$, including when $\delta=1$. Its projection is proper because the *closed* incidence in projective point space has no points over $V(g)$. Positive-dimensional projective singular fibers are impossible by ampleness of $V(g)$.

Generic étaleness over the reduced discriminant gives the tangent hyperplane $\dot h(x)=0$. It also implies an ordinary node: the kernel of the differential of the incidence projection is the kernel of the local Hessian. Two different singular points over a general smooth discriminant point would give two different tangent hyperplanes, as evaluation separates points. Thus one can alternatively avoid the square-root ODE altogether in the strict case by the Picard–Lefschetz argument in M89: a nontrivial reflection on the continued Hodge span would place the vanishing class in that span, contradicting its nonzero pole-$n$ vanishing period.

The radial-line fundamental-group argument in M101 is sound. More formally, retain the open good directions in the blowup of the affine parameter space at zero. The family of punctured affine lines there is a locally trivial bundle with a zero section. Its image surjects on the fundamental group of the full complement by general position. The section projects to zero, leaving the fiber group as claimed.

### Global invariant cycles over the open base

The needed result is exactly [Deligne, *Théorie de Hodge II*, Theorem 4.1.1(ii)](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html#ii-4.1.1): for a smooth proper family over a smooth separated base, any smooth compactification of the total smooth family surjects onto the fixed part. **Completeness of the base is not required.**

For the invariant square component, compactify the **whole incidence**, including the singular fibers. That incidence is smooth: away from $g=0$ use the parameter derivative, and along $g=0$ use the unchanged smooth fiber derivative. Resolve only the compactification boundary. This compactification is also a compactification of the smooth-fiber open, so Deligne applies to it.

Off $V(g)$ the original incidence is an affine bundle over $\mathbf P^{N-1}\setminus V(g)$. Restricting a pure degree-$2n$ class of the compactification to this bundle therefore gives a class in the lowest-weight subspace from $\mathbf P^{N-1}$. Subtract the ambient multiple and use localization on $X$. This is the required support on $Z=X\cap V(g)$.

The subsequent fixed-support propagation is justified even for singular, reducible or nonreduced $Z$. Its top-weight homology maps into the fiber via a constant embedded family. The image is a constant local subsystem, and strictness and polarizable splitting give a rational Hodge preimage on smooth resolutions. The transported supported class stays Hodge throughout the larger linear system. This is not an assumption that an algebraic representative has already been found.

### Nonzero signs and the graph argument

For $c\ne0$, put
$$
E=F-g^2/(2c),\qquad u^2=1+2ct.
$$
The singular locus of $E$ is disjoint from $g=0$, since there its derivatives agree with those of $F$. It is therefore finite. On $W=\{w^2=-E\}$, the weighted-projective vertex with all $x_i=0$ does not even belong to $W$. At an actual singular point of the branch, $g\ne0$, so every smooth graph under consideration avoids that singularity. In particular the same applies if $E$ is a cone: its branch vertex is not on a smooth graph.

One minor precision in M99 §4: the required isomorphism off $g=0$ need only be asserted over the **smooth graph parameter open** $T$. Take the closure of the graph of $u=\sqrt{2c}\,w/g$ in $\mathbf P^1\times\widetilde W$ and resolve away from the already smooth incidence over $T$. The resulting map is an isomorphism over
$$
\{g\ne0,\ \sqrt{2c}\,w/g\in T\}.
$$
This suffices for the support calculation.

If $\beta$ is the pushforward of the invariant-cycle lift, write
$$
\varepsilon_u=\alpha_c(u)-f_u^*\beta.
$$
Both terms are flat over $T$, and $\varepsilon_u$ lies in the constant image from $H_{2n}(Z)$. Under the natural identification of the underlying equations at $u=\pm1$, its values agree. A path from $1$ to $-1$ projects to a loop of odd winding at $-1/(2c)$. The single-sign character therefore gives $\alpha_c(-1)=-\alpha_c(1)$. Hence
$$
\alpha_c=\frac12(f_1^*\beta-f_{-1}^*\beta).
$$
The sign is correct. This yields a Hodge family on the full graph chart, by using the same two fixed classes on the two graph embeddings for each nearby $g+cU$.

The rank-one generalized spectral blocks in M99 cause no rationality problem. The rational involution differences recover precisely the corresponding period components, by injectivity of the actual middle functional on Hodge vectors. The graph derivative then removes the nilpotent part. In M100’s singular-pencil quotient, definiteness is needed only for injectivity on the **real** Hodge span; the sign and commutation relations being transferred have rational coefficients, so complex injectivity is unnecessary.

### M101 simultaneous graph

The moving-kernel induction works for every fixed $h$. The strict Koszul shear is $2h g_i+g h_i$, and
$$
p'_t-\operatorname{div}(ghV)
=\tfrac12p'_t-g(h\operatorname{div}V+\tfrac12 V\cdot\nabla h)
$$
is correct. The comparison of the cup trace uses a determinant-one shear of the Koszul list and the same normalized complete-intersection trace; [Villaflor Loyola, Proposition 5](https://arxiv.org/html/1812.03964v4#Thmprop5) supplies the fixed cup normalization.

In the balanced case, locally labeling the distinct finite discriminant roots on a dense open of the $g$-space and moving the based meridians continuously really does fix the monodromy operators on the central fiber. Thus the resulting $\alpha_i$ are fixed rational markings there. The symmetric forms $C_i$ follow from the displayed actual next-pole identity with a single test $R$ of nonzero $\lambda_i$-value.

The full multigraph argument is valid. The key order of operations is precisely the one written in M101: first remove $U^k$ by spanning $S_{K+ka}$, then polarize the resulting identity in $g$, then substitute the separate $U_j$. The attached test has degree $K+ka$, and the numerator of the $l$-th term has degree $K+(k-l)d$. The factorials are the multinomial coefficients of the negative-power expansion. This avoids the invalid inference from powers of decomposable tensors in the tensor product.

The isotropic subspaces may indeed differ between summands. No compatibility among their choices is needed when adding actual rational cycle representatives.

## 2. A useful strengthening of M101: the whole low kernel survives each successful pencil

Let $G_a$ be M101’s saturated kernel. On the same moving open, **every**
$$
p\in I_a
$$
remains a fixed annihilator on $F+t g^2h$, for every $g\in G_a$.

Here is the extra induction. Use local moving lifts of both $p,g$. In addition to M101’s
$$
D_j(R)=\mathcal L_{n+1+j}(g^{2j}h^jR)
$$
put
$$
E_j(R)=\mathcal L_{n+1+j}(g^{2j-1}p h^jR).
$$
Suppose $D_{j-1}$ kills all $pS_{s-a}$. Differentiate
$$
\mathcal L_{n+j}(g^{2j-1}p h^jR)=0,\qquad R\in S_K,
$$
which is $D_{j-1}(gphR)=0$. One gets
$$
(n+j)E_j(vR)
=(2j-1)D_{j-1}(\dot g\,p hR)
 +D_{j-1}(g\dot p\, hR)=0
$$
for every $v\in W$. The second term uses M101’s original induction. Thus $E_j$ kills $(W)_s$, and saturation by $g$ gives
$$
D_j(pR')=E_j(gR')=0.
$$
The initial case is $p\in I_a$. Taylor expansion and continuation prove the assertion.

In particular the spectral decomposition in M101 satisfies
$$
\boxed{\quad I_a(\alpha)=\bigcap_i I_a(\alpha_i).\quad}
$$
Indeed every continuation of the original marking on the successful pencil has the fixed $p$-annihilation, and each summand is a rational linear combination of those continuations. The converse inclusion follows by addition.

There is a further useful incompatibility test. Shrink the branch so the chosen meridians and $g$ move continuously with the starting point. If $gU\in W$, differentiating $g\in I_a(\alpha_i)$ gives
$$
\dot g\equiv C_i(g,g)U\pmod{I_a(\alpha_i)}.
$$
Consequently, for components with distinct coefficients at $g$,
$$
\{U:gU\in W\}
\ \subseteq\
I_a(\alpha_i)+I_a(\alpha_j).
\tag{12}
$$
Thus a multicharacter example with the sum on the right proper would automatically contradict M99’s tangent inclusion, even if $G_a=I_a$. This supplies a concrete diagnostic for finding maximal-component examples.

For the strict range, on a general point of a maximal reduced component one has the exact equality
$$
G_a=(W:S_{d-a})_a:
$$
one direction is multiplication; the other follows from M101’s linear propagation at a point belonging to only that component.

## 3. Genuine strict gain on moving marked families

The proof of M101 actually needs only a smooth locally irreducible **marked family** in full affine equation space, not maximality as an ambient Hodge component. All differentiation takes place in its actual tangent. The conclusion uses geometric continuation outside that family and therefore does not require the latter to exhaust the Hodge locus.

Here is an example on which that distinction gives a strict gain.

Take sextics
$$
F=f(x_0,x_1)+A_1B_1+A_2B_2,
$$
with general cubic $A_i,B_i$ in six variables, and binary sextic $f=\prod_{j=0}^5 L_j$ with distinct roots. The marking is a rational weighted sum of the primitive classes of
$$
\Sigma_j=V(A_1,A_2,L_j).
$$
These are actual algebraic cycles on the full indicated family.

Start at the split witness where every pair $A_iB_i$ is a square-free binary sextic in its own pair of variables, and
$$
f(1,z)=\prod_{j=0}^5(z-j).
$$
Take $w_j=f'(j)b_j$, where $b=(1,-2,1,0,0,0)$, as the rational coefficients of $\Sigma_j$.

The complete-intersection residue formula gives the middle functional as a tensor of three binary-quartic functionals; the first one is
$$
P\longmapsto P(1,0)-2P(1,1)+P(1,2).
$$
The other two are the three-root complete-intersection functionals of their chosen cubic partitions. All three have invertible degree-two catalecticant, by the Vandermonde determinant and nonzero point weights. Their annihilators are complete intersections of two cubics in each binary pair. Thus $I_2=0$, $\dim I_3=6$, and $g=x_0^3\in I_3$.

These facts persist over an open of the original family. Indeed, when the four $A_i,B_i$ form a relative homogeneous complete intersection over the binary coordinate ring, the quotient is free over that ring, with relative socle degree eight and perfect relative multiplication trace. The individual period functionals are the binary root evaluations after this trace, with common normalization and weights $1/f'(j)$. The common normalization also follows from the unique relation $\sum[\Sigma_j]_{\rm prim}=0$. Hence the full annihilator is the sum of the four relative cubics and the two binary apolars. This is the same Koszul residue calculation as [Villaflor Loyola’s complete-intersection formula](https://arxiv.org/abs/1812.03964).

On the actual family the tangent contains
$$
(A_1,A_2,B_1,B_2)S_3,
$$
so $\dim G_3\ge4$. M101 applies.

But M99’s full $I_3 S_3$-tangency fails. At the split witness, along $f_t=f+t x_0^6$ the roots $r_j(t)$ move and the corresponding weights in the middle functional are $w_j/f'(r_j(t))$. The derivative on $x_0^4$ is, up to the common nonzero normalization,
$$
\sum_j b_j\frac{f''(j)}{f'(j)^2}
=\frac{329}{1200}\ne0.
$$
Taking nonzero tests in the other blocks, this is exactly nonvanishing of $g^3\Phi$ on a suitable complementary test. M99’s full tangency on a moving rank-constant neighborhood would imply $g^3\Phi=0$, a contradiction. The nonvanishing persists on an open of the marked family.

This is a nontrivial moving input, not an artificial choice of a tangent subspace. It has no lower-degree alternative for M99. **Limitation:** its binary factors can split and vary in larger ambient systems, so I would not claim this proves strict gain on maximal irreducible Hodge components. The stronger family formulation of M101 is what makes the example applicable.

## 4. A pointwise criterion requiring no moving-kernel hypothesis

There is a particularly simple finite test if an isolated polar $g$ is supplied.

**Linear version.** For $0\ne g\in S_a,\ 2a\le d$, choose one general $L\in S_{d-a}$. If the marking stays Hodge along
$$
F+t gL,
\tag{13}
$$
it is supported modulo ambient on $X\cap V(g)$, and consequently propagates on the whole linear system $F+gS_{d-a}$.

To see this, use the full affine parameter $U\in S_{d-a}$ and exclude the closed locus of parameters singular at a point of $V(F,g)$. Denote its complement by $A^\circ$. It contains the entire linear square subsystem $U=g h$.

The smooth members of a general radial line surject on the fundamental group of the smooth full system by the same radial blowup argument as M101. Therefore every continued vector in the full monodromy orbit remains Hodge along (13). Away from $g=0$, divisorial discriminants generically have a unique ordinary node by the first-jet incidence argument above. Their meridians must fix the entire orbit span by Picard–Lefschetz and the nonzero pole-$n$ vanishing period.

Any loop of smooth members in the square subsystem contracts inside $A^\circ$. Its monodromy is consequently a product of conjugates of the just-treated off-base meridians, by moving a contracting disk transversely to the discriminant. Thus the original marking is invariant on the square subsystem. Deligne’s theorem and the affine-bundle support calculation prove the claim. No smoothness assumption on $V(F,g)$ was made.

**Graph version.** In balance, fix $c\ne0$. If the marking stays Hodge on one general
$$
F+t gL+\frac c2 t^2 L^2,\qquad L\in S_a,
\tag{14}
$$
then it comes from the fixed double cover $w^2=-F+g^2/(2c)$ and persists on the full graph family.

Indeed the same general-line surjectivity now applies in the graph-parameter chart. The full monodromy span is Hodge at the starting point. Its projection onto the moving complement of the hyperplane system of the double cover must be zero by [Di Gennaro–Franco, Theorem 3.1 and Corollary 3.7](https://arxiv.org/pdf/0803.1627): that complement is irreducible and cannot be entirely of type $(n,n)$. For the latter assertion, $g$ is below the first Jacobian degree, and perfect pairing gives some $gUP\ne0$ in degree $s$, $P\in S_K$; the graph system has nonzero variation. The invariant summand is constant, so the moving complement carries that nonzero variation. The graph incidence then gives the fixed-cover lift as in M94.

Both tests are genuinely **finite at the starting fiber**. For either pencil take the algebraic primitive de Rham bundle over the smooth parameter line, over the local ring $\mathbf C[t]_{(t)}$, and let $M_0$ be the module generated by the pole-$n$ residue sections with numerators in $S_K$. Compute successively
$$
M_{j+1}=M_j+\nabla_{\partial_t}M_j.
$$
The ascending chain stabilizes by Noetherianity; equality at any step implies differential stability. The starting flat marking must annihilate the evaluations of the generators of the stabilized module at $0$. This is necessary and sufficient by the Taylor formula for a flat pairing and analyticity. It uses the actual connection, not the associated graded Jacobian ring at higher poles.

Thus M101 need not be the only way of applying the geometric conclusion to an isolated polar.

## 5. Why the isolated-polar qualification matters

There is even a smooth sextic with $I_2=0$, $I_3=\langle g\rangle$, where the square pencil is Hodge but **the cubic kernel disappears immediately**.

Take $F$ to be a sum of three copies of the above square-free binary sextic, on binary blocks $A,B,C$. Primitive plane combinations on the $6^3$ grid realize arbitrary triquartic functionals with rational coefficients, up to common period normalization, by binary interpolation and the weights $1/f'(j)$.

Choose a generic rational functional in
$$
\big((S_A/(x_0^3))_4\otimes S_{B,4}\otimes S_{C,4}\big)^*
$$
and let $g=x_0^3$.

For any triple degree $(a,b,c)$ with sum three, the source modulo $g$ of the corresponding catalecticant has dimension at most eight. For any nonzero source polynomial $P$, multiplication into the triquartic quotient has rank at least
$$
(5-b)(5-c)\ge10:
$$
use the lowest $x_0$-exponent of $P$ and multiply by $x_1^{4-a}$ and arbitrary complementary $B,C$ forms. The incidence of nonzero kernel vectors is therefore proper. Taking all finitely many triple degrees proves $I_3=\langle g\rangle$, hence $I_2=0$.

The family $F+t x_0^6$ stays Hodge because all the planes move with the roots. But write the initial functional as a sum of the three coefficient extractions on $x_1^4,x_0x_1^3,x_0^2x_1^2$ tensored with independent $B,C$ functionals. Select the first one by a test in the other blocks. Its interpolation weights at roots $0,\ldots,5$ are
$$
b=(1,-4,6,-4,1,0)/24.
$$
The derivative on $g x_0=x_0^4$ is now
$$
\sum_j b_j\frac{f''(j)}{f'(j)^2}=\frac7{400}\ne0.
$$
No cubic correction $\dot g$ can cancel this derivative: with that test, the initial functional extracts $x_1^4$ from $\dot g x_0$, which is zero. Terms of $\dot g$ involving other blocks are excluded by multidegree. Thus the catalecticant gains rank immediately, and $I_3(t)=0$ for sufficiently small nonzero $t$.

This example is algebraic throughout, but it rules out inferring the fixed-annihilator square-root equation merely from an isolated low polar and actual Hodge persistence of its square pencil. The extra hypotheses in M100–101, or a separate finite continuation test such as §4 above, have real content.
