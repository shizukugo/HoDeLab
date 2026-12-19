# M112 · The simultaneous complete-intersection colon

Let $X\subset\mathbf P^b$, $b=2n+r$, be a smooth complete intersection of $r\ge1$ equations $F_i$ of degrees $d_i$, $n\ge2$, over $\mathbf C$. Write $H$ for the hyperplane, $d_0=\min d_i$, and $S$ for the homogeneous coordinate ring of the projective space. Use the full open of smooth tuples in $\bigoplus_i S_{d_i}$, not the quotient by changes of generators. Let $0\ne\alpha\in H^{2n}_{\rm prim}(X,\mathbf Q)$ have type $(n,n)$. Write $W$ for the actual tangent at a general smooth point of one reduced marked branch through the input and $c$ for its codimension. Assume that $a\ge1$ satisfies

$$ 2a<d_0,\qquad (n-1)d_0+\sum_i d_i\ \ge\ b+1+a.\tag{1}$$

Then for a **single general tuple** $u_i\in S_{d_i-a}$ the space

$$H_a=\{g\in S_a:(g u_i)_i\in W\}$$

is independent of the tuple and equals the zero section plus all degree-$a$ equations on whose intersection with $X$ the class is supported. Moreover for $Z=X\cap V(H_a)$ reduced, the marking is supported modulo $\mathbf QH^n$ on $Z$ and $H_a=I(Z)_a$. Thus $\dim S_a/H_a\le c$. For a fourfold, $c<\binom{a+b}b$ suffices for a rational algebraic representative on the supplied input; for arbitrary $n$, $\dim Z\le n+1$ at general points suffices. No individual defining equation is held fixed.

## 1. Apply mixed-ambient support to the Cayley hypersurface

Let $E=\bigoplus_i\mathcal O(d_i)$ and $\pi:Y=\mathbf P(E^\vee)\to\mathbf P^b$ parametrize lines of functionals. Put $D=\mathcal O_Y(1)$, so $\pi_*D=E$ in line bundle notation, and also use $H$ for its pullback from the base when referring to the hyperplane class. The equation $\sum y_iF_i=0$ defines $\widehat X$ of dimension $2p=2(n+r-1)$. It is smooth: off $X$ the fiber derivative is nonzero along the fiber hyperplane, and over $X$ the $dF_i$ are independent. Conversely failure of regularity at a common zero gives a singularity of the Cayley equation. The parameter spaces agree. Set $A=aH$, $B=D-aH$. The bundles $D,B,D-2A$ are very ample: their pushforwards are split with all summands of positive degree, and fiberwise linear sections separate both horizontal first jets and distinct fibers as well as vertical directions.

The canonical bundle formula gives

$$K_Y+pD=(n-1)D+(\sum d_i-b-1)H.$$

After subtracting $A$ all coefficient degrees over the base are nonnegative by (1). Global generation follows, and $S(B)M(pD-A)=M((p+1)D-2A)$: factor any fiber monomial of degree $n$ by a fiber coordinate in it, then use polynomial multiplication on the base in the two nonnegative degrees. This uses the symmetric-power splitting, not global generation alone.

For $k>0$ all positive cohomology of $\Omega_Y^j(kD)$ vanishes. Filter by the relative cotangent sequence. On a projective fiber the bundle $\Omega_{Y/\mathbf P^b}^v(kD)$ is acyclic for $1\le k\le v$; for $k>v$ only direct image in degree zero remains, a Schur functor of $E$ of weight $k$, by the Euler resolution and Bott's formula. As $E$ splits, each weight summand is a line bundle of degree at least $kd_0>0$. The tensor product with the corresponding base forms has no higher cohomology by Bott on the base. This proves the residue hypothesis of [M111](vi-mixed-ambient.md).

## 2. A split map of marked variations, not just a count of Betti numbers

Let $C=\pi^{-1}X$, $q:C\to X$, $j:C\hookrightarrow\widehat X$. For $r=1$ these are identities. The Gysin operator $j_*q^*$ has type $(r-1,r-1)$ and admits the retraction $(-1)^{r-1}q_*j^*$, since

$$0\longrightarrow N_{C/\widehat X}\longrightarrow q^*(E|_X)\longrightarrow D|_C\longrightarrow0,$$

and the top Chern class of the normal has integral $(-1)^{r-1}$ on a projective $(r-1)$-fiber. These maps are algebraic on the entire smooth family, hence horizontal for flat transport. The Gysin image of $j_*q^*\alpha$ in $Y$ is the flat pullback of the Gysin image of $\alpha$ in $\mathbf P^b$, which is zero by primitivity. Thus this is an evanescent marking. The two inverse-on-image maps show that the two **actual** local marked loci coincide, including at special periods. The period schemes need not be reduced.

By M111 the claimed colon equality holds on $Y$, where $S(A)=S_a$ and $S(B)=\bigoplus S_{d_i-a}$. Supported classes modulo ambient on $\widehat X$ restrict via $j^*$ and the proper push along $q$ to supported classes modulo ambient on $X$: apply the maps over the open complement of the common equations and use proper base change there. The $Y$ part becomes a multiple of $H^n$ because it is a polynomial in $D,H$ and $E$ splits. On a single nonzero cut $g$ the omitted ambient class is supported there too by $[g=0]|_X=aH$. Conversely any class supported on that cut remains Hodge on the subsystem $F_i+gS_{d_i-a}$ by the constant support and rational Gysin-lift argument of M111. This proves the asserted recovery statement; no set-theoretic equality between a base on $Y$ and the base on $X$ is needed.

## 3. Activity at the input

The codimension bound forces a nonzero $g$ by rank-nullity. The limiting equation along the reduced branch cannot contain $X$ since $a<d_0$ and the homogeneous ideal of the complete intersection has no entry in degree $a$. Support specializes by compact cycles off the limiting divisor. For $n=2$ resolution and $(1,1)$ supply the actual cycle on it. In the general sufficient range $\dim Z\le n+1$, the same support argument gives rational combinations of images from degrees two and zero on resolutions at the general fiber; use the relative countable proper cycle argument to specialize the algebraicity, not a presumed constancy of the recomputed special-fiber base.

**Scope.** This is an actual-codimension, mixed-deformation existence theorem, not the assertion that any given tuple has such a small-codimension branch. When all degrees are equal and grow, the fraction from $a=\lfloor(d_0-1)/2\rfloor$ is asymptotically $1/(r2^{2n+r})$ in the affine tuple space, not $1/32$ independently of $r$. For very uneven degrees the minimum can be restrictive. No inverse Lefschetz assumption on a moving complete intersection is used.
