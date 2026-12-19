// Finite linear-algebra witness for VII.8. No period or rationality claim.
// node research/experiments/vii-hecke.mjs
import assert from 'node:assert/strict';
const p=1009, mod=x=>((x%p)+p)%p;
function inv(a){let b=1;for(let e=p-2;e>0;e>>=1){if(e&1)b=mod(b*a);a=mod(a*a)}return b}
let seed=53;function rnd(){seed=seed*16807%2147483647;return seed%p}
const R=d=>[0,1,2,3,4].flatMap(x=>[0,1,2,3,4].filter(y=>0<=d-x-y&&d-x-y<=4).map(y=>x*100+y*10+d-x-y));
function det(M){let a=M.map(row=>row.slice()),z=1;for(let i=0;i<a.length;i++){
 let b=i;while(b<a.length&&!a[b][i])b++;if(b===a.length)return 0;
 if(b!==i){[a[b],a[i]]=[a[i],a[b]];z=-z}
 z=mod(z*a[i][i]);const u=inv(a[i][i]);
 for(let j=i+1;j<a.length;j++){const f=mod(u*a[j][i]);for(let k=i;k<a.length;k++)a[j][k]=mod(a[j][k]-f*a[i][k])}
}return z}
const B=R(6),n=B.length, I=B.map((_,i)=>B.map((_,j)=>Number(i===j)));
// Ordered product of 32 reflections for the socle form J, avoiding denominators 0.
let A=I;for(let k=0;k<32;){const v=B.map(rnd),u=v.slice().reverse();const c=mod(v.reduce((s,x,i)=>s+x*u[i],0));if(!c)continue;
 const w=B.map((_,j)=>mod(2*inv(c)*mod(u.reduce((s,x,i)=>s+x*A[i][j],0))));
 A=A.map((row,i)=>row.map((x,j)=>mod(x-v[i]*w[j])));k++}
assert.equal(n,19);assert.equal(det(A),1);
for(let i=0;i<n;i++)for(let j=0;j<n;j++)assert.equal(mod(B.reduce((s,_,l)=>s+A[l][i]*A[n-1-l][j],0)),Number(i+j===n-1));
const idx=new Map(B.map((x,i)=>[x,i]));
console.log(process.version,'p',p,'det A',det(A));
for(const d of [1,2,3]){
 const pairs=i=>R(i).flatMap(x=>R(6-i).map(y=>[x,y]));
 const M=pairs(d).map(([x,y])=>pairs(6-d).map(([u,v])=>{
  const i=idx.get(x+u),j=idx.get(y+v);return i===undefined||j===undefined?0:A[n-1-j][i]}));
 const D=det(M);console.log('split',d,6-d,'size',M.length,'det',D);assert.notEqual(D,0);
}
