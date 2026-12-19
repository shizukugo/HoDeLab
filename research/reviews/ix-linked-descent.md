# IX.80e · One-sided vanishing and a torsion cycle on the branch

Extension proposed in the setting of [IX.80d](ix-integral-defect.md). The new argument requires independent audit; it does not resolve the parity of the actual integral algebraic lattice.
I get an unconditional vanishing **downstairs**, a nonzero rank-one 2-torsion Griffiths class on a threefold, and an exact extension problem for that particular cycle. I do not prove or disprove the extension. I also give a separate quadratic-slot construction over the net of genus-two curves. None of these steps uses division of an ordinary cycle by two.

Use the surface and notation of IX.80d, writing $T_0=h^\perp$, $A=13\alpha\in\operatorname{Br}(S)[2]$ (not the integer ring), $y\in T_0$ for the marking vector, so $A$ has Kummer lift $\bar y$ and $(y,T_0)\not\subset 2\mathbf Z$. Put
\[
 p:S\longrightarrow P=\mathbf P^2,\quad B\subset P\text{ the sextic},\quad
 X=S\times S\xrightarrow{\pi=p\times 1}Y=P\times S,\qquad R=B\times S.
\]
Identify the reduced ramification with $R$, and write $i:R\to X$. Let $U_0=P-B$, $V_0=S-p^{-1}B$, $U=U_0\times S$, $V=V_0\times S$. Put $M=\mathbf C(Y)$, $K=\mathbf C(X)=M(\sqrt d)$. Denote the linked symbol of IX.80d by $z\in H^3_{\rm nr}(X,\mathbf F_2)$; over $\mathbf C$ we suppress finite Tate twists, using compatible roots for reduction and the inclusion by 2. We use the IX.80d identification of the integral connecting class of $z$ with $\Gamma=\operatorname{ch}_2(W'_{\rm top})$ modulo algebraic classes, up to sign. In particular the action of $\Gamma$ is $338(b+2)$, and both its action and $26b$ give the same pairing modulo two on $T_0$:
\[
                    (\Gamma t,t')\equiv(y,t)(y,t')\pmod2.                 \tag{1}
\]
Here $338/26=13$ is odd; use IX.80a (7). The other inputs about the order, the known cycles and the index are exactly those of IX.80b and IX.80d.

**Results.** There is a unique $a\in\operatorname{Br}(U_0)[2]$ pulling back to $A$ on $V_0$; write $e=\partial_B a\in H^1(B,\mathbf F_2)$, a nonzero étale double-cover character. Then
\[
 \boxed{\ a_1\cup A_2=0\text{ in }H^4(M,\mathbf F_2),\qquad
         e_1\cup A_2=0\text{ in }H^3(\mathbf C(R),\mathbf F_2).\ }          \tag{2}
\]
The first vanishing is **before** pulling back by $p$ on the first factor. It is stronger than the automatic vanishing of $A_1 A_2$ from a common slot over $K$. The second says, for example, that a square class defining the branch étale cover is an actual reduced norm from the second quaternion over $\mathbf C(B\times S)$. In contrast the class $e\otimes\bar y$ is nonzero in ordinary $H^3(R,\mathbf F_2)$. Its support Bockstein gives a specified
\[
             0\ne \kappa\in \operatorname{Griff}^2(B\times S)[2].
\]
Here and below Griffiths means homologically trivial modulo algebraic equivalence. There is an exact alternative to the mod-four test:
\[
 \boxed{\quad 26b\text{ is algebraic}\quad\Longleftrightarrow\quad
    \kappa\in i^*\big(\mathrm{CH}^2(X)/\mathrm{alg}\big) .\quad}          \tag{3}
\]
The right side is restriction of ordinary cycles modulo algebraic equivalence, not merely extension of a topological class. In fact the intersection of the restriction image with $\operatorname{Griff}^2(R)$ is either zero or precisely $\langle\kappa\rangle$. Thus (2) supplies an actual nontrivial cycle on the branch, whether or not it extends. Neither the existence of that cycle nor the generic norm in (2) alone is a lift of $z$.

## 1. The one-sided double plane

The smooth branch has genus ten. With $H$ the plane line, $H^2(U_0,\mathbf F_2)$ sits in the Gysin sequence
\[
 0\to\mathbf F_2 H\to H^2(U_0,\mathbf F_2)\xrightarrow{\partial}H^1(B,\mathbf F_2)\to0.
\]
The left injection uses the even degree. Pullback to $V_0$ kills $H$ since the ramification has class $3h$. The kernel has dimension at most one: for the free cover use the exact sequence $0\to\mathbf F_2\to p_*\mathbf F_2\to\mathbf F_2\to0$ and $\dim H^1(U_0,\mathbf F_2)=1$ by Gysin. All pullbacks extend to $H^2(S,\mathbf F_2)$ by the ramification factor two on residues. Any extension $t$ pairs evenly with $h$: $p_*t$ vanishes over $U_0$ by transfer and $H^2(P,\mathbf F_2)\to H^2(U_0,\mathbf F_2)$ is injective. The extension ambiguity is $\langle h\rangle$. Counting dimensions gives the isomorphism
\[
 \rho:H^1(B,\mathbf F_2)\simeq H^2(U_0,\mathbf F_2)/\langle H\rangle
      \xrightarrow{p^*} h^\perp_{\mathbf F_2}/\langle h\rangle .             \tag{4}
\]
Here $h^\perp_{\mathbf F_2}$ is the image of $T_0$ modulo two, by primitivity and unimodularity. The Kummer sequence and $\operatorname{Pic}(U_0)=\mathbf Z/6$ now give $a,e$ as above, $\rho(e)=[\bar y]$; the Brauer class on $S$ injects on restriction to the open. This also identifies the exact branch character without choosing a conic-bundle presentation. Compare [van Geemen §§6, 9.5, 9.8](https://arxiv.org/html/math/0408006v2#S9.SS8).

The action of any integral Hodge correspondence on $h$ is by an integer $m$, with parity determined by its action on $T_0^*/T_0$ by unimodular gluing. For $26b$ and $338(b+2)$, $m$ is even: their squares are twice integral endomorphisms of $(T_0)_2$ by the order $\mathbf Z_2+2\mathcal O_{E,2}$, so their squares act by zero on the discriminant of order two. The same holds for $2D$. In particular we may remove the point components of $\Gamma$ and then $(m/2)h_1h_2$, so $\pi_*\Gamma=0$ **integrally**, with (1) unchanged. Use this normalization below. For an arbitrary normalized Hodge correspondence with zero point components and $m=0$, its middle tensor lies in $T_0\otimes T_0$ by primitivity. Its image in $(h^\perp_{\mathbf F_2}/\langle h\rangle)^{\otimes 2}$ is determined by the pairing on $T_0$ modulo two. In particular (1) gives $[\bar y]\otimes[\bar y]$.

## 2. A lift with zero transfer, though not necessarily zero residues

There is a field lift $P_4\in H^3(K,\mathbf Z/4)$ of $z$ with **zero corestriction to $M$**. First $\operatorname{cor} z=0$, since transfer takes unramified classes to unramified classes and $H^3_{\rm nr}(Y,\mathbf F_2)=0$ by stable birational invariance and $\operatorname{cd}_2\mathbf C(S)=2$. By the quadratic restriction sequence $z=\operatorname{res}\Phi$ for $\Phi\in H^3(M,\mathbf F_2)$. This uses exactness of restriction followed by corestriction, and of corestriction followed by cup with $(d)$, from the induced-module sequence.

In fact $(d)\cup\Phi=0$. At a divisor away from $R$ take $d$ unit modulo squares. At an inert divisor the residue of $\Phi$ is killed by the residue extension and hence divisible by $(\bar d)$, so that of $(d)\Phi$ vanishes by $(-1)=0$; the split case is immediate. At $R$, the linked symbol is **zero over the upstairs henselian field**, not just unramified there: $A_1$ specializes to zero by Tsen over $\mathbf C(B)$ and $z$ is a cup with $A_1$. Thus locally $\Phi$ is divisible by $(d)$, with the same conclusion. Finally $H^4_{\rm nr}(Y,\mathbf F_2)=0$. Choose $\Theta\in H^3(K,\mathbf F_2)$ with $\operatorname{cor}\Theta=\Phi$. For any field lift $\Phi_4$ set
\[
                  P_4=\operatorname{res}\Phi_4-2\Theta .
\]
This has the required properties. The field coefficient facts used here and below (surjective reduction, injective inclusion by 2, also in residue degrees) follow from norm residue, or [Colliot-Thélène–Voisin, §§2–3, especially Theorem 3.1](https://arxiv.org/html/1005.2778v2#S3.Thmtheo1), abbreviated CTV.

## 3. Vanishing on the quotient, not just on the covering field

Here are details of the support step, since transfer zero in ordinary cohomology does not by itself suffice. For a smooth variety $W$ let
\[
 G^j(W,L)=\varinjlim_{D\subsetneq W} H^j_D(W,L),
\]
with Zariski closed supports. It maps onto $N^1H^j(W,L)$; its kernel is the image of $H^{j-1}(\mathbf C(W),L)$ by localization. We use Betti generic groups for integral coefficients, equivalently finite étale groups at finite coefficients. There is an exact sequence
\[
 0\to C^2(W,L)\to G^4(W,L)\xrightarrow{\mathrm{gen}}
 \bigoplus_{D\in W^{(1)}} H^2(\mathbf C(D),L(-1))
 \xrightarrow{\partial}\bigoplus_{Z\in W^{(2)}}L(-2).
                                                              \tag{5}
\]
Here $C^2(W,\mathbf F_2)=\mathrm{CH}^2(W)/2$; $C^2(W,\mathbf Z(2))=\mathrm{CH}^2(W)/\mathrm{alg}$ for projective $W$. Indeed filter the supports by codimension. Cohomology with support in codimension at least three vanishes through degree five, and in degree four codimension-two supports give just the cycle generators. The preceding generic codimension-one terms are $H^1$ of the divisor fields, giving the stated quotient by Kummer at two and [CTV, Theorem 2.3 and Corollary 2.4](https://arxiv.org/html/1005.2778v2#S2.Thmtheo3) integrally. This proves (5) including the injection, without requiring any cycle map to ordinary cohomology to be injective.

At each prime divisor of $X$ write $\partial P_4=2r_D$. Then $r$ is a closed mod-two Gersten cochain, and $\operatorname{cor}r=0$ **as a cochain** by §2. There exists $c\in G^4(X,\mathbf F_2)$ mapping to the normalized $\bar\Gamma$ and with $\mathrm{gen}(c)=r$. Indeed (5) first provides a supported class with these generic terms. Its ordinary image modulo cycle classes is the edge image of the finite Bockstein of $z$: lifting the generic class to mod four and dividing residues by two computes exactly that connecting map. By reduction of the integral sequence $0\to\mathbf Z\xrightarrow{2}\mathbf Z\to\mathbf F_2\to0$ to $0\to\mathbf F_2\xrightarrow{2}\mathbf Z/4\to\mathbf F_2\to0$, this is the reduction of the IX.80d integral connecting class. Concretely one can take an integral Betti generic lift of $z$; its half-residues give the integral cochain in IX.80d. Modulo two these differ from $r$ only by the residues of a generic degree-three mod-two class, whose localization in $G^4$ has zero ordinary image. We can therefore correct by an ordinary cycle in (5), including the normalization of §1.

Transfer $c|_V$ to $G^4(U,\mathbf F_2)$. The result has zero generic terms and zero ordinary image. **It vanishes with supports after enlargement**, because $\mathrm{CH}^2(U)/2\to H^4(U,\mathbf F_2)$ is injective. To check this last assertion, $\mathrm{CH}_0(S)/2=\mathbf F_2$ by divisibility in degree zero (pass to curves), so the projective bundle formula on $Y$ and localization leave only $Hh$ and the second point class: a plane point can be taken on $B$. The two remaining classes are independent by Künneth and the injection on $H$ of §1.

Now use the short exact trace sequence on the free locus with supports, and take the filtered limit. Supports pulled back from $U$ are cofinal upstairs by finiteness. It gives $c|_V=\pi^*c_0$ for some $c_0\in G^4(U,\mathbf F_2)$. Let $b_0$ be the ordinary image of $c_0$. It has zero generic restriction. Since $U_0$ is an affine smooth surface and $S$ has no odd cohomology, $H^4(U,\mathbf F_2)$ consists only of $H^2(U_0)\otimes H^2(S)$ and the second point term. By (1), (4) and $\pi^* b_0=\bar\Gamma|_V$, the mixed component modulo $H$ on the first side and $h$ on the second is precisely $a\otimes A$ in the Kummer quotients. All discarded terms vanish over $M$. Thus $a_1\cup A_2=0$ over $M$. Taking the residue along $R$ proves (2). The reduced-norm statement follows from the quaternion norm theorem, for instance [Kahn–Levine, Corollary 2](https://arxiv.org/html/0710.1614v2#ThmIntroCor2).

This does not make the quaternions linked over $M$. In fact the class $a_1+A_2$ has index four there: already over the completion at $R$ it has ramified part $(d,e)$, and unramified part $A_2$, still nonsplit after adjoining $\sqrt e$ to the residue field. For the latter, base change on the first curve does not kill the second class, by evaluating at a complex point of the covering curve and injectivity on the smooth product. For the local lower bound, a splitting extension killing the tame residue either has even ramification index or contains $\sqrt e$ in the residue extension. With odd ramification the unramified part must then split over that residue extension, giving residue degree divisible by four. With even ramification and odd residue degree, after further adjoining $\sqrt e$ the unramified part would split over an odd extension of the residue field with $\sqrt e$, again impossible. Here the unramified contribution from the plane at $B$ is zero by Tsen. The upper bound four uses period equals index on complex surfaces for $a$ and $A$.

## 4. The new branch cycle

For $R=B\times S$ there is a canonical injection
\[
 N^1 H^3(R,\mathbf F_2)/\operatorname{red}_2 N^1H^3(R,\mathbf Z(2))
     \hookrightarrow (\mathrm{CH}^2(R)/\mathrm{alg})[2].                   \tag{6}
\]
Indeed lift a supported ordinary class to $G^3(R,\mathbf F_2)$ and take its integral Bockstein in $G^4(R,\mathbf Z(2))$. It is independent of choice by surjectivity of integral reduction in degree two over the generic point and localization. It lands in the cycle subgroup of (5) since the integral degree-two generic targets are torsion-free. The coefficient exact sequence with supports proves the asserted kernel. Since $H^4(R,\mathbf Z)$ is torsion-free the result lies in the Griffiths group.

In this example
\[
               N^1 H^3(R,\mathbf Z)=H^1(B,\mathbf Z)\otimes\mathbf Z h .  \tag{7}
\]
Here is why no Kuga–Satake or algebraicity assumption is required. Rational coniveau one in degree three has Hodge level at most one (purity and resolution, or the Hodge coniveau inclusion). By [Zarhin's Hodge group theorem](https://doi.org/10.1515/crll.1983.341.193), the derived Hodge Lie algebra on $T_{0,\mathbf Q}$ is the restricted $\mathfrak{so}_7$ over the cubic field. In the joint reductive Hodge Lie algebra with $H^1(B)$ the rational simple ideal mapping isomorphically to this Lie algebra acts trivially on $H^1(B)$. Otherwise all three Galois-conjugate complex simple ideals act nontrivially. A representation supporting all three has dimension at least $3\cdot7=21$ (the least nontrivial dimension for $B_3$ is seven, and nontrivial supports on a single irreducible tensor factor cost their product), whereas $2g(B)=20$. Consequently a nonzero rational Hodge substructure in $T_{0,\mathbf Q}\otimes H^1(B,\mathbf Q)$ has, over the active real place, the full standard seven-space tensored with a nonzero multiplicity space in $H^1(B,\mathbf R)$. The active summand must occur by Galois conjugacy. The multiplicity space is Hodge-circle stable since the Hodge circle preserves the active seven-space and acts by the tensor product, and is real. It has a nonzero $(1,0)$ part, giving type $(3,0)$ in the tensor. This rules out level one. The algebraic $h$ summand is supported and primitive, proving (7) integrally.

Now (2) puts $e\otimes\bar y$ in the numerator of (6), and (7) shows it is nonzero modulo the denominator. Define $\kappa$ to be its image. This construction is unaffected by adding $h$ to the lift. It also gives a constraint on any geometric corestriction proof of (2): the equality $eA_2=0$ makes $A_2$ a mod-two Brauer corestriction from $\mathbf C(B'\times S)$, where $B'\to B$ is the étale cover of character $e$. No such preimage is unramified there. Indeed $\operatorname{Br}(B'\times S)[2]=\operatorname{Br}(S)[2]$ by Künneth and Kummer, and transfer kills this subgroup.

## 5. Why restriction of ordinary cycles detects exactly the missing parity

We give the trace argument, including the integral ramification factor. Take $Z\in\mathrm{CH}^2(X)$ with $\pi_*Z=0$ in $\mathrm{CH}^2(Y)$ and move it to meet the ramification properly. Then $i^*Z$ modulo algebraic equivalence is the class in (6) whose input, modulo $H^1(B)\otimes\langle h\rangle$, is
\[
 (\rho^{-1}\otimes 1)\big( [\bar Z]_{\rm mid}\bmod h\text{ on both sides}\big). \tag{8}
\]
In fact the trace-zero condition kills the point components and $m$, so the middle tensor has the required domain. Here $[\bar Z]$ denotes the reduced ordinary cycle class.

Work on $Y$ with the two-term complex $\mathcal T=[\pi_*\mathbf Z\xrightarrow{\rm tr}\mathbf Z]$ in degrees $0,1$. On $U$ it is quasi-isomorphic to the sign local system in degree zero; on $R$ its restriction is $[\mathbf Z\xrightarrow{2}\mathbf Z]\simeq\mathbf F_2[-1]$. The trace on a ramification stalk is multiplication by two, as seen by continuation from the two sheets. Finite pushforward has no higher direct images here, also with the indicated support comparison (proper base change).

There is a proper closed support $D\subset Y$, **not containing $R$**, such that the cycle class with supports of $Z$ over $D$ lifts to $H^4_D(Y,\mathcal T)$. Indeed write $\pi_*Z$ as a sum of principal divisors on prime divisors in $Y$. If the divisor $R$ occurs with function $f$, subtract the tame symbols of a Milnor $K_2$ symbol of a uniformizer and a lift of $f$ at $R$, choosing the sign to remove that term. The codimension-two boundary is unchanged by $\partial^2=0$. Use the remaining divisors and $\pi(|Z|)$ for $D$. The trace of the cycle class is zero with those supports by the localization sequence (a divisor of a function gives a boundary on that divisor). Hence the lift exists by the cone sequence. Denote it by $l$.

Over $U$ the reduction of $l$ on the sign local system gives a class $b_l\in H^4(U,\mathbf F_2)$ pulling back to $[\bar Z]|_V$, since the reduced antidiagonal is the diagonal. Its residue on $R$ equals $l|_R\in H^3(R,\mathbf F_2)$, forgetting supports. Indeed for $j:U\to Y$ the composition $\mathcal T\to Rj_*\mathbf F_2\to\mathbf F_{2,R}[-1]$ (sign reduction then purity residue) induces the identity on the branch restriction. Check on a transverse punctured disk: the constant $1$ in the trace target maps to the generator of $H^1$ of the sign system, since the trace on invariant sections is multiplication by two. This $\mathbf Z/2$ maps isomorphically to $H^1$ with mod-two coefficients, and the disk residue is the isomorphism to $\mathbf F_2$. This computes the morphism on the restriction, which has just the one cohomology sheaf. Formula (4) and Künneth thus give (8) for the residue.

Finally $l|_R$ has support in $D\cap R$, and the projection $\mathcal T|_R\to\mathbf Z$ onto the first term gives exactly the integral Bockstein of this supported class by the displayed two-term complex. By functoriality of restriction with supports its image is the supported cycle class of $i^*Z$ (ordinary proper intersection with a smooth divisor, or the Gysin formula). Passing to (5) gives that cycle modulo algebraic equivalence. This proves (8), not just an identity of ordinary cohomology, where this torsion cycle would be invisible.

To apply this, if an ordinary cycle acts by $26b$, remove point terms and the integral $(m/2)h_1h_2$ as in §1. Its push to $Y$ is now homologically trivial, so by the projective bundle formula it is a pullback from a degree-zero zero-cycle on the second $S$. Subtract its half pulled back to $X$, possible by divisibility; this does not change restriction modulo algebraic equivalence. Formula (8) gives $\kappa$. In the other direction, any $Z$ whose restriction is homologically trivial has second point coefficient zero and $m=0$: restrict to $B\times S$ and use $\deg h|_B=6$. The first point coefficient can be subtracted without affecting restriction, and the same degree-zero correction arranges Chow trace zero. In the exact order $\mathbf Z+\mathbf Z(2D)+\mathbf Z(26b)$ the scalar coefficient must then be even by the discriminant computation in §1. The pairing of $2D$ on $T_0$ is zero modulo two by IX.80b §3, that of $26b$ is (1). Hence (8) gives either zero or $\kappa$, the latter exactly for odd $26b$ coefficient. In that case multiply by 13 to remove the possible 13-part, then use the known $26D,52b$ cycles and scalars to get $26b$. This proves (3) and the claimed size of the restriction image.

## 6. A second reduction: a slot from the base of the genus-two net

Let $k=\mathbf C(|h|)$ and $C/k$ the generic genus-two member. Then $K=k(C\times C)$: two points with distinct plane images determine their line. There is a finite odd-degree $k_0/k$ and a quadratic $L=k_0(\sqrt u)$ over it with all of the following properties:

* On $C_L$, $A$ becomes a constant $\lambda\in\operatorname{Br}(L)[2]$, unramified on a smooth projective model of $L$ over $\mathbf C$. It is **not** asserted to be zero. Consequently on $K_0=k_0(C\times C)$ the difference $\eta_2=A_1+A_2$ has a slot $u$ from the base. The linked class becomes $(u,w,f)$ for some $w,f\in K_0^\times$, by $\eta_2=(u,w)$ and the IX.80d expression $z=\eta_2\cup f$. This is not a claim of an individual common base slot for $A_1,A_2$.
* At every divisorial valuation of $k_0$ ramified in $L$, the specialization of $A$ vanishes on the function field of the corresponding member over the residue field. Thus the ramification of this slot is confined to splitting fibres.
* A necessary condition for an unramified mod-four lift is that $z|_{K_0}$ be the **corestriction of an unramified mod-two class** on $L(C\times C)$. Indeed the lifted class restricts there to twice a mod-two class since $z$ dies there. Injectivity of multiplication into mod four on the residue fields makes this class unramified, and corestriction gives the assertion. The unramified lift problem itself is unchanged by $K_0/K$ by odd transfer.

For existence use the actual codimension-two class $J$ on the support moduli space $\mathcal M$ with $\int J\pi_{\mathcal M}^*H^2=26$ (IX.79a §5 and IX.80a §§1–2). Its restriction to the generic fibre is a zero-cycle of degree 26. For every closed point of that fibre the universal twisted line on the smooth support identifies the surface twist with the inverse of the scalar gerbe class pulled back from the point. Apply the thirteenth power; the scalar obstruction has order dividing two by the determinant line of weight $-2$ of IX.80d. This splits $\eta_2$ after the corresponding constant extension, so no point has odd degree. Some point must have degree $2$ times an odd number. In the normal closure of its residue field take the fixed field $k_0$ of a Sylow 2-subgroup. The orbits on the embeddings have powers of two as sizes, no singleton by the odd-degree exclusion, and at least one size two by the degree. This supplies $L$ and the indicated point over $L$. The scalar class is unramified by properness of $\mathcal M$ and existence of the scalar gerbe on it. At a ramified divisor the residue extension is trivial and the residue field has transcendence degree one, hence zero Brauer group. Specialize the equality on $C_L$ at the generic point of the special fibre; the family is flat and the fibres geometrically integral by the Picard-one hypothesis, so this is a discrete valuation at a smooth generic point. This proves the splitting-fibre assertion.

There is a quantitative caution about trying to lift on this cover. For an order-four lift $\widehat A$ of $A$ on $S$, and **any** half $\widehat\lambda$ of $\lambda$ on $L$, put $\nu=\widehat A|_{C_L}-\widehat\lambda$. Such a half can be chosen unramified since the scalar class comes from $\mathcal M$ with $H^3(\mathcal M,\mathbf Z)=0$ (IX.80a §3). The class $\nu$ has period two and index **at least four**: the difference of its two copies has index divisible by eight since $\widehat A_1-\widehat A_2$ has index sixteen by IX.80d and the extension has 2-part two. Two index-at-most-two classes could not give this difference. This excludes a straightforward quaternion correction on the incidence threefold, without excluding a degree-three mod-four lift.

The unresolved point is the extension in (3), or equivalently the original unramified lift. The quotient vanishing (2), the nonzero cycle in (6), and the vertical quadratic slot are independent of that decision.
