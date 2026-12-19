# VII.19 elliptic exception — residue and dimension audit

**Verdict: the proposed bound is valid under the stated assumptions. In fact the local moduli dimension is at most 2, not merely 4.** The extra two equations come from retaining just one suitable combination of the base partials after reducing modulo the quadratic. This works at repeated roots and for constant \(j\). The relevant locus allowing *all* rational planes is a countable union of loci of this bounded dimension; this does not bound the dimension of the Zariski closure of their union.

## 1. Which surface, cohomology and variation?

Write \(J\to\mathbf P^1\) for the smooth relatively minimal **Jacobian** surface, \(O\) its zero section, \(f\) a fiber class and \(Z\) the degree-24 weighted hypersurface. The fundamental line bundle is \(\mathcal O(4)\) since its degree is \(\chi(\mathcal O_J)=4\). A section rules out multiple fibers. In the absence of reducible fibers there are no components disjoint from the section to contract, and the projective Weierstrass model in the ordinary projective bundle is smooth as a surface. Its affine part obtained by deleting \(O\) is the part \((s,t)\ne(0,0)\) of
\[
 Z:\quad F=y^2-z^3-A(s,t)z-B(s,t)=0\subset \mathbf P(1,1,8,12),\quad \deg A=16,\quad\deg B=24.
\]
The weights here come from \(\mathcal O(4)^2,\mathcal O(4)^3\), **not** a Jacobian bundle with a free choice of two more line bundles. The assumptions allow cuspidal irreducible fibers as well as nodal ones. No simplicity of the discriminant or nonconstancy of \(j\) is needed. See [Kloosterman, *Higher Noether–Lefschetz loci of elliptic surfaces*, JDG 76 (2007), §8, pp. 310–311, preceding Thm. 8.1 and Lemma 8.2](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/680-JDG-76-2-293-316.pdf#page=18), for precisely this contraction and the quasi-smooth case. For the conventional projective-bundle family and equation moduli see [Canning–Di Lorenzo–Inchiostro, §2.1, Prop. 2.8, Thm. 2.9](https://arxiv.org/pdf/2204.05524#page=7).

Along \(s=t=0\) the equation has exactly one weighted point \([0:0:1:1]\); both \(y,z\) are nonzero there. On the chart \(z=1\), solve for \(y\) near \(+1\); the stabilizer in \(\mu_8\) is \(\mu_4\), acting by simultaneous scalar multiplication on \((s,t)\). Thus the **coarse** hypersurface is not smooth: the point is \(\frac14(1,1)\), although the cone is smooth away from its vertex. The minimal resolution of this cone on the rational normal quartic replaces its vertex by \(O\simeq\mathbf P^1\), \(O^2=-4\). The implicit-function description gives a product quotient chart in the family; equivalently resolve the fixed vertex section relatively. Away from it the weighted model and \(J\setminus O\) coincide. This explains why the weighted hypersurface and the smooth elliptic surface differ by exactly one exceptional class here.

Collapsing \(O\) gives, over \(\mathbf Q\),
\[
 H^2(Z)\xrightarrow{\sim}[O]^\perp\subset H^2(J)
\]
by the exact sequence of the pair, since \(H^1(O)=0\) and the restriction on \(H^2\) is intersection with \(O\). It is a Hodge identification by pullback, natural in a simultaneous family. For \(h=c_1(\mathcal O_Z(1))\) taken rationally using e.g. its 24th multiple, the pullback is \(f+O/4\): the strict transform of a weight-one linear equation is a fiber and the pullback must be orthogonal to \(O\). Hence
\[
 H^2(Z)_{\rm prim}\simeq V_J:=\langle O,f\rangle^\perp\subset H^2(J).
\]
The intersection matrix of the discarded plane is \(\left(\begin{smallmatrix}-4&1\\1&0\end{smallmatrix}\right)\). Both classes stay algebraic and flat. The primitive part here is not automatically \(\mathrm{NS}^\perp\) if there are additional sections. All holomorphic two-forms and any rational plane purely of types \((2,0),(0,2)\) lie in \(V_J\). Its Hodge numbers are \((3,38,3)\), while \(h^{1,1}(J)=40\).

## 2. Primary residue formula and differentiation

Use [Batyrev–Cox, *On the Hodge structure of projective hypersurfaces in toric varieties*, Def. 10.3, Thm. 10.6 and proof, Thm. 10.13 and Remark 10.14](https://arxiv.org/pdf/alg-geom/9306011#page=31). The ambient dimension is **3**, the toric variety is complete simplicial, and \(24\) is divisible by all four weights, so \(\mathcal O(24)\) is ample invertible. The Jacobian ideal for this theorem consists of the **ordinary partial derivatives**, not the logarithmic ideal of a torus calculation. The possible ambient correction in Thm. 10.13 does not apply in odd ambient dimension (Remark 10.14). With \(\sum w_i=22\) the residue description gives
\[
 H^{2,0}(Z)=R_2,\quad H^{1,1}(Z)_{\rm prim}=R_{26},\quad H^{0,2}(Z)=R_{50},\qquad R=\mathbf C[s,t,z,y]/(F_s,F_t,F_z,F_y).
\]
See also [Steenbrink, *Intersection form for quasi-homogeneous singularities*, pp. 217–218](https://www.numdam.org/item/CM_1977__34_2_211_0.pdf#page=8), [Tu, *Macaulay's theorem and local Torelli for weighted hypersurfaces*, §1, Thm. 1.2 and pp. 36–37](https://www.numdam.org/article/CM_1986__60_1_33_0.pdf#page=5), and the exact elliptic indexing \(n-2,7n-2,13n-2\) at \(n=4\) in [Kloosterman §8](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/680-JDG-76-2-293-316.pdf#page=18). No appeal to a separate numerical local Torelli criterion or to the nonconstant-\(j\) upper bound of that paper is needed.

For a coefficient tangent \((\dot A,\dot B)\), differentiate the residue of \(q\Omega/F\), where \(\Omega\) is contraction of the affine volume form by the weighted Euler vector field. Its derivative modulo the simple poles is the residue of
\[
 \frac{q(\dot A z+\dot B)\Omega}{F^2}.
\]
A varying numerator contributes only a simple pole and hence disappears in \(\mathrm{Gr}^1_F\). Thus the Higgs operator evaluated at that form is multiplication by \(q\) in the indicated ring, up to a nonzero convention factor. One can justify differentiation with ordinary fixed tubes away from the weighted point: its link \(S^3/\mu_4\) has zero rational \(H_1,H_2\), so middle cycles on \(Z\) are represented in the smooth part, which lies in the smooth part of the ambient space. Their compact tubes stay in the complement under small variations; their transport and the residue calculation are the usual ones there. Pullback to the smooth family gives the same derivative on \(V_J\). In particular no putative resolution correction can annihilate the computed primitive component. It would be unsafe instead to assume that an ordinary-projective cover obtained by raising all coordinates to their weights must be smooth.

## 3. Tangents and coordinate changes, including special points

Let \(P=\mathbf C[s,t]\), \(D=P[z]/(3z^2+A)\), and \(G_i=A_i z+B_i\) for \(i=s,t\). After eliminating \(y\),
\[
 D=P\oplus zP,\qquad R=D/(G_s,G_t),\quad\deg G_i=23.
\]
Quasi-smoothness and weighted Euler imply finiteness of \(R\); equivalently the four partials are a system of parameters in the polynomial ring and hence a regular sequence. Therefore
\[
 H_R(x)=\frac{(1+x^8)(1-x^{23})^2}{(1-x)^2},\qquad
 \dim R_{24}=25+17-4=38,\quad \dim R_{26}=27+19-8=38.
\]
The affine coefficient space has dimension \(17+25=42\). Its tangent is **exactly** \(D_{24}=P_{24}\oplus zP_{16}\); no coefficient on \(z^2\) or \(y\) is missing after reduction. Its kernel in \(R_{24}\) is precisely
\[
 P_1G_s+P_1G_t,
\]
which has dimension four. These are the base linear changes \((s,t)\mapsto(s+\epsilon l_s,t+\epsilon l_t)\). Their scalar direction gives \((16A,24B)\) by Euler, already accounting for Weierstrass scaling \((4A,6B)\). **Do not subtract another scalar**. The four dimensions give the Lie algebra action of \(\mathrm{GL}_2/\mu_4=\operatorname{Aut}(\mathbf P^1,\mathcal O(4))\) on the coefficient pair; the stack quotient is exactly [Canning–Di Lorenzo–Inchiostro, Thm. 2.9](https://arxiv.org/pdf/2204.05524#page=7), restricted to the quasi-smooth open. In particular there is no infinitesimal stabilizer even at constant \(j\). Use a smooth 38-dimensional transverse slice before any finite automorphism quotient. Its tangent is \(R_{24}\) at the point. This argument does not identify the Zariski tangent of a possibly singular **coarse** quotient with that ring, nor require Batyrev–Cox's *generic* coarse-moduli tangent theorem at every point.

## 4. The fixed plane really fixes a holomorphic line

Work with a marked local system on a simply connected slice. A fixed rational rank-two plane \(W\) of the given types is positive definite for the cup form by Hodge–Riemann; it lies in \(V_J\). The two isotropic lines in \(W_{\mathbf C}\) are distinct conjugates determined solely by that fixed form. On the Hodge locus the holomorphic line must be one of them, so it is locally the **fixed** line \(\mathbf C\omega\) after a choice of orientation. Equivalently, the local condition is \(\omega\in F^2\); its conjugate follows automatically. The representative \(0\ne q\in R_2=P_2\) of \(\omega\) is taken at the point under study. It need not be a constant polynomial in the family. The tangent condition is therefore
\[
 \xi\in\ker\big(q:R_{24}\longrightarrow R_{26}\big).
\]
This is a necessary condition even at a singular Hodge locus and suffices for an upper dimension bound.

## 5. Bound and sharpening

The two dimensions being equal, the kernel dimension is \(\dim(R/(q))_{26}\). With \(P'=P/(q)\), the quotient before the two base partials is \(P'_{26}\oplus zP'_{18}\), of dimension \(2+2=4\) for **every** nonzero quadratic, square or not. The relation is \(3z^2=-A\), not \(z^2=0\) in general; use the monic reduction or an associated graded argument. This proves the proposed bound as stated.

For the stronger bound, the remaining relations are the image of
\[
 (P'_3)^2\longrightarrow P'_{26}\oplus P'_{18},\qquad
 \begin{pmatrix}B_s&B_t\\A_s&A_t\end{pmatrix}.
\]
At no point of \(\mathbf P^1\) can all four entries vanish: Euler would give \(A=B=0\) there and \((s,t,0,0)\) would be a nonvertex singular point of the affine cone. Choose a *single constant combination* of the columns nonzero as a vector at each of the at most two support points of \(q\), avoiding finitely many proper linear subspaces. Multiplication by this column is injective on \(P'_3\): at every linear factor \(l^m\Vert q\), at least one entry is prime to \(l\), so vanishing of both products modulo \(q\) forces \(l^m\) to divide the multiplier. The image therefore has dimension at least two. In fact
\[
 \boxed{\dim\ker(q:R_{24}\to R_{26})=\deg\gcd(q,A_sB_t-A_tB_s)\le2,}
\]
with \(\gcd(q,0)=q\). For the equality, restrict to the length-two divisor \((q=0)\subset\mathbf P^1\); every \(P'_i\) in the matrix is its full space of sections of \(\mathcal O(i)\), since \(i\ge1\). Locally one entry is a unit, so elementary elimination reduces the matrix to \(\mathrm{diag}(1,\det)\) up to units, giving exactly the indicated length. The upper bound two occurs at the **infinitesimal multiplication** level for \(A=0\), \(B\) square-free; this does not assert that a specified rational Hodge locus attains dimension two.

## 6. Meaning for the five-dimensional RM family

For one marked rational plane each local analytic component has dimension at most two modulo coordinates. Allowing all rational planes costs only countably many choices in countably many charts. If algebraic loci are wanted, [Cattani–Deligne–Kaplan, Cor. 1.4](https://arxiv.org/pdf/alg-geom/9402009#page=2) gives algebraicity of the locus where some flat translate of a fixed rational subspace is Hodge on a smooth algebraic base. Use the smooth Weierstrass family over the coefficient open or algebraic transverse slices and the polarizable VHS \(V_J\). A positive rational two-plane in this VHS which is Hodge cannot be of pure type \((1,1)\), since the real \((1,1)\) part of \(V_J\) is negative definite. Thus this is exactly the desired type. One may take affine linear transverse slices, restricting to the open where transverse, and countably many by second countability of the coefficient atlas. Their algebraic images in coarse moduli have dimension at most two. Do not automatically bound the closure of the full countable union.

In applying this to VII.19, one need not bound the parameter space of genus-one torsors. Provided the preceding step transports the required rank-two plane and a rational Hodge embedding \(T_S\hookrightarrow H^2(J)\) to the Jacobian, each fixed pair of markings leaves countably many rational injections. For each injection \(i\), the K3 period is recovered uniquely as \(i^{-1}(F^2(J)\cap i(T_{S,\mathbf C}))\) where the intersection has dimension one, as it must for a Hodge embedding of a K3-type structure. On locally closed rank strata this is a holomorphic line map; no extra two-dimensional choice of a line in \(H^{2,0}(J)\) is allowed. The images cannot cover a five-dimensional RM period open: stratify and cover by countably many compact chart pieces, or use the measure-zero bound for smooth images of smaller dimension. The reduction from a possibly multiple-fiber surface without a section to its Jacobian is a **separate** input; the weighted calculation is for the latter, not for the former.
