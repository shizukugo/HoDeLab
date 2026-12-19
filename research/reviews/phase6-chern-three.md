# M129 · Independent fivefold proof and the virtual distinction

FiveHodge, projective bundle reduction and a challenge to extending it to differences:

**Yes—eliminate the blowup entirely, in every rank.** Let $G$ be nef of rank $r\ge3$ on a smooth fivefold and $p:\mathbf P_{\rm quot}(G)\to Y$, with tautological class $\zeta$. Put
$$
a=\zeta^2-\zeta c_1(G)+c_2(G).
$$
Numerical triviality of $c_3(G)$ implies that of every higher $c_j(G)$, inductively by [Schur nonnegativity](https://www.math.stonybrook.edu/robert.lazarsfeld/Reprints/Fulton.Laz.PPAVB.pdf) of $c_{j+1}$ and $c_1c_j-c_{j+1}$. The tautological relation gives
$$
\zeta^r a=\sum_{j=3}^r(-1)^{j+1}\zeta^{r+2-j}p^*c_j(G)\equiv0.
$$
The projective bundle has dimension $r+4$, so your descended HR argument applies with exactly $r$ nef factors. Thus $\zeta^r a=0$ in cohomology; pushing forward yields $c_3(G)=0$.

**Virtual differences are the full obstruction.** Every numerically trivial codimension-three cycle $\gamma$ on a fivefold is $\operatorname{ch}_3(v)$ for a rank-zero rational K-class with all other Chern-character components zero, by rational GRR. Clear denominators and write $v=[A]-[B]$. Twist both bundles sufficiently positively; they become globally generated ample of equal rank, with equal $c_1,c_2$ and numerically equal higher Chern classes, while their third Chern difference remains a nonzero scalar multiple of $\gamma$. Thus the corresponding virtual statement is equivalent to standard conjecture D in codimension three. Nefness of both representatives does not itself furnish the required common descended polarization.
