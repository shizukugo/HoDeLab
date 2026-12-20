# AJ-1 blind referee report: proposed repairs R-G34-4.3 and R-G34-10 to Severn's G34 preprint

Date: 2026-12-20. Referee: blind reviewer aj-rev-1. Object of review: the two repairs proposed in packet section (b), applied to B. Severn, "Weil classes on abelian sixfolds and eightfolds of Weil type for Q(sqrt-3)" (hexagon:2610.00387v2 = v1.5, unrefereed preprint). I did not fetch the preprint; the excerpts come from the packet.

## 1. Provenance

**Inputs used**
- Packet `/tmp/aj-packets/aj1-g34-repairs-packet.md`. sha256 recomputed in this run: `ef2502bd31edd44dc8412f7f277c5bd9f3d5df81baff8fd561c4070e7a80f083` (matches the assignment). I read it in full, including the long LaTeX lines (98, 105, 112, 139) that the reader display truncated.
- `/tmp/aj-packets/schoen/schoen1988.pdf`. sha256 recomputed: `3794a85d4671d0fe95113b972bcbe708588e2884d52b36910727a3c363ecdc73` (matches the packet). Also the OCR `schoen1988.txt` and `render.swift`.

**Pages rendered** (render.swift, scale 2.5, output in /tmp/aj-rev-1/)
- I rendered PDF indices 9-17. They map to journal pp. 11-19 by the rule journal page = PDF index + 2. The packet's hint ("17 18 writes p-18.png and p-19.png" for pp. 18-19) is off by one: p-18.png is journal p. 19.
- I inspected these pages visually:
  - journal p. 13 (p-12.png): Lemma 2.2; the r = 0 construction;
  - journal p. 15 (p-14.png): Lemmas 2.4-2.5; definition of W_i, beta_i;
  - journal p. 16 (p-15.png): Lemma 2.6;
  - journal p. 18 (p-17.png): Gysin argument; Lemma 2.8 and the start of its proof;
  - journal p. 19 (p-18.png): Sublemma 2.9, its proof, and the display after it.
- The remaining pages (pp. 3-32, including the proof of Corollary 3.1 on pp. 24-25) I read in the OCR only.

**Sources fetched in this run** (all retrieved 2026-12-20)
- C. Schoen, *Addendum to: Hodge classes on self-products of a variety with an automorphism*, Compositio Math. 114 (1998) 329-336.
  - URL: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D00460E4E67FC245D3C2943B5758216E/S0010437X98000682a.pdf/addendum_to_hodge_classes_on_selfproducts_of_a_variety_with_an_automorphism.pdf
  - sha256 `6b93d8362de6b1322a48944fa4bdca984e315eac334d56eb090e429fad1633ec`.
  - I read Proposition 10 (pp. 332-333). The Addendum fixes a polarization hypothesis in [Sch, Thm 3.2]. It contains **no** correction to Lemma 2.8 or Sublemma 2.9 (CITED).
- C. Voisin, Séminaire Bourbaki exposé 1248 (janvier 2026).
  - URL: https://www.bourbaki.fr/TEXTES/Exp1248-Voisin.pdf
  - sha256 `b2a841b9f4c63460494523f5bfbbb650a9fbb6448a51c1128504af044d4f911b`.
  - I read Lemme 2.9 (p. 1248-16). Its proof uses the statement "la restriction de la forme d'intersection ... à l'espace W(A1) des classes de Weil sur A1 est non dégénérée" (CITED).
  - For A1 = E x Ebar, that statement is exactly epsilon != 0 together with w cup w = 0. So R-G34-10 supplies the hypothesis Voisin's lemma needs in this case.
- I used no other sources. Per the blindness rule I did not fetch the preprint, its certificate, its archives, the author's other preprints, or any discussion of them.

**Blindness note.** Before writing, I ran one existence test on the output directory (`ls <dir> >/dev/null`). Its contents were not displayed. I opened no other file under the project folder.

**Computations** (python3 3.9.6, exact arithmetic with Fractions and Q(omega) arithmetic coded by hand; scripts in /tmp/aj-rev-1/)
- `eebar.py` (sha256 `acac66ae...0d0b`) builds an exact model of H^*(E x Ebar) = Lambda^* H^1 over K = Q(omega).
  - O_K acts on H^1(E,Q) = K by multiplication, and on H^1(Ebar,Q) through conjugation.
  - I ran it in this session; its printed output is quoted in §3.2.
- `schoen_chars.py` (sha256 `0b461072...8b9b`) does integer character bookkeeping for Schoen's Sublemma 2.9 display and for the fibrewise step of Lemma 4.4.
  - I ran it in this session; its printed output is quoted in §3.1.

## 2. Verdict table

| Repair | Label | Closes the targeted gap | New gap introduced |
|---|---|---|---|
| R-G34-4.3 (apply Lemma 4.4 to every ramified supplier) | VALID (editorial caveats C1-C4 below) | yes | no |
| R-G34-10 (Poincaré-duality line in Prop. 10.2) | VALID (minor wording caveat D1) | yes | no |

## 3. Line-level discussion

### 3.1 R-G34-4.3

**(a) The defect description is correct.**
- The rendered journal p. 18 shows the setup of Lemma 2.8's proof:
  - "choose a prime p|m such that the Z/p branched cover pi_p: <sigma(p)>\C -> X is ramified over b_{2i-1}";
  - "Let F̄_i denote the quotient of F_i by the unique index p subgroup of G̃/G."
- The rendered journal p. 19 ends the proof with the display

  "H^·(F_i, C)^{Z/m} ≃ H^·(E_i, C) ≃ H^·(F̄_i, C) ≃ H^·(F_i, C)^{Z/(m/p)}  from which (2.8) follows."
- The index-p subgroup has order m/p. So the display says that H^*(F_i)^{Z/m} equals the invariants of the order-(m/p) subgroup.
- The characters trivial on that subgroup are exactly those of order dividing p. The display therefore rules out only characters of order p.
- A primitive (order-m) character is trivial on the order-(m/p) subgroup only when m = p. Hence the printed argument proves (∗) only for prime m. The packet's diagnosis is correct (VALID).
- COMPUTED (`schoen_chars.py`): "For 3<=m<=60 and every prime p|m: display excludes all primitive characters iff m==p: True".
- COMPUTED, explicit witness that the display does not imply (∗): "Z/6, V=triv+chi_1: dim V^{Z/6} = 1  dim V^{H_2=<2>} = 1 -> display holds although primitive chi_1 occurs".
- The defect is wider than the preprint's own diagnosis in the paragraph before Lemma 4.4 ("When every exponent equals m/2 and 4|m, no such prime exists"). That sentence only addresses whether p exists. The real problem is that, even when p exists, the display does not reach primitive characters of composite order. COMPUTED: for alpha = m/2, a prime p|m with p ∤ alpha exists iff m ≡ 2 (mod 4) (output for m = 4..30).
- In Schoen's own application (§3, Theorem 3.2, m = 3) the modulus is prime, so his paper's main result is unaffected. I found no correction in the 1998 Addendum (CITED, see §1).
- Consequence for G34 (my observation; it follows from the preprint's statement that every local monodromy is an involution):
  - Every ramified supplier has all exponents m/2, so m is even. Since m >= 3, m >= 4 is composite.
  - So **no** ramified G34 supplier is covered by Schoen's printed argument.
  - The v1.5 text invokes Lemma 4.4 only when 4|m. It therefore rests on the incomplete Sublemma 2.9 route for every ramified supplier with m ≡ 2 (mod 4), and for general G, every composite-m supplier with s > 0.
  - The packet says such suppliers "occur, for example m = 6 with exponent 3". That is UNVERIFIED: checking it needs the preprint's group and branch data, which I may not access. It does not matter for the verdict, because Lemma 4.3 is stated for every admissible supplier.

**(b) The six listed facts hold for every ramified admissible supplier and every m, including m = 6 with exponent 3 and gcd(alpha_j, m) > 1.**

1. *beta_i is finite*: it is a normalization of a pullback of the finite map beta_0 (Schoen p. 15). So H^*(F_i,C)_chi = H^*(E_i, (beta_{i*}C)_chi|E_i), since finite maps satisfy base change and the chi-part is exact in characteristic 0. VALID.
2. *Inertia*: the stalk of beta_{i*}C is C[fibre] = Ind_{Stab}^{Z/m} 1. Its chi-part is nonzero iff chi is trivial on Stab. A primitive chi is faithful, so the chi-part vanishes wherever Stab != 1.
   - From Schoen's local model (Lemma 2.5, p. 15: W_i is locally the normalization of v^m = (unit)·prod s_j^{alpha_j}), the generic stabilizer along S_{j,i} has order m/gcd(alpha_j, m).
     - The normalization has d = gcd(alpha_j, m) local branches.
     - Each branch is a totally ramified Z/(m/d)-cover, because gcd(alpha_j/d, m/d) = 1.
   - At deeper points the stabilizer contains this subgroup. Since alpha_j ≢ 0, the order is >= 2.
   - COMPUTED: m=6, alpha=3 gives 2; m=12, alpha=6 gives 2; m=10, alpha=4 gives 5.
   - Schoen allows gcd(alpha_j, m) > 1 throughout: §1 (journal p. 10) treats d_i = gcd(alpha_i, m) with the local model y^{m/d_i} = w^{alpha_i/d_i} (OCR), and Theorem 2.0 takes exponents in Z/m - {0} (p. 11). VALID.
3. *E_i is not a branch divisor*: rendered p. 15, Lemma 2.5 proof: "The exceptional divisor for each blow up has multiplicity alpha_{2l-1} + alpha_{2l} = m ... because (alpha_1,...,alpha_{2r}) is a simple 2r-tuple." Simplicity is part of admissibility. VALID.
4. *The local system L*: by p. 15 ("the branch locus of beta_i is supported on the union of the S_{j,i}"), beta_i is étale over E_i minus the S_{j,i}. So (beta_{i*}C)_chi restricted to E_i is j_!L with L of rank one.
   - S_{2i-1,i} is transverse to E_i. In the blow-up chart s_{2i} = u, s_{2i-1} = ut, E_i = {u = 0}, the equation becomes v^m = (unit)·u^{alpha+alpha'}·t^alpha with alpha + alpha' = m. After normalization this is v'^m = (unit)·t^alpha.
   - So the monodromy of L around E_i ∩ S_{2i-1,i}, inside the fibre, is chi(alpha_{2i-1})^{±1}, which is != 1 since chi is faithful. For alpha = m/2 it equals -1. VALID.
5. *Geometry*: the two disjoint sections E_i ∩ S_{2i-1,i} and E_i ∩ S_{2i,i} are stated on p. 19 in the proof of Sublemma 2.9.
   - "R = (rho_i|E_i)^{-1}(ℛ)" (p. 19), i.e. every other S_{j,i} meets E_i in whole fibres. Schoen states this for j in his J.
   - The geometric reason does not depend on whether pi_p is branched at b_j. Schoen (p. 14) shows all intersections of the S_{j,i} are transverse, so S_{j,i-1} meets K_{i-1} transversally and its strict transform meets E_i in p^{-1}(K_{i-1} ∩ S_{j,i-1}). Hence it holds for all j ≠ 2i-1, 2i.
   - S_j does not contain K_{i-1}: S_{2i-1} ∩ S_{2i} ∩ S_j has codimension 3. The fact is independent of m. VALID.
6. *Vanishing*: on a fibre over k ∉ ℛ, j_!L restricts to the extension by zero of a rank-one L' on C^× with nontrivial monodromy. Then:
   - H^0_c = 0;
   - H^2_c is dual to H^0(C^×, L'^∨) = 0;
   - chi_c(C^×) = 0, so H^1_c = 0.
   - On fibres over ℛ the restriction is 0.
   - Proper base change (p is proper; for proper maps it holds for all sheaves) gives Rp_* j_!L = 0, hence H^*(E_i, j_!L) = 0. VALID.
   - The Schapira citation [Thm 11.3.6] is UNVERIFIED (not fetched), but the statement used is standard.
   - COMPUTED, fibrewise cross-check: the Z/m-cover of P^1 branched over 0 and ∞ with exponents (alpha, -alpha) has H^0 = H^2 = C[Z/m / <alpha>], which contains no primitive character. Output: "For 3<=m<=60, 1<=alpha<m: no primitive character in H^*(fibre cover): True".

Lemma 4.4 gives (∗). Schoen's reduction of Lemma 2.8 to (∗) is then sound (rendered p. 18):
- The long exact sequence is H^n(W_{i-1}) → H^n(W_i) ⊕ H^n(K'_{i-1}) → H^n(F_i) →.
- Taking chi-parts, which is exact, H^*(F_i)_chi = 0 makes H^n(W_{i-1})_chi → H^n(W_i)_chi surjective.
- Iterating over i, the chi-part of H^h(W_r)/phi^*H^h(W_0) is 0. That is what the Gysin argument on p. 18 needs.

Nothing else in the proof of Theorem 2.0 (Lemmas 2.2-2.7, all on pp. 13-17) depends on m being prime. Corollary 3.1 (pp. 24-25, OCR) uses only Theorem 2.0, the Lieberman inverse of hard Lefschetz, and the projection formula; it also has no primality assumption.

**(c) The s = 0 claim is correct.** Rendered p. 13: "If r = 0, it is now a simple matter to construct the desired algebraic cycles. Let P_0 = P_∞ = P_{-∞} ... Since beta_0 is étale, P_0 splits into m connected components ... By (2.6) the highest Chern class of the normal bundle ... does not vanish, so Q·z_chi ≠ 0."
- Nonvanishing is proved directly on W_0. There are no blow-ups, and Lemma 2.8 (indexed 1 ≤ i ≤ r) is vacuous.
- The r = 0 case of Lemma 2.6 is on p. 16 (rendered).
- Schoen's introduction (OCR p. 3) also singles out "the special case r = 0" as self-contained. VALID.

**(d) Does the repair close the gap; any new gap?** Yes, it closes it. After the repair, every admissible supplier with s > 0 uses Lemma 4.4, which is proved for arbitrary m and exponents; s = 0 uses Schoen's p. 13 argument. No new mathematical gap is introduced.

**(e) Editorial consistency with the rest of §4.1** (caveats; none affects correctness):
- **C1.** The new sentence in the proof of Lemma 4.3 says "statement (∗) for every i ≤ r". Section 4.1 never defines (∗); only the repair note does. The text should spell it out: "the statement that no primitive character of Z/m occurs in H^*(F_i, C)".
- **C2.** The last sentence of the paragraph immediately before Lemma 4.4 is left unchanged: "Schoen proves the latter (Sublemma 2.9, p. 19) by choosing a prime p|m ... When every exponent equals m/2 and 4|m, no such prime exists."
  - It is true, but it still presents the old, narrower diagnosis.
  - After the repair it should say that the display after Sublemma 2.9 excludes only characters of order p.
  - Also, the passage the repair edits is in the paragraph *two* before Lemma 4.4 ("For the group G34 ..."), not the paragraph immediately before it. The quoted replacement target is unambiguous, though.
- **C3.** Splicing the replacement into "... so every branch point of every supplier cover has exponent m/2, [replacement] ..., which we now give." leaves a comma splice and a redundant "which we now give". The G34-specific opening clause is also no longer needed, because the defect is independent of G. The paragraph should be rewritten rather than spliced.
- **C4.** "Lemma 4.4 itself needs no change except its title": no new title is given. Since the current title "Schoen's Theorem 2.0 for exponents m/2" is too narrow for the lemma's own statement, a title such as "Schoen's Lemma 2.8 for composite m" should be specified.

Also, the bookkeeping claims under "Consequences" (rows of the 84-row identity, Corollary 4.7, Theorem 5.1, Remark 9.2) refer to material outside the packet. They are UNVERIFIED by me. They are not needed for the validity of the repair, because the repaired Lemma 4.3 covers every admissible supplier.

### 3.2 R-G34-10

**(a) The defect description is correct.** The printed line is "So w_j ∪ w_j ... vanishes ..., and by Poincaré duality epsilon_j = ∫ w_j ∪ w̄_j ≠ 0."
- Nondegeneracy of the pairing on the 6-dimensional H^2(Y_j, C), together with w_j ∪ w_j = 0, gives only that w_j pairs nontrivially with *some* class.
- Orthogonality of w_j to the 4-dimensional mixed part is also needed before one can conclude ∫ w_j ∪ w̄_j ≠ 0. The v1.5 line omits it. GAP (repairable) in v1.5. The repair's description of it is VALID.

**(b) Checks of the repair**, against the exact model (`eebar.py`) and by hand.
- *Eigenspaces.* Write L_iota = H^{1,0}(E) ⊕ H^{0,1}(Ebar) and L_iotabar = H^{0,1}(E) ⊕ H^{1,0}(Ebar). Each is 2-dimensional, with simultaneous eigenvalue iota(a), resp. iotabar(a), for all a in O_K.
  - COMPUTED: "H^1(Y): L_iota, L_iotabar each 2-dim simultaneous eigenspaces: OK", checked for a = omega, 1+omega, 2-3omega.
  - Complex conjugation, which acts on K-coefficients in the rational model, maps L_iota onto L_iotabar. So w̄_j spans Lambda^2 L_iotabar. COMPUTED: "conj(w) proportional to wbar ... True".
- *Eigenvalues on H^2 and H^4.* COMPUTED for a = omega, 1+omega, 3+5omega:
  - Lambda^2 L_iota has eigenvalue iota(a)^2;
  - Lambda^2 L_iotabar has iotabar(a)^2;
  - the mixed part has Nm(a);
  - the action on H^4 is det(a | H^1) = Nm(a)^2. For example, for a = 3+5omega: "det on H^1 (=action on H^4) (361+0w) vs Nm(a)^2 361".
  - The six eigenvectors form a basis of Lambda^2 (COMPUTED determinant -27 ≠ 0).
- *Equivariance.* a^* is a ring endomorphism of H^*(Y_j), being pullback by a morphism. So for simultaneous eigenvectors u, v with eigencharacters lambda, mu, we get (lambda(a)mu(a) - Nm(a)^2)·(u ∪ v) = 0. VALID.
- *Exclusion v = w_j.* iota(a)^4 ≠ iota(a)^2·iotabar(a)^2 iff iota(a)^2 ≠ iotabar(a)^2 (for a ≠ 0), iff a^2 ∉ Q. This matches v1.5's "iota(a)^2 ∉ R". VALID.
- *Exclusion of the mixed part.* iota(a)^3·iotabar(a) ≠ iota(a)^2·iotabar(a)^2 iff a ∉ Q (for a ≠ 0). This is implied by a^2 ∉ Q. VALID.
- *The choice a = 1+omega.* (1+omega)^2 = omega ∉ Q. COMPUTED: "a=1+omega: a^2 = (0+1w)". A suitable a exists for every imaginary quadratic K: (1+sqrt(-d))^2 = 1-d+2sqrt(-d) ∉ Q.
- *Conclusion.* w_j ≠ 0 and it is orthogonal to all summands except Lambda^2 L_iotabar, so nondegeneracy gives epsilon_j ≠ 0. VALID.
  - COMPUTED Gram matrix on the eigenbasis (w, wbar, mix0..mix3): the only nonzero entries are int(w ∪ wbar) = int(wbar ∪ w) = -3, and the mixed part pairs only with itself (antidiagonal ±3).
  - "epsilon = int w cup wbar = (-3+0w); conj(eps)==eps: True".
  - The polarization degrees (1, m_j) do not enter, since the ring structure and the O_K-action do not depend on them.
- *The contraction formula.*
  - For y_j = a_j w_j + ā_j w̄_j: ∫ w_j ∪ y_j = ā_j·epsilon_j, which uses w_j ∪ w_j = 0. COMPUTED with a_j = 2/3 - (5/7)omega: "int w cup y = (-29/7-15/7w); conj(c)*eps = (-29/7-15/7w)".
  - Likewise ∫ w̄_j ∪ y_j = a_j·epsilon_j, using w̄_j ∪ w̄_j = 0 and epsilon_j real (conj(epsilon_j) = ∫ w̄_j ∪ w_j = epsilon_j, since degree-2 classes commute).
  - All classes have even degree, so Künneth produces no signs beyond a common ±. This gives z = ±(b·prod ā_j·epsilon_j)·x ± conj(b·prod ā_j·epsilon_j)·x̄, as stated. VALID.
  - Also, z ≠ 0, because b ≠ 0, a_j ≠ 0 (y_j is a nonzero rational class) and epsilon_j ≠ 0.

**(c) Closes the gap; new gap?** It closes the gap and introduces no new one. It uses only the O_K-action by endomorphisms (Ebar is E with K acting through conjugation, so a acts on Y_j by (a, ā)), the multiplicativity of pullback, and Poincaré duality.

**Caveat D1 (wording, not a gap).** "The same orthogonality is what the next step ('The contraction') uses" overstates the dependence. The contraction needs only w_j ∪ w_j = 0 and its conjugate (y_j has no mixed component) plus epsilon_j ≠ 0. The new orthogonality to the mixed part is used only to prove epsilon_j ≠ 0. The repair could also add "epsilon_j is real" when it asserts the conjugate-symmetric form of z; that fact is immediate as shown above.

## 4. Overall verdict

Both repairs are mathematically VALID; each closes its targeted gap and neither introduces a new one.
- **R-G34-4.3.**
  - The diagnosis is correct and stronger than the v1.5 text's own: Schoen's printed proof of Lemma 2.8 (Sublemma 2.9 plus the display on journal p. 19) is complete only for prime m, which covers no ramified G34 supplier.
  - Lemma 4.4's proof works for all m and exponents, including gcd(alpha_j, m) > 1 and m = 6 with exponent 3, and the s = 0 case is correctly sent to Schoen's p. 13.
  - Only editorial follow-ups remain (C1-C4).
- **R-G34-10.**
  - The diagnosis is correct.
  - The eigenspace decomposition, the eigenvalues, the H^4 action Nm(a)^2, both exclusions, epsilon_j ≠ 0, and the contraction formula are all confirmed, by hand and in an exact Q(omega) model.

Scope of what this establishes: under these repairs, Lemma 4.3 holds for every admissible supplier (via Schoen's Theorem 2.0 / Corollary 3.1 plus Lemma 4.4), and the nondegeneracy step in Proposition 10.2 holds for Y_j = E x Ebar with E having CM by O_K. I did not audit any other part of the preprint (Theorem A, condition (L), the 84-row identity).

Confidence: 0.88 overall (R-G34-10: 0.95; R-G34-4.3: 0.85). The residual uncertainty is about whether Schoen's transversality and fibre structure statements (pp. 14, 19), which I read but did not re-derive in full, hold in every configuration. The repair inherits them unchanged from Schoen.
