# Referee report: symmetry of a sextic line with primitive cubic multiplication

**Conclusion.** The high-order exclusion in §§1–5 of `ix-k3-linear-trial` survives an independent calculation, including the lower-dimensional coefficient strata. There is a stronger exclusion: **order five is impossible**, not just a generic order-five example or a smooth endpoint. Thus the plane stabilizer is cyclic of order **1, 2, 3, 4 or 6**, or dihedral of order **6**. Order-six homologies are impossible as in the trial; two more restrictions on order six are given at the end. This is a necessary condition only. It constructs no line and no Hodge correspondence. The order-five proof below includes a shorter independent route just for the dihedral group of order ten.

Work over the complex numbers (by spread and embedding for characteristic-zero data), with a pencil of sextics without fixed component, smooth general member, nonconstant polarized moduli map, very general double plane of Picard number one with full transcendental endomorphism field a totally real cubic E. No integrality of the E-action or algebraicity of a Hodge tensor other than divisor classes is used. Write M for the primitive integral K3 lattice, V for its rationalization (rank 21, absolute discriminant 2), T for ordinary local inertia in a trivialization with the central equation nonzero as a polynomial, m for the local discriminant order, and D for an inertia after cyclic descent. A *vertex* is a coordinate point of the plane. All weighted forms below are written up to nonzero constants, with zero coefficients explicitly allowed unless otherwise specified.

## 1. Checks of the global argument and local conventions

* In a marking on the universal cover, discard the proper Hodge loci of all rational endomorphisms. A remaining Hodge endomorphism is Hodge identically by the identity theorem, with constant scalar on the period line (finite spectrum). That scalar determines it at a very general point, by simplicity. Consequently monodromy and the fibre isometries used in descent commute with E, not just its isomorphism class: conjugate, transport and compare the scalar on the period. The adjoint on E is trivial. The trace form has signatures (2,5), (0,7), (0,7). A unipotent power of a quasi-unipotent local inertia is trivial at a definite embedding and hence over E. Thus all local monodromies are finite. After finite base change the period extends **inside** its domain (bounded convex realization and a supporting hyperplane if a limit were on the boundary). This excludes any semistable sextic whose GIT class is on the type II/III boundary away from the triple conic; it does not exclude arbitrary non-ADE members. See [Laza, Thms. 1.3, 1.6, 1.9, Remark 1.4 and Fig. 2](https://arxiv.org/pdf/1205.3144#page=6). At an ADE endpoint the resolved K3 carries the limiting Hodge E-action on the whole primitive part. Both its algebraic and its transcendental rational parts are E-spaces; the active real transcendental block contains a positive two-plane. Hence rho is 1 mod 3 and at most 16, so the sum of the exceptional root ranks is at most 15.
* [Zarhin](https://doi.org/10.1515/crll.1983.341.193) and [André normality, e.g. Thm. 2.6 here](https://benjamin-bakker.github.io/andre.pdf#page=6) give connected monodromy the restriction of scalars of the corresponding SO(7). The derived generic group is Q-simple up to centre, and finite monodromy would make the period constant after finite cover (bounded realization and extension over the completed base suffice). Each complex rank-seven constituent stays irreducible on any finite cover. An isometry preserving h at a very general point acts on V by an element of E of square one, hence by identity or deck, and Torelli is faithful. The stabilizer in PGL(3) injects into PGL(2), is finite by nonconstancy, and acts linearly on the pencil via the degree-six representation twisted by the appropriate determinant square. A Klein four is impossible: in dimension two its commuting finite-order lifts would be simultaneously diagonal, giving cyclic projective image. The finite subgroup list leaves cyclic and odd-rotation dihedral groups.
* For weights (a,b,0) modulo n let F,G have weights p,q. Then q-p is a unit. On the punctured quotient base take the lifted rotation at F and ordinary inertias at other orbits, and define the remaining endpoint by the relation. Plane pullback and the square root of the polynomial multiplier on w identify fibres. Lifts differing by deck differ by -1 on M. Locally at either endpoint we have D^n = ±T; for even n the sign is (-1)^p or (-1)^q. Indeed choose a generator giving a positive 1/n turn of the parameter, a unit power of the chosen generator; the power is odd for even n. The global choices differ from this description only by signs. On an ADE endpoint and modulo the root lattice the action is geometric, by specialization or excising the Milnor balls. On the roots it permutes the blocks over the singular points and differs from the geometric action by local Weyl actions. In particular over a nontrivial orbit of singular points **both** traces on that orbit are zero. At a single A1 the possible change is +1 to -1. A power of the geometric lift lying in the local Weyl group must preserve the positive system and hence be trivial. Thus n divides the order of D. One may avoid this last general Weyl assertion in the order 10,11 applications: a missing prime 5 or 11 on the quotient by the at most five roots would give a geometric automorphism of that prime order acting trivially off them. It would be symplectic, impossible with so small a coinvariant rank (for 5 the rank is 16; 11 is already impossible on five roots). See [Garbagnati–Sarti](https://arxiv.org/abs/math/0603742) and the Weyl-cover discussion in [Casalaina-Martin–Laza](https://arxiv.org/abs/1007.0265).
* The three quintic partials on the product of the plane and the parameter line have total intersection 75. The discriminant is a semi-invariant of determinant weight 150, by the resultant or by central scalings. Perturbing the line near one member gives m ordinary nodal reflections. Thus det T = (-1)^m and rank(1-T) <= m is divisible by 3; m=1 cannot occur. More generally the multiplicity of a rational cyclotomic factor Phi_d of any finite E-linear operator is a multiple of 3 unless E is contained in Q(zeta_d). Indeed the degree over E is phi(d) or phi(d)/3, the latter only for that containment (the cyclotomic extension is abelian). It must be at most 7. In particular the rational trace is a multiple of 3 when none of the occurring orders admits a cubic subfield. A primitive order 8 factor is allowed only in multiples of three; 11, 15, 16, 17, 20, 22, 24, 25, 30, 32, 40 and 50 are impossible.
* For a **reduced** central branch curve the discriminant order is the sum of the Milnor numbers plus I(F,G)-1 at each singular basepoint. Away from the base this is the gradient length for the local quotient by a unit. At a singular basepoint the other member must be smooth, so take it as coordinate y, with family f+t y. Eliminate t in the three incidence equations to obtain (f_x, f-y f_y). On a parametrized polar branch f_x=0, y is not identically zero (no common component), f is not identically zero (reducedness and differentiation), and ord f = ord y + ord f_y > ord y. The leading coefficient ratio (y f_y)/f equals ord f / ord y, strictly greater than one. This coefficient check, not merely equality of orders, is needed to preclude cancellation. With polar multiplicities, the length is I(f_x,f_y)+I(f_x,y) = mu + I(f,y)-1. Conservation of the incidence length gives the discriminant order. In particular at a base node the smoothing exponent is I(F,G); an **even** exponent contributes no non-1 eigenvalue. Never count all base nodes as reflections.
* For a nonreduced member with support R of degree b, a general perturbing sextic gives 6b distinct basepoints on R; the incidence has Euler number 3+6b by projection to the plane. Comparing with smooth Euler number -18 and transverse one-node intersections elsewhere gives the multiplicity of the discriminant at this polynomial: e(R)+54-6b. A particular line can only increase it. The inequality e(R) >= 3b-b^2 follows from smoothing a reduced plane curve (the correction is the sum of its Milnor numbers); b<=5 gives m>=14, b<=4 gives m>=26. A reduced member with m<=5 is ADE by the multiplicity bound mu >= (mult-1)^2 and the elementary low-multiplicity classification (a triple tangent already has mu>=6). At isolated singularities the non-1 spectrum of T is the sum of the non-1 local spectra, even if the total family is singular: use the nearby and vanishing cycle triangle and proper base change, e.g. [Takeuchi, §§2–3](https://arxiv.org/html/2308.09418v1#S2). In transverse ADE smoothing use Coxeter, and for A_k use the reduced permutation on the k+1 roots after completing the square. For a reduced base scheme all singularities are off the base; if **all members are reduced and at worst ADE**, m equals the rank of 1-T at each point, so the discriminant is a cube. This statement would not follow from only the ADE members being transverse if other kinds of bad members remained.
* A coordinate line, or any moving line in an individual general plane, cannot restrict the branch polynomial to a square or zero. A square gives an integral divisor of h-degree one in its inverse image; zero contradicts smoothness. This simple test is used also when some displayed coefficients vanish.

For a smooth endpoint the lift on the central K3 itself must satisfy the E-spectrum test. Lefschetz gives tr_V = e(Fix)-3. An involution must have even branch form (the odd form has a fixed line component). With w fixed one gets a genus-two curve and no point at the opposite vertex; the two multiplicities are 8 and 13. An order-three homology gives the genus-two curve and two points, with 1-multiplicity 5. Distinct order-three weights with a nonzero form weight give three points, with 1-multiplicity 7. The remaining distinct order-three case requires all three pure sixth powers by vertex smoothness; for an order-nine generator that forces equal weights modulo 3, a contradiction. For order five, distinct weights give trace r, the number of off-branch vertices; (21+4r)/5 must be integral, so r=1, giving multiplicity 5. A homology gives trace -4 and multiplicity 1. For prime l>=7 shift the weights to put the form in weight zero. Nonzero vertex weights must be permuted by multiplication by -5. Its orbit length is at most three, forcing l=7, with three distinct weights summing to zero. The order-seven lift is symplectic; the three fixed vertices give 18 nontrivial eigendirections, all algebraic, impossible. Taking powers proves both endpoints singular for n>=4.

## 2. The orbit budget, independently checked

Write r for the sum of the rational ranks of 1-C over representatives of nonendpoint orbits with ordinary inertia C. If r=0, the descended monodromy is cyclic, impossible. For r=3 it is an irreducible triple A,C,B^{-1}, B=AC, C a reflection over E. Trivial punctures can be filled by the finite-period extension. The reflection vector is cyclic for A and B by irreducibility. Finite A,B therefore have simple spectra, disjoint by the rank-one determinant identity (the projection of the vector to each A-eigenline is nonzero, and the pairing with its reciprocal component is nonzero). Normalize their unique real roots to +1,-1. For an irreducible hypergeometric triple, [Fedorov, Prop. 2.6 and Thm. 1](https://arxiv.org/pdf/1505.01704#page=4) gives the Hodge multiplicities up to shift by counting `#alpha<beta_k - k` on the full sorted lists. This is the complex statement, not the stronger reverse-pair indexing hypothesis of his real theorem. Rigid identification follows also by diagonalizing A and using the residues of g/f to determine the two factors of the rank-one difference up to diagonal conjugation. Rational spectra alone would give identical Hodge profiles at the three places.

For reproducibility, this independent enumeration uses only fractions in (0,1/2) for the conjugate pairs. The middle count is zero, the other half the reversed negatives. Unsplit orbits have totient <=6. Split orbits require totient 6,12,18; the full corresponding lists of orders are (7,9,14,18), (13,21,26,28,36,42), (19,27,38,54), by p-1 dividing the totient and the usual prime-power factorization. Each cyclotomic group here has a unique cubic quotient, conductor d=7,9,13 or 19. The following is short Python 3 reproduction code (the enumeration for this review was evaluated in JavaScript with the same coset and counting rules).

```python
from math import gcd
from fractions import Fraction as Q
from itertools import combinations
U = lambda n: [a for a in range(1,n) if gcd(a,n)==1]
for d in (7,9,13,19):
    cubes = {pow(a,3,d) for a in U(d)}
    v = next(a for a in U(d) if a not in cubes)
    blocks = []
    for n in range(3,55):
        s = 3 if n%d==0 else 1
        if len(U(n))>6*s: continue
        L = [[Q(a,n) for a in U(n) if 2*a<n and
              (s==1 or a*pow(v,i,d)%d in cubes)] for i in range(s)]
        blocks += [tuple(L[(j+k)%s] for k in range(3)) for j in range(s)]
    sets = [S for m in (1,2,3) for S in combinations(range(len(blocks)),m)
            if sum(len(blocks[j][0]) for j in S)==3]
    expand = lambda S,i: sorted(x for j in S for x in blocks[j][i])
    def h(A,B):
        return sum((sum(x<y for x in A)-j)**2 for j,y in enumerate(B))
    for S in sets:
        for T in sets:
            if set(S).isdisjoint(T) and [h(expand(S,i),expand(T,i)) for i in range(3)]==[1,0,0]:
                print(d,expand(S,0),expand(T,0))
```

I found four rows, all d=7: the trial's I, II and their swap-plus-half-shift. The dyadic contradiction checks out. In particular it is essential that the actual descended operators preserve M. Let L=M intersect im(1-C). The index of M's pairing image in L-dual is at most two by primitivity and the discriminant of M. Twice this image is in L since 1-C is twice projection; thus 1<=v2(det L)<=4, using evenness in odd rank for the lower bound. In `g/f=1+sum d_k X^{-k}` the coefficients are (1-C)A^k on L_Q; d_0 for the Gram calculation is 2. With t=zeta_7+zeta_7^{-1}, u=t^2-2, w=1-t-t^2 the two pairs of cubic trace polynomials (f=(X-1)X^3 F(X+X^{-1}), g=(X+1)X^3 G(X+X^{-1})) are

    I   s(s+1)(s-u)             (s²-s-1)(s+w)
    II  (s+1)(s²+us+w-1)       s(s+t)(s+u).

The d_1's are -(1+t), +(1+t). Hence L and its dual at 2 are modules over the unramified cubic integers (t^3+t^2-2t-1 is irreducible modulo 2), forcing v2(det L)=3. For U=(d_|i-j|) with i,j=0,...,6, the resolvent expansion gives the factorization into the two Vandermonde matrices of lambda^i, lambda^{-j} and diagonal entries g(lambda)/(lambda f'(lambda)) over the roots of f. Thus det U = product g(lambda) = -2G(2)F(-2)Res(F,G)^2. In each row the reductions of the cubics are coprime over F_8, and exactly one evaluation has valuation one (I: F(-2); II: G(2)), the other zero. The Gram determinant of the full sublattice sum A^i L is (det L)^7 times the norm of det U/2^7, of valuation 21+6-21=6, whereas every full sublattice of M has odd valuation. The swapped and shifted systems give the same contradiction after inversions and signs. This proves

    r >= 6,                  m_F + m_G <= 75 - 6n.                 (1)

It is not a prohibition of covers killing the reflection. At n>=12 (1) contradicts m_F,m_G>=2. At 11 one endpoint has m<=4 and is ADE, impossible because Phi_11 cannot occur in an E-space of dimension seven.

## 3. Exact support calculation and local smoothing rule

I obtained the same 5,3,3,2 equivalence classes at orders 7,8,9,10 respectively. A convenient reproduction independent of any Gröbner or generic-coefficient assumption follows. Each full eigenspace support is a superset of every specialization. To be admissible its union must have an exponent at least five at every vertex, no empty edge or singleton even edge, and affine difference lattice all of Z² (otherwise a nonidentity diagonal plane symmetry fixes every member). For the discriminant each monomial uses 75 factors with barycentre (2,2,2), and the number j of G-factors obeys `75p+(q-p)j = 150(a+b) mod n`. Extremal j for the continuous barycentric constraint require at most three points. The following integer/fraction implementation also tests segments and singletons. The output may use other representatives related by permutation and interchange.

```python
from itertools import combinations, permutations
from fractions import Fraction as Q
from math import gcd
D6 = [(i,j,6-i-j) for i in range(7) for j in range(7-i)]
def det(P,R): return P[0]*R[1]-P[1]*R[0]
def ok(U):
    for i in range(3):
        edge=[v for v in U if v[i]==0]
        if max(v[i] for v in U)<5 or not edge: return False
        if len(edge)==1 and not any(k%2 for k in edge[0]): return False
    d=[(i-U[0][0],j-U[0][1]) for i,j,k in U[1:]]
    return gcd(*(det(P,R) for P,R in combinations(d,2)))==1

def interval(F,G):
    U=[(i-2,j-2,w) for w,A in enumerate((F,G)) for i,j,k in A]
    vals=[75*w for x,y,w in U if not (x or y)]
    for P,R in combinations(U,2):
        if not det(P,R) and P[0]*R[0]+P[1]*R[1]<0:
            a,b=(abs(X[0])+abs(X[1]) for X in (R,P))
            vals.append(Q(75*(a*P[2]+b*R[2]),a+b))
    for P,R,S in combinations(U,3):
        a,b,c=det(R,S),det(S,P),det(P,R)
        if a*b>0 and b*c>0:
            vals.append(Q(75*(a*P[2]+b*R[2]+c*S[2]),a+b+c))
    return (min(vals),max(vals)) if vals else (76,-1)
def key(A,B):
    return min(tuple(sorted(tuple(sorted(tuple(v[i] for i in p) for v in S))
                            for S in (A,B))) for p in permutations(range(3)))
for n in range(7,11):
    seen=set()
    for a in range(n):
        for b in range(a,n):
            if gcd(a,b,n)!=1: continue
            for p,q in combinations(range(n),2):
                if gcd(q-p,n)!=1: continue
                F,G=([v for v in D6 if (a*v[0]+b*v[1])%n==k] for k in (p,q))
                if not F or not G or not ok(F+G): continue
                K=key(F,G)
                if K in seen: continue
                L,H=interval(F,G)
                S=[j for j in range(2,74) if L<=j<=H and
                   (75*p+(q-p)*j-150*(a+b))%n==0]
                if S and S[-1]-S[0]>=6*n:
                    seen.add(K); print(n,a,b,p,q,F,G,S[0],75-S[-1])
    print(n,len(seen))
```

**Weighted smoothing rule used below.** For a positive-weight leading family with isolated central hypersurface singularity, semi-weighted-homogeneous higher central terms preserve the Milnor number. In the instances below the leading nonzero fibre is smooth or has just isolated ADE singularities. On the leading smoothing at t around zero, monodromy acts by multiplying each variable of weight b by exp(2 pi i b/L), L the weight of t. On a smooth Milnor fibre its reduced trace equals the fixed Euler number minus one. This gives the actual answer when the nonzero leading fibre is smooth. Here are details including the slightly stronger version needed below:

Rescale to |t|=1 by the weights. On fixed rescaled compacta the higher terms converge in C^1 to zero, uniformly also through the linear homotopy of their coefficients. In the outer annulus divide instead by the weighted radius; |t| divided by radius^L is uniformly small there after choosing the inner rescaled radius large. Smoothness and transversality on the unit weighted sphere follow from the isolated central singularity and the weighted Euler field. Shrink the original ball to control higher terms. This gives an isotopy outside little moving balls around the isolated singularities of the leading nonzero fibre. Inside, the true nearby fibre smooths those singularities. Collapse the little Milnor pieces to their cones. The leading singular fibre's H² injects, and the quotient is the sum of the new ADE vanishing spaces: the reduced local H¹ is zero and the local H² restrictions are onto by the nondegenerate negative intersection matrices of the disjoint vanishing lattices. This comparison commutes with the loop, including permutations of the little balls. In particular the leading singular fibre has reduced cohomology only in dimension two of rank mu minus the sum of its residual ADE ranks; this also follows by the exact sequence of the collapse from a smooth Milnor fibre. The usual bouquet result for an arbitrary smoothing here follows by path connectedness of the smooth locus of the local versal deformation, using a common Milnor boundary. Thus the leading trace still gives an actual subcharacter. Fixed Euler numbers can be taken on compact truncated fibres; the fixed plane curves used below are covers of a disc containing all the small branch points. When a power acts as sheet exchange on w it acts by -1 on reduced cohomology: take the Milnor box with contractible projected base and use rational cohomology of the finite quotient. Equivalently use the suspension involution. A transverse plane-curve monodromy is negated on suspension.

## 4. Orders 7–10, including missing coefficients

The strings here denote exponents ijk. Parentheses are simultaneous lower bounds and residue classes modulo n. They agree with the trial's representatives.

    10 (1,8) 006 051 213 420       | 141 303 510       (10,5)
       (1,6) 006 051 231 411       | 105 150 330 510   (10,5)
     8 (1,3) 006 150 222 510       | 015 231 303       (8,3)
       (1,4) 006 024 042 060 411   | 105 123 141 510   (6,5)
       (1,4) 015 033 051 402 420   | 105 123 141 510   (2,9)
     9 (1,8) 006 114 222 330       | 042 150 501       (9,12)
       (1,6) 006 033 060 312       | 204 231 510       (3,9)
       (1,4) 006 123 240 510       | 051 204 321       (6,6)
     7 (1,2) 006 132 321 510       | 051 114 240 303   (3,2)
       (1,2) 006 132 321 510       | 024 150 213 402   (4,8)
       (1,2) 006 132 321 510       | 060 123 312 501   (6,6)
       (1,3) 006 123 240 411       | 051 105 222 510   (5,7)
       (1,3) 015 132 303 420       | 051 105 222 510   (5,7)

**10.** Equality in (1) gives m_G=5. The odd-weight ADE endpoint has D^{10}=-T and order divisible by 5. Only orders 5 or 10 with that prime factor are possible in E-rank seven: the next totients are 8 or >=20 and none with a cubic split is <=18. The corresponding at least four E-dimensions have T=-1, exceeding m_G.

**8.** At odd-weight G, an invariant of T would require a primitive sixteenth root of D. Therefore m_G>=21 and m_F<=6. The first row is impossible; the next two force m_F=6,2 respectively. In row two at x, G has nonzero linear y and on its branch y=O(z^5); F has only yz and terms of degree six there, so I>=6. In row three F vanishes to order at least two, G vanishes at x, and I>=2. The exact budgets force just a single node and even smoothing order in both rows. Therefore T=1 and D^8=1, requiring trace divisible by three. For the geometric lift of weights (1,4,0) take w of weight 0,2 respectively. The exceptional conic contributes fixed Euler number two. In row two y,z must both be off the branch (otherwise an extra singularity); their fibres contribute zero and two fixed points. In row three both are on the branch and contribute one each. Hence geometric primitive trace 1. The only local Weyl change subtracts two or zero; changing the lift may reverse sign. Neither sign of 1 works.

**9.** In row one the two x,y singular basepoints of F each have multiplicity >=3, giving m_F>=2(4+2)=12 if reduced, else >=14; m_G>=12 contradicts (1). In row two x² divides G, so m_G>=18 by the residue; F at x costs at least four. In row three G has multiplicity >=3 at x and germ a x²+b y⁵+c x³y² at z, costing at least four each if reduced. Thus m_G>=15 and m_F=6. At y the F germ is a z⁶+b x z³+c x²+d x⁵, with perturbing equation beginning in z. If c=0 the multiplicity already costs too much. Otherwise completion of the square gives A5 or worse; the base excess forces exactly A5 and no other singular point. The linear z perturbation gives five roots on the t^{1/5} scale and one residual root (Weierstrass preparation after splitting the square). The 5-cycle plus fixed point has rank four, impossible.

**7, first row.** Write G=a y⁵z+b xyz⁴+c x²y⁴+d x³z³. The terms with a,d and F's z⁶,x⁵y are forced by vertex smoothness or a split edge. At z the singularity is transverse E8 if b=0 (forbidden Phi_30), otherwise a transverse node. At x the perturbation begins in y. If c is nonzero use w²=y⁴+z³+t y, weights (3,4,6;9). Of the nine powers, six have fixed Euler number 1, two give the curve w²=y⁴+t y of Euler number -2 and the identity gives 7. The reduced invariant rank is zero and the contribution is six. If c=0 use w²=z³+y⁵z+t y, weights (2,5,15/2;13); mu=13 and the thirteenth power is deck. There are no other boundary singularities. On the torus the support is a parallelogram of index seven, giving a+bU+cV+dUV up to a unit. Its only possible extra singularities are seven nodes, none for c=0. They are a single orbit with equal smoothing parity, so they contribute zero or seven, not necessarily seven. The total rank is 7 or 14.

**7, second row.** In G=a y²z⁴+b xy⁵+c x²yz³+d x⁴z² the terms a,b,d are forced. At x this is A4 with linear y perturbation, giving a 4-cycle and one fixed root. At z it is a y²+c x²y+d x⁴+b xy⁵, transverse A3 unless c²=4ad, when the critical substitution y=-(c/2a)x²+O(x^9) gives A10. The latter gives an impossible primitive eleventh root. The former gives Phi_4 twice in total. On the torus the b-term is the single exponent off the line of the other three, excluding a zero critical point, and the remaining boundary is smooth.

**7, third row.** Use F=a z⁶+b xy³z²+c x³y²z+d x⁵y. The a,d and G's y⁶ are forced. Only y is singular, and it is off the base (on the torus a is the only off-line term). For b nonzero, shift z by c x²/(2b) in the y chart. This is D6 if c² differs from 4bd, with one Phi_10, and D13 otherwise (nonzero x^12), rank 13. When b=0 and c nonzero, the two primitive Newton edges (5,0)–(3,1)–(0,6) have distances 5 and 18. The plane characteristic determinant det(1-uT_curve) is (1-u)(1-u^18)/(1-u^6) by [Varchenko's formula](https://arxiv.org/html/2308.09418v1#S3); degree 13 and no root -1. The remaining Brieskorn pair (5,6) has no curve -1 either, giving suspended rank 20. All fail.

**7, rows four and five.** G=a y⁵z+b xz⁵+c(xyz)²+d x⁵y, with a,d forced. If b is nonzero all vertices are smooth; after division by (xyz)² the three nonconstant characters give aU+bV+d/(UV) under an index-seven isogeny. Its critical points have nonsingular Hessian and distinct critical values. Thus G is smooth or has an orbit of seven nodes. The plane weight sum and the w weight are both 4, so the lift to the resolution is symplectic, impossible by the 18 nontrivial eigendirections. If b=0 and c nonzero the one-parameter weights (1,1,-2) give the type III limit (xyz)². If b=c=0 the fourth row has a square edge. In the fifth, at z the germ y⁵+x⁵y has mu=21 and on F=0 one has y=O(x³), giving I>=8, m_G>=28. F at x,y has base multiplicities >=2,3 costing at least 2+6 or the nonreduced bound. The sum exceeds 33. This completes the high orders.

## 5. Homologies: six as in the trial, and also five

For order six acting on x, the only possibility off the fixed line is F=P_6(y,z)+a x⁶, G=xQ_5 or x⁵Q_1. The latter has m_G>=45 from the total x exponent 150. In the former a is nonzero by smoothness and P is not a square; P has a multiple root since F cannot be smooth. At a root of multiplicity k>=2 the perturbing Q is a unit. Use the leading family w²=x⁶+u^k+t x. For descent by s=t⁶, put X=t x; then w²=X⁶/s+u^k+X. The quotient Milnor exponents are i/5+j/(5k)+1/10 for 0<=i<5, 1<=j<k, up to overall sign of the operator and inversion. To check this and the order-five version at once, replace 6 by N, 5 by h=N-1, and 1/10 by 1/(2h). Rescale by s-weights (1/h,1/(hk),1/(2h)) on (X,u,w). For a power r not divisible by h only the origin is fixed. For h dividing r put epsilon=(-1)^{r/h}, eta=exp(2 pi i r/(hk)). The reduced trace is h epsilon times the sum of eta^j, 1<=j<k, by counting N points if only X is fixed, otherwise using the double or k-fold disc cover branched at the N simple roots, or the identity. This is the stated character. Higher terms can be removed equivariantly in the weighted rule. Nontrivial Nth powers survive globally by ordinary vanishing cycles. For N=6, k=3,4,5 yield forbidden orders 30,20,50 respectively (for k=3 use i=j=1). For k=2 each root gives one ordinary Phi_5; at most two such roots are possible without P a square. This verifies the trial's exclusion.

For order five a homology has F=P_6(y,z)+x⁵ L_1(y,z), G=x^q Q_{6-q}(y,z) with 1<=q<=4, allowing an additional a x⁶ only for q=1. A weight-zero form must occur or the line x=0 is fixed in the pencil. P is nonzero and nonsquare. If L=0, smoothness at the x vertex forces q=1, a nonzero. Replacing x by t^{-1/6}X in F+tG gives the order-six pencil P+a X⁶+t^{5/6}XQ; its general fibres are the same up to projective equivalence after finite parameter changes. Nonconstancy excludes Q=0. We have just excluded it.

Now L is nonzero. Singularities off x=0 can occur only at a common **simple** root of P and L: the partial in x forces L=0, and then P=0, with the remaining equation for x⁵ giving five nodes in one orbit. At a multiple root of P on x=0 general smoothness forces q=1 and Q a unit. If L is nonzero there, the leading family w²=x⁵+u^k+t x gives the formula above with N=5. For k=3,4,5 the choices i=0,j=1 give orders 24,16,40 (also forbidden after a sign); the fifth powers are nontrivial. Each k=2 gives one ordinary Phi_4 and one -1, by the 4-cycle plus fixed point. There can be at most two such roots.

At a shared multiple root of P,L the leading equation is w²=u^k+u x⁵+t x. With d=4k+1 the weights (u,x,w;t)=(5,k-1,5k/2;d) give mu=d. The nonzero leading smoothing is smooth by the critical equations. For k=2,3,4,5 both 5 and k-1 are prime to d, so powers not divisible by d have fixed Euler number one. The dth power is identity for even k and deck for odd k. Thus the reduced eigenvalues are all roots of X^d-(-1)^k once each. For k=2 a single Phi_3 is impossible; k=4 gives a primitive seventeenth root. For k=3,5 there is one -1, with room for at most one further double root in P, so the multiplicity cannot reach three. No off-line orbit exists when L has a shared multiple root. This completes the multiple-root cases (unshared double roots alone violate the Phi_4 count).

If P is squarefree the only possible bad F is the orbit of five nodes just described. Their common smoothing parity makes their total rank either five or zero. In the latter case T=1 and D^5=1 up to sign. The fixed genus-two curve and the one opposite point give geometric trace -4; permutation of the five nodes leaves it unchanged up to sign. This is not divisible by three. This last check is needed: when q=1 the five nodes can all be basepoints without a fixed component.

## 6. Distinct order-five weights: reduction and the opposite-character pair

Every three distinct weights modulo 5, after a shift, permutation and unit multiple, are (1,-1,0). Write the character spaces of weights 0,1 as

    Z = a z⁶ + b xy z⁴ + c (xy)² z² + d (xy)³ + e x⁵z + f y⁵z,
    F = x(A z⁵ + B xy z³ + C (xy)² z) + y⁴(D z² + H xy) + J x⁶.

Weight -1 is F'(y,x,z) with independently primed coefficients. Weights ±2 have no exponents >=5. Write P(u)=A+Bu+Cu², R(u)=D+Hu. On the torus z=1, u=xy, v=x⁵, multiplication by x⁴ makes F

    J v² + P(u) v + u⁴ R(u).                                      (2)

This is an étale degree-five torus coordinate change. When J is nonzero the discriminant in v is P²-4J u⁴R. For J=0, with R nonconstant linear, a singularity on the torus requires a common nonzero root of P,R; factoring out the common linear factor shows that there are either no torus singularities or five ordinary nodes (if P has a double root there, no such node). With R a nonzero constant and J=0 there are none.

**All three vertices regular.** If A,H,J are nonzero, F has at worst ADE singularities: (2) has nonzero discriminant polynomial of degree five, and a multiple nonzero root gives an A-type singularity. On x=0 a missing D gives a line and five simple nodes, and the other boundary intersections away from vertices are simple. Every singular orbit has size five, so the Picard bound forces the local root rank <=3. Hence the ordinary inertia has orders dividing 12, including at singular basepoints. D^5=±T has only cyclotomics with orders dividing 60, none with a cubic subfield. The geometric lift of order five has four fixed points (only x off the branch), trace 1. There is no trace change on the permuted root orbits, contradicting divisibility by three. For Z, nonzero a,e,f likewise give only ADE: use e v²+(a+b u+c u²+d u³)v+f u⁵, with nonzero discriminant of degree <=6, and the possible line z=0 meets the residual quintic simply. The lift is symplectic and has four fixed points, so 16 nontrivial eigendirections are algebraic, impossible. Consequently weights ±2 cannot occur at all: the other form must be regular at all vertices and supply every required jet. In every order-five case m_F,m_G are multiples of five by the discriminant weight, and their sum is at most 45.

### 6A. Opposite weights 1,-1: the endpoint with J=0 and H nonzero

Assume A,H nonzero, J=0. Then H' is nonzero by smoothness at x. The only possible singularities besides the x vertex are torus nodes as in (2): on z=0 the restriction is Hxy⁵; if D=0 the x=0 line meets the residual quintic in five simple points (these extra nodes too cause no factors other than X+1). At x the two germs start as

    z(C y²+B y z²+A z⁴)+y⁴(Hy+D z²),
    H' y + D' z² + A' y z⁵ + B' y²z³ + C' y³z + J' y⁶.

The following analysis for C nonzero applies also when H=0,D nonzero, with the additional y-vertex checked separately below.

* If C is nonzero and B² differs from 4AC, the leading central germ is D6. Take weights (y,z,w;t)=(4,2,5;6) and retain the leading H'y+D'z² perturbation. Its nonzero fibre is smooth unless r=-D'/H' is a root of C r²+B r+A. In that case shift y by r z²; the leading branch factors as Y(C zY+M z³+t H'), M nonzero, giving exactly three nodes. The leading rank is 6 or 3. The third power is deck, and the other nonidentity powers not divisible by three fix only the origin. Thus the leading character is respectively two copies or one copy of (X+1)Phi_6. In the latter case the three residual node spaces are cyclically permuted and give a signed 3-cycle, characteristic polynomial X³±1. The Phi_6 multiplicity at x is one or two, impossible with only extra nodes.
* If C is nonzero and B²=4AC, shift y=Y+r z² by the double root (r nonzero). Put c0=r⁴(Hr+D), k0=H'r+D'. When c0=0 the leading terms are C zY²+H r⁴ z⁸Y of weights (Y,z)=(7,1), a D16. This contradicts the ADE bound; H cannot vanish in this subcase with D or H nonzero. For c0 nonzero the central leading form is C zY²+c0 z^10, type D11. If k0 is nonzero use weights (Y,z,w;t)=(9,2,10;16), with leading perturbation t k0 z². The sole residual singularity is A3 at the origin, so the leading rank is eight. The eighth power fixes Y=0; w²=c0 z^10+t k0 z² is a double cover with nine distinct zeros, Euler number -7. Hence trace -8 on rank eight, giving forbidden primitive sixteenth roots. If k0=0 use t-weight 11 with perturbation t H'Y. This is smooth for nonzero t, and the nontrivial powers of order eleven fix only the origin; rank eleven gives a forbidden primitive eleventh root.
* If C=0, B nonzero, use weights (6,8,15;24) for w²=Hy⁵+B y z³+t H' y, of central mu 11. Its three residual nodes give leading rank eight. The twelfth power is deck; the eighth fixes z=0 with Euler number -3, giving trace -4. Thus primitive 24th roots occur (if all orders divided eight the eighth power would have trace eight).
* If B=C=0 the central ordinary quintuple has smooth leading perturbation by tH'y, fourth power deck, rank 16. Here P is constant so there are no torus singularities. If D=0 there may be five further nodes away from x, but the four copies of Phi_8 from x cannot be corrected by nodes.

### 6B. Opposite weights: the other endpoint patterns

By symmetry choose A nonzero (smoothness at z). If J,H are both nonzero we are done; if J=0,H nonzero use 6A. Thus H=0 and J' is nonzero by smoothness at y.

If J,D are nonzero, y is a transverse singularity. In its chart the germ is

    D z²+C x³z+J x⁶+B x²z³+A x z⁵.

Completion gives A5, or A10 if C²=4DJ and B is nonzero, or A15 if C²=4DJ and B=0. This follows also from z=x³v: the successive terms after division by x⁶ are Dv²+Cv+J, B x⁵v³, A x^10 v⁵; a double root of the first is nonzero. The last two cases give forbidden orders 11,16. For A5 the single Phi_6 cannot be corrected: (2) factors in discriminant as the product of two quadratics with no common nonzero root, so only nodes are possible elsewhere. If J nonzero and D=0, the restriction to x=0 forces A' nonzero (else a pure sixth power); by the preceding exclusions H'=D'=0. Now after x=t^{1/7}X, y=t^{-1/7}Y in F+tF'(y,x,z), divide by t^{1/7}. The new pencil has first form X P(XY) + J'Y⁶ and second Y P'(XY) + J X⁶ in z=1, parameter t^{5/7}. It has an order-seven plane action of weights (1,-1,0), excluded in §4. These parameter changes identify general surfaces after a common finite cover; they preserve both nonconstancy and the very general endomorphism and Picard conditions.

The remaining case has J=H=0. Smoothness at x,y forces H',J' nonzero, so A'=0 by the regular-vertex exclusion. Then D is nonzero by the x=0 edge. If C is nonzero, at y the transverse germ D z²+C x³z+B x²z³+A xz⁵ is A5. At x the C-nonzero cases of 6A apply. D11 gives a forbidden order; in D6 the x contribution has either no Phi_3 or one, and y contributes one, giving only one or two. There are no further singularities: R=D is constant, and on z=0 the line meets its residual quintic only at x,y.

If C=0, F=z²Q with Q=A xz³+B x² y z+D y⁴. This reduced quartic is singular at x, smooth off it (torus as in (2), and direct boundary check), and meets z=0 only at x. Thus e(Q)>=-3 and e(F_red)>=-2, forcing m_F>=22, hence >=25. The opposite form with A'=0,H'J' nonzero therefore has m<=20. Interchange x,y and drop primes for this opposite form. Its germ at z and perturbation are

    B x²y+C x³y²+D y⁴+H x y⁵+J x⁶,           t(A' y+...+D' x⁴),

where now A' is nonzero and the perturbing branch is y=O(x⁴). The intersection order is at least six. All other singularities are at worst A2 or nodes by (2): the discriminant has the factor u² with remaining factor of degree <=3; if D=0 the line x=0 meets its residual only at z. The germ is reduced (the torus discriminant is not identically zero, and the boundary has no repeated component).

* For B,D nonzero use the D5 leading model w²=B x²y+D y⁴+t A'y, weights (3,2,4;6). The two residual nodes are exchanged. On the leading rank three the third power fixes x=0 with Euler number -2 (reduced trace -3), and the square fixes the x-axis with reduced trace zero. This gives (X+1)Phi_6. The residual signed 2-cycle and all other points supply no Phi_6.
* For B nonzero, D=0 the leading x y(Bx+H y⁴)+t A'y has weights (8,2,9;16), central mu 10, two residual nodes and eighth power deck, hence forbidden order 16.
* For B=0, D nonzero and C² different from 4DJ, weights (2,3,6;9) give w²=D y⁴+C x³y²+Jx⁶+t A'y, smooth for nonzero t. The central mu is 15. Powers not divisible by three fix only the origin; the two nonidentity multiples of three fix x=0, reduced trace -3. The invariant rank is (15-6)/9=1, giving rank 14, and there are no other singularities since the nonzero discriminant roots in (2) are simple.
* If B=D=0 the multiplicity is at least five, giving mu>=16. If B=0, D nonzero and C²=4DJ, write the germ as J(x³+k y²)²+H x y⁵ with k nonzero. Here mu=20: f_y factors as y times a unit times x³+k y²+5H x y³/(4Jk), a cusp. The intersections with f_x have orders 5 and 15, the latter by (ord x,ord y)=(2,3) on the cusp and substitution (the coefficient in front of H y⁵ is 17/2). Either case with I>=6 gives m>20.

This proves the exclusion of the full opposite-weight pair, without a reflection assumption.

## 7. The remaining order-five pair Z,F

If e,f are nonzero and a is nonzero the regular Z test applies. If a=0 and b nonzero, z is a node instead; all the others are ADE by the same torus calculation. The exceptional conic at z contributes fixed Euler number two as did the two points, so the symplectic order-five contradiction is unchanged. If a=b=0,c nonzero take the type III degeneration to (xyz)² with weights (1,1,-2). When a=b=c=0 the germ at z is the ordinary quintuple e x⁵+f y⁵ plus higher terms, smoothed by t A x with A nonzero. Its fourth power is deck on rank 16, giving four copies of Phi_8. There are no torus singularities (discriminant u⁵(d²u-4ef)), and the possible extra five nodes on z=0 do not help.

If e=f=0, smoothness forces H,J nonzero and hence A=0. Then a is nonzero by smoothness and D is nonzero by the x=0 edge. The F germ at z is the last germ of §6B but now **transverse**. For B nonzero it is D5, with one Phi_8, not corrected by the possible A2 or nodes. For B=0,C² different from 4DJ it is semi-weighted homogeneous with principal form D y⁴+C x³y²+J x⁶, deformable through isolated weighted forms to the Brieskorn pair (4,6). The suspended spectrum exp(2 pi i (i/4+j/6+1/2)), 0<i<4, 0<j<6, has two copies of Phi_12, impossible. For B=0,C²=4DJ the preceding cusp calculation gives mu=20. The germ J(x³+k y²)²+Hxy⁵ is irreducible: under x=s²v, y=s³ the strict equation is J(v³+k)²+H v s⁵=0, one irreducible (2,5) cusp at each of the three roots, permuted transitively by the deck action. These account for all branches (the Newton leading orders force ord x : ord y = 2:3). On a one-branch plane Milnor fibre 1-T_curve is unimodular, by the Wang sequence since the knot complement has H_1=Z and maps onto H_0 of the connected fibre. Thus -1 is not an eigenvalue (otherwise the integral determinant is even). The suspended rank is 20, with no other singularities by (2).

Suppose exactly one of e,f is nonzero. A diagonal one-parameter action of weights ±(1,-1,0) degenerates Z to

    W = a z⁶ + b xy z⁴ + c (xy)² z² + d (xy)³.

When the occurring powers of xy straddle 2 strictly, W is polystable: scale by the real diagonal subgroup of weights (1,1,-2) to make the mean exponent of xy equal to two, using squared monomial norms for the SU(3)-invariant norm. The off-diagonal moment components vanish since no two monomials differ by a matrix root. Thus the full moment vanishes; apply [Kempf–Ness, e.g. Hoskins §3](https://www.math.ru.nl/~vhoskins/Kempf_Ness.pdf#page=6). Its positive-dimensional stabilizer precludes an ADE orbit. If 2 is an extremum in the support, the limit is (xyz)². Since a semistable limit gives the same quotient point as the initial sextic, all these possibilities are excluded except for the triple conic W proportional to (xy+k z²)³, k nonzero. The only unbalanced cases left are c=d=0 or a=b=c=0. If W=0 the sextic cannot occur: for a=0 the x=0 edge forces f nonzero, the x vertex forces J nonzero when e=0, A is forced at z, so H=0 by the regular F test and d is forced by the z=0 edge.

**Triple conic.** The sole singularity of Z is at the vertex missing its linear term, by differentiation or the torus equation. There the germ, after setting U=y+k z² or U=x+k z², has principal part U³+l z^11, l nonzero, mu=20. If e=0 the smoothing is transverse (J nonzero), giving primitive order 66 by suspension of (3,11), impossible since phi(66)=20. If f=0 the perturbation starts H x+D z² with H nonzero. For D-Hk nonzero it has I=6. With weights (U,z,w;t)=(11,3,33/2;27) the leading perturbation is a nonzero t z². The residual A2 leaves rank 18 on which the 27th power is deck. Therefore 18<=rank(1-T)<=20, and divisibility by three forces 18, contradicting the odd discriminant order 20+6-1. If D=Hk use t-weight 22 and perturbation t H U, a smooth leading smoothing with 22nd power deck and rank 20. Other perturbing terms have higher weight (the next terms at x=-kz² have order at least seven in z).

**Unbalanced c=d=0 and a nonzero.** At the missing vertex the germ is z(a z⁵+b v z³+l v⁵), l nonzero; there are no other singularities (off the axes the derivative in the opposite coordinate suffices if b is nonzero; for b=0 these are six concurrent distinct lines). For e=0 the perturbation is transverse. If b is nonzero, weights (v,z)=(3,4) give central degree 19, mu=20 and 19th power deck, impossible. For b=0 the ordinary sextuple has suspended -1 multiplicity five (for the homogeneous six-line germ the curve invariant dimension is five, e.g. by quotienting the Milnor fibre by scalar sixth roots to the six-punctured line). For f=0 the perturbation begins H v+D z², H nonzero. With b nonzero use weights (3,4,19/2;16) and leading v(b z⁴+l v⁴+t H). Its four residual nodes leave rank 16 with 16th power deck, giving primitive order 32. If b=0 use weights (1,1,3;5) with tH v. The nonzero leading fibre is smooth (the line v=0 is not a factor of the degree-six form); all four proper powers fix only the origin. The invariant rank is 25/5=5, so rank 20, impossible.

**Unbalanced a=b=c=0.** The edge and vertex argument above gives f,A,J,d nonzero, e=H=0. Now Z=y³(d x³+f y²z) has support degree four, so m_Z>=26, hence >=30 and m_F<=15. At y the F germ and perturbation are exactly

    D z²+C x³z+J x⁶+B x²z³+A x z⁵ + t(d x³+f z).

The endpoint F is reduced: (2) has a nonzero discriminant (A nonzero), and the only possible boundary component x=0 when D=0 is simple. I>=6. If D=0 the germ has mu>=15. For instance adding a general x³z gives this lower bound by semicontinuity: the nondegenerate Newton edges from (6,0) to (3,1) to (1,5), with an auxiliary z^N for arbitrarily large N, give mu=6+14+N-6-N+1=15. Here the addition can be taken with C nonzero and B² different from 4AC; alternatively split the factor x and use the plane product formula. Thus D is nonzero. If C² differs from 4DJ, splitting the square in z gives six roots with x=t^{1/3}X and leading equation

    J X⁶+d X³-(C X³+f)²/(4D)=0.

This is quadratic in X³ with nonzero constant and top coefficients. A double root gives three clusters of two cyclically permuted, otherwise two triples. In either case the root permutation is two 3-cycles or one 6-cycle. Thus Phi_3 occurs once or twice, and the other singularities can only be nodes by the two quadratic factors in (2). If C²=4DJ the types are A10 or A15 as in §6B; I>=6 forces A10 and I=6. Then d-fC/(2D) is nonzero (substitute z=-(d/f)x³). After splitting the square the lower Newton terms are a nonzero x^11, a nonzero t x³ and -f² t²/(4D); the higher terms from B x²z³ and A x z⁵ do not interfere. Hence the 8-cycle and 3-cycle give a forbidden single Phi_8. This finishes the pair Z,F and therefore every element of order five.

## 8. Shorter independent check if only the dihedral strengthening is needed

For the group of order ten one can avoid §§6A–7. The forms are F and F(y,x,z): the reflection pairs opposite characters, and z-vertex smoothness forces ±1. Here A is nonzero. On the line x=-t y, F+tF(y,x,z) restricts to

    (1+t⁵)y⁴ [D z²+(J-H)t y²].

Thus D and J-H are nonzero. The endpoint orders agree, say m. In (1) for n=5 the nonendpoint discriminant cost per orbit summed over orbits is (75-2m)/5, odd. By determinant parity r is odd, hence at least nine. Therefore m<=15 and is divisible by five.

If m=15, equality throughout forces every nonendpoint rank to equal its cost. In particular the anti-invariant and invariant reflection-fixed members are both singular, and their costs are positive multiples of three totalling at most nine. The anti-invariant member is a line L and a quintic Q; the total cost bound makes it reduced. If there are s distinct intersections, its total Milnor number is 10-s+sum mu(Q), by the plane product formula, so its cost is at least five and must equal six. At five intersections Q would have exactly one node. It cannot be on L by simple intersection, and off L the only possible fixed point is the opposite vertex, where the invariant quintic has odd local equation and cannot have a node. At four intersections the smooth quintic has one simple tangency; the A3 and three nodes must all be transverse smoothings since cost equals rank. A single Phi_4 is impossible. Thus m is five or ten.

When H,J are nonzero use the regular-vertex trace test in §6. When H=0, D,J are nonzero, and the transverse A5/A10/A15 calculation in §6B suffices. When J=0, H is nonzero and P,R cannot have a common root, since that gives a common conic factor of both generators. At x, I=5 by P(-D/H) nonzero. The budget m<=10 forces the D6 case: for C=0 one has mu>=11 by the weights in §6A or higher multiplicity, and a repeated quadratic root gives mu>=11. The D6 leading smoothing is smooth and contributes Phi_6 twice with no other singularity. This independent dihedral argument does not require any comparison with a singular weighted smoothing.

## 9. Two further restrictions at order six, and boundary of the result

The support algorithm with n=6 gives five rows up to permutation/exchange, one the excluded homology. Among the four distinct-weight rows the following one is impossible:

    (1,3,0)   F: 204 222 240 510      G: 015 033 051 303 321.

Write G=z[y(A z⁴+B y²z²+C y⁴)+x³(D z²+K y²)]. A,C are forced by smoothness at z,y, and D by the y=0 edge (otherwise a square or zero); the x⁵y term of F is forced by the x vertex. The binary restriction G|_{x=0} is squarefree because F is divisible by x² and the general branch is smooth. If K is nonzero, the only nonnodal singularity is at x: on z=0 the other three roots of y²(C y³+K x³) are simple, and off the axes a singularity requires a common root of A+B u+C u² and D+K u, u=y²/z². This gives just transverse intersections since the root of the first is simple and x³ is étale there. At x the D4 smoothing has leading w²=D z³+K y² z+t h y, h nonzero, weights (2,2,3;4). It is smooth for nonzero t and its square is deck, giving exactly two Phi_4, impossible. If K=0 the only singularity is at x, with leading w²=D z³+C y⁵z+t h y as in order seven, rank 13. Also in the row with second form x²z[y(Az²+B y²)+C x³], the case AB nonzero is impossible: by scaling x it limits to x²yz(Az²+B y²) with four distinct residual directions, the type II double-line stratum Z_2 of [Laza, Remark 1.10](https://arxiv.org/pdf/1205.3144#page=9).

I do not exclude all remaining order-six or smaller cyclic actions, or the dihedral group of order six. All conclusions concern projective plane symmetries of a **linear** sextic pencil under the stated generic hypotheses. They do not exclude higher-degree maps into sextic moduli, unrelated automorphisms of a cover, or a rank-21 geometric correspondence without such a pencil.
