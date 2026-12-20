# AG1 — Blind referee report: Severn, hexagon:2610.00246v3, §§2–3 (set-up), §4 and §7

Reviewer: blind referee 1 (worker ag-rev-1). Date: 2026-12-20.
Scope: the packet only (set-up of §§2–3, §4 complete, §7 complete, Theorem A). Assumed given, as the factual note instructs: Prop. 6.3 (discriminant class [-2] on Hur°), Lemma 5.1/Cor. 5.11 (the codifferential has rank 9 at some C_1 ∈ Hur°), and the character identity of Prop. 4.5 exactly as stated, including the claim that the 51 suppliers in it are admissible.

---

## 1. Provenance

**Input packet.** `/tmp/ag-packets/ag1-severn-s4-s7-packet.md`,
sha256 `15f3d3b202f4fae01859a0d958c5ae8adc4b12c89314232573666768a0531d03` (computed at the start of this run; it matches the prefix/suffix given in the assignment). The file is UTF-8 but contains 10 control bytes (NUL, 0x01, 0x10, 0x11), which are the extractor's stand-ins for lost delimiters (big parentheses in Def. 3.2 and Prop. 4.6). I decoded it with python and read it in full (550 lines). No other project file was opened.

**Sources fetched (all on 2026-12-20)**

| # | URL | What was read | Status |
|---|---|---|---|
| S1 | https://www.numdam.org/article/CM_1988__65_1_3_0.pdf | C. Schoen, *Hodge classes on self-products of a variety with an automorphism*, Compositio 65 (1988) 3–32. Full text layer of §§0–3. I rendered journal pp. 19–20 as images to read the displayed formulas of Lemma 2.8 and Sublemma 2.9, which the text layer drops. | fetched, read |
| S2 | https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D00460E4E67FC245D3C2943B5758216E/S0010437X98000682a.pdf/addendum_to_hodge_classes_on_selfproducts_of_a_variety_with_an_automorphism.pdf | Schoen, *Addendum*, Compositio 114 (1998) 329–336, all 8 pages | fetched, read |
| S3 | http://jmilne.org/math/articles/1999aP.pdf | J. S. Milne, *Lefschetz classes on abelian varieties*: the author's posted version, dated "30/12/96; 1/9/97; 21/2/99" and marked "Duke Math. J. 96 (1999), pp. 639-675". Read the Introduction, §1 (definition of S(A)), §2 (types I–IV and summary table) and §3 up to Prop. 3.6 (Lemma 3.1, Thm 3.2). | fetched, read (posted version, not the Duke typeset) |
| S4 | https://sites.unimi.it/vangeemen/cime.pdf | B. van Geemen, *An introduction to the Hodge conjecture for abelian varieties* (LNM 1594): §5 (Lemma 5.2, 5.3–5.11) and Thms 6.11–6.12 | fetched, read |
| S5 | https://arxiv.org/pdf/1402.0973 (v3) | Frediani–Ghigi–Penegini, §2.9 and Theorem 2.10 (Chevalley–Weil) | fetched, read |
| S6 | https://webusers.imj-prg.fr/~pierre.schapira/LectNotes/CatShv.pdf (header date 01/10/2023) | Schapira, *An Introduction to Categories and Sheaves*: Theorem 11.3.6 (base change formula) | fetched, read |
| S7 | https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/hodgeimrn.pdf | C. Voisin, *A counterexample to the Hodge conjecture extended to Kähler varieties*, IMRN 2002: Thm 1.1 and Prop. 3.2 | fetched, read |

Not fetched, so every claim that rests only on them is **UNVERIFIED**: Voisin, *Hodge Theory and Complex Algebraic Geometry II* (§3.3.2 and Thms 3.33, 7.19, 8.26); van Geemen–Verra (arXiv:math/0103111; §§2–4 and 7 do not use it); Fried–Völklein [5]; Birkenhake–Lange [3]; the ATLAS [2]; Landherr's original paper. Web searches served only to locate the URLs of S2, S3, S6 and S7. I did not open or search for the preprint, its Zenodo archive, the companion preprints [17]–[19], or any discussion of the preprint.

**Computations run** (all in `/tmp/ag-rev-1/`)

- `g32.g` and `g32b.g` (GAP 4.14.0, output saved in `g32b.out`). I modelled G = G_32 as C_3 × Sp_4(3), using the character table `CharacterTable("Cyclic",3) × CharacterTable("2.U4(2)")`. This identification follows from the Appendix-A facts quoted in §3.3 of the packet (|G| = 155 520, |Z| = 6, G/Z ≅ PSp_4(3), G' of index 3) once one adds that the Schur multiplier of U_4(2) has order 2. That last fact comes from memory (ATLAS, not fetched), so it is UNVERIFIED. Results, COMPUTED:
  - The faithful 4-dimensional characters with an order-3 class of trace 3+ω are, up to Galois conjugation and C_3-twist, the ρ's. Each has a unique R_1 class and a unique R_2 class (size 40 each). There is a unique order-2 class of trace 0 (size 90), which is the class I. All irreducible characters are Q(ω)-valued.
  - For the class datum (6×R_1, 6×R_2, 1×I), Prop. 3.1 gives m_ρ = 6 and dim Hom_G(ρ, H^0(K_C)) = 3. Also Σ_τ (dim τ)·m_τ = 1 010 882 = 2g, so g = 505 441, which matches the Riemann–Hurwitz count of Lemma 3.6.
  - Counting irreducible τ with m_τ > 0: 44 non-self-dual pairs, 4 quaternionic, 9 orthogonal, and ρ has indicator 0. So X*(T) = Z^44 ⊕ (Z/2)^4, which is exactly the group in the statement of Prop. 4.5.
- `l36.py` (python, exact Fractions). Lemma 3.6 arithmetic: m_ρ = 6, h^{1,0}-multiplicity 3, 2g−2 = 1 010 880, g = 505 441 (COMPUTED). The degree identity of Prop. 4.6, deg Y + deg Γ − 2 dim B = 6, holds identically (spot-checked on random data; it is also immediate algebraically).

---

## 2. Verdict table

| Item | Verdict | One-line justification |
|---|---|---|
| Lemma 2.2 (isogeny invariance; every disc-d Weil-type 2n-fold is isogenous to a fibre) | VALID | ψ* is a K-linear isomorphism on H^1(−,Q), hence on ∧^{2n}_K. Since ψ_*ψ^* = deg ψ, the statement goes both ways. Landherr (CITED via S4 §5.4 and S2 §7) plus commensurability gives the isogeny to a fibre. |
| Prop. 3.1 (m_τ and Chevalley–Weil) | VALID | Euler-characteristic count of parabolic cohomology is correct. The second formula matches FGP Thm 2.10 (S5, CITED). τ versus τ^∨ is immaterial because c_τ = c_τ̄. |
| Def. 3.2 / Lemma 3.3 (A_σ(C), Weil type) | VALID | e is h_V-self-adjoint, so it is Rosati-fixed. H^1(A_σ) ≅ M. Rosati acts on the centre K as complex conjugation. |
| Lemma 3.4 (discriminant constant on a component) | VALID | e, ι and E are flat, so the discriminant is locally constant. |
| Lemma 3.6 (m_ρ = 6, type (3,3), g = 505 441) | VALID | COMPUTED (GAP and Fractions); see §1. |
| §4.1 / Def. 4.1: P_χ, F_χ, V_t, h = 2q−2+s, W_{F_χ}⊗C = ⊕ det V_t | VALID | π_χ is a central, Rosati-stable idempotent of Q[H']. The formula h = 2q−2+s is Schoen Lemma 1.5 (S1, CITED). The eigenspace decomposition is correct. |
| §4.1: double cosets, local monodromy, "data depend only on G and the C_j", admissibility | VALID | Standard. Conjugating g_j only relabels double cosets. χ is a class function on H', so the exponents are well defined up to (Z/m)^× and order. |
| Lemma 4.2 (Schoen ⇒ W_{F_χ}(P_χ) algebraic) | **GAP (repairable)** | The quotes of Thm 2.0, Cor. 3.1, the r = 0 case and the gcd > 1 local model check against S1. But the proof says Schoen's own Sublemma 2.9 suffices except when "every exponent is m/2 and 4\|m". In fact Schoen's Sublemma 2.9 kills only characters of order p, so for every composite m with r > 0 it does not give Lemma 2.8. The paper's Lemma 4.3 is stated and proved in full generality, so citing it for all r > 0 repairs the step. |
| Description of Schoen's Sublemma 2.9 (text before Lemma 4.3) | **FALSE (as a description of [15]; harmless to the result)** | Schoen's displayed conclusion is H^*(F_i)^{Z/m} ≃ H^*(F_i)^{Z/(m/p)}. This excludes characters of order p, not primitive characters of Z/m when m is composite (§3.1). |
| Lemma 4.3 (vanishing of the primitive part of H^*(F_i)) | VALID | Finite pushforward plus Schoen's Lemma 2.5 local form show the χ-part on E_i is j_!L. The geometry of E_i (two disjoint sections, whole fibres) follows from Schoen's transversality (S1, CITED). Proper base change is S6 Thm 11.3.6 (CITED). H^*_c(C^×, L) = 0 for L of nontrivial monodromy. The prime is used nowhere else in Schoen §2 (CITED). |
| §4.2: U(C) = ∏GL × ∏O × ∏Sp, T, X*(T), a(χ), det V_χ is an eigenline | VALID | Schur's lemma plus the alternating cup product. The abelianization of O(n,C) is Z/2 for n ≥ 1. X*(T) = Z^44 ⊕ (Z/2)^4 (COMPUTED). |
| Lemma 4.4 and the 3 \| m remark | VALID (typo-level slip) | The proof should read ⟨τ, χ^t⟩ = ⟨τ^{γ^{-1}}, χ⟩. This is harmless because γ and γ^{-1} both fix or both move ω. If 3 ∤ m then a(χ) = 0 on the free coordinates, so the sign bookkeeping holds for every m. |
| Prop. 4.6 step 1: choice of y_i, B, Y | VALID | Lemma 4.2 (as repaired) and h_i > 0 give W_{F_i}(P_i) ≠ 0, spanned by algebraic classes. |
| Prop. 4.6 step 2: Z_i, Γ and its U(C)-invariance (signs t_i, order-2 coordinates) | VALID | The character of Z_i is −t_i a(χ_i) on the free part and a(χ_i) on the Z/2 part. The total is e_ρ − Σ n_i a(χ_i) = 0, and on the Z/2 part Σ\|n_i\| a ≡ Σ n_i a = 0. |
| Prop. 4.6 step 3: degrees | VALID | deg Y + deg Γ − 2 dim B = 6 (checked). |
| Prop. 4.6 step 4: ι_0, π, π∘ι_0 = [N_0], U-equivariance of π^* | VALID | Each e_{X'} is an idempotent of Q[G], so N_0e_{X'}∘incl = [N_0] on X'. |
| Prop. 4.6 step 5: S(J(C)) ⊆ U; Milne Thm 3.2 and Lemma 3.1; Γ algebraic | VALID | Milne's S(A) is the full, possibly disconnected group {γ ∈ C(A): γ^†γ = 1}, the "largest algebraic subgroup of Sp(e^D) whose elements commute with the endomorphisms". Thm 3.2 is stated for that group, and the quote is verbatim (S3, CITED). Invariance under all of U(C) implies invariance under S(J(C))(C). ι_0^*π^*Γ = N_0^{deg Γ}Γ. |
| Prop. 4.6 step 6: nonvanishing of the contraction (c_{i,t} ≠ 0) | VALID | W_{F_i} is a 1-dimensional F_i-space, and a nonzero rational vector has a nonzero component at every embedding. Products with Z_i of components t ≠ t_i vanish because ∧^{2h} of an h-dimensional V_t is 0. |
| Prop. 4.6 step 7: w̄ and rational descent | VALID | Replacing t_i by −t_i gives character −e_ρ + Σn_i a = 0. Then (Z⊗C) ∩ H^6(A,Q) = Z. |
| Lemma 7.1 (M_alg is a countable union of closed algebraic subsets) | VALID | Standard relative-Hilbert-scheme argument, self-contained as written. The citations to Voisin's book are UNVERIFIED (not fetched) but not needed. |
| Theorem 7.2 | VALID | Submersion gives an open image, the quotient map is open, the isogeny step uses Lemma 2.2, then Baire category and irreducibility of M finish. No variational Hodge conjecture is used. |
| Proof of Theorem A | VALID (conditional on the three assumed inputs) | Prop. 4.6 holds on all of Hur ⊇ Hur°. Prop. 6.3 and Cor. 5.11 (assumed) supply the remaining hypotheses of Thm 7.2 with S = Hur°. |

---

## 3. Line-level discussion

### 3.1 Lemma 4.2 and the account of Schoen's Sublemma 2.9 — GAP (repairable) / FALSE description

**Packet lines.** In the proof of Lemma 4.2:

> `When every exponent ism/2 and 4|m, one step of Schoen’s proof is replaced by Lemma 4.3.□`

and before Lemma 4.3:

> `Schoen’s Lemma 2.8 reduces to the statement that no primitive character of Z/moccurs inH ∗(Fi,C) [15, p. 18], which he proves (Sublemma 2.9, p. 19) by choosing a primep|msuch that theZ/p-quotient ofC ′ →Xis ramified overb 2i−1. When every exponent ism/2 and 4|m, no such prime exists:`

**What Schoen actually proves (S1, journal pp. 18–19, read from the rendered page images).**

- The reduction is accurately quoted (p. 18): "To prove the lemma it suffices to show that no primitive G̃/G-character appears in the decomposition of the representation H^n(F_i, C)."
- Schoen then picks p | m with π_p ramified over b_{2i−1}. He lets F̄_i be the quotient of F_i "by the unique index p subgroup of G̃/G". Sublemma 2.9 states that κ^*: H^·(E_i) → H^·(F̄_i) is an isomorphism. The concluding display on p. 19 reads
  H^·(F_i, C)^{Z/m} ≃ H^·(E_i, C) ≃ H^·(F̄_i, C) ≃ H^·(F_i, C)^{Z/(m/p)}, "from which (2.8) follows."
- The last term consists of the invariants of the subgroup of order m/p. The equality therefore says only that no nontrivial character trivial on that subgroup occurs, i.e. no character of order p.
- When m = p is prime, that is every primitive character and Lemma 2.8 follows. This covers Schoen's own application (m = 3, r = 0, Thm 3.2).
- When m is composite, the primitive characters have order m ≠ p and the display says nothing about them. For composite m and r > 0, Schoen's text does not establish Lemma 2.8, whether or not a suitable prime exists.

**Consequences for the packet.**

- The description quoted above is inaccurate: the failure is not confined to "every exponent m/2 and 4|m". It affects every ramified supplier (r > 0) with composite m. By the remark after Lemma 4.4, Table 1 uses m ∈ {3, 6, 12, 15}; Table 1 itself is not in the packet.
- So the proof of Lemma 4.2 as written leans on Schoen's unmodified Lemma 2.8 for any ramified supplier with m ∈ {6, 12, 15} outside rows 13–15, and for those suppliers that step is incomplete in [15].
- The gap is **repairable, and in fact already repaired inside the paper**. Lemma 4.3 is stated and proved "for every i ≤ r and every primitive character χ of Z/m", and it concludes "Hence Theorem 2.0 and Corollary 3.1 of [15] hold under their stated hypotheses, without the choice of a prime in Sublemma 2.9". Its proof (§3.2 below) is correct for every m and every simple tuple.
- Required fix (one sentence): in the proof of Lemma 4.2, invoke Lemma 4.3 for every supplier with r > 0, not only those with all exponents m/2 and 4|m, and correct the account of Sublemma 2.9.
- The conclusion of Lemma 4.2 holds for every admissible supplier.

**Other quotes in Lemma 4.2, checked against S1.**

- Theorem 2.0 (p. 11) is quoted correctly. Hypotheses: C irreducible, smooth and projective; Z/m ↪ Aut(C), m > 1; h even; (Z/m)^×-orbit simple. Conclusion: U ⊂ H^h(C^h) is generated by fundamental classes of algebraic cycles. CITED.
- Corollary 3.1 (p. 24) is quoted correctly. §3 begins "Let m be an integer greater than two". B is "the image of the composition, P, of all elements Σ_{t∈H}(Id − t) … as H ranges over the non-zero subgroups of Z/m". U' is Weil's ∧^h_K-substructure. CITED. Identifying U' with W_{F_χ} of the primitive part of J(C') ~ P_χ is VALID.
- No coprimality hypothesis appears. §1 (p. 10) treats d_i = gcd(α_i, m) through "the normalization of y^{m/d_i} − w^{α_i/d_i} = 0". In §2, 1 ≤ α_j ≤ m−1 and α_{2i−1} ≡ −α_{2i}. Lemma 2.2/2.5 give the local form v^m = unit·∏ s_j^{α_j} with arbitrary exponents. CITED.
- The case r = 0: "the simplicity hypothesis is automatically satisfied if r = 0 or 1" (p. 12). Also (p. 13): "Let P_0 = P_∞ = P_{−∞} ⊂ S^{2q−2}X. Since β_0 is étale, P_0 splits into m connected components", with Lemma 2.6 "first case". With no blow-ups, Lemma 2.8 is not needed. CITED, VALID.
- Polarization (Addendum, S2): the Addendum says "A hypothesis regarding the polarization should have appeared in the statement of [Sch, Theorem 3.2]". That concerns Schoen's application to 4-folds via moduli, i.e. matching the Hermitian discriminant. Thm 2.0 and Cor. 3.1 are statements about the specific B ⊂ Alb(C) and involve no polarization hypothesis, so Lemma 4.2 is unaffected. Severn handles the issue the Addendum raises in §7 through the discriminant hypothesis (Prop. 6.3 plus Landherr). VALID.

### 3.2 Lemma 4.3 — VALID (sentence by sentence)

1. `Sinceβ i is finite,H ∗(Fi,C) χ =H ∗(Ei,(β i∗C)χ|Ei)`. For finite β, R^qβ_* = 0 for q > 0, and (β_*C)|_{E_i} = (β|_{F_i})_*C by base change. Taking χ-parts is exact. VALID.
2. Stalks are permutation modules on fibres, and the χ-part of C[Z/m / Stab] is nonzero iff χ|_Stab = 1. A primitive χ is faithful, so the χ-part is nonzero iff the stabilizer is trivial. VALID.
3. `By Schoen’s Lemma 2.5,E i is not a branch divisor ofβ i: its multiplicity in the branch locus isα 2i−1 +α 2i ≡0 (modm).` S1 p. 15: "The exceptional divisor for each blow up, ρ_t, has multiplicity α_{2t−1} + α_{2t} = m in the total transform of the branch locus … Thus the exceptional divisor does not contribute to the branch locus of β_i". CITED.
4. `onE i the sheaf (βi∗C)χ isj !L`. By Lemma 2.5, near any x the cover is the normalization of v^m = unit·∏_{j∈J} s_j^{α_j}, with J the set of S_{j,i} through x.
   - Over U_i (J = ∅) the cover is étale, so stabilizers are trivial and the χ-part is a rank-one local system.
   - On S_{j,i} the stabilizer contains the generic inertia of S_{j,i}, of order m/gcd(α_j, m) > 1, because fixed loci are closed. So the χ-part vanishes there.
   - A sheaf that is locally constant of rank one on the open U_i and has zero stalks on the closed complement equals j_!(its restriction).
   - The meridian monodromy around S_{j,i} is the image of α_j, so χ of it is ≠ 1 by faithfulness.
   - Earlier exceptional divisors E_k (k < i) are not branch divisors, so L extends across them.
   VALID.
5. Geometry of E_i. Schoen (S1 p. 14): "each S_{j,i} is non-singular and the intersection ∩_{j∈J} S_{j,i} is transverse". Sublemma 2.9's proof (S1 p. 19) says "The two disjoint sections of the P^1-bundle … given by E_i ∩ S_{2i−1,i} and E_i ∩ S_{2i,i}" and that the rest of the branch locus is R = (ρ_i|_{E_i})^{-1}(ℛ), i.e. whole fibres. This is the standard fact: a smooth divisor transverse to the centre K meets E = P(N_K) in p^{-1}(D ∩ K), and the two divisors cut out K have strict transforms meeting E in the disjoint sections P(N_{K/D_1}) and P(N_{K/D_2}). CITED and VALID.
6. Restriction commutes with j_! (ι_k^* j_! = (j_k)_! ι'^*). The fibrewise dichotomy holds: a fibre either lies in some S_{j,i} with j ≠ 2i−1, 2i, or is disjoint from all of them. A fibre meets each of the two sections transversally once, so Π_k ∩ U_i ≅ C^×, with meridian monodromy χ(α_{2i−1}) ≠ 1. Then H^*_c(C^×, L) = 0, since H^0_c = 0, H^2_c is dual to H^0(L^∨) = 0, and χ_c(C^×) = 0. VALID.
7. Proper base change: S6, Thm 11.3.6, (Rf_!F)_y ≃ RΓ_c(f^{-1}(y); F|_{f^{-1}(y)}). With p proper, Rp_* = Rp_! and Γ_c = Γ on compact fibres. Hence Rp_* j_!L = 0, and by Leray H^*(E_i, j_!L) = 0. CITED, VALID.
8. "The rest of Schoen's proof is unchanged." In S1 §2 the prime p appears only in the proof of Lemma 2.8 and in Sublemma 2.9. Lemmas 2.2–2.7, the choice of P_0, the splitting of β_r^{-1}(P_r) into m components, the cycles z_χ = Σχ(−t)δ(t)^*Q, the Gysin argument and Lemma 1.2 work for any m. The positive-characteristic part uses only "char k prime to m" and is irrelevant over C. VALID.
9. Remark: the last line, "This uses only α_{2i−1} ≢ 0 (mod m)", omits that faithfulness of χ and Lemma 2.5 (simplicity) are also used. Both are available. Cosmetic.

### 3.3 §4.2 and Lemma 4.4 — VALID

- The structure of U(C) is correct: Schur's lemma, cup product alternating, the multiplicity form is the opposite parity of the form on τ. Abelianization: GL/SL = C^× via det; Sp(n,C) is perfect; [O(n),O(n)] = SO(n) for every n ≥ 1, with O(2)/[O(2),O(2)] = Z/2 since rotations are commutators. So X*(T) = Z^{pairs} ⊕ (Z/2)^{quat} (COMPUTED: 44 and 4 for this class datum).
- U preserves V_χ, and det V_χ has character det(g_τ)^{⟨τ,χ⟩}·det(g_τ)^{−⟨τ̄,χ⟩} on a pair and det(g_τ)^{⟨τ,χ⟩} on a quaternionic τ. VALID.
- Lemma 4.4, line `⟨τ| H ′, χt⟩=⟨τ γ|H ′, χ⟩`: applying γ to the integer ⟨τ, χ⟩ gives ⟨τ^γ, χ^t⟩ = ⟨τ, χ⟩, so the correct identity is ⟨τ, χ^t⟩ = ⟨τ^{γ^{-1}}, χ⟩. Since γ^{-1} fixes ω iff γ does, the conclusion is unchanged. Typo-level; no label change.

### 3.4 Prop. 4.6 — VALID (all steps)

- **Invariance.** The top cohomology of P_i is U-invariant, as the packet asserts. Independently, the characters of det V_{i,t} sum to zero: when 3 | m there are equally many t fixing and moving ω, and φ(m) is even for the Z/2 part. So Z_i has character −t_i a(χ_i) (free part) and a(χ_i) (Z/2 part). ρ has Frobenius–Schur indicator 0 (COMPUTED), so e_ρ has no Z/2 component, and the identity forces Σ n_i a(χ_i) ≡ 0 on (Z/2)^4. VALID.
- **Milne.** S3 §1: "S(A)(R) = {γ ∈ C(A) ⊗_k R | γ^†γ = 1}. Thus, for any ample divisor D on A, S(A) is the largest algebraic subgroup of Sp(e^D) whose elements commute with the endomorphisms of A. … It is a reductive group (not necessarily connected)". §3: "Theorem 3.2. For any abelian variety A over Ω and integer r ≥ 0, the k-algebra H^*(A^r)^{S(A)} is generated by divisor classes." Fixed vectors are those fixed by G(k^al) (start of §3), and Lemma 3.1 states (V^G)⊗k^al = (V⊗k^al)^{G_{k^al}}.
  - So Milne's group is the full, possibly disconnected centralizer, and the theorem is stated for it. Murty's identity-component version would fail for type-III factors, which is why the full group matters.
  - The packet's use is exact: Q[G] ⊆ End^0(J(C)) gives S(J(C)) ⊆ U, and invariance under all of U(C), including the O(M_τ) components via the Z/2 bookkeeping, implies invariance under S(J(C))(C).
  - The diagonal action on H^*(A^r) is as in S3 §3. CITED, VALID.
- **Contraction and descent.** Verified in the table. The only coefficients introduced are c_{i,t_i} ∈ C^×, N_0^{deg Γ} and signs, which is harmless because the final step works over Q.

### 3.5 §7 — VALID; no variational Hodge conjecture or other unproved deformation statement

- **Lemma 7.1.**
  - Relative Hilbert schemes of a projective abelian scheme are projective over M. There are countably many Hilbert polynomials, each with finitely many components, and finitely many components of each finite fibre product, so the indexing set is countable.
  - T̃ → M is proper, so its image is closed. Fibre classes of a flat family over the smooth connected T̃ form flat sections. The condition g^*W ⊆ F is invariant under parallel transport, hence holds everywhere or nowhere on T̃.
  - Conversely, at an algebraic point the tuple of subvarieties lies on a component T, and the resolution T̃ → T is surjective, so T is good.
  - VALID. The proof is self-contained; the pointers to Voisin's book are UNVERIFIED (not fetched).
- **Theorem 7.2.**
  - Landherr on the flat Hermitian local system over a simply connected polydisc gives the period map Φ: Δ → H_3. Rank 9 = dim H_3 (assumed) makes Φ a submersion, so Φ(Δ) contains a ball. The quotient map H_3 → M is open; it is a covering because Γ(ℓ) is torsion-free and acts properly.
  - Lattice commensurability gives a K-linear isogeny, and Lemma 2.2 then shows M_alg contains a nonempty open set.
  - M_alg is a countable union of closed algebraic subsets, so by Baire one of them has nonempty interior, and a closed algebraic subset of the irreducible M with interior is M.
  - Lemma 2.2 again finishes. VALID.
- **What §7 assumes.** It uses only (a) the assumed rank-9 statement at one point, (b) the assumed discriminant −2 on Hur°, and (c) the unconditional Hilbert-scheme/Baire argument. It does **not** assume the variational Hodge conjecture: algebraic cycles are produced at every point of M by specializing the universal subschemes over the good components, not by deforming a class.
- **Proof of Theorem A.** Prop. 4.6 holds for every C ∈ Hur, hence on Hur°. Lemma 3.6 gives Weil type. Prop. 6.3 and Cor. 5.11 are assumed. VALID conditionally.

### 3.6 Minor points that do not affect correctness

- Prop. 3.1: the local system "attached to τ" computes Hom_G(τ^∨, H^1(C)) under one convention. This is harmless because c_τ = c_τ̄ and m_τ = m_τ̄.
- Lemma 2.2/§2.1: [20 §5.4] gives Landherr's diagonal normal form with a ∈ Q_{>0}; the isometry classification follows at once. The same statement is in S2, item 7, citing Deligne–Milne p. 50. CITED.
- [20 §5.11] uses Γ ⊂ SU(n,n). The packet's Γ(ℓ) is in the unitary group. For ℓ ≥ 3 both give smooth quasi-projective quotients; the Addendum S2 §12 makes the same construction citing Baily–Borel and Chai.
- The Table-1 facts quoted in §4 are UNVERIFIED here because Table 1 is not in the packet: "Six rows of Table 1 are unramified", the three m = 12 rows with exponents 6, and m ∈ {3, 6, 12, 15}. They do not affect the logic, since Lemma 4.3 is general and Lemma 4.4 handles every m.

---

## 4. Sanity barriers

**Where projectivity (algebraicity) is used**

1. J(C), P_χ and A_ρ(C) are abelian varieties, i.e. polarized. The principal polarization E is used in Def. 3.2/Lemma 3.3 (Rosati involution, Weil type), in the definition U ⊂ Sp(H^1(C,Q), E), and in Lemma 3.4.
2. Schoen's construction (Lemma 4.2/4.3) lives on symmetric products of projective curves: linear systems P_0, blow-ups, algebraic subvarieties Q of W_r, Gysin maps. Cor. 3.1 uses Lieberman's algebraic inverse of hard Lefschetz with respect to the canonical polarization of Alb(C) (S1 p. 25).
3. Milne's S(A) is defined through an ample divisor D (Sp(e^D)), and his divisor classes are algebraic. On a non-polarizable torus neither the group nor the theorem is available (S3 §1).
4. §2.1 and Lemma 2.2: M parametrizes *polarized* Weil-type Hodge structures. Landherr is applied to the Hermitian form H built from the polarization E.
5. Lemma 7.1 needs a relatively ample line bundle, relative Hilbert schemes projective over M, and closed images of proper maps. Thm 7.2 needs M irreducible algebraic and uses Zariski-closedness against Euclidean interior.

**Why the argument does not reach non-projective tori or compact Kähler manifolds.** Voisin (S7, Thm 1.1) gives a 4-dimensional complex torus of Weil type with a nontrivial degree-4 Hodge class and c_2(F) = 0 for every analytic coherent sheaf F; for a general such torus NS(X) = 0 (S7, Prop. 3.2). The same phenomenon is expected for Weil-type 6-dimensional tori [INFERENCE; not checked]. None of this conflicts with the packet:

- A non-polarizable Weil-type torus has no polarization E. It defines no point of M and cannot be K-isogenous to a fibre of A → M, because an isogeny preserves projectivity. So Lemma 2.2's second statement and Theorem 7.2 do not apply to it.
- In the moduli of Weil-type tori, the polarizable members form a countable union of proper analytic subsets (S7 §3 argues exactly this way). So an "open set ⇒ everything" argument run inside M never reaches a non-algebraic member.
- The Hilbert-scheme step has no proper analytic analogue over a non-projective family: Douady spaces are not proper over the base.
- Milne's invariant-theoretic step needs an ample divisor.
- Every cycle the argument produces is a rational combination of subvarieties of projective varieties. Voisin's tori have no positive-dimensional proper analytic subvarieties when simple (S7 §3).

**Where rational coefficients are used, and why no integral statement follows**

1. Lemma 2.2 uses ψ_*ψ^* = deg ψ, i.e. divides by deg ψ. Thm 7.2 uses isogenies N_1 m.
2. Schoen's cycles z_χ have cyclotomic coefficients and Cor. 3.1 uses a rational inverse Lefschetz correspondence.
3. Milne's theorem is a statement about Q-algebras of invariants; Lemma 3.1 is needed to pass to C.
4. Prop. 4.6 divides by N_0^{deg Γ} and by ∏ c_{i,t_i}^{|n_i|}, where c ∈ C^×, and the final descent compares Q-dimensions.
5. Lemma 7.1 works with "rational combination[s] of classes of such subschemes".

The output is therefore W_K(A) ⊆ Q-span of algebraic classes: every integral Weil class has some nonzero integral multiple that is a Z-combination of cycle classes. Nothing is said about the class itself, about torsion, or about denominators, so no integral Hodge statement follows. The general failure of the integral Hodge statement (Atiyah–Hirzebruch, Kollár) is mentioned in a search-result snippet of a Voisin 2025 paper but was not fetched or checked: UNVERIFIED and not needed for this point.

---

## 5. Overall verdict

Conditional on the three assumed inputs (Prop. 4.5 exactly as stated, including admissibility of its 51 suppliers; Prop. 6.3; rank 9 at a point of Hur°), §4 and §7 together with the set-up of §§2–3 establish the following:

> For K = Q(√−3), the Weil classes W_K(A) = ∧^6_K H^1(A, Q) of every polarized abelian sixfold A of Weil type for K whose Hermitian discriminant is −2 in Q^×/Nm K^× are spanned over Q by classes of algebraic cycles. In particular this holds for A_ρ(C), for every C ∈ Hur.

There is one defect, a **repairable GAP in the proof of Lemma 4.2**:

- The paper attributes to Schoen's Sublemma 2.9 more than it proves. For composite m it excludes only order-p characters (Schoen's display on p. 19).
- The paper also limits the use of its own Lemma 4.3 to suppliers with all exponents m/2 and 4|m.
- Lemma 4.3 is correct and fully general, so the repair is a one-sentence change: use Lemma 4.3 for every supplier with r > 0.
- With that change, Lemma 4.2 holds for all admissible suppliers, whatever Table 1 contains.

There are no FALSE mathematical steps in the chain. The only FALSE item is the description of [15]'s Sublemma 2.9. §7 uses no variational Hodge conjecture or other unproved deformation statement. The cited statements of Schoen, the Addendum, Milne, van Geemen, FGP and Schapira were checked against fetched texts and are used correctly. The citations to Voisin's book are UNVERIFIED, but the §7 arguments are self-contained.

Overall correctness of §4 + §7 (conditional): **correct after the one-line repair of Lemma 4.2's proof**.

**Confidence: 0.80.** The residual uncertainty is mainly:

- my reading of Schoen's p. 18–19 diagrams and transversality claims from scans;
- the unverified Table-1 data;
- whether the parts of Schoen's §2 that I accepted as cited (Lemma 2.3/2.4/2.6 and the Gysin argument) work for every simple tuple with composite m and q = 0. I found no use of primality there, but did not re-derive them.
