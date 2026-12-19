# Independent review — the Macbeath specialization and its rank-21 projector

**Target:** `research/proofs/ix-o28-higher.md`  


## Verdict

**The substantive construction passes.** The Macbeath ray, the twisted quotient, the eight-valued correspondence, the irreducible rank-21 Hodge factor, the rational degree-two realization, and the exclusion of common finite pullbacks of the two rigid period systems are sound. The conclusion about subgroup quotients also survives scrutiny.

There is one correction to the advertised covering group. More importantly, there are several strengthenings:

- An explicit irreducible correspondence of bidegree \((28,18)\) between the two auxiliary surfaces realizes a projector by its transpose product.
- The degree-28 surface has **\(p_g=8\)**, rather than merely \(p_g>1\).
- The desired rational degree-two polarization can be realized **inside the actual intersection form of \(X_c\)**, by changing the algebraic projector. This gives a shorter alternative to the delicate calculation at seven.
- Conversely, there is a **dyadic obstruction to realizing this degree-two variation on the original parameter line**. In fact a finite parameter cover for such a realization must have degree at least nine. Combined with the Hodge degree, this rules out an uniruled whole-threefold transfer on a degree-two realization of this variation.

None of these strengthenings supplies the missing algebraic correspondence from a K3 surface to the auxiliary surface.

## 1. Correction and normalization of the ray

### Distinguish the Galois closure from the intermediate quotient

**Priority P2 · Confidence 0.99 · `research/proofs/ix-o28-higher.md`, line 5**

The group \(G\times D_{14}\) acts on \(W_c\), but it is not the deck group of the constructed cover of \(X_c\). In the stated construction,
\[
X_c\sim_{\mathrm{bir}} W_c/Q,\qquad |Q|=56.
\]
Thus the corresponding generic Galois cover of \(X_c\) has group \(Q\), not the product group of order \(7056\). The latter is the group of the common Galois cover of the further downstairs quotient. Moreover, the maps between the chosen smooth models are initially generically finite rational maps; finiteness on the entire resolved models should not be inferred.

A precise replacement is:

> The hypersurface is birational to an intermediate quotient of a common \(G\times D_{14}\)-Galois cover. Its subgroup is the order-56 graph \(Q\).

The core of \(Q\) in the product is trivial: its projection to \(G\) is contained in the core of a point stabilizer, and its intersection with the second factor is trivial. Accordingly, the product group really is the monodromy group of the resulting degree-126 intermediate covering of the bottom quotient.

### Polynomial and parameter normalization

The exact polynomial identity is correct:
\[
P^3-27(t^2+13t/4+8)
=t(t^4+6t^3+21t^2+35t+63/2)^2.
\]
This identity should remain the authority for the normalization, not the abbreviated display in the [Fricke–Macbeath slides, pp. 29–31](https://archive.birs.ca/files/2016/16w5009/files/fricke-macbeath-curve.pdf#page=31).

In homogeneous coordinates the rational function is
\[
f(T,h)=\frac{P(T,h)^3}{h^7D(T,h)}.
\]
The omitted \(h^7\) in affine formulas is harmless provided the formulas are explicitly understood on \(h=1\).

For \(T=\alpha t+\beta h\), the denominator becomes
\[
D(T,h)=27\alpha^2t(t-h).
\]
Consequently
\[
\frac{A(t,1)^3}{27t(t-1)}
=k^3\alpha^2f(\alpha t+\beta),
\]
which confirms **\(c=k^3\alpha^2\)**, not its reciprocal.

For completeness, if the transformed linear forms are \(\lambda_1t,\lambda_2(t-h)\) with \(\lambda_1\lambda_2=27\alpha^2\), use the substitutions \(p\mapsto ap,\ q\mapsto a^{-1}q,\ Z\mapsto bZ\) and divide the equation by \(b^3\). The equations for the two linear coefficients are
\[
b^6=\lambda_1\lambda_2,\qquad a^7=b^3/\lambda_2.
\]
Then \(k=3c^{1/3}/b^2\), giving the displayed formula again.

The two ordered rays are forced under the stated simple-root/disjointness hypothesis. The ramification budget is \(16\); the triple-zero fibre and the order-seven pole consume six units each. In the nine-letter action the only possible remaining nonidentity index at most four is four, from an involution. The dessin argument gives uniqueness of the passport: two loops use two trivalent vertices, and connectivity forces their remaining edges to end at the third.

The residual affine normalization is fixed by the pole of order seven and the ordered pair of simple poles. There is no identification of the entire four-dimensional cubic space. The monic \(ht^2\) coefficient on the ray is indeed \((3\beta+4)/\alpha\), not \(2\).

The \(c=1\) degeneration is also correctly excluded: the four double zeros produce \(28\) ordinary nodes, with the four regular rotation orbits contributing \(24\) nontrivial-character dimensions.

## 2. Surface, quotient and Hecke action

### Surface invariants

The quasismoothness check works on all the indicated charts. On the \(pq=1\) chart, eliminating the two fibre derivatives gives the critical equation \(A^3=27D\), and the remaining derivative forces a multiple zero. At either boundary chart the two nonzero coefficients exclude simultaneous vanishing. The weight-two vertex gives the sole \(A_1\) quotient singularity.

Adjunction and the crepant resolution give
\[
K_X^2=6,\qquad p_g=4,\qquad q=0,\qquad b_2=52.
\]
For the rotation with \(p^2\) of character \(\zeta\), the two nonconstant canonical forms have characters \(\zeta,\zeta^{-1}\). The two affine vertices, the nonvertex point over \(p=q=0\), and the two fixed exceptional directions give exactly five fixed points.

Writing \(m\) for the multiplicity of each nontrivial character in \(H^2\), Lefschetz gives \(52-7m=3\), hence \(m=7\). The moving dimension is exactly \(42\).

One can also remove the cube-root choice from the equation itself: set \(\widetilde Z=c^{1/3}Z\) before multiplying the equation by \(c\). The resulting equation is
\[
\widetilde Z^3-3cP\,\widetilde Z
-c(L_2p^7+L_1q^7)=0.
\]
This makes the descent to the \(c\)-line transparent.

### Quotient field

The Kummer divisor and the dihedral involution are correct. In particular
\[
\operatorname{div}(y)=3(0,0)-3(O)
\]
implies full ramification at just two points and genus seven. The formulas
\[
\tau(x,y,w)=(dx/y,d^2/y,w^{-1})
\]
preserve the equation, invert \(\sigma\), and induce the negative action on the elliptic differential.

The residual cyclic cover \(M/U\to M/B_0\) has inertia precisely at the two simple poles. The order-seven orbit of length seven contributes no residual inertia. Up to a Kummer generator and a rational factor,
\[
u^7=L_1/L_2.
\]

Substitution on \(pq=1\) gives
\[
x=\frac{Zp^7L_2}{A^2},\quad
y=\frac{p^{14}L_2^2}{A^3},\quad
v=p^2=uw,
\]
and \(d=D/A^3\). Direct multiplication verifies
\[
x^3=y^2+xy+dy,\qquad v^7=(L_1/L_2)y/d.
\]
These functions recover the original point modulo the common sign. Taking \(U\)-invariants followed by the graph action gives precisely this field.

This is a genuine resolution of the norm-constant problem on an auxiliary cover, not a reflection of the original surface. Inversion in \(v\) would require the missing seventh root of \((L_1/L_2)^2\).

### The eight-valued correspondence

For \(z=(n,\tau)\) the intersection \(Q\cap zQz^{-1}\) is the graph over the split torus, of order seven. Thus the image of \(W_c\) is irreducible, symmetric and of bidegree \((8,8)\). The coefficient \(8\) in \(8e_Qze_Q\) is essential and correct.

With the indicated basis \(a,b\) of the matched fixed space,
\[
D_8 a=b,\qquad D_8 b=8a.
\]
In particular the actual matrix, with columns indexed by \(a,b\), is
\[
\begin{pmatrix}0&8\\1&0\end{pmatrix}.
\]
It exchanges the opposite rotation characters and squares to eight.

The Gauss-sum calculation therefore gives
\[
\Gamma^\dagger=-\Gamma,\quad
\Gamma^2=-7,\quad
D_8\Gamma=-\Gamma D_8,\quad
R^2=1,\quad R^\dagger=R.
\]
The fixed and anti-fixed summands of \(R\) are exchanged by \(\Gamma\), and \(\sigma+\sigma^{-1}\) acts on each. All these maps are algebraic correspondences with rational coefficients.

The use of resolutions and quotient maps is legitimate on transcendental cohomology: pullback and normalized pushforward agree with the finite-cover calculation on the free open, and correspondences supported over a proper subset of one surface cannot contribute to the transcendental map. Nothing here proves Chow idempotence, as the manuscript correctly acknowledges.

## 3. Rank, irreducibility and the generic Hodge structure

### Local systems on the fibre line

The three local types of \(\mathcal V_i\) pass:

- At zero, the cubic base change gives good reduction. The order-three action has rational quotient, so its action on the two-dimensional symplectic multiplicity space has eigenvalues \(\omega^{\pm1}\).
- At one, the seven nodes are away from the Kummer branch sections. Their normalization is connected and rational. The seven independent vanishing cycles form a regular rotation representation, so each \(\mathcal V_i\) has a nontrivial transvection.
- At infinity the completed component
  \[
  (v')^7=(1+b)/b^3
  \]
  contributes genus three. Its six nontrivial character spaces, and the disjoint \(\tau\)-translated copy, account for the entire twelve-dimensional noninvariant part. In particular there is no residual unipotent extension on this part.

The compact-core argument is important: a single normalized component without the translated copy would not suffice to determine the monodromy.

The displayed rank-two matrices then follow from the trace and the choice of basis \(e,A_0e\). The coefficient \(1+\theta_i\) is correct, since
\[
\operatorname{tr}(A_0N)=(1+\theta_i)-1=\theta_i.
\]

### Parabolic ranks and Hodge numbers

The invariant dimensions for the rank-18 tensor are
\[
6,\ 10,\ 9,\ 4.
\]
The fourth entry uses the matching of the two fixed-letter characters with the two infinity eigencharacters of \(\mathcal V_i\). In particular, the seven-cycle alone would give the wrong answer.

There are no global or dual invariants: the isolated moving unipotent forces a vector into the \(e\)-line of the second factor, whereas \(A_0\) moves that line. Euler characteristic therefore gives \(36-29=7\). Off the diagonal the last invariant dimension drops to two, giving nine.

The identification with the parabolic term of the fibred surface is valid. For the lowest-weight formulation, [Peters–Saito, Theorem 3.7](https://arxiv.org/pdf/0812.2132#page=12) applies to the polarizable, quasi-unipotent geometric coefficients. On the compact smooth surface the other full-support terms and the point-support terms in degree two are algebraic.

The matched \(Q\)-fixed representation has multiplicity two of Hodge type \((0,0)\), not two separate rank-21 systems each with both holomorphic eigenlines. Accordingly the underlying rational \(B\) has
\[
h^{2,0}=1,\quad h^{1,1}=19,\quad h^{0,2}=1.
\]

### Irreducibility in the parameter

The convolution argument is valid, with the qualifications already present in the manuscript.

I checked the primary statements in [Martin, Proposition 2.1 and Remark 3.4](https://www.journalofsingularities.com/volume23/martin.pdf) and [Dettweiler–Sabbah, Propositions 1.2.7–8](https://arxiv.org/pdf/1209.4185#page=7). The rank-one hypergeometric pairings have disjoint \(\alpha\)- and \(\beta\)-parameters. The first multiplicative convolution has generic rank
\[
18-(2+3+5)=8.
\]
Thus the second additive convolution is applied to a nonconstant simple object of positive generic rank, not a constant module or a punctual exception.

The extra associativity argument is useful and should be retained: Martin's factorization of the hypergeometric system alone is not a blanket associativity theorem for arbitrary perverse inputs. Here the outside factors have genuine interior singularities. The affine bound, the dimension-one support criterion for the other perverse bound, and duality supply the needed exactness. Factoring the triple \(!\)-to-\(*\) image through either inner image is then valid.

Irreducibility and the countability argument exclude rational Tate vectors at very general \(c\). A nonzero rational vector in the \(F\)-space cannot disappear at the active embedding. Its monodromy orbit, if everywhere of type \((1,1)\), would span that entire embedding.

Thus
\[
T(X_c)_{\rm mov}\simeq B\oplus B
\]
at very general \(c\), and \(B\) is simple by polarization and its single holomorphic line. Its Hodge endomorphism field is exactly \(F\). The only possible strict overfield has degree 21, excluded by the real period plane and the odd rank. See [Zarhin](https://doi.org/10.1515/crll.1983.341.193) and the precise real multiplication formulation in [van Geemen, Theorem 2.8 and Lemma 3.2](https://arxiv.org/pdf/math/0609839).

### Useful additional consequence: \(\rho(X_c)=2\)

The invariant part can also be settled using the manuscript's §10 argument.

The elliptic coefficient system \(\mathcal V_0\) has parameters \(\alpha=(1/3,2/3)\), \(\beta=(0,0)\). The \(B_0\)-invariant principal permutation representation is \(1+\mathrm{St}\). The trivial principal term has parabolic rank zero, and the Steinberg term has rank eight. Its intermediate convolution rank is
\[
16-(4+2+3)=7.
\]
The same irreducibility proof applies. Since this rank-eight rational term contains both invariant holomorphic forms, it has no rational Tate vector very generally.

Consequently
\[
\dim T(X_c)^\sigma=8,\qquad \rho(X_c)=2.
\]
The canonical class and the exceptional \((-2)\)-curve span the rational Néron–Severi group, with intersection matrix \(\operatorname{diag}(6,-2)\). In particular this is a unimodular Néron–Severi lattice locally at seven. This observation materially simplifies the polarization issue.

## 4. The degree-28 surface and an explicit geometric transfer

### Level structure and the quartic

The integral action \(p_*\sigma p^*\) on \(H^1(J_s)\) does pull back to \(\sigma+\sigma^{-1}\). Since \(\mathcal O_F=\mathbf Z[\theta]\) and two is inert, the lattice argument at two works: the displayed reduction is irreducible, so a stable lattice scaled into the standard one with nonzero reduction must equal it by Nakayama.

The mod-two orders are \(3,2,7\), generating \(\mathrm{SL}_2(8)\). Faithfulness and the unique degree-nine passport identify the level cover with \(M\).

The odd quadratic refinement on \(\mathbf F_{64}\) has \(1+3\cdot9=28\) zeros. Its stabilizer in the \(\mathbf F_8\)-linear symplectic group is \(D_{18}\): scaling the input by every element of \(\mathbf F_8\) upgrades trace-norm preservation to norm preservation. This gives the proper odd-theta orbit. The characteristic/quadratic-refinement identification is the classical one of [Mumford, *Theta characteristics of an algebraic curve*](https://www.numdam.org/article/ASENS_1971_4_4_2_181_0.pdf).

The equations for the plane quartic and the bitangent cover are correct. In particular the line at infinity has divisor \(3+1\), and the only possible vertical tangent through \([0:1:0]\) is \(X=-2\). Substitution gives \(F_s(-2,l)=7-l\), so that tangent also has divisor \(3+1\), not a bitangent. Thus the affine bitangent chart loses no generic sheet.

It is essential that the bitangent curve is \(J_r\), whereas the other curve is \(J_{cr}\).

The normal-crossing construction of \(W_c\) is adequate. At infinity the elliptic \(I_3\) fibre becomes \(I_{21}\); at the moving nodal fibres the seventh-root extension is étale at the nodes. Locally the remaining normalization is monomial after removing a unit by an étale root. Resolution of the cyclic quotient singularities preserves the group actions.

### The orbitals

The permutation representation is \(1+P_1+P_2+P_3\). The three nonidentity orbitals have valency nine and are symmetric. The trace computation yields
\[
\operatorname{Tr}_F x=-1,\qquad
\operatorname{Tr}_F x^2=19.
\]
The integral basis \(\theta_1,\theta_2,\theta_3\) has trace Gram matrix \(7I-2\mathbf1\mathbf1^t\), so the coefficients of \(x\) sum to one and their squares sum to three. The possibilities are exactly
\[
x=-1-2\theta_i.
\]
These are genuine nonscalar algebraic operators.

### Stronger geometric statement: a \((28,18)\) incidence with a closed return formula

One need not appeal only to unspecified group-algebra matrix coefficients to transfer the matched factor.

Put
\[
L=H\times\langle\tau\rangle,\qquad
I=\overline{\{(\pi_Q w,\pi_L w):w\in W_c\}}
\subset X_c\times Y_c.
\]
The subgroup \(B_0\cap H\) has order two and is a translation subgroup. Its character \(\eta\) is trivial. Therefore \(Q\cap L\) has order two, and \(I\) is irreducible of bidegree
\[
(56/2,36/2)=(28,18).
\]

Under pullback to \(W_c\), its two actions are \(18e_L\) and \(28e_Q\). In the matched block choose the nonsplit torus normalizer preserving the anisotropic norm
\[
q(X,Y)=X^2+XY+Y^2
\]
over \(\mathbf F_8\). Its invariant vector in the monomial principal representation has coordinates
\[
h_\infty=1,\qquad
h_x=\chi\big((x^2+x+1)^{-1/2}\big).
\]
Indeed preservation of the norm gives exactly the required monomial multipliers. It has Hermitian norm nine. With the basis \(a,b\) of §3,
\[
e_L a=\frac{h\otimes(r_++r_-)}{18},\qquad
e_L b=S_i e_L a,
\]
where
\[
S_i=\sum_{x\in\mathbf F_8}\chi\big((x^2+x+1)^{1/2}\big).
\]
The polynomial \(x^2+x+1\) takes twice each value of absolute trace one. These four values are \(1\) and a three-element Frobenius orbit in \(\mathbf F_8^\times\). Hence
\[
S_i=1+\epsilon\Gamma_i,\qquad |S_i|^2=8,
\]
with a common choice of \(\epsilon=\pm1\) determined by the character convention.

It follows by projection onto \(a,b\), whose squared norms are \(1,8\), that
\[
{}^t I I
=28\begin{pmatrix}1&S_i\\\overline{S_i}/8&1\end{pmatrix}
=28(1+R_\epsilon),
\qquad
R_\epsilon=\frac{(1+\epsilon\Gamma)D_8}{8}.
\]
In particular
\[
\boxed{\quad \frac{{}^t I I}{56}=\frac{1+R_\epsilon}{2}.\quad}
\]

On the matched summand of \(Y_c\), \(I\,{}^t I=56\). The unmatched summands are killed because they have no moving \(Q\)-fixed vectors. The elliptic sign representation has no \(L\)-fixed vector.

This is an explicit algebraic transfer between the two auxiliary surfaces, and an independent geometric interpretation of one half-projector. The other half is obtained using \(\Gamma\). It also explains exactly why the two constructions are not merely occurrences of the same abstract cubic field.

### Stronger geometric genus calculation

In fact \(p_g(Y_c)=8\).

Here is a direct calculation of the holomorphic multiplicities in all nine parabolic terms. Let
\[
\omega_E=\frac{dx}{2y+x+d},\qquad
\omega_1=w\omega_E,\quad
\omega_2=w^2\omega_E,\quad
\omega_3=w^3(x/y)\omega_E .
\]
These are holomorphic on the smooth Kummer curve; the divisor of \(x/y\) supplies exactly the correction needed for the third character.

At \(s=0\), after \(s=b^3\), their orders are \(1,1,2\). At \(d=0\), after \(d=\lambda^7\), their pole orders in the extended Hodge bundle are \(1,2,4\). For the last assertion, on the first compact component the leading differentials for \(j=1,2\) are \((v')^j\omega_E\). For \(j=3\) use the translated component; its leading differential is \(-(v')^{-3}x\omega_E\). All these leading differentials are regular and nonzero on the completed component. Indeed in the coordinate \(b=x/y\),
\[
\omega_E=-\frac{db}{1+b},\qquad (v')^7=(1+b)/b^3.
\]
The orders of \(v'\) at \(0,-1,\infty\) are \((-3,1,2)\), and those of \(\omega_E\) are \((6,-1,-1)\). This verifies the claimed leading terms. The two disjoint compact cores account for all moving periods, so these orders are exact. The nodal place has only logarithmic growth.

Use \(u^i\omega_j\) over the \(t\)-line to compute the \((P_i,R_j)\) multiplicity, with a meromorphic base differential. This is legitimate on \(W_c/U\): each required nontrivial \(B_0/U\) and rotation character occurs with multiplicity one in the corresponding representation.

Put \(a_j=(1,1,2)\) and \(b_j=(1,2,4)\). The total permitted pole degree of the base differential is
\[
d_{ij}=3a_j-b_j+
\left\lceil\frac{i-b_j}{7}\right\rceil+
\left\lceil\frac{-i-b_j}{7}\right\rceil .
\]
The three terms arise from the three triple zeros, the pole of order seven, and the two simple poles with opposite Kummer twists. The ceiling follows from finite local \(L^2\)-integrability of the top form; logarithmic nodal growth introduces no extra pole.

Thus \(h^{2,0}_{ij}=\max(0,d_{ij}-1)\), giving
\[
\begin{array}{c|ccc}
 &j=1&j=2&j=3\\ \hline
 i=1&1&0&1\\
 i=2&2&0&1\\
 i=3&2&1&0
\end{array}
\]
and consequently
\[
\boxed{p_g(Y_c)=8.}
\]
The trivial principal factor contributes no holomorphic forms, as the manuscript states. This also independently checks that only the first diagonal embedding is active. The two off-diagonal Galois orbits have total holomorphic dimensions three and four. Applying the same irreducibility and countability argument shows that, very generally, their total rank \(54\) contains no rational Tate class. In particular the indicated transcendental part of \(Y_c\) has rank \(75\).

The manuscript's shorter contradiction using the relatively minimal genus-three fibration is also valid; the exact computation is not required for that contradiction.

## 5. Rational degree-two realization and a shorter geometric proof

### Audit of the stated local proof

The following points in §5 are correct.

1. The normalization \(b'=(-2/\det b)b\) is totally positive relative to \(b\), since each real determinant is negative. A basis change or an initial scalar change affects its isometry class only by a square.
2. Away from two and seven the semilinear descent of the monomial principal representation gives a unimodular local model. The residue-three issue is properly handled by the regular triples, rather than by invalid averaging by three.
3. The only nonfinite local monodromy in the coefficient system has torsion-free coinvariants because \(1+\theta\) is a unit. The integral parabolic pairing is perfect by saturated image and Poincaré–Lefschetz duality.
4. The seven-adic separating collar is acyclic: the relevant eigenvalues of orders three and seven cannot cancel. Its first side gives a hyperbolic plane.
5. On the other side the cocycle values \(0,e,-e\) satisfy the relation. The indicated primitives have second coordinates \(1/(1+\theta)\) and \(-1/(\theta_m-\theta)\). The relative cup formula gives
   \[
   b_m=\frac{\theta_m+1}{(\theta+1)(\theta_m-\theta)}.
   \]
   This agrees with the relative-pairing convention of [Dettweiler–Wewers, Theorem 2.5](https://arxiv.org/pdf/math/0411119#page=12), after switching from right to left cocycles.
6. The ratio \(b_2/b_3\) reduces to \(5\bmod7\). Its negative is a square, so the two norm planes cancel in the Witt group. The constant multipliers on the two planes are the same because their Fourier vectors each have Hermitian norm seven.
7. The resulting seven-adic form is \(3\mathbb H+\langle2\rangle\). The cubic trace of the last line is \(\mathbb H+\langle6\rangle\); \(-3\) is a square in \(\mathbf Q_7\). The trace form is therefore the desired one at seven. Reciprocity determines the remaining dyadic Hasse invariant.

This resolves the actual fixed-form comparison rather than merely appealing to an existence theorem for some variable \(F\)-form.

### Alternative proof: use the discriminant of the actual surface

There is a shorter way to prove the desired realization, and it yields more than a change of the abstract polarization.

Work at a very general parameter and put
\[
\Lambda=H^2(X_c,\mathbf Z)/\mathrm{torsion},\quad
S=\Lambda^\sigma,\quad L=S^\perp .
\]
The moving lattice \(L\) has rank \(42\). Use \(L_{\mathbf Q}^-\) for the negative eigenspace of \(R\), and denote its actual intersection form by \(q_-\).

At every odd prime other than seven the rotation average is integral. The lattice \(L\) is therefore unimodular there, and so is its orthogonal anti-fixed summand for \(R\): the denominators of \(R\) and the two projectors are powers of two.

At seven the following observation is decisive. On \(T(X_c)^\sigma\), the operator \(D_8\) is **the identity**. Indeed the invariant elliptic system is the Steinberg multiplicity tensored with the elliptic sign representation. The off-diagonal adjacency of the nine-letter representation acts by \(-1\) on Steinberg, and the elliptic involution acts by \(-1\). Their product is \(+1\).

By the generic invariant rank calculation above, the orthogonal algebraic part is generated rationally by \(K_X\) and the exceptional curve \(E\), with matrix \(\operatorname{diag}(6,-2)\). It is unimodular locally at seven. Hence \(D_8\) induces the identity on the discriminant group of \(S_{\mathbf Z_7}\).

The primitive orthogonal sublattices \(S,L\) in the unimodular ambient lattice have opposite discriminant groups, glued by the ambient lattice. This implies that \(D_8\) also acts trivially on the discriminant group of \(L_{\mathbf Z_7}\). The assertion uses only preservation of the two summands and their duals by the integral self-adjoint correspondence: the gluing graph is preserved. It does not require \(D_8\) to be an isometry.

Likewise \(\sigma\) acts trivially on that discriminant group. Since \(\Phi_7(\sigma)=0\) on \(L\), the group is killed by seven. Thus \(\Gamma\) is zero on it and \(R=(1+\Gamma)D_8/8\) is the identity on it.

But \(R=-1\) on \(L_{\mathbf Z_7}^-\). Since two is invertible at seven, the latter summand has trivial discriminant group.

We have proved that \(q_-\) has a unimodular lattice at **every odd prime**, including seven. Its rank is \(21\), its signature \((2,19)\), and its rational determinant square class is consequently either \(-1\) or \(-2\). Choose \(a=1\) or \(2\) so that \(aq_-\) has determinant class \(-2\). At every odd prime it then has the same rank and determinant as the primitive degree-two K3 lattice and is unimodular. The real signatures agree, and reciprocity gives agreement at two. Hasse–Minkowski finishes the proof.

Crucially, both scales can be obtained by correspondences on \(X_c\) itself:
\[
T=\frac{1+\Gamma}{2},\qquad T^\dagger T=2.
\]
If the required scale is two, replace the negative summand by its image under \(T\), and replace its projector by \(T e_-T^{-1}\). If it is one, retain the original negative summand.

**Thus there is a rational algebraic projector on \(X_c\) whose image, with the inherited surface intersection form, is isometric to the primitive rational degree-two K3 space.** The other scale similarly gives the rational degree-four space.

The period realization then follows by the marked [K3 period theorem](https://doi.org/10.1007/BF01390067). The absence of additional rational Tate classes gives Picard number one; the ample sign can be chosen. This is stronger than the stated warning about changing the ambient polarization, but it still does not algebraize the mixed Hodge isometry.

## 6. Parameter monodromy and the cone comparison

The cocycle prescription in §9 is consistent. With loop traversal left to right and coefficient matrices inverse to parallel transport, the positive twist conjugates the inside loops by their ordered product. The coefficient path \(r_*/v\) gives the compensator \(1\otimes A_0N\) around \(v=0\); the twist around \(v=1\) has trivial coefficient path. This is the left-convention version of [Dettweiler–Wewers, Lemma 2.2 and equations (7)–(8)](https://arxiv.org/pdf/math/0310139#page=7).

The three spectra on the **\(c\)-line**, not the \(v\)-line, are correct:
\[
\begin{array}{c|c|c}
c & \text{spectrum} & \text{order}\\ \hline
0 &1,\omega^{\pm1},\zeta^{\pm2i},\zeta^{\pm3i}&21\\
1 &1^3,(-1)^4&2\\
\infty&1^3,(\zeta^i)^2,(\zeta^{-i})^2&7.
\end{array}
\]
At zero the first collar side gives the two cubic characters, and the second gives the five surviving seventh characters. At infinity the trivial principal zero-character has multiplicity three, and the two remaining Kummer twists give two dimensions each. At one the four vanishing lines in each nonconstant rotation character account for the negative eigenspace. Finite local monodromy also follows from the definite conjugates.

The centralizer sum \(7+25+17=49\) is correct, versus \(51\) for linear rigidity. Checking the actual exponent lists of `research/proofs/ix-hyper-params.md` gives projective orders \((84,2,35)\) and \((21,2,28)\). The order-21 spectra already exclude the stated direct pullbacks in one direction; the factors of four exclude the other direction.

### Common finite pullbacks

The stronger cone argument works, subject to its stated scope of **flat polarized period identifications up to similarity**.

- The active representation stays absolutely irreducible on finite-index subgroups by the prime-dimensional Clifford argument in the manuscript. The finite-image alternatives contradict irreducibility of an indefinite orthogonal representation.
- The integral parabolic lattice and the two compact embeddings imply discreteness at the active real place.
- The extended period image is compact. Its full inverse image in the domain is the closure of the lifted period map. Equivariance accounts for every translate, and finite local monodromy permits taking the limits over missing points.
- For the irreducibility of the lifted analytic curve, one can argue that a countable collection of proper analytic components would pull back to a countable collection of discrete sets on the connected source unless one component already contained the entire image.
- The stabilizer has zero Lie algebra. Indeed [André, §5, Theorem 1](https://www.numdam.org/item/CM_1992__82_1_1_0.pdf#page=12) applies to the geometric polarizable variation, and Zarhin identifies the derived generic group. Connected monodromy has nonzero active projection, normal in the simple active orthogonal Lie algebra. Consequently a stabilizer Lie algebra invariant under the active monodromy must be zero or everything. The full group cannot preserve a curve in a five-dimensional domain.
- The normalization quotient is a compact hyperbolic orbifold. The action is effective because the period lines span the active representation; a projective transformation fixing all these lines would have to be scalar.

The local order formula is
\[
m=\frac{n}{\gcd(n,e)}
\]
for target cone order \(n\) and coarse ramification \(e\). The orbifold Riemann–Hurwitz remainder is \((e-\gcd(n,e))/n\), including ordinary target points.

The source has negative orbifold Euler characteristic
\[
\delta_{\rm orb}=1-\frac1{21}-\frac12-\frac17=\frac{13}{42}.
\]
The target has a cone of order at least 21, and hence \(\delta_{\rm orb}\ge5/42\). Thus the coarse degree is at most two. A degree-two map would require each of the three distinct nontrivial source orders to occur at a branch point, whereas there are only two branch points. Hence the degree is one.

The normalized period quotient therefore has signature \((21,2,7)\). No source with a projective inertia order divisible by four can map to it in the required manner.

This proves the claimed family-level separation even when the two maps from the common cover differ. It does not preclude isolated coincidences, nor does it rule out transfers using auxiliary variations not identified with this active period curve.

## 7. Subgroup quotients and concealed copies

The automorphism-group argument passes.

All holomorphic one-forms of \(W_c\) descend from \(M\). A finite-index subgroup of the fibre monodromy contains powers of the nontrivial transvection and its \(A_0\)-conjugate, whose fixed lines are distinct. This excludes fibrewise invariant holomorphic differentials, including in the elliptic summand. A differential pulled back from the function field of the base cannot have a pole there if the pullback is regular, even at multiple fibres.

The Albanese Stein factorization therefore recovers the base. The Hurwitz bound for genus seven is attained by \(G\). On the generic fibre the trigonal map \(w\) is unique since two independent trigonal pencils would give genus at most four. Its discriminant is
\[
d^3w^{14}(4w^7-27d(w^7+1)^2).
\]
There are two total and fourteen simple branch values. There is no nontrivial deck group. The remaining base-coordinate automorphisms of this trigonal map are precisely the indicated rotations and inversion. This proves the asserted full birational automorphism group.

For subgroups of the product:

- Cyclic rotation projections force even multiplicity by pairing opposite characters.
- A reflection projection makes the multiplicities independent of the dihedral index and then of the principal index by Galois conjugacy.
- With full dihedral projection and a nonzero matched multiplicity, the kernel in the second factor is trivial. The subgroup is the graph of a surjection onto \(D_{14}\). The split normalizer is the only possibility. Its restriction contains all three two-dimensional dihedral types, with one repeated.

The order-56 subgroup exclusion can be stated particularly simply: the two distinct Sylow-two subgroups of \(G\) generate the whole group, so a proper subgroup of order 56 has a unique Sylow two and equals its affine normalizer. Its abelianization is cyclic of order seven.

If all nine multiplicities are present, the holomorphic multiplicity calculation above gives at least eight holomorphic forms. In particular no subgroup quotient with \(p_g=1\) retains the matched sector.

The rank table for concealed copies also checks out. The remaining possible rank-seven row has infinity spectrum \(1,\zeta^{j}[3],\zeta^{-j}[3]\), different projectively from \(1[3],\zeta^{i}[2],\zeta^{-i}[2]\). The everywhere-Hodge Hom argument gives a finite monodromy orbit because the corresponding weight-zero Hodge substructure is positive definite and lattice preserving. Clifford theory and Schur's lemma then give the stated contradiction.

The conclusion must remain restricted to subgroup quotients of this \(W_c\); it does not classify all dominant maps or all possible cycle supports.

## 8. Additional obstruction: the degree-two variation cannot descend to the original line

There is a local obstruction at **two** to putting the degree-two integral K3 lattice on this parameter variation. It is not an obstruction to the rational isometry of §5.

I give the details because this bears directly on whether the new quartic return mechanism can be applied independently to the Macbeath system.

Write \(E=F_{\mathfrak p}\) at two, the unramified cubic extension of \(\mathbf Q_2\). It contains the seventh roots of unity. Put \(E'=E(\omega)\), the unramified quadratic extension.

Use the monomial principal model over \(E\), choosing \(\chi\) or its inverse and identifying the residue field with \(\mathbf F_8\) so that the reduction of \(\chi(x)\) is \(x\). Its invariant symmetric pairing has matrix
\[
C_{xy}=
\begin{cases}
\chi(\det(v_x,v_y)),&x\ne y,\\
0,&x=y.
\end{cases}
\]
Let \(C^\#\) have the inverse-character entries. The determinant-ratio computation gives
\[
CC^\#=C^\#C=8I.
\]

At \(c=0\) use the two collar summands of §5. Denote the cubic-character two-space by \(A\) and the other five-space by \(D\). The order-three transformation \(T_0^7\) acts without invariants on \(A\) and trivially on \(D\).

### The pairing on \(A\)

Over \(E'\), \(A\) splits into opposite cubic-character lines. Each is the rank-one parabolic cohomology of a principal system twisted by one of the nontrivial cubic characters on the three-punctured first side.

Use the standard integral monomial lattice and its dual. Reduction of the parabolic cohomology is valid here:

- the order-three inertia is prime to two;
- the involution has four exchange blocks and one fixed letter, so its coinvariants are free;
- the collar matrix has no invariant even after reduction, since the cubic and seventh-order characters cannot cancel.

The dual integral parabolic pairing is consequently perfect.

Modulo two, \(C^\#\) has entries \(\det(v_x,v_y)^6\). Its image is the four-dimensional representation given by the tensor of the second and fourth Frobenius twists of the natural plane. This follows directly by expanding
\[
(XY'+YX')^6=(X^2Y'^2+Y^2X'^2)(X^4Y'^4+Y^4X'^4);
\]
the four evaluation monomials of degrees \(0,2,4,6\) are independent.

For this image the order-three eigenmultiplicities are \(2,1,1\); the involution has two regular blocks; after the cubic twist the collar still has no invariant. Its parabolic rank is therefore \(4-1-2=1\).

The image is free over the order-two group algebra, so the image/kernel sequences split for that inertia. The other two inertias present no exactness issue. With no global or dual invariants, the ordinary \(j_*\) exact sequence shows that the induced map of \(C^\#\) on the rank-one integral parabolic lines is nonzero modulo two, hence a unit.

Since \(CC^\#=8I\), the induced pairing of \(C\) on the two opposite parabolic lines has valuation exactly three. The alternating coefficient pairing of the opposite cubic eigenlines is a unit. Accordingly the rational two-space \(A\) over \(E\) is a norm plane for \(E'/E\) with coefficient of valuation three.

### Determinant parity of the full seven-space

On the second side the two opposite nontrivial character pairs are hyperbolic over \(E\), so their determinant valuations are even.

For the zero-character line of the principal factor take
\[
v=\sum_{x\in\mathbf F_8^\times}\chi(x)^3e_x.
\]
It is invariant under the split torus. Its principal norm is
\[
C(v,v)=7\sum_{z\in\mathbf F_8^\times}\chi(z)^3\chi(1+z).
\]
Choose a generator \(\alpha\) with \(\alpha^3=\alpha+1\) and put \(\xi=\chi(\alpha)\). The six nonzero summands give
\[
\sum_z\chi(z)^3\chi(1+z)
=2(\xi^3+\xi^5+\xi^6).
\]
The parenthesis reduces to one in \(\mathbf F_8\), so this norm has valuation one.

The rank-one parabolic coefficient pairing at exponent zero is the same cocycle calculation as §5:
\[
b_0=\frac1{1+\theta}+\frac1{2-\theta}
=\frac3{(1+\theta)(2-\theta)}.
\]
It is a dyadic unit. Hence the zero-character line has odd determinant valuation, and the full \(E\)-form \(b\) has
\[
v_E(\det b)\equiv1\pmod2.
\]

A compatible rational Hodge polarization on the very general \(B\) has the form \(\operatorname{Tr}_{F/\mathbf Q}(a b)\), by its Hodge endomorphism field. At two its determinant parity is \(1+v_E(a)\). A primitive degree-two K3 lattice has determinant valuation one. Therefore
\[
v_E(a)\equiv0\pmod2.
\]
In particular the cubic-character norm plane still has coefficient of **odd** valuation.

### The lattice contradiction

On restriction of scalars, the rational cubic-character space is six-dimensional over \(\mathbf Q_2\). Its form is a trace-norm pairing from \(E'\) with coefficient of odd valuation. The standard \(\mathcal O_{E'}\)-lattice has determinant valuation
\[
6(3+v_E(a))\equiv2\pmod4.
\]

Any lattice invariant under \(T_0^7\) on that space is a module over \(\mathbf Z_2[\omega]\), the unramified quadratic integer ring. Its relative index against another such lattice has even 2-adic valuation. Its determinant valuation is therefore still \(2\bmod4\).

If the entire primitive K3 lattice were invariant under \(T_0^7\), the integral projector
\[
\frac{1+T_0^7+T_0^{14}}3
\]
would split it orthogonally into the fixed part and this six-dimensional part. The latter would have nonnegative determinant valuation congruent to two modulo four, hence at least two. The whole lattice, however, has determinant valuation one. This is impossible.

Thus no degree-two primitive lattice in this rational variation is stable under \(T_0^7\). Scalar sign twists do not affect this lattice obstruction.

### Consequence for finite parameter changes

In the action on the orbit of any degree-two realization lattice, \(T_0^7\) fixes no element. Hence the orbit size is divisible by three.

An orbit of size less than seven is impossible: \(T_\infty\), of order seven, would act trivially. The relation of the triple would then identify elements of orders dividing 21 and two, forcing both to act trivially. This would give a fixed lattice, already excluded.

Consequently the lattice orbit has size at least nine. A finite parameter cover carrying the degree-two primitive variation has degree at least this orbit size.

If degree nine is attained, its permutation triple is necessarily the Macbeath passport again. Indeed \(T_0\) has three cycles of length three, \(T_\infty\) has a seven-cycle and two fixed points, and Riemann–Hurwitz forces \(T_1\) to have four transpositions. This is a necessary condition, not a construction of the lattice on that cover.

## 9. Hodge degree and the whole-threefold transfer obstruction

The preceding result is enough to exclude one tempting alternative application of IX.32a.

The orbifold Hodge degree of the active rank-seven system is positive by nonconstancy. At \(c=1\) the four negative vanishing lines are perpendicular to the limiting period, so the two-form character is trivial. The spectra alone then give the lower bound
\[
\delta_{\mathrm H}\ge\frac17.
\]
Indeed the other character fractions are in
\[
\left\{0,\frac13,\frac23,\frac27,\frac37,\frac47,\frac57\right\},
\qquad
\left\{0,\frac17,\frac67\right\}.
\]
The upper degree is integral and equals the orbifold degree plus the character fractions. The smallest possible positive difference is \(1/7\).

There is also a direct check that equality holds. The matched holomorphic form can be represented on the split cover by
\[
\Xi_c=u\,w\omega_E\wedge\frac{dt}{P(t)}.
\]
From the character calculation of §4, the squared fibre norm of \(w\omega_E\) grows like \(|s|^{2/3}\) at zero and \(|s|^{2/7}\) at infinity, with logarithmic growth at one. The total squared norm is, up to a fixed scalar,
\[
\int_{\mathbf P^1_t}|u|^2
 \left|\frac{dt}{P(t)}\right|^2
 \|w\omega_E\|^2_{cf(t)}.
\]
At \(c=0\), the order-seven pole dominates. With \(z=1/t\), the relevant integral scales as
\[
\int |z|^2\,\|w\omega_E\|^2_{c/z^7}\,dA(z)
\asymp |c|^{4/7}.
\]
The rescaled integral converges at both ends by the two fibre exponents. The simple poles and the remaining region contribute \(O(|c|^{2/3})\). At \(c=\infty\) the generic region gives squared norm of order \(|c|^{2/7}\); the limiting density is integrable at the three triple zeros as well as the poles. At \(c=1\) the nodal logarithms are integrable, with nonzero bounded limiting total norm.

Thus the section has orbifold orders \(2/7,0,-1/7\) at the three points, giving
\[
\delta_{\mathrm H}=\frac17,\qquad
(\alpha_0,\alpha_1,\alpha_\infty)
=\left(\frac57,0,\frac17\right)
\]
in the upper-extension convention.

For a degree-two realization on a parameter cover of degree \(d\ge9\), the orbifold Hodge degree is at least \(9/7>1\); a finite sign twist leaves it unchanged. The upper degree is therefore at least two. By [Fujino–Fujisawa, Theorem 2.15](https://arxiv.org/pdf/2304.00672), the relative canonical direct image of a smooth projective model is this upper extension. On a rational base the total threefold consequently has a nonzero holomorphic three-form. On a higher-genus base the conclusion is at least as strong.

**No such whole K3 threefold is uniruled.** Further finite parameter changes cannot improve this bound.

This rules out the uniruled-whole-threefold sufficient hypothesis of IX.32a for degree-two realizations of the Macbeath variation. It does not rule out algebraicity on a selected weight-three substructure or other geometric transfers.

## 10. What has and has not been transferred

The following distinctions should be maintained in the final manuscript.

| Construction | Status |
|---|---|
| Eight-valued correspondence on \(X_c\) | Explicit algebraic cycle |
| Two rank-21 projectors and cubic operators | Algebraic in cohomology |
| Degree-28 bitangent surface and its orbitals | Genuine geometric incidence |
| Transfer between \(X_c\) and \(Y_c\) | Explicit \((28,18)\) incidence and normalized transpose product |
| Correct degree-two intersection form on a projected copy in \(H^2(X_c)\) | Achievable by the discriminant and similarity argument above |
| Picard-one degree-two K3 with the resulting rational Hodge structure | Period realization |
| A cycle from that K3 to either auxiliary surface | **Not established** |
| Transfer from either rigid quartic family by a common finite parameter cover | Excluded by the period-curve comparison |

The last distinction is decisive. [Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852) concerns rational Hodge isometries between **two projective K3 surfaces**. It cannot be applied with \(X_c\) or \(Y_c\) as one of those surfaces. Even realizing the correct intersection form on an actual algebraic summand of \(H^2(X_c)\) does not change this hypothesis. The similarity results in [Varesco, Theorem 4.5 and Corollary 4.6](https://arxiv.org/pdf/2304.02519) have additional Kuga–Satake hypotheses and likewise do not supply the missing correspondence here.

The manuscript's proposed sufficient bridge is correct. If a cycle gives any nonzero map from \(T(S_c)\) to the matched sector, project it to one copy and call the result \(f\). Simplicity makes \(f\) an isomorphism onto that copy. The adjoint product \(f^\dagger f\) is invertible, its inverse is polynomial in it over \(\mathbf Q\), and
\[
(f^\dagger f)^{-1}f^\dagger
  (\sigma+\sigma^{-1})f
\]
is an algebraic nonscalar cubic operator on \(T(S_c)\). The degree-28 orbital gives the analogous formula on \(Y_c\).

This is a precise, genuinely geometric remaining problem, not a formal consequence of the Hodge realization.

---

**Overall correctness:** Correct in substance, with the covering-group wording corrected as in §1.

**Confidence:** 0.96. The central claims were checked independently, including the local arithmetic and cone comparison. The additional incidence formula, ambient polarization argument and dyadic obstruction are separate deductions above, not assumptions used to validate the original construction.
