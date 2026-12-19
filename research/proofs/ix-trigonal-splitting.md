# IX.123 · Algebraic trigonal pencils with a rank-four totally toric summand

## 1. A positive lifting theorem

There are algebraic one-parameter families of smooth trigonal curves of genus seven whose Jacobians split up to isogeny into dimensions **four and three**, with a semistable limit having six necks between a rational component and a smooth genus-two component. The fourfold factor is totally toric at that limit. The threefold has toric rank one and abelian quotient isogenous to the genus-two Jacobian. In the graph of six ordered edges one can specify the rank-one complementary direction to be
\[
                  R=(-5,-3,-1,2,3,4).
\]
In fact the construction works for rational directions in a nonempty Zariski open of the sum-zero space. Both factors are nonisotrivial. After finite base change the projector is an **algebraic endomorphism up to isogeny of the generic Jacobian**, not just a limiting action. In the terminology of the earlier local tests the complement can be geometrically realized, although no K3 surface, fixed active differential, or real multiplication is asserted here.

We prove this by controlling two independent period conditions. Killing the periods on the handles does not suffice: the four remaining mixed graph periods must separately be made rational. Retaining their exponential constants is essential.

## 2. Coordinates, markings and the equations

Use the six-root case of the trigonal equations, without an end hypothesis or a K3 condition:
\[
           2s^2 r^3-b(u)r-d(u)=0,\qquad b=\prod_{i=1}^6(u-u_i),
                      \quad \deg d\le9,\quad d(u_i)\ne0.              \tag{1}
\]
Here the parameters besides $s$ are the ordered distinct roots and ten coefficients of $d$. The equations at infinity in $1/u,r/u^3$ complete the smooth curves for small $s\ne0$. As in [IX.120 §2](ix-tail-rank.md), the limiting pieces are $r=-d/b$ and $v^2=b$, the latter from $v=\sqrt2 sr$, joined at the six roots. At each node take $q=1/r$, $v_1=s/q$, with
\[
                  b+q d=2v_1^2,\qquad qv_1=s .                       \tag{2}
\]
The remaining charts away from the nodes are smooth in the small coordinate $r$ and the large coordinate $sr$ respectively, including the three unramified infinity points. The eighteen simple discriminant roots give genus seven. The standard residue basis is
\[
       (P+rQ)\eta,\qquad \eta=du/(b-6s^2r^2),\qquad
                     \deg P\le4,\quad \deg Q\le1.
\]
Use the local system on the $s$-disk with the additional identification $s\leftrightarrow-s$ from (1). One half-turn operator $T$ fixes the five independent edge loops and has eigenvalue $-1$ on the four-dimensional handle quotient, while $T^2$ is the product of the six neck twists. The generalized plus and minus spaces are rational symplectic orthogonal summands. The minus space is spanned by differences of exchanged lifts of closed handle paths avoiding the branch points. Indeed the square fixes them, and they project onto the whole handle space by the hyperelliptic involution. The plus space has a rational Lagrangian of edge loops, with period values in
\[
                  H=\{m\in\mathbf Q^6:\sum m_i=0\}.
\]
Concretely the loop $\gamma_i$ is oriented positively on the small sheet about $u_i$; $\sum\gamma_i=0$. For $n\in H$ choose a rational dual crossing $\beta_n$ running into the necks from the small side with counts $n_i$, projected to the plus part and modified by rational edge loops to make the space of crossings isotropic. Such choices exist by symplectic linear algebra, and the twist logarithm takes $\beta_n$ to $\pm\sum n_i\gamma_i$, with common sign. The pairing on $H$ is the dot product. We make these choices locally flat in the other parameters.

Put $M=R^\perp\cap H$. The desired flat rational eight-space in homology uses $M$ on both the loop and crossing sides. We allow a rational change of the dual crossings by a symmetric loop-valued map. For a rational basis $m$ of $M$, normalize a holomorphic form $\omega_m$ by the five independent loop periods $2\pi i m_i$ and zero periods on a fixed Lagrangian of the minus space. These seven conditions have a unique solution by the bilinear relations. The **eight handle equations** set to zero the remaining two minus periods for each $m$. The **four graph equations** set
\[
                            (2\pi i)^{-1}\int_{\beta_R}\omega_m         \tag{3}
\]
to fixed rational constants. A symmetric rational change of the crossings can subtract all four constants: prescribe the mixed block of a symmetric form on $M\oplus\mathbf Q R$, using the dot product to convert it to a loop map. The logarithmic term in (3) vanishes since $m\cdot R=0$. These twelve equations are exactly that the specified eight-space is Hodge after that change. In fact the four independent forms annihilate its symplectic complement, and span the required half-dimensional positive space there in the annihilator. Conversely a polarized Hodge splitting gives these normalized forms. The choice of space is invariant under the full-turn logarithm, so this calculation is not a splitting at just one point.

## 3. The handle differential

Use the basis with the last two forms multiplied by $s$ as in IX.118a. The period matrix used for normalization is analytic and invertible at zero: on the small side it is interpolation, on the handle Lagrangian it is the period matrix of the two holomorphic forms on $v^2=b$ up to a nonzero factor. The changes of sign under the half-turn give
\[
                \omega_m=(P+O(s^2)+s^2 r(Q+O(s^2)))\eta,
                      \qquad P(u_i)=b'(u_i)m_i .                       \tag{4}
\]
All expansions here are holomorphic also in nearby coefficient parameters, by taking fixed paths away from branch values. Divide the eight remaining minus periods by $s$ to get analytic equations. At zero, their vanishing is exactly that the second-kind differential $P d\,du/v^5$ is cohomologous to a holomorphic form: its finite poles have zero residues by odd parity, and it is regular at both infinities. The unknown holomorphic term in (4) is determined by the Lagrangian normalization, so cohomology modulo holomorphic forms measures the remaining two periods isomorphically. This follows either from the normalized period matrix or from the bilinear pairing with $du/v,u\,du/v$.

For $P=u^k$, $k=0,\ldots,4$, pair with $u^jdu/v$, $j=0,1$. Up to an overall nonzero constant the result is the following ten-by-ten linear operator on $d=\sum_{e=0}^9 d_e u^e$, rows ordered by $2k+j$:
\[
     A_{2k+j,e}=\sum_i\left(
       \frac{(3k+3e+j)u_i^{k+e+j-1}}{b'(u_i)^3}
       -\frac{4b''(u_i)u_i^{k+e+j}}{b'(u_i)^4}\right).                 \tag{5}
\]
The term with zero multiplier is zero. To check (5), in $z^2=u-u_i$ the first form has principal powers $z^{-4},z^{-2}$ and its primitive has multipliers $-1/3,-1$ there. Multiply by the second form and take the residue. The correction factors in the two forms are $-5b''/(4b')$ and $-b''/(4b')$ in the $z^2$ terms. Together with the primitive multipliers and a common rescaling this gives $-4b''/b'$ as displayed. The bilinear relation with second-kind forms gives the claim.

Where $A$ is invertible, prescribe the rank-one right side
\[
          (Ad)_{2k+j}=c_j\sum_i R_i u_i^k/b'(u_i),\qquad(c_0,c_1)=(1,7).  \tag{6}
\]
The eight handle equations at zero are then satisfied with surjective differential in $d$, because the right side kills exactly the interpolation hyperplane $M$ in its first argument. Use the two remaining coordinates in this linear system to impose a transverse slice: keep the two values of the functional on $m=R$ as in (6). This is an algebraic condition on the parameters independent of $s$. On this slice the eight divided equations uniquely solve for the remaining coefficients near the central solution, analytically in $s$ and the roots. At $s=0$ that solution as a function of the roots is exactly (6).

## 4. The four graph constants

For integral $m\in M$ and integral $R$ the exponential of twice the unscaled crossing integral has limit, up to a root of unity,
\[
        \prod_i H_i^{m_i},\qquad
 H_i=\left(\frac{d(u_i)^2}{b'(u_i)^3}\right)^{R_i}
                     \prod_{j\ne i}(u_i-u_j)^{3R_j}.                  \tag{7}
\]
We explain both the constants and the extension in this formula. The limiting forms on the small sphere and large double cover are respectively
\[
        \sum_i m_i\,d\log(u-u_i),\qquad
                      -\tfrac12\sum_i m_i\,d\log(u-u_i).
\]
Indeed $P/b$ has those partial fractions and (4) gives the factor $-1/2$ on the large sheets. There is no added holomorphic tail term in the limit. In (2) the coordinates of the two marked points are
\[
 u-u_i=-(d(u_i)/b'(u_i))q+\cdots,\qquad
 u-u_i=(2/b'(u_i))v_1^2+\cdots
\]
on the respective components. For a passage into a neck on the small side, subtract the constant of the tail primitive from that of the small primitive and add $m_i\log s$. This gives, modulo rational multiples of $2\pi i$,
\[
      m_i\log s+m_i\log(-d(u_i)/b'(u_i))
       +\tfrac12m_i\log(2/b'(u_i))
       +\tfrac32\sum_{j\ne i}m_j\log(u_i-u_j).
\]
Multiply by $R_i$ and sum. The common terms cancel by orthogonality; interchanging the two indices in the last term changes signs in the log arguments only. Rational corrections to dual paths cause only rational constants: limiting periods on the components are rational multiples of $2\pi i$, the edge periods are prescribed, and handle differences have limit zero. This proves (7). In particular it would be incorrect to discard the variation of the node coordinates on either component.

For the analytic extension, (4) is a regular relative dualizing form at each node. Indeed on $qv_1=s$ the term $s^2 r=qv_1^2$ is regular, and differentiating (2) at fixed $s$ gives $du/(b-6s^2r^2)=(dq/q)/(b'+q d')$ with regular unit denominator there. The Laurent constant of the multiplier of $dq/q$ is exactly the prescribed loop residue. Integrating the remaining terms of the convergent two-variable series along the annulus gives bounded functions with limits the corresponding regularized integrals on the branches (off-diagonal monomials $q^a v_1^b$ have primitive $q^a v_1^b/(a-b)$). Thus (3) is bounded after cancellation of the log and single-valued around $s=0$ by the twist formula. It extends holomorphically, locally also in the other variables. The use of rational constants in (7) is locally consistent: the path choices and log branches can be fixed on a parameter neighborhood.

## 5. Dominance and a finite certificate

Fix $u_1=-3,u_2=-2$ and use (6) for $d$. Consider the algebraic torus map given by (7) on a lattice basis of $M\cap\mathbf Z^6$. Its differential has full rank precisely when the four logarithmic derivative columns of $H$ together with $\mathbf1,R$ span the entire six-space. The following certificate is taken at $u=(-3,-2,-1,1,2,3)$ modulo 101, with the specified $R$ and $(1,7)$:

* $\det A=23$, and $d$ in increasing coefficient order is $(30,92,58,38,93,6,39,86,88,28)$. Its six values are $(87,43,58,53,76,26)$.
* The four derivative columns in order $u_3,\ldots,u_6$, written as rows, are
\[
 \begin{pmatrix}
 89&37&77&44&33&45\\
 87&30&4&98&47&1\\
 24&23&55&28&91&13\\
 83&68&15&99&6&57
 \end{pmatrix}.
\]
The determinant after prepending the rows $\mathbf1,R$ is $25$.

For reproduction take $V_i=\prod_{j\ne i}(u_i-u_j)$, $W_i=2V_i\sum_{j\ne i}1/(u_i-u_j)$ for $b',b''$. Solve (5)–(6) by elimination. For each moving root vary it by $\epsilon$ modulo $\epsilon^2$, solve $A\dot d=\dot{\mathrm{rhs}}-\dot A d$ and take the column
\[
 R_i\left(2\frac{\delta(d(u_i))}{d(u_i)}-3\frac{\delta V_i}{V_i}\right)
                 +3\sum_{j\ne i}R_j\frac{\delta u_i-\delta u_j}{u_i-u_j}.
\]
Here $\delta(d(u_i))$ includes motion of the argument. This certificate uses no approximation to periods. Nonvanishing persists on a nonempty rational open of directions $R$ by (5)–(6), since the derivatives after writing them in this form depend rationally on the direction. Clear denominators in any rational direction before using the torus characters.

Consequently the torus map is dominant. On the open with all the required nonvanishings its constructible image contains a nonempty Zariski open in the four-torus. The torsion tuples are Zariski dense there (apply the univariate assertion successively), so choose a preimage of one of them in this good open. This step uses algebraicity of the **limiting** exponential map, not analytic density of roots of unity in $\mathbf C^*$. At that preimage the four constants (3) at zero are rational by (7), and their analytic derivative on the solution of the handle equations has full rank by the same certificate and openness. Keep these constants fixed. The implicit function theorem gives a simultaneous analytic solution in the four moving roots and the eight remaining coefficients for every sufficiently small $s$. On $s\ne0$ this is an actual Hodge splitting. In the algebraic parameter slice keeping the two fixed roots and the two transverse conditions after (6), the local solution for this flat projector is precisely a smooth one-dimensional germ. In particular it is not merely a compatible first-order vector.

## 6. Algebraic realization

Here are details to avoid replacing an algebraic family by an analytic one. The parameter slice just used is algebraic and on the open with smooth fibres (1) defines a smooth projective family, for instance by the compactification in the line bundle of degree three. Its relative Jacobian is an abelian scheme. Work near a noncentral point of the constructed analytic curve with a flat marking. Multiply the fixed rational orthogonal projector by a common denominator to get an integral endomorphism of the homology lattice. Wherever this is Hodge it gives an actual homomorphism of complex tori and hence of abelian varieties, by the weight-one description and projectivity.

The graphs of such homomorphisms belong to the relative Hom scheme, a countable union of finite-type algebraic pieces obtained from the relative Hilbert schemes by the graph and group-law conditions. Its fibres are discrete by rigidity, and the integral action in a local marking is locally constant on each analytic piece, by continuity of the homology map of the universal morphism. There is a component whose image contains a subarc with this fixed action. To see this directly, cover the pieces over the marked neighborhood by countably many small analytic neighborhoods on which the action is constant, and retain those with the given action. Every image lies on the smooth analytic solution curve, and these images cover that curve. Zero-dimensional pieces alone cannot cover it. A positive-dimensional local branch has nonconstant map by discreteness, and dimension one by the local equations. One may take an irreducible algebraic component through a general point of such a branch: every local branch through that point has the same action and dimension at most one. Its image closure is therefore an algebraic curve containing an open analytic arc of the solution. The entire germ approaching $s=0$ lies in that closure by analytic continuation. Normalizing the curve and taking a finite extension if necessary gives the algebraic family and the graph of the endomorphism generically. At the indicated end, finite ramification merely multiplies the logarithm and leaves the two toric ranks unchanged.

By the polarization the projector and its complement give four- and three-dimensional factors. The nilpotent has ranks four and one on them, respectively; the remaining weight-one part is exactly the genus-two handle space on the latter. Equivalently use the normalization sequence for the two components and six nodes, giving torus rank five and abelian quotient the genus-two Jacobian, with the rational graph splitting as above. Both factors have infinite unipotent monodromy. Finally the endomorphism yields a rational divisor correspondence on the geometric generic curve squared by the Jacobian–Picard correspondence, and after a finite extension by taking a curve point and a Poincaré bundle. Closing that divisor over a smooth projective base model gives a codimension-two correspondence on the square of the fibred surface. Its action on the relative Jacobian is nonscalar. This does not assert a nonscalar action on the transcendental cohomology of the total surface.
