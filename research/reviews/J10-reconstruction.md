# J10-R · Independent reconstruction by FreshJTen

**Internal informal review; not an external certification.** I find no substantive mathematical defect in J10. There is a more direct proof using two explicit conics on the blowup. It proves the sharp minimum and its equality case without invoking the general deformation or sparse-support machinery, and gives the sufficient bound \(d\ge q+2\).

## 1. Precise statement

Let \(\mathcal S\to\mathbf A^1_t\) be the blowup in J10, let \(T=\mathbf P^1\times\mathbf P^1\), and put \(\mathcal X=\mathcal S\times T\). Write \(X=\mathcal X_0\), \(Y=C\times L\), and \(\mathcal A=B\boxtimes\mathcal O_T(1,1)\) as in the manuscript. Set \(a=B\cdot C\).

For every integer \(q\ge1\) and every \(d\ge q+2\), among equations of \(\mathcal A^d\) over \(\mathbf C[t]/(t^{q+1})\) whose central divisor contains \(Y\), is smooth away from \(Y\), and has transverse conormal zeros on \(Y\):

- The total number of central nodes is \(2ad^2+2d\).
- The minimum number lost scheme-theoretically is exactly \(d\).
- At equality, all losses occur already to first order and are precisely the \(d\) nodes on a single ruling \(\{x\}\times L\).
- Every such ruling can occur in the construction.

Nevertheless \(Y\) has no embedded first-order lift in the prescribed ambient family. There is a nonzero primitive flat rational Hodge class, algebraic on every fiber, whose pairing with \(Y\) is nonzero.

The explicit sufficient degree bound here is stronger than the asymptotic assertion needed in J10. I do not claim it is optimal.

## 2. The family, projectivity and polarization

Write the plane coordinates as \([u:v:z]\). The three centers are the sections
\[
(1:0:0),\qquad (0:1:0),\qquad (1:1:t).
\]

They are disjoint for every \(t\). Around each, affine coordinates translated by its varying coordinates identify the center with the zero section of a relative affine plane. The two standard blowup charts are relative affine planes with coordinates, for example, \(r,s/r\) and \(r/s,s\). In particular the blowup is smooth over the base, and the same charts give the asserted fibers and their infinitesimal base changes. One need not appeal to unrestricted base-change compatibility of blowups.

The blowup is projective over the plane family, hence projective over \(\mathbf A^1\). More explicitly, it is the simultaneous graph of the pencils
\[
[v:z],\qquad [u:z],\qquad [u-v:z-tu].
\]
Each individual graph is the corresponding blowup; disjointness of the centers identifies their fiber product with the simultaneous blowup. In particular
\[
4H-\sum E_i=H+\sum_i(H-E_i)
\]
is relatively very ample by the Segre embedding. See also the affine description and exceptional divisor calculation in [Stacks, 0804](https://stacks.math.columbia.edu/tag/0804) and [02OS](https://stacks.math.columbia.edu/tag/02OS).

On the central fiber the strict transform \(C\) of \(z=0\) is a smooth rational curve, with
\[
c=[C]=H-\sum E_i,\qquad c^2=1-3=-2.
\]
Thus its normal bundle in \(S_0\) is \(\mathcal O_C(-2)\).

For the explicit construction below it is useful that **every** relative very ample \(B\) here has the form
\[
B=aH+\sum_i e_i(H-E_i),\qquad
a=B\cdot C\ge1,\quad e_i=B\cdot E_i\ge1.
\]
Indeed \(H,E_i\) generate the Picard group: outside the exceptional divisors and the transform of the hyperplane \(u+v=0\), the total space is an affine three-space minus codimension-two centers, whose divisor class group is zero. The assertion follows by extending a principal divisor from that open subset and using the fiber intersection matrix. The positivity follows from very ampleness on \(S_0\).

The product with \(T\) is therefore a smooth projective family of fourfolds, with the stated relative very ample polarization. Projectivity here is relative to the affine base, as required.

## 3. Two conics and the first-order obstruction

This gives a direct replacement for the Picard restriction and slicing argument.

Put
\[
\mathcal D=\mathcal O_{\mathcal S}(2H-E_1-E_2-E_3).
\]
The conics
\[
u(z-tv),\qquad v(z-tu)
\]
vanish at all three moving centers. After dividing their pullbacks by the exceptional equations, they give sections \(\sigma_u,\sigma_v\) of \(\mathcal D\).

Likewise \(uv(u-v)\) gives a section \(\tau\) of \(\mathcal O_{\mathcal S}(3H-\sum E_i)\). There is an exact global identity
\[
v\sigma_u-u\sigma_v=t\tau. \tag{1}
\]
The signs follow simply by expanding the two conics.

On the central fiber, writing \(\gamma\) for the canonical equation of \(C\), we have
\[
\sigma_{u,0}=u\gamma,\qquad
\sigma_{v,0}=v\gamma.
\]
Moreover
\[
\mathcal D|_C=\mathcal O_C(-1),\qquad
\mathcal O_{\mathcal S}(3H-\textstyle\sum E_i)|_C=\mathcal O_C.
\]
The restriction of \(\tau\) is generically nonzero, hence nowhere zero on \(C\).

Suppose a flat first-order lift of \(C\) existed. Both \(\sigma_u,\sigma_v\) restrict to sections reducing to zero on that lift. Flatness identifies the subsheaf of such sections with
\[
t\mathcal D|_{\widetilde C}\simeq\mathcal D|_C.
\]
Its space of global sections is zero. Consequently both sections vanish on \(\widetilde C\). But (1) would then imply \(t\tau=0\), contradicting flatness and the nowhere-vanishing restriction of \(\tau\).

Exactly the same argument applies to **any flat lift of \(Y\)**, by pulling back these line bundles and sections from \(\mathcal S\): now the relevant space is
\[
H^0(Y,\mathcal O(-1,0))=0.
\]
It even rules out a flat first-order deformation of the source carrying a map to the given family reducing to the prescribed inclusion.

Reduction modulo \(t^2\) excludes all higher unramified jets.

The original proof is consistent with this calculation. The Cartier assertion for a flat lift of a central Cartier divisor is [Stacks, 062Y(2)](https://stacks.math.columbia.edu/tag/062Y). The blowdown calculation also survives the nonreduced base: in translated coordinates the chart intersection computing the pushforward of the negative exceptional divisor is precisely the ideal \((r,s)\), over the dual numbers as well as over a field. The slicing argument uses the correct, second coordinate of \(T\); its restriction to \(L\) is transverse.

## 4. The flat primitive algebraic class

Let \(b=B^2>0\) on \(S_0\), \(l=[L]\), and \(k=c_1(\mathcal O_T(1,1))\). All the classes \(H,E_i,B,l,k\) come from global line bundles. Their restrictions are flat sections of the corresponding rational cohomology local systems: under differentiable local trivializations of this smooth proper family, restrictions of a fixed global cohomology class are locally constant.

Consequently
\[
\alpha=\left(c-\frac ab B\right)\boxtimes
       \left(l-\frac12 k\right)
\]
is a rational flat degree-four class, algebraic and of type \((2,2)\) on every fiber. There is no requirement that \(c\) remain effective.

The intersection numbers on \(T\) are
\[
l^2=0,\qquad kl=1,\qquad k^2=2.
\]
Therefore
\[
B\left(c-\frac ab B\right)=0,\qquad
k\left(l-\frac12k\right)=0.
\]
Since \(c_1(\mathcal A)\) is the sum of the two pulled-back polarizations, its cup product with \(\alpha\) vanishes. This is precisely middle-degree primitivity on a fourfold.

The pairing is
\[
\int_Y\alpha
=\left(-2-\frac{a^2}{b}\right)\left(-\frac12\right)
=1+\frac{a^2}{2b}>0.
\]
In particular the class is nonzero. The coefficient field and both signs are correct.

## 5. Direct rank-two proof of the lower bound

The two conics also determine the total normal bundle, which makes the loss calculation elementary.

The normal sequence is
\[
0\longrightarrow\mathcal O_C(-2)
\longrightarrow N_{C/\mathcal S}
\xrightarrow{dt}\mathcal O_C
\longrightarrow0.
\]

The differentials of \(\sigma_u,\sigma_v\) give a map
\[
N_{C/\mathcal S}\longrightarrow
\mathcal D|_C^{\oplus2}=\mathcal O_C(-1)^{\oplus2}.
\]
On the central normal line this map is \(r\mapsto(ur,vr)\). Differentiating (1) along \(C\) gives
\[
v\,d\sigma_u-u\,d\sigma_v=\tau\,dt.
\]
Because \(\tau|_C\) is nowhere zero and \(u,v\) have no common zero on \(C\), the map is an isomorphism.

On \(Y\) it follows that
\[
N_{Y/X}=\mathcal O(-2,0)\oplus\mathcal O,\qquad
N_{Y/\mathcal X}=\mathcal O(-1,0)^{\oplus2}\oplus\mathcal O.
\]
The inclusion of the former in the latter is
\[
(r,s)\longmapsto(ur,vr,s).
\]

Put \(m=ad\), so \(M=\mathcal A^d|_Y=\mathcal O(m,d)\). Let \(F\) be any admissible lifted equation over the prescribed jet. Since \(q\ge1\), the total first normal class of \(F\) along \(Y\) is well defined: changing a local extension by a multiple of \(t^{q+1}\) does not change its class modulo \(I_Y^2\).

The total conormal class has three entries
\[
P,Q\in H^0(\mathcal O(m+1,d)),\qquad
G\in H^0(\mathcal O(m,d)).
\]
Its central conormal has the two entries
\[
f=uP+vQ,\qquad g=G.
\]

By hypothesis their common zero scheme \(\Sigma\) is transverse, and hence reduced. Its length is
\[
|\Sigma|=(m+2)d+md=2ad^2+2d.
\]
The ordinary-node assertion follows directly: along \(Y\) the tangent-tangent Hessian block vanishes, and the mixed tangent-normal block is the invertible derivative of the conormal section.

At any \(p\in\Sigma\), the full differential of \(F\) is a multiple of \(dt\). That multiple vanishes exactly when \(P(p)=Q(p)=0\), since already \(G(p)=0\). The invertible spatial Hessian gives a unique first-order critical section, and its critical value has derivative equal to this multiple. Hence
\[
p\text{ is kept to first order}
\iff P(p)=Q(p)=G(p)=0.
\]

Let \(Z=V(G)\). No component of \(Z\) is contained in \(V(f)\), by transversality and finiteness. In particular \(P,Q\) cannot both vanish identically on any component of \(Z\). A general linear combination
\[
r=\lambda P+\mu Q
\]
therefore shares no component with \(G\). Every first-order kept node belongs to \(V(r,G)\), whose length is
\[
(m+1)d+md=2ad^2+d.
\]
This is the ordinary intersection calculation on \(\mathbf P^1\times\mathbf P^1\); equivalently one counts the zeros of the regular section \(r|_Z\) by its degree, as in [Stacks, 0AYY](https://stacks.math.columbia.edu/tag/0AYY).

Thus at least \(d\) nodes are lost already to first order. In particular at least \(d\) are lost on every positive-order jet.

### Equality

Suppose exactly \(d\) nodes are lost on the full jet. The preceding inequalities force every loss to occur already to first order and force \(V(r,G)\) to be precisely the reduced scheme of kept nodes.

Both \(P|_Z\) and \(Q|_Z\) vanish along this entire Cartier divisor of \(r|_Z\). Thus each is a regular-function multiple of \(r|_Z\).

Crucially,
\[
H^0(Z,\mathcal O_Z)=\mathbf C.
\]
Indeed use
\[
0\to\mathcal O(-m,-d)\to\mathcal O_Y\to\mathcal O_Z\to0.
\]
The first term has zero \(H^0\) and \(H^1\) because both degrees are negative, by the line-bundle cohomology calculation and Künneth ([Stacks, 01XT](https://stacks.math.columbia.edu/tag/01XT), [0BED](https://stacks.math.columbia.edu/tag/0BED)). This argument does not require an irreducibility assumption on \(Z\).

Consequently
\[
P|_Z=A_0r|_Z,\qquad Q|_Z=B_0r|_Z
\]
for constants \(A_0,B_0\), not both zero. Therefore
\[
f|_Z=(A_0u+B_0v)r|_Z.
\]

The two factors cannot vanish at the same point of \(Z\): that would contradict simplicity of the central conormal zero there. The remaining zeros, precisely the lost nodes, are consequently the intersection of \(Z\) with the ruling
\[
R=V(A_0u+B_0v)=\{x\}\times L.
\]
There are exactly \(d\) of them and they are reduced.

This establishes the lower bound and equality case directly, without J1, J2 or J6.

## 6. Explicit construction attaining the minimum

Fix any ruling \(R\) and write its equation as \(h=\lambda u+\mu v\). Put
\[
\sigma_h=\lambda\sigma_u+\mu\sigma_v.
\]
Let \(\ell\) denote the equation of \(L\) pulled back from \(T\).

On the central fiber, \(\sigma_{h,0}=h\gamma\). Its spatial normal derivative along \(C\) vanishes precisely at \(x\). Its **total** derivative is nowhere zero along \(C\), by the normal-bundle isomorphism above. At \(x\) that derivative is consequently a nonzero multiple of \(dt\).

Choose equations on the total family of the form
\[
F=\sigma_h U+\ell V+W, \tag{2}
\]
where
\[
\begin{aligned}
U&\in H^0(\mathcal X,\mathcal A^d\otimes\mathcal D^{-1}),\\
V&\in H^0(\mathcal X,\mathcal A^d(-L)),\\
W&\in H^0(\mathcal X,I_{Y/\mathcal X}^{q+1}\mathcal A^d).
\end{aligned}
\]
Pullbacks of the displayed line bundles are implicit.

The restrictions \(p=U|_Y\), \(g=V|_Y\) can be prescribed arbitrarily in
\[
H^0(\mathcal O(m+1,d)),\qquad H^0(\mathcal O(m,d)),
\]
respectively. Here is an explicit verification, avoiding a uniformity assumption about Serre vanishing. Write \(P_i=H-E_i\). Then
\[
\mathcal D=\sum_iP_i-H,\qquad
dB-\mathcal D=(ad+1)H+\sum_i(de_i-1)P_i.
\]
All these coefficients are nonnegative. Each pencil \(P_i\) has a section restricting to a nowhere-zero constant on \(C\), while the plane coordinates \(u,v\) give the full polynomial system on \(C\). On \(T\) the restrictions of \(\mathcal O(d,d)\) and \(\mathcal O(d-1,d)\) to \(L\) are complete degree-\(d\) systems. This proves the required surjections.

The central conormal of (2) is
\[
(hp,g).
\]
Choose \(p,g\) general. The restriction \(g|_R\) then has \(d\) distinct zeros and \(p\) is nonzero at all of them. The missing normal derivative on \(R\) is supplied by \(p\,dh\), so all those conormal zeros are transverse. Off \(R\), transverse intersection of \(p,g\) follows from first-jet separation of these positive bidegree line bundles. Thus there are just \(d\) nodes on \(R\), and \(2ad^2+d\) elsewhere on \(Y\).

### Smoothness away from \(Y\)

One must not simply set \(W=0\): that could impose an unwanted residual surface.

Instead, for every central point outside \(Y\) there is a global section \(s\) of \(\mathcal A\) vanishing on \(Y\) but not at that point. This follows from the graph description and the positive coefficients in the expression for \(B\). If the \(T\)-point is outside \(L\), use its defining coordinate. Otherwise the surface point is outside \(C\), and either the plane coordinate \(z\) or a pencil coordinate vanishing on \(C\) is nonzero there. Multiply by nonvanishing sections of the remaining factors.

Take for \(W\) general linear combinations of
\[
s^{q+1}\eta,\qquad
\eta\in H^0(\mathcal X,\mathcal A^{d-q-1}).
\]
A finite-dimensional generating system suffices. For \(d\ge q+2\), these sections separate every central first jet off \(Y\): at a point where \(s\ne0\), multiplication by its power is invertible on the first-jet space, while the remaining positive power of the very ample system separates first jets.

The condition that the resulting central equation be singular at a specified point outside \(Y\) has codimension five in the parameter space, whereas the point varies in dimension four. Thus general \(W\) makes the central divisor smooth off \(Y\). Because \(q+1\ge2\), this choice changes none of the first normal data already prescribed on \(Y\).

The central equation is a nonzero Cartier equation on the smooth integral fourfold. Its restriction over the jet defines a flat relative effective Cartier divisor by [Stacks, 062Y(3)](https://stacks.math.columbia.edu/tag/062Y).

### Which nodes persist?

At a node on \(R\), the total differential of (2) is
\[
p\,d\sigma_h,
\]
since \(g=0\), \(\sigma_h=\ell=0\), and \(dW=0\) along \(Y\). This is a nonzero multiple of \(dt\). All \(d\) such nodes are lost already modulo \(t^2\).

Near any of the other nodes, the subscheme
\[
\mathcal W=V(\sigma_h,\ell)
\]
is smooth over the base: the two relative differentials are independent there because \(h\ne0\). Its central fiber locally equals \(Y\). Consequently
\[
I_{Y/\mathcal X}\mathcal O_{\mathcal W}=(t)
\]
there. Equation (2) therefore vanishes on \(\mathcal W\) modulo \(t^{q+1}\).

The relative conormal section along this smooth local lift has a simple central zero. Solving its two equations successively modulo the powers of \(t\) gives a section over the entire jet. On that section the equation and all relative first derivatives vanish, because the equation already vanishes on the local lift.

Thus every other node is kept scheme-theoretically through order \(q\). Combined with the lower bound, this proves the claimed exact minimum.

## 7. Audit of the manuscript's stated dependencies

The independent proof above also explains why the particular uses of the earlier arguments are legitimate.

- **D-6:** Only the moving-center geometry is needed. Neither the degree-window classification nor its Hilbert-scheme assertions are required.
- **J1–J2:** In rank two the kernel of contraction is exactly
  \[
  K=\det N\otimes M^{-1}=\mathcal O(-m-2,-d).
  \]
  Its \(H^0,H^1\) vanish. Thus the first-order obstruction in \(H^1(N)\simeq\mathbf C\) cannot disappear under contraction. The explicit total normal bundle makes the same fact visible without the obstruction formalism.
- **J6:** The relevant dual line bundle is indeed
  \[
  \omega_Y\otimes K^\vee=\mathcal O(m,d-2).
  \]
  The manuscript's separation argument has the correct degrees. No sparse-divisor asymptotics or monodromy argument is needed.
- **J8:** The chosen ruling is not ample, so the stated general J8 theorem cannot be invoked verbatim. J10 appropriately replaces its positivity hypotheses. The required \(H^1(T_X|_Y(jR))\) vanishing holds for \(j\ge1\), since the potentially negative surface-normal term has degree \(j-2\ge-1\). The explicit calculation
  \[
  N_{C/\mathcal S}(x)\simeq\mathcal O_C^{\oplus2}
  \]
  confirms that a first derivative projecting to \(h\) cannot vanish at \(x\). Its component there is vertical and nonzero in the central normal direction. The rest of the modified construction is therefore justified.

I see no circular appeal to algebraicity, the general-node theorem, or the conjecture under investigation.

## 8. Consequences and suggested clarification

The retained fraction is exactly
\[
1-\frac{d}{2ad^2+2d}
=1-\frac1{2ad+2}\longrightarrow1.
\]

The logical order is: **fix the prescribed positive jet order, then choose the degree sufficiently large, then choose the special equation and its lift.** The construction above even works for \(1\le q\le d-2\). It does not establish a single fixed degree or one compatible equation retaining this many nodes at every order.

The obstruction concerns the prescribed embedded representative, not the Hodge class. Indeed
\[
[Y]=(H-E_1-E_2-E_3)\boxtimes l
\]
in cohomology. The hyperplane class can be represented by the line \(u+v=0\), avoiding all three centers throughout the family, and the exceptional divisors also persist. Since the pairing with their indicated signed combination is nonzero, at least one of these other smooth product surfaces detects \(\alpha\) and lifts. The class itself likewise has a global signed divisor-product expression.

Accordingly this does not contradict J5, variational HC, or rational HC.

**Suggested clarification, not a correctness finding:** replace “among the lifted equations in J8” with “among all lifted equations satisfying the central transversality and smoothness conditions of J8.” This removes any possible reading that the minimum is restricted to equations produced using J8's original sufficiently positive divisor. The explicit conic proof is an optional simplification of the argument, not a repair of a false conclusion.

