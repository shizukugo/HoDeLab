// Deterministic lower rank bounds for first prolongations of sextic cofactor systems.
// node research/experiments/vi-cofactors.mjs ; all field elements in F_1009.
import assert from 'node:assert/strict';
const p=1009, d=6, N=6, h=d*d, vars=N*h;
const mod=x=>((x%p)+p)%p;
const inv=Array(p).fill(0); inv[1]=1;
for(let i=2;i<p;i++)inv[i]=mod(-Math.floor(p/i)*inv[p%i]);
const mat=(fn)=>Int32Array.from({length:h},(_,i)=>mod(fn(i/d|0,i%d)));
function product(a,b){return mat((i,j)=>{let v=0;for(let k=0;k<d;k++)v+=a[i*d+k]*b[k*d+j];return v;});}
function trace(a){let sum=0;for(let i=0;i<d;i++)sum+=a[i*d+i];return mod(sum);}
function inverse(a){
  const m=Array.from({length:d},(_,i)=>Int32Array.from({length:2*d},(_,j)=>j<d?a[i*d+j]:+(i===j-d)));
  for(let j=0;j<d;j++){
    let i=j;while(i<d&&!m[i][j])i++;if(i===d)return null;
    [m[i],m[j]]=[m[j],m[i]];const w=inv[m[j][j]];
    for(let k=j;k<2*d;k++)m[j][k]=mod(w*m[j][k]);
    for(let l=0;l<d;l++)if(l!==j&&m[l][j]){const c=m[l][j];for(let k=j;k<2*d;k++)m[l][k]=mod(m[l][k]-c*m[j][k]);}
  }
  return mat((i,j)=>m[i][j+d]);
}
class Echelon{
  constructor(n){this.n=n;this.piv=Array(n);this.rank=0;}
  add(row){for(let j=0;j<this.n;j++)if(row[j]){
    if(!this.piv[j]){const c=inv[row[j]];for(let k=j;k<this.n;k++)row[k]=mod(c*row[k]);this.piv[j]=row;this.rank++;return;}
    const c=row[j],b=this.piv[j];for(let k=j;k<this.n;k++)row[k]=mod(row[k]-c*b[k]);
  }}
}
const t=[2,3,5,7,11,13];
function system(tau){
 const A=Array.from({length:4},(_,j)=>mat((i,l)=>i===l?(2*i+1)**j:0));
 for(let i=0;i<d;i+=2){A[0][d*i+i+1]=tau; A[1][d*(i+1)+i]=tau;}
 A.push(mat(()=>1),mat((i,j)=>t[i]*inv[t[j]]));return A;
}
function run(tau){
 const A=system(tau), vals=new Echelon(h), closed=new Echelon(vars);
 let seed=171,used=0;
 const pick=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%p;};
 while(used<48){
   const x=Array.from({length:N},pick), M=mat((i,j)=>A.reduce((a,b,k)=>a+x[k]*b[d*i+j],0)), v=inverse(M);if(!v)continue;used++;
   vals.add(mat((i,j)=>v[j*d+i]));
   // Divide all Hessian rows at this point by the same nonzero det(M).
   const grad=A.map(a=>{const va=product(v,a),z=product(va,v),c=trace(va);return mat((i,j)=>c*v[j*d+i]-z[j*d+i]);});
   for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){
     const r=new Int32Array(vars);r.set(grad[j],i*h);for(let l=0;l<h;l++)r[j*h+l]=mod(-grad[i][l]);closed.add(r);
   }
 }
 assert.equal(vals.rank,36);assert.ok(closed.rank<=vars-1);
 console.log(`tau=${tau} invertible_points=${used} independent_cofactors=${vals.rank} closed_gradient_rank=${closed.rank} prolongation_upper_bound=${vars-closed.rank}`);
 return vars-closed.rank;
}
// The determinant and (u-v) times the two reciprocal weighted sums are three
// independent characteristic-zero candidates at tau=0. At tau=1 the determinant remains.
assert.ok(run(0)>=3);assert.equal(run(1),1);
