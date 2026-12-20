# AH0: second blind review of Severn's G32 preprint (hexagon:2610.00246v3): Lemma 4.3, Proposition 4.6, Section 6

Reviewer: blind adversarial referee (second independent review of Lemma 4.3 and Proposition 4.6; first review of Section 6).
Date of all retrievals and computations: 2026-12-20.
Scope: only the packet listed below, plus published sources fetched in this run. I did not read the preprint itself, its certificate archive, the author's companion preprints, or any project file.

## 1. Provenance

### 1.1 Input
- Packet: `/tmp/ah-packets/ah0-g32-second-packet.md`, sha256 `479c18f1f24df0892f43c27940fee16ae4f4b1e5bdf08adcc7e9a4eb8b8b45d9` (matches the 479c18f1...45d9 given in the assignment). The file is valid UTF-8 (0 replacement characters on decoding). I read all 793 lines from a decoded copy at `/tmp/ah-rev-1/packet_u.txt`.
- Line numbers quoted below as "packet l.N" refer to that copy, which is byte-identical in content to the packet.

### 1.2 Sources fetched (all on 2026-12-20)
| Source | URL | sha256 of file | Used for |
|---|---|---|---|
| C. Schoen, Hodge classes on self-products of a variety with an automorphism, Compositio 65 (1988) 3-32 | https://www.numdam.org/article/CM_1988__65_1_3_0.pdf | 3794a85d...ecdc73 | Thm 2.0 (p.11), Lemma 2.2 (p.13), transversality (p.14), Lemma 2.5 (p.15), Lemma 2.8 (p.18), Sublemma 2.9 (p.19), Cor 3.1 (p.24). I read journal pp. 18-20 from rendered page images, because the text layer is garbled. |
| C. Schoen, Addendum, Compositio 114 (1998) 329-336 | https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D00460E4E67FC245D3C2943B5758216E/S0010437X98000682a.pdf/addendum_to_hodge_classes_on_selfproducts_of_a_variety_with_an_automorphism.pdf | 6b93d836...1633ec | To check whether it modifies Lemma 2.8 or Sublemma 2.9. It does not (searched for "2.8", "2.9", "Sublemma", "prime"). It concerns the polarization hypothesis of Schoen's Thm 3.2, which the preprint does not use. |
| J. S. Milne, Lefschetz classes on abelian varieties (author's version of Duke 96 (1999)) | http://jmilne.org/math/articles/1999aP.pdf | 28ae245e...77fe53 | Definition of C(A) and S(A) (§1, p.6), Lemma 3.1 (p.14), Theorem 3.2 (p.15) |
| P. Schapira, An Introduction to Categories and Sheaves, version dated 01/10/2023 | https://webusers.imj-prg.fr/~pierre.schapira/LectNotes/CatShv.pdf | bfc99466...2de3fec | Theorem 11.3.6 (base change formula), p.211 |
| B. van Geemen, An introduction to the Hodge conjecture for abelian varieties (CIME notes) | https://sites.unimi.it/vangeemen/cime.pdf | d0d94cb7...907b79f | Lemma 5.2 (definition of H, discriminant, signature (n,n)) |
| Hatcher, Algebraic Topology, §3.2 | https://pi.math.cornell.edu/~hatcher/AT/AT.pdf | **fetch failed (HTTP 404)** | The Delta-complex cup-product citation [7, §3.2] in Lemma 6.2 is therefore UNVERIFIED as a citation. The formula it supports is tested computationally (§3.3). |

Not fetched: Katz [8] and Frediani-Ghigi-Penegini [4]. The steps in scope do not need them.

### 1.3 Computations (exact arithmetic; scripts and logs in `/tmp/ah-rev-1/`)
All GAP runs use `~/opt/gap-4.14.0/gap` and exact cyclotomic arithmetic (E(3) = omega). Python uses `fractions.Fraction` only.
| Script | Log | What it does |
|---|---|---|
| `mats.g` | (data) | My reconstruction of r1, r2, x, y from the garbled Appendix A (details in §3.3.1). |
| `check1.g` | `check1.out` | Checks the stated properties of the reconstruction: unitarity, r1 r2 x y = 1, characteristic polynomials and orders, det r1 = omega, \|G\| = 155520, \|Z(G)\| = 6, [G:G'] = 3 with G' = ker det, dim_K K<r1,r2,x> = 16, all irreducible characters K-valued, 102 classes. |
| `perms.g`, `perms2.g` | `perms.out`, `perms2.out` | Enumerates transitive product-one tuples of cycle types [2,4],[2,1^4],[2,1^4],[3,3] in S6 and finds 4 classes under S6. The four printed representatives lie in the four distinct classes, each generates S6, and the product convention is function composition. |
| `lemma62.g` | (library) | Literal implementation of the Lemma 6.2 formula; the parameter space Z in reduced row echelon form (TriangulizedNullspaceMat); greedy choice of vectors independent modulo the radical. |
| `g32par.g` | `g32par.out` | Prop. 6.3 for each of the four permutation classes: the 24-dimensional tuple, dim Z, rank, radical, Gram matrix, determinant, and comparison with the printed h0. |
| `test_unimod.g` | `test_unimod.out` | Independent test of Lemma 6.2: integral regular-representation local systems for Galois covers with groups Z/2, Z/3, Z/4, S3. The Lemma 6.2 form on the integral parabolic lattice should be unimodular of rank 2g. |
| `test_sig.g` | `test_sig.out` | Independent test of Lemma 6.2: rank-one local systems (m = 3, 4, 6). The signature of the Hermitian form should equal the Deligne-Mostow Hodge numbers {sum mu - 1, r - 1 - sum mu}. |
| `test_push.g` | `test_push.out` | Test of the pushforward step of Prop. 6.3, H^1_par(P^1_s, phi^*L) = H^1_par(P^1_z, L (x) phi_*K), on a double cover with rank-one L (determinants and signatures compared). |
| `arith.py` | `arith.out` | Reconstructs phi from phi' and checks phi', the critical-value quadratic and the fibres over 5 and -7. Factors the characteristic polynomial of h0 and gives float root approximations (illustrative only). Hilbert symbols (d,-3)_v for d = -2/81, -1, 2. |

Total run time is under 10 s.

## 2. Verdict table

Labels: VALID / GAP (repairable | structural) / FALSE for proof steps; COMPUTED / CITED / UNVERIFIED for claims.

| Item | Step | Verdict | One-line justification |
|---|---|---|---|
| **Lemma 4.3** | (a) Finiteness and chi-parts: H*(F_i,C)_chi = H*(E_i,(beta_{i*}C)_chi\|E_i) | VALID | beta_i is finite, so (beta_i\|F_i)_* C = (beta_{i*}C)\|E_i and pushforward is exact; isotypic projection is exact in characteristic 0. |
| | (b) Stalk argument: chi-part vanishes where the stabilizer contains nontrivial inertia, including gcd(alpha_j,m) > 1 | VALID (CITED) | The stalk is C[Z/m / Stab], and a faithful chi restricted to a nontrivial Stab is nontrivial. Over S_{j,i} the stabilizer contains d_j Z/m of order m/d_j > 1 because 1 <= alpha_j <= m-1 (Schoen p.10 local model; p.15 Lemma 2.5 local equation). |
| | (c) Schoen Lemma 2.5: E_i is not a branch divisor (multiplicity alpha_{2i-1} + alpha_{2i} = m) | VALID (CITED) | Schoen p.15: "The exceptional divisor for each blow up ... has multiplicity alpha_{2t-1} + alpha_{2t} = m ... does not contribute to the branch locus". For exponent 6 with m = 12: 6 + 6 = 12. |
| | (d) (beta_{i*}C)_chi\|E_i = j_!L, with L of rank one and monodromy chi(alpha_j) != 1 around S_{j,i} | VALID | By (2.5) beta_i is étale over E_i \ union S_{j,i}, so the chi-part is a rank-one local system there. The stalks vanish on the complement by (b). In a fibre, a small loop around S_{2i-1,i} is a meridian (transversality), with monodromy chi(1)^{±alpha_{2i-1}} != 1. |
| | (e) Geometry on the P^1-bundle E_i: two disjoint sections, all other S_{j,i} meet E_i in whole fibres | VALID (CITED) | Schoen p.14: all intersections of the S_{j,i} are transverse. p.19: "two disjoint sections ... E_i ∩ S_{2i-1,i} and E_i ∩ S_{2i,i}", "R = (rho_i\|E_i)^{-1}(ℛ)". Transversality gives the whole-fibre statement for every j outside {2i-1, 2i}. |
| | (f) iota_k^* j_! L = (j_k)_!(L\|...) | VALID | Extension by zero commutes with restriction to a closed subspace (check on stalks). |
| | (g) H_c^*(C^x, L) = 0 for nontrivial rank-one L | VALID | H^0_c = 0; H^2_c is dual to H^0(L^dual) = 0; Euler characteristic 0. The case "Pi_k inside some S_{j,i}" gives the zero sheaf. |
| | (h) Proper base change: (R^b p_* j_!L)_k = H^b(Pi_k, iota_k^* j_!L) | VALID (CITED) | Schapira 01/10/2023, Thm 11.3.6, formula (11.3.3) "(Rf_!F)_y ≃ RΓ_c(f^{-1}(y); F\|f^{-1}(y))". p is proper and Pi_k is compact. Leray then gives H*(E_i, j_!L) = 0. |
| | (i) Conclusion: suffices for Schoen Thm 2.0 and Cor 3.1 "without the choice of a prime" | VALID (CITED) | Schoen p.18: "To prove the lemma it suffices to show that no primitive G~/G-character appears in ... H^n(F_i, C)". The prime p occurs only on pp.18-19 (Lemma 2.8 and Sublemma 2.9). Cor 3.1 (p.24) is deduced from Thm 2.0 by Lieberman and hard Lefschetz, with no prime. |
| **Prop. 4.6** | (a) Gamma and its U-invariance (characters, t_i = sign n_i, order-2 coordinates) | VALID | Z_i has character -t_i a(chi_i) on free coordinates and a(chi_i) on order-2 coordinates, by Lemma 4.4 with t = -1 moving omega since 3 \| m. The sum is e_rho - sum n_i a(chi_i) = 0, and the order-2 part vanishes since n_i ≡ \|n_i\| mod 2. U acts trivially on the top cohomology of P_i (determinant 1, because the restricted polarization is preserved; equivalently, sum_t a(chi^t) = 0 by Lemma 4.4). |
| | (b) Degrees | VALID | sum\|n_i\|h_i + [sum\|n_i\|(phi(m_i)-1)h_i + 6] - sum\|n_i\|phi(m_i)h_i = 6. |
| | (c) iota_0 and pi, pi∘iota_0 = [N_0], U-equivariance of pi^* | VALID | On X' = im(N_0 e) one has N_0 e = [N_0] because e^2 = e. U commutes with Q[G], so pi^* is U-equivariant when H^1(X') is identified with (N_0 e)^* H^1(J(C)). |
| | (d) S(J(C)) ⊆ U | VALID (CITED) | Milne §1 p.6: "S(A) is the largest algebraic subgroup of Sp(e^D) whose elements commute with the endomorphisms of A". Q[G] ⊆ End^0(J(C)). |
| | (e) Statement of Milne Thm 3.2 | VALID (CITED) | Quoted verbatim correctly: "For any abelian variety A over Ω and integer r ≥ 0, the k-algebra H*(A^r)^{S(A)} is generated by divisor classes." |
| | (f) Use of Milne Lemma 3.1 for complex invariants | GAP (repairable, citation-level) | Lemma 3.1 is stated for k^al (= Q-bar), not C. The passage from Q-bar to C is a one-line argument (or use Milne Remark 1.6 to apply Thm 3.2 with k = C). |
| | (g) Gamma is algebraic (a C-combination of algebraic classes) | VALID | iota_0^* pi^* Gamma = N_0^{deg Gamma} Gamma, and pi^*Gamma is a C-combination of products of divisor classes. |
| | (h) The contraction is nonzero | VALID | Every c_{i,t} != 0 since y_i is a nonzero rational element of a one-dimensional F_i-space. v_{i,t} ∪ Z_i = 0 for t != t_i (Λ^{2h}V_t = 0). The same holds with -t_i for w-bar. |
| | (i) Rational descent | VALID | W_K ⊗ C ⊆ 𝒵 ⊗ C and W_K ⊆ H^6(Q) give W_K ⊆ (𝒵 ⊗ C) ∩ H^6(Q) = 𝒵. |
| **Prop. 6.1** | K-(anti)linear isomorphism H^1(A_rho) ≅ V_par, H = rational multiple of h_par | VALID | Steps 1-4 check, with the conventions made explicit in §3.3.2. Scaling by r in Q^x multiplies det by r^6 = Nm(r^3), and conjugation fixes the rational det. |
| **Lemma 6.2** | Statement (formula for S; independence of a_i; vanishing on coboundaries; skew-Hermitian) | VALID (COMPUTED tests) | The formula gives a unimodular alternating form of rank 2g on integral H^1 for 11 test covers and the correct Hodge signatures for 16 rank-one systems. Skew-Hermitian, coboundaries and ker-tuples in the radical were checked exactly on the G32 data. |
| | Proof | GAP (repairable, notational) | The display labelled "S(b,a)" is the complex conjugate of S(b,a) as defined by the lemma, so "S(a,b) + S(b,a) = 0" is literally false (it fails at a = b = z_1). The intended identity S(a,b) + conj S(b,a) = 0 is what is proved. The Hatcher citation is UNVERIFIED (fetch failed). |
| **Prop. 6.3** | Reduction to C_0 (Lemma 3.4); pushforward to P^1_z; rigidity conjugation; four permutation classes | VALID (COMPUTED / given) | Exactly four S6-classes, the printed representatives one per class, all generating S6 (COMPUTED). phi' and the critical values check (COMPUTED). Rigidity (§5.2) is assumed per packet note 1. The pushforward step is standard and was tested on an example (COMPUTED). |
| | Gram matrix h0 | COMPUTED (reproduced exactly) | From my reconstructed matrices, the RREF basis of Z and the greedy choice give indices z_1, z_2, z_3, z_4, z_25, z_27. delta·S on them equals the printed h0 entry for entry, for all four classes. dim Z = 120, rank 6, radical of dimension 114 = 24 coboundary + 90 kernel tuples. |
| | Determinant -2/81 | COMPUTED | det h0 = -2/81 exactly, for all four classes. |
| | Signature (3,3) | COMPUTED | The characteristic polynomial is x^6 - 4/3x^5 - 26/9x^4 + 41/27x^3 + 19/27x^2 - 22/81x - 2/81 = (x^2 - 2/9)(x^4 - 4/3x^3 - 8/3x^2 + 11/9x + 1/9). Since a Hermitian matrix has only real roots, Descartes' rule gives exactly 3 positive and 3 negative roots. Float roots -1.3258, -0.4714, -0.0781, 0.4714, 0.4739, 2.2634 match the printed values. |
| | Class -2 in Q^x/Nm K^x | COMPUTED | -2/81 = -2·Nm(1/9). The Hilbert symbols (-2,-3)_v are -1 at v = 2 and v = ∞ and +1 at v = 3, so -2 is not a norm. The quotient -2/(-1) = 2 has (2,-3)_2 = -1, so the class differs from the split class (-1)^3. |
| | Constancy on Hur° (Lemma 3.4) | VALID | Lemma 3.4 gives constancy on connected components, and Hur° contains C_0 by definition. The signature (3,3) also follows from the Hodge numbers in Lemma 3.6. |

## 3. Line-level discussion

### 3.1 Lemma 4.3 (packet ll. 272-312)

Schoen's reduction. Packet l. 274-275: "Schoen's Lemma 2.8 reduces to the statement that no primitive character of Z/m occurs in H*(F_i,C) [15, p. 18]". CITED. Schoen p.18 derives from the excision diagram the long exact sequence ... -> H^n(W_{i-1}) -> H^n(W_i) ⊕ H^n(K'_{i-1}) -> H^n(F_i) -> ... and states "To prove the lemma it suffices to show that no primitive G~/G-character appears in the decomposition of the representation H^n(F_i, C)". I checked the reduction. If x ∈ H^n(W_i)_chi, then (x,0) maps to H^n(F_i)_chi = 0, so x lies in phi^*H^n(W_{i-1}).

Step by step:
1. "Since beta_i is finite, H*(F_i,C)_chi = H*(E_i,(beta_{i*}C)_chi|E_i)": VALID.
2. "The stalk of beta_{i*}C at a point is the permutation module ... its chi-part vanishes at every point whose stabilizer contains nontrivial inertia, because a primitive character is faithful": VALID. The fibre is a single Z/m-orbit, because (S^hX)_i = W_i/(Z/m) (Schoen p.12 diagram and p.15). The case gcd(alpha_j,m) = d_j > 1 is covered as follows. In Schoen's local model (p.10, and Lemma 2.5, p.15) the normalization of v^m = u·s^alpha has d components, each totally ramified of degree m/d over s = 0. So the stabilizer of a point over S_{j,i} contains d_j Z/m, of order m/d_j >= 2 since 1 <= alpha_j <= m-1 (Schoen p.12: "with 1 <= alpha_j <= m-1"). For m = 12 and alpha = 6 the inertia has order 2.
3. "By Schoen's Lemma 2.5, E_i is not a branch divisor of beta_i: its multiplicity in the branch locus is alpha_{2i-1} + alpha_{2i} ≡ 0 (mod m)": CITED (Schoen p.15, proof of Lemma 2.5). Schoen also states (p.15) that "the branch locus of the map beta_i is supported on ∪ S_{j,i}", which makes the strict transforms of earlier exceptional divisors harmless too.
4. "(beta_{i*}C)_chi is j_!L ... with monodromy chi(alpha_j) != 1 around S_{j,i}": VALID. A constructible sheaf whose stalks vanish on a closed set Z is j_!j^* of itself. On E_i \ ∪S_{j,i} the map beta_i is étale, so the chi-part of the permutation local system of a free Z/m-orbit has rank one. Only the monodromy around S_{2i-1,i} inside a fibre is used later.
5. Geometry: "S_{2i-1,i} and S_{2i,i} meet E_i in two disjoint sections ... every other S_{j,i} meets E_i in a union of whole fibres [15, §2]": CITED. Schoen p.14 says "each S_{j,i} is non-singular and the intersection ∩_{j∈J} S_{j,i} is transverse", and p.19 says "The two disjoint sections of the P^1-bundle rho_i|E_i ... given by E_i ∩ S_{2i-1,i} and E_i ∩ S_{2i,i}" and "R = (rho_i|E_i)^{-1}(ℛ)". Schoen states the whole-fibre property only for the j branched for pi_p, but transversality of S_j to K_{i-1} gives it for all j outside {2i-1, 2i}.
6. Restriction of j_!, the two fibre cases, and H*_c(C^x, L) = 0: VALID. The loop in Pi_k around Pi_k ∩ S_{2i-1,i} is a meridian of S_{2i-1,i}. E_i is not branch, so the local fundamental group of the complement of the branch locus near that point is generated by the meridian of S_{2i-1,i}.
7. "Since p is proper, proper base change [14, Theorem 11.3.6] identifies the stalk of R^b p_*(j_!L) at k with H^b(Pi_k, iota_k^* j_!L) = 0": CITED. Schapira (version 01/10/2023, the version the preprint cites), Thm 11.3.6, p.211, eq. (11.3.3): "(Rf_!F)_y ≃ RΓ_c(f^{-1}(y); F|f^{-1}(y))". For p proper, Rp_! = Rp_* and RΓ_c = RΓ on the compact fibre.
8. Packet l. 309-310: "This uses only alpha_{2i-1} ≢ 0 (mod m)." This is accurate only as a statement about what replaces the prime. The proof also uses Lemma 2.5 (simplicity) and alpha_j ≢ 0 for all j, which holds by Schoen's normalization 1 <= alpha_j <= m-1. Wording only; not a gap.
9. "Hence Theorem 2.0 and Corollary 3.1 of [15] hold under their stated hypotheses, without the choice of a prime": VALID. A text search of Schoen and a reading of pp.11-20 and 23-24 show that p is introduced only on p.18 for Sublemma 2.9. Lemma 4.3 proves exactly the statement Schoen says suffices, for every i, every primitive chi and every m.

Side observation (my reading of Schoen p.19; it is not a defect of the preprint). Schoen deduces Lemma 2.8 from the display "H(F_i,C)^{Z/m} ≃ H(E_i,C) ≃ H(F̄_i,C) ≃ H(F_i,C)^{Z/(m/p)}". As printed, this display shows only that characters of exact order p are absent. For composite m it does not by itself exclude primitive characters. Lemma 4.3 proves the needed vanishing for all primitive characters directly. So the lemma covers all rows of Table 1, not only the exponent-m/2 rows, and the preprint's conclusion "hold under their stated hypotheses" stands either way. The 1998 Addendum (fetched) does not discuss this point.

Verdict: Lemma 4.3 is VALID.

### 3.2 Proposition 4.6 (packet ll. 361-438)

All steps are VALID (see the table), with one citation-level gap.

GAP (repairable, citation-level). Failing lines, packet l. 403-404: "here Ω = C and k = Q, and by his Lemma 3.1 the invariants of the complexification are the complexification of the rational invariants." Milne's Lemma 3.1 (p.14, fetched) reads "(V^G) ⊗_k k^al = (V ⊗_k k^al)^{G_{k^al}}". This is for the algebraic closure k^al = Q-bar, not for C. In Milne's convention a vector of V is "fixed by G" if it is fixed by G(k^al). The needed statement for C follows in one line, by either route:
- (i) Choose a Q-bar-basis {f_l} of C and write x = sum a_l ⊗ f_l with a_l ∈ V ⊗ Q-bar. Then x is fixed by S(Q-bar) iff every a_l is. So (V⊗C)^{S(C)} ⊆ (V⊗Q-bar)^{S(Q-bar)} ⊗ C = V^S ⊗ C.
- (ii) Use Milne's Remark 1.6 (S'(A) ≅ S(A)/k' for the coefficient extension k' = C) and apply Theorem 3.2 directly with k = C.

This does not affect the conclusion.

Further checks, all VALID:
- **Statement of Thm 3.2.** The quotation in packet l. 401-403 matches Milne p.15 verbatim. Milne's definition of S(A), "S(A)(R) = {γ ∈ C(A) ⊗_k R | γ†γ = 1}", where C(A) is the centralizer of End^0(A) in End_k(V(A)) and † is the e^D-adjoint, matches the packet's paraphrase. The diagonal action on H*(A^r) ≅ Λ(rH^1(A)) is on p.15.
- **Characters.** Z_i = product over t != t_i of z_{i,t} has the character opposite to det V_{i,t_i}, because U acts trivially on Λ^top H^1(P_i). On free coordinates the character of det V_{i,t_i} is t_i a(chi_i): Lemma 4.4 with t = t_i ∈ {±1}, and t = -1 moves omega because 3 | m_i (packet l. 339-341). The total character of Gamma is 0 on free coordinates. On order-2 coordinates it is sum|n_i| a(chi_i) = sum n_i a(chi_i) = (order-2 part of e_rho) = 0. This is conditional on Prop. 4.5, which is given (packet note 2).
- **Equivariance of pi^*.** This needs the U-action on H^1(X') to be the one transported by (N_0 e_X')^*. That is the natural reading of §4.1-4.2, and it is consistent with the identities iota_0^*pi^* = [N_0]^*.
- **Nonvanishing.** This needs y_i to be rational, not just complex algebraic, which Lemma 4.2 provides. A nonzero element of a one-dimensional F-space has all embedding components nonzero.

### 3.3 Section 6

#### 3.3.1 Reconstruction of the input data (Appendix A)
The private-use glyphs in the packet are only the bracket pieces. The fractions are linearized as "ω+2 3" = (ω+2)/3 and so on. I read the matrices as follows (rows; ω = E(3)):
- r1 = [[(ω+2)/3, (2ω+1)/3, 0, -(2ω+1)/3], [-(ω+2)/3, (ω+2)/3, 0, (1-ω)/3], [0,0,1,0], [(ω+2)/3, (1-ω)/3, 0, (ω+2)/3]]
- r2 = [[(1-ω)/3, (2ω+1)/3, (2ω+1)/3, 0], [(1-ω)/3, (1-ω)/3, -(ω+2)/3, 0], [(1-ω)/3, -(ω+2)/3, (1-ω)/3, 0], [0,0,0,1]]
- x = [[-1,0,0,0], [0, -(ω+2)/3, -(2ω+1)/3, (1-ω)/3], [0, (ω+2)/3, -(ω+2)/3, (ω+2)/3], [0, -(ω+2)/3, (ω-1)/3, (2ω+1)/3]]
- y = [[(ω-1)/3, 0, -(ω+2)/3, -(ω+2)/3], [0, (ω-1)/3, (1-ω)/3, (ω-1)/3], [(1-ω)/3, -(ω+2)/3, -(ω+2)/3, 0], [(1-ω)/3, (ω+2)/3, 0, -(ω+2)/3]]

The first reading satisfied every stated property (COMPUTED, `check1.out`): all four unitary; r1 r2 x y = 1; r1 has eigenvalues (ω,1,1,1) and r2 has (ω²,1,1,1); x has (i,-1,-1,-i) with x^4 = 1 and x² of eigenvalues (1,1,-1,-1); y has order 3 with (ω,ω,ω²,ω²); det r1 = ω; |G| = 155520; |Z(G)| = 6; [G:G'] = 3 with G' = ker det; the K-algebra generated by r1, r2, x is 16-dimensional; all irreducible characters lie in Q(ω); 102 conjugacy classes (consistent with G32). I did not check the residues B_0, B_5, B_-7 (outside scope).

phi: I reconstructed phi = s²(s-3)^4/((s-1)^3(s+2)^3) from the printed phi'. The quotient rule reproduces "phi'(s) = 3s(s-3)^3(5s²-3s+4)/((s-1)^4(s+2)^4)" exactly. phi(∞) = 1. The critical values over the roots of 5s²-3s+4 satisfy 729z² - 3674z + 5120 = 0, whose discriminant is -1431644 < 0, so these values are non-real and distinct from 5, -7, 0. The fibres over 5 and -7 are squarefree of degree 6 (all COMPUTED, `arith.out`). The ramification is [2,4] over 0 and [3,3] over ∞, and Riemann-Hurwitz 10 = 4+1+1+4 checks.

#### 3.3.2 Proposition 6.1 (packet ll. 441-469): VALID
- **Step 1.** With van Geemen's H(x,y) = E(x, δ_* y) + δE(x,y) (Lemma 5.2, fetched, p.6), T = H/2δ satisfies Tr_{K/Q} T = E, because Tr(E(x,δy)/2δ) = E(x,δy)(1/2δ + 1/2δ-bar) = 0. T is skew-Hermitian since δ-bar = -δ. Uniqueness is standard.
- **Step 2.** V_rho is absolutely irreducible, so G-invariant sesquilinear forms on V_rho ⊗_K M are h_V ⊗ ψ. T is G-invariant because g^*T is sesquilinear with the same trace. Restriction to Kv ⊗ M gives h_V(v,v)ψ.
- **Step 3.** pi_*Q = j_*R because C is normal, and H^1(P^1, j_*R) is parabolic cohomology. Hom_{K[G]}(V_rho, -) is exact.
- **Step 4.** I made the convention explicit. For x ∈ N' write x ⊗ 1 = x_rho + x_rhobar with x_rhobar = conj(x_rho). Then E(x,y) = cup(x_rho, conj y_rho) + cup(conj x_rho, y_rho) = Tr_{K/Q} S(x_rho, y_rho). So by uniqueness T corresponds to S under x ↦ x_rho, which is K-linear or antilinear depending on the convention for the centre's K-action. "c = c-bar is rational" holds because both forms are skew-Hermitian and S != 0.
- **Conclusion.** "Scaling a Hermitian form of dimension six by a rational number r multiplies its determinant by r^6 = Nm(r^3), and det h-bar = det h" is correct. If H is taken on H_1 instead of H^1, the determinant is inverted, which does not change the class because d² = Nm(d) for d ∈ Q.

#### 3.3.3 Lemma 6.2 (packet ll. 476-574)
Statement: VALID, tested computationally with the formula implemented literally as printed: S(a,b) = Σ_i h_W(Q_i^{-1}F^a_i + a_i, c^b_i), Q_i = T_1⋯T_{i-1}, F_i = Σ_{j<i} Q_j c_j.
- **Unimodularity test** (`test_unimod.out`). For the regular representation Z[G] of Galois covers C -> P^1, the form on the lattice of integral parameter tuples has rank exactly 2g(C) (g from Riemann-Hurwitz), and all nonzero elementary divisors equal 1. Cases: Z/2 with 4, 6, 8 points (g = 1, 2, 3); Z/3 (1,1,1), (1,1,2,2), (1,2,1,2,1,2) (g = 1, 2, 4); Z/4 (1,1,2), (1,3,1,3) (g = 1, 3); S3 with 4 transpositions (g = 1); S3 (2,2,3,3) (g = 2); and genus-0 cases giving rank 0. This is what the cup product on H^1(C,Z) must give. [INFERENCE] This uses the identification of the integral parabolic classes with H^1(C,Z) = H^1(P^1, pi_*Z); over Q the rank match is unconditional.
- **Hodge test** (`test_sig.out`). For 16 rank-one unitary systems (m = 3, 4, 6), the signature of (ζ-ζ^{-1})S equals (r-1-Σμ, Σμ-1). The ordered pair is uniform across all cases, i.e., one fixed orientation convention, and agrees with the Deligne-Mostow Hodge numbers.
- **On the G32 data** (`g32par.out`). S is skew-Hermitian on all of Z (120×120). The 24 coboundary tuples and the 90 kernel tuples lie in the radical, and they span it (dimension 114, total rank 6).

Proof: GAP (repairable, notational). Failing lines, packet l. 549-559 and 564:
> "S(b, a) = X i hW ci, Q−1i F ′i +a ′i = X i hW(ci, a′i) +h W(Qici, F′i ), andS simp(f, f′) =− S(b, a). It remains to showS(a, b) +S(b, a) = 0."

By the lemma's own definition, S(b,a) = Σ_i h_W(Q_i^{-1}F'_i + a'_i, c_i). The display instead has h_W(c_i, Q_i^{-1}F'_i + a'_i), which is the complex conjugate. With the lemma's definition, "S(a,b) + S(b,a) = 0" is false. Exact counterexample from the computed data: S(z_1,z_1) = h0[1,1]/δ = (2/3)/√-3 != 0, so S(z_1,z_1) + S(z_1,z_1) != 0 (COMPUTED).

The telescoping argument in l. 560-570 proves S(a,b) + conj S(b,a) = 0, which is skew-Hermitian, and with this reading "S_simp(f,f') = -conj S(b,a) = S(a,b)" is consistent. Repair: replace the label "S(b,a)" in l. 550 and 559-564 by its conjugate. The other identities, h_W(c,c') = h_W(a,c') + h_W(c,a') for c = (1-T)a with T unitary, and the telescoping of h_W(F_{i+1},F'_{i+1}) - h_W(F_i,F'_i), check by direct expansion. The derivation of S_simp from the Delta-complex (sign of each triangle, the substitutions a_i = Q_i^{-1}v_{f_i} and v_{e_{i-1}} = v_{e_0} - F_i) was not re-derived line by line from the garbled text. The tests above confirm the end formula, and the Hatcher citation [7, §3.2] is UNVERIFIED (fetch failed).

#### 3.3.4 Proposition 6.3 (packet ll. 575-646)
- **"By Lemma 3.4 it suffices to treat C_0".** VALID.
- **Pushforward.** "Since phi is finite, H^1_par(P^1_s, phi^*L) = H^1_par(P^1_z, L ⊗ phi_*K) with the same cup product": VALID (standard: phi_* is exact and commutes with j_* for finite phi). Tested on an example (`test_push.out`): for a double cover branched at 0 and ∞ and seven rank-one L (sixth roots of unity), both sides have dimension 6, the same determinant and the same signature.
- **Local system and rigidity.** Points 5, -7, 0, c1, c2, ∞: the monodromy of L is trivial at c1 and c2, and phi_*K is trivial at 5 and -7. Rigidity (Section 5.2, given by packet note 1) gives conjugacy to (r1,r2,x,y) over K, since an isomorphism between absolutely irreducible K-forms is defined over K. The transported positive definite invariant form is a positive rational multiple of the standard one. VALID, conditional on §5.2.
- **Pairing of the two tuples.** The M-tuple and the pi-tuple can be conjugated independently, which gives an isomorphic tensor local system. So computing all classes of pi-tuples covers phi.
- **"exactly four classes".** COMPUTED. With pi_0 fixed there are 32 tuples, forming 4 orbits of size 8 under C_{S6}(pi_0). The four printed representatives lie in orbits 1, 2, 3, 4 respectively and each generates S6. The product-one convention is function composition, pi_0∘pi_1∘pi_2∘pi_∞ = id, which matches column-vector permutation matrices.
- **dim Z = 120, rank 6, radical 114.** COMPUTED for all four classes. Kernel dimensions of 1-T_i: 18, 18, 6, 20, 20, 8.
- **Gram matrix.** COMPUTED. With the reduced-row-echelon basis of Z in the coordinates (a_1,…,a_6) and greedy selection, the indices are j = 1, 2, 3, 4, 25, 27, and δ·S{sel}{sel} equals the printed h0 exactly, for all four classes. My reading of the garbled h0 is rows [2/3, -1/3, 0, -ω-1/3, -2/3ω, 0], [-1/3, 2/3, 0, ω+2/3, 1/3ω, 0], [0, 0, 1/3, 0, 0, -1/3ω], [ω+2/3, -ω-1/3, 0, 2/3, -2/3ω, 0], [2/3ω+2/3, -1/3ω-1/3, 0, 2/3ω+2/3, -2/3, 0], [0, 0, 1/3ω+1/3, 0, 0, -1/3]. It is Hermitian, and the computed matrix equals this reading exactly, which confirms the reading.
- **Determinant, signature, class.** COMPUTED: det = -2/81; the characteristic polynomial and its factorization are as printed; signature (3,3) by Descartes on a real-rooted polynomial; -2/81 = -2·Nm(1/9). Hilbert symbols: (-2,-3)_2 = -1, (-2,-3)_3 = +1, (-2,-3)_∞ = -1, so the class is nontrivial. It differs from the split class (-1)^3 since (2,-3)_2 = -1.
- **Constancy.** VALID by Lemma 3.4.

The signature (3,3) is also forced by the Hodge numbers (3,3) of Lemma 3.6, since for a weight-one polarized Hodge structure ±iS is definite on each Hodge piece. This is consistent with the Hodge test in §3.3.3.

### 3.4 Sanity: where projectivity and rational coefficients are used
- **Lemma 4.3.** Compactness enters through the fibres Pi_k ≅ P^1 (so H*(Pi_k, (j_k)_!L) = H*_c(C^x, L)) and properness of p: E_i -> K_{i-1}, a P^1-bundle, which is proper even if K_{i-1} is not compact. Finiteness of beta_i holds because W_i is the normalization of a finite cover of the projective variety (S^hX)_i, with X = C'/(Z/m) a smooth projective curve. Coefficients are C; characteristic 0 is needed for the isotypic decomposition. Rational coefficients enter only through Schoen's surrounding argument (Poincaré duality with Q-coefficients on the quotient-singular W_i, Schoen p.18), not through Lemma 4.3 itself.
- **Prop. 4.6.** Projectivity: J(C), P_i and A_rho are abelian varieties (images of endomorphisms). B × A_rho is projective, so pr_{2*} and correspondences are defined, and Milne's theorem applies to the abelian variety J(C). Rational structure is used in three places: (i) y_i is a nonzero rational class, which forces every c_{i,t} != 0; (ii) Milne Thm 3.2 with k = Q, plus descent of invariants (see the citation gap above); (iii) the final descent W_K ⊆ 𝒵 uses W_K ⊆ H^6(A_rho, Q).

## 4. Overall verdict

Every step of Lemma 4.3 is VALID, checked against the fetched Schoen 1988 text (Lemma 2.5, p.15; the reduction on p.18; the P^1-bundle geometry, pp.14 and 19) and Schapira Thm 11.3.6. It supplies exactly the vanishing Schoen's Lemma 2.8 needs, for every m.

Proposition 4.6 is VALID, with one repairable citation-level gap: Milne's Lemma 3.1 is stated for Q-bar, not C, and a one-line argument closes it. This assumes the inputs the packet gives: the identity of Prop. 4.5, Lemma 4.2, and Lemma 4.4.

Section 6 is VALID:
- Prop. 6.1 checks once the linearity conventions are made explicit.
- Lemma 6.2's formula is correct by independent exact tests (unimodular rank-2g forms on integral H^1 for 11 covers; Deligne-Mostow signatures for 16 rank-one systems). Its proof has a repairable notational error: the displayed "S(b,a)" is the conjugate of S(b,a), so the literal identity "S(a,b) + S(b,a) = 0" is false while the intended skew-Hermitian identity is proved.
- Prop. 6.3 is reproduced exactly: the printed Gram matrix h0 for all four permutation classes, det = -2/81, signature (3,3), class -2 in Q^x/Nm K^x. This is conditional on the rigidity statement of Section 5.2 and the construction of C_0 (Lemma 5.2), which were outside this packet.

Within the audited scope, for every cover C in Hur, the Weil classes of A_rho(C) are spanned by algebraic classes, given Prop. 4.5, Lemma 4.2 and the inputs above. For C in Hur°, A_rho(C) has Hermitian signature (3,3) and discriminant -2, given Section 5.2 and Lemma 5.2. No FALSE step and no structural gap was found.

Confidence: 0.85.
