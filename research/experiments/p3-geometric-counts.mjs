// Run: node --version && node research/experiments/p3-geometric-counts.mjs
// Exact arithmetic consequences of the geometry in M4, quadratic B4 and CX2.
// Does not test any transversality, existence of sections or Hodge classes.
import assert from 'node:assert/strict';

function choose(n, k) {
  if (k < 0n || k > n) return 0n;
  let v = 1n;
  for (let i = 1n; i <= k; i++) v = v * (n + 1n - i) / i;
  return v;
}
function square(n, d) {
  for (let i = 0n; i <= d / 2n; i++) if ((i*i - n) % d === 0n) return true;
  return false;
}
function show(label, d, volume, count, expected, detects) {
  const value = volume * count;
  assert.equal(count, expected);
  assert.equal(!square(value, d), detects);
  console.log(`${label}: d=${d}, s=${count}, Vs mod d=${value % d}, NS=${detects}`);
}

// On the Grassmannian section the form in the h²,u basis is [[5,2],[2,1]].
const norm = (x, y) => 5n*x*x + 4n*x*y + y*y;
assert.equal(4n*5n - 10n*2n + 6n, 6n);
show('M4 tautological', 4n, 5n, norm(5n,1n) - 4n*(2n*5n+2n), 98n, true);
show('M4 split', 4n, 5n, norm(4n,0n), 80n, false);

// B4: multiply linear factors in the two hyperplane variables on the cover.
// Coefficients are indexed by the exponent of x (total degree is implicit).
function productMiddle(pairs) {
  let c = [1n];
  for (const [x,y] of pairs) {
    const next = Array(c.length+1).fill(0n);
    c.forEach((a,i) => { next[i]+=a*y; next[i+1]+=a*x; });
    c = next;
  }
  return c[6];
}
for (const d of [13n,21n]) {
  const k = (d-1n)/2n;
  const roots = [[k+1n,k],[k,k+1n]];
  for (const plus of [true,false]) {
    const other = plus ? roots : [[k,k],[k+1n,k+1n]];
    const total = productMiddle([...Array(8).fill([1n,1n]), ...roots, ...other]);
    const formula = 924n*d**4n+(plus ? 168n*d*d+28n : -840n*d*d-84n);
    assert.equal(16n*total, formula);
    assert.equal(total%2n,0n);
    const s = total/2n;
    if (d === 13n) show(plus ? 'B4 oriented' : 'B4 nonoriented', d, 462n, s, plus ? 825587n : 820260n, true);
    else assert.equal((462n*s)%d,0n);
  }
}

// CX2: Hilbert functions via the cubic, linkage and Hilbert–Burch resolutions.
const X = t => choose(t+5n,5n) - choose(t+2n,5n);
const P4 = t => choose(t+4n,4n);
const scroll = t => P4(t)-3n*P4(t-2n)+2n*P4(t-3n);
const d = 9n;
assert.equal(2n*X(7n)-X(5n)+choose(7n,2n)-1n,1121n);
assert.equal(X(d)-scroll(d)-1n,1394n);
const dualScroll = t => (3n*t*t-5n*t+2n)/2n;
show('CX plane',d,3n,d*d+3n,84n,false);
show('CX residual',d,3n,11n*d*d-(11n-4n+33n)*d+43n,574n,true);
show('CX scroll',d,3n,3n*d*d-4n*d+7n,214n,true);
assert.equal(2n*X(7n)-X(5n)+dualScroll(8n),1178n);
show('CX linked scroll',d,3n,9n*d*d-28n*d+31n,508n,true);

// CX4. Test the arithmetic layer, not the unevaluated geometric constant.
for (const delta of [8n,12n,14n,18n]) {
  const edge = 324n*delta;
  for (const D of [edge,edge+1n,8192n,6561n]) {
    const squares = new Set();
    for (let i=0n; i<=D/2n; i++) squares.add(i*i%D);
    let witness = false;
    for (let k=0n; k<D; k++) {
      if (!squares.has(9n*(k*k+36n*delta)%D)) { witness = true; break; }
    }
    assert.equal(witness, edge%D !== 0n);
    const t = D/2n;
    let b = 1n;
    for (let r=0n; r<D; r++) {
      if (choose(b+1n,2n)<=r) b++;
      const twos = r - choose(b,2n);
      const ones = t - b - 2n*twos;
      assert.ok(ones >= 0n);
      assert.equal((t*t - b*b - 4n*twos - ones)/2n, choose(t,2n)-r);
    }
  }
}
console.log('CX4: translated squares and triangular padding passed at the boundary, next modulus, 2^13 and 3^8');
