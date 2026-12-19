# M96 · Mixed-pole derivative and low-degree contraction tests

CrossProof on §§1–2 of [the closed-form construction](../reports/VI_RESIDUAL_FORM.md). Retain the general-factor argument for the dimension of the support; no all-fiber regularity inference in §2 is needed.

**Verdict.** The arguments in §§1–2 are correct, including the actual-pole calculation and the passage to (3). I obtain a new lifting criterion using low-degree gradient syzygies and saturation. In particular it proves closedness for **every admissible residual ideal with the polar polynomial of §5**, independently of its product presentation. I do not obtain unconditional closedness from (3) under all the normalized hypotheses.

## 1. Comparison and degrees

Write $A=(\partial E)$, $h=d-1$, $m=N-4$. Since $A+J$ contains $J_F$, the height inequality gives $\operatorname{ht}A\ge4$; inclusion in $P$ gives equality.

Choose four general linear combinations $f_1,\ldots,f_4$ of the partials forming a regular sequence $\Delta$, and put $T=S/\Delta$. The remaining generators are written $f_5,\ldots,f_N$. After the corresponding constant change of Koszul basis, projection onto the top degree of the first four factors identifies
$$
H^4(K_E)\cong (0:_T A)
$$
with the form-weight adjustment of four. The submodule annihilated by $P$ is $(0:_T P)$, which is the shifted canonical module of $S/P$. Equivalently,
$$
\operatorname{Ext}^4_S(S/P,S)_{-2d}
\longrightarrow H^4(K_E)_{2d}
$$
identifies the source with the $P$-annihilator in that weight. The shift is $4d$ between the internal dual Koszul grading and the total form weight, not $4(d-1)$. The coefficient of the generator has degree $4h-2d=2d-4$. This also proves the claimed canonicity and purity of $H^4(K_E)$ without requiring $S/A$ Cohen–Macaulay.

The comparison on the Jacobian resolution is obtained by sending its $i$-th degree-one generator to
$$
e_i^E+\sum_a\left(\sum_b C_{ab}\partial_iq_b\right)e_a^q
$$
and then applying the comparison to the $P$-resolution. Its top row is precisely $\det(C)\chi\wedge dq_1\wedge\cdots\wedge dq_m$, up to orientation.

The target resolution has last shift $2d+me=Ne$; the Jacobian resolution has last shift $Nh$. Their difference is $N(e-1)=s$. Top Ext of the Artinian surjection is injective, giving both $H\ne0$ in $(R_F)_s$ and $(J_F:H)=P+J$. The middle period line is then the supplied marking's line by the one-dimensional socle.

## 2. Actual differentiation and the reduction to (3)

Let $\omega=dx_1\wedge\cdots\wedge dx_N$, and write $D_a\omega=d\chi\wedge dq_{\widehat a}$. Differentiating the numerator and denominator and subtracting the exterior derivative of
$$
(-1)^{a-1}U\chi\wedge dq_{\widehat a}/F^{n+1}
$$
leaves precisely $(-1)^a U D_a\omega/F^{n+1}$. The primitive has weight zero, so Euler contraction gives projective exactness.

If $d\chi=0$, this proves flatness of the actual residue section. Its higher Hodge components cause no problem: the invariant local subsystem is a Hodge substructure, and the middle component at the initial fiber is the desired marking. The square-translate incidence argument of M89 §4 therefore applies. In fact one need not specialize from general factors to fix the support dimension: if $C$ is split into pairs $M_i,N_i$, then
$$
V(E,M_1,\ldots,M_r)=X\cap V(M_1,\ldots,M_r).
$$
The $M_i$ form a regular sequence; moreover **no component of $V(M_1,\ldots,M_r)$ can be contained in $E$**. Otherwise it is a component of $V(F,M_1,\ldots,M_r)$, on which the remaining $r$ equations $N_i=0$ and the $r$ coefficients of $dE$ along the $M_i$-conormal would have a common zero by dimension when applicable; this dimension argument is not needed, however. The report's general-factor construction and specialization already suffice, and I recommend retaining that version rather than relying on an all-fiber dimension claim.

For the nonclosed case, the higher correction $B/F^n$ exists because that pole, allowing numerators divisible by $F$, spans primitive $F^{n+1}$. The derivative of the corrected section has middle numerator
$$
U\bigl((-1)^aD_a+n(Cq)_aB\bigr).
$$
The bracket has degree $s-e$. At nearby tuples the corrected section is in $F^n$, so its pairing with the middle pole depends only on its middle graded component. At the initial tuple its **actual** value is $a$. Consequently differentiation uses precisely the given actual $\Phi$; the $q_i$-numerator derivative cancels against
$$
\Phi(q_i(Cq)_aUR)=\delta_{ia}\lambda(UR).
$$
This is not a graded replacement of the next pole.

If a bracket $D$ has $DS_e\subset\mathbf CH$, take $A_0\in S_{e-1}$ and $x_i$ with $DA_0x_i=H$ after scaling. The identities $DA_0x_j=c_jH$ imply $x_jH=c_jx_iH$ for every $j$, contradicting $I_1=0$. If every product is zero, socle perfectness kills $D$. Thus each bracket vanishes modulo $J_F$.

For the combined Koszul complex give $\vartheta_a$ weight $e$. Reduction using the regular $q$'s identifies the class of $d\chi\,\vartheta_1\cdots\vartheta_m$ with (3). After the stated shear, projection onto the top partial-derivative Koszul cohomology gives the one-$\vartheta_j$ coefficient
$$
(-1)^m\det C\sum_a(-1)^a(C^{-1})_{aj}D_a
=(-1)^{m+1}n\det C\,q_j B.
$$
This is a boundary with the required common coefficient. The two computations use quasi-isomorphisms of the bounded free Koszul complexes, not a base-change assertion about $H^5(K_E)$ itself.

The final correction in (4) is also right: if $d\chi=dE\wedge\phi$ and $\phi=d\tau$, then $d(\chi+dE\wedge\tau)=0$.

## 3. New consequence of (3): low-degree syzygies preserve the entire lifted ideal

Let $v=\sum v_i\partial_i$ satisfy $v(E)=0$, with homogeneous coefficients of degree $t\le e-1$. Then (3) forces
$$
\boxed{v(P)\subset P,\qquad [\iota_v d\chi]=0\ \text{in }H^4(K_E).}
$$

Indeed $\iota_v\chi$ is a Koszul boundary since $H^3(K_E)=0$. For $p\in P$, differentiate $p\chi=dE\wedge\eta_p$, then contract by $v$. In cohomology this gives
$$
p[\iota_vd\chi]=-v(p)[\chi].
$$
The reduction of the left side modulo $J$ vanishes by (3). The reduced $\chi$ has annihilator exactly $P+J$: use the same combined-Koszul shear in total exterior degree $N$, where it projects to the comparison polynomial $H$. Therefore $v(p)\in P+J$.

Here the pure resolution strengthens this to literal preservation. Write $p$ as the row of minimal generators, $Z,Y$ as the two linear differentials with $pZ=ZY=0$, and
$$
v(p)=pD+\sum_a q_a B_a,\qquad \deg B_a=e-2+t.
$$
Differentiating $pZ=0$ and using regularity of $q$ modulo $P$ gives
$$
B_a Z=\sum_b q_b K_{ab},\qquad K_{ab}=-K_{ba},\quad \deg K_{ab}=t-1.
$$
These equalities are literal because the degree $e-1+t$ is below $h$. Multiplication by $Y$ gives $\sum_bq_bK_{ab}Y=0$; the coefficient degree $t<e$ forces $K_{ab}Y=0$. Dual exactness gives $K_{ab}=L_{ab}Z$, with skew $L_{ab}$. Subtract $\sum_bq_bL_{ab}$ from $B_a$, preserving $v(p)$. Now $B_aZ=0$, so $B_a$ defines a map $P\to S$ of negative degree $t-e-1$. It vanishes since $\operatorname{Hom}_S(P,S)=S$.

It follows that $[\iota_v d\chi]$ is annihilated by $P$, hence equals $g[\chi]$ with $\deg g=t-1$. Its reduction modulo $J$ is zero; $t-1<e$ forces $g=0$.

This recovers the constant-polar assertion from (3) itself and extends it to all syzygy coefficient degrees through $e-1$.

## 4. A saturation criterion lifting (3)

For a class $\alpha\in H^5(K_E)_w$, contraction against gradient syzygies defines a map
$$
H_1(\partial E)\longrightarrow H^4(K_E).
$$
Its kernel on the $H^5$ side is
$$
\operatorname{Ext}^5_S(S/A,S)_{w-5d}.
$$
An elementary verification uses the preceding $T=S/\Delta$: a degree-five cycle is a tuple $z_j$ for the remaining generators. If it pairs to zero with all their syzygies, $f_j\mapsto z_j$ defines a homomorphism $AT\to T$. It is a boundary exactly when this homomorphism extends to $T$. The sole obstruction is $\operatorname{Ext}^1_T(S/A,T)$, with the displayed four-regular-element shift.

Consequently the first lifting obstruction vanishes under these two finite conditions:

1. At every minimal prime of $P$, the localized first gradient Koszul homology is generated by syzygies with coefficient degrees $\le e-1$.
2. $(0:P^2)\operatorname{Ext}^5_S(S/A,S)_{-3d}=0$.

Indeed $P^2[d\chi]=0$ follows immediately by differentiation of $p\chi=dE\wedge\eta_p$. The contractions from §3 then vanish generically on the support of $P$, and everywhere by purity of $H^4(K_E)$. The Ext test kills the remaining class. Condition 2 is automatic if $S/A$ is Cohen–Macaulay.

This is a genuine use of purity; **purity of $H^4$ alone does not imply purity of $H^5$**.

For the second obstruction suppose, additionally, a connected reductive linear group preserving $E$ has infinitesimal orbit dimension at least $N-4$ on the dense affine open. Once $[d\chi]=0$, the class $[\chi]$ is invariant by Cartan's formula. Choose simultaneously invariant representatives $\chi,\phi$ with $d\chi=dE\wedge\phi$, by reductivity. For each infinitesimal generator $v$, write $\iota_v\chi=dE\wedge\eta_v$. Invariance gives
$$
dE\wedge(\iota_v\phi+d\eta_v)=0.
$$
The parenthesis is a three-form of weight $d$; $H^3=0$ and the impossibility of a two-form of weight zero make it literally zero. Hence $\iota_vd\phi=0$. A nonzero five-form cannot have a kernel of dimension $N-4$. Thus $d\phi=0$, yielding the closed representative.

**Application to §5.** For $E=f(u,v)+zG(s,t)$ the gradient quotient is Cohen–Macaulay: the binary gradient is a CI, and $(zG_s,zG_t,G)$ has the Hilbert–Burch columns
$$
(s,t,-(d-1)z)^t,\qquad (G_t,-G_s,0)^t.
$$
The linear field $s\partial_s+t\partial_t-(d-1)z\partial_z$ has a unit coefficient at every generic singular component in the five active variables. Consequently it generates the localized first gradient homology there, since one partial can be eliminated leaving a regular four-sequence. Add the unused-coordinate syzygies. The reductive group consisting of this torus and the general linear group on the unused variables has generic orbit dimension $N-4$. Thus the lifting criterion applies to every normalized residual $P$ with this $E$, even without the product-omission inclusion in §4 of the report.

## 5. What remains open

Neither auxiliary vanishing in (4) follows automatically. For a four-variable cone $E=G(x)$ and $q_i=y_i^e$,
$$
H^5(K_E)=R_G[y]\otimes
\langle dx_1\wedge\cdots\wedge dx_4\wedge dy_i\rangle.
$$
Its weight-$d$ piece is nonzero and its weight-$2d$ reduction has a nonzero kernel. This occurs even for genuine compressed transferred markings, whose canonical representative is nevertheless closed.

Without the canonical $P$-annihilator requirement, (3) is definitely insufficient: add $y_1^{e+1}A_{3e-5}(x)\,dx_1\cdots dx_4$, with $A\ne0$ capped, to the cone's closed generator. The comparison polynomial modulo $J_F$ is unchanged, and (3) holds, but the derivative represents the nonzero class $(e+1)y_1^e A\,dy_1\wedge dx_1\cdots dx_4$. This is not a counterexample under the full canonical hypotheses.

Under those hypotheses I cannot conclude universal sufficiency of (3). The precise remaining obstructions are the uncaptured high-degree gradient syzygies, the possible Ext kernel above, and, after killing the first obstruction, the class of $d\phi$ modulo $dH^4(K_E)_d$. The new criteria avoid these in the stated cases without assuming the two blanket vanishings of (4).
