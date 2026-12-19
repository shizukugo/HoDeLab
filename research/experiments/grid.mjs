// Adjoint evaluations for G2. Run: node research/experiments/grid.mjs
// 241 is prime and m | 240. All products below are exact integers < 2^53.
import assert from 'node:assert/strict';

const p = 241;
const range = n => Array.from({length: n}, (_, i) => i);
function power(x, k) {
  let y = 1;
  for (let j = 0; j < k; ++j) y = y * x % p;
  return y;
}
function tuples(choices, n, prefix = [], out = []) {
  if (!n) out.push(prefix.slice());
  else for (const x of choices) {
    prefix.push(x);
    tuples(choices, n - 1, prefix, out);
    prefix.pop();
  }
  return out;
}
function rank(rows, width) {
  // Eliminate columns by row operations, ignoring any trailing grid points.
  let r = 0;
  for (let j = 0; j < width && r < rows.length; ++j) {
    let i = r;
    while (i < rows.length && !rows[i][j]) ++i;
    if (i === rows.length) continue;
    [rows[r], rows[i]] = [rows[i], rows[r]];
    const pivot = rows[r], inv = power(pivot[j], p - 2);
    for (let a = r + 1; a < rows.length; ++a) {
      const row = rows[a], scale = row[j] * inv % p;
      if (!scale) continue;
      for (let b = j; b < width; ++b) row[b] = (row[b] + p*p - scale*pivot[b]) % p;
    }
    ++r;
  }
  return r;
}
console.log(`Node ${process.version}; F_${p}`);
console.log('n d k nodes rank(k) rank(delete last) rank(k+1) nonzero moments(k)');
for (const [n,d] of [[2,3],[2,5],[2,6],[2,9],[3,4],[3,6],[4,4],[5,3]]) {
  const m = d-1, k = n*(m-1)-1;
  const roots = range(p).filter(x => power(x,m) === 1);
  assert.equal(roots.length, m);
  const points = tuples(roots,n), count = points.length;
  const weights = points.map(pt => pt.reduce((a,x) => a*x % p,1));
  assert(weights.every(Boolean));
  // Unreduced monomials are included, so the rank test does not assume the basis claim.
  const rows = [];
  function addMonomials(degree, exps = []) {
    if (exps.length === n-1) {
      exps.push(degree);
      rows.push(points.map(pt => pt.reduce((a,x,i) => a*power(x,exps[i]) % p,1)));
      exps.pop();
    } else for (let h = 0; h <= degree; ++h) {
      exps.push(h);
      addMonomials(degree-h,exps);
      exps.pop();
    }
  }
  for (let j = 0; j <= k; ++j) {
    addMonomials(j);
    if (n === 2 && d >= 6 && j === d) {
      // Test whether the general-position threshold in J3 survives this special section.
      const r0 = (d+2)*(d+1)/2 - 6;
      const support = [];
      const zeros = [];
      for (const [i,[x,y]] of points.entries()) {
        // A degree-d product: vanish off one x-column and at two y-values.
        const value = roots.slice(1).reduce((v,a) => v*(x-a+p)%p,1)
          * (y-roots[0]+p) * (y-roots[1]+p) % p;
        (value ? support : zeros).push(i);
      }
      assert.equal(support.length,m-2);
      assert(zeros.length >= r0);
      const mask = zeros.slice(0,r0);
      const partial = rank(rows.map(row => mask.map(i => row[i])),r0);
      assert(partial < r0);
      assert.equal(rank(rows, count),r0);
      console.log(`special d=${d}: all=${r0}, kept=${r0}, restricted=${partial}, smoothing support=${support.length}`);
    }
  }
  const nonzero = rows.filter(row => row.reduce((s,x,i) => (s+x*weights[i])%p,0)).length;
  const r = rank(rows,count);
  // All preceding row operations were invertible and hence preserve every column-subset rank.
  const minus = rank(rows,count-1);
  addMonomials(k+1);
  const next = rank(rows,count);
  console.log(n,d,k,count,r,minus,next,nonzero);
  assert.deepEqual([r,minus,next,nonzero],[count-1,count-1,count,0]);
}
