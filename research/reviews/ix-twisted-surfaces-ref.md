# IX.127a · Independent review of the twisted surfaces argument

**Verdict.** Assuming IX.124 and IX.126 as stated, the exactness and stable-range Hodge assertions hold. No further generic endomorphism hypothesis on the surface is necessary. Below are details of the transfer, the algebraic projections, and the two distinct uses of the fixed part. There is also a stronger degree-by-degree result: outside the stable range the only additional tests are algebraicity of at most two rational determinant tensors, one per rational parabolic block. This last reduction does **not** prove their algebraicity.

## 1. The fixed surface and the four coefficient systems

Work on a smooth open of the parameter space of IX.124 after spreading the splitting, a basis of the field actions, and a section over a generically finite cover. There is a complex point where the endomorphism algebra of the weight-one structure is exactly $E\times\mathbf Q$ and the two period maps have nonzero differentials. Indeed the simple threefold admits no homomorphisms to or from the elliptic factor, and the nonconstant elliptic factor is very generally non-CM. To pass from geometric generic endomorphisms to a complex point one can take a point generic over a countable algebraically closed field of definition of the data: homomorphisms of abelian varieties do not increase upon extending algebraically closed fields. The differential conditions hold on a nonempty open, by nonconstancy in characteristic zero. Choose a smooth curve section through such a point with tangent outside both differential kernels. Both factors then vary. An additional flat Hodge endomorphism on a marked open of the curve would continue to be Hodge on the universal cover by the identity theorem, contradicting exactness at the chosen point. Finite covers cause no problem: a smooth fibre over the chosen point still has the same endomorphisms. After semistable reduction and desingularization take $f:Y\to B$ smooth in total space, with connected fibres, a section, and reduced nodal fibres over the bad points. Write $U=B-S$ for a smooth open carrying all the data, and $V=R^1f_*\mathbf Q|_U$.

Here are details ensuring the precise hypotheses of IX.126. At the chosen fibre the connected Hodge group $K$ is contained in
\[
 K_*=\operatorname{Res}_{E/\mathbf Q}\mathrm{SL}_2\times\mathrm{SL}_2.
\]
Indeed it centralizes the actions and preserves the polarization. The two isogeny blocks are orthogonal by the absence of cross homomorphisms, and self-adjointness of $E$ makes distinct eigenspaces orthogonal. On complexification these are four nondegenerate symplectic two-spaces. The commutant of $K$ commutes with scalar extension and is exactly the four block scalars over $\mathbf C$. Reductivity therefore makes the four representations irreducible and pairwise nonisomorphic. Each projection is all of $\mathrm{SL}_2$ (a proper connected subgroup is solvable). The center of the Lie algebra maps to zero in every factor. A simple ideal projecting onto two factors would identify their standard representations, since all automorphisms of $\mathfrak{sl}_2$ are inner and the group is connected. Thus $K=K_*$.

For clarity, the needed normality can also be seen directly from the fixed-part theorem. Let $H$ be connected algebraic monodromy and pass to a finite étale cover killing the component group. It is reductive by semisimplicity of the geometric local system. For every mixed tensor construction $T$ on $V$ and its dual, $T^H$ is a sub-Hodge structure at the chosen fibre by the fixed-part theorem. Hence $K$ preserves these subspaces **setwise**, so normalizes $H$: a reductive subgroup is the pointwise stabilizer of all its invariant tensors. For the latter assertion, in a Chevalley representation with a line whose stabilizer is the subgroup, take an equivariant projection onto the line using reductivity, and realize that representation in sums of mixed tensors. This proves normality here without needing to identify arbitrary flat sections as Hodge classes.

Now $H\subset K_*$ by the flat actions and the polarization. Both rational factors of $K_*$ are simple up to finite center, the first by transitivity on its three geometric factors. A missing factor would give finite monodromy of that abelian variation, hence after a finite cover a constant variation by the fixed-part theorem applied to the whole local system. Equivalently its lifted period map into a bounded realization of Siegel space would extend coordinatewise across the punctures and be constant on a compact curve. This contradicts the curve choice. Thus $H=K_*$, and the four complex rank-two systems $V_1,V_2,V_3,V_0$ are irreducible and mutually nonisomorphic, even after finite base change. The preliminary argument about sums of characters in IX.127 is unnecessary.

## 2. Finite transfer and a canonical parabolic complement

Enlarge $S$ by a smooth point if needed to have a reference point outside the moving divisor. The square roots $M^2\simeq\mathcal O_B(D)$ form a finite étale choice over the configuration space, using multiplication by two on the Picard variety. Normalize the universal line bundle at the reference point and use the canonical nonvanishing value of the divisor section there to rigidify the square isomorphism. One can also mark the two lifts of each old bad point after a finite étale cover. This gives the necessary family on a component dominating the unrestricted configuration space, not merely a linear system.

Put $p:C\to B$ for the moving cover, $X=Y\times_B C$, $q:X\to Y$, $g:X\to C$, and denote the involutions by $\tau,\sigma$ on $C,X$. The total surface is smooth: $p$ is étale near bad fibres and $f$ is smooth near the branch. It is connected by connected fibres and the nonempty branch. Even in the presence of ramification,
\[
 q_*q^*=2,\qquad q^*q_*=1+\sigma^*.
\]
Indeed $q$ is finite flat and the top cycle of $X\times_Y X$ is the sum of the two graphs with multiplicity one, as seen away from the branch; no further component of that dimension lies over the branch. This proves invariant transfer in all degrees, by algebraic correspondences.

Let $j:C^\circ=p^{-1}U\hookrightarrow C$. There are no invariants of $p^*V$: over $U-D$ the covering subgroup has finite index and $\pi_1(U-D)\to\pi_1(U)$ is surjective. For this semistable family
\[
 R^0g_*\mathbf Q=\mathbf Q,\qquad R^1g_*\mathbf Q=j_*p^*V.
\]
For the second equality, collapse the vanishing circles of a nodal degeneration. The cohomology of the central fibre injects with image the annihilator of the vanishing cycles. This equals inertia invariants: Picard–Lefschetz gives a sum of same-sign transvection operators on disjoint circles, whose kernel is that annihilator (pair with the test vector to obtain a sum of squares over $\mathbf R$). The stalk of $R^2$ at a fibre with $m$ components has dimension $m$, mapping to the generic rank-one stalk by total degree. Its kernel is generated by the restrictions of the components, by the negative-definite intersection matrix modulo the whole fibre; the section splits the degree map.

Consequently $H^1(X)=g^*H^1(C)$, and in degree two the Leray filtration gives
\[
 F^2=\mathbf Q[F],\quad F^1=\ker\bigl(H^2(X)\to H^0(C,R^2g_*\mathbf Q)\bigr),\qquad
 F^1/F^2=H^1(C,j_*p^*V),
\]
where $F$ is a smooth fibre. The base class survives by the section, the $R^2$ edge is onto by the indicated divisor classes, and no differential can affect bidegree $(1,1)$. Let $T$ be spanned by section, fibre and all components. It is nondegenerate: components modulo whole fibres are negative definite and the section pairs to one with the fibre. Since $F^1$ means orthogonality to the fibre and its components, $T^\perp\to F^1/F^2$ is an isomorphism, not a choice of splitting of the decomposition theorem. Multiplicativity of Leray identifies the form there with the cup/coefficient pairing up to the common Koszul sign. These descriptions are natural under deck action and transport in the parameter family: restriction to $C^\circ$ identifies the quotient with the parabolic image inside $H^1(C^\circ,p^*V)$, and the marked section, fibre and components are flat classes.

Finite pushforward along $p$ has no higher terms, and
\[
 (p_*j_*p^*V)^-=\iota_*(V\otimes\chi),\qquad \iota:U-D\hookrightarrow B.
\]
At new branch points the sign stalk is zero, precisely the invariants of sign inertia; at old punctures the two étale stalks give one sign copy of the old invariant stalk. Thus $P=(T^\perp)^-$ is exactly the system of IX.126 on taking degree one and complexifying. The section and fibre are invariant. The remaining degree-two minus space $T^-$ is spanned by differences of corresponding components over the two lifts of each bad point, with one whole-fibre relation there; its independent intersection matrix is negative definite. Finally, for $A=H^1(C)^-$ and $h=q^*h_Y$ the pullback of an ample divisor,
\[
 H^1(X)^-=g^*A,\qquad H^3(X)^-=h\,g^*A\simeq A(-1),\qquad H^0(X)^-=H^4(X)^-=0.
\]
The inverse on degree three is $g_*/(h\cdot F)$ by the projection formula.

## 3. Actual algebraic projectors and the field action

If $s$ is the pulled-back section, the correspondence $\pi_1^-=g^*((1-\tau^*)/2)s^*$ acts only on $H^1$ and is its minus projector there. Its transpose $\pi_3^-$ is the degree-three minus projector by duality. Subtract both from $(1-\sigma^*)/2$ and then subtract $\sum (G^{-1})_{ab}D_a\times D_b$, with $D_a$ independent vertical differences and $G$ their intersection matrix. The resulting algebraic correspondence $\Pi$ projects precisely onto $P$. All projector statements here are cohomological, not assertions of idempotence modulo rational equivalence.

For a relative divisor correspondence from IX.124, base change, close in $X\times_C X$, and push into $X^2$ to obtain $\Gamma$. On the noncompact smooth base $C^\circ$ the fibre-degree kernel in $H^2(g^{-1}C^\circ)$ is canonically $H^1(C^\circ,p^*V)$, since the base has cohomological dimension one for local systems. Proper relative pull–cup–push acts on this kernel by the coefficient map: on Leray degree one only the fibrewise class of the divisor can contribute, as higher base degree vanishes. The restriction of $P$ injects there with the parabolic minus image by the edge map for $j$. Changes of closure over missing fibres restrict to zero; the kernel of restriction on $H^2(X)$ is spanned by the missing fibre components by localization. Projecting off vertical differences does not change this restriction. Thus $\Pi\Gamma\Pi$ gives exactly the required endomorphism of $P$. In particular the rational blocks $W_E,W_0$ and $E\times\mathbf Q$ acting on them are algebraically realized. They are orthogonal, with $E$ self-adjoint, by the coefficient pairing above. This avoids inferring an action on an arbitrarily chosen summand of a noncanonical decomposition.

## 4. Joint monodromy and very general exactness

Write $r=\dim A=2g(B)-2+N$ by Riemann–Hurwitz. By IX.126 the connected group on $P_{\mathbf C}$ is $\prod_{i=0}^3\mathrm{SO}(W_i)$ and
\[
 d_i=2r+\sum_{x\in S}\operatorname{rank}(M_{i,x}-1)\ge 2r\ge12.
\]
The three field ranks coincide since all these ranks are computed over $E$ before extension of scalars. They equal $d_E=\dim_E W_E$.

For the scalar factor one needs a separate argument, since it is not a rank-two system. In odd homology cut off a disk containing $N-1$ branch points; its boundary lifts connectedly, so the odd space is an orthogonal symplectic sum $P_d\perp Z$ of disk and exterior. The successive chain arcs give a basis of $P_d$ of dimension $N-2$, by the nonsingular even chain intersection matrix and Euler characteristic. Half twists, or powers after marking, give their transvection logarithms. In $\mathfrak{sp}(P_d)=\operatorname{Sym}^2 P_d$ these squares generate everything: bracket neighbours to get their product, then induct along the chain.

For the exterior, use the sign system on the genus-$g(B)$ surface with disk boundary and the last branch point removed. Boundary monodromy is $-1$, so ordinary first homology equals first homology relative to that boundary. Filling the branch does not change the odd part. The surface retracts relative to the boundary to that circle with $2g(B)$ handle edges attached (truncate the remaining puncture); thus embedded boundary-to-boundary paths span the relative group, regardless of the handle signs. Avoid the finitely many old points. Extend each path by disjoint disk tails to two branch points, meeting one chain interval only at a single endpoint. Its lifted circle has class $u+z$, with $u\ne0$ by that intersection, and these $z$ span $Z$ by the relative description. From $(u+z)^2$, bracketing by $D\in\mathfrak{sp}(P_d)$ and subtracting the known disk term gives $2(Du)z$. This yields $P_d Z$ and then $\operatorname{Sym}^2 Z$ by bracketing with disk legs pairing to one. Thus the scalar group is $\mathrm{Sp}(A)$. Its simple Lie algebra is not any of the orthogonal ones in these ranks; the subdirect-product argument thus makes it independent of the entire product already obtained. Degree three repeats this same representation, not a second independent factor.

For fixed $L$, apply algebraicity of Hodge loci to the integral geometric variations of the required tensor spaces, including endomorphisms and the constant factor from $L$, with Tate twists to weight zero. Outside a countable union of proper closed loci, any rational Hodge vector continues as a Hodge vector on the universal cover (a germ that is everywhere Hodge continues by the identity theorem). The rational space of all such continuations at a fibre is monodromy-stable, of type $(0,0)$, and has a full lattice by intersection with the ambient integral lattice modulo torsion. A polarization is positive definite on it, hence the image there is finite. Thus every very general rational Hodge vector is fixed by **connected** monodromy. This argument does not assert that all invariant vectors of an arbitrary variation are Hodge. One exceptional set suffices for all powers and degrees for each fixed $L$.

There is no invariant vector on $P$, and the complex commutant on it has dimension four by the independent standard factors. Thus there are no rational $(1,1)$ classes on $P$ and its Hodge endomorphism algebra is exactly the already realized $E\times\mathbf Q$. Semisimplicity gives two nonisomorphic simple rational summands. In particular, writing $T_{\rm tr}$ for the transcendental space and $m_x$ for the number of components of $Y_x$, one gets the sharper identities
\[
 T_{\rm tr}(X)=q^*T_{\rm tr}(Y)\perp W_E\perp W_0,\qquad
 \rho(X)=\rho(Y)+\sum_{x\in S}(m_x-1).
\]
There are no Hodge homomorphisms between either new block and the fixed transcendental space, again by connected monodromy. In particular each new block has nonzero holomorphic two-forms.

## 5. Product theorem and a sharper boundary statement

In Künneth components separate the plus positions $q^*H^*(Y)$, the constant $L$, the marked vertical Tate classes, and the variable systems just computed. In a fixed variable multidegree, invariants of connected monodromy are themselves of diagonal Hodge type: the Hodge circle on these positions lies in the displayed group. Indeed it centralizes $E$, preserves the individual forms, has determinant one on each orthogonal space by connectedness, and acts on degree three as on degree one since the Lefschetz class is of diagonal type. It acts trivially on the vertical classes. This converse is specific to the variable positions.

The orthogonal and symplectic first fundamental theorems give the following generators, with products and permutations on disjoint positions:

* Metric tensors on the four orthogonal spaces. Algebraic rational classes spanning them after complexification are the projected diagonals with a basis of $E$ on one leg of $W_E$, and the projected $W_0$ diagonal. The matrix of the three embeddings on a field basis is invertible by separability.
* Alternating tensors on $A$, pulled back from $(\Delta_C-\Gamma_\tau)/2$ and multiplied by $h$ on precisely the legs of degree three. These are algebraic, as are the separate vertical differences.
* If enough legs occur, volume tensors on the individual orthogonal spaces. A rational description for the field block is
\[
 \mathcal D_E=\{t\in\textstyle\bigwedge_{\mathbf Q}^{d_E}W_E:\ (a^{(i)}-a^{(1)})t=0\ \text{for all }i\},
\]
where $a$ generates $E$, the exterior power is viewed inside the tensor power, and superscripts denote tensor legs. Over $\mathbf C$ the equations force all legs into the same eigenspace, so this is the direct sum of the three top exterior lines. The other space is $\mathcal D_0=\bigwedge^{d_0}W_0$. These are rational Hodge classes of codimensions $d_E,d_0$ on the corresponding powers of $X$, by the Hodge-circle argument. The former has dimension one over $E$ acting on the first leg, the latter dimension one over $\mathbf Q$. Hence one nonzero rational class in each suffices to test algebraicity of that entire space, using the algebraic correspondences. No individual embedding need be rational.

This list spans over $\mathbf Q$: the rational generators span the complex invariant space after extension, so one can extract a rational basis. A rational Hodge class is invariant on the variable positions; expanding there in that basis leaves rational Hodge coefficients of complementary type on $Y^a\times L$, since the basis is of pure diagonal type. If $k<\min(d_E,d_0)$ no volume is available, giving exactly IX.127, including the unconditional fully minus assertion when $L$ is a point. In particular replacing connected $\mathrm{SO}$ by disconnected $\mathrm O$ to discard volumes at larger powers would be incorrect.

**Degree-by-degree improvement.** Denote the rational Hodge conjecture in codimension $c$ by $\mathrm{HC}^c$. Put $n=2k+\dim L$, $b=\min(k,c,n-c)$. For the same very general parameters and $0\le c\le n$,
\[
 \mathrm{HC}^c(X^k\times L)\quad\Longleftrightarrow\quad
 \mathrm{HC}^c(Y^k\times L)\ \text{ and algebraicity of }\mathcal D_j
 \text{ for every }j\in\{E,0\}\text{ with }d_j\le b.
\]
Indeed any determinant term consumes $d_j$ surface positions, codimension $d_j$ and complementary codimension $d_j$. For sufficiency, a variable tensor on $k-a$ positions of codimension $v$ leaves a coefficient of codimension $c-v$ on $Y^a\times L$. Multiply that coefficient by an ample class to power $v$ on the missing $Y^{k-a}$, apply $\mathrm{HC}^c(Y^k\times L)$, then multiply by the complementary power and push down, dividing by the nonzero top degree. This is legitimate since $0\le v\le 2(k-a)$. For necessity, normalized finite pushforward recovers the fixed conjecture. For each listed determinant class, pad by an ample power $c-d_j$ on $X^{k-d_j}\times L$, apply the conjecture on the product, and extract by the complementary power and pushforward. The inequalities defining $b$ are exactly what makes this possible; empty factors use the unit. Thus for arbitrary $k$ the transfer still holds in all codimensions or complementary codimensions below the first rank. For all powers together the only additional algebraicity questions beyond the fixed powers are the two determinant tests.

## 6. Optional period refinement

Using the standard semistable canonical-extension description of the Hodge bundle and Fujita semipositivity, one even has nonzero periods **in every embedding**. Let $\mathcal F_i$ be the corresponding Hodge line in $f_*\omega_{Y/B}$; the flat Hodge projectors extend on the canonical extension, so these are direct summands and $\deg\mathcal F_i\ge0$. Flat base change and finite duality give $g_*\omega_{X/C}=p^*f_*\omega_{Y/B}$ and $(p_*\omega_C)^-=\omega_B\otimes M$. The relative operators act fibrewise on the relative one-form in a local expression $dt\wedge\alpha_t$ of a two-form, and the vertical projectors kill two-forms. Therefore
\[
 h^{2,0}(W_i)=h^0(B,\omega_B\otimes M\otimes\mathcal F_i)
 =g(B)-1+N/2+\deg\mathcal F_i\ge g(B)-1+N/2.
\]
The equality is Riemann–Roch since $\deg M=N/2>0$. This refinement is not required for exactness or for the product theorem.
