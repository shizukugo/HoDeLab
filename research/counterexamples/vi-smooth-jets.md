# S8 · Two failed shortcuts even on smooth marked period schemes

These are rational algebraic markings on smooth hypersurfaces. They are counterexamples to two intermediate assertions only. The first is due to the independent audit by MultiDiagnostic, the second to DepthCheck.

## 1. Smoothness does not upgrade three slots to a full cube

Use [M43's nonreduced realization](../proofs/vi-paired-open.md) with $n=2$, $c\ge4$, $d=2c$, $e=d-2$, $B=\mathbf C[x_1,\ldots,x_4]/(x_i^c)$, $L=yz$, $D=y^e+z^e+\epsilon(\sum x_i)^e$, marking the primitive difference. The CI pair ideals are $I_y=(r,y,zD)$ and $I_z=(r,z,yD)$ with $r=(x_i^c)$; $s=3e$. M43 proves smoothness of the period equations, hence $\mu(I_d I_d I_{s-d})=0$. Nevertheless
$$ \mu((I^3)_{s+d})\ne0. $$

The socle of $B$ is $2e$. Let $\tau(\cdot)=\lambda_y(D\,\cdot)=-\lambda_z(D\,\cdot)$ denote its trace. The kernel of $D:B_e\to B_{2e}$ is a hyperplane: $D$ is nonzero there as a degree-$e$ element and the middle pairing is perfect. The space $B_e$ has dimension at least three (take distinct monomials of exponent $c-1$ on two coordinates). This hyperplane cannot be totally isotropic, since its dimension exceeds half the dimension of the nondegenerate space. Choose lifts $h,h'$ of elements of that kernel with $\tau(hh')\ne0$. Set $V_h=(z^e-y^e)h$, and similarly $V_{h'}$. Modulo $(r,y)$, $V_h\equiv D h$, while modulo $(r,z)$, $V_h\equiv-D h$; use $\epsilon(\sum x_i)^e h\in(r)$. Thus $V_h\in I_{2e}$ by the two opposite traces and the difference marking. The same holds for $V_{h'}$.

Now $yz\in I_2$ and $2+4e=s+d$. For the first CI, modulo $(r,y)$, $z V_hV_{h'}\equiv(zD)Dhh'$. In the next-pole functional paired with $y$, all discarded terms vanish by the nonpartner identities of [PS3](../proofs/iv-period-square.md), and the $zD$ term pairs to $\lambda_y(Dhh')/3$. For the second CI interchange $y,z$; the two minus signs on the $V$'s cancel. Hence
$$ 3\mu(yz V_h V_{h'})=2\tau(hh')\ne0. $$
Here the high factors have degree $2e>d$ and cannot both fit the usual three slots. This is precisely why M40–41 use the stated low-degree generators and do not silently apply the full-cube [PS4](../proofs/iv-conormal.md) test.

## 2. Depth through $a$ need not exclude a generator in degree $s-a+1$

Let $n\ge2$, $d\ge2n+2$, $2\le a<d/2$, coordinates $x_1,\ldots,x_n,y_1,\ldots,y_{n+1},z$ on $\mathbf P^{2n+1}$. Take the disjoint varieties $P=V(y)$ and $Q=V(x,q(y,z))$, with $q$ a smooth degree-$a$ hypersurface in the indicated projective space and $q(0,z)=z^a$. Their linear spans meet at the point outside $Q$. Take a general smooth degree-$d$ hypersurface containing them. To see existence, products of the defining generators of $P$ and $Q$, times complementary forms, have no base off the union and generate its conormal there along each smooth component, since some opposite generator is nonzero. The $n+1$ independent normal conditions for singularity exceed the component dimension $n$. Incidence and Bertini give smoothness.

Mark the sum of the two primitive CI classes. Let $K_P,K_Q$ be their individual period ideals as in PS3. Since the paired partners have degrees at least $d-a>a$, the common quotient is $S/(K_P+K_Q)=\mathbf C[z]/(z^a)$. The exact sequence into $S/K_P\oplus S/K_Q$ with this cokernel and the two perfect pairings prove
$$ I_j=(K_P\cap K_Q)_j\quad (j\le s-a),\qquad \dim I_{s-a+1}/(K_P\cap K_Q)_{s-a+1}=1. $$
Indeed the diagonal image in complementary degree is the full direct sum in the first case, and has codimension one in the second. At degree $s-a+1$ the diagonal image itself is still the full direct sum. The extra class is a genuine minimal generator. The degree-$a$ truncation ideal is $(x)(y)$: modulo the mixed products the equation $q$ has a nonzero $z^a$ coefficient, so cannot contribute in the intersection in these degrees. The union-of-linear-spans exact sequence with quotient $\mathbf C[z]$ gives depth two. At $a=2$ this is even the first annihilator degree.

The individual period germs are smooth by PS3. Their tangent spaces sum to $S_d$ since $(K_P+K_Q)_d=S_d$. Their transverse intersection lies in the sum locus, whose tangent is the intersection since $d\le s-a$. The smooth-envelope argument proves equality of schemes locally. The condition on the spans and their disjoint subvarieties is open in these moving CI presentations. Thus the failure occurs even at smooth marked germs. It does not contradict [M44](../proofs/vi-negative.md): non-generation at $s-a+1$ need not persist past the socle, and the corrected depth test uses the truncation through $a+1$.