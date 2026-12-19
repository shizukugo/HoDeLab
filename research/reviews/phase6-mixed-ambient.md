# M111 · Relative support, effective choices, and the ambient obstruction

CrossProof on [the general-ambient multiplier](../proofs/vi-mixed-ambient.md). Part 1 is the independent review of rational even-dimensional forward support. Parts 2–4 are proposed stronger results and a counterexample; the general multiplier theorem uses neither the example nor the converse.

**Verdict: the general-ambient extension works.** It gives the proposed fourfold theorem, admits effective positivity bounds and mixed line bundles, and does not require projective normality. There are two important refinements:

* Even **individual** support must generally be stated modulo ambient cohomology. I give an example at the general point of an actual marked branch below.
* The ambient hypothesis can be weakened from algebraicity of all ambient Hodge classes to the relevant Lefschetz standard conjecture on algebraic classes. Conversely, the universal asymptotic low-codimension assertion would imply precisely that standard conjecture for the fixed ambient variety.

## 1. General-ambient theorem

Use additive line-bundle notation. Let $Y$ be smooth projective of dimension $m=2n+1$, $n\ge2$, and write
$$
V_A=H^0(Y,A),\qquad M_A=H^0(Y,K_Y+A).
$$
Let $D$ be ample, $X_F\in|D|$ smooth, and $\alpha$ a nonzero rational Hodge marking in
$$
H^{2n}_{\rm ev}(X_F)=\ker(i_*:H^{2n}(X_F)\to H^{2n+2}(Y)).
$$
Use the actual reduced branch tangent $W\subset V_D$, with codimension $c$, at a smooth general point as in M105.

Fix $A$, put $B=D-A,\ C=D-2A$, and assume:

1. $C$ is very ample and $H^0(Y,-B)=0$.
2. $M_{nD}$ is globally generated.
3. The single multiplication map
   $$
V_B\otimes M_{nD-A}\longrightarrow M_{nD+C}
   \tag{1}
$$
   is surjective.
4. For $p=n+2,\ldots,m-1$,
   $$
H^{m-p}\bigl(Y,\Omega_Y^p((p-n-1)D)\bigr)=0.
   \tag{2}
$$

Then for general $u\in V_B$,
$$
\{g\in V_A:gu\in W\}
 =
 H_A:=\{g\in V_A:gV_B\subset W\}.
$$
In particular $\operatorname{codim}H_A\le c$.

For $Z=X_F\cap V(H_A)$, taken reduced,
$$
\alpha\in i^*H^{2n}(Y,\mathbf Q)+
 \ker\bigl(H^{2n}(X_F,\mathbf Q)\to
                 H^{2n}(X_F\setminus Z,\mathbf Q)\bigr),
 \qquad H_A=H^0(Y,\mathcal I_Z\otimes A).
 \tag{3}
$$
The corresponding individual equation criterion is also **modulo ambient**. If $H_A=0$, take $Z=X_F$.

For $D=dL,\ A=aL$, these assertions hold simultaneously in the strict positive range after a finite intersection of general opens. Taking $a_*=\lfloor(d-1)/2\rfloor$ gives the joint base $Z$ and
$$
H_a=H^0(Y,\mathcal I_Z(aL)),\qquad
 \dim\operatorname{im}\bigl(V_{aL}\to H^0(Z,aL)\bigr)\le c
 \quad(1\le a\le a_*).
$$

### Residue and incidence audit

The residue step is explicitly available in [Deligne, Hodge III §9.2](https://translations.thosgood.net/hodge-theory/hodge-theory-iii/9.2-hodge-theory-of-smooth-hypersurfaces-following-Griffiths.html). For a smooth divisor the logarithmic and pole filtrations agree on cohomology. Strict residue gives
$$
F^{n+2}H^m(Y\setminus X_F)\twoheadrightarrow
 F^{n+1}H^{2n}_{\rm ev}(X_F)(-1)
$$
with the indicated filtration shift. The relevant pole complex runs from $\Omega_Y^{n+2}(D)$ through $K_Y+nD$. Condition (2) kills every off-final term on the total-degree-$m$ diagonal of its hypercohomology spectral sequence. Hence global pole-$n$ forms span the required tests. Full acyclicity of all positive twists is unnecessary.

Tube periods differentiate exactly as in projective space: the numerator is a canonical-bundle section with the appropriate twist and the tube can be kept fixed locally. No Jacobian-ring assertion is required.

M105's induction now uses
$$
R\in M_{nD+C},\quad R'\in M_{nD-A},\quad
 P\in M_{(n+1)D-A}.
$$
All error terms have the asserted bundles: in particular $ghR'$, $\eta hR'$, and $\dot g hR'$ belong to $M_{nD+C}$. The vertical starter and the last vertical cancellation use exactly (1). Freezing $\eta$ is legitimate for the same reason as in M105.

The resulting identities integrate $F+g^2V_C$ for each general-multiplier kernel vector, without requiring any initial apolar hypothesis.

### A shorter common-support proof

There is no need to pass through all higher product-surjectivity statements or the translated general system of M101.

At fixed general $F,u$, let $P$ be the entire general-multiplier kernel. The Taylor identities give
$$
\mathcal L_{n+k}(g^{2k}h^kR)=0
 \quad(g\in P,\ h\in V_C,\ R\in M_{nD}).
$$
Polarize independently in $g$ and $h$. This integrates the full square system
$$
F+\operatorname{im}(\operatorname{Sym}^2P\otimes V_C\to V_D).
 \tag{4}
$$
This works because the periods depend on the commutative product, not on an arbitrary symmetric tensor of decomposable directions.

Write $M=V(P)$. First derivatives along $M$ remain those of $F$. Off $M$, the directions in (4) separate first jets, and evaluations at distinct points are nonproportional: choose a single $g\in P$ nonzero at both points and use very ampleness of $C$.

The singular-point incidence is therefore a smooth affine bundle of dimension one less than the parameter space, proper over that space. **It need not be quasi-finite** for a common base or a nonample $A$. This is harmless:

* If the discriminant image has codimension at least two, there are no divisorial meridians.
* Otherwise its projection is generically finite and separable. Generic unramifiedness excludes a Hessian kernel, and the evaluation normals exclude two different singular points over a smooth general discriminant point.

Thus every divisorial meridian has the usual single-node reflection. A pole-$n$ numerator nonzero at the node has vanishing period with nonzero coefficient of $t^{1/2}$, by the local Morse calculation. Such a class lies in $F^{n+1}$, so the reflection cannot change a transported Hodge marking. The meridians normally generate, hence the marking is invariant.

Compactify the **whole smooth incidence**. The [global invariant-cycle theorem](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html#ii-4.1.1), the affine bundle over $Y\setminus M$, and [lowest weights](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/3.2-mixed-hodge-theory.html#ii-3.2.17) give (3) with $P$ in place of $H_A$.

The image of ambient cohomology plus the resolution Gysin images from the fixed support is an image of polarizable pure rational Hodge structures after the appropriate twists. Consequently $\alpha$ has a **simultaneous rational Hodge lift** in that sum. Any $g$ vanishing on the fixed support therefore preserves Hodge type on $F+gV_B$: the ambient classes remain constant and the maps from the fixed resolutions give flat images. This proves $P\subset H_A$, the reverse inclusion being tautological, and proves the saturated ideal assertion. No algebraicity of the preimage was used.

## 2. Effective positivity

### Powers of a fixed very ample $L$

For $d\ge4$, (1) and global generation of $M_{nD}$ are automatic throughout $1\le a<d/2$. Kodaira vanishing makes $K_Y+kL$ $0$-regular for $k\ge m+1$, and $nd-a\ge m+1$. Multiply repeatedly by $H^0(L)$; the resulting surjection factors through $H^0(bL)$. This **does not** assume that the section ring of $L$ is generated in degree one.

Condition (2) follows by Serre vanishing, or by either explicit bound below.

### Mixed line bundles

Set
$$
H=K_Y+(m+1)L.
$$
A sufficient uniform package is
$$
\boxed{
 D-4L\ \text{nef},\qquad D-(n+3)H\ \text{ample},
 \qquad D-2A\ \text{very ample}.
 }
\tag{5}
$$
Here $H$ is globally generated by Kodaira and regularity.

For (2), take the Grassmann bundle $\pi:G=\operatorname{Gr}_p(\Omega_Y^1)\to Y$ of rank-$p$ quotients, with Plücker bundle $\xi$. Then
$$
\pi_*\xi=\Omega_Y^p,\quad R^{>0}\pi_*\xi=0,\quad
 K_G=(p+1)\pi^*K_Y-m\xi.
$$
The bundle $\xi+(p+1)\pi^*L$ is globally generated and relatively ample since $\Omega_Y^p((p+1)L)$ is globally generated. For $k=p-n-1$,
$$
\xi+k\pi^*D-K_G
 =(m+1)(\xi+(p+1)\pi^*L)+\pi^*(kD-(p+1)H).
$$
The last base bundle is ample by (5), since $k(n+3)-(p+1)=(k-1)(n+2)$. Kodaira proves the required vanishing.

For (1), blow up the diagonal of $Y\times Y$, with exceptional $E$. The line bundle
$$
\pi^*(L\boxtimes L)-E
$$
is globally generated and relatively ample, by the diagonal minors of the embedding by $L$. After subtracting the canonical divisor, the line bundle $\pi^*((K_Y+nD-A)\boxtimes B)-E$ becomes
$$
m(\pi^*(L\boxtimes L)-E)
 +\pi^*\bigl(((n-1)D+B-mL)\boxtimes(B-K_Y-mL)\bigr).
$$
Both base factors are ample by (5), using $2B=D+C$. Thus Kodaira on the blowup and $\pi_*\mathcal O(-E)=\mathcal I_\Delta$ give the multiplication surjection. No projective-normality condition or global generation of $A$ enters this proof.

### Sharper complete-intersection bound

For smooth $Y\subset\mathbf P^{m+r}$ of multidegrees $e_i$, with $e=\max e_i\ge2$, $L=\mathcal O_Y(1)$, and $k_Y=\sum e_i-(m+r+1)$, it suffices that
$$
\boxed{d\ge4,\qquad d>(n+2)e+k_Y.}
\tag{6}
$$

Indeed let $\mathcal E$ be the bundle of homogeneous cotangent forms on the punctured affine cone:
$$
0\to\bigoplus_i\mathcal O_Y(-e_i)\to
 \mathcal O_Y(-1)^{m+r+1}\to\mathcal E\to0,\qquad
 0\to\Omega_Y^1\to\mathcal E\to\mathcal O_Y\to0.
$$
For nonzero weight $t$, contraction with Euler in the exterior-power sequence has a splitting on sheaves of complex vector spaces by $d_{\rm dR}/t$ on horizontal forms, by Cartan's identity. Thus $H^q(\Omega_Y^p(t))$ is a direct summand of $H^q(\bigwedge^p\mathcal E(t))$. The standard symmetric-exterior resolution of the latter has summands
$$
\mathcal O_Y(t-(p-j)-\textstyle\sum_i\nu_i e_i),\qquad
 \sum\nu_i=j.
$$
All are acyclic in higher degree if $t>pe+k_Y$. With $t=(p-n-1)d$ the worst inequality is $p=n+2$, proving (6).

In particular $n=2$ and a smooth intersection of $r$ quadrics give $d>r+2$, besides $d\ge4$. The ambient middle-even cohomology is generated by the hyperplane power by weak Lefschetz.

## 3. Individual exact support genuinely fails

Take
$$
Y=\mathbf P^2\times\mathbf P^3,\quad L=h+k,\quad
 T=\mathbf P^1\times\mathbf P^1=V(x_2,y_2,y_3),
$$
and the smooth $(1,1)$-divisor
$$
M=V(x_0y_2+x_1y_3+x_2y_0)
$$
containing $T$. Take a general high-degree $X\in|dL|$ containing $T$. The evanescent mark is
$$
\alpha=[T]_X-i^*\beta,\qquad
 \beta=(hk-h^2)/d,
$$
since $dL\beta=hk^2=[T]_Y$.

But $\beta\notin L H^2(Y)$. By weak Lefschetz and Gysin its restriction to $Y\setminus M$ is nonzero. Its restriction to $X\setminus M$ remains nonzero: blow up $T$ in $Y$, where the transform of $X$ is a general very ample section for $d\gg0$. The boundary is the SNC union of the transformed $M$ and the exceptional divisor. Weak Lefschetz is injective in degree four on the ambient blowup and an isomorphism in degree two on each boundary component after the cut. The degree-four lowest-weight Gysin quotients therefore retain injectivity. Thus $\alpha$ is **not** supported on $X\cap M$.

This is not merely an exceptional tangent example. The product surfaces $T$ deform unobstructedly with all their normal sections. For $d\gg0$, the dual of the semiregularity map
$$
H^1(\Omega_X^3)\to H^1(N_{T/X}^\vee K_T)
$$
is tested by restriction of the tangent sequence twisted by $K_X$. The restriction on $H^0(K_X(D))$ is surjective and $H^1(N_{T/Y}K_X|_T)=0$ by Serre vanishing, proving this displayed map surjective. Pairing the Kodaira–Spencer contraction with $[T]$ is exactly pairing its normal obstruction with this restriction. Hence the period tangent equals the tangent of the smooth product-surface incidence image at a general point. This image is an actual reduced marked branch there. Its tangent contains $gV_{D-L}$ for the displayed $M=V(g)$, while exact individual support fails.

## 4. Algebraicity and the sharp ambient obstruction

Let $\operatorname{Alg}^j(Y)$ denote the rational cycle-class image. If $\dim Z\le n+1$, the supported Hodge lift in (3) gives an actual algebraic cycle $\gamma$ on $X$, by top-weight support duality and Lefschetz $(1,1)$. Thus
$$
\alpha=i^*\beta+[\gamma],\qquad
 D\beta=-i_*[\gamma].
$$
In particular the evanescent marking is unconditionally the **evanescent projection of an algebraic cycle**.

For $D=dL$, an actual algebraic representative of $\alpha$ follows under the weaker ambient hypothesis
$$
\boxed{L\operatorname{Alg}^n(Y)=\operatorname{Alg}^{n+1}(Y).}
 \tag{7}
$$
Hard Lefschetz makes the ambient solution unique. This is the relevant degree of [Grothendieck's standard conjecture of Lefschetz type](https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/StandardConjs.pdf), not an assertion that all ambient Hodge classes are algebraic.

For fourfolds $c<h^0(Y,a_*L)$ forces proper support and hence dimension at most three. In general $c<\binom{a_*+n+2}{n+2}$ suffices by Noether normalization. The stronger Hilbert estimate in the earlier review also extends: an integral component of dimension $k>n$ has $L$-degree divisible by $d$, by integral weak Lefschetz on its class in $X$. Cutting down and summing the point Hilbert bounds gives $c\ge\binom{a_*+k+1}{k+1}$ for such a component.

### Converse to (7)

Suppose the asserted low-codimension evanescent HC conclusion holds universally for the fixed $Y,L$ in sufficiently high degrees. Then (7) follows.

Take a smooth integral $n$-fold $T\subset Y$. For large $d$, general $X\in|\mathcal I_T(dL)|$ is smooth: the conormal sections are generated and their rank $n+1$ exceeds $\dim T$. Put
$$
\beta_d=(dL)^{-1}[T]_Y,\qquad
 \alpha_X=[T]_X-i^*\beta_d.
$$
Its marked locus contains this complete linear system, so some branch through it has codimension at most $h^0(T,dL)=O(d^n)$, well inside the proposed bounds.

The evanescent component is nonzero. Indeed
$$
[T]_X^2=\int_T c_n(N_{T/X})
       =(-d)^n\deg_L T+O(d^{n-1}),
$$
by the normal sequence, whereas the ambient projection has square $O(1/d)$.

The asserted HC implication, with specialization from the branch if necessary, makes $i^*\beta_d$ algebraic on the general smooth member containing $T$. Spread a representative over that linear system by countably many proper relative Hilbert schemes and a generically finite multisection, dividing its pushforward by the degree.

Outside $T$, the universal incidence is a projective bundle over $Y\setminus T$. Extend the spread cycle by closure. The Chow projective-bundle formula writes its restriction there as a sum of pullbacks of algebraic classes times powers of the parameter hyperplane. All positive powers vanish on restriction to an individual fiber. Consequently some $\delta\in\operatorname{Alg}^n(Y)$, obtained by closing the zero-power coefficient, satisfies
$$
i^*(\beta_d-\delta)|_{X\setminus T}=0.
$$
The kernel of restriction is $\mathbf Q[T]_X$. This line intersects ambient cohomology trivially by the nonzero evanescent component just proved. Hence $i^*(\beta_d-\delta)=0$, and weak Lefschetz implies $\beta_d=\delta$.

Smooth $n$-fold classes generate $\operatorname{Alg}^{n+1}(Y)$ by [Kollár–Voisin, Theorem 1.2](https://arxiv.org/pdf/2311.04714#page=2), since $2n<2n+1$. This proves (7).

Thus removing the ambient assumption altogether is not merely a technical improvement to this particular proof: the resulting universal assertion would settle that degree of the Lefschetz standard conjecture.

## 5. Varying ambient and specialization

For a smooth family of ambient varieties with the full relative equation bundle, restrict at a general marked-branch point to the fixed ambient fiber. On the constant-rank projection stratum the vertical branch is smooth, with actual tangent the vertical intersection and
$$
c_{\rm vert}=c-\operatorname{codim}(\text{branch projection})\le c.
$$
All preceding arguments apply vertically. The ambient algebraicity condition need only hold on the general projected ambient fibers, **not** merely on the general fiber of a larger parameter space that the branch might fail to dominate. For complete-intersection presentations the intermediate ambient variety must actually be smooth; smoothness of the final intersection alone does not guarantee this.

Finally, specialization of support modulo a multidimensional ambient space is straightforward: take a Hilbert limit of the reduced generic bases and finitely many compact rational cycles spanning the middle homology of the special open complement. All avoid nearby bases in a local trivialization. Their ambient pairings form a constant finite matrix, so the nearby solution of the ambient linear equations yields a special solution as well. Semisimplicity supplies a Hodge lift at the special point. Algebraic representatives themselves specialize by relative proper-cycle spaces.
