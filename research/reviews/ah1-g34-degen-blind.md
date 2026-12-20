# AH1 — Blind referee report: Severn G34 preprint (hexagon:2610.00387v2), maximal-degeneration (dominance) step

Reviewer: blind referee 3 (scratch dir /tmp/ah-rev-3/). Date: 2026-12-20.
Scope: §7 (Prop. 7.1, Lemma 7.2), §8 (setting, Lemmas 8.1–8.4, Prop. 8.5, Remark 8.6), §6 (Lemma 6.1, Thm 6.2), §9 (Lemma 9.1, proof of Theorem A), Appendix A data and (H1)–(H4).
Corollary 4.7 / Theorem 5.1 (condition (L), the cycles) are ASSUMED as instructed (packet note (b)1) and are not audited here.

## 1. Provenance

**Packet.** `/tmp/ah-packets/ah1-g34-degen-packet.md`, sha256 `f365e6690f7444976349687be3ba3dfce0bd91efacf1a2eeaababd0b1f6e92eb` (checked; matches f365e669…92eb). Read in full.
**Packet erratum (orchestrator).** The PDFKit text layer of Appendix A (pp. 28–29) is unreliable. I used the rendered page images `/tmp/ah-packets/g34-pages/g34-page-27.png`, `-28.png`, `-29.png` (same PDF, sha256 ee285c82…cccb4) for every number from Appendix A: the roots (p. 27), the table, the basis b5–b8 and the Gram matrix S (p. 28), and the seventeen 4×4 blocks X_j (p. 29). Note: in the text layer, rows 3 and 4 of X3, X4, X5, X6, X7, X8 and X15 are swapped, and the basis table is scrambled. The images agree exactly with my recomputation (§1.3). All comparisons below use the images. The roots in the text layer agree with the image of p. 27.
I did not open the preprint, its supplementary files (check_g34.py, g34_data.json), or any other Severn preprint.

**Sources fetched (2026-12-20).**
| Source | URL | Used for | Status |
|---|---|---|---|
| W. Schmid, Invent. Math. 22 (1973) (scan) | https://webhomes.maths.ed.ac.uk/~v1ranick/papers/schmid.pdf (sha256 26f446e0…4836) | (4.12) Nilpotent Orbit Theorem, read from page images pp. 232–233: holomorphic locally liftable map on Δ*^l×Δ^{k−l}, commuting monodromies γ_i, unipotent parts with logs N_i, Ψ = exp(−Σ z_i N_i)Φ̃ extends holomorphically to Δ^k | CITED |
| M. Dettweiler, S. Wewers, "Variation of parabolic cohomology and Poincaré duality", arXiv:math/0411119 | https://arxiv.org/pdf/math/0411119 | Thm 1.3: the monodromy of W = R^1π_*(j_*V) is η(γ) = Φ̄(g,φ(γ))·Ψ̄(g,χ(γ)), i.e. the braid action on parabolic cocycles (formula (9)) composed with a coefficient twist; Thm 2.5: an explicit cocycle formula for the cup product (similar in shape to Lemma 7.2) | CITED |
| B. van Geemen, CIME notes | https://sites.unimi.it/vangeemen/cime.pdf | Lemma 5.2 (H Hermitian, signature (n,n), det H ∈ Q*/Nm K* an isogeny invariant), 5.4 (Landherr normal form), 5.10, Thm 6.11 | CITED |
| Alexeev–Donagi–Farkas–Izadi–Ortega, arXiv:1507.05710v3 | https://arxiv.org/pdf/1507.05710v3 | §4 (Thm 4.9, 4.11, Cor. 4.12, Remark 3.5): the same strategy (doubled reflection tuple, maximally degenerate point of M̄_{0,24}, linear independence of the monodromy logarithms ⇒ dominance) | CITED (for "same method") |
| Cattani–Kaplan–Schmid, Ann. of Math. 123 (1986) | JSTOR only (paywalled) | [5, (1.15)], [5, (4.5)] | UNVERIFIED (not fetched) |
| Knudsen 1983, Harris–Mumford 1982, Fried–Völklein 1991, Clemens 1977, Voisin HTCAG II, Brosnan arXiv:2609.14169, DW Israel J. 2006 | not fetched (Knudsen download returned HTML) | §8 setting, Remark 8.6, Lemma 6.1 | UNVERIFIED |

**Computations (all exact; Q(ω) arithmetic with Python Fractions; GAP 4.14.0).** Scripts are in /tmp/ah-rev-3/:
`kfield.py` (field K = Q(ω) and linear algebra), `recompute.py` (V_par, S), `part2.py` (twists, T_j, N_j, (H1)–(H4), X_j), `part3.py` (reconstructs b5–b8 and the Gram matrix), `part4.py` (pants, half-twists), `printed_check.py` (printed-level check from the page images), `g34.g` (GAP), and the monodromy-sampling scripts `part5–part11.py`, `s3test*.py`, `gen_g34.py`, `hyptest.py`.
Outputs (COMPUTED):
- GAP: the ten reflections in the printed roots generate a group of order 39191040 with centre of order 6. All ten are involutions and lie in one conjugacy class. The reduction at p = (7, ω−2) is absolutely irreducible (MTX.IsAbsolutelyIrreducible = true).
- The product of the tuple is 1. The parabolic cocycles have dim 14, the coboundaries dim 6, so dim_K V_par = 8. The Lemma 7.2 form S kills coboundaries in both slots, is skew-Hermitian, has rank 8, and h = √−3·S has signature (4,4).
- For all 17 curves, k_j, m_j = 1 and rk N_j match the table. (T_j − 1)^2 = 0, and every T_j is S-unitary.
- (H1): N_j N_k = 0 for all j, k.
- (H2): Σ im N_j has K-dimension 4 and equals ⟨b1,…,b4⟩. It is totally isotropic for S and killed by every N_j.
- (H3): every D X_j is Hermitian, and the signatures match the table exactly. Σ_j D X_j has signature (0,4,0).
- (H4): the Q-span of the N_j has dimension 16.
- From the printed upper-right block diag(3,1,1,3) of S, the classes b5–b8 mod I are determined. The unique cocycle representatives supported on positions {1,3,5,7,10,12,14,16,18,20} coincide entry by entry with the basis table on p. 28. Their full Gram matrix coincides with the printed S on p. 28, lower-right block included.
- The recomputed X_j equal the printed X_j (p. 29 image) exactly, for all 17. The printed-level check run on the transcribed images reproduces (H1)–(H4) and the table.
- Remark 8.6: all 18 pairs of pants have dim H^1_par = 0.

## 2. Verdict table

| Item | Verdict | One-line justification |
|---|---|---|
| Prop. 7.1 (H ~ rational multiple of h or h̄; same discriminant) | VALID | Steps 1–4 are standard: Schur gives T = h_V⊗ψ; the comparison is K-linear or K-antilinear; c = c̄ ∈ Q*; c^8 det h ≡ det h mod norms; and det h̄ = det h. Only needed for splitness, and splitness also follows without it (see §4). |
| Lemma 7.2 (cocycle formula for S) | GAP (repairable; inessential) | The proof is compressed. Exactly: "By unitarity this equals−S(b,a)" is asserted without the computation. COMPUTED consistency: S is skew-Hermitian, kills coboundaries, is nondegenerate of signature (4,4), and is invariant under ~400 computed monodromies. Uniqueness of the invariant form was NOT established. The conclusions of §8 do not need Lemma 7.2 (see §4). |
| §8 setting (twists, return powers, pullback formula, unipotence, N_j) | VALID | The pullback formula is u∘τ for τ(ℓ_i) = γ_c ℓ_i γ_c^{-1} (I re-derived it). It agrees with DW Thm 1.3 (CITED) up to the global inverse/sign convention. The table data are COMPUTED. |
| Lemma 8.1 (local system = R^1π̄_*(j_*L′); monodromy = braid pullback ∘ σ(h_β)) | VALID | Leray plus exactness of the σ-multiplicity functor; the monodromy formula is DW [8] Thm 1.3 (CITED). For a fixed tuple, h_β is central, so σ(h_β) is a scalar in μ_6. |
| Lemma 8.2 (NC boundary point; after base change unipotent with log εc_jN_j, common ε) | VALID (citations UNVERIFIED) | The local π1 of (Δ*)^17 is Z^17, generated by the commuting twists. The stabilizer of g contains ⊕k_jZ, so a Kummer base change trivializes the local Hurwitz cover. The plumbing argument for a common sign is heuristic. However, the common sign is forced anyway: (H3) plus Schmid's polarization of each single N_j (see §4). |
| Lemma 8.3 (limit is Hodge–Tate; V = I_C ⊕ F^1_0) | VALID (one citation UNVERIFIED) | Linear algebra is correct. The positive combination of semidefinite forms of one common sign vanishes only on I. The cited "[5, (4.5)]" (polarized MHS for every N in the open cone) was not fetched. The step can be replaced by restricting to the one-variable curve z_j = a_j z (positive integers a_j) and using Schmid's one-variable theory. |
| Lemma 8.4 (logarithms span T_{F_0} H_n) | VALID | n_I ≅ {Hermitian forms on V/I} has Q-dimension n² = 16. Its complexification is ≅ Hom(V_C/I_C, I_C). X ↦ X·F_0 is injective because X kills I and F^1_0 ∩ I_C = 0. I checked every step. |
| Prop. 8.5 (dominance and split discriminant) | VALID | Correct use of Schmid (4.12) (CITED; hypotheses checked: polarized VHS on (Δ*)^17 after base change, commuting unipotent monodromies). Derivative columns M_j·ψ(u) + 2πi u_j ∂ψ/∂u_j → M_j·F_0. A nonzero 16×16 minor persists for small u, so rank 16 holds at interior points. Splitness: I is a K-Lagrangian. |
| Remark 8.6 | VALID as context (not used) | COMPUTED: the parabolic cohomology of every pair of pants vanishes. The Clemens–Schmid and Brosnan statements are UNVERIFIED; the proof does not use them. |
| Lemma 6.1 (M_alg is a countable union of closed algebraic sets) | VALID (book citation UNVERIFIED) | Self-contained relative-Hilbert-scheme argument. Images of proper maps are closed; flat families give flat classes; on connected T the inclusion W ⊆ F is all-or-nothing. |
| Thm 6.2 (dominant component ⇒ all fibres; isogeny; Baire) | VALID (given Cor. 4.7 and Lemma 2.2) | The submersion at C_1 gives an open ball, and the isogeny Nµ is correct. Baire on an open set, then irreducibility of M, then Lemma 2.2. |
| Lemma 9.1 (m_σ = 8, Hodge numbers (4,4)) | VALID | c_σ = 1 and age = 1/2 for each reflection: −12+20 = 8 and 20·½−6 = 4. Chevalley–Weil sign checked on the hyperelliptic case. |
| (H1)–(H4) check | VALID (COMPUTED, both levels) | Recomputed from the roots, tuple and curves. Printed S, b5–b8 and X_j (page images) match exactly. |
| Proof of Theorem A | VALID, conditional on Thm 5.1/Cor. 4.7 (assumed) and on the open item O1 below | Dimension 17 ≥ 16; the curves form a pants decomposition (checked: a laminar family of 17 intervals, 18 pants); Prop. 8.5 gives dominant and split; then Thm 6.2. |

## 3. Variational Hodge conjecture / specialization; sanity barriers

- **No VHC.** The degeneration step does not assume the variational Hodge conjecture or any unproved deformation or specialization statement. It does not transport any cycle or cohomology class through the degeneration. The boundary point is used only to compute the rank of the period map at nearby interior points (Prop. 8.5, via Schmid's nilpotent orbit theorem). The Lagrangian I is a subspace of V_par at an interior point, so splitness also comes from an interior fibre.
- **Spreading.** Algebraicity is first obtained directly on an open set of M: Cor. 4.7 holds at every C ∈ Hur, plus isogeny. It then extends to all of M by Lemma 6.1, Baire and irreducibility. The only "specialization" is that of flat families of subschemes over a component T of a relative Hilbert scheme with g(T) = M. This is proved (properness of relative Hilbert schemes and local constancy of fibre classes of flat families), not conjectural.
- **Where projectivity enters:** the smooth projective universal family A → M (a relatively ample bundle, relative Hilbert schemes) in Lemma 6.1; the polarization E, needed to land in M and for Lemma 2.2; and the cycles themselves, which are Prym–Tyurin factors of algebraic curves (§4, assumed).
  - For non-projective complex tori with a K-action there is no polarization. They are not fibres of A → M, and Lemma 6.1 has no Hilbert scheme to use. The argument gives nothing for them; consistently, the Hodge conjecture is false for general complex tori.
- **Where Q coefficients enter:**
  - Cor. 4.7's descent "W⊗C ⊆ Z⊗C ⇒ W ⊆ Z" over Q.
  - Lemma 2.2: an isogeny ψ inverts only up to multiplication by deg ψ.
  - Lemma 6.1: rational combinations of subscheme classes.
  - Prop. 7.1: discriminants mod norms.

  So the argument gives nothing for integral classes.

## 4. Line-level discussion

**L7.2 (GAP, repairable, inessential).** Failing line, quoted from the packet: "By unitarity this equals−S(b,a), and the iden- / tity hW(ci,c′i) = hW(ai,c′i) + hW(ci,a′i) together with telescoping / hW(Fi+1,F′i+1)−hW(Fi,F′i) gives S(a,b) + S(b,a) = 0."
- The simplicial-to-cocycle substitution is stated but not carried out, so the identification of the displayed formula with the cup product is not proved line by line.
- What I verified (COMPUTED): S is skew-Hermitian, vanishes on coboundaries, is nondegenerate of signature (4,4), and is invariant under all computed monodromies.
- What I could not verify: uniqueness of the invariant form. The sampled monodromy group leaves a 17-dimensional K-space of sesquilinear forms invariant, so invariance does not pin S down.
- Why it is inessential for Theorem A. Let Q be the true polarization, transported to V_par. It is invariant under each T_j, so every N_j is Q-skew. Then:
  - Q(N_1x, N_1y) = −Q(x, N_1²y) = 0, and I = im N_1 (rank 4). So I is a Q-Lagrangian: this gives (H2) and splitness without Lemma 7.2.
  - Every element of the open cone has the same weight filtration (CKS cone theorem; or via one-variable curves). So im M = ker M = I for every M in the cone, which is all Lemma 8.3 needs.
  - Lemma 8.4 then needs only N_j ∈ n_I(Q) and (H4).
- Repair: write out the substitution, or cite DW Thm 2.5 (CITED) and convert conventions.

**L8.2 sign ε (VALID; the stated argument is heuristic but redundant).** Line: "This motion is the same kind of full twist for every j, so the loop of qj is τε j for one sign ε independent of j".
- Each single unipotent monodromy log N gives a polarized MHS (Schmid). On Gr_2 = V/I, of type (1,1), the form Q(x, Nx) therefore has one universal sign.
- So if computed β_j are nonzero semidefinite of one common sign (as COMPUTED here), the true logarithms ε_j c_j N_j force all ε_j equal. No plumbing argument is needed.

**L8.3 citation.** Line: "By [5, (4.5)], (W,F0) is a mixed Hodge structure polarized by M." CKS was not fetched, so this is UNVERIFIED as a citation. The statement is the standard cone theorem. It can be replaced by Schmid's one-variable result along z_j = a_j z; Schmid (4.12) is CITED, and his one-variable polarized-MHS theorem in §6 was located but not read line by line. This is not counted as a gap.

**Open item O1 (unresolved; raised by this audit, not by the paper).**
- *Observation.* Every braid-stabilizer monodromy I computed lies in exp(n_I): it preserves I, acts trivially on V/I, and has (T−1)² = 0. The sample:
  - the 17 curve twists;
  - ~190 twists about consecutive intervals [a,b];
  - the 10 half-twists of equal pairs;
  - 30 powers of random words;
  - ~70 conjugated half-twists β σ_j β^{-1} at accidental equalities (12 of them with strands from different original pairs);
  - 23 conjugated σ_j^{2e} (all act as the identity);
  - 132 conjugated interval multitwists.

  An exhaustive search of braid words of length ≤ 3 in generators ±1..±6 found only 10 distinct vanishing classes, all inside I.
- *Independent cross-check.* A second, independently parametrized implementation (gen_g34.py) gives the same result. The same codes behave as theory predicts on controls: for genus-2 hyperelliptic σ_2 moves the pair span, and for an S_3 doubled tuple conjugated half-twists move it.
- *Why it matters.* By Deligne's semisimplicity theorem, the global monodromy of the polarizable VHS over the quasi-projective S cannot lie in a unipotent group containing the nontrivial T_j. So one of the following holds:
  - (a) my sample is biased and the stabilizer contains elements outside P_I. I believe this is most likely: the local data pass the nontrivial polarization-positivity test (H3), the controls behave correctly, and ADFIO use the same doubled-tuple strategy successfully.
  - (b) the braid-pullback operators are not the family's monodromy. Then the certificate for (H1)–(H4) would not certify the true N_j, and the step would be **FALSE / GAP structural**.
- *What remains.* Find one stabilizer element (Schreier generator) that moves I, or prove a structural reason why the sampled classes stay in I. Prop. 8.5 itself uses only the local monodromies T_j, so (a) leaves the step VALID.

## 5. Overall verdict on the degeneration step

**VALID** (logic of §§6–9 checked line by line; (H1)–(H4) independently recomputed and matched to the printed data). There is one repairable, inessential gap: the compressed proof of Lemma 7.2. Several citations are UNVERIFIED: CKS, Knudsen, Harris–Mumford, Fried–Völklein, Voisin's book.

Algebraicity holds for the Weil classes of polarized abelian eightfolds of Weil type for Q(√−3) with split discriminant, under these hypotheses:
- Theorem 5.1 / Corollary 4.7 (assumed, not audited here);
- the open item O1 resolving as (a).

**Confidence: 0.70.** It is reduced from ~0.85 by the unresolved open item O1.
