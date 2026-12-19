# IX.74a · Orbit graph, three planes and rigidity in the Hilbert square

Independent geometric verification of the seed and of [IX.74](../proofs/ix-hilbert-residues.md), with a second proof. No conclusion about the full return is assumed.
**Conclusion.** On the smooth open family specified below the four indicated surfaces exist, their reduced union is a codimension-two lci, and
\[
H^0(U,\mathcal N_{U/X})=0,\qquad
(\operatorname{ext}^i_X(I_U,I_U))_{i=0}^4=(1,0,17,0,1).
\]
In fact the normal bundle of the union restricted to the graph component already has no sections. The proof is by logarithmic residues on the K3, **not** by extending an arbitrary meromorphic vector field as a regular one. The argument works also at Picard jumps inside this open family. This is a statement at the centre; the Ext counts alone do not prove transport of the object or of a correspondence.

## 1. Actual surfaces and fixed points

Write \(f:S\to\mathbf P^1\) for the minimal smooth elliptic surface of the equation in the question, \(A=F-K\) for the identity component at infinity, and \(\zeta=\zeta_7\). Take \(a\ne0\), the cubic \(4(az+b)^3+27(z-1)^2\) with distinct nonzero roots, and \(y_0^2=(-1/a)^3-b/a-1\ne0\). These conditions hold, for instance, at \((a,b)=(1,0)\): a multiple root of \(4z^3+27(z-1)^2\) would have to be \(3\), which is not a root. There are 21 distinct nodal fibres at finite nonzero base points, and \(F_0\) is smooth. This is the elliptic K3 of [Artebani–Sarti–Taki, Example 6.1, Table 3 and Theorem 6.3](https://arxiv.org/html/0903.3481#S6); the fundamental line bundle is \(\mathcal O_{\mathbf P^1}(2)\). The action \(g(t,x,y)=(\zeta t,x,y)\) multiplies the two-form by \(\zeta\) and fixes \(F_0\) pointwise.

Here is an explicit check at infinity, including which section meets which component. Set \(s=1/t,\ X_0=s^4x,\ Y_0=s^6y\). The local Weierstrass surface
\[
Y_0^2=X_0^3+(as+bs^8)X_0+s^5-s^{12}
\]
has one ordinary double point at the origin. A single blowup resolves it with exceptional conic \(K:\ Y_0^2=asX_0\) in the exceptional plane. In the chart \(r=Y_0/X_0,\ w=s/X_0\),
\[
r^2=X_0+aw+bX_0^7w^8+X_0^3w^5-X_0^{10}w^{12},\qquad s=X_0w.
\]
Thus \(F_\infty=A+K\) is reduced; \(A=(w=0)\), \(K=(X_0=0)\) are smooth rational curves with contact two at \(p_*=(r,w)=(0,0)\). The zero section meets \(A\) at \(p_O\) (\(r=\infty\)). The constant section \(P=(-1/a,y_0)\) approaches the exceptional point \(p_P=[X_0:Y_0:s]=[0:0:1]\) on \(K\), distinct from \(p_*=[1:0:0]\). Sections are transverse to their smooth fibre components. The weights on \((X_0,Y_0,s)\) are \((3,1,6)\) modulo 7. On \(A\), \(r\mapsto\zeta^5r\); on the exceptional conic the only fixed points are \(p_*,p_P\). Hence the only isolated fixed points on \(S\) are \(p_O,p_P,p_*\), with tangent weights \((2,6),(2,6),(5,3)\), respectively (at \(p_P\) use \(Y_0/s,s\), at \(p_*\) use \(r,w\)). In particular all are nonscalar. At \(F_0\) the weights are \((0,1)\).

These incidences give exactly the stated Gram matrix on \((F,O,K,P)\), of determinant \(-7\). The invariant lattice has rank four by the cited table, or by the topological Lefschetz formula: the trace on \(H^2\) is \(3-2=1\), and the nontrivial rational summands have dimension six and trace \(-1\). The four classes form an integral basis since the determinant is squarefree. The two signs of \(y_0\) give exactly the two invariant sections disjoint from \(O\) for this model: such a section has polynomial coordinates of degrees at most 4 and 6 by regularity in both Weierstrass charts, and invariance forces them constant. The signs are exchanged by inversion; use **one**, not both. For fixed data the six nonidentity powers of \(g\) give three distinct orbit surfaces, indexed by powers modulo inversion (compare length-two subsets of a free orbit); the candidate uses just the one for \(g\).

## 2. The embedded resolution and all intersections

Use the ordered cover \(\eta:Y=\mathrm{Bl}_\Delta(S\times S)\to X=S^{[2]}\), with blowdown \(\rho\) and exceptional divisor \(E_Y\). Thus \(\eta^*\delta=E_Y\), and \(\eta^*u=\rho^*(u_1+u_2)\) for \(u\in H^2(S)\); see [Anella–Höring §5.A](https://jep.centre-mersenne.org/item/10.5802/jep.175.pdf#page=17). On the ordered graph the pulled-back diagonal ideal is the fixed-scheme ideal, principal along \(F_0\), the maximal ideal at each of the three isolated points. This follows immediately in linearized coordinates. Its blowup is \(\pi:\widehat S\to S\) at those three points only, with exceptional curves \(e_O,e_P,e_*\), and is the strict transform of the graph. On it \(E_Y\) cuts out \(F_0+e_O+e_P+e_*\), all coefficients one.

For the map to the **unordered** Hilbert square, in a chart where the direction has nonzero \(x\)-coordinate use
\[
X_c=(x_1+x_2)/2,\quad Y_c=(y_1+y_2)/2,\quad m=(y_1-y_2)/(x_1-x_2),\quad h=(x_1-x_2)^2/4.
\]
The nonreduced divisor is \(h=0\). Linearize \(g:(x,y)\mapsto(\lambda x,\mu y)\) at a fixed point. Where a given invariant smooth curve \(D\) is to be followed one can take \(D=(y=0)\): project a local defining equation onto its character by averaging, preserving its nonzero first jet, and choose a complementary eigencoordinate. For \(\lambda\ne1\) put \(k=(1-\lambda)/(1+\lambda)\); no weight here is \(-1\).

* At an isolated point, \(\mu\ne1\). In the blowup chart \((x,y/x)\), \(X_c,m\) are independent nonzero constant multiples of these parameters. The image has equations
\[
 h=k^2 X_c^2,\qquad Y_c=l m X_c,\qquad l=\frac{(1+\mu)(1-\lambda)}{(1-\mu)(1+\lambda)}.
\]
The interchanged chart covers the other directions. The exceptional curve maps isomorphically onto the whole punctual line by \([v]\mapsto[(1-dg)v]\).
* At \(F_0\) take \(x\) transverse, \(\lambda=\zeta,\mu=1\). The coordinates \(X_c,Y_c\) parametrize the image, with equations \(m=0,\ h=k^2X_c^2\). The cluster over a fixed point is the length-two cluster in the nontrivial eigendirection, not an arbitrary tangent direction and not the tangent to \(F_0\). There is no blowup here.

Off the fixed locus the map is locally an ordered graph, and a reversed pair would require \(g^2 x=x\), impossible on a free orbit. Together the charts give a proper injective local embedding, hence an embedding, with image \(N\simeq\widehat S\). In particular
\[
 u|_N=\pi^*(u+g^*u),\qquad \delta|_N=\pi^*F+\sum e_i,\qquad
 \sigma_X|_N=(1+\zeta)\pi^*\sigma_S.
\]
It is \(2\delta\), not \(\delta\), which pulls back with multiplicity two along the four curves.

Let \(L_D=D^{[2]}\simeq\mathrm{Sym}^2\mathbf P^1=\mathbf P^2\), for \(D=A,O,P\). The curves \(A,O\) meet transversely once at \(p_O\); \(A,P\) and \(O,P\) are disjoint. No pairwise curve intersection contains a length-two subscheme, so the planes are mutually disjoint. They are Lagrangian (the two-form restricts to zero), with \(\mathcal N_{L_D/X}\simeq\Omega^1_{L_D}\). On them \(u|_{L_D}=(u,D)H\) by varying one point on a line, and \(\delta|_{L_D}=H\) since the diagonal conic is reduced.

Off the fixed locus \(N\cap L_D\) is the graph on \(D\); the two independent point motions in \(D\) intersect the graph tangent space exactly in the tangent to this curve. At a fixed point of \(D\) only its tangent direction can occur in \(L_D\); at \(F_0\) this direction agrees with that selected by the graph since \(O,P\) are invariant and transverse. In the chart above \(L_D=(m=Y_c=0)\). With \(z=h-k^2X_c^2\), the union ideals are exactly
\[
 (Y_c-lmX_c,\ mz)\quad\text{at isolated points},\qquad
 (m,\ Y_c z)\quad\text{at }F_0.
\]
The intersection scheme is \((Y_c,m,z)\) in both cases. In particular it is smooth and reduced even at the endpoints. At \(p_O\) the two relevant directions are distinct, so no triple point occurs. Away from the fixed locus, transport the chart at the second point by \(g^{-1}\); the two ideals are then \((x_2-x_1,y_2-y_1)\) and \((y_1,y_2)\), with the same local union model. This proves simple crossing everywhere, not ambient transversality of the two surfaces.

The intersection \(C_D\) is the strict transform of \(D\) on \(N\); on \(L_D\) it is a smooth conic since \(g|_D\) acts in a suitable parameter by \(z\mapsto\lambda z\) with \(\lambda\ne\pm1\), and the orbit map has coordinates \([u^2:(1+\lambda)uv:\lambda v^2]\). The plane diagonal meets it with multiplicity two at each fixed endpoint. On \(N\):
\[
 C_A=\pi^*A-e_O-e_*,\quad C_O=\pi^*O-e_O,\quad C_P=\pi^*P-e_P.
\]
Thus the three double curves are disjoint. If \(r_D=(2,1,1)\) is the number of isolated endpoints for \((A,O,P)\), then \(C_D^2|_N=-2-r_D\), \(C_D^2|_{L_D}=4\). The local smoothing line \(T^1_U|_{C_D}=N_{C_D/N}\otimes N_{C_D/L_D}\) has degree \(2-r_D\); there are five *a priori* local smoothing sections, not an automatic rigidity result from negativity.

## 3. Normal sections and the residue proof

Write \(\mathcal M=\mathcal N_{U/X}\), \(D_{\rm tot}=A+O+P\), \(C=\sum C_D\). The charts show that \(U\) is reduced lci, locally \((w,xy)\) with \(N=(w,x)\), \(L=(w,y)\). In these coordinates the natural map \(\mathcal N_{N/X}\to\mathcal M|_N\) is \((a,b)\mapsto(a,yb)\). Consequently \(\mathcal M|_N\hookrightarrow\mathcal N_{N/X}(C)\); the possible simple polar coefficient lies in the direction \(T_L/T_{C_D}\) in the normal to \(N\), with the pole twist. The analogous assertion holds on each plane. This directional constraint matters.

On the free graph identify the normal by \((v_1,v_2)\mapsto v=dg^{-1}v_2-v_1\). At general points of each \(D\) both plane motions are tangent to \(D\), so the polar coefficient of \(v\) is tangent to \(D\). Thus \(\alpha=\iota_v\sigma_S\) has **logarithmic** poles along \(D_{\rm tot}\). At a general point of \(F_0\) use the chart of §2 and represent \(v\) by \((0,dg(v))\). Its normal coordinates are
\[
 \dot m=-\frac{v_y}{(1-\lambda)x},\qquad
 \dot z=-\lambda k x\,v_x.
\]
Regularity implies \(v_y=O(x)\), \(xv_x\) holomorphic; there can be an ordinary simple pole in the transverse velocity. This does **not** imply a logarithmic pole of \(\alpha\) on \(F_0\). Since \(D_{\rm tot}\) is SNC on \(S\), the following target is locally free and Hartogs fills the finitely many omitted points, including intersections and the blowdown centres:
\[
 H^0(N,\mathcal M|_N)\hookrightarrow
 H^0\big(S,\Omega^1_S(\log D_{\rm tot})(F_0)\big).
\]
Injectivity follows from the free graph being dense.

**Vanishing of the target.** Put \(M_0=\Omega^1_S(F_0)\). First \(H^0(M_0)=0\): wedge a section with \(df:f^*\Omega^1_{\mathbf P^1}\to\Omega^1_S\) to get a section of \(\mathcal O_S(3F)\). It comes from the base and vanishes at the critical points of 21 distinct nodal fibres, hence is zero. Away from the finite critical locus the original section therefore comes from \(f^*\Omega^1_{\mathbf P^1}(F_0)\simeq\mathcal O_S(-F)\); the coefficient extends across the critical points and vanishes. This avoids a Kodaira–Spencer hypothesis. The alternative nonsplit generic-fibre argument also works: \(j\) is nonconstant (nodal fibres), and no fibre is multiple.

Use the twisted residue sequence
\[
 0\to M_0\to\Omega^1_S(\log D_{\rm tot})(F_0)
 \to\bigoplus_{D=A,O,P}\mathcal O_D(F_0)\to0.
\]
The residues have bases \(1\) on \(A\) and \(1,1/t\) on each section. They all lift individually to sections of \(\mathcal O_S(F_0)\). By the local \(d\log\) description, the connecting map for residue \(s|_D\) is \(s\,c_1(D)\) in \(H^1(M_0)\), up to a common sign. Terms for \(s=1\) and \(s=1/t\) have distinct characters \(1,\zeta^{-1}\) under pullback by \(g\) and cannot cancel.

For \(T=F_0,F_\infty\), consider the kernel on \(H^1(\Omega^1_S)^g\) of the natural map to \(H^1(\Omega^1_S(T))\). By the restriction sequence it is the image of \(H^0(\Omega^1_S(T)|_T)^g\) (taking invariants is exact). It contains the Chern classes of all reduced components of \(T\) by the same \(d\log\) boundary.

* For \(F_0\) the invariant restriction space has dimension at most one: the twisted conormal is trivial with invariant generator \(dt/t\), and the quotient \(\Omega^1_{F_0}(F_0)\) has character \(\zeta^{-1}\). The kernel is exactly \(\mathbf C F\). This kills no nontrivial combination of \(A,O,P\).
* For \(F_\infty=A+K\), sections on the reduced fibre inject into their two restrictions. On either component \(B\simeq\mathbf P^1\) the quotient \(\Omega^1_B(F_\infty)\) has degree \(-2\); all sections therefore lie in the twisted conormal \(\mathcal O_B(-B+F_\infty)\) of degree 2. At \(p_*\) the tangent parameter has character \(\zeta^5\), a conormal generator has character \(\zeta^3\) (use \(dw\) or \(dX_0\) in the chart), and the local base equation \(s\) has character \(\zeta^6\). Hence a nonzero invariant section of order \(j\) there must satisfy \(5j+3-6=0\pmod7\), so \(j=2\) for \(0\le j\le2\). Each component contributes at most one dimension, even before imposing matching at the tangency. The independent classes \(A,K\) attain this bound, so the kernel is exactly \(\mathbf C A+\mathbf C K\). Multiplication by \(1/t\) identifies \(\Omega^1_S(F_\infty)\) with \(M_0\); the kernel just computed therefore kills no nontrivial \(1/t\)-combination of \(O,P\).

Independence in these two steps follows from the four-class Gram matrix, also on Picard-jump surfaces. The residue boundary is injective on all five dimensions. This proves the asserted vanishing without matching any plane residues.

**Check of the proposed alternative deformation test.** It too works. Restriction to an ordinary smooth fibre has in general *simple poles*, not automatically a holomorphic form; the sum of residues gives \(r_O=-r_P\). After the invariant step above only a multiple of \((1/t,-1/t)\) remains. By Serre duality (trivialize \(K_S\)) the residue boundary is dual to
\[
 H^1(T_S(-F_0))\longrightarrow\bigoplus_D H^1(N_{D/S}(-F_0)),
\]
the normal projections; dualizing the residue sequence gives these maps since \(\mathcal Ext^1_S(\mathcal O_D(F_0),\mathcal O_S)=\mathcal O_D(D-F_0)\). Vary \(a\) with \(b\) fixed, resolving the ordinary double point simultaneously by the indicated blowup. The fibre \(F_0\) has an actual pointwise trivialization, giving a relative first-order deformation class in \(H^1(T_S(-F_0))\). For a moving divisor \(D\) the normal projection is the boundary of the normal velocity of \(D\cap F_0\) in \(0\to N_D(-F_0)\to N_D\to N_D|_{D\cap F_0}\to0\): take local first-order trivializations fixed on \(F_0\), then differences of the local normal motions are the projected deformation cocycle. Thus projections for \(A,O\) vanish. For \(P\), \(q=P\cap F_0\) has nonzero velocity because \(dx(q)/da=1/a^2\) and \(y_0\ne0\); transversality identifies \(T_qF_0\) with \(N_P|_q\). Its boundary is nonzero since \(N_P=\mathcal O(-2)\) has no sections. Dually this functional on \(H^0(\mathcal O_P(q))\) has exactly the constants as kernel, so detects the \(1/t\) term. This argument uses the specific relative deformation, **not** a claim that arbitrary invariant deformations lift uniquely with \(F_0\) fixed.

Finally a section of \(\mathcal M\) vanishing on \(N\) restricts on each plane to \(\mathcal M|_{L_D}(-C_D)\hookrightarrow\mathcal N_{L_D/X}\) by the local model. The latter has no sections. Restriction to the components is jointly injective for a vector bundle on this reduced union. Hence \(H^0(\mathcal M)=0\).

## 4. Classes and numerical checks

With \(q(B_Z x,y)=\int_Zxy\), the restrictions in §2 give
\[
 B_N=\begin{pmatrix}2+g^*+(g^*)^{-1}&2F\\-(F,\cdot)&3/2\end{pmatrix},\qquad
 B_{L_D}=(D-\delta/2)(D-\delta/2)^*,
\]
where the star is the \(q\)-dual. In the stated basis of the invariant-plus-\(\delta\) space the sum is
\[
 \begin{pmatrix}4&1&2&0&3\\1&2&0&0&1\\0&-1&2&0&-1\\1&0&1&2&1\\-1&-1/2&-3/2&0&0\end{pmatrix}.
\]
Its characteristic polynomial is \((t-3)(t-2)p(t)\), \(p=t^3-5t^2+6t-1\); \(c=A+O,d=P\) give the two orthogonal \((-2)\)-lines for 3 and 2. On their orthogonal in this five-space the squared length of the projection of \(\delta\) to a root \(b\) is \(-2(b-1)(b-4)/p'(b)\) by the projector in the question and \(q(B_U\delta,B_U\delta)=4\). Only the largest root gives positive sign. On the other 18 dimensions each root occurs six times by the rational cyclotomic action, and the \((2,0)\)-line belongs to the largest root. Thus the stated ordinary signatures and \(\operatorname{tr}B_U=40,\ \operatorname{tr}(B_U^2)=104\) hold.

There is also a geometric check independent of the trace-square convention. [Anella–Höring §5.B, equation (12)](https://jep.centre-mersenne.org/item/10.5802/jep.175.pdf#page=18) gives \(\eta^*c_2(X)=24\rho^*([\mathrm{pt}]_1+[\mathrm{pt}]_2)-3E_Y^2\). Restricting to the ordered graph transform gives \(c_2(X)N=48-3(-3)=57\). Since \(c_2(N)=27,\ K_N^2=-3\), the tangent-normal sequence gives \(N^2=27\). Each plane has square 3 and \(c_2(X)L_D=-3\) by its cotangent normal bundle. The excess bundle for \(N,L_D\) is the line \(T_X/(T_N+T_{L_D})\) along \(C_D\), of degree \(K_N C_D+K_{L_D}C_D+\deg T_{C_D}=r_D-4\). Thus the three intersection numbers are \(-2,-3,-3\), not positive point counts. Consequently
\[
 [U]^2=27+9+2(-2-3-3)=20,\qquad c_2(X)[U]=57-9=48.
\]

Adjunction in the local double-crossing equation adds the conductor curve on each component (equivalently take determinants of the normal maps in §3). Thus
\[
 K_U|_N=K_N+C=\pi^*(A+O+P)-e_O,\qquad K_U|_{L_D}=-H.
\]
Both restrictions have degree \(-2\) on each matching conic. Pushing forward \(c_1(\omega_U)\cap[U]\) and pairing with ordinary \(u\) gives \((2D_{\rm tot}-D_{\rm tot},u)\); pairing with \(\delta\) gives \(2+1-3=0\). Hence this class is \(q_X(c+d)\) with the question's normalization \(\int q_Xxy=q(x,y)\).

The structure-sheaf gluing sequence subtracts the three conics, so \(h^i(\mathcal O_U)=(1,0,1)\) and \(\chi(\mathcal O_U)=2\). Lci GRR gives \(\mathrm{ch}_2(I)=-[U],\ \mathrm{ch}_3(I)=q_X(c+d)/2\). From \(\chi(\mathcal O_U)=\int\mathrm{ch}_4(\mathcal O_U)+48/12\) we get \(\int\mathrm{ch}_4(I)=2\) and \(\int v_4(\mathcal O_U)=0\).

## 5. Extension groups

Locally the two-element Koszul resolution truncated to the ideal gives
\[
 \mathcal Hom(I,I)=\mathcal O_X,\qquad
 \mathcal Ext^1_X(I,I)=(I/I^2)\otimes\det(I/I^2)^\vee\simeq\mathcal M,\qquad
 \mathcal Ext^{\ge2}_X(I,I)=0.
\]
The first equality also follows by rank one and Hartogs. Local-to-global and \(H^1(\mathcal O_X)=0\) now give \(\operatorname{Ext}^1(I,I)=0\). By Serre duality and RR,
\[
 \chi(I,I)=3-2\chi(\mathcal O_U)+[U]^2=19,
 \qquad \operatorname{ext}^\bullet(I,I)=(1,0,17,0,1).
\]
In particular the trace-free middle dimension is 16, not 17. Also \(\det\mathcal M=\omega_U\) and rank two imply \(h^2(\mathcal M)=h^0(\mathcal M)=0\) by Gorenstein duality, and local-to-global gives \(h^1(\mathcal M)=16\). For comparison the Koszul sheaf Ext groups for \(\mathcal O_U\) against itself are \(\wedge^i\mathcal M\); the only nonzero cohomology entries have even total degree, giving \(\operatorname{ext}^\bullet(\mathcal O_U,\mathcal O_U)=(1,0,18,0,1)\).

## 6. Centres with transcendental rank six

The same geometry occurs at actual such centres, without assuming that every specialized K3 of this rank has the displayed elliptic fibres. In a locally marked smooth parameter patch the periods lie in the two-ball of positive lines in the \(\zeta\)-eigenspace of \(V=(H^2(S)^g)^\perp\), as in [Artebani–Sarti–Taki §9, Theorems 9.1 and 9.5](https://arxiv.org/html/0903.3481#S9). The period image contains an analytic open set: local K3 Torelli would make any positive-dimensional local constant-period family isomorphic with the marked classes \(F,O\) fixed. Such an isomorphism preserves the elliptic pencil, its origin and the unique III fibre, hence has base change \(t'=ct+d\). On the generic fibre an origin-preserving isomorphism of short Weierstrass forms is scaling by \(u^2,u^3\). The equality \((ct+d)^7-1=u(t)^6(t^7-1)\) forces \(u\) constant by the simple roots, then \(d=0,\ u^6=c^7=1\); the linear-in-\(x\) coefficient permits only finitely many parameter pairs. Thus the two-dimensional parameter map has full rank on an open set.

Now \(V_{\mathbf Q}\) has dimension three over \(K_7'=\mathbf Q(\zeta)\). In a field basis the projections \(v_\zeta\) of rational vectors are dense in the complex eigenspace since the chosen embedding of \(K_7'\) is dense in \(\mathbf C\). Choose a period \(\mathbf C v_\zeta\) in the open image. The rational line over \(K_7'\) spanned by \(v\) contains the period and its conjugate after complexification, with the four other eigendirections of type \((1,1)\); its orthogonal is algebraic. Thus \(T(S)_{\mathbf Q}\subset K_7'v\) is a nonzero \(g\)-stable subspace, hence equals this six-dimensional rational space. This gives \(\rho(S)=16\), still with exactly the fixed points and crossings just checked. In particular the algebraic part of \(V\) then has dimension 12 over \(\mathbf Q\) or four over the real cubic field; the additional algebraic cubic summands of total rational dimension six in the proposed extended cubic block would raise this to six over that field. No integral placement or derived-equivalence claim is needed for this existence argument.
