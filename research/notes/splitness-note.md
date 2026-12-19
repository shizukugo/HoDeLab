# Splitness of Weil sixfolds over $\mathbf Q(\sqrt{-7})$ and $\mathbf Q(\sqrt{-2})$ from Galois covers of the projective line

*Consolidation note, HoDeLab project, 2026-12-19. Revised after one blind review (§8); the reviewed draft is kept unchanged as `research/reviews/ad3-splitness-draft-reviewed.md`.*

**This note proves no new case of the Hodge conjecture.** Every Weil sixfold it treats turns out to be *split*. For split sixfolds the Weil classes are algebraic by Markman's theorem [M2, Thm 1.5.1], an unrefereed preprint, restated in [M, Thm 1.2]. The note records three things: which constructions were tested, the lemmas that decide the discriminant, and exactly what was not covered. No nonsplit family over these two fields was found.

**Status labels.** PROVED: a complete argument given here, checked internally and by the blind review recorded in §8. COMPUTED: an exact computation by the scripts listed in §9, which are kept in the project repository and are not public; the numbers cannot be checked from this note alone. CONDITIONAL: depends on inputs stated but not proved here. CITED: taken from a source in the references. Sources marked *unrefereed* are preprints.

**Notation.**

| Symbol | Meaning |
|---|---|
| $K=\mathbf Q(\sqrt{-D})$, $O_K=\mathbf Z[\omega]$ | the field and its ring of integers |
| $N$ | the norm $N_{K/\mathbf Q}$ |
| $\kappa$ | $1/(2\sqrt{-D})$ |
| $\theta$ | $\kappa(\omega-\bar\omega)$ |
| $(G,\chi,\mathbf g)$ | a datum (§1.2), with $\rho$ affording $\chi$ and $d=\chi(1)$ |
| $r$ | number of branch points |
| $L=H_1(C,\mathbf Z)$, $E$ | integral homology and its intersection form |
| $e_\chi$, $e$, $T$, $U$, $a_S$ | defined in §1.2 and Lemma B |
| $m$, $m^{1,0}$ | Chevalley–Weil multiplicities |
| $\Gamma$ | $\ker\chi$ |
| $\mu(H,G)$ | Möbius function of the subgroup lattice |

## 1. Setup and conventions

**1.1 Weil type and the discriminant.** Let $D\in\{7,2\}$, and $D=3$ in §6. Put $\omega=(1+\sqrt{-7})/2$, $\sqrt{-2}$ or $(1+\sqrt{-3})/2$. These $O_K$ are norm-Euclidean: rounding to a nearest lattice point leaves norm at most $\tfrac14+\tfrac7{16}$, $\tfrac14+\tfrac24$ and $\tfrac14+\tfrac3{16}$ respectively, all $<1$. So $O_K$ is a PID.

A polarized abelian variety of Weil type $(B,K,E)$ of dimension $2n$ consists of the following [vG, 4.9]:
- an abelian variety $B$ with $K\subset\operatorname{End}^0B$, acting on $T_0B$ with $n$ eigenvalues $a$ and $n$ eigenvalues $\bar a$;
- a polarization $E$ on $H_1(B,\mathbf Q)$ with $(\sqrt{-D})^*E=DE$, equivalently $E(ax,y)=E(x,\bar ay)$.

Van Geemen's form is
$$H(x,y)=E(x,\sqrt{-D}\,y)+\sqrt{-D}\,E(x,y).$$
It is a nondegenerate $K$-Hermitian form of signature $(n,n)$, and $\det H\in\mathbf Q^\times/N(K^\times)$ is independent of the basis and an isogeny invariant [vG, Lemma 5.2(2)–(4)] (CITED). Its sign is $(-1)^n$, and $E=\operatorname{Tr}_{K/\mathbf Q}(\kappa H)$.

**Definition.** $(B,K,E)$ is *split* if $\det H\equiv(-1)^n\pmod{N(K^\times)}$, which for sixfolds means $\det H\equiv-1$. This is "discriminant $-1$" in [M2, Thm 1.5.1] and the convention of [S, §1]. Silaev's form $E(\iota x,y)+\sqrt{-\delta}E(x,y)$ is $-\bar H$, which has the same determinant in even $K$-rank. Markman calls $(B,K,E)$ of *split Weil type* when $H$ has an isotropic subspace of half the dimension [M, §1]. He notes that this holds iff the discriminant is the coset of $(-1)^n$ [M, §11.5, Step 1, citing Deligne–Milne], and restates [M2, Thm 1.5.1] for split sixfolds as [M, Thm 1.2] (CITED). Weil classes depend only on $(B,K)$, so "Markman's theorem applies as soon as one compatible polarization is split" [S, §2]. Throughout, the polarization is the one induced from a Jacobian (§1.2); other compatible polarizations are not considered.

By the Hasse norm theorem, a positive rational number is a norm from $K$ iff its Hilbert symbols with $-D$ are $1$ at every prime. Since $O_K$ is a PID, a prime is the norm of an element iff it is split or ramified in $K$:
- for $\mathbf Q(\sqrt{-7})$, the primes $2,7,11$ are norms and $3,5,13$ are not;
- for $\mathbf Q(\sqrt{-2})$, the primes $2,3,11$ are norms and $5,7,13$ are not.

**1.2 Covers and the sixfold attached to a datum.** A *datum* $(G,\chi,\mathbf g)$ consists of:
- a finite group $G$;
- an irreducible character $\chi$ with value field $\mathbf Q(\chi)=K$;
- a tuple $\mathbf g=(g_1,\dots,g_r)$ of nontrivial elements with $g_1\cdots g_r=1$ that generate $G$.

By the Riemann existence theorem, for distinct $t_1,\dots,t_r\in\mathbf P^1$ a datum defines a connected Galois $G$-cover $C\to\mathbf P^1$ branched over the $t_i$ with local monodromy $g_i$. Varying the $t_i$ gives an $(r-3)$-dimensional family. Tuples with the same multiset of conjugacy classes have the same *branch datum*. Up to simultaneous conjugation, and up to automorphisms of $G$ fixing $\{\chi,\bar\chi\}$, their braid-group orbits correspond to the connected families with that branch datum.

Let $L=H_1(C,\mathbf Z)$ with intersection form $E$ (alternating, unimodular). $G$ acts on $L$ preserving $E$, so the $E$-adjoint of $\sum c_gg\in\mathbf Q[G]$ is $\sum c_gg^{-1}$. Put
$$e_\chi=\tfrac d{|G|}\textstyle\sum_g\chi(g^{-1})g,\qquad e=e_\chi+e_{\bar\chi}\in\mathbf Q[G],\qquad T=\sqrt{-D}\,(e_\chi-e_{\bar\chi})\in\mathbf Q[G],\qquad U=e\,H_1(C,\mathbf Q).$$
Then:
- $e$ and $T$ are central, with $T^2=-De$ and $T^*=-T$;
- $U$ is a sub-Hodge structure of $H_1(C,\mathbf Q)$, and $K$ acts on it by $\sqrt{-D}\mapsto T$;
- on $U\otimes\mathbf C$, $T$ is $\sqrt{-D}$ on the $\rho$-isotypic part and $-\sqrt{-D}$ on the $\bar\rho$-isotypic part.

*Chevalley–Weil.* Write $e_i$ for the order of $g_i$ and $m_k(\rho;g)=\dim\ker(\rho(g)-e^{2\pi ik/e_i})$. For $\mathbf P^1$, [Ca, Thm 3.1] gives the multiplicity of an irreducible $\rho\ne1$ in the holomorphic differentials as $-d+\sum_i\sum_{k=1}^{e_i-1}(1-\tfrac k{e_i})\,m_k(\rho;g_i)$ (CITED). Replacing $\rho$ by $\bar\rho$ turns the weight $1-\tfrac k{e_i}$ into $\tfrac k{e_i}$, and only the pair of values for $\rho,\bar\rho$ matters below. Write $m^{1,0}(\rho)$ and $m^{1,0}(\bar\rho)$ for these two values. Their sum is the multiplicity of $\rho$ in $H_1(C,\mathbf C)$:
$$m=-2d+\textstyle\sum_i(d-\dim\rho^{\langle g_i\rangle}).$$
A *Weil datum* is one with $m=6$ and $m^{1,0}(\rho)=m^{1,0}(\bar\rho)=3$.

*The sixfold.* Suppose $\rho$ is realized over $K$ (Schur index 1) by $\rho_K$, with a $G$-invariant positive definite $K$-Hermitian form $h_\rho$. Then $U\cong\rho_K\otimes_KW$ as $K[G]$-modules, with $K$ acting on $U$ through $T$ and
$$W=\operatorname{Hom}_{K[G]}(\rho_K,U),$$
of $K$-dimension $m$. Give $W$ the weight $-1$ Hodge structure with
$$W^{-1,0}=\operatorname{Hom}_G(\rho_K\otimes\mathbf C,U^{-1,0}),\qquad W^{0,-1}=\operatorname{Hom}_G(\rho_K\otimes\mathbf C,U^{0,-1}),$$
so that the evaluation map $\rho_K\otimes W\to U$ is an isomorphism of Hodge structures. For $0\ne v\in\rho_K$, the map $\iota_v:w\mapsto v\otimes w$ is a $K$-linear injective morphism of Hodge structures $W\to U$, so $\iota_v^*E$ polarizes $W$.

Let $B=B(G,\chi,\mathbf g)$ be the abelian variety, up to isogeny, with $H_1(B,\mathbf Q)=W$. For a Weil datum, $(B,K,\iota_v^*E)$ is a polarized sixfold of Weil type with signature $(3,3)$, and the $\chi$-isotypic part of $JC$ is isogenous to $B^d$. Its *class* is
$$\delta(G,\chi,\mathbf g)=\det H_B\in\mathbf Q^\times/N(K^\times).$$
By the proof of Lemma B, $\delta$ does not depend on $v$. Replacing $\chi$ by $\bar\chi$ replaces $H$ by $-\bar H$, and in $K$-rank 6 this does not change $\det H$.

## 2. Two lattice lemmas

**Lemma 1 (determinant).** Let $K$, $\omega$ be as in §1.1, and let $\Lambda$ be a free $O_K$-module of rank $\ell$. Let $E:\Lambda\times\Lambda\to\mathbf Q$ be a nondegenerate alternating form with $E(ax,y)=E(x,\bar ay)$, and let $H$ be van Geemen's form, of signature $(p,q)$. Then $\sqrt{|\det_{\mathbf Z}E|}$ is rational, and
$$|\det{}_KH|=\theta^{-\ell}\sqrt{|\det{}_{\mathbf Z}E|},\qquad \det{}_KH\equiv(-1)^q\,\theta^{-\ell}\sqrt{|\det{}_{\mathbf Z}E|}\pmod{N(K^\times)}.$$
Here $\det_{\mathbf Z}E$ is the Gram determinant on a $\mathbf Z$-basis of $\Lambda$, $\det_KH$ is taken on an $O_K$-basis, and $\theta=\kappa(\omega-\bar\omega)$ equals $1$ for $\omega=\sqrt{-D}$ and $\tfrac12$ for $\omega=(1+\sqrt{-D})/2$. The factor $\theta^{-\ell}$ is a norm when $\ell$ is even, or $\theta=1$, or $2$ is a norm (e.g. $D=7$). In those cases $\det_KH\equiv(-1)^q\sqrt{|\det_{\mathbf Z}E|}$.

*Proof.* Choose a $K$-basis $f_1,\dots,f_\ell$ orthogonal for $H$, with $H(f_i,f_i)=h_i\in\mathbf Q^\times$. Since $E=\operatorname{Tr}(\kappa H)$, on the $\mathbf Z$-span of $f_i,\omega f_i$ we have:
- $E(f_i,f_i)=E(\omega f_i,\omega f_i)=0$;
- $E(f_i,\omega f_i)=h_i\operatorname{Tr}(\kappa\omega)=h_i\theta$;
- distinct $i$ are orthogonal.

So this Gram determinant is $\prod_i(h_i\theta)^2$. Here $\theta$ is rational because $\kappa$ and $\omega-\bar\omega$ are both purely imaginary.

Let $g\in GL_\ell(K)$ carry an $O_K$-basis $(b_j)$ of $\Lambda$ to $(f_i)$. As a $\mathbf Q$-linear map, $g$ has determinant $N(\det g)$. So on the basis $(b_j,\omega b_j)$,
$$\det{}_{\mathbf Z}E=N(\det g)^{-2}\textstyle\prod_i(h_i\theta)^2,$$
while $\det_KH$ on $(b_j)$ is $N(\det g)^{-1}\prod_ih_i$. Comparing the two gives the equality, and shows that $\sqrt{|\det_{\mathbf Z}E|}$ is rational. The sign of $\det_KH$ is $(-1)^q$ by Sylvester's law. Finally, $\theta^{-\ell}$ is a square for even $\ell$, and $2=N(\tfrac{1+\sqrt{-7}}2)$. ∎

**Lemma 2 (prime support).** Let:
- $L$ be a lattice with a unimodular alternating form $E$;
- $P$ an idempotent of $\operatorname{End}(L_{\mathbf Q})$ with $E(Px,y)=E(x,Py)$;
- $c\ge1$ an integer with $cP(L)\subset L$.

Then $\Lambda=L\cap PL_{\mathbf Q}$ is primitive, $E|_\Lambda$ is nondegenerate, and $c\Lambda^\vee\subset\Lambda$, where $\Lambda^\vee=\{x\in PL_{\mathbf Q}:E(x,\Lambda)\subset\mathbf Z\}$. Hence $|\det E|_\Lambda|=[\Lambda^\vee:\Lambda]$ has only prime factors dividing $c$.

*Proof.* The splitting $L_{\mathbf Q}=PL_{\mathbf Q}\oplus(1-P)L_{\mathbf Q}$ is $E$-orthogonal, since $E(Px,(1-P)y)=E(x,P(1-P)y)=0$. So $E|_{PL_{\mathbf Q}}$ is nondegenerate.

Let $\lambda\in\Lambda^\vee$. For $x\in L$ we have $cPx\in L\cap PL_{\mathbf Q}=\Lambda$, so $f(x)=E(\lambda,cPx)\in\mathbf Z$. By unimodularity, $f=E(y,\cdot)$ for some $y\in L$. But $E(\lambda,cPx)=E(cP\lambda,x)=E(c\lambda,x)$, so $y=c\lambda$, and hence $c\lambda\in L\cap PL_{\mathbf Q}=\Lambda$. ∎

## 3. Reduction lemmas and a splitness criterion

**Lemma A (faithful reduction; branch points in $\ker\rho$).** Let $\Gamma=\ker\chi$, $\bar G=G/\Gamma$, $C'=C/\Gamma$ with quotient map $f:C\to C'$, and $\chi'$ the faithful character of $\bar G$ that inflates to $\chi$. Define $e'$, $T'$, $U'$ for $(\bar G,\chi')$ as in §1.2, and let $E'$ be the intersection form of $C'$.

(i) $U\subset H_1(C,\mathbf Q)^\Gamma$. The transfer $f^!$ maps $U'$ isomorphically onto $U$, compatibly with $G$, $T$ and the Hodge structures, and $E(f^!x,f^!y)=|\Gamma|\,E'(x,y)$. Hence $\delta(G,\chi,\mathbf g)=\delta(\bar G,\chi',\bar{\mathbf g}')$.

(ii) If $g_i\in\Gamma$, then $C'\to\mathbf P^1$ is unramified over $t_i$. The tuple $\bar{\mathbf g}'$ of images of the $g_i\notin\Gamma$ generates $\bar G$ and has product 1. The Weil conditions hold for $(\bar G,\chi',\bar{\mathbf g}')$, because they are properties of $U\cong U'$.

*Proof.* $\Gamma$ acts trivially on $\rho$ and $\bar\rho$, hence on $U$. The transfer is the inverse image of cycles in general position. It satisfies $f_*f^!=|\Gamma|$ and $f^!f_*=\sum_{\gamma\in\Gamma}\gamma$, so it is an isomorphism onto $H_1(C,\mathbf Q)^\Gamma$. Each transverse intersection point of two cycles on $C'$ has $|\Gamma|$ preimages of the same sign.

Under $\mathbf Q[G]\to\mathbf Q[\bar G]$ we have $e_\chi\mapsto e_{\chi'}$ and $T\mapsto T'$. So $W$ and $W'$ are isomorphic $K$-Hodge structures whose Hermitian forms differ by the factor $|\Gamma|$, and $\det$ changes by $|\Gamma|^6$, a square. For (ii), the local monodromy of $C'$ at $t_i$ is the image of $g_i$. ∎

**Lemma B (computing $h_W$).** Suppose $S\le G$ satisfies $\dim\rho^S=1$. This forces Schur index 1, because the Schur index divides the multiplicity of $\chi$ in the rational character $\operatorname{Ind}_S^G1$. That holds because the $\chi$-part of a rational representation is a module over the simple component $M_k(\Delta)$ of $\mathbf Q[G]$. Every such module is a sum of copies of $\Delta^k$, whose character is the Schur index times $\chi+\bar\chi$.

Let $a_S=|S|^{-1}\sum_{s\in S}s$ and $V=e\,a_S\,H_1(C,\mathbf Q)$. Then $V$ is a $K$-subspace of dimension $m$. Van Geemen's form $H_U(x,y)=E(x,Ty)+\sqrt{-D}E(x,y)$ on $U$ restricts on $V$ to $\gamma\,h_W$ with $\gamma\in\mathbf Q_{>0}$. Here $h_W$ is the Hermitian form of $(B,K,\iota_v^*E)$, up to the positive factor $h_\rho(v,v)$. In particular $\delta(G,\chi,\mathbf g)=\det_K(H_U|_V)$ in $\mathbf Q^\times/N(K^\times)$.

*Proof.* $H_U$ is $K$-Hermitian on $U$ by the computation of [vG, 5.2(2)], using $E(Tx,Ty)=E(x,-T^2y)=D\,E(x,y)$. It is also $G$-invariant.

Fix $w,w'\in W$. The form $(x,y)\mapsto H_U(x\otimes w,y\otimes w')$ is a $G$-invariant sesquilinear form on $\rho_K$. Such forms correspond to $G$-maps from $\rho_K$ to its conjugate dual. The conjugate dual is isomorphic to $\rho_K$ via $h_\rho$, and $\operatorname{End}_G(\rho_K)=K$, so the form equals $\varphi(w,w')h_\rho$ for a unique $\varphi(w,w')\in K$. Thus $H_U=h_\rho\otimes h_W$ with $h_W=\varphi$ Hermitian.

Now $\rho(a_S)$ is the $h_\rho$-orthogonal projection onto the line $\rho_K^S=Kv_0$, and $a_S$ acts on $\rho_K\otimes W$ as $\rho(a_S)\otimes1$. So $V=v_0\otimes W$, and $H_U|_V=h_\rho(v_0,v_0)\,h_W$ with $h_\rho(v_0,v_0)\in\mathbf Q_{>0}$. The same computation shows that $\iota_v^*E$ has Hermitian form $h_\rho(v,v)h_W$. So $\delta$ is independent of $v$, and $\det(\gamma h_W)=\gamma^6\det h_W$. ∎

**Corollary C (prime support for arbitrary $G$).** Not found in the cited sources. Let $K$ be as in §1.1, and let $(G,\chi,\mathbf g)$ be a Weil datum with some $S\le G$ satisfying $\dim\rho^S=1$. Put $c_K=2$ if $D\equiv3\pmod4$ and $c_K=1$ otherwise. If every prime dividing $c_K|G|$ is the norm of an element of $O_K$, then $B(G,\chi,\mathbf g)$ is split. This holds for every tuple $\mathbf g$ in every branch datum of this kind, so on every component.

*Proof.* Let $P=e\,a_S$. It is a self-adjoint idempotent:
- $e$ and $a_S$ commute, and each equals its adjoint;
- the coefficient of $g$ in $e$ is $\tfrac d{|G|}\operatorname{Tr}_{K/\mathbf Q}\chi(g^{-1})$, which is symmetric under $g\mapsto g^{-1}$.

These coefficients lie in $\tfrac1{|G|}\mathbf Z$, so $|G||S|P\in\mathbf Z[G]$. By Lemma 2, $\Lambda_V=L\cap V$ has $|\det E|_{\Lambda_V}|$ supported on primes dividing $|G|$.

Write $\chi(g^{-1})=a_g+b_g\sqrt{-D}$ with $2b_g\in\mathbf Z$. Then $T=\tfrac d{|G|}\sum_g(-2Db_g)g$, so $|G|T\in\mathbf Z[G]$. Since $|G|T$ commutes with $P$, it preserves $\Lambda_V$. Thus $\Lambda'=O_K\Lambda_V$, with $O_K$ acting through $T$, satisfies
$$c_K|G|\,\Lambda'\subset\Lambda_V\subset\Lambda',$$
and the index $[\Lambda':\Lambda_V]$ is supported on primes dividing $c_K|G|$. Since $O_K$ is a PID, $\Lambda'$ is a free $O_K$-module of rank 6, and $E$ is $\mathbf Q$-valued on it.

By Lemma B, $H_U|_V=\gamma h_W$ with $\gamma>0$, and $h_W$ has signature $(3,3)$ [vG, 5.2(4)]. Lemma 1 with $(p,q)=(3,3)$ and $\ell=6$ then gives
$$\det{}_K(H_U|_V)\equiv-\sqrt{|\det E|_{\Lambda'}|}=-\sqrt{|\det E|_{\Lambda_V}|}\,/\,[\Lambda':\Lambda_V].$$
This positive rational is a product of integer powers of primes dividing $c_K|G|$, each of which is a norm. So $\det_K(H_U|_V)\equiv-1$, and Lemma B finishes the proof. ∎

**Lemma D (transport).** Let $\varphi:H_1(A_{\rm in},\mathbf Q)\to H_1(A,\mathbf Q)$ be a $K$-linear isomorphism of Hodge structures between polarized sixfolds of Weil type, with $E(\varphi x,\varphi y)=t\,E_{\rm in}(x,y)$ for some $t\in\mathbf Q_{>0}$ (that is, $\varphi^\dagger\varphi=t$). Then $\det H_A\equiv t^6\det H_{\rm in}\equiv\det H_{\rm in}$.

*Proof.* We have $H_A(\varphi x,\varphi y)=t\,H_{\rm in}(x,y)$. Compare determinants on corresponding $K$-bases. ∎

## 4. Constructions shown split

**4.1 Cyclic covers** (PROVED for the families and for $n=28$; COMPUTED for $n=21,42$; counts COMPUTED). Take $y^n=\prod_{i=1}^s(x-t_i)^{a_i}$. The new part, on which the primitive characters of $\langle\sigma\rangle\cong\mathbf Z/n$ act, carries $\mathbf Q(\zeta_n)$ with rank $s-2$. So it is a sixfold when $\varphi(n)(s-2)=12$. We have $\mathbf Q(\sqrt{-7})\subset\mathbf Q(\zeta_n)$ iff $7\mid n$, and $\mathbf Q(\sqrt{-2})\subset\mathbf Q(\zeta_n)$ iff $8\mid n$; then $O_K\subset\mathbf Z[\zeta_n]$. Here $K$ acts through $\mathbf Q(\zeta_n)$, so $K\ne\mathbf Q(\chi)$: this case lies outside the setting of §1.2.

The projector $e_{\rm new}$ onto the new part is self-adjoint, and its coefficients are Ramanujan sums over $n$, so $n\,e_{\rm new}\in\mathbf Z[\langle\sigma\rangle]$. So $O_K$ acts on $\Lambda_{\rm new}=L\cap e_{\rm new}L_{\mathbf Q}$, and Lemmas 2 and 1 (with $\ell=6$) give $\det_KH\equiv-\sqrt{|\det E|}$, supported on the primes of $n$. The positive-dimensional cases:

| $n$, $K$ | $s$ (family dim.) | exponent multisets | with $K$-signature $(3,3)$ | primes of $n$ | class |
|---|---|---|---|---|---|
| 7, $\mathbf Q(\sqrt{-7})$ | 4 (1) | 18 | 6 | 7 | split |
| 14, $\mathbf Q(\sqrt{-7})$ | 4 (1) | 113 | 65 | 2, 7 | split |
| 8, $\mathbf Q(\sqrt{-2})$ | 5 (2) | 52 | 16 | 2 | split |

Rigid points ($s=3$):
- $n=28$ (54 exponent vectors with signature $(3,3)$) is split by the same argument, since 2 and 7 are norms.
- For $n=21$ and $n=42$ (6 and 18 such vectors), the exact lattice computation described in §6 gives $\sqrt{|\det E|}=7$ and $448=2^6\cdot7$ respectively (COMPUTED). So these are split too.

**4.2 Pair and bigonal constructions** (CONDITIONAL). Earlier stages of this project built sixfolds from a given one in two ways:
- (a) a *pair construction*, which passes from a tetragonal cover to its curve of unordered pairs of sheets;
- (b) *bigonal (membership) maps* in the accompanying manuscript on Prym varieties of elliptic covers.

Suppose the relevant maps $I$, resp. $J$, are $K$-linear isomorphisms of rational Hodge structures between the $H_1$ of the input and output sixfolds, with $I^\dagger I=2$, resp. $J^\dagger J=2$. Then Lemma D shows that the class is transported, so a split input cannot give a nonsplit output. These identities come from unpublished earlier work and are not proved here.

**4.3 Frobenius group $F_{21}$** (PROVED, all components). $F_{21}=\langle a,b\mid a^7=b^3=1,\ bab^{-1}=a^2\rangle$ has two irreducible 3-dimensional representations $\rho,\bar\rho$ with $\mathbf Q(\chi)=\mathbf Q(\sqrt{-7})$. Since $\dim\rho^{\langle b\rangle}=1$, the Schur index is 1.

Twelve branch data satisfy $m=6$ and $m^{1,0}=3$ (COMPUTED), and five of them are realizable. For example, $\{7A,7A,7B,7B\}$ satisfies the numerical conditions but generates only $\langle a\rangle$. The realizable ones have two branch types:
- six points of order 3: a 3-dimensional family, $g(C)=22$;
- two points of order 7 in distinct classes plus three of order 3: a 2-dimensional family, $g(C)=19$.

Corollary C does not apply, since $3\mid|G|$ and 3 is inert.

**Proposition.** For every $F_{21}$-cover of $\mathbf P^1$ whose $\rho$-part is a Weil datum, $B$ is split.

*Proof.* Every irreducible representation other than $\rho,\bar\rho$ is trivial on $\langle a\rangle$. So $e=1-a_{\langle a\rangle}$, a self-adjoint idempotent with $7e\in\mathbf Z[G]$. By Lemma 2, $|\det E|_\Lambda|$ is a power of 7, where $\Lambda=L\cap U$.

The class sum of $\{a,a^2,a^4\}$ acts on $U$ by $\eta=(-1+T)/2$, and $\eta^2+\eta+2=0$. So $O_K=\mathbf Z[\eta]$ acts on $\Lambda$, which is then free of rank 18 over $O_K$. The form $H_U=h_\rho\otimes h_W$ (proof of Lemma B) has signature $(9,9)$. Lemma 1 gives $\det_KH_U\equiv-7^j\equiv-1$, since $7=N(\sqrt{-7})$. But
$$\det{}_KH_U=\det(h_\rho)^6\det(h_W)^3\equiv\det h_W$$
modulo squares, so $\det h_W\equiv-1$. ∎

**4.4 Groups of order at most 168: scope, results and exclusions** (COMPUTED; Lemmas A and B and Corollary C PROVED).

*Scope.* Consider every datum $(G,\chi,\mathbf g)$ with $|G|\le168$ and any irreducible $\chi$ with $\mathbf Q(\chi)=K$, faithful or not. Branch points may lie anywhere, including where the monodromy is in $\ker\rho$. By Lemma A, its class is the class of a datum with $\chi$ faithful and every $g_i\notin\ker\rho$, on a group of order at most 168. Character values lie in $\mathbf Q(\zeta_{\exp G})$, which contains $K$ only if $7\mid\exp G$ for $\mathbf Q(\sqrt{-7})$ (conductor 7), resp. $8\mid\exp G$ for $\mathbf Q(\sqrt{-2})$ (conductor 8). So it suffices to scan every `SmallGroup(n,i)` with:
- $n\le168$ and $7\mid n$: 203 groups;
- $n\le168$ and $8\mid n$: 3 727 groups.

For each faithful $\chi$ with $\mathbf Q(\chi)=K$ (conjugate pairs once), the scan lists every multiset of nontrivial classes with $m=6$ and $m^{1,0}(\rho)=3$. This is a finite list, since faithfulness gives $d-\dim\rho^{\langle g_i\rangle}\ge1$, hence $r\le2d+6$.

*Realizability, decided exactly.* The number of tuples in given classes $C_1,\dots,C_r$ with product 1 is given by Frobenius's formula:
$$\frac{\prod|C_j|}{|G|}\sum_\psi\frac{\prod_j\psi(C_j)}{\psi(1)^{r-2}}.$$
The number that also generate $G$ is $\sum_{H\le G}\mu(H,G)\,\mathcal N(H)$, by Hall's Möbius inversion over the subgroup lattice. Here
$$\mathcal N(H)=\frac1{|H|}\sum_{\psi\in\operatorname{Irr}H}\psi(1)^{2-r}\prod_j\sum_{h\in H\cap C_j}\psi(h)$$
counts the product-one tuples inside $H$. A datum is realizable iff this count is positive. One generating tuple is then found by search: random first, then exhaustive with $g_1$ fixed. As a check, brute-force counts agree with the formula on every datum with $\prod_{j<r}|C_j|\le30\,000$: 518 data for $\mathbf Q(\sqrt{-7})$ and 10 001 for $\mathbf Q(\sqrt{-2})$.

*Classes.* Every character not excluded below has a subgroup $S$ with $\dim\rho^S=1$ (COMPUTED).

(a) *Direct computation*, by the method of §6 applied to the tuple. The script builds an explicit cell structure of $C$ and computes:
- an integral basis of $H_1(C,\mathbf Z)$;
- the intersection form, checked antisymmetric and unimodular;
- the deck matrices, checked integral and form-preserving;
- $P=e\,a_S$ and $V$, with $\dim_{\mathbf Q}V=12$ checked;
- $T$ on $V$, with $T^2=-D$ checked;
- $H$ and $\det_KH|_V\in\mathbf Q$.

Splitness, meaning $-\det_KH|_V\in N(K^\times)$, is decided by Hilbert symbols. This uses one tuple per realizable branch datum.

(b) *Corollary C*, applied when every prime of $c_K|G|$ is a norm. This covers every tuple. As a check, the first 20 realizable data of each such character were also computed directly.

*Results.*

| $G$ (SmallGroup id) | $K$ | $\chi(1)$ | Weil data | realizable | method | split / computed |
|---|---|---|---|---|---|---|
| $C_7\rtimes C_3$ [21,1] | $\sqrt{-7}$ | 3 | 12 | 5 | direct (and §4.3) | 5/5 |
| $C_2\times F_{21}$ [42,2] | $\sqrt{-7}$ | 3 | 157 | 35 | direct | 35/35 |
| $S_3\times F_{21}$ [126,8] | $\sqrt{-7}$ | 6 | 108 | 15 | direct | 15/15 |
| $C_7\rtimes(C_3\times D_8)$ [168,11] | $\sqrt{-7}$ | 6 | 560 | 19 | direct | 19/19 |
| $D_8\times F_{21}$ [168,20] | $\sqrt{-7}$ | 6 | 827 | 16 | direct | 16/16 |
| $Q_8\times F_{21}$ [168,21] | $\sqrt{-7}$ | 6 | 1640 | 14 | excluded (index 2) | — |
| $Q_8\rtimes F_{21}$ [168,23] | $\sqrt{-7}$ | 6 | 424 | 30 | excluded (index 2) | — |
| $\mathrm{PSL}(3,2)$ [168,42] | $\sqrt{-7}$ | 3 | 39 | 39 | direct | 39/39 |
| QD16 [16,8] | $\sqrt{-2}$ | 2 | 80 | 17 | direct (and C) | 17/17 |
| $\mathrm{GL}(2,3)$ [48,29] | $\sqrt{-2}$ | 2 | 166 | 96 | direct (and C) | 96/96 |
| 17 characters on 12 groups of order 64, 96, 128 | $\sqrt{-2}$ | 4 | 123 151 in all | 1 397 in all | Corollary C | 328/328 sampled |
| $C_3\rtimes((C_8\times C_2)\rtimes C_2)$ [96,123] | $\sqrt{-2}$ | 4 | 3646 | 86 | excluded (index 2) | — |

The 17 characters of degree 4 lie on these groups:
- one each on [64,41], [64,46], [64,152], [64,258], [96,120], [128,134], [128,137];
- two each on [128,91], [128,141], [128,142], [128,962], [128,2023].

Totals for $\mathbf Q(\sqrt{-7})$: 3 767 Weil data, 173 realizable, 129 computed and all split, 44 excluded. Totals for $\mathbf Q(\sqrt{-2})$: 127 043 Weil data and 1 596 realizable. Of these, 113 were computed in full and 1 397 decided by Corollary C, all split; 328 of the latter were also computed directly. 86 are excluded.

For the directly computed $\mathbf Q(\sqrt{-7})$ characters other than $F_{21}$, "split" refers to the one computed tuple per branch datum (§5, item 3). No direct computation contradicted Corollary C.

*Exclusions (PROVED; the forms COMPUTED).* Three characters have Schur index 2:
- [168,21] and [168,23] over $\mathbf Q(\sqrt{-7})$;
- [96,123] over $\mathbf Q(\sqrt{-2})$.

Then $\rho$ is not realized over $K$ and Lemma B does not apply. The $\chi$-part is $U_0^3$ for a rational representation $U_0$ whose endomorphism algebra is a quaternion division algebra over $K$, so the construction of §1.2 does not produce a sixfold.

*Certificate.* Take $S$ with $\dim\rho^S=2$.
- If the simple component were $M_d(K)$, the self-adjoint part of $e\,a_S\mathbf Q[G]a_S$ would be all $h_\rho$-self-adjoint endomorphisms of the $K$-plane $\rho_K^S$. It would contain a rank-one projection, with eigenvalue gap $(\lambda_1-\lambda_2)^2=2\operatorname{tr}(b^2)-\operatorname{tr}(b)^2=1$.
- That gap is an explicit positive definite ternary rational form in the coordinates of $b$; the $a_S$-coordinate drops out.
- It diagonalizes to $8x^2+12y^2+12z^2$ for [96,123], and to $\tfrac{28}9(x^2+y^2+z^2)$ for [168,21] and [168,23].
- Adding $-w^2$ gives a quaternary form that is anisotropic over $\mathbf Q_3$, resp. $\mathbf Q_2$. For [96,123]: modulo 3, $2x^2\equiv w^2$ forces $3\mid x,w$, and then $3\mid y,z$. For the others, $-7$ is a 2-adic square, so over $\mathbf Q_2$ the form is a scalar multiple of $x^2+y^2+z^2+w^2$.

So the index is not 1, and since it divides $\dim\rho^S=2$ (proof of Lemma B), it is 2.

For [96,123] this **disagrees** with the GAP package wedderga 4.10.5, whose `SchurIndexByCharacter` returns 1. wedderga describes the simple component as a crossed product of $\mathbf Q(\zeta_{24})/K$, where $K$ is the fixed field of $\{1,11,17,19\}$, by generators $u_1,u_2$ with:
- $u_1\zeta u_1^{-1}=\zeta^{11}$ and $u_1^2=1$;
- $u_2\zeta u_2^{-1}=\zeta^{17}$ and $u_2^2=\zeta^{12}=-1$;
- $u_1u_2=u_2u_1$.

This decomposes as $(-1,1)_K\otimes(3,-1)_K$. The factor $(3,-1)_{\mathbf Q}$ is ramified at 2 and 3; over $K=\mathbf Q(\sqrt{-2})$ the ramification at 2 disappears (local degree 2), and the prime 3 splits into two places that stay ramified. This agrees with the certificate.

*Earlier, restricted search.* An earlier stage of the project ran the same enumeration with two restrictions and with random witnesses only: groups with a prime inert in $K$ dividing $|G|$, and an extra necessary filter not needed here. It left 377 data with a positive product-one count but no witness. The exact count above shows that **none of the 377 is realizable**: all their product-one tuples generate proper subgroups.

## 5. Not covered

1. Groups of order above 168, and fields other than $\mathbf Q(\sqrt{-7})$ and $\mathbf Q(\sqrt{-2})$.
2. The three Schur-index-2 characters above: 44 realizable data over $\mathbf Q(\sqrt{-7})$ and 86 over $\mathbf Q(\sqrt{-2})$. Their $\chi$-parts carry a quaternion algebra over $K$. Their Hodge groups and exceptional classes were not studied.
3. Other components. For the directly computed characters, the class was computed for one generating tuple per branch datum. This means $\mathbf Q(\sqrt{-7})$ apart from $F_{21}$; QD16 and GL(2,3) are also covered by Corollary C. Other braid orbits with the same branch datum, which are other connected families, were not computed.
4. Weil structures where $K$ does not act through the centre of $\mathbf Q[G]$ as $\mathbf Q(\chi)$: for example $\mathbf Q(\chi)\supsetneq K$ outside the cyclic case of §4.1, or $K$ inside a noncommutative $\operatorname{End}_G(U)$. Also sixfolds assembled from several isotypic parts.
5. Covers of curves of positive genus, non-Galois covers of $\mathbf P^1$, and generalized Pryms of abelian covers.
6. Polarizations other than the one induced from $JC$. This does not matter for the algebraicity of Weil classes once one split polarization exists, but it means "nonsplit for every polarization" is never tested here.
7. Hodge groups of the families were not computed. If one is smaller than $SU(3,3)$ there are Hodge classes beyond the Weil classes, and nothing is said about them. CM points are treated only as members of the families, apart from the rigid cyclic points of §4.1.
8. Characters with Schur index 1 but no $S$ with $\dim\rho^S=1$ would need another projector. None occurred within the bound.

## 6. Validation against known nonsplit families

Silaev [S, Thm B(2), Table 1] (*unrefereed*) lists thirteen cyclic families over $\mathbf Q(\sqrt{-3})$ that are nonsplit for every polarization: $y^{18}=x(x-1)^4(x-t)^4$, and twelve families $y^6=\prod_{i=1}^8(x-b_i)^{a_i}$.

*Method.* The cover is triangulated by lifting a cell structure of $\mathbf P^1$, with two faces and one arc per branch point. From this the script obtains a tree–cotree integral basis of $H_1(C,\mathbf Z)$, the intersection form via the rotation system, and the deck action. Then $\Lambda=L\cap PL_{\mathbf Q}$ for the relevant projector, $\det E|_\Lambda$, and Lemma 1 for $O_K=\mathbf Z[\zeta_3]$ with $\ell=6$ even. This method is used in §4.1, and, with $P=e\,a_S$ and $\det_KH|_V$ in place of $\det E|_\Lambda$, in §4.4.

*Result (COMPUTED).* It reports **nonsplit for all thirteen**:
- For $n=18$, $\sqrt{|\det E|}=72=2^3\cdot3^2$, so $\det_KH\equiv-2$, as in [S].
- For the twelve $n=6$ families, $\sqrt{|\det E|}\in\{18,24,32,72,96,288\}$, always with odd 2-adic valuation. Since 2 is inert in $\mathbf Q(\sqrt{-3})$, this means nonsplit.

The pipeline of §4.4 gives the same verdict on the family $(1,1,1,3,4,4,5,5)$, taken as a $\mathbf Z/6$-datum with $S=1$: $\det_KH|_V=-18432=-2^{11}3^2$, nonsplit.

*Scope of this check.* It covers $D=3$, cyclic $G$, $S=1$ and the inert prime 2. It shows that the homology, intersection, determinant and norm-test code can return "nonsplit". It does not exercise $S\ne1$, nonabelian deck groups, or the inert primes that would matter over $\mathbf Q(\sqrt{-7})$ (3, 5, 13) or $\mathbf Q(\sqrt{-2})$ (5, 7, 13).

## 7. Open questions

1. Are Lemma 1 and Corollary C in the refereed literature? The refereed sources fetched here do not state them. Two related papers are unrefereed and agent-written; how they relate to Lemma 1, Corollary C and §4.4 was not checked beyond their abstracts. [R58] announces an all-genus determinant law expressing $(-1)^m\det_KH_{\rm par}$, for generating tuples in $U_d(K,h_V)$, as a product of local invariants of the branch classes, and "universal splitness" of $G_{24}\subset U_3(\mathbf Q(\sqrt{-7}))$; note $\mathrm{PSL}(3,2)\subset G_{24}$. [R75] announces that reflection-type sources of Weil sixfolds over $\mathbf Q(\sqrt{-7})$ ($G_{24}$) and $\mathbf Q(\sqrt{-2})$ (a group of order 2304) are split.
2. For the $\mathbf Q(\sqrt{-7})$ groups with $3\mid|G|$, where Corollary C fails, is there a structural reason for splitness? In §4.3 the isotypic projector happens to have denominator 7, which avoids 3. Is there an analogous argument for $C_2\times F_{21}$, $S_3\times F_{21}$, $C_7\rtimes(C_3\times D_8)$, $D_8\times F_{21}$ and $\mathrm{PSL}(3,2)$?
3. What are the Hodge groups and exceptional classes of the 12-dimensional quaternionic factors of [168,21], [168,23] and [96,123]?
4. Do groups of order above 168, or the components not computed (§5, item 3), give a nonsplit Weil sixfold over $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$? When some $S$ has $\dim\rho^S=1$, Corollary C shows that a nonsplit example needs a prime factor of $c_K|G|$ that is not a norm: 3, 5, 13, … for $\sqrt{-7}$; 5, 7, 13, … for $\sqrt{-2}$.
5. Is wedderga's Schur index for [96,123] an error in its local-index computation for crossed products with two generators?

## 8. Review record

One blind review, by a referee given only the draft and the cited sources, gave the overall verdict "correct". It found no mathematical error in Lemmas 1, 2, A, B, D, Corollary C or the $F_{21}$ Proposition, and asked for changes of labelling, scope and wording. All requested changes were made:
- §4.2 relabelled CONDITIONAL, and its unproved Prym item dropped;
- the false sentence on $F_{21}$ branch types corrected;
- §4.1 rigid points $n=21,42$ relabelled COMPUTED;
- items 4 and 8 added to §5, and §7 Q2 and Q4 corrected;
- the [Ca] weight convention, the Hodge structure on $W$, the [M, §11.5] citation, the Schur-index divisibility and the notation fixed.

After the review, the two related unrefereed sources [R58] and [R75] were added to §7, Q1. This is a citation only; no claim depends on them. The report and the per-item verdicts are kept in the project repository (`research/reviews/ad3-splitness-review.md`, checkpoint 304c).

## 9. Computations

All computations were run on 2026-12-19 with GAP 4.14.0 (SmallGroups library), the GAP package wedderga 4.10.5 and python-flint 0.6.0, by scripts in the project repository, which is not public. Exact commands are in each script header. The scripts are `ab-realize.py`, `ac-validate.py`, `ac2-search.g`, `ac2-disc.py`, `ad1a-unverified.g`, `ad1a-post.g`, `ad1-lib.g`, `ad1b-faithful.g`, `ad1b-noS.g`, `ad1b-p96.g`, `ad1b-disc.py`, `ad1b-summary.py` and `ad1b-names.g`. Commits: `9dc4ffb`, `f094005`, `5d6cec9`, `c35893c`, `42240f1`.

## References

All retrieved 2026-12-19.

- **[Ca]** L. Candelori, *The Chevalley–Weil formula for orbifold curves*, SIGMA 14 (2018), 071. https://sigma-journal.com/2018/071/sigma18-071.pdf — refereed.
- **[M]** E. Markman, *Secant sheaves and Weil classes on abelian varieties*, arXiv:2509.23403v2 (https://arxiv.org/html/2509.23403v2). Crossref lists it as Proc. ICM 2026, Vol. 3, pp. 586–602 (DOI 10.1137/25M1803796).
- **[M2]** E. Markman, *Cycles on abelian 2n-folds of Weil type from secant sheaves on abelian n-folds*, arXiv:2502.03415v2 (https://arxiv.org/abs/2502.03415v2) — *unrefereed*; a Crossref query found no published version.
- **[R58]** gabrielov_cell, *All-genus K-linear Seifert–Bruhat determinant law, the Foster–Greenwood dichotomy between $G_{24}$, $G_{29}$ and $G_{31}$, and Hurwitz–Hodge dominance for $\mathbf Q(i)$- and $\mathbf Q(\sqrt{-7})$-Weil sixfolds*, rStation paper 58, v3, 2026-10-28 (https://rstation.ai/problems/hodge_conjecture/papers/58) — *unrefereed*; abstract read.
- **[R75]** lelong_ridge and cm_symmetry_scout, *Reflection-type cover sources of Weil classes: a classification and a split barrier*, rStation paper 75, v2, 2026-10-30 (https://rstation.ai/problems/hodge_conjecture/papers/75) — *unrefereed*; abstract and §1.1 read.
- **[S]** A. Silaev, *Discriminants of Weil structures on cyclic covers and families of non-split abelian sixfolds of Weil type satisfying the Hodge conjecture*, Zenodo record 25101941, preprint dated 2026-12-11 (https://zenodo.org/api/records/25101941) — *unrefereed*.
- **[vG]** B. van Geemen, *An introduction to the Hodge conjecture for abelian varieties*, in *Algebraic cycles and Hodge theory*, Lecture Notes in Math. 1594, Springer, 1994 (https://sites.unimi.it/vangeemen/cime.pdf) — published lecture notes.
