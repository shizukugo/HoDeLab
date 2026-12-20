# Phase AG synthesis: Severn's G32 preprint (§4, §5, §7) and the Silaev close-out

**HEURISTIC / COMPUTED — synthesis note, 2026-12-20.** Written by the orchestrator from four sibling sub-agents. Both preprints are unrefereed. This note proves no new case of the Hodge conjecture: it records an audit of claims made by others. Nothing below is labelled "verified" (see §4 for why).

## 1. Provenance

| Input | Where | Notes |
|---|---|---|
| Severn, hexagon:2610.00246v3 ("draft version 0.16", 21 Oct 2026) | PDF sha256 `7414412d…422d`, fetched 2026-12-19 (AF); text layer `/tmp/severn.txt` | unrefereed |
| Silaev, Zenodo 25101941 | PDF sha256 `c0dd000f…1c41`, fetched 2026-12-19 (AF) | unrefereed |
| Blind packet 1 (§2, §3, §4, §7, Thm A, refs, factual note) | `/tmp/ag-packets/ag1-severn-s4-s7-packet.md`, sha256 `15f3d3b2…1d03` | input of SevernS4S7Blind |
| Blind packet 2 (notation, §3.1, Def. 3.5, Lemma 3.6, §5, App. A, refs) | `/tmp/ag-packets/ag1-severn-s5-packet.md`, sha256 `791519c5…7c9a` | input of SevernS5Blind |
| Blind packet 4 (Silaev §§1–3, §5 to Cor. 5.2, Prop. 6.1, repairs R1–R3, T1/T2 invariants) | `/tmp/ag-packets/ag2-silaev-second-packet.md`, sha256 `406fd311…06ea` | input of SilaevSecondBlind |

Outputs of the four siblings:
- [ag1-severn-s4-s7-blind.md](../reviews/ag1-severn-s4-s7-blind.md) (blind; confidence 0.80);
- [ag1-severn-s5-blind.md](../reviews/ag1-severn-s5-blind.md) (blind; confidence 0.82);
- [ag2-silaev-second-blind.md](../reviews/ag2-silaev-second-blind.md) (blind; confidence 0.85);
- [ag-comp-checks.md](ag-comp-checks.md) and the scripts `research/experiments/ag2-*` (not blind; exact arithmetic).

The blind reviewers fetched their own literature on 2026-12-20; their source lists are in their reports. Their scratch computations live in `/tmp/ag-rev-{1,2,4}/` and are **not** committed, so no number in this note rests on them alone.

**Orchestrator reruns (2026-12-20, after all four finished; all exit 0, every stdout byte-identical to the committed `.out`):**

| Command (from the repo root) | Wall time |
|---|---|
| `python3 research/experiments/ag2-silaev-dim35.py > research/experiments/ag2-silaev-dim35.out` | 124.6 s |
| `~/opt/gap-4.14.0/gap -q -b research/experiments/ag2-severn-chars.g > research/experiments/ag2-severn-chars.out` | 1.9 s |
| `~/opt/gap-4.14.0/gap -q -b research/experiments/ag2-severn-rows.g > research/experiments/ag2-severn-rows.out` | 31.7 s |
| `python3 research/experiments/ag2-severn-table.py > research/experiments/ag2-severn-table.out` | 0.03 s |
| `python3 research/experiments/ag2-severn-match.py > research/experiments/ag2-severn-match.out` | < 1 s |

`ag2-severn-table.py` reads `/tmp/severn.txt` and the certificate data file `/tmp/ag/g32cert/.../witness51.json` when present. It embeds the parsed table, so it also runs without them, but then it skips the comparison against the text layer.

## 2. Severn G32: full verdict table

Severn's Theorem A says that for K = Q(√−3), the Weil classes of every polarized abelian sixfold of Weil type for K with Hermitian discriminant −2 are algebraic.

| Item | Verdict | Evidence |
|---|---|---|
| §2–3 set-up: Lemma 2.2, Prop. 3.1, Def. 3.2, Lemmas 3.3, 3.4 | VALID | S4S7 blind review |
| Lemma 3.6 (m_ρ = 6, Hodge numbers (3,3), genus 505 441) | VALID; COMPUTED | S4S7 review; `ag2-severn-chars.g` |
| §4.1, Def. 4.1, the formula h = 2q − 2 + s, admissibility | VALID | S4S7 review |
| Lemma 4.2 (Schoen's classes on the suppliers) | **GAP, repairable** | S4S7 review §3.1. The text before Lemma 4.3 says Schoen's Sublemma 2.9 needs replacing only "when every exponent is m/2 and 4\|m". That is FALSE as a description of Schoen: his displayed conclusion, H·(F_i)^{Z/m} ≃ H·(F_i)^{Z/(m/p)}, excludes only characters of order p. So for every composite m with ramification, Schoen's printed argument does not give his (2.8). **Repair:** invoke the paper's Lemma 4.3, which is stated and proved for every primitive character, for every ramified supplier (45 of the 51 rows), not only rows 13–15. The repair has not itself been reviewed. |
| Lemma 4.3 (Schoen's Thm 2.0 without the choice of a prime) | VALID | S4S7 review; one review only |
| §4.2: U(C), T, X*(T) = Z^44 ⊕ (Z/2)^4, a(χ), Lemma 4.4 | VALID; X*(T) shape COMPUTED | S4S7 review (typo γ ↔ γ⁻¹ in Lemma 4.4, harmless); `ag2-severn-chars.out`: 44 non-self-dual pairs and 4 quaternionic characters with m_τ > 0 |
| Prop. 4.5 (character identity, 51 suppliers, Σ\|n_i\| = 56) | COMPUTED | `ag2-severn-table.py` (all 51 printed rows consistent; identity by exact addition); `ag2-severn-rows.g` + `ag2-severn-match.py` (all 51 rows recomputed from the group: q, s, h, d and exponents agree; free columns match up to sign, column 3 = ρ; torsion columns agree mod 2). The subgroups H′_i come from the certificate archive's **data** file `witness51.json`; none of the archive's code was run. |
| Prop. 4.6 (the class Γ, U-invariance, Milne's Thm 3.2, nonzero contraction, rational descent) | VALID | S4S7 review: Milne's S(A) is the full centralizer and Thm 3.2 is quoted verbatim (checked against jmilne.org) |
| Lemma 5.1 (codifferential = μ_C) | **GAP, repairable** | S5 blind review. (a) The step "codifferential = multiplication followed by projection to G-invariants" is credited to [4, §§2–3], which does not contain it; a standard Kodaira–Spencer / Serre-duality argument repairs it. (b) "Zariski open" needs μ to be a morphism of algebraic bundles. Neither affects the pointwise submersion. |
| Lemma 5.2: Katz's hypotheses, monodromy = ρ(G), class datum | VALID (all three parts) | S5 review: Katz Thm 1.1.2 checked in the publisher preview; the index argument handles the index-3 derived group |
| Lemma 5.3 (dictionary) | VALID | S5 review; rebuilt at C₀ in exact arithmetic (scratch) |
| Prop. 5.9(2), Cor. 5.11 (rank 9 near C₀) | Logic VALID (S5 review); nonzero coefficient COMPUTED | AF.2 `af2-severn-g32.py`: an independent exact implementation modulo two primes reproduces Severn's ten coefficients. This rests on Lemmas 5.1 and 5.3, now reviewed (5.1 with the repairable gap). |
| Prop. 6.3 (discriminant [−2]) | COMPUTED (AF.2, independent method) | It rested on Katz rigidity and Lemma 5.2, now reviewed VALID. Severn's own §6 proof text (Lemma 6.2, Prop. 6.3) has **not** been blind-reviewed. |
| Lemma 7.1, Thm 7.2 | VALID | S4S7 review: no variational Hodge conjecture and no unproved deformation statement; Baire category plus irreducibility of M |
| Proof of Theorem A | VALID, conditional on the rows above | S4S7 review |
| **Theorem A overall** | **No FALSE step; two repairable gaps (Lemma 4.2 scope, Lemma 5.1).** Label: HEURISTIC / internally checked, not verified. | See §4 |

**Sanity barriers** (S4S7 review §4):
- **Projectivity** enters through the polarization and Rosati involution (U ⊂ Sp(E)), Schoen's symmetric-product construction, Milne's S(A), the moduli of polarized varieties with Landherr's theorem, and the relative Hilbert schemes.
- **Non-projective tori are excluded:** Voisin's Weil-type tori (IMRN 2002) carry no polarization and are not isogenous to fibres over M.
- **Only rational statements follow.** Rational coefficients are used through division by deg ψ and N₀^{deg Γ}, Milne's invariants over Q and the final rational descent. Nothing integral is claimed or follows.

**Side finding (HEURISTIC).** Schoen 1988's Sublemma 2.9 conclusion is printed on journal p. 19 as H·(F_i,C)^{Z/m} ≃ H·(E_i,C) ≃ H·(F̄_i,C) ≃ H·(F_i,C)^{Z/(m/p)}, "from which (2.8) follows". Evidence:
- the S4S7 reviewer's reading;
- the orchestrator's visual check of the reviewer's render, `/tmp/ag-rev-1/s88-18.png`.

As printed, this excludes only characters of order p. It does not exclude primitive characters of Z/m when m is composite. Whether Schoen handles composite m elsewhere has not been checked beyond the reviewer's statement that "the prime is used nowhere else in Schoen §2". If the gap is real, Severn's Lemma 4.3 is the argument that closes it. This is recorded as an open question, not as an error in Schoen.

## 3. Silaev close-out (families T1 = (18; 1,4,4,9) and T2 = (6; 1,3,3,3,3,3,4,4))

| Item | T1 | T2 | Evidence |
|---|---|---|---|
| Prop. 6.1, dimension 35 (N = 8) | n/a | **COMPUTED exactly**: 35 | `ag2-silaev-dim35.py`: exact over Q(ω) with Fox calculus on F₇. All 12 N = 8 families give 35, in every placement of the point at ∞ (66 runs). Seeds satisfy (T − 1)² = 0 and rank 1; every element is traceless and skew-Hermitian for the unique invariant form of signature (3,3); dets lie in μ₆. SilaevSecondBlind independently reproduced 35 for T2 (scratch). |
| Step L0: the Fox/Magnus matrices are the geometric monodromy on H¹(C)_χ | n/a | **UNVERIFIED (citation)** | No fetched source states it for unequal exponents with Σμ = 4; Deligne–Mostow was fetched as a textless scan. Independent support: Menet–Nguyen arXiv:2310.10401v3 Thm 5.1 gives Mon⁰ = SU directly (statement CITED, proof not audited). |
| Cor. 5.2 as printed | GAP (repairable) | GAP (repairable) | AF.1 and AG second review agree. The source space of s is wrong, and the image lands in H^{2g−6}(J(C)). |
| Cor. 5.2 repaired by R1 + R2 | VALID given (H) | VALID given (H) | Second blind review. R1 and R2 are CLOSED with no new gaps. Cosmetic: the multiple is ±(r!)^k M^6, and "1/\|G\|" should be the order of the group acting effectively. |
| Prop. 6.1 as printed | GAP (repairable: "by Q-simplicity") | VALID given dim 35 | second review |
| Prop. 6.1 repaired by R3 (Galois transitivity + Goursat + su(1,1) ≇ su(2)) | VALID | (no repair needed, F = Q) | second review; R3 CLOSED |
| (H) = Prop. 5.3, and Prop. 5.1 | VALID (AF.1, one review) | VALID (AF.1, one review) | not re-reviewed in AG; T2 uses Shioda's join, which was checked only through secondary sources |

**Status for T1 and T2.**
- *W algebraic on every member:* Props. 5.1 and 5.3 have one positive blind review each, and the repaired Cor. 5.2 has two. Label: HEURISTIC (positively reviewed).
- *Hodge conjecture for the Hodge-generic member:* in addition, Prop. 6.1 has two positive reviews and an exact dim 35. For T2 this is conditional on L0. For T1, the invariant-ring counts (dimension 9 in H⁶, divisor part 7) come only from reviewers' uncommitted scratch scripts.

Severn's Theorem A, if correct, also covers T1 and T2, assuming both have class [−2] (AE/AF records). That would make it a second, independent route.

## 4. Why nothing here is labelled "verified"

The rule is that "verified" needs a blind review and, where applicable, an exact computation. The remaining shortfalls:
- **Severn Theorem A:**
  - each load-bearing step has exactly one blind review;
  - the two repairs (Lemma 4.2 scope; Lemma 5.1) are stated by the reviewers but not reviewed;
  - Severn's §6 proof text was not reviewed; only its result was recomputed (AF.2).
- **Silaev:**
  - Prop. 5.3 has one review and rests on Shioda's work via secondary sources;
  - L0 is an unfetched standard fact;
  - the T1 invariant counts are not committed.

## 5. Go / no-go for Phase AH (Severn's G₃₄ eightfold preprint, 2610.00387)

**Decision: GO, conditional.** The G32 audit found no structural flaw in the machinery the two preprints share:
- Schoen suppliers;
- an integral character identity;
- Milne contraction;
- exact dominance;
- Hilbert-scheme spreading.

The one defect in the shared machinery, the scope of Schoen's Sublemma 2.9, is covered by Severn's Lemma 4.3, which is general. A G₃₄ audit is therefore not ruled out.

Two cautions:
1. **The degeneration step is unaudited.** Severn's own introduction says the companion paper [19] works "through split eightfolds and Schoen's product argument" and uses a boundary degeneration. The G32 paper does not use these, so the G32 audit says nothing about that degeneration step.
2. **G32 is not closed yet.** Lemma 4.3 and Prop. 4.6 are the new load-bearing steps, and each has only one review.

| Option for AH | Payoff | Cost | Recommendation |
|---|---|---|---|
| AH-0: close G32 — second blind review of Lemma 4.3 and Prop. 4.6; blind review of §6 (Lemma 6.2, Prop. 6.3); written and reviewed repairs of Lemma 4.2 and Lemma 5.1 | Brings Theorem A (all Q(√−3) sixfolds of class [−2]) to "verified" under our rules | Low to moderate | **Do first, or alongside AH-1** |
| AH-1: audit Severn G₃₄ (2610.00387): supplier identity recomputation, Lemma 4.3 applicability, dominance, the degeneration / product step | Eightfolds, and via [19] every discriminant for Q(√−3) sixfolds | Moderate to high; new degeneration step | **GO (conditional on AH-0 finding no new defect)** |
| AH-2: settle L0 and the T1 invariant counts in committed scripts | Silaev T1/T2 to "verified" | Low | Optional |
| AH-3: Schoen 1988 composite-m question | Correctness of a refereed citation used widely | Low (read §2 in full) | Optional; fold into AH-0 |

## 6. New versus already known

- **Known (cited, fetched by the reviewers):**
  - Schoen, Compositio 65 (1988), Thm 2.0, Cor. 3.1;
  - Schoen, Addendum, Compositio 114 (1998);
  - Milne, Duke 96 (1999), Thm 3.2;
  - Katz, *Rigid Local Systems*, Thm 1.1.2 (publisher preview);
  - André, Compositio 82 (1992);
  - Menet–Nguyen, arXiv:2310.10401v3, Thm 5.1;
  - Frediani–Ghigi–Penegini, arXiv:1402.0973v3.
- **New in this run (audit-level):**
  - blind verdicts on Severn §§2–5 and §7, and on Silaev's repaired Cor. 5.2 and Prop. 6.1;
  - exact dim 35 for all twelve Silaev N = 8 families;
  - a complete recomputation of Severn's 51-row character identity from the group;
  - the Schoen Sublemma 2.9 scope observation (HEURISTIC).

**Contribution to the Hodge conjecture:** none new. This run audits two unrefereed preprints. No step of Severn's Theorem A was found false; one blind review per step, two repairable gaps.

## 7. Specialist questions

1. Does Schoen (1988) treat composite m in Lemma 2.8 / Sublemma 2.9 somewhere other than the p. 19 display, for example by induction over the prime factors of m? Or is an argument like Severn's Lemma 4.3 needed for Theorem 2.0 whenever m is composite and r > 0?
2. Is there a standard reference stating that the Magnus/Gassner (Fox-calculus) representation at t_i = ζ^{a_i} is the monodromy of H¹(C)_χ for cyclic covers with unequal exponents and Σ a_i/n > 2, for example Deligne–Mostow §2?
3. Is there a standard reference for "the codifferential of the period map of an isotypic factor of a family of Galois covers is μ_C: Hom_G(ρ, H⁰(K)) ⊗ Hom_G(ρ̄, H⁰(K)) → H⁰(P¹, K²(B))" (Severn's Lemma 5.1)?
4. For G₃₄ / [19]: does the boundary degeneration used there require anything beyond the limit mixed Hodge structure plus Schoen's product argument, and does it stay inside projective, rational-coefficient territory?
