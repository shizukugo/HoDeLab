# IX.80 · A dominant rational return to a degree-two Hilbert square

**Dependencies.** Classical K3 periods, twisted moduli and integral parallel transport as detailed below and in [IX.80a](../reviews/ix-isotropic-return-audit.md). The integral application uses [IX.79](ix-section-placement.md); the [sharp generator](ix-integral-return.md) uses twisted convolution instead of squaring the map multiplier.
## 1. Isotropic-return theorem

Let $Y$ be a complex projective irreducible symplectic manifold of $\mathrm{K3}^{[2]}$ type, with $\rho(Y)=2$. Use the Beauville form. Suppose there is a nonzero isotropic divisor $e$ and an integral divisor $l$ with $(e,l)=a$ a **positive even integer**. Then there exists a complex projective K3 $S$ with $\mathrm{NS}(S)=\mathbf Zh$, $h$ ample of square two, and a dominant rational map
\[
                 f:Y\dashrightarrow S^{[2]},\qquad \deg f=a^4 .              \tag{1}
\]
On rational transcendental cohomology $f^*/a$ is a Hodge isometry. Here the input integer need not be the smallest available. The construction uses the twisted K3 moduli and birational Torelli theorems, not algebraicity of a postulated Hodge similarity.

### Marking the twisted partner

Make $e$ primitive, multiplying $l$ by the same factor so $(e,l)=a$ still holds. It has divisibility one in $L=H^2(Y,\mathbf Z)$: the cyclic discriminant of order two has no nonzero isotropic element. Thus one can choose $u\in L$ with $(e,u)=1$ and $u^2=0$ (subtract half its square times $e$). No algebraicity of $u$ is needed. Form an even unimodular overlattice $\widetilde L$ of $L\perp\mathbf Z v$, $v^2=2$, by gluing the opposite discriminant forms of order two, and declare $v$ of type $(1,1)$. Thus $L=v^\perp$ integrally. Split off the unimodular plane $\mathbf Ze+\mathbf Zu$, writing $e=\beta$, $u=-\alpha$, $(\alpha,\beta)=-1$. Its orthogonal in $\widetilde L$ is the K3 lattice $\Gamma$ by the even unimodular classification. In this decomposition $v$ is a primitive vector $h$ in $\Gamma$. Write
\[
       l=a u+y+k e,\quad y\in h^\perp\cap\Gamma,\quad
       z=z_0+s e
\]
for a period vector $z$ of $Y$. Since $l$ is Hodge, $s=-(z_0,y)/a$. The projected period $z_0$ has the same positivity and isotropy. Its rational $(1,1)$ space in $\Gamma$ is precisely $\mathbf Qh$: a further class in $h^\perp$ would lift to a divisor perpendicular to $e$ independent of $e$, contradicting rank two and the displayed nonzero pairing. By the K3 period theorem this gives $S$, with one sign of $h$ ample; choose the sign of $v$ accordingly. Cf. [Huybrechts, Chapters 6–8](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

In the integral Mukai notation of $S$ with twisted period $\exp(B)z_0$, take $B=-y/a$. The period is now exactly $z$. The corresponding Brauer class has a $\mu_a$-gerbe lift with class $-y\bmod a$ via the Kummer sequence and comparison over $\mathbf C$ (use the dual gerbe if taking the opposite twist convention). In particular this lift restricts to the trivial class on each smooth curve $C\in|h|$ because $yh=0$; $H^2(C,\mu_a)$ is detected by degree modulo $a$. This last assertion about the lift, stronger than vanishing of the Brauer class on a curve, is useful for the parity of the map.

Use the projective moduli space $M$ of stable twisted sheaves of vector $v=(0,h,0)$ in this integral-lattice convention. This is primitive positive square two. Every divisor of $|h|$ is integral, since $h$ generates the Néron–Severi group and is ample. Such pure sheaves have rank one generically on the support, so a nontrivial subsheaf of dimension one has a zero-dimensional proper quotient, hence a strictly smaller reduced Hilbert polynomial; $h$ is generic. Use [Bayer–Macrì, §2, Remark 2.14 and Theorem 3.6 with its following paragraph](https://arxiv.org/pdf/1301.6968#page=16), including the **twisted** Mukai isometry in positive square. For the rank-zero chamber use the [direct tilted-heart proof in IX.80a §1](../reviews/ix-isotropic-return-audit.md), not the positive-rank result cited in Remark 2.14; §3 there also checks the full transcendental normalization by ordinary GRR. The equivalent convention with untwisted period and shifted lattice is obtained by $\exp(-B)$; the vector $(0,h,0)$ is unchanged since $(B,h)=0$. We get a projective fourfold of $\mathrm{K3}^{[2]}$ type with integral Hodge isometry $H^2(M,\mathbf Z)\simeq v^\perp=L$. This use of the rank-zero chamber should not be justified by citing only a positive-**rank** theorem.

An integral Hodge isometry between these two fourfolds is a parallel transport operator after an overall sign if necessary: compare it with one parallel transport and use that $\operatorname{Mon}^2=O^+$ in this deformation type. Thus $Y$ and $M$ are birational by [Markman, Theorem 1.3(1) and Lemma 9.2](https://arxiv.org/pdf/1101.4606). It is enough that **some** birational map exists, not that it realizes a predetermined action on divisors.

### The actual map

The complete system $|h|$ is a basepoint-free net. Indeed Riemann–Roch and Kodaira vanishing give three sections; no fixed divisors are possible. Resolve the net. Its image has dimension two since a nondegenerate curve in the plane would make a general member reducible. A base point would force the generically finite degree down to at most one, making the K3 rational, impossible. Hence we obtain a double cover onto $\mathbf P^2$ and a nonempty open of smooth members $C$, of genus two by adjunction.

Above this open the moduli space parametrizes twisted line bundles on $C$ of fixed twisted degree. To spell out dominance of the support and the assertion on fibres, a neutralization of the restricted $\mu_a$-gerbe gives a weight-one line of trivial $a$-th power on $C$. Its pushforward has first class $h$ and integral last Mukai coordinate, and tensoring by an ordinary line bundle of degree $d$ changes just that last coordinate by $d$ (or use the exact sequence for adding a smooth point and the twisted skyscraper vector). Thus every smooth $C$ occurs. Purity and multiplicity one force the sheaf to be annihilated by the ideal of the smooth support: the image of that ideal is generically zero and thus zero-dimensional. A torsion-free rank-one sheaf on the smooth support is a line bundle. Consequently each geometric fibre is a torsor for $\operatorname{Pic}^0(C)$ with the usual tensor action.

On the twisted Picard torsor send a weight-one line $T$ to $T^{\otimes a}$, which descends to an honest line bundle on the support. Its degree is divisible by $a$ by the chosen gerbe lift. It is constant on the smooth open after shrinking, since this operation works on families and degree is locally constant. Tensor with a fixed integral power of $\omega_C=\mathcal O_C(h)$ to make the degree two, possible since $a$ is even. This gives a map to the ordinary relative $\operatorname{Pic}^2$. The operation descends: perform it on the moduli stack with its universal twisted sheaf on the smooth supports, or on local presentations. Changes by a line pulled back from the parameter space disappear in the relative Picard functor, and inertia acts trivially on isomorphism classes. There is no assumed universal line bundle on the coarse product and no chosen relative point of the original torsor. Fibrewise the map, after choices of origins, is a translate of multiplication by $a$ on a two-dimensional abelian variety, hence generically finite of degree $a^4$.

The relative $\operatorname{Pic}^2$ is birational to $S^{[2]}$. The relative second symmetric power maps birationally to it since a general degree-two line on a genus-two curve has a unique section up to scale by Riemann–Roch. A general pair of distinct points on $S$ lies on a unique member of $|h|$ (take the line joining their distinct images in the plane), smooth for a general pair. This gives the second birational map. Composition proves (1).

### Why the normalization is exactly division by $a$

Resolve the map by a smooth $W$ with birational morphism $p:W\to Y$ and generically finite morphism $q:W\to S^{[2]}$. On degree two use $f^*=p_*q^*$, the action of the transposed graph. On $T(S^{[2]})$ we have $q^*=p^* f^*$, since the additional degree-two summands on a resolution by smooth blowups are algebraic and admit no nonzero Hodge map from $T$. The image is transcendental for the same reason using the orthogonal projection to divisors. Thus for $x$ in the transcendental part, by integration and polarized Fujiki,
\[
          3q_Y(f^*x)^2=a^4\,3q_{S^{[2]}}(x)^2 .
\]
Here $q(x)$ denotes the square of $x$. Polynomial identity and positivity on the real period plane determine $q_Y(f^*x)=a^2 q_{S^{[2]}}(x)$. The source and target both have transcendental rank 21, so this proves the isometry. No multiplicativity of a rational pullback on the full cohomology of a fourfold has been used.

## 2. An integral correspondence with explicit multiplier

Apply this to a very general $Y$ in [the single-section construction](ix-section-placement.md), with $e=H_1,l=H_3,a=26$. Write $I_{\rm inc}\in\mathrm{CH}^2(S\times S^{[2]})$ for the universal incidence, $L={}^t\Gamma_f\circ I_{\rm inc}\in\mathrm{CH}^2(S\times Y)$ and $J_Y=c_2(G_Y)$ for the actual integral class there. Then
\[
       \boxed{Z={}^tL\circ(\Delta_Y)_*J_Y\circ L-2\cdot26^2\Delta_S
                          \in\mathrm{CH}^2(S\times S).}                \tag{2}
\]
On the full $T(S)$ its action is $26^2$ times an element with minimal polynomial $p(X)=X^3-5X^2+6X-1$. Indeed $L_*/26$ on $T$ is an isometry by §1 and the ordinary incidence description of IX.75 §7. Pulling back $B_{J_Y}|_{T(Y)}=b+2$ therefore costs exactly $26^2$ in the quadratic pairing. There is no leakage to divisors by Hodge orthogonality. The field of $T(S)$ is exactly the real cubic as in IX.75. This is an **integral cycle for a specified multiple**, not a claim that the whole ring of integral Hodge endomorphisms is covered. The rational cycle $Z/26^2$ gives the required generator. In particular this version uses no Markman theorem about *rational* Hodge isometries, no division of integral Chow classes, and no action on the entire ring by a rational graph. It does use the integral monodromy and birational Torelli theorem specified in §1.
