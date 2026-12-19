# VII.8 · An anti-invariant primitive line, from the marking alone, and 407 independent period equations

**Claim A.** Let $X:f(x)+g(y)=0\subset\mathbf P^5$ for smooth plane sextic forms in disjoint triples, $r(x,y)=(x,\zeta_6 y)$. If the primitive rational Hodge space has dimension one, its nonzero classes are algebraic. In particular, a surface correspondence detecting them can be built without presupposing a cycle on $X$. The case $r=-1$ on this line is not the previously studied invariant case for $\tau=r^3$.

**Claim B.** There are such $X$ where $r=-1$ on the unique primitive Hodge line, both double planes have Picard rank one, and the **full** sextic Hodge germ has differential rank and actual codimension $407$ modulo coordinates (hence dimension $19$ in a $426$-dimensional slice). Locally it is just a graph of a K3 isometry in the split parameters, with projective reparametrizations restored in equation space. Examples are analytically dense in a product neighborhood of split parameters. They have unbounded squares of primitive integral generators. These are not isolated germs; the construction and the algebraic return do not require deformation of the marking on the given member. No novelty claim.

## 1. The algebraic return in the negative sector

Use rational cohomology throughout, extending to complex coefficients for the eigenspace and derivative calculations. The [block-map computation](vii-diamond.md) §2 gives, for $1\le k\le5$,

$$P_k\simeq H^2(Y_f)_k\otimes H^2(Y_g)_{-k},\qquad Y_f:u^6=f(x),$$

where $P_k$ is the $\zeta_6^k$ eigenspace of $r^*$ in primitive degree four. The map comes from blowing up the product of the branch curves in $Y_f\times Y_g$ and the degree-six map $[vx:\epsilon uy]$ with $\epsilon^6=-1$; the exceptional and endpoint corrections have trivial rotation. The fixed primitive part is $H^1(C_f)\otimes H^1(C_g)(-1)$ by the join, where $C_f:f=0$. All these identifications commute with local transport (the centers and graphs are relative), with duality up to a constant on nontrivial characters by pull-push; for $k=3$ the degree-three quotients give

$$P_3\simeq V_f\otimes V_g,\qquad V_f=h_f^\perp\subset H^2(S_f),\qquad S_f:w^2=f(x),\quad h_f^2=2.$$

Here and below $h_f$ is the pullback of a line. $V_f$ is exactly the anti-invariant part since the covering quotient is $\mathbf P^2$. There are algebraic maps both ways. In particular $H^{4,0}(X)$ corresponds to the tensor of the two K3 period lines.

The rational line has $r$-character $+1$ or $-1$. In the former case a divisor on $C_f\times C_g$ supplies the class by $(1,1)$. In the latter the tensor defines a Hodge map $V_f\to V_g$ by cup duality. If both surfaces have Picard number above one, primitive divisor products already supply a nonzero vector, necessarily spanning the line. Otherwise at least one has Picard rank one. There is no mixed map between a transcendental part $T$ and a Tate part by polarization and absence of rational $(1,1)$ vectors on $T$. A nonzero map of transcendental parts is an isomorphism by their simplicity (a nontrivial splitting would leave a summand purely $(1,1)$). Thus **both** have Picard number one, $\dim T=21$, and their endomorphism fields are $\mathbf Q$ since the mixed Hom has dimension one.

For the actual map $A$ given by the marking, $A^\dagger A=a\,\mathrm{id}$ with $a\in\mathbf Q_{>0}$ by polarization. The two quadratic spaces are rationally isometric: both are complements of a square-two vector in the K3 lattice. Hence $a^{21}$ is a square by determinant, and $a$ is a rational square. Rescale to an isometry and extend it by sending $h_f$ to $h_g$. [Buskin, Theorem 1.1](https://arxiv.org/html/1510.02852v3#S1) supplies a cycle on the full K3 product. Apply the primitive projectors and the block transfer and undo the rescaling. This is not the assertion that arbitrary rational Hodge similarities or arbitrary mixed K3 maps are algebraic. [VII.1–3](vii-surface-reconstruction.md) now give the detecting return and an integral curve family, for instance starting with the exterior product of a ruling and the constructed cycle.

## 2. A family of period graphs with no other generic rational vectors

To clarify the orientation below, use $P_{-k}=H^2(Y_f)_{-k}\otimes H^2(Y_g)_k$ when dualizing the first slot to a map on character $k$. The conjugate sector is paired with it over $\mathbf Q$. The exclusion by (1) concerns the join and these pairs only; extra vectors in $P_3$ are excluded instead by the scalar endomorphism argument. For the optional integral family in §1 see [VII.3](vii-integral-cylinder.md).

Take small marked analytic slices for smooth plane sextics near the same Fermat form $f_0$ in each factor. Their parameters are locally the 19-dimensional polarized K3 period domain. One verification is the Griffiths computation on $Y_f$: character three has Hodge pieces $R_0,R_6,R_{12}$ with $R=\mathbf C[x_0,x_1,x_2]/(f_i')$ and the $u^2$ factor understood. The derivative on the top line is multiplication by $R_6$, the parameter tangent modulo linear coordinates. Thus the derivative to the quadric of isotropic lines is an isomorphism. At $f_0$ the form on this tangent is proportional to the socle product on $R_6$: differentiate the top-line isotropy twice, using the mixed second residue product in $R_{12}$ and the perfect pairing of the two extreme lines.

Let $G=\mathrm{SO}(V_{f_0,\mathbf R})^0$. For $A\in G$ near a chosen period stabilizer consider the local graph $z_g=Az_f$ of period **lines** in these two charts. For rational $A$ this is the local Hodge locus of its tensor in $V_f\otimes V_g$: preserving the top line also preserves its conjugate and their orthogonal complement. Its projection onto the first chart is open. Very generally there the K3 structure is of Picard number one and has only scalar Hodge endomorphisms: each nonscalar rational matrix preserves at most a proper closed subset of the period quadric (the latter spans and is irreducible), and the same applies to the orthogonal hyperplane of each nonzero rational vector. Consequently $P_3$ contributes exactly one class.

To exclude *the other packets*, first work at $(f_0,f_0)$ with $A$ stabilizing the period. Its derivative $D:R_6\to R_6$ can range over a Zariski dense subset of the complex special orthogonal group of the socle pairing: act trivially on the real period two-plane and by the full real compact special orthogonal group on its negative-definite perpendicular. We claim that for $D$ in a nonempty Zariski open there is no nonzero flat rational Hodge vector on the graph in any other rational packet. Here are the actual linear tests.

Using polarization, the nontrivial paired characters amount to Hodge maps between the corresponding character spaces, reversing the character on the dualized factor. Use the character with holomorphic part in each conjugate pair. For $k=1,2$ the source $H^2(Y_f)_k$ has only pieces $R_{3-k},R_{9-k}$, with the appropriate $u^{k-1}$ factor. The analogous pieces for $H^1(C_f)$ in the join are $R_3,R_9$. Thus in each case $s=1,2,3$ a horizontal Hodge map has components $U:R_s\to R_s$, $W:R_{6+s}\to R_{6+s}$ satisfying

$$ W(ba)=(Db)U(a),\qquad b\in R_6,\quad a\in R_s.\tag{1}$$

This is the induced Higgs equation from differentiation of a flat morphism respecting filtrations. Identical nonzero Griffiths constants cancel; the direction convention can also be reversed by replacing $D$ by $D^{-1}$. It is not differentiation of an arbitrarily selected pointwise map.

At Fermat, $R=\mathbf C[x_0,x_1,x_2]/(x_i^5)$. For each $s$ choose a basis of powers $a=L^s$ of positive real linear forms (the open cone is Zariski dense, so the powers span). The kernel of $R_6\xrightarrow{L}R_7$ is the one-dimensional primitive part of degree six on $(\mathbf P^4)^3$; it contains a nonisotropic vector $v_a$ by hard Lefschetz and Hodge–Riemann, and $a v_a=0$. On the other hand multiplication by $L^6$ is injective on $R_s$ for $s\le3$ by the same Lefschetz theorem, and $(L^6)^2\ne0$. A complex orthogonal transformation of determinant one can send $v_a$ to a rescaled $L^6$ by Witt extension. Hence $Dv_a$ acts injectively on $R_s$ on a nonempty open of the group. Intersect these finitely many opens in the irreducible group. Equation (1) forces $U(a)=0$ for each basis vector and then $W=0$ by surjectivity of the product span. Conjugation handles the opposite characters; a rational vector cannot live only in those.

Injectivity of the linear test persists in pairs of charts at nearby period graphs: multiplication, the two bundles of graded pieces and the graph derivative vary analytically. For any such rational $A$, any extra rational flat vector therefore has a proper analytic Hodge locus on the graph; otherwise projection to the rational character pair would give the nonzero horizontal vector just excluded. The countable union of these proper loci has dense complement by Baire. This argument excludes extra classes at very general graph points, not at the Fermat test point.

## 3. Full hypersurface tangent rank, including mixed directions

The 426-dimensional full quotient tangent at a split equation is $\bigoplus_{i=0}^6 R_i(f)\otimes R_{6-i}(g)$. In the endpoint directions $i=0,6$, belonging to the split family, the period differential on the graph tensor has rank **19**. Indeed an infinitesimal pair preserving type must carry the moving holomorphic line to the other line to first order: this is the differential of $A z_f=z_g$ in projective coordinates. Equivalently the graded $H^{2,0}\to H^{1,1}$ part of horizontality is the difference of the two line derivatives. This is surjective onto 19 coordinates and the actual graph gives the lower bound on tangent dimension.

The full infinitesimal Hodge matrix is, up to an overall nonzero scalar, the symmetric bilinear functional on two degree-six directions obtained by pairing the marking with their product in the Jacobian ring (differentiate the four-form twice; terms of filtration at least three pair to zero). At the split Fermat point, a product in bidegree $(6,6)$ evaluates up to a nonzero scalar by

$$ (b,c)\longmapsto (D b,c)_{R_6}.\tag{2}$$

Indeed locally the top form corresponds to a nowhere-zero analytic multiple of the two top K3 forms tensored. A mixed derivative in the two split parameters pairs only through the two middle graded derivatives: all terms involving an undifferentiated period and only one derivative vanish by Hodge type. Contracting the graph tensor gives (2), using the tangent pairing already checked. Products of one direction from each endpoint span bidegree $(6,6)$, so the same functional evaluates products of **mixed** directions. There is no need to identify an algebraic cycle with a prescribed residue polynomial. By rotation invariance of the product test with the sign character on the marking cancelling the sign on the volume, only pairs with block degrees summing to $0,6,12$ can couple. Thus outside the endpoints the matrices are

$$M_i[(a,b),(a',b')]=(D(aa'),bb')_{R_6},\quad i=1,2,3,$$

on the monomial bases of $R_i\otimes R_{6-i}$ and $R_{6-i}\otimes R_i$, of sizes $54,90,100$. All three are simultaneously invertible on a nonempty open of $\mathrm{SO}_{19}$. The [exact witness](../experiments/vii-hecke.mjs) takes a product of 32 orthogonal reflections for the anti-identity socle matrix in the ordered monomial basis. Each nonisotropic vector modulo 1009 lifts integrally with norm a unit at 1009, so the same rational reflections define a **characteristic-zero** special orthogonal matrix with invertible reductions. This proves nonidentity of three polynomials; the witness is not asserted to preserve a Betti lattice or be a K3 Hodge isometry. Reproduce with Node.js:

```text
node research/experiments/vii-hecke.mjs
v22.23.2 p 1009 det A 1
split 1 5 size 54 det 244
split 2 4 size 90 det 976
split 3 3 size 100 det 372
```

Exponents in one coordinate add to at most eight; the base-ten indices have no carry, with absent degree-six monomials interpreted as zero. All modular products use exact safe integers. Thus the nonempty rank open intersects the previous test open, and the real compact form is Zariski dense. Near a chosen such real period stabilizer, these ranks persist along the nearby real incidence of period graphs. Total rank there is $19+2(54+90)+100=407$.

## 4. Rationality, actual germ and nonuniformity

Rational isometries are dense in the real identity component by the rational Cayley parametrization near the identity and generation by a neighborhood. Approximate the chosen real stabilizer by rational matrices in this component; they need not stabilize the central period. Evaluate instead on the corresponding nearby graphs as in §2. The real incidence $(A,z)\mapsto(z,Az)$ is submersive by transitivity on the domain of oriented positive two-planes; shrink to a product neighborhood in its open image. Thus the rational graphs with their very general points as above are dense there.

The split two-slice has injective quotient tangent since the two endpoint summands are independent; use the local analytic coordinate slice for smooth hypersurfaces, restoring projective directions separately. The 19-dimensional graph is an actual smooth subgerm of the full Hodge scheme for the transported marking. Rank 407 gives 407 independent analytic equations in 426 variables. Their smooth common zero germ contains the graph of the same dimension, hence equals it. All remaining equations vanish on this graph, so the Hodge germ itself is smooth and reduced. This is a statement before any finite stabilizer quotient.

Finally the tensor lines for distinct nearby rational $A$ are distinct in the fixed local system: the relative algebraic transfers identify the flat tensor spaces, and two proportional isometries differ at most by sign. There are infinitely many such choices. In a relatively compact marked chart the positive Hodge metrics are uniformly comparable to one Euclidean norm; on type $(2,2)$ primitive vectors the Hodge metric is the cup square. Bounded integral square would leave only finitely many integral generators, impossible. This proves B.

**What is and is not achieved.** This proves a return on the anti-invariant line of the given split fourfold, including when the line is produced solely by a Hodge isometry, not by prescribing a low-degree surface. It does not show every marking on a nonsplit fourfold has such a tensor factorization, nor that arbitrary higher-dimensional spaces of mixed K3 Hodge maps are algebraic.
