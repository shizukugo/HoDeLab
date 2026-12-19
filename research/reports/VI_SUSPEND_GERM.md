# M83 · Rank-one sextics with smooth moving representatives across the entire actual Hodge germ

Argument of LinearUpper. Here [M65](VI_DIHEDRAL_MARKS.md) is the seed and [M75](VI_CYLINDER.md) is extended to a **fourfold** seed. The quantitative estimates for the smoothed representative in §4 are supplementary and not used for §§2–3. The rank-one basepoint is selected after submersive incidence, not claimed to be an arbitrary member of the family.

**M78 passes the audit.** I found no fatal gap in the transfer, rank computation, or Baire argument. There is also a positive answer to the stronger existence question: **one can attain relative codimension arbitrarily close to one, with a smooth support moving over the entire actual Hodge germ, while excluding every previously prescribed degree bound.** The key is to suspend M65 rather than the surface marking of M78.

## 1. Audit of M75–M78

The decisive checks are as follows.

- The vertex regular sequence gives the stated free $A$-basis, with largest basis degree $rc$ of multiplicity one. The complementary-cylinder composition avoids the vertex and has the scheme-theoretic intersection multiplicities claimed in M75. Moreover $Lh=(\prod k_j)H^n$: impose a general base hyperplane on the correspondence and project; the exceptional vertex has smaller dimension than the resulting cycle. Thus the unprojected transpose preserves primitive middle classes.
- The determinant comparison in M75 is valid. Horizontality under unrestricted partner variations forces the top residue image into the determinant annihilator. The exchange argument takes place below the degree of the base polar generators, so it yields polynomial equalities, not merely congruences. The subsequent Higgs differentiations and the distinction between graded residues and actual higher-pole periods are correct.
- The compressed base algebra has socle $2c$, full Hilbert function through $c$, and generators in degree $c+1=d-1$ by the self-dual Koszul argument. Consequently
  $$
\dim(I_b)_{d-1}=d^2,\qquad \dim(I_b)_d=2d^2+2.
$$
  Modulo $J$, only the free-basis degrees zero and one contribute to the period tangent. The latter have multiplicity $2r$ because all $e_i\ge2$. The geometric family supplies only the four polars in each degree-one copy. Thus both bounds in (1), the excess $2r(d^2-4)$, and the balanced asymptotic fraction are correct.
- The upper bound on actual codimension comes from a genuine smooth image slice, not a tangent estimate. The lower bound comes from independent period equations. Neither proves equality with the geometric image. The full second-order lifting statement is justified by M75 §4 and PS1 but does not remove this distinction.
- For the rank-one argument the smallest residual base degree in total degree $s$ is $2c$. Modulo $J$, the derivative along the marked surface germ therefore leaves exactly one functional, supported on the unique highest vertical basis summand. The unrestricted presentation derivative leaves none. The finite-type bounded-Chow exclusion must be performed before choosing the rational marking, as M78 does. The real incidence projects openly onto the presentation base and submersively onto the flat vector space; these are distinct statements, and both hold.

There is a useful shorter proof of the bounded-witness exclusion. Select rational rays in a compact open part of the real incidence on which the signed primitive square is positive. The primitive integral generators of these rays have unbounded square. If $Lb=j a$ with $b,a$ indivisible, then $j\mid\prod k_j\ell_j$ by the integral transpose and $L^tL=\kappa$. Thus the target generator has unbounded signed square too. After selecting primitive rational rank one, M67 §2 gives, for every detecting integral $n$-fold $Z$,
$$
\deg Z\ \ge\
\sqrt{\frac{(-1)^n a^2}{d(d-1)^{n+1}}}.
\tag{3}
$$
Indeed $d[Z]_{\rm prim}$ is a nonzero integral multiple of $a$. This proves the same exclusion without the unrestricted-Chow argument, and makes its order quantitative.

The restrictions remain essential: the examples are chosen **after** the degree cap; the smooth center in M78 is not the smoothness of its pushed-forward representative; and the moving presentation family has not been proved to exhaust the full marked germ.

## 2. A stronger existence theorem: suspend the sextic fourfold

For every $n\ge2$ put $t=n-2$, and define
$$
D_n=\binom{2n+7}{6},\qquad
j_n=2t\binom{2n+4}{3}-\binom{2t}{2}.
$$
There exist smooth sextics $X^{2n}\subset\mathbf P^{2n+1}$ with primitive rational Hodge space a line, whose marked **period scheme is smooth** of actual codimension
$$
\boxed{C_n=D_n-j_n-62-12t.}
\tag{4}
$$
Its relative codimension is $1-30/n^2+O(n^{-3})$. For each fixed $n$, the indivisible generator has arbitrarily large signed square. On suitable such members one smooth connected integral $n$-fold moves over the **whole** marked germ and represents a nonzero multiple of the marking modulo the ambient class. Every previously fixed bound on detecting $n$-folds can simultaneously be excluded.

In particular the quantifiers are
$$
\forall\varepsilon>0\quad\exists n\quad\forall B
\quad\exists(X,a)
$$
with equation degree **six fixed throughout**, relative codimension $>1-\varepsilon$, and no detector of degree $\le B$.

### Proof

Use a good M65 order-four or order-five sextic fourfold $G(x)$ in six variables, with marking $b$. The needed M65 inputs, including the multiplication certificate, are
$$
\begin{gathered}
\dim(I_b)_6=62,\quad
(I_b)_5=\langle G_0,\ldots,G_5\rangle,\quad
(I_b)_{\le4}=0,\\
(I_b)_6 A_6=\ker\lambda_b\subset A_{12}.
\end{gathered}
\tag{5}
$$
The last equality is the $KV=\ker\lambda$ assertion lifted from the Jacobian quotient; the polar multiples already belong to the displayed product. The marked seed germ is smooth, is exhausted by the invariant family and coordinate changes, and carries algebraic representatives throughout by M64–65.

In $2t$ further variables put
$$
F=G(x)+\sum_{i=1}^t M_iN_i,\qquad \deg M_i=\deg N_i=3.
$$
Take arbitrary mixed cubics on a smooth open. This open is nonempty by splitting disjoint vertical Fermat sextics, followed by general perturbation; the center can also be smooth.

The M75 correspondence works verbatim with a fourfold base, using the projective bundle over $G$ and the selected $t$ cuts. It gives
$$
L^tL=(-9)^t,\qquad I_{Lb}=J+I_bS,\qquad J=(M_i,N_i)_i.
\tag{6}
$$
For clarity, the residue argument is even shorter here. The holomorphic seed residue has numerator $1$. Its image in $H^{n+2,n-2}$ has numerator degree $4t$. Partner variation forces it into the annihilator of $J$; the Koszul comparison identifies that degree of the annihilator with the single line generated by the vertical Jacobian determinant $D$. The image is nonzero by the composition identity. Two base Higgs differentiations now give multiplication by a nonzero scalar times $D$ on the middle residue space, because $A_6A_6=A_{12}$. Freeness then gives (6).

The degree-six tangent is exactly
$$
J_6+(I_b)_6+
\sum_{\nu=1}^{2t}y_\nu\langle G_0,\ldots,G_5\rangle.
\tag{7}
$$
Unlike the surface seed of M78, there is **no excess**: every degree-five annihilator of the base is already a coordinate polar. The unrestricted factor variations fill $J_6$; the marked seed germ fills $(I_b)_6$; linear coordinate changes supply all the last terms. Their dimensions modulo the preceding terms are $j_n,62,12t$, respectively. A transverse parameter slice fills the smooth envelope of the independent period equations by the inverse function theorem. Hence all remaining equations vanish on that envelope, proving (4) scheme-theoretically. All nearby marked classes are algebraic by transfer from the seed.

For rank one, a primitive flat vector Hodge on an open of this germ annihilates
$$
\bigl(J_6+(I_b)_6\bigr)S_{4t+6}.
$$
Modulo $J$, the residual base degrees at the middle pole are at least $12$. At degree $12$ use (5). At every larger degree the base product ideal fills the entire space: indeed if a degree-13 functional kills $A_1\ker\lambda_b$, its contractions have the form $c_i\lambda_b$. Commuting contractions would give nonzero linear annihilators of $\lambda_b$ unless all $c_i=0$, contradicting (5). Induct upwards. Thus only the unique top vertical basis summand leaves a one-dimensional functional quotient. Baire removes every other rational Hodge vector.

Finally, $Lh^2=3^tH^n$, by the same dimension argument at the vertex. The integral transpose therefore shows $Lb=j a$ with $j\mid9^t$. Consequently
$$
(-1)^n a^2=9^t b^2/j^2
$$
is unbounded at fixed $n$. Apply (3). The exclusion even persists on a sufficiently small neighborhood: bounded-degree primitive projections have bounded Hodge norm by M67, so in a relatively compact flat chart only finitely many integral candidate vectors occur; shrink away from their closed Hodge loci.

## 3. Smooth supports sweeping the full germ

At every point of the smooth marked germ just constructed the marking is algebraic. The static smoothing argument of [P3](../proofs/finite-flexibility.md), or [Kleiman, §§5.2–5.8](https://www.numdam.org/articles/10.1007/BF02684605/), therefore gives a smooth connected $n$-fold of class $u a+vH^n$, $u\ne0$. The construction uses a sufficiently positive bundle and a rank-drop locus of codimension $n$; the deeper rank drop has codimension $2(n+1)>2n$, and the kernel-incidence zero scheme gives connectedness.

Now take the countably many smooth connected relative Hilbert incidences over a simply connected marked ball, retaining the components with the specified flat equality for some $u\ne0,v$. They cover the ball. Stratify by smooth source and differential rank. The images of the nonsubmersive strata have measure zero, so one incidence is submersive over an open. Choose the very general rank-one point there, retaining the square and degree exclusion. A local analytic section supplies a *single* smooth family over the entire marked germ at that selected point. Conversely, every deformation of this embedded support transports its class and so stays in that marked Hodge germ. Thus its local incidence sweeps precisely the actual reduced marked germ.

This argument uses pointwise algebraicity throughout the germ, not algebraicity just at the center. It also explains why substituting M78 alone would not suffice.

## 4. Geometric complexity

Write $Q=(-1)^na^2$. At fixed $n$, the minimum degree of an unrestricted integral detecting component in these examples is
$$
\boxed{\Theta_n(\sqrt Q).}
$$
The lower bound is (3). For the upper bound use M70 on the seed, followed by the suspension correspondence, whose degree multiplier is $3^t$; equivalently apply M67 to the resulting bounded family of surface correspondences. A signed representative of a fixed multiple of $a$ has total degree $O_n(\sqrt Q)$; at least one component detects.

One also obtains a **smooth** moving representative of degree $O_n(Q^{n/2})$, without claiming that exponent optimal. Here is a higher-codimension extension of the finite-cylinder construction establishing that bound.

1. Compose the bounded M70 surface correspondences with $L$. Replace each integral correspondence $\Theta\subset R\times X$ of codimension $n+1$ by a general sufficiently twisted rank-drop locus $J$, using a bounded locally free syzygy of $\mathcal O_\Theta$. Its class is $\pm n![\Theta]$ plus ambient terms by the leading Chern character. The deeper drop has codimension $2(n+2)>2n+2$, and five-point interpolation makes $q:J\to X$ finite since $5(n+1)>2n+10$. All choices are bounded before choosing the marking.
2. For lifted line bundles $P$ on $J$ both $P$ and $P^{-1}$ become generated after $O_n(\sqrt Q)$ twists by $q^*H$, by M66 and relative ampleness. The finite sheaves $q_*P,q_*\mathcal O_J$ have projective dimension $n-1$ on $X$. They admit partial resolutions through any fixed length by bounded numbers of line bundles with twists $O_n(\sqrt Q)$. To see the rank bound, resolve $P$ first on $J$: a generated bundle needs at most rank plus $\dim J$ general generators. The next kernel has generated twisted dual, and its determinant is controlled by the preceding determinant and twists; the exterior-power identity for the kernel thus gives generation after another linear twist. Push this resolution through the finite map. Replace the resulting $q_*\mathcal O_J(-s_i)$ blocks by their bounded fixed resolutions on $X$, increasing successive twist gaps by a fixed constant to lift the maps by Serre vanishing. The successive kernels are extensions of the pushed kernels by twists of the fixed syzygies, so the ranks and twist bounds remain as asserted.
3. Use syzygies of opposite parity for $q_*P$ and $q_*\mathcal O_J$, beyond the locally free threshold. GRR gives $\operatorname{ch}_n(q_*P-q_*\mathcal O_J)=q_*c_1(P)$, with all lower characters zero. The signed syzygy combination is an actual bounded-rank bundle up to ambient line bundles, with the prescribed primitive $n$-th character. A further linear twist gives an ample generated bundle. Its ambient $n$-th Chern term is $O_n(Q^{n/2})$; the primitive term is a fixed nonzero multiple of $a$. Apply the smooth rank-drop construction and the same submersive Hilbert selection.

The sharp order above concerns unrestricted detectors, not the minimum among smooth detectors.

**Scope.** A smooth effective support represents the marking modulo the ambient term; a nonzero primitive class itself cannot be the class of a single effective subvariety. A smooth ample divisor cannot support it either, by weak Lefschetz. The positive statement concerns smooth middle-dimensional supports. The construction is distinct from the separated join formula of [Duque Franco–Villaflor Loyola, Theorem 1.2](https://arxiv.org/html/2312.17222v4#S1.Thmtheorem2): unrestricted mixed factors and the no-extra-polar seed are what give the entire smooth Hodge germ here.
