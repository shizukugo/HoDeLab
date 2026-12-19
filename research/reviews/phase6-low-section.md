# M118–119 · High-equation colon and the geometry of the inherited correction

FiveHodge on [the simultaneous system](../proofs/vi-cayley-colon.md). The rank increment and low-degree exceptions below are separated from the strict positive-slack result.

**The proposed IH–Hilbert descent is valid.** It gives an asymmetric complete-intersection theorem, conditional only on the inherited Hodge classes. There is also an unconditional improvement for Calabi–Yau low sections, except for the maximal cone.

### 1. The inherited class

Let $B\subset\mathbf P^{4+r}$ be defined by the low equations, and let $s\ge1$ be the number of remaining high equations. Then $\dim B=4+s$. Smoothness of $X$ implies $X\cap\operatorname{Sing}B=\varnothing$, hence $\dim\operatorname{Sing}B\le s-1$ by ampleness. The low list is a regular sequence; $B$ is connected, normal and integral.

In unshifted normalization the IC truncations across strata of complex codimension $c\ge5$ retain degrees through $c-1$. Thus
$$
IH^4(B,\mathbf Q)\simeq H^4(B_{\rm reg},\mathbf Q).
$$
Successive general hyperplane restrictions are isomorphisms in degree four until the last restriction, which is injective by IH weak Lefschetz. The final smooth fourfold $T$ avoids the singular locus. These statements follow from the classical [IC construction](https://www.math.ias.edu/~goresky/pdf/IH2.pdf) and [BBD affine Artin vanishing](https://www.numdam.org/item/AST_1982__100__1_0.pdf).

For $\beta\in H^4(B_{\rm reg},\mathbf Q)$ of Hodge type, its restrictions form a flat section on the smooth ordered-hyperplane parameter open. **Algebraicity on very general $T$ suffices.** Countable signed Hilbert tuples supply a dominating component; take a generic multisection, trace, divide by its degree and shrink. Close the resulting relative codimension-two cycle in the full incidence over $B_{\rm reg}$. This incidence is a product of projective bundles over $B_{\rm reg}$. The [projective bundle formula](https://stacks.math.columbia.edu/tag/0ERT) expresses its class with constant term $\gamma\in CH^2(B_{\rm reg})_{\mathbf Q}$; positive parameter-hyperplane terms restrict to zero on $T$. Thus $[\gamma]|_T=\beta|_T$, and injectivity proves $[\gamma]=\beta$. Refined restriction to $X$ is legitimate.

If $\dim\operatorname{Sing}B\le s-2$, no lower HC input is necessary: the shifted constant sheaf of the lci $B$ is perverse, giving $H^j_{\operatorname{Sing}B}(B)=0$ for $j<6$. Thus $H^4(B_{\rm reg})=H^4(B)=\mathbf Q H^2$.

### 2. Full asymmetric bound

Remove linear equations first by passing to their span. Write $R_B=S/(F_{\rm low})$, and
$$
h_B(k)=[z^k]\frac{\prod_{\rm low}(1-z^{d_i})}{(1-z)^{5+r}}.
$$
Use the intrinsic high parameter space $V=\bigoplus_{\rm high}(R_B)_{d_i}$, actual relative reduced tangent $W\subset V$, $c_B=\operatorname{codim}_V W$, and $U=\bigoplus_{\rm high}(R_B)_{d_i-a}$.

Put $d_H=\min_{\rm high}d_i,\ d_0=\min_i d_i,\ M=\sum_i(d_i-1)$. For $2a<d_H$, initially suppose $t=M-5+d_0-a\ge0$. Then the general colon equals the common colon $P_a$, and the marking is supported modulo the inherited image on $X\cap V(P_a)$. If $r_a=h_B(a)-\dim P_a>0$,
$$
c_B\ge r_a+L-1,\qquad
L=1+\max\{0,\min(t,d_H-a,d_0+d_H-4-2a)\}.
$$
Consequently
$$
\boxed{c_B<h_B(a)+L-1}
$$
gives algebraicity whenever the inherited classes are algebraic. A nonzero $g\in(R_B)_a$ cannot vanish identically on $X$, since all added equations have degree $>a$. If $r_a=0$, the common base is empty and the marking is entirely inherited.

The optimal displayed cutoff occurs at $a=\lfloor(d_H-1)/2\rfloor$: the Hilbert increment of the positive-dimensional complete intersection exceeds the possible drop of two in $L$. For fixed low degrees and $s$ equal high degrees tending to infinity the fraction in **intrinsic high parameter space** is asymptotically $1/(s2^{4+s})$, in particular $1/32$ for a single high equation.

### 3. Proof details and singularities

The mixed induction needs only the product subspace $U\,H^0(K-A)$, not all Cayley numerators, where $K=D+\kappa H,\ \kappa=M-5$. Its monomials are precisely the relevant degree-two fiber monomials with at least one high index. All spare factors and the final Taylor tests belong to this subspace. Work in polynomial lifts of the intrinsic spaces, including directions belonging to the low ideal in the tangent.

For a rank-drop incidence the first potentially nonzero moment has a coefficient $\beta_{ij}$ with high $i$, of ordinary degree $q=\kappa+d_i+d_j-2a$. It kills the defining equations and all maximal gradient minors by Cayley pole reduction and cofactor multiplication. The derivative errors retain the high-index factor or the spare $h$ factor. This ideal is basepoint-free in degree $M$. Apply Macaulay nonincrease and the elementary strict-drop argument from degree $\max(q-d_i+a,M-1)$; the resulting rank bound is $L$. The maximal-minor argument of `phase6-general-colon` applies. No EGH comparison is required.

For singular ambient, vary one high equation at a time. The other equations define an integral fivefold $Y'$ with isolated singularities. For nonzero $g|_{Y'}$, the image of
$$
x\longmapsto[F_i(x):g(x)^2\nu_{d_i-2a}(x)]
$$
has isolated singularities: off its vertex the equation is $F_i=z g^2$, smooth over the base intersection. The published [Di Gennaro–Franco, Theorem 3.1](https://www.numdam.org/article/ASENS_2009_4_42_3_517_0.pdf#page=7) generates the moving space by ordinary tangent vanishing cycles, including the dual-defective case. At such a node the high Cayley coordinate is nonzero; the pole-$(r+1)$ numerator can be chosen nonzero there. This excludes nontrivial Picard–Lefschetz changes of the Hodge continuation.

Coordinate meridians give joint invariance. The simultaneous square incidence off its common base is an affine bundle over the corresponding open of a resolution of $B$; global invariant cycles give exactly the inherited-plus-supported description. The converse uses fixed support and fixed ambient restriction. This proves the claimed actual, rather than infinitesimal, colon.

### 4. Small degrees

After removing linears, $t\ge0$ is automatic except the cubic hypersurface and the selected cubic in type $(2,3)$.

- A cubic hypersurface genuinely fails the colon equality: the primitive plane marking has period tangent of codimension one, general multiplier kernel dimension five, but common linear kernel dimension three.
- In type $(2,3)$, the missing test is $y_Qy_C S_1$; Cayley $x$-derivatives recover it from $y_C^2 S_2$ on the span of the quadric gradients. This gives the full result for smooth $Q$. For the quadric cone, the unrecovered coefficient is the vertex direction. Algebraicity here is unconditional anyway since $X$ is smooth Fano, by [Campana](https://www.numdam.org/articles/10.24033/asens.1658) and [Bloch–Srinivas](https://www.jstor.org/stable/2374341).

### 5. Stronger unconditional inherited range

If $\sum_{\rm low}(d_i-1)\le4$, the low fourfold sections are Fano. If the sum is **five**, the inherited HC implication holds unless $B$ is the cone with vertex $\mathbf P^{s-1}$ over a smooth Calabi–Yau fourfold of the low list.

Indeed a general codimension-$(s-1)$ linear section $Y$ is a fivefold with isolated singularities. If it is nonconical it is not covered by lines: a covering line through a fixed singularity forces a cone, while a general free line in the smooth locus would have normal degree $-1$.

Apply M48’s direct secant proof to a resolution of $Y$ and a general fourfold section $T$. The residual equations on the secant line have total bundle rank $\sum(d_i-1)=5$. Over the open of $T$ admitting no such line, the blowup computation gives
$$
\left(\prod_i d_i!\right)[\Gamma]
=\prod_i\prod_{j=1}^{d_i-1}(j h_1+(d_i-j)h_2).
$$
The exceptional powers below five push to zero. Acting on the inherited lift leaves only an ambient term, so its restriction to $T$ is algebraic by proper support and Lefschetz $(1,1)$. Apply §1.

If general fivefold sections are cones, a dominating incidence of section vertices gives a singular component of dimension $s-1$ whose general point $y$ is a vertex on general sections through it. Thus each directional polar $\partial_yF_i$ vanishes on a dense union of those sections in $B$. Translation by $y$ preserves the homogeneous ideal. The resulting linear vertex space has dimension exactly $s-1$, and the transverse fourfold is smooth by the singular-dimension bound.

Finally the cone obstruction is exact: for **any** smooth low fourfold $T$, the cone with vertex $\mathbf P^{s-1}$ has smooth general high cuts projecting finitely onto $T$, of degree $\prod_{\rm high}d_i$. Every primitive rational Hodge class pulls back with relative codimension zero; pushforward recovers that multiple of the original class. Thus the inherited HC premise cannot simply be discarded in general.
