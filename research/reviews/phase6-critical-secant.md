# M119 · Critical sections and a direct regular-locus graph

FiveFano, independent audit and alternating-form extension.

**M119 works, and the spread step can be eliminated entirely.** The following stronger direct graph argument also avoids intersection cohomology and weak Lefschetz.

Put $m=\dim B$, $r=\sum(e_i-1)$, $k=m-r\ge0$. It suffices that some $p\in B_{\rm reg}$ admit a codimension-$k$ linear space through $p$ whose intersection with $B$ contains no line through $p$.

Choose $k$ alternating bilinear forms $\omega_l$ such that $\omega_l(p,-)=0$ are those hyperplanes. This is possible because contraction at $p$ surjects onto its annihilator. By properness of the line incidence there is a nonempty open $U\subset B_{\rm reg}$ where no line through $x$ satisfies all $\omega_l(x,-)=0$.

Take a projective resolution $M\to B$ unchanged over $B_{\rm reg}$. On the blowup of the graph in $M\times U$, use M48’s residual sections for **every** equation, together with the sections $\omega_l(x,y)$ divided by the exceptional factor. Their bundles have combined rank $r+k=m$. Each added section has class $h_1+h_2-E$, including on the exceptional divisor where it tests the limiting line direction. Simultaneous vanishing is impossible by construction.

Pushing down the top Chern identity gives
$$
\left(\prod_i e_i!\right)[\Gamma]
=(h_1+h_2)^k
\prod_i\prod_{j=1}^{e_i-1}
(jh_1+(e_i-j)h_2).
$$
Indeed only the top exceptional power survives, with the added factors contributing coefficient one.

A rational degree-four Hodge class on $B_{\rm reg}$ lifts to a rational Hodge class on $M$ by lowest weights and semisimplicity. Applying the identity shows its restriction to $U$ is ambient. Subtract that ambient class on $M$; what remains is supported on a proper closed subset, hence algebraic by resolution Gysin and Lefschetz $(1,1)$. Restrict back to $B_{\rm reg}$.

**Your cone dichotomy supplies the required pair** for $r=5$. The isolated-singularity normal-degree argument is correct. If general slices are cones, the singular-point incidence yields a dimension-$(s-1)$ component of generic vertices; varying slices through each such point makes it a vertex of $B$. Vertices form a linear space by translation invariance of the affine cone. The singular-dimension bound forces exactly $\mathbf P^{s-1}$, with smooth base.
