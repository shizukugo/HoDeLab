# VII.10 · An integral cost per detecting image

In this statement the two hypotheses on the rational Hodge substructure are separate: $E^{4,0}=E^{0,4}=0$ **and** $(A,E)\ne0$. The elementary estimate below has since been sharpened to $a^2\mid 6D_E$ in the [integral transfer audit](../reviews/vii-discriminant.md); its §§1–2 give the lattice input to [VII.11](vii-spectrum.md).

The flat-stratum statement of [VII.9](vii-unbounded-support.md) has the following pointwise quantitative counterpart. Use its hypotheses at **one** split pair; no analytic family of tests is required. Set $\Lambda_f=h_f^\perp\cap H^2(S_f,\mathbf Z)$ and similarly for $g$, $L=\Lambda_f\otimes\Lambda_g$ with product form. Let $E\subset L_{\mathbf Q}$ be any rational Hodge substructure with no extreme types pairing nontrivially with the isometry tensor $A$. Define $D_E=|\det(E\cap L)|$ for the product form, saturated intersection. The integral primitive generator $a$ in the sextic obeys

$$a^2\quad\text{divides}\quad 16\cdot54\cdot21\cdot19\ D_E.$$

In particular a sequence detecting these lines of unbounded height cannot keep the discriminants bounded, even allowing arbitrary parameter spaces and unbounded degree. This is a cost of the **projected image lattice**, not of the whole source surface or the support divisor. For an actual map to the sextic take $E$ after projection to $P_3$ and inverse transfer.

## Proof

Identify a decomposable $x\otimes y$ with $T(v)=(x,v)y$; the product form becomes $(S,T)=\operatorname{tr}(S^\dagger T)$. The integral determinant of each $\Lambda$ has absolute value two by primitivity of its square-two polarization in the unimodular K3 lattice. The isometry has tensor norm 21. By VII.9 §1 the space is either the line $\mathbf Q A$ or $A(\mathbf Q\,1+\mathfrak{so}(V_f))$. In either case the orthogonal projector $P_E$ has $D_E P_E(L)\subset L$: apply the adjugate of the integral Gram matrix of a basis of $E\cap L$. This Gram matrix is nondegenerate by the orthogonal decomposition (or polarization).

The projected square pairing on a simple tensor is, respectively,

$$ (P_E T,T)=\frac{(Ax,y)^2}{21},\qquad (P_E T,T)=\frac12(T,T)-\frac{19}{42}(Ax,y)^2.$$

Indeed the skew projection is $(T-A T^\dagger A)/2$ and $(A T^\dagger A,T)=(Ax,y)^2$. Thus $19D_E(Ax,y)^2$ is integral on all integral simple tensors, in both cases. Let $n$ be the least common denominator of the entries $(Ax_i,y_j)$ in integral bases. Reducing each fraction shows $n^2\mid19D_E$. Now $nA$ as tensor lies in $L^\vee$ and $4L^\vee\subset L$ since the two discriminant groups have exponent two. Hence $4nA$ is an integral cohomology tensor; the factor four is harmless and not optimized.

To check the scale of the actual return, use $q_i:Y_i\to S_i$ of degree three, $p:W\to Y_f\times Y_g$ the center blowup and $m:W\to X$ the degree-six morphism in [VII.8](vii-hecke.md). Do **not** divide when forming $J=m_*p^*(q_f\times q_g)^*$. It is integral. For the character-three in both slots, $m^*m_*$ acts by six on $p^*(q_f\times q_g)^*(L)$: the intermediate quotient averages the simultaneous deck group, while blowup additions from endpoint curves have trivial remaining rotation and thus zero projection to this character. Equivalently use the exact quotient calculation of [the split motive §2](vii-diamond.md). Consequently $(Jz,Jz)=6\cdot9(z,z)$. The class $J(4nA)$ is a nonzero integral multiple of $a$, giving $a^2\mid16n^2\cdot54\cdot21$ and the assertion.

**Application without Hodge testing on the source.** Given integral matrices for the K3 forms and for any finite-type list of projected topological images as in VII.9, saturate each image inside $L$ by integer linear algebra and take its Gram determinant. The list of determinants is locally constant for these flat images. The bound uses those determinants and never a basis of the source Néron–Severi group or knowledge of the period line in advance. We do not assert a practical algorithm or growth rate in the degree for obtaining all those integral matrices.
