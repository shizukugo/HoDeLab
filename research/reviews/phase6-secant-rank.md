# M119 · Residual bundle and focal audit

FiveHodge reconstructing the [regular-locus graph](phase6-critical-secant.md).

**M119 passes**, for any integral projective $B^m$, $m\ge1$, defined set-theoretically by the indicated equations, under the stated one-point condition. Singularities away from that point are unrestricted. Linear equations contribute no residual factors, so degenerate embeddings cause no problem.

- The residual roots are $jh_1+(e_i-j)h_2-(j+1)E$; alternating cuts give $h_1+h_2-E$. The graph normal bundle is $T_U$, and
  $$
\pi_*E^{m+i}=(-1)^{m+i-1}\Gamma_*s_i(T_U).
$$
  Lower positive powers vanish; the top contribution is exactly $-\prod e_i![\Gamma]$, including the Cartier case $m=1$.
- For a CI, set $k=m-r\ge0$. The one-point condition is equivalent to $\dim F_p(B)<k$. It holds automatically if $\dim\operatorname{Sing}B<k$: covering lines avoiding singularities are free, with normal degree $k-1$, while directions meeting singularities have dimension at most $\dim\operatorname{Sing}B$. At equality, failure forces a whole $k$-dimensional singular component to consist generically of vertices, hence precisely a linear vertex $\mathbf P^k$ with smooth transverse base.
- Exterior powers of the identity give algebraicity of degree-four Hodge classes on every power of $B_{\rm reg}$, by the same proper-support argument. This does **not** establish arbitrary-codimension HC on powers. Even a smooth $X\subset B_{\rm reg}$ contained entirely in the bad locus inherits algebraicity by pullback from the resolution.

**For $m<r$, general truncation is impossible.** On the fixed-point fiber $\operatorname{Bl}_pM$, selecting any $m$ residual roots, indexed by $J$, gives top degree
$$
\deg(B)\prod_J j-\prod_J(j+1)>0,
$$
since $\deg B=\prod_i e_i=\prod_{\rm all}(j+1)/j$. Replacing selected roots by Plücker cuts preserves positivity. Thus common zeros are forced, not removable by generality. Keeping all roots instead produces a diagonal multiplied by $h^{r-m}$, which kills primitive middle classes. More fundamentally, smooth CIs here have $K_B=(r-m-1)H$, so nonzero holomorphic top forms forbid an ambient diagonal identity on any dense open.

**A genuine supercritical alternative:** project from a linear center $\mathbf P^b$ of equation multiplicities $\ell_i$. General $\mathbf P^{b+1}$’s through the center give residual CIs of dimension $q=b+1-c$ and degrees $e_i-\ell_i$. If $q\ge1$, these fibers are smooth and integral generically, and $\sum(e_i-\ell_i-1)\le q$, apply the relative graph identity over an affine-chart open of the projection base. The family dominates $B$ birationally off the center; positive-degree base pushforwards vanish there because they extend from projective space. Thus degree-four algebraicity follows without assuming support. Example: a general octic sixfold in $\mathbf P^7$ with a sixfold line has residual smooth conics. This uses a justified covering family, not an arbitrary restriction of the marking.
