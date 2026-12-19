import assert from 'node:assert/strict';

// Integer elimination with primitive rows. No reduction modulo a prime.
function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a < 0n ? -a : a;
}
function rank(rows) {
  const basis = [];
  let dim = 0;
  for (const r of rows) {
    for (let j = 0; j < r.length; ++j) {
      if (!r[j]) continue;
      if (!basis[j]) { basis[j] = r; ++dim; break; }
      const u = basis[j], a = u[j], b = r[j];
      let g = 0n;
      for (let k = j; k < r.length; ++k) {
        r[k] = r[k] * a - u[k] * b;
        g = gcd(g, r[k]);
      }
      if (g > 1n) for (let k = j + 1; k < r.length; ++k) r[k] /= g;
    }
  }
  return dim;
}
function evalRank(points, degree) {
  return rank(points.map(([x,y]) => {
    const row = [];
    for (let i = 0; i <= degree; ++i) for (let j = 0; j <= degree - i; ++j)
      row.push(BigInt(x) ** BigInt(i) * BigInt(y) ** BigInt(j));
    return row;
  }));
}
const bin = (n, j) => {
  let v = 1n;
  for (let k = 1; k <= j; ++k) v = v * BigInt(n + 1 - k) / BigInt(k);
  return v;
};
console.log('Node', process.version, 'M32: e, circuit sizes, deficiencies (pair, disjoint, kernel, square)');
for (const e of [5, 6, 7]) {
  const K = 2 * e - 4;
  const grid = Array.from({length:e * e}, (_, n) => [n % e, Math.floor(n / e)]);
  const pair = grid.filter(([,y]) => y > 0);
  const disjoint = grid.filter(([x,y]) => x - y !== 1);
  const kernel = [...pair, [0, 0]];
  const defects = [pair,disjoint,kernel,grid].map(s => s.length - evalRank(s,K));
  assert.deepEqual(defects, [1,1,1,3]);
  for (const [points,linear] of [[pair,(_x,y)=>y],[disjoint,(x,y)=>x-y-1],[kernel,(_x,y)=>y]]) {
    for (let i = 0; i <= K; ++i) for (let j = 0; j <= K-i; ++j) {
      let sum = 0n;
      for (const [x,y] of points) {
        const mu = (x+y)%2 ? -1n : 1n;
        sum += mu * bin(e-1,x) * bin(e-1,y) * BigInt(linear(x,y)) * BigInt(x)**BigInt(i) * BigInt(y)**BigInt(j);
      }
      assert.equal(sum, 0n);
    }
    if (points !== kernel) for (const m of [1,2]) {
      assert.equal(evalRank(points, K-m) + evalRank(points, m), points.length);
    }
  }
  assert.equal((e+3)*(e+2)/2 - evalRank(disjoint,e+1), 8);
  console.log(e, pair.length, disjoint.length, ...defects);
}
// In the kernel chart the mixed rows are (a,c,0),(b,0,c).
// Use a non-axis kernel and an indefinite normal block: check H^{-1}_{11}
// by an integer linear solve encoded as five row identities.
const H = [[0,0,2,1,0],[0,0,3,0,1],[2,3,1,0,0],[1,0,0,1,0],[0,1,0,0,-1]];
const scaled = [2,-3,1,-2,-3];
assert.deepEqual(H.map(r=>r.reduce((sum,x,j)=>sum+x*scaled[j],0)),[0,0,-4,0,0]);
console.log('Kernel example: mixed kernel (1,-2,-3), inverse first normal diagonal -1/4');
const gamma = 2 * 4 * (1 + 1 + 4);
assert.equal(gamma,48);
console.log('Q5: weighted square, meeting and disjoint difference squares',gamma,2*(25-15+2),2*(25-15+3));
