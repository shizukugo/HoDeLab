"""AD.1 close: every connected family (braid orbit) of each realizable branch datum, for chosen groups.

Run (from the repo root, after ad1c-scan.g for FIELDNO 1):
    python3 research/experiments/ad1c-braid.py research/experiments/gap/ad1c-scan-1.txt "126,8" "168,11" "168,20" "21,1" "42,2" > research/experiments/ad1c-braid.out
    cc -O2 -o /tmp/ad1c-braid research/experiments/ad1c-braid.c
    python3 research/experiments/ad1c-braid.py --engine c --out research/experiments/ad1c-components-c.txt research/experiments/gap/ad1c-scan-1.txt "126,8" "168,11" "168,20" "21,1" "42,2" "168,42" > research/experiments/ad1c-braid-c.out
    gzip -9 research/experiments/ad1c-components.txt research/experiments/ad1c-components-c.txt   (committed as .txt.gz)
The scan records are committed gzipped; a missing .txt falls back to .txt.gz.
The C engine (research/experiments/ad1c-braid.c) runs the same algorithm; it is needed for PSL(3,2), whose Nielsen
classes have up to about 1.4 * 10^7 points modulo Inn. Default output file: research/experiments/ad1c-components.txt.

For a realizable datum (G, chi, class multiset M) with exact generating count N for one ordering of M (Moebius
inversion, ad1-lib.g), the Nielsen class Ni = {generating tuples (g_1..g_r), product 1, classes M in any order} has
N * (number of distinct orderings of M) elements, and Inn(G) = G/Z(G) acts on it freely (the centralizer of a
generating set is Z(G)). So Ni/Inn has exactly T = N * orderings / |G/Z| points. The braid group acts on Ni/Inn by
sigma_i: (.., g_i, g_{i+1}, ..) -> (.., g_{i+1}, g_{i+1}^-1 g_i g_{i+1}, ..); its orbits are the connected families
of covers with this branch datum (up to simultaneous conjugation). The script finds orbits by breadth-first search
from the scan's witness, then from random seeds outside the orbits found so far, and stops exactly when the orbits
cover all T points (it fails if they would exceed T). It writes one record per orbit (the orbit's first point as
witness) to research/experiments/ad1c-components.txt, for research/experiments/ac2-disc.py.
"""
import gzip, json, os, random, re, sys
from math import factorial
from collections import Counter

def records(path):
    if not os.path.exists(path) and os.path.exists(path + '.gz'):
        path = path + '.gz'
    opener = gzip.open if path.endswith('.gz') else open
    text = opener(path, 'rt').read().replace('\\\n', '')
    return [json.loads(c) for c in re.split(r'\n(?=\{"field")', text.strip()) if c.strip()]

def orbits_of(rec, rng):
    mt = [[x - 1 for x in row] for row in rec['mult']]
    n = len(mt)
    e = next(x for x in range(n) if all(mt[x][y] == y for y in range(n)))
    inv = [next(y for y in range(n) if mt[x][y] == e) for x in range(n)]
    conj = [[mt[inv[y]][mt[x][y]] for y in range(n)] for x in range(n)]     # conj[x][y] = y^-1 x y
    cls = [frozenset(conj[x]) for x in range(n)]
    centre = [z for z in range(n) if all(mt[z][x] == mt[x][z] for x in range(n))]
    mins = [min(cls[x]) for x in range(n)]
    to_min = [[y for y in range(n) if conj[x][y] == mins[x]] for x in range(n)]
    def canon(t):
        best = None
        for y in to_min[t[0]]:
            c = tuple(conj[x][y] for x in t)
            if best is None or c < best:
                best = c
        return best
    def generates(t):
        seen, frontier = {e}, [e]
        while frontier:
            x = frontier.pop()
            for g in t:
                y = mt[x][g]
                if y not in seen:
                    seen.add(y); frontier.append(y)
        return len(seen) == n
    witness = tuple(x - 1 for x in rec['tuple'])
    r = len(witness)
    prod = e
    for g in witness:
        prod = mt[prod][g]
    assert prod == e and generates(witness)
    mclasses = Counter(cls[g] for g in witness)
    orderings = factorial(r)
    for v in mclasses.values():
        orderings //= factorial(v)
    inn = n // len(centre)
    total = rec['generating_tuples'] * orderings
    assert total % inn == 0
    T = total // inn
    visited, orbits = set(), []
    def bfs(seed):
        start = canon(seed)
        if start in visited:
            return None
        visited.add(start)
        frontier, size = [start], 1
        while frontier:
            t = frontier.pop()
            for i in range(r - 1):
                u = t[:i] + (t[i + 1], conj[t[i]][t[i + 1]]) + t[i + 2:]
                c = canon(u)
                if c not in visited:
                    visited.add(c); frontier.append(c); size += 1
        if len(visited) > T:
            raise RuntimeError('orbits exceed the exact Nielsen count')
        return start, size
    orbits.append(bfs(witness))
    class_lists = [sorted(c) for c in mclasses.elements()]
    tries = 0
    while len(visited) < T:
        tries += 1
        order = class_lists[:]
        rng.shuffle(order)
        xs = [rng.choice(c) for c in order[:-1]]
        p = e
        for g in xs:
            p = mt[p][g]
        last = inv[p]
        if last not in order[-1]:
            continue
        t = tuple(xs + [last])
        if not generates(t):
            continue
        res = bfs(t)
        if res is not None:
            orbits.append(res)
    return T, orbits, tries

def orbits_c(rec, seed):
    import subprocess
    mt = [[x - 1 for x in row] for row in rec['mult']]
    n = len(mt)
    witness = [x - 1 for x in rec['tuple']]
    r = len(witness)
    e = next(x for x in range(n) if all(mt[x][y] == y for y in range(n)))
    inv = [next(y for y in range(n) if mt[x][y] == e) for x in range(n)]
    conj = [[mt[inv[y]][mt[x][y]] for y in range(n)] for x in range(n)]
    cls = [frozenset(conj[x]) for x in range(n)]
    centre = [z for z in range(n) if all(mt[z][x] == mt[x][z] for x in range(n))]
    mclasses = Counter(cls[g] for g in witness)
    orderings = factorial(r)
    for v in mclasses.values():
        orderings //= factorial(v)
    total = rec['generating_tuples'] * orderings
    inn = n // len(centre)
    assert total % inn == 0
    T = total // inn
    data = '%d %d %d %d\n' % (n, r, T, seed) + '\n'.join(' '.join(str(x) for x in row) for row in mt) + '\n' + \
           ' '.join(str(x) for x in witness) + '\n'
    res = subprocess.run(['/tmp/ad1c-braid'], input=data, capture_output=True, text=True, check=True)
    orbits, tries = [], None
    for line in res.stdout.splitlines():
        f = line.split()
        if f[0] == 'ORBIT':
            orbits.append((tuple(int(x) for x in f[2:]), int(f[1])))
        elif f[0] == 'DONE':
            assert int(f[1]) == len(orbits)
            tries = int(f[2])
    assert sum(sz for _, sz in orbits) == T
    return T, orbits, tries

if __name__ == '__main__':
    args = sys.argv[1:]
    engine, outpath = 'python', 'research/experiments/ad1c-components.txt'
    while args and args[0].startswith('--'):
        if args[0] == '--engine':
            engine = args[1]; args = args[2:]
        elif args[0] == '--out':
            outpath = args[1]; args = args[2:]
        else:
            raise SystemExit('unknown option ' + args[0])
    path, wanted = args[0], {tuple(int(x) for x in s.split(',')) for s in args[1:]}
    rng = random.Random(20261222)
    out = open(outpath, 'w')
    ndata = ncomp = 0
    per_group = Counter()
    for k, rec in enumerate(records(path)):
        gid = tuple(rec['id'])
        if gid not in wanted:
            continue
        if engine == 'c':
            T, orbits, tries = orbits_c(rec, 20261222 + k)
        else:
            T, orbits, tries = orbits_of(rec, rng)
        ndata += 1; ncomp += len(orbits); per_group[gid] += len(orbits)
        print('DATUM id=%s chi=%s classes=%s generating=%d nielsen_mod_inn=%d orbits=%d sizes=%s random_tries=%d'
              % (list(gid), rec['chi'], rec['classes'], rec['generating_tuples'], T, len(orbits),
                 [s for _, s in orbits], tries))
        sys.stdout.flush()
        for j, (rep, size) in enumerate(orbits):
            new = dict(rec)
            new['tuple'] = [x + 1 for x in rep]
            new['component'] = j + 1
            new['orbit_size'] = size
            new['nielsen_mod_inn'] = T
            out.write(json.dumps(new, separators=(', ', ': ')) + '\n')
    out.close()
    for gid in sorted(per_group):
        print('GROUP id=%s components=%d' % (list(gid), per_group[gid]))
    print('SUMMARY engine=%s data=%d components=%d' % (engine, ndata, ncomp))
