# IX.15 · Square seed trial: the parity gap, the Hochschild gap, and stable realizations

Use [the relative transport calculation](ix-spin-transport.md) and the [independent square-seed audit](../reviews/ix-seed-ref.md). In interpreting §1, graded cyclicity gives the ideal-side trace the opposite sign to the normal wedge-side trace (§2 of that audit); the alternating form, ranks and these thresholds are unchanged.
Let \(Y=S_o\times S_o\), \(h^2=2\), \(V=h^\perp\) **including all Picard jumps**. The given cubic action on \(V\) is self-adjoint, with three eigenspaces of dimension seven, the period in the active one. Work over the smooth local five-dimensional polarized RM chart of the transport manuscript. Take an integral codimension-two class whose middle Künneth tensor, with an index raised by cup product, is
\[
 A|_V=a\in E\setminus\mathbf Q,\qquad Ah=b h,\quad b\in\mathbf Q. \tag{1}
\]
The two point axes are unrestricted. This allows a positive integral multiple of the proposed primitive tensor, scalar diagonal and divisor corrections. At the actual Picard-one member these are all possibilities for a nonzero remaining component. In particular one cannot add arbitrary extra seed divisor products and presume their sum persists. Write \(\lambda=a_0\) for the active value. The conjugates of \(a^2\) are distinct and nonrational since \(\mathbf Q(a^2)=E\).

**Findings.** No codimension-two lci with (1) is Bloch semiregular. Even the next possible obstruction dimension, \(h^1(N)=36\), is impossible. A sufficient, purely central test is instead
\[
 \boxed{h^1(N_{Z/Y})=38,\qquad (p_i)_* c_1(\omega_Z)\in\mathbf Q h\quad(i=1,2),} \tag{2}
\]
where the pushforward means intersection with the surface fundamental class first. For a simple bundle \(P\) the corresponding test is \(\operatorname{ext}^2(P,P)=40\), with \(\operatorname{ch}_2(P)\) as in (1) and \(\operatorname{ch}_1,\operatorname{ch}_3\) involving only \(h\) and the point axes. These tests suffice for an actual horizontal cycle. I do not have an example meeting either. There are slope-stable rank-seven seed bundles, even on any prescribed finite jet, after positive corrections; their deformations recover precisely the old bundle-lift problem.

## 1. The classical parity gap

Use **all** \(40\) directions in \(H^1(T_Y)\), whether or not they preserve the polarization. By contraction with the two-form on each K3 they are pairs \(u,v\in H^{1,1}(S_o)\). For the Hodge condition on (1) differentiate the requirements that \(A\) map the first period into the second period line, and \(A^t\) the second back into the first. The two linear equations are
\[
 A u-\lambda v=0,\quad A^t v-\lambda u=0.
\]
Equivalently these are the components of contraction of the surface class into \(H^3(\Omega^1_Y)\); point axes contribute zero. The kernel is the diagonal copy of the active \((1,1)\)-part of dimension five, hence the rank is **35**, also at the special centre. The symmetric double-contraction form given by pairing this map with \(H^1(T_Y)\) using the volume form has the same rank. Restricting both inputs to polarized directions would give 33 instead and would discard valid obstruction tests. Only the family we actually lift over is restricted to polarized directions.

For an lci surface the map \(H^1(T_Y)\to H^1(N)\) is dual to semiregularity and its Serre Gram form is the above double contraction up to sign. Further, for \(I=I_Z\),
\[
 \operatorname{Ext}^2(I,I)_0=H^1(N),\qquad
 h^1(N)=2h^0(N)-2\chi(\mathcal O_Z)+[Z]^2.
\]
See [Bae–Kool–Park, Propositions 4.9, 4.24 and Corollary 4.27](https://arxiv.org/html/2208.09474v2#S4.Thmtheorem24). The numerical identity also follows from lci Riemann–Roch, adjunction, self-intersection and \(N^*\otimes\omega_Z=N\). The lattice \(H^4(Y,\mathbf Z)\) is even: a hyperbolic plane and the tensor square of an even lattice. Thus \(h^1(N)\) is even, whereas surjectivity of the map would make \(h^1(N)=35\) by nondegeneracy of the target pairing. The reduced dimension \(n-[Z]^2/2+35/2\) of [ibid., Theorems 1.6, 5.13](https://arxiv.org/html/2208.09474v2#S5.Thmtheorem13) is half-integral as well: this is not a nonzero reduced-cycle argument.

## 2. Two extra tests and the Mukai Gram calculation

For a perfect complex \(P\) use the evaluation of \(HH^2(Y)\) in \(\operatorname{Ext}^2(P,P)\), with its Serre form. The Gram rank on these 44 inputs equals the rank of
\[
 x\longmapsto x\mathbin{\lrcorner}v(P),\qquad v(P)=\operatorname{ch}(P)\sqrt{\mathrm{td}_Y}, \tag{3}
\]
from degree-two polyvectors to \(\bigoplus_j H^{j+2}(\Omega^j_Y)\). Here polyvectors are in the **Todd-corrected** convention. Indeed evaluation respects products. The Serre trace of evaluation of a degree-four class is its cap action on the Hochschild Chern character followed by integration against the chosen volume form: this is [Căldăraru, proof of Theorem 4.5](https://arxiv.org/pdf/math/0308080#page=17), taking the trivialization of the canonical sheaf. The output has just \(H^4(\mathcal O_Y)\) in that degree. By [Calaque–Rossi–Van den Bergh, Theorem 1.4](https://arxiv.org/pdf/0904.4890#page=7) the corrected cap action is ordinary contraction and the corrected character is \(v(P)\). Contraction into \(H^4(\mathcal O)\) by the second input is a perfect pairing by Serre duality. Equivalently the Gram form is the double contraction of \(v(P)\). Its values are additive in the K-class of \(P\). Under *uncorrected* HKR the evaluation directions themselves are scalar, contracted Atiyah and contracted \(\operatorname{At}^2/2\), by [Căldăraru, Proposition 4.4](https://arxiv.org/pdf/math/0308080#page=13); the Todd change of coordinates preserves their span, fixing scalars and \(H^1(T)\) here. Compare the abelian fourfold test [rStation 37, §§2–4](https://rstation.ai/problems/hodge_conjecture/papers/37/v4); abelian Todd-triviality does not apply here.

Use \(\widetilde H=H^0\oplus H^2\oplus H^4\) of a K3, with Mukai pairing \(Q((r,x,s),(r',x',s'))=x x'-rs'-sr'\), and \(L=\langle 1,h,[pt]\rangle_{\mathbf Q}\). Normalize \(z\bar z=[pt]\) for the period and set \(D=\langle z,\bar z\rangle^\perp\subset\widetilde H_{\mathbf C}\), of dimension 22. A degree-two polyvector on one K3 is identified with \(x\in D\) by its action on \(z\). On \(D\) its action is \(u\mapsto-Q(x,u)\bar z\), and on \(\bar z\) zero: for an ordinary deformation differentiate \(zu=0\); multiplication by \(H^2(\mathcal O)\) sends \(z\) to a point and \(1\) to \(\bar z\), and contraction by the inverse two-form sends \(z\) to \(1\) and a point to \(\bar z\). These descriptions use the usual de Rham totalization with common Tate normalizations (equivalently one may rescale the degree-zero and degree-four coordinates inversely). Thus for
\[
 v(P)=\lambda(z\otimes\bar z+\bar z\otimes z)+B,\qquad B\in D\otimes D
\]
with \(B\) also viewed as a map using \(Q\), contraction has kernel \(Bx=\lambda y,\ B^\dagger y=\lambda x\). For \(P=I\) take \(-a,-b\) in place of the surface coefficients. If \(\operatorname{ch}_1,\operatorname{ch}_3\) involve only \(h\) and points, \(B\) splits as \(a\) on \(V^{1,1}\) and a rational three-by-three block \(C\) on \(L\). Hence
\[
 \operatorname{rank}(3)=39-\dim\ker(C^\dagger C-\lambda^2),\qquad
 \chi(P,P)=7\operatorname{Tr}_{E/\mathbf Q}(a^2)+\operatorname{tr}(C^\dagger C). \tag{4}
\]
The Euler formula is HRR: the tensor product of the two negative Mukai pairings is the Euler pairing on these tensors. In particular if the second term in the rank formula is nonzero, the rational characteristic polynomial of \(C^\dagger C\) must be the cubic of \(a^2\) itself. Then \(\chi(P,P)=8\operatorname{Tr}(a^2)\).

**Arithmetic check.** In (1) the map preserves the integral primitive lattice \(V_{\mathbf Z}\), since the mixed tensor is integral (also for \(\operatorname{ch}_2\), as the mixed term of \(c_1^2/2\) is integral). Thus \(a\) is a cubic integer and preserves \(V_{\mathbf Z}^*\) by self-adjointness. The latter modulo \(V_{\mathbf Z}\) has order two by unimodularity of the K3 lattice and primitivity of \(h\). Consequently the monic cubic of \(a\) has a root modulo two. This forces \(T=\operatorname{Tr}(a^2)\ge6\). Indeed if \(T\le5\), AM–GM gives \(3<T\) (equality requires all absolute values one), and the polynomial, replacing \(a\) by its negative if necessary, is \(x^3-tx^2+(t^2-T)x/2-n\), with \(0\le t<\sqrt{3T}\), \(t\equiv T\bmod2\), \(1\le|n|\le (T/3)^{3/2}\). For \(T=4\), \(t=0,2\), \(n=\pm1\) give a rational root or negative discriminant. For \(T=5\), \(t=3\) gives a translate of \(x^3-x-n\), and \(t=1\) gives discriminant \(36-40n-27n^2\); \(n=-2\) has root one, leaving only \(n=-1\), whose cubic has no root modulo two.

**Exclusion of 36.** Suppose \(h^1(N)=36\). Then \(\operatorname{ext}^2(I,I)=38\). On the 42 scalar and ordinary deformation inputs the Gram rank is \(2+35=37\): scalar directions are nondegenerate by rank one, orthogonal to ordinary directions since \(c_1(I)=0\). The radical consists of the five ordinary diagonal RM tangents. Each of these evaluates into the orthogonal complement of a nondegenerate 37-plane and has square zero. That complement is a nondegenerate line, so all five evaluate to **zero**. Pairing with the remaining two bivectors in (3) shows \(\kappa\lrcorner\operatorname{ch}_3(I)=0\) for every such tangent (\(v_3=\operatorname{ch}_3\)). Write \(\operatorname{ch}_3(I)\) as two divisor axes. Each primitive divisor part is rational, of type \((1,1)\), perpendicular to the entire active \((1,1)\)-space, so its active projection is zero and hence it is zero: an element of \(E^7\) vanishing at one embedding vanishes. Thus (4) applies. Rank at most 38 forces \(\chi(I,I)=8T\ge48\), whereas simplicity and Serre duality give \(\chi(I,I)=40-2\operatorname{ext}^1(I,I)\le40\). Contradiction.

Under (2) one has \(\operatorname{ch}_3(I)=i_*c_1(\omega_Z)/2\) by lci GRR, so the axis condition in (4) holds. For the ideal in (2) or the simple bundle test, \(\operatorname{ext}^2=40\), \(\chi\le42\), hence the Gram rank is exactly 39. Twisting by \(m(h_1+h_2)\) preserves the rank, either by the Mukai isometries \(e^{mh}\) or by (4) and invariance of the Euler form. In particular full semiregularity of an ideal or simple bundle of this shape cannot be obtained just by using all the Hochschild tests: generic rank 39 is odd and in the exceptional rank-38 case the Euler bound is prohibitive. Here evenness of \(\operatorname{ext}^2\) also follows from HRR, or the even topological Mukai tensor lattice.

## 3. Relative residual-line argument, including off-shell curvature

This step does **not** infer relative isotropy just from isotropy of a fixed-fibre intrinsic cone. For a bundle \(K\) with \(\operatorname{ch}_1,\operatorname{ch}_2,\operatorname{ch}_3\) staying Hodge on the actual chart, lift a holomorphic structure inductively starting at \(o\). Given a lift modulo \(\mathfrak m^n\) in the five parameters, take an arbitrary smooth trial connection extending its relative \((0,1)\)-operator to higher order. Write \(\eta(t)\) for the degree-\(n\) homogeneous term of its \((0,2)\)-curvature. It is \(\bar\partial\)-closed by Bianchi, and changing the trial operator in degree \(n\) adds an exact term. Vanishing of its cohomology class is precisely sufficient to lift one step.

For clarity this calculation can be done in a smooth local trivialization over a polydisc, taking Taylor expansions modulo all \(\bar t_i\). Relative \(\bar\partial\) is base-linear. The kernel on functions modulo \((t)^n\) is the analytic structure sheaf of the holomorphic Artin family: holomorphic functions map into it by Taylor restriction, and on successive grades the injection into the central holomorphic functions times homogeneous polynomials is onto by local holomorphic extension. Integrable bundle operators give local frames by solving \(\bar\partial\) recursively on coordinate balls, so give actual locally free sheaves. One can start with the smooth central bundle and extend trial coefficients by partitions of unity. Connections can be chosen with central curvature of type \((1,1)\).

Let \(F\) be trial curvature. For \(j=0,1,2\) pair \(\operatorname{tr}(F^{j+1})\) with smooth families of closed forms of type \((4-j,2-j)\), extending arbitrary central harmonic forms by fibrewise Hodge theory. These integrals vanish identically by Chern–Weil and the Hodge hypothesis, even for the nonintegrable trial. The needed component of \(\operatorname{tr}(F^{j+1})\) is of type \((j,j+2)\); at degree \(n\) it is \((j+1)\operatorname{tr}(\eta F_0^j)\). Thus \([\eta]\) is orthogonal to the entire evaluation image of \(HH^2\): these three equations are precisely trace, traced Atiyah and traced squared Atiyah, by Serre duality. Separately
\[
 0=\int_{Y_t}\Omega_t\operatorname{tr}(F^2)=\int_{Y_t}\Omega_t\operatorname{tr}((F^{0,2})^2)
\]
for a holomorphic volume form. In degree \(2n\) this gives \(q([\eta(t)],[\eta(t)])=0\) for the central Serre pairing. It is legitimate to take order \(2n\) of the **trial**, not a presumed integrable lift. If all coefficients lie in a single nondegenerate line then the square of a scalar polynomial is zero, so \([\eta(t)]=0\). This proves the simple bundle test by (4).

For the lci use \(V'=I(m\ell)\), \(\ell=h_1+h_2\), \(m\gg0\), and an exact sequence
\[
 0\to K\xrightarrow{j}F'=\mathcal O^r\to V'\to0.
\]
Here \(K\) is a bundle by the local lci resolution; all its Chern characters stay Hodge under (2). Deform \(K\) **and the map** into the fixed trivial bundle. Serre vanishing and duality give \(\operatorname{Ext}^{1,2,3}(F',V')=\operatorname{Ext}^{1,2,3}(V',F')=0\). Thus
\[
 \operatorname{Ext}^2(F',K)\xrightarrow{j_*}\operatorname{Ext}^2(F',F')\xrightarrow{j^*}\operatorname{Ext}^2(K,F')
\]
are isomorphisms, and \(s(c)=(j_*^{-1}c)j\) embeds \(\operatorname{Ext}^2(F',F')\) isometrically in \(\operatorname{Ext}^2(K,K)\) by cyclicity of trace. Its nondegenerate orthogonal complement \(B'=\ker(j_*:\operatorname{Ext}^2(K,K)\to\operatorname{Ext}^2(K,F'))\) has dimension \(\operatorname{ext}^2(V',V')=40\): the cokernel of \(s\) is \(\operatorname{Ext}^3(V',K)\simeq\operatorname{Ext}^2(V',V')\) by the two long exact sequences, using \(H^3(\mathcal O)=0\). Naturality gives projection of an evaluation \(w_K\) onto the split piece equal to \(s(w_{F'})\). Thus by additivity of the Gram calculation its projected Gram on \(B'\) is **minus** that for \(V'\), of rank 39.

At each step \([\eta]\) belongs to \(B'\): extend \(j\) smoothly as a trial too, and take order \(n\) of \(\bar\partial_{\mathrm{Hom}}^2 j=-j F_K^{0,2}\). The left side is exact because the map was holomorphic through order \(n-1\). Thus the 39 projected tests and isotropy apply inside \(B'\). After correcting \(K\), the map lifts since \(\operatorname{Ext}^1(K,F')=0\), again by the same long exact sequences. The maximal minors give a flat lci deformation of \(Z\): near \(Z\) an invertible minor splits off the redundant summands leaving two entries lifting a regular sequence; outside \(Z\) the map remains of full rank. This proves (2).

Projective GAGA on the Artin thickenings gives compatible algebraic lifts. The relative Hilbert scheme (or a fixed Quot scheme for a bundle, using high-twist generation and \(H^1\)-vanishing on the centre) therefore has a point over the completed local ring of the smooth chart. The completion dominates the chart, so a component through the seed dominates. The universal class agrees with the prescribed flat section on that component by connectedness; take a closed generic point over a finite field extension, trace and close. Equivalently use the chosen transport curve through the seed. This produces a horizontal algebraic class, not a conjectural algebraization of unrelated virtual presentations.

## 4. Genuine stable seeds, but not the low-obstruction ones

Use the manuscript's actual rank-eight bundle \(G\) with \(\operatorname{ch}(G)=8-k\gamma\) at the centre, or one of its finite-jet realizations. For \(u\gg0\), \(7\nmid u\), a general column gives
\[
 0\to A'=\mathcal O(-u\ell)\to G\to H\to0,\qquad
 \operatorname{rk}H=7,\quad c_1(H)=u\ell,\quad c_2(H)=u^2\ell^2+k\gamma.
\]
It is everywhere a subbundle by generation and dimension. The central \(H\) can be taken **slope-stable** for \(\ell\). Here are details to avoid an assumed general-quotient stability theorem.

Take one ruling curve of each kind \(C\times\{x\},\{y\}\times C\), with \(C\in|h|\) smooth of genus two. On either, \(G_C\) is fixed of degree zero. There exists a stable rank-seven quotient \(F_C\) with determinant \(\det G_C\otimes\mathcal O_C(uh)\). Indeed take a connected cyclic étale cover \(\pi:C'\to C\) of degree seven (a nontrivial 7-torsion point) and the pushforward of a line of degree \(2u\). Its degree is \(2u\) by RR, and tensoring by a degree-zero line on \(C\) adjusts its determinant since multiplication by seven on \(\mathrm{Pic}^0\) is onto. Pullback splits as seven equal-degree lines, so the pushforward is semistable, hence stable by coprimality. For large \(u\), \(G_C^*\otimes F_C\) is generated: for all \(p\), \(\operatorname{Hom}(F_C,G_C\otimes K_C(p))=0\) by the maximal-slope bound on the fixed target. A general map \(G_C\to F_C\) is surjective since rank failure costs two conditions on a curve, and its kernel is exactly \(A'|_C\). Thus a nonempty open of columns gives stable quotients there, by openness of stability. Restriction of global columns to each fixed curve is surjective by Serre vanishing. Intersect these two opens and the subbundle open.

Stability then holds on general moving ruling curves by openness. A saturated proper positive-rank subsheaf of \(H\) restricts to a subbundle on general such curves, since the nonfree locus of its torsion-free quotient has codimension at least two and a general moving ruling curve avoids it (use the base-point-free system and general other coordinate). Add the two strict slope inequalities: \(\ell^3=6(h_1[pt]_2+[pt]_1 h_2)\), so they give strict slope stability on \(Y\). On any prescribed jet choose \(u\) large for that presentation and lift the column by Serre vanishing.

**Why this does not solve transport.** With \(u\) fixed as above, arbitrary Artin lift existence of this \(H\) over the polarized family is equivalent to that of this \(G\). In one direction lift the column by \(H^1(G(u\ell))=0\). Conversely the extension class lifts at every step since \(\operatorname{Ext}^2(H,A')=0\) by the displayed exact sequence, \(H^1(\mathcal O)=0\), and \(\operatorname{Ext}^2(G,A')=0\) by duality and high twist. One can see the lifting directly in \(H^1(H^*\otimes A')\). Also
\[
 \operatorname{ext}^2(H,H)=\operatorname{ext}^2(G,G)+2\ge42.
\]
Indeed the two-term resolution has vanishing cross Exts in degrees one through three, so only the diagonal terms survive in total degree two. For \(G\), the \(L\)-block of its Mukai tensor is the rank-one tensor \(8(1+[pt])^{\otimes2}\); its squared-adjoint eigenvalues are rational, so (4) gives rank 39 and the Euler parity gives \(\operatorname{ext}^2(G,G)\ge40\).

The same computation for the manuscript's smooth determinantal surface from seven columns of \(G(u\ell)\), with resolution \(0\to\mathcal O^7\to G(u\ell)\to I_Z\otimes\det G(u\ell)\to0\), gives \(h^1(N)=\operatorname{ext}^2(G,G)+98-2\ge136\). Conversely any Artin deformation of this surface recovers a bundle lift: the extension by the seven trivial summands lifts since \(\operatorname{Ext}^2(I_Z\otimes\det G(u\ell),\mathcal O)=0\) by the resolution and \(H^1(\mathcal O)=0\); the determinant line extends. Local freeness of the middle term follows by flatness and reduction. Thus neither high-twist construction shrinks the underlying lift problem. The stable positive corrections can depend on the jet order, and no central seed realizing (2) or its bundle analogue, or uniform bound replacing it, has been obtained.
