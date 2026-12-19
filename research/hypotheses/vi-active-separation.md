# Testing active residues by relative duality and separation

Independent derivation by SurfaceDefect; §3 is a separate geometric proposal complementing [M88](../reports/VI_PENCIL_RIGIDITY.md). Do not assume a general projection is free of reducible fibers in degrees below five.

## 1. A next-pole closedness criterion

There is an integration-by-parts proof with an explicit separation hypothesis. Without separation the conclusion fails even for smooth split equations and actual complete-intersection markings.

Use M80–81 notation, assume $\nabla H\subset K$, and put $I_A=I\cap A,\ e=d-1,\ c=d-2$. Write the active tensor as
$$
\lambda=\sum_{a=1}^b\beta_a\rho_{\tau_a},
\qquad
\tau_a\in(R:J)_0/\mathbf C,\quad \beta_a\in A_{2c}^*,
$$
with both lists independent. Let $\mathcal B=\langle\beta_a\rangle$.

**Sufficient numerical tests:**
$$
\Phi((K I_A S)_{s+d})=0,\qquad
\mathcal B\otimes A_{c-1}\longrightarrow A_{c+1}^*
\quad\text{injective},
\tag{1}
$$
where the second map is polynomial contraction. Then every active $\tau_a$ is componentwise constant. In particular the forward active-constant criterion supplies the cylinder reconstruction. No adjugate membership is needed.

### Relative residue model

Choose two general constant directional derivatives $D_1,D_2$, and put $Q_i=D_iH$. Their binary vertex forms are coprime by smoothness of $F$ at the vertex. Let $\rho$ be the relative top trace of $S/(Q_1,Q_2)$, normalized by the vertical Jacobian having trace $e^2$. It has degree $-2c$.

For $\tau\in(R:J)_0$, lift $\tau Q_i$ uniquely to forms $N_i$ of degree $e$, and define
$$
B_\tau=\frac{Q_1N_2-Q_2N_1}{H},\qquad
P_\tau=D_1N_2-D_2N_1-B_\tau.
$$
Both are polynomials of degree $c$. The first satisfies $B_\tau K\subset(Q_1,Q_2)$, by multiplying the numerator by any $f\in K$ and replacing $fN_i$ modulo $H$ by $Q_i(\tau f)$. Thus
$$
\rho_\tau(U)=\rho(B_\tau U)
$$
defines the desired relative functional on $S/K$. Its kernel as a function of $\tau$ consists exactly of constants: perfect pairing first forces $B_\tau=0$ by degree, then coprimality forces $N_i=\gamma Q_i$. Dimension consequently gives the isomorphism.

This normalization is independent of the polar pair. For instance, changing a generator $g$ to $g'$ with common first generator $f$, use the intermediate pair $(f,gg')$ and
$$
\rho_{f,gg'}(g'U)=\rho_{f,g}(U).
$$
The equality follows from uniqueness of the top trace and the binary Euler identity
$$
(\deg g+\deg g')g'\operatorname{Jac}(f,g)
\equiv \deg g\,\operatorname{Jac}(f,gg')\pmod f
$$
at the vertex. The corresponding two numerators after multiplication by $g',g$ agree modulo $f$.

### Integration by parts

Define $\rho_\alpha$ as the coefficient of $t^\alpha$ in the relative trace for $Q_i-t_i$, with $t_i$ assigned degree $e$. Thus $Q_i\rho_\alpha=\rho_{\alpha-\epsilon_i}$, with negative indices zero. Writing $\bar D_i$ for the base part of $D_i$,
$$
\rho(D_iU)-\bar D_i\rho(U)
=\sum_j\rho_{\epsilon_j}((D_iQ_j)U).
\tag{2}
$$
Indeed the difference is $A$-linear, kills both $Q_j$, and has degree $-2c-1$, below the possible degree for a nonzero functional on their relative CI. Thus no analytic residue normalization theorem is necessary.

Define
$$
\Psi_\tau(U)=
\sum_{i\le j}\rho_{\epsilon_i+\epsilon_j}
(B_\tau D_iQ_jU)
-\sum_i\rho_{\epsilon_i}((D_iB_\tau)U).
$$
Equation (2), symmetry of the polar derivatives, and differentiation of $HB_\tau=Q_1N_2-Q_2N_1$ give
$$
\begin{aligned}
\Psi_\tau(Q_iU)&=\rho_\tau(D_iU)-\bar D_i\rho_\tau(U),\\
\Psi_\tau(HU)&=\rho_\tau(U)-\rho(P_\tau U).
\end{aligned}
\tag{3}
$$

The mixed test in (1) implies
$$
\Phi(G_iU)=\sum_a\beta_a(\partial_i\rho_{\tau_a}(U)).
$$
Both sides descend modulo $K$, since $G_i\in I_A$. On a free binary monomial basis of $S/K$ the base coefficients of $U$, of total degree $s+1$, have degree at least $2c+1$. The $H_i$ contribution therefore vanishes by (1); the claim follows from the ordinary pole identity. Euler then gives $\Phi(GU)=2\lambda(U)$ and $\Phi(HU)=\lambda(U)$.

Now $\Phi-\sum\beta_a\Psi_{\tau_a}$ kills $(Q_1,Q_2)$ by (3). It also kills $K$: the relative module $K/(Q_1,Q_2)$ is a direct summand over $A$ of $S/(Q_1,Q_2)$, hence generated through degree $2c$. In the required test degree the remaining base degree is at least $2c+2$; (1) kills the actual moment and the degree of $\Psi_\tau$ kills the model. Applying the resulting equality to $HU$ yields
$$
\sum_a\beta_a(\rho(P_{\tau_a}U))=0
\quad\text{for all }U\in S_s.
\tag{4}
$$

All vertical monomials through degree $c$ belong to a relative basis for the polar CI. Its dual basis isolates the coefficients of $P_{\tau_a}$ in (4). The injectivity in (1), which also implies injectivity in lower degrees, forces every coefficient of **positive vertical degree** to vanish separately.

Repeat for all generic pairs of directions. Consequently every entry of the two-form
$$
P_{ij}=\partial_iN_j-\partial_jN_i-
\frac{H_iN_j-H_jN_i}{H}
$$
for each active $\tau$ belongs to $A_c$. Euler gives $\sum X_iP_{ij}=0$ because $\sum X_iN_i$ is a scalar multiple of $H$. Looking at the coefficients of the two vertical variables forces $P_{yj}=P_{zj}=0$.

In particular $(H_z\partial_y-H_y\partial_z)\tau=0$ on each component of $H$. This nonzero vertical derivation has constant field algebraic over $\mathbf C(x)$ on the component. Possible poles of $\tau$ are supported on $V(K)$; all codimension-one such loci dominate the base by finite freeness. An element algebraic over the base field has valuation zero at any valuation trivial on that field. Hence $\tau$ has no poles on the normalization, and its degree zero makes it constant on the projective component.

This argument uses only the **forward** active-constant implication, not a converse from a single contracted functional.

## 2. Sharp obstruction without separation

There is a counterexample even satisfying the full cubic moment test.

Let $d=6$, $G=\sum_{i=0}^3x_i^6$, $L=x_0-\alpha x_1$ with $\alpha^6=-1$, and $\rho^6=-1$. Put
$$
K=(y^3,z^3),\qquad
H=y^6+z^6+tL^2(y^4-\rho^4z^4).
$$
Take sufficiently small nonzero $t$. Then $F=G+H$ is smooth, $\nabla H\subset K$, and
$$
H=(y^2-\rho^2z^2)
\big(y^4+\rho^2y^2z^2+\rho^4z^4+tL^2(y^2+\rho^2z^2)\big).
$$
The quartic is irreducible: as a quadratic in $L$, its constant and leading coefficients are coprime and their negative ratio is not a square.

Set $M=y^3+iz^3,\ N=y^3-iz^3,\ L'=x_2^3+ix_3^3$. Take the primitive class of $V(L,L',M)$. This is a genuine rational CI class, since
$$
F=L\left(\frac{x_0^6+x_1^6}{L}+tL(y^4-\rho^4z^4)\right)
+L'(x_2^3-ix_3^3)+MN.
$$
Its period ideal is the original separated CI ideal, because the changed partner differs by a multiple of $L$. Thus the base truncation holds. The class is even an actual M75 transfer in the other splitting, taking base coordinates $x_0,x_1,y,z$ and the complementary cubic pair $L',x_2^3-ix_3^3$.

By PS3,
$$
\Phi((I^3)_{s+d})=0,\qquad
\Phi(K I_A S)=0,\qquad
\Phi(H\cdot)=\lambda.
$$
Nevertheless the one-dimensional active space is nonconstant: its nontrivial fractional generator is represented on $H$ by
$$
\tau=\frac{y^3+tL^2y}{z^3}
=-\frac{z^3-t\rho^4L^2z}{y^3}.
$$
It cannot be constant on the quartic component, because the resulting nonzero cubic identity cannot be divisible by that quartic. Equivalently the complementary product $y^2-\rho^2z^2$ does not belong to the period ideal.

Thus rationality, smooth split geometry, full second-order liftability, and even the mixed actual-pole identities do **not** force active closedness without a separation hypothesis.

## 3. Projection no-go: the generic Mordell–Weil lattice misses all primitive middle classes

For **every** smooth $X_d^4$, $d\ge5$, a general transverse vertex line gives no reducible plane fibers at all.

Suppose the incidence of reducible fibers dominated the vertex-line Grassmannian. At a general smooth point of a dominating factorization incidence write $F|_\Pi=AB$, with $\deg A=k$, and $Z=V(A,B)$ in the plane. Transversality at the vertex line excludes common factors and makes a linear equation $\ell$ of the line invertible on $Z$. Its length is $k(d-k)$.

Let $W$ be the span of the three normal derivatives of $F$ restricted to $Z$, trivialized by powers of $\ell$. Smoothness gives no common zero. A first-order plane motion with normal linear forms $u_i$ preserving factorization satisfies $\sum u_iF_i=0$ on $Z$. Dominance and generic smoothness allow arbitrary restrictions $u_i|_{\ell=0}$, since those are the normal components of the vertex-line motion. Corrections preserving that line are multiples of $\ell$. Consequently
$$
(S_1/\ell)\,W\subset W
$$
in the affine coordinate algebra of $Z$. The affine coordinates generate that algebra, so $W$ is an ideal, and absence of common zeros gives $W=\mathcal O_Z$. But $\dim W\le3$ whereas $k(d-k)\ge d-1\ge4$, a contradiction.

For this projection $f:B=\operatorname{Bl}_{X\cap\ell}X\to\mathbf P^3$, write $\eta=f^*h$ and let $E_i$ be the $d$ exceptional sections. All fibers are integral, so $R^0,R^2$ are the constant rank-one sheaves. Pullback and the section classes split these two rows of Leray, yielding
$$
H^1(\mathbf P^3,R^1f_*\mathbf Q)\simeq\mathbf Q(-1)^{d-1},
$$
and
$$
\boxed{
H^4_{\rm prim}(X)\simeq
\ker\left[
h:H^3(\mathbf P^3,R^1f_*\mathbf Q)
\longrightarrow H^5(\mathbf P^3,R^1f_*\mathbf Q)(1)
\right].}
$$
Indeed $\eta=H_X-\sum E_i$, $H_XE_i=0$; multiplication sends the $d-1$ exceptional difference directions to independent classes in the next row degree and again in degree six, while it kills precisely the primitive pullback from $X$. The Hodge interpretation follows from projective direct-image decomposition ([Saito, §5.3](https://bogdanzavyalov.com/refs/Hodge_Seminar/Saito-1.pdf#page=129)).

The generic relative Picard group is $\operatorname{Pic}(B)/\mathbf Z\eta$, since all vertical prime divisors are pullbacks and every generic divisor extends to the regular total space. Its degree-zero lattice is generated by $E_i-E_1$, with intersection-height matrix $\delta_{ij}+1$, the $A_{d-1}$ lattice.

Thus the same Mordell–Weil lattice and empty reducible-fiber data occur both on Fermat hypersurfaces with algebraic primitive classes and on very general hypersurfaces with no primitive rational Hodge vectors. The remaining primitive $H^3$ of the relative $H^1$ sheaf contains the entire original difficulty, not a residual subspace controlled by the section lattice.
