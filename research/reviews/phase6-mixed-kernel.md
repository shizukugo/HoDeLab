# M125 and M126 · Fixed supports and trace: independent reviews

ContactTransfer, on multiple nef boundary operators:

**M125 passes.** Repeated boundary descent is justified by [Cattani, Theorem 3.2](https://arxiv.org/pdf/0707.1352#page=8), applied with each ample reference class separately. The descended pairing retains the original degree-$k$ sign $(-1)^{k(k-1)/2}i^{p-q}$.

The fixed space $A$ contains every $L_tH^{k-2}$ by the Kodaira decompositions. Orthogonality gives $j^*(QL_tx_t)=0$ on each resolution, hence in $IH(E)$; equivalently the restriction is primitive in $IH(E)/\ker Q_E$, whose formal dimension is exactly $k$. Thus the derivative inequality and single-kernel norm estimate apply without alteration.

Replacing the removed factor by $H$ preserves the residual kernel condition and introduces no new support. Iteration ends at hard Lefschetz for $H^r$. The entire kernel is therefore supported on the **fixed union** $S\cup\bigcup_i\operatorname{Supp}E_i$.

FiveHodge, separate reconstruction:

**M125 passes.** Apply [Cattani, Theorem 3.2](https://arxiv.org/pdf/0707.1352#page=8) successively, not merely its interior-cone corollary. Restriction descends because $Qx=0$ implies its pullback to each resolution vanishes. Orthogonality against the fixed Gysin images gives $QL_tx|_{\widetilde E}=0$, hence primitivity in the descended IH module. The M124 estimate and induction then recover the original finite support.

For real ample IH polarizations, justify HL inductively: express the polarization as a positive combination of very ample classes; a putative kernel vector restricts primitively to their general hyperplane sections, where weak Lefschetz and HR contradict its vanishing square. HR then extends by continuity.

**Full big classes:** a sufficient additional input is
$$
(H^r)^{-1}N^{r+1}H^{k+2r}\subseteq N^1H^k.
$$
It supplies both the primitive restriction tests and orthogonality to the big class times supported corrections. This is an unresolved inverse-Lefschetz support condition, not a consequence of descent.

Even positive sums resist naive reduction: on $\mathbf P^2\times\mathbf P^2$,
$$
(4h_1+h_2)^2+(h_1+4h_2)^2+(h_1+h_2)^2
=18(h_1^2+h_1h_2+h_2^2)
$$
kills $h_1-h_2$, although every summand is Lefschetz.

FiveHodge, on replacing all supported classes by fixed resolution Gysin images, and the dominant-pullback test:

Both conclusions pass.

- The finite Gysin space suffices in M120/M124. In M120 choose $H$ restricted from the ambient very ample class. For real coefficients in M124, approximate within the fixed divisor span at each $t>0$. The recovery is geometric via Hodge splitting, exponential sequence and GAGA, not an effective arithmetic algorithm.
- A general fiber sees a big nef restriction, hence $c=f_*D^r>0$. Therefore $c\alpha=-f_*(D^rz)$ proves algebraicity, including real $D$ by rational descent. For projective bundles, the remaining degree-four summands are $\xi f^*H^2$ and $\xi^2 f^*H^0$; rational Hodge corrections, including section pullbacks, are algebraic.

Neither construction supplies the requisite lift unconditionally.
