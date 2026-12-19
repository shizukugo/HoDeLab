// Brute-force squares, independent of factorization. This checks arithmetic only.
import assert from 'node:assert/strict';

function mod(x, d) {
  const r = x % d;
  return r < 0n ? r + d : r;
}
function squares(d) {
  const values = new Set();
  for (let x = 0n; x < d; x++) values.add(x * x % d);
  return values;
}

let cases = 0, witnesses = 0;
for (let d = 2n; d <= 240n; d++) {
  const sq = squares(d);
  for (const B of [1n, 2n, 6n, 15n, 9007199254740993n]) {
    for (const delta of [-12n, -3n, 1n, 2n, 4n, 5n, 8n, 16n, 45n]) {
      let found = false;
      for (let z = 0n; z < d; z++) {
        if (!sq.has(mod(B * B * (z * z + delta), d))) {
          found = true;
          break;
        }
      }
      const twiceIfOdd = delta % 2n ? 2n * delta : delta;
      assert.equal(found, (B * B * twiceIfOdd) % d !== 0n, `${B},${delta},${d}`);
      cases++;
      if (found) witnesses++;
    }
  }
}
console.log(`R1: ${cases} cases, ${witnesses} with a witness`);

// Smooth quadric fourfold: plane and the class 2[plane]+k h^2 (14 | k).
// These are numerical examples, not estimates for a geometric degree threshold.
for (const m of [28n, 196n, 1372n]) {
  const s = m * m - m + 1n;
  assert(!squares(m).has(2n * s % m));
  assert(squares(m / 2n).has(32n * s % (m / 2n)));
  const k = 14n;
  const norm = 2n * k * k + 4n * k + 4n;
  const allowed = d => {
    const values = new Set();
    for (let u = 0n; u < d; u++) values.add(2n * u * u % d);
    return values.has(norm % d);
  };
  assert(allowed(m) && !allowed(2n * m));
  console.log(`m=${m}: plane NS(H)=yes NS(2H)=no; shifted norm allowed mod m but not mod 2m`);
}
