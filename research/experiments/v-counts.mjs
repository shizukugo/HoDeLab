// Phase V. Lex order is increasing, variables in order x1,...,x6.
// Test every divisor directly; no floating point linear algebra.
import assert from 'node:assert/strict';
function words(n, d, cap, prefix = '', out = []) {
  if (n === 0) {
    if (d === 0) out.push(prefix);
  } else {
    for (let i = Math.max(0, d - (n-1)*cap); i <= Math.min(cap, d); ++i)
      words(n-1, d-i, cap, prefix+i, out);
  }
  return out;
}
const box = Array.from({length:25}, (_,i) => words(6,i,4));
function tail(i, count, end) {
  const t = [count];
  for (; i < end; ++i) {
    const prev = new Set(box[i].slice(0,t.at(-1)));
    const next = box[i+1].filter(w => {
      for (let j = 0; j < 6; ++j)
        if (+w[j] && !prev.has(w.slice(0,j)+(w[j]-1)+w.slice(j+1))) return false;
      return true;
    });
    assert.deepEqual(next, box[i+1].slice(0,next.length));
    t.push(next.length);
  }
  return t;
}
function packed(s,i) {
  let p = [1];
  for (; s > 0; s -= 4) {
    const q = Array(p.length+Math.min(s,4)).fill(0);
    for (let j=0;j<p.length;++j) for(let l=0;l<=Math.min(s,4);++l) q[j+l]+=p[j];
    p = q;
  }
  return p[i] || 0;
}
for (const [s,i,v] of [[16,5,52],[14,4,31],[12,6,19],[11,2,6],[6,3,3],[5,3,2],[15,3,20],[18,4,65],[14,3,19]])
  assert.equal(packed(s,i),v);
console.log('degree-six cap growth to degree twelve');
for(const h of [34,36,37,38,40,41,44,45,48,49,50,51,54,57,60,63,64]) console.log(tail(6,h,12).join(' '));
const d = Array.from({length:9},(_,q)=>tail(3,q,6).at(-1));
console.log('degree-three to six:',d.join(' '));
console.log('degree-four to thirteen:',tail(4,33,13).join(' '));
for(let h=35;h<=54;h++) {
  const q=54-h, t=tail(6,h,12);
  if(h<=48) assert.ok(t[4]<21 && t[4]+q<=33);
  else {
    const m=t[6]+d[q]*Math.floor(q/3);
    assert.ok(56-t[3]>m && q+m<20);
  }
}
for(let i=0;i<=8;++i) for(let j=0;i+j<=8;++j) assert.ok(d[i+j]>=d[i]+d[j]);
function cubic(h,q) {
  const f=Math.floor(h/19);
  return q<=1 ? f : Math.max(f+d[q],tail(6,h,12)[6]+d[q-2]);
}
for(let h=35;h<=57;++h) {
  const t=tail(6,h,12);
  for(let q=0;q<=57-h;++q) {
    if(h<=48) {
      assert.ok(q+t[4]<=36 && (q+t[4]<34 || t[4]<=16));
    } else {
      const m=q===2?Math.floor(h/19)+1:cubic(h,q);
      assert.ok(q+m<20 && 56-t[3]>m);
    }
  }
  if(h>=37 && h<=45) {
    const q=45-h,m=cubic(h,q);
    assert.ok(56-t[3]-21>m && q+m<20);
    console.log('translated cubic: h,q,n-21,m',h,q,35-t[3],m);
  }
}
for(const h of [63,64]) {
  const k=tail(6,h,8).at(-1), cost=tail(8,k,10).at(-1)+Math.floor(h/19);
  assert.ok(126-k>cost);
  console.log('quartic: h,variables,maximum cost',h,126-k,cost);
}
for(let c=1;c<=62;++c) {
  const p=tail(6,c,24).filter((_,i)=>i>0 && i%2===0);
  const cost=p.reduce((x,y)=>x+y,0);
  if(c<=61) assert(125-cost>=6);
  if(c===61)assert.deepEqual(p,[65,40,13,1,0,0,0,0,0]);
  if(c===62)assert.deepEqual(p,[70,49,20,4,0,0,0,0,0]);
  if(c>=61)console.log('actual tangent bound',c,p.join(' '),'projective dimension bound',125-cost);
}
// In five variables check each admissible z6 after a general linear cut.
// The same prefix divisors can be counted independently inside the smaller box.
const restricted=Array.from({length:9},(_,i)=>words(5,i,4));
function cutGrowth(i,count) {
  const prior=new Set(restricted[i].slice(0,count));
  return restricted[i+1].filter(w=>[...w].every((a,j)=>a==='0'||prior.has(w.slice(0,j)+(+a-1)+w.slice(j+1)))).length;
}
const gaps=[];
for(let t=1;t<=18;++t) {
  let low=0;
  while(low<=restricted[5].length&&cutGrowth(5,low)<t)++low;
  assert(low<=restricted[5].length);
  const z7=cutGrowth(6,t),z8=cutGrowth(7,z7);
  gaps.push(t+low-z7-z8);
}
assert.deepEqual(gaps,[3,4,4,7,8,8,8,10,11,11,11,10,11,11,11,8,8,8]);
console.log('hyperplane minimum gaps:',gaps.join(' '));
assert.equal(packed(14,6),52);
assert.equal(tail(8,67,12).at(-1),13);
assert.deepEqual(tail(6,15,10),[15,12,8,4,1]);
assert.equal(tail(8,58,10).at(-1),33);
assert.equal(tail(8,64,10).at(-1),38);
const late=tail(6,67,16);
assert.deepEqual([late[6],late[8],late[10]],[23,4,0]);
console.log('degree 14 contradiction: minimum middle, maximum second, maximum joint tenth',packed(14,6),tail(8,67,12).at(-1),tail(6,15,10).at(-1));
for(const upper of [61,67]) {
  const p10=tail(8,upper-3,10).at(-1);
  const maxCost=64+p10+late[6]+(upper===61?late[8]:0);
  assert(maxCost<=125);
  console.log('compression at c<=67, h<=',upper,'p10',p10,'cost',maxCost);
}
const sections=[[2,4],[3,3],[1,1,4],[1,2,3],[2,2,2],[1,1,1,3],[1,1,2,2],[1,1,1,1,2],[1,1,1,1,1,1]];
const costs=sections.map(list=>75-list.reduce((s,m)=>s+(m+1)*(m+2)*(m+3)/6-1,0));
assert.deepEqual(costs,[32,37,35,44,48,47,51,54,57]);
function middle(degrees) {
  let a=[1];
  for(const n of degrees) {
    const b=Array(a.length+n-1).fill(0);
    a.forEach((v,i)=>{for(let j=0;j<n;++j) b[i+j]+=v;});
    a=b;
  }
  return a[6];
}
const singles=[1,2,3].map(a=>middle([a,6-a,5,5]));
const mixed=[1,2].map(b=>singles[0]+singles[b-1]-middle([1,b,5,5]));
assert.deepEqual(singles,[19,32,37]);
assert.deepEqual(mixed,[35,44]);
console.log('section costs',costs.join(' '),'single and mixed ranks',singles.concat(mixed).join(' '));
// Hessian certificate: an even integral sextic in the block sign family.
// All possible exponents here are <= 6. Signed residues stay below 101.
const p=101, rows=words(6,5,5), index=new Map(rows.map((r,i)=>[r,i]));
const mat=rows.map(()=>Array(126).fill(0));
let seed=83;
for(const w of words(6,6,6)) {
  const e=Array.from(w,Number);
  if((e[0]+e[1]+e[2])%2) continue;
  seed=seed*16807%2147483647;
  const c=seed%p;
  let col=0;
  for(let i=0;i<6;i++) for(let j=i;j<6;j++) {
    const coef=c*e[i]*(e[j]-(i===j));
    --e[i];--e[j];
    for(let l=0;l<6;l++,col++) if(coef) {
      ++e[l];mat[index.get(e.join(''))][col]=coef%p;--e[l];
    }
    ++e[i];++e[j];
  }
}
let r=0;
for(let j=0;j<126;j++) {
  let t=r;
  while(t<mat.length && mat[t][j]===0) ++t;
  if(t===mat.length) continue;
  [mat[r],mat[t]]=[mat[t],mat[r]];
  for(let i=r+1;i<mat.length;++i) if(mat[i][j]) {
    const a=mat[i][j];
    for(let l=j;l<126;++l) mat[i][l]=(mat[r][j]*mat[i][l]-a*mat[r][l])%p;
  }
  ++r;
}
console.log('rank of x_l F_ij modulo',p,':',r);
assert.equal(r,126);
