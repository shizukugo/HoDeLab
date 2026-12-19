# IX.80c · Audit of the optimal multiplier for the conjugate generator

**Verdict: correct**, with the signed kernel $R$ of (3) in the [return audit](ix-isotropic-return-audit.md), of rank $-26$ (not its negative). In fact $r_P\equiv-338\pmod{676}$. This proves optimality **for the specified conjugate**, not the existence of an integral cycle for $26b$.

## 1. Ordinary block and the marked null

Use the placement notation, writing $X=x+\delta/2$, $z_w=Aw$, $Z=(z_w)_H$ and $d=c_0+P_{\rm sec}$, where $P_{\rm sec}$ denotes the original section. Let $C=B_{J_Y}-2\,\mathrm{id}$, the ordinary-to-ordinary block of $A_0$. If $\iota$ exchanges $\alpha,\beta$ and negates the ordinary summand, $Q_0=B_Z\iota B_{-X}$. For $s\in L$,
\[
 Q_0^{-1}s=-s-(Z,s)w-(X,s)\beta.
\]
Pairing against the same expression for a second vector, using $Aw=z_w$, $(w,Aw)=(\beta,A\beta)=-1$, $(Aw,\beta)=0$ and $(A\beta)_H=0$, gives $C=B+ZZ^*-XX^*$. Here $B$ denotes the original union operator, not the twisting field. In [IX.75 §2](../proofs/ix-hilbert-cubic.md), the graph contributes $3m\delta/2$ modulo $L$ at $s=s_0+m\delta$; the three planes contribute $-((d,s_0)+3m)\delta/2$. Since $X,Z\equiv\delta/2\bmod L$ and pair integrally with $L$, while $Z-X-d=e-2P_{\rm sec}$,
\[
                 Cs\equiv(s,e)\delta/2\pmod L. \tag{1}
\]

Write $e=H_1$, $l=H_3$. We have $Q_0^{-1}e=-r-z_w-4w$ and $((r+z_w+4w),z_w)=5/2+3/2-4=0$, so $A_0e$ has zero $\alpha$ coordinate. Its square is therefore the ordinary square $(Ce)^2$. From (4) of the placement note,
\[
 (Ce)^2=((5/2)r+t_2+4z_w)^2
 =-325/8+475/8+24+125/4+50+110=234.
\]
Also $(Ce,e)=26$ by (2) of the return audit. Since $C$ is Hodge, $Ce=l+\lambda e$ and $26+52\lambda=234$. Thus $Ce=l+4e$ and $D:=(C+2)e=l+6e$ has square $338$.

## 2. Twisted kernel rank congruence

Use the fixed integral Mukai lattice $\widetilde L$ of the return marking, period $\exp(B_{\rm tw})z_0$, $e=(0,0,1)$, $v=(0,h,0)$. Its algebraic lattice is exactly $N=(\mathbf Ze+\mathbf Zl)\perp\mathbf Zv$: the rational span is clear, and pairing an integral element of that span against $L$ forces the $e,l$ coefficients to be integral by the surjection $L\to\mathbf Z^2$ in §5 of the return audit. Primitivity of $v$ then treats the last coefficient. In particular $(D,N)\subset26\mathbf Z$; ignoring possible glue without this argument would be hazardous.

Let $F_R$ act by the topologically untwisted Mukai kernel, **without dualizing the input**. Untwist weights $(-1,1)$ using the inverse on factor one and the chosen weight $-1$ line on factor two. This is an integral endomorphism: topological $K^0(S)$ maps onto the integral Mukai lattice (line bundles, a point, evenness), and the kernel acts by integral topological $K$-pushforward and RR. For clarity, with $C(R),d_A$ as in the return audit,
\[
 \operatorname{ch}(R_{\rm top})=e^{-B_{{\rm tw},1}+B_{{\rm tw},2}}\,C(R)/\sqrt{d_{A,1}d_{A,2}}.
\]
Indeed $\operatorname{ch}(A_{\rm top})/a=e^{B_{\rm tw}}\sqrt{d_A}$ on a surface by first Chern class and dual product. Thus $F_R$ is Hodge: after conjugation by the exponential, its kernel is algebraic in rational cohomology, with the further factor $\sqrt{\mathrm{td}_1\mathrm{td}_2}$. On $T$ these individual surface corrections do not affect the action, which is $b+2$ by (5) of the return audit under (1) there. The Mukai adjoint $F_R^\dagger$ is integral by unimodularity, is Hodge and acts identically on $T$ by self-adjointness of $b+2$.

Choose $s\in L$ with $((s,e),(s,l))=(0,1)$. Then $s-e/26\in T_{\mathbf Q}$, and $(C+2)s$ is integral by (1) above. Consequently
\[
 (F_R e-D)/26=F_Rs-(C+2)s\in N,
\]
likewise for $F_R^\dagger$. The left side gives algebraicity in the lattice sense and the right side gives integrality. For $P=R\star R$, $F_P=F_R^2$ by the convolution formula of §4 of the return audit (the middle untwisting cancels). The rank of $P$ is the rank coordinate of $F_Pe$. Hence
\[
 r_P=-(F_R e,F_R^\dagger e)\equiv-D^2=-338\pmod{26^2},\qquad q=r_P/26\equiv-13\pmod{26}.
\]
In particular $q$ is odd.

## 3. Cycle and sharpness

Set $C_2=c_2((R^\vee\otimes^{\mathbf L}P)_{\rm desc})$. The character computation of §4 of the return audit gives $(-C_2)_*|_T=-26(b+2)^2+26q(b+2)$. Thus the integral cycle
\[
 -C_2+\frac{7-q}{2}Z_{52}+26(5-2q)\Delta_S
\]
acts by $26(1+3b-b^2)$. The fraction here is an **integer coefficient**, not division in Chow. For $b=2+\zeta_7+\zeta_7^{-1}$ one conjugate is $(b-2)^2$, and the third is $b'=5-b-(b-2)^2=1+3b-b^2$. Conversely $b=(b'-2)^2$. If an integral correspondence acts by $kb'$, subtract $2k\Delta_S$ and compose the difference with itself: this acts by $k^2b$. Equation (7) of the return audit forces $26\mid k^2$, hence $26\mid k$ since 26 is squarefree. This proves the claimed sharpness without a saturation assumption on algebraic cycles.
