# IX.44a · Two rank-seven rotations with a fixed axis

See the [independent signature and lattice calculations](../reviews/ix-complex-pairs-ref.md).
## Result

Use the SO sign normalization and shape notation of IX.26a. Assume absolute irreducibility, finite local orders, a totally real cubic field of definition and signatures `(2,5),(0,7),(0,7)` up to an overall sign. Write the triple as `A,B,(AB)^−1` with both `A,B` of shape `[0,3]`.

* For the third shape `[1,1,1]` there is no such triple.
* For `[0,1,1,1]` there is exactly one possibility up to field labeling, interchange of the two rotations and orthogonal similarity. It exists, over `E=Q(ζ₇)⁺`, and preserves a lattice. Both rotations have exponent `1/4` three times. The three positive-side exponents of `AB` are

| place | exponents |
|---|---|
| indefinite | `1/21, 1/7, 8/21` |
| definite | `2/21, 5/21, 2/7` |
| definite | `4/21, 3/7, 10/21` |

**It fails at 7.** No trace scalar gives the degree-two primitive rational space, even after finite cover. Independently it descends by the swap of the two rotations to the linearly rigid pattern B of IX.26a, with active Hodge multiplicities `(2,1,1,1,2)`, not `(1,5,1)`. This is not the order-21 hypergeometric row II. Locally at 2 the answer is more favorable: the parity double cover branched at the two rotations is optimal and sufficient for a degree-two lattice. The obstruction at 7 is independent of that cover.

The signature classification and the arithmetic exclusion below need no Hodge-number calculation, existence theorem for rigid local systems, or Horn inequalities.

## 1. Adjoining one dimension

Scale the seven-form by its determinant, so its determinant is a square and its signatures are `(5,2),(7,0),(7,0)`. Denote this pairing by `q`, or by parentheses. At a definite place let the rotation exponents of `A,B` be `α,β` in `(0,1/2)` and set

\[
a=\tan^2\pi\alpha,\qquad b=\tan^2\pi\beta,\qquad r=(1+a)(1+b),\quad L=\sqrt{ab}.
\]

Here `a,b` are in `E` by the characteristic polynomials. The Cayley operators `j=(A−1)(A+1)⁻¹`, `k=(B−1)(B+1)⁻¹` are skew, squaring to `−a,−b` respectively off their axes and vanishing on their axes. Choose axis vectors `X,Y` over `E` of norms `a,b`. Indeed on the moving six-space the determinant of the form times `det j=a³` is a square, being the determinant of an invertible skew matrix, and similarly for `k`.

Adjoin `e` of norm 1 perpendicularly, obtaining `W`. Extend to skew operators `J,K` on `W` by `Je=X`, `JX=−ae` and similarly for `K,Y`, unchanged on the respective moving six-spaces. Thus `J²=−a`, `K²=−b`. Choose the two signs so the complex orientations of `J/√a,K/√b` on the definite eight-space agree; reversing either axis choice conjugates that operator by reflection of `e`, reversing its complex orientation.

The vector `e` generates `W` under `J,K`: the orthogonal complement of its generated space is in `V=e^⊥`, perpendicular to the axes, stable by `J,K` and hence by `A,B`. It cannot equal `V`, so is zero. Now

\[
 c=-(JK+KJ)/2
\]

is self-adjoint and commutes with both generators. At the definite place, each eigenvalue `cᵢ` lies in `[−L,L]` by Cauchy–Schwarz. On an interior eigenspace the algebra is quaternionic (`J` and `K−(cᵢ/a)J` anticommute), so the cyclic space has dimension four. At an endpoint the two complex structures agree or are opposite and the cyclic space has dimension two. An interior block contributes no relative orientation sign, by rotating one unit imaginary quaternion to the other. The only alternative to two interior blocks is one interior and both endpoints, which would reverse orientation. Thus there are two distinct interior eigenvalues with multiplicity four each.

Write

\[
 f(T)=(T-c_1)(T-c_2)=T^2-(z+h)T+p,\qquad z=(X,Y)=(e,ce).
\]

This quadratic is over `E` (use the traces of `c,c²`). Put `D=E[c]`, a quadratic étale algebra with involution `c↦c′`, and `w=(z−c′)/(c−c′)`. The squared lengths of the components of `e` are the two values of `w`, both positive at a definite place and everywhere nonzero. In the `D`-basis

\[
 e,\quad Je,\quad (K-(c/a)J)e,\quad (JK+c)e
\]

one obtains, directly by skew-adjointness,

\[
 W=\operatorname{Tr}_{D/E}\big(w\langle 1,a,b-c^2/a,ab-c^2\rangle\big). \tag{1}
\]

Equivalently take left multiplication on the quaternion algebra with relations `J²=−a, K²=−b, JK+KJ=−2c`, with `e=1` and the indicated weighted norm. This also proves uniqueness from `a,b,z,f`: compress to `e^⊥` and apply inverse Cayley. Simultaneously negating the axis choices gives an isomorphic extension by reflection of `e`.

At the indefinite place, `W` has signature `(6,2)`. The roots of `f` must be real: otherwise a real affine function of `c` is a self-adjoint complex structure, hence an anti-isometry, forcing `(4,4)`. Formula (1) shows that exactly one root is outside `[−L,L]`, the inside root having positive weight. In particular

\[
 f(L)f(-L)<0. \tag{2}
\]

## 2. The product determines a signed half-angle cubic

Write `0<γ₁<γ₂<γ₃≤1/2` for the positive-side exponents of `AB`, allowing `γ₃=1/2` for the double eigenvalue `−1`. There are signed quantities

\[
 d_i=\epsilon_i\sqrt r\cos\pi\gamma_i,\qquad F(T)=\prod_i(T-d_i)\in E[T]
\]

(the sign of zero is immaterial). With `s₁,s₂,s₃` the elementary symmetric functions of these three numbers,

\[
 z=1-s_1,\qquad 2h=1+ab+s_2,\qquad 2p=s_2-s_3+(1+ab)z. \tag{3}
\]

Here is the determinant calculation, including the signs. For the characteristic variable `t` put `η=(t+1)/(t−1)`, `T=η²`. Multiplying `t−AB` on the left by `1−j` and on the right by `1−k` gives

\[
 \det_V(1+jk-\eta(j+k))=r^3\prod_i(\cos^2\pi\gamma_i+T\sin^2\pi\gamma_i).
\]

The operator on the left is the compression of `H=1+JK−η(J+K)` plus `XY*`, where `Y*` denotes pairing with `Y`. On block `i`, `HH*=Dᵢ=1+ab−2cᵢ+T(a+b+2cᵢ)` and `det H=Dᵢ²` on that block (the sign follows at `η=1`). Put `Sₘ=Σᵢ wᵢ cᵢᵐ/Dᵢ` for `m=0,1`, where `wᵢ` are the weights. Taking the `e,e` cofactor after the rank-one update divides the determinant on the left by `det_W H` to give

\[
 (e,H^{-1}e)(1+(Y,H^{-1}X))-(e,H^{-1}X)(Y,H^{-1}e)
 =(S_0-S_1)(1+S_1-abS_0)+T(aS_0+S_1)(bS_0+S_1).
\]

Using `Σwᵢ=1` this becomes `(1−T)(S₀−S₁)²+Tr S₀²`, where `Tr` here means the product `T·r`. Thus the determinant is `(1−T)P(T)²+T·r U(T)²`, for the linear polynomials `P=D₁D₂(S₀−S₁)`, `U=D₁D₂ S₀`. Their values are

\[
 U(0)=1+ab-2h,\quad P(0)=U(0)-(1+ab)z+2p,\quad U(1)=r,\quad P(1)=r(1-z).
\]

Substitute `T=−x²/(r−x²)` and clear denominators. One gets

\[
 \prod_i(r\cos^2\pi\gamma_i-x^2)=F(x)F(-x),\qquad F(x)=x^3-(1-z)x^2-U(0)x+P(0).
\]

Distinct absolute values, with zero allowed once in `F`, prove the claim and (3).

A useful consequence is

\[
 2 f(\pm L)=F(1\mp L),\qquad 2f(z)=s_1s_2-s_3=(d_1+d_2)(d_1+d_3)(d_2+d_3). \tag{4}
\]

At a definite place `f(z)<0`, `−L<z<L`, `f(±L)>0`. Since `|d₁|>|d₂|>|d₃|`, the first inequality forces `d₂<0`. If also `d₁<0`, then `1−L<s₁<min dᵢ`, contradicting `F(1−L)>0`. So `d₁>0>d₂` and `d₂<d₃<s₁<d₁`. The remaining conditions are precisely `d₂<1−L<d₃` and `d₁<1+L`. Conversely these conditions put the two roots strictly inside and give positive weights.

Define `θᵢ=γᵢ` for positive sign or zero and `θᵢ=1−γᵢ` for negative sign. As `(1±L)/√r=cos π(α∓β)`, the full definite test is

\[
 \epsilon_1=+1,\quad\epsilon_2=-1,\quad |\alpha-\beta|<\gamma_1,\quad \theta_3<\alpha+\beta<1-\gamma_2. \tag{5}
\]

The necessary indefinite test (2) is that `∏(θᵢ−x)` has opposite strict signs at `x=|α−β|,α+β`. No floating point trigonometry is needed.

## 3. Exhaustion over cubic fields

Let `N` be the lcm of the local orders. All parameters in (3) lie in the real cyclotomic field of level `2N` since

\[
 d_i=\epsilon_i\frac{\cos\pi\gamma_i}{\cos\pi\alpha\cos\pi\beta}.
\]

If `E` did not lie in that field, its intersection would be rational; then (1) and (3) give the same signatures at all places. Hence `E` is cyclic. As in IX.26a, an orbit of primitive inverse pairs of order `n` has size `φ(n)/2` or `φ(n)/6`, the latter only if `E⊂Q(ζₙ)⁺`. A nonrational orbit of size at most three has `φ(n)=6,12,18`; their orders are respectively `7,9,14,18; 13,21,26,28,36,42; 19,27,38,54`. Each admits a unique cubic quotient of conductor `d=7,9,13,19` dividing `n`. These lists follow by requiring `p−1` and `p^(e−1)` to divide the totient for every `p^e` dividing `n`. If all local characteristic polynomials are rational, `A,B` have orders in `3,4,6`, and a rational orbit of `AB` has totient at most six. A cubic quotient of the level `2N` unit group then needs a factor 7 or 9, either of which already uses all three pairs of `AB` and excludes the other. Thus this case too is covered by the same conductor list with `d|N`.

For the subgroup fixing `E` require invariance of the **signed** sorted list, not just the unsigned roots. Conjugation by a unit `k mod 2N` changes the sign by the three cosine signs in the displayed ratio. The other two embeddings are given by `s,s²` for a unit mapping to a noncube modulo `d`. Start at the definite embedding for which `s` gives the other definite embedding; this is possible because `N`, hence the choice of `s`, is unchanged by conjugation. Sort `A,B` by the block list, not by their angles.

Counts after (5), signed invariance, and the remaining two signature tests respectively:

| `d` | `[0,1,1,1]` | `[1,1,1]` |
|---|---|---|
| 7 | 3512, 95, 1 | 308, 20, 0 |
| 9 | 2011, 44, 0 | 194, 10, 0 |
| 13 | 72, 4, 0 | 4, 1, 0 |
| 19 | 22, 0, 0 | 0, 0, 0 |

Here is the standalone integer certificate. Units acting on the zero cosine may be given either sign because its stored sign is zero. The output angles have denominator `N`.

```js
const gcd=(a,b)=>b?gcd(b,a%b):a, lcm=(a,b)=>a/gcd(a,b)*b;
const units=n=>Array.from({length:n-1},(_,i)=>i+1).filter(x=>gcd(x,n)==1);
const rep=(x,n)=>Math.min(x%n,n-x%n);
function search(d){
 const H=new Set(units(d).map(x=>x**3%d)),blocks=[],third=[];
 for(let n=3;n<=54;n++){
  const U=units(n),split=n%d===0,K=U.filter(x=>!split||H.has(x%d));
  if(K.length>6)continue;
  const s=split?U.find(x=>!H.has(x%d)):1;
  for(let j=0;j<(split?3:1);j++)blocks.push({n,x:[...new Set(K.map(k=>rep(k*s**j,n)))]});
 }
 function choose(S,i,r){
  if(!r){third.push(S);return;}
  for(let j=i;j<blocks.length;j++)if(blocks[j].x.length<=r)
   choose([...S,blocks[j]],j+1,r-blocks[j].x.length);
 }
 choose([],0,3);choose([{n:2,x:[1]}],0,2);
 const first=blocks.filter(B=>B.x.length===1),count=[[0,0,0],[0,0,0]],out=[];
 for(const [i,A] of first.entries())for(const B of first.slice(i))for(const C of third){
  const N=[A,B,...C].reduce((m,L)=>lcm(m,L.n),1);if(N%d)continue;
  const a=A.x[0]*(N/A.n),b=B.x[0]*(N/B.n);
  const c=C.flatMap(L=>L.x.map(x=>x*(N/L.n))).sort((x,y)=>x-y);
  const zero=+(2*c[2]===N),q=count[zero];
  const U=units(2*N),s=U.find(k=>!H.has(k%d));
  for(const eps of zero?[0]:[-1,1]){
   const E=[1,-1,eps];
   function at(k){
    const sign=x=>{const y=x*k%(2*N);return 2*y<N||2*y>3*N?1:-1;};
    const u=rep(a*k,N),v=rep(b*k,N),m=sign(a)*sign(b);
    const P=c.map((x,j)=>[rep(x*k,N),m*sign(x)*E[j]]).sort((p,q)=>p[0]-q[0]);
    const [x,y,z]=P.map(([w,e])=>e<0?N-w:w),l=Math.abs(u-v),r=u+v;
    const compact=P[0][1]===1&&P[1][1]===-1&&l<x&&z<r&&r<y;
    const F=t=>Math.sign((x-t)*(y-t)*(z-t));
    return {u,v,P,type:compact?'C':F(l)*F(r)<0?'A':'X'};
   }
   if(at(1).type!=='C')continue;q[0]++;
   if(U.some(k=>H.has(k%d)&&at(k).P.some(([x,e],i)=>x!==c[i]||e!==E[i])))continue;q[1]++;
   if(at(s).type!=='C'||at(s*s).type!=='A')continue;q[2]++;
   out.push([N,at(1),at(s),at(s*s)]);
  }
 }
 return {d,count,out};
}
for(const d of [7,9,13,19])console.log(JSON.stringify(search(d)));
```

## 4. Construction and the obstruction at 7

The signed lists, in units of `1/84` with the sign on the cosine, are `(+8,−20,+24)`, `(+16,−36,+40)`, `(−4,−12,+32)` respectively; the last is indefinite. Here `a=b=1`. At this last embedding put

\[
 t=2\cos(2\pi/7),\quad t^3+t^2-2t-1=0,\quad u=t^2-2,\quad v=1-t-t^2.
\]

Then `d₂=v` and `d₁,d₃` are the two roots other than `t` of `x³−3x−v=0`, by tripling the angles. Thus `s₁=v−t, s₂=−1−v, s₃=−1−2v` and

\[
 z=1+t-v,\qquad h=(1-v)/2,\qquad p=z+v/2. \tag{6}
\]

In particular `2f(z)=−(1+z)`, `2f(1)=1+2v`, `2f(−1)=7+4(t−v)`. At the indefinite place `z>1`, `f(z)<0` and `f(1)<0<f(−1)`; hence one root lies in `(−1,1)` and the other exceeds `z`, with both weights positive. The two definite places satisfy (5). Take (1) with the quaternion relations, and on `V=e^⊥` set

\[
 A x=Jx+(e+X)(X,x),\qquad B x=Kx+(e+Y)(Y,x).
\]

These are the two inverse Cayley transforms when `a=b=1`; (3) gives the required characteristic polynomial of `AB`, with distinct roots. Irreducibility follows at a definite place, working with the induced positive Hermitian form over `C`: an invariant orthogonal decomposition must place each simple axis in one summand, and the two axes are not orthogonal since `z≠0`. Any remaining summand is perpendicular to the axes and stable by `J,K`, contradicting cyclicity of `e`. The determinant of `q` is a square by (1).

There is an invariant lattice. Set `R=O_E[2c]`, `M=R{1,J,K,JK}` inside the quaternion algebra. It is an order since `2(z+h),4p` are integral, and is stable under quaternion conjugation. The pairing is integral: on scalar parts of elements of `M` it suffices to take `Tr_{D/E}(w·)` on `R+cR`, using `Tr w=1`, `Tr(wc)=z`, `Tr(2wc²)=2(z+h)z−2p`. The displayed formulas preserve `M∩V`.

**Arithmetic exclusion.** Formula (1) is the orthogonal sum `W=U⊕U`, where

\[
 U=\operatorname{Tr}_{D/E}(w\langle1,1-c^2\rangle),\qquad
 \det U\equiv N_{D/E}(1-c^2)=f(1)f(-1)\pmod{E^{\times 2}}.
\]

The norm of this representative is

\[
 N_{E/\mathbf Q}\left(\frac{(1+2v)(7+4(t-v))}{4}\right)=-7/64
\]

since the two numerator factors have norms `−1,7` by the cubic polynomial. Thus `T=Tr_{E/Q}U` has determinant square class `−7` (the discriminant factor occurs to the fourth power). The Hasse product of `T⊕T` at 7 is `(−1,−7)₇=−1`. Removing `Tr_{E/Q}⟨1⟩` does not change this: the latter is the standard rational three-form, since in the basis `t,u,v` its Gram has diagonal 5 and off-diagonal `−2`, realized by the cyclic permutations of `(2,−1,0)`.

At 7 the field is totally ramified cubic. Every local scalar is a rational scalar times a square: both square-class groups have order four and norm splits restriction. In rank 21 rational rescaling leaves the Hasse invariant unchanged (`20` and `binom(21,2)` are even). But the primitive degree-two space `2H⊕2E₈(−1)⊕⟨−2⟩` has Hasse product `+1` at 7. In fact the same holds on changing the last entry to any `−2d`. No choice of trace scalar repairs the discrepancy.

This is unaffected by finite covers. The group is infinite by irreducibility and the mixed signature. On a finite-index normal subgroup, a simple submodule and its translates span the seven-space, so restriction is semisimple with transitively permuted isotypic pieces. Reducibility in prime rank would give a scalar action or seven distinct characters. In the latter case inverse pairing in odd dimension fixes a character, hence all by transitivity; either case gives finite image, a contradiction. Take normal cores for arbitrary finite-index subgroups. In particular the invariant seven-form stays unique up to scalar. The three constituents remain pairwise inequivalent: compact versus noncompact is impossible by Schur and their signatures, and conjugacy excludes equivalence of the two compact ones. Rational invariant pairings therefore remain trace scalings.

## 5. Swap descent and the Hodge numbers

The quaternion automorphism `S` interchanging `J,K` fixes `e,c` and negates `JK+c`. It is an isometry; on `V` its multiplicities are `+3,−4`, and `SAS=B`. Thus `(AS)²=AB`. Moreover `tr(AS)=z`: the skew part of `A` contributes zero against the symmetric `S`, and the axis projector contributes `(X,Y)`. The three inverse-pair traces of `AS` must be `−dᵢ`, since their sum is `z−1=−s₁` and no nonempty subset of the signed `dᵢ` has sum zero at the indefinite place. Consequently `(S,A,(SA)⁻¹)` has third exponents `1/42,1/14,13/42`. It is absolutely irreducible since its group contains `A,B`, and linearly rigid with GL centralizer dimensions `25+19+7=51`. Its pullback by the double cover branched at `S` and the third point has the original pair of rotations, with trivial monodromy removed over `S`.

For reproducibility, here is the particular Katz calculation in the conventions of IX.26a. Move all three points to finite positions, use units of `1/84`, select the exponents in the table, twist by their negatives, convolve with their sum `l mod 84`, and twist at the finite points by `(0,0,−l)`. The last column gives Hodge multiplicities at the indicated **input** rank, computed backwards from the rank-one character `(62,42,64)`; outer zero grades are omitted.

| rank | selected exponents | multiplicities | `l` | Hodge |
|---|---|---|---|---|
|7|42,21,0|4,3,1|63|21112|
|6|21,21,2|3,3,1|44|21111|
|5|23,23,4|3,2,1|50|2111|
|4|27,27,20|2,2,1|74|211|
|3|47,55,56|2,1,1|74|21|
|2|27,66,80|1,1,1|5|2|

The rank drops by one at each step: remove the selected exponents, add `l−aᵢ` to the other exponents at each point, fill back `mᵢ−1` zeroes, then apply the final twist. None of the unselected exponents becomes zero before this last twist. In reversing a step undo the last twist, use `k=84−l` and convolve, then twist by `aᵢ`. The infinity monodromy before each convolution is precisely its nonidentity scalar character. The systems are irreducible regular singular middle extensions, nonconstant when convolved (including the twisted rank-one step), with all characters unitary. Thus [Dettweiler–Sabbah, Cor. 1.4.1, (1.4.2), (2.3.5*), Prop. 3.1.1, Thm. 3.1.2](https://arxiv.org/html/1209.4185v3#S3.SS1) apply; the [published erratum, p. 427](https://ems.press/content/serial-article-files/41321) explicitly leaves 3.1.2 unchanged.

More explicitly keep parabolic degrees, initially zero, unchanged under the twists. Before inverse convolution subtract all residues `{-x/84}` including infinity in each grade to get ordinary degrees `δₚ`. Let `nₚ` count nonzero finite exponents in grade `p`, `bₚ` those with `x+k>84`. Then `h′ₚ=δₚ₋₁−δₚ−hₚ+nₚ₋₁`, `δ′ₚ=δₚ+hₚ−bₚ₋₁`. Move each nonzero exponent to `x+k mod 84`, increasing grade just on those carries; fill the remaining grades by zero exponents and add back all new residues including infinity (`−k` there). This gives the table and final parabolic degrees `(-10,-19,0,19,10)/84`. Pullback preserves these Hodge multiplicities; uniqueness up to shift on the irreducible pullback follows from [ibid., Prop. 2.4.2](https://arxiv.org/html/1209.4185v3#S2.SS4). Thus the signature match does not give a K3 variation.

## 6. Exact dyadic index for this pair, considered locally

Write `O=O_{E,2}`, residue field `k=F₈` (the cubic is irreducible mod 2). Here the pairing is **locally** `Q=−2 Tr_{E₂/Q₂}(t q)`; this is not a proposed global polarization. Put `M₀=(M∩V)₂`.

First `M₂` is unimodular for the eight-form. The polynomial of `2c` reduces to `X(X−(1−v))` with distinct roots, so `R₂=O×O`. One root `c₀` of `f` is integral, reducing to `v/(1−v)≠1` by `2f`, and the other `c₁` has valuation `−1`. Since `f(z)=−(1+z)/2` and `1+z=(1+t)²` is a unit, `z−c₀` is a unit. Thus the weights on these blocks have valuations `0,1` respectively. The Gram on `1,J,K,JK` has diagonal `wᵢ` and only the two off-diagonal pairs `±wᵢ cᵢ`. On both blocks its determinant `wᵢ⁴(1−cᵢ²)²` is a unit. Splitting off `e` proves `M₀` unimodular for `q`.

On `M₀/2M₀` both `A,B` square to 1, by `A²=−1+2XX*` and similarly for `B`. Their product `C=AB` has odd order 21 also after reduction: the seven distinct roots remain distinct. Thus the residual group is dihedral of order 42, and the parity subgroup (the cover branched at `A,B`) acts through `⟨C⟩`.

The characteristic vector `o` defined by `q(x,x)=q(x,o)²` over `k` is fixed and has norm 1: otherwise its alternating perpendicular of dimension six would have radical of dimension one. On `o^⊥` the refinement `q(x,x)/2 mod 2` on lifts is well defined. For a suitable primitive 21st root the residual exponents there are `±1,±3,±8 mod 21`. The sum `P` of eigenspaces `1,3,8` is defined over `k` (Frobenius is multiplication by 8), and is totally singular: no two are inverse and no eigenvalue squares to 1. In particular this residual quadratic space is split.

Lift `o` to a unit vector `p₀` in the sense of unit norm. Its perpendicular is even unimodular and hyperbolic of rank six: lift a primitive residual singular vector for `q/2` by Hensel using a partner of unit pairing, adjust the partner to be isotropic, and iterate on the split residual complement. As the seven-determinant is a square, scale `p₀` by a unit to have norm `−1`; its reduction remains `o`.

For `Q`, the dual of `M₀` is `M₀/2` in the sense of the half-lattice `½M₀`. Identify its quotient by `M₀` with `M₀/2M₀`. The following ten-dimensional `F₂`-space gives an even overlattice:

\[
 P_{\mathbf F_2}\oplus\mathbf F_2\,\overline{t p_0}.
\]

Indeed lift the first part in the perpendicular of `p₀`; its norms for `q` are divisible by 4. The other generator works since `Tr(t³)=−4`. After halving, all these vectors have even `Q`-norm. The subspace is stable under the parity subgroup, whereas `A` sends `P` to the opposite choice of eigenvalues. Its inverse image in the dual has determinant valuation `21−2·10=1` and determinant class `−2` by the trace determinant formula (`N(t)=1`, discriminant 49).

This even lattice really is the local primitive degree-two lattice. Split off ten even unimodular binary blocks, leaving a line `⟨2u₀⟩`. The binary determinants are `−1 mod 4`, so `u₀=−1 mod 4`. Glue the line's discriminant to that of `⟨2⟩`, getting an even unimodular rank-22 lattice of determinant class `−1`, hence `H¹¹` over `Z₂`: split hyperbolic planes by lifting residual singular vectors until the last binary block, split by its determinant. In a hyperbolic basis a norm-two primitive vector is `(x,y)` with `y(x)=1`, equivalent to `e₁+f₁` by choosing a basis starting with `x` and completed in `ker y`. Its complement is therefore the required one.

Finally no choice of trace scalar allows index one at 2. An isometry of a primitive degree-two lattice extends fixing the norm-two vector, since the discriminant group has order two. On an even unimodular hyperbolic `Z₂`-lattice all integral isometries have unit spinor class, using the reflection norm convention `Q(x,x)/2`. Here is a direct argument. A primitive isotropic image `v` of `e₁` with unit pairing against `e₁` is reached by reflecting in `e₁−v`. Otherwise an isotropic `u=f₁+w−Q(w,w)e₁/2` pairs by units with both: take `w=0` if the `e₁` coordinate of `v` is odd, or choose `w` in the residual hyperbolic summand pairing oddly with the primitive residual part of `v`. Two such reflections suffice. Once `e₁` is fixed, adjust `f₁` by the transvection taking it to `f₁+w−Q(w,w)e₁/2` and residual `x` to `x−Q(w,x)e₁`; this is a square over `Q₂` by halving `w`. Induct on the remaining planes. But `A` on its rational moving space is a sum of nine orthogonal quarter-turn planes `(x,Ax)`. Each is the product of reflections in `x−Ax` and `Ax`, of spinor class 2. Hence its class is `2⁹`, not a unit. The exact dyadic minimum is two, despite the global impossibility at 7.
