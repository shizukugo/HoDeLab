# VII.10 referee report — integral transfer, saturation and sharp bound

**Verdict.** The stated divisibility is valid under the intended two conditions $E^{4,0}=E^{0,4}=0$ **and** $(A,E)\ne0$. Spell these out separately: “no extreme types pairing nontrivially with” could be read as imposing a condition only on the pairing of the extreme types, which is automatic and would wrongly admit $E=L_{\mathbf Q}$. VII.9 §1 correctly gives the two alternatives: after identification by $A$, Zarhin gives diagonal $\mathrm{SO}_{21}$, the three summands are absolutely irreducible and inequivalent, and the isotropic period square excludes the traceless symmetric summand. The projector and the factor $54$ for the undivided $J$ in VII.10 are correct. But the constant can be made **sharp**:

$$\boxed{a^2\mid 6D_E.}$$

In fact, for the denominator $n$ used in VII.10, one has **$a^2=126n^2$ exactly**. Below §1 is a short proof of the improved divisibility independent of the more detailed saturation in §2. §3 gives an optional exact determinant in the larger-image case.

## 1. Short improvement

Write $M=\Lambda_f$, $N=\Lambda_g$, $L=M\otimes N$. Both lattices are even of absolute determinant two. The unique nonzero class of $M^\vee/M$ or $N^\vee/N$ has self-pairing $1/2$ modulo $\mathbf Z$ by nonsingularity. Thus a vector of the dual with integral norm already lies in the lattice.

* $D_E=21s^2$ for some positive **even** integer $s$. Indeed in either rational space the line has Gram $21$, and the skew term, when present, has Gram twice the exterior-square Gram under $x\wedge y\mapsto x\otimes y-y\otimes x$. Its determinant is $2^{210}\cdot2^{20}=2^{230}$. Change of rational basis multiplies determinants by a square; integrality and squarefreeness of 21 give $s\in\mathbf Z$. Also $E\cap L$ is even of odd rank (1 or 211), so its Gram modulo two is alternating and singular.
* The manuscript's adjugate calculation gives $n^2\mid19D_E$ correctly: in the skew-plus-line case multiply the displayed projected pairing by 42; in the line case by 21. Since $19\cdot21$ is squarefree, **$n\mid s$**. In particular $d=\operatorname{lcm}(2,n)$ divides $s$.
* More precisely, $dA$ generates $(\mathbf Q A)\cap L$. The matrix $B=((Ax_i,y_j))$ has determinant $\pm2$ by isometry. If $cA\in L^\vee$ for rational $c$, then $2c^{21}\in\mathbf Z$, forcing $c\in\mathbf Z$ and hence $n\mid c$. Now $nAM\subset N^\vee$ and its norms are integral, so $nAM\subset N$; likewise $nA^{-1}N\subset M$. The latter gives $nAM^\vee\subset N^\vee$. For the nontrivial dual coset of $M$, the image norm is integral exactly when $n$ is even. Thus $d$ is the least positive multiplier for $dAM^\vee\subset N$, equivalently $dA\in M\otimes N$. In particular $D_{\rm line}=21d^2\mid D_E$.
* **$J/3$ is an integral correspondence.** Put $q=q_f\times q_g$. The morphism $(qp,m):W\to S_f\times S_g\times X$ is generically of degree three onto its image: at fixed general $S_f,S_g$ points there are three choices each of $u,v$, and $m$ fixes their ratio, leaving exactly the simultaneous cube-root action. The pushforward of $[W]$ is three times the integral image cycle. Call its reduced image correspondence $K$. Thus $J=3K$ and $K$ multiplies the pairing by $54/9=6$. The factor $54$ itself follows from $m^*m_*=6$ on the simultaneous-invariant, nontrivial residual-character term and $\deg q=9$, as in the manuscript. No integral claim about a divided quotient projector is needed.

Consequently $K(dA)$ is a nonzero integral multiple of $a$, proving $a^2\mid 6\cdot21d^2\mid6D_E$. Even without calculating the exact return lattice, $K(nA)$ is integral by the first paragraph of §2, giving $a^2\mid126n^2$.

## 2. The actual saturated character-three lattice

Let $P=H^4(X,\mathbf Z)^{r=-1}$, already primitive, and put

$$L'=M^\vee\otimes N+M\otimes N^\vee\subset L^\vee.$$

Then $K(L')\subset P$. Indeed every $x\in M^\vee$ lifts under orthogonal projection to an integral class $\tilde x\in H^2(S_f,\mathbf Z)$ by primitivity and unimodularity. For $y\in N$, $K(\tilde x\otimes y)=K(x\otimes y)$ because $K(h_f\otimes y)=0$ by the simultaneous deck action. The other slot works identically. Smith bases for the two index-two extensions give $[L':L]=2^{21+21-1}=2^{41}$ (the common half-entry counts once, not twice). Hence

$$|\det K(L')|=6^{441}2^{42}/2^{82}=2^{401}3^{441}.$$

Here is an independent integral computation proving equality $K(L')=P$. Write $H=H^4(X,\mathbf Z)$, torsion-free unimodular by Lefschetz and duality. Work locally at the indicated prime. For a cyclic group $G$ of order $p$ acting isometrically on a unimodular local lattice $U$, if $U^G=(\sum_{g\in G}g)U$, then $U^G=p(U^G)^\vee$: rational averaging projects $U$ onto the dual of the primitive fixed lattice. Thus its determinant has valuation $\operatorname{rk} U^G$. Primitive orthogonal complements in a unimodular lattice have the same determinant valuation.

For both $G=\langle r^2\rangle$ and $G=\langle\tau=r^3\rangle$ the fixed set is $B=C_f\sqcup C_g$. High-degree Borel cohomology of $X$ equals that of $B$ by restriction: use an invariant tubular neighborhood and Mayer–Vietoris, since the complement and overlap away from $B$ have free action and finite-dimensional quotients. Use the ordinary spectral sequence $H^i(G,H^j(X,\mathbf Z_{(p)}))\Rightarrow H^{i+j}_G(X,\mathbf Z_{(p)})$.

* **At 3**, take $G=\langle r^2\rangle$ and the $\tau$-negative projector, integral here. Only row $j=4$ remains, and the high-degree abutment is zero since $\tau$ fixes $B$ pointwise and commutes with $G$. Thus positive even group cohomology of $U=H_{(3)}^{\tau=-1}$ vanishes by cyclic periodicity. This is precisely fixed lattice modulo norm image. The lattice $U$ is unimodular and $U^G=P_{(3)}$ has rank 441. This yields valuation 441.
* **At 2**, take $G=\langle\tau\rangle$. Outside row 4 the only rows are $0,2,6,8$, each trivial rank one. Their generators lift equivariantly: $1$, the hyperplane class, the Gysin class of a joining line $\ell$ from a point of $C_f$ to one of $C_g$, and a fixed point. The line is $\tau$-stable, lies in $X$ and has degree one. Their products with base classes account for all terms on those rows, so there are no outgoing differentials from them. For differentials from row 4 to rows 2 or 0, restrict to $\ell$: this kills the source and is an isomorphism on both target rows, which survive on $\ell$ by parity. Thus there are no such differentials either. In large even total degree the abutment has order $2^4$ from $H^0(B)$ and $H^2(B)$, and the four outer rows already supply this order. Therefore positive even group cohomology of $H_{(2)}$ vanishes, i.e. $H_{(2)}^\tau=(1+\tau)H_{(2)}$. Apply the commuting integral projector $(1+r^2+r^4)/3$. Its image $U=H_{(2)}^{r^2=1}$ is unimodular. Its $\tau$-fixed part has rank $400+1=401$ including the ambient line and equals the norm image. The orthogonal complement in $U$ is $P_{(2)}$, giving valuation 401.
* At all other primes the sign idempotent is integral and self-adjoint, so $P$ is unimodular there.

This proves the claimed equality by determinant comparison. As $nA\in M^\vee\otimes N\subset L'$ and no smaller positive rational multiple can belong even to $L^\vee$, we get

$$a=\pm K(nA),\qquad a^2=6\cdot21n^2,\qquad J(4nA)=\pm12a.$$

In particular $a^2/D_{\rm line}$ is $6$ for even $n$ and $3/2$ for odd $n$. Even denominators really occur. Choose a hyperbolic plane in $M$ and scale its isotropic basis by $t,t^{-1}$, identity on its perpendicular, with $t=m/(m+1)\to1$. Then $n=m(m+1)$; use the local period charts of VII.8 and a very general first period to meet VII.9's Picard and endomorphism hypotheses. Such a plane exists already in $3U$ of the K3 lattice: a $\mathrm{GL}_3(\mathbf Z)$ change of the isotropic basis and its contragredient first put the covector part of $h$ in one coordinate, then put the remaining two vector coordinates in just one of them, leaving a whole copy of $U$ perpendicular to $h$. Even if the additional VII.8 rank opens are desired, right-multiply a fixed rational isometry inside that open by the same scalings with $m=2^k$: on the inversely scaled basis vector some fixed nonzero pairing acquires arbitrarily negative 2-adic valuation. The perturbations stay in the real open. Thus the factor 6 cannot be decreased.

## 3. Optional: exact cost of a 211-dimensional image

Identify the second space by $A^{-1}$ and set $N'=A^{-1}N$ in $V=M_{\mathbf Q}$. Use simultaneous Smith bases $M=\bigoplus\mathbf Z e_i$, $N'=\bigoplus u_i\mathbf Z e_i$, $u_i>0$ rational with $u_{i+1}/u_i\in\mathbf Z$ and $\prod u_i=1$. Put $R=\prod_{j=1}^{21}u_j^{j-1}$. Then in the larger case

$$\boxed{D_E=21\cdot2^{232}R^2,\qquad n^{20}\mid R.}$$

Indeed the skew lattice inside $M\otimes N'$ has basis $u_j(e_i\otimes e_j-e_j\otimes e_i)$ for $i<j$, so its determinant is $2^{230}R^2$. Its orthogonal scalar projection from the full integral image is **exactly** $2\mathbf Z I$, where $I$ is the inverse-form tensor:

1. For $T=cI+S$ integral in $M\otimes N'$ with $S$ skew, $c(x,x)$ is integral for all $x\in M^\vee\cap(N')^\vee$. At 2 the intersection contains a vector outside $M$: otherwise duality gives $M^\vee\subset M+N'$, impossible because subtracting an $M$ vector from the nontrivial dual coset leaves nonintegral norm and cannot land in $N'$. This forces $v_2(c)\ge1$. At odd $p$ both lattices are locally unimodular. The reduction $W$ of $M\cap N'$ in $M/pM$ is coisotropic: a representative $x$ orthogonal to it satisfies $x/p\in M+N'$, hence $x$ modulo $pM$ comes from $M\cap N'$. In odd dimension 21 such a coisotropic space is not totally isotropic, so some $x$ has unit norm. Thus $c$ is integral at all odd primes.
2. Conversely $2I\in(M\otimes M)\cap(N'\otimes N')\subset M\otimes N'+N'\otimes M$. The inclusion follows entrywise from $\max(0,v_p(u_i)+v_p(u_j))\ge\min(v_p(u_i),v_p(u_j))$. Write $2I=U+V^t$ with $U,V\in M\otimes N'$. Then $U+V$ has symmetric part $2I$. This proves the projection assertion. Multiplying the skew determinant by $4\cdot21$ gives the formula.

Finally $n$ is the least multiplier for each of $nM\subset N'$ and $nN'\subset M$ by §1. Thus at each prime the ordered valuations of the $u_i$ have extremes $-v_p(n),v_p(n)$ and sum zero. The middle 19 valuations sum to zero and their increasing weighted sum is nonnegative. Hence $v_p(R)\ge20v_p(n)$. Equality holds for the single hyperbolic scaling above. In particular a larger detecting image has discriminant at least $21\cdot2^{232}(a^2/126)^{20}$, much stronger than the universal linear cost.

No project files changed.
