// node research/experiments/vi-octic.mjs
// Eight translates under diag(1,zeta,...,zeta^5), zeta a primitive eighth root.
// Fourier blocks of the ambient quartic restriction map to the planes: integer minors.
import assert from 'node:assert/strict';
const forms=[[1,0,0],[0,1,0],[0,0,1],[1,1,1],[1,2,3],[1,2,4]];
function* tuples(n,d){
 if(n===1){yield [d];return;}
 for(let j=0;j<=d;j++)for(const t of tuples(n-1,d-j))yield [j,...t];
}
// x^i y^j z^k mapped to 5i+j; the homogeneous degree determines k.
const rows=Array.from(tuples(3,4),([i,j])=>5*i+j);
const blocks=Array.from({length:8},()=>[]);
for(const degrees of tuples(6,4)){
 const index=degrees.reduce((w,a,i)=>w+a*i,0)%8;
 const column=blocks[index];
 if(column.length===rows.length)continue;
 let f=[1];
 for(let a=0;a<forms.length;a++)for(let k=0;k<degrees[a];k++){
  const [x,y,z]=forms[a],g=Array(f.length+5).fill(0);
  for(let i=0;i<f.length;i++){g[i+5]+=x*f[i];g[i+1]+=y*f[i];g[i]+=z*f[i];}
  f=g;
 }
 column.push(rows.map(i=>BigInt(f[i])));
}
function bareiss(matrix){
 const n=matrix.length; assert.equal(n,rows.length);
 let previous=1n,sign=1n;
 for(let k=0;k<n-1;k++){
  let j=k;while(j<n&&!matrix[j][k])j++;
  if(j===n)return 0n;
  if(j!==k){[matrix[j],matrix[k]]=[matrix[k],matrix[j]];sign=-sign;}
  const pivot=matrix[k][k];
  for(let l=k+1;l<n;l++)for(let i=k+1;i<n;i++){
   const m=matrix[l][i]*pivot-matrix[l][k]*matrix[k][i];
   assert.equal(m%previous,0n);matrix[l][i]=m/previous;
  }
  previous=pivot;
 }
 return sign*matrix[n-1][n-1];
}
const minors=blocks.map(bareiss);
assert.ok(minors.every(x=>x!==0n));
console.log('quartic restriction, weights 0..7, integral minors:',minors.join(' '));
