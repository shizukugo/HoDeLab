// Genus-five adjunction, integral multiplicities, and the multiplicity-four trace test.
import assert from 'node:assert/strict';
function* partitions(n, upper = n) {
  if (!n) { yield []; return; }
  for (let j = Math.min(n, upper); j > 0; --j)
    for (const rest of partitions(n-j, j)) yield [j, ...rest];
}
const all = [...partitions(8)], profiles = [];
for (let k = 1; 2*k*k <= 64; ++k)
  for (const m of all)
    if (m.reduce((s,x)=>s+x*x,0) === 2*k*k) profiles.push([k,m]);
assert.equal(all.length,22);
assert.deepEqual(profiles, [[2,[1,1,1,1,1,1,1,1]],[3,[3,2,2,1]],[4,[4,4]],[5,[7,1]]]);
console.log('partitions',all.length,JSON.stringify(profiles));
// P(t)=(1-t)^2(1-c*t^4+t^8)=t^5(X-2)(X^4-4X^2+2-c), X=t+t^-1.
for (let c=-2;c<=2;c++) {
  const p=[2*c-4,2-c,8,-4,-2,1];
  const count=[];
  for(let x=-2;x<=2;x++) {
    let f=p.slice(),m=0;
    while(f.length>1) {
      const q=f.slice(1);
      for (let i=q.length-2;i>=0;--i) q[i]+=x*q[i+1];
      if(f[0]+x*q[0]) break;
      f=q;m++;
    }
    if (m) count.push([x,m]);
    assert(m<3);
  }
  console.log('c',c,'rational traces: [value,multiplicity]',JSON.stringify(count));
}
// order of 2 modulo 11: degree of a nontrivial mod-two constituent.
let k=1,r=2;while(r!==1){r=(2*r)%11;k++;}assert.equal(k,10);console.log('ord_11(2)',k);
