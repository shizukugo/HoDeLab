# AB.0 · Who supports the two OPEN rows?

**CITED — retrieval.** Every source below was fetched on **2026-12-19 UTC** in this run. Metadata are quoted from the Zenodo record API and OpenAlex; no metadata are typed from memory. The [AA.1 register](aa-frontier.md) is kept unchanged; this file adds to it.

## The two preprints

| Item | Silaev (S) | Saller (T) |
|---|---|---|
| Record | [Zenodo 25101936](https://zenodo.org/api/records/25101935), A. Silaev, *Exceptional Hodge classes on abelian sixfolds: classification and algebraicity of the classes of non-Weil type*, 2026-12-11, “submitted version” | [Zenodo 23290280](https://zenodo.org/api/records/23199502), K. Saller and “Anthropic, Claude” (ORCID 0009-0003-0786-9518), *Split Weil structures on abelian sixfolds and the Hodge conjecture*, version 2, 2026-10-11 |
| Affiliation | “Zillion Whales LLC, Paphos, Cyprus”; no ORCID in the record | none given |
| Code | [github.com/chromealex/hodge](https://github.com/chromealex/hodge) (computer enumeration of product configurations) | [github.com/sallerk/HC-cm-sixfolds](https://github.com/sallerk/HC-cm-sixfolds) |
| Cited by (OpenAlex, title filter) | 0 ([query](https://api.openalex.org/works?filter=title.search:exceptional%20hodge%20classes%20abelian%20sixfolds&select=display_name,cited_by_count,publication_year,id)) | 0 ([query](https://api.openalex.org/works?filter=title.search:split%20weil%20structures%20abelian%20sixfolds&select=display_name,cited_by_count,publication_year,id)) |
| Cites refereed work | Yes: Moonen–Zarhin, Deligne, Weil, Markman, Schoen, André (text and bibliography of the PDF) | Yes: Markman, Milne (Acta Arith. 2001), Schoen, Koike, André, Ramón Marí (text, version-2 change log) |

**CITED — a third Silaev preprint, relevant to AB.1.** A. Silaev, [*Discriminants of Weil structures on cyclic covers and families of non-split abelian sixfolds of Weil type satisfying the Hodge conjecture*](https://zenodo.org/api/records/25101940), Zenodo 25101941, 2026-12-11, Thm A, Cor. 1.1; described in the record as “submitted to a journal (currently under review)”. OpenAlex lists it with 0 citations (same query as T). It gives a closed formula for the discriminant of the primitive part of a cyclic cover and lists the cyclic Weil sixfolds; per its abstract the only families that are non-split for every polarization have $n=18$, $N=4$ and $n=6$, $N=8$, both over $\mathbf Q(\sqrt{-3})$.

**HEURISTIC — provenance.** Neither preprint is refereed. T has an AI system as listed co-author. Neither has an institutional academic affiliation in its record. This is a provenance description, not an assessment of correctness.

## Consistency with Moonen–Zarhin and Markman

| Claim in S or T | Check against a fetched source | Outcome |
|---|---|---|
| S abstract: in dimension $\le5$ every exceptional class is a Weil class on $A$ or a quotient | B. Moonen and Yu. Zarhin, [*Hodge classes on abelian varieties of low dimension*](https://arxiv.org/html/math/9901113v2), Thms (0.1), (0.2) | **CITED — consistent** with the stated theorems. |
| S, T: Markman proves algebraicity of Weil classes on split sixfolds, in a preprint | E. Markman, [*Secant Sheaves and Weil Classes on Abelian Varieties*](https://arxiv.org/html/2509.23403v2), Thm 1.2, §11.5; E. Markman, [*Cycles on abelian 2n-folds of Weil type from secant sheaves on abelian n-folds*](https://arxiv.org/html/2502.03415v2), Thm 1.5.1 | **CITED — consistent**, including the preprint status recorded in 301. |
| T v2 change log: Schoen's $\mathbf Q(\sqrt{-3})$ family is split | M2 §1 (paragraph before §1.2): Schoen proved sixfolds with $K=\mathbf Q(\sqrt{-3})$ and trivial discriminant | **CITED — consistent** (Markman's “trivial discriminant” is the split class in his convention). |
| T v2 change log: the $(2,2,2)$ surface family falls under the statement but not the proof of Ramón Marí Prop. 2.18 | Our own ledger at [300](../checkpoints/300-phase-z.md) reached the same caveat independently | **HEURISTIC — consistent.** |
| Silaev's cyclic paper: “for non-split sixfolds the algebraicity is open [Markman, Question 11.4]” | M Question 11.4 asks whether surjectivity of $ev_E$ is needed in the semi-regularity lemma. It does not mention discriminants. | **CITED — citation does not support the sentence as written.** The openness itself is supported elsewhere (next section). |

## Does each OPEN row survive without S and T?

**CITED — row “general residual nonsplit Weil sixfolds”.** M §1 (Question 1.1 paragraph): the strategy is “for proving the algebraicity of the Weil classes on abelian varieties of split Weil type” and is implemented “only for dimension $\le6$ and $K$ imaginary quadratic”. M2 §1 (paragraph before §1.2) lists every previously known sixfold case: $K=\mathbf Q(\sqrt{-3})$ (Schoen) and $K=\mathbf Q(i)$ (Koike), both with the split discriminant, and its own theorem, again with discriminant $-1$. No fetched source claims the general nonsplit case. **Label: OPEN**, now resting on Markman's published scope statement and M2's list, not on S or T. The platform preprints E/Ga/H of the [AA.1 register](aa-frontier.md) (unrefereed) treat specific fields or loci and likewise present the general case as unresolved.

**UNVERIFIED — row “quartic-CM non-Weil matching problem outside known loci”.** The existence of non-Weil exceptional classes on such fourfold-times-surface products is internally checked in our [weight script](../experiments/aa-weights.mjs) (“O3” rows), but only under the Hodge-group description taken from S §6.1. The statement that their algebraicity is open in general comes only from S §11. **Relabel: UNVERIFIED-OPEN.**

**HEURISTIC — gate.** Only one of the two rows became unverified, so the AB.0 stop condition is not met. AB.1 proceeds on the nonsplit Weil row.
