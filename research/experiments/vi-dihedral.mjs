// Exact echelon certificates for a rotation-invariant, swap-odd period functional.
// Coefficients in F_1009. Rotation weights are integer labels, not field eigenvalues.
import assert from 'node:assert/strict';
const p=1009, inv=new Int32Array(p);
inv[1]=1;for(let a=2;a<p;a++)inv[a]=p-(Math.floor(p/a)*inv[p%a])%p;
for(let a=1;a<p;a++)assert.equal(a*inv[a]%p,1);
const w=Array.from({length:6},(_,i)=>16**i); // exponents never exceed twelve
const digit=(x,i)=>x>>>(4*i)&15;
const swap=x=>(x&0xff0000)|((x&255)<<8)|((x>>>8)&255);
function monomials(d){
  const out=[];
  function visit(x,i,d){if(i===5){out.push(x+d*w[i]);return;}
    for(let j=0;j<=d;j++)visit(x+j*w[i],i+1,d-j);}
  visit(0,0,d);return out;
}
class Span{
  constructor(n){this.n=n;this.rank=0;this.piv=Array(n);}
  row(){return new Int32Array(this.n);}
  add(x){
    for(let j=0;j<this.n;j++){
      const t=x[j];if(!t)continue;
      const r=this.piv[j];if(r){for(let k=j;k<this.n;k++)x[k]=(x[k]+(p-t)*r[k])%p;continue;}
      for(let k=j;k<this.n;k++)x[k]=x[k]*inv[t]%p;
      this.piv[j]=x;this.rank++;return;
    }
  }
  kernel(){
    const out=[];
    for(let j=0;j<this.n;j++)if(!this.piv[j]){
      const v=this.row();v[j]=1;
      for(let i=j-1;i>=0;i--){const r=this.piv[i];if(!r)continue;
        let s=0;for(let k=i+1;k<=j;k++)s+=r[k]*v[k];v[i]=(p-s%p)%p;}
      out.push(v);
    }
    return out;
  }
}
function certificate(m,seed){
  const weight=x=>(digit(x,0)+digit(x,1)-digit(x,2)-digit(x,3)+12*m)%m;
  const F=[]; // sum over the two matched triples (u_i, v_i, z_i)
  for(let i=0;i<2;i++){
    const u=w[i],v=w[i+2],z=w[i+4];
    F.push(6*z);
    if(m===4)F.push(5*u+v,5*v+u);
    if(m===5)F.push(5*u+z,5*v+z,3*u+3*v);
    if(m===6)F.push(6*u,6*v);
  }
  assert.ok(F.every(x=>!weight(x)&&F.includes(swap(x))));
  const partial=w.map((t,i)=>F.filter(x=>digit(x,i)).map(x=>[x-t,digit(x,i)]));
  function ring(d){
    const mons=monomials(d), index=new Map(), parts=Array.from({length:m},()=>[]);
    for(const x of mons){const block=parts[weight(x)];index.set(x,block.length);block.push(x);}
    const spans=parts.map(xs=>new Span(xs.length));
    for(const a of monomials(d-5))for(const g of partial){
      const s=spans[weight(a+g[0][0])],r=s.row();for(const [b,c]of g)r[index.get(a+b)]=c;s.add(r);
    }
    // Normal forms in the quotient; rows cached as sparse [basis index, coefficient] lists.
    const rf=new Map();
    const basis=parts.map((xs,j)=>{
      const rows=spans[j].piv,free=xs.filter((x,i)=>!rows[i]);
      let q=free.length;
      for(let i=xs.length-1;i>=0;i--){const r=rows[i];
        if(!r){rf.set(xs[i],[[--q,1]]);continue;}
        const z=new Int32Array(free.length);
        for(let k=i+1;k<xs.length;k++)if(r[k])for(const [l,c]of rf.get(xs[k]))z[l]=(z[l]+(p-r[k])*c)%p;
        const out=[];for(let k=0;k<z.length;k++)if(z[k])out.push([k,z[k]]);rf.set(xs[i],out);
      }
      assert.equal(q,0);return free;
    });
    return {rf,basis,parts};
  }
  const V=ring(6),W=ring(12),dims=R=>R.basis.map(x=>x.length),sum=v=>v.reduce((a,b)=>a+b,0);
  assert.equal(sum(dims(V)),426);assert.equal(sum(dims(W)),1751);
  // Dimensions by the swap idempotents on the weight-zero pieces.
  function split(R){const s=new Span(R.basis[0].length);
    R.basis[0].forEach((x,i)=>{const v=s.row();v[i]=p-1;for(const [j,c] of R.rf.get(swap(x)))v[j]=(v[j]+c)%p;s.add(v);});
    return [s.n-s.rank,s.rank];}
  let state=seed;const vals=W.basis[0].map(()=>{state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)%p;});
  function eval0(x){let s=0;for(const [j,c] of W.rf.get(x))s+=vals[j]*c;return s%p;}
  const lambda=new Map(W.parts[0].map(x=>[x,(eval0(x)+p-eval0(swap(x)))%p]));
  const blocks=V.basis.map((xs,j)=>{const M=new Span(xs.length);
    for(const y of V.basis[(m-j)%m]){const r=M.row();for(let i=0;i<xs.length;i++)r[i]=lambda.get(xs[i]+y);M.add(r);}
    return M;});
  const ranks=blocks.map(a=>a.rank),K=blocks[0].kernel();
  const fixed=K.every(v=>{const r=v.slice();V.basis[0].forEach((x,i)=>{for(const [j,c]of V.rf.get(swap(x)))r[j]=(r[j]+(p-v[i])*c)%p;});return r.every(a=>!a);});
  const products=V.basis.map((xs,j)=>{
    const s=new Span(W.basis[j].length);
    for(const g of K)for(const v of xs){if(s.n===s.rank)break;const r=s.row();
      for(let k=0;k<g.length;k++)if(g[k])for(const [l,c]of W.rf.get(V.basis[0][k]+v))r[l]=(r[l]+g[k]*c)%p;
      s.add(r);
    }
    return s.rank;
  });
  // The products v*(u-tau u) vanish for all u of weight zero iff v kills V^chi.
  // Accumulate the rows in v, with the quotient W-basis as output coordinates.
  const joint=V.basis.map((xs,j)=>{
    const s=new Span(xs.length),rows=Array.from({length:W.basis[j].length},()=>s.row());
    for(const u of V.basis[0]){
      if(u===swap(u))continue;
      for(const r of rows)r.fill(0);
      for(let i=0;i<xs.length;i++){
        for(const [l,c]of W.rf.get(xs[i]+u))rows[l][i]=c;
        for(const [l,c]of W.rf.get(xs[i]+swap(u)))rows[l][i]=(rows[l][i]+p-c)%p;
      }
      for(const r of rows)if(r.some(a=>a))s.add(r.slice());
      if(s.rank===s.n)break;
    }
    return s.rank;
  });
  console.log(`m=${m} seed=${seed} F${p} V=${dims(V)} V0(+,-)=${split(V)} W=${dims(W)} W0(+,-)=${split(W)}`);
  console.log(`period blocks=${ranks} total=${sum(ranks)} fixed K=${fixed?K.length:'no'} K*V=${products} total=${sum(products)} joint=${joint}`);
  assert.equal(sum(ranks),m===6?398:400);
  assert.equal(K.length,26);assert.ok(fixed);
  assert.equal(sum(products),1750);
  assert.deepEqual(joint,dims(V));
}
for(const m of [4,5,6])certificate(m,1);
