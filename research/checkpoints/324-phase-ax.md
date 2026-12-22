# Checkpoint 324 · Phase AX · Q(√−2) descent classes of rStation 115: components, certificates, discriminants; blind review of rStation 66 at M = 6

**HEURISTIC — checkpoint, 2026-12-22.** Phase AX complete; AY not started. Run [ax-run.md](../state/ax-run.md); synthesis [ax-q2-descent-synthesis.md](../notes/ax-q2-descent-synthesis.md). Not a proof of the Hodge conjecture.

| item | result |
|---|---|
| Table 1 (d), (e), (f) of rStation 115 | reproduced exactly by two independent implementations (COMPUTED) |
| (f) M·μ₄ (N′ = 11) | exactly one Hurwitz component, certified (PROVED + COMPUTED, unreviewed) |
| (d) G₃₁·μ₈ (9 configurations) | finite sets meeting every component, all certified; exact counts OPEN |
| Proposition AX | (f) and (d)(II)/(III): no (H3) descended source; (d)(I): no maximal source — CONDITIONAL, unreviewed |
| (e) W(E₈)·μ₈ (11 configurations) | components OPEN; witnesses certified only |
| Discriminant (AX-2) | undetermined but restricted: any descended (d)/(e)/(f) source has S(δ_K) ⊂ {2} ∪ {q ≡ 5 mod 8, q ∣ \|G\|}; classes with a prime ≡ 7 mod 8 excluded (PROVED, unreviewed); no descent obstruction fires |
| AX-3 blind review | E3 rank 15 VERIFIED (working level, 0.95); rStation 66 at M = 6 VALID for M ∣ 8 or 12 (0.85); Q(√−3) Weil-class route VALID as conditional deduction (0.75) after two trivial repairs (errata appended to aw3) |

Scripts (all rerun by the orchestrator, byte-identical, `ALL ASSERTIONS PASSED`): ax1-q2-certificates.py (`4e4df778…2c0582`, .out `bb8896f9…2bd6f`); ax1-f-f4mu4.py (`80cb564d…5e6b8b`, .out `4c3084fb…34fa6c`); ax1-d-g31mu8.py (`bd743baa…dcf48f`, 9 outputs, hashes in ax1 §9); ax2-q2-descent-discriminants.py (`c4f95a54…5033cd`, .out `eb9d0212…33d6dd`).

## Unverified / pending
1. ax1 §4 (Theorem F; fibre method D1–D4; inherited row-vector cocycle convention): unreviewed, single implementation.
2. ax2 Lemma 2, Prop. 3, Theorem 4, Prop. 5, Theorem 6: unreviewed; standard inputs not fetched; Hasse norm theorem and Hilbert-symbol formulas cited from Wikipedia only.
3. (e) component counts; exact (d) counts; N′ = 12 divisor cases (d)(I), (e)(I).
4. q = 5: lattice conditions (C1)–(C2) and covers B′ → B with 5 ∣ e.
5. AX-3 repairs (λ, E′) not re-reviewed; unrefereed upstream (Gale Lemma 3.4 core, rStation 40 v4 §8.2) not re-verified line by line.

## Next objective (recommendation; Phase AY not started)
Harden Phase AX: blind reviews, each with an independent reimplementation, of ax1 Theorem F + the (d) fibre method and of ax2 Lemma 2 / Prop. 3 / Theorem 4 / Prop. 5 / Theorem 6; then (e) via the AM-3 node method (fetch DL24, LR16). Secondary: standalone Q(√−3) note with the AX-3 repairs folded in.
