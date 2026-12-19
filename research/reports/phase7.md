# Phase VII research result · not a proposed solution of HC-Q

**Starting point.** A rigid rational marking on a smooth fourfold need not move inside any useful marked pencil. A surface correspondence of codimension three lowers a degree-four class to a divisor class under transpose. For $b_2=1$ and primitive rational Hodge rank one, if the latter is nonzero, pair it with a dual divisor on the surface, push forward and subtract $h^2\int_X h^2(-)/\int_X h^4$. This detects without assuming a nonzero self-intersection. [VII.1](../proofs/vii-surface-reconstruction.md) proves the pure-support, Hodge-lift and joint-return statements. The existence of a suitable correspondence does not follow from this linear algebra.

## Positive result

For $X=\{f(x_0,x_1,x_2)+g(y_0,y_1,y_2)=0\}\subset\mathbf P^5$, with both plane sextics smooth and primitive rational Hodge rank one, the line is algebraic. Under order-six rotation, a rational line has sign $+1$ or $-1$. For $+1$ use the join from the branch-curve product. For $-1$ the independent double-plane covers give a K3 tensor. In rank one this either comes from primitive divisors or gives a map of simple 21-dimensional Hodge structures. The scalar admittance test is $A^\dagger A=\lambda I$, $\lambda>0$. The lattices have equal determinant class and odd dimension, hence $\lambda$ is a rational square. Only **after normalization** is [Buskin's theorem](https://arxiv.org/abs/1510.02852) applicable. This is not an assertion that Buskin covers all K3-square tensors. [Full proof](../proofs/vii-hecke.md).

[VII.18](../proofs/vii-join.md) proves an integral result in the rotation-fixed packet for every block degree at least three. On rank-one split sextics the least supporting, restricting and rational-normal-function-singular twists agree. The minima are unbounded even for actual Hodge-locus codimension 407. They are bounded by a **computable function of the saturated square**. One arithmetic series has exact square $126n^2$, and the [finite certificate](../proofs/vii-effective-bound.md) and [exact extremal argument](../proofs/vii-extremal-twist.md) compute the worst supporting twist at each isometry denominator $n$. This is a proof that a finite search terminates, not a numerical execution of it.

## A relative construction that does not assume a cycle in the auxiliary image

Take two degree-two Picard-one K3 surfaces, with scalar rational Hodge endomorphisms on at least one primitive factor. Suppose an auxiliary construction produces **any nonzero rational Hodge image** in their primitive tensor with no $(4,0)$ part. [VII.27](../proofs/vii-forced-isometry.md) reconstructs a rational Hodge isometry line even if that image has **no rational $(2,2)$ vector**. If the two factors had independent Hodge groups, simplicity would force the image to contain the extreme. The remaining possibility identifies the two standard orthogonal representations. The reconstructed isometry is algebraic by Buskin. For any fixed finite list of the geometric tests the closure of the Picard-one testing locus has dimension at most 19 in the 38-dimensional product. Six disjoint graph planes give sharpness on the diagonal.

[The relative construction](../proofs/vii-relative-return.md) works on a smooth connected algebraic test stratum containing one such pair. After at most a double étale orientation cover it gives a single rational cycle on the product family with the specified primitive isometry on **every** fibre, including Picard jumps. Countability of Hilbert slots is used only after independent fibrewise algebraicity has been established. The [local avoidance theorem](../proofs/vii-local-avoidance.md) explains why the required auxiliary image cannot be presumed present on arbitrary pairs.

## The next unsupported marking

For equal blocks chosen from a five-dimensional, Picard-one K3 family with cubic real multiplication, [VII.19](../proofs/vii-real-multiplication.md) constructs the field $E=\mathbf Q[\theta]$, $\theta^3-\theta^2-2\theta+1=0$. For $K(3\theta-1)$, nonzero algebraic pairing supplies a nonscalar endomorphism, hence all of $E$ by composition. Ordinary detection of $K(\theta)$ would not do this. On a very general member, a nonscalar component on the K3 square needs geometric genus at least four; the last elliptic alternative is excluded by [two independent period derivatives](../proofs/vii-double-tangent.md).

[VII.22](../proofs/vii-order-sieve.md) recovers the integral multiplier order from an arbitrary projected symmetric detecting Hodge image, even for degree-seven endomorphism fields. [VII.23](../proofs/vii-packet-escape.md) explains the different outcomes of changing one integral lattice or both. In a specified simultaneous change the necessary surface degree grows faster than $\sqrt{14}\,n^2/3$ in the sense of a strict pointwise inequality [VII.24](../proofs/vii-quadratic-cost.md). [VII.25](../proofs/vii-local-orbits.md) places escaping examples in any open set of the polarized double-plane period domain. This changes the polarized varieties even though the rational Hodge structures are identified. It cannot show nonalgebraicity of a fixed marking.

**Unresolved.** Find a nonscalar geometric pull–push for the indicated K3 square, or prove none exists even with unbounded degrees and arbitrary supports. This specific subproblem is not a reduction of HC-Q for all varieties. On an arbitrary smooth fourfold there need not be an available split-system construction. The rational Hodge conjecture remains unresolved here. [Independent reviews](../reviews/phase7.md) · [reproduction instructions](../experiments/vii-reproduce.md). No originality, Lean verification, external acceptance or publication is claimed.

## 中文结论

即使辅助像本身完全不含有理 $(2,2)$ 类，在上述双平面 K3 条件下，它仍能确定一个代数等距对应。在有这种辅助像的光滑代数族中，至多二重 étale 覆盖后可构造同一个相对循环；其上同调作用在每个纤维上都正确，包括皮卡数跳跃点。不能据此假设任意四维簇都有所需的辅助几何。

对光滑分离变量六次四维簇，若本原有理霍奇空间是一维，本文给出了从标记构造代数代表的论证。检测所需的最小次数在实际霍奇轨迹余维固定为 407 时仍无统一上界，但在给定饱和整生成元自交数后有可计算的上界。这不是实际穷举出的数值。

超出一维后，特定三次实乘族的迹零标记仍没有找到代数代表。很一般点上，若能检测它，K3 曲面平方上必有几何亏格至少为四、作用不是标量的曲面分量。整格变化还给出次数下界。没有排除所有可能的代数循环；一般有理霍奇猜想未解决。
