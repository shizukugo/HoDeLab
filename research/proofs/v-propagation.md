# V5.2–V5.4 · Small excess forces an entire fixed-section subsystem

This argument addresses actual Hodge germs beyond the range of the plane/quadric classification. No complete-intersection structure on the period ideal is assumed. See [V5.1](v-support.md) for the independent passage from a subsystem to algebraicity.

Let $S=\mathbf C[x_1,\dots,x_6]$, $X=V(F)$ a smooth sextic fourfold, $0\ne\alpha\in H^4(X,\mathbf Q)_{\rm prim}\cap H^{2,2}$. Transport the class in a small simply connected open of the space of smooth sextic equations. Take **any irreducible reduced analytic branch** $B$ through $F$ of its Hodge locus, of actual codimension $c$ in $S_6$. On the dense smooth open of $B$ where the ranks in question are constant and maximal, write $I$ for the apolar ideal of the primitive pole-three period $\lambda$, $A=S/I$, $h_i=\dim A_i$, as in [PS1](iv-period-square.md). Put
$$ q=c-h_6\ge0. $$
Indeed the tangent space $W$ of this smooth open is contained in $I_6$, the kernel of the period differential. Its codimension **inside** $I_6$ is $q$, even if the period scheme is generically nonreduced. The values of $h_i$ at the original $F$ need not be the general values. A lower bound on $h_6$ or an upper bound on any $h_i$ below always refers to the indicated general point unless otherwise specified.

**V5.2.** For $a=1$ or $2$, suppose $I_a\ne0$ generically. If respectively
$$ q+h_1<52\quad(a=1),\qquad q+h_2<31\quad(a=2), \tag{1} $$
then $\alpha$ is a rational linear combination of surfaces on a single degree-$a$ section. At every point of the rank-constant open **every** $0\ne g\in I_a$ gives such a section. At the original point one can take any projective limit along this open; no smoothness of that limit section or its equation is required.

### The propagation mechanism

Work at a general equation $f$ of $B$. Write $\Omega$ for the usual homogeneous volume form and
$$ L_j(P)=\int_{\alpha_f}\operatorname{Res}\frac{P\Omega}{f^{j+2}},\qquad P\in S_{6j+6},\quad j\ge0. $$
The integral denotes pairing with the dual homology class. Thus $L_0=0$, $L_1=\lambda$. With fixed numerators the directional derivative along the branch is $-(j+2)L_{j+1}(vP)$ for $v\in W$; this follows by differentiating on locally fixed tubes. Pole reduction gives
$$ (j+1)L_j(f_i U)= L_{j-1}(\partial_i U),\qquad \deg U=6j+1,\quad f_i=\partial_i f,\quad j\ge1. \tag{2} $$

We prove on this open, for every $j\ge1$ and $g\in I_a$,
$$ L_j(g^j S_{r_j})=0,\qquad r_j=6+j(6-a). \tag{3} $$
For $j=1$ this defines $I_a$. Suppose (3) holds for $j-1$, $j\ge2$. The functional $T(P)=L_j(g^jP)$ on $S_{r_j}$ kills $J(f)_{r_j}$: differentiate $g^j$ and use (2), whose right hand side has a factor $g^{j-1}$. Thus $T$ factors through the Jacobian ring, of socle 24. If $r_j>24$ this already proves the induction step. Otherwise a nonzero $T$ gives an Artinian Gorenstein apolar quotient of socle $r_j$ containing the six quintic partials in its defining ideal. By [EQ3](iv-prime-comparison.md) a matching monomial quotient in the cap-four box exists. The rank of
$$ S_{6-a}\to S_{r_{j-1}}^*,\qquad u\mapsto T(u\,\cdot) \tag{4} $$
is its Hilbert value at $6-a$. A surviving top monomial has all divisors standard. Packing its caps successively into fours minimizes each coefficient by the elementary two-coordinate compression in [SG2](iv-sextic-gap.md). For $j=2$ the lower bounds on rank are respectively
$$ [t^5](1+t+\cdots+t^4)^4=52,\qquad [t^4](1+t+\cdots+t^4)^3(1+t+t^2)=31. $$
For larger $r_j$ the corresponding packed coefficient cannot decrease.

For the upper bound in (4) use the subspace $U_g=\{u:g u\in W\}\subset S_{6-a}$. Since $g S_{6-a}\subset I_6$, its codimension is at most $q$. Extend $g$ holomorphically in the vector bundle $I_a$ on the smooth open. Differentiate (3) for $j-1$ at $v=gu$ to get, for every $P\in S_{r_{j-1}}$,
$$ (j+1)T(uP)=(j-1)L_{j-1}(g^{j-2}\dot g(v)P),\qquad u\in U_g. \tag{5} $$
For $j=2$ the right side ranges in an image of dimension $h_a$, since $L_1=\lambda$. Thus rank is at most $q+h_a$, a contradiction by (1). Moreover the proved vanishing for $j=2$ in (5) gives $\dot g(gu)\in I_a$ for all such $u$. For $j\ge3$ the right side is zero by polarization of (3) at $j-1$ on the **whole** $I_a$, since both $g$ and that derivative belong to $I_a$. This yields the still smaller upper bound $q$. The argument proves (3) simultaneously on the rank-constant open in each induction step. It is not a differentiation of an identity known at a single isolated equation.

All derivatives of the pole-two periods with fixed numerator in $S_6$ along $f+t g u$ now vanish: the order-$j$ coefficient is a scalar times $L_j(g^j u^j P)$ with $P\in S_6$. For pole one use its constant numerator: at order one use $L_0=0$, and at order $j\ge2$ use (3) for $j-1$, absorbing the remaining factor into the numerator. These residues span the primitive third filtration step. The convergent local Taylor series vanish, for every $u$ and hence on a neighborhood in $f+gS_{6-a}$. This is an actual subsystem of Hodge equations, not just inclusion of its tangent. [V5.1](v-support.md) therefore applies.

### Specialization with the support

Choose points of the rank-constant open tending to the original point and take projective limits of $g$. Such limits exist by compactness; they are nonzero equations and cannot contain the integral sextic. The classes vanish on the open complements of the corresponding divisors in the nearby fibers. Every singular four-cycle of the limiting open complement has compact support disjoint from the limiting zero set. In a differentiable trivialization of the smooth ambient family its transported cycle still avoids all sufficiently nearby divisors in the converging sequence. Pairing with the flat class gives zero on this cycle. Over $\mathbf Q$ this implies the restriction of the class vanishes on the limiting complement by the universal coefficient theorem. The support and divisor argument of V5.1 gives the assertion **on the original fourfold**, not just at a general equation. An arbitrary additional generator at the special point need not be such a limit.

**V5.3 · Pointwise high-codimension exit.** No hypothesis on actual branch dimension is needed if for some $1\le a<6$, $0\ne g\in I_a$ the tests (3) hold at the given point for $2\le j\le\lfloor18/(6-a)\rfloor$. The Jacobian socle and (2) then give all higher tests at that point. Taylor expansion and V5.1 construct the support. This finite system is homogeneous in the unknown coefficients of $g$, with exact period coefficients. It is not a claim that this bounded-degree method works everywhere. The quintic partials **always** belong to $I_5$ by (2); what fails in [IR6](iv-coniveau.md) by V5.1 is existence of any nonzero solution of **all** the tests, in any degree below six.

**V5.4 · Through codimension 48.** Suppose $c\le48$. If $I_1\ne0$, $h_6\ge19$ by the same packed top-divisor count for $\lambda$ of socle 12; $q+h_1\le48-19+5<52$. Otherwise $h_1=6$. By SG2 we have $h_6\ge33$. For explicit bounds on $h_2=h_{10}$, use EQ3 and then Clements–Lindström in the cap-four quotient, putting standard monomials lexicographically first (smallest). Starting from $h_6$ the maximal successive counts are as follows; each next degree counts the bounded monomials all of whose immediate divisors were in the preceding initial segment.

| Upper bound on $h_6$ | $h_7$ | $h_8$ | $h_9$ | $h_{10}$ | $h_{11}$ |
|---:|---:|---:|---:|---:|---:|
| 34 |32|26|17|9|4|
| 36 |35|30|21|12|6|
| 41 |40|35|26|16|9|
| 45 |44|38|28|17|9|
| 48 |48|42|31|19|10|

The first row excludes $h_6\le34$. For the remaining bands $35$–$36$, $37$–$41$, $42$–$45$, $46$–$48$, one has $h_2\le12,16,17,19$ respectively. Thus $I_2\ne0$ and $q+h_2$ is bounded above respectively by $25,27,23,21$, all strictly below 31. Apply V5.2. The conclusion is algebraicity via a hyperplane or quadric section, not that the constructed surfaces themselves have degree at most two or are complete intersections. No rank-one assumption is used.