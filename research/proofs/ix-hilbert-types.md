# IX.77 · The exact conductor-seven Hilbert types and their period range

Arithmetic extension of [IX.75](ix-hilbert-cubic.md). The Hilbert-symbol test is for this particular embedding construction. The smaller-rank conclusions use the freedom to vary the cut line as in [IX.76](ix-hilbert-subforms.md).
I use **ordinary K3 cup signs**, full squares, and the determinant of the symmetric matrix giving that square, modulo squares. The Hasse sign is $s_v(\langle d_i\rangle)=\prod_{i<j}(d_i,d_j)_v$, not a signed discriminant or a Clifford invariant. Write $H$ for a hyperbolic plane. All embeddings of quadratic spaces below are isometric. The arithmetic is independent of the deformation argument. The cycle conclusions use the geometric construction of [the Hilbert proof](ix-hilbert-cubic.md), §§2–7, and [orbit rigidity](ix-hilbert-residues.md); below I specify why the additional choices needed here are allowed.

## 1. Answer

Put $t=\zeta_7+\zeta_7^{-1}$, $f(X)=X^3+X^2-2X-1$, $E=\mathbf Q(t)$, and label the active embedding by $t=2\cos(2\pi/7)$. For an action on a specified K3 this fixes the field identification. Set
\[
 \Phi_0=\langle t,t,-1,-1,-1,-1,-1\rangle,\quad
 t_1=t,\quad t_2=t^2-2,\quad t_3=1-t-t^2,\qquad \Delta_j=1-4t_j^2.
\]
The answer for §3 is
\[
 \boxed{W'=\Phi_0\perp\langle-\Delta_1\rangle.}                 \tag{1}
\]
In particular $\det W'=\Delta_1$, of norm 13, and **the only negative finite Hasse sign is at 2**. Using the graph of $g^j$ instead, $j=1,2,3$, gives (1) with $\Delta_j$. These are choices of actual graphs, not three unrelated relabellings of a specified target.

For a given Picard-one K3 let $T$ denote its rank-seven $E$-form with trace exactly cup product; put $a=-\det T$. The test for this construction is that **one and the same** $j$ satisfy
\[
                  s_v(T)=(a,-\Delta_j)_v\qquad\text{at all finite }v.       \tag{2}
\]
For primitive square two this requires $s_2(T)=-1$, or equivalently $a/2$ nonsquare in $E_2$. At odd nonsplit primes the test is automatic in degree two, not at split primes. The test is necessary and sufficient for the indicated embedding, **not** necessary for algebraicity by other means.

* Both **unscaled** quartic systems in [IX.32](ix-cubic-quartics.md) give $\Phi_0$. Their **entire five-dimensional period types** pass. Neither actual degree-two system $2\Phi$ of [IX.26b §5](ix-rigid-period.md) passes. Even allowing a different totally positive trace scalar on either rigid system cannot give a passing degree-two type.
* The standard degree-two seven-space of [IX.64 §4](ix-mirror-mass.md) and [IX.65 §§3.2, 8](ix-mirror-seven.md) is exactly $2\Phi_0$, hence fails. Its six-space passes. By contrast the **other explicit degree-two seven-space** $-2b(\operatorname{nrd}_B\perp\langle7,1+t^2,91\rangle)$ of [the rank-fifteen audit, §6](../reviews/ix-mirror-fifteen-ref.md) is precisely the central $26/f'$ slice for $g^3$. It passes on **all** periods, not just the old rank-fifteen sections. There are infinitely many distinct passing square-two types.
* Every actual K3 transcendental $E$-space of rank at most five passes. In rank six the exact condition for a fixed $j$ is $s_v(T)=+1$ wherever $-\Delta_j/\det T$ is locally square at a finite place. Every rank-seven target contains dense four-dimensional sections of passing rank six. Not all rank-six sections pass. A rank-six section has very general Picard number **four**, not one.

For the quadratic-form facts used below see [Schulze-Pillot, Theorem 1.41 and Corollary 1.42](https://arxiv.org/html/2008.12847v2#Ch1.Thmtheorem41) (Witt extension and cancellation), [Theorem 5.31](https://arxiv.org/html/2008.12847v2#Ch5.Thmtheorem31) (finite local anisotropic dimension at most four), [Theorems 6.1–6.2](https://arxiv.org/html/2008.12847v2#Ch6.Thmtheorem1) (local-global isometry and embedding), and [Theorems 7.32 and 7.35](https://arxiv.org/html/2008.12847v2#Ch7.Thmtheorem32) (finite classification and global existence). For local symbols, including perfectness at 2, use [Sharifi, Propositions 9.3.4, 9.3.6 and Lemma 10.10.7](https://www.math.ucla.edu/~sharifi/notes/algnum.pdf); see [the independent audit §1](../reviews/ix-hilbert-types-ref.md). Here the determinant convention is that of $B$ in his Remark 1.2. At odd places I use that unit pairs have trivial symbol, $(u,\pi)$ is the quadratic character of a unit $u$ in the residue field, and $(x,x)=(x,-1)$. The first two follow from the unramified quadratic norm test (unit norms by residue-field norms and smooth lifting, even valuation); the last follows from $(x,-x)=1$.

## 2. Computing the eight-space, including the finite places

The discriminant of $f$ is 49, $O_E=\mathbf Z[t]$ (also $f(2-X)$ is Eisenstein at 7), $2$ is inert, and $13$ splits with $t=7,8,10$ in the three residues. Put $\pi=2-t$. Then
\[
  7(1-\pi)^2=\pi^3,\qquad b=\pi/7=((t-1)/\pi)^2.
\]
The form $\operatorname{Tr}(bxy)$ has orthonormal basis $1,1+t,t^2+t-1$ by substitution in $f$. Thus even the unweighted rational trace of $\langle1\rangle$ is $I_3$. In general $\det\operatorname{Tr} F\sim 49^{\operatorname{rk}_E F}N(\det F)$ by diagonalization and the determinant of multiplication. Trace duality defines the unique $E$-form from a self-adjoint action, by $\operatorname{Tr}(u h(x,y))=q(ux,y)$ for all $u\in E$; cf. [Bayer-Fluckiger–van Geemen–Schütt, §§5–6](https://arxiv.org/pdf/2401.04072).

### The rank-six cyclic block

On $V$ the operator $t=g^*+(g^*)^{-1}$ is integral. The skew-adjoint operator $J=g^*+(g^*)^2+(g^*)^4-(g^*)^3-(g^*)^5-(g^*)^6$ commutes with $E$ and has square $-7$ by the cyclotomic relation. It is skew also for $h$ by trace duality. Splitting successive nonisotropic $x,Jx$ pairs shows that $V$ is a sum of three scaled copies of $\langle1,7\rangle$. In particular $\det_E V\sim7$. Its signatures are $(2,4),(0,6),(0,6)$.

At every odd rational prime other than 7 the integral perpendicular to the invariant four-lattice is unimodular: the four-lattice has determinant $-7$ and the K3 lattice is unimodular. It is $O_E$-stable and perfect for $h$ at these places, since the trace dual of $O_E$ there is $O_E$ (test all $ux$). Thus all those Hasse signs are positive. At 2, $-7$ is square over $\mathbf Q_2$, so $V_2=3H$ and $s_2(V)=(-1,-1)_2=-1$ over $E_2$; the latter symbol follows also from reciprocity over $E$ and its three real places. The real Hasse signs multiply to $+1$, hence $s_7(V)=-1$. Equivalently
\[
                  V\simeq\langle t,-1,-1\rangle\otimes\langle1,7\rangle,
\]
since this explicit model has the same invariants by the very same local calculation. No choice of a Hermitian determinant at an unspecified split prime remains.

### The two additional lines

First take $j=1$. In the two matrix blocks of §3, a vector generating a cubic summand has $E$-norm whose three values are the squares of its three spectral projections: this is the real decomposition of the trace identity. For the $B_5$ block take $\delta$, and for $A_4$ take the projection of $\beta$ off $R$. With $x=t+2$ the coefficients are
\[
 D=\frac{2(t+1)(2-t)}{f'(t)},\qquad
 C=\frac{-2t(t-1)}{(2t-1)f'(t)} .
\]
Indeed $q(\delta,B^i\delta)$ for $i=0,1,2$ is $-2,0,4$; apply the cubic projector $[B^2+(x-5)B+(x^2-5x+6)]/f'(t)$. For the other projection the $\alpha,\beta$ resolvent entry has numerator $(x-3)(x-2)$ and denominator $(x-5/2)f(x-2)$ by its cofactor. Pairing against $\beta$ supplies the minus sign and taking the residue supplies $C$. These values are nonzero and generate the indicated lines. Their signs are respectively $(+,-,-)$ and $(-,-,+)$.

Consequently $W'=V\perp\langle D,C\rangle$ and
\[
 \det W'\sim 7DC\sim -\frac{t(t^2-1)}{2t-1}
 =\frac{t^2(t^2-2)}{2t-1}\sim 1-4t^2=\Delta_1.
\]
Here $(t^2-2)(1-4t^2)=t^2(2t-1)$ and $7\sim 2-t$. The norms of $1-2t,1+2t$ are $-13,-1$; the unique odd valuation of $\Delta_1$ is at $\mathfrak q=(13,t-7)$. For completeness the Hasse calculation is:

* Away from $2,7,\mathfrak q$ the displayed coefficients are units and the sign is positive. Indeed $t,t\pm1$ are units, $N f'(t)=-49$, and $N(2t-1)=13$.
* At 7, $v(D)=-1$, $v(C)=-2$, $\pi D\equiv2\pmod\pi$ since $f'(2-\pi)=14-14\pi+3\pi^2$. Thus $(7,D)=-1$ by the nonsquareness of $-2$ modulo 7 and $(7D,C)=+1$. Multiplication by $s_7(V)=-1$ gives $+1$.
* At $\mathfrak q$, $D\equiv8\pmod{13}$, so $7D\equiv4$ is square and $(7,D)(7D,C)=+1$ even though $v(C)=-1$.
* The signatures $(3,5),(0,8),(1,7)$ give real signs $+,+,-$. Reciprocity now gives $s_2(W')=-1$.

The reference form $\Phi_0$ has determinant $-1$ and all finite signs positive, by its unit entries and its real signs $+,-,-$. Thus $\Phi_0\perp\langle-\Delta_1\rangle$ has the required signatures, determinant and finite signs: $(-1,-\Delta_1)_v=+1$ at every odd place (including $\mathfrak q$ since $-1$ is square there), and $-1$ at 2 by reciprocity. This proves (1). In particular, with $\Gamma$ the K3 lattice, the **rational** trace of $W'$ is also characterized by
\[
   \operatorname{Tr} W'\perp\langle-13/2\rangle
      \simeq H\perp\Gamma_{\mathbf Q}\perp\langle-2\rangle .          \tag{3}
\]
The trace alone would not have proved (1).

## 3. Which graphs and which embeddings?

Replace $g$ by $g^j$ on the same elliptic K3. The fixed locus, invariant curves, and the isolated points with distinct tangent characters are unchanged. The charts in the rigidity proof replace the eigenvalues by their $j$th powers, preserving the required nonvanishings, including $1+\lambda\ne0$. The residue argument separates the constant and $1/t_{\rm base}$ characters just as before; the framed section velocity is unchanged. The graph pullback on $V$ uses $1+(g^*)^j$, giving $2+t_j$ in the **same** field action on $V$. The invariant block, all attachment multiplicities, the rational block $A_4$, the Ext dimension and cap rank are unchanged. Thus $D,C$ use $t_j$ in place of $t$, but $V$ has not moved. The preceding computation gives
\[
             W'_j=\Phi_0\perp\langle-\Delta_j\rangle,\qquad
             s_v(W'_j)=(-1,-\Delta_j)_v\quad(v\text{ finite}).
\]
In particular the positive eigenplane of $V$ need not correspond to the largest root of the *new operator*. For $j=2$ the extra line is negative at the active place; one must not retain the old real signatures. After removing a positive cyclotomic line $P_0$ as in §5 of the Hilbert proof, the three signatures remaining are $(1,5),(0,6),(1,5)$ **in the order of decreasing $t_j$**. This follows also by subtracting the active two positive and the two compact pairs of negative directions from $\Phi_0$ first. Therefore every coefficient of the signs of $-\Delta_j$ is represented there: local representation at the reals is immediate, at finite places the six-space is isotropic and universal, and local-global representation applies. The companion argument still uses the original three-dimensional period ball; $2+t_j$ is scalar on it. This checks the variant without supposing the entire $W'_j$ has a definite place.

For rank seven with the K3 signatures the only possible complementary line has coefficient $-\Delta_j/a$. The orthogonal-sum rule gives (2) since $(-a,-\Delta_j/a)=(-a,-\Delta_j)$, and the real signatures match. For rank six let $d=\det T$. The missing binary has determinant $D_0=\Delta_j/d$ and required finite sign
\[
            (-1,-\Delta_j)_v\ s_v(T)\ (d,-\Delta_j)_v.
\]
A binary of determinant $D_0$ has sign $(x,-D_0)$, with both choices unless $-D_0$ is square, when it is hyperbolic. In that case $d\sim-\Delta_j$, so the two symbols in the display cancel. This proves the rank-six test in §1. At rank at most five the residual dimension is at least three; either sign is possible locally for any determinant. At all ranks the real embeddings present no further condition. These local tests suffice globally by the embedding theorem, not by an assumption about compatibility of local basis choices.

### A useful simplification for an actual primitive space

Write $m=h^2>0$ for the primitive square. The rational primitive space is
\[
 L_m=2H\perp16\langle-1\rangle\perp\langle-m\rangle,
 \quad\det L_m\sim-m,\quad s_p(L_m)=(-1,-1)_p.
\]
Use the usual rational $E_8$ coordinates and $h=e+(m/2)f$ in $H$. The trace of $\Phi_0$ is $L_4$: the determinant and signatures agree, the odd unramified primes are unimodular, and at 7 the form over $E_7$ is a unit form of determinant $-1$, hence $\langle1,1,1,1,1,1,-1\rangle$ locally, whose trace by $I_3$ has positive Hasse sign there. Reciprocity settles 2. Consequently $\operatorname{Tr}(m\Phi_0)\simeq L_m$, since rational scaling in dimension 21 leaves all signs unchanged. Now assume $\operatorname{Tr}T\simeq L_m$, and put $u=a/m$, so $N u$ is a square.

At an odd nonsplit prime (including 7), $u$ is locally square: restriction of square classes is an isomorphism by odd degree and both groups having size four. The signs of $T$ and $m\Phi_0$ agree there. Indeed extending their equal transfers back to the cyclic cubic completion gives the sums of three conjugates; determinants agree termwise, and the quotient of the signs is cubed. Thus (2) at these primes is precisely $(m,\Delta_j)_v=1$, or $(m,13)_p=1$, by $N\Delta_j=13$ and the odd local square-class isomorphism. It is automatic when $m=2$.

At 2, $\Delta_j$ is in the square class of 13. In fact $X^2-X+t_j^2$ has irreducible reduction because $\operatorname{Tr}_{\mathbf F_8/\mathbf F_2}(\bar t_j^2)=1$, and discriminant $\Delta_j$; both it and 13 give the unramified quadratic extension. Hence $(a,\Delta_j)_2=(-1)^{v_2(a)}$. Also $(a,-1)_2=(N a,-1)_{\mathbf Q_2}$: multiply the three conjugate symbols at the unique place and use odd degree on rational pairs (or reciprocity and the odd-place formulas). Since $v_2(a)\equiv v_2(m)\pmod2$, the required sign is $(m,-1)_{\mathbf Q_2}(-1)^{v_2(m)}$.

For precision, the sign **of the given form** is $(m,-1)_{\mathbf Q_2}$ if $u$ is square at 2 and its negative otherwise. To see this, equality of local determinant and transfer forces equality of Hasse signs by the conjugate-sum argument above. The norm kernel on dyadic square classes has size four: in $O_{E_2}/8$ the square-root kernel of 1 consists of $1+2c$ with $\bar c=0,1$, of size 16; $1+8O_{E_2}$ consists of squares by Hensel. Adding valuation parity gives 32 classes versus 8 downstairs, with norm surjective. Its three nonidentity classes are permuted transitively by Galois, since a fixed kernel class equals its cube, the restriction of its norm. The square case follows by comparison to $m\Phi_0$. For the other orbit take the complement of $\langle26/f'(t)\rangle$ in $W'$: it transfers to $L_2$ by (3) and the split calculation in §5 below, and its sign is $-1$ by (2) and the preceding dyadic calculation. Thus its kernel class is nonsquare. Scaling this model by $m/2$ gives trace $L_m$ and changes its sign by $(m/2,-1)_2=(m,-1)_2$; permuting the conjugates proves the assertion for the whole orbit. Equivalently **the dyadic test says that $u$ is square if and only if $v_2(m)$ is even**.

At odd split primes test the three signs separately. For $p\ne13$ the right side of (2) is $\chi_p(-\Delta_j)^{v(a)}$ where $\chi_p$ is the quadratic character. At 13 order the places by $t_j\equiv7,8,10$. The valuations of $\Delta_j$ are $1,0,0$, and its unit parts are $2,5,4$ modulo 13 (use the norm for the first). Writing $a_i=13^{n_i}a_i^\circ$ in those three factors gives the required signs
\[
         \chi_{13}(a_7^\circ)(-1)^{n_7},\qquad(-1)^{n_8},\qquad +1.      \tag{4}
\]
Only finitely many places need testing for a given diagonalization. For $m=2$ a passing type must have some negative odd sign as well, since its two negative real signs cancel and its dyadic sign is negative.

## 4. The systems already in the project

**Rigid and quartic rows.** Both signed root forms $\Phi=-G$ in IX.26b are $\Phi_0$ over $E$. Here is an independent determinant check. For the monic reciprocal pair denoted by $f_i,g_i$ there, let $\alpha$ run through the seven roots of $f_i$. The coefficients used for the Toeplitz matrix are $u_j=\sum_\alpha g_i(\alpha)\alpha^{j-1}/f_i'(\alpha)$ for $j>0$ by partial fractions, with the same formula at zero by evaluation at zero, and at negative indices by reciprocity. Thus $G$ factors through the two Vandermonde matrices on $\alpha,\alpha^{-1}$; their determinant product cancels the derivative product since $\prod\alpha=1$. It follows that $\det G=\operatorname{Res}(f_i,g_i)$. Put $b'=t_2,c'=t_3$. For the two rows the resultants are respectively
\[
\begin{aligned}
 &2(2+c')\prod_{s\in\{0,1,-b'\}}(2-s)(s^2+s-1)^2(c'-s)^2=4(1+t)^2,\\
 &2(3-2b'+c')\prod_{s\in\{0,t,b'\}}(2+s)(1-s)^2(s^2-b's+c'-1)^2=4(1+3t+t^2)^2.
\end{aligned}
\]
For the first product evaluate $g_i$ at $1$ and each pair $\alpha+\alpha^{-1}=-s$ of $f_i$; for the second reverse the resultant, taking the minus sign, and evaluate $f_i$ on the roots of $g_i$. The equalities reduce by $f(t)=0$; the two parenthesized final factors have norms $-1,1$. Thus each $\Phi$ is unimodular at every odd place with determinant class $-1$. Its K3 signatures (equivalently the leading-minor signs of IX.26b §5) force positive sign at 2 by reciprocity. This proves the identification. A scalar monodromy sign twist does not change the form.

For any totally positive $c$, rank-seven scaling gives $s_v(c\Phi_0)=(c,-1)_v$ at finite places and $a\sim c$. Therefore (2) is just $(c,\Delta_j)_v=1$ everywhere. The **unscaled** quartic type passes, so the field cycles extend as an existence assertion to every realized period of the full quartic types, not only to the two curves. The **degree-two** type $2\Phi_0$ fails precisely at 2 and at the place $t_j\equiv7\pmod{13}$, since 2 is nonsquare modulo 13. For any scalar giving degree-two trace, $N c\sim2$ forces $v_2(c)$ odd; no power of the graph fixes this. This concerns the primitive polynomial systems with those actual trace forms, not an assertion that their square conjecture is false. In particular the known field cycle on a quartic does not by itself transfer across the Hodge similarity.

**Standard mirror.** Let $B$ be the quaternion algebra split at all finite places and at the active real place, ramified at the other two real places. In ordinary signs the standard model is $-2b(\operatorname{nrd}_B\perp I_3)$. The norm has square determinant and at finite places is $2H$. The finite signs of $-(\operatorname{nrd}_B\perp I_3)$ are $(-1,-1)_v^2=1$, its determinant is $-1$ and its signatures are right. Thus the standard form is $2\Phi_0$. Its six-space $-2b(\operatorname{nrd}_B\perp I_2)$ has square determinant and all finite signs positive: $s_v(2H)=(-1,-1)_v$ and $(-2,-2)_v=(-1,-1)_v$ since $(2,-1)=1$. It passes the rank-six test. In fact **no** square-two seven-space containing this particular six-space passes (2): adding any line leaves those finite signs positive. This agrees with the scope, not a negation, of the earlier mirror section argument.

**A positive previously specified square-two type.** Fix $j$, write $x=t_j$, $\lambda=1+(x^2-2)^2$, and put
\[
 U_j=W'_j\ominus\langle26/f'(x)\rangle .
\]
Then
\[
 \boxed{U_j\simeq -2b\big(\operatorname{nrd}_B\perp\langle7,\lambda,91\rangle\big).}       \tag{5}
\]
Indeed $\lambda=(2x-1)/x$ has norm 13 and $x(2x+1)f'(x)=(3x+1)^2$. Hence $a=-\det U_j\sim-\Delta_j f'(x)/26\sim26\lambda$, exactly the negative determinant of the right side. At the three places of (4) the unit parts of $\lambda$ are $11,10,11$, with valuations $1,0,0$ (use its norm at the first). Thus $U_j$ has signs $+,-,+$ there and positive signs at all other odd places. On the right, the odd signs, unaffected by $-2b$, are $(7,91)_v(13,\lambda)_v$. At 7 this is positive since $-13$ is square modulo 7; at 13 the first factor is negative and the second has signs $-,+,-$. The signatures agree, so reciprocity supplies the same dyadic sign, $-1$. This proves (5). When $j=3$, $x^2-2=t$, giving *exactly* the additional ambient seven-space in [the rank-fifteen audit, §6](../reviews/ix-mirror-fifteen-ref.md), with its original active embedding. The three $j$ give all conjugates of $1+t^2$ in the scalar slot, keeping $B$ split at the given active place. This positive comparison requires no appeal to a mixed Hodge similarity.

## 5. How many actual full types? An exact primitive-degree existence test

For the initial choice $c=26/f'(t_j)$, the trace of $\langle c\rangle$ is $H\perp\langle26\rangle$: interpolation gives $\operatorname{Tr}c=0$ and its determinant is $-26$ modulo squares. Thus $R\perp\operatorname{Tr}\langle c\rangle=2H$, where $R=\langle-13/2\rangle$. Equation (3) yields $\operatorname{Tr}U_j=L_2$ by cancellation. More generally for **any** $y=s+t_j$, integer $s\ge2$, use
\[
                  c_y=26\,N(y)y/f'(t_j).
\]
The signs are unchanged. Interpolation still gives trace zero, and $N(y)^3N(y)$ is square, so the same split calculation works. There are infinitely many square classes: given any finite set of old primes including $2,7,13$, take $s$ a large multiple of all of them. The integer $N(s+t_j)=s^3-s^2-2s+1>1$ is 1 modulo each. Any prime $p$ dividing it splits completely (a simple root in a cyclic cubic), and replacing $s$ by $s+kp$ if necessary makes its valuation exactly one by the nonzero derivative. At $p$ the new factor $N(y)y$ then has odd valuation at exactly two places. This distinguishes the determinants even up to field conjugation.

For clarity, for any positive even $m$ there exists **some** passing rank-seven form of trace $L_m$ if and only if
\[
               (13,m)_p=+1\quad\text{at every odd nonsplit rational prime }p.       \tag{6}
\]
This is not a sufficient test for a *specified* form. The necessity was proved in §3. Here is a direct proof of sufficiency which also explains the trace-line constraint. Split $R$ off $P_m=H\perp\langle m,-2\rangle$ (the hyperbolic plane represents any coefficient), and call its ternary perpendicular $C_m$. Its determinant class is $r=-13m$ and signature $(2,1)$. By (3) and cancellation it suffices to realize $C_m=\operatorname{Tr}\langle c\rangle$ with the signs of $-\Delta_j$. The line can then be represented as in §3. At split finite primes diagonalize $C_m$; at infinity order its signs as required. At an odd nonsplit prime the unique possible trace is $rI_3$ since local square classes are rational. There
\[
 s_p(C_m)s_p(rI_3)=(m,2)_p(-26,r)_p(r,-1)_p=(m,13)_p,
\]
using $s_p(P_m)=(m,2)_p$ and $p\nmid26$. At 2 both ternary types of determinant $r$ occur: $rI_3$ is anisotropic by primitive reduction modulo four, whereas $\operatorname{Tr}\langle-r/f'(t)\rangle$ is isotropic and has determinant class $r$.

To patch, prescribe these local scalar classes at all primes over a finite rational set containing $2,7,13$ and the primes of $m$, and prescribe the real signs. Take a weak approximation $c_0$, and let $I$ be the part of $(c_0)$ away from the set. In the ray class of $I$ for a modulus containing all real places and sufficiently deep powers of the specified primes choose a prime $\mathfrak l$ away from the set. This is the prime theorem in ray classes ([Sutherland, Corollary 22.22](https://math.mit.edu/classes/18.785/2021fa/LectureNotes22.pdf#page=8), or [Chebotarev and the ray class field, Sharifi Thms. 7.2.2, 7.4.11–12](https://www.math.ucla.edu/~sharifi/notes/algnum.pdf#page=155)). Multiply $c_0$ by a generator of $\mathfrak l I^{-1}$ congruent to one and totally positive. The resulting $c_1$ preserves all specified classes and is a unit off the set and $\mathfrak l$. Now multiply by the positive rational $r/N(c_1)$, a local square at the specified primes. The determinant is correct globally. Outside the set and the one rational prime below $\mathfrak l$ the trace and $C_m$ both have positive Hasse sign by unimodularity or the displayed decomposition of $P_m$. Reciprocity gives the last sign. This proves (6).

These are actual period types: identify the trace with $h^\perp$ for a primitive vector of square $m$ in the K3 lattice, and take the open positive quadric of the active factor. Outside countably many proper hyperplanes there is no extra rational $(1,1)$ vector, since projection of a nonzero $E$-vector to its active real component is nonzero and the quadric spans. Apply [surjectivity of the marked period map, Huybrechts 7.4.1](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=134) (originally [Todorov](https://doi.org/10.1007/BF01390067)); the ample sign is available at Picard number one. This produces whole five-dimensional domains of ordinary K3 periods, not equations for a distinguished algebraic point.

## 6. Why a smaller embedded space suffices, at every period

Let a projective K3 $S$ have a self-adjoint Hodge action of $E$ on $T(S)$ of $E$-rank $n\le7$, with an embedding into $W'_j$ as tested above. Write $C=T(S)^{\perp_E}$ there. We must choose the line to discard so that $R\perp\operatorname{Tr}\langle c\rangle$ is isotropic **over $\mathbf Q$**, not just indefinite. For $n=7$ discard $C$ itself: (3) and ordinary cancellation give $H\perp\langle h^2,-2\rangle$. For $n\le6$, $R\perp\operatorname{Tr} C$ has dimension at least seven and signature with two positive directions, hence is isotropic by the local dimension bound and Hasse–Minkowski. At infinity $C$ has one positive direction at precisely the two places where $-\Delta_j$ is positive, none at the remaining place. Choose a real vector in $C\otimes_{\mathbf Q}\mathbf R$ with nonzero component squares having these signs and positive sum. Balance that sum with a nonzero $R$-coordinate. The rational nulls are dense on the real projective quadric by projection from a rational point (the omitted tangent section has empty interior). Therefore we may arrange the same open conditions on a rational null $(r_0,v)$. With $c=h(v,v)$ the space $P=R\perp Ev$ is isotropic for the trace and $W''=P^\perp$ contains $T(S)$.

In both cases $P$ has signature $(2,2)$. Some rational null $w_*$ satisfies $q(w_*,Aw_*)\ne0$: otherwise the quadratic polynomial would vanish on the smooth quadric by density and be a multiple of its equation, impossible by self-adjointness and the different eigenvalues on $R$ and $Ev$. To use this choice at a geometric centre, **re-represent** $c$ in $P_0^\perp\cap W'_j$ as proved in §3, and move the entire embedding along an $E$-isometry of $W'_j$ by Witt extension. Extend it by the identity on $R$; it commutes with $A$ and transports the null as well. This does not assert that the given $T(S)$ is Hodge at the centre. Only the line and the companion there need to be algebraic.

Now §§5–6 of the Hilbert proof apply unchanged: the line cuts at most one equation on the three-dimensional initial eigenball vector space, the primitive null has an algebraic companion after the small period adjustment, and the normalized ordinary seven-space has signatures $(2,5),(0,7),(0,7)$. Its ordinary rational perpendicular has signature $(1,1)$, enough for projectivity. Move the embedded period of $S$ into the resulting analytic open of that seven-space by an $E$-isometry of the **whole seven-space**. The real orthogonal group is transitive on the oriented positive planes when both components are allowed; approximate a product of reflections by reflections in $E$-vectors. The moved $T(S)$ now maps isometrically and with the correct period into the ordinary $H^2(Y)$, so by Witt it extends to a rational Hodge isometry $H^2(S^{[2]})\to H^2(Y)$: the ambient rational forms agree and the perpendiculars are algebraic. Use [Markman, Theorem 1.1](https://arxiv.org/pdf/2204.00516#page=2), including the indicated cup product by $c_2$ in the degree-reversing case, and the incidence and transpose computation of §7. Project using the full Néron–Severi inverse Gram matrix. This gives the prescribed action $2+t_j$ on $T(S)$ and hence $E$. If the marking includes additional primitive algebraic vectors, the action on them is restored by divisor products: their subspace and its orthogonal are $E$-stable by Hodge compatibility and self-adjointness. No approximation step treats a non-Hodge map as algebraic, and no nonisometric similarity is used.

## 7. Exact four-dimensional sections inside arbitrary seven-spaces

Let $F$ be **any** seven-space of K3 signatures, $a=-\det F$, and let $S_j$ be the finite set of bad places in (2). For $z$ the square of a vector spanning a totally negative $E$-line in $F$ the precise criterion is
\[
 F\ominus\langle z\rangle\hookrightarrow W'_j
 \quad\Longleftrightarrow\quad z\not\sim a\Delta_j\text{ in }E_v^\times/E_v^{\times2}\quad(v\in S_j).       \tag{7}
\]
Indeed $d=-a/z$ is the determinant of the six-space. Exactly when $z\sim a\Delta_j$ the binary remainder is forced hyperbolic. There the six-space sign is $s_v(F)(d,z)_v=s_v(F)(a,-\Delta_j)_v$, proving (7). At every bad place $F_v$ is universal, so one can avoid that single square class. Approximate such local vectors and any prescribed negative active normal simultaneously by weak approximation in the vector space. The compact signs are automatic. Thus passing sections are dense even among real hyperplane positions, and their positive period planes approximate the corresponding incident planes by continuity. In a marked ample open take very general periods on each section: the transcendental rank is 18 and the Picard rank is four. The $E$ action is algebraic even on every special realized period of these sections by §6.

For $F=2\Phi_0$ the two excluded classes for fixed $j$ are $26$ at 2 and $13$ at $t_j\equiv7\pmod{13}$, by (4). This gives a concrete strict boundary: the line of square $-6$ obtained from three unit coordinates of the negative $-2I_3$ has class $26$ at 2 since $-3/13\equiv1\pmod8$ in $\mathbf Z_2$. Its six-space fails for **all** three graphs. This is an actual rational section in the primitive degree-two space, not a claim of nonalgebraicity. If an ample presentation is required, move the rational marking of the whole primitive space first: the complement of integral square $-2$ walls is open dense in the real period domain (local finiteness by bounding perpendicular roots on compact sets), and rational reflections approximate real ones. The period theorem and the chamber choice then give ampleness. Conversely a section with normal $-2$, such as the standard mirror six-space, passes for every $j$.

Two further checks on the scope are possible using the earlier integral donors. The rank-six types of [IX.21](ix-dihedral-spaces.md) and of [the four-line dihedral quartic](ix-dihedral-construction.md) have rational trace determinants $7$ and $3$ modulo squares, respectively. In the first case use [the saturated lattice calculation, §6](../reviews/ix-dihedral-source-ref.md); in the second use the determinant 27. Their integral adjacency preserves the transcendental lattice and makes it an $O_E$-module, so at odd split primes their $E$-forms are unimodular by the same trace-dual argument as for $V$. Their $E$-determinants are respectively $7,3$: away from split primes parity is determined by the norm, and a totally positive element with square ideal is square. For the latter fact Minkowski gives class number one ($2\sqrt{49}/9<2$), and $t,t_2,-1$ span the unit signatures, so by the unit theorem all positive units are squares. At nonsplit odd primes different from the indicated determinant prime the signs are positive by comparison of the unimodular traces with $\langle1,1,1,1,1,d\rangle$ using the conjugate-sum argument ($d=7$ or $3$). At the determinant prime $-\Delta_j/d$ has odd valuation. For $d=7$ the dyadic ratio $-\Delta_j/7\sim13$ is nonsquare. For $d=3$ one needs the dyadic sign: at 3 the rational trace has sign $-1$ by cancellation of $H\perp\langle-6,-2\rangle$ from the K3 lattice. This is also the sign of the trace of $\langle1,1,1,1,1,3\rangle$, namely $(3,3)_3$, so the $E$-sign at 3 is positive. Thus all odd signs are positive and so is the dyadic one by reciprocity. Both donors pass the six-space test; this does **not** embed either entire donor in a degree-two primitive seven-space, which was the different, obstructed question in those papers.

## 8. What the square assertion means

At Picard number one the Hodge endomorphism field is exactly $E$ once $E$ acts. Indeed the transcendental structure is simple by polarization and the absence of rational $(1,1)$ vectors. Evaluation on the period embeds its endomorphism algebra into $\mathbf C$ and adjunction there acts by complex conjugation. A proper larger field would have degree 21 and trivial involution, forcing the two period lines into one one-dimensional character space. Thus the field action gives all rational Hodge classes on the square, together with divisors and points.

The same square conclusion holds for all the covered ranks $n\le5$. In detail, for a larger endomorphism field $K$ with trivial involution the relative dimension is at most two in these ranks. Dimension one is impossible as above; in dimension two the skew operator $(x,y)\mapsto(-d_2 y,d_1 x)$ for a diagonal $K$-form $\langle d_1,d_2\rangle$ preserves the two isotropic period lines and is Hodge, contradicting that $K$ is the full field of scalar endomorphisms. If the involution is nontrivial, norm-one elements span the field: for any skew $x$ the elements $(1+rx)/(1-rx)$ for rational $r$ have norm one, and every rational linear functional annihilating them annihilates the derivative $2x$ at zero by rational-function identity. Products of skew elements span the fixed field as well. The norm-one isometries extend by identity on the algebraic space and are algebraic by [Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852#page=2). In rank six a larger self-adjoint sextic field with relative dimension three is not ruled out; in that case this argument gives the cubic cycles, not automatically all sextic cycles. Very generally on a full rank-six section the field is exactly $E$: any rational operator preserving all periods on an open is scalar on the span of the irreducible active quadric, hence by Galois conjugacy is an $E$-scalar; discard the countably many proper extra endomorphism loci. No rank-six or lower conclusion is a Picard-one conclusion, and density of the sections does not extend their cycles to the remaining points.
