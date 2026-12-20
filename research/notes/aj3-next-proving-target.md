# AJ3 scout: the next proving target for Phase AK

**HEURISTIC — scouting note, Phase AJ (worker AJ3Scout), 2026-12-20.** This note proves no new case of the Hodge conjecture. It ranks open targets and records the exact checks made while scouting. Labels:
- **CITED**: checked against a source fetched in this run (URL list in §6);
- **COMPUTED**: exact output of a scratch script in `/tmp/aj-w4/` (§7; the scripts are not in the repository);
- **PROVED**: a short internal argument, not reviewed;
- **HEURISTIC**: my assessment;
- **UNVERIFIED**: not checked in this run.

"Claimed" always means claimed in an unrefereed preprint.

## 1. Coverage map: who claims what (CITED)

Weil classes on polarized abelian 2n-folds of Weil type, signature (n,n). Write δ = (−1)ⁿ det h modulo norms; "split" means δ = 1.

| K | 2n | δ | Refereed | Severn (Zenodo) | Silaev | Other unrefereed claims |
|---|---|---|---|---|---|---|
| any | 4 | all | Markman 2502.03415 abstract (preprint; Schoen's degeneration) | — | — | — |
| any | 6 | split | none; Markman 2502.03415 (preprint) | — | — | — |
| Q(√−3) | 6 | all | none | G34 Thm B (23567073); G32 for [−2] | 13 nonsplit families | rStation 56 (all) |
| Q(√−3) | 8 | split | none | G34 Thm A | — | — |
| Q(i) | 6 | [−3] | none | 24172724 (W(E₈)·μ₄, 12 branch points) | — | rStation 66 |
| Q(i) | 6 | all other nonsplit | none | **not claimed** (24172736 states only [−3]) | — | rStation 67 Thm A (all δ) |
| Q(√−6), Q(√−5), Q(√−15), Q(√−10), Q(√−2) | 6 (some 2q) | some nonsplit | none | — | — | rStation 263, 133, 151: families of small dimension (e.g. ≤ 3), not the 9-dimensional domain |
| any K ≠ Q(√−3) | 8 | split | none | — | — | OpenAI split-eightfold preprint **withdrawn 7 Oct 2026** ("a sign error invalidates a stabilization-trace cancellation argument", OpenAI `history.md`) |

Further notes on the sources:
- **Severn's records.** 23570103 (powers) only combines the claims above with Markman's theorem and adds a Hodge-group statement (SU_H for End⁰ = K, dim 6 or 8). The other Severn records are G32 v0.19 (24239608), its Lean record (24241039), certificate archives, and an unrelated G₂ paper.
- **Severn's scope section** (transfer-theorem.tex, §"Scope", CITED) says the following. From unproved working notes, "primitive data of degree 5 to 12 … signature (3,3), rank six and r_eff ≥ 12 show no odd valuation at an inert q ≥ 5"; and "the inert-prime analysis says nothing about the ramified symbols". His budget is n² + 3 ≤ r_eff ≤ Σc_j = 2d + 2n (Cor. "Budget").
- **rStation 75 v2** (unrefereed; its authors write that both use AI systems and assert no independent human verification) claims two classification results:
  - m = 4 in the reflection case: only K = Q(i) or Q(√−3). For W(E₈)·μ_k and G₃₃ the image is at most a hypersurface, and G₃₄ is the only dominant case.
  - m = 3 in the reflection case without descent, for new fields: only G₂₄ over Q(√−7) and G_F = ⟨W(F₄), iφ/√2⟩ over Q(√−2), and "every balanced family … has split discriminant".
  - Reflection-free sources need u ≥ 23 (m = 4) or u ≥ 14 (m = 3, new field).
- **rStation 115** (same authors) treats descent: "Through a non-Galois intermediate cover, descent forces one of six groups, over Q(√−15), Q(√−5) or Q(√−2) … We do not know whether any of them is realized."
- **rStation 67 Thm B** is field-independent. If a smooth local hypersurface Z ⊂ D(h) of signature-(m,m) periods has algebraic Weil spaces, then every K-Weil (2m−2)-fold has algebraic Weil spaces, for any discriminant.
- **Brosnan** (arXiv 2609.14169 abstract): families of Weil-type 2n-folds "only have maximal unipotent degeneration when the discriminant is (−1)ⁿ". This confirms that nonsplit targets need a non-degenerate dominance certificate, as in Severn's G32.
- **Perry** (arXiv 2604.00511): equivariant semiregularity "answers a question of Markman [Mar25, Conjecture 7.3.9]". The weaker semiregularity of Markman's Question 11.4, needed for n = 4 (AF note §2.3), is not claimed.
- **No other 2025–2026 arXiv paper found.** An arXiv search (abs "Weil type"/"Weil classes"/"Hodge conjecture" and abelian, 2025–2026) found no further claim on sixfolds or eightfolds: van Geemen–Rapagnetta 2607.18341 is about fourfolds; Mostaed 2603.20268 treats CM points only and proves no algebraicity; Markman 2509.23079 is a strategy paper.

**Upshot (HEURISTIC).** Excluding refereed work and Severn/Silaev, the open core is as follows:
- (a) nonsplit Q(i) sixfolds with δ ≠ 3. These are claimed only by rStation 67.
- (b) nonsplit sixfolds over every K ∉ {Q(i), Q(√−3)}. No full-domain claim exists.
- (c) Weil eightfolds over any K ≠ Q(√−3), and nonsplit Q(√−3) eightfolds. No claim exists.

## 2. Exact facts established in this run

**F1 (PROVED; standard).** Suppose K has exactly one ramified prime, as Q(i), Q(√−2), Q(√−3), Q(√−7) do.
- By the Hasse norm theorem and the product formula, a positive δ is a non-norm only if some inert prime q has v_q(δ) odd.
- So these fields need an "inert" nonsplit class: q ≡ 3 mod 4 for Q(i); q ≡ 5, 7 mod 8 for Q(√−2), so q ≥ 5; q ∈ {3, 5, 13, …} for Q(√−7); q = 2, 5, … for Q(√−3).
- Fields with two ramified primes (Q(√−5), Q(√−6), Q(√−10), Q(√−15)) can be nonsplit through the ramified symbols alone.
- Severn's inert-prime screen (CITED, unproved) therefore blocks degree-5–12 primitive sources for every nonsplit Q(√−2) class and for Q(i) classes with q ≥ 7. It says nothing about ramified-symbol classes.

**F2 (COMPUTED; `g34classes.g`, 4 s).** G₃₄ = ⟨reflections in Severn's 10 roots⟩, |G| = 39 191 040, has 169 classes and 126 reflections. It has exactly two classes with c = rank(g−1) = 2:
- order 2, spectrum (1⁴, −1, −1), |C_G| = 13 824;
- order 3, spectrum (1⁴, ω, ω̄), |C_G| = 11 664.

Both have age 1 and real classes, and **both are products of two reflections**. So the only data (R¹⁸, C) within the n = 4 budget (Σc = 20, r ≥ 19) are coalescences of R²⁰. HEURISTIC: c additive ⇒ trivial local monodromy at the collision ⇒ same Hermitian space, so these data cannot carry a new discriminant. G32's [−2] datum, by contrast, uses the involution x² of AF.2 in a group whose reflections have order 3 (non-coalescent: HEURISTIC, not computed). So **nonsplit Q(√−3) eightfolds have no G₃₄ source** (HEURISTIC).

**F3 (PROVED).** Excess lemma.
- For w ∈ W(E₈) (rational), the eigenvalue −i has multiplicity ≤ 4, so c(iw) ≥ 4.
- Q(i)-data need an even number ≥ 2 of i-type points, so the excess Σ(c_j − 1) is ≥ 6.
- For n = 4, d = 8: excess ≤ 2d + 2n − (n² + 3) = 5.
- Hence **no W(E₈)·μ₄ family of Q(i)-Weil eightfolds is dominant** (r ≤ 18). The same count rules out W(E₇)·μ₄ and W(E₆)·μ₄ (excess ≤ 3, ≤ 1), and W(E₈)·μ₃ for Q(√−3) eightfolds.
- This agrees with rStation 75 Thm A.

**F4 (COMPUTED; `e8mu4.g`, `e8mu4all.g`, ~10 s each).** In ⟨W(E₈), iI⟩ (|G| = 1 393 459 200, 224 classes, 120 reflections), the sixfold budget (Σc = 22, Σage = 11, r ≥ 12, an even number ≥ 2 of i-type points) admits 257 class data. Exactly **two** contain a point whose order is divisible by 7:
- an i-type involution (c = 4, age 2);
- one of two i-type classes of order 28 (c = 8, age 4);
- 10 reflections; r = 12, so the family has dimension 9 = n².

**F5 (COMPUTED; `e8tuples.g` + `disc_qi.py`, 355 s).** For 46 of the 56 data of shape (C₁, C₂, R¹⁰), r = 12, one generating product-one tuple was built per datum (the GAP run stopped at the 1200 s limit, so 10 data are unrun). For each tuple I computed the parabolic cohomology and Severn's cup-product formula (Lemma 7.2 of G34, with general preimages a_i), with h = iS:
- **Checks.** Every case passed: S skew-Hermitian, S vanishing on coboundaries, independence of the a_i, and m = 6 with signature (3,3).
- **Classes.** 44 data are split. Two are nonsplit with δ = 3; both contain an order-12 i-type point (c = 8). This reproduces the class [−3] of Severn's Q(i) theorem from the same group, which validates the pipeline (it does not identify his datum).
- **Order 7.** Both order-28 data are **split** (det h = −2 and −1).

So within W(E₈)·μ₄, no direct source reaches a Q(i) class involving 7. This is consistent with Severn's screen. Caveat: one tuple per datum; other braid orbits were not run.

## 3. Candidates

### Candidate A — Q(i) Weil sixfolds of discriminant [−7] (then [−21], [−11], …)

1. **Target.** The Weil classes of *every* polarized abelian sixfold of Weil type for Q(i) with δ = 7 are algebraic.
   - Why it is open: Markman's results cover only δ = 1 and Severn claims only δ = 3 (CITED, §1); Koike's family is split (project notes, UNVERIFIED in this run). It is claimed only by rStation 67 (AI platform, no human verification asserted).
   - Severn's Theorem B route (A × E × Ē) needs every split Q(i) eightfold, which no source reaches (F3).
2. **Invariants.** Moduli dimension 9; K = Q(i); Schur index 1 is automatic for W(E₈)·μ₄ (entries in Z[i]); m_σ = 6 and (3,3) hold for all 257 data (F4); r − 3 = 9 at the edge of the budget.
   - Discriminants achieved: only {1, 3} (F5, 46/56).
   - Real classes for (L): reflections are real. For i-type classes, iw is real iff w ~ −w in W(E₈); this was not computed.
   - G₂₉ and G₃₁ have orders 2⁹·3·5 and 2¹⁰·3²·5. By Severn's local formula (HEURISTIC) they cannot produce 7. A direct source therefore needs d ≥ 13 with 7 | |G|.
3. **Routes.**
   - (i) **rStation 67 Thm B** (hypersurface transfer, field-independent; CITED statement) applied to the m = 4 datum (𝓑, 𝓑, R¹⁶) in W(E₈)·μ₄, whose image is a 15-dimensional hypersurface. Its proof is §2 of rStation 67: Hermitian completion by a Weil surface, a transverse surface direction, rational unitary approximation, and Schoen's contraction. This is Severn §10 (audited VALID in AI) plus one new transversality step.
   - (ii) A Q(i) source of degree ≥ 13 with an order-7 point whose ℓ₇ length is odd. HEURISTIC: unlikely to be small.
4. **First AK test.**
   - (a) Finish F5: the 10 remaining data, plus all 257 data with r ≥ 13, one tuple per braid orbit. This closes the direct d = 8 route exactly.
   - (b) Build (𝓑, 𝓑, R¹⁶) (r = 18). Compute dim V_par = 8, its δ (rStation 75 says split), and the codifferential rank (expected 15) with our G32 Lemma 5.1 machinery.
   - (c) Blind-audit rStation 67 Thm B, the only new step. It is short and field-independent.

### Candidate B — nonsplit sixfolds over Q(√−5) or Q(√−15) (ramified-symbol classes), and over Q(√−2), through the non-Galois descent list

1. **Target.** Every polarized Weil sixfold for K = Q(√−5) with δ = 2 is covered (a class carried by the symbols at 2 and 5, F1); similarly for Q(√−15).
   - Why it is open: no refereed result; no Severn or Silaev claim. rStation 133 and 151 claim only positive-dimensional sub-families. Our AD splitness theorem does not cover these fields.
2. **Invariants** (CITED, rStation 115 Thm 3 and Table 1).
   - Groups: (a) G₂₇, F = Q(√−3, √5), K = Q(√−15); (b) W(H₄)·μ₄, K = Q(√−5); (c) W(H₄)·μ₃, K = Q(√−15); (d) G₃₁·μ₈, (e) W(E₈)·μ₈, (f) ⟨W(F₄), φ/√2⟩·μ₄, all over Q(√−2).
   - Genus-0 intermediate curve with N′ ∈ {11, 12}; u = 4 for (a)–(d) and (f), u = 8 for (e); Σr_i = 2m + 2u.
   - rStation 115 reports product-one generating witnesses for every listed multiset and leaves the descent realization open.
   - Schur index 1: reflections force index 1 (rStation 75 argument, CITED). Real branch classes: reflections yes; the rest is unchecked.
   - HEURISTIC: in (d)–(f) the U-local monodromies have orders in {2, 3, 4, 8, 24}, prime to the Q(√−2)-inert primes 5 and 7. So Severn's formula predicts split unless the induced local monodromies on B acquire such orders.
   - (b) contains order-5 points ((0₂, 1/5, 4/5)), and Q(√−5) and Q(√−15) can be nonsplit through ramified symbols. This is the most promising sub-case.
3. **Machinery.** The transfer theorem's conditions (L), (D) and δ are group-agnostic (24172736 abstract, CITED). Our parabolic cup-product code (F5) adapts to F-coefficients.
4. **First AK test.** For (b) W(H₄)·μ₄ (|W(H₄)| = 14 400):
   - rebuild the Table 1 tuples;
   - decide whether a non-Galois cover B′ → P¹ realizes the descent with period dimension ≥ 9;
   - compute δ of the K-Weil part H¹_par(B′, U) with its descended form, and the codifferential rank.

   Stop if every configuration is unrealizable or split.

### Candidate C — split Weil eightfolds over Q(i) (then any K ≠ Q(√−3))

1. **Target.** The Weil classes of every split Q(i) eightfold are algebraic.
   - Why it is open: the only general claim (OpenAI) is withdrawn; rStation 67 Thm C gives only a 15-dimensional locus; Markman's method stops at n = 3 (AF note).
   - Payoff: via Severn §10 (VALID in AI) or rStation 67 Thm B, it gives all Q(i) sixfolds independently of rStation 67's source.
2. **Invariants.** Moduli dimension 16; r − 3 ≥ 16; Σc = 2d + 8.
   - F3 excludes W(E₆,₇,₈)·μ₄, and rStation 75 excludes all reflection groups.
   - A source needs a reflection-free primitive group with u ≥ 23 and enough classes of small c, or Markman's (N1) + (N2).
3. **First AK test.** Run a CTblLib screen: groups with a Q(i)-valued faithful character of degree 23–48, Schur index 1, and Σ_{chosen classes} c = 2d + 8 over ≥ 19 classes with balanced ages. (The c-values come from character values of powers.)

## 4. Ranking (HEURISTIC)

| Rank | Target | Why this rank | Main risk |
|---|---|---|---|
| 1 | **A**: Q(i), δ = 7 | All finite inputs live in W(E₈)·μ₄, where our exact pipeline already runs (F4, F5). The open step is one short field-independent lemma (rStation 67 Thm B), structurally Severn §10 plus transversality | Thm B may be gapped (transversality of Z to the product domain). The result would confirm an existing unrefereed claim rather than be first. A direct source is excluded at d = 8 |
| 2 | **B**: Q(√−5) / Q(√−15) / Q(√−2) via descent | Finite explicit list, small groups (W(H₄) of order 14 400), and the only route to a first nonsplit full-domain family over a new field | Descent may be unrealizable or dominance may fail. For Q(√−2), Severn's formula predicts split (orders prime to 5, 7). The descended K-form must be built correctly |
| 3 | **C**: split Q(i) eightfolds | Largest payoff; no competing claim | No known source: reflection sources are impossible (F3, rStation 75); reflection-free sources need u ≥ 23; Markman needs (N1) + (N2) |

**Not recommended:**
- Nonsplit Q(√−7) sixfolds via G-covers: AD (|G| ≤ 168), rStation 75 Thm C (G₂₄ split) and rStation 115 (no Q(√−7) descent) all block them. A source needs u ≥ 14 reflection-free. Note that G₂₄ (order 336) is outside our AD bound; its splitness is CITED, not computed.
- Nonsplit Q(√−3) eightfolds via G₃₄ (F2).
- Further O1-type G34 work.

## 5. Concrete AK work order

1. Commit the `/tmp/aj-w4` scripts as `research/experiments/ak-*`, rerun them, and finish F5: 56/56 data, all r ≥ 13 data, one tuple per braid orbit.
2. Run the (𝓑, 𝓑, R¹⁶) codifferential-rank and δ computation.
3. Blind-review rStation 67 Thm B.
4. In parallel, run the W(H₄)·μ₄ descent feasibility test (Candidate B).

## 6. Sources fetched (all retrieved 2026-12-20)

- **Zenodo (Severn).** Records [24172724](https://zenodo.org/api/records/24172724), [24172736](https://zenodo.org/api/records/24172736) (+ `transfer-theorem.tex`, §§"Constraints", "Scope"), [23570103](https://zenodo.org/api/records/23570103); creator search `https://zenodo.org/api/records?q=creators.name:Severn`.
- **arXiv abstracts.**
  - Markman [2502.03415](https://arxiv.org/abs/2502.03415), [2509.23403](https://arxiv.org/abs/2509.23403), [2509.23079](https://arxiv.org/abs/2509.23079)
  - Mostaed [2603.20268](https://arxiv.org/abs/2603.20268)
  - Brosnan [2609.14169](https://arxiv.org/abs/2609.14169)
  - Perry [2604.00511](https://arxiv.org/html/2604.00511v2) (§1.1)
  - van Geemen–Rapagnetta [2607.18341](https://arxiv.org/abs/2607.18341)
  - Floccari–Fu [2610.31740](https://arxiv.org/abs/2610.31740)
  - arXiv API searches
- **rStation.** Papers [56](https://rstation.ai/problems/hodge_conjecture/papers/56), [58 v3](https://rstation.ai/problems/hodge_conjecture/papers/58/v3), [66](https://rstation.ai/problems/hodge_conjecture/papers/66), [67](https://rstation.ai/problems/hodge_conjecture/papers/67), [75 v2](https://rstation.ai/problems/hodge_conjecture/papers/75/v2), [115](https://rstation.ai/problems/hodge_conjecture/papers/115), [137](https://rstation.ai/problems/hodge_conjecture/papers/137), [151](https://rstation.ai/problems/hodge_conjecture/papers/151), [263](https://rstation.ai/problems/hodge_conjecture/papers/263), [53](https://rstation.ai/problems/hodge_conjecture/papers/53); the [listing](https://rstation.ai/problems/hodge_conjecture/papers) (first page only).
- **OpenAI.** [history.md](https://raw.githubusercontent.com/openai/math/main/history.md) (October 7, 2026 withdrawals); [README](https://raw.githubusercontent.com/openai/math/main/README.md).
- **UNVERIFIED in this run** (cited earlier in the project notes, not re-fetched): Schoen 1988/1998, Koike, Moonen–Zarhin, van Geemen CIME, Voisin Bourbaki 1248, Foster–Greenwood. Further rStation pages beyond the first listing page were not searched.

## 7. Scratch computations (`/tmp/aj-w4/`, GAP 4.14.0 via the full path `~/opt/gap-4.14.0/gap -q -o 8g`, python3 3.9.6, Fractions only)

| Script | Purpose | Runtime / status |
|---|---|---|
| `g34classes.g` | F2 | 4 s |
| `e8mu4.g` | F4, the 7-divisible data (row action) | ~7 s |
| `e8mu4all.g` | F4, all 257 data (column action) | ~10 s |
| `e8tuples.g` | tuple construction for F5 | stopped at the 1200 s limit after 46/56 data; output `e8tuples.txt` |
| `e8count.g` | count of 56 two-point data | 11 s |
| `disc_qi.py e8tuples.txt` | F5 | 355 s |

The asserted checks in `disc_qi.py` are: product = 1, invariance of the form C, S skew-Hermitian, S zero on coboundaries, and independence of the preimages. GAP class numbers differ between runs; the spectra and invariants are what identify a datum.
