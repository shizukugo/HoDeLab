// Node, no dependencies. Rank witnesses for the Fermat sextic in characteristic zero.
// All elimination is XOR over F_2 on the integer monomial matrices. The +/- labels
// are chosen in characteristic zero, NOT eigenspaces formed after reduction.
import assert from 'node:assert/strict';

// Base 9 packs exponents. Adding two encodings of exponents <=4 has no carries.
function monomials(n, degree, sign, code = 0, odd = 0, out = []) {
  if (n === 6) {
    if (degree === 0 && odd === sign) out.push(code);
  } else {
    for (let i = 0; i <= Math.min(degree, 4); ++i)
      monomials(n + 1, degree - i, sign, 9 * code + i, odd ^ (n < 3 ? i & 1 : 0), out);
  }
  return out;
}
const V = [0, 1].map(s => monomials(0, 6, s));
const W = [0, 1].map(s => monomials(0, 12, s));
const degree6 = V.map(x => x.length), degree12 = W.map(x => x.length);
assert.deepEqual(degree6, [218, 208]);
assert.deepEqual(degree12, [885, 866]);
console.log('degree 6 (+,-):', degree6, 'degree 12 (+,-):', degree12);
const index = W.map(ws => {
  const t = new Int32Array(9 ** 6).fill(-1);
  ws.forEach((x, i) => { t[x] = i; });
  return t;
});
const bit = (r, i) => (r[i >>> 5] >>> (i & 31)) & 1;
const flip = (r, i) => { r[i >>> 5] ^= 1 << (i & 31); };
class Basis {
  constructor(n) { this.n = n; this.rows = []; this.rank = 0; }
  vector() { return new Uint32Array((this.n + 31) >>> 5); }
  add(v) {
    for (let w = 0; w < v.length; ++w) {
      while (v[w]) {
        const pivot = (w << 5) + 31 - Math.clz32(v[w] & -v[w]);
        const r = this.rows[pivot];
        if (!r) { this.rows[pivot] = v; ++this.rank; return; }
        for (let j = w; j < v.length; ++j) v[j] ^= r[j];
      }
    }
  }
  *kernelSupports() {
    for (let free = 0; free < this.n; ++free) {
      if (this.rows[free]) continue;
      const indices = [free];
      for (let i = free - 1; i >= 0; --i) {
        const row = this.rows[i];
        if (!row) continue;
        let sum = 0;
        for (const j of indices) sum ^= bit(row, j);
        if (sum) indices.push(i);
      }
      yield indices;
    }
  }
}
function certificate(seed) {
  // Specify a single integral covector on the odd monomial basis by its 0/1 values.
  let x = seed;
  const values = W[1].map(() => { x ^= x << 13; x ^= x >>> 17; x ^= x << 5; return x >>> 31; });
  const rowSpace = new Basis(V[0].length);
  for (const b of V[1]) {
    const row = rowSpace.vector();
    V[0].forEach((a, i) => { if (values[index[1][a + b]]) flip(row, i); });
    rowSpace.add(row);
  }
  const K = [...rowSpace.kernelSupports()].map(v => v.map(i => V[0][i]));
  const ranks = V.map((block, s) => {
    const basis = new Basis(W[s].length);
    for (const k of K) for (const b of block) {
      const row = basis.vector();
      for (const a of k) {
        const i = index[s][a + b];
        if (i >= 0) flip(row, i);
      }
      if (s === 1) {
        let dot = 0;
        for (let j = 0; j < values.length; ++j) dot ^= bit(row, j) & values[j];
        assert.equal(dot, 0, 'kernel product not annihilated by covector');
      }
      basis.add(row);
    }
    return basis.rank;
  });
  // At one tangent vector, can the differential in the covector fill the target?
  const tangentRanks = K.map(k => {
    const basis = new Basis(W[1].length);
    for (const b of V[1]) {
      const row = basis.vector();
      for (const a of k) {
        const i = index[1][a + b];
        if (i >= 0) flip(row, i);
      }
      basis.add(row);
    }
    return basis.rank;
  });
  const data = { seed, ones: values.reduce((a,b) => a+b, 0), rank: rowSpace.rank, kernel: K.length, ranks, tangentRanks };
  console.log(JSON.stringify(data));
  return rowSpace.rank === 208 && K.length === 10 && ranks[0] === 885 && ranks[1] === 865
      && tangentRanks.includes(208);
}
assert.ok(certificate(1), 'required maximal minors not certified');

// Independent exhaustive box arithmetic for SG2, up to permutations of each block.
function partitions(sum, count, cap = 4) {
  if (!count) return sum ? [] : [[]];
  const out = [];
  for (let n = Math.min(sum, cap); n >= 0; --n)
    for (const tail of partitions(sum - n, count - 1, n)) out.push([n, ...tail]);
  return out;
}
function D(j, a) {
  if (j < 0) return 0;
  if (!a.length) return +(j === 0);
  let n = 0;
  for (let i = 0; i <= Math.min(j, a[0]); ++i) n += D(j - i, a.slice(1));
  return n;
}
const small = partitions(12, 6).filter(a => D(6, a) <= 32);
assert.deepEqual(small, [[4,4,4,0,0,0],[4,4,3,1,0,0]]);
console.log('small sorted boxes at total 12:', small.map(a => [a, D(6,a)]));
const minima = [], boundary = [];
for (let b = 1; b <= 11; ++b) {
  const counts = [];
  for (const i of partitions(11-b,3)) for (const o of partitions(b,3)) {
    const extra = D(6, i.concat(o)) - D(6,i);
    counts.push(extra);
    if (extra <= 13) boundary.push(i.concat(o));
  }
  minima.push(Math.min(...counts));
}
console.log('minimum outside divisors for outside degree 1..11:', minima);
console.log('all sorted outside boxes adding at most 13:', boundary);
assert.deepEqual(boundary, [[4,4,2,1,0,0],[4,4,0,3,0,0]]);
assert.equal(Math.min(...minima), 13);
for (const [j, count] of [[11,4],[10,9],[8,24]]) {
  assert.equal(D(j,[4,4,3,1]), count);
  assert.equal(D(j,[4,4,4])+D(j-1,[4,4,2]), count);
  assert.equal(D(j,[4,4,4])+D(j,[4,4,3])-D(j,[4,4]), count);
}
console.log('SG2 high-degree bounds: 4,9,24');
