# BA-1 blind review: Hurwitz components of (e)(II)+3780 and (e)(II)+2240 for W(E8)·μ8, with an independent exact reimplementation

Referee task BA-1 (Phase BA), 2026-12-23. Subject: `az2-note.md` of packet 1. Verdict scale: VALID / GAP (repairable or not) / FALSE, confidences in [0,1]. Nothing in this review is, or may be read as, a proof of the Hodge conjecture; the object of study is a Hurwitz-orbit count and a monodromy certificate, and the only consequence discussed is the conditional exclusion statement of Proposition AZ-2.

---

## 1. Packet identity and isolation statement

- `00-README.md` sha256 = `653409f8167c63a32209495b19782f6db52670d31dff94738746407493da3687` (47 lines).
- Read: all six files of `/tmp/ba-packets/packet1/` (`00-README.md`, `az2-note.md`, `r115-excerpt.md`, `theoremA-propAM.md`, `dl24-lr16-statements.md`, `supplementary-statements.md`) and my own scratch folder `/tmp/ba-BA1/`. Nothing else under `/tmp/` was opened.
- Repository: nothing under `/Users/shizuku/Desktop/HoDeLab/` was opened, listed, grepped or globbed. The only repository paths touched are the three output files of this task, written (not read): `research/experiments/ba1-az2-reimpl.py`, `research/experiments/ba1-az2-reimpl.out`, `research/reviews/ba1-e2-components-blind.md`. My own output files were read back only to hash them (`shasum`, `wc -l`), to `cmp` them and to look up `.out` line numbers for this review. Commands were run with the repository root as working directory only because the README prescribes that invocation; the script reads no repository file. Development experiments (an interactive Python session, GAP test scripts and five development runs) read and wrote only `/tmp/ba-BA1/`. No git command of any kind was run. No sub-agents.
- Web (all retrieved 2026-12-23 03:28 UTC with `curl` into `/tmp/ba-BA1/papers/`; sha256 of the bytes received):
  - BGRW17, https://arxiv.org/pdf/1512.04764v1 — `6c4dc4cd8b2a9aec474136a1b65bff3ef5a68a83f0c3665a758ebd7c66934b05`
  - LR16, https://arxiv.org/pdf/1603.05969v2 — `a95dba74693389e8661684e6daadbf25ca323d6eb679f91563e924908c51a2a0`
  - DL24, https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i1p27/pdf — `5c971d745fdbd5a053f832dfeb36c78b36809bfb8d0e293f3c1037a6cf3b0ef8`
  - WY23, https://arxiv.org/pdf/2110.14581v1 — `f3498b59739f954f757e63f5aa37eaed18824f56a7e5845b2a485ef8594f9626`

  All four hashes coincide with the hashes stated in the packet (`dl24-lr16-statements.md`, `supplementary-statements.md`, note §8 lines 244–248). I compared the quoted statements BGRW17 Thm 1.1, Thm 1.2, Cor 1.3 (pp. 2–3) and DL24 Def. 5, Prop. 6, Prop. 7 (proof), Prop. 8, Cor. 9 (pp. 6–7) with the PDF text: they agree with the packet's quotations. Nothing from rstation.ai, zenodo.org, hexagonmath.org or github.com/openai was fetched, and nothing about this project.

---

## 2. Reimplementation manifest

**Files.**

| file | sha256 | lines |
|---|---|---|
| `research/experiments/ba1-az2-reimpl.py` | `3a379ba68d4a36a784fc1a51dd3fecda7a7036497921e49a6879ab2a112967f4` | 1872 |
| `research/experiments/ba1-az2-reimpl.out` | `c9ad14a17ecad25c1bd43366acfc7dff93b1bf3f078fe0031fcb5b2989879d39` | 261 |

**Command** (from the repository root): `python3 research/experiments/ba1-az2-reimpl.py > research/experiments/ba1-az2-reimpl.out`. Environment: Python 3.9.6, numpy 2.0.2, python-flint 0.6.0, GAP 4.14.0 (`~/opt/gap-4.14.0/gap`); GAP is called three times (class list + centralizer of u₀; conjugators for 3780; conjugators for 2240) through temporary files under `/tmp/ba-BA1/gap-*` that are deleted after reading; no path or time is printed to stdout. Section P6 forks 6 worker processes (main + 6 = 7 processes; GAP never runs at the same time).

**Runs.**

| run | PYTHONHASHSEED | stdout | wall time | CPU (user) | result |
|---|---|---|---|---|---|
| 1 | unset (randomized per process) | the repository `.out` | 10 min 43.8 s | 37 min 3 s | exit 0, last line `ALL ASSERTIONS PASSED` |
| 2 | 987654321 | `/tmp/ba-BA1/runs/final2.out` | 10 min 42.9 s | 36 min 35 s | exit 0, last line `ALL ASSERTIONS PASSED` |
| 3 | 1 (resource accounting with `/usr/bin/time -l`) | `/tmp/ba-BA1/runs/final3.out` | 10 min 29.3 s | 36 min 12 s | exit 0, last line `ALL ASSERTIONS PASSED` |

`cmp` of run 1 and run 2: identical (same sha256 `c9ad14a1…79d39`). Run 3 is also byte-identical to run 1.  Peak memory: main process maximum resident set size 2.11 GB (`/usr/bin/time -l`: 2 112 798 720 bytes; peak memory footprint 2 013 349 808 bytes); the sum of the resident set sizes of all 8 processes of the run (time, main, 6 workers), sampled every 15 s with `ps`, peaked at 3.10 GB (an over-estimate, shared copy-on-write pages are counted once per worker) — well under the 12 GB limit. Timings were written to stderr only (`[  t s] …` lines). The `.out` also equals byte-for-byte the output of the last development run (same script except for the module docstring).

**What the script computes, and where it is independent of the note.**

- P0–P1: W(E8) as permutations of the 240 roots in doubled coordinates (my own root order, own keys = images of the simple roots), class list from GAP, but classes identified only by my own invariant (traces of g, …, g⁸ on V and number of fixed roots), numbered canonically by (size, invariant); ℓ and pqC computed in Python. Class data of the configurations, G″, pseudo-reflections.
- P2: own anchor u₀ (a signed permutation, not the note's "seed 101"), BFS enumeration of C8 with transporters, C_W(u₀) from GAP (verified), own canonical pair-class representatives (minimal key), Burnside cross-check, transitivity, x′-classes.
- Braid toolkit: literal Hurwitz action on G″-tuples (elements stored as (s, w)), all closed formulas asserted against explicit braid words.
- P3: for each of the 54 x′-classes, in the frame of my own representative (the first transitive pair class of that class), the least fixpoint of the note's rules (i)–(iv) with my own stuck-subgroup search (A4), cross-checked by a naive search; structure of the stuck W′.
- P4–P5: pair graph; stuck triples with GAP conjugators (verified), own-frame recomputation for one pair class per stuck x′-class.
- P6: non-active pair classes in rounds, with my rule set and, as a cross-check, with exactly the note's six rules.
- P8: own Nielsen tuples, H¹_par by my own cocycle code over Q (restriction of scalars) with an explicit Q(ζ8)-structure, Chevalley–Weil numbers, braid γ, P₀, σ(P₀), R, 𝒩, B2, B1.

**Floating-point audit of the script.** All group elements are numpy `uint8` permutation arrays; all other numpy arrays are `int32`/`int64`/`uint64`/`bool` (every `np.array`, `np.zeros`, `np.full`, `np.ones`, `np.eye` is called with integer or boolean data or an explicit integer/bool dtype; every matrix product of numpy arrays is between integer arrays: the Gram matrix of the roots, orthogonality tests against an integer basis of Fix(g), a boolean-to-`int32` product counting non-orthogonal lines, and `np.linalg.matrix_power` / `np.kron` of `int64` matrices). Every `/` in the source acts on `fractions.Fraction` objects (Gaussian elimination, Newton identities for the characteristic polynomial); every other division is `//` on integers. Linear algebra for H¹_par and all polynomial work use `flint.fmpq_mat`, `flint.fmpz_poly` and my own Q(ζ8) arithmetic on 4-tuples of `Fraction`. Absolute values of a + b√2 are compared exactly (sign of a + b√2 decided by comparing a² with 2b²). The only floats in the program are wall-clock times from `time.time()`, written to stderr. Integer ranges: the invariant code is < 17⁸·241 < 2⁶³, keys are 64-bit, all sums of root coordinates are bounded by 240·2.

**GAP-dependence.** GAP supplies (a) |W| (cross-checked with the product of the degrees), (b) the 112 class sizes and representatives — used only through my invariant and canonical numbering; pqC is re-tested on random conjugates (.out L9); the sizes that matter (3 628 800, 3780, 2240) are re-derived by enumeration —, (c) C_W(u₀) (each element verified), (d) conjugators (each verified). The stdout does not depend on GAP's class order or representatives (runs 1–3 are byte-identical while GAP's choices may differ between runs).

---

## 3. Per-item verdict table

Packet line numbers refer to `az2-note.md` (250 lines). ".out Lnn" refers to `research/experiments/ba1-az2-reimpl.out`. Confidences are mine; "conditional" means conditional on the cited literature listed in §5.

| # | item (note) | verdict | conf. | note lines | my evidence |
|---|---|---|---|---|---|
| 1 | G″ = W·μ8: every element ζ8^s·w uniquely, ζ8⁴ = −1 ∈ W, \|G″\| = 4\|W\| | VALID | 0.98 | 34 | .out L8, L13; A1 |
| 2 | reflections of G″ = the 120 reflections of W (deferred to "earlier work" in the note) | GAP (repairable; packet-internal, repaired here: true) | 0.97 | 34 | .out L14; A1 |
| 3 | class data (C8 unique with (x⁴+1)², sizes 3 628 800 ×2, 3780 / 2240, spectra, rank sum 22, det = 1 ⇒ ℓ(y_c) even) — R1 | VALID | 0.97 | 13, 35, 38 | .out L15–L18 |
| 4 | braid toolkit §2.2 (a)–(g), incl. Inn (b) (deferred to earlier work) | VALID for (a), (c)–(g); (b) GAP (repairable; packet-internal, re-proved here) | 0.95 | 67–76 | .out L28–L30; A3 |
| 5 | pair classes: 39 248 C_W(u₀)-orbits, completeness — R3 | VALID | 0.98 | 15, 38, 142 | .out L22–L23 |
| 6 | transitive / non-transitive split 34 064 / 5184, x′-classes 54 / 65 — R3 | VALID | 0.97 | 15, 41, 143 | .out L24–L26 |
| 7 | Lemma 2.3(1) (ℓ(y) ≤ 6: pairs + reduced part; pqC ⇒ one orbit, generates W_y) | VALID (conditional) | 0.93 | 81 | proof check §4.3 |
| 8 | Lemma 2.3(2) (ℓ = 8: orbit = Red_{T′}(y), every t ∈ T′ first entry, qC ⇒ W′ = W) | VALID (conditional) | 0.92 | 82–84 | proof check §4.3 |
| 9 | Lemma 2.4 (equivariance; reduction of the fibre problem to the 54 x′-classes) | VALID | 0.93 | 88, 90–93 | .out L169, L172; §4.2 |
| 10 | generation, B-availability, D-availability for transitive v | VALID | 0.95 | 91–93 | A2 |
| 11 | good vertices; propagation (i)–(iv); least fixpoint, order independence | VALID | 0.95 | 95, 97 | .out L33–L142 |
| 12 | Lemma 2.5 (correctness/completeness of `stuck_R`: hitting set, stability) | VALID (minor imprecision, see F3) | 0.90 | 99–104 | .out L149; A4 |
| 13 | R4: per-x′-class fibre data; one good class; ≤ 1 / ≤ 2 stuck vertices per class; stuck \|T′\| lists; 2240 classes of sizes 4480, 37 800 (13 pair classes) without good vertex | VALID | 0.96 | 16, 152–155 | .out L33–L148 |
| 14 | Lemma 2.6 and R5 (one B₁₁-orbit contains all giants; 34 064 / 34 051 active) | VALID | 0.95 | 17, 108, 156–159 | .out L165–L166 |
| 15 | Lemma 2.7 and R6 (1718 / 3108 stuck triples, all escape; 1628 good + 90 ok / 3108 good) | VALID | 0.95 | 18, 110, 161 | .out L169–L174 |
| 16 | §2.6 escape notions (E1), (E2) | VALID | 0.95 | 114–118 | §4.5 |
| 17 | rule **pair** | VALID | 0.93 | 119 | §4.5 |
| 18 | rule **hyp** | VALID | 0.95 | 120 | §4.5 |
| 19 | rule **gen** | VALID | 0.93 | 121 | §4.5, A2 |
| 20 | rule **gen6** | VALID | 0.92 | 122 | §4.5 |
| 21 | rule **cmove** | VALID | 0.93 | 123 | §4.5 |
| 22 | rule **D** | VALID (conditional) | 0.90 | 124 | §4.5, A4 |
| 23 | round induction / well-foundedness | VALID | 0.92 | 126 | §4.5 |
| 24 | R7: all non-active pair classes enter OKP ("three rounds suffice") | VALID (outcome); round counts are schedule-dependent | 0.94 | 19, 163–176 | .out L176–L200 |
| 25 | Theorem 2.9 for (e)(II)+3780 — R8 | VALID (conditional) | 0.90 | 20, 130–134 | .out L203, L258 |
| 26 | Theorem 2.9 for (e)(II)+2240 — R9 | VALID (conditional) | 0.90 | 21, 130–134 | .out L204, L259 |
| 27 | R2 / P3 statistics over "P₀" | consistent (an x′-class with exactly these statistics exists in each configuration); the comparison with the earlier computation is out of scope | 0.85 | 14, 145–151 | .out L147–L148 |
| 28 | R10 as stated (the author's six tuples 201–203, 301–303, their γ and τ) | not checkable (tuples withheld); B1 column arithmetically consistent with the printed τ | — | 22, 195–202 | §4.7 |
| 29 | existence of Theorem A certificates in each configuration (B2 over Q(ζ8); B1 in corrected scope) | VALID (re-derived with my own tuples) | 0.92 | 22, 191–204 | .out L206–L255 |
| 30 | B1 scope (τ ∈ Q(√2) ⊂ R ⇒ σ(τ) real; exact decision) | VALID | 0.96 | 193 | .out L217, L226, L253 |
| 31 | "Uncertified components: none" | VALID (conditional on #25, #26, #29) | 0.88 | 25 | — |
| 32 | Proposition AZ-2 with (C1)–(C5) | GAP (repairable): two conditions missing (F4, F5); with them VALID as a conditional statement | 0.85 | 23, 213–222 | §4.8 |
| 33 | development observations / HEURISTIC on the stuck W′ (labelled UNVERIFIED in the note) | VALID for 3780 (c commutes with x′; stuck W′ = D6+2A1 resp. D4+4A1, 2A3+2A1 consist of reflections commuting with c); for 2240 the stuck W′ (E6+A2, A5+A2+A1) do **not** lie in the centralizer of c — the note makes no claim there | 0.95 | 152 | .out L150–L162 |

No item is FALSE. None of the gaps found affects the conclusions: they are presentational or packet-internal and are repaired in §4 — F1 (reflections of G″ deferred to earlier work, §4.1), F2 (Inn lemma deferred to earlier work, §4.1), F3 (the closure-in-S filter of Lemma 2.5 not stated, §4.3), F4 (period map through the 8-dimensional Hurwitz space used silently, §4.8), F5 (Galois twists of U not discussed, §4.8).

---

## 4. Detailed findings

### 4.1 Setting (§1; item 1 of the README)

- **G″.** −1 is the product of the reflections of a D8 frame (.out L8), so ζ8⁴ = −1 ∈ W; μ8 ∩ W = {±1}; |G″| = 4|W| = 2 786 918 400 (.out L13). The note's description (line 34) is correct.
- **Reflections of G″ (F1).** Line 34 says this is "proved in the earlier work, not part of this packet", so within the packet it is an unproved input. It is true: by A1 the pseudo-reflections of G″ are exactly the 120 reflections of W; the script checks the 4 cosets × 112 classes (.out L14). Repaired.
- **Class data (R1, line 13).** |W| = 696 729 600 = 2·8·12·14·18·20·24·30 and the 112 GAP classes (sizes summing to |W|) are separated by my invariant (traces of g, …, g⁸ on V; number of fixed roots) (.out L5–L7). C8 is the *unique* W-class with charpoly (x⁴+1)²; it has size 3 628 800, order 8, ℓ = 8, and is not pqC (.out L15). The base spectrum (0₂, ¼₂, ½₂, ¾₂) of rStation's (e) forces charpoly (x⁴+1)² for the W-part of an L-point in an odd coset, so the identification of [21,1], [21,3] with ζ8·C8, ζ8³·C8 is forced. Spectra of L₁ ∈ ζ8C8 and L₂ ∈ ζ8³C8 (.out L16), K3780 = unique class with spectrum (0₆, ½₂), size 3780, K2240 = unique class with (0₆, ⅓, ⅔), size 2240 (.out L17), rank sum 6+6+2+8 = 22 = 6 + 2·8, det = 1, hence ℓ(y_c) ∈ {0,2,4,6,8} (.out L18). All agree with lines 13, 35, 38 and with the Table 1 row of `r115-excerpt.md`.
- **Braid toolkit (lines 67–76).** I implemented the Hurwitz action literally (σ_i(…,a,b,…) = (…,aba⁻¹,a,…), letters applied left to right) and asserted on 400 random samples: the pair-move formulas m, p, q of (e) against explicit braid words (with an anchoring that is itself verified), "(p,p) passes any entry", the full twist of (g,p,p), the fibre moves (f) and (d) (.out L28–L30). The c-move formulas (g) are the same closed formulas with the third entry c; my implementation uses them only through the same verified routine. Inn (b) is deferred to earlier work in the note (F2, packet-internal); A3 gives the standard proof. Normal position (a) is correct because the 11 entries lie in four distinguishable G″-classes (cosets 1, 3, 0 and the reflection class), and σ_j^{∓1} move an entry left/right unchanged.

### 4.2 Pair classes and the 54-class reduction (§1 line 38, §2.4 Lemma 2.4; README item 2)

- **Counts.** My anchor is u₀ = the signed permutation e₁→e₂→e₃→e₄→−e₁, e₅→…→−e₅ (not the note's "seed 101"). BFS gives |C8| = 3 628 800; GAP's C_W(u₀) has 192 elements, verified to commute with u₀ and to be closed under products, and 192 = |W|/|C8| (.out L22). The C_W(u₀)-orbits (canonical representative = minimal key) number **39 248**; the orbit sizes sum to |C8| and Burnside's count Σ_h |Fix(h)| = 7 535 616 = 192 · 39 248 confirms the orbit number independently (.out L22–L23). ⟨w_v, u₀⟩ is transitive on the 120 lines for **34 064** pair classes in **54** W-classes of x′ = −(w_v u₀)⁻¹ and intransitive for **5184** pair classes in **65** x′-classes (.out L24). Additional fact: the 54 x′-classes of transitive pairs are among the 65 of the intransitive ones (.out L25). R3 (line 15) and P2 (lines 142–143) are confirmed.
- **What Lemma 2.4 transports.** Everything in rules (i)–(iv) is defined from x′ alone: K_s, y_c = c⁻¹x′, ℓ(y_c), pqC-ness of y_c, the fibre moves c ↦ rcr, (cr)c(cr)⁻¹ (which keep L₁, L₂), Red_T(y_c) and the subgroups ⟨b⟩, the sets S(c), the union-find classes and their sizes (so "the giant"), and the edge rule. All are equivariant under conjugation x′ ↦ gx′g⁻¹. Two inputs are *not* transported but are properties of each pair class: B-availability and "good ⇒ one orbit, every reflection in position 4" use transitivity of ⟨w_v, u₀⟩, which holds for every transitive v by definition; D-availability uses nothing about v. Anything that uses w_v or u₀ individually (pair moves TID, c-moves, the escapes of Lemmas 2.6–2.7 and §2.6) is *not* reduced to x′ in the note: it is computed per pair class. So the reduction is legitimate exactly in the scope in which the note uses it.
- **GAP class representatives and conjugators.** The local outcome in the frame of any representative x of an x′-class is intrinsic, hence invariant under C_W(x); its transport by any conjugator g with g x g⁻¹ = x′_v is therefore independent of the conjugator. My implementation does not use GAP representatives at all for the fibre problem (frames = my own first transitive pair class of each x′-class); GAP conjugators enter only in Lemma 2.7 (1610 resp. 1378 conjugators, each verified g a g⁻¹ = b), and for one pair class per stuck x′-class I recomputed the whole fibre analysis in the pair class's own frame and obtained exactly the transported stuck vertices and stuck W′ (.out L169, L172). Verdict: Lemma 2.4 VALID.

### 4.3 Lemma 2.3, good vertices, propagation, Lemma 2.5 (§2.3–§2.4; README item 3)

- **Lemma 2.3(1)** (line 81). For ℓ(y) ≤ 6 < 8, LR16 Cor. 1.4 (= DL24 Lemma 4) applies with k = (8−ℓ)/2 ≥ 1 within the block (Hurwitz moves on positions 4–11 keep positions 1–3). Each entry of the reduced part f can be moved unchanged to the front of f, hence t ≤_T y and t ∈ W_y (DL24 Lemma 2). DL24 Props. 8 and 6 give the last sentence. VALID (conditional).
- **Lemma 2.3(2)** (lines 82–84). ℓ(y) = 8 ⇒ b ∈ Red_T(y), roots independent (Carter Lemma 3 via DL24 Prop. 7 proof), so they are a basis of R⁸. BGRW17 Cor. 1.3 hypotheses: (W,T) dual Coxeter system, b ∈ Red_T(y), W′ = ⟨b⟩ finite — all hold; its conclusion is transitivity on Red_{T′}(y); the Hurwitz orbit of b stays in (T′)⁸ and consists of T′-factorizations of length 8 = ℓ_{T′}(y) (ℓ_{T′} ≥ ℓ_T), so it *equals* Red_{T′}(y). First-entry claim: W′ acts on R⁸ as a finite reflection group with roots spanning R⁸ and V^y = 0, so DL24 Lemma 2 for W′ gives t ≤_{T′} y for all t ∈ T′. I re-derived this argument; it is correct. "W′ = W if y is qC" is BGRW17 Thm 1.2. VALID (conditional). Remark: Cor. 1.3 rests on Thm 1.1 (case-by-case, partly computer-checked) and Dyer; for Weyl groups WY23 Thm 1.4 gives a uniform proof of the transitivity statement (W′ is a Weyl group here).
- **pqC test.** I decide pqC by one greedy reduced factorization (t ∈ W_g at each step) and the test ⟨factors⟩ = W_g; "pqC" is then certified by the definition, and "not pqC" uses DL24 Prop. 6. The outcome is the same on three random conjugates of every class representative (.out L9), so it does not depend on GAP's representatives. There are 30 elliptic classes, 9 of them quasi-Coxeter (.out L7). The note's internal assertion (line 187) that the first 9 fixed-root counts determine (pqC, ℓ) of a class is true (.out L10); I do not use it.
- **Good vertices and rules (i)–(iv)** (lines 95, 97). Sound as stated; rules (ii)–(iv) are monotone in the ok set (S(c) shrinks as ok grows), so the closure is the least fixpoint and independent of the order. My implementation computes this least fixpoint per x′-class (.out L33–L142: per class the ℓ(y_c) distribution, the number of good vertices, the number of good union-find classes — always 1 when there is a good vertex —, the undecided vertices after good/edge/B, the D decisions, the stuck vertices with the sizes |T′| of their stuck W′). The script asserts that every non-ok vertex has ℓ = 8 and is not good.
- **Lemma 2.5** (lines 99–104). The recursion is correct: step 2 is exactly the first-entry argument for (W′, E), step 3 is a valid hitting set (the roots of T′ span E, so not all are ⊥ β), step 4 is valid because g ∈ W′. Minor imprecision (F3): step 3 says "every closure produced … lies in 𝓡(g)"; for 𝓡_S(g) the produced closure must also be checked to lie in S — necessary for the "exactly" of the last line, and presumably done in the code, but not stated. My own search (A4) is a different, top-down algorithm with its own completeness proof; on all 13 stuck vertices it agrees with a naive search without hitting set and without stability pruning (.out L149). VALID.
- **R4 reproduced.** 3780: stuck vertices in exactly 5 x′-classes, one each, with |T′| profiles [14,14,16], [16,16,16], [32], [32], [32]; 2240: 4 classes, two stuck vertices each, profiles [19×6], [39,39], [39,39], [39,39]; for 2240 exactly two x′-classes (sizes 4480 and 37 800, 1 and 12 pair classes) have no good vertex; active pair classes 34 064 resp. 34 051 (.out L143–L146). These are the note's numbers (lines 16, 152–155). The stuck W′ are D6+2A1 (32 lines), D4+4A1 (16), 2A3+2A1 (14) for 3780 and E6+A2 (39), A5+A2+A1 (19) for 2240; in every case c commutes with x′; for 3780 every stuck W′ consists of reflections commuting with c, for 2240 not (.out L150–L162). This confirms the note's UNVERIFIED development remarks and HEURISTIC for the 32-line case (line 152).
- **P3 / R2 statistics** (lines 145–151). There is exactly one x′-class of size 5 443 200 with ℓ-distribution [(4,110),(6,2077),(8,1593)], 3569 good, 185 undecided before D, 184 decided by D and 1 stuck vertex (3780), and exactly one x′-class of size 23 224 320 with [(6,880),(8,1360)], 1980 good, 260 undecided, 0 stuck (2240) (.out L147–L148, L68, L138). So the statistics the note attributes to its anchor P₀ are consistent with my computation; whether they coincide with "the earlier computation" (R2) is out of scope.

### 4.4 Pair graph and stuck triples (§2.5; README item 4)

- **Lemma 2.6** (line 108): correct. Edge construction: σ₃⁻¹ moves r to position 3 (asserted), κ acts on positions 1–3, σ₃⁻¹ moves c₁ = rc₀r back unchanged; the target is good iff y′ is pqC (a class property). My run: active pair classes 34 064 / 34 051, a spanning set of 34 063 / 34 050 merges (= n − 1) and one class of giant parts (.out L165–L166). The anchor of 𝔒 is my own good tuple (pair class 0, see §4.7), not the note's witness 201/301; any good tuple of an active pair class serves.
- **Lemma 2.7** (line 110): correct (t ∈ T′ available in position 4 by Lemma 2.3(2); "ok in its own fibre" means *not a stuck vertex* of the target pair class, which is what I test). Reproduced: 1610 active pair classes with stuck triples and **1718** stuck triples (3780); 1378 and **3108** (2240) (.out L170, L173). Every triple escapes; for 3780, 1628 have an escape into a good target and 90 only into ok targets, all in the x′-class of size 604 800 with 30 pair classes and three D4+4A1 subgroups each — the note's "x′-class 33"; for 2240 all 3108 escape into good targets (.out L170–L174). These agree with line 161.
- **Canonical versus schedule-dependent numbers.** Canonical (and reproduced): 39 248; 34 064 / 5184; 54 / 65; all per-class fibre data of R4 (they are least fixpoints); the stuck vertex sets and W′ lists; 1610 / 1718, 1378 / 3108; 34 064 / 34 051 active; the number of merges n − 1; the split 1628 good / 90 ok-only when "good" means "some (t, κ) gives a good target" (my definition, which reproduces the note's split). Schedule- or choice-dependent: "edges tested 127 526 / 136 607", "rounds 3" (P5; mine 70 032 / 69 946), the move split m 747 / p 500 / q 381 and m 1737 / p 877 / q 494 (mine, as first move found: .out L170, L173), the class indices 29, 33, 36, 41, 44 / 34, 35, 43, 47 / 83, 85 (they depend on the author's invariant sort; mine are 38, 36, 63, 75, 83 / 40, 53, 71, 79 / 10, 13), the pair class numbers 11 396, 30 134, 22, and all round-by-round counts of P7 except the final outcome.

### 4.5 §2.6, the non-active pair classes (README item 5)

Soundness of each rule (lines 114–126), with the generation statements made precise by A2:

- **(E1)** is independent of c: TID[v,κ,r] only involves (w_v, u₀, r). After σ₃⁻¹ the tuple is (L₁, L₂, r, rcr, …); κ on positions 1–3 and σ₃⁻¹ give a normal position with pair class TID[v,κ,r] ∈ OKP, so the tuple is in 𝔒. **(E2)**: the fibre move lands in F_v(c′) ⊂ 𝔒. A tuple with an escaping entry anywhere in the block escapes, since block entries move left to position 4 unchanged without touching positions 1–3. VALID.
- **pair**: LR16 gives (p,p) in the block; the pair can be conjugated by L₁, L₂ (W-parts w_v, u₀) and c (§2.2(c), conjugation by ζ8^s w acts as w), so p can be replaced by any element of its H_c-orbit, then moved to position 4. VALID.
- **hyp**: the 8 block roots form a basis, so they cannot all be ⊥ β. VALID (my rankY is the stronger "roots of Bad_y(c) do not span R⁸").
- **gen**: if no block entry escapes, all W-parts lie in ⟨w_v,u₀,c,Bad(c)⟩, which is intransitive on lines; by A2(i) the tuple does not generate G″. The note's phrase "W-part would contain W up to ±1" is the statement π(⟨tuple⟩) = W/{±1}; "lines versus roots" is handled correctly because ±1 acts trivially on lines. VALID.
- **gen6**: correct use of Lemma 2.3(1) (entries of f lie in W_y). VALID.
- **cmove**: c-moves act on positions 1–3 only, keep the block and lead to a normal position of another pair class; the note requires an active target, which is in OKP only *after* Lemmas 2.6–2.7 — the order of establishment is respected. VALID.
- **D**: D-availability plus Lemma 2.5 with S = Bad(c); subgroups W′ with ⟨H_c, W′⟩ intransitive cannot occur in a generating tuple because ⟨w_v,u₀,c,b⟩ = ⟨H_c,W′⟩. VALID (conditional on Lemma 2.3(2)).
- **Well-foundedness**: the order is (1) per-x′-class local facts; (2) Lemma 2.6 (all giants in 𝔒); (3) all ok vertices of active pair classes in 𝔒; (4) Lemma 2.7; hence active ⊂ OKP; (5) rounds: inside a pair class, E2 uses only vertices already shown ok, E1 and cmove use OKP from earlier rounds (or earlier in the same round). Every rule is monotone, so the final OKP set is the least fixpoint and does not depend on the schedule. VALID.
- **Computation.** With my own rule set (cmove into OKP, pair, hyp, gen, genY, gen6, rankY; D allowed only after a round without progress, which never happened) all pair classes enter OKP after 3 rounds (3780) and 2 rounds (2240) (.out L177–L185). As a direct check of the note's procedure I re-ran the rounds with *exactly the note's six rules* (cmove only into active pair classes, hyp with a root, no genY/rankY) and the same lazy schedule for D: again all pair classes enter OKP, after 7 resp. 3 rounds, rule D never being triggered (.out L186–L200). So R7 is confirmed, and rule D of §2.6 is not needed for it. The numbers of rounds and the per-round counts depend on the schedule: the note's "three rounds" (lines 165–174) is consistent with an eager use of D; in a development run (not part of the final `.out`; scratch file `/tmp/ba-BA1/runs/dev1.out`, own rules with D used eagerly in every round) the first round gave 4701 fully escaped / 483 remaining / 39 836 remaining (pair, c) for 3780 and 5086 / 111 / 3608 for 2240 — exactly the note's round-1 numbers (lines 166, 171) —, with 3 resp. 2 rounds in total.

### 4.6 Theorem 2.9 (README item 6)

The assembly (lines 130–134) is correct: by A3 and §2.2(a) every T ∈ Ni(𝒞) lies in the orbit of a normal-position tuple with L₂ = ζ8³u₀, L₁ = ζ8w_v; its fibre F_v(c) lies in 𝔒 because v ∈ OKP (active: ok vertices + Lemma 2.7 for the stuck parts; the stuck parts are exactly the W′ with T′ ⊂ S(c) by Lemma 2.5; non-active: §2.6). Hidden assumptions checked: (i) normal position with L₁, L₂ first and c third loses nothing (§4.1); (ii) the non-transitive fibres contain only generating tuples by definition of Ni(𝒞), and only gen, gen6 and D use generation, through A2; (iii) ±1 ∈ W acts trivially on lines and is central, so it affects neither the pair classes nor transitivity; (iv) every move used is a braid (pair moves, c-moves, fibre moves, block braids, pair transport, full twists for Inn), no Inn/Aut quotient is taken. With my independent implementation (own anchor, canonical forms, search algorithm, frames and rule set) the conclusion is reproduced for both configurations (.out L203–L204, L258–L259). Ni(𝒞) ≠ ∅ by my tuples (§4.7). Verdict: VALID for (e)(II)+3780 and for (e)(II)+2240, conditional on the cited literature.

### 4.7 Certificates (§4; README item 7)

- The note's six tuples, γ's and τ's (lines 195–202) are withheld; they cannot be checked here. Internal consistency of the B1 column, decided exactly with τ = a + b√2: 201 (−46 ∓ 24√2: both |·| > 2, n/a), 202 (−2 ∓ 2√2 ≈ −4.83 / 0.83: holds), 203 (−22 ± 12√2: both > 2, n/a), 301 (−10 ± 6√2 ≈ −1.51 / −18.5: holds), 302 (−8 ± 7√2 ≈ 1.90 / −17.9: holds), 303 (−12 ∓ √2: both > 2, n/a) — consistent with line 22.
- **My own tuples** (four, two per configuration; one from a transitive pair class and one from a non-transitive pair class, c chosen with y_c elliptic quasi-Coxeter, block = greedy reduced factorization): product 1, class multiset, generation of G″ (A2(ii)), dim Z¹_par / B¹ / H¹_par = 14 / 8 / 6 over Q(ζ8), Chevalley–Weil (h^{1,0}, h^{0,1}) = (3,3) for all a ∈ (Z/24)^× (.out L207–L209, L220–L222, L234–L236, L243–L245); the exact tuples are printed (.out L219, L233, L242, L255). For each tuple the first B2-certified γ in a fixed order of interval pairs, with γ asserted to fix the tuple and the closed form of the twist asserted against explicit braid words (A6):
  - 3780 / transitive: γ = T_[1,2]^15 T_[2,4]^8, P₀ = x² − (2ζ+4ζ²+2ζ³)x − 1, 𝒩 = (x⁴+8x³+46x²+8x+1)⁴, B2 holds, B1 not in scope (.out L210–L213); with γ = T_[2,4]^8 T_[3,8]^6: τ = −5 + 4√2, σ(τ) = −5 − 4√2, B2 and B1 hold (.out L214–L218).
  - 3780 / non-transitive: γ = T_[2,4]^8 T_[3,8]^6, τ = −12 + 8√2, 𝒩 = (x⁴−16x³+542x²−16x+1)⁴, B2 and B1 hold (.out L223–L232).
  - 2240 / transitive: γ = T_[1,2]^15 T_[2,5]^15, P₀ of degree 4 over Q(ζ8), B2 holds; no B1-applicable γ among the first six B2 certificates (.out L237–L241).
  - 2240 / non-transitive: γ = T_[2,4]^20 T_[3,10]^20, P₀ = x² − 9(ζ+ζ²+ζ³)x − 1, 𝒩 = (x⁴−81x³+484x²−81x+1)⁴, B2 holds (.out L246–L249); with γ = T_[2,6]^24 T_[3,10]^20: τ = −4 + 3√2, B2 and B1 hold (.out L250–L254).
  Since each configuration has one B₁₁-orbit, one certified tuple per configuration suffices for Corollary C. The certificates exist; VALID.
- **Remarks.** (a) The note's description "P₀ = x² − τx + 1 with four root-of-unity eigenvalues besides" (line 193) is specific to its tuples; other γ give P₀ of other shapes (above), which does not matter for B2. (b) The pull-back convention only decides whether the computed matrix is ρ_T(γ) or ρ_T(γ⁻¹); both are images of elements of Stab(T), which is all Theorem A needs.

### 4.8 Proposition AZ-2 (§5; README item 8)

- N′ = 11; dim 𝓜_{0,11} = 8 = m² − 1 for m = 3, so (H3) (period dimension ≥ 8) is the maximal period dimension N′ − 3 *provided the period map factors through the 8-dimensional Hurwitz space of (P¹, 11 points, U)*. The note uses this silently (line 213); it is rStation 115 §6 / its Shapiro step (CLAIMED). (F4, to be added to (C1).)
- With Theorem 2.9 (one B₁₁-orbit) and a certified tuple in it, Corollary C gives the statement of AZ-2 for the datum (W(E8)·μ8, U, 𝒞). (F5) U is fixed in the note as ζ8^s w ↦ ζ8^s·w; rStation's U = U_R ⊗ L allows the faithful characters ζ8 ↦ ζ8^a (a odd). The component count does not depend on U, and for U^τ (τ ∈ Gal(Q(ζ8)/Q)) one has ρ^{U^τ} = τ∘ρ^U (cf. Lemma 4.1 of the Theorem A packet) and P₀(τM) = τP₀(M); since Gal(Q(ζ8)/Q) is abelian, the ratios μ/λ for (U^τ, σ) are the τ-images of those for (U, σ), so (H-a), (H-b) transfer. The note should state this (or restrict AZ-2 to the natural U). Repairable, repaired here.
- Conditions (C1)–(C5) (lines 217–222) are the right ones; nothing about Weil classes, their algebraicity, or the existence of a source is claimed (lines 3, 218, 230). VALID as a conditional statement.

### 4.9 Own arguments used by the reimplementation (A1–A6, referenced above)

**A1 (structure of G″, pseudo-reflections).** −1 is the product of the 8 reflections of a D8 frame, so −1 ∈ W and ζ8⁴ = −1 ∈ W; a scalar matrix in the real group W is ±1, so μ8 ∩ W = {±1} and every g ∈ G″ is ζ8^s·w with unique s ∈ {0,1,2,3}, w ∈ W; |G″| = 4|W|. For g = ζ8^s w, dim ker(g−1) is the multiplicity of ζ8^{−s} as an eigenvalue of w, i.e. the multiplicity of Φ_d in charpoly(w) with d = 1, 8, 4, 8 for s = 0, 1, 2, 3. For s ≠ 0 this is ≤ 2 (d = 8) or ≤ 4 (d = 4), so rank(g−1) ≥ 4; hence the pseudo-reflections of G″ are exactly the 120 reflections of W. The script checks this over the 112 classes and 4 cosets.

**A2 (generation criterion).** π: G″ → W/{±1}, ζ8^s w ↦ w·{±1}, is a homomorphism with kernel μ8 (well defined because ζ8⁴ = −1). Lines {±α} are a W/{±1}-set. (i) If a tuple generates G″, the images of its W-parts generate W/{±1}, which is transitive on the 120 lines; so the group generated by the W-parts is transitive on lines. (ii) Conversely, if a subgroup H ⊂ G″ contains a reflection s_α and the W-parts of its generators generate a group transitive on lines, then H contains every s_{wα} = h s_α h⁻¹, hence W ⊂ H; if moreover H contains an element ζ8^s w with s odd, then ζ8^s ∈ H and H = G″. This is the precise content of the note's phrases "W ⊂ ⟨T⟩; and L₁ has odd s" (line 91) and "W-part would contain W up to ±1" (line 121).

**A3 (Inn lemma, §2.2(b)).** For σ_i(…,a,b,…) = (…,aba⁻¹,a,…) the full twist on positions 1..N−1 conjugates g₁,…,g_{N−1} by P = g₁⋯g_{N−1} = g_N⁻¹ and fixes g_N; since g_N commutes with itself this is simultaneous conjugation of the whole tuple by g_N⁻¹. Hence S = {h : h·O = O} (O a B_N-orbit of product-one tuples) contains the inverse of the last entry of every tuple in O; any entry can be moved unchanged to the last position (σ_j moves entry j right unchanged), so S contains every entry of every tuple of O, and S = G″ when the tuples generate G″. (Used for normal position + anchoring, §2.2(a)–(b).)

**A4 (stuck-subgroup search; my variant of Lemma 2.5).** For a line set S and g ∈ W let 𝓡_S(g) be as in the note (line 99). My search DFS(g, A), started with A = ∅, keeps a reflection-closed line set A and is defined by: ℓ(g) = 0 → record A; g pqC → record closure(A ∪ lines(W_g)) if ⊂ S; otherwise let C = {t ∈ S ∩ W_g : closure(A ∪ {t}) ⊂ S}, replace C by its largest g-stable subset, stop if rank(C) < ℓ(g), choose a root β of W_g minimising the number of t ∈ C with ⟨t,β⟩ ≠ 0, and recurse DFS(t·g, closure(A ∪ {t})) for these t. *Claim:* the recorded sets are exactly {closure(A ∪ T″) : W″ = ⟨f⟩, f ∈ Red_T(g), closure(A ∪ T″) ⊂ S}. *Proof (induction on ℓ(g)).* Soundness: each recorded set is ⟨t₁,…,t_k, f⟩ for a reduced factorization (t₁,…,t_k,f) of the starting element (each t_i ∈ W_{g_i}, so t_i ≤_T g_i by DL24 Lemma 2), and lies in S by the final check. Completeness: let W″ = ⟨f⟩ with closure(A ∪ T″) ⊂ S. If g is pqC then W″ = W_g (DL24 Prop. 6). Otherwise T″ ⊂ S ∩ W_g, each t ∈ T″ passes the closure test, and T″ is g-stable (g ∈ W″), so T″ ⊂ C; the roots of W″ span E = Fix(g)^⊥ (they contain the ℓ(g) independent roots of f, Carter Lemma 3), so some t ∈ T″ has ⟨t,β⟩ ≠ 0; W″ acts faithfully and essentially on E with E^g = 0, so by DL24 Lemma 2 for (W″,E) t ≤_{T″} g, and by BGRW17 Cor. 1.3 the reduced T″-factorization (t, f′) lies in the Hurwitz orbit of f, so ⟨t, f′⟩ = W″ and ⟨f′⟩ ⊂ W″; by induction DFS(tg, closure(A∪{t})) records closure(A ∪ {t} ∪ T(⟨f′⟩)) = closure(A ∪ T″). ∎ The memo on (g, A) only removes repeated identical calls. The script also runs the search **without** the hitting set and **without** the stability pruning (pure branching over C) on every stuck vertex and obtains identical lists.

**A5 (my extra rules for §2.6, own rule set only).** With Bad(c) as in the note: *genY* (ℓ(y_c) = 8): if ⟨H_c, Bad_y(c)⟩ is intransitive on lines, where Bad_y(c) is the largest y_c-stable subset of Bad(c), then F_v(c) ⊂ 𝔒. Proof: a generating tuple of F_v(c) has block b ∈ Red_T(y_c), W′ = ⟨b⟩ ∋ y_c, so T′ is y_c-stable; if T′ ⊂ Bad(c) then T′ ⊂ Bad_y(c) and ⟨w_v,u₀,c,b⟩ ⊂ ⟨H_c, Bad_y(c)⟩ is intransitive, contradicting A2(i); so some t ∈ T′ escapes and is available in position 4 (Lemma 2.3(2)). *rankY* (ℓ = 8): if the roots of Bad_y(c) do not span R⁸, then T′ ⊄ Bad(c) for every block (T′ spans R⁸), so every tuple escapes (no generation needed; this generalises hyp, which asks for a root β ⊥ Bad(c)). *cmove into OKP*: the note's cmove requires an active target; I allow any target already in OKP, which is sound by the definition of OKP. A *lazy* use of rule D (only in a round after a round without progress) changes neither soundness nor the least-fixpoint outcome; in the recorded runs D is never triggered, neither with my rule set nor with the note's (.out L178–L200).

**A6 (cocycle model and the full twist).** H¹_par is computed with U restricted to Q³² (basis ζ^a e_j, e_j the simple-root basis): parabolic cocycles (u₁,…,u₁₁), u_i ∈ Im(g_i − 1), Σ g₁⋯g_{i−1} u_i = 0; coboundaries ((g_i−1)u). For the full twist Δ²_A on an interval A (Hurwitz convention of the note) the induced pull-back is γ_k ↦ γ_A γ_k γ_A⁻¹ (k ∈ A), giving u′_k = (1 − g_A g_k g_A⁻¹)·z_A + g_A u_k with z_A = Σ_{m∈A} (∏_{i∈A,i<m} g_i) u_m; its o-th power has the closed form u′_k = (1 − Λ g_k Λ⁻¹) N z_A + Λ u_k, Λ = g_A^o, N = Σ_{e<o} g_A^e. The script asserts that this closed form equals the cocycle transport along the explicit braid word Δ_A^{2o} (two intervals, random free-group cocycle values) and that Δ_A^{2o} fixes the tuple. The monodromy matrix M of γ = T_A^{o_A} T_B^{o_B} on H¹_par is then exact over Q; a Q(ζ8)-basis of H¹_par is extracted with the ζ-action, P₀ is the gcd over Q(ζ8) of charpoly_{Q(ζ8)}(M) with the non-cyclotomic part of charpoly_Q(M), and N(charpoly_{Q(ζ8)}) = charpoly_Q is asserted. Conventions (pull-back versus push-forward, order of the two twists) only decide whether the computed matrix is ρ_T^U(γ) or ρ_T^U(γ′) for γ′ ∈ {γ⁻¹, T_B^{o_B}T_A^{o_A}, …} ⊂ Stab(T); Theorem A applies to every element of Stab(T), and the certificate is a statement about the computed matrix.

---

## 5. Overall verdicts, conditions, and what is not established

| statement | verdict | confidence |
|---|---|---|
| Lemma 2.3 (both parts, incl. the first-entry claim) | VALID, conditional on LR16 Cor. 1.4, DL24 Lemma 2 / Prop. 6 / Prop. 8, Carter Lemma 3, BGRW17 Thm 1.2 / Cor. 1.3 | 0.92 |
| Lemma 2.4 (reduction of the fibre problem to the 54 x′-classes) | VALID | 0.93 |
| Lemma 2.5 (stuck-subgroup search) | VALID (minor presentational imprecision F3) | 0.90 |
| Lemma 2.6 | VALID | 0.95 |
| Lemma 2.7 | VALID | 0.95 |
| rule pair | VALID | 0.93 |
| rule hyp | VALID | 0.95 |
| rule gen | VALID | 0.93 |
| rule gen6 | VALID | 0.92 |
| rule cmove | VALID | 0.93 |
| rule D | VALID (not needed for the outcome) | 0.90 |
| Theorem 2.9, (e)(II)+3780: Ni(𝒞) is one B₁₁-orbit | VALID, conditional | 0.90 |
| Theorem 2.9, (e)(II)+2240: Ni(𝒞) is one B₁₁-orbit | VALID, conditional | 0.90 |
| Theorem A certificates (existence of a B2-certified tuple in each configuration; B1 in its corrected scope) | VALID (own tuples); the note's specific tuples are not checkable | 0.92 |
| Proposition AZ-2 | as stated GAP (repairable: F4, F5 missing); with F4 and F5 added, VALID as a conditional statement | 0.85 |

**Exact list of conditions** under which the two component statements and AZ-2 hold:
1. (literature, black boxes) LR16 Cor. 1.4 (= DL24 Lemma 4; computer-assisted, uniform proof in WY23 Thm 1.1); DL24 Lemma 2 (Carter's lemma), Prop. 6, Prop. 8; Carter's Lemma 3 (quoted in DL24's proof of Prop. 7); BGRW17 Thm 1.1 (sufficiency case-by-case, partly by computer), Thm 1.2, Cor. 1.3 (with Dyer [Dye90, Thm 3.3], not fetched); standard facts on finite reflection groups and their reflection subgroups.
2. (computation) the correctness of GAP 4.14.0 for the list of 112 conjugacy classes with their sizes (my class identification and the sizes 3 628 800, 3780, 2240 are re-verified by enumeration; the other sizes enter only as labels), for C_W(u₀) (verified) and for the conjugators (verified). My independent implementation reproduces every canonical number that the note states in P2–P7 (the author's script and output are withheld).
3. (inputs of AZ-2) Theorem A v2 and Corollary C as stated in `theoremA-propAM.md`, B1 only with τ ∈ Q(√2); rStation 115 Thm 3 and the source definitions of rStation 75 v2 (CLAIMED, unrefereed) for the relevance of (e)(II); (F4) the factorization of the period map through the 8-dimensional Hurwitz space, so that (H3) means maximal period dimension N′ − 3 = 8; (F5) U the natural representation or a Galois twist of it.

**What is not established** (by the note or by this review):
- Anything about Hodge, Weil or algebraic classes; nothing here is a proof of any case of the Hodge conjecture.
- Whether any configuration of rStation 115 Thm 3, in particular (e)(II), is realized by a family with (H1)–(H3).
- The correctness of rStation 115's classification and of Theorem A v2 (inputs, not reviewed here).
- The cited computer-assisted results themselves (LR16 Cor. 1.4, BGRW17 Thm 1.1) beyond their published statements.
- R2 (agreement with the earlier computation) and the author's specific tuples 201–203, 301–303 with their γ and τ (withheld).
- Hurwitz components of the other configurations ((e)(I), (e)(III), (d), …).
