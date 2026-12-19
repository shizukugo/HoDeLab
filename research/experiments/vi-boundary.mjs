// Exact finite diagnostics for M128--130. The finite-field calculation is
// only a nonzero integer minor certificate, not a rational Betti assertion.
import assert from 'node:assert/strict';

const p=1009;
function mod(x) {const v=x%p; return v<0?v+p:v;}
function pow(x,n) {let y=1;for(;n;n>>=1,x=x*x%p) if(n&1)y=y*x%p;return y;}
function determinant(rows) {
  let d=1;
  for(let i=0;i<rows.length;i++) {
    let k=i;while(k<rows.length&&!rows[k][i]) ++k;
    if(k===rows.length) return 0;
    if(k!==i) {[rows[k],rows[i]]=[rows[i],rows[k]];d=mod(-d);}
    const a=rows[i], t=pow(a[i],p-2);d=d*a[i]%p;
    for(let j=i+1;j<rows.length;j++) {
      const b=rows[j],c=mod(-b[i]*t);if(!c) continue;
      for(let h=i+1;h<rows.length;h++) b[h]=(b[h]+c*a[h])%p;
    }
  }
  return d;
}
function monomials(k) {
  const m=[],a=new Array(6).fill(0);
  function visit(i,left) {
    if(i===6) {if(!left)m.push(a.slice());return;}
    for(let x=Math.max(0,left-4*(5-i));x<=Math.min(4,left);x++) {a[i]=x;visit(i+1,left-x);}
  }
  visit(0,k);return m;
}
const r6=monomials(6),r18=monomials(18),fact=[1];
for(let i=1;i<=12;i++) fact.push(i*fact.at(-1));
assert.equal(r6.length,426);assert.equal(r18.length,426);
const mat=r18.map(b=>Int32Array.from(r6,a=>{
  let den=1;for(let i=0;i<6;i++) {const q=b[i]-a[i];if(q<0)return 0;den*=fact[q];}
  return fact[12]/den%p;
}));
const det=determinant(mat);assert.notEqual(det,0);
const mid=monomials(12);assert.ok(mid.every(a=>a.reduce((s,i)=>s+5-i,0)===18));
console.log('Fermat multiplication: dimensions',r6.length,r18.length,'det mod',p,'=',det,'middle characters:',mid.length);

// Projective-bundle relation with actual integer roots, including repeated
// zero roots. Low-index coefficient obstruction is checked in the free basis.
let bundles=0;
for(let r=2;r<=12;r++) for(let j=2;j<=r;j++) {
  let coeff=[1n];
  for(let a=0;a<r;a++) {const root=a<j?BigInt(a+2):0n;
    const next=new Array(coeff.length+1).fill(0n);
    for(const [i,c] of coeff.entries()) {next[i]-=root*c;next[i+1]+=c;}
    coeff=next;
  }
  const q=r-j+1;
  const gamma=Array.from({length:j},(_,i)=>BigInt(i+2)).reduce((a,b)=>a*b,1n);
  assert.equal(coeff[q-1],(j%2?-1n:1n)*gamma);
  assert.ok(coeff.slice(0,q-1).every(c=>c===0n));
  ++bundles;
}
console.log('Free projective-bundle coefficients with higher roots zero:',bundles);

// Direct arithmetic in Z[a,b]/(a^3,b^4) for the nontrivial mixed-degree
// surface in P^2 x P^3. The ambient term beta=ab-a^2 is NOT a multiple of H².
const A=[[1,0,1]],B=[[0,1,1]],H=[...A,...B],beta=[[1,1,1],[2,0,-1]];
function mul(x,y) {const r=[];for(const [i,j,c] of x)for(const [k,l,d] of y)if(i+k<=2&&j+l<=3)r.push([i+k,j+l,c*d]);return r;}
function int(...xs) {return xs.reduce(mul,[[0,0,1]]).reduce((s,[i,j,v])=>s+(i===2&&j===3?v:0),0);}
const S=mul(A,mul(B,B)),n=[...A,...B,...B],c2=[...mul(A,B),...mul(A,B),...mul(B,B)];
const V=int(H,H,H,H,H),aa=int(S,H,H),bb=int(S,H,n),cc=int(S,c2),ww=int(S,beta),rr=int(S,n,n)-cc;
assert.deepEqual([V,aa,bb,cc,ww,rr],[10,2,3,2,1,2]);assert.equal(aa-bb+cc-ww,0);
assert.equal(V-10*aa+5*bb-rr,3);
assert.deepEqual([int(mul(H,beta),A,B),int(mul(H,beta),A,A),int(mul(H,beta),B,B)], [int(S,A,B),int(S,A,A),int(S,B,B)]);
console.log('Mixed blowup cubic [A,-B,C,-W]:',[aa,-bb,cc,-ww].join(' '),'positive boundary volume:',V-10*aa+5*bb-rr);
