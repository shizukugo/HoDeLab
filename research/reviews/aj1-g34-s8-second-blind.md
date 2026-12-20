# AJ1 — Blind second review of Severn, G34 preprint, Section 8 ("Dominance at a maximal degeneration")

Reviewer: independent blind referee (second review), 2026-12-20.
Object: B. Severn, "Weil classes on abelian sixfolds and eightfolds of Weil type for Q(sqrt-3)", hexagon:2610.00387v2 (= v1.5, 21 Oct 2026), unrefereed preprint. Section 8 and its use in Section 9 / Appendix A.

## 1. Provenance

**Project input (only).** `/tmp/aj-packets/aj1-g34-s8-second-packet.md`, sha256 `a22408bc2ff68c0f96f833307a31adf891cf0184bf45073b67c4787d69bf46fc` (rechecked; matches the a22408bc...46fc in the brief). Read in full, including the long lines the viewer cut off (read with `cut`/`fold`). It contains verbatim LaTeX for the preamble, §1.3, §§2–3, 6, 7, 8 (complete), 9, Appendix A and the bibliography, plus one factual note. I opened no other project file. I did not fetch the preprint, its certificate or supplementary files, or any other work by the author. I did not search for discussions of the preprint.

**Published sources fetched in this run (retrieved 2026-12-20).**
- W. Schmid, Invent. Math. 22 (1973), scan at https://webhomes.maths.ed.ac.uk/~v1ranick/papers/schmid.pdf. Text extracted with PDFKit. Checked (4.5) (Borel: eigenvalues are roots of unity), (4.9), (4.12) (several-variable nilpotent orbit theorem, with its hypotheses), (6.15)–(6.16) (one-variable limit MHS). → CITED.
- E. Cattani, A. Kaplan, "Degenerating variations of Hodge structure", Astérisque 179–180 (1989) 67–96, https://numdam.org/item/AST_1989__179-180__67_0.pdf. Checked Theorem 2.3(ii)–(iii): every N in the open monodromy cone gives the same W, and (W[−k],F) is a MHS polarized by every N in the cone. The text attributes (iii) to Schmid. → CITED (secondary source for the CKS content).
- Cattani–Kaplan–Schmid, Ann. of Math. 123 (1986): attempted https://www.jstor.org/stable/pdf/1971333.pdf (an HTML wall came back) and the Annals page https://annals.math.princeton.edu/1986/123-3/p02 (no PDF). Not obtained. The locators **[CKS, (1.15)] and [CKS, (4.5)] are UNVERIFIED**.
- M. Dettweiler, S. Wewers, "Variation of parabolic cohomology and Poincaré duality", arXiv:math/0411119, https://arxiv.org/pdf/math/0411119. Checked §1.4 (braid action (8), cocycle map (9), cocycle rule (10)), Assumption 1.2, Theorem 1.3 (monodromy η(γ)=Φ̄(g,φ(γ))·Ψ̄(g,χ(γ))), and Theorem 2.5 (explicit cup-product formula). → CITED.
- M. Dettweiler, S. Wewers, "Variation of local systems and parabolic cohomology", arXiv:math/0310139v2, https://arxiv.org/pdf/math/0310139. Checked Lemma 1.2 (parabolic ⇔ v_i ∈ Im(g_i−1)), Lemma 2.2 (monodromy = pullback of cocycles by a lift of the loop), Theorem 2.5. → CITED in the arXiv version; numbering in the published Israel J. Math. version UNVERIFIED. DW2 refers to "[5], Thm. 2.5", which is consistent.
- F. Knudsen, Math. Scand. 52 (1983), https://journals.msp.org/mscand/article/download/1622/1621. This is a scan with no text layer, so I rendered the pages. Page 162 (Introduction) says M_{g,n} is smooth and proper and that the boundary is a divisor with normal crossings "(cf. Theorem 2.7.)". → CITED via the introduction. I did not read the body of Theorem 2.7.
- Alexeev–Donagi–Farkas–Izadi–Ortega, arXiv:1507.05710v3, https://arxiv.org/pdf/1507.05710. Checked §3.2–3.3 (Lemma 3.4 and Remark 3.5: linear independence of the monodromy matrices at a maximal degeneration gives full dimension) and Theorem 4.11 / Corollary 4.12. → CITED. It uses the same method, through the Mumford–Namikawa formula rather than the nilpotent orbit theorem.
- Not fetched, so UNVERIFIED: Harris–Mumford [§4], Fried–Völklein [§1.2], Clemens (Duke 1977), Brosnan arXiv:2609.14169, Hatcher, van Geemen.

**Exact computations (scratch dir `/tmp/aj-rev-3/`).** I wrote my own Q(ω) arithmetic (python3 3.9.6, `fractions.Fraction`; ω²=−1−ω, ω̄=−1−ω). No floats were used. Scripts: `kq.py` (field and linear algebra), `recompute.py`, `checkH.py`, `dwcheck.py`, `braidcheck.py`, `pairs.py`, `note*.py`. The only input data are the printed roots, tuple, curves, basis and matrices, parsed from the packet. I did not use GAP: no claim in §8 needs the group order.

## 2. Verdict table

| # | Item (packet) | Verdict | One-line justification |
|---|---|---|---|
| 1 | §8 intro (strategy) | VALID | Describes the method accurately. It is the ADFIO method (CITED: ADFIO Lemma 3.4/Rem. 3.5), here run through Schmid's nilpotent orbit theorem instead of the Mumford–Namikawa formula. |
| 2 | (i) full twist τ_j; action g_i↦cg_ic^{-1}; τ_j=(σ_a⋯σ_{b−1})^{b−a+1} | VALID | Standard. COMPUTED: as automorphisms of the free group, (σ_a⋯σ_{b−1})^{m} equals "conjugate ℓ_a..ℓ_b by γ_c" for 6 of the curves, with σ_k: ℓ_k↦ℓ_kℓ_{k+1}ℓ_k^{-1}, ℓ_{k+1}↦ℓ_k. DW's convention (8) is the inverse one; this does no harm (see row 6). |
| 3 | (ii) return power k_j; pullback formula; T_j | VALID | I re-derived the formula for u'_i by hand from the cocycle identity. It agrees with DW (9)/(10) up to the same uniform inverse. COMPUTED: the k_j match the table (k=2 exactly for j=3,5,12); all 17 T_j are S-unitary and commute pairwise. |
| 4 | (iii) m_j, N_j=log T_j^{m_j} | VALID | Quasi-unipotence holds by Borel (Schmid (4.5), CITED). COMPUTED: (T_j−1)²=0 for all 17, so m_j=1 and N_j=T_j−1. |
| 5 | Remark "three such twists have logarithms of K-rank 4" | VALID | COMPUTED: j=1 [1,8], j=11 [9,16], j=13 [9,18] have c=1 and rank 4. 14 curves have c=1. |
| 6 | Lemma `lem:gm` (local system = R^1π̄_*(j_*L'); monodromy = braid pullback ∘ σ(h_β)) | VALID | CITED: DW1 Lemma 2.2 and Thm 2.5; DW2 Thm 1.3 (that needs Assumption 1.2: trivial P¹ bundle, ∞∈D, a real base configuration; the polydisc chart satisfies these after a PGL₂ normalisation keeping point 20 at ∞, and no curve γ_j contains 19 or 20). The DW-vs-(ii) differences (right action, β vs β^{-1}) amount to one global inverse, which ε absorbs. |
| 7 | Lemma `lem:localmon`: normal crossings, independent q_j, loop of q_j = τ_j^{±1} | VALID | Knudsen Thm 2.7 (CITED, via the intro) gives normal crossings. The vanishing-cycle loop is the Dehn twist about γ_j (standard Picard–Lefschetz for xy=q). Commutation is COMPUTED. |
| 8 | Lemma `lem:localmon`: Kummer base change; unipotence; c_j>0 | VALID | A finite étale cover of (Δ*)^{17} is dominated by Kummer covers. With exponent \|Z(G)\|k_jm_j the monodromy is (ζ_jT_j^{±1})^{\|Z\|m_j} = T_j^{±\|Z\|m_j}, so c_j=\|Z(G)\|. The admissible-cover sentence is not needed (rows 18, 19). |
| 9 | Lemma `lem:localmon`: "ε does not depend on j" | GAP (repairable, minor) | The plumbing argument as written fails for γ_2=[1,18]: only 19 and 20 lie outside, so the outside cannot be held fixed. Two short repairs exist (§4, G1); the conclusion is true. |
| 10 | Conditions (H1)–(H4) | VALID (well-posed) | (H1) follows from (H2): N_jN_k(V)⊆N_j(I)=0. This is harmless. |
| 11 | Application of the several-variable nilpotent orbit theorem | VALID | Schmid (4.12) (CITED) needs a locally liftable horizontal map (Δ*)^l×Δ^{k−l}→Γ\D with commuting monodromies. That holds here: the base is (Δ*)^{17} itself, the PVHS is polarized (weight 1), and π_1 is abelian. The CKS (1.15) locator is UNVERIFIED but not needed. |
| 12 | Lemma `lem:hodgetate` | VALID (citation locator UNVERIFIED) | im M=ker M=I is proved directly from (H2) and (H3). The polarized MHS is CITED via Cattani–Kaplan 1989 Thm 2.3(iii). It can be replaced by one-variable Schmid (6.16) along the diagonal disc w_j=t, because ψ(0)=F_0 is then the one-variable limit filtration. The Hodge–Tate step and F^1_0∩I_C=0 are correct. |
| 13 | Lemma `lem:tangentspan` | VALID (wording slip) | dim_Q n_I=n² (Hermitian forms on V/I, using I=I^⊥). n_I⊗C≅Hom(V_C/I_C,I_C). X↦X·F_0 is injective because V_C=I_C⊕F^1_0. "Tangent space of ℋ_n at F_0" should read "of the compact dual Gr(n,V_C)", since F_0 is generally not in ℋ_n. |
| 14 | Prop. `prop:boundary`, dominance | VALID | The translated derivative columns M_j·ψ(u)+2πiu_j∂ψ/∂u_j → M_j·F_0 as u→0. A nonzero 16×16 minor persists at interior u. Rank in z equals rank on the Kummer cover, which equals rank on S (étale). |
| 15 | Prop. `prop:boundary`, splitness | VALID | (H2) gives a K-Lagrangian of dim n for h, so h is split (Landherr / hyperbolic). This passes to H by Prop. `prop:herm` (outside scope). |
| 16 | Does §8 need the global monodromy to preserve, or not preserve, I? | Neither is used | I is defined from the local logarithms at one boundary point, and only the local T_j (which fix I pointwise) enter. Dominance *implies* that the global monodromy does not preserve I (§4, item N). The factual note is consistent with this, and I **reproduced it independently** (COMPUTED, §4). |
| 17 | Remark `rem:boundary` (Brosnan; Clemens–Schmid; pants vanish) | VALID as context; not load-bearing | Brosnan and Clemens are UNVERIFIED. Clemens–Schmid is stated for one-parameter semistable degenerations, not this multi-parameter admissible one. The vanishing of every pant's parabolic cohomology is COMPUTED (all 18 pants: 0). |
| 18 | Admissible-cover sentence (Harris–Mumford model) | UNVERIFIED, inessential | Not used by any later step. |
| 19 | Fried–Völklein finiteness | UNVERIFIED, inessential | Follows from Hur→M_{0,r} being finite étale (§3, as stated). |
| 20 | §9: 17 curves form a pants decomposition | VALID | COMPUTED: the intervals form a laminar family; there are 18 pants; each internal node has 2 children and the root has 3. |
| 21 | §9 / App. A: (H1)–(H4) for G34, printed level | VALID | COMPUTED from the printed S and X_j: block form; ∑ im N_j = I has dim 4; S_{11}=0; every DX_j is Hermitian and negative semidefinite with the tabled rank; −∑DX_j has leading minors 96, 2379, 58722, 2344041; the Q-span of the X_j has dim 16. |
| 22 | §9 / App. A: derivation level | VALID | COMPUTED from the roots, tuple, curves and basis alone: Lemma `lem:cocycle` reproduces the printed S exactly (ratio 1); the pullback formula reproduces all 17 printed X_j exactly. Independent cross-check: DW2 Thm 2.5's cup-product formula gives exactly −S (a convention sign, irrelevant to (H2)/(H3)). |
| 23 | §9 conclusion "S dominant and 𝔡(S) split" | VALID (given rows 1–22) | Theorem A also needs §6 Theorem `thm:transfer` and condition (L), which are outside this audit. |

## 3. Variational Hodge conjecture / specialization statement

Section 8 does not assume the variational Hodge conjecture or any other unproved deformation or specialization statement. No algebraic cycle appears anywhere in §8, and no cycle or class is carried through the degeneration. The boundary point is used only to compute the derivative of the period map of S at interior points close to it. This uses Schmid's nilpotent orbit theorem (a theorem about polarized VHS) and linear algebra on the explicit logarithms N_j. The degenerate fibre plays no role as a fibre carrying classes.

The output of §8 is a purely Hodge-theoretic statement: the period map of the component S has rank n²=16 somewhere, and 𝔡(S) is split. Algebraic cycles enter Theorem A only through §6 (condition (L), Lemma `lem:locus` = the standard relative-Hilbert-scheme countability argument, Theorem `thm:transfer`). Those were not audited here. In the packet as given, they do not invoke VHC either: they use countability plus an open ball in the image.

## 4. Line-level discussion

### G1 — GAP (repairable, minor): sign independence of ε in Lemma `lem:localmon`

Packet lines (proof of Lemma `lem:localmon`):

> "In plumbing coordinates near the boundary point, the points enclosed by $\gamma_j$ lie, in a coordinate $z$ centred inside $\gamma_j$, at $z=q_jw$ with $w$ in a fixed compact set (for nested curves, at products of the $q_k$ of the curves containing them), and the points outside $\gamma_j$ do not depend on $q_j$."

> "This motion is the same kind of full twist for every $j$, so the loop of $q_j$ is $\tau_j^{\varepsilon}$ for one sign $\varepsilon$ independent of $j$, fixed by the orientation of Lemma~\ref{lem:cocycle} and the convention in (i)."

**Problem.** A point of M_{0,20} is a configuration modulo PGL₂, so three marked points must be normalised. For γ_2=[1,18] only p_19 and p_20 lie outside (b_0 is not a marked point). The configuration therefore cannot be normalised so that "the points outside γ_2 do not depend on q_2" while the 18 inside points rotate rigidly about a centre. In the natural chart for that divisor, p_19 and p_20 coalesce instead. As written, the argument does not cover j=2.

**Repair 1 (topological).** A Dehn twist about a simple closed curve is intrinsic: rotating the inside disc by +2π equals rotating the outside disc by +2π in its own orientation, as mapping classes. The loop of q_j around the divisor D_{γ_j} is the positive Dehn twist t_{γ_j} for every j (Picard–Lefschetz for xy=q). Formula (i) represents t_γ, or uniformly t_γ^{-1}, for every interval curve. That last fact is COMPUTED for six curves, including [1,18], as an identity of free-group automorphisms. Lifting to π_1(U,b_0) changes the action only by an inner automorphism, i.e. by σ(h) ∈ μ_6, which the |Z(G)| power removes (Lemma `lem:gm`).

**Repair 2 (Hodge-theoretic, needs no orientation bookkeeping).** Restrict to the one-variable disc in the q_j direction. By Schmid (6.16), or Cattani–Kaplan Thm 2.3(iii) with the cone {j}, the true logarithm M_j polarizes its limit MHS. So S(x,M_jx) has one universal sign on its support, determined by the weight and the normalisation of S. The computed β_j are all ≤0 and nonzero (COMPUTED). Hence ε_jc_j has the same sign for all j.

Impact: none on the conclusion. This is a presentational gap only.

### W1 — wording, Lemma `lem:tangentspan`

> "Then $v\mapsto\sum_jv_jM_j\cdot F_0$ maps $\C^{\{j\}}$ onto the tangent space $\Hom(F^1_0,\VpC/F^1_0)$ of $\cHn$ at $F_0$, of dimension $n^2$."

F_0=ψ(0) lies in the compact dual Gr(n,V_C). It is in general not in ℋ_n: only exp(Σz_jM_j)F_0 with Im z_j≫0 lies in the domain. The argument only uses the tangent space of Gr(n,V_C) at F_0, which is Hom(F^1_0,V_C/F^1_0). The proposition then transports to the actual period points ψ(u)∈ℋ_n with u≠0. Replace "of $\cHn$" by "of the compact dual of $\cHn$". The mathematics is unaffected.

### C1 — citation locator, Lemma `lem:hodgetate`

> "By \cite[(4.5)]{CKS}, $(W,F_0)$ is a mixed Hodge structure polarized by $M$."

CKS (1986) was not obtainable, so the locator is UNVERIFIED. The statement is correct. It is CITED in Cattani–Kaplan, Astérisque 179–180, Thm 2.3(iii) ("(W[−k],F) is a mixed Hodge structure, polarized by every N ∈ C_(n)"), attributed there to Schmid.

For the lemma's use, one variable is enough. Restrict to w_j=t for all j. The period map is then Φ̃_1(z)=exp(zΣM_j)·ψ(t,…,t), so the one-variable limit filtration is ψ(0)=F_0. Schmid (6.16), CITED, gives the MHS (W(ΣM_j),F_0) polarized by ΣM_j. Schmid (6.16) is stated for geometric families H^k(V_t). The σ-isotypic part of H^1 of the curves over the disc is cut out by a rational central idempotent of Q[G]. G acts by flat Hodge endomorphisms, so it preserves W and F_lim, and the σ-part is a sub-MHS. Only V_C=I_C⊕F^1_0 is used downstream, and this depends on F_0 and I alone, not on the choice of M.

### C2 — inessential citations in Lemma `lem:localmon`

> "Over it the $G$-cover degenerates to an admissible cover: at a node the two inertia elements are inverse of the same order $e$, glued by the model $u=x^e$, $v=y^e$, $xy=t$, $uv=t^e$ \cite[\S4]{HarrisMumford}, after sufficiently divisible powers of the $q_j$."

Not used later; UNVERIFIED. The proof needs only two things: the PVHS on (Δ*)^{17}, which is a Kummer cover of the local Hurwitz sheet, and its monodromy, which comes from Lemma `lem:gm`. Schmid's theorem needs no compactification of the family of curves.

### R1 — Remark `rem:boundary` (context only)

> "by the Clemens--Schmid sequence \cite{Clemens} the weight-one part of the limit is the sum, over the components of the degenerate curve, of their parabolic cohomology with coefficients in $L'$"

Clemens–Schmid is a statement about one-parameter semistable degenerations. Here the degeneration is multi-parameter and the admissible-cover model (uv=t^e) is not semistable. One would restrict to a curve and resolve. The claim is plausible, but the citation is UNVERIFIED and imprecise. It is not load-bearing. The consequence "every pant has vanishing parabolic cohomology" is COMPUTED independently. I used dim H^1_par = (r−2)d + 2 dim V^H − Σ_i dim V^{A_i} for each pant, with A_i the child or point monodromies and the inverse of the curve product: all 18 pants give 0.

### N — the factual note and the global monodromy (item 5)

Section 8 never uses the global monodromy of S. I enters only as Σ im N_j for the local logarithms at one boundary point. The local operators satisfy T_j=1+N_j with N_j(V)⊆I and N_j(I)=0, so they act trivially on I and on V/I (COMPUTED).

Conversely, the conclusion of Prop. `prop:boundary` *forces* the global monodromy not to preserve I. Here is the argument (my reasoning; standard theorems, not fetched in this run). Suppose Γ preserved I. Deligne's semisimplicity would give an invariant complement. The connected Zariski closure H of Γ is normal in the derived Mumford–Tate group of a very general fibre (André). For a dominant family that derived group is SU(h), which is Q-simple. H⊆Stab(I)≠SU(h), so H=1 and Γ is finite. The period map of a finite étale cover of S would then be a bounded holomorphic map from a quasi-projective variety into ℋ_n, hence constant. That contradicts rank 16. So the note is a necessary consistency condition for §8's conclusion.

**Independent reproduction of the note (COMPUTED).** Let σ_k be the automorphism ℓ_k↦ℓ_kℓ_{k+1}ℓ_k^{-1}, ℓ_{k+1}↦ℓ_k, let ∘ be composition of automorphisms, and put w = σ_10∘σ_9^{-1}∘σ_8∘σ_7^{-1}∘σ_6∘σ_5∘σ_4. Then the pure braid φ = w∘σ_3²∘w^{-1} has these properties:
- it fixes g exactly (exact K-arithmetic): it is the Dehn twist about a curve around p_3 and p_11 whose two transported monodromies coincide;
- its pullback action T on V_par is S-unitary, with (T−1)²=0 and rank(T−1)=1;
- T(I)⊄I: a nonzero column of T−1 is (−2, −8−2ω, 2−2ω, −2, 0, −2, 0, 2/3−2/3ω).

For context, before finding φ I tested about 1,200 simpler braids that fix g, and every one preserved I. They were: all consecutive-interval twists at their return power, the ten half-twists σ_{2k−1}, the A_{ij}^k with i≤8<j, pair-with-pair twists, and 853 random conjugates of short twists. The explanation is COMPUTED: I is exactly the K-span of the ten "pair classes" (value v_p on both loops of pair p). Twists that keep pairs together, or whose vanishing classes are pair classes, therefore preserve I. The non-preserving braid has to join points of different pairs that carry matching transported roots.

### Remaining checks recorded as VALID (no packet line fails)

- **(ii) pullback formula.** From u(γℓγ^{-1}) = u(γ)+ρ(γ)u(ℓ)+ρ(γℓ)u(γ^{-1}) and u(γ^{-1})=−ρ(γ)^{-1}u(γ), we get u'_i = u(γ_c)+σ(c)u_i−σ(cg_ic^{-1})u(γ_c), exactly as printed. The boundary product c is invariant under τ_j, so the k_j-fold iterate is well defined, as in DW's cocycle rule (10).
- **Lemma `lem:hodgetate`, injectivity.** S(x,εMx)=Σa_jc_jβ_j(x,x). With all β_j semidefinite of one sign, this vanishes only if every β_j(x,x)=0, so Σβ_j(x,x)=0 and x∈I. Then dim_K V/I = n = dim_K I gives bijectivity.
- **Lemma `lem:tangentspan`, dimension.** X↦S(·,X·) identifies n_I with the K-Hermitian forms on V/I. This uses I^⊥=I: I is isotropic of dimension n in the nondegenerate 2n-dimensional space. The Q-dimension is n+2·C(n,2)=n². Herm_n(K)⊗_Q K = M_n(K), so n_I⊗_Q C ≅ Hom(V_C/I_C, I_C). N_j∈n_I because T_j^{m_j} is unitary and unipotent, so log is skew-adjoint, together with (H2).
- **Prop. `prop:boundary`, derivative.** ∂_{z_j}[exp(ΣzM)ψ(u)] = exp(ΣzM)_*(M_j·ψ(u) + 2πiu_j ∂ψ/∂u_j). ψ is holomorphic on the closed small polydisc, so the second term is O(|u_j|) and the first tends to M_j·F_0. A nonzero 16×16 minor in a fixed chart of Gr(4,8) near F_0 therefore persists for small u with all u_j≠0. z↦u, the Kummer cover and the Hurwitz sheet are all local biholomorphisms on the interior, so S has a point of rank 16.
- **Path to the boundary (implicit).** The text pinches the curves γ_j defined by the marking at the base cover. This implicitly needs a path in M_{0,r} from the base configuration into the polydisc chart along which the γ_j become the vanishing curves. Such a path exists for any pants decomposition (M_{0,r} is connected, and the stratum is determined by the isotopy classes), and the tuple is carried along the étale Hurwitz sheet. This is standard and implicit, not a gap.

### Exact script outputs (excerpts)

```
recompute.py:  cocycle relation holds for b1..b8;  rank basis mod coboundaries: 8
               computed S == printed S: True  (ratio 1);  S skew-Hermitian: True
               j=1..17: k = 1,1,2,1,2,1,1,1,1,1,1,2,1,1,1,1,1;  (T-1)^2=0: True; unitary: True;
               blockform: True; X==printed: True; rankN = 4,1,3,3,2,1,2,1,1,2,4,4,4,1,1,2,1
               all X_j match printed: True;  T_j pairwise commute: True
checkH.py:     D = diag(-3,-1,-1,-3); every DX_j Hermitian and neg. semidefinite (all principal minors), ranks as table
               leading minors of -sum DX_j: [96, 2379, 58722, 2344041] -> negative definite: True
               dim sum of images: 4; rows 5..8 of all N_j zero: True; upper-left 4x4 of S zero: True
               Q-dim of span of X_j: 16;  theta*S Hermitian: True
               all 18 pants: dim H^1_par = 0;  curves with trivial c: 14
dwcheck.py:    DW relation (2) holds for b1..b8; DW Thm 2.5 Gram = -S exactly
braidcheck.py: (sigma_a..sigma_{b-1})^m == conjugation-by-gamma for [1,8],[1,18],[2,8],[5,6],[9,17],[13,16]: True
pairs.py:      the ten pair classes have coordinates supported on b1..b4 (span = I)
note11.py:     phi = w o sigma_3^2 o w^-1: fixes g exactly; unitary True; rank(T-1)=1; (T-1)^2=0; T(I) in I: False
```

## 5. Overall verdict on Section 8

Section 8 is **VALID**. The criterion (Prop. `prop:boundary`) is correct: (H1)–(H4) for the computed logarithms imply that S is dominant and that 𝔡(S) is split. The ingredients are:
- the identification of the local monodromy with the braid-pullback operators (Dettweiler–Wewers, CITED);
- the base change and unipotence;
- the several-variable nilpotent orbit theorem (Schmid (4.12), CITED, used within its hypotheses);
- the Hodge–Tate decomposition V_C=I_C⊕F^1_0 (the polarized limit MHS, CITED via Cattani–Kaplan Thm 2.3(iii) and replaceable by one-variable Schmid (6.16));
- the span of n_I and the persistence of a nonzero 16×16 minor.

Every step goes through. The one GAP (G1, the uniform-sign argument for γ_2=[1,18]) is minor and has two short repairs. The other issues are a wording slip (W1) and unverified or imprecise citations that carry no weight (C1 locator, C2, R1).

Section 8 assumes neither VHC nor any specialization of cycles. The global monodromy is irrelevant to the proof. Dominance in fact requires that it not preserve I, and I reproduced an explicit pure braid that fixes g exactly and moves I.

The application in §9 / App. A is VALID, COMPUTED at both levels. The printed S and X_j satisfy (H1)–(H4). They are also recovered exactly from the printed roots, tuple, curves and basis, and S agrees, up to a convention sign, with Dettweiler–Wewers' independent cup-product formula.

Result: algebraicity statements are not made by §8. What §8 with §9 gives is that the Hurwitz component S of the 20-reflection G34 tuple dominates the moduli of split K-Hermitian signature-(4,4) eightfolds, and that 𝔡(S) is split. Theorem A additionally depends on §6 and condition (L), which were not audited here.

**Confidence: 0.88.** The residual risk is mainly in the UNVERIFIED CKS locators and in standard facts I used without fetching (Picard–Lefschetz for boundary loops; André/Deligne in item N, which serves only as a consistency check).
