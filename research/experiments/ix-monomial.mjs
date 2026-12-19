// IX.23. Exhaust all subgroups of (Z/6)^6_{sum=0} up to coordinate permutations.
// No approximations, group database or random choices. Run: node ix-monomial.mjs
import assert from 'node:assert/strict';

const range = n => Array.from({length: n}, (_, i) => i);
const sum = a => a.reduce((s,x) => s+x, 0);
const dot = (a,b) => a.reduce((s,x,i) => s+x*b[i], 0);
function digits(x,p,n) {
  return Array.from({length:n}, () => {const d = x%p; x = (x-d)/p; return d;});
}
function encode(v,p) {
  let s = 0;
  for (let i=4; i>=0; i--) s = p*s + v[i]%p;
  return s; // sixth coordinate is determined by sum=0
}
const key = xs => xs.sort((a,b) => a-b).join(',');

// All RREF bases, the reduction of each vector modulo their row space, and
// the five adjacent transpositions on subspaces, separately for each prime.
function spaces(p) {
  const vectors = range(p**5).map(i => {
    const v = digits(i,p,5);
    return [...v,(p-sum(v)%p)%p];
  });
  const swaps = range(5).map(i => vectors.map(v => {
    const w = v.slice();
    [w[i],w[i+1]] = [w[i+1],w[i]];
    return encode(w,p);
  }));
  const ids = new Map(), out = [];
  for (let mask=0; mask<32; mask++) {
    const pivots = range(5).filter(i => mask>>i & 1);
    const free = [];
    for (const [i,c] of pivots.entries()) for (let j=c+1; j<5; j++) {
      if (!(mask>>j & 1)) free.push([i,j]);
    }
    for (let k=0; k<p**free.length; k++) {
      const rows = pivots.map(c => range(5).map(i => Number(i===c)));
      let z = k;
      for (const [i,j] of free) {rows[i][j] = z%p; z = Math.floor(z/p);}
      const q = new Uint8Array(vectors.length), members = [];
      for (let i=0; i<vectors.length; i++) {
        const w = vectors[i].slice(0,5);
        for (let j=0; j<pivots.length; j++) {
          const c = pivots[j], a = p-w[c];
          for (let l=c; l<5; l++) w[l] = (w[l]+a*rows[j][l])%p;
        }
        q[i] = encode(w,p);
        if (!q[i]) members.push(i);
      }
      assert.equal(members.length,p**rows.length);
      ids.set(key(members),out.length);
      out.push({base:rows.map(w => vectors[encode(w,p)]),q,members});
    }
  }
  assert.equal(ids.size,out.length);
  for (const s of out) s.next = swaps.map(t => {
    const id = ids.get(key(s.members.map(i => t[i])));
    assert.notEqual(id,undefined);
    return id;
  });
  return out;
}

// Over F2 and F3 a nonzero pivot is its own inverse.
function rank(rows,p) {
  const base = [];
  for (const {v} of rows) {
    const w = v.map(x => x%p);
    for (const [i,b] of base) {
      const c = p-w[i];
      for (let j=0; j<6; j++) w[j] = (w[j]+c*b[j])%p;
    }
    const i = w.findIndex(Boolean);
    if (i>=0) base.push([i,w.map(x => x*w[i]%p)]);
  }
  return base.length;
}

const W = [], other = [], age = [], support = [];
for (let i=0; i<6**6; i++) {
  const v = digits(i,6,6), n = sum(v);
  if (n>0 && n<6 && v.filter(x => !x).length>=2) age.push(v);
  if (n%6) continue;
  const row = {v,u:encode(v,2),t:encode(v,3)};
  if (n===6) support.push(row); // pure sixth powers give the zero row
  if (v.every(Boolean)) (n===18 ? W : other).push(row);
}
assert.deepEqual([W.length,other.length,age.length,support.length],[1751,854,455,456]);

function sieve(a,b) {
  const forbidden = new Uint8Array(32*243);
  for (const {u,t} of other) forbidden[a.q[u]*243+b.q[t]] = 1;
  const rows = support.filter(({u,t}) => !a.q[u] && !b.q[t]);
  const generated = rank(rows,2)===a.base.length && rank(rows,3)===b.base.length;
  const small = age.filter(v => a.base.every(w => dot(v,w)%2===0) && b.base.every(w => dot(v,w)%3===0));
  const basis = a.base.concat(b.base), pairs = [];
  for (let i=0; i<6; i++) for (let j=0; j<i; j++) {
    if (basis.every(v => v[i]===v[j])) pairs.push([i,j]);
  }
  let pure = 0;
  const left = [];
  for (const {v,u,t} of W) {
    if (forbidden[a.q[u]*243+b.q[t]]) continue;
    pure++;
    if (pairs.some(([i,j]) => v[i]!==v[j]) || small.some(z => !(dot(v,z)%6))) continue;
    left.push(v);
  }
  return {generated,pure,left,rows};
}

// Certify the shape without relying on which labelling the traversal chose.
function checkSplit(a,b,{pure,left,rows}) {
  assert.deepEqual([a.base.length,b.base.length,pure,left.length,rows.length],[4,2,144,144,14]);
  const I = range(6).filter(i => b.base.every(x => x[i]===x[0]));
  const J = range(6).filter(i => !I.includes(i));
  assert.equal(I.length,3);
  for (const block of [I,J]) {
    for (const x of a.base) assert.equal(sum(block.map(i => x[i]))%2,0);
    for (const x of b.base) assert.ok(block.every(i => x[i]===x[block[0]]));
    for (const x of left) assert.ok(['135','234'].includes(block.map(i => x[i]).sort().join('')));
  }
}

const A = spaces(2), B = spaces(3), n = B.length;
assert.deepEqual([A.length,n],[374,2664]);
const seen = new Uint8Array(A.length*n);
let orbits = 0, generated = 0, labelled = 0, withPure = 0, residual = 0, split = 0, splitLabels = 0;
for (let id=0; id<seen.length; id++) {
  if (seen[id]) continue;
  orbits++;
  const queue = [id];
  seen[id] = 1;
  for (const k of queue) {
    const a = A[Math.floor(k/n)], b = B[k%n];
    for (let i=0; i<5; i++) {
      const u = a.next[i]*n+b.next[i];
      if (!seen[u]) {queue.push(u); seen[u]=1;}
    }
  }
  const a = A[Math.floor(id/n)], b = B[id%n];
  const s = sieve(a,b);
  if (s.left.length) residual++;
  if (!s.generated) continue;
  generated++;
  labelled += queue.length;
  if (s.pure) withPure++;
  if (s.left.length) {
    checkSplit(a,b,s);
    split++;
    splitLabels += queue.length;
  }
}
assert.deepEqual([orbits,generated,labelled,withPure,residual,split,splitLabels],[3512,2269,639827,602,8,1,10]);
console.log({subgroups:seen.length,orbits,generated,labelled,withPure,residual,split,splitLabels});
