# M102 · Audit of rank savings, weights and degree counts

DihedralReview on [the weighted exit](../reports/VI_WEIGHTED_EXIT.md). §1 audits its original claims. Further numerical refinements in this report are not needed for the exit.

**Audit: §§1–4 and 6 pass.** The exchange for arbitrary $L$, the filtered Green restriction, and the literal degrees are valid. I obtain three additional savings:

| Case | Improved conclusion |
|---|---|
| Weight two | $c_2\le5\Rightarrow c_j=0$ for every $j\ge3$. |
| Weight one | $c_3\le4\Rightarrow c_4\le1,\ c_{j\ge5}=0$. Already $c_3\le5\Rightarrow c_{j\ge5}=0$. |
| Octic weight three | $\gamma_{16}\le38\Rightarrow\gamma_{19}\le1,\ \Gamma_{20}=0$. Thus at most one additional cubic equation is needed. |

The last bound uses the same EQ3 input as §4.

## 1. Audit points and qualifications

- State explicitly that the report uses **fourfolds**, $n=2,\ \dim S_1=6$, and the moving-branch hypotheses of M95. The normalization is $\Phi=(n+1)\mathcal L_{n+2}$, so the uncorrected quadratic coefficient is indeed $n\Phi/2$.
- In §3, $x\in U_L$ implies $L\in U_x$, because the definition is symmetric. Choose $x$ independent of $L$; this is possible for **every** $L\ne0$ when $\dim U_L\ge2$. Then $xH_L=LH_x$ gives the required divisibility. The compactness bound on $C_L$ is uniform because multiplication by two unit linear forms followed by $\lambda$ is injective in the relevant degree. Rational boundedness gives removal of poles.
- Green in degree $2d-1$ applies since the Hilbert value of the apolar algebra there is at most six. The rank of multiplication onto that degree is precisely the essential-variable dimension of $LT'$.
- In §4 the exchanges $Q f_P=Pl$ and $Q'f_Q=Qf_{Q'}$ are both literal in degree **four**, not five. The exceptional gcd space $MS_1$ gives $f_{Mx}=x l$, hence $LMT=\lambda l$ by contraction with all linear forms.
- The filtered Green argument is correct: each shifted cyclic quotient has unshifted degree $17-i\ge11$, and their dimensions sum to 21. In degree $b$, Green loses zero for $h\le b$, at most one for $h\le2b$; two positive losses would require at least $12+12>21$. Right exactness after quotienting by $L$ bounds the total loss by the sum of the individual losses. See [Green’s restriction theorem, stated in Caviglia, Theorem 1.4](https://arxiv.org/html/math/0510397v1#S1.SS2).
- For the image-rank optimization, a linear projection with center missing the projectivized image closure gives the same zero set on the preceding solution cone. Extend the quotient coordinates by linear splittings off that cone when using §6. Rank zero means identically zero, since the map has positive homogeneous degree. No extra charge arises.
- Weighted free correction kernels in the nonminimal case are legitimate. The dimension in the weighted existence test counts **all** free input coordinates. A solution may have zero first coordinate; it proves a noncone but not necessarily an axis with the originally requested nonzero first coefficient. The ordinary Fano-plane proof in §6 applies to ordinary homogeneous input coordinates, as in the minimal case, not automatically to a weighted parameter space.
- The §6 Fano inequalities and numerical $89=4\cdot21+5$ are correct. The derivative-incidence bound divided by $r$ is convex, with the claimed endpoint inequalities. With no defining equations at all, only $g\ge m$ is necessary.

## 2. Weight two: improve $c_2\le4$ to $c_2\le5$

Here is a proof of the missing one-dimensional-kernel case. Put $V=S_1$, and for $T\in\Gamma_{2d}^*$ let
$$
D=\{Q\in S_2:QT=\lambda f_Q\},\qquad
A=D^\perp\subset\operatorname{Sym}^2V^*.
$$
Then $\dim A\le5,\ \dim D\ge16$, and $f_Q\in S_{d-4}$ is unique. Every linear syzygy of $D$ is preserved by $Q\mapsto f_Q$, since the resulting equality has degree $d-3$.

It suffices to show $f_Q=QC$ for a common $C$. Indeed $T-\lambda C$ then has second rank at most five. Its quadratic annihilators have height at least four, since otherwise three algebraically independent linear forms give quadratic rank at least six. The four-quadrics/two-polars CI argument of §3 finishes.

If some nonzero $x\in V$ satisfies $\dim A(x)\le2$, then $(D:x)_1$ has dimension at least four. Exchange gives $f_{xy}=yH$ there. Thus $xT-\lambda H$ has at most two essential variables, impossible in degree $2d-1$ by the polar CI bound. Now $xf_Q=QH$ literally in degree $d-3$; since $D$ has gcd one, $x\mid H$, as required.

If the generic rank of $A(x)$ is at most four, the manuscript’s original exchange proof works, including its Green step, followed by the rank-five CI argument above.

It remains to treat
$$
\dim A=5,\quad \dim A(x)\ge3\ (x\ne0),\quad
\dim A(x)=5\text{ generically}.
$$

Suppose $f$ is not common multiplication. For a general $z\in V^*$, define a cubic tensor $R_z\in S_3^*$ by
$$
R_z(xQ)=z(x)f_Q(z)\qquad(x\in V,\ Q\in D).
$$
This is well-defined on $VD$ by preservation of linear syzygies; extend by a fixed linear splitting. For general $z$, $R_z$ is not the sum of a multiple of $z^3$ and a tensor all of whose first derivatives lie in $A$. Otherwise $f_Q(z)$ is proportional to $Q(z)$ identically, and gcd one gives common multiplication.

Write $H=\ker z$, $E=S_2R_z$ for the essential-variable space, and $p=\dim HR_z$. Then
$$
HR_z\subset A,\qquad z\in E,\qquad
\dim E=p+1,\qquad V(HR_z)=E.
$$
For the last equality, failure gives some $x$ with $xR_z$ a nonzero multiple of $z^2$. If $x\in H$, this puts $z^2\in A$, impossible generically. Otherwise subtract a suitable multiple of $z^3$; the remainder is killed by $x$ and has all derivatives in $A$, again impossible.

Here are all possibilities for $p$:

* $p=0$ is excluded by construction.
* For $p<5$, every nonzero $x\in E^\perp$ annihilates $HR_z$, so $\dim A(x)\le5-p$. Hence $p\le2$.
* If $p=2$, these $x$ have rank exactly three, with $\ker(A\to V^*,B\mapsto Bx)=HR_z$, determining $E$ from $x$. The incidence of $[z]$ and $[x]\in\mathbf P(E^\perp)$ has dimension $5+2=7$. But the rank-three $x$-locus has dimension at most four, and then $z\in\mathbf P(E)$ has dimension at most two. Contradiction.
* If $p=1$, the single quadric spanning $HR_z$ has rank two and its support contains $z$. The dimension count $5\le\dim\mathbf P(A_{\le2})+1$ forces every quadric of $A$ to have rank at most two. At a rank-two member $B$, differentiating the rank condition gives $C|_{\ker B\times\ker B}=0$ for every $C\in A$. Thus $\dim A(x)\le2$ on $\ker B$, impossible.
* If $p=5$, the inverse of $H\to A,\ h\mapsto hR_z$ gives a map $M:A\to V$ satisfying
  $$
B M(C)=C M(B)\qquad(B,C\in A).
$$
  The linear space of such maps has dimension at least six, since the images of its injective members cover general hyperplanes $H$. It meets the rank-at-most-four determinantal variety, of codimension two, in a nonzero map $M_0$. Its rank is at least three by the lower bound on $\dim A(x)$. Every member of $\ker M_0$ annihilates $\operatorname{im}M_0$. If the rank is four this supplies a nonzero quadric $B$ of rank at most two; if the rank is three, use a singular member of the resulting pencil of ternary quadrics. For every map $M$ in the linear space, $A(M(B))\subset\operatorname{im}B$, forcing $M(B)=0$. This contradicts the injective members.

This proves the strengthened cutoff. In particular the sextic criterion becomes
$$
\boxed{\gamma_{10}\le26,\qquad \dim I_4>\gamma_{10}-21.}
$$
The §6 octic coupled-axis example also applies for $c_2=5$, with $g\ge54$.

## 3. Weight one: the next two savings

When $c_3\le5$, apply the same two-contraction argument to $T\in\Gamma_{2d-1}^*$, now with $f_Q\in S_{d-3}$ and $I_{d-2}=0$. It reduces the second rank to at most five. The four-quadrics/two-polars CI now has socle one higher than $T$, so a nonzero remainder corresponds to multiplication by a nonzero linear form in that CI. Its quadratic rank is at least
$$
(56-4\cdot6)-(35-3\cdot5)=12,
$$
since three regular quadrics remain available on the hyperplane. Contradiction. Thus $c_5=0$ and the tail vanishes.

For $c_3\le4$ one can sharpen further to $c_4\le1$. For $T\in\Gamma_{2d-2}^*$, the ordinary one-contraction exchange provides $C(T)\in S_{d-4}$ such that $T-\lambda C(T)$ has at most four essential variables. The bounded rational extension argument makes $C(T)$ linear in $T$, and it is the identity on the represented summand under its natural identification. The remainders therefore form a linear space $\mathcal R$ of dimension $c_4$. Every nonzero member has three or four essential variables by the polar socle bound.

Choose a general $R\in\mathcal R$ of maximal essential rank $r$, and any $S\in\mathcal R$. Differentiating the rank condition gives
$$
(\operatorname{Ann}_1 R)S\subset V R.
$$
If some such contraction is nonzero, its essential space has dimension at least three, in the intersection of the supports of $R,S$. Otherwise the support of $S$ is contained in that of $R$. In either case the two forms have a common linear annihilator. Consequently $VR+VS$ intersects $\lambda S_{d-3}$ trivially, and has dimension at most four.

If $r=4$, then $VS\subset VR$. A rank-three $S$ would force some nonzero derivative of $R$ to have rank at most one: take a linear annihilator of $S$ not killing $R$, and contract the three-dimensional subspace $VS\subset VR$. This contradicts the polar socle bound. Two independent rank-four members on the same support have a pencil member of smaller rank by the determinant, also impossible.

If $r=3$, the supports agree by the intersection argument. In the common ternary variables choose a regular sequence of three degree-$(d-1)$ polars. Its socle is $3d-6$, so $R,S$ correspond to forms of degree $d-4$ under its perfect pairing. Independent forms of this degree have first-multiple span of dimension at least five, since there is at most one linear syzygy and no polar relation yet in degree $d-3$. Contradiction.

Thus $c_4\le1$. This gives $g>c_2+c_3+1$ as a sufficient weight-one criterion for $c_3=3,4$, with the original zero-cost conclusion for $c_3\le2$.

## 4. Octic weight three: one cubic charge through $\gamma_{16}=38$

Put $c=\gamma_{16}-21\le17$. For $T\in\Gamma_{19}^*$, let $D$ be as in §4.

If $QT=\lambda l$ for some nonzero quadratic $Q$, the manuscript’s literal exchange shows that $l\ne0$ is impossible, while $l=0$ forces $D$ to annihilate $T$. I claim such a quadratic annihilator must exist.

Otherwise $(D:L)_2$ has dimension at least four. If it has a common factor $M$, write it $MH$ with $\dim H\ge4$. Exchange gives $f_{Mx}=xl$ for $x\in H$. Thus $LMT-\lambda l$ has at most two essential variables, impossible in degree 17 with septic polars. This recovers the excluded relation. The gcd-one case now follows exactly by the manuscript’s scalar-functional and filtered Green argument, since $17<20$.

Hence every nonzero $T$ has third rank between 16 and 17 and has a quadratic annihilator. EQ3 then forces exactly four essential variables:

- The only possible degree-19 surviving exponent pattern is $(6,6,6,1)$, since the next packing $(6,6,5,2)$ already has 19 cubic divisors.
- A surviving degree-18 monomial involving a fifth variable, or exponent at least two in the fourth, would add more than one cubic divisor to the initial sixteen. Thus there are at most four degree-18 survivors.
- Symmetry gives at most four essential variables, and the polar CI socle excludes three.

For two members $T_1,T_2$, their third-derivative spans together intersect $\lambda S_2$ trivially: multiply a putative intersection by the product of one linear annihilator of each. The resulting literal degree-four equality uses $I_4=0$. Therefore the combined third-derivative span has dimension at most 17.

Apply EQ3 to the common apolar quotient for their span. Two distinct surviving degree-19 monomials of pattern $(6,6,6,1)$ have at most six common degree-16 divisors. Their union has at least $32-6=26$, impossible. Thus $\gamma_{19}\le1$.

Finally a member of $\Gamma_{20}^*$ would have at most one essential variable by contraction into $\Gamma_{19}^*$, impossible. This proves the claimed cutoff and gives the sufficient inequality
$$
\boxed{\gamma_{16}\le38,\qquad
\dim I_5>\rho_2+1.}
$$
One can omit the additional unit whenever the actual cubic obstruction image on the quadratic solution cone is zero.
