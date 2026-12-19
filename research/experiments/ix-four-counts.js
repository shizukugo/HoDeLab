// Arithmetic accompanying ix-four.md. Standalone ECMAScript, no dependencies.
// All products here fit in the exact integer range of Number.
function* words(n, d, prefix = []) {
  if (d < 0 || d > 4 * n) return;
  if (!n) {
    yield prefix.slice();
    return;
  }
  for (let a = Math.max(0, d - 4 * (n - 1)); a <= Math.min(4, d); a++) {
    prefix.push(a);
    yield* words(n - 1, d - a, prefix);
    prefix.pop();
  }
}
function weight(v, blocks) {
  let w = '', start = 0;
  for (const k of blocks) {
    for (let j = start; j < start + k; j++) w += (v[j] + 6 - v[start]) % 6;
    start += k;
  }
  return w;
}
const opposite = w => [...w].map(c => (6 - c) % 6).join('');
function packets(basis, blocks) {
  const groups = new Map();
  for (const word of basis) {
    const w = weight(word, blocks);
    if (!groups.has(w)) groups.set(w, []);
    groups.get(w).push(word);
  }
  return groups;
}
const prime = 1009;
function rankMod(A) {
  let r = 0;
  for (let j = 0; j < A[0].length && r < A.length; j++) {
    let pivot = r;
    while (pivot < A.length && !A[pivot][j]) pivot++;
    if (pivot === A.length) continue;
    [A[pivot], A[r]] = [A[r], A[pivot]];
    for (let i = r + 1; i < A.length; i++) {
      const b = A[i][j];
      if (!b) continue;
      for (let k = j + 1; k < A[i].length; k++)
        A[i][k] = (A[i][k] * A[r][j] - b * A[r][k]) % prime;
      A[i][j] = 0;
    }
    r++;
  }
  return r;
}
// Dwork s=2, p=sum (i^2+1)z^p_i, lexicographic 0-based indexing.
function entry(u, v, zeroWords) {
  let value = 0;
  next: for (let i = 0; i < zeroWords.length; i++) {
    const p = zeroWords[i], t = (p[0] + u[0] + v[0]) % 6;
    if (t > 4) continue;
    for (let j = 1; j < 6; j++) if ((p[j] + u[j] + v[j]) % 6 !== t) continue next;
    value += (i * i + 1) * 2 ** (4 - t);
  }
  return value % prime;
}
const degree6 = [...words(6, 6)], degree12 = [...words(6, 12)];
function blockTable(b) {
  const V = packets(degree6, b), W = packets(degree12, b);
  const zero = '0'.repeat(b.reduce((a, k) => a + k, 0)), Z = W.get(zero);
  let L = 0, U = 0, minor = 0;
  const unequal = {};
  for (const [w, p] of W) if (!V.has(w) && !V.has(opposite(w))) L += p.length;
  for (const [w, v] of V) {
    const u = V.get(opposite(w)) ?? [];
    U += Math.min(v.length, u.length);
    if (v.length > u.length) {
      const key = v.length + ':' + u.length;
      unequal[key] = (unequal[key] ?? 0) + 1;
    }
    if (u.length) minor += rankMod(v.map(x => u.map(y => entry(x, y, Z))));
  }
  return { blocks: b.join(','), a: V.get(zero).length, middle: Z.length, L, U, minor, unequal };
}
for (const b of [[2], [3], [4], [5], [6], [2, 2], [3, 2], [4, 2], [3, 3], [2, 2, 2]])
  console.log(blockTable(b));

// Pole-four monomial certificate. The target sum in a group is 6444.
const rows = [
  '1014 2310 3120', '1041 2301 3102', '1104 2130 3210', '1230 2103 3111',
  '1302 1041 4101', '1410 1023 4011', '2202 2121 2121', '3012 1221 2211',
  '3201 1230 2013', '4110 1014 1320'
].map(s => s.split(' '));
const variables = [...new Set(rows.flatMap(row => row.slice(1)))];
console.log('variables in one group', variables.length);
for (const [u] of rows) {
  const pairs = [];
  for (const v of variables) for (const w of variables)
    if (v <= w && [...'6444'].every((t, i) => +u[i] + +v[i] + +w[i] === +t)) pairs.push([v, w]);
  console.log(u, pairs);
}

// Lex-capped growth. In degree j the largest degree-i divisor of a word
// is obtained by filling the earliest coordinates first.
function G(j, i, k, n = 6) {
  const standard = new Set();
  for (const w of words(n, i)) {
    if (standard.size === k) break;
    standard.add(w.join(''));
  }
  let count = 0;
  for (const w of words(n, j)) {
    let r = i, d = '';
    for (const x of w) {
      const t = Math.min(r, x);
      d += t;
      r -= t;
    }
    if (standard.has(d)) count++;
  }
  return count;
}
for (const args of [[12,6,67], [14,6,67], [16,6,67], [10,8,64], [10,8,58], [12,8,67],
                    [10,6,15], [12,6,68], [14,6,68], [16,6,68]]) console.log(args, G(...args));
const hyperplane = [];
for (let z6 = 1, z5 = 0; z6 <= 18; z6++) {
  while (G(6, 5, z5, 5) < z6) z5++;
  hyperplane.push(z6 + z5 - G(7, 6, z6, 5) - G(8, 6, z6, 5));
}
console.log('hyperplane gap', hyperplane);
