# M103-D · Vertical differentiation on the multiplier incidence

LinearLower, reviewing §§1–4 of [the prolongation test](../reports/VI_TABLEAU.md). The extra incidence argument starts with a moving subbundle of the **annihilator**, not arbitrary degree-$e$ forms. For the latter distinction see M105.

**M103 §§1–4 pass.** I obtain a stronger criterion using the actual reduced multiplier incidence. It requires neither a bound on $b=\dim P$, absence of rank-one tableau elements, nor tangency of all multipliers of any given $g$.

## 1. New multiplier-locus theorem

Use the manuscript’s notation $G\subset I_e$, $m=\dim G$, $N=(GS_e+W)/W$, $r=\dim N$. Define
$$
D_F=\{[u]\in\mathbf P(S_e):\ker(G\xrightarrow{\,g\mapsto gu\,}N)\ne0\}.
$$

On the smooth general open of the actual marked branch it suffices that
$$
\boxed{\operatorname{codim}D_F<L.}
$$
Then M100 applies to a nonzero root. In particular the purely numerical condition
$$
\boxed{r\le m+L-2}
$$
suffices, by the maximal-minor height bound (if $r<m$, every multiplier works).

This gives effective excess through $m+5$ for sextics and $m+10$ for octics, **without any tableau-dimension condition**. It is complementary to §2’s $r<2L$ bound.

### Proof

Take a reduced dominating component of the incidence of $(F,u,g)$ with $gu\in W$, projecting onto a multiplier component of codimension $<L$. Work on its nonzero affine cones at general smooth submersion points. Set
$$
T_j(g)(R)=\mathcal L_{n+1+j}(g^{2j+1}R),
 \qquad R\in S_{s-e}.
$$
Induct that these vanish identically on the incidence; $T_0=0$.

For every vertical tangent $(v,\eta)=(\dot u,\dot g)$ at fixed $F$, differentiation gives
$$
gv+u\eta\in W,\qquad
 \mathcal L_{n+j}(g^{2j-2}\eta R)=0. \tag{1}
$$

At the same point define degree-$s$ functionals
$$
C=\mathcal L_{n+1+j}(g^{2j}\,\cdot),\qquad
 C_\eta=\mathcal L_{n+1+j}(g^{2j-1}\eta\,\cdot).
$$
Both belong to $E$.

For $C$, differentiate the lower identity with numerator $g^{2j}R'$, $R'\in S_K$, along a lift of any $w\in W$. For $C_\eta$, differentiate the lower identity with numerator $g^{2j-1}\eta R'$, keeping this particular $\eta$ fixed. The derivative of $g$ now costs one factor, but precisely (1) kills the resulting $g^{2j-2}\dot g\,\eta R'$ term.

Consequently
$$
\begin{aligned}
 T_j(g)(vR')
 &=C(gvR')\\
 &=-C(u\eta R')\\
 &=-C_\eta(guR')=0.
\end{aligned}
$$
The $v$'s span the affine tangent of the multiplier locus, of codimension $<L$. Since $T_j(g)=gC$ is Jacobian-annihilated, its degree-$e$ catalecticant rank floor forces zero. This closes the induction.

The key is **vertical differentiation of the preceding identity before horizontal differentiation**. Neither $gv$ nor $u\eta$ need individually be actual tangents.

More generally the rank inequality can be replaced by
$$
(J_F,T_u\widehat D_F)_{s-e}=S_{s-e}
$$
at the general multiplier point.

## 2. Stronger fourfold conclusion

If (A) fails on $G$, the projective image of these successful roots must have positive dimension. Otherwise it would be a single fixed projective root $g$, and $D_F\subset\mathbf P(V_g)$ would imply $\operatorname{codim}V_g<L$, forcing (A) for $g$.

On a positive-dimensional irreducible projective root variety, repeat M101’s local uniformization of the rational sign summands. For each fixed summand its graph coefficient is a homogeneous quadratic $C_i(g,g)$, by evaluating its mixed period against one numerator with nonzero middle period. The graph identities extend polynomially from the general root open to the whole root variety.

Every such quadratic has a projective zero there. Choosing a possibly different root for each summand gives its full linear multiplier family, hence fixed-divisor support and algebraicity in **every even degree on fourfolds**.

In particular for $m\ge2$, the slightly stricter numerical condition
$$
r\le m+L-3
$$
gives all-degree fourfold algebraicity without excluding (A): if its common kernel has dimension at least two use M101, and if it has dimension one apply the new criterion to a complementary moving subbundle.

## 3. Further strengthening of §3

For fixed general $g$, write $f_p(u)=[pu]\in N$. Define
$$
U_0=\ker f_g,\qquad
 U_{i+1}=f_g^{-1}\left(\sum_{p\in G} f_p(U_i)\right).
$$
These form an increasing chain. The §3 quotient dimension is $\operatorname{codim}U_1$.

In fact **$\operatorname{codim}U_2<L$ suffices**. A first nonzero mixed $T_j$ belongs to $P^{(2j)}$. Its diagonal evaluation kills $U_{2j}S_K$: exchange $gu$ modulo $W$ with a sum $p v$, $v\in U_{i-1}$, consuming one $g$ factor at each step. The last remaining $g$ kills the $U_0$ term. Thus its rank is at most $\operatorname{codim}U_{2j}$.

This supplies another finite test: if the chain eventually has codimension below $L$, only the moments before that threshold need checking, even when $P$ contains rank-one maps.

## 4. Audit notes

- **§1:** Correct homogeneous degrees, mixed polarization, and one-vector radical induction. For the latter use the lower numerator $g^{2j-1}pR'$; its two differentiated factor types are both covered by the inductive hypothesis.
- **§2:** Correct packed rank $L=\binom{n+e}{e}-(n+1)$, injectivity argument, and dimension of the product locus. The higher bound $2j(m-1)+1$ follows identically.
- **§3:** Correct exchange; the iterated version above strengthens it.
- **§4:** The dual module, rank-one obstruction, general relation selection, expected-height Eagon–Northcott argument and Cramer annihilation all work. Treat $b=0$ separately as immediate.
