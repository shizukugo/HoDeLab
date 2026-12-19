# VII.19 — Jacobian reduction and the four-dimensional bound

**Verdict.** The reduction to a Jacobian elliptic surface works even with multiple fibers on the original minimal surface. The weighted model is quasismooth but not smooth as a coarse surface. More simply, there is a direct bound on the period rank in the presence of the fixed rank-two summand, without singular-space period theory or an infinitesimal Torelli hypothesis. It excludes the endpoint for a very general member of the five-dimensional period locus, not for every Picard-one member.

## 1. Passing to the Jacobian

Let $Y$ be a smooth connected minimal projective complex surface with $\kappa=1$, $p_g=3$, $q=0$, $\rho=2$. The Iitaka fibration, taken with connected fibers, is a relatively minimal genus-one fibration $f:Y\to B$. Pullback of differentials gives $g(B)\le q=0$, so $B=\mathbf P^1$. A fiber class $F$ is nonzero isotropic. In the rank-two Néron–Severi space $F^\perp=\mathbf QF$ by the index theorem. Every component of every fiber lies in this perpendicular. If a support were reducible, connectedness would give two distinct components meeting with positive intersection, impossible. This proves irreducibility of the **support**, not multiplicity one.

Use the **relatively minimal smooth projective** surface $j:J\to B$ of the generic Jacobian, not a possibly singular relative Picard space. [Cossec–Dolgachev–Liedtke, *Enriques Surfaces I*, Prop. 4.3.1, Prop. 4.3.7, Prop. 4.3.14 and Cor. 4.3.18](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf#page=405) give existence, the Jacobian canonical bundle formula, equality of the two Euler characteristics, and equality of all Betti and Picard numbers, for global genus-one fibrations without a section hypothesis on $Y$. See also [Kawabe, §§7–8, especially Props. 7.12, 7.14, 7.19](https://arxiv.org/pdf/2201.06162#page=24). In particular

$$\chi(\mathcal O_J)=4,\quad e(J)=48,\quad q(J)=0,\quad p_g(J)=3,\quad b_2(J)=46,\quad \rho(J)=2.$$

The section $O$ has intersection one with each scheme fiber, ruling out multiples on $J$. The same perpendicular argument on $J$ rules out reducible supports; every fiber there is integral. A primary local comparison giving an alternative proof is [Liu–Lorenzini–Raynaud, *Néron models, Lie algebras, and reduction of curves of genus one*, Thm. 6.6](https://www.math.u-bordeaux.fr/~qliu/articles/LLR.pdf): over each completed trait with residue field $\mathbf C$, the minimal regular torsor model has type $mT$ if its Jacobian has type $T$, with $m$ the **local** period. Multiplying all multiplicities does not change the topological Euler contribution. Thus one may also deduce $e(J)=e(Y)$ and then $\chi(\mathcal O_J)=4$ by Noether, since both squares are zero. There is no need to identify the actual schemes of corresponding fibers.

Writing $L=(R^1j_*\mathcal O_J)^{-1}$ gives $L=\mathcal O_B(4)$ and

$$K_J\simeq j^*(\omega_B\otimes L)=j^*\mathcal O_B(2),\qquad O^2=-4$$

by the formula and adjunction on $O$. By contrast, on $Y$ there can be the additional term $\sum (m_t-1)D_t$ for fibers $m_tD_t$ (ibid., [Thm. 4.1.6](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf#page=380)); it is not legitimate to omit it on $Y$. Over $\mathbf C$ there are no wild fibers; here even Leray and $q=0$ kill the torsion of $R^1f_*\mathcal O_Y$.

Let $A$ be a multisection of degree $n>0$ (an ample divisor suffices). Over $K=\mathbf C(B)$ the morphism $y\mapsto [ny-A_K]$ from the generic curve to its degree-zero Picard variety is defined over $K$. Over $\bar K$ choose an origin: the morphism becomes $[n]$ followed by translation, of degree $n^2$. It induces a dominant rational map $r:Y\dashrightarrow J$. Resolve its graph by a succession of point blowups $p:\widetilde Y\to Y$ with $h:\widetilde Y\to J$. On transcendental parts $h^*T_J\subset p^*T_Y$, since every divisor, including exceptional curves, pushes to a divisor class or to zero. Thus $r^*=p_*h^*$ there and $(r^*)^\dagger r^*=n^2I$. Surjectivity follows either by the equal ranks $44$ or just from equal $p_g$: the nondegenerate image contains all holomorphic two-forms, so its rational Hodge orthogonal complement in $T_Y$ has type $(1,1)$ and is zero by Lefschetz. Consequently $r^*/n:T_J\xrightarrow{\sim}T_Y$ is a rational Hodge **isometry**. There is no assertion about an integral inverse or the extension of $r$ to all of $Y$. In particular the two copies of $T$ and their positive rank-two residual plane transfer to $J$.

## 2. The two Weierstrass models

The short Weierstrass model in the ordinary projective bundle over $B$ is

$$Y_1^2 Z=X^3+A_{16}(s,t)XZ^2+B_{24}(s,t)Z^3,$$

where $A_{16}\in H^0(L^4)$, $B_{24}\in H^0(L^6)$ and the discriminant is not identically zero. The inverse normal bundle of $O$ on $B$ is $L$. Only fiber components not meeting the section are contracted in this model, so here the total space is smooth and **is $J$**. Singular fibers can be nodal or cuspidal plane cubics ($I_1$, II). See [Kloosterman, *Chevalley–Weil formula for hypersurfaces in projective bundles …*, introduction and Remarks 2.4–2.5, Lemma 2.6](https://rendiconti.dmi.units.it/volumi/50/006.pdf#page=6). The introduction explicitly discusses the quasismooth weighted model for irreducible fibers. Do not require a simple-root discriminant: that would discard cusps.

The weighted hypersurface

$$W=\{y^2=x^3+A_{16}(s,t)x+B_{24}(s,t)\}\subset\mathbf P(1,1,8,12)$$

of degree $24$ is different: it contracts $O$. See also [Kloosterman, *Mordell–Weil lattices and toric decompositions of plane curves*, end of §4](https://arxiv.org/pdf/1508.04300#page=17). Here is a local verification avoiding any reliance on a general weighted smoothness criterion:

* The charts $s\ne0$ and $t\ne0$ are the ordinary affine Weierstrass charts, together $J\setminus O$. The corresponding affine cone opens are smooth, a $\mathbf G_m$ factor times a smooth chart.
* On the singular line $s=t=0$ of the ambient space the equation gives just $P=[0:0:1:1]$, with $x,y\ne0$. At every nonvertex lift $2y\ne0$, proving quasismoothness there too. In a local cover $x=1$ take the branch $y$ near $1$. Its stabilizer inside $\mu_8$ is $\mu_4$, acting scalarly on $(s,t)$; $y$ is eliminated by the implicit function theorem. Thus the coarse germ is $\frac14(1,1)$, **not** a rational double point, and there are no other singularities.
* The minimal resolution of this scalar quotient has one exceptional $\mathbf P^1$ of normal bundle $\mathcal O(-4)$ (the quotient of the blown-up plane has transverse parameter the fourth power). On the directional chart put $u=s^4$, $v=t/s$. Then $y=\sqrt{1+u^4A_{16}(1,v)+u^6B_{24}(1,v)}$ near $1$, and the corresponding ordinary projective cubic coordinates are $[X:Y_1:Z]=[u:y:u^3]$. They extend to $[0:1:0]$ at $u=0$ with $X/Y_1$ a transverse parameter. The other chart is identical with $s,t$ exchanged. This identifies the resolved space with $J$, exceptional curve $O$, and resolves the pencil $[s:t]$.

For deformations one can work entirely with the smooth ordinary projective-bundle family over the Zariski open of pairs $(A_{16},B_{24})$ with nonzero generic discriminant and smooth total surface. No quotient of this parameter space and no simultaneous resolution of moving singularities are needed. The fiber and zero section give a constant hyperbolic plane (matrix $\left(\begin{smallmatrix}0&1\\1&-4\end{smallmatrix}\right)$); its orthogonal $N$ has rank $44$ and is a polarized variation even at Picard jumps. It agrees with $T_J$ at rank two.

## 3. Direct four-dimensional estimate on the smooth surface

Let $0\ne\omega\in H^0(J,K_J)$, $D=(\omega)$. Because $j_*\mathcal O_J=\mathcal O_B$, $D$ is the pullback of a degree-two divisor on $\mathbf P^1$, hence two fibers, possibly coincident or singular. Contraction identifies $\mathcal T_J\simeq\Omega^1_J\otimes K_J^{-1}$ and gives the exact sequence

$$0\longrightarrow\mathcal T_J\xrightarrow{\lrcorner\omega}\Omega^1_J\longrightarrow\Omega^1_J|_D\longrightarrow0.$$

This is an identity of sheaves even along a double fiber in $D$. Since $H^0(\Omega^1_J)=0$, the kernel of $H^1(\mathcal T_J)\to H^1(\Omega^1_J)$ is isomorphic to $H^0(\Omega^1_J|_D)$.

**Fiber estimate.** For any fiber $G$, $K_J|_G\simeq\mathcal O_G$, so $\Omega^1_J|_G\simeq\mathcal T_J|_G$. The kernel of $dj:\mathcal T_J|_G\to\mathcal O_G$ is $\mathcal T_G$ by dualizing the conormal sequence. For smooth $G$ this bounds $h^0$ by $1+1$. For singular $G$ the differential vanishes at the singular point, so its global image consists of constants vanishing there, i.e. zero. Thus $h^0(\mathcal T_J|_G)=h^0(\mathcal T_G)$. A derivation lifts to the normalization $\mathbf P^1$ vanishing above the singular point: at a node $ab=0$ the relation gives $D(a)\in(a)$, $D(b)\in(b)$; at a cusp write the induced rational vector field $c(t)\partial_t$ and use $2tc(t),3t^2c(t)\in\mathbf C[[t^2,t^3]]$ to obtain $\operatorname{ord}_t c\ge1$. Hence $h^0\le2$ (at most one at a node). This avoids incorrectly treating the relative differential sheaf as locally free at a cusp. For $D=2G$ use the two-step filtration whose graded pieces are $\Omega^1_J|_G$ and $\Omega^1_J|_G\otimes\mathcal O_G(-G)\simeq\Omega^1_J|_G$. Therefore in all cases

$$\dim\ker\big(H^1(\mathcal T_J)\xrightarrow{\lrcorner\omega} H^1(\Omega^1_J)\big)\le4.$$

In a marked smooth variation, a flat positive rank-two Hodge plane of types $(2,0),(0,2)$ has a locally constant $(2,0)$ line: the complexified fixed binary quadratic form has just two isotropic lines. Pick a flat generator $\omega$. The derivative of the period map on $\omega$ is the Kodaira–Spencer class contracted with $\omega$ ([Griffiths, *Periods of integrals on algebraic manifolds II*, local period differential](https://publications.ias.edu/sites/default/files/periodsofintegralII68.pdf); equivalently, infinitesimal transition vector fields $v_{ij}$ yield the Čech class $\iota_{v_{ij}}\omega$). This derivative is zero on the persistent locus. The entire Kodaira–Spencer image there has dimension at most four, and so does the period image. The parameter space itself may have extra coordinates: no assertion of an injective parameter-to-moduli differential is necessary.

## 4. Quantifier and incidence safeguard

One must ensure persistence, not assume it from the fiberwise decomposition. On the product of the smooth sextic-form parameter space with the above smooth Weierstrass parameter space use the weight-zero polarized variation $\operatorname{Hom}(M\oplus M,N)$, where $M$ is primitive $H^2$ of the degree-two K3 family. An occurrence gives a rational injective Hodge map $I$ of rank $42$ with nondegenerate image and positive orthogonal of rank two. Clear denominators. [Cattani–Deligne–Kaplan, Thm. 1.1](https://arxiv.org/pdf/alg-geom/9402009#page=2) gives countably many algebraic incidence spaces (integral Hodge elements with bounded polarization norm, finite over the product in the sense of a finite morphism). On each local branch the map is flat; the rank and signature conditions persist by parallel transport. The two columns of $I$ need not be mutually orthogonal. The orthogonal plane is flat and Hodge, supplying exactly the remaining holomorphic line by the Hodge numbers.

On any smooth piece of such an incidence, locally mark the systems. Then

$$H^{2,0}(J)=I(\ell\oplus\ell)\oplus\mathbf C\omega,\qquad \ell=H^{2,0}(S).$$

The map from $\ell$ to this three-plane is immersive: the line is recovered by projection onto the first fixed copy of $M$ along the second and the orthogonal plane. Thus the K3 period rank along that piece is at most four. Algebraically, the smooth affine sextic parameters have dimension $28$ and nine redundant coordinates (projective changes and scaling), with period fibers locally of dimension nine by polarized local Torelli and the double-plane presentation. Equivalently one may use an étale moduli chart. The closure of each algebraic incidence projection has dimension at most $9+4=13$ in affine forms, by generic rank in characteristic zero. A local five-dimensional RM period family with all coordinate choices has dimension $9+5=14$. Hence the exceptional members are contained in countably many proper algebraic conditions. In particular one need not assume any universal family of original surfaces $Y$ or of their maps. Without such algebraicity or a stated analytic interpretation of ‘very general’, taking Zariski closures of arbitrary low-dimensional analytic images would not be justified.

**Conclusion.** The Jacobian step is valid, the singular ambient point is fully accounted for, and the four-dimensional period bound already follows on the smooth Jacobian. This excludes the elliptic alternative at a very general cubic-RM period and leaves $p_g\ge4$ for a detecting irreducible component there. It does not exclude exceptional special periods or arbitrary factorization through correspondences rather than rational maps.
