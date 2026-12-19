# M79-W · Fermat tests for a fourth-degree obstruction and its singular locus

Internal proof by JetCrossRef, including the diagonal witness of FiveHodge. Here $G=\sum x_i^d$ is a surface in $\mathbf P^3$, $d\ge6$, $c=d-2$, $L=\sum x_i$. For a primitive complex $(1,1)$ marking $b$ denote its actual pole $2,3,4$ periods by $\lambda,L_2,L_3$. Use $W=(I_b)_{c+1}/(G_i)_{c+1}$, $H(P,R)=\lambda(PR)$ on $A_c$, and for nonsingular $H$ put $\lambda(T(P,P)S)=L_2(P^2S)$ on $A_c$. The quartic on $W$ is $Q(P)=L_3(P^4)-2\lambda(T(P,P)^2)$. The cylinder in §§2–4 has two vertical variables with $k+\ell=d$, $k,\ell\ge2$. These sections give the binary witness and local obstruction calculation; the all-dimensional treatment and nonsplit corrections are separate in [M79](../reports/VI_CUBIC_CYLINDER.md).

## 1. FiveHodge’s proposed witness

Write $R=\mathbf C[x_0,\ldots,x_3]/(x_i^{c+1})$, with trace in degree $4c$, and let $B_t=x_0L^{2c-1}+tL^{2c}$ represent $\lambda_t$.

The central catalecticant $H_0$ has kernel precisely $\langle x_0^c\rangle$: after taking the colon by $x_0$, multiplication by $L^{2c-1}$ is a strong-Lefschetz isomorphism between complementary degrees $c,3c-1$. Generic invertibility follows from the $L^{2c}$ term.

For
$$
p=\sum_{i=0}^c(-1)^ix_1^ix_2^{c-i},\qquad A=x_0p,
$$
the equality $(x_1+x_2)p=0$ in $R$ reduces $B_tA$ to terms in $x_0,x_3$ of degree $2c+1$; hence $A\in I_{t,c+1}$ for every $t$. It is not a Jacobian direction.

The actual pole identity gives
$$
m_0(x_0^c)=L_2(A^2x_0^c)
=\frac1{2d}\lambda_0(p^2)
=\frac{(-1)^c(c+1)}{2d}\binom{2c-1}{c-1}\ne0
$$
in the stated trace normalization. Thus the adjugate contraction is nonzero at zero, while $\det H_t$ vanishes. The inverse contraction has a pole; no claim of a *simple* pole is necessary. The actual $L_{3,t}(A^4)$ is regular, since the middle Hodge vector representing $\lambda_t$ varies linearly at the fixed Fermat surface. This proves generic nonvanishing.

The witness need not itself be a rational Betti marking. The real Hodge form is Zariski dense, and compressedness makes the surface Hodge-equation derivative surjective, so nearby rational marked pairs follow by the usual real incidence submersion.

## 2. Exact higher-pole comparison

Put $\Lambda,\mu,\nu$ for the cylinder periods of poles $3,4,5$. At the split witness, for any binary form $V$ of degree $c$, there is a common binary socle functional $\theta$ such that
$$
\Lambda(PV)=\theta(V)\lambda(P),\qquad
\mu(PV)=\tfrac23\theta(V)L_2(P),\qquad
\nu(PV)=\tfrac12\theta(V)L_3(P).
\tag{1}
$$
These are identities of actual periods, not just Jacobian-ring representatives.

Here is a proof that also supplies the needed nearby vanishing. Use the horizontal primitive transpose $T_M^\dagger$. For a fixed binary monomial $V$ of degree $j\le c$, the transpose on pole-two forms gives a linear map
$$
A_{2d-6-j}\longrightarrow A_{d-4}
$$
representing a holomorphic surface residue. Higgs compatibility under arbitrary variations of $G$ forces it to preserve $x_iP=x_hQ$, by multiplying by arbitrary degree-$(d-1)$ forms and using Jacobian perfectness, exactly as in FiveFano’s exchange argument. The resulting fractions on monomials are constant across exchanges. Their common denominator divides every source monomial, so the multiplier is polynomial of degree $j-c$.

Consequently the transpose is zero for $j<c$ and scalar $\beta_V$ for $j=c$. The scalar is constant under variations of $G$: differentiate the identity with fixed numerator and compare the two decompositions of $x_ix_hP'R$, using $x_iP',x_hP'$ as independent holomorphic numerators. The terms involving the differentiated denominator cancel, forcing both scalar derivatives to vanish. Such directions span $A_d$.

Repeated differentiation now gives the factors $\beta_V/(j'+1)$ at surface pole $j'+1$ versus cylinder pole $j'+2$. Taking $\theta=\beta/2$ proves (1). The identical argument for binary degree below $c$ gives vanishing at every higher pole **even for nearby nonsplit $M,N$**.

At the split member the additional $y\mapsto\zeta_d y$ symmetry forces a period numerator’s binary degree to be $c\bmod d$. For the quadratic and cubic calculations below the maximum relevant binary degree is $2c+1<2c+2$, so only degree $c$ contributes.

## 3. Quadratic vanishing and the intrinsic cubic

The entire quadratic obstruction vanishes along the nearby geometric cylinder family. For triples of ideal factors, a factor $M$ or $N$ gives zero by FiveFano’s second-period identities: either a repeated factor occurs or there is also a surface-ideal factor. The remaining triples consist entirely of surface-ideal factors, each of degree at least $c+1$. Their free degree at pole four is at most
$$
4c+2-3(c+1)=c-1,
$$
so the low-binary-degree vanishing above applies.

For the pure excess tangent $E=y_1P_1+y_2P_2$, define the symmetric bilinear $T$ by
$$
\lambda(T(P,R)S)=L_2(PRS),\qquad S\in A_c.
$$
The second correction $H=T(E,E)$, interpreted coefficientwise in the binary variables, solves
$$
-2\Lambda(HU)+3\mu(E^2U)=0
$$
by (1). The third coefficient with arbitrary cubic correction $J$ is
$$
-2\Lambda(JU)+6\mu(EHU)-4\nu(E^3U).
$$
Test it at $U=R(x)V(y)$, where $R\in I_{c+1}$, $\deg V=c-3$. The first term vanishes, and the remainder is
$$
-\tfrac12\theta\big(V\,dQ_E(R)\big),\qquad
Q(P)=L_3(P^4)-2\lambda(T(P,P)^2).
\tag{2}
$$
Indeed $dQ_P(R)=4[L_3(P^3R)-2L_2(PRT(P,P))]$.

The quartic descends to $W$. For $R=G_i$, pole reduction gives
$$
L_3(P^3G_i)=L_2(P^2\partial_iP)
=\lambda(T(P,P)\partial_iP)
=2L_2(PT(P,P)G_i),
$$
using $P\in I$. Its differential therefore annihilates every Jacobian direction everywhere. The auxiliary $T$ itself need not descend independently of the chosen lifts.

When $k,\ell\ge4$, binary socle duality separates every cubic because $(M,N)_3=0$. Thus a third lift forces
$$
dQ_{y_1P_1+y_2P_2}=0
$$
identically in $y_1,y_2$. In particular every nonzero member of the excess pencil is a singular point of the projective quartic. Conversely the same condition kills all cokernel tests at the split witness. FiveHodge’s test with $E=lA,\ U=l^{c-3}A$ is its diagonal instance, since some $l^c$ survives in the binary socle.

## 4. Nonlinear arcs and geometric mixed terms

The correct elimination is uniform along the geometric family, not by assuming that a first geometric velocity can be subtracted from an arbitrary arc.

Let $f$ be the ambient period map and $Z$ the geometric cylinder germ, allowing the surface Hodge family, both factors and coordinate changes. The compressed surface Hodge germ is smooth. Freeness over $A$ shows that the geometric differential has constant rank: modulo $(M,N)$ its image consists of $I_{\Sigma,d}$ and the two copies of $J_{G,d-1}$ multiplied by the binary variables. Thus a constant-rank slice supplies smooth $Z$; the excess normal space is $W^{\oplus2}$.

Choose independent period equations defining a smooth envelope $Y$, and let $g$ be the remaining equations restricted to $Y$. The period differential has constant rank along $Z$ by the period-ideal Hilbert series. Therefore $dg|_Z=0$. The uniform quadratic vanishing just proved gives $d^2g|_Z=0$: the second derivative on the envelope lies simultaneously in the full derivative image and the kernel of projection onto the independent equations, whose intersection is zero.

Hence
$$
g\in\mathcal I_{Z/Y}^{\,3}.
$$
Its leading cubic depends only on the normal velocity and is exactly (2); changing the quadratic lift by a tangent vector contributes zero by quadratic vanishing. For an arc whose first nonzero transverse coefficient occurs at order $r$, the coefficient at order $3r$ is this same cubic applied to that coefficient. This eliminates all mixed geometric terms, even when the arc has arbitrarily high contact with $Z$.

## 5. Stronger generic result: square-free quartic

Replace the proposed one-dimensional degeneration by
$$
B_t=x_0x_1L^{2c-2}+tL^{2c}.
$$
Now $H_0$ has kernel $\langle u,v\rangle=\langle x_0^c,x_1^c\rangle$ by strong Lefschetz on the quotient with first two caps decreased by one. The lower catalecticant remains injective: a nonzero degree-$(c-1)$ kernel element would give four independent multiples in this two-dimensional kernel. Thus $W_t$ extends as a vector bundle through zero.

The derivative of $H_t$ on its kernel has matrix
$$
\begin{pmatrix}0&\binom{2c}{c}\\ \binom{2c}{c}&0\end{pmatrix}.
$$
Consequently the limit of $tQ_t$ is a nonzero multiple of $m_um_v$, where $m_u(P)=L_{2,0}(P^2u)$ and similarly for $v$.

Both quadrics have rank at least $c$. For $m_u$, restrict to $P=x_0p(x_1,x_2,x_3)$, where $p$ belongs to the primitive kernel of $L'^c$ in degree $c$ of
$$
\mathbf C[x_1,x_2,x_3]/(x_1^c,x_2^{c+1},x_3^{c+1}),
\qquad L'=x_1+x_2+x_3.
$$
This kernel has dimension $c$, and $B_0P=0$. The restricted bilinear form is proportional to the perfect primitive Lefschetz pairing with $L'^{c-1}$, by the same $x_0^d$ pole reduction. Swap the first two variables for $m_v$. The quadrics descend modulo the Jacobian by the pole identity and $u,v\in I_0$.

They are not proportional: take the alternating $p$ of FiveHodge’s construction in $x_2,x_3$. At $P=x_0p$, $m_u\ne0$ but $m_v=0$, by Fermat reduction (the capped pole-three part is pure and all reduced terms retain $x_1^c$). Thus $m_um_v$ is a product of two distinct irreducible quadrics. Square-freeness is open, proving the assertion.

Its affine singular locus has codimension at least two in $W$. Since both excess coefficients must belong to that singular locus, the tangent cone has codimension at least four inside $Y$. This yields the stated improvement over merely proving a nonzero cubic.

## 6. Genuine geometric singular quartics

Take
$$
G=f(x_0,x_1)+g(x_2,x_3)=\prod_i L_i+\prod_j K_j
$$
with squarefree binary factors, and mark a general rational combination of the primitive classes of the $d^2$ lines $V(L_i,K_j)$.

These markings can be compressed. Their period functionals span the entire dual of bidegree $(c,c)$, by binary grid interpolation and PS3. For each complementary pair of bidegrees $(j,c-j),(c-j,j)$, choose $(j+1)(c-j+1)$ general points of $\mathbf P^1\times\mathbf P^1$ interpolating both spaces. The sum of their evaluations gives a perfect pairing on that pair. The finitely many nonvanishing determinant opens intersect, and rational coefficients in the original line basis are Zariski dense.

But the extensions
$$
\prod_i(L_i+a_iw)+\prod_j(K_j+b_jw)
$$
preserve all those line markings on every nearby graph hyperplane. Their first coefficients span both pure binary degree-$(d-1)$ spaces, hence a $2d-4$-dimensional subspace modulo the four Jacobian directions. The quartic gradient vanishes on this entire subspace. Replacing $w$ by independent binary linear forms likewise gives actual cylinder deformations with excess velocity.

So smoothness of the quartic is **not** a consequence of compression. The generic square-free result above is stronger than nonvanishing, but does not settle generic projective smoothness.
