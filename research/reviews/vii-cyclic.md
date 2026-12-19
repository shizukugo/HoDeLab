# VII.18 — integral cyclic join audit

**Passes for every $d\ge3$, including composite $d$.** In fact the full invariant lattice is the orthogonal sum $\mathbf Z h^2\perp J(T)$, where $T=H^1(C,\mathbf Z)\otimes H^1(D,\mathbf Z)$ and the join multiplies its product-surface cup form by $-d$. The strengthened Riemann–Roch construction has denominator **one**, and $2d\mid N$. The previous disclaimer about not obtaining integral algebraicity no longer applies in this character.

## 1. Norm surjectivity with integral coefficients

Every nonidentity element has the same fixed locus $B=C\sqcup D$: if both blocks are nonzero the projective scalar is forced to be 1. Thus there are **no intermediate stabilizers** even for composite order. By an invariant tubular neighborhood and Mayer–Vietoris, restriction $H^j_G(X,\mathbf Z)\to H^j(B\times BG,\mathbf Z)$ is an isomorphism for large $j$, since the complementary open and overlap are free with finite-dimensional quotients. Integral Künneth has no Tor from $B$; in high even degrees the order is $d^4$ from its two copies each of $H^0$ and $H^2$.

In $E_2^{i,q}=H^i(G,H^q(X,\mathbf Z))$ the only rows besides $q=4$ are $0,2,6,8$, trivial rank-one coefficient modules by integral Lefschetz and duality. Their generators lift equivariantly: $1$, the linearized hyperplane class, the equivariant Thom–Gysin class of a stable joining line $\ell$, and that of a fixed point. The normal bundles are complex; $\ell$ has degree **one**, so its class generates $H^6$. Products with base classes generate those rows and have no outgoing differentials. From row 4 the only possible exits are $d_3,d_5$ to rows 2 and 0. Restriction to $\ell$ kills the source and is an isomorphism on the relevant targets; the two-row sequence for $\ell$ survives by parity. Thus these exits vanish as well. In high even total degree the four outer entries already have product of orders $d^4$, so the even row-4 entry is zero regardless of extensions. The integral cyclic resolution gives

$$H^{2i}(G,U)=U^G/N_G U=0\qquad(i>0),\qquad U=H^4(X,\mathbf Z).$$

No field argument, averaging idempotent or squarefree hypothesis occurs. Consequently $(a,b)=d(x,b)$ whenever $a=N_Gx$ and $b$ is fixed. As $(h^2,h^2)=d$, the invariant lattice splits off $\mathbf Z h^2$ integrally.

## 2. Join and saturation

The five pushforwards in VII.18 §1 are correct: the strict transforms contract to curves, so every product containing one pushes to zero in dimension two, and the two exceptional fiber cones are linear sections mapped birationally. These give the stated decomposition for **any** primitive invariant $a$, not just of type $(2,2)$: $m^*a=j_*\pi^*z$, where $z=-\pi_*j^*m^*a\in T$. The product invariant monomials and the two fiber directions are nondegenerate and orthogonal to this cross term. For integral $t\in T$, $J(t)=m_*j_*\pi^*t$ is integral and invariant by the deck lift acting over the identity on $C\times D$. It is primitive: $\pi_*j^*m^*h^2$ is in the fiber span by the projective bundle formula, since the normal bundle splits into the two pulled-back plane line bundles. Thus

$$0\equiv (a,J(t))_X=-(z,t)_{C\times D}\pmod d$$

by exceptional normal degree $-1$. The cross lattice $T$ is integrally unimodular (negative tensor of two unimodular alternating forms) and even. Hence $z=dw$ for $w\in T$. Since $d a=m_*m^*a=J(z)$ and $U$ is torsion-free, $a=J(w)$, $w^2=-a^2/d$.

For injectivity, the invariant primitive rank is $4g^2$ by [Griffiths residues, as recalled in Voisin, (4)](https://arxiv.org/html/2004.09310v1#S0.E4). In each ternary Jacobian ring the block degree must equal $-3$ modulo $d$ because of the volume character and total degree $(q+1)d-6$. The socle degree $3(d-2)$ leaves exactly $d-3,2d-3$, of dimensions $g,g$ by symmetry. The four ordered pairs all occur in poles 2–4. Thus surjectivity from the free rank-$4g^2$ lattice $T$ is an isomorphism, giving the pairing multiplier $-d$ by polarization. The image is saturated in $U$ since it is the intersection of kernels of $r-1$ and pairing with $h^2$.

## 3. Denominator-one cost and optional sharpening

For a nonzero invariant primitive integral Hodge class, $w$ is integral of type $(1,1)$, so is a line-bundle class by integral Lefschetz $(1,1)$. Set $m_0=N/(2d)\in\mathbf Z_{>0}$. With $H=F+G$ one has

$$\chi(w+kH)=(k+1-g)^2-m_0.$$

The old argument now needs only $k>2g-2$ and $(k+1-g)^2>m_0$. Serre duality gives $h^2=0$ by negative degree. The effective join has class $a+2k h^2$ and degree $2dk$; subtract $k$ copies of each cone, giving **integral signed total degree $4dk$**. All supports remain in the twist-$d$ join divisor. In the smooth irreducible version replace $dN$ by $N/d$ throughout: $k>2g-2+3d+\sqrt{(N/d)(2g+1)}$ suffices. For regularity use the actual very ample external plane bundle of numerical class $dH$; the two Kodaira vanishings and Bertini then work as stated.

**Optional smaller elementary bound.** For $L$ of class $w+kF+lG$ with $k,l\ge g-1$, one can choose its degree-zero twist so $H^2(L)=0$. On a chosen fiber $F\cong D$, $(K\otimes L^{-1})|_F$ has degree $2g-2-l\le g-1$. A generic degree-zero twist from $D$ makes it non-effective (the Abel image has dimension at most $g-1$). By semicontinuity it then has no sections on a dense open of fibers, hence none globally. Riemann–Roch now only requires $(k+1-g)(l+1-g)>m_0$. In particular $k=l=g+\lfloor\sqrt{m_0}\rfloor$ works. For a balanced integer choice take $k=g-1+s$, $l=g-1+t$ with $s,t$ differing by at most one and $s+t=\lceil2\sqrt{m_0+1}\rceil$. Then $st\ge m_0+1$, giving signed total degree at most $2d(2g-2+\lceil2\sqrt{m_0+1}\rceil)$, still with denominator one.

