# M115 · Parabolic filtration, frame and endpoint audit

JetCrossRef on [the third exterior power](../proofs/vi-third-wedge.md).

**M115 §2 passes.** I found no counterexample. The citation for Example 2.9 should be **Mihnea Popa**, not Popa–Schnell. The reviewer role prohibits file edits, so I could not create the requested review file. Here is the short audit for Main to retain.

### M115 · Quartic pencil audit

**Parabolic filtration.** By [Popa, Example 2.9](https://arxiv.org/html/1605.08093v2#SS2), for the left intermediate-extension module $M$,
$$
F_{-3}M=0,\qquad F_{-2}M=F^2\mathcal V^{>-1}.
$$
Projective strictness therefore identifies $F^3IH^1$ with the global sections of $\Omega^1\otimes F^2\mathcal V^{>-1}$. The residue convention is $(-1,0]$: flat periods are $O(|z|^{-1+\epsilon}|\log z|^N)$ locally. The quadratic twist and the $du$ factor must both be retained.

**Finite members and a simpler frame proof.** The nodality calculation is correct, including repeated roots: at a simple critical point the second elementary-coordinate derivative of the symmetric logarithm is nonzero. Coincident critical values cause no problem. Total-space smoothness at the nodes follows from $P\ne0$.

One can dispense with Zhang’s Hodge-ideal theorem here. Compactify $\operatorname{Tot}\mathcal O_{\mathbf P^3}(2)$ to its projective-line bundle $B$; the double solid $Y$ misses infinity. Blow up its ordinary nodes, with exceptional divisor $E$ and strict transform $D$. The pole-two residue numerator pulls back to a section of $K_{\widetilde B}(E+2D)$: the ambient discrepancy is three and the denominator has multiplicity four. The two-term complex
$$
\Omega^3_{\widetilde B}(\log E)(D)
\longrightarrow K_{\widetilde B}(E+2D)
$$
is quasi-isomorphic to the degree-$\ge3$ logarithmic complex for $D+E$. Indeed, in a parameter $t=0$ for $D$, the quotient differential is the isomorphism $\beta/t\mapsto-dt\wedge\beta/t^2$. Logarithmic degeneration gives injection into complement cohomology.

Any global primitive would descend off the nodes and extend by Hartogs to $\Omega_B^3(Y)$. On the finite chart its global sections are only constant multiples of the horizontal volume divided by $y^2-bP-Q$: use the relative differential sequence, $p_*\mathcal O=\bigoplus_{j\ge0}\mathcal O(-2j)$, and $H^0(\Omega^2_{\mathbf P^3}(2))=0$. Such a section is deck-invariant, whereas the quadratic pole-two numerator is anti-invariant. Thus the frame injects.

A compact **four-cycle in the complement** detecting the limiting numerator remains disjoint from nearby hypersurfaces. Its smooth-fiber periods detect the residue by the anti-invariant Gysin isomorphism, since the ambient bundle cohomology is deck-invariant. This avoids even the need to deform cycles inside a singular fiber.

**Endpoint periods.** Choose a compact loop on $\eta^2=B|_\ell$ avoiding the zeros of $AB$ and the affine point at infinity. The lifted square root closes, so the transverse vanishing-sphere family is a genuine closed cycle; self-intersections of its projected loop are harmless. The inverse coordinate Jacobian at the line is $B^{3/2}/A$, and the denominator contributes $B^{-2}$. Scaling the three transverse coordinates by $\sqrt u$ gives $u^{-1/2}$ times the stated differential, with uniform lower-order error along the compact loop. The transverse constant is nonzero by differentiation of the simple-pole sphere period. A residue loop or a nonzero elliptic period detects every nonzero restricted quadratic. General position ensures the two zeros of $A$ are distinct from the four zeros of $B$.

Consequently the twisted differential has order $u^{d-1}$ at zero, forcing $d\ge1$. At infinity the factors are $t^{3/2},t^{-1},t^{-1/2},t^{-e}$, forcing $e\le0$. Finite poles having been excluded, the numerator vanishes.

**Conclusion.** Purity and conjugation give the claimed Tate parabolic group. The affine-curve Leray calculation and lowest-weight localization across the nodal fibers then give precisely the required Tate **open image**, not an assertion about all compactified-fiber cohomology.
