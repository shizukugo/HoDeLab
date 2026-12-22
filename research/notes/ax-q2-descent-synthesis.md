# Phase AX synthesis · the Q(√−2) descent classes of rStation 115 (components, certificates, discriminants); blind review of rStation 66 at M = 6

**HEURISTIC — orchestrator synthesis, 2026-12-22.** Run [ax-run.md](../state/ax-run.md); checkpoint [324](../checkpoints/324-phase-ax.md). Worker files: [ax1 note](ax1-q2-descent-components.md), [ax2 note](ax2-q2-descent-discriminants.md), [ax3 review](../reviews/ax3-rstation66-m6-e3-blind.md). **Not a proof of the Hodge conjecture.** Nothing below is stronger than the worker file it summarizes; AX-1 and AX-2 are unreviewed.

## 1. Verdict table

| # | claim | label | evidence |
|---|---|---|---|
| V1 | rStation 115 Table 1 rows for (d) G₃₁·μ₈ (9) and (e) W(E₈)·μ₈ (11) and the Thm 3 (f) description are reproduced exactly; two independent implementations agree class by class (sizes / centralizer orders) | COMPUTED twice (AX-1, AX-2); the source is CLAIMED | `ax1-q2-certificates.out` ("AGREE"); `ax2-q2-descent-discriminants.out` Part 1; ax1 §2, ax2 R1–R2 |
| V2 | Ni(𝒞) ≠ ∅ for all 21 configurations; 42 explicit generating product-one tuples in each of AX-1 and AX-2 (independently built) | COMPUTED | ax1 R4; ax2 R1 |
| V3 | (f) M·μ₄ (N′ = 11): exactly one Hurwitz component (B₁₁-orbit, no Inn/Aut quotient) | PROVED + COMPUTED; unreviewed; single implementation | ax1 §4.2 (Theorem F); `ax1-f-f4mu4.out` |
| V4 | (d), all 9 configurations: an explicit finite set meeting every component (fibre method over G″/O₂(G″) ≅ S₆); upper bounds 18 ((I)); 150, 38, 16, 10 ((II)); 16, 8, 19, 4 ((III)); exact counts OPEN | PROVED + COMPUTED; unreviewed | ax1 §4.3; `ax1-d-g31mu8-*.out` |
| V5 | Theorem A certificates (B2 over Q(ζ₈); B1 as second check) on all 42 AX-1 witnesses and on all 279 (d) fibre representatives; no uncertified tuple found | COMPUTED | ax1 §5; same outputs |
| V6 | **Proposition AX.** Over K = Q(√−2): (f) and the eight N′ = 11 configurations of (d) admit no descended source satisfying (H3) (period dimension ≥ 8); (d)(I) admits no maximal (9-dimensional) descended source | PROVED, **CONDITIONAL** (rStation 115 Thm 3 relevance and rStation 75 v2 definitions, CLAIMED; Theorem A v2 with unreviewed repairs; ax1 §4 arguments unreviewed) | ax1 §6 |
| V7 | (e), all 11 configurations: component counts OPEN; only the 22 witnesses certified; Corollary C not established | OPEN | ax1 §4.4 |
| V8 | N′ = 12 divisor cases of (d)(I) and (e)(I) | OPEN (not addressed) | ax1 R13 |
| V9 | [δ_F] = 1 in F⁺^×/N(F^×) (F = Q(ζ₈), F⁺ = Q(√2)) for every generating product-one tuple of every (d)/(e)/(f) configuration, on every component | PROVED (integral lemma, Prop. 3), unreviewed; COMPUTED on 42/42 witnesses | ax2 §5.2 (Theorem 4) |
| V10 | Comparison lemma: for a descended source, res(δ_K) = [δ_F] pointwise, for every source dimension | PROVED, unreviewed | ax2 §4 (Lemma 2) |
| V11 | ker(res: Q^×₍>0₎/N(K^×) → F⁺^×/N(F^×)) = split ∪ {classes with S(δ) ⊂ {2} ∪ {q ≡ 5 mod 8}} | PROVED; table q < 120 COMPUTED | ax2 §3 (Prop. 1) |
| V12 | Inert-prime screen: for a Galois-cover source over P¹ with V realized over K and an odd inert q ∤ \|G\|, q ∉ S(δ_K) | PROVED, unreviewed (standard inputs not fetched) | ax2 §5.3 (Prop. 5) |
| V13 | **Theorem 6.** Every descended source of type (d), (e) or (f) (any component, any period dimension) has S(δ_K) ⊂ {2} ∪ {q ≡ 5 mod 8 : q ∣ \|G\|}. Classes involving a prime ≡ 7 mod 8 ([7], [23], [31], [35], …) are excluded; split and [5], [13], [65], … remain possible | PROVED, unreviewed | ax2 §5.4, §7 |
| V14 | Answer to the AX-2 question: the discriminant of balanced (d)/(e)/(f) members over K is **undetermined** (restricted as in V13); no discriminant obstruction to descent fires | PROVED + COMPUTED | ax2 §0 |
| V15 | Pipeline validation: G_F = ⟨W(F₄), iφ/√2⟩ witnesses split (rStation 75 v2 Thm C, CLAIMED, reproduced; also proved by V12); Q(i) W(E₈)·μ₄ data with an order-12 point give δ = 3 (AJ-3 F5 reproduced) | COMPUTED + PROVED | ax2 §9 |
| V16 | aw3 R1 (rStation 66 Thm B / Cor. 2.2 at M = 6 needs only HC for powers of products of CM elliptic curves) | blind-reviewed VALID for M ∣ 8 or 12, conditional on rStation 66 Thm B, 0.85; wording GAP (false for general M > 2; erratum appended) | ax3 §§4.1–4.3 |
| V17 | aw3 R4 (E3 datum, W(E₈)×μ₃ over Q(√−3), M = 6, period rank 15) | **VERIFIED (working level)**: blind review VALID 0.95 with an independent reimplementation + committed exact script | ax3 §4.5; `aw3-transfer-and-geometric.out` |
| V18 | aw3 R5: Weil classes algebraic on every Q(√−3)-Weil sixfold (any polarization, any discriminant) | **CONDITIONAL** on rStation 66 Thm B at M = 6 or 12 (with the OpenAI Gale preprint Lemma 3.4/Prop. 3.3 and rStation 40 v4 §§2, 8.2) and rStation 67 Thm B (all unrefereed); blind-reviewed VALID as a conditional deduction 0.75 after two trivial repairs (errata appended to aw3, not re-reviewed) | ax3 §§4.4–4.7, §5 |

## 2. The Q(√−2) descent route after Phase AX

| class (rStation 115 Thm 3) | form, N′ | components (AX-1) | Theorem A consequence (V6) | δ_K of any descended source (V13) |
|---|---|---|---|---|
| (d) G₃₁·μ₈ | (I), 12 | ≤ 18, all certified | no maximal (9-dim) source; divisor OPEN | split, or S ⊂ {2} ∪ {q ≡ 5 (8), q ∣ \|G\|}; 5 ∣ \|G″\| ∣ \|G\| |
| (d) | (II) ×4, (III) ×4, 11 | ≤ 150/38/16/10, 16/8/19/4, all certified | no (H3) source | same |
| (e) W(E₈)·μ₈ | (I), 12 | OPEN (2 witnesses certified) | none | same; 5 ∣ \|G″\| |
| (e) | (II) ×2, (III) ×8, 11 | OPEN (2 witnesses each certified) | none | same |
| (f) M·μ₄ | 11 | exactly 1, certified | no (H3) source | same; \|G″\| = 2⁹·3², so q must divide \|G\| through K₀ or the monodromy of B′ → B |

Reading (HEURISTIC, within rStation 115 Thm 3 as CLAIMED): a reflection-type descended source for a nonsplit Q(√−2) Weil sixfold would have to be of type (e), or an 8-dimensional divisor in the (d)(I) or (e)(I) Hurwitz space, and its discriminant could only be nonsplit through primes q ≡ 5 mod 8 dividing |G| (for example [5], the class rStation 279 claims for a different, 2-parameter family). The AJ-3 Severn heuristic ("predicts split") is replaced by V13: the q ≡ 7 mod 8 part is split unconditionally; the q ≡ 5 mod 8 part is not determined by the U-data, and under extra lattice conditions needs a ramification index of B′ → B divisible by q (ax2 §8, CONDITIONAL; the counts do not forbid such covers).

The AW recommendation stated two possible outcomes: an extension of Proposition AM to Q(√−2), or an unobstructed nonsplit Q(√−2) source. Phase AX gives a **partial extension** ((d), (f); conditional, unreviewed) and **no unobstructed source**; (e) is the open remainder.

## 3. Secondary: rStation 66 at M = 6 and the Q(√−3) route (AX-3)
The blind referee read only `/tmp/ax-referee/` (isolation statement in the review) and reimplemented the E3 checks independently (generation proved by a different argument; rank 15 at both degenerations). Findings: the M-dependent steps of rStation 66 Lemma 2.1 ((2.3), (2.4), lifts, r = 0, 2) are VALID at M = 6, the at1 §3.2 repair is M-independent; J(F₆) ∼ E_{√−3}^{10} recomputed; HC is needed only on powers of J(F₆) (or J(F₁₂)), covered by Gordon's survey §3 (products of elliptic curves, H(A) = D(A); attributions Murasaki, Imai, Murty, Tate); the Hodge-preimage step is VALID. Two Q(i)-specific lines need trivial replacements for K = Q(√−3) (λ = 2+√−3; E′ = 3E(x,y) + E(√−3x, √−3y)). The condition list of R5 was incomplete (Gale preprint, rStation 40 v4). Errata recording all of this are appended to `aw3-transfer-and-geometric.md`.

## 4. New versus already known
- rStation 115 v1 Thm 3 and Table 1 (CLAIMED; https://rstation.ai/problems/hodge_conjecture/papers/115): our two reproductions confirm its (d)–(f) data; not new.
- rStation 115 §6 leaves the Hurwitz-component monodromy questions open ("We do not know whether any of them is realized"). The component results and certificates for (d), (f) (V3–V6) are **new to our knowledge** (absence of evidence: the AW-1 sweep of 287 rStation manuscripts found no treatment). Theorem A is ours (criterion v2, Phase AN), in the spirit of rStation 115 §4.
- Discriminant: rStation 75 v2 Thm C (CLAIMED) asserts splitness for the descent-free G_F; Severn's inert-prime screen (Zenodo record 24172736, `transfer-theorem.tex`, unproved working notes, CITED in AJ-3) is the heuristic behind "predicts split". V9–V13 (an integral, proved version for genus-0 Galois covers, and its descended consequence) are **new to our knowledge**, unreviewed.
- rStation 279 v1 (CLAIMED) gives a 2-parameter δ = [5] family over Q(√−2); it is consistent with V13 (a different construction).
- Q(√−3) Weil sixfolds: Schoen, Compositio 114 (1998) proves one discriminant class; Markman arXiv:2502.03415v2 Thm 1.5.1 the split class; rStation 56 v1 and Severn's G₃₄ preprints claim all classes (unrefereed; Severn's route is verified at working level in this project, Phase AJ). V18 is a second conditional route to an already claimed statement, not a first claim.

## 5. Orchestrator verification
- AX-2: two reruns in parallel (one with PYTHONHASHSEED=987), exit 0, ≈ 87 s user each, both byte-identical to the committed `.out`; last line `ALL ASSERTIONS PASSED`.
- AX-1: all 11 committed outputs rerun once more in parallel with PYTHONHASHSEED=4242 (`ax1-q2-certificates`, `ax1-f-f4mu4`, `ax1-d-g31mu8` × 9 configurations): exit 0 everywhere, wall 35 s to 717 s (12 cores, 11 jobs), every output byte-identical to the committed `.out` (each was already run twice by the worker), every last line `ALL ASSERTIONS PASSED`. Script and output sha256 equal those in ax1 §9.
- Float grep over all AX scripts: no `float(`, `math.`, numpy, cmath or Decimal; the only floating-point values are stderr timings (`time.time()` in the ax1 scripts; integer milliseconds in ax2); the embedded GAP code uses integers, rationals and cyclotomics only.
- AX-3: author script rerun byte-identical (reviewer), reviewer scratch scripts exact, hashes in the review; scratch is not committed (as in AO–AW).
- All three workers obeyed the flat-orchestration rules (no sub-agents, no git; disjoint outputs: `ax1-*`, `ax2-*`, `ax3-*`).

## 6. Unverified / pending
1. ax1 §4 (L1–L4, Theorem F, Lemmas D1–D4): unreviewed, single implementation; the row-vector cocycle convention is inherited from AM-2 (flagged by AX-1 for a reviewer).
2. ax2 Lemma 2, Prop. 3, Theorem 4, Prop. 5, Theorem 6: unreviewed. Standard inputs not fetched (Poincaré duality with local coefficients, Brauer reduction mod q, Hodge–Riemann); the Hasse norm theorem and the Hilbert-symbol formulas are cited from Wikipedia pages fetched in this run only. Lemma 2 uses rStation 115 Thm 3's identification of (G″, U) and rStation 75's "V realized over K" (CLAIMED/assumed).
3. (e) component counts; exact (d) counts; the N′ = 12 divisor cases (d)(I), (e)(I).
4. The q = 5 question: lattice conditions (C1)–(C2) at q = 5 and the existence of covers B′ → B with 5 ∣ e carrying the (d)/(e) data.
5. AX-3: the unrefereed upstream proofs (Gale Lemma 3.4's M-independent core, rStation 40 v4 §8.2) were not re-verified line by line; the two trivial repairs are not re-reviewed.

## 7. What this run contributes to the Hodge conjecture (one sentence)
It proves no case of the Hodge conjecture: it narrows, conditionally and without review, the rStation 115 descent route to nonsplit Weil sixfolds over Q(√−2) — (d) and (f) excluded at the level of Theorem A except the (d)(I) divisor case, (e) open, and every descended source confined to discriminant classes at primes ≡ 5 mod 8 dividing |G| — and it blind-confirms, conditionally, a second route to the algebraicity of Weil classes on all Q(√−3)-Weil sixfolds, a statement already claimed elsewhere.

## 8. Specialist questions
1. Hurwitz components of G₃₁·μ₈ with [L, L, R¹⁰] (and the N′ = 11 classes): is there a lifting-invariant theory (Fried–Völklein type) for 1 → O₂(G″) → G″ → S₆ → 1 that gives the exact counts?
2. For W(E₈)·μ₈ with [L₁, L₂, R¹⁰] (L_i of spectrum (0₂,¼₂,½₂,¾₂) in the odd cosets): does Douvropoulos–Lewis Thm 18 plus a node argument give a single component, and what replaces it for non-parabolic-quasi-Coxeter x?
3. Is the integral inert-prime screen (unimodular parabolic cup form at primes not dividing the local orders, AX-2 Prop. 3/5) known, for example for Hermitian forms on parabolic cohomology or under middle convolution?
4. For q = 5: can a non-Galois cover B′ → B with a ramification index divisible by 5 carry (d)/(e) data with V = Ind U′ realized over Q(√−2) and δ_K = [5]?
5. As in 321–323 for G₂₇: can an 8-dimensional divisor of the (d)(I) Hurwitz space carry H¹_par(U) ≅ H¹_par(U^σ)?

## 9. Recommendation for Phase AY (not started)
**Single target: harden Phase AX.** Blind reviews, each with an independent reimplementation, of (i) ax1 Theorem F and the (d) fibre method (D1–D4), and (ii) ax2 Lemma 2, Prop. 3, Theorem 4, Prop. 5 and Theorem 6. Then, if the budget allows, attack (e) with the AM-3 node method (fetch DL24 and LR16; about 19 000 pair classes for (e)(I), ax1 §4.4). Secondary (low novelty): a standalone Q(√−3) note for V18 with the two repairs folded in and a confirming re-read.
