# Blind referee report AS-3: "Weil classes on every Q(i)-Weil sixfold are algebraic" (standalone note)

- Packet: `/tmp/as-packets/as3-qi-note.md`, 180 lines, recomputed sha256 `71c5472bcb8d951fc8965a8af7cd89bdf3d971a04b002835e9ba9daa1f6ca755` (`shasum -a 256`).
- Isolation: I read only my assigned packet (`ls` of `/tmp/as-packets/` also showed the filenames as1/as2, which I did not open). I opened no HoDeLab file except to write this report. No git, no sub-agents, no web fetches: the external citation numbers below are not verified (see "Undecided").
- Scope: a working-level check. This note does **not** prove the Hodge conjecture. The note says the same (line 12, and the Scope paragraph).

## Exact arithmetic checks (Python, `fractions`)
| item | packet claim | recomputed |
|---|---|---|
| \|G\| = 2\|W(E8)\| (since (iI)^2 = -I ∈ W(E8)) | 1393459200 | 2·696729600 = 1393459200 ✓ |
| b = iB, B^2 = -I ⇒ b^2 = I; rk(b-I) = 4 | stated | B has eigenvalues ±i, 4 each ⇒ b has eigenvalue -1 with multiplicity 4 ✓ |
| Chevalley–Weil: dim M_σ = -2·8 + Σ codim Fix | 8 | -16 + (4+4+16·1) = 8 ✓ |
| dim M_σ^{1,0} = -8 + Σ ½·codim | 4 | -8 + 24/2 = 4 ✓ |
| ζ = (2+i)/(2-i) | (3+4i)/5 | 0.6+0.8i ✓; this is not an algebraic integer, so not a root of unity ✓ |
| degree of λ = 2+i on A (dim_Q H^1 = 16) | N(λ)^8 | 5^8 ✓ |
| §4 Step 2 constant | ±8! | each term has sgn(τ)^2 = 1, so 8! = 40320 ✓ |
| caterpillar curves | 15 | 9 pairs + {1..4, …, 1..14} (6) = 15. This is a valid pants decomposition of the 18-punctured sphere ✓ |
| §3.2(ii) degree | 2g-4+r ≥ 2g-1 iff r ≥ 3 | (2g-2+r) - 2 ✓ |
| §6 δ multiplicativity | δ(h) = δ(h_A)δ(h_S) | (-1)^{r_A+r_S} det_A det_S ✓; signature (3,3)+(1,1) = (4,4) ✓ |

## Verdict table
| # | section / item | verdict | conf. |
|---|---|---|---|
| 1 | §0–§1 group, ρ, factor M_8(K), A_t, signature (4,4), dim D(h) = 16 | VALID | 0.85 |
| 2 | §2 parabolic-cohomology identification and period map | VALID (cited) | 0.8 |
| 3 | §3.1 ordinary vs Koszul alternation (correction folded in) | VALID, folded in cleanly | 0.85 |
| 4 | §3.1 "Why M=2": undefined `r'` | GAP (repairable, notational) | 0.9 |
| 5 | §3.2(ii) Riemann–Roch (correction folded in) | VALID | 0.9 |
| 6 | §4 Steps 1, 3, 4 (Pontryagin, PD eigen-bookkeeping, rational descent) | VALID | 0.85 |
| 7 | §4 Step 2 independence of the β_k (correction folded in) | GAP (repairable): convention for ε on H^1 vs im j^* | 0.6 |
| 8 | §5 rank 15 via nilpotent orbit | VALID given COMPUTED data | 0.8 |
| 9 | §6 K-compatible polarization E' (correction folded in) and transfer | VALID | 0.85 |
| 10 | §7 assembly | VALID | 0.85 |
| 11 | Notation clashes across sections | GAP (repairable, presentation) | 0.9 |
| 12 | Dependency table vs §3.3 / scope | GAP (repairable): inaccurate rows and leftover "audit" heading | 0.9 |
| 13 | Attribution paragraph | VALID, but has a leftover pointer to the internal working file | 0.85 |

## Detailed findings

### F1 (§4 Step 2): the β_k may be computed from vectors outside im j^* (GAP, repairable; P2; conf. 0.6)
Step 2 says: "By (1.1) the vectors f_k(v) … form a basis of the σ-eigenspace H^1(A,C)_σ under the identification H^1(A)=εH^1(Y)". It then proves independence by showing that "x↦j_*PD_Y(j^*x) is injective".

That argument only covers vectors in im j^*. With j = π∘aj, im j^* is the transpose of π_* = ε (on H_1). Under the pullback action g^*, that image is ε^*H^1(Y). The vectors f_k(v) instead lie in εH^1(Y) for the left G-action used to define Hom_G(ρ, H^1). With the usual convention (g^{-1})^*, that is the image of the antipode ε^ι = Σc_g g^{-1}.

When ε^ι ≠ ε^*-compatible, the note has not shown f_k(v) ∈ im j^*. Then π_* = ε could kill part of PD_Y(f_k(v)): the product εε^ι can be a non-isomorphic, even zero, map between the two lines. The phrase "under the identification" hides this, and the σ' hedge covers only which eigenspace is meant, not whether the image is nonzero.

The conclusion is very likely true: with consistent conventions, PD carries g^* to (g^{-1})_*, and then PD_Y(f_k(v)) ∈ εH_1. But the written proof does not establish it.

**Fix (any one):**
- (a) Choose ε self-adjoint for the positive involution g ↦ g^{-1} on M_8(K), i.e. orthogonal projection onto a line for a G-invariant positive Hermitian form on ρ. Such primitive idempotents exist. Then ε^ι = ε and im j^* = εH^1.
- (b) Fix the convention explicitly: G acts on H^1 by (g^{-1})^*. Note PD_Y(g^*α) = (g^{-1})_*PD_Y(α). Deduce PD_Y(εH^1) = εH_1, so π_* acts as the identity on PD_Y(f_k(v)). Then β_k = aj_*PD_Y(f_k(v)), which are independent because aj_* and PD_Y are isomorphisms. This also makes the Hodge–Riemann paragraph unnecessary.

### F2 (§3.1): undefined symbol r' (GAP, notational; P3; conf. 0.9)
"the sources are projective bundles over F_2^{r'-2}". Here r' is never defined: r is the multiplicity in §3.1, and the branch-point count in §3.2 is also called r.

**Fix:** write "projective bundles over F_2^{s-2}, where s is the number of branch points of the cyclic quotient covers occurring in §3.2".

### F3: notation clashes (GAP, presentation; P3; conf. 0.9)
These letters are overloaded within short distances:
- **r:** the multiplicity in §3.1, the number of branch points in §3.2 ("n=2g(B)+r-2"), and the half-rank in §6 ("rank 2r").
- **n:** half the dimension in §0, and n = 2g(B)+r-2 in §3.2.
- **Z:** the quotient C^n/N in §3.2, and the hypersurface in §§5–7.
- **N:** the kernel subgroup in §3.2, the integer clearing denominators in §1, the norm N(λ) in §4, and the nilpotent N = ΣN_e in §5.
- **D:** the branch divisor in §3.2, the determinant line D(ρ') in §3.1, and the domain D(h).
- **M:** the inertia bound in §3.1/§3.2, the multiplicity spaces M_σ, and M_8(K).
- **Δ:** a divisor in §3.2(i)–(ii), Δ^n ⋊ S_n, the disks Δ_s, and Δ^{15}.
- **m:** the cyclic degree in §3.2, and the signature parameter in §6.

**Fix:** rename the local §3.2 symbols, for example s for the branch-point count, ℓ = 2g(B)+s-2, 𝒵 = C^ℓ/N', B_D for the branch divisor, E_Δ for the divisor, and d_c for the cyclic degree. Also write Nm for the norm and 𝐍 for the nilpotent.

### F4: dependency table is inaccurate in scope (GAP; P3; conf. 0.9)
- The heading still reads **"Dependencies and audit record."** The audit column has been removed, so the heading is a leftover. **Fix:** rename it "Dependencies".
- The row "§3.2 | OpenAI Gale Lemmas 3.1, 3.2, 3.4; Companion 2.1(i) closure" omits **Proposition 3.3 (Fermat/quadric supply)**. §3.3 lists it as used ("Proposition 3.3 (Fermat supply; at M=2 only the quadric case)"), and §3.1's "Why M=2" relies on it. **Fix:** add "Prop. 3.3 (quadric case)".
- The rows file these inputs under "§3.2", while the note enumerates them in §3.3. **Fix:** label them §3.1–3.3.
- Deligne, Hodge III Prop. 8.2.5 is invoked in §3.2 ("Detection … by Deligne's weight argument") but is missing from the table. **Fix:** add a row "§3.2 | Deligne Hodge III 8.2.5 | CITED".
- The row "§6 | rStation 67 Thm B; Landherr; Lefschetz (1,1) | unrefereed preprint, reproduced in full" labels refereed standard results as unrefereed. **Fix:** split it into "rStation 67 Thm B: unrefereed, proof reproduced" and "Landherr (Scharlau Ch. 10), Lefschetz (1,1), density of U(h)(Q): standard/CITED".
- §4 also uses the Pontryagin ring (Birkenhake–Lange) and §1 uses the Chevalley–Weil formula, which the table does not list as CITED. **Fix:** add both (the §1 row could read "COMPUTED via Chevalley–Weil (CITED)").

### F5: leftover pointer in the attribution paragraph (P3; conf. 0.85)
Line 14: "This note folds in errata 1–7 of the working file `research/notes/ap1-qi-weil-volumefree-proof.md`." A standalone note should not depend on an internal working file's errata numbering. **Fix:** delete the sentence, or replace it with "Supersedes the working version." The attribution itself (rStation 67 first claim; §6 = rStation 67 Thm B; §3 = rStation 66 Thm B ← Gale Lemma 3.4 + rStation 40 v4; contributions (a)–(c)) matches the body.

### Folded-in corrections: status
- **Ordinary vs Koszul alternation (§3.1, §4):** clean.
  - §3.1 defines the line as alternating for **ordinary** interchange and explains, correctly, that the Koszul sign of the geometric S_r-action makes it S_r-invariant.
  - §4 Step 2 says "ordinarily alternating, as in §3.1". The ±8! computation is consistent with that: sgn(τ)^2 = 1, and the PD sign is independent of the α_k.
  - No leftover Koszul wording.
- **Riemann–Roch in §3.2(ii):** correct.
  - deg K_B(D-2t_j) = 2g-4+r ≥ 2g-1 for r ≥ 3, so both spaces are nonspecial and their dimensions differ by 1.
  - The edge cases r = 0, 1, 2 are handled.
- **Independence of the β_k:** present, but see F1.
- **K-compatible polarization (§6):** E' = E + E(i·, i·) is a polarization.
  - E(ix, iJy) = E(ix, J(iy)) because i commutes with J, which gives positivity.
  - E'(ix, iy) = E' because i^2 = -1.
  - The transition sentence "W_K(A) does not depend on it" is present.
- **Transitions:** the truncated displays are completed on the next lines (§2 ends "The period map of the family A_t is"). No missing transitions found.

### Other checks (VALID)
- **§4 Step 3:** PD maps the λ^*-eigenvalue c to the λ_*-eigenvalue N(λ)^8/c, which exchanges the σ^8 and σ̄^8 parts. This is correct, and λ = 2+i separates the nine summands.
- **§5:** the argument for F_∞ ∩ I_σ = 0 is correct: x ∈ F_∞ ∩ I has Nx = 0, so x ∈ exp(zN)F_∞, which forces h-definiteness against isotropy. The tangent-independence argument is correct. K-independence of the 15 N_e implies C-independence. Isotropy of I follows from N_eN_f = 0, as stated.
- **§6:**
  - Landherr's classification applies to Hermitian forms over a CM quadratic extension of Q: rank, discriminant modulo norms, and signature.
  - The rank-one directions span Hom(P, Q).
  - U(m,m) is connected, so density of the rational points holds.
  - The final contraction pairs the σ-line of S with the σ̄-line and is surjective.

## Overall verdict
**Working-level VALID with repairable gaps; not ready to circulate as-is.** Conditional on the unrefereed inputs (rStation 66, 67, 40 v4; Gale), the argument structure is sound and the arithmetic checks out. One mathematical write-up gap needs a one-paragraph fix (F1, §4 Step 2 convention). The rest is presentation and scope bookkeeping: the dependency table is inaccurate, the "audit" heading and internal errata pointer are leftovers, an undefined r' appears, and there are many notation clashes (F2–F5). Nothing in the note claims a proof of the Hodge conjecture.
**Overall confidence: 0.7.**

## Undecided items
- Schmid (1973) numbering. The nilpotent orbit theorem may be numbered (4.9) rather than (4.12), and the exact numbering of the Landherr and Birkenhake–Lange citations is also unchecked; none of these was fetched. The note itself flags them UNVERIFIED.
- The COMPUTED inputs were not available in the packet: the roots a_k, generation of G, the Fox-calculus N_e, and dim span = 15. I did not re-run `ak2-qi-18pt-eightfold.py`.
- Correctness of the unrefereed upstream statements: rStation 66 Thm B at M=2, Gale Lemma 3.4, and rStation 40 v4 §8.2 Brauer cancellation.
