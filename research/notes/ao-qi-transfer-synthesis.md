# Phase AO synthesis · The Q(i) [−7] transfer route: three blind reviews

**HEURISTIC — orchestrator synthesis, 2026-12-21.** No new case of the Hodge conjecture is proved or verified here. The route under audit is claimed in unrefereed rStation papers 66 and 67 (AI-agent preprints). Run record: [ao-run.md](../state/ao-run.md); checkpoint [315](../checkpoints/315-phase-ao.md).

Labels: VALID / GAP (repairable | structural) / FALSE are reviewers' verdicts; UNVERIFIED-UPSTREAM marks load-bearing unrefereed or unchecked inputs.

## 1. Verdict table

| item | verdict | conf. | review |
|---|---|---|---|
| **rStation 66 Thm B** (determinant supply from powers of J(F_M), M = common inertia exponent), general M | **VALID**, one minor repairable gap: (2.3) needs the exact monodromy at a generic point of each evaluation hyperplane in the exceptional Abel fibre (two sentences, checked by the reviewer) | 0.85 | [ao1](../reviews/ao1-rstation66-thmB-blind.md) |
| rStation 66 Thm B at **M = 2** | **VALID**: F₂^{r−2} is a smooth quadric; all source cohomology algebraic; determinant lines algebraic with no HC input. Sanity: at M = 2 all lines are balanced, so nothing non-Hodge is claimed (58 cyclic cases checked exactly) | 0.88 | ao1 |
| Cycles explicit; no variational HC / specialization / Hodge-generic step; pointwise | confirmed | — | ao1 |
| **rStation 67 Thm B** (hypersurface transfer, fixed target, arbitrary polarization, special/CM/decomposable targets) | **VALID** | 0.85 | [ao2](../reviews/ao2-rstation67-thmB-blind.md) |
| rStation 67 §§3, 5 (source delivers a local hypersurface of periods with algebraic Weil spaces) → Theorem A Weil-class claim | **GAP (repairable)** + UNVERIFIED-UPSTREAM: the determinant-to-W_K(A) step for the eightfold isogeny factor is not written (standard repair: idempotent, diagonal pullback, Künneth projector, σ + σ̄ sum); rests on [4, Thm B] at M = 2, [4, §3.2] disconnected covers, [4, §4] canonical extension, positivity of (1.2) | 0.7 | ao2 |
| rStation 67 Prop 6.1 (**all powers**) | **GAP (repairable, citation-level)**: simple members VALID (0.8); nonsimple members depend on rStation 56 §9 with colliding reference numbers, rStation 3 Prop 5 (unrefereed), an unidentified "[16, Cor. 1.11]", and unchecked hypotheses of Milne Thm 1.8 | 0.65 | ao2 |
| **AK-2 rank 15 on the T5 component** | **VALID**, repairable wording gap ("Zariski-open" → complement of a proper analytic subset, or justify algebraicity). Each single maximal degeneration already gives rank 15; no cross-degeneration comparison is used. Script rerun: ALL ASSERTIONS PASSED, spans T5 15/15, T0 14/13 | 0.85 | [ao3](../reviews/ao3-ak2-rank15-blind.md) |

No FALSE step was found by any reviewer.

## 2. How the pieces fit (orchestrator analysis, not reviewed)

The Weil-class claim for all Q(i)-Weil sixfolds can be assembled **without** rStation 67's volume (1.2) and **without** its disconnected-cover input:
1. T5 generates G (AK-2 §2, COMPUTED `|⟨tuple⟩| = 1393459200`), so its component consists of connected covers with q = 0.
2. AK-2 (AO-3 VALID): the period map on that component has rank 15, so near a maximal-rank point the local image is a smooth hypersurface in the 16-dimensional U(4,4) domain.
3. rStation 66 Thm B at M = 2 (AO-1 VALID): all inertia has order 2 (𝓑 involutions, real reflections), so the multiplicity determinants are algebraic at every member.
4. Missing written step (AO-2 GAP): from those determinants to algebraicity of W_K(A) for the eightfold isogeny factor A.
5. rStation 67 Thm B (AO-2 VALID): transfer to every Q(i)-Weil sixfold, all discriminants including [−7].

If step 4 is written and reviewed, the conclusion "W_K(A) is algebraic for every Q(i)-Weil sixfold A" would rest only on rStation 66 Thm B's upstream inputs (§3 below), not on the volume computation or rStation 40 §§3.2, 4.

## 3. Remaining unrefereed upstream inputs

| input | used by | status after AO |
|---|---|---|
| OpenAI Gale preprint (6 Oct 2026, rev 1581d4c) Lemmas 3.1–3.4, Prop 3.3 | rStation 66 Lemma 2.1 | unrefereed; **re-derived by the AO-1 reviewer from quoted text, no error found**. Not the withdrawn October 2026 preprint |
| OpenAI Companion results 2.1–2.3 (cite unavailable companion [18]; CM Hodge theorem [17]) | rStation 66 | only the elementary closure part of 2.1(i) is load-bearing for Thm B; the CM-HC part [17] is **not** used at M = 2 |
| rStation 40 v4 §2 and §8.2 (Brauer cancellation by perfect contractions) | rStation 66 §2.2 | unrefereed; argument reproduced by the AO-1 reviewer |
| rStation 40 §3.2 (disconnected covers), §4 (canonical extension); rStation 67 volume (1.2); [11, Lemma 6.17] | rStation 67 §§3, 5 | bypassed by §2 above for the T5 component |
| rStation 56 §§7–9, rStation 3 Prop 5, "[16, Cor. 1.11]", Milne Thm 1.8 hypotheses | rStation 67 Prop 6.1 (all powers) | open; citation-level gaps |
| Braid/Fox monodromy = geometric monodromy; Schmid (4.12) | AK-2 | standard; published citation to be added |

## 4. Decision for Phase AP

**GO.** AO-1, AO-2(a), AO-3 pass with repairable gaps only; the route is not closed.

Exact next step (AP, not started):
1. Write a self-contained proof file for the assembled Weil-class statement of §2, including step 4 (determinants → W_K(A)) and AO-1's (2.3) repair, citing AK-2 for rank 15; then blind-review it.
2. Audit the all-powers inputs: rStation 3 Prop 5, rStation 56 §9 with its bibliography, Milne Thm 1.8 hypotheses, identification of "[16, Cor. 1.11]".
3. Optional: an independent second check of OpenAI Lemma 3.4 at M = 2 (the only load-bearing external construction).

If (1) passes blind review, the project would hold a working-level VERIFIED proof that Weil classes are algebraic on every Q(i)-Weil sixfold. This is a result **claimed first by rStation 67**; our contribution would be verification and the volume-free assembly.
