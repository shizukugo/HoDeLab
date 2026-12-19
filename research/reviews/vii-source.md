# VII.19 — Audit of the source-surface obstruction

**Verdict.** The geography in §4 is correct for a detecting irreducible surface in the K3 square. It is equally valid for two dominant rational maps out of one smooth connected surface, or more abstractly two rational Hodge similarities with rational positive multipliers whose adjoint composite is nonscalar. It is **not** a formal bound on an intermediate surface through which arbitrary algebraic correspondences factor. Numerical geography alone does not rule out the elliptic endpoint. The separate [Jacobian/period argument](vii-jacobian.md) rules it out for a very general period in the five-dimensional locus, not universally.

## 1. Why two transcendental copies really occur

Work over $\mathbf C$. Put $T=\mathrm{NS}(S)_{\mathbf Q}^{\perp}$, with $S$ the Picard-one K3, $\dim_{\mathbf Q}T=21$, signature $(2,19)$, $\operatorname{End}_{\rm HS}T=E$ the indicated totally real cubic field, cup adjoint trivial on $E$. These are the hypotheses used, not algebraicity of the real multiplication. Simplicity also follows directly: a nonzero rational Hodge substructure of $T$ must contain the holomorphic line by Lefschetz $(1,1)$, and the orthogonal complement is then zero by the same theorem and polarization.

For an irreducible surface $Z\subset S\times S$, choose a smooth resolution $V$, with projections $f,g$. The restriction to $T$ of the action of $[Z]$ is $g_*f^*$ with the first factor as input. If one projection has smaller-dimensional image it kills $H^{2,0}$ under pullback and hence all $T$ by simplicity; use the transpose for the second. Nonzero action therefore forces **both** projections dominant, automatically generically finite. Their degrees $d,e$ are positive integers. The pullbacks $i=f^*,j=g^*$ on $T$ land in $T_V$ by the projection formula on divisors, and

$$i^\dagger i=dI,\qquad j^\dagger j=eI,\qquad a=j^\dagger i\in E.$$

Blowing down to a smooth minimal model $Y$ changes only algebraic classes in $H^2$, so $T_V\simeq T_Y$ isometrically. On $Y$ the maps may be merely rational: the same identities hold on transcendental parts by resolving indeterminacies, since every exceptional divisor pushes to an algebraic class or zero. Do not claim the identities on all $H^2$ for rational maps.

The two simple images intersect trivially or agree. In the latter case $i=ju$ with $u\in E^\times$ and $eu^2=d$. The degree-three field has no quadratic subfield, so $u\in\mathbf Q$ and $a=eu$ is scalar. Thus a nonscalar forces an internal direct sum of rank $42$ and Hodge numbers $(2,38,2)$. This sum is **not orthogonal**: its mixed pairing is given by $a$. Its restriction of cup product is nondegenerate and has signature $(4,38)$ by the Hodge–Riemann relations on primitive classes. In particular the two holomorphic pullbacks are independent. Either degree one would make $Y$ birational to $S$, impossible.

The same computation works for any pair of dominant rational maps $Y\dashrightarrow S$; the image cycle then carries the common generic multiplicity of the map to its image. A signed rational sum of scalar component actions is scalar; a nonscalar sum has at least one detecting component. For disconnected sources use the connected component carrying such a term, not the sum of geometric genera as an input to a connected-surface formula.

## 2. Exact numerical bound

A nonzero holomorphic two-form excludes $\kappa=-\infty$. On the minimal surface $K^2\ge0$. Noether and Poincaré duality give

$$e=12(1-q+p_g)-K^2,\qquad b_2=10+12p_g-8q-K^2,\qquad h^{1,1}=10+10p_g-8q-K^2.$$

The two copies require $h^{1,1}\ge38+\rho$, with $\rho\ge1$. Thus $p_g\le2$ is impossible. For $p_g=3$ we get $8q+K^2+\rho\le2$, hence $q=0$, $K^2\le1$. General type is excluded by **Noether's lower bound** $K^2\ge2p_g-4=2$, not by BMY. Equivalently one can exclude $K^2=1$ directly: then $\rho=1$ and $K$ is ample by the index and ampleness criteria. Each $D\in|K|$ is integral since $K\cdot D=1$. Adjunction gives $p_a(D)=2$, but $\mathcal O_D(K)$ has degree one with at least two independent sections by the restriction sequence. Such sections cannot share a basepoint (their length-one zero divisors would coincide), so give a finite degree-one map to $\mathbf P^1$, an isomorphism by normality of the target, a contradiction.

Kodaira dimension zero has $p_g\le1$, leaving $\kappa=1$, $K^2=0$. The genus-one fibration has base $\mathbf P^1$ since $q=0$. The fiber is nonzero isotropic, hence independent of an ample class, forcing $\rho=2$. Consequently

$$\chi(\mathcal O_Y)=4,\ e=48,\ b_2=46,\ h^{1,1}=40,\ \dim T_Y=44.$$

The residual orthogonal $W=(iT+jT)^\perp\cap T_Y$ is rational of rank two with $h^{2,0}=h^{0,2}=1$, hence positive definite. The signature identity is exactly

$$(7,39)=(1,1)_{\rm NS}+(4,38)_{iT+jT}+(2,0)_W.$$

The topological signature is $-32$ and $2e+3(-32)=0=K^2$. The upper bound $K^2\le9\chi=36$ yields no contradiction either. A rank-two rational plane of this type is CM, not required to be of type $(1,1)$.

## 3. Further numerical tests and limits

Writing $\delta=de-a^2$, positivity for the Hodge metric on the two copies gives $\sigma(\delta)>0$ at **each** real embedding. Indeed orthogonalize using $j-i(a/d)$; its adjoint square is $\delta/d$, and all embeddings occur. The determinant on the direct sum, in the basis transported from $T\oplus T$, is

$$\det(Q_T)^2\operatorname{N}_{E/\mathbf Q}(\delta)^7.$$

This follows from the block matrix with entries $d,a,a,e$ over $E$, since $\dim_E T=7$. The ambient rational form has determinant $-1$ modulo squares by integral Poincaré duality on free cohomology; the rank-two isotropic Néron–Severi space has determinant $-1$ modulo squares as well. Therefore $\det W\equiv\operatorname{N}(\delta)\pmod{\mathbf Q^{\times2}}$, compatible with a positive binary form. The corresponding imaginary quadratic field is $\mathbf Q(\sqrt{-\operatorname{N}(\delta)})$ (diagonalize $W$ and solve for the isotropic line).

Even an even unimodular model with the required signatures and **integral maps on transcendental lattices** is possible at the abstract Hodge level. Take $U\oplus H^2(S,\mathbf Z)^{\oplus2}$ with the usual form, declare $U$ algebraic, both copies of $T$ as on $S$, and for the two positive polarization vectors $h_1,h_2$ declare $\mathbf C(h_1+\mathrm i h_2)$ the remaining holomorphic line. This has precisely the required rational $(1,1)$ space $U_{\mathbf Q}$. Choose $u\in E\setminus\mathbf Q$ and put $c=(1-u^2)/(1+u^2)$, $s=2u/(1+u^2)$. Then $c^2+s^2=1$ and $c\notin\mathbf Q$. Clear denominators with $N>0$ so $Nc,Ns$ preserve $T_{\mathbf Z}$. The maps $x\mapsto(Nx,0)$ and $x\mapsto(Ncx,Nsx)$ both have multiplier $N^2$ and cross product $N^2c$. This is **not** a geometric example. It shows why the signature, discriminant square class and the similarity equations alone cannot finish the proof.

## 4. Elliptic formula and the actual rational maps

In rank two every vertical component is proportional to the fiber, ruling out reducible supports by connectedness and positivity of intersection. Do not assume a section, absence of multiples or simple discriminant. The [canonical formula, Cossec–Dolgachev–Liedtke Thm. 4.1.6](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf#page=380) gives

$$K_Y\sim f_B^*\mathcal O_{\mathbf P^1}(2)+\sum_t(m_t-1)D_t,$$

where $m_tD_t$ are multiple fibers of the Iitaka fibration $f_B$. Here Leray and $q=0$ imply $R^1(f_B)_*\mathcal O_Y$ has no torsion. All three canonical sections are obtained by multiplying pullbacks of quadratics by the fixed section of the displayed sum, by injectivity and dimension. Singular supports are nodal or cuspidal in the irreducible case; topological Euler accounting gives $n_{\rm nodal}+2n_{\rm cusp}=48$. Multiple smooth fibers contribute zero. These identities are consistent; see also [Liu–Lorenzini–Raynaud, Thm. 6.6](https://www.math.u-bordeaux.fr/~qliu/articles/LLR.pdf) for comparison with the Jacobian.

In particular the ratio of the two independent pulled-back K3 forms is pulled back from a rational function of degree one or two on the base after cancellation of common factors. Their zero divisors are vertical. A general smooth fiber avoids the finitely many indeterminacy points, and each map has nonzero Jacobian everywhere on it, so immerses it in $S$. The image normalization has genus one by the unramified curve map and Riemann–Hurwitz. The image must be singular since a Picard-one K3 contains no smooth elliptic curve by adjunction. This is a geometric restriction, not a contradiction. No extension of the rational maps over their basepoints follows from these computations.

## 5. Scope of ‘factoring through a surface’

Suppose only that a cycle factors through $H^2(Y)$ by arbitrary degree-preserving correspondences. After taking the transpose of the outgoing leg there are Hodge maps $i,j:T\to T_Y$, but they need not satisfy the two scalar self-pairing identities. If their nonzero images agree, $i=ju$ now gives $j^\dagger i=(j^\dagger j)u$ with both factors in $E$, not necessarily rational. Even at $Y=S$ the Hodge maps $1$ and $a\in E\setminus\mathbf Q$ show the failure of the formal implication; this does **not** assume their algebraicity. At the cycle level any nonscalar correspondence, if it exists, already factors through $S$ by adjoining its identity. Thus a universal prohibition of arbitrary such factorizations through $p_g\le3$ would itself prohibit the sought cycle, rather than follow from geography. Resolving components of cycle legs can increase the geometric genus beyond that of the intermediate $Y$.

The exact sufficient hypotheses are independent copies or scalar self-pairings plus the nonscalar cross product. Dominance is automatic for a detecting component, and dominant rational projections provide the self-pairings. Arbitrary intermediate surfaces, varieties of other dimensions, and factorizations allowing unrelated cohomological shifts require separate arguments. The period-rank refinement for very general $S$ applies whenever two independent copies actually occur on a surface of $p_g\le3$.
