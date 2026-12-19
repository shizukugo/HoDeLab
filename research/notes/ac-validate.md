# AC.1 · Validation of the discriminant method on known nonsplit families

**HEURISTIC — outcome.** The gate **passes**: the method reports nonsplit for Silaev's Shimura curve $(n,N)=(18,4)$ and for all twelve families with $(n,N)=(6,8)$. The rigid CM points over $\mathbf Q(\sqrt{-7})$ with $n=21$ and $n=42$ are all **split** (test data only, not targets).

**Exact command.** `python3 research/experiments/ac-validate.py` ([script](../experiments/ac-validate.py), commit `f094005`, runtime about 3 s). Every number below is printed by that run.

## What was tested

**PROVED — the method, internally checked.** The AB.1 shortcut (Lemma 2 prime support) cannot decide these cases: over $K=\mathbf Q(\sqrt{-3})$ the prime 2 divides $n$ and is inert. So the script computes the lattice determinant itself, then applies Lemma 1 of [AB.1](ab-realize.md). Lemma 1's proof needs only that $O_K$ is a PID acting on the lattice and that $\mu(\omega-\bar\omega)$ is rational; for $\mathbf Q(\sqrt{-3})$ the norm form $a^2+ab+b^2$ is Euclidean (rounding error at most $\tfrac14+\tfrac3{16}<1$) and $O_K=\mathbf Z[\zeta_3]\subset\mathbf Z[\zeta_n]$ for $3\mid n$. Hence $\det_KH\equiv -s$ modulo norms, with $s=\sqrt{|\det E|_{\Lambda_{\rm new}}|}$. Since $3=N(\sqrt{-3})$ and 2 is inert, the class is nonsplit exactly when $v_2(s)$ is odd. Over $\mathbf Q(\sqrt{-7})$, $2$ and $7$ are norms and $3$ is inert, so the class is nonsplit exactly when $v_3(s)$ is odd.

**PROVED — the computation, internally checked.** For each cover the script builds the cell structure lifted from two faces and $N$ arcs of $\mathbf P^1$, a tree–cotree integral basis of $H_1(C,\mathbf Z)$, the intersection form by pushing closed walks off to the left through the rotation system, and the deck action. It asserts on every cover: Euler characteristic, one rotation cycle per vertex, antisymmetry and $\det=\pm1$ of the form, integrality of $\sigma$, $\sigma^n=1$, $\sigma$ preserves the form, rank 12 for $\ker\Phi_n(\sigma)$, and $s^2=|\det|$. The signature $(3,3)$ of $K$ is checked from the exponents.

## Results

| $n$ | exponents $a$ | genus | $s$ | valuation | verdict |
|---|---|---|---|---|---|
| 18 | (1,4,4,9) | 12 | 72 | $v_2=3$ | nonsplit |
| 6 | (1,1,1,3,4,4,5,5) | 13 | 288 | $v_2=5$ | nonsplit |
| 6 | (1,1,2,2,3,5,5,5) | 13 | 288 | $v_2=5$ | nonsplit |
| 6 | (1,1,2,3,4,4,4,5) | 12 | 96 | $v_2=5$ | nonsplit |
| 6 | (1,1,3,3,3,4,4,5) | 11 | 72 | $v_2=3$ | nonsplit |
| 6 | (1,2,2,2,3,4,5,5) | 12 | 96 | $v_2=5$ | nonsplit |
| 6 | (1,2,2,3,3,3,5,5) | 11 | 72 | $v_2=3$ | nonsplit |
| 6 | (1,2,2,3,4,4,4,4) | 11 | 32 | $v_2=5$ | nonsplit |
| 6 | (1,2,3,3,3,4,4,4) | 10 | 24 | $v_2=3$ | nonsplit |
| 6 | (1,3,3,3,3,3,4,4) | 9 | 18 | $v_2=1$ | nonsplit |
| 6 | (2,2,2,2,3,4,4,5) | 11 | 32 | $v_2=5$ | nonsplit |
| 6 | (2,2,2,3,3,3,4,5) | 10 | 24 | $v_2=3$ | nonsplit |
| 6 | (2,2,3,3,3,3,3,5) | 9 | 18 | $v_2=1$ | nonsplit |

**CITED — agreement.** A. Silaev, [*Discriminants of Weil structures on cyclic covers …*](https://zenodo.org/api/records/25101941/files/nonsplit-weil-geomded.pdf/content) (retrieved 2026-12-19 UTC, unrefereed), Thm 1.2(2) and Table 1, lists exactly these thirteen exponent vectors as nonsplit, with $\det_KH\equiv-2$ for $n=18$. Our $s=72=2^3\cdot3^2$ gives $-s\equiv-2$. The exponent vectors were transcribed from that table; the computation is independent of his formula.

**PROVED — rigid CM points (test data).** Over $\mathbf Q(\sqrt{-7})$ with $N=3$: the six exponent vectors with $n=21$ and $K$-signature $(3,3)$ all give $s=7$; the eighteen with $n=42$ all give $s=448=2^6\cdot7$. In every case $v_3(s)=0$, so all are **split**. This settles backlog item 3 of [AB.1](../ideas/backlog.md): the inert prime 3 in the possible support does not occur.

**HEURISTIC — scope.** The gate tests Lemma 1 and the determinant computation on known nonsplit data, and Lemma 2's support bound (every $s$ above has prime factors dividing $n$). It does not re-examine the $F_{21}$ gluing argument of AB.1 §5.
