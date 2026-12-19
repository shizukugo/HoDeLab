# IX.75 · The order-seven orbit surface gives a full square-two cubic correspondence

**Proof guide.** The shorter option uses the [residue lemma](ix-hilbert-residues.md), §§2–3 and 5–8 here, and the independent [two-trace proof](ix-hilbert-traces.md) in place of §4 and the more general analytic criterion. See the [geometric audit](../reviews/ix-hilbert-union-audit.md) and [placement audit](../reviews/ix-hilbert-placement.md). The arithmetic quantifier in §8 matters: this proves an actual positive case of the square-two problem, not uniformity in the cubic field.
## 1. Statement, scope and inputs

All varieties are over $\mathbf C$, cohomology is rational singular cohomology, and correspondences act by pullback, cup product and pushforward. Write $E=\mathbf Q(\theta)$ with $\theta=\zeta_7+\zeta_7^{-1}$, $f(T)=T^3+T^2-2T-1$. Label the embeddings by decreasing $b=\theta+2$. Put $p(X)=f(X-2)=X^3-5X^2+6X-1$.

**Theorem.** There is a five-dimensional period domain of K3 surfaces with an ample primitive class of square two, Picard number one and $\operatorname{End}_{\rm HS}T=E$ very generally, on which the $E$-action is algebraic. In particular, for an actual Picard-one member $S$ there is a cycle $Z_b\in\mathrm{CH}^2(S\times S)_{\mathbf Q}$ whose action on the whole $21$-dimensional $T(S)$ has irreducible minimal polynomial $p$. The construction works also for **every specified Picard-one K3** with the same $E$-quadratic type and matching active place; see §8 for the type and allowable variations. The conclusion for such a surface is rational HC on its square. This is an existence theorem with a cycle formula, not an equation over a number field for a Picard-one example. In particular it is not a theorem for arbitrary cubic forms or nonnormal fields.

The main steps are a rigid ideal on a Hilbert square; its precise extended operator; movement to a centre with an algebraic isotropic companion; an actual derived autoequivalence of that centre; transport of an entire adjusted character; and a final passage by **ordinary rational Hodge isometry**, not derived transport. On the original Hilbert square, working only with the ordinary fourth component gives the wrong signature $(3,18)$.

Inputs:

* [Orbit-union rigidity](ix-hilbert-residues.md) below the level of numerical characters, including the local Hilbert charts and the pole at the elliptic fibre. The orbit-plus-three-planes construction and the extended-operator ansatz are due to the internal SwapK3Lift investigation; the point normalization is corrected below.
* [IX.73 §1](ix-higher-trace.md) with its [analytic check](../reviews/ix-higher-trace-audit.md) and [fourfold adjunction](../reviews/ix-one-excess-audit.md). We need only **injective linear** semiregularity and smooth local Kähler deformations, and use a nonzero-rank realization after the adjustment. No general variational Hodge conjecture is assumed.
* [Taelman, §§2–4, 7, 9 and Theorem 10.2](https://arxiv.org/html/1906.08081v5), [Markman, Theorem 1.1](https://arxiv.org/pdf/2204.00516#page=2) and local Torelli/projectivity as specified below. We never require a derived realization of an arbitrary rational isometry, a multiplicative cohomology lifting by Markman, or the inverse Lefschetz conjecture for an auxiliary fourfold.

## 2. The actual object and the ordinary calculation

Let $S_0$ be the K3 of the [rigidity proof](ix-hilbert-residues.md), $X=S_0^{[2]}$, $2\delta$ the effective nonreduced divisor, $N$ the order-seven graph surface and $U$ its reduced union with the planes of the curves $F-K,O,P$. Here $K$ is the nonidentity III component and $O,P$ are the indicated sections. Use the ideal $I=I_U$. Its first self-Ext is zero by [the residue argument](ix-hilbert-residues.md); see [the independent fibre check](../reviews/ix-hilbert-union-audit.md) for a different proof. Let $q$ denote the Beauville form with positive period sign, identifying ordinary K3 cohomology with its incidence summand. Thus
\[
 H=H^2(X)=H^2(S_0)\perp\mathbf Q\delta,\qquad \delta^2=-2.
\]
Our $\delta$ has the opposite sign from $c_1(\mathcal E)$ in [Taelman §7.1](https://arxiv.org/html/1906.08081v5#S7.SS1). For $L\in H^4(X)$ set $q(B_Lx,y)=\int_X Lxy$. Write $q_X$ for the class with $B_{q_X}=1$, so $q_X=q_H^\vee/25$ under $\operatorname{Sym}^2 H\cong H^4(X)$, with $q_H^\vee$ the inverse form tensor. By the polarized Fujiki formula and [Taelman §§7.2–7.3](https://arxiv.org/html/1906.08081v5#S7.SS2),
\[
 B_{xy}=xy^*+yx^*+q(x,y)1,\qquad
 \int_X L^2=\tfrac12\big(\operatorname{tr}B_L^2-(\operatorname{tr} B_L)^2/25\big),\qquad c_2(X)=30q_X,
\]
where $y^*=q(y,-)$. Indeed the trace of $B_{xy}$ is $25q(x,y)$; contraction against a second symmetric tensor gives the middle identity. In particular $\int q_X^2=23/25$.

The automorphism $g$ fixes $F,O,K,P$. They span its invariant $H^2$: the three isolated points and one elliptic fixed curve give trace $1$ on $H^2$ by topological Lefschetz; the nontrivial rational constituent has dimension six and trace $-1$. Consequently $V=\langle F,O,K,P\rangle^\perp\subset H^2(S_0)$ is rank 18 with $V\simeq\mathbf Q(\zeta_7)^3$. On the blowup $N\to S_0$ the pullback of $x\in H^2(S_0)$ is $(1+g^*)x$ and that of $\delta$ is $F_0+\sum e_i$, with $e_i$ the three exceptional curves. For the first identity lift the resolved ordered graph to the blowup of the diagonal and use the sum of the two projections. For the second, the pullback ideal of the diagonal has simple divisorial factor $F_0$ and simple exceptional factors at the distinct-character fixed points. On a plane $D_i^{[2]}$ these two restrictions are $(x,D_i)H_{\rm pl}$ and $H_{\rm pl}$, respectively, by the symmetric-square construction and since the diagonal there is a conic.

It follows that $B=B_{[U]}$ is $2+g^*+(g^*)^{-1}$ on $V$, with minimal polynomial $p$ and each root of multiplicity six. The remaining part in the ordered basis $(F,O,K,P,\delta)$ has form and operator
\[
 G=\begin{pmatrix}0&1&0&1&0\\1&-2&0&0&0\\0&0&-2&1&0\\1&0&1&-2&0\\0&0&0&0&-2\end{pmatrix},\qquad
 B_5=\begin{pmatrix}4&1&2&0&3\\1&2&0&0&1\\0&-1&2&0&-1\\1&0&1&2&1\\-1&-1/2&-3/2&0&0\end{pmatrix}.
\]
Here $N$ contributes ordinary invariant block $4I$, top right $2F$, bottom left $-F^*$, bottom right $3/2$; each plane contributes $(D_i-\delta/2)(D_i-\delta/2)^*$. Direct expansion gives $\det(XI-B_5)=(X-3)(X-2)p(X)$. The two rational eigendirections are $c=F+O-K$ and $d=P$ of eigenvalues $3,2$, pairwise orthogonal, both of square $-2$. On the total $H$, $\operatorname{tr} B=40$, $\operatorname{tr} B^2=104$, $\int[U]^2=20$, $\int_U c_2(X)=30\cdot40/25=48$.

For clarity, the dualizing bundle on $U$ restricts to the canonical of each sheet plus its attaching curves (adjunction in the local two-sheet model). On $N$, $K_N=\sum e_i$. Both sections meet one isolated point each; $F-K$ contains the $O$ point and the component contact. Thus $K_U|_N=\pi^*(F-K+O+P)-e_O$ and on each plane it is $-H_{\rm pl}$. Its pushforward to $X$ is $q_X(c+d)$: on the K3 summand the functional is represented by $2(F-K+O+P)-\sum D_i=c+d$ and on $\delta$ its value is $2+1-3=0$. The normalization sequence gives $\chi(\mathcal O_U)=2+3-3=2$. By RR for the lci immersion (or componentwise RR and subtraction of the three conics),
\[
 \operatorname{ch}_2(\mathcal O_U)=[U],\quad \operatorname{ch}_3(\mathcal O_U)=-q_X(c+d)/2,\quad
 \int v_4(\mathcal O_U)=\chi(\mathcal O_U)-\int_U c_2(X)/24=0,
\]
where $v=\operatorname{ch}\sqrt{\mathrm{td}}$ and subscript $j$ denotes cohomological degree $2j$. Finally $\chi(I,I)=3-2\cdot2+20=19$. Simplicity, actual rigidity and Serre duality on $X$ give
\[
                 \operatorname{ext}^2(I,I)=17.                 \tag{1}
\]

## 3. The necessary extended operator

Use $\widetilde H=\mathbf Q\alpha\oplus H\oplus\mathbf Q\beta$, $q(\alpha,\beta)=-1$, with the two new vectors null, perpendicular to $H$ and of extended type $(1,1)$. Put $T_{xy}=xy^*+yx^*$ on this full space. In degree two of the symmetric algebra, flatly identify cohomology, after degree-wise Tate shifts, with trace-free symmetric tensors. The precise map [Taelman, Proposition 3.5](https://arxiv.org/html/1906.08081v5#S3.Thmtheorem5) is
\[
 \Psi(1)=\alpha^2/2,\quad \Psi(x)=\alpha x,\quad
 \Psi(xy)=xy+q(x,y)\alpha\beta,\quad
 \Psi(q_X x)=\beta x,\quad \Psi([\mathrm{pt}])=\beta^2.
\]
Indeed multiplication by $x$ acts by the derivation $\alpha\mapsto x$, $y\mapsto q(x,y)\beta$, $\beta\mapsto0$; applying it four times to $\alpha^2/2$ gives $3q(x,x)^2\beta^2$. In particular a factor $1/2$ on the **point** would be wrong. Under $T$ we can work modulo scalar operators, or equivalently modulo the full inverse tensor, not by equating $\alpha\beta$ with $q_H^\vee/2$ in the trace-free subspace.

Take $A=T_{\Psi(-v(I))}$ up to scalar. For a fourth class $L$ the operator $T_{\Psi(L)}$ is $B_L$ extended by zero on the null axes, minus $(\operatorname{tr} B_L/25)1$ on all of $\widetilde H$, by the formula for $xy$. Since $\sqrt{\mathrm{td}}=1+(5/4)q_X+(25/32)[\mathrm{pt}]$, choosing ordinary block $B$ means adding the scalar $17/10$ to $T_{\Psi(-v(I))}$. Indeed the ordinary block before that addition is $B-[(5/4)+(40-23\cdot5/4)/25]1$, since $\operatorname{tr}B_{q_X}=23$. Equivalently the displayed $A$ has trace $40+2(5/4)=85/2$, while the initial representative is trace-free. The old $40/25$ would miss $1/10$. The resulting $A$ agrees with $B$ on $(c,d)^\perp\subset H$, and in $(\alpha,c,d,\beta)$ is
\[
 A_4=\begin{pmatrix}5/4&0&0&1\\1/2&3&0&0\\1/2&0&2&0\\25/16&1&1&5/4\end{pmatrix}.
\]
For example the mixed lower entries are from $-\beta(c+d)/2$ under $T$, not the adjoint of an independently chosen correspondence. Direct expansion gives $\det(xI-A_4)=(x-5/2)p(x)$ with remaining eigenvector $r=\alpha-c+d+(5/4)\beta$, $q(r,r)=-13/2$. Hence
\[
 \widetilde H=R\perp W',\qquad R=\mathbf Q r,\qquad W'=\ker p(A),\qquad \dim_E W'=8 .
\]
On $W'$ let $b$ act by $A$. The $E$-form $h$ with $\operatorname{Tr}_{E/\mathbf Q}h=q$ exists and is nondegenerate by self-adjointness and trace duality ($\operatorname{Tr}(u h(x,y))=q(ux,y)$ for every $u\in E$).

The signatures of $h$, in decreasing root order, are
\[
                       (3,5),\quad(0,8),\quad(1,7).             \tag{2}
\]
On $V$ they are $(2,4),(0,6),(0,6)$ since its positive period lies in the first eigenspace. On the $B_5$ cubic part the $q$-square of the projection of $\delta$ to a root $x$ is $-2(x-1)(x-4)/p'(x)$ by applying $[B_5^2+(x-5)B_5+(x^2-5x+6)]/p'(x)$ to $\delta\perp c,d$. This is positive only at the largest root. For $A_4$, the square of the spectral projection of $\beta$ to root $x$ is $-(x-2)(x-3)/((x-5/2)p'(x))$, by the $\alpha,\beta$ entry of the resolvent. This is positive only at the smallest. All signs follow already by evaluating $p$ at $0,1,2,3,4$.

## 4. The obstruction rank and genuine local movement

At a period $z$ in the active eigenspace with $q(z,\bar z)=1$, write $D=(z,\bar z)^\perp\subset\widetilde H_{\mathbf C}$. The action by cap of $HH^2(X)$ on homology, in the Todd-corrected HKR realization, is precisely the $(-1,1)$ piece of the extended orthogonal Lie algebra. In detail, [Taelman §§2.2–2.4, Proposition 2.8 and Theorem 3.1](https://arxiv.org/html/1906.08081v5#S2.SS3) give containment as **operators**, not just an abstract Lie isomorphism. Each operator has that Hodge shift in the degree-wise regrading. Contraction with a holomorphic volume form is faithful on the inputs; $HH^2$ has dimension $1+21+1=23$ by the symplectic identification. This is also $\dim D$, the dimension of the piece consisting of
\[
 N_x z=x,\quad N_x u=-q(x,u)\bar z\quad (u\in D),\quad N_x\bar z=0,\quad x\in D.
\]
On a symmetric tensor this action is commutator with the self-adjoint operator. As $A$ preserves $D$ and is $b_{\rm act}$ on $z,\bar z$, $[N_x,A]=0$ iff $Ax=b_{\rm act}x$. Hence the kernel has dimension $8-2=6$, and the cap rank is **17**. This calculation applies on any nearby period in the active space whenever the corresponding character is represented by an actual object.

Cap with the Hochschild Chern character is the composite of evaluation into $\operatorname{Ext}^2$ and the boundary-to-bulk map; see [Perry, Lemma 4.4](https://arxiv.org/html/2004.03163v3#S4.Thmtheorem4), [IX.73b §§1–2](../reviews/ix-one-excess-audit.md) for the HKR correction and adjunction. In particular the homology correction **multiplies** the ordinary character by $\sqrt{\mathrm{td}}$. Equation (1) makes the outgoing map injective. Equivalently its linear Atiyah trace components have zero common kernel. This is a statement about $I$, not about the class of a virtual sum of its components.

Apply [IX.73 §1](ix-higher-trace.md) initially with adjustment zero. Whenever the entire Mukai vector is flat Hodge near the centre the character is too, since the Todd factor is flat and invertible. On the unadjusted locus the argument gives actual untwisted objects and their second Ext dimension cannot increase: the integrable superconnections converge to the initial one, and the elliptic estimate for the endomorphism differential and its adjoint on the complement of its harmonic subspace persists under small perturbation. Orthogonal projection of the new harmonic subspace into the old one is injective. Thus the same rank argument applies there. Alternatively one may retain the actual orbit geometry on an open of the initial two-ball by [the verified two-parameter calculation](../reviews/ix-hilbert-union-audit.md#6-centres-with-transcendental-rank-six). For the second move we use the single-fibre argument, not an assertion of algebraic smoothness of an unpolarized moduli space.

## 5. A trace line and a *movable* algebraic companion

First move only on Hilbert squares. On $V=\mathbf Q(\zeta_7)^3$ the original period lies in $L=V_{\zeta_7}$ of complex dimension three with Hermitian signature $(1,2)$, by the period sign and $q(L,L)=0$. A small neighbourhood of its positive line in $\mathbf P L$ is realized on marked K3s by local Torelli; the complement of $V$ and the exceptional class on the actual Hilbert squares stay algebraic, including the integral hyperbolic plane on $F,F+O$. Positive classes imply projectivity. On this ball the full operator is Hodge since it is self-adjoint and preserves the period line and conjugate. Thus §4 supplies actual objects after shrinking. One need not assume that $g$ is a geometric automorphism on a larger ordinary locus.

Take a period from a $\mathbf Q(\zeta_7)$-line in $V$. Such lines are dense on the ball by density in the active complex embedding. Its trace space $P_0$ is nondegenerate; the period and conjugate exhaust the active part and the others are negative. The perpendicular is algebraic, and no nonzero rational vector of the line is perpendicular to the period, by its nonzero conjugate component. Thus $P_0$ is exactly the rank-six transcendental part there. In $W'$ its $E$-orthogonal complement has signatures $(1,5),(0,6),(1,5)$, and represents
\[
                a=26/f'(\theta)
\]
over $E$. Indeed $a$ has signs $(+,-,+)$; adjoining $\langle-a\rangle$ gives an isotropic form at every real and finite place by the finite local bound four, hence globally by Hasse–Minkowski. The original space is anisotropic over $E$ by its definite middle place, so the new coordinate is nonzero. See [Schulze-Pillot, Theorems 5.31 and 6.1](https://arxiv.org/html/2008.12847v2#Ch5.Thmtheorem31). Fix such a vector $v$ and put
\[
       P=R\perp Ev,\qquad W''=P^\perp\subset\widetilde H .
\]
Both spaces are $A$-stable. By Lagrange interpolation $\operatorname{Tr}(Q(\theta)/f'(\theta))$ is the coefficient of $T^2$ in $Q\bmod f$. Thus $v,(\theta^2-3/2)v$ are null with pairing 26; $(\theta+1)v$ is perpendicular of square 26. This is why this choice works: $R=\langle-13/2\rangle$, so $P\simeq U_{\mathbf Q}^2$ is split, and $W''$ has $E$-signatures $(2,5),(0,7),(0,7)$. Moreover
\[
 w_*=(\theta+1)v+2r,\qquad q(w_*,w_*)=0,\qquad q(w_*,Aw_*)=78-65=13 .          \tag{3}
\]
Here the final 78 comes from $(T+2)(T+1)^2\bmod f$. Using $v$ alone would not give the nonzero last pairing.

Write $B_x(k,y,l)=(k,y+kx,l+q(x,y)+kq(x,x)/2)$ in extended coordinates. The **full** integral lattice needed in [Taelman §§9–10](https://arxiv.org/html/1906.08081v5#S9) is
\[
   \Lambda=B_{-\delta/2}(\mathbf Z\alpha\oplus H^2(X,\mathbf Z)\oplus\mathbf Z\beta).
\]
The two signs give the same lattice because $B_\delta$ is integral, not the same shifted $\alpha$. Its discriminant group has order two with nonzero value $-1/2\bmod 2\mathbf Z$. Thus the primitive generator $w=\lambda w_*$ of $\mathbf Qw_*\cap\Lambda$ has divisibility one **in the full lattice**: otherwise its divided vector gives a nonzero isotropic discriminant class. It is essential to get such divisibility also in the algebraic lattice.

On $L$ the equations of orthogonality to $Ev$ are at most one linear condition, since $A$ acts by $b_{\rm act}$ there. Also $R\perp L$. The resulting $L_0=L\cap P^\perp$ has dimension at least two and contains the chosen positive period $z_0$. Choose $d_0$ of negative norm Hermitian-perpendicular to $z_0$ in $L_0$, and let $d_{\mathbf R}=d_0+\bar d_0$. Its functional on $L_0$ vanishes on $z_0$ but is not zero. Choose $u_N\in\Lambda$ with $q(w,u_N)=-1$ and $u_N=N d_{\mathbf R}+O(1)$ for positive integers $N\to\infty$: the integral solutions are a translate of a full lattice in $w^\perp$. The hyperplanes they cut on $L_0$ thus tend to a hyperplane through $z_0$ and contain positive lines arbitrarily close to it (subtract a suitable multiple of $d_0$ from $z_0$). Choose one in the initial open. At this new Hilbert square $X_*$ both $w$ and $u_N$ are algebraic and $P$ remains algebraic. We have solved algebraic divisibility by moving the centre, **not** by assuming an integral splitting of a rationally chosen plane. The output need not still have transcendental rank six.

## 6. Changing the actual object; the normalized ordinary slice

The algebraic lattice is $B_{-\delta/2}(\mathbf Z\alpha\oplus\mathrm{NS}(X_*)\oplus\mathbf Z\beta)$ since $\delta$ remains algebraic. It contains two integral hyperbolic planes: the shifted null axes and the plane on $F,F+O$. The primitive nulls $w,\beta$ have divisibility one and zero divided discriminant class there. By [Gritsenko–Hulek–Sankaran, Proposition 3.3(i)](https://arxiv.org/pdf/0810.1614) they are equivalent by a word in Eichler transvections. Such a word extends by the same formulas to the full lattice, fixes the transcendental part and is determinant one and positive-orientation preserving by real continuity. Denote by $Q$ the resulting integral Hodge isometry, $Qw=\beta$.

By [Taelman, Theorem 10.2](https://arxiv.org/html/1906.08081v5#S10.Thmtheorem2) there is an **actual autoequivalence of this Hilbert square** acting by $Q$ in the extended representation. The ordinary action on the trace-free symmetric square is the symmetric-square action here, since $\det Q=1$ (one can also remove an overall sign by shift). Apply it to the moved object and write $F_*$ for the result, $A_F=QAQ^{-1}$ for the representative for $-v(F_*)$. Semiregularity persists: the Ext dimensions agree, and the commutator computation applies to the conjugated Hodge operator. If $m=\operatorname{rk}F_*$ then
\[
 A_F\beta=m\alpha+c_1(F_*)+s\beta,\qquad -m=q(w,Aw)=13\lambda^2\ne0.
\]
The signs refer to **minus** the character; a negative rank of a complex is allowed. Now $QW''\subset\beta^\perp$ projects isometrically to a rank-21 ordinary subspace $W\subset H^2(X_*)$ since it is nondegenerate. For $x+l\beta\in QW''$, its pairing with $A_F\beta\in QP$ vanishes. Hence $l=q(D,x)$ with $D=c_1(F_*)/m$, and
\[
 B_{-D}QW''=W,\qquad A_0=B_{-D} A_F B_D.
\]
By the derivation formula in §3, this corresponds to multiplication by $e^{-D}$ on the character. There is no fictitious line bundle of fractional Chern class. The rational $D$ is algebraic at this centre. The ordinary $W$, with period in its first place, has $A_0|_W=b$; its ordinary perpendicular $M$ is a rational hyperbolic plane by cancellation from $P\simeq U_{\mathbf Q}^2$.

In the **unpolarized** local period chart of $X_*$ take a small open of the active period quadric of $W$, namely $[z]$ with $q(z,z)=0$, $q(z,\bar z)>0$. This is an ordinary five-dimensional period locus. Use local Torelli for compact irreducible symplectic manifolds ([Huybrechts, §§1–2](https://arxiv.org/pdf/alg-geom/9705025)) and [the corrected projectivity criterion, Theorem 2](https://arxiv.org/pdf/math/0106014): $M$ contains a positive rational class, so all the indicated nearby fourfolds are projective. There is no need to retain the original Hilbert model or any one ample class. Smooth Kähler metrics in the surrounding local chart can be obtained by projecting a central Kähler class off the varying period plane and correcting smooth closed representatives by the minimum-norm $\bar\partial$-solution for the $(0,2)$ part, as in [IX.73b §4](../reviews/ix-one-excess-audit.md). The Hodge number $h^{0,2}=1$ is constant and positivity is open.

For all these periods $A_0$ preserves the period line, conjugate and perpendicular. Hence $-e^{-D}v(F_*)$, and thus $w^c=e^{-D}\operatorname{ch}(F_*)$, are flat Hodge in **all** degrees, whether or not $D$ separately stays Hodge. Apply IX.73 to $F_*$ with rational adjustment $-D$. It gives algebraicity on sufficiently near such fibres $Y$. In fact only the endomorphism complex of the scalar-curvature model is needed: the commutator differential squares to zero, so [Bondal–Rosly, Theorem 3.7 and §4.8](https://arxiv.org/pdf/2211.11112) and projective GAGA give its algebraic character $(w^c)^\vee w^c$ (see [analytic comparison](../reviews/ix-higher-trace-audit.md)). Since $w^c_1=0$, the degree-four term is $2m w^c_2$. Consequently
\[
              J=-[w^c\sqrt{\mathrm{td}_Y}]_4=-w^c_2-mc_2(Y)/24
\]
is induced by a rational codimension-two cycle. In brackets the subscript denotes ordinary degree. The representative in §3 differed from $T_{\Psi(-v(I))}$ by $17/10$ times the identity. It follows that $B_J|_W=b+\gamma$ where
\[
           \gamma=\operatorname{tr}B_J/25-17/10\in\mathbf Q.
\]
Indeed only the degree-four component contributes to the ordinary-to-ordinary block, and the scalar offset is unchanged by conjugation. Not even an algebraic splitting of all of $H^4(Y)$ is necessary.

## 7. The square-two surface and the cycle

No nonzero rational vector of $W$ has zero active component. Its perpendicular cuts a proper analytic locus on the period quadric, which spans the active component. Outside countably many such loci $T(Y)=W$. Let $\Gamma$ be the integral K3 lattice and $h=e+f$ for a null pair of pairing one in an integral hyperbolic summand. The identities
\[
 H^2(Y,\mathbf Q)\simeq\Gamma_{\mathbf Q}\perp\langle-2\rangle,\qquad
 M\simeq U_{\mathbf Q}\simeq\langle h\rangle\perp\langle-2\rangle
\]
give an isometry $h^\perp_{\mathbf Q}\simeq W$ by Witt cancellation. Pull back the period and apply the surjectivity of the marked K3 period map. The resulting K3 $S$ has $\mathrm{NS}=\mathbf Zh$ since $h$ is primitive and no rational perpendicular class besides this line survives. It is projective and the sign may be chosen ample. This constructs surfaces, not just an abstract Hodge structure. For general period results on K3s used here see [Huybrechts, Chapters 6–8](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

The isometry extends, by the indicated complements, to a full rational Hodge isometry $H^2(S^{[2]})\to H^2(Y)$. By [Markman, Theorem 1.1](https://arxiv.org/pdf/2204.00516#page=2) there is an algebraic correspondence $C\in\mathrm{CH}^4(S^{[2]}\times Y)_{\mathbf Q}$ acting this way in degree two. In the degree-reversing case first cup with $c_2(S^{[2]})$ and divide by the specified nonzero rational multiplier. Use the incidence $I_{\rm inc}\in\mathrm{CH}^2(S\times S^{[2]})$ to get the isometric K3 summand: on the double cover by the blowup of $S^2$ its action pulls back to the sum from the two factors. Its fourth power integrates to $3(x^2)^2$ with sign fixed by the period, and it is orthogonal to the exceptional class. Set $L=C\circ I_{\rm inc}$. Taking any cycle for $J$ in §6, form
\[
 Z={}^tL\circ(\Delta_Y)_*J\circ L,\qquad
 \pi_T=\Delta_S-o\times S-S\times o-\tfrac12 h\times h,\qquad
 Z_b=\pi_T\circ Z\circ\pi_T-\gamma\pi_T,                       \tag{4}
\]
where $o$ is any closed point. These are codimension two on the K3 square; for example the middle correspondence on $Y$ has codimension six. For $x,y\in T(S)$ one has
\[
              (Z_*x,y)=\int_Y J (L_*x)(L_*y)=q\big((b+\gamma)L_*x,L_*y\big).
\]
Thus $Z_b$ realizes precisely the field generator on $T$. The inverse of no Hodge-only similarity was used. The formula defines a cycle with choices, not a claim of a canonical representative modulo rational equivalence.

In fact the field is exact at every Picard-one point here. The transcendental Hodge structure is simple, since a complementary summand missing the period is algebraic of type $(1,1)$. Evaluation on the period embeds its endomorphism algebra in $\mathbf C$, and adjunction corresponds to conjugation by pairing period with conjugate. A field strictly containing $E$ has degree divisible by three and dividing 21, so would have degree 21. Its involution would be trivial by odd degree. The two period lines would then lie in the same character space of a rank-one module, which has dimension one, impossible. Compositions of (4) generate $E$. The Künneth components outside $T\otimes T$ of the degree-four Hodge classes on $S^2$ are algebraic by divisors and points, and $T\otimes T$ identifies with $\operatorname{End}_{\rm HS}T$ for its Hodge vectors via cup duality. The other degrees follow by Lefschetz $(1,1)$ and hard Lefschetz.

## 8. Specified periods and precise arithmetic range

In particular the type obtained is the $E$-orthogonal complement of the line $\langle26/f'(\theta)\rangle$ in $(W',h)$ of §3. Isometric choices of that line give the same $E$-form by Witt extension. For any specified degree-two Picard-one $S$ of that type, identify $T(S)$ with $W$ over $E$ and move its period by a rational $E$-isometry into the open from §6. This is possible because the full real orthogonal group at the active place acts transitively and its elements are products of reflections, approximable by reflections in $E$-rational vectors. Use that **moved** period on $Y$ and the resulting actual Hodge isometry for §7. No algebraicity premise is made for a rational change of marking which is not Hodge.

More generally, let a given Picard-one K3 carry self-adjoint $E$ with the indicated active embedding. If its $E$-quadratic space $T$ embeds $E$-isometrically into $W'$, the conclusion holds. Indeed the complementary $E$-line has signs $(+,-,+)$. Represent its coefficient in the algebraic rank-six part of §5 by the same Hasse argument and use Witt cancellation over $E$. The extended rational complement $P$ now has the form $U_{\mathbf Q}\perp\langle h^2,-2\rangle$ by ordinary cancellation, hence has a null line. Choose a null $w_*$ with $q(w_*,Aw_*)\ne0$: rational points on this isotropic smooth quadric are dense by projection from a rational point, and otherwise the quadratic polynomial would be a multiple of the defining form, making the residual operator scalar despite its distinct eigenvalues. From the companion step on, the proof is identical; $M\simeq\langle h^2,-2\rangle$ suffices. For a larger divisor space at a period of the original marked domain, use the same $h^\perp$ and project off the full rational Néron–Severi via its inverse Gram matrix. $E$ preserves the actual transcendental summand since it is self-adjoint and preserves the period line. The argument does **not** infer that two $E$-forms are isometric from having isometric rational transfers, or from matching discriminants alone.
