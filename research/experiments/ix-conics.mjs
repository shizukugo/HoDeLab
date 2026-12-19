// Optional independent enumeration for ix-conics.md. Node 18+.
// node ix-conics.mjs [directory-containing-trans8.grp-through-trans12.grp]
// No GAP installation or third-party dependency. The elementary proof does not need this list.
import { createHash } from 'node:crypto';
import { readFile } from 'node:fs/promises';
import { join } from 'node:path';

const pinned = '165fc21ff497b24b7a5975582b331e6692ba04f1';
const inputs = [
  [8, 50, '10e680dab894370ae8e9cb4a556f621779cbdee5b57740cf289c751d3caf8563'],
  [9, 34, '0d450443c125a9689c4836c82f450ead0c4b8a307da363279eddaa38ffaeb3bf'],
  [10, 45, 'e7d8189cac31fa4f5a0f830234080fbddf0d741ca27921ffc7946c24b22f51d0'],
  [11, 8, '09fba5ca635a554a19ac8a45f751ffcfb9752295a41792acc5b1bebad19ce621'],
  [12, 301, '8661c218ff24ffe448ab4967d32bdb43a8d256b33ee86217e64cca7736ad17fa'],
];
const id = Array.from({length:12}, (_,i) => i);
const compose = (g,h) => h.map(x => g[x]);
function inverse(g) {
  const h = [];
  g.forEach((j,i) => { h[j]=i; });
  return h;
}
function parseGenerators(s,d) {
  // String between the outermost '(' and ')' of each GAP group record;
  // adjacent cycles are juxtaposed within a generator, '),(' separates generators.
  return s.split('),(').map(word => {
    const g = id.slice();
    for (const c of word.split(')(')) {
      const a = c.split(',').map(x => Number(x)-1);
      a.forEach((v,i) => { g[v] = a[(i+1)%a.length]; });
    }
    if (String([...g].sort((a,b)=>a-b)) !== String(id) || g.slice(d).some((x,i)=>x!==i+d))
      throw Error('Invalid permutation');
    return g;
  });
}
function hasDeck(gs,d) {
  // Test every nonidentity possible image of letter 0 in a G-set automorphism.
  for (let v=1; v<d; v++) {
    const f=[v], queue=[0]; let ok=true;
    for (let j=0; j<queue.length && ok; j++) for (const g of gs) {
      const x=queue[j], y=g[x], fy=g[f[x]];
      if (f[y]===undefined) { f[y]=fy; queue.push(y); }
      else if (f[y]!==fy) { ok=false; break; }
    }
    if (ok) {
      if (queue.length!==d || new Set(f).size!==d) throw Error('Not a transitive automorphism');
      return true;
    }
  }
  return false;
}
function addRow(basis, x) {
  // The first leading bit not cleared by earlier rows is a new pivot.
  for (const r of basis) x=Math.min(x,x^r);
  if (x) basis.push(x);
}
function adjacency(g) {
  const h=inverse(g);
  return g.map((v,i) => (1<<v) ^ (1<<h[i]));
}
function screen(gs) {
  // Actual even subspace modulo the all-ones word. Keeping that word in
  // the lift adds one to the rank. e_i+e_11, 0<=i<11, span the even subspace.
  const basis=[(1<<12)-1], queue=[id], seen=new Set([String(id)]), invgs=gs.map(inverse);
  for (let i=0; i<queue.length; i++) {
    const p=queue[i], a=adjacency(p);
    for (let j=0; j<gs.length; j++) {
      const h=gs[j], b=adjacency(compose(compose(h,p),invgs[j])), z=a[11]^b[11];
      for (let x=0; x<11; x++) addRow(basis,a[x]^b[x]^z);
      if (basis.length>5) return null;
      const next=compose(p,h), key=String(next);
      if (!seen.has(key)) { seen.add(key); queue.push(next); }
    }
  }
  return {order:queue.length, w:basis.length-1};
}
for (const [d,count,sha] of inputs) {
  const name=`trans${d}.grp`;
  let raw;
  if (process.argv[2]) raw=await readFile(join(process.argv[2],name));
  else {
    const r=await fetch(`https://raw.githubusercontent.com/hulpke/transgrp/${pinned}/data/${name}`);
    if (!r.ok) throw Error(`Download failed: ${r.status}`);
    raw=Buffer.from(await r.arrayBuffer());
  }
  if (createHash('sha256').update(raw).digest('hex')!==sha) throw Error(`Wrong input: ${name}`);
  const records=[...raw.toString('utf8').replace(/\s/g,'').matchAll(/\[\(([0-9(),]+)\),"([^"]*)"\]/g)];
  if (records.length!==count) throw Error(`Record count: ${name}`);
  let noDeck=0; const survivors=[];
  for (let i=0; i<records.length; i++) {
    const gs=parseGenerators(records[i][1],d), orbit=new Set([0]);
    for (const x of orbit) for (const g of gs) orbit.add(g[x]);
    if (orbit.size!==d) throw Error('Not transitive');
    if (hasDeck(gs,d)) continue;
    noDeck++;
    const r=screen(gs);
    if (r) survivors.push([`${d}T${i+1}`,r.order,r.w]);
  }
  console.log(JSON.stringify({d,count,noDeck,survivors}));
}
