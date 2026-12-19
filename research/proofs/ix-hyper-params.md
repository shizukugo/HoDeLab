# IX.26a · Cubic rank-seven hypergeometric solutions

**Scope.** [Referee report](../reviews/ix-hyper-ref.md), [integral realization and its sharp minimum index](ix-rigid-period.md), [algebraic one-step inversion and the failure at a killing step](ix-convolution-geometry.md). Both examples are realized by actual families after finite cover. The selective operation in this note **does not** provide an algebraic projector. The two finite enumerations are stated only for finite local monodromies.
**There are examples.** Two inequivalent parameter rows suffice; both give the correct rational degree-two primitive K3 space, not merely the correct real signatures. Row I also admits a particularly simple selective sequence of seven convolutions. The statements below about selective killing are statements about local systems, not algebraic cycle projectors.

## Parameters and Hodge numbers

Use the operator `prod(D-alpha_i) - z prod(D-beta_i)`, with `D=z d/dz`, and write `e(x)=exp(2 pi i x)`. A printed pair of triples `a | b` means the full sets modulo 1 are

    alpha = {0}   union {+a_i,-a_i : i=1,2,3},
    beta  = {1/2} union {+b_i,-b_i : i=1,2,3}.

Let `t = zeta_7 + zeta_7^(-1)`, `t^3+t^2-2t-1=0`, `u=t^2-2`, `w=1-t-t^2`; these are the three real embeddings in the order `sigma_1,sigma_2,sigma_3`, indexed by the exponent on `zeta_7` up to sign. Put `E=Q(t)`. Here are the full Galois tables:

    I    sigma_1    1/4,  2/7,  1/3    | 1/14, 1/10,  3/10
         sigma_2    1/4,  1/3,  3/7    | 1/10, 3/10,  5/14
         sigma_3    1/7,  1/4,  1/3    | 1/10, 3/14,  3/10

    II   sigma_1    1/21, 1/3,  8/21   | 3/14, 1/4,   5/14
         sigma_2    2/21, 5/21, 1/3    | 1/14, 3/14,  1/4
         sigma_3    4/21, 1/3, 10/21   | 1/14, 1/4,   5/14

All roots are simple within each list and the two lists are disjoint. Monodromies at `0,1,infinity` can be taken to be `A,C,B^(-1)` with `B=AC`, characteristic roots of `A,B` respectively `e(alpha),e(beta)`. The orders are `(84,2,70)` and `(21,2,28)` respectively. At 1 the pseudo-reflection has determinant `-1`, so is semisimple of spectrum `1^6,-1`, not simple-spectrum there. These systems are physically and linearly rigid: in `GL_7` the centralizer dimensions are `7,37,7`, whose sum is `49+2`. See [Beukers–Heckman, §§3–4](https://doi.org/10.1007/BF01393900) or [Fedorov, Propositions 2.1, 2.2, 2.4](https://arxiv.org/pdf/1505.01704#page=2).

For the sorted **full** lists in `[0,1)`, [Fedorov, Proposition 2.6 and Theorem 1](https://arxiv.org/pdf/1505.01704#page=4) gives a unique complex polarizable VHS up to shift, with `h^p` the multiplicity of `p` in

    rho(k) = #{j : alpha_j < beta_k} - k,     k=1,...,7.

See also [Martin, Theorem 3.6 and Lemmas 3.7–3.8](https://www.journalofsingularities.com/volume23/martin.pdf#page=8) for the independent convolution proof and duality conventions. At `sigma_1` the arrays in I and II are respectively

    (0,-1,0,0,0,1,0),      (1,0,0,0,0,0,-1).

At the other two embeddings all entries are zero by interlacing. In every row grade by `p=1+rho`; the Hodge numbers are `(1,5,1)` and twice `(0,7,0)`. In using the real structure there is a small indexing pitfall: the sorted alpha list beginning with 0 need not meet the literal reverse-pairing hypothesis of Fedorov's Theorem 2. Instead use the real models below. Conjugating the Hodge decomposition on such a model and reversing `p -> 2-p` gives another CPVHS. The support has the same endpoints, so uniqueness up to shift forces equality. The real invariant symmetric form is unique up to real scale by Schur, and the invariant Hermitian form of the CPVHS is proportional to its Hermitian extension. Choose the sign positive on the `(2,0)+(0,2)` plane and negative on `(1,1)` (K3 intersection convention). Thus the signatures must be `(2,5)` up to sign at the first embedding and definite at the others. The arithmetic calculation fixes all signs at once.

## Matrix model and arithmetic quadratic forms

Write `s=X+X^(-1)`. The monic polynomials of `A,B` are `f=(X-1)X^3 F(s)`, `g=(X+1)X^3 G(s)`:

    I    F=s(s+1)(s-u)                  G=(s^2-s-1)(s+w)
    II   F=(s+1)(s^2+u s+w-1)           G=s(s+t)(s+u).

For II use `s^3-3s-t=(s-u)(s^2+u s+w-1)`. In particular `tr(A)=u,-u` respectively, so the field is exactly `E`. The following gives matrices in `GL_7(Z[t])` and their invariant forms without a choice of cyclotomic basis. Take `V=E[X]/(f)`, `v=1`, `A` multiplication by `X`, and use the orbit basis `A^i v`, `0<=i<=6`. Define `d_0=2` and `d_k` for `k>=1` by expansion at infinity:

    g(X)/f(X)=1+sum_{k>=1} d_k X^(-k).
    U_ij=d_|i-j|,       q=-U,       Cx=x+q(x,v)v,       B=AC.

Indeed with `r_lambda=g(lambda)/(lambda f'(lambda))` we have `r_(1/lambda)=r_lambda`, `sum r_lambda=2` (evaluate at 0) and `d_k=sum r_lambda lambda^k`. Thus `q(x,y)=-sum r_lambda x(lambda)y(lambda^(-1))` is nondegenerate and invariant under `A,C`. The determinant lemma gives `det(X-B)/f(X)=1+sum r_lambda lambda/(X-lambda)=g(X)/f(X)`. Any nonzero invariant subspace contains an `A`-eigenvector, hence contains `v` by `C-I` since every weight is nonzero; `v` is cyclic. This also proves absolute irreducibility directly. The basis lattice is preserved: `f(0)=-1` and the `d_k` are integral. Rigidity identifies the model with the specified hypergeometric system.

For reproducibility the first rows of `U` are

    I  2, -1-t, 0, (1+t)^2, -2t-t^2, -2t-t^2, 3t+2t^2
    II 2,  1+t, (1+t)^2, 3+4t+t^2, 2+6t+3t^2, 3+9t+4t^2, 5+11t+5t^2.

In this normalization

    det U_I  = 4(1+t)^2,
    det U_II = 4(1+3t+t^2)^2 = 4 t^2 (1+t)^4.

One quick way to compute: the two Vandermonde matrices in the weight formula give `det U=prod_{f(lambda)=0} g(lambda)=-2G(2)F(-2)Res(F,G)^2`. Substitute the displayed cubics, reducing by the polynomial of `t`. Both `t` and `1+t` are units. Thus `det q` is negative at every embedding; the Hodge possibilities above force `(2,5),(0,7),(0,7)` in that order. In fact both forms are `E`-isometric to

    q_* = < t,t,-1,-1,-1,-1,-1 >.

Proof: determinants agree modulo squares, real signatures agree, and at every finite odd place all three forms are unimodular so have Hasse invariant `+1`. There is just one dyadic place (`X^3+X^2+1` is irreducible mod 2); reciprocity supplies its Hasse invariant. Apply Hasse–Minkowski over `E`.

**Scale by 2 before taking the trace.** On the underlying 21-space take `Q=Tr_(E/Q)(2q)`. For an explicit check, in the basis `(t,u,w)` the forms `Tr(xy)` and `Tr(txy)` have matrices

    [ 5 -2 -2 ]       [ -4  3 -4 ]
    [-2  5 -2 ]       [  3 -4  3 ]
    [-2 -2  5 ]       [ -4  3  3 ].

The first is the Gram matrix of the cyclic permutations of `(2,-1,0)` in standard three-space. The second diagonalizes as `(-4,-7/4,7)` on `e1, e2+(3/4)e1, e3-e1`, hence is equivalent to `(-1,-1,1)`. Consequently `Tr(q)` is rationally `(1,1, nineteen copies of -1)`. Pairing equal entries of `2 Tr(q)` by sum and difference gives

    Q  ≅  <1,1> ⊕ <-1>^18 ⊕ <-2>
       ≅  U_hyp^2 ⊕ E8(-1)^2 ⊕ <-2>     over Q.

Here `E8` rationally has the standard dot product by its usual realization in eight-space. This is exactly the orthogonal complement of a primitive degree-two class in the K3 lattice. The comparison is rational, not an assertion that the original orbit lattice is this integral lattice. After transport the two lattices are commensurable, so a finite-index monodromy subgroup preserves the desired integral lattice (sandwich it between an integer multiple and a reciprocal multiple of the invariant lattice). One can then impose a level and determinant condition. The discriminant group of the primitive complement has order 2, so its isometries extend fixing the polarization.

## Algebraic and disconnected monodromy

Over each embedding the Zariski closure is the **full** `O(q)`, as follows without an imprimitive-group classification. The group is infinite at the distinguished real place: a finite group would also preserve a positive form, contrary to irreducibility and the signature. Finiteness is unchanged by field conjugation. Over `C` let `H` be the closure on one seven-space. Its identity component is reductive, since the fixed space of its unipotent radical is nonzero and `H`-stable. On restriction to `H^0` the isotypic components are permuted transitively. In prime dimension 7 reducibility would force a sum of characters, hence a torus image. Nonzero weights pair with their inverses in an orthogonal representation, so in odd dimension there is a fixed vector; normality would make `H^0` trivial, impossible. Thus `H^0` acts irreducibly.

The Lie algebra in `so(V)` is stable under conjugation by the reflection `C`. Its even part lies in `so(v^perp)` and its odd part is `v wedge W` for a subspace `W` of `v^perp`. The even part preserves `W`, so `Cv + W` (here `Cv` means the complex line) is Lie-stable, hence all of `V`. Bracketing the odd part now gives all of `so(V)`. The reflection supplies the second component.

On restriction of scalars the rational closure is

    (Res_(E/Q) SO(q)) × mu_2,      mu_2 acting by simultaneous ±I.

Indeed each projection of the connected Lie algebra is onto a simple `so_7`. A subdirect Lie algebra of three such factors is a product of diagonal blocks (Goursat). The partition is invariant under the cyclic Galois permutation, so either all factors are independent or there is just one diagonal. The latter would identify the noncompact and compact real Lie algebras over `R`, impossible. The three determinants agree for every word, and `C` has determinant `-1` in all three, proving the formula. In particular it is **not** the full restriction of scalars of the disconnected group (eight geometric determinant choices). On real points the distinguished `O(2,5)` has four components: the actual group preserves the orientation of positive two-planes and realizes both determinants. Indeed `C` reflects a negative vector and `A` acts by a rotation on an invariant positive eigenplane (the 1-line has weight `g(1)/f'(1)>0` for `U`); these generate. The rational closure's real points have four components, with the actual image meeting the two preserving the orientation. No arithmetic-index assertion is needed.

There is even a distinction for the **actual** central scalar, not just the closure. In I, `B^35=-I`. In II, `-I` is not a word: for the unscaled `q`, `A` has odd order and hence trivial spinor norm, and `C` has spinor norm `-2` modulo squares. Every determinant-negative word has spinor norm `-2`, whereas `-I` has spinor norm `det q = -1` modulo squares. The cubic field does not contain `sqrt(2)`.

The commutant of the connected rational group on the 21-space is `E` (three inequivalent absolutely irreducible constituents over `C`). It is also the very general Hodge endomorphism ring. Indeed, trivialize on the universal cover. Every rational endomorphism is Hodge on an analytic locus, so at a very general point only those Hodge everywhere survive. Their rational vector space is stable under conjugation by monodromy and has a preserved full lattice from integral endomorphisms of the invariant lattice. On this space `Tr(f^*g)` using the flat adjoint is positive definite, since on Hodge maps the adjoint agrees with the Hodge metric adjoint. Thus the conjugation action is finite and the space centralizes the connected group. Conversely `E` preserves the Hodge splitting. There is no nonzero rational `(1,1)` class at such a point, since an orthogonal projection would give a nontrivial idempotent in a field. By [K3 period surjectivity](https://doi.org/10.1007/BF01390067) after adjoining the degree-two class, such a point gives a Picard-one K3, with an ample generator after choice of sign. This does not settle algebraicity of the extra endomorphisms.

## Explicit selective Katz operation for I

Use [Fedorov, §3, Lemma 3.1](https://arxiv.org/pdf/1505.01704#page=10), moving `0,1,infinity` to `0,1,2`. Write `L_(a,b)` for a line with exponents `(a,-b,b-a)` at `0,2,infinity`, `L'_(a,b)` for `(-b,a,b-a)`. For `a != b` modulo 1 set

    R_(a,b)(M) = MC_(a-b)(M tensor L_(a,b)^(-1)) tensor L'_(a,b)^(-1).

Here the convolution index is additive; take the generic local system and middle extension at each operation. When `a in alpha, b in beta` and the rank is at least two this deletes the pair, by Lemma 3.1 inverted (Fourier transform and minimal extension in §3 give inversion on the nonexceptional simple objects). When the indicated insertion is disjoint and simple, it inserts `b` into alpha and `a` into beta, by the same lemma **forward** with `(b,a)` since `L'_(b,a)=L_(a,b)^(-1)` and `L_(b,a)=L'_(a,b)^(-1)`.

First delete the five common pairs, in order for example

    (0,1/2), (1/4,1/10), (3/4,9/10), (1/3,3/10), (2/3,7/10).

The residual systems all have rank two with parameters

    (±2/7 | ±1/14),   (±3/7 | ±5/14),   (±1/7 | ±3/14).

Now use `(2/7,1/14)` then `(5/7,13/14)`. On the first constituent the ranks become `1,0`; on the other two they become `3,4`, with insertions as above. For the final rank-one deletion, the twisted input is a Kummer line ramified only at 1 and infinity; tensoring by the moving convolution kernel cancels infinity and leaves two inverse nontrivial characters at 1 and the moving point. The parabolic first cohomology is zero. This is **generic** killing: retaining a punctual object under Fourier/middle convolution would change the inversion statement. On the two survivors reversing the steps by `R_(b,a)` in reverse order gives the original local systems. Applying field conjugation to the last two pairs targets either other constituent. These operations prove selective separation on Betti local systems, not an algebraic comparison between a twice-convolved realization and the original K3 family.

## Exhaustion for simple-spectrum orthogonal hypergeometrics with finite local monodromies

Assume absolute irreducibility, a totally real cubic field of definition, the three specified Hodge profiles and **finite local monodromies**. See [the Möbius counterexamples](../reviews/ix-hyper-ref.md) if this last hypothesis is dropped.

Normalize the unique real root of `f` to be `+1`, the one of `g` to be `-1`, by exchanging 0 and infinity if needed. Odd dimension, inversion symmetry, simple spectra and disjointness force this pattern. For roots of primitive order `n>2`, a rational orbit of inverse pairs has `phi(n)/2` members. Over a cubic `E` it either stays whole or splits into three equal blocks, the latter only if `E` lies in the real cyclotomic field. A nonrational block is necessary for the different signatures. Since there are only three pairs per polynomial, the nonrational orders have `phi(n)` equal to 6, 12 or 18, respectively

    7,9,14,18;  13,21,26,28,36,42;  19,27,38,54.

This elementary inverse-totient list follows by taking primes `p` with `p-1` dividing the given totient and exponents with `p^(e-1)` dividing it. Each of these cyclotomic groups has a unique cubic quotient, of conductor `d` among `7,9,13,19` dividing `n`. The subgroup fixing `E` is the preimage of the cubes modulo `d`. Whole unsplit orbits need `phi(n)<=6`. Thus the following self-contained JavaScript searches the entire indicated class, not a trial denominator range. The first three `rho` entries suffice as the remaining ones are `0` and their reversed negatives. It uses integer comparisons only.

```js
function enumeration(){
 const gcd=(a,b)=>b?gcd(b,a%b):a, rep=(k,n)=>Math.min(k%n,n-k%n);
 const results=[];
 for(const d of [7,9,13,19]) {
  const u=(n)=>Array.from({length:n-1},(_,k)=>k+1).filter(k=>gcd(k,n)===1);
  const c=new Set(u(d).map(k=>k**3%d)), s=u(d).find(k=>!c.has(k));
  const orbits=[];
  for(let n=3;n<=54;++n) {
   const U=u(n), split=n%d===0;
   if(U.length>(split?18:6))continue;
   const H=split?U.filter(k=>c.has(k%d)):U;
   let a=1;
   while(split&&(!a||gcd(a,n)>1||a%d!==s))++a;
   for(let j=0;j<(split?3:1);++j){
    const orbit=[0,1,2].map(i=>Array.from(new Set(H.map(k=>rep(k*(a**((j+i)%3)),n)))).sort((x,y)=>x-y));
    orbits.push({name:n+(split?'abc'[j]:''), n, orbit});
   }
  }
  const sets=[];
  function choose(sub,k,r){
   if(r===0){sets.push(sub); return;}
   for(let i=k;i<orbits.length;i++){const o=orbits[i],w=o.orbit[0].length;if(w<=r)choose([...sub,o],i+1,r-w);}
  }
  choose([],0,3);
  const expand=(sub,i)=>sub.flatMap(o=>o.orbit[i].map(k=>[k,o.n])).sort(([a,b],[c,d])=>a*d-c*b);
  const rho=(A,B)=>B.map(([a,b],j)=>A.filter(([c,d])=>c*b<a*d).length-j);
  const label=S=>S.map(o=>o.name).join('.');
  const stringify=S=>expand(S,0).map(f=>f.join('/')).join(',');
  for(const A of sets) for(const B of sets){
   if(A.some(o=>B.includes(o)))continue;
   const test=i=>rho(expand(A,i),expand(B,i)).reduce((z,x)=>z+x*x,0);
   if(test(0)===1&&test(1)===0&&test(2)===0)results.push([d,label(A),label(B),stringify(A),stringify(B)]);
  }
 }
 return results;
}
console.log(enumeration());
```

I obtained exactly four rows, all of conductor 7: I and II above, and

    1/7, 1/4, 2/7  | 5/42, 1/6, 19/42
    1/5, 2/5, 3/7  | 1/6, 3/14, 1/4.

These last two are respectively II and I after swapping the lists and shifting both by `1/2` modulo 1 (inversion of the base coordinate and a quadratic twist). No other rigid triples are needed to reach the stated VHS target.

## Other linearly rigid triples: exclusion by a finite certificate

In fact **no genuinely nonhypergeometric triple** with the specified three Hodge profiles exists under the assumptions of absolute irreducibility, orthogonality, cubic field of definition, finite local monodromies and **linear** rigidity. Repeated eigenvalues are allowed below. This is not a claim about rigidity only in the orthogonal group, or more punctures. Quasi-unipotence would suffice because any compact embedding forces semisimplicity, hence finiteness, at every embedding.

First replace the matrices `M_i` by `(det M_i) M_i`, a single sign-character twist putting all three in `SO_7`. This leaves the Hodge numbers unchanged. Let `r_i,s_i` be the multiplicities of `+1,-1` (odd and even respectively), and `m_ij` the multiplicities of distinct inverse pairs, counting each pair once. Write `z_i=r_i^2+s_i^2+2 sum_j m_ij^2`. Linear rigidity gives `sum z_i=51`. The local centralizer dimension in `so_7` is `(z_i-r_i-s_i)/2`. The adjoint local system is a direct summand of End with no invariants by Schur, and no parabolic H¹ by rigidity, so the sum of these dimensions is 21. Hence `sum (r_i+s_i)=9`. Each pair of largest eigenvalue multiplicities from different matrices sums to at most 7 (else there is a common eigenvector), and `sum r_i <= 7` by the Euler formula for the original system. A scalar matrix cannot occur. See [Dettweiler–Sabbah §1.5](https://arxiv.org/html/1209.4185v3#S1.SS5) for the rigidity Euler formula.

For `r+s=7,5,3,1` the possible `z` lists are respectively `(37,29,25)`, `(27,19,15)`, `(17,13,13,9)`, `(19,11,7)`. The partitions of 9 into three positive odd integers are `(7,1,1),(5,3,1),(3,3,3)`. Matching the sums and bounds just proved leaves the hypergeometric case `37+7+7` (undo the determinant twist at the involution and one other point), and the six patterns below. The notation `[k,m1,...]` means `s=2k`, with `m1,...` the nonreal pair multiplicities and the rest `+1`.

    A    [1]     [0,2,1]    [0,2,1]      29+11+11
    B    [2]     [0,3]      [0,1,1,1]    25+19+7
    C    [0,1]   [1,2]      [0,2,1]      27+13+11
    D    [2,1]   [0,1,1]    [0,3]        19+13+19
    E    [2,1]   [1,2]      [0,3]        19+13+19
    F    [1,1]   [0,2]      [0,3]        15+17+19

The cyclotomic bounds and orbit construction above still apply, since pair multiplicities are constant on orbits. If all three local spectra are rational, linear rigidity makes the conjugate systems isomorphic, ruling out different Hodge profiles. We require **only necessary** spectral inequalities at the two definite embeddings. For `SU(7)` put the exponents in decreasing order, sum zero, spread at most 1 (split the copies of `-1` equally between `1/2` and `-1/2`). For any of these triples of index sets, and their permutations, the sum of the selected exponents must be strictly negative:

    1   7   7
    27  36  47
    17  37  47
    17  27  57
    27  26  57
    267 146 367
    167 247 357

Indeed these are degree-zero Horn inequalities with Schubert coefficient 1 by Pieri: assign to `I={i_j}` of size `r` the partition `7-r+j-i_j`. The first partition is a row, and the complement (rotated by 180 degrees) of the third partition differs from the second by a horizontal strip of that row's length. The weak inequalities are [Agnihotri–Woodward, Theorem 3.1](https://arxiv.org/pdf/alg-geom/9712013#page=5), also [Belkale, Theorem 1.4.3](https://arxiv.org/pdf/2005.12457#page=6). For strictness, at an irreducible triple the derivative of the product map on the three conjugacy classes is surjective: after right translation its orthogonal complement is the common centralizer in `su_7`, zero (use the three successive prefix conjugations). Thus arbitrary small spectral changes inside the alcoves are possible by the implicit function theorem applied to the conjugators, even at repeated spectra. Each inequality can be violated somewhere in the product of alcoves: use `(5,5,-2,-2,-2,-2,-2)/7` for its first list and zero for the others. Equality would therefore contradict this openness by moving a little along the segment toward that point. Apply the same inequalities after multiplying the three matrices by central seventh roots with product 1. On a sorted list the shift by `e(i/7)` moves the first `i` entries to the end, subtracts 1 from them, and adds `i/7` to all entries. No assertion of sufficiency or completeness of these seven templates is used.

The surviving spectra, counting the order of the two equal shapes in A, are:

    conductor     A B C D E F       Hodge numbers at the remaining place (multiplicities)
       7          2 2 0 7 0 0       232 (5), 11311 (2), 12121 (3), 21112 (1)
       9          2 1 0 4 0 0       232 (3), 11311 (2), 12121 (2)
      13,19       0 0 0 0 0 0       none

Here, e.g., `11311` means `(1,1,3,1,1)`, not `(1,5,1)` even though both can have the same unordered signature. For the Hodge computation, move the three points to finite positions. In descending rank `n` choose maximal-multiplicity exponent `a_i` at each, with multiplicity `m_i`; let `l={sum a_i}` be nonzero. Twist by `-a_i` at the finite points (scalar `e(l)` at infinity), apply `MC_l` and twist at the finite points by `B=(0,0,-l)`, restoring trivial infinity. The new rank is `N=2n-sum m_i`. Each unchosen exponent `x` becomes `{x-a_i+l+B_i}`; append `m_i+N-n` copies of `B_i`. Require no unchosen exponent with `x-a_i+l` integral, so that all systems in the chain are semisimple locally. The code finds such a descending chain to rank one for **every** survivor, and would throw rather than discard any missing chain. For a hypothetical irreducible system the operations and their inverses preserve irreducibility here; the ranks stay positive.

Rebuild starting with rank one of Hodge grade zero. Undo the twist `B`, set `k=1-l`, apply `MC_k`, then twist by `a_i`. Use [Dettweiler–Sabbah, Corollary 1.4.1, (1.4.2), (2.3.5*) and Theorem 3.1.2](https://arxiv.org/html/1209.4185v3#S3.SS1); the [published erratum, p. 427](https://ems.press/content/serial-article-files/41321) explicitly leaves Theorem 3.1.2 unchanged. In monodromy notation `e(x)` the Deligne residue is `{-x}`. Store parabolic degrees, unchanged under the finite twists; subtract the residues including infinity to obtain ordinary Deligne degrees `delta_p` for the input to `MC_k`. Among nonzero finite exponents in grade `p`, let `n_p` count all and `c_p` count those with `x+k>1`. There are no boundary resonances. The theorem specializes to

    h'_p = delta_(p-1) - delta_p - h_p + n_(p-1)
    delta'_p = delta_p + h_p - c_(p-1).

Each nonzero finite exponent becomes `{x+k}`, with grade increased by one exactly when `x+k>1`; fill the remaining local multiplicities in each grade with exponent zero. Infinity changes from `e(k)` to `e(-k)`. Add back the new residues for parabolic degrees. These rules use `mu_1=0` for semisimple local monodromies and no convention on shifts other than the initial rank-one choice. The verification needs no claim that every surviving spectral datum is realizable: these would be the Hodge numbers **if** it were. None is `151`.

Here is the standalone integer certificate (JavaScript). Angles and degrees are in units of `1/D`; `D` is a common multiple of all possible orders. `tests` evaluates the central translates using only the three positive-side entries of each symmetric spectrum, dropping vacuous strict inequalities.

```js
const D=1867320, mod=x=>(x%D+D)%D, gcd=(a,b)=>b?gcd(b,a%b):a;
const shapes=[[[1],[0,2,1],[0,2,1]],[[2],[0,3],[0,1,1,1]],
 [[0,1],[1,2],[0,2,1]],[[2,1],[0,1,1],[0,3]],
 [[2,1],[1,2],[0,3]],[[1,1],[0,2],[0,3]]];
function spectra(d,[k,...M]){
 const U=n=>Array.from({length:n-1},(_,i)=>i+1).filter(x=>gcd(x,n)===1);
 const cubes=new Set(U(d).map(x=>x**3%d)),a=U(d).find(x=>!cubes.has(x));
 const blocks=[],out=[];
 for(let n=3;n<=54;n++){
  const split=n%d===0,H=U(n).filter(x=>!split||cubes.has(x%d));if(H.length>6)continue;
  let b=1;while(split&&(b%d!==a||gcd(b,n)>1))b++;
  for(let j=0;j<(split?3:1);j++)blocks.push([0,1,2].map(h=>
   [...new Set(H.map(x=>x*b**((j+h)%3)%n).map(x=>Math.min(x,n-x)*D/n))]));
 }
 function rec(ms,S,i){
  if(ms.length){
   for(let j=i;j<blocks.length;j++){
    const c=blocks[j][0].length;
    if(ms[c-1]===ms[0]&&!S.some(([L])=>L===blocks[j]))
     rec(ms.slice(c),[...S,[blocks[j],ms[0]]],ms[c]===ms[0]?j+1:0);
   }
  }else out.push([0,1,2].map(h=>{
   const P=[...Array(k).fill(D/2),...S.flatMap(([L,m])=>L[h].flatMap(x=>Array(m).fill(x)))];
   return [...P,...P.map(x=>-x),...Array(7-2*P.length).fill(0)].sort((a,b)=>b-a);
  }));
 }
 rec(M,[],0);return out;
}
const tests=new Map();
for(const t of ['1 7 7','27 36 47','17 37 47','17 27 57','27 26 57',
 '267 146 367','167 247 357']){
 const S=t.split(' '),r=S[0].length;
 for(const perm of ['012','021','102','120','201','210'])
 for(let i=0;i<7;i++)for(let j=0;j<7;j++){
  const k=(14-i-j)%7,a=Array(9).fill(0);let z=-r*((i+j+k)/7);
  [...perm].forEach((p,h)=>{for(const y of S[p]){
   let x=Number(y)-1+[i,j,k][h];if(x>=7){z++;x-=7;}
   if(x<3)a[3*h+x]++;if(x>3)a[3*h+6-x]--;
  }});
  if(a.filter(x=>x===1).length>=2*z)tests.set([...a,z].join(),[...a,D*z]);
 }
}
function passes(a,b,c){for(const t of tests.values())if(
 a[0]*t[0]+a[1]*t[1]+a[2]*t[2]+b[0]*t[3]+b[1]*t[4]+b[2]*t[5]
 +c[0]*t[6]+c[1]*t[7]+c[2]*t[8]>=t[9])return false;return true;}
function chain(T){
 const n=T[0].length;if(n===1)return [{T}];
 const V=T.map(row=>{const R=row.map(mod);
  const P=[...new Set(R)].map(x=>[x,R.filter(y=>y===x).length]);
  const m=Math.max(...P.map(z=>z[1]));return P.filter(z=>z[1]===m);});
 for(const a of V[0])for(const b of V[1])for(const c of V[2]){
  const A=[a,b,c],N=2*n-a[1]-b[1]-c[1],l=mod(a[0]+b[0]+c[0]);
  if(N>=n||N<1||!l||A.some(([x,m],i)=>m+N<n||T[i].some(y=>!mod(y-x+l))))continue;
  const B=[0,0,D-l],T1=T.map((row,i)=>[
   ...row.map(mod).filter(x=>x!==A[i][0]).map(x=>mod(x-A[i][0]+l+B[i])),
   ...Array(A[i][1]+N-n).fill(B[i])]);
  const C=chain(T1);if(C)return [{A,l,B},...C];
 }
 return null;
}
function hodge(C){
 if(!C)throw Error('no chain');
 let rows=C.at(-1).T.map(V=>V.map(x=>[mod(x),0])),h=[1],par=[0];
 for(let j=C.length-2;j>=0;j--){
  const {A,l,B}=C[j],k=D-l;
  const delta=h.map((n,p)=>par[p]-l*n),non=h.map(()=>0),carry=h.map(()=>0);
  const next=rows.map((V,i)=>V.flatMap(([ex,p])=>{
   const x=mod(ex-B[i]);if(!x)return [];
   if(x+k===D)throw Error('resonance');
   const c=+(x+k>D);delta[p]-=D-x;non[p]++;carry[p]+=c;
   return [[mod(x+k),p+c]];
  }));
  const h1=[...h,0].map((m,p)=>((delta[p-1]||0)-(delta[p]||0))/D-m+(non[p-1]||0));
  if(h1.some(x=>x<0||!Number.isInteger(x)))throw Error('bad h');
  const par1=h1.map((m,p)=>(delta[p]||0)+D*((h[p]||0)-(carry[p-1]||0))+k*m);
  rows=next.map((V,i)=>{const r=h1.slice();for(const [x,p] of V){r[p]--;par1[p]+=D-x;}
   if(r.some(x=>x<0))throw Error('multiplicity');
   r.forEach((v,p)=>{for(let s=0;s<v;s++)V.push([0,p]);});
   return V.map(([x,p])=>[mod(x+A[i][0]),p]);});
  if(par1.reduce((x,y)=>x+y)!==0)throw Error('degree');
  h=h1;par=par1;
 }
 return h.filter(Boolean).join('');
}
for(const d of [7,9,13,19]){
 const tally={};const counts=shapes.map(S=>{
  const [L,M,N]=S.map(x=>spectra(d,x));let count=0;
  for(const a of L)for(const b of M)for(const c of N)
   if([a,b,c].some(x=>x[0].some((k,i)=>k!==x[1][i]))&&passes(a[1],b[1],c[1])&&passes(a[2],b[2],c[2])){
    const h=hodge(chain([a[0],b[0],c[0]]));tally[h]=(tally[h]||0)+1;count++;
   }
  return count;
 });console.log(d,counts,tally);
}
```
