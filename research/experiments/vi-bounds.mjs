import assert from 'node:assert/strict';

console.log('Node', process.version);
function choose(n, k) {
  if (n < k) return 0n;
  let a = 1n;
  for (let j = 1; j <= k; ++j) a = a * BigInt(n + 1 - j) / BigInt(j);
  return a;
}
const D = n => choose(n + 5, 5);
const cap = 8n * 12n ** 5n;
assert.equal(cap, 1990656n);
let firstPositive, firstOverlap;
for (let d = 6; d <= 10000; ++d) {
  const l = Math.floor(d / 4);
  assert.ok(32n * D(Math.floor(d / 2)) > D(d));
  assert.ok(4 * l < d + 2);
  const num = choose(l + 2, 2) * D(2 * d - 6);
  const den = D(3 * d - 6 - l);
  const minC = (num + den - 1n) / den;
  const maxC = D(d) / cap;
  if (maxC && !firstPositive) firstPositive = d;
  if (maxC >= minC && !firstOverlap) firstOverlap = { d, minC, maxC };
}
console.log('M10, 6..10000: first positive cap', firstPositive, 'first integer overlap', firstOverlap);
for (let n = 1; n <= 512; ++n) {
  const t = BigInt(n);
  assert.equal(4n * (D(n) - D(n - 6)), t ** 4n + 15n * t ** 2n + 8n);
}
console.log('VC6 sextic Hilbert identity n=1..512');
function restricted(parts, max) {
  let v = [1n];
  for (const p of parts) {
    const w = Array(max + 1).fill(0n);
    for (let i = 0; i < v.length; ++i)
      for (let j = 0; j < p && i + j <= max; ++j) w[i + j] += v[i];
    v = w;
  }
  return v[max];
}
for (let s = 3; s <= 48; ++s) {
  const c = restricted(Array(6).fill(s), 2 * s);
  assert.equal(c, D(2 * s) - 6n * D(s) + 15n);
  if ([3, 4, 8, 48].includes(s)) console.log('M9, s, c, D(2s)', s, c, D(2 * s));
}
assert.equal(restricted([2, 4, 3, 3, 3, 3], 6), 122n);
const nodes = 3n * 12n * 3n ** 5n;
console.log('KT6 at s=3, e=12: nodes, KH dimension', nodes, nodes - 1n);
const triples = Array.from({length: 13}, () => []);
for (let i = 0; i <= 4; ++i) for (let j = 0; j <= 4; ++j) for (let k = 0; k <= 4; ++k)
  triples[i + j + k].push([i, j, k]);
const odd = [];
let mid = 0;
for (let i = 1; i <= 11; i += 2) {
  mid += triples[i].length * triples[12 - i].length;
  if (i < 6) for (const a of triples[i]) for (const b of triples[6 - i]) odd.push([...a, ...b]);
}
assert.equal(mid, 866);
assert.equal(odd.length, 208);
const block = triples[3];
let tests = 0;
for (const c of odd) {
  for (const off of [0, 3]) {
    const fits = b => b.every((j, i) => j + c[i + off] <= 4);
    assert.ok(block.some(b => fits(b) && b.every(j => j <= 3)));
    for (let i = 0; i < 3; ++i) {
      assert.ok(block.some(b => b[i] === 0 && fits(b)));
      ++tests;
    }
  }
}
console.log('M11/M17: Hodge dimensions', odd.length, mid, odd.length, 'coordinate avoidance tests', tests);
let f = 1n, a = 0n;
for (let q = 1n; q <= 30n; ++q) {
  a = q * a + f;
  f *= q;
  let b = 0n;
  for (let j = 1n; j <= q; ++j) b += f / j;
  assert.equal(a, b);
  if (2n <= q && q <= 5n) console.log('M15 q, twist/d', q, a);
}
console.log('Exact arithmetic checks passed.');
