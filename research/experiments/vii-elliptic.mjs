// Exact characteristic-zero test of R_24 --q--> R_26 for VII.20.
// node research/experiments/vii-elliptic.mjs
import assert from 'node:assert/strict';
// Weighted equation y²=z³+A*z+B, A=t^16, B=s^24+s²t^22+t^24.
// A binary form of fixed degree is indexed by the exponent of s, starting at 0.
const partials = [
  [[[23,24n],[1,2n]], []],                   // (B_s,A_s)
  [[[2,22n],[0,24n]], [[0,16n]]],             // (B_t,A_t)
];
function rel(d) {
  const cols=[];
  for (const [pb,pa] of partials) for(let i=0;i<=d-23;i++) {
    const v=Array(2*d-6).fill(0n);
    for(const [j,c] of pb) v[i+j]+=c;
    for(const [j,c] of pa) v[d+1+i+j]+=c;
    cols.push(v);
  }
  return cols;
}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;}
function rank(cols){
  const pivots=[];let count=0;
  for(const v of cols){
    for(let i=0;i<v.length;i++){
      if(!v[i]) continue;
      const w=pivots[i];if(!w){pivots[i]=v;count++;break;}
      const a=v[i], b=w[i];let g=0n;
      for(let j=i;j<v.length;j++){v[j]=b*v[j]-a*w[j];g=gcd(v[j],g);}
      if(g>1n)for(let j=i+1;j<v.length;j++)v[j]/=g;
    }
  }
  return count;
}
function mult(q){
  const cols=rel(26);
  for(const [degree,offset] of [[24,0],[16,27]])for(let i=0;i<=degree;i++){
    const v=Array(46).fill(0n);for(let j=0;j<3;j++)v[offset+i+j]=q[j];cols.push(v);
  }
  return 46-rank(cols);
}
assert.equal(42-rank(rel(24)),38);assert.equal(46-rank(rel(26)),38);
console.log(process.version,'dim R24 = dim R26 = 38');
for(const [name,q,k] of [
  ['(s-t)(s-2t)',[2n,-3n,1n],0],['s(s-t)',[0n,-1n,1n],1],
  ['s², simple ramification',[0n,0n,1n],1],['s*t',[0n,1n,0n],2],
  ['t², multiple ramification',[1n,0n,0n],2],['(s-t)²',[1n,-2n,1n],0],
]){const actual=mult(q);assert.equal(actual,k);console.log(name,'kernel',actual);}
