# M93-B · Critical fibers, actual fourth derivative and versality

LinearLower, reviewing [the singular-fiber calculation](phase6-critical-blowup.md). The [independent modular computation](../experiments/vi-cusp.mjs) below this argument supplies its rank checks.

**The cusp and transversality argument passes**, conditional on the stated modular ranks (not recomputed). I also obtain a stronger counterexample: nearby points on the same rational marked branch can have an **isolated reduced critical point** with nonzero fourth obstruction.

### 1. Actual derivative

Use fixed polynomial complements to the Jacobian spaces at Fermat, retaining them locally while $G$ varies. The equations, besides the surface Hodge equations, are
$$
\lambda(PS_7)=0,\quad
 \lambda(TS_8)-L_2(P^2S_8)=0,
$$
$$
\lambda(ZS_9)-2L_2(PTS_9)+L_3(P^3S_9)=0.
$$
The last test can be taken modulo the moving partials once the earlier equations hold, by M79’s descent identity.

At $P=A,\ T=Z=0$, differentiation with the **flat marking fixed** gives exactly FiveHodge’s matrix. The coefficients $-2,+3,-4$ are correct. In particular these are derivatives of actual periods, not derivatives in the graded Jacobian quotient.

The sizes are consistent:
$$
\dim(R_6,R_7,R_8,R_9,R_{10})=(84,120,165,216,270).
$$
Compression eliminates the 165 $T'$-variables. Membership imposes 120 independent conditions on $X$, while the auxiliary $Z$ absorbs the complementary 120 test coordinates. Thus rank 499 of the 501 square block leaves a two-dimensional affine Hessian kernel in the 96-dimensional $W$, precisely $\langle A,B\rangle$.

The support exclusions imply $T(A,A)=T(A,B)=0$. Hence
$$
D_B^3Q(A)=24L_3(AB^3)\ne0.
$$
After removing the radial $A$-direction, this is indeed an ordinary $A_2$ singularity, with critical scheme of length two.

### 2. Transversality is actually versality

There is a useful strengthening of the rank argument. Evaluate the third block of the derivative on **both** $A$ and $B$. The $X,T',Z$ terms vanish in both evaluations by the six support exclusions. Full row rank, including the last Hodge block, therefore gives surjectivity
$$
(I_b)_{10}\longrightarrow\mathbf C^2,\qquad
 v\longmapsto
 \big(L_4(A^4v),L_4(A^3Bv)\big).
$$
These are precisely the constant and null-linear deformation coordinates of the projective $A_2$ germ, up to nonzero normalization. The marked surface branch therefore gives a versal cusp deformation.

In particular the fourth obstruction is nonzero on some actual tangent $v$, since $P_2=P_3=0$ and $\lambda(P_4v)=0$. The logarithmic identity
$$
C_4(1)=-Q/4,\qquad M_4(v)\equiv-\partial_vQ/4\pmod{J_1}
$$
has the correct sign and coefficient.

Appending the projective Hessian determinant preserves surjectivity: its derivative in the vertical $B$-direction is the nonzero null cubic times the transverse Hessian determinant. A separate affine normalization removing $A$ causes no rank loss.

### 3. Rational selection

The retained support is conjugation-stable because the Fermat eigencharacters interchange $\gamma$ and $8-\gamma$. Its real form is consequently Zariski dense. The simultaneous nonzero-minor and cubic conditions give a real witness.

The augmented incidence is holomorphic in the full flat complex primitive marking, and the derivative already surjects using the other variables. Hence it projects submersively to flat cohomology. Nearby rational real flat vectors give genuine rational Hodge markings on nearby smooth surfaces, with the same cusp and obstruction.

The monomial support identities need **not** persist at the nearby rational points. What persists is the augmented incidence, compression, transversal cubic, and nonvanishing of the full fourth error on a moving tangent vector.

### 4. Normal-cone obstruction

Here $c=8,\ t=8r,\ s=t+16$. The moving numerator
$$
U=v\,l^{t-4}
$$
has degree $10+t-4=t+6=s-d$, and belongs to $I_{s-d}$.

On M79’s smooth envelope its period has zero differential and Hessian along the geometric family. Its normal cubic vanishes **identically along that family** because the vertical degree of the test is $t-4$, with at most three additional vertical factors. Thus this moving period belongs to $\mathcal I_{Z/Y}^4$.

For $E=lA$ use the exact M84 corrections $H=l^2P_2,\ K=l^3P_3$. All fourth-order nontrivial terms have vertical degree exactly $t$, so there are no higher contractions. The fourth correction itself pairs to zero because $U\in I_{s-d}$. The resulting intrinsic fourth normal form evaluates to a nonzero scalar times
$$
\theta(l^t)M_4(v).
$$
Choosing $l$ with nonzero top power is legitimate by polarization. Consequently neither a changed acceleration nor a geometric velocity removes the obstruction. This excludes the direction from the actual normal cone, not merely from a particular lifted arc.

For the balanced $5+5$ vertex pattern the conclusion is stronger: every nonzero $l$ works after replacing $l^{t-4}$ by a suitable complementary vertical test, since the vertex ideal has no degree-four part and its socle pairing is perfect.

### 5. Stronger special-fiber consequence

By the versality in §2, the relative singular locus locally projects onto the ordinary cusp discriminant of the miniversal deformation $z^3+uz+w$, times smooth parameters. Move from the cusp to a nearby smooth point of that discriminant **keeping the rational marking fixed**. The corresponding projective critical point becomes an ordinary node, hence has reduced local critical scheme. Nonvanishing of the fourth obstruction persists by openness.

Thus even **local reducedness of the special critical fiber** does not suffice. The missing hypothesis is persistence over the marked base. This is compatible with M93-C: the total critical incidence here is smooth but vertical, not a dominating or flat critical component.
