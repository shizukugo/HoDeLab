# M75 · Binary cylinder: signed polarization, horizontal residue and actual poles

Take $X=V(F)$ smooth with $F=G(x)+M(x,y,y')N(x,y,y')$ as in §1, $\Sigma=V(G)\subset\mathbf P^3$, and $d\ge6$. The degree bound keeps the holomorphic part used in §3 nonzero. Smoothness of $\Sigma$ follows from that of $X$: after the vertex test in §1 the intersection $M=N=0$ projects finitely and surjectively onto the base by §2, and a critical point of $G$ would lift to a critical point of $F$. Throughout, $I$ means annihilation of the **functional**, i.e. testing all complementary numerators, with the actual period normalization of [PS1](iv-period-square.md). This proof, by FiveFano and independently checked by FiveHodge, is included in detail to distinguish the actual second-pole calculation from a Jacobian-ring substitution.

**The cylinder theorem holds for arbitrary $M,N$, including singular and nonreduced incidences, provided $d\ge6$ and $1\le k\le d-1$.** The resulting transfer is a scaled polarized embedding, and for every nonzero primitive rational Hodge class $b$ on $\Sigma$,
$$
\boxed{
 (T_M b,T_M c)_X=-k(d-k)(b,c)_\Sigma,\qquad
 I_X(T_M b)=(M,N,I_\Sigma(b)).
}
$$
There is also a direct proof of the required actual second-period identities.

The qualification $k<d$ matters. For $k=d,\ N=1,\ M=y^d+(y')^d$, with smooth $G$, the hypersurface is smooth but the entire transfer is zero on primitive cohomology.

## 1. The correspondence, including scheme multiplicities

Write $\ell=d-k$, $A=\mathbf C[x_0,\ldots,x_3]$, $S=A[y,y']$. Let $h,H$ denote the hyperplane classes on $\Sigma,X$.

Smoothness of $X$ forces $M_0=M(0,y,y')$ and $N_0=N(0,y,y')$ to have no common projective zero: at such a point $F$ and all its partials vanish. Since both degrees are positive, both binary forms are nonzero and coprime.

Consider the incidence
$$
Z=\mathbf P_\Sigma(\mathcal O_\Sigma(-1)\oplus\mathcal O_\Sigma^2)
 \subset \Sigma\times\mathbf P^5
$$
in the lines convention, parameterizing pairs $([u],[v:y:y'])$ with $v\in\mathbf C u$. Its projections are $p,f$, and $\xi=f^*c_1(\mathcal O(1))$. Set
$$
\Gamma_M=V_Z(f^*M),\qquad \Gamma_N=V_Z(f^*N).
$$
These are Cartier divisors relative to $\Sigma$: on every plane fiber their restrictions have nonzero leading binary forms $M_0,N_0$. In particular they are flat families of plane curves with their scheme multiplicities. Both are contained in $\Sigma\times X$, since there $G(v)=0$. They define Chow correspondences of codimension three and maps $T_M,T_N:H^2(\Sigma)(-1)\to H^4(X)$.

There are two Chow identities:
$$
\begin{aligned}
 \Gamma_M+\Gamma_N&=H^3+hH^2+h^2H, \tag{1}\\
 {}^t\Gamma_N\circ\Gamma_M&=k\ell\,\Delta_\Sigma. \tag{2}
\end{aligned}
$$
For (1), on $Z$ the pulled-back equation of $X$ is $MN$. The class of $Z$ is the top Chern class of the rank-three universal quotient on $\Sigma\subset\mathbf P^3$, twisted by the external hyperplane bundle on $\mathbf P^5$. Its Chern classes before twisting are $1,h,h^2$. Cartier restriction gives (1).

For (2), the scheme-theoretic fiber product of the two correspondences over $X$ avoids $v=0$ by coprimality. Hence both directions are uniquely determined and coincide. The intersection in $\Sigma\times X\times\Sigma$ is the diagonal lift of $V(G,M,N)$, finite of degree $k\ell$ over $\Sigma$: in each plane fiber the two forms have no common point at infinity, so have no common curve component, and Bézout gives length $k\ell$.

There is no hidden transverse-smoothness assumption here. Off the vertex, each correspondence is the graph over a Cartier divisor in $X$ of the direction morphism to the smooth $\Sigma$. These graph embeddings are regular, and the two pulled-back embeddings meet in the expected codimension. Their defining regular sequences concatenate to a regular sequence in the smooth triple product. Thus the intersection cycle is the fundamental cycle of their scheme intersection, including its multiplicities, by the [proper-intersection Tor formula](https://stacks.math.columbia.edu/tag/0AZ7). Pushforward proves (2).

Also,
$$
\int_X T_M(b)H^2=k\int_\Sigma b h,
$$
since $p_*\xi^3=h$. Hence $T_M$ preserves primitiveness with the indicated twist. By (1), $T_N=-T_M$ on primitive cohomology. Applying (2) proves
$$
\int_X T_M(b)T_M(c)=-k\ell\int_\Sigma bc
$$
for all primitive classes. This proves injectivity and exact polarization, not merely nonvanishing of transported Hodge classes.

In fact the primitive Chow projector $\pi_\Sigma$ satisfies
$$
\pi_\Sigma\,{}^t\Gamma_M\Gamma_M\,\pi_\Sigma=-k\ell\,\pi_\Sigma.
$$
Indeed (1) is ambient on the $\Sigma$-side and (2) is a Chow identity. This gives a motivic splitting.

## 2. Two algebraic facts about the Jacobian rings

Put
$$
R_G=A/J_G,\quad R_F=S/J_F,\quad
 K=(J_G,M,N)\subset S,\quad B=S/K,\quad
 D=\det\frac{\partial(M,N)}{\partial(y,y')}.
$$
The polynomial $D$ has degree $d-2$.

**Freeness.** The ring $S/(M,N)$ is graded free over $A$, with homogeneous basis lifted from any basis $e_\nu$ of
$$
\mathbf C[y,y']/(M_0,N_0).
$$
Indeed the combined sequence $x_0,\ldots,x_3,M,N$ is irrelevant-primary. The lifts generate by graded Nakayama, and the Hilbert series
$$
\frac{(1-t^k)(1-t^\ell)}{(1-t)^6}
$$
gives equality of dimensions in every degree. Consequently
$$
B=\bigoplus_\nu R_G(-\deg e_\nu)
 \quad\text{as an }R_G\text{-module}. \tag{3}
$$
The basis degrees lie between zero and $d-2$, with the degree-zero summand occurring once.

**Linkage.** There is an injection
$$
B(-d+2)\xrightarrow{\ \cdot D\ }R_F,\qquad
 \operatorname{im}=\operatorname{Ann}_{R_F}(M,N). \tag{4}
$$
Both $J_F$ and $K$ are complete intersections of six generators: smoothness handles $J_F$; for $K$, the four $G_i$ force $x=0$ and then $M_0,N_0$ have no common projective zero. Express the six $F_i$ in the ordered generators $G_0,\ldots,G_3,M,N$. The coefficient matrix is block triangular, with identity upper-left block and lower-right block
$$
\begin{pmatrix}N_y&M_y\\N_{y'}&M_{y'}\end{pmatrix},
$$
so its determinant is $-D$.

The comparison of the Koszul resolutions for $R_F\twoheadrightarrow B$ induces multiplication by this determinant on top Ext. It is injective because $\operatorname{Ext}^6_S(-,S)$ is exact contravariantly on finite-length modules, by the Koszul resolution of the residue field and a composition series. This proves injection in (4). The image lies in the stated annihilator, whose dimension equals $\dim B$ by the perfect Gorenstein pairing on $R_F$. In particular,
$$
(J_F:D)=K. \tag{5}
$$

## 3. The transfer on residue spaces

Work over the open parameter space of triples $(G,M,N)$ with both hypersurfaces smooth. The preceding relative Cartier construction is flat over this base and gives a relative cycle. Its fiberwise cohomological maps are horizontal and respect Hodge filtrations. Thus their graded maps commute with the Higgs maps, including for changes of either factor with $G$ fixed.

By the Griffiths residue identifications, write the first two maps as
$$
\phi:(R_G)_{d-4}\longrightarrow(R_F)_{2d-6},\qquad
 \psi:(R_G)_{2d-4}\longrightarrow(R_F)_{3d-6}.
$$
The multiplication description and polarizations are recalled in [Voisin, Theorem 0.5](https://arxiv.org/pdf/2004.09310#page=3). In the unscaled pole convention the derivative of a pole of order $j$ is multiplication by $-j$ times the varying denominator polynomial.

Varying $N$ freely by $U\in S_\ell$ keeps $G$ fixed. Consequently for every $p\in A_{d-4}$,
$$
MU\phi(p)=0\quad\text{in }R_F.
$$
It follows that $M\phi(p)=0$: an element of a graded Artinian Gorenstein ring killed by all degree-$\ell$ polynomials is zero if its degree plus $\ell$ does not exceed the socle, by splitting complementary monomials in the perfect pairing. Here $3d-6<6d-12$. Varying $M$ gives $N\phi(p)=0$ as well.

By (4), write uniquely
$$
\phi(p)=D\Phi(p),\qquad \Phi(p)\in B_{d-4}.
$$
Now vary $G$ by $v\in A_d$ keeping both factors fixed. Higgs compatibility gives
$$
\psi(vp)=2Dv\Phi(p). \tag{6}
$$
The factor two comes from comparing the surface’s pole one with the fourfold’s pole two.

In fact $\Phi(p)=c p$ for one scalar $c\ne0$. If $x_i p=x_j q$, apply (6) with the two degree-$d$ multipliers $x_i u,x_j u$ for arbitrary $u\in A_{d-1}$. Injectivity of (4) gives
$$
u(x_i\Phi(p)-x_j\Phi(q))=0\quad\text{in }B.
$$
In each component of (3) the parenthesis has degree at most $d-3$, and its product with $u$ has degree at most $2d-4$, below the $R_G$ socle $4d-8$. Perfectness therefore kills the parenthesis itself. Its degree is below the degree $d-1$ of the generators of $J_G$, so these are actual polynomial equalities componentwise.

For a basis element of degree $e$, the corresponding component map $L:A_{d-4}\to A_{d-4-e}$ thus preserves $x_i p=x_j q$. On monomials the fractions $L(p)/p$ agree across every one-variable exchange. This graph of monomials is connected. The common fraction has denominator dividing all degree-$(d-4)$ monomials, hence is a polynomial of degree $-e$. It vanishes for $e>0$ and is constant for $e=0$. This proves the claim; nonvanishing follows from the already proved injectivity of $T_M$.

Since products $A_d A_{d-4}$ span $A_{2d-4}$, (6) now gives the full middle-map formula
$$
\boxed{\psi(P)=2c\,DP.} \tag{7}
$$
No assertion about a generic choice of $M,N$ was used.

## 4. Exact period ideal

Let $b\ne0$ be primitive of type $(1,1)$, and let $P_b\in A_{2d-4}$ represent it in the graded residue space. By the middle cup-product formula and the perfect Jacobian pairing,
$$
I_\Sigma(b)=(J_G:P_b),\qquad
 I_X(T_M b)=(J_F:DP_b).
$$
See [Kloosterman, Proposition 4.9](https://arxiv.org/html/2104.14845v2#S4.Thmtheorem9), or [Villaflor Loyola, Proposition 5](https://arxiv.org/html/1812.03964v4#Thmprop5). The scalar in (7) is irrelevant to these ideals.

By (5) and freeness,
$$
\begin{aligned}
 I_X(T_M b)&=(K:P_b)\\
 &= (M,N)+(J_G:P_b)S\\
 &=\boxed{(M,N,I_\Sigma(b))}.
\end{aligned}
$$
In particular the Hilbert series of the period algebra is exactly
$$
\operatorname{Hilb}_{S/I_X}(t)
 =\operatorname{Hilb}_{A/I_\Sigma}(t)
   \frac{(1-t^k)(1-t^\ell)}{(1-t)^2}.
$$

The Hodge-type qualification here is necessary for the **actual** period convention of PS1. For a real primitive $b$ not of type $(1,1)$, its transfer has nonzero $(1,3)$-part. If both $M,N$ belonged to its actual middle period ideal, so would $F_y$. Pole reduction
$$
2\lambda_a(F_y U)=\int_a\operatorname{Res}\frac{(\partial_yU)\Omega}{F^2}
$$
would annihilate all pole-two tests, since differentiation from $S_{2d-5}$ onto $S_{2d-6}$ is surjective. This contradicts that nonzero $(1,3)$-part. The cohomological transfer and its graded formula hold without a Hodge restriction.

## 5. The actual second-period test needed for the converse

Put $s=3d-6$, $a=T_M b$, and let $\mu_a$ be the **actual** next pole period of PS1.

For every $U\in S_\ell$, vary $N_t=N+tU$, leaving $G,M$ fixed. The class $a_t=T_M b$ is flat on the resulting smooth neighborhood. Formula (7) and the ideal calculation hold at every point there, with the same $I_\Sigma(b)$. Hence for each fixed homogeneous $g\in(M,I_\Sigma(b))$ of degree $j\le s$ and every $R\in S_{s-j}$,
$$
0=\left.\frac{d}{dt}\right|_0\lambda_{a_t}(gR)
   =-3\mu_a(MUgR).
$$
Products $UR$ span the indicated full polynomial space. Since $I_\Sigma(b)$ is generated in degrees at most $2d-3$, below $s$, this proves
$$
\boxed{\mu_a((M^2+MI_\Sigma(b))_{s+d})=0.}
$$
Interchanging the factors gives the analogous $N^2+NI_\Sigma(b)$ vanishing.

Finally differentiate $\lambda_{a_t}(N_tR)=0$ for $R\in S_{s-\ell}$. The numerator now varies, giving
$$
0=\lambda_a(UR)-3\mu_a(MNUR).
$$
Again products span all $S_s$, so
$$
\boxed{3\mu_a(MNQ)=\lambda_a(Q)\qquad(Q\in S_s).}
$$
These are identities of the genuine successive pole functionals, with no arbitrary reduced representatives. They give exactly the second-period tests in the intended converse.
