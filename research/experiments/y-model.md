# Y.2 · A specialization diagnostic for the discriminant-148 example

**Scope.** This is a check at the finite-monodromy end $s=\infty$ **after good-reduction base change**, not at a finite ordinary value of $s$. The input is the actual period, principal lattice and subgroup $U$ of [§§9–11](../manuscripts/elliptic-prym-monodromy.md), not just a threefold with the right field. The formulas below specify the coefficients by convergent series with certified rational intervals, **not** by guessing algebraic numbers from rounded periods. The executable part uses only integers and fractions. It separates the 15 sums and excludes torsion for both three-orbits, conditional on the geometric identification and descent below. Those arguments require human review; the program does not prove the period construction, descent or good reduction. No inference about torsion at every specialization is intended.

I do not have polynomial coefficients in the variable $s$ or an ordinary rational sample. The cross ratio of the three finite singularities and infinity is fixed by uniformization, not determined by the degree-six label map alone. The latter loses the third finite inertia. Picking that location, an arbitrary elliptic twist or an arbitrary quartic with RM would not test the example. The order-three end avoids the accessory parameter because the limiting polarized period there is determined by the integral matrices.

## 1. What is being evaluated

Use $t$ for the RM generator, $r_1<r_2<r_3$ for the roots of $t^3-t^2-3t+1$, $\omega=(-1+i\sqrt3)/2$. The sample, in affine coordinates, is
\[
 H_\infty:\quad y^3=(x^2+b x+c)^2+x^3,\qquad
 B_\infty:\quad cY^3=F(X)=c+(X-b)(X^2-4c),
\]
\[
             P_{\pm,j}=(\pm 2\sqrt c,\omega^j),\qquad 0\le j<3.
\]
Here $b,c$ are local notation, not the Gram entries or the cone positions. Exact definitions are in §2. With the following **integers**
\[
 B=-26370807363591054130780937196146,\qquad C=-380318364134884251153766772415,
\]
the computation gives $|10^{32}b-B|<1$ and $|10^{32}c-C|<1$. Treating the midpoints as the coefficients would give a different calculation.

### Identification of the limiting period

After a cubic base cover the monodromy of the principally polarized threefold at infinity is trivial, by (19); allow further base change for the descent sign. In a flat marking the Siegel period extends across the puncture: in bounded symmetric coordinates use removability, then the maximum principle on scalar matrix coefficients to exclude a boundary value. The residual symmetry preserves the limit. Use $R=T_3T_2T_1$ or its inverse as generator. In the manuscript basis, $v=e-f_0$ gives $Rv=(-1,1-t)$ and $\psi(v,Rv)=t$. In particular $v,Rv$ form an $O$-basis since $t$ is a unit. The limiting module is rank one over $O_K=O[\omega]$, $K=E(\omega)$ (coprime discriminants). Identify $v$ with $1$ and choose the generator corresponding to $\omega$ so that the alternating form on $1,\omega$ is $\operatorname{Tr}_{E/\mathbf Q}(t/d)$ with its $O$-multiples. This allows for the overall sign of the alternating form. Positivity then selects $(\bar\omega,\omega,\omega)$ in order of the three real places, since $t$ has signs $-,+,+$. Each plane has only the two conjugate eigenlines to choose from.

Set $e_j=(1,1+t,2-t^2)_j$, $M_{ij}=e_j(r_i)$, $N=M^{-1}=M^t\operatorname{diag}(1/d_i)$, $d_i=5+4r_i+r_i^2$. The symplectic basis $e_j,\omega e_j/t$ gives
\[
 Z=N\operatorname{diag}(\bar\omega/r_1,\omega/r_2,\omega/r_3)M.
\]
See also the arithmetic in [the earlier period calculation, §8](../reviews/ix-neck-torelli-ref.md#8-an-explicit-cm-period-matrix-and-geometric-plane-quartic); the basis $v,Rv$ above links the formula directly to (19).

For clarity, the limiting threefold is simple: over the normal closure the six eigenspaces have labels $(i,\pm)$, with one choice of sign over the first embedding and the opposite over the other two. For any two distinct labels some simultaneous Galois translate separates their Hodge types (the group is $S_3\times C_2$). Thus a rational Hodge endomorphism is diagonal in these eigenspaces and the commutant is just $K$. Hence there is no idempotent, and no involution except $-1$ among nonidentity polarized automorphisms. Genus-three Schottky gives a Jacobian, and the order-three binary action excludes the hyperelliptic locus as in §11. Use local Torelli at this nonhyperelliptic point, with a marking if necessary, to extend the curve family. By strong Torelli an order-three generator acts on the curve (choose the order-three lift, not its negative). There is no curve involution since $-1$ cannot act on a nonhyperelliptic canonical model.

## 2. Recovering the coefficients and their field

In the canonical plane the action has one exceptional coordinate and two equal eigencharacters. The smooth invariant quartic therefore has the form $Y^3 Z=F_4(X,Z)$ after linear coordinates: the only character admitting more than a common factor has powers zero and three of $Y$. Both terms are needed. The centre is a hyperflex $p_\infty$ with line $Z=0$; the fixed axis $Y=0$ has four distinct intersections by smoothness. There is exactly one fixed odd characteristic $d_0=2p_\infty$, since $R-1$ has no binary kernel. The other three members of $d_0+U$ are odd: the refinement restricted to $U$ is linear and invariant under a three-cycle. Their bitangents are an orbit. Use one of them as $y=x$; the three then have equations $y=\omega^j x$. The independent coordinate change used here is checked below. Write the initial right side as $a x^4+e x^3+g x^2+h x+k$. Since $y=x$ is bitangent, subtracting $x^3$ gives a square up to scalar. Scaling both coordinates by $a$ makes the leading coefficient one, giving exactly the displayed $H_\infty$ with $b=(e-1)/2$, $c=(ag-b^2)/2$. This normalization is independent of the common starting scale and of the member chosen in the three-orbit (changing the latter rotates the $y$ coordinate in the normalized equation).

Here are the precise series and linear solve. Write an odd characteristic as a six-bit word $AB$, with $A,B\in\{0,1\}^3$, $A\cdot B$ odd. In eigencoordinates its bitangent covector, up to nonzero scalar, is
\[
 G_{AB}=\left(\sum_{m\equiv A\ (2),\ m>_{\rm lex}0}
 (-1)^{(m\cdot B-1)/2}\exp(i\pi_{\rm circ} m^tZm/4)\,m^t\right)N.
\]
This is the odd theta gradient, pairing opposite terms. The tangent hyperplane to the translated theta divisor gives the bitangent by the conormal description of §11 (Riemann's theta theorem). The first entry is the coefficient of the exceptional coordinate. Only `111010` can have this entry zero by the interval check; it is $d_0$. In each symplectic half the socle $\pi^2 O/2O$ is `101`, since $\pi^2\equiv1+t^2$ and $t$ is a unit. Thus `010010` differs from $d_0$ by a nonzero element of the **specified** $U$, not a selected unrelated tetrad.

Use the last two entries of $G_{111010}$ for $Z$ in the two-dimensional eigenspace. For any other word use minus its last two entries divided by its first for the linear form to which $Y$ is equated. Use the form of `010010` for $X$. In the resulting basis any finite bitangent has $y=\alpha x+\beta$. Put $(A,B,C)$ equal to the first three coefficients of $(\alpha x+\beta)^3$ in descending order, reusing letters locally. The square condition implies
\[
 8a^2(h-C)-4a(e-A)(g-B)+(e-A)^3=0.
\]
Solve the six rows in the code with columns $1,C,B,A,AB,A^2$ and right side $A^3$. The last three unknowns are $4ag-3e^2,-4a,3e$. All six pivots are bounded away from zero. This defines $b,c$ exactly without recognizing any algebraic numbers.

### Why the order bound may use the cubic field

The field assertion here is essential; interval separation by itself cannot exclude torsion. Write $E_1=\mathbf Q(r_1)\subset\mathbf R$. For this descent check use the following arithmetic facts about the polarized CM input.

* $K$ has class number one. The Minkowski bound $(4/\pi_{\rm circ})^3(6!/6^6)148\sqrt{27}$ is below 25. The unique prime at two has norm four and generator $\pi$; at three the cubic has no root and the prime has norm 27. Primes $p\equiv2\bmod3$, $p\ge5$, have residue degree at least two. Among $7,13,19$ the cubic has no root, just $10$, just $11$ respectively. The elements $t-1-\omega,t-\omega$ have absolute norms $13,19$; their conjugates give the other primes over these degree-one places. This exhausts prime ideals below the bound.
* A principally polarized CM lattice of the indicated type with $O_K$ action and conjugation as Rosati is unique up to polarized $O_K$-isomorphism. Indeed the module is a fractional ideal, hence free. In a generator the alternating form is $\operatorname{Tr}_{K/\mathbf Q}(u\bar x y/(d(\omega-\bar\omega)))$ by trace duality and the different, with $u\in O^\times$ by perfection. Positivity forces $u/t$ totally positive, hence a square by the signature test in §15. Changing generator removes it.
* Conjugating the complex abelian variety and its labelled endomorphisms by an automorphism of $\mathbf C/E_1$ preserves the distinguished embedding on the exceptional eigenspace, as seen on the algebraic tangent space. It can interchange the other two embeddings or globally invert the cube root; inversion can be undone by relabelling $\omega$ by its inverse. The resulting polarized model thus has the same type, $U$ and order-three subgroup. Torelli preserves the hyperflex and the unordered three bitangents used for normalization. The unique normalized $b,c$ are fixed by all these automorphisms, so belong to $E_1$. This argument uses the CM **type and lattice**; it would not follow from the discriminant alone.

## 3. Why this is the specialization of the marked partition curve

The residual pair in (20) needs care at this end. The three lines $y=\omega^j x$ concur. They give dependent conormals at $d_0$; the other three points of $d_0+U$ still have independent conormals since the common centre is off $Z=0$. To see proper intersection, any two translates have irreducible reduced intersection: after translation this is the pair locus of $|K_H+h'|$ for their nonzero difference $h'\in U$. This pencil has no base point (otherwise $h'$ is a difference of points, impossible by nonhyperellipticity); its four-letter group is primitive by absence of an involution, hence transitive on pairs. Every special subdivision is a limit as in §11. The third translate misses the generic point by the transverse intersections. The total length is therefore six. In a local family the finite complete intersection is flat (or count the six zeros with multiplicities near the special fibre). The three transverse points persist singly. At $d_0$ the multiplicity is at least two; any points outside the four characteristics must occur in a residual pair, and there is room for at most one. Thus the multiplicity there is three, and both residual sections tend to $d_0$.

The pencils $|2D|$ need **not** stay complete at the limit. Their limiting two-dimensional space is spanned by any two of the three limiting even members, the bitangents $y=\omega^j x$. They have no common point on $H_\infty$ since $c\ne0$. Thus the limiting map is $T=y/x$, not an arbitrary pencil in $|K_H|$. The four letters are roots of
\[
 (x^2+bx+c)^2-(T^3-1)x^3=0.
\]
The three even fibres are double transpositions since $b^2-4c\ne0$. The derivative of $(x^2+bx+c)^2/x^3$ is $(x^2+bx+c)(x^2-bx-3c)/x^4$. The other quadratic has distinct roots ($b^2+12c>0$), disjoint from the first, giving six simple branches: no further fibre is a square, by comparing the constant, linear and quadratic terms with $(x^2+b' x\pm c)^2$. The fibres over zero and infinity are ordinary by smoothness of the Picard quartic and $c\ne0$. Thus the three persistent even fibres and six simple branches exhaust defect twelve. The branch pattern stays constant locally: the even sections persist with distinct contacts, the six simple branch values continue, and there is no remaining defect. This justifies specializing the **normalized** pair and partition covers: away from the disjoint branch sections use the unramified combinatorial covers, then fill each local orbit by its fixed cyclic parameter, after a further local base change if needed.

For a partition use $z=x_1x_2+x_3x_4$. Put $v=T^3-1$ and $z=2c+vw$. Substituting into the ordinary cubic resolvent of the monic quartic gives
\[
 v^2\{vw^3+4cw^2-(bw+c)^2\}=0.
\]
The change $X=b+c/w$, $Y=T$ gives $B_\infty$. At each even member the two cross partitions have $z=2c$ (the third has $z=b^2-2c$). The two finite $w$ roots at $v=0$ give $X=\pm2\sqrt c$, exactly the two complement-fixed orbits on normalization. These are the six marks above.

The order-three rotation preserves the origin class of §11: it commutes with the RM operator $t$, preserves the doubled principal class defined by Poincaré, acts equivariantly on the centred map now using $d_0$, and preserves the cover and its branch half-bundle. These constructions extend with the smooth normalized covers (the map to the symmetric square uses the limiting pair divisor). So the limiting origin is fixed by $Y\mapsto\omega Y$. All three fixed points $Y=0$ are flexes, with triple tangent section cut by $X=\text{constant}$ in affine coordinates. Consequently $3O$ is the plane line class $L$ for **any** of these origin choices. Distinctness of pair sums is origin independent; torsion is unchanged by changing between these flexes.

## 4. Independent torsion bound and group calculation

For either $P=P_{\pm,0}$ the divisor class $D_P=3P-L$ is rational on $J B_\infty$ over $E_1(\sqrt c)$. The Jacobian has $j=0$ by the order-three automorphism fixing a flex. Use $p=5,17$, where $3,8$ respectively are simple roots modulo $p$ of the defining cubic. At such a degree-one place, the completion of $E_1(\sqrt c)$ has degree at most two over $\mathbf Q_p$. Adjoin the unramified quadratic of $\mathbf Q_p$ locally; the resulting residue field is $\mathbf F_{p^2}$ even in the ramified case, and the field contains $\mu_6$.

Over this local field the Jacobian is a sextic twist of $E_0:y^2=x^3+1$. Untwist over a sixth-root extension. A lift of residue Frobenius to the algebraic closure takes the untwisted image of $D_P$ to a sixth-root automorphism of it, hence its sixth power fixes that image because it fixes $\mu_6$. On the prime-to-$p$ torsion of $E_0$ reduction is injective, since $E_0$ has good reduction at both primes. Frobenius over $\mathbf F_{p^2}$ is $[-p]$: cubing permutes $\mathbf F_p$ so the trace over $\mathbf F_p$ is zero. Thus **if** $D_P$ is torsion, its prime-to-$p$ order divides $p^6-1$. Neither prime divides the other bound, and
\[
 \gcd(5^6-1,17^6-1)=\gcd(15624,24137568)=504.
\]
Hence $[1512](P-O)=0$ is necessary for torsion. This uses neither good reduction of the original twist nor a guess at the field of a flex. Rotation carries each tested member to the other two in its orbit.

Take the real root $r$ of $F$ in the interval $|10^{30}r+189087038231246138291804087153|\le1$. The sign test checks all four coefficient corners at both endpoints, since the equation is separately affine in $b,c$. With $h=F'(r)$, $g=3r-b$, $A=4ch$, use the flex $(r,0)$ as zero. The transform
\[
 u=AY/(X-r),\qquad v=A(2h/(X-r)+g),\qquad v^2=u^3+A^2(g^2-4h)
\]
follows by expanding $F$ at $r$. The program bounds the separation of the $u$ coordinates of the 15 sums over all 105 comparisons, and uses binary scalar multiplication for both signs. All slope denominators are certified nonzero, so the final multiples are finite points, not the identity.

## 5. Executable integer certificate

Run the single block with Python 3 (assertions enabled, no packages). Its output was

```text
6 1200
15 430
[-1133, -1131]
[-1133, -1131]
```

The first two rows are counts and lower bounds in millionths on separation in the larger real or imaginary component. The last rows give floors of the real-coordinate interval endpoints in millionths after multiplication by 1512. The arithmetic does not use floating point. Product radii use submultiplicativity of the complex $\ell^1$ norm. For inversion bound $|1/z-1/z_0|$ by the error divided by $|z_0|(|z_0|-\text{error})$ and convert back to $\ell^1$ with factor two. The three extra units cover floors of both components and the radius. The arctangent series uses Machin's formula and the alternating remainder; exponential uses degree 38 after division by $2^{15}$, with remainder at most $2/(4^{39}39!)$, then squares back.

For truncation, $\operatorname{Im} Z$ is real symmetric with eigenvalues $\sqrt3/(2|r_i|)>3/8$ by the isolating bounds of §9. At shell $\|m\|_\infty=k$ the complex $\ell^1$ tail per coordinate is bounded by $52k^3\exp(-29k^2/100)$, using $24k^2+2$ lattice points. Starting at $21$ successive bounds decrease by more than a factor two; $29\cdot21^2/100>182\log 2$ using $\log 2<7/10$. Thus the added $2^{-150}$ per coordinate is conservative.

```python
from fractions import Fraction as Q
from itertools import product, combinations
from math import isqrt, factorial, gcd

n = 208
D = 1 << n
class I:  # (r + i*j)/D with complex l1 error <= e/D
    __slots__ = ('r','j','e')
    def __init__(x,r,j=0,e=0): x.r,x.j,x.e = r,j,e
    def __add__(x,y):
        if isinstance(y,int): return I(x.r+D*y,x.j,x.e)
        return I(x.r+y.r,x.j+y.j,x.e+y.e)
    __radd__ = __add__
    def __neg__(x): return I(-x.r,-x.j,x.e)
    def __sub__(x,y): return x+(-y)
    def __rsub__(x,y): return (-x)+y
    def __mul__(x,y):
        if isinstance(y,int): return I(x.r*y,x.j*y,x.e*abs(y))
        a,b,c = x.r,x.j,x.e
        d,e,f = y.r,y.j,y.e
        return I((a*d-b*e)//D,(a*e+b*d)//D,
                 3+((abs(a)+abs(b)+c)*f+(abs(d)+abs(e))*c)//D)
    __rmul__ = __mul__
    def low(x): return max(abs(x.r),abs(x.j))-x.e
    def inv(x):
        a,b,c = x.r,x.j,x.e
        m,z = max(abs(a),abs(b)),a*a+b*b
        assert m>c
        return I(a*D*D//z,(-b*D*D)//z,3+2*c*D*D//(m*(m-c)))
    def __truediv__(x,y):
        if isinstance(y,int): return I(x.r//y,x.j//y,3+x.e//abs(y))
        return x*y.inv()
    def __rtruediv__(x,y): return x.inv()*y
    def __pow__(x,k):
        if k==0: return I(D)
        if k==1: return x
        return x*x**(k-1)
    def exp(x):
        z,u = x/32768,I(D)
        assert abs(z.r)+abs(z.j)+z.e < D//4
        for k in range(38,0,-1): u=1+u*z/k
        u.e+=1
        for k in range(15): u=u*u
        return u
assert 4**39*factorial(39)>4*D

def atan1(h):
    v=sum(Q((-1)**k,(2*k+1)*h**(2*k+1)) for k in range(64))
    assert h**129>D
    return I(int(v*D),0,2)
pi=16*atan1(5)-4*atan1(239)
i=I(0,D)
omega=(i*I(isqrt(3*D*D),0,1)-1)/2
def f(x): return x**3-x**2*D-3*x*D**2+D**3
def root(a):
    a,b=a*D,(a+1)*D
    assert f(a)*f(b)<0
    while b-a>1:
        m=(a+b)//2
        if f(m)*f(a)>0: a=m
        else: b=m
    return I(a,0,1)
rts=[root(j) for j in (-2,0,2)]
M=[[I(D),1+r,2-r*r] for r in rts]
N=[[M[k][j]/(5+4*r+r*r) for k,r in enumerate(rts)] for j in range(3)]
Z=[[sum(N[j][k]*(omega if k else omega**2)/r*M[k][l]
        for k,r in enumerate(rts)) for l in range(3)] for j in range(3)]
V=list(product(range(2),repeat=3))
G={}; J=i*pi/4; count=0
def dot(a,b): return sum(x*y for x,y in zip(a,b))
for a in V[1:]:
    S={b:[I(0)]*3 for b in V if dot(a,b)%2}
    for m in product(*(range(-20+j,21,2) for j in a)):
        if m<(0,0,0): continue
        E=(J*sum(m[j]*m[k]*Z[j][k] for j in range(3) for k in range(3))).exp()
        count+=1
        u=[E*j for j in m]
        for b,g in S.items():
            sign=1 if dot(b,m)%4==1 else -1
            for k in range(3): g[k]=g[k]+sign*u[k]
    for b,g in S.items():
        G[''.join(map(str,a+b))]=[sum((v+I(0,0,D>>150))*N[j][k]
                                      for j,v in enumerate(g)) for k in range(3)]
assert count==29830 and len(G)==28
assert [k for k in G if G[k][0].low()<=0]==['111010']
def line(k): return [-v/G[k][0] for v in G[k][1:]]
p,q=line('010010'); r,s=G['111010'][1:]
det=p*s-q*r
assert det.low()*100>D*6
rows=[]
for key in ('001001','001011','001101','001111','010010','011001'):
    u,v=line(key)
    x,y=(u*s-v*r)/det,(v*p-u*q)/det
    A,B,C=x**3,3*x**2*y,3*x*y**2
    rows.append([I(D),C,B,A,A*B,A*A,A**3])
for k in range(6):
    pivot=rows[k][k]
    assert pivot.low()*3>D
    rows[k]=[z/pivot for z in rows[k]]
    for j in range(6):
        if j!=k: rows[j]=[x-rows[j][k]*y for x,y in zip(rows[j],rows[k])]
_,_,_,ag,al,el=[row[-1] for row in rows]
a,e=-al/4,el/3
g=(ag+3*e**2)/(4*a)
b0=(e-1)/2; c0=(a*g-b0**2)/2
B=-26370807363591054130780937196146
C=-380318364134884251153766772415
R=-189087038231246138291804087153
for v,h in [(b0,B),(c0,C)]:
    assert abs(v.r*10**32-h*D)+(abs(v.j)+v.e)*10**32<D

def dec(h,d): return I(h*D//10**d,0,2+D//10**d)
b,c,r=dec(B,32),dec(C,32),dec(R,30)
for z in (b*b-4*c,b*b+12*c): assert z.r>z.e
for side,db,dc in product((-1,1),repeat=3):
    z=Q(R+side,10**30); u=Q(B+db,10**32); v=Q(C+dc,10**32)
    assert side*(v+(z-u)*(z*z-4*v))>0
lo,hi=isqrt((-c.r-c.e)*D),isqrt((-c.r+c.e)*D)+1
s=I(lo,0,hi-lo)
h=3*r*r-2*b*r-4*c; g=3*r-b; A=4*c*h
assert (A*A*(g*g-4*h)).low()>0
P=[(A*omega**j/(z-r), A*(2*h/(z-r)+g))
   for z in (2*i*s,-2*i*s) for j in range(3)]
def add(p,q):
    u,v=p; x,y=q
    den=2*v if p is q else u-x
    assert den.low()*100000>D
    l=(3*u*u if p is q else v-y)/den
    z=l*l-u-x
    return z,l*(u-z)-v
sums=[add(p,q) for p,q in combinations(P,2)]
for seq in (P,sums):
    print(len(seq), min((p[0]-q[0]).low() for p,q in combinations(seq,2))*10**6//D)
for p in (P[0],P[3]):
    q=p
    for bit in bin(1512)[3:]:
        q=add(q,q)
        if bit=='1': q=add(q,p)
    z=q[0]
    print([(z.r+j*z.e)*10**6//D for j in (-1,1)])
for p,x in [(5,3),(17,8)]:
    assert (x**3-x*x-3*x+1)%p==0 and (3*x*x-2*x-3)%p!=0
assert gcd(5**6-1,17**6-1)==504 and (17**6-1)%5 and (5**6-1)%17
```
