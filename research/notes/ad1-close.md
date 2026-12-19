# AD.1 close · the $|G|\le168$ search over $\mathbf Q(\sqrt{-7})$ and $\mathbf Q(\sqrt{-2})$

*2026-12-19. Phase AD.1 only (second request). Every number below comes from the committed scripts listed in §7; labels follow the Phase AA operating rules. "Verified" is not used: the new arguments here have had no blind review.*

## 1. What is now proved

Throughout:
- $K=\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$;
- $\pi:C\to\mathbf P^1$ is a connected Galois cover with finite group $G$;
- $\chi$ is an irreducible character of $G$ with $\mathbf Q(\chi)=K$, afforded by $\rho$;
- $\bar G=G/\ker\chi$ is the faithful quotient of $\chi$.

The *$\chi$-part* is the abelian variety $B$ with $H_1(B,\mathbf Q)=W=\operatorname{Hom}_{K[G]}(\rho_K,U)$, where:
- $U=(e_\chi+e_{\bar\chi})H_1(C,\mathbf Q)$, with $K$ acting through the centre of $\mathbf Q[G]$;
- the polarization is induced from the principal polarization of $JC$, by any embedding $W\hookrightarrow U$, $w\mapsto v\otimes w$; its class does not depend on $v$.

This requires $\rho$ to be realized over $K$ (Schur index 1). The definitions are as in §1.2 of `research/notes/splitness-note.md`. $B$ is a *Weil sixfold* when $\rho$ has multiplicity 6 in $H_1(C,\mathbf C)$ and the $K$-signature is $(3,3)$.

**Theorem (PROVED, internally checked; exact computation).** Every Weil sixfold over $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$ that arises as the $\chi$-part of a $G$-cover of $\mathbf P^1$, with Schur index 1 and faithful quotient of order at most 168, is **split**: $\det H_B\equiv-1\pmod{N_{K/\mathbf Q}K^\times}$. Here $G$ may be any finite group, and branch points may lie anywhere, including where the local monodromy is in $\ker\chi$.

Proof outline:
- **Reduction.** Lemma A (§3) reduces to a faithful datum on $\bar G$ (§2).
- **Completeness of the scan.** The scan lists every faithful character and every realizable branch datum on such groups.
- **Schur index 1.** It holds exactly for the 25 characters that have a subgroup $S$ with $\dim\rho^S=1$.
- **$\mathbf Q(\sqrt{-2})$.** Corollary C (§3) proves splitness for every tuple of every $\mathbf Q(\sqrt{-2})$ character. As a check, ac2-disc computed one tuple per datum: 1 510 data, all split.
- **$\mathbf Q(\sqrt{-7})$.** Every braid orbit of every realizable datum was enumerated exactly, 147 orbits in all. One tuple per orbit was computed with ac2-disc, and all are split. Lemma E (§3) shows this covers every cover. For the three characters of degree 3, Corollary C* (§3) gives an independent proof.

**Exclusions** (the hypothesis "Schur index 1" fails):

| Faithful quotient | Field | $\chi(1)$ | Realizable data | Why excluded |
|---|---|---|---|---|
| `[168,21]` $Q_8\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 14 | Schur index 2 (wedderga: 2; certificate: anisotropic at 2) |
| `[168,23]` $Q_8\rtimes(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 6 | 30 | Schur index 2 (wedderga: 2; certificate: anisotropic at 2) |
| `[96,123]` $C_3\rtimes((C_8\times C_2)\rtimes C_2)$ | $\mathbf Q(\sqrt{-2})$ | 4 | 86 | Schur index 2 (**wedderga says 1**; certificate: anisotropic at 3) |

For these characters $\rho$ is not realized over $K$. The $\chi$-part is then not of the form $\rho_K\otimes W$ but carries a quaternion algebra over $K$, so the theorem says nothing about it. The certificates are the `SCHUR` lines of `research/experiments/ad1b-disc.out` (commit `42240f1`); the argument is in §3 of `splitness-note.md`. No character of Schur index 1 lacks a subgroup $S$ with $\dim\rho^S=1$.

**Not covered.**
- Faithful quotients of order above 168.
- Other fields.
- Weil structures in which $K$ does not act through the centre of $\mathbf Q[G]$ as $\mathbf Q(\chi)$, e.g. the cyclic new parts (treated separately in AB.1).
- Sums of several isotypic parts.
- Covers of curves of positive genus.
- Polarizations other than the induced one.
- Hodge groups of the families.

## 2. Corrections to the premises of the request (recorded before running)

1. **`ac2-faithful.g` did not cover all $\mathbf Q(\sqrt{-2})$ quotients.** Its order list was `[8,16,24,32,40,56,80,104,112,120,160,168]`, the divisors of survivor orders. GL(2,3) (order 48) and the groups of order 64, 96 and 128 were not scanned. The scan below covers every $n\le168$ with $8\mid n$ (3 727 groups), and finds 20 faithful $\mathbf Q(\sqrt{-2})$-characters rather than one.
2. **wedderga's Schur index is wrong for `[96,123]`.** `SchurIndexByCharacter` returns 1, but the index is 2. So the Schur index is certified independently here:
   - index 1 by a subgroup $S$ with $\dim\rho^S=1$, since the index divides the multiplicity of $\chi$ in $\operatorname{Ind}_S^G1$;
   - index 2 by the anisotropy certificate.
3. **One tuple per datum decides only one connected family.** The class is constant on braid orbits (Lemma E), but a branch datum can have several orbits. Here 18 of the 129 $\mathbf Q(\sqrt{-7})$ data with index 1 have two, so the theorem needs every orbit or a general argument.

## 3. Lemmas and proofs

Lemmas 1 and 2 are from AB.1 (`research/notes/ab-realize.md`), and Lemmas A and B from AC.2 (`research/notes/ac2-search.md`). All four, and Corollary C, were proved with full proofs in `research/notes/splitness-note.md` and passed one blind review (`research/reviews/ad3-splitness-review.md`). They are restated here for completeness.

**Lemma 1.** Let $O_K=\mathbf Z[\omega]$, with $\omega=(1+\sqrt{-7})/2$ resp. $\sqrt{-2}$ (a PID), and let $\Lambda$ be a free $O_K$-module of rank $\ell$. Let $E$ be a nondegenerate alternating $\mathbf Q$-valued form on $\Lambda$ with $E(ax,y)=E(x,\bar ay)$, and $H(x,y)=E(x,\sqrt{-D}y)+\sqrt{-D}E(x,y)$, of signature $(p,q)$. Then
$$\det{}_KH\equiv(-1)^q\sqrt{|\det{}_{\mathbf Z}E|}\pmod{N(K^\times)},$$
and the square root is rational.

*Proof.* In an $H$-orthogonal $K$-basis $f_i$ with $H(f_i,f_i)=h_i$, the Gram determinant of $E$ on $\mathbf Zf_i+\mathbf Z\omega f_i$ is $(h_i\theta)^2$, with $\theta=\kappa(\omega-\bar\omega)\in\{\tfrac12,1\}$ and $\kappa=1/(2\sqrt{-D})$. Passing to an $O_K$-basis multiplies $\det_{\mathbf Z}E$ by $N(\det g)^{-2}$ and $\det_KH$ by $N(\det g)^{-1}$. So $|\det_KH|=\theta^{-\ell}\sqrt{|\det_{\mathbf Z}E|}$, and $\theta^{-\ell}$ is a norm ($2=N(\omega)$ for $D=7$; $\theta=1$ for $D=2$). The sign comes from the signature. ∎

**Lemma 2.** Let $L$ be unimodular, $P$ a self-adjoint idempotent, and $cP(L)\subset L$. Then $\Lambda=L\cap PL_{\mathbf Q}$ has $c\Lambda^\vee\subset\Lambda$, so $|\det E|_\Lambda|$ has only prime factors dividing $c$.

*Proof.* For $\lambda\in\Lambda^\vee$, the functional $x\mapsto E(\lambda,cPx)$ is integral on $L$, so it equals $E(y,\cdot)$ with $y\in L$. Self-adjointness gives $y=c\lambda$. ∎

**Lemma A (faithful reduction; branch points in $\ker\chi$).** Let $\Gamma=\ker\chi$ and $f:C\to C/\Gamma$. The transfer $f^!$ identifies the $\chi$-part of $C/\Gamma$, for the faithful character of $\bar G$, with that of $C$, $G$-equivariantly and compatibly with $K$, and it multiplies the intersection form by $|\Gamma|$. So the classes agree, since $\det$ changes by $|\Gamma|^6$. A branch point whose monodromy lies in $\Gamma$ is unramified for $C/\Gamma\to\mathbf P^1$. The images of the other monodromies generate $\bar G$, have product 1, and satisfy the Weil conditions. ∎

**Lemma B.** If $\dim\rho^S=1$ (which forces Schur index 1), then $V=(e_\chi+e_{\bar\chi})a_SH_1(C,\mathbf Q)$ is a 6-dimensional $K$-space, and $H_U|_V=\gamma h_W$ with $\gamma\in\mathbf Q_{>0}$. Hence $\delta=\det_K(H_U|_V)$. This is the quantity `ac2-disc.py` computes. (Proof: $H_U=h_\rho\otimes h_W$ by Schur's lemma, and $a_S$ projects $\rho_K$ onto a line.) ∎

**Lemma E (the class is a topological invariant of the cover; new).** Let $\mathbf g,\mathbf g'$ be tuples in the same Nielsen class (generating, product 1, same multiset of classes in any order). Suppose $\mathbf g'$ is obtained from $\mathbf g$ by a braid and a simultaneous conjugation. Then $\delta(G,\chi,\mathbf g)=\delta(G,\chi,\mathbf g')$.

*Proof.* $\delta=\det_K(H_U|_V)$ with $H_U(x,y)=E(x,Ty)+\sqrt{-D}E(x,y)$. So $\delta$ depends only on the triple $(H_1(C,\mathbf Z),E,\text{$G$-action})$, through the central elements $e_\chi$, $T$ and through $a_S$.

- *Braid.* The braid move $\sigma_i$ is induced by a homeomorphism of $\mathbf P^1$ that preserves the branch set and acts on $\pi_1$ of the punctured sphere by the Hurwitz action. It lifts to a $G$-equivariant homeomorphism between the two covers. That homeomorphism preserves orientation, hence the intersection form and the $G$-action on $H_1$.
- *Conjugation.* Simultaneous conjugation by $h$ gives the same cover with the $G$-action composed with $x\mapsto hxh^{-1}$. This fixes $\chi$, $e_\chi$ and $T$, and replaces $a_S$ by $a_{hSh^{-1}}$, which is again a subgroup with $\dim\rho^{hSh^{-1}}=1$. By Lemma B the class does not depend on the choice of $S$: it equals $\det h_W$ up to squares.

By the Riemann existence theorem, every $G$-cover with a given branch datum comes from a tuple of its Nielsen class. So computing one tuple in every braid orbit modulo $\operatorname{Inn}(G)$ decides every cover with that datum. ∎

**Corollary C (prime support).** Let $(G,\chi,\mathbf g)$ be a Weil datum with a subgroup $S$ such that $\dim\rho^S=1$. If no prime dividing $|G|$ is inert in $K$, then $B$ is split for every tuple. For $\mathbf Q(\sqrt{-7})$ this also uses that 2 splits.

*Proof.* Put $P=(e_\chi+e_{\bar\chi})a_S$. It is self-adjoint, and $|G||S|P\in\mathbf Z[G]$. By Lemma 2, $\Lambda_V=L\cap V$ has $|\det E|$ supported on primes of $|G|$.

The element $T=\sqrt{-D}(e_\chi-e_{\bar\chi})$ satisfies $|G|T\in\mathbf Z[G]$, so $\Lambda'=O_K\Lambda_V$ has $[\Lambda':\Lambda_V]$ supported on primes of $2|G|$. Lemma 1 on $\Lambda'$, with $\ell=6$ and $(p,q)=(3,3)$, gives $\det_K(H_U|_V)\equiv-r$, where $r>0$ is a ratio of products of primes dividing $2|G|$. Since no such prime is inert, $r$ is a norm, so $\det_K(H_U|_V)\equiv-1$. Lemma B finishes the proof. ∎

**Corollary C\* (odd degree, actual denominators; new, PROVED internally checked).** Let $(G,\chi,\mathbf g)$ be a Weil datum with $d=\chi(1)$ odd and Schur index 1. Let:
- $c\ge1$ satisfy $c\,(e_\chi+e_{\bar\chi})\in\mathbf Z[G]$;
- $f$ be the conductor of the order generated by the class-sum eigenvalues $|C|\chi(C)/d$ in $O_K$, i.e. the gcd of their $\omega$-coordinates.

If every prime dividing $cf$ is the norm of an element of $O_K$, then $B$ is split for every tuple.

*Proof.* Take $P=e=e_\chi+e_{\bar\chi}$, which is self-adjoint. By Lemma 2, $\Lambda_U=L\cap U$ has $|\det E|$ supported on primes of $c$.

The class sums are central elements of $\mathbf Z[G]$. They preserve $\Lambda_U$ and act on it through the order $\mathbf Z+fO_K$. So $\Lambda'=O_K\Lambda_U$ satisfies $f\Lambda'\subset\Lambda_U$, and the index is supported on primes of $f$. $\Lambda'$ is free of rank $6d$, which is even.

$H_U=h_\rho\otimes h_W$ has signature $(3d,3d)$, and $3d$ is odd. Lemma 1 therefore gives $\det_KH_U\equiv-1$. On the other hand,
$$\det{}_KH_U=\det(h_\rho)^6\det(h_W)^d\equiv\det h_W\quad\text{modulo squares},$$
since $d$ is odd. Hence $\det h_W\equiv-1$. ∎

**Application** (`research/experiments/gap/ad1c-denominators.out`). Every listed prime is a norm, so C\* applies to all three groups:

| Group | $c$ | $f$ | primes |
|---|---|---|---|
| $C_7\rtimes C_3$ | 7 | 1 | 7 |
| $C_2\times(C_7\rtimes C_3)$ | 14 | 1 | 2, 7 |
| $\mathrm{PSL}(3,2)$ | 56 | 8 | 2, 7 |

For the three characters of degree 6 over $\mathbf Q(\sqrt{-7})$, neither corollary applies:
- C\* needs odd degree.
- Corollary C fails because $3\mid|G|$ is inert.
- For the only subgroups with $\dim\rho^S=1$ (order 6), the denominators of $e\,a_S$ are 126, 84 and 84, all divisible by 3.

These three are decided by braid orbits.

## 4. Results

**AD.1a, the scans** (`ad1c-scan.g`; `TOTAL` lines).

| Field | Groups scanned | Faithful $K$-characters | Weil data | With product-one tuples | Realizable (exact) | On index-1 characters | On index-2 characters |
|---|---|---|---|---|---|---|---|
| $\mathbf Q(\sqrt{-7})$ | 203 | 8 | 3 767 | 562 | 173 | 129 (6 characters) | 44 (2 characters) |
| $\mathbf Q(\sqrt{-2})$ | 3 727 | 20 | 127 043 | 10 567 | 1 596 | 1 510 (19 characters) | 86 (1 character) |

Realizability was decided by the exact Möbius count for every datum with a positive product-one count. It agrees with brute force on 518 and 10 001 data respectively. No witness search was capped.

**AD.1b, the classes.** All by `ac2-disc.py`, unchanged since AC.2. Every run starts with the Silaev self-test on $(1,1,1,3,4,4,5,5)$, which gives $\det_KH=-18432$, NONSPLIT, in all four runs.

The table below is the final table by faithful quotient (`ad1c-summary.out`):
- *data* counts one witness per realizable datum (`ad1c-disc-1.out`, `ad1c-disc-2.out`);
- *orbits* counts every braid orbit modulo Inn (`ad1c-braid-c.out`, `ad1c-disc-components-c.out`).

| Faithful quotient | Field | $\chi(1)$ | Weil data | Realizable | Data split / nonsplit / not computed | Braid orbits | Orbits split / nonsplit | Every tuple by |
|---|---|---|---|---|---|---|---|---|
| `[21,1]` $C_7\rtimes C_3$ | $\sqrt{-7}$ | 3 | 12 | 5 | 5 / 0 / 0 | 5 | 5 / 0 | orbits; C\* |
| `[42,2]` $C_2\times(C_7\rtimes C_3)$ | $\sqrt{-7}$ | 3 | 157 | 35 | 35 / 0 / 0 | 35 | 35 / 0 | orbits; C\* |
| `[126,8]` $S_3\times(C_7\rtimes C_3)$ | $\sqrt{-7}$ | 6 | 108 | 15 | 15 / 0 / 0 | 15 | 15 / 0 | orbits |
| `[168,11]` $C_7\rtimes(C_3\times D_8)$ | $\sqrt{-7}$ | 6 | 560 | 19 | 19 / 0 / 0 | 21 | 21 / 0 | orbits |
| `[168,20]` $D_8\times(C_7\rtimes C_3)$ | $\sqrt{-7}$ | 6 | 827 | 16 | 16 / 0 / 0 | 20 | 20 / 0 | orbits |
| `[168,21]` $Q_8\times(C_7\rtimes C_3)$ | $\sqrt{-7}$ | 6 | 1640 | 14 | 0 / 0 / 14 | — | — | excluded (index 2) |
| `[168,23]` $Q_8\rtimes(C_7\rtimes C_3)$ | $\sqrt{-7}$ | 6 | 424 | 30 | 0 / 0 / 30 | — | — | excluded (index 2) |
| `[168,42]` $\mathrm{PSL}(3,2)$ | $\sqrt{-7}$ | 3 | 39 | 39 | 39 / 0 / 0 | 51 | 51 / 0 | orbits; C\* |
| `[16,8]` QD16 | $\sqrt{-2}$ | 2 | 80 | 17 | 17 / 0 / 0 | — | — | C |
| `[48,29]` GL(2,3) | $\sqrt{-2}$ | 2 | 166 | 96 | 96 / 0 / 0 | — | — | C |
| `[64,41]` | $\sqrt{-2}$ | 4 | 380 | 19 | 19 / 0 / 0 | — | — | C |
| `[64,46]` | $\sqrt{-2}$ | 4 | 229 | 11 | 11 / 0 / 0 | — | — | C |
| `[64,152]` | $\sqrt{-2}$ | 4 | 1496 | 18 | 18 / 0 / 0 | — | — | C |
| `[64,258]` | $\sqrt{-2}$ | 4 | 16528 | 136 | 136 / 0 / 0 | — | — | C |
| `[96,120]` QD16 × $S_3$ | $\sqrt{-2}$ | 4 | 5320 | 114 | 114 / 0 / 0 | — | — | C |
| `[96,123]` | $\sqrt{-2}$ | 4 | 3646 | 86 | 0 / 0 / 86 | — | — | excluded (index 2) |
| `[128,91]` (2 characters) | $\sqrt{-2}$ | 4 | 2910 | 136 | 136 / 0 / 0 | — | — | C |
| `[128,134]` | $\sqrt{-2}$ | 4 | 2417 | 53 | 53 / 0 / 0 | — | — | C |
| `[128,137]` | $\sqrt{-2}$ | 4 | 1653 | 44 | 44 / 0 / 0 | — | — | C |
| `[128,141]` (2 characters) | $\sqrt{-2}$ | 4 | 4908 | 228 | 228 / 0 / 0 | — | — | C |
| `[128,142]` (2 characters) | $\sqrt{-2}$ | 4 | 3656 | 76 | 76 / 0 / 0 | — | — | C |
| `[128,962]` (2 characters) | $\sqrt{-2}$ | 4 | 3766 | 44 | 44 / 0 / 0 | — | — | C |
| `[128,2023]` (2 characters) | $\sqrt{-2}$ | 4 | 79888 | 518 | 518 / 0 / 0 | — | — | C |

Totals:
- $\mathbf Q(\sqrt{-7})$: 129 data and 147 orbits computed, all split; 44 data excluded.
- $\mathbf Q(\sqrt{-2})$: 1 510 data computed, all split; every tuple is covered by Corollary C; 86 data excluded.
- **No nonsplit class appeared**, so the stop condition did not fire.

**Braid orbits** (`ad1c-braid.py`). For each datum, the Nielsen class modulo Inn has exactly $T=N\cdot(\#\text{orderings})/|G/Z(G)|$ points. Here $N$ is the exact Möbius count, and Inn acts freely on generating tuples. The orbits were found by breadth-first search under $\sigma_i:(g_i,g_{i+1})\mapsto(g_{i+1},g_{i+1}^{-1}g_ig_{i+1})$, seeded by the witness and then by random tuples outside the known orbits. The search stopped exactly when the orbits covered all $T$ points; covering more would have been an error.

- Two engines were used: Python (`ad1c-braid.py`) and C (`ad1c-braid.c`). Over the 90 data computed by both, they agree on $T$, the number of orbits and the orbit sizes.
- 111 data have one orbit and 18 have two. The 18 are 2 on `[168,11]`, 4 on `[168,20]` and 12 on PSL(3,2).
- The largest Nielsen class modulo Inn, on PSL(3,2), has 13 800 960 points.

## 5. AD.1c consistency checks

**The 209 AC.2 reductions** (`ad1c-compare.py`).
- *Exact matching.* Element numbering is `AsSSortedList(SmallGroup(id))` in both runs, and the multiplication tables are identical. Each AC.2 witness tuple was checked to have product 1 and to generate its group. It was then mapped to the scan's class numbering, which agrees with AC.2's own class labels for all 209 keys. The AC.2 character is the scan's character or its conjugate in every case.
- *Counting.* The 209 keys are **169 distinct data**: 40 data occur under both labels $\chi$ and $\bar\chi$, which describe the same cover and branch datum. These are the 5 data of $C_7\rtimes C_3$ and the 35 of $C_2\times(C_7\rtimes C_3)$.
- **Missing: 0.** All 169 are realizable data of the scan.
- **Extra: 4.** All are on `[168,23]` (Schur index 2): the multisets $[2,2,2,5]$, $[5,6,6,6]$, $[7,7,7]$ and $[11,11,11]$, each with 504 generating tuples. They are realizable faithful data that are not reductions of AC.2 survivors.

**The 377 AC.2 data without a witness.** They were decided exactly in the previous AD run: `research/experiments/gap/ad1a-unverified.g`, commit `42240f1`, output `ad1a-unverified.out.gz`, line `AD1A total=377 not_realizable=377 realized=0`. **None is realizable**, because the exact number of generating product-one tuples is 0 for each. So they have no reductions.

Independently of that decision, they are covered by the theorem. If any were realizable, Lemma A would map it to a realizable faithful datum on a quotient of order at most 168, and the scan lists all such data and their classes.

## 6. Budget

Wall-clock times on 2026-12-19:

| Step | Time |
|---|---|
| Scans | 95 s ($\sqrt{-7}$) and 445 s ($\sqrt{-2}$), in parallel |
| Denominators | 4 s |
| Comparison | under 1 min |
| Braid orbits | 1 s (Python engine), 42 s (C engine) |
| `ac2-disc` | 2 min 51 s ($\sqrt{-7}$ data and Python-engine orbits, 11:42:53–11:45:44); 3 min 8 s (C-engine orbits, 11:46:34–11:49:42); 647 s ($\sqrt{-2}$ data) |

The total is well under the 4-hour budget. Everything ran to completion: no group or datum was left undone.

## 7. Commands (from the repository root; versions in `research/state/ad-run.md`)

```
~/opt/gap-4.14.0/gap -q -b -c 'FIELDNO := 1;' research/experiments/gap/ad1c-scan.g > research/experiments/gap/ad1c-scan-1.out
~/opt/gap-4.14.0/gap -q -b -c 'FIELDNO := 2;' research/experiments/gap/ad1c-scan.g > research/experiments/gap/ad1c-scan-2.out
~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ad1c-denominators.g > research/experiments/gap/ad1c-denominators.out
python3 research/experiments/ad1c-compare.py > research/experiments/ad1c-compare.out
python3 research/experiments/ad1c-braid.py research/experiments/gap/ad1c-scan-1.txt "126,8" "168,11" "168,20" "21,1" "42,2" > research/experiments/ad1c-braid.out
cc -O2 -o /tmp/ad1c-braid research/experiments/ad1c-braid.c
python3 research/experiments/ad1c-braid.py --engine c --out research/experiments/ad1c-components-c.txt research/experiments/gap/ad1c-scan-1.txt "126,8" "168,11" "168,20" "21,1" "42,2" "168,42" > research/experiments/ad1c-braid-c.out
python3 research/experiments/ac2-disc.py research/experiments/gap/ad1c-scan-1.txt > research/experiments/ad1c-disc-1.out
python3 research/experiments/ac2-disc.py research/experiments/gap/ad1c-scan-2.txt > research/experiments/ad1c-disc-2.out
python3 research/experiments/ac2-disc.py research/experiments/ad1c-components.txt > research/experiments/ad1c-disc-components.out
python3 research/experiments/ac2-disc.py research/experiments/ad1c-components-c.txt > research/experiments/ad1c-disc-components-c.out
python3 research/experiments/ad1c-summary.py > research/experiments/ad1c-summary.out
gzip -9 research/experiments/gap/ad1c-scan-1.txt research/experiments/gap/ad1c-scan-2.txt research/experiments/ad1c-components.txt research/experiments/ad1c-components-c.txt
```

After compression, `ad1c-compare.py` and both braid runs were rerun from the `.gz` files and gave byte-identical outputs. `ac2-disc.py` accepts the `.gz` paths directly. The GAP runs sent stderr, which held only syntax warnings, to `/tmp`.
