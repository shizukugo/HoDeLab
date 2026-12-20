# 03 · Cover note and specialist questions

*HoDeLab handoff v1, 2026-12-20. English only. This is a draft for the user to send; the project itself has made no external contact.*

## Cover note (draft)

> Dear colleague,
>
> We are a small research project working on the rational Hodge conjecture for abelian varieties of Weil type. We would value a specialist's view on three narrow questions, listed below.
>
> **Our own results.** The enclosed bilingual manuscript (English / Chinese) contains:
> - a joint symplectic monodromy theorem for bigonal Prym constructions, with its Hodge-theoretic consequences for an explicit arithmetic tower (Part I);
> - a splitness boundary for Weil sixfolds over Q(√−7) and Q(√−2) that arise from Galois covers of P¹ with small groups (Part II).
>
> **Our audit.** We also carried out an independent, blind-refereed audit of three recent unrefereed preprints:
> - A. Silaev (Zenodo 25101941);
> - B. Severn, "Algebraicity of Weil classes on abelian sixfolds of Weil type for Q(√−3) with discriminant −2" (hexagon:2610.00246v3);
> - B. Severn, "Weil classes on abelian sixfolds and eightfolds of Weil type for Q(√−3)" (hexagon:2610.00387v2).
>
> Their theorems are their authors' claims, not ours. Within the scope we audited, we found no false step. We wrote repairs for every gap we found, had each repair blind-reviewed, and checked every finite input by exact computation (scripts enclosed). Along the way we noticed that the printed proof of Lemma 2.8 in Schoen's 1988 Compositio paper is complete only for prime m. The repair is short, and Schoen's own applications are unaffected.
>
> Our internal review is not a substitute for refereeing. Below are the three points where we think an expert opinion matters most. We would be grateful for any comment, including "this is known" with a reference.

## Question 1: dominance at a maximal degeneration (Severn G34, §8)

**Setting.** Severn considers a family of Prym–Tyurin factors of G₃₄-covers of P¹ with 20 reflection branch points, an 8-dimensional K-space V_par with Hermitian form of signature (4,4), and a maximal degeneration with 17 commuting unipotent monodromies T_j = exp(N_j). The N_j are computed from the monodromy tuple by the braid action on parabolic cocycles, which is the formula of Dettweiler–Wewers. Suppose:
- (H1)–(H2): all N_j have image in a common 4-dimensional totally isotropic I and kill I;
- (H3): the induced forms β_j on V/I are semidefinite of one sign, with negative-definite sum;
- (H4): the N_j span a 16-dimensional Q-space.

Severn concludes from Schmid's nilpotent orbit theorem that the period map has full rank 16 at nearby interior points.

**Question.** Is this criterion correct as stated and applied? In particular:
- the identification of the braid-pullback operators with the geometric local monodromies on the σ-isotypic part;
- the common sign of the logarithms;
- the passage from the nilpotent orbit to full rank at interior points.

**What we checked.**
- Two independent blind reviews judged §8 VALID (confidences 0.70 and 0.88), with one minor repairable point about the sign.
- (H1)–(H4) were recomputed exactly, both from Severn's printed data and from the tuple.
- We found an explicit tuple-fixing braid whose monodromy moves I, and an irreducibility certificate for the stabilizer's action. Dominance requires both, and a first sample of short braids had suggested otherwise.

## Question 2: Schoen (1988), Lemma 2.8 for composite m

**Setting.** Schoen's Theorem 2.0 constructs cycles for Z/m-covers with simple branch exponents. Their nonvanishing is reduced (Lemma 2.8) to the absence of primitive characters in H*(F_i, C). The printed proof (Sublemma 2.9 and the display on p. 19) chooses a prime p | m and concludes H·(F_i)^{Z/m} ≃ H·(F_i)^{Z/(m/p)}, which excludes only characters of order dividing p.

**Question.** Is this gap known? Is the following the standard repair? On the exceptional P¹-bundle E_i, the χ-part of β_{i*}C is j_! of a rank-one local system with nontrivial monodromy around the strict transforms of S_{2i−1} and S_{2i}. Fibrewise vanishing of compactly supported cohomology on C^× plus proper base change then give vanishing for every primitive χ and every m. This is the argument of Severn's Lemma 4.3 (G32) / Lemma 4.4 (G34).

**Relevance.** Every ramified supplier in Severn's G34 construction has composite m. Schoen's own Theorem 3.2 and the 1998 Addendum use m = 3 with étale covers and are unaffected.

## Question 3: the product argument for non-simple eightfolds (Severn G34, §10)

**Setting.** Theorem B (every Weil sixfold over Q(√−3), of any discriminant) is deduced from Theorem A (every split Weil eightfold over Q(√−3)). The deduction applies Theorem A to the non-simple eightfold A × E × Ē, where E has CM by O_K and is polarized with a degree chosen to make the product split. It then contracts with the Weil classes of E × Ē, which is Schoen's Addendum Prop. 10 in the form of Voisin's Bourbaki exposé, Lemme 2.9. Theorem A is proved by dominance of one Hurwitz component plus a relative-Hilbert-scheme / Baire argument, which reaches every point of the moduli space, including non-simple ones.

**Question.** Does the product argument need anything beyond algebraicity of the Weil classes on every split eightfold? For example: a compatibility of polarizations or lattices; or a nondegeneracy of the pairing on E × Ē, which Voisin's Lemme 2.9 asserts and which we verified via the O_K-eigenvalue decomposition (repair R-G34-10).

## Enclosures (in this handoff package)
- `paper/paper-en.md`, `paper/paper-zh.md`: the manuscript.
- `proof-steps/01-verdict-summary.md`: verdict tables.
- `proof-steps/02-repairs-and-findings.md`: all repairs and findings.
- `code/`: exact scripts, `run_all.sh`, `MANIFEST.md`.
