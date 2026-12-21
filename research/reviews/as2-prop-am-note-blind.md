# AS-2 blind referee review: standalone note on Proposition AM

- Packet: `/tmp/as-packets/as2-prop-am-note.md`, recomputed sha256 `cfb9b1d0f2ec886a7209c75e641a54523508ae0fc94d5d9d9d72f4cb09143777` (616 lines).
- Isolation: I read only this packet. I opened no HoDeLab file other than writing this one, ran no git commands, spawned no sub-agents, and fetched nothing external: the packet's quotations were enough for the checks requested. I had no accidental exposure. Every quoted review verdict or confidence in [N] is treated as UNVERIFIED.
- Scratch: `/tmp/as-rev-2/b2.py` (sha256 `850154cf348562a6ad1f1aaaf72dd7b1d0976265d75cb7a5675507799cb09f7e`). Command: `python3 b2.py` (sympy, exact Q(√5) arithmetic). Output is reproduced in §2.
- Nothing here, and nothing in the note, bears on the truth of the Hodge conjecture.

## Verdict table

| # | item | verdict | conf |
|---|---|---|---|
| 1 | Corollary C [C], as a logical assembly | VALID, with repairable presentation gaps | 0.85 |
| 1b | Using Corollary C for Prop. AM (§3.5) | VALID conditional on §0.3 (C1)–(C3) and on the one-component inputs; GAP (repairable) in the bookkeeping for automorphism merges and R11 | 0.82 |
| 2 | B2 holds on all four Q(√−15) tuples in each implementation | VALID (independently recomputed in exact arithmetic) | 0.95 |
| 2b | The B1 "discrepancy" changes no statement or verdict | VALID | 0.93 |
| 2c | §3.3 table as written | GAP (repairable): it pairs rows from **different tuples**, and "𝒩 irreducible" is misstated | 0.9 |
| 3a | B1 corrected scope (§2.4), including the counterexample | VALID | 0.95 |
| 3b | Open 8-dimensional divisor case (§4) | Correctly scoped as UNDECIDED | 0.9 |
| 3c | Attribution: originals vs unrefereed rStation 115/75 | Mostly correct; GAP (repairable) from internal inconsistencies (R-ranges, dangling sentence) | 0.85 |
| — | **Overall** | **VALID as a CONDITIONAL working-level note, after repairable editorial fixes**. No FALSE mathematical claim found that affects Prop. AM | 0.83 |

## 1. Corollary C and its use

**Logic.** [C] says: "Suppose every B_N-orbit on Ni(𝒞) contains a tuple satisfying the hypothesis of Theorem A_N … Then no descended (S4_N)-source exists." The proof chain is:
1. Lemma 4.2 (§2.2 item 4): a maximal source gives f with dense image in some component 𝓗₀, and Γ′ has finite index in Stab(T).
2. That component's orbit contains a certified tuple.
3. Component invariance (§2.3, "(H-a) and (H-b) are invariant under transport along any braid and under simultaneous conjugation") moves the certificate to the base point.
4. Theorem A gives the contradiction.

This is sound. Two remarks follow.

- **(S4_N) vs "maximal".** [C] uses "(S4_N)-source", while the note (§2.1) speaks of "maximal" (d = N − 3). Since d = N − 3 = dim 𝓗, these must be the same notion for Lemma 4.2's dominance ("rank df ≥ (N − 3) + 3") to apply. The note should state explicitly that "(S4_N) of the parallel write-up = maximal, d = N − 3", so that no reader takes (S4_N) to mean rStation's (H3) ≥ 8. For N = 12, that weaker reading would make C false-as-read: see §4 of the note, "Theorem A does not apply to a divisor".
- **Not self-contained.** [C]'s proof cites "Lemma 2" and "Remarks 2–4" of another write-up. The note's numbering is Lemma 4.2, Remark 3.3, and so on, and Remarks 2–4 (the automorphism checks) are not in the packet.

**Use for AM.** §3.5 steps 1–4 are a correct instance of C with N = 12, given the three one-component results (§§3.1, 3.2, 3.4) and one certificate per component (§§3.3, 3.4). For (b)(I), I checked the following:
- σ′ (√5 ↦ −√5, i ↦ −i) fixes √−5 = i√5.
- τ ∈ Q(√5) in both certificates, so B1 is within the scope of §2.4.
- Exactly one of |τ|, |σ′τ| exceeds 2. Tuple 1: |−3 + 2√5| ≈ 1.47, |−3 − 2√5| ≈ 7.47. Tuple 2: |(−11 + 5√5)/2| ≈ 0.09, and its conjugate ≈ 11.09.

**Gap 1b, automorphism merges.** [C] adds: "If the one-component proofs use automorphisms to merge components, the R11 checks are required for the W(H₄) groups". The note is internally inconsistent on this point:
- §2.3 says "Outer automorphisms are used only to merge components".
- §3, Convention, says "Components are B_N-orbits on Ni(𝒞), with no quotient by Inn or Aut".

*Fix:* state once that §§3.1–3.4 merge **only** by braids (simultaneous conjugation is realized by braids), so no outer automorphism is used and R11 is vacuous. If any merge does use Aut, list the R11 checks.

**Status labelling.** §3.5 says Corollary C's write-up "is itself unreviewed", but the headline says "working-level VERIFIED". The present review supplies a first review of [C] (VALID, presentation gaps). The note should cite that review rather than leave the label unsupported.

## 2. B1 labelling discrepancy on the Q(√−15) tuples

### 2.1 Recomputing τ

From [D2], using ζ₅ + ζ₅⁴ = (−1 + √5)/2 and ζ₅² + ζ₅³ = (−1 − √5)/2, with τ = −(linear coefficient):

| tuple | P₀ linear coefficient | τ |
|---|---|---|
| am2 a#1 | −8(ζ+ζ⁴) − 3(ζ²+ζ³) = (11 − 5√5)/2 | (−11 + 5√5)/2 |
| am2 a#2 | −6(ζ+ζ⁴) − 10(ζ²+ζ³) = 8 + 2√5 | −8 − 2√5 |
| am2 c#1 | −(ζ+ζ⁴) − 4(ζ²+ζ³) = (5 + 3√5)/2 | −(5 + 3√5)/2 |
| am2 c#2 | −22(ζ+ζ⁴) − 10(ζ²+ζ³) = 16 − 6√5 | −16 + 6√5 |

All four agree with [D1].

From [D3], τ is read directly: an3 a1 = −5 − 3√5, a2 = −10 + 4√5, c1 = (9 + √5)/2, c2 = −(5 + 3√5)/2.

### 2.2 Exact B1 and B2 check

Output of `/tmp/as-rev-2/b2.py`:

```
am2 a1 B1 hyp True  ; N_{Q(√5)/Q}(R) factors [(4,2)]        cyclotomic []
am2 a2 B1 hyp False ; [(4,2)]                                 cyclotomic []
am2 c1 B1 hyp True  ; [(4,2)]                                 cyclotomic []
am2 c2 B1 hyp False ; [(2,2),(2,2)]                           cyclotomic []
an3 a1 B1 hyp True  ; [(4,2)]   an3 a2 True ; [(4,2)]
an3 c1 B1 hyp False ; [(4,2)]   an3 c2 True ; [(4,2)]
```

Here R = Res_y(P₀(y), σP₀(xy)), whose roots are the ratios μ/λ. All cyclotomic Φ_k with k ≤ 2e² were tested. R lies in Q[x], so 𝒩 over Q(ζ₁₅) is R⁸. This matches [D3]'s "(4, 8)" and [D2]'s "1 factor" (am2 c#2: "2 factors"). **B2 holds on all eight tuples.** This confirms [D2] and [D3].

### 2.3 Explanation of the discrepancy

The two implementations certify **different tuples with different braids γ**:
- [D2]'s am2 a#1 is seed 27101 with twists [[1,3],[2,4]].
- [D3]'s an3 a1 is T = [808, 808, 880, …] with a conjugated σ₃ word.
- Their τ differ: (−11 + 5√5)/2 vs −5 − 3√5.

So "a #1 (am2)" and "a1 (an3)" are not the same object, and their B1 outcomes are not comparable:
- am2 a#2 and c#2 are both hyperbolic, which [D1] marks "n/a".
- an3 a2 and c2 have one hyperbolic and one elliptic member, so B1 passes.
- an3 c1, with τ = (9 + √5)/2 ≈ 5.62 and στ ≈ 3.38, is both hyperbolic, so B1 FAILS. This is the same situation as am2's "n/a"; it is only labelled differently.

Incidentally, an3 c2 has the same τ as am2 c#1. Within each implementation, every row is certified by B2, and every B1 pass has τ ∈ Q(√5) with σ(√5) = −√5, so σ(τ) is real and B1 is in its valid scope. Since there is one component per class (§§3.1–3.2), a single certificate per class suffices. **No statement or verdict changes.**

### 2.4 Defects in the note's §3.3 table (GAP, repairable)

- **(i) Rows mix tuples.** The table puts the an3 B2 result in the same row as an am2 τ ("a #1 … B2 (an3 reimpl) True"). That suggests the same tuple was certified twice. It was not. *Fix:* use two tables, or a column "an3 tuple / τ", with an3 τ values −5 − 3√5, −10 + 4√5, (9 + √5)/2, −(5 + 3√5)/2, and explain that the B1 labels differ because the tuples differ.
- **(ii) "𝒩 irreducible, degree 32" is false as written.** 𝒩 = R⁸ with R irreducible of degree 4 ([D3]: "(4, 8)"). [D2]'s "irreducible factors 1" counts distinct factors, per the note's own §2.5 reporting note. *Fix:* write "𝒩 = R⁸, R irreducible quartic, non-cyclotomic".
- **(iii) Wrong description of the an3 summary.** The prose "The two use different γ / B1 bookkeeping" should read "different tuples and different γ".
- **(iv) Column header.** Rename "B1 (σ(τ) real)" to "B1 (am2 tuple; σ(τ) ∈ Q(√5) ⊂ ℝ)".

## 3. Clarity, self-containedness, scope, attribution

- **B1 corrected scope (§2.4): VALID.**
  - With a = 2^{1/4}, τ² = 2 + (3/2)√2 > 4 and |σ(τ)|² = (3/2)√2 − 2 < 4.
  - The quadratic subfields of Q(a, i) are Q(i), Q(√2) and Q(√−2), none of which is K. So Gal(K(a, i)/K) ≅ D₄ contains σ with a ↦ ia, and μ/λ = i.
  - The counterexample stands. The scope statement "F/Q abelian ⇒ σ(τ) real" is correct.
- **Divisor case (§4): correctly scoped as open.** The text "Theorem A does not apply to a divisor, because the π₁ of a divisor need not have finite-index image" is the right reason. The note correctly does not claim rStation 115 §6's actual question. Suggestions:
  - Add a one-line statement in §1 that AM is strictly weaker than rStation 115 §6 for N′ = 12.
  - §4.1 says "2733 boundary types". The same number appears in §3.4 as "2733 explicit moves" for (b)(I). Please confirm this is not a copy error. It is UNDECIDED from the packet.
- **Attribution.** rStation 115 v1 and 75 v2 are correctly flagged as unrefereed AI-agent preprints, and C1 records that relevance (completeness of (a)–(c)) depends on rStation 115 Thm 3. Inconsistencies to fix:
  - (a) §0.1 says "repairable presentation gaps R2–R7", §0.3 (C3) says "Repairs R1–R9", and §2.4 cites R1 while [C] cites R7 and R11. Give one authoritative list.
  - (b) §0.2 ends with "Criterion v2 proves both inputs from textbook facts:" followed by nothing. This is a dangling stripped fragment. Restore the two one-line proofs (Shapiro/transfer for I1; χ K-valued ⇒ V^σ ≅ V for I2, from §2.2) or point to §2.2.
  - (c) §0.3 says (C1) keeps AM conditional on (I1) and (I2) even though they "now have internal proofs". State clearly that the remaining conditionality is relevance (Thm 3) plus the unre-reviewed repairs, not (I1) and (I2).
  - (d) The §0.1 row "Exactly one Hurwitz component" has a truncated confidence cell (".93–0.95; an1-am2 …").
  - (e) [DL24] and [LR16] were not re-fetched by me. Their use is UNVERIFIED here.
- **AM′.** Correctly labelled single-implementation. The labels "PROVED + COMPUTED" and "logic 0.88" should carry the same caveat in §6.

## 4. Concrete fixes (summary)

1. Define "(S4_N)" = maximal (d = N − 3) in the note's statement of [C], and renumber [C]'s Lemma 2 / Remarks 2–4 to the note's numbering, or include them.
2. State that no outer-automorphism merge is used in §§3.1–3.4, so R11 is vacuous. Remove the contradictory §2.3 sentence or qualify it.
3. Rewrite the §3.3 table per §2.4 (i)–(iv) above.
4. Unify the repair ranges (R1–R11). Remove the §0.2 dangling colon and the truncated §0.1 cell.
5. Cross-check "2733" in §4.1 against §3.4.
6. Update the Corollary C status from "unreviewed" to cite this review.

## 5. Overall verdict

**VALID (conditional; working-level), confidence 0.83.** Proposition AM follows from Corollary C, the one-component results and the certificates, conditionally on (C1)–(C3). The B1 discrepancy comes from the implementations certifying different tuples, and it affects nothing: B2 holds on all four tuples in each implementation, as recomputed exactly. The remaining defects are editorial or bookkeeping, and all are repairable.

## 6. Undecided items

- The one-component computations and the (b)(I) DL24/LR16 hypotheses: not recomputed (the packet has no scripts), so UNVERIFIED here.
- Whether the "2733" in §4.1 is correct.
- Whether any merge in the AM-3 (b)(I) proof uses an outer automorphism, which would make R11 non-vacuous.
- The divisor case remains open, as the note says.
