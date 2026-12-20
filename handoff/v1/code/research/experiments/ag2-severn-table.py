"""AG.2 (Severn, hexagon:2610.00246v3, draft 0.16, unrefereed; PDF retrieved 2026-12-19 from
https://hexagonmath.org/pdf/2610.00246v3 , text layer /tmp/severn.txt, sha256 774b061d...9f9b13) -- check (b):
internal consistency of Appendix B, Tables 1 and 2 (the 51 suppliers of Proposition 4.5).

Run (from the repository root; Python 3.9, standard library only; < 1 s):
    python3 research/experiments/ag2-severn-table.py > research/experiments/ag2-severn-table.out

The two tables are embedded below exactly as they appear in the text layer (lines 1474-1523 and
1535-1589 of /tmp/severn.txt, page headers removed; U+2212 minus signs kept).  If /tmp/severn.txt is present
the script confirms that every embedded line occurs verbatim in it.  If the certificate archive
(Zenodo 10.5281/zenodo.23549518, g32-certificates-v1.0.zip, retrieved 2026-12-20, unpacked to /tmp/ag/g32cert)
is present, the printed rows are also compared with its data file certificate/A/witness51.json
(data only; none of the archive's code is run).

Checks, for every row: h = 2q - 2 + s; s = number of exponents; 3 | m; m | |H'|; |H'| divides |G| = 155520;
d = gcd(m, exponents); admissibility (exponent a and m - a occur equally often, a = m/2 an even number of
times; h even and > 0); type U <=> s = 0; type S* <=> every exponent is m/2 with 4 | m.
Riemann-Hurwitz for C -> C/H' (g(C) = 505441): R = 1010880 - |H'|(2q - 2) must equal |H'| * sum over the
branch points of C/H' of (1 - 1/e) with e in {1, 2, 3}, i.e. 6R/|H'| = 4 F3 + 3 F2 with integers F3, F2 >= 0.
Global: 51 rows, sum |n_i| = 56, Table 2's n_i equal Table 1's, and sum_i n_i a(chi_i) = e_3 on the 44 free
coordinates and even on the coordinates 45..48 (exact integer addition).
"""
import re, os, json, hashlib
from math import gcd
from collections import Counter

TABLE1 = """\
1−1 155520 3 0 12 10 1 1 6,2 6 S
2−1 3456 6 108 12 226 3 3 12 S
3 1 4320 6 115 12 240 3 3 12 S
4 1 1728 3 221 108 548 1 1 54,2 54 S
5−1 486 3 905 288 2096 1 1 144,2 144 S
6 1 144 6 3505 12 7020 3 3 12 S
7 1 1944 3 229 96 552 1 1 48,2 48 S
8−1 648 6 685 288 1656 2 2 144,4 144 S
9−2 486 6 913 96 1920 2 2 48,4 48 S
10−3 486 6 913 384 2208 2 2 192,4 192 S
11−1 486 6 913 96 1920 2 2 48,4 48 S
12−2 486 6 913 384 2208 2 2 192,4 192 S
13−1 24 12 21025 72 42120 6 6 72 S∗
14−1 24 12 21025 72 42120 6 6 72 S∗
15−1 96 12 5257 18 10530 6 6 18 S∗
16 1 15 15 33697 0 67392 – – U
17−1 1296 6 339 144 820 2 2 72,4 72 S
18−1 36 6 14017 96 28128 3 3 96 S
19−1 1152 6 436 12 882 3 3 12 S
20 1 144 6 3397 324 7116 2 2 162,4 162 S
21 1 972 3 449 192 1088 1 1 96,2 96 S
22−1 576 6 871 0 1740 – – U
23 1 108 3 4385 432 9200 1 1 216,2 216 S
24−1 1152 6 430 36 894 3 3 36 S
25−1 576 6 871 12 1752 3 3 12 S
26−1 576 6 769 324 1860 2 2 162,4 162 S
27−1 486 3 913 96 1920 1 1 48,2 48 S
28−1 486 6 913 288 2112 2 2 144,4 144 S
29−1 486 3 913 384 2208 1 1 192,2 192 S
30−1 324 6 1537 48 3120 3 3 48 S
31 1 18 6 28057 96 56208 3 3 96 S
32−1 648 3 685 288 1656 1 1 144,2 144 S
33−1 432 3 989 108 2084 1 1 54,2 54 S
34−1 480 15 1045 0 2088 – – U
35−1 432 3 989 540 2516 1 1 270,2 270 S
36−1 384 6 1306 36 2646 3 3 36 S
37−1 144 6 3073 12 6156 3 3 12 S
38−1 144 3 3505 0 7008 – – U
39 1 144 6 3505 12 7020 3 3 12 S
40 1 144 3 3397 324 7116 1 1 162,2 162 S
41 1 54 6 9361 0 18720 – – U
42 1 576 3 769 324 1860 1 1 162,2 162 S
43−1 432 6 989 4 1980 3 3 4 S
44−1 432 3 989 108 2084 1 1 54,2 54 S
45−1 486 3 905 384 2192 1 1 192,2 192 S
46−2 432 6 1159 48 2364 3 3 48 S
47−1 432 3 989 432 2408 1 1 216,2 216 S
48−1 384 6 1306 0 2610 – – U
49−1 324 12 1369 288 3024 4 4 144,8 144 S
50 1 243 3 1825 576 4224 1 1 288,2 288 S
51−1 216 3 1979 1080 5036 1 1 540,2 540 S
"""

TABLE2 = """\
1−1 1:1
2−1 6:1, 31:1
3 1 8:1, 26:1
4 1 25:1, 40:1
5−1 2:1, 9:1, 23:−1, 27:1
6 1 36:1, 37:1, 39:−1, 46:1
7 1 1:1, 6:1, 7:1, 12:1, 22:1, 26:1
8−1 13:1, 22:1, 26:1, 34:1, 35:1, 44:1
9−2 19:1, 28:1, 37:1, 38:1, 42:1, 43:1
10−3 17:1, 29:1, 38:1, 39:1, 42:1, 43:1
11−1 3:1, 16:1, 18:1, 28:1, 37:2, 38:1, 39:1
12−2 4:1, 16:1, 20:1, 29:1, 37:1, 38:1, 39:2
13−1 2:−1, 3:1, 4:−1, 15:−1, 17:−1, 19:1, 27:−3, 28:3, 29:−3, 36:2, 37:2,
39:−2, 46:1
14−1 2:−1, 3:−1, 15:−1, 16:−1, 17:1, 18:2, 20:2, 27:−3, 28:−3, 36:2,
37:−1, 39:1, 42:−2, 43:2, 46:1
15−1 16:1, 17:1, 18:1, 19:1, 20:1, 28:2, 29:2, 37:4, 38:4, 39:4, 42:4, 43:5
16 1 3:1, 4:1, 6:1, 7:1, 8:1, 10:2, 11:2, 12:3, 13:3, 16:4, 17:4, 18:4, 19:4,
20:4, 21:4, 22:5, 24:6, 25:6, 26:6, 28:7, 29:7, 31:8, 32:8, 34:9, 35:9,
37:12, 38:12, 39:12, 40:12, 41:13, 42:13, 43:16, 44:16
17−1 13:1, 22:1, 44:1
18−1 5:−1, 23:1, 30:−1
19−1 7:1, 25:1, 32:1, 40:1
20 1 9:1, 23:−1, 30:−1, 33:−1
21 1 10:1, 12:1, 22:1, 24:1, 44:1
22−1 21:1, 22:1, 41:1, 44:2
23 1 9:1, 23:−2, 30:−1, 33:−1
24−1 6:1, 7:1, 13:1, 26:1, 31:1, 32:1
25−1 12:1, 21:1, 26:1, 40:1, 41:1, 44:1
26−1 10:1, 24:1, 32:1, 34:1, 41:1, 44:1
27−1 25:1, 31:1, 35:1, 40:1, 41:1, 44:1
28−1 15:1, 27:1, 36:−1, 46:1, 47:1, 48:1
29−1 24:1, 32:1, 34:1, 40:1, 41:1, 44:1
30−1 2:1, 3:−1, 4:1, 27:1, 28:−1, 29:1
31 1 5:−1, 23:1, 30:−1, 45:1, 46:1, 48:1
32−1 1:1, 12:1, 21:1, 22:1, 26:1, 34:1, 35:1, 40:1
33−1 11:1, 25:2, 31:1, 35:1, 40:1, 41:1, 44:1
34−1 12:1, 21:1, 22:1, 24:1, 25:1, 40:1, 41:1, 44:1
35−1 13:1, 22:1, 24:1, 34:1, 35:1, 40:2, 44:1
36−1 26:1, 31:1, 32:1, 34:1, 35:1, 40:1, 41:1, 44:1
37−1 3:−1, 19:−1, 36:−1, 37:−1, 38:−1, 42:1, 43:1, 46:1
38−1 7:1, 8:−1, 12:1, 21:−1, 23:−1, 24:1, 32:1, 41:−1
39 1 4:1, 17:1, 36:−1, 38:1, 39:1, 42:−1, 43:−1, 46:1
40 1 1:1, 13:1, 21:1, 22:1, 23:−1, 24:−1, 26:1, 40:−1
41 1 4:1, 16:1, 17:−1, 20:1, 37:1, 39:1, 42:−1, 43:−1
42 1 7:1, 8:1, 12:1, 21:1, 24:2, 32:1, 40:1, 41:1
43−1 3:1, 16:1, 19:1, 28:2, 37:2, 38:1, 42:1
44−1 8:1, 11:1, 21:1, 25:1, 31:1, 35:1, 41:2, 44:1
45−1 4:1, 10:1, 12:1, 22:1, 24:1, 29:1, 37:1, 39:1, 44:1
46−2 8:1, 26:2, 31:1, 32:1, 34:1, 35:1, 40:1, 41:1
47−1 8:1, 10:1, 21:1, 24:1, 32:1, 34:1, 41:2, 44:1
48−1 12:1, 21:1, 22:1, 24:1, 25:1, 40:1, 41:1, 44:2
49−1 16:1, 28:1, 29:1, 37:1, 38:1, 39:1, 42:2, 43:1
50 1 15:−1, 23:1, 27:−1, 30:1, 33:1, 36:1, 46:1, 47:1, 48:1
51−1 9:1, 23:−1, 27:2, 30:−1, 33:−1, 36:−1, 45:1, 48:1
"""
MINUS = '\u2212'
ORDER_G = 155520
GENUS_C = 505441

def toint(s): return int(s.replace(MINUS, '-'))

def parse_t1():
    rows = []
    pat = re.compile(r'^(\d+)(?:' + MINUS + r'(\d+)| (\d+)) (\d+) (\d+) (\d+) (\d+) (\d+) (.*) (S∗|S|U)$')
    for line in TABLE1.splitlines():
        mt = pat.match(line); assert mt, line
        i = int(mt.group(1)); n = -int(mt.group(2)) if mt.group(2) else int(mt.group(3))
        H, m, q, s, h = (int(mt.group(k)) for k in range(4, 9))
        rest = mt.group(9).split(' ', 1); typ = mt.group(10)
        if typ == 'U':
            assert mt.group(9) == '– –'; d = None; expo = Counter()
        else:
            d = int(rest[0]); expo = Counter()
            for part in rest[1].split(','):
                a, k = part.split(); expo[int(a)] += int(k)
        rows.append(dict(i=i, n=n, H=H, m=m, q=q, s=s, h=h, d=d, expo=expo, type=typ))
    return rows

def parse_t2():
    rows = []; cur = None
    start = re.compile(r'^(\d+)(?:' + MINUS + r'(\d+)| (\d+)) (\d+:.*)$')
    for line in TABLE2.splitlines():
        mt = start.match(line)
        if mt and ':' not in line.split()[0]:
            i = int(mt.group(1)); n = -int(mt.group(2)) if mt.group(2) else int(mt.group(3))
            cur = dict(i=i, n=n, text=mt.group(4)); rows.append(cur)
        else:
            assert re.match(r'^\d+:', line), line
            cur['text'] += ' ' + line
    for r in rows:
        vec = {}
        for ent in r['text'].split(','):
            ent = ent.strip()
            if not ent: continue
            c, v = ent.split(':'); c = int(c); assert c not in vec; vec[c] = toint(v)
        r['a'] = vec
    return rows

def main():
    out = print
    if os.path.exists('/tmp/severn.txt'):
        txt = open('/tmp/severn.txt', encoding='utf-8', errors='replace').read()
        out('/tmp/severn.txt sha256', hashlib.sha256(open('/tmp/severn.txt', 'rb').read()).hexdigest())
        lines = set(txt.splitlines())
        miss = [l for l in TABLE1.splitlines() + TABLE2.splitlines() if l not in lines]
        out('embedded table lines found verbatim in the text layer:', len(miss) == 0, '(missing: %d)' % len(miss))
    else:
        out('/tmp/severn.txt not present: embedded tables not re-compared with the text layer')
    t1 = parse_t1(); t2 = parse_t2()
    out('Table 1 rows parsed: %d, indices 1..51 in order: %s' % (len(t1), [r['i'] for r in t1] == list(range(1, 52))))
    out('Table 2 rows parsed: %d, indices 1..51 in order: %s' % (len(t2), [r['i'] for r in t2] == list(range(1, 52))))
    out('n_i agree between Table 1 and Table 2: %s' % all(a['n'] == b['n'] for a, b in zip(t1, t2)))
    out('sum |n_i| = %d ; sum n_i = %d ; n-values %s' % (sum(abs(r['n']) for r in t1), sum(r['n'] for r in t1),
                                                        sorted(Counter(r['n'] for r in t1).items())))
    out('m-values: %s ; 3 | m for every row: %s' % (sorted(Counter(r['m'] for r in t1).items()),
                                                  all(r['m'] % 3 == 0 for r in t1)))
    out('type counts: %s' % sorted(Counter(r['type'] for r in t1).items()))
    bad = []
    out('\n  i   n    |H|   m      q    s      h  d   exponents        checks')
    for r in t1:
        m, q, s, h, H, e = r['m'], r['q'], r['s'], r['h'], r['H'], r['expo']
        c = {}
        c['h=2q-2+s'] = (h == 2*q - 2 + s)
        c['s=#exp'] = (s == sum(e.values()))
        c['m|H'] = (H % m == 0)
        c['H|G'] = (ORDER_G % H == 0)
        c['exp in 1..m-1'] = all(0 < a < m for a in e)
        if r['type'] != 'U':
            g = m
            for a in e: g = gcd(g, a)
            c['d=gcd'] = (r['d'] == g)
        c['simple'] = all(e[a] == e[m - a] for a in e) and (m % 2 == 1 or e[m // 2] % 2 == 0)
        c['h even>0'] = (h > 0 and h % 2 == 0)
        c['U<=>s=0'] = ((r['type'] == 'U') == (s == 0))
        c['S*<=>all m/2,4|m'] = ((r['type'] == 'S∗') == (s > 0 and m % 4 == 0 and set(e) == {m // 2}))
        R = 2*GENUS_C - 2 - H*(2*q - 2)
        X = 6*R
        ok_rh = R >= 0 and X % H == 0 and any((X // H - 3*f2) >= 0 and (X // H - 3*f2) % 4 == 0 for f2 in range(0, X // H // 3 + 1)) if X % H == 0 else False
        c['RH(C->C/H)'] = ok_rh
        fails = [k for k, v in c.items() if not v]
        if fails: bad.append((r['i'], fails))
        ex = ','.join('%d^%d' % (a, k) for a, k in sorted(e.items())) or '-'
        out('%3d %3d %6d %3d %6d %4d %6d %2s   %-16s %s' % (r['i'], r['n'], H, m, q, s, h, r['d'] if r['d'] else '-', ex,
                                                         'all ok' if not fails else 'FAIL ' + str(fails)))
    out('\nrows failing any Table 1 check: %s' % (bad if bad else 'none'))
    # Table 2 identity
    tot = Counter()
    for r1, r2 in zip(t1, t2):
        for c, v in r2['a'].items(): tot[c] += r1['n'] * v
    coords = sorted(set(c for r in t2 for c in r['a']))
    out('coordinates used in Table 2: min %d max %d, count %d' % (min(coords), max(coords), len(coords)))
    free = {c: tot[c] for c in range(1, 45) if tot[c] != 0}
    quat = {c: tot[c] for c in range(45, 49)}
    out('sum_i n_i a(chi_i): nonzero free coordinates (1..44): %s' % free)
    out('sum_i n_i a(chi_i): coordinates 45..48 (integer sums): %s ; all even: %s' % (quat, all(v % 2 == 0 for v in quat.values())))
    out('identity e_rho = e_3 holds (free part = e_3, torsion part even): %s' % (free == {3: 1} and all(v % 2 == 0 for v in quat.values())))
    # comparison with the certificate archive's data file
    wpath = '/tmp/ag/g32cert/g32-certificates/certificate/A/witness51.json'
    if os.path.exists(wpath):
        out('\nwitness51.json sha256 %s' % hashlib.sha256(open(wpath, 'rb').read()).hexdigest())
        W = json.load(open(wpath)); rows = W['rows']
        out('archive: rows %d, rho_pair_index %s, pairs listed %d, quat listed %s'
            % (len(rows), W['rho_pair_index'], len(json.loads(W['pairs'].replace(' ', ''))), W['quat']))
        mism = []
        for r1, r2, w in zip(t1, t2, rows):
            alpha = Counter({a: k for a, k in json.loads(w['alpha'].replace(' ', '')) if a != 0})
            avec = json.loads(w['a'].replace(' ', ''))
            asp = {k + 1: v for k, v in enumerate(avec) if v != 0}
            # torsion coordinates: compare mod 2
            a2 = {k: v for k, v in r2['a'].items()}
            same_a = ({k: v for k, v in asp.items() if k <= 44} == {k: v for k, v in a2.items() if k <= 44} and
                      {k for k, v in asp.items() if k > 44 and v % 2} == {k for k, v in a2.items() if k > 44 and v % 2})
            same = (w['pos'] == r1['i'] and w['n'] == r1['n'] and w['Hsize'] == r1['H'] and w['o'] == r1['m'] and
                    w['q'] == r1['q'] and w['s'] == r1['s'] and w['h'] == r1['h'] and
                    (w['d'] == r1['d'] or r1['d'] is None) and alpha == r1['expo'] and same_a)
            if not same: mism.append(r1['i'])
        out('paper Tables 1-2 agree with witness51.json row by row (n, |H|, m, q, s, h, d, exponents, a(chi)): %s'
            % ('all 51 rows' if not mism else 'MISMATCH rows %s' % mism))
    else:
        out('\ncertificate archive not present at %s: paper-vs-archive comparison skipped' % wpath)

if __name__ == '__main__':
    main()
