// IX.18 §3. Nonvanishing of specific rational minors via reduction modulo 1009.
import assert from 'node:assert/strict';

const p = 1009;
const mod = x => ((x % p) + p) % p;
function inverse(x) {
  assert.notEqual(mod(x), 0);
  let y = 1;
  for (let e = p - 2; e; e >>= 1, x = mod(x * x)) if (e & 1) y = mod(y * x);
  return y;
}
const array = (n, f) => Array.from({length: n}, (_, i) => f(i));
const matrix = (n, f) => array(n, i => array(n, j => f(i, j)));
function product(a, b) {
  return matrix(a.length, (i, j) => mod(a[i].reduce((s, x, k) => s + x * b[k][j], 0)));
}

// Base 9 permits adding two exponents up to four without carries.
function ring(n) {
  const terms = [];
  for (let i = 0; i <= 4; i++) for (let j = 0; j <= 4; j++) {
    const k = n - i - j;
    if (k >= 0 && k <= 4) terms.push(81 * i + 9 * j + k);
  }
  return terms;
}
const r = ring(6), n = r.length, last = n - 1;
assert.equal(n, 19);
const index = new Map(r.map((m, i) => [m, i]));
const half = inverse(2);
let M = matrix(n, (i, j) => {
  const w = Math.min(i, last - i);
  if (w === 8 && (j === 8 || j === 10)) return mod((i === j ? 5 : -1) * half);
  if (i !== j) return 0;
  return w === 9 || w < 2 ? 1 : w < 5 ? 2 : 3;
});
let state = 1;
for (let step = 0; step < n; step++) {
  // 48271*(2^31-1) < 2^53; all products below are exact integers as well.
  const v = array(n, () => (state = 48271 * state % 2147483647) % p);
  const c = mod(2 * inverse(v.reduce((s, x, i) => s + x * v[last - i], 0)));
  const P = matrix(n, (i, j) => mod(Number(i === j) - c * v[i] * v[last - j]));
  M = product(product(P, M), P);
}
assert.equal(state, 2018180155);
for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) assert.equal(M[i][j], M[last-j][last-i]);

function certificate(degree) {
  const right = ring(6 - degree);
  const pairs = ring(degree).flatMap(i => right.map(j => [i, j]));
  const d = pairs.length;
  const a = matrix(d, (row, col) => {
    const [i, j] = pairs[row], [l, k] = pairs[col];
    const x = index.get(i + k), y = index.get(j + l);
    return x === undefined || y === undefined ? 0 : M[last - x][y];
  });
  let rank = 0, pivots = 1;
  for (let col = 0; col < d; col++) {
    let i = rank;
    while (i < d && !a[i][col]) i++;
    if (i === d) continue;
    [a[i], a[rank]] = [a[rank], a[i]];
    const pivot = a[rank][col], inv = inverse(pivot);
    pivots = mod(pivots * pivot);
    for (let row = rank + 1; row < d; row++) {
      if (!a[row][col]) continue;
      const factor = mod(a[row][col] * inv);
      for (let j = col; j < d; j++) a[row][j] = mod(a[row][j] - factor * a[rank][j]);
    }
    rank++;
  }
  return [rank, pivots];
}
const data = [1, 2, 3].map(certificate);
assert.deepEqual(data, [[54, 68], [90, 473], [100, 534]]);
const [[a], [b], [c]] = data;
const ranks = [33 + 2 * (a + b) + c, 33 + c, 14 + (c - 10) / 2];
assert.deepEqual(ranks, [421, 133, 59]);
console.log({rankAndPivotProduct: data, gramRanks: ranks});
