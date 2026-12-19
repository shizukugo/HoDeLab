# IX · Simultaneous quotient correspondences on sextic fourfolds

This is a mathematical working note for review, not external certification. All varieties are over C and Betti classes and cycles have rational coefficients unless complexification is indicated. I used the actual arguments in `research/proofs/viii-rigids.md`, `research/reviews/viii-four-ref.md`, `research/proofs/vii-diamond.md` §2, `research/proofs/iv-prime-comparison.md`, `v-compression.md`, `v-tangent.md`, `v-propagation.md`, `v-support.md`, `v-singularity.md` and the subsequent `research/reviews/phase6-drop.md`, `phase6-cost-85.md`. The new reflection and Fermat arguments below do **not** require the equal-prime Hilbert comparison, the small-codimension theorems, or a conjecture about K3 correspondences. Finite counts and an optional finite-field minor certificate are specified separately in `research/experiments/ix-four-counts.js`.

## 1. What a simultaneous detector gives

Write X=(F=0) smooth in P5, deg F=6, h the hyperplane class, P=(Q h²)⊥ in H⁴(X), D=P∩H²²(X), and r=dim_Q D. Distinguish r, the **rank d(α) of the infinitesimal equations for a single class** α, and the **actual codimension c** of a branch of the reduced local marked Hodge locus. In particular d is not r. A detector for α means a surface U and Γ in CH³(U×X) with transpose taking α nontrivially to H²(U). Equivalently, α pairs nontrivially with the image of Γ. Such a test on a Hodge class yields a nonzero algebraic component; it does **not** prove that the class tested is algebraic unless another argument controls the remainder.

Here is the geometric construction used throughout. A smooth Fano fourfold Y is rationally connected by [Zhang, Theorem 1](https://arxiv.org/html/math/0408301v3#C0.Sx1). Thus CH₀ is supported on a point. Use the Bloch–Srinivas diagonal decomposition (e.g. [Voisin, Theorem 2.1.7 and Corollary 2.1.9](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/weyllectures.pdf#page=41)), with proper support on the **source** and a point on the target. The latter term acts by zero on H⁴. Resolve the closure of the actual first projection of each remaining irreducible component, and take its strict lift, which pushes down with degree one. The action therefore factors by restriction through H⁴ of a smooth projective variety of dimension ≤3. For dimension three take a smooth ample surface j:U→Z; j_*:H²(U)→H⁴(Z) is onto since j_*j^* is hard Lefschetz. For dimension two multiply H² by an ample class; smaller dimensions contribute zero. These maps are algebraic and give finitely many correspondences whose H² images span H⁴(Y).

For a finite map π:X→Y, pull these correspondences back. Their combined image is π^*H⁴(Y), with orthogonal projector π^*π_*/deg π. For a finite group quotient it is the average of graphs: in X×_Y X the components dominating Y are the graphs and all have generic multiplicity one; finiteness excludes other components of the top dimension. Holomorphic actions by roots of unity still induce maps of rational Betti cohomology. For several maps take the **sum of the images**, not the intersection. Their simultaneous transpose kernel is the intersection of the individual kernels, whether or not projectors commute. These finite lists may be realized by one connected smooth projective surface: take a smooth complete intersection surface in the product of the source surfaces and pull the transposed correspondences to it by the projections. The sum of the H² spaces injects by Künneth followed by weak Lefschetz. Duality gives exactly the same sum of images. For a single source use it directly.

All Hodge classes **in that sum** are algebraic. Indeed the surjection of polarizable Hodge structures from a sum of H²'s with the appropriate twist splits in the Hodge category, and the (1,1) theorem then gives divisors. Orthogonal projection to the sum is a rational Hodge map in these examples (the ambient line is present and the primitive pairing polarizes up to the usual sign). Thus for α∈D with nonzero projection one obtains an algebraic class pairing nontrivially with α, and if r=1 this does prove algebraicity. For r>1 one cannot drop the kernel term. When an additional explicitly known algebraic class is needed, an exterior product of a divisor on an auxiliary surface with a representing cycle supplies it in the same construction.

A linear reflection fixing F, in coordinates (y,z) with z↦−z, gives a smooth Fano quotient. The equation is even in z, and its z⁶ coefficient cannot vanish, since otherwise the vertex would be singular. In P(1⁵,2) use w=z²; the equation avoids the ambient singular vertex, is smooth by the chain rule, and has canonical bundle O(−1) by adjunction. The analogous order-three homology with F invariant and z↦ζ₃z has quotient in P(1⁵,3) with K=O(−2), for the same reasons. These are genuine finite quotient geometries, not hypothetical Hodge projectors. In particular **any** collection of such symmetries on a smooth sextic can be used simultaneously. More generally the first two paragraphs work without a hypersurface equation for any smooth projective fourfold admitting generically finite morphisms to smooth projective fourfolds with CH₀ supported at a point (for the quotient-average formula we use finite group quotients).

## 2. Period conventions and reconstruction of the two old tests

Let S=C[x₁,…,x₆], J=(∂F), R=S/J. The six quintics are a regular sequence, socle degree 24. The residue description identifies primitive H^{4−i,i} with R_{6i} as graded pieces. For α∈D let λ on R₁₂ be its pairing with the pole-three numerator, and p∈R₁₂ the corresponding element by perfect residue pairing. Up to nonzero normalization the middle matrix on V=R₆ is

    Bα(u,v)=λ(uv)=tr(puv),      d(α)=rank Bα.

Indeed differentiate the pole-two test with fixed tubes; the pole-one derivative pairs trivially. The Jacobian-ideal vanishing and nondegenerate socle pairing are the residue calculation of [Carlson–Griffiths, §3, Theorem 2](https://publications.ias.edu/sites/default/files/infinitesimalvariations.pdf#page=6). The determinant on the volume form is essential when using symmetries. The affine parameter tangent has dimension 462; J₆ is precisely the 36-dimensional GL₆ orbit tangent since the partials have no linear syzygies. A local transverse slice has dimension 426. The actual tangent of a reduced branch is contained in the linear period kernel; always c≥d at the point, not conversely.

At Fermat use monomials with each exponent ≤4, called capped below. Under the full diagonal μ₆⁶ modulo scalars their characters are the exponents plus one. They are all distinct across primitive cohomology: the five possible sums 6,12,18,24,30 of the six shifted entries determine the Hodge degree, with no ambiguity among exponents 0,…,4. Complex conjugation replaces every exponent a by 4−a. The Galois group of Q(ζ₆) has only these two operations. Consequently the entire middle packet is defined over Q, and intersections with rational symmetry kernels have Zariski-dense rational points. This last step, not merely a complex matrix calculation, is needed for sharpness over Q.

### 2.1. One pure coordinate

For X:z⁶+f(x)=0 take both quotient maps z↦z²,z³. Write R=A[z]/(z⁵), A=Jac(f) of socle 20. In the middle the simultaneous blind space is exactly p=p₀+z⁴p₄, since a power i is detected if 2 or 3 divides i+1. In V the five z-degree dimensions are 185,121,70,35,15. The degree-one piece pairs only with degree three; hence defect ≥86, or d≤340. At Fermat let L be the sum of the other five variables. The element L¹²+z⁴L⁸ attains 340. On degrees 0 and 4 complete the square using u₀+L⁴u₄; the two resulting Lefschetz forms have powers 8 and 16. Degree two pairs perfectly by L¹², and the 1–3 pairing is injective on degree three by L¹². These strong Lefschetz statements are ordinary hard Lefschetz on the product of five P⁴'s.

Each quotient in isolation misses even rank 426. For p=Σ c_i z^i L^{12−i} decompose A into L-strings starting in primitive degree t. In V the string has indices 0,…,m=min(4,6−t); its scalar matrix is (c_{4−j−k}) with negative indices zero, times the perfect primitive form. For c=(1,1,0,1,1) the μ₃ test vanishes and determinants for m=0,…,4 are 1,−1,−2,2,1; for (1,0,1,0,2) the μ₂ test vanishes and determinants are 2,2,1,−1,1. The cap and density argument converts the nonvanishing minors to rational examples. Thus 341 is the sharp uniform threshold for the **joint** detector, not a high-rank Hodge theorem.

### 2.2. The cubic map onto a double cover

For F=g²+f, g=z³+zQ₂(x)+A₃(x), the map w=g gives a finite degree-three map to Y:w²+f=0 in P(1⁵,3). Smooth X implies smooth f: above a singular branch point choose a root of g=0. For Q≠0 the map is not Galois. A deck transformation preserves π^*O_Y(1)=O_X(1); after normalizing the five x-sections it sends z to cz+b(x), and the cubic trace of z is zero, forcing b=0. The relation then forces c³=1 and (c−1)Q=0. There is no group average in this proof. Put W=π^*H⁴_prim(Y). It is a flat summand with h⁴⁰=0, h³¹=70 (weighted degree 4 numerators); the quotient supplies its whole Hodge part. With f fixed, analytically very general Q,A have **no additional primitive rational Hodge classes**. For a persistent class remove W and continue to Q=A=0. Differentiation in A gives products z³S₃(x)·V in the pole-three test. In A[z]/(z⁵) these kill the z-degrees 0 and 1 of p by perfect pairing; conjugation for the z-rotation kills 4 and 3. Degree 2 is exactly W at the split point. The same persistence test works if only A varies through the split point. This is a very-general assertion, not one for arbitrary nonsplit parameters.

The parameter image in a transverse slice has dimension 235. There are 15+35+210 parameters. If δF=ξF for a linear vector field ξx=Mx+zv, ξz=cz+b(x), then

    2g(δg−ξg)=df(Mx+zv)−δf.

The right side has z-degree ≤1 so vanishes by monicity, v=0 by independence of partials, and comparison of z³,z² gives c=b=0. The 25 freedoms M give the stated dimension. A Hodge class in W therefore has d≤70+(426−235)=261. At Fermat p=z²L¹⁰ attains 70+121+70=261; its restriction to the parameter tangent has rank 70 from varying f. The full kernel there is

    K=ann_A(L¹⁰)₆ ⊕ z³ A₃ ⊕ z⁴ A₂,     dim K=165.

Moreover KV is a hyperplane of R₁₂. To check this, D'=A/ann_A(L¹⁰) has socle ten and agrees with A through degree five. The graded Koszul duality pairing sends H₁,j(D') to the dual of H₄,15−j(D') on five variables. For j≥7 the latter is computed entirely in degrees ≤5 and equals that of A, whose H₄ is concentrated in degree 20. Thus the extra ideal is generated in degree six modulo J(f). Multiplication by V now fills degrees 0,1,3,4 in z and has codimension one in degree 2.

For clarity about the passage from infinitesimal to actual here: the three open rank conditions above can first be met by a real (2,2) vector by real-form density. On the local real Hodge incidence in W the 70 complex equations are submersive in the parameters, so its projection to real flat vectors is open. Choose a rational vector in this open with the same minors. Primitive integral generators of unbounded square are possible by taking directions in a relatively compact patch of the positive cone, where bounded square gives only finitely many integral generators. On the resulting restricted Hodge germ the tangent has dimension 165 modulo coordinates; this smooth germ lies in the smooth envelope of 261 independent full period equations and has the same dimension. Thus the full reduced germ locally agrees and c=261 there. Any second persistent primitive class kills KV, hence is proportional; avoiding the countably many proper loci gives r=1. This is why this example permits both an actual-codimension and an algebraicity statement. A matrix minor by itself would give neither equality c=d nor r=1.

## 3. A block-reflection extension, including sextics without a pure coordinate

Partition some of the six coordinates into disjoint labeled blocks of sizes b=(k₁,…,k_m), k_i≥2. Write z for their coordinates, M_i for each block product, x for the N=6−Σk_i residual coordinates. Take every smooth equation

    F = Σ z_a⁶ + f₆(x) + Σ_{e≠0, k·e≤6} M^e B_{6−k·e,e}(x).      (1)

With N=0 keep only constant-coefficient terms k·e=6 and put f=0. For the very-general assertion below fix any smooth residual f (for N=1 a nonzero pure sixth power); for the all-fiber assertions it is enough that X itself is smooth. Let H be the product of the product-one diagonal μ₆ groups in the blocks, taking its effective image projectively. In each block take the k−1 adjacent ordinary transpositions and just one more reflection on the first pair

    (z₁,z₂) ↦ (ζ₆ z₂, ζ₆⁻¹ z₁).

These are k smooth Fano quotient maps per block as in §1. Each fixes F, has one −1 eigenline and fixes a hyperplane. The products of a twisted and ordinary swap and their permutation conjugates generate the reciprocal phases, hence H.

**Exact simultaneous geometry.** On P the joint kernel is precisely P^H. A vector anti-invariant for each swap is fixed by the reciprocal phases. For the converse, at the Fermat point the H-invariants have equal capped exponents throughout each block. Thus they are anti-invariant under every indicated swap, using the determinant on the residue volume form. This is a statement in every primitive Hodge degree, not just the middle. It persists by equivariance of the local system over the connected smooth open of (1) allowing f to vary, which contains Fermat. The ambient class is invariant under the swaps and is detected. Consequently one surface correspondence has image Q h² ⊕ (P^H)⊥_P. In particular the complement of the H-average of **every** rational Hodge class is algebraic, and if the H-average is zero the whole primitive class is algebraic. The averaging operator for H is itself algebraic. No commutativity of the reflection projectors was used.

Here are the exact invariant Hodge dimensions a=h³¹(P^H), b'=h²²(P^H); h⁴⁰(P^H)=1 always. The column L counts primitive rational Hodge dimensions forced, and already supplied by the correspondences on **every** smooth member. It is the exact primitive rational Hodge rank at analytically very general mixed coefficients for each fixed smooth f. The last column U is an upper bound on d for a class **missed** by the reflections. Thus d>U gives detection; U=426 gives no such assertion.

|blocks| a | b' | L | U |
|---|---:|---:|---:|---:|
|2|114|291|0|426|
|3|30|41|0|390|
|4|6|7|312|338|
|5 or 6|1|1|1170|306|
|2,2|26|55|0|426|
|3,2|6|9|216|366|
|4,2|2|3|672|338|
|3,3|3|5|540|354|
|2,2,2|10|19|144|426|

In particular for **each** smooth binary sextic f, the family Σ_{i=1}⁴z_i⁶+f(x,y)+z₁z₂z₃z₄ Q₂(x,y) has 312 permanent algebraic primitive dimensions, and for very general Q₂ these exhaust D. The three-pair and two-triple families are other instances where very-general algebraicity is not a vacuous absence of Hodge classes. Smooth members genuinely need not have the standard cyclic form z⁶+f: each family contains nonzero smooth Dwork deformations when residual f is allowed to vary. Their first polar in any nonzero direction contains a square-free mixed monomial of degree five and otherwise only pure fifth powers or other square-free terms; it cannot be a fifth power of a linear form. A pure summand in any coordinates would have such a polar. Existence of a fifth-power polar is closed on the smooth locus by projectivity of the direction and linear-form spaces. This distinction does not assert that no other cyclic covering presentation can ever exist.

### Counts, bounds and sharpness qualifications

For each capped word v of total degree 6 or 12 form its weight w(v) by subtracting the first exponent in each block from every exponent of the same block mod 6, concatenating the resulting words, ignoring residual coordinates. Subtraction cancels the volume shift because the phases have product one. Write m_w and n_w for the numbers at degrees 6 and 12. Deformation preserves all these multiplicities in each Hodge degree. Thus a=m₀, b'=n₀. For weights absent from both H³¹ and H¹³ the entire middle summand is of Hodge type (2,2), except that one must also exclude weight zero because of (4,0); here m₀>0 anyway. The union is inversion-stable, hence rational since Gal(Q(ζ₆)/Q) acts by inversion. Its dimension is

    L = Σ_{w: m_w=m_{−w}=0} n_w.

It is orthogonal to P^H, so all L dimensions are algebraic by §1. For a blind vector, B is H-invariant and only opposite weights in V pair. Therefore

    d ≤ U = Σ_w min(m_w,m_{−w}) = 426 − Σ_w max(m_w−m_{−w},0).

For one block of size 3 the unequal pairs with larger multiplicity first are (24,18) three times and (18,12) three times. For size 4 they are (6,4) eight, (4,2) twelve, (3,1) twelve, (2,0) twelve. For size 6 there are 120 unmatched singletons. The entire table can be reproduced by looping over the 5⁶ words; no estimate of a period is involved.

The U's are sharp for **complex middle vectors** on the family. Here is a finite integer-minor recipe in addition to the unconditional upper bounds. Use Dwork F=Σ z_i⁶−6s∏z_i with s=2. The capped sextics form a basis of V since z_i⁵z_j reduces to s(∏z_a)z_j/z_i, which is capped (also for i=j), and the dimensions agree. The invariant socle generator is M⁴ for M=∏z_i: an invariant monomial of degree 24 has all residues equal mod 6 and reduces via z_i⁶=sM to a multiple of M⁴. The socle is a nonzero invariant line by deformation. List all capped weight-zero degree-12 words p in ascending tuple order starting index i=0 for the chosen blocks. Use the degree-12 polynomial Σ(i²+1)z^p in the residue pairing. For each pair of words u,v in opposite weights, each summand contributes zero unless all residues p_j+u_j+v_j modulo 6 equal some t; in that case necessarily 0≤t≤4, and the contribution is (i²+1)2^{4−t}. Row-reducing these rectangular blocks modulo 1009 gives full smaller-side rank for every block (separate finite computation). Integer minors nonzero modulo the prime are nonzero over C. **This calculation does not make these complex vectors rational Hodge classes.** The special rational sharpness at U=306 is proved separately in §6. The all-fiber upper bounds and the algebraicity assertions do not depend on the minor computation.

**Rational sharpness for the three U=426 rows.** The following stronger witness is due to the independent ReflectionRefIX review. At Fermat pair the six variables into three pairs, respecting the indicated size-two blocks. Put l_i=z_{2i−1}z_{2i}, l=Σ l_i, p=l⁶. This is invariant for the full three-pair H, hence also for one or two pairs. In each truncated two-variable factor fix the signed exponent difference δ. Multiplication by l_i gives one string with degrees |δ|, |δ|+2,…,8−|δ| centered at 4. In the tensor product of three such strings multiplication by l is the usual Lefschetz operator on a product of projective spaces of dimensions 4−|δ_i|, shifted in degree by Σ|δ_i|. The common center is 12. Thus l⁶:R₆→R₁₈ is an isomorphism on each summand and hence globally. The matrix has rank 426. The rational-density argument of §2 supplies a rational Hodge vector of the same rank in the indicated simultaneous kernel. For the separate rank-38 example below the review also reports an improved lower bound for c; §5 proves the weaker 98 directly, independently of that certificate.

### Why L is exact very generally even with f fixed

This also rules out an erroneous first-order argument that would only see some of the weights. Work on the connected smooth open in the mixed coefficients through the split point B=0. A rational Hodge vector persistent on an open set extends as a Hodge vector along every continuation to that point by the identity theorem on the universal cover. Test it with pole two and differentiate to **arbitrary finite order**, keeping numerator and tube fixed. At the split point the Jacobian ring is the tensor product of truncated z-variables and A=Jac(f) in x (or C when N=0). A numerator of degree 12 there has shape z^a B(x), with capped block exponents a and degree 12−|a| in x. Suppose its weight occurs in V. Choose a capped block word b of that weight with a numerator z^b C(x) of degree six in V. In each block choose nonnegative shifts n_i with

    b_j+n_i = a_j+6s_j   (j in block i),     s_j≥0.

The shifts exist and may independently be increased by multiples of six. Put S'=Σ s_j.

If N>0, use n_i differentiations along directions M_i times arbitrary forms in x of degree 6−k_i. Let n=Σ n_i. Their products with arbitrary C of degree 6−|b| span the entire space of x-forms of degree 6−|b|+Σ n_i(6−k_i) by standard grading. Increase shifts until R'=n−1−S'≥0, possible since each k_i<6. By the displayed identity this degree is 12−|a|+6R'. Take the linear combination whose x-part is f^{R'} B. The n-th derivative is a nonzero scalar times the period at pole n+2 of

    z^{a+6s} f^{R'} B.

Reduce one z_j⁶ at a time with ∂_{z_j}F=6z_j⁵: at pole q each factor contributes (current exponent−5)/(6(q−1)), always nonzero. Reduce f^r in the x-part with 6f=Σ x_i∂_{x_i}f; the scalar at pole q is (N+deg B+6(r−1))/(6(q−1)), also nonzero. One obtains precisely a nonzero multiple of the pole-three test z^a B. It must vanish. This uses genuine derivatives, not a claim that high-pole numerators descend unchanged to a Jacobian quotient.

If N=0 then |b|=6, |a|=12, and Σ k_i n_i=6(1+S'). We need the shift vector to be a sum of allowed directions e with k·e=6. For (6) this is automatic. For (3,3) the shift counts have even sum, so group the occurrences in pairs. For (2,2,2) group in triples. For (4,2), increase n₂ by multiples of six until n₂≥n₁; then use n₁ copies of (1,1) and (n₂−n₁)/3 copies of (0,3), integral by the degree congruence. These are all possibilities. The number of derivatives is 1+S', so the same reductions give pole three with no residual variables.

Thus λ kills every degree-12 weight present in V. Reality also kills the inverse weights: conjugation on the middle Hodge piece inverts characters, and the pole-three tests on Hodge vectors depend only on the middle graded quotient. By perfectness only the above L-dimensional sub-local system can persist. Conversely that entire rational system is always Hodge and algebraic. Avoid the countably many proper analytic loci of all other rational flat vectors in countably many local markings. This proves exactness at analytically very general parameters. It is not an all-fiber assertion about the remaining middle summands.

## 4. Stronger cutoffs with several pure coordinates; all-fiber algebraicity for three

Suppose X=Σ_{i=1}^k z_i⁶+f(x) with k≥2 pure coordinates. In addition to the k reflections of §3 for this one block take the two quotient maps of §2.1 for **one** z-coordinate. Write A=Jac(f). The simultaneous kernel in the middle now consists precisely of

    p=p₀+(z₁…z_k)⁴p₄,   p₀∈A₁₂,   p₄∈A_{12−4k},

by equal capped exponents and the volume shift. These assertions hold at the actual fiber since the ring splits. For k=2 its complex dimension is 70. By total z-degree 0,…,6 in V the dimensions are 68,104,105,80,50,16,3. Pairings are possible only when the degrees sum to 0 or 8. Hence

    d ≤ 68 + 2(3+16) + 50 = 156.

At Fermat take p₀=L¹², p₄=L⁴ with L the sum of the four residual variables. In degree 0 the L⁴ form is perfect; in sums 8 use the complementary binary capped monomial pairing and L¹² on the residual factors, of maximal rank by hard Lefschetz. Thus 157 is the sharp uniform threshold over rational Hodge vectors by §2. For k=3 both coefficients are one-dimensional (residual socle 12); the possible pairs have degrees 0+0 or 6+6. Each contributes at most 19, and perfect pairing attains both when both coefficients are nonzero. Conjugation for the pure rotations interchanges the two middle lines, so a nonzero real blind class has d=38. The threshold 39 is sharp, with a concrete rational witness in §5. For k≥4 both spaces vanish. All statements are for the specified simultaneous maps, not impossibility statements about other cycles.

**In fact all rational Hodge classes on every smooth X=z₁⁶+z₂⁶+z₃⁶+f₆(x₁,x₂,x₃) are algebraic.** Here is the additional argument beyond detection. For the joint kernel the simultaneous rotation of the three z-coordinates by ζ₆ acts as −1 on either remaining middle line (the volume exponent is three). This rotation eigenspace has a classical product cover, whose details matter. Write f₀(z)=Σz_i⁶, Y₀:u⁶=f₀(z), Y_f:v⁶=f(x) in P³, and take η⁶=−1. The map

    ([z:u],[x:v]) ↦ [vz:ηux]

has base ideal (u,v) and becomes a morphism m after blowing up the product of the branch curves. It is generically of degree six: off the branch, taking the two sixth roots leaves exactly the simultaneous sixfold choice after the relative block scale is prescribed. The individual deck rotations induce opposite block rotations on X; the exceptional summand of the blowup is invariant for both (the center is fixed and the relative hyperplane class preserved). Thus m^* of the −1 block lies in H²(Y₀)_{−1}⊗H²(Y_f)_{−1} by Künneth; the outer degrees are invariant or zero. This block descends under u↦u³, v↦v³ to H² of the two smooth double-plane K3 surfaces S₀,S_f, by the order-three averages. Algebraicity there suffices by pullback and m_*m^*=6.

The transcendental lattice T₀ of S₀ has rank two. On Y₀ (a Fermat sextic surface after rescaling), in the −1 eigenspace the (2,0) residue is the single numerator u² of degree 2. Its full diagonal character and its conjugate occur nowhere else, by the same capped character argument. Their sum is rational, and descends to S₀; the rational orthogonal complement is of type (1,1). The K3 transcendental Hodge structure is simple: any rational Hodge summand not containing H²⁰ would be of type (1,1) and hence zero in it. Thus Hodge tensors of T₀⊗T_f either vanish or give an isomorphism T₀≅T_f, in which case S_f too has Picard rank 20. The NS terms are products of divisors, and mixed NS–T terms give no rational Hodge classes.

For completeness the needed rank-two K3 reduction can be obtained from [Schütt, *Sandwich theorems for Shioda–Inose structures*, Theorem 1(1), §§2,3.5](https://arxiv.org/pdf/1109.5988#page=1). Use N=1 there: a rank-two even lattice with Gram entries 2a,b,2c embeds primitively in U² via e₁+a f₁, e₂+b f₁+c f₂ for hyperbolic bases. Hence each such K3 admits algebraic correspondences through a Kummer surface identifying its rational T with that of an abelian surface A; this also follows from the classical [Shioda–Inose construction](https://doi.org/10.1017/CBO9780511569197.010). The maps on T are isomorphisms since the generically finite maps split by trace, blowups add only divisor classes and the transcendental ranks agree. A has Picard rank four. To see the elliptic reduction directly, in ∧²H¹(A,Q) the three-dimensional isotropic subspace l∧H¹ for any nonzero l meets NS_Q nontrivially by dimension. A nonzero resulting rational (1,1) bivector is decomposable and its two-dimensional support is a rational Hodge substructure (kernel of wedging by that bivector on H¹). Thus A is isogenous to a product of elliptic curves by the complex torus description and polarizable splitting. The remaining two NS dimensions are Hom between the elliptics by Künneth and (1,1); hence they are isogenous and have imaginary quadratic CM. The field is recovered as End_HS(T): on the H²⁰ and H⁰² lines a CM action in the first elliptic factor gives this quadratic subfield, while an endomorphism is determined by its value on one rational cyclic vector in the rank-two space (or diagonalize on the conjugate lines). Accordingly T₀≅T_f forces the same CM field. All four elliptics are isogenous, since their rational lattices are homothetic to that field. On a power of one CM elliptic curve the rational Hodge classes are generated by divisors: over the CM field the H¹ lines split by the two embeddings, and the (1,1) span between any two copies is the two opposite-type tensors by End⁰ of the complex elliptic curve. Together with the factor point classes these generate all balanced exterior monomials, and dimension descends to Q. Transfer back by the algebraic maps (and their trace inverses on T) proves the required Hodge assertion. This argument uses the singular K3 case, **not** a claim that an arbitrary K3 Hodge endomorphism is algebraic.

## 5. An explicit strict separation: d=38, but every actual branch has c≥98

At the Fermat fourfold with coordinates z₁,z₂,z₃,x₁,x₂,x₃ take the plane Π:z_i=η x_i, η⁶=−1. Project its class onto the pair χ,χ⁻¹ for μ₆³ scaling the z's, with χ the product character. The sum of the projectors has rational coefficients and is algebraic. It kills the ambient line. If m individual phases are unchanged then the intersection of Π with its translate is

    (1−(−5)^m)/6 = 0, 1, −4, 21    for m=0,1,2,3.

Indeed the first two cases are disjointness and a transverse point; for a line the excess degree is c₁(N_{Π/X})−c₁(N_{line/Π})=−3−1, and for self-intersection take c₂((1+h)³/(1+6h))=21. Averaging with either character gives −(−6)³/(6·6³)=1/6, so both projections are nonzero. In the middle each character occurs just once since z exponents 000 or 444 force the opposite triple to be 444 or 000. Denote their rational projected sum by α. The functional λ has nonzero values exactly on the two capped words

    A=000444,    B=444000.

In particular d=38 and K=rad Bα is spanned by all capped sextics using variables from both triples: the pure part in either triple pairs perfectly and has dimension 19. This is an actual algebraic class, not a purported counterexample to the Hodge conjecture.

Take the local affine slice in the capped degree-six monomials. The GL₆ action gives the omitted smooth parameter directions by the inverse function theorem. For any fixed numerator U∈K the pole-two period is zero to first order on the **whole** slice. Its quadratic term, up to nonzero scalar, on v∈K is the pole-four test on Uv². For monomials U,v,w this is nonzero exactly when the exponent sum is A+6e_j or B+6e_j. To verify: a Fermat partial reduction at pole four subtracts 6 in variable j with coefficient (m_j−5)/18 for current exponent m_j≥5. Exponent five gives zero. After one reduction the pole-three functional kills the Jacobian ideal, so only the displayed sums survive. If all exponents are capped the pole-four numerator is pure (1,3) by its unique full diagonal character, hence pairs to zero. This checks that no second-order change in the parametrization can cancel the tests: we use only U with **zero full linear term**.

Here is a finite certificate of 60 further codimensions. Form six groups by choosing one distinguished coordinate in either triple and the whole opposite triple. In each group retain only the 19 distinct tangent monomials in the two right columns below. Four digits are exponents in the distinguished coordinate and the three opposite coordinates in a fixed order; all other coordinates have exponent zero. Every word uses its distinguished coordinate and at least two opposite coordinates. Thus the six sets are disjoint in K. For each row use the first column as U.

```
U      v      w
1014   2310   3120
1041   2301   3102
1104   2130   3210
1230   2103   3111
1302   1041   4101
1410   1023   4011
2202   2121   2121
3012   1221   2211
3201   1230   2013
4110   1014   1320
```

For such U the target must be 6444 in this group: the distinguished coordinate is positive, and two positive opposite coordinates exclude the other orientation of the triples. Hence no monomial from another group can occur in a surviving pair (it would use a forbidden coordinate). Subtracting U from 6444 gives just the indicated unordered pair among the retained 19, including one square. The ten products use disjoint variables across the rows. Therefore on the 114-dimensional direct sum of these six coordinate spaces the quadratic zero set has codimension 6·10=60. The homogeneous zero set in K also has codimension at least 60: each component passes through zero and intersection with a linear subspace can lower its dimension by at most that subspace's codimension. The reduced tangent cone of every actual Hodge branch is contained in K and this quadratic zero set, so

    c ≥ 38 + 60 = 98.

This rules out replacing actual codimension ≤67 (even ≤85) by infinitesimal rank ≤67 **as a way of invoking that theorem**. It does not refute a possible different algebraicity theorem under a rank hypothesis. It also distinguishes the rank at a special point from the generic rank along an unknown branch.

## 6. Dwork: a sharp rational blind vector and an extra algebraic surface

The Dwork specialization and reflection coverage overlap A. Silaev's [Dwork manuscript, §8](https://zenodo.org/records/25101924/files/dwork-hodge-manuscripta.pdf#page=8) and [project, stages 31–42](https://github.com/chromealex/hodge); no priority is claimed. The special surface below is from [Silaev, Guillera manuscript, Theorem 1.3 and §7](https://zenodo.org/records/25101916/files/guillera-hodge-rnt.pdf#page=6), with [the exponent data](https://github.com/chromealex/hodge/blob/main/verification/proofs-review/ml10_S1_check.py). I give the argument explicitly to avoid relying on a numerical period assertion or on an unverified general conjecture.

Write F=Σz_i⁶−6sM, M=∏z_i. Smoothness is s⁶≠1 by the partials. The blind middle has dimension one. It is spanned in the Jacobian ring by M² since M⁴≠0 as proved in §3. All 426 degree-six words have distinct H-weights in the full block. For s≠0 every opposite pair of capped sextics contributes a nonzero multiple of M⁴ to M²uv by the same reduction, so every nonzero blind Hodge vector has d=306. At s=0 the analogous rank is [t⁶](1+t+t²)^6=141.

At s=5/3 the torus part X° has a finite étale map to

    Y={u∈(C*)⁶ : Σu_i=1, ∏u_i=10⁻⁶},       u_i=z_i⁶/(10M),  i=0,…,5.

This is the restriction of the isogeny of the ambient five-tori with kernel the product-one phases modulo scalars, order 6⁴. For t,r with t,r not 0 or 1 and t≠r, put f=(t,t−1,t−r,r,r−1). Define u_i=ε_i f^{E_i}/10 with ε=(1,1,1,1,−1,−1) and rows

```
−1 −1  2 −2 −2
−1 −1 −2  2  2
−1  0  2 −2  2
−1  4 −2  2 −2
 0 −1  2  2 −2
 4 −1 −2 −2  2
```

Column sums give the product identity. For the sum identity clear t(t−1)(t−r)²r²(r−1)²: the six signed numerators are (t−r)⁴, r⁴(r−1)⁴, (t−1)(t−r)⁴(r−1)⁴, (t−1)⁵r⁴, −t(t−r)⁴r⁴, −t⁵(r−1)⁴; their sum expands to ten times the denominator. The determinant of the first five rows is −384. Thus the ambient five-torus map to the product hypersurface is finite étale up to translation. The parameter domain is closed in the source torus by the linear equations on f. This gives a proper surface cycle in Y by pushforward, counting multiplicities without making a birationality assumption.

Inside Y take the compact real four-torus |u₂|=…=|u₅|=1/10, choosing the roots for u₀,u₁ by |u₁|<|u₀|. The modulus of their sum is at least 0.6 whereas the modulus of the product is 0.01; the two roots cannot have equal modulus. The last four exponent rows have kernel (0,0,0,1,1) on logarithmic absolute values. Hence on the surface one needs |t|=|t−1|=|t−r|=1 and |r|=|r−1|. These give t=1/2±i√3/2 and r=t±i; the root choice is |r|<1, leaving one conjugate pair. Both intersections are transverse: the t circles have independent normals, then the perpendicular bisector in r and the circle about t do as well. The signs agree because conjugation preserves the orientation on the two complex parameters and leaves all four real log-modulus equations unchanged. Thus the pushforward pairs to ±2 with the compact torus. Pull back the surface under the covering and close in X. It has nonzero intersection with the inverse-image torus, while h² has zero pairing there (a coordinate hyperplane is disjoint). Its primitive part is nonzero, algebraic and H-invariant. This supplies a rational blind vector of rank 306 and proves the threshold 307 for those reflections is sharp. Adding this surface to the simultaneous construction supplies **all** Hodge classes at this special fiber; 306 alone would never have implied this.

## 7. Audit of the actual-codimension 67 test

This section records the logical and numerical dependencies of the original quartic argument. It is not an extra hypothesis for §§3–6. The comparison input is specifically EQ3 of `research/proofs/iv-prime-comparison.md` for basepoint-free quintics in five or six variables, not an assumption of the general EGH conjecture. Its original argument uses the parameter-cone approach of [the division-coefficient preprint, §§2,4](https://raw.githubusercontent.com/openai/math/main/preprints/Commuting-Division-Coefficient-Forms-and-the-Artinian-Eisenbud-Green-Harris-Conjecture-September-23-2026/paper.pdf): connectivity of the smooth cone, symplectic torus weight-one divisibility, syzygies for the generic rank, commuting operators for the monomial comparison. This is a substantive internal input; the reconstruction below isolates precisely where it enters, not external certification of the preprint. The other combinatorial input is [Clements–Lindström](https://doi.org/10.1016/S0021-9800(69)80016-5) after comparison. For the hyperplane step see [the statement of Green's theorem, Theorem 2.5(b)](https://arxiv.org/pdf/1609.04650#page=3).

On a dense smooth, constant-rank locus of an irreducible **reduced marked branch**, write λ as before, I=ann λ, A=S/I Gorenstein of socle 12, h_i=dim A_i, d=h₆, W its actual affine branch tangent (not the kernel of formal first derivatives). Then

    J₆ ⊆ W ⊆ I₆,       q=codim W−h₆=c−h₆=dim I₆/W.

The first inclusion uses the connected coordinate orbit; the second uses the infinitesimal periods. Use L_j for pole j+2 on S_{6+6j}, so L₁=λ. A quartic g should solve

    L_j(g^j S_{6+2j})=0,           j=1,…,9.                 (2)

Higher tests follow by reducing Jacobian numerators: in degree >24 the whole numerator argument belongs to J, and differentiating the spare g's leaves the preceding test. Thus (2) is a finite persistence condition along F+gS₂. Multiplication of a root of smaller degree by the complementary form also gives such a quartic.

The first test costs h₄ linear conditions. To compress the second let D₀=I₆/W, F^u:I₄→D₀, k↦[ku] for u∈S₂, with u fixed of maximum rank. Put K=ker F^u. This costs ≤q. The derivative of the constant-rank pencil at u gives F^v K⊆im F^u for every v∈S₂ (equivalently differentiate a lift of a kernel vector). Extend elements of I₄ locally on the rank-constant branch. For g∈I₄ and R∈I₈, differentiating λ(gR)=0 with R fixed at the point shows

    C_g([w])(R)=L₂(wgR)

is well defined on D₀: the derivative of g pairs to zero against I₈. Since C_g F^u(k)=C_k F^u(g), for g∈K the map C_g kills im F^u and therefore every F^v(g). Hence L₂(g²·) factors through S₁₀/(I₈ S₂), of dimension p₁₀. This is cheaper than treating all quadratic equations independently.

For later tests use the **full** reduced incidence of roots through the preceding order on the branch, not an arbitrary subspace cut out by the selected u. On a dominating component take a smooth submersion point and vary g with the base. Differentiate the preceding identity with a spare fixed factor g (its value at this point). For v∈W, Q∈S_{2j}, up to the same period normalization this gives

    (j+1)L_j(g^j v Q) = (j−1)L_{j−1}(g^{j−1} dot g Q)=0.

Equivalently one can move the spare factor too, replacing j−1 by j. Thus the j-th cost is at most P_{6+2j}=dim(S/(W))_{6+2j}. The bound extends by closure on that component. At each stage use projective dimension in the fibers over a dense open, then choose a dominating reduced component of at least the resulting relative dimension; generic smooth submersion over C suffices, not smoothness of the entire root scheme. Since the tests are homogeneous in a projective space of quartics, roots specialize properly to the original marked point. The sufficient budget is

    h₄ + q + p₁₀ + P₁₂ + P₁₄ + P₁₆ + … ≤ 125.             (3)

Here are explicit count conventions to reproduce the bounds. Let G(j,i,k) be the largest number in degree j≥i from k degree-i standard words with cap four. Order capped degree-i words in ascending lex order; count degree-j words whose lexicographically largest degree-i divisor lies among the first k. That divisor is obtained by greedily filling the earliest coordinates up to their exponents. Use six variables except on hyperplane sections. By EQ3 and capped growth this bounds the actual quotient dimensions. One may add J to (W) or (I₈) since the relevant higher pieces already contain the corresponding Jacobian parts. After a general hyperplane section choose five basepoint-free linear combinations of the restricted partials (the residual projective dimension is four).

Set z_i=dim(A/l)_i for a general linear form. Green at h₆≤67 gives z₆≤18. One cannot have z₆=0: then l:A₅→A₆→A₇ are isomorphisms by surjectivity in all later degrees and duality. The operators l⁻¹x_i on A₅ commute by the isomorphism l². A common nonzero eigenfunctional gives a common projective zero of the quintic partials: l evaluates to one, and moving each factor successively through the eigenfunctional shows evaluation on degree-five monomials is proportional to it, with nonzero proportionality. This contradicts smoothness. Duality and the exact multiplication sequences give

    h₆−h₄=z₆−z₇+z₅−z₈.

For z₆=1,…,18 the lower bounds by five-variable capped growth (invert growth 5→6 for z₅ and bound 6→7,8 above) are 3,4,4,7,8,8,8,10,11,11,11,10,11,11,11,8,8,8. Thus h₄+q≤64. The six-variable counts are

    G(12,6,67)=23,   G(14,6,67)=4,  G(16,6,67)=0,
    G(10,8,64)=38,   G(10,8,58)=33.

As h₈=h₄, if h₆≤61 then (3) costs at most 64+33+23+4=124. Otherwise q≤5. If I₂≠0 the quadratic propagation already suffices: for each g∈I₂ the first possible error L₂(g²·) of degree 14 kills J by partial reduction. Its fourth rank is ≤q+h₂ by differentiating the first test along gu∈W, u∈S₄, and allowing the q lost directions. This is ≤25, below the packed minimum 31 (degree-four divisors of 4,4,4,2). Hence every such diagonal error vanishes. Inductively vary g in I₂; polarization of the preceding identity and the derivative of the first test along gu∈W (the second test has vanished) give only q possible fourth-rank loss thereafter. All higher nonzero errors have at least the same packed minimum. This proves the smaller-degree support in this case.

If I₂=0 and P₁₄≠0 take β of degree 14 annihilating W S₈, B=ann β. Then t=dim(S/B)₆≥52 by packing 4,4,4,2 and t≤c, while dim(S/B)₂=dim(S/B)₁₂≤G(12,8,67)=13 by symmetry about 7. Hence the degree-ten functional space Γ=B₂λ has dimension at least 21−13=8. But Γ S₄ has dimension at most c−t≤15: its elements come from B₂ S₄⊆B₆ acting on λ, and W⊆B₆ annihilates λ. Apply capped growth to the common apolar quotient of Γ, which contains J. Its degree-six dimension is dim Γ S₄ and its degree-ten dimension is dim Γ; G(10,6,15)=1, a contradiction. Thus P₁₄=0 and (3) costs at most 64+38+23=125. Blind extrapolation to c=68 fails: already G(12,6,68)=35, G(14,6,68)=10 and G(16,6,68)=1. This is a limit of this budget, not an obstruction to different arguments. The later internal extensions to 85, or 88 in the zero-excess case, should not be reported as the same quartic budget.

Finally, (2) annihilates every Taylor coefficient of the pole-two period along F+gS₂ by polarization; the pole-one equations follow as well. For the original support step take the closure of the image by [F:gν₂]. Away from its vertex it is the graph t g=F, smooth away from possible points on the base locus with dF=t dg. On the dependence locus in X∩(g=0) the equality dg=ρ dF defines a regular section of O(−2) since X is smooth. It vanishes on every positive-dimensional projective component, whereas the singularity condition needs ρ≠0. Thus the image has only isolated singularities including possibly the vertex. For the monodromy input see [Di Gennaro–Franco, Theorem 3.1 and Corollary 3.7](https://arxiv.org/html/0803.1627v2#S3.Thmtheorem1). The smooth hyperplane sections avoiding the vertex are the indicated deformations of X. Invariants restrict off the fixed base locus to ambient classes by comparison with P5 on a resolution of the graph; equivalently the other pieces from resolving are supported on that locus. They have no (4,0), so the irreducible orthogonal vanishing part contains (4,0). The monodromy span of a persistent rational Hodge vector is entirely (2,2) by analytic continuation and cannot project onto that part. The primitive invariant is supported on the base section (the ambient square too may be supported there by intersecting g with a hyperplane). Resolving the support and using the pure weight part of cohomology with support gives the class from divisors on resolved threefolds and fundamental classes of surface components; Hodge splitting and (1,1) give algebraic representatives. This proves the intended **actual-branch** implication with its stated internal inputs, not a claim based solely on the first derivative and not a bound on the degrees of all the representing surfaces. The separate normal-function singularity argument in `v-singularity.md` is unnecessary here.

## 8. Limits of the conclusions

The reflection results concern concrete fourfolds and genuine surface correspondences. Even on these fourfolds a class with d>U may have an undetected H-average. In particular neither rank nor an extensive list of algebraic projections proves its algebraicity without control of that last term. Very-general results above are proved by continuation and all Taylor orders, not by specializing algebraic representatives from one point. The K3 factor used in §4 has transcendental rank two; that argument supplies no nonscalar correspondence on a rank-21 real-multiplication K3. None of the rank-38 example, the cap budget, or the special Dwork surface changes that distinction.
