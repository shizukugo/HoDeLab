# IX.106 · A surface return for the ordered ruling, and an inverse to fibre cup on its image

Work over the complex numbers with rational cohomology. All projectors and inverse identities below are **on cohomology**. Algebraic means induced by a cycle with rational coefficients, not necessarily an idempotent modulo rational equivalence.

## 1. Result and scope

Let
\[
 n\in\{7,9,11\},\quad \theta=\zeta_n+\zeta_n^{-1},\quad E=\mathbb Q(\theta),\quad d=[E:\mathbb Q].
\]
Label the active embedding by \(\tau(\theta)=2\cos(2\pi/n)\); one can relabel by a field automorphism. Let \(B/E\) be split there and at every finite place, ramified at the other real places. Use the norm space
\[
 M=B,\qquad (x,y)=\operatorname{Tr}_{E/\mathbb Q}[-b\operatorname{trd}(x\bar y)],\qquad b\in E^\times\text{ totally positive}.
\]
Here the bar on \(B\) is quaternion conjugation. Use the bidisk periods \((z,1)^t(1,-w)\) at the active place. Suppose \(S_i\) are projective K3 realizations of \(M_i=M(z_i,w)\) in \(H^2(S_i)\) with divisorial orthogonal complement. This does **not** require \(M_i=T(S_i)\) at a special period. Write \(X=S_1\times S_2\) and let
\[
 U_{12}=(M_1\otimes_{\mathbb Q}M_2)^{\operatorname{Res}_{E/\mathbb Q}\mathrm{SL}_1(B)_{\rm right}} .
\]
The same right element acts on both slots. In a split description \(M_{i,\rho}=A_{i,\rho}\otimes C_\rho^*\) the answer at an embedding \(\rho:E\to\mathbb C\) is \(A_{1,\rho}\otimes A_{2,\rho}\otimes\bigwedge^2 C_\rho^*\); there are no unequal-embedding terms. In the self case its alternating part is the ordered ruling \(W_z\) of rank \(3d\), with split factors \(\operatorname{Sym}^2 A_\rho\otimes\bigwedge^2 C_\rho^*\). Alternating here uses the actual interchange of the two degree-two slots.

**Surface return.** For every such pair there is a product of smooth curves \(R\) and an algebraic map
\[
 G_X:H^2(R)(-1)\longrightarrow H^4(X)
\]
with image **exactly** \(U_{12}\). For the self pair one can instead take image exactly \(W_z\). In both cases the cup-orthogonal projector onto this image is algebraic. In particular this gives niveau one, not merely support in codimension one. The curves can be kept fixed as the common parameter \(w\) varies locally, and the cohomological map can be made flat.

**Fivefold return.** In the ordered family of the question, over its smooth open, let \(j:F\hookrightarrow Y\) be a fibre in a smooth projective fivefold model. Write \(W\subset H^4(F)\) for the transported copy of either of the preceding images and \(P\) for its orthogonal projector. There are algebraic correspondences
\[
 J:H^4(F)\to H^4(Y),\qquad K:H^6(Y)\to H^4(Y),
 \qquad j^*J=P,\quad J=JP,\quad K=JJ^t.
\]
In particular cup with the fibre class and \(K\) are mutually inverse between \(J(W)\) and \(j_*W\). The precise family hypotheses for this assertion are in §7. Neither rational connectedness of \(Y\) nor a Lefschetz standard conjecture for a divisor in \(Y\) is needed.

The essential input is specific to these three norm spaces: in a two-curve chart, contraction on the *common curve* separates the two ordered rulings. The construction of the Dickson surfaces and sextic curves is drawn from [van Geemen–Schütt, §§4–5](https://arxiv.org/pdf/2310.05196), [rStation 65, §2](https://rstation.ai/problems/hodge_conjecture/papers/65) and [106, Theorem 1 and §6](https://rstation.ai/problems/hodge_conjecture/papers/106); compare also the type computations in [111, §§3, 5–6](https://rstation.ai/problems/hodge_conjecture/papers/111) and the half-slot pairings in [165, Table 1 and §§3, 6](https://rstation.ai/problems/hodge_conjecture/papers/165). The rStation manuscripts are preprints. The argument below derives the rational type and the return rather than invoking a Hodge-conjecture assertion from those manuscripts. In particular the match is not inferred from the dimension of the period domain or just from the real signatures.

## 2. Curve pieces and their quaternion algebra

Put \(L=E(\sqrt{-3})\) and use a bar on \(L\) for complex conjugation. Let \(C_t\), for \(t\notin\{0,1,\infty\}\), be the smooth projective model of
\[
 v^6=x^n+tx^{-n}-(1+t).
\]
Choose \(a_t^n=t\) on a cover of the parameter line. Use the automorphisms
\[
 R_t:x\mapsto\zeta_n x,\quad D_t:v\mapsto\zeta_6 v,\quad J_t:x\mapsto a_t/x
\]
with the other coordinate fixed. On \(H^1(C_t)\) take the primitive-order parts for \(R_t^*,D_t^*\) and the \(+1\) part for \(J_t^*\); call the projector \(p_t\) and its image \(P_t\). These are rational algebraic projectors: the primitive-order idempotents are rational sums in the cyclic group algebras, and the first one commutes with inversion. The degree-one Künneth projector uses a point on the curve. The operators \(R_t^*+(R_t^{-1})^*\) and \(D_t^*\) give the \(E\)- and sixth-root actions on \(P_t\). Their cup adjoints are their respective complex conjugates.

For clarity the holomorphic eigenforms before the \(J_t\)-projection are
\[
 e_{m,j}=x^{m-1}dx/v^j,\qquad 1\le j\le5,\quad |6m|<nj.
\]
Indeed a rational coefficient of \(dx/v^j\) cannot have poles at finite nonzero \(x\), including at the simple branch zeros where the order of \(dx/v^j\) is \(5-j\). At zero and infinity the orders for the displayed monomial are \((nj\pm6m)/\gcd(n,6)-1\). The invariant part for \(D_t\) comes from a projective line. Also \(J_t^*e_{m,j}=-a_t^m e_{-m,j}\). Keep \((m,n)=1\), \(j=1,5\), and count positive \(m\) after the involution. At the embedding indexed by \(c\) modulo sign, \(1\le c<n/2\), \((c,n)=1\), the active \(c=1\) has just \(m=1\) for each of \(j=1,5\); every other \(c\) has none for \(j=1\) and both \(c,n-c\) for \(j=5\). Thus \(\dim_L P_t=2\); the two active \(L\)-embeddings each have a holomorphic line, and the inactive pairs have Hodge multiplicities \((2,0),(0,2)\).

The curve cup pairing \(\psi_t\) is nondegenerate on \(P_t\), since the projector is self-adjoint. Write it by trace duality as
\[
 \psi_t(av,w)=\operatorname{Tr}_{L/\mathbb Q}(a\delta h_t(v,w)),\quad a\in L,\quad \delta=\sqrt{-3},
\]
where \(h_t\) is Hermitian, linear in the first argument. The adjoint property of \(L\) and alternation give this formula, and the Hodge–Riemann signs on the curve give signature \((1,1)\) at the active place and definite forms elsewhere. Define
\[
 Q_t=\{T\in\operatorname{End}_L P_t:T^{\dagger_{h_t}}=\operatorname{adj}(T)\},\quad \operatorname{adj}(T)=\operatorname{tr}(T)1-T.
\]
This is a quaternion algebra over \(E\): the two anti-involutions commute, their composite is a semilinear descent involution, and scalar extension to \(L\) recovers the full matrix algebra. Norm one is precisely the special unitary group. At definite real places norm-one elements have trace of absolute value at most two.

### A trace computation fixing the finite places

We compute \(Q_t\) directly. On the original punctured \(t\)-line use the simultaneous character \((R_t^*,D_t^*)=(\zeta_n,\zeta_6^{-1})\) in the full curve cohomology. After passage to the \(a_t\)-cover this is identified by projection with one active component of \(P_t\): the involution interchanges the two opposite rotation characters. The map \(s=x^n\) presents the curve as the abelian cover given by \(x^n=s,\ v^6=(s-1)(s-t)/s\); the deck factors are independent since the second cover has full inertia at \(1\). The rank-one character system on the four-punctured sphere has local multipliers, up to simultaneous inversion,
\[
 \zeta_n\zeta_6,\quad \zeta_n^{-1}\zeta_6,\quad \zeta_6^{-1},\quad \zeta_6^{-1}
 \quad\text{at }0,\infty,1,t.
\]
They are all nontrivial, so filling the punctures upstairs adds no such character to cohomology.

When \(t\) circles one of the other points the pure braid is a twist around the separating circle enclosing that pair. Its eigenvalue ratio on the two-dimensional cohomology is the product of the enclosed multipliers, up to inversion. Here is a way to see the ratio without a choice of linear lift. The multiplier on the circle is nontrivial in each of the three cases, so its cohomology with these coefficients vanishes. Cutting there gives the direct sum of the two pants cohomologies, each of dimension one by Euler characteristic. Represent the twist by the identity off a collar. The two scalar lifts on the complementary regions differ by transport once around the circle, as is seen on an arc crossing the collar. A common scalar on both sides is immaterial. Thus the ratios at \(0,1,\infty\) are respectively \(\zeta_n^{\pm1},\zeta_3^{\pm1},\zeta_n^{\pm1}\).

Choose determinant-one lifts \(A,G\) of the projective monodromies at \(0,1\), with traces \(c=2\cos(\pi/n),1\). The product has trace \(\pm c\) by the relation with infinity. Both the loop at \(1\) and its conjugate by the loop at \(0\) lift to closed loops on the \(a_t\)-cover. Consequently \(G,H=AGA^{-1}\) are active realizations of elements of \(Q_t^1(E)\). In detail, on the cover the actual matrices are \(L\)-linear unitary; for each such matrix \(T\) the ratio of order three gives \((\operatorname{tr}T)^2=\det T\) and \((\operatorname{tr}T)\overline{\operatorname{tr}T}=1\), as one checks at the faithful active embedding. Dividing by its trace gives the unique determinant-one lift of trace one. No lift of \(A\) over \(E\) is required.

The two-by-two trace identity \(\operatorname{tr}[G,A]=x^2+y^2+z^2-xyz-2\), with \(x=\operatorname{tr}A,y=\operatorname{tr}G,z=\operatorname{tr}(AG)\), follows by substituting \(T^{-1}=\operatorname{tr}(T)1-T\). It gives
\[
 T_0=\operatorname{tr}(GH)=1-\operatorname{tr}[G,A]=2-c^2\quad\text{or}\quad 2-3c^2,\qquad c^2=2+\theta
\]
at the active embedding. The latter option is impossible: at the compact embedding \(\theta\mapsto2\cos(4\pi/n)\), \(2+2\cos(4\pi/n)>4/3\), and the trace would be less than \(-2\). Hence \(T_0=-\theta\). Set \(i=2G-1\), \(j=iH-Hi\). Then
\[
 i^2=-3,\quad ij=-ji,\qquad j^2=(2T_0-1)^2-9=4(\theta+2)(\theta-1).
\]
For example \(j=i(2H-1)-(2T_0-1)1\), which gives the square by Cayley–Hamilton. Since \(\theta+2\) is a square in \(E\) for odd \(n\), these generators give
\[
                       Q_t\simeq(-3,\theta-1)_E\simeq B.                 \tag{1}
\]
Indeed \(\theta-1\) is positive only at the active embedding and is a unit: the respective minimal polynomials \(X^3+X^2-2X-1, X^3-3X+1, X^5+X^4-4X^3-3X^2+3X+1\) take value \(-1\) at \(1\). Away from \(3\), adjoining \(\zeta_3\) is split or unramified, so this unit is a local norm, including at dyadic places. There is a unique place over \(3\): for \(7,11\) the order of \(3\) modulo sign is respectively \(3,5\), and for \(9\) it is total ramification. The number of real ramified places is even, so reciprocity excludes this last finite place. For parity, classification and the norm theorem used below, see [Voight, *Quaternion Algebras*, Main Theorems 14.6.1 and 14.7.4](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_14).

This also proves that each active holomorphic line varies nontrivially on every analytic parameter disk. Otherwise its continuation on the universal cover would be constant, yielding a monodromy-invariant line. The two normalized matrices just used generate the full complex matrix algebra by (1), and the same holds for the conjugate embedding. In particular the active line maps have open image locally, and after shrinking away from critical points they are local coordinates.

## 3. A two-curve chart, including the two nonzero components

Fix independent parameters \(t,u\) and compatible roots \(a_t,a_u\). Take \(c_0^2=a_t/a_u\), \(d_0^6=(1-t)/(1-u)\), and \(D_n(r+r^{-1})=r^n+r^{-n}\). Consider the relatively minimal elliptic surface \(S(t,u)\) given by
\[
 Y_0^2=X_0^3-3X_0+h(q),\qquad
 h(q)=\frac{4u c_0^n D_n(q)-2(1+t)(1+u)}{(1-t)(1-u)}.
\]
This is a K3 surface: the Weierstrass fundamental line bundle on \(\mathbb P^1\) is \(\mathcal O(2)\); the coefficients are minimal at finite places by the constant \(-3\), and at infinity have orders \(8,12-n\) with \(12-n<6\). The elliptic surface canonical bundle formula gives trivial canonical bundle and \(R^1 f_*\mathcal O=\mathcal O(-2)\) gives irregularity zero (compare [van Geemen–Schütt, §4.5](https://arxiv.org/pdf/2310.05196#page=12)). We need only a nonempty product of analytic disks in a good algebraic open, where the smooth models, graphs and chosen roots vary. One can take the smooth projective resolution over the generic parameter field and spread it and the rational map below over a smaller open, after a finite extension if necessary, then choose local branches.

On \(C_t\times C_u\) put \(A=x_1/x_2\), \(y=v_1/v_2\), \(s=y/d_0\), and
\[
 w_0=2(y^6-A^n)x_2^n+(1+t)-(1+u)y^6,\quad q=A/c_0+c_0/A.
\]
The quadratic in \(x_2^n\) has coefficients \(y^6-A^n,(1+t)-(1+u)y^6,uy^6-tA^{-n}\). Its discriminant gives \((w_0/(1-t))^2=s^{12}+h(q)s^6+1\). Thus \(X_0=s^2+s^{-2}\), \(Y_0=w_0/((1-t)s^3)\) give a rational map to \(S(t,u)\). Using
\[
 dA\wedge dy/w_0=-n\,dx_1\wedge dx_2/(6x_2^2v_1^5v_2)
\]
shows that the pullback of \(dq\wedge dX_0/Y_0\) is a nonzero scalar times
\[
 (x_2^{-2}-c_0^2x_1^{-2})
 \left(\frac{d_0^{-4}}{v_1v_2^5}-\frac1{v_1^5v_2}\right)dx_1\wedge dx_2.
\]
In particular the map is dominant. Use graph pullback, then **rotate the first slot by** \(R_t^*\), then apply \(p_t\otimes p_u\), and finally take the opposite-embedding summand
\[
 N=P_t\otimes_L\overline{P_u}\ \subset\ P_t\otimes_{\mathbb Q} P_u.
\]
Here \(\overline{P_u}\) means the conjugate scalar action. Throughout, balanced tensor products are put inside rational tensor products by the separability idempotent: for equal embeddings it is \(\sum e_k\otimes e_k^\vee\) for trace-dual bases of the field, and for opposite embeddings conjugate the second slot. These idempotents are algebraic whenever the field actions are. If \(a_{t,j}=p_t e_{1,j}\), the resulting period is proportional to
\[
 d_0^{-4} a_{t,1}\otimes a_{u,5}-a_{t,5}\otimes a_{u,1}.              \tag{2}
\]
In fact \(p_t e_{-1,j}=-a_t^{-1}a_{t,j}\), so the rotation contributes the common factor \((\zeta_n^{-1}-\zeta_n)/a_u\) instead of zero. The two terms in (2) are nonzero and belong to the two different active \(L\)-components.

### The full flat rank-\(4d\) piece, not just the very general transcendental lattice

On a simply connected product chart mark the cohomologies. Take \(V\) to be orthogonal to the rational classes in \(H^2(S(t,u))\) that are of type \((1,1)\) throughout the chart. These persistent classes include a positive polarization; their span is nondegenerate by the index theorem. The projector to \(V\) is algebraic at every point by the divisor intersection matrix, the Lefschetz \((1,1)\) theorem and the surface degree-two projector. At a very general point \(V=T(S(t,u))\), by omitting the countably many proper period hyperplane sections. There it is simple: a proper Hodge summand without a \((2,0)\) part would be divisorial, and a summand containing the period has a complement of that kind.

Write \(i:V\to N\) for the flat algebraic map just constructed. It is injective by simplicity and (2) at a very general point, hence everywhere by flatness. There, multiplication by \(\theta\) on the first curve sends \(i(V)\) to another simple Hodge subspace meeting it on the period line. The two rational subspaces therefore coincide. This gives a flat \(E\)-action on \(V\). It is algebraic: on these subspaces the ordinary surface cup transposes suffice. Indeed \(V\) and \(H^1(C_t)\otimes H^1(C_u)\) carry the primitive weight-two signs for the surface pairings. The first assertion uses the positive persistent divisor, the second a product polarization. The restriction to a Hodge subspace is nondegenerate, by positivity with the Weil operator, so \(i^t i\) is invertible on \(V\); its inverse there is a rational polynomial by Cayley–Hamilton. This gives an algebraic retraction of \(i\), using the projector to \(V\). Each element of \(E\) is self-adjoint on \(V\): at a very general point its adjoint has the same real scalar on the period line, by pairing with the conjugate line, and an endomorphism killing the period vanishes by simplicity. These equalities of flat maps persist on the whole chart.

In contrast, \(D_t^*i(V)\) has zero intersection with \(i(V)\) at a very general point: equality would force preservation of the period line, contrary to the two different eigenvalues in (2). Thus
\[
 I:V\otimes_E L\longrightarrow N,\qquad v\otimes a\longmapsto a i(v)              \tag{3}
\]
is injective. It is an isomorphism. Indeed \(\dim_L N=4\), while projection of (2) to one active component sweeps an open subset of the Segre quadric in \(\mathbb P(P_{t,\sigma}\otimes P_{u,\bar\sigma})\) by independent variation of the two lines in §2. This spans the four-dimensional space in the fixed markings, proving the reverse rank inequality. In particular at **every** \(\sigma:L\to\mathbb C\) over \(\rho:E\to\mathbb C\),
\[
 i_\sigma:V_\rho\xrightarrow{\ \sim\ } P_{t,\sigma}\otimes P_{u,\bar\sigma}                      \tag{4}
\]
is an isomorphism, obtained just by projecting \(i\). No assertion that a very general transcendental lattice stays transcendental at a jump is involved.

## 4. Descent of the two factors and identification of the norm period

Let \(q_V\) denote the symmetric \(E\)-bilinear form recovering K3 cup by trace, which exists by self-adjointness. Via (3) its scalar extension to \(L\) is proportional to the determinant form on a tensor of two two-dimensional spaces. At the active component the polynomial vanishes on the open Segre set of projected period lines since those lines are isotropic. The only quadric containing this set is the determinant up to scalar. In fixed \(L\)-bases proportionality then holds over \(L\) by injectivity of the embedding.

We must still descend each tensor factor, not just the quadric. Transport the Hermitian form \(h_t\otimes\overline{h_u}\) on \(N\) to \(V_L\) by (3), and call it \(h\). Restricted to \(V\times V\) its two \(E\)-coordinates are flat \(E\)-bilinear Hodge pairings of weight four: this follows from the trace-dual formula for the two curve cup pairings, as the field actions are Hodge maps. Equivalently, composing each coordinate with \(\operatorname{Tr}_{E/\mathbb Q}\) gives a pairing to \(\mathbb Q(-2)\). Relative to \(q_V\) they give flat \(E\)-linear Hodge endomorphisms. Each such endomorphism is scalar over \(E\): at the active place it preserves every period line in an open subset of the Segre quadric, hence that irreducible spanning quadric lies in a single eigenspace. Matrix entries in \(E\) then give the assertion over \(E\). Hermitian symmetry makes the imaginary coordinate zero. Consequently
\[
               h(v,w)=a\,q_{V,L}(v,\bar w),\qquad a\in E^\times,
\]
where the conjugation is now relative to the \(E\)-form \(V\) of \(V_L\).

Thus conjugation on \(\operatorname{End}_L V_L\) for this descent is the composite of the \(q_{V,L}\)-adjoint and the \(h\)-adjoint. On the first matrix factor the former is adjugation, because the determinant polarizes as a product of alternating pairings; the latter is the \(h_t\)-adjoint. The same holds in the other factor with \(\overline{h_u}\). **Both** factors descend, the first to \(Q_t\), the second to its commutant, the conjugate copy of \(Q_u\). The norm-one groups in (4) act through their usual two-dimensional representations. This identifies in particular the *same second group* in the charts for \((t_1,u)\) and \((t_2,u)\), with the same action on the common curve piece. None of these changing-period group actions is being assumed to be a Hodge endomorphism at a fixed point.

Since \(Q_t\simeq B\) is division and \(\dim_E V=4\), \(V\) is a free rank-one left module. For a generator \(v\), the adjugate formula gives
\[
 q_V(xv,xv)=\operatorname{nrd}(x)q_V(v,v).
\]
The scalar is negative at every compact place: the inactive pieces are of type \((1,1)\) orthogonal to a positive divisor. Its ratio to \(-2b\) is therefore a reduced norm by Hasse–Schilling. Multiplication by a quaternion of that norm identifies this quadratic space **isometrically** with the specified \(M\); the two factors are the left and right factors, respectively. These choices can all be made in the fixed markings on one product chart. In particular there is no independent change of right coordinates when \(t\) changes. In the rank-one matrix description the two projective line coordinates depend on \(t\) and \(u\) separately by (2) and (4). They give an open product of disks after shrinking. If necessary conjugation by a quaternion of negative norm at the split place exchanges the two components of the period domain without interchanging the rulings; existence follows by weak approximation and the same norm theorem. Write the resulting chart as \((z(t),w(u))\) in the upper half-planes.

## 5. The contraction and the projector

First stay in this one product chart. For \(S_i=S(t_i,u)\) let \(R=C_{t_1}\times C_{t_2}\). Preproject to \(V_1\otimes V_2\), apply \(i_1\otimes i_2\), and pair the two \(C_u\) slots by the diagonal and integration. This is a rational cycle map
\[
 A:H^4(X)\longrightarrow H^2(R)(-1),\qquad A\in \mathrm{CH}^3(X\times R)_{\mathbb Q}
\]
where we use the same letter for a representative. Its target is in \(H^1(C_{t_1})\otimes H^1(C_{t_2})\); the sign from permuting the middle degree-one slots is a common sign. All input and output projections are algebraic and can be included in the cycle so it acts only in the indicated degrees.

To compute it, take an embedding \(\sigma\) above \(\rho\). The output component \(P_{t_1,\sigma}\otimes P_{t_2,\bar\sigma}\) is the map
\[
 (P_{t_1,\sigma}\otimes P_{u,\bar\sigma})\otimes
 (P_{t_2,\bar\sigma}\otimes P_{u,\sigma})
 \ \xrightarrow{\quad\psi_u\quad}\ P_{t_1,\sigma}\otimes P_{t_2,\bar\sigma}(-1),             \tag{5}
\]
using (4) in the two inputs. The curve cup pairs only opposite \(L\)-embeddings and pairs them perfectly. In particular unequal \(E\)-embeddings contribute zero. The other choice over \(\rho\) lands in a different direct summand, so no cancellation is possible. By §4 the two common factors are the standard module of the same split right \(\mathrm{SL}_2\) and its dual, paired invariantly. On their tensor the contraction is nonzero on the one-dimensional invariant and zero on the three-dimensional traceless part (in dual coordinates this is trace, with value two on the identity). Thus \(A\) is injective on \(U_{12}\) and kills its orthogonal complement. Indeed the product cup form is invariant and the nontrivial summands have no pairing with the trivial ones; the complementary Künneth and divisor pieces have already been projected away.

It follows that \(G_X=A^t\) has image exactly \(U_{12}\). In the self case take the same \(t\) in both slots and postcompose instead with \((1-\mathrm{swap})/2\) to get exactly \(W_z\). These images are nondegenerate. One way to see all required nondegeneracies is that \(V_i\) has the primitive K3 signs, so their tensor product with product cup has a definite Hodge metric. Every Hodge subspace inherits this property. On the source use the primitive curve cross term on \(R\), and kill the orthogonal complement of that term. Only nondegeneracy, not equality of the two polarization signs across the Tate shift, is needed.

Here and below the projector formula for any such \(G\) is
\[
       T=GG^t,\qquad P=T h_0(T),                                      \tag{6}
\]
where \(h_0\in\mathbb Q[X]\) gives the inverse of \(T\) on \(\operatorname{im}G\). In fact \(\ker G\) is nondegenerate by the preceding source argument, \(\operatorname{im}G^t=(\ker G)^\perp\), and \(\operatorname{im}G\) is nondegenerate. Thus \(T\) is invertible there and zero on its orthogonal complement; use its characteristic polynomial on the image. Formula (6) uses only algebraic correspondences. In particular it does not use an algebraic star operator on a general fourfold.

## 6. Transport to every pair of periods

The left and right norm-one groups over \(E\) have dense image at the split real place. For example the Cayley map \(x\mapsto(1+x)(1-x)^{-1}\) from trace-zero quaternions parametrizes the open set where \(g+1\) is invertible; rational parameters are dense in the real parameters, and the real open set is dense in \(\mathrm{SL}_2(\mathbb R)\). Move \(z_1,z_2\) independently by rational left elements into the first chart disk and move \(w\) by **one common** rational right element into the second. For the self case make identical choices on both slots. The resulting isometries intertwine the common right group up to one simultaneous inner automorphism, so identify its invariant space, and preserve the order of the rulings.

Each isometry from the marked \(M_i\) to its chart piece extends to a rational isometry of the whole K3 second cohomology by Witt extension, since the ambient rational K3 spaces are isometric. It is a Hodge isometry, as the periods match and the complements are divisorial. By [Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852#page=2) this isometry is algebraic. The orthogonal projector to the chosen \(M_i\) uses the complement's divisor matrix, not the full special Néron–Severi group. Transport proves §1 for arbitrary pairs, including jump loci, and also transports the algebraic \(E\)-action. If \(z_1,z_2\) are held fixed, the elements, \(t_1,t_2\), and the extensions of isometries in the markings can be kept fixed on a small disk in \(w\). Use a local inverse of \(w(u)\) there. The resulting map from the one fixed \(H^2(R)(-1)\) is flat and algebraic pointwise; no relative version of Buskin's theorem has been presumed.

**Exterior consequence.** On a self pair the equal-embedding exterior projector is algebraic by the \(E\)-action and the swap. Subtracting the projector to \(W_z\) gives the opposite ruling. Their difference also gives the determinant tensors in \(H^8(S^4)\). To see the last assertion, over \(E\) the four-dimensional norm form has square determinant (diagonalize a quaternion norm). Choose the volume form whose squared coefficient in an \(E\)-basis is the determinant of the Gram matrix. Relative to the induced metric on \(\bigwedge^2_E M\), the pairing \((u,v)\mapsto\mathrm{vol}(u\wedge v)\) gives an involution of trace zero, as one sees in an orthogonal basis. It commutes with both norm-one groups, hence is \(+1,-1\) on the two inequivalent irreducible halves, in some order. Thus it is the difference just constructed up to sign. Via cup duality the corresponding tensor is alternating in all four slots and nonzero at every embedding. The trace pairing splits into the individual \(E\)-pairings over the embeddings; applying \(E\) in one slot therefore spans the rational restriction of scalars of the determinant line. This is an identification **after** constructing the cycle, not an appeal to algebraicity of a Hodge star.

## 7. Extension to the invariant fivefold and the actual inverse

Here are the family requirements. Over a connected smooth algebraic base curve open, the fivefold is a smooth projective family there, locally given by the ordered K3 pair with fixed \(z_1,z_2\) and varying common \(w\), followed by the fixed-locus blowup \(\beta\) and quotient double cover \(r\) of the ordered construction. The transported invariant space is fixed pointwise by monodromy. For the diagonal right norm-one descent this last assertion follows from its definition: right transport acts simultaneously on the two slots, and the central simultaneous sign acts trivially. A free residual descent over the base simply uses this transport. What is needed is invariance of the vectors, not just of the projector. In a different family with nontrivial finite action on the vectors one must first pass to a cover killing that action or restrict the statement to fixed vectors.

On a smooth fibre put
\[
 e=\tfrac12 r_*\beta^*,\qquad f=\beta_*r^*.
\]
On \(M_1\otimes M_2\), \(fe=1\) because \(r^*r_*\) is the sum of the two group elements, the simultaneous sign is trivial there and \(\beta_*\beta^*=1\). Also \(e^t=f/2\), so the cup form on the image is scaled by \(1/2\). Take \(G=eG_X\), with the alternating choice if desired. Then \(W=\operatorname{im}G\) is nondegenerate, and (6) gives its algebraic orthogonal projector on \(F\). Conversely \(fPe\) with the original input and output projections recovers the corresponding projector on the pair.

### Spreading the fixed surface return

The class of \(G\) is pure in \(H^2(R)\otimes H^4(F)\) by the source and input projections. In particular it is a tensor with second slot in \(W\), and §6 gives a flat such tensor, algebraic at every point of a small analytic disk. Since the source is fixed and monodromy acts trivially on \(W\), this is the restriction of a single global flat class on the smooth open.

There is a cycle \(\widetilde G\in\mathrm{CH}^3(R\times Y)_{\mathbb Q}\) restricting to this class. For detail, take the countably many relative Hilbert scheme products for finite tuples of codimension-three cycles on the fibres of \(R\times Y\), with rational coefficients, and their irreducible components. On a connected component of a parameter family the cohomology class of the flat universal cycles is locally constant in the pulled-back local system, so equality to the specified global flat class at one point persists on that component. This can equally be checked along curves in the component by compatibility of cycle class with fibre restriction. The components realizing equality cover the analytic disk in the base by their images. If none dominated the base, these images would be at most countably many points. On a dominating component take a closed point over the generic point of the base, spread it over a smaller open by a finite multisection and trace the cycles down divided by its degree. Take closure in \(R\times Y\). The cohomological equality on the smaller open then holds over the entire smooth open by flatness of the restrictions. In particular
\[
                         j^*\widetilde G=G
\]
as maps on the chosen fibre. This argument uses actual cycles on every point of an analytic disk, not a variational Hodge conjecture for a cycle on one fibre.

### Splitting fibre cup

Use (6) for \(G\) on \(F\), and set
\[
 J=\widetilde G G^t h_0(GG^t)\in\mathrm{CH}^4(F\times Y)_{\mathbb Q},\qquad
 K=JJ^t\in\mathrm{CH}^4(Y\times Y)_{\mathbb Q}.
\]
Then \(j^*J=P\), \(JP=J\) since \(G^t\) kills \(W^\perp\), and by ordinary Poincaré transposition \(J^t j_*=P\). Write \(L_F=j_*j^*\), cup with the class of the fibre. For \(v\in W\),
\[
              L_F Jv=j_*v,\qquad K j_*v=Jv.
\]
Both inclusions are injective by the displayed splitting identities. More explicitly \(KL_F=Jj^*\) on \(H^4(Y)\) and \(L_FK=j_*J^t\) on \(H^6(Y)\) are mutually transpose algebraic projectors onto the two blocks. This is an inverse to a generally **non-ample** cup on its specified block, not an inversion of cup on all of \(H^4(Y)\).

## 8. What is conditional outside these hypotheses

The formal fivefold argument works for any nondegenerate monodromy-fixed block admitting a flat return from a fixed polarized surface piece, pointwise algebraic on a disk, with nondegenerate kernel and the indicated algebraic degree projections. Without those hypotheses it is only a criterion. In particular if one is given just a surjection \(H^2(D)(-1)\to W\) from a smooth fourfold divisor, its Poincaré transpose lands in \(H^6(D)\), not \(H^2(D)\). The inverse of the requisite Lefschetz map on \(D\) cannot be inserted by formal duality. Nor does cutting \(D\) by a surface automatically return the resulting degree-two classes to \(D\). Here the two-curve calculation supplies a different source whose middle-degree transpose really has the required degree. It neither proves a general implication from geometric coniveau to niveau nor treats the rank-21 degree-two K3 case.
