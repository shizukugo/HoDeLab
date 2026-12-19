// node research/experiments/vi-splitting.mjs
// Equal-degree polynomial identities over Z, rank bounds over F101, exact Q(zeta_5) search.
import assert from 'node:assert/strict';
const p=101,inv=new Int32Array(p);inv[1]=1;
for(let i=2;i<p;i++)inv[i]=p-Math.floor(p/i)*inv[p%i]%p;
const mod=x=>((x%p)+p)%p;
// One nibble per exponent, exponents in lexicographic order (first variable varies slowest).
const [y,z,u,v,t,w]=Array.from({length:6},(_,i)=>16**i),base=[u,v,t,w],all=[y,z,...base],vert=[y,z,w];
const at=(x,j)=>Math.floor(x/j)%16;
function mons(vars,r){
 const a=[];
 function visit(i,k,m){if(i===vars.length-1){a.push(m+k*vars[i]);return;}
   for(let j=0;j<=k;j++)visit(i+1,k-j,m+j*vars[i]);}
 visit(0,r,0);return a;
}
// Fraction-free input; row operations use only inverses of nonzero residues.
function elim(rows,n){
 const piv=[];let det=1;
 for(let j=0;j<n&&piv.length<rows.length;j++){
   const i=piv.length;let k=i;while(k<rows.length&&!rows[k][j])k++;if(k===rows.length)continue;
   if(i!==k){[rows[i],rows[k]]=[rows[k],rows[i]];det=-det;}
   const b=rows[i];det=mod(det*b[j]);piv.push(j);
   for(let l=i+1;l<rows.length;l++)if(rows[l][j]){
     const a=rows[l],q=mod(a[j]*inv[b[j]]);
     for(let m=j;m<a.length;m++)a[m]=mod(a[m]-q*b[m]);
   }
 }
 return {piv,det};
}
function functional(xs,conditions,values){
 const n=xs.length,idx=new Map(xs.map((x,i)=>[x,i]));const rows=[];
 function add(terms,b){const r=new Int32Array(n+1);for(const [m,c]of terms){const j=idx.get(m);assert.notEqual(j,undefined);r[j]=mod(r[j]+c);}r[n]=b;rows.push(r);}
 for(const [f,ys] of conditions)for(const b of ys)add(f.map(([x,c])=>[x+b,c]),0);
 for(const [x,v]of values)add([[x,1]],v);
 const {piv}=elim(rows,n);assert.equal(piv.length,n);
 for(let i=n;i<rows.length;i++)assert.equal(rows[i][n],0);
 const ans=new Map();for(let i=n-1;i>=0;i--){let y=rows[i][n];for(let j=i+1;j<n;j++)y-=rows[i][j]*ans.get(xs[j]);ans.set(xs[i],mod(y*inv[rows[i][i]]));}return ans;
}
function rank(name,rows,want){const {piv,det}=elim(rows,rows[0].length);console.log(`${name} F${p} ${rows.length}x${rows[0].length} rank=${piv.length} signed_pivots=${det}`);if(want!==null)assert.equal(piv.length,want);}
const A=[1,2,-3].map(a=>[[2*w,1],[2*y,-3*a],[y+z,3*a*a+7],[2*z,-7*a]]);
const P=[[3*y,1],[y+2*z,-7],[3*z,6],[z+2*w,-1]],Q=[[3*y,162],[2*y+z,-441],[3*z,343],[y+2*w,-63]];
function mul(f,g){const c=new Map();for(const [x,a]of f)for(const [y,b]of g)c.set(x+y,(c.get(x+y)??0)+a*b);return [...c].filter(t=>t[1]).sort((a,b)=>a[0]-b[0]);}
assert.deepEqual(mul(A[0],mul(A[1],A[2])),mul([...mul(P,Q),[6*w,1]],[[0,1]]));
console.log('two splittings: exact over Z');
const surf=mons(base,8), basis=surf.filter(x=>base.every(j=>at(x,j)<5));assert.equal(basis.length,85);
const beta=[0,1,2].map(i=>{
 const G=[[6*u,1],[6*v,1],[6*t,1],[6*w,i===2?2:1],[u+5*w,1],[5*u+w,1]];
 const ders=base.map(q=>[G.filter(([x])=>at(x,q)).map(([x,c])=>[x-q,c*at(x,q)]),mons(base,3)]);
 return functional(surf,ders,basis.map(x=>{const a=mod(1+at(x,u)+5*at(x,v)+25*at(x,t)+125*at(x,w)+625*i);const b=mod(a*a*a);return [x,mod(b*b*b)];}));
});
const xs=mons(vert,12), trunc=xs.filter(x=>at(x,y)+at(x,z)<4);
const rho=[[A[0],mul(A[1],A[2]),2],[A[1],mul(A[0],A[2]),2],[P,Q,3]].map(([f,g,k])=>functional(xs,[[f,mons(vert,12-k)],[g,mons(vert,6+k)]],[...trunc.map(x=>[x,0]),[4*z+8*w,1]]));
const lambda=new Map();for(const x of mons(all,12)){
 const a=at(x,y),b=at(x,z);let c=0;
 if(a+b>=4)for(let i=0;i<3;i++)c+=rho[i].get(a*y+b*z+(12-a-b)*w)*beta[i].get(x-a*y-b*z+(a+b-4)*w);
 lambda.set(x,mod(c));
}
const bs=mons(base,6);rank('surface',beta.flatMap(f=>mons(base,2).map(x=>Int32Array.from(bs,b=>f.get(x+b)))),30);
for(const j of [5,6]){const cols=mons(all,12-j);rank(`joint degree ${j}`,mons(all,j).map(x=>Int32Array.from(cols,b=>lambda.get(x+b))),j===5?246:null);}
// A fifth root is a cyclic shift. Compare modulo 1+T+...+T^4 by constancy.
const zero=a=>a.every(x=>x===a[0]);
const pts=Array.from({length:125},(_,i)=>[Math.floor(i/25),Math.floor(i/5)%5,i%5]);
function cross(a,b,i){const j=(i+1)%3,k=(i+2)%3,c=[0,0,0,0,0];
  c[(a[j]+b[k])%5]++;c[a[j]]--;c[b[k]]--;c[(a[k]+b[j])%5]--;c[a[k]]++;c[b[j]]++;return c;}
function shifts(v,n){for(let i=0;i<5;i++)if(v.every((x,j)=>x-n[(j+i)%5]===v[0]-n[i]))return true;return false;}
const hist={};let signed=0;
for(let i=1;i<125;i++)for(let j=i+1;j<125;j++){
 const [a,b,c]=[0,1,2].map(k=>cross(pts[i],pts[j],k)),D=a.map((x,k)=>x+b[k]+c[k]);if([a,b,c,D].some(zero))continue;
 let count=0;
 for(const [r,s,t]of pts){let k=1;const x=a[(5-r)%5]+b[(5-s)%5]+c[(5-t)%5]-D[0];
   while(k<5&&a[(k+5-r)%5]+b[(k+5-s)%5]+c[(k+5-t)%5]-D[k]===x)k++;
   if(k===5)count++;
 }
 hist[count]=(hist[count]??0)+1;
 if(count>=8){const signs=[a,b,c].map(x=>shifts(x,D)?1:shifts(x,D.map(y=>-y))?-1:0);assert.deepEqual(signs.sort(),[-1,1,1]);signed++;}
}
assert.deepEqual(hist,{3:1416,4:1224,6:480,7:900,9:576});assert.equal(signed,576);console.log('fifth-root incidence histogram',hist,'signed cases',signed);
const reduced=k=>mons(all,k).filter(x=>all.every(i=>at(x,i)<=4));
const hidden=reduced(12).filter(x=>!all.some((q,i)=>all.slice(i+1).some(r=>at(x,q)+at(x,r)===4)));
assert.equal(hidden.length,30);
const col=new Map(reduced(17).map((x,i)=>[x,i]));
rank('invisible multiplication',reduced(5).map(x=>{const a=new Int32Array(col.size);for(const b of hidden)if(col.has(x+b))a[col.get(x+b)]=1;return a;}),246);
