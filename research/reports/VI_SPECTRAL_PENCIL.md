# M99 · Spectral splitting by the actual monodromy of a square pencil

JetCrossRef, using [M89](VI_INTEGRABLE_POLARS.md) for the support argument and [M94](VI_UNPAIRED.md) for the low-degree double covers. Distinguish $e$ (annihilator degree) from the half degree when the former is smaller. The hypothesis $I_e S_{d-e}\subset TB$ here concerns the reduced branch throughout a constant-rank open, not its period tangent scheme.

**The scalar-root hypothesis can be removed entirely for sextic and octic fourfolds.** More generally, under the actual tangent inclusion $I_eS_{d-e}\subset T B$ on a constant-rank moving open, every strict annihilator $2e<d$ integrates to the full linear system, and every balanced annihilator $2e=d$ gives a rational Hodge splitting into linear-support and unpaired-square components. No depth hypothesis is needed. The splitting comes from monodromy of a single pencil, not from an assumption that apolar idempotents preserve rational Hodge structures.

Here is the proof.

### 1. The center and a differential equation

Use M89’s notation, including $\partial_V\lambda=-V\Phi$, $\partial_V\Phi=-V\Psi$. Put $A=S/I$, $G=I_e$, and $\delta=d-2e\ge0$.

There is a canonical identification
$$
E_0=(S_s/I_{s-e}S_e)^*
  \simeq \operatorname{End}_{S,0}(A_{[e,s-e]}).
$$
Indeed $T\in E_0$ determines $B_i$ by
$$
\lambda(B_i U\,R)=T(UR),\qquad
U\in S_i,\quad R\in S_{s-i}.
$$
Both annihilator conditions needed for well-definedness follow from $e\le i,s-i\le s-e$. The maps commute with multiplication and are self-adjoint for the complementary-degree pairings. Conversely an endomorphism determines its functional using $B_e$: exchanging a variable between the degree-$e$ factor and its complement preserves the value by compatibility with $B_{e+1}$. Such exchanges generate all relations between monomial splittings. Every endomorphism is therefore self-adjoint, and applying this to a composition proves commutativity. The representation on $A_e$ is faithful since degree $e$ generates the truncated module.

Fix $0\ne g\in G$, and $h\in S_\delta$. Define
$$
M(U)(R)=\lambda(UR),\qquad
N_h(U)(R)=\Phi(g^2hUR),
\quad U\in S_e,\ R\in S_{s-e}.
$$
Differentiating $g\in I_e$ along the actual velocity $ghU$ gives $N_h=MB_h$, where $B_hU$ is the derivative of $g$ modulo $G$. In particular $g^2h\Phi\in E_0$, so $B_h$ is a well-defined endomorphism on $A_e$, vanishing on representatives in $G$.

Consequently every $p\in G$ has zero Grassmannian derivative along $hg^2$:
$$
\lambda(\dot pR)=\Phi(hg^2pR)=0.
$$
Thus $(\dot F,\dot g)=(hg^2,0)$ is an actual tangent field on the kernel bundle. Its flow is the pencil
$$
F_t=F+t hg^2
$$
with $g$ and indeed the entire space $G$ constant.

Now use the identity $\Phi(g^3hR)=0$, valid on the moving kernel bundle. Differentiate it along $ghU$, lifting $g$ with derivative representing $B_hU$. This gives
$$
\Psi(g^4h^2UR)=3\lambda(B_h^2U\,R).
$$
Along the constant-$g$ pencil we therefore have
$$
M'=-MB,\qquad (MB)'=-3MB^2,\qquad B'=-2B^2 .
$$
Here $A_e$ is fixed along the pencil, and $M$ is injective on it. Hence, without any semisimplicity assumption,
$$
\boxed{M_t=M_0(1+2tB_0)^{-1/2}.}
$$

### 2. The strict case actually has zero obstruction

Suppose $\delta>0$. The commuting operators $B_h$ depend linearly on $h$. If some operator has a nonzero eigenvalue, choose a common eigenvector $0\ne U\in A_e$ with $B_hU=c(h)U$, where $c$ is a nonzero linear functional. Put $\beta(R)=\lambda(UR)\ne0$.

The defining identity gives
$$
\Phi(g^2hUR)=c(h)\beta(R).
$$
Exchange a variable of $h$ with one of $R$. Choosing $H\in S_{\delta-1}$ and $x_j$ with $c(x_jH)\ne0$ yields
$$
c(x_jH)\beta(x_iR')=c(x_iH)\beta(x_jR').
$$
Thus the degree-one contractions of $\beta$ span a line. It is a nonzero evaluation functional, impossible since it annihilates the base-point-free Jacobian ideal. All $B_h$ are nilpotent.

The displayed pencil formula is now polynomial in $t$, and, taking $t=1$, polynomial in the coefficients of $h$, with uniform finite truncation. The whole affine system $F+g^2S_\delta$ is locally Hodge by the flow. Analytic continuation of the polynomial formula shows its marking is monodromy invariant: the middle period functional determines a primitive Hodge vector injectively.

Apply M89 §4 directly to this system. Off $V(g)$ the incidence is an affine bundle; on $V(g)$ the original smooth first derivatives are unchanged. Global invariant cycles and lowest weight yield support modulo ambient on $X\cap V(g)$.

This also proves **full linear propagation**, not just support: the supported cohomology image is constant under all deformations $F+gS_{d-e}$, since the embedded support is fixed. A rational Hodge preimage on a resolution of that support stays Hodge under these maps. Consequently the original marking persists on the full linear system. Differentiating its fixed-$g$ annihilation identity shows $g^2\Phi=0$ outright.

### 3. Balanced case: the spectral projectors are actual rational Hodge summands

Take $h=1$. Write $P_c$ for the generalized spectral projector of $B=B_0$ at $c$. On that block the matrix formula is
$$
(1+2tc)^{-1/2}
\sum_{j=0}^{r-1}
\binom{-1/2}{j}
\left(\frac{2t}{1+2tc}\right)^j(B-c)^jP_c .
$$
For $c\ne0$, continuation around $t_c=-1/(2c)$ negates precisely this block; the zero block is polynomial. In particular $t_c$ must be a singular member, since otherwise smooth monodromy would contradict $M_0P_c\ne0$.

Let $\mathscr T_c$ be the actual monodromy around this point, based at $0$. Then
$$
\alpha_c=\frac{\alpha-\mathscr T_c\alpha}{2}
$$
is a rational primitive Hodge class, and its period map is exactly $M_0P_c$. Set $\alpha_0=\alpha-\sum_{c\ne0}\alpha_c$. The middle-pole pairing is injective on primitive Hodge classes, so the square-root signs really describe the monodromy of these classes, not just a quotient of it.

The zero component is invariant on the original pencil and hence supported modulo ambient on $X\cap V(g)$, by the same global-invariant-cycle argument as above.

For each nonzero component, make the quadratic base change
$$
u^2=1+2ct,\qquad E_c=F-\frac{g^2}{2c}.
$$
The pulled-back marking is invariant on the smooth locus of
$$
E_c+\frac{u^2g^2}{2c}=0.
$$
The total space of this pencil is birational to
$$
W_c:\quad w^2=-E_c(x)
$$
via $w=ug/\sqrt{2c}$. The singularities of $E_c$ are isolated: they are disjoint from $V(g)$ by smoothness of $F$, and any positive-dimensional projective singular locus would meet $V(g)$.

Global invariant cycles now give a rational Hodge lift of $\alpha_c$ to a smooth projective compactification of the pulled-back pencil. This compactification is birational to $W_c$. M94 therefore applies immediately in degrees six and eight: the double cover is klt log Fano, its smooth projective birational models are rationally connected, and their degree-four rational Hodge classes are algebraic by the fivefold argument there. Restriction gives algebraicity of $\alpha_c$.

**This already settles the requested fourfold implication even if $B$ were not semisimple.**

### 4. In fact every nonzero block integrates to the entire graph family

One can recover the stronger geometric splitting and exclude Jordan blocks.

Choose a compactification resolving the rational map of the pulled-back pencil to a projective resolution $\widetilde W_c$, unchanged over the smooth graph fibers under consideration. Push the invariant-cycle Hodge lift forward to a class $\beta\in H^{2n}(\widetilde W_c,\mathbf Q)$. Off $g=0$ this map is an isomorphism, so on each graph fiber the difference between the transported $\alpha_c$ and the restriction of $\beta$ is supported on the fixed scheme $Z=V(F,g)$.

Both restrictions are flat on the smooth $u$-open. The supported image from $H_{2n}(Z)$ has trivial monodromy there, by the fixed embedded family argument. Thus the difference has the same value at $u=1$ and $u=-1$, whereas the continuation of $\alpha_c$ has opposite signs. Subtraction gives
$$
\alpha_c=\frac12(f_1^*\beta-f_{-1}^*\beta),
$$
where $f_{\pm1}$ are the two graph embeddings in $\widetilde W_c$.

This formula persists for all nearby independent graph changes, i.e. on
$$
F+gU+\frac c2U^2
=E_c+\frac{(g+cU)^2}{2c},\qquad U\in S_e .
$$
In particular $g+cU$ is an annihilator of the transported component. Differentiating at zero gives
$$
g^2\Phi_c=c\lambda_c .
$$
Comparing its pencil derivative with the matrix formula yields $BP_c=cP_c$. The supported zero component likewise has $BP_0=0$. Hence $B$ is semisimple.

Applying this to every $g\in G$ shows that the commuting algebra generated by the actual operators $T(g,g)$ is simultaneously diagonalizable. A general $g$ separates its distinct characters (their diagonal quadratic forms are distinct), so all its primitive idempotents give rational Hodge summands by the same monodromy construction. On a general constant-rank open these summands are flat: their period functionals vary continuously, their Hodge preimages vary continuously in a flat trivialization, and those preimages are rational, hence locally constant.

I did not obtain an explicit smooth example where **every** nonzero $g$ fails the scalar test. That existence question is no longer an obstruction to the implication: even such an example necessarily splits by the construction above. The conclusion concerns the algebra generated by the actual second polars, not arbitrary additional idempotents of the entire abstract apolar center.
