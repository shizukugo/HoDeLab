// Exact inequalities from V5.28–33; algebro-geometric facts are not simulated.
import assert from 'node:assert/strict';
function choose(n,k) {
  if(k<0||n<k)return 0n;
  let r=1n;
  for(let i=1;i<=k;++i) r=r*BigInt(n+1-i)/BigInt(i);
  return r;
}
function threshold(m,d,t,a) {
  const n=2*m+1, b=d-a, D=i=>choose(n+i,n), N=Math.floor(((m+2)*d-2*m-2)/b);
  const B=choose(a+2*m-t+2,2*m-t+2);
  let sum=0n;
  for(let j=1;j<=N;++j) {
    const r=m*d-2*m-2+j*b;
    assert(r>=d&&r<=2*(m+1)*(d-2));
    sum+=choose(j+t-1,t-1)*D(r);
  }
  // Sum of rational upper bounds for the mixed equations without lex comparison.
  const c=(B*D(d)-1n)/sum;
  assert(c*sum<B*D(d)&&(c+1n)*sum>=B*D(d));
  if(a===Math.floor(d/2)) {
    const multiplier=BigInt(2*m+2)**BigInt(n)*(choose(2*m+4+t,t)-1n);
    assert(sum<=multiplier*D(d));
    assert(c>=(B-1n)/multiplier);
    if(t===1) assert(c>=(D(d)-1n)/(BigInt(2*m+4)*BigInt(4*m+4)**BigInt(n)));
  }
  return c;
}
console.log('projective bounds: m,d,t,half-degree c,best a tested,best c (rational upper costs)');
for(const [m,d] of [[2,6],[2,60],[2,120],[2,300],[2,1000],[3,301],[3,1000],[4,1000]]) {
  for(const t of new Set([1,m-1,m])) {
    const half=threshold(m,d,t,Math.floor(d/2));
    let best=half, a=Math.floor(d/2);
    // Test only the declared grid; no monotonicity/optimality assumption.
    for(let p=1;p<20;p++) {
      const b=Math.floor(p*d/20);
      if(!b||b>=d)continue;
      const possible=threshold(m,d,t,b);
      if(possible>best){best=possible;a=b;}
    }
    console.log([m,d,t,half,a,best].join(' '));
  }
}
assert.equal(8n*12n**5n,1990656n);
