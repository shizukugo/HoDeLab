// Septic fourfolds. Only Jacobian ring and Griffiths reduction matrices, not Betti periods.
// m=5: sum_i (u_i^6 v_i+u_i v_i^6+z_i^7); m=7: Fermat. Exponent fields use 5 bits.
import assert from 'node:assert/strict';
const p=101, inv=new Int32Array(p), mod=x=>(x%p+p)%p;
for(let a=1;a<p;a++){for(let b=1;b<p;b++)if(a*b%p===1)inv[a]=b;assert.equal(inv[a]*a%p,1);}
const w=[1,32,1024,32768,1048576,33554432], digit=(x,i)=>(x>>>(5*i))&31;
const swap=x=>((x&1023)<<10)|((x>>>10)&1023)|(x&0x3ff00000);
function basis(d,m){
  const B=Array.from({length:m},()=>[]),index=new Map();
  function visit(i,a,x,b){
    if(i===6){if(a)return;const block=B[modWeight(b)];index.set(x,block.length);block.push(x);return;}
    for(let j=0;j<=Math.min(a,5);j++)visit(i+1,a-j,x+j*w[i],b+(i<2?j:i<4?-j:0));
  }
  const modWeight=b=>(b%m+m)%m;visit(0,d,0,0);return {B,index};
}
class Span{
  constructor(n){this.n=n;this.rank=0;this.piv=Array(n);}
  row(){return new Int32Array(this.n);}
  add(v){ // deferred reduction: each row receives at most n products of size <p^2.
    for(let i=0;i<this.n;i++){
      const c=mod(v[i]);if(!c)continue;
      const b=this.piv[i];
      if(!b){v.fill(0,0,i);for(let j=i;j<this.n;j++)v[j]=mod(v[j])*inv[c]%p;this.piv[i]=v;this.rank++;return;}
      for(let j=i+1;j<this.n;j++)v[j]-=c*b[j];
    }
  }
}
// In a binary factor, return [normal exponent, normal coefficient, exponent after
// one pole drop, coefficient of divergence mod J] from an exact polynomial identity.
function pair(a,b,x,y,m){
  if(a<=5&&b<=5)return [a*x+b*y,1,0,0];
  if(a<6)return pair(b,a,y,x,m);
  if(m===7||x>=w[4]){
    if(a===6||a>12||b>5)return [0,0,0,0];
    return [0,0,(a-7)*x+b*y,mod((a-6)*inv[7])];
  }
  if(b===0){
    // x^a=x^(a-6)F_y-6x^(a-5)y^5; the first coefficient has zero y-derivative.
    const [i,c,k,h]=pair(a-5,5,x,y,m);return [i,mod(-6*c),k,mod(-6*h)];
  }
  // -35 x^a y^b=x^(a-6)y^b F_y-6x^(a-5)y^(b-1) F_x.
  const [k,c]=pair(a-6,b-1,x,y,m);return [0,0,k,mod((b-6*(a-5))*inv[p-35]*c)];
}
const sum=v=>v.reduce((a,b)=>a+b,0);
function run(m,seed){
  const V=basis(7,m),U=basis(8,m),W=basis(15,m);
  const dims=R=>R.B.map(b=>b.length);
  const plus=V.B[0].filter(x=>x<=swap(x)),minus=U.B[0].filter(x=>x<swap(x));
  const G=plus.map(x=>x===swap(x)?[[x,1]]:[[x,1],[swap(x),1]]);
  let state=seed;const h=W.B[0].map(()=>{state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)%p;});
  const lambda=W.B[0].map((x,i)=>mod(h[i]-h[W.index.get(swap(x))]));
  const tables=[[0,2],[1,3],[4,5]].map(([i,j])=>Array.from({length:32*32},(_,k)=>pair(k&31,k>>>5,w[i],w[j],m)));
  const [T,R,Z]=tables;
  function combine(x,v,c,drop=false){
    const t=T[digit(x,0)+32*digit(x,2)],r=R[digit(x,1)+32*digit(x,3)],z=Z[x>>>20];
    let a,k;
    if(!drop){a=t[1]*r[1]*z[1];k=t[0]+r[0]+z[0];}
    else if(t[3]){a=t[3]*r[1]*z[1];k=t[2]+r[0]+z[0];}
    else if(r[3]){a=t[1]*r[3]*z[1];k=t[0]+r[2]+z[0];}
    else {a=t[1]*r[1]*z[3];k=t[0]+r[0]+z[2];}
    if(a){const j=W.index.get(k);if(j===undefined)throw Error('invalid normal monomial');if(v)v[j]+=a*c%p;else return a*lambda[j]%p;}
    return 0;
  }
  const value=x=>combine(x,null,1);
  const ranks=V.B.map((vs,j)=>{
    const s=new Span(vs.length);
    for(const u of U.B[(m-j)%m]){const v=s.row();vs.forEach((x,i)=>v[i]=value(x+u));s.add(v);}return s.rank;
  });
  // A rectangular right inverse in A, carried by row operations on the transpose.
  const N=minus.length,L=plus.length,sys=new Span(N+L);
  const evalG=(g,u)=>mod(g.reduce((s,[x,c])=>s+c*value(x+u),0));
  G.forEach((g,i)=>{const v=sys.row();minus.forEach((u,j)=>v[j]=evalG(g,u));v[N+i]=1;sys.add(v);});
  for(let i=0;i<N;i++)assert.ok(sys.piv[i],'invariant differential not surjective');
  const expand=v=>G.flatMap((g,i)=>v[N+i]?g.map(([x])=>[x,v[N+i]]):[]);
  const K=sys.piv.slice(N).filter(Boolean).map(expand);
  const span=W.B.map(b=>new Span(b.length));
  const add=(g,two=[])=>U.B.forEach((us,j)=>{
    const s=span[j];
    for(const u of us){if(s.rank===s.n)break;const v=s.row();
      for(const [x,c]of g)combine(x+u,v,c);
      for(const [x,c]of two)combine(x+u,v,c,true);
      if(!j)assert.equal(mod(v.reduce((a,b,i)=>a+b*lambda[i],0)),0,'mark not killed');
      s.add(v);
    }
  });
  for(const g of K)add(g);
  const first=span.map(s=>s.rank);
  console.log(`m=${m} seed=${seed} F${p} V=${dims(V)} U=${dims(U)} W=${dims(W)} A=${L} C=${N} K=${K.length}`);
  console.log(`period blocks=${ranks} total=${sum(ranks)} first=${first} total=${sum(first)}`);
  assert.deepEqual([sum(dims(V)),sum(dims(U)),sum(dims(W))],[756,1161,4332]);
  assert.deepEqual([L,N,K.length,sum(ranks),sum(first)],m===5?[94,92,2,754,2316]:[70,56,14,742,4331]);
  if(m===5){
    assert.equal(K.length,2);
    for(const g of [K[0],K[1],[...K[0],...K[1]]]){
      const sq=new Map();for(const [x,c]of g)for(const [y,b]of g)sq.set(x+y,((sq.get(x+y)??0)+c*b)%p);
      const g2=[...sq.entries()].filter(([,c])=>c!==0);
      // Form the -2H correction to 3 Res(U G²/F^4), solving one test per odd pair.
      const r=sys.row();minus.forEach((u,j)=>r[j]=mod(g2.reduce((s,[x,c])=>s+c*combine(x+u,null,1,true),0)));
      for(let j=0;j<N;j++){
        const c=r[j];if(!c)continue;
        for(let i=j;i<N+L;i++)r[i]=mod(r[i]-c*sys.piv[j][i]);
      }
      add(expand(r),g2);
    }
    const second=span.map(s=>s.rank);console.log(`second=${second} total=${sum(second)}`);
    assert.equal(sum(second),4331);
  }
  const joint=V.B.map((vs,j)=>{const s=new Span(vs.length);for(const u of minus){
    const cols=Array.from({length:W.B[j].length},()=>s.row());
    vs.forEach((x,i)=>{for(const [y,b]of [[u,1],[swap(u),-1]]){
      const c=T[digit(x+y,0)+32*digit(x+y,2)],d=R[digit(x+y,1)+32*digit(x+y,3)],e=Z[(x+y)>>>20];
      if(c[1]*d[1]*e[1])cols[W.index.get(c[0]+d[0]+e[0])][i]+=b*c[1]*d[1]*e[1]%p;
    }});for(const v of cols)if(v.some(c=>c))s.add(v);if(s.rank===s.n)break;
  }return s.rank;});
  console.log(`joint=${joint}`);
  assert.deepEqual(joint,dims(V));
}
for(const m of [5,7])run(m,1);
