# Discriminant 148: no double pair-sum collision

**Verdict.** In the actual IX.150 family, all fifteen unordered sums of *distinct* branch points are distinct over the geometric generic point, hence also on a nonempty open of the labelled base. The proposed hyperelliptic obstruction works. There are two possible lifts of a residual line to a free line modulo $\pi^2$, and they require different contradictions. In particular, one should not infer incompatible shears merely from the existence of the third inertia and a square of a simple inertia.

## 1. Inputs and symmetries

Use IX.150 (`research/proofs/ix-bitangent-return.md`) §3, (4)–(5), and IX.150d (`research/reviews/ix-theta-adjacent-ref.md`) §§2, 5–8. Over $k=\mathbf C(s)$ the branched double cover $\tau:C\to B$ has genera $4,1$, a rational origin on $B$, degree-three covering bundle $\eta$ and reduced branch set $X=\{a_i,b_i:1\le i\le3\}$. The splitting field $L=k(B[2])$ has group $S_3$ acting simultaneously on both triples. The Prym $P\subset JC$ is isomorphic over $k$ to the principally polarized threefold $A$ up to a possible sign twist, with the **induced** polarization on $P$ given relative to the principal one by $\mu=2/\pi^2$, of type $(1,1,2)$. Here $E=\mathbf Q(t)$, $t^3-t^2-3t+1=0$, $O=\mathbf Z[t]$, $\pi=4+t-t^2$, $d_0=5+4t+t^2$, $(2)=(\pi)^3$, and $\operatorname{End}^0_{\bar k}P=E$ is totally real with trivial Rosati. We use only the original base for the exclusion; an additional moving deck twist does not alter $X$.

First rule out reflections **without assuming they move all six points**. A nonidentity automorphism $h$ of $B$ preserving $X$ and $\eta$ cannot occur: identifying the bundles matches the two defining sections up to a constant, which has a square root geometrically, giving a lift to $C$ commuting with the deck involution. Its polarized action on $P$ is $\pm1$ since $u^\dagger u=1$ in the totally real field. Thus its projective action on the anti differentials is trivial. Their map is $C\to B\hookrightarrow\mathbf P^2$ via $|K_B\otimes\eta|$, which embeds $B$ (degree three); hence $h=1$.

The geometric translation subgroup preserving $X$ acts freely, so its order divides six. If even it has a unique element of order two, fixed by Galois, contrary to $B[2](k)=0$. If divisible by three it has an element of order three, whose translation preserves $\eta$ by degree three, also impossible. Thus there is at most one reflection $z\mapsto c-z$ preserving $X$, since two give a translation. Such a reflection would descend to $k$; it preserves $\eta^2=\mathcal O_B(X)$, so the difference of its pullback of $\eta$ and $\eta$ is rational two-torsion and zero. This excludes the reflection. In particular three disjoint pairs with one sum are impossible. The no-three condition alone would not exclude a reflection with two or four fixed branch points. For example on a general elliptic curve take $B[2]\cup\{p,-p\}$ with $p$ nontorsion: the three nonzero two-torsion sums each occur twice, the eight cross edges and the remaining edge are single, the single graph is connected with triangles, and negation preserves the set. The arithmetic and the lift argument above matter.

## 2. A candidate collision necessarily gives a cubic pencil

Suppose two different edges have the same sum $S$. They are disjoint by cancellation and are the only edges with that sum. Their individual stabilizers in $S_3$ coincide: fixing one fixes $S$ and hence the other. If the stabilizer is trivial, both are off-diagonal edges $a_i b_j$, $i\ne j$. They are in one regular orbit, so the element taking one to the other must interchange them and be an involution. Disjointness forces it to exchange $i,j$. The two edges are $a_i b_j,a_j b_i$ and the two unused letters are $a_k,b_k$ for the third index $k$ (here an index, not the ground field). If the individual stabilizer has order two, the edges are two of $a_i a_j,b_i b_j,a_k b_k$ fixed by the same transposition. The whole triple of these edges is the resulting partition into pairs, including the unused pair. The sum stabilizer has order two in either case: in the second case it contains the individual stabilizer with index at most two, and $S_3$ has no subgroup of order four. Thus $S$ defines a degree-two pencil over exactly the cubic field $K=L^{\langle(ij)\rangle}$; the origin realizes it by $|0_B+S|$. In both cases the three-pair partition contains **exactly one** matching pair $a_k b_k$.

## 3. Normalized bigonal construction, including exceptional fibres

Write $p:B\to\mathbf P^1_K$ for this pencil. On the ordinary locus form the four choices of one lift to $C$ above each of the two points of a $p$-fibre. This finite étale set and simultaneous reversal $\delta$ descend by their intrinsic description. Take smooth projective normalizations $H$ and $D=H/\delta$ with maps to the pencil line. The local cycle calculations on choices and complementary classes give the following ramification defects:

| event | permutation on choices | defect on $H,D$ |
|---|---|---|
| ordinary unpaired upper branch | flip one bit, two swaps | $2,1$ |
| lower branch only | exchange the sides, one swap | $1,0$ |
| common upper and lower branch | side exchange with one flip, a four-cycle | $3,1$ |
| two upper branches over one ordinary value | flip both bits, two swaps | $2,0$ |

Indeed at a lower branch the square of a small loop runs once around the corresponding point of $B$ on both sides, so the exchange has even flip parity for lower branching alone and odd parity at a common branch. These are all possibilities: a degree-two ramified fibre cannot contain another point. If one of the two unused letters is an ordinary upper branch, its flip and the conjugate by a side-exchanging loop generate both flips. Otherwise there is a four-cycle. Thus $H$ and $D$ are geometrically connected. With $m$ unused letters at common branches, the totals are $(2-m)(2,1)+(4-m)(1,0)+m(3,1)+2(2,0)=(12,2)$. Riemann–Hurwitz gives $g(H)=3$, $g(D)=0$. In particular $H$ is geometrically hyperelliptic over the cubic base, even if the genus-zero quotient is not identified with a split line over $K$. No genericity of the other fibres or unnormalized model is required.

Let $J:JC\to JH$ be membership incidence via the normalized flag and $\sigma$ the deck involution of $C/B$. On ordinary fibres the product of incidence with its transpose, on the $C$ side, has diagonal 2, opposite same-side entry 0, and other-side entries 1. Hence $J^\dagger J=1-\sigma$ modulo the all-ones term factoring through the line, and so exactly on the Jacobian. The adjoint uses canonical principal polarizations. Write $g:H\to\mathbf P^1$ for the four-sheet map. On divisors one has
\[
                   J\tau^*x=g^*p(x)\qquad(x\in B).
\]
This is equality of effective degree-four divisors on the ordinary locus and extends by the morphisms to the symmetric power (the normalized flag maps are finite flat over smooth curves). In particular $J$ kills $\tau^*JB$. For a colliding pair $x,y$ with ramification points $R_x,R_y$ the two divisors $2J R_x,2J R_y$ coincide with the same fibre of $g$. Cancelling on **divisors** gives $J(R_x+R_y)=g^*p(x)$. Thus $J$ kills the class $[R_x+R_y-\tau^*N]$ for any degree-one class with $2N\sim x+y$ on $B$; these are geometric classes, not extra field extensions of the incidence.

For $j=J|_P$, the composition identity gives $j^*\lambda_H=2\lambda_P$. Consequently $j$ is an isogeny of degree $\sqrt{2^6\cdot4}=16$ and $\ker j\subset P[2]$ by $J^\dagger J=2$ on $P$. It contains $\ker\lambda_P=\tau^*JB[2]=A[\pi]$. In the symplectic module $V=P[2]/\ker\lambda_P$ of IX.150d §8 (even subsets of $X$ modulo complements, pairing by intersection parity), the image $W$ of $\ker j$ has dimension two and contains the two colliding pair classes just computed. They are independent and their sum is the unused pair class. Thus $W$ consists of zero and precisely the three classes of the partition in §2.

## 4. The lattice and the exact form

Put $\mathcal O=O\otimes\mathbf Z_2$, $\mathcal L=T_2P$ in the principal identification, and $M=\mathcal L/2\mathcal L$. Here $\mathcal L$ is free of rank two over $\mathcal O$ with unimodular alternating $\psi$ and principal pairing $\pm\operatorname{Tr}(\psi/d_0)$. We have $V=M/\pi^2M=\mathcal L/\pi^2\mathcal L$ with pairing induced by $\pm\operatorname{Tr}(\mu\psi/d_0)$. The plane $\pi V$ is isotropic since $\pi^2\mu=2$, and it is the standard simple binary $S_3$-module. In the subset description, choose the unique representative even on both triples. This writes $V$ as the orthogonal sum of the two standard planes, each nondegenerate. The unique invariant simple isotropic plane is their diagonal: each projection must be nonzero, hence an isomorphism, and the equivariant automorphism of a standard plane is unique since $S_3=\mathrm{GL}_2(\mathbf F_2)$. This diagonal is precisely zero and the matching pair classes (use complements).

It follows that $W\cap\pi V$ has dimension one. The image of $W$ in $V/\pi V$ is also a line. Multiplication by $\pi$ identifies this quotient with $\pi V$, and both $\pi W$ and $W\cap\pi V$ must be the unique line in $\pi V$ fixed by the sum stabilizer of order two. Therefore $W$ is a free line over $\mathcal O/\pi^2$, generated by any of its primitive members. This step is necessary: a binary isotropic plane by itself need not be such a line.

Identify the rational Tate modules by $j$. Then $T_2JH$ corresponds to $\frac12\Lambda$, where $\Lambda\subset\mathcal L$ is the inverse image of $W$ modulo $\pi^2$. Indeed, the quotient by $\mathcal L$ is $\ker j$ under the usual identification $\frac12\mathcal L/\mathcal L=P[2]$. For a primitive lift $f_1$ generating the line and any $f_2$ with $\psi(f_1,f_2)=1$,
\[
                \Lambda=\mathcal O f_1+\pi^2\mathcal O f_2.
\]
In the coordinates $(x,y)\mapsto (xf_1+\pi^2yf_2)/2$ on the actual target lattice, its principal pairing is exactly
\[
 \pm\operatorname{Tr}\big((xy'-x'y)/d_0\big),
 \qquad \text{since } (2\mu)\pi^2/4=1.
\]
In particular there is no unspecified unit in the coefficient. Quadratic twists contribute only scalar signs, invisible modulo two on this lattice too.

## 5. The dyadic constraint from the product of the three inertias

Use the untwisted monodromies $T_i z=z-\psi(w_i,z)w_i$ of IX.150 §3, with $h=\psi(w_1,w_2)$ a unit and $w_3=\pi u$ primitive after division by $\pi$. Choose $e_1=w_1,e_2=w_2/h$ so $\psi(e_1,e_2)=1$, and write $u=a e_1+b e_2$. Modulo $\pi^2$, $T_1,T_2$ are the two constant binary elementary matrices (their parameters are $-1,h^2$), and $T_3=1$ there. Their generated image is the constant $\mathrm{SL}_2(\mathbf F_2)$. In particular conjugation can take either simple axis to any specified nonzero residual vector by a matrix constant modulo $\pi^2$.

The product $T_3T_2T_1$ has trace $-1$ by its order-three polynomial and determinant one. Multiplying the matrices gives
\[
             h^2+\pi^2(h^2a^2+b^2-h^2ab)=3.             \tag{1}
\]
Write $h\equiv1+h_1\pi$, $a\equiv a_0+a_1\pi$, $b\equiv b_0+b_1\pi$ modulo $\pi^2$, with binary coefficients. Since $v_\pi(2)=3$, $h^2\equiv1+h_1\pi^2\pmod{\pi^4}$. The bracket in (1) has constant term one because $(a_0,b_0)\ne0$, and linear coefficient $a_1b_0+a_0b_1$. Since $3\equiv1+\pi^3\pmod{\pi^4}$, we get
\[
                 h_1=1,\qquad a_1b_0+a_0b_1=1.         \tag{2}
\]
Thus the two simple axes have different scalar amplitudes modulo $\pi^2$ after being moved to the same residual vector. Also the constant and linear coefficient vectors of $u$ are independent, a property preserved by every conjugating matrix above. In particular a conjugate of $u$ reducing to $e_1$ has second coordinate $\pi$ modulo $\pi^2$, not zero.

## 6. No invariant quadratic refinement on the target

By taking a Galois conjugate of the hypothetical collision, suppose the residual line of $W$ is $\mathbf F_2 e_1$. The monodromy over $K$ is the preimage of its order-two stabilizer in the residual $S_3$: indeed the action on $V/\pi V$ identifies with that on $A[\pi]\simeq JB[2]$, and the sum has exactly this stabilizer. Conjugates in the full group may be used whenever the **resulting element** belongs to that preimage. Passing to an open for the tower does not lose any of these elements, since deleting points surjects on the former fundamental group. Equivalently one may restrict the Galois representation to $G_K$. Sign twists of the generators have no effect below.

Take $f_2$ to be a conjugate of $u$ reducing to $e_2$; scale $f_1$ by a unit to have $\psi(f_1,f_2)=1$. Use $R=\mathcal O/2=\mathbf F_2[\pi]/(\pi^3)$ and $\ell(z)=\operatorname{Tr}(z/d_0)\bmod2$. Perfect trace duality gives $\ell(\pi^2)=1$ (otherwise the socle pairs trivially with all of $R$). A quadratic refinement on $JH[2]$ in §4 coordinates has the form
\[
         q(x,y)=n(x)+m(y)+\ell(xy)
\]
with binary linear functionals $n,m$ on $R$. A hyperelliptic genus-three curve supplies an invariant such refinement: its unique geometric $g^1_2$ is a theta characteristic since twice it is canonical, and the Riemann–Mumford parity refinement is equivariant. Only the invariant geometric class is needed, not a descended bundle or a point on $D$.

For an axis $w=c f_1+d f_2$ the matrix on $\Lambda$ is
\[
        \begin{pmatrix}1+cd&-\pi^2c^2\\d^2/\pi^2&1-cd\end{pmatrix}.       \tag{3}
\]
The conjugate of $T_3$ with axis $\pi f_2$ is a lower shear of parameter one. Invariance on $(x,0)$ forces
\[
             m(x)=\ell(x^2),\qquad m(\pi)=1,\quad m(\pi^2)=0.        \tag{4}
\]
Now there are only two cases for the line of $f_1$ modulo $\pi^2$ in the original $e$-basis.

* **Constant line.** If $f_1$ has second coordinate zero modulo $\pi^2$, take another conjugate $u'$ of $u$ reducing to $e_1$. By (2), $\psi(f_1,u')\equiv\pi\pmod{\pi^2}$. For $w=\pi u'$ in (3) the diagonal reduces to one, the upper entry to zero and the lower to $\pi^2$ in $R$. This shear on $(1,0)$ would force $m(\pi^2)=\ell(\pi^2)=1$, contradicting (4).

* **Nonconstant line.** The second coordinate of $f_1$ is $\pi$ modulo $\pi^2$. Use $w=w_1$ and $w=g w_2$ with $g$ a monodromy word taking $e_2$ to $e_1$ modulo $\pi^2$. Both transvections fix the residual line and so occur over $K$. In the $e$-basis their axes are $e_1$ and $(1+\pi)e_1$ modulo $\pi^2$, by (2). In the $f$-basis write $c\equiv1+C\pi\pmod{\pi^2}$ and $d\equiv\pi+D\pi^2\pmod{\pi^3}$: the latter follows from $d=\psi(f_1,w)$, and the coefficients $C$ for the two axes are opposite since $c=\psi(w,f_2)$. In (3) the first column modulo two is
  \[
              (1+\pi+(C+D)\pi^2,\ 1+D\pi^2)^t.
  \]
  Applying invariance first to $(\pi,0)$ gives $n(\pi^2)+m(\pi)+\ell(\pi^2)=0$, i.e. $n(\pi^2)=0$. Applying it to $(1,0)$ then gives
  \[
     0=n(\pi)+m(1+D\pi^2)+\ell(1+\pi+C\pi^2)
       =n(\pi)+\ell(\pi)+C.
  \]
  The two values of $C$ are incompatible. The unknown second-order coefficient $D$ cancels completely.

Neither case allows any invariant refinement, even before asking for even parity. This contradicts the hyperelliptic pencil of §3 and eliminates the alleged collision. The use of the cubic field, rather than simply splitting all six points, is essential to the second case. The proof concerns identical sums in the function field, not sporadic coincidences at special values of $s$, and does not assert separation from the doubled-point sums $2x$.
