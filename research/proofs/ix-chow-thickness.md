# IX.138 · Integral normal form for every nilpotent thickness of the Picard-one Chow cubic

## 1. The conditional input and the unconditional calculation

Use [IX.99 and IX.99a §§3–6](../reviews/ix-chow-tree-ref.md) for the operator ring and orbit presentation, also restated in [IX.137](ix-k3-orbit-module.md). In their integral exterior quotient write
\[
       A=\mathbf Z[X,Y],\quad x=X-26,\quad u=Y-104,\quad
       e=XY-104X-26Y+4056=xu+1352 .
\]
The capitals here are the two **actual** integral operators of IX.80b and IX.94b. Before imposing any unknown relation the ambient algebra is
\[
            A_0=\mathbf Z[x,u]/(u^2+52u+104(x-52))\subset\mathbf Q[u].       \tag{1}
\]
Indeed $Y^2-156Y+104X-2704=0$ and substitution gives (1). Its integral basis consists of the monomials
\[
               a_{2i}=x^i,\qquad a_{2i+1}=x^i u .                     \tag{2}
\]
The index is their degree in $u$ after rational substitution. Put $p(Y)=Y^3-260Y^2+16224Y-140608$; then $104e=-p(Y)$. This polynomial is irreducible over the rationals.

For each $n\ge1$ define, **unconditionally**,
\[
            A(n)= A_0/\big(A_0\cap e^n\mathbf Q[u]\big).
\]
If $e$ is nilpotent with exact exponent $n$ in the actual exterior Chow quotient, then $A=A(n)$: the polynomial kernel over the rationals divides $p^n$ and contains no smaller power, and the integral quotient is torsion-free. Here nilpotence is an **additional hypothesis**. For instance it follows if the K3 has finite-dimensional Chow motive by applying the nilpotence theorem to the homologically trivial normalized representative of IX.99a §6. We make no such finite-dimensionality assertion and do not infer $n=1$ from nilpotence.

**Result.** Put $d=3n$. Then $A(n)$ is free abelian of rank $d$ and the span of the first $d$ monomials (2) has index
\[
                 \begin{cases}2& n\equiv2\pmod4,\\1&\text{otherwise.}\end{cases}         \tag{3}
\]
In the exceptional case use the corrected last basis vector (7) below. In all cases the word-length filtration by $X,X+1,Y$ has **primitive inclusions at every step**, and is full at length $\lfloor d/2\rfloor$. Thus all the integral centered-ball groups in the full orbit module are primitive in the next ball under the nilpotence hypothesis. The exceptional index in (3) is visible in a different, explicitly specified word packet; ordinary rational ball ranks do not see it. We give generators for the saturated ideal, not just a rank estimate.

## 2. A quadratic overring and the odd exponents

Write $v=u/2$ and work temporarily in
\[
       A_1=\mathbf Z[x,v]/(v^2+26v+26(x-52)),\qquad A_0=\mathbf Z[x]+2\mathbf Z[x]v.
\]
The element
\[
       B=-e^2/104=x^3-52x^2-17576+(x^2-52x)v
\]
belongs to $A_1$. For $a\ge0$ write $B^a=L+Mv$ with integral polynomials $L,M$; $L$ is monic of degree $3a$ and $\deg M\le3a-1$ (degree of zero taken as negative infinity). Reduction modulo two gives
\[
                L\equiv x^{3a},\qquad M\equiv a x^{3a-1},              \tag{4}
\]
with the right side zero for $a=0$. This is because $v^2=0$ there. In the degree bound one may use weights $2,1$ on $x,v$; reducing $v^2$ does not increase weight, and $B$ has only $x^3$ of weight six.

Let $n=2a+1$. Use the two relations
\[
                g=eB^a,\qquad h=(u+52(a+1))g/104.                    \tag{5}
\]
They are integral in $A_0$. Indeed $g=C+Du$ with
\[
                 C=1352L-52x(x-52) M,\quad D=xL-26xM+676M .
\]
In $h$ the constant coefficient is $-(x-52)D+(a+1)C/2$, and the $u$ coefficient is $(C+52aD)/104$. The former is integral; the latter is integral since $C/52\equiv a x^{3a+1}\pmod2$ and $D\equiv x^{3a+1}\pmod2$. The leading monomials of $g,h$ in order (2) are $a_d,-a_{d+1}$ respectively, with coefficients one in absolute value. For example the leading $x^{3a+1}u$ in $g$ multiplied by $u/104$ gives $-x^{3a+2}$ plus lower terms. Multiplication by $x$ raises the index by two, so these two relations eliminate every index at least $d$ by integral subtraction. The first $d$ images are rationally independent since $e^n$ has degree $d$ in $u$. Thus (5) generates the full contracted ideal, and the indicated basis is integral.

## 3. The even exponents and the exceptional index

Let $n=2a$, $a>0$. If $a$ is even then $B^a\in A_0$ by (4), with leading monomial $a_d$. Use $B^a,uB^a$ to eliminate indices $d,d+1$ and their $x$-multiples just as before.

If $a$ is odd, $B^a$ is not in $A_0$. Instead use
\[
                     2B^a,\qquad uB^a,\qquad (x+v)B^a .              \tag{6}
\]
The last product is integral in $A_0$ because its coefficient of $v$ is $xM+L-26M$, zero modulo two by (4). The second and third relations have leading monomials $a_{d+1},a_{d+2}$ with coefficient one. They eliminate all indices greater than $d$. Among indices at most $d$ the only rational relation up to scale is $2B^a=2L+Mu$; its coefficients on $a_d,a_{d-1}$ are $2$ and an odd integer, respectively. Thus it is primitive and generates the remaining integral kernel. This proves (6) gives the full ideal and the index is two.

For the basis assertion in §1 one must check the **integer** leading coefficient of $M$, not just its parity. In fact this coefficient on $x^{3a-1}$ is $a$: exactly one choice of the weight-five term $x^2v$ in $B^a$ produces weight $6a-1$, with no reduction. Thus, when $a>1$ is odd, simply replacing $a_{d-1}$ by $a_d$ would generally give index $a$, not one. An integral basis uses the first $d-1$ monomials together with
\[
                         a_d+\frac{a-1}{2}a_{d-1} .                   \tag{7}
\]
Indeed the two top coordinate vectors of the relation and of (7) have determinant $\pm1$. This correction is important for the higher thickenings. The excluded alternative basis has index $a$ and works unchanged only at $a=1$.

## 4. Word filtration and a geometric packet

The filtered subgroup $F_s$ is the image of $a_0,\ldots,a_{2s}$: replacing $X,Y$ by $x,u$ is integral affine, and eliminating $u^2$ never raises word length. In the ordinary cases all initial segments up to the full basis are primitive. In the exceptional case $d$ is even. The last proper segment ends at $a_{d-2}$, and is primitive by (7); the very next step includes both $a_{d-1}$ and $a_d$ and is full. Thus every filtered inclusion is primitive, giving the claim about balls by the integral direct-sum formula of IX.99a. This includes the transition at the first rational rank plateau. For $n=1$ it recovers the three-element basis and no conditional enlargement.

At a generic vertex let $T_X,T_Y$ be the positive full-star sum operators on centered point classes, and write
\[
       z_{2j}=(T_X-26)^j x_{v_0},\qquad
       z_{2j+1}=(T_X-26)^j(T_Y-104)x_{v_0}.
\]
These are literal integer sums of actual centered vertices with signs and repetitions. The root copy of the coefficient ring acts freely there by IX.99a. If the nilpotence index is $n$, the span of $z_0,\ldots,z_{3n-1}$ has the index (3) in the subgroup generated by **all** these packets; in the exceptional case $z_{3n}$ has order exactly two modulo the displayed span. The replacement in (7) gives a basis. Thus even though the unrefined ball filtration is primitive, the ordered packet filtration can detect a genuine congruence. This is a conditional statement about the actual K3; the ring calculations hold without the hypothesis.

## 5. Scope and input

The computation does not show that the normalized homologically trivial class is nilpotent. For the stated sufficient condition one uses Kimura's nilpotence theorem for a numerically trivial endomorphism of a finite-dimensional rational Chow motive, applied to the normalized cycle of IX.99a §6; homological triviality implies numerical triviality. Multiplication and passage to the exterior quotient preserve nilpotence. If the rational polynomial kernel instead contains another irreducible factor, or is zero, no such assertion about $A(n)$ describes the entire actual ring. In particular (3) must not be treated as evidence for or against a particular nilpotence index.
