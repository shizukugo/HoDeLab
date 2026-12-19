# IX · Independent review of the order-28 route, \(M=2\)

**Verdict: correct, within the stated scope.** The two cyclic-cover constructions work in characteristic zero. The norm obstruction is genuine. The finite-field certificate supports the claimed full transcendental rank and the exclusion of the proposed return at the specified member and very generally in its marked family. Neither conclusion supplies a correspondence on a Picard-one K3.

I found no blocking mathematical defect. Below are independent checks, precise justifications for several compressed arguments, and a strengthening concerning the interpretation of “not a return.”

**Verification boundary.** I checked the mathematical derivations, the local counting rules, the first finite-field enumeration, the recorded output of the larger enumerations, the Newton calculation, and the modular irreducibility calculation. I did not independently rerun the enumerations over \(\mathbf F_{64},\mathbf F_{512},\mathbf F_{4096}\). Their recorded output agrees with the manuscript.

## 1. Dependence on the earlier reduction

The necessary-condition argument really does require the \(M=2\) row of `viii-maps.md`, not merely an order-seven automorphism of a surface of the specified Euler number. In particular the following are inputs:

- A minimal \(X\) with \(K_X^2=16,\ \chi(\mathcal O_X)=6,\ q(X)=0\).
- Seven isolated fixed points, five of type \(1/7(1,6)\) and two of type \(1/7(1,2)\), and no fixed curves.
- A properly elliptic minimal model of the quotient, of holomorphic Euler characteristic four and base \(\mathbf P^1\).
- Non-invariant transcendental rank \(42\), with the two opposite nontrivial canonical eigenlines.

The representation-theoretic source of the last condition is sound: the three degree-nine principal constituents have multiplicity seven each in the transcendental representation of the Galois closure, and have two-dimensional \(U\)-invariants with opposite torus characters. The rational permutation-module decomposition gives the two copies of \(T(S)\).

The construction in §§4–5 does **not** need the earlier elimination of other rows. In particular, constructing rank \(42\) in non-invariant *cohomology* there is not being confused with constructing rank \(42\) in non-invariant *transcendental cohomology*. The latter is the additional result of §6.

## 2. Quotient geometry and norm residues

The Euler calculation gives
\[
e(X)=56,\quad e(Y)=14,\quad
e(A)=14+5\cdot6+2\cdot2=48.
\]
Since the minimal elliptic model already has Euler number \(48\), no extra blowups intervene. Adjunction and the canonical bundle formula force each exceptional \((-4)\)-curve to be a section. Their existence eliminates multiple fibres, and \(K_A\sim2F\).

On the exceptional chains the homogeneous intersection relations modulo seven give
\[
[4,2]:(a,4a),\qquad
A_6:(j,2j,\ldots,6j).
\]
The assertion that a residue vector is not identically zero on any chain follows from connectedness of the degree-seven punctured local cover. Equivalently, its local Kummer character is nonzero in the character group of the link, which is cyclic of order seven. The recurrence then makes every individual residue nonzero.

The horizontal normalization \(v_O=-1,\ v_P=1\) therefore gives
\[
v_{E_O}=3,\qquad v_{E_P}=4=-3\pmod7.
\]
The generic-fibre equation
\[
\operatorname{div}(f_0)=P+6O-7Q,\qquad [7]Q=P
\]
is correct: a degree-one residual divisor class on the generic elliptic curve has a unique effective representative, defined over the ground function field. This is Mordell–Weil divisibility, not divisibility in the surface Picard group.

For \(\iota(z)=P-z\), the norm descends to the rational generic quotient and has divisor divisible by seven there. Thus
\[
f_0\iota(f_0)=c_0(t)h^7.
\]
The exact observation needed for the vertical calculation is that the components met by the two sections have multiplicity one. Consequently
\[
v_t(c_0)\equiv v_{\Theta_O}(f_0)+v_{\Theta_P}(f_0)\pmod7 .
\]

If the two special components lie over the same point, these residues cancel at every place. Over \(\mathbf C(t)\), \(c_0\) is then a seventh power. After absorbing that power, \(w\mapsto h/w\) lifts the inversion and squares to the identity. The earlier reflection argument applies: the quotient has \(p_g=1\) and transcendental rank at least \(21\), hence is a Picard-one K3, and its integral dihedral adjacency would satisfy the impossible conductor-seven cubic relation modulo two.

For distinct special fibres the answer instead is
\[
\boxed{\operatorname{div}(c_0)\equiv3[t_O]-3[t_P]\pmod7.}
\]
In particular, the norm is not a seventh power. There is no justified generic-fibre reflection elimination in this case.

The additional splitting test is valid precisely because the entire non-invariant sector is assumed transcendental. A rational \((-2)\)-curve disjoint from the branch strings would lift étale to seven disjoint curves of square \(-2\). Their classes cannot coincide, so their differences supply nonzero non-invariant algebraic classes.

## 3. Fibre calculation and heights

The Green-function solution on an \(I_n\) polygon is correct. With \(7j=wn+d\),
\[
v_i-v_0=G(i,d)-7G(i,j)
\equiv\min(i,d)+wi\pmod7.
\]
Thus the two slopes are \(w+1,w\), including the case of an empty first arc. On a special fibre the zero-neighbour condition at the marked vertex forces \(w=3\) and the two arc lengths to be \(1\bmod7\). Solving for \(j\) gives exactly
\[
n=7(u+v)+2,\quad d=7u+1,\quad j=4u+3v+1.
\]

The additive graph exclusions also check out. In particular the opposite-end \(I_n^*\) path has its first entries \(4,1\), successive difference \(4\bmod7\), and virtual zero endpoints. Its length condition is \(n+4=7k\). The section is on a spin component and contributes \(7k/4\); its double contributes \(1\) for odd \(k\) and zero for even \(k\).

These assertions agree with [Schütt–Shioda, §§7 and 11.8, Table 4](https://arxiv.org/pdf/0907.0298), including the distinction between near and far components of \(I_n^*\).

The Shioda height identity gives the manuscript's formula (5). For the polygon calculation one can write, on \(a\le mx<a+1\),
\[
b_m(x)=m(m-1-2a)x+a(a+1).
\]
This makes the concavity and all equality conditions immediate. I obtain the same cost table:

| \(m\) | colour 1 | colour 2 | colour 3 | special |
|---|---:|---:|---:|---:|
| 2 | 2 | 4 | 6 | 2 |
| 3 | 6 | 12 | 14 | 4 |
| 4 | 12 | 22 | 26 | 8 |
| 7 | 42 | 70 | 84 | 24 |

For \(D_{7k}\) the exact costs are \(7k-(k\bmod2),14k,28k,84k\), as asserted.

The exact \(m=7\) equation is
\[
6x+10y+12z=48+14O.Q.
\]
Its maximum is \(60\), and \(O.Q\ge0\), so \(O.Q=0\). With five strings the only possibilities are \((1,3,1)\) and \((2,0,3)\). The second costs \(26>24\) at \(m=2\). For the first, equality at \(m=2,3\), and at \(m=4\) provided \([4]Q\ne O\), yields the listed configurations.

The four-torsion exception is essential. Applying the ordinary upper bound at \(m=4\) to this exception would be false because \(O.[4]Q=-4\). The colour-one requirement instead forces \(j/n=1/4\) up to reversal, giving one \(I_{28}\) with \(j=7,d=21\). The sole remaining colour-three string must be in \(I_3^*\). The two special fibres cannot be additive, since in characteristic zero torsion specializes injectively into the component group at additive reduction and type III has component group of order two.

I find no omitted fibre type in the necessary list under the stated hypotheses.

## 4. Normal forms and explicit characteristic-zero examples

The global changes of Weierstrass coordinates are justified by disjointness from \(O\) of the pertinent multiples of \(Q\). More explicitly, each required slope satisfies a monic quadratic whose remaining terms are regular by the addition rule for the next multiple. Hence it is regular in the respective line bundle.

Recomputing the additions gives
\[
2Q=(b,bc),\quad 3Q=(fc,fc(d-f)),\quad
4Q=(d(d-f),d^2(c+f-d)).
\]
The discriminant before imposing \(b=cd\) is
\[
b^3 f^2\bigl[-c(f-c)^3+b(f^2-20cf-8c^2)+16b^2\bigr],
\]
which proves both discriminant formulas in their respective cases.

The node-depth argument works: in \(uv=s^n\), a section of component index \(j\) has gradient ideal of valuation \(\min(j,n-j)\). For the displayed Weierstrass equation that ideal along \(Q\) is \((bf)\). The two nodal tangent lines have finite slope, so below depth \(n/2\) the leading term of the \(x\)-coordinate cannot cancel against that of a section of a different depth. Applying this to \(2Q,3Q\) gives the support orders in the manuscript.

For the non-torsion family, the global support and the order-three condition at \(L=0\) indeed give
\[
c=LC,\quad d=MC,\quad f=M^2N,\qquad C=(L+M)N+aL^3.
\]
An independent affine expansion with \(a=M=1\) gives the useful identity
\[
\begin{aligned}
R_9={}&(t^3-5t^2-8t-1)N^3\\
&+(1+11t+26t^2-3t^3-18t^4+3t^5)N^2\\
&+t^4(28+21t-21t^2+3t^3)N+t^7(t-4)^2 .
\end{aligned}
\]
For \(N=t^2-1\) this reproduces the ten coefficients claimed.

For an elementary squarefreeness check modulo seven, the Euclidean algorithm for \(R_9,R_9'\), with monic intermediate divisor of degree seven, gives
\[
W=6+t+t^2+2t^3+3t^5+3t^6+t^7,\qquad
\operatorname{rem}(\operatorname{monic}R_9',W)=2(t^2-1).
\]
Here \(W(1)=W(-1)=3\bmod7\). Also \(C'=-(t-1)^2\bmod7\), \(C(1)=1\), and the other pairwise coprimality assertions follow directly by evaluating the discriminant factors. This verifies a nonempty open set of the claimed fibre type.

The height calculation on the resulting elliptic surface gives
\[
\widehat h(Q)=8-\frac{48}{7}-1=\frac17,\qquad
\widehat h(P)=7.
\]
Since the two identity-switching \(I_2\) components contribute one in total to \(P\), this proves \(O.P=0\) without assuming a return.

In the torsion case \(c=0\), and \(b=L^7M,\ f=M^2N\) has the asserted weights and discriminant. For \(N=t^2-1\), a repeated root of the residual polynomial would satisfy \(t^2=7/3\) and \(t^7=-1/9\), which is impossible. The valuations at infinity are \((v(c_4),v(c_6),v(\Delta))=(2,3,9)\), giving \(I_3^*\). The nonzero point \(2Q\) is self-inverse, so \(Q\) has exact order four.

The argument against a hidden base involution is also sound. The three heights of a hypothetical seven-torsion point and its first two nontrivial multiples require total contribution at least \(24\), while all eligible polygons supply at most \(20\). Thus \(Q\) is unique. Composing the induced reflection on the elliptic surface with \(\iota\) preserves the marked point; the resulting base involution must preserve \(c/d=t\) or the odd-degree-seven function \(f^2/b\), respectively. Both are impossible for a nontrivial involution exchanging the two marked base points.

## 5. Construction, local smoothness, and invariants

The global base twist exists. Intersecting the principal divisor of \(f_0\) with \(O\) gives total vertical coefficient through \(O\) equal to \(24\), congruent to the required \(3\bmod7\). Since the base is \(\mathbf P^1\), the prescribed changes of valuations summing to zero modulo seven are realized by a rational function.

For the contraction,
\[
B=\frac47(O+P)+\frac27(E_O+E_P),\qquad H=K_A+B
\]
satisfies \(H.C=0\) on precisely the intended strings as far as the contraction equations are concerned, \(H\) is nef and big, and \(H^2=16/7\). The use of an auxiliary ample divisor \(D_0\) and its orthogonal correction \(W\) correctly avoids accidentally contracting additional canonical-null curves. In particular \(m(D_0+W)-H\) is nef and big for \(m\) sufficiently large. The pair \((A,B)\) is klt and has no log canonical centres, so [Fujino's base-point-free theorem, Theorem 9.1](https://www.math.kyoto-u.ac.jp/~fujino/logsurface24.pdf#page=30) applies after clearing denominators.

The local contracted graphs give the Hirzebruch–Jung singularities claimed, including \([4,2]=7/2\); see the converse criterion recalled in [Flenner–Zaidenberg, §2.12](https://arxiv.org/pdf/math/0109221#page=16). Each nonzero residue gives a connected degree-seven cover of its punctured neighbourhood, hence the universal cover. Its normal filling is smooth. Alternatively, the cyclic plumbing presentation gives link group of order seven, so its connected degree-seven cover has trivial link group and smoothness follows from [Mumford's criterion](https://numdam.org/articles/10.1007/BF02698717/).

This proves actual local existence over \(\mathbf C\), not merely consistency of lattice equations. The normalized cover is projective, quasi-étale over the contracted surface, with
\[
K_X^2=7H^2=16,\qquad e(X)=7(48-34-7)+7=56,\qquad\chi=6.
\]

For the canonical eigensummands, the formula for \(L_a\) is the usual normalization formula, also given by [Ambro, Theorem 0.1(a)](https://arxiv.org/pdf/1310.3951). On the generic elliptic fibre the class is \((1-a)O+aQ\), of degree one. The three degrees on \(O\) are indeed \(-1,0,0\), and
\[
(K_A+L_2).E_O=-1.
\]
Thus the putative \(a=2\) representative would have to contain \(E_O\), contradicting its intersection zero with \(O\) and the fact that it cannot contain \(O\). The reverse calculation at \(P\) holds even when \(Q\) has order four. Only the opposite characters \(3,4\) can contribute, each at most once. Consequently \(\chi=6\) forces \(p_g=5,\ q=0\), with both eigenlines present.

The Betti numbers then give \(54-12=42\) non-invariant dimensions. Finally, the pencil calculation gives \(D_X^2=4\) and \(K_X\sim2D_X\); linear equivalence, rather than just numerical equivalence, follows by pushing \(K_A\sim2F\) to \(Y\) as Weil divisors before the quasi-étale pullback. The local multiplicity and non-scalar tangent-action argument gives two simple base chains of length two and general genus seven.

## 6. Good reduction for the arithmetic certificate

The specified number-field member is legitimate. Modulo two, \(\alpha^3+\alpha+1\) is irreducible and separable. The two distinct roots \(2,4\) of \(N\) lift at the selected place; adjoining the required labels and seventh roots of unity is harmless.

I independently checked the reduced \(R_9\) squarefreeness. In the stated bit notation write \(R_9=A^2+tB^2\), where
\[
A=1+t^2+3t^3+7t^4,\qquad B=4t+3t^2+6t^3+7t^4 .
\]
Then \(A+B=1+4t+2t^2+5t^3\), and division of \(B\) by this cubic leaves \(5+3t\). Its root is \(3\), where the cubic has value \(5\ne0\). The other coprimality checks follow from \(C=(1+t)N+t^3\) and the displayed discriminant. This certifies good separation of the labelled divisors at the chosen prime.

The simultaneous-resolution argument is valid. For clarity, it can be made fully explicit in two places:

1. At a relative split node use [Stacks, Lemma 53.20.11](https://stacks.math.columbia.edu/tag/0CBX). The smoothing parameter is a unit times the Weierstrass discriminant: translating the critical point makes \(a_3=a_4=0\), and the discriminant then has linear term \(-b_2^3a_6\) with \(b_2\) a unit. Thus the completed equation is \(uv=s^n\) even in residue characteristic two. Blowing up the relative singular section reduces the middle exponent by two. A section extending across this equation has \(u=s^j\) times a unit, \(v=s^{n-j}\) times a unit, so the marked component indices are simultaneous as well.

2. At a branch crossing remove the unit by an étale seventh root and write the equation \(z^7=u^iv^j\). Its normalization is the invariant monomial ring obtained from \(u=r^7,\ v=s^7,\ z=r^is^j\) by the order-seven subgroup of the two-dimensional torus with weights \((j,-i)\). The regular fan subdivision is defined over the DVR and commutes with formation of the two fibres. Each exceptional curve is torus-invariant. This direct relative chart argument is preferable to invoking a field-only toroidal theorem as a mixed-characteristic theorem; compare [Ambro, Proposition 3.7 and Theorem 3.8](https://arxiv.org/pdf/1310.3951).

The logarithmic boundary contributes only trivial deck characters: its components are invariant rational curves, and its incidence points are fixed. The compact-support long exact sequence therefore identifies all nontrivial character cohomology with that on the smooth proper resolution. Smooth proper specialization, for instance [Stacks, Proposition 63.15.2](https://stacks.math.columbia.edu/tag/0GLI), gives dimension seven per nontrivial character, concentrated in degree two.

This avoids any unsupported assertion that the contraction itself has good reduction over the DVR.

## 7. Character sums and arithmetic check

The normalization of \(g\) at \(O\) fixes its finite identity-component valuations. Its weight gives pole order \(24\) at infinity; consequently \(f_0=(t-t_O)^3/g\) has vertical valuation \(21\) there. The interpolation formula works generically modulo two and prevents an extra vertical divisor over the arithmetic prime.

The three counting rules have the correct removable values:

- When \(bf\ne0\), \(H\) is the unique monic section of \(8O-7Q\), with residual point \(-P\). Hence \(g=H/(x-x_P)\). This remains valid on the integral nodal cubic. The Taylor coefficients at \(Q\) and derivative formula at \(-P\) are correct, including coincident-point cases.
- At an \(I_7\) the zero-component orders of \(g\) at the two nodal branches are \(7-j_0,j_0\). The relative-gradient computation puts the larger of these orders at \(r_0=0\), as used in the manuscript.
- At \(t_P\), \(g=x^3\) on the surviving zero component. At \(t_O\) the surviving component must instead be identified by the inversion. The norm constant calculation is necessary here; omitting it could introduce a genuine character twist. At \(t=1\) the displayed interpolation data give \(h x_P^2+jx_P+k_0=2=N^3\). Since every element of \(\mathbf F_8^*\) has seventh power one, this fixes the constant class. The derivative \(N'(t_O)=1\) gives precisely the \(x^3\) counting rule.

For an independent small check, my enumeration over \(\mathbf F_8\) gives the following individual contributions, with columns ordered by character exponent \(0,\ldots,6\):

| \(t\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 1 | 0 | 0 | 2 | 2 | 0 |
| 1 | 1 | 1 | 1 | 1 | 3 | 0 | 3 |
| 2 | 2 | 0 | 0 | 2 | 2 | 2 | 0 |
| 3 | 1 | 0 | 3 | 0 | 1 | 0 | 0 |
| 4 | 0 | 0 | 2 | 0 | 2 | 2 | 2 |
| 5 | 0 | 0 | 2 | 0 | 2 | 0 | 0 |
| 6 | 1 | 1 | 2 | 1 | 0 | 1 | 2 |
| 7 | 2 | 3 | 0 | 2 | 2 | 0 | 3 |
| \(\infty\) | 0 | 1 | 1 | 1 | 1 | 0 | 1 |
| **Total** | **7** | **7** | **11** | **7** | **15** | **7** | **11** |

The four stated binary field presentations are consistent. In particular the images \(z^e\) of \(\alpha\) in degrees \(6,9,12\) are respectively the bit values \(23,\ 336,\ 937\), and satisfy \(\alpha^3+\alpha+1=0\).

For the larger fields I compared the manuscript with the recorded computation in `local://4401.log`. All four rows agree. Subtracting the last entry of each row from the others and dividing by \(4^r\) gives, in the ascending integral basis, the normalized power sums
\[
\begin{array}{c|rrrrrr}
r&1&\zeta&\zeta^2&\zeta^3&\zeta^4&\zeta^5\\\hline
1&-1&-1&0&-1&1&-1\\
2&0&-2&0&0&1&-3\\
3&-4&-1&-1&-10&-6&-5\\
4&-4&-19&10&-19&-4&0 .
\end{array}
\]
The orbit congruences between the enumerations over degrees \(1,2,3,4\) also hold.

By the [Grothendieck trace formula](https://stacks.math.columbia.edu/tag/03V0), these sums give the Frobenius traces on a fixed nontrivial character, up to inversion of the character convention.

## 8. Polynomial certificate and rank

I obtain the same elementary symmetric functions:
\[
\begin{aligned}
e_1&=4(-1,-1,0,-1,1,-1),\\
e_2&=32(-1,1,-1,0,-1,0),\\
e_3&=256(1,0,1,0,0,1),\\
e_4&=-8e_3.
\end{aligned}
\]
Duality gives \(e_{7-i}=e_7\overline e_i/8^{2i}\), and \(e_3\) is real and nonzero. Thus \(e_7=-8^7\).

At \((29,\zeta-7)\) the reduced polynomial is
\[
P=X^7+13X^6+5X^5+11X^4+X^3+16X^2+17X+17.
\]
As an independent reproducibility check, the matrix of \(a\mapsto a^{29}\) on the quotient in the ascending basis \(1,X,\ldots,X^6\), with entries represented by small signed integers, is
\[
\begin{pmatrix}
1&-9&-8&-6&6&-12&-2\\
0&-4&0&10&-11&-3&-11\\
0&-1&10&-9&-3&-4&-6\\
0&1&-7&-13&0&11&5\\
0&7&-10&-5&1&-4&1\\
0&4&4&3&9&6&-5\\
0&-2&4&2&9&0&-1
\end{pmatrix}.
\]
Its first application to \(X\) gives \((20,25,28,1,7,4,27)\); its seventh gives \(X\). Since seven is prime, \(P\) is irreducible. In more detail, \(P\mid X^{29^7}-X\) makes it squarefree with factor degrees one or seven, and \(X^{29}\not\equiv X\) rules out the all-linear case.

The original polynomial is therefore irreducible over \(\mathbf Q(\zeta)\). The normalized trace \(e_1/8\) is not integral. Transitivity implies that no eigenvalue divided by eight can be a root of unity, because otherwise all seven normalized eigenvalues would be roots of unity, with integral sum. The conjugate character polynomials yield the same conclusion for the whole rank-42 sector.

This argument requires only the necessary Frobenius property of algebraic divisor classes, **not** the Tate conjecture. It survives all finite extensions, hence excludes non-invariant algebraic classes on the indicated characteristic-zero member.

## 9. Exclusion of the return

The spectral disjointness argument is correct. The relation \(\lambda_i/\lambda_j\in\mu_\infty\) is a Galois-invariant equivalence relation on a transitive set of prime size. The universal relation would contradict the determinant and the non-torsion result. If any \(\lambda_i\lambda_j/64\) were torsion, transitivity and uniqueness would give an involution on seven indices, necessarily with a fixed point, again impossible.

Thus the two reciprocal character spectra remain disjoint after every positive Frobenius power. An algebraic character-interchanging correspondence would commute with some such power after spreading and specialization. For the spreading argument one may use the elementary Hilbert-scheme argument in [Charles–Schnell, Remark 46](https://arxiv.org/pdf/1101.3647), rather than an absolute-Hodge conjecture.

For the proposed group return the operator
\[
J=\sum_{u\in U}uw
\]
does supply exactly this forbidden correspondence. It maps \(U\)-invariants to themselves and satisfies \(tJ=Jt^{-1}\) for \(t\in T_7\). In the expansion of \(J^2\), the zero middle unipotent contributes \(8I\). The factorization in the manuscript is correct; the other seven terms sum to the torus norm times \(J\), which vanishes on the nontrivial characters. Therefore
\[
J^2=8I
\]
on the entire nontrivial sector. Transfer to the quotient is algebraic on transcendental cohomology. The contradiction is genuine.

### Strengthening: the exclusion is not merely an artefact of the marking

The argument can also rule out a return on the same underlying full-rank surface using a *different* order-seven action, under the original Picard-one cubic hypotheses.

Let \(V\) be the certified rank-42 non-invariant Hodge structure for the displayed action \(\sigma\). If another return exists, its rank-42 sector \(V'\) is \(T(S)^{\oplus2}\). Projection to \(H^2(X)^\sigma\), of dimension twelve, vanishes on both simple rank-21 summands. Hence \(V'=V\).

The new order-seven action and its algebraic \(J'\) generate the twelve-dimensional algebra
\[
\mathbf Q(\zeta_7)\oplus \mathbf Q(\zeta_7)J'
\]
on \(V\). The two summands are disjoint because \(J'\) is invertible and intertwines the nontrivial rotation with its inverse. But
\[
\operatorname{End}_{\rm HS}(V)=M_2(E)
\]
also has rational dimension twelve. Thus every Hodge endomorphism of \(V\) is realized by these algebraic correspondences. The original \(\sigma\) is an element of \(M_2(E)\) of order seven with no invariants. Over the real field \(E\) its minimal polynomial is quadratic, with roots a primitive seventh root and its inverse. It is therefore conjugate in \(M_2(E)\) to \(\sigma^{-1}\). This gives an algebraic intertwiner for the **original** action, contradicting the certificate.

This supplies a precise justification if “not a return” is intended in the unmarked sense.

## 10. Very general scope and remaining problem

Ordering the two special roots gives an irreducible parameter space. After any required finite étale labelling, the simultaneous resolution permits the standard countable relative-Hilbert-scheme argument. On a connected parameter family of cycles, the cohomology class is flat; rational linear combinations can be parameterized by finite products. Properness implies that a component dominating the parameter base would supply the same nonzero projected action at the certified member. This is impossible. Compare [Voisin, *Hodge loci*, Remark 4.3](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/hodgeloci.pdf).

The two conclusions therefore hold very generally on the open non-torsion family. The proof does not establish either conclusion on every exceptional sublocus, on the allowed collision strata, or on the four-torsion family.

In particular:

- The \(M=2\) cyclic geometry is genuinely populated over \(\mathbf C\).
- Full rank-42 non-invariant transcendental cohomology is attainable in the non-torsion family.
- The certified member and very general members cannot realize the proposed order-28 return.
- The remaining exceptional loci have not been eliminated.
- No algebraic multiplication on a degree-two or degree-four Picard-one K3 follows from these constructions.

**Overall correctness:** correct.  
**Confidence:** 0.96.
