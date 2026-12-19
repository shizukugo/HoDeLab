# M116 · An asymmetric product and inversion of all Lefschetz strings

LinearUpper on [the ambient-converse argument](phase6-mixed-ambient.md). The additional one-cycle obstruction is a mathematical argument, not an assertion of the Lefschetz standard conjecture.

**Verdict: §§2–5 pass.** There is a stronger consequence: the universal asymptotic assertion on a single auxiliary ambient $Z\times Z\times\mathbf P^1$ forces the **full correspondence Lefschetz standard conjecture on $Z$**, including odd cohomology.

### Audit

- **Effective positivity:** Both the Grassmann-bundle canonical formula and diagonal-blowup calculation are correct. In (5), $nD-iL$ is ample for $i\le m$, giving the omitted global generation check. The complete-intersection Euler splitting is valid as a splitting of sheaves of complex vector spaces, which suffices for cohomology. The worst inequality in (6) is indeed $p=n+2$.
- **Individual counterexample:** The ambient correction satisfies $dL\beta=hk^2$ but $\beta\notin LH^2(Y)$. The blowup argument works: weak Lefschetz is injective in degree four upstairs and surjective in degree two on both boundary components, so the quotient by their Gysin images retains injectivity. The semiregularity restriction is surjective by the indicated twisted normal sequence and ambient Serre vanishing. Choose $M$ through the moving $T$ at the general incidence point, then hold it fixed for the subsystem; a globally fixed $M$ would not contain general moving $T$'s.
- **Converse to (7):** Correct. The universal incidence over $Y\setminus T$ is a projective bundle whose relative hyperplane is the parameter hyperplane. Positive powers vanish on the fiber. The residual kernel $\mathbf Q[T]_X$ meets ambient cohomology trivially by the normal Chern-class calculation. [Kollár–Voisin, Theorem 1.2](https://arxiv.org/pdf/2311.04714#page=2) applies exactly in this dimension. The hypothesis must assert algebraicity of the **specified marking** on each low-codimension branch, not merely existence of some algebraic primitive class. Specialization needs a dominating proper cycle component by countability, not an arbitrary convergent sequence of algebraic fibers.
- **Hilbert bound:** The degree divisibility is correct. A shorter proof of the stronger bound projects the integral $k$-fold finitely and birationally onto a hypersurface of degree at least $d$ in $\mathbf P^{k+1}$; hence every polynomial of degree $a_*<d$ survives.
- **Varying ambient:** The vertical codimension and specialization arguments are valid, with the projected-ambient qualification already stated.

For fixed $Y$, call (7) the middle-degree **$A(Y,L)$** assertion on algebraic classes, not the full correspondence conjecture $B(Y)$.

### Stronger inverse from one auxiliary factor

Let $Z$ be smooth projective of dimension $m\ge2$, $L$ very ample. Put
$$
Y=Z^2\times\mathbf P^1,\quad H=L_1+3L_2,\quad M=H+h.
$$
Choose a smooth $D_0\in|L|$ and the single smooth $m$-fold
$$
T=\Delta_{D_0}\times\mathbf P^1.
$$
The proposed converse already forces algebraicity of $M^{-1}[T]$ using just the marked branch containing this $T$, of codimension at most
$$
(d+1)h^0(D_0,4dL)=O(d^m).
$$
Write $M^{-1}[T]=A+hB$. Comparing coefficients gives $HA=\Delta_*L,\ A=-HB$. Thus $\Gamma=-B$ is algebraic and
$$
H^2\Gamma=\Delta_*L.
$$

As a correspondence of degree $-2$, this means
$$
\Gamma L^2+6L\Gamma L+9L^2\Gamma=L.
$$
On a primitive Lefschetz string $v,Lv,\ldots,L^rv$, the unique cohomological solution sends $L^jv$ to $a_jL^{j-1}v$, where
$$
a_j=\frac{1-(-3)^j(1-j/(r+1))
-\frac{j}{r+1}(-3)^{j-r-1}}{16}.
$$
Indeed $a_0=a_{r+1}=0$ and $a_{j+2}+6a_{j+1}+9a_j=1$. Uniqueness follows from hard Lefschetz on $Z^2$, not from any algebraic primitive projector.

For $1\le j\le r$, the middle term has magnitude at least $3^j/(j+1)\ge3/2$, whereas the last has magnitude less than $1/3$. Hence every lowering coefficient is nonzero.

For $i\le m$ and $k=m-i$, the algebraic endomorphism $\Gamma^kL^k$ is therefore invertible on $H^i(Z)$. Its inverse there is a rational polynomial in that endomorphism. Consequently
$$
p_i(\Gamma^kL^k)\Gamma^k
$$
is an algebraic correspondence inverting $L^k:H^i(Z)\to H^{2m-i}(Z)$. This is exactly [the full Lefschetz standard conjecture](https://arxiv.org/html/1002.5011v2#S1).

The asymmetry is useful: equal weights make some lowering coefficients vanish. No algebraicity of a Künneth projector or prior Lefschetz inverse was assumed.
