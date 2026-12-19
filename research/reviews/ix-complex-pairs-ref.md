# Referee report: two rank-seven rotations with a fixed axis

**Verdict.** The classification and both obstructions in `ix-complex-pairs.md` stand. I find no missing case or change to a numerical conclusion. The endpoint-sign test at the active place is **necessary**, not by itself a signature certificate; the text uses it correctly. I give an independent real Gram test for the survivor below. I also get the exact dyadic minimum two, which is a local assertion only. The swap cover in the Hodge calculation and the parity cover in the dyadic calculation are different.

## Reduction and signature tests

The determinant normalization is legitimate even if only the matrices have initially been descended: the invariant symmetric forms solve linear equations over the field, and absolute irreducibility gives a line. Multiplying a seven-form by its determinant gives square determinant and an even negative index; changing basis only modifies this normalization by a square. On the moving six-space the alternating matrix of the form times the Cayley operator has square determinant. Since the operator determinant is `a³`, the moving determinant, and therefore the axis norm, have class `a`. The same applies to `b`. Both parameters are totally positive, being `(1−cos(2πα))/(1+cos(2πα))` and its analogue at each embedding.

The space generated from `e` by the extended skew operators has perpendicular contained in the original space and orthogonal to both axes. This perpendicular is stable under both Cayley operators and their inverse transforms; it is proper because it misses `X`. Thus `e` is cyclic. At one **definite** place only, diagonalize the self-adjoint `c`. On a block of eigenvalue `λ`, the skew operator `K−(λ/a)J` anticommutes with `J` and squares to `−(b−λ²/a)`. This gives the bound `λ²≤ab`. At equality this skew operator vanishes by positivity; otherwise its rescaling with that of `J` generates the real division quaternions. The projection of `e` generates the block (spectral projections are polynomials in `c`), so its real dimension is exactly two or four respectively. The only eight-dimensional option other than two distinct interior blocks is one interior and both endpoints. The two endpoint planes in that option give one relative orientation reversal, while an interior block gives none by connectedness of the sphere of imaginary quaternionic units. Conjugating just one extension by the reflection in `e` changes the relative orientation. The chosen agreement thus excludes the endpoint option.

In particular `f(c)=0` with `f` square-free of degree two over `E`, since its coefficients follow from `tr(c)/4` and `tr(c²)/4`. The identity, nonzero discriminant, and nonzero product `f(L)f(−L)` transport to every embedding. There is **no** use of a spectral theorem for an indefinite self-adjoint operator, or of semisimplicity of `JK`, `AB⁻¹`, or any unspecified product. The orthogonal basis in (1) can first be checked blockwise at the definite place, where the weights are the lengths squared of the two nonzero projections. This proves the trace identity and nonsingularity over `E`, even if the quadratic algebra is split. Cyclicity identifies the marked space with the quaternion algebra via evaluation at `e`, proving the asserted uniqueness; simultaneous sign reversal gives conjugacy by the reflection in `e`.

At the active place a complex quadratic algebra would give a self-adjoint square root of `−1` by subtracting the real part of the roots and dividing by their imaginary part. This is an anti-isometry, impossible in signature `(6,2)`. For real roots each outside block contributes `(2,2)` regardless of weight and each inside block is definite with the sign of its weight. Thus one outside root and one **positively weighted** inside root are necessary and sufficient there. The endpoint product tests exactly the root positions, not that last weight.

I checked the determinant reduction as a polynomial identity. The compression of `JK` is `jk−XY*`. With `H` as in the text, `H* = 1+KJ+η(J+K)` and the four entries of `H⁻¹` in the cofactor formula, in order `(e,e),(Y,X),(e,X),(Y,e)`, are

    S₀−S₁,  S₁−ab S₀,  −η(a S₀+S₁),  η(b S₀+S₁).

Use `1=(1+ab+T(a+b))S₀−2(1−T)S₁` to obtain the two squares. Inverses are taken over a rational function field; at `η=1`, `H=(1−J)(1−K)` is invertible and fixes the determinant sign. After substitution the cleared expression is `[P(0)−(1−z)x²]²−x²[U(0)−x²]²`. The other side uses only the characteristic polynomial of `AB`, including the double `−1` if present. Distinct absolute values force exactly one sign per nonzero root, and a double zero of the even product contributes one zero in `F`. Coefficient comparison gives (3) and substitution gives both identities in (4).

At a compact place the sign of `2f(z)` is the sign of `d₂`: the two factors involving `d₁` have equal sign. If `d₁,d₂<0`, then `1−L<s₁<d₁=min dᵢ`, impossible. With `d₁>0>d₂` one has `d₂<d₃<s₁<d₁`. Positivity at both endpoints, with `1−L<s₁<1+L`, is now precisely `d₂<1−L<d₃` and `d₁<1+L`. Conversely those inequalities imply the bounds on `s₁`, negativity at `z`, and positive endpoint values, so both roots are inside and both weights positive. Equivalently, in the original unsigned angle order, the compact test is

    |α−β| < θ₁ < θ₃ < α+β < θ₂.

For the active screening test neither boundary can be a `θᵢ`, and an odd number must lie between the boundaries. These are exact comparisons, including `θ₃=1/2` in the double-minus case.

## Independent finite exhaustion

The coefficients of `F`, and `a,b`, lie in the intersection of `E` with the real cyclotomic level `2N`. If the intersection were rational, the entire trace model (1), including the vector `e`, could be defined over the rationals by (3), so the signatures would agree. Thus `E` is a cyclic subfield. For an inverse pair of primitive order `n>2` the orbit sizes over `E` are `φ(n)/2` or `φ(n)/6`. For an independent order bound I used `φ(n)²≥n/2` (prime-power factors of this ratio are at least one except possibly at `2¹`). For `2≤n≤648` the orders with `φ≤6` or `φ=12,18` are

    2,3,4,5,6,7,8,9,10,12,13,14,18,19,21,26,27,28,36,38,42,54.

The orders divisible by three in totient have cyclic 3-primary unit group, giving the unique cubic quotient of conductor `7,9,13` or `19` as stated. With only rational spectra the rotations have orders `3,4,6`; a factor `7` or `9` needed in the level for a cubic quotient then uses all three product slots. In particular no mixed conductor was lost.

I recomputed the counts without the block generator or the submitted program. For each `d` keep all orders above with `φ≤6` or `d|n`, and put `D` equal to their lcm. On the common grid of denominator `D` list every reduced positive-side fraction of those orders. Enumerate **all** three-element subsets invariant under the unsigned action of generators of the cube-preimage subgroup of units mod `2D`; allow the singleton `1/2` only in the product. Use unordered pairs with repetition of invariant singleton rotations. Require `d|N` for the actual lcm. Try all signs, once only for zero cosine. For a signed entry store `θ` rather than the sign. Under `k` fold `kθ` modulo 2 into `[0,1]`, complementing the result if exactly one of the two similarly folded rotation arguments exceeds `1/2`. Sort by `min(θ,1−θ)`. Apply the compact test, invariance of this signed list under the generators, and the compact/active tests under a generator of the quotient and its square. A single generator for each common grid suffices, because the two compact embeddings have exactly one ordering compatible with that generator followed by the active embedding.

| `d` | `D` | subgroup generators mod `2D` | quotient lift | rotation choices / product subsets | no minus: three counts | double minus: three counts |
|---|---:|---|---:|---:|---|---|
| 7 | 2520 | 13,29,41,43,97 | 11 | 9 / 252 | 3512,95,1 | 308,20,0 |
| 9 | 7560 | 17,19,37,53,89 | 11 | 9 / 198 | 2011,44,0 | 194,10,0 |
| 13 | 32760 | 31,47,53,73,79,103 | 11 | 3 / 48 | 72,4,0 | 4,1,0 |
| 19 | 47880 | 11,31,37,83,103,107 | 13 | 3 / 30 | 22,0,0 | 0,0,0 |

The subgroup lists were obtained by adjoining successive units outside the subgroup already generated, checking the resulting group size against the full cube-preimage count. My only output, in units of `1/84`, has `α=β=21` and signed lists `(16,−36,40)`, `(8,−20,24)`, `(−4,−12,32)` in that order. The compact embeddings are interchanged from the note because the quotient lift differs. The note's own arithmetic is safe in JavaScript: `N≤47880`, the largest unreduced angular multiplications with `s²` are bounded by `2N³`, and the sign products by `N³`, below `2⁵³`.

## Direct construction, signatures and arithmetic

The active nontrivial pair of signed roots satisfies `x²+tx+t²−3=0`, the other signed root is `v`, and `tv=−1−t`; these give (6). The displayed `A,B` are indeed the inverse Cayley maps because the compressed skew operator squares to `−1` on the moving space and vanishes on the axis. At a compact place a complex invariant splitting is orthogonal for the associated positive Hermitian form. The simple axes must be in the same summand since `z≠0`; the other summand is `J,K`-stable and perpendicular to `e`, contrary to cyclicity. This proves absolute irreducibility, not merely real irreducibility.

Here is a second signature and determinant calculation. Use the integral basis grouped as `1,J,K,JK`, each with coefficients in the basis `1,d₀` where `d₀=2c`. Put `mᵢ=Tr(w d₀ⁱ)`. Then `m₀=1`, `m₁=2z`, and `mᵢ₊₂=2(z+h)mᵢ₊₁−4p mᵢ`; I get

    m₂=14+32t+14t²,    m₃=108+316t+142t².

Write `G=(mᵢ₊ⱼ)` and `H=(mᵢ₊ⱼ₊₁/2)` for indices `0,1`. The Gram matrix has `G` on its four diagonal blocks and only `−H` between `1,JK` and `H` between `J,K`, with transposes. All entries are integral; multiplication closes since `KJ=−d₀−JK`. The formulas for `A,B` therefore preserve the perpendicular lattice, with equality by order four. The two rank-four blocks are isometric, and the `J,K` block has determinant `det(G−H)det(G+H)`; this determinant identity involves **no division by two on the lattice**. I obtain

    det(G−H) = (1+z)(1+2v)       = −1−6t−3t²,    norm −1,
    det(G+H) = (1+z)(7+4(t−v)) = 15+42t+19t²,  norm  7.

Over the reals the two binary matrices have first entries `1−z,1+z`. The roots `v,u,t` lie respectively in `(−2,−3/2),(−1/2,0),(1,2)` by the cubic and `v=1−t−t²`. At either compact place `t` becomes `v` or `u`, so `−1<z=(1+t)²−1<0`, the conjugate of `v` is greater than `−1/2`, and `7+4(t−v)=4(1+t)²−1>0`. Thus both binary matrices are positive definite. At the active place `G+H` is positive definite and `G−H` has negative determinant. The doubled four-space has signature `(6,2)` there, so removing `e` gives `(5,2)`. This checks the weight issue independently of the sign screening.

I also multiplied the regular matrices over `Z[t]/(t³+t²−2t−1)`, using the companion of `d₀²−2(z+h)d₀+4p` and extending `A` to fix `e` by `J+(e−X)e*+(e+X)X*`, likewise for `B`. Both preserve this Gram matrix. The product has order 21 and the power traces on the eight-space give, by Newton identities, characteristic polynomial

    (x−1)²(x²−tx+1)(x⁴+u x³+(1+v)x²+u x+1).

Thus on the seven-space the roots are simple, with positive exponents `1,3,8` over 21; the quadratic factor is not that of hypergeometric row II.

For the norms, the multiplication matrix of `a+bt+ct²` has columns `(a,b,c)`, `(c,a+2c,b−c)`, `(b−c,2b−c,a−b+3c)`. This gives `N(1+t)=−1`, `N(t)=1`, and the numerator norms `−1,7` in the note. The determinant of one four-block above has norm `−7` exactly, equivalent to the note's representative `−7/64` modulo squares. Its rational transfer has class `−7`, since the discriminant factor is a fourth power. Doubling gives Hasse product `(−7,−7)₇=(−1,−7)₇=−1`. The removed trace line over `E` transfers to three rational unit squares by the indicated Gram matrix, so neither its Hasse invariant nor a cross term changes this product. The first twenty dimensions of the primitive target have unit diagonalization and square determinant at 7, giving Hasse product `+1` even for arbitrary last line.

The translated cubic at `t−2` is `x³+7x²+14x+7`, Eisenstein at 7. Restriction on square classes is split by norm in odd degree and here bijective by the two group orders. A trace scaling thus amounts locally to rational scaling up to isometry, which does not change the Hasse invariant in rank 21. The finite-index argument is sound: infinitude follows from uniqueness of the Hermitian form at the active place, and the socle of a normal finite-index restriction spans by conjugation. In prime rank any reducible restriction is scalar or seven distinct characters. Inverse pairing and transitivity then force finite image in either case. Passing to normal cores and using field conjugation gives three inequivalent absolutely irreducible summands on every such cover. The rational commutant is therefore exactly `E` by dimension, and composing one trace pairing with this commutant exhausts invariant pairings.

## Swap and Hodge calculation

The interchange involution fixes a two-space over the quadratic algebra in the eight-space, and negates `J−K,JK+c`. After removing `e` this gives `+3,−4`. Since `(AS)²=AB`, `AS` has finite order dividing 42 and simple spectrum, not an assumed diagonalization. Its fixed eigenvalue is `+1` by determinant. The skew term in its trace vanishes against the symmetric involution. At the active place `d₁,d₂<0<d₃` with both negative magnitudes larger than the positive one, so no nonempty subset sums to zero. Thus the traces must all be `−dᵢ`, giving the stated exponents and `25+19+7=51`. The double cover kills `S²`, leaves conjugate rotations `A,SAS`, and squares the remaining local monodromy up to conjugacy.

I checked [Dettweiler–Sabbah §§1.2–1.4](https://arxiv.org/html/1209.4185v3#S1.SS2), [§§2.3–2.4](https://arxiv.org/html/1209.4185v3#S2.SS3), [§3.1](https://arxiv.org/html/1209.4185v3#S3.SS1) and the [published erratum, p. 427](https://ems.press/content/serial-article-files/41321). In particular, Props. 1.2.8, 1.3.11 and 2.3.2 are useful additional citations for inversion, local vanishing cycles and twisting. The correction explicitly preserves Thm. 3.1.2. At each convolution the initial object is an irreducible nonconstant regular singular middle extension with scalar nontrivial infinity equal to the chosen character. The rank-one inverse input has finite exponents `(62,42,69)` and infinity `79`, so is not an exceptional single-finite-point Kummer line. All output ranks are positive. The eigenvalue-one vanishing cycles are zero initially; the absence of finite resonance ensures by Prop. 1.3.11 they remain zero, so the repeated zero exponents introduce no Jordan blocks.

My forward computation gives the successive finite rows below (superscripts denote repetition). No unselected exponent vanishes after shifting before the last twist.

    6   0³ 21³       | 0² 21³ 42  | 2 6 26 58 78 82
    5   0² 23³       | 0² 23² 65  | 4 24 56 76 80
    4   0² 27²       | 0 8 27²    | 20 52 72 76
    3   0 47²        | 0 47 55    | 32 52 56
    2   0 27         | 19 66      | 60 80
    1   62           | 42         | 64

For the inverse calculation I propagated **ordinary** degrees starting at `−1`, not the note's parabolic variables. In a twist with residues `rᵢ` include infinity, subtract `hₚ Σrᵢ` and add one per grade-`p` eigenvalue whose old residue plus `rᵢ` is at least one. Before `MC_k` put `α₀=1−k/84`; the grade rises for nonzero input residue `r` exactly when `r+α₀<1`. Equality never occurs. This gives the following outputs after twisting back; outer empty grades are suppressed.

| rank | multiplicities | ordinary degrees | 84 times parabolic degrees |
|---|---|---|---|
| 2 | 2 | −2 | 0 |
| 3 | 21 | −2,−1 | −10,10 |
| 4 | 211 | −2,−1,−2 | −10,0,10 |
| 5 | 2111 | −2,−1,−1,−2 | −10,0,−4,14 |
| 6 | 21111 | −2,−1,−2,−1,−2 | −10,−19,19,−6,16 |
| 7 | 21112 | −2,−1,0,−2,−3 | −10,−19,0,19,10 |

All three spectra return at every step. Pullback preserves the multiplicities, and irreducibility gives uniqueness up to shift by Prop. 2.4.2. In particular the five-grade profile cannot be a K3 profile.

## Dyadic minimum

The cubic is irreducible modulo 2. The two binary determinants above are both units at 2, giving unimodularity of the eight-lattice and, on splitting off `e`, of `M₀`. This also agrees with the root proof: `1−v=t(1+t)` is a unit, the integral root reduces to `v/(1−v)≠1`, the other has valuation `−1`, and `2f(z)=−(1+t)²` forces the weights to have valuations `0,1` in the stated order.

The reduction of `C` retains seven distinct roots because the order is odd, while `A,B` become involutions, not assumed semisimple. Their image is dihedral of order 42 since the rotation has order 21 and an involution inverting it lies outside its cyclic group. The characteristic vector `o` is nonzero (odd nondegenerate alternating rank is impossible), with norm in `F₂`. Norm zero would give an alternating six-space with one-dimensional radical. Thus its norm is one. On `o`-perpendicular the divided norm is well defined since a lift change by `2y` alters the norm by a multiple of four. Frobenius 8 interchanges `1,8` and fixes `3` modulo 21. No two selected weights pair inversely, nor does an individual one square to one, so the invariant quadratic refinement vanishes on their sum. This gives the claimed split three-space over `F₈`.

For any lift of `o`, the perpendicular is even unimodular and split by lifting hyperbolic pairs (the divided norm has unit derivative against a partner). Its determinant class is `−1`, so the lift's norm has class `−1` and the normalizing unit reduces to one. For `Q=−2 Tr(tq)` the dual is the half-lattice by unramifiedness. The three-space contributes nine binary dimensions; lifts perpendicular to `p₀` have norms divisible by four for `q`. The additional half-vector `t p₀/2` has `Q`-norm `Tr(t³)/2=−2` and is orthogonal to these lifts. Hence the ten-space gives an even integral overlattice stable under the rotation subgroup. Its determinant valuation is one and its class `−2` follows from `N(t)=1` and square discriminant.

The mod-2 rank is twenty, so split ten even unimodular binary blocks. Their determinants are each `−1 mod 4`; hence the remaining `2u₀` has `u₀=−1 mod 4`. Gluing its half-generator to the half-generator of `⟨2⟩` is even since `(u₀+1)/2` is even. The resulting unimodular rank-22 lattice of class `−1` splits into eleven planes: lift residual singular vectors until rank two, then use the square negative determinant. A norm-two vector in this hyperbolic lattice has coordinates `(x,y)` with `y(x)=1`, giving the asserted standard complement.

Finally every isometry of that complement extends fixing the glued vector because its discriminant group has order two. The unit-spinor induction works: when the image of `e₁` pairs evenly with it and has even `e₁` coefficient, the residual part is primitive, so the intermediate isotropic vector can be chosen with both pairings units. The two connecting reflections have unit divided norm. After fixing `e₁`, the indicated transvection is a rational square since its parameter adds under composition. On the other hand for **any** trace scalar the moving space of `A` is nondegenerate of rational local dimension eighteen with `A⁻¹=−A` there. Successively choose a nonisotropic `x`; the plane `(x,Ax)` has equal diagonal entries and zero cross term and its perpendicular is stable. On that plane `r_{x−Ax} r_{Ax}` has spinor class `Q(x,x)²/2`, i.e. `2`. Nine planes yield odd valuation, excluding the full group. The parity cover attains the lower bound and cannot remove the independent obstruction at 7.
