# IR11 · Extension of the singular support obstruction

This is the independent TwistRef construction, retained verbatim for verification. Use exactly the parameter space and notation of [IR7](iv-twist-six.md); a further dense Zariski open is taken. Its conclusion concerns arbitrary divisors up to a fixed twist, not a uniform exclusion of every twist.

## Twist seven: a concrete extension

I obtain an exclusion at twist seven as well, using a first-order incidence argument at Fermat rather than the same five-monomial deformation.

Take \(B\ge7\) and retain the previous opens. The boundary argument now gives \(W\) of coefficient degree eight, with
\[
WF=AF+CG,\qquad \deg A=7,\quad\deg C=6.
\]
At Fermat, multiplication against \(R_6^-\) has zero annihilator in both \(R_7\) and \(R_8\): the remaining capacities in each block are at least four, admitting a multiplier of block degrees \((3,3)\). These are open conditions. The two restrictions therefore give
\[
G=LF,\qquad [L^2F]=0,
\]
where \(L=\sum l_i\partial_i\) is quadratic, nonzero modulo linear multiples of the Euler field. Equivalently,
\[
\sum_{i,j}F_{ij}l_il_j=\sum_i M_iF_i
\]
for cubic \(M_i\). This condition is well-defined modulo radial fields by Euler’s identities. Its projectivized incidence has closed image over the smooth family.

### Limiting fields

Put \(F_0=\sum x_i^6\), \(F_t=F_0+tQ\), with \(Q\in S_6^+\) to be chosen. Normalize the fields in a fixed complement to radial fields. Along any sequence of solutions approaching zero, pass to a limit \(l,M\); the cubic-field map \(M\mapsto M F_0\) is injective, so the \(M\)'s remain bounded.

Write uniquely
\[
l_i=x_i b_i+r_i,\qquad b_i\text{ linear},\quad r_i\text{ independent of }x_i.
\]
Comparison modulo \((x_i^5)\) forces each \(r_i^2\) to be a combination of pure fourth powers: all other monomials in \(x_i^4r_i^2\) occur in no other summand. A square with that property is either zero or a single pure fourth power, as follows by restriction to two variables. Comparison of \(x_i^4x_j^4\) then forces the nonzero remainders to form disjoint pairs
\[
r_i=c_i x_p^2,\qquad r_p=c_p x_i^2,\qquad c_i^2+c_p^2=0.
\]
There are \(m\le3\) pairs. The limiting cubic field is
\[
M_i=5(x_i b_i^2+2b_i r_i).
\]
Modulo simultaneous addition of a linear form to all \(b_i\), the projective parameter dimension for each pairing and sign choice is at most \(29+m\).

### First-order obstruction

Reduce the original equation modulo \((x_i^4)\). The entire Fermat contribution vanishes for **every** field, so division by \(t\) before passage to the limit gives the necessary condition
\[
\Phi_l(Q):=\sum Q_{ij}l_il_j-\sum Q_i M_i=0
\quad\text{in } A_8,\qquad A=\mathbf C[x]/(x_i^4).
\]

For a degree-six input monomial \(x^\alpha\), expanding gives, modulo \(A\),
\[
\frac{\Phi_l(x^\alpha)}{x^\alpha}=
-\sum_{i<j}\alpha_i\alpha_j(b_i-b_j)^2
+2\sum_i\alpha_i\frac{r_i}{x_i}
 \sum_j\alpha_j(b_j-b_i)
+2\sum_{i<j}\alpha_i\alpha_j\frac{r_ir_j}{x_ix_j}.
\]
Here the notation records exponent shifts, not division in \(A\); the \(r_i^2\) terms vanish.

The following rank bounds on \(\Phi_l:S_6^+\to A_8\) suffice. For any lexicographically extremal shift, distinct surviving input monomials with nonzero coefficient yield distinct leading output monomials, hence independent columns.

**Two or more pairs.** Choose \(i,j\) from different pairs, with partners \(p,q\). Minimize the \(i\)- then \(j\)-exponent. The extremal shift is
\[
-e_i-e_j+2e_p+2e_q
\]
with coefficient \(2c_ic_j\alpha_i\alpha_j\). The surviving inputs have \(\alpha_i,\alpha_j\in[1,4]\), \(\alpha_p,\alpha_q\in[0,1]\), and the remaining exponents in \([0,3]\). After subtracting \(e_i+e_j\), their total count is
\[
[z^4](1+z)^6(1+z^2)^4=81.
\]
The parity difference has absolute value
\[
\left|[z^4](1-z^2)^3(1+z^2)^4\right|=3.
\]
Thus rank is at least \(39>32\).

**Zero or one pair, with a varying unpaired column.** Suppose \(k\) is unpaired and the coefficients \(a_i=[x_k]b_i\) are not all equal. Maximize the \(k\)-exponent. The shift \(2e_k\) has coefficient
\[
P(\alpha)=-\sum_{i<j}\alpha_i\alpha_j(a_i-a_j)^2.
\]
The input bounds are \(\alpha_k\le1\), all others at most three.

If unequal \(a_i,a_j\) occur in the same block with \(i,j\ne k\), fix all other exponents. For \(\alpha_i+\alpha_j=2,3,4\), respectively, the coefficient is a genuine quadratic in \(\alpha_i\), giving at least \(1,2,1\) nonzero splits. The numbers of admissible remaining assignments, including parity, are respectively \(12,6,6\). This yields 30 columns, plus the separate input \(\alpha_i=\alpha_j=3\), giving rank at least 31.

Otherwise the rows other than \(k\) are constant within each block. If the two block values differ, take \(\alpha_k=0\) and block totals two and four, respectively, with two in \(k\)'s block: 36 nonzero columns. If the two values agree, take \(\alpha_k=1\): 50 nonzero columns. Hence rank exceeds the parameter dimension, at most 30.

**One pair, all unpaired columns constant.** Write the pair as \(i,p\). Modulo radial fields only columns \(i,p\) remain, so the projective parameter dimension is at most ten.

Suppose the \(p\)-column varies among rows other than \(p\), swapping \(i,p\) if necessary. Minimize the \(i\)-exponent. The shift \(-e_i+3e_p\) has coefficient
\[
2c_i\alpha_i\sum_{j\ne i,p}\alpha_j(a_j-a_i),
\qquad a_j=[x_p]b_j.
\]
Here \(\alpha_p=0\), \(1\le\alpha_i\le4\), and the four remaining entries \(\beta\) satisfy \(0\le\beta_j\le3\), \(2\le|\beta|\le5\). Their sum on the block opposite \(i\) must be even; denote this index set by \(C\), of size two or three.

Any nonzero linear form in these four entries is nonzero on at least twelve admissible inputs. Indeed, select a variable \(f\) with nonzero coefficient. If \(f\notin C\), fixing the other entries to sum two with even \(C\)-sum gives at least four assignments, each with four possible \(f\)-values. If \(f\in C\), fixing the others to sum two gives six assignments with two possible \(f\)-values; sums one and three with the appropriate parity give at least six further assignments with two possible values. At most one value per assignment can annihilate the form. Thus rank is at least twelve.

Finally, if neither column varies away from its own row, radial adjustment leaves \(b_i=a x_i,\ b_p=b x_p\), all others zero. The negative shifts vanish in \(A\). If \(a\ne0\), shift \(2e_i\) on inputs \(\alpha_i=1,\alpha_p=0\) has coefficient \(-5a^2\), with at least twelve admissible inputs; similarly for \(b\ne0\). If both vanish, shift \(e_i+e_p\) on \(\alpha_i=\alpha_p=1\) has nonzero coefficient \(2c_ic_p\), again with at least twelve inputs.

### Conclusion

On every limiting-field stratum, the rank of the linear condition on \(Q\) strictly exceeds the dimension of the field parameter. The incidence dimension bound therefore supplies an invariant \(Q\) avoiding every limiting field. Compactness then excludes solutions for all sufficiently small nonzero \(t\), and projective closedness gives the required dense Zariski open.

Consequently, **conditional on the stated IR5–6 hypotheses, the exclusion extends through twist seven**, including arbitrary singularity types. This does not require an additional rank experiment or a generalized Hodge conjecture assumption.
