// From the project root: node research/experiments/window-multiplicity.mjs
// No packages. Test the full affine first-order interpolation problem over Q,
// not just the linear form obtained by differentiating k-1 times.
import assert from 'node:assert/strict';

function binom(n, r) {
  let b = 1n;
  for (let j = 1; j <= r; ++j) b = b * BigInt(n - j + 1) / BigInt(j);
  return b;
}

// F = z^k + t sum c_ab y^a z^b, t^2 = 0. At the i-th moving point
// substitute y = i + t + u, z = i^2 t + v. Index rows by total degree
// d = r+s in (u,v). The last column negates the contribution from z^k.
function conditions(i, k, powers) {
  return Array.from({length: k}, (_, d) => Array.from({length: d+1}, (_, r) => {
    const s = d-r;
    const row = powers.map(([a,b]) => b === s && a >= r
      ? binom(a,r) * i ** BigInt(a-r) : 0n);
    row.push(r === 0 && s === k-1 ? -BigInt(k)*i*i : 0n);
    return row;
  }));
}

// Fraction-free elimination of the augmented system. All pivot scalings
// are nonzero integers; a pivot in the last column means inconsistency.
function solvable(rows, ell, k, width) {
  const basis = Array(width);
  for (let i = 0; i < ell.length; ++i) {
    for (let d = 0; d < k-ell[i]; ++d) {
      for (const original of rows[i][d]) {
        const row = original.slice();
        for (let j = 0; j <= width; ++j) {
          const value = row[j];
          if (!value) continue;
          if (j === width) return false;
          const pivot = basis[j];
          if (!pivot) {
            basis[j] = row;
            break;
          }
          for (let c = j; c <= width; ++c) row[c] = pivot[j]*row[c] - value*pivot[c];
        }
      }
    }
  }
  return true;
}

console.log(`Node.js ${process.version}; BigInt elimination over Q; sum(ell) <= N`);
console.log('N k profiles feasible min(k+sum(ell))');
for (const N of [3,4,5,6]) {
  for (let k = 1; k < N; ++k) {
    const powers = [];
    for (let a = 0; a <= k; ++a) {
      for (let b = 0; b <= k-a; ++b) powers.push([a,b]);
    }
    const rows = Array.from({length: N}, (_, j) => conditions(BigInt(j+1), k, powers));
    const ell = Array(N);
    let total = 0, feasible = 0, minimum = Infinity;
    function visit(j, remaining, zeros) {
      if (j < N) {
        for (let m = 0; m <= remaining; ++m) {
          ell[j] = m;
          visit(j+1, remaining-m, zeros + Number(m === 0));
        }
        return;
      }
      ++total;
      const ok = solvable(rows, ell, k, powers.length);
      if (ok !== (zeros <= 2)) assert.fail(`N=${N}, k=${k}, ell=${ell}: feasible=${ok}`);
      if (ok) {
        ++feasible;
        minimum = Math.min(minimum, k+N-remaining);
      }
    }
    visit(0, N, 0);
    assert.equal(BigInt(total), binom(2*N,N));
    assert.equal(minimum, k+N-2);
    console.log(N, k, total, feasible, minimum);
  }
}
