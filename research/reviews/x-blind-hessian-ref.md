# The blind sextic period germ: second jets and a third-order exclusion

## 1. Setting and verdict

I use the smooth affine fibres and the sheet classes of [Moving split quadrics, §§2, 5–7](../proofs/x-quadric-pencil.md). This concerns the germ in **full sextic equation space**, not just the cyclic subfamily. The second-order test works, including its constants and its independence of spatial-ideal directions. The order-four block degenerates precisely at the three sine lines. An important count: setting both the order-two and the order-three parts to zero already costs $8+2\cdot7=22$, **not** $15$. In §6 I exclude the generic point of the resulting nonsine quadratic stratum by the *third* jet. This last conclusion alone does not control other strata or their closures.

Normalize the equation to $F=f+LM+WJ$, $f=z^6-u^6$, by a constant rescaling of the covering coordinate and equation, absorbed also into the spatial cofactors. Write $l_i=z-b_i u$, $b_i^6=1$, $D_i=6b_i^5$, $h_i=f/l_i$. Put $I=(W,L,M,J)$ in the spatial ring, $A=\mathbf C[x_0,x_1,x_2,u,v]/I$, $U=A/u^5$, $V=A/u$. In polynomial inputs $I$ also means its extension by $z$. By the regular sequence check in the cited proof, $A$ is free over $\mathbf C[u]$ on any graded lifts of a basis of $V$: generation follows by graded reduction, independence by regularity of $u$. Write $\tau$ for a nonzero trace on $U_{12}$ and $\tau_V(S)=\tau(u^4 S)$ on $V_8$. Both give perfect pairings. On the conic, $V_j=S_{2j}/(a^4,n)_{2j}$, with $S_m$ the binary forms of degree $m$, $a$ squarefree quadratic and $n$ of degree ten prime to $a$. Here these binary forms are on the conic, **not** the variables $z,u$ used for the order filtration below.

## 2. The trace and the residue constants

Denote the unscaled pole-$m$ integral of a numerator of degree $6m-6$ by $\Lambda_{m,i}$ for sheet $i$, and by $\Lambda_m$ for their linear combination with weights $w_i$. The double-pole periods vanish on deformations carrying the sheet. Differentiating gives the annihilators $W,L,l_i,J,M,h_i$ of $\Lambda_{3,i}$: vary the opposite factor of each pair in $F=WJ+LM+l_i h_i$. Products of the varying polynomial with degree-six tests span the needed degrees. This argument is valid also for a cone sheet: these intersections persist as flat relative complete intersections after shrinking, and restriction of the relative cycle class gives the flat marking. In particular $h_i\equiv D_i u^5\bmod l_i$, so each trace factors through $U_{12}$ after $z=b_i u$. The sum of the sheet classes is ambient. Testing on $z^k u^{4-k}S$ for $0\le k\le4$, $\tau_V(S)\ne0$, gives the Vandermonde kernel spanned by $(1/D_i)_i$. The common scalar $C$ is nonzero by primitive independence and the triple-pole test of [§§4, 6](../proofs/x-quadric-pencil.md). Thus
\[
 \Lambda_{3,i}(z^k B)=C b_i^k\tau(u^kB)/D_i.
\]
Take weights in the augmentation subspace. With $c_k=\sum_i w_i b_i^k/D_i$ extended periodically, exact order six gives $c_1=c_2=c_3=c_5=0$, $c_0c_4\ne0$ by rationality. In particular $c_5=0$ uses the augmentation representative, not just testing triple poles. Set $\xi=c_4/c_0$. Fourier inversion gives $w_i=c_0 b_i^{-1}+c_4 b_i$. The condition $\xi^3=-1$ means $\xi=-b_j^{-2}$, hence a pair of opposite zero weights and two equal-weight pairs of nonzero values (partition $2,2,2$). Indeed equality of weights at distinct roots requires $b_i b_j=1/\xi$; the involution $b\mapsto1/(\xi b)$ on the six roots has no fixed points exactly in this sine case, when defined on the roots.

For $m=4,5$ one has $\Lambda_{m,i}(l_i^{m-2}B)=0$: differentiate the double-pole equations $m-2$ times in independent directions $l_i g$ with $g$ of degree five, keeping the sheet fixed. All complementary degrees are spanned. It is the square of the **linear** factor, not merely $h_i^2$, that gives the useful order-four interpolation. For fixed spatial $B$ of complementary degree, $b_i^{-k}\Lambda_{m,i}(z^k u^{D-k}B)$ is therefore a polynomial in $k$ of degree at most $m-3$ on $0\le k\le D$, by the binomial expansion modulo $l_i^{m-2}$. For $k\ge5$, reduction by $F_z=6z^5$ gives
\[
 \Lambda_{m,i}(z^k u^{D-k}B)=\frac{k-5}{6(m-1)}\Lambda_{m-1,i}(z^{k-6}u^{D-k}B),
\]
with zero understood at $k=5$. This is the positive sign, by differentiating the numerator cofactor divided by $F^{m-1}$ in the exact-form reduction. For $m=4$ interpolate at $5,6$; for $m=5$ interpolate at $5,6,7$ using the fourth-pole identity. Since $b_i^6=1$, the resulting formulas are
\[
\begin{aligned}
 \Lambda_4(z^k u^{D-k} B)&=\frac C{18}(k-5)c_k\tau(u^{D-6}B) &&(D\ge6),\\
 \Lambda_5(z^k u^{D-k} B)&=\frac C{432}(k-5)(k-11)c_k\tau(u^{D-12}B) &&(D\ge12).
\end{aligned}
\]
In particular the first vanishes for $D>10$ and the second for $D>16$. The first is exactly $C/3$ times $\tau(u^{D-6}B)$ times the weighted sum of residues of $z^k dz/(z^6-1)^2$ at the six roots: the individual residue is $(k-5)b_i^k/(6D_i)$. Neither identity extrapolates to lower $D$ by introducing negative powers of $u$.

## 3. Linear and quadratic equations

Let $E$ be the sextic polynomial space. For a fixed test $R\in E$, the period on $F+p$ has terms
\[
 -2\Lambda_3(pR)+3\Lambda_4(p^2R)-4\Lambda_5(p^3R)+\cdots.
\]
Use flat tubes, or Gauss–Manin differentiation. These are necessary equations on the actual Hodge germ. Write $K$ for the radical of the symmetric first test. For $p=\sum z^k p_k$, pairing against $z^h B$ and using perfection on $U$ gives $\sum_{k+h\le4}c_{k+h}u^{k+h}p_k=0$ in $U$ for $0\le h\le4$. On each free spatial lift of degree $6-j$ these say $\sum_{k=0}^j c_{h+k}p_{j,k}=0$ when $h+j\le4$, with $p_{j,k}$ the scalar on $z^ku^{j-k}$. Thus modulo $I_6$ there are no orders zero or one, and the exact list for $K$ is
\[
\begin{array}{c|l|r}
 j&\text{part }p_j&\dim\\\hline
 2&zu X,\quad X\in V_4&8\\
 3&zu^2 Y_1+z^2u Y_2,\quad Y_i\in V_3&14\\
 4&zu^3 Z_1+z^2u^2 Z_2+z^3u Z_3+G Z_G,\quad G=z^4-\xi u^4,\quad Z_i\in V_2&20\\
 5&\mathbf C[z,u]_5\otimes V_1&18\\
 6&\mathbf C[z,u]_6\otimes V_0&7.
\end{array}
\]
The quotient has dimension $67$ and the derivative rank is $54$. For $R\in K$ the linear term vanishes identically in $p$, so the reduced analytic tangent cone lies inside $p\in K$, $\Lambda_4(p^2R)=0$ for every $R\in K$. This does not presume that every tangent vector integrates. Equivalently solve the $54$ independent linear rows by the implicit function theorem and take the first nonzero homogeneous terms of the remaining equations.

## 4. Spatial-ideal entries really are free in the quadratic test

For $e\in I_6$ and $p,q\in K$, $\Lambda_4(epq)=0$. It suffices to vary one factor of $WJ+LM$ linearly, so $F_s=F+se$ carries all six sheets; allow **arbitrary $z$-dependence** in this variation. For each $s$, $\Lambda_{3,i,s}$ kills the deformed four generators, $l_i$ and $u^5$, by the same first-variation argument. If $p\in I_6$, deform its presentation in the four generators with coefficients fixed, obtaining $p_s$. Differentiating $\Lambda_{3,s}(p_s q)=0$ gives $-3\Lambda_4(epq)+\Lambda_3(p'_0 q)=0$ and the latter term vanishes. This handles two ideal entries, which must not be discarded without proof.

For the remaining entries take the fixed lifts in §3. Products of total order at least five are killed sheetwise for all $s$. Order four is only $z^2u^2 B$. For fixed $B$ set $d_i(s)=\Lambda_{3,i,s}(u^4 B)$. The sum of the six cycles stays ambient (the relative complete intersection of the deformed $W,L$ with $F_s$ splits with these multiplicities). Hence testing $z^ku^{4-k}B$, $0\le k\le4$, gives $\sum_i b_i^k d_i(s)=0$. Thus $d_i(s)$ is a common scalar times $1/D_i$, even when there is no common description of deformed spatial traces. The weighted test at $k=2$ vanishes by $c_2=0$. Differentiation proves the assertion. In particular replacing any lift in §3 by another representative modulo $I_6$ does not change the restricted trilinear form.

## 5. Binary-order audit

Discard the common factor $C/3$; put $s=-c_4/6$, $t=c_0/6$. For three entries from §3 the only nonzero coefficient rule at total order $6\le D\le10$ is
\[
 \omega(H)=s[z^4]H(z,1)+t[z^6]H(z,1),
\]
multiplied by $\tau(u^{D-6}B)$ on the spatial product. Indeed $k=0$ would require three entries of order at least four, and $k=10$ would require $D=10$ with no $u$ factor, impossible. At $D=10$ the trace is precisely $\tau_V$. At smaller orders it need not be the trace of the product in $V$.

Here is the complete triangular bookkeeping. The table lists pairs of orders in $p^2$; unequal orders have multiplicity two. The last column has $D=10$ and the preceding column is retained with its indicated $U$-trace, not silently set to zero.

| test order | lower pairs | top pairs |
|---|---|---|
| 6 | none | 22 |
| 5 | 22 | 23 |
| 4 | 22, 23 | 24, 33 |
| 3 | 22, 23, 24, 33 | 25, 34 |
| 2 | 22, 23, 24, 33, 25, 34 | 26, 35, 44 |

* At order six, test exponents $2,4$ give $s,t$ on $X^2$. At order five, exponents $2,4$ see $XY_1$ with $s,t$, and $1,3$ see $XY_2$ with $s,t$. The same coefficients apply to the order-three tests paired with order five and $X$, and to order-two tests paired with orders three and five. In particular both rows can be selected independently.
* In order four put $Z=(Z_1,Z_3;Z_2,Z_G)$. The symmetric matrix for $zu$ and two order-four entries is
\[
 Q=\begin{pmatrix}0&M\\M^t&0\end{pmatrix},\qquad
 M=\begin{pmatrix}s&t\\t&-\xi s\end{pmatrix},\qquad \det M=-t^2(1+\xi^3).
\]
The top part of the order-four tests in $V_6^4$ is
\[
 2XQZ+(2sY_1Y_2,2tY_1Y_2; sY_1^2+tY_2^2,tY_1^2-\xi sY_2^2).
\]
After projecting away $XV_2$, the quadratic terms on the $Y$-space include the squares of both $Y_1\pm\sqrt{t/s}\,Y_2$, even when $M$ is singular. These are leading equations if the lower pairs survive; they are not unconditionally exact equalities in $V_6$.
* For order-three tests the $34$ part, before the factor two, is
\[
 (A Y_1+B Y_2, B Y_1+C'Y_2),\qquad
 A=sZ_2+tZ_G,\quad B=sZ_1+tZ_3,\quad C'=tZ_2-\xi sZ_G.
\]
Varying $Z_2$ alone gives $(sY_1,tY_2)$ times the variation. In the nonsine case $A,B,C'$ vary independently; if e.g. $Y_1\ne0$, varying $A,B$ already gives rank at least twice the rank of multiplication by $Y_1$ on $V_2$, by projecting to the second output and then using its kernel. Interchange the roles for $Y_2$.
* At order two the $44$ equation is $Q(Z,Z)$ in $V_4$, with the $26$ and $35$ coefficients just given. Thus for $X=Y=0$ it is exactly $Q(Z,Z)\in(a^4)$ on the conic. This stratum costs $22$ before the quartic equation, hence $27$ in the sine case and $30$ otherwise. In the sine case a linear change gives a product of two quartics, with two codimension-five zero-factor components; nonzero factors of a multiple of $a^4$ have only two scale parameters. In the nonsine case write the equation as $AB+CD=0\bmod a^4$ in four independent quartics. Coprime $(A,C)$ give rank eight by the binary syzygy, and yield an irreducible vector bundle there. Gcd degree $l>0$ costs at least $l$, with rank $9-l$ unless the gcd divides $a^4$; in that event its projective choice is finite, costing $2l$, with rank $8-l$. The pair $(0,0)$ costs ten. Thus there is precisely one component of codimension eight in this quartic system, and all its points lie on that component by the height bound for eight equations.

## 6. Third-order exclusion on the nonsine zero stratum

Assume $\xi^3\ne-1$. The **reduced analytic tangent cone cannot contain the whole component** $X=Y=0$, $Q(Z,Z)=0$ of §5. Its intersection with that stratum consequently has codimension at least $31$ inside $K$, or $85$ in $E$. This is a stratum-specific result, not a global bound of $85$.

First, the quadratic equations defining the obstruction in $K$ are smooth of codimension $30$ at general points of this stratum, even as equations before reduction. It suffices to exhibit points
\[
 p=z^2u^2 B+G D,\qquad B,D\in V_2
\]
with no other entries. The order-four rows on $\delta X$ are injective: $M$ is invertible and the coprime quartics $B,D$ times all quartics span the octics, hence $V_4$. With $\delta X=0$, the order-three rows on $\delta Y$ are diagonal multiplication by $sB+tD$ and $tB-\xi sD$ from $V_3$ to $V_5$. Both maps are isomorphisms for general $B,D$. In fact after trivializing off infinity, $T=(a^4=0)$ has coordinate ring of dimension eight, $V_3$ is the polynomials of degree at most six therein and $V_5$ the quotient by the line of $n$. For a unit quartic $b$ the test is $n/b\notin V_3$. The inverses of $1-\lambda x$ for varying $\lambda$ span the entire ring by their Taylor coefficients, and $n$ is a unit, proving genericity. Finally the order-two rows on $\delta Z$ have rank eight by the same coprime calculation. Lower-order pairs do not disturb these successive ranks. The smooth locus of the stratum itself has this codimension, so the selected independent rows cut it out locally. The free ideal directions are harmless here by §4.

Choose a linear complement to $K$ in $E$ and solve the independent first derivatives by the implicit function theorem. The quadratic normal correction $q(p)$ can on this stratum be characterized by
\[
 \Lambda_3(q(p)R)=\tfrac32\Lambda_4(p^2R)\quad(R\in E).
\]
Indeed the right side kills $K$, and the first-derivative pairing identifies the complement with $K^\perp\subset E^*$. Away from the stratum use the normal correction from the selected rows. For a tangent test $R$ the resulting cubic is
\[
 H_R(p)=-4\Lambda_5(p^3R)+6\Lambda_4(pq(p)R).
\]
A necessary condition at a smooth quadratic point as above is that $H(p)$ lie in the image of the differential of the quadratic rows. To see this without assuming a twice differentiable lift of each direction, substitute $p'=\rho v$ in the reduced equations, divide by $\rho^2$, and use the independent quadratic rows to solve for the $30$ transverse coordinates of $v$ near the point. Every remaining row at $\rho=0$ then vanishes identically since the selected zero locus is locally the stratum. Divide the remaining rows again by $\rho$ and specialize; their constant equations are exactly the stated cokernel condition. This tests the actual reduced tangent cone, including ramified arcs. Failure is open where the rank is constant.

For the displayed two-quartic family take $R=z^2u^2 E_2$, $E_2\in V_2$. This row has zero quadratic differential on all of $K$: only $\delta X$ could contribute, and the $Z_2,Z_G$ block of $Q$ is zero. The cubic is thus independent of adding a tangent vector to $q$. It suffices to show it is nonzero as a polynomial on this family, even by evaluating first at $D=0$, **not** asserting smoothness there. For $p=z^2u^2 B$, tests of order $\ge3$ have zero right side in the normal equation. Testing against arbitrary spatial sextic multiples of the appropriate powers of $z$ (equivalently the free lifts by order) shows that $q$ has no orders zero or one and that its order-two part may be taken to be
\[
 q_2=\frac1{12}(-\xi u^2+\xi^{-1} z^2) B^2\qquad\text{modulo the tangent order-two part}.
\]
Explicitly, order-four tests force the order-zero coefficient via $c_0$, then order-three tests force both order-one coefficients via $c_0,c_4$. Order-two tests of exponents $0,2$ give $c_0 q_{2,0}=-c_4 B^2/12$, $c_4 q_{2,2}=c_0 B^2/12$ by §2 and the perfect $V_4$ pairing. Higher corrections do not contribute to $H_R$. The fifth-pole term is zero since $k=8$; the fourth-pole term gives
\[
 H_R(p)=\frac{C c_0}{36}(\xi^2+\xi^{-1})\tau_V(B^3 E_2).
\]
The coefficient is nonzero in the nonsine case. Some $B,E_2$ give a nonzero trace by polarization, since products of four quartics span the binary forms of degree sixteen. Consequently the cubic fails the cokernel test at general points of the two-quartic family, including smooth quadratic points as required. Openness and the irreducibility in §5 exclude a dense open of the whole stratum. No analogous conclusion follows from that coefficient in the sine case.
 
## 7. A stronger rank-one estimate using the two jets

For $X\ne0$ of rank one on $V_2\to V_6$, the quadratic test alone costs **at least $27$ in $K$ in the sine case and $30$ otherwise**. The following argument retains the entire spatial-ideal summand as free.

**Reduction to the last column of §5.** Fix $X$ first, and give each remaining order $j$ weight $j-2>0$. In every row retain the part of weight corresponding to total order ten (zero if it vanishes). This bounds the original affine fibre dimension from above by the dimension for these retained equations: the associated graded ideal contains these forms, and the positive weighted degree filtration preserves dimension, e.g. by growth of the filtered Hilbert function. This use of weights leaves the rank-one condition fixed. Further uses of highest ordinary degree below are the same argument on a specified affine fibre. In particular we do not assume a degeneration preserves an arbitrary open rank condition.

Use $P,Q_0'$ for the two roots of $a$; in this section only write $P_*,Q_*$ for their defining linear forms, with orders denoted $\nu_P,\nu_Q$. Identify $V_4$ with the functions on the two length-four jets, using a trivialization away from infinity. The form on quartics $(b,c)\mapsto\tau_V(Xbc)$ is a rank-one Hankel matrix. Hence the induced octic functional is a multiple of evaluation: writing the matrix as $v_i v_j$ up to scale, if $v_0\ne0$ the relations $v_0v_{i+1}=v_1v_i$ give a geometric progression, and otherwise $v_1=v_2=v_3=0$ by consecutive minors. Since the functional kills $a^4$ the evaluation point is a root, say $P$. Perfection on $V_4$ identifies $X$ itself with a nonzero **last jet** at $P$, zero on the other jet: multiplication by a function vanishing at $P$ kills $X$ by associativity of the perfect pairing on the jet ring. Here the trace of a jet is obtained by first projecting a degree-sixteen representative to $V_8$; it is well-defined modulo $a^4$. Thus rank one costs seven dimensions, $X^2=0$, and multiplying $X$ by any degree under consideration has rank one when nonzero. In particular the maps on $V_i$, $0\le i\le3$, have rank one with kernel evaluation at $P$ (pair with $V_{4-i}$).

The fixed costs, before additional constraints, are
\[
 7+2+m+2+1=12+m,\qquad m=\operatorname{rk} Q\in\{2,4\}.
\]
Indeed the order-five tests leave $Y_1,Y_2$ vanishing at $P$, six parameters each. The order-four tests determine $m$ scalar evaluations of the active $Z$ coordinates if soluble. Write $W_k$ for the coefficients of order five and
\[
 U_1=sW_2+tW_4,\qquad U_2=sW_1+tW_3.
\]
These vary independently in $V_1=S_2$. The order-three tests determine their two evaluations at $P$ if soluble, and the order-two tests determine one scalar from order six. Their other effects are counted below. After order three, the freely varying pairs $\delta U_i\in P_* S_1$ contribute $2\sum Y_i\delta U_i$ to the order-two row modulo the line of $X$.

**Active coordinates.** In the sine case put $\lambda=t/s$ and choose a square root. With $A,B,C'$ from §5 we have $C'=\lambda A$. Set
\[
 y_\pm=Y_1\pm\sqrt{\lambda}\,Y_2,\qquad
 H_\pm=A\pm B/\sqrt{\lambda}.
\]
The order-three products become $H_\pm y_\pm$ upon taking the first row plus or minus $1/\sqrt{\lambda}$ times the second. The order-two form $Q(Z,Z)=2AB/s$ is a nonzero multiple of $H_+^2-H_-^2$. The two other $Z$ coordinates do not occur. In the nonsine case use $y_1=Y_1,y_2=Y_2$ and all four $Z$ coordinates. In either case the order-four tests imply for each chosen $y$ that $y^2\in XV_2$. For nonsine this uses invertibility of $M$. Free variations of the active quartics are individually in $P_* S_3$.

**Possible sextics and the order-three cost.** Since $y(P)=0$ and $X$ is the last jet at $P$, $y^2$ equals $n c$ modulo the length-three jet at $P$ and length-four jet at $Q_0'$, for a binary quadratic $c$. At $P$ it follows that $c$ is zero or a nonzero multiple of $P_*^2$. In the latter case $y$ is a unit at $Q_0'$, and the space of choices has dimension at most three: one scalar for $c$, finitely many square roots at the unit jet, and at $P$ a fixed first derivative up to sign with two free higher coefficients on the length-four jet. Restriction of sextics to the two length-four jets is injective. In the former case $y$ vanishes at least twice at both roots. Set $q(y)=\min(4,\nu_Q(y))$, also $q(0)=4$. This nonunit case has $q=2,3,4$ and dimension at most $5-q$, by divisibility by $P_*^2 Q_*^q$.

The additional order-three cost is measured after quotient by $XV_1$. In $V_5$ one first quotients the jets by the line of $n$, but products of $y$ with a varying quartic through $P$ vanish at $P$, and $n(P)\ne0$; thus this line gives no ambiguity when testing membership in $XV_1$. In particular the rank detected by jets at $Q_0'$ is a valid lower bound. A quartic through $P$ can prescribe all four of those jets. For sine the two products are independent, so each $y$ costs at least $4-q(y)$ in those equations, in addition to its own dimension loss. For nonsine put $q=\min_i q(y_i)$. The two outputs at $Q_0'$ have combined rank at least $2(4-q)$ by independently varying $A,B$ or $B,C'$ as in §5, now on the length-four jet. This also follows by factoring out a common local parameter to order $q$; one of the two remaining entries is a unit.

If some $y$ is a unit at $Q_0'$, the sine count so far is at least $14+(3+4)+5=26$ (each nonunit costs $(1+q)+(4-q)=5$). Varying the $U_i$ still costs two in order two since a unit times $P_* S_1$ has rank two at that jet. The nonsine count is already at least $16+6+8=30$. Henceforth both sextics are nonunits. The count so far is at least $14+10=24$ or $16+10=26$, respectively, since in the nonsine case $(1+q_1)+(1+q_2)+2(4-\min q_i)\ge10$.

**Final jets when both are nonunits.** Now $Y_iY_j=0$ in $V_6$, so the active quartics themselves vanish at $P$. At $P$ all the order-three products vanish to order at least three and can be absorbed by the determined evaluations of $U_i$. The only restrictions on the active quartics are therefore the two order-three equations at $Q_0'$ just described. Modulo $X$, order two is a test on the length-three jet at $P$ and the length-four jet at $Q_0'$. The free $U_i$ have zero image on the former and span precisely the subspace of orders $\ge q$ on the latter, for $q=\min q(y)$ in either choice of coordinates: one minimum-order entry times $P_*S_1$ suffices as $4-q\le2$. Count these $4-q$ conditions, then project away their image. The determined parts of $U_i$ are linear in the active quartics; hence the remaining leading equations are simply
\[
 Q(Z,Z)=0\pmod{P_*^3 Q_*^q}.
\]
At $P$ the coefficient of order two is a nonzero quadratic equation in the first derivatives. We count it independently whenever the prescribed $Q_0'$-jets use at most three slots, because quartics can freely interpolate a length-two jet at $P$ and a length-three jet at $Q_0'$. In using a linear subspace to bound the codimension of **homogeneous** equations from below, we use that every component of the cone meets it at the origin, so intersection cannot decrease codimension relative to the subspace.

* For $q=2$, the two free-$U$ conditions and the one at $P$ suffice for sine. For nonsine there is also a nonzero quadratic at the constant jet at $Q_0'$. In fact, after dividing the pair $Y$ by its common local power, write its nonzero constant vector as $v$. The order-three restriction on the constant quartic data is
\[
 \begin{pmatrix} A&B\\ B&C'\end{pmatrix}v=0 .
\]
Every such constant choice lifts through the next jet, because the map from symmetric matrices to their values on $v$ is onto. The restriction of $Q(Z,Z)=2(AZ_1+C' Z_3)$ to this kernel is not the zero polynomial. If $v=(1,c)$ then $(A,B,C')=(c^2,-c,1)d$ and $sZ_1+tZ_3=-cd$. Unless $(c^2,1)$ is proportional to $(s,t)$, the free direction in $(Z_1,Z_3)$ proves nonvanishing; in the proportional case $c\ne0$ and substitution gives a nonzero multiple of $d^2$. For $v=(0,1)$ use $B=C'=0$ with $A$ and $Z_1$ free. Thus the final cost is at least four for nonsine.
* For $q=3$, there is one free-$U$ condition. For sine restrict the active quartics to have zero constant at $Q_0'$; this satisfies order three, and the square difference of their first derivatives gives a nonzero condition at order two there, independent of the one at $P$. For nonsine restrict their constants to a line in the preceding kernel where $Q$ is nonzero. Its scalar must vanish by the order-zero equation. The first derivatives are unrestricted by order three, so the order-two quadratic in them is then nonzero as an equation, independently of the one at $P$. The total final cost is at least three or four, respectively.
* For $q=4$ there is no order-three restriction at $Q_0'$. Restrict $Q$ to a hyperbolic pair and divide each of those quartics by $P_*$. Their two arbitrary cubic factors must have product divisible by $P_* Q_*^4$. If a factor vanishes this costs four. Otherwise each allocation of the five required linear factors costs at least five; there are only finitely many allocations. This gives at least four in both cases.

These last estimates add at least three to $24$ and at least four to $26$, as claimed. They are dimension bounds on the actual rank-one quadratic stratum, not assertions of integrability or of sharpness.
