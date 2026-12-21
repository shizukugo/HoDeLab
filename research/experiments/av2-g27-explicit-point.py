"""AV-2: explicit (cyclically symmetric) points of the Hurwitz space H of G27-covers of P^1
with 12 reflection branch points, and exact tau-equivariant Kodaira-Spencer / IVHS data there.

Construction (see research/notes/av2-g27-explicit-point.md):
  * a G27-cover Y -> P^1_u branched at 0 (g0), u_1..u_k (reflections r_1..r_k), infinity (ginf),
    g0 r_1 ... r_k ginf = 1, with g0^m = ginf^m = 1 and k*m = 12;
  * pull back along u = t^m.  X = normalisation of Y x_{P^1_u} P^1_t is a G27-cover of P^1_t branched
    exactly at the 12 points t^m in {u_1..u_k}, with the 12-tuple T_{i,l} = g0^i r_l g0^-i
    (i = 0..m-1, l = 1..k; GAP left-to-right products).  tau: t -> zeta_m t acts on X commuting with G.
  * H = H^1_par(P^1_t, U) splits as sum_j H_j, H_j = H^1_par(P^1_u, V (x) L_j), tau^* = zeta_m^j on H_j.
    Hodge numbers of each H_j by the unitary formula h10 = sum(alpha) - 3, h01 = sum_{alpha != 0}(1 - alpha) - 3.
  * T*_x H = H^0(P^1, Omega^2(B)) = <t^e dt^2 / prod(t^m - u_i)>, e = 0..8, tau^*-weight e + 2.
  * theta is tau-equivariant, so theta can only be an isomorphism if, for every character c,
    dim T_c = N(c) := sum_j h10_j * h01_{j+c}; rank(theta) <= sum_c min(T_c, N(c)).

All arithmetic exact (integers, Fractions; GAP cyclotomics for spectra).  No floating point.
Run from repo root:  python3 research/experiments/av2-g27-explicit-point.py > research/experiments/av2-g27-explicit-point.out
"""
import os, sys, subprocess, tempfile, time
from fractions import Fraction as Fr

T0 = time.time()
GAP = os.environ.get('GAP', os.path.expanduser('~/opt/gap-4.14.0/gap'))

GAP_CODE = r'''
SetPrintFormattingStatus("*stdout*", false);
Reset(GlobalMersenneTwister, 20261221); Reset(GlobalRandomSource, 20261221);
mkQ := function()
  local F, P, Zc, z2, Q;
  F := SchurCover(AlternatingGroup(6));
  P := Image(IsomorphismPermGroup(F)); P := Image(SmallerDegreePermutationRepresentation(P));
  Zc := Centre(P); z2 := First(Elements(Zc), y -> Order(y) = 2);
  Q := Image(NaturalHomomorphismByNormalSubgroup(P, Subgroup(P, [z2])));
  return Image(SmallerDegreePermutationRepresentation(Q));
end;
mkG27 := function(Q)
  local G, t, ords, x, rep;
  G := DirectProduct(Q, CyclicGroup(IsPermGroup, 2));
  t := CharacterTable(G); ords := OrdersClassRepresentatives(t);
  x := First(Filtered(Irr(t), y -> y[1] = 3), y -> ForAny([1..Length(ords)], k -> ords[k] = 2 and y[k] = 1));
  rep := IrreducibleRepresentationsDixon(G, x);
  return [G, rep];
end;
L := mkG27(mkQ());; G := L[1];; rep := L[2];; I3 := IdentityMat(3);; n := LargestMovedPoint(G);;
spec := function(m) local o, res, j; o := Order(m); res := [];
  for j in [0..o-1] do Append(res, ListWithIdenticalEntries(3 - RankMat(m - E(o)^j*I3), j/o)); od; return res; end;
for g in AsSSortedList(G) do Print("EL ", ListPerm(g, n), " ", spec(g^rep), "\n"); od;
# number of 12-tuples of reflections with product 1 (Frobenius character formula)
tb := CharacterTable(G);; cl := ConjugacyClasses(tb);;
ir := First([1..Length(cl)], i -> Order(Representative(cl[i])) = 2 and RankMat(Representative(cl[i])^rep - I3) = 1);;
cnt := Size(cl[ir])^12 / Size(G) * Sum(Irr(tb), chi -> chi[ir]^12 / chi[1]^10);;
Print("NTUP ", cnt, " ", Size(Centre(G)), "\n");
'''

def gap_run(code):
    with tempfile.NamedTemporaryFile('w', suffix='.g', delete=False) as f:
        f.write(code + '\nQUIT;\n'); path = f.name
    out = subprocess.run([GAP, '-q', '-o', '4g', path], stdin=subprocess.DEVNULL,
                         capture_output=True, text=True, check=True).stdout
    os.unlink(path)
    return out.splitlines()

lines = gap_run(GAP_CODE)
P, S = [], []
for l in lines:
    if l.startswith('EL '):
        a, b = l[3:].split('] [')
        P.append(tuple(int(x) - 1 for x in a.strip(' [').split(',')))
        S.append(tuple(Fr(x) for x in b.strip(' ]').split(',')))
    elif l.startswith('NTUP '):
        NTUP, ZORD = (int(x) for x in l.split()[1:])
N = len(P)
assert N == 2160 and ZORD == 6
idx = {p: i for i, p in enumerate(P)}
deg = len(P[0])
M = [[idx[tuple(P[j][P[i][x]] for x in range(deg))] for j in range(N)] for i in range(N)]  # x^(p_i p_j)
e = idx[tuple(range(deg))]
inv = [M[i].index(e) for i in range(N)]
def pw(i, k):
    r = e
    for _ in range(k): r = M[r][i]
    return r
def conj(a, b): return M[M[inv[b]][a]][b]          # b^-1 a b
R = [i for i in range(N) if sorted(S[i]) == [0, 0, Fr(1, 2)]]
assert len(R) == 45 and all(pw(r, 2) == e for r in R)
Rs = set(R)
def gensize(lst):
    seen = {e}; fr = [e]
    while fr:
        nf = []
        for x in fr:
            for g in lst:
                y = M[x][g]
                if y not in seen: seen.add(y); nf.append(y)
        fr = nf
    return len(seen)
# conjugacy classes
cls, seencl = [], set()
for g in range(N):
    if g in seencl: continue
    c = {conj(g, h) for h in range(N)}; seencl |= c; cls.append(min(c))

def fr1(x): return x - (x.numerator // x.denominator)
def galspec(sp, a): return tuple(sorted(fr1(a * x) for x in sp))
def hodge(specs):
    """(h10, h01, dim) of H^1_par on P^1 of an irreducible unitary rank-3 local system; alpha convention
    of the note (continuation eigenvalue exp(-2 pi i alpha))."""
    h10 = sum(sum(a) for a in specs) - 3
    h01 = sum(sum(1 - a for a in sp if a) for sp in specs) - 3
    d = sum(sum(1 for a in sp if a) for sp in specs) - 6
    assert h10.denominator == 1 and h01.denominator == 1 and h10 >= 0 and h01 >= 0 and h10 + h01 == d
    return (int(h10), int(h01))

print('AV-2 explicit cyclically symmetric points of H (G27, 12 reflections).  Exact arithmetic only.')
print('|G27| =', N, '; reflections:', len(R), '; |Z(G27)| =', ZORD, '; conjugacy classes:', len(cls))
assert NTUP % 1 == 0
print('#{12-tuples of reflections with product 1} =', NTUP)
print('  degree of H -> (config space of 12 points) = #{generating such tuples}/360 <=', NTUP // 360)
gX = 1 + Fr(N, 2) * (-2 + 12 * Fr(1, 2))
print('genus of the Galois G27-cover X (Riemann-Hurwitz):', gX); assert gX == 4321

# ---------------------------------------------------------------------------------------------------
SIGMA = (17, 47)   # a in (Z/60)^x with a = 2 mod 15: restrict to sigma on Q(zeta15)
WIT = 6
summary = []
for m, k in ((6, 2), (4, 3), (3, 4), (2, 6)):
    print(); print('=' * 100)
    print('m = %d (tau: t -> zeta_%d t), k = %d reflection points of Y; branch set of X: {t : t^%d in {u_1..u_%d}};'
          ' symmetric family dimension k - 1 = %d' % (m, m, k, m, k, k - 1))
    print('=' * 100)
    found = {}
    for g0 in cls:
        if pw(g0, m) != e: continue
        pre = {g0: [()]}
        for _ in range(k):                      # deterministic DP, up to WIT witnesses per prefix product
            npre = {}
            for x, tls in pre.items():
                for tl in tls:
                    for r in R:
                        y = M[x][r]
                        lst = npre.setdefault(y, [])
                        if len(lst) < WIT: lst.append(tl + (r,))
            pre = npre
        for x, tls in pre.items():
            ginf = inv[x]
            if pw(ginf, m) != e: continue
            key = (S[g0], S[ginf])
            if key in found: continue
            for tl in tls:
                if gensize([g0] + list(tl)) == N:
                    found[key] = (g0, tl, ginf); break
    T = [0] * m
    for ee in range(9): T[(-(ee + 2)) % m] += 1          # tau^*-weights of tangent vectors
    for key in sorted(found):
        g0, tl, ginf = found[key]
        # explicit 12-tuple, product one, generation
        tup = [conj(r, pw(inv[g0], i)) for i in range(m) for r in tl]   # g0^i r g0^-i
        assert len(tup) == 12 and all(t in Rs for t in tup)
        prod = e
        for t in tup: prod = M[prod][t]
        assert prod == e and gensize(tup) == N
        # rotation symmetry: conjugation by g0 shifts the tuple by one block
        assert [conj(t, g0) for t in tup] == tup[k:] + tup[:k] or [conj(t, inv[g0]) for t in tup] == tup[k:] + tup[:k]
        orderof = [next(q for q in range(1, 61) if pw(z, q) == e) for z in [g0] + list(tl) + [ginf]]
        gY = 1 + Fr(N, 2) * (-2 + sum(1 - Fr(1, o) for o in orderof if o > 1))
        print()
        print('type: spec(g0) =', [str(a) for a in key[0]], ' spec(ginf) =', [str(a) for a in key[1]],
              ' orders', orderof, ' genus(Y) =', gY)
        print('  witness: 12-tuple T_{i,l} = g0^i r_l g0^-i: product = 1, generates G27, all reflections,'
              ' tau-shift = conjugation by g0^{+-1}  [asserted]')
        print('  tangent weights T_c (c = 0..%d): %s' % (m - 1, T))
        for s in (1, -1):
            rows = {}
            for a in (1,) + SIGMA:
                hs = []
                for j in range(m):
                    sh = Fr(s * j, m)
                    sp0 = tuple(fr1(x - sh) for x in galspec(S[g0], a))
                    spi = tuple(fr1(x + sh) for x in galspec(S[ginf], a))
                    hs.append(hodge([sp0] + [galspec(S[r], a) for r in tl] + [spi]))
                assert sum(h[0] for h in hs) == 3 and sum(h[1] for h in hs) == 3
                rows[a] = hs
            assert rows[17] == rows[47]
            hs, hsg = rows[1], rows[17]
            Nc = [sum(hs[j][0] * hs[(j + c) % m][1] for j in range(m)) for c in range(m)]
            Ng = [sum(hsg[j][0] * hsg[(j + c) % m][1] for j in range(m)) for c in range(m)]
            bound = sum(min(T[c], Nc[c]) for c in range(m))
            boundg = sum(min(T[c], Ng[c]) for c in range(m))
            print('  convention s=%+d: H_j (h10,h01), j=0..%d: %s' % (s, m - 1, hs))
            print('                   H\'_j (U^sigma)          : %s   equal to H: %s' % (hsg, hsg == hs))
            print('                   N(c) for theta: %s, for theta\': %s ; block dims match T: %s ;'
                  ' rank(theta) <= %d, rank(theta\') <= %d' % (Nc, Ng, Nc == T, bound, boundg))
            summary.append((m, k, key, s, Nc == T, bound, boundg, hs == hsg))

print(); print('=' * 100); print('SUMMARY'); print('=' * 100)
for m, k, key, s, ok, b, bg, eq in summary:
    print('m=%d k=%d spec(g0)=%s spec(ginf)=%s s=%+d : theta block-compatible=%s rank<=%d/%d ; eigen-Hodge(H)=eigen-Hodge(H\')=%s'
          % (m, k, [str(a) for a in key[0]], [str(a) for a in key[1]], s, ok, b, bg, eq))
# convention independence of the verdicts
byk = {}
for m, k, key, s, ok, b, bg, eq in summary: byk.setdefault((m, key), set()).add((ok, b, bg))
assert all(len(v) == 1 for v in byk.values())
print('verdicts independent of the sign convention s: True [asserted]')
deficient = sorted({(m, key) for m, k, key, s, ok, b, bg, eq in summary if b < 9})
print('types where theta is provably NOT an isomorphism (period map of H not etale; (S4) fails at x):', len(deficient))
print('types where tau-equivariance allows theta to be an isomorphism:',
      len({(m, key) for m, k, key, s, ok, b, bg, eq in summary if b == 9}))
print('done')
print('[time %.0fs]' % (time.time() - T0), file=sys.stderr)
