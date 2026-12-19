# AC.2 · Inert-prime group search, $|G|\le168$ — every computed class is split

**HEURISTIC — outcome.** Survivors exist: groups of order at most 168 whose $K$-isotypic part is a Weil sixfold of signature $(3,3)$ and where a Sylow subgroup at an inert prime acts on the complement without a normal $p'$-subgroup carrying it. But every survivor whose class was computed is **split**, over both $\mathbf Q(\sqrt{-7})$ and $\mathbf Q(\sqrt{-2})$. **No nonsplit family was found**, so there is no test case to record. Labels: PROVED = internally checked argument (no blind review); numbers are copied from the committed outputs named below.

## Commands and outputs (commits `5d6cec9`, `c35893c`)

| Step | Exact command (from the repo root) | Output |
|---|---|---|
| Toolchain check | `~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ac2-setup.g` | recorded in [state](../state/ac-run.md): GAP 4.14.0, wedderga 4.10.5, `[ 3, NF(7,[ 1, 2, 4 ]) ]` present |
| Survivors, $\mathbf Q(\sqrt{-7})$ | `~/opt/gap-4.14.0/gap -q -b -c 'FIELDNO := 1;' research/experiments/gap/ac2-search.g > research/experiments/gap/ac2-search-1.out`, then `gzip -9` of `ac2-search-1.out` and `ac2-reduced-1.txt` | `ac2-search-1.out.gz` (repository root, moved; see below), `gap/ac2-reduced-1.txt.gz` |
| Faithful data, $\mathbf Q(\sqrt{-2})$ | `~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ac2-faithful.g > research/experiments/gap/ac2-faithful.out` | `gap/ac2-faithful.out`, `gap/ac2-faithful-2.txt` |
| Classes | `python3 research/experiments/ac2-disc.py research/experiments/gap/ac2-reduced-1.txt.gz research/experiments/gap/ac2-faithful-2.txt > research/experiments/ac2-disc.out` | `ac2-disc.out` |
| Group names, Schur data | `~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ac2-names.g > research/experiments/gap/ac2-names.out` | `gap/ac2-names.out` |

Earlier runs were stopped or superseded; their outputs were deleted and are not used (logged in the [state file](../state/ac-run.md)).

**HEURISTIC — file moved (2026-12-19).** At the user's request, `research/experiments/gap/ac2-search-1.out.gz` was moved to the repository root as `ac2-search-1.out.gz`. Its contents are unchanged (SHA-256 `f27567bd8f5cd05aeb50363d5936931fa0001841a80ce50f3eb76bc1be660568` before and after). The copy at the old path remains in commit `c35893c`.

## Method

**HEURISTIC — design, fixed before the runs.** Bound $|G|\le168$. Groups `SmallGroup(n,i)` with $7\mid n$ (for $\mathbf Q(\sqrt{-7})$) or $8\mid n$ (for $\mathbf Q(\sqrt{-2})$) and an inert prime dividing $n$. Irreducible $\chi$ with value field $K$; Schur index from wedderga. Branch data: multisets of classes, **each acting nontrivially on $\rho$** (no branch points in $\ker\rho$ — a restriction of this search), with Chevalley–Weil multiplicity 6 and $K$-signature $(3,3)$. Realized by a generating tuple with product 1 (Frobenius class count, an exact normal-closure test, then up to 3 000 random tries). Survivor: an inert $p\mid|G|$ such that some $p$-element acts nontrivially on a complement constituent, and no normal $p'$-subgroup $N$ with $\rho^N=0$ lies in every complement constituent's kernel.

**PROVED — Lemma A (faithful reduction).** Let $N=\ker\chi$. The $\chi$- and $\bar\chi$-isotypic part of $H^1(C,\mathbf Q)$ lies in $H^1(C,\mathbf Q)^N=\pi^*H^1(C/N,\mathbf Q)$, and $E(\pi^*x,\pi^*y)=|N|\,E(x,y)$. So the $K$-Hermitian forms differ by the rational factor $|N|$, the determinant changes by a square, and the class equals that of the $(G/N)$-cover $C/N$ with the image tuple. ∎

**PROVED — Lemma B (computing $h_W$).** If $\rho$ is realized over $K$ (Schur index 1) and $S\le G$ has $\dim\rho^S=1$, then $V=(e_\chi+e_{\bar\chi})\cdot a_S\,H_1(C,\mathbf Q)$, with $a_S$ the average over $S$, is a 6-dimensional $K$-space isomorphic to $\rho^S\otimes_KW$, and the restricted Hermitian form is $h_\rho(v,v)\,h_W$ with $h_\rho(v,v)\in\mathbf Q_{>0}$. So $\det_K(H|_V)\equiv\det h_W$ modulo squares. The script computes $\det_KH$ directly from van Geemen's $H(x,y)=E(x,Jy)+\sqrt{-d}\,E(x,y)$ on $V$, with $J$ the rational operator acting as $\sqrt{-d}$, and decides whether $-\det_KH$ is a norm from $K$ by Hilbert symbols. ∎

**PROVED — checks in the code.** Per cover: Euler characteristic, one rotation cycle per vertex, the intersection form antisymmetric with $\det=\pm1$, deck matrices of the tuple elements integral and form-preserving, $e_\chi+e_{\bar\chi}$ and $(e_\chi+e_{\bar\chi})a_S$ idempotent, $\dim_{\mathbf Q}V=12$, $J^2=-d$ on $V$, $\det_KH\in\mathbf Q$. Self-test: Silaev's $\mathbb Z/6$ family $(1,1,1,3,4,4,5,5)$ gives $\det_KH=-18432$, **NONSPLIT**, which agrees with AC.1.

## Results

From `ac2-search-1.out.gz` at the repository root (last line), $\mathbf Q(\sqrt{-7})$: 127 groups scanned; 63 characters (conjugate pairs counted once); 1 012 428 Weil branch data; 79 702 with product-one tuples; 79 565 survivor data; **41 660 realized survivors**; 37 528 excluded exactly (classes inside a proper normal subgroup); **377 UNVERIFIED** (positive count, no witness); 209 distinct faithful reductions.

From `gap/ac2-faithful.out`, $\mathbf Q(\sqrt{-2})$: quotient orders `[ 8, 16, 24, 32, 40, 56, 80, 104, 112, 120, 160, 168 ]`; 563 groups scanned; **one** faithful $K$-character, on `SmallGroup(16,8)` = QD16, degree 2, Schur index 1; 80 Weil data; 45 with tuples; 28 excluded exactly; **17 realized, 0 unverified**.

From `ac2-disc.out` (names from `gap/ac2-names.out`):

| Faithful quotient | Field | $\deg\chi$ | Reduced data | Split | Nonsplit | Not computed |
|---|---|---|---|---|---|---|
| `[21,1]` $C_7\rtimes C_3$ | $\mathbf Q(\sqrt{-7})$ | 3 | 10 | 10 | 0 | 0 |
| `[42,2]` $C_2\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 3 | 70 | 70 | 0 | 0 |
| `[126,8]` $S_3\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 15 | 15 | 0 | 0 |
| `[168,11]` $C_7\rtimes(C_3\times D_8)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 19 | 19 | 0 | 0 |
| `[168,20]` $D_8\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 16 | 16 | 0 | 0 |
| `[168,21]` $Q_8\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 14 | 0 | 0 | 14 |
| `[168,23]` $Q_8\rtimes(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 26 | 0 | 0 | 26 |
| `[168,42]` $\mathrm{PSL}(3,2)$ | $\mathbf Q(\sqrt{-7})$ | 3 | 39 | 39 | 0 | 0 |
| `[16,8]` QD16 | $\mathbf Q(\sqrt{-2})$ | 2 | 17 | 17 | 0 | 0 |
| **Total** | | | **226** | **186** | **0** | **40** |

**PROVED — exclusions.** The 40 records not computed are exactly the degree-6 characters of `[168,21]` and `[168,23]`, which have Schur index 2 over $\mathbf Q$ (`gap/ac2-names.out`). There $\rho$ is not realized over $K$, Lemma B does not apply, and the $\chi$-part is $U^3$ for a rational representation $U$ whose endomorphism algebra is a quaternion division algebra over $K$; it does not decompose $K$-linearly into a Weil sixfold as required. **HEURISTIC:** the natural factor is a 12-dimensional abelian variety with that quaternion algebra acting; not examined further.

## What this covers and what it does not

**PROVED.** By Lemma A, every realized survivor over $\mathbf Q(\sqrt{-7})$ has the class of one of the 209 reductions above. Over $\mathbf Q(\sqrt{-2})$ the per-group survivor listing was **not completed**: it was stopped at $|G|=160$ because of run time. It is not needed for the classes. Any survivor needs $8\mid|G|$ and an inert prime dividing $|G|\le168$, so its faithful quotient has one of the orders scanned by `ac2-faithful.g`. That scan found every realizable datum (none unverified), and all 17 are split. Consistency: QD16 has order $2^4$ and 2 is a norm in $\mathbf Q(\sqrt{-2})$, so the AB.1 prime-support lemma already predicts split.

**UNVERIFIED.** (i) The 377 $\mathbf Q(\sqrt{-7})$ survivor data with positive count and no witness: realizability and class unknown. (ii) Branch data with points in $\ker\rho$ were not searched. (iii) Characters of Schur index 2 (above). (iv) Groups of order above 168. The $F_{21}$ rows give an exact check of AB.1 §5 on the ten reduced data reached here; AB.1's argument for all $F_{21}$ families was not re-proved.
