# IX.79 · The single extra section: an explicit rank-one placement

**Dependencies.** IX.74–75, including IX.75t, with an independent [rank, section lattice and signed-functor audit](../reviews/ix-section-placement-ref.md).
## 1. Statement and surface

There is a centre for [IX.75](ix-hilbert-cubic.md) at which one can make the entire change by **two integral line tensors and a single lifted spherical twist**, with no initial analytic move or choice of a CM centre. The resulting object has rank one, first Chern class zero and second self-Ext dimension 17. At all sufficiently near periods in its active five-dimensional ordinary domain its *integral* second Chern class is algebraic, with associated operator $b+2$ on the whole rank-21 block. In the original geometry every coefficient below is explicit. [The degree-two return](ix-isotropic-return.md) uses this to obtain an integral multiple by an actual generically finite map. The resulting Picard-one surface is **not** the elliptic centre.

Use the smooth minimal elliptic K3 model
\[
 y^2=x^3+(a t^7+b_0)x+c t^7+d,\qquad
 (a,b_0,c,d)=(-128/7,23/336,-416/21,-523/24192).
\]
Put $\nu^2=-128/7$ and use the sections
\[
 \begin{split}
 R_0(t)&=\left(t-1/12,\ \nu\left(t^4+t^3/2-t^2/8+t/16-5/128\right)\right),\\
 P(t)&=(-13/12,\ -y(R_0(-1))).
 \end{split}                                                           \tag{1}
\]
The square of the second coordinate of $P$ is $-175/128$. For $R_0$ the right side has coefficients $(-25/896,5/56,-1/4,1,0,0,0,-128/7,-128/7)$ in increasing order, agreeing with the square displayed. For $P$, $a(-13/12)+c=0$. With $u=t^7$ the discriminant factor $4(au+b_0)^3+27(cu+d)^2$ has nonzero constant $78125/5619712$ and discriminant $-237664278937600/16807$. Rescaling by $x=\lambda^2 x', y=\lambda^3 y',t=\mu t'$ with $\lambda^6=-d$ and $c\mu^7=\lambda^6$ gives the family of IX.75. In particular the bundle is that of an elliptic K3 and [the geometric verification](../reviews/ix-hilbert-union-audit.md) applies. There are no further reducible fibres. We use $g(t,x,y)=(\zeta_7t,x,y)$, $R_i=g^i R_0$ with subscripts modulo seven. Write $F,O,K,P,\delta$ for the classes of IX.75, $2\delta$ effective. In this note $K$ denotes the nonidentity component at infinity, not a canonical bundle.

**Pairings.** The new sections are disjoint from $O$, meet $F,K$ once, and
\[
 R_i^2=-2,\qquad R_iR_j=2\ (i\ne j),\qquad R_iP=1.                      \tag{2}
\]
In finite coordinates two of the $R_i$ can meet only at $t=0$; there $y\ne0$ and the slopes of $x$ are distinct. Equality of an $x$-coordinate with $x(P)$ occurs at the rotated value of $-1$ where the signs were chosen opposite, so there is no finite intersection with $P$. At infinity use $s=1/t$, $X=s^4x,Y=s^6y$ and the blowup chart $X/s,Y/s$. At the common point on $K$ the coordinates $s,Y/s$ are regular parameters since the coefficient of $X/s$ in the equation is $a\ne0$ at zero. The slopes of $Y/s$ for $R_i$ are the distinct nonzero $\nu\zeta_7^{-4i}$, while $P$ has slope zero. This gives one simple intersection for each pair there. The sections meet the exceptional component transversely. This verifies (2); the squares are by adjunction.

The invariant projection is
\[
     \bar R=\tfrac17\sum R_i=(12F+6O-3K+P)/7.                            \tag{3}
\]
Indeed the invariant four-space has the basis of IX.75, and (2) gives these coefficients by pairing. Consequently the $R_i-\bar R$ have matrix $-4(I-\mathbf1\mathbf1^t/7)$, with their only relation the sum. On these vectors the ordinary operator and its extended lift act by $2+g+g^{-1}$. No assertion on the exact Picard number of the enhanced centre is required.

## 2. Exact input and reduction to rank one

Use $X=S_0^{[2]}$ of this elliptic centre and the ideal $I$ in IX.75. It uses the orbit graph and the three planes of $F-K,O,P$; **the seven $R_i$ are not extra planes**. The rigid lci proof and $\operatorname{ext}^2(I,I)=17$ apply unchanged. Write $c_0=F+O-K$, $r=\alpha-c_0+P+5\beta/4$, $p(x)=x^3-5x^2+6x-1$. Let $A$ be the extended operator of IX.75 §3 for $-v(I)$ with its corrected additive scalar $17/10$. For direct reproduction on coordinates $(k,y,l)$ it is
\[
 A(k,y,l)=\left(5k/4+l,\ By+k(c_0+P)/2,\ 25k/16-(c_0+P,y)/2+5l/4\right),
\]
where $B$ is the ordinary operator of that union. Put
\[
 x=R_0-3F-2O-P,\qquad w=\alpha+x+\delta/2-5\beta/4,\qquad z=Aw,\qquad t_2=A^2w .
\]
Here $x^2=-2$. From (2)–(3) and the displayed operator,
\[
\begin{split}
 z&=(0,-12F-6O+K-3P+5\delta/2+2R_0+R_1+R_6,1/2),\\
 (w,r)&=1,\quad (w,w)=0,\quad(w,z)=-1,\quad (z,z)=3/2,\\
 p(A)w&=r/4,\quad (z,t_2)=55/4,\quad(t_2,t_2)=475/8.                   \tag{4}
\end{split}
\]
For example $p(5/2)=-13/8$ and $(r,r)=-13/2$ immediately give the $r/4$ term. In the four-dimensional invariant space $P_4=\langle r,w,z,t_2\rangle$ use
\[
     u_1=r+z,\qquad u_2=t_2-z/2-2r .
\]
Both are perpendicular to $w$, null and paired to 26. Thus they span a rational hyperbolic plane; the remaining binary contains $w$ and is also hyperbolic since $(w,z)=-1$. This verifies independence and $P_4\simeq U_{\mathbf Q}^2$ without first postulating a nondegenerate cyclic module. Its perpendicular $W'=P_4^\perp$ is nondegenerate, $A$-stable and killed by $p(A)$. It has rational signature $(2,19)$, and the original period and conjugate are in it, so the signatures at the three places are $(2,5),(0,7),(0,7)$. In this note $W'$ is the **seven**-space, not the ambient eight-space of IX.75.

**The actual functor.** Use the upper shifted axis $\alpha_+=B_{\delta/2}\alpha$. By $x^2=-2$ we have $w=B_x\alpha_+$. Tensor by $\mathcal O(-x)$, then exchange $\alpha_+,\beta$ by the negative reflection in $\alpha_++\beta$ (minus identity on the common orthogonal). This is an actual lifted K3 spherical twist, up to a line-tensor conjugation: [Beckmann, Definition 5.2 and Proposition 7.2](https://arxiv.org/html/2103.13382#S7.Thmthm2) give it for the lower shift $B_{-\delta/2}$, so conjugate by $B_\delta$. Equivalently use [Taelman, Theorem 9.4](https://arxiv.org/html/1906.08081v5#S9) with the opposite convention for the exceptional half. The word with two line tensors counts the **upper** lift in this convention. An overall cohomological sign of the functor, if needed, is fixed by a shift. Write $Q$ for this action including the first tensor. Then
\[
      Qw=\beta,\qquad Qz=\alpha+D+s\beta,\qquad
      D=12F+6O-K+3P-2\delta-2R_0-R_1-R_6 .
\]
Indeed after removing $x$ the ordinary part of $z$ is unchanged as its $\alpha$ coefficient is zero; the exchange gives $D=\delta/2-z_H$. Here $D^2=6$. Finally tensor by $\mathcal O(-D)$, so $Q_0=B_{-D}Q$ gives $Q_0z=\alpha-3\beta/4$ by the square in (4). The resulting actual complex $G$ has rank one and $c_1(G)=0$: in $A_0\beta=Q_0z$, $A_0=Q_0 A Q_0^{-1}$, these are precisely the first two entries for the **negative** Mukai convention. In particular no twist on a varying complex manifold is needed.

## 3. The ordinary lattice and integral cycle

The ordinary $W=Q_0W'$ is perpendicular to both $\beta$ and $\alpha$, since it is perpendicular to $Q_0 w,Q_0 z$. The complementary ordinary plane contains two explicitly known nulls. For $u=(k,y,l)\in w^\perp$ its image after the exchange has ordinary projection $-y+k(x+\delta/2)$ because the upper shift is removed on entry and restored on exit, and the final tensor fixes this projection. Thus, up to a common minus sign, the projections of $Q_0u_1,Q_0u_2$ are
\[
\begin{split}
 H_1={}&-10F-5O+2K-P+2\delta+R_0+R_1+R_6,\\
 H_2={}&-41F-39O/2+3K-25P/2+7\delta+13R_0/2+7(R_1+R_6)/2+R_2+R_5.
\end{split}
\]
In particular $H_1,H_3=H_1/2+H_2$ are integral, $H_1^2=H_2^2=0$, $(H_1,H_3)=26$, $H_3^2=26$. Saturation, including the two coprime minors 4 and 57, is proved in [IX.80a §5](../reviews/ix-isotropic-return-audit.md); it is not required for the local motion.

Since $A_0\beta=\alpha-3\beta/4$, the traceless tensor relation of IX.75 gives on $W$
\[
                 B_{c_2(G)}=b+2,\qquad b=A_0|_W.                       \tag{5}
\]
Indeed $J=-[v(G)]_4=c_2(G)-c_2(X)/24$, with subscript ordinary degree four. The coefficient of $\beta$ in $A_0\beta$ is $-\operatorname{tr}(B_J)/25+17/10=-3/4$. Thus $B_J|_W=b+3/4$ and the Todd correction adds $5/4$. The ordinary complementary two-dimensional rational space cannot share the cubic eigenvalue; (5) has active multiplicity exactly seven.

In the unpolarized local period chart take the active open of $W$ as in IX.75. The integral classes $H_1,H_3$ stay of type $(1,1)$, so the members are projective by the positive square of $H_3$. The contractions of the second character have rank $21-5=16$ by the polarized calculation of [IX.75t §2](ix-hilbert-traces.md). Together with scalar trace this exhausts the second Ext dimension 17. Apply the same two-trace proof **with zero adjustment**. The resulting integrable superconnection on the original graded smooth bundle represents an actual derived object on each sufficiently nearby member $Y$, by Bondal–Rosly and projective GAGA as there. Its second Chern class therefore has an integral algebraic representative $J_Y$ (total Chern classes of a virtual bundle are defined by the quotient). The underlying integral topological class is unchanged by the construction, as follows also by taking the constant term of the homotopy comparison in [IX.73a §4](../reviews/ix-higher-trace-audit.md). In particular (5) holds on $Y$ with $J_Y$. At very general points $T(Y)=W$ and the divisor space is the indicated plane.

The [isotropic-return theorem](ix-isotropic-return.md) below supplies a genuinely finite-degree geometric way back. Alternatively [IX.75 §7](ix-hilbert-cubic.md) already applies rationally. This construction does not assert that the rank-one complex is an ideal sheaf, nor that $J_Y$ has an effective representative.
