# IX.32 · Cubic algebraic multiplication on two Picard-one quartic curves

## Theorem and scope

Let $E=\mathbf Q(a)$, $a=2\cos(2\pi/7)$. Each of the signed integral period curves of [IX.32b](ix-quartic-return.md) gives a nonconstant algebraic family of complex K3 surfaces on an open of the original parameter line, with primitive polarization $h^2=4$. For a very general member $X$,
$$\mathrm{NS}(X)=\mathbf Z h,\qquad\dim_{\mathbf Q}T(X)=21,\qquad \mathrm{End}_{\rm HS}T(X)=E.$$
Every element of this field is the action of an algebraic cycle in $\mathrm{CH}^2(X\times X)_{\mathbf Q}$. There is a single relative rational cycle over an open realizing the generator on **all** of $h^\perp$. Consequently the rational Hodge conjecture holds on the very general square. In fact the action extends by specialization over any smooth continuation of the polarized family with the specified flat field, and proves the assertion on the square at every Picard-one point there. We only assert this for the indicated curves, not on a general cubic-multiplication domain.

A concrete second family, in projective coordinates $[X:Y:Z:W]$ and parameter $t=-19683x/128$, is
$$ q^2+2(XZ+YW)q-Z^3W+\tfrac47Y^2W^2+
\tfrac{16}{49}tY^3Z+\frac{XW^3-W^4/8}{t}=0,\quad q=X^2+ZW. $$
[IX.32d](ix-quartic-pencil.md) proves this identification from the actual integral moduli family, not by numerical period matching. In particular it is not an additional premise for algebraicity. See §5.1 there for all excluded values and an expression for the action using integral meridians. The word in meridians specifies the cohomology operator; the cycle comes instead from the construction below. The existential cycle construction is not an explicit polynomial presentation of its support.

## Proof, including the second row

Use [IX.26a](ix-hyper-params.md), [IX.26b](ix-rigid-period.md) and [IX.32b, §§1–2](ix-quartic-return.md). In particular take the **unscaled** trace pairing, the even kernel in the odd unimodular enlargement, and the discriminant-trivial signs. No unproved descent of a moduli point to an integral family is used. On the resulting rational primitive VHS put $a$ equal to coefficient multiplication, so far only a Hodge operation. There is no finite-monodromy constituent even after a finite cover. See also the [independent arithmetic and K3 check](../reviews/ix-quartic-return-ref.md).

For general $s$ take a smooth projective threefold model $Y_s$ of the base change $x=sF(w)$. Use the upper extension of [IX.27](ix-k3-twist.md), with $\delta$ the orbifold Hodge degree, $\alpha$ the two-form fractions, and $b$ the minimum vertical evaluation order divided by fibre multiplicity. In the two rows take respectively

|Row|$F$|$\delta$|$(\alpha_0,\alpha_1,\alpha_\infty)$|upper degree $d$|
|---|---|---|---|---|
|I|$w^4(w-1)$|$3/20$|$(1/4,0,3/5)$|$5(3/20)+1/4=1$|
|II|$w^3(w-1)$|$1/6$|$(1/21,0,11/14)$|$4/6+4/21+1/7=1$|

The unique critical value away from zero and infinity is smooth for general $s$. The reflection over one is symplectic of moving rank three, hence Weyl. Additional walls have trivial monodromy. The points $w=0,\infty$ have $b=0$ in I by [IX.32b, §3](ix-quartic-return.md).

Here is the short argument for II. At zero the primitive period generates the rational primitive order-21 space of rank twelve. Thus $A^3$ fixes the entire algebraic space and preserves a chamber. At infinity, in the notation of [IX.32c, §4](ix-quartic-age.md), the algebraic moving lattice for $B^{-4}$ has rank six with irreducible polynomial $\Phi_7$ and determinant $343$. Indeed the $R(b)$ factor contains the period, the $R(t)$ factor is the moving algebraic part, and the possible half-vector is excluded by $R(t)(1)\not\equiv0\pmod 2$. The trace determinant is $N((d_0/2)^2(4-t^2))=7^3$ for $d_0=-16-24t+30t^2$ (here $t$ denotes the field generator of IX.32c, not the parameter). A root perpendicular to the invariants would generate six independent orbit roots. Their Gram determinant is at most $2^6$ by Hadamard and at least $343$ by the index formula, impossible. A generic invariant point of the real algebraic space therefore lies inside a chamber. Both local powers give order-seven smooth equivariant charts with invariant rank ten in full $H^2$. By [Artebani–Sarti–Taki, Theorem 6.3 and Table 3](https://arxiv.org/pdf/0903.3481) there is a fixed curve in each. This forces $b=0$ on the smooth chart, even if that curve is contracted on the polarized model. The comparison, including the codimension-two upper-frame extension, is in the [independent check, §§2–5](../reviews/ix-quartic-age-ref.md). No classification of the full order-21 generator or smoothing of an $A_6$ chain is a premise here.

Only $w=1$ can contribute, and its $b<1$. A pluriform regular on the generic fibre is a rational multiple from the base of the appropriate power of its generator. Thus $P_n(Y_s)=\max(0,1-n+\lfloor nb\rfloor)=0$ for every $n>0$. The threefolds are uniruled by [Miyaoka, p. 203](https://www.numdam.org/article/CM_1988__68_2_203_0.pdf). This is a geometric proof of coniveau one, not an inference from the Hodge numbers of an isolated summand.

Apply [IX.32a](ix-multiplicative.md) with the prescribed coefficient operator. Its input is an algebraic action on the compact parabolic image in $H^3(Y_s)$; uniruledness supplies it via curves and the divisor theorem. The image has rank four over $E$ in each row. The sums of local ranks minus twice the coefficient rank are respectively $4+7+2+5-14$ and $4+6+4+4-14$; the last term before subtraction counts the reflections. After spreading the threefold correspondence $A_Y$ and normalizing by trace, use $s=x_0/F(z)$ and the compact section $w=z$. Its normal degree is $-1$ in both rows. Hence
$$Z=-{}^t\Gamma\circ\widetilde A_Y\circ\Gamma$$
acts as $a$ on $h^\perp$. The [independent inverse proof](../reviews/ix-multiplicative-ref.md) also proves a version requiring only the projected action. In particular this construction requires neither a standard conjecture for a fourfold nor a relative cycle for the original field action as input.

Closure and refined fibre restriction on a smooth continuation give specialization: the cohomology class is flat and agrees with the specified global section on a dense open. At a Picard-one point the transcendental space still has rational dimension 21; an overfield would be totally real of degree 21, impossible for the real period plane. The cubic action thus exhausts the Hodge endomorphisms. Künneth decomposition, the point and divisor classes and the correspondences just constructed give the square statement.

## Sharp boundary for the primary problem

On the common cover the two degree-two realizations in IX.26b use $2\operatorname{Tr}\Phi$ instead of $\operatorname{Tr}\Phi$. Their determinants differ from the quartics' by the nonsquare $2^{21}$ modulo squares. They are Hodge similar, not Hodge isometric. Neither [Buskin](https://arxiv.org/abs/1510.02852) nor sheet averaging supplies a mixed class. The independent full-monodromy lattice calculation in [IX.32c, §2](ix-quartic-age.md) even forces degree four over the original parameter in both rows. This is not a theorem about every realization after base change. No assertion for an arbitrary principally marked cubic field, a nonnormal field, or the original degree-two Picard-one surface is being made.
