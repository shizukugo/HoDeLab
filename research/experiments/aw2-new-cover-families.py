#!/usr/bin/env python3
"""AW-2: exact bounded search for Galois-cover families with SU(n,n)-isotypic VHS (n = 3 sixfold, 9-dim
domain; n = 4 eightfold, 16-dim domain) over imaginary quadratic K = Q(sqrt(-e)).

Setting (Chevalley-Weil / Eichler trace).  G finite, Galois cover Y -> X of a genus-g0 curve branched at
t_1..t_N with local monodromy g_i in class C_i.  rho irreducible of degree d; for g in C with eigenvalues
exp(2 pi i a), a in [0,1):
    c(C) = d - dim rho^g           (codimension of the fixed space)
    s(C) = sum_{a != 0} (1 - a)     (Eichler contribution)
  multiplicity of rho in H^{1,0}:  p = (g0 - 1) d + sum s_i   (+1 if rho trivial; never here)
  multiplicity of rho in H^1:      p + q = (2 g0 - 2) d + sum c_i.
  (Swapping rho <-> rhobar swaps p, q; the unordered pair is convention-free.)
Branch points with c = 0 do not enter the rho-local system and are excluded (effective points).
Weil type over K = Q(chi) (degree 2, "descent-free"): p = q = n, i.e. sum c = 2(1-g0)d + 2n,
  sum s = (1-g0)d + n.  Family moduli dim 3 g0 - 3 + N; period domain dim n^2.
Quartic or larger Q(chi) (field descent / CM type) is NOT searched here: only Q(chi) = K exactly.
Characters are deduplicated up to complex conjugation of their multiset of class data (c, s).

Groups: base character tables from the GAP character-table library (list NAMES, incl. real reflection groups
W(F4), W(E6) = U4(2).2, W(E7) = 2 x S6(2), W(E8) = 2.O8+(2).2 and imprimitive G(k,1,r) = C_k wr S_r), times
a cyclic centre C_k (k in TWISTS), characters chi (x) lambda_a.  Direct-product data are computed in Python
from the base table: eigenvalue fractions shift by a b / k on (g, z^b); field of chi (x) lambda_a and the
imaginary quadratic subfield are computed in GAP.  Product-one counts factor: n_{GxC_k} = n_G * [sum b_i = 0 mod k].
Generation of G by the tuple is NOT checked (necessary condition only).  Schur index NOT checked.
Exact arithmetic only (Fractions, GAP cyclotomics).
"""
import os, sys, subprocess, time, hashlib
from fractions import Fraction as Fr
from math import gcd

T0 = time.time()
GAP = os.environ.get('GAP', os.path.expanduser('~/opt/gap-4.14.0/gap'))

def gap_run(code, tag):
    p = subprocess.run([GAP, '-q', '-o', '8g', '--quitonbreak'], input=code, capture_output=True, text=True,
                       timeout=400)
    out = p.stdout
    assert p.returncode == 0, (tag, p.stderr[-2000:], out[-2000:])
    assert 'Error' not in out and 'Syntax' not in out, (tag, out[-3000:])
    assert ('%s DONE' % tag) in out, (tag, out[-2000:])
    return out

# ---------------------------------------------------------------- search bounds (explicit)
NAMES = ["A5", "2.A5", "A6", "2.A6", "3.A6", "6.A6", "A7", "2.A7", "3.A7", "6.A7", "A8", "2.A8", "A9", "2.A9",
         "S5", "S6", "S7", "S8", "S9",
         "L2(7)", "2.L2(7)", "L2(8)", "L2(11)", "2.L2(11)", "L2(13)", "2.L2(13)", "L2(16)", "L2(17)",
         "2.L2(17)", "L2(19)", "2.L2(19)", "L2(25)", "2.L2(25)", "L3(3)", "U3(3)", "U3(4)", "U3(5)", "3.U3(5)",
         "L3(4)", "2.L3(4)", "3.L3(4)", "4_1.L3(4)", "4_2.L3(4)", "6.L3(4)", "12_1.L3(4)", "12_2.L3(4)",
         "U4(2)", "2.U4(2)", "U4(2).2", "2.U4(2).2", "3_1.U4(3)", "6_1.U4(3).2_2", "S6(2)", "2.S6(2)",
         "W(F4)", "2.O8+(2).2",
         "M11", "M12", "2.M12", "M22", "2.M22", "3.M22", "6.M22", "J2", "2.J2", "J3", "3.J3",
         "U5(2)", "S4(4)", "G2(3)", "3.G2(3)"]
TWISTS = [1, 2, 3, 4, 6, 8, 12]       # direct product with cyclic C_k
WREATH = [(3, r) for r in range(2, 7)] + [(4, r) for r in range(2, 7)] + [(6, r) for r in range(2, 5)]
DMAX = 40                            # degree bound on rho

GAP_SCAN = r'''
SetPrintFormattingStatus("*stdout*", false);
names := %s; twists := %s; wreath := %s; DMAX := %d;
sqf := function(n) return ForAll(Collected(Factors(n)), p -> p[2] = 1); end;
emit := function(label, t)
  local ords, irr, j, chi, k, a, vals, F, deg, N, es, e, tau, hits, i, ev, z;
  ords := OrdersClassRepresentatives(t); irr := Irr(t);
  N := Lcm(Exponent(t), Lcm(twists));
  Print("TABLE|", label, "|", NrConjugacyClasses(t), "|", Size(t), "|", ords, "\n");
  for j in [1..Length(irr)] do
    chi := irr[j];
    if chi[1] > DMAX then continue; fi;
    hits := [];
    for k in twists do for a in [0..k-1] do
      if k > 1 and Gcd(a, k) <> 1 then continue; fi;   # a with gcd > 1 is covered by a smaller k
      z := E(k)^a;
      vals := Concatenation(List([0..k-1], b -> List(chi, x -> x * z^b)));
      if ForAll(vals, x -> x = GaloisCyc(x, -1)) then continue; fi;
      F := Field(Rationals, vals); deg := Dimension(F);
      if deg <> 2 then continue; fi;
      e := First(DivisorsInt(4 * Conductor(vals)), e -> sqf(e) and ER(-e) in F);
      Add(hits, [k, a, deg, e, Conductor(vals), 1]);
    od; od;
    if hits = [] then continue; fi;
    Print("CHI|", j, "|", chi[1], "\n");
    for k in hits do Print("TW|", k[1], "|", k[2], "|", k[3], "|", k[4], "|", k[5], "|", k[6], "\n"); od;
    for i in [1..Length(ords)] do
      ev := EigenvaluesChar(t, chi, i);
      Print("CL|", i, "|", ords[i], "|", ev, "\n");
    od;
  od;
end;
for nm in names do
  t := CharacterTable(nm);
  if t = fail then Print("MISSING|", nm, "\n"); continue; fi;
  emit(nm, t);
od;
for w in wreath do
  t := CharacterTableWreathSymmetric(CharacterTable("Cyclic", w[1]), w[2]);
  emit(Concatenation("C", String(w[1]), "wrS", String(w[2])), t);
od;
Print("SCAN DONE\n");
'''

def gl(xs): return '[' + ','.join('"%s"' % x if isinstance(x, str) else str(x) for x in xs) + ']'
code = GAP_SCAN % (gl(NAMES), gl(TWISTS), '[' + ','.join('[%d,%d]' % w for w in WREATH) + ']', DMAX)
out = gap_run(code, 'SCAN')
print('[scan GAP: %.1fs]' % (time.time() - T0), file=sys.stderr)

# ---------------------------------------------------------------- parse
tables, chars, missing = {}, [], []
for ln in out.splitlines():
    f = ln.split('|')
    if f[0] == 'MISSING': missing.append(f[1])
    elif f[0] == 'TABLE':
        tab = f[1]; tables[tab] = (int(f[2]), int(f[3]))
    elif f[0] == 'CHI':
        cur = dict(table=tab, j=int(f[1]), d=int(f[2]), tw=[], cls=[]); chars.append(cur)
    elif f[0] == 'TW':
        cur['tw'].append(tuple(int(x) for x in f[1:7]))
    elif f[0] == 'CL':
        ev = [int(x) for x in f[3].strip('[] ').replace(' ', '').split(',')]
        m = int(f[2]); assert len(ev) == m and sum(ev) == cur['d']
        # eigenvalue E(m)^j has multiplicity ev[j-1], j = 1..m (j = m is eigenvalue 1)
        cur['cls'].append((int(f[1]), m, [(jj % m, ev[jj - 1]) for jj in range(1, m + 1) if ev[jj - 1]]))

def Kname(e): return 'Q(sqrt-%d)' % e if e > 1 else 'Q(i)'

def cs(fr, L):
    """fr: list of (x, mult), eigenvalue exp(2 pi i x / L), 0 <= x < L -> (c, s) with s a Fraction."""
    c = sum(mu for x, mu in fr if x)
    s = Fr(sum(mu * (L - x) for x, mu in fr if x), L)
    return c, s

def twisted_classes(ch, k, a):
    """effective classes (i, b) of G x C_k for chi (x) lambda_a: (i, b, element order, c, s)."""
    res = []
    for (i, m, fr) in ch['cls']:
        L = m * k // gcd(m, k)
        for b in range(k):
            if i == 1 and b == 0: continue
            sh = (a * b * (L // k)) % L
            c, s = cs([((x * (L // m) + sh) % L, mu) for x, mu in fr], L)
            if c == 0: continue
            kb = k // gcd(b, k)
            res.append((i, b, m * kb // gcd(m, kb), c, s))
    return res

# ---------------------------------------------------------------- DP: maximize N
def maxN(items, C, S, k):
    """items: list of (c, s, b) (c >= 1 int, s Fraction, b in Z/k the C_k-coordinate), unbounded multiplicity.
    Max #items with sum c = C, sum s = S, sum b = 0 mod k and gcd(k, b's) = 1 (the C_k-components of a
    product-one tuple must multiply to 1 and generate C_k, else the cover of the central factor is
    disconnected).  Layered DP over total c; state (scaled s, sum b mod k, gcd(k, b's)).  Exact pruning band
    min(s/c) * rem <= S - s_partial <= max(s/c) * rem (rem = remaining c), valid since every completion adds
    items with s/c in [min, max].  Returns (N, witness indices) or (None, None)."""
    L = S.denominator
    for c, s, b in items: L = L * s.denominator // gcd(L, s.denominator)
    uniq = {}
    for idx, (c, s, b) in enumerate(items): uniq.setdefault((c, int(s * L), b), idx)
    its = list(uniq.items())
    T = int(S * L); assert T == S * L
    rmin = min(Fr(s, c) for (c, s, b), _ in its); rmax = max(Fr(s, c) for (c, s, b), _ in its)
    by_c = {0: {(0, 0, k): (0, None, None)}}
    for tc in range(1, C + 1):
        rem = C - tc; lo = T - rmax * rem; hi = T - rmin * rem
        layer = {}
        for (c, s, b), idx in its:
            prev = by_c.get(tc - c)
            if not prev: continue
            for ps, (n, _, _) in prev.items():
                ns = (ps[0] + s, (ps[1] + b) % k, gcd(ps[2], b))
                if ns[0] < lo or ns[0] > hi: continue
                v = layer.get(ns)
                if v is None or v[0] < n + 1: layer[ns] = (n + 1, idx, ps)
        if layer: by_c[tc] = layer
    goal = (T, 0, 1)
    if C not in by_c or goal not in by_c[C]: return None, None
    n = by_c[C][goal][0]; wit = []; tc, ts = C, goal
    while tc > 0:
        _, idx, ps = by_c[tc][ts]; wit.append(idx); tc -= items[idx][0]; ts = ps
    assert len(wit) == n and sum(items[i][0] for i in wit) == C
    assert sum((items[i][1] for i in wit), Fr(0)) == S
    assert sum(items[i][2] for i in wit) % k == 0 and gcd(k, *[items[i][2] for i in wit]) == 1
    return n, wit

# sanity: y^3 = prod_{i=1}^{6}(x - t_i), chi of order 3, monodromy zeta_3 at each point: c = 1, s = 2/3:
# p = -1 + 6 * 2/3 = 3, p + q = -2 + 6 = 4; total over the two characters 4 = genus of the trigonal curve.
assert cs([(1, 1)], 3) == (1, Fr(2, 3)) and -1 + 6 * Fr(2, 3) == 3 and -2 + 6 == 4
# DP sanity on that datum: 12 points of zeta_3 with d = 1, n = 3: sum c = 8 = 2d + 2n needs 8 points, s = 16/3 != 4;
# mixing zeta_3 (s = 2/3) and zeta_3^2 (s = 1/3): 4 + 4 points give s = 4 = d + n, N = 8.
assert maxN([(1, Fr(2, 3), 0), (1, Fr(1, 3), 0)], 8, Fr(4), 1)[0] == 8
assert maxN([(1, Fr(2, 3), 0), (1, Fr(1, 3), 0)], 8, Fr(4), 2)[0] is None   # central part cannot generate C_2

VARIANTS = [('all', lambda r: True), ('nonrefl', lambda r: r[3] >= 2), ('invol', lambda r: r[2] == 2)]
rows, seen, ndp, nskip = [], set(), 0, 0
for ch in chars:
    d = ch['d']
    for (k, a, deg, e, cond, _) in ch['tw']:
        tcl = twisted_classes(ch, k, a)
        key = (ch['table'], e, d, tuple(sorted((r[3], r[4]) for r in tcl)))
        if key in seen: nskip += 1; continue
        seen.add(key); seen.add((ch['table'], e, d, tuple(sorted((r[3], r[3] - r[4]) for r in tcl))))   # rhobar: s -> c - s
        for n in (3, 4):
            C = 2 * d + 2 * n; pdim = n * n
            for vname, ok in VARIANTS:
                sel = [r for r in tcl if ok(r)]
                # PROVED prefilter: N <= C / min c, so skip if even that cannot give N - 3 >= pdim - 1.
                if not sel or C // min(r[3] for r in sel) - 3 < pdim - 1: continue
                ndp += 1
                N, wit = maxN([(r[3], r[4], r[1]) for r in sel], C, Fr(d + n), k)
                if N is None: continue
                rows.append(dict(ch=ch, k=k, a=a, deg=deg, e=e, n=n, v=vname, split=None, N=N,
                                 wit=sorted(sel[i] for i in wit), pdim=pdim))
print('[dp: %.1fs]' % (time.time() - T0), file=sys.stderr)

# ---------------------------------------------------------------- product-one structure constants
def excess(r): return r['N'] - 3 - r['pdim']
fbest = {}    # best DP row per (n, K, variant), any excess
for r in rows:
    kk = (r['n'], Kname(r['e']), r['v'])
    if kk not in fbest or excess(fbest[kk]) < excess(r): fbest[kk] = r
need = sorted(set((r['ch']['table'], tuple(sorted(w[0] for w in r['wit'])))
                  for r in rows if excess(r) >= -1 or r in fbest.values()))
GAP_SC = r'''
SetPrintFormattingStatus("*stdout*", false);
jobs := %s; cache := rec();
gett := function(lab)
  local p;
  p := PositionSublist(lab, "wrS");
  if lab{[1]} = "C" and p <> fail then
    return CharacterTableWreathSymmetric(CharacterTable("Cyclic", Int(lab{[2..p-1]})), Int(lab{[p+3..Length(lab)]}));
  fi;
  return CharacterTable(lab);
end;
for jb in jobs do
  if not IsBound(cache.(jb[1])) then cache.(jb[1]) := gett(jb[1]); fi;
  t := cache.(jb[1]);
  cnt := Sum(Irr(t), chi -> Product(jb[2], i -> chi[i]) / chi[1]^(Length(jb[2]) - 2))
         * Product(jb[2], i -> SizesConjugacyClasses(t)[i]) / Size(t);
  Print("SC|", jb[1], "|", jb[2], "|", cnt, "\n");
od;
Print("SC DONE\n");
'''
sc = {}
if need:
    jobs = '[' + ','.join('["%s",[%s]]' % (a, ','.join(map(str, b))) for a, b in need) + ']'
    for ln in gap_run(GAP_SC % jobs, 'SC').splitlines():
        f = ln.split('|')
        if f[0] == 'SC':
            key = (f[1], tuple(sorted(int(x) for x in f[2].strip('[] ').replace(' ', '').split(',') if x)))
            v = f[3].strip(); assert '/' not in v and 'E(' not in v, v
            sc[key] = int(v)
print('[sc: %.1fs]' % (time.time() - T0), file=sys.stderr)

def prod_one(r):
    """number of tuples (g_i) in the classes of the witness with product 1 (0 if central parts fail)."""
    if sum(w[1] for w in r['wit']) % r['k']: return 0
    return sc[(r['ch']['table'], tuple(sorted(w[0] for w in r['wit'])))]

# ---------------------------------------------------------------- report
def wstr(wit):
    cnt = {}
    for w in wit: cnt[(w[2], w[3])] = cnt.get((w[2], w[3]), 0) + 1
    return ' '.join('(%d,%d)x%d' % (o, c, m) for (o, c), m in sorted(cnt.items()))

def lcmM(wit):
    M = 1
    for w in wit: M = M * w[2] // gcd(M, w[2])
    return M

print('AW-2 exact cover-family search (bounded)')
print('base tables scanned:', len(tables), '; twists C_k, k in', TWISTS, '; wreath C_k wr S_r:', WREATH,
      '; deg rho <=', DMAX)
print('missing from CTblLib:', missing)
print('(char, twist) pairs with Q(chi) imaginary quadratic (descent-free):', sum(len(c['tw']) for c in chars))
fields = {}
for c in chars:
    for t in c['tw']: fields.setdefault(Kname(t[3]), set()).add((c['table'], c['d']))
print('fields occurring (K: #(table, deg) pairs; min deg):')
for K in sorted(fields, key=lambda x: (len(x), x)):
    print('  %s: %d; min d = %d' % (K, len(fields[K]), min(d for _, d in fields[K])))
print()
print('PROVED counting bounds (c >= 1 per effective point):')
print('  P^1 base: sum c = 2d + 2n, so N <= 2d + 2n (all), N <= d + n (nonreflection, c >= 2).')
print('  elliptic base: sum c = 2n, N <= 2n, moduli 1 + N <= 2n + 1; genus g0 >= 2: sum c = 2n - (2g0-2)d.')
for n in (3, 4):
    dmin_all = next(d for d in range(1, 99) if 2 * d + 2 * n - 3 >= n * n - 1)
    dmin_nr = next(d for d in range(1, 99) if d + n - 3 >= n * n - 1)
    print('  n=%d: hypersurface (N-3 >= %d) needs d >= %d (any classes), d >= %d (nonreflection); '
          'elliptic moduli <= %d < %d' % (n, n * n - 1, dmin_all, dmin_nr, 2 * n + 1, n * n - 1))
    assert 2 * n + 1 < n * n - 1
print()
print('DP runs:', ndp, '; duplicate (table, char-data) skipped:', nskip, '; rows with a p = q solution:', len(rows))
for r in rows:
    r['po'] = prod_one(r) if (r['ch']['table'], tuple(sorted(w[0] for w in r['wit']))) in sc else None
    assert r['po'] is None or r['po'] >= 0
print()
print('FIELD TABLE: best DP row per (n, K, variant) over all searched groups (excess = moduli - period dim)')
print('n|K|variant|table|chi|d|C_k,a|maxN|moduli|period|excess|M|M|8 or M|12|prod-one count|witness (ord,c)xmult')
for kk in sorted(fbest, key=lambda x: (x[0], x[1], x[2])):
    r = fbest[kk]; M = lcmM(r['wit'])
    print('%d|%s|%s|%s|%d|%d|%d,%d|%d|%d|%d|%d|%d|%s|%s|%s' % (r['n'], Kname(r['e']), r['v'], r['ch']['table'],
          r['ch']['j'], r['ch']['d'], r['k'], r['a'], r['N'], r['N'] - 3, r['pdim'], excess(r), M,
          8 % M == 0 or 12 % M == 0, r['po'], wstr(r['wit'])))
for n in (3, 4):
    for K in sorted(fields, key=lambda x: (len(x), x)):
        for vn, _ in VARIANTS:
            if (n, K, vn) not in fbest:
                print('%d|%s|%s|NO p = q SOLUTION in any searched (table, chi, C_k) (or pruned: N <= C/min c too small)'
                      % (n, K, vn))
print()
best = {}
for r in rows:
    if r['po'] is None or r['po'] <= 0 or excess(r) < -1: continue
    key = (r['n'], Kname(r['e']), r['v'], r['ch']['table'], r['ch']['d'], r['k'])
    if key not in best or excess(best[key]) < excess(r): best[key] = r
print('SUMMARY: hypersurface-or-better (excess >= -1) with product-one count > 0 and central generation;')
print('one line per (n, K, variant, table, d, C_k); top 6 per (n, K, variant) by excess, then count of the rest')
print('n|K|variant|table|d|C_k|maxN|moduli|period|excess|M|M|8 or M|12|witness (ord,c)xmult')
groups = {}
for key, r in best.items(): groups.setdefault(key[:3], []).append(r)
for g in sorted(groups):
    lst = sorted(groups[g], key=lambda r: (-excess(r), -r['ch']['d'], r['ch']['table'], r['k']))
    for r in lst[:6]:
        M = lcmM(r['wit'])
        print('%d|%s|%s|%s|%d|%d|%d|%d|%d|%d|%d|%s|%s' % (r['n'], Kname(r['e']), r['v'], r['ch']['table'],
              r['ch']['d'], r['k'], r['N'], r['N'] - 3, r['pdim'], excess(r), M, 8 % M == 0 or 12 % M == 0,
              wstr(r['wit'])))
    if len(lst) > 6: print('  ... %d further (table, d, C_k) lines for %s' % (len(lst) - 6, g))
print()
print('census of SUMMARY lines (n, K, variant): count')
for g in sorted(groups): print(' ', g, len(groups[g]))
print('ALL ASSERTIONS PASSED')
print('runtime %.1fs' % (time.time() - T0), file=sys.stderr)  # wall-clock to stderr so .out is byte-reproducible
print('sha256(self)', hashlib.sha256(open(__file__, 'rb').read()).hexdigest())
