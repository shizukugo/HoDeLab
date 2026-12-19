# V5.6–8 · Producing an equation even when the quadratic period test is not automatic

Use [V5.2 notation](v-propagation.md). At a general smooth point of the **reduced** Hodge branch let $q=c-h_6$ and $W\subset I_6$ be its actual tangent. The letters $L_j$ denote the pole functionals there. Let $G=I_3$, $n=\dim G$, and consider the homogeneous quadratic map
$$ \Phi:G\to S_{12}^*,\qquad g\longmapsto L_2(g^2\,\cdot). $$
All arguments are over $\mathbf C$, including existence of a cubic $g$; the Hodge class is rational. There is no need to descend the supporting equation. Write $T(g,k)=L_2(gk\,\cdot)$ for the associated symmetric bilinear map. Let $d(q)$ be the maximal degree-six count obtained by three successive cap-four lex growth steps starting with $q$ standard monomials in degree three (use 56 if $q>56$). Define
$$ e_6=\dim(S_{12}/I_6 S_6),\qquad m=e_6+d(q)\lfloor q/3\rfloor. $$
All inequalities below need only hold on a dense open where the finite ranks used are constant.

**V5.6 · Dimension of the quadratic image.** $\dim\overline{\Phi(G)}\le m$. When $q\le1$ and $h_6\le63$ one can instead take $m=\lfloor h_6/19\rfloor$.

First, $T(g,k)$ kills $J_{12}$ by pole reduction as in V5.2, since each term retains a factor $g$ or $k$. Differentiating $L_1(kP)=0$ along $gu\in W$ shows that for $u\in U_g=\{u\in S_3: gu\in W\}$,
$$ T(g,k)(u I_9)=0. \tag{1} $$
Indeed the remaining term pairs the derivative of $k$ with $I_9$ by $L_1$. The same holds with $k$ and $g$ interchanged. Fix $g$. For $R\in I_6$, the degree-six functional $B_R(k)=T(g,k)(R\,\cdot)$ kills both $J_6$ and $U_g S_3$. Thus the **linear map** $B_R:G\to S_6^*$ has rank at most $d(q)$ by EQ3 and Clements–Lindström for the single common ideal $(J,U_g)$, as $\operatorname{codim}U_g\le q$. The apolar degree-three rank of any nonzero $B_R(k)$ is at least $[t^3](1+\cdots+t^4)(1+t+t^2)=3$ by the packed divisor count at socle six.

To bound the simultaneous cost of all $R$, begin with $K=G$ and let $M_K\subset(K\otimes S_3)^*$ be the dual image of multiplication $K\otimes S_3\to I_6/W$. Its dimension is at most $q$. If some $B_R|_K\ne0$, replace $K$ by its kernel there, costing at most $d(q)$ dimensions. At least three dimensions disappear from $M_K$ in this move: for $v\in S_3$ the forms
$$ (k,u)\longmapsto T(g,k)(Ruv) $$
lie in $M_K$ by (1) with $k$ as the varying equation. More explicitly their value is $L_2((k u)gRv)$, a functional of the product $k u$ which vanishes on **all of $W$** by differentiating $L_1(gRv)=0$ along $W$ with $Rv\in I_9$. They vanish for the new kernel. At a single $k$ with $B_R(k)\ne0$ their restrictions as $v$ varies have rank at least three. This proves the decrease. In at most $\lfloor q/3\rfloor$ moves, $K$ satisfies $T(g,K)(I_6 S_6)=0$. Hence $k\mapsto T(g,k)$ has rank at most $m$. The differential of $\Phi$ at $g$ is twice that map; characteristic zero gives the bound on image dimension by generic rank.

For the improved bound when $q\le1$, take $R\in I_7$ instead. The degree-five functional $T(g,k)(R\,\cdot)$ kills $J_5$ and has third rank at most one by (1), whereas a nonzero such functional has rank at least two by packing $(4,1)$. Thus all $T(g,k)$ kill $I_7S_5$. Apply [V5.5](v-prolongation.md) **with interval $5\le i\le7$** and $E=(S_{12}/I_7S_5)^*$: the argument uses the degrees $5,6,7$ for the swapping identity, and the same definition on this shortened interval gives closure under composition. This proves the refinement.

**V5.7 · Propagation on a moving cone of roots.** Suppose
$$ n>m,\qquad q+m<20. \tag{2} $$
Then the rational primitive class is represented on some cubic section of the given sextic. Neither $\Phi\equiv0$ nor smoothness of the scheme cut out by its coordinates is assumed.

By the dimension of fibers, $\Phi^{-1}(0)$ has dimension at least $n-m$ (apply to the map onto the image closure, at the origin). In particular there are nonzero roots. We explain carefully how to vary one and which tangent is being bounded. On a small rank-constant open of the base branch, take the projectivized zero locus in the projective bundle of $G$, with the **reduced** structure. It is proper over that open. On a dense open there is a dominating component of relative dimension $\ge n-m-1$ with a dense smooth submersion locus. This follows from the proper mapping theorem, local finiteness after shrinking and generic rank on the reduced components: omit the images of nondominant components and the exceptional fiber-dimension loci; the maximum generic relative dimension satisfies the fiber bound. If $m$ is an upper bound valid throughout the open, the argument uses that bound. Pass to the nonzero affine cone on this smooth submersion locus. At each point $(f,g)$ there is a local holomorphic lift of $g$ along the branch. The tangent to the **actual fiber** along this locus is a subspace $K_g\subset I_3$ of codimension at most $m$ in $I_3$.

For $a=3$ the identities (3) of V5.2 hold at $j=1,2$ on this whole locus. Along a lift and $v=gu\in W$, (5) there at $j=2$ gives $\dot g(v)\in I_3$. Inductively, for $j\ge3$ use (5) again. The linear map
$$ k\longmapsto L_{j-1}(g^{j-2}k\,\cdot)\quad\text{on }I_3 $$
kills $K_g$ by differentiation of the preceding identity **vertically** on the same smooth locus. Hence its rank is at most $m$. There is no assertion that $\dot g(v)$ belongs to $K_g$ or that a linearized quadric equation gives the actual tangent. Allowing the missing $q$ directions, the third catalecticant rank of $L_j(g^j\,\cdot)$ is at most $q+m$. By (2) in V5.2 it kills the Jacobian. Its socle if nonzero is $6+3j\ge15$, so the third rank is at least $[t^3](1+\cdots+t^4)^3(1+\cdots+t^3)=20$ unless it is zero already for degree reasons. This contradicts (2). Induction on the same smooth locus proves full propagation. V5.3 and specialization of supports prove the assertion on the original fiber.

**V5.8 · Combined range.** The preceding arguments prove algebraicity through **actual codimension 54** on the smooth sextic fourfold parameter space. The following are sufficient checks, not an assertion that each pattern in the table occurs.

* For $I_1\ne0$ use V5.2 since $54-19+5<52$. Otherwise $h_1=6$, hence $h=h_6\ge35$ by V5.4. If $35\le h\le48$ the same table gives $h_2<21$ and $q+h_2\le33$. We can still apply the quadratic propagation: if $T=L_2(g^2\,\cdot)$ is nonzero of socle 14, degree-four rank at most 33, then cap growth from 33 in degree four to degree thirteen gives $33,46,56,60,56,46,33,20,10,4$. Thus $T$ has a nonzero linear annihilator $l$. For allowed $u\in U_g\subset S_4$, $T(u\,\cdot)$ lies in $\lambda S_2$ by (5) of V5.2 and is killed by $l$. In $A_2$ the rank of multiplication by $l$ is the second rank of $l\lambda$, nonzero because $I_1=0$, of socle eleven and killing $J$. Packing $(4,4,3)$ gives at least six. Thus the allowed image has dimension at most $h_2-6$. This gives $\operatorname{rank}T\le q+h_2-6<31$, impossible. Once $L_2(g^2\,\cdot)=0$ for every quadric in $I_2$, the higher induction uses only $q\le19<31$.
* For $49\le h\le54$ apply V5.6–7. By EQ3, $e_6$ is bounded by continuing cap growth from $h$ in degree six to degree twelve for the ideal $(I_6,J)$, which has the same pieces from degree six as $(I_6)$. Also $n=56-h_9$ by apolar symmetry. The relevant upper bounds for $d(0),\ldots,d(5)$ are $0,0,0,1,3,3$.

| $h$ | $q\le$ | $h_9\le$ | $n\ge$ | $e_6\le$ | $m\le$ | $q+m\le$ |
|---:|---:|---:|---:|---:|---:|---:|
|49|5|34|22|5|8|13|
|50|4|35|21|5|8|12|
|51|3|39|17|7|8|11|
|52–54|2|43|13|10|10|12|

In fact this argument works in many higher bands under the stated smaller-excess or larger-kernel conditions, e.g. $h\le60$, $q\le1$ since $h_9\le51$ and the improved $m\le3$ then suffices. It obtains algebraic representatives with support on a section of twist at most three, not a uniform bound on the degrees of the surfaces representing the class. No claim of priority is made.