# AI.1 — The 84-supplier identity of Severn's G34 preprint, recomputed from the group

Preprint: B. Severn, "Weil classes on abelian sixfolds and eightfolds of Weil type for Q(√−3)". The version is hexagon:2610.00387v2, which is version 1.5, and it is unrefereed. The claims checked here are those of Remark 9.2 (`rem:witness`), Example 9.3, §4 "The character condition" and Prop. 3.1.

## Status

- **COMPUTED:** every claim of the task, items 1–4.
  - All 84 rows were recomputed from G34 = ⟨s_1..s_10⟩, built from the roots printed in Appendix A, and the class datum of twenty reflections.
  - The identity e_σ = Σ n_i a(χ_i) holds exactly in Z^60.
  - All 84 recomputed (|H'|, m, q, s, h) agree with the archive.
  - The archive's 60-vectors equal the recomputed a(χ_i) up to a signed permutation of the coordinates.
- **Data dependence (not UNVERIFIED, but stated plainly).** Some row inputs were not derived independently. They were taken as DATA from the Zenodo archive:
  - the generator matrices of each H'_i;
  - the values of χ_i on those generators;
  - the coefficients n_i.
  
  Everything else was recomputed. No archive code was run. The archive's GAP data files were parsed by a small Python parser inside the script; they were never `Read` into GAP.
- **One wording issue (GAP, harmless).** Remark 9.2 says the subgroups have the form ⟨x⟩ × Syl_p(C_G(x)). This is literally false for 17 of the 84 rows (details under Discrepancies).

## Data source

- Zenodo record 23567073: https://zenodo.org/api/records/23567073 (version "v1.5", published 2026-10-22). Retrieved 2026-12-20.
- File: `weil-sixfolds-qsqrt3-certificates.zip`
  - downloaded from https://zenodo.org/api/records/23567073/files/weil-sixfolds-qsqrt3-certificates.zip/content on 2026-12-20;
  - 61 075 bytes;
  - sha256 `2e1730c92224c0b8bf84fca818c7f995893157e86d612b5855707be463fabe2e`;
  - md5 `a9344c1b8eb0d1e9b6690edc4cdf4cc8`, equal to the md5 listed by the API.
- Stored at the fixed path `/tmp/ai-w2c/cert.zip`. An unpacked copy is in `/tmp/ai-w2c/x/`.
- Members used, with the sha256 of each. Each sha256 equals the archive's own `SHA256SUMS`.

| Member | sha256 | Contents |
|---|---|---|
| `L/compute/witness_D3.g` | `49c17780…452d1` | 84 records: n, generator matrices, χ values, declared Hsize/m/q/s/h/kind, and a 60-vector `vec` |
| `L/rebuild_rerun.log` | `7c824f4e…a2b21` | the 84 printed "row" lines |
| `tuples/g34_tuples.g` | `aebab6f4…709e6` | record 3, the 20-reflection tuple used by the archive's rebuild |

- The archive code (`rebuild.g`, `cwlib*.g`) was read only to learn the data format.

## Script and command

`research/experiments/ai1-g34-84suppliers.py` uses Python 3.9 with the standard library only. It calls GAP 4.14.0 once, at `~/opt/gap-4.14.0/gap`. Run from the repo root:

```
python3 research/experiments/ai1-g34-84suppliers.py > research/experiments/ai1-g34-84suppliers.out
```

- Running time is about 100 s.
- The script embeds the parsed archive rows (`ROWS`, `LOGROWS`, `TUPLE_L`).
  - If `/tmp/ai-w2c/cert.zip` is present, it asserts the zip's sha256 and that the archive parses to exactly the embedded data.
  - Without the zip, everything else still runs. I tested this: the output differs only in the five archive-byte lines.
- Two runs gave identical output.
- Coordinates are canonicalised, so the output does not depend on the order in which GAP numbers the irreducible characters.
  - **Run-to-run variation seen:** in two separate GAP sessions, GAP's numbering of the characters differed for characters of the same degree.
- sha256 of the saved output: `434615e63677380e3f0b7439a3080f93bfe8db8d693caf5c9f2787aea900439b`.

## Method (independent of the archive's code)

1. **The group.** G is built from the 10 printed roots as in `ah1-g34-check.py`, and |G| = 39 191 040.
   - GAP works with the faithful permutation action on the 756-point orbit of the row vector v_1.
   - Every archive generator matrix is tested for membership in G with `g in G`.
2. **The character table.** It comes from GAP's `CharacterTable` of that permutation group: 169 classes.
   - It passed these sanity checks:
     - the squared degrees sum to |G|;
     - `Irr` is orthonormal;
     - every centraliser order was recomputed with `Centralizer`.
   - σ is the trace character of the matrices.
   - m_τ is computed by Prop. 3.1, with c_τ(g) = (τ(1) − τ(g))/2 for an involution g.
   - The Frobenius–Schur indicators come from GAP's `Indicator`.
3. **Each row.**
   - H' = ⟨gens⟩.
   - χ is the homomorphism H' → ⟨ζ_m⟩ given by the archive's values on the generators. GAP's `GroupHomomorphismByImages` confirms it is well defined. m = |im χ|.
   - The G-class of every element of H' is found from its cycle type, falling back to class-membership tests.
   - This gives R, the number of reflections in H', and R₋, the number of reflections r in H' with χ(r) = −1. The script asserts χ(r) = ±1 for every reflection r in H'.
   - Let g be a reflection, so |C_G(g)| = |G|/126 = 311 040. Then:
     - f = |C_G(g)|·R/|H'| is the number of double cosets H'x⟨g⟩ with l = 1. The others have l = 2 and local monodromy x g² x⁻¹ = 1.
     - The number of points of C/H' over p_j is (|G:H'| + f)/2.
     - 2q − 2 = −2|G:H'| + 20(|G:H'| − (|G:H'| + f)/2).
     - This is cross-checked against Riemann–Hurwitz for C → C/H': 8|G| = |H'|(2q − 2) + 10·R·|C_G(g)|.
     - s = 20·|C_G(g)|·R₋/|H'|. Every exponent is m/2.
     - h = 2q − 2 + s, cross-checked against Chevalley–Weil: h = Σ_τ ⟨τ|H', χ⟩ m_τ.
   - For the 22 rows with |H'| ≥ 384, H'\G/⟨g⟩ was also enumerated explicitly for g = s_1 and g = s_10. For each double coset the script found l and x g^l x⁻¹ as in the paper; the counts match the formula above.
   - **Admissibility** means: m ≥ 3, h > 0, h even, and the exponents simple. Since every exponent is m/2, "simple" holds exactly when s is even.
   - a(χ) = (⟨τ|H', χ⟩ − ⟨τ̄|H', χ⟩) over the pairs.
   - **Which member of each pair is the coordinate:**
     - for σ's pair, σ itself;
     - otherwise, the member whose column (a_k(χ_1), …, a_k(χ_84)) has a positive first nonzero entry.
     - The other 59 pairs are sorted by (degree, m_τ, column).
   - **Shape of H'.** Search over all x ∈ Z(H') and p ∈ {2,3}:
     - "strict" means H' = ⟨x⟩ × S with gcd(|x|, p) = 1, where S = Syl_p(H') is a Sylow p-subgroup of C_G(x);
     - "loose" means only H' = ⟨x⟩S holds, with the same S.
     - The script also tests Brauer p-elementarity: H' nilpotent with cyclic Hall p'-subgroup.
4. **Comparison with the archive.**
   - Each recomputed (|H'|, m, q, s, h) is compared with the fields of `witness_D3.g` and with the log lines.
   - The archive `vec` columns are matched to the recomputed a(χ) columns up to sign.

## Key output (verbatim excerpts)

```
SIZE 39191040
PERM degree 756 order 39191040
IRRCHECK sum of squared degrees = |G| true orthonormal true class sizes sum true centralizer orders checked true
NCLASSES 169 SIGMA found true sigma real false
REFLCLASS all g_j in one class true classes with order 2 and sigma = 4: 1 equal true class size 126 sigma(g) 4
MTAU all >= 0 true m_sigma 8 m_sigmabar 8
COUNTS nonreal with m>0 120 quaternionic with m>0 0 orthogonal with m>0 48 nonreal check true
NPAIRS 60 first is sigma true
LTUPLE length 20 in G true reflections true product one true generates G true positions equal to the paper's g_j [ 20 ]
...
  i    n  shape          |H|   m        q        s          h  adm  archive
 42   -1  loose_p=2       48  12  3201121   129600    6531840  yes  agree
 43    1  loose_p=2       48  12  3201121   129600    6531840  yes  agree
 44    1  loose_p=2       48  12  3201121   259200    6661440  yes  agree
 54    3  strict_p=3    4374   3    35841        0      71680  yes  agree
rows whose (|H|, m, q, s, h) differ from the archive: []
rows with explicit double-coset enumeration for s1 and s10 (|H| >= 384), all consistent: [31, 32, 33, 34, 35, 53, 54, 55, 56, 57, 58, 59, 60, 61, 64, 65, 66, 67, 68, 69, 70, 71]
every H' is cyclic or Brauer p-elementary (nilpotent, cyclic Hall p'-subgroup) for its p: True
sum_i n_i a(chi_i) = e_sigma in Z^60: True
sum |n_i| = 231 ; number of rows 84 ; all n_i nonzero True
rows with m = 12 and s > 0: [42, 43, 44]
rows with |H| = 4374: [54] ; smallest h overall 71680 at rows [54]
row 54: |H| 4374 m 3 s 0 q 35841 h 71680 n 3 shape strict_p=3 (x of order 2 = -I_6), -I_6 in H: true, chi(-I_6) = 1, reflections in H: 0
archive coordinates matching exactly one signed recomputed coordinate: 60
ALL ASSERTS PASSED
```

The full 84-row table, all 84 vectors a(χ_i), and the signed coordinate permutation are in the `.out` file.

## Claims → label → evidence

| Claim (paper / archive) | Label | Evidence |
|---|---|---|
| \|G34\| = 39 191 040; the reflections form one class of size 126 | COMPUTED | lines `SIZE`, `REFLCLASS` |
| m_σ = 8 (Lemma 9.1 via Prop. 3.1) | COMPUTED | `MTAU … m_sigma 8` |
| 120 non-real τ with m_τ > 0, forming 60 pairs; no quaternionic τ with m_τ > 0; so X*(T) = Z^60 | COMPUTED | `COUNTS`, `NPAIRS 60`. There are also 48 orthogonal τ with m_τ > 0, which contribute nothing to X*(T). |
| All 84 suppliers are admissible (h > 0 and even, exponents simple, m ≥ 3) | COMPUTED | `adm` column. Every s is even, and s > 0 only when m is even. |
| The q, s, h of each row agree with the archive | COMPUTED | `rows … differ …: []`, plus the Chevalley–Weil cross-check of h and the double-coset enumeration on 22 rows |
| e_σ = Σ n_i a(χ_i) in Z^60 | COMPUTED | `sum_i n_i a(chi_i) = e_sigma in Z^60: True` |
| Σ\|n_i\| = 231, with 84 suppliers | COMPUTED | `sum |n_i| = 231 ; number of rows 84` |
| Exactly three suppliers have m = 12 and s > 0, at rows 42–44 (§4, before Lemma 4.4) | COMPUTED | `rows with m = 12 and s > 0: [42, 43, 44]`. These are also the only rows with 4 \| m and s > 0. |
| Example 9.3: H' = ⟨−I₆⟩ × Syl_3(G), \|H'\| = 4374, m = 3, χ(−I₆) = 1, s = 0, q = 35 841, h = 71 680, coefficient 3, smallest h, row 54 | COMPUTED | `row 54: …` line. Also: R = 0 (no reflections), and the "strict" shape with x of order 2 and S a Sylow 3-subgroup of C_G(−I) = G. |
| Archive `vec` = a(χ) | COMPUTED | The match is up to a signed coordinate permutation; it is unique for all 60 coordinates. The archive's member choice differs in sign at 5 coordinates. |
| Each H' is cyclic or ⟨x⟩ × Syl_p(C_G(x)), p = 2, 3 (Remark 9.2) | GAP (wording) | 30 rows are cyclic and 37 are "strict". The 17 "loose" rows do not have the stated form. See Discrepancies. |
| The archive's rebuild uses the paper's tuple | GAP (archive, harmless) | `LTUPLE … positions equal to the paper's g_j [ 20 ]`. See Discrepancies. |

## Discrepancies

1. **None in the numbers.**
   - All 84 recomputed (|H'|, m, q, s, h) equal the archive's declared and logged values.
   - All n_i and the identity agree.
   - The archive `vec` equals a(χ) up to a signed coordinate permutation; the signs only reflect a different choice of member per pair.
2. **Remark 9.2's description of the subgroups is literally false for 17 rows.** The rows are 31–35, 42–44, 49 (p = 2) and 53, 55–58, 62, 63, 72 (p = 3).
   - For these rows, no x ∈ Z(H') of order prime to p has H' = ⟨x⟩ × Syl_p(C_G(x)). Searching Z(H') is exhaustive: in any internal direct product ⟨x⟩ × P, the element x is central.
   - What holds is H' = ⟨x⟩·S with S = Syl_p(H') a Sylow p-subgroup of C_G(x), for a central x of order 6, 12, or 3 (row 53). Here x_p ≠ 1 lies in S, so the product is not direct.
   - Example: row 53 has |H'| = 729 = 3^6. It equals Syl_3(C_G(x)) for a central x of order 3, not ⟨x⟩ × Syl_3(C_G(x)), which would have order 2187.
   - All 54 non-cyclic H' are Brauer p-elementary (= ⟨x_{p'}⟩ × S), consistent with the archive's labels `elem2` / `elem3`.
   - **Severity:** wording only. Definition 4.1 allows any subgroup H' as a supplier, and the explicit identity never uses the shape of H'.
   - **Repair:** "on cyclic subgroups and on p-elementary subgroups ⟨x⟩·Syl_p(C_G(x)) with x ∈ Z(H′)".
3. **The archive's rebuild uses a different tuple from the paper's.** `L/compute/run_rebuild3.g` uses record 3 of `tuples/g34_tuples.g`. That is a tuple of 20 reflections in G with product 1 that generates G, but it equals the paper's (s_1, s_1, …, s_10, s_10) only at position 20.
   - In contrast, `D/tuple_pairs_D3.json`, the input to the boundary program, equals the paper's tuple entry by entry. I checked this in a scratch comparison against `ah1-g34-check.py`'s matrices; it is not in the deliverable script.
   - **Effect on the rows: none.** All reflections form one class, and by Lemma 4.2 the rows depend only on the class datum. My recomputation uses the paper's tuple, and the rows agree.
4. **The archive's own rebuild checks less than the paper says.** `rebuild.g` asserts that s is even, h > 0, h is even, and h equals the Chevalley–Weil value. It does not separately check the exponents; the m/2 argument is implicit in its formula for s. Our script makes the exponent argument explicit and checks it by double-coset enumeration on 22 rows.

## What each check does NOT establish

- **X*(T) = Z^60 and m_σ = 8:**
  - These use Prop. 3.1's multiplicity formula and §4's description of X*(T) as given; neither is re-proved.
  - The character table is GAP's. It passed the sanity checks listed under Method, but it was not compared with an independent library table.
- **Per-row q, s, h, admissibility:**
  - These rest on the standard covering-space dictionary (double cosets ↔ points of C/H'; local monodromy) as stated in §4.
  - They do not check that Schoen's Theorem 2.0 / Corollary 3.1 apply to these covers, nor that Lemma 4.4 (the m/2 replacement for rows 42–44) is correct.
- **The identity e_σ = Σ n_i a(χ_i):**
  - It is a finite input to Corollary 4.7, through Prop. 4.6 (`prop:supply`).
  - It does not by itself prove that the suppliers' Weil classes are algebraic: that needs Lemma 4.3 (Schoen) and Lemma 4.4.
  - Nor does it prove that Prop. 4.6's correspondence argument is valid (the use of Milne's theorem, and the nonvanishing in Step 3).
  - Nor does it address dominance, (H1)–(H4), or Theorem A/B.
  - Note also that the paper's proof of Theorem A gets condition (L) from Brauer's theorem (Theorem 5.1); Remark 9.2's explicit identity is offered as additional evidence.
- **Example 9.3:** this check confirms only the numbers and the shape of that one row.
- **Archive comparison:**
  - Agreement shows that the archive's declared numbers are reproducible from its own subgroup/character data. It does not show that those inputs are the only, or the intended, choice.
  - Both computations use GAP. They share the software but not the code.
- **Shape check:** this concerns only the wording of Remark 9.2 and has no bearing on the identity.

Under the paper's hypotheses, this settles only that condition (L) holds for G34 with twenty reflections and σ the reflection representation, through the explicit 84-term identity. Whether the Weil classes of the corresponding eightfolds are algebraic still depends on the unverified Lemmas 4.3/4.4, Prop. 4.6, and Sections 6–8.
