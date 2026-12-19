# M97-I · Audit and complete transverse recognition proposal

**Scope after [independent audit](phase6-inverse-audit.md).** Use the standing range $d\ge6$ for the general-degree argument. For a nonzero sextic marking finite recognition includes all the exceptional cases below. Generic degree-one recovery **excludes the single-cone format $(1,5)$**: every transverse line through that cone vertex carries the same transfer. The zero class needs no test. The audit supplies the shorter Laurent contradiction and a uniform finite list bound; it does not bound the degree of a cycle realizing a class on a recovered surface.

FiveFano. The verified rank and interpolation checks concern [the inverse theorem](../proofs/vi-joint-inverse.md). The all-transverse nonpurity assertion is a separate proposed improvement.

**M97-I passes the audit.** I get a stronger inverse theorem: for a sextic, arbitrary sums of ordinary cylinder contributions belonging to **one unknown transverse projection** admit a finite intrinsic recognition test, including nongeneric markings. No reflection, critical-value format, parity, or restricted-catalecticant hypothesis is required for this broader test.

## 1. Audit

The Grassmannian tangent and isolated-component Bézout arguments are valid. The no-line argument is also correct: on a noncoordinate line choose three nonzero coordinate restrictions $u,v,\ell$ with $v,\ell$ independent. The five capped octics $u^4v^j\ell^{4-j}$ are independent. The coordinate lines are finitely many separate conditions.

The rank converse works. In particular:

- The two cubics $uK_u,vK_v$ restricted to the smooth conic $K_b=0$ have gcd exactly the three reduced triangle vertices. Their residual binary cubics have no syzygy with quadratic coefficients, giving $\dim C_4=3$.
- The column calculation indeed gives $q_3(K_u|_{b=0})=b(ae-db)/e$; the $K_v$ counterpart handles $d\ne0$.
- Once the weighted-degree-four residual vanishes, condition (2) legitimately removes the residual binary sextics. The predicted contractions belong to the tested image by the dual quartic construction, without assuming the surface Jacobian conditions.
- The Fermat generic-rank estimate is correct: multiplication by a nonzero quadratic on $A_4$ has rank at least $35-4=31$ in the capped ring. The leading-monomial argument preserves independence.

One wording qualification: for an arbitrary supplied equation, the complementary-coordinate correction has **at most** one solution. Test consistency of the base-degree-one equations before proceeding.

## 2. An exact simultaneous-cylinder criterion in every degree

Let $c=d-2$, $A\subset S_1$ the candidate base four-space, and recover the splitting surfaces $D$ of that projection by the triangular coefficient solves of M88. For each finest partition write
$$
K_D=\left(\prod_{j\ne i}L_{D,j}\right)_i.
$$
Form the single ideal
$$
\boxed{K^\sharp=\bigcap_D\big(K_D+(A)^{2c+1}\big).}
$$

For a primitive rational Hodge marking with middle functional $\Lambda$,
$$
\boxed{\Lambda(K^\sharp_{3c})=0}
$$
is **necessary and sufficient** for membership in the sum of all component-cylinder images of this projection.

Indeed dualizing the intersection gives a decomposition
$$
\Lambda=\sum_{D,i}\eta_{D,i}\rho_{D,i},
$$
where the $\rho_{D,i}$ are independent relative top maps on each partition, and initially $\eta_{D,i}$ are arbitrary base degree-$2c$ functionals. This uses the M81 free-module and truncation calculation, not a proposed surface class.

The binary top restrictions of the $\rho_{D,i}$ are independent **across partitions**: interpolation identifies them with the block-indicator spaces modulo constants, which are mutually orthogonal by M88. Choose binary degree-$c$ test forms dual to all these restrictions simultaneously. Testing $F_{x_j}$ against each of them times $A_{d-3}$ gives
$$
\eta_{D,i}(G_{D,x_j} A_{d-3})=0.
$$
Here $F_{x_j}-G_{D,x_j}\in K_D$. Thus every coefficient is automatically a legitimate surface middle functional. M75 and the rational orthogonal projectors of M92 finish the reconstruction.

The placement of the truncation **inside** the intersection matters. One should not silently replace this ideal by $(\bigcap_D K_D)+(A)^{2c+1}$.

## 3. New universal non-purity lemma for sextic joint splittings

For **every** genuine two-surface transverse sextic splitting, the full binary socle span avoids the quartic Veronese. In particular this does not require the particular M97 conic family.

M88 leaves only partitions $(3,3)$ against $(2,4)$ or $(2,2,2)$. In the first case, additive grid functions are constant on the cells, two of which have size two. An evaluation at a nonroot corresponds under interpolation to the distinct weights $1/(t-r_i)$; after putting the evaluation at infinity these are the roots $r_i$ themselves. A root evaluation would be a singleton indicator, impossible on an additive grid.

For the full $3\times2$ grid the singleton argument still applies. A nonroot evaluation would, after a binary projectivity and affine normalization, make the paired roots
$$
r_i,\quad r_i+1,\qquad
 \prod_i(T-r_i)=T^3+pT+q.
$$
I claim this is incompatible with the polynomial splitting identity.

Fix a general base point. Normalize the conics and cubics so that
$$
A_i=X_iY_i+C_i,\quad X_i=y-r_i z+\alpha_i,\quad
 Y_i=y-(r_i+1)z+\beta_i,\qquad
 \prod A_i-PQ=\text{nonzero constant}.
$$
Each $C_i\ne0$: otherwise on one linear component the opposite cubic has a nonzero leading term, contradicting constancy of the product. Comparing degrees five and four gives
$$
P=\prod X_i+L(y,z)+P_0,\qquad
 Q=\prod Y_i+M(y,z)+Q_0,
$$
$$
L(r_i,1)=-C_i m_i,\qquad
 M(T,1)=-L(T-1,1),\qquad m_i=3r_i^2+p.
$$
Here $L,M$ are linear.

Translate the affine plane so that $\alpha_i=a r_i^2$, and interpolate $\beta_i=b r_i^2+D r_i+E$. Put $T_i=\beta_i-\alpha_i$. On $A_i$, substitute $Y_i=-C_i/X_i$. Since $PQ$ is a nonzero constant there, $P$ is a Laurent monomial proportional to $X_i^3$, and $Q$ similarly to $Y_i^3$.

For $j\ne i$, set
$$
u_{ij}=\alpha_j-\alpha_i+(r_i-r_j)T_i,\quad
 v_{ij}=\beta_j-\beta_i+(r_i-r_j)T_i.
$$
Vanishing of the square coefficients in these Laurent expansions gives
$$
(3r_i+2m_i)T_i=a(3r_i^2+2p+m_i r_i),
$$
$$
(3r_i-2m_i)(T_i-D)=b(3r_i^2+2p-m_i r_i).
$$
Reduce the two identities modulo $r^3+pr+q$, writing $J=b-a$. The quadratic and linear coefficients yield
$$
D=(a+b)/4=4qJ,\quad 6E=3D+8pJ,\quad
 (8p+3)J=0.
$$

The sum of the two linear Laurent-coefficient equations gives, for the remaining indices $j,k$,
$$
u_{ij}u_{ik}+v_{ij}v_{ik}=2L(r_i,1).
 \tag{*}
$$
If $J=0$, all translations vanish, and (*) contradicts $C_i\ne0$.

Otherwise $p=-3/8$. Put $d_0=4q$; then
$$
a/J=2d_0-\tfrac12,\quad b/J=2d_0+\tfrac12,\quad
 D/J=d_0,\quad E/J=(d_0-1)/2.
$$
Substituting into the left side of (*) and reducing modulo the root cubic gives
$$
J^2(8d_0^2-1)
 \left(-\frac38 r_i^2-\frac94 q r_i+\frac{15}{128}\right).
$$
The right side of (*) is linear in $r_i$. The three roots are distinct, hence $8d_0^2=1$. But then
$$
-4p^3-27q^2=0,
$$
contradicting distinctness. This proves the lemma.

## 4. Finite recognition with no prior line, including exceptional markings

Compute the Grassmann locus in M97-I §1. At any genuine joint projection the leading tensor is nonzero by independence of the binary socles and injectivity of the surface middle pairing. By §3 its values avoid pure powers except at zero. Thus the true projection is an isolated reduced point. There are at most $9^8$ such candidates.

This also handles arbitrary **single-partition** markings except the following elementary exceptions. For a partition with fewer than six blocks, its indicator space is a proper linear subspace of the quartic dual. If every value of the leading tensor is pure, irreducibility of the image and nondegeneracy of the Veronese force a fixed pure-power direction. Interpolation shows this must be a singleton block. The whole marking then belongs to that one linear cylinder.

Every singleton block gives a hyperplane cone section with vertex $p\in X$. Such vertices are finite: the second fundamental form vanishes there, hence so does the differential of the Gauss map. The Gauss map is finite since its pullback of $\mathcal O(1)$ is ample; its zero-differential locus cannot contain a curve in characteristic zero. Recover these points by polynomial equations, retaining the actual cone sections.

For each such $p$, choose any transverse line through it not contained in its tangent hyperplane. The cone transfer is unchanged, since its surface projection is intrinsically from $p$. The only remaining partition has all six blocks singleton, and its line is determined by any two of these finitely many vertices.

Consequently the following finite list suffices:

1. the isolated reduced Grassmann candidates;
2. one transverse line through each recovered cone vertex;
3. all transverse lines joining two recovered cone vertices.

Apply §2 to each candidate. This decides exactly whether the marking is a simultaneous ordinary cylinder sum for **some single transverse projection**, and constructs rational surface lifts on success.

Finally the generic degree-one argument extends beyond M97. For any fixed realizable splitting data vary the common additive base sextic, sending all the source surface systems toward the Fermat system by scaling. For $r\le5$ independent source coefficients the stacked surface period derivative is generically surjective: a nonzero quadratic times the capped $R_6$ has rank at least $52$, exceeding $10r-1\le49$. The same Fermat line count gives generic uniqueness; when pure directions are present one excludes a line whose entire leading image lies in a single pure direction, by the same incidence count. Real and rational selection follows by the marked-incidence submersion argument of M97.

The finite theorem concerns a **common** unknown projection. Arbitrary signed sums across unrelated lines still require the M92 simultaneous extraction argument.
