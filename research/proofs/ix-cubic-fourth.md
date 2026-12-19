# IX.131 · Integral Hodge classes on the fourth power, including ramification and characteristic two

Let $X$ be as in [IX.129](ix-cubic-integral.md). Suppose $V=H^1(C,\mathbf Z)$ is locally free of rank two over $R=\operatorname{End} J(C)$. Then the **integral Hodge conjecture holds on $X^4$**, in every degree. This applies to every real cubic with maximal order, and to every Gorenstein order realized in [IX.130](ix-cubic-orders.md). The auxiliary genus $h$ may be one. There is no unramifiedness condition at any prime.

Use $L,N,T,K=V\otimes U$ as in IX.129, with $T=K(2)$, $T^\vee=\tfrac12 K$. We work locally at each prime $p$, denoting $\mathbf Z_p$ by $O$ and $R\otimes O$ by $A$. Choose an $A$-basis so $V_p=A^2$. Write $[ij]=\det_A(v_i,v_j)$, and $(ij)=\langle u_i,u_j\rangle$ for the alternating pairing on $U_p$. The $V$ pairing has the form $\lambda([ij])$ for an $O$-linear functional $\lambda$ on $A$ inducing a perfect multiplication pairing. Indeed self-adjointness gives balancing, and alternation gives zero on each basis line (use balancing and torsion-freeness at two). Unimodularity gives perfection. Thus the scalar forms of $[ij]$ are all obtained from the $R$-pairings. Tensor identifications in what follows use the **unscaled** unimodular form on $K$ unless specified otherwise.

## 1. A saturated four-leg calculation

Denote the matchings $12|34,13|24,14|23$ by $a,b,c$, with edges ordered as displayed. For a matching $i$ let $P_i$ be the space of four-linear forms on $V_p$ obtained by evaluating an arbitrary $O$-bilinear functional on the two indicated determinants. Let $Q_i$ denote the product of the two $U$ pairings in the matching. The rational Hodge tensors on four $K$ legs, over $\mathbf Q_p$, are the span of $P_i Q_j$ by IX.128. The sum
\[
                     \mathcal P=P_a+P_b+P_c
\]
is saturated in all multilinear forms, and its only relations come from applying a linear functional on $A$ to the Plücker identity
\[
                  [12][34]-[13][24]+[14][23]=0.                       \tag{1}
\]
In fact these statements about the relations are valid after reducing modulo any power of $p$. Write the three bilinear functionals as $L_a,L_b,L_c$. Evaluate a putative zero sum with $v_1=x$, $v_2=t x$, $v_3=r y$, $v_4=s y$, where $x,y$ are the two standard basis vectors and $r,s,t\in A$. Then
\[
                     L_b(r,ts)+L_c(s,tr)=0.
\]
Putting $t=1$ gives $L_c=-L_b^{\rm tr}$; varying $t$ gives $L_b(r,ts)=L_b(tr,s)$, so $L_b(r,s)=\ell(rs)$. Subtract (1); the single remaining functional is zero by testing its two arguments freely. This proof uses the unit, not separability of $A/pA$. All relations modulo $p$ lift, proving saturation by Smith form. Also each $P_i$ is saturated, with quotient in $\mathcal P$ free: the submodule of bilinear functionals of the form $\ell(rs)$ is split by evaluation at $s=1$.

For $h\ge2$ the $Q_j$ are independent and saturated by testing on two separate symplectic pairs. For $h=1$ they have the single relation $Q_a-Q_b+Q_c=0$ and any two give a saturated basis by testing on the standard pair. Hence the integral four-leg lattice is exactly
\[
                        \mathcal W=\sum_{i,j}P_i Q_j.
\]
The same argument gives the saturated two-leg lattice of the forms $\ell([12])(12)$. This already handles all odd primes: the splitting off $N$ is integral there, and products of pairings on the curve factors descend by transfer with powers of two invertible. It remains to handle $p=2$.

## 2. Two scales of integral cycles

In the top four-transcendental projection use coordinates $z/16$ with $z\in\mathcal W$: this is the integral projection to $(T^\vee)^{\otimes4}$ in the unscaled identification. It is characterized on four lifts with projections $x_i/2$ by the top term $z(x_1,x_2,x_3,x_4)/16$. On replacing a lift by the pure $T$ class $x_i$ this contribution doubles. Two sorts of integral cycles are available:

* $z\in4\mathcal D$, where $\mathcal D=\sum_i P_i Q_i$, by products of the integral two-slot correspondences in IX.129, whose projections are $B_e/2$.
* $z\in8\mathcal W$, by using any $V$ matching and any $U$ matching on the four copies of the product of curves. Represent each $V$ pairing by the invariant normalized divisor of IX.129 §2 and each $U$ pairing by the full diagonal of $F$. The product is an integral cycle invariant under the simultaneous involution on all four product surfaces. Take the proper transform on the four blowups and push to $X^4$, dividing by two. The full diagonal ensures no component forces an entire surface slot to be a blown-up pair. Then exchanged components and the even degree on invariant components give divisibility as cycles. In $T$ coordinates $p_*$ on $K$ is the identity by IX.129, so the projected tensor is the unscaled pairing tensor divided by two, i.e. $z$ is eight times that tensor.

For the second construction one can simply use the **full diagonal of $F$** on each $U$ edge, since only the top projection is at issue. This has the same degree-one part and avoids all exceptional ambiguity even for vertical components of the $V$ divisors. Each $F$ coordinate is then variable on every component, independently of the $C$ coordinates. The strict transform pushes back to the original product cycle under the blowdown, so the top projection is unchanged by the projection formula. We use this full-diagonal choice throughout. The local $O$-linear combinations above are allowed since we are computing the submodule generated by integral cycle classes after tensoring with $O$.

## 3. Testing the leading tensor at two

Let an arbitrary integral Hodge tensor in $L^{\otimes4}$ have numerator $z$. Besides the leading term its rational components have either zero or two transcendental slots. We first prove $z\in4\mathcal W$. Evaluate on pure $T$ in positions one and two with $u_1,u_2$ orthogonal and integral lifts of the half projections in positions three and four. All lower terms vanish: the only possible surviving pair is $12$, whose alternating $U$ pairing is zero. Thus $z/4$ is integral on these tests. We may permute the positions. For $h\ge2$ isolate any $Q_i$ with two distinct symplectic pairs and take the two pure positions in different pairs. For $h=1$ set $u_1=u_2=x$, $u_3=u_4=y$ for a symplectic basis $x,y$, and permute to get a second independent evaluation. These two evaluation rows on the rank-two span have determinant a unit in a basis of any two $Q_i$. By §1 this proves $z=4w$ with $w\in\mathcal W$.

We claim that $w$ modulo two lies in the image of $\mathcal D$. In the next tests position one is pure $T$, the others are lifts in $L$ of half projections. Then the leading contribution is $w/2$. A lower term must pair position one with one other position. Whenever there is only one possible such partner $j$, the lower contribution depends on $v_1,v_j$ only through $[1j]$ with the other two lifts fixed. Indeed the two-slot Hodge factor on $T$ has precisely this form, and it does not see the arbitrary divisor part of the lift at $j$. Thus changing $v_1,v_j$ with determinant fixed, keeping all forced zeros and the other lifts fixed, leaves $w$ unchanged modulo two. The same is true if every partner is killed, in which case $w$ vanishes modulo two. These tests are over $O$ before reduction; no division in the residue algebra is used.

**Two or more auxiliary handles.** Isolate $Q_a$ by two disjoint symplectic pairs. Only slot two could partner slot one. Take $v_1=x$, $v_2=t x$, $v_3=r y$, $v_4=s y$ for the $A$-basis $x,y$. Thus that last possible partner also vanishes. The calculation of §1 over $A/2A$ shows that the $P_b,P_c$ terms of the coefficient of $Q_a$ reduce to a $P_a$ term by (1). The same test for each matching gives the claim.

**One auxiliary handle.** Work modulo two, writing $w=W_a Q_a+W_b Q_b$ with $Q_c=Q_a+Q_b$. With $u_1=u_2$ the first basis vector and $u_3=u_4$ the second, the value is $W_b$. Put
\[
                  v_1=r x,\qquad v_3=t x,\qquad v_2=s y,\qquad v_4=l y.
\]
The only possible partner of one is four. In a representation $W_b=L_a+L_b+L_c$ in the three matching spaces, the middle matching vanishes, the last depends on $r,l$ only through $rl$, so the first must do so as well. Taking $s=t=1$ and varying $r,l$ with fixed product shows its bilinear functional factors through multiplication. By (1) we obtain $W_b\in P_b+P_c$ modulo two. Permuting positions yields $W_a\in P_a+P_c$ and $W_a+W_b\in P_a+P_b$. Thus after subtracting diagonal terms the only possible remainder is
\[
                             \ell([14][23])Q_a                         \tag{2}
\]
for a linear functional on $A/2A$. Indeed write $W_a=A_a+C_a$, $W_b=B_b+C_b$ in the indicated spaces. Their sum condition implies $C_a+C_b\in P_c\cap(P_a+P_b)$, precisely the multiplication functionals by §1; remove $C_b Q_c$ and the other diagonal terms. Subtractions lift to actual cycles by §2, so the test on $w$ still applies.

There is a final constraint not visible in these three span conditions. Use the same $u$ pattern and $v$ pattern just displayed, with $r=s=t=1$ and $l$ arbitrary. **Interchange the loaded vectors in positions one and four**, keeping positions two and three and their lifts fixed. Position one remains the pure slot and four a half lift of its new vector. Before the interchange, the $12$ pairing vanishes by $U$ and $13$ by $V$; afterwards $12$ vanishes by $V$ and $13$ by $U$. The only possible lower term uses $14$, and its value is unchanged exactly over $O$: the two alternating signs cancel and the other lifts are unchanged. Therefore the leading numerators $w$ agree modulo two. But (2) was zero before and is $\ell(l)$ modulo two afterwards. This forces $\ell=0$. This last step avoids treating the three $U$ matchings as independent when $h=1$.

We have proved $z\in4\mathcal D+8\mathcal W$. Subtract the cycles of §2 to remove the four-transcendental part integrally.

## 4. The residual two-slot tensors

Project to the first two $T^\vee$ slots as in IX.129 §3. With no four-leg component the two remaining slots belong to $N^{\otimes2}$ integrally by primitivity, so the projected tensor is
\[
                    \tfrac14\sum_a B_{e_a}\otimes n_a,
          \qquad n_a\in N^{\otimes2}\otimes O
\]
for a basis of the order over $O$. To force every $n_a$ even, fix lifts $l_3,l_4$ with projections $v_3\otimes u_3/2,v_4\otimes u_4/2$, allowing zero. We need only a generating set of lifts, so take $v_3$ on either of the two chosen $A$-basis lines. Test with pure $T$ in slot one, choosing $v_1$ the corresponding basis vector and $u_1$ primitive perpendicular to $u_4$. Then $13$ vanishes by $V$ and $14$ by $U$. Choose the second half lift with $u_2$ pairing to one with $u_1$ and $v_2$ varying freely on the other basis line. The $12$ determinant runs over all $A$. Integrality implies
\[
                   \sum_a n_a(l_3,l_4)\,e_a\in 2A
\]
by perfection of the multiplication pairing. The lifts generate $L_p$ in each remaining position, and unimodularity and primitivity give $n_a\in 2(N^{\otimes2}\otimes O)$. Repeat for every paired position. Products of integral two-slot correspondences with divisors now remove all these terms. The pure divisor lattice is saturated. This completes the local proof; the finite-index argument of IX.129 §4 gives integral generation over $\mathbf Z$.

The argument uses only the four-leg invariant calculation, not an integral invariant theorem for jets of a possibly ramified group scheme. Nothing here establishes the necessary higher-leg saturation at ramified primes or the higher connected-diagram divisibilities at two.
