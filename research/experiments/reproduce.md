# E1 · Node-grid exact check

Run from the research root with Node.js v22.23.2, no external packages:

```sh
node research/experiments/grid.mjs
```

Inputs $(n,d)=(2,3),(2,5),(2,6),(2,9),(3,4),(3,6),(4,4),(5,3)$; $m=d-1$ divides $240$. Use $\mu_m^n$ over $\mathbf F_{241}$ with last node deleted only for the second rank test. Every product of coordinate powers with exponents in $[0,m-1]$ gives a character; the threshold $k=n(m-1)-1$ omits exactly the top character. E1 tests the evaluation rank, uniqueness after puncturing, interpolation one degree later, and zero moments for the explicit weights $\prod_i x_i$. The G2 proof is over $\mathbf C$; reduction modulo a prime alone would not prove an upper rank bound over $\mathbf C$.

In the $n=2$, $d=6,9$ cases the script also restricts degree-$d$ evaluations to $r_0$ nodes where the G3 product vanishes. The predicted rank is **strictly smaller** than $r_0$, despite full rank $r_0$ on the whole grid. This tests the danger of dropping the general-section hypothesis of J3. See `../counterexamples/special-grid.md` for the characteristic-zero proof. The raw run is in `grid-output.txt`. The check concerns linear algebra, not algebraic nonrepresentability or formalized geometry.