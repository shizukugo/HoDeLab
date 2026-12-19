// AA.1–2. Run: node research/experiments/aa-weights.mjs
// Conditional on the representations in the AA source register. Integer arithmetic only.
import assert from 'node:assert/strict';

function signature(m, a, j) {
  assert.equal(a.reduce((s, x) => s + x, 0) % m, 0);
  const d = k => a.reduce((s, x) => s + ((-k*x % m + m) % m), -m) / m;
  const pair = [d(j), d(-j)];
  assert(pair.every(Number.isSafeInteger));
  console.log('cover', m, a.join(','), 'character', j, 'signature', pair.join(','));
  return pair;
}
for (const m of [3, 4]) {
  for (let r = m === 3 ? 4 : 1; r <= 4; ++r) {
    const a = Array(r).fill(1).concat(Array(r).fill(m-1), Array(8-2*r).fill(2));
    assert.deepEqual(signature(m, a, 1), [3, 3]);
  }
}
assert.deepEqual(signature(3, Array(5).fill(1).concat(Array(5).fill(2)), 1), [4, 4]);
assert.deepEqual(signature(12, [1,1,1,9], 1), [2,0]);
assert.deepEqual(signature(12, [1,1,1,9], 5), [1,1]);

// Enumerate exterior monomials by selecting each weight at most once.
// The last coordinates are diagonal torus weights of independent SL2 factors.
// For each such factor trivial multiplicity is weight 0 minus weight 2.
function counts(name, positive, central, isDivisorProduct) {
  const weights = positive.concat(positive.map(w => w.map(x => -x)));
  const totals = new Map();
  for (let mask = 0; mask < 2 ** weights.length; ++mask) {
    const sum = positive[0].map(() => 0);
    let degree = 0;
    for (const [i,w] of weights.entries()) if (mask & (1 << i)) {
      ++degree;
      w.forEach((x,j) => sum[j] += x);
    }
    if (sum.slice(0,central).some(Boolean)) continue;
    const sign = sum.slice(central).reduce((s,x) => x === 0 ? s : x === 2 ? -s : 0, 1);
    if (!sign) continue;
    const row = totals.get(degree) ?? [0,0];
    row[0] += sign;
    if (!isDivisorProduct(mask)) row[1] += sign;
    totals.set(degree,row);
  }
  console.log(name, 'degree: [invariant, exceptional]', Object.fromEntries(totals));
  return totals;
}
// O3: two standard SL2 pairs on B, then two elliptic slots. The central
// circle equations are 2u+v+w=0 and 2u'+v-w=0 on cocharacters.
const mixed = counts('O3', [[1,0,1,0],[1,0,-1,0],[0,1,0,1],[0,1,0,-1],
  [-1,-1,0,0],[-1,1,0,0]], 2, mask => {
  const bits = i => ((mask >> i)&1) - ((mask >> (i+6))&1);
  return !bits(4) && !bits(5);
});
assert.deepEqual([4,6,8].map(d => mixed.get(d)[1]), [4,4,4]);
// Picard graph: each A slot once, E repeated. Zero excess iff divisorial.
for (const n of [1,3,5]) {
  const rows = counts(`Picard times E^${n}`, [[1,0,0],[0,1,0],[0,0,1],
    ...Array(n).fill([-1,-1,-1])], 3, mask => (mask&1) === ((mask >> (3+n))&1));
  assert.equal(rows.get(4)[1],2*n);
}
// Standard + dual of SL_N: the two subsets must differ by a constant vector.
// After torus invariance take signed permutation invariants: one diagonal
// orbit per degree, and the two determinant monomials separately.
for (const n of [6,8]) {
  const basis = Array.from({length:n},(_,i) => Array.from({length:n-1},(_,j) =>
    Number(i===j)-Number(i===n-1)));
  const rows = counts(`SU${n} diagonal torus`,basis,n-1,mask => mask % (2**n) === (mask >> n));
  console.log(`SU${n} middle [invariant, exceptional]`, [1+rows.get(n)[1], rows.get(n)[1]]);
  assert.equal(rows.get(n)[1],2);
}
// Degree-six H1 determinants: allowed CM-field degrees and balanced rank.
for (const d of [2,4,6,12]) console.log('field degree', d, 'H1 rank',12/d,'balance possible',12/d%2===0);
console.log('type III multiplicity Sym^6 of two slots',Array.from({length:7},(_,i)=>[i,6-i]));
