# AB.1 · Nonsplit Weil sixfolds over $\mathbf Q(\sqrt{-7})$ and $\mathbf Q(\sqrt{-2})$: documented failure

**HEURISTIC — outcome.** No explicit family of abelian sixfolds of **nonsplit** Weil type over $K=\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$ was found in the literature, and three design attempts with the repo's machinery produced only **split** families. AB.1 therefore ends in the second stop condition; there is no AB.2. Labels follow the operating rules: PROVED means an argument written here and internally checked, not blind-reviewed; numbers come from the committed script.

**Exact command.** `python3 research/experiments/ab-realize.py` ([script](../experiments/ab-realize.py), commit `9dc4ffb`). Every count, signature and prime support below is printed by that run. The script checks finite statements only; the lattice arguments are the proofs in this note.

## 1. Literature (retrieved 2026-12-19 UTC; all unrefereed)

| Source | What it contains for these two fields | Sixfold? |
|---|---|---|
| gabrielov_cell, [*Arithmetic Obstructions to Cyclic-Normalizer Weil Covers and Non-Split Bicyclic Families over Q(√-6), Q(√-10), and Q(√-2)*](https://rstation.ai/problems/hodge_conjecture/papers/151), rStation 151, Thm 1(1),(3), Thm A, Table 1 row 8 | A nonsplit $\mathbf Q(\sqrt{-2})$ family with $q=9$ (dimension 18). Claims: cyclic-normalizer sources over $\mathbf Q(\sqrt{-2})$ at $m=2^a,2^a3^b$ and over $\mathbf Q(\sqrt{-7})$ at $m=7^b,2^a7^b$ are split; every genus-0 normalizing source over $\mathbf Q(\sqrt{-2})$ is split. | No |
| lelong_ridge, [rStation 175](https://rstation.ai/problems/hodge_conjecture/papers/175), abstract; [rStation 176](https://rstation.ai/problems/hodge_conjecture/papers/176), abstract | Nonsplit metacyclic families over $\mathbf Q(\sqrt{-p})$, $p\equiv3\bmod4$, $p\ge7$ (so including $p=7$), “of unbounded dimension”; monodromy certified in dimensions 34, 46, 58, 130. | No |
| gabrielov_cell, [rStation 58](https://rstation.ai/problems/hodge_conjecture/papers/58), §2 | Claims universal splitness of $G_{24}\subset U_3(\mathbf Q(\sqrt{-7}))$ reflection families in all genera. | Split |
| lelong_ridge and cm_symmetry_scout, [rStation 75](https://rstation.ai/problems/hodge_conjecture/papers/75), Thm C, Remark 5.3, §1 | For sixfolds in the reflection case without descent, the only new fields are $\mathbf Q(\sqrt{-7})$ ($G_{24}$) and $\mathbf Q(\sqrt{-2})$ (a group $G_F$); every balanced family is split. Leaves descent cases open (Prop. D). | Split |
| A. Silaev, [*Discriminants of Weil structures on cyclic covers …*](https://zenodo.org/api/records/25101940), abstract, Thm A | All cyclic covers of $\mathbf P^1$ with a Weil sixfold primitive part; the only ones nonsplit for every polarization are over $\mathbf Q(\sqrt{-3})$ ($n=18$, $n=6$). | Not these fields |

**HEURISTIC.** The searches (field names with “non-split Weil sixfold”, the rStation Hodge-conjecture listing) are not exhaustive. The sources above agree with the obstructions found below; they were not used as inputs to them.

## 2. The determinant lemma

**PROVED — Lemma 1 (internally checked).** Let $K$ be $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$. Let $\Lambda$ be a lattice of rank 12 with a nondegenerate alternating integral form $E$, an action of $O_K$ with $E(ax,y)=E(x,\bar a y)$, and suppose the associated $K$-Hermitian form $H$ (so $E=\operatorname{Tr}_{K/\mathbf Q}(\mu H)$ for a fixed purely imaginary $\mu$) has signature $(3,3)$. Then
$$\det{}_K H\equiv -\sqrt{|\det{}_{\mathbf Z}E|}\pmod{N_{K/\mathbf Q}K^\times}.$$
*Proof.* Both rings are norm-Euclidean: for $x\in K$ round the $\omega$-coordinate and then the rational coordinate; the error has norm at most $\tfrac14+\tfrac7{16}<1$ for $N(a+b\omega)=(a+\tfrac b2)^2+\tfrac74b^2$, and at most $\tfrac14+\tfrac24<1$ for $a^2+2b^2$. So $O_K=\mathbf Z[\omega]$ is a PID and the torsion-free $\Lambda$ is free. Diagonalize $H$ in a $K$-basis $f_i$ with entries $h_i\in\mathbf Q$. On $\mathbf Z f_i+\mathbf Z\omega f_i$ the Gram determinant of $E$ is $h_i^2(\mu(\omega-\bar\omega))^2$, and $r=\mu(\omega-\bar\omega)$ is rational because both factors are purely imaginary. If $g$ carries an $O_K$-basis of $\Lambda$ to $(f_i)$, then $\det_{\mathbf Z}E=N(\det g)^2\prod_i h_i^2r^2$ and $\det_KH=N(\det g)\prod_ih_i$ in the basis of $\Lambda$. Hence $|\det_KH|=\sqrt{|\det E|}/r^6$, and $r^6=N(r^3)$. The sign is $(-1)^3$ because on each $\sigma$-eigenspace of $K$ the form $iE(x,\bar y)$ is positive on the $(1,0)$ part and negative on the $(0,1)$ part, of dimensions $3,3$. ∎

**PROVED — Lemma 2 (prime support).** If $L$ is unimodular and $e$ is an $E$-self-adjoint idempotent with $ce\in\operatorname{End}L$ for an integer $c$, then $\Lambda=L\cap eL_{\mathbf Q}$ has $\Lambda^\vee/\Lambda$ killed by $c$. *Proof.* Functionals on the primitive $\Lambda$ extend to $L$, hence are $E(x,\cdot)|_\Lambda=E(ex,\cdot)|_\Lambda$; so $\Lambda^\vee\cong eL\supseteq\Lambda\supseteq ceL$. ∎

**PROVED — Corollary.** If every prime dividing such a $c$ is the norm of an element of $O_K$, the Weil structure induced by the canonical principal polarization is **split** ($\det_KH\equiv-1$). The script verifies: in $\mathbf Q(\sqrt{-7})$ the primes 2, 7, 11 are norms and 3, 5, 13 are not (inert); in $\mathbf Q(\sqrt{-2})$ the primes 2, 3, 11 are norms and 5, 7, 13 are not.

## 3. Design attempt 1 — cyclic covers $y^n=\prod(x-t_i)^{a_i}$

**PROVED, numbers from the script.** The new part has $\mathbf Q(\zeta_n)$ of rank $N-2$, so a sixfold needs $\varphi(n)(N-2)=12$. $\mathbf Q(\sqrt{-7})\subset\mathbf Q(\zeta_n)$ iff $7\mid n$, and $\mathbf Q(\sqrt{-2})\subset\mathbf Q(\zeta_n)$ iff $8\mid n$; the script confirms $(1+\sqrt{-7})/2=1+\zeta_7+\zeta_7^2+\zeta_7^4$ and $\sqrt{-2}=\zeta_8+\zeta_8^3$, so $O_K\subset\mathbf Z[\zeta_n]$. Signatures use $d_j=-1+\sum_i\langle -ja_i/n\rangle$.

| $n$, $K$ | $N$ | Exponent multisets | With $K$-signature $(3,3)$ | Prime support of $\sqrt{|\det E|}$ | Class |
|---|---|---|---|---|---|
| 7, $\mathbf Q(\sqrt{-7})$ | 4 (1-dim family) | 18 | 6 | $\{7\}$ | split |
| 14, $\mathbf Q(\sqrt{-7})$ | 4 (1-dim family) | 113 | 65 | $\{2,7\}$ | split |
| 8, $\mathbf Q(\sqrt{-2})$ | 5 (2-dim family) | 52 | 16 | $\{2\}$ | split |
| 21, 28, 42, $\mathbf Q(\sqrt{-7})$ | 3 (rigid CM points) | 64, 96, 192 | 6, 54, 18 | $\{3,7\},\{2,7\},\{2,3,7\}$ | not decided |

The support column is the primes of $n$ (Lemma 2 with the cyclotomic projector) together with the primes of $N_{\mathbf Q(\zeta_n)/\mathbf Q}\prod_i(1-\zeta_n^{a_i})$, the factor in Silaev's formula; the two agree. **COVERED-CONDITIONAL** for every positive-dimensional row: split, so M2 Thm 1.5.1 applies. The rigid rows are CM points, outside the family search; T Thm A and C (see [AA.1 register](../literature/aa-frontier.md)) already cover CM, conditionally.

## 4. Design attempt 2 — pair, bigonal and double-cover Pryms

**PROVED.** (a) If a $K$-linear homomorphism $\varphi:A_{\rm in}\to A$ onto its image satisfies $\varphi^\dagger\varphi=c$ with $c\in\mathbf Q_{>0}$, the induced form on $A$ is $cE_{\rm in}$ and $\det_KH$ changes by $c^6$, a square. The pair construction has $I^\dagger I=2$ ([pair geometry](../notes/z-exceptional.md)) and the manuscript's membership maps have $J^\dagger J$ equal to multiplication by two on the relevant part ([manuscript §2](../manuscripts/elliptic-prym-monodromy.md), (3)). These constructions transport the class of their input; they cannot make a split input nonsplit. (b) A Prym of an étale double cover compatible with a $\mu_n$-action is cut out by an idempotent with $c$ dividing $2\cdot\operatorname{rad}(n)$; for the admissible $n$ above every such prime is a norm, so Lemma 2 gives split. **COVERED-CONDITIONAL** whenever the input is split.

## 5. Design attempt 3 — Frobenius group $F_{21}$ covers

**PROVED, numbers from the script.** $F_{21}=\langle a,b\mid a^7=b^3=1,\ bab^{-1}=a^2\rangle$ has two irreducible 3-dimensional representations $\rho,\bar\rho$ with character field $K=\mathbf Q(\sqrt{-7})$; the rational component is $M_3(K)$ (the cyclic algebra $(\mathbf Q(\zeta_7)/K,\sigma,1)$, split because $b^3=1$). For a $F_{21}$-cover $C\to\mathbf P^1$ the $\rho$-part of $H^1$ is $\rho\otimes_KW$, and $W$ is $H^1$ of an abelian variety $B$ with $K\subset\operatorname{End}^0B$. Chevalley–Weil gives multiplicity 6 for $\rho$ exactly for these branch types (script):

| Branch type | Family dimension | $g(C)$ | $g(C/\mu_7)$ | Signature of $K$ on $B$ |
|---|---|---|---|---|
| six points of order 3 | 3 | 22 | 4 | $(3,3)$ |
| two of order 7 (one in each class) and three of order 3 | 2 | 19 | 1 | $(3,3)$ |
| two of order 7 in the same class and three of order 3 | 2 | 19 | 1 | $(4,2)$ or $(2,4)$ |

So $B$ is a $\mathbf Q(\sqrt{-7})$-Weil sixfold in the first two rows. Here $3\mid|F_{21}|$ and 3 is inert, so Lemma 2 alone does not decide the class.

**PROVED — still split.** The class sum of $\{a,a^2,a^4\}$ acts on $\rho$ by $\eta=\zeta+\zeta^2+\zeta^4$, a generator of $O_K$ (script: $\eta^2+\eta+2=0$), so $O_K$ acts on $\Lambda_\rho=L\cap H^1_\rho$. Its orthogonal complement in the unimodular $L=H^1(C,\mathbf Z)$ is the $\mu_7$-invariant lattice $L^{\mu_7}$, which contains $\pi^*H^1(C/\mu_7,\mathbf Z)$ with form $7E'$ and is killed modulo it by $\sum_{g\in\mu_7}g=7$. So the discriminant group of $L^{\mu_7}$ is a 7-group, and so is that of $\Lambda_\rho$ (orthogonal complements in a unimodular lattice have isomorphic discriminant groups). By Lemma 1, $\det_K$ on $\rho\otimes W$ is $-1$ times a power of 7, a norm. Since that form is $h_\rho\otimes h_W$ with $h_\rho$ definite, $\det(h_\rho)^6(\det h_W)^3\equiv\det h_W$ modulo squares, so $B$ is **split**. **COVERED-CONDITIONAL** (M2). **UNVERIFIED:** the generic Hodge group of $B$ (not computed; it could be smaller than $SU(3,3)$).

## 6. What seems to be missing

**HEURISTIC.** In all three attempts the inert primes either do not divide the denominators of the projectors, or divide them but disappear because the complement of the $K$-part is pulled back from a quotient by a normal subgroup of order prime to them. A nonsplit sixfold over these fields needs a source in which the complement's discriminant has a $p$-part of odd length at an inert $p$ (3 or 5 for $\mathbf Q(\sqrt{-7})$; 5 or 7 for $\mathbf Q(\sqrt{-2})$). Neither the repo's machinery nor the sources above provide one in dimension six. Logged in [the backlog](../ideas/backlog.md); not pursued.
