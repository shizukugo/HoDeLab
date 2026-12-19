// Exact diagnostic for M121 and M124, not a proof on other varieties.
import assert from 'node:assert/strict';

// In (P^1)^m with H=sum x_i and D=sum (i+1)x_i on the first p factors,
// the squared Hodge norm of x_I for H+yD has leading exponent p-2|I∩[p]|.
// Inactive variables tensor with the identity; enumerate the active block.
function popcount(n) {
  let k=0;
  for (; n; n &= n-1) ++k;
  return k;
}
function gcd(a,b) {
  while (b) [a,b]=[b,a%b];
  return a<0n ? -a : a;
}
function rank(a,cols) {
  let r=0;
  for (let j=0; j<cols && r<a.length; ++j) {
    const i=a.findIndex((row,h)=>h>=r && row[j]!==0n);
    if(i<0) continue;
    [a[i],a[r]]=[a[r],a[i]];
    for(let h=r+1;h<a.length;++h) {
      if(!a[h][j]) continue;
      const x=a[r][j], y=a[h][j];
      for(let l=j;l<cols;++l) a[h][l]=x*a[h][l]-y*a[r][l];
      let g=0n; for(let l=j+1;l<cols;++l) g=gcd(g,a[h][l]);
      if(g>1n) for(let l=j+1;l<cols;++l) a[h][l]/=g;
    }
    ++r;
  }
  return r;
}
let tested=0,sharp=0;
for(let p=0;p<=8;++p) {
  const layers=Array.from({length:p+1},()=>[]);
  for(let s=0;s<2**p;++s) layers[popcount(s)].push(s);
  for(let j=0;j<=p;++j) for(let b=1;b<=p+1;++b) {
    const from=layers[j], to=layers[j+b]??[], s=p-2*j;
    // Matrix of D^b/b! on arbitrary linear combinations, not just monomials.
    const a=to.map(v=>from.map(u=>{
      if((v&u)!==u) return 0n;
      let c=1n;
      for(let h=0;h<p;++h) if((v^u)&(1<<h)) c*=BigInt(h+1);
      return c;
    }));
    const ker=from.length-rank(a,from.length);
    if(ker) { assert.ok(s<=b-1); if(s===b-1) ++sharp; }
    ++tested;
  }
}
assert.ok(sharp>1);
console.log('Node',process.version,'product Lefschetz blocks:',tested,'attaining exponent b-1:',sharp);

const budget=(d,e)=>6n*e*d**5n;
assert.equal(budget(6n,1n)/64n,729n);
for(let a=1n;a<=12n;++a) for(let e=1n;e<=5n;++e) {
  const points=6n*a**5n*e;
  assert.equal(points*64n,budget(2n*a,2n*e)); // balanced quadric substitution
  for(let d=3n;d<=9n;++d) assert.equal(points*d**6n,budget(a*d,d*e));
}
let coverCases=0;
for(let order=1;order<=12;++order) for(let sheets=1;sheets<=8;++sheets) {
  for(let pairs=0;2*pairs<=sheets;++pairs) {
    const fixed=sheets-2*pairs;
    // Pullback of a node of contact order a over local orbits of lengths 1 and 2.
    const after=fixed*Math.floor(order/2)+pairs*order;
    assert.equal(after,sheets*Math.floor(order/2)+pairs*(order%2));
    ++coverCases;
  }
}
// P² × P²: each ample square is Lefschetz; their positive sum can have a kernel.
const square=(u,v)=>[u*u,2*u*v,v*v];
const sums=[square(4,1),square(1,4),square(1,1)].reduce((a,b)=>a.map((n,i)=>n+b[i]));
assert.deepEqual(sums,[18,18,18]);
assert.deepEqual([sums[1]-sums[0],sums[2]-sums[1]],[0,0]);
console.log('Sextic threshold per unit degree: 729; base-change cases:',coverCases,'mixed-sum coefficients:',sums.join(' '));
