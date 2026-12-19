# Referee report on §§4–6, including §5.1

**Verdict:** The proposed equation, the scalar period equation, the singular-fibre list, the integral monodromy identification, and the conic-bundle calculation all check out, conditional on the geometric construction through §3. I found one harmless but definite scalar error in §6: after the indicated substitution, the displayed equation is \(T^2F_t=0\), not \(TF_t=0\).

I also obtained an independent discriminant exhaustion argument which does not use the Heegner-divisor budget, and direct Hessian certificates for all six singular points. The distinction between the prescribed polarized period family and merely an arbitrary polynomial of shape (6) is essential throughout.

No files were changed.

## 1. The geometric input and the Hodge section

Write \(t=t_*x\). I assume from §§1–3 that (6) is a presentation of the **actual polarized row-II family**, with the asserted ADE charts, the order-three multiplication determinant at infinity, and the prescribed integral variation. The monomial shape alone, without that identification, would not imply the period restrictions or integral monodromy.

The residue transformation rule is
\[
 \omega_{F(M\mathbf X)}=(\det M)^{-1}M^*\omega_F,
 \qquad
 \omega_{\gamma F}=\gamma^{-1}\omega_F.
\]
At zero the coordinate change has determinant \(u^{-4}\), and the equation is multiplied by \(u^3\). Consequently
\[
 \omega_t=u^{-1}\omega_{\mathcal F_u}.
\]
At infinity the determinant is \(v^{-18}\) and the equation is multiplied by \(v^{24}\), giving
\[
 \omega_t=v^6\omega_{\mathcal G_v}.
\]
For the complete intersection \(Q-dU=U^2-G=0\), elimination contributes the factor
\[
 \frac{1}{-d}\cdot d^2=-d
\]
to the comparison with the quartic residue. Thus the complete-intersection frame is a unit times \(d\,\omega_{\mathcal G_v}\), with \(\operatorname{ord}_v d=3\). The geometric frame has
\[
 \omega_t=v^3(\text{unit})\,\Omega_{\mathrm{CI}}.
\]

These identities independently recover the orbifold Hodge degree:
\[
 \deg_{\mathrm{orb}}F^2=-\frac1{21}+\frac3{14}
 =\frac16.
\]
On the order-28 marked disc at infinity, write \(v=w^2\); the residue has order six in \(w\). The limiting multiplier is therefore \(-6\bmod28=22\). At zero the multiplier is \(1\bmod21\). In particular the signs agree with the stated row, not its dual under a reversed period convention.

The upper extension has degree
\[
 \frac16+\frac1{21}+\frac{11}{14}=1.
\]
More precisely, \(\omega_t\) itself is an upper generator at every finite point, and has an ordinary simple zero at infinity: there the upper frame is \(w^{-22}\Omega\), whereas the section is \(w^6\Omega\). Its upper divisor is exactly \([\infty]\). This also verifies the normalization used later in the manuscript.

For the extension conventions, see [Fujino–Fujisawa, §2.14 and Theorem 2.15](https://arxiv.org/pdf/2304.00672).

## 2. Exact exponents, jumps, and the Wronskian

The active spectra are independently recovered from the explicit polynomials. For \(S=D+D^{-1}\),
\[
 D^{-2}p(D)=S^2+bS+c-1.
\]
Its two roots are \(2\cos(2\pi/21)\) and \(2\cos(16\pi/21)\), by the cosine addition and product identities. Together with \(D^3-1\), this gives the zero fractions
\[
 0,\ \pm1/21,\ \pm7/21,\ \pm8/21.
\]
The infinity fractions of \(B\) are \(1/2,\pm1/4,\pm3/14,\pm5/14\). In particular the stated top characters agree with [Fedorov, Proposition 2.1 and Theorem 3](https://arxiv.org/pdf/1505.01704).

The dimension-seven assertion needs no assumption that a companion cyclic vector is the holomorphic section. Indeed, an invariant proper subspace for \(A,C\) either contains \(e_0\), hence the full cyclic basis, or lies in \(\ker(C-1)\). In the latter case \(A=B\) on the subspace, impossible because their spectra are disjoint. The span of the marked Hodge line is therefore the whole active constituent.

A positive-loop eigenvalue \(e^{2\pi i\theta}\) gives scalar exponents congruent to \(-\theta\) modulo one. The lower bounds just proved then give the following exact data:

| Point | Downstairs exponents | Holomorphic upstairs jumps |
|---|---|---|
| \(0\) | \((-1,0,1,7,8,13,14)/21\) | \(0,1,2,8,9,14,15\) |
| \(\infty\) | \((6,7,10,14,18,21,22)/28\) | \(0,1,4,8,12,15,16\) |
| \(t_*\) | \(0,\tfrac12,1,2,3,4,5\) | \(0,1,2,4,6,8,10\) |

Here “holomorphic upstairs” means in a generating holomorphic frame, not the meromorphic downstairs residue. At the reflection, the six invariant solutions can be adapted by their even Taylor coefficients; the odd solution starts in odd degree.

There are two equivalent degree checks.

* The scalar Wronskian, as a \(21\)-differential with finite determinant character, has degree \(-42\). The three lower bounds for its orders are respectively \(-19,-35/2,-11/2\), which sum to \(-42\).
* On the orbicurve of orders \((21,2,28)\), the canonical degree is \(5/12\). The holomorphic Wronskian is a section of
  \[
  \det V_{\rm act}\otimes(F^2)^{-7}\otimes K_{\rm orb}^{21}
  \]
  and has degree
  \[
  21\cdot\frac5{12}-7\cdot\frac16=\frac{91}{12}.
  \]
  Its forced upstairs orders are \(49-21=28,\ 56-21=35,\ 31-21=10\), yielding
  \[
  \frac{28}{21}+\frac{35}{28}+\frac{10}{2}
  =\frac{91}{12}.
  \]

Thus all the indicated orders are attained. There are no extra Wronskian zeros, including at the three exceptional nodal values with trivial monodromy. At each ordinary point the adapted jumps are exactly \(0,\ldots,6\).

Equivalently, the ordinary scalar Wronskian is, up to a nonzero constant and a choice of square root,
\[
 W(t)=t^{-19}(t-t_*)^{-11/2}.
\]
The nonzero leading Vandermonde follows from the distinct adapted orders.

The passage to (8) is sound. In the \(D=t\partial_t\) basis the Cramer quotients are regular at both endpoints because the leading matrices there are powers of distinct exponents. At \(t_*\) the even jets through order five form an invertible block; in the remaining row the denominator has order \(1/2-6\), and replacement by the seventh derivative decreases the possible order by at most one. No other poles occur. Multiplying the monic equation by \(1-t/t_*\) leaves polynomial coefficients of degree at most one, and the two indicial polynomials determine them uniquely. The sign at infinity is correct because \(D=-(1/t)\partial_{1/t}\).

This proves (8) for the geometric Hodge generator, without assuming it a priori.

## 3. The tetrahedral period computation

### 3.1. Exponent lattice and contour

In the manuscript’s order,
\[
 M=\begin{pmatrix}
 0&0&3&1\\
 0&3&1&0\\
 1&0&0&3\\
 3&0&1&0
 \end{pmatrix},\qquad \det M=84.
\]
The projective torus map has determinant \(21\): subtract the fourth row from each of the first three and delete the \(W\)-column. Thus it is indeed an étale isogeny of degree 21 up to translation.

I checked all eight table rows independently. For any exponent vector \(I=(i_X,i_Y,i_Z,i_W)\), the calculation can be reproduced from
\[
 \begin{aligned}
 m_4&=(27i_X-i_Y+3i_Z-9i_W)/4,\\
 m_3&=21i_X-3m_4,\qquad m_2=7i_Y,\\
 m_1&=21i_W-3m_3.
 \end{aligned}
\]
This yields exactly the listed \(m_j\); also \(M^tp=\mathbf1\) for \(p=(3,7,6,5)/21\).

The contour argument is legitimate on the compact K3 surfaces. The product of the two commutator loops has vanishing winding in every \(y_i\); the small \(\rho\)-circle about 1 also has zero winding about zero. Thus a single-valued lift of the parametrized contour exists. At the central fibre its intersection with \(\rho=1\) lies in the smooth torus part, by the étale coordinates. For small \(u\), the implicit function theorem supplies the unique nearby root in the \(\rho\)-disc uniformly along the compact contour. The tube integral is consequently the residue period of a continuously transported compact cycle. No assertion that the central quartic is smooth everywhere is needed.

The use of an immersed or multiply traced contour causes no problem: it is its pushforward as a cycle which is integrated.

### 3.2. Signs and normalization

For a term indexed by \(n\), let \(N=1+\sum n_j\). Homogeneity gives \(\sum_i\beta_i=N\). The \(\rho\)-integral has integrand proportional to
\[
 \frac{\rho^{N-\beta_4-1}}{(1-\rho)^N}\,d\rho.
\]
Its residue and the phase of the negative \(y_i\) contribute
\[
 (-1)^N e^{\pi i(N-\beta_4)}
 \frac{\Gamma(N-\beta_4)}
 {(N-1)!\Gamma(1-\beta_4)}.
\]
The two remaining integrals are the Pochhammer versions of
\[
 B(\beta_1,\beta_2+\beta_3)B(\beta_2,\beta_3).
\]
The relevant continuation is [DLMF 5.12.12](https://dlmf.nist.gov/5.12.E12). The two signs involving \(N\) cancel. Reflection leaves the factor
\[
 e^{-\pi i\beta_4}\sin(\pi\beta_4)
 \frac{\prod_i\Gamma(\beta_i)}{\pi(N-1)!},
\]
apart from the four Pochhammer factors and the fixed determinant and orientation. Multiplication by the multinomial coefficient cancels \((N-1)!\).

There is no hidden sign depending on the integer parts of the \(\beta_i\). A different logarithmic lift contributes a phase depending only on their fractional parts, and \(e^{-\pi i\beta_4}\sin(\pi\beta_4)\) is itself periodic under integral shifts.

For clarity, the five relevant fractional numerators, with denominator 21, are:

| \(k\) | \(\beta_1,\beta_2,\beta_3,\beta_4,\beta_2+\beta_3\) modulo one |
|---|---|
| 0 or 21 | \(3,7,6,5,13\) |
| 3 | \(15,7,9,11,16\) |
| 5 | \(9,14,18,1,11\) |
| 6 | \(6,7,12,17,19\) |
| 11 | \(12,14,3,13,17\) |

In particular none of the monodromy factors vanishes, and no gamma denominator has been divided out at a problematic integer. Formula (9) is exactly the resulting rational coefficient test. The factors at orders zero and 21 are identical, not merely proportional by an undetermined phase.

### 3.3. Independent finite sums

I evaluated the finite sums by rational factor cancellation. The numbers of tuples at \(k=0,3,5,6,11,21\) are respectively
\[
 1,\ 4,\ 8,\ 14,\ 63,\ 673.
\]
The first three sums reproduce all printed coefficients:
\[
\begin{aligned}
12S_3={}&-35+12dg+8g^3,\\
252S_5={}&-469d-12d^2g-147g^2+260dg^3+104g^5,\\
3780S_6={}&-5691-544d^3-18816dg+2112d^2g^2\\
 &\quad-4928g^3+11088dg^4+3696g^6+22680e.
\end{aligned}
\]

Here is an integer certificate for the larger sums. For each tuple put \(z=(3,7,6,5)+\sum n_jm_j\), \(h_i=\lfloor z_i/21\rfloor\). Besides the factors \((-b_j)/l\) for \(1\le l\le n_j\), use the factors
\[
 \begin{cases}
 (z_i-21l)/(21c_i),&1\le l\le h_i,\quad h_i>0,\\
 (21c_i)/(z_i+21l),&0\le l<-h_i,\quad h_i<0.
 \end{cases}
\]
Cancel prime factors in each resulting term before summing.

For the rejected branch replace \(d\) by \((-55/12)/g\) and multiply the whole sum by \(g^4\); for the retained branch use \(d=g^2\). The remaining powers reduce by \(g^3=G\). The common denominators of the individual reduced terms, and the resulting signed sums of their scaled numerators, are:

| Sum | Common denominator | Scaled numerator |
|---|---:|---:|
| \(g^4S_{11}\), \(G=45/4\) | \(2^7 3^{10}7^3=2592487296\) | \(-7048024625880\) |
| \(S_{21}\), \(G=7/4\) | \(2^9 3^{12}7^8=1568589623419392\) | \(-512128449980\) |

Reducing gives exactly the two fractions in the manuscript. I additionally checked that for the retained branch the forbidden sums \(S_{11},S_{12},S_{17},S_{18},S_{20}\) vanish. For example, the nonforbidden sums \(S_9=-77/5832\) and \(S_{14}/g^2=-5797/1592136\) do not vanish.

The forbidden orders \(3,5,6,11\) follow from the upstairs jumps, since the entire local expansions have support in the corresponding residue classes modulo 21. This use of the **whole** support, not just seven leading terms, is justified by finite semisimple monodromy.

### 3.4. Determination of the constants

From \(S_3=0\), \(g\ne0\) and \(12dg=35-8G\), \(G=g^3\). Multiplying \(252S_5\) by \(12g\) and substituting yields
\[
 -56(16G^2-208G+315).
\]
Thus the only candidates are \(45/4,7/4\). The first gives \(dg=-55/12\), \(e=7245913/5511240\), and
\[
 g^4S_{11}=-13984175845/5143824\ne0.
\]
The second gives \(d=g^2,\ e=-1/8\) and
\[
 S_{21}=-155465/476171136.
\]

For the Frobenius quotient the independent integer products are
\[
 \frac{Q_0(-1/21)}{P_0(20/21)}
 =
 \frac{14\cdot62\cdot17\cdot59\cdot38\cdot26\cdot50}
 {84\cdot80\cdot76\cdot52\cdot48\cdot28\cdot24}
 =\frac{155465}{3096576}.
\]
The recurrence is \(S_{21}=Q_0(-1/21)/(t_*P_0(20/21))\). It follows that
\[
 \boxed{t_*=-19683/128.}
\]

Finally \(Y\mapsto Y/g^2\) changes the respective coefficients to \(1,\ g^{-3}=4/7,\ g^{-6}=16/49\). This proves (1), independently of the choice of cube root.

The logical direction matters: the period computation fixes the coefficients of the actual family already constructed in (6). It would not suffice to identify an arbitrary quartic family with the integral row solely from a matching scalar differential equation.

## 4. Singularities: direct substitution and Hessians

I checked (12) in the cubic field, including the distinction between the normalized and unnormalized quartics.

Here are reproducible integer calculations with small intermediate coefficients. Write
\[
 s=1/t,\quad y=4Y/7,\quad q=X^2+Z,
\]
and represent a cubic-field element by its coefficients in \(1,\theta,\theta^2\). Reduce products using
\[
 \theta^3=1+2\theta-\theta^2,\qquad
 \theta^4=-1-\theta+3\theta^2.
\]
Set \(x=LX,\ b=L^2y,\ z=L^2Z,\ c=L^3s,\ Q=x^2+z\). The two columns of (12) become

| | \(L=27\) | \(L=16\) |
|---|---|---|
| \(x\) | \((-6,4,2)\) | \((-110,28,49)\) |
| \(b\) | \((-48,16,32)\) | \((109762,-27106,-48846)\) |
| \(z\) | \((180,-36,-108)\) | \((-12000,2960,5336)\) |
| \(c\) | \((-128,0,0)\) | \((125653498,-31033863,-55921075)\) |
| \(Q\) | \((228,-56,-120)\) | \((443,-113,-201)\) |

The following four integral combinations all reduce to \((0,0,0)\) in both columns:
\[
\begin{aligned}
 &24L^2Q^2+48LxzQ-24z^3+14L^2b(4Q+b)+3L^2(8x-L)c,\\
 &4LxQ+2zQ+4x^2z+7Lxb+Lc,\\
 &2L(Q+b)c+3b^2z,\\
 &12L^2zQ+12Lxz(Q+z)-18z^3+21L^2zb-7L^2b(Q+b).
\end{aligned}
\]
These are the equation and derivatives after using the \(y\)-derivative to remove the \(1/s\) terms. The substitutions are reversible here since \(z,s\ne0\).

The scaled base derivative \(24L^4 t F_t\), with differentiation before substitution, is
\[
 -28b(Q+b)-3(8x-L)c.
\]
It reduces to \((209536,-50432,-94208)\) in the first column and zero in the second. Thus the incidence total is smooth in the first case and singular in the second.

For a compact nondegeneracy certificate, reduce at \(29,\theta=3\). The cubic vanishes there, and every required denominator is a unit. In coordinates \(X,y,Z,s\) the results are:

| Column | \((X,y,Z,s)\bmod29\) | \(F_s\) | Three-variable Hessian determinant | Four-variable Hessian determinant |
|---|---|---:|---:|---:|
| First | \((17,14,7,16)\) | 24 | 11 | 12 |
| Second | \((6,19,15,1)\) | 0 | 18 | 6 |

For reproduction the fibre Hessian entries in upper-triangular order are
\[
 12X^2+4Z+12XZ+7y,\quad 7X,\quad
 4X+2q+2Z+4X^2,\quad
 \frac72+\frac{21yZ}{2s},\quad
 \frac72+\frac{21y^2}{4s},\quad 2+4X-6Z.
\]
The last column of the total Hessian is
\[
 \left(1,-\frac{21y^2Z}{4s^2},-\frac{7y^3}{4s^2},
 \frac{7y^3Z}{2s^3}\right)^t.
\]
Nonvanishing at this one reduction proves nonvanishing in the cubic field and therefore for each conjugate. This proves directly that all six surface singularities are ordinary nodes and all three singularities of the incidence total amongst them are ordinary threefold nodes.

The three reciprocals in the second column are distinct. In fact \(h=4096/t_\theta\) has polynomial
\[
 h^3-128388982h^2-3803824453h-10604499373.
\]
The trace, second elementary symmetric function and norm follow by the two substitutions \(\theta\mapsto\theta^2-2,\ 1-\theta-\theta^2\). Nonrationality and cubic degree ensure that these are three distinct finite nonzero values disjoint from the first column.

## 5. Exhaustion and the ordinary discriminant

The manuscript's exhaustion proof works. The coarse relation really is
\[
 108\lambda=H_n+14H_h+78H_u
\]
by [Laza–O'Grady, (4.1.7)](https://arxiv.org/pdf/1607.01324); their §5.3, particularly Proposition 5.3.3 and (5.3.7), confirms the branch-divisor convention. On marked discs a generic root hyperplane pulls back with multiplicity two. The Weyl deformation chart is supplied by [Alexeev–Engel, Theorem 5.5 and proof](https://arxiv.org/html/2505.22557v4#S5).

The two endpoint lower bounds sum to
\[
 \frac{18}{21}+\frac{60+168}{28}=9.
\]
The three nodes at \(1\) cost 3, and the remaining three, with trivial marked monodromy, cost 6. This uses precisely all 18. Thus no further points or higher contacts occur. The local smoothing orders are one and two respectively, agreeing with the direct Hessian calculations.

### Independent exhaustion without the Heegner budget

There is also an elementary discriminant verification which I recommend as an optional second certificate.

Let \(\Delta\) denote the ordinary quartic discriminant. It has coefficient degree 108 and coordinate determinant weight 108. See [Busé–Dedieu, Definition 2.2 and Proposition 2.6](https://arxiv.org/html/1811.10692v3) and [Busé–Jouanolou, Proposition 4.13](https://arxiv.org/html/1210.4697#S4.Thmprop13).

**Zero.** Use (6) before the final \(Y\)-rescaling. Near each cusp put \(X=1,\ Y=Y_0+\cdots\), \(Y_0^3=-2\). The \(Y,Z\) Hessian block is invertible. Solve those two critical equations and substitute \(W=uw\); the leading remaining equation divided by \(u^3\) is
\[
 w^3+gY_0^2w^2+2dY_0w+1.
\]
Its discriminant, with \(d=g^2,\ g^3=7/4\), is
\[
 49+196-28-27-126=64.
\]
Consequently each \(A_2\) contributes exactly six to the discriminant order in \(u\). The central equation has no other singularities: in the torus this follows from invertibility of \(M\), and the coordinate hyperplanes leave just \(Z=W=0,\ Y^3+2X^3=0\) by the partials. Thus
\[
 \operatorname{ord}_u\Delta(\mathcal F_u)=18,\qquad
 \operatorname{ord}_0\Delta(F_t)=\frac{18+108}{21}=6.
\]

**Infinity.** In the normalized equation complete the square exactly by putting
\[
 Q_v=q+v^2XZ+v^4(YW-Z^2/2).
\]
Then \(\mathcal G_v=Q_v^2-v^6G_v\), where
\[
 G_v=2XZ(YW-Z^2/2)+W^4/8-16Y^3Z/49
 +v^2\big((YW-Z^2/2)^2-4Y^2W^2/7-XW^3\big).
\]

First, universally for a quadric \(Q\) and quartic \(G\),
\[
 \Delta(Q^2-\epsilon G)=\epsilon^{68}H(Q,G,\epsilon),
\]
with \(H\) polynomial. To see the exponent, take \(Q,G\) general and consider the pencil through \(Q^2\). Its incidence has Euler characteristic \(4+\chi(Q\cap G)=4-16=-12\), since the smooth \((2,4)\) curve has genus nine. Away from \(Q^2\), a general such line meets the reduced discriminant transversely at ordinary one-node quartics, by generic projection in characteristic zero. If their number is \(m\), its Euler characteristic is \(4+24-m\), so \(m=40\). The remaining multiplicity is \(108-40=68\). Polynomial divisibility follows by density.

This gives at least \(408\) in the \(v\)-order. There is another contribution of at least 30 from the cone vertex. In the complete intersection \(Q_v-v^3U=U^2-G_v=0\), use \(Y=1\). At \(v=0\) solve for \(Z\) using the nonzero linear coefficient. Writing \(D_0=16/49-2XW+XZ^2\), the resulting central equation, up to a unit, is
\[
 D_0X^2-WU^2+W^5/8=0.
\]
Absorbing \(\sqrt{D_0}\) into \(X\) gives exactly \(D_6\).

Assign weights \((5,8,2,4,2)\) to \((X,Z,W,U,v)\). The two equations have weighted orders at least 10 and 8, respectively; elimination of \(Z\) preserves the lower bound 10 for the first. At \(v=0\) the leading weighted polynomial has isolated critical point with Milnor number six, as is seen from the basis \(1,W,W^2,W^3,W^4,U\) of the critical algebra.

Hence the six nearby critical values, counted with multiplicity, are \(O(v^5)\). Explicitly, if the weighted sizes of critical points were not \(O(|v|^{1/2})\), rescaling by the largest of \(|X|^{1/5},|U|^{1/4},|W|^{1/2}\) would give a nonzero critical point of the leading polynomial at \(v=0\), impossible. The local critical-value norm therefore vanishes to order at least 30.

This local norm divides \(H(Q,G,d^2)\) in the universal complete-intersection deformation \(Q-dU,\ U^2-G\): off \(d=0\) the assertion is the ordinary local discriminant identity, with generic multiplicity one, and neither the local norm nor the residual universal discriminant has \(d=0\) as a component. This last qualification is important when removing the ubiquitous double-quadric factor.

It follows that
\[
 \operatorname{ord}_v\Delta(\mathcal G_v)\ge408+30=438.
\]
But the coordinate and equation scalings give
\[
 \Delta(\mathcal G_v)=v^{648}\Delta(F_{v^{-14}}).
\]
The highest Laurent exponent of \(\Delta(F_t)\) is consequently at most \((648-438)/14=15\). Its lowest exponent was six. There are at most nine discriminant zeros in \(\mathbf G_m\), counted with multiplicity.

The six directly verified nodes already contribute precisely \(3+2\cdot3=9\), by the Hessian and base-derivative test. This proves exhaustion independently and establishes the claimed factorization
\[
 \boxed{\Delta(tF_t)\doteq
 t^{114}(t-t_*)^3\prod_\theta(t-t_\theta)^2.}
\]
The homogeneous degree on the base is \(2\cdot108=216\), leaving \(216-114-3-6=93\) at infinity.

## 6. Integral monodromy and the cubic action

The identification of the integral representation is valid precisely because the coordinate descent through §3 and the coefficient determination in §5 were performed on the prescribed marked family. Neither the coincidence of local spectra nor the scalar differential equation alone would establish this.

The lattice formula in (13) agrees with the unscaled trace and dyadic radical lift of `research/proofs/ix-quartic-return.md` §1 and `research/proofs/ix-quartic-age.md` §2. At odd primes the different is \((\pi)^2\); at 2 the radical is the fixed line of \(A\) generated by \(f/(D-1)\) modulo 2. The half-line enlargement is the unimodular odd lattice, and passing to its even kernel gives the discriminant-four complement.

For the three coefficient vectors
\[
 u_1=1-a^2,\quad u_2=1-a,\quad u_3=2-a^2,
\]
I find
\[
 \big(\operatorname{Tr}(u_i u_j/\pi^2)\big)_{ij}=I_3.
\]
This is directly reproduced by \(1/\pi=(4+3a+a^2)/7\) and the trace row \((3,-1,5)\). Therefore \(r_i=u_i e_0/\pi\) are orthogonal roots, and
\[
 \prod_{i=1}^3s_{r_i}(v)
 =v-\sum_i\operatorname{Tr}G(v,r_i)r_i
 =v-G(v,e_0)e_0.
\]
They are exactly the three vanishing-root lines at \(1\). Each root reflection fixes the discriminant group. The odd-order \(A\) fixes it as well since its automorphism group has order two. Thus the representation extends over the degree-four glue fixing \(h\). The order-two smoothing at each \(t_\theta\) has local monodromy the square of a nodal reflection, hence the identity, in agreement with the original extension.

For (14), the \(D^{-1}\) coefficient of \(g/f\) is
\[
 (1+a+b)-b=1+a.
\]
Consequently \(P_-AP_-=(1+a)P_-\). Also
\[
 S(v)=\sum_{j=0}^6 G(v,e_j)e_j
\]
has invertible matrix \(G\) over \(E\). The numerator in (14) is therefore exactly \(m_a S\). This proves the formula as a rational operator on primitive cohomology. Its self-adjointness follows from the trace pairing, and it preserves the Hodge line in the active constituent and its conjugate, hence their orthogonal complement. It is a single-valued Hodge action even though the individual meridians need not preserve a given Hodge decomposition.

The very general field statement also checks out. Absolute irreducibility makes the period span the active seven-space, and each nonzero rational vector has nonzero active projection. Countably many proper hyperplanes therefore exclude precisely the possible generic rational algebraic classes. At a Picard-one fibre the transcendental Hodge structure is simple. Its endomorphism field contains \(E\) and has degree dividing 21. The only possible larger degree is 21; the adjoint involution is trivial by odd degree, so the \((2,0)\) and \((0,2)\) characters coincide, impossible in the one-dimensional eigenspaces of a field of degree 21. This yields exactly \(E\).

**An integrality caution worth retaining:** multiplication by \(a\) is rational on \(L\), not generally integral. For an explicit check let
\[
 v_0=\frac{f(A)}{2\pi(A-1)}e_0
\]
with the polynomial division performed first. Its form on coefficients is \(3\operatorname{Tr}(a^2uv/\pi^2)\), since \(f'(1)g(1)=12a^2\). For \(v=(7-2a-3a^2)v_0\) one obtains
\[
 [v,v]=6,\qquad [av,av]=3.
\]
Thus \(v\in L\) but \(av\notin L\). The manuscript correctly restricts its claim about \(m_a\) to rational cohomology.

The cycle realizing the action requires the separate argument in IX.32a and IX.32c; the equation and monodromy word are not substitutes for it.

## 7. The conic calculation and its scope

The sole definite correction I found is in `research/proofs/ix-quartic-pencil.md`, line 249. With \(Z=1,\ u=X,\ r=W,\ t=Tr^3,\ Y=V/(Tr)\), direct substitution gives
\[
 F_t=(u^2+r)^2+2u(u^2+r)-r
 +\frac{2V(u^2+r)+u-r/8}{T}
 +\frac{4V^2/7+16V^3/49}{T^2}.
\]
Thus replace “The equation multiplied by \(T\) is” with **“The equation multiplied by \(T^2\) is.”** The displayed polynomial and subsequent identity need no alteration.

Put \(P=T^2F_t\). Completing the squares with the manuscript's \(H,J\) gives
\[
\begin{aligned}
 H^2+\frac{T}{8}J^2-P
 ={}&2T(2V-T)^2-\frac{16}{49}V^3\\
 &+\frac{19}4T^2-10TV+\frac37V^2
 +\frac{83}{32}T-\frac18V+\frac1{256}.
\end{aligned}
\]
This is exactly twice the printed \(D\).

I independently multiplied the conjugate factors after multiplying each by 56. In descending monomial order
\[
 (T^3,T^2V,TV^2,V^3,T^2,TV,V^2,T,V,1)
\]
the coefficients of \(56^3D\) are
\[
 (175616,-702464,702464,-28672,
 417088,-878080,37632,227752,-10976,343).
\]
The cubic-field nonconstant coefficients cancel identically. Dividing by \(56^3\) gives the displayed expansion. The inverse coordinate change is correct, on \(Tr\ne0\).

In the projective conic coordinates the matrix is \(\operatorname{diag}(1,T/8,-2D)\), so the affine discriminant is proportional to \(TD\), not merely \(D\); the manuscript correctly describes \(D\) as a cubic factor. In fact the generic conic is nonsplit over \(\mathbf C(T,V)\): at any one of the three lines, \(-T/8\) remains nonsquare in the residue field, while \(2D\) has valuation one, impossible for a norm in the resulting unramified quadratic extension. Adjoining \(\sqrt T\) splits the conic over \(\mathbf C\) and gives the stated rational threefold. If a rational cover over \(\mathbf Q\) is desired, adjoining \(\sqrt{-2T}\) instead makes the same factorization rational over \(\mathbf Q\).

On a smooth projective generic conic there are two distinct points at infinity, and \(J\) has a simple pole at each. In
\[
 r=(H-V+1/16)/T-u^2-u+1/2,\qquad
 u=J+4(2V-T-9/8),
\]
the quadratic term cannot cancel at either simple pole of \(J\). Thus \(r\) has exactly two double poles and degree four. For general \(s\), the three values \(r^3=s/T\) are distinct regular values of this degree-four function. The cover \(w^2=Tr^3-s\) has twelve simple branch points and poles of order six, hence
\[
 2g-2=2(-2)+12,\qquad g=5.
\]
The relative-square constraint \(T_1r_1^3=T_2r_2^3\) is correct and is not a free conic parametrization.

Finally, the support qualification is mathematically sound. Resolving a generically finite rational cover from a rational threefold and applying push-pull gives coniveau one in degree three via the blowup formula, not a result about the moving twist. For the degree-four support statement, [Weber, *Pure homology of algebraic varieties*, Theorems 1.1–1.2](https://arxiv.org/html/math/0302340v2) gives directly that the pure homology of a proper support is the image from a resolution of its components. Only codimension-one and codimension-two components can contribute in degree \(2n-4\); a splitting of pure Hodge structures and Lefschetz \((1,1)\) make these contributions algebraic.

**Conclusion:** §§4–6 substantively establish what they claim under the prescribed geometric input. The exact normalization, the two rejected/retained coefficient branches, all six singular points and their different smoothing orders, and the rational cubic monodromy word survive independent verification. The only necessary textual repair is \(T\mapsto T^2\) in the introductory sentence of the conic computation.
