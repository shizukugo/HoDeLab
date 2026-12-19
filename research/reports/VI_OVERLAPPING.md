# M82 · Overlapping dihedral transfers and the entire sextic sign projector

Group-algebra construction by SignChow. Write $B_m$ for the summands of [M64](VI_DIHEDRAL.md). The group-algebra and cycle assertions in §3.1–2 apply to every smooth input of the displayed system. Stabilizer and dimension refinements are separate. Neither the family nor the union of its coordinate translates exhausts the space of sign-invariant sextics.

## 3. A full equal-weight sign projector from overlapping dihedral transfers

This is the most useful positive result.

Use three binary coordinate blocks
$$
U=(x_1,x_2),\quad V=(x_3,x_4),\quad W=(x_5,x_6).
$$
Let $a,b,c$ negate the blocks $U,V,W$ respectively. They commute and $abc=1$ projectively. In particular $a$ is the original $(2,4)$ sign.

Write
$$
s_i=x_{2i-1}^2+x_{2i}^2,\qquad
 u_i=x_{2i-1}^2-x_{2i}^2.
$$
Consider every smooth member of
$$
\boxed{
 F=H_3(s_1,s_2,s_3)
   +\sum_{i=1}^3 u_i^2 L_i(s_1,s_2,s_3)
   +\rho u_1u_2u_3
   +\kappa x_1x_2x_3x_4x_5x_6 .
 }                                                        \tag{3}
$$
Here the cubic and three linear forms are arbitrary. The coefficients $\rho,\kappa$ need not vanish.

The invariant group contains:

* every even coordinate sign change;
* the three simultaneous pair swaps $(12)(34)$, $(12)(56)$, $(34)(56)$.

Conversely (3) is the full invariant linear system for these generators. Indeed even sign changes permit only all-even exponents or the single all-odd degree-six product. On the even part, simultaneous swaps require the three exponents of the $u_i$'s to have common parity. This gives exactly (3).

### 3.1. The group-algebra identity

First use blocks $U,V$. Let $r$ rotate each of them by $90^\circ$ and fix $W$:
$$
r(x_1,x_2,x_3,x_4)=
 (x_2,-x_1,x_4,-x_3).
$$
Put $r'=ar$; it rotates the two blocks in opposite directions. Both preserve $F$, and
$$
r^2=(r')^2=ab=c
$$
projectively.

Let $s$ negate coordinates $1,3$, so $as$ negates coordinates $2,3$. Each of $s,as$ conjugates each of $r,r'$ to its inverse, and each is a determinant-one two-coordinate sign. Every pair
$$
(r,s),\ (r,as),\ (r',s),\ (r',as)
$$
is exactly an M64 order-four dihedral representation after diagonalizing the two rotation planes. The rotation has two eigenvalues $i$, two eigenvalues $-i$, and two fixed coordinates; the reflection exchanges the two eigenspaces.

Write
$$
R_r=\tfrac14(1+r+r^2+r^3),\qquad
 e_{r,s}=\tfrac12(1-s)R_r,\qquad
 P_a=\tfrac12(1-a).
$$
Let $T_{UV}$ be the sum of these four M64 projectors. Then, as an identity in the rational group algebra,
$$
T_{UV}P_a=P_a\,\frac{1+c}{2}.                          \tag{4}
$$
Indeed, $a$ commutes with the rotation averages and the two reflections. The sum of the two reflection factors, multiplied by $P_a$, is $P_a$. Also
$$
R_r+R_{r'}=\tfrac14[2+(1+a)r](1+c),
$$
which gives (4).

Repeat with blocks $U,W$, obtaining four more projectors and
$$
T_{UW}P_a=P_a\,\frac{1+b}{2}.
$$
On the negative $a$-part, $b=-c$ because $abc=1$. Therefore for
$$
T=T_{UV}+T_{UW}
$$
we have the exact identities
$$
\boxed{TP_a=P_aT=P_a,\qquad P_a=TP_aT.}              \tag{5}
$$

### 3.2. Geometric conclusion

Each summand of $T$ is supported in rational Chow on the square of a proper divisor by M64. Let $E$ be their union. Equation (5), interpreted by composition of graph correspondences, gives
$$
\boxed{\quad
 \tfrac12(\Delta_X-\Gamma_a)
 \ \text{is rationally equivalent to a cycle on }E\times E .
 \quad}
$$

Thus the **whole** $1,248$-dimensional negative primitive space, with Hodge numbers $(0,200,848,200,0)$, is geometrically supported. In particular
$$
[p]=[ap]\quad\text{in }CH_0(X)_{\mathbf Q}
$$
over algebraically closed extensions including the geometric generic point, and every rational anti-invariant Hodge vector is algebraic.

All three block signs enjoy this conclusion by the same construction.

For cohomological support one may take the union of the eight M72 order-four supports, so the explicit sufficient twist is
$$
8\cdot93{,}343=746{,}744.
$$
The use of (5) avoids needing a union of all translates of each supporting divisor.

This is not merely another supported subcharacter. The whole sign projector has been assembled out of smaller, incompatible rotation averages.

### 3.3. Generic stabilizer and size of the family

There are $10+9+1+1=21$ invariant coefficients. At Fermat the invariant Jacobian directions are the three individual pair scalings, giving invariant deformation dimension 18. Equivalently the centralizer of the even sign subgroup is diagonal, and commuting with the simultaneous pair swaps forces one scalar per pair.

The generic automorphism group is exactly the indicated group, so generically **all automorphisms preserve the volume**. To prove this, use the M58 compactness and differentiated stabilizer incidence argument. At Fermat any limiting additional stabilizer is monomial, and must act by the same equation scalar on all invariant tangent classes. The capped terms of $s_i^3$ fix each unordered coordinate pair. The mixed $s_i^2s_j$ and their within-block ratios give a common value for all six squared coordinate scalars. After projective normalization they are signs. The product $x_1\cdots x_6$ forces an even total sign change; $u_1u_2u_3$ forces an even number of within-pair swaps. These are precisely the persistent automorphisms. No additional one can converge to such a stabilizer by finiteness and the local exclusion of nonidentity elements tending to the identity.

In particular this construction does not secretly rely on generic volume-negating reflections.

### 3.4. Nonvacuous positive markings in the same family

Take the plane
$$
\Pi:\quad x_1=i x_3,\quad x_2=i x_5,\quad x_4=i x_6 .
$$
It lies on Fermat. The subspace of (3) containing $\Pi$ has vector-space dimension 11, hence projective dimension 10, and still generically has exactly the preceding volume-preserving stabilizer.

Here is the restriction computation. Put $A=x_3^2,\ B=x_5^2,\ C=x_6^2$ on the plane. The $s_i$ satisfy $s_1+s_2+s_3=0$. Use $s_2,s_3,C$ as independent linear coordinates. Then
$$
u_1=-s_2+s_3-2C,\quad u_2=s_2+2C,\quad
 u_3=s_3-2C .
$$
The restricted cubic $H$ supplies all cubic constant terms in $C$; the three $u_i^2L_i$ supply all coefficients of $C$ and $C^2$. For example, after the linear sum of the $L_i$'s has prescribed the $C^2$ coefficient, its kernel supplies the $C$ coefficient using the independent linear factors $s_3,s_2+s_3$. The triple product supplies the $C^3$ coefficient. This spans all ten ternary cubics. The $C^3$ coefficients of $u_1u_2u_3,x_1\cdots x_6$ are respectively $8,i$, so one can cancel them with both $\rho,\kappa\ne0$ and use the other terms to cancel the remainder.

For the stabilizer argument on this smaller family use the tangent polynomials
$$
(s_1+s_2+s_3)(s_i^2-u_i^2)
 =4(s_1+s_2+s_3)x_{2i-1}^2x_{2i}^2.
$$
They vanish on $\Pi$ and survive in the Fermat ring. Their common monomial factors identify each pair and their coefficients force the squared scalars to agree. The preceding tangent polynomial with both product coefficients nonzero finishes the sign and swap test. The intersection of the three invariant pair-scaling Jacobian directions with this smaller family is just the equation scalar, giving the claimed 10 moduli directions.

Finally $\Pi$ and $a\Pi$ meet at a single transverse point. Each plane on a smooth sextic has self-intersection 21, so
$$
\bigl([\Pi]-[a\Pi]\bigr)^2=40.
$$
This gives a genuine anti-marking. The transfer controls all other anti Hodge vectors too, without requiring any plane presentation for them.

The additional symmetry means one should not expect primitive Hodge rank one for this last subfamily: the group orbit of the anti-character generally involves several distinct sign characters.

## Relation to detectors

The numerical twist in §3.2 is a valid starting bound; [the subsequently reviewed conic argument](../reviews/phase6-effective.md) improves it to $8\cdot1488=11904$. It is a sufficient twist for cohomological support of the entire sign part on this family, not a degree bound for the representing surfaces.
