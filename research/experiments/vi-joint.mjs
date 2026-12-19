// node research/experiments/vi-joint.mjs
// All ranks over F_101. Monomials are encoded by six independent radix-16 digits.
import assert from 'node:assert/strict';
const p=101, mod=a=>(a%p+p)%p;
const inv=new Int32Array(p);inv[1]=1;
for(let i=2;i<p;i++)inv[i]=p-Math.floor(p/i)*inv[p%i]%p;
function power(x,n){let r=1;for(let j=0;j<n;j++)r=r*x%p;return mod(r);}
const [u,v,t,w,y,z]=[1,16,256,4096,65536,1048576], base=[u,v,t,w], all=[...base,y,z];
const exponent=(m,x)=>Math.floor(m/x)%16;
function mons(k,vars=base){
  const out=[];
  function add(m,j,l){if(j===vars.length-1)out.push(m+vars[j]*l);else for(let h=0;h<=l;h++)add(m+h*vars[j],j+1,l-h);}
  add(0,0,k);return out;
}
function reduce(rows,n=rows[0].length){
  const pivots=[];let det=1;
  for(let c=0;c<n&&pivots.length<rows.length;c++){
    const h=pivots.length;let k=h;while(k<rows.length&&!rows[k][c])k++;
    if(k===rows.length)continue;
    if(k!==h){det=-det;[rows[h],rows[k]]=[rows[k],rows[h]];}
    const b=rows[h], f=inv[b[c]];det=mod(det*b[c]);pivots.push(c);
    for(let j=c;j<b.length;j++)b[j]=b[j]*f%p;
    for(let i=0;i<rows.length;i++)if(i!==h&&rows[i][c]){
      const a=rows[i], q=p-a[c];for(let j=c;j<a.length;j++)a[j]=(a[j]+q*b[j])%p;
    }
  }
  return {pivots,det,free:Array.from({length:n},(_,i)=>i).filter(i=>!pivots.includes(i))};
}
function rank(name,rows,want){const n=rows[0].length,r=reduce(rows);assert.equal(r.pivots.length,want,name);if(name)console.log(`${name}: ${rows.length}x${n} rank ${want}`);return r;}
function row(ms,f){return Int32Array.from(ms,m=>mod(f(m)));}
function kernel(name,rows,dim){
  const n=rows[0].length,{free,pivots}=rank(name,rows,n-dim);
  return free.map(c=>{const x=new Int32Array(n);x[c]=1;pivots.forEach((j,i)=>x[j]=mod(-rows[i][c]));return x;});
}
function dot(a,b){let r=0;for(let j=0;j<a.length;j++)r+=a[j]*b[j];return mod(r);}
function evalAt(m,pt){let r=1;for(let i=0;i<4;i++)r=r*power(pt[i],exponent(m,base[i]))%p;return r;}
const deriv=(m,x,pt)=>exponent(m,x)?exponent(m,x)*evalAt(m-x,pt)%p:0;
function sequence(seed){return ()=>{seed=(123*seed+27)%7933;return seed%p;};}
const gen=sequence(1),pts=Array.from({length:14},()=>[gen(),gen(),gen(),1]);
console.log('nodes (w=1)',pts.map(a=>a.slice(0,3).join(',')).join('; '));
const d1=pts.slice(0,10),d2=pts.slice(10);
const B=[[u+w,1],[v+t,1]];
const coeff=(f,m)=>f.get(m)??0;
function mul(f,g){const r=new Map();for(const [i,a] of f)for(const [j,b] of g)r.set(i+j,mod(coeff(r,i+j)+a*b));return r;}
const powers=[new Map([[0,1]])];for(let i=1;i<=4;i++)powers.push(mul(powers[i-1],B));
const B3=powers[3];
const M2=mons(2),M3=mons(3),M5=mons(5),M6=mons(6),M8=mons(8);
for(const a of pts)assert.notEqual(mod(a[0]+a[1]*a[2]),0);
for(const [i,d] of [d1,d2].entries())rank(`quadrics D${i+1}`,d.map(a=>row(M2,m=>evalAt(m,a))),d.length);
const cubics=kernel('cubic evaluations',pts.map(a=>row(M3,m=>evalAt(m,a))),6);
for(const a of pts)rank('',base.map(x=>cubics.map(f=>dot(f,row(M3,m=>deriv(m,x,a))))),3);
function products(basis,f,ms){const idx=new Map(ms.map((m,j)=>[m,j]));return basis.map(m=>{const r=new Int32Array(ms.length);for(const [b,c]of f)r[idx.get(m+b)]=c;return r;});}
rank('cubics times cubics',cubics.flatMap(f=>products(M3,M3.map((m,j)=>[m,f[j]]),M6)),70);
const sys=pts.flatMap((a,i)=>base.map(x=>{
  const r=row([...M6,0],m=>deriv(m,x,a));
  if(i>=10)r[M6.length]=mod(-dot(row(M6,m=>coeff(B3,m)),r));return r;
}));
const g=sequence(2),{free,pivots}=reduce(sys,M6.length);assert.equal(pivots.length,56);console.log('gradient equations rank',pivots.length);
const G0=new Int32Array(M6.length);for(const j of free)G0[j]=g();
pivots.forEach((j,i)=>G0[j]=mod(sys[i][M6.length]-dot(G0,sys[i])));
function functional(ms,rows,values){
  const n=ms.length,idx=new Map(ms.map((m,i)=>[m,i]));
  const aug=rows.map(a=>Int32Array.from([...a,0]));
  for(const [m,c]of values){const b=new Int32Array(n+1);b[idx.get(m)]=1;b[n]=c;aug.push(b);}
  const r=reduce(aug,n);assert.equal(r.pivots.length,n);for(let i=n;i<aug.length;i++)assert.equal(aug[i][n],0);
  return new Map(ms.map((m,i)=>[m,aug[i][n]]));
}
const capped=M8.filter(m=>base.every(x=>exponent(m,x)<5));assert.equal(capped.length,85);
const lam=[0,1,2].map(i=>{
  const f=row(M6,m=>G0[M6.indexOf(m)]+(i===2?coeff(B3,m):0));
  for(const a of i===2?d2:d1)for(const x of base)assert.equal(dot(f,row(M6,m=>deriv(m,x,a))),0);
  const rows=base.flatMap(x=>products(M3,M6.flatMap((m,j)=>exponent(m,x)?[[m-x,mod(f[j]*exponent(m,x))]]:[]),M8));
  return functional(M8,rows,capped.map(m=>[m,power(1+625*i+base.reduce((s,x,j)=>s+5**j*exponent(m,x),0),9)]));
});
rank('surface equations',lam.flatMap(l=>M2.map(m=>row(M6,k=>l.get(k+m)))),30);
// B is replaced by w^2 for the normalized vertical trace only.
const az=[1,2,-3].map(a=>[[2*w,1],[2*y,-3*a],[y+z,3*a*a+7],[2*z,-7*a]]);
const P=[[3*y,1],[y+2*z,-7],[3*z,6],[z+2*w,-1]],Q=[[3*y,162],[2*y+z,-441],[3*z,343],[y+2*w,-63]];
const H=mul(mul(az[0],az[1]),az[2]),pair=mul(P,Q);
for(const m of mons(6,[y,z,w]))assert.equal(coeff(H,m),mod(coeff(pair,m)+(m===6*w?1:0)));
const binary=mons(5,[y,z]);
rank('independent binary quintics',[
  ...[y,z].map(x=>row(binary,m=>exponent(m+x,x)*coeff(H,m+x))),
  ...[y,z].map(x=>row(binary,m=>exponent(m,x)?coeff(H,m-x+2*w):0))],4);
const vert=[y,z,w],V=mons(12,vert),low=V.filter(m=>exponent(m,w)>8);
const trace=[[az[0],mul(az[1],az[2]),2],[az[1],mul(az[0],az[2]),2],[P,Q,3]].map(([f,g,k])=>functional(V,[...products(mons(12-k,vert),new Map(f.map(([m,c])=>[m,mod(c)])),V),...products(mons(6+k,vert),g instanceof Map?g:new Map(g.map(([m,c])=>[m,mod(c)])),V)],[...low.map(m=>[m,0]),[4*z+8*w,1]]));
const lambda=new Map();for(const m of mons(12,all)){
  const j=exponent(m,y),k=exponent(m,z),h=j+k,b=m-j*y-k*z;let s=0;
  if(h>=4&&h%2===0)for(let i=0;i<3;i++){
    const r=trace[i].get(j*y+k*z+(12-h)*w);
    for(const [a,c]of powers[(h-4)/2])s+=c*r*lam[i].get(a+b);
  }
  lambda.set(m,mod(s));
}
const tests=(a,b)=>a.map(x=>row(b,m=>lambda.get(x+m)));
rank('fifth polar',tests(mons(5,all),mons(7,all)),246);
const parity=a=>mons(6,all).filter(m=>(exponent(m,y)+exponent(m,z))%2===a);
for(const i of [0,1])rank(i?'odd':'even',tests(parity(i),parity(i)),177-i);
const velocities=[y,z].flatMap(x=>M5.map(m=>m+x));
const normals=tests(parity(1),velocities);rank('normal equations',normals,88);
function evals(points){return points.flatMap(a=>[y,z].map(x=>row(velocities,m=>exponent(m,x)?evalAt(m-x,a):0)));}
const K=kernel('normal plus ten evaluations',[...normals,...evals(d1)],4);
const evalK=evals(d2).map(r=>K.map(k=>dot(r,k)));
const q=[0,2].map(i=>[1,4,6,4,1].map((b,j)=>mod(b*trace[i].get(j*y+(4-j)*z+8*w))));
console.log('binary quartics',q);assert.deepEqual(q,[[1,23,0,81,17],[1,34,58,12,84]]);
const [q1,q3]=q,der=q1.slice(1).map((b,i)=>mod((i+1)*b));
const sylvester=[q1,der].flatMap(a=>Array.from({length:8-a.length},(_,i)=>Array.from({length:7},(_,j)=>a[a.length-1-j+i]??0)));
rank('Sylvester q1',sylvester,7);
const quad=[[2*v,1],[u+v,17],[2*u,36]],square=mul(quad,quad);
assert.deepEqual(mons(4,[u,v]).map(m=>square.get(m)),q3);
const quadrics=d2.map((_,i)=>{
  const R=base.map((x,j)=>[x,evalK[2*i][j]]),S=base.map((x,j)=>[x,evalK[2*i+1][j]]);
  const rr=mul(R,R),rs=mul(R,S),ss=mul(S,S);
  return M2.map(m=>[m,mod(36*coeff(rr,m)+17*coeff(rs,m)+coeff(ss,m))]);
});
rank('four quadrics times cubics',quadrics.flatMap(a=>products(M3,a,M5)),56);
