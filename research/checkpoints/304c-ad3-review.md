# 304c · Phase AD.3 — blind review of the splitness note

**HEURISTIC — read first.** [AD state](../state/ad-run.md) · [304a](304a-ad1-exact.md) · [304b](304b-ad2-note.md) · review: [ad3-splitness-review.md](../reviews/ad3-splitness-review.md) (verbatim) · reviewed draft: [ad3-splitness-draft-reviewed.md](../reviews/ad3-splitness-draft-reviewed.md) (unchanged) · revised note: [splitness-note.md](../notes/splitness-note.md).

**HEURISTIC — setup.** The reviewer was subagent `BlindSplitness`, of agent type `reviewer`. It received an isolated copy of the draft and the five cited sources (van Geemen CIME, Markman M and M2, Silaev, Candelori) and was told not to open the repository. Its overall verdict was "correct", with confidence 0.8. It could not rerun computations, so it marked every count "not checkable".

## Verdict per item and action

| Item | Reviewer verdict | Action | Label after AD.3 |
|---|---|---|---|
| Conventions, citations (§1.1) | correct, minor gaps | cite [M, §11.5 Step 1] (quote checked in the fetched HTML); note that Silaev's $H$ is $-\bar H$ | CITED |
| Chevalley–Weil, $W$, $B$, $\delta$ (§1.2) | correct, minor gaps | [Ca] weight $1-k/e$ stated; Hodge structure on $W$ defined; $\bar\chi$ gives $-\bar H$; braid orbits made precise | PROVED |
| Lemma 1 | **correct** | $\omega$ fixed; constant renamed $\theta$ | **PROVED, verified** (blind review + exact use in AC.1) |
| Lemma 2 | **correct** | — | **PROVED, verified** |
| Lemma A | **correct** | notation ($\Gamma=\ker\chi$, $e'$, $E'$) | **PROVED, verified** |
| Lemma B | **correct** | Schur index 1 now derived from $\dim\rho^S=1$, with proof | **PROVED, verified** |
| Corollary C | correct, minor gaps | signature justified; restricted to class-number-one $K$; priority claim dropped | **PROVED, verified** (328 consistent direct computations) |
| Lemma D | **correct** | — | PROVED, blind-reviewed |
| §4.1 cyclic covers | correct, minor gaps | $n=21,42$ relabelled COMPUTED; unsupported "agrees with [S, Thm A]" removed | PROVED (families, $n=28$); COMPUTED ($n=21,42$) |
| §4.2 pair/bigonal | **gap** | relabelled **CONDITIONAL** on the unpublished identities $I^\dagger I=2$, $J^\dagger J=2$ as Hodge isomorphisms; Prym item (c) dropped | **CONDITIONAL** (downgraded from PROVED) |
| §4.3 $F_{21}$ Proposition | correct; one false sentence | "exactly two branch types give a Weil datum" replaced by "12 Weil data, 5 realizable, two types" (numbers from `ad1b-faithful-1.out`); proof simplified via $e=1-a_{\langle a\rangle}$ and Lemma 2 | **PROVED, verified** |
| §4.4 scope, formulas | **correct** | vacuous check removed; existence of $S$ stated | PROVED (reduction), COMPUTED (counts) |
| §4.4 Schur-index exclusions | **correct** | divisibility proved; crossed-product data spelled out | PROVED; forms COMPUTED |
| §6 validation | correct, minor gaps | the scope of the positive control is stated (it does not exercise $S\ne1$, nonabelian $G$, or the primes 3, 5, 7, 13) | COMPUTED |
| §5, §7, overclaims | **gap** | §5 items 4 and 8 added; §7 Q2 and Q4 corrected; §4.4 title and "all split" qualified; review claim filled in §8 | — |
| Readability | minor gaps | notation table; symbol clashes removed | — |

**HEURISTIC — "verified".** By the operating rules, "verified" requires a blind review and, where applicable, an exact computation. Lemmas 1, 2, A, B, Corollary C and the $F_{21}$ Proposition now have a blind review. Lemma 1 and Corollary C are also checked by exact computations (AC.1; the 328 Corollary-C samples). The counts in §4 remain exact computations by our scripts that the reviewer could not rerun.

**HEURISTIC — length.** The revised note has 4 844 words (`wc -w`), including tables and LaTeX source. Its typeset length was not measured: no TeX or pandoc is installed. At about 500 words per page it is near the 10-page limit.
