# IX.88d · IX.88 §§6–8: integral return, powers, and the first orientation lattices

Independent check of [IX.88 §§6–8](../proofs/ix-nine-orbit.md).
**Verdict.** I find §§6–8 correct, conditional on the geometry and the marked operator of §§2–5. In particular the moduli obstruction of order two does **not** require doubling (9). The Jacobian argument of §8 works as written, even at the different. The power bound counts middle slots, not the total number of factors. Here are further results:

* For the very general IX.88 surface, integral HC holds on every power in codimension or dimension at most four, and in every Künneth summand with at most four middle slots. It also holds for the entire rational pairing sector intersected with integral cohomology through **six** middle slots; this includes the Hodge classes supported on the pure sixfold transcendental tensor. There is a mixed-product extension below.
* At five slots the quotient by pair/divisor diagrams is torsion-free of rank three. The **pure integral determinant lattice** maps into this quotient with cokernel $(\mathbf Z/2)^3\oplus\mathbf Z/3$. The 3 is real: the entire normalized local Gram matrix has content the prime over 3. One corrected class, not an arbitrary uncorrected volume, suffices for integral HC through five. At six slots the additional quotient after all insertions of the corrected fifth-slot lattice is $(\mathbf Z/2)^3\oplus\mathbf Z/359$. At seven slots the **pairing sector alone** has saturation defect $(\mathbf Z/2)^3$. None of these is a claim of nonalgebraicity.
* I give below an all-prime determinant calculation for arbitrary totally real maximal order, including wild primes over two, and a separate test not requiring maximal-order lattices. For the actual Picard-one IX.80b marking I compute the exact prime-by-prime diagram defects for both the full Hodge order and the constructed integral algebraic suborder through six slots. Even granting the full square, its diagrams already miss one class of order two at three slots. This assertion is about those products, **not** the actual integral cycle-class defect.

All tensor slots in what follows have ordinary cohomological degree two unless marked otherwise. An integral diagram means an integral linear combination of the indicated tensor products, not a divided cycle in Chow.

## 1. Independent checks on the untwisted return

In §6 the ordered pairings against $O,F,D,R$ of $a u+c t$ are $-a-5c,-4a-6c,-10a-7c,-7c$. The exceptional coefficient is $a+3c$. The claimed saturation follows from $2c,7c\in\mathbf Z$ and integrality of $K$ as a rational intersection. Even pairings with $O,R$ imply $a,c$ even; this excludes the half-discriminant coset regardless of the $K$ coordinate. The plane determinant is $14\cdot76-50^2=-4\cdot359$.

One can sharpen the odd discriminant calculation. In $H^2(S_0,\mathbf Z)^{g^3}$ the index of $N\perp K$ divides 3 by projection to $N^*/N$ and primitivity of $K$. It is not one: $D_1$ is $g^3$-fixed but its $N$-projection is the average $(F-D-2R)/3$, not integral. Thus $|\det K|=3^5$ from the stated fixed determinant $3^4$. In particular $K$ is unimodular at two. The vector $y$ has sum of coefficients zero, so lies in $K$, and $y^2=-2(25+9+4)=-76$. Its half cannot belong to the even lattice. Hence the divisibility of $t+y$ divides $\gcd(50,76)=2$ and is odd. The null partner construction splits an actual integral $U$. The orthogonal square after completing the square is $(14-2500/76)a^2+v_0^2=-359a^2/19+v_0^2$. A class of square $-2$ forces $a=0$ and then gives a root in $K$ after subtraction of $c e$. Thus the negative perpendicular of the polarization is rootless. In particular for the resulting K3, writing $A=\mathrm{NS}(S)$ and $T=A^\perp$,
\[
 |\det T|=|\det A|=2^3\,3^5\,359. \tag{1}
\]

The glue by $(\delta+h)/2$ is even unimodular, with original $H^2(Y')$ exactly $h^\perp$, since the glue coset pairs oddly with $h$. No algebraic element of that coset exists by the half-discriminant calculation. Splitting the algebraic $U$ therefore identifies $T(S)$ and $T(Y')$ **integrally**, unlike the twisted construction in IX.80. The period and chamber inputs are the K3 period theorem and root-chamber theorem (e.g. [Huybrechts, Chs. 7–8](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf)). Positive even polarization degrees force all members of the net to be integral, including absence of multiplicities. Riemann–Roch and Kodaira vanishing give dimension two, with no fixed component. A resolved net with curve image would have nondegenerate plane image of degree at least two, contradicting integrality by pulling back a general line. An isolated base point would leave degree at most one onto the plane, contradicting nonrationality. Ampleness excludes contracted curves. The smooth surface is the finite double cover (and the branch is smooth in characteristic zero). For $v=(0,h,0)$ every pure sheaf has integral support and generic rank one; the proper nonzero subsheaves have nonzero finite-length quotient. Thus $h$ is indeed $v$-generic, including at rank zero.

[Mattei–Meinsma 3.1, 3.6, 3.8](https://arxiv.org/html/2404.16652v2#S3) apply to this primitive effective square-two vector. In their convention the input is **not dualized** and the quasi-universal sheaf **is** dualized. Its second character has positive sign; the Todd terms disappear on $T$. The algebraic Mukai divisibility is exactly two, so [their Thm. 1.2](https://arxiv.org/html/2404.16652v2#S1) gives order two, not the existence of an ordinary universal sheaf. To apply [Markman 9.2](https://arxiv.org/html/1101.4606v2#S9) between different fourfolds, first compare to any parallel transport between them. The positive index is three, so one of the two signs gives the correct orientation. The quotient is monodromy by the order-two discriminant. Use markings compatible with that transport; the periods coincide in one marked component. [Markman 2.2(2)](https://arxiv.org/html/1101.4606v2#S2) and [3.2(1)–(2)](https://arxiv.org/html/1101.4606v2#S3) supply the effective cycle giving the specified $H^2$ map and a parallel transport on **total** cohomology. In the coincident-marked-point case the isomorphism graph suffices. The total action preserves cup product and integration. The common sign cancels on the two legs of (8); the bare graph of an unspecified birational map would not justify this step.

For §7 the ordinary tensor kernel is obtained by taking the **derived** dual first, then cancelling weights on exactly the same moduli gerbe. Weight zero is ordinary descent (étale-locally the weight-zero summand for $\mathbf G_m$; compare [Lieblich 2.1.1.13, 2.1.2.5](https://arxiv.org/html/math/0411337v2#S2.SS1)). One can equivalently do this with local universal sheaves: the scalar ambiguity in overlap maps cancels before the product is pushed over the coarse $M_S$. Smoothness gives perfect classes. The opposite-weight bundle can be the dual of a sufficiently positive pushforward by boundedness, flatness and relative Serre vanishing. The two descended quasi-universal factors introduce precisely $\operatorname{End}(D')$ with rank $a^2$; dividing by its normalized character is only a rational identity for checking GRR. The leading character of $K_J$ is $[J_M]$ in codimension two, by the leading term for structure sheaves of codimension-two subvarieties. To pair with $x_1 y_2$, $x,y\in T$, total codimension six is needed upstairs; neither leg of codimension $<2$ contributes. The only surviving term is $+u'_{2,1M}u'_{2,2M}J_M$. Its contraction is (8). Every first class on the product splits into divisors, hence $c_1(R)^2/2$ has zero transcendental pairing. Thus $-c_2(R)-2\Delta$ induces $b$, with both signs as in (9). There is no factor from a gerbe integral, no factor two from duality, and no division in the cycle formula.

## 2. Diagram saturation and positive results

Write $L=H^2(S,\mathbf Z)$, $M=L/A\simeq T^*=\operatorname{Hom}_{\mathbf Z}(T,\mathbf Z)$ by evaluation. The symbols $M,A$ in the rest of this report are the K3 quotient and divisor lattice, not the fourfold lattices. Let $E=\operatorname{End}_{\rm HS}(T_{\mathbf Q})$ be totally real, $r=\dim_E T_{\mathbf Q}\ge3$, and $O=\mathcal O_E$. For an order $R\subset E$ whose basis is induced on $T$ by integral Hodge maps of $L$, let $J_q(R)\subset L^{\otimes q}$ be the partial matchings with a basis of $R$ on edges and basis divisors on unmatched vertices. Use the pure middle tensors of the lifts. Two lifts of the same scalar differ by a tensor in $A^{\otimes2}$: rationally this follows by Hodge orthogonality, integrally by primitivity. Thus diagram lattices are independent of lifts. We can arrange **symmetric** lifts: the skew difference is an integral skew tensor on $A$, hence the difference of a triangular tensor and its transpose, without dividing by two. Both a lift and its transpose act on $M$ by the prescribed scalar, by adjunction on $T$. If the lifts are algebraic all changes are algebraic, including removing the two point terms integrally.

Write $H_q$ for the integral Hodge lattice and $J_q^{\rm sat}=J_q( R)_{\mathbf Q}\cap L^{\otimes q}$; the latter does not depend on $R$. By [Zarhin, Thm. 2.2.1](https://doi.org/10.1515/crll.1983.341.193) (also stated in [van Geemen §2.8](https://arxiv.org/html/math/0609839v1#S2)) and [Lehrer–Zhang 2.1, 2.2, 3.2](https://ems.press/content/serial-article-files/44345), over $\mathbf C$ the moving groups are the standard $\mathrm{SO}_r$ factors indexed by embeddings. The pair tensors span the contractions by separability; the divisor corrections are harmless over $\mathbf Q$. Thus $H_q=J_q^{\rm sat}$ for $q<r$. At $q=r$ there is additionally one determinant for each embedding, and at $q=r+1$ one such determinant with one divisor in any position. These are direct rational sectors, not integral splittings. In particular for $r$ odd an even pure moving length $<2r$ needs no volume, but a length with a divisor can have a volume.

For $R=O$, $T_p$ is locally free over $O_p=O\otimes\mathbf Z_p$ by the DVR factors, and so is $M_p$ by trace duality, including the codifferent. The Jacobian test in §8 works: mod $p$ a relation among differentials, in the slot $i$ and modulo $A$, reads $\sum_{j\ne i}a_{ij}m_j=0$, labels in $O/pO$ and $m_j\in M/pM$. Each coefficient vanishes if the other $q-1$ vectors are free. Choose coordinate vectors up to $q=r$ and add their sum at $r+1$. Then the singleton coefficients vanish by primitivity. Algebraic independence follows also without a smoothness citation: after translating to this point the linear parts are independent, so a nonzero lowest homogeneous part of a polynomial relation cannot vanish on them. This concerns formal polynomials, not functions on a finite set. Distinct diagrams are distinct monomials and the multilinear evaluation uses perfect cup product. Independence modulo every prime proves integral independence and saturation through $r+1$.

Two extensions:

1. At odd $p$ the test works through $q=r+d$ when $\binom d2\le r$. For $q>r$ take a surjection from $(O/pO)^q$ to $(O/pO)^r$ with kernel freely spanned by the columns of $K=\binom{B}{I_d}$, where the rows of $B$ include all $e_i+e_j$ for $i<j$. Its columns in the target give the test vectors. The differential relation matrix is symmetric with zero diagonal, hence $K C K^t$ with $C$ symmetric (split inclusion, or use the lower right block). The last $d$ diagonal entries kill the diagonal of $C$ and the indicated other rows kill $2C_{ij}$. This proof does not require $O/pO$ reduced.
2. For a **proper order** and no maximal-order module hypothesis, it suffices at each bad prime that $M/pM$ contain $q-1$ independent free $R/pR$ generators (then append their sum). Another sufficient test for $q$ slots is $\lfloor q/2\rfloor$ mutually orthogonal blocks in $T/pT$ for **all** labelled forms, each having independent restricted forms as the label varies modulo $p$. Indeed in any relation first choose the greatest number of edges. Put test vectors from one fresh block on both ends of each proposed edge. They kill singletons there, force the matching by cross-orthogonality, and detect every coefficient by varying the two arguments. The remaining divisor words are independent. Descend on the number of edges. For example local orthogonal summands $R_p\oplus R_p^*$ with trace cross-pairing give this test even for non-Gorenstein orders, with $R_p^*$ the trace dual and tests $1$ against that dual. Whenever these tests hold at every nonmaximal place, algebraic lifts of the order imply integral HC below $r$ within the tested range. Maximal-order freeness must not be assumed at a bad prime just from possession of an integral Hodge basis.

For IX.88 the diagonal, (9) and its composition square lift $1,b,b^2$. One can also see maximality without the cyclotomic-integers theorem: the polynomial has discriminant $81$, and replacing $X$ by $X+1$ gives $X^3-3X^2+3$, Eisenstein at 3, hence the full local DVR. Consequently $H_q=J_q(O)$ for $q\le4$, and $J_q^{\rm sat}=J_q(O)$ for $q\le6$. This proves the positive assertions in the opening: in codimension $c$ on $S^k$ the number $q$ of middle slots is at most $\min(c,2k-c)$ and the other slots are algebraic units or points. In the pure sixfold $T$ tensor there is no volume by parity. The Künneth decompositions are integral and torsion-free.

**Independent products.** Take any finite number of independently very general IX.88 parameters, up to four middle slots per parameter, and optionally a fixed smooth projective $X$ with torsion-free cohomology satisfying integral HC in the needed degrees. Their product satisfies integral HC in these summands. This permits, for example, a single arbitrary fixed K3, or the nonmaximal-order quartic square with its integral HC from `research/reviews/ix-prym-three-integral-ref.md` §4. To see this without postulating independence of repeated factors, exclude the countably many proper analytic Hodge loci on the product of small marked period domains. A rational Hodge tensor at the remaining tuple is Hodge throughout, hence fixed by all joint Hodge circles. Their rational algebraic closure projects to the whole $\mathrm{Res}_{E/\mathbf Q}\mathrm{SO}_5$ on any one moving parameter by Zarhin and containment (the field and form stay Hodge). Ratios obtained by varying that period alone give a positive-dimensional subgroup supported there: a nontrivial rotation determines the varying period plane. The subgroup supported on that factor is normal in the projection; its Lie algebra is all since over $\overline{\mathbf Q}$ the simple ideals are transitively permuted. Thus the closure contains the product of the moving groups, acting diagonally on repetitions of each surface. Taking invariants leaves the tensor product of the separate Hodge spaces and the Hodge space on $X$. Their integral intersections tensor as well: primitive subgroups of free abelian groups are direct summands as groups. This uses very general **tuples**, not arbitrary tuples of very general points. For a fixed IX.88 and the IX.80b surface the same separation follows already by nonisomorphism of the simple Lie algebras of types $B_2,B_3$ in the subdirect product. The IX.80b factor still requires its own integral analysis below.

## 3. An all-prime formula at the determinant threshold

Assume again $R=O$. Put $N=\bigwedge^r_O M$ and $D=\operatorname{Hom}_{\mathbf Z}(N,\mathbf Z)$. This is the lattice of **pure** integral determinants: as multilinear functions on $L$ they are $f(m(x_1)\wedge\cdots\wedge m(x_r))$, $m:L\to M$. The wedge values generate $N$, so there is no $r!$ factor. After splitting embeddings these give precisely the rational orientation sector by scalar extension. The $O$-action on the dual here and below is by precomposition.

At a rational prime set $B=O_p$, $F=E\otimes\mathbf Q_p$. Choose $\lambda:B\to\mathbf Z_p$ generating the trace dual, extended to $F$; thus $\lambda(a\,\cdot)$ identifies $B$ with its $\mathbf Z_p$-dual. In an $O_p$-basis of $T_p$ identify $M_p=B^r$ by
\[
 (x,t)=\lambda(t^t m(x)),\qquad m(t)=H t\quad(t\in T_p).
\]
Here $H$ is symmetric and integral over $B$; this is the Gram matrix normalized by the different, **not** generally the matrix of the unadjusted trace form. Let $\mathfrak n_p=nB$ be the ideal generated by $t^t Ht$. It is independent of choices (a change of $\lambda$ scales by a unit), contains all $2H_{ij}$, and has a generator equal to a represented norm by choosing one at each DVR factor. These ideals define a global ideal $\mathfrak n$.

Let $P_r$ be the projection of $H_r$ to its rational determinant sector along the rational diagrams. Then
\[
 \boxed{\quad H_r/J_r(O)\simeq P_r=\operatorname{Hom}_{\mathbf Z}(\mathfrak n N,\mathbf Z)=\mathfrak n^{-1}D.\quad} \tag{2}
\]
This formula concerns the projected lattice; it does not say the projected determinants themselves are integral. It generalizes the scalar even-lattice correction in `research/reviews/ix-pfaff-powers-ref.md` §5.

**Upper bound.** At each prime choose $t$ of generating norm $n$, primitive over every local factor, and use it as the first basis vector. Set the first input equal to $t$ and lift the other $r-1$ dual coordinates of $M$, scaling one by arbitrary $a\in B$. Every diagram vanishes: $t$ kills a singleton and all labelled pairings with the others. The determinant is $na$. Thus a projected functional $\lambda(c\,\cdot)$ satisfies $nc\in B$ by trace duality.

**Lower bound by a Pfaffian congruence.** Take a $\mathbf Z_p$-linear retraction $z:L_p\to T_p$ and put $u=m-Hz$, so $u$ vanishes on $T_p$ and all its scalar coordinate forms come from $A_p$. The symmetric $B$-valued pairing
\[
 F_0(x,y)=u(x)^t z(y)+z(x)^t u(y)+z(x)^t H z(y)
\]
has $\lambda(a F_0)$ an integral pair lift of $a$ (test on $T$). All these lifts differ from the given ones by integral divisor products. Write $U,Z$ for the columns $u(x_i),z(x_i)$. Modulo $nB$, $H$ is alternating and $2H=0$. In this ring the alternating block matrix
\[
 \begin{pmatrix}H&U\\-U^t&G\end{pmatrix},\qquad G=U^t Z-Z^t U-Z^t H Z,
\]
under congruence by $\left(\begin{smallmatrix}I&Z\\0&I\end{smallmatrix}\right)$ becomes the alternating matrix with upper right $U+HZ=m$ and lower right zero. Thus its Pfaffian is $(-1)^{r(r-1)/2}\det m$. Every term using an upper-triangular entry of $G$ uses equally many entries of $H$. Consequently one may replace those $G_{ij}$ by $F_0(x_i,x_j)$: the difference is a multiple of two, killed by $H$. This proves that $\det m$ modulo $nB$ is a sum of products of singleton and labelled pairing functions on disjoint slots with $B$ coefficients. The Pfaffian congruence is a polynomial identity over $\mathbf Z$ and works with nilpotents and in characteristic two. Applying $\lambda(c\,\cdot)$ for $nc\in B$ gives a rational diagram combination congruent to the determinant functional modulo integral tensors: expand each $B$-valued form in a $\mathbf Z_p$-basis. Subtract it to obtain an integral Hodge tensor with precisely the desired projection. Saturation of $J_r$ gives (2). Local calculations of these rational lattice intersections commute with completion, e.g. by Smith form.

## 4. One slot farther: exact correction beyond inserting divisors

Let $I_{r+1}$ be generated by $J_{r+1}(O)$ and all insertions of an integral divisor into $H_r$. Locally use the preceding notation. For a generator $g$ of $(n,2)B$ (the sum of the two ideals), one has
\[
 \boxed{\quad (H_{r+1}/I_{r+1})_p\simeq
 \frac{g^{-1}\operatorname{Hom}_B(T_p,B)}{n^{-1}\operatorname{Hom}_B(M_p,B)}
 \simeq B^r/((g/n)H B^r).\quad} \tag{3}
\]
The denominator in the first quotient is embedded by restriction along $m|_T$. The second presentation is noncanonical. Below $d:L_p\to A_p^*$ is evaluation on $A_p$ and $m:L_p\to M_p$ is as before; their kernels are $T_p$ and $A_p$ respectively.

An arbitrary rational determinant component is uniquely of the form
\[
 Y=\lambda\left(\sum_{i=1}^{r+1}(-1)^{i-1}\phi_i(d(x_i))\det m(\widehat{x_i})\right),
\]
with $\mathbf Q_p$-linear $\phi_i:A^*_{\mathbf Q_p}\to F$. Insertion classes allow arbitrary independent changes by maps valued on $A_p^*$ in $n^{-1}B$ by (2). Suppose $Y+j$ is integral with $j$ a rational diagram combination.

Take two distinct positions $i,j'$ and a third slot occupied by a generating-norm vector $t$ as in §3. Write $m$ in the basis adapted to $t$. In slots $i,j'$ use lifts $w,w'$ with $m(w)$ one of the other dual basis vectors and $m(w')=a\,m(w)$, $a\in B$. Fill the other $r-2$ positions by the remaining dual basis vectors, scaling one of them arbitrarily ($r\ge3$). All diagrams vanish and only the $i,j'$ determinant terms can survive. By duality,
\[
 \phi_{j'}(d(w'))\equiv a\phi_i(d(w))\pmod{n^{-1}B}.
\]
Taking $a=0$ kills the ambiguity from all lifts in $A_p$. Hence modulo $n^{-1}B$ the maps $\phi_i d$ factor through $m$ and agree $B$-linearly on the annihilator of $t$. Two such annihilators span $M_p$: locally choose a second generating-norm vector independent of $t$ modulo the uniformizer. Indeed the reduced polynomial $t^t H t/n$ is a quadratic form nonzero at the chosen vector. If its restriction to a complementary space vanishes identically, add to that vector a nonzero complementary vector annihilating its polar linear functional, possible in dimension $r-1\ge2$. Combine the DVR choices. Thus the maps have a common $B$-linear representative $\beta:M_p\to F$ modulo $n^{-1}B$, unique modulo $n^{-1}M_p^*$ (here star over $B$). In particular $\beta(m(T_p))\subset n^{-1}B$.

Subtract insertions to make all $\phi_i=\phi$ the same. Now $Y$ is alternating on $r+1$ inputs. Modulo integral diagrams the coefficients of its correction $j$ are alternating too, by saturation. Each diagram with an edge is fixed by an edge transposition using symmetric lifts, so twice its coefficient is integral. Consequently $2Y$ evaluated with one argument in $T_p$ must be integral, since the remaining all-divisor terms vanish. Replace $\phi d$ in the displayed sum by $\phi d-\beta m$, which changes nothing by expansion of a determinant with a dependent row. When one input is $t\in T_p$, terms with $m(t)=Ht$ in the minor are integral after doubling since $2H\subset nB$. The remaining term forces $2\beta(m(T_p))\subset B$ by varying the other columns. This gives exactly the numerator in (3), since $n^{-1}B\cap\frac12 B=g^{-1}B$.

Conversely take such a $\beta$ after extending uniquely from $T_p$ rationally. Modulo $n^{-1}B$ it kills $m(T_p)$, so $\beta m$ lifts there to a common $\phi d$, since $A_p^*$ is free over $\mathbf Z_p$. Form the integral extra row $a(x)=n(\phi d(x)-\beta m(x))$. Its restriction to $T_p$ is a row $f$ with $2f\equiv0\pmod{nB}$. Apply the Pfaffian argument of §3 to the $r+1$ rows $(m;a)$, using
\[
 H'=\begin{pmatrix}H&-f^t\\ f&0\end{pmatrix},\qquad z'=(z;0).
\]
The singleton rows $(m;a)-H'z'$ vanish on $T_p$; $H'$ is alternating modulo $nB$ and killed there by two. The pairing $F_0$ is unchanged because the added coordinate of $z'$ is zero. After division by $n$ in the functional this supplies an integral correction of $Y$ by rational diagrams, with the row-order sign if needed. The class of $\beta$ vanishes exactly for insertions; the kernel of projection is $J_{r+1}$. This proves (3), without a primitivity assertion about any special-orthogonal tensor generator.

## 5. Applying (2) and (3) to IX.88

Here $E=\mathbf Q(\zeta_9)^+$, $\pi=b-1$, and $r=5$. By (1) and duality the normalized Gram map $H:T_p\to M_p$ is unimodular outside $2,3,359$; the $\mathbf Z_p$-length of its cokernel is the corresponding valuation of (1).

* At 2, $O/2=\mathbf F_8$. Evenness of $T$ and self-adjointness imply $H$ alternating modulo two: $\lambda(a^2 t^t Ht)=0$ mod two for all $a$, and all residues are squares. The cokernel has $O_2$-length one by (1), so the rank mod two is four. Polarization gives $\mathfrak n_2=2O_2$ and the cokernel in (3) is $O_2/2$.
* At 3, $\pi$ is a uniformizer. It matters that the marked operator on the fourfold is known also on $K$. Indeed $C=B_J-2I$ is the entire ordinary block of $Q_0 A Q_0^{-1}$, not just its restriction to $W$: the $+17/10$ normalization, the $\beta$ coefficient $-3/4$ and the Todd addition $5/4$ in IX.75 §3 and IX.79 (5) give the shift $3/4+5/4=2$ on **every** ordinary coordinate. Since $Q_0K=K$, $C$ is the identity on $K$ and is $b$ on $T(Y')$. It is integral over $\mathbf Z_3$ because $J$ is integral and the fourfold lattice has determinant two. In the algebraic lattice (7) the rank-two plane is unimodular at 3; thus $C$ acts trivially on the 3-primary algebraic discriminant. Unimodular local gluing, preserved by this self-adjoint integral map, gives the same on $T^*/T$. Hence $\pi M_3\subset m(T_3)$. Both have index $3^5$ in $M_3$ by (1), giving equality. Thus $H=\pi$ times a unimodular matrix, $\mathfrak n_3=\pi O_3$ since two is invertible, and (3) is zero at 3. Merely counting the determinant exponent would not have proved this content.
* At 359 the cokernel has order 359. The normalized scale is a unit on every factor (a whole rank-five factor cannot be nonunit); so is the norm ideal. Formula (3) gives $\mathbf Z/359$. At every other odd prime the norm ideal is a unit and (3) is zero.

In particular $\mathfrak n=(2\pi)$ globally, $P_5=(2\pi)^{-1}D$, and
\[
 H_5/(J_5+D)\simeq (\mathbf Z/2)^3\oplus\mathbf Z/3,\qquad
 H_6/I_6\simeq (\mathbf Z/2)^3\oplus\mathbf Z/359. \tag{4}
\]
The first quotient uses the pure unnormalized alternating functions of §3. The rank-one $O$-module $P_5$ is principal: the Minkowski bound is $3!\sqrt{81}/3^3=2$ ([Milne, ANT Thm. 4.3](https://www.jmilne.org/math/CourseNotes/ANT.pdf)), and 2 is inert. Take any integral lift in $H_5$ of an $O$-generator. An integral cycle for this **one corrected class** is necessary and sufficient for integral HC through the fifth power: apply the integral $O$ correspondences to a determinant slot, then subtract diagrams. At six an additional set of targets is given by (3)–(4). Rationally, any one nonzero projected determinant would suffice, together with the known square, for all powers by the orthogonal FFT. These are reductions, not constructions of that cycle.

### First failure inside the pairing sector

For this same surface,
\[
 J_7^{\rm sat}/J_7(O)\simeq(\mathbf Z/2)^3. \tag{5}
\]
Odd primes follow from §2 with $d=2$. At two extend scalars to an unramified DVR splitting the cubic. The three orthogonal summands $T_i$ each have rank five and one-dimensional radical mod two. In the reduced $L$ choose a basis of $A$ consisting of these radical letters $n_i$ and a nondegenerate part; choose a nondegenerate symplectic four-space $W_i$ in each $T_i$, and dual letters $d_i$ pairing with $n_i$, orthogonal to the other blocks and the $W$'s. The three idempotent pair tensors may be replaced modulo divisor products by
\[
 \beta_i=\delta_{W_i}+n_i\otimes d_i+d_i\otimes n_i.
\]
Indeed both restrictions to $T$ agree, hence the difference lies in $A^{\otimes2}$. The change is triangular in number of edges. The tensor alphabet now separates by colors and positions. Any color using at most six slots has independent diagrams by the coordinate or Jacobian argument for one block. Thus all relations are pure single-color seven-slot relations.

For a single color the only relation is the sum of all placements of one $n$ and three $\beta$ edges. It vanishes since this sum is alternating (interchange equal inputs, using the alternating pairing) on the six-letter space $W+n+d$. For uniqueness, coefficients with at most two edges are isolated by distinct symplectic pairs of letters in $W$ and $n$ on all singletons. With three edges and singleton position fixed, a word on four endpoints using two copies each of one symplectic pair, and a different pair on the other edge, forces equality under an arbitrary matching switch. Switches connect all matchings. The word $n,n,d$ on three slots and two distinct symplectic pairs on the others then forces equality for changing the singleton position.

No nonzero residue relation lifts modulo four. In the indicated $T_i$ choose $x,y$ with unit pairing and $x^2/2$ a unit, possible by the computed norm content and the nonsingular alternating four-part (if necessary add a symplectic partner to a vector, or take a nonzero value of the half-norm quadratic on a lifted nonsingular plane). Split off that unimodular plane and another with pair $x',y'$. Take $z$ dual modulo two to $n_i$ and orthogonal to these planes. Evaluate on $x,x,x,y,x',y',z$. Every diagram evaluates evenly. For the relation lifted using a divisor lift of $n_i$ and a pair lift restricting to the indicated idempotent, the evaluation is $3x^2(x,y)(x',y')(z,n_i)$, of valuation exactly one; the other colors give zero. Changing the lift by twice any diagram does not alter this mod four. Hence the three elementary divisors are exactly 2, also before the faithfully flat extension. This is the colored version of the calculation in `research/reviews/ix-pfaff-powers-ref.md` §§3,6. Formula (5) makes no assertion that pairings span $H_{7,\mathbf Q}$.

## 6. The actual IX.80b surface: the two bad primes

Now change notation to the **Picard-one** degree-two partner in IX.80b. Here $E=\mathbf Q(\zeta_7)^+$, $b$ has polynomial $X^3-5X^2+6X-1$, $O=\mathbf Z[b]$, $A=\mathbf Zh$, $h^2=2$, and $T=T_0$ of that note has $E$-rank seven. Put
\[
 U=2(b^2-9b),\quad V=26b,\qquad
 R=\mathbf Z\{1,U,V\},\qquad R_*=\mathbf Z\{1,13U,2V\}.
\]
The first is the full integral **Hodge** order and the second the constructed integral **algebraic** suborder by IX.80b §§3–5 and `research/reviews/ix-integral-defect.md`. In fact $26b'=26-13U-6V$. Do not identify either order with the maximal order of $E$. I use the exact marked intersection and pairings of IX.80b, not merely its numerical index.

At $p=2,13$, let $T'\subset T_p$ be the old fourfold transcendental lattice under the rational marking. It is $O_p$-stable and of index $p$. Indeed the lift of $x$ to the moving rational block is $t_z=z-d_z e/26$, with $z\in e^\perp$ integral and $d_z=(z,l)$; this is integral iff $d_z=0\bmod p$, and the functional is onto by the primitive pairing minors. On the integral moving block $C$ preserves the lattice by IX.80b (1) and induces $b$. In particular $d:x\mapsto d_z\bmod p$ cuts out $T'$ and is independent of the lift. IX.80b §3 gives on $T_p\times T_p$
\[
 (Vx,y)\equiv-d(x)d(y)\pmod p.
\]
At two also $(Ux,y)=0\bmod2$, since the two projection corrections have ratio 9 and the remaining pairings are integral. These are statements on $T\times T$, not yet on $L\times L$.

There is a large unimodular $O_p$-orthogonal block $W\subset T'$ splitting in $L_p$. At two $|\det T'|$ has valuation three, and the inert unramified cubic has residue field $\mathbf F_8$. The normalized Gram matrix has exactly one nonunit elementary divisor, of valuation one. The alternating rank-six part over $\mathbf F_8$ lifts to an $O_2$-unimodular block. At 13 the three distinct roots are $9,10,12$; the total determinant valuation of $T'$ is two. Each orthogonal idempotent summand of rank seven therefore has a unimodular part of rank at least five. These lower bounds are enough. Take a lift $d\in L_p$ of the functional on $T_p$ (using cup to write covectors as vectors), chosen orthogonal to $W$ by subtracting its projection. The letters $h,d$ are independent mod $p$ since $h$ kills $T$ and $d$ does not.

Choose symmetric integral middle lifts of $1,U,V$; write the same letters for the tensors. At 13, $A$ splits off, so after changing the sign of $V$ and adding a multiple of $h^2$ (here meaning $h\otimes h$) one has $V\equiv d\otimes d$. At two $U$ has zero restriction as a form on $T\times T$, hence
\[
 \bar U=h\otimes y+y\otimes h+c h\otimes h.
\]
On $T'$ the endomorphism $U$ is divisible by two into $T'$, so $y|_T$ is a multiple of $d$. It is nonzero: otherwise $U$ after a divisor correction would be twice an integral Hodge tensor, impossible since $b^2-9b\notin R_2$. Thus after the correction $\bar U=h\otimes d+d\otimes h$. Similarly $V-d\otimes d$ has the same displayed shape, and its cross functional kills $T'$ since both $26b$ and $d$ vanish there modulo two. Change $V$ by a multiple of $U$ and by a divisor product to obtain $\bar V=d\otimes d$. These changes respect both local orders; for $R_{*,2}$ the basis is $1,U,2V$. In particular this dyadic problem is not the same as that of two degree-one exceptional edges in the quartic Prym calculation.

### Normal form and exact integral membership

Use $h$ on singletons. The following replacements are identities of integral tensors over $\mathbf Z_p$; the residual tensors $C_a$ need not be Hodge or algebraic:

|prime|good edge labels, kept whole|other labels, expanded|
|---|---|---|
|2|$1$|$U=h\otimes d+d\otimes h+2C_U$, $V=d\otimes d+2C_V$|
|13|$1,U$|$V=d\otimes d+13C_V$|

For the suborder multiply each original column by $2^{\#V}$ at two or by $13^{\#U}$ at 13. After expansion, collect identical partial matchings in the kept good labels and the $C_a$, with each unmatched letter independently $h$ or $d$. For $q\le6$ these normal-form tensors are independent modulo $p$, hence **a rational combination of original diagrams is integral iff every collected coefficient is integral**. At every other prime the original full-order coordinates themselves must be integral, by the maximal-order lemma. Since $q<7$, these tests characterize the entire integral Hodge lattice there.

For the independence assertion, on $W$ the kept and divided labels give a basis of $O_p$ on the ordinary trace forms: at two the scalars are $1,b^2-9b,13b+\epsilon(b^2-9b)$ up to signs, and at 13 they are $1,2(b^2-9b),\pm2b$. The $h,d$ subtractions vanish on $W$. In a relation test a diagram with the maximal number of edges on its active positions using $W$ arguments. Both singleton letters vanish there. At two choose distinct symplectic pairs for the at most three edges in the rank-six block over $\mathbf F_8$; at 13 choose distinct orthogonal unit coordinates in each split summand. Vary the scalar on one endpoint independently for each edge. Cross pairings vanish, and trace duality tests every edge label. The remaining $h,d$ words are independent. This proves the assertion by descent in the number of edges. In particular no integral primitive projector or free $R_p$-module of rank seven is being presumed.

### Exact diagram elementary divisors

For each $q$ and prime, entries $[m_0,m_1,\ldots]$ count elementary divisors $p^j$ with multiplicity $m_j$ of the indicated diagram lattice in $H_q$. Thus $m_0$ counts units and the quotient has $m_j$ copies of $\mathbf Z/p^j$ for $j\ge1$. The two right-hand notions are **not** claimed to compute the actual cycle-class defect. At all other primes every entry is a unit.

|$q$|$R$, 2|$R_*$, 2|$R$, 13|$R_*$, 13|
|---:|---|---|---|---|
|2|[4]|[3,1]|[4]|[3,1]|
|3|[9,1]|[6,4]|[10]|[7,3]|
|4|[35,11]|[21,17,6,2]|[44,2]|[23,20,3]|
|5|[104,61,1]|[55,69,32,10]|[156,10]|[71,80,15]|
|6|[421,391,44]|[215,284,219,110,23,5]|[752,99,5]|[257,414,170,15]|

Here is reproducible finite arithmetic for the table. Only a three-label combinatorial matrix is needed; no large K3 tensor matrix. I used the following enumeration and local pivot elimination. In the dyadic case a column's block is its set of fixed good labelled edges and $\#U+2\#V$; at 13 use the fixed good edges and $2\#V$. This follows by giving $d$ degree one, $C_U$ degree one and $C_V$ degree two. The largest block has 105 columns.

```
for each partial matching D on q ordered vertices, edges labelled 1,U,V:
    # enumerate recursively: first unused vertex single, or join to
    # each later unused vertex with each label, then recurse
    G = the good labelled edges of D
    w = 0 for R; for R_* take #V at 2, #U at 13
    for each subset C of the nongood edges of D:
        retain G and retain C with labels C_a
        on every omitted V put d,d
        on every omitted U independently choose h,d or d,h
        on original singletons put h
        for each resulting word W on the unmatched vertices:
            matrix[(G,C,W),D] += p^(w + |C|)
for each block, reduce modulo p^(2*floor(q/2)+1):
    while columns remain:
        choose a nonzero entry of least p-valuation j
        permute its row and column to the first position
        scale the row by the inverse unit to make the pivot p^j
        for each lower row subtract (first entry / p^j) times pivot row
        count j, discard first row and first column
```

The precision is sufficient: retaining all nongood edges and leaving only original $h$ singletons gives a row isolating that column with exponent $\le 2\lfloor q/2\rfloor$. The operations are over the finite local principal ideal ring; the pivot divides its entire row and column, so discarding also implements column clearing. As an independent index check, subtracting $\sum j m_j$ for $R$ from that for $R_*$ gives $1,3,24,100,690$ at **both** primes, the total occurrences of one specified label across the formal diagrams.

For example, after the dyadic divisor adjustment, $\frac12(U_{12}h_3+U_{13}h_2+U_{23}h_1)$ gives the extra class modulo full pair diagrams at $q=3$ (one can make the correction using an integral multiple of $h^{\otimes3}$ in the numerator). At 13 the two independent four-slot corrections can be differences of two $V$-pairings divided by 13, with a lift chosen zero on the algebraic line locally. These divisions are **cohomological** only. Even if both missing square directions were algebraic, those higher corrections would still require an argument.

Consequently for the actual IX.80b surface, HC with $\mathbf Z[1/26]$ coefficients holds in all these summands. The exponent of the integral cycle-class defect **divides** $26,26,2^3 13^2,2^3 13^2,2^5 13^3$ respectively for $q=2,3,4,5,6$, since the $R_*$ diagrams really are algebraic. If the actual image of integral square correspondences is intermediate, one uses the $R$ column at a prime where its missing direction is obtained and the $R_*$ column otherwise, for the corresponding product-generation statement. The table says nothing about other integral cycles except via the upper bounds. At seven moving slots the rational determinant already appears for this Picard-one example; no assertion of full rational generation by these diagrams is intended there.
