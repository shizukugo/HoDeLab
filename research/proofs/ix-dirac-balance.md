# IX.63 · A matrix balance identity for arbitrary directed Dirac grids

[Independent proof and tilted examples](../reviews/ix-dirac-balance-ref.md). The latter change the wall category; the strict assertion below is not a general strictness assertion on other categories.
Use the notation of [the directed square](ix-dirac-square.md) and [the simultaneous construction](ix-dirac-grid.md). This proves the strict bound for the entire following class, **not** just equal multiplicities or a generic choice of the bottom maps. The scalar completion of squares was also obtained independently in [the square review](../reviews/ix-dirac-square-ref.md). The extra issue here is that taking the dimension of a sum of intersections as a sum of dimensions need not work. We use a finite-dimensional metric minimization, giving an actual matrix identity with nonnegative error terms.

## 1. Scope and reduction to a quiver

On the same matched Kummer wall take lists $F_i,G_j$ of pairwise nonisomorphic stable bundles on each side, with triples $(a_i,x_i,-u_i)$ and $(b_j,y_j,-v_j)$, all charges positive and all deviations nonzero in the anti-spaces. Write $L_i=\mathcal D_X F_i$, $H_j=\mathcal D_Y G_j$. Use the following successive layers from top quotient to bottom subbundle:
$$
 V^{\oplus N},\qquad \bigoplus P_i^{\oplus m_i}\oplus\bigoplus Q_j^{\oplus n_j},\qquad \bigoplus R_{ij}^{\oplus r_{ij}},
$$
where $N>0$, $P_i=F_i\boxtimes L_i$, $Q_j=H_j\boxtimes G_j$, $R_{ij}=F_i\boxtimes G_j$. Allow arbitrary extension matrices, only assuming that the three layers exist. These are the only possible incidences between consecutive layers: all $P_i,Q_j$ links out of $V$ are one-dimensional, and the bottom can only receive from the corresponding $P_i,Q_j$ by Künneth, stability and nonzero deviations. Moreover $\operatorname{Ext}^1(V,R_{ij})=0$. No limitation to disjoint single squares, full coordinate maps or independent arrow entries is imposed.

**Theorem.** Suppose $E$ so obtained is one-sided semistable for the $X$-slope at an ample $h$ (every saturated smaller-rank subsheaf has at most the mean vertical slope). Write $p_0$ for the orthogonal projection of $h$ to $K_{X,\mathbf R}$, and $|\ |,\langle\ ,\ \rangle$ for the negative of the cup metric on the two definite spaces. If $p_0\ne0$, then
$$ |B(E)p_0|<\sqrt2\,N |p_0|,\qquad (B(E)h)^2>2N^2h^2. \tag{1} $$
Thus even a nonseparating off-wall $h$ cannot work. This is a bound **on the tested ray**, not on the operator norm. Interchange the surfaces for the opposite test.

Write $\delta=c_1(E)_X/\operatorname{rk}E-\beta_X$ and $d=\langle\delta,p_0\rangle$. The top quotient implies $d\ge0$. For each index that occurs in $P$ or $R$, $\langle x_i,p_0\rangle-a_i d\ge0$: use the subbundle consisting of the preimage of the $P_i$-part over its own bottom row (or the bottom on its own). This exists since the entries to the other rows vanish. If $d=0$, all these differences vanish by total weight, so $B(E)p_0=0$. Otherwise put
$$ p=p_0/d,\qquad t_i=\langle x_i,p\rangle-a_i\ge0 . $$
The weights divided by $d$, in order $V,P_i,Q_j,R_{ij}$, are
$$ 2,\qquad -2u_i t_i,\qquad 2v_j b_j,\qquad -b_j t_i . $$
Zero $t_i$ can be omitted from the balancing problem: their $P$ and bottom terms have weight zero, and a subrepresentation on the other vertices extends by zero there in the dual diagram below.

Dualize the multiplicity spaces, writing $U,D_i',J_j,Z_{ij}$ of dimensions $N,m_i,n_j,r_{ij}$ respectively. Write $W_{ij}=\operatorname{Ext}^2(V,R_{ij})$ of dimension $D_{ij}=a_i b_j+2u_i v_j$. The dual multiplicity diagram has maps
$$
 D_i'\to U,\quad A_j:J_j\to U,\quad Z_{ij}\to D_i'\otimes W_{ij},\quad Z_{ij}\to J_j\otimes W_{ij} .
$$
Use the two isomorphisms (2) of the directed square with one sign changed. The composites to $U\otimes W_{ij}$ agree by the necessary Yoneda relation. A subrepresentation uses all the coefficient arrows, i.e. subspaces compatible with these maps with the $W$ factors unchanged. For every subrepresentation the cost
$$ 2\sum_i u_i t_i\dim D_i'+\sum_{ij} b_j t_i\dim Z_{ij}
 -2\dim U-2\sum_j b_j v_j\dim J_j                                   \tag{2} $$
with its own dimensions is nonpositive. It vanishes on the total representation.

Indeed the subspaces dualize to quotients. On the lower extension the pushout to the bottom quotient descends to the selected middle quotient since the excluded entries to the bottom quotient vanish. This gives the quotient map of lower extensions. For the top extension push out along this quotient. The restriction to the excluded top has zero image in the first Ext to the selected middle; it therefore vanishes since the first Ext from $V$ to the bottom is zero. Thus one gets an actual quotient bundle of $E$ with the selected graded pieces. Its normalized relative degree is the negative of (2), as required. Notice that the argument also works for non-coordinate subspaces.

## 2. A balancing lemma

We may work with the direct sum of stable graded representations of cost zero: if a proper nonzero subrepresentation has cost zero, split into it and the quotient and repeat. Each remains semistable by taking inverse images, the linear relations persist, and dimensions at each vertex add. On such a direct sum one can choose Hermitian metrics with the following properties. All traces below are ordinary, unnormalized matrix traces.

* The $D_i'$ identify with subspaces of $U$; denote their orthogonal projections by $P_i^0$. Each $A_j$ is a contraction, and $Z_{ij}$ identifies with a subspace of $J_j\otimes W_{ij}$. Let $\rho_{ij}$ be the partial trace over $W_{ij}$ of the orthogonal projector onto that subspace.
* The operators
$$ \Gamma_j=\sum_i t_i\rho_{ij}-2v_j I_{J_j}\ \ge0,
 \qquad (I-A_j^*A_j)\Gamma_j=0 $$
obey, on putting $G_j^0=A_j\Gamma_j A_j^*$, $R_{ij}^0=A_j\rho_{ij} A_j^*$,
$$
 2\sum_i u_i t_i P_i^0+\sum_j b_j G_j^0=2I_U,
 \qquad 0\le R_{ij}^0\le D_{ij}P_i^0 .                              \tag{3}
$$
In particular $\operatorname{tr}G_j^0=\sum_i t_i r_{ij}-2v_j n_j$.

Here is a proof, allowing real weights. Work on one stable graded representation, meaning every proper nonzero subrepresentation has strictly negative cost. First $D_i'\to U$ is injective by testing a kernel. A kernel of $Z_{ij}\to J_j\otimes W_{ij}$ must then map to zero on the $D_i'$ side by the relation, so is zero too. One may now forget the $Z_{ij}\to D_i'\otimes W_{ij}$ arrows **for the stability test**: enlarge each selected $D_i'$ to the inverse image of the selected part of $U$. The omitted arrows are satisfied by the relation. Enlargement strictly raises the cost if it changes the selection; this proves stability for the reduced diagram as well.

Fix positive metrics on all $W_{ij}$. Vary positive Hermitian forms $H$ on $U$ and $Y_j$ on $J_j$, subject to $Y_j\ge A_j^* H A_j$ (here pullback of forms). Minimize
$$
 2\sum_i u_i t_i \log\det H|_{D_i'}
 +\sum_{ij} b_jt_i\log\det (Y_j\otimes I)|_{Z_{ij}}
 -2\log\det H-2\sum_j b_jv_j\log\det Y_j .                       \tag{4}
$$
Use fixed volume elements; zero spaces contribute zero. A common scalar multiple does not matter by zero total cost. The feasible set is nonempty.

For the compactness point normalize the largest eigenvalue among all forms to one in reference bases. Suppose the smallest tends to zero and divide logarithms of eigenvalues by the negative logarithm $L$ of this smallest value. Pass to convergent orthonormal eigenbases and limiting normalized exponents in $[-1,0]$. At a noncritical threshold $s\in(-1,0)$ take the limiting spans of eigenvectors with exponent $<s$. These are compatible for $A_j$: a matrix coefficient from a lower input exponent to a larger output exponent tends to zero by the contraction inequality. On $D_i',Z_{ij}$ use the intersections with the low subspaces (tensoring with the fixed $W_{ij}$ where appropriate). This is a nonzero proper subrepresentation of the reduced diagram at every such threshold. For a restriction determinant the lower limit of its logarithm divided by $L$ is at least the sum of the induced subspace exponents. Indeed in the limiting eigenbasis choose a nonzero maximal minor of greatest exponent sum; its coefficient stays bounded away from zero in Cauchy–Binet. Greedy choice of independent coordinate functionals from highest exponent down gives the exponents with precisely the intersection filtration just described: the number of chosen rows above a threshold equals the rank of the projection to those rows of higher exponent. For the two unrestricted negative terms the limits are exact. Hence the lower limit of (4) divided by $L$ is bounded below by the integral from $-1$ to zero of **minus** the cost of the low subrepresentation. This is strictly positive. This rules out escape from a minimizing sublevel and gives a minimum.

In orthonormal frames for the minimizing forms, differentiation in $Y_j$ gives $b_j\Gamma_j$. Adding any positive semidefinite increment and then scaling the slack $Y_j-A_j^*H A_j$ in both directions gives positivity and the support condition. Vary $H$ freely, varying $Y_j$ to keep the slack fixed. This gives the equality in (3). Finally $0\le\rho_{ij}\le D_{ij}I$, and the composite relation puts the image of $R_{ij}^0$ inside $D_i'$, proving the inequality there. Orthogonal direct sums prove all assertions for the graded diagram. In particular, since $A_j$ is an isometry on the support of $\Gamma_j$,
$$ \sum_i t_i\operatorname{tr}(R_{ij}^0 G_j^0)=\operatorname{tr}((G_j^0)^2)+2v_j\operatorname{tr}G_j^0. \tag{5} $$

## 3. The defect identity

Put
$$
 X_0=\sum_i x_i t_i P_i^0,\qquad Y_0=\sum_j y_j G_j^0,
 \quad C=\sum_i a_i t_i P_i^0,\quad S=\sum_i t_i^2 P_i^0,\quad
 A=\sum_i u_i t_iP_i^0,\quad B=I-A=\tfrac12\sum_j b_j G_j^0.
$$
These are vector-valued Hermitian matrices for the first two expressions, and ordinary positive semidefinite matrices for the others. In particular $0\le A,B\le I$. Use norms squared with an ordinary trace on matrices. Then
$$
 B(E)p=\operatorname{tr}Y_0,\qquad B(E)|_{K_X^\perp}=NM|_{K_X^\perp}.
$$
Indeed the exterior contribution after centering on $X$ alone is $-\sum_{ij}r_{ij}(x_i-a_i\delta)\otimes y_j+\sum_j n_j 2v_j\delta\otimes y_j$. The $P$ terms carry no second deviation. Contract with $p$ and use (3).

Define $S^X_{il}=2\mathbf1_{i=l}+a_i u_l+u_i a_l-\langle x_i,x_l\rangle$, and $S^Y$ similarly. These have nonnegative entries, exactly the first Ext dimensions on the two surfaces by stability, duality and Riemann–Roch. The following is an equality:
$$
\begin{aligned}
 N|p|^2-\tfrac12\|Y_0\|^2
 ={}&\|pI-X_0\|^2
 +\sum_{i,l} S^X_{il}t_i t_l\operatorname{tr}(P_i^0 P_l^0)
 +\tfrac12\sum_{j,k}S^Y_{jk}\operatorname{tr}(G_j^0 G_k^0)\\
 &+\sum_{ij} t_i\operatorname{tr}\big((D_{ij}P_i^0-R_{ij}^0)G_j^0\big).  \tag{6}
\end{aligned}
$$
To check, $\langle p,X_0\rangle=C+S$; adding the $X$ Ext sum to $\|X_0\|^2$ gives $2\operatorname{tr}(S+CA)$. Thus the first two terms give $N|p|^2-2\operatorname{tr}(CB)$. The last term by (5) equals
$$ 2\operatorname{tr}(CB)-\sum_j\operatorname{tr}((G_j^0)^2)-2\sum_j v_j\operatorname{tr}(B G_j^0), $$
which proves the formula using the $Y$ analogue. Every term is nonnegative, as follows from (3) and nonnegativity of the trace of a product of positive semidefinite matrices. There is also the variance term $\tfrac12\|Y_0-I\operatorname{tr}(Y_0)/N\|^2$ for the defect with $|B(E)p|^2/(2N)$ in place of $\|Y_0\|^2/2$.

## 4. Why the last defect cannot vanish

We record the elementary input on the fixed wall. Every stable **spherical** bundle in these surface categories is a line. For rank $a>1$ test against the entire coset of wall lines of deviations $l$ from [the fusion review, §6](../reviews/ix-dirac-fusion-ref.md), of charge $|l|^2/2-1$. Nonnegative first Ext gives
$$ |l-x/a|^2/2\ge1-u/a+|x|^2/(2a^2). $$
The right side for a spherical bundle is $1+1/a^2$. But in the positive form divided by two the coset is a translate of $E_8$, of covering radius at most one. To see this in the two $D_8$ cosets, take distances $c_i\in[0,1/2]$ to nearest integers. If $\sum c_i\le2$, rounding and repairing parity in the largest coordinate costs in squared distance at most $\sum c_i^2+1-2\max c_i\le1$. Otherwise use half-integers, whose distances $1/2-c_i$ sum to less than two, with the same parity repair. The fixed translation makes no difference.

If equality holds in place of (1), (6) vanishes. The active $P_i^0$ and the nonzero $G_j^0$ have nonzero trace of the square, so by the diagonal Ext terms all their corresponding bundles are lines. In particular $C\le A$ since $u_i\ge1$. Also $X_0=pI$, hence $C+S=|p|^2 I$, and the sum of the first two right-hand terms of (6) gives $2\operatorname{tr}(CB)=N|p|^2$. This implies $\operatorname{tr}B\ge N/2$. But the last term of (6) is zero too. Its expanded expression in §3 gives
$$ 2\operatorname{tr}(CB)=\sum_j\operatorname{tr}((G_j^0)^2)+2\sum_j v_j\operatorname{tr}(BG_j^0)>4\operatorname{tr}(B^2) $$
since $b_j=1,v_j\ge1$ on the nonzero terms and $B\ne0$. Using $C\le I-B$ implies $\operatorname{tr}B>3\operatorname{tr}(B^2)$, incompatible with $\operatorname{tr}B\ge N/2$ by trace Cauchy–Schwarz. This proves strictness. The second assertion in (1) now follows from the orthogonal partial similarity $M$.

There is no uniform strict gap with growing ranks: [the stable full-rank grid](ix-dirac-grid.md) approaches equality on $p_1$ at fixed $N$. The proof depends on the precise diagram, its relation, and the two surface line cosets. It is not an obstruction for general stable bundles, for an extra moving vertex, or for diagrams with other incidences.
