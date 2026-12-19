# Independent audit: the mixed regular abelian degree-36 exclusion

**Verdict: pass** for the degree-36 result of `viii-regular-ref.md` §§3–6, including the branch labels and the disconnected-pullback estimate. This supersedes the status of the degree-36 pattern in `viii-trace.md` §7: the period support that would have produced the mixed eigenvalues cannot occur on the stated surfaces. This audit does not address the larger-group compression or infer anything for general transitive groups.

## 1. Which action and which period?

Assume the Picard-one cubic-RM K3 hypotheses, a generically finite rational map with regular abelian monodromy subgroup of order 36 and a nonscalar orbital. Write the group as $(A\times P)\rtimes D$ with $D$ the point stabilizer. The odd Fourier and dyadic restrictions force the odd character to have order nine (the only divisor $m$ of nine with $3\mid\varphi(m)$), so $A=C_9$; the 2-primary group is noncyclic, hence $P=\mathbf F_2^2$. The character on $P$ is nonzero. The exponent map $\nu:D\to\operatorname{Aut}(C_9)=C_6$ is onto, with image of the stabilizer of that two-character of index three. Its actual orbit thus has at least three elements, hence precisely three. The kernel of $\nu$ fixes that character and all conjugates, hence the whole plane. Faithfulness on the sheets makes the kernel trivial. The $C_6$-action on the plane is transitive through $C_3$.

Let $Y$ be a minimal smooth projective Galois model and set $J=3A$, $W=Y/J$, $U=Y/A$, $V=Y/(JP)$ and $R=Y/(AP)$, taking smooth projective minimal models when needed. Forms on a smooth quotient model identify with the invariant forms: invariant rational differentials descend by separability, and a downstairs pole remains a pole along a dominating divisor upstairs after resolution, even in a normal factor $dx$ with $x=t^e$ (a pole of order $a\ge1$ retains order $ea-e+1$). The corresponding invariant statement for the transcendental spaces follows from the degree and group-sum identities on the generic open: graph-composition boundary errors over proper subsets of either surface act trivially by divisor orthogonality, and point blowups add only algebraic classes. Thus $D$-fixed one-forms vanish and $D$-fixed two-forms give one period line; the corresponding rank-21 transcendental structure is the pullback of the simple $T_S$. No smooth quotient or étaleness along the boundary was presumed.

Put $p=p_g(W)$, $q=q(W)$, $u=p_g(U)$, $v=p_g(V)$, $s=p_g(R)$ and $k=K_Y^2$. The projector to the $J$-nonfixed part is rational and fixes the period because the odd character has order nine. It fixes the whole pulled-back $T_S$ by simplicity. These are exactly the six primitive $A$-slots, freely permuted by $D$, so in each degree the fixed dimension in their sum equals the dimension of a single slot. This gives

$$p_g(Y)=p+6,\quad q(Y)=q,\quad \dim T_Y\ge126+\dim T_W\ge126+2p.$$

Every character on $W$ nontrivial on both $A/J$ and $P$ has trivial stabilizer in $D$ (intersection of groups of orders three and two). A nonzero such top-form component would give a nonzero invariant by summing its translates in distinct slots, in addition to the primitive invariant. Hence $p=u+v-s$. In particular this equality concerns top forms, not all degree-two tensors.

## 2. Numerical and birational checks

Noether gives $b_2(Y)=10+12(p+6)-8q-k\ge127+2p$, so

$$0\le k\le10p-8q-45,\qquad p\ge5.$$

Here $K_Y$ is nef by minimality and $p_g(Y)>0$. In fact $k>0$. The review's normalizer proof works: if $k=0$ then $Y$ has the canonical genus-one pencil. A fibrewise $J$ would act by translations since the derivative character is constant over the connected smooth base, and conjugation by inversion makes it trivial. This contradicts $p_g(Y)-p=6$. Otherwise $A$ acts faithfully on the base. As $q(Y)=q(W)$, every base form is $J$-invariant, forcing base genus at most one by Hurwitz. The normalizer on the projective line only gives identity or inversion. On a genus-one curve an order-nine automorphism must be a translation, so $J$ acts freely. Then $\chi(\mathcal O_W)=3$ by étale multiplicativity and birational invariance, and $q\le2$ by restriction of forms to a general genus-one fibre. This gives $p\le4$, impossible.

Independently in the requested K3 case, an equivariant genus-one fibration would descend to a rational fibration on $Y/D\sim S$ with general connected fibre of genus at most one, as the quotient of a general smooth fibre by its base stabilizer. On the Picard-one K3 any such moving fibration has base points, since a nonzero moving divisor has positive square. On resolving the base points the adjunction formula for the general fibre gives $2g-2=\sum_i m_i>0$, where $m_i$ are all successive base multiplicities. This is another contradiction. The canonical-pencil proof in the review does not need this alternative.

The remaining inequalities use minimal surfaces with $p_g\ge3$. The review's proof of $K^2\ge2p_g-4$ when $K^2>0$ uses Clifford on the smooth general moving member after resolution, not on a possibly nonreduced canonical divisor. For a pencil, Hodge index and parity exclude $K\cdot L=1$ as stated. If $K^2=0$, movability and Hodge index give a basepoint-free canonical moving system inducing the genus-one pencil, and $K\equiv cF$, $c\ge p_g-1$. These uses of the surface formulas pass.

For a generically finite rational map of degree $a$ from a big canonical minimal surface $Y_1$ to such a minimal surface $Y_2$, resolve by $\mu:\widetilde Y_1\to Y_1$, $f:\widetilde Y_1\to Y_2$. Pushing ramification down gives $K_{Y_1}\equiv\mu_*f^*K_{Y_2}+E$ with $E$ effective; the first summand is nef and its square is at least $aK_{Y_2}^2$ by the negative-definite exceptional part. This gives the claimed direction $K_{Y_1}^2\ge aK_{Y_2}^2$.

For a genus-one pencil downstairs set $L=\mu_* f^*F$. Take the **whole** moving fibre, not just a component. In a general fibre distinct components have distinct moving images, none being exceptional for $\mu$. With $B$ the sum of $2g_i-2$ over the normalizations, adjunction, singularity corrections and nonnegative intersections give

$$K_{Y_1} L+L^2\ge B,\qquad K_{Y_1}L\ge cL^2,\qquad K_{Y_1}^2\ge cK_{Y_1}L\ge B c^2/(c+1)> B(p_g(Y_2)-2)$$

when $B>0$. Thus the argument survives disconnected pullback and indeterminacy. No unbranched general pullback is possible: its genus-one fibres on the resolution have square zero and canonical intersection zero, forcing orthogonality to the big nef pullback of $K_{Y_1}$, impossible by Hodge index.

## 3. Branch counts and common-term correction

Work in the finite field normalization of the smooth target, restricting to a general smooth fibre transverse to the horizontal branch and avoiding the finitely many bad points. Positive meridians label branch components by specific group elements because the deck groups are abelian. A holomorphic normalizer preserves the orientation of a transverse meridian and conjugates its label. It acts on the normalization since its induced map on the minimal target is regular and normalization is functorial. It need not stabilize one particular fibre: canonical-pencil equivariance suffices for every conjugate horizontal component to meet a general fibre. Riemann–Hurwitz summed over the covering components gives a contribution $a(1-1/e)$ per branch point, including when disconnected.

**If $K_W^2>0$:** for $u\ge3$ and $K_U^2>0$, degree nine and Noether give $k\ge18(u-2)$. If $U$ is instead canonically fibred, $W\dashrightarrow U$ must branch horizontally. A horizontal inertia element on $Y\dashrightarrow U$ projecting nontrivially to $A/J$ has order nine; all six unit labels occur by $D$. Thus $B\ge6\cdot8=48$, more than needed. For $u\le2$ the bound is vacuous.

For $v\le2$ or $K_V^2>0$ with $v\ge3$, similarly $k\ge24(v-2)$. Consequently $k\le35k/36-5$, impossible. For elliptic $V$ with $v\ge3$, horizontal branch of $W\dashrightarrow V$ gives all three nonzero $P$-labels. The full $JP$ degree-twelve cover has at least three corresponding labels of order at least two, giving $B\ge18$. Equivalently one can apply the estimate to $W\dashrightarrow V$ with $B\ge6$ and then use $k\ge3K_W^2$. Both yield $k\ge18(v-2)$ without assuming the $Y\dashrightarrow V$ pencil connected.

It is essential to keep $s$ in $p=u+v-s$. On the base $C$ of the canonical pencil of $V$, of genus $b\le q$, the moving line bundle $L$ has $v$ sections and degree at least $v-1$. Its linearization is the canonical one after removing the invariant fixed part and pushing through the connected-fibre map. A trivial $A/J$ action on the base acts by scalars on $L$ and inversion forces these to be trivial, so $s=v$. Otherwise $C\to C'$ is cyclic triple, with $a=b+2-3b'$ ramification points. The invariant direct image is a line bundle $L_0$, with pullback vanishing by at most two per ramification point in a linearized local frame. Consequently

$$s\ge(\deg L-2a)/3+1-b'\ge(v-2b-2+3b')/3\ge(v-2q-2)/3.$$

This yields $k\le25k/27-5-4q/3$, impossible.

**If $K_W^2=0$:** at least two branch points occur above the general elliptic fibre by abelian monodromy, so $4(p-2)<k\le10p-8q-45$. In particular $p>(8q+37)/6>b+5$ for the base genus $b\le q$. The moving bundle is nonspecial since a nonzero residual section would inject its $p$ sections into the $b$ canonical ones. Its degree $p+b-1$ gives $H^1(L(-x_1-\cdots-x_6))=0$ at any six distinct points. If both $A/J$ and $P$ act nontrivially on the base, an active involution and the active order-three group generate a faithful cyclic group of order six. Evaluation on a free orbit yields the regular representation, even with linearized fibres, hence a forbidden mixed character upon decomposition under the whole abelian group. Thus one subgroup acts fibrewise. Its derivative character is trivial by inversion or transitivity on the three nonzero elements (a nontrivial plane character has a distinguished nonzero kernel element). Faithfulness gives free translations on a general smooth fibre. Such translations preserve the individual $J$-labels since they lift to elements commuting with $J$. Both nonzero labels occur by $D$-conjugation and each occurs in multiples of the translating group order, at least three. Hence at least six points, $B\ge12$, and $k>12(p-2)$ contradicts the upper bound.

The proof therefore eliminates degree 36 under regular abelian monodromy and the stated period hypotheses. Nothing in the argument assumes algebraicity of an unspecified Hodge endomorphism or promotes the result to other degrees.

