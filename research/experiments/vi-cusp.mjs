// node research/experiments/vi-cusp.mjs
// Fermat decic surface. Weight k uses exponents in [0,8]^4 of total k.
import assert from 'node:assert/strict';
const p = 10009;
const mod = x => ((x % p) + p) % p;
const inv = new Int32Array(p); inv[1] = 1;
for (let i=2;i<p;i++) inv[i] = p-Math.floor(p/i)*inv[p%i]%p;
const vectors = Array.from({length:33},()=>[]);
for(let a=0;a<=8;a++)for(let b=0;b<=8;b++)for(let c=0;c<=8;c++)for(let d=0;d<=8;d++)
  vectors[a+b+c+d].push([a,b,c,d]);
const [R6,R7,R8,R9,R10] = vectors.slice(6,11);
const A=[3,2,2,2], B=[0,2,3,4];
const add=(x,y)=>x.map((t,i)=>t+y[i]);
const AA=add(A,A), AB=add(A,B), AAA=add(AA,A);
const exclusions=[A,B,AA,AB,AAA,add(AA,B)];
function allowed(h){
  return exclusions.every(u=>h.reduce((s,x,i)=>s+((x-u[i]+20)%10),0)>6+u.reduce((a,b)=>a+b)/9);
}
const support=vectors[16].filter(h=>allowed(h)&&allowed(h.map(x=>8-x)));
assert.equal(support.length,56);
const lambda=new Int32Array(10000);
const code=x=>1000*x[0]+100*x[1]+10*x[2]+x[3];
support.forEach((h,i)=>{let v=1;for(let k=0;k<7;k++)v=v*(i+11)%p;lambda[code(h)]=v;});
const denom=[0,1,20,600,24000];
function pole(j,x,y){
  let index=0, count=0, val=1;
  for(let i=0;i<4;i++){
    let t=x[i]+y[i];
    while(t>=10){val=val*(t-9)%p;count++;t-=10;}
    if(t===9)return 0;
    index=10*index+t;
  }
  return count===j-1 ? val*lambda[index]%p*inv[denom[j]%p]%p : 0;
}
// Verify the zero tests with unrestricted test monomials, not just their capped images.
for(const u of exclusions){
  const j=u.reduce((s,x)=>s+x)/9, k=6+j;
  for(let a=0;a<=k;a++)for(let b=0;b<=k-a;b++)for(let c=0;c<=k-a-b;c++)
    assert.equal(pole(j,u,[a,b,c,k-a-b-c]),0);
}
console.log('support',support.length,'six unrestricted zero tests passed');
function rank(name,rows,want){
  const m=rows[0].length;let r=0;
  for(let j=0;j<m&&r<rows.length;j++){
    let i=r;while(i<rows.length&&!rows[i][j])i++;
    if(i===rows.length)continue;
    [rows[i],rows[r]]=[rows[r],rows[i]];
    const pivot=rows[r++], scale=inv[pivot[j]];
    for(let k=r;k<rows.length;k++){
      const a=rows[k];if(!a[j])continue;
      const f=(p-a[j])*scale%p;
      for(let t=j;t<m;t++)a[t]=(a[t]+f*pivot[t])%p;
    }
  }
  console.log(`${name} F${p} ${rows.length}x${m} rank=${r}`);assert.equal(r,want);
}
rank('compression',R8.map(x=>Int32Array.from(R8,y=>pole(1,x,y))),165);
// Column blocks X, T', Z and v. Row blocks test the derivative of the four actual pole equations.
const blocks=[R9,R8,R7,R10], zero=[0,0,0,0];
const rows=[];
function append(tests,entries){
  for(const s of tests){
    const row=new Int32Array(771);let h=0;
    for(let i=0;i<4;i++){
      const c=entries[i];
      if(c){const [k,u]=c, sh=add(s,u);for(const t of blocks[i])row[h++]=mod(k*pole(Math.abs(k),sh,t));}
      else h+=blocks[i].length;
    }
    assert.equal(h,row.length);rows.push(row);
  }
}
append(R7,[[1,zero],null,null,[-2,A]]);
append(R8,[[-2,A],[1,zero],null,[3,AA]]);
append(R9,[[3,AA],[-2,A],[1,zero],[-4,AAA]]);
append(R6,[null,null,null,[1,zero]]);
rank('critical with auxiliaries',rows.slice(0,501).map(x=>x.slice(0,501)),499);
rank('critical plus base motion',rows,585);
const cubic=pole(3,AB,add(B,B));assert.equal(cubic,8091);console.log('L3(AB^3)',cubic);
