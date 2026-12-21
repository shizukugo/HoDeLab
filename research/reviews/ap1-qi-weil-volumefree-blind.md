# AP1 blind referee report — "Weil classes on every Q(i)-Weil sixfold: a volume-free assembly"

- Packet: `/tmp/ap-packets/p1-qi-weil-volumefree.md` (328 lines)
- Packet sha256 (recomputed by referee with `shasum -a 256`): `74903f859929d9ccf868f70d1bb93bc01135ba4d51aa766505202d223d18638f`
- Isolation: only the packet was read. No HoDeLab file was opened (this file is the only write). No prior review, no preprint, no web page was fetched. No git, no sub-agents. Accidental exposure: none.
- Scratch: `/tmp/ap-rev-1/chk.py` (sha256 `acc8386f372510a41045214958dd2b5d159824a10830248fa7c03f41aa537499`), runtime 0.09 s (`python3 chk.py`, sympy exact; one numpy float step noted below).
- **This report does not, and the packet does not, claim a proof of the Hodge conjecture.** At most the packet claims algebraicity of Weil classes on Q(i)-Weil sixfolds, *conditional on unrefereed upstream inputs*.

## Independent computations (exact unless stated)

| check | result |
|---|---|
| det C_8 (given edges) | 1 (h0 integral) |
| Gram a_k^T h0 a_l of the 8 printed roots | reproduces the printed matrix exactly; rank 8 |
| product of the 16 reflection entries s_{a1}s_{a1}…s_{a8}s_{a8} | = I (trivially, s^2=I); with b·b=I the product of T_5 is 1 |
| T_5 Gram matrix S printed in output | S + S^H = 0 exactly; det(iS) = 1 exactly; signature (4,4) (eigenvalue signs via numpy float `eigvalsh`; not exact but robust) |
| ζ = (2+i)/(2−i) | = (3+4i)/5, minimal polynomial 5x²−6x+5 (not monic over Z ⇒ not an algebraic integer ⇒ not a root of unity) |
| |G| = 2·|W(E8)| | 1393459200 ✓; genus 1+|G|·7/2 = 4877107201 ✓ |
| Chevalley–Weil by hand | m = Σc − 2·8 = (4+4+16) − 16 = 8 ✓; Σage − 8 = 24/2 − 8 = 4 ✓ (both eigenspaces) |

The GAP/Fox-calculus outputs (generation of G, N_e ranks, (H1)–(H4), dim span{N_e}=15) could not be re-run: no code is in the packet. They are accepted as COMPUTED-NOT-REPRODUCED.

## Per-section verdicts

| § | item | verdict | confidence |
|---|---|---|---|
| 1 | group, ρ, M_8(K), A_t = im(Nε), (1.1), K-Weil eightfold sig (4,4), constant Hermitian space | VALID (computations unreproduced) | 0.85 |
| 2 | M_σ(t) = parabolic H^1, braid monodromy, period map horizontal | VALID as standard citation (CITED, not re-proved) | 0.85 |
| 3.1 | M=2 supply ⇒ algebraic; quadric sources; independence of v | VALID conditional on UNVERIFIED-UPSTREAM; GAP (repairable) in the definition of "alternating" (F1) | 0.75 |
| 3.2 | repair of rStation 66 (2.3) | VALID (minor wording repair F2) | 0.85 |
| 4 | determinant lines → W_K(A_t) | VALID modulo F1 (sign convention must match §3.1) | 0.85 |
| 5 | rank 15 via Schmid + one degeneration | VALID given computed (H1),(H2),(H4) | 0.85 |
| 6 | Theorem 6.1 (Landherr, transversality, density, IFT, isogeny, contraction) | VALID (minor F3; Landherr theorem number UNVERIFIED) | 0.85 |
| 7 | interface Z ↔ hypothesis of 6.1 via isogeny | VALID | 0.9 |
| — | no VHC / deformation / specialization / CM-HC | VALID (cycles produced pointwise) | 0.9 |

## Detailed findings

### §4 (the new step) — VALID
- **Degrees.** Packet: "u_*:H^8(Y^8,Q)→H^8(A,Q) (dimensions 8 and 8: degree shift 2(dim A−dim Y^8)=0)". dim_C Y^8 = 8 = dim A, so u_* preserves degree. Correct; u_* is induced by the graph, an algebraic correspondence. ✓
- **(4.1).** u = m∘(π aj)^8 and "the Pontryagin product is the push-forward along addition of the cross product, and on a complex torus it is the exterior product of H_1". Correct (H_*(torus) = Λ^*H_1 as Pontryagin ring). The ± depends only on degrees. ✓ (Birkenhake–Lange item number UNVERIFIED, statement standard.)
- **Alternating tensor and sign (load-bearing).** Since u∘P_τ = u for every slot permutation P_τ, and P_τ acts on α_1⊗…⊗α_8 (all of degree 1) with Koszul sign sgn(τ), one gets u_*(α_{τ(1)}⊗…⊗α_{τ(8)}) = sgn(τ)·u_*(α_1⊗…⊗α_8). Hence u_*ω_σ = 8!·u_*(α_1⊗…⊗α_8) ≠ 0 **iff** ω_σ is alternating for *ordinary* interchange of tensor factors (equivalently, invariant under the geometric S_8-action on H^8(Y^8)). For a tensor alternating *with* Koszul signs (= ordinary-symmetric) u_* would give 0. §4 states the correct convention ("alternating for ordinary interchange as in Gale §2"), but §3.1 defines D(ρ') as a "Koszul-signed alternating tensor on separate slots", which is ambiguous and on one reading is the wrong line. See F1.
- **Step 2.** f_k(v) = f_k(εv) = ε f_k(v) ∈ εH^1(Y); f ↦ f(v) is injective (ρ irreducible), so the 8 classes are independent; PD_Y and π_* = ε are G-equivariant once G acts on H^1 by the left action g ↦ (g^{-1})^* (the only action for which Hom_G(ρ,H^1) is defined consistently with g_* on H_1); then β_k = PD_Y(f_k(v)) are independent and lie in one K-eigenspace of H_1(A,C), because the central element iI acts on ρ_σ by the scalar σ(i). The packet's hedge "σ' … determined by the duality convention" is harmless because both lines are produced. ✓
- **Step 3.** deg λ = det(λ|H_1(A,Q)) = N(λ)^8 ✓. Projection formula: λ_*(λ^*x∩[A]) = x∩λ_*[A] = N(λ)^8 (x∩[A]) ✓; hence PD sends the λ^*-eigenvalue c to λ_*-eigenvalue N(λ)^8/c, and σ(λ)^8 ↦ σ̄(λ)^8 ✓. With λ=2+i the nine characters σ^aσ̄^{8−a} are distinct (ζ not a root of unity, verified) ✓. So u_*D(ρ_σ) ⊕ u_*D(ρ̄_σ) = Λ^8H^1_σ ⊕ Λ^8H^1_σ̄ = W_K(A)⊗C ✓, and no K-compatibility of a polarization is needed here ✓.
- **Step 4.** (Alg⊗C) ∩ H^8(A,Q) = Alg for a Q-subspace Alg — correct linear algebra ✓.

### §3.2 repair of (2.3) — VALID
- (i) Residue sequence 0→H^0(K_B)→H^0(K_B(D))→C^r→C→0 gives image R = {Σw=0}; for r≥2 each w_j is a nonzero linear form on R, so H_j is a proper hyperplane, and a divisor of a section avoids t_j iff its residue there is nonzero. ✓
- (ii) For r≥3, w_j, w_k are independent on R (for r=2, w_1 = −w_2, correctly excluded) ✓. H_j = P H^0(K_B(D−t_j)); strictness of H^0(K_B(D−2t_j)) ⊊ H^0(K_B(D−t_j)) follows from h^1(K_B(D−2t_j)) = 0, which holds because deg K_B(D−2t_j) = 2g−4+r ≥ 2g−1 **for r≥3**. The packet's justification "deg ≥ 2g−1 when r ≥ 2" (applied to D−t_j) is phrased for the wrong bundle; but (ii) is only used for r≥3 where the correct bound holds, so this is a wording fix (F2). g=0, r≥3: sections are polynomials of degree r−2 ≥ 1; vanishing to order ≥2 at t_j is a proper condition ✓.
- r=2: the torsor already splits (from Gale (3.9), only one ratio w_2/w_1 = −1 is constant) — plausible and consistent with the formula quoted; r=0: no hyperplanes ✓. r=1 is not mentioned; it cannot occur for a connected cyclic cover (abelian monodromy: product of commutators × γ_1 = 1 ⇒ γ_1 = 1). Not a gap.
- Moving-divisor/Weierstrass argument: a disk transverse to H_j at a general point (on no H_k, Δ ≥ t_j simply) has exactly one root crossing t_j with winding number 1; Kummer monodromy is χ(γ_j)^{±1}, whose order is the inertia order — the sign ambiguity does not affect the order ✓. The rule itself is Gale §3.2: UNVERIFIED-UPSTREAM.

### §3.1 at M = 2 — VALID conditional
- Smooth quadrics, points, projective spaces and projective bundles over them have cohomology spanned by algebraic classes ✓; correspondences preserve algebraicity ✓. So "supplied ⇒ algebraic" holds **given** that "supplied" means exactly "contained in images under algebraic correspondences of the full cohomology of these sources". That definition and the M=2 source list are UNVERIFIED-UPSTREAM.
- Independence of v: for v' ≠ 0 there is x ∈ E[G] with ρ'(x)v = v', and x^{⊗r} (a combination of graphs) maps D(ρ') onto D'(ρ'). ✓
- K is a splitting field for G (W(E8) reps are rational; central character via iI) ✓; Brauer induction may need a larger E, harmless since Prop. 3.1 only asserts C-span.
- Inertia: all order 2 ✓; r = 8 ✓.

### §§1–2, 5–7 interface — VALID
- A_t: H^{1,0} = M_σ^{1,0} ⊕ M_σ̄^{1,0} = 4+4 ⇒ K-Weil eightfold, signature (4,4); (W,h) constant by flatness ✓. My exact check of T_5's S: skew-Hermitian, det(iS)=1, signature (4,4) ✓.
- Period map = parabolic cohomology: standard (Dettweiler–Wewers §§2–3), dim_K V_par = 8 = dim M_σ consistent ✓ (cited, not re-proved).
- Rank 15: caterpillar sub-products are 1 (b·b, s·s, and the nested prefixes) ✓. Isotropy of I from N_eN_f = 0 and N^* = −N (from T unitary, N²=0) ✓. F_∞ ∩ I_σ = 0 via definiteness on exp(zN)F_∞ ∈ D ✓; dim count V_σ = F_∞ ⊕ I_σ ✓; injectivity of Σc_eN_e ↦ [ΣcN] ✓; K-independence ⇒ C-independence after ⊗_σ C ✓; derivative limit (exp(zN) is a biholomorphism of Ď, second term → 0 as s_e → 0) ✓; openness of rank ✓; constant-rank ⇒ smooth hypersurface germ ✓. Schmid 1973 (4.12) is the several-variable nilpotent orbit theorem — statement as quoted is standard; theorem number not fetched (UNVERIFIED citation number only).
- §7: A' with Hermitian space (W,h) and period Φ̃(t) has a K-linear rational Hodge isometry H^1(A') ≅ H^1(A_t) ⇒ K-isogeny (Hom^0 = Hom of Q-HS) ⇒ f^* carries W_K(A_t) onto W_K(A') algebraically ✓. Hypothesis of 6.1 holds ✓.
- Theorem 6.1 proof: Landherr (rank, discriminant, local signatures) gives h_A ⊥ h_S ≅ h with h_S = diag(1, −δ(h)/δ(h_A)) ✓ (dimension count 6+2=8, signature (3,3)+(1,1)=(4,4) ✓). Rank-one directions span Hom(P,Q) and U(4)×U(4) acts transitively on them, so a complex-line tangent T_{s0}D(h_S) can be moved off the hyperplane T_zZ ✓. Cayley density ✓ (U(m,m) connected). IFT holomorphic in s with continuous real parameter ✓. Isogeny step ✓. Contraction: Λ^2H^1_σ(S)∪Λ^2H^1_σ(S) = 0 and the σ/σ̄ lines of S pair perfectly, so the contraction W_K(A×S)⊗W_K(S)→W_K(A) is surjective over C, hence over Q by descent; Lefschetz (1,1) on S ✓.

### No forbidden inputs — VALID
Every cycle is built at a fixed t (§3 pointwise, §4 graph of u, §6 isogeny + product + contraction). No VHC, deformation/specialization of cycles, or CM-HC is invoked in the packet's text. Whether the *upstream* Gale/rStation proofs avoid them cannot be checked from the packet (they claim "CM Hodge theorem [Gale ref. 17] … not used at M=2").

## Findings / required repairs

- **F1 (GAP, repairable; P2; conf 0.7).** §3.1 defines D(ρ') as a "Koszul-signed alternating tensor on separate slots", §4 uses "alternating for ordinary interchange". By the computation above, u_*ω = 0 for the graded-alternating (= ordinary-symmetric) tensor. Repair: define D(ρ') in §3.1 explicitly as Λ^r of the span of the f(v) inside H^1^{⊗r} with ordinary signs (equivalently, the line on which the geometric S_r-action on H^r(Y^r) is *trivial*), and confirm this is the line rStation 66 / Gale (3.5) supplies (the C^n/N quotient construction points to the geometric-invariant line, so the repair is likely a wording fix).
- **F2 (wording; P3).** §3.2(ii): replace "deg ≥ 2g−1 when r≥2" by "deg K_B(D−2t_j) = 2g−4+r ≥ 2g−1 when r≥3, so h^1 = 0".
- **F3 (wording; P3).** §6/§0 "arbitrary rational polarization": h_A requires a K-compatible polarization; state that E + i^*E is one (sum of polarizations), and that W_K(A) does not depend on the choice.
- **F4 (citations).** Theorem numbers for Landherr (Scharlau Ch. 10), Birkenhake–Lange (Pontryagin ring), Schmid (4.12) are not verified (nothing fetched); statements relied on are standard.

## UNVERIFIED-UPSTREAM (load-bearing)
1. rStation 66 Theorem B (M=2): "for a connected Galois cover with inertia orders dividing 2, D(ρ') is contained in the sum of images under algebraic correspondences of the cohomology of projective bundles over F_2^{r'−2}, points or projective spaces."
2. OpenAI Gale preprint Lemmas 3.1, 3.2, 3.4 ((3.3)–(3.13)), Prop. 3.3 (quadric case), closure part of Companion 2.1(i).
3. rStation 40 v4 §2, §8.2 (Brauer induction with cancellation by perfect contractions; in particular that D(R_−^∨) is itself supplied so the contraction is algebraic).
4. The computational output (generation of G, Fox-calculus N_e, (H1)–(H4), dim span = 15): not reproducible from the packet; only the Gram/S data were re-checked.

## Overall verdict
**VALID modulo (a) the unrefereed upstream inputs listed above and (b) the repairable convention gap F1.** The packet's own new contributions — §4 (determinant lines → W_K), §3.2 repair, §5 rank-15 argument, and the §5/§6/§7 interface — are correct as written up to minor wording fixes. Overall confidence 0.75 (the main residual risk is upstream, not in this packet). Not a proof of the Hodge conjecture; not even unconditional for Q(i)-Weil sixfolds until rStation 66 Thm B / Gale Lemma 3.4 / rStation 40 §8.2 are refereed.

## Undecided
- Correctness of the upstream supply theorem (items 1–3).
- Whether the upstream determinant line uses the ordinary-alternating convention (F1).
- The unreproduced monodromy computations (dim span{N_e} = 15 at the T_5 caterpillar).
