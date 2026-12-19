# Mirror mass, §1: independent audit and exact degrees

I use the notation of [the mirror draft](../proofs/ix-mirror-mass.md), with $q$ the polynomial in (1), $[x,y]=q(x+y)-q(x)-q(y)$, and $\ell=c_1(\mathscr L)$. My conclusions concern the orthogonal quotients and the actual reduced mirror arrangement, not the subsequent K3 argument.

**Verdict.** The factor $4\pi^9/7^5$ in (3), the sign count and the strict bound in (2) are correct. In fact one can take the **specified** lattice $M_0=\mathcal R\oplus O^2$, either oriented component, and any torsion-free finite-index level in its component-preserving integral special orthogonal group. Every member of this special genus gives the same answer:
$$
\boxed{\frac{\mathcal H\,\ell^3}{\ell^4}=\frac{8194}{1153}=7.1066782307\ldots .}
$$
Write $\mathcal H_s$ for labels smooth on the dyadic special fibre of $q=1$ (matrix part nonzero modulo 2), $\mathcal H_d$ for the other labels. Even **one arithmetic orbit**, the smooth type, suffices:
$$
\frac{\mathcal H_s\ell^3}{\ell^4}=\frac{8190}{1153}>7,
\qquad \frac{\mathcal H_d\ell^3}{\ell^4}=\frac4{1153}.
$$
Here “one orbit” is before passing to a deep level. Sections 1–2 below audit and sharpen the averaging proof without needing any global integral orbit theorem. Sections 3–5 give a second computation by stabilizer covolumes, including the dyadic indices, without the tube argument or the six-variable representation densities. Section 6 gives exact levels and ordinary intersection numbers.

## 1. Unfolding, components and tube normalization

Set $G=\mathrm{SO}(q)$, $H=\mathrm{SO}(w_0^\perp)$ for $w_0=(0,1,0)$, and $K=\operatorname{Stab}_{G(\mathbb A_f)}(\widehat M_0)$. Their dimensions are 15 and 10 for $G,H$. Here and below the adeles are over $E$. Both real arithmetic quotients are compact: an $E$-isotropic vector would contradict definiteness at another embedding. After torsion-free level, the oriented-plane quotient is smooth and the period metric computed below has positive curvature, so the quotient is projective. The tangent formula gives $K_U\equiv 4\mathscr L$ (the middle orthogonal quotient has determinant of finite order).

For the measure conventions see [Hanke, §2, (2.1)–(2.4)](https://web.math.princeton.edu/~jonhanke/Web-02/Thesis-paper/test.pdf#page=4) and [Belolipetsky–Gan, §§2–3](https://arxiv.org/html/math/0307195v2#S3). I use only $\tau(\mathrm{SO})=2$ in these dimensions, the product-form normalization and the ordinary double-coset decomposition, not a parahoric formula for the dyadic lattice. With finite integer rings of volume one and usual real Lebesgue measures, Tamagawa measure is $d_E^{-\dim/2}\prod|\omega|_v$ for a nonzero rational invariant top form. The discriminant enters with a **negative** exponent because the additive adelic covolume in the unscaled convention is $\sqrt{d_E}$. There are no character convergence factors for these semisimple groups.

Over $E$ and each completion, Witt extension followed, if necessary, by a reflection perpendicular to the target gives transitivity of $G$ on $q=1$. At every odd place the integral orbit is also single: for unit vectors $x,y$, $q(x-y)+q(x+y)=4$; use a unit-norm-in-the-local-ring reflection in one of these vectors, compose with the reflection in $y$ if the image is $-y$, and correct determinant if necessary by a unit reflection in $y^\perp$. The latter unimodular complement represents a unit. Thus the adelic orbit is the full restricted product, **not** merely the orbit of $K$ at the bad prime.

Take the test in the draft and denote the corresponding sum over rational unit vectors by $T_\epsilon(g)$. Its integral against probability Tamagawa measure unfolds over $H(E)\backslash G(\mathbb A)$, with the stabilizer integral contributing $\tau(H)/\tau(G)=1$. One may use the map $g\mapsto g^{-1}w_0$ on left cosets. The invariant quotient form on the affine quadric is the residue $dx/dq$ up to an $E^*$-multiple, since the residue is invariant under determinant one; the multiple disappears by the product formula. Thus the measure is $d_E^{-5/2}\prod_v |dx/dq|_v$. At infinity there is no division by the volume of any additional sphere or by a component group.

For clarity, the finite cosets $g_i$ give $M_i=V(E)\cap g_i\widehat M_0$, $\Gamma_i=G(E)\cap g_iKg_i^{-1}$. Their relative weights are $\operatorname{vol}(\Gamma_i\backslash G_\infty)$ in a common Haar normalization, as $K$ has the same volume throughout. Projecting away the two compact real factors and the stabilizer of an **oriented** plane gives invariant volume on the domain. If $\Gamma_i$ exchanges the two components, one uses the stabilizer of either component; otherwise one sums the two components. For a torsion-free level this can equally be done by integrating on a finite cover and dividing by its degree on the group quotient. In particular an ineffective central sign at full level must not be discarded in one mass and retained in another. The normalized mean is a positive combination of the level averages; no assertion of transitivity on integral labels is needed here.

Minkowski's bound $6\sqrt{49}/27<2$ gives an integral $O$-basis. In this basis the matrix for **$q$**, not $[\ ,\ ]$, has determinant ideal $(1/16)$: the two hyperbolic blocks for $xy$ contribute $(-1/4)^2$. The change from global coordinates to orthonormal ones costs $|N\det q|^{-1/2}=64$ in the product of real measures. Integral local basis changes have absolute determinant one. Each compact-place integral is $\operatorname{area}(S^5)/2=\pi^3/2$. At the active place integrate first in $u\in\mathbf R^4$ for $q=|u|^2-|v|^2$, $v\in\mathbf R^2$; this gives $\pi^2(1+|v|^2)$, hence exactly $\pi^3(\epsilon+\epsilon^2/2)$ on $|v|^2<\epsilon$. Consequently
$$
\mathbb E T_\epsilon=\frac{16\pi^9}{7^5}(\epsilon+\epsilon^2/2)\prod_{v<\infty}\alpha_v .
$$

For the tube, take $q$-orthonormal negative $e_1,e_2$ and positive $a_j$. A holomorphic section of the period line is
$$
z=e_1+i e_2+\sum_j z_j a_j+\tfrac14\sum_j z_j^2(e_1-i e_2).
$$
With $B=[\ ,\ ]/2$, $-B(z,\bar z)=2-\sum |z_j|^2+|\sum z_j^2|^2/8$. Hence at the origin $\ell=\frac1{2\pi}\sum dx_j\wedge dy_j$ for $z_j=x_j+i y_j$. A scalar change of the Hermitian metric does not alter this. At a plane perpendicular to $w=a_1$ the projected components have differentials $\pm dx_1,\pm dy_1$, without a $\sqrt 2$; the defining test uses the **squared** norm. The top power contributes $4\,dx_1\,dy_1/(2\pi)$ times the third power on the mirror, so a single label contributes $2\epsilon\int\ell^3+o(\epsilon)$ there. Two labels $\pm w$ give the same hyperplane and no others do (real proportionality at one embedding implies $E$-proportionality). This counts germs on charts, even if a global stabilizer exchanges the signs. Compactness and bounds on all embeddings give finitely many labels on each compact chart already for a fixed slightly enlarged test. Integrating a partition of unity and **adding**, not taking unions of, tubes gives the coefficient $4\mathcal H\ell^3/\ell^4$ on each level. This proves (3), including its factor of four. Both the unfolded and local computations can be restricted separately to the two $K$-invariant dyadic types.

## 2. Exact Euler product

For odd residue size $P$, the binary count for $r^2+s^2=1$ is $P-\chi_P(-1)$, where $\chi_P$ is the quadratic character. Adding $xy$ to a polynomial in $j$ variables replaces the count $N$ at 1 by $(P-1)P^j+PN$. Adding two such planes gives $P^5-\chi_P(-1)P^2$. All these points are smooth, so $\alpha_v=1-\chi_P(-1)P^{-3}$.

At 2 let $Q=8$, $k=\mathbf F_Q$, with uniformizer 2. There are $(Q^4-1)Q$ smooth residue solutions, contributing $1-Q^{-4}$. For a singular residue solution $X=0$, $r+s=1$ modulo 2. Lifting modulo 4 forces $rs=0$ modulo 2, by $r^2+s^2=(r+s)^2-2rs$. Thus only $(r,s)=(1,0),(0,1)$ survive. On the first ball put $X=2Y$, $r=1+2a$, $s=2c$. Then
$$
(q-1)/4=\det Y+a+a^2+c^2.
$$
This has $Q^5$ solutions modulo 2 (unique $c$ for each $Y,a$), all smooth by the derivative in $a$. The residue measure scales by $|2|^6/|4|=Q^{-4}$. The second ball contributes identically. Hence
$$
\alpha_{2,s}=1-Q^{-4},\quad \alpha_{2,d}=2Q^{-4},\qquad \boxed{\alpha_2=1+Q^{-4}}.
$$
The draft's more elementary bound is also sound: the convexity estimate for the tail is in the indicated direction; substituting $3.14159$ and only the smooth dyadic contribution in its displayed bound gives $7.0035307644\ldots>7.003$.

Let $\rho=\chi_{-4}$, and $\psi$ the even character of conductor 7 with $\psi(3)=\xi$, $\xi$ a primitive cube root. The odd product is $1/L$, where
$$
L=L_E(3,\chi_{E(i)/E})=L(3,\rho)L(3,\rho\psi)L(3,\rho\bar\psi).
$$
Indeed split and inert primes in the real cubic correspond to $\psi(p)=1$ and $\psi(p)\ne1$ for $p\ne7$; only the $\rho$ factor survives at 7, and there is no factor at 2 (ramified quadratic extension over an unramified cubic).

Here is reproducible exact arithmetic. For a primitive character $\eta$ of conductor $f$ with the parity of $j\ge2$, put $B_{j,\eta}=f^{j-1}\sum_{a=1}^f\eta(a)B_j(a/f)$. Then
$$
|L(j,\eta)|^2=\frac{(2\pi)^{2j}}{4(j!)^2 f^{2j-1}}|B_{j,\eta}|^2.
$$
This follows by summing the [Bernoulli Fourier series, (24.8.3)](https://dlmf.nist.gov/24.8#E3) against the character: the finite Fourier transform is $\bar\eta(m)\tau(\eta)$, zero on nonunits by primitivity, and $|\tau(\eta)|^2=f$ by Parseval. Now $B_{3,\rho}=3/2$, $L(3,\rho)=\pi^3/32$, and pairing $a$ with $28-a$ gives
$$
B_{3,\rho\psi}=\frac{546-1386\xi+1890\xi^2}{14}=-96-234\xi,
\qquad |B_{3,\rho\psi}|^2=41508=36\cdot1153.
$$
Therefore $L=1153\pi^9/(2048\cdot 7^5)$. Substitution in (3) gives $8194/1153$, with the two separate contributions stated above. Up to here these assertions are about the weighted mean.

## 3. Why there is no averaging loss

The following argument applies to $G$ and to the stabilizers $H_w$ of the two labels $w_d=(0,1,0)$ and $w_s=(1_B,0,0)$. Use the compact open $K_J=J(\mathbb A_f)\cap K$ for each such group $J$. All three spaces contain two hyperbolic planes over each finite field of fractions, by the local model and Witt cancellation. Moreover $K_J$ contains the integral orthogonal rotations of at least one split plane at every finite place: for $w_s$ use the unused hyperbolic plane after putting $w_s=e+f$ in the first plane. Products of reflections in $e+u f$ and $e+f$ with $u$ a local unit give all unit spinor classes. We use the spinor norm $\theta$ on $\mathrm{SO}$, the product of the quadratic values of reflecting vectors modulo squares. Its kernel is the image of $\mathrm{Spin}$: the corresponding product of Clifford vectors lifts after rescaling to Clifford norm one exactly when this product is a square.

The unit $t$ has signs $(+,-,-)$ up to order, and its conjugates and $-1$ realize every signature. Thus any fractional ideal has a generator of any prescribed signs. Also each element $a\in E^*$ positive at the two definite places is represented by each of the three spaces: locally this is clear, then use Hasse–Minkowski on the form with $\langle-a\rangle$ appended and global anisotropy of the original form. Combining reflections of norms $a,1$ realizes its spinor class. At the active place the sign of the spinor norm detects interchange of the two oriented components: a positive reflection preserves them, a negative reflection interchanges them.

For $g\in J(\mathbb A_f)$ choose $a$ totally positive with the valuation parities of $\theta(g)$, and $j\in J(E)^+$ with $\theta(j)=a$; $+$ denotes component preservation. Multiply $j^{-1}g$ on the right by an element of $K_J$ to kill its local spinor norms, making it the identity almost everywhere. This lifts to $\mathrm{Spin}(\mathbb A_f)$. Strong approximation off the infinite places applies: the spin groups in ranks 6 and 5 are simply connected absolutely almost simple, of types $D_3=A_3$ and $B_2$, and noncompact at the active place. See [Kneser–Platonov, as stated in Rapinchuk, Thm. 2.3](https://library.slmath.org/books/Book61/files/70rapi.pdf#page=13). Approximate the lift modulo the preimage of $K_J$. The rational spin image preserves the component, so
$$
J(\mathbb A_f)=J(E)^+ K_J.
$$
Repeating for $g=1$ with $a$ a unit negative only at the active place gives an element of $J(E)\cap K_J$ interchanging the components. In particular the special genus is one class already under $G(E)^+$. Every component and every finite torsion-free level has the stated ratio, since both numerator and denominator scale by the covering degree.

For use below there are precisely **two signed-vector orbits** under $\Gamma^+=G(E)^+\cap K$. The odd-place proof was given above. At 2 write $M=\mathbb H^2\perp\langle1,1\rangle$ locally, where $q(xe+yf)=xy$ on $\mathbb H$. A smooth vector has a unit hyperbolic coordinate. Write it $xe+yf+z$ with $y$ a unit; the isometry
$$
e\mapsto e,\quad f\mapsto f+u-q(u)e,\quad z'\mapsto z'-[u,z']e\quad(z'\perp e,f)
$$
with $u=-z/y$ removes $z$. Scaling the pair now gives $e+f$; a perpendicular unit reflection corrects determinant if required. For the other type $[w,M]\subset2O_2$, so $O_2w$ splits off orthogonally. The original lattice is maximal for integral $q$: a possible enlargement lies in its polar dual, and $x^2+y^2\equiv0\pmod4$ forces $x,y\equiv0\pmod2$. Consequently the complement is maximal too, of shape $\mathbb H^2\perp\langle1\rangle$. To see this, in a maximal lattice a primitive isotropic $e$ must have $[e,M]=O_2$ (otherwise adjoin $e/2$); choose a partner of pairing one and subtract its norm times $e$. Split two such planes, then use maximality and the rational square class on the final line. This proves transitivity for the second type as well. Both are realized by the specified $w_s,w_d$. If $g\in G(E)^+$ and $k\in K$ carry $w$ to the same integral label of its type, then $g^{-1}k\in H_w(\mathbb A_f)=H_w(E)^+K_{H_w}$, proving integral transitivity. Rational Witt extension can be made component-preserving by a rational component change in the stabilizer as above.

## 4. Independent check: covolumes by splitting hyperbolic pairs

Normalize real Haar measure by transferring the volume-one compact form, as in [Belolipetsky–Gan, §2](https://arxiv.org/html/math/0307195v2#S2). Let $m_6$ be the covolume for the full integral special orthogonal group of $M_0$ and $m_5$ that for the stabilizer of $w_d$ (full integral group of $L_0=\mathcal R\perp O$). The single-class statement and existence of component switches in §3 mean that these also equal the corresponding covolumes on the component-preserving groups in the positive real components. This computation uses no six-dimensional $q=1$ integral or tube limit.

For $n=6,5$ let $C$ be the matrix of the **full polarization** $[\ ,\ ]$ in an $O$-basis. Use the left invariant differential whose value on the Lie algebra is $\omega_n=\bigwedge_{i<j}d(CX)_{ij}$, with $CX$ skew. A basis change $P$ acts by congruence on the skew coordinates, with determinant $(\det P)^{n-1}$. Thus at a real place the compact normalization divisor for $|\omega_n|$ is $|\det C|^{(n-1)/2} V_n$, where $V_n=\prod_{j=1}^{n-1}\operatorname{area}(S^j)$ follows by the successive first-column fibrations of $\mathrm{SO}(n)$. Changing the signature changes no absolute tangent determinant. Here $V_5=128\pi^6/3$, $V_6=\pi^3 V_5$. The determinant ideals for $C$ are $(4)$ and $(2)$, respectively, so the products of real divisors are $2^{15}V_6^3$ and $2^6 V_5^3$.

At odd places the measures of the lattice stabilizers are the finite orthogonal group orders divided by $P^{\dim J}$, by smooth reduction and the unit determinant of $C$. They are respectively
$$
(1-P^{-2})(1-P^{-4})(1-\chi_P(-1)P^{-3}),\qquad (1-P^{-2})(1-P^{-4}).
$$
For example the order in rank 5 follows by counting ordered hyperbolic pairs in $\mathbb H^m\perp\langle1\rangle$, $m=2,1$: there are $P^{2m}-1$ choices of first nonzero isotropic vector and $P^{2m-1}$ partners. In rank 6 multiply by the finite-field unit count from §2.

Here are details at 2 to bypass any convention on connected versus full parahorics. Put $A_r=\langle1\rangle^r$, $r=2,1$, and split the first hyperbolic pair from $\mathbb H^m\perp A_r$, $m=2,1$. Integral ordered hyperbolic pairs form one special orthogonal orbit: their complement is maximal, of the required rational type, hence has the expected integral model by splitting further pairs as in §3. In the last binary anisotropic space the only maximal lattice is $O_2^2$, by the same congruence modulo 4; a reflection in a remaining unit corrects determinant.

The pair equations are $q(e')=q(f')=0$, $[e',f']=1$ and are smooth at every residue solution. There are $(Q^{2m}-1)Q^{r-1}$ choices for $e'$: its hyperbolic part is nonzero and the last $r$ squares have prescribed sum. For each, the affine space $[e',f']=1$ has one isotropic point per translate of the $e'$-line, giving $Q^{n-2}$ choices. Thus the pair residue integral is $1-Q^{-2m}$, with $n=2m+r$. If $C'$ is the complementary polar matrix, the differential quotient $|\omega_n/\omega_{n-2}|$ is **$|\det C'|^2$ times** that residue measure: at the standard pair the tangent vectors are $\delta e=a e+u$, $\delta f=-a f+v$, the residue has coordinates $da\,du\,dv$, and the skew entries outside the complementary block are $-a,-C'u,-C'v$ up to signs. This factor is $Q^{-2r}$ per split pair.

The rank-one special orthogonal group has volume 1. In rank two, identify the group with rotations $(x,y)$, $x^2+y^2=1$. The form at identity is $2\,dy$ up to sign, hence its absolute measure is $|4|$ times the binary residue measure. The latter is 2: there are only the two surviving residue balls in §2, and on each $a+a^2+c^2=0$ contributes 1 after scaling. Thus the final binary group volume is $2Q^{-2}$. Combining all factors gives the rank 6 and rank 5 dyadic stabilizer volumes
$$
2Q^{-10}(1-Q^{-2})(1-Q^{-4}),\qquad Q^{-4}(1-Q^{-2})(1-Q^{-4}).
$$

Write $Z=\zeta_E(2)\zeta_E(4)$. The two Tamagawa identities are now
$$
m_6=\frac{2\,7^{15} ZL}{2^{15}V_6^3\cdot 2Q^{-10}},\qquad
m_5=\frac{2\,7^{10} Z}{2^6V_5^3\cdot Q^{-4}}.
$$
In particular $m_5/m_6=\pi^9/(256\cdot 7^5 L)=8/1153$. For absolute values, the same Bernoulli calculation as before gives $B_{2,\psi}=(8-4\xi)/7$, $B_{4,\psi}=(-128+88\xi)/7$, so $\zeta_E(2)=8\pi^6/(3\cdot7^4)$ and $\zeta_E(4)=64\cdot79\pi^{12}/(810\cdot7^8)$. Hence
$$
\boxed{m_5=\frac{79}{141120},\qquad m_6=\frac{79\cdot1153}{1128960}.}
$$

## 5. The second stabilizer and the reduced divisor

The stabilizer of $w_s$ is rationally another copy of the same rank-five group. At all odd places the compact opens match up to isometry. At 2 use $w_s=e+f$, $t'=e-f$ in one split plane, and call the scalar basis $b,c$. The orthogonal complement lattice is
$$
L_s=\mathbb H\perp\langle-1,1,1\rangle_{t',b,c}.
$$
Its stabilizer **as a label in $M$** is $K_s=\{h\in\mathrm{SO}(L_s): h t'\equiv t'\pmod{2L_s}\}$ because the gluing generator is $(w_s+t')/2$. There are two maximal integral overlattices of $L_s$, obtained by adjoining $(t'+b)/2$ or $(t'+c)/2$. Indeed for a half-vector the last three coordinates $a,b',c'$ must satisfy $-a^2+b'^2+c'^2=0\bmod4$, forcing $a=b'+c'$ and $b'c'=0$ modulo 2; the hyperbolic part is already polar unimodular. Both enlargements have shape $L_0$ locally, since $b'^2-a^2=(b'+a)(b'-a)$. The two are exchanged by swapping $b,c$ and correcting determinant on $\mathbb H$. Thus for one of their stabilizers $K_0$, $[K_s:K_s\cap K_0]=2$.

In that enlargement $L_0$, $L_s$ is the kernel of $[t',-]\bmod2$. The subgroup $K_s\cap K_0$ fixes the nonzero vector represented by $t'$ in $(L_0/2L_0)/\operatorname{rad}[\ ,\ ]$, of dimension four. Conversely fixing this vector forces $h t'=t'\bmod2 L_0$ (the radical line has bijective square norm), and writing $h t'=t'+2v$ gives $[t',v]=-2q(v)$, so $v\in L_s$. The $K_0$ action is transitive on the $Q^4-1$ nonzero vectors: each has a unique representative modulo 2 with prescribed norm $q(t')$, lifts by smoothness, and the unit-coordinate argument of §3 applies. Therefore
$$
[K_0:K_s\cap K_0]=Q^4-1,\quad
m_{5,s}=\frac{Q^4-1}{2}m_5=\frac{4095}{2}m_5.
$$
The half in this index ratio matters. It is a ratio of volumes of non-nested groups.

For the compact-normalized Haar measure, projection to **one** oriented domain component has invariant measure $\ell^{n-2}/2$ after integrating the compact fibres. Indeed the compact dual $\mathrm{SO}(n)/(\mathrm{SO}(n-2)\mathrm{SO}(2))$ is the smooth quadric, on which the absolute top degree of the tautological line is 2. The compact and noncompact tangent spaces differ by multiplication by $i$ in the noncompact directions, preserving absolute determinants; the period metrics have opposite curvature with equal absolute top densities at the basepoint. This comparison uses neither the tube radius nor an Euler-characteristic conversion.

Let $I=[\Gamma^+:\Gamma']$ for a torsion-free finite-index subgroup. Then $\int_U\ell^4=2I m_6$. For an orbit of **signed** labels the incidence volume at level is $2I m_{5,*}$: decompose $\Gamma'\backslash\Gamma^+/\Gamma_w^+$, and the sum of the stabilizer indices is $I$. Generic multiplicity over the corresponding reduced mirror arrangement is two, irrespective of whether signs are exchanged globally. Thus
$$
\int_{\mathcal H_d}\ell^3=I m_5,\qquad
\int_{\mathcal H_s}\ell^3=I\frac{4095}{2}m_5,
\qquad \frac{\mathcal H\ell^3}{\ell^4}=\frac{4097}{4}\frac{m_5}{m_6}=\frac{8194}{1153}.
$$
This checks independently the volume conversion and the relative size of the two dyadic strata.

## 6. Explicit level, degrees and embedded mirrors

Here is an optional effective choice compatible with trivial action on the trace discriminant. Let $\Gamma_D^+\subset\Gamma^+$ be its kernel. For an odd prime ideal $\lambda$ of residue size $P$ let $\Gamma_\lambda=\{g\in\Gamma_D^+:g\equiv1\bmod\lambda\}$ on $M_0$. It is normal even in the corresponding full component-preserving integral orthogonal group. It is torsion-free: at residue characteristic $p$ the ramification index $e<p-1$ (at 7 it is 3). For $1+T$ with minimum entry valuation $a\ge1$, nonzero $T$, taking a $p$-th power raises this minimum to $a+e$ by the binomial expansion; taking a prime-to-$p$ power leaves it $a$.

To make the index precise, the discriminant module identifies with $k^2$ in the two scalar half-coordinates at 2, by the codifferent generator $b$ in (1). The image has order two, permuting these coordinates: reducing the images of the scalar basis uses exactly the two liftable singular classes in §2; a quarter-turn on the scalar plane realizes the swap. The local permutation is nontrivial exactly for **odd** valuation of the spinor norm. Here is a direct proof. Integral hyperbolic-pair elimination reduces an isometry to one of the residual binary space: move the first isotropic vector with a unit hyperbolic coordinate to $e$ by pair exchanges, rescalings, and the shear of §3, then the partner to $f$ by a shear fixing $e$; repeat. All these operations fix the discriminant and have spinor norms of even valuation. For a shear use that it is the square of the half-parameter shear over the field; pair exchanges have spinor class $-1$ (for interchange of two pairs the negative eigenspace is a split plane), and rescaling a pair by a unit has that unit class. In the remaining binary space every reflection can be represented by a primitive vector $(x,y)$. Its norm is a unit, or has valuation one when $x\equiv y\ne0\bmod2$. In the first case the reflection reduces to identity, in the second to interchange by the formula $v\mapsto v-2(v\cdot(x,y))(x,y)/(x^2+y^2)$. All are integral; products prove the assertion.

At odd places integral rotations have unit spinor class, by the unit-reflection argument of §1 repeated on an orthogonal unit basis. The global spinor classes of $\Gamma^+$ thus lie in $\{1,2\}$: remove an ideal square using class number one, and a totally positive unit is a square since $O^*/O^{*2}$ has order eight by Dirichlet and all signatures occur. So $\Gamma_D^+$ has square spinor norm. Its image modulo $\lambda$ is exactly $\Omega_6(k_\lambda)$, the index-two spinor kernel in $\mathrm{SO}_6(k_\lambda)$: containment follows by reduction of unit reflections; for the reverse inclusion lift an even product of reflections of square product norm over the residue field to unit reflections over $O_\lambda$ (the product is a square by Hensel), then apply spin strong approximation with identity conditions at 2 and integrality elsewhere. The identical proof for either vector stabilizer in $\Gamma_D^+$ gives $\Omega_5(k_\lambda)$. The stabilizer of $w_d$ cannot swap the scalar classes. That of $w_s$ can, by quaternion conjugation together with the scalar swap: this has determinant one, preserves the maximal order, fixes $1_B$, and on a negative plane in the trace-zero real quaternion summand acts by $-1$ on both axes.

Consequently, putting $N_P=P^5-\chi_P(-1)P^2$, $J_P=P^4(P^2-1)(P^4-1)$, the index $I$ above is $2|\Omega_6|=N_P J_P$. The corresponding indices in the two signed stabilizers are $J_P/2$ and $J_P$. There are $N_P$ reduced $d$-mirrors and $N_P/2$ reduced $s$-mirrors, of individual degrees $J_Pm_5$ and $4095 J_Pm_5$ against $\ell^3$. Indeed signs are distinct at this odd level, and normality gives the same stabilizer index throughout each full orbit.

These components are embedded smooth mirrors at this level. If distinct translates with labels $w,w'$ congruent modulo $\lambda$ met, the two independent positive unit vectors would span a positive definite plane at all three embeddings, including the active one. Thus $2\pm[w,w']$ are totally positive integers of $E$. Each has trace at least 3 by AM–GM, their traces sum to 12, and hence $N(2-[w,w'])\le(9/3)^3=27$. But $2-[w,w']=q(w-w')\in\lambda^2$, impossible since $P\ge7$. This excludes self-crossings; the stabilizer quotient is compact and torsion-free. The same argument works up to changing a sign.

For example choose $\lambda=(2-t)$, $P=7$, and retain the discriminant kernel as specified. Then $I=4\,662\,288\,691\,200$ and
$$
\begin{array}{c|r|r|r}
 &\text{components}&\text{degree per component}&\text{total degree}\\\hline
\mathcal H_d&16\,856&154\,840&2\,609\,983\,040\\
\mathcal H_s&8\,428&634\,069\,800&5\,343\,940\,274\,400
\end{array}
$$
Here $\int_U\ell^4=752\,327\,611\,280$ and $\mathcal H\ell^3=5\,346\,550\,257\,440$. Alternatively at the rational principal level $3O$ ($P=27$) no extra discriminant condition is necessary: $2$ is a nonsquare modulo $3O$, so a principal congruence element cannot have spinor class $2$. All ratio statements persist under further finite levels. These are volume and arrangement assertions only; no descent or algebraicity of cycles is used.
