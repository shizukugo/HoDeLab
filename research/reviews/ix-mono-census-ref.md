# Independent dual census: sextic fourfold monomial supports

**Conclusion.** I obtain 3,512 permutation orbits of possible groups, 2,269 realizable by sextic supports, eight exceptions to the full sieve, and just **one** realizable exception. On realizable groups the entire diagonal sieve can be replaced by the three permutation types

$$P=2e_i,\qquad Q=3e_i,\qquad R=2(e_i+e_j)\quad(i\ne j).$$

Keep both purity and the equal-column transposition test. All three diagonal types are indispensable in this reduced list. In fact any selection of the original junior diagonal permutation types that gives the same result needs at least three types. Nothing of order six is needed. The only exceptional family has exactly 144 pure middle weights, all residual, in four complex characters of multiplicity 36 (two conjugate pairs).

## Method and completeness

Take $L=\{a\in(\mathbb Z/6)^6:\sum a_i=0\}$ and $A\le L$. I enumerated the *dual* groups rather than the exponent spans. Via the perfect pairing with $L$, $H=A^\perp/\langle\boldsymbol 1\rangle$ is a product $D\times T$ of subspaces of $\mathbb F_2^6/\boldsymbol 1$ and $\mathbb F_3^6/\boldsymbol 1$. Fix representative $b_6=0$ in each. Every pair gives exactly one $A$. Each space is built from zero by adjoining one vector at a time; a whole resulting extension is marked as seen because every new vector in it yields that same extension of its parent. A sorted list of member indices is the exact key. This exhausts the lattice by induction on dimension. The simultaneous permutation orbits of pairs are traversed by the five adjacent transpositions, renormalizing the last coordinate after each move. No choice of normal form for $A$ is involved.

For a vector $a\in L$, record its dot products with the chosen bases of $D,T$ in base 2 and 3. Their pair is its character signature. Two vectors have the same signature exactly when their difference belongs to $A$. Hence the following are exact tests:

* **Realizability.** Of the 456 non-pure degree-six rows with coordinates in $0,\ldots,5$, retain all those of signature zero. Their mod-2 and mod-3 ranks must equal $5-\dim D$ and $5-\dim T$ respectively. This is necessary and sufficient by CRT: any subgroup contains each prime projection separately by multiplying by 3 or 4. Pure powers contribute zero. The last coordinate is redundant in rank computations.
* **Purity.** Of the 2,605 admissible words, 1,751 have sum 18 and 854 do not. Discard a middle word if its signature appears among the 854. This tests the entire coset, not just a prescribed set of shifts.
* **Diagonal.** A diagonal test $b$ applies exactly when its normalized reductions belong to $D,T$ and $b\cdot w=0$ modulo 6. The full test uses the 455 vectors of integer sum 1 through 5 with at least two zero entries, in 17 permutation types. Track a bit set of the successful types for each weight. The reduced test intersects it with the three bits above.
* **Transposition.** Columns $i,j$ agree on $A$ exactly when $e_i-e_j$ belongs to the dual group. Discard $w$ if any such pair has $w_i\ne w_j$. For mixed sextics, equality mod 6 is equality as integers.

## Counts

There are $374\times2664=996336$ labelled dual pairs. Entries below count groups with at least one surviving weight; labelled counts retain the six coordinate names. The last two columns count weights summed once per surviving group representative, **not** orbits of weights.

|Tests|All orbits|All labelled|Realizable orbits|Realizable labelled|All weights / reps|Realizable weights / reps|
|---|---:|---:|---:|---:|---:|---:|
|None|3512|996336|2269|639827|6149512|3973019|
|Purity|1368|333786|602|126094|270657|84571|
|Purity + full diagonal|75|6112|37|2046|9994|5818|
|Purity + transpositions|916|256814|323|78993|71117|16527|
|All three|8|500|1|10|666|144|

Here are all eight orbits. Each digit string in the basis columns is a row with sixth digit zero. The required rank pair follows from the basis sizes; the observed pair uses all degree-six rows lying in $A$. Only the first passes. The last column counts distinct complex signatures of residual words.

|Orbit size|Basis $D$|Basis $T$|Required|Observed|Mixed rows|Words|Signatures|
|---:|---|---|---|---|---:|---:|---:|
|10|111000|210000 201000 000210|4,2|4,2|14|144|4|
|10|111000|210000 201000 200100 200010|4,1|4,0|6|144|12|
|90|110000 101100|201000 200100 020010|3,2|2,2|6|144|8|
|45|110000 101100|210000 201000 200100 200010|3,1|2,0|2|32|4|
|180|110000 001100 101010|210000 201000 200010|2,2|0,1|2|22|2|
|90|110000 001100 101010|210000 101100 101010|2,2|0,0|0|24|2|
|60|110000 001100 101010|201000 020100 200010|2,2|0,2|2|144|16|
|15|110000 001100 101010|210000 201000 200100 200010|2,1|0,0|0|12|2|

## Sharp reduced sieve

For **realizable** groups, fixing purity and transpositions, the independently counted effects of all eight subsets are:

|Diagonal types used|Group orbits|Labelled groups|Weights / reps|Labelled group–weight pairs|
|---|---:|---:|---:|---:|
|None|323|78993|16527|2618708|
|P|66|16825|5682|575850|
|Q|155|28958|5223|574568|
|P,Q|5|130|992|20640|
|R|139|44340|4434|960450|
|P,R|58|15880|2416|325770|
|Q,R|9|1540|340|34560|
|P,Q,R|1|10|144|1440|

For each realizable $(A,w)$ passing purity and transpositions, let $K(A,w)$ be the set of sorted junior diagonal types that discard it. Among **nonempty** such sets the inclusion-minimal ones are exactly

$$\{000002,000004\},\qquad \{000003\},\qquad \{000011,000022,001111\}.$$

The code computes this antichain directly. Thus choosing any one type from each is sufficient, and the three sets are disjoint. The first two alternatives in the first set are inverses, as are 000011 and 001111 projectively. The prime-order choice is $P,Q,R$. This is minimality among tests by these permutation types with purity and transpositions fixed, not a lower bound on arbitrary algebraicity arguments. The reduction is not asserted for unrealizable groups.

Small direct witnesses (all six pure powers understood) are below. The entire admissible part of each coset can also be listed by repeatedly adding the displayed rows mod 6. I checked the witnesses directly this way, independently of the dual traversal.

|Mixed generators|$w$|$\#A$|Admissible part of $w+A$|$K(A,w)$|
|---|---|---:|---|---|
|330000 003300 003030 021111|344331|48|323253, 323523, 341334, 344331|000002, 000004|
|240000 002400 000024|444141|27|442323, 442341, 444123, 444141|000003|
|240000 002400 000024|515151|27|all concatenations of three pairs from 15, 33, 51|000011, 000022, 001111|

All three examples have no equal columns. For the need for transpositions, take the mixed row 111111 and $w=123345$. No nonzero shift by this row is admissible, and no junior diagonal annihilates the row. The weight is removed by an equal-column transposition.

## The exceptional support, exactly

For the first representative let the two triples be 123 and 456. The dual bases give

$$A=B\oplus B,\qquad B=\{x\in(\mathbb Z/6)^3:\ \sum x_i=0\pmod6,\quad x_1=x_2=x_3\pmod3\}.$$

Indeed mod 2 each triple has even sum, and mod 3 each is constant. Here $|B|=12$, $|A|=144$, $|H|=54$. A nonnegative row of total degree six must lie in a single triple. Besides the pure powers the only rows in either triple are

$$330,303,033,\qquad411,141,114,\qquad222.$$

In particular the form splits into a sum of ternary sextics. On each triple the allowed form is a quadratic expression in $x^3,y^3,z^3,xyz$. **Not all fourteen mixed monomials must be present.** To generate $B$ in each triple, the chosen rows must have at least two distinct odd-coordinate pairs (the mod-2 rank condition), and must contain some permutation of 411 or the row 222 (the mod-3 rank condition). This is both necessary and sufficient. There are 104 labelled choices per triple: among 128 subsets, 20 use at most one odd pair, and another four use at least two pairs but only rows of type 330. Hence there are $10\cdot104^2=108160$ labelled exceptional supports, with 4 to 14 mixed rows. Up to $S_3$ each triple has 30 choices: the three pairs are colored absent / 330 only / 411 only / both, up to permutation, with at least two active, giving 16 multisets. Allow either choice of 222 and remove two multisets lacking mod-3 rank when 222 is absent. Unordered pairs give 465 supports up to $S_6$; the triple partition is intrinsic from the mod-2 span (the two connected components of its weight-two vectors).

**Manual check of the pure characters.** A triple coset is specified by its parity sum and its mod-3 triple up to adding a constant. If any two mod-3 residues agree, shift all three so none is zero. Two entries then have equal nonzero residue. Giving those two entries both even or both odd parity, keeping the third parity fixed to achieve the prescribed parity sum, gives two admissible triples whose integer sums differ by six. Such a coset cannot occur in a pure middle block. Otherwise there are residues $0,1,2$ in some order. The zero residue must give 3. Even parity sum allows both totals 6 and 12, while odd parity sum gives exactly the permutations of 135 or 234, of sum 9. Thus the two triples independently give $12^2=144$ words. Each triple has two orientation classes modulo common shift, six words in each. The four product signatures therefore have 36 words apiece. Negating reverses both orientations, giving two rational conjugate pairs. No columns coincide, and the code checks that none of these weights is removed even by the full junior list.

## Reproduction

The following is the complete dependency-free JavaScript program I ran. Save the code block as a plain .js file and use Node.js or Bun. The tables printed as arrays have columns [group orbits, labelled groups, weights summed over orbit representatives, labelled group–weight pairs]. The array index is a bit mask: for **all** and **real** the bits 1,2,4 mean purity, full diagonal, transpositions. For **prime** the bits mean $P,Q,R$ on realizable groups with purity and transpositions already imposed. The exceptional triple ordering in the final assertion is the deterministic one produced by this traversal.

```js
'use strict';
const seq = (n, f) => Array.from({length:n}, (_,i) => f(i));
const add = (a,b) => a+b, sum = v => v.reduce(add,0);
const dot = (a,b) => a.reduce((t,x,i) => t+x*b[i],0);
const grid = (p,k) => seq(p**k, i => seq(k, () => {
  const x = i%p; i = (i-x)/p; return x;
}));
function check(x) { if(!x) throw Error('inconsistent result'); }
const swaps = seq(5,i => { const s = seq(6,j=>j); s[i]=i+1; s[i+1]=i; return s; });
const pairs = [], roots = [];
for(let i=0;i<5;i++) for(let j=i+1;j<6;j++) {
  pairs.push([i,j]); roots.push(seq(6, t=>+(t===i)-+(t===j)));
}
const words = grid(5,6).map(v => v.map(x=>x+1)).filter(v => sum(v)%6===0);
const mid = words.filter(v=>sum(v)===18), bad = words.filter(v=>sum(v)!==18);
const mono = grid(6,6).filter(v=>sum(v)===6);
const small = grid(6,6).filter(v=>sum(v)>0 && sum(v)<6 && v.filter(x=>!x).length>=2);
const forbidden = small.map(b => mid.flatMap((w,i)=>dot(w,b)%6===0 ? [i] : []));
const unequal = pairs.map(([i,j]) => mid.flatMap((w,t)=>w[i]!==w[j] ? [t] : []));
function dual(p) {
  const vec = grid(p,5).map(v=>v.concat(0));
  function code(v) { // modulo scalars, including signed inputs
    let z=0;
    for(let i=4;i>=0;--i) z=p*z+((v[i]-v[5])%p+p)%p;
    return z;
  }
  const plus = vec.map(v=>vec.map(u=>code(v.map((x,i)=>x+u[i]))));
  const groups=[], index=new Map(), key=S=>S.sort((x,y)=>x-y).join(',');
  function put(S,B) {
    const k=key(S);
    if(index.has(k)) return;
    index.set(k,groups.length);
    groups.push({S,B});
  }
  put([0],[]);
  for(const {S,B} of groups) {
    const seen = new Set(S);
    for(let v=1;v<vec.length;v++) if(!seen.has(v)) {
      const T=S.slice();
      for(let c=1,u=v;c<p;c++,u=plus[u][v]) for(const x of S) {
        const y=plus[u][x]; T.push(y); seen.add(y);
      }
      put(T,B.concat(v));
    }
  }
  const gen = swaps.map(s=>vec.map(v=>code(s.map(i=>v[i]))));
  const fields = {mid,bad,mono};
  for(const h of groups) {
    h.next=gen.map(g=>index.get(key(h.S.map(x=>g[x]))));
    const member = new Set(h.S);
    h.small=small.map(v=>member.has(code(v)));
    h.roots=roots.map(v=>member.has(code(v)));
    for(const name in fields) {
      h[name]=Uint8Array.from(fields[name],v=>h.B.reduce((z,b)=>p*z+dot(v,vec[b])%p,0));
    }
  }
  return {groups,vec};
}
const {groups:D,vec:V2}=dual(2), {groups:T,vec:V3}=dual(3);
function* orbits() {
  const seen=new Uint8Array(D.length*T.length);
  for(let k=0;k<seen.length;k++) if(!seen[k]) {
    const stack=[k]; seen[k]=1;
    for(const a of stack) {
      const d=D[Math.floor(a/T.length)], t=T[a%T.length];
      for(let i=0;i<5;i++) {
        const b=d.next[i]*T.length+t.next[i];
        if(!seen[b]) {seen[b]=1; stack.push(b);}
      }
    }
    check(720%stack.length===0);
    yield [D[Math.floor(k/T.length)],T[k%T.length],stack.length];
  }
}
function rank(rows,p) {
  const B=[];
  for(const row of rows) {
    const x=row.map(a=>a%p);
    for(let j=0;j<5;j++) if(x[j]) {
      if(!B[j]) { B[j]=x.map(a=>x[j]*a%p); break; } // a nonzero entry is its inverse
      const m=x[j];
      for(let i=j;i<5;i++) x[i]=(x[i]+(p-m)*B[j][i])%p;
    }
  }
  return B.filter(Boolean).length;
}

const sorted=v=>v.slice().sort().join('');
const types=[...new Set(small.map(sorted))].sort();
const bit=s=>1<<types.indexOf(s);
const junior=small.map(b=>bit(sorted(b)));
const ABC=['000002','000003','000022'].map(bit);
const subsets=seq(8,z=>ABC.reduce((a,b,j)=>a|((z>>j&1)?b:0),0));
const table=()=>seq(8,()=>[0,0,0,0]);
const all=table(), real=table(), prime=table(), obstructions=new Set();
function bump(row,n,k) {
  if(n) {row[0]++;row[1]+=k;row[2]+=n;row[3]+=n*k;}
}
const profile=(B,V)=>B.map(j=>V[j].join('')).join(' ');
console.log('dimensions',D.length,T.length,mid.length,bad.length,mono.length,small.length,types.length);
for(const [d,t,k] of orbits()) {
  const rows=mono.filter((v,i)=>!d.mono[i]&&!t.mono[i]);
  const r2=rank(rows,2), r3=rank(rows,3);
  const actual=(r2+d.B.length===5 && r3+t.B.length===5);
  const hit=new Uint8Array(32*243);
  for(let i=0;i<bad.length;i++) hit[243*d.bad[i]+t.bad[i]]=1;
  const fail=Uint8Array.from(mid,(_,i)=>hit[243*d.mid[i]+t.mid[i]]);
  for(let j=0;j<roots.length;j++) if(d.roots[j]&&t.roots[j])
    for(const i of unequal[j]) fail[i]|=4;
  const kill=new Uint32Array(mid.length);
  for(let j=0;j<small.length;j++) if(d.small[j]&&t.small[j])
    for(const i of forbidden[j]) kill[i]|=junior[j];
  const freq=new Uint16Array(8), reduced=new Uint16Array(8);
  for(let i=0;i<mid.length;i++) {
    freq[fail[i]|(kill[i]?2:0)]++;
    if(!actual||fail[i]) continue;
    if(kill[i]) obstructions.add(kill[i]);
    for(let m=0;m<8;m++) if(!(kill[i]&subsets[m])) reduced[m]++;
  }
  for(let m=0;m<8;m++) {
    let n=0;
    for(let z=0;z<8;z++) if(!(z&m)) n+=freq[z];
    bump(all[m],n,k);
    if(actual) { bump(real[m],n,k); bump(prime[m],reduced[m],k); }
  }
  if(actual) check(reduced[7]===freq[0]);
  if(!freq[0]) continue;
  const blocks=new Map();
  for(let i=0;i<mid.length;i++) if(!fail[i]&&!kill[i]) {
    const c=243*d.mid[i]+t.mid[i]; blocks.set(c,(blocks.get(c)||0)+1);
  }
  console.log('exception',k,profile(d.B,V2),'/',profile(t.B,V3),
    'ranks',r2,r3,'rows',rows.length,'weights',freq[0],'blocks',blocks.size);
  if(actual) {
    console.log('support',rows.map(v=>v.join('')).sort().join(' '));
    console.log('character sizes',[...blocks.values()]);
    const triple=v=>['135','234'].includes(sorted(v));
    for(let i=0;i<mid.length;i++) {
      const target=triple(mid[i].slice(0,3))&&triple(mid[i].slice(3));
      check(target===(!(fail[i]&1)) && target===(!fail[i]&&!kill[i]));
    }
  }
}
const minimal=[...obstructions].filter(m=>![...obstructions].some(n=>n!==m&&(m&n)===n));
console.log('minimal',minimal.map(m=>types.filter(t=>m&bit(t))));
console.log('all',all,'real',real,'prime',prime);
```
