# IX.139a · Cubic levels and horizontal lifting: an arithmetic audit

The original result of [IX.139](../proofs/ix-abelian-fourfolds.md) is distinguished from this report’s new dyadic extension. The latter uses its **own** subgroups. Compare [the independent construction](ix-abelian-vertical-ref.md); neither calculation requires the other.
## Verdict

The stated odd-discriminant integral proof and arbitrary-order `Z[1/2]` proof are sound in these sections, assuming the rational no-middle-Hodge-class conclusion of §4 and the base and vertical constructions of §§3, 6. There is also a way to **remove the discriminant restriction for the existence theorem**, using a different congruence condition at 2 in each non-étale case. It does **not** follow that all invariant integral four-forms extend as integral Hodge classes. In two of the cases they do not. The important distinction is between the lattice of invariant fibre classes and the image of *actual integral Hodge classes of the total space*. Below I give the argument, including how to handle the unavoidable middle-column torsion in the non-Gorenstein case. No change in the underlying marked lattice, the rational monodromy argument, or the special fibres is needed.

## 1. Checks on the current proof

* Write $D=R^\vee$ for the trace dual and $I=(R:D)$. Trace duality gives a unimodular alternating form on $\Lambda=R\oplus D$, and the multiplier ring is exactly $R$ by evaluating on $(1,0)$. No invertibility of $D$ is used. The determinant-one stabilizer in $\mathrm{SL}_2(E)$ is arithmetic by commensurability of lattices. Upper shears with entries in $I$ and lower shears with entries in $D$ preserve the lattice in both directions. At a prime outside the discriminant these modules and $R$ have the same localization. The CRT argument for independent images, including imposing trivial images at other primes, is valid: to be zero modulo $p^s$ **as an endomorphism of the lattice**, take entries in $p^sI$ and $p^sD$.
* The split prime $q$ exists by taking Frobenius the identity in the indicated compositum, excluding finitely many primes. At $q$ the fifth power of every element of the proposed group acts as the identity. A torsion element therefore has order dividing five by the odd-prime principal congruence lemma for integral matrices. A nonidentity order-five element of $\mathrm{SL}_2(E)$ has trace a primitive fifth-root trace, generating a quadratic subfield, impossible. Finite stabilizers of domain points are consequently trivial. One can intersect with a principal fine symplectic level, normal in the stabilizer; the change-of-marking action on the fine family descends over the free finite base quotient. This descends the polarization **as a homomorphism**, not automatically a chosen theta line bundle. Relative projectivity follows by the finite-group norm of an ample bundle. This distinction is respected by §5.
* At odd $p\ne q$, $-I$ globally times a correction word supported modulo $q$ and congruent to $I$ modulo $p$ and at the imposed 2-level works whenever $-I$ belongs to the imposed 2-subgroup. At $q$ the order-five characters are independent. In the unramified 2-case, after scalar extension the two eigencharacters at position $i$ in a degree-$f$ block are $\pm2^i$ modulo $2^f+1$. An odd wedge has a nonempty set of single positions in some block. The largest selected power exceeds the sum of the smaller ones and the absolute value is $\le 2^f-1$. This proves the claimed lack of fixed vectors. The mod-$p$ fixed-vector test for $H^1$-torsion follows from the coefficient exact sequence, also at $p=2$; it does not require semisimplicity of the full arithmetic image.
* For $V=\Lambda^*$, identified with $\Lambda$ by the principal form $Q$, the rational commutant is $E$ by density and the three independent standard factors. An invariant alternating two-form defines a self-adjoint endomorphism via $Q$, and all scalars in $E$ are self-adjoint. Unimodularity yields the exact integral lattice $H_a$, $a\in R$. The map $\bigwedge^2V\xrightarrow{\wedge^2Q^{-1}}\bigwedge^2\Lambda\xrightarrow{\mathrm{PD}}\bigwedge^4 V$ is an integral equivariant isomorphism, with no factor two. In a symplectic basis it sends the area of one plane to the product of the other two. Hence the invariant lattice is precisely $J_R$. In particular $H_a^2=2J_{a^\#}$, where $a^\#=a^2-\operatorname{Tr}(a)a+s_2(a)$ is the adjugate element, $s_2$ the second elementary coefficient of multiplication by $a$. The formulas of §5 follow by splitting, or by polarizing this identity. Reduction modulo 2 of traces, norms and $s_2$ uses the **regular representation of the order**, not a residue-field trace after discarding multiplicities.
* The odd-order average of a quadratic refinement works for degenerate as well as nonsingular alternating forms. The zero section gives the flat real torus bundle, and the factors of automorphy of IX.135 §2 glue for any invariant refinement. The flat vertical curvature gives rational eigenvalue $4$ under $[2]^*$ and hence Hodge type $(1,1)$ by the rational eigenspace splitting. Integral Lefschetz applies on the smooth projective total space. This lifts $H_a$, not just a rational multiple. With 2 inverted the refinement of $2H_a$ is always available. The map $a\mapsto\operatorname{Tr}(a)-a$ has determinant $2$ and image the even-trace lattice. In the étale case the trace pairing modulo 2 is nonsingular of rank three, so some polar product has odd trace. This gives index one. With 2 inverted the determinant calculation alone suffices.

For even discriminant the regular trace pairing modulo 2 is in fact exactly the product of the trace functionals in **all three** cases below. Thus even granting every divisor lift, products of divisors alone cannot fill the invariant lattice. This is a real limitation of that proposed extension, not a counterexample to integral HC.

## 2. Common setup for the integral extension

Let $A=R/2R$. A non-étale three-dimensional commutative $\mathbf F_2$-algebra arising here is one of

1. $\mathbf F_2[t]/t^2\times\mathbf F_2$;
2. $\mathbf F_2[t]/t^3$;
3. $\mathbf F_2\oplus\mathfrak n$, $\dim\mathfrak n=2$, $\mathfrak n^2=0$.

Indeed the nonreduced local factor has residue degree one by dimension, and in local length three a principal maximal ideal gives the truncated polynomial ring, otherwise its square is zero. In (1) trace is the isolated coordinate; in (2), (3) it is the scalar residue. This proves the trace assertion above. In (1), (2) the dual $A^*$ is free of rank one over $A$ (use the functional extracting the top coefficient in each truncated polynomial factor). It follows by Nakayama that $D_2$ is free of rank one over $R_2=R\otimes\mathbf Z_2$: lift a generator and use equality of $\mathbf Z_2$-ranks. In these coordinates the available dyadic shears are all upper and lower elementary matrices. The mod-2 marked form in case (2) is taken to be the $t^2$ coefficient of the determinant.

Keep the same condition at $q$. At 2 impose the finite subgroup specified below, always including the reduction of $-I$. The words in local shears used there are realized independently modulo $q$ and at the specified dyadic precision by CRT in $I,D$. Conversely we take the *inverse image* of the specified conditions, so that the image is exactly the indicated product once these generators have been realized. The torsion-free argument and all odd-prime arguments in §2 are unchanged. At every $2^s$ the image contains $-I$ modulo $2^s$: start with $-I$ globally and correct at $q$ by shears zero modulo $2^{\max(s,s_0)}$, where $2^{s_0}$ is the imposed 2-level. This works even though the global group cannot contain $-I$.

For $M_j=\bigwedge^j V$ with $j=1,3,5$, the invariant rational space is zero. The exact sequence with $\mathbf Q/\mathbf Z$ identifies
\[
 H^1(B,M_j)_{\rm tors}=H^0(B,M_j\otimes\mathbf Q/\mathbf Z).
\]
All odd primary parts vanish, and the dyadic part is killed by 2 by the approximation of $-I$. Thus the entire torsion is the image, **injectively**, of $(M_j/2)^\Gamma$ under the integral Bockstein $\delta_B$. This also explains why in the last case it is sufficient to construct the particular mod-2 fixed tensors below.

### A necessary four-form refinement for an actual Hodge restriction

This is the additional upper bound on the horizontal lattice. Let $\alpha=J_a$ be the restriction of an **integral Hodge class** of degree four on $Y$. Then there is a $\Gamma$-invariant function $z:(\Lambda/2)^3\to\mathbf F_2$, alternating in the sense that it vanishes on repeated arguments and is symmetric in characteristic two, with the law
\[
 z(u+v,r,s)=z(u,r,s)+z(v,r,s)+\bar\alpha(u,v,r,s),                 \tag{A}
\]
and the analogous laws in the other two slots. No assertion of sufficiency is needed.

To prove this, puncture the base once, writing $B^\circ$. The rational middle component of the Hodge class is zero by §4, and the last component vanishes upon restriction to $B^\circ$. In flat torus coordinates the invariant constant vertical four-form $\omega_\alpha$ is a global closed real form. It represents the given class over $B^\circ$: both have the same fibre restriction and lie in the $2^4$-eigenspace of $[2]^*$, which maps isomorphically to the invariants. In particular $\omega_\alpha$ has integral periods on the punctured total space.

On smooth integral three-boundaries set $\phi(\partial C)=\int_C\omega_\alpha\bmod\mathbf Z$. This is well-defined by the period statement. Extend it additively to smooth three-cycles with values in $\mathbf R/\mathbf Z$, possible by divisibility. On a fixed fibre evaluate $\phi$ on the three-torus parametrized by the three lattice vectors $u,r,s$, and call the value $h(u,r,s)$. Orientation changes give the usual signs and repeated arguments give zero: the chains comparing parametrizations lie in a torus of dimension at most three, where the four-form vanishes; for a repeated argument the image factors through dimension at most two. Sweeping the parametrized torus around a base loop in flat coordinates gives a cylinder with zero four-form integral, so $h$ is monodromy invariant. The triangle of vertices $0,u,u+v$ times the two circles $r,s$, mapped into the fibre by addition, gives
\[
 h(u+v,r,s)-h(u,r,s)-h(v,r,s)=\tfrac12\alpha(u,v,r,s)\pmod{\mathbf Z}.
\]
The possible orientation sign on the right is immaterial. This argument uses cycles on the smooth real bundle and needs no choice of a holomorphic differential character.

Consequently $2h$ is an invariant alternating trilinear form with values in $\mathbf R/\mathbf Z$. Such invariants are finite since the real representation has no fixed vectors (finitely many $g-I$ already have zero common kernel over $\mathbf R$). Their odd-primary part is zero, and the approximation of $-I$ kills them by 2. Hence $4h=0$. The law shows $h$ factors modulo 4 in each variable, since scaling along a single argument is additive on its cyclic subgroup. Now use an element congruent to $-I$ modulo 4: invariance gives $h=-h$. Thus $h$ actually takes values in $\{0,1/2\}$ and factors modulo 2. Identifying $1/2$ with $1\in\mathbf F_2$ gives (A). Surjectivity of $\pi_1(B^\circ)\to\pi_1(B)\to\Gamma$ justifies using the indicated group throughout.

### Two useful horizontal constructions

A monodromy-stable finite-index sublattice $\Lambda'\subset\Lambda$ containing $2\Lambda$ gives an algebraic abelian scheme $Y'$ with an isogeny $p:Y'\to Y$ of degree $[\Lambda:\Lambda']$: quotient $Y$ by the subgroup $\Lambda'/2\Lambda$ of $Y[2]$ and factor multiplication by 2. In the induced marking its lattice is $\Lambda'$ and $p$ is induced by inclusion. On any such scheme an invariant integral two-form of fibre type $(1,1)$ with an invariant quadratic refinement lifts to an algebraic divisor by exactly the §5 argument; a principal polarization on $Y'$ is not required. Also $H_1$ together with $H_{2b}$ for all $b\in R$ suffices to algebraize $2J_R$, by $H_1^2=2J_1$ and $H_1H_{2b}=2J_{\operatorname{Tr}(b)-b}$.

## 3. Case (1): one double factor and one simple factor

Use the lift of the product decomposition to $R_2/4$ by idempotent lifting, and on each of the two factors impose the cyclic subgroup generated by the constant matrix $\left(\begin{smallmatrix}0&-1\\1&-1\end{smallmatrix}\right)$ in $\mathrm{SL}_2$, independently. It has order three. These are elementary words over the two local factors (or factor the displayed matrix into elementary matrices). This is a condition modulo **4**, of odd order. The mod-2 representation is two copies of the standard two-dimensional $C_3$ representation on the first block and one copy on the second, with independent cyclic groups. In an odd wedge, either the simple block occurs once, or the first block occurs in odd degree 1 or 3, where it has no fixed vectors by duality. Thus no middle torsion occurs. All $H_b$ lift by odd-order averaging.

Choose $a\in R$ with reduction $(1,0)$. In $\Lambda/2=A^2$ let $\Lambda'/2\Lambda$ be the sum of $t(\mathbf F_2[t]/t^2)^2$ in the first block and the entire second block. This is stable, isotropic for $\bar H_a$, and of codimension two. Hence $H_a/2$ is integral on $\Lambda'$. Its refinement can be averaged there: the action on $\Lambda'/2\Lambda'$ factors through the original mod-4 image, since $4\Lambda\subset 2\Lambda'$. Take an algebraic line bundle $L$ on $Y'$ with this restriction. The algebraic rank-four vector bundle $p_*L$ has on a fibre
\[
 c_2(p_*L)=\binom42(H_a/2)^2=3J_{a^\#}.
\]
Indeed after isogeny pullback on that fibre the four summands are translates of the same line bundle, with the same first class; pullback is rationally injective and the fibre lattice torsion-free. Modulo 2 the multiplication operator of $a$ is the projection of ranks two and one, i.e. eigenvalues $1,1,0$, so $a^\#\equiv(0,1)$ has odd trace. This one Chern class and the even-trace product lattice give all of $J_R$.

## 4. Case (2): one truncated cubic factor

Use the mod-2 subgroup generated by the constant $\mathrm{SL}_2(\mathbf F_2)$ and $W=U_{t+t^2}$, where $U_b(x,y)=(x+by,y)$ on $A^2$. Write $U=U_1$. Use homology basis $e_0,e_1,e_2,e_3,e_4,e_5$ corresponding to $1,t,t^2$ on each of the two axes in order. Write $ijk$ or $ijkl$ for exterior monomials in the dual basis when describing forms, and $z_{ijk}=z(e_i,e_j,e_k)$ for values. Directly from $Q$ and the integral duality of §5,
\[
 \bar H_1=05+14+23,\quad \bar H_t=04+13,\quad\bar H_{t^2}=03,
\]
\[
 \bar J_1=1234+0235+0145,\quad\bar J_t=0234+0135,\quad\bar J_{t^2}=0134.
\]
Here and below a residual subscript denotes a choice of lift when an integral class is needed.

The constant $C_3$ already kills invariants in degrees 1 and 5. In degree 3 the constant $\mathrm{SL}_2(\mathbf F_2)$ has exactly one invariant line. Indeed the three standard copies split over $\mathbf F_4$ into the two order-three characters; the only weight-zero wedges are all three plus or all three minus, and a flip interchanges them. The invariant generator has coefficient $123$ equal to one: normalize the two eigenforms on each copy to have coordinates $(1,\rho)$ and $(1,\rho^2)$ with $\rho^2+\rho+1=0$, and sum their respective triple products. The flip swaps the two products since $\rho^3=1$.

Here are explicit relations which both eliminate this line and bound the horizontal lattice. For $\bar\alpha=A_0\bar J_1+A_1\bar J_t+A_2\bar J_{t^2}$ apply (A) to invariance of the indicated triple:

| element | triple | resulting equation |
|---|---|---|
| $U$ | 145 | $z_{124}=0$ |
| $U$ | 134 | $z_{014}=A_2$ |
| $U$ | 035 | $z_{023}=A_0$ |
| $U$ | 234 | $z_{012}+z_{123}+z_{024}=A_0+A_1$ |
| $W$ | 234 | $z_{124}=A_0$ |
| $W$ | 134 | $z_{123}+z_{124}=0$ |
| $W$ | 034 | $z_{012}+z_{023}+z_{014}+z_{024}=A_2$ |

For example $U$ adds $e_i$ to $e_{i+3}$ for $i=0,1,2$, while $W$ adds $e_1+e_2$ to $e_3$ and $e_2$ to $e_4$; expansion by (A) gives the table without division. With all $A_i=0$ the equations force $z_{123}=0$, killing the invariant line, hence there is no middle torsion. In general they force $A_0=A_1=0$. Thus only the residue line $\mathbf F_2\bar J_{t^2}$ is possible for an actual integral Hodge restriction.

The quadratic form $x^2+xy+y^2$ with values in $A$ is invariant under the constant special linear group, and changes under $W$ by $t y^2$. Extracting its top or its constant coefficient therefore gives invariant refinements respectively of $H_1$ and $H_{t^2}$ (the $t^2$ coefficient of $ty^2$ is zero). These divisor lifts, together with the always available $H_{2b}$, produce $2J_R$ and $J_{\operatorname{Tr}(t^2)-t^2}$, whose reduction is $\bar J_{t^2}$. They realize every possible integral Hodge restriction. No claim of an integral lift of $J_1$ is made; (A) rules it out here.

## 5. Case (3): the square-zero radical

### 5.1. Local model and level

Let $r_1,r_2\in R$ lift a basis of $\mathfrak n$. Then $1,r_1,r_2$ is a $\mathbf Z_2$-basis of $R_2$. Use the trace-dual basis in $D_2$, and write the coordinate forms of the homology lattice in order as
\[
           x, v_1,v_2, d,w_1,w_2.
\]
Thus $\bar H_1=xd+v_1w_1+v_2w_2$ in exterior notation and $\bar H_{r_i}=xw_i$. The same letters used in a quadratic polynomial refer to coordinate functions. Denote by $\mathfrak m$ the preimage of $\mathfrak n$ in $R_2$. We need
\[
                          \mathfrak m^2\subset 2\mathfrak m.          \tag{B}
\]
For $b\in\mathfrak m$, $b^2\in 2R_2$, so $v_2(Nb)\ge2$ from the determinant in rank three, also allowing zero norm. For $b,c\in\mathfrak m$ the element $bc/2\in R_2$ has norm divisible by 2, hence is a nonunit and belongs to $\mathfrak m$. This proves (B), including at deep conductors.

Take the group generated modulo 2 by the following substitutions on column coordinates (unlisted coordinates are fixed):
\[
 P:v_1\mapsto v_1+w_1;\qquad
 L_i:w_i\mapsto w_i+x,\ d\mapsto d+v_i\quad(i=1,2);\qquad
 D_2':v_2\mapsto v_2+x,\ d\mapsto d+w_2.                          \tag{C}
\]
One can impose the subgroup **modulo 4** generated by specific local lifts described next and $-I$; this avoids any ambiguity about their action on an index-two sublattice. Its mod-2 image is (C).

* Lift $L_i$ by a lower shear with the $i$-th radical dual basis element in $D_2$. For upper shears, $I_2/2I_2$ injects into $\operatorname{Hom}_A(A^*,A)$ since an upper entry mapping $D_2$ into $2R_2$ is in $2I_2$. Every such reduced map kills the dual of $1$ and takes the two other dual basis vectors into $\mathfrak n$: each of the latter is killed by the other radical generator, and multiplication by its own radical generator gives the dual of 1. The resulting $2\times2$ matrix is symmetric by the trace pairing. The source has dimension three, so **all** symmetric blocks occur. Choose the block with only entry $(1,1)$ nonzero for $P$.
* Lift $D_2'$ by $\operatorname{diag}(u,u^{-1})$ with $u=1+bc$, where $b\in I_2$ has block with only entry $(2,2)$ nonzero, and $c\in D_2$ is the second radical dual. Then $bc\equiv r_2\pmod2$, so $u$ is a unit. This diagonal is a shear word by $U(b)L(c)=L(c/u)\operatorname{diag}(u,u^{-1})U(b/u)$. Thus the advertised CRT realization works also in this nonfree case.

The polynomial $xd+v_1w_1+v_2w_2+v_1$ refines $H_1$ and is invariant under (C). For $H_{r_i}$ use $xw_i+w_i$. Thus all $H_a$ lift by addition and by the refinements of twice any form. Their products realize exactly the even-trace sublattice in $J_R$.

### 5.2. The upper bound on actual Hodge restrictions

Index the homology basis $0,\ldots,5$ in the displayed coordinate order. Then
\[
 \bar J_1=0134+0235+1245,\qquad \bar J_{r_1}=0245,\qquad \bar J_{r_2}=0145.
\]
In (A), invariance of triple $023$ under $L_2$ gives $z_{235}=\bar\alpha_{0235}$, while invariance of $125$ under $L_1$ gives $z_{235}=\bar\alpha_{1235}=0$. In the first equation the extra $e_3$ in $L_2e_2$ does not contribute because the third argument is already $e_3$. Hence the coefficient of $\bar J_1$ is zero. This is exactly the even-trace condition. Every possible horizontal Hodge restriction has therefore already been realized by products.

### 5.3. All fixed odd tensors

Let $W=\langle v_1,v_2,w_1,w_2\rangle$ with the standard symplectic pairing between $v_i,w_i$. The subgroup generated in (C) contains transformations
\[
 x\mapsto x,\quad t\mapsto t+\langle s,t\rangle x\ (t\in W),\quad d\mapsto d+s+c_s x
\]
for $s$ spanning, and indeed running over, $W$. For $s=v_i,w_2$ these are displayed; for $w_1$ take $(PL_1)^2$ (the extra $x$ term in $d$ is harmless). Compositions add the parameters $s$. It follows that the degree-one fixed forms are exactly $\langle x\rangle$ and degree five is one-dimensional by symplectic duality.

Write a three-form as $xd a+x b+d c+h$ with $a\in W$, $b,c\in\bigwedge^2W$, $h\in\bigwedge^3W$. Reducing invariance modulo $x$ gives $s\wedge c=0$ for all $s$, so $c=0$. The remaining condition is $s\wedge a+\iota_{\langle s,-\rangle}h=0$. Contract once more by the same functional: $\langle s,a\rangle s=0$ for all $s$, so $a=h=0$. Finally $P$ fixes exactly the span of $v_1w_1,v_2w_1,v_2w_2,w_1w_2$ in $\bigwedge^2W$. The degree-three fixed forms are therefore
\[
         xv_1w_1,\quad xv_2w_1,\quad xv_2w_2,\quad xw_1w_2.         \tag{D}
\]
In particular the no-torsion argument from the good primes could not simply be extended to this level.

### 5.4. Algebraic middle-column torsion

First recall an edge calculation. For a family of real tori with zero section and an invariant mod-2 fibre covector $u$, its mod-2 character extends to the total space by taking it to be zero on the section in the split fundamental group. Its integral Bockstein is a torsion degree-two class, hence algebraic by Lefschetz. Its first Leray graded class is $\delta_B(u)\in H^1(B,V)$. One may see this by lifting the character on trivializing disks to integral fibre covectors: their differences divided by 2 on overlaps are exactly the base connecting cocycle. Equivalently do this over a punctured base, a graph up to homotopy, and use injection of $H^1$ of the closed base with these coefficients into that of the punctured base. Cupping with a divisor whose integral restriction is $F$ gives graded class $\delta_B(\bar F\wedge u)$. The same statements hold on isogenous families. Finite isogeny pushforward respects the filtration and induces the ordinary fibre trace on these coefficients (on the graph this follows by local trivializations); it commutes with the connecting homomorphism.

In particular $\delta_B(x)$ is algebraic in degree two. Its product with an $H_1$ divisor gives the Bockstein of the sum of the first and third tensors in (D). For the other generators take $\Lambda'=\ker(x:\Lambda\to\mathbf F_2)$, so $p:Y'\to Y$ has degree two. On this lattice both $F_i=H_{r_i}/2$ are integral. **They admit invariant refinements**, as follows.

In the first summand use basis $2,r_1,r_2$ of $\mathfrak m$ and keep the second summand unchanged. Denote the new first coordinate by $X$ and the vector dual to coordinate $d$ by $e_d$. By (B), $e_d$ lies in the radical of each $\bar F_i$ since the scalar coefficient of $r_i\mathfrak m$ is divisible by 4. On $\Lambda'/2\Lambda'$ the lower lifts in (C) change only $d$: a product of two radical elements is even, and the first scalar input is even. The diagonal lift also acts trivially modulo the line $\langle e_d\rangle$: on $\mathfrak m$ use $(u-1)\mathfrak m\subset 2\mathfrak m$, and on $D_2/2$ use the displayed substitution. The upper lift fixes $e_d$: its only possible extra component is in coordinate $X$ as it fixes $e_d$ on $\Lambda/2$; that component would contradict preservation of the radical, since $\bar F_i(e_X,e_{w_i})=1$. Thus on the quotient by $e_d$ the whole image is generated by a single upper shear, because $-I$ reduces to the identity and the action factors through the specified mod-4 level. Both forms descend to this quotient. A single linear automorphism $g$ preserving an alternating form always fixes some refinement in characteristic two: for any refinement $q$, the linear defect $q\circ g-q$ vanishes on $\ker(g-I)$ and hence equals $\ell\circ(g-I)$ for a linear functional $\ell$. Use $q+\ell$, and pull it back from the quotient. This proves the claim and supplies algebraic divisors with restriction $F_i$ on $Y'$.

The covectors $v_2,w_2$ restricted from the original lattice are fixed modulo 2 on $\Lambda'$ by (C). Take their Bockstein divisor classes on $Y'$, multiply by the $F_i$ divisors and push forward by $p$. On rational fibre cohomology trace is twice inverse pullback; thus, for an integral representative $b$ of one of these original covectors,
\[
                p_*(F_i\wedge p^*b)=H_{r_i}\wedge b.
\]
This is an equality of integral fibre classes, so it can be reduced modulo 2 even though inverse pullback alone could not. The three choices $(i,b)=(1,v_2),(2,v_2),(1,w_2)$ supply the second, third and fourth tensors in (D) under $\delta_B$. Together with the sum already constructed they give **every** torsion class of the degree-four middle graded piece by algebraic cycles in filtration one. Finally multiply the third such class, for $xv_2w_2$, by an $H_1$ divisor. Its graded Bockstein argument becomes $xv_1w_1v_2w_2\ne0$, spanning the unique fixed degree-five line. This algebraizes the entire degree-six middle torsion as well. These constructions require no integral splitting of Leray.

## 6. Consequence and scope

For (1) the full horizontal lattice is algebraic, and the odd column is torsion-free. For (2) the actual degree-four Hodge restrictions are exactly the preimage of the single residue line $\mathbf F_2\bar J_{t^2}$, with no middle torsion. For (3) those restrictions are exactly the even-trace sublattice, and the possible odd-column torsion is realized algebraically as just shown. In degree two integral Lefschetz already suffices, and degree six has the zero section as horizontal generator. The unmodified special fibres and coinvariant argument cover the last filtration in every case. In §6 one must therefore subtract an algebraic representative of the *torsion middle projection* in case (3) before passing to filtration two. The rational no-middle-Hodge-class step is unchanged since the new levels are still finite-index arithmetic groups with the same rational monodromy and the same domain.

This gives the all-degree integral existence statement for every order, with the appropriate 2-level. It is not an upgrade of the proof for an arbitrary unrelated level or arbitrary base. In particular, replacing the original even-discriminant sentence by a claim that all invariant fibre four-forms lift integrally would be false for the two local constructions above.
