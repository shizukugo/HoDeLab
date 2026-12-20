"""AG.2 (Severn, hexagon:2610.00246v3) -- check (c), comparison step: the 51 rows recomputed from the group by
ag2-severn-rows.g (from the archive's generating words and character values only) against the printed
Appendix B (Tables 1 and 2, parsed by ag2-severn-table.py).

Run (from the repository root, after the GAP script; Python 3.9, standard library only; < 1 s):
    python3 research/experiments/ag2-severn-match.py > research/experiments/ag2-severn-match.out

Table 1: |H'|, m, q, s, h, d must agree exactly; the exponent multiset must agree up to multiplication by a unit
t of Z/m (Severn: exponents are 'defined up to (Z/m)^x and order').
Table 2: the coordinates are numbered in the certificate's (unreproducible) order of Irr(G), and each free
coordinate is the determinant for 'a chosen member tau of the pair'.  So the comparison is order-free:
the 44 printed columns (a(chi_i)_c)_{i=1..51}, c = 1..44, must coincide, as a multiset of vectors up to sign of
each column, with the 44 recomputed columns (<tau|H_i,chi_i> - <tau-bar|H_i,chi_i>)_i; the printed column 3 must
equal the recomputed column of rho exactly (sign included); and the 4 printed torsion columns c = 45..48, reduced
mod 2, must coincide as a multiset with the recomputed quaternionic columns mod 2.
"""
import importlib.util, json, re
from collections import Counter
from math import gcd

spec = importlib.util.spec_from_file_location('t', 'research/experiments/ag2-severn-table.py')
T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
t1 = T.parse_t1(); t2 = T.parse_t2()

rows = {}; colfree = []; colquat = []
for line in open('research/experiments/ag2-severn-rows.out'):
    mt = re.match(r'^ROW (\d+) n=(-?\d+) H=(\d+) m=(\d+) q=(\d+) s=(\d+) h=(\d+) d=(\S+) exps=(.*) \|H\|ok=(\w+) rho_on_gens_ok=(\w+) order_matches_archive=(\w+)$', line.strip())
    if mt:
        i = int(mt.group(1))
        rows[i] = dict(n=int(mt.group(2)), H=int(mt.group(3)), m=int(mt.group(4)), q=int(mt.group(5)), s=int(mt.group(6)),
                       h=int(mt.group(7)), d=None if mt.group(8) == '-' else int(mt.group(8)),
                       expo=Counter({a: k for a, k in json.loads(mt.group(9))}),
                       ok=(mt.group(10), mt.group(11), mt.group(12)) == ('true', 'true', 'true'))
    elif line.startswith('COLFREE'):
        _, dim, isrho, vec = line.split(' ', 3); colfree.append((int(dim), isrho == 'true', json.loads(vec)))
    elif line.startswith('COLQUAT'):
        _, dim, vec = line.split(' ', 2); colquat.append((int(dim), json.loads(vec)))

print('recomputed rows found: %d ; archive consistency flags all true: %s' % (len(rows), all(r['ok'] for r in rows.values())))
bad = []
for r in t1:
    g = rows.get(r['i'])
    if g is None: bad.append((r['i'], 'missing')); continue
    diffs = [k for k in ('n', 'H', 'm', 'q', 's', 'h', 'd') if g[k] != r[k]]
    m = r['m']
    units = [t for t in range(1, m) if gcd(t, m) == 1]
    if not any(Counter({(t * a) % m: k for a, k in g['expo'].items()}) == r['expo'] for t in units):
        diffs.append('exponents %s vs printed %s' % (dict(g['expo']), dict(r['expo'])))
    if diffs: bad.append((r['i'], diffs))
print('Table 1 (n, |H\'|, m, q, s, h, d, exponents up to (Z/m)^x): rows disagreeing with the recomputation: %s'
      % (bad if bad else 'none (all 51 agree)'))

N = len(t2)
printed = {c: [t2[i]['a'].get(c, 0) for i in range(N)] for c in range(1, 49)}
def norm(v):
    f = next((x for x in v if x != 0), 0)
    return tuple(-x for x in v) if f < 0 else tuple(v)
pf = Counter(norm(printed[c]) for c in range(1, 45))
rf = Counter(norm(v) for _, _, v in colfree)
print('free columns: printed 44, recomputed %d ; equal as multisets up to sign: %s' % (len(colfree), pf == rf))
print('  distinct printed free columns: %d (so the coordinate <-> pair matching is %s)'
      % (len(pf), 'forced' if len(pf) == 44 else 'not unique where columns repeat'))
rho_cols = [v for _, isr, v in colfree if isr]
print('printed column 3 equals the recomputed column of rho, sign included: %s' % (len(rho_cols) == 1 and rho_cols[0] == printed[3]))
pq = Counter(tuple(x % 2 for x in printed[c]) for c in range(45, 49))
rq = Counter(tuple(v) for _, v in colquat)
print('torsion columns 45..48 mod 2: equal as multisets to the recomputed quaternionic columns mod 2: %s' % (pq == rq))
# degrees attached to the printed coordinates through the matching (where the matching is forced)
deg = {}
for dim, isr, v in colfree: deg.setdefault(norm(v), []).append(dim)
print('dimension of the matched tau for printed coordinates 1..44: %s' % [deg.get(norm(printed[c])) for c in range(1, 45)])
