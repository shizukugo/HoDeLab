# AT-1 blind review: §4 Step 2 (multiplicity determinants → Weil space), conventions of §1

- Packet: `/tmp/at-packets/at1-qi-step2.md`, sha256 (recomputed) `3646b4f79d9e66b2e3adb2f2acdf39bea0fb1e7698f57f69a2f38971cd8eeecb`
- Scope: Step 2 of Prop. 4.1 and the convention-independence remark only. §3.1 / Prop. 3.1 (rStation 66 Thm B), Step 1 sign, Step 3, the Hurwitz/Chevalley–Weil data and §§5–6 are **taken as given and not reviewed**. Nothing here confirms or claims a proof of the Hodge conjecture.
- Isolation: I read only this packet (and listed `/tmp/at-packets/`, which also holds `at2-allpowers.md`; I did **not** open it). I opened no HoDeLab file except to write this one. No git, no sub-agents, no web fetches (all facts used are elementary).
- Scratch: `/tmp/at-rev-1/chk.py` (sha256 `21d52d22bd42abc855beed8a4368d0231ef35e65e01e1eb53309327aba7b87ab`), run `python3 chk.py` → `det 1`, `s_j^T C^-1 s_j = C^-1, s_j^2=I: True` (exact sympy rationals).

## Verdict table

| # | Item | Verdict | Conf. |
|---|------|---------|-------|
| 1 | §1 conventions self-consistent (PD_Y Q[G]-linear; Kronecker transpose = ι; ι = † on M_8(K); ε self-adjoint primitive) | VALID | 0.95 |
| 2 | f_k(v) ∈ εH^1(Y) = im(j^*) | VALID | 0.95 |
| 3 | β_k = aj_*PD_Y(f_k(v)) and β_1..β_8 linearly independent | VALID | 0.95 |
| 4 | β_k span one K-eigenspace H_1(A,C)_{σ'}, and D(ρ̄_σ) gives the other | VALID | 0.9 |
| 5 | F1 (vectors possibly outside im j^*) closed | VALID (closed) | 0.95 |
| 6 | No new convention mismatch in Step 2 | VALID | 0.9 |
| 7 | Convention-independence remark | VALID (terse; see finding R) | 0.8 |

## Findings (line-level)

**1. Conventions.** Packet: "$\mathrm{PD}_Y((g^{-1})^*\alpha)=g_*\mathrm{PD}_Y(\alpha)$". From $g_*(g^*\alpha\cap[Y])=\alpha\cap g_*[Y]$ and $g_*[Y]=[Y]$ (g holomorphic, orientation preserving): $g_*\mathrm{PD}(g^*\alpha)=\mathrm{PD}(\alpha)$; substituting $\alpha\mapsto(g^{-1})^*\alpha$ gives the stated identity; Q-linear extension gives Q[G]-linearity (and C-linearity after ⊗C). Transpose: $\langle g^*a,\gamma\rangle=\langle a,g_*\gamma\rangle$, and $g^*$ is the left action of $g^{-1}$, so the transpose of $x$ is $x^\iota$ — correct. ι = †: $h_0$ is $G$-invariant (checked exactly: $s_j^tC_8^{-1}s_j=C_8^{-1}$ for all j; $iI$ unitary), so $\rho(g)^\dagger=\rho(g)^{-1}=\rho(\iota g)$; both ι and † are Q-linear anti-automorphisms (rational coefficients are fixed by conjugation) agreeing on generators. ι preserves the factor since $\rho^\vee\simeq\bar\rho$ and the factor is attached to {ρ, ρ̄}. The factor is $\operatorname{End}_K(K^8)$ via ρ, so the matrix projection $P x=h_0(x,v_0)v_0/h_0(v_0,v_0)$ defines a unique ε∈Q[G] in that factor; $h_0(Px,y)=h_0(x,v_0)h_0(v_0,y)/n=h_0(x,Py)$, so $P^\dagger=P$; rank one ⇒ primitive. Under ρ̄_σ, ε acts by the conjugate matrix, a rank-one projection onto $\bar L$, consistent with (1.1).

**2. f_k(v) ∈ im j^*.** Packet: "Each $f_k$ is $G$-equivariant and $v=\varepsilon v$, so $f_k(v)=\varepsilon f_k(v)$". Equivariance for the left action on $H^1$ extends to Q[G]: $f(xv)=x\cdot f(v)$; with $v\in L=\varepsilon\rho_\sigma$, $\varepsilon v=v$. Then $j=\pi\circ\mathrm{aj}$, $j_*=\varepsilon$ (up to the harmless factor N and the identification $H_1(A)=\varepsilon H_1(Y)$), so $\operatorname{im} j^*=\operatorname{im}(j_*)^{T}=\varepsilon^\iota H^1=\varepsilon H^1$. Correct.

**3. Independence.** Packet: "$\beta_k=\pi_*\operatorname{aj}_*\mathrm{PD}_Y(f_k(v))=\operatorname{aj}_*\mathrm{PD}_Y(\varepsilon f_k(v))=\operatorname{aj}_*\mathrm{PD}_Y(f_k(v))$". Uses (a) $\mathrm{aj}_*$ G-equivariant: $\mathrm{aj}(gy)=g\,\mathrm{aj}(y)+c$, translations act trivially on $H_1$ — implicit but true; (b) PD Q[G]-linear (item 1). Injectivity of $f\mapsto f(v)$: if $f(v)=0$ then $f$ vanishes on $\mathbf C[G]v=\rho_\sigma$ (absolute irreducibility, stated in §1). So $\alpha_k$ independent; $\mathrm{PD}_Y$, $\mathrm{aj}_*$ isomorphisms ⇒ $\beta_k$ independent. Combinatorics: $\beta_{\tau(1)}\wedge\cdots=\mathrm{sgn}\,\tau\,\beta_1\wedge\cdots$, so $u_*\omega_\sigma=\pm8!\,N^{8}\cdot\mathrm{PD}_A^{-1}(\beta_1\wedge\dots\wedge\beta_8)\ne0$ given the constant sign of (4.1) (Step 1, not reviewed). The omitted $N^8$ is a nonzero scalar; immaterial.

**4. Eigenspace.** With $z=iI$: $f(zv)=\sigma(i)f(v)$, so $(z^{-1})^*\alpha_k=\sigma(i)\alpha_k$, and $z_*\mathrm{PD}(\alpha_k)=\mathrm{PD}((z^{-1})^*\alpha_k)=\sigma(i)\mathrm{PD}(\alpha_k)$. So $\beta_k$ lie in the $z_*$-eigenspace of $H_1(A,\mathbf C)$ with eigenvalue $\sigma(i)$ (explicitly, σ' = σ for the $z_*$ action on $H_1$; by Kronecker duality this pairs with the $z^*$-σ part of $H^1$). That eigenspace has dimension 8 (16-dim, two eigenvalues swapped by conjugation of a rational structure), so 8 independent β's span it. For ρ̄_σ the eigenvalue is $\bar\sigma(i)\ne\sigma(i)$: the other eigenspace. The packet's "σ' fixed by these conventions" is correct and resolves to σ' = σ on $H_1$ under $z_*$.

**5. F1 closed.** The worry was that $f_k(v)$ might have components outside $\operatorname{im}j^*$ that $u_*$ annihilates. Item 2 shows $f_k(v)\in\operatorname{im}j^*$; moreover, the β computation goes through homology push-forward and PD linearity, and would hold even without it. Closed.

**6. No new mismatch.** All actions used in Step 2 are the §1 left actions; the only transpose step (im j^*) correctly uses ι, neutralised by ε^ι=ε. The β-identity in Step 2 does not use self-adjointness at all.

**R. Convention-independence remark.** Claims are correct: ε^ι is a primitive idempotent of the same factor (ι is an anti-automorphism preserving it), primitive idempotents of a simple algebra are conjugate ($\varepsilon^\iota=w\varepsilon w^{-1}$, w a unit of $M_8(K)\subset$ Q[G]), so (a multiple of) w gives an isogeny im(Nε)→im(Nε^ι) commuting with the centre K, hence mapping $W_K$ to $W_K$. The phrase "the Kronecker pairing … is perfect; the same conclusion follows" is under-argued; a cleaner justification is item 3: the identity $\beta_k=\mathrm{aj}_*\mathrm{PD}_Y(\varepsilon f_k(v))=\mathrm{aj}_*\mathrm{PD}_Y(f_k(v))$ holds for any idempotent ε, so self-adjointness is never needed for Step 2. Repair is editorial, not mathematical.

## Overall verdict

**VALID** — confidence **0.9**. Step 2 is correct under the §1 conventions: $f_k(v)\in\varepsilon H^1=\operatorname{im}j^*$, β_1..β_8 are independent and span the σ-eigenspace of $H_1(A,\mathbf C)$, F1 is closed, and no new convention mismatch appears. The remark is correct but tersely justified (suggest replacing it with the PD-linearity argument).

## Undecided / out of scope
- Prop. 3.1 (rStation 66 Thm B, unrefereed) and the Koszul/ordinary alternation compatibility in §3.1 — not checked.
- Constancy of the sign in (4.1) and the BL Ch. 4 citation (marked UNVERIFIED in packet) — not checked.
- COMPUTED data (roots a_k, |G|, generation, Chevalley–Weil dims) — not recomputed; only G-invariance of h_0 verified.
