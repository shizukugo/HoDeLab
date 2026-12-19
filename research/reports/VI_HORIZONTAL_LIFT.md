# Intrinsic cofactor recovery from a truncated ideal and two residues

DihedralReview, on the notation of [M91](VI_REVERSE_DETERMINANT.md). Sections 1–2 do not assume a matrix. Sections 3–4 supply shorter finite recognition on a rank-open subset; the final polynomial identities must actually hold.

**Two stronger elimination results are available.** First, the mixed moments force the entire relative Gulliksen–Negård resolution shape and the canonical lift of its syzygies under weaker assumptions than proposed. Second, on a nonempty intrinsic rank-open condition containing general matrices for every $N\ge6$, the determinant presentation can be recovered by linear algebra and eigenspace decompositions, uniquely up to constant row/column operations and transpose. No existential search over linear matrices is needed on that open.

## 1. The relative resolution shape is automatic

Put $d=2e\ge6$, $N=2n+2$, $s=N(e-1)$, $h=d-1$, $J=(q_1,\ldots,q_{N-4})$ a regular sequence of degree $e$, $R=S/J$, $T=S/I$. Assume
$$
(I/J)_{<h}=0,\qquad \Phi((JI^2)_{s+d})=0,
$$
and the moment matrix $\Theta_{ab}=H_a(q_b)$ is invertible. Here
$$
\Phi(q_a f\,\cdot)=\lambda(H_a(f)\,\cdot)
$$
gives the degree-$-e$ $S$-linear maps $H_a:I\to T$ by the M77 descent.

Normalize these maps by $\Theta^{-1}$; call the resulting maps $D_a$, so $D_a(q_b)=\delta_{ab}$.

**Then $T$ has finite projective dimension over $R$.** Indeed, at an intermediate quotient $Q=S/(q_1,\ldots,q_{a-1})$, write $I'$ for the image of $I$. The map
$$
T(-e)\longrightarrow I'/q_aI',\qquad 1\longmapsto q_a
$$
splits by $D_a$. If $T$ has finite projective dimension over $Q$, so does $I'$. As $q_a$ is regular on $Q$ and $I'$, reducing a finite free resolution of $I'$ modulo $q_a$ resolves $I'/q_aI'$. Its direct summand $T(-e)$ therefore has finite projective dimension over $Q/(q_a)$. Induct from $S$. This is the elementary mechanism behind [Dao, Lemma 4.1](https://arxiv.org/pdf/math/0701884#page=12).

Now $R$ is four-dimensional Gorenstein and $T$ is Artinian Gorenstein. Its minimal $R$-resolution is self-dual of length four, with last shift
$$
s-a(R)=N(e-1)-((N-4)e-N)=2d.
$$
Minimality and the absence of residual generators below $h$ force the middle three shifts to be exactly $d-1,d,d+1$. Indeed the second shift is bounded below by $d$ and above by $d$ by duality; the neighboring bounds follow similarly. The Hilbert numerator is consequently
$$
1-mt^{d-1}+(2m-2)t^d-mt^{d+1}+t^{2d}.
$$
Its second derivative at one forces $m=d^2$. Thus all the GN Betti numbers and shifts follow; one need not assume even generation in degree $d-1$.

Conversely, if the residual ideal is already known to be generated in degree $h$ with linear first syzygies, invertibility of $\Theta$ follows from the moments. A left-kernel vector would give a combination $H'$ descending to $I/J\to T$. Its generator values have degree $e-1$, and its linear relations degree $e<h$, so it lifts to a degree-$-e$ map $I/J\to R$. But $\operatorname{Hom}_R(I/J,R)=R$ by grade four. Therefore $H'=0$, contradicting $H_a(F_j)=\partial_jq_a$ and independence of the $q_a$.

## 2. Canonical horizontal lift and exact syzygy lifting

For every residual generator represented by $p\in I_h$, set
$$
p^\circ=p-\sum_a q_aD_a(p).
$$
The $D_a(p)$ have degree $e-1$, so their representatives are unique. This gives a canonical space $U\subset I_h$ independent of the chosen representatives, and $P=(U)$.

A lifted linear syzygy $z$ satisfies
$$
\sum_i l_{zi}p_i^\circ=\sum_a q_a C_{za}.
$$
Applying $D_a$ shows $C_{za}\in I_e=J_e$, so its defect is a constant linear combination of $q_aq_b$.

Every linear second syzygy lifts literally as a relation between the columns $z$, since its coefficients in the composed matrix have degree two, strictly below $e$. Applying these relations to the defects gives linear syzygies on the $q_aq_b$. There are none: use $\operatorname{gr}_J S=(S/J)[Q_1,\ldots,Q_{N-4}]$.

Finally, the coefficient contractions of the third differential span the entire second generator space. Otherwise a nonzero constant covector lies in the kernel of its transpose, hence in the image of the preceding transpose by dual exactness, impossible by minimality. Consequently **all defects vanish**.

Lift the self-dual resolution using these columns and their duals. This is a complex over $S$, exact modulo $J$. Successive graded Nakayama and the homology sequence for each regular element prove exactness over $S$, and that $J$ is regular on $S/P$. In particular $P$ is canonically recovered as a perfect grade-four Gorenstein ideal.

The determinant candidate itself is also canonical:
$$
\boxed{\Delta=F-\tfrac12 q^t\Theta^{-1}q,\qquad
\partial_j\Delta\in U.}
$$
This follows immediately from $H_a(F_j)=\partial_j q_a$. Thus even the singleton-gradient-space hypothesis from the previous problem is unnecessary here.

## 3. A linear tensor test recovering the matrix

Form the intrinsic quadratic kernel
$$
K_\Delta=\ker\big(\operatorname{Sym}^2U
\longrightarrow S_{2d-2}/\Delta S_{d-2}\big).
$$
Equivalently compute it using only the linear presentation: if $Z\subset U\otimes S_1$ is the syzygy space and $C\in U\otimes S_1$ represents $\Delta$, use the target
$$
(U\otimes S_h)/(Z S_{d-2}+C S_{d-2}).
$$

For any determinant presentation, Jacobi's complementary-minor identity puts the Segre quadrics in this kernel. On the testable locus
$$
\boxed{\dim K_\Delta=\binom d2^2,}
$$
they must be the entire kernel.

Recover the tensor factors as follows:

1. Compute by linear equations
   $$
\mathfrak g=\{X\in\operatorname{End}(U):X\cdot K_\Delta\subseteq K_\Delta\}.
$$
2. For Segre quadrics this is $\mathfrak{gl}_d\otimes1+1\otimes\mathfrak{gl}_d$. Indeed the dual infinitesimal action sends each nonzero decomposable tensor into the tangent space at that tensor; testing elementary tensors and sums of two row or column vectors forces the two-factor form.
3. Split $[\mathfrak g,\mathfrak g]$ into its two simple ideals by the centroid, computed as the commutant of its adjoint action. For the required tensor it is $\mathbf C^2$.
4. Adjoin scalars to one simple ideal, obtaining a matrix algebra $A\simeq M_d$ acting on $U$ with multiplicity $d$. A general element gives $d$ eigenspaces of dimension $d$; the one-dimensional corners $E_{ii}AE_{11}$ transport a basis of the first eigenspace to the others. This produces a matrix $Z=(p_{ij})$ of the recovered generators.
5. Verify the Segre quadrics, then solve the **linear** equations $BZ=\Delta\,1_d$ for a matrix of linear forms. Verify $\det B$ is proportional to $\Delta$ and the cofactor span is $U$.

These are necessary and sufficient tests on the displayed kernel-dimension locus. The tensor factors are intrinsic up to interchange, so any successful presentation is unique up to the stated equivalences.

## 4. Why the kernel condition holds generically, including six variables

Let $B:V\to W$ be a linear matrix with both spaces of dimension $d$. It suffices that
$$
\operatorname{codim}\{\operatorname{corank}B\ge k\}\ge2k
\quad(k\ge2)
$$
whenever nonempty. General matrices satisfy this since the generic codimensions are $k^2$.

On $\mathbf P^{N-1}\times Y$, $Y=\mathbf P(V)\times\mathbf P(W^\vee)$, consider the incidence $B(x)v=0,\ wB(x)=0$. It is the zero scheme of a rank-$2d-1$ bundle $\mathcal O(1)\boxtimes E$, where
$$
0\to V\otimes L_w\to E^\vee\to L_v\otimes Q_w\to0
$$
uses tautological lines and quotient. The corank bounds give expected dimension and dense corank-one locus on every component. Hence the Koszul resolution is exact, with no embedded components.

Restriction of $(2,2)$-forms on $Y$ to this incidence is injective. The required Koszul vanishings are
$$
H^{p-1}\!\left(\mathcal O(-p)\boxtimes\Lambda^p E^\vee(2,2)\right)=0.
$$
Only $p\ge N$ contribute on the first projective space. Filter the exterior power with $a+b=p$; the remaining factors are
$$
\mathcal O_v(2-b)\boxtimes\Lambda^b Q_w(2-a).
$$
For $b\ge3$ the first is acyclic. For $b\le2$, the second's exterior Euler resolution is acyclic except possibly $a=d,b=2$, with cohomology in degree $d-3$. The required degree there is $d+2-N\le d-4$, proving the vanishing.

A quadratic relation on the cofactors modulo $\Delta$ vanishes on the corank-one incidence, where the adjugate is a nonzero multiple of $v\otimes w$. Hence it vanishes on the entire incidence, and by injectivity on the whole Segre variety. This proves precisely the asserted kernel equality.

**Scope:** larger quadratic kernels occur, for example for a sextic matrix involving only four variables: the target has dimension at most $251$, forcing kernel dimension at least $415$, rather than $225$. The new recognition is therefore a complete intrinsic replacement on a genuine generic locus, not a purported classification of every degenerate GN presentation. The horizontal lift and resolution theorem above do not require that genericity.
