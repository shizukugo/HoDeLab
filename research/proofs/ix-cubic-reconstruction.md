# IX.114 · Reconstruction by first differences on a repeated-tangent cubic

## 1. Statement

Use the coordinates and marked open in [IX.113](ix-trigonal-tangents.md). Suppose $Q$ is the proper double centre and has a **repeated** tangent. Compare only detecting Picard-one pencils with the *same* marked centre, deck coordinate and positioned rational splitting of the central Jacobian, including the three marked real-embedding planes. Write
\[
 F(x,y)=F(y)+\sum_{i=1}^6 x^i F_i(y),\qquad
 A(x,y)=A(y)+x A_1(y)+x^2 A_2(y),
\]
where the irrelevant $x^3$ term in the pencil generator is set to zero. Normalize $F_1$ in a fixed linear complement to the two shears in IX.113. The following bounds are for the space of possible differences at each row **with earlier rows fixed**. An upper bound zero means actual uniqueness, not infinitesimal rigidity at one point.

| row | plus elliptic line | minus elliptic line |
|---|---:|---:|
| 1 | 1 (zero unless IX.113 (3)) | 1, or 2 in the exceptional case of IX.113 |
| 2 | 2 | 1 |
| 3 | 0 | 0 |
| 4 | 0 | 1 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

In particular in the plus case the first two rows suffice to reconstruct the sextic; in the minus case rows one, two and four suffice. After varying the centres and splittings the closures of the detecting images in degree-two K3 moduli on this open have dimension at most **two** in the plus and ordinary minus cases, **three** in the exceptional minus case. Here 'ordinary minus' refers to the line condition in IX.113, not to distinct tangents at $Q$. No assertion that these bounds are attained is intended.

## 2. Rules for comparing jets

The stable maps of IX.113 agree modulo $s^k$ when the data agree through row $k-1$. Their first difference defines a tangent to a curve with degree-three map, hence a curve class $\xi\in H^1(T_X)$ annihilating $dz\cdot H^0(K_X-2D)$. This follows also by subtracting the gluing maps modulo $s^{k+1}$: the difference is $s^k$ times a vector-field cocycle on $X$ and the map differences give a coboundary after applying $dz$. Products of a first difference with any positive power of $s$ disappear. The same observation for a local marked period map shows that $\xi$ must annihilate every off-block product from the fixed splitting: the two period paths preserve the same flat blocks and their first difference is tangent to that locus. Use flat markings agreeing at the centre, which are unique on a disk. The selected projectors extend there by good reduction and the Hodge condition by continuity. The character of the quadratic paired with $\xi$ must be $-k$ modulo three by the action on $s$.

For rows $k\ge3$ put $p=\Delta F_k$ of degree at most $6-k$. The perturbation of the central equation
\[
                 B=z^6+2A z^3-J=0
\]
is $-z^k p$. If $\xi=0$, compare on the trivial curve: the variation of $z$ is a section of $\mathcal O(2D)$, spanned by $1,z,z^2$. Indeed $h^0(2D)=3$: by Riemann–Roch the residual dimension is two, given by the two eigenforms $z^{-1}\kappa,z\beta_0$ vanishing twice on $D$ (no invariant form vanishes twice at $U$). The variation of $y$ has poles at most twice over $P,U$ by the charts of IX.113, and is regular elsewhere. The two variations transform with characters $k+1,k$ respectively. On the affine open they satisfy
\[
       (2A'h-J')\dot y+6z^2 w\dot z=z^k p.                            \tag{1}
\]
All such statements concern first differences, not higher derivatives of a single path without subtraction.

## 3. Rows three and six

For $3\mid k$ every product $V_+V_-$ is off-block. In fact the elliptic line has just one holomorphic character, and each selected embedding has just one holomorphic line; none of these opposite characters can pair within the same block. These products give precisely the hyperplane of invariant quadratics vanishing at $U$ downstairs, by [IX.111 §2](ix-prym-centres.md). The additional conormal $dz\,z^{-1}\kappa=(dh/3h)\kappa$ does **not** vanish there since $h$ has a triple pole and $\kappa$ a simple zero. Thus $\xi=0$.

Write $\dot y=r(y)$, $\deg r\le2$ since $H^0(2P+2U)=\langle 1,y,y^2\rangle$, and $\dot z=c z$. In (1) use $z^3=h$, $h^2=J-2Ah$, $hw=J-Ah$. For $k=3$ the constant part gives $rJ'=6cJ$. Since $J'$ has a root not shared by $J$, $c=r=0$, whence $p=0$. For $k=6$ the constant part gives $rJ'=(6c-p)J$ with $p$ constant. Thus $r=0$, $p=6c$; the coefficient of $h$ gives $6c=2p$, hence again $p=0$.

## 4. Row four: a perfect pairing

The three-dimensional space of quadratics $p$ maps isomorphically onto the dual of $M=V_0V_-$ of IX.113. We prove injectivity without assumptions on the other critical points of the trigonal function.

Suppose the class annihilates $M$. It pairs only with character two. In the description $z^{-1}H^0(2K_C+U+R)$ its functional is a combination of the pole coefficients at $U,R$. These are evaluations of the upstairs quadratic at the points over $U$ and $R$, up to nonzero factors in local coordinates. Thus by Serre duality the class is a combination of simple Schiffer variations there, projected to the required character. Concretely one can trivialize the deformation off those points with first-order changes of coordinates having at most a simple pole in local parameters there: the cocycles $v^{-1}\partial_v$ pair by these evaluations, and subtracting them leaves a coboundary. Average the choices under the finite group. In this trivialization the two meromorphic variations still satisfy (1).

Write $\dot y=z r$ and $\dot z=z^2 g$, with $r,g$ downstairs. Over $U$ the poles of both variations have order at most three, from differentiating a simple pole and multiplying by a vector field of pole order at most one. At $\widetilde R$ the correction to $y$ is regular since $y-1$ has order three; that to $z$ has at most a simple pole. Elsewhere the usual bounds apply. Thus $r$ has poles at most $2P+2U$ (at $Q,R$ use the character as in IX.113), so is a polynomial of degree at most two. The poles of $g$ are bounded by $U+Q+R$, allowing the order-one numerator over $Q$. But (1) gives
\[
               6w g=h p-r(2A'h-J'),
\]
so $g$ has no poles at $Q,R$ as both are unbranched for the hyperelliptic map. It is constant. The constant part with respect to $1,h$ is $6A g=rJ'$. At zero $J'=0$ but $A\ne0$. Therefore $g=r=p=0$. This proves the perfect pairing.

In the plus case all of $M$ must be killed, in the minus case at least its two-dimensional subspace $\omega H^0(K_C)$ must be killed. This proves the fourth row.

## 5. Invariant moments and row five

In the fixed affine coordinate $y$, transport cycles of the central double cover off its marks, branch points and infinities, and sum their three lifts. These are invariant in the central marking. Their periods against the K3 differential vanish under detection because the selected part has no inertia-fixed vector. With $f=w(x,y)-A(x,y)$, Lagrange inversion for $x=s f^{1/3}$ as in [IX.102a](../reviews/ix-six-nonplane-ref.md) therefore requires
\[
                     [x^{n-1}]\frac{f^{n/3}}{w(x,y)}\,dy
\]
to be exact on $C$ for positive multiples $n$ of three. All punctured periods vanish, so the primitive is meromorphic, including at the poles.

At the first difference in row five take $n=6$. Differentiating $(w-A)^2/w$ in $F$ gives the exact differential $pJ\,dy/(2w^3)$ with $\deg p\le1$. Its odd primitive, after incorporating the factor two, has the form $R/w$ for a polynomial $R$ of degree at most three: poles are at most simple at the branch points and absent at both infinities. Thus, with a harmless scalar change of $R$,
\[
                         pJ=2R'F-RF'.
\]
The right side for $R=A$ is $2A'J-AJ'$ of degree **five**, not four. Subtract a multiple of $A$ from $R$. A remaining nonzero polynomial of degree $m\le2$ contributes leading degree $m+5$ with coefficient multiplier $2m-6$. Hence a constant remainder may still cancel degree five; it must not be discarded. Write $R=cA+d_0$. Then
\[
                 pJ=c(2A'J-AJ')-d_0 F'.                               \tag{2}
\]

We need one geometric fact here. A detecting repeated double has contact order at least four in the following chart. This is the short vanishing-period argument of the independent arc review, included to specify the input precisely. Use $\lambda=f/x^3$ and $u=y/x$, so $f(x,xu)=x^2G(x,u)$. At the double root $b$ complete the square analytically in the second variable, with its critical point depending analytically on $x$:
\[
             G(x,u)=v^2+k_0 x+x^n a(x),\qquad a(0)\ne0,
             \qquad n\ge2.
\]
Here $k_0$ is the linear coefficient of the critical value; if all the higher terms vanish, use infinite contact. For finite $n$ take $l=\lambda-k_0$. On $v^2=x(l-x^{n-1}a(x))$ the fibre form for the coordinate $\lambda$ is a holomorphic unit times $x^2 dx/v$, by $\Omega=x\phi\,dx\wedge du$. The double of a path from zero to a nearby nonzero branch root on opposite sheets is a real absolute cycle; the point at zero is included on the normalized fibre. For $n=2,3$ the period tends to zero with nonzero leading coefficient. Indeed choose an analytic $(n-1)$st root of the unit and replace $x$ by $x a(x)^{1/(n-1)}$, absorbing units. Scale by $l^{1/(n-1)}$ along a fixed ray; the leading term is a nonzero constant times
\[
                l^{(6-n)/(2(n-1))}\int_0^1\frac{r^{3/2}}{\sqrt{1-r^{n-1}}}\,dr.
\]
The same argument works through $n=5$.

This is impossible on the active real rank-two plane. The K3 form divided by a regular local base differential is a frame of its square-integrable Hodge line, by [IX.102](ix-six-nonplane.md) and [IX.101a](../reviews/ix-bundle-ref.md). A nonzero real flat functional cannot have a nonzero period tending to zero on such a frame along a ray. For finite inertia the limit line after base change is interior, hence evaluated nontrivially by every nonzero real functional, and the frame exponent lies in $(-1,0]$ downstairs. For nontrivial parabolic inertia write the periods as $a(1,\tau)$ with $\operatorname{Im}\tau$ growing logarithmically, after removing the possible central sign. The norm squared is a constant times $|a|^2\operatorname{Im}\tau$; the same integrability and frame test gives exponent zero or $-1/2$ for $a$, with a nonvanishing holomorphic unit. Each real combination either has the growth of $a$ or an additional logarithm. The real cycle projects to a real functional on this plane, nonzero by its computed period. Thus in particular the cubic term of the critical value of $G$ vanishes.

For two inputs agreeing below row five, the change in $G$ starts with $x^3 p(0)/(2A(0))$ near the double root. Changing the critical point has no effect at that order by stationarity. Therefore $p(0)=0$.

Now in (2) degree five gives $d_0=cd/2$. If $c\ne0$ divide by it. At zero the constant term forces $A'(0)=0$, so write $A=y^3+u y^2+v$ with $v\ne0$. The linear term gives $d=2v(u-1)$ and the quadratic term gives $p(0)/c=6v+3d/2=3v(u+1)$ (here $p$ denotes the original polynomial). Its vanishing would force $u=-1$, $d=-4v$, and $F=(y^3-y^2-v)^2$, impossible. Hence $c=d_0=0$ and $p=0$. This proves row five without a genericity assumption on the sextic or the critical points.

## 6. The second row

Write $p=\Delta F_2$, $a=\Delta A_2$. We have $\deg p\le4$, $\deg a\le1$, and $j=p-2Aa$ has degree at most three by the triple at infinity. Also $j(0)=0$ because with common first row the repeated-tangent condition fixes the pure transverse quadratic coefficient of $f$ at $Q$. These two constraints determine $a$ from $p$.

First apply the invariant moment of §5 with $n=3$. Exactness gives
\[
                      Ap-2a F=2R'F-RF',\qquad \deg R\le3,              \tag{3}
\]
by the same odd-primitive argument. In particular
\[
           2(a+R')J-RJ'\equiv0\pmod A,\qquad
                        (R'A-RA')(0)=0.
\]
The latter equation follows by evaluation of (3) at zero. It cuts one independent direction on $R$. The first congruence has rank three even on that hyperplane: variations of $a$ give the two linear terms after dividing by the unit $2J$ modulo $A$, and $R=A$ gives $A'$ of degree two. Thus at most $6-1-3=2$ directions remain, with $p$ determined by (3).

For a minus elliptic line there is a sharper bound. The perturbation of $B$ is $z^2(2a h-j)$. Its curve class is injective as a function of these data. Indeed, if trivial, $\dot z$ is constant by character and vanishes at $\widetilde Q$: in the $v=y/z$ chart the perturbation after division by $z^2$ vanishes at the origin, and $z$ is ramified there. Now $\dot y=z^2 r$ with $r=(j-2ah)/(2A'h-J')$. It has no pole downstairs at $Q$: the denominator has order three upstairs and the numerator order at least three. At $R$ regularity follows from the character, elsewhere from the pole bounds on $\dot y$. At infinity $r$ has poles bounded by $2P$ since $z$ has simple poles over $U$. Thus $r$ is constant. Comparing the coefficients of $h$ gives $a=-rA'$, impossible for a linear polynomial unless $r=0$. Then $j=p=0$.

In character one the quadratics are $z H^0(2K_C+2Q+R-U)$ of dimension five, by the same order count as IX.113. All of $V_0V_+$ must be annihilated in the minus case. This image has dimension four by the canonical pencil trick of IX.111. Injectivity leaves dimension at most one, proving the last needed bound.

## 7. Dimensions in moduli

Use the algebraic pieces of IX.111 §5 with the fixed boundary and the same Picard-one argument. The positioned rational splittings including the embedding planes form a countable set at a fixed marked centre (the embedding lines are specified by a rational field action). For precision one can fix a single splitting on a whole connected analytic parameter chart of a detecting piece: each candidate imposes closed analytic Hodge conditions on the nearby marked smooth fibres at a countable sequence of nonzero $s$ tending to zero, in a uniform good-reduction disk. Include the active-line condition for the divided K3 form. The asserted splitting on the whole disk follows by analytic continuation. These countably many closed sets cover the comeagre Picard-one subset. Hence one candidate has interior by Baire and works throughout the chart. For dimension bounds by orientation, one can instead stratify locally by the relative monodromy algebra and its distinguished block as in IX.102: the algebra of original-base flat endomorphisms is locally constant and its selected central block and real-embedding planes are determined by that representation. Thus the chosen splitting on the Picard-one open in the Baire argument is the selected one. The repeated-contact equations used above extend by continuity.

Normalize the finite marking choices and plane coordinates as in §1. The dimension of a chart of coefficient data is bounded by the sum of the successive fibre bounds in the table, by the rank theorem applied to each successive projection on its maximal-rank open. Equivalently one can apply the bounds to Picard-one points along the projections on an open where the fixed Hodge conditions and moment equations hold identically. The coordinate rescaling of $x$ acts with positive weights $1,\ldots,6$ on the rows, preserving the normalized shear complement and the central coordinate $z$ by rescaling $s$ as well. Its orbits have dimension one since a sextic independent of $x$ is singular. It preserves each splitting condition, and does not change the moduli point. Taking the saturated parameter pieces or including these orbits before counting subtracts one. The resulting bounds are $1+2-1=2$, $1+1+1-1=2$ and $2+1+1-1=3$. Algebraicity of the underlying finite stratification gives the same bounds for the Zariski closures, not just for one analytic patch.
