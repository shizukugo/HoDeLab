# Skew-prolongation review and additional recognition checks

DihedralReview on [the maximal-gradient theorem](../proofs/vi-gradient-determinant.md). The separate criterion in §4 is not needed for the gradient theorem; the recognition test checks commutator closure in addition to linear lifting in the specialized case.

**Verdict: the gradient-determinant proof passes, including the irreducible-quotient argument.** Neither reductivity of the original stabilizer nor a classification of general grade-four Gorenstein ideals is assumed. I also obtain an extension to nongradient ideals via their linear syzygies, including a linear recognition procedure for transverse specializations.

## 1. Galaev and the quotient argument

I checked [Galaev, Theorem 5.1 and Table 4](https://arxiv.org/html/0811.2719v1#S5) against the independent presentation in [§4, Table 5](https://arxiv.org/html/1101.0495v1#Thmtab5). These are the lists of irreducible complex subalgebras with **nonzero first skew-prolongation**, not just skew-Berger algebras. The PDF text extraction loses some negation signs; the typeset inequalities agree. In particular:

* The rectangular tensor entry for unequal dimensions includes the scalar summand.
* The equal-dimensional tensor entry also occurs without scalars.
* The symplectic standard entry is conformal symplectic, not pure symplectic.
* The standard, symmetric-square, alternating-square, orthogonal and adjoint cases are exactly as used in the proof.

The quotient argument is valid:

1. The pure resolution makes the coefficient modules canonical equivariant kernels in their minimal degrees. No reductive splitting is needed. Dual exactness identifies the last differential's entries with a basis of the gradient generators, giving the degree-three coefficient space $V^*\otimes L$. The character twist is harmless, but should be retained.
2. Away from the gradient zero locus, the resolution is locally split exact, so evaluation really gives $\mathfrak h z=\ker dF_z$. Irreducibility of $F$ follows from codimension four: distinct factors would create a codimension-at-most-two singular intersection, and a repeated factor a divisorial one. The two orbit claims follow by full-dimensional locally closed orbits in the respective irreducible loci.
3. For invariant $U\ne0$, the condition $dF_z|_U\ne0$ is invariant under the stabilizer and scalars. It holds generically on both orbits by independence of the partials and their smaller degree. Thus the inverse image in $V$ of the non-open-orbit locus in $B=V/U$ lies in $\operatorname{Sing}F$, giving the claimed codimension bound.
4. Skewness gives $\theta(u,\beta)y=-\theta(y,\beta)u\in U$. This proves well-definedness on the quotient. The values span the quotient algebra by dual exactness. Consequently $\Phi\ne0$, and $\Phi(dF_z)\ne0$ generically since the gradients span $V^*$.
5. If $D=\theta(z,\beta)$, then $Dz=0$ and invariance of $F$ implies $D^*dF_z=0$. Equivariance therefore makes the line $\mathbf C\Phi(dF_z)$ invariant under the evaluated algebra, including the possible character twist.

The original $\mathfrak h$ need not be reductive here. Only its faithful irreducible quotient image is reductive, by the standard characteristic-zero irreducible linear Lie algebra theorem.

## 2. Evaluation cases and conclusion

The rectangular formulas $T_a(x)y=xay-yax$ supply the listed prolongation: they are injectively parameterized by $a$, and their dimension is the table's $V^*$. At an injection $w$, $T_a(w)=0$ forces $wa,aw$ to be common scalar matrices, hence zero, hence $a=0$.

For the conformal symplectic formula, the trace of $T_a(w)$ is $\dim(B)\omega(a,w)$; the remaining operator is the symplectic identification of $-w\odot a$. Thus evaluation is injective.

For the standard case, the trace-free summand is irreducible by the exterior Pieri decomposition. The trace summand alone has injective evaluation. Therefore $A$ contains the trace-free summand. The tensor with $T(w,c)=Sc,\ T(C,C)=0$ really is trace-free for $S\in\mathfrak{sl}(C)$. Finally, the center of $\mathrm{SL}(C)$ acts on
$$
\Lambda^2C^*\otimes(\mathbf Cw\oplus C)
$$
by the characters $\zeta^{-2},\zeta^{-1}$, neither trivial for $\dim C\ge3$. This explicitly verifies the last contradiction, including $b=4$.

All remaining table entries fail the orbit bound. After irreducibility is established, the center is scalar and $F$-invariance excludes it. The dimension calculation leaves just the square tensor representation, whence the determinant.

## 3. M93 compatibility

The syzygy lifting in M93 §6 is valid. In particular, after the infinitesimal change $1+\epsilon B$, the graph moment equations differentiate successively to
$$
\lambda(\dot P_j\,\cdot)=0,\qquad j\ge2,
$$
since the base and first transverse coefficients are unchanged to first order. Compression gives injectivity in degrees $d-j\le d-2$. Hence the entire polynomial is unchanged to first order. Lifting the generating first syzygies gives the asserted $\operatorname{Tor}_1$-vanishing and regular transverse sequence.

For the geometric consequence, explicitly invoke the Hilbert–Burch divisor calculation of M91: its primitive square is $-d(d^2-1)/12\ne0$, and varying matrix entries makes its period annihilator contain the cofactor ideal. Gorenstein socle equality then identifies the marking line. This surface argument works in odd degrees too; the balanced-factor restriction in M91 is not needed for that calculation.

## 4. Extension beyond gradient ideals

Let $P\subset S=\operatorname{Sym}V^*$ have the same pure GN resolution, $M=P_{d-1}$, and let
$$
Z\subset\operatorname{Hom}(V,M)
$$
be its linear syzygy space. Write $p_x\in M^*$ for evaluation at $x$.

**When $\dim V=\dim M=d^2$, there is an exact linear criterion without a supplied polynomial.** Solve for $A:M\to V$ satisfying
$$
CAD-DAC\in Z\qquad(C,D\in Z).
$$
These equations are linear in $A$. An invertible solution exists iff $P$ is the universal cofactor ideal in linear coordinates.

Indeed $AZ$ is then a Lie algebra. The polynomial one-form $\alpha_x=p_xA^{-1}$ has its generic kernel spanned by the corresponding linear vector fields, so $\alpha\wedge d\alpha=0$. Grade four and Koszul exactness give $d\alpha=\alpha\wedge\beta$ with polynomial $\beta$. But $d\alpha$ has lower coefficient degree than $\alpha$, forcing $d\alpha=0$. Euler integrates it to a degree-$d$ polynomial. The audited theorem now applies. Necessity is immediate from the determinant symmetry algebra.

**For fewer variables, with a supplied nonzero $F$ satisfying $\partial F\subset P$,** put $i(v)=\partial_v F\in M$. Seek linear lifts
$$
L:Z\to\operatorname{End}(M),\qquad L(C)i=C,
\qquad L(C)D-L(D)C\in Z.
$$
These are linear equations. Impose additionally that $L(Z)$ is closed under commutators.

This is an exact determinantal-extension criterion. Necessity follows by restricting universal determinant syzygies. For sufficiency, the evaluation matrix $C\mapsto L(C)y$ has generic rank $\dim M-1$: at $y=ix$ its image is $\ker p_x$, and the radial direction is transverse when $F(x)\ne0$. Lie flows and scalars sweep an open set while preserving rank. Its primitive polynomial left kernel $q(y)$ restricts to a constant multiple of $p_x$: the multiplier cannot vanish off the codimension-four base locus, since there the evaluation has full expected rank. Normalize it to one. The same Frobenius–Koszul argument integrates $q$ to $\mathcal P$. All first syzygies lift by construction, so the graph specialization has zero $\operatorname{Tor}_1$; the pure resolution lifts and the audited theorem makes $\mathcal P$ a determinant. Euler gives $\mathcal P(ix)=F(x)$.

There is a useful purely linear uniqueness test for the lifts. Solve for a symmetric polynomial Hessian $H_x$ of degree $d-2$ on $M$ satisfying
$$
H_x(iv,u)=\partial_v p_u(x),\qquad H_x(Cx,u)\in M
\quad(C\in Z,\ u\in M).
$$
Any determinant extension supplies this tensor. If the partials of $F$ generate $P$ locally at its associated primes, the solution is unique: a difference annihilates $iV$ and, modulo $P$, annihilates $Zx$; together those span $M$ at the associated primes. Unmixedness and degree $d-2$ force the difference to vanish. Recover $L(C)$ by
$$
p_x(L(C)u)=-H_x(Cx,u).
$$
Then check the commutator equations directly. The associated-prime hypothesis holds for general transverse corank-two linear sections, including five-variable sections.

Thus the gradient rigidity theorem yields an additional syzygy-based recognition method, without asserting that every abstract GN Betti table is determinantal.
