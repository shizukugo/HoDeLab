# Phase IX referee report — quadratic convolution and geometric coniveau

**Verdict: §5 passes, conditional on the one-step lifting theorem.** There are exactly two useful quadratic choices among the two displayed hypergeometric rows: **row II with fixed branch point \(\infty\)** gives a rank-18 level-one summand of \(H^3\), and **row I with fixed branch point \(0\)** gives a rank-24 level-one summand. The opposite choices do not work by the proposed curve method.

For the lattice-orbit cover in the period submission, there is a stronger simplification: at very general convolution parameter, these are the **only rational level-one substructures of the primitive, deck-anti-invariant parabolic cohomology**. Thus a single irregular surface with nonzero primitive, anti-invariant contribution on the smooth open suffices, without separately identifying the three degree-seven systems or computing the sheet-average projector on that contribution.

I do not find a theorem or an explicit geometric construction establishing that nonvanishing. Below I give exact equivalent inputs, an intersection test, and several obstructions to natural geometric trials. The missing assertion is a particular geometric coniveau statement, not an assertion about the existence of the abstract weight-one Hodge structure.

All coefficients are rational unless otherwise indicated.

## 1. Audit of the correspondence argument

Let \(H\) be the rank-21 system in `ix-hyper-params.md`, realized by the self-adjoint algebraic idempotent \(e\) of §4 of `ix-rigid-period.md` on the disconnected family over \(U\). Write
\[
 W=C(H),\qquad j:W_s\hookrightarrow H^3(Y_s),\qquad
 q:H^3(Y_s)\longrightarrow W_s
\]
for the quadratic middle convolution and its inclusion and retraction in the submission. Allow a preliminary quadratic twist of \(H\).

The three complex constituents of \(H\) are absolutely irreducible, distinct and Galois conjugate. None is exceptional for quadratic middle convolution. Their convolutions are again irreducible and distinct: invert middle convolution on the corresponding simple objects. Rational irreducibility follows by Galois transitivity. See [Dettweiler–Sabbah, Propositions 1.2.7–1.2.9](https://arxiv.org/pdf/1209.4185) and [Dettweiler–Reiter, §§1.1–1.2](https://web.math.princeton.edu/~nmk/dettweilerg2.pdf). The latter's category with at least two finite singularities suffices for these constituents.

Suppose that for very general \(s\) there exists a smooth projective curve \(D_s\) and
\[
 Z_s\in CH^2(D_s\times Y_s)_{\mathbf Q},
 \qquad qZ_{s,*}:H^1(D_s)(-1)\longrightarrow W_s
 \quad\text{nonzero}.                                      \tag{1}
\]
Uncountably many parameters suffice.

The countable Hilbert-scheme argument applies to both the curves and their cycles. On a smooth connected stratum the induced morphism of local systems has constant rank. A dominating stratum admitting (1) therefore yields, after shrinking, a finite étale multisection carrying a family with that property.

At a base point take the direct sum \(\beta\) of its branches, not their average. The image of \(q\beta\) is nonzero and stable under the entire downstairs monodromy, hence equals \(W_s\). Orthogonality of \(e\), and compact-support/ordinary duality on the parabolic pairing, imply that \({}^t\beta j\) is injective. No positivity of the entire \(H^3(Y_s)\) cup pairing is necessary.

Put \(L=\bigoplus H^1(D_{s,i})(-1)\). By semisimplicity of polarizable pure Hodge structures choose Hodge maps
\[
 R:W_s\to L,\qquad S:L\to W_s,\qquad
 q\beta R=1,\quad S\,{}^t\beta j=1 .
\]
For any \(a\in E\) the map
\[
 b=R\, C(a)_s\, S
\]
is a Hodge endomorphism of \(L\), and
\[
 q\beta b\,{}^t\beta j=C(a)_s.
\]
Removing the common Tate twist, \(b\) is algebraic by Lefschetz \((1,1)\) on products of curves. Consequently \(\beta b\,{}^t\beta\) is the required codimension-three algebraic correspondence. The Hodge splittings \(R,S\) themselves have not been assumed algebraic.

Finally spread this **prescribed block** and average it downstairs in \(s\), as in §4 of the submission. This second averaging is legitimate because each branch now has the same block.

This proves §5 using its cited inversion theorem. It also explains why averaging the original nonzero curve map instead of taking the direct sum would be unjustified.

## 2. The precise quadratic choices and their Hodge numbers

Denote the original hypergeometric coordinate by \(x\). For fixed branch point \(b\) write
\[
 W_{b,s}=H^1_{\rm par}\bigl(\mathbf P^1_x,
                      H\otimes\varepsilon_{b,s}\bigr),
\]
where \(\varepsilon_{b,s}\) is the sign character ramified at \(b,s\).

For \(b=\infty\) the equation is \(w^2=x-s\). For \(b=0\) one can use \(w^2=x(x-s)\), equivalently convolve \(H\otimes L_{-1}(x)\) in the original coordinate. Alternatively invert the \(x\)-coordinate and the parameter. The possible additional sign twist in the parameter does not change the endomorphism block or the Hodge numbers.

For one rank-seven constituent the parabolic Euler formula is
\[
 \dim H^1_{\rm par}
  = (r-2)7-\sum_z\dim\ker(T_z-1),
\]
where \(r\) counts the punctures being used. Invariants and dual invariants vanish. The local spectra in the submission give:

| Fixed branch \(b\) | Rank per embedding | I: \(h^{3,0},h^{2,1},h^{1,2},h^{0,3}\) | II: same |
|---|---:|---:|---:|
| \(\infty\) | 6 | \(1,8,8,1\) | **\(0,9,9,0\)** |
| \(0\) | 8 | **\(0,12,12,0\)** | \(1,11,11,1\) |
| \(1\) | 12 | \(1,17,17,1\) | \(1,17,17,1\) |
| Regular fixed point | 14 | \(1,20,20,1\) | \(1,20,20,1\) |

The Hodge vectors in this table are for the entire rational summand, not a single embedding.

### 2.1. Reproducible hypergeometric calculation

The quadratic Jordan-block rules in [Dettweiler–Reiter, Proposition 1.2.1](https://web.math.princeton.edu/~nmk/dettweilerg2.pdf) give the following hypergeometric lists, up to simultaneous rotation of both lists, which does not change their Hodge multiplicities.

* For \(b=\infty\), remove \(0\) from \(\alpha\) and \(1/2\) from \(\beta\).
* For \(b=0\), append another \(0\) to \(\alpha\) and another \(1/2\) to \(\beta\).

In the second case the repeated roots have single Jordan blocks of size two; one must **not** treat them as two semisimple eigenlines. At 1 the new monodromy is a transvection. These assertions also follow by inverting the rank-one insertion in [Fedorov, Lemma 3.1](https://arxiv.org/pdf/1505.01704#page=10) for the first case, and using the local Jordan rules for the second.

For sorted full lists, calculate
\[
 \rho(k)=\#\{i:\alpha_i<\beta_k\}-k .
\]
[Fedorov, Theorem 1](https://arxiv.org/pdf/1505.01704#page=4) applies also to the repeated roots here. The distinguished-embedding arrays are:

| | Delete \(0,1/2\) | Append \(0,1/2\) |
|---|---|---|
| I | \((-1,-2,-1,0,1,0)\) | \((1,0,1,1,0,0,1,0)\) |
| II | \((0,-1,-1,0,0,-1)\) | \((2,1,1,1,0,0,0,-1)\) |

At both other embeddings the arrays are respectively
\[
 (-1,-1,-1,0,0,0),\qquad(1,1,1,1,0,0,0,0).
\]
These are obtained simply by deleting the fourth \(\beta\), subtracting one from each of the first three old \(\rho\)'s, or by adding one to the first four old \(\rho\)'s and inserting the duplicate middle entry of grade zero. Real weight-three symmetry fixes the common grading shift on each real summand.

### 2.2. Independent calculation using the highest Hodge line

This also handles other branch placements and is useful for analyzing the finite cover.

For the distinguished embedding let \(\theta_z\in[0,1)\) be the local monodromy exponent on the limiting \(F^2\) line, in the convention \(\exp(2\pi i\theta_z)\). [Fedorov, Theorem 3(a),(b)](https://arxiv.org/pdf/1505.01704#page=7) gives
\[
\begin{array}{c|ccc}
 &\theta_0&\theta_1&\theta_\infty\\ \hline
 {\rm I}&3/4&0&1/10\\
 {\rm II}&1/21&0&11/14.
\end{array}                                                   \tag{2}
\]
Indeed the grade-two \(\alpha\) is \(3/4\) or \(1/21\), and the grade-two \(\beta\) is \(9/10\) or \(3/14\), with monodromy exponent \(-\beta\) at infinity. The reflection's one-dimensional negative eigenspace is of type \((1,1)\), so \(\theta_1=0\).

Use the upper extension \(\mathcal L^-\) of the highest Hodge line, residues in \((-1,0]\). For finite local monodromy,
\[
 H^{3,0}_{\rm par}=H^0(\mathbf P^1,K_{\mathbf P^1}\otimes\mathcal L^-).
                                                               \tag{3}
\]
For instance, kill local monodromy on a finite cover and descend the highest filtered de Rham term. Locally \(x=z^m\), an exponent \(\theta\) gives the invariant generator \(z^{-m\theta}v\) on the punctured base. Multiplying by \(dx\) gives \(m z^{m-1-m\theta}dz\,v\), holomorphic, including when \(\theta=0\). This proves the upper-extension convention, which matters in this calculation.

The original three-puncture parabolic group has dimension \(7-1-6=0\). Thus \(\deg\mathcal L^-\le1\). Its parabolic degree is positive by nonconstancy of the period and the curvature of the Hodge line, so
\[
 \deg\mathcal L^-=1,\qquad
 \lambda=1-\theta_0-\theta_\infty
 =\begin{cases}3/20&{\rm I},\\1/6&{\rm II}.\end{cases}
\]
Alternatively the degree one follows directly from the level-three cases of §2.1 and the following twist formula.

Twisting by \(\varepsilon_{b,s}\) keeps the parabolic degree fixed, adds \(1/2\) at \(s\), and translates \(\theta_b\) by \(1/2\) modulo one. The upper degree becomes
\[
 2-\mathbf1_{\theta_b\ge1/2}.
\]
By (3) the highest Hodge component vanishes exactly when \(\theta_b\ge1/2\). This proves the table.

In fact, if one allows any preliminary quadratic sign twists and still has one moving branch and an odd number \(k\) of distinct fixed branches, the upper degree becomes
\[
 1+\frac{k+1}{2}
    -\#\{b\text{ fixed branch}:\theta_b\ge1/2\}.
\]
In each row just one point satisfies the inequality. Hence level one requires \(k=1\) and that particular point. Extra preliminary sign twists do not give further level-one cases.

For a level-three choice the projected curve input (1) is impossible at very general \(s\): spread and irreducibility would make a quotient of curve \(H^1(-1)\) surject onto a Hodge structure with a nonzero \((3,0)\) part.

## 3. The moving weight-one structures are simple

In the successful cases put \(n=6\) for II and \(n=8\) for I. The connected complex algebraic monodromy of the three convolved constituents is
\[
                    \mathrm{Sp}_n^3.                         \tag{4}
\]

Here is a direct verification, without relying on a classification of hypergeometric monodromy. Each constituent is symplectic by the parabolic cup pairing. It is generated by a local matrix \(A\) at zero and a transvection at 1. The directions of the conjugate transvections under powers of \(A\) span by irreducibility. Connect two directions when their symplectic pairing is nonzero. Distinct connected components span mutually orthogonal nondegenerate spaces, permuted transitively by \(A\). More than one component would force \(\operatorname{tr}A=0\).

In the chosen coordinates the traces, up to an inessential sign, are \(1+\sigma_i(u)\), \(u=t^2-2\). They are nonzero. The graph is connected. The Lie algebra contains the squares \(v^2\) of the transvection directions under \(\mathfrak{sp}(V)\simeq\operatorname{Sym}^2V\). Brackets give \(vw\) for adjacent directions, and successively all pairwise products along paths in the graph. Thus it is \(\mathfrak{sp}_n\).

For the three simultaneous factors a diagonal identification between two simple Lie factors would identify the corresponding projective standard representations, since the type \(C_3,C_4\) automorphisms are inner. In particular their squared traces at zero must agree. The three squares \((1+\sigma_i(u))^2\) are distinct: equality with opposite signs would imply that the remaining root of \(X^3+X^2-2X-1\) is \(1\), which it is not. This proves (4).

It follows that \(W\) remains rationally irreducible after every connected finite étale base change. Its rational connected-monodromy commutant is \(E\). At a very general \(s\),
\[
 \operatorname{End}_{\rm HS}(W_s)=E.
\]
For the last assertion, use the countably many rational endomorphisms on a universal covering, retaining those Hodge everywhere. Their space has a monodromy-stable lattice and a positive definite trace form from the Hodge-metric adjoint on Hodge maps. Its conjugation action is finite, hence centralizes the connected monodromy. Conversely \(C(E)\) consists of Hodge endomorphisms.

In particular a single nonzero projected map at a very general \(s\) is already surjective by Hodge simplicity; one need not take a direct sum of branches for surjectivity in these two cases.

There exists, up to isogeny, a simple abelian variety
\[
 H^1(A_s,\mathbf Q)\simeq W_s(1),\qquad
 \dim A_s=
 \begin{cases}12&{\rm I},\\9&{\rm II}.\end{cases}
\]
This follows from the weight-one Riemann bilinear relations, with a suitable integral lattice. It is not a fixed abelian variety independent of \(s\). No single fixed curve, even with varying algebraic correspondences, can furnish the input for very general \(s\): the requisite nonzero map cannot spread from a constant variation to a system with (4).

## 4. What the finite cover adds — and what can be discarded

Take the connected lattice-orbit cover \(p:B\to U\) in `ix-rigid-period.md`, of degree \(d\), and remove the finitely many extra wall points as there. Write \(P=p_*\mathbf Q\) and let \(\bar B_s\) be the smooth compactification of the double base change defined by the successful quadratic choice. On the smooth base the disconnected K3 family has
\[
 R^2g_*\mathbf Q=(H\otimes P)\oplus P(-1).
\]
This is the projection formula for the given polarized identification upstairs. The sheet-average idempotent is the projection onto \(H\otimes\mathbf Q\mathbf1\), with the appropriate primitive polarization. Its algebraicity uses actual Hodge isometries between sheets, as allowed by [Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852#page=2), not algebraicity of \(E\).

Write \(K_s^-\) for the anti-invariant kernel of restriction to the smooth open in the compactification. Then the anti-invariant part of \(H^3(Y_s)\) has the decomposition
\[
 H^3(Y_s)^-
   =K_s^-\oplus
     H^1(\bar B_s)^-(-1)\oplus
     \mathcal P_s,                                           \tag{5}
\]
where
\[
 \mathcal P_s=H^1_{\rm par}(\mathbf P^1,
                     H\otimes P\otimes\varepsilon_{b,s}).
\]
The second summand is the polarization part. The equality here concerns Hodge structures, with the compact-support splitting of the submitted one-step result. The wall punctures do not change the parabolic group.

The first two summands are of geometric coniveau one. For \(K_s^-\) use support on the removed divisors and weight strictness, or resolutions of these divisors. For the second use the relative polarization (closed up on the smooth compactification) multiplied by pullbacks from the base. Any boundary discrepancy is in the first summand.

### 4.1. Only the diagonal primitive part has rational Hodge level one

The following calculation is useful because it removes a potentially difficult sheet-projection check from the geometric search.

**Claim.** For the orbit cover and the two successful choices,
\[
       (\mathcal P_s)_{\text{largest rational level-one part}}
                       =jW_s
             \qquad\text{at very general }s.                 \tag{6}
\]

Decompose \(P_{\mathbf C}\) into irreducible finite-monodromy representations \(R\). The trivial one occurs once. Each \(H_i\otimes R\) is irreducible: restrict to the finite-index normal kernel of \(R\), where \(H_i\) stays absolutely irreducible, and then use the irreducibility of \(R\) on the multiplicity space. The preliminary sign twist does not change this. Its convolution is nonexceptional and irreducible.

It suffices to exclude a nontrivial \(R\) from a rational level-one subvariation. By coefficient conjugation we can work at the distinguished embedding, and must also consider \(R^\vee=\overline R\). Although one cannot Galois-conjugate Hodge filtrations in general, the three coefficient idempotents here are Hodge, as are all the finite multiplicity-space decompositions. They are decompositions of the indicated geometric coefficient VHS.

In the successful choices the highest-line exponents after twisting are
\[
\begin{array}{c|cccc}
 &0&1&\infty&s\\ \hline
 {\rm I},0 &1/4&0&1/10&1/2\\
 {\rm II},\infty &1/21&0&2/7&1/2.
\end{array}
\]
Their upper degree is one. Suppose \(R\) has rank \(r\) and eigenexponents \(a_{p,j}\in[0,1)\). The highest upper-extension bundle after tensoring by \(R\) has degree
\[
 D(R)=r\lambda+\sum_{p,j}\{\theta_p+a_{p,j}\}.
\]
To check this, pull to a finite cover trivializing \(R\) and the local monodromies, and use the local invariant-frame computation of §2.2. The parabolic degree of the tensor bundle is \(r\lambda\); ordinary upper degree adds its local fractional exponents.

There is no \(R\)-monodromy at \(s\). Riemann–Roch and the rank-\(r\) version of (3) give
\[
 h^{3,0}(R)\ge D(R)-r
       =\sum_{p=0,1,\infty}\sum_j
           \left(a_{p,j}-\mathbf1_{a_{p,j}\ge1-\theta_p}\right).
\]
Pair with the dual representation. Because all three fixed exponents are strictly below \(1/2\), a nonzero \(a\) and \(1-a\) contribute exactly
\(\mathbf1_{\theta_p<a<1-\theta_p}\).
Consequently
\[
 h^{3,0}(R)+h^{3,0}(R^\vee)
 \ \ge\
 \sum_{p=0,1,\infty}
          \#\{j:\theta_p<a_{p,j}<1-\theta_p\}.               \tag{7}
\]
Zero on the left forces \(R_1=1\), as \(\theta_1=0\). The irreducible finite representation \(R\) is therefore a character, since only two punctures remain.

For II its order divides \(\gcd(21,28)=7\). Every nontrivial such character fails (7) at zero because \(1/7>1/21\).

For I the permutation representation of the lattice-orbit cover satisfies \(P_\infty^{35}=1\): in the original system \(B^{35}=-I\), which fixes every lattice. Hence the character has order dividing \(\gcd(84,35)=7\). Every nontrivial one fails (7) at infinity because \(1/7>1/10\).

This excludes all nontrivial \(R\). A rational level-one sub-Hodge structure at a very general point has a rational Hodge projector which, after parallel transport, stays Hodge on the universal cover, by the countable Hodge-locus argument. The sum of its monodromy translates is still level one and monodromy-stable. Projecting to the irreducible complex systems above and using (7) proves (6).

The orbit-cover specification in I matters for this proof: a further level cover may distinguish the scalar \(-I\). The estimate alone then leaves order-14 characters with exponents \(\pm1/14\). The original sheet-average test still works on any cover. One can use the orbit cover for (6).

### 4.2. The entire threefold is not level one

In particular, it is incorrect to infer \(h^{3,0}(Y_s)=0\) from the desired \(W_s\). A direct lower bound on even its anti-invariant part is
\[
 h^{3,0}(Y_s)^-\ \ge\
       g(\bar B)-1+\left\lceil d(\lambda+1/2)\right\rceil . \tag{8}
\]
Indeed compute the parabolic group upstairs on \(\bar B\). The highest line has parabolic degree \(d\lambda\), and at the \(d\) points over a general moving \(s\) there is exponent \(1/2\). The other upper-extension corrections are nonnegative. Apply Riemann–Roch as in (3). This is positive already for \(d\ge3\); the lattice-orbit cover in the submission is much larger. The exact claimed minimum index is not needed for this argument.

Nor are these models uniruled. The connected double cover of \(\bar B\) has
\[
 g(\bar B_s)=2g(\bar B)-1+(d+r_b)/2,
\]
where \(r_b\) counts points of odd ramification index over the fixed branch. In particular \(g(\bar B_s)\ge1\) for \(d\ge3\). Every rational curve maps constantly to this base, and the general K3 fibre is not uniruled. The sufficient uniruledness criterion in §5 is correct but unavailable here.

## 5. Exact geometric inputs for the cubic return

For the successful choices on the orbit cover there are equivalent formulations of the missing input at very general \(s\):

1. A \(Z_s\) as in (1).
2. A smooth projective surface \(S_s\) with a morphism \(i:S_s\to Y_s\), generically finite onto a divisor, such that
   \[
           q\,i_*H^1(S_s)(-1)\ne0.
   \]
3. One such surface for which the anti-invariant Gysin image has nonzero **primitive restriction on the smooth open**. By (6), no additional sheet-average check is necessary.
4. \(jW_s\subset N^1H^3(Y_s,\mathbf Q)\).
5. The algebraic intermediate Jacobian \(J_a^3(Y_s)\) has a factor isogenous to \(A_s\) whose inclusion has nonzero projected map to \(W_s(1)\).
6. The algebraicity of one particular nonzero Hodge tensor in \(H^1(D_s)\otimes jW_s\), where \(D_s\) is a sufficiently ample smooth complete-intersection curve in \(A_s\), corresponding to a split surjection \(H^1(D_s)\to W_s(1)\) and the indicated inclusion into \(H^3(Y_s)(1)\).

Here the geometric coniveau and curve descriptions agree rationally by resolution of supports and the description of deepest odd coniveau by curves; see [Achter–Casalaina-Martin–Vial, Proposition 1.1 and Lemma 1.3](https://arxiv.org/pdf/1611.07471#page=5), and [Voisin, Proposition 1.3](https://arxiv.org/html/2010.05275v3#S1.Thmtheo3).

For clarity, a curve correspondence produces classes supported on the image of its surface support in \(Y_s\). Conversely the Hodge weight relevant to \(H^3(Y_s)\) in divisor support comes from the \(H^1\)'s of resolutions of divisor components. Their \(H^1\)'s are quotients of curve \(H^1\)'s by actual divisor correspondences: restrict to an ample curve, split on Jacobians, and apply Lefschetz \((1,1)\). No unproved standard conjecture is necessary.

To justify the passage from nonzero projection to containment in item 4, close the relative algebraic \(e\)-correspondence over the twisted smooth open in the fibre product of the threefolds over the root curve. Its action on the parabolic restriction is \(C(e)\). Apply it to a spanning supply of curve classes. The results differ from the prescribed classes in \(jW_s\) only by the restriction kernel \(K_s^-\), already of geometric coniveau one. Algebraic correspondences from curves preserve this coniveau, and subtracting these boundary classes gives the containment. The equivalence in item 6 now follows by splitting a curve surjection onto the supported part and using algebraicity of Hodge maps between curve \(H^1\)'s.

In particular, if \(k_s=\dim K_s^-\), the anti-invariant algebraic intermediate Jacobian has dimension exactly one of
\[
  \frac{k_s}{2}+g(\bar B_s)-g(\bar B),
  \qquad
  \frac{k_s}{2}+g(\bar B_s)-g(\bar B)+\dim A_s.              \tag{9}
\]
The second value is precisely the desired alternative. The Hodge-theoretic level-one part has the second dimension irrespective of geometric coniveau.

### 5.1. An algebraic block projector is available in degree three

Although the lifting theorem does not require this, it is useful for an intersection-based trial.

The anti-invariant boundary space \(K_s^-\) is nondegenerate for the cup pairing because the parabolic splitting is orthogonal. Choose an algebraic map \(F\) from a sum of curve \(H^1(-1)\)'s onto \(K_s^-\) using the support argument. Then \({}^tF F\) has kernel exactly \(\ker F\). A generalized inverse on its image exists in pure Hodge structures and is algebraic by Lefschetz \((1,1)\) on products of curves. Thus \(F({}^tF F)^\dagger{}^tF\) is an algebraic orthogonal projector onto \(K_s^-\) on \(H^3\).

Subtract this from the deck-minus projector to obtain \(P_{\rm par}\). Sandwich the just-described closure \(\bar e\) by \(P_{\rm par}\). The resulting algebraic correspondence
\[
                  P_W=P_{\rm par}\bar e P_{\rm par}
\]
induces \(jq\) on \(H^3\). This is only an assertion about the action on that degree.

For a candidate curve correspondence \(\beta\), the test
\[
             {}^t\beta P_W\beta\ne0\quad\text{on }H^1(D_s) \tag{10}
\]
is equivalent to (1). Indeed the \(W\)-pairing is a polarization up to the uniform sign convention: the primitive K3 coefficient pairing polarizes parabolic cohomology. Equivalently \(jW_s\) is primitive in the threefold, as the ambient \(H^1\) comes from the base and the restriction of an ample divisor to a very general K3 fibre is a multiple of \(h\). Thus the Hodge-metric adjoint gives a definite Gram test up to sign. The trace in (10) is nonzero precisely in the desired case and is an intersection number of a correspondence on \(D_s\times D_s\) after inserting the usual algebraic degree-one projector of the curve.

This proves that a numerical geometric certificate would suffice; it does not furnish the candidate \(\beta\).

### 5.2. Returning to the K3 square

Choose \(a=t=\zeta_7+\zeta_7^{-1}\), or any nonscalar element of \(E\). The §1 argument produces the algebraic block \(C(a)\). Apply the assumed one-step formula to get the normalized sandwich
\[
             Z=-\tfrac14\,{}^t\Gamma\,\widetilde A\,\Gamma
\]
with the required primitive diagonal block. Untwist the initial sign if present. On a chosen sheet \(c\) over the original parameter, take
\[
                       d\,(eZe)_{cc}.                       \tag{11}
\]
The factor \(d\) is necessary: inclusion of the diagonal copy and averaging back gives \(1/d\) on the indicated diagonal sheet block before normalization. Formula (11) acts on \(h_c^\perp\) by \(\alpha_c a\alpha_c^{-1}\), exactly as required.

A nonscalar element generates the cubic extension. Products and rational linear combinations of the correspondences therefore realize \(E\) on the primitive part. At a Picard-one point the remaining degree-four Hodge classes of the square are the evident algebraic ones by Künneth and the polarization. This proves the square HC for the corresponding family members, conditional on the geometric input. It does not spread that conclusion to the entire five-dimensional cubic RM locus merely from these two period curves.

## 6. Geometric trials and necessary obstructions

### 6.1. A precise topological intersection test

There is a simple detector for a proposed family of curves or irregular surface, avoiding any computation of a period matrix for \(A_s\).

Near the reflection point \(1\), choose a circle \(\ell\) in the \(x\)-sphere enclosing \(1,s\) and separating them from \(0,\infty\). Avoid other omitted points. The coefficient monodromy about \(\ell\) is \(-C\); its invariant space is the rank-three rational negative eigenspace of the original reflection. For any nonzero \(v\) in this space the Mayer–Vietoris connecting map gives a nonzero class
\[
                     \eta_v\in W_s.
\]
Indeed the inside has no invariants because of the moving scalar \(-1\); outside, a common invariant for the signed monodromies at \(0,\infty\) would give a common eigenline for \(A,B\), contrary to original irreducibility. The connecting class is represented by a compactly supported radial cutoff derivative times the parallel section \(v\) on an annulus. Thus it is parabolic.

On \(\pi^{-1}(\ell)\subset Y_s\), the section determined by the sheet identifications \(\alpha_c(v)\) and the opposite deck signs lifts to a unique degree-two class \(\kappa_v\), since the fibres have \(H^1=0\) and the base is a circle. Its oriented hypersurface Gysin is \(j\eta_v\), up to the harmless deck normalization.

A loop \(\gamma\) of a family of algebraic one-cycles sweeps a three-cycle \(Z_*\gamma\). A positive certificate is the single intersection
\[
  \left\langle\kappa_v,\,
        (Z_*\gamma)\mathbin{\cap}\pi^{-1}(\ell)\right\rangle\ne0.
                                                               \tag{12}
\]
For a surface one instead pushes forward a three-cycle on its resolution. At a very general \(s\), because \(W_s\) is Hodge simple, any nonzero projected map has injective transpose; thus for every nonzero \(v\) some such test cycle exists if the candidate works.

The special limiting reflections offer algebraic classes against which to evaluate the intersection: after killing the order-two monodromy at \(1\), the negative eigenspace is of type \((1,1)\) on the limiting K3. But an algebraic limiting class alone does not construct a family sweeping the required three-cycle.

### 6.2. Necessary relative irregularity and degree

Let \(S\) be a resolution of an irreducible horizontal divisor mapping to \(Y_s\). Let \(S\to B'\) be its Stein fibration over \(\bar B_s\), and \(F\) its general connected fibre. Base \(H^1(B')\) gives zero after primitive projection: generically its fibrewise Gysin \(H^0(F)\to H^2(X_x)\) is a divisor class, hence a multiple of \(h\) on the Picard-one fibre.

Therefore a successful surface must satisfy
\[
 \dim\bigl(\operatorname{Alb}(S)/\text{base factor}\bigr)
      =q(S)-g(B')\ \ge\ \dim A_s.                            \tag{13}
\]
More intrinsically the relative fixed part of \(\operatorname{Jac}(F)\) must have \(A_s\) as an isogeny factor. The kernel of restriction of \(H^1(S)\) to a general fibre is exactly the pullback of \(H^1(B')\), by the fixed-part theorem or Leray. Hodge simplicity from §3 then proves (13).

For the actual normalization of an irreducible divisor the fibre is the normalization of a curve of class \(mh\) on the general K3. Adjunction gives \(g(F)\le m^2+1\). Consequently a successful divisor has
\[
 m\ge3\quad({\rm II}),\qquad m\ge4\quad({\rm I}).
\]
In particular the obvious \(|h|\) and \(|2h|\) constructions cannot work.

If this fibration is nonisotrivial one has the additional bound
\[
 q(S)-g(B')\le(5g(F)+1)/6
\]
of Xiao; see the introduction to [Favale–Naranjo–Pirola](https://arxiv.org/pdf/1703.07173#page=1). Thus \(g(F)\ge11\) for II and \(g(F)\ge15\) for I. The row-II degree-three trial must be isotrivial in the \(x\)-direction. In the smooth plane-sextic case the stronger bound \(q_f\le7\) follows from their Theorem 1.1.

### 6.3. Natural failures and remaining positive possibilities

* **Smooth ample horizontal surfaces fail.** Weak Lefschetz gives \(H^1(S)=H^1(Y_s)\), which comes from \(\bar B_s\). Its Gysin is a base class times a divisor, killed by the primitive projection.

* **Vertical components fail.** Singular-fibre contributions belong to the restriction kernel; smooth K3 fibres have no \(H^1\).

* **A fixed surface upstairs before twisting fails, even if irregular.** Resolve its horizontal fibration over the original base and take its quadratic pullback. At a general moving \(s\) the original family is smooth there. In the anti-invariant \(H^1\) of the pullback the potential relative fixed part is
  \[
     H^0\bigl(U-\{s\},R^1r_*\mathbf Q\otimes\varepsilon_{b,s}\bigr)=0
  \]
  because the moving puncture acts by \(-1\). The remaining \(H^1\) is from the Stein base, already excluded. Restriction of proper \(H^1\) to the smooth open is injective. The same argument applies to a varying proposed quotient surface whenever its resolved fibration is smooth across \(x=s\). Thus a successful surface cannot be manufactured by merely pulling back a fixed relative curve family. The interaction with the moving branch must be genuine.

* **The degree-two K3 involution gives a useful additional filter.** On the ample double-plane locus its invariant \(H^2\) is exactly \(\mathbf Qh\), by the quotient \(\mathbf P^2\). A proposal using only pulled-back plane classes or the ramification curve has no primitive contribution. For an invariant relative curve one needs its anti-invariant Prym part. The ramification curve itself is fixed pointwise and fails even though its genus is ten.

* **The smallest invariant trial for II is tightly constrained.** The smooth inverse image of a plane cubic is a double cover of an elliptic curve branched at 18 points: genus ten, Prym dimension nine. To work, its entire Prym would have to be isogenous to the fixed \(A_s\) as \(x\) varies. A fixed isogeny class gives only countably many polarized isomorphism classes, so the Prym moduli map would be constant. [Ikeda's global Prym–Torelli theorem, Theorem 1.2](https://arxiv.org/pdf/1812.07837#page=2) then forces the double covers themselves to be isotrivial. This agrees with the independent Xiao obstruction. It leaves an isotrivial, genuinely branch-dependent construction to be tested by (12), not a general moving plane cubic.

* **A concrete search that would suffice** is an irreducible family of horizontal one-cycles on \(Y_s\) whose parameter curve has a nonconstant Abel–Jacobi map after subtracting the base and boundary parts in (5). Equivalently find an irregular horizontal surface satisfying (13) with nonzero open, double-anti-invariant Gysin. By (6) this would automatically recover the desired diagonal copy. There is no requirement to produce an \(E\)-equivariant surface or to calculate all three embedding projectors. Nontrivial projected Abel–Jacobi variation is the essential extra geometric condition.

These obstructions concern these particular attempts; they are not an obstruction to the generalized Hodge conjecture.

## 7. What remains unknown

There are three different assertions here:

* The summand \(W_s\) has Hodge level one. **Proved** for the two successful choices.
* The weight-one realization \(A_s\) exists, with RM by \(E\), and \(W_s\) can be cut on \(H^3\) by an algebraic block projector. **Proved** above.
* Its embedding in \(H^3(Y_s)\) is supported on divisors, or equivalently induced from a curve by an algebraic correspondence. **Not provided by those facts.**

In particular the existence of an abstract \(A_s\) and the algebraicity of its \(E\)-endomorphisms do not supply a correspondence between \(A_s\) and \(Y_s\). The known algebraic intermediate Jacobian construction identifies \(H^1(J_a^3)\) with the **geometric** coniveau part, not automatically the maximal level-one Hodge substructure; compare [Achter–Casalaina-Martin–Vial, Introduction and Proposition 1.1](https://arxiv.org/pdf/1611.07471). Ordinary rational HC for a threefold controls its even-degree Hodge classes, not this degree-three support question. The tensor of item 6 lives on a fourfold.

Thus the strongest unconditional reduction I obtain from these submissions is a single nonvanishing test (12), equivalently the second alternative in (9). It is a smaller geometric target than coniveau one of the full threefold, which is actually impossible here by (8). I found no established result proving the required nonvanishing for either of these specific K3-fibred threefolds. Claiming the cubic return without it, or without an independent algebraic block, would assume the missing special case of GHC.
