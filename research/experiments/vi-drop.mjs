// Independent exact counting for M113/M117, and an audit of M116's string coefficients.
// The alphabet [0,4] models fifth powers. Nothing here tests a Hodge locus numerically.
import assert from 'node:assert/strict';

// Index the monomials once, in increasing lex order within each degree. The threshold
// for membership in the next allowed set is the LAST of all its one-step divisors.
function shadows(n) {
  const layers = Array.from({length: 4*n+1}, () => []);
  for (let word=0; word<5**n; ++word) {
    let degree=0;
    for (let u=word; u>0; u=Math.floor(u/5)) degree += u%5;
    layers[degree].push(word);
  }
  const rank = new Uint32Array(5**n);
  for (const layer of layers) layer.forEach((w,i)=>{ rank[w]=i+1; });
  const step=[];
  for (let d=0; d<4*n; ++d) {
    const a=new Uint32Array(layers[d].length+1);
    let last=0;
    for (const w of layers[d+1]) {
      let threshold=0;
      for(let b=1; b<=w; b*=5)
        if (Math.floor(w/b)%5) threshold=Math.max(threshold,rank[w-b]);
      assert.ok(threshold>0 && threshold>=last);
      last=threshold;
      ++a[threshold];
    }
    for(let i=1;i<a.length;++i) a[i]+=a[i-1];
    step.push(a);
  }
  return (i,j,t)=>{
    assert.ok(i>=j && i<=4*n && t>=0 && t<=layers[j].length);
    for (;j<i;++j) t=step[j][t];
    return t;
  };
}
const G=shadows(6), cut=shadows(5);
function least(i,j,t) {
  let h=0;
  while (G(i,j,h)<t) ++h;
  return h;
}
const range=(i,j)=>Array.from({length:j+1-i},(_,k)=>i+k);
console.log('Node', process.version);
const floors=[8,10,14].map(t=>least(t,4,1));
assert.deepEqual(floors,[5,12,31]);
const h2min=least(12,2,1), h5min=least(10,7,21);
assert.equal(h2min,6);
assert.equal(h5min,50);
const h6min=range(h2min,20).map(z=>least(10,6,z));
const qmin=range(h2min,20).map(z=>20-z+Math.max(12,31-z));
const cmin=Math.min(...h6min.map((h,i)=>h+qmin[i]));
assert.equal(cmin,56);
console.log('M113: fourth ranks',floors.join(' '),'second minimum',h2min,'fifth minimum at full second',h5min);
console.log('sixth minima:',h6min.join(' '),'combined minimum at nonzero quadratic kernel',cmin);
assert.ok(range(1,28).every(t=>cut(7,6,t)<t));
const cap=85;
const gamma=range(9,24).map(i=>G(i,6,cap));
const ceiling=r=>Math.max(...range(least(r,6,1),cap).map(t=>G(r-5,r-6,t)+G(7,6,cap-t)));
const cut14=ceiling(14), cut15=ceiling(15);
assert.deepEqual([least(14,6,1),cut14,least(15,6,1),cut15],[52,80,62,71]);
const costs=[[cut15,24],[cut14,14],[cap-1,13]].map(([h,end])=>cap-1+G(8,7,h)+gamma.slice(0,end-8).reduce((a,b)=>a+b,0));
assert.deepEqual(costs,[446,455,447]);
console.log('M117: capped tail 9..24',gamma.join(' '));
console.log('fifth ceilings at 14,15:',cut14,cut15,'costs',costs.join(' '),'required <456');
// Return a_j multiplied by (1+s)^2 (r+1) (-s)^(r+1).
function scaled(s,r,j) {
  const q=-BigInt(s), t=BigInt(r+1), i=BigInt(j);
  return (t-q**i*(t-i))*q**t-i*q**i;
}
let checks=0;
for(const s of [3,4,5,11,101]) for(let r=0;r<=75;++r) {
  const a=range(0,r+1).map(j=>scaled(s,r,j));
  assert.equal(a[0],0n); assert.equal(a[r+1],0n);
  const den=BigInt(1+s)**2n*BigInt(r+1)*BigInt(-s)**BigInt(r+1);
  for (let j=0;j<r;++j) {
    assert.notEqual(a[j+1],0n);
    assert.equal(a[j+2]+BigInt(2*s)*a[j+1]+BigInt(s*s)*a[j],den);
    ++checks;
  }
}
assert.equal(scaled(2,2,2),0n);
console.log('M116: string equalities and nonzero interior checks',checks,'zero at s=r=j=2 verified');
