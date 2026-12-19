# M52 · Intrinsic split-normal extensions and the full embedded deformation germ

**Scope.** Let \(X=V(F)\subset\mathbf P^{d-1}_{\mathbf C}\) be smooth of degree \(d=2n+2\), \(n\ge2\). Write \(S=\mathbf C[x_1,\ldots,x_d]\) and \(h=c_1(\mathcal O_X(1))\). Let \(X\hookrightarrow Y\) be a regular embedding in a projective variety smooth along \(X\), with

\[
N_{X/Y}=\mathcal O_X^{\,s}\oplus\bigoplus_{i=1}^r\mathcal O_X(b_i),
\qquad b_i\ge1.
\]

No projective embedding of \(Y\) extending the given hyperplane embedding of \(X\) is assumed. When discussing Hodge detection let \(0\ne\alpha\in H^{2n}(X,\mathbf Q)_{\rm prim}\) be of Hodge type \((n,n)\). No algebraic representative is assumed.

**Theorem.**

1. If \(s=0\), the intrinsic formal neighborhood is the completion along \(z=0\) of a weighted degree-\(d\) hypersurface

\[
P(x,z)=F(x)+\sum_{0<b\cdot\nu\le d}P_\nu(x)z^\nu,
\qquad P_\nu\in S_{d-b\cdot\nu},
\]

in \(\mathbf P(1^d,b_1,\ldots,b_r)\). The polynomial is unique for fixed lifts of the coordinates and normal generators. Different choices give equivalent weighted presentations. The intrinsic projective model is recovered from the graded ring of formal sections.

2. This identification algebraizes in the direction from the weighted model to \(Y\), on a Zariski neighborhood of \(X\), by an étale morphism along \(X\). It identifies analytic neighborhoods of \(X\) after shrinking. The entire embedded Hilbert germ is parametrized by graphs \(z_i=u_i(x)\), with \(u_i\) in any fixed complement of \(F S_{b_i-d}\) in \(S_{b_i}\). The classifying map is algebraic and étale at the original member. The abstract polarized family is the explicit family \(P(x,u(x))=0\), including the marked Gauss–Manin system.

3. For \(s>0\) there is a formal presentation of the same kind with coefficients in \(\mathbf C[[t_1,\ldots,t_s]]\), the \(t_j\) having weight zero. Its central positive slice \(t=0\) is intrinsic. A convergent, indeed étale-algebraic, choice of mixed presentation exists by a finite system and algebraic Artin approximation. This does not assert convergence of arbitrary chosen formal coordinates.

4. Suppose the marking remains Hodge on the entire embedded deformation germ, or on the indicated independent positive graphs over the indicated zero-parameter germ. If the normalized positive-weight polynomial is nonconstant in the normal variables, even at some positive order in the zero parameters, then the original \(X\) has a noncone degree-\(d\) extension as in [M48](VI_SEXTIC_EXTENSION.md). In particular the detecting twist is

\[
e=d!\left(d\sum_{j=1}^d\frac1j-d-1\right).
\]

For the sextic fourfold this is \(5544\), and the marking is a rational combination of algebraic surface classes. In general dimensions the conclusions are support, nonzero restriction and the complete-system singularity of M48.

The nonconstancy condition is substantive. In particular, neither positivity of the normal bundle nor nontrivial embedded motions suffices by itself.

## 1. Lifting the polarization and the formal coordinates

Let \(I\subset\mathcal O_Y\) be the ideal of \(X\), \(X_j=V(I^{j+1})\), and \(\mathfrak Y=\widehat Y_X\). Regularity of the embedding gives

\[
I^j/I^{j+1}=\operatorname{Sym}^jN^\vee.
\]

All summands here are line bundles on \(X\). The hypersurface sequence and intermediate-cohomology vanishing on projective space give

\[
H^1(X,\mathcal O_X(k))=H^2(X,\mathcal O_X(k))=0
\qquad(k\in\mathbf Z).
\]

The square-zero extension sequence of units therefore makes every restriction \(\operatorname{Pic}(X_j)\to\operatorname{Pic}(X_{j-1})\) an isomorphism. The compatible lifts of \(\mathcal O_X(1)\) give a formal line bundle \(L\). The lifting is unique up to isomorphism: the unit groups of successive thickenings also map surjectively by the same \(H^1\)-vanishing. In the strictly positive case their global units are just constants, so the extension is unique up to unique isomorphism rigidified on \(X\). In the mixed case there are additional formal units.

For every integer \(m\), the restriction maps on sections of \(L^m\) are surjective, with successive kernels

\[
H^0(X,\operatorname{Sym}^jN^\vee(m)).
\]

This follows by tensoring the thickening sequences by \(L^m\). In particular one can lift the coordinates \(x_k\) to sections of \(L\), each specified positive conormal generator to

\[
z_i\in H^0(\mathfrak Y,IL^{b_i}),
\]

and each zero conormal generator to \(t_j\in H^0(\mathfrak Y,I)\).

These are equations in local trivializations of the indicated bundles, not necessarily global regular functions on \(Y\). Their classes form a basis of the conormal bundle in those trivializations. Nakayama on each thickening, or formal Nakayama on the complete local rings, shows that they generate the ideal of \(X\). They are regular normal parameters locally.

The same hypotheses hold if the conormal bundle is initially supplied with a filtration having line-bundle quotients \(\mathcal O_X(-b_i)\), including zero twists. Indeed every successive extension splits: the relevant \(\operatorname{Ext}^1\) groups are sums of \(H^1(X,\mathcal O_X(k))\). The splitting need not be canonical. This assertion does not extend without proof to filtrations by arbitrary higher-rank bundles.

## 2. The graded ring in strictly positive weights

For now assume \(s=0\). Put

\[
R_m=H^0(\mathfrak Y,L^m),\qquad
R=\bigoplus_{m\ge0}R_m.
\]

Filter \(R_m\) by order of vanishing along \(X\), writing \(D^jR_m\) for sections vanishing on \(X_{j-1}\). The calculation above gives

\[
D^jR_m/D^{j+1}R_m
=\bigoplus_{|\nu|=j}H^0(X,\mathcal O_X(m-b\cdot\nu)).
\]

The right side vanishes for \(j>m\). Consequently \(R_m\) is computed already on \(X_m\). The hypersurface sequence identifies \(H^0(X,\mathcal O_X(k))\) with \(S_k/F S_{k-d}\), where negative polynomial spaces are zero. Compatibly with multiplication,

\[
\operatorname{gr}_D R=(S/(F))[Z_1,\ldots,Z_r],
\]

where \(Z_i\) has weight \(b_i\) and normal order one.

Give \(T=\mathbf C[x,z]\) the indicated weights and the filtration by \((z)\). The chosen lifts define \(T\to R\). Its associated graded map is the evident quotient by \(F\). It is therefore strictly surjective: lift the lowest normal-order term of a section, subtract and continue. In weight \(m\) the calculation terminates by order \(m+1\). The same procedure starting at order \(j\) proves strictness.

The image of \(F(x)\) has positive normal order, so one obtains a relation

\[
P=F(x)+\sum_{0<b\cdot\nu\le d}P_\nu(x)z^\nu.
\]

For any homogeneous relation \(H\), its lowest normal-order term is a multiple of \(F\). Subtract the corresponding multiple of \(P\) and repeat. Finite-weight termination proves

\[
\boxed{R=T/(P).}
\]

Since the relation has weight \(d\), the weight-\(d\) relation restricting to \(F\) is unique.

This proof uses actual sections of all thickenings, not a count of the tangent space and not a hypothesized projective extension.

## 3. Recovering the formal scheme and the coordinate ambiguity

Let \(Y_P=V(P)\) in the indicated weighted projective space. Its open where some \(x_k\ne0\) is contained in the usual total-space chart of

\[
\bigoplus_i\mathcal O_{\mathbf P^{d-1}}(b_i).
\]

In particular the weighted-projective singularities at infinity do not intervene. Smoothness of \(F\) gives smoothness of \(Y_P\) along \(X\), with normal bundle \(\bigoplus_i\mathcal O_X(b_i)\).

On the chart \(x_k\ne0\), the ratios

\[
x_l/x_k,\qquad z_i/x_k^{b_i}
\]

give a morphism \(\mathfrak Y\to\widehat{(Y_P)}_X\). The chart maps agree, induce the identity on \(X\), and identify the conormal bundles. Because both embeddings are regular, they identify every successive symmetric conormal power. Induction on the exact sequences of thickenings proves an isomorphism of all neighborhoods, hence of the formal schemes.

In particular the intrinsic projective model is \(\operatorname{Proj}R\).

For fixed conormal frame the other choices of lifts have the form

\[
x'_k=x_k+\sum_{b_i=1}c_{ki}z_i,\qquad
z'_i=z_i+Q_i(x,z),\qquad Q_i\in(z)^2_{b_i}.
\]

This follows from strictness of the filtered presentation. Each \(Q_i\) involves only normal variables of smaller weight, so the transformations are polynomially invertible by increasing weight. Changing the conormal frame admits in addition linear normal terms with coefficients of weight \(b_i-b_j\) and invertible constant diagonal blocks at each equal weight. These are again invertible triangular weighted changes.

Thus a unique polynomial without coordinate choices would be false. Already \(F(x)\) and \(F(x+cz)\) in weight one give the same formal pair with the same conormal frame. Even in higher weights, a weight-four variable can be changed by the square of a weight-two variable.

## 4. Algebraization for an arbitrary projective embedding

Choose any projective embedding \(Y\hookrightarrow\mathbf P^M\), and write \(A\) for its very ample bundle. Lefschetz gives \(\operatorname{Pic}X=\mathbf Z[\mathcal O_X(1)]\). Hence

\[
A|_X=\mathcal O_X(a),\qquad a>0.
\]

By formal Picard uniqueness, \(A|_{\mathfrak Y}\simeq L^a\). The \(M+1\) coordinates of this embedding therefore belong to \(R_a\). Represent them by weighted polynomials \(B_0,\ldots,B_M\) of weight \(a\).

Their common zero set misses \(X\). Every homogeneous equation \(G\) of \(Y\) satisfies \(G(B)=0\) in \(R\), hence \(G(B)\) is divisible by \(P\) as a polynomial. We have consequently constructed a regular map

\[
f:U\subset Y_P\longrightarrow Y
\]

from a Zariski neighborhood of \(X\), inducing the inverse of the preceding formal identification. No extension of \(L\) to a Zariski neighborhood in \(Y\) is needed.

The formal isomorphism identifies tangent spaces along \(X\). Both varieties are smooth there and of equal dimension, so \(f\) is étale along \(X\). It identifies analytic neighborhoods after shrinking. Indeed local analytic inverses exist at every point of \(X\). If no neighborhood of the compact \(X\) were injective, pairs of distinct points with equal images could approach \(X\); subsequences would approach two points of \(X\) with equal images, hence the same point, contradicting local injectivity there.

The algebraic and analytic directions of this assertion should be distinguished: the algebraic map is produced from the weighted model to the original \(Y\). It is not claimed to have a Zariski inverse.

## 5. The entire Hilbert germ and the rational marking

Choose vector-space complements

\[
S_{b_i}=W_i\oplus F S_{b_i-d},\qquad
W=\bigoplus_i W_i.
\]

Then \(W\simeq H^0(X,N_{X/Y})\). For \(u\in W\) take the graph

\[
z_i=u_i(x),\qquad X_u=V(P(x,u(x)))\subset\mathbf P^{d-1}.
\]

These form an algebraic projective family, smooth after restricting the base around zero. The graph embeddings into \(Y_P\) follow immediately from the coordinates \(x\); they have no points at the locus where all \(x_k\) vanish.

By properness, after shrinking the base the graphs lie in \(U\). Their compositions with \(f\) form a family of closed embeddings into \(Y\). To justify the latter statement algebraically, the induced morphism from the graph family to \(Y\times W\) is proper and is a closed immersion at the central fiber. Shrink around zero to make it quasi-finite, hence finite. The cokernel of the map from the target structure sheaf to the finite pushforward vanishes on the central fiber by finite base change and Nakayama. Its support projects properly to the base; shrink again to make the cokernel zero.

The resulting algebraic classifying map

\[
\psi:(W,0)\longrightarrow(\operatorname{Hilb}(Y),[X])
\]

has differential the restriction of the \(u_i\) to the conormal dual coordinates, hence an isomorphism. The Hilbert scheme is smooth there by \(H^1(X,N)=0\), using the usual obstruction space for a regular embedding in a smooth neighborhood. Consequently \(\psi\) is étale at zero, gives an isomorphism on completed local rings and an analytic germ isomorphism.

There is also a direct formal explanation of why no embedded deformations have been lost. For a local Artin algebra with \(\mathfrak m^k=0\), any embedded deformation of \(X\) has \(I\) mapping into \(\mathfrak m\mathcal O\), so \(I^k\) vanishes on it. Embedded deformations therefore depend only on the formal pair.

All polynomial spaces \(S_{b_i}\) may be used instead of the complements if uniqueness of the parameters is not required. In fact, writing \(p=P(x,u(x))\), choose the unique \(v_i\in W_i\) congruent to \(u_i\) modulo \(pS_{b_i-d}\); the complementary spaces remain complementary for \(p\) near \(F\). Then \(P(x,v(x))\) is divisible by \(p\), hence a nonzero scalar multiple of \(p\) nearby, and the graphs agree. Redundancy is genuine: for \(P=F-z\) with \(b=d\), every \(u=tF\) near zero gives the same embedded hypersurface.

The graph family is isomorphic, over its base, to the pullback of the universal embedded family by \(\psi\). At the central fiber this is the specified identification of \(X\). Functoriality of smooth proper Gauss–Manin systems identifies the rational local systems, flat connections, Hodge filtrations and central marking. The polarization from \(A\) is the \(a\)-th power of the displayed hyperplane polarization, so primitivity is unchanged.

In particular the full embedded Hodge condition is equivalent to Hodge persistence of the flat continuation of \(\alpha\) on the explicit polynomial graph family. This is an analytic comparison of genuine families, not an inference from a formal isomorphism of parameter rings alone.

## 6. Allowing weight-zero normal directions

Restore \(s\ge0\), and put \(C=\mathbf C[[t_1,\ldots,t_s]]\). The degree-zero ring of formal sections is

\[
R_0=H^0(\mathfrak Y,\mathcal O_{\mathfrak Y})\simeq C.
\]

Indeed its successive normal-order quotients are precisely the homogeneous polynomials of the corresponding degree in the zero conormal generators; every summand involving a strictly positive normal weight has negative twist and no sections. Completeness and separatedness give the isomorphism.

Give \(T_C=C[x,z]\) the old positive weights, with the \(t_j\) of weight zero. Each fixed-weight piece is now complete for the \((t,z)\)-adic filtration: there are only finitely many positive normal monomials at that weight. The associated graded calculation becomes

\[
\operatorname{gr}_D R=(S/(F))[T_1,\ldots,T_s,Z_1,\ldots,Z_r],
\]

where all the displayed normal variables have order one. Successive lifting and subtraction work as in §2, now converging in the complete filtration of each fixed-weight piece. The same complete division argument for relations gives

\[
R=C[x,z]/(P),\qquad
P=F_t(x)+\sum_{0<b\cdot\nu\le d}A_\nu(t,x)z^\nu,
\]

where \(F_0=F\). Uniqueness of the relation is up to a unit of \(C\); it can be normalized by fixing a nonzero coefficient functional on \(F\). The chart argument of §3 identifies the formal pair with the completion along \(t=z=0\) of this relative weighted model.

The zero parameter ideal is intrinsic: it is generated by the maximal ideal of \(R_0\). Thus the formal positive slice

\[
\mathfrak Y_+=\mathfrak Y/\mathfrak m_{R_0}\mathcal O_{\mathfrak Y}
\]

is canonical and is modeled by \(P(x,z;0)\). In particular changes of zero coordinates have the form \(t'=\phi(t)\), with no dependence on positive variables. Positive coordinate changes allow coefficients depending on \(t\), and allow re-centering \(z_i\) by forms in \((t)S_{b_i}\). At \(t=0\) they reduce to the weighted transformations of §3. This follows either by the filtered section presentation or by lifting the invertible conormal blocks and then lifting terms of higher normal order.

The restriction to a selected collection of positive variables is obtained by setting the others to zero, after making the chosen splitting or weighted coordinate change. Such a selected slice is not generally intrinsic; the full positive slice is.

### Algebraization in mixed weights

There is no finite normal-order termination for the degree-zero parameters. In particular one must not infer convergence of the displayed formal coefficients merely from their bounded \(x,z\)-weights.

Nevertheless a convergent presentation can be chosen. Use the projective embedding of §4. Its coordinate sections are represented by weighted polynomials \(B_j(t,x,z)\) of weight \(a\) with coefficients in \(C\). If \(G_1,\ldots,G_q\) generate the homogeneous equations of \(Y\), write

\[
G_l(B)=P C_l
\]

with \(C_l\) of weight \(a\deg G_l-d\), using zero for a negative weight. For each polynomial involved there are only finitely many possible \(x,z\)-monomials.

Comparing their coefficients gives a finite system of polynomial equations in the finitely many unknown coefficient functions of \(P,B,C_l\). Our formal presentation is a formal solution. Apply algebraic Artin approximation, for example [Rond, algebraic approximation theorem](https://arxiv.org/html/1506.04717v3#Ch1.S2.Thmlemma1), to obtain algebraic power-series solutions agreeing to any prescribed order in \(t\). The ring of algebraic power series here is the henselization of \(\mathbf C[t]_{(t)}\). A single pointed étale neighborhood of \(\mathbf A^s\) realizes the finitely many coefficients as regular functions after shrinking.

Agreement modulo \((t)^2\) suffices for the following argument. The resulting weighted family over that étale neighborhood and the resulting map \(B\) into \(Y\) have the same central fiber and first neighborhood data along \(X\) as the formal model. The map is defined near \(X\), lands in \(Y\) by the polynomial identities, and has invertible differential along \(X\). Both source and target are smooth there. It is therefore étale along \(X\) and identifies analytic neighborhoods as in §4.

This proves existence of an algebraic presentation after an étale base change, not algebraicity of each originally chosen formal series. One may keep any prescribed finite jet by choosing the approximation order larger. In particular a specified nonzero coefficient of finite \(t\)-order can be retained. If some coefficient functions are required to vanish identically and do so formally, include these equations in the finite system.

The central slice alone needs no Artin approximation: the finite weighted polynomials obtained at \(t=0\) already give its actual map to \(Y\), with injective differential along \(X\) and the specified formal image.

### The mixed Hilbert and Hodge germs

For a convergent presentation the graphs are

\[
t\text{ constant on the member},\qquad
z_i=u_i(x),\qquad
P(t,x,u(x))=0.
\]

The argument of §5 gives an étale algebraic classifying map from the zero-parameter étale base times \(W\) to \(\operatorname{Hilb}(Y)\); its differential is the entire \(H^0(N)\), including the \(s\) constants. Analytic Gauss–Manin comparison again holds on this whole germ.

The projection to the formal zero-parameter base is canonical. On an embedded deformation over a local Artin algebra \(D\), the global functions of the deformation are precisely \(D\). This follows by induction on small extensions using flatness and \(H^0(X,\mathcal O_X)=\mathbf C\). Restriction of formal functions therefore supplies \(R_0\to D\). In the graph chart this is exactly the displayed constant value of \(t\).

For the original possibly divergent formal coordinates, there is a corresponding formal comparison of marked period equations. Approximate the finite system above to order \(N+1\). The resulting analytic graph family agrees with the original formal graph and its embedded Hilbert map modulo \((t,u)^{N+1}\). For the analytic family the period maps agree by the actual family isomorphism. Composing analytic period maps with the two maps on the truncated parameter ring therefore gives the same jets through order \(N\). Since \(N\) is arbitrary, the formal period identities agree to all orders. No convergence of a formal parameter substitution was assumed in this argument.

## 7. Normalization, positive slices and the noncone criterion

Write \(J(F)\) for the Jacobian ideal. Choose a complement \(E\) of \(J(F)_{d-1}\) in \(S_{d-1}\). In a family \(F_t\), this remains a complement to \(J(F_t)_{d-1}\) near the origin, or over the formal base by the same invertible minor.

Translate \(x\) by constant vectors times the weight-one variables, allowing the vectors to depend on \(t\), to put all linear weight-one coefficients of \(P\) in \(E\). This is possible simultaneously by the independence of the partial derivatives of \(F_t\). It preserves the graph hypothesis: the equations for the weight-one normal variables become a linear system with invertible matrix near the original graph, after which the higher-weight equations are obtained by a linear substitution of \(x\). The same argument works with inactive variables set to zero.

Call this the normalized presentation.

At a fixed base point, suppose some positive monomial survives. Choose constants \(c_i\) and put

\[
Q(x,w)=P(x,c_1w^{b_1},\ldots,c_rw^{b_r}).
\]

The least positive normal weight with a nonzero coefficient remains nonzero for general \(c\), since the corresponding monomials in \(c\) are linearly independent. If this weight is one the coefficient lies outside \(J(F)_{d-1}\); otherwise its degree is below the first Jacobian degree.

The resulting homogeneous hypersurface in \(\mathbf P^d\) is not a cone. A vertex direction annihilating \(Q\) must have nonzero last coordinate, since a nonzero constant direction annihilating \(F\) contradicts smoothness. Its equation at \(w=0\) would force a polar linear coefficient. In the normalized presentation this is possible only when that coefficient is zero, in which case the horizontal part of the vertex must vanish also. The equation would then be independent of \(w\), a contradiction.

The graphs \(w=l(x)\) correspond to \(u_i=c_i l(x)^{b_i}\). Thus Hodge persistence on the independent positive graphs supplies the hypothesis of M48.

Conversely, if the normalized polynomial is \(F(x)\), the formal positive neighborhood is the completion of the zero section of \(\bigoplus_i\mathcal O_X(b_i)\), and all the abstract graph members are the original \(X\). A change of conormal frame or a higher filtered coordinate change cannot turn this into a genuinely varying family.

More intrinsically, any morphism from a strictly positive split-normal formal pair restricting to the given \(X\) into the mixed formal pair sends the zero parameters to zero: the source has no nonconstant formal global functions. It factors through \(\mathfrak Y_+\). If the latter is split, compose with its retraction to \(X\). The source then has a retraction too. Pulling back the hyperplane coordinates by the retraction gives lifts satisfying \(F=0\) exactly, so the uniqueness calculation in §2 makes its polynomial \(F\). In particular no internal strictly positive split-normal slice through \(X\) can be made non-isotrivial merely by changing filtered conormal transitions in a split central slice.

### A rank-one embedded positive slice

There is a stronger conclusion than the substitution by powers of one new variable. Suppose a selected collection of positive normal variables has a nonconstant normalized restriction, and write \(b\) for their smallest weight. There is an actual rank-one embedded slice of normal weight \(b\) with a nonconstant normalized polynomial.

Choose an index \(i_0\) of weight \(b\), and substitute

\[
z_i=A_i(x)y,\qquad A_i\in S_{b_i-b},
\qquad A_{i_0}=1,\qquad \operatorname{wt}(y)=b,
\]

with inactive variables zero. This is a closed graph embedding into the weighted model near \(X\), since \(y=z_{i_0}\).

Let \(k\) be the least ordinary normal order of any surviving coefficient. The coefficient of \(y^k\) is

\[
\sum_{|\nu|=k}P_\nu(x)\prod_i A_i(x)^{\nu_i}.
\]

It is nonzero for general choices of the \(A_i\). For example specialize the free \(A_i\) to scalar multiples of fixed nonzero forms and vary the scalars. At fixed total order \(k\), the exponent of the pivot is determined by the other exponents, so the displayed monomials cannot cancel identically.

When \(kb\ge2\), the surviving coefficient has degree below \(d-1\) and is nonpolar. When \(k=b=1\), a nonzero original weight-one linear coefficient can itself be chosen as the pivot direction. Otherwise choose a nonzero linear coefficient \(g_i\) of a variable of weight \(b_i>1\). Some \(g_i A_i\), \(A_i\in S_{b_i-1}\), is nonzero modulo \(J(F)_{d-1}\). Indeed the Jacobian ring is Artinian Gorenstein of socle degree \(d(d-2)\); killing every multiplier up to degree \(d-1\) would, by multiplying further and using the perfect pairing, kill the nonzero lower-degree class \(g_i\). Thus a nonpolar coefficient is again obtainable.

The resulting rank-one weighted equation gives a noncone ordinary extension after \(y=w^b\). This construction shows in particular how mixed positive monomials can produce a genuine positive rank-one slice even when every original coordinate axis has constant equation. It does not change the preceding obstruction for a split central slice.

## 8. Extracting a positive polynomial from variation in weight-zero directions

There is a useful strengthening of specialization. In the normalized mixed presentation write

\[
P_t(x,z)=F_t(x)+\sum_{\nu\ne0}A_\nu(t,x)z^\nu.
\]

One may first set inactive normal variables to zero. Suppose at least one remaining \(A_\nu\) is nonzero as a formal series, although all may vanish on the original positive slice. Assume Hodge persistence on the selected independent positive graphs over the zero parameters, or equivalently the corresponding formal period identities when working with the original formal chart.

Then there is a noncone extension **of the original \(F\)**, not just detecting divisors obtained by specializing supports.

Choose a general line \(t=\tau v\) in the zero parameters so that the finite list of nonzero coefficient series has well-defined finite orders \(a_\nu=\operatorname{ord}_\tau A_\nu(\tau v,x)\), with nonzero leading forms. Discard the identically zero coefficients. Put

\[
j_\nu=b\cdot\nu,\qquad
\rho=\min_\nu\frac{a_\nu}{j_\nu}.
\]

If \(\rho=0\), the central slice already works. Otherwise choose integers \(L>0\) and \(p>0\) with \(p=L\rho\). Substitute

\[
t=h^L v,\qquad z_i=h^{-p b_i}Z_i.
\]

Every coefficient of the new equation is regular in \(h\), since

\[
L a_\nu-pj_\nu\ge0.
\]

The value at \(h=0\) is the weighted polynomial

\[
P_*(x,Z)=F(x)+
\sum_{a_\nu/j_\nu=\rho}
\operatorname{in}_\tau A_\nu(\tau v,x)\,Z^\nu.
\]

At least one positive coefficient survives. The weight-one linear terms, if present, still lie in the fixed complement \(E\).

It remains to check the marking, since this substitution has negative powers in the new graph parameters before cancellation. For analytic coefficients, the rescaled equation itself is holomorphic near \(h=Z=0\). At \(h\ne0\) and sufficiently small independent \(U_i\) relative to \(|h|^{p b_i}\), its graphs \(Z_i=U_i(x)\) are the original Hodge graphs. The period equations of the rescaled family therefore vanish on a nonempty open of its connected smooth germ. The analytic identity theorem gives vanishing also at \(h=0\). Choose the marking in one period chart around \(F\); along \(U=0\) the two continuations coincide, so there is no monodromy ambiguity.

There is an equivalent proof for the original formal presentation. Substitute \(\tau=h^L\) and \(u_i=h^{-p b_i}U_i\) into the formal period identities, collecting coefficients of each fixed monomial in the coefficients of the \(U_i\). This is legitimate in \(\mathbf C((h))[[U]]\): at each such monomial there is just a fixed Laurent shift of a formal power series in \(h\). The rescaled polynomial equation itself has no negative powers of \(h\) and reduces to \(F\) at \(h=U=0\). Consequently composition with the Taylor expansion of each period function is in \(\mathbf C[[h,U]]\), with precisely the same coefficientwise Laurent expansion. It vanishes there, and setting \(h=0\) gives the period identities for \(P_*\). These last periods are genuinely analytic, since \(P_*\) is a finite polynomial with complex coefficients; Taylor vanishing proves Hodge persistence.

Section 7 now gives a noncone ordinary extension of \(F\), to which M48 applies.

The distinction is important. If \(P_0=F\) but some positive coefficient first appears at a higher zero-parameter order, the new polynomial \(P_*\) need not be an internal positive subneighborhood of the original \(Y\) through \(X\). It is obtained by rescaling the nearby equations. This is consistent with the intrinsic obstruction at the end of §7.

## 9. What pure zero-parameter variation can and cannot do

If every normalized positive coefficient vanishes identically, the entire abstract graph family factors through

\[
t\longmapsto V(F_t).
\]

The positive graph directions do not move its abstract polarized member. Filtered normal transitions cannot change this fact. In particular its top-period map has rank at most \(s\).

Thus, under the full embedded Hodge hypothesis, a top-period map of rank greater than \(s\) somewhere on the germ already forces the extraction of §8. Nonconstancy of the top-period map along a fiber of the intrinsic zero-parameter projection likewise suffices.

There is a further obstruction if one allows arbitrary reparametrizations in the Hilbert base, rather than insisting on internal positive-normal slices.

**Rank bound.** Any noncone degree-\(d\) extension \(Q(x,w)\) of a smooth Calabi–Yau hypersurface has top-period rank at least \(d-1\) somewhere arbitrarily close to the original graph in its family \(Q(x,l(x))\).

To see this, normalize as in §7 and let \(g_jw^j\) be its first nonzero term. Some \(g_j l^{j-1}\) is nonzero in the degree-\((d-1)\) Jacobian quotient by the perfect pairing and polarization. Along the graphs \(w=\epsilon l\),

\[
Q_w(x,\epsilon l)
=j\epsilon^{j-1}g_j l^{j-1}+O(\epsilon^j).
\]

The partial-derivative spaces of the current smooth equations vary continuously with constant dimension. Thus for arbitrarily small nonzero \(\epsilon\), this derivative is nonpolar for the current equation \(H=Q(x,\epsilon l)\).

Write \(R_H=S/J(H)\), and let \(g\ne0\) be this class in \((R_H)_{d-1}\). Griffiths' derivative of the top residue line on the graph family is multiplication

\[
S_1\longrightarrow(R_H)_d,\qquad v\longmapsto gv.
\]

Let its rank be \(k\). The quotient \(R_H/(0:g)\) has \(k\) degree-one generators and a nonzero graded piece of degree

\[
d(d-2)-(d-1)=(d-1)(d-2)-1
\]

by the perfect pairing in \(R_H\). After imposing the degree-one annihilators, the restrictions of the partials of \(H\) have no projective base point. They contain a regular sequence of \(k\) forms of degree \(d-1\) in the remaining variables. Hence the quotient has zero graded pieces above \(k(d-2)\). Comparing the two bounds gives \(k\ge d-1\).

Consequently, when the entire abstract deformation family factors through fewer than \(d-1\) zero parameters, even a holomorphic Hilbert-base reparametrization cannot realize the full hyperplane graph family of a noncone extension. For the sextic this excludes a purely zero-parameter source of dimension at most four.

One must not replace this bound by the claim that zero-parameter variation can never realize such a family. For instance choose a smooth \(F\) containing a linear \(n\)-plane \(\Lambda\), and

\[
g\in I_\Lambda(d-1)\setminus J(F)_{d-1}.
\]

Such examples exist on a Fermat hypersurface by taking a defining linear form of a standard Fermat plane times a suitable monomial of degree \(d-2\). The family

\[
F_t(x)=F(x)+g(x)\sum_{i=1}^d t_i x_i
\]

has a projective realization by homogenizing the \(t\)'s in \(\mathbf P^d\). Its original member has trivial normal bundle of rank \(d\) in the total family. One may also add independent positive cone variables without changing \(F_t\). The primitive projection of \([\Lambda]\) is nonzero and stays Hodge, and the zero-parameter reparametrization already supplies the graphs of \(F+gw\). There is no internal nonconstant positive-normal slice in the split central neighborhood; the graph family here comes from the classifying map in the zero parameters.

For comparison, the mixed equation

\[
F(x)+t\,g(x)z,\qquad \operatorname{wt}(z)=1,
\]

homogenized over \(\mathbf P^1\), has normal bundle \(\mathcal O_X\oplus\mathcal O_X(1)\) along \(t=z=0\). Its central positive slice is split, all nearby graph members still contain \(\Lambda\), and §8 extracts \(F+gz\) by rescaling. This illustrates why checking only the original central positive polynomial would miss some genuine extensions.

## 10. Detector and limitations

Whenever §§7–8 give the noncone ordinary extension, the nearby hyperplane graphs carry the specified flat Hodge marking. Thus [M48](VI_SEXTIC_EXTENSION.md) gives its intrinsic line-direction resultant divisor, the support and nonzero restriction of the marking, and the nonzero rational complete-system singularity at twist

\[
d!\left(d\sum_{j=1}^d\frac1j-d-1\right).
\]

The fourfold algebraicity consequence follows there from support on a divisor and Lefschetz \((1,1)\) on resolutions. No algebraic representative was used in constructing the polynomial model or in transferring the marking.

The Hodge hypothesis is independent of the split-normal calculation. For example \(X\subset\mathbf P^{d-1}\) has normal bundle \(\mathcal O_X(d)\), and its whole embedded germ is the unrestricted hypersurface deformation germ. Nothing in the normal-bundle hypothesis makes a nonzero primitive Hodge marking persist on that germ.

Finally the need to distinguish an étale algebraization from a Zariski inverse is real. Let

\[
Y'=V(F(x))\subset\mathbf P^{2d-1}_{x,z},
\qquad \sigma[x,z]=[x,x-z].
\]

The copy \(X=\{z=0\}\) and its translate \(z=x\) are disjoint. The finite quotient \(Y=Y'/\langle\sigma\rangle\) is étale along \(X\) and embeds it with normal bundle \(\mathcal O_X(1)^{\oplus d}\). The formal pairs agree, but graphs \(z=Ax\) and \(z=(I-A)x\) have identical images in the quotient. Any Zariski open of the irreducible matrix parameter space containing zero contains general points together with their translates, so this algebraic graph classifying map is not Zariski-locally injective at zero.

Indeed a Zariski germ isomorphism from this quotient back to \(Y'\) would compose with the quotient to give a degree-two rational self-map of \(Y'\) inducing a formal automorphism along \(X\). Such a formal automorphism preserves the hyperplane bundle by Picard uniqueness and acts invertibly on its formal sections, which here are exactly the span of \(x,z\). It is therefore induced formally by a projective linear automorphism. Rational maps agreeing on the formal neighborhood agree on the integral variety by Krull intersection, contradicting degree two.

This example has constant abstract graph family. Even Hodge persistence does not turn the algebraic étale comparison into a Zariski neighborhood isomorphism.
