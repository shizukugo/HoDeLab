# 304a · Phase AD.1 — exact realizability and the full faithful scan

**HEURISTIC — read first.** [AD state](../state/ad-run.md) · previous: [303-final](303-final-phase-ac.md). Stop conditions not triggered: both parts ran far below 4 hours, and **no nonsplit class appeared**.

## AD.1(a) — the 377 unverified $\mathbf Q(\sqrt{-7})$ data

**PROVED — internally checked; exact computation.** None of the 377 is realizable: for each, the exact number of generating tuples with product 1 is 0 (Möbius inversion over the subgroup lattice, `TableOfMarks`/`MoebiusTom`, with the Frobenius count in each subgroup). The formula was checked against brute force on 442 data and is positive on 124 realized data. Command and output: `~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ad1a-unverified.g > research/experiments/gap/ad1a-unverified.out 2> research/experiments/gap/ad1a-unverified.err` (then `gzip -9` of the `.out` and of `ad1a-reduced-1.txt`); last lines `AD1A_VALIDATION realized_sample_checked=124 brute_force_agreements=442` and `AD1A total=377 not_realizable=377 realized=0 realizable_capped=0 new_reduced_keys=0`.

**HEURISTIC — reproduction note.** The rerun of the AC.2 loop agrees with `ac2-search-1.out.gz` except that the 39 PSL(3,2) records carry the conjugate character label (2 instead of 3) with different witnesses. AC.2 is therefore not bit-for-bit reproducible for PSL(3,2); its class verdicts do not depend on the label.

## AD.1(b) — branch points in $\ker\rho$, both fields

**PROVED — reduction (Lemma A).** A branch point whose monodromy lies in $\ker\chi$ is unbranched on $C/\ker\chi$. So allowing such points adds no class beyond those of faithful data on groups of order at most 168, and the full faithful scan with exact realizability is the exact form of AD.1(b). It has no inert-prime or survivor filter.

**PROVED — internally checked; exact computation** (`ad1b-faithful.g`, `ad1b-disc.py`, `ad1b-summary.py`; commands in the headers):

| Field | Groups | Faithful $K$-characters | Weil data | Realizable | Computed directly | By Corollary C | Excluded (Schur index 2) | Nonsplit |
|---|---|---|---|---|---|---|---|---|
| $\mathbf Q(\sqrt{-7})$ | 203 | 8 | 3 767 | 173 | 129 (all split) | 0 | 44 | **0** |
| $\mathbf Q(\sqrt{-2})$ | 3 727 | 20 | 127 043 | 1 596 | 113 (all split) | 1 397 (328 also computed, all split) | 86 | **0** |

**PROVED — new: Corollary C** ([note](../notes/splitness-note.md) §3). If the Schur index is 1, some $S$ has $\dim\rho^S=1$, and every prime of $c_K|G|$ is a norm from $K$, the Weil sixfold is split on every component. This decides all $\mathbf Q(\sqrt{-2})$ characters of order 64, 96 and 128. No direct computation contradicted it.

**PROVED — new: [96,123] has Schur index 2.** wedderga's `SchurIndexByCharacter` says 1. A certificate in `ad1b-disc.py` (an anisotropic quaternary form over $\mathbf Q_3$) and wedderga's own cyclic-algebra data, decomposed as $(-1,1)_K\otimes(3,-1)_K$, both give index 2. The same certificate confirms index 2 for [168,21] and [168,23].

**UNVERIFIED — still open.** Groups of order above 168; for the directly computed characters, braid orbits other than the one computed per branch datum; the index-2 characters.

---

## Addendum · AD.1 close (second request, 2026-12-19, appended; the text above is unchanged)

**HEURISTIC — read first.** [AD state](../state/ad-run.md) (section "AD.1 close — second request") · note: [ad1-close.md](../notes/ad1-close.md). Scope: AD.1 only; AD.2 not started in this run. 304a already existed, so this content is appended, not written over it. No stop condition fired: everything finished in about 25 minutes of computation, and no nonsplit class appeared.

### Final table by faithful quotient

From `research/experiments/ad1c-summary.out`. *Data* means one witness per realizable branch datum (`ac2-disc.py`); *orbits* means all braid orbits modulo Inn.

| Faithful quotient | Field | $\chi(1)$ | Weil data | Realizable | Data split / nonsplit / not computed | Orbits split / nonsplit | All tuples by |
|---|---|---|---|---|---|---|---|
| `[21,1]` $C_7\rtimes C_3$ | $\mathbf Q(\sqrt{-7})$ | 3 | 12 | 5 | 5 / 0 / 0 | 5 / 0 | orbits; C* |
| `[42,2]` $C_2\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 3 | 157 | 35 | 35 / 0 / 0 | 35 / 0 | orbits; C* |
| `[126,8]` $S_3\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 108 | 15 | 15 / 0 / 0 | 15 / 0 | orbits |
| `[168,11]` $C_7\rtimes(C_3\times D_8)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 560 | 19 | 19 / 0 / 0 | 21 / 0 | orbits |
| `[168,20]` $D_8\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 827 | 16 | 16 / 0 / 0 | 20 / 0 | orbits |
| `[168,21]` $Q_8\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 1640 | 14 | 0 / 0 / 14 | — | excluded (index 2) |
| `[168,23]` $Q_8\rtimes(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 424 | 30 | 0 / 0 / 30 | — | excluded (index 2) |
| `[168,42]` $\mathrm{PSL}(3,2)$ | $\mathbf Q(\sqrt{-7})$ | 3 | 39 | 39 | 39 / 0 / 0 | 51 / 0 | orbits; C* |
| QD16, GL(2,3), and 12 groups of order 64, 96, 128 (19 characters) | $\mathbf Q(\sqrt{-2})$ | 2 or 4 | 123 397 | 1 510 | 1 510 / 0 / 0 | — | Corollary C |
| `[96,123]` | $\mathbf Q(\sqrt{-2})$ | 4 | 3 646 | 86 | 0 / 0 / 86 | — | excluded (index 2; wedderga says 1) |

The per-group rows for $\mathbf Q(\sqrt{-2})$ are in [ad1-close.md](../notes/ad1-close.md) §4.

### What is now proved

**PROVED (internally checked; exact computation; Lemma E and Corollary C* are new and not blind-reviewed).** Every Weil sixfold over $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$ that arises as the $\chi$-part of a $G$-cover of $\mathbf P^1$, with Schur index 1 and faithful quotient of order at most 168, is split. This holds for:
- any finite $G$;
- branch points anywhere, including where the monodromy lies in $\ker\chi$;
- every cover, i.e. every braid orbit;
- the polarization induced from $JC$.

### Exclusions

- The Schur-index-2 characters `[168,21]` and `[168,23]` (44 realizable data) and `[96,123]` (86).
- Outside the statement: faithful quotients of order above 168; other fields; $K$ not acting as $\mathbf Q(\chi)$ through the centre; sums of isotypic parts; base curves of positive genus; other polarizations; Hodge groups.

### Consistency checks (AD.1c)

- **The 209 AC.2 keys.** They are 169 distinct data. All 169 are found, 0 are missing, and the scan has 4 extra data, all on `[168,23]`.
- **The 377 AC.2 data without a witness.** None is realizable (exact; `ad1a-unverified.g`, commit `42240f1`). They are covered through Lemma A in any case.

### Corrections to the request's premises

- `ac2-faithful.g` covered only 12 orders for $\mathbf Q(\sqrt{-2})$.
- wedderga's Schur index for `[96,123]` is wrong.
- One tuple per datum decides only one connected family: 18 of the 129 $\mathbf Q(\sqrt{-7})$ data have two braid orbits.

### Scripts

Scripts and commands are in ad1-close.md §7 and committed together with their outputs. AD.2 was not started.
