# Quantitative consequences · Q1–Q3

**Informally reviewed proofs; see `../reviews/reduction-review.md`.** Dependencies: N1a–c, N2, N3 of `../proofs/`. Same fixed embedded $X^{2n}$ with $n\ge2$ and asymptotic sequence of nodal sections $D$. Write $S$ for the nonzero support of a link vector, $s=o(d^{n+1})$, and $T$ for the $n$-dimensional part of its degree-$t$ base locus. All constants are uniform, depending on the fixed embedding and the choice of fixed twist $b$ in N2.

## Q1 · Asymptotic degree read from the support

With $E=\deg T$ one has
$$ s=E d^n+O\big(E(E+1)d^{n-1}\big). $$
In particular if $s\le C d^n$ for fixed $C$, then $s/d^n$ is within $O_C(1/d)$ of a positive integer. This is a statement about the number of **nonzero coordinates**, not the number of nodes of the section unless all occur.

First every component $Y$ of $T$ is active. If not, the degree-$q=O(E+1)$ separator $H$ for $Y$ vanishes at all $S\cap Y$ (singular or on other components), without vanishing identically on $Y$. Put $R=S\setminus Y$. Each form of degree $\le t-q$ vanishing on $R$, multiplied by $H$ and padded as necessary, vanishes on $S$. Therefore it vanishes on $Y$. This already excludes $R=\varnothing$ by the constant form. The injective multiplication argument of N1a for $R$ disjoint from $Y$, with $t-q$ replacing $t$, now gives $s\gg d^{n+1}$, impossible. Thus $T\subset D$ by N1c.

Fix such a component $Y$ and use its notation $e,q,H,S_0,G,l,L,M,F,m$ from N1c. Each node of $\Sigma\cap Y$ not in $S_0$ is a zero of $HG$: where $H\ne0$, $Y$ is smooth, and choose the first $N-n$ equations and the $g_i$ general also at all these finitely many points. They cut transversely there, so N1b makes $G$ zero at the corresponding reduced points outside $S_0$. On the blowup the divisor of $HG$ therefore dominates $\sum_{x\in(\Sigma\cap Y)\setminus S_0} F_x$, with $F_x$ the exceptional Cartier divisor at $x$. Intersect with $M^{n-1}$ to give an upper bound $(q+l)e m^{n-1}$ on the latter sum of intersection numbers. Over each point of $S_0$ the number $F_x M^{n-1}$ is one because the point is smooth on $Y$. Consequently
$$ |S_0|\ge F M^{n-1}-(q+l)e m^{n-1}= e m^n-M^n-(q+l)e m^{n-1}\ge e m^{n-1}(m-q-2l). $$
The private smooth sets $S_0$ are pairwise disjoint. Conversely $|\Sigma\cap Y|\le e m^n$ by intersecting $Y$ properly with $n$ general members of $V$ and using positive multiplicities. Sum both inequalities, using $m=d+O(1)$, $q,l=O(E+1)$ and $S\subset T$. This proves Q1. In particular, for every $\epsilon>0$ and all sufficiently large $d$, **every** nonzero relation has at least $(1-\epsilon)d^n$ coordinates: an infinite sequence violating this would be sparse and contradict Q1.

## Q2 · Plane threshold

If $s\le(2-\epsilon)d^n$ with $\epsilon>0$ fixed, eventually $T$ is a single degree-one integral $n$-fold, hence a linear $\mathbf P^n$ (for instance project to a hypersurface as in N1; independent linear equations cut out a degree-one variety). It lies in $D$. All nodes on it are smooth private points of $T$ and by N3 all occur. For any smooth such plane $P\subset X$, the derivative of the equation of $D$ along $P$ is a section of $N^*_{P/X}(d)$. Its zeros are exactly the nodes there and they are transverse by the Hessian block calculation in N3. Thus
$$ s=\int_P c_n(N^*_{P/X}(d)). $$
For $X=\mathbf P^{2n}$ this equals $(d-1)^n$. Hence for fixed $n\ge2$ and sufficiently large $d$, a nodal degree-$d$ hypersurface in $\mathbf P^{2n}$ with nonzero vanishing-cycle relation has at least $(d-1)^n$ nodes. Equality forces a plane; a general section containing a fixed plane realizes it by transversality and Bertini, with nonzero coordinates from the plane. This proves no new HC case on projective space, whose primitive middle cohomology is zero. Compare [Kloosterman, Theorems 1.1, 1.2, 1.4](https://arxiv.org/html/1310.0227v4) for known sharp or conditional results; no claim of priority or an effective threshold in $d$.

## Q3 · Entire small-defect spaces

If the **total** number of nodes is $o(d^{n+1})$, choose a rational relation with maximal support (finite union of proper coordinate hyperplanes cannot cover the relation space). If the space is nonzero it is spanned freely by the $r([Y])$ for the components of the resulting $T$. Indeed every other support is a subset of this maximal one. The monodromy argument of N3 applies to each such vector using the same separators and moving systems: it only needs zero support off $T$ and containment of the components in $D$. The same residual argument applies. Independence follows by looking at a private smooth support point on each component. The vectors generate the integral image as a lattice too, by the unit coordinate there. In particular if the number of nodes is at most $Cd^n$ then eventually the dimension is at most $\lfloor C\rfloor$.

**Scope and challenges.** The estimate is asymptotic for fixed embedding; no change of $X$ with $d$ is permitted. It is invalid to infer that a relation of small support detects a particular primitive class. Ambient projective space already refutes that inference. A large number of nodes also need not produce a relation. No unresolved commutative-algebra conjecture is an input.
