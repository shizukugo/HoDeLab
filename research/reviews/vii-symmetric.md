# VII.23 — Equal factors, symmetric escape

**Verdict.** The proposed argument is valid for the **symmetric projection** of the whole finite-stratified image, with both the rational period and its polarization fixed. It uses neither a generic period nor a classification of Hodge groups. The surviving symmetric part is zero or the line of the identity. With Zarhin one can also classify the possible entire, unsymmetrized images (§4).

## 1. The integral filtration

Work over the equal-block family, where the two primitive local systems have a common identification. For an original projected Hodge image $U\subset T\otimes T$, put $W=(1+\tau)U/2$, not necessarily $U\cap\operatorname{Sym}^2T$. Take the orthogonal projector $P$ **onto this new image**, on the full tensor space. It is not in general $(1+\tau)P_U/2$. On a connected stratum $W$ is a flat rational Hodge subbundle. The tensor polarization is nondegenerate on $W$; its orthogonal is also flat and Hodge. Thus there is an integer $c>0$ clearing $P$ on the full integral tensor system throughout that stratum: clear it at one fiber and transport. Take a common multiple on the finite list. Restricting an original family to literal equal pairs and restratifying is harmless. Arbitrary pointwise identifications of different factors would not supply this relative symmetrizer.

Give $e,M_0,f$ weights $-1,0,1$ and the full tensor basis the sum weights. This is a **lattice-scaling filtration**, not a Hodge grading. Write $L_k$ for the fixed integral span of basis tensors of weight $k$. Then $M_n^{\otimes2}=\bigoplus_{k=-2}^2 n^kL_k$. In fixed tensor coordinates a matrix entry of $P$ from weight $a$ to $b$ belongs to $n^{b-a}\mathbf Z/c$. All entries have absolute value at most one common $B$ because $P$ is an orthogonal projection for the **fixed positive Hodge metric** (cup product itself is indefinite). For example use the maximum product of the norms of a fixed basis vector and a dual basis functional. Hence for $n>cB$ all entries with $b>a$ vanish. In particular $P$ preserves the negative part of the filtration, and its intersection with $\operatorname{Sym}^2T$ is exactly

$$F=e\odot e^\perp=\mathbf Qe^2\oplus(e\odot M_{0,\mathbf Q}),\qquad u\odot v=(u\otimes v+v\otimes u)/2.$$

This proof on the full ordered tensor basis avoids any parity convention in the integral symmetric square.

## 2. Killing the negative piece and propagating the eigenline

Let $z$ generate $H^{2,0}(S)$. Every nonzero rational $v\in T$ satisfies $(v,z)\ne0$: otherwise, by reality, $v$ would be rational primitive $(1,1)$, excluded by Picard rank one. Every rational element of $F$ is a single $e\odot v$. Its pairing with $z\otimes z$ is $(e,z)(v,z)$, nonzero if $v\ne0$. Since $W^{0,4}=0$, this proves $W\cap F=0$, hence $P(F)=0$.

Identify a tensor $u\otimes v$ with $x\mapsto(u,x)v$. Symmetric tensors become cup-self-adjoint matrices. For $b\in W$, self-adjointness of $P$ and $P(F)=0$ give

$$0=(b,e\odot v)=(be,v)\quad(v\perp e).$$

Therefore $be=\lambda(b)e$ for all rational $b\in W$, with $\lambda(b)\in\mathbf Q$, and for all $b\in W_{\mathbf R}$ by scalar extension. An individual rational $b$ need **not** be a Hodge endomorphism. Rather, the circle $h(t)$ preserves $W_{\mathbf R}$ under conjugation, since $q$ is circle invariant. Thus $b h(t)e=\lambda(t)h(t)e$ for every $t$. The scalar is continuous: apply any fixed functional taking value one on $e$ to $h(t)^{-1}b h(t)e$. It lies in the finite spectrum of the fixed $b$, so is constant on the connected circle and equals $\lambda(b)$. One must not divide by $(e,e)$, which is zero.

Write $e=e_0+u$ in $H^{1,1}_{\mathbf R}\oplus\Pi$, with $\Pi=\langle\Re z,\Im z\rangle_{\mathbf R}$. Here $u\ne0$, and the circle fixes $e_0$ and rotates $u$ through the whole circle in $\Pi$. Differences of the orbit vectors span $\Pi$. Hence $d=b-\lambda(b)I$ kills $\Pi$. For every rational $x$, $(dx,z)=(x,dz)=0$ by self-adjointness and rationality of $\lambda(b)$. The same absence of primitive rational $(1,1)$ classes gives $dx=0$, so $b=\lambda(b)I$. This proves $W\subset\mathbf QI$.

**Pointwise quantitative version.** For any rational symmetric Hodge subspace with no extremes not contained in $\mathbf QI$, its orthoprojector cannot preserve $F$. Some nonzero entry goes from $a<0$ to $b\ge0$. Thus the least denominator $c_n$ of its projector on $M_n^{\otimes2}$ satisfies $c_n\ge n/B$, whether or not a family was specified. The absolute Gram determinant of its saturated lattice also clears this projector by the adjugate, so obeys the same lower bound. No optimal exponent or effective threshold in the geometric degree follows without further information.

## 3. Limits and sharpness

* The diagonal identity is a flat symmetric Hodge line available on every equal pair, and is algebraic on the K3 square. It cannot be excluded by the hypotheses. All trace-free symmetric tensors are orthogonal to every surviving image, not merely the rational Hodge endomorphisms among them. This does not prove nonalgebraicity of any individual class.
* For the symmetric result the real assumption on $T$ is the absence of rational $(1,1)$ vectors in a K3-type Hodge structure. The same proof works on the genuine transcendental part at higher Picard number if the stated integral hyperbolic splitting is available; it does not work on the entire primitive part containing divisor classes. E.g. a fixed rational $(1,1)$ vector in $M_0$ supplies a nonscalar persistent tensor $v^2$. Moving the period as well as the lattice would require a uniform metric estimate not supplied here.
* The flip-antisymmetric subvariation $\bigwedge^2T$ itself has no extreme types and has integral-projector denominator at most two for every $n$. It prevents inferring disappearance of the entire unsymmetrized packet. Being an admissible abstract subvariation is not a proof that a given divisor or cylinder realizes it. The results for finite-type detector families use the bounded lists of whole images and the componentwise/horizontal reductions of VII.9, not an arbitrary sequence of independently chosen projectors.

## 4. Optional sharpening: all or nothing in the alternating part

In the present rational rank $21$ one can sharpen ‘the alternating part is uncontrolled’ to **it is eventually either zero or the entire alternating square**. This step, unlike the symmetric proof, uses [Zarhin, *Hodge groups of K3 surfaces*](https://doi.org/10.1515/crll.1983.341.193); see also [Huybrechts, Ch. 3, Thms. 3.7 and 3.9](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). For the simple polarized $T$, its endomorphism field $E$ is totally real because its degree divides the odd rank. Its degree is $1,3$ or $7$: the real block carrying the positive period plane has dimension at least two and relative rank is odd. Over $\mathbf C$ the Hodge group has Lie algebra $\bigoplus_i\mathfrak{so}(V_i)$ for the embeddings of $E$, with $T_{\mathbf C}=\bigoplus_i V_i$ orthogonal and $\dim V_i=21,7$ or $3$ respectively.

For $U^-=(1-\tau)U/2$, its Hodge projector $P_-$ has the same denominator and metric properties, with its own fixed common denominator. It preserves $F^-=e\wedge e^\perp$ for large $n$. The complex alternating square is multiplicity free:

$$\bigwedge^2 T_{\mathbf C}=\bigoplus_i\bigwedge^2V_i\;\oplus\;\bigoplus_{i<j}V_i\otimes V_j.$$

The summands are inequivalent nontrivial irreducibles; each exterior square is the adjoint for the corresponding simple odd orthogonal Lie algebra, including $\mathfrak{so}_3$. So $P_-$ acts by bits $a_i,b_{ij}=b_{ji}$ on these respective summands. Write $e=\sum e_i$; **every** $e_i$ is nonzero because a nonzero coordinate of $e$ in an $E$-basis stays nonzero under every embedding. Choose $x_i\in V_i\cap e_i^\perp$ not proportional to $e_i$, possible in dimension at least three. Then $e\wedge x_i\in F^-_{\mathbf C}$ and

$$P_-(e\wedge x_i)=\left(a_ie_i+\sum_{j\ne i}b_{ij}e_j\right)\wedge x_i\in e\wedge T_{\mathbf C}.$$

Modulo the line $\mathbf Ce$, its two factors must be dependent, so the vector in parentheses belongs to $\mathbf Ce+\mathbf Cx_i$. Its $i$-component and the independence of $e_i,x_i$ force it to be $a_ie$; comparison of $j$-components gives $b_{ij}=a_i$ for every $j\ne i$. Applying this at each $i$ makes all bits equal (with a single block there is just one bit). Thus $U^-=0$ or $\bigwedge^2T$. As no alternating constituent is trivial, a Hodge subspace in $\mathbf QI\oplus\bigwedge^2T$ cannot be a nontrivial graph to the scalar line. The **whole flat no-extremes image** has exactly the four allowed forms $0,\mathbf QI,\bigwedge^2T,\mathbf QI\oplus\bigwedge^2T$ for large $n$; no claim that all are attained by specific geometric tests. In particular a whole test with rank $<210$ or $h^{3,1}<19$ has eventually only a possible scalar projection. This additional dichotomy is not asserted for arbitrary pointwise subspaces selected inside a flat alternating image.
