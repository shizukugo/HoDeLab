# BA-2 blind referee report: whole-document review of `q2-note.md` (the Q(√−2) descent classes of rStation 115)

Referee: BA2Referee (independent, adversarial, blind). Date: 2026-12-23. Working level, not refereed.
Nothing in this report or in the reviewed note is, or may be described as, a proof of the Hodge conjecture or of the algebraicity of any Weil class. Verdicts: VALID / GAP (repairable or not) / FALSE, with confidences in [0,1].

---

## Part 1. Packet hashes and isolation statement

| file | sha256 | lines |
|---|---|---|
| `/tmp/ba-packets/packet2/00-README.md` | `7960215dce6c521633f497ec9fe51e36f52519ae95be76a1733b61bc426c23dd` | 92 |
| `/tmp/ba-packets/packet2/q2-note.md` | `7be3d9d7d6c61e28e8089c9bda98fdf14ba2623971267dfb7fb9904f64814a5a` | 561 |

All line numbers `l.N` below refer to `q2-note.md` as packed.

**Isolation.**
- **Read:** only `/tmp/ba-packets/packet2/00-README.md`, `/tmp/ba-packets/packet2/q2-note.md`, my scratch folder `/tmp/ba-BA2/`, and the four published papers fetched below.
- **Not opened, listed or searched:** no file under `/Users/shizuku/Desktop/HoDeLab/` (no repository note, script, output, review or record, including every file the note cites by path), no other folder under `/tmp/`.
- No git, no sub-agents. No access to rstation.ai, zenodo.org, hexagonmath.org or github.com/openai.
- **Written:** this file, plus scripts and outputs in `/tmp/ba-BA2/` only.
- **Treatment of quoted claims:** every verdict, confidence, review status, "verified" label and quoted script-output number in the note is treated as an **UNVERIFIED** claim about documents I cannot see. Below, "consistent" means internally consistent with the rest of the note; it does not mean the claim is confirmed.

**Sources fetched** (2026-12-23T02:50:54Z). For all four, my sha256 equals the hash recorded in the note.

| paper | URL | sha256 |
|---|---|---|
| DL24 | https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i1p27/pdf | `5c971d745fdbd5a053f832dfeb36c78b36809bfb8d0e293f3c1037a6cf3b0ef8` |
| LR16 v2 | https://arxiv.org/pdf/1603.05969v2 | `a95dba74693389e8661684e6daadbf25ca323d6eb679f91563e924908c51a2a0` |
| BGRW17 v1 | https://arxiv.org/pdf/1512.04764v1 | `6c4dc4cd8b2a9aec474136a1b65bff3ef5a68a83f0c3665a758ebd7c66934b05` |
| WY23 v1 | https://arxiv.org/pdf/2110.14581v1 | `f3498b59739f954f757e63f5aa37eaed18824f56a7e5845b2a485ef8594f9626` |

The lecture notes of §0.5/§10 (Assing, Bristol handout, Lassueur) were not fetched. The number-theoretic and Brauer facts they support were re-derived by hand (Part 3, item 1).

**Independent exact checks** (scratch only; exact arithmetic throughout).
- Number types: integers, `fractions.Fraction`, sympy exact polynomials, numpy integer arrays only.
- No floating point in any mathematics. `random` is used only to pick test instances, through integer methods.

| script | purpose | sha256 (.py / .out) | wall time |
|---|---|---|---|
| `c1_arith.py` | Prop. 1 by an independent route; group orders; centralizer orders; rank sums and determinants of all 21 rows; tables; B1 statuses; minimal degrees in §5.7 | `e8b0d718968704c1fd7d02cca0772644745cb1de92a1c54ae8167994ad53f7a0` / `c190ea6f17bcdc014da2539452e9f9be26feddd9646e576cdd235252b1ee3825` | ~3 s |
| `c2_groups.py` | full enumeration of G₃₁·μ₈ and M·μ₄ in GL₄(½Z[ζ₈]); classes, spectra, cosets, pseudo-reflections; Theorem 4(b) roots; a normal 2-subgroup of order 128 and its fibres | `adcc322f064d75b5dbb299fc6e7e838617fa5812fd84e68b697be9672e73de33` / `dbf942ce9368da74a7acd1932bbc6acf0d6dd146f99b5960ab954c0363a19606` | 188 s |
| `c3_pairfree.py` | pair-free tuples for (f) and for the base level of (d) | `2f1230ff6c28f24fccfbd7a0a377746b727f7b2f835ac7ecdc9b4f3b0ade2314` / `f4801215f5cf082ad2e312bad0aa1a7a22c070968becdaefe8a0a2d94d6385aa` | 6 s |
| `c4_rh.py` | explicit genus-0 transitive permutation tuples at the degrees of §5.7 | `91aea23f6c71d9a5a33314b96ee057a3f10bb3fd7cb4e862a7b32e79bea90c5a` / `032498cce69805dd547fbbcd57d07b836fda571529ef47641b275cd2d868c842` | <1 s |
| `c5_moves.py` | the braid words of moves m, p, q (§4.5) | `c20b119a55f7f41ec3946d00de3a7d2ad179b1ea891a3c1f0611e31eb2ff360f` / `89d2af7f5cc02c513d4ccb5ae5bb7ef0947ef15d66d3f69c957df425d34e64ec` | <1 s |
| `c6_balance.py` | Chevalley–Weil balance for all Galois conjugates of all 21 rows | `942fe79123cee13e7f225a30b2dfada83aeaedbe206a7f559131566ac946afe8` / `51e7ee8a702aae93192a2567c6d7b8d0410bcb8bd27a1b3d161540ed8093bc27` | <1 s |

---

## Part 2. Per-section verdict table

A GAP is "repairable" unless stated otherwise. In this table, "(math)" marks a GAP in the mathematics of a proof step. GAPs without that mark concern presentation, attribution or status labels.

| section | verdict | conf. | line refs | main reason |
|---|---|---|---|---|
| Header + Abstract | GAP (repairable) | 0.85 | l.3, l.9 | Theorem 6 is stated without its conditions ((H2); CLAIMED identification with Table 1); internal "Phase AZ" jargon; no open items stated |
| §0.1 Labels | GAP (repairable) | 0.80 | l.17–25 | "PROVED" is defined as argued or reproduced *here*, yet it is applied to Theorem 4.11, Prop. AZ-2 and §7's Q4.2–Q4.3, whose proofs are not reproduced; the scope of "verified" for Theorem 6 is unclear (Lemma 2 is paper-only) |
| §0.2 | VALID | 0.95 | l.27–29 | correct disclaimer |
| §0.3 | VALID | 0.85 | l.31–43 | consistent with the body (all quoted verdicts UNVERIFIED) |
| §0.4 | GAP (repairable) | 0.85 | l.45–50 | `rStationAKInputs` undefined; rStation 279 (used in §7) missing; Severn characterized second-hand as "unproved" |
| §0.5 | GAP (repairable) | 0.90 | l.51–57 | contradicts §4.2 on whether WY23 was fetched; WY23 Thm 1.1's scope misstated; theorem numbers otherwise **checked correct** against the fetched papers |
| §1.1 | VALID (as a summary of the CLAIMED framework) | 0.85 | l.62–71 | N / N′ / N_B inconsistent; status of (H2) unclear (definition versus "assumed" in §5) |
| §1.2 | VALID | 0.97 | l.73–75 | identities in ζ₈ and the action of σ checked by hand |
| §1.3 | VALID | 0.93 | l.77–83 | (d) and (f) orders, cosets and reflection classes recomputed exactly; (e) arithmetic consistent |
| §1.4 | VALID | 0.90 | l.85–100 | (d) and (f) class sizes, spectra and cosets recomputed; rank sums, determinants, coset balance and Chevalley–Weil balance checked for all 21 rows; (e) class sizes not recomputed |
| §1.5 | VALID | 0.95 | l.102–104 | |
| §1.6 | VALID (internal consistency; Theorem A itself UNVERIFIED here) | 0.75 | l.106–120 | the B1 and B2 logic re-derived; Theorem A / Corollary C are unpublished internal results, not proved in the note; B_N should be B_{N′} |
| §2 | VALID | 0.85 | l.122–126 | dim Z¹_par / B¹ = 10/4 and 14/8 agree with Prop. 3's rank formula; 𝒩 = R⁴ is consistent with R ∈ Q[x] |
| §3.1 L1–L4 | VALID | 0.93 | l.130–136 | L1, L2 and the L3 rotation/twist argument checked by hand; L2′ wording ambiguous; these are standard facts (attribution) |
| §3.2 Theorem F | VALID relative to its COMPUTED inputs | 0.88 | l.138–154 | logic sound; PF₂–PF₄ (552 / 11 520 / 181 440 tuples, 4 / 26 / 199 classes) and **PF₅ = ∅ reproduced exactly**; core classes and exchange lemma not recomputed |
| §3.3 D1–D4, Cor. 3.3 | VALID relative to its COMPUTED inputs | 0.85 | l.156–190 | logic sound; base PF₂–PF₅ = 2, 8, 44, 216 and **base PF₆ = ∅ reproduced**; a normal 2-subgroup of order 128 with 15 fibres of 4 reproduced; symbol clashes (K, c) |
| §3.4 | VALID (as quoted COMPUTED claims) | 0.80 | l.192–194 | UNVERIFIED outputs |
| §3.5 Prop. AX | VALID as a CONDITIONAL statement | 0.85 | l.196–214 | (C1)–(C3) reused with another meaning in §5.7; no software-correctness condition (compare (C5′)) |
| §4 intro | GAP (cosmetic) | 0.90 | l.216–218 | "All statements … come from AY-3", but §4.10 comes from AZ-2 |
| §4.1 | VALID | 0.90 | l.220–226 | m − ℓ(x) ≥ 2 checked (parity from det); pair-class counts above the 3 628 800/96-type lower bounds |
| §4.2 | GAP (repairable) | 0.90 | l.228–235 | quoted statements **match DL24 Lemma 2, Lemma 4, Prop. 6, Prop. 8, Thm 18 and LR16 Cor. 1.4**; but "[WY23], not fetched" contradicts l.55; W_g and ⩽_T undefined |
| §4.3 | VALID | 0.93 | l.237–241 | |
| §4.4 Lemma 3.2 | VALID | 0.90 | l.243–249 | proof re-derived against the fetched DL24 statements |
| §4.5 moves | VALID | 0.95 | l.251–259 | the three word formulas checked by exact computation (2000 random S₇ instances) and by hand |
| §4.6 Lemma 3.4 | VALID | 0.88 | l.261–270 | (A), (B), (C) re-derived, including the μ₈·H ∩ W = ±H step for (C); x versus x_v and w versus w_v |
| §4.7 Theorem 3.5 | VALID relative to COMPUTED (ii), (iii) | 0.88 | l.272–288 | every table sum checks; correction (iv) applied; "isomorphic problems III-C, III-D" is asserted without the isomorphism |
| §4.8 | VALID (as quoted) | 0.85 | l.290–313 | all 18 B1 statuses recomputed exactly and agree; redundant table cells |
| §4.9 Prop. AY | VALID as a CONDITIONAL statement | 0.85 | l.315–320 | |
| §4.10 Theorem 4.11, Prop. AZ-2 | GAP (repairable) | 0.85 | l.322–350 | proof not reproduced (rules, Lemma 2.5, "giant parts", "OKP" undefined), so the "PROVED" label exceeds the in-note evidence; unreviewed status stated consistently everywhere; arithmetic consistent; criterion D is consistent with BGRW17 v1 Cor. 1.3 as fetched |
| §5 conventions | VALID | 0.90 | l.352–356 | |
| §5.1 Prop. 1 | VALID | 0.95 | l.358–365 | (1)–(3) re-derived by hand; (1)–(2) also checked by an independent route on all 1824 squarefree x ≤ 3000 and on −300 ≤ x ≤ −1 |
| §5.2 Lemma 2 | VALID, with caveats | 0.80 | l.367–379 | the topology of step 3 is standard but not fetched; step 2 needs one sentence fixing the scalar |
| §5.3 Prop. 3 | VALID, with a GAP (math) in the wording of step 5 | 0.88 | l.381–397 | steps 1–4 and 6 checked; step 5 asserts "pairs to zero with all of H¹(L^∨)" without justification (fix 38) |
| §5.4 Theorem 4 | VALID | 0.92 | l.399–416 | place by place re-derived; integrality, unimodularity and (b)-roots recomputed for (d), (f); special orders dividing 24 checked from the Table-1 spectra |
| §5.5 Prop. 5 | VALID | 0.90 | l.418–422 | Brauer step, dual-lattice scaling and symbol at q re-derived |
| §5.6 Theorem 6 | VALID as a CONDITIONAL statement | 0.88 | l.424–441 | |
| §5.7 | VALID as a CONDITIONAL statement | 0.85 | l.443–455 | minimal degrees reproduced and realized by explicit genus-0 tuples; condition labels clash; "PROVED, Theorem 6" omits CONDITIONAL |
| §5.8 errata | VALID | 0.92 | l.457–462 | the three corrections are stated correctly and applied (Part 3, item 2) |
| §6 | VALID | 0.88 | l.466–490 | consistent with §§3–5 (counts, B1 tallies, review statuses) |
| §7 | GAP (repairable) | 0.80 | l.492–499 | omits Theorem A's un-re-reviewed repairs, the single-referee status of Cor. 3.3 and the unfetched topology; rStation 279 unreferenced; unreproduced "PROVED" items |
| §7.1 | VALID | 0.90 | l.501–508 | jargon only |
| §8 | VALID | 0.90 | l.510–519 | 37 800, (d) bounds and the split V1 values check |
| §9 | not mathematical; GAP (editorial) for a standalone note | 0.90 | l.521–547 | repository paths, a home-directory GAP path, internal run records; hashes UNVERIFIED |
| §10 | GAP (repairable) | 0.90 | l.549–561 | Carter, Dyer, rStation 279 and `rStationAKInputs` missing; [Weg17] incomplete; internal paths |

---

## Part 3. Findings on README items 1–5

### Item 1. Mathematical clarity and self-containedness

**1a. Hand and exact checks that agree with the note.**
- **§1.2 (l.75).**
  - z + z³ = √−2, z − z³ = z + z⁷ = √2, z² = i.
  - σ: ζ₈ ↦ ζ₈³ fixes √−2 and negates √2 and i.
  - Complex conjugation is ζ₈ ↦ ζ₈⁷.
- **Group orders (l.79–83, 420).**
  - |G₃₁| = 46 080 = 2¹⁰·3²·5; |G₃₁·μ₈| = 92 160 = 2¹¹·3²·5; |W(E₈)·μ₈| = 2 786 918 400 = 2¹⁶·3⁵·5²·7; |W(F₄)| = 1152; |M·μ₄| = 4608 = 2⁹·3² (c1).
  - Exact enumeration (c2): |G₃₁| = 46 080; ζ₈I ∉ G₃₁ and iI ∈ G₃₁, so [G″ : G₃₁] = 2; |G″| = 92 160.
  - The pseudo-reflections of G″ are exactly 60, forming one class with charpoly (x−1)³(x+1).
  - |W(F₄)| = 1152 and |M·μ₄| = 4608; the pseudo-reflections of M·μ₄ are exactly the 24 reflections of W(F₄), forming one class; τ swaps long and short roots.
  - (e): the reflections of W(E₈)·μ₈ are exactly the 120 of W(E₈), by a hand argument. ζ₈ˢw with s odd, or s = 2, would need a non-real eigenvalue of w of multiplicity 7.
- **Table 1.4 (l.87–98), (d) and (f), recomputed by exact enumeration (c2).**
  - (d): L = (240; 0₂,½₂) is the unique such class in ζ₈G₃₁. The c-classes (30), (360) (0₂,½₂), (640; 0₂,⅓,⅔) and (180; 0₂,¼,¾) lie in G₃₁. The L′-classes (1440), (2880) (0,¼,½,¾), (720; 0,⅛,½,⅞) and (720; 0,⅜,½,⅝) lie in ζ₈G₃₁. All match.
  - (f): A = (12) in iW, B = (72) in τW and C = (24) in iτW are the unique classes of spectrum (0₂,½₂) in those cosets.
- **Table 1.4, all 21 rows (c1, c6).**
  - Rank sum: Σ rk(1−g_i) − 2u = 6; determinant exponent ≡ 0; C₄-coset balance for (e).
  - Twin spectra: L₂+X equals L₁+X shifted by −¼.
  - h^{1,0} = 3 for every Galois conjugate κ ∈ (Z/24)^× (Chevalley–Weil balance, the input of Theorem 4 at the real places).
- **Spectra.** Every special local order divides 24, which is condition (a) of Theorem 4 at ℓ ≡ 7 mod 8 (l.409). For diagonalizable elements this is read off the spectra.
- **Centralizer orders** are integers for every quoted class size. The identities 3 628 800/192 = 18 900, 3 628 800/96 = 37 800 (l.512), 120·63/2 = 3780 (orthogonal root pairs) and det C(E₈) = 1 all hold.
- **Lower bounds for pair classes in (e)(III).** The bound class size/(|C_W(u₀)|/2) gives 113 400 ≤ 113 688, 453 600 ≤ 453 648 and 151 200 ≤ 151 584.
- **Tables.**
  - §3.3 (l.173–183): 5+2+3+3+1+2+1+6+1 = 24; 18+150+38+16+10+16+8+19+4 = 279; B1 tally 11; AY-1 ≤ AX-1 in every row (l.513).
  - §4.7 (l.278–284): good + not-good = pair classes in all five problems; A+B+C = not-good, including AZ-1's split 1462/10 705/73.
  - 39 248 − 10 756 = 28 492 ≥ 27 008 good, so 1484 pqC classes have an intransitive H_P. This is consistent with 5184 intransitive pair classes (l.338).
  - §4.10 (l.330–331): 110+2077+1593 = 3780 and 3569+26+185 = 3780; 880+1360 = 2240 and 1980+0+260 = 2240; 34 064+5184 = 39 248; 34 064−13 = 34 051. The products 39 248·3780 ≈ 1.5·10⁸, 39 248·2240 ≈ 8.8·10⁷, 5184·3780 ≈ 1.96·10⁷ and 5197·2240 ≈ 1.16·10⁷ match l.336 and l.338.
- **B1 statuses (l.150, 152, 294–311).** All 18 τ values re-evaluated exactly in Z[√2] (c1); every "holds" / "n/a" agrees.
  - The AY-1 (f) value τ = −14 + 8√2 is B1-n/a. The note does not claim B1 for it.
  - §6's "B1 on 1/3/3/1/2" tallies agree with §4.8.
- **Pair-free data (c3, exact).** In this report, a k-tuple of reflections is pair-free if no tuple in its B_k-orbit has two equal adjacent entries.
  - (f): PF₂, PF₃, PF₄ have 552, 11 520, 181 440 tuples in 4, 26, 199 Inn-classes, and **PF₅ = ∅**. This is the key input of Theorem F step 2 (l.141, 149), reproduced exactly.
  - Base level of (d), with the 15 transpositions of S₆: 2, 8, 44, 216 Inn-classes and **PF₆ = ∅** (l.163), reproduced exactly.
  - (d) at top level: PF₂ = 4 (l.158), reproduced.
- **(d) fibration (c2).** The subgroup generated by the small 2-power classes of G″ is a normal 2-subgroup of order 128. The 60 reflections fall into 15 cosets of it, 4 in each, and 92 160/128 = 720. This is consistent with l.160. I did not verify that it is all of O₂(G″) or that the quotient is S₆, beyond these counts.
- **Moves m, p, q (l.255–259).** With σ_i(a,b) = (aba⁻¹, a), re-anchoring S₂ gives new S₁ W-parts rwr, (u₀r)⁻¹w(u₀r) and (rwr)w(rwr)⁻¹, exactly as tabulated (hand check, and c5 on 2000 random instances).
- **§4.1 (l.222).** det x = (−1)^m and det x = (−1)^{ℓ(x)}, so ℓ(x) ≡ m mod 2. Then ℓ ≤ 8 gives m − ℓ ≥ 2 for m = 10, and ℓ ≤ 7 gives m − ℓ ≥ 2 for m = 9. Correct.
- **Lemma 3.2 (l.247–249).** Re-derived.
  - The pairs pass all entries (L2), and the full twist of (g, p, p) conjugates the pair by g with g fixed. So the pairs can be conjugated by ⟨w, u₀, ⟨f⟩⟩ = H_P, using Prop. 6 for ⟨f⟩ = W_x.
  - Prop. 8 (1)⇒(2) normalizes f.
  - Generation: from W ⊂ ⟨T⟩ follows ζ₈^{s₁} = S₁w⁻¹ ∈ ⟨T⟩ with s₁ odd. Correct.
- **Lemma 3.4 (l.265–270).** Re-derived.
  - In (C), the step "intransitive ⇒ ⟨T⟩ ≠ G″" holds because μ₈H ∩ W = ±H for H ≤ W, and −1 acts trivially on reflections.
  - (A) uses DL24 Lemma 2 ((1)⇔(3)) and Prop. 8 exactly as stated in the fetched paper.
- **Theorem 3.5's proof (l.288).** Sound, given COMPUTED (ii) and (iii) and any well-founded certification order.
- **Theorem F (l.147–153), D1–D4 (l.162–165), L3 (l.135).**
  - L3: the rotation ρ = σ₁⋯σ_{N−1} sends T to t₁·(t₂,…,t_N,t₁)·t₁⁻¹; the full twist on strands 2..N conjugates by t₁⁻¹. Correct.
  - D3 uses L3 legitimately, because βT generates.
  - D4 correctly restricts to the generating part of F(ḡ).
  - Theorem F step 3 needs simultaneous conjugation of the whole tuple by elements of G″ (legitimate by L3, since T generates). Only after ⟨K⟩ = G″ can K alone be conjugated. The text is compressed but correct.
- **Prop. 1 (l.360–365).** Re-derived by hand. Exact check (c1) by a route independent of the note's proof.
  - F = F⁺(√−1), so x ∈ F⁺^× is a norm iff (x, −1)_w = 1 at every place w.
  - For x ∈ Q and w | p: (x, −1)_w = (x, N_{F⁺_w/Q_p}(−1))_p = (x, (−1)^{d_p})_p, with d_p = 1 iff p ≡ ±1 mod 8.
  - The criteria (1) and (2) agree with this on all 1824 squarefree x ≤ 3000 (the count 1824 is confirmed) and on −300 ≤ x ≤ −1. The product formula holds on every S(x).
  - For (3): F⁺ has a place 𝔭 with N𝔭 ≡ 3 mod 4 exactly when 𝔭 lies over p ≡ 7 mod 8. σ swaps the two such places over p and the two real places. The Hasse norm theorem then gives Im res = σ-invariant classes.
  - Examples: S(5) = {2,5}, S(65) = {5,13}, S(35) = {5,7}; [7], [23], [31], [35] are not in ker res.
- **Theorem 4 (l.401–412).** Re-derived place by place.
  - Real places: the signature (3,3) comes from balance, checked in c6.
  - Odd 𝔭 not over p ≡ 7 mod 8 have N𝔭 ≡ 1 mod 4 (c1).
  - Places 𝔭 over ℓ ≡ 7 mod 8: 𝔭 is inert in F, since Frob_ℓ = complex conjugation in Q(ζ₈), and 𝔏 is c-stable.
  - Integrality (exact), unimodularity and condition (b) were recomputed: the reflections in e₁, …, e₄ lie in G₃₁ and in W(F₄); G₃₁ contains exactly 32 reflections in roots (1, iᵃ, iᵇ, iᶜ), each of norm 4.
  - Condition (b) holds because ℓ is odd, so 2/H₀(a,a) is a unit, and the chosen roots have unimodular Gram matrix. The dyadic place is fixed by the product formula. **VALID.**
- **Prop. 3 (l.383–397).**
  - Step 1: the identity (1−g)Σ_{k<m}(k+1)g^k = Σ_k g^k − m is correct, so 1 − e = (1 − g)·(−m⁻¹Σ(k+1)g^k).
  - Step 2: unitarity gives Q_{i+1}⁻¹y = Q_i⁻¹y, correct; H₀ ∈ GL_u(O) makes the orthogonality argument valid over k.
  - Step 3: correct.
  - **Step 5 (l.394) is incorrectly worded.** A lift ã ∈ H¹_c of a class orthogonal to H¹_par need not pair to zero with *all* of H¹(L^∨). The correct argument uses the adjointness of H¹_c(L) → H¹(L) and H¹_c(L^∨) → H¹(L^∨) under the two duality pairings: ã annihilates Im(H¹_c(L^∨) → H¹(L^∨)), hence ã ∈ ker(H¹_c(L) → H¹(L)), so a = 0 (fix 38). The statement is standard and true; this is a repairable GAP in exposition.
- **Prop. 5 (l.420–422).**
  - Inert q ⇔ q ≡ 5, 7 mod 8 (c1).
  - Brauer: for q ∤ |G| the decomposition matrix is a permutation matrix. Re-derived: Σχ(1)² = Σφ(1)² = |G| together with nonnegative integer entries forces this.
  - Every G-stable lattice is q^jΛ; Λ^# = q^kΛ makes q^k·h_V unimodular, and rescaling by q^k changes δ_K by a sixth power.
  - The symbol ((−2)/q)^{v_q} = 1. **VALID.**
- **Lemma 2 (l.369–377).**
  - Step 1: the multiplicity-one isotypic component over F is an F-form; correct.
  - Step 2: "so it equals h_V ⊗ F" needs the observation that both forms restrict to h_V|U′ on the summand U′_F (fix 37).
  - Step 5: c ∈ F⁺ is totally positive because h_V is positive definite at both embeddings of K, which covers all embeddings of F; correct.
- **Theorem 6 (l.426–432).** Follows from Lemma 2, Theorem 4, Prop. 1 and Prop. 5. The divisibility |G″| | |G| also follows directly from H ≤ G and G″ = H/K₀ (the image of H in GL(V) still surjects onto G″).
- **§5.7 (l.445–451).**
  - The order formula is the standard formula for induced representations; correct.
  - Prop. 5′ follows from Prop. 3 because o_j | 24 and q ≥ 5.
  - Counts: N_B ≥ 11 and N_B ≤ b + N′/2 give b ≥ 6 (N′ = 11) or b ≥ 5 (N′ = 12). Riemann–Hurwitz gives b ≤ 2n − q. The minimal degrees are therefore 6, 7 for N′ = 11 and 5, 7 for N′ = 12, as stated.
  - Explicit genus-0 transitive tuples exist at each (c4): for example n = 6 with index vector (4,1,1,1,1,2), and n = 5 with (4,1,1,1,1).
- **§8.4.** 8/3, 1024 and 6 are all norms from Q(√−2): 2 = N(√−2) and 3 = N(1+√−2). Split, as stated.
- **WY23 (§0.5 l.55).** Thm 1.1 is a uniform proof for all *finite Coxeter systems*, not only for Weyl groups; Thm 1.4 is for Weyl groups (checked in the fetched v1). Harmless here, since W(E₈) is a Weyl group (fix 8).
- **"Isomorphic problems III-C and III-D" (l.286).** Not justified in the note. My spectral check (c1) is consistent with an isomorphism given by the central twist ζ₈ˢw ↦ ζ₈^{5s}w = ζ₈ˢ(−1)ˢw:
  - the W-parts satisfy spec(w_D) = spec(−w_C), and spec(−w) = spec(w) for w ∈ C₈.
  - [INFERENCE] I have not checked that −w_C lies in class D, nor that −C₈ = C₈ as classes. The note should state the isomorphism or drop the word (fix 29).

**1b. Definitions missing or late.**
- H¹_par is used from l.65 but defined only inside Prop. 3 (l.387).
- W_g (parabolic closure), ⩽_T and ℓ_red (l.226, 230) are undefined.
- "Pair-free", "core", "restricted moves", "exchange lemma" and "Inn-classes" (l.140–143, 158, 163) are undefined. My reading in 1a reproduces the counts exactly, which suggests it is the intended definition.
- Also undefined: "twisted point" and "(un)twisted multisets" (l.100); T_[a,b]^k (l.124, 294); R¹⁰ (l.175).
- Undefined in §4.10 (l.336–340): "elliptic quasi-Coxeter", "D-stuck", "giant parts", "active", "OKP", the rule names "pair, hyp, gen, gen6, cmove, D", and "P2–P7".
- "Criterion D" is described only by its mechanism (l.337).
- Internal remark labels (R1, R2, R10; O32, O65; Q4.2–Q4.4) are unresolvable outside the project.

**1c. Notation clashes** (README examples confirmed, plus others).
- **N versus N′.**
  - (H1) uses N for B (l.64), §5.7 uses N_B (l.451).
  - Theorem A is said to be reviewed "for N = 12 and N = 11" (l.110): should be N′.
  - Corollary C, L3, D1, Lemma 3.2 and Theorem 3.5 write B_N (l.116, 134, 162, 247, 274) where B_{N′} is meant; Theorem 3.5 writes "N = 12, resp. 11" (l.274).
  - N also denotes a factorization length (l.231) and a tuple length (l.383).
- **x, x_v, x′, x_c, y_c.**
  - x := (S₁S₂)⁻¹ (l.222); Lemma 3.4(B) mixes x and x_v and should use w_v (l.267).
  - In §4.10, x′ = (L₁L₂)⁻¹ coincides with x of §4.1. The table header says ℓ(x_c) (l.328), where the text says y_c (l.326, 337).
- **Numbering against section numbers.**
  - Corollary 3.3 sits in §3.3 (l.188), but Lemma 3.2, Lemma 3.4 and Theorem 3.5 sit in §§4.4–4.7 (AY-3's internal numbering), and Theorem 4.11 sits in §4.10.
  - Theorem 4 (§5.4), Proposition 5 and Theorem 6 (§5) collide with §4, §5, §6 and with "DL24 Lemma 2", "DL24 Prop. 6", "Lemma 4".
  - "Lemma 2 (comparison)" (l.369) and "DL24 Lemma 2" (l.230) are different lemmas.
- **Theorem A versus Theorem 4.** Distinct objects (the criterion, l.110; triviality of δ_F, l.401). The prose keeps them apart, but the A/B/C/D overload makes reading hard:
  - Theorem A; A ∈ {U, U^∨}; blocks A, B (l.124); classes A–D of (e)(III) (l.95–96); classes A–C of (f) (l.97); criteria (A)–(C) (l.266–268); "escaped A/B/C"; "criterion D"; Lemmas D1–D4; Corollary C.
- **Condition labels.**
  - (C1)–(C3) of Prop. AX (l.208–210).
  - (C3′)–(C5′) of Prop. AY (l.317).
  - **(C1), (C2) of Prop. 5′ (l.447) mean something different** and are then cited bare at l.453 and l.495, while l.499 cites "(C3)" of §3.5. A reader of §7 cannot tell which (C1)/(C2) is meant without context.
- **Other clashes.**
  - K: the field (l.62 ff.), O₂(G″) (l.160–166) and the core (l.141, 149–152).
  - τ: the element φ/√2 (l.83), the trace in P₀ (l.114 ff.) and the base reflection τ₀ (l.163).
  - H: subgroup (l.71) and Hadamard matrix (l.83). M: group (l.83) and monodromy (l.108).
  - P₀: polynomial (l.108) and anchor pair (l.326).
  - c: special class (l.94, 163, 326), core size (l.163, same sentence), conjugation (l.383), scalar (l.369) and cocycle (l.387).
  - n: Q(ζ_n) (l.112), component count (l.472–480) and degree (l.451).
  - u: dim V (l.65) and dim U (l.383, 409).
  - "good" is used for pair classes (§4.4) and for vertices c (§4.10).

### Item 2. The four corrections

| correction | where stated | applied at | superseded text surviving? | verdict |
|---|---|---|---|---|
| (i) H₀(a,a) ∈ {1,2} false for the 32 roots (1, iᵃ, iᵇ, iᶜ) (H₀(a,a) = 4); only the reflections in e₁, …, e₄ and the E₈ simple roots are used | l.460 | l.410 | none; "{1, 2}" occurs only inside the erratum quote | **VALID**; recomputed: these 32 reflections lie in G₃₁ with norm 4, and the e_i-reflections lie in G₃₁ and W(F₄). Correctly labelled cosmetic: for odd ℓ, 2/H₀(a,a) is a unit for H₀(a,a) ∈ {1, 2, 4} |
| (ii) "primes ≡ 7 mod 8 never occur … as Theorem 4 requires" overstated | l.461 | l.416 (even valuation only, up to norms; example det A = 3+√2, norm 7, checked) | none ("never occur" occurs only inside the erratum quote; l.414 says only "all classes are trivial") | **VALID** |
| (iii) b = number of branch points of B′ → B | l.462 | l.451 | l.47 uses b before its definition (forward reference, fix 43) | **VALID** (minimal degrees reproduced) |
| (iv) "within two rounds" false for the synchronous procedure (4/3/3/2/2); any finite well-founded procedure suffices | l.517 | l.276 | none; but l.338 ("Three rounds clear all of them", AZ-2) repeats the same unqualified round-count style (fix 32) | **VALID** |

§5.8 (l.459) says three AY-2 corrections, and §8.6 adds the fourth. The count is consistent.

### Item 3. Attribution

- **Published results, checked against the fetched papers.** All are correctly stated and used within their hypotheses: finite (real) Coxeter group, and W′ finite for BGRW17 Cor. 1.3.
  - DL24 Lemma 2 (Carter's lemma), Lemma 4 (= LR16 Cor. 1.4), Prop. 6 (= [Weg17, Prop. 2.4.11] + [BGRW17, Thm 1.1]), Prop. 8 (1)⇔(2) (= BGRW17 Thm 1.1) and Theorem 18 (one fixed pqC element).
  - LR16 Cor. 1.4: pairs first, then a shortest factorization.
  - BGRW17 v1: Thm 1.1 (transitive ⇔ pqC; the hard direction is case by case, with E₆–E₈, F₄, H₃, H₄ by computer); Thm 1.2 (quasi-Coxeter ⇒ every reduced factorization generates W); Cor. 1.3 (W′ finite ⇒ Hurwitz-transitive on Red_{T′}(w), using Dyer's Thm 3.3).
  - WY23 v1: Thm 1.1 and Thm 1.4.
- **Criterion D (l.337).** Relies on Cor. 1.3 together with DL24 Lemma 2 in W′. Correct: for y elliptic in W, V^y = 0, so (W′)_y = W′ and every reflection of W′ lies below y in W′. For the same reason, every reduced T′-factorization generates W′ (DL24 Prop. 6 in W′). The note does not say so.
- **Inaccuracies.**
  - WY23 Thm 1.1 is for all finite Coxeter systems (l.55).
  - l.231 says WY23 was "not fetched", contradicting l.55 (superseded AY-3 wording).
  - Theorem numbers for BGRW17 are those of arXiv v1. The note cites JGT 20 (2017) without saying that the numbering is v1's.
- **Missing references.**
  - Carter 1972 (used at l.230 and l.342: Car72 Lemma 2 = Carter's lemma; Car72 Lemma 3 = "reduced ⇔ roots linearly independent", as in DL24 Prop. 7).
  - Dyer 1990 (l.346).
  - rStation 279 v1 (l.495; absent from §0.4 and §10).
  - `rStationAKInputs` (l.48, l.553).
  - [Weg17] is incomplete. DL24's bibliography gives: PhD thesis, Universität Bielefeld, 2017.
- **CLAIMED inputs.**
  - rStation 115 v1, rStation 75 v2 and Severn are marked CLAIMED (l.45–50, 551–554).
  - Every use as an input is flagged: §1.1 framework; (C1); Lemma 2 step 5; Theorem 6 condition 3; Lemma 7.1 counts (l.451); V1 (l.455).
  - I found **no CLAIMED input used as if established**.
  - Severn is characterized as containing an "unproved" screen (l.50, l.453) on the strength of AX-2's paraphrase alone ("not fetched"). This should be attributed as AX-2's reading (fix 7).
- **The note's own results.**
  - Theorem F, D1–D4, Prop. AX, the pair-graph reduction, Prop. AY, Theorem 4.11 / Prop. AZ-2, Theorem 6 with Props. 1, 3, 5, 5′, Lemma 2, Theorem 4: these are presented as project results. Nothing published is presented as the note's own.
  - L1–L4 and §4.3 are standard Hurwitz-action facts (compare DL24 §2.2). They are labelled "PROVED" but not claimed as original in §0.3; a remark "standard; proofs included for completeness" would remove any doubt (fix 54).
  - The order formula, Brauer reduction and Shapiro's lemma are standard and are cited or flagged as such.
- **Unpublished internal inputs.** Theorem A, Corollary C, B1 and B2 (l.106–118) are neither CLAIMED (external) nor CITED (published). They are unpublished internal results whose proofs are not in the note, and their repairs R2–R7 are "not re-reviewed" (l.110, 209). For a standalone note they should be listed in §0 as a third input class (fix 53).

### Item 4. Open items

- **Divisor cases (d)(I) and (e)(I).** Stated correctly in every place: Prop. AX.3 (l.201), Prop. AY.1 (l.318), §6 (l.472, 481) and §7.1 (l.494). No N′ = 12 exclusion lacks "maximal"; the abstract's "period dimension N′ − 3" (l.9) is precise.
- **q = 5 / class [5] (l.495).** Correctly stated as undecided, and consistent with Prop. 1 (res([5]) = 1), Theorem 4 and Theorem 6 (l.432).
  - The "Proved:" items in l.495 cite AY-3 §7 (Q4.2, Q4.3) and an `ay3` output part P5. These are not reproduced in the note and their review status is not stated, so the PROVED labels exceed the in-note evidence (fix 47).
  - It is also unclear how an (e) script (`ay3-e-we8mu8-components`) certifies the (d) lattices.
  - (f) is not discussed in §7 item 2 (5 ∤ |G″| for (f); l.432 covers it).
- **Six (d) exact counts.** Correct and consistent (l.188, 497, 472–480). However, the three exact counts of Corollary 3.3 rest on a single referee's computation, "not independently reviewed" (l.188). §7 lists this only obliquely ("a second referee … (C3)", l.499); it should be explicit (fix 46).
- **Dependence on rStation 115 Theorem 3.** Correct (l.498). Lemma 2 and Theorem 4 also use the identification, as stated.
- **(e)(II) review status.** "Unreviewed, single implementation" is stated consistently at l.9, 40, 218, 304–309, 320, 322–350, 484–485 and 496. Nothing describes (e)(II) as closed. The only overreach is the label "PROVED" for an argument the note does not reproduce (fix 33).
- **Missing from §7.**
  - (1) The Theorem A / Corollary C v2 repairs R2–R7 are "not re-reviewed" (l.110, 209). Every exclusion in Props. AX, AY and AZ-2 depends on them.
  - (2) The standard topological inputs of Theorem 6 were not fetched (l.438).
  - (3) GAP-asserted conjugators in AZ-2 (l.338): mentioned only in §7.1.
  - Conversely, nothing open is described as closed.

### Item 5. Scope and claim discipline

- §0.2 (l.29) is explicit. I found no statement that any case of the Hodge conjecture is proved, that any Weil class is algebraic, or that any configuration is realized.
  - l.451 ("possible at degree …") and l.495 ("not excluded by the counts") refer to counting constraints only and are immediately followed by "OPEN".
  - The rStation 279 family (l.495) is CLAIMED. It should be marked as not a descended source of types (d)–(f) and not checked (fix 48).
- **"No descended source" statements.**
  - Each carries its conditions in Props. AX, AY, AZ-2 and §6 (header l.468).
  - Prop. AX lacks a software-correctness condition, which Prop. AY has as (C5′) (fix 27).
- **Theorem 6.**
  - The abstract (l.9) states Theorem 6 as "we prove that …" without (H2) or the CLAIMED identification (fix 2).
  - §5.7 (l.453) labels the 7-part conclusion "PROVED, Theorem 6" without CONDITIONAL (fix 42).
- **(H2).** It is part of the definition of a source (l.66) but is "assumed" separately in §5 (l.356), §5.6 (l.436) and §7 (l.499). The relation should be stated once (fix 45).
- **"Verified (working level)"** (l.25) is applied to Theorem 6. Lemma 2's step 3 is paper-only and the topology is unfetched, so an exact reimplementation cannot have verified those parts. The label should say that it covers the computational inputs (fix 4).

---

## Part 4. Numbered fix list

Severity: **cosmetic** = wording and labels; **clarity** = a reader could misread scope, status or meaning; **mathematical** = a proof step as written is incomplete or incorrect.

| # | line | current text (short quote) | proposed text | severity |
|---|---|---|---|---|
| 1 | 3 | "Internal files are cited by repository path." | "Working note (not refereed). It consolidates internal reports listed in Appendix A (labels AX-1 … AZ-2); their verdicts are quoted as reported and were not re-checked for this note." Move paths to Appendix A. | clarity |
| 2 | 9 | "Independently of the component counts, we prove that the polarization discriminant δ_K …" | "Assuming (H2) (V realized over K) and the CLAIMED identification of the configuration with a Table-1 configuration of rStation 115 Theorem 3, we prove that …" | clarity |
| 3 | 9 | "(blind-reviewed VALID … in Phase AZ: …)" / "(Phase AZ; unreviewed, single implementation)" | "(internally reviewed and independently reimplemented; not refereed)" / "(not yet reviewed; single implementation)". Split the abstract into three paragraphs and add one sentence on what remains open (divisor cases, [5], six (d) counts, (e)(II) review). | cosmetic |
| 4 | 25 | "Theorem 6 together with Propositions 3 and 5" | "… Theorem 6 together with Propositions 3 and 5 (the verification covers the computational inputs and the proofs of Props. 3, 5; Lemma 2 step 3 is checked on paper only and the standard topological inputs are not fetched)" | clarity |
| 5 | 17 | "**PROVED**: argued in this note (or in the cited project note, reproduced here)" | add a label "**PROVED-ELSEWHERE**: argued in a cited internal report, summarized but not reproduced here", and use it for Theorem A (l.110), Theorem 4.11 / Prop. AZ-2 (l.342, 346) and the Q4.2–Q4.3 items (l.495) | clarity |
| 6 | 48, 553 | "the v2 attribution is in `rStationAKInputs`" / "see also [rStationAKInputs]" | add a §10 entry for this key, or delete the phrase | cosmetic |
| 7 | 50 | "It contains an **unproved** inert-prime screen" | "According to AX-2's reading (Severn's record was not consulted for this note), it states an inert-prime screen without proof" (also at l.453 "Severn's unproved prediction") | clarity |
| 8 | 55 | "Thm 1.1 and Thm 1.4 (uniform proofs, for Weyl groups, of LR16 Cor. 1.4 and of …)" | "Thm 1.1 (a uniform proof, for all finite Coxeter groups, of LR16 Cor. 1.4) and Thm 1.4 (a uniform proof, for Weyl groups, of 'pqC ⇒ Hurwitz-transitive')" | cosmetic |
| 9 | 55, 342, 346, 557 | "[BGRW17] … Thm 1.1 … Thm 1.2 and Cor. 1.3" | add "(numbering of arXiv:1512.04764v1; check against JGT 20(1) (2017) 103–131)" | cosmetic |
| 10 | 231 | "DL24 reports a uniform proof [WY23], not fetched." | "WY23 Thm 1.1 gives a uniform proof (fetched; §0.5)." (the current text contradicts l.55) | clarity |
| 11 | 65 (and 104) | first use of H¹_par without definition | in §1.5 add: "H¹_par(P¹∖D, 𝕃) := Im(H¹_c → H¹) = {cocycles c with c(γ_i) ∈ (1 − g_i)L}/coboundaries; in genus 0, under (b) of Prop. 3, dim = Σ rk(1−g_i) − 2u" | clarity |
| 12 | 64, 110, 116, 134, 162, 247, 274, 451 | "branched at N points"; "for N = 12 and N = 11"; "every B_N-orbit"; "B_N-equivariant"; "(N = 12, resp. 11)"; "N_B" | write N_B for B (and say N_B = N); replace B_N by B_{N′} and N by N′ at l.110, 116, 162, 247, 274; in L3 (l.134) say "for any product-one tuple of length n"; rename the lengths at l.231 and l.383 (e.g. r) | clarity |
| 13 | 160–166 | "Let K = O₂(G″), of order 128" | "Let Q := O₂(G″) …" (and replace "K-conjugation", "⟨Γ′, K⟩" in D4); also rename the core "K", "K₀", "K₁", "K′" at l.141, 149–152 to 𝒦, 𝒦₀, … (K is the field Q(√−2)) | clarity |
| 14 | 163 | "cores of c reflection images (c = 6 for (I) and for (II) with c of size 30 …)" | "cores of κ reflection images (κ = 6 for (I) and for (II) with c of size 30, …; κ = 4 …; κ = 5 …)" | clarity |
| 15 | 83, 114, 163 | "τ = φ/√2"; "x² − τx + 1"; "τ₀" | rename the element of M to θ := φ/√2 and the base reflection to t̄₀; keep τ for the trace | cosmetic |
| 16 | 83, 108 | "H = [[1,1],[1,−1]]"; "let M = ρ_T^A(γ)" | rename the Hadamard matrix (e.g. Had) and the monodromy matrix (e.g. Mon_γ) to avoid clashes with the subgroup H and the group M | cosmetic |
| 17 | 326 | "the triples (P₀, c) over one anchor pair P₀" | "… over one anchor pair Π₀" (P₀ is the polynomial of §1.6) | cosmetic |
| 18 | 328 | "ℓ(x_c) distribution" | "ℓ(y_c) distribution" | cosmetic |
| 19 | 267–268 | "H′_v = ⟨w, u₀, W_x⟩ if x_v is pqC and ⟨w, u₀⟩ otherwise" | "H′_v = ⟨w_v, u₀, W_{x_v}⟩ if x_v is pqC and ⟨w_v, u₀⟩ otherwise"; likewise "⟨w_v, u₀, Bad(v)⟩" in (C) | cosmetic |
| 20 | 226, 230 | "generates the parabolic W_g"; "t ⩽_T g iff t ∈ W_g" | define "W_g := the parabolic closure of g, i.e. the pointwise stabilizer of V^g (DL24 §2.1); u ⩽_T v iff ℓ_T(u) + ℓ_T(u⁻¹v) = ℓ_T(v); ℓ = ℓ_T = ℓ_red" | clarity |
| 21 | 140–143, 158, 163 | "pair-free tuples … Inn-classes"; "cores"; "restricted moves"; "exchange lemma" | define: "a k-tuple of reflections is *pair-free* if no tuple in its B_k-orbit has two equal adjacent entries; PF_k is the set of pair-free k-tuples, counted up to simultaneous G″-conjugation ('Inn-classes'); a *core* is …; *restricted moves* are …" | clarity |
| 22 | 100 | "a twisted point"; "9 twisted and 103 untwisted (d) multisets" | define "twisted: some special point has local monodromy outside the coset G₃₁ (i.e. in ζ₈G₃₁)" | cosmetic |
| 23 | 124, 175, 294 | "T_A^{o_A}"; "[L, L, R¹⁰]"; "T_[1,4]^4" | define "T_[a,b] = full twist of the consecutive block of positions a..b"; "R¹⁰ = ten reflection points" | cosmetic |
| 24 | 133 | "Consequence L2′: in T = (X, Y) with product 1, X may be replaced by gXg⁻¹" | "… in T = (X, Y) with X and Y each of product 1, …" | clarity |
| 25 | 188, 247, 265, 274, 342, 360–447 | "Corollary 3.3" (§3.3) vs "Lemma 3.2", "Lemma 3.4", "Theorem 3.5" (§4), "Theorem 4.11" (§4.10); "Theorem 4", "Proposition 5", "Theorem 6" (§5) | renumber by section: Lemma 4.4, Lemma 4.6, Theorem 4.7, Theorem 4.10; Prop. 5.1, Lemma 5.2, Prop. 5.3, Theorem 5.4, Prop. 5.5, Theorem 5.6, Prop. 5.7; update l.9, 25, 37–41, 468–486, §§7–8; give an old→new concordance in Appendix A for readers of the internal reports | clarity |
| 26 | 447, 453, 495 | "assume (C1) V_K has a G-stable … lattice …, and (C2) that lattice has no G-invariants mod q"; "under (C1)–(C2)"; "condition (C2) of Proposition 5′ … condition (C1) reduces to …" | rename to (Λ1), (Λ2) (or similar) at all three places, since (C1)–(C3) already denote the conditions of Prop. AX (l.208–210) and (C3′)–(C5′) those of Prop. AY (l.317) | clarity |
| 27 | 198, 210 | "CONDITIONAL on (C1)–(C3)" | add "(C4) correctness of the exact computations quoted in §§3.2–3.4 (python-flint 0.6.0, GAP 4.14.0)", parallel to (C5′) of Prop. AY | clarity |
| 28 | 218 | "All statements of this section come from AY-3" | "§§4.1–4.9 come from AY-3 …; §4.10 comes from AZ-2." | cosmetic |
| 29 | 286 | "the note's splits for the isomorphic problems III-C and III-D differ" | "AY-3's splits for the problems III-C and III-D (which are isomorphic via [state the automorphism, e.g. ζ₈ˢw ↦ ζ₈ˢ(−1)ˢw, if that is the intended one]) differ"; or drop "isomorphic" | clarity |
| 30 | 294–303 | "author's tuple, withheld from AZ-1 (consistent, 0.80); component certified independently by AZ-1" (ten times) | replace by "†" and one footnote | cosmetic |
| 31 | 336–340 | "elliptic quasi-Coxeter", "D-stuck", "giant parts", "Active pair classes", "OKP", "(pair, hyp, gen, gen6, cmove, D)", "P2–P7" | define each, or replace by prose. Note that "c is good if y_c is pqC" (ℓ(y_c) ∈ {4, 6, 8}, and pqC with ℓ = 8 is quasi-Coxeter); rename to "good vertex" to distinguish from good pair classes (§4.4); add one line on why every reduced T′-factorization generates W′ (DL24 Prop. 6 in W′, y elliptic) | clarity |
| 32 | 338 | "Three rounds clear all of them" | "A finite number of rounds (three in AZ-2's [synchronous/sequential] procedure) clears all of them; only termination is used" | cosmetic |
| 33 | 342, 346 | "**Theorem 4.11** (AZ-2 Theorem 2.9; PROVED from …"; "**Proposition AZ-2** (PROVED; …" | "(AZ-2 Theorem 2.9; PROVED-ELSEWHERE in AZ-2, proof summarized, not reproduced; unreviewed, single implementation)" | clarity |
| 34 | 230, 342 | "DL24 Lemma 2 (Carter)"; "Carter's Lemma 3 (via DL24)" | add [Car72] R. W. Carter, *Conjugacy classes in the Weyl group*, Compositio Math. 25 (1972) 1–59, to §10; say "Car72 Lemma 2 (reflection length = codim V^g)" and "Car72 Lemma 3 (a product of reflections is reduced iff the roots are linearly independent; via DL24 Prop. 7)" | clarity |
| 35 | 346 | "its Cor. 1.3 also uses a theorem of Dyer (not fetched)" | cite [Dye90] M. J. Dyer, *Reflection subgroups of Coxeter systems*, J. Algebra 135 (1990) 57–73, Thm 3.3 (as cited in BGRW17 v1 before Cor. 1.3); not fetched | clarity |
| 36 | 559 | "[Weg17] P. Wegener, Prop. 2.4.11 …; no BIBLIOGRAPHY.bib key." | "[Weg17] P. Wegener, *Hurwitz action in Coxeter groups and elliptic Weyl groups*, PhD thesis, Universität Bielefeld, 2017 (as cited in DL24); not fetched." | cosmetic |
| 37 | 373 | "invariant sesquilinear forms on V_F form a 1-dimensional space, so it equals h_V ⊗ F" | "… so it is a scalar multiple of h_V ⊗ F; both restrict to h_V\|_{U′_F} on the summand U′_F, so the scalar is 1" | clarity |
| 38 | 394 | "a class of H¹_par(k^u) pairing to zero with H¹_par lifts to H¹_c and pairs to zero with all of H¹(L^∨), hence vanishes" | "Let a ∈ H¹_par(L) be the image of ã ∈ H¹_c(L), with a ⟂ H¹_par(L^∨) = Im(H¹_c(L^∨) → H¹(L^∨)). Under the perfect pairings H¹_c(L) × H¹(L^∨) → k and H¹(L) × H¹_c(L^∨) → k, the maps H¹_c(L) → H¹(L) and H¹_c(L^∨) → H¹(L^∨) are adjoint, so ã lies in the annihilator of Im(H¹_c(L^∨) → H¹(L^∨)), which is ker(H¹_c(L) → H¹(L)); hence a = 0." | mathematical |
| 39 | 391 | "every Q_i(1 − g_i)E^u" | "every Q_i(1 − g_i)E^u (E ∈ {k, F})" | cosmetic |
| 40 | 405–410 | "Odd places not above p ≡ 7 mod 8" / "Places 𝔭 above ℓ ≡ 7 mod 8" / "(b): a vector v fixed by … satisfies H₀(a, v) = 0" | use ℓ throughout; add "since ℓ is odd and H₀(a,a) ∈ {1, 2}, s_a v = v − (2/H₀(a,a))·H₀(a,v)·a with 2/H₀(a,a) a unit" | clarity |
| 41 | 365 | "Primes p ≢ 7 mod 8 have trivial image: …" | begin with "Since F = F⁺(√−1), x ∈ F⁺^× is a norm iff (x, −1)_w = 1 at every place w (Hasse; F/F⁺ cyclic)." and say that the "if" direction of (1) is multiplicativity and the "only if" direction is the local symbol | clarity |
| 42 | 453 | "the 7-part is split regardless (PROVED, Theorem 6); a prime q ≡ 5 mod 8 needs q \| \|G\| (PROVED, Proposition 5)" | "… (PROVED under the conditions of §5.6, Theorem 6); … (Proposition 5, which assumes V realized over K)" | clarity |
| 43 | 47 | "§2.4 (the count N_B ≤ b + N′/2)" | "§2.4 (the count N_B ≤ b + N′/2, b the number of branch points of B′ → B; §5.7)" | cosmetic |
| 44 | 451 | "With N_B ≥ 11 from (H3) on B = P¹" | add "(the parameter space has dimension N_B − 3 ≥ 8)", and add that Riemann–Hurwitz gives b ≤ 2n − q, which yields the stated minimal degrees | cosmetic |
| 45 | 66, 356, 436, 499 | "(H2) … realized over K" (definition) vs "(H2) (V realized over K) **assumed**" | state once in §1.1: "A descended source satisfies (H2) including realizability over K by definition; we do not use rStation 75's (CLAIMED) assertion that realizability is automatic." Then shorten the later "assumed" remarks accordingly | clarity |
| 46 | 494–499 | §7 list | add: "(7) Theorem A / Corollary C v2: repairs R2–R7 not re-reviewed; every exclusion in Props. AX, AY, AZ-2 depends on them"; "(8) the three exact counts of Corollary 3.3 rest on one referee's computation (not independently reviewed)"; "(9) the standard topological inputs of Theorem 6 (Poincaré duality with local coefficients, Shapiro/transfer for cup products, Hodge–Riemann) were not fetched" | clarity |
| 47 | 495 | "Proved: the U-lattices … (COMPUTED, `ay3-…` P5); … (PROVED, AY-3 §7 Q4.2); … (PROVED reduction, Q4.3)" | "Reported (not reproduced here; review status: …): …"; remove the Q-numbers; say which computation covers (d) | clarity |
| 48 | 495 | "rStation 279 v1 (CLAIMED) gives a 2-parameter Q(√−2) family with δ = [5] using 2.S₅⁺" | add rStation 279 v1 to §0.4 and §10 (title, URL, version, sha256 of the copy read), define 2.S₅⁺, and add "(not a descended source of type (d)–(f); not checked here)" | clarity |
| 49 | 29, 47–48, 56, 71, 106–118, 158, 218, 324, 451, 459, 521–547, 561 | `/tmp/ax-src/r115v1.md`, `research/…` paths, `~/opt/gap-4.14.0/gap`, BIBLIOGRAPHY.bib keys, "Phase AX/AY/AZ", "R1/R10", "O32", "out line" | move all of these to an appendix "Provenance" (label → internal report; manifest → supplementary file); in the text cite as [AX-1 §4.2] etc.; delete phase names | cosmetic |
| 50 | 473–480 | "verified" with certificates column "2, all B2" etc. | add a footnote: "certificates column: the AY-1 covering set (single referee); AX-1's 279-tuple set is also certified (§3.4)" | cosmetic |
| 51 | 124 | "B1 'holds' when exactly one … exceeds 2, 'n/a' when both do" | add "(the case that neither exceeds 2 cannot occur: all roots of P₀·σ(P₀) ∈ Z[x] would lie on the unit circle, hence be roots of unity (Kronecker))" | cosmetic |
| 52 | 274 vs 286 | "l. 146–255" vs "l. 146–248" | use one range, or explain the difference | cosmetic |
| 53 | 106–118 (and §0) | "Theorem A (`at2` §2.3; PROVED in `an1-criterion-v2.md`; …)" | add to §0 a third input class "Unpublished internal inputs (not reproduced): Theorem A v2, Corollary C, tests B1, B2; review status …" | clarity |
| 54 | 130, 237 | "### 3.1 General braid lemmas (PROVED; …)"; "### 4.3 Braid lemmas for (e) (PROVED; …)" | add "(standard facts on the Hurwitz action, cf. DL24 §2.2; proofs included for completeness)" | cosmetic |

**Counts by severity:** mathematical 1 (fix 38); clarity 30 (fixes 1, 2, 4, 5, 7, 10–14, 20, 21, 24–27, 29, 31, 33–35, 37, 40–42, 45–48, 53); cosmetic 23 (fixes 3, 6, 8, 9, 15–19, 22, 23, 28, 30, 32, 36, 39, 43, 44, 49–52, 54). Total 54.

---

## Part 5. Overall verdict

**Overall: GAP (repairable). Confidence 0.80.**

**Mathematics.**
- I found **no FALSE statement**.
- Everything checkable from the packet is internally consistent and, where re-derivable, correct:
  - Prop. 1, Theorem 4, Props. 3 and 5, the Lemma 2 logic, Theorem 6 and Prop. 5′;
  - the braid lemmas L1–L4, the logic of Theorem F and D1–D4, Lemmas 3.2 and 3.4 and Theorem 3.5;
  - the moves m, p, q; the (d) and (f) group and class data; the pair-free inputs of Theorem F and D2; every rank sum, determinant, Chevalley–Weil balance, B1 status and table sum.
- The theorem numbers and statements of DL24, LR16, BGRW17 v1 and WY23 v1 are quoted correctly and used within their hypotheses.
- The four corrections are stated correctly and applied, and no superseded statement survives, except the WY23 "not fetched" remark (l.231), which is a different, AY-3-era remnant.
- The one mathematical repair is the wording of Prop. 3 step 5 (fix 38); the statement itself is standard and true.

**Why GAP.** The note is not yet circulable as a standalone document:
- status labels exceed the in-note evidence in a few places (Theorem 4.11 / Prop. AZ-2 "PROVED" with the proof not reproduced; §7 item 2; "verified" for Theorem 6; "PROVED, Theorem 6" in §5.7);
- the abstract omits Theorem 6's conditions;
- §7 omits three dependencies (Theorem A repairs not re-reviewed; single-referee Corollary 3.3; unfetched topology);
- references are missing (rStation 279, Carter, Dyer, `rStationAKInputs`, full [Weg17]);
- labels and symbols clash (section-incompatible numbering; (C1)/(C2) reused; K, τ, c, N, P₀, x/y overloaded);
- internal jargon and file paths are pervasive.

All of this is repairable without new mathematics.

**Exact conditions under which the note's main statements hold** (as far as this review can determine):
1. **Component statements: Theorem F, the D1–D4 covering, Corollary 3.3, Theorem 3.5, Theorem 4.11.**
   - (a) The quoted COMPUTED inputs are correct. These are not checkable from the packet, apart from the parts reproduced here (PF₂–PF₅ for (f); base PF₂–PF₆; (d) and (f) class data). They are:
     - core classes and the exchange lemma for (f);
     - base core class, fibre representatives and the covering sets for (d);
     - pair-class enumeration, good-class connectivity and escape certification for (e);
     - P2–P7 for (e)(II).
   - (b) The cited published results, as stated: DL24 Lemma 2, Lemma 4, Prop. 6 (including the unfetched [Weg17]) and Prop. 8; LR16 Cor. 1.4; BGRW17 v1 Thm 1.1, Thm 1.2, Cor. 1.3 (including the unfetched [Dye90]). Their E₈ cases are computer-assisted, with uniform proofs of LR16 Cor. 1.4 and of "pqC ⇒ transitive" in WY23.
   - (c) For (e)(II), additionally: the AZ-2 arguments (Lemmas 2.4–2.7, the §2.6 rules, GAP-asserted conjugators), which are not reproduced and are unreviewed.
   - (d) Corollary 3.3's exact counts rest on a single referee's computation.
2. **Exclusions: Props. AX, AY, AZ-2.** All of 1, plus:
   - (e) rStation 115 v1 Theorem 3 and the rStation 75 v2 source framework (H1)–(H3), both CLAIMED;
   - (f) Theorem A and Corollary C in their repaired v2 form (unpublished internal results; repairs R2–R7 not re-reviewed), test B2, and test B1 within its corrected scope;
   - (g) the certificate computations (stabilizer braids, monodromy on H¹_par, P₀, the factorization of 𝒩), and software correctness (python-flint 0.6.0, GAP 4.14.0);
   - (h) for N′ = 12 ((d)(I), (e)(I)), only *maximal* (9-dimensional) sources are excluded; the 8-dimensional divisor case is open.
3. **Theorem 6** (with Props. 1, 3, 5, Lemma 2, Theorem 4).
   - (i) Genus-0 data: B = P¹, B′ = C/H ≅ P¹, N′ branch points.
   - (j) (H2), including V absolutely irreducible with Q(χ_V) = K and realized over K.
   - (k) The configuration is a Table-1 configuration of rStation 115 Theorem 3 (CLAIMED). For (e), the property that special local orders divide 24 is used; it is verified here from the Table-1 spectra.
   - (l) Standard, unfetched topology: Poincaré duality with local coefficients over a field (with fix 38), Shapiro/transfer compatibility of cup products, and the Hodge–Riemann signatures. The input to the latter, Chevalley–Weil balance for every Galois conjugate, is verified here.
   - (m) The Hasse norm theorem for F/F⁺ and Brauer reduction for q ∤ |G| (standard).
4. **Prop. 5′ and the §5.7 counts.**
   - (n) Its lattice conditions (C1), (C2) of l.447, which are open for the unknown (G, H).
   - (o) rStation 75 Lemma 7.1, as quoted in rStation 115 §2.4 (CLAIMED), for N_B ≤ b + N′/2.
   - Whether any cover B′ → B of the minimal degrees carries (d)/(e) data is OPEN, as the note says.

Under 1–4, the note's main statements follow by the arguments given in the note, as far as those arguments are reproduced there. None of them concerns the algebraicity of any Weil class.
