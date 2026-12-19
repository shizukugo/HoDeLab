# IX.90a · IX.90 · Fixed cohomology of the smooth returns, integral defects, and maps out of the return

Independent check of [IX.90](../proofs/ix-return-powers.md), including the strengthened integral range.
**Verdict.** The fixed lattice, full orthogonal algebraic monodromy, rational orientation test, and the fourfold multiplication of the square defect in `research/proofs/ix-return-powers.md` are correct under its hypotheses. Replace the loss of 45 in the integral range by **no loss**: the transfer holds for every $k<t$. The actual range concerns the number of middle slots. Below I give also an integral endomorphism order, sharp first and second orientation corrections for the conductor-seven return, an exact higher-defect comparison for any prescribed finite range with sufficiently high choices, and a classification of positive-geometric-genus surface quotients. No priority claim. Nothing here assumes algebraicity of a Hodge determinant or nonvanishing of either conjectural primary defect.

I take the determinantal construction, the individual finite-cover assertions of IX.89 §§2–3, and the respective marked K3 inputs of IX.80b and IX.88 as inputs, not the dynamics of paths. All varieties are over $\mathbf C$. Fix $S$, a smooth connected projective K3 surface, and the actual integral correspondence. Use the full affine column parameter space of IX.89 and its nonempty open of smooth expected-dimensional incidence surfaces. Shrink to the embedded, finite-cover open when needed. Very general means outside countably many proper closed algebraic subsets of the indicated open. For the extra results involving higher twists, these choices are made **before** taking very general columns.

## 1. Lattice and generic Hodge structure

Write $A=H^2(S,\mathbf Z)$, $N=\mathrm{NS}(S)$, $T=N^\perp\subset A$. Put $L=H^2(Z,\mathbf Z)$ and
\[
 \Psi:A^2\longrightarrow L,\quad (x,y)\longmapsto p^*x+q^*y,\qquad
 F=\Psi A^2+\mathbf ZH',\qquad W=F^\perp.
\]
Here $A^2$ means two copies, not a tensor square. The ambient space $B=S^2\times\mathbf P^{r-2}$ has dimension $r+2$ and $r\ge3$. Fix the first $r-1$ bundle rows, i.e. the $E'=E_0\oplus L_1$ part of the columns, generally. Their incidence is a smooth threefold $Y\subset B$. The final row gives the hyperplanes from the embedding by $L_2\boxtimes\mathcal O(1)$, not necessarily the complete system on $Y$. The entry bundles can all be taken very ample: subtract the same very ample line first so that the residual bundles are generated, and use the resulting quotient of a sum of that line. This also works after the external projective twist. Transversality follows from generation, and nonemptiness follows by extending to a general matrix of nonzero second degree.

For a rank-$s$ ample bundle with smooth zero locus $D$ of dimension $m=b-s$ on a smooth projective $b$-fold $P$, the complement of its tautological divisor on the quotient projective bundle is smooth affine of dimension $b+s-1$. Over $P-D$ this complement is a locally trivial affine bundle of rank $s-1$ by normalizing the quotient to take value one on the section. The Stein homotopy dimension bound (e.g. [Hamm, *Zum Homotopietyp Steinscher Räume*](https://geodesic.mathdoc.fr/item/JRAM_1983__338_152496/)) and duality give
\[
 H^i(P,D;R)=H_c^i(P-D;R)=H_{2b-i}(P-D;R)=0\qquad(i\le m)
\]
for $R=\mathbf Z,\mathbf F_\ell$. Apply to $B,Y$ and $Y,Z$. In particular $Z$ is connected and $H^1(Z;\mathbf F_\ell)=0$ at every prime, whence $H_1(Z;\mathbf Z)=0$ by finite generation. Thus $H^3(Z;\mathbf Z)=0$, $L$ is free unimodular, and the restriction $H^2(B;\mathbf Z)\to L$ is primitive by the injections modulo all primes. This proves $F=\Psi A^2\oplus\mathbf ZH'$ as groups and integral Hodge structures, **not** as orthogonal lattices. The pairing on $F$ is nondegenerate by hard Lefschetz on $Y$ for the last hyperplane, and $W$ is primitive for this polarization. In particular
\[
 t=\mathrm{rk}\,W=c_2(T_Z)[Z]-47,\qquad \dim W^{2,0}=p_g(Z)-2.
\]
The lower bounds $p_g>2$, $t>50$ may be made arbitrarily stronger. Indeed $K_Z=\det(E)|_Z\otimes\mathcal O_Z(H')$, the determinant is an external product with both degrees growing, and sections on the first K3 pull back injectively by finiteness and surjectivity. Multiply by a nonzero second-factor section and an available nonzero kernel coordinate. In particular $W$ is not of Tate type. The Picard assertion alone also follows from [Spandaw, Theorem 2 and Remark 3](https://arxiv.org/html/alg-geom/9507006v1#Thmthm2): the bundle on $B$ is very ample, its full space of sections is the column space, and the off-diagonal Hodge number increases.

For the hyperplanes on $Y$ the compact incidence is a projective bundle over $Y$. Its parameter hyperplane restricts to zero on a fibre. [Deligne's global invariant cycle theorem, in the form of Charles–Schnell, Theorem 0.19](https://www.math.stonybrook.edu/~cschnell/pdf/papers/trieste.pdf#page=24), therefore gives fixed part exactly $F_{\mathbf Q}$. The projective dual is irreducible by the conormal incidence; it must be a divisor, since otherwise the smooth-hyperplane open has trivial fundamental group by transversality and $W=0$. At a general smooth point of that divisor there is one contact with invertible Hessian: the conormal projection is generically étale in characteristic zero, its tangent-image hyperplane determines the contact point by differentiation of the incidence equation, and its vertical tangent kernel at that contact is the Hessian kernel. This reasoning works for the ambient embedding even when its linear span is proper. A transverse parameter smooths the node with order one. Meridians normally generate by a bounding-disc argument and are conjugate. Picard–Lefschetz gives one orbit of reflection lines of square $-2$; their span is $W_{\mathbf Q}$ since the orthogonal is the fixed part.

Here is a check of density. A nonzero invariant complex subspace in $W$ pairs nontrivially with a root, hence contains it by the reflection formula and contains them all. The form is indefinite by the roots and $W^{2,0}\ne0$. A finite group would preserve a definite form, necessarily proportional by absolute irreducibility. The orbit of integral root lines is therefore infinite (a finite spanning set of such lines has finite orthogonal stabilizer), and some pair has absolute pairing $>2$, else pairings against a root basis bound the orbit. On that hyperbolic plane the reflection product generates a Zariski dense subgroup of its rotation torus. Hence the Lie algebra contains $x\wedge y$ for every such strong pair. Every root lies on a strong edge by transitivity. If $z$ is not orthogonal to $x$, its pairings with $(s_xs_y)^n x$ are unbounded in at least one direction, by the two reciprocal real eigenvalues and both nonzero components of $x$. The iterates stay in the strong component of $x,y$ since both reflections preserve that component of lines. Thus distinct components would be orthogonal and separately preserved by the group, impossible. Bracketing along paths gives all wedges, since each intermediate root has nonzero norm. This is the argument of IX.84 §4 with sign reversed. One reflection supplies the other component: the **complex algebraic** monodromy is $O(W_{\mathbf C})$. This is not a finite-index claim about an arithmetic group. The nonzero affine row parameter surjects on the projective subsystem's fundamental group; the larger smooth incidence family fixes $F$ and contains this monodromy. Further nonempty Zariski open restrictions still surject on fundamental groups.

By [Cattani–Deligne–Kaplan](https://arxiv.org/abs/alg-geom/9402009), a rational Hodge tensor at a very general point remains Hodge under continuation on the universal cover: clear denominators, discard the proper projected Hodge loci, and use the identity theorem on dominant components. Its orbit is finite by integrality and the positive definite Hodge metric on the real Tate classes for a flat polarization (use the signed Lefschetz decomposition, **not** the indefinite cup form on all of $L$). Thus it is fixed by $SO(W)$. This applies simultaneously to all powers, duals by the cup form, and any prescribed countable list of fixed factors. In particular
\[
 \mathrm{NS}(Z)=\mathrm{Pic}(Z)=\Psi N^2\oplus\mathbf ZH',\qquad
 \operatorname{End}_{\rm HS}(W_{\mathbf Q})=\mathbf Q,\qquad
 \operatorname{Hom}_{\rm HS}(W_{\mathbf Q},F_{\mathbf Q})=0
\]
and likewise in the opposite direction. Primitivity gives the integral assertion; $H^1(\mathcal O_Z)=0$. The endomorphism statement and polarizability imply that $W_{\mathbf Q}$ is simple. The very general Hodge group on $L_{\mathbf Q}$ is in fact $\mathrm{Hg}(A_{\mathbf Q})\times SO(W_{\mathbf Q})$: the Hodge circle lies in that product, projects densely in the rational algebraic sense to the first factor, and the stabilizer of all rational Hodge tensors contains the second. Equivalently, the tensor conclusions below may all be obtained without this stabilizer description.

## 2. Full integral range and all powers

For a partial matching of $s$ middle slots place the **whole** inverse form $\delta_L$ on each edge and an arbitrary tensor of $F$ on the unmatched slots. Write $J_s$ for the resulting integral span. These are diagrams of tensors, not necessarily of Hodge classes. The map from the direct sum of the corresponding tensor powers of $F$ with Tate twists into $L^{\otimes s}$ is injective with saturated image for
\[
                              s\le t+1.                                      \tag{1}
\]
Indeed reduce at an arbitrary prime, use the perfect cup form to evaluate on independent vector variables $x_1,\ldots,x_s$, and take the basic polynomial functions $(x_i,f_a)$ and $(x_i,x_j)$ for $i<j$, with $f_a$ a basis of $F$. In $L/F$ choose the first $s$ coordinate vectors if $s\le t$, and for $s=t+1$ all $t$ coordinates followed by their sum. Lift to $L$ modulo the prime. In any relation among the differentials at this tuple, the gradient in slot $i$, modulo $F$, is
\[
                         \sum_{j\ne i}c_{ij}\bar x_j=0.
\]
The other vectors are independent, also at two. Thus all edge coefficients vanish, then all singleton coefficients by primitivity. These polynomials are algebraically independent: translate to this point and subtract their constants; a lowest nonzero homogeneous part of a relation cannot vanish upon substitution of independent linear parts. This concerns **formal polynomials**, not their values on a finite field. The diagrams are distinct monomials and their multilinear polynomial representation is faithful. Independence modulo every prime proves (1). This is the scalar version of IX.88 §8, valid for non-Tate $F$ and without any discriminant restriction.

Rationally use $L_{\mathbf Q}=F_{\mathbf Q}\perp W_{\mathbf Q}$. By [Lehrer–Zhang, Theorems 2.1, 3.2 and Remark 2.2](https://ems.press/content/serial-article-files/44345), the $SO(W)$ invariants are spanned by contractions and by one volume with contractions on the remaining moving slots. Replace the inverse form on $W$ by $\delta_L-\delta_F$ with $\delta_F\in F_{\mathbf Q}^{\otimes2}$. Below $t$ slots the connected invariants are precisely $J_{s,\mathbf Q}$. All coefficients of a Hodge tensor in (1), collected for each matching, are themselves Hodge tensors: (1) is an injection of Hodge structures with the indicated twists. At arbitrary length, even when the diagrams have relations, the rational surjection onto the invariant space admits a Hodge splitting by semisimplicity. Thus Hodge coefficients suffice in all lengths. No separate algebraicity assumption on $\delta_F$ was made.

At $s<t$ the integral Hodge lattice is exactly the direct sum over matchings of the **integral Hodge lattices** on the unmatched $F$ slots. Decompose those by $F=A\oplus A\oplus\mathbf Z(-1)$, pull back from the indicated slots of $S$, and use $H'$ and the integral middle diagonal
\[
               \Delta_Z-[\mathrm{pt}]\times Z-Z\times[\mathrm{pt}].
\]
Unit, middle, and point projectors are integral algebraic correspondences and there are no Künneth Tor terms. Conversely a class on $S^k$ pulled up and pushed down using $p$ on all slots, and separately $q$ on all slots, is multiplied by $d^k,e^k$. These are coprime; over $\mathbf Q$ one nonzero degree suffices. Lower powers are recovered using unit slots and restriction to point slices. Consequently, in **all degrees**
\[
 \mathrm{HC}_{R}(Z^k)\iff\mathrm{HC}_{R}(S^k)\quad(k<t,\ R=\mathbf Q,\mathbf Z),
\]
with coprimality needed only for the integral downward argument. More generally the same summand comparison works for $s<t$ middle positions on any power, hence in codimension $c$ when $\min(c,2k-c)<t$. For independently very general parameters on a product base the moving groups are a product, even for distinct choices from the same family. Apply (1) separately to each repeated parameter and then use the **joint** Hodge coefficients on all remaining $S$ slots, not separate HC hypotheses on each block. This gives the corresponding mixed-product results, including plain $S$ factors; for descent one can use Bézout separately in each slot.

Let $\varepsilon$ be the unnormalized alternating tensor of an integral basis of $W$. It is primitive in $L^{\otimes t}$, spans a rational Hodge line of type $(t,t)$ by conjugate symmetry, and changes sign under a reflection. Thus it is not generated by the pairing sector. The exact rational criterion for arbitrary $k$ is
\[
 \mathrm{HC}_{\mathbf Q}(Z^k)\iff
 \mathrm{HC}_{\mathbf Q}(S^k)\ \text{and, if }k\ge t,\ \varepsilon\text{ is rationally algebraic on }Z^t.       \tag{2}
\]
Necessity uses the actual class in the indicated Künneth summand, not a rational projector presumed algebraic. This is a genuine additional **generator**, not a nonalgebraicity assertion.

In fact $\mathrm{HC}_{\mathbf Q}(Z^t)$ is equivalent to rational HC on **every** power of $Z$. For a projective K3 the Hodge group on $T_{\mathbf Q}$ is the orthogonal restriction of scalars if $E=\operatorname{End}_{\rm HS}(T_{\mathbf Q})$ is totally real, and the unitary one in the CM case ([Zarhin](https://doi.org/10.1515/crll.1983.341.193); [Varesco, §§2.1–2.2](https://arxiv.org/html/2203.09778v3#S2)). After splitting the field one gets respectively standard orthogonal factors of rank $m=\dim_E T_{\mathbf Q}$, or standard and dual pairs for general linear factors. Pairings and, only in the real case, the individual $m$-volumes generate. This descends by comparing spans over $\mathbf C$; the relevant rational invariant spaces are present by power $\max(2,m)\le21<t$. The transcendental projector on $S$ is algebraic rationally by subtracting the divisor inverse form and the nonmiddle terms. In the real case the rational $m$-volume sector is one-dimensional over $E$ (the sum of its conjugate lines after splitting); with the square actions known, one nonzero rational pure volume-sector class suffices. For the precise IX.80b example $m=7$ and the square actions are available rationally; for IX.88, $m=5$ and its integral theorem gives HC through four. The Picard numbers upstairs are respectively $3$ and $15$. Neither example disposes of its base determinant just by having a cubic action.

## 3. Arithmetic of endomorphisms and the square defect

Let $T_Z=\mathrm{NS}(Z)^\perp$ in this section (not the tangent bundle), let $M=T\oplus T$, and put
\[
 R=\operatorname{End}_{\rm HS,\mathbf Z}(T),\qquad
 R_e=R\cap R^\dagger,\qquad R_a=\operatorname{im}\bigl(\mathrm{CH}^2(S^2)\to R\bigr).
\]
Here $\dagger$ uses the cup form; in the totally real case $R_e=R$. The exact image of the integral Hodge correspondences on $S$ in $R$ is $R_e$. Indeed an element must preserve both $T$ and $T^\vee$, the latter equivalent to preservation of $T$ by the adjoint. Conversely unimodularity identifies $A$ with the gluing of $T,N$ along their discriminant groups: both projections onto the dual lattices are surjective by primitivity, and the quotient by $T\oplus N$ is the graph of an isomorphism. Transport the induced endomorphism of $T^\vee/T$ to $N^\vee/N$ and lift it to an endomorphism of the free group $N^\vee$ by lifting a basis's images. It automatically preserves $N$, and is Hodge since $N$ is Tate. This extends the given action to $A$. The kernel is $N\otimes N$ by rational orthogonality and primitivity, so the degree-four integral square defect $D_S$ is $R_e/R_a$ **additively**.

On $T_Z$ there is an exact sequence of groups and Hodge structures
\[
 0\longrightarrow W\longrightarrow T_Z\xrightarrow{\Psi^\dagger=(p_*,q_*)}M\longrightarrow0,
 \qquad T_Z\cap\Psi M_{\mathbf Q}=\Psi M.
\]
Indeed $L\to F^\vee$ is onto, and the functionals killing $\mathrm{NS}(Z)$ are exactly the two $T$ functionals and value zero on $H'$. The intersection uses primitivity of $F$. Rationally $T_Z=\Psi M\perp W$ after tensoring with $\mathbf Q$. Write
\[
 G=\Psi^\dagger\Psi|_M=\begin{pmatrix}d&u^\dagger\\u&e\end{pmatrix},\qquad u=Z_*|_T=q_*p^*|_T.
\]
Then
\[
 \boxed{\ \operatorname{End}_{\rm HS,\mathbf Z}(T_Z)
   =\{nI+\Psi C\Psi^\dagger:n\in\mathbf Z,\ C\in M_2(R)\}.\ }                   \tag{3}
\]
The parameters are unique. An endomorphism is scalar $n$ on $W$ by §1, with $n$ integral. Subtract that scalar; the difference vanishes on $W$ and has image in $\Psi M$ by the intersection calculation, hence factors as asserted. Conversely these formulas are integral. On the rational $\Psi M$ block the action is $nI+CG$, **not** $nI+C$; the product parameter is $(nn',nC'+n'C+CGC')$. The rational endomorphism algebra on $T_Z$ is $M_2(E)\times\mathbf Q$; on $L$ it also has the factor $M_{2\rho(S)+1}(\mathbf Q)$.

Restrictions from integral Hodge endomorphisms of $L$ are exactly (3) with $C\in M_2(R_e)$: apply the $s=2$ direct diagram decomposition, or extend the four entries individually. The kernel consists of integral products of divisors. Restrictions from integral cycles contain all (3) with $C\in M_2(R_a)$, by pullback of the four entries and the diagonal. This already yields the surjection $D_S^{\oplus4}\to D_Z$. Conversely for an algebraic restriction subtract $nI$ and compose on both sides with the algebraic maps $\Psi^\dagger,\Psi$; necessarily
\[
                             GCG\in M_2(R_a).                                \tag{4}
\]
No quotient-ring structure on $R_e/R_a$ is needed: elements of $R_a$ act on it by left and right multiplication since $R_a$ is a subring.

For the **marked** IX.80b Picard-one example write $U=2(b^2-9b)$, $V=26b$. The input there is
\[
 R=\mathbf Z\{1,U,V\},\quad
 R_a\supseteq\mathbf Z\{1,13U,2V\},\quad
 u=26b'=26-13U-6V.
\]
Indeed the nonscalar columns for $52b,26b'$ are $(0,2),(-13,-6)$. The resulting bound on $D_S$ is cyclic of order dividing $26$, not an assertion of exact order. The off-diagonal entries agree by self-adjointness. Their common action on $D_S$ is actually **zero**: the polynomial $X^3-5\cdot26X^2+6\cdot26^2X-26^3$ gives cube zero, and the endomorphism ring of a cyclic group of squarefree order has no nonzero nilpotents. Thus (4) forces $C\in M_2(R_a)$ if $(de,26)=1$. The integral algebraic order on $T_Z$ is exactly (3) with $R_a$ there, and
\[
                          D_Z\simeq D_S^{\oplus4}.                           \tag{5}
\]
The same conclusion holds whenever the pull-push matrix on each slot is invertible on the additive defect. IX.90's CRT choice works: set the original fibre degrees to $1\bmod 13H^2$ using point terms, take both resolution twists, both added powers on each factor, and the auxiliary exponent of IX.89 divisible by 13. The second Chern adjustments leave those residues modulo 13; at primes of $H^2$ the degree units persist as in IX.89. The extra avoidance conditions for $e,e_0$ against $dd_0$ occur at other primes. In any degree-four cohomology of $Z^k$ one gets $\binom{k}{2}$ copies of (5), by the integral algebraic Künneth projectors.

## 4. Integral orientation targets for the conductor-seven case

Here assume precisely the IX.80b return, with $d,e$ odd. No condition at 13 is needed in this section. The subtlety compared with the Tate fixed lattice of `research/reviews/ix-pfaff-powers-ref.md` §5 is that a mod-two diagram correction must lift to a **Hodge** diagram. In this example it even lifts to an algebraic one.

First $W$ is even by the Wu formula since $K_Z\in F$. The lattice $U_0=\Psi A^2$ is even, and unimodular at two. To see the latter, write $Z_*h=ah$ for the primitive $h^2=2$. The action of $u$ on $T^\vee/T$ is zero by the displayed cubic and this group having order two. By gluing $a$ is even. The characteristic polynomial of $Z_*|_A$ reduces to $X^{22}$ modulo two (the cubic to the seventh power times $X-a$). Moreover $Z_*$ is self-adjoint on all of $A_{\mathbf Q}$ since the field is totally real and $N$ has rank one. Thus $\Psi^\dagger\Psi$ on $A^2$ is invertible modulo two. From Noether's formula and IX.89 §2 we have $2K_Z^2-[Z]^2\equiv0\pmod{12}$. But
\[
 [Z]^2=2de+\operatorname{tr}(Z_*^\dagger Z_*|_A)=2de+a^2+7\cdot26^2\cdot13\equiv2\pmod4,
\]
since $\operatorname{Tr}_{E/\mathbf Q}(b'^2)=13$. Hence $K_Z^2$ is odd. Orthogonalizing $H'$ off $U_0$ at two gives a vector $v$ of odd norm: $K_Z-v$ belongs to the even $U_{0,(2)}$. It follows that $F$ and $W$ are unimodular at two and $t$ is even.

Over $\mathbf Z_{(2)}$ the $U_0$ projector $\Psi(\Psi^\dagger\Psi)^{-1}\Psi^\dagger$ is algebraic: the inverse on $A^2$ is a polynomial by Cayley–Hamilton with unit determinant, and each matrix entry is an algebraic correspondence. Adding $v\otimes v/v^2$ gives the $F$ projector. Thus $\delta_W=\delta_L-\delta_F$ is algebraic there. Sum the products of $\delta_W$ over all perfect matchings of $t$ slots. Modulo two this is $\bar\varepsilon$: it is alternating since equal arguments cancel in swapped pairs or pair to zero, and on a symplectic coordinate basis exactly one matching survives. It vanishes on the fixed directions. Clear odd denominators, both in cycles and diagrams, to get an integral algebraic $j\in J_t$ with $j\equiv\varepsilon\pmod2$. Write $H_s=\operatorname{Hdg}_{\mathbf Z}(L^{\otimes s})$, $J_s^H=H_s\cap J_s$. Then
\[
 \boxed{\quad D=(\varepsilon-j)/2,\qquad H_t=J_t^H\oplus\mathbf ZD.\quad}         \tag{6}
\]
Indeed any reflection in a vanishing root fixes $J_t$ and negates the volume, so subtracting its action on an integral tensor bounds the volume coefficient by a half-integer. Use primitivity of $\varepsilon$ and (1). Thus $H_t/(J_t^H+\mathbf Z\varepsilon)=\mathbf Z/2$ exactly. Integral HC on $Z^t$ is equivalent to integral HC on $S^t$ and algebraicity of this **corrected** class; merely giving the pure integral volume does not generate the full lattice by these products.

There is a further, explicit correction at $t+1$. Put $P=\mathrm{NS}(Z)$ and $P^+=F^\vee\cap P_{\mathbf Q}$ inside $F_{\mathbf Q}$. Let $e_i(b)$ insert $b$ in position $i$ into $\varepsilon$ with sign $(-1)^{i-1}$. The rational Hodge determinant sector at $t+1$ is $\bigoplus_i e_i(P_{\mathbf Q})$, since the sole extra slot must be fixed and of type $(1,1)$. Its pure integral intersection is
\[
 E_{\rm sat}=\sum_i e_i(P)+\left\{\sum_i e_i(b):b\in P^+\right\}.
\]
Indeed split $L=W\oplus U'$ as groups via $L\to F^\vee$. For $\sum_i e_i(b_i)$ the components with one $U'$ slot force every $b_i\in P^+$. Write $u(b_i)=b_i+w_i$ for the corresponding lift to $U'$, $w_i\in W_{\mathbf Q}$. In the remaining all-$W$ component the coefficient of a basis word with the same letter repeated in positions $i,j$ and all the others once is up to sign that coordinate of $w_i-w_j$. Thus all $w_i-w_j\in W$, equivalently $b_i-b_j\in P$ by primitivity. A common insertion sum is integral since replacing $b$ by $u(b)$ has no effect by alternation in dimension $t$.

Projection of $H_{t+1}$ along rational diagrams onto this sector is exactly $\frac12 E_{\rm sat}$. The upper bound is again reflection subtraction. For the lower bound $P^+/P$ is odd since $F$ is unimodular at two. Thus every member of $E_{\rm sat}$ agrees modulo $2E_{\rm sat}$ with a sum of ordinary insertions, whose halves lift with the algebraic correction in (6). The kernel is $J_{t+1}^H$ by (1). In particular
\[
 H_{t+1}/\bigl(J_{t+1}^H+\text{insertions of }P\text{ into }D\bigr)\simeq P^+/P.
\]
Writing $p_*H'=b_1h$, $q_*H'=b_2h$, $\mu=H'^2$, this last group is the cokernel of
\[
 \begin{pmatrix}d&a&b_1\\a&e&b_2\\2b_1&2b_2&\mu\end{pmatrix}.
\]
Indeed test a rational linear combination of $p^*h,q^*h,H'$ against the two full $A$ copies and $H'$ using the divisibility one of $h$ in $A$. It is **not** the full discriminant group of $F$. These are exact quotients by specified products, not lower bounds on actual cycle-class defects.

## 5. Higher defects: extracting coefficients by a smooth specialization

Here is a different application of the freedom of high twists. For $P=S,Z$ let $\mathcal D_j(P)$ be the integral Hodge defect **in the middle tensor** $H^2(P,\mathbf Z)^{\otimes j}$, i.e. modulo integral algebraic classes in this summand. These are finitely generated abelian groups, possibly with free part; $\mathcal D_0=\mathcal D_1=0$, $\mathcal D_2=D_P$. Integral middle projectors allow taking this quotient independently of every other multidegree.

**Claim.** Fix any finite $K$. For the marked conductor-seven input one can choose the IX.89 construction sufficiently high, still with coprime degrees and (5), so that $t>K$ and for every $s\le K$
\[
 \boxed{\quad \mathcal D_s(Z)\ \simeq\ \bigoplus_{M,\lambda}\mathcal D_{b(\lambda)}(S).\quad}          \tag{7}
\]
Here $M$ runs over partial matchings of the $s$ labeled slots; $\lambda$ assigns $p,q,H'$ independently to the unmatched positions, and $b(\lambda)$ counts the $p,q$ labels. An entry is sent by its indicated pullbacks, $H'$ insertions and whole middle diagonals. The same assertion holds for **any** fixed K3 with $C=0$, and under the local matrix hypothesis below for general inputs. For instance (7) gives $8\mathcal D_3(S)\oplus12D_S$ in three middle slots, and $16\mathcal D_4(S)\oplus32\mathcal D_3(S)\oplus48D_S$ in four, where coefficients denote direct sums. This does not presume that square products generate the integral Hodge lattice on the K3 powers. It gives the corresponding defects in all multidegrees with at most $K$ middle positions on arbitrarily high powers. The construction depends on $K$; the full-range HC equivalence in §2 does not require these extra choices.

**Arithmetic hypothesis.** Let $\Sigma$ contain the finitely many torsion primes of $\mathcal D_j(S)$, $j\le K$, and include 2 and 13. Require $G_A=\Psi^\dagger\Psi$ on $A^2$ to be invertible modulo every prime of $\Sigma$. Rationally it suffices that $G_A$ be nonsingular, which can always be obtained for fixed $K$ and fixed input by the choices below in the two asserted examples. In general nonsingularity on the full $A^2$ is an extra condition here; it does not follow just from nondegeneracy of $F$.

For $C=0$ choose fibre degrees $1$ and all twists zero **modulo** these primes, so that the middle action vanishes there. For the conductor-seven example use the same twist divisibilities, leaving the original middle action $R_0=C_*|_A$ unchanged modulo these primes. It is self-adjoint. Choose nonzero degree residues $d,e$ with $de$ not an eigenvalue in the prime field of $R_0^2$. This makes $G_A$ invertible. At two this was proved in §4. At $3,5$ the cubic $X^3-5X^2+6X-1$ has no root modulo the prime, so the squares of the three scaled roots are not in the prime field either; only the divisor eigenvalue must be avoided. At primes $\ge7$ there are at most four forbidden values and at least six nonzero choices. Implement the degree residues by point terms; in the conductor-seven case $H^2=2$. For $C=0$ make the degrees one also modulo $H^2$. Take both initial twists, all added powers and the auxiliary exponent divisible by the product of $\Sigma$; all changes in the middle second Chern component then vanish modulo $\Sigma$. The CRT avoidance for coprimality from IX.89 is at the remaining primes. This is an existence argument even if the torsion supports for higher K3 powers are not known numerically.

**Specialization.** A global integral flat section on the smooth incidence family of powers that is algebraic at a very general point is algebraic at every smooth fibre. In this use the sections come explicitly from $F$ and $\delta_L$. Parametrize a signed integral sum of cycles by products of the relative projective Hilbert schemes; discard the images of all nondominating components, countably many proper closed sets. A component through the chosen cycles then dominates properly. Pass to its resolution if needed. The universal flat families give constant cohomology classes under local transport, by restriction of their cycle classes (flatness gives the fibre fundamental cycles). Equality with the given global flat section therefore persists, and properness supplies a point over the desired fibre. No division by the degree of a parameter cover is used. One may specialize within the smooth incidence open, without retaining finiteness of both projections.

**The test fibre.** Fix a smooth ample curve $C_0\subset S$ and take $6\lfloor K/2\rfloor+2$ disjoint copies $C_i=C_0\times\{y_i\}\subset S^2$. Prescribe on each the kernel line $\mathcal K_i\subset\mathcal O_{C_i}^{r-1}$ of degree $-l$ or $-(l+1)$, using a basepoint-free pencil in either sufficiently large degree. A smooth special $Z_*$ containing these curves with exactly these kernel lines exists. Here are the jet details. For each bundle summand require the column map to kill $\mathcal K_i$ on each $C_i$. These are sections of the kernel sheaf of the restriction to $\operatorname{Hom}(\mathcal K_i,E|_{C_i})$. Before taking high twists the rank and curves can be fixed. The sheaf contains the ideal of the union times the full column bundle, and on the curves the allowed values are all maps from $\mathcal O^{r-1}/\mathcal K_i$. Serre vanishing and generation after the twists give surjectivity on values of this latter bundle and arbitrary normal first derivatives at a point from the ideal times the column bundle (use the quotient by the square of the ideal). Away from the curves there is full generation. These conditions can be included in the two-factor high twist bounds of IX.89 §2. Along a curve, failure of injectivity of the rank-$(r-2)$ quotient map into the rank-$r$ target has codimension three, so is absent. Given injectivity, the normal derivative to the determinantal locus is an arbitrary map from a three-dimensional normal space of the curve in $S^2$ to the two-dimensional $\operatorname{Hom}(\mathcal K_i,\operatorname{coker}\phi)$; nonsurjectivity has codimension two and is absent on the curve. Off the curves use ordinary transversality and avoidance of the codimension-six rank locus. The incidence thus gives the required smooth fibre.

The curve classes have identical $p_*,q_*$ values $[C_0],0$, and $H'\cdot C_i=l$ or $l+1$. By adjunction
\[
 C_i^2=2g(C_0)-2-c_1(E)\cdot C_i-H'\cdot C_i.
\]
Use two copies of consecutive degrees to obtain a divisor $z=C_{l+1}-C_l$ orthogonal to $\Psi A^2$ with $(z,H')=1$. For each potential pair of slots take two fresh disjoint triples, one of each degree. On a triple of degree $j$ put $X_j=C_1-C_2$, $Y_j=C_1-C_3$ using its own three members. They kill all of $F$, and $(X_j,Y_j)=C_1^2$. Hence
\[
 X=X_l+X_{l+1},\qquad Y=Y_l-Y_{l+1},\qquad (X,Y)=1.
\]
The pairs so obtained are mutually orthogonal across distinct triples of tests. This construction avoids dividing by any orthogonal diagram Gram determinant, in particular by $t$.

**Extraction.** Surjectivity in (7) follows already from (1). If an integral diagram combination is algebraic, specialize it to $Z_*$. In terms of middle tensors choose one matching of maximal edge count. Test each specified edge's endpoints against its own $X,Y$ by divisor intersection and integration. Every singleton there vanishes, a cross-edge gives zero, and maximality forces exactly that matching. The result is the whole algebraic tensor of unmatched coefficients in $F$. Use $(z,-)$ for an $H'$ label. For the two $A$ labels apply the two components of
\[
 G_A^{-1}\bigl(\Psi^\dagger(-)-(z,-)\Psi^\dagger H'\bigr).
\]
These kill $H'$ and are the two genuine retractions on $\Psi A^2$. They are algebraic over $\mathbf Q$ and over $\mathbf Z_{(\ell)}$ for $\ell\in\Sigma$, by Cayley–Hamilton. The Gram entries are the same on this fibre by constancy of the column class. This extracts each coefficient as an algebraic class with those coefficients. Subtract the resulting algebraic diagrams and descend on the edge count. Rational extraction shows the kernel in (7) is torsion and local extraction kills it at every possible torsion prime. This proves (7).

## 6. Birational geometry and arbitrary surface targets

Here is a further consequence that uses the full freedom of the two-point jets, but no higher-tree assertion. Take twists large enough that $\det E$ separates any six distinct points of $S^2$ (bounded-length Serre vanishing suffices). Use the single-cover facts of IX.89 §3: $p,q$ finite of degrees $d,e>1$, each has irreducible branch with general inertia a transposition and symmetric monodromy. The following holds for **one very general column choice, simultaneously for all targets**, not just a prescribed countable list of targets.

**Theorem.** Every dominant rational map $f:Z\dashrightarrow Y$ to a smooth projective connected surface with $p_g(Y)>0$ is either birational, or factors through exactly one of $p,q$ by a dominant rational map $S\dashrightarrow Y$. In the latter case $p_g(Y)=1$ and $Y$ is birational to a K3. In particular every dominant rational self-map of $Z$ is the identity. Its only dominant **morphisms** to K3 surfaces are the two projections up to isomorphism of the target. For coprime $d,e>1$ the degree-$d$ and degree-$e$ dominant rational maps to K3s are exactly those same two possibilities in their respective degrees. This does not claim that every rational map of a K3 to another K3 is regular.

### 6.1. The moving canonical system

The canonical system separates six distinct points of $Z$: use sections of $\det E$ and multiply by a kernel coordinate nonvanishing at all six. The subsystem $W^{2,0}\subset H^0(K_Z)$ has codimension two and gives a birational map. Indeed its base locus has at most two points. If it did not separate general points one could choose three disjoint pairs with equal projected points. Suitably scaled differences of the two evaluation functionals of each pair give three independent vectors in the two-dimensional annihilator of the subsystem, a contradiction. This covers a positive-dimensional general fibre as well.

Use the graph pullback $f^*:H^2(Y)\to H^2(Z)$, a Hodge map agreeing with ordinary pullback on holomorphic forms; the latter is injective by dominance. If its rational image has nonzero projection to $W$, simplicity and the absence of any map from $W$ to $F$ imply that the image contains $W$ (split polarizable Hodge structures). Thus the moving canonical subsystem factors projectively through $f$ and $f$ is birational. Compare the canonical-map argument for complete intersections in [Caucci–Cho–Rizzi, Proposition 2.3](https://lematematiche.dmi.unict.it/index.php/lematematiche/article/download/1509/1034/5030#page=4). For a self-map the action on $W$ is scalar by §1, necessarily nonzero by injectivity on holomorphic forms. The induced map fixes the birational projective system pointwise, hence is the identity. For a map of degree $m>1$ the whole graph image lies in $F_{\mathbf Q}$. It remains to rule out mixed fixed forms and then to establish actual factorization, not just a statement about cohomology.

### 6.2. Spreading the maps, including varying targets

Let $B_0$ be the open column parameter base for the embedded smooth finite maps above. All targets and graphs can be parametrized by countably many finite-type families: embed a smooth projective target in some $\mathbf P^n$, use its Hilbert scheme and the relative Hilbert scheme of graphs in the product with the universal $Z$. Restrict to smooth connected targets of positive geometric genus and integral graph surfaces with projection degrees $1,m>1$. These are constructible conditions, using the intersections with the squares of the two ample polarizations: positivity gives dominance and the ratios with the polarization degrees give the generic degrees. Stratify into smooth connected locally closed pieces which either have nondense image in $B_0$ or are submersive to $B_0$ (generic smoothness and Noetherian induction). Discard the closures of the former images. Thus **each** given map over a remaining parameter lies in a smooth dominant stratum $D\to B_0$ of the latter kind.

On such a stratum write $\pi:\mathcal Z\to D$, $\pi':\mathcal Y\to D$ for the two smooth projective families. Their relative universal graph is flat with integral fibres, birational over $\mathcal Z$, and gives a dominant rational map $f:\mathcal Z\dashrightarrow\mathcal Y$ of degree $m$. There is an open $\mathcal Y^\circ$ meeting **every** fibre densely over which it is represented by a finite étale cover $\mathcal Z^\circ\to\mathcal Y^\circ$ of degree $m$, with $\mathcal Z^\circ$ open in $\mathcal Z$. Indeed the graph projection to the normal $\mathcal Z$ is an isomorphism on its finite locus by proper birationality. On each graph fibre this covers the general point, since the projection there is birational. Over a general point of each target fibre all $m$ branches lie there and are étale in that fibre, hence on total spaces by the smooth projections to the same base. Remove the image of the bad locus by properness. This also verifies fibrewise agreement of the rational map with the specified graphs.

The images of $H^2$ under the graph pullbacks form a sub-local system $I$ by flatness of the relative graph class on the smooth product. Fibre classes are the restrictions of the total graph class since the graphs are flat over $D$. By §6.1 at a very general column fibre the image lies in $F_{\mathbf Q}$, hence it does so everywhere on this stratum by flatness. It is a constant subspace of that constant Hodge structure. Choose any nonzero element of $I^{2,0}$, written on each fibre as the restriction of the **same** form
\[
 \Omega=(p,q)^*\omega,\qquad \omega=a\,\mathrm{pr}_1^*\sigma+b\,\mathrm{pr}_2^*\sigma
\]
on the total space, where $\sigma$ is a nonzero two-form on $S$ and $a,b\in\mathbf C$. Such an element exists since $p_g(Y)>0$. Its restriction is the pullback of a holomorphic form on every corresponding target fibre by strictness of Hodge maps.

Let $\Gamma=m^{-1}\operatorname{Tr}_f\Omega$ on $\mathcal Y$, i.e. average the pullbacks by the local inverse branches. It is a regular two-form. To see this, resolve the graph and use the proper generically finite map to the smooth target. Over the general point of any divisor this map is finite; at general ramification points the analytic coordinates are $y_1=x_1^r$, $y_i=x_i$ for $i>1$, by generic smoothness on the ramification and absorbing the local unit. The expansion of a regular form in target differentials has powers of $x_1$ bounded below by $1-r$; the sum over the roots retains only powers divisible by $r$, hence no negative ones. Extension across codimension two gives regularity. The rational pullback $f^*\Gamma$ is regular on $\mathcal Z$ by properness over $D$ and extension in codimension two. On every fibre it agrees with $\Omega$ since there the latter is a pullback. Consequently
\[
                    \Omega=f^*\Gamma+\pi^*\eta                              \tag{8}
\]
for a two-form $\eta$ on $D$. Indeed a two-form restricting to zero on fibres, modulo base two-forms, is a section of $\pi^*\Omega_D^1\otimes\Omega^1_{\mathcal Z/D}$; it vanishes by $H^0(Z,\Omega_Z^1)=0$. Connectedness then descends the remaining form. The use of the **total** trace is important: one cannot simply assume a varying target's fibre two-forms are decomposable two-forms on its total space.

### 6.3. Two inverse branches exclude a mixed form

At a general target point in a fibre choose two distinct inverse points $z,z'$ in $\mathcal Z^\circ$, where the vertical two-form is nondegenerate. Given a tangent vector to $D$, its lift at either point orthogonal to the vertical tangent under $\Omega$ is unique because the vertical restriction is nondegenerate. By (8) the two lifts map under $df$ to the **same** $\Gamma$-orthogonal lift at the target. Therefore the values of $\Omega$ on any two such lifts of base tangents must be the same at $z$ and $z'$; the base correction is identical.

Assume $ab\ne0$, so $\omega$ is symplectic on $S^2$. At $z$ the vertical tangent identifies with a symplectic plane $P_z\subset T_{(p,q)z}S^2$. Its symplectic perpendicular is a symplectic plane mapping isomorphically onto the normal quotient. For an orthogonal lift the image under $d(p,q)$ is exactly the representative in that perpendicular of the normal motion of the embedded surface. Normal motions at $z,z'$ are independently arbitrary: in the rank-$(r-2)$ chart the two Schur-complement entries vary freely by evaluation of columns at the two distinct points, and $D\to B_0$ is submersive. Choose two base tangents whose normal motions at $z$ are represented by a pair of nonzero symplectic pairing in $P_z^\perp$, and both zero at $z'$. This contradicts equality of the two lift pairings. Thus $ab=0$ for **every** nonzero element of $I^{2,0}$; a vector space contained in two distinct lines lies in one, so $p_g(Y)=1$ and the pullback is pure. Interchange the roles if necessary and scale to $\Omega=p^*\sigma$.

### 6.4. From a pure form to descent of the map

By (8), $p^*\sigma=f^*(\Gamma+\pi'^*\eta)$ on total spaces. On the off-diagonal ordered pair cover
\[
 \mathcal R=(\mathcal Z^\circ\times_{\mathcal Y^\circ}\mathcal Z^\circ)-\Delta
\]
the two maps $p_1,p_2$ to the fixed $S$ have equal pulled-back symplectic forms. Each component maps finite étale surjectively to $\mathcal Z^\circ$ on each projection, and both $p_i$ have rank two generically. Equality of the forms identifies the differential kernels. Thus the image closure of $(p_1,p_2)$ from each component is a **fixed irreducible surface** $C\subset S^2$ generically finite over each factor, by characteristic zero. In each fibre of the stratum a component of that pair cover still dominates the corresponding $Z^\circ$ on the first projection (finite étale), so its pair image is dense in the same $C$. There are only countably many such fixed $C$ across the strata.

If $C=\Delta_S$, two distinct members of a generic $p$-fibre have the same $f$ value. Double transitivity of the $p$-cover then gives equality on every ordered distinct pair and $f$ descends through $p$. For $C\ne\Delta_S$ we spell out the needed independence, which involves just two pulls of one cover. On a smooth open $C^0$ the two maps $a_1,a_2:C^0\to S$ are étale with distinct values. For **very general columns**, the two pullbacks of $p$ over $C$ have joint monodromy $S_d\times S_d$:

* For each map separately the fixed normal closure of $\mathbf C(C)/\mathbf C(S)$ has branch among fixed divisors. The moving branch of $p$ has no such component. Indeed above any single prescribed $x\in S$ a rank drop with singular vertical Jacobian imposes three independent conditions at $(x,y)$ while $y$ varies in dimension two. Thus the general branch avoids that prescribed point, and in particular cannot contain a given divisor. The Galois closures have trivial intersection: a common subextension would be unramified off a finite subset of the simply connected K3, whose complement is still simply connected. Each projection of the joint group is therefore full.
* At $c\in C^0$, branching over **both** $a_1(c),a_2(c)$ imposes six conditions before allowing the two second coordinates to vary, by the independent jets at distinct first coordinates. Allowing both second coordinates and $c$ gives dimension six, hence only finitely many such events for general columns. Each pullback branch has a divisor on $C^0$: the moving branch is nonempty and cannot lie in the fixed complement of the open image of either $a_i$. A general meridian on the first such divisor gives a transposition in the first factor alone. Conjugation by the full projection yields $S_d\times1$, hence the product.

All these exclusions are countable as $C$ varies over the strata. The generic product of the two pulled-back fibres is thus transitive. A component of the sibling pairs dominating $C$ gives equality of the two $f$ values on one pair over its generic point, hence on **all** pairs. Again $f$ is constant on a generic $p$-fibre. Generic constancy gives rational descent by separability (equivalently use the degree-one image of $(p,f)$ over $S$). The argument for $q$ is identical. The two factorizations cannot both hold since the pulled-back nonzero forms would lie on two independent lines.

### 6.5. Consequences

For a dominant rational map from a K3 to a smooth surface of positive geometric genus, one has irregularity zero and every plurigenus equal to one by pullback, resolving the rational map or extending over codimension two. On a smooth minimal model the effective canonical divisor is nef: a curve of negative canonical intersection would be a negative component and hence a $(-1)$-curve by adjunction. If that divisor were nonzero then $h^0(-K)=0$ and Riemann–Roch gives $h^0(2K)\ge2+K^2\ge2$, impossible. Thus the minimal model is K3.

If the original $f$ to a K3 is regular and factors through $p$, the image of $(p,f)$ is proper and has finite fibres over $S$ since $p$ is finite. It is birational over the normal $S$, hence is its graph of a morphism. That morphism of K3s is everywhere étale by the nonzero pullback of a nowhere-vanishing two-form, hence an isomorphism. The degree assertions for rational maps follow from multiplicativity, coprimality and minimality of K3 surfaces. In particular a very general such $Z$ recovers its base K3 and its two projections intrinsically up to isomorphism and interchange. A birational map to another smooth return with ample canonical class is an isomorphism by the canonical ring; composing with that return's two projections recovers the two factors as just proved (they cannot both use one factor, by independence of the two pullback two-forms). No classification of maps to $p_g=0$ targets, and no higher-path monodromy, is required.
