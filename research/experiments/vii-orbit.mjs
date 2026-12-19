// Run with Node.js: node research/experiments/vii-orbit.mjs.
// I: closed, signed integral Lefschetz determinant; II: a separate BV cycle calculation.
import assert from 'node:assert/strict';
const p = 1009;
console.log('Node', process.version);

// I. Hilbert coefficients h_j for six factors, and counts for the other five.
function hilbert(n) {
  let a = [1];
  for (let i=0; i<n; ++i) {
    const b = Array(a.length+4).fill(0);
    for (let j=0; j<a.length; ++j) for (let k=0; k<=4; ++k) b[j+k] += a[j];
    a=b;
  }
  return a;
}
const h=hilbert(6), h5=hilbert(5);
const multiplicity=h.slice(0,7).map((n,i) => n-(i ? h[i-1] : 0));
const counts=[0,1,2,3,4].map(j => h5[6-j]);
const fact=[1n];
for (let i=1; i<=18; ++i) fact.push(fact[i-1]*BigInt(i));
let numerator=1n, denominator=1n, parity=h[6]*(h[6]-1)/2;
for (const [i,m] of multiplicity.entries()) {
  numerator *= (fact[18-i]/fact[6-i]) ** BigInt(m);
  parity += (i%2)*m;
}
for (const [j,c] of counts.entries()) {
  numerator *= fact[j] ** BigInt(6*c);
  denominator *= fact[4-j] ** BigInt(6*c);
}
assert.equal(numerator%denominator,0n);
const abs=numerator/denominator, signed=parity%2 ? -abs : abs;
console.log('h6,h12,h18',h[6],h[12],h[18], 'strings',multiplicity.join(','),'fixed-coordinate counts',counts.join(','));
console.log('Lex det sign',parity%2 ? '-' : '+', 'digits',abs.toString().length, 'abs mod',p,Number(abs%BigInt(p)), 'signed mod',p,Number((signed%BigInt(p)+BigInt(p))%BigInt(p)));

// II. Braun--Valandro, arXiv:2009.11873v1, (5.11), then the subtracted (5.16).
// Each nine-digit label is ell[0..2] followed by sigma[0..5], as in (3.5).
const labels=`
000012345 000021534 001031245 001051324 010041235 101012534
102031425 111021435 114041325 122051234 205012435 214031524
222021435 231041325 323012435 325041325 332051423 343021534
355031245 434041235 533041523 554021534
253021435`.trim().split(/\s+/);
function plane(label) {
  const ell=Array.from(label.slice(0,3),Number), s=Array.from(label.slice(3),Number);
  assert.equal(new Set(s).size,6);
  let sign=1;
  for (let i=0;i<6;++i) for (let j=i+1;j<6;++j) if (s[i]>s[j]) sign=-sign;
  // x_i = z^offset[i] x_mate[i] with z a primitive 12th root.
  const mate=[], offset=[];
  for (let k=0;k<3;++k) {
    const i=s[2*k], j=s[2*k+1];
    mate[i]=j; mate[j]=i; offset[i]=2*ell[k]+1; offset[j]=-offset[i];
  }
  return {s,sign,mate,offset};
}
const planes=labels.map(plane), extra=planes.pop();
function intersection(a,b) {
  // Each consistent alternating cycle contributes one free vector coordinate.
  let seen=0, free=0;
  for (let i=0;i<6;++i) if (!(seen & (1<<i))) {
    let v=i, t=0;
    do {
      seen |= 1<<v; t+=a.offset[v]; v=a.mate[v];
      seen |= 1<<v; t+=b.offset[v]; v=b.mate[v];
    } while (v!==i);
    if (t%12===0) ++free;
  }
  return [0,1,-4,21][free];
}
let disjoint=0, c2=21;
const crossings=[];
for (let i=0;i<planes.length;++i) {
  const inter=intersection(planes[i],extra);
  crossings.push(inter); c2+=21-2*inter;
  for (let j=0;j<i;++j) {
    const degree=intersection(planes[i],planes[j]);
    if (degree===0) ++disjoint;
    c2+=2*degree;
  }
}
console.log('Disjoint pairs in (5.11)',disjoint,'crossings with (5.16)',crossings.join(','));
const total=crossings.reduce((a,b)=>a+b,0);
console.log('Cross sum',total,'C^2',c2,'G^2/2',(2*c2-147)+'/4');
function* matchings(left) {
  if (!left.length) {yield ''; return;}
  for (let i=1;i<left.length;++i) {
    for (const rest of matchings(left.slice(1,i)+left.slice(i+1))) yield left[0]+left[i]+rest;
  }
}
const used=new Set(labels.slice(0,-1));
let eligible=0, best=-Infinity;
const maximizers=[];
for (const s of matchings('012345')) for (let a=0;a<216;++a) {
  const label=a.toString(6).padStart(3,'0')+s;
  if (used.has(label)) continue;
  const candidate=plane(label);
  const score=planes.reduce((t,row)=>t+intersection(row,candidate),0);
  ++eligible;
  if (score>best) {best=score; maximizers.length=0;}
  if (score===best) maximizers.push(label);
}
console.log('Outside (5.11)',eligible,'max cross sum',best,'maximizers',maximizers.join(','));

// Send z=exp(pi*i/6) to a root of Phi_12 mod p. Every field operation is exact.
function mod(a) {return (a%p+p)%p;}
function pow(a,b) {
  let y=1;
  while (b) {if (b%2) y=y*a%p; a=a*a%p; b>>=1;}
  return y;
}
let z=1;
while (z<p && mod(pow(z,4)-pow(z,2)+1)!==0) ++z;
assert.ok(z<p && pow(z,6)===p-1 && pow(z,4)!==1);
const roots=Array.from({length:12},(_,k)=>pow(z,k));
function period(row,b) {
  let e=0;
  for (let k=0;k<6;k+=2) {
    const i=row.s[k], j=row.s[k+1];
    if (b[i]+b[j]!==4) return 0;
    e+=(b[i]+1)*row.offset[i];
  }
  return row.sign*roots[e%12];
}
// Base 9: no carries in adding two tuples with digits at most four.
function key(a) {return a.reduce((k,t)=>k*9+t,0);}
const sixth=[], bare=new Map(), full=new Map(), alternative=new Map();
assert.equal(maximizers.length,1);
const bestPlane=plane(maximizers[0]);
for (let j=0;j<5**6;++j) {
  const b=Array.from(j.toString(5).padStart(6,'0'), Number);
  const t=b.reduce((x,y)=>x+y,0);
  if (t===6) sixth.push(key(b));
  if (t!==12) continue;
  const k=key(b), u=planes.reduce((s,row)=>s+period(row,b),0);
  bare.set(k,mod(u)); full.set(k,mod(u-period(extra,b)));
  alternative.set(k,mod(u-period(bestPlane,b)));
}
function profile(periods) {
  const rows=sixth.map(i=>Int32Array.from(sixth,j=>periods.get(i+j)??0));
  const n=rows.length;
  let rank=0, det=1;
  for (let j=0;j<n;++j) {
    let k=rank;
    while (k<n && !rows[k][j]) ++k;
    if (k===n) continue;
    if (k!==rank) { [rows[k],rows[rank]]=[rows[rank],rows[k]]; det=mod(-det); }
    const pivot=rows[rank++], inv=pow(pivot[j],p-2);
    det=det*pivot[j]%p;
    for (let i=rank;i<n;++i) {
      const r=rows[i], f=r[j]*inv%p;
      if (f) for (let q=j+1;q<n;++q) r[q]=mod(r[q]-f*pivot[q]);
    }
  }
  return `rank ${rank}, det ${rank===n ? det : 0}`;
}
console.log('Periods mod',p,'z',z,'(5.11)',profile(bare),'(5.11) - (5.16)',profile(full));
console.log('Alternative (5.11) -',maximizers[0],profile(alternative));
const socle=key([4,4,4,4,4,4]);
// By residue duality: sum_b P_b(sum) P_{4-b}(candidate) = 22 - 6*cross.
function dualCross(diff) {
  let pairing=0;
  for (const [i,v] of bare) {
    const j=socle-i;
    pairing=mod(pairing+v*(bare.get(j)-diff.get(j)));
  }
  const r=mod((22-pairing)*pow(6,p-2));
  return r>p/2 ? r-p : r;
}
console.log('Cross sums via residues mod',p,dualCross(full),dualCross(alternative));
// If g preserves the rational line, g acts there by +/-1. The sixth powers
// of these normalized periods must be invariant under its permutation.
const central=[2,2,2,2,2,2], k0=key(central);
const colors=central.map((_,i)=>central.map((_,j)=>pow(full.get(k0+9**(5-i)-9**(5-j)),6)));
const rowSums=colors.map(r=>mod(r.reduce((a,b)=>a+b,0)));
console.log('Central period',full.get(k0),'sixth-power row sums',rowSums.join(','));
console.log('Sixth powers at 2+e_i-e_j',colors.map(r=>r.join(',')).join(';'));
let reachable=1;
for (let step=0;step<5;++step) for (let i=0;i<6;++i) if (reachable&(1<<i)) {
  for (let j=0;j<6;++j) if (colors[i][j] || colors[j][i]) reachable |= 1<<j;
}
console.log('Distinct colors by row sum',new Set(rowSums).size,'diagonal reach mask',reachable);
