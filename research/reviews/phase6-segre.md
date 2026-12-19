# Recovering a matrix by linear algebra from the second pole

Independent audit by SignChow of [the horizontal lift, §§3–4](../reports/VI_HORIZONTAL_LIFT.md). Use the rank inequality on arbitrary inputs and ordinary infinitesimal tangency to the Segre variety as clarified below.

**Verdict: §§3–4 are correct.** In particular, the Koszul argument really does establish the minimal Segre kernel for general matrices in six variables. The dimension threshold is sharp: for general matrices in five variables there are exactly $\binom{d+1}{4}$ additional quadratic relations modulo the determinant.

I recommend three precision changes: distinguish infinitesimal tangency from preserving each tangent space, state the rank-open condition as an inequality on arbitrary inputs, and explicitly use scheme-theoretic vanishing on the corank-one incidence.

## 1. The intrinsic kernel and matrix recovery

Let $h=d-1$, $P=(U)$, $\dim U=d^2$. The horizontal lift of §2 gives a linear presentation of $P$. Consequently, writing $Z\subset U\otimes S_1$ for the linear syzygies, the kernel of
$$
U\otimes S_h\longrightarrow P_{2d-2}
$$
is exactly $Z S_{d-2}$. Since Euler gives $\Delta\in P_d$, choose $C\in U\otimes S_1$ representing it. The inverse image of $\Delta S_{d-2}$ is then
$$
ZS_{d-2}+CS_{d-2}.
$$
Thus the substitute target in §3 computes precisely the proposed intrinsic kernel. It is independent of the choice of $C$.

For an actual determinant presentation with $\Delta$ a nonzero scalar multiple of $\det B$, Jacobi's complementary-minor identities put the formal $2\times2$ minors of the cofactor matrix into this kernel. They are linearly independent as formal quadrics on the $d^2$-dimensional generator space. Their dimension is
$$
M=\binom d2^2.
$$
Equality of the kernel dimension with $M$ therefore identifies the whole kernel with the Segre quadrics.

### The Lie algebra calculation

The calculation
$$
\mathfrak g=\mathfrak{gl}_d\otimes1+
                 1\otimes\mathfrak{gl}_d
$$
is correct.

More precisely, on the dual tensor space the infinitesimal condition is
$$
T(v\otimes w)\in
 V\otimes w+v\otimes W
$$
for every nonzero decomposable tensor. This follows by differentiating the defining Segre quadrics.

Here is an elementary verification of the converse description. On basis tensors the condition gives
$$
T(e_i\otimes f_j)=
 \sum_{a\ne i} A_{ai;j} e_a\otimes f_j+
 \sum_{b\ne j} B_{bj;i} e_i\otimes f_b+
 c_{ij}e_i\otimes f_j.
$$
Testing $e_i\otimes(f_j+f_l)$ makes $A_{ai;j}$ independent of $j$. Testing $(e_i+e_k)\otimes f_j$ makes $B_{bj;i}$ independent of $i$.

Subtract these two factor actions. Testing the remaining diagonal operator on
$(e_i+e_k)\otimes(f_j+f_l)$ gives
$$
c_{ij}+c_{kl}=c_{il}+c_{kj}.
$$
Thus $c_{ij}=\alpha_i+\beta_j$, again a sum of factor actions.

**Wording correction:** the dual infinitesimal operator sends each decomposable tensor into its tangent space. It does not generally map each individual tangent space into itself. For example $A\otimes1$ sends $v\otimes w'$ to $Av\otimes w'$, which need not be tangent at $v\otimes w$.

### Reconstruction and uniqueness

The derived algebra is $\mathfrak{sl}_d\oplus\mathfrak{sl}_d$. Its adjoint commutant consists of the two scalar factors because each simple summand is an irreducible module and they are nonisomorphic as modules over the full derived algebra.

The two central idempotents therefore recover the simple ideals intrinsically, up to interchange.

Adjoining the identity to one ideal gives the associative matrix algebra $A\cong M_d$. For a general member of $A$ its distinct eigenvalues have multiplicity $d$, and the spectral projectors $E_{ii}$ belong to $A$. Each corner $E_{ii}AE_{11}$ is one-dimensional; its nonzero maps identify the first eigenspace with the others. Choosing a basis and transporting it constructs the requisite tensor coordinates.

If the resulting generator matrix is
$$
Z=P_0\operatorname{adj}(B_0)Q_0
$$
for an actual presentation, and $\Delta=\gamma\det B_0$, the equation $BZ=\Delta I$ has the unique fraction-field solution
$$
B=\gamma Q_0^{-1}B_0P_0^{-1}.
$$
It is linear and has determinant proportional to $\Delta$. Interchanging the recovered tensor factors gives the transpose alternative.

Conversely the final polynomial checks in §3 ensure a genuine presentation, regardless of the behavior of the intermediate algorithm on non-Segre inputs. An accidental Lie-algebra isomorphism cannot yield a false positive.

## 2. The incidence bundle and its expected dimension

Let
$$
Y=\mathbf P(V)\times\mathbf P(W^\vee),
 \qquad
 \mathcal I=\{(x,[v],[w]):B(x)v=0,\ wB(x)=0\}.
$$
The indicated bundle $E$ has rank $2d-1$: the two sets of $d$ equations have the common scalar $wB(x)v$. More intrinsically,
$$
E^\vee=V\otimes L_w+L_v\otimes W^\vee
 \subset V\otimes W^\vee\otimes\mathcal O_Y,
$$
which gives precisely the exact sequence in the draft.

The ambient product has dimension $N+2d-3$, so the expected incidence dimension is $N-2$.

Over corank $k$ the fiber is
$\mathbf P^{k-1}\times\mathbf P^{k-1}$. Under the stated corank bounds, its contribution for $k\ge2$ has dimension at most
$$
N-1-2k+2(k-1)=N-3.
$$
Corank one contributes dimension $N-2$.

The determinant is not identically zero: the corank-two bound gives the requisite height-four condition in the present $N\ge6$ range, and the GN argument of M91 then applies. Alternatively, if the determinant vanished identically, a general projective three-plane would avoid the corank-two locus and carry a constant-rank-$(d-1)$ matrix. The incompatible second and third Chern class equations from M91 §2 rule this out directly.

Thus every component of the zero scheme has the expected dimension, and none can be supported entirely over corank at least two. Regularity of the ambient product and the expected codimension imply that the defining section is regular. The Koszul resolution is exact and the incidence is Cohen–Macaulay without embedded associated components.

This works for special matrices satisfying the stated bounds as well as general ones.

### General matrices

For each $x$, evaluation from the affine parameter space of matrices of linear forms to the space of constant matrices is surjective. The universal corank-$\ge k$ incidence therefore has codimension $k^2$ in the parameter-space product with projective space. The general fiber is empty or has codimension at least $k^2$.

There are finitely many ranks to impose. Their simultaneous general open gives the draft's condition, including for $N=6$ and for $N>d^2$. In the latter case the common vertex of all the linear entries causes no difficulty: its codimension is $d^2$, not less than the required $2d$.

## 3. Detailed Koszul calculation

The restriction map in question is
$$
H^0(Y,\mathcal O_Y(2,2))
 \longrightarrow H^0(\mathcal I,\mathcal O_{\mathcal I}(2,2)).
$$
The possible incoming terms to its edge in the Koszul hypercohomology spectral sequence are exactly
$$
H^{p-1}\!\left(
 \mathbf P^{N-1}\times Y,\
 \mathcal O(-p)\boxtimes
 \Lambda^p E^\vee(2,2)
 \right),\qquad p>0.
$$

On the first projective space, $\mathcal O(-p)$ is acyclic for $1\le p<N$. For $p\ge N$ only degree $N-1$ occurs, so the needed degree on $Y$ is $p-N$.

The exterior filtration of $E^\vee$ has pieces, up to constant vector-space factors,
$$
\mathcal O_v(2-b)\boxtimes
 \Lambda^bQ_w(2-a),
 \qquad a+b=p,\quad 0\le a\le d,\quad0\le b\le d-1.
$$

For $N\ge6$:

* **$b\ge3$:** the first twist is between $3-d$ and $-1$. These line bundles are all acyclic on $\mathbf P^{d-1}$.
* **$b=0$:** $a\ge6$, and $\mathcal O_w(2-a)$ is acyclic.
* **$b=1$:** $a\ge5$. The Euler sequence resolves $Q_w(2-a)$ by twists $1-a,2-a$, both acyclic.
* **$b=2$:** $a\ge4$. The exterior Euler resolution is
  $$
0\to\mathcal O(-a)\to
     W^\vee\otimes\mathcal O(1-a)\to
     \Lambda^2 W^\vee\otimes\mathcal O(2-a)
     \to\Lambda^2Q_w(2-a)\to0.
$$
  All line bundles are acyclic unless $a=d$. In that case the sole contribution comes from $\mathcal O(-d)$, giving
  $$
H^{d-3}(\Lambda^2Q_w(2-d))\cong\mathbf C.
$$
  Equivalently the bundle is $\Omega^{d-3}$.

The sole exceptional piece therefore occurs at $p=d+2$, and its degree on $Y$ is $d-3$. The degree needed to obstruct injectivity is
$$
p-N=d+2-N\le d-4.
$$
They cannot coincide.

**The vanishing is valid, and there is no one-degree gap at $N=6$.**

In fact one can compute the entire potentially relevant spectral sequence. For $N\ge6$, apart from $H^0(Y,\mathcal O(2,2))$, the only possibly nonzero entry is
$$
E_1^{-d-2,N+d-4}
 \cong \mathbf C^{\binom{d+1}{N-1}},
$$
with the convention that it vanishes when $N>d+2$. Its total degree is $N-6$.

At $N=6$ this entry has total degree **zero**, not minus one. It contributes additional sections on the incidence, not a kernel of restriction. For $d=N=6$, the restriction is an injection from a 441-dimensional space to a 462-dimensional space. The extra 21 sections do not give 21 additional cofactor relations.

## 4. Scheme-theoretic passage between incidence and the quadratic kernel

This step deserves an explicit sentence in the draft, because the corank estimates do not themselves assert that the determinant hypersurface is reduced.

On the open where a chosen $(d-1)$-minor is invertible, the incidence is scheme-theoretically isomorphic to the determinant hypersurface: solve the left and right kernel lines by that minor, and the remaining scalar equation is the Schur complement.

On this open the adjugate is an invertible scalar times the universal tensor $v\otimes w$, **as an identity of sections on the scheme**, not just at its reduced points.

Thus a quadratic relation
$$
Q(\operatorname{adj}B)\in(\Delta)
$$
vanishes scheme-theoretically on the corank-one incidence. Its image vanishes on the whole incidence, since the complement contains no associated component of that Cohen–Macaulay scheme.

Conversely, a quadratic section vanishing on the incidence gives a cofactor polynomial vanishing scheme-theoretically on the corank-one part of $V(\Delta)$. The hypersurface is also Cohen–Macaulay and its omitted subset has no associated component. Hence the polynomial is divisible by $\Delta$.

Consequently, under the indicated corank bounds one actually has
$$
\boxed{
 K_\Delta / I_2(\mathrm{Segre})
 \cong
 \ker\!\left[
 H^0(Y,\mathcal O(2,2))
 \longrightarrow
 H^0(\mathcal I,\mathcal O(2,2))
 \right].
 }
$$
The Koszul injectivity is therefore exactly what is needed.

For general reduced matrices the draft's shorter pointwise argument is already sufficient. The scheme version proves its more general sufficient condition.

## 5. Sharp variable threshold: general five-variable matrices fail

The same calculation gives a useful stronger boundary result.

For $N=5$ the first projective space contributes in degree four. The same exterior analysis applies, now with $p\ge5$; for $b=2$ the additional possible value $a=3$ remains acyclic.

The sole nontrivial term besides $E_1^{0,0}$ is therefore
$$
E_1^{-d-2,d+1}
 \cong \mathbf C^{\binom{d+1}{4}}.
$$
Its total degree is $-1$. Since the Koszul resolution computes an actual sheaf in degree zero, this negative-degree term must die. There is only one possible outgoing differential, into $E^{0,0}$, so that differential is injective.

The resulting exact dimension is
$$
\boxed{
 \dim K_\Delta=
 \binom d2^2+\binom{d+1}{4}
 \quad(N=5).
 }
$$
This holds under the same corank bounds and the independent-cofactor hypothesis, in particular for general five-variable linear matrices.

For $d=6$ it gives $225+35=260$, as opposed to 225 for six variables.

One can continue to $N=4$. There is then one further contributing piece $p=4,a=b=2$, of dimension $\binom d2^2$ and total degree $-1$. The exceptional $p=d+2$ term has dimension $\binom{d+1}{3}$ and total degree $-2$. All negative-degree cohomology must cancel, giving
$$
\dim K_\Delta=
 2\binom d2^2-\binom{d+1}{3}.
$$
For a general four-variable sextic this is exactly 415. Thus the lower bound in the existing example is attained generically, and the six-variable threshold is optimal.

## 6. Rank openness and scope

The matrix-family openness assertion is correct. On the open of height-four presentations, cofactor independence identifies $U$ with a rank-$d^2$ vector bundle. For nonzero $\Delta$, its degree-$(2d-2)$ multiples form a constant-rank subbundle. The defining quadratic map is consequently a bundle map, so kernel dimension is upper semicontinuous.

On the determinant-presentation locus, Jacobi always gives $\dim K_\Delta\ge M$. Equality is therefore a genuine open condition there, and §4 proves it contains the general matrix.

For **arbitrary horizontal lifts before determinantal recognition**, equality with a prescribed rank is generally a locally closed condition unless one has also proved the same lower bound throughout that entire space. That extra bound is unnecessary. The clean formulation is to take the intrinsic open condition
$$
\boxed{\dim K_\Delta\le M.}
$$
Reject immediately if the inequality is strict, since no determinant presentation can then exist. On equality run the Lie-algebra reconstruction and final polynomial checks. Inputs with larger kernels lie outside this particular recognition method.

This gives the desired rank-open algorithm without making any unstated claim that every GN-shaped horizontal lift already has the minimum number of Segre relations.

**Bottom line:** no substantive failure of the cofactor recovery theorem or generic Koszul proof. The six-variable case is correct precisely because the exceptional cohomology lands in total degree zero. Five variables genuinely fail, with the exact excess above. The scheme-theoretic clarification and the intrinsic-open inequality remove the two main opportunities for overstatement.
