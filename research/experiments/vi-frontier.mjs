// Exact integer calculations. The binary ranks certify integer minors, not arithmetic Hodge classes.
import assert from 'node:assert/strict';
const B = k => k < 0 ? 0 : (k+1)*(k+2)/2;
{
  const a=128, h=6*a+10;
  assert.deepEqual([B(a),B(a)-h,B(a-7)], [8385,7607,7503]);
  const margins=[];
  for (let l=0;l<=6;l++) {
    const n=B(l), surplus=l===0 ? 0 : l*(l+1)/2*((l+2)*(2*a+3)-h);
    assert.equal(n*B(a+l)-(n-l-1)*h-n*B(a-l),surplus);
    assert.ok(surplus >= -(l===1));
    for(let t=0;t<=h;t++) assert.ok(B(a-l)-B(a-l-t)>=(l+1)*t);
    if(l) margins.push(n*(B(a)-h)-((n-1)*B(a-l)+n*n-1));
  }
  assert.deepEqual(margins,[6301,4967,3962,3631,4307,6311]);
  console.log('P257 incidence margins:',margins.join(','),'block 1:',3*B(127),'->',3*B(129)-h);
}
{
  let fac=1n, scaled=0n;
  for(let d=1n;d<=30n;d++){
    scaled=d*scaled+fac; fac*=d;
    if(d>=6n && d%2n===0n){
      const raw=d*scaled, intrinsic=raw-(d+1n)*fac;
      assert.equal(intrinsic,Array.from({length:Number(d)},(_,i)=>(d-BigInt(i+1))*(fac/BigInt(i+1))).reduce((s,v)=>s+v,0n)-fac);
      for(let b=2n;2n*b<=d;b++) assert.equal(intrinsic%b,0n);
      if(d===6n){assert.equal(intrinsic,5544n);console.log('M48 sextic twists (raw,intrinsic,weight 2,weight 3):',String(raw),String(intrinsic),String(intrinsic/2n),String(intrinsic/3n));}
    }
  }
}
// Sign (2,4) in the Fermat ring. Base 9 avoids carries even for products that vanish.
function blocks(degree) {
  const out=[[],[]];
  function visit(i,k,m,s){
    if(i===6){ if(!k) out[s].push(m); return; }
    for(let j=0;j<=Math.min(4,k);j++) visit(i+1,k-j,m*9+j,s^(i<2 ? j&1 : 0));
  }
  visit(0,degree,0,0);return out;
}
const V=blocks(6), W=blocks(12), degree=arr=>arr.map(block=>block.length);
assert.deepEqual(degree(V),[226,200]); assert.deepEqual(degree(W),[903,848]);
const lookup=W.map(xs=>{const v=new Int32Array(9**6).fill(-1);xs.forEach((x,i)=>{v[x]=i;});return v;});
class Span{
  constructor(k){this.rows=Array(k);this.k=k;this.rank=0;}
  row(){return new Uint32Array((this.k+31)>>>5);}
  add(x){for(let j=0;j<x.length;j++){while(x[j]){const k=32*j+31-Math.clz32(x[j]&-x[j]);const y=this.rows[k];if(!y){this.rows[k]=x;this.rank++;return;}for(let m=j;m<x.length;m++)x[m]^=y[m];}}}
  kernel(){const out=[];for(let j=0;j<this.k;j++){if(this.rows[j])continue;const a=[j];for(let k=j-1;k>=0;k--){const r=this.rows[k];if(!r)continue;let p=0;for(const i of a)p^=(r[i>>>5]>>>(i&31))&1;if(p)a.push(k);}out.push(a);}return out;}
}
function certificate(seed){
  let v=seed;const c=W[1].map(()=>{v^=v<<13;v^=v>>>17;v^=v<<5;return v>>>31;});
  const V0=V[0], M=new Span(V0.length);
  for(const y of V[1]){const r=M.row();for(let i=0;i<V0.length;i++)if(c[lookup[1][V0[i]+y]])r[i>>>5]^=1<<(i&31);M.add(r);}
  const K=M.kernel().map(v=>v.map(k=>V0[k]));
  const ranks=V.map((block,s)=>{const span=new Span(W[s].length);for(const g of K)for(const v of block){const r=span.row();for(const m of g){const j=lookup[s][v+m];if(j!==-1)r[j>>>5]^=1<<(j&31);}span.add(r);}return span.rank;});
  console.log(`sign(2,4) seed=${seed} ones=${c.reduce((x,y)=>x+y,0)} middle rank=${M.rank}, kernel=${K.length}, product ranks=${ranks}`);
  return M.rank===200 && K.length===26 && ranks[0]===903 && ranks[1]===847;
}
assert.ok(certificate(1),'the reported integer-minor witness is not certified');
