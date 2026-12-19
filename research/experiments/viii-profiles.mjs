import assert from 'node:assert/strict';

// Matrices act on columns in the basis 1, t, t^2, t^3+t^2-2t-1=0.
const identity = n => Array.from({length:n}, (_,i) => Array.from({length:n}, (_,j) => Number(i===j)));
const add = (a,b,m=1) => a.map((row,i) => row.map((x,j) => x+m*b[i][j]));
const mul = (a,b) => a.map(row => b[0].map((_,j) => row.reduce((s,x,i) => s+x*b[i][j],0)));
const tr = a => a.reduce((s,row,i) => s+row[i],0);
const t = [[0,0,1],[1,0,2],[0,1,-1]];
const I = identity(3), t2 = mul(t,t);
assert.deepEqual(add(add(mul(t2,t),t2),t,-2),I);
function score(r,a,b,k,diagonal,square) {
  return r*(square-2*a*b-k*k)-(diagonal-a-b-k)**2;
}
// The graphs are the diagonal and the covering involution of a double plane.
// The latter's fixed smooth plane sextic has Euler characteristic -18.
const controls = [[1,1,1,24,24],[1,1,1,-18,24],[0,1,0,1,0],[1,0,0,1,0],[0,0,2,2,4]];
// The Künneth transcendental projector P has Δ.P=P.P=21. Test -3P.
controls.push([0,0,0,-63,189]);
for (const z of controls) assert.equal(score(21,...z),0);
const rm = (m,A) => (3*m)*(m*tr(mul(A,A)))-(m*tr(A))**2;
assert.equal(rm(6,t),504);
let vectors=0;
for(let a=-3;a<=3;a++) for(let b=-4;b<=4;b++) for(let c=-4;c<=4;c++) {
  const A=add(add(I.map(r=>r.map(x=>a*x)),t,b),t2,c);
  // For this generator the mixed sign is negative (VII.19 uses -t).
  assert.equal(rm(7,A),49*14*(b*b-b*c+c*c));
  vectors++;
}
console.log(process.version,'scalar controls', controls.length,'rank18 D',rm(6,t),'cubic profiles',vectors);

// F8=F2[x]/(x^3+x+1). K=F8[w]/(w^2+w+1); non-F8 points a+bw, b != 0.
function prod(x,y) {
  let v=0;
  for(;y;y>>=1) {if(y&1)v^=x; x<<=1; if(x&8)x^=11;}
  return v;
}
const inv=Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>j).find(j=>prod(i,j)===1));
const label=(a,b)=>8*b+Math.min(a,a^b);
const pairs=[];
for(let b=1;b<8;b++)for(let a=0;a<8;a++)if(a<(a^b))pairs.push([a,b]);
const N=pairs.length;
assert.equal(N,28);
const index=new Map(pairs.map(([a,b],i)=>[label(a,b),i]));
const group=[];
for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let c=0;c<8;c++)for(let d=0;d<8;d++) {
  if((prod(a,d)^prod(b,c))!==1)continue;
  const perm=pairs.map(([x,y])=>{
    const e=prod(a,x)^b, f=prod(a,y), g=prod(c,x)^d, h=prod(c,y);
    const r=inv[prod(g,g^h)^prod(h,h)];
    return index.get(label(prod(prod(e,g^h)^prod(f,h),r),prod(prod(e,h)^prod(f,g),r)));
  });
  assert.equal(new Set(perm).size,N);
  group.push(perm);
}
assert.equal(new Set(group.map(x=>x.join(','))).size,504);
const orbit = (i,j) => {
  const M=Array.from({length:N},()=>Array(N).fill(0));
  for(const g of group)M[g[i]][g[j]]=1;
  return M;
};
const colors=[];
for(let j=1;j<N;j++)if(!colors.some(M=>M[0][j]))colors.push(orbit(0,j));
assert.equal(colors.length,3);
for(const M of colors) {
  M.forEach((row,i)=>{
    assert.equal(row.reduce((x,y)=>x+y),9);
    row.forEach((v,j)=>assert.equal(v,M[j][i]));
  });
  const M2=mul(M,M);
  const P=add(add(add(mul(M2,M),M2),M,-9),identity(N),-1);
  assert(P.flat().every(x=>x===26)); // characteristic relation on augmentation module
}
const classes=new Map();
for(const g of group) {
  const seen=new Set(), cycles=[];
  for(let i=0;i<N;i++)if(!seen.has(i)){
    let k=0;for(let j=i;!seen.has(j);j=g[j]){seen.add(j);k++;}cycles.push(k);
  }
  const r=Math.max(...cycles);if(r===1||classes.has(r))continue;
  const ct=group.filter(h=>h.every((v,i)=>g[v]===h[g[i]]));
  const used=new Set(), parts=[];
  for(let i=0;i<N;i++)if(g[i]!==i&&!used.has(i)){
    const block=new Set(ct.map(h=>h[i]));for(const j of block)used.add(j);parts.push(block.size);
  }
  classes.set(r,[cycles.filter(x=>x===1).length,N-cycles.length,parts.length,parts[0]]);
  assert(parts.every(x=>x===parts[0]));
}
const data=Object.fromEntries(classes);
assert.deepEqual(data,{2:[4,12,6,4],3:[1,18,3,9],7:[0,24,4,7],9:[1,24,3,9]});
const A=add(I.map(r=>r.map(x=>-x)),t,-2);
assert.equal(tr(A),-1);assert.equal(tr(mul(A,A)),19);
assert.equal(score(21,9,9,9,20,376),rm(7,A));
console.log('degree',N,'group',group.length,'subdegrees',colors.map(M=>M[0].reduce((x,y)=>x+y)));
console.log('order: [fixed, index, moved centralizer orbits, size]',data);
console.log('hypothetical finite Hecke profile D',rm(7,A));

// Independent check of the two censuses used in the pencil proofs.
function partitions(s, max=s){
  if(!s)return [[]];
  const parts=[];
  for(let i=Math.min(s,max);i>0;i--)
    for(const tail of partitions(s-i,i))parts.push([i,...tail]);
  return parts;
}
function pencil(g) {
  const out=[];
  for(const m of partitions(2*g-2)){
    const square=m.reduce((v,i)=>v+i*i,0);
    for(let n=1;2*n*n<=square;n++)if(2*n*n===square)out.push([n,...m]);
  }
  return out;
}
assert.deepEqual(pencil(3),[[2,2,2]]);
assert.deepEqual(pencil(4),[[3,4,1,1],[3,3,3],[2,2,1,1,1,1]]);
for(const c of [-1,1]) {
  // a^3-3a=c for zeta satisfying zeta^3+zeta^(-3)=c.
  const a=[[0,0,c],[1,0,3],[0,1,0]];
  const b=a.map(r=>r.map(x=>3*x));
  assert.deepEqual(add(mul(mul(b,b),b),b,-27),I.map(r=>r.map(x=>x ? 27*c : 0)));
  for(const x of [0,1])assert.equal(Math.abs((x**3-27*x-27*c)%2),1);
}
const possibilities=[];
for(let r=2;r<=9;r+=2)for(let s3=0;s3<=6;s3++)for(let s9=0;s9<=4;s9++)
  if(4*r+6*s3+8*s9===36)possibilities.push([r,s3,s9]);
assert.deepEqual(possibilities,[[2,2,2],[4,2,1],[6,2,0]]);
console.log('genus 3,4 partitions',pencil(3),pencil(4),'degree-nine inertia',possibilities);
const bits=n=>n.toString(2).split('1').length-1;
let all=0, mixed=0, even=0, odd=0, evenCount=0, oddCount=0;
for(let a=0;a<8;a++)for(let b=0;b<8;b++){
  const wt=bits(a), parity=bits(a&b)%2;
  if(!parity){
    all+=wt;
    if((a&b&1)===1)mixed+=wt;
  }
  // Active isotropic plane <e1+e2, f1+f2>.
  if(bits(a&3)%2||bits(b&3)%2)continue;
  if(parity){odd+=wt;oddCount++;}else{even+=wt;evenCount++;}
}
assert.deepEqual([all,mixed,evenCount,even,oddCount,odd],[48,14,12,16,4,8]);
console.log('theta weight sums (all even, mixed, tetrad even/odd)',all,mixed,even,odd);
