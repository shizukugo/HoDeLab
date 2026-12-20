# Phase AH synthesis: closing the Severn G32 audit (AH-0) and triaging Severn G34 (AH-1)

**HEURISTIC / COMPUTED — synthesis note, 2026-12-20.** Written by the orchestrator from four sibling sub-agents. Both Severn preprints are unrefereed. This note proves no new case of the Hodge conjecture: it records audits of claims made by others.

## 1. Provenance

| Input | Where | Notes |
|---|---|---|
| Severn G32, hexagon:2610.00246v3 | PDF sha256 `7414412d…422d` (fetched 2026-12-19) | unrefereed |
| Severn G34, hexagon:2610.00387v2 ("version 1.5", 21 Oct 2026) | https://hexagonmath.org/pdf/2610.00387v2, fetched 2026-12-20, sha256 `ee285c82…cccb4`; v3 does not exist (404) | unrefereed |
| Schoen, Compositio 65 (1988) 3–32 | numdam PDF sha256 `3794a85d…dc73` | refereed |
| Repairs for G32 Lemmas 4.2 and 5.1 | [ah0-g32-repairs.md](ah0-g32-repairs.md), written before spawning; errata appended after review | orchestrator |
| Blind packets | `/tmp/ah-packets/`, hashes in [ah-run.md](../state/ah-run.md) | outside the repo |

Outputs of the four siblings:
- [ah0-g32-second-blind.md](../reviews/ah0-g32-second-blind.md) (blind; confidence 0.85);
- [ah0-g32-repairs-schoen-blind.md](../reviews/ah0-g32-repairs-schoen-blind.md) (blind; confidence 0.85, Schoen finding 0.95);
- [ah1-g34-degen-blind.md](../reviews/ah1-g34-degen-blind.md) (blind; confidence 0.70);
- [ah1-g34-comp.md](ah1-g34-comp.md) with `research/experiments/ah1-g34-check.py` and its `.out` (not blind; exact).

**Two orchestrator incidents, both logged in the state file:**
1. **Repairs reached their reviewer late.** The repairs packet was built with section (b) empty: a sed range on a one-line HTML comment deleted to the end of the file. The reviewer reported the empty section. I sent the full repairs text as a hashed erratum file (`ah0-g32-repairs-text.md`, sha256 `8d93c81d…b359`) before the reviewer finished. Its verdicts are on that text.
2. **G34 matrices in the text layer are garbled.** The PDFKit text layer of G34 pp. 28–29 misplaces rows and entries of several X_j and scrambles the basis table; the computational worker detected this. I added rendered images of pp. 27–31 to the G34 packet as an erratum. That message stated only the extraction fact. The reviewer checked against the images.

**Orchestrator rerun:** `python3 research/experiments/ah1-g34-check.py > research/experiments/ah1-g34-check.out` exits 0 in 58.9 s; 64 asserts pass, ending with `ALL ASSERTIONS PASSED`; stdout is byte-identical to the committed `.out`.

## 2. AH-0: closure table for Severn G32 (Theorem A: Weil classes algebraic on every polarized Q(√−3) Weil sixfold of discriminant −2)

| Item | AG status | AH result | Status now |
|---|---|---|---|
| Lemma 4.2 (Schoen's classes on suppliers) | GAP (Schoen Sublemma 2.9 covers only order-p characters) | R-4.2 (Lemma 4.3 for all 45 ramified suppliers) reviewed blind: **VALID, closes the gap, no new gap** | VALID with repair R-4.2 |
| Lemma 4.3 | VALID (1 review) | Second blind review: **VALID**, every step, including gcd(α_j, m) > 1 | VALID (2 reviews) |
| Prop. 4.6 (Γ, Milne, contraction, descent) | VALID (1 review) | Second blind review: VALID except "Milne Lemma 3.1 used over C" — **GAP, repairable (citation)**: Lemma 3.1 is stated over Q̄; Milne Remark 1.6 or a one-line argument closes it | VALID with a minor citation repair (2 reviews) |
| Prop. 4.5 (51-supplier identity) | COMPUTED (AG, committed) | — | COMPUTED |
| Lemma 5.1 (codifferential; Zariski-open clause) | GAP ×2 | R-5.1(a) and (b) reviewed blind: **VALID, close both gaps, no new gap**; minor corrections appended as errata (citation section; state ρ ≇ ρ̄; inertia wording; pointed Hurwitz space now CITED to Kanev arXiv:2205.06020 and Romagny–Wewers) | VALID with repair R-5.1 |
| Lemmas 5.2, 5.3; rank 9 | VALID (1 review); coefficient COMPUTED (AF.2) | — | unchanged |
| §6: Prop. 6.1 | not reviewed | First blind review: **VALID** | VALID (1 review) |
| §6: Lemma 6.2 | not reviewed | Statement VALID (tested by computation); proof **GAP, repairable**: the line labelled "S(b,a)" is the conjugate of S(b,a), so the identity should read S(a,b) + conj S(b,a) = 0 | VALID with a notation repair |
| §6: Prop. 6.3 (Gram matrix, det −2/81, signature (3,3), class −2) | class [−2] COMPUTED (AF.2, independent method) | Reviewer recomputed the printed Gram matrix exactly for all four permutation classes, plus the determinant, signature and class (scratch, not committed) | COMPUTED (committed: AF.2 class; uncommitted: reviewer's Gram matrix) |
| §7 (spreading) | VALID (1 review) | — | unchanged |
| Schoen 1988, composite m | open (HEURISTIC) | Blind factual finding (confidence 0.95): composite m is in scope (p. 5), but the printed proof of Lemma 2.8 (pp. 18–19) works only for prime m, and composite m is treated nowhere else (§1, remarks, §3, the 1998 Addendum). Schoen's own Theorem 3.2 and the Addendum use m = 3 with étale covers, so they do not depend on Lemma 2.8. **Proof-only gap; the statement holds for all m by the Lemma 4.3 argument.** | Recorded as an erratum to the literature (one blind review) |

**Overall G32 status.**
- Every step of Theorem A now has at least one positive blind review. The new load-bearing steps (Lemma 4.3, Prop. 4.6) have two.
- Every finite input has an exact computation in a committed script: Lemma 3.6 and X*(T) (AG), Prop. 4.5 (AG), rank 9 and class [−2] (AF.2).
- Every gap found has an explicit repair. The two substantive repairs (R-4.2, R-5.1) were blind-reviewed VALID. Two presentation repairs remain unreviewed but are trivial: Milne Lemma 3.1 over C; the Lemma 6.2 conjugation typo.

**Label: VERIFIED at working level under the Phase AA rule** (blind review plus exact computation). Concretely, that means informally reviewed by independent blind reviewers with exact finite checks. It is **not** a refereed or "established" proof. The theorem is Severn's, not this project's.

Residual risks:
- the reviewers' confidence is 0.80–0.85 each;
- some citations remain UNVERIFIED: Voisin's book for Lemma 7.1, Hatcher for Lemma 6.2, and the Shephard–Todd identification of G32;
- the reviewers' §6 Gram-matrix recomputation is not committed.

## 3. AH-1: triage table for Severn G34 (Theorem A: every split Q(√−3) Weil eightfold; Theorem B: every Q(√−3) Weil sixfold of every discriminant)

| Item | Verdict | Evidence |
|---|---|---|
| Tuple g = (s1,s1,…,s10,s10): reflections, product 1, group of order 39 191 040, centre of order 6, σ absolutely irreducible | COMPUTED | `ah1-g34-check.py`; also reviewer scratch |
| Family dimension 20 − 3 = 17 ≥ 16 = n² | COMPUTED | same |
| m_σ = 8, Hodge numbers (4,4) (Lemma 9.1) | COMPUTED; VALID | worker; reviewer |
| Hermitian form | **COMPUTED: split** | V_par of K-dimension 8; the Gram matrix S from the Lemma 7.2 formula equals the printed one; signature (4,4); det h = 6561 = Nm(−81ω), class 1 = (−1)⁴; I = K⟨b1..b4⟩ totally isotropic |
| 17 operators N_j | COMPUTED | via the braid / Fox-calculus pullback; blocks equal the printed X_j (page images) with common sign +1; the p. 28 table (k_j, m_j, ranks, β_j signatures) reproduced |
| (H1)–(H4) | COMPUTED | N_jN_k = 0; images span I; β_j ≤ 0 and Σβ_j has signature (0,4,0); Q-span of the N_j has dimension 16. Checked by the worker (committed) and independently by the reviewer (scratch) |
| Prop. 7.1 | VALID | blind review |
| Lemma 7.2 | GAP, repairable and inessential (compressed proof: "By unitarity this equals −S(b,a)") | blind review; §8 does not need it |
| §8 setting; Lemma 8.1 (checked against Dettweiler–Wewers Thm 1.3, fetched); Lemmas 8.2–8.4 | VALID | blind review. Lemma 8.2's sign argument is heuristic, but the common sign is forced by (H3) together with Schmid. The CKS citation is UNVERIFIED; it can be replaced by Schmid's one-variable theory. |
| Prop. 8.5 (dominance and splitness) | VALID | Schmid's nilpotent orbit theorem (4.12) fetched; hypotheses checked |
| Lemma 6.1, Thm 6.2 (spreading) | VALID | no variational Hodge conjecture; no cycles are transported through the degeneration; the degeneration proves only dominance and splitness |
| **Open item O1** | **UNRESOLVED** | About 450 sampled tuple-stabilizing braids, and an exhaustive search of short words, all give monodromies inside exp(n_I) (preserving I). Two independent codes agree, and controls behave as expected. If the whole monodromy group preserved I, the period map would be constant (see below), contradicting dominance. So either (a) the sampling is biased (the reviewer's assessment), or (b) the braid-pullback operators are not the family's monodromy, which would make the step FALSE or a structural gap. |
| §§4–5: condition (L) via Brauer induction (Thm 5.1); 84-supplier identity (Remark 9.2) | NOT AUDITED | outside AH scope |
| §10 (product argument A × E × Ē ⇒ Theorem B), §§11–12 | NOT AUDITED | outside AH scope |

**Why O1 is decisive (orchestrator's reasoning; HEURISTIC, not reviewed).** Suppose Prop. 8.5 is correct, so the period map is dominant onto the 16-dimensional moduli space.
- The connected monodromy group Mon⁰ is then nontrivial. By André's theorem it is normal in the derived Hodge group of a very general member, which is SU(h), and SU(h) is absolutely simple (SU(h)_C = SL₈). So Mon⁰ = SU(h), which acts irreducibly on V_par ⊗ C.
- Therefore some element of the monodromy group, i.e. some braid fixing the tuple, must move I.
- Conversely, if every such braid preserved I and acted trivially on V/I, the monodromy group would be unipotent abelian. Deligne's semisimplicity would then make it finite, and the family isotrivial.

So O1 has a binary outcome: one explicit stabilizer element moving I settles it in favour of (a), and a proof that none exists refutes the dominance claim.

**G34 triage verdict.** The degeneration step is VALID in its logic (one blind review, confidence 0.70), and all of its finite data are reproduced exactly. It is conditional on O1, which has not been resolved. The cycle part (§§4–5) and the passage to sixfolds (§10) are unaudited.

## 4. Go / no-go for Phase AI

**Decision: CONDITIONAL GO, gated on O1.**

| Option for AI | Payoff | Cost | Recommendation |
|---|---|---|---|
| AI-0: resolve O1. Compute Schreier generators of the stabilizer of g in B₂₀ (or of a finite-index subgroup) and find one element whose monodromy moves I; or prove that none does | Decides whether G34's dominance certificate certifies the family's true monodromy | Low to moderate (exact arithmetic over Q(ω) in dimension 8; the code exists in `ah1-g34-check.py`) | **Do first.** If none exists: **NO-GO**; stop the G34 audit and record the dominance claim as refuted. |
| AI-1: full G34 audit. Blind review of §§4–5 (condition (L), Brauer induction, Thm 5.1) and an exact recomputation of the 84-supplier identity of Remark 9.2; blind review of §10 (product argument, choice of E × Ē polarization) | Theorem A (all split Q(√−3) eightfolds) and Theorem B (all Q(√−3) Weil sixfolds), subsuming G32 and Silaev | Moderate | GO only after AI-0 finds a braid moving I |
| AI-2: commit the G32 reviewers' §6 Gram-matrix recomputation and the two presentation repairs | Removes the remaining G32 residuals | Low | Optional, alongside |

## 5. New versus already known

- **Known (fetched in this run or earlier):**
  - Schoen 1988 (Thm 2.0, Lemma 2.8, Sublemma 2.9);
  - Schoen 1998 Addendum;
  - Milne 1999 Thm 3.2;
  - Schmid 1973 (4.12);
  - Dettweiler–Wewers arXiv:math/0411119 Thm 1.3;
  - Ghigi arXiv:1809.06315;
  - Frediani arXiv:2105.07947;
  - Mohajer arXiv:2004.09678;
  - Kanev arXiv:2205.06020;
  - Romagny–Wewers (Sém. & Congrès 13);
  - Alexeev–Donagi–Farkas–Izadi–Ortega arXiv:1507.05710 (the same doubled-tuple strategy).
- **New in this run (audit level):**
  - written and reviewed repairs of G32 Lemmas 4.2 and 5.1;
  - second reviews of Lemma 4.3 and Prop. 4.6, and a first review of §6;
  - the Schoen 1988 composite-m finding (a proof-only gap, repaired by the Lemma 4.3 argument);
  - exact reproduction of all of G34's finite dominance and splitness data;
  - the identification of the O1 consistency test.

**Contribution to the Hodge conjecture:** none new. The G32 audit is now complete at working level, so Severn's G32 Theorem A is VERIFIED (working level), unrefereed and not established. It remains Severn's result. G34 is triaged, and its dominance certificate is gated on O1.

## 6. Specialist questions

1. **O1:** For the doubled reflection tuple of G34 with twenty points, is there a known description of the stabilizer of the tuple under the Hurwitz action? Does the monodromy of the parabolic cohomology local system over that component act irreducibly, as dominance requires? ADFIO face the same question for their doubled tuple.
2. Is the composite-m gap in Schoen's Lemma 2.8 / Sublemma 2.9 known, and has it been repaired in the literature?
3. Milne 1999 Lemma 3.1 over Q̄ versus C: is the passage to complex invariants via Remark 1.6 the intended route?
