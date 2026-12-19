# IX.62 · Stable full rank with the exact similarity on a codimension-one space

See the [independent verification, §5](../reviews/ix-dirac-square-ref.md), including a smaller scale. The exact 21-dimensional space below is **not** a polarization perpendicular.
This note uses the smooth Kummer pair, matched wall and wall triples of [IX.59](ix-dirac-fusion.md), and the geometric Dirac products of [the directed square](ix-dirac-square.md). In particular $M=B(V)$, $B=-\kappa_{2,\mathrm{mix}}$, and $K_X,K_Y$ are the negative eight-lattices. The construction with simultaneous independent bottom entries in [the fusion review, §7](../reviews/ix-dirac-fusion-ref.md) gives a different actual example of rank 170. We allow nontrivial matrix spaces over a common moving vertex, and arrange the mixed block to be **exact on seven of the eight missing rational directions** while retaining strict slope tests. The defect on the eighth can be made arbitrarily small with **one fixed multiplier** and fixed source and target surfaces.

## 1. Result

Let $p_i,q_i$ be the rational orthogonal frames of §4 of the directed square, of respective squares $-1,-2$. Take
$$ \Phi=M-\sum_{i=1}^8 p_i\otimes q_i,\qquad p=p_1,\quad q=q_1,\quad N=16. $$
Thus $\Phi$ is an actual rational Hodge similarity on the special pair. There are algebraic vector bundles $E$ on $X\times Y$ with
$$ \frac1N B(E)=\Phi+(1-\gamma)p\otimes q,\qquad 0<\gamma<1,\qquad \gamma\longrightarrow1. \tag{1} $$
In particular $B(E)$ is invertible, equal to $N\Phi$ on $p^\perp$ of dimension **21**, and
$$ B(E)^\dagger B(E)=2N^2(I-(1-\gamma^2)\operatorname{pr}_{\mathbf Q p}). \tag{2} $$
The bundles are stable on general fibres of **both** projections for ample separating rays $h,k=B(E)h$, also stable on the product for every positive combination of these rays. The same chambers contain choices with $k=N\Phi h$. At the original nonseparating wall the restrictions to **all** fibres are semistable. Neither of these stability claims is a claim of equality in the transport theorem. In fact (2) gives strict excess at every separating ray. In particular $p^\perp$ has signature $(3,18)$, not the primitive cohomology of a projective Picard-one K3.

## 2. The array and its actual extension classes

Use an index set of size $m=14$ consisting of the two signs at each $i=2,\ldots,8$. Use indices $I=(i,e)$ on $X$, $J=(j,f)$ on $Y$. For large positive even $a,b$ choose stable bundles $F_I,G_J$ at the original wall with
$$
\begin{array}{ll}
 v'(F_I)=(a,x_I,-u),& x_I=ap+2e p_i,\quad u=a/2+C_X,\\
 v'(G_J)=(b,y_J,-v),& y_J=bq+2f q_j,\quad v=b+C_Y .
\end{array}                                                        \tag{3}
$$
Here $C_X,C_Y$ are fixed sufficiently large positive integers. Indeed, relative to $\beta_X+p$, start with rank two of deviation $2e p_i$ and last coordinate $-C_X$ by the point construction. The determinant is integral, and the shift in the last coordinate integral by $\beta_X^2=-2$, $p^2=-1$, orthogonality and the even rank. Add $(a-2)/2$ distinct rank-two isotropic types of deviation zero there. The first Ext pairing against the initial bundle is $2C_X$. Smooth by the star argument of §4 of the directed square. The construction on $Y$ is identical with $q^2=-2$. Thus the constants are common to all the indices, and need not grow with rank. The partners $L_I=\mathcal D_X F_I$ and $H_J=\mathcal D_Y G_J$ are stable of triples $(2u,0,-a)$ and $(2v,0,-b)$ by IX.59. All $L_I$ are distinct: the two leaves of a common middle vertex have opposite deviations, impossible here by the common $ap$ component. Likewise for $H_J$.

Write $U=\mathbf C^N$, $D=ab+2uv$, $r=D-1$, and
$$ l_{IJ}=Nr+ef\,\mathbf1_{i=j}. $$
Use the following three layers, listed from quotient to subbundle:
$$
 V\otimes U,\qquad
 \bigoplus_I P_I\otimes U\ \oplus\ \bigoplus_J Q_J\otimes U,\qquad
 \bigoplus_{I,J} R_{IJ}\otimes Z_{IJ},                                \tag{4}
$$
where $P_I=F_I\boxtimes L_I$, $Q_J=H_J\boxtimes G_J$, $R_{IJ}=F_I\boxtimes G_J$, and $\dim Z_{IJ}=l_{IJ}$. On the first arrows use the nonzero links of the directed square times the identity of $U$. Write $W_{IJ}=\operatorname{Ext}^2(V,R_{IJ})$, of dimension $D$. For every pair choose a surjection
$$ T_{IJ}: U\otimes W_{IJ}^*\longrightarrow Z_{IJ} $$
whose kernel contains no nonzero tensor of left support in a proper subspace of $U$. This can be done: the kernel dimension is $N-ef\mathbf1_{i=j}\le17$, and the determinantal cone of support $<N$ has codimension $D-N+1\ge17$ for our large ranks. The projective dimension bound gives the desired avoidance for a general kernel. With (2) of the directed square identify this tensor with an arrow out of $P_I\otimes U$, and its negative with the companion arrow out of $Q_J\otimes U$. The relation holds entrywise, so the two ordinary algebraic extensions give a bundle. The lift is unique as an extension class by the first-Ext vanishing there. In particular one is not taking a direct sum of independent squares.

## 3. Strict chamber tests

For each $T=T_{IJ}$, $Z=Z_{IJ}$ and any auxiliary vector space $B$, every subspace $S\subset B\otimes U$ satisfies
$$ \dim (1_B\otimes T)(S\otimes W_{IJ}^*)\ \ge\ \frac{\dim Z}{N}\dim S.             \tag{5} $$
For $B=\mathbf C$, the map on $S\otimes W^*$ is injective for every proper $S$ by construction, giving a **strict** inequality when $S$ is also nonzero, and it is surjective for $S=U$. Filter $B$ by a complete flag; the associated graded image contains the images from the graded pieces of $S$, proving the general bound. For $S=B\otimes U'$ with $0<\dim U'<N$ and $B\ne0$ strictness persists.

On an $X$-fibre over general $t\in Y$, all the types in the wall grading are stable. The different types among $V_t,F_I,H_J$ are pairwise nonisomorphic by (3), their partner vectors and the preceding distinctness argument. Consider a saturated proper nonzero subsheaf at equality of wall slopes. Use its graded images saturated in the layers, as in §2 of the directed square: all are parallel summands, and extension entries from selected multiplicities to unselected quotients must vanish on each adjacent pair. A selected subspace $U'\subset U$ on top of dimension $z$ forces the middle to contain every $F_I\otimes (L_I)_t\otimes U'$ and every $H_J\otimes (G_J)_t\otimes U'$ by the two fibre injections. Write the actual middle multiplicities as $f_I\ge 2uz$ and $s_J\ge bz$, with the latter subspaces $S_J\subset (G_J)_t\otimes U$. Then the required bottom multiplicity for $F_I$ is at least
$$ \sum_J (l_{IJ}/N)s_J . $$
Indeed the entries out of $Q_J$ are precisely (5), since the composition identification is an isomorphism on the first Ext space of surface bundles. They land in separate bottom summands for different $J$, even if the saturated subspace itself need not be a coordinate subspace. If $0<z<N$ and every $s_J=bz$, this lower bound is strict by the last case of (5).

Use $h=h_0+t' p$, $t'>0$ sufficiently small. Put
$$ n=2+2m(au+bv)+m^2 r ab,\qquad d=t' a m(2u+mr b)/n,\qquad c=t'a(2+2mbv)/n. $$
Here the rank is $Nn$ and the mean deviation degree is $-d$. Thus the relative weights per occurrence of $V_t,H_J,F_I$ are respectively $2d,2vd,-c$, with $c=a(t'-d)$. By the constant column sums $\sum_I l_{IJ}=Nmr$, the weight of the selection is at most
$$ 2dz -c\sum_I f_I+(2vd-cmr)\sum_J s_J . $$
The last coefficient is strictly negative since $r>2uv$, and substituting the lower bounds for $f_I,s_J$ gives zero, the proportional total weight. Equality would require all the lower bounds sharp, including (5) in the bottom. For $0<z<N$ this is impossible; for $z=0,N$ it requires the zero or the full rank, excluded. Thus the wall equalities have become strict. For strictly smaller slopes apply the uniform determinant bound of the directed square. The same proof, using the constant row sums and either identification with $W_{IJ}$, gives strict stability over general points of $X$ for $k=k_0+t''q$, $t''>0$ small (the common degree on that side is $-2bt''$). Both results persist in open neighborhoods. The all-fibre wall claim and product stability now follow as in the directed square.

## 4. Actual singular values

The first deviations divided by $N$ are $m(2u+mrb)ap$ and $m(2v+mra)bq$. The exterior mixed character divided by $N$ is
$$ m^2rab\,p\otimes q+\frac{16}N\sum_{i=2}^8 p_i\otimes q_i. $$
Indeed each alternating two-by-two contribution gives the product of differences $4p_i\otimes4q_i$. Centering, with the moving part restored, gives (1) with
$$ \gamma=\frac{2m^2ab(r-2uv)}{n}
 =\frac{2m^2ab(ab-1)}{2(1+mau)(1+mbv)+m^2ab(ab-1)}.                  \tag{6} $$
As $u>a/2$, $v>b$, it lies strictly between zero and one, and tends to one as $a,b$ both tend to infinity. In particular the two rays described in §1 are available: $N^{-1}B(E)(h_0+t'p)=k_0+\gamma t'q$ and $\Phi(h_0+t'p)=k_0+t'q$. Perturb $h$ slightly to a separating ray and take its actual image in the open chamber. Separation is preserved because both maps are rational isomorphisms on divisor spaces (including the eigenray exclusion by conjugation).

As cycle classes on this special pair the exact $\Phi$ already occurs by IX.58. Here the substantive extra conclusions are stability on both general fibres and the uniform operator estimate with one fixed period scale. The ranks grow and this is **not** a specialization argument in a bounded moduli space. No limiting bundle or correspondence on another K3 is inferred.
