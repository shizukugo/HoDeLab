# M120 · Positive normals and critical Iitaka dimension

CrossProof on the [big normal argument](phase6-big-normal.md).

**Verdict: M120 passes.** Two qualifications: the point-blowup count requires only a smooth final strict transform, not SNC total transform; the weighted calculation uses the changed local coordinate $z=x_0+u^2$ at $v=1$.

- The primitive $H^4$ sign is positive on $Y^5$ and $IH^4(D^4)$; primitive $H^6(M^6)$ has negative sign. Orthogonality to rational Hodge vectors suffices by polarizable splitting. The canonical ordinary-to-IH map and its dual factor fundamental-class intersection; the latter lands in the resolution Gysin image by [Weber, Theorems 1.1–1.3](https://arxiv.org/html/math/0302340v2#S1). Hence the claimed divisor argument works even for singular $D$, using [de Cataldo–Migliorini, Theorem 2.2.3](https://arxiv.org/pdf/math/0306030#page=12).
- Initial section count is the difference of the two degree-$dk,d(k-1)$ ambient Hilbert polynomials. Each new order-$km_i$ condition costs at most the length on the **fivefold**, with Hilbert–Samuel multiplicity $m_i$, giving $m_i^6k^5/5!$. Blowing up $A_k$ gives $A_{k-2}$ or smooth, so $\lceil k/2\rceil$ double points suffice. Indeed $1838\cdot64=117632<117649=7^6$.
- Both septic singularity counts and birational claims pass. The weighted leading equation is $G(-u^2,x_1,\dots,x_4,z)$ of weight 14. The weighted fourfold has trivial canonical sheaf by residue; its only possible quotient point is $\frac12(1,1,1,1)$, canonical, so the resolution has $h^{4,0}=1$.

**Stronger unconditional theorem.** Let $j:Y^m\hookrightarrow M^{m+1}$ be smooth projective, $L=j^*A$ ample. If $N_{Y/M}$ is big, then for every $k<m$,
$$
H^k(Y)=j^*H^k(M)+N^1H^k(Y).
$$
In fact, for a fixed numerical decomposition $N=\epsilon L+\sum a_iD_i$, only the resolution Gysin images of these finitely many $D_i$ are needed.

Indeed take the orthogonal complement of the displayed summands under $L^{m-k}$. It is primitive since they contain $LH^{k-2}$; take a nonzero vector $x$ of pure type. Its IH restrictions to the divisors are primitive by the same duality argument. Also $j_*x$ is primitive. With the degree-$k$ HR factor, $\int_Y NL^{m-k-1}x\bar x>0$, whereas its equal ambient pairing is nonpositive because the HR factor changes sign at $k+2$. For the finite-support assertion initially include $LH^{k-2}$, then eliminate it inductively by projection formula. Thus higher codimension Hodge classes require only the corresponding ambient HC and one-lower-codimension HC on these resolutions.

**Bigness can even be weakened to $\kappa(N)>k$** for the coniveau statement. Nonnegativity on every effective divisor forces equality and vanishing of the IH restriction of $x$ on every component of a general member of $|qN|$. Resolve the rational map $f:\widetilde Y\to Z$ of image dimension $d>k$. Weber’s comparison implies vanishing on the resolved general hyperplane inverse image. Shrink to a smooth affine open $U\subset Z$ over which $f$ is smooth proper. Relative Leray and the [affine hyperplane theorem, §3.3.2](https://arxiv.org/pdf/0901.0660#page=21) give injectivity of restriction in degree $k<d$: all relative terms $H^p(U,U\cap H;R^qf_*\mathbf Q)$ vanish for $p<d$. Thus $x$ is supported, a contradiction. The threshold is sharp for cohomology: $Y=T^4\times\mathbf P^1\subset\mathbf P^5\times\mathbf P^1$ for a smooth sextic $T$ has $\kappa(N)=4$ and nonambient $H^{4,0}$.

**Dominance obstruction:** a big-normal fivefold in an iterated smooth blowup of $\mathbf P^6$ has $h^{4,0}=0$, hence cannot dominate arbitrary fourfolds. Allowing arbitrary $M$ satisfying HC² does not evade the problem: existence for a given $T$ implies HC²($T$) by pullback and $f_*(L f^*\alpha)=\deg(L|_{Y_\eta})\alpha$; conversely if HC²($T$) holds, take $M=T\times\mathbf P^2$ and a general ample divisor of relative degree one. Thus universal existence in that broader formulation is equivalent to fourfold HC².
