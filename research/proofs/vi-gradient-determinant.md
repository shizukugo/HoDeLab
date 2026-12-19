# Rigidity of the maximal extension via first skew-prolongations

LiftAlternative. Let $d\ge6$. The algebraic assertion concerns a degree-$d$ polynomial in exactly $d^2$ independent variables whose **gradient ideal** has the pure grade-four Gorenstein resolution in [M93 §6](../reports/VI_AXIAL_INTEGRATION.md). A mere Betti table of an ideal *containing* the gradient in fewer variables is not this assumption. For the application the quartic must be identically zero on the moving compressed surface branch. No assertion about recognition at a single exceptional point.

**The maximal extension is necessarily the generic determinant, up to linear coordinates and scalar. No reductivity assumption is needed.** Here is a proof completing M93 §6, using [Galaev, Theorem 5.1, Table 4](https://arxiv.org/pdf/0811.2719#page=9) (also [Table 5 here](https://arxiv.org/pdf/1101.0495#page=10)) on irreducible representations with nonzero first skew-prolongation.

### 1. The resolution produces a skew-prolongation

Write $F=\mathcal P,\ N=d^2,\ V=\mathbf C^N,\ H=\operatorname{Stab}_{GL(V)}(F)^\circ,\ \mathfrak h=\operatorname{Lie}H$. Use M93 §6's pure resolution of $T/(\partial F)$. Its coefficient spaces in homological degrees $1,2,3,4$ are naturally
$$
V,\quad \mathfrak h,\quad V^*\otimes L,\quad L,
$$
where $L$ is a one-dimensional $H$-module. Indeed, the pure resolution is equivariant without assuming reductivity: at each stage take the kernel in the degree of its minimal generators. Gorenstein duality identifies the entries of the last differential with a basis of the gradient ideal in degree $d-1$, giving the third identification.

Trivialize $L$ as a vector space. The differentials evaluated at $z\in V$ become
$$
d_2(z)D=Dz,\qquad d_3(z)\beta=\theta(z,\beta),\qquad d_4(z)1=dF_z.
$$
Here $\theta:V\otimes V^*\to\mathfrak h$ is equivariant up to the character of $L$. The complex identities give
$$
\theta(z,\beta)y=-\theta(y,\beta)z,\qquad
\theta(z,dF_z)=0.
$$
Moreover the values of $\theta$ span $\mathfrak h$: otherwise a nonzero constant row annihilates $d_3$, impossible by exactness of the dual resolution at $d_3^*$, since $d_2^*$ is linear.

### 2. A proper irreducible quotient is impossible

Suppose $U\subsetneq V$ is a nonzero maximal invariant subspace. Put $B=V/U$, $\mathfrak g=\operatorname{im}(\mathfrak h\to\mathfrak{gl}(B))$, and write $w=\bar z$. Then $\mathfrak g$ acts irreducibly on $B$.

First,
$$
\operatorname{codim}_B\{w:\mathfrak g w\ne B\}\ge4. \tag{1}
$$
Indeed, $F$ is irreducible because its singular locus has codimension four, and it is not a cone because its gradients are independent. Consequently $dF_z|_U\ne0$ generically both on $F=0$ and off it (a nonzero directional derivative has degree $<d$). By the two orbit statements of M93 §6 this holds everywhere outside $\operatorname{Sing}F$. There $\mathfrak h z=\ker dF_z$ projects onto $B$. This proves (1), and in particular $b=\dim B\ge4$.

Skewness and invariance of $U$ imply that
$$
\Phi(\beta)(\bar z)=\overline{\theta(z,\beta)}
$$
is well-defined in
$$
\mathfrak g^{[1]}=\{T:B\to\mathfrak g:T(x)y=-T(y)x\}.
$$
Its image $A$ is a nonzero $\mathfrak g$-submodule; the character twist does not affect stability. For general $z$,
$$
0\ne T_0=\Phi(dF_z)\in A,\qquad T_0(w)=0. \tag{2}
$$
Nonvanishing follows because $dF_z$ spans $V^*$. Furthermore,
$$
\operatorname{ev}_w(A)\text{ preserves the line }\mathbf C T_0. \tag{3}
$$
Indeed every $\theta(z,\beta)$ fixes $z$ infinitesimally, hence fixes $dF_z$; equivariance of $\Phi$ up to character gives (3).

Now apply Galaev's list to $(\mathfrak g,B)$:

* Symmetric matrices, square matrices, orthogonal standard modules, and even-sized alternating matrices have a hypersurface of non-open orbits. Odd-sized alternating matrices have rank-drop locus of codimension three. Adjoint modules have no open orbit, even with scalars in rank $>1$; rank one has a quadratic boundary. All violate (1).
* Rectangular matrices $B=\operatorname{Hom}(P,Q)$, $\dim Q>\dim P$: the listed prolongation consists of $T_a(x)y=xay-yax$, $a:Q\to P$. Evaluation at an injection $w$ is injective: $wa$ and $aw$ would have to be common scalars, necessarily zero by the unequal sizes. This contradicts (2).
* The conformal symplectic standard representation has prolongation $T_a(x)y=\omega(a,x)y-\omega(a,y)x-\omega(x,y)a$. Evaluation at any nonzero $w$ is injective (take the trace first, then use $w\odot a=0$). Again (2) fails.
* For standard $\mathfrak{sl}(B)$ or $\mathfrak{gl}(B)$, the prolongation is the trace-free module in $B\otimes\Lambda^2B^*$, respectively that module plus the trace summand $B^*$. The trace summand alone has injective evaluation at $w\ne0$; hence (2) forces $A$ to contain the irreducible trace-free summand. Split $B=\mathbf Cw\oplus C$. Then $\operatorname{ev}_w A$ contains $\mathfrak{sl}(C)$: for $S\in\mathfrak{sl}(C)$, take the alternating tensor $T(w,c)=Sc,\ T(C,C)=0$, which is trace-free. By (3), $T_0$ is $\mathfrak{sl}(C)$-invariant. But $T_0(w)=0$ places it in
  $$
\Lambda^2 C^*\otimes(\mathbf Cw\oplus C),
$$
  which has no invariants for $\dim C=b-1\ge3$. Contradiction.

This exhausts the list. Thus $V$ itself is irreducible.

### 3. The determinant follows

The same classification applies directly to $\mathfrak h\subset\mathfrak{gl}(V)$, since $d_3$ gives nonzero first skew-prolongation. Scalar centers are excluded by $F$-invariance. For $N=d^2\ge36$, the dimension condition
$$
\dim\mathfrak h=2N-2
$$
excludes the standard, orthogonal, symmetric-square, alternating-square and adjoint entries. The only possibility is the tensor representation of $\mathfrak{sl}_p\oplus\mathfrak{sl}_q$, with
$$
p^2+q^2-2=2pq-2,
$$
so $p=q=d$. The degree-$d$ invariant is a scalar multiple of the determinant, since invertible matrices with equal determinant form a single orbit.

### Consequences

This proves a purely algebraic recognition theorem: a nonconical homogeneous polynomial in $d^2$ variables with the codimension-four Gorenstein gradient resolution of M93 §6 is a determinant. In particular the symmetry radical vanishes automatically.

Combining with M90–M93, **$Q\equiv0$ throughout the actual compressed marked surface branch is equivalent to a determinantal presentation with marking proportional to the primitive determinantal divisor class**. Indeed restriction of the universal determinant gradients identifies $I_b$ with the cofactor ideal, and its one-dimensional inverse-system line identifies the marking. The converse follows from the universal determinant extension and the determinantal germ calculation. This does not classify exceptional zeros of $Q$ at only one marked pair.
