# Phase Y · Exact arithmetic audit of (16), (19) and the dyadic arguments

**Result: VERIFIED for the stated arithmetic and finite actions.** Input: [manuscript](../manuscripts/elliptic-prym-monodromy.md), §§9–13 and 15–17. The computation uses no period approximations. It does not prove that the period construction realizes these matrices, the gluing description (24), or the geometric implications of the theta tests. See the separate [counts](y-counts.md) and the blind reports for those dependencies.

## Arithmetic and signatures

Use triples in the power basis and reduce by $t^3=t^2+3t-1$. The trace and norm are the trace and determinant of multiplication. The cubic has no rational root and the power-basis discriminant is $148=2^2\cdot37$. At two, $u=t-1$ has Eisenstein polynomial $u^3+2u^2-2u-2$. With the valuation of 2 normalized to three, nonzero summands of $b_0+b_1u+b_2u^2$ have valuations in distinct classes modulo three. Thus integrality over $\mathbf Z_2$ forces all three coefficients integral. At odd primes the discriminant has no square factor to pay for an index. This proves maximality; the residue computations below use the maximal order.

The exact root brackets are $(-3/2,-17/12),(0,1),(2,9/4)$. The first implies the stated bracket ending at $-\sqrt2$. The norm list for $a,c,\pi,t^2-2,d$ is $-2,-5,2,-1,148$. The quotient units certify the ideal identities in (16), not just the norms. The trace Gram matrix in the stated unimodular basis is the identity. The leading minors of $B_0$ are $2,4-c^2,2$: the middle is negative at the first place and positive elsewhere, using $-5/4\le c\le-1$ on $[0,1]$ and monotonicity on the outer intervals. The reflection product has the claimed sign and trace. The entries of $R$ in row order are $2+t-t^2,3+t-t^2,-2-2t+t^2,-3-t+t^2$. Each $T_i$ has determinant one and trace **two**; the trace **minus one** is for $R$, which satisfies the integral quadratic identity.

Signs as bits (one for negative), with rows in increasing place order and columns $-1,t,t-2$, are $111,101,100$. Their determinant is odd. Dirichlet's unit theorem gives exactly $2^{2+1}$ unit square classes (rank two, torsion $\{\pm1\}$). Thus signature distinguishes all square classes. Conditional on (24), positive symmetric units are $(u^2,1)$: the second coordinate is a positive integral unit and every square unit is one modulo $\pi^2$. The possible first coordinates of automorphisms are precisely $u\equiv\pm1\pmod{d_j}$, since the other coordinate is $\pm1$. The signs coincide in both residue rings. Taking squares gives index $[O^\times:\ker(O^\times\to(O/d_j)^\times)]$, since $\pm1$ are in the kernel. The image sizes are 1 and 2, realized by $1,t$; hence representatives $1$ and, for $j>0$, $t^2$. This counts polarizations, **not** ideal classes. Nontrivial rational product idempotents $(1,0),(0,1)$ violate the congruence.

## Finite actions

The code below encodes $1,\pi,\pi^2$ as bits $1,2,4$, modulo two. They form a basis and $\pi^3=0$ there. The computed image sizes at precisions $\pi,\pi^2,\pi^3$ are $6,6,48$; the first two therefore have the same kernel, not the third. At precision one $T_1,T_2$ are distinct involutions, $T_3$ is trivial. On $M$ the third acts in direction $(0,\pi^2)$, whose orbit is the three nonzero elements of $U$. The trace pairing, perpendicular, order-three fixed-point test and 28 odd refinements (four vanishing on $U$) are checked on all vectors. The code also checks the fixed-block parity distinction, the obstruction to an involutory transposition lift modulo four and the completed matchings of §13.

For §13 use $h=-c$, $x=-a/(\pi c)$, $y=-a/\pi$; the odd denominator is inverted by solving the congruence. Their last two residues are $1,1+\pi$. The binary orbit gives both requested bases. Both lifts of the collision line and all higher bits of these directions give the asserted lower shears. For a shear the binary action is tested directly on all 64 quadratic refinements, parametrized by adding a linear functional to the split form. No invariant refinement survives in §13. For §16 the trace functional is **different**, scaled by $\mu/\pi$. The invariant pairs are exactly $(2,2),(2,6),(6,2),(6,6)$ in the bit convention; all four refinements have 28 zeros, hence are odd. For §17 all 720 permutations act differently on pair classes, and the simultaneous permutations of the two triples have centralizer of size two with the asserted nontrivial swap. The reduction of $t$ is a nonidentity involutory scalar modulo $\pi^2$, so must induce that swap under the stated gluing.

## Reproduction

Execute the following single block with ordinary Python 3, assertions enabled. All divisions in the field use the cubic adjugate identity and exact fractions; no packages are needed.

```python
from fractions import Fraction as F
from itertools import product, permutations, combinations

def e(x): return x if isinstance(x, E) else E((x,0,0))
class E(tuple):
    def __add__(self,b): return E(x+y for x,y in zip(self,e(b)))
    __radd__=__add__
    def __neg__(self): return E(-x for x in self)
    def __sub__(self,b): return self+(-b)
    def __rsub__(self,b): return -self+b
    def __mul__(self,b):
        v=[0]*5
        for i,x in enumerate(self):
            for j,y in enumerate(e(b)): v[i+j]+=x*y
        for i in (4,3):
            v[i-1]+=v[i]; v[i-2]+=3*v[i]; v[i-3]-=v[i]
        return E(v[:3])
    __rmul__=__mul__
    def __pow__(self,n):
        x=e(1)
        for _ in range(n): x=x*self
        return x
    def __truediv__(self,b):
        b=e(b); u=tr(b)
        return self*(b*b-u*b+F(u*u-tr(b*b),2))*F(1,norm(b))

def det(A):
    if len(A)==1: return A[0][0]
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in A[1:]]) for j,x in enumerate(A[0]))
def mul(A,B): return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def tr(x): return sum((x*b)[i] for i,b in enumerate(bas))
def norm(x): return det([x*b for b in bas])
def integral(x): return all(v.denominator==1 for v in e(x))
def f(x): return x**3-x**2-3*x+1
t=E((0,1,0)); bas=[e(1),t,t*t]; a=1-t; c=t*t-t-1; d=5+4*t+t*t; p=4+t-t*t
assert f(t)==e(0) and (f(1),f(-1))==(-2,2)
assert det([[tr(x*y) for y in bas] for x in bas])==148==4*37
assert all(f(t0+1)==t0**3+2*t0**2-2*t0-2 for t0 in range(4))
# A rational right endpoint strictly to the left of -sqrt(2).
intervals=[(F(-3,2),F(-17,12)),(0,1),(2,F(9,4))]
assert F(17,12)**2>2 and all(f(l)*f(r)<0 for l,r in intervals)
assert [norm(x) for x in (a,c,p,t*t-2,d)]==[-2,-5,2,-1,148]
assert 2*a*a+c*c-a*a*c==e(3) and d==(3*t*t-2*t-3)*(t*t-2)==(t+2)**2+1
mu=e(2)/p**2
assert mu==2-7*t+3*t*t and a*a==mu*p
for x in (a/p,mu/p,e(2)/p**3): assert integral(x) and abs(norm(x))==1
assert [norm(x) for x in (mu,p**4,e(2)/p)]==[2,16,4]
assert tr(mu/d)==15 and 4*tr(t*t)==28 and 28-9*3==1
basis=[e(1),1+t,2-t*t]
assert det(basis) in (-1,1) and [[tr(x*y/d) for x in basis] for y in basis]==[[1,0,0],[0,1,0],[0,0,1]]
units=[e(-1),t,t-2]; assert all(abs(norm(x))==1 for x in units)
sgn=[tuple(int(x<0) for x in (-1,l,r-2)) for l,r in intervals]
assert det(sgn)%2==1
B=[[e(2),c,a],[c,e(2),a],[a,a,e(2)]]; assert det(B)==e(2)
# c decreases on the first interval, |c|<2 on the two positive ones.
assert F(17,12)**2+F(17,12)-1>2 and F(9,4)**2-F(9,4)-1<2
D=[[e(int(i==j)) for j in range(3)] for i in range(3)]
for k in range(3):
    M=[[e(int(i==j))-int(i==k)*B[k][j] for j in range(3)] for i in range(3)]
    assert det(M)==e(-1) and mul(list(zip(*M)),mul(B,M))==B
    D=mul(M,D)
D=[[-v for v in r] for r in D]; assert det(D)==e(1) and sum(D[i][i] for i in range(3))==e(0)
T=[[[e(1),e(1)],[e(0),e(1)]],[[1-c,e(1)],[-c*c,1+c]],[[e(1),e(0)],[-a*a,e(1)]]]
assert all(det(A)==e(1) and A[0][0]+A[1][1]==e(2) for A in T)
R=mul(T[2],mul(T[1],T[0])); assert det(R)==e(1) and R[0][0]+R[1][1]==e(-1)
assert all(mul(R,R)[i][j]+R[i][j]+int(i==j)==e(0) for i,j in product(range(2),repeat=2))
print('Discriminant 148; signs',sgn,'; R',R)
# Encode z0+z1*p+z2*p^2 as z0+2*z1+4*z2. All coefficients are binary.
def parity(x):
    assert integral(x)
    return tuple(int(v)%2 for v in e(x))
rep=[e(i&1)+((i>>1)&1)*p+((i>>2)&1)*p**2 for i in range(8)]
lookup={parity(v):k for k,v in enumerate(rep)}; assert len(lookup)==8
def red(x,n=3): return lookup[parity(x)]%(1<<n)
def mat(A,n): return tuple(red(x,n) for r in A for x in r)
assert red(p**3)==0 and red(t,2)==3 and red(mu)==2 and red(a*a)==4
assert all(red(u*u,2)==1 for u in rep[1::2])
assert [len({red(x,k) for x in units}) for k in (1,2)]==[1,2]
assert all(red(v,k)==1 for v,k in [(e(-1),2),(e(1),2)])
assert [mat(A,1) for A in T]==[(1,1,0,1),(0,1,1,0),(1,0,0,1)]
assert mat(T[2],3)==(1,0,4,1) and mat(T[2],2)==(1,0,0,1)
def pm(x,y): return red(rep[x]*rep[y])
def act(A,v,n=3):
    a,b,c,d=A; x,y=v
    return ((pm(a,x)^pm(b,y))%(1<<n),(pm(c,x)^pm(d,y))%(1<<n))
def closure(x,ops):
    S={x}; todo=[x]
    while todo:
        y=todo.pop()
        for op in ops:
            z=op(y)
            if z not in S: S.add(z);todo.append(z)
    return S
perm=[]
for n in (1,2,3):
    vv=list(product(range(1<<n),repeat=2))
    gen=[tuple(vv.index(act(mat(A,n),v,n)) for v in vv) for A in T]
    assert all(sorted(g)==list(range(len(vv))) for g in gen)
    group=closure(tuple(range(len(vv))),[lambda w,g=g:tuple(g[i] for i in w) for g in gen])
    perm.append(len(group)); assert all(act(mat(R,n),v,n)!=v for v in vv[1:])
assert perm[:2]==[6,6] and perm[2]>6
assert {vv[g[vv.index((0,4))]] for g in group}=={(4,0),(0,4),(4,4)}
# Standard symplectic basis in section 13.
h=-c; x=-a/p/c; y=-a/p
assert h*h+p*p*(h*h*x*x+y*y-h*h*x*y)==e(3)
# x has odd denominator at 2. Compute its residue by solving for c*x.
assert red(h*h,2)==1
rx,=[i for i in range(4) if red(c*rep[i]+a/p,2)==0]; ry=red(y,2)
assert rx and ry and rx!=ry
orbit=closure((rx,ry),[lambda v:(v[0]^v[1],v[1]),lambda v:(v[0],v[0]^v[1])]);assert len(orbit)==6
assert {(2,1),(2,3)}<=orbit
for eps in (0,1):
    for X,Y in product((2,6),(1,3,5,7)):
        u=rep[X]; z=rep[Y]-eps*p*u
        assert mat([[1+p*p*u*z,-p**4*u*u],[z*z,1-p*p*u*z]],3)==(1,0,1 if Y%4==1 else 5,1)
assert red(a*a/p)==red(p)==2
# Quadratic refinements of trace symplectic pairings. Count zeros to test parity.
V=list(product(range(8),repeat=2))
for section,scale,mats in [(13,e(1),[(1,0,1,1),(1,0,5,1)]),(16,mu/p,[(1,2,0,1),(1,0,2,1)])]:
    L=[int(tr(scale*v/d))%2 for v in rep]; assert L[4]==1
    if section==16: assert L[2]==1
    def Q(r,s,x,y): return L[pm(x,y)^pm(r,x)^pm(s,y)]
    inv=[(r,s) for r,s in V if all(Q(r,s,*act(A,v))==Q(r,s,*v) for A in mats for v in V)]
    if section==13: assert inv==[]
    else:
        assert set(inv)==set(product((2,6),repeat=2))
        assert all(sum(Q(r,s,*v)==0 for v in V)==28 for r,s in inv)
    print('section',section,'invariant refinements',inv)
# Binary subset labels, ignoring complements. Match the two triples by index.
S=list(permutations(range(6))); edges=list(combinations(range(6),2))
def translate(g,b): return sum(1<<g[i] for i in range(6) if b>>i&1)
def canon(b): return min(b,b^63)
pairs=[(1<<i)+(1<<j) for i,j in edges]
assert len({tuple(canon(translate(g,b)) for b in pairs) for g in S})==720
assert 15*8*3*2==720
triple=[g+tuple(i+3 for i in g) for g in permutations(range(3))]
assert [g for g in S if all(g[h[i]]==h[g[i]] for h in triple for i in range(6))]==[tuple(range(6)),(3,4,5,0,1,2)]
for i,j,k in permutations(range(3)):
    for A,B in combinations([(i,j),(i+3,j+3),(k,k+3)],2):
        rem=sorted(set(range(6))-set(A+B)); assert sum(abs(u-v)==3 for u,v in (A,B,rem))==1
    assert set(range(6))-set((i,j+3,j,i+3))=={k,k+3}
assert all(bin(b&translate((3,4,5,0,1,2),b)).count('1')%2==0 for b in pairs)
assert not any((a*d-b*c)%4==1 and (a*a+b*c)%4==(d*d+b*c)%4==1 and
               b*(a+d)%4==c*(a+d)%4==0 and (a%2,b%2,c%2,d%2)!=(1,0,0,1)
               for a,b,c,d in product(range(4),repeat=4))
print('image orders',perm,'; x,y mod p^2:',rx,ry,'; all assertions passed')
# Trace form on M, ker(mu), its complement and the four odd refinements.
L0=[int(tr(v/d))%2 for v in rep]
def pair(v,w): return L0[pm(v[0],w[1])^pm(v[1],w[0])]
U=[(x,y) for x,y in V if pm(x,red(mu))==pm(y,red(mu))==0]
assert set(U)==set(product((0,4),repeat=2))
assert {v for v in V if not any(pair(v,w) for w in U)}==set(product(range(0,8,2),repeat=2))
for A in T:
    g=mat(A,3)
    assert all(pair(act(g,v),act(g,w))==pair(v,w) for v in V for w in V)
for v in V:
    x,y=v; assert act(mat(T[2],3),v)==(x,y^(4*pair(v,(0,4))))
M1=act(mat(T[0],3),(0,1)); assert pair((0,1),tuple(pm(z,red(mu)) for z in M1))==1
def q(v,r): return L0[pm(*v)]^pair(v,r)
odd={r for r in V if sum(q(v,r) for v in V)==36}
fixed={r for r in odd if not any(q(u,r) for u in U)}
assert len(odd)==28 and len(fixed)==4
assert all(sum(q(u,r) for u in U)!=3 for r in V)
assert all(sum(q(v,r)==0 for r in odd)==12 for v in V[1:])
assert all((r[0]^u[0],r[1]^u[1]) in fixed for r in fixed for u in U)
print('odd, U-zero odd:',len(odd),len(fixed))
```
