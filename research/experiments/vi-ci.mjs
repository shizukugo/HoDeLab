// Exact arithmetic for M37–41. Run with Node; no package dependencies.
import assert from 'node:assert/strict';

function choose(n, k) {
  if (n < k || k < 0) return 0n;
  let x = 1n;
  for (let i = 1; i <= k; ++i) x = x * BigInt(n + 1 - i) / BigInt(i);
  return x;
}
function strings(degrees) {
  let row = [1n];
  for (const e of degrees) {
    const length = row.length + e - 1;
    let acc = 0n;
    row = Array.from({length}, (_, j) => {
      acc += (row[j] ?? 0n) - (row[j - e] ?? 0n);
      return acc;
    });
  }
  return row;
}
function gcd(a, b) { while (b !== 0n) [a,b] = [b,a%b]; return a; }
function fraction(a,b) { const g = gcd(a,b); return `${a/g}/${b/g}`; }
let estimates = 0, hilbert = 0, minSlack, minNum = 1n, minDen = 1n;
for (let n = 2; n <= 8; ++n) {
  const N = 2*n+1, ambient = j => choose(j+N,N);
  for (let b = 1; b <= 12; ++b) {
    const h = j => ambient(j)-ambient(j-b);
    for (const c of [8*b,8*b+1]) {
      assert.ok(h(c)-BigInt(2*n) >= h(4*b)+h(b));
      for (let a=1;a<=b;++a) {
        const hp = j => h(j)-h(j-a);
        const lower = hp(2*c-2*b)-BigInt(2*n)*hp(c);
        assert.ok(lower >= 2n*hp(2*b));
        for (let k=0;(k+1)*a<=b;++k) {
          const slack = lower - (h(a)-1n + hp(2*b-k*a)-1n);
          assert.ok(slack >= 2n);
          if (minSlack === undefined || slack < minSlack) minSlack = slack;
          ++estimates;
        }
      }
      // The coordinate ring of the finite scheme has one more free parameter.
      const differences = strings([b,...Array(2*n).fill(c)]);
      const H = j => differences.slice(0,j+1).reduce((x,y)=>x+y,0n);
      const d = 2*c, K=n*d-2*n-2;
      assert.equal(differences.length-1,K+b+1);
      assert.equal(H(d)+H(K+b-d),BigInt(b)*BigInt(c)**BigInt(2*n));
      const C=H(d)+H(d-b)-2n*H(b);
      if (c===8*b) {
        const A = j => ambient(j*b);
        assert.equal(C,A(16)-A(14)-BigInt(N-1)*(A(8)-A(6))-2n*A(1)+choose(N-1,2)+2n);
        assert.ok(4n*C > A(16));
        if (C*minDen < A(16)*minNum) [minNum,minDen] = [C,A(16)];
        const crude = A(16)-A(14)-BigInt(N-1)*A(8)-2n*A(1);
        if (n===2 && b===2) assert.equal(crude*435897n,117123n*A(16));
        if (n===3 && b===1) assert.equal(crude*245157n,90251n*A(16));
      }
      ++hilbert;
    }
  }
}
const limit=16n**5n-14n**5n-4n*(8n**5n-6n**5n)-2n;
assert.equal(fraction(limit,16n**5n),'205391/524288');
assert.equal(fraction(minNum,minDen),fraction(5417n,20349n));
console.log(`M37: ${estimates} parameter estimates; minimum strict margin ${minSlack}`);
console.log(`M39: ${hilbert} Hilbert rows; minimum sampled c=8b ratio ${fraction(minNum,minDen)}; n=2 limiting ratio ${fraction(limit,16n**5n)}`);

// On the projective CI V(x_1^c,...,x_4^c,yz), two multiple points,
// the complementary socle weights on y+z=1 have opposite signs.
// For multiplication (x_1+...+x_4)^(2c-2): B_2 -> B_(2c),
// pair with a second B_2 and a power to top to get a 10x10 Gram test.
function detBareiss(a) {
  let prev=1n, sign=1n;
  for (let i=0;i<a.length-1;++i) {
    const k=a.findIndex((row,j)=>j>=i && row[i]!==0n);
    if (k<0) return 0n;
    if (k!==i) { [a[k],a[i]]=[a[i],a[k]]; sign=-sign; }
    const pivot=a[i][i];
    for (let j=i+1;j<a.length;++j) for (let l=i+1;l<a.length;++l) {
      const t=a[j][l]*pivot-a[j][i]*a[i][l];
      assert.equal(t%prev,0n);
      a[j][l]=t/prev;
    }
    prev=pivot;
  }
  return sign*a.at(-1).at(-1);
}
const basis=[];
for (let i=0;i<4;++i) for(let j=i;j<4;++j)
  basis.push(Array.from({length:4},(_,k)=>Number(k===i)+Number(k===j)));
for (const c of [4,5,8,12]) {
  const top=4*(c-1);
  assert.ok(top-4 >= 2*c-2);
  const gram=basis.map(u=>basis.map(v=>{
    let left=top-4, value=1n;
    for(let k=0;k<4;++k){
      const power=c-1-u[k]-v[k];
      value*=choose(left,power);
      left-=power;
    }
    assert.equal(left,0);
    return value;
  }));
  const det=detBareiss(gram);
  assert.notEqual(det,0n);
  const delta=strings([c,c,c,c,2]);
  assert.equal(delta.at(-1),1n);
  assert.equal(delta.reduce((x,y)=>x+y),2n*BigInt(c)**4n);
  console.log(`M41: c=${c}, nonreduced length ${2*c**4}, transverse multiplication Gram determinant ${det}`);
}
