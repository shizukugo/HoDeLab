# Splitness of Weil sixfolds over $\mathbf Q(\sqrt{-7})$ and $\mathbf Q(\sqrt{-2})$ from Galois covers of the projective line

*Consolidation note (Phases Z–AD of the HoDeLab project), 2026-12-19. Draft for blind review.*

**This note proves no new case of the Hodge conjecture.** Every Weil sixfold it treats turns out to be *split*, and for split sixfolds the Weil classes are algebraic by Markman's theorem [M2, Thm 1.5.1], restated in [M, Thm 1.2]. The note records which constructions were tested, the lemmas that decide the discriminant, and exactly what was not covered. No nonsplit family over these two fields was found.

**Status labels.** PROVED: a complete argument given here, checked internally and by one blind review (§8). COMPUTED: an exact computation by the scripts listed in §9. CITED: taken from a source in the references. Sources marked *unrefereed* are preprints.

## 1. Setup and conventions

**1.1 Weil type and the discriminant.** Let $K=\mathbf Q(\sqrt{-D})$ with $D\in\{7,2\}$ (and $D=3$ in §6). Put $O_K=\mathbf Z[\omega]$ with $\omega=(1+\sqrt{-7})/2$, $\sqrt{-2}$ or $(1+\sqrt{-3})/2$. These rings are norm-Euclidean (rounding to a nearest lattice point leaves norm at most $\tfrac14+\tfrac7{16}$, $\tfrac14+\tfrac24$, $\tfrac14+\tfrac3{16}$, all $<1$), hence principal ideal domains. Write $N=N_{K/\mathbf Q}$.

A polarized abelian variety of Weil type $(B,K,E)$ of dimension $2n$ is an abelian variety with $K\subset\operatorname{End}^0B$, acting on $T_0B$ with $n$ eigenvalues $a$ and $n$ eigenvalues $\bar a$, and a polarization $E$ on $H_1(B,\mathbf Q)$ with $E(ax,y)=E(x,\bar ay)$ [vG, 4.9]. Van Geemen's form
$$H(x,y)=E(x,\sqrt{-D}\,y)+\sqrt{-D}\,E(x,y)$$
is a nondegenerate $K$-Hermitian form of signature $(n,n)$ on the $K$-space $H_1(B,\mathbf Q)$, and $\det H\in\mathbf Q^\times/N(K^\times)$ does not depend on the $K$-basis and is an isogeny invariant [vG, Lemma 5.2(2)–(4)] (CITED). Its sign is $(-1)^n$. Note $E=\operatorname{Tr}_{K/\mathbf Q}(\mu H)$ with $\mu=1/(2\sqrt{-D})$.

**Definition.** $(B,K,E)$ is *split* if $\det H\equiv(-1)^n\pmod{N(K^\times)}$; for sixfolds, $\det H\equiv-1$. This is "discriminant $-1$" in [M2, Thm 1.5.1] and Silaev's convention [S, §1]; Markman calls $(B,K,E)$ of *split Weil type* when $H$ has an isotropic subspace of half the dimension, and restates [M2, Thm 1.5.1] for split sixfolds as [M, Thm 1.2] (CITED). Weil classes depend only on $(B,K)$, so one compatible split polarization suffices [S, §2]. Throughout, the polarization is the one induced from the canonical principal polarization of a Jacobian (§1.2); other compatible polarizations are not considered.

A positive rational number is a norm from $K$ exactly when its Hilbert symbols with $-D$ are $1$ at every prime. In particular (class number one) a prime is the norm of an element of $O_K$ if and only if it is split or ramified in $K$: for $\mathbf Q(\sqrt{-7})$ the primes $2,7,11$ are norms and $3,5,13$ are not; for $\mathbf Q(\sqrt{-2})$ the primes $2,3,11$ are norms and $5,7,13$ are not.

**1.2 Covers and the sixfold attached to a datum.** A *datum* $(G,\chi,\mathbf g)$ is a finite group $G$, an irreducible character $\chi$ with value field $\mathbf Q(\chi)=K$, afforded by $\rho$ of degree $d$, and a tuple $\mathbf g=(g_1,\dots,g_r)$ of nontrivial elements with $g_1\cdots g_r=1$ generating $G$. By the Riemann existence theorem it defines, for distinct $t_1,\dots,t_r\in\mathbf P^1$, a connected Galois $G$-cover $\pi:C\to\mathbf P^1$ branched over the $t_i$ with local monodromy $g_i$; varying the $t_i$ gives an $(r-3)$-dimensional family. The braid group acts on tuples with the same multiset of conjugacy classes (the *branch datum*); different braid orbits are different connected families.

Let $L=H_1(C,\mathbf Z)$ with its intersection form $E$ (alternating, unimodular), on which $G$ acts preserving $E$; the adjoint of $\sum c_gg\in\mathbf Q[G]$ is $\sum c_gg^{-1}$. Put
$$e_\chi=\tfrac d{|G|}\textstyle\sum_g\chi(g^{-1})g,\qquad e=e_\chi+e_{\bar\chi}\in\mathbf Q[G],\qquad T=\sqrt{-D}\,(e_\chi-e_{\bar\chi})\in\mathbf Q[G],\qquad U=e\,H_1(C,\mathbf Q).$$
$e$ and $T$ are central, $T^2=-De$, $T^*=-T$, and $U$ is a sub-Hodge structure on which $K$ acts by $\sqrt{-D}\mapsto T$. On $U\otimes\mathbf C$, $T$ acts by $\sqrt{-D}$ on the $\rho$-isotypic part and by $-\sqrt{-D}$ on the $\bar\rho$-isotypic part.

*Chevalley–Weil.* For $\chi\ne1$ the multiplicity of $\rho$ in $H_1(C,\mathbf C)$ is $m=-2d+\sum_i(d-\dim\rho^{\langle g_i\rangle})$, and its multiplicity in the holomorphic differentials is $m^{1,0}(\rho)=-d+\sum_i\sum_{k=1}^{e_i-1}\tfrac k{e_i}N_k(\rho;g_i)$, where $e_i$ is the order of $g_i$ and $N_k(\rho;g)=\dim\ker(\rho(g)-e^{2\pi ik/e_i})$ [Ca, Thm 3.1] (CITED; the first formula is the sum of the second for $\rho$ and $\bar\rho$; left/right conventions for the action only exchange $\rho$ and $\bar\rho$, which does not affect the conditions below). A *Weil datum* is one with $m=6$ and $m^{1,0}(\rho)=m^{1,0}(\bar\rho)=3$.

*The sixfold.* Suppose $\rho$ is realized over $K$ (Schur index 1), say by $\rho_K$, with a $G$-invariant positive definite $K$-Hermitian form $h_\rho$. Then $U\cong\rho_K\otimes_KW$ as $K[G]$-modules and Hodge structures, with $W=\operatorname{Hom}_{K[G]}(\rho_K,U)$ of $K$-dimension $m$ ($K$ acting on $U$ through $T$). For $0\ne v\in\rho_K$ the map $\iota_v:w\mapsto v\otimes w$ is a $K$-linear morphism of Hodge structures $W\to U$, so $\iota_v^*E$ polarizes $W$. Let $B=B(G,\chi,\mathbf g)$ be the abelian variety (up to isogeny) with $H_1(B,\mathbf Q)=W$. For a Weil datum, $(B,K,\iota_v^*E)$ is a polarized sixfold of Weil type with signature $(3,3)$, and the $\chi$-isotypic part of $JC$ is isogenous to $B^d$. Its *class* is $\delta(G,\chi,\mathbf g)=\det H_B\in\mathbf Q^\times/N(K^\times)$; by the proof of Lemma B it does not depend on $v$. Replacing $\chi$ by $\bar\chi$ conjugates $H$ and leaves the rational number $\det H$ unchanged.

## 2. Two lattice lemmas

**Lemma 1 (determinant).** Let $O_K$ be a PID, $\Lambda$ a free $O_K$-module of rank $k$, and $E:\Lambda\times\Lambda\to\mathbf Q$ a nondegenerate alternating form with $E(ax,y)=E(x,\bar ay)$. Let $H$ be van Geemen's form, of signature $(p,q)$. Then $\sqrt{|\det_{\mathbf Z}E|}$ is rational and
$$\det{}_KH\equiv(-1)^q\,r^{-k}\sqrt{|\det{}_{\mathbf Z}E|}\pmod{N(K^\times)},\qquad r=\mu(\omega-\bar\omega)\in\{1,\tfrac12\},$$
where $\det_{\mathbf Z}E$ is the Gram determinant on a $\mathbf Z$-basis of $\Lambda$ and $\det_KH$ is taken on an $O_K$-basis. If $k$ is even, or $r=1$ ($D=2$), or $2$ is a norm ($D=7$), then $r^{-k}$ is a norm and $\det_KH\equiv(-1)^q\sqrt{|\det_{\mathbf Z}E|}$.

*Proof.* Choose a $K$-basis $f_1,\dots,f_k$ orthogonal for $H$, with $H(f_i,f_i)=h_i\in\mathbf Q^\times$. Since $E=\operatorname{Tr}(\mu H)$, on the $\mathbf Z$-span of $f_i,\omega f_i$ we have $E(f_i,f_i)=E(\omega f_i,\omega f_i)=0$ and $E(f_i,\omega f_i)=h_i\operatorname{Tr}(\mu\omega)=h_i\mu(\omega-\bar\omega)=h_ir$, and distinct $i$ are orthogonal; so this Gram determinant is $\prod_i(h_ir)^2$. Here $r$ is rational because $\mu$ and $\omega-\bar\omega$ are both purely imaginary; $r=1$ for $\omega=\sqrt{-D}$ and $r=\tfrac12$ for $\omega=(1+\sqrt{-D})/2$. Let $g\in GL_k(K)$ carry an $O_K$-basis $(b_j)$ of $\Lambda$ to $(f_i)$. As a $\mathbf Q$-linear map $g$ has determinant $N(\det g)$, so $\det_{\mathbf Z}E=N(\det g)^{-2}\prod_i(h_ir)^2$ on the basis $(b_j,\omega b_j)$, while $\det_KH$ on $(b_j)$ equals $N(\det g)^{-1}\prod_ih_i$. Hence $|\det_KH|=r^{-k}\sqrt{|\det_{\mathbf Z}E|}$ exactly, and $\sqrt{|\det_{\mathbf Z}E|}$ is rational. The sign of $\det_KH$ is $(-1)^q$ by Sylvester's law. Finally $r^{-k}$ is a square when $k$ is even, and $2=N(\tfrac{1+\sqrt{-7}}2)$. ∎

**Lemma 2 (prime support).** Let $L$ be a lattice with a unimodular alternating form $E$, $P$ an idempotent of $\operatorname{End}(L_{\mathbf Q})$ with $E(Px,y)=E(x,Py)$, and $c\ge1$ an integer with $cP(L)\subset L$. Then $\Lambda=L\cap PL_{\mathbf Q}$ is primitive, $E|_\Lambda$ is nondegenerate, and $c\Lambda^\vee\subset\Lambda$, where $\Lambda^\vee=\{x\in PL_{\mathbf Q}:E(x,\Lambda)\subset\mathbf Z\}$. Hence $|\det E|_\Lambda|=[\Lambda^\vee:\Lambda]$ has only prime factors dividing $c$.

*Proof.* $L_{\mathbf Q}=PL_{\mathbf Q}\oplus(1-P)L_{\mathbf Q}$ is $E$-orthogonal, since $E(Px,(1-P)y)=E(x,P(1-P)y)=0$; so $E|_{PL_{\mathbf Q}}$ is nondegenerate. Let $\lambda\in\Lambda^\vee$. For $x\in L$, $cPx\in L\cap PL_{\mathbf Q}=\Lambda$, so $f(x)=E(\lambda,cPx)\in\mathbf Z$. By unimodularity $f=E(y,\cdot)$ for some $y\in L$. But $E(\lambda,cPx)=E(cP\lambda,x)=E(c\lambda,x)$, so $y=c\lambda$ and $c\lambda\in L\cap PL_{\mathbf Q}=\Lambda$. ∎

## 3. Reduction lemmas and the general splitness criterion

**Lemma A (faithful reduction; branch points in $\ker\rho$).** Let $N=\ker\chi$, $\bar G=G/N$, $q:C\to C'=C/N$, and $\chi'$ the faithful character of $\bar G$ inflating to $\chi$. Then (i) $U$ lies in $H_1(C,\mathbf Q)^N$, the transfer $q^!$ maps $U'=e'H_1(C',\mathbf Q)$ isomorphically onto $U$, compatibly with $G$, $T$ and Hodge structures, and $E(q^!x,q^!y)=|N|\,E'(x,y)$. Hence $\delta(G,\chi,\mathbf g)=\delta(\bar G,\chi',\bar{\mathbf g}')$. (ii) If $g_i\in N$, then $C'\to\mathbf P^1$ is unramified over $t_i$; $\bar{\mathbf g}'$ is the tuple of images of the $g_i\notin N$, which generates $\bar G$ and has product 1. The Weil conditions hold for $(\bar G,\chi',\bar{\mathbf g}')$ because they are properties of $U\cong U'$.

*Proof.* $N$ acts trivially on $\rho$ and $\bar\rho$, so on $U$. The transfer (inverse image of cycles in general position) satisfies $q_*q^!=|N|$ and $q^!q_*=\sum_{n\in N}n$, so $q^!$ is an isomorphism onto $H_1(C,\mathbf Q)^N$; each transverse intersection point of two cycles on $C'$ has $|N|$ preimages of the same sign. Under $\mathbf Q[G]\to\mathbf Q[\bar G]$, $e_\chi\mapsto e_{\chi'}$ and $T\mapsto T'$. So $W$ and $W'$ are isomorphic $K$-Hodge structures with Hermitian forms differing by $|N|$, and $\det$ changes by $|N|^6$, a square. (ii): the local monodromy of $C'$ at $t_i$ is the image of $g_i$. ∎

**Lemma B (computing $h_W$).** Suppose $\rho$ has Schur index 1 and $S\le G$ satisfies $\dim\rho^S=1$. Let $a_S=|S|^{-1}\sum_{s\in S}s$ and $V=e\,a_S\,H_1(C,\mathbf Q)$. Then $V$ is a $K$-subspace of dimension $m$, and van Geemen's form of $(U,E|_U,T)$ restricted to $V$ is $c\,h_W$ with $c\in\mathbf Q_{>0}$, where $h_W$ is the Hermitian form of $(B,K,\iota_v^*E)$ up to the factor $h_\rho(v,v)$. In particular $\delta(G,\chi,\mathbf g)=\det_K(H|_V)$ in $\mathbf Q^\times/N(K^\times)$.

*Proof.* $H_U(x,y)=E(x,Ty)+\sqrt{-D}E(x,y)$ is $K$-Hermitian on $U$ by [vG, 5.2(2)], since $E(Tx,Ty)=E(x,-T^2y)=D\,E(x,y)$, and it is $G$-invariant. Fix $w,w'\in W$. The form $(x,y)\mapsto H_U(x\otimes w,y\otimes w')$ is a $G$-invariant sesquilinear form on $\rho_K$. Such forms correspond to $G$-maps from $\rho_K$ to its conjugate dual, which is isomorphic to $\rho_K$ via $h_\rho$, and $\operatorname{End}_G(\rho_K)=K$. So the form equals $\varphi(w,w')h_\rho$ for a unique $\varphi(w,w')\in K$. Thus $H_U=h_\rho\otimes h_W$ with $h_W=\varphi$ Hermitian. Now $\rho(a_S)$ is the $h_\rho$-orthogonal projection onto the line $\rho_K^S=Kv_0$, and $a_S$ acts on $\rho_K\otimes W$ as $\rho(a_S)\otimes1$, so $V=v_0\otimes W$ and $H_U|_V=h_\rho(v_0,v_0)\,h_W$ with $h_\rho(v_0,v_0)\in\mathbf Q_{>0}$. The same computation shows that $\iota_v^*E$ has Hermitian form $h_\rho(v,v)h_W$, so $\delta$ is independent of $v$, and $\det$ of $c\,h_W$ is $c^6\det h_W$. ∎

**Corollary C (prime support for arbitrary $G$; new in this note).** Let $(G,\chi,\mathbf g)$ be a Weil datum with Schur index 1 and $S\le G$ with $\dim\rho^S=1$. Let $c_K=2$ if $D\equiv3\pmod 4$ and $c_K=1$ otherwise. If every prime dividing $c_K|G|$ is the norm of an element of $O_K$, then $B(G,\chi,\mathbf g)$ is split, for every tuple $\mathbf g$ with this property, so on every component.

*Proof.* Let $P=e\,a_S$. It is a self-adjoint idempotent: $e$ and $a_S$ commute, each equals its adjoint, and the coefficient of $g$ in $e$ is $\tfrac d{|G|}\operatorname{Tr}_{K/\mathbf Q}\chi(g^{-1})$, symmetric under $g\mapsto g^{-1}$. These coefficients lie in $\tfrac1{|G|}\mathbf Z$, so $|G||S|P\in\mathbf Z[G]$. By Lemma 2, $\Lambda_V=L\cap V$ has $|\det E|_{\Lambda_V}|$ supported on primes dividing $|G|$. Write $\chi(g^{-1})=a_g+b_g\sqrt{-D}$ with $2b_g\in\mathbf Z$. Then $T=\tfrac d{|G|}\sum_g(-2Db_g)g$, so $|G|T\in\mathbf Z[G]$. It commutes with $P$, hence preserves $\Lambda_V$. Thus $\Lambda'=O_K\Lambda_V$ (with $O_K$ acting through $T$) satisfies $c_K|G|\Lambda'\subset\Lambda_V\subset\Lambda'$, so $[\Lambda':\Lambda_V]$ is supported on primes dividing $c_K|G|$. $\Lambda'$ is a free $O_K$-module of rank 6 (PID), and $E$ is $\mathbf Q$-valued on it. By Lemma 1 (with $(p,q)=(3,3)$, $k=6$), $\det_K(H|_V)\equiv-\sqrt{|\det E|_{\Lambda'}|}=-\sqrt{|\det E|_{\Lambda_V}|}\,/\,[\Lambda':\Lambda_V]$. This positive rational is a product of integer powers of primes dividing $c_K|G|$, each a norm, so $\det_K(H|_V)\equiv-1$. Conclude by Lemma B. ∎

**Lemma D (transport).** If $\varphi:H_1(A_{\rm in},\mathbf Q)\to H_1(A,\mathbf Q)$ is a $K$-linear isomorphism of Hodge structures between polarized sixfolds of Weil type with $E(\varphi x,\varphi y)=c\,E_{\rm in}(x,y)$, $c\in\mathbf Q_{>0}$ (that is, $\varphi^\dagger\varphi=c$), then $\det H_A\equiv c^6\det H_{\rm in}\equiv\det H_{\rm in}$. *Proof.* $H_A(\varphi x,\varphi y)=c\,H_{\rm in}(x,y)$; compare determinants on corresponding $K$-bases. ∎

## 4. Constructions shown split

**4.1 Cyclic covers** (PROVED; counts COMPUTED). For $y^n=\prod_{i=1}^N(x-t_i)^{a_i}$ the new part (primitive characters of $\mu_n$) has $\mathbf Q(\zeta_n)$ acting with rank $N-2$, so it is a sixfold when $\varphi(n)(N-2)=12$. $\mathbf Q(\sqrt{-7})\subset\mathbf Q(\zeta_n)$ iff $7\mid n$, and $\mathbf Q(\sqrt{-2})\subset\mathbf Q(\zeta_n)$ iff $8\mid n$; then $O_K\subset\mathbf Z[\zeta_n]$ acts on $\Lambda_{\rm new}=L\cap e_{\rm new}L_{\mathbf Q}$, where $e_{\rm new}$ is self-adjoint with $n\,e_{\rm new}\in\mathbf Z[\mu_n]$. Lemmas 2 and 1 give $\det_KH\equiv-\sqrt{|\det E|}$ with support in the primes of $n$. Positive-dimensional cases:

| $n$, $K$ | $N$ (family dim.) | exponent multisets | with $K$-signature $(3,3)$ | primes of $n$ | class |
|---|---|---|---|---|---|
| 7, $\mathbf Q(\sqrt{-7})$ | 4 (1) | 18 | 6 | 7 | split |
| 14, $\mathbf Q(\sqrt{-7})$ | 4 (1) | 113 | 65 | 2, 7 | split |
| 8, $\mathbf Q(\sqrt{-2})$ | 5 (2) | 52 | 16 | 2 | split |

Rigid points ($N=3$): $n=28$ is split by the same argument, since $2$ and $7$ are norms. For $n=21$ and $n=42$ (6 and 18 exponent vectors with signature $(3,3)$) the exact lattice computation of §6 gives $\sqrt{|\det E|}=7$ and $448=2^6\cdot7$ respectively, so these are split too. This agrees with Silaev's closed formula [S, Thm A].

**4.2 Pair, bigonal and double-cover Prym constructions** (PROVED, with the identities of the inputs taken from the project's earlier work). Phases Z–AA produced sixfolds from a given one by (a) the *pair construction*, which passes from a tetragonal cover to its curve of unordered pairs of sheets via a correspondence $I$ with $I^\dagger I=2$, and (b) the *bigonal (membership) maps* of the accompanying Phase Y manuscript, with $J^\dagger J=2$ on the relevant part. By Lemma D both transport the class, so they cannot turn a split input into a nonsplit output. (c) A Prym of an étale double cover compatible with a $\mu_n$-action is cut out by a self-adjoint idempotent with denominator dividing $2\operatorname{rad}(n)$. For $n\in\{7,14\}$ (resp. $8$) every such prime is a norm, so Lemmas 2 and 1 give split. The identities $I^\dagger I=2$ and $J^\dagger J=2$ are not re-derived here.

**4.3 Frobenius group $F_{21}$** (PROVED, all components). $F_{21}=\langle a,b\mid a^7=b^3=1,\ bab^{-1}=a^2\rangle$ has two irreducible 3-dimensional representations $\rho,\bar\rho$ with $\mathbf Q(\chi)=\mathbf Q(\sqrt{-7})$; $\dim\rho^{\langle b\rangle}=1$, so the Schur index is 1. Exactly two branch types give a Weil datum (COMPUTED): six points of order 3 (a 3-dimensional family, $g(C)=22$), and two points of order 7 in distinct classes plus three of order 3 (a 2-dimensional family, $g(C)=19$). Here $3\mid|G|$ is inert, so Corollary C does not apply.

**Proposition.** For every $F_{21}$-cover of $\mathbf P^1$ whose $\rho$-part is a Weil datum, $B$ is split.

*Proof.* The class sum of $\{a,a^2,a^4\}$ acts on $U$ by $\eta=(-1+T)/2$, which satisfies $\eta^2+\eta+2=0$, so $O_K=\mathbf Z[\eta]$ acts on $\Lambda=L\cap U$. The orthogonal complement of $U$ is $H_1(C,\mathbf Q)^{\mu_7}$ ($\mu_7=\langle a\rangle$), because the other irreducible representations are trivial on $\mu_7$. In a unimodular lattice a primitive sublattice $\Lambda$ and $\Lambda^\perp$ have isomorphic discriminant groups: both are isomorphic to $L/(\Lambda\oplus\Lambda^\perp)$ via the two projections. For $M=q^!H_1(C/\mu_7,\mathbf Z)\subset L^{\mu_7}$ one has $E|_M=7E'$ with $E'$ unimodular and $7L^{\mu_7}\subset M$, because $q^!q_*=\sum_{g\in\mu_7}g$ acts as 7. So $|\det E|_{L^{\mu_7}}|$, and hence $|\det E|_\Lambda|$, is a power of 7. $\Lambda$ is free of rank 18 over $O_K$ and $H_U=h_\rho\otimes h_W$ has signature $(9,9)$. Lemma 1 gives $\det_KH_U\equiv-7^j\equiv-1$, since $7=N(\sqrt{-7})$. But $\det_KH_U=\det(h_\rho)^6\det(h_W)^3\equiv\det h_W$ modulo squares. ∎

**4.4 All groups of order at most 168** (COMPUTED, with Lemma A, Lemma B and Corollary C PROVED).

*Scope.* Every datum $(G,\chi,\mathbf g)$ with $|G|\le168$, any irreducible $\chi$ with $\mathbf Q(\chi)=K$, faithful or not, and branch points anywhere, including points whose monodromy lies in $\ker\rho$. By Lemma A its class is the class of a datum with $\chi$ faithful and every $g_i\notin\ker\rho$, on a group of order at most 168. A faithful $\chi$ with values generating $K$ forces $7\mid|G|$ for $\mathbf Q(\sqrt{-7})$ (conductor 7) and $8\mid|G|$ for $\mathbf Q(\sqrt{-2})$ (conductor 8). So it suffices to scan every `SmallGroup(n,i)` with $n\le168$ and $7\mid n$ (203 groups), resp. $8\mid n$ (3 727 groups). For each faithful $\chi$ with $\mathbf Q(\chi)=K$ (conjugate pairs once), the scan lists every multiset of nontrivial classes with $m=6$ and $m^{1,0}(\rho)=3$.

*Realizability, exactly.* The number of tuples in given classes $C_1,\dots,C_r$ with product 1 is $\frac{\prod|C_j|}{|G|}\sum_\psi\frac{\prod_j\psi(C_j)}{\psi(1)^{r-2}}$ (Frobenius). The number that also generate $G$ is $\sum_{H\le G}\mu(H,G)\,N(H)$ (Hall's Möbius inversion over the subgroup lattice), where
$$N(H)=\frac1{|H|}\sum_{\psi\in\operatorname{Irr}H}\psi(1)^{2-r}\prod_j\sum_{h\in H\cap C_j}\psi(h)$$
counts product-one tuples inside $H$. A datum is realizable iff this count is positive. Then one generating tuple is found by search: random, then exhaustive with $g_1$ fixed. Checks: brute-force counts agree with the formula on every datum with $\prod_{j<r}|C_j|\le30\,000$ (518 data for $\mathbf Q(\sqrt{-7})$, 10 001 for $\mathbf Q(\sqrt{-2})$), and 20 random tries never succeed on a datum of count 0.

*Classes.* (a) *Direct*: on an explicit cell structure of $C$ built from $\mathbf g$, the script computes an integral basis of $H_1(C,\mathbf Z)$, the intersection form (checked antisymmetric and unimodular), the deck matrices (integral, form-preserving), $P=e\,a_S$, $V$ ($\dim_{\mathbf Q}V=12$ checked), $T$ on $V$ ($T^2=-D$ checked), van Geemen's $H$, and $\det_KH|_V\in\mathbf Q$. Splitness ($-\det_KH|_V\in N(K^\times)$) is decided by Hilbert symbols. This uses one tuple per realizable branch datum. (b) *Corollary C*, when every prime of $c_K|G|$ is a norm; this covers all tuples. As a check, the first 20 realizable data of each such character were also computed directly.

*Results.*

| $G$ (SmallGroup id) | $K$ | $\chi(1)$ | Weil data | realizable | method | split / computed |
|---|---|---|---|---|---|---|
| $C_7\rtimes C_3$ [21,1] | $\sqrt{-7}$ | 3 | 12 | 5 | direct | 5/5 |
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

The 17 characters of degree 4 are on [64,41], [64,46], [64,152], [64,258], [96,120], [128,134], [128,137] (one each) and [128,91], [128,141], [128,142], [128,962], [128,2023] (two each). Totals: $\mathbf Q(\sqrt{-7})$: 3 767 Weil data, 173 realizable, 129 computed, **all split**, 44 excluded. $\mathbf Q(\sqrt{-2})$: 127 043 Weil data, 1 596 realizable, 113 computed in full and 1 397 decided by Corollary C (328 of them also computed), **all split**, 86 excluded. No direct computation contradicted Corollary C.

*Exclusions (PROVED).* Three characters have Schur index 2: [168,21] and [168,23] over $\mathbf Q(\sqrt{-7})$, and [96,123] over $\mathbf Q(\sqrt{-2})$. Then $\rho$ is not realized over $K$, Lemma B does not apply, and the $\chi$-part is $U_0^3$ for a rational representation $U_0$ whose endomorphism algebra is a quaternion division algebra over $K$, rather than $\rho_K\otimes W$. *Certificate:* take $S$ with $\dim\rho^S=2$. If the simple component of $\mathbf Q[G]$ were $M_d(K)$, the self-adjoint part of $e\,a_S\mathbf Q[G]a_S$ would be all $h_\rho$-self-adjoint endomorphisms of the $K$-plane $\rho_K^S$. It would contain a rank-one projection, with eigenvalue gap $(\lambda_1-\lambda_2)^2=2\operatorname{tr}(b^2)-\operatorname{tr}(b)^2=1$. That gap is an explicit positive definite ternary rational form in the coordinates of $b$ (the $a_S$-coordinate drops out); it diagonalizes over $\mathbf Q$ to $8x^2+12y^2+12z^2$ for [96,123] and to $\tfrac{28}9(x^2+y^2+z^2)$ for [168,21] and [168,23]. Adding $-w^2$ gives a quaternary form that is anisotropic over $\mathbf Q_3$, resp. $\mathbf Q_2$ (for [96,123]: modulo 3, $2x^2\equiv w^2$ forces $3\mid x,w$, then $3\mid y,z$). So no such projection exists, the index is not 1, and since the Schur index divides the multiplicity $\dim\rho^S=2$ of $\chi$ in the rational character $\operatorname{Ind}_S^G1$, it is 2. For [96,123] this **disagrees** with wedderga 4.10.5, whose `SchurIndexByCharacter` returns 1. Its own component description `[1, NF(8,[1,3]), 24, [[2,11,0],[2,17,12]], [[0]]]` decomposes as $(-1,1)_K\otimes(3,-1)_K$, and $(3,-1)_K$ is ramified at the two places over 3, which agrees with the certificate.

*Earlier, restricted search.* Phase AC ran the same enumeration only on groups with an inert prime dividing $|G|$ and a further "survivor" filter, with random witnesses. It left 377 data with a positive product-one count and no witness. The exact count above shows that **none of the 377 is realizable**: all their tuples generate proper subgroups. Every realizable survivor reduces by Lemma A to one of the faithful data in the table.

## 5. Not covered

1. Groups of order above 168, and fields other than $\mathbf Q(\sqrt{-7})$, $\mathbf Q(\sqrt{-2})$.
2. The three Schur-index-2 characters above: 44 realizable data over $\mathbf Q(\sqrt{-7})$ and 86 over $\mathbf Q(\sqrt{-2})$. Their $\chi$-parts carry a quaternion algebra over $K$; their Hodge groups and exceptional classes were not studied.
3. Other components: for the directly computed characters ($\mathbf Q(\sqrt{-7})$ apart from $F_{21}$; QD16 and GL(2,3) are also covered by Corollary C) the class was computed for one generating tuple per branch datum. Braid orbits with the same branch datum, that is other connected families, were not computed.
4. Covers of curves of positive genus, non-Galois covers of $\mathbf P^1$, and abelian covers in the sense of generalized Pryms.
5. Polarizations other than the one induced from $JC$. This is irrelevant to the algebraicity of Weil classes once one split polarization exists, but it means "nonsplit for every polarization" is never tested here.
6. Hodge groups of the families: not computed. If smaller than $SU(3,3)$, there are Hodge classes beyond the Weil classes, and nothing is said about them.
7. Specializations (CM points) inside the families are covered by the family statements only insofar as they are members; no separate CM analysis was done beyond the rigid cyclic points of §4.1.

## 6. Validation against known nonsplit families

Silaev [S, Thm B(2), Table 1] (*unrefereed*) lists thirteen cyclic families over $\mathbf Q(\sqrt{-3})$ that are nonsplit for every polarization: $y^{18}=x(x-1)^4(x-t)^4$, and twelve families $y^6=\prod_{i=1}^8(x-b_i)^{a_i}$. The method of §4.1, an exact lattice computation on a triangulated model with Lemma 1 for $O_K=\mathbf Z[\zeta_3]$ ($k=6$ even), reports **nonsplit for all thirteen** (COMPUTED). For $n=18$: $\sqrt{|\det E|}=72=2^3\cdot3^2$, so $\det_KH\equiv-2$, as in [S]. For the twelve $n=6$ families: $\sqrt{|\det E|}\in\{18,24,32,72,96,288\}$, always with $v_2$ odd. Since $2$ is inert in $\mathbf Q(\sqrt{-3})$, odd $v_2$ means nonsplit. The pipeline of §4.4 has the same self-test: the family $(1,1,1,3,4,4,5,5)$, as a $\mathbb Z/6$-datum with $S=1$, gives $\det_KH|_V=-18432=-2^{11}3^2$, nonsplit. This checks Lemma 1, the homology and intersection computation, and the norm test on cases where the answer is *nonsplit*; the split verdicts above are therefore not an artefact of a method that cannot detect nonsplitness.

## 7. Open questions

1. Are Lemma 1 (determinant and lattice discriminant) and Corollary C in the refereed literature? None of the fetched sources states them.
2. For the $\mathbf Q(\sqrt{-7})$ groups with $3\mid|G|$ (where Corollary C fails), is there a structural reason for splitness, such as a gluing argument at 3 like §4.3 for $C_2\times F_{21}$, $S_3\times F_{21}$, $C_7\rtimes(C_3\times D_8)$, $D_8\times F_{21}$ and $\mathrm{PSL}(3,2)$?
3. What are the Hodge groups and exceptional classes of the 12-dimensional quaternionic factors of [168,21], [168,23] and [96,123]?
4. Do groups of order above 168, or the components not computed (§5.3), give a nonsplit Weil sixfold over $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$? Corollary C says where *not* to look: the order must have a prime factor inert in $K$ (3, 5, 13, … for $\sqrt{-7}$; 5, 7, 13, … for $\sqrt{-2}$).
5. Is the wedderga Schur index for [96,123] an error in its local-index computation for bicyclic algebras?

## 8. Review record

To be filled after the blind review (AD.3).

## 9. Computations

All computations were run on 2026-12-19 with GAP 4.14.0 (SmallGroups library), wedderga 4.10.5 and python-flint 0.6.0, from scripts in the project repository: cyclic covers and $F_{21}$ types `ab-realize.py`; Silaev validation `ac-validate.py`; the AC search `ac2-search.g` and `ac2-disc.py`; the exact decision on its 377 data `ad1a-unverified.g` with `ad1a-post.g`; the full scan `ad1b-faithful.g` with `ad1-lib.g`; Schur-index certificates `ad1b-noS.g`, `ad1b-p96.g`; classes `ad1b-disc.py`; aggregates `ad1b-summary.py`; group names `ad1b-names.g`. Exact commands are in each script header. Commits: `9dc4ffb` (AB), `f094005` (AC.1), `5d6cec9`, `c35893c` (AC.2), `42240f1` (AD.1).

## References

All retrieved 2026-12-19.

- **[Ca]** L. Candelori, *The Chevalley–Weil formula for orbifold curves*, SIGMA 14 (2018), 071. https://sigma-journal.com/2018/071/sigma18-071.pdf — refereed.
- **[M]** E. Markman, *Secant sheaves and Weil classes on abelian varieties*, arXiv:2509.23403v2 (https://arxiv.org/html/2509.23403v2); Crossref lists it as Proc. ICM 2026, Vol. 3, pp. 586–602 (DOI 10.1137/25M1803796).
- **[M2]** E. Markman, *Cycles on abelian 2n-folds of Weil type from secant sheaves on abelian n-folds*, arXiv:2502.03415v2 (https://arxiv.org/abs/2502.03415v2) — *unrefereed* (no published version found in a Crossref query).
- **[S]** A. Silaev, *Discriminants of Weil structures on cyclic covers and families of non-split abelian sixfolds of Weil type satisfying the Hodge conjecture*, Zenodo record 25101941, preprint dated 2026-12-11 (https://zenodo.org/api/records/25101941) — *unrefereed*.
- **[vG]** B. van Geemen, *An introduction to the Hodge conjecture for abelian varieties*, in *Algebraic cycles and Hodge theory*, Lecture Notes in Math. 1594, Springer, 1994 (https://sites.unimi.it/vangeemen/cime.pdf) — published lecture notes.
