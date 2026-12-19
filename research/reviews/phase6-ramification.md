# Single-square branch, active exceptional quadrics and big divisors

Independent audit and refinement by DihedralReview of [the single-square argument, §§4–6](../reports/VI_UNPAIRED.md). The active-node and general log-resolution variants here are extensions rather than necessary inputs to the low-degree proof.

**Verdict: §§4–6 are sound.** Two clarifications are worthwhile: explain the descent of the anti-invariant lift through the quotient-singular model in §4, and distinguish the strict transform from the divisor obtained by subtracting one exceptional multiplicity in §5. Both criteria admit a stronger, class-dependent version.

## 1. Big divisors and the anti-invariant lift

The big-divisor lemma works. After resolving the linear system, the chosen section of $mR$ gives a hyperplane whose inverse image is supported over $R$, including the possibility of a fixed part. In the decomposition theorem, restriction to the dense finite-étale locus shows that every **full-support** summand of $Rf_*\mathbf Q[5]$ has perverse degree zero. One need not assume the morphism is semismall. Compact-support Artin vanishing in degree $-1$ on the affine complement eliminates these summands. The remaining summands restrict to zero away from their proper supports, so the original lifted class is supported on a proper subset.

See [de Cataldo–Migliorini, Theorem 1.6.1](https://arxiv.org/pdf/0712.0349#page=13) and [de Cataldo, Theorem 2.4.1](https://www.math.stonybrook.edu/~mde/MyPublishedPapers/PCMI_2015_Lecture_Notes.pdf#page=23). The final algebraicity step uses polarized splitting and Lefschetz $(1,1)$ on resolutions of the divisorial supports.

For ordinary branch singularities, the normalized cover $W'$ of the blown-up base has local singularity $z^2=xy$ times a smooth factor, hence is a rational homology manifold. To justify taking the lift there, choose an equivariant resolution $f:Y\to W'$. Push the anti-invariant Hodge lift forward using rational Poincaré duality on $W'$, then pull back. This preserves its restriction to the graph, since the graph misses all modified fibers. It does **not** require equality of the cohomology of $Y$ and $W'$.

The anti-invariant class on $W'$ restricts to zero on the entire fixed ramification locus. Pullback to $Y$ therefore vanishes on the support of the pulled-back big divisor. This validates the stated numerical criterion.

The same argument extends to any embedded log resolution $p:Z\to\mathbf P^5$, isomorphic off the singular points, with
$$
p^*E=E'+\sum m_iF_i.
$$
The normalized cover has local equations $z^2=x_1\cdots x_r$, finite quotients by the even-sign subgroup. Thus **bigness of**
$$
p^*E-\sum_{m_i\text{ even}}m_iF_i
$$
suffices beyond ordinary singularities too.

## 2. Nodal pencil and a stronger support criterion

The original nodal proof is correct. On the blowup $Y$, the pencil is formed from the two sections of $eH-\sum E_i$ obtained by subtracting exactly one exceptional multiplicity. If $A$ vanishes to higher order, its pencil member retains exceptional components; this is not literally its strict transform. The central member $R$ is nevertheless smooth.

The resolution exact sequence gives $H^3(R)=0$ from $H^3(E)=0$ and $H^3(Q^3)=0$. The smooth affine pencil open therefore has injective degree-four edge map to fiberwise cohomology. Since the pencil incidence is birational to $Y$, vanishing there implies vanishing on a dense open of $Y$.

**Stronger version:** let $Q_i^4$ denote the exceptional quadrics of the nodal fivefold resolution and put
$$
S(b)=\{i:b|_{Q_i^4}\ne0\}.
$$
Either condition suffices for algebraicity:
$$
\boxed{|S(b)|<e^5,\qquad\text{or}\qquad
H^0(\mathbf P^5,\mathcal I_{S(b)}(e))\ne0.}
$$
In particular neither criterion needs to count every node.

For the first, retain the inactive exceptional divisors in the big-divisor calculation. The class vanishes on them and on $R$, hence on their union: the intersections are $Q^3$ with zero $H^3$.

For the second, choose $A$ vanishing on $S(b)$, and partially resolve precisely the nodes where $A$ vanishes. The class descends to this partial resolution by the abstract blowup exact sequence, since its restrictions to all contracted exceptional quadrics vanish. Take its anti-invariant part.

The pencil $w=tA$ now has a possibly singular central member, but the descended class restricts to zero there by the involution. Proper base change implies its restriction is zero on nearby fibers. Indeed, at each unresolved node $A$ is a unit and the local equation is
$$
E/A^2=-t^2,
$$
a smoothing of a nondegenerate critical point. At the resolved nodes the ordinary quadratic singularities persist for small $t$ and their blowups are smooth. Hence a nearby general member is the resolution of a nodal hypersurface of degree $2e$ in $\mathbf P^5$, with $H^3=0$ as before. Apply the smooth affine-pencil argument and pull back to the full resolution.

There is also a useful simultaneous consequence. The exceptional restriction map
$$
H^4(Y,\mathbf Q)^-\hookrightarrow
\bigoplus_i H^4(Q_i^4,\mathbf Q)^-
\simeq\mathbf Q(-2)^{\#\mathrm{nodes}}
$$
is injective: $H^4(W)^-=0$ by compact-support affine vanishing on the smooth complement of the ramification, followed by the blowup sequence. Each exceptional anti-space is one-dimensional. Thus the entire anti-space is Tate. If its dimension is $r>0$, row reduction produces a rational basis with each support of size at most $\#\mathrm{nodes}-r+1$. Consequently
$$
\#\mathrm{nodes}-r+1<e^5
$$
suffices for every marking.

## 3. Concrete configurations beyond the numerical bound

The pencil criterion genuinely reaches **strictly more** than $e^5$ nodes. Take the homogenization $C$ in $\mathbf P^4$ of
$$
T_{2e}(x_1)+T_{2e}(x_2)+T_{2e}(x_3)+T_{2e}(x_4)=0
$$
with $T_{2e}$ the Chebyshev polynomial. Its singularities are precisely the $6e^2(e-1)^2$ nondegenerate critical points with two positive and two negative critical values; the hyperplane at infinity is smooth.

Regard $C$ as a cone in $\mathbf P^5$, and set $E=C+A^2$ for general degree-$e$ $A$. Each singular line of the cone meets $A=0$ transversely in $e$ points, yielding ordinary nodes by the added transverse square. Generality excludes other singularities by the universal parameter derivative off $A=0$. Their total is
$$
6e^3(e-1)^2>e^5 \quad(e\ge3),
$$
and all lie on $A=0$.

## 4. Higher cones

The construction in §6 checks out. Smoothness away from the base points follows by applying generic smoothness to the universal equation $B(A)=0$ on $A\ne0$: evaluation of the five forms is surjective and $\nabla B\ne0$. At the $k^5$ transverse base points the $A_i$ are local analytic coordinates, giving ordinary multiplicity $2a$. For $k>1$, more than one isolated singularity excludes a projective cone.

The graph map is everywhere defined because smoothness forces $q\ne0$ at the base points. Its ample pullback is $kH_X$; hence it is finite, and
$$
\deg f=\frac{(kH_X)^4}{h_D^4}
=\frac{k^4(2ak)}2=ak^5.
$$
Primitive pullback, flatness along the graph family, and rational trace follow. The numerical equality in §6 is exact.

The support-sensitive criteria above do not remove this higher-cone obstruction or prove the unrestricted nodal assertion.
