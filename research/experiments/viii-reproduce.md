# Phase VIII · exact finite checks

From the project root, using Node.js v22.23.2 (no third-party packages):

```sh
node research/experiments/viii-profiles.mjs
```

[Complete source](viii-profiles.mjs). All arithmetic inputs in this experiment are integers exactly representable in the ranges used. No random seed, network, CAS or external data are required. The script aborts on a failed assertion. These are checks of evaluations, not proofs that a cycle exists, a particular Hodge tensor is algebraic, or a moduli component is nonempty.

## Inputs and exact result fields

| Test | Input | Output asserted |
|---|---|---|
| Scalar correspondences on a double plane | Diagonal, deck graph, both point fibres, divisor product, negative multiple of the transcendental projector | Six zeros for the discriminant |
| Independent geometric control | Van Geemen–Schütt rank-18 action, root of $t^3+t^2-2t-1$; NS correction as in the [trace proof](../proofs/viii-trace.md) | 504 (not a rank-21 example) |
| Cubic trace form | All $a+bt+ct^2$, $-3\le a\le3$, $-4\le b,c\le4$; multiplication matrices on the cubic | 567 profiles equal $686(b^2-bc+c^2)$ |
| Proposed Hecke return | $\mathrm{SL}_2(8)$ on conjugate pairs in $\mathbf P^1(64)\setminus\mathbf P^1(8)$, using $x^3+x+1$ for $\mathbf F_8/\mathbf F_2$ and $w^2+w+1$ for $\mathbf F_{64}/\mathbf F_8$ | 504 permutations, degree 28, nontrivial subdegrees 9,9,9; each adjacency satisfies $A^3+A^2-9A-I=26J$ |
| Formal K3 profile, not geometric realization | $a=b=k=9$, $Z\Delta=20$, $Z^2=376$ | 2744 |
| Genus-three pencil partitions | Positive multiplicities with $\sum m_i=4$, $\sum m_i^2=2n^2$ | $(n;m_i)=(2;2,2)$ |
| Genus-four pencil partitions | $\sum m_i=6$, $\sum m_i^2=2n^2$ | $(3;4,1,1),(3;3,3),(2;2,1,1,1,1)$ |
| Triple-fibre residual norms | $a^3-3a=\pm1$, odd norm factor $3$, companion matrices | $(3a)^3-27(3a)=\pm27$; neither residual polynomial has a root mod 2 |
| Nine-sheet Hurwitz counts | $4r+6s_3+8s_9=36$, positive even $r$ | $(2,2,2),(4,2,1),(6,2,0)$ |
| Theta correction | All 64 characteristics $(\alpha,\beta)$ on a ternary symplectic basis over $\mathbf F_2$, weight $|\alpha|$ | All even sum 48, mixed six sum **14**, active isotropic-plane twelve-even/four-odd sums 16 and 8 |

For the degree-28 action, the script also enumerates commuting permutations **inside the group**, not a putative full symmetric centralizer. In order $2,3,7,9$ the tuples (fixed sheets, permutation index, number of moved-sheet centralizer orbits, size of each) are $(4,12,6,4)$, $(1,18,3,9)$, $(0,24,4,7)$, $(1,24,3,9)$. The geometric finite-map exclusion uses ramification and divisor parity in addition to these counts. The mod-two theta test does not check analytic extension of modular forms; see [the separate mathematical audit](../reviews/viii-additive-ref.md).

The proof-dependency registry and local Markdown targets are checked separately for consistency. Passing those checks is not mathematical verification. No Lean certificate or external expert certification is asserted.
