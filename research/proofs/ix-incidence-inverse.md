# IX.39 · An incidence inverse for K3 families over a surface

**Referee and extensions.** [Independent audit](../reviews/ix-incidence-ref.md), including a compact-support alternative, a second conductor and a weighted polynomial test. This theorem concerns geometric families of period rank two or its stated local substitute; it does not assert that a period domain contains such an incidence surface.
Work over $\mathbf C$, with rational cohomology and rational coefficients on cycles. Let $B$ be a smooth connected quasi-projective surface, $f:X\to B$ a smooth projective polarized K3 family and $V=R^2f_*\mathbf Q$. Write $T(X_t)=\mathrm{NS}(X_t)_{\mathbf Q}^{\perp}$, using the **actual** Picard group at $t$. We allow a second such family $X'$, with the same notation primed. In the self case take $X'=X$.

## 1. The theorem

Let $a:V\to V'$ be a flat Hodge morphism. An action on the primitive or generic transcendental variation can first be extended by zero on its orthogonal complement. Fix $t\in B$ where neither family has a curve of constant periods through $t$. This condition holds at general $t$ if the two local period maps have generic rank two: at a rank-two point the local period map is an immersion.

Suppose there is a one-parameter algebraic family of rational parameter curves through $t$ sweeping $B$. Precisely, on compactifying and resolving, the incidence data are
$$
 D\xleftarrow{\ \pi\ }W\xrightarrow{\ g\ }\bar B,\qquad E\subset W,\qquad g(E)=t,
$$
where $D$ is a smooth projective curve, $W$ a smooth projective surface, $\bar B$ a smooth projective completion, $g$ dominant, the general fibre of $\pi$ a smooth rational curve, and $E$ a section. A marked preimage of $t$ can be obtained by finite base change in $D$ if necessary: take a component of the inverse image of $t$ dominating the curve of members, normalize it and take the induced section. One resolves the graph of the evaluation and uses properness to extend the section. The maps from the individual parameter curves need not be embeddings.

Put $W^0=g^{-1}B$ and $C_s=W^0\cap\pi^{-1}(s)$. For general $s\in D$, let $Y_s$ and $Y'_s$ be smooth projective threefold models of the two families pulled back to $C_s$.

**Incidence theorem.** If $Y_s,Y'_s$ are uniruled for very general $s$, there is a cycle in $\mathrm{CH}^2(X_t\times X'_t)_{\mathbf Q}$ inducing $a_t$ on $H^2$. If the hypotheses hold for very general $t$, the action is induced by a relative cycle after shrinking $B$. In the self case the rational Hodge conjecture then holds for the square of a very general member. In particular the theorem applies to **any** family of period rank two on an open of $\mathbf P^2$ for which the total threefold over a very general line is uniruled.

Only one pencil through each $t$ is needed; the pencil, the bad members and the cycles need not initially be chosen algebraically in $t$. There is a weaker hypothesis than uniruledness, given in §3. The proof does not need the action on all of $H^3$ to be geometric, nor even a compact projector onto parabolic cohomology. Under that weaker hypothesis rationality of the general parameter curve is unnecessary.

For the pencil of lines through $t$, $W=\operatorname{Bl}_t\mathbf P^2$ and the inverse on $T(X_t)$ is simply
$$
                 -{}^t\Gamma'\circ\bar A\circ\Gamma .
$$
The minus sign is the self-intersection of the exceptional section. In general a vertical correction to the section handles contracted components of special members. In particular it is not necessary to assume that all those members remain irreducible.

## 2. The corrected section and the entire boundary

Blow up points of special fibres of $W$ if needed so that the reduced singular fibres together with the section have simple normal crossings. The strict transform of the section remains a section. Write $F_i$ for the finitely many **vertical** curves contracted by $g$ to $t$. Let
$$
       E_* = E+\sum_i d_iF_i,\qquad E_*\cdot F_i=0\quad\text{for all }i,
       \qquad m=-E_*^2.
$$
These equations have a rational solution and $m>0$. Indeed $g$ is generically finite, so for an ample $H$ on $\bar B$ the class $g^*H$ has positive square. The intersection form on its perpendicular in $\mathrm{NS}(W)_{\mathbf Q}$ is negative definite by the Hodge index theorem. Subtract the orthogonal projection of $E$ to the span of the $F_i$ in that space. The answer is nonzero numerically since it meets a general fibre of $\pi$ in degree one. This also explains why a blowup on the section cannot be used to increase the return artificially.

Take a smooth projective model $r:Z\to W$ unchanged over $W^0$, where it is exactly $X\times_B W^0$. Use $r':Z'\to W$ for the second family. One can take projective closures over $W$, resolve and make the boundaries normal crossings, leaving the given smooth opens untouched (see [Bierstone–Milman, Theorem 1.1 and §1.1](https://arxiv.org/pdf/math/0702375)). Set $q=\pi r$, $q'=\pi r'$. For each component $J$ in $E_*$ we have $Z_J=X_t\times J$. Pullback from $X_t$ followed by divisor Gysin to $Z$, summed with the coefficients of $E_*$, defines
$$
   \Gamma\in\mathrm{CH}^3(X_t\times Z)_{\mathbf Q},\qquad
   \Gamma_*:H^2(X_t)\longrightarrow H^4(Z).
$$
Use the analogous $\Gamma'$ for $Z'$. Then
$$
      {}^t\Gamma\circ\Gamma=-m\Delta_{X_t},\qquad
      {}^t\Gamma'\circ\Gamma'=-m\Delta_{X'_t}.                         \tag{1}
$$
Indeed the two surface coordinates coincide on the intersection. Distinct components contribute their intersection numbers and a repeated component contributes the degree of its normal line, pulled back from $W$, by self-intersection. This gives (1) already for rational Chow correspondences.

We record the support argument **before** constructing the middle cycle. For any nonempty affine open $U\subset D$ disjoint from the vertical correction values set
$$
      P=W^0\cap\pi^{-1}U,\qquad G=r^{-1}P,\qquad K=Z\setminus G.
$$
Use $G',K'$ for the other side. For every $v\in T(X_t)$,
$$
        (\Gamma_*v)|_K=0\quad\text{in }H^4(K).                       \tag{2}
$$
In particular, $\Gamma_*v$ is orthogonal to the kernel of $H^4(Z)\to H^4(G)$. Both assertions hold on the primed side as well.

Here are the details, including nonnormal or multiple missing fibres. On any smooth connected parameter curve where the K3 periods vary, the monodromy invariants in $H^2$ of a fibre are divisor classes. By [Deligne, *Théorie de Hodge II*, (4.1.1)–(4.1.2)](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf) they form a constant Hodge structure; if it had a nonzero $(2,0)$ part it would contain the whole period line and the periods would be constant. Now apply Lefschetz $(1,1)$. In particular, for a smooth K3 family over such a curve, the Gysin of a transcendental class of one fibre is zero in the compactly supported $H^4$ of the open threefold: its pairing with every ordinary $H^2$ class vanishes, since restrictions of the latter are invariant. This uses Poincaré duality, not an assertion that a singular threefold satisfies it.

By [Deligne, *Théorie de Hodge III*, (8.2.5), (8.2.7)–(8.2.8)](https://www.numdam.org/item/PMIHES_1974__44__5_0.pdf), to test (2) it is enough to pull back to resolutions of the irreducible components of $K_{\rm red}$. Indeed the kernel on $H^4(K)$ of pullback to their disjoint union has weights at most three, whereas the restriction from $H^4(Z)$ has pure weight four. Components over $W\setminus W^0$ are disjoint from the support of $\Gamma$. A component of an omitted $q$-fibre meeting that support lies over a component $L$ of the corresponding $\pi$-fibre. Over $L^0=L\cap W^0$ there is just the smooth K3 family, and the resolution can be left unchanged there. There are no extra divisorial components over points of $W^0$, by smoothness of $r$ there.

* If $g(L)=t$, the component is $X_t\times L$. The restriction equals $v\otimes c_1(\mathcal O_W(E_*)|_L)$, with rational divisor notation, by transverse intersection and self-intersection. This vanishes by $E_*\cdot L=0$.
* If $g(L)$ is another point, there is no intersection. Otherwise every point of intersection with $E_*$ is over $t$, and the periods on $L^0$ vary by hypothesis. On the resolution the restriction is the sum of the point-fibre Gysins of $v$, with the local intersection coefficients. Each Gysin factors through the compactly supported group of the smooth family over $L^0$ and vanishes by the preceding argument.

This proves (2), independently of the multiplicities of the omitted fibres. Equivalently, $\Gamma_*v$ lifts to $H_c^4(G)$ by the sequence of the pair $(Z,K)$, which proves the orthogonality by cup product. Thus **every** class supported on the total omitted set is harmless after pairing with the corrected section. No finite-monodromy claim about that set as $t$ varies is involved.

## 3. The middle operator and a weaker geometric condition

Shrink the nonempty affine $U$ so that $Y=Z_U$ and $Y'=Z'_U$ are smooth projective over $U$ with fibres $Y_s,Y'_s$ as above. The pairs $(Y_s,G_s)$, $(Y'_s,G'_s)$ and $(\pi^{-1}s,C_s)$ can be taken topologically locally trivial there, by generic smoothness on the compact models and all the strata of normal crossing boundaries, or stratified local triviality. Write $q^o:G\to U$. On $U$ use the following local systems, displayed at $s$:
$$
 \mathscr L_s=H_c^3(G_s)\xrightarrow{\mu_s}
 \mathscr M_s=H^3(Y_s)\xrightarrow{\rho_s}
 \mathscr N_s=H^3(G_s),\qquad c_s=\rho_s\mu_s,\quad I_s=\operatorname{im} c_s .
$$
Here $\mu$ is extension from compact supports and $\rho$ is restriction. Compact and ordinary Leray for the smooth projective K3 family over $C_s$ give canonically
$$
       \mathscr L_s=H_c^1(C_s,g^*V),\qquad \mathscr N_s=H^1(C_s,g^*V).
$$
Only one term occurs in total degree three, since K3 surfaces have no odd cohomology and the base is a curve. Denote by $a_s^{[1]}$ the map on ordinary coefficient cohomology and also its restriction $I_s\to I'_s$.

**Weaker hypothesis.** For very general $s$ it suffices to have an actual codimension-three correspondence $A_s$ from $Y_s$ to $Y'_s$ satisfying
$$
              \rho'_s (A_s)_*\mu_s = a_s^{[1]}c_s .                   \tag{3}
$$
This is a compression: terms in $\ker\rho'_s$ are allowed. We do not prescribe the action off $\operatorname{im}\mu_s$. Nor do we need $\mu_s$ to be injective on any chosen lift of $I_s$.

### A cohomological comparison, not an algebraicity assumption

Let $R$ resolve the closure of $Z_{W^0}\times_{W^0}Z'_{W^0}$ in $Z\times_W Z'$, unchanged on that open. Write $p_1,p_2$ for its two projections. On the smooth projective family of products over $W^0$ the tensor for $g^*a$, using cup product, is an invariant class of degree four and type $(2,2)$. Deligne's global invariant cycle theorem loc. cit. gives a **rational Hodge class** $b\in H^4(R)$ restricting to this tensor: the restriction from the smooth compactification surjects onto the invariant part and one splits its kernel in polarizable pure Hodge structures. Nothing says $b$ is algebraic.

Shrink $U$ further so $R_U\to U$ is smooth projective. Pullback by $p_1$, cup with $b$ and proper pushforward by $p_2$ define a degree-preserving cohomological operator $B$ from $Y$ to $Y'$ over $U$ and Hodge maps $B_s:\mathscr M_s\to\mathscr M'_s$. We have
$$
                 \rho'_s B_s=a_s^{[1]}\rho_s .                         \tag{4}
$$
Indeed over $C_s$ the projections are those of the product of the two smooth K3 families, and the correspondence acts on $R^2$ by the specified tensor. Restriction commutes with proper pushforward, and the single Leray term in degree three gives (4). In particular the induced $I_s\to I'_s$ is Hodge: (4) composed with $\mu_s$ gives it on the quotient by $\ker c_s$. The images $I_s,I'_s$ are polarizable pure Hodge structures, being subquotients of the compact middle cohomologies.

### Why uniruledness suffices

For a smooth projective uniruled threefold $Y_s$, a sum $L$ of curve $H^1(-1)$'s surjects onto $\mathscr M_s$ by algebraic correspondences. Resolve a generically finite dominant rational map $S\times\mathbf P^1\dashrightarrow Y_s$ with $S$ a smooth projective surface, by smooth blowups. Pull-push splits up to the degree. The [blowup formula of Manin](https://doi.org/10.1070/SM1968v006n04ABEH001070) adds only curve $H^1(-1)$'s in degree three. For $S\times\mathbf P^1$ use $H^3(S)$ and $H^1(S)(-1)$. A smooth ample curve in $S$ surjects by Gysin onto $H^3(S)$ by dual weak Lefschetz; its $H^1$ also maps onto $H^1(S)$ by splitting the restriction injection in Hodge structures, with the splitting algebraic by Lefschetz $(1,1)$ on the curve times $S$.

For surjections $h:L\to\mathscr M_s$ and $h':L'\to\mathscr M'_s$ so obtained, ${}^th$ is injective by Poincaré duality. Any Hodge map $\mathscr M_s\to\mathscr M'_s$, in particular $B_s$, factors as $h' d\,{}^th$ by semisimplicity. The Hodge map $d:L\to L'$ is algebraic by Lefschetz $(1,1)$ on curve products. This proves (3).

### Only the relevant pieces need come from curves

More generally the same construction gives (3) if there are curve correspondences $h,h'$ as above, not necessarily surjective, such that
$$
 (\ker(a_s^{[1]}|_{I_s}))^\perp\subset\operatorname{im}(\rho_s h),
 \qquad a_s^{[1]} I_s\subset\operatorname{im}(\rho'_s h').             \tag{5}
$$
The perpendicular is inside $I_s$ for its nondegenerate alternating form: pair a compact lift with an ordinary image. This form is well-defined and nondegenerate since $c_s$ is the forget-supports map and $H_c^3(G_s),H^3(G_s)$ are in perfect duality, with $c_s$ skew-adjoint in this pairing. If ${}^th\mu_s x=0$, then $x$ pairs trivially with $\rho_s h(L)$ by adjunction. Hence $c_s x$ belongs to $\ker(a_s^{[1]}|_{I_s})$ by (5). Thus ${}^th\mu_s x\mapsto a_s^{[1]}c_s x$ is a well-defined Hodge map on its image, by strictness of morphisms of mixed Hodge structures and (4). Extend it across $L$ and lift through $\rho'_s h'$ by splitting pure Hodge structures. The resulting $d$ again gives an algebraic $h'd\,{}^th$ with (3).

Finally spread (3) over a smaller $U$. Use the countable collection of products of relative Hilbert schemes of the projective fibre products, with rational coefficients, stratified into connected smooth strata. Cycle classes are flat on each such stratum, and (3) is a flat equality, also clear from (4). Some stratum satisfying it dominates. A closed point of its generic fibre gives a finite étale multisection over a smaller open. Trace its cycles and divide by the degree. This gives a relative codimension-three cycle $A$ on $Y\times_U Y'$ satisfying (3). Close it in $Z\times_D Z'$ to obtain a codimension-four correspondence $\bar A$ on $Z\times Z'$.

## 4. Passage through the incidence and return

For $u\in T(X_t)$, the restriction of $\Gamma_*u$ to $Y$ comes from
$$
    \mathbf H^4(U,Rq^o_!\mathbf Q)\longrightarrow H^4(Y).             \tag{6}
$$
Indeed over $U$ the vertical correction has disappeared and the support is $X_t\times U\subset G$, proper over $U$. Apply $Rq^o_!$ to the divisor Thom morphism for this closed immersion and use the pullback of $u$ to $X_t\times U$. Thus supports in (6) are compact **only in the fibre direction**. The value of this lift in each $H_c^4(G_s)$ is the Gysin from the marked K3 fibre and is zero by §2, since the periods on $C_s$ vary. The affine curve $U$ has cohomological dimension one for local systems. Leray for (6) therefore puts the lift in the canonical $H^1(U,\mathscr L)$, and its image in $H^4(Y)$ is
$$
     H^1(U,\mu)\gamma \ \in\ H^1(U,\mathscr M)\ \subset\ H^4(Y)
                     \quad\text{for some }\gamma\in H^1(U,\mathscr L).  \tag{7}
$$
No splitting of the Leray filtration or injectivity of $H^1(U,\mu)$ is used.

On the compact families over $U$ we also have
$$
          B\big((\Gamma_*u)|_Y\big)=(\Gamma'_* a_tu)|_{Y'}.          \tag{8}
$$
In fact the inverse image in $R_U$ of the section divisor is the smooth product $X_t\times X'_t\times U$; the pullback of its Gysin is transverse there. The restriction of $b$ to that product is **exactly** the constant Künneth tensor for $a_t$: $H^3(X_t\times X'_t)=0$ and $H^2(U)=0$. The projection formula and integration over the first K3 give (8). In particular there is no need to assume functoriality of a chosen splitting under a conjectural algebraic operator.

On $Y'$ the restriction of the action of $\bar A$ is the relative action of $A$ on $Y$, since the closure lies over the diagonal of $D$. Both $A$ and $B$ respect the Leray filtration in (7) and act there by the maps on $\mathscr M$. Explicitly, relative pullback, cup with the class on the relative product or $R_U$, and proper integration are morphisms of the direct-image complexes over $U$ with total degree shift zero; integration is the relative trace, or its composition with graph Gysin. Their stalk maps are the fibre actions by base change. The same functoriality applies to restriction $Y'\to G'$ on cohomology. Consequently (3), (4), (7) and (8) give
$$
       \delta=\bar A_*\Gamma_*u-\Gamma'_*a_tu\in H^4(Z'),\qquad
       \delta|_{G'}=H^1\!\left(U,\rho'(A_*-B)\mu\right)\gamma=0.  \tag{9}
$$
Here the right side is read in the canonical $H^1(U,\mathscr N')\subset H^4(G')$. We deliberately restrict to $G'$, not just to $Y'$; this is what permits (3) with arbitrary output in $\ker\rho'$.

By (2) on the primed side, $\delta$ pairs to zero with $\Gamma'_*v$ for every $v\in T(X'_t)$. Now (1) gives the required cycle on the transcendental part:
$$
     \boxed{\displaystyle -\frac1m\,{}^t\Gamma'\circ\bar A\circ\Gamma .}  \tag{10}
$$
Indeed both its action and $a_t$ are Hodge maps, hence carry $T(X_t)$ into $T(X'_t)$, where the pairing is nondegenerate. A Hodge map from $T(X_t)$ to a Tate structure vanishes by Lefschetz $(1,1)$ and duality. On the Néron–Severi summands correct the difference by divisor products using the inverse intersection matrix. This proves the fixed-point assertion. The Hodge class $b$ was only a comparison in the proof; it is absent from (10).

The same Hilbert-scheme and trace argument as in §3, now over $B$ for the full degree-two action, gives the relative assertion. The closure of a relative cycle gives the same action by continuation on smooth fibres of the original family, by refined restriction and flatness of its cohomology class.

For the self case, here is why one gets all very-general endomorphisms without first changing the base. By [Cattani–Deligne–Kaplan, Theorem 1.1 and Corollaries 1.2–1.3](https://arxiv.org/pdf/alg-geom/9402009), at a very general point the rational Hodge tensors in question continue as Hodge tensors on the universal cover (clear denominators and exclude the countably many proper loci). This applies also to divisor classes, so that generic NS is monodromy stable. Extend an endomorphism of the very-general $T$ by zero on generic NS. Its eigenvalue on the period line is constant along any path: it is continuous with values in a fixed finite spectrum. After a loop the two endomorphisms still agree there and vanish on generic NS. Their difference is zero on $T$ because $T$ is simple: a proper Hodge summand missing the period line would be of type $(1,1)$. Thus the extended endomorphism is single-valued. Apply the theorem to a basis, and use Künneth, divisor products and points for the rest of the square.

## 5. Consequences and geometric applications

### A conductor test in the rank-21 cubic case

Even without uniruledness, the transform on $I_s$ detects any flat $a$ nonzero on $T(X_t)$: otherwise (3) would hold with $A_s=0$. Suppose $\rho(X_t)=1$, $\operatorname{End}_{\rm HS} T(X_t)$ is a totally real cubic field acting flatly on the primitive system $V_0$, and the parameter curves are rational. Then $I_s$ comes entirely from $V_0$, since the constant polarizing line has zero parabolic $H^1$ on a punctured sphere. The fixed part of $V_0$ and its dual on $C_s$ vanish by §2. For local monodromies $M_p$ on $V_0$ at the missing points of $C_s\subset\mathbf P^1$ we obtain
$$
     0<\dim I_s=\sum_p\operatorname{rank}(M_p-1)-42\ \in\ 6\mathbf Z. \tag{11}
$$
Indeed $I_s=H^1(\mathbf P^1,j_*g^*V_0)$ for the open immersion $j$, by the exact sequence from $j_!$ to $j_*$ and Leray for $j$; $H^0,H^2$ vanish by the fixed-part assertion and compact-support duality. Add the local invariant stalks to the compact-support Euler characteristic to get (11). The cubic acts self-adjointly for cup product (the adjoint has conjugate eigenvalue on the period line, here the same real number), hence also for the alternating parabolic pairing. The three equal-dimensional real eigenspaces are mutually orthogonal and individually symplectic. Positivity follows by applying the zero-cycle test just given to the identity. In particular the conductor sum must be at least 48, and each individual rank is divisible by three by field linearity.

### Double planes of parameter degree up to six

Fix a line $\Lambda\subset\mathbf P^4$ and a homogeneous sextic $F$ in five variables. Planes through $\Lambda$ are parametrized by a plane $\mathbf P^2$. Suppose a general plane section of $F=0$ is a smooth sextic and the double planes have period rank two. Then **every very-general Hodge endomorphism of the transcendental lattice is induced by a relative correspondence**, and the square has the rational Hodge conjecture. There is no smoothness assumption on the ambient sextic. In coordinates the family is
$$
       w^2=F(x,y,t_0z,t_1z,t_2z),\qquad [t_0:t_1:t_2]\in\mathbf P^2 .  \tag{12}
$$
Equivalently on the chart $t_0=1$ each coefficient of $z^i$ may be a binary form of degree $6-i$ in $x,y$ with parameter degree at most $i$. This allows genuine sextic dependence, without a rational-connectedness test on a two-point evaluation cover.

A parameter line gives the planes in a fixed $\mathbf P^3$ through $\Lambda$. Away from $\Lambda$ each point lies on exactly one of these planes. Thus the total threefold is birational to the double cover of that $\mathbf P^3$ branched over the restricted sextic. For any line through a good parameter the latter polynomial is reduced: a repeated positive-degree factor would restrict to a repeated factor or make the good section identically zero. The double cover is integral and normal by the hypersurface criterion and regularity in codimension one. Its dualizing line is the pullback of $\mathcal O_{\mathbf P^3}(-1)$ by the double-cover formula. A pluricanonical form on a resolution restricts on the smooth locus and extends as a section of the corresponding invertible power of the dualizing line by normality. That line has no nonzero sections in positive powers. Thus the resolution is uniruled by [Miyaoka, theorem on p. 203](https://www.numdam.org/article/CM_1988__68_2_203_0.pdf). This proves the application, even when the threefold has noncanonical singularities.

There are nonscalar instances of (12). In coordinates $(y,z,Y_0,Y_1,Y_2)$ take
$$
       F=p(Y,y)+y\big(z^5-5q(Y,y)z^3+5q(Y,y)^2z\big),
$$
with $p,q$ homogeneous of degrees six and two, and restrict by $Y_i=t_i u$. For fixed $t$ this realizes arbitrary binary $p_t(u,y),q_t(u,y)$, so for very general $p,q$ and very general $t$ one gets the case $\rho=2$, $\operatorname{End}_{\rm HS}T=\mathbf Q(\sqrt5)$ of [van Geemen–Schütt, Theorem 1.1(5), §5.9](https://arxiv.org/pdf/2310.05196#page=17). Here and below the very-general restriction follows by taking the inverse images of the countably many exceptional loci in the product of coefficients and parameters, then taking general fibres of each proper locus.

For the period rank, specialize $q=0$ and $p=Y_0^6+y^6+Y_1Y_0^2y^3+Y_2Y_0^3y^2$. At $[1:0:0]$ the sextic $u^6+y^6+yz^5$ is smooth, and the two derivatives $u^3y^3,u^4y^2$ are independent modulo the Jacobian ideal $(u^5,6y^5+z^5,yz^4)$. A trivial first-order deformation of the K3 preserves the polarizing bundle since $H^1(\mathcal O)=0$, so preserves the complete double-plane map up to projectivities, whose branch derivatives lie in that ideal. Thus the Kodaira–Spencer rank is two. The period differential is injective on K3 deformations by contraction with the nowhere vanishing two-form ([Griffiths, *Periods of integrals on algebraic manifolds II*](https://publications.ias.edu/sites/default/files/periodsofintegralII68.pdf)). The rank condition is open. This supplies a degree-two RM example of the construction, not a Picard-one cubic one.

### A cubic check with genuinely quadratic coefficients

For a very general affine quadratic $Q(u,v)$ use the elliptic K3 models
$$
   y^2=x^3+(D_7(z)+u)x+Q(u,v)D_7(z)+v,
   \qquad D_7(z)=z^7-7z^5+14z^3-7z .
$$
Before imposing $c=Q(u,v)$ in place of the coefficient $c$ of $D_7$ in the last term, these are the three parameters of [van Geemen–Schütt, Theorem 1.1(7), §§4.2, 5.3–5.4](https://arxiv.org/pdf/2310.05196#page=15): scale $z$ to make the nonzero Dickson parameter one and rescale Weierstrass coordinates to normalize the leading coefficient in the $x$-term. Their three-dimensional moduli image gives period rank three generically, so a very general graph has rank two. The graphs sweep the three-space, hence inherit very general $\rho=4$ and cubic endomorphism field $\mathbf Q(\zeta_7+\zeta_7^{-1})$. Take smooth projective models on an open, for instance by spreading the resolved generic elliptic K3.

On a general parameter line the right side is quadratic in the line coordinate with nonzero leading coefficient $A=D_7(z)Q_2(\text{direction})$, where $Q_2$ is the quadratic part. Its discriminant has leading term $-4Ax^3$ in $x$, since the middle coefficient is at most linear in $x$. Projection to $(x,z)$ therefore has smooth conic generic fibre and the threefold is uniruled. The incidence inverse gives the nonscalar cubic action. The Dickson correspondences in these examples are independently known; these checks do not transfer the degree-four action of IX.32 to a degree-two Picard-one surface.

### Why the period-rank qualification matters

A surface of parameters alone is not sufficient for the boundary proof. Pull a varying one-parameter family back to a plane by projection from a fixed point $p$. In the pencil through $t\ne p$ the line $pt$ is isotrivial, and after resolving the projection the restriction of the section Gysin to the constant product over its strict transform need not vanish: it is $v$ times a point class. On the blowup of $p,t$ the strict transform has square $-1$ and meets the exceptional section over $t$ once. Adding it to the section to annihilate that intersection gives square zero, the fibre class of projection from $p$. Thus this argument does not convert an arbitrary one-parameter problem into a two-parameter one by adjoining a dummy variable.
