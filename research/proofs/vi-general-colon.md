# M105 · The general tangent colon is the actual support ideal below half degree

**Claim under review.** Fix $d\ge6$, $n\ge2$, $X_F\subset\mathbf P^{2n+1}$ smooth of degree $d$ over $\mathbf C$. Let $S$ be the homogeneous polynomial ring, $s=(n+1)(d-2)$ and $K=s-d$. Fix a nonzero primitive rational Hodge class of degree $2n$ and an irreducible reduced branch of its marked Hodge locus in smooth **affine** equation space. Work at a smooth general point of this branch, off every other local component. Let $W\subset S_d$ be its actual tangent, $c=\operatorname{codim} W$. Write $\lambda=\mathcal L_{n+1}$ for the actual middle residue functional and $I=\operatorname{Ann}\lambda$, as in [M95](../reports/VI_BALANCED_GRAPH.md). Do not assume $W=I_d$. For $1\le a<d/2$, $b=d-a$, define

$$H_a=\{g\in S_a:g S_b\subset W\},\qquad H_a(u)=\{g\in S_a:gu\in W\}\quad (u\in S_b).$$

**Theorem.** For a general $u$, $H_a(u)=H_a$. In particular $\operatorname{codim}_{S_a}H_a\le c$. There was **no** assumption $g\in I_a$. For every nonzero $g\in H_a$ the marked class is supported on $X\cap V(g)$; conversely every degree-$a$ equation with that support property belongs to $H_a$. The conclusion holds simultaneously in every such degree, with $H_a=G_a$ of [M101](../reports/VI_SATURATED_SUPPORT.md). For $a_*=\lfloor(d-1)/2\rfloor$, $Z=X\cap V(H_{a_*})$ taken reduced, the class is supported **modulo the ambient power** on $Z$, and

$$H_a=I(Z)_a,\qquad \dim(S/I(Z))_a\le c\qquad(1\le a\le a_*).\tag{1}$$

When $H_{a_*}=0$ take $Z=X$. Support means restriction to the open complement is zero. All assertions at the general point are about the *specified class*, not a class supplied in advance on some geometric support. The argument is a development of [the mixed-incidence derivative](../reviews/phase6-multiplier.md), with an extra factor replacing the missing apolar hypothesis.

## 1. Arbitrary first factor and the extra power

Shrink to constant maximal rank of the bundle map $(F,u):g\mapsto gu\bmod W_F$ over an open of the product of the smooth marked branch and $S_b$. It is a holomorphic matrix polynomial in $u$, so for general $F$ the allowed $u$ form a dense Zariski open. Its kernel is a holomorphic vector bundle. Work on its total space including all $g$; there are local lifts of every base tangent and of every independent change of $u$ at fixed $F$. If its rank is zero, the asserted equality is immediate. Put $\delta=d-2a$, fix arbitrary $h\in S_\delta$ and use $K\ge a$ (indeed $K\ge d$). We prove on the entire open incidence the identities

$$T_j(R):=\mathcal L_{n+1+j}(g^{2j+2}h^jR)=0,\qquad R\in S_{s-2a},\quad j\ge0.\tag{2}$$

For $v\in S_b$ let $(v,\eta)$ be a vertical lift at fixed $F$, so $gv+u\eta\in W$. The Hodge tangent relation $\lambda(W S_K)=0$ gives, for $R'\in S_{K-a}$,

$$T_0(vR')=\lambda(g(gv)R')=-\lambda((gu)\eta R')=0.$$

Products $vR'$ span $S_{s-2a}$. It would not be legitimate to cancel a $g$ here. For $j\ge1$, assume (2) at $j-1$. Differentiation vertically gives

$$\mathcal L_{n+j}(g^{2j-1}\eta h^{j-1} S_{s-2a})=0.\tag{3}$$

At this point **freeze the polynomial** $\eta$. Both functionals

$$C(P)=\mathcal L_{n+1+j}(g^{2j+1}h^jP),\qquad C_\eta(P)=\mathcal L_{n+1+j}(g^{2j}\eta h^jP),\quad P\in S_{s-a},$$

kill $W S_{K-a}$. Indeed at the preceding pole the numerators $g^{2j+1}h^j R'$ and $g^{2j}\eta h^j R'$ pair to zero identically on the incidence, by (2) at $j-1$: the spare factor is $ghR'$ or $\eta hR'$ in the correct degree. Differentiate along any lift of $w\in W$. The numerator derivative of the first pairs to zero by (2), since it has $2j$ copies of $g$. For the second the term has only $2j-1$ copies, but is killed by (3) with complementary factor $\dot g hR'$. The denominator derivative is $-(n+j)$ times the claimed pairing. This proof uses a vertical identity at a point in the error term, **not** a differentiated relation asserting that the frozen $\eta$ remains vertical.

Consequently

$$T_j(vR')=C((gv)R')=-C((u\eta)R')=-C_\eta((gu)R')=0.$$

This proves (2). It gives the convergent Hodge equations along $F+t g^2h$: for $k\ge1$ the order-$k$ test at pole $n$ on $P\in S_K$ is a constant times $T_{k-1}(hP)$. Vary $h$ to get Hodge persistence on the entire local translated square system. We have proved this also when $2a=d$, but at equality it is only a pencil and (2) kills $g^2$, not necessarily $g$.

## 2. Positive slack turns the square family into a common support

For $\delta>0$, $g\ne0$, off $V(g)$ the translated linear directions $g^2S_\delta$ separate first jets. The parameter-and-singular-point incidence there is a smooth irreducible affine bundle of dimension $\dim S_\delta-1$. It is closed even with the projective factor because the first derivatives on $V(g)$ are unchanged. All fibers are finite since any projective curve meets $V(g)$. Generic separability gives nondegenerate Hessian (a kernel would be a vertical tangent) and a general discriminant member has just one singularity: at two points the discriminant normals would give proportional evaluations of $S_\delta$, impossible. Thus its meridians act trivially on the Hodge orbit by [M89 §3](../reports/VI_INTEGRABLE_POLARS.md), using the nonzero leading vanishing period of a pole-$n$ test, whose degree $K$ is nonnegative. The smooth incidence is an affine bundle over the complement of $V(g)$; invariant cycles and lowest weights as in M89 §4 give support modulo ambient. Since $[V(g)|_X]=aH$, the ambient power is supported there as well.

An actual supported rational Hodge class stays Hodge on all nearby $F+g S_b$: by proper support duality and top weights take a rational Hodge preimage from resolutions of the fixed support, then push into the fibers. These images are flat since the inclusions are the same continuous family; algebraicity of the preimage is **not** assumed. Working at a point of the unique reduced branch, this implies $g S_b\subset W$. Hence $H_a(u)=H_a$ generically, and the full support criterion holds. Conversely $H_a\subset G_a$ by multiplication, and [M101 §1–2](../reports/VI_SATURATED_SUPPORT.md) gives $G_a\subset H_a$ on the same general locus.

By M101 applied to $H_{a_*}=G_{a_*}$, there is support **modulo ambient** on the common base. Equivalently polarize the full linear periods over $H_{a_*}$ and apply M89 §§3–4. We have not intersected supports of different classes. Every $H_a$ vanishes on $Z$ since all multiples of degree $a_*$ belong to $H_{a_*}$. For any nonzero degree-$a$ polynomial vanishing on $Z$, its divisor also supports the omitted ambient power, so it supports the class and lies in $H_a$. This proves (1), including the zero-kernel case. The qualification cannot be dropped: the image supported on a plane in a sextic fourfold is its fundamental line, which need not contain its primitive projection.

## 3. Consequences and boundaries

Let $D_a=\binom{a+2n+1}{2n+1}$. For **fourfolds**, $c<D_{a_*}$ forces a proper divisor support and therefore a rational cycle. The asymptotic proportion of the equation space in this sufficient inequality is $1/32$, not a guaranteed proportion of Hodge loci. For any $n$, $c<\binom{a_*+n+2}{n+2}$ forces $\dim Z\le n+1$ by linear Noether normalization, giving algebraicity by support duality and Lefschetz $(1,1)$. The still smaller bound $c<\binom{a_*+n+1}{n+1}$ forces $\dim Z\le n$, so the integral $n$-dimensional components and the ambient power suffice. At a given degree one can use the actual Hilbert value from (1) instead of $c$.

Use the relative proper-cycle argument of M95 on a small branch chart to specialize algebraicity. For divisor support take a projective limit of the equations and test compact cycles off the limit in a local topological trivialization. For joint support use Hilbert limits of the actual reduced generic bases after restriction to one Hilbert polynomial, not just the vanishing of limiting equations. If the ambient power is nonzero off the limit, a single compact rational test cycle there pairs with it nontrivially. That same cycle misses the nearby bases and fixes the ambient coefficient by the ratio of two constant pairings. If the ambient power restricts to zero, it contributes zero on every fixed test cycle for all sufficiently close fibers, independently of the coefficient. This proves precisely support modulo ambient. The dimension of the common zero set of limiting equations by itself need not stay bounded.

Independent checks: [FiveHodge](../reviews/phase6-general-colon.md), [RationalStein](../reviews/phase6-balanced-colon.md). The primitive plane example in both reports explains why exact support on the entire common base was withdrawn.

The theorem is not a universal degree bound. In particular $I_{a_*}=0$ implies $H_{a_*}=0$. The first-rank $353$ sextic example has this property. No claim replaces the actual tangent by the period kernel. For an arbitrary smooth subfamily the construction up to support remains valid with its actual parameter tangent when lifts exist, but the resulting larger family need not be tangent to that **subfamily**; equality of colons uses the full local reduced branch.
