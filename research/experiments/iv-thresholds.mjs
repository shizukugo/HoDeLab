// Independent finite counts for EQ4/EQ5 and IR11. No simulation of a Hodge class.
import assert from 'node:assert/strict';
function box(caps, sum, a = [], out = []) {
  if (a.length === caps.length) {
    if (sum === 0) out.push(a.slice());
    return out;
  }
  const max = Math.min(caps[a.length], sum);
  for (let j = 0; j <= max; j++) {
    a.push(j);
    box(caps, sum - j, a, out);
    a.pop();
  }
  return out;
}
const count = (caps, d) => box(caps, d).length;
const six = Array(6).fill(4);
const first = box(six, 9).slice(0, 34);
const shadow = box(six, 6).filter(a => first.some(b => b.every((x, i) => x >= a[i])));
const hilbert = [count([4,4,4,4,2], 6), count([4,4,4,4,2], 3), count([4,4,4,3], 6), shadow.length];
assert.deepEqual(hilbert, [155,34,62,49]);
console.log('socle18 h6,h3; socle15 h6; 34-term 9-to-6 shadow:', hilbert.join(','));
const even = box(Array(6).fill(6), 6).filter(a => (a[0]+a[1]+a[2]) % 2 === 0);
const idx = [0,1,2,3,4,5];
const same = (i,j) => (i<3) === (j<3);
const number = f => even.filter(f).length;
let twoPairs = Infinity, onePair = Infinity, diagonal = Infinity, pure = Infinity;
for (const i of idx) for (const p of idx) if (i !== p) {
  const others = idx.filter(j => j !== i && j !== p);
  const inputs = even.filter(a => a[i]>=1 && a[i]<=4 && !a[p] && others.every(j=>a[j]<=3));
  for (const f of others) {
    // A nonzero linear coefficient at f loses at most one value per fixed tuple.
    const groups = new Set(inputs.map(a => others.filter(j=>j!==f).map(j=>a[j]).join(',')));
    onePair = Math.min(onePair, inputs.length - groups.size);
  }
  diagonal = Math.min(diagonal, inputs.filter(a=>a[i]===1).length);
  pure = Math.min(pure, number(a=>a[i]===1 && a[p]===1 && others.every(j=>a[j]<=3)));
  for (const j of others) for (const q of others) if (j !== q) {
    twoPairs = Math.min(twoPairs, number(a=>a.every((v,k)=> k===i || k===j ? v>=1 && v<=4 : k===p || k===q ? v<=1 : v<=3)));
  }
}
assert.equal(twoPairs, 39);
assert.ok(onePair>=12 && diagonal>=12 && pure>=12);
for (const k of idx) {
  const pool = even.filter(a=>a.every((v,j)=>v<=(j===k ? 1 : 3)));
  assert.equal(pool.filter(a=>a[k]===1).length, 50);
  assert.equal(pool.filter(a=>!a[k] && a.reduce((s,x,j)=>s+(same(j,k)?x:0),0)===2).length,36);
  for (const i of idx) for (const j of idx) if (i<j && i!==k && j!==k && same(i,j)) {
    const tuples = [2,3,4].map(t=>new Set(pool.filter(a=>a[i]+a[j]===t).map(a=>a.filter((_,r)=>r!==i && r!==j).join(','))).size);
    assert.deepEqual(tuples, [12,6,6]);
    assert.equal(pool.filter(a=>a[i]===3 && a[j]===3).length,1);
  }
}
console.log('IR11: two pairs >=39; varying unpaired column >=31; last stratum >=12');
