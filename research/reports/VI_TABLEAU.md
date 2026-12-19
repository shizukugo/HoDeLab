# M103 · Mixed moments and finite prolongations

LiftAlternative, in the setup of [the square-root theorem](VI_SQUARE_ODE.md). The linear-algebraic alternatives and the local scheme conditions in the last two sections are separate statements.

**There is a weaker square-pencil criterion using mixed moments, and a finite prolongation test.** Both use the actual reduced branch, not merely the period tangent. They do not require (A).

## 1. Polarize before differentiating

Use M100 notation and choose any nonzero moving subbundle $G\subseteq I_e$ of rank $m$. Put
$$
E=(S/(W))_s^*,\quad H=S_{s-e}^*,\qquad
P=\operatorname{im}\big(E\longrightarrow G^*\otimes H,\;
C\mapsto[p\mapsto pC]\big).
$$
Thus (A) asks for a common kernel vector of $P$.

Define the ordinary symmetric tableau prolongations
$$
P^{(k)}=(\operatorname{Sym}^kG^*\otimes P)
       \cap(\operatorname{Sym}^{k+1}G^*\otimes H).
$$
The weaker sufficient condition is
$$
\boxed{P^{(2)}=0.}
$$

Indeed, consider the actual mixed moments
$$
T_j(p_0,\ldots,p_{2j})(R)=
 \mathcal L_{n+1+j}(p_0\cdots p_{2j}R),
 \qquad R\in S_{s-e}.
$$
Here $T_0=0$. Assuming $T_{j-1}=0$ on the moving branch, differentiate
$$
\mathcal L_{n+j}(p_1\cdots p_{2j}R')=0,
\qquad R'\in S_K,
$$
along any $v\in W$. Every numerator derivative still has $2j-1$ factors in $G$, hence vanishes. It follows that
$$
\mathcal L_{n+1+j}(p_1\cdots p_{2j}vR')=0.
$$
Consequently $T_j\in P^{(2j)}$. Vanishing of $P^{(2)}$ forces every higher prolongation to vanish.

This proves the entire pencil assertion of M100 **for every $g\in G$**, and actually the stronger persistence of the whole fixed $G$ throughout the affine system $F+\operatorname{im}(\operatorname{Sym}^2G)$. Expand the period Taylor series using the mixed identities just proved. In particular M100’s spectral and low-degree conclusions apply.

There is also a one-vector version: it suffices that a nonzero moving $g\in G$ belong to the common radical of $P^{(1)}$. Induct that $\mathcal L_{n+1+j}(g^{2j}pR)=0$ for every $p\in G$, differentiating the previous identity with an additional $g$ in the numerator. The resulting bilinear form
$$
(p,q)\mapsto\mathcal L_{n+1+j}(g^{2j-1}pq\,\cdot)
$$
belongs to $P^{(1)}$, so evaluation at $g$ finishes the induction. This requires neither (A) nor $P^{(2)}=0$.

## 2. Small excess, including an improved numerical range

Let $L$ be a lower bound on the degree-$e$ catalecticant rank of a nonzero Jacobian-annihilated functional of degree $s-e$. The repository’s EQ3 comparison gives, for $d-1$ prime,
$$
L=\binom{n+e}{e}-(n+1).
$$
Indeed the compressed surviving exponent has $n$ entries $d-2$ and one entry $e-2$. Thus for fourfolds $L=7,12$ in degrees six and eight respectively.

Put
$$
N=(G S_e+W)/W,\quad r=\dim N\le\dim(I_d/W),\quad b=\dim P.
$$
Each nonzero $pC$ has catalecticant factoring through $N$. Thus $r<L$ implies (A) for every $g$.

A stronger conclusion from the mixed argument is
$$
\boxed{r<2L,\qquad b\le2m-2\quad\Longrightarrow\quad
\text{M100 applies}.}
$$
This permits effective excess up to **13 for sextics and 23 for octics**, with the displayed tableau-dimension condition.

Proof: suppose (A) fails. Then every nonzero $A\in P$ is injective. Otherwise take $0\ne p\in\ker A$ and another $A'$ with $A'(p)\ne0$. Write $A(q)=qC$. The map $N\to S_K^*$ induced by $C$ kills the image of $p S_e$ and has rank at least $L$. The image of $p S_e$ itself has dimension at least $L$ by $A'$, contradicting $r<2L$.

If $0\ne T\in P^{(2)}$, then $T(p,q,-)\ne0$ for every nonzero $p,q$: starting from any nonzero contraction, successively substitute $p,q$, using symmetry and the injectivity just proved. Therefore the kernel of $\operatorname{Sym}^2G\to P$ avoids every product $pq$. Their projectivized locus has dimension $2m-2$, forcing $b\ge2m-1$, a contradiction.

The same argument shows that, when $r<2L$ and (A) fails, the first nonvanishing mixed obstruction $T_j$ would require
$$
b\ge 2j(m-1)+1.
$$
Thus for $m>1$ there is a finite actual-period test even when $b>2m-2$.

## 3. A multiplier-kernel test not requiring small total excess

Write
$$
V_g=\{u\in S_e:gu\in W\}.
$$
For a general $g\in G$, it suffices that
$$
\boxed{\dim\frac{W+G V_g+gS_e}{W+G V_g}<L.}
$$
Indeed, in the mixed induction, after the differentiation in §1, the functional $\mathcal L_{n+1+j}(g^{2j}\,\cdot)$ kills $W S_K$. It also kills $G V_g S_K$: exchange one of the $g$'s with the factor in $G$, and use $gu\in W$. Hence the degree-$e$ catalecticant of $T_j(g,\ldots,g)$ factors through the displayed quotient. The rank floor forces zero, and polarization gives $T_j=0$.

In particular the criterion can work with large multiplier defect $\dim S_e/V_g$: its directions are charged only after quotienting by the contributions from the other moving annihilators.

## 4. Finite test at arbitrary excess

If $P$ contains no nonzero rank-one map, then
$$
P^{(b)}=0.
$$
For a direct proof, let $R=(P^{(1)})^\perp\subset G\otimes P^*$. The module over $\operatorname{Sym}G$ with generators $P^*$ and linear relations $R$ has degree-$k$ dual $P^{(k)}$, by adjacent-index symmetry. At each nonzero $\xi\in G^*$ the evaluated relation matrix is onto $P^*$: otherwise $\xi\otimes A\in P^{(1)}$ for some nonzero $A$, forcing $A$ to have rank one. Choose $b+m-1$ general relations still having full row rank everywhere projectively, by dimension counting on $\mathbf P(G^*)\times\mathbf P(P)$. The maximal minors then have expected height $m$; Eagon–Northcott makes their $\binom{b+m-1}{b}$ degree-$b$ generators independent, hence they span all degree-$b$ forms. Cramer’s rule kills the module from that degree on.

It follows that only the mixed tests $T_j=0$ for $2j<b$ have to be imposed over the moving branch. In particular $b\le2$ and absence of rank-one maps suffice without any excess bound.

## 5. Persistence on thicker period schemes

Constant rank of $I_e$ on the **reduced** branch alone does not justify differentiation in excess directions. There is a precise stronger condition: if a nonzero $g$ lifts as a kernel section over the full period scheme, the vector fields $gU$ preserve its defining ideal, since differentiation of every pole-$n$ generator against $gU$ gives a middle period annihilated by $g$. Derivations in characteristic zero preserve the nilradical, so every $gU$ is actually tangent to the reduced branch.

One need not always use the full thickening. Suppose the normal initial equations along the smooth reduced branch through degree $q$ cut out only the origin in the excess space. A kernel lift modulo the $q$-th power of the reduced ideal suffices: differentiating the equations of normal order $\ell\le q$ shows that directional differentiation by the excess projection of $gU$ preserves the truncated initial ideal. Its zero set must then be translation invariant in that direction. Since it is just the origin, the direction is zero. In the quadratic case, first-order kernel persistence suffices if the quadratic obstructions have no common translation direction.

## 6. Moving $g$ and the ODE

For a literal pencil $F+t h$, if $h=g_tu_t$ with $\deg g_t=e$, a holomorphic family $[g_t]$ is constant: the fixed polynomial $h$ has only finitely many projective degree-$e$ divisors. In particular a genuinely moving square velocity produces a curve, not that pencil.

If a square pencil is already Hodge but only a moving annihilator is known, there is a useful additional test. Its fixed root $g$ satisfies $g^2\in I_{t,d}$ for every $t$, by differentiation of the Hodge equations. Thus if the degree-$e$ quotient $S/I_t$ has no nonzero square-zero element generically, then necessarily $g\in I_{t,e}$. This restores the original M100 ODE.

For general moving roots the fixed-quotient comparison in M100 does not carry over: the degree-$e$ part of $(\nabla F_t,g_t)$ is precisely $\mathbf Cg_t$, so this graded quotient cannot remain fixed in the ambient polynomial coordinates when $[g_t]$ moves. The legitimate moving-root alternative is the quadratic graph curve
$$
F_t=F+tgu+at^2u^2,\qquad g_t=g+2atu,
$$
whose completed-square residual is fixed. For a sufficiently general graph line, persistence on that line alone suffices for M94’s monodromy argument, using the fundamental-group surjection for a general line in the graph-system discriminant complement and nonzero Higgs variation along the line. This is distinct from extending the fixed-pencil ODE itself.

I do not obtain the unconditional implication from reduced constant rank $I_e>0$ alone. The new mixed-prolongation and effective-excess tests are sufficient conditions over the actual branch, with no auxiliary algebraic marking assumed.
