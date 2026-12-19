# IX.144 in a primitive square-two embedding: mixed rational roots exist, but no integral cubic exit

Use reversed K3 signs. Write $L=h^\perp$ for the perpendicular of a primitive vector of square $-2$ in the reversed unimodular K3 lattice. Assume the **actual** $M$ of IX.144 is primitively and isometrically embedded in $L$. Put $K=M^\perp\cap L$. Write $b$ for the full $E$-polar of $q$, so the lattice pairing on $M$ is $\operatorname{Tr}(b/d)$. In rank seven require that the $E$-action on $L_{\mathbf Q}$ be self-adjoint and extend the given one on $M_{\mathbf Q}$. No integral $O$-action on $K$ or $L$ is required. A period in $M$ means the active negative plane, with its orientation; an identification need only carry one period to the other, not fix a two-form.

**Conclusions.** On sufficiently small nonzero smoothings as in IX.144, with the five separated simple contacts of IX.146 §2:

* $K$ is either $D_6$ or $D_4\perp A_1^2$. In the first case there is no mixed rational K3 root at any period. In the second case there **are** mixed rational K3 roots on every such smoothing, already near the neck. Every mixed root projects to half a root, up to sign, in **one and the same** $A_1$ factor. In particular the $D_4$ remains an isolated root component at every period.
* Every integral $E$-linear identification in rank seven between two such lifted periods preserves $M_{\mathbf Q}$ and $K_{\mathbf Q}$. This includes all symplectic stabilizers, not just reflections or Weyl elements. An independent rank-six argument below works even for an integral action on the primitive subextension alone. These are obstructions for this lattice and this limiting family, not for arbitrary rational lattice transfers or unrelated curves.

The geometry here uses the two specific limbs, not just avoidance of the higher-type mirrors. References below are to `research/proofs/ix-half-join.md` (IX.144), `research/reviews/ix-join-sheet-audit.md` (IX.144a), `research/proofs/ix-nonnormal-web.md` (IX.142), `research/proofs/ix-sixfold-inverse.md` (IX.146), and `research/proofs/ix-hurwitz-nonnormal.md` (IX.41).

## 1. The permanent root system and glue

By IX.144 §6, $A_M=(\mathbf Z/2)^3$ has diagonal form $1/2,1/2,1/2$ modulo $2\mathbf Z$. In the unimodular K3 lattice the perpendicular $N$ to $M$ has determinant of absolute value eight, opposite discriminant form and signature $(6,1)$. For $h\in N$ as above, $\operatorname{div}_N h=1$ or $2$ and
\[
 \det K=16/(\operatorname{div}_N h)^2.
\]
The sign $s=1_M\oplus(-1_K)$ of $L_{\mathbf Q}$ preserves $L$: projection to $M$ lands in $M^\#$ and $2M^\#\subset M$. It extends fixing $h$ since $A_L$ has order two.

At a very general period in the five-space the algebraic perpendicular to $h$ is exactly $K$. Place $h$ in the closure of an ample chamber using the period and cone theorems. Correct $s$ by the Weyl group of the perpendicular roots to preserve this chamber. The corrected isometry has order dividing two by uniqueness in the Weyl coset; it fixes the period vector and all of $M$, so moves rank at most six. It preserves the full Kähler chamber because signs of nonperpendicular roots are determined by pairing with the nef $h$. By Torelli and the rank-eight theorem for symplectic involutions (or the two Lefschetz computations in IX.144 §6), the correction is the identity **as a chamber-preserving representative**. Thus $-1_K$ belongs to the Weyl group. This forces full root rank and $-1$ in each irreducible Weyl factor. In rank six the ADE possibilities are $A_1^6,D_4+A_1^2,D_6$. There is no proper even overlattice of any of these without new roots: a nonzero isotropic discriminant class of $A_1^6$ has weight four; for $D_4+A_1^2$ it is a nonzero $D_4$ class together with both half-roots; each has a representative of square two. $D_6$ has no such class. Determinants leave $D_4+A_1^2$ and $D_6$. Both cases are realizable already in $N=U\perp D_4\perp A_1$: use $h=e-f$ or $2(e-f)+(2,0,0,0)+a$ with $(e,f)=1$ and $a$ an $A_1$ root, of divisibilities one and two respectively. In particular these are quasi-polarized walls, not the ample rational transfer of IX.144 §6.

The glue $L/(M\perp K)$ is the graph of an anti-isometry between subgroups of $A_M,A_K$ by primitivity. In the $D_4+A_1^2$ case its order is $\sqrt{8\cdot16/2}=8$. The unique weight-three class in $A_M$ has value $3/2$ and must match a class of value $1/2$ in $A_K$, necessarily the half-root in one of the $A_1$ factors; denote that root by $a_0$. The nonzero $D_4$ classes all have value one. The $D_6$ classes have values $1,3/2,3/2$ and never $1/2$.

## 2. A finite trace calculation

Set $u=1+t$, $w=2-t^2$; then $1,u,w$ are orthonormal for $\operatorname{Tr}(xy/d)$, and
\[
 u^2=1+2u-w,\quad uw=-u+2w,\quad w^2=1+2u.
\]
Use $v=v_\pi$, $v(2)=3$. We have $v(u)=1$, $v(1\pm w)=2$. If $m+k$ is a mixed integral root of $L$ perpendicular to the period, write $x=2m$. Then $x\in2M^\#=2R\perp Oe$, $\alpha=q(x)$ is totally positive and
\[
 n=\operatorname{Tr}(\alpha/d)\in\{1,2,3\},\quad (m,m)=n/2,\quad \alpha\equiv r^2\pmod {4O},\qquad x=2X+r e.
\]
Here $k$ is nonzero in the definite $K_{\mathbf Q}$ and the positive definiteness at the active embedding is on the period perpendicular. The weight of $r\bmod 2O$ in the displayed orthonormal basis equals $n$ by reduction of the trace modulo four.

For reproducibility, in coordinates $\alpha=n+yu+zw$ the complete table of possible pairs $(y,z)$ is as follows. It tests only positivity and congruence, not representation by a vector.

| $r\bmod2$ | $(y,z)$ |
|---|---|
| $1$ | $(0,0)$ |
| $u$ | $(2,-1)$ |
| $w$ | $(2,0)$ |
| $1+u$ | $(0,-1),(4,-1)$ |
| $1+w$ | $(2,-2),(2,2)$ |
| $u+w$ | $(2,-1),(2,3),(6,-5)$ |
| $1+u+w$ | $(0,1),(4,-3),(4,1),(4,5),(8,-7)$ |

Here are exact small enumeration instructions also giving a proof of completeness. $y/n,z/n$ are weighted means of the conjugates of $u,w$, with positive weights $\sigma(\alpha/d)/n$. Loop over integers $-n\le y\le4n$, $-3n\le z\le2n$, retaining $y,z$ congruent mod four to the last two coordinates of the indicated square by the multiplication formulas above. Retain a triple $c=(n,y,z)$ iff $T(c)>0$, $T(c)^2>T(c^2)$ and $\det(c,uc,wc)>0$, where $T(c)=3n+4y-z$ is the ordinary trace and the columns use this basis. These are positivity of the three elementary symmetric functions, sufficient since all conjugates are real. With $n=1$ but **without** the congruence the list is $(0,0),(1,-1),(1,0),(1,1),(2,-1),(2,0)$, of absolute norms $1,2,5,2,4,1$ respectively.

Any row entry with $N(\alpha)=2^{2j}$, $0\le j\le2$, is excluded on the smoothing. Indeed $v(r)=j$ follows from $\alpha\equiv r^2\bmod4$; $x/\pi^j\in M$ has totally positive unit norm, hence can be rescaled by a unit to norm one (IX.41 §1). Its polar ideal has valuation at least $3-j>0$ because $b(x,M)\subset2O$. IX.144 §§3–4 excludes every such mirror. This disposes of weight one, of weight two with $r=1+w\bmod 2$, and of three of the weight-three entries. The only surviving weight-three possibilities are
\[
 (n,y,z)=(3,4,-3),(3,4,1),\qquad \alpha=(1\pm w)^2+u^2
\]
(of norms $100,116$). For both, $v(\alpha)=2$.

## 3. Why weight two does not survive the actual smoothing

The remaining weight-two cases all have $r$ a dyadic unit. In fact the following argument excludes **all** $x\in2M^\#$ with $n=2$ and unit scalar residue, by showing that their hyperplanes are disjoint from the whole nodal map. This property of being a unit is intrinsic: $v(q(x))=0$.

Use sheet $i=1,2$ of IX.144 §2 and its transported coordinates $(Z,a)$ for $x$. At two, $x$ is twice a vector $(Z_0,a_0)$ of the transported lattice plus $r(A_i,s_i)$ where $A_i=\pi^i T_i$, $s_i=1-\pi^i$. Thus
\[
 a=2a_0+r s_i\equiv r\pmod {\pi^i},\qquad Z=2C_0+(r-a)T_i,\quad C_0=Z_0+a_0T_i\in R_2.
\]
In particular $a\in O$ is a dyadic unit, $Z\in\pi^i R$; away from two the chart is integral. $Z=0$ is impossible because the sheet axis has polar valuation $i<3$. At a point of this sheet perpendicular to $x$, $Z$ is itself perpendicular to the period. Hence $\operatorname{nrd}Z$ and $a^2$ are totally positive integral with trace against $1/d$ summing to two. Each trace is one. The unconstrained trace-one list of §2 shows that $v(\operatorname{nrd}Z)\ge 2i$ is possible only for $i=1$ and $\operatorname{nrd}Z=u^2$. Consequently $Z=u k$ with $k\in R^1$. The displayed congruence, $v(u)=1$ and $T_1\equiv I\bmod\pi^2$ imply that $k$ is **scalar** modulo $\pi^2$, not necessarily identity.

On $X_2^2$ its graph lies above $z=z'$ on $X_1^2$. The two possible scalar reductions are $I$ and $(1+\pi)I$. The latter is exactly the reversal of **all three** signs: the three color nilpotents in $\mathfrak{sl}_2(\mathbf F_2)$ add to $I$ (IX.142 §3). The first limb meets $z=z'$ only at $\lambda=0$ and the node by IX.144 §3.1, since $M_0=ab$ on the finite chart. At zero there are precisely two reversed colors; at the node all are positive. Neither lies above a color branch. Thus the all-three reversal is absent. For $k\equiv I\bmod\pi^2$, the graph label $(k,0)$ has type two, being the translate of $(I,0)$ by the allowed pair $(k,1)$. Then $u(k,0)$ has polar ideal divisible by $\pi^3$ while the scalar-axis summand $(0,a)$ has valuation one. Their sum cannot belong to $2M^\#$. This also rules out the node.

The hyperplanes just tested are locally finite in lifted compact neighborhoods: the trace square is fixed, and orthogonality to a varying negative plane in a compact set bounds the vector in a fixed Euclidean metric by uniform positive definiteness on its perpendicular. The lattice $2M^\#$ is discrete and the tested conditions are invariant under the arithmetic changes of lift. Compactness of the central map and the local smoothing charts now exclude these hyperplanes on all sufficiently small smoothings. In particular the exclusion did not replace a scalar mod $\pi^2$ by the identity, or infer avoidance of arbitrary rational roots just from the unit-mirror degrees.

## 4. Mixed roots are actually present

Let $e_1,e_2$ be the two simultaneous orthogonal unit axes of types one and two at the node. For either choice put
\[
 x=(1\pm w)e_1+u e_2.
\]
The polar valuations give $x/2\in M^\#$, and $\operatorname{Tr}(q(x)/d)=3$. In the $D_4+A_1^2$ case the glue therefore gives the integral roots $(x\pm a_0)/2$. They are perpendicular to the period at the node. More is true: their hyperplanes, allowing the old sign translates, meet **each small smoothing**. In a lift before reflection removal use the linear period pairings with the axes as normal coordinates, divided by a common nonzero local frame. The sign orbit of the hyperplane has equation
\[
 (1\pm w)^2\,X-u^2\,Y=0
\]
with the coefficients evaluated at the active embedding and $X,Y$ the two squared normals, up to nonvanishing factors. The old axis signs are integral on the glued lattice by IX.144 §6. On the balanced chart with parameters $p,q$ and $pq=\tau$, the type-one squared normal is $p^2$ times a unit and the type-two one $q$ times a unit by IX.144 §4 (or its two nonzero boundary coefficients and the zero first normal variation). The equation solves for $q$ as $p^2$ times a unit, so $pq$ has local degree three on it. For every sufficiently small nonzero $\tau$ there are solutions with neither normal zero; on choosing signs they give the claimed roots. Equivalently one can use persistence of the isolated central intersection on the two branches. In this neighborhood the old effective stabilizer off both normals is trivial: IX.144a §2 identifies the labelled stabilizer, and the type-two chart at the node leaves just the diagonal order three after the two signs. Its weights $(1,2,2)$ have no invariant tangent direction. Thus these explicit new rational walls do not even require a nontrivial old effective stabilizer.

Conversely §§2–3 and the glue show that **every** mixed root on the smoothing has projection $\pm a_0/2$ in $K$. Indeed its projection has square $1/2$, and this is the entire minimum in the indicated coset. This excludes all mixed roots for $D_6$. For $D_4+A_1^2$ the mixed roots all belong to the single component containing $a_0$, since their pairing with $a_0$ is $\pm1$. The $D_4$ and the other $A_1$ remain isolated components. These statements concern rational K3 roots in the integral lattice, not $E$-reflections.

## 5. The component obstruction in rank seven

Let $g$ identify two lifted periods under the hypotheses at the start. It bijects the full perpendicular root systems. We first rule out $gK_{\mathbf Q}\subset M_{\mathbf Q}$. In this case $V=gK=L\cap gK_{\mathbf Q}=M\cap gK_{\mathbf Q}$ is automatically $O$-stable because the space is $E$-linear and $M$ is $O$-stable. It has $O$-rank two and is free by class number one. In an $O$-basis its $b$-Gram matrix has diagonal in $2O$ and its determinant has absolute field norm $\det V$: this follows from the perfect scalar trace pairing against $1/d$. Thus when $\det V=2^{2j}$ ($j=1$ for $D_6$, $2$ for $D_4+A_1^2$), the off-diagonal has valuation $j$ and the matrix divided by $\pi^j$ is invertible at two. The trace dual is the $b$-dual by $O$-stability.

* For $V=D_4+A_1^2$, each isolated $A_1$ root $r$ pairs evenly with $V$. Testing $O$-multiples shows $b(r,V)\subset2O$, hence $r\in\pi V$ by the Gram calculation. Its norm $q(r)$ has trace one and valuation at least two, so equals $u^2$ by §2. The two roots therefore give two distinct unit labels $r/u\in V$. This is impossible on the chosen smoothing: there is at most one unit mirror through any of its periods, by the five distinct simple type-zero contacts and absence of the others. Here simplicity is for the **whole reduced branch**. In a finite reflection chart two or more distinct mirrors give a singular discriminant at their common point: in the perpendicular reflection representation the Jacobian-square has degree twice the number of reflections, larger than every basic invariant degree when rank is at least two (use $\sum(d_j-1)=\#\text{reflections}$). Hence a simple pullback cannot pass there. Equivalently use the separated one-mirror charts of IX.146 §2.
* For $V=D_6$, the Gram calculation gives $\pi V^\#\subset V$; hence every intermediate lattice is $O$-stable, since $O/\pi=\mathbf F_2$. In particular use $V\subset W=\mathbf Z^6\subset V^\#$ in the standard even-coordinate-sum realization. Write $f_i$ for the orthonormal coordinate vectors. $O$-stability and integrality of the trace pairing on $W$ give $\beta_i=b(f_i,f_i)\in O$, totally positive of trace one against $1/d$. Since $\pi f_i\in V$, $\pi^2\beta_i\in2O$, so $v(\beta_i)\ge1$. The list of §2 leaves only $(y,z)=(1,\pm1),(2,-1)$. The diagonal entries of the integral symmetric matrix of multiplication by $t$ on $W$ are $\operatorname{Tr}(t\beta_i/d)=y-1\in\{0,1\}$. All have the same parity: apply $b(f_i+f_j,f_i+f_j)\in2O$ and $b(f_i,f_j)\in O$, then test against $t/d$. But the trace of this matrix must be $2\operatorname{Tr}_{E/\mathbf Q}(t)=2$, impossible for six such entries.

For $D_6$ this already finishes: the permanent component either goes to itself or lies entirely in $M$. For $D_4+A_1^2$ consider the image $P$ of the permanent $D_4$ component, using the same letter for its root lattice. Its $E$-span is all $gK_{\mathbf Q}$ since four rational dimensions require at least two cubic dimensions. Thus the only remaining issue is whether $P$ can be the component containing mixed roots. If so it contains $a_0$ and projects onto just the rational line $\mathbf Q a_0$ in $K_{\mathbf Q}$. Its perpendicular to $a_0$ has dimension three in $M$. The $E$-linear projection of $gK_{\mathbf Q}$ to $K_{\mathbf Q}$ is nonzero and has kernel of dimension at least three over $\mathbf Q$, so that kernel is exactly the $E$-line $F=P_{\mathbf Q}\cap M_{\mathbf Q}$. Now $P$ is primitive in $L$ as the image of a primitive factor of $K$. Thus $F\cap M=P\cap a_0^\perp=A_1^3$ (the perpendicular of any root in $D_4$). Being $O$-stable, this is $O v_0$ for some $v_0$, and its determinant is $8N(q(v_0))=8$. Rescale by a unit to $q(v_0)=1$. For a mixed root of this component the doubled $M$-projection $x$ lies in $O v_0$; writing $x=c v_0$, §2 gives $v(c)=1$. Then $b(x,M)\subset2O$ forces $v_\pi b(v_0,M)\ge2$, a forbidden unit mirror. This contradiction proves $P$ must be the original $D_4$, and taking $E$-spans proves preservation of $K$ and $M$.

In particular even products of Weyl reflections in the mixed walls cannot give an integral $E$-linear change of moving summand. Any surviving integral $E$-linear symmetry restricts on $M$ to an old arithmetic symmetry; conversely block symmetries extend precisely when their discriminant actions preserve the glue graph. This does not assert that every old symmetry extends for arbitrary $K$-structures.

## 6. Rank six: a shorter independent argument

Let $L_6$ be any even integral lattice containing this $M$ primitively, with rational orthogonal extension by one definite cubic line $J_{\mathbf Q}$, and $J=L_6\cap J_{\mathbf Q}$. This includes the saturated rank-six subextension of a square-two model. For any integral $E$-linear identification $g$, conjugate $1_M\oplus(-1_J)$ by $g$. The original sign is integral by the exponent-two argument of §1. The conjugate is an integral $E$-reflection in the line $gJ_{\mathbf Q}$ perpendicular to the target period.

For clarity, in this primitive setting the reflection test needs no orbit-generation assumption. If the line is mixed, choose a generator $w'=m+k$ with $q(w')=a$ integral squarefree up to units, using class number one. Applying the difference of the reflection and identity to $y\in M$ and pairing its $M$-projection with $y$ gives $b(m,y)^2/a\in O$ because the projection lies in $M^\#$. Thus $m\in aM^\#$ prime by prime. Set $z=2m/a\in2R\perp Oe$. The integer $\gamma=a q(z)=4q(m)/a$ lies strictly between zero and four at every embedding. By Kronecker applied to $X^2-(\gamma-2)X+1$, and nonnormality excluding a nontrivial real cyclotomic subfield, it is $1,2$ or $3$. The ideal $(a)$ divides $(\gamma)$; $3$ is inert and $(2)=(\pi)^3$. Normalize the generator by square units. If $a=1$, the cases $2,3$ are impossible since neither is a square mod $4O$ (valuation three for $2$; for a unit $r$, $v(r^2+1)=\min(2v(r-1),3)$). Thus $q(z)$ is a unit or $2/\pi$. In the latter case the scalar coordinate of $z$ has valuation one; divide $z$ by $\pi$. In either case unit rescaling now gives a norm-one label of type at least two, impossible.

If $gJ_{\mathbf Q}\subset M_{\mathbf Q}$, the reflected line is an integral $M$-reflection by primitivity and is a unit line $E v_0$ by IX.144 §2. Its type must be zero, so $b(v_0,M)=O$ (it contains $2$). Then $gJ=O v_0$ by primitivity of the unit label, and orthogonal projection of $M$ to this line is all $O v_0/2$. Pulling back shows that projection of $L_6$ to $J_{\mathbf Q}$ is all $J^\#$. The glue subgroup therefore identifies the full discriminant of $J\simeq2I_3$ with the full discriminant of $M$ by an anti-isometry. This is impossible: the three classes of value $1/2$ on one side would have to map to the unique class of value $3/2$ on the other. Hence $gJ_{\mathbf Q}=J_{\mathbf Q}$.

## 7. Geometric scope

With compact limiting source in the interior, local finite quotient charts and a linear period system away from finitely many points as in IX.41 §2, these **identification** statements suffice for the small-deformation obstruction in the fixed integral quotient. Align the limiting lifts in $M$. On finitely many relatively compact charts only finitely many transitions are possible; any transition occurring arbitrarily nearby has a subsequence identifying limiting periods, hence preserves $M$. This includes stabilizers at newly split contacts. The complementary integral definite action has finite image. After a finite cover killing it and the finite local inertias, the extended holomorphic period line has positive degree, so its projection to that constant bundle vanishes. The nearby curve stays in $M$. This is not a claim about unattached new components outside $M$, changes of rational realization, or a general K3 solution. No ample square-two family on the permanent walls was used.
