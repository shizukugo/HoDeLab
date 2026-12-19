# The discriminant-148 threefold before the elliptic-pencil argument

**Verdict.** The threefold input to [IX.150b](ix-cubic-bitangent-ref.md), [IX.150d](ix-theta-adjacent-ref.md) and hence [IX.151](../proofs/ix-elliptic-pencils.md) exists over the stated field. One can prove it without constructing, degenerating or resolving any K3 surface. In fact there are particularly small exact integral matrices. Put
\[
 f(X)=X^3-X^2-3X+1,\quad E=\mathbf Q[t]/(f),\quad O=\mathbf Z[t],\qquad
 a=1-t,\quad c=t^2-t-1.
\]
For a choice of chronological positive meridians (operators act on columns, rightmost first), a symplectic $O$-plane for the variation has rows and operators
\[
 \begin{split}
 &w_1=e,\qquad w_2=e+cf,\qquad w_3=af,\qquad \psi(e,f)=-1,\\
 &T_1=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
 T_2=\begin{pmatrix}1-c&1\\-c^2&1+c\end{pmatrix},\qquad
 T_3=\begin{pmatrix}1&0\\-a^2&1\end{pmatrix}.
 \end{split}                                                    \tag{1}
\]
Here and below $f$ as a basis vector is distinct from the defining polynomial. The fourth operator is $(T_3T_2T_1)^{-1}$. The integral form is $\pm\operatorname{Tr}(\psi/d)$ with $d=5+4t+t^2$, one overall polarization sign. The labelling field for $F[\pi]\setminus0$ is $\mathbf C(\xi)$ with $s=\xi^3+\xi^{-3}$; one label has field $\mathbf C(u)$ with $u=\xi+\xi^{-1}$, $s=u^3-3u$. This is **not** the full two-torsion field. The position of the remaining puncture is determined by a hyperbolic orbifold below, not an arbitrary fourth point of a sphere.

## 1. Producing the arithmetic orbifold, including its generators

The numerical identities used below are
\[
 2a^2+c^2-a^2c=3,\quad N(a)=-2,\quad N(c)=-5,\qquad
 4-a^2=t\big(1+(3+t-t^2)^2\big).                              \tag{2}
\]
They follow by reduction modulo the cubic. It is irreducible by the rational-root test, of nonsquare discriminant $148$, with one negative root in $(-3/2,-\sqrt2)$ and two positive roots in $(0,1),(2,5/2)$. The translate by one is Eisenstein at two, and no odd prime square divides $148$; thus $O$ is maximal, $(2)=(\pi)^3$, $\pi=4+t-t^2$ of norm two, $(a)=(\pi)$. The different has totally positive generator $d=f'(t)(t^2-2)$: the second factor is a unit and $d=(t+2)^2+1$. The trace form $\operatorname{Tr}(xy/d)$ has orthonormal basis
\[
 u_1=1,\quad u_2=1+t,\quad u_3=2-t^2.
\]
For instance, compute the trace of $x/d$ as the coefficient of $t^2$ in $x/(t^2-2)$ reduced modulo the cubic, by Lagrange interpolation. Reduction modulo $\pi$ is the sum of coordinates 1 and 3 in this basis.

Use $B=(-1,-t)_E$ with $i^2=-1$, $j^2=-t$, $ij=-ji$, $q=\operatorname{nrd}$ and $b$ its full polar form. It is split at the negative root and definite at the others. On $T=B^0$ set $Q=4-a^2$, $J=(1+(3+t-t^2)i)j$, so $J^2=-Q$. Take
\[
 r_1=i,\qquad r_3=(ai+J)/2,\qquad
 r_2=\tfrac c2 i+\frac{a(2-c)J-2iJ}{2Q}.
\]
The orthogonal basis $i,J,iJ$ has norms $1,Q,Q$. Using $Q(4-c^2)=a^2(2-c)^2+4$ gives $q(r_i)=1$ and
\[
 B_0=(b(r_i,r_j))=\begin{pmatrix}2&c&a\\c&2&a\\a&a&2\end{pmatrix},
 \qquad \det B_0=2,\qquad \operatorname{trd}(r_3r_2r_1)=1.            \tag{3}
\]
Indeed in the last trace only the term $J(iJ)i$ contributes. In particular the half-turn product has projective order three.

These elements belong to one maximal order, not just three separately chosen orders. Put $\gamma=r_3r_2r_1$. All words in the $r_i$ have integral reduced trace, since $r_i^2=-1$ and $r_ir_j+r_jr_i=-b(r_i,r_j)$ reduce to ordered words of length at most three. The $O$-span of $r_1,r_2,r_3,\gamma$ is perfect for $b$: its determinant is $2\cdot(1/2)=1$ since the scalar projection of $\gamma$ is $1/2$. The algebra generated over $O$ by the $r_i$ lies in this span's dual by the word calculation, hence equals the span. It is a maximal order $R$, since any overorder likewise pairs integrally with it. Its trace-zero submodule has basis the three $r_i$. These checks prove the arithmetic claims used here without looking up a signature or imposing a strong approximation hypothesis on the graph group.

Here is a geometric verification of the precise quotient. At the split embedding the $r_i$ act on $\mathfrak H$ by half-turns $H_i$ about distinct points. In the hyperboloid description the centres are the unit timelike rays of the $r_i$ in $T$ (conjugation fixes $r_i$ and negates its orthogonal). They are not collinear by (3). Let $X$ be the fixed point of $H_3H_2H_1$, $Y=H_1X$, $Z=H_2Y$, so $H_3Z=X$. No two vertices coincide: otherwise two distinct half-turns have a product fixing an interior point, whereas their product is a nontrivial translation along the line of centres. They are not collinear since the three centres are their side midpoints. The triangle $XYZ$ has angle sum $2\pi/3$: its product rotation at $X$ has angle up to sign equal to that sum modulo $2\pi$. Indeed transport the ray $XY$ by $H_1$ to $YX$, turn through the interior angle to $YZ$, transport by $H_2$ to $ZY$, turn to $ZX$, transport by $H_3$ to $XZ$ and turn back to $XY$. All three turns have the same sense. The sum is in $(0,\pi)$ and the rotation has order three.

Identify the two halves of each side by its half-turn. The resulting compact oriented sphere has a cone of angle $\pi$ at each midpoint and angle $2\pi/3$ at the common vertex (one face, three edges, four vertices). Its area is $\pi/3$. Write $\Gamma=R^1/\{\pm1\}$. This group is discrete: the other two real norm-one groups are compact, and $R$ under all embeddings is a lattice. Projection to $\Gamma\backslash\mathfrak H$ factors through the glued sphere and is open, including at the vertices: the developed sectors there fill a sector of angle $2\pi/3$ and its endpoint rays are paired by the product rotation. Likewise the two halves of a side develop to opposite sides of a line and the midpoint has its half-turn. Compactness and connectedness give surjectivity. The quotient area is therefore at most $\pi/3$.

A finite stabilizer of order $m>1$ has a generator with a lift of trace $\pm 2\cos(\pi/m)$. This trace generates a Galois real cyclotomic subfield of the nonnormal cubic $E$, hence is rational and integral. Only $m=2,3$ occur. By orbifold Gauss–Bonnet the smallest positive area for a compact quotient with these orders is $2\pi/6$, attained only for $(0;2,2,2,3)$: three cones on a sphere do not suffice, four require at least one order three, and positive genus gives a larger minimum. Equality of areas shows the triangle is a fundamental polygon up to its edges (overlapping interiors would waste positive area). In particular the half-turns generate $\Gamma$: a path between interior translates avoiding vertices crosses successive paired sides. Radial paths from an interior base point to the three midpoints give a peripheral system, with the vertex cone the fourth puncture. Order the midpoints cyclically with the marked third one last; reversal if necessary interchanges the first two, leaving (3) unchanged and at most changing the choice of sign of the order-three lift.

This constructs a maximal order allowed in [IX.144 §2](../proofs/ix-half-join.md). Even if one prescribes another maximal order, they are conjugate: the Minkowski bound $6\sqrt{148}/27<3$ and the principal prime above two give class number one, and $-1,t,t-2$ realize independent signs. Thus also the narrow class number is one; apply Eichler's ideal class theorem in the indefinite case and the surjection from ideal classes to types of maximal orders ([Voight, *Quaternion Algebras*, §§17.4, 17.8, 28.4–5](https://jvoight.github.io/quat-book-v1.0.5.pdf)). This last comparison is not needed for existence. If orientation of the split identification is reversed, use the conjugate disk, with the same midpoint calculation.

## 2. Identification of the signed disk and its coordinate

At $\pi$ one has $R/\pi R=M_2(\mathbf F_2)$: both entries of the quaternion symbol are units at every odd prime, so those places split, and reciprocity gives splitting at the unique dyadic prime. Use the split maximal-order description locally. In the trace-zero space over $\mathbf F_2$ the polar radical is the scalar line. By (3) and the integral basis, $\bar r_3=1$ and $\bar r_1,\bar r_2$ are distinct nonscalar involutions. Thus reduction gives all $\mathrm{SL}_2(\mathbf F_2)=S_3$ and the vertex gives a 3-cycle. The completed kernel cover has branch orders $2,2,1,3$ over the four cones, hence genus zero by Riemann–Hurwitz. Write its coordinate as $\xi$ with deck generators $\xi\mapsto\omega\xi,1/\xi$ ($\omega$ a primitive cube root). The coarse quotient coordinate is
\[
 z=\xi^3+\xi^{-3},\quad \{b_1,b_2\}=\{2,-2\},\quad b_3=\xi_0^3+\xi_0^{-3},
\]
where $\xi_0$ is any of the six points over the third midpoint. This free orbit ensures $b_3\ne\pm2,\infty$. No other cross-ratio condition is needed.

On the complement of the four points take the adjoint on $T$ times the character negative around all four. In particular
\[
 M_i=-\operatorname{Ad}r_i=1-r_i b(r_i,-),\qquad U=M_3M_2M_1=-D,
 \qquad D=\operatorname{Ad}(r_3r_2r_1).
\]
Infinity is $U^{-1}$, of order **six**, not three. This is a local system on the punctured sphere, not an order-six lift of a representation of the order-three orbifold relation. Give $T_{\mathbf Q}=\operatorname{Res}_{E/\mathbf Q} T$ its weight-two Hodge structure with positive plane at the active embedding defined by the holomorphic null line
\[
 \ell_\tau=\mathbf C\binom{\tau}{1}(1,-\tau),\qquad \tau\in\mathfrak H,
\]
all other real factors being $(1,1)$. Use $-\operatorname{Tr}(b/d)$, in K3 intersection signs. The real plane is positive since the determinant of the sum with the conjugate is $-4(\Im\tau)^2$; its orthogonal is negative. Transversality follows by differentiating isotropy. The sign twist does not affect equivariance of the line. At an order-two point the limiting line is perpendicular to its centre $r_i$, so $M_i$ fixes the **vector** on that line. Without the extra sign this would fail.

This is exactly the ternary system of [IX.149 §2](../proofs/ix-torelli-neck.md) and [IX.150 §§2–3](../proofs/ix-bitangent-return.md). Indeed the graph $(\xi,\omega\xi)$ modulo simultaneous deck transformations allowing exchange is parametrized by the above quotient: even transformations preserve the ordered graph, odd ones restore it by exchange. Upstairs $(\tau,\gamma\tau)$ has period $\binom\tau1(1,-\gamma\tau)\gamma$ proportional to the displayed vector in the coordinate $Z\gamma$. The induced projective transformations on the conic are precisely those of $\Gamma$ on the first parameter. For odd deck transformations the first parameter after exchange includes the rotation from the second entry; composing by that fixed inverse rotation still runs over the odd coset. The two transposition points are the exchanges and the free orbit gives one *simultaneous* elliptic loop. The linear reflection lifts on $T$ are uniquely the ones above, as the conic spans and the period vector must be fixed. In particular neither the scalar axis of the original quaternion coordinates nor a choice of a K3 chamber enters this argument.

## 3. Producing weight one without a K3 model

Let $S=\mathbf P^1_s\setminus\{b_1,b_2,b_3,\infty\}$, and form
\[
 W_s=H^1(\mathbf P^1_z,j_*(T_{\mathbf Q}\otimes\chi_{z-s}))(1),
 \qquad \chi_{z-s}: w^2=z-s,                                   \tag{4}
\]
where $j$ omits all singularities, including $s$. Use a fixed finite normal level cover $C_0\to\mathbf P^1_z$ of degree $l$ killing the linear local inertias of orders $2,2,2,6$ with those exact ramification indices. For example reduce the integral representation on $R^0$ modulo a sufficiently large rational prime distinguishing the finitely many nonidentity powers involved and complete the kernel cover. Its group is $G$. After pullback the period variation extends over $C_0$ by the disk charts, including the possibly further ramified chart at infinity. The period line $\mathscr L$ has degree $l/6$: for the untwisted adjoint it is the orbifold canonical line (conjugation on the displayed generator multiplies by $(c'\tau+d')^2$ for bottom row $(c',d')$), of degree $-2+3/2+2/3$. The finite sign costs zero degree, equivalently compare the squares of the lines across all charts. Also $\deg K_{C_0}=l/3$ by ramification.

Normalize $C_0$ in $w^2=z-s$ to obtain $C_s$. These curves form a smooth proper family over $S$: the $l$ simple moving zeros are étale over the base and the poles of order six have a square removed locally, leaving an invertible unit. The new double cover is connected by simple branching. The group is $G\times\mu_2$ over the $z$-sphere, with $G$ fixing $w$. Finite pushforward and the projector to $G$-invariants and negative deck sign give
\[
 W_s(-1)=H^1(C_s,T_{\mathbf Q})^{G,-}.
\]
Indeed this identification on ordinary points extends by inertia invariants at the branch points (sections upstairs over small disks are exactly flat sections there). It works in families; there is no freedom to tensor by a sign in $s$.

Use the compact polarized Hodge theorem with coefficients, including strictness for the filtered de Rham complex ([Sabbah–Schnell, Ch. 4, Thm. 4.2.19 and Remarks 4.2.21](https://perso.pages.math.cnrs.fr/users/claude.sabbah/MHMProject/mhm_chap4.pdf#page=12)). This requires only smooth compact curves with a nonsingular polarized variation. It gives a polarized weight-three structure before twisting, with flat cup pairing, $E$ self-adjoint, and the finite projector a Hodge projector. The top type comes from sections of $K_{C_s}\otimes\mathscr L$ with $\mathscr L$ pulled back. Its degree is $2l/3+l+2l/6=2l$. At the $3l$ points above the three finite cones every invariant section vanishes: a stabilizer has differential $-1$ and acts by $+1$ on the period line. Thus $(3,0)$ and conjugately $(0,3)$ vanish. This step would not follow from the rank of the local system alone.

For clarity, holomorphic variation needs no open-curve Hodge assertion. Apply relative hypercohomology to $F^2$ of the relative de Rham complex and project as above. Its direct images are coherent by the termwise proper direct image spectral sequence (differential linear over the base). Multiplication by a local base parameter and restriction to the fibre give the base-change exact sequence. In degrees 0 and 2 the projected fibre hypercohomology is zero by filtered injectivity and vanishing for the full complex: the moving sign kills invariants and dually coinvariants. Thus the degree-two direct image vanishes by Nakayama, the degree-one direct image is torsion free and commutes with restriction. Filtered injectivity on every fibre makes it a holomorphic subbundle of the ordinary flat bundle by relative de Rham comparison. After twisting, this is $F^1$ of a polarized weight-one variation; transversality is automatic. All this works on **all** of $S$.

## 4. Recovering the rows and their lattice

Here is the sign and relation check for (4), to avoid assuming a three-row summand of a larger integral lattice. Work over $E$ in oriented parabolic homology, identified with parabolic cohomology by duality on a punctured surface. Use old chronological meridians $p_1,p_2,p_3$ followed by the moving meridian $b_*$ acting by $-1$. With $D_i=M_i-1$, a loaded cycle on this free graph has old loads $v_i$ and moving load $\sum_i D_i v_i/2$ by its boundary. Quotient by boundary cycles (ordinary-to-relative image); at the old points this leaves labels $D_i v_i=x_i r_i$, and the moving boundary contributes none. Infinity imposes
\[
 (x_i r_i)_i=(D_iM_{i-1}\cdots M_1 y)_i,\qquad y\in\ker(1+U)=\ker(1-D).
\]
This is one nonzero relation: its labels sum to $-2y$ and $D$ has one fixed line. Thus the rank is two over $E$.

For the parameter meridian about $b_i$ put the moving loop just after $p_i$. The positive full twist drags the two tails around the pair, conjugating both chronological words by $h=p_i b_*$. A loaded conjugate $hph^{-1}$ contributes $h(v)+p(M_hv)-h(M_pv)$ since the local actions commute. Substituting $M_h=-M_i$ and the moving load gives new old load $-M_i v_i+\sum_{j\ne i}D_j v_j$ in this adjacent ordering. To obtain that ordering from the original interchange $(p_j,b_*)\mapsto(b_*,b_*^{-1}p_j b_*)$ for $j>i$: each such old load changes sign. The observation point is outside the pushes so its coefficient incurs no sign. Thus on unit rows $w_i$ the operators are $T_i z=z-\psi(w_i,z)w_i$, with $\psi(w_i,w_j)=b(r_i,r_j)$ for $j<i$, its negative for $j>i$, and zero diagonal. This also derives the convention of [IX.146a §4](ix-sixfold-lattice-ref.md) with the smaller infinity kernel.

Indeed writing $G_0$ for the lower unitriangular matrix with entries $b(r_i,r_j)$ below the diagonal, the skew matrix is $G_0-G_0^t$. Under $S_0 x=\sum x_i r_i$, application of consecutive reflections subtracts $S_0 y$ with $G_0 y=B_0x$ by forward substitution. Hence $S_0^{-1}DS_0=G_0^{-1}G_0^t$ since $U=-D$ and $B_0=G_0+G_0^t$. The radical is precisely $S_0^{-1}\ker(1-D)$, the infinity relation by the label sum. With (3) this is $a w_1-a w_2+c w_3=0$. Set $e=w_1$, $f=(w_2-w_1)/c=w_3/a$. Since $(a,c)=O$ by their norms, the **row sum** $\Lambda=\sum O w_i$ is exactly $Oe+Of$ and $\psi(e,f)=-1$. This proves (1); we are choosing a principal lattice in the rational variation, not identifying it with an unprojected integral cup lattice.

In particular $R_*=T_3T_2T_1$ has determinant one and trace $2-c^2-a^2(2-c)=-1$ by (2). So $R_*^2+R_*+1=0$, including integrally. At the first two cusps the rows are primitive; at the third the row is $a$ times primitive, generating the ideal $(\pi)$ along that line. The actual image of $T_3-1$ is $a^2 Of$, not $a Of$.

## 5. Principal polarization, algebraicity, exact monodromy

The rational algebraic monodromy is $\operatorname{Res}_{E/\mathbf Q}\mathrm{SL}_2$. In fact the Zariski closure contains the one-parameter groups of $T_1,T_3$ by taking integer powers, so its Lie algebra contains $E_{12}$ and $a^2 E_{21}$. Brackets give $a^2(E_{11}-E_{22})$ and then all positive powers of $a^2$ multiplying both root vectors. These powers span $E$: $a^2$ is not rational by its norm 4 and the extension is cubic. This gives the whole Lie algebra, and the ambient restriction of scalars is connected. Over $\mathbf C$ the group is $\mathrm{SL}_2^3$ on three independent planes, unchanged upon finite base change; its rational commutant is exactly $E$. In particular no independence assertion about the two limbs of a smoothing is needed.

The trace pairing $\operatorname{Tr}(\psi/d)$ on $\Lambda$ is unimodular by the different. A rational flat polarization of §3 must be $\operatorname{Tr}(h\psi/d)$ for $h\in E^\times$ by the commutant. The signs of all $h_\sigma$ agree. Indeed in each real plane use the same upper-half-plane convention for the polarized line and a symplectic basis with second vector $w_1$. The translation parameter around the first cusp is $d_\sigma/h_\sigma$ up to one common sign, by (1) (the inverse convention for flat marking reverses all three). For a holomorphic map to the upper half-plane with translation $b\ne0$ around a positive meridian, $\exp(2\pi i\tau/|b|)$ descends to a bounded nowhere-zero function on the punctured disk and has winding $\operatorname{sign}(b)$. Its removable extension cannot give negative winding. This proves the sign assertion. Since $E$ acts by Hodge maps, rescaling each orthogonal real plane by a positive constant preserves polarization. One overall sign of the unimodular form therefore works, not just a polarization up to isogeny.

By [Deligne, *Théorie de Hodge II*, (4.4.3)](https://www.numdam.org/item/PMIHES_1971__40__5_0/) on the dual integral homological data there is an abelian scheme $F/S$ with principal polarization morphism and the full self-adjoint $O$-action over $S$. The principal form identifies the two dual monodromy descriptions. No choice of a global symmetric theta divisor is required. Any geometric generic endomorphism spreads over a finite covering after shrinking, hence commutes with the connected group just proved. Its rational algebra is therefore exactly $E$ and its integral ring exactly the maximal order $O$. In particular $F_{\overline{\mathbf C(s)}}$ is simple. The rank of each finite logarithm is three over $\mathbf Q$; the positive monodromy forms modulo saturated kernels are the trace metric on $O,O,aO$ respectively, by (1) and primitivity. These are $I_3,I_3,\langle2,2,1\rangle$ using $u_1\pm u_3,u_2$ on $\pi O$. Thus all three semistable toric ranks are three by the usual weight-one monodromy description. The fourth inertia has order three and no fixed vector even modulo two. This is geometric monodromy, not a claim that the integral image is all of $\mathrm{SL}_2(O)$.

## 6. Which finite field is actually labelled?

Write $k=\mathbf C(s)$, $M=\Lambda/2\Lambda=F[2]$ by the principal identification, $U_0=\pi^2 M=F[\pi]$. This plane is isotropic and $U_0^\perp=\pi M$. The reduction of (1) on $U_0\simeq\Lambda/\pi\Lambda$ gives two different transpositions and identity. More precisely $w_i\mapsto r_i\bmod\mathbf F_2 I$ identifies this representation with the polar quotient of the trace-zero matrices modulo $\pi$: the first two are bases, the third is zero, and the reflection and shear formulas coincide since signs disappear. Thus the normal cover is exactly the kernel cover of §2 on the parameter copy $z=s$. Equivalently the permutations of the four meridians determine the same $S_3$ quotient up to conjugacy. By finite étale continuation,
\[
 k(U_0)=\mathbf C(\xi),\qquad k(h)=\mathbf C(\xi+\xi^{-1})\quad(0\ne h\in U_0)
\]
for a choice of inversion fixing the selected label; the three individual subfields are conjugate. In particular the label cover is a rational cubic, not a Galois cubic.

On $M$, $T_3$ is the binary symplectic transvection in $\pi^2 f$ since $(a^2)=(\pi^2)$ and $x\mapsto\operatorname{Tr}(\pi^2x/d)\bmod2$ is the nonzero functional on $O/\pi$ by perfection. Its conjugates supply all three directions of $U_0$. The three transvections commute and are independent: in maps $U_0^*\to U_0$ their symmetric matrices $hh^t$ are independent. Their normal subgroup has order eight; modulo it the first two involutions have product of order dividing three by $R_*^3=1$, and the action on $U_0$ forces quotient $S_3$. Thus $[k(F[2]):k]=48$. On $M/U_0$ instead, $T_3$ dies and the further quotient $M/\pi M$ still sees $S_3$, so the kernel is exactly the same as on $U_0$. A quadratic twist of $F$ changes none of these statements.

For the bitangent interpretation, the classical genus-three Schottky theorem gives a geometric Jacobian by indecomposability. The hyperelliptic alternative would realize the two-torsion by even subsets of eight letters modulo complements; this permutation representation is faithful on pairs, and every order-three permutation fixes two letters, impossible for $R_*$. Strong Torelli makes the possible descent sign invisible here; [Serre descent as stated by Lachaud–Ritzenthaler–Zykin, Thm. 1.1.1](https://arxiv.org/abs/0802.4017) gives a smooth plane quartic over $k$ whose polarized Jacobian is a quadratic twist of $F$. No claim that this twist is trivial is needed. Its automorphism group is trivial: polarized units of the totally real field are $\pm1$, projectively trivial on the canonical plane.

In the two coefficient triples of $e,f$ in the trace basis, $T_1:(X,Y)\mapsto(X+Y,Y)$ and $\pi^2$ is $p=(1,0,1)$ modulo two. The odd forms $X\cdot Y+(1,1,1)\cdot X+b\cdot Y$ for $b=(1,0,0),(0,0,1)$ differ by pairing with $v=(p,0)$ and both restrict to $U_0$ with kernel $\mathbf F_2v$. They are fixed by $T_1$; of the three transvections above only the $v$-transvection interchanges them, the others fixing them. Thus the unordered pair has stabilizer exactly the preimage of the label stabilizer, since its difference recovers $v$. Via the usual odd-theta/bitangent correspondence this recovers [IX.150 §4](../proofs/ix-bitangent-return.md) on the same cubic field.

## 7. Boundary between this input and the genus-four argument

For clarity, the marking for the elliptic quotient is not inferred merely from the existence of a cubic orbit of bitangents. Use the **geometric** output of [IX.150d §§3–7](ix-theta-adjacent-ref.md): a ramified double cover $C\to B$ of genera four and one with three equivariant two-point branch blocks indexed by $U_0\setminus0$, whose Prym is a twist of $F$ with induced polarization $\mu=2/\pi^2$ relative to the principal one. This is a separate theta-intersection and descent assertion, not a consequence of a monodromy matrix. Given it, the identification of the fields can be checked as follows.

Pullback of $JB$ is injective (a nontrivial degree-zero line and its tensor with the inverse branch half-bundle have no sections), and the norm kernel is connected by duality. The intersection of the two complementary factors is $JB[2]=\ker\lambda_P=F[\pi]$, since norm after pullback is doubling and $(\mu)=(\pi)$. Thus $k(B[2])=k(U_0)$, and $j(B)$ is nonconstant, since an isotrivial elliptic curve has cyclic origin-preserving twisting group over complex constants. On $P[2]/\ker\lambda_P=M/U_0$ the induced form is $\langle x,\mu y\rangle$. This quotient is the even subsets of the six branch points modulo complements: subtract from the ramification subdivisor the pullback of a half of the corresponding divisor class on $B$, modulo pullbacks of $JB[2]$. The full set is zero by the branch half-bundle, and a pulled-back subdivisor class has constant stabilizer sign at all fixed points, whereas the natural linearization has minus sign precisely on the subset. This proves injectivity modulo complements and hence bijectivity by dimension. Pairing is intersection cardinality modulo two: for two-point subsets half the difference of the two lifts of an arc gives the class in Abel coordinates (subtract half the transfer from one lift); interior crossings lift twice, shared endpoints once. This also shows the permutation action is faithful, since pairs are distinguished.

The group on these six points is therefore exactly $S_3$, mapping isomorphically to its block action. A transposition that also exchanged the two points in the fixed block would be three disjoint swaps; then $(x,T_1x)=0$ for every even subset by counting intersections. Instead take $\psi(w_1,x)=1$ and obtain $\operatorname{Tr}(\mu/d)=15\equiv1\pmod2$ from $\mu=2-7t+3t^2$. The fixed block is fixed pointwise. Both branch triples consequently split over the **same** $\mathbf C(\xi)$ and each point over its own cubic label field. This last deduction uses the stated geometric output; the threefold and all its monodromy, integrality and torsion assertions above do not depend on it.

The essential non-elementary existence inputs for the threefold are the compact Hodge theorem with coefficients and algebraization of polarizable integral weight one. The remaining uniformization is supplied by the explicit triangle, with standard local quaternion arithmetic for comparison to the level coordinate. No rigidity assumption on a four-punctured system, K3 Torelli or ADE descent, uniruledness, stable sixfold limit, or Hodge-to-cycle theorem is required. This argument does not on its own verify the distinct pencil monodromies or the K3 return.
