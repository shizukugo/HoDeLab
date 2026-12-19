# IX.88a · The conductor-nine Hilbert types, their algebraic placement and the mirror comparison

Geometric input and the integral special placement: [IX.88](../proofs/ix-nine-orbit.md). $K$ here denotes a field, not the rank-six vertical summand there.
Use ordinary K3 cup signs, **full** squares, the determinant of the symmetric matrix giving that square modulo squares, and $s_v(\langle a_i\rangle)=\prod_{i<k}(a_i,a_k)_v$. Write $H$ for a hyperbolic plane, $\sim$ for equality of square classes, and $\operatorname{Tr}$ for transfer from $E$ to $\mathbf Q$. For a self-adjoint action the $E$-form is characterized by $\operatorname{Tr}(a h(v,w))=q(av,w)$ for every $a\in E$.

## 1. Result

Put
\[
 t=2\cos(2\pi/9),\quad E=\mathbf Q(t),\quad f(X)=X^3-3X+1,
 \quad t_1=t,\quad t_2=t^2-2,\quad t_4=t_2^2-2.
\]
Use the active embedding $t\mapsto 2\cos(2\pi/9)$; label the other two by $t\mapsto t_2,t_4$ in that order. For a specified Hodge action this determines the field identification. Set
\[
 u=-t_4,\qquad V_0=\langle u,u,-1,-1\rangle,
 \qquad x=t_j,\quad \Delta_j=(1-x)(5x-1),\quad j\in\{1,2,4\}.
\]
Thus $u$ has signs $(+,-,-)$. The three generating graphs in case D2 and the distinguished null $w=\alpha-2F+\delta/2-\beta/4$ give
\[
 \boxed{\begin{aligned}
 W'_j&\simeq V_0\perp \frac{2}{f'(x)}\langle 1,\Delta_j\rangle,
 &\det W'_j&\sim\Delta_j, &N\Delta_j&=51,\\
 W''_j(w)&\simeq V_0\perp\langle h_j\rangle,
 &h_j&=\frac{2(21-4x-10x^2)}{f'(x)}, &N h_j&\sim-2154.
 \end{aligned}}                                                    \tag{1}
\]
All finite signs of $W'_j$ are positive; $W''_j(w)$ has just the negative dyadic sign. The first row is the **six-space before cutting**, not the transcendental space produced by the normalized construction. The second is the particular five-space, not the only possible cut.

For comparison the [IX.67 mirror](../proofs/ix-mirror-eighteen.md) in these conventions is
\[
 W'_0=V_0\perp\langle-2,-6\rangle,\qquad \Delta_0=3.
\]
It too has all finite signs positive. For a K3-type $E$-form $T$ of rank $n$ and determinant $d$, the exact test for $T\hookrightarrow W'_j$ is as follows, including $j=0$:

| $n$ | finite conditions, with **one and the same** $j$ |
|---|---|
| 5 | $s_v(T)=(d,-\Delta_j)_v$ at every finite $v$ |
| 4 | $s_v(T)=(-\Delta_j,-1)_v$ wherever $d\sim-\Delta_j$ over $E_v$ |
| 3 or 2 | none |

The sign demanded in the second row is $-1$ at the place over 3 and $+1$ everywhere else **when tested**. In rank five, once a row $i$ passes, row $j$ passes exactly when $(d,\Delta_i/\Delta_j)_v=1$ at all finite places. These are isometric embedding tests; failure is not a nonalgebraicity assertion.

Using the actual rigid D2 orbit ideal and the two-trace argument of [IX.75t](../proofs/ix-hilbert-traces.md), **each passing D2 row gives the algebraic field action and rational HC on the square at every specified period**. The proof below handles the algebraic divisibility issue in the one-dimensional initial ball; no extra free period direction is presumed. The mirror row already gives this conclusion and additionally the multiplier-three result of IX.67. Neither result subsumes the other in ranks 15 and 12 over $\mathbf Q$. In fact **all sixteen subsets** of these four tests occur as the exact set passed in each rank, even in the standard square-two primitive cubic seven-space. In rank nine the absence of a type restriction was already known from IX.67. No multiplier-three conclusion is inferred from D2 alone.

Quadratic-space inputs: [Schulze-Pillot, Theorems 1.32, 1.41 and Corollary 1.42](https://arxiv.org/html/2008.12847v2#Ch1.Thmtheorem32) for reflection generation, extension and cancellation; [Theorem 5.31](https://arxiv.org/html/2008.12847v2#Ch5.Thmtheorem31) for finite local anisotropic dimension at most four; [Theorems 6.1–6.2](https://arxiv.org/html/2008.12847v2#Ch6.Thmtheorem1) for global isotropy and embedding; [Theorems 7.32 and 7.35](https://arxiv.org/html/2008.12847v2#Ch7.Thmtheorem32) for finite classification and global existence. For the perfect local symbol including at 2, its norm criterion, the odd-place formula and reciprocity see [Sharifi, Propositions 9.3.4, 9.3.6, Theorem 9.3.8](https://www.math.ucla.edu/~sharifi/notes/algnum.pdf#page=195) and [Lemma 10.10.7](https://www.math.ucla.edu/~sharifi/notes/algnum.pdf#page=257).

## 2. The moving cyclotomic part

Write $G=g^*$ on the D2 K3, $V=\ker\Phi_9(G)$, $N=\ker\Phi_3(G)$, and $L=H^2(S,\mathbf Z)^{G^3}$. Here $N$ denotes a cohomology space, **not** the orbit surface. The [Artebani–Comparin–Valdés classification, Table 1, D2](https://arxiv.org/html/1904.02045v1#Sx1.T1) gives
\[
 L\simeq H_{\mathbf Z}\perp A_2(-1)^4,\qquad
 L_{\mathbf Q}=\langle F,O,D,R\rangle\perp N,\qquad V=L_{\mathbf Q}^\perp.
\]
In particular $N$ is negative definite of dimension six; $V$ has rank two over $K=\mathbf Q(\zeta_9)$. We use the equation of [Example 3.5](https://arxiv.org/html/1904.02045v1#S3.Thmtheorem5) with smooth zero fibre: the finite discriminant factor is $4+27(t_{\rm base}^9+c)^2$, giving **eighteen**, not nine, simple nodal fibres. The abstract splitting of $L$ does not identify its first hyperbolic plane with this fibration's plane.

On $V$ keep the field action $t=G+G^{-1}$ throughout. The skew-adjoint $J=G^3-G^{-3}$ has $J^2=-3$ and is skew for $h$ by trace duality. Splitting off successive orthogonal pairs $v,Jv$ with $h(v,v)\ne0$ shows $\det_E V\sim 3^2\sim1$. Its signatures are $(2,2),(0,4),(0,4)$ by the positive period plane. We claim that $V$ is $2H$ at every finite place.

The polynomial $f$ has discriminant 81 and $f(2-X)$ is Eisenstein at 3. Thus $O_E=\mathbf Z[t]$, $\pi=2-t$ generates the prime over 3 and $\pi(1+t)^2=3$; 2 is inert by reduction. Away from 3 the integral perpendicular of $L$ is unimodular, $O_E$-stable and perfect for $h$ by trace duality (the different there is trivial, and one tests every $a v$). This gives the claim at odd places away from 3 by unit diagonalization and square determinant.

Over $\mathbf Q_3$ the K3 lattice is $11H$ by unimodularity and determinant, and $L$ gives $5H$: diagonalize each $A_2(-1)$ as $\langle-2,-3/2\rangle$ and use $I_4\simeq2H$ there. So the transfer of $V$ is $6H$ there. Extend back to $E_3$ to get the sum of the three conjugate spaces. Their determinants are square and their signs the same. Comparing with the three copies of $2H$ cubes the sign ratio, hence $V_{E_3}=2H$. Finally the real Hasse signs multiply to $-1$, so the unique dyadic sign is $-1$, that of $2H$ (equivalently use reciprocity for $(-1,-1)$ over $E$). The unit model $V_0$ has the same determinant, signatures and finite signs, proving $V\simeq V_0$.

This is the four-space of [the conductor-nine dihedral calculation, §7](ix-dihedral-ref.md), also the negative norm form of the quaternion algebra split at the active and all finite places and ramified at the other two. Any negative totally signed scalar on the quaternion norm gives this same form by the same local tests. In particular the ordinary-sign version of IX.67 is $-2\pi^{-4}(\operatorname{nrd}\perp\langle1,\pi\rangle)\simeq W'_0$. Its sign is $(-1,-1)_v(-2,-6)_v=(-2,3)_v=+1$ at all finite places (at 3, $-2$ is square; use reciprocity at 2). This row contains both [IX.66](../proofs/ix-mirror-fifteen.md) five-spaces, $V_0\perp\langle-2\rangle$ and $V_0\perp\langle-6\rangle$, as well as $V_0$.

## 3. The invariant computation and every graph

On $V$, graph $g^j$ acts in the orbit operator by $2+t_j$; on $N$ it acts by $1$. For $j$ prime to nine, raising the tangent characters to the $j$th power preserves their distinctness, nontriviality where required, and $1+\lambda\ne0$. The fixed locus and the three attaching curves are unchanged. In the logarithmic argument the sole horizontal residue vanishes already on each general elliptic fibre. The invariant matrix and all intersection multiplicities are unchanged. Inverse powers give identical unordered graphs. Powers $3,6$ are not D2 generators: the central component is fixed pointwise and $2+G^{\pm3}+G^{\mp3}=1$ on $V$; the identity also has no cubic period eigenvalue. They do not give further rows by this construction.

Use $q(\alpha,\beta)=-1$, $\delta^2=-2$. In the invariant surface basis $F,O,D,R$ the squares are $0,-2,-2,-2$, with off-diagonal pairings $FO=OD=DR=1$ only. For reproducibility the input operator in coordinates $(k,y,l)$ on $\alpha$, the ordinary invariant block and $\beta$ is
\[
 A(k,y,l)=(5k/4+l,\ By+kS/2,\ 25k/16-(S,y)/2+5l/4),\qquad S=O+D+R,
\]
where $B$ has diagonal blocks $4I,3/2$, cross terms $2F,-F^*$, and the three added terms $(C-\delta/2)(C-\delta/2)^*$, $C=O,D,R$. The remaining line is $r=\alpha-O+D-R-3\beta/4$, $r^2=-17/2$, $Ar=r/2$. Its invariant-block perpendicular is killed by $p(A)$, $p(X)=f(X-2)$. Identify $2+x$ with $A$ on that perpendicular, **not** by rotating the field on $V$ again.

For $v,v'$ in this perpendicular let $m_i=q(v,A^iv')$. The spectral projector at $2+x$ gives the entry
\[
 h(v,v')=\frac{m_2+(x-4)m_1+(x-1)^2 m_0}{f'(x)}.                \tag{2}
\]
Indeed this expression under each real embedding is the pairing of the corresponding real projections, as required by trace duality. For $F-\beta,\delta$, both perpendicular to $r$, the three moment matrices in order are
\[
 \begin{pmatrix}0&0\\0&-2\end{pmatrix},\quad
 \begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 \begin{pmatrix}2&5\\5&2\end{pmatrix}.
\]
Thus the Gram matrix is $f'(x)^{-1}\left(\begin{smallmatrix}2&1+x\\1+x&4x-2x^2\end{smallmatrix}\right)$; its numerator has determinant $-1+6x-5x^2=\Delta_j$. This proves the first isometry in (1). The two diagonal coefficients have signs $(+,-,+)$ and $(-,-,-)$ in decreasing **$x$** order. In the fixed **$t$** order the following are the actual signatures:

| graph | active | second | third |
|---|---|---|---|
| $g$ | $(3,3)$ | $(0,6)$ | $(1,5)$ |
| $g^2$ | $(2,4)$ | $(1,5)$ | $(1,5)$ |
| $g^4$ | $(3,3)$ | $(1,5)$ | $(0,6)$ |

For $w$ of §1 the moments are $0,-1,3/2$, with $(w,r)=3$. Its projection $w+6r/17$ has moments $(18,-8,30)/17$, hence coefficient
\[
 c_j=\frac{2(40-22x+9x^2)}{17f'(x)}.
\]
It generates the omitted line, since $r$ and this cubic part have coprime minimal polynomials. An independent perpendicular generator is $y=2\alpha+4F-3D-3R+\beta/2$: pairing with $r,w,Aw,A^2w$ gives four zeros, and its own moments are $-20,-48,-130$. This gives $h_j$ by (2), proving the second isometry in (1) for $(\sum_i\mathbf Q A^iw)^\perp\cap W'_j$. In particular $h_j$ is totally negative. Direct norms using $x^3=3x-1$ are
\[
 N f'(x)=-81,\qquad N(21-4x-10x^2)=3\cdot359,\qquad
 N(40-22x+9x^2)=17^2\cdot359.
\]
The determinant check is $c_j h_j\sim\Delta_j$. Unlike an arbitrary cut, $w=B_{-2F}B_{\delta/2}\alpha$ already pairs to $-1$ with $\beta$ and has $q(w,Aw)=-1$.

### Finite signs and useful square classes

The norm of $1-x$ is $-1$ and that of $5x-1$ is $-51$. Thus $\Delta_j$ has valuation one at the prime over 3 and at $(17,x-7)$ only. At odd nonsplit primes, including 3, restriction of square classes from the rational completion is bijective by odd-degree injectivity and the four classes on each side; norm is its inverse. In particular $\Delta_j\sim51$ there. At 3, $2/f'(x)\sim-2$ by its norm and is square. At $x=7\bmod17$, $2/f'(x)\equiv1/4$ is square as well. At every other odd place the displayed binary is a unit form. Its signs at infinity multiply to $-1$, so its dyadic sign is $-1$. Multiplication by the signs of $V_0$ proves the asserted finite signs of $W'_j$; those of the five-space follow directly from $\det V_0\sim1$.

At 2 all $-\Delta_j$ have the same unramified quadratic class as $-3$. Indeed
\[
 -\Delta_j=(1-x)^2\left(1-4x/(1-x)\right).
\]
The residual $x/(1-x)=1+x+x^2$ in $\mathbf F_8$ has trace one, so $X^2-X+x/(1-x)$ has irreducible reduction. At 3 the classes $-\Delta_j$ are $3$ whereas $-\Delta_0=-3$. At 17 use the columns $t=7,13,14$, cycled by $t\mapsto t^2-2$. Write $P=[17]$, $U=[3]$ and $1$ for the trivial class. Since $-1$ is square the table gives either $\Delta$ or $-\Delta$:
\[
 \begin{array}{c|ccc}
 &7&13&14\\\hline
 0&U&U&U\\
 1&P&U&1\\
 2&U&1&P\\
 4&1&P&U
 \end{array}                                                       \tag{3}
\]
Indeed at $x=13,14$ the residues of $\Delta_j$ are $14,4$, and at $x=7$ the unit part is $3/(14\cdot4)\equiv4$ by the norm. These calculations also give $(-\Delta_i,-1)_v=-1$ only at 3 among finite places, for every row $i$.

## 4. Embedding tests

For an ambient form $A_*$ of determinant $D$ and a subform $T$ of determinant $d$, the complement must have determinant $D/d$ and sign $s_v(A_*)s_v(T)(d,D/d)_v$. In codimension one its sign must be positive, giving $s_v(T)=s_v(A_*)(d,-D)_v$. In codimension two a binary of determinant $D/d$ has sign $(a,-D/d)_v$, taking both values unless $-D/d$ is square. In the latter case it must be hyperbolic and the test becomes $s_v(T)=s_v(A_*)(-D,-1)_v$. In larger codimension both signs occur for any determinant: for example split off a line so that the remaining binary has nonsquare negative determinant, adding unit lines first as needed. These tests suffice globally by the local-global embedding theorem; the K3 signatures $(2,n-2),(0,n),(0,n)$ fit every row. This proves the table in §1.

If using **only the prescribed rank-one word** with null $w$, the target must instead fit $W''_j(w)$. For rank five this means $d\sim h_j$ and $s_v(T)=\epsilon_v:=(-1,-1)_v$ at every finite place. In rank four the test is $s_v(T)=\epsilon_v(d,-h_j)_v$ everywhere finite; in rank three it is $s_v(T)=\epsilon_v(-h_j,-1)_v$ where $d\sim-h_j$; rank two has no further condition. The larger six-space tests require the freedom to change the null.

## 5. Realizing every permissible cut by an actual equivalence

Fix a D2 row and an embedding of $T$ as in §1. In its $E$-orthogonal choose a line of coefficient $c$ having signs $(+,-,+)$ in decreasing $x$ order. In rank five the complementary line itself has these signs; in smaller ranks they are possible at each place by the signature table, and simultaneous real approximation in a vector space suffices. Let $W''$ be the perpendicular of this one line in $W'_j$. It contains the embedded form and has exactly the K3 signatures in rank five.

**Centre.** The initial ball is an open of the positive lines in the two-dimensional $G$-eigenspace $V_{\zeta_9}$, of Hermitian signature $(1,1)$. There is an actual open of the D2 family here: the fixed elliptic curve has nonconstant $j$-invariant $1728\cdot4/(4+27c_{\rm base}^2)$ as the constant term $c_{\rm base}$ varies. A constant marked period would make the surfaces locally isomorphic by local Torelli, impossible since a fixed K3 has at most countably many automorphisms (its automorphism group is discrete, with countably many graph Hilbert schemes). Thus the one-variable period map has open image. Work on a marked smooth patch carrying the orbit ideal. The $K$-lines in $K^2$ give dense lines at the chosen complex embedding. Choose a positive one in the open. Its rational trace $T_0$ has $E$-rank two, signatures $(2,0),(0,2),(0,2)$, and contains the period and conjugate; its perpendicular is algebraic in the extended Hodge structure. This also follows directly by decomposing the $K$-line into its six characters.

The algebraic four-space $W'_j\cap T_0^\perp$ has signatures $(1,3),(0,4),(1,3)$ in decreasing $x$ order. It represents $c$: over each finite place append $\langle-c\rangle$ and use the local dimension bound five versus four (if the four-space is already isotropic it is universal); use signs at infinity and global representation. By Witt extension move the cut and the whole embedding of $T$ to this placement. This need not be a Hodge placement of $T$ at the centre. Only the omitted line $E v$ and the following ten-space must be algebraic there:
\[
 P_* = \mathbf Qr\perp N\perp\operatorname{Tr}(E v),\qquad
 q|_{P_*}\text{ has signature }(2,8),\qquad P_*^\perp=\operatorname{Tr} W''.
\]
Here $A$ is $1/2$ on $r$, $1$ on $N$ and $2+x$ on $Ev$. The ten-space is isotropic over $\mathbf Q$ by the dimension bound and Hasse–Minkowski. Unlike the initial two-ball of IX.75, the D2 one-ball may have **no** remaining period motion once the line is prescribed.

**Divisibility at this same centre.** Use the lattice of [Taelman, §9.4](https://arxiv.org/html/1906.08081v5#S9.SS4), in the conventions of [IX.75 §5](../proofs/ix-hilbert-cubic.md):
\[
 \Lambda=B_{\delta/2}(\mathbf Z\alpha\oplus H^2(S^{[2]},\mathbf Z)\oplus\mathbf Z\beta),\qquad
 \Lambda_{\rm alg}=B_{\delta/2}(\mathbf Z\alpha\oplus\mathrm{NS}(S^{[2]})\oplus\mathbf Z\beta).
\]
Here $B_a(k,y,l)=(k,y+ka,l+(a,y)+ka^2/2)$, so the K3 lattice is unchanged by the shift. We exhibit for every prime a local null line in $P_*$ with integral generator pairing to a unit in $\Lambda_{\rm alg}$.

* For $p\ne3$ the projector onto $N$ is the difference of the averages over $\langle G^3\rangle$ and $\langle G\rangle$. It is integral and self-adjoint over $\mathbf Z_p$, so the rank-six image is unimodular. It is algebraic and isotropic over $\mathbf Q_p$. A primitive integral generator on a null line thus has a unit pairing already in that image. This includes $p=2$.
* At 3 let $D_1,D_2,D_3$ be the nonidentity outer components. In $L\otimes\mathbf Z_3$ the plane on $F,F+O$ and the $D_4(-1)$ on $R,D_1,D_2,D_3$ split off orthogonally since their determinants are units. Their perpendicular $K_3$ has rank four and discriminant group $(\mathbf Z/3)^4$ by the abstract type of $L$. Hence its Gram matrix is three times a unimodular matrix. It is contained in $N_{\mathbf Q_3}$ since $D=F-2R-D_1-D_2-D_3$ and it is orthogonal to all of $\langle F,O,D,R\rangle$. The divided form represents 4 integrally: modulo 3 a nondegenerate four-space contains a hyperbolic plane, and any solution of unit norm lifts by Hensel. Choose $k\in K_3$ of original square 12. Then $z=2D_1-D_2-D_3\in N$ has square $-12$ and $z+k$ is null with $(z+k,D_1)=-4$, a unit. The pairing is with an **algebraic component**, not necessarily a vector of the $N$-lattice.

The projective null quadric of $P_*$ is smooth and has a rational point, hence satisfies weak approximation by projection from that point: the rational affine chart is dense locally, and simultaneous approximation works in its coordinates. At the finitely many primes dividing $\det\Lambda_{\rm alg}$ approximate the indicated lines sufficiently closely that the primitive local generator still has a unit pairing, an open condition in projective coordinates. At the real place also impose $q(a,Aa)\ne0$. This is a nonempty open on the null quadric: otherwise the second quadratic polynomial would be a multiple of its equation by the same rational chart, forcing $A|_{P_*}$ to be scalar. Take the primitive generator $a$ in $\Lambda_{\rm alg}$ on the resulting rational line. It has divisibility one there, since at every other prime the algebraic lattice is unimodular. In particular an integral algebraic companion of pairing $-1$ exists. This avoids an inference from divisibility in the full lattice only.

The shifted axes and $F,F+O$ give two integral hyperbolic planes in $\Lambda_{\rm alg}$. By [Gritsenko–Hulek–Sankaran, Proposition 3.3(i)](https://arxiv.org/html/0810.1614#S3.Thmlemma3), a word in Eichler transvections takes $a$ to $\beta$. It extends by the same formulas to an integral Hodge isometry $Q$ of $\Lambda$ fixing the transcendental part, of determinant one and preserving positive orientation by real continuity. [Taelman, Theorem 10.2](https://arxiv.org/html/1906.08081v5#S10.Thmtheorem2) therefore realizes it by an **actual autoequivalence of this Hilbert square**.

## 6. The ordinary compression has no extra active eigenvector

Use the D2 geometric input: the actual orbit ideal has $\operatorname{ext}^2=19$ and the indicated $A$ represents its negative Mukai vector up to scalar as in [IX.75 §3](../proofs/ix-hilbert-cubic.md). Its transform $\mathcal F$ still has second self-Ext dimension 19. With the negative Mukai convention (shift if necessary), $QAQ^{-1}\beta=m\alpha+c_1(\mathcal F)+s\beta$, where $m=-q(a,Aa)\ne0$. Put $D_*=c_1(\mathcal F)/m$, $Q_*=B_{-D_*}Q$. This is the rational character adjustment of IX.75, **not** an extra derived equivalence. Then $Q_*\langle a,Aa\rangle=\langle\alpha,\beta\rangle$ and $W=Q_*\operatorname{Tr}W''$ is ordinary. Its ordinary perpendicular is the image of
\[
 M=P_*\cap\langle a,Aa\rangle^\perp,\qquad \operatorname{sign}M=(1,7).
\]
The ordinary-to-ordinary block on this complement is the orthogonal compression of $A$ to $M$. **Dimension alone does not rule out another cubic eigenvalue in an eight-space.**

Indeed for any root $b$ of $p$, let $a_b$ be the projection of $a$ onto the $b$-line in $P_{*,\mathbf R}$. It is nonzero: the $Ev$ coordinate is nonzero by negativity of $N\perp\mathbf Qr$, and a nonzero field coordinate is nonzero at each embedding. This real eigenline is nondegenerate. If the compression has eigenvector $y\in M_{\mathbf C}$ at $b$, then $(A-b)y\in\langle a,Aa\rangle_{\mathbf C}$. Projecting to that line forces the right side to be $c(A-b)a$. Consequently $y=ca+d a_b$. Pairing with $a$ forces $d=0$ and pairing with $Aa$ forces $c=0$. Thus there is no such eigenvector.

The active multiplicity on ordinary cohomology is exactly five, with nondegenerate eigenspace. On the ordinary active quadric of $W$ the period tangent kernel has dimension $5-2=3$; hence the contraction rank of the normalized fourth character is $21-3=18$ by [IX.75t §2](../proofs/ix-hilbert-traces.md). The scalar trace gives the nineteenth direction. The nearby fourfolds are projective by a positive rational class in the ordinary perpendicular and [Huybrechts' corrected criterion, Theorem 2](https://arxiv.org/pdf/math/0106014). The [two-trace lemma](../proofs/ix-hilbert-traces.md) gives algebraicity there of the parallel transport of $\operatorname{ch}_2(\mathcal F)-c_1(\mathcal F)^2/(2m)$. Its negative minus $m c_2/24$ has operator $2+x$ plus a rational scalar on $W$, by the ordinary block of the symmetric-square identification in IX.75. This uses only a local period open on the fourfold, not preservation of a Hilbert presentation.

For a specified K3 move its period along with its embedding by an $E$-isometry of the **whole five-space** into this open. The real orthogonal group is transitive on the oriented positive planes allowing both components, and products of reflections can be approximated at the active place by reflections in $E$-vectors. The image of $T$ is exactly the new transcendental part: its rational perpendicular is of type $(1,1)$ and it has no nonzero rational $(1,1)$ class. By Witt extension this gives a rational Hodge isometry in degree two from the Hilbert square of the specified K3 to that fourfold, since the full rational forms agree. Apply [Markman, Theorem 1.1](https://arxiv.org/pdf/2204.00516#page=2), precomposing with cup by $c_2$ and dividing by the nonzero rational multiplier in the reversing case. The incidence, transpose, fourth class and inverse divisor Gram projector of [IX.75 (4)](../proofs/ix-hilbert-cubic.md) and [IX.76 §3](../proofs/ix-hilbert-subforms.md) now give $2+x$ on $T$ after scalar subtraction. This generates $E$.

As in [IX.76 §4](../proofs/ix-hilbert-subforms.md), for $n\le5$ this proves square HC without an exact-field assumption. Evaluation on the period identifies the Hodge endomorphism algebra with a field, with adjoint given there by conjugation. A strictly larger field with trivial adjoint would leave relative dimension at most two: dimension one cannot contain both period lines, and in dimension two the skew matrix $\left(\begin{smallmatrix}0&-b\\a&0\end{smallmatrix}\right)$ for the diagonal transferred form $\langle a,b\rangle$ preserves the two isotropic period lines, contradicting fullness of that field. With nontrivial adjoint the norm-one elements span: their rational span is a field containing every skew element by the inverse Cayley transform, and then every fixed element by division by one nonzero skew element. These isometries extend by the identity on divisors and are algebraic by [Buskin](https://arxiv.org/abs/1510.02852). Künneth, divisor products and points finish the square assertion.

## 7. Strict gains, with concrete periods of ranks 15 and 12

The distinguished $W''_j(w)$ itself fails the mirror test at 3: $h_j\sim-2154\sim-3$ there by the norm, so $(h_j,-3)_3=-1$ whereas $s_3(W''_j)=+1$. Its cut by a line of square $-2$ in $\langle-1,-1\rangle$ gives
\[
                   \langle u,u,-2,h_j\rangle.
\]
At 3 this has determinant class $-3$ and sign $+1$, also failing the mirror. More precisely $W''_j(w)$ passes graphs $j,2j$ but not $4j$ (indices modulo nine up to sign). At 17, in the order $x=7,13,14$, the values of $h_j$ are $16,7,8$ in the residue fields, so only the $4j$ test fails there, at $x=13$. The only other possible difference between graphs is at 359: the roots $131,286,301$ are cycled by squaring and subtracting two, and the sole numerator zero of $h_j$ is $301$, of valuation one by its norm. The residues of $\Delta_j$ at these roots are $63,200,63$; the characters of their negatives are $+,-,+$. This gives the other failure of $4j$.

An especially simple pair of examples is
\[
       T_5=V_0\perp\langle-66\rangle,\qquad T_4=\langle u,u,-2,-66\rangle.
\]
Both pass **every D2 graph**, neither passes the mirror. Indeed $s_v(T_5)=(-1,-1)_v$; at 2 the required sign is negative by odd valuation, at 3 the determinant class is $-3$ and $(-3,3)=1$, at the inert prime 11 the class $-51$ is square, and at 17 the determinant is a square unit. All other odd places pair units. At 3 the mirror fails on both ranks just as for $h_j$. Conversely $V_0\perp\langle-6\rangle$ and $\langle u,u,-2,-6\rangle$ lie in the mirror and fail **every** D2 graph at 3: the respective determinant classes are $3,3$ and both signs positive, whereas $(3,3)_3=(3,-1)_3=-1$. The first of the IX.66 sides, $V_0\perp\langle-2\rangle$, passes every row.

These are actual period types even inside the single standard seven-space
\[
             F_7=V_0\perp(-2 I_3).
\]
For $-66$ use $(1,4,4)$ in the last three coordinates and for $-6$ use $(1,1,1)$. The transfer of $V_0$ is $2H\perp8\langle-1\rangle$: it is $6H$ at every finite prime by transfer of hyperbolic planes, and the displayed model has those local invariants and the correct signature. The unweighted trace of $\langle1\rangle$ is $I_3$: the power basis diagonalizes to $\langle3,6,9/2\rangle$, realized by $(1,1,1),(1,1,-2),(3/2,-3/2,0)$. Since $2 I_2\simeq I_2$ rationally, $\operatorname{Tr} F_7\simeq2H\perp16\langle-1\rangle\perp\langle-2\rangle$, the rational perpendicular to a primitive vector of square two in the K3 lattice.

Every four-space of the K3 signatures embeds in $F_7$ by codimension three. For a five-space passing any row, the binary complement test in $F_7$ is particularly simple:
\[
                  d\not\sim2\quad\text{at both }2\text{ and }3.       \tag{4}
\]
In fact $F_7$ has determinant $-2$ and all finite signs positive, so where $d\sim2$ it requires $s_v(T)=(2,-1)_v=+1$. For a passing row $(2,-\Delta_i)_v$ is negative precisely at 2 and 3 (at 17, 2 is square). In particular $W''_j(w)$ fits too: its determinant has odd valuation at 3, and $N(h_j/2)\sim-1077\equiv3\bmod8$ rules out $h_j\sim2$ at 2.

For any such placement take the positive period quadric of the active subspace. In rank $n\ge3$ it spans, and each nonzero rational vector has nonzero active component. Avoiding countably many proper hyperplanes gives transcendental rank $3n$; the full endomorphism field is very generally $E$, since an endomorphism Hodge on an open must have the spanning irreducible active quadric in one eigenspace, hence be scalar there, with scalar in the embedded $E$ by coordinates and conjugates on the other blocks. Thus the two ranks above give domains of dimensions three and two with very general Picard numbers seven and ten. To require an ample square-two marking one may first move the rational marking of the whole primitive space off integral root walls at a chosen period. Perpendicular roots are locally finite by the uniform negative-definite bound over compact sets of positive planes, and rational reflections approximate a real motion. Apply [marked period surjectivity, Huybrechts Theorem 7.4.1](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=134) and the [chamber choice, Corollary 8.2.9](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=150). This supplies realized K3 periods, not an equation for a distinguished very general point. The earlier square conclusion applies to every realized period with that embedding, including further jumps by restricting to the actual transcendental part and correcting on divisors.

## 8. How sharp is the union of the four tests?

### Every subset in rank five

For any totally negative $d$, each row $i$ supplies a five-space of determinant $d$ by discarding a line of coefficient $\Delta_i/d$; the real signatures allow this, and local universality and global representation give the line. It has the required finite signs of row $i$. Its exact passing set is the equivalence class of $i$ for equality of the four sign functions $(d,-\Delta_k)_v$ at all finite places.

Write $\lambda_j=t_j(5t_j-1)/(2-t_j)$. This is a totally positive integer of norm 17: the denominator absorbs the prime at 3, and $t_j$ and $5t_j-1$ have matching signs. The residue at 3 is $-1$, by writing $5x-1=9-5(2-x)$. At 17 the square classes of $\lambda_1$ are $(PU,U,1)$ in (3), using the unit part of $\Delta_1$ there; those of $\lambda_4$ are $(1,PU,U)$. Here are representatives, allowing cyclic rotations of the graph indices and the corresponding $\lambda$'s:

| determinant $d$ | one equivalence class to take as passing set |
|---|---|
| $-2$ | $\{0,1,2,4\}$ |
| $-15$ | $\{1,2,4\}$ |
| $-\lambda_1$ | $\{0,1,2\}$ |
| $-2\lambda_1\lambda_4$ | $\{0,1\}$ |
| $-3\lambda_1$ | $\{1,4\}$ |
| $-3$ | any singleton |

For detail, the local symbol at 17 on $P^aU^b,P^cU^e$ is $(-1)^{ae+bc}$. For the three rows of the table involving $\lambda$, the four sign-exponent triples at 17 in order $0,1,2,4$ are respectively
\[
 (100,100,100,010),\qquad(110,110,101,000),\qquad(100,000,101,000).
\]
For $-3$ they are $(000,100,001,010)$. At 3 all D2 rows agree and the mirror differs precisely for odd valuation of $d$. At 2 all rows agree. For $-15$ the determinant is square at 17 and the only further prime to check is the inert 5 where the D2 rows agree. This verifies all claimed classes. Each satisfies (4), using the residues at 3 just given and, for $-2\lambda_1\lambda_4$, the nonsquare norm $-17^2$ of $d/2$ at 2. The empty set occurs with $d=-2$ and the **only** negative finite sign at 7. This is globally realizable by the product formula and the prescribed signatures, fails every row at 2 and fits $F_7$ since $-1$ is nonsquare at the inert 7.

There are infinitely many such types for every set. Multiply a displayed determinant by a new positive prime $l\equiv4\bmod9$, $l\equiv1\bmod(8\cdot7\cdot17)$, available by [Dirichlet's theorem, e.g. Sutherland, Corollary 22.22](https://math.mit.edu/classes/18.785/2021fa/LectureNotes22.pdf#page=8). At 2, 3, 7 and 17 it is locally square. At $l$ the field is inert and $\Delta_j/3\sim17$ is square by quadratic reciprocity, so equality among the row functions is unchanged. At remaining odd places only unit symbols are added. Use the same selected row, or the same exceptional signs for the empty case, with the new determinant. Its new odd valuation distinguishes the forms.

### Every subset in rank four

Prescribe a totally positive determinant $d$ by weak approximation, a unit at 3. To exclude graph $j$ put a negative sign at $(17,t_j-7)$ and set the local determinant class to $P$ there: by (3) just that test is triggered and fails. To exclude the mirror put a negative sign at 5 with determinant class $-3$: the D2 classes $-51$ are square there, while $-3$ is not. If necessary put one additional negative sign at 7 with odd determinant valuation, triggering no test. Require an odd total number of negative finite signs, and otherwise positive signs. The real signs multiply to $-1$, so these data are globally realizable by the existence theorem; both local signs are possible in dimension four for any determinant. At 3 no test is triggered. This gives precisely the chosen exclusions, always in $F_7$. Odd determinant valuation at a fresh prime gives infinitely many choices.

### Sections in other markings

In fact **each single row alone** gives dense three-dimensional sections in any seven-space $F$ of the K3 signatures, even avoiding all three other rows. Put $D=\det F$. For a rank-five form of determinant $d$ supplied by row $i$, the binary complement test in $F$ only excludes $d\sim-D$ at the finitely many places with $s_v(F)\ne(-D,\Delta_i)_v$. At 3 choose $d$ of odd valuation to distinguish the mirror from every D2 row, still avoiding the one possible exclusion. If $i$ is a D2 row, to distinguish it from each other D2 row $j$ use a different place above 17 and impose $(d,\Delta_i/\Delta_j)_v=-1$. By (3) this allows two classes at that place, so one can again avoid the exclusion. Approximate these local choices, the other finitely many avoidances and the negative real signs simultaneously. The resulting placements can be moved densely at the active place by $E$-rational reflections.

Conversely in **every** K3-type five-space $F$ of determinant $d$, the rank-four hyperplanes passing *all four rows at once* are dense. For a totally negative normal square $z$, row $i$ fails on $F\ominus\langle z\rangle$ exactly if at some finite place
\[
 s_v(F)\ne(d,-\Delta_i)_v\qquad\text{and}\qquad z\sim-d/\Delta_i.
\]
This is the rank-four test and the orthogonal sum rule. At each of the finitely many bad places at most three classes are excluded: use (3) at 17, the two classes at 3, the common class at 2 and the at most two unit classes elsewhere. A local five-space is universal and there are at least four square classes. Approximate the local normals and any desired negative real active normal in the vector space. Period density follows by continuity and the same isometric motions. All density assertions in a marked ample open concern sections meeting that open, not a claim that an arbitrary previously fixed rational placement misses all walls.

The sharpness here is for these four **isometric constructions**. In particular it neither excludes algebraic actions on the remaining types nor supplies a full period construction in rational rank eighteen or twenty-one from D2.
