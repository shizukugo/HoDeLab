// BigInt diagnostics for CX5 and FC2–4. These are coefficient and residue
// checks only. They do not certify the geometry or prove any infinite claim.
import assert from 'node:assert/strict';

// a[j] denotes the coefficient of x^j y^(degree-j).
function timesLinear(a, x, y) {
  const b = Array(a.length+1).fill(0n);
  for (let j=0; j<a.length; j++) { b[j]+=y*a[j]; b[j+1]+=x*a[j]; }
  return b;
}
function pluckerSurfaceDegree(type) {
  let a = [1n];
  for (const e of type) for (let i=0n; i<=e; i++) a=timesLinear(a,i,e-i);
  const index = 5n-type.reduce((s,e)=>s+e-1n,0n);
  for (let i=0n;i<=index;i++) a=timesLinear(a,1n,1n);
  return timesLinear(a,1n,-1n)[4+type.length];
}
assert.equal(pluckerSurfaceDegree([3n]),108n);

// Bound at m by the least integer C with C>=base+coefficient*sqrt(radical).
const C=230168479n;
for (const m of [4n,5n]) {
  const D=108n*m*m, r=m**3n+3n;
  const base=2n*(D+r*(2n*D*(2n*m+m**3n+6n)+1n));
  const coefficient=4n*r*D*m;
  const squared=coefficient*coefficient*2n*(3n+2n*m);
  assert.ok(C>base && (C-base)**2n >= squared);
  if (m===5n) assert.ok((C-1n-base)**2n < squared);
}
console.log(`CX5: cubic Pluecker degree 108; rounded constant ${C} checked by squaring`);

const types=[[2n],[3n],[2n,2n],[4n],[2n,3n],[2n,2n,2n],
             [5n],[2n,4n],[3n,3n],[2n,2n,3n],[2n,2n,2n,2n]];
const fact=e=>e===1n?1n:e*fact(e-1n);
function witness(V,delta,modulus,squares) {
  for (let k=0n; k<modulus; k++) if(!squares.has(V*V*(k*k+delta)%modulus)) return true;
  return false;
}
let cases=0;
for (const type of types) {
  const V=type.reduce((v,e)=>v*e,1n), L=type.reduce((l,e)=>l*fact(e),1n);
  const degree=pluckerSurfaceDegree(type);
  assert.ok(degree>0n);
  // Extract the exceptional coefficient by multiplying the residual Chern
  // roots at h1=h2=0. The dropped ambient hyperplanes contribute no terms.
  const cuts=4n-type.reduce((s,e)=>s+e-1n,0n);
  let coeff=(-1n)**cuts;
  for (const e of type) for(let j=0n;j<=e-2n;j++) coeff*=-(j+2n);
  assert.equal(-coeff,-L);
  for (let d=2n;d<=96n;d++) {
    const squares=new Set();for(let k=0n;k<d;k++)squares.add(k*k%d);
    for (const delta of [1n,2n,8n,12n,17n,81n]) {
      const shift=(L/V)**2n*delta;
      const B=L**2n*delta*(shift%2n===0n?1n:2n);
      const good=witness(V,shift,d,squares);
      assert.equal(good,B%d!==0n);
      if(V===3n)assert.equal(good,[4n,5n].some(m=>witness(3n,4n*m**4n*delta,d,squares)));
      cases++;
    }
  }
  console.log(`FC2 type (${type}): Pluecker degree ${degree}; diagonal factor ${-L}`);
}
assert.equal(witness(2n,1n,8n,new Set([0n,1n,4n])),false);
console.log(`FC3: ${cases} exact square-set comparisons; ruling plane requires factor two at modulus 8`);

// SX: a complete intersection of type (a,b,c) in P^5 inside a sextic.
// Its rank-two normal bundle has total Chern class prod(1+a*h)/(1+6*h).
function sextic(a,b,c) {
  const e=a*b*c;
  const first=a+b+c-6n;
  const square=e*(a*b+a*c+b*c-6n*first);
  return {e,first,square,nodes:d=>e*d*(d-first)+square};
}
const S=sextic(2n,2n,2n), Y=sextic(2n,2n,4n);
assert.equal(6n*S.square-S.e*S.e,512n);
assert.equal(6n*S.square,24n**2n);
assert.equal(Y.e,4n*6n-S.e);
assert.equal(Y.square,16n*6n-8n*S.e+S.square);
assert.equal(Y.nodes(5n),368n);
assert.equal(6n*Y.nodes(5n)%5n,3n);
assert.ok(!new Set([0n,1n,2n,3n,4n].map(x=>x*x%5n)).has(3n));
const forms=n=>fact(n+5n)/(fact(5n)*fact(n));
assert.equal(2n*forms(3n)+forms(1n)-forms(1n)-1n,111n);
console.log(`SX: pair determinant 512; residual degree ${Y.e}, square ${Y.square}, d=5, s=${Y.nodes(5n)}, 6s mod 5=3`);
let lineRoots=[1n];
for (let j=2n;j<=6n;j++) lineRoots=timesLinear(lineRoots,j,6n);
const swept=lineRoots[3]-15n*lineRoots[5];
assert.equal(swept,10080n);
console.log(`SX: marked-line class ${swept} h^2; swept degree ${6n*swept}`);
