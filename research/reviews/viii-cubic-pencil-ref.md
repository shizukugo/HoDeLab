# Genus-four cubic pencil: targeted referee verdict

**Pass**, for a movable pencil with class $3h$ and geometrically integral general member of geometric genus four, on the smooth degree-two double plane $\pi:S\to\mathbf P^2$. The fibre assertion is on the resolution of this pencil. Use $R$ for the smooth branch sextic and reserve $B$ for a plane cubic in the pencil. No conclusion that a single multiple fibre contradicts connectedness is needed or justified here.

Write $p:Y\to S$ for successive blowups resolving the moving pencil, using total exceptional classes $e_i$ and positive base multiplicities $m_i$. Adjunction and fibre self-intersection give
$$\sum m_i=6,\qquad \sum m_i^2=18.$$
The partitions are $(4,1,1)$ and $(3,3)$. A point of multiplicity four would have to be proper, since multiplicity cannot increase on passage to a point of the strict transform on a blowup. In the case $(3,3)$ the centres are either distinct proper points or one proper point and a point on its exceptional divisor. We use the general member throughout: an infinitely near base multiplicity is the multiplicity of the general strict transform there.

## Not a pullback pencil

Since $\pi_*\mathcal O_S=\mathcal O\oplus\mathcal O(-3)$, the pencil has a unique member pulled back from a cubic $B$, and its other members have affine form $w=A+tB$, with $A,B$ cubics and $w$ the double-cover coordinate. At any point over the branch, the differential of $w$ is nonzero on the kernel of $d\pi$, unlike any pullback differential, so such members are smooth there. At any proper multiple base point the map $\pi$ is therefore étale and $B$ has plane multiplicity at least the given multiplicity. Four is impossible. Two distinct proper triple base points have distinct plane images: at the same plane point the equation $w=A$ picks just one of the two unramified sheets. A plane cubic of multiplicity three at one point is a binary homogeneous cubic in coordinates centred there, hence a product of three lines through that point counted with multiplicity. Multiplicity three at a second point forces all three lines to coincide with the joining line. If the second point is infinitely near, the first multiplicity of $B$ is exactly three, so subtracting the first base multiplicity leaves its strict transform, without exceptional excess. On the first exceptional line the multiplicity at the prescribed direction equals the multiplicity of the corresponding linear factor of this binary cubic. Again all three factors coincide. Thus $B$ is a scalar multiple of $L^3$.

## Pure pullback pencil

The general plane cubic $C$ is integral because its scheme-theoretic pullback is integral. Off the branch an integral plane cubic has multiplicity at most two. At a point of $R$ a smooth plane curve pulls back with multiplicity at most two, since even in the tangent case the local expansion has a nonzero $w^2$ term. Any proper multiplicity at least three thus lies over a singularity of $C$ on $R$. Multiplicity four is impossible: the tangent line to $R$ there pulls back with multiplicity two and has no common component with $\pi^*C$, whereas the total intersection number $h\cdot3h=6$ is smaller than $2\cdot4$. Two distinct proper triple points are impossible because an integral cubic has at most one singular point, and a branch point has just one preimage.

For an infinitely near triple over a triple, use analytic plane coordinates $(x,y)$ with the tangent to $R$ equal to $y=0$, and write $y=w^2+b(x)$ with $b(x)=O(x^2)$ after absorbing a unit into $w$. The plane singularity has multiplicity two. If its tangent cone is not divisible by $y$, the pullback has a nonzero $x^2$ term and cannot have multiplicity three. Otherwise:

* At a node, the transverse branch pulls back to a smooth branch with tangent $x=0$. The other branch pulls back with quadratic tangent cone having a nonzero $w^2$ coefficient. Thus these two tangent cones have no common direction. At any point on the first exceptional curve at most one strict transform passes, of multiplicity at most two, so no triple persists.
* For the repeated tangent $y=0$, the affine cubic begins $y^2-cx^3$ with $c\ne0$ and its remaining cubic terms are divisible by $y$. Indeed otherwise the plane cubic would contain $y=0$. The pullback has initial ordinary term $-cx^3$, hence the only possible direction is $x=0$. Substituting $x=wX$ and dividing by $w^3$ gives $-cX^3+w\,U(X,w)$ with $U(0,0)=1$, since the $y^2$ term supplies the pure $w^4$ before division. The strict transform is smooth there. This argument does not need a singularity-classification label.

Thus the pure pullback case cannot occur.

## Fibre multiplicity

The surviving case is $(3,3)$ with special member $3\pi^*L$. If $E_i^{\mathrm{tot}}$ are the actual total transforms on $Y$ of the exceptional divisors when created, the special fibre of the resolved pencil is the **divisor**
$$3p^*\pi^*L-3E_1^{\mathrm{tot}}-3E_2^{\mathrm{tot}}.$$
This equality follows by subtracting the common base multiplicity at each blowup from every member. It remains correct for infinitely near points and includes any exceptional excess. It is effective and all its coefficients are divisible by three. It is stronger than divisibility in the Picard group. No assertion about other pencil classes, or pencils with an unremoved fixed part, follows.
