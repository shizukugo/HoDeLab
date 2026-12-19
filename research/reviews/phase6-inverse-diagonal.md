# M116 · Independent string audit

FiveFano on [the product obstruction](phase6-ambient-inverse.md).

**Verdict: valid.** The recurrence is $a_{j+2}+6a_{j+1}+9a_j=1$ for $0\le j<r$, with $a_0=a_{r+1}=0$. The proposed formula solves it. To prove nonvanishing uniformly, the middle term in $16a_j$ has absolute value at least $3^j/(j+1)\ge3/2$, whereas the last has absolute value $<1/3$. Hard Lefschetz on $Z^2$ gives uniqueness of $\Gamma$, so verifying the stringwise operator suffices. On $H^i$, $\Gamma^kL^k$ is invertible for $k=m-i$; its inverse is a rational polynomial by Cayley–Hamilton, and composing with $\Gamma^k$ proves $B(Z,L)$. Conversely algebraic Lefschetz decomposition and lowering operators realize the displayed rational coefficients.

**Simplification:** take $T=\Delta_Z\times\{\mathrm{pt}\}$, avoiding the auxiliary smooth divisor entirely. Then $[T]=h\Delta_Z$, and
$$
M^{-1}[T]=A+hB,\qquad HA=0,\quad A+HB=\Delta_Z.
$$
Consequently $H^2B=H\Delta_Z=4\Delta_*L$; take $\Gamma=B/4$. The §4 argument applies unchanged: $T$ is smooth integral for connected $Z$, the conormal rank exceeds its dimension, and the evanescent self-intersection estimate excludes ambient contamination. Extracting $B$ is algebraic by projection along $\mathbf P^1$.

More generally replace $3$ by any integer $s\ge3$, with denominator $(1+s)^2$ and root $-s$. **Do not simplify to $s=2$:** $a_2=0$ on a length-two string. For disconnected $Z$, work componentwise; §4’s one-dimensional support kernel needs integral $T$.
