// Node 18+, no dependencies. Run: node ix-octad-check.mjs
import assert from 'node:assert/strict';
const range = n => Array.from({length:n}, (_,i)=>i);
const V=range(8), xor=A=>A.reduce((a,b)=>a^b,0);
function* permutations(A) {
  if(!A.length) yield [];
  for(const a of A) for(const b of permutations(A.filter(i=>i!==a))) yield [a,...b];
}
// Physical sheet (j,k) is numbered j+4k. An affine structure is physical->binary.
const sheet=(j,k)=>(j&3)+4*(k&1), onSheets=f=>V.map(a=>f(a&3,a>>2));
const shift=onSheets((j,k)=>sheet(j+1,k)), flip=onSheets((j,k)=>sheet(j,k^(j&1)));
const inf=onSheets((j,k)=>sheet(j+2,k^1));
const label=onSheets((j,k)=>sheet(j^(2*k*(j&1)),k));
const chart=(j,c)=>sheet(j,c*(j>>1)), opp=(j,c)=>sheet(j,1^(c*(j>>1)));
const T=(a,b,c,d)=>V.map(i=>i===a?b:i===b?a:i===c?d:i===d?c:i);
const diag=(c,n)=>[1,2,3].map(j=>T(chart(0,c),chart(j,c),opp(n,c),opp((j+n)&3,c)));
const affine=(L,g)=>{
  const f=V.map(x=>L[g[L.indexOf(x)]]);
  return V.every(x=>V.every(y=>(f[x]^f[y]^f[0])===f[x^y]));
};
function order(gens){
  const list=[V], seen=new Set([V.join('')]);
  for(const x of list) for(const g of gens){
    const v=x.map(i=>g[i]), s=v.join('');
    if(!seen.has(s)){seen.add(s);list.push(v);}
  }
  return list.length;
}
const choices=[...permutations([3,4,5,6,7])].map(p=>[0,1,2,...p]).filter(L=>L.find(i=>i>3)===4);
const compatible=choices.filter(L=>affine(L,shift)&&affine(L,flip));
assert.deepEqual([choices.length,compatible.length,order([shift,flip])],[30,4,16]);
function options(L,c){
  const chart0=range(4).map(j=>chart(j,c)), chart1=range(4).map(j=>opp(j,c));
  const ans=range(4).filter(n=>diag(c,n).every(g=>affine(L,g)));
  const inside=[T(...chart0),T(...chart1),T(chart0[0],chart0[2],chart1[0],chart1[2])];
  if(inside.every(g=>affine(L,g))) ans.push('I');
  return ans.join('');
}
const allowed=compatible.map(L=>[L.join(''),options(L,0),options(L,1)]);
assert.deepEqual(allowed,[['01234567','02I','02I'],['01234765','13I','2'],
  ['01245376','2','13I'],['01247653','0','0']]);
console.log('label / allowed powers of i or internal (r, c):',allowed);
const tet=range(4).map(j=>chart(j,1)), infDelta=V.map(j=>label[inf[j]]^label[j]);
assert.equal(xor(tet.map(j=>label[j])),2);
assert.deepEqual(infDelta,[6,4,6,4,6,4,6,4]);
for(const n of [1,3]){
  const small=[flip,...diag(0,n)];
  assert(small.every(g=>affine(label,g)));
  assert.equal(order(small),1344);
  for(const [b,c,d] of permutations(tet.slice(1))){
    const extra=T(tet[0],b,c,d);
    assert(!affine(label,extra));
    assert.equal(order([...small,extra]),20160);
  }
}
console.log('split set / infinity differences / group orders:',tet.map(j=>label[j]),infDelta,1344,20160);
const pairFlip=(c)=>T(chart(0,c),chart(2,c),opp(0,c),opp(2,c));
const variants=[
  ['v-even',[...diag(1,2),pairFlip(0)]],
  ['u-even',[...diag(0,0),flip]],
  ['diagonal',[...diag(0,2),pairFlip(1)]]
];
const structure=variants.map(([name,gens])=>{
  assert.equal(order(gens),192);
  const labels=choices.filter(L=>gens.every(g=>affine(L,g)));
  return [name,...labels.map(L=>[1+compatible.indexOf(L),xor(tet.map(j=>L[j])),
    new Set(V.map(j=>L[inf[j]]^L[j])).size])];
});
assert.deepEqual(structure,[['v-even',[1,0,1],[2,2,2]],['u-even',[1,0,1],[4,7,2]],
  ['diagonal',[1,0,1],[3,0,1]]]);
console.log('group 192: [label #, split XOR, number of inertia differences]',structure);

// F_101 arithmetic. Polynomial key 32a+b means u^a v^b; supply z by total degree.
const mod=a=>(a%101+101)%101;
const inv=x=>{x=mod(x);assert(x);return range(101).find(j=>j*x%101===1);};
const frac=(a,b)=>mod(a*inv(b));
const put=(A,k,v)=>{const a=mod(v+(A.get(k)||0));if(a)A.set(k,a);else A.delete(k);};
const term=(a=0,b=0,c=1)=>new Map([[a*32+b,mod(c)]]);
function add(...P){const A=new Map();for(const B of P)for(const [k,v] of B)put(A,k,v);return A;}
function mul(...P){let A=term();for(const B of P){let Q=new Map();
  if(typeof B==='number'){for(const [k,v] of A)put(Q,k,v*B);}
  else for(const [j,v] of A)for(const [k,w] of B)put(Q,k+j,v*w);
  A=Q;}return A;}
const sub=(A,B)=>add(A,mul(-1,B));
const pw=(A,k)=>mul(...Array(k).fill(A));
const u=term(1),v=term(0,1),t=mul(frac(1,4),sub(pw(u,2),pw(v,2)));
const lin=r=>sub(t,term(0,0,r));
const ii=10;
function model(x,c){
  const r=x.map(y=>mod(y*y)), A=lin(c), f=mul(...r.map(lin)), F=add(mul(A,pw(v,4)),f);
  const delta=mod((r[0]-r[1])*(r[1]-r[2])*(r[0]-r[2]));
  const numer=r.map((y,j)=>mod(2*ii*x[j]*(y-c)*(r[(j+1)%3]-r[(j+2)%3])));
  const dH=add(...r.map((y,j)=>mul(numer[j],lin(r[(j+1)%3]),lin(r[(j+2)%3]))));
  const X=mul(A,u,v,v), P=mul(A,u,u,v), dY=add(mul(delta,P),mul(u,v,dH));
  const dHval=a=>mod(numer.reduce((s,N,j)=>s+N*(a-r[(j+1)%3])*(a-r[(j+2)%3]),0));
  return {r,A,f,F,delta,dH,X,P,dY,dHval};
}
const x0=[2,3,13], c0=1, base=model(x0,c0);
const {r,A,F,delta,dH,dHval,dY}=base,H=mul(inv(delta),dH),Y=mul(inv(delta),dY);
const hv=a=>frac(dHval(a),delta),fv=a=>mod(r.reduce((s,x)=>s*(a-x),1));
const gv=a=>mod(fv(a)+16*a*a*(a-c0));
assert.deepEqual(r,[4,9,68]);assert.deepEqual(range(101).filter(a=>!gv(a)),[17,24,36]);
assert.deepEqual([hv(c0),fv(c0)],[54,8]);assert.deepEqual(r.map(hv),[19,76,48]);
const Mval=a=>frac(hv(a)**2+4*a*(a-c0)**2,fv(a));
const M=a=>mod(Mval(0)+a*(Mval(1)-Mval(0)));
for(let a=0;a<101;a++)assert.equal(mod(fv(a)*M(a)-hv(a)**2-4*a*(a-c0)**2),0);
const C2=a=>mod(frac(5*(a-c0),16)+frac(3*a*M(a),2));
const b2=a=>frac(3*hv(a),8);
assert.deepEqual(r.map(C2),[82,52,61]);assert.deepEqual(r.map(b2),[45,79,18]);
// Recover the second coefficient from the local chart matching rather than assume it.
for(let j=0;j<3;j++){
  const a=r[j],s=2*x0[j],B=a-c0,h=hv(a),dh=frac(hv(a+1)-hv(a-1),2);
  const q=r.filter(z=>z!==a).reduce((x,y)=>mod(x*(a-y)),1),lambda=frac(-B,q);
  const l=z=>mod(4*a*B+z*s*h), n=z=>mod(B+frac(z*s*h,8*a)), k=z=>frac(-z*s*h,128*a*a);
  const dl=z=>mod(4*(B+a)+z*s*(dh+frac(h,2*a)));
  const p0=frac(n(1)+ii*n(-1),-4*ii*B),p2=frac(k(1)-ii*k(-1)+lambda*(dl(1)-ii*dl(-1)),-4*ii*B);
  assert.equal(mod(l(1)-ii*l(-1)),0);
  assert.equal(b2(a),frac(l(-1)*p0,2*s));
  assert.equal(C2(a),frac(-6*B*p0*p0+l(-1)*p2-3*n(-1)*p0+frac((dl(1)-ii*dl(-1))*l(1),q),2));
}
const Z=add(mul(frac(3,8),u,H),mul(v,v,add(mul(frac(5,16),A),
  mul(frac(3,2),t,add(term(0,0,M(0)),mul(M(1)-M(0),t))))));
const zero=()=>Array(21).fill(0), unit=i=>zero().map((_,j)=>+(i===j));
function accum(a,b,c=1){for(let j=0;j<b.length;j++)a[j]=mod(a[j]+c*b[j]);return a;}
const lincomb=(...terms)=>terms.reduce((a,[c,b])=>accum(a,b,c),zero());
const indices=d=>range(d+1).flatMap(a=>range(d+1-a).map(b=>32*a+b));
function diff(P,d,j){const Q=new Map();for(const [k,v] of P){
  const a=k>>5,b=k&31,exp=[a,b,d-a-b][j];assert(exp>=0);
  if(exp)put(Q,k-[32,1,0][j],v*exp);
}return Q;}
function pivot(rows,width){
  const piv=new Map();
  for(const a of rows){
    let j=0;
    for(;j<width;j++)if(a[j]){
      if(piv.has(j))accum(a,piv.get(j),-a[j]);
      else {const f=inv(a[j]);piv.set(j,a.map(x=>mod(f*x)));break;}
    }
    if(j===width)assert(a.every(x=>x===0));
  }
  return piv;
}
const tabs=[new Map([[0,unit(0)]])];
function R(n,P){const a=zero();for(const [k,v] of P)accum(a,tabs[n].get(k),v);return a;}
for(let n=1;n<=3;n++){
  const keys=indices(6*n),rows=[];
  for(let j=0;j<3;j++){
    const Fj=diff(F,6,j);
    for(const k of indices(6*n-5)){
      const P=new Map([[k,1]]),prod=mul(P,Fj),rhs=R(n-1,diff(P,6*n-5,j));
      rows.push([...keys.map(s=>prod.get(s)||0),...rhs.map(a=>frac(2*a,2*n-1))]);
    }
  }
  const piv=pivot(rows,keys.length),tab=new Map(),free=[];
  for(let k=keys.length-1;k>=0;k--){
    if(!piv.has(k)){
      tab.set(keys[k],unit((n===1?1:20)+free.length));free.push([keys[k]>>5,keys[k]&31]);
    } else {
      const row=piv.get(k),ans=row.slice(keys.length);
      for(let j=k+1;j<keys.length;j++)if(row[j])accum(ans,tab.get(keys[j]),-row[j]);
      tab.set(keys[k],ans);
    }
  }
  assert.equal(free.length,[0,19,1,0][n]);tabs.push(tab);
  if(n===2)assert.deepEqual(free,[[12,0]]);
  if(n===1)console.log('free R1 indices:',free.map(x=>x.join(',')).join(' '));
}
// Evaluate polynomial jets at s=0,...,12 and recover coefficients by interpolation.
const grid=range(13);
const weights=grid.map(a=>{
  let L=[1];for(const b of grid)if(a!==b){
    const D=inv(a-b);L=range(L.length+1).map(k=>mod(D*((L[k-1]||0)-b*(L[k]||0))));
  }return L;
});
const coeff=(B,n)=>lincomb(...grid.map(k=>[weights[k][n],B[k]]));
const choose=[1,frac(-1,2),frac(3,8),frac(-5,16)];
const rows=[];let mixed;
for(let axis=0;axis<4;axis++){
  const jets=grid.map(s=>{
    const x=x0.map((a,j)=>a+(j===axis?2*s:0)),b=model(x,c0+(axis===3?s:0));
    const E=sub(b.F,F);
    const center=lincomb(...range(4).map(n=>[choose[n],R(n,pw(E,n))]));
    const direction=(U,bound)=>lincomb(...range(bound+1).map(n=>[(n+1)*choose[n+1],R(n+1,mul(pw(E,n),U))]));
    const UH=mul(u,b.dH), PQ=mul(b.P,v,UH);
    const special=lincomb([frac(-3,16),R(1,UH)],[frac(3,4),R(2,PQ)],
      [frac(9,32),R(2,mul(E,UH))],[frac(-15,8),R(3,mul(E,PQ))]);
    return [center,direction(b.X,1),direction(b.dY,2),special];
  });
  for(let j=0;j<3;j++)for(let n=0;n<[4,2,3][j];n++)rows.push(coeff(jets.map(a=>a[j]),n));
  if(!axis)mixed=coeff(jets.map(a=>a[3]),1);
}
const rank=A=>pivot(A.map(a=>a.slice()),21).size;
const ker=[lincomb([8,unit(2)],[4,unit(7)],[1,unit(9)]),lincomb([39,unit(3)],[1,unit(10)]),
  lincomb([21,unit(3)],[1,unit(8)],[1,unit(16)])];
const dot=(a,b)=>mod(a.reduce((s,x,j)=>s+x*b[j],0));
assert.equal(rank(rows),18);assert.equal(rank(ker),3);
for(const a of rows)for(const b of ker)assert.equal(dot(a,b),0);
for(const P of [pw(v,3),...range(3).flatMap(j=>[mul(pw(t,j),v),mul(pw(t,j),u,v)])])
  for(const b of ker)assert.equal(dot(R(1,P),b),0);
const last=[lincomb([choose[1],R(1,Z)],[choose[2],R(2,pw(Y,2))]),mixed,
  lincomb([2*choose[2],R(2,mul(Y,Z))],[choose[3],R(3,pw(Y,3))])];
const minor=ker.map(a=>last.map(b=>dot(a,b)));
assert.deepEqual(minor,[[0,0,44],[50,63,0],[65,83,0]]);
assert.equal(rank([...rows,...last]),21);
console.log('period ranks / final matrix:',rank(rows),rank([...rows,...last]),minor);

// The affine variants are linear, so polarizations of second jets suffice.
const shared=[...range(3).map(j=>pw(t,j)),pw(v,4),...range(3).map(j=>mul(pw(t,j),v,v))];
for(const [name,part,N] of [['v-even',mul(u,v,v),2],['u-even',mul(u,u,v),2],['diagonal',mul(u,v),3]]){
  const dirs=shared.concat(range(N).map(j=>mul(pw(t,j),part)));
  const jets=[unit(0),...dirs.map(P=>R(1,P))],first=rank(jets);
  for(let j=0;j<dirs.length;j++)for(let k=0;k<=j;k++)jets.push(R(2,mul(dirs[j],dirs[k])));
  const coordinates=range(21).filter(i=>jets.some(a=>a[i]));
  assert.deepEqual([first,rank(jets),coordinates.length],[dirs.length,13,13]);
  console.log(name,'period ranks',first,rank(jets),'coordinates',coordinates.join(','));
}
