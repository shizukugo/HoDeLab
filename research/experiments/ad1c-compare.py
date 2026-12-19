"""AD.1c: does the full Q(sqrt-7) faithful scan reproduce the 209 faithful reductions found in AC.2?

Run (from the repo root, after ad1c-scan.g for FIELDNO 1):
    python3 research/experiments/ad1c-compare.py > research/experiments/ad1c-compare.out

Inputs: research/experiments/gap/ac2-reduced-1.txt.gz (AC.2: one record per reduced key [id, chi, classes]),
research/experiments/gap/ad1c-scan-1.out (CLASSMAP and DATUM lines) and research/experiments/gap/ad1c-scan-1.txt
(or its committed .gz; records, used only for their multiplication tables and character values).

Exact matching. Both runs number group elements by AsSSortedList(SmallGroup(id)); this is checked by comparing the
multiplication tables. An AC.2 record's witness tuple is mapped to conjugacy-class positions of the new run through
CLASSMAP; the product of the tuple is checked to be 1 and its elements to generate the group. AC.2 keys that differ
only in the character label (chi versus its complex conjugate) describe the same cover and the same branch datum, so a
datum is the pair (id, sorted class multiset); the scan enumerates each conjugate pair of characters once. The AC.2
character values are checked to be those of the scan's character or of its conjugate.
"""
import gzip, json, os, re
from collections import defaultdict

def records(text):
    text = text.replace('\\\n', '')
    return [json.loads(c) for c in re.split(r'\n(?=\{"field")', text.strip()) if c.strip()]

def lines(path, keys):
    txt = open(path).read().replace('\\\n', '')
    txt = re.sub(r'\n(?!(%s))' % '|'.join(keys), ' ', txt)
    return [l for l in txt.split('\n') if l.strip()]

def intlist(s):
    return [int(x) for x in re.findall(r'-?\d+', s)]

classmap, scan_data, realizable = {}, {}, set()
for l in lines('research/experiments/gap/ad1c-scan-1.out', ['CLASSMAP', 'DATUM', 'CHAR', 'TOTAL']):
    if l.startswith('CLASSMAP'):
        m = re.match(r'CLASSMAP id=\s*\[([^\]]*)\]\s*map=\s*\[(.*)\]', l)
        classmap[tuple(intlist(m.group(1)))] = intlist(m.group(2))
    elif l.startswith('DATUM'):
        m = re.match(r'DATUM id=\s*\[([^\]]*)\]\s*chi=\s*(\d+)\s*deg=\s*(\d+)\s*classes=\s*\[([^\]]*)\]\s*product_one=\s*(\d+)\s*generating=\s*(\d+)', l)
        gid = tuple(intlist(m.group(1)))
        key = (gid, tuple(sorted(intlist(m.group(4)))))
        scan_data[key] = int(m.group(6))
        if int(m.group(6)) > 0:
            realizable.add(key)

_scan = 'research/experiments/gap/ad1c-scan-1.txt'
scan_recs = records(open(_scan).read() if os.path.exists(_scan) else gzip.open(_scan + '.gz', 'rt').read())
mult_of, chi_of = {}, {}
for r in scan_recs:
    gid = tuple(r['id'])
    mult_of.setdefault(gid, r['mult'])
    chi_of.setdefault(gid, (r['chi_re'], r['chi_im']))

ac2 = records(gzip.open('research/experiments/gap/ac2-reduced-1.txt.gz', 'rt').read())
print('AC.2 reduced records (keys):', len(ac2))
found, missing, keys_by_datum = set(), [], defaultdict(list)
for k, r in enumerate(ac2):
    gid = tuple(r['id'])
    assert gid in mult_of, ('group of an AC.2 record not in the scan', gid)
    assert r['mult'] == mult_of[gid], ('element numbering differs', gid)
    mt = [[x - 1 for x in row] for row in r['mult']]
    n = len(mt)
    e = next(x for x in range(n) if all(mt[x][y] == y for y in range(n)))
    tup = [x - 1 for x in r['tuple']]
    prod = e
    for g in tup:
        prod = mt[prod][g]
    assert prod == e, ('AC.2 tuple product is not 1', k)
    gen, frontier = {e}, [e]
    while frontier:
        x = frontier.pop()
        for g in tup:
            y = mt[x][g]
            if y not in gen:
                gen.add(y); frontier.append(y)
    assert len(gen) == n, ('AC.2 tuple does not generate', k)
    cre, cim = chi_of[gid]
    same = r['chi_re'] == cre and r['chi_im'] == cim
    conj = r['chi_re'] == cre and r['chi_im'] == [[-a, b] for a, b in cim]
    assert same or conj, ('AC.2 character is neither the scan character nor its conjugate', k)
    M = tuple(sorted(classmap[gid][t] for t in tup))     # in the scan's class numbering
    key = (gid, M)
    keys_by_datum[key].append((r['chi'], 'same' if same else 'conjugate'))
    if key in realizable:
        found.add(key)
    else:
        missing.append((k, key))

print('distinct AC.2 data (id, class multiset), character label ignored:', len(keys_by_datum))
print('AC.2 data found among the scan\'s realizable data:', len(found))
print('MISSING (AC.2 datum not realizable in the scan):', len(missing))
for k, key in missing:
    print('  MISSING record', k, key)
twice = [key for key, v in keys_by_datum.items() if len(v) > 1]
print('AC.2 data that occur under both labels chi and conj(chi):', len(twice))
print('AC.2 keys whose class labels agree with the scan numbering:',
      sum(1 for r in ac2 if tuple(sorted(r['classes'])) == tuple(sorted(classmap[tuple(r['id'])][t - 1] for t in r['tuple']))))
per_group = defaultdict(lambda: [0, 0, 0])
for key in realizable:
    per_group[key[0]][0] += 1
    if key in found:
        per_group[key[0]][1] += 1
for key in keys_by_datum:
    per_group[key[0]][2] += 1
print('PER GROUP: id realizable_in_scan matched_by_AC2 AC2_data extra(scan only)')
for gid in sorted(per_group):
    a, b, c = per_group[gid]
    print('  GROUP', list(gid), a, b, c, a - b)
extra = sorted(realizable - found)
print('EXTRA (realizable in the scan, not an AC.2 reduction):', len(extra))
for gid, M in extra:
    print('  EXTRA', list(gid), list(M), 'generating=%d' % scan_data[(gid, M)])
