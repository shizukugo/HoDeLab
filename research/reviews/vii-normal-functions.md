# VII.9 corollary — the three twist thresholds

**Verdict: valid, pointwise in every complete system, including twist one.** Use effective Cartier members of \(|\mathcal O_X(b)|\), \(b\ge1\), rational cohomological support, and the rational local singularity of the admissible normal function attached to the specified primitive Hodge vector. On an arbitrary primitive-Hodge-rank-one smooth sextic allow the common minimum to be \(+\infty\) if the sets are empty. Finiteness in general would already prove algebraicity of the line. It is finite for the algebraic VII.8 examples and unbounded among them by VII.9.

## 1. Support and restriction for a given member

Put \(h=c_1(\mathcal O_X(1))\). Weak Lefschetz gives \(H^2(X)=\mathbf Qh\), so the full rational degree-four Hodge space is \(\mathbf Qh^2\oplus\mathbf Qa\). For \(D\in|\mathcal O_X(b)|\), set

\[
W_D=\ker[H^4(X)\to H^4(X\setminus D)]
=\operatorname{PD}_X\operatorname{im}[H_4(D)\to H_4(X)].
\]

Localization gives this identity; ordinary restriction to \(D\) vanishes precisely on \(W_D^\perp\) by rational homology duality. Nilpotents are immaterial. The support image is a rational Hodge substructure, the sum of Gysin images of \(H^2(\widetilde D_i)(-1)\) from resolutions of the reduced components by strictness and proper descent of the lowest weight ([Weber, Thms 1.1–1.2](https://arxiv.org/html/math/0302340#S1)). Also \(h^2\in W_D\), since \(bh\) is trivial off \(D\).

If \(a|_D\ne0\), the map \(W_D\to\mathbf Q(-2)\) given by pairing with \(a\) is a nonzero morphism of pure rational Hodge structures. Semisimplicity gives a rational Hodge vector in \(W_D\) pairing nontrivially with \(a\). It has form \(c a+d h^2\) with \(c\ne0\); subtract the supported ambient part. Thus \(a\in W_D\). Conversely \(a\in W_D\) implies \(a|_D\ne0\) since primitive Hodge–Riemann gives \(a^2>0\). This uses rank one for the first implication only. The same Gysin description and Hodge splitting lift any supported Hodge vector to rational \((1,1)\) classes on the smooth threefolds. Lefschetz \((1,1)\) and pushforward then give a **signed rational** representative in \(D\), not a prescribed Chow class or effective surface.

## 2. The vanishing cycles are nontrivial for every positive twist

Fix \(b\ge1\) and take a general Lefschetz pencil for this very ample complete system. Its smooth base surface \(C\) is the transverse intersection of two smooth members. Weak Lefschetz twice gives \(H^1(C)=0\); also \(H^3(X)=0\). The pencil incidence is \(\widehat X=\operatorname{Bl}_C X\), a smooth projective compactification of the family over the punctured line \(U\). Therefore

\[
H^3(\widehat X)=H^3(X)\oplus H^1(C)(-1)=0.
\]

A smooth fibre \(Y\) is the original divisor (the base surface is Cartier in it). Since \(K_X\simeq\mathcal O_X\), adjunction gives \(K_Y\simeq\mathcal O_Y(b)\), with a nonzero section by global generation. Thus \(H^3(Y)\ne0\). By [global invariant cycles, Charles–Schnell Thm 33](https://arxiv.org/html/1101.3647#S3.SS1), the \(\pi_1(U)\)-invariants of this nonzero group are zero. If the pencil had no singular fibres or all global vanishing cycles vanished, Picard–Lefschetz around the punctures and generation by meridians would give trivial monodromy, a contradiction. This is exactly the nontriviality of [BFNP §5.9](https://www.math.umd.edu/~pbrosnan/Papers/gg-current.pdf#page=14). One nonzero vanishing cycle suffices; ordinary tangencies are conjugate up to sign in the complete system. This proof is uniform, so [Dimca–Saito Thm 6](https://arxiv.org/html/0810.4896v3#S4) is an optional alternative for \(b\ge2\) only.

## 3. Nonzero restriction is nonzero rational singularity

Clear denominators of \(a\) to define the normal function \(\nu_b\); nonzero scaling does not change rational nonvanishing. Primitivity is unchanged by \(h\mapsto bh\). On a smooth member \(i:Y\hookrightarrow X\), \(i_*:H^4(Y)\to H^6(X)\) is an isomorphism by dual weak Lefschetz, and \(i_*i^*a=bh\,a=0\). Here \(H^3(X)=0\) also removes the constant intermediate-Jacobian ambiguity.

[BFNP Thm 1.3(i), Remark 1.4, Lemma 2.3, Cor. 5.6, Thm 5.11 and the proof at (6.1)–(6.3)](https://www.math.umd.edu/~pbrosnan/Papers/gg-current.pdf#page=15) give the pointwise comparison. Specifically, the projection of \(a|_{D_t}\) to the smooth constant \(H^4\) summand is zero by the preceding paragraph. The possible extra divisorial summand \(E_{01}\) vanishes by nontriviality of the vanishing cycles. The only remaining summand is the local \(IH^1\) of \(\mathbb H=R^3p^{\rm sm}_*\mathbf Q(2)\); it injects into \((R^1j_*\mathbb H)_t\), and the image of the restriction is the singularity. This is why the large-power qualification in Thm 1.3(ii) costs nothing here: the proof uses nontrivial vanishing cycles, already verified at the very twist in question. No regularity hypothesis on the special member is needed. Consequently

\[
a\in W_{D_t}\quad\Longleftrightarrow\quad a|_{D_t}\ne0
\quad\Longleftrightarrow\quad \sigma_t(\nu_b)_{\mathbf Q}\ne0.
\]

This is a stalk assertion in the **full system**, not a nonzero residue on the pencil. The pencil was used only to verify vanishing-cycle nontriviality. Neither poles of a lift nor torsion singularities enter.

## 4. Minimum and monotonicity

If \(D=(s=0)\) works at \(b\), then for \(b'>b\) and every nonzero \(u\in H^0(X,\mathcal O_X(b'-b))\), the section \(su\) is nonzero since \(X\) is integral. Its divisor contains \(D\), so a zero restriction there would give zero on \(D\). Apply the pointwise comparison **anew** for \(b'\); there is no transport of normal functions along multiplication, whose image is in the discriminant. In fact this gives an entire projective linear subspace of singularity points at each higher twist. It gives no irreducibility or nodality assertion there. At the least finite twist a detecting member must be reduced and irreducible, since the support image of a finite union is the sum of the component images, and a detecting proper factor would have smaller positive twist.

The three sets of twists are therefore equal and upward closed. A rational algebraic representative has finite support contained in a sufficiently high section, proving finiteness for VII.8; the converse was proved in §1. For each fixed \(B\), the bound \(a^2>M(6B)\) of VII.9 excludes all twists \(1\le b\le B\) because their degree is \(6b\). The unbounded saturated squares of the rank-one VII.8 sequence give unbounded **finite** minima, not failure of detection for a fixed algebraic member.

