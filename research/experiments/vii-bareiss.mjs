// Independent RankRefVII calculation, original four cells with executable assertions.
// node research/experiments/vii-bareiss.mjs
import assert from 'node:assert/strict';
const print=console.log;
print(process.version);
const triples=Array.from({length:125},(_,i)=>[Math.floor(i/25),Math.floor(i/5)%5,i%5]);
const deg=a=>a.reduce((x,y)=>x+y,0);
const T=Array.from({length:13},(_,i)=>triples.filter(x=>deg(x)===i));
const size=T.map(x=>x.length);
const h=Array.from({length:5},(_,q)=>Array.from({length:6},(_,k)=>size.reduce((s,n,i)=>s+(((i+3)%6===k?1:0)*n*(size[6*q-i]??0)),0)));
print({ternary:size, tangent:size.slice(0,7).map((x,i)=>x*size[6-i]),h,total:h.map(s=>deg(s)), packets:h[0].map((_,i)=>h.reduce((s,x)=>s+x[i],0))});

const prime=1009n;
const modp=x=>((x%prime)+prime)%prime;
const vecsum=(u,v)=>u.map((x,i)=>x+v[i]);
const six=T[6];
const mi=new Map(six.map((u,i)=>[u.join(','),i]));
const compl=u=>u.map(x=>4-x);
const socdual=six.map(u=>mi.get(compl(u).join(',')));
const Q=(a,b)=>modp(a.reduce((v,x,j)=>v+x*b[socdual[j]],0n));
const units=Array.from({length:1009},(_,i)=>BigInt(i));
const recip=x=>units.find(z=>modp(x*z)===1n);
let nxt=53n, norms=[], draws=0;
const nextv=()=>{nxt=nxt*16807n%2147483647n;return modp(nxt)};
const std=six.map((_,j)=>six.map((_,i)=>j===i?1n:0n));
let cols=std; while(norms.length<32){const v=six.map(nextv),s=Q(v,v); draws++; if(s===0n)continue;norms.push(s);const t=recip(s);cols=cols.map(u=>{const a=2n*Q(u,v)*t; return u.map((x,j)=>modp(x-a*v[j]))})};
const orth=cols.every((u,i)=>cols.every((v,j)=>Q(u,v)===Q(std[i],std[j])));
const detB=matrix=>{const n=matrix.length,M=matrix.map(row=>row.slice());let denom=1n,sign=1n;for(let k=0;k<n-1;k++){if(!M[k][k]){const j=M.findIndex((r,j)=>j>k&&r[k]!==0n); if(j<0)return 0n; [M[k],M[j]]=[M[j],M[k]]; sign=-sign} const d=M[k][k];for(let i=k+1;i<n;i++){for(let j=k+1;j<n;j++){M[i][j]=(M[i][j]*d-M[i][k]*M[k][j])/denom}} denom=d}return modp(sign*M[n-1][n-1])};
const basis=d=>T[d].flatMap(a=>T[6-d].map(b=>[a,b]));
const mm=(d)=>{const src=basis(d), tar=basis(6-d);
const m=src.map(([a,b])=>tar.map(([c,e])=>cols[mi.get(vecsum(a,c).join(','))]?.[mi.get(compl(vecsum(b,e)).join(','))]??0n)); return {d,n:m.length,det:detB(m),symmetric:d===3?m.every((r,i)=>r.every((x,j)=>m[j][i]===x)):null}};
const detD=detB(cols), blocks=[1,2,3].map(mm);
print({orth,draws,norms,detD,blocks});

const cyclic=[[4,2,0],[0,4,2],[2,0,4]];
const catal=v=>{const column=cols[mi.get(v.join(','))];const M=T[3].map(a=>T[3].map(b=>column[mi.get(compl(vecsum(a,b)).join(','))]??0n));return {v,col:mi.get(v.join(',')),norm:Q(column,column),R3det:detB(M)}};
const catalecticants=cyclic.map(catal);print(catalecticants);

const invcols=socdual.map(i=>socdual.map(j=>cols[j][i]));
print(cyclic.map(v=>{const column=invcols[mi.get(v.join(','))];return {v,inverseDet:detB(T[3].map(a=>T[3].map(b=>column[mi.get(compl(vecsum(a,b)).join(','))]??0n)))}}));
assert.ok(orth);
assert.equal(draws,33);
assert.equal(detD,1n);
assert.deepEqual(blocks.map(b=>[b.n,b.det]),[[54,244n],[90,976n],[100,372n]]);
assert.deepEqual(catalecticants.map(c=>c.R3det),[846n,952n,617n]);
