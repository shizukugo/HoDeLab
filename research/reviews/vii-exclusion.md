# Eliminating the properly elliptic exception for very general cubic-RM K3s

**Verdict: the proposed exclusion works.** In fact the kernel for one nonzero top form has dimension at most **two**, including a quadratic with a double root. The locus of Jacobians equipped with the residual rank-two substructure has moduli dimension at most two. Keeping **both** disjoint embeddings of the same K3 transcendental structure improves the projection to polarized K3 moduli to a countable union of algebraic subsets of dimension **at most one**. This does not exclude the properly elliptic source at every individual cubic-RM K3, or exhibit any such source.

## 1. Replacing the torsor by its Jacobian

Take the minimal surface \(Y\) in the exceptional case of the geography argument: \(p_g=3,q=0,\chi=4,\rho=2\). Its Iitaka genus-one fibration is over \(\mathbf P^1\); reducible fibres are impossible by the intersection form on \(\operatorname{NS}(Y)\). Do not assume a section or absence of multiple fibres. For the relatively minimal Jacobian \(J\), the fibre at each point has the same underlying Kodaira type ([Cossec–Dolgachev–Liedtke, *Enriques Surfaces I*, Thm 4.3.20](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf#page=408)). Thus there are no reducible fibres on \(J\) and \(e(J)=e(Y)=48\). Its relative minimality and genus-one fibration give \(K_J^2=0\), hence \(\chi(\mathcal O_J)=4\).

Choose a multisection divisor of generic degree \(m>0\); this exists by projectivity. On the generic genus-one curve the formula \(P\mapsto [mP-D]\in\operatorname{Pic}^0\) is defined over the base field and is geometrically multiplication by \(m\) followed by a translation after choosing an origin. It defines a dominant rational map \(Y\dashrightarrow J\) of degree \(m^2\). Consequently \(q(J)=0\), and \(p_g(J)=3\). Resolving the map induces an injective Hodge similarity \(T(J)\hookrightarrow T(Y)\) of multiplier \(m^2\); exceptional summands are Tate. It is onto over \(\mathbf Q\): it already fills \(H^{2,0}(Y)\) by the equality of geometric genera, so the rational Hodge complement in \(T(Y)\) would be purely \((1,1)\), impossible by Lefschetz \((1,1)\). Hence \(\rho(J)=2\), and the two copies of \(T(S)\) and the orthogonal, positive definite rank-two complement \(P\) transfer to \(T(J)\). There is no assertion about integral transcendental lattices. Torsors and choices of multisection can vary continuously; this causes no problem since **the Hodge data on \(J\)** are sufficient.

## 2. The weighted model and exact kernel

In short Weierstrass form write

\[
F=y^2-x^3-A(s,t)x-B(s,t),\quad \deg(s,t,x,y)=(1,1,8,12),\quad A\in U_{16},\ B\in U_{24},\ U=\mathbf C[s,t].
\]

This weighted hypersurface contracts the zero section; irreducibility of every fibre makes it **quasismooth**, not necessarily smooth in its coarse weighted ambient space. On the smooth Jacobian the relevant part is \(W=\langle[\mathrm{fibre}],[\mathrm{section}]\rangle^\perp\). For the model and the weighted Griffiths–Steenbrink comparisons including the period multiplication, see [Kloosterman, *Higher Noether–Lefschetz loci of elliptic surfaces*, §8, especially Lemma 8.2, Corollary 8.3 and the period calculation in Theorem 8.8](https://arxiv.org/html/math/0501454v2#S8). The residue differentiation \(\dot F\cdot Q\) works also for constant \(j\); we do not invoke the nonconstant-\(j\) bound on Noether–Lefschetz loci. In notation \(R=\mathbf C[s,t,x,y]/(\partial F)\), one has \(W^{2,0}=R_2=U_2\), \(W^{1,1}=R_{26}\), with top derivative multiplication by a parameter tangent in \(R_{24}\). The parameter tangent is to the moduli of **Jacobian Weierstrass fibrations**, not to all abstract, unpolarized surface deformations.

Eliminate \(y\) and substitute \(x^2=-A/3\). The intermediate ring is free over \(U\) on \(1,x\). In degrees \(j=24,25,26\) the only remaining relations are

\[
R_j=(U_j\oplus x U_{j-8})\big/\left\langle B_i+xA_i:i=s,t\right\rangle_{U_{j-23}}.
\]

The two degree-23 gradients have no relation in these degrees: all four partials form a regular sequence by quasismoothness, in any order. Thus \(\dim R_{24}=\dim R_{25}=\dim R_{26}=38\). In particular the full coefficient space for \((A,B)\) has dimension 42; its tangent surjects onto \(R_{24}\), with four kernel dimensions exactly the infinitesimal \(\mathrm{GL}_2\) changes of base coordinates (scalar base change supplies Weierstrass scaling). One must remove those directions, for instance by a transverse local slice, in estimating moduli dimensions.

For every nonzero binary form \(Q\) of degree \(h=1\) or \(2\), let \(Z=(Q)\subset\mathbf P^1\) with its scheme structure, and set
\[
D=A_sB_t-A_tB_s.
\]
Then the exact formula is
\[
\boxed{\dim\ker(Q:R_{24}\longrightarrow R_{24+h})=\deg\gcd(Q,D).}
\]
For \(D=0\), use \(\gcd(Q,0)=Q\). Indeed the domain and target dimensions agree. The cokernel is \((R/(Q))_{24+h}\). Restrict coefficient polynomials to \(Z\); all degrees in question are at least \(h-1\), so restrictions are onto, including for a double point. The resulting vector space is the cokernel of the two-column matrix
\[
\begin{pmatrix}B_s&B_t\\A_s&A_t\end{pmatrix}:
H^0(Z,\mathcal O(1+h))^{\oplus2}\to H^0(Z,\mathcal O(24+h)\oplus\mathcal O(16+h)).
\]

At every geometric point some entry is a unit in the local ring: if all four derivatives vanish there, Euler gives \(A=B=0\) and the affine cone is singular at the nonzero point with \(x=y=0\). Trivialize the line bundles and use that unit to diagonalize to \(\operatorname{diag}(1,D)\) up to units. The cokernel length at each root is the minimum of its orders in \(Q\) and \(D\); this proves the formula including repeated roots. Two is the sharp **unrestricted algebraic** bound: taking \(A=0\) and \(B\) squarefree gives a quasismooth constant-\(j\) example with \(D\equiv0\). It does not establish sharpness for rationally marked Hodge planes.

## 3. Why the marked period locus is small

With a fixed flat positive rational plane \(P\) of types \((2,0)+(0,2)\), its \((2,0)\) line is one of two isotropic lines for the fixed quadratic form. Hence it is locally fixed on each marked Hodge-locus branch. At the reference point its nonzero generator is a quadratic \(Q\). Thus the tangent to that locus lies in \(\ker(Q:R_{24}\to R_{26})\), of dimension at most two. The argument does not union the tangents over an unrestricted moving complex quadratic; the **rational plane** is fixed locally. Also \(P\) need not be a real-structure-invariant choice of binary quadratic in a Weierstrass equation with real coefficients.

At an exceptional point there are furthermore two injective flat Hodge maps \(I_i:V_S\to W\), where \(V_S=h^\perp\) and \(V_S=T(S)\) at Picard rank one. Their images are disjoint and orthogonal to \(P\). In a joint marked Hodge-locus family write \(\xi,\tau\) for normalized K3 and Weierstrass tangent components. A K3 top vector \(\omega\) gives three independent elements \(I_1\omega,I_2\omega,Q\) of \(R_2\). Compatibility of the graded period derivatives gives
\[
\tau (I_i\omega)= I_i(\theta^S_\xi\omega),\qquad \tau Q=0.
\]

If \(\xi\ne0\), polarized local K3 Torelli gives a nonzero right-hand vector in each disjoint copy. Hence multiplication by \(\tau:R_2\to R_{26}\) has rank **exactly two**. If \(\xi=0\), then \(\tau\) kills all of \(R_2\), forcing \(\tau=0\): the complete intersection has Gorenstein socle degree \(52\), and \(R_2R_{26}=R_{28}\) by the \(1,x\) normal form, so perfection of \(R_{24}\times R_{28}\) applies. If \(\tau=0\), injectivity of just one \(I_i\) gives \(\xi=0\).

Thus either projection of the joint tangent on normalized slices is injective. A two-dimensional tangent is impossible: if \(\dim\ker Q=2\), then \(Q\mid D\). At any linear factor \(l\mid Q\) the preceding cokernel formula for \(h=1\) supplies \(0\ne t\in\ker(l:R_{24}\to R_{25})\). It also belongs to \(\ker Q\), but its multiplication on \(R_2\) has rank at most one because it kills \(lR_1\). A two-dimensional tangent would contain this direction, a contradiction. If \(\dim\ker Q=1\), the same argument at a common root shows its sole direction also has rank at most one. In particular a nonconstant joint branch requires \(Q\mid D\), though this condition by itself is far from sufficient.

## 4. Countability, algebraicity and scope

A countable collection of lower-dimensional analytic parameter images need not have lower-dimensional **Zariski** closures. For the usual algebraic meaning of very general, use [Cattani–Deligne–Kaplan, Thm 1.1](https://arxiv.org/html/alg-geom/9402009v1#S1) for the direct sum of the two Hom variations and \(\operatorname{End}(W)\) over the product of the quasismooth Weierstrass coefficient open and fine-level polarized K3 moduli. The Jacobian family here is the smooth projective **relative cubic model** with its section; the weighted model is used for its cohomological calculation. The bounded marked varieties, as the denominator and norm bounds run through integers, contain all the rational tuples \((I_1,I_2,e_P)\), with \(e_P\) the orthogonal projector to \(P\). Fixed ranks, disjointness, orthogonality, self-adjoint idempotency and signature are flat conditions, selecting unions of components. A positive definite rank-two Hodge plane in \(W\) must have the required types: the real \((1,1)\) part of \(W\) is negative definite by Hodge index, since the fibre-section span is hyperbolic. The geometric tensors can be scaled to integral ones for CDK and then scaled back in the tests.

On each marked component the differential projection to the K3 moduli has rank at most one on smooth points, by §3. The four coordinate directions over the Weierstrass coefficient space contribute zero K3 rank: moving along the coordinate orbit gives an isomorphic marked fibration locally. Therefore the algebraic image closures in K3 moduli have dimension at most one. For the weaker two-dimensional bound, retain just \(e_P\) and one injection: over fixed marked \(J\) that injection determines the K3 top line as the inverse image of \(F_J^2\), by strictness and polarized Torelli. Countability of isomorphism types *for a single \(J\)* without the marked incidence would not by itself justify the algebraic dimension conclusion.

A cubic-RM family of rank 21 has genuine period dimension five; in particular [Bayer-Fluckiger–van Geemen–Schütt, Thm A′ / 14.1](https://arxiv.org/html/2401.04072v4#S14.Thmtheo1) allows \(L=\langle2\rangle\), \(d=3,m=7\). Thus, outside the intersection with countably many proper algebraic subsets, its members cannot have this elliptic source. For such an \(S\), **any** rational cycle actually realizing a nonscalar endomorphism contains a component whose smooth model has \(p_g\ge4\), by the geography dichotomy. This is not an assertion of algebraicity or nonalgebraicity of the nonscalar endomorphism, a proof that any exceptional curves in K3 moduli exist, or a pointwise elimination for every cubic-RM surface.

