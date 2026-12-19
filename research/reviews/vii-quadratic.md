# VII.21 — quadratic escape, integral order and saturation

**Verdict: the proposed constants pass.** They concern the explicit VII.19 rational representation, not an automatic identification of every cubic-RM form with that one. The exponent nevertheless extends to arbitrary cubic RM (§4 below). An explicit choice of the negative coordinates gives an exact order, including an extra factor at odd $n$.

## 1. Pairings and the lower bound

On the two field triples the form is minus the $\theta^2$ coefficient of the reduced product. Put $u=1$, $v=1+\theta-\theta^2$, $t=\theta$. Since $v^2=2-\theta$ and $\theta v=1-\theta$, $(u,v)=1$, both are isotropic and $t$ is perpendicular of square $-1$. Identify $(u_1,v_1)$ and $(v_2,u_2)$ with the respective **integral** hyperbolic pairs $(e_i,f_i)$; the $t_i$ are only rational vectors, not integral summands of the even lattice. Scale both pairs to $(e_i/n,nf_i)$ and retain the orthogonal negative lattice $M_0$.

For $b=a+m\theta+l\theta^2$ the formulas in each triple are

$$bu=(a+l)u-lv+(m+l)t,\qquad bv=(m-l)u+(a+l)v-mt.$$

Hence $-l/n^2,(m-l)/n^2,a+l$ are the pairings with the two scaled isotropic vectors themselves and with the first dual partner. Already $bM_n\subset M_n^\vee$ forces $a\in\mathbf Z$, $m,l\in n^2\mathbf Z$. In fact $(m+l)t_1/n,-mt_2/n\in M_0^\vee$. Their norms are integral, so they belong to $M_0$ (the sole nonzero dual coset has norm $1/2$ modulo $\mathbf Z$). Evenness makes both integer multipliers even. Therefore set

$$s=\operatorname{lcm}(n^2,2n)=\begin{cases}n^2&2\mid n,\\2n^2&2\nmid n.\end{cases}$$

Then $O_n\subset E\cap (M_n\otimes M_n)^\vee\subset\mathbf Z+s\mathbf Z[\theta]$. In particular $49s^4\mid\operatorname{disc}(O_n)$ since the power-basis discriminant is 49 and the additive index inside $\mathbf Z[\theta]$ is at least, and divisible by, $s^2$. No maximal-order identification is required.

The field traces of $1,\theta,\theta^2,\theta^3,\theta^4$ are $3,1,5,4,13$. Thus

$$\operatorname{Tr}_E(b^2)-\operatorname{Tr}_E(b)^2/3=\tfrac{14}3(m^2+ml+l^2).$$

This is the **sum** of centered squares; divide by three for the mean. For nonscalar $b$ this yields $\max_\sigma|\sigma b|^2\ge14s^2/9$. An integral correspondence preserves $M_n$ since its integral action preserves $T$ rationally and $M_n$ is the saturated intersection. Its two pullback copies are disjoint by simplicity and the cubic similitude obstruction. The cup adjoints are Hodge-metric adjoints on these transcendental parts, so strict Cauchy–Schwarz indeed gives $d_1d_2>\max|\sigma b|^2$. In the sextic descent $2rd_i=l'\deg(Z\dashrightarrow\mathbf P^2)\le l'\deg X(Z)$ with $l'\le2$, $r\ge1$; no denominator is introduced on the integral image component. The boundary has zero primitive tensor projection, and scalar actions pair to zero with the trace-free marking. Thus the claimed bounds follow even with $s$ replacing $n^2$.

## 2. Explicit realization with equality of orders

Take $M_0=E_8(-1)_A\oplus E_8(-1)_B\oplus\mathbf Z z$, $z^2=-2$, using the standard eight rational negative unit coordinates in each $E_8$, with lattice $D_8+\mathbf Z(1,\ldots,1)/2$. Use the first two coordinates of $A$ as $t_1,t_2$. Write $r,r'$ for the first two of $B$ and use $r+r',r-r',z$ in that order for the $-2I_3$ triple. The remaining six coordinates of each block make two ordinary $-I_3$ triples. Use the VII.19 symmetric matrix on all five definite triples.

Then **$2\theta$ and $2\theta^2$ preserve $M$**. On the field triples $\theta t=u-v+t$ and $\theta^2t=3t-v$. On the last triple,

$$\theta r=r+z/2,\quad \theta r'=-r'-z/2,\quad \theta z=r-r'+z,$$
$$2\theta^2r=3r-r'+2z,\quad 2\theta^2r'=-r+3r',\quad 2\theta^2z=4r+4z.$$

The doubled operators send all integer coordinate vectors and the hyperbolic pairs into $M$. On each half-all-ones generator the two ordinary triples give identical integral blocks and hence even total coordinate sum. The other two coordinates have even sum too: on $A$ use $t_1+t_2$, on $B$ use $r+r'$; the $z$ output is integral. This verifies the glue, not just the rational orthogonal decomposition.

Now $s\theta^j M\subset nM\subset M_n$ for $j=1,2$ because $2n\mid s$. The only additional generators to test are $e_i/n$; $\theta^je_i$ has integral hyperbolic coordinates and an integral multiple of $t_i$, and $s/n$ is both even and divisible by $n$. Hence

$$\boxed{O_n=E\cap (M_n\otimes M_n)^\vee=\mathbf Z+s\mathbf Z[\theta],\qquad \operatorname{disc}(O_n)=49s^4.}$$

## 3. Saturation, norm and stronger constants

By the saturated VII.10 transfer, the sign lattice on $X_n$ equals $K_n(L'_n)$, where $L'_n=M_n^\vee\otimes M_n+M_n\otimes M_n^\vee$. Since $\operatorname{End}_{\mathbf Z}(M_n)=M_n^\vee\otimes M_n\subset L'_n\subset (M_n\otimes M_n)^\vee$, §2 sandwiches $E\cap L'_n$ to give **exactly** $O_n$. The integral sign Hodge lattice is $K_n(O_n)$; other characters are not being counted. Its pairing is $42\operatorname{Tr}_{E/\mathbf Q}(bc)$, not $6\operatorname{Tr}_E(bc)$: $T$ has $E$-rank seven. Its discriminant is $42^3\cdot49s^4$.

For $\eta=\theta+\theta^2-2$, the field trace is zero and $\operatorname{Tr}_E(\eta^2)=14$. Thus $K_n(\eta)^2=588$ rationally and $\mathbf QK_n(\eta)\cap H^4(X_n,\mathbf Z)=\mathbf ZsK_n(\eta)$, of primitive square **$588s^2$**. More generally for a trace-free lattice element with $m=sp$, $l=sq$ its square is $196s^2(p^2+pq+q^2)$ subject to $3\mid s(p-q)$. The minimum nonzero trace-free square is $196s^2$ if $3\mid s$, otherwise $588s^2$.

There is a sharper archimedean constant. For the extreme roots $\lambda_-<\lambda_+$ put $c_*=(\lambda_+-\lambda_-)/2\approx1.52446$. If $p^2+pq+q^2=1$, the six choices for $p\theta+q\theta^2$ are conjugates of $\pm\theta$ up to integer translation, since the other roots are $2-\theta^2$ and $\theta^2-\theta-1$. Their spread forces $\max|\sigma b|\ge c_*s$. Otherwise the positive norm is at least three by reduction modulo three, giving $\max|\sigma b|\ge\sqrt{14/3}\,s$. In fact the exact minimum over nonscalars in the explicit order is

$$c_*s+\operatorname{dist}\big(s(\lambda_++\lambda_-)/2,\mathbf Z\big),$$

by centering the six shortest choices ($c_*\le\sqrt{7/3}$ by Cauchy–Schwarz, so the other choices cannot improve it). This improves the detector constant without claiming existence of any such surface.

## 4. Arbitrary cubic RM: the exponent is general

For an arbitrary initial totally real cubic $E$ acting self-adjointly, choose a rational totally isotropic plane containing vectors $x,y$ such that $b\mapsto((bx,x),(by,y))$ is invertible on $E/\mathbf Q$. Over $\mathbf C$ take orthonormal $x_1,y_1$ in embedding block one and unit $u,v$ in blocks two and three. The pair $x_1+i u,y_1+i v$ gives the two independent embedding differences. This is a nonempty open condition on ordered totally isotropic frames, attained rationally: $\mathrm{SO}$ is transitive over $\mathbf C$ by Witt extension (adjust determinant on a spare nonisotropic direction), and rational points are Zariski dense by Cayley. Start from the two integral hyperbolic planes in $M$.

Clear denominators of $x,y$ and saturate their plane $I$ in $M$. It splits into the first isotropic directions of two integral hyperbolic planes: a primitive isotropic vector has divisibility one since the discriminant group of order two has no nonzero isotropic element. Pair to one, adjust the partner by half its even norm, split off $U$, and repeat in its determinant-two complement. Scale $I$ by $1/n$ and its partners by $n$. Both original integral $x,y$ are still testable, even if they are not a basis of $I$. Then $b$ modulo $\mathbf Q$ lies in $n^2$ times a fixed rank-two lattice by the two pairings. This gives $\max |\sigma b|\gg n^2$ and order index $\gg n^4$. Conversely pick $D$ with $D\mathcal O_E M\subset M$; then $\mathbf Z+Dn^2\mathcal O_E\subset O_n$ since $nM\subset M_n\subset n^{-1}M$. Thus the order discriminant is $\asymp n^8$ and the saturated square on any fixed nonzero trace-free rational ray is $\asymp n^4$. Explicit constants in §§1–3 use the specified model only.

