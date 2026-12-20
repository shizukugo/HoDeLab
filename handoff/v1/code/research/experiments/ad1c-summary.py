"""AD.1 close: the table by faithful quotient in research/notes/ad1-close.md, from committed outputs only.

Run (from the repo root, after the scans, ac2-disc runs and braid runs):
    python3 research/experiments/ad1c-summary.py > research/experiments/ad1c-summary.out

The ac2-disc runs (research/experiments/ac2-disc.py, unchanged since AC.2; each run starts with the Silaev self-test),
done on the uncompressed record files before they were gzipped (ac2-disc.py also accepts the .gz paths):
    python3 research/experiments/ac2-disc.py research/experiments/gap/ad1c-scan-1.txt > research/experiments/ad1c-disc-1.out
    python3 research/experiments/ac2-disc.py research/experiments/gap/ad1c-scan-2.txt > research/experiments/ad1c-disc-2.out
    python3 research/experiments/ac2-disc.py research/experiments/ad1c-components.txt > research/experiments/ad1c-disc-components.out
    python3 research/experiments/ac2-disc.py research/experiments/ad1c-components-c.txt > research/experiments/ad1c-disc-components-c.out

Reads: gap/ad1c-scan-{1,2}.out (CHAR, TOTAL), ad1c-disc-{1,2}.out (classes of one tuple per realizable datum),
ad1c-braid-c.out and ad1c-disc-components-c.out (all braid orbits, Q(sqrt-7)), gap/ad1c-denominators.out,
gap/ad1b-names.out (group names).
"""
import re
from collections import defaultdict

E = 'research/experiments/'

def joined(path, keys):
    txt = open(path).read().replace('\\\n', '')
    txt = re.sub(r'\n(?!(%s))' % '|'.join(keys), ' ', txt)
    return [l for l in txt.split('\n') if l.strip()]

def val(line, k):
    m = re.search(k + r'=\s*(\[[^\]]*\]|\S+)', line)
    return m.group(1) if m else None

def gid(s):
    return tuple(int(x) for x in re.findall(r'\d+', s))

names = {}
for l in joined(E + 'gap/ad1b-names.out', ['NAME']):
    names[gid(val(l, 'id'))] = re.search(r'structure=(.*?) center_order', l).group(1).strip()

chars = []          # (field, id, chi, deg, schur, certified, weil, realizable)
totals = []
for f in (1, 2):
    for l in joined(E + 'gap/ad1c-scan-%d.out' % f, ['CLASSMAP', 'DATUM', 'CHAR', 'TOTAL']):
        if l.startswith('CHAR'):
            chars.append(('Q(sqrt-7)' if f == 1 else 'Q(sqrt-2)', gid(val(l, 'id')), int(val(l, 'chi')),
                          int(val(l, 'deg')), int(val(l, 'wedderga_schur')), val(l, 'index1_certified_by_S') == 'true',
                          int(val(l, 'weil_data')), int(val(l, 'realizable'))))
        elif l.startswith('TOTAL'):
            totals.append(re.sub(r'\s+', ' ', l))

def disc_groups(path):
    out = {}
    for l in open(path):
        if l.startswith('GROUP'):
            out[(val(l, 'field'), gid(val(l, 'id')))] = (int(val(l, 'records')), int(val(l, 'split')),
                                                        int(val(l, 'nonsplit')), int(val(l, 'not_computed')))
        if l.startswith('SELFTEST'):
            selftest = l.strip()
    return out, selftest

data_cls = {}
for f in (1, 2):
    g, st = disc_groups(E + 'ad1c-disc-%d.out' % f)
    data_cls.update(g)
    print('SELFTEST(%s) %s' % (E + 'ad1c-disc-%d.out' % f, st))
comp_cls, st = disc_groups(E + 'ad1c-disc-components-c.out')
print('SELFTEST(%s) %s' % (E + 'ad1c-disc-components-c.out', st))
comps = defaultdict(int)
hist, multi, maxT = defaultdict(int), defaultdict(int), (0, None)
for l in open(E + 'ad1c-braid-c.out'):
    if l.startswith('GROUP'):
        comps[gid(val(l, 'id'))] = int(val(l, 'components'))
    if l.startswith('DATUM'):
        k, T, g = int(val(l, 'orbits')), int(val(l, 'nielsen_mod_inn')), gid(val(l, 'id'))
        hist[k] += 1
        if k > 1:
            multi[g] += 1
        if T > maxT[0]:
            maxT = (T, g)
print('ORBITS histogram (orbits per datum: number of data) %s; data with more than one orbit by group %s; '
      'largest Nielsen class mod Inn %d on %s' % (dict(sorted(hist.items())), {str(list(g)): v for g, v in sorted(multi.items())},
                                                  maxT[0], list(maxT[1])))
denoms = {}
for l in joined(E + 'gap/ad1c-denominators.out', ['DENOM']):
    denoms.setdefault(gid(val(l, 'id')), []).append((int(val(l, 'deg')), int(val(l, 'denom_e')), int(val(l, 'conductor_f'))))

for t in totals:
    print(t)
print('TABLE field | id | name | deg | characters | wedderga index | index 1 certified by S | Weil data | realizable | '
      'data split/nonsplit/not computed | braid orbits | orbits split/nonsplit | denom(e), conductor f')
agg = defaultdict(lambda: [0, 0, 0, None, None, None])
for fld, g, chi, deg, schur, cert, weil, real in chars:
    a = agg[(fld, g, deg)]
    a[0] += 1; a[1] += weil; a[2] += real; a[3] = schur; a[4] = cert
for (fld, g, deg), (nch, weil, real, schur, cert, _) in sorted(agg.items(), key=lambda x: (x[0][0], x[0][1])):
    rec, sp, ns, nc = data_cls.get((fld, g), (0, 0, 0, 0))
    c = comps.get(g)
    cc = comp_cls.get((fld, g))
    print('ROW %s | %s | %s | %d | %d | %d | %s | %d | %d | %d/%d/%d | %s | %s | %s' % (
        fld, list(g), names.get(g, '?'), deg, nch, schur, cert, weil, real, sp, ns, nc,
        c if c is not None else '-', '%d/%d' % (cc[1], cc[2]) if cc else '-', denoms.get(g, '-')))
tot = defaultdict(lambda: [0, 0, 0, 0, 0, 0, 0])
for (fld, g, deg), (nch, weil, real, schur, cert, _) in agg.items():
    rec, sp, ns, nc = data_cls.get((fld, g), (0, 0, 0, 0))
    t = tot[(fld, 'index 1 (certified by S)' if cert else 'index 2 (excluded)')]
    t[0] += nch; t[1] += weil; t[2] += real; t[3] += sp; t[4] += ns; t[5] += nc
    t[6] += comps.get(g, 0)
for (fld, kind), (nch, weil, real, sp, ns, nc, orb) in sorted(tot.items()):
    print('AGGREGATE %s %s: characters=%d weil_data=%d realizable=%d data split/nonsplit/not computed=%d/%d/%d braid_orbits=%d'
          % (fld, kind, nch, weil, real, sp, ns, nc, orb))

