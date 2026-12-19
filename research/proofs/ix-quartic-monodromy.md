# IX.116 · Full original-base symplectic monodromy with both compact-type curves fixed

## 1. The result

Keep **any** data and successful choices of interpolation in [IX.115 §§1–2](ix-quartic-inverse.md), including the relative scale. In particular $B=b_4=x^2q_2(x,y)$ with the two roots of $q_2$ simple and distinct from $x=0$, $V$ nonzero at all three directions, $W(0,1)=0$, $T_0(0,1)\ne0$. Allow just the six coefficients of $A_2$ in $T=T_0+x A_2$ to move. On a nonempty Zariski open of these coefficients the monodromy of the **individual pencil** on $H^1$ of its smooth genus-six fibres has Zariski closure $\mathrm{Sp}_{12}$. In particular its geometric generic Jacobian has endomorphism ring $\mathbf Z$, even allowing finite base change. This holds with the positioned cubic action of IX.115 on the specified limiting fibre for *every* totally real cubic. It does not assert full monodromy at every extension of the two curves.

The essential issue is that monodromy with the surface varying is not by itself monodromy of one pencil. We first use the six-dimensional variation at fixed pencil coordinate and then a transverse moving node to pass to the normal subgroup.

## 2. A rational surface model

Let $l=1/t$, $M=z-lx$, $N=2z^2B+zV+W$. On the member $M(w-T)=B$ eliminate $w$. The resulting plane **octic** is
\[
                 G=N M^2-2T B M-B^2=0.                              \tag{1}
\]
Away from $M=0$ the elimination is reversible. For finite general $l$ take the blowup $Z_l$ of the plane at
\[
         P=(0:0:1),\quad Q=(0:1:0),\quad R_i=\{M=0,\ q_{2,i}=0\},\ i=1,2,
\]
where $q_{2,i}$ are the two linear factors. Require $N(R_i)\ne0$, excluding only finitely many $l$ since on those directions $N=zV+W$. Subtract the fixed multiplicities $5,3,2,2$ respectively. The variable part of (1) is $-2xBM A_2$. The arithmetic genus of the transformed divisor is $21-10-3-1-1=6$.

Here are the boundary checks for this affine system, including possible singular members. Write $D_l=(xBM=0)$ in the plane.

* At $P$ the degree-four terms cancel. The degree-five form on the exceptional line is $V$ plus a multiple of $B$ by a linear form, varying by $-2xB A_2(P)$. At every zero of $xB$ the fixed value is nonzero. Thus the restrictions are a base-point-free pencil after including the variable direction at infinity, with a nonconstant ratio.
* At $Q$ use $y=1$ and $B=\beta x^2+\cdots$, $\beta\ne0$. The degree-three form is $M(N_1M-2T(Q)\beta x^2)$ with $N_1=vz+W_x(0,1)x$. The direction $M=0$ is always simple and all other roots have $xM\ne0$. In particular no member is singular there at the fixed direction. Away from that direction the variable term after subtracting the triple has a simple exceptional factor, with normal derivative a nonzero multiple of $A_2(Q)$ when $xM\ne0$ in direction coordinates. Repeated roots of the fixed quadratic, if any, therefore give at most one affine hyperplane of singular parameters per root. **Exclude** the corresponding exceptional $l$ in advance: the discriminant of $N_1M-2T(Q)\beta x^2$ in $M/x$ is $(v l+W_x(0,1))^2+8v T(Q)\beta$, not identically zero. Then every member is smooth along this exceptional line.
* At each $R_i$, $B,M$ are local coordinates. The degree-two form is $N(R_i) M^2-2T(R_i)BM-B^2$, with variable part a nonzero multiple of $BM A_2(R_i)$. Again the fixed and variable forms have no common root and have nonconstant ratio.
* On the strict transforms of $D_l$ outside the exceptional divisors, $M=0$ gives nothing, $x=0$ gives nothing by $N|_{x=0}=v z y^5$, and each remaining direction $B=0$ has one simple fixed point from $zV+W=0$, different from $R_i$. The restriction along that line has simple zero, so the curve is smooth there for all coefficients.

For the exceptional lines above $P,R_i$, multiple roots require one of finitely many values of $A_2$ at the blown-up point, by separability of the indicated nonconstant ratios. At each candidate root the derivative normal to the exceptional line is freely variable after fixing that value: it uses the directional first derivative of $A_2$ with nonzero multiplier. Hence singularity on these lines costs at least two conditions. In particular no extra discriminant hypersurface has been lost at infinity or at the eliminated denominator.

## 3. Horizontal monodromy

On $U=\mathbf P^2-D_l$ divide by $2xBM$ and set $x=1$. Equation (1) prescribes the value of an arbitrary affine quadratic $A_2$ as a fixed regular function. Its singular incidence over $U$ is an affine bundle of relative dimension three, by prescription of value and first derivatives. The Hessian is free. Thus the main discriminant is an irreducible hypersurface with generic singularity a single ordinary node: at a Morse critical point the normal is evaluation of the varying quadratic, and different points give independent normals. Non-Morse points in the incidence and the boundary singularities of §2 have images of codimension at least two. All statements are for the full coefficient affine space; no assumption on Picard number is used in this calculation.

For clarity the general smooth transformed divisor is connected. The family over the smooth locus is proper; its restriction to $U$ has irreducible total space and no whole component of a general member lies over the boundary. A direct geometric connectedness argument is as follows. The divisor class is nef since the system has no fixed curve, and has square $64-25-9-4-4=22>0$. A decomposition into disjoint nonempty effective divisors would give two nonnegative squares by nefness, one positive. The Hodge index theorem excludes this. Thus the general genus is six. For smooth K3 parameters this gives the same smooth projective curve as the normalized pencil member by (1) and birationality; one may always shrink to their common open.

There is no invariant $H^1$. Indeed, over $U$ the total space of (1) over all coefficients is $U\times\mathbf A^5$ by solving for the constant term. Its smooth projective models are rational. Apply global invariant cycles to a smooth compactification resolving the total space, unchanged over the smooth-family open. The dominating component has zero $H^1$ by rationality, and it contains the entire smooth family over a dense open by connectedness. Removing further algebraic subsets of the smooth base does not decrease its monodromy image since loops can avoid them.

Meridians of the main discriminant normally generate the complement group (the other bad loci have codimension at least two) and are conjugate. Picard–Lefschetz therefore gives one orbit of transvections; it cannot consist of identities since the invariant part is zero. The vanishing vectors span by the same invariant calculation. Their nonorthogonality graph is connected: each transvection preserves the component of its own vector and fixes all vectors in other components, while the group they generate acts transitively on the lines. Consequently the connected closure is the full symplectic group. Explicitly its Lie algebra contains the squares of the vectors in the identification $\mathfrak{sp}(V)=\operatorname{Sym}^2 V$. Brackets yield the mixed products along edges; inductively bracketing a known product with the next square along a shortest path yields the product of the endpoints. These span the entire Lie algebra.

## 4. Passing to the original pencil

Over the open line of $l$ used above the four blowup points are disjoint sections, so the construction works relatively. The main discriminant over this line is irreducible by the same incidence. At an interior node the derivative of (1) in $l$ is
\[
                -2x(NM-TB)=-x(NM+B^2/M).
\]
It is generically nonzero on the incidence: the point is free in $U$, and $NM^2+B^2$ is not identically zero, as one sees on $M=0$. Thus a general such node is transverse in the $l$ direction. The discriminant projects dominantly and generically finitely to the six-space of coefficients, by local implicit solution for $l$ and the dimension count. In particular for general coefficients an ordinary nonseparating node occurs in the individual pencil. More precisely the corresponding small meridian in the line is a meridian of the main horizontal discriminant in the total base. Its transvection is nontrivial by §3 and conjugacy in the smooth part of that irreducible discriminant.

Shrink the coefficient space to a nonempty Zariski open over which the missing values in $\mathbf P^1_l$ are a finite étale set. One can include the fixed exclusions, infinity and all other bad parameters for agreement of the two families, taking the reduced horizontal divisor and removing vertical and lower-dimensional images first. Over this open the smooth parameter space is topologically a bundle of punctured spheres by local motion of the distinct punctures. Its monodromy still has full symplectic closure by §3, since we have only passed to a dense open in the joint smooth base. The image from one punctured sphere is normal by the homotopy sequence, so its Zariski closure is normal in $\mathrm{Sp}_{12}$. It contains the nonidentity transvection just found. Its Lie algebra is therefore a nonzero ideal of the simple Lie algebra $\mathfrak{sp}_{12}$, proving full closure. The same holds in every fibre over this connected open. Removing artificial punctures does not invalidate the conclusion, since the smaller open already gives full closure on the actual curves.

An endomorphism over the algebraic closure of the function field spreads over a finite cover of an open and centralizes the resulting finite-index monodromy. The latter is still Zariski dense since the symplectic group is connected. The commutant on the rational standard module is scalar, the action on first cohomology is faithful, and a scalar preserving integral homology is an integer. Thus even the geometric generic endomorphism ring is $\mathbf Z$. Together with [IX.115 §2](ix-quartic-inverse.md) this gives very general Picard-one examples with that conclusion **inside every fixed boundary family just constructed**.

This is an open statement in the extension parameters, not uniform exclusion of the strata where critical values coalesce. It is stronger than a first-order obstruction to one action: for a general extension no other isogeny decomposition appears even after finite base change.
