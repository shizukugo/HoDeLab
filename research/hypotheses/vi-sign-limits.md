# Finite unions, ambient interpolation and signed-root transfers

Independent review of M73a and additional calculations by SignChow. The group-positive computation is in M82. The irreducibility, all-smooth joint multiplication and ordinary homogeneous interpolation arguments are stated separately from the candidate general ACM extension and the signed-root holomorphic calculation. The latter require their own hypotheses; see the review register.

## 1. Review of M73a

I found no defect in the main exact-span assertion of `research/proofs/vi-log-span.md`.

The essential points check out:

* The fixed homology image of $E$ is contained in the monodromy invariants by the constant inclusion $E\times T\subset\mathcal X_T$. The converse is precisely the resolved-incidence argument in V5.1, including for a singular or nonreduced $M$.
* The moving space is absolutely irreducible. Generation by the orbit of a tangential vanishing cycle and Picard–Lefschetz prove the complex version directly, not just rational irreducibility. The relevant source is [Di Gennaro–Franco, Theorem 3.1 and Corollary 3.7](https://arxiv.org/html/0803.1627v2#S3).
* The transported holomorphic span and the Taylor span coincide by analytically continuing their annihilating functionals. A numerator fixed in the original polynomial coordinates gives the required expansion; polarization supplies all $S_{r_j}$.
* When $j>N$, write the free numerator as $\sum F_i A_i$. After one reduction each summand has either $M^j\partial_iA_i$ or $jM^{j-1}M_iA_i$. Both have the requisite factor $M^{j-1}$ and free degree $r_{j-1}$. Thus the indicated cutoff really is sufficient.
* Since $W=V_{\mathbf C}$ comes from a rational local system, $eW$ is conjugation stable for a real operator. Its inclusion in $F^3$ forces zero. Self-adjointness converts this into support of the image.

The proposed Fermat counterexample also checks out. In particular its order-two failure is a failure of the **pole-two marking test**, not a claim that the displayed pole-four period is literally the $j=2$ coefficient of a simple-pole expansion. The distinction does not affect the counterexample: the hyperplane components already show that the primitive supported image vanishes. The two middle Fermat characters are distinct and their sum is rational under the cyclotomic action.

A minor convention worth retaining: for a general linear group preserving the equation only up to scalar, replace the numerator action by the determinant twist **and the inverse $k$-th power of the equation scalar at pole $k$**. Under the stated hypothesis of fixing the polynomial itself the present convention is correct.

## 2. Exact extensions of the finite support test

### 2.1. Arbitrarily many generators, of different degrees

Let $M_i\in S_{a_i}$, $0<a_i<d$, and
$$
Z=X\cap\bigcap_i V(M_i),\qquad
 b_i=d-a_i,\qquad b_*=\min_i b_i.
$$
Define
$$
W_{\mathcal M}=
 \sum_{|\nu|\le \lfloor(5d-6)/b_*\rfloor}
 \operatorname{Res}
 \frac{\prod_i M_i^{\nu_i}\,
 S_{d-6+\sum_i\nu_i b_i}\Omega}
 {F^{|\nu|+1}}.                                           \tag{1}
$$
Then in primitive cohomology
$$
W_{\mathcal M}^{\perp}
 =\operatorname{pr}_{\rm prim}\operatorname{PD}
   \operatorname{im}\bigl(H_4(Z)\to H_4(X)\bigr).          \tag{2}
$$

The primitive **projection** matters: if $Z$ has dimension two or smaller, the ambient square need not itself be supported there.

Use the family $F+\sum M_i S_{b_i}$. The open-image hypothesis of V5.20 holds, since a nonzero Veronese block recovers the original point. The contracted model need not have isolated singularities; that is why this extension uses the Radon argument of `v-radon.md`, not an unverified application of the isolated-singularity theorem. On the common open, the moving quotient is absolutely irreducible by the simple nonconstant intersection-complex transform; the supported part and ambient line are fixed. The rest of the M73a proof works verbatim, with mixed Taylor coefficients. Above the bound in (1), the free degree exceeds the Jacobian socle. In the divergence, a derivative spends at most one of the factors $M_i$, giving an earlier mixed term.

This gives a finite projector test for support on an actual low-degree **base scheme**, as opposed to a single divisor. When the base has dimension at most two it recovers the span of its surface components modulo ambient.

### 2.2. The maximal space supported on arbitrary unions of low divisors

There is a different exact extension that does not require any simultaneous mixed vanishing.

For a nonempty collection of low equations $\mathscr M$, set
$$
W_{\rm common}=\bigcap_{M\in\mathscr M}W(M),\qquad
 B_{\rm low}=W_{\rm common}^{\perp}.
$$
Then
$$
B_{\rm low}=\sum_{M\in\mathscr M}W(M)^\perp.
$$
This is precisely the largest primitive rational Hodge substructure supported on some finite union of the indicated divisors. The resolution-image theorem ensures that the homology image from a union is the sum of the component images.

One can take $\mathscr M=\bigcup_{a=1}^{d-1}\mathbf P(S_a)$. In that case the whole construction is a finite algebraic linear-algebra problem, even though the indexing set is infinite:

1. Compute the M73a residue matrix as a polynomial matrix in the coefficients of $M$, using fixed Griffiths reduction splittings at $F$.
2. Starting with the full primitive de Rham space $U$, ask whether there is an $M$ with $U\not\subseteq W(M)$. This is constructible by the rank conditions for the matrix and the matrix augmented by a basis of $U$.
3. If so, replace $U$ by $U\cap W(M)$. Its dimension decreases strictly.
4. Stop when no further witness exists.

At most the primitive Betti number many strict decreases occur. The resulting $U$ is $W_{\rm common}$; the chosen equations supply an actual finite union. A crude sufficient total twist is $(d-1)\dim H^4_{\rm prim}$.

This applies to projectors not presented by a group algebra. Given an exact de Rham matrix for a real operator $e$, support of its image is equivalent to $e^\dagger W=0$, with the transpose taken for the intersection pairing. Conversely one can construct the orthogonal **Hodge-theoretic** projector onto the computed supported space by linear algebra. This does not prove that this new projector is a Chow correspondence.

## 4. An obstruction on the general sign family: no low supported primitive space at all

There are two levels of obstruction.

### 4.1. No single low equation supports the whole sign projector on any smooth member

Let $A=H^4_{\rm prim}(X)^-$ for an arbitrary smooth even sextic with two negative and four positive variables. Put $R=S/J(F)$.

The joint product map
$$
R_6\longrightarrow\operatorname{Hom}(R_6^-,R_{12})
$$
is injective **on every smooth member**, without a Fermat openness restriction.

Indeed $S_6^-S_{12}$ contains every degree-18 monomial having positive degree in both blocks: select an odd first-block degree $1,3$ or 5 in its degree-six factor. The remaining pure-block monomials also vanish modulo this span and $J$: the pure binary restriction is a smooth binary sextic and the pure four-variable restriction a smooth sextic surface, with Jacobian socles 8 and 16 respectively. In degree 18 both pure rings vanish. Lift their relations and discard the mixed terms already accounted for. Thus $R_6^-R_{12}=R_{18}$, and perfect pairing proves injectivity.

If $A$ were supported on $V(M)$, $\deg M=a<6$, its transports along $F+MS_{6-a}$ would stay of the same types. Differentiating $A^{3,1}$ and using joint injectivity forces $MS_{6-a}\subset J_6$, hence $M\in J_a$ by perfect pairing. Only $a=5,\ M=\partial_vF$ remains.

For this possibility compare $F+tM\ell$ with the coordinate deformation $F(x+tv\ell)$. Both preserve the transported types, and their first derivatives agree. The difference at order two gives
$$
(\partial_v^2 F)\ell^2\in J_6
$$
by the same joint injectivity. Polarization and perfect pairing imply $\partial_v^2 F\in J_4=0$. A homogeneous sextic linear in one coordinate is singular at that coordinate point. This contradiction rules out the last possibility.

### 4.2. On a dense open there is no nonzero primitive supported image from any section of degree below six

For this stronger conclusion use the finite-type incidence of pairs $(F,M)$ in the invariant equation space and all low equation spaces. Its supported-image spaces are flat on a finite stratification: one can either stratify the family of supports topologically, or use (1) and constant-rank loci, together with the rationality and continuity of the resulting subspaces in the flat Grassmannian. After deleting nondominating image closures, a nonzero supported image would give a local polarized subvariation along the sign family.

Such a subvariation has no top forms; hence it is orthogonal to the plus variation, which is generated by the volume and its first two invariant derivatives. The multiplication equalities here are $V^+V^+=W^+$ and $V^+V^-=W^-$. Consequently it lies inside $A$.

The scalar-commutant argument of `vi-variation.md` adapts to the two-versus-four sign, with one small difference from the three-versus-three calculation. For a polarized projector on $A$, its map $T:R_6^-\to R_6^-$ satisfies
$$
T(p)q=pT(q)
$$
by the even multiplication pairing. At Fermat use capped monomials. To eliminate an off-diagonal coefficient $T_{n,m}$, choose a coordinate $i$ with $m_i>n_i$, and an odd monomial $q$ fitting the capacities of $n$ with $q_i<m_i-n_i$. For a positive-block coordinate take first-block degree one and positive-block degree five avoiding $i$. The other three positive coordinates have capacity at least $12-5=7$. For a negative-block coordinate use degree one in the other negative coordinate if it has capacity.

The sole exceptional pattern is a map from first-block exponents $(2,3)$ to $(1,4)$, or its swap, with the same positive-block factor of degree one. Multiply by an odd monomial of first-block degree one in the first coordinate and positive-block degree five fitting the capacities. The other side of the relation would require an off-diagonal term on a first-block-degree-one input, which has already been excluded. Thus these last coefficients vanish too.

The diagonal entries are equal: any two monomials have a common surviving multiplier of block degrees $(1,5)$ unless they fill opposite negative coordinates, in which case use a third monomial filling neither. The positive-block capacity against two inputs is at least $16-5-5=6$. This proves scalarity, an open condition. Differentiation and the product span then force any nonzero such subvariation to contain all of $A$.

That contradicts §4.1. The result is a single dense equation open excluding every low equation, not just a separately chosen open for each $M$. In particular even the cumulative low-support projector of §2.2 is zero there. This open can be imposed before the M58 marking submersion.

## 5. A stronger ambient-substitution obstruction, without Hessian independence

There is a useful improvement to V5.12. It explains why merely adding degrees of freedom to a finite homogeneous substitution does not resolve this sign problem.

Let $\phi:\mathbf P^5\to\mathbf P^5$ be given by six degree-$k$ forms, and suppose $Y=V(F(\phi))$ is smooth. Let $B$ be either:

* the full sign-negative summand of a smooth even sextic $X$, or
* one rational primitive Hodge marking $\alpha$ with $I_5=J_5$.

Then **no equation $g$ of degree $a<6k$ supports $\phi^*B$ on $Y$**. This conclusion uses all orders of geometric persistence, but needs neither the Hessian-independence hypothesis nor a separate assumption $I_4=0$.

The key is to interpolate entire composition jets.

For a single Hodge vector use the pole-two period tests as in V5.13. For the full sign summand use the $(3,1)$ vectors against pole-three tests; their pairings vanish by type. The common downstairs annihilator in degrees below six is exactly $J$, in the first case by the joint product proof of §4.1 and in the second by apolarity. The trace-dual basis argument of V5.13 consequently says that the corresponding upstairs annihilator in degrees below $6k$ is
$$
(F_1(\phi),\ldots,F_6(\phi)).
$$

Suppose $g$ supported the pullback. Put $b=6k-a>0$. All the relevant vectors persist along
$$
F(\phi)+t g u,\qquad u\in S'_b.
$$
They also persist along all actual composition families $F(\psi_t)$, by pullback from the fixed $X$.

Inductively construct six weighted polynomials
$$
\psi(y,w)=\phi(y)+\sum_{j\ge1}P_j(y)w^j,
 \qquad \deg P_j=k-jb,\quad\deg w=b,
$$
such that
$$
F(\psi(y,w))=F(\phi(y))+wg(y).                         \tag{6}
$$

At the first step the period tests give $g=\sum_i F_i(\phi)P_{1,i}$. Suppose the identity holds through order $j-1$ in $w$. Substitute $w=tu$. The two actual persistent families agree through that order. Their first discrepancy is
$$
t^j g_j(y)u^j,\qquad \deg g_j=6k-jb.
$$
Subtract their Taylor period equations at this first different coefficient. All lower terms cancel, leaving precisely the ordinary first differential applied to $g_j u^j$. Polarize in $u$ and multiply by all free test numerators. This places $g_j$ in the upstairs common annihilator. As its degree is below $6k$, express it as $\sum_i F_i(\phi)P_{j,i}$, and correct the composition. If $k-jb<0$, the required coefficient is already zero. The weighted polynomial expansion terminates, proving (6).

Now substitute
$$
w=-F(\phi(y))/g(y).
$$
Equation (6) gives a rational map $\mathbf P^5\dashrightarrow X$. It agrees with $\phi$ on the dense open of $Y$ where $g\ne0$. Hence it dominates $X$. This contradicts the nonzero holomorphic four-form on $X$.

The argument is strictly stronger than using the second coefficient to get the Hessian obstruction: it integrates a hypothetical low support into a forbidden rational domination.

### More general ambient spaces

The same argument extends to a smooth projective fivefold $Z$ with a very ample $L$, a finite map $\phi:Z\to\mathbf P^5$ given by sections of $L^k$, and
$$
H^i(Z,L^j)=0\quad(1\le i\le4,\ j\in\mathbf Z).
$$
This includes smooth projective complete intersections in their usual embeddings and other arithmetically Cohen–Macaulay sources. In particular $H^{4,0}(Z)=0$.

The section ring is free over the homogeneous polynomial parameter ring supplied by $\phi$, and its canonical module is the trace-dual module with the usual canonical shift. This replaces the polynomial trace pairing of V5.13. The required free canonical numerator multiplication follows from Castelnuovo–Mumford regularity: $\omega_Z$ is 6-regular by Kodaira vanishing, so the products by the $L$-sections are onto at the degrees used in the Taylor comparison. Low divisor sections on $Y=\phi^{-1}X$ lift to $Z$ by the hypersurface sequence. The interpolation gives a dominant rational map $Z\dashrightarrow X$, again impossible by holomorphic forms.

This excludes low support of the entire pullback. It does **not** exclude a partial supported subspace upstairs whose pushforward projects nontrivially onto $A$, nor supports in higher degrees.

## 6. The natural signed-root transfer on a general even sextic has its own obstruction

I also investigated abandoning low supports and replacing M64's biquadratic field by the natural signed cubic splitting field of a general sign equation.

Over $B_0=\mathbf P^1_x\times\mathbf P^3_y$, the equation in the squared reciprocal scale is
$$
f t^3+b t^2+c t+g=0.
$$
Adjoining the three signed square roots of its roots gives generically the signed permutation group
$$
G=(\mathbf Z/2)^3\rtimes S_3.
$$
The cubic has transitive monodromy, a general simple double-root discriminant gives a transposition, and a simple zero root over $g=0$ flips one square root independently. These give the full signed group on the general open.

The negative cohomology of the original six-sheeted cover lies in the natural three-dimensional signed representation $V$. A potential transfer would use intermediate quotients of the Galois closure whose averaging operators act nontrivially on $V$ but whose smooth models have no holomorphic top forms.

There is an obstruction: **every subgroup $H\subset G$ with $V^H\ne0$ has a quotient with nonzero holomorphic top forms**, for general input.

Here is the calculation.

Let $Q$ be the cubic-root fourfold, the swap quotient after resolving the indeterminacy of the direction map. In the projective bundle of lines
$$
\mathbf P_{B_0}\bigl(\mathcal O(-2,0)\oplus\mathcal O(0,-2)\bigr)
$$
write $\xi$ for the relative hyperplane class. The cubic has class $3\xi$, and
$$
K_Q=\xi-2H_y.
$$
In particular it has a nonzero four-form, coming also from the volume on $X$. Since $B_0$ has no four-form, the standard two-dimensional representation of the unsigned $S_3$ occurs among the holomorphic top forms of a smooth Galois model.

There is a second representation of top forms. Over a chosen root $t_1$, adjoin the square root of the product $t_2t_3$ of the other two. Its branch on $Q$ consists of the residual components of $g=0$ and $f=0$, after removing the divisors of the chosen zero and infinite root. Those removed divisors have classes $\xi-2H_x,\xi-2H_y$. Thus the residual double-cover line bundle has class
$$
L=4H_x+4H_y-\xi,\qquad K_Q+L=4H_x+2H_y .
$$
For general coefficients the two residual branch divisors are smooth transverse: on the finite root chart use the factorization
$F=t(ft^2+bt+c)+g$, and on the other chart its reciprocal. The free coefficients give transversality over $f=g=0$, including where the remaining linear equation has a base point. The resulting double cover has ordinary crossing double-cover singularities with canonical resolutions. Its negative top forms include the pullbacks of the $5\cdot10=50$ sections of $\mathcal O_{B_0}(4,2)$. They realize the three-dimensional signed **pair** representation $V'$ with basis indexed by the products of two signed roots.

Now let $H$ fix a nonzero vector $v$ in $V$. If its unsigned permutation image is not transitive, the standard unsigned representation has $H$-invariants. If it is transitive, all three coordinates of $v$ have equal nonzero square. After a sign conjugation $H\subset S_3$, and the pair-sum vector in $V'$ is $H$-invariant. In either case a nonzero top form survives on the intermediate quotient. Invariant top forms on a smooth finite-group model descend to its smooth quotient model, by the standard local quotient extension or ramification argument.

Consequently there is no analogue of the M64 proof obtained merely by taking more intermediate quotients of this signed cubic splitting field with vanishing top forms, in particular no such rationally connected quotient. The ordinary cube-vertex resolvent, for example, necessarily carries top forms from $V'$.

This obstruction is specific to the signed-root transfer. It does not exclude applying an independent geometric support construction to a nontrivial character on one of those intermediate covers.
