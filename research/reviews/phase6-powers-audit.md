# M110 · Independent product audit

LinearUpper on [the product theorem](../proofs/vi-sextic-powers.md).

**Verdict: M110 passes, conditional on M107–108.** I found no fatal gap. In particular the all-powers assertion for a single separated sextic follows from the stated restricted product theorem.

- **Simultaneous derived algebra:** The rank-one projector argument, diagonal-block obstruction, and descent of the simultaneous intertwiner are valid. One applies the traceless projection to the *joint* Hodge grading and all its $K$-conjugates. The rank-four $b=2$ blocks cannot link to the small non-CM factors because their nonzero grading events have frequency $1/2$, versus $1$ there.
- **Rational transfer:** M108 supplies $\det_KV$ from positive elliptic slots with a Tate correction; M107 supplies the $b=2$ determinant via the equal-$F$-embedding projector. Semisimplicity is needed only for Hodge preimages, not algebraicity of arbitrary splittings. The stated argument correctly avoids that circularity.
- **Arbitrary surfaces:** [Moonen–Zarhin §§2.1–2.2, 4](https://arxiv.org/html/math/9901113) confirm the small-factor classification. The incident-edge construction for simple CM surfaces works. To make descent explicit, if the original CM field is $M$, the selected wedge summand is a rank-one $KM$-module via the algebra of its embedding projectors. Identify its $\sigma$-vertex $v$ with $v$, and its $\bar\sigma$-vertex $v$ with $zv$. This is Galois-equivariant and matches Hodge signs. Rank-one module identification removes any wedge-orientation ambiguity.
- **CM lattice:** The faithful-constituent separation, missing-row argument for $A_4,S_4$, and parity reduction all check out. The triangle-lift generators require only elementary real fields of degree eight, within both M107 and M108. Signed cancellation is legitimate on ordered slots by nonzero polarized contractions.
- **Product morphisms:** The base ideal is exactly $(u,v)$, the center is the stated smooth product, and the blowup induction decreases the multiset of binary-block counts. The Fermat induction should explicitly retain the already-covered binary curves as spectator factors.

Two minor wording repairs: first decompose nonsimple abelian surfaces into simple isogeny factors, since a mixed CM/non-CM product need not have semisimple Hodge group. Replace “the center acts trivially” by “the connected center acts trivially” for the small semisimple representations.
