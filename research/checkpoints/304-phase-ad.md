# 304 · Phase AD — consolidation; no nonsplit family; no further phase

**HEURISTIC — read first.** [AD state](../state/ad-run.md) · [304a](304a-ad1-exact.md) (AD.1) · [304b](304b-ad2-note.md) (AD.2) · [304c](304c-ad3-review.md) (AD.3) · **[the reviewed note](../notes/splitness-note.md)** · [blind review](../reviews/ad3-splitness-review.md). Phase AD is complete. No stop condition fired: both AD.1 parts ran in minutes, and no nonsplit class appeared. No further phase is authorized.

## AD.1 results

**PROVED — internally checked; exact computation.**
- **(a)** None of the 377 AC.2 data without a witness is realizable. For each, the exact number of generating product-one tuples is 0 (Möbius inversion over the subgroup lattice). The formula was checked against brute force on 442 data.
- **(b)** By Lemma A, branch points in $\ker\rho$ add nothing beyond faithful data on groups of order at most 168. The full faithful scan, with exact realizability and no survivor filter:

| Field | Groups | $K$-characters | Weil data | Realizable | Directly computed | Corollary C | Excluded (index 2) | Nonsplit |
|---|---|---|---|---|---|---|---|---|
| $\mathbf Q(\sqrt{-7})$ | 203 | 8 | 3 767 | 173 | 129, all split | — | 44 | **0** |
| $\mathbf Q(\sqrt{-2})$ | 3 727 | 20 | 127 043 | 1 596 | 113, all split | 1 397 (328 also computed, all split) | 86 | **0** |

Sources: commit `42240f1`; `ad1b-faithful-{1,2}.out`, `ad1b-disc.out`, `ad1b-summary.out`. New in AD:
- the general splitness criterion Corollary C;
- a certificate that `SmallGroup(96,123)` has Schur index 2 for its $\mathbf Q(\sqrt{-2})$-character, where wedderga 4.10.5 reports 1;
- confirmation of index 2 for [168,21] and [168,23].

## The reviewed note

[`research/notes/splitness-note.md`](../notes/splitness-note.md) has 5 016 words; it has not been typeset. It was revised after one blind review, whose overall verdict was "correct" with no mathematical error found. The reviewed draft is kept unchanged.

| Claim in the note | Label after review | Evidence |
|---|---|---|
| Lemma 1 (determinant), Lemma 2 (prime support) | PROVED, verified (blind review; exact use in AC.1) | note §2; [review](../reviews/ad3-splitness-review.md) |
| Lemma A (faithful reduction, kernel points), Lemma B (fixed line) | PROVED, verified (blind review) | note §3 |
| Corollary C (prime support for arbitrary $G$) | PROVED, verified (blind review; 328 consistent direct computations) | note §3; `ad1b-disc.out` |
| Lemma D (transport) | PROVED, blind-reviewed | note §3 |
| Cyclic covers $n=7,14$ ($\sqrt{-7}$), $8$ ($\sqrt{-2}$), rigid $n=28$ split | PROVED | note §4.1; `ab-realize.py` |
| Rigid $n=21,42$ split | COMPUTED | `ac-validate.py` |
| Pair and bigonal constructions transport the class | **CONDITIONAL** (downgraded in AD.3) on the unpublished identities $I^\dagger I=2$, $J^\dagger J=2$ | note §4.2 |
| Every $F_{21}$ Weil sixfold split, on every component | PROVED, verified | note §4.3 |
| $|G|\le168$: every computed class split | COMPUTED (one tuple per branch datum for direct cases); reduction PROVED | note §4.4 |
| Silaev's 13 nonsplit families reported nonsplit | COMPUTED | note §6; `ac-validate.py` |

## Paragraph for the cover email accompanying the Phase Y paper

> Separately, we have written a short note (about ten pages) checking whether constructions of the kind used in this paper can produce Weil sixfolds of *nonsplit* discriminant over $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$. Within the range we examined they do not. The following all give split Weil structures for the polarization induced from the Jacobian:
> - cyclic covers;
> - covers with group $F_{21}$, on every component;
> - all Galois covers of $\mathbf P^1$ with group of order at most 168, apart from three characters of Schur index 2. Where no general argument applies, this was checked on one tuple per branch datum, by exact computation.
>
> The pair and bigonal constructions preserve the discriminant class. The note gives a simple sufficient criterion: splitness holds whenever every prime dividing the group order, and 2 for $\mathbf Q(\sqrt{-7})$, is a norm from the field. It also records a discrepancy with the GAP package wedderga for one group of order 96. The note proves no new case of the Hodge conjecture: every family it treats is covered by Markman's theorem for split sixfolds. It has had one internal blind review and has not been refereed.

## Final report

**Verdict table.** See the table above. Labels: PROVED (verified) for Lemmas 1, 2, A, B, Corollary C and the $F_{21}$ Proposition; PROVED for Lemma D and the cyclic covers; CONDITIONAL for §4.2; COMPUTED for every count; UNVERIFIED-OPEN for everything in note §5.

**New versus already known** (sources fetched 2026-12-19):
- KNOWN: van Geemen's Hermitian form and the isogeny invariance of $\det H$ [vG, Lemma 5.2]; algebraicity of Weil classes on split sixfolds [M2, Thm 1.5.1] (unrefereed), restated in [M, Thm 1.2] (ICM 2026 proceedings), with split ⇔ discriminant $(-1)^n$ [M, §11.5]; the Chevalley–Weil formula [Ca, Thm 3.1]; Hall's Möbius inversion and Frobenius's count (classical).
- KNOWN, unrefereed: splitness of the cyclic families over these fields. It follows from Silaev's classification [S, Thm B]: the only families nonsplit for every polarization are over $\mathbf Q(\sqrt{-3})$, and the 19 families with $s=5$ that are nonsplit for the canonical polarization all have $n=12$.
- RELATED, unrefereed, not compared beyond abstracts: [R58] announces a general determinant law and "universal splitness" of $G_{24}\subset U_3(\mathbf Q(\sqrt{-7}))$, which contains PSL(3,2). [R75] announces splitness of reflection-type sources over $\mathbf Q(\sqrt{-7})$ and $\mathbf Q(\sqrt{-2})$.
- NOT FOUND in the fetched sources:
  - Lemma 1 in this generality, and Corollary C;
  - the $F_{21}$ Proposition;
  - the exact $|G|\le168$ scan with branch points in $\ker\rho$;
  - the Schur-index-2 certificate for [96,123].

**Contribution to the Hodge conjecture.** This run contributes nothing new to the Hodge conjecture. It shows that a range of natural constructions over $\mathbf Q(\sqrt{-7})$ and $\mathbf Q(\sqrt{-2})$ give only split Weil sixfolds, which Markman's theorem already covers.

**Specialist questions.**
1. Are Lemma 1 and Corollary C in the refereed literature, and do they follow from the determinant law announced in [R58]?
2. For the $\mathbf Q(\sqrt{-7})$ groups with $3\mid|G|$ (Corollary C fails), is there a structural reason for splitness, as for $F_{21}$, where the isotypic projector has denominator 7?
3. What are the Hodge groups and exceptional classes of the 12-dimensional quaternionic factors of [168,21], [168,23] and [96,123]?
4. Do groups of order above 168, or the braid orbits not computed, give a nonsplit Weil sixfold over these fields? Corollary C says a nonsplit example needs a non-norm prime (3, 5, 13, … resp. 5, 7, 13, …) dividing $c_K|G|$, whenever some $S$ has $\dim\rho^S=1$.
5. Is wedderga's Schur index for [96,123] an error in its local-index computation?

**If M2 were withdrawn.** None of the splitness results changes. What would change is only their relevance: the families shown split would no longer be covered for the Hodge conjecture by Markman's theorem. Their status would move from COVERED-CONDITIONAL to OPEN, unless [M, Thm 1.2] stands on its own. Nothing here uses M2 as an input.

## Unverified / pending

**UNVERIFIED-OPEN.** The items in note §5:
- groups of order above 168;
- the three index-2 characters;
- uncomputed braid orbits;
- non-central $K$-actions and sums of isotypic parts;
- positive-genus bases;
- other polarizations;
- Hodge groups.

The pair and bigonal identities stay CONDITIONAL. The typeset length of the note is unmeasured.

## Next objective

**HEURISTIC.** None authorized. Phase AD ends here.
