# AO-1 blind referee report: Theorem B of [P1-A] (rStation 66 v1)

- Packet: `/tmp/ao-packets/p1-rstation66-thmB.md`, 1310 lines, sha256 (recomputed) `6e5f3deb88f8a9f50e4ca522b639dc74d2ec339acccb0f68a3f01b4b30d362dc`.
- Isolation: I read only the packet. I opened no HoDeLab file other than this output file, fetched no web pages, used no git, and spawned no agents. No accidental exposure.
- Scratch: `/tmp/ao-rev-1/check.py`, sha256 `507b4ee8290516ce08464119b580fa16c06bf86630df9242bcb4481ba3fb8f0d`. Its stdout has sha256 `fc735a21bd002f8b6efd92deaa72bcbc5afe44d539b4b9f27d34819b1e5e860e`. Command: `python3 check.py`; runtime 0.07 s real. All arithmetic is integer or `Fraction`.
- Scope reminder: nothing here is, or is claimed to be, a proof of the Hodge conjecture. Theorem B is a *supply* statement. It turns into *algebraicity* only through a separate HC input on the source (§2.3, Cor. 2.2–2.3). At M = 2 the source is a point, so that input is trivial.

## Verdict table

| # | Step (packet text) | Verdict | Conf. |
|---|---|---|---|
| 1 | Def. of "supplied" (§2.1, "contained in the sum of images of full cohomology groups of powers of $B$ under algebraic correspondences") | VALID (definition). Supply ≠ algebraicity; the text keeps these apart ([P1-B]: "An unbalanced determinant line is not itself a Hodge class, and supply does not claim otherwise") | 0.95 |
| 2 | Lemma 2.1, setup $n=2g+r-2$, quotient $Z$, determinant line (= [P1-C] (3.3)–(3.5)) | VALID (re-checked from the quoted [P1-C] text) | 0.9 |
| 3 | Localization to $T$ (2.1) (= [P1-C] (3.6)–(3.8)); "they do not use $M$" | VALID; $M$ does not appear | 0.9 |
| 4 | Torsor equation (2.2) with constant $c$ (= [P1-C] (3.9)) | VALID | 0.9 |
| 5 | Inertia relation (2.3): $m/\gcd(m,a_j)\mid M$, so $m\mid Ma_j$ | VALID (needs one sentence of repair, see F1) | 0.85 |
| 6 | Power map $s_M$, bundle (2.4), torsor splitting, lifts, surjection onto $T$ | VALID | 0.9 |
| 7 | Cases $r=2$, $r=0$: "points suffice" | VALID (inherited verbatim from [P1-C]) | 0.9 |
| 8 | Return correspondence via Deligne 8.2.5, Poincaré duality, $l_*h^*$, inverse-character projector, coefficient conjugation | VALID | 0.85 |
| 9 | §2.2: inertia of the intermediate cyclic cover (2.5) divides the original inertia | VALID | 0.95 |
| 10 | §2.2: Brauer induction; negative terms cancelled by perfect contraction | VALID, conditional on [P1-B] §2/§8.2 (UNVERIFIED-UPSTREAM, but the argument is reproduced and checks out) | 0.85 |
| 11 | Rational descent / semisimple extension | VALID | 0.85 |
| 12 | §2.3 (1.1) $J(F_{12})\sim E_i^{27}\times E_{\sqrt{-3}}^{28}$; (2.6) $J(F_8)\sim E_i^9\times E_{\sqrt{-2}}^{12}$ | VALID (recomputed exactly) | 0.95 |
| 13 | §2.3 Hodge-preimage argument (supply + HC on source ⇒ algebraic) | VALID | 0.9 |
| 14 | Cor. 2.2 | VALID given [8] §3 (published; text not quoted) | 0.85 |
| 15 | Cor. 2.3: Aoki degree list | UNVERIFIED-UPSTREAM (published, theorem text not in packet). Not load-bearing at M = 2 | 0.5 |
| 16 | Cor. 2.3 "For $M=2$ the source is a point" | VALID | 0.95 |
| 17 | Closing paragraph of §2.3 (Corollary H variant via [18] LLS) | Not audited in depth; out of target. Relies on [18] Theorem 1.3(2) (published G&T) and [P1-B] Cor. H proof | — |

**Overall verdict on Theorem B: VALID, conditional on the quoted [P1-C] Lemma 3.4 / Prop. 3.3 / Lemma 3.2 and on the [P1-B] §2/§8.2 cancellation.** These are UNVERIFIED-UPSTREAM because they are unrefereed, but I re-derived every step that the packet quotes. One small repairable exposition gap (F1). I found no structural gap. Confidence 0.85.

**Verdict at M = 2: VALID. Every determinant line in Theorem B lies in the $E$-span of algebraic cycle classes, with no HC input.** Confidence 0.88.

## Detailed findings

### Check 1: are the cycles genuinely constructed, and is the statement pointwise?

Yes. Every map is an explicit correspondence on the fixed curve:
- the quotient $Q:C^n\to Z$;
- the Abel fibre $T$ (2.1);
- the bundle $Y\to\mathbf P(G_0\oplus R)$ (2.4);
- lifts $Y'\to T$ obtained by "Evaluating at its roots" ([P1-C] after (3.10)) and extended by normality;
- the resolved fibre product $\tilde Y\subset Y_0\times_Z C^n$, giving $\Gamma=(h,l)_*[\tilde Y]$;
- group-algebra projectors ("$P_{\rho^{-1}}$ … a $k$-linear combination of algebraic automorphism graphs").

The argument contains no deformation, specialization, variational-Hodge or Hodge-genericity step. The only Hodge-theoretic input is Deligne's weight argument (8.2.5) and purity of $H^n(Z)$ (Lemma 3.1), and both are pointwise. [P1-B] §8.2 says so explicitly: "The statement is pointwise." The "very general" hypothesis enters only in Cor. H / the end of §2.3, which is outside Theorem B.

**Supplied vs algebraic.** For general $M$, Theorem B gives only containment in the image of the *full* cohomology of $J(F_M)^k$. That image contains non-Hodge classes, so the theorem claims nothing about algebraicity. Algebraicity is a separate step in §2.3 that needs HC on the source: [8] for $M=8,12$, and Aoki for Cor. 2.3. At $M=2$ the source is a point, so supplied = algebraic over $E$.

### Check 2: sanity checks (where each standard ingredient is used)

- **Projectivity / properness.** These are used in three places:
  - compactness of $|L|$, which turns $H^*_c$ into $H^*$ ("Because $\mathcal L$ is extension by zero and $|L|$ is compact");
  - closedness of lift images ("Properness makes their images closed");
  - Deligne 8.2.5, which needs $T$ proper and $Y'\to T$ proper surjective with $Y'$ smooth.
- **Deligne 8.2.5.** The quoted form "$\ker(H^n(T)\to H^n(Y'))=W_{n-1}H^n(T)$" is the standard Hodge III Prop. 8.2.5 statement for proper $T$ (published). It is applied correctly: $H^n(Z)_\chi$ is pure (Lemma 3.1), so by strictness its image meets $W_{n-1}$ trivially.
- **Rational coefficients and conjugation.** Correspondences are rational. $E$-coefficient projectors are expanded in a rational basis. Coefficient conjugation ("sends $\chi^{-1}$ to $\chi$") acts on scalars, not on the variety ([P1-C] §2: "it does not conjugate the variety"). Correct.
- **Does it "prove" something false?** I tested the most dangerous case, $M=2$. There the theorem implies that every determinant line is *algebraic*, so each line must be a Hodge class.
  - Chevalley–Weil: if $\chi(\gamma_j)=\zeta_m^{k_j}$, then $h^{1,0}_\chi=g-1+\sum_j\{-k_j/m\}$ and $h^{0,1}_\chi=g-1+\sum_j\{k_j/m\}$.
  - When every inertia order divides 2, each nontrivial $\chi(\gamma_j)$ equals $-1$, so both fractional sums equal $r/2$. The line is therefore balanced of type $(n/2,n/2)$.
  - Exact check: all 58 cases with $2\le m\le 12$, $r\le5$, $g\le2$ and inertia orders dividing 2 are balanced; 0 are unbalanced (`check.py`).
  - For a general irreducible $\rho$, the $-1$-eigenvalue counts of $\rho$ and $\rho^\vee$ agree, so $M_\rho$ is balanced too.
  - So no non-Hodge class is claimed algebraic. These $M=2$ lines include $\mathbf Q(i)$-Weil-type determinants (for example $\mu_4$-covers with inertia of order 2), consistent with Schoen's classical algebraicity of such Weil classes [6].
  - For $M\ge3$ the lines can be unbalanced, and Theorem B correctly asserts only supply.

### Check 3: the modification of [P1-C] Lemma 3.4 for $M$ unrelated to $m$

**(2.3).** The Kummer local monodromy of $z^m=f$ at $H_j$, with $v_{H_j}(f)=a_j$, is $\zeta_m^{a_j}$. The transverse-disk / moving-divisor argument identifies it with $\chi(\gamma_j)^{\pm1}$ (the sign convention does not affect the order). Since $\chi$ is faithful on cyclic $\Delta$, the order of $\chi(\gamma_j)$ equals the inertia order $e_j$, and $e_j\mid M$. Then $m/\gcd(m,a_j)\mid M$ gives $m\mid M\gcd(m,a_j)$, hence $m\mid Ma_j$. Correct.

- **F1 (GAP, repairable, P3).** [P1-C] uses the disk argument only on fibres $L\ne L_0$ and only to show *nontriviality* ([P1-C] "The restriction of $\mathcal L$ to this complement is nontrivial"). [P1-A] needs the *exact* monodromy at a generic point of $H_j\subset|L_0|$. That requires two facts:
  - a generic divisor in $H_j$ meets $D$ only at $t_j$ (true: the other residues are nonzero);
  - the generic point of $|L_0|$ lies in $U$ (true: generic residues are all nonzero, so the divisor avoids $D$).

  [P1-A] asserts this ("here it is applied inside the exceptional Abel fibre") without these two sentences. I checked both and they hold. Repair: add them.

**$s_M$ and splitting.**
- $s_M(F_M^{r-2})\subset\{\sum w_j=0\}=\mathbf P(R)$, and $s_M$ is finite surjective.
- $\dim Y=(r-2)+g=\dim\mathbf P(G_0\oplus R)$.
- Pullback: $s_M^*(w_j/w_1)^{a_j}=\bigl((u_j/u_1)^{Ma_j/m}\bigr)^m$ by (2.3). The factor $h^m$ is an $m$-th power, and $c\in\mathbf C^\times$ has an $m$-th root.

So the generic torsor splits on $Y$. For $r\ge3$, $F_M^{r-2}$ has dimension $\ge1$ and is connected, so $Y$ is connected. Possible disconnectedness of $T$ is handled by "Disjoint copies of $Y$", one per component, and every component of $T$ dominates ([P1-C]: "Every component is one of those translates"). VALID.

**$M=2$.**
- $F_2^{r-2}$ is a smooth **quadric hypersurface** of dimension $r-2$, not a product of conics as the assignment phrasing suggests. All its cohomology is algebraic (cellular; for even dimension the two ruling classes span the middle degree). So it is supplied from a point.
- This agrees with [P1-C] Prop. 3.3 at $n=2$: "One may take every $B_\nu$ to be a power of $\mathrm{Jac}(F^1_n)$, allowing its zeroth power, a point". Here $F^1_2$ is a conic and $J=0$.
- $Y$ is a projective bundle over this quadric, so its cohomology is algebraic (Lemma 3.2).
- The cases $r=2$ (a union of projective spaces) and $r=0$ (projective spaces, from [P1-C]) are likewise algebraic.

So "source is a point" follows, and it does **not** depend on $J(F_2)=0$ alone: it depends on the quadric's cohomology being algebraic, which is true. VALID.

### Check 4: Brauer induction

- **Inertia of the intermediate covers.** For $Y/\ker\theta\to Y/H$, the inertia group at the image of $y$ is $\theta(H\cap\mathrm{Stab}_G(y))$. Its order divides $|\mathrm{Stab}(y)|$, which divides $M$. Lemma 2.1 then applies, independently of $|\mathrm{im}\,\theta|$. VALID.
- **Cancellation of negative terms.** Integral Brauer induction gives $R_+\simeq\rho\oplus R_-$ as actual representations. Both $D(R_+)$ and $D(R_-^\vee)$ are supplied. The contraction $D(R_-)\otimes D(R_-^\vee)\to E(-r_-)$ is perfect on lines and is induced by an algebraic polarization tensor ([P1-B] §2, Lieberman). No cohomology classes are subtracted, so the step is sound.
- **$M=2$ consequence.** Supplied from a point means "in the $E$-span of algebraic classes", and an algebraic contraction preserves that span. So $D(\rho)$ is algebraic over $E$, and its rational Galois-orbit span is algebraic.
- **Notation nit (not a defect).** In §2.2, $Y$ means the curve, while in (2.4) $Y$ means the bundle. Also, $r_-$ is unrelated to the branch count $r$.

### Check 5: load-bearing upstream statements

| Source | Exact statement relied on | Status | Hypotheses match? |
|---|---|---|---|
| [P1-C] Lemma 3.4 proof, (3.3)–(3.13) | detection isomorphism (3.8); torsor form (3.9); lift/normality; return correspondence (3.13) | UNVERIFIED-UPSTREAM (OpenAI preprint, unrefereed). Quoted in full; I re-checked it as above | yes; $M$ enters only at (3.10) |
| [P1-C] Lemma 3.1 | $H^i(V/G)\cong H^i(V)^G$, purity | standard; proof quoted, valid | yes |
| [P1-C] Lemma 3.2 | projective bundle / blowup supply | standard; valid | yes |
| [P1-C] Prop. 3.3 | $H^*(F^a_n)$ supplied from powers of $\mathrm{Jac}(F^1_n)$, any $n\ge2$ (Shioda–Katsura induction) | UNVERIFIED-UPSTREAM but quoted; the induction argument is sound; at $n=2$ also true by the cellular structure of quadrics | yes |
| [P1-C] Companion results 2.1(i) closure part ("CM supply is preserved by … correspondences … scalar conjugation") | cites **[18] of [P1-C], an unavailable companion paper**: UNVERIFIED-UPSTREAM, flagged | the closure assertions are elementary (composition and $E$-span of correspondences) | yes |
| [P1-C] Companion 2.1(i) "Every rational Hodge class in a CM-supplied subspace is algebraic" | relies on global CM-HC ([17] of [P1-C]) | **NOT used by Theorem B**; [P1-C] itself: "We use only the closure assertions" | n/a |
| [P1-C] Companion 2.2, 2.3 | saturated criterion; correspondence transfer | not used by Theorem B; used only downstream (Cor. H-type statements), cite the unavailable companion: flag | n/a |
| [P1-B] Theorem G, §8.2, §2 | Brauer cancellation (8.5)–(8.6); algebraic placements and projectors | UNVERIFIED-UPSTREAM (rStation, unrefereed); argument reproduced, valid | yes, except that the source degree is replaced by $M$ via Lemma 2.1 |
| Deligne, Hodge III, Prop. 8.2.5 | weight kernel equality | published standard | yes |
| Shioda–Katsura [7] | Fermat inductive structure | published; used through Prop. 3.3 | yes |
| [8] Gordon §3 | HC on all powers of products of elliptic curves | published survey; text not in packet; needed only for Cor. 2.2, not for Theorem B or $M=2$ | yes |
| Aoki [16, Thm 0.1], [17, Thm 1.2] | HC for powers of $J(F_M)$ factors in the stated degree families | published, but the degree list (2.7) is unverified here; needed only for Cor. 2.3 with $M>2$ | cannot check |
| [P1-B] Cor. H | uses withdrawn-independent global CM-HC ([11] of [P1-B]) | not an input to Theorem B | n/a |

### Exact checks of (1.1) and (2.6)

For each Fermat curve, `check.py`:
- enumerates the triples $(a,b,c)$ with $a+b+c\equiv0$;
- splits them into Galois orbits;
- for each orbit, computes the CM type $\{t:\langle ta\rangle+\langle tb\rangle+\langle tc\rangle=d\}$ and finds the non-conjugation element of $(\mathbf Z/d)^\times$ that stabilizes it.

Results:
- $M=12$: 110 triples, 34 orbits, decomposition $\{\mathbf Q(i):27,\ \mathbf Q(\sqrt{-3}):28\}$, total genus 55. Matches (1.1).
- $M=8$: 42 triples, 12 orbits, decomposition $\{\mathbf Q(\sqrt{-2}):12,\ \mathbf Q(i):9\}$, total genus 21. Matches (2.6).

The claim that every CM type of $\mathbf Q(\zeta_{12})$ and of $\mathbf Q(\zeta_8)$ is induced was verified by hand. For $\mathbf Q(\zeta_{12})$, the subgroups $\{1,5\}$ and $\{1,7\}$ have fixed fields $\mathbf Q(i)$ and $\mathbf Q(\sqrt{-3})$. For $\mathbf Q(\zeta_8)$, the subgroups $\{1,5\}$ and $\{1,3\}$ have fixed fields $\mathbf Q(i)$ and $\mathbf Q(\sqrt{-2})$.

## Required repairs

1. **(F1, repairable, P3)** In the proof of Lemma 2.1, justify (2.3) at a generic point of $H_j\subset|K_B(D)|$. Add:
   - the generic point of $|K_B(D)|$ lies in $U$ (all residues nonzero);
   - a generic member of $H_j$ meets $D$ only at $t_j$;

   so the moving-divisor monodromy is exactly $\chi(\gamma_j)^{\pm1}$.
2. **(Exposition)** Rename the bundle in (2.4) so that it does not clash with the curve $Y$ of Theorem B. Note that $F_M^{r-2}$ means the Fermat hypersurface of dimension $r-2$; at $M=2$ it is a quadric.
3. **(Citation hygiene)** State explicitly that Theorem B uses only the closure part of [P1-C] Companion 2.1(i), whose proof is attributed to the unavailable companion [18] of [P1-C]. State also that Theorem B does not use the CM-HC algebraicity clause.

## Overall verdict

- **Theorem B (all $M\ge2$): VALID**, up to the repairable exposition gap F1. It is conditional on the correctness of the quoted, unrefereed [P1-C] Lemma 3.4 / Prop. 3.3 and [P1-B] §2/§8.2, which I re-derived from the quoted text without finding errors. Confidence 0.85.
- **At M = 2: VALID.** The source is a point: the projective bundles over quadrics $F_2^{r-2}$, or unions of projective spaces when $r\in\{0,2\}$, have entirely algebraic cohomology. Every irreducible multiplicity determinant line is therefore algebraic over $E$, with no HC hypothesis. It is consistent with Hodge theory, because all such lines are balanced (exact check: 58 cases, 0 unbalanced). Confidence 0.88.

## What remains undecided

- I cannot check the integrity of the unquoted parts of [P1-C] and of its companion [18] (Companion results 2.1–2.3) or of [P1-B] §4/§5, or their unquoted proofs. Theorem B needs only the elementary closure part.
- Aoki's degree families in Cor. 2.3 (2.7) are not quoted, so Cor. 2.3 for $M>2$ is unverified. This does not affect $M=2$ or Cor. 2.2.
- The Corollary H variant at the end of §2.3 (very-general components, [18] LLS Theorem 1.3(2)) was not audited.
- Any downstream use of $M=2$ must still supply its own monodromy / tensor-generation step. Theorem B supplies determinant lines only, not other Hodge tensors on special members.
