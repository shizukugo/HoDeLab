# VII.8, §§3–4 and dependencies — independent referee report

**Verdict: passes.** I find no obstruction to rank 407, the reduced 19-dimensional germ for the transported marking, or local analytic density with unbounded primitive integral squares. The central real isometry is a rank test, not a rational Hodge claim at Fermat. No manuscript edits. Below are independent calculations and two optional simplifications.

## Residues, sign and dimensions

[Voisin, (3)–(5), Theorem 0.4](https://arxiv.org/html/2004.09310v1#S0.Thmtheo4) gives Griffiths' graded residue and multiplication formulas. For a degree-six hypersurface in projective $n$-space the numerator in pole $q+1$ has degree $6(q+1)-n-1$. Differentiating a fixed numerator gives $-(q+1)b$ times that numerator in the next pole for equation variation $b$. For $Y_f$ the volume contributes one deck character, hence the factor $u^{k-1}$ and ternary degree $3-k+6q$; for the curve the degrees are $3,9$. The character-three top derivative is the isomorphism $R_6\to V^{1,1}$ modulo choice of top generator. If $\omega$ is a local top lift, then $Q(\omega_b,\omega_c)=-Q(\omega,\omega_{bc})$ by differentiating isotropy. The second derivative in the extreme graded piece is twice the product in $u^2R_{12}$. Since the extreme lines pair perfectly, $Q(\omega_b,\omega_c)=\kappa[bc]$ with one $\kappa\ne0$, where brackets take the $x_0^4x_1^4x_2^4$ coefficient. Passing from the cyclic cover to the double plane only rescales the pairing.

On $X$, $r^*\Omega=\zeta_6^3\Omega=-\Omega$. A monomial of $y$-degree $j$ in any pole has character $j+3$ modulo six, not $j$. With $r^*\gamma=-\gamma$, cup invariance therefore requires $j=0,6,12$ for the degree-twelve period functional. I independently enumerated the exponent triples with entries $0,\ldots,4$. Ternary counts are $(1,3,6,10,15,18,19,18,15,10,6,3,1)$; the split degree-six summands have sizes $(19,54,90,100,90,54,19)$. Combining the two ternary counts by the above character gives the primitive table:

|piece / character|0|1|2|3|4|5|
|---|---:|---:|---:|---:|---:|---:|
|4,0 or 0,4|0|0|0|1|0|0|
|3,1 or 1,3|100|90|54|38|54|90|
|2,2|200|261|333|363|333|261|
|total|400|441|441|441|441|441|

## Cup scaling and the actual differential

Write $d:Y_f\times Y_g\to S_f\times S_g$ and $\Phi=(d^*)^{-1}p_*m^*$ on $P_3$. The exceptional classes are rotation-trivial, so $m^*x=p^*d^*\Phi x$. The degrees give $6Q_X(x,y)=9(Q_f\otimes Q_g)(\Phi x,\Phi y)$; no Koszul minus occurs in degrees two and two. Normalize $\Phi\gamma=T_A$ where $(Q_f\otimes Q_g)(T_A,u\otimes v)=Q_g(Au,v)$.

On a full 426-dimensional coordinate slice take $P=Q_X(\gamma,\omega_X)$ with flat $\gamma$ and $\omega_X=\operatorname{Res}(\Omega/F)$. The equations are **$P$ and its 426 first partials**, since $\omega_X,\nabla_i\omega_X$ frame $F^3$ by the top derivative and $(F^3)^\perp=F^2$. Reality gives type $(2,2)$. At a Hodge point $dP=0$; the differential of this system is the Hessian, $2Q_X(\gamma,\operatorname{Res}(bb'\Omega/F^3))$, with any lower-pole terms killed. Thus it factors through a *single* functional on the degree-twelve Jacobian quotient. This also agrees with [Villaflor Loyola, §7, Proposition 6](https://arxiv.org/html/1812.03964v4#Thmprop6). It is not a test just on the split variation.

At the identical Fermat centers choose $A$ fixing the period plane pointwise and the same top normalization on both sides. Write $\Phi\omega_X=\mu\omega_f\otimes\omega_g$. On endpoint pairs the Hessian is exactly

$$-\tfrac32\mu\kappa[(Db-c)(Db'-c')],$$

where $(b,c),(b',c')$ are the two variations. Indeed the mixed term is $+\tfrac32\mu Q_g(A\omega_b,\omega_c)$; the pure terms follow by the isotropy identity above. Derivatives of $\mu$ multiply vanishing terms. This independently gives rank 19, kernel the graph tangent, and (2) with the correct direction of $D$. The mixed endpoint products span $R_6\otimes R_6$, so this fixes the functional on all products of that bidegree, not merely those arising from endpoints. Rotation forbids every other coupling involving non-endpoints. Thus the two paired blocks contribute twice their sizes, the middle block once: $19+108+180+100=407$.

## Exact witness and removal of extra packets

I reconstructed the reflections independently using BigInt, explicit exponent triples and their socle complements, and fraction-free Bareiss determinants on integer representatives reduced at the end, not the supplied elimination. Of 33 draws, 32 had nonzero norm. The resulting columns preserve the socle pairing and have determinant 1 modulo 1009. The block sizes and residues were $(54,244),(90,976),(100,372)$; the last block is symmetric. In the supplied implementation exponent sums cannot carry, the largest random-generator multiplication is below $2^{46}$, and dot products are bounded by $19\cdot1008^2$. The prime-local lifts of all accepted reflections are legitimate. This proves a complex special-orthogonal open, not a Betti rationality assertion.

The §2 argument works as written. For $k=1,2$ use $P_{-k}$ to get a map from character $k$ of the first surface to character $k$ of the second by cup duality; a rational nonzero packet cannot have just the opposite component. The Higgs equations use the same pole factors on both sides. The Lefschetz kernel has dimension $19-18=1$, is nonisotropic by Hodge–Riemann, and $L^6$ is injective in degrees through three. Finitely many open conditions intersect in complex $\mathrm{SO}_{19}$; via the scalar pairing above, the compact real stabilizer fixing the plane pointwise is Zariski dense there.

**Optional independent joint certificate.** The very same reflection matrix $D$ also proves the Higgs test without Lefschetz. Take $v_i=x_i^4x_{i+1}^2$ cyclically (zero-based columns $18,2,7$). For rows and columns $a,b$ the ten cubic monomials, I obtained

$$\det\big([ab\,Dv_i]\big)_{a,b}=846,952,617\pmod{1009}$$

respectively (for $D^{-1}$: $243,399,618$). Hence multiplication by each $Dv_i$ is injective $R_3\to R_9$ and also on $R_s$, $s=1,2$, by multiplying any putative kernel vector to degree three, where there are no relations. For each positive-degree basis monomial $a$ choose $x_i\mid a$; then $v_i a=0$. Equation (1) gives $(Dv_i)U(a)=0$, killing $U$, and the product span kills $W$. This is a cross-check, not a necessary change.

## Density, scheme and squares

A neighborhood of the real stabilizer in the identity component admits nearby graphs with both rank conditions by openness. Rational skew-adjoint matrices are dense in the real Lie algebra; Cayley near zero and products give density in that component, without imposing preservation of the central period. The incidence map is a real submersion since variation of $A$ alone covers the second period tangent. The preimage of any nonempty open in a sufficiently small product therefore contains an open rectangle in $(A,z)$; choose rational $A$ there, then a very general $z$ in its first-period patch. Proper analytic Hodge loci are removed by Baire on a connected patch: the projection is open for the Picard and endomorphism exclusions, and the other packets cannot be Hodge throughout by the Higgs test. Thus the density quantifiers are sound.

The full slice can contain the two split slices by adjoining the mixed capped directions at Fermat and retaining transversality nearby. The 36 affine Jacobian directions are independent since quintic partials form a regular sequence with no linear syzygies; in projective space there are 35 orbit directions. Restoring these via coordinate changes transports the marking locally. The 407 independent equations define a smooth 19-fold germ; the actual graph embeds in it with equal dimension, hence equals it by the inverse function theorem. Remaining equations vanish in its reduced local ring. This proves the scheme assertion before a finite stabilizer quotient. If tightening the headline, say “full sextic Hodge germ **of the transported marking**,” not the union over all possible markings.

The compact Hodge-metric argument is valid. Alternatively the above normalization gives $Q_X(\gamma_A,\gamma_A)=\tfrac32\operatorname{tr}(A^\dagger A)=63/2$. The flat coordinates of $\gamma_A$ stay bounded on a relatively compact matrix neighborhood. Bounded square of an integral generator $t_A\gamma_A$ then bounds $|t_A|$ and its lattice norm. Only finitely many lines survive, but proportional isometries differ by at most sign, and every open rectangle above permits infinitely many rational $A$. Thus the examples with square exceeding **any fixed bound** are themselves locally dense.

