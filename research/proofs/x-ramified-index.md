# X.7 · A local multiplicity criterion for moving a nonnormal cubic action

## 1. Geometric input, and exactly what is missing

Use the Picard-16 double plane $(S_0,h)$ of [IX.83b §§1–4](ix-nonnormal-hilbert.md), $h^2=2$. The **entire** rational space $W=h^\perp$ in $H^2(S_0)$ has rank 21, not the central transcendental rank. It has the integral self-adjoint operator $B$ with polynomial $b^3-7b+2$; take zero on $h$. The order of this generator has index two, and $E=\mathbf Q(b)$ has discriminant 316. Over the three real places the signatures on $W$ are $(2,5),(0,7),(0,7)$. The central operator comes from an actual graph, transpose and divisor corrections. The deformation is the **five-dimensional** marked active period quadric, not the full double-plane moduli space; see [central construction §1](../reviews/x-k3-seed.md) and [independent reconstruction §§1–2](../reviews/x-seed-ref.md).

Put $X=S_0^{[2]}$, $2\delta$ the exceptional divisor. Use incidence to include $W$ in $H^2(X)$, with Beauville form $q$. Define $B_L$ by $q(B_Lx,y)=\int_X Lxy$. Require an actual surface subscheme $Y\subset X$ with ideal $I$ satisfying

* $B_{[Y]}|_W=a+cB$ **into the full $H^2$**, $c\ne0$;
* $\int_X\operatorname{ch}_3(I)x=0$ for every $x\in W$;
* $[Y]^2$ odd and $D=(20-\chi(I,I))/2=\chi(\mathcal O_Y)-([Y]^2-17)/2\ge0$.

The following is a **sufficient condition**, not the assertion of such a Hilbert point. Let $k=\operatorname{ext}^1(I,I)$, $m=k-D$. In minimal coordinates cut the completed central Hilbert scheme at this point by $D$ independent parameters of the smooth ambient space to an isolated slice with equation ideal $J\subset R_0=\mathbf C[[x_1,\ldots,x_m]]$.

**Criterion.** Odd Hilbert–Samuel multiplicity $e_{R_0}(J)$ suffices. More generally a nonzero signed index in §2 suffices. Either implies algebraicity of the full cubic action on a nearby five-dimensional period germ and rational HC on the corresponding very general Picard-one self-squares. The criterion uses no surjectivity of the tangent map from the central point, no unramified section, no positivity of a virtual fundamental class, and no regular-sequence hypothesis on $J$.

Here is the precise implication to actual cycles. On this germ the entire character remains Hodge. The ordinary contraction count is 16; the extended **Gram** rank on the full middle Serre space is 18, not the image dimension in general. In the 25-dimensional operator model the complementary rational four-space cannot contain another copy of the cubic spectrum: with such a copy the RR square would be $56c^2+12(d'/5)^2>20$ for the residual rational eigenvalue $d'$, and $c$ is a nonzero integer (even for this placement). Thus the cap calculation has kernel of dimension five. See [the detailed rank proof](../reviews/x-seed-ref.md#2-dimension-parity-and-the-off-shell-argument), which also explains why the ordinary reduced DT count is $D-1/2$ and does not prove movement.

By [the formal construction §3](../reviews/x-k3-seed.md#3-why-a-nonreduced-central-complete-intersection-suffices), in the full power series ring $R=\mathbf C[[t_1,\ldots,t_5,u_1,\ldots,u_k]]$ there is a residual system
\[
 v=(f_1,\ldots,f_m,g_1,\ldots,g_m),\qquad \sum f_i g_i=0.                 \tag{1}
\]
This is an identity **before** imposing the equations. The proof uses the Dolbeault complex of a resolution of $I$, solves for the complement of cohomology, and uses Bianchi to write the full curvature as a matrix times the Kuranishi equations. Pairing the flat Chern character with the continued complementary forms gives exact trace rows. Eliminate a unit 18-minor, then split the remaining nondegenerate symmetric relation by formal congruence. The central ideal is the genuine Hilbert ideal; solutions over Artin thickenings give flat ideal sheaves by the resolution and determinant argument there. Thus a horizontal component in (1) supplies actual algebraic movement by the relative Hilbert scheme, not just a moving cohomology class. Properness, locally constant cycle class in a marking and trace or specialization give the same class on the germ. Incidence, multiplication by that class and transpose incidence realize $a+cB$ on nearby $W$. At very general periods $W=T$, with endomorphism field exactly $E$ as checked in the central audit. Subtract $a$ times the diagonal, divide by $c$, compose and use Künneth. This explains precisely why an example satisfying the test would matter.

## 2. An index on the small central ring

Retain the $D$ slice coordinates $b'$ as parameters; set $A=\mathbf C[[t,b']]$, $R=A[[x_1,\ldots,x_m]]$ and $B'=R/(v)$. Then $B'$ is finite over $A$ by completeness and finiteness of the central slice. On $\Lambda^\bullet R^m$ form the two-periodic complex
\[
   d=f\wedge+\iota_g,\qquad d^2=0,\qquad
   I_0=\ell H^+(d_0)-\ell H^-(d_0),
\]
where $d_0$ denotes reduction modulo $(t,b')$. Each entry of $v$ acts null-homotopically by the Clifford anticommutators, so both total homologies are finite $B'$-modules. Reversing orientation can reverse the sign of $I_0$ and has no other effect.

For a successive parameter $a'$ the reduction exact sequence has outer terms $H^\pm/a'H^\pm$ and $H^\mp[a']$. At the generic point of $a'=0$ the difference of the dimensions of the quotient and kernel of multiplication by $a'$ on a finite module is its rank, by the DVR structure theorem. Induction gives
\[
             I_0=\operatorname{rk}_A H^+(d)-\operatorname{rk}_A H^-(d).
\]
Thus a nonzero index forces $B'$ to be dominant over $A$. In particular the central dimension is exactly $D$. If the central homology is concentrated in one parity and faithful over $R_0/J$, the surviving total homology is $A$-free by regularity of the parameters and the exact sequences. The matrices of lifts of a basis of $R_0/J$ acting on it are independent modulo the maximal ideal, hence split independent. So $B'$ is finite **free** of that rank. This passes to the completed relative Hilbert ring: the formal solution gives a map to $B'$ which is an isomorphism modulo the five base variables, and the target is flat in those variables. Lift generators by completeness and apply Nakayama to the kernel. See [index audit §§1–2](../reviews/x-index-ref.md), also for a finite matrix computation of the two central homologies.

For the multiplicity test deform to $G=\operatorname{gr}_J R_0$ by $R_0[z,J/z]$, differential of the section $v_0/z$. The quotient by its entries is $(R_0/J)[z]$, so homology is finite over the parameter line; specialization proves equality of the indices at zero and one. On $G$, write $h(w)/(1-w)^m$ for the Hilbert series, $P(w)$ for the series of the **sum** of graded homologies and $U(w)$ for that of the boundaries. As the differential has degree one,
\[
       P(w)=2^m h(w)/(1-w)^m-(1+w^{-1})U(w).
\]
Here $P$ is a polynomial and $U$ is regular at $-1$. Hence $I_0\equiv P(-1)=h(-1)\equiv h(1)=e_{R_0}(J)\pmod2$, proving the stated sufficient test. In the empty case $m=0$ use index one. The multiplicity is the normalized leading coefficient of $\ell(R_0/J^a)$, **not** the colength of $J$.

There is an exact refinement. The linear symbols map $\operatorname{Proj}G$ finitely into the split quadric of dimension $2m-2$, $m\ge1$. With multiplicities let the middle cycle have coefficients $a_1,a_2$ in the two maximal-plane families. Then
\[
             e(J)=a_1+a_2,\qquad |I_0|=|a_1-a_2|.
\]
Indeed Euler difference is additive on graded modules, ignores shifts and vanishes on finite-length modules. On the support filtration of the quadric it vanishes below the middle by the folded Koszul calculation on smaller linear spaces. It takes opposite unit values on the two families. The cell recursion and cycle-to-sheaf argument, including the determination of the absolute value from **any** admissible quadratic relation on minimal equations, are in [index audit §3](../reviews/x-index-ref.md#3-an-exact-unsigned-test-from-the-central-ring-alone). This is not an intersection with the reduced tangent cone.

## 3. Ternary slices and counterexamples

For $m=3$ and basepoint-free leading quadrics let $l$ be their span dimension. The results, including higher corrections, are:

| $l$ | absolute index | central consequence |
|---:|---:|---|
| 3 | 8 | complete intersection |
| 4 | 0 | vertical model exists |
| 5 | 0 | vertical model exists, even with odd length |
| 6 | 4 | square-zero slice, finite free movement |

The six relations on all ternary quadrics are the cofactors of the symmetric Veronese matrix. Up to congruence ranks $1,2,3$ of the coefficient form give relation ranks $3,4,6$. Restriction of the ambient split form to the minimal coefficient image has rank at least $2l-6$. For $l=6$ this gives the Plücker model of minors of the matrix with rows $(x,y,z,0),(0,x,y,z)$. Its alternating matrix and Pfaffian adjoint are the two spin maps. One homology vanishes, the other is the faithful four-dimensional cokernel of that two-row map, by the height-three syzygies. For $l=4,5$ an exact vertical model is
\[
          (-x^2,-y^2),\quad(z^2,-w^2),\quad(zw-xy,zw+xy),
\]
where each pair is $(f_i,g_i)$. Take $w=t_1$ or $x+y+t_1$. The dot relation is exact; the reduced common zero forces $x=y=z=w=0$, hence $t_1=0$. The second central slice has length five. This falsifies an inference from isolatedness, odd **length**, or tangent dimension three. These are formal equations, not claimed K3 examples.

More generally, for a stretched central slice of Hilbert function $(1,3,1,\ldots,1)$ with last degree $j\ge2$, choose $z^j\ne0$ and $xz=yz=0$. Products on $x,y$ are multiples of $z^j$. For rank zero of this binary pairing the index has absolute value $j+3$ and there is finite free movement. For rank one it is $j-2$; rank two is impossible. Hence every such slice of length at least six works. Proofs and the higher-order qualification are in [index audit §§4–5](../reviews/x-index-ref.md#4-ternary-basepoint-free-quadrics-classification-and-the-flat-case). Independently, if $s$ is the actual obstruction rank on the five active directions, $m-s\le2$ and central dimension at most $D$ suffice by [the radical elimination](../reviews/x-seed-ref.md#3-a-stronger-positive-criterion-eliminate-the-actual-radical). The latter criterion is not a consequence of parity.

## 4. Why the central surfaces already available do not finish this

1. For a simple sheaf $E_0$ in the rank-18 setup, a non-isotropic extra vector in the perpendicular to the minimal equation coefficients after trace elimination kills **every** isolated-slice index. Correct it by maximal-ideal terms to be perpendicular to the entire central section; its odd invertible Clifford operator exchanges the homologies. The [geometric test §§1–3](../reviews/x-index-geometry.md) gives such a vector if for some line bundle $L$, $0\le p\le2$, the group $H^{p+1}(E_0\otimes L^{-1})$ vanishes and cup by the antiholomorphic symplectic class from degree $p$ to $p+2$ has rank at least two. Products of the lifted maps and Serre-duals give a nondegenerate matrix pairing of rank $r^2$; the old Gram loses at most one dimension. The same analysis at rank one excludes regular smooth subcanonical surfaces with an ample ambient canonical lift under the character hypotheses. In particular the high-twist free-column surfaces, even unpadded, have zero index. This is **not** a proof that every deformation of these surfaces is vertical.
2. For any effective surface cycle $Z$ with the indicated fourth character and no component contained in $2\delta$ or equal to the plane of double fibres, set $d$ equal to its incidence degree at a general point and $t'=Z\cdot c_2(\mathcal O_S(h)^{[2]})$. The [excess calculation §4](../reviews/x-index-geometry.md#4-a-lower-bound-for-effective-fourth-characters-including-excess-contacts) gives $Z^2\ge49c^2+(d^2+(t')^2)/2$. It uses the blowup of that plane and $N_{P/X}=\Omega_P^1$, so allows excess curves, not just isolated contacts. Here $|c|\ge2$, so dimension-two sheaves on these supports have Euler square at least 196. Smooth connected surfaces for the ideal test require $p_g\ge91$, or $98$ when the ordered pullback is irreducible. Thus small surfaces do not realize the formal small slice merely by adjusting their Chern numbers.
3. The isolated Cohen–Macaulay attachments in [IX.83d](ix-nonnormal-complex.md) cannot move even over a ramified component by [the Artin argument §5](../reviews/x-seed-ref.md#5-isolated-cohenmacaulay-corrections-obstruct-ramified-branches). Curve attachments and other higher-rank objects are not covered. No actual horizontal Picard-one component has been constructed here.

## 5. A different deformation route: the rank-fifteen join

For the discriminant-148 balanced join [IX.144](ix-half-join.md) one might add one or two totally positive directions and leave the old field space by a new integral transition. The [projection calculation](../reviews/x-reflection-ref.md) excludes **all** such $E$-linear identifications of two old periods avoiding the unit mirrors of types $1,2,3$, not only mixed reflections. It assumes a common full integral lattice preserved by the old actions, up to total signs, acting trivially on the added directions after the signs are removed. No primitive $O$-splitting is assumed. Rank one of the projection is excluded by its diagonal tests; rank two reduces via the finite product of the two involutions, cyclotomic angles and dyadic determinant to a complete exchange, also excluded by the perpendicular determinant. The separate [primitive square-two analysis](../reviews/x-enhanced-ref.md) exhibits **mixed rational-lattice roots** on the small smoothings in the specified gluing. A rational ambient reflection is not an integral field-linear exit. In the fixed compact quotient charts, preserving the old space forces the projection of the positive-degree period line to the now constant definite complement to vanish after finite cover. This is a restriction on that deformation method, not on the existence of other rank-21 families.
