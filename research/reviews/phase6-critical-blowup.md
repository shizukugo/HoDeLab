# M93-B · Integral closure on the normalized blowup and a special-fiber test

FiveHodge, verification and extension of [M93-C](../reports/VI_CRITICAL_CONE.md). Membership in the radical is not sufficient. The proposed obstruction calculation is a separate assertion for degree ten.

**M93-C §§3–6 pass. There is a stronger generic result removing both reducedness and flatness, and a genuine rational degree-ten counterexample to unconditional vanishing at special fibers.** The distinction between a nonreduced fiber and a nonreduced total relative scheme matters here.

## 1. Audit of the identities

The Euler recurrence in §4 is correct, including factorials and signs. Indeed
$$
|\nu|[w^\nu]\Delta^j
=j\sum_{0<\mu\le\nu}|\mu|P_\mu[w^{\nu-\mu}]\Delta^{j-1}.
$$
After replacing $j$ by $j-1$ in the sum, this gives exactly
$$
|\nu|N_{H,\nu}(R)
=-\sum_{0<\mu\le\nu}|\mu|N_{H-1,\nu-\mu}(P_\mu R).
$$
The $L_0$ term vanishes by type. For $\nu=0,\ H\ge1$, the expression vanishes directly. All arguments have the required homogeneous degrees. The input from M84 has degree
$$
s-d+|\nu|-t-Hd=(1-H)d-4+|\nu|.
$$
Consequently scheme-theoretic vanishing of the uncontracted moments implies vanishing of every contracted period, including over nilpotents.

For §5 put $f=U[w^k]\log(\mathcal P/G)$. It is homogeneous of degree $-3$. If $\omega=dx_0\wedge\cdots\wedge dx_3$, Cartan’s formula gives
$$
d(\iota_{\mathrm{Euler}}\iota_{\partial_i}(f\omega))
=-(\partial_if)\Omega.
$$
The contracted form is horizontal of weight zero, hence descends to the projective complement. Differentiate the coefficient, not a multivalued logarithm; the $-G_i/G$ term has zero positive coefficient. This proves precisely
$$
\sum_{\ell\ge0}M_{k-\ell}((\partial_iP_\ell)U)
=-C_k(\partial_iU).
$$
The cutoff $k>3d-4$ is correct because $d-4+k>4(d-2)$. Both this calculation and the Euler identity work over arbitrary analytic coefficient quotients.

The straightening, interpolation avoiding zero evaluations, Krull-intersection argument and division by $t^3$ are valid. The crucial condition is ideal membership, not mere set-theoretic vanishing on the exceptional fiber. The embedded-component example of §6 correctly demonstrates that distinction.

## 2. Remove reducedness and flatness by principalizing the cubic ideal

Here is a stronger sufficient condition, automatic near a **general point of every compressed fixed-marking surface branch**.

Let $J_1$ be the relative one-axis projective critical ideal. Take its normalized blowup
$$
\pi:\widetilde D\longrightarrow \mathbf P(W),\qquad
J_1\mathcal O_{\widetilde D}=\mathcal O_{\widetilde D}(-D).
$$
It suffices that every divisorial component of $D$ dominate the marked base. There is no reducedness assumption on $D_1$, its fibers, or its tuple schemes. The case of identically zero ideal is already M93.

I claim that all recursively constructed moments satisfy
$$
\boxed{M_k\in\overline{J_1}}
\tag{1}
$$
locally on the projective chart. Here the bar denotes integral closure, *not* the radical.

Work at a general smooth point of each divisor component on the normalized blowup, away from the others. Its map to the smooth marked base is submersive, as is that of the ambient space. Every local base tangent field $v$ thus admits a holomorphic lift $V$ tangent to the divisor. Such a lift preserves the full multiplicity of the pulled-back ideal.

The first three moment assertions follow by construction. Suppose the lower moments belong to the pulled-back ideal. The logarithmic Euler identity places $C_k(R)$ in that same ideal. Differentiate upstairs, with $P_k$ provisionally omitted:
$$
V C_k(R)=M_k(vR)+
\sum_{i=1}^{k-1}M_{k-i}((V P_i)R).
$$
The left side is in the ideal because $V$ preserves the divisor with multiplicities. All lower terms are in it by induction. Therefore $M_k(vR)$ is divisible by the pulled-back ideal. Now
$$
(I_b)_d A_{k-4}=(I_b)_{d-4+k}
$$
and the chosen holomorphic left inverses give the desired divisibility after insertion of $P_k$. For $k>d$ no insertion is needed. Normality extends the divisibility from the generic points of these divisors to the entire normalized blowup. This proves (1), by the normalized-blowup characterization of integral closure; see [Lejeune-Jalabert–Teissier](https://arxiv.org/abs/0803.2369).

Integral dependence survives pullback. Thus each nonzero scalar evaluation of a tuple gives membership in $\overline{J_m}$, where $J_m$ is the tuple cubic ideal. Interpolation gives the same for every mixed moment coefficient.

Now principalize $J_m$ on the projective tuple space, and take the product with the radial disc. On this modification all the moment coefficients are in the **actual pulled-back invertible ideal**. Apply the Euler recurrence and M84 upstairs. The pulled-back divided period ideal $I'$ is contained in the pulled-back cubic ideal, and their reductions modulo $t$ coincide by M79. The same radial Nakayama argument gives equality upstairs.

Proper surjectivity gives equality of the **reduced** germs downstairs. In fact the divided ideals have equal integral closures, by the valuative criterion. Literal equality downstairs is not needed.

The generic assertion follows because the normalized blowup is proper over the base; remove the images of its nondominating divisorial components. Alternatively take a log resolution and remove the critical values of all its divisor strata. On the resulting open one can use the lifted logarithmic vector fields everywhere.

**Conclusion:** for $d\ge8$ and every factor degree at least four, the M93-C reduced-cone identification and algebraicity hold near a general point of each fixed rational compressed surface branch, with no critical-scheme flatness or reducedness hypothesis. At special points the finite tests can be weakened to integral-closure membership through $3d-4$.

## 3. The exact first obstruction to scheme-theoretic vanishing

At order four the logarithmic potential is particularly informative:
$$
C_4(1)=-\tfrac14 Q(P).
$$
Indeed $P_2=T(P,P)$, the $P_1P_3$ term is killed by $\lambda$, and the two terms involving $P_2$ combine using its defining equation.

Differentiating in marked-base direction $v$, in an arbitrary moving frame, gives
$$
\boxed{M_4(v)\equiv-\tfrac14\,\partial_v Q(P)\pmod{J_1}.}
\tag{2}
$$
The other differentiated coefficient terms involve the lower moments. In particular, flatness of the Betti marking is not the same assertion as Jacobian-ideal triviality of the quartic deformation.

## 4. Actual counterexample at a nonreduced critical fiber

I found an exact finite-field rank certificate yielding a rational compressed marking with a cusp of its projective quartic, where already $M_4$ fails to vanish on the underlying critical point.

Start on the Fermat surface $G=\sum x_i^{10}$. Write
$$
A=x^{(3,2,2,2)},\qquad B=x^{(0,2,3,4)},\qquad
R=\mathbf C[x]/(x_i^9).
$$
Use the following support of the pole-two functional $\lambda$ in degree 16. For a vector $u$, let $[u]_{10}$ denote coordinatewise least nonnegative residues. Retain the 56 exponent vectors $\gamma\in[0,8]^4,\ |\gamma|=16$ satisfying, for both $h=\gamma$ and $h=(8,8,8,8)-\gamma$,
$$
|[h-u]_{10}|>6+|u|/9
$$
for the six monomial exponent vectors $u$ of
$$
A,\ B,\ A^2,\ AB,\ A^3,\ A^2B.
$$
Set all other functional entries to zero.

For a pure complex $(1,1)$ vector on the Fermat surface, pole reduction gives the following complete formula. For $|\gamma|=10(j+1)-4$, write $\gamma_i=10q_i+r_i$. The value of $L_j(x^\gamma)$ is zero unless $\sum q_i=j-1$ and $r_i\le8$; otherwise it is
$$
\frac{\prod_i\prod_{h=0}^{q_i-1}(\gamma_i-9-10h)}
 {j!\,10^{j-1}}\lambda(x^r).
$$
The capped pole-three terms are of type $(0,2)$ by the Fermat character decomposition and pair to zero.

It follows from the support inequalities that
$$
\begin{aligned}
&A,B\in I_9,\\
&L_2(A^2 R_8)=L_2(AB R_8)=0,\\
&L_3(A^3R_9)=L_3(A^2B R_9)=0.
\end{aligned}
$$
Thus $T(A,A)=T(A,B)=0$, $P_3=0$, and $A$ is a projective singular point of $Q$ with $B$ in its projective Hessian kernel.

Here is the reproducible rank certificate. Order the 56 retained vectors lexicographically in ascending order, numbered from zero. Give their entries the values $(i+11)^7\bmod10009$. Use the capped monomial bases in the following matrix. Its column variables are $X\in R_9,\ T'\in R_8,\ Z\in R_7,\ v\in R_{10}$. Rows are all test monomials $S$ in the indicated degree:
$$
\begin{array}{c|rrrr}
 &X&T'&Z&v\\ \hline
 S\in R_7&\lambda(XS)&0&0&-2L_2(AvS)\\
 S\in R_8&-2L_2(AXS)&\lambda(T'S)&0&3L_3(A^2vS)\\
 S\in R_9&3L_3(A^2XS)&-2L_2(AT'S)&\lambda(ZS)&-4L_4(A^3vS)\\
 S\in R_6&0&0&0&\lambda(vS)
\end{array}
$$
The exact modular ranks I obtained are:
$$
\begin{array}{c|r}
\text{matrix}&\text{rank}\\\hline
(\lambda(R_8R_8))_{165\times165}&165\\
\text{upper-left }501\times501&499\\
\text{whole }585\times771&585
\end{array}
$$
Also $L_3(AB^3)=8091\bmod10009$. These are finite-field calculations, not numerical rank estimates.

The first rank gives compression. Eliminating $T'$ and $Z$ in the second matrix gives rank 94 for the Hessian on $W$, which has dimension 96. Its kernel consists exactly of $A,B$. The third derivative in the projective null direction is $24L_3(AB^3)\ne0$. Thus the projective singular scheme at $A$ has local length two: after solving the nondegenerate transverse gradient equations, the remaining one-variable function starts cubically.

The last matrix is the derivative of the surface Hodge equations, the varying-coefficient membership $A\in I_9$, the defining equation of $T(A,A)$, and the quartic gradient, up to the auxiliary annihilator variable $Z$. All differentiations use the **fixed flat marking** and the actual poles. Full row rank therefore gives submersivity of the critical incidence to flat cohomology. Moreover evaluating the gradient derivative on $A$ kills its $X,T',Z$ terms by the six support vanishings. Consequently some $v\in(I_b)_{10}$ satisfies
$$
M_4(v)=L_4(A^4v)\ne0.
$$
The rank calculation proves this without needing a separate chosen tangent vector.

To preserve the cusp, append the determinant of the projective Hessian to the incidence equations. Its derivative along $B$ is nonzero by the cubic derivative just computed; the other equations vanish in that direction. The augmented incidence still projects submersively to flat cohomology.

Finally, the support space above is stable under Hodge conjugation, since Fermat conjugation exchanges $\gamma$ and $8-\gamma$. Its real form is Zariski dense. Hence the simultaneous rank and nonvanishing opens contain a real witness. The implicit function theorem for the augmented incidence then gives nearby **rational flat markings**, on nearby smooth surfaces, retaining compression, the nonreduced cusp and the nonzero fourth obstruction.

This is specifically a nonreduced **fiber** of the critical scheme. The total relative critical incidence near this witness is smooth but vertical over the marked branch. It does not settle whether the stronger literal ideal membership is automatic for a nonreduced *dominating* total scheme. The integral-closure argument above bypasses that question for the reduced germ.

## 5. Consequence for the cylinder normal cone

The counterexample also rules out removing all persistence hypotheses at arbitrary special points. Use degree ten and any smooth M78 cylinder with factor degrees at least four. Choose a vertical linear form $l$ with nonzero top power in the vertex algebra. The velocity $E=lA$ is cubic-null.

Test the fourth equation against $U=v l^{t-4}$, where $v\in(I_b)_d$ is as above. The lower-order corrections are the scalar-axis corrections times powers of $l$. M84 gives exactly the nonzero scalar multiple
$$
\theta(l^t)M_4(v).
$$
There are no higher contractions at this vertical degree. Moreover this moving test has identically zero normal cubic throughout the geometric family, because its vertical test degree is $t-4$, below the required $t-3$. Hence no change of acceleration or geometric first velocity removes the fourth obstruction.

The cubic-null cone therefore strictly overestimates the actual normal cone at these special rational points. The generic integral-closure theorem and the special-fiber counterexample are compatible.
