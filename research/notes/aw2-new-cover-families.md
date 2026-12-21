# AW-2 · Bounded exact search for new Galois-cover SU(3,3) / SU(4,4) families

**Phase AW, worker AW2Covers-2, 2026-12-21. Status: working note. It is not reviewed and proves no case of the Hodge conjecture.** Each claim carries one label: PROVED (argued here, unreviewed), COMPUTED (exact script below), CITED, CLAIMED (unrefereed preprint, e.g. rStation), HEURISTIC, or OPEN. *Family existence* (a Hurwitz family whose ρ-isotypic VHS has the required type and dimension count) is kept separate from *cycle supply* (algebraicity of the Weil classes). Nothing here supplies a cycle.

Script: `research/experiments/aw2-new-cover-families.py` → `.out`. Run from the repo root as `python3 research/experiments/aw2-new-cover-families.py > research/experiments/aw2-new-cover-families.out`. Exit 0; wall time 88.1 s (GAP scan 13.5 s; DP 74 s; structure constants 1 s). The script makes two GAP 4.14 calls. Arithmetic is exact throughout: Fractions in Python and cyclotomics in GAP, with no floating point. The output is deterministic except for the `runtime` line. Hashes:
- sha256(.py) = `b572859ecc42f7f82572d6b4460997454847b49888349e281dd4077e396e9c85`
- sha256(.out) = `dd30be800f82b16c9492678c58e4580e14ef3af01caae2b620270eec11c13d62` (this run; the runtime line varies)

The aborted AW-2 run left a partial script. This one replaces it: that version built direct-product character tables in GAP and ran an unpruned Fraction DP, and it did not finish within 15 min.

## 0. Results

| # | Result | Label |
|---|---|---|
| A1 | **Elliptic base, or base genus ≥ 2, cannot work.** On an elliptic base, $\sum c=2n$, so $N\le 2n$ and the moduli dimension is $1+N\le 2n+1$. That is 7 < 8 for $n=3$ and 9 < 15 for $n=4$. A hypersurface of periods is impossible, let alone dominance. For genus $\ge2$ see aw3 Lemma 2.1. | PROVED |
| A2 | **Counting bound on $\mathbf P^1$.** $\sum c_j=2d+2n$ with $c_j\ge1$. So $N\le 2d+2n$, and $N\le d+n$ if every entry is non-reflection ($c_j\ge2$). A hypersurface ($N-3\ge n^2-1$) therefore needs $d\ge3$ ($n=3$) or $d\ge5$ ($n=4$) in general. With non-reflection entries only it needs $d\ge 8$ ($n=3$) or $d\ge14$ ($n=4$). | PROVED |
| A3 | **No new field in the searched range.** Descent-free characters ($\mathbf Q(\chi)=K$ exactly) occur over $\mathbf Q(\sqrt{-2})$ (M11, 2.M12 with $d=10$; 2.U4(2).2 with $d=20$; L3(3) with $d=26$), over $\mathbf Q(\sqrt{-11})$ (L2(11) and 2.L2(11) with $d=5,6$; M11, M12, 2.M12 with $d=16$), over $\mathbf Q(\sqrt{-15})$ (A8, A9 and double covers with $d=21$), and over $\mathbf Q(\sqrt{-19})$ (L2(19), 2.L2(19) with $d=9,10$). **None of these characters has any class tuple with $p=q=3$ or $p=q=4$**, in any variant. | COMPUTED |
| A4 | **Q(√−7):** sixfold only, reflection data only. The only solutions are G24 = L2(7)×C2 with $d=3$ and 12 reflections ($M=2$; moduli 9 = period dimension 9), and the same projective datum through 2.L2(7)×C2 with order-4 inertia ($M=4$). There is no non-reflection solution, and no eightfold ($n=4$) solution at all. This is the 12-reflection G24 family. rStation 75 claims that its balanced members have split discriminant. | COMPUTED; discriminant statement CLAIMED (rStation 75, via aw1) |
| A5 | **Eightfold ($n=4$):** solutions exist only over Q(i) and Q(√−3). All are reflection or involution data. The best excess is +1: G34 = 6₁.U4(3).2₂ with $d=6$ and 20 reflections (Q(√−3)), and C4≀S6 with $d=6$ (Q(i), monomial). There is **no non-reflection eightfold solution at all**, consistent with A2 ($d\ge14$ needed). | COMPUTED |
| A6 | **Non-reflection sixfolds** reach excess exactly 0 only in two cases: $C_3\wr S_5$ with $d=15$, $(3,3)^{12}$, over Q(√−3), and $C_4\wr S_5$ with $d=15$, $(4,3)^{12}$, over Q(i). Both have positive product-one counts. Both $\rho$ are characters of wreath products of degree 15. If $\rho$ is induced (not checked), aw3 Lemma 2.3 caps the period rank far below 9. They are not new fields in any case. | COMPUTED (count); period rank HEURISTIC/OPEN |
| A7 | No datum outside Q(i), Q(√−3), Q(√−7) reaches even the dimension count. **The frontier for Q(√−2), Q(√−11), Q(√−15), Q(√−19) is unchanged** within these bounds, and Q(√−5) does not occur among the searched groups (see §4). | COMPUTED (within bounds) |

## 1. Method (exact)

For a Galois cover $Y\to\mathbf P^1$ with group $G$, with branch classes $C_1,\dots,C_N$ and $\rho$ irreducible of degree $d$, Chevalley–Weil / Eichler trace gives:
- $p=-d+\sum_j s(C_j)$ and $p+q=-2d+\sum_j c(C_j)$;
- $c(C)=\operatorname{rank}(\rho(g)-1)$ and $s(C)=\sum_{a\ne0}(1-a)$ over the eigenvalues $e^{2\pi i a}$ of $\rho(g)$, $a\in[0,1)$.

This is PROVED/CITED as standard; the script also checks it on the trigonal curve $y^3=\text{sextic}$. Branch points with $c=0$ do not enter the ρ-local system and are dropped. The target is $p=q=n$: $\sum c=2d+2n$ and $\sum s=d+n$. Swapping $\rho\leftrightarrow\bar\rho$ swaps $p$ and $q$, so the condition does not depend on the convention.

For every pair (character, central twist) the script runs an exact layered DP. It maximizes $N$ subject to:
- $\sum c=2d+2n$ and $\sum s=d+n$;
- for $G\times C_k$: the $C_k$-coordinates sum to $0 \bmod k$ and generate $C_k$. This is needed for a connected cover; otherwise $\rho$ restricted to the generated subgroup is real-valued.

The DP prunes with an exact band: the remaining $s$ must lie between $\min(s/c)\cdot\text{rem}$ and $\max(s/c)\cdot\text{rem}$. For the witness tuple, a product-one solution is checked with the Frobenius structure-constant count, computed exactly in GAP from the base table and multiplied by the central condition. The excess is the moduli dimension $N-3$ minus the period dimension $n^2$; "hypersurface" means excess $\ge -1$.

**Not checked per row:**
- that the tuple generates $G$ (only the central factor is checked);
- the Schur index over $K$ (OPEN);
- the actual period rank. Rows are dimension counts, which are necessary conditions only.

## 2. Search bounds (explicit)

- **Base tables (CTblLib, 84 tables, none missing):**
  - alternating and symmetric groups: A5–A9 with covers 2.A5, 2.A6, 3.A6, 6.A6, 2.A7, 3.A7, 6.A7, 2.A8, 2.A9; S5–S9;
  - L2(q) for q = 7, 8, 11, 13, 16, 17, 19, 25, with double covers;
  - L3(3), U3(3), U3(4), U3(5), 3.U3(5); L3(4) and all its central covers 2, 3, 4₁, 4₂, 6, 12₁, 12₂;
  - U4(2), 2.U4(2) (= G32/μ3), U4(2).2 (= W(E6)), 2.U4(2).2; 3₁.U4(3); 6₁.U4(3).2₂ (= G34);
  - S6(2), 2.S6(2) (with C2: W(E7)); W(F4); 2.O8+(2).2 (= W(E8));
  - M11, M12, 2.M12, M22, 2.M22, 3.M22, 6.M22, J2, 2.J2, J3, 3.J3, U5(2), S4(4), G2(3), 3.G2(3).
- **Imprimitive reflection groups:** $G(k,1,r)=C_k\wr S_r$ for $k=3$ ($r\le6$), $k=4$ ($r\le6$), $k=6$ ($r\le4$).
- **Central twists:** $G\times C_k$ with $k\in\{1,2,3,4,6,8,12\}$ and characters $\chi\otimes\lambda_a$, $\gcd(a,k)=1$. This covers G24 = L2(7)×2, G27 ⊂ 6.A6-type, and G32 = 2.U4(2)×3.
- **Degree and dimension:** $\deg\rho\le 40$, and $n\in\{3,4\}$.
- **Variants:** "all" classes; "nonrefl" ($c\ge2$ at every point); "invol" (inertia order 2, so $M=2$).
- **Totals:** 11 252 (character, twist) pairs with $\mathbf Q(\chi)$ imaginary quadratic; 863 DP runs after exact deduplication (by table, field, degree and multiset of $(c,s)$, up to complex conjugation) and after the PROVED prefilter $N\le C/\min c$.

## 3. Verbatim output (header, field table, summary)

```
AW-2 exact cover-family search (bounded)
base tables scanned: 84 ; twists C_k, k in [1, 2, 3, 4, 6, 8, 12] ; wreath C_k wr S_r: [(3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (4, 2), (4, 3), (4, 4), (4, 5), (4, 6), (6, 2), (6, 3), (6, 4)] ; deg rho <= 40
missing from CTblLib: []
(char, twist) pairs with Q(chi) imaginary quadratic (descent-free): 11252
fields occurring (K: #(table, deg) pairs; min deg):
  Q(i): 373; min d = 1
  Q(sqrt-2): 4; min d = 10
  Q(sqrt-3): 411; min d = 1
  Q(sqrt-7): 19; min d = 3
  Q(sqrt-11): 6; min d = 5
  Q(sqrt-15): 4; min d = 21
  Q(sqrt-19): 3; min d = 9

PROVED counting bounds (c >= 1 per effective point):
  P^1 base: sum c = 2d + 2n, so N <= 2d + 2n (all), N <= d + n (nonreflection, c >= 2).
  elliptic base: sum c = 2n, N <= 2n, moduli 1 + N <= 2n + 1; genus g0 >= 2: sum c = 2n - (2g0-2)d.
  n=3: hypersurface (N-3 >= 8) needs d >= 3 (any classes), d >= 8 (nonreflection); elliptic moduli <= 7 < 8

  n=4: hypersurface (N-3 >= 15) needs d >= 5 (any classes), d >= 14 (nonreflection); elliptic moduli <= 9 < 15

DP runs: 863 ; duplicate (table, char-data) skipped: 8863 ; rows with a p = q solution: 687

FIELD TABLE: best DP row per (n, K, variant) over all searched groups (excess = moduli - period dim)
n|K|variant|table|chi|d|C_k,a|maxN|moduli|period|excess|M|M|8 or M|12|prod-one count|witness (ord,c)xmult
3|Q(i)|all|C4wrS6|2|6|1,0|18|15|9|6|4|True|184288333056|(4,1)x18
3|Q(i)|invol|C4wrS6|2|6|1,0|18|15|9|6|2|True|3186633670656|(2,1)x18
3|Q(i)|nonrefl|C4wrS5|147|10|1,0|13|10|9|1|4|True|0|(2,2)x1 (4,2)x12
3|Q(sqrt-3)|all|6_1.U4(3).2_2|122|6|1,0|18|15|9|6|2|True|3458716905102239591512022434176|(2,1)x18
3|Q(sqrt-3)|invol|6_1.U4(3).2_2|122|6|1,0|18|15|9|6|2|True|3458716905102239591512022434176|(2,1)x18
3|Q(sqrt-3)|nonrefl|C3wrS5|25|15|1,0|12|9|9|0|3|True|3640045|(3,3)x12
3|Q(sqrt-7)|all|L2(7)|2|3|2,1|12|9|9|0|2|True|43789136707953|(2,1)x12
3|Q(sqrt-7)|invol|L2(7)|2|3|2,1|12|9|9|0|2|True|43789136707953|(2,1)x12
4|Q(i)|all|C4wrS6|2|6|1,0|20|17|16|1|4|True|5635043394816|(4,1)x20
4|Q(i)|invol|C4wrS6|2|6|1,0|20|17|16|1|2|True|114461110173696|(2,1)x20
4|Q(sqrt-3)|all|6_1.U4(3).2_2|122|6|1,0|20|17|16|1|2|True|53156881418005688696848731710595456|(2,1)x20
4|Q(sqrt-3)|invol|6_1.U4(3).2_2|122|6|1,0|20|17|16|1|2|True|53156881418005688696848731710595456|(2,1)x20


SUMMARY: hypersurface-or-better (excess >= -1) with product-one count > 0 and central generation;
one line per (n, K, variant, table, d, C_k); top 6 per (n, K, variant) by excess, then count of the rest
n|K|variant|table|d|C_k|maxN|moduli|period|excess|M|M|8 or M|12|witness (ord,c)xmult
3|Q(i)|all|C4wrS6|6|1|18|15|9|6|4|True|(4,1)x18
3|Q(i)|all|C4wrS6|6|2|18|15|9|6|4|True|(4,1)x18
3|Q(i)|all|C4wrS6|6|4|18|15|9|6|4|True|(4,1)x18
3|Q(i)|all|2.O8+(2).2|8|4|16|13|9|4|4|True|(2,1)x14 (4,4)x2
3|Q(i)|all|C4wrS5|5|1|16|13|9|4|4|True|(4,1)x16
3|Q(i)|all|C4wrS5|5|2|16|13|9|4|4|True|(4,1)x16
  ... 23 further (table, d, C_k) lines for (3, 'Q(i)', 'all')
3|Q(i)|invol|C4wrS6|6|1|18|15|9|6|2|True|(2,1)x18
3|Q(i)|invol|C4wrS6|6|2|18|15|9|6|2|True|(2,1)x18
3|Q(i)|invol|C4wrS5|5|1|16|13|9|4|2|True|(2,1)x16
3|Q(i)|invol|C4wrS5|5|2|16|13|9|4|2|True|(2,1)x16
3|Q(i)|invol|C4wrS6|5|1|16|13|9|4|2|True|(2,1)x16
3|Q(i)|invol|C4wrS6|5|2|16|13|9|4|2|True|(2,1)x16
  ... 10 further (table, d, C_k) lines for (3, 'Q(i)', 'invol')
3|Q(i)|nonrefl|C4wrS5|15|1|12|9|9|0|4|True|(4,3)x12
3|Q(i)|nonrefl|C4wrS5|15|2|12|9|9|0|4|True|(4,3)x12
3|Q(i)|nonrefl|C4wrS5|15|4|12|9|9|0|4|True|(4,3)x12
3|Q(sqrt-3)|all|6_1.U4(3).2_2|6|1|18|15|9|6|2|True|(2,1)x18
3|Q(sqrt-3)|all|6_1.U4(3).2_2|6|2|18|15|9|6|2|True|(2,1)x18
3|Q(sqrt-3)|all|6_1.U4(3).2_2|6|3|18|15|9|6|6|True|(2,1)x16 (6,1)x2
3|Q(sqrt-3)|all|6_1.U4(3).2_2|6|6|18|15|9|6|6|True|(2,1)x16 (6,1)x2
3|Q(sqrt-3)|all|C3wrS6|6|1|18|15|9|6|3|True|(3,1)x18
3|Q(sqrt-3)|all|C3wrS6|6|2|18|15|9|6|6|True|(2,1)x2 (3,1)x16
  ... 57 further (table, d, C_k) lines for (3, 'Q(sqrt-3)', 'all')
3|Q(sqrt-3)|invol|6_1.U4(3).2_2|6|1|18|15|9|6|2|True|(2,1)x18
3|Q(sqrt-3)|invol|6_1.U4(3).2_2|6|2|18|15|9|6|2|True|(2,1)x18
3|Q(sqrt-3)|invol|C3wrS6|6|1|18|15|9|6|2|True|(2,1)x18
3|Q(sqrt-3)|invol|C3wrS6|6|2|18|15|9|6|2|True|(2,1)x18
3|Q(sqrt-3)|invol|2.U4(2)|5|2|16|13|9|4|2|True|(2,1)x16
3|Q(sqrt-3)|invol|C3wrS5|5|1|16|13|9|4|2|True|(2,1)x16
  ... 18 further (table, d, C_k) lines for (3, 'Q(sqrt-3)', 'invol')
3|Q(sqrt-3)|nonrefl|C3wrS5|15|1|12|9|9|0|3|True|(3,3)x12
3|Q(sqrt-3)|nonrefl|C3wrS5|15|3|12|9|9|0|3|True|(3,3)x12
3|Q(sqrt-7)|all|2.L2(7)|3|2|12|9|9|0|4|True|(4,1)x12
3|Q(sqrt-7)|all|L2(7)|3|2|12|9|9|0|2|True|(2,1)x12
3|Q(sqrt-7)|invol|L2(7)|3|2|12|9|9|0|2|True|(2,1)x12
4|Q(i)|all|C4wrS6|6|1|20|17|16|1|4|True|(4,1)x20
4|Q(i)|all|C4wrS6|6|2|20|17|16|1|4|True|(4,1)x20
4|Q(i)|all|C4wrS6|6|4|20|17|16|1|4|True|(4,1)x20
4|Q(i)|all|2.O8+(2).2|8|4|18|15|16|-1|4|True|(2,1)x16 (4,4)x2
4|Q(i)|all|C4wrS5|5|1|18|15|16|-1|4|True|(4,1)x18
4|Q(i)|all|C4wrS5|5|2|18|15|16|-1|4|True|(4,1)x18
  ... 3 further (table, d, C_k) lines for (4, 'Q(i)', 'all')
4|Q(i)|invol|C4wrS6|6|1|20|17|16|1|2|True|(2,1)x20
4|Q(i)|invol|C4wrS6|6|2|20|17|16|1|2|True|(2,1)x20
4|Q(i)|invol|C4wrS5|5|1|18|15|16|-1|2|True|(2,1)x18
4|Q(i)|invol|C4wrS5|5|2|18|15|16|-1|2|True|(2,1)x18
4|Q(i)|invol|C4wrS6|5|1|18|15|16|-1|2|True|(2,1)x18
4|Q(i)|invol|C4wrS6|5|2|18|15|16|-1|2|True|(2,1)x18
4|Q(sqrt-3)|all|6_1.U4(3).2_2|6|1|20|17|16|1|2|True|(2,1)x20
4|Q(sqrt-3)|all|6_1.U4(3).2_2|6|2|20|17|16|1|2|True|(2,1)x20
4|Q(sqrt-3)|all|6_1.U4(3).2_2|6|3|20|17|16|1|6|True|(2,1)x18 (6,1)x2
4|Q(sqrt-3)|all|6_1.U4(3).2_2|6|6|20|17|16|1|6|True|(2,1)x18 (6,1)x2
4|Q(sqrt-3)|all|C3wrS6|6|1|20|17|16|1|3|True|(3,1)x20
4|Q(sqrt-3)|all|C3wrS6|6|2|20|17|16|1|6|True|(2,1)x2 (3,1)x18
  ... 12 further (table, d, C_k) lines for (4, 'Q(sqrt-3)', 'all')
4|Q(sqrt-3)|invol|6_1.U4(3).2_2|6|1|20|17|16|1|2|True|(2,1)x20
4|Q(sqrt-3)|invol|6_1.U4(3).2_2|6|2|20|17|16|1|2|True|(2,1)x20
4|Q(sqrt-3)|invol|C3wrS6|6|1|20|17|16|1|2|True|(2,1)x20
4|Q(sqrt-3)|invol|C3wrS6|6|2|20|17|16|1|2|True|(2,1)x20
4|Q(sqrt-3)|invol|2.U4(2)|5|2|18|15|16|-1|2|True|(2,1)x18
4|Q(sqrt-3)|invol|C3wrS5|5|1|18|15|16|-1|2|True|(2,1)x18
  ... 4 further (table, d, C_k) lines for (4, 'Q(sqrt-3)', 'invol')

census of SUMMARY lines (n, K, variant): count
  (3, 'Q(i)', 'all') 29
  (3, 'Q(i)', 'invol') 16
  (3, 'Q(i)', 'nonrefl') 3
  (3, 'Q(sqrt-3)', 'all') 63
  (3, 'Q(sqrt-3)', 'invol') 24
  (3, 'Q(sqrt-3)', 'nonrefl') 2
  (3, 'Q(sqrt-7)', 'all') 2
  (3, 'Q(sqrt-7)', 'invol') 1
  (4, 'Q(i)', 'all') 9
  (4, 'Q(i)', 'invol') 6
  (4, 'Q(sqrt-3)', 'all') 18
  (4, 'Q(sqrt-3)', 'invol') 10
ALL ASSERTIONS PASSED
```

The rows with ` NO p = q SOLUTION` (output lines 36–65) are omitted above: every (n, K, variant) absent from the field table has that line in the `.out`.

## 4. Ranked table (family existence vs cycle supply)

The ranking puts new fields first, then non-reflection data, then excess.

Column notes:
- "Descent-free" means $\mathbf Q(\chi)=K$. It holds for every row, since quartic fields were not searched.
- The cycle-supply column applies rStation 66 Thm B / Cor. 2.2–2.3, which are CLAIMED and reviewed in this project only at $M=2$ (aw3 R1).
  - $M=2$: quadric source, unconditional modulo the preprint.
  - $M\mid8$ or $M\mid12$: reduces to products of CM elliptic curves (CLAIMED).

| Rank | K | n | Group / ρ | Inertia data | Moduli / period | Excess | M | Status (existence) | Cycle-supply relevance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Q(√−7) | 3 | G24 = L2(7)×C2, d=3 | (2,1)×12 reflections | 9 / 9 | 0 | 2 | COMPUTED count + product-one > 0; known 12-reflection family; balanced members have split discriminant (CLAIMED rStation 75) | M=2: quadric source (CLAIMED). Only reaches split discriminant, so it does not touch the open nonsplit case |
| 2 | Q(√−7) | 3 | 2.L2(7)×C2, d=3 (non-faithful on centre) | (4,1)×12 | 9 / 9 | 0 | 4 | same projective datum as rank 1 | M=4 ∣ 8 (CLAIMED) |
| 3 | Q(√−3) | 3 | C3≀S5, d=15 | (3,3)×12, non-reflection | 9 / 9 | 0 | 3 | count only; ρ likely induced ⇒ true rank ≪ 9 (HEURISTIC; aw3 L2.3 if induced) | M=3 ∣ 12 |
| 4 | Q(i) | 3 | C4≀S5, d=15 | (4,3)×12, non-reflection | 9 / 9 | 0 | 4 | same caveat as rank 3 | M=4 ∣ 8 |
| 5 | Q(√−3) | 4 | G34 = 6₁.U4(3).2₂, d=6 | (2,1)×20 | 17 / 16 | +1 | 2 (6 with C3/C6 twist) | COMPUTED count; primitive reflection datum (cf. Severn G34, CLAIMED; aw3 E3 is the W(E8)×μ3 analogue) | M=2 or 6 ∣ 12 |
| 6 | Q(√−3) | 3 | G34, d=6 | (2,1)×18 | 15 / 9 | +6 | 2 | as rank 5 | as rank 5 |
| 7 | Q(i) | 4 | C4≀S6 = G(4,1,6), d=6 | (4,1)×20 or (2,1)×20 | 17 / 16 | +1 | 4 or 2 | monomial (induced) ⇒ period rank bounded by aw3 L2.3 (PROVED there); dimension count misleading | — |
| 8 | Q(i) | 3/4 | W(E8)×C4, d=8 | (2,1)×14–16 + (4,4)×2 | 13/9, 15/16 | +4 / −1 | 4 | known AK-1/AK-2 Q(i) sources | M=4 ∣ 8 |
| — | Q(√−2), Q(√−11), Q(√−15), Q(√−19) | 3, 4 | M11, 2.M12, L3(3), 2.U4(2).2 / L2(11), M11, M12 / A8, A9 / L2(19) | — | — | no p=q solution | — | COMPUTED negative within bounds | — |

## 5. What was NOT searched (OPEN)

- **Groups outside the list:**
  - the primitive complex reflection groups G25, G26, G29, G31, G33, G36, G37 as such (G36 and G37 are real, so their twists cover only Q(i) and Q(√−3));
  - $G(m,p,n)$ with $p>1$;
  - SmallGroups library groups;
  - the rStation 115 descent groups G31·μ8, W(E8)·μ8 (twist 8 of W(E8) *was* searched, but only for descent-free characters), and ⟨W(F4), φ/√2⟩·μ4;
  - the Q(√−5) / Q(√−15) 12-reflection groups, which are excluded by the assignment.
- **Larger parameters:** $\deg\rho>40$, twists $k\notin\{1,2,3,4,6,8,12\}$, and non-split central extensions other than the CTblLib covers listed.
- **Quartic or larger character fields** (field descent / CM type) were not searched, by design: only $\mathbf Q(\chi)=K$.
- **Realizability and period rank:**
  - generation of $G$ by the tuple (only the $C_k$ part is checked);
  - the Schur index over $K$;
  - primitivity / inducedness of ρ;
  - actual period-map rank (monodromy logarithms);
  - the discriminant of the resulting Weil families.
- **Base genus ≥ 1:** not searched, because it is excluded by A1 / aw3 Lemma 2.1 (PROVED).

## 6. Consequence for the frontier

Within these bounds, a Galois-cover family over $\mathbf P^1$ or an elliptic base with a descent-free SU(3,3) or SU(4,4) isotypic VHS of hypersurface-or-better dimension exists (as a dimension count) **only over Q(i), Q(√−3), Q(√−7)** (COMPUTED). For Q(√−7) it is only the G24 reflection family. This agrees with the rStation 75 claim (CLAIMED) and with aw3 R3 (PROVED modulo C1–C2), which says a new field needs $\dim\rho\ge14$. The searched degree-≥14 characters over new fields (Q(√−2) with $d=20, 26$; Q(√−11) with $d=16$; Q(√−15) with $d=21$) admit **no** balanced class tuple at all. The Q(√−2), Q(√−11), Q(√−15), Q(√−19) frontier is therefore unchanged (OPEN), and no cycle supply follows from this search.

## Orchestrator erratum (appended 2026-12-21; text above unchanged)
On verification the `.out` was not byte-reproducible: its last line printed wall-clock runtime. The orchestrator changed line 331 of the script to print the runtime to stderr only, regenerated the `.out`, and confirmed two consecutive runs are byte-identical (exit 0, ~90 s). New sha256: script `a7137b54c3962511417ce6dba758d5b40ec5ff6f62b5e2f751584da7c0943bf3`, output `3be5fefcbef99ff2b089217cfa19c3304c85d8755489c4cbc85d1576650426a6`. The hashes quoted above refer to the pre-fix files. No mathematical output changed (only the runtime line moved).
