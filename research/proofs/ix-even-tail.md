# IX.122 · Removing the end condition in the even-degree tail test

## 1. What survives the resonance

Use the even case of [IX.120](ix-tail-rank.md), $n=2m\ge6$, $h=m-1$, **without** the hypothesis on the primitive at infinity. Keep the smoothness and coprimality hypotheses and the real polarized summand $A$ containing $\eta$ with only eigenvalue one. Then
\[
                g_A\le n-1-\lceil(h-1)/2\rceil.
\]
If the limiting graph line of $\eta$ is projectively real and the projection of $u\eta$ on the limiting graph part of $A$ is a scalar multiple of that of $\eta$, then **$g_A=n-2$ is impossible for every even $n\ge8$**. No degree restriction beyond $\deg d\le3m$ is needed. The degree-six case of this second assertion with nonzero end difference is not claimed.

## 2. Endpoint correction

All steps before the degree drop in IX.120 §2 apply. Normalize $b$ monic and take $v=\sqrt b\sim u^m$ at one infinity. Write
\[
 d=2L'b-3Lb',\qquad \deg L\le3m,\qquad \rho=\lim_{u\to\infty} L/v^3 .
\]
This is the polynomial numerator of the odd primitive with the normalization of IX.120. We have $L(u_i)\ne0$ by coprimality. If $\rho=0$, IX.120 applies directly. If $\rho\ne0$ the high term is resonant: $L/v^3$ takes opposite constant values at the two infinities. Since $(L/v^3)'=d/(2v^5)=O(u^{-2m})$, on the specified end
\[
                         L/v^3=\rho+O(u^{1-2m}).
\]
For the selected polynomial space $\mathcal P$ of dimension $g_A$ in IX.120 the first odd period still gives exactness of
\[
                      (P'L/v^3+Q/(6v))du,
                      \qquad \deg P\le2m-2,\quad\deg Q\le m-2.
\]
Its odd primitive is $R/v$ with $R$ polynomial by the finite pole orders. Now $(R/v)'=\rho P'+O(u^{-2})$, so
\[
                R=\rho\,[P v]_{\ge0}+R_0,\qquad\deg R_0\le m,
\]
where brackets denote the polynomial part at the chosen infinity. The finite-root formula $R(u_i)=-2a_iP'(u_i)L(u_i)$ is unchanged. Since $\sum a_i f(u_i)$ is the coefficient of $u^{-1}$ in $f/b$ for every polynomial $f$, the corrected rows annihilating $\mathcal P$ are
\[
 F_j(P)=\sum_i a_i^2 u_i^j L(u_i)P'(u_i)
           +\frac{\rho}{2}\,[u^{-1}]\frac{u^j P}{v},\qquad 0\le j\le m-2.       \tag{1}
\]
Indeed $R_0$ has no contribution, nor does the negative Laurent tail of $Pv$ after multiplying by $u^j/b$. This derivation does not integrate along nonclosed paths in the normalization of a smooth nearby fibre.

## 3. Rank from adjacent rows

Write $F_D$ for the linear combination with coefficient polynomial $D$. For $\deg D\le h-2$ and $\deg P\le n-3$,
\[
              F_D(uP)-F_{uD}(P)=\sum_i a_i^2 D(u_i)L(u_i)P(u_i).        \tag{2}
\]
Suppose the two rows $F_D,F_{uD}$ are identically zero on the **ambient** polynomial space. Then the right side vanishes on all derivatives of ambient polynomials. For $\rho\ne0$ equation (1) implies $[u^{-1}]DP/v=0$ for every ambient $P$. This forces $D=0$ by taking $P=u^{m-1-\deg D}$ for a nonzero $D$. Thus the map $D\mapsto(F_D,F_{uD})$ is injective on a space of dimension $h-1$, giving row rank at least $\lceil(h-1)/2\rceil$. For $\rho=0$ the lower bound $h-2$ in IX.120 is enough for $h\ge3$. For $h=2$ the rank is at least one as well: vanishing of both rows would annihilate $L$ against all polynomials through degree $n-2$ with weights $a_i^2$, so $(a_i^2 L(u_i))$ is proportional to $(a_i)$. Thus $L$ is a multiple of $b'$ modulo $b$. At $n=6$, $\deg L\le4<5$, forcing $L=0$. No reality is needed for this last step.

## 4. Three rows suffice for the codimension-one contradiction

Suppose the extra graph conditions hold and $g_A=n-2$. As in IX.120, affine coordinates give real distinct $u_i$, positive weights $a_i^2$ and $\mathcal P=\{P:\sum a_i^2 u_i P(u_i)=0\}$. Write $\mu_j=\sum a_i^2 u_i^j$. If $n\ge8$, the first three rows exist and are multiples $\alpha,\beta,\gamma$ of this defining functional. But for $1\le k\le3$, identically from (1),
\[
               F_0(u^{k+2})-2F_1(u^{k+1})+F_2(u^k)=0.
\]
The derivative multipliers are affine in the exponent and the endpoint multipliers constant. All these powers lie in the ambient space. Consequently
\[
                \alpha\mu_{k+3}-2\beta\mu_{k+2}+\gamma\mu_{k+1}=0.
\]
These equations test the polynomial $\alpha u^2-2\beta u+\gamma$ against $1,u,u^2$ with weights $a_i^2u_i^2$. Positivity away from at most one zero root gives $\alpha=\beta=\gamma=0$, including for complex coefficients. This contradicts §3 with $D=1$ when $\rho\ne0$. When $\rho=0$ it contradicts IX.120 directly. In particular the endpoint can be removed here by a second finite difference, not by asserting that the two limiting primitive values agree.
