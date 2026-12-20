# AJ1: blind referee report on Severn (G34 preprint), Sections 2–3

Preprint audited: B. Severn, "Weil classes on abelian sixfolds and eightfolds of Weil type for Q(sqrt-3)", hexagon:2610.00387v2 ("version 1.5", 21 Oct 2026). Unrefereed. Only Sections 2–3 are audited, as excerpted verbatim in the packet. Theorems A–C are context only and are not assessed here.

Labels. Proof steps are marked VALID, GAP (repairable | structural) or FALSE. Claims are marked COMPUTED (exact script output), CITED (checked against a source fetched in this run) or UNVERIFIED.

---

## (1) Provenance

**Input**
- Packet: `/tmp/aj-packets/aj1-g34-s2-s3-packet.md`. I recomputed its sha256 in this run: `1e308fb8ef8f18132e4d3f6a108e197465fef9c5e1e839a93f15f56d1843980d`. This matches the assigned prefix/suffix 1e308fb8…980d. I read it in full, including the four lines over 768 characters (103, 118, 130, 159), which I read unwrapped.
- Blindness: I opened no file under the project directory other than this output file, and no file under `/tmp` other than the packet and `/tmp/aj-rev-2/`. I did not fetch the preprint, its certificate or archives, or any other preprint by the author. I did not search for reviews or discussions of the preprint.

**Sources fetched (all retrieved 2026-12-20)**
- B. van Geemen, *An introduction to the Hodge conjecture for abelian varieties* (CIME notes), https://sites.unimi.it/vangeemen/cime.pdf. Read in full. Used: 3.2, 3.6–3.7, 4.9, Lemma 5.2 (1)–(6) and its proof, 5.3, 5.4, 5.5–5.11, 6.4, 6.9–6.12.
- P. Frediani, A. Ghigi, M. Penegini, *Shimura varieties in the Torelli locus via Galois coverings*, arXiv:1402.0973v3, https://arxiv.org/pdf/1402.0973. Used: 2.2–2.4, Lemma 2.5, Theorem 2.7 (Eichler), Corollary 2.8, Theorem 2.10 (Chevalley–Weil), and the worked values in 4.2 (family (37)) and 4.4 (family (40)).
- M. Fried, H. Völklein, *The inverse Galois problem and rational points on moduli spaces*, author-hosted copy at https://www.math.uci.edu/~mfried/paplist-cov/inv_gal.pdf (sha256 60661017…597e). Used: §§1.1–1.3, Theorem 1. This copy may differ in pagination or wording from the Math. Ann. 290 (1991) version.
- M. Romagny, S. Wewers, *Hurwitz spaces*, Sém. et Congrès 13 (2006), author-hosted copy at https://imag.umontpellier.fr/~romagny/articles/hurwitz_spaces.pdf (sha256 caed858e…a0). Used: §1.2, §2.4 (Theorem 2.1, Corollary 2.2), §2.5, §3 (Theorem 3.1, Proposition 3.2, Remark 3.3, Theorem 3.5), Theorem 4.11.
- **Not fetched, so UNVERIFIED where relied on:** Birkenhake–Lange Ch. 12; Landherr 1936; Schoen 1988; Dettweiler–Wewers; any source for Serre's torsion lemma, Baily–Borel or Mumford's level-ℓ fine moduli.

**Computations.** Scratch directory `/tmp/aj-rev-2/`. Tools: GAP 4.14.0 (`~/opt/gap-4.14.0/gap`, exact cyclotomics) and python3 3.9.6 (`fractions.Fraction`, exact arithmetic in Q(sqrt-3)).
- `cw.g` (sha256 1f6bbf20…b18f) → `cw.out` (fa1a1b19…cdc).
- `cwlib.g` (d3853a3c…c9c8) together with `sl23.g` (d2614a7f…2422) → `sl23.out` (ced1154e…dc54).
- `herm.py` (1b265679…19f4) → `herm.out` (bb4579bb…c124).
- One section of `cw.out`, labelled "SL(2,3) FGP(40)", uses mis-transcribed matrices. That tuple has product ≠ 1, so it is not a real cover; disregard it. The correct FGP (40) run is in `sl23.out`.

---

## (2) Verdict table

| # | Item (packet) | Verdict | One-line justification |
|---|---|---|---|
| 2.0 | Def. 2.1: polarized abelian 2n-fold of Weil type | VALID | Same as van Geemen 4.9. The condition E(ι(a)x,y)=E(x,ι(ā)y) is equivalent to vG's (√-d)^*E = dE (CITED). |
| 2.1 | H(x,y)=E(x,ι(ϑ)y)+ϑE(x,y) is K-Hermitian of signature (n,n) | VALID | CITED: vG Lemma 5.2(2),(4). COMPUTED: E=Tr(H/2ϑ) is alternating; H is recovered exactly as E(x,ϑy)+ϑE(x,y); E(ax,y)=E(x,āy) (n=2,3). |
| 2.2 | disc H ∈ Q^×/Nm K^× is independent of ϑ | VALID | Any other choice is cϑ with c∈Q^×, which rescales H by c and det H by c^{2n}. COMPUTED (c=−7/2). |
| 2.3 | disc H is unchanged by a K-isogeny that rescales the polarization by a positive rational | VALID (justification incomplete, minor) | CITED vG 5.2(3). The packet's reason accounts only for the rescaling factor λ^{2n}, not the change-of-basis factor Nm(det P); see §3.6. |
| 2.4 | sign(disc H) = (−1)^n | VALID | Signature (n,n). COMPUTED. |
| 2.5 | Landherr: dimension, signature and discriminant determine a Hermitian space | VALID as stated; citation covers only the case used | vG §5.4 gives only the (n,n) normal form diag(a,1,…,−1,…) with det (−1)^n a (CITED). That suffices for (n,n). The general statement is Landherr 1936 (UNVERIFIED, not fetched). See §3.5. |
| 2.6 | split ⇔ disc = (−1)^n | VALID | A sum of n hyperbolic planes has det (−1)^n (COMPUTED, n=1..4). The converse follows from 2.5. |
| 2.7 | Moduli data (V,H,Λ); Tr_{K/Q}(H/2ϑ), suitably scaled, is integral on Λ | VALID | Tr(H/2ϑ)=E exactly (COMPUTED). Rescaling makes any lattice integral. |
| 2.8 | ℋ_n is the Hermitian symmetric domain of SU(n,n), connected, of dimension n² | VALID | CITED vG 5.8, 5.10, 5.11. |
| 2.9 | V_+ ↦ J′ gives a polarized Weil-type Hodge structure, and every such structure arises this way | VALID (citation slightly off) | CITED vG 5.5–5.7 (construction) and 5.3 with 5.2(5) (surjectivity; the packet cites "5.10 and proof of 6.11"). Referee check: E(x,J′x)=(H(x₊,x₊)−H(x₋,x₋))/|ϑ| > 0. |
| 2.10 | SU_H is the Hodge group of a very general member | VALID | CITED vG 6.11. "General" there means outside countably many proper subsets. |
| 2.11 | Γ(ℓ) is torsion-free for ℓ≥3; ℳ=Γ(ℓ)\ℋ_n is smooth, connected, quasi-projective, with a universal abelian scheme carrying a K-action | GAP (repairable: citation) | Standard and true (Serre's lemma, Baily–Borel, descent plus Borel extension; UNVERIFIED in this run). The cited vG §§5.5–5.11 contain none of: Γ(ℓ), torsion-freeness, universal family. See §3.4. |
| 2.12 | Lemma 2.2(i): W_K(A) is algebraic iff W_K(A′) is | VALID | ψ^* is a K-linear ring isomorphism on rational cohomology, so it carries ∧^{2n}_K H^1 to ∧^{2n}_K H^1. ψ_*ψ^* = deg ψ. W_K is not defined in the packet; I read it as vG 4.9. |
| 2.13 | Lemma 2.2(ii): every A with disc 𝔡 is K-isogenous to a fibre of 𝒜→ℳ | VALID | Landherr gives a K-isometry φ. Then N·φ(H₁(A,Z)) ⊂ Λ for some N. The transported J lies in ℋ_n by 2.9, and the polarization pulls back to N²E_A. |
| 3.0 | Nielsen class; a cover determines its tuple up to simultaneous conjugation | VALID | CITED: FGP 2.2, RW Theorem 3.1, FV §1.2. Orientation conventions differ between sources (see 3.3). |
| 3.1 | Hurwitz space is finite étale over ordered configuration space; components smooth of dim r−3 mod PGL₂; components ↔ pure-braid orbits | VALID | CITED: FV §§1.2–1.3 and RW 1.2 / Prop. 3.2 / Rem. 3.3, all for unordered points and the full Hurwitz braid group. The ordered/pure variant (RW 2.5) follows by covering-space theory. Dimension r−3: FGP 2.3. PGL₂ acts freely on ordered r≥3 configurations, so the quotient is smooth. |
| 3.2 | Prop. 3.1, first formula m_τ = −2d + Σ c_τ(g_j), and its proof | VALID | Every step checks: H⁰=H²=0, χ=(2−r)d, and the exact sequence with ⊕H⁰(Δ_j^*). COMPUTED: equals the Lefschetz-trace multiplicity for every nontrivial irreducible τ in 10 valid covers. |
| 3.3 | Prop. 3.1, second formula dim Hom_G(τ,H⁰(K_C)) = Σ age τ(g_j^{-1}) − d | GAP (repairable: conventions) | True under FGP's conventions: counterclockwise loops, and ρ(g) having the trace of g^* (CITED Thm 2.10; COMPUTED). Neither convention is fixed in the packet. Under the natural left action (g^{-1})^*, or with FV's clockwise loops, the same expression gives the conjugate count. Counterexample: Picard curve. See §3.1. |
| 3.4 | σ has character field K and is realizable over K; Q[G]ε ≅ M_d(K); h_V; the involution g↦g^{-1} is the h_V-adjoint and conjugation on the centre | VALID | Schur index 1 is an explicit hypothesis. Because coefficients are rational, σ(Σa_g g^{-1}) = σ(Σa_g g)^*. The rational central idempotent ε is fixed by g↦g^{-1}. |
| 3.5 | Def. 3.2: e is a rank-one, Rosati-fixed, primitive idempotent; A_σ(C)=im(N₀e) is independent of N₀ | VALID | An orthogonal projection is self-adjoint, and a rank-one projection is primitive in M_d(K). |
| 3.6 | "Different choices of v give K-isogenous factors" | VALID | Referee proof: pick x∈Q[G]ε with xv=v′. Then e′xe : im e → im e′ is a K-linear isogeny, since K is central and a quasi-inverse is e x^{-1} e′. |
| 3.7 | The σ-isotypic part is isogenous to A_σ(C)^d | VALID | Orthogonal projections satisfy Σe_i = ε and e_ie_j = 0. ("σ-isotypic" here means the σ⊕σ̄ (ε-)part.) |
| 3.8 | Well-definedness of "the discriminant of A_σ(C)" with respect to the choice of v (and h_V) | GAP (repairable; statement missing) | Never stated. 3.6 gives only a K-isogeny, which need not rescale polarizations as 2.3 requires. It is true for m_σ even, by Schur (H = h_V ⊗ h_M); COMPUTED. See §3.3. |
| 3.9 | Lemma 3.3: dim = m_σ; K acts on the tangent space with multiplicities {p_σ,q_σ}; Weil type when (n,n) | VALID | Each step checks (dim_K M = m_σ, Rosati compatibility). The sentence "M becomes M_σ and M_σ̄" holds only up to duality/conjugation, so which embedding gets p_σ is convention-dependent. This is harmless as stated, since the lemma does not order them. See §3.7. |
| 3.10 | Remark 3.4: Hodge group SU_H off a countable union; not CM | VALID, conditional | Depends on "dominates the moduli space" (a later section, outside the packet). Given dominance, the countable-union argument holds. |
| 3.11 | Remark 3.4: if every g_j ~ g_j^{-1} then p_σ = q_σ | VALID | Convention-independent: p−q = Σ(age σ(g_j^{-1}) − age σ(g_j)) = 0. COMPUTED: G(3,3,3) with 6, 8 or 10 reflections. |
| 3.12 | Lemma 3.5: disc is constant on a connected component S | GAP (repairable) in proof; conclusion VALID | "Form a local system over S" assumes a family of G-covers over S. If Z(G)≠1 the Hurwitz space is only a coarse moduli space (CITED RW §2.4, Cor. 2.2). Local families exist and give a repair. See §3.2. |
| 3.13 | "M_τ carries a Hodge structure of weight one" | VALID (terminology) | It is only a complex Hodge decomposition M_τ^{1,0} ⊕ M_τ^{0,1}. There is no real structure when τ ≇ τ̄, because conjugation exchanges M_τ and M_τ̄. p_σ and q_σ are still well defined. |

No FALSE items.

---

## (3) Line-level discussion of every GAP and imprecision

### 3.1 Proposition 3.1, second formula (item 3.3): GAP, repairable (conventions)

Packet lines:
> "$g_j$ is the monodromy along a loop around $p_j$."
>
> "\dim\Hom_G(\tau,H^0(C,K_C))=\sum_{j=1}^r\age\tau(g_j^{-1})-d."
>
> "The second is the Chevalley--Weil formula \cite[Theorem~2.10]{FGP}."

**What the cited source fixes.** FGP 2.2 takes γ_i counterclockwise. FGP Lemma 2.5 then forces x_i to act on the tangent space at its fixed point by e^{2πi/m_i}. FGP's ρ is the representation with character 1 + Σ_P ζ_P(g)/(1−ζ_P(g)) (Theorem 2.7), i.e. the trace of the pullback g^*. Under exactly these conventions, Theorem 2.10 equals the packet's formula, because Σ_α E_{i,α}⟨−α/m_i⟩ = age τ(x_i^{-1}) (CITED).

**What the packet fixes.** None of this: no loop orientation, no left/right action of G on H⁰(K_C). The packet also cites Fried–Völklein for the Hurwitz set-up, and FV §1.3 uses **clockwise** loops γ_i (CITED). Under FV's convention g_j becomes FGP's x_j^{-1}.

**Counterexample (COMPUTED, plus a hand check).** Take the Picard curve y³ = quartic, with G = Z/3, s: y ↦ ζy, and tuple (s,s,s,s,s²).
- The explicit basis dx/y², x dx/y², dx/y gives tr(s^*) = 2ζ+ζ². The Eichler formula with FGP's convention gives the same value, `2*E(3)+E(3)^2` (in `cw.out`).
- For τ: s ↦ ζ, the packet's formula gives 2. That is the multiplicity in the pullback trace.
- Under the natural left action g·ω = (g^{-1})^*ω, the multiplicity of τ is 1. That equals Σ age τ(g_j) − d.
- The same discrepancy appears for A4 (FGP (37)) and SL(2,3) (FGP (40)), both in `cw.out` / `sl23.out`.

**Validation of the script.** It reproduces FGP's published values: for (37), χ_ρ(y₁)=ζ₃ and χ_ρ(y₂)=0. For (40), χ_ρ(−I)=−5, an order-3 class with value 2ζ₃²−1 = `E(3)+3*E(3)^2`, the order-4 class with value 1, and the order-6 classes with value 1.

**Repair.** State the conventions explicitly: counterclockwise standard generators, g_j the deck transformation that takes a lift's start point to its end point, and G acting on H⁰(K_C) through the pullback trace (FGP). Alternatively, write the formula as dim Hom_G(τ, H⁰(K_C)) = Σ age τ(g_j) − d for the left action.

**Impact within Sections 2–3.** None. Lemma 3.3 states the multiplicities as an unordered pair, and Remark 3.4's p=q argument is convention-independent. A later section that orders (p_σ,q_σ) for non-real branch classes would need the convention fixed.

### 3.2 Lemma 3.5 (constancy of discriminant; item 3.12): GAP, repairable

Packet line:
> "The spaces $H_1(A_\sigma(C),\Q)$ with $\iota$ and $E$ form a local system over $S$, since $e$ and $\iota$ act by flat endomorphisms and $E$ is flat;"

**The issue.** A local system of this kind presupposes a family of G-covers C → S. Romagny–Wewers §2.4 (CITED) shows that a G-cover's automorphism group is the centre Z(G), and that the Hurwitz space is a fine moduli space iff Z(G)=1 (Cor. 2.2). If Z(G)≠1, there is in general no universal family over 𝓗, and the fibres H₁(C,Q) are canonical only up to the action of Z(G). [UNVERIFIED in this run: the Shephard–Todd group G34 has centre of order 6, e.g. gcd of degrees 6,12,18,24,30,42. Whether the paper's G is G34 or a quotient is not visible in the packet.]

**Repair.** RW Theorem 3.5's proof (CITED) gives a unique family of G-covers over each basic open H(f,C_i) ≅ ∏(discs), which is contractible. Over such an open the restricted polarized K-space is a trivial local system, so the discriminant is locally constant, hence constant on the connected S. Alternatively, note that a central z∈Z(G) acts on H₁(A_σ) through the central character, a root of unity in K of norm 1. That is a K-isometry, so the ambiguity in parallel transport does not affect the discriminant.

The conclusion of the lemma is VALID.

### 3.3 Dependence of "the discriminant of A_σ(C)" on v (item 3.8): GAP, repairable (missing statement)

Packet lines:
> "Choose $v\in V_\sigma$ with $h_V(v,v)\ne0$, and let $e\in\Q[G]\varepsilon$ be the $h_V$-orthogonal projection onto the line $Kv$"
>
> "Different choices of $v$ give $K$-isogenous factors."
>
> "On a connected component $S$ of $\cH$, the discriminant of the Hermitian form of $A_\sigma(C)$ does not depend on $C\in S$."

Section 2's invariance statement covers only isogenies that "multipl[y] the polarization by a positive rational number". The isogeny e′xe from item 3.6 is not shown to have that property. So the packet never establishes that "the discriminant of A_σ(C)" is independent of v.

**Referee proof (VALID).** The G-invariant K-Hermitian form on H₁(J,Q)_ε = V_σ ⊗_K M is h_V ⊗ h_M by Schur, since V_σ is absolutely irreducible and h_V is unique up to Q_{>0}. Its restriction to Kv ⊗ M is h_V(v,v)·h_M with h_V(v,v) ∈ Q_{>0}. So the discriminant changes by h_V(v,v)^{m_σ}, which is a square when m_σ is even. Weil type forces m_σ = 2n.

**COMPUTED** (G(3,3,3) on K³, M = K^m):
- The averaged G-invariant form equals h_V ⊗ h_M exactly, for m = 2, 3, 4.
- The ratio det Gram(v=(1,1,0)) / det Gram(v=(1,0,0)) is 2^m.

For odd m this ratio is not a norm: 2 is inert in Q(sqrt-3). So the even-dimension hypothesis is really needed.

**Repair.** Add one sentence with this argument after Definition 3.2.

### 3.4 Moduli paragraph citation (item 2.11): GAP, repairable (citation only)

Packet line:
> "For $\ell\ge3$ the congruence subgroup $\Gamma(\ell)$ of the unitary group of $(\Lambda,H)$ is torsion free, and $\cM=\Gamma(\ell)\backslash\cHn$ is a smooth connected quasi-projective variety with a universal abelian scheme $f\colon\mathcal A\to\cM$ with $K$-action \cite[\S\S5.5--5.11]{vanGeemen}."

van Geemen 5.11 (CITED) uses Γ_Λ = {A ∈ SU(n,n) : AΛ ⊂ Λ} and asserts only that ℋ_n/Γ is quasi-projective and "parametrizes" Weil-type varieties. Nothing in §§5.5–5.11 mentions Γ(ℓ), torsion-freeness, smoothness or a universal abelian scheme.

The claims are standard and true:
- Serre's lemma: a finite-order element of GL_{4n}(Z) that is ≡ 1 mod ℓ, with ℓ ≥ 3, is trivial. Hence Γ(ℓ) is torsion-free and acts freely, and det ≡ 1 forces Γ(ℓ) ⊂ SU.
- Baily–Borel gives quasi-projectivity.
- The family (V_ℝ, J_{V₊})/Λ descends along the free Γ(ℓ)-action, and is algebraic by pulling back the level-ℓ Siegel family via Borel extension.

All of these are UNVERIFIED in this run (sources not fetched). **Repair:** replace the citation.

### 3.5 Landherr citation (item 2.5): VALID for the use made; citation partial

Packet line:
> "By Landherr's theorem \cite[\S5.4]{vanGeemen}, a nondegenerate $K$-Hermitian space is determined up to isometry by its dimension, signature and discriminant"

vG §5.4 (CITED) states only: signature (n,n) ⇒ there is a basis with H = diag(a,1,…,1,−1,…,−1), a ∈ Q_{>0}, det = (−1)^n a. Rescaling e₁ by an element of norm a′/a then shows that, in signature (n,n), the determinant class determines the isometry class. That is all Sections 2–3 use.

The general statement as written is Landherr's theorem (Abh. Hamburg 11, 1936); I did not fetch it, so it is UNVERIFIED here.

### 3.6 Isogeny-invariance justification (item 2.3): VALID, justification incomplete

Packet line:
> "it is unchanged by a $K$-linear isogeny that multiplies the polarization by a positive rational number, because such a change multiplies $\det H$ by a $2n$-th power of a rational number, which is a norm."

Transporting H along a K-linear map with matrix P changes det H by Nm(det P)·λ^{2n}, not by λ^{2n} alone. Both factors are norms, so the conclusion stands. vG 5.2(3) proves the basis and lattice independence (CITED). COMPUTED: det Ψ = Nm(det P)·det D.

### 3.7 Lemma 3.3 proof sentence (item 3.9): VALID, imprecise

Packet line:
> "After extending scalars along the two embeddings of $K$, $M$ becomes $M_\sigma$ and $M_{\bar\sigma}$."

M = Hom_{K[G]}(V_σ, H₁(J(C),Q)_ε) is built from H₁, whereas M_τ is built from H¹. M ⊗_{K,ι} C is Hom_G(σ, H₁(C,C)), which is the dual of M_{σ̄} (or of M_σ, depending on conventions). Its (−1,0)-dimension is therefore p_σ or q_σ according to the convention.

The lemma claims the multiplicities on T₀A_σ are "the Hodge numbers (p_σ,q_σ)" without saying which embedding gets which. As an unordered pair this is correct; I checked dim_K M = m_σ = m_σ̄ via formula 1, since c_σ = c_σ̄. For (n,n) the ordering is irrelevant.

The Rosati step, that restricting the polarization to an abelian subvariety stable under ι(K) preserves E(ax,y)=E(x,āy), checks out: write (f|_A)′ = λ_A^{-1} i^∨ λ_J f′ i and use f′ = ā, which preserves A.

### 3.8 Minor terminology (item 3.13)

> "The space $M_\tau$ carries a Hodge structure of weight one."

This is only a complex Hodge decomposition: there is no Q- or R-structure on M_τ when τ ≇ τ̄. It does not affect any statement in Sections 2–3.

---

## (4) Overall verdict

**Correct with repairable gaps.** Every definition, lemma and proposition in Sections 2–3 is mathematically sound as used. There are no FALSE statements and no structural gaps. The repairable gaps are:

1. Proposition 3.1's Hodge-count formula depends on orientation and action conventions that the packet never fixes. It is correct under FGP's conventions. Under the other natural conventions, including Fried–Völklein's clockwise loops, which the packet also cites, it gives the conjugate count. This has no effect inside Sections 2–3.
2. The proof of Lemma 3.5 assumes a family of curves over a Hurwitz component, which can fail as a global object when Z(G) ≠ 1. A one-line local-family argument repairs it.
3. That "the discriminant of A_σ(C)" does not depend on the choice of v is never stated. It is true for even m_σ by a Schur argument (COMPUTED illustration).
4. The citation for the moduli-space facts (Γ(ℓ) torsion-free, universal abelian scheme) does not contain those facts. They are standard.

Precisely: Sections 2–3 correctly set up Weil-type abelian varieties, their discriminant invariant and moduli, and the Prym–Tyurin factors A_σ(C). A_σ(C) is a polarized abelian variety of Weil type exactly when m_σ = 2n and (p_σ,q_σ) = (n,n). Its discriminant is constant on each connected Hurwitz component. The paper's later dominance claims are outside this packet and are not assessed.

**Confidence: 0.85.** The main residual uncertainty is that Landherr 1936, Birkenhake–Lange and the standard moduli-space sources were not fetched in this run.
