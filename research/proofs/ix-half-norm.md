# IX.106c · A cubic CM half-norm by the Eisenstein middle exterior cube

All cohomology is rational Betti cohomology over the complex numbers. Splittings below are by rational algebraic cycles on cohomology; no Chow-idempotence assertion is needed.

**Result.** Let \(E=\mathbf Q(\zeta_n)^+\), \(n=7\) or \(9\), with the ordered norm bidisk and actual K3 realizations of [IX.72](ix-ruling-support.md). Let the axes of a member \(S\) have labels \(Ek,Ek'\), for **any two distinct imaginary quadratic fields**. Orient each field by the active holomorphic line, including the dual convention for the right axis. Put \(A=k\otimes_{\mathbf Q}k'=kk'\), \(V_k=H^1(C_k)\) for a CM elliptic curve with the indicated marking, and similarly for \(k'\). There are inverse algebraic identifications
\[
  \bigwedge_A^3 T(S)\ \simeq\ V_k\otimes V_{k'}(-2)
\]
and also with the **symmetric** copy obtained by symmetrizing the three distinct \(E\)-places with both signs fixed. More precisely all of
\[
 \operatorname{Hom}_{\rm HS}\big(T(S)^{\otimes3},V_k\otimes V_{k'}(-2)\big)
\]
(rational dimension 24) is induced by \(\mathrm{CH}^4(S^3\times C_k\times C_{k'})_{\mathbf Q}\). This includes the requested ordered \((++)\) contraction in the scalar extension of the rational cycle span. The input to the construction is a **single** relative exterior cube of each weight-one piece, not a square of a cycle.

**Mixed consequence (§5).** Ordinary rational HC holds for any finite product, with repetitions, of K3 members of the two cubic rows together, at arbitrary periods, and CM elliptic curves. No independence of the centres of the two rows is required. The proof does not supply the analogous quintic half-norm.

## 1. The two-curve coordinates and the actual weight-one labels

Write \(K=\mathbf Q(\sqrt{-3})\), \(F=EK\), \(H=H^1(C_K)\) with positive (holomorphic) \(+\)-embedding, and \(\bar H\) for the inverse marking. The two inputs from the project are the actual two-curve chart [surface return, §§2–4, 6](ix-ruling-adjoint.md) and [M115, §§1–3](research/proofs/vi-third-wedge.md), with the [pencil](research/reviews/phase6-quartic-pencil.md) and [transfer](research/reviews/phase6-cube-transfer.md) arguments. The particular datum needed from M115 is checked below. Neither a general CM theorem nor a general assertion on Weil classes is used.

Recall the chart gives primitive, inversion-positive pieces \(P_s\subset H^1(v^6=x^n+s x^{-n}-(1+s))\), of rank two over \(F\). Write \(i\) for an embedding of \(E\), with \(i=1\) active, and \(\sigma=\pm\) for the deck \(K\)-embedding. Away from the active place both lines at \(\sigma=+\) are holomorphic, both at \(-\) antiholomorphic. At the active place each binary space is mixed. There is a rational algebraic map
\[
 I:M\longrightarrow P_s\otimes_F\overline{P_t}\subset P_s\otimes P_t
\]
whose projections
\[
 I_{i,\sigma}:M_i\xrightarrow{\sim} P_{s,i,\sigma}\otimes P_{t,i,-\sigma}                       \tag{1}
\]
are isomorphisms at **both** choices of \(\sigma\), respecting both ordered matrix factors. This uses the rotation before the inversion projector in the chart. It holds for the full marked \(M\), even when the actual transcendental part is smaller. For transfer out of the chart one uses rational norm-one approximation in each coordinate, Witt extension and [Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852#page=2). The inverses of (1) are in the scalar extension of the rational algebraic correspondence space: the rational map \(M\otimes_E F\to P_s\otimes_F\overline{P_t}\), \(v\otimes a\mapsto a I(v)\), is algebraic on two copies of \(M\), and bijective. Use the middle-degree cup transpose and invert the invertible transpose-composite by its characteristic polynomial. The two-copy and target pairings are nondegenerate (primitive surface pieces); projection to the indicated embeddings gives the inverses.

For the left label, the embedded quadratic extension \(Ek\subset B\) acts on the first curve piece by the quaternion identifications of the chart. This is a Hodge action: at the active place its two eigendirections are the period direction and its conjugate, and the inactive spaces are pure. Conjugation exchanges the two deck spaces and reverses the quadratic label; since each active space has just one holomorphic line, its holomorphic eigenlabel is the same at both deck choices. The same holds on the right, reversing its marking if necessary. All such weight-one maps, extended by the curve projectors, are algebraic by Lefschetz \((1,1)\). On \(M\) one can transport the actions through the rational doubled map and its inverse. In particular \(M\) is a line over the field \(Ekk'\) of degree twelve: each joint eigenspace in (1) has dimension one. A nonzero rational \((1,1)\) vector would generate this line over the field, impossibly. Thus \(T(S)=M\).

Write \(P(k)\) for the first piece. Set \(D_k=K\otimes_{\mathbf Q} k\), **including** \(K\times K\) if \(k=K\). The piece is free of rank one over \(E\otimes D_k\), by the eigenline calculation. In the notation \(P_{i,\sigma,a}(k)\) for its lines with \(a=\pm\) the \(k\)-label, their circle exponents (holomorphic is \(+1\)) are
\[
                   f_{i,\sigma,a}=\begin{cases}a&i=1,\\ \sigma&i\ne1.\end{cases}              \tag{2}
\]
The second piece has exactly the same description with \(k'\). A K3 line \(T_i^{a,b}\) maps isomorphically by (1) to \(P_{i,\sigma,a}(k)P_{i,-\sigma,b}(k')\), where juxtaposition means ordered tensor product. In particular the \(K\)- and \(k\)-labels in (2) are not to be identified when \(k=K\).

## 2. Why the middle-cube theorem applies without a discriminant exception

Here is the precise geometric input. For a polarizable effective weight-one \(K\)-space \(P\) of signature \((5,1)\) admitting a compatible Hermitian polarization \(h\) with
\[
                     -\det h\in N_{K/\mathbf Q}K^\times,                                  \tag{3}
\]
the weight-one space
\[
              W_3(P)=\left(\bigwedge_K^3P\otimes_K\bar H^{\otimes_K2}\right)(2)              \tag{4}
\]
is split by actual correspondences to and from degree one of curves. This is not asserted here for every polarization datum.

For clarity, [M115](research/proofs/vi-third-wedge.md) supplies the geometric step on the eight-point curve \(v^6=p^2q\), with disjoint square-free quartics. Its five-curve quotient uses the elliptics \(z^6=s^5(s-1)^4\) and \(y^2=x^3+1\). With \(P_4,Q_4\) the products of the two sets of four evaluation planes on \(\mathrm{Sym}^3\mathbf P^1\), the carrier is \(Y^2=X^3+P_4^2 Q_4s^5(s-1)^4\). For \(X=cP_4s^2(s-1)\), \(a=c^3\), \(u=as/(s-1)\), \(v_0=Y/(P_4s^2(s-1))\), one obtains \(w^2=u(u-a)(uP_4+Q_4)\) with \(w=(u-a)^2v_0/a\). The [pencil calculation](research/reviews/phase6-quartic-pencil.md) uses the lowest filtered extension ([Popa, Example 2.9](https://arxiv.org/html/1605.08093v2#SS2.E9)): finite nonzero poles of the residue numerators are excluded by the log blowup frame; the line periods at zero and infinity then force a polynomial vanishing at zero of degree at most zero. It is the **open image** of the fixed-parameter fourth cohomology that is Tate. The [transfer argument](research/reviews/phase6-cube-transfer.md) uses rational connectedness of the double-solid fibrations ([Graber–Harris–Starr, Cor. 1.3](https://arxiv.org/pdf/math/0109220#page=3)), algebraicity on uniruled fourfolds and diagonal decomposition ([Arapura, Lemmas 1–2](https://arxiv.org/html/math/0502257v2#Thmlemma1)). Relative Hilbert multisections give the actual surface cylinders; the remaining vertical classes are localized before the quotient pullback. This gives coniveau two in degree five, hence a surjection from curve \(H^1(-2)\)'s after projecting. The polarized transpose and polynomial inverse split it, since the all-degree-one summand on five curves is primitive. These are the specific geometric results used, not an inference from the Hodge types of (4).

The curve datum has determinant class \(-1\). One integral check, as in [VII packing review, §4](research/reviews/vii-packing.md), is to take the nontrivial \(\mu_3\)-part of the degree-six cover. At every inert rational prime, including 2, it is a self-dual summand for cup by the order-three projector. The Eisenstein trace duality has unit different there. The involution-positive part over \(\mathbf Q\) is pullback from the cubic quotient, of genus six by the eight branch points. Its form is twice cup, changing the Hermitian determinant by \(2^6\); the latter cup lattice is itself self-dual at inert primes. Thus the orthogonal involution-negative (primitive sixth-root) part also has even determinant valuation at all inert primes; no integral involution projector at 2 was presumed. The signature fixes the sign, and positive rationals with these even valuations are norms since the Eisenstein ring is principal and \(3=N(\sqrt{-3})\). Compare the independent twisted-interval computation in [VII powers review, §3](research/reviews/vii-powers.md).

The products of \(dx/v\) with \(p(x)x^j dx/v^5\), \(0\le j\le4\), span the simple-pole quadratic differentials on the marked line, so the good configurations have open period image in the five-ball. By Hermitian classification ([Shimura, p. 739](https://ems.press/content/serial-article-files/26038?nt=1), [Landherr as stated in Charles–Schnell, Thm. 70](https://arxiv.org/html/1101.3647v1#Thmthm70)) and rational unitary density by the Cayley transform, every period of (3) is \(K\)-Hodge isometric to a point of this open. Weight-one identifications in either direction are algebraic. This explains precisely the transport used in (4).

**Repolarizing the particular piece.** An elementary calculation works simultaneously for the field and split cases. Write \(D_k=K\otimes R\) where \(R=D_k^{c\otimes c}\) is real quadratic étale, with basis \(1,\theta\), \(\theta^2=d>0\), \(\operatorname{Tr}\theta=0\) (take \(d=1\), \(\theta=(1,-1)\) if split). Put \(U=E\otimes R\), and let \(\gamma\) generate the cyclic cubic action on \(U/R\). At the positive deck embedding exactly **one** of the six real labels in (2) is negative. Choose the sign of \(\theta\) to be negative on the triple containing it. There exists \(b\in U^\times\) such that
\[
                     \lambda=\theta\, b/\gamma(b)
\]
is negative at just that label. Indeed on each three-cycle the needed correction has product of signs \(+1\), so it is a quotient of a sign vector by its cyclic shift; realize the signs by weak approximation. The trace-Hermitian form \(h(x,y)=\operatorname{Tr}_{K\otimes U/K}(\lambda x\bar y)\) in a free module basis polarizes the same Hodge structure, taking the alternating trace with the appropriate imaginary scalar. In the tensor basis its determinant is
\[
       (\operatorname{disc}E)^2(4d)^3 N_{U/\mathbf Q}(\lambda)
       =(\operatorname{disc}E)^2(4d)^3(-d)^3
       =-\big(8\operatorname{disc}(E)d^3\big)^2 .                                          \tag{5}
\]
Thus (3) holds for **every** \(k\). This is a change of polarization on weight one for the purpose of finding cycles, not a change of K3 cup form or a postulated K3 similarity.

## 3. Extracting a single half-norm on the curve

Put
\[
 N_k=\bigwedge_{D_k}^3P(k),\qquad W_k=(N_k\otimes_K\bar H^{\otimes_K2})(2)\subset W_3(P(k)).
\]
The first is a \(D_k\)-line, the second is a \(D_k\)-line of weight one. Equal embedding projectors use the separability idempotent of the indicated étale algebra (trace-dual bases), and commute with alternation here. Ordinary tensor alternation in degree-one slots uses unsigned geometric permutations. All these projectors are algebraic. On the \((\sigma,a)\)-component the three distinct \(i\)'s occur once apiece. Their exponents sum to \(a+2\sigma\), and the two \(\bar H\)'s subtract \(2\sigma\). Consequently
\[
                       W_k\simeq K\otimes_{\mathbf Q}V_k                              \tag{6}
\]
with the first factor of type \((0,0)\). This is a rational \(D_k\)-linear Hodge isomorphism: any module basis identification works, since the types agree at **every** embedding, including the split algebra.

Crucially (6) and its inverse are **algebraic**. In a degree-one splitting \(j,r\) of (4) with \(rj=1\), conjugate the equal-\(D_k\) projector to degree one by \(j p r\). Its image splits there by rational abelian homomorphisms. The comparison to (6) is now a map between degree-one spaces and is algebraic in both directions by the isogeny equivalence, or by Lefschetz \((1,1)\) on curves. Composing gives the asserted maps on the original slots. Tensoring back with \(H^{\otimes_K2}\), using the perfect elliptic pairing \(\bar H\otimes_K H\simeq K(-1)\) and its coevaluation, gives inverse algebraic maps
\[
                    N_k\ \longleftrightarrow\ V_k\otimes_{\mathbf Q}H^{\otimes_K2}.          \tag{7}
\]
In particular for any ordering of the three places, the alternating projection followed by (7) maps \(\bigotimes_i P_{i,\sigma,a}(k)\) nontrivially onto \((V_k)_a H_\sigma H_\sigma\). Distinctness of the three input lines makes the alternating projection nonzero. The reverse inclusion followed by projection to that order is also nonzero. No claim about all Hodge classes on a product of two unrelated abelian sixfolds enters this step.

## 4. The cycle on the K3 cube

Apply \(I^{\otimes3}\), group left and right curve slots separately, and project to \(N_k\otimes N_{k'}\). Apply the two maps (7). Pair the two resulting \(H\)'s on the left against the two on the right, one by one by ordinary elliptic cup. Allow multiplication by \(z\in K\) on the first left elliptic slot before pairing. Including the original K3 projectors and final degree-one projectors gives a rational cycle
\[
  \Phi_z\in\mathrm{CH}^4(S^3\times C_k\times C_{k'})_{\mathbf Q},\qquad
  T^{\otimes3}\longrightarrow V_k\otimes V_{k'}(-2).                                     \tag{8}
\]
The codimension is \(6-2=4\). All arrows in this prescription are pullbacks, projections, the cycle splittings just specified, or contractions with actual diagonals.

On \(\bigotimes_{i=1}^3 T_i^{a,b}\), (1) has a nonzero projection at each deck choice. The two determinant projections retain the constant choices \((\sigma,-\sigma)\) on the three copies. Each survives (7), and each of the two final elliptic pairings is perfect on the indicated opposite lines. Thus the coefficient on \((V_k)_a(V_{k'})_b\) is
\[
                              c_+ z_+ + c_- z_-,\qquad c_+c_-\ne0 .
\]
In particular \(z=1,\sqrt{-3}\) cannot both fail. This test avoids assuming that the two deck projections add rather than cancel. Equivalently one can first argue with each deck projector separately in the extended rational cycle span. The same computation works for auxiliary full marked pieces \(M(k,k)\) with the **same** field on both axes, retaining any chosen pair of signs. This last use needs only (1), not a rank-twelve actual transcendental lattice.

Here is the descent and normalization. Select different \(E\)-embeddings in the three slots by the product of the three complements of equal-embedding projectors. Select equal \(k\)-labels throughout and equal \(k'\)-labels throughout, then symmetrize the K3 slots. These commuting combined operations give an algebraic rational projector of rank four onto a space \(D\). The grouped alternators in (8) contribute **two** permutation signs, so (8) is symmetric, and a choice of \(z\) nonzero at \((++)\) gives a nonzero \(A\)-linear map from \(D\) to the target. Both are lines over the field \(A\), so it is an isomorphism. Its inverse is algebraic by transposition on the two middle-degree pieces and polynomial inversion: the source and target have nondegenerate product cup by the primitive signs. To get the actual exterior placement \(\bigwedge_A^3T\), first select the three cyclic orders \(i_2=i_1\gamma, i_3=i_2\gamma\) by the correspondingly twisted equal-\(E\) projectors. They have the same permutation sign; ordinary symmetrization then maps the exterior placement isomorphically to \(D\). Direct symmetrization without this intermediate selector would give zero. Again one has the inverse by transpose and inversion.

More explicitly, in a rational Hodge map a nonzero matrix entry from \(\bigotimes_{j=1}^3 T_{i_j}^{a_j,b_j}\) to \((V_k)_a(V_{k'})_b(-2)\) must preserve type at all simultaneous scalar conjugates. The cubic field and the two distinct quadratic fields are jointly disjoint, so moving the active place and independently flipping the two signs gives
\[
          \sum_{j:i_j=i}a_j=a,\qquad \sum_{j:i_j=i}b_j=b\qquad(\text{each }i).
\]
Hence all three places occur once and the signs are constant. This leaves \(6\cdot4=24\) entries. Each isolated entry is in the scalar extension of the rational cycle span by (8) and the individual field projectors. These selectors are linear combinations of rational algebraic correspondences over a splitting field, not individual rational cycles. Equality of the resulting spaces descends by faithful scalar extension. This proves the assertion about **every** rational Hodge contraction, not just existence of one unnormalized morphism.

## 5. Application to the two cubic rows with tied centres

The following explains how to use (8) even when the three occurrences of a CM label come from three *different* K3 members and other slots are non-CM. Allow any finite list of projective K3s with a marked norm-space summand of either cubic row and divisorial orthogonal complement. Equivalently the proof also works given an isometric embedding of the actual transcendental structure into such a space with its period in the bidisk: transfer the embedded period to the chart and use Witt and Buskin on the full second cohomologies. We use full chart pieces, not just generic transcendental lattices. Units, points and divisor summands being algebraic, only tensors of marked pieces and degree-one elliptic factors need treatment.

### The binary slots that have to pair

Take the joint Hodge group of all the chart curve pieces and the CM elliptic factors. It is connected reductive, commutes with the field actions and preserves the polarizations ([Moonen–Zarhin, §§1.2–1.3](https://arxiv.org/html/math/9901113#S1)). For a piece \(P\) the derived image lies in \(\operatorname{Res}_{E/\mathbf Q}\mathrm{SL}_1(B)\) by the trace-Hermitian description. Either it is trivial, or it projects onto every complex \(\mathfrak{sl}_2\) factor: a nonzero semisimple projection is full and the places are conjugate. In the latter case the joint derived Lie algebra links factors only diagonally, since one simple ideal must map isomorphically onto each simple projection. A link between two different places in one row, or across the rows, can be conjugated to link an active and a definite place (the two cyclic cubics are disjoint). This is impossible: the graph between the two projected factors would descend over \(\mathbf R\), identifying \(\mathfrak{sl}_2(\mathbf R)\) and \(\mathfrak{su}(2)\). A link at the same place between pieces of one row gives an \(F\)-linear Hodge isomorphism. Indeed the binary standards are equivalent for the linked ideal, and the centre acts by identical scalars since the two \(F\)-determinants agree on the Hodge circle, hence on its rational group. The nonzero intertwiner at one \(F\)-place gives a nonzero rational \(F\)-linear intertwiner by base change of the Hom equations. Its rank is two by the irreducible projections. These isomorphisms are divisor operations.

For a torus piece there is a CM quadratic extension \(L/E\) in the quaternion algebra commuting with the group. Indeed the trace-free part of the infinitesimal Hodge circle gives a nonzero real invariant in the trace-zero quaternion space (the special unitary Lie algebra). Invariants commute with scalar extension, so choose a nonzero rational invariant \(x\). Its reduced norm is positive at all places: at compact places by division and at the active place because it is a nonzero traceless matrix commuting with the nontrivial compact rotation. Then \(L=E[x]\) has the required property. The piece is a line over \(F\otimes_E L\), and the analogue of (2) uses the two embeddings of \(L\) above each \(i\), oriented by the active holomorphic one. Two pieces of the same marked \(L\) are Hodge isomorphic by any module basis identification with these orientations. These maps are again algebraic on degree one.

Apply (1) to the K3 slots and decompose into ordered embedding assignments. In a nonzero component of a rational Hodge tensor, the derived invariants in the non-torus half-slots are spanned by alternating pairings of equivalent binary standards at the same place. This is the binary invariant theorem, or use the Catalan count of noncrossing pairings as in [IX.72a §7](../reviews/ix-ruling-audit.md). The remaining half-slots are CM eigenlines. At every inactive place the scalar deck contributions sum to zero, because each original K3 slot has opposite deck labels. At an active place all the paired non-torus contributions have exponent zero, also for same-deck pairs. Thus the only exponents left are the active CM signs and the elliptic signs. This calculation is necessary at every scalar conjugate: the projected assignments come from a rational Hodge tensor by field projectors, and their conjugates are projections of that same tensor.

### The simultaneous sign equations

Embed each \(L\) into a finite Galois splitting field \(N\) by its active holomorphic embedding, identifying the active \(E\) with its inclusion. Write \(G=\operatorname{Gal}(N/\mathbf Q)\), \(J_E=\operatorname{Gal}(N/E)\), \(J_0=\operatorname{Gal}(N/E_7 E_9)\); include both cubics in \(N\). Each \(L/E\) has a quadratic character \(\psi_L\) of \(J_E\). Fix a representative \(r_i\) for the embedding \(i\) of \(E\); temporarily label the prolongations to \(L\) by \(r_i\) and its opposite. Under scalar conjugation by \(g^{-1}\) the contribution of the net signed count at this label is zero unless \(g\in r_iJ_E\), and then it is the signed count times \(\psi_L(r_i^{-1}g)\).

On each fixed coset \(gJ_0\) these are constant coefficients times quadratic characters of \(J_0\). Restriction from either \(J_E\) distinguishes its quadratic characters since \([J_E:J_0]=3\). If characters from different rows restrict equally, their common kernel on \(J_0\) is normal in both \(J_E\)'s and hence in \(G\). The resulting degree-18 field over \(\mathbf Q\) is quadratic over \(E_7E_9\), with central kernel of order two. Its unique Sylow 3-subgroup (the count divides 2 and is 1 modulo 3) gives the complementary quadratic field \(k\); thus the Galois group is \(C_2\times C_3^2\). The quadratic extension over each \(E\) in question is necessarily \(Ek\), and \(k\) is imaginary. Agreement with an elliptic character likewise forces \(L=Ek\) by the odd-index restriction. Distinct elliptic quadratic characters remain distinct on \(J_0\).

By character independence, all signed counts for other \(L\)'s are therefore zero at every place. For \(Ek\) now use the fixed \(k\)-orientation across the three places, not the temporary \(r_i\)-orientation. For each \(k\) the equation is
\[
          n_{7,i,k}+n_{9,j,k}+e_k=0\qquad\text{for every }(i,j),
\]
where \(e_k\) is the original net elliptic count. The places vary independently. Thus \(n_{n,i,k}=t_{n,k}\) is constant in \(i\), and \(t_{7,k}+t_{9,k}+e_k=0\). In particular no multiplicative independence of a collection of quadratic characters has been assumed.

### Balanced diagrams are algebraic within one row

Suppose all CM signed counts vanish at each place of one row. Pair opposite weights of the same \(L\) there. Include also the binary pairings above. A pair with opposite deck signs is supplied by the curve diagonal and the weight-one identifications, with the indicated eigenprojections. Among the remaining pairs the numbers with deck \(++\) and \(--\) are equal at each place since each K3 slot contributes one of each. Couple these pairs. If their representatives are \(P,Q\), take an auxiliary chart member with those two pieces. By (1) and the determinant form on its **full** \(M_i\),
\[
      (I_{i,+}\otimes I_{i,+})(q_{M,i}^{-1})
\]
is a nonzero multiple of the product of the two alternating bivectors on \(P_{i,+}\) and \(Q_{i,-}\). Indeed the polar of a binary tensor determinant is the product of alternating pairings. The inverse cup tensor is the projected K3 diagonal. Projecting a bivector onto either order of opposite CM lines is nonzero. This works at jumps and also if the representatives coincide. Pairwise products now supply the balanced diagrams.

For use of arbitrary auxiliary ordered pairs, each individual piece can be placed on **either** side of one open product chart up to \(F\)-linear Hodge isomorphism. Identify its \(B\otimes_E F=M_2(F)\) module with the marked one on the desired side. At the active place the two deck standards are paired by an invariant alternating form after identification, so their holomorphic lines coincide in standard coordinates by isotropy. The line is nonreal since its conjugate is opposite. The real split quaternion units act transitively on nonreal lines (allow negative determinant); rational units are dense by linear approximation. Thus some rational unit takes the line into the desired open disk. This gives a weight-one Hodge isomorphism because the inactive types are fixed. Carry any CM action along by conjugation. The choices for the two sides are independent. This justifies the auxiliary chart use without assuming that the two parameter disks intersect.

### Removing the imbalance by actual K3 cubes

At any one place the total number of half-slots is even, and non-torus slots and cancelled pairs use even counts. Hence \(\sum_k |t_{n,k}|\) is even in each row. Form a list of \(|t_{n,k}|\) copies of label \(k\) with sign opposite to \(t_{n,k}\), and pair the list arbitrarily. For each pair \((k,a),(k',b)\) append three copies of one auxiliary full marked \(M(k,k')\), using the lines of signs \((a,b)\) at the three distinct places. Equal fields in a pair are allowed. This enlarged diagram is balanced at **every** place; it is algebraic by the preceding paragraph, returning the half-slots to their K3s via (1). Apply (8) to each auxiliary triple, selecting a nonzero component as in §4. What remains, besides the original K3 diagram, is a tensor of elliptic lines with net counts \(-t_{7,k}-t_{9,k}=e_k\). Contract opposite elliptic pairs and insert any required opposite pairs by the elliptic diagonal, using isogenies for identical fields. This gives exactly the original elliptic word, nontrivially. All these operations took place in the scalar extension of rational cycle spaces, so the spanning assertion descends to rational cohomology. This proves the mixed consequence.

## Comparisons and limits

* [rStation 71 v1, Thm. A](https://rstation.ai/problems/hodge_conjecture/papers/71/v1) and [73 v1, Thms. B–C and §8](https://rstation.ai/problems/hodge_conjecture/papers/73/v1) discuss the eight-point middle cube and its determinant condition. The proof here uses the project's quartic-pencil construction for that input, not their computational certificates. [rStation 164 v1, §§11.1, 11.6](https://rstation.ai/problems/hodge_conjecture/papers/164/v1) already uses repolarization for a quartic-field determinant of relative rank three and a common degree-twelve CM source. Formula (5) is a direct cyclic-cubic sign calculation. The two sides of (8) can involve different degree-twelve fields; there is no assumption that all pieces lie in one such field.
* [rStation 165 v1, Thms. A–C, §§5–7](https://rstation.ai/problems/hodge_conjecture/papers/165/v1) develops the within-row pairings and imposes centre independence across rows. Section 5 above uses its pairing idea, with the full chart diagonal at jumps, and addresses the tied cubic characters via (8). [rStation 204, §1](https://rstation.ai/problems/hodge_conjecture/papers/204) discusses related rank-one sharing for generalized Kummer products. These are preprint comparisons, not black-box mixed-product theorems or priority claims.
* [Floccari, Thm. 5.11](https://arxiv.org/html/2501.02315v2#S5.Thmtheorem11) requires an isometric embedding in a seven-dimensional ambient form. No application to this rank-twelve K3 is made. In degree five over \(E_{11}\) the curve piece instead has \(K\)-signature \((9,1)\); the required middle exterior **fifth** power is not covered by (4).
