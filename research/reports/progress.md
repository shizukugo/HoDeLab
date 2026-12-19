# Current research result / 当前研究结果

**EN.** The original rational Hodge problem remains unresolved. A sparse relation on a nodal section can be converted into an algebraic witness for a primitive pairing by the arguments in N1–N4. Those arguments do not produce a relation detecting a prescribed rational Hodge class. The first unsupplied case on this route is SD4 on arbitrary fourfolds.

**中文。** 原有理霍奇猜想尚未解决。N1–N4 的论证把结点截面上的稀疏关系转化为实现本原配对的代数循环，但没有从任意指定的有理霍奇类构造出能检测它的关系。沿此路径，尚未解决的最低维情形是一般四维簇上的 SD4。

## A sharp obstruction / 一个精确的障碍

**EN.** In J10 the family is a product of a plane blown up at three moving points with $\mathbf P^1\times\mathbf P^1$. The three points are collinear only at the central value. The strict transform $C$ times a ruling $L$ pairs nontrivially with an explicit flat primitive rational $(2,2)$ class, yet cannot deform even to first order. For every fixed jet order $q\ge1$ and all sufficiently large $d$ depending on $q$, the minimum loss among the stated degree-$d$ sections through $C\times L$ is exactly $d$ of $2ad^2+2d$ nodes, where $a=B\cdot C$. Equality forces the losses onto one ruling. The lower bound comes from the adjoint evaluation relation; a thickening of the zero section of a negative line bundle realizes it. Thus retaining a proportion tending to one is insufficient even with a flat Hodge class. The class itself is a signed rational combination of divisor products on every fiber.

**中文。** J10 取平面沿三个动点的吹起族，再与 $\mathbf P^1\times\mathbf P^1$ 作积。三点仅在中心纤维共线。直线的严格变换 $C$ 与一条母线 $L$ 的积，和一个明确给出的平坦本原有理 $(2,2)$ 类有非零配对，但该曲面连一阶变形都不存在。对每个固定的喷射阶数 $q\ge1$，当 $d$ 充分大（可依赖 $q$）时，所述经过 $C\times L$ 的 $d$ 次截面共有 $2ad^2+2d$ 个结点，其中最少恰好损失 $d$ 个，$a=B\cdot C$。取等号时，丢失的结点都在同一条母线上。下界来自伴随线丛的取值关系，上界由负线丛零截面的无穷小加厚实现。因此，即使霍奇型不变，保留比例趋于一的结点仍不足以迫使指定曲面变形。该类本身在每个纤维上都能用除子乘积的有理线性组合表示。

## Verification and next question / 核查与下一问题

**EN.** Independent internal reviews are recorded in `../reviews/`. The exact finite-field computations checked eight examples and two failures of the general-position rank on special grids. They are not a proof in characteristic zero. No Lean certification is claimed. The next variational question is whether a *change of signed representatives* can force a successful escape jet. It does not replace the absolute existence problem.

**中文。** 独立内部审查记录存于 `../reviews/`。有限域精确计算检验了八组例子，以及特殊网格中两次一般位置秩条件的失效；这些计算不能代替特征零的证明。没有声称通过 Lean 形式化验证。下一项变分问题是：能否通过更换有理循环表示，使其通过排除非支配分支的喷射检验？这不等于解决原猜想中的存在性问题。
