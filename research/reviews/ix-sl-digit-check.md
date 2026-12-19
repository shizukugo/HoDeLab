# Independent check of the order-nine orbital orders

**Verdict.** The four projected orders in [the modular argument, §§3–4](ix-sl-mod-ref.md) are correct. In particular the last conductor is exactly $2^{2b}O$, not just an unspecified even conductor. The cyclic-carry certificate works, including its equality case. There is no second mod-two exclusion in that row. The qualifications below concern the meaning of the projected order, reduction versus quotient by two, the range of the symmetric-power calculation, and the prime used in the Gauss sums. This check is about permutation modules, not the geometric exclusion in §2 of that argument.

Let $f$ be positive and odd, $s=2^f$, $q=s^3$, $K=\mathbf F_q$, $K'=\mathbf F_{q^2}$, $k=\mathbf F_s$, $G=\mathrm{SL}_2(K)$, $T_0=\mu_{q+1}\subset K'^\times$. Use the cuspidal character $C_\theta$ with $\theta$ of order nine on $T_0$. Put
\[
 x=\zeta_9+\zeta_9^{-1},\quad E=\mathbf Q(x),\quad O=\mathcal O_E,\quad R_c=\mathbf Z+2^cO.
\]
For the **image** $A_H$ of $\operatorname{End}_{\mathbf ZG}(\mathbf Z[G/H])$ on this multiplicity-one packet, the answer is

| $H$ | $A_H$ | $[O:A_H]$ |
|---|---|---:|
| $T_0$ | $R_1$ | $4$ |
| dihedral, index three in $N_G(T_0)$ | $O$ | $1$ |
| $\mathrm{SL}_2(k)$, $3\nmid f$ | $O$ | $1$ |
| $\mathrm{SL}_2(k)$, $f=3b$ | $R_{2b}$ | $2^{4b}$ |

At $s=2$ the middle two cases agree up to conjugacy. The conductor of $R_c$ in $O$ is $2^cO$: if $n+2^cz$ is in the conductor, then $nx\in R_c$, forcing $2^c\mid n$ in the power basis. This is an assertion neither about the full Hecke algebra nor about the full integral multiplier order of a K3 lattice.

## 1. Global order and local test

The character has values $q-1,-1,0,-\theta(z)-\theta(z)^{-1}$ at the identity, a nontrivial unipotent, a regular split element, and a regular nonsplit element of eigenvalue $z$, respectively. As a check it is the virtual character $\mathrm{St}-1+\operatorname{Ind}_{T_0}^G(1-\theta)$, with $\mathrm{St}$ the projective-line character minus one. The involutions number $q^2-1$, each nonsplit element determines its unique torus, and these tori number $q(q-1)/2$ (the eigenlines are unordered conjugate pairs). Thus the squared character sum is $(q-1)^2+q^2-1+q(q-1)(2(q+1)-4)/2=|G|$; the positive virtual degree gives irreducibility. The sum on the full torus is $q+1$; on the indicated dihedral subgroup it is $q+1-(q+1)/3=|H|$. On $\mathrm{SL}_2(k)$ it is $q-1-(s^2-1)+s(s-1)=|H|$: the nonsplit $k$-tori stay nonsplit and the restriction of $\theta$ to $\mu_{s+1}$ has order three since $s^2-s+1\equiv3\pmod9$. These verify the fixed-line hypothesis.

The orbitals are a $\mathbf Z$-basis since matrix entries must be constant on pair orbits. For $d_g=|H\cap gHg^{-1}|$, the orbital of $g$ has valency $|H|/d_g$ and eigenvalue
\[
 \lambda_g=\frac{a_g}{d_g},\qquad a_g=\sum_{h\in H}C_\theta(gh).
\]
Indeed the unit fixed-line coefficient is the trace of $g$ times the averaging projector, $a_g/|H|$. Summing that coefficient over the neighbors multiplies by the valency; the inverse convention gives the same answer by reality. Thus $\lambda_g\in E$ is integral as an eigenvalue of an integer matrix, and $a_g=d_g\lambda_g\in A_H$. Integral group-algebra class sums act by $1,-(q+1),0,-q(\theta(z)+\theta(z)^{-1})$ by class size divided by degree. Their additive span is exactly $\mathbf Z+qO$ since $1,x,x^2-2$ is an integral basis. These are class sums from $\mathbf ZG$, not a computation of the center of the commuting algebra.

Here $x^3-3x+1=0$, of discriminant $81$, and $y=x+1$ satisfies $y^3-3y^2+3=0$, Eisenstein at three. Thus $O=\mathbf Z[x]$: only three could divide the index, and Eisenstein excludes it (K. Conrad, [*Totally ramified primes and Eisenstein polynomials*, Theorem 2.3](https://kconrad.math.uconn.edu/blurbs/gradnumthy/totram.pdf)). The cubic is irreducible modulo two. Consequently $2O$ is the only dyadic prime, $O/2O=\mathbf F_8$, and $O\otimes\mathbf Z_2$ is unramified of degree three. Every odd-prime localization of $A_H$ equals that of $O$ **including at three**, since $qO\subset A_H$. This also proves $A_H\otimes\mathbf Q=E$.

Entrywise squaring on $G$ acts on the raw sums by the automorphism $\sigma$ induced by $\zeta_9\mapsto\zeta_9^2$ and preserves intersection sizes. It preserves the subfield group and takes each other $H$ to a conjugate: the nonsplit tori are conjugate, and squaring on the odd rotation group is bijective, so reflections can be matched by rotation conjugacy. Hence $A_H$ is $\sigma$-stable. If $A_H\subset R_c$ and $y=n+2^cz\in A_H$ with $n\in\mathbf Z$, $z\in O$, $\bar z\notin\mathbf F_2$, then $1,\bar z,\bar z^2$ are independent over $\mathbf F_2$ by degree three. Therefore $1,2^cz,2^c\sigma(z)$ span a sublattice of $R_c$ of **odd** index, contained in $A_H$. But $R_c/A_H$ is killed by $q$, so $A_H=R_c$. This avoids any ambiguity about irreducibility: Frobenius fixes the constants in $\mathbf F_8$, and is irreducible on the additive quotient by those constants.

For the first-order obstruction in [the even-group argument, §4](../proofs/ix-sl-even.md), if this projected action preserves the primitive integral K3 lattice and is self-adjoint, it preserves the dual. The nonzero cyclic dyadic discriminant then yields a unital character to $\mathbf F_2$ on its quotient by two. This is impossible for $O$. For $c>0$ the image of $R_c$ **in** $O/2O$ is $\mathbf F_2$, but $R_c/2R_c$ is not that field: it has a two-dimensional square-zero ideal with residue field $\mathbf F_2$. The character exists on the order; that is not a geometric realization.

## 2. Checks of the first three rows

Set $a=(q+1)/9$. For $k'=a,2a$, the character reduced at two is the trace of $S_{k'-2}\oplus S_{q-1-k'}$ with $S_n=\operatorname{Sym}^n D$ on the defining module and $S_{-1}=0$. Summing the weights $n,n-2,\ldots,-n$ gives zero on nonidentity split elements, and dimension gives the two repeated-eigenvalue cases. Modulo $q+1$ the two weight lists together contain every residue except $\pm k'$ once: each list is injective, the lists have opposite parity and the two maxima sum to $q-3$ when both are present. The omissions follow by parity and size. This gives the nonsplit trace and works also for $q=8$.

Work over $\overline{\mathbf F}_2$. The binary tensor $D_j$ of defining twists at the one-bits of $0\le j<q$ is simple: the upper-translation polynomials have degree $\le j<q$ and their single-bit coefficients are the separate raising maps. Thus the fixed space is the highest line. Any nonzero submodule has a fixed vector (commuting unipotents), and the lower-translation coefficients on that line give all basis tensors. The highest split weights distinguish the simples except $0,q-1$, of distinct dimensions. **For $0\le n<q$**, $D_j$ occurs in $S_n$ once if $n=j+2h$ with $h\ge0$ bit-disjoint from $j$, and otherwise not at all. In odd degree $2l+1$ one gets $D\otimes S_l^{(1)}$; in degree $2l$ the even-even subspace and the odd-odd quotient give $S_l^{(1)},S_{l-1}^{(1)}$, using determinant one. Recursing, an odd digit of $j$ forces a zero digit of $h$ and an even digit allows the two choices. No general finite-group assertion in degrees $\ge q$ is required.

To distinguish the two reduced raw sums it suffices that one label of differing multiplicity parity has $N_j=\sum_{h\in H}D_j(h)\ne0$. Indeed the group algebra acts onto the product of the matrix algebras on these pairwise distinct simples. Directly, in $\bigoplus_jD_j^{\dim D_j}$ put a basis of each $D_j$ in its successive copies. The vector so obtained generates: otherwise a simple quotient killing it would, by Schur's lemma, give a nontrivial linear dependence in one basis. This proves simultaneous surjectivity, and the matrix trace pairing is perfect even in characteristic two. The two reduced functions are pointwise squares of one another, so a difference gives a non-prime-field residue.

* For the dihedral group put $m=(q+1)/3$. The rotational norm retains $0,\pm m$ modulo $q+1$. Each occurs once and weight zero occurs only on the trivial simple, since a nonempty signed sum of distinct binary powers cannot vanish and has absolute value $\le q-1$. The two other weights are exchanged by a reflection, so lie in the same simple with nonzero norm after applying one plus the reflection. They can only come from the larger symmetric power. Its weights as **integers** are even for $k'=a$ and odd for $k'=2a$. The labels must differ since all integer weights of $D_j$ have parity $j$, and neither of these labels can occur in the other module as it would carry the same two residues. This proves $A_H=O$.
* If $3\nmid f$ take $j=6(q-1)/7$, with set bits at indices $1,2\pmod3$. In $S_{q-1-a}$ the required $h=(q-8)/63=8\sum_{i=0}^{(f-3)/2}64^i$ is disjoint, the sum empty for $f=1$. Both small terms are below $j$; $q-1-2a$ is odd. Modulo $f$ each index occurs twice among the set bits. The matrix coefficient taking the upper-left and lower-right entries once each per index equals $x_0^{s-1}w_0^{s-1}$ on $H$. For $x_0w_0\ne0$ there are $s-1$ or $2s-1$ choices of the other entries, both odd, giving norm coefficient one. Again $A_H=O$.
* For $T_0$ set $F(t)=-\sum_{z\in T_0,\ z+z^{-1}=t}\theta(z)$, so $F(0)=-1$ and $C_\theta(g)=F(\operatorname{tr}g)+q[g=1]$. Write $g(y)=uy+vy^q$ on $K'$ with determinant $N(u)+N(v)=1$. If $u=0$ then $a_g=-(q+1)$. Otherwise write $u=c z_0$ with $c\in K^\times,z_0\in T_0$; all $c$ occur by norm surjectivity. The nonzero torus traces occur twice and are the $t$ with $\operatorname{Tr}_{K/\mathbf F_2}(1/t)=1$ by the quadratic splitting criterion. Thus $a_g=-1+2\sum_t F(ct)+q[g\in T_0]$ over those traces; $d_g$ is odd, proving containment in $R_1$. Modulo two, $(a_g+1)/2$ equals $U(c)=\sum_{z\in K^\times}\operatorname{Tr}_{K/\mathbf F_2}(c/z)\bar F(z)$. For the exponent $a$, $\bar F=p_{a-2}+p_{q-1-a}$ where $p_n(X)=\sum_j\binom{n-j}j X^{n-2j}$, $p_{-1}=0$, by the symmetric-power trace recurrence. Its degree is $<q-1$, so power summation identifies the coefficient at $c^{2^i}$ of $U$ with that at $X^{2^i}$ of this polynomial. At $X$ this is zero since $a\equiv1\pmod8$; at $X^4$ it is one since $n=q-1-a\equiv6\pmod{16}$ and $\binom{(n+4)/2}{4}$ is odd, also for $q=8$. Squaring cyclically permutes these binary coefficients as functions on $K$; degree $<q$ gives uniqueness, so $U^2\ne U$. The odd-index test with $y=a_g,n=-1$ gives $R_1$.

## 3. Dyadic Fourier computation for $f=3b$

Choose compatible Teichmüller lifts $[z]$ in the integers $W$ of the unramified extension with residue field $K'$. Explicitly, lift a monic degree-$6f$ irreducible binary polynomial defining $K'$ to $\mathbf Z_2$ and take the quotient by that lift. This is complete finite free with field reduction, and each nonzero element is a power of two times a unit. The simple roots of $X^{q^2-1}-1$ lift uniquely, hence multiplicatively ([Stacks, 04GM](https://stacks.math.columbia.edu/tag/04GM)). Choose the embedding so $\theta(z)=[z]^{-a}$, up to conjugacy. The reductions of $1,x,x^2$ are independent over $\mathbf F_2$ in $K'$. By successively dividing coefficients by two this gives
\[
 O\cap 2^jW=2^jO\qquad(j\ge0).
\]
Thus estimates below in $W$, normalized by $v(2)=1$, imply the asserted global dyadic congruences on algebraic integers. Individual Gauss sums need not be in $E$.

For a binary field $L$ in $K'$ use $\psi_L(z)=(-1)^{\operatorname{Tr}_{L/\mathbf F_2}(z)}$, $G_L(r)=\sum_{z\ne0}[z]^{-r}\psi_L(z)$, and write $w(r)$ for binary weight of the least nonnegative residue modulo $|L|-1$. Then
\[
 2^{-w(r)}G_L(r)\equiv1\pmod{2W}.
\]
For nonzero residues this is the binary Stickelberger congruence, not just its valuation statement: see Göloğlu–McGuire–Moloney, [*Acta Arith.* **148** (2011), Theorem 2.1, pp. 271–272](https://www.impan.pl/shop/publication/transaction/download/product/82372#page=3), [DOI](https://doi.org/10.4064/aa148-3-4). Their $g(r)=-G_L(r)$, $\pi=-2$, and all binary digit factorials equal one. For the trivial residue $G_L(0)=-1$. Independently, for $|L|>2$, expanding the sign as $1-2\operatorname{Tr}(z)$ with trace a bit gives $G_L(1)/2\equiv\sum z^{-1}\sum_i z^{2^i}=1$; Frobenius gives each single bit. For positive disjoint $u,v$ with $u+v<|L|-1$, grouping by the sum of arguments gives $G_L(u)G_L(v)=J G_L(u+v)$; the zero-sum term vanishes by nontriviality. Modulo two $J=\binom{|L|-1-v}{u}=1$ by expansion and power summation, since all one-bits of $u$ occur in the complement of $v$. This proves the leading unit by induction.

Let $\mathcal R=\{0<r<q^2-1:r\equiv a\bmod(q+1)\}$. Its elements give all residues modulo $q-1$ once, by coprimality. With $B(t)=\sum_{z\in T_0}\theta(z)\psi_K(t(z+z^{-1}))$ we have $B(0)=0$ and
\[
 B(t)=(q-1)^{-1}\sum_{r\in\mathcal R}G_{K'}(r)[t]^r\quad(t\ne0).
\]
Indeed $\psi_{K'}(tz)=\psi_K(t(z+z^{-1}))$ and $K'^\times=K^\times\times T_0$, so the transform against $[t]^{-r}$ is precisely $G_{K'}(r)$.

### Digit bounds and equality

The three bounds needed are
\[
 w(r)\ge f,\qquad (s-1)\mid r\ \Longrightarrow\ w(r)\ge5b,\qquad
 w(r)+w(i)+w(j)+w(l)\ge8b
\]
where $r\in\mathcal R$, and the last inequality assumes $r+2i+(s+1)j\equiv0\pmod{q-1}$, $l\equiv i+j\pmod{s-1}$. Use $q-1$ for the weights of $i,j$ and $s-1$ for $l$.

Write $r=L+qU$ with $3f$ bits per half. Remove all $c$ common bits from both halves, obtaining $L',U'$ and $r'\in\mathcal R$. Set $N=q-1-L'-U'$, the unused bit mask. Since $L'-U'-a=t(q+1)$ with $t=0,-1$, and $a=\sum_{h=0}^{f-1}(-1)^h8^h$, the signed octal blocks $d_h$ of $L'-U'$ satisfy
\[
 C_0=-t,\quad C_{h+1}=(C_h+d_h-(-1)^h)/8,\quad C_f=t.
\]
Integrality follows successively by the congruence. The adjusted carries $c_h=(-1)^hC_h$ are cyclic since $f$ is odd, and $(-1)^hd_h=1-c_h-8c_{h+1}$. Since $|d_h|\le7$, from state zero the adjusted digit is $1$ or $-7$, and from state one it is $0$. The three signed representations of one use respectively the lowest one, two, or three positions. The digit $-7$ uses all three and forces an empty next block. Thus $N$ is cyclically tiled, **low bit first**, by $011,001,000$, or the two-block tile $000,111$. Each tile uses at least one signed bit per block on average, giving $w(r)\ge w(r')\ge f$.

Fold the $3f$ positions modulo $f$ and call the resulting counts $m_u$. Put $p=\#\{u:m_u\ge2\}$ and $w_0=w(N\bmod(s-1))$. In successive triples $(x_0,y_0,z_0)$ of counts we have $0\le x_0\le y_0\le z_0\le3$ and next $x'_0\le3-z_0$, because an initial one in a block requires a preceding $000$. The row permutation at the fold boundary does not change this inequality. If $T$ is the integer with these uncarried octal digits $x_0+2y_0+4z_0$, then $T<3(s-1)$ since the all-three pattern is impossible. Starting at $h=\lfloor T/(s-1)\rfloor$ gives carries $0,1,2$ and returns to that carry, since $T+h=sh+(T\bmod(s-1))$. In particular the output represents **zero**, not all ones, in the zero-residue case.

Here is the full finite check of the telescoping step. Suppress the subscripts on $(x_0,y_0,z_0)$ within this calculation. Use the potential
\[
 P=\begin{pmatrix}1&0&0\\0&1&0\\2&0&2\\1&1&0\end{pmatrix}
\]
with rows $x$ and columns $h$. I enumerated the 105 transitions by these loops, taking the maximum of each score for each starting state:

```
for 0 <= x <= y <= z <= 3, 0 <= h <= 2, 0 <= X <= 3-z:
    H, u = divmod(x + 2*y + 4*z + h, 8)
    V = count(entries of (x,y,z) >= 2) - popcount(u) - 1
    W0 = x+y+z - 2*popcount(u) - 4
    scores = (V + P[X,H], W0 + P[X,H])
```

The respective maxima are
\[
 \begin{pmatrix}1&0&0\\0&0&-1\\1&0&2\\0&0&-1\end{pmatrix},\qquad
 \begin{pmatrix}1&-1&0\\0&1&-1\\2&0&2\\1&1&-1\end{pmatrix}.
\]
Both are bounded by $P$. Summing on the cycle proves $p-w_0\le b$ and $w(N)-2w_0\le4b$. Of the twelve transitions attaining $W_0+P[X,H]=P[x,h]$, eleven end at $(0,2)$ and the other is $(2,2)\xrightarrow{222}(1,2)$, whose target has strict inequality. The only equality cycles therefore stay at $(0,2)$, with triples $013,033$ and outputs $0,4$ respectively.

If $s-1\mid r$ and $D$ is the sum of powers of two at the common positions, then $N\equiv2D\pmod{s-1}$, so $w_0\le c$. Hence $w(r)=3f-w(N)+2c\ge5b$. For the four-weight bound one may remove each common bit at position $v$ while adding $2^v$ to both $i$ and $l$ in their residue rings. The constraints persist and total weight cannot increase. For disjoint halves we have $N\equiv2i+(s+1)j\pmod{q-1}$ and $N\equiv2l\pmod{s-1}$, whence $w_0=w(l)$. A bit of $i$ supplies one bit, a bit of $j$ two in the same folded position. Cyclic binary carrying modulo $q-1$ cannot increase the sum of ceilings of half the folded counts: removing two lowers one term by one and adding one increases another by at most one. An all-ones zero residue may be deleted. Thus $w(i)+w(j)\ge\sum_u\lceil m_u/2\rceil=w(N)-p$; here $0\le N<q-1$ since $r'\ne0$. Adding $3f-w(N)+w_0$ proves the bound $3f-b=8b$.

### Raw sums and even denominators

Let $M(t)=\operatorname{Tr}_{K/k}(tg)$ entrywise. Additive inversion of $-B$ gives
\[
 a_g=q[g\in H]-q^{-1}\sum_{t\ne0}B(t)\left(s^3[M(t)=0]+s\sum_{v\in k^\times}\psi_k(v+\det M(t)/v)\right).
\]
For the parenthesis impose determinant one by additive orthogonality on all four entries. The zero multiplier gives $s^4[M=0]/s$; for nonzero multiplier $v$ the two bilinear sums give $s^2\psi_k(\det M/v)$ before the factor $\psi_k(v)/s$. This also gives $s^3-s=|H|$ at $M=0$. The three diagonal determinant terms and the three mixed terms give
\[
 \det M(t)=\operatorname{Tr}_{K/k}(t^2+\gamma t^{s+1}),\qquad \gamma=\operatorname{tr}(g^{-1}g^{(s)}),
\]
using the mixed term $\operatorname{tr}(\operatorname{adj}(A)B)$ for two matrices. The zero-multiplier contribution is divisible by $2^f$ since $s^3=q$ and $v(B(t))\ge f$.

In the other term substitute $t=vz$. The factor outside is $-s^{-2}$ and the summand is $B(vz)\psi_k(v)\psi_K(vz^2)\psi_K(v\gamma z^{s+1})$. Multiplicative inversion with indices $r,l,i,j$ forces $r+2i+(s+1)j=0$ modulo $q-1$ and $r+l+i+j=0$ modulo $s-1$, hence $l=i+j$ modulo $s-1$. For $\gamma=0$ the last factor is one, corresponding to $j=0$ with unit coefficient. All inversion denominators are odd. The bound is $8b-2f=2b$, proving $a_g\in2^{2b}O$ and the same for $\lambda_g$ **only so far when $d_g$ is odd**.

For $g\notin H$ the intersection is $C_H(g(g^{(s)})^{-1})$. If even, an involution in it can be taken to an upper translation by $H$-conjugacy. Its centralizer in $G$ consists of translations; thus $g(g^{(s)})^{-1}$ is itself a nontrivial translation, giving $d_g=s$. The bottom row of $g$ is fixed by $s$-power; matching it by a matrix of $H$ leaves a representative $u(c)=\left(\begin{smallmatrix}1&c\\0&1\end{smallmatrix}\right)$, $c\notin k$. Conversely each such representative has $d_g=s$.

For $h\in H$ with lower-left entry $z\ne0$, each fixed $z$ and trace occurs $s$ times and the new trace is $\operatorname{tr}h+cz$. For $z=0$ the total is $-s$ since only diagonal entries both one contribute. Moreover $\sum_{t\in k}F(t)=-\sum_{z\in\mu_{s+1}}\theta(z)=0$. The plane $L_c=k+kc$ is the kernel of $\operatorname{Tr}_{K/k}(\alpha\,\cdot)$ for a nonzero trace-zero $\alpha$, up to $k^\times$; all such classes occur by nondegeneracy of the trace pairing. **Counting before reducing** and then using orthogonality on this plane gives
\[
 \lambda_{u(c)}+1=\sum_{t\in L_c}F(t)=-\frac{1}{s}\sum_{v\in k^\times} B(v\alpha)
 =-\frac{s-1}{s(q-1)}\sum_{\substack{r\in\mathcal R\\s-1\mid r}}G_{K'}(r)[\alpha]^r.
\]
Thus $v(\lambda_{u(c)}+1)\ge5b-f=2b$. Together with $\lambda_g=1$ on $H$, this gives $A_H\subset R_{2b}$. All orbital residues modulo two equal the respective valencies.

### Leading term and sharpness

Equality $w(r)=5b$ with $s-1\mid r$ requires $c=w_0$ in the common-bit count and equality in the second potential bound. In particular the shifted common positions have no collisions modulo $f$: any carry reduces weight. The only triples are $013,033$. Every row now has last unused bit one, so there are no $000$ blocks and no $111$; all adjusted signed digits are one with the signs determined by their unused masks. In a $013$ column there is one $011$ row and two $001$ rows. In a $033$ column there are three $011$ rows, and the output four requires a single common pair at a middle position, in any one row. There are no other pairs.

Consequently in column $h=0,\ldots,b-1$ with $D_0=1+s+s^2$ the possible contributions to $r\bmod(q-1)$ are
\[
 8^h(3D_0-2s^j),\qquad 8^h(D_0+4s^j),\qquad j=0,1,2.
\]
Each choice reconstructs the unique signed halves and reinserted pairs, and all choices are independent. Both parenthesized expressions are seven modulo $s-1$, giving $7\sum_h8^h=s-1$; the resulting $6^b$ exponents are distinct even modulo $q-1$ by the bijection for $\mathcal R$.

Write $\alpha_j=\alpha^{s^j}$ and $e_i$ for their elementary symmetric functions. The leading residue of $(\lambda_{u(c)}+1)/2^{2b}$ is the sum of $\alpha^r$ over exactly these exponents by the Gauss leading unit. The one-column sum is $e_3^3\sum_j\alpha_j^{-2}+e_3\sum_j\alpha_j^4=e_3e_2^2$, since $e_1=0$. Multiplying the successive eighth-power twists yields
\[
 \boxed{(e_3e_2^2)^{(s-1)/7}}\in\mathbf F_8^\times.
\]
Indeed $e_2=0$ would give $\alpha^3=e_3\in k$, hence $\alpha\in k$ by bijectivity of cubing in both fields, contradicting $\alpha\ne0$ and trace zero. Scaling by $k^\times$ does not change the result. For a basis $p_0,p_1$ of the trace-zero plane, set $\alpha=p_0+t p_1$, writing each conjugate as $p_0^{s^j}+t p_1^{s^j}$ for $t\in k$. The displayed expression is a polynomial in $t$ of degree exactly $s-1$ because its leading coefficient is the nonzero expression at $p_1$. It cannot equal one at all $s$ inputs. This gives a non-prime residue and proves sharpness by §1.

## 4. Independent finite arithmetic checks

These are checks, not the proof for general $b$.

* For $b=1$ the minimum over all $r\in\mathcal R$ was $3$. Enumerating the $511^2=261121$ pairs $(i,j)$, fixing $r$ uniquely by the first congruence and $l$ by the second, gave minimum four-weight sum $8$ at $48$ pairs. For $s-1\mid r$, enumerating $r=a+t(q+1)$, $0\le t<q-1$, $2t\equiv-a\pmod{s-1}$ gave $73$ candidates and six minimizers of weight five with residues $77,91,105,203,217,329$ modulo $511$. For $b=3$ the same restricted enumeration gave $262657$ candidates and $216$ minimizers of weight $15$. In both cases the complete minimizing residue sets matched the column formula.
* I also counted by ordinary character sums without Gauss sums. For a trace $t$, compute $D_0(t)=0,D_1(t)=t,D_{j+1}(t)=tD_j(t)+D_{j-1}(t)$ in characteristic two. For $t\ne0$ the nonsplit test is $D_{q+1}(t)=0$. In this case $D_a(t)$ equal to $0,1,\bar x,\bar x^2,\bar x^4$ gives $F(t)$ equal to $-2,1,-x,2-x^2,-2+x+x^2$, respectively, by the orders $1,3,9$. For $q=8$ use $\mathbf F_2[r]/(r^3+r+1)$, $\bar x=r$, $T_0=\langle\left(\begin{smallmatrix}0&1\\1&r\end{smallmatrix}\right)\rangle$ and the dihedral subgroup generated by the cube and the coordinate swap. Counting all $504$ elements gave, for example, $d_{u(1)}=1$ and eigenvalues $-1+2x$ and $4-x-2x^2$ respectively.
* For $q=512$ use $K=\mathbf F_2[R]/(R^9+R^4+1)$, $\bar x=R^4+R^3+R^2$. For $u(R)$ the $64$ plane values of $F$, in order $-1,0,-2,1,-x,2-x^2,-2+x+x^2$, had counts $1,31,4,9,9,5,5$; thus $\lambda=-1-4x$. All nine projective trace-zero classes agreed with the boxed residue computed independently from $e_2,e_3$.
* For a covering check at $q=512$, a nonidentity double coset can be moved on the left so its subline contains $R$: $H$ is regular on the complement of the standard subline because a non-scalar projective map over $k$ cannot fix a degree-three point, and the sizes agree. Moving on the right to map infinity to $R$ gives $z\mapsto R+v/(z+w)$. Right affine changes allow $v$ modulo $k^\times$ then $w$ modulo **additive** $k$. Normalize the matrix by $v^{-1/2}$. Over these $73\cdot64=4672$ representatives I counted $d_g$ by testing $ghg^{-1}\in H$ and summed the character over the $504$ elements of $H$. The frequencies for $d_g=1,7,8,9$ were $4599,36,9,28$; these count representatives, not distinct double cosets. Every odd-intersection scalar was in $4O$ and every even-intersection scalar in $-1+4O$. The identity orbital is separate.

Thus in the last row neither a raw-sum mod-two test nor the correctly divided orbital test contradicts the discriminant character. The exact order calculation supplies no existence statement for a surface, correspondence, or Hodge class.
