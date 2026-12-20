"""AI.1 -- independent recomputation of the 84-supplier identity e_sigma = sum_i n_i a(chi_i) in X*(T) = Z^60 of
B. Severn, 'Weil classes on abelian sixfolds and eightfolds of Weil type for Q(sqrt-3)' (hexagon:2610.00387v2 =
version 1.5, unrefereed), Remark 9.2 (rem:witness), Example 9.3, Section 4 ('The character condition'), Prop. 3.1.

Run from the repository root (Python 3.9, standard library only; GAP 4.14.0 at ~/opt/gap-4.14.0/gap, called once):
    python3 research/experiments/ai1-g34-84suppliers.py > research/experiments/ai1-g34-84suppliers.out

DATA SOURCE (data only; no archive code is run).  Zenodo record 23567073 (version v1.5, 2026-10-22), file
weil-sixfolds-qsqrt3-certificates.zip, 61075 bytes, retrieved 2026-12-20 from
    https://zenodo.org/api/records/23567073/files/weil-sixfolds-qsqrt3-certificates.zip/content
and stored at the fixed path /tmp/ai-w2c/cert.zip,
    sha256 2e1730c92224c0b8bf84fca818c7f995893157e86d612b5855707be463fabe2e (md5 a9344c1b8eb0d1e9b6690edc4cdf4cc8,
    equal to the md5 listed by the Zenodo API).
Used members: qsqrt3-certificates/L/compute/witness_D3.g (the 84 rows: n_i, generator matrices of H'_i, values of
chi_i on them, declared |H'|, m, q, s, h, 'kind', and a 60-vector 'vec') and qsqrt3-certificates/L/rebuild_rerun.log
(the printed row lines).  Both are parsed by the small parser below (no GAP evaluation of archive files) and the
parsed rows are EMBEDDED at the end of this file (ROWS, LOGROWS); if /tmp/ai-w2c/cert.zip is present the script
asserts its sha256 and that the parsed archive equals the embedded rows; without it every other check still runs.

WHAT IS RECOMPUTED, independently of the archive's code (only its subgroup generators, character values and
coefficients n_i are used as input):
  * G34 = <s_1..s_10> from the roots printed in Appendix A (as in ah1-g34-check.py); class datum = twenty
    reflections (the tuple (s_1,s_1,...,s_10,s_10)); every archive generator matrix is tested for membership in G;
  * the character table of G (GAP, on the faithful permutation action on the G-orbit of the row vector v_1),
    sigma = the trace character of the matrices, m_tau by Prop. 3.1 (c_tau(g) = (tau(1)-tau(g))/2 for an
    involution g), Frobenius-Schur indicators, the 60 pairs and a fixed member per pair (sigma for its pair;
    otherwise the member whose column (a_k(chi_1), ..., a_k(chi_84)) has positive first nonzero entry; the 59
    other pairs sorted by (degree, m_tau, column), so the output does not depend on GAP's numbering of Irr);
  * per row: H' = <gens>, chi as a homomorphism H' -> <zeta_m> (GAP checks it is well defined), m = |im chi|,
    the number R of reflections in H' and the number R_- of reflections r in H' with chi(r) = -1 (from the
    G-class of each H'-class); then with |C_G(g)| = |G|/126 for a reflection g:
       fixed points of g on G/H' : f = |C_G(g)| R / |H'|  (= double cosets H'x<g> with l = 1; the others have l = 2
                                   and local monodromy x g^2 x^-1 = 1)
       points of C/H' over p_j   : (|G:H'| + f)/2,     2q - 2 = -2|G:H'| + 20 (|G:H'| - (|G:H'| + f)/2)
       cross-check (RH for C -> C/H'): 8|G| = |H'|(2q-2) + 20 R |C_G(g)|/2
       s = 20 |C_G(g)| R_- / |H'| (branch points: l = 1 and chi(x g x^-1) = -1, exponent m/2), h = 2q - 2 + s,
       cross-check h = sum_tau <tau|H', chi> m_tau (Chevalley-Weil, Section 4);
    for the rows with |H'| >= 384 also an explicit enumeration of H'\G/<g> for g = s_1 and g = s_10 with
    l and x g^l x^-1 as in the paper;
    admissibility: m >= 3, h > 0, h even, exponents simple (all exponents are m/2, so simple <=> s even);
    a(chi) = (<tau|H', chi> - <tau-bar|H', chi>) over the 60 pairs;
    the shape of H': cyclic, or H' = <x> x P with x central in H', P a Sylow p-subgroup of C_G(x), p in {2,3}
    ('strict' if x can be taken of order prime to p, 'loose' if only H' = <x>P with x central is found);
  * the identity sum_i n_i a(chi_i) = e_sigma, sum |n_i| = 231, the m = 12, s > 0 rows, Example 9.3's row;
  * comparison of every recomputed number with the archive (witness_D3.g fields and rebuild_rerun.log lines),
    and of the archive's 'vec' with a(chi) up to a signed permutation of the 60 coordinates.
Deterministic output (sorted / fixed order, no timings, no paths of temporary files).  Every claimed check is an assert.
"""
import hashlib, os, re, subprocess, zipfile
from fractions import Fraction as Fr

ARCH_ZIP = '/tmp/ai-w2c/cert.zip'
ARCH_SHA256 = '2e1730c92224c0b8bf84fca818c7f995893157e86d612b5855707be463fabe2e'
GAP = os.path.expanduser('~/opt/gap-4.14.0/gap')
ORDER_G = 39191040
NREFL = 126

# ------------------------------------------------------------------ parser for GAP data files (data only)
TOK = re.compile(r'\s*(?:(\d+)|(E\()|("[^"]*")|(rec\()|([A-Za-z_][A-Za-z_0-9]*)|(:=)|(.))')

def tokenize(s):
    out = []; i = 0
    while i < len(s):
        m = TOK.match(s, i)
        if not m: break
        i = m.end()
        num, e, st, rc, ident, asg, ch = m.groups()
        if num is not None: out.append(('num', int(num)))
        elif e: out.append(('E', None))
        elif st is not None: out.append(('str', st[1:-1]))
        elif rc: out.append(('rec', None))
        elif ident is not None: out.append(('id', ident))
        elif asg: out.append((':=', None))
        elif ch is not None and ch.strip(): out.append((ch, None))
    return out

class Cyc:
    """element of a cyclotomic field: {exponent e in [0,1) (meaning exp(2 pi i e)): rational coefficient}."""
    def __init__(self, d): self.d = {k: v for k, v in d.items() if v != 0}
    @staticmethod
    def rat(q): return Cyc({Fr(0): Fr(q)})
    def __add__(self, o):
        d = dict(self.d)
        for k, v in o.d.items(): d[k] = d.get(k, 0) + v
        return Cyc(d)
    def __neg__(self): return Cyc({k: -v for k, v in self.d.items()})
    def __sub__(self, o): return self + (-o)
    def __mul__(self, o):
        d = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                k = (k1 + k2) % 1; d[k] = d.get(k, 0) + v1 * v2
        return Cyc(d)
    def __truediv__(self, o):
        assert list(o.d) == [Fr(0)]; c = o.d[Fr(0)]
        return Cyc({k: v / c for k, v in self.d.items()})
    def powi(self, n):
        r = Cyc.rat(1)
        for _ in range(n): r = r * self
        return r
    def to_int(self):
        assert set(self.d) <= {Fr(0)}; v = self.d.get(Fr(0), Fr(0)); assert v.denominator == 1; return int(v)
    def to_K3(self):
        """element of Q(w), w = E(3), as (3a, 3b) integers with value (3a + 3b w)/3; w^2 = -1 - w."""
        assert set(self.d) <= {Fr(0), Fr(1, 3), Fr(2, 3)}
        a = self.d.get(Fr(0), Fr(0)) - self.d.get(Fr(2, 3), Fr(0))
        b = self.d.get(Fr(1, 3), Fr(0)) - self.d.get(Fr(2, 3), Fr(0))
        assert (3 * a).denominator == 1 and (3 * b).denominator == 1
        return int(3 * a), int(3 * b)
    def to_root(self):
        """a root of unity +-E(n)^k as its exponent e in [0,1) (value exp(2 pi i e))."""
        assert len(self.d) == 1; (k, v), = self.d.items(); assert v in (1, -1)
        return k if v == 1 else (k + Fr(1, 2)) % 1

class Parser:
    def __init__(self, toks): self.t = toks; self.i = 0
    def peek(self): return self.t[self.i][0] if self.i < len(self.t) else None
    def eat(self, k):
        assert self.peek() == k, (k, self.t[self.i:self.i + 5]); v = self.t[self.i][1]; self.i += 1; return v
    def value(self):
        k = self.peek()
        if k == '[':
            self.eat('['); L = []
            while self.peek() != ']':
                L.append(self.value())
                if self.peek() == ',': self.eat(',')
            self.eat(']'); return L
        if k == 'rec':
            self.eat('rec'); R = {}
            while self.peek() != ')':
                name = self.eat('id'); self.eat(':='); R[name] = self.value()
                if self.peek() == ',': self.eat(',')
            self.eat(')'); return R
        if k == 'str': return self.eat('str')
        return self.expr()
    def expr(self):
        sign = 1
        if self.peek() == '-': self.eat('-'); sign = -1
        v = self.term()
        if sign < 0: v = -v
        while self.peek() in ('+', '-'):
            op = self.peek(); self.eat(op); t = self.term()
            v = v + t if op == '+' else v - t
        return v
    def term(self):
        v = self.factor()
        while self.peek() in ('*', '/'):
            op = self.peek(); self.eat(op); f = self.factor()
            v = v * f if op == '*' else v / f
        return v
    def factor(self):
        k = self.peek()
        if k == 'num': v = Cyc.rat(self.eat('num'))
        elif k == 'E':
            self.eat('E'); n = self.eat('num'); self.eat(')'); v = Cyc({Fr(1, n): Fr(1)})
        elif k == '(':
            self.eat('('); v = self.expr(); self.eat(')')
        else:
            raise ValueError(self.t[self.i:self.i + 5])
        if self.peek() == '^':
            self.eat('^'); v = v.powi(self.eat('num'))
        return v

def parse_witness(src):
    p = Parser(tokenize(src)); assert p.eat('id') == 'WITNESS'; p.eat(':='); W = p.value(); p.eat(';')
    assert p.peek() is None
    rows = []
    for r in W:
        pr = r['prov']
        gens = tuple(' '.join('%d %d' % x.to_K3() for row in g for x in row) for g in pr['gens'])
        for g in pr['gens']: assert len(g) == 6 and all(len(row) == 6 for row in g)
        chi = tuple((e.numerator, e.denominator) for e in (c.to_root() for c in pr['chivals']))
        rows.append((r['n'].to_int(), pr['kind'], pr['Hsize'].to_int(), pr['m'].to_int(), pr['q'].to_int(),
                     pr['s'].to_int(), pr['h'].to_int(), chi, gens, tuple(x.to_int() for x in r['vec'])))
    return rows

def parse_tuple3(src):
    """third record (DATUM 3, the twenty-reflection datum) of tuples/g34_tuples.g, as 20 strings of 72 integers."""
    p = Parser(tokenize(src)); assert p.eat('id') == 'G34_TUPLES'; p.eat(':='); T = p.value(); p.eat(';')
    assert p.peek() is None and len(T) == 3
    return tuple(' '.join('%d %d' % x.to_K3() for row in g for x in row) for g in T[2]['tup'])

LOGRE = re.compile(r'^row (\d+) n=(-?\d+) kind=(.*) \|H\|=(\d+) m=(\d+) q=(\d+) s=(\d+) h=(\d+) ok=(true|false)$')

def parse_log(src):
    out = []
    for line in src.splitlines():
        m = LOGRE.match(line)
        if m:
            g = m.groups()
            out.append((int(g[0]), int(g[1]), g[2]) + tuple(int(x) for x in g[3:8]) + (g[8] == 'true',))
    return out

# ------------------------------------------------------------------ GAP program
GAPCODE = r'''
SizeScreen([4096, 0]);;
w := E(3);;
vs := [[1,-1-w,1,w,-1-w,w],[1,0,0,1+w,0,0],[0,1,1+w,0,0,0],[1,w,-1-w,w,-1-w,1],[1,-1-w,-1-w,-1-w,-1-w,w],
  [1,-1-w,w,w,w,w],[0,0,1,0,0,-1],[1,w,w,-1-w,1,-1-w],[1,-w,0,0,0,0],[0,1,0,0,0,-1]];;
refl := function(v) local n; n := v*ComplexConjugate(v);
  return IdentityMat(6) - 2*List(v, x -> List(v, y -> x*ComplexConjugate(y)))/n; end;;
sgens := List(vs, refl);;
G := Group(sgens);;
Print("SIZE ", Size(G), "\n");
tup := List([1..20], j -> sgens[QuoInt(j+1, 2)]);;
Print("TUPLE product one ", IsOne(Product(tup)), "\n");
orb := Orbit(G, vs[1], OnRight);;
act := ActionHomomorphism(G, orb, OnRight);;
P := Image(act);;
Print("PERM degree ", Length(orb), " order ", Size(P), "\n");
ct := CharacterTable(P);; ccl := ConjugacyClasses(ct);; irr := Irr(ct);; ncl := Length(ccl);;
cent := SizesCentralizers(ct);; ords := OrdersClassRepresentatives(ct);;
Print("IRRCHECK sum of squared degrees = |G| ", Sum(irr, t -> t[1]^2) = Size(P), " orthonormal ",
      MatScalarProducts(ct, irr, irr) = IdentityMat(ncl), " class sizes sum ", Sum(cent, c -> Size(P)/c) = Size(P),
      " centralizer orders checked ", ForAll([1..ncl], k -> Size(Centralizer(P, Representative(ccl[k]))) = cent[k]), "\n");
sigvals := List(ccl, c -> TraceMat(PreImagesRepresentative(act, Representative(c))));;
sig := Position(irr, ClassFunction(ct, sigvals));;
sigbar := Position(irr, ComplexConjugate(irr[sig]));;
Print("NCLASSES ", ncl, " SIGMA found ", sig <> fail, " sigma real ", sig = sigbar, "\n");
ptup := List(tup, g -> Image(act, g));;
key := x -> [Order(x), CycleStructurePerm(x)];;
gkeys := List(ccl, c -> key(Representative(c)));;
nmember := 0;;
ClassOf := function(x) local cand;
  cand := Filtered([1..ncl], k -> gkeys[k] = key(x));
  if Length(cand) = 1 then return cand[1]; fi;
  nmember := nmember + 1;
  cand := Filtered(cand, k -> x in ccl[k]);
  if Length(cand) <> 1 then Error("class"); fi;
  return cand[1];
end;;
tcls := List(ptup, ClassOf);;
kr := tcls[1];;
reflcls := Filtered([1..ncl], k -> ords[k] = 2 and irr[sig][k] = 4);;
Print("REFLCLASS all g_j in one class ", ForAll(tcls, k -> k = kr), " classes with order 2 and sigma = 4: ",
      Length(reflcls), " equal ", reflcls = [kr], " class size ", Size(ccl[kr]), " sigma(g) ", irr[sig][kr], "\n");
mt := List(irr, tau -> -2*tau[1] + Sum(tcls, k -> (tau[1] - tau[k])/2));;
triv := Position(irr, TrivialCharacter(ct));;
mt[triv] := 0;;
fs := Indicator(ct, 2);;
Print("MTAU all >= 0 ", ForAll(mt, x -> x >= 0), " m_sigma ", mt[sig], " m_sigmabar ", mt[sigbar], "\n");
Print("COUNTS nonreal with m>0 ", Number([1..ncl], t -> fs[t] = 0 and mt[t] > 0),
      " quaternionic with m>0 ", Number([1..ncl], t -> fs[t] = -1 and mt[t] > 0),
      " orthogonal with m>0 ", Number([1..ncl], t -> fs[t] = 1 and mt[t] > 0),
      " nonreal check ", ForAll([1..ncl], t -> (fs[t] = 0) = (irr[t] <> ComplexConjugate(irr[t]))), "\n");
pairs := [];;
for t in [1..ncl] do
  if fs[t] = 0 and mt[t] > 0 then
    tb := Position(irr, ComplexConjugate(irr[t]));
    if t = sig or (t <> sigbar and t < tb) then Add(pairs, [t, tb]); fi;
  fi;
od;;
pairs := Concatenation(Filtered(pairs, p -> p[1] = sig), Filtered(pairs, p -> p[1] <> sig));;
Print("NPAIRS ", Length(pairs), " first is sigma ", pairs[1][1] = sig, "\n");
for k in [1..Length(pairs)] do
  Print("COORD ", k, " deg ", irr[pairs[k][1]][1], " m ", mt[pairs[k][1]], " m_bar ", mt[pairs[k][2]], "\n");
od;
Kmat := L -> List([0..5], i -> List([0..5], j -> (L[12*i+2*j+1] + L[12*i+2*j+2]*w)/3));;
# the archive's rebuild tuple (tuples/g34_tuples.g, DATUM 3): same class datum as the paper's tuple?
lt := List(LTUP, Kmat);;
Print("LTUPLE length ", Length(lt), " in G ", ForAll(lt, g -> g in G), " reflections ",
      ForAll(lt, g -> Order(g) = 2 and RankMat(g - IdentityMat(6)) = 1), " product one ", IsOne(Product(lt)),
      " generates G ", Size(Group(lt)) = Size(G), " positions equal to the paper's g_j ",
      Filtered([1..20], j -> lt[j] = tup[j]), "\n");
PPart := function(n, p) local r; r := 1; while n mod p = 0 do n := n/p; r := r*p; od; return r; end;;
# shape of H: "cyclic"; "strict_p=.." if H = <x> x S with x central in H of order prime to p and S = Syl_p(H) a
# Sylow p-subgroup of C_G(x); "loose_p=.." if only H = <x>S with x central in H (then <x> meets S); "neither".
# Also: the orders of all such x, and whether H is Brauer p-elementary (nilpotent with cyclic Hall p'-subgroup).
KindOf := function(H)
  local p, S, Z, x, C, strict, loose, xo, el, pr;
  if IsCyclic(H) then return ["cyclic", [], true]; fi;
  Z := Elements(Centre(H));
  for p in [2, 3] do
    S := SylowSubgroup(H, p);
    strict := false; loose := false; xo := [];
    for x in Z do
      C := Centralizer(P, x);
      if IsSubgroup(C, S) and Size(S) = PPart(Size(C), p) and Size(ClosureGroup(S, x)) = Size(H) then
        loose := true; AddSet(xo, Order(x));
        if Gcd(Order(x), p) = 1 then strict := true; fi;
      fi;
    od;
    pr := Filtered(Set(Factors(Size(H))), r -> r <> p);
    el := IsNilpotent(H) and (pr = [] or IsCyclic(HallSubgroup(H, pr)));
    if strict then return [Concatenation("strict_p=", String(p)), xo, el]; fi;
    if loose then return [Concatenation("loose_p=", String(p)), xo, el]; fi;
  od;
  return ["neither", [], false];
end;;
for i in [1..Length(ROWS)] do
  r := ROWS[i];
  mats := List(r.gens, Kmat);
  ing := ForAll(mats, g -> g in G);
  if not ing then Error("generator not in G"); fi;
  hgens := List(mats, g -> Image(act, g));
  H := Subgroup(P, hgens);
  vals := List(r.chi, e -> E(e[2])^e[1]);
  m := Lcm(List(vals, Order));
  Zm := Group([[E(m)]]);
  hom := GroupHomomorphismByImages(H, Zm, hgens, List(vals, v -> [[v]]));
  if hom = fail then Error("chi not well defined"); fi;
  mim := Size(Image(hom));
  ccH := ConjugacyClasses(H);
  R := 0; Rm := 0; Rbad := 0;
  ip := ListWithIdenticalEntries(ncl, 0);
  for cl in ccH do
    x := Representative(cl); k := ClassOf(x); v := Image(hom, x)[1][1];
    if k = kr then
      R := R + Size(cl);
      if v = -1 then Rm := Rm + Size(cl); elif v <> 1 then Rbad := Rbad + Size(cl); fi;
    fi;
    for t in [1..ncl] do ip[t] := ip[t] + Size(cl)*irr[t][k]*GaloisCyc(v, -1); od;
  od;
  ip := ip / Size(H);
  hcw := Sum([1..ncl], t -> ip[t]*mt[t]);
  avec := List(pairs, p -> ip[p[1]] - ip[p[2]]);
  kd := KindOf(H);
  mI := Image(act, -IdentityMat(6));
  if mI in H then chimI := Image(hom, mI)[1][1]; else chimI := "none"; fi;
  Print("ROW ", i, " H ", Size(H), " m ", m, " mim ", mim, " R ", R, " Rm ", Rm, " Rbad ", Rbad,
        " ipint ", ForAll(ip, IsInt), " ipnonneg ", ForAll(ip, x -> x >= 0), " hcw ", hcw,
        " kind ", kd[1], " minus1inH ", mI in H, " chi(-I) ", chimI, " elementary ", kd[3],
        " xorders ", ReplacedString(String(kd[2]), " ", ""), "\n");
  Print("AVEC ", i, " ", avec, "\n");
  if Size(H) >= 384 then
    for gi in [1, 10] do
      g := Image(act, sgens[gi]); U := Subgroup(P, [g]);
      dc := DoubleCosetRepsAndSizes(P, H, U);
      n1 := 0; nb := 0; bad := 0; tot := 0;
      for d in dc do
        x := d[1]; tot := tot + d[2];
        if x*g*x^-1 in H then
          n1 := n1 + 1;
          if d[2] <> Size(H) then bad := bad + 1; fi;
          v := Image(hom, x*g*x^-1)[1][1];
          if v <> 1 then nb := nb + 1; if v <> -1 then bad := bad + 1; fi; fi;
        else
          if not (x*g^2*x^-1 in H and IsOne(x*g^2*x^-1)) then bad := bad + 1; fi;
          if d[2] <> 2*Size(H) then bad := bad + 1; fi;
        fi;
      od;
      Print("DC ", i, " s", gi, " ndc ", Length(dc), " l1 ", n1, " branch ", nb, " total ", tot, " bad ", bad, "\n");
    od;
  fi;
od;
Print("MEMBERSHIP_FALLBACKS_USED ", nmember > 0, "\n");
QUIT;
'''

def gap_rows(rows):
    parts = []
    for r in rows:
        chi = ', '.join('[%d, %d]' % e for e in r[7])
        gens = ', '.join('[' + s.replace(' ', ', ') + ']' for s in r[8])
        parts.append('rec(chi := [%s], gens := [%s])' % (chi, gens))
    ltup = 'LTUP := [' + ', '.join('[' + s.replace(' ', ', ') + ']' for s in TUPLE_L) + '];;\n'
    return 'ROWS := [\n' + ',\n'.join(parts) + '];;\n' + ltup

def kv(line):
    t = line.split(); return {t[k]: t[k + 1] for k in range(0, len(t) - 1)}


def main():
    print('AI.1 -- recomputation of the 84 suppliers of Severn G34 v1.5, Remark 9.2')
    nrows = len(ROWS)
    assert nrows == 84 and len(LOGROWS) == 84
    # ------------------------------------------------------------ archive bytes (optional)
    print('\n== archive ==')
    if os.path.exists(ARCH_ZIP):
        data = open(ARCH_ZIP, 'rb').read()
        sha = hashlib.sha256(data).hexdigest()
        print('zip present: size', len(data), 'sha256', sha)
        assert sha == ARCH_SHA256 and len(data) == 61075
        z = zipfile.ZipFile(ARCH_ZIP)
        wsrc = z.read('qsqrt3-certificates/L/compute/witness_D3.g').decode()
        lsrc = z.read('qsqrt3-certificates/L/rebuild_rerun.log').decode()
        print('witness_D3.g sha256', hashlib.sha256(wsrc.encode()).hexdigest())
        print('rebuild_rerun.log sha256', hashlib.sha256(lsrc.encode()).hexdigest())
        assert parse_witness(wsrc) == ROWS
        tsrc = z.read('qsqrt3-certificates/tuples/g34_tuples.g').decode()
        print('tuples/g34_tuples.g sha256', hashlib.sha256(tsrc.encode()).hexdigest())
        assert parse_log(lsrc) == LOGROWS and parse_tuple3(tsrc) == TUPLE_L
        print('parsed archive rows == embedded ROWS, LOGROWS and TUPLE_L: True')
    else:
        print('zip not present at the fixed path: byte comparison with the archive SKIPPED; embedded rows used')
    # archive-internal consistency: log lines vs witness fields
    for i, (r, L) in enumerate(zip(ROWS, LOGROWS), 1):
        assert L[0] == i and L[1] == r[0] and L[2] == r[1] and L[3:8] == (r[2], r[3], r[4], r[5], r[6]) and L[8]
    print('archive rebuild log rows agree with witness_D3.g declared fields (n, kind, |H|, m, q, s, h), all ok=true: True')
    # ------------------------------------------------------------ GAP
    out = subprocess.run([GAP, '-q', '-o', '8g'], input=gap_rows(ROWS) + GAPCODE, capture_output=True,
                         text=True, timeout=1200).stdout
    lines = out.splitlines()
    head = [l for l in lines if l.split()[:1] and l.split()[0] in
            ('SIZE', 'TUPLE', 'PERM', 'NCLASSES', 'REFLCLASS', 'MTAU', 'COUNTS', 'NPAIRS', 'MEMBERSHIP_FALLBACKS_USED',
             'LTUPLE', 'IRRCHECK')]
    print('\n== the group, sigma, m_tau, X*(T) (Prop. 3.1, Section 4) ==')
    for l in head: print(l)
    assert 'SIZE 39191040' in lines and 'TUPLE product one true' in lines
    assert 'PERM degree 756 order 39191040' in lines
    assert ('IRRCHECK sum of squared degrees = |G| true orthonormal true class sizes sum true '
            'centralizer orders checked true') in lines
    assert any(l.startswith('NCLASSES ') and 'SIGMA found true sigma real false' in l for l in lines)
    rl = next(l for l in lines if l.startswith('REFLCLASS'))
    assert 'all g_j in one class true' in rl and 'equal true' in rl and 'class size 126 ' in rl and rl.endswith('sigma(g) 4')
    assert 'MTAU all >= 0 true m_sigma 8 m_sigmabar 8' in lines
    cl = next(l for l in lines if l.startswith('COUNTS'))
    assert 'nonreal with m>0 120 quaternionic with m>0 0' in cl and cl.endswith('nonreal check true')
    assert 'NPAIRS 60 first is sigma true' in lines
    assert ('LTUPLE length 20 in G true reflections true product one true generates G true '
            'positions equal to the paper\'s g_j [ 20 ]') in lines
    print('the archive rebuild used a different tuple of twenty reflections (equal to the paper\'s only at j = 20);')
    print('same class datum (all reflections form one class), so by Lemma 4.2 the rows do not depend on it.')
    coords = [l for l in lines if l.startswith('COORD ')]
    assert len(coords) == 60
    cdeg = []
    for l in coords:
        t = l.split(); assert t[5] == t[7] and int(t[5]) > 0; cdeg.append((int(t[3]), int(t[5])))
    # ------------------------------------------------------------ rows
    rowl = {int(l.split()[1]): kv(l) for l in lines if l.startswith('ROW ')}
    avec0 = {}
    for l in lines:
        if l.startswith('AVEC '):
            i = int(l.split()[1]); body = l.split(None, 2)[2]
            avec0[i] = tuple(int(x) for x in body.strip('[] ').split(','))
    assert sorted(avec0) == list(range(1, 85))
    # Canonical coordinates (GAP's numbering of Irr is not used in the output): coordinate 1 is the pair of sigma
    # with member sigma; for every other pair the member is chosen so that the first nonzero entry of its column
    # (a_k(chi_1), ..., a_k(chi_84)) is positive, and these 59 pairs are sorted by (degree, m_tau, column).
    cols = [[avec0[i][k] for i in range(1, 85)] for k in range(60)]
    keyed = []
    for k in range(1, 60):
        c = cols[k]; nz = [x for x in c if x != 0]; assert nz
        sg = 1 if nz[0] > 0 else -1
        keyed.append((cdeg[k], [sg * x for x in c], k, sg))
    keyed.sort()
    assert all(keyed[j][:2] != keyed[j + 1][:2] for j in range(58))
    order = [(0, 1)] + [(k, sg) for (_, _, k, sg) in keyed]
    avec = {i: tuple(sg * avec0[i][k] for k, sg in order) for i in avec0}
    print('coordinates (k: degree of the chosen member, m_tau), in the canonical order:')
    print('  ' + '; '.join('%d:%d,%d' % (j + 1, cdeg[k][0], cdeg[k][1]) for j, (k, _) in enumerate(order)))
    dcl = {}
    for l in lines:
        if l.startswith('DC '):
            t = l.split(); dcl[(int(t[1]), t[2])] = {t[k]: int(t[k + 1]) for k in range(3, len(t) - 1, 2)}
    assert sorted(rowl) == list(range(1, 85)) and sorted(avec) == list(range(1, 85))
    CG = ORDER_G // NREFL
    print('\n== rows (recomputed; |C_G(g)| = |G|/126 =', CG, 'for a reflection g) ==')
    print('  i    n  shape          |H|   m        q        s          h  adm  archive')
    rec = {}
    for i in range(1, 85):
        d = rowl[i]; r = ROWS[i - 1]
        H = int(d['H']); m = int(d['m']); R = int(d['R']); Rm = int(d['Rm'])
        assert d['mim'] == d['m'] and d['Rbad'] == '0' and d['ipint'] == 'true' and d['ipnonneg'] == 'true'
        I = ORDER_G // H; assert I * H == ORDER_G
        assert (CG * R) % H == 0 and (CG * Rm) % H == 0
        f = CG * R // H                    # fixed points of a reflection on G/H'
        assert (I + f) % 2 == 0
        npts = (I + f) // 2                # points of C/H' over each p_j (double cosets H'\G/<g_j>)
        twoq2 = -2 * I + 20 * (I - npts)
        assert ORDER_G * 8 == H * twoq2 + 20 * R * CG // 2      # Riemann-Hurwitz for C -> C/H'
        assert twoq2 % 2 == 0
        q = twoq2 // 2 + 1
        sj = CG * Rm // H; s = 20 * sj
        h = twoq2 + s
        assert Fr(d['hcw']) == h           # Chevalley-Weil: h = sum_tau <tau|H', chi> m_tau
        if s > 0: assert m % 2 == 0        # exponents m/2 only
        simple = (s % 2 == 0)              # every exponent is m/2 = -m/2 mod m
        adm = m >= 3 and h > 0 and h % 2 == 0 and simple
        assert adm
        for gi in ('s1', 's10'):
            if (i, gi) in dcl:
                D = dcl[(i, gi)]
                assert D['ndc'] == npts and D['l1'] == f and D['branch'] == sj and D['total'] == ORDER_G and D['bad'] == 0
        decl = (r[2], r[3], r[4], r[5], r[6])
        agree = decl == (H, m, q, s, h)
        rec[i] = dict(n=r[0], H=H, m=m, q=q, s=s, h=h, kind=d['kind'], a=avec[i], agree=agree, minus1=d['minus1inH'],
                      akind=r[1], xord=d['xorders'], elem=d['elementary'], chimI=d['chi(-I)'], R=R)
        print('%3d %4d  %-12s %5d %3d %8d %8d %10d  %s  %s' % (i, r[0], d['kind'], H, m, q, s, h,
              'yes' if adm else 'NO', 'agree' if agree else 'DIFFER %s' % (decl,)))
    nd = [i for i in rec if not rec[i]['agree']]
    print('rows whose (|H|, m, q, s, h) differ from the archive:', nd)
    ndc = sorted(set(k[0] for k in dcl))
    print('rows with explicit double-coset enumeration for s1 and s10 (|H| >= 384), all consistent:', ndc)
    # ------------------------------------------------------------ shapes
    print('\n== shapes of H\' (Remark 9.2) ==')
    shapes = {}
    for i in rec: shapes.setdefault((rec[i]['akind'], rec[i]['kind']), []).append(i)
    for k in sorted(shapes): print('archive kind %-24s recomputed %-12s rows %s' % (k[0], k[1], shapes[k]))
    assert all(rec[i]['kind'] != 'neither' for i in rec)
    assert all(rec[i]['elem'] == 'true' for i in rec)
    print('every H\' is cyclic or Brauer p-elementary (nilpotent, cyclic Hall p\'-subgroup) for its p: True')
    nloose = [i for i in rec if rec[i]['kind'].startswith('loose')]
    print('rows NOT of the form <x> x Syl_p(C_G(x)) with x of order prime to p (only H\' = <x>.Syl_p(C_G(x)) with')
    print('x central in H\' of order divisible by p, so <x> meets the Sylow subgroup):')
    for i in nloose:
        print('  row %d: |H| %d, %s, orders of all such x: %s' % (i, rec[i]['H'], rec[i]['kind'], rec[i]['xord']))
    for i in rec:
        if rec[i]['kind'].startswith('strict'): print('  (strict) row %d: |H| %d, %s, orders of all such x: %s'
                                                      % (i, rec[i]['H'], rec[i]['kind'], rec[i]['xord']))
    for i in rec:
        if rec[i]['akind'] != 'cyclic':
            assert rec[i]['kind'].endswith('p=' + rec[i]['akind'][4])
        else:
            assert rec[i]['kind'] == 'cyclic'
    print('recomputed shape agrees with archive kind (cyclic / elem2 -> p=2 / elem3 -> p=3): True')
    # ------------------------------------------------------------ identity
    print('\n== the identity ==')
    tot = [0] * 60
    for i in rec:
        for k in range(60): tot[k] += rec[i]['n'] * rec[i]['a'][k]
    e = [1] + [0] * 59
    print('sum_i n_i a(chi_i) =', tot)
    assert tot == e
    print('sum_i n_i a(chi_i) = e_sigma in Z^60: True')
    print('a(chi_i) in the canonical coordinates:')
    for i in rec: print('  %2d n=%3d %s' % (i, rec[i]['n'], ' '.join(str(x) for x in rec[i]['a'])))
    sabs = sum(abs(rec[i]['n']) for i in rec)
    print('sum |n_i| =', sabs, '; number of rows', len(rec), '; all n_i nonzero', all(rec[i]['n'] != 0 for i in rec))
    assert sabs == 231 and all(rec[i]['n'] != 0 for i in rec)
    m12 = [i for i in rec if rec[i]['m'] == 12 and rec[i]['s'] > 0]
    print('rows with m = 12 and s > 0:', m12)
    assert m12 == [42, 43, 44]
    m4 = sorted(set((rec[i]['m'], i) for i in rec if rec[i]['m'] % 4 == 0 and rec[i]['s'] > 0))
    print('rows with 4 | m and s > 0 (exponent m/2 with 4 | m):', [x[1] for x in m4])
    hmin = min(rec[i]['h'] for i in rec)
    ex = [i for i in rec if rec[i]['H'] == 4374]
    print('rows with |H| = 4374:', ex, '; smallest h overall', hmin, 'at rows', [i for i in rec if rec[i]['h'] == hmin])
    assert ex == [54]
    x = rec[54]
    print('row 54: |H| %d m %d s %d q %d h %d n %d shape %s (x of order 2 = -I_6), -I_6 in H: %s, chi(-I_6) = %s, '
          'reflections in H: %d' % (x['H'], x['m'], x['s'], x['q'], x['h'], x['n'], x['kind'], x['minus1'], x['chimI'],
                                    x['R']))
    assert (x['H'], x['m'], x['s'], x['q'], x['h'], x['n']) == (4374, 3, 0, 35841, 71680, 3) and x['minus1'] == 'true'
    assert x['chimI'] == '1' and x['R'] == 0 and x['kind'] == 'strict_p=3' and x['xord'] == '[2,6]'
    assert hmin == 71680 and [i for i in rec if rec[i]['h'] == hmin] == [54]
    # ------------------------------------------------------------ archive vec vs a(chi)
    print('\n== archive vec vs recomputed a(chi) ==')
    A = [rec[i]['a'] for i in range(1, 85)]
    V = [ROWS[i - 1][9] for i in range(1, 85)]
    assert all(len(v) == 60 for v in V)
    acol = [tuple(a[k] for a in A) for k in range(60)]
    vcol = [tuple(v[k] for v in V) for k in range(60)]
    match = []
    for k in range(60):
        c = [(j, sgn) for j in range(60) for sgn in (1, -1) if tuple(sgn * x for x in vcol[k]) == acol[j]]
        match.append(c)
    print('archive coordinates matching exactly one signed recomputed coordinate:', sum(len(c) == 1 for c in match))
    print('archive coordinates matching none:', [k + 1 for k in range(60) if not match[k]])
    print('archive coordinates matching several:', [(k + 1, [(j + 1, s) for j, s in match[k]]) for k in range(60) if len(match[k]) > 1])
    vt = [sum(ROWS[i][0] * ROWS[i][9][k] for i in range(84)) for k in range(60)]
    print('archive: sum_i n_i vec_i =', vt)
    if all(len(c) >= 1 for c in match):
        perm = [c[0] for c in match]
        assert len(set(j for j, _ in perm)) == 60
        print('archive vec = recomputed a(chi) up to the signed coordinate permutation (archive k -> (ours, sign)):')
        print('  ' + ' '.join('%d->%s%d' % (k + 1, '+' if s > 0 else '-', j + 1) for k, (j, s) in enumerate(perm)))
    print('\nALL ASSERTS PASSED')

# ------------------------------------------------------------------ EMBEDDED DATA (parsed from the archive)
# ROWS[i-1] = (n_i, kind, |H| declared, m, q, s, h, chi values on the generators as exponents (num, den)
#   meaning exp(2 pi i num/den), generator matrices as strings of 72 integers: entry (r, c) is
#   (A + B*w)/3 with (A, B) at positions 12r+2c, 12r+2c+1 (0-based), archive vec (60 integers))
ROWS = [
    (-1, 'cyclic', 6, 3, 26127361, 0, 52254720, ((2, 3),),
     ('0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3',),
     (0, 0, 15, 15, 0, 21, 21, 0, 0, 0, 0, 105, 105, 105, 105, 105, 105, 0, 0, 0, 0, 210, 210, 0, 0, 0, 0, 315, 315, 336, 336, 0, 0, 384, 384, 0, 0, 0, 0, 420, 420, 0, 0, 0, 630, 630, 0, 0, 720, 729, 729, 756, 756, 0, 0, 0, 0, 945, 945, 0)),
    (-1, 'cyclic', 6, 3, 26127361, 0, 52254720, ((1, 3),),
     ('2 2 0 1 -1 -1 0 1 0 1 -1 -1 1 0 2 2 1 0 -1 -1 -1 -1 1 0 -1 -1 0 1 2 2 0 1 0 1 -1 -1 1 0 -1 -1 1 0 2 2 -1 -1 1 0 1 0 -1 -1 1 0 -1 -1 2 2 1 0 -1 -1 0 1 -1 -1 0 1 0 1 2 2',),
     (-1, 5, 5, 10, 0, 5, 16, 0, 0, 34, 50, 35, 40, 65, 70, 50, 55, 40, 80, 81, 45, 80, 130, 95, 115, 0, 0, 180, 135, 200, 136, 160, 176, 224, 160, 224, 160, 170, 250, 200, 220, 270, 0, 0, 300, 330, 285, 345, 360, 405, 324, 360, 396, 400, 440, 380, 460, 450, 495, 630)),
    (-1, 'cyclic', 15, 15, 10450945, 0, 20901888, ((1, 15),),
     ('0 -1 -1 0 -1 0 1 1 0 -1 -2 -2 0 -1 -1 0 2 0 1 1 0 -1 1 1 0 -1 -1 0 -1 0 1 1 0 2 1 1 2 0 1 1 1 1 0 -1 -1 0 0 -1 0 -1 -1 0 -1 0 -2 -2 0 -1 1 1 1 1 0 2 0 -1 -1 0 1 1 -1 0',),
     (1, -1, -3, -3, 0, -4, -4, 0, 0, -17, -17, -21, -21, -21, -21, -21, -21, -24, -24, -25, -25, -42, -42, -42, -42, 0, 0, -63, -63, -67, -67, -67, -67, -77, -77, -77, -77, -84, -84, -84, -84, -108, 0, 0, -126, -126, -126, -126, -144, -146, -146, -151, -151, -168, -168, -168, -168, -189, -189, -252)),
    (-1, 'cyclic', 30, 30, 5225473, 0, 10450944, ((11, 30),),
     ('0 1 1 0 1 0 2 2 -1 -1 0 1 1 0 -1 -1 -1 -1 0 1 0 1 -2 0 -1 -1 0 -2 0 1 1 0 1 0 -1 -1 -1 -1 0 1 0 1 1 0 -2 0 -1 -1 -2 0 -1 -1 -1 -1 0 1 0 1 1 0 0 1 1 0 -2 0 -1 -1 -1 -1 0 1',),
     (-1, 0, 2, 1, 0, 3, 1, 0, 0, 10, 7, 14, 13, 8, 7, 11, 10, 16, 8, 9, 16, 26, 16, 23, 19, 0, 0, 27, 36, 27, 40, 35, 32, 32, 45, 32, 45, 50, 34, 44, 40, 54, 0, 0, 66, 60, 69, 57, 72, 65, 81, 79, 72, 88, 80, 92, 76, 99, 90, 126)),
    (-1, 'cyclic', 42, 42, 3732481, 0, 7464960, ((1, 42),),
     ('-1 0 -1 0 1 1 -1 0 2 0 0 -1 -2 -2 1 1 0 -1 1 1 1 1 -1 0 -1 0 -1 0 1 1 2 0 -1 0 0 -1 -1 0 -1 0 1 1 -1 0 -1 0 0 2 1 1 1 1 0 2 1 1 1 1 -1 0 1 1 -2 -2 0 -1 1 1 1 1 -1 0',),
     (-1, 1, 0, 0, 0, 0, 0, 0, 0, 12, 12, 0, 0, 0, 0, 0, 0, 17, 17, 18, 18, 0, 0, 30, 30, 0, 0, 0, 0, 0, 0, 48, 48, 0, 0, 55, 55, 60, 60, 0, 0, 77, 0, 0, 0, 0, 90, 90, 0, 0, 0, 0, 0, 120, 120, 120, 120, 0, 0, 180)),
    (2, 'cyclic', 3, 3, 52254721, 0, 104509440, ((1, 3),),
     ('-1 -2 0 0 0 0 -1 -2 -1 1 0 0 0 0 1 -1 -2 -1 0 0 0 0 -2 -1 0 0 -2 -1 1 -1 0 0 0 0 -2 -1 -1 1 0 0 0 0 -1 -2 -1 -2 0 0 -1 -2 0 0 0 0 -1 1 -1 -2 0 0 0 0 -2 -1 -2 -1 0 0 0 0 1 -1',),
     (-3, 3, -6, -6, 0, -3, -3, 0, 0, 15, 15, 12, -15, -15, 12, -15, -15, 6, 6, -18, -18, -3, -3, 24, 24, 0, 0, 36, 36, 6, 6, 6, 6, -24, -24, -24, -24, 21, 21, -33, -33, -54, 0, 0, -9, -9, -9, -9, 36, 0, 0, -27, -27, 42, 42, -12, -12, 27, 27, -18)),
    (1, 'cyclic', 6, 6, 26127361, 0, 52254720, ((1, 6),),
     ('1 2 0 0 0 0 1 2 1 -1 0 0 0 0 -1 1 2 1 0 0 0 0 2 1 0 0 2 1 -1 1 0 0 0 0 2 1 1 -1 0 0 0 0 1 2 1 2 0 0 1 2 0 0 0 0 1 -1 1 2 0 0 0 0 2 1 2 1 0 0 0 0 -1 1',),
     (3, -3, 0, 0, 0, 0, 0, 0, 0, -15, -15, 0, 0, 0, 0, 0, 0, -6, -6, 18, 18, 0, 0, -24, -24, 0, 0, 0, 0, 0, 0, -6, -6, 0, 0, 24, 24, -21, -21, 0, 0, 54, 0, 0, 0, 0, 9, 9, 0, 0, 0, 0, 0, -42, -42, 12, 12, 0, 0, 18)),
    (1, 'cyclic', 6, 3, 26127361, 0, 52254720, ((2, 3),),
     ('0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0',),
     (-4, 4, 7, 7, 0, 13, 13, 0, 0, 40, 40, 57, 57, 57, 57, 49, 49, 64, 64, 68, 68, 106, 106, 108, 108, 0, 0, 155, 155, 176, 176, 160, 160, 192, 192, 192, 192, 216, 216, 212, 212, 264, 0, 0, 318, 318, 324, 324, 368, 369, 369, 372, 372, 416, 416, 416, 416, 465, 465, 632)),
    (-1, 'cyclic', 12, 12, 13063681, 0, 26127360, ((1, 12),),
     ('2 1 0 0 -1 -2 0 0 0 0 -1 -2 0 0 -2 -1 0 0 -2 -1 1 2 0 0 -1 1 0 0 -1 1 0 0 0 0 -1 -2 0 0 -2 -1 0 0 1 2 -2 -1 0 0 0 0 1 -1 0 0 1 2 1 2 0 0 -1 1 0 0 -1 -2 0 0 0 0 -1 1',),
     (2, -2, -4, -4, 0, -4, -4, 0, 0, -20, -20, -24, -24, -24, -24, -28, -28, -32, -32, -34, -34, -52, -52, -54, -54, 0, 0, -80, -80, -80, -80, -80, -80, -96, -96, -96, -96, -108, -108, -104, -104, -132, 0, 0, -156, -156, -162, -162, -176, -180, -180, -192, -192, -208, -208, -208, -208, -240, -240, -316)),
    (-1, 'cyclic', 6, 6, 26127361, 0, 52254720, ((5, 6),),
     ('-1 1 0 0 0 0 -1 -2 -1 1 0 0 0 0 1 2 -2 -1 0 0 0 0 -2 -1 0 0 -2 -1 -2 -1 0 0 0 0 1 2 -1 1 0 0 0 0 2 1 2 1 0 0 -1 -2 0 0 0 0 -1 -2 2 1 0 0 0 0 -2 -1 1 2 0 0 0 0 -2 -1',),
     (-2, 2, -2, -2, 0, -2, -2, 0, 0, 8, 8, 6, -6, -6, 6, -8, -8, 2, 2, -8, -8, -2, -2, 12, 12, 0, 0, 20, 20, 2, 2, 2, 2, -12, -12, -12, -12, 12, 12, -16, -16, -24, 0, 0, -6, -6, -6, -6, 20, 0, 0, -12, -12, 22, 22, -8, -8, 12, 12, -8)),
    (-1, 'cyclic', 12, 12, 13063681, 0, 26127360, ((5, 12),),
     ('-1 0 2 0 1 1 -1 0 1 1 1 1 -2 -2 1 1 0 -1 1 1 0 -1 0 -1 0 -1 0 -1 -1 0 0 -1 -1 0 2 0 1 1 1 1 0 -1 1 1 0 2 0 -1 -1 0 -1 0 1 1 2 0 1 1 1 1 0 -1 0 -1 2 0 0 -1 -1 0 -1 0',),
     (1, -1, 1, 1, 0, 1, 1, 0, 0, -4, -4, -3, 3, 3, -3, 4, 4, -1, -1, 4, 4, 1, 1, -6, -6, 0, 0, -10, -10, -1, -1, -1, -1, 6, 6, 6, 6, -6, -6, 8, 8, 12, 0, 0, 3, 3, 3, 3, -10, 0, 0, 6, 6, -11, -11, 4, 4, -6, -6, 4)),
    (-1, 'cyclic', 12, 6, 13063681, 0, 26127360, ((5, 6),),
     ('1 0 -2 0 -1 -1 1 0 -1 -1 -1 -1 2 2 -1 -1 0 1 -1 -1 0 1 0 1 0 1 0 1 1 0 0 1 1 0 -2 0 -1 -1 -1 -1 0 1 -1 -1 0 -2 0 1 1 0 1 0 -1 -1 -2 0 -1 -1 -1 -1 0 1 0 1 -2 0 0 1 1 0 1 0',),
     (0, 0, -2, -2, 0, 0, 0, 0, 0, 4, 4, 2, -4, -4, 2, -4, -4, 2, 2, -4, -4, 0, 0, 6, 6, 0, 0, 8, 8, 2, 2, 2, 2, -6, -6, -6, -6, 4, 4, -8, -8, -16, 0, 0, -2, -2, -2, -2, 8, 0, 0, -8, -8, 10, 10, -2, -2, 8, 8, -4)),
    (-1, 'cyclic', 6, 6, 26127361, 0, 52254720, ((5, 6),),
     ('-1 -1 -2 0 -1 -1 -1 -1 0 1 -1 -1 2 2 1 0 -1 -1 -1 -1 0 1 -1 -1 0 1 -1 -1 0 -2 0 1 1 0 0 1 0 1 -1 -1 0 1 0 -2 1 0 0 1 -1 -1 1 0 -1 -1 -1 -1 0 -2 -1 -1 0 1 -1 -1 0 1 0 1 1 0 0 -2',),
     (3, -3, 0, 0, 0, 0, 0, 0, 0, -6, -6, 0, 0, 0, 0, 0, 0, -15, -15, -9, -9, 0, 0, 3, 3, 0, 0, 0, 0, 0, 0, -6, -6, 0, 0, -12, -12, -12, -12, 0, 0, 0, 0, 0, 0, 0, 9, 9, 0, 0, 0, 0, 0, 3, 3, -6, -6, 0, 0, 18)),
    (1, 'cyclic', 6, 6, 26127361, 0, 52254720, ((5, 6),),
     ('-1 0 2 0 0 -1 0 -1 -1 0 0 -1 -2 -2 1 1 -1 0 -1 0 1 1 -1 0 -1 0 -1 0 0 -1 0 2 -1 0 0 -1 -1 0 -1 0 0 2 0 -1 -1 0 0 -1 0 -1 0 -1 1 1 1 1 0 -1 -2 -2 -1 0 -1 0 0 -1 0 -1 2 0 0 -1',),
     (2, -2, -2, -2, 0, -2, -2, 0, 0, -2, -2, -6, 0, 0, -6, -2, -2, -8, -8, -4, -4, -8, -8, 0, 0, 0, 0, -4, -4, -4, -4, -2, -2, -6, -6, -6, -6, -6, -6, 2, 2, 0, 0, 0, 6, 6, 6, 6, 8, 0, 0, 0, 0, 2, 2, -4, -4, 0, 0, 8)),
    (1, 'cyclic', 12, 6, 13063681, 0, 26127360, ((1, 6),),
     ('0 0 -2 -1 -2 -1 0 0 0 0 1 2 0 0 1 2 -2 -1 0 0 0 0 -2 -1 -1 1 0 0 0 0 -1 -2 -1 1 0 0 0 0 1 -1 -2 -1 0 0 0 0 1 -1 -1 -2 0 0 0 0 -1 1 -1 1 0 0 2 1 0 0 0 0 2 1 -1 1 0 0',),
     (0, 1, 1, 0, 0, 2, 2, 0, 0, 2, 2, 3, 2, 1, 3, 1, 0, 4, 3, 3, 2, 3, 4, -2, -1, 0, 0, 2, 3, 1, 1, 2, 2, 3, 3, 3, 3, 3, 3, -2, -2, 0, 0, 0, -2, -1, -1, -2, -5, 0, 0, 0, 0, -1, 0, 1, 1, 0, 0, -5)),
    (1, 'cyclic', 18, 6, 8709121, 0, 17418240, ((1, 6),),
     ('1 2 1 2 0 0 0 0 1 -1 0 0 1 -1 1 2 0 0 0 0 1 2 0 0 0 0 0 0 -1 1 2 1 0 0 2 1 1 -1 -2 -1 0 0 0 0 1 -1 0 0 0 0 0 0 -1 1 -1 1 0 0 -1 -2 0 0 0 0 2 1 -1 1 0 0 2 1',),
     (2, -2, 0, 0, 0, 0, 0, -3, -3, -1, -1, 0, 0, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, -1, -1, 0, 0, 0)),
    (-1, 'cyclic', 18, 3, 8709121, 0, 17418240, ((1, 3),),
     ('-2 -1 -2 -1 0 0 0 0 1 2 0 0 1 2 -2 -1 0 0 0 0 -2 -1 0 0 0 0 0 0 -1 -2 -1 1 0 0 -1 1 1 2 1 -1 0 0 0 0 1 2 0 0 0 0 0 0 -1 -2 -1 -2 0 0 2 1 0 0 0 0 -1 1 -1 -2 0 0 -1 1',),
     (0, 0, 2, 2, 0, 1, 1, 0, 0, 0, 0, -1, -1, -1, -1, -1, -1, 0, 0, 0, 0, -2, -2, 0, 0, -3, -3, 0, 0, 1, 1, 0, 0, 2, 2, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
    (1, 'cyclic', 9, 9, 17418241, 0, 34836480, ((2, 9),),
     ('-1 1 -1 1 0 0 0 0 2 1 0 0 2 1 -1 1 0 0 0 0 -1 1 0 0 0 0 0 0 -2 -1 1 2 0 0 1 2 2 1 -1 -2 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 1 -1 0 0 0 0 1 2 -2 -1 0 0 1 2',),
     (1, -1, 2, 2, 0, 1, 1, 0, 0, -5, -5, -4, 5, 5, -4, 5, 5, -2, -2, 6, 6, 1, 1, -8, -8, 0, 0, -12, -12, -2, -2, -2, -2, 8, 8, 8, 8, -7, -7, 11, 11, 18, 0, 0, 3, 3, 3, 3, -12, 0, 0, 9, 9, -14, -14, 4, 4, -9, -9, 6)),
    (-1, 'cyclic', 9, 3, 17418241, 0, 34836480, ((2, 3),),
     ('-1 1 -1 1 0 0 0 0 2 1 0 0 2 1 -1 1 0 0 0 0 -1 1 0 0 0 0 0 0 -2 -1 1 2 0 0 1 2 2 1 -1 -2 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 1 -1 0 0 0 0 1 2 -2 -1 0 0 1 2',),
     (-1, 1, 1, 1, 0, 2, 2, -3, -3, -1, -1, 1, -2, -2, 1, -2, -2, 2, 2, 0, 0, -1, -1, -1, -1, 3, 3, 0, 0, -1, -1, -1, -1, 1, 1, 1, 1, -2, -2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, -1, -1, 0, 0, 0)),
    (1, 'cyclic', 9, 3, 17418241, 0, 34836480, ((2, 3),),
     ('-1 -2 -1 -2 0 0 0 0 -1 1 0 0 -1 1 -1 -2 0 0 0 0 -1 -2 0 0 0 0 0 0 1 -1 -2 -1 0 0 -2 -1 -1 1 2 1 0 0 0 0 -1 1 0 0 0 0 0 0 1 -1 1 -1 0 0 1 2 0 0 0 0 -2 -1 1 -1 0 0 -2 -1',),
     (2, -2, 1, 1, 0, -1, -1, -3, -3, -1, -1, -2, 1, 1, -2, 1, 1, -1, -1, 0, 0, -1, -1, 2, 2, 3, 3, 0, 0, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, -2, -2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, -1, -1, 0, 0, 0)),
    (-2, 'cyclic', 9, 3, 17418241, 0, 34836480, ((1, 3),),
     ('2 1 2 1 0 0 0 0 -1 -2 0 0 -1 -2 2 1 0 0 0 0 2 1 0 0 0 0 0 0 1 2 1 -1 0 0 1 -1 -1 -2 -1 1 0 0 0 0 -1 -2 0 0 0 0 0 0 1 2 1 2 0 0 -2 -1 0 0 0 0 1 -1 1 2 0 0 1 -1',),
     (1, -1, 2, 2, 0, 1, 1, 3, 3, -2, -2, -1, -1, -1, -1, -1, -1, 1, 1, 0, 0, -2, -2, 1, 1, -3, -3, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, -1, -1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, -2, -2, 0, 0, 0)),
    (-2, 'cyclic', 18, 6, 8709121, 0, 17418240, ((1, 6),),
     ('-1 -1 -2 0 1 0 1 0 0 1 1 0 0 1 -1 -1 -1 -1 -1 -1 -2 0 -1 -1 1 0 0 1 0 -2 0 1 -1 -1 0 1 2 2 1 0 1 0 1 0 0 1 1 0 0 1 -1 -1 -1 -1 -1 -1 1 0 2 2 1 0 0 1 0 1 0 -2 -1 -1 0 1',),
     (-1, 0, -1, -1, 1, 0, -1, -2, -1, 1, 1, 0, 0, 1, 1, 1, 0, -1, 0, 0, 0, 1, 1, -1, 0, 1, 2, 0, 0, -1, 0, 0, -1, -1, -1, -1, -1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 1, 1, 0, 0, 0)),
    (2, 'cyclic', 18, 18, 8622721, 345600, 17591040, ((5, 18),),
     ('0 -1 -2 -2 1 1 1 1 -1 0 1 1 -1 0 0 -1 0 -1 0 -1 -2 -2 0 -1 1 1 -1 0 2 0 -1 0 0 -1 -1 0 0 2 1 1 1 1 1 1 -1 0 1 1 -1 0 0 -1 0 -1 0 -1 1 1 0 2 1 1 -1 0 -1 0 2 0 0 -1 -1 0',),
     (0, 1, -1, -1, -1, 0, -1, -1, 1, 1, 4, 3, -3, -2, 1, -2, -3, 0, 2, -3, -3, 1, -2, 6, 2, -2, 2, 6, 6, 2, 0, 2, 0, -4, -4, -4, -4, 3, 4, -6, -5, -9, -3, -2, -3, 0, 0, -3, 6, 0, 0, -6, -3, 6, 8, -2, -2, 6, 3, -3)),
    (1, 'cyclic', 18, 6, 8622721, 345600, 17591040, ((5, 6),),
     ('0 -1 -2 -2 1 1 1 1 -1 0 1 1 -1 0 0 -1 0 -1 0 -1 -2 -2 0 -1 1 1 -1 0 2 0 -1 0 0 -1 -1 0 0 2 1 1 1 1 1 1 -1 0 1 1 -1 0 0 -1 0 -1 0 -1 1 1 0 2 1 1 -1 0 -1 0 2 0 0 -1 -1 0',),
     (-1, 1, -1, 0, 1, 1, 0, 1, 2, 0, 1, 1, -1, 0, 1, 0, -1, 1, 0, 0, 0, 0, 1, -1, -1, -1, -2, 0, 0, -1, -1, -1, -1, -1, 0, 0, -1, -1, 0, 1, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0)),
    (-1, 'cyclic', 18, 3, 8622721, 0, 17245440, ((2, 3),),
     ('1 1 2 0 -1 0 -1 0 0 -1 -1 0 0 -1 1 1 1 1 1 1 2 0 1 1 -1 0 0 -1 0 2 0 -1 1 1 0 -1 -2 -2 -1 0 -1 0 -1 0 0 -1 -1 0 0 -1 1 1 1 1 1 1 -1 0 -2 -2 -1 0 0 -1 0 -1 0 2 1 1 0 -1',),
     (-1, 0, -1, -1, 1, -1, 0, -2, -1, 1, 1, 1, 1, 0, 0, 0, 1, -1, 0, 0, 0, 1, 1, -1, 0, 2, 1, 0, 0, 0, -1, 0, -1, -1, -1, -1, -1, 1, 0, 1, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 1, 1, 0, 0, 0)),
    (1, 'cyclic', 12, 6, 13063681, 0, 26127360, ((1, 6),),
     ('-1 -2 0 0 -1 1 0 0 0 0 -1 1 0 0 -2 -1 0 0 -2 -1 1 2 0 0 2 1 0 0 2 1 0 0 0 0 -1 1 0 0 -2 -1 0 0 1 -1 1 -1 0 0 0 0 1 -1 0 0 -2 -1 1 -1 0 0 2 1 0 0 -1 1 0 0 0 0 2 1',),
     (-1, 0, -1, -3, -1, 0, -1, -1, 1, 4, 3, 3, -5, -4, 3, -4, -3, 2, 2, -5, -5, -1, 0, 6, 6, 0, 0, 8, 8, 2, 2, 2, 2, -6, -6, -6, -6, 4, 5, -8, -9, -15, 1, 0, -1, -2, -1, -2, 8, 0, 0, -8, -7, 10, 10, -2, -2, 8, 7, -5)),
    (-1, 'cyclic', 12, 6, 13063681, 0, 26127360, ((1, 6),),
     ('2 1 0 0 -1 -2 0 0 0 0 -1 -2 0 0 1 -1 0 0 1 -1 -2 -1 0 0 -1 1 0 0 -1 1 0 0 0 0 -1 -2 0 0 1 -1 0 0 1 2 1 2 0 0 0 0 1 2 0 0 1 -1 1 2 0 0 -1 1 0 0 -1 -2 0 0 0 0 -1 1',),
     (1, 1, 0, 0, -1, 0, 0, -1, 1, -1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, 1, 0, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
    (-3, 'cyclic', 6, 3, 25868161, 0, 51736320, ((2, 3),),
     ('-2 -1 0 0 0 0 1 -1 -2 -1 0 0 0 0 -1 -2 2 1 0 0 0 0 2 1 0 0 2 1 2 1 0 0 0 0 -1 -2 -2 -1 0 0 0 0 -2 -1 1 -1 0 0 1 -1 0 0 0 0 -2 -1 -2 -1 0 0 0 0 2 1 -1 -2 0 0 0 0 2 1',),
     (2, -1, -2, -1, 0, -2, -4, 0, 0, -2, -4, -5, -1, -2, -7, -2, -1, -8, -7, -3, -6, -8, -7, 2, 1, 0, 0, -3, -6, -5, -1, -2, -4, -5, -7, -7, -5, -7, -5, 4, 2, 0, 0, 0, 3, 6, 3, 6, 9, 0, 0, 0, 0, 1, 2, -1, -5, 0, 0, 9)),
    (1, 'cyclic', 6, 6, 26127361, 0, 52254720, ((1, 6),),
     ('2 1 0 0 0 0 -1 1 2 1 0 0 0 0 1 2 -2 -1 0 0 0 0 -2 -1 0 0 -2 -1 -2 -1 0 0 0 0 1 2 2 1 0 0 0 0 2 1 -1 1 0 0 -1 1 0 0 0 0 2 1 2 1 0 0 0 0 -2 -1 1 2 0 0 0 0 -2 -1',),
     (2, -1, -1, -2, 0, -4, -2, 0, 0, -2, -4, -7, -2, -1, -5, -1, -2, -8, -7, -3, -6, -7, -8, 2, 1, 0, 0, -6, -3, -1, -5, -2, -4, -7, -5, -7, -5, -7, -5, 2, 4, 0, 0, 0, 6, 3, 3, 6, 9, 0, 0, 0, 0, 1, 2, -1, -5, 0, 0, 9)),
    (1, 'cyclic', 6, 3, 25868161, 0, 51736320, ((2, 3),),
     ('1 -1 1 2 1 2 0 0 0 0 0 0 1 -1 1 -1 -2 -1 0 0 0 0 0 0 0 0 0 0 0 0 2 1 -1 1 2 1 0 0 0 0 0 0 -1 -2 -1 -2 2 1 1 2 1 -1 1 2 0 0 0 0 0 0 0 0 0 0 0 0 2 1 -1 -2 -1 -2',),
     (1, 1, -1, 1, 0, -1, 1, 0, 0, -1, 1, 2, -2, 2, -2, -1, 1, -1, 1, -3, 3, -1, 1, -2, 2, 0, 0, -3, 3, -1, 1, -1, 1, 2, -2, -2, 2, -2, 2, -1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 1, 1, -1, 0, 0, 0)),
    (3, 'elem2(Irr E, realised)', 768, 6, 191971, 40500, 424440, ((1, 2), (1, 2), (1, 2), (1, 3), (0, 1), (1, 2), (1, 2), (0, 1), (0, 1)),
     ('0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '-2 0 1 0 1 0 1 0 -1 -1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 0 1 -2 0 0 1 0 -2 0 1 0 1 1 0 -1 -1 1 0 1 0 1 0 -2 0 -1 -1 0 1 1 0 1 0 -2 0 1 0 -1 -1 0 1 1 0 1 0 1 0 1 0 2 2 0 1',
      '1 0 1 0 -1 -1 -2 0 1 0 0 1 1 0 -2 0 -1 -1 1 0 1 0 0 1 0 1 0 1 -2 0 0 1 0 1 -1 -1 -2 0 1 0 -1 -1 1 0 1 0 0 1 1 0 1 0 -1 -1 1 0 -2 0 0 1 -1 -1 -1 -1 0 1 -1 -1 -1 -1 -2 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0',
      '-1 0 1 1 0 -1 2 0 0 -1 1 1 0 -1 2 0 1 1 0 -1 1 1 -1 0 1 1 0 -1 2 0 1 1 -1 0 0 -1 2 0 1 1 0 -1 -1 0 0 -1 1 1 1 1 0 -1 -1 0 1 1 2 0 0 -1 0 -1 -1 0 1 1 0 -1 1 1 2 0',
      '-2 0 0 1 1 0 1 0 -1 -1 1 0 -1 -1 1 0 2 2 -1 -1 0 1 -1 -1 1 0 0 -2 1 0 1 0 -1 -1 1 0 1 0 0 1 1 0 -2 0 -1 -1 1 0 0 1 -1 -1 0 1 0 1 -2 0 0 1 1 0 0 1 1 0 1 0 -1 -1 -2 0',
      '1 0 -1 -1 0 1 -2 0 0 1 -1 -1 0 1 1 0 2 2 0 1 -1 -1 1 0 -1 -1 0 -2 1 0 -1 -1 1 0 0 1 -2 0 -1 -1 0 1 1 0 0 1 -1 -1 -1 -1 0 1 1 0 -1 -1 1 0 0 -2 0 1 1 0 -1 -1 0 1 2 2 1 0',
      '1 0 -1 -1 0 1 -2 0 0 1 -1 -1 0 1 -2 0 -1 -1 0 1 -1 -1 1 0 -1 -1 0 1 -2 0 -1 -1 1 0 0 1 -2 0 -1 -1 0 1 1 0 0 1 -1 -1 -1 -1 0 1 1 0 -1 -1 -2 0 0 1 0 1 1 0 -1 -1 0 1 -1 -1 -2 0'),
     (0, -1, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, -4, -4, -1, 0, 0, -2, -4, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, -5, -1, -2, -7, 0, 0, -3, 0, 0, 0, 0, -6, -9, 0, 0, 0, 0, 0, -5, -6, -3, -8, 0, 0, -10)),
    (1, 'elem2(Irr E, realised)', 384, 6, 383941, 16200, 784080, ((1, 2), (0, 1), (1, 2), (0, 1), (1, 3), (1, 2), (0, 1), (0, 1)),
     ('3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '1 0 1 0 -1 -1 -2 0 1 0 0 1 1 0 1 0 2 2 1 0 1 0 0 1 0 1 0 -2 1 0 0 1 0 1 -1 -1 -2 0 1 0 -1 -1 1 0 1 0 0 1 1 0 1 0 -1 -1 1 0 1 0 0 -2 -1 -1 -1 -1 0 1 -1 -1 2 2 1 0',
      '0 0 0 0 0 0 1 2 -2 -1 1 -1 2 1 -1 1 -1 -2 0 0 0 0 0 0 -1 1 -1 1 -1 1 0 0 0 0 0 0 -1 -2 -1 1 2 1 0 0 0 0 0 0 0 0 0 0 0 0 1 -1 1 -1 1 -1 0 0 0 0 0 0 -2 -1 1 2 1 -1',
      '0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 -3 -3 0 0',
      '1 0 -1 -1 0 1 -2 0 0 1 -1 -1 0 1 1 0 2 2 0 1 -1 -1 1 0 -1 -1 0 -2 1 0 -1 -1 1 0 0 1 -2 0 -1 -1 0 1 1 0 0 1 -1 -1 -1 -1 0 1 1 0 -1 -1 1 0 0 -2 0 1 1 0 -1 -1 0 1 2 2 1 0',
      '-1 0 1 1 0 -1 2 0 0 -1 1 1 0 -1 2 0 1 1 0 -1 1 1 -1 0 1 1 0 -1 2 0 1 1 -1 0 0 -1 2 0 1 1 0 -1 -1 0 0 -1 1 1 1 1 0 -1 -1 0 1 1 2 0 0 -1 0 -1 -1 0 1 1 0 -1 1 1 2 0'),
     (1, 0, 0, 0, 0, 0, 0, 0, 0, -2, 0, 0, 0, 0, 0, 0, 0, -6, 0, -1, -6, 0, 0, -6, -3, 0, 0, 0, 0, 0, 0, -4, -2, 0, 0, -2, -10, -13, -3, 0, 0, -7, 0, 0, 0, 0, -16, -9, 0, 0, 0, 0, 0, -14, -10, -17, -7, 0, 0, -20)),
    (-1, 'elem2(Irr E, realised)', 384, 6, 383941, 16200, 784080, ((1, 2), (0, 1), (0, 1), (0, 1), (1, 3), (1, 2), (0, 1), (0, 1)),
     ('3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '1 0 1 0 -1 -1 -2 0 1 0 0 1 1 0 1 0 2 2 1 0 1 0 0 1 0 1 0 -2 1 0 0 1 0 1 -1 -1 -2 0 1 0 -1 -1 1 0 1 0 0 1 1 0 1 0 -1 -1 1 0 1 0 0 -2 -1 -1 -1 -1 0 1 -1 -1 2 2 1 0',
      '0 0 0 0 0 0 1 2 -2 -1 1 -1 2 1 -1 1 -1 -2 0 0 0 0 0 0 -1 1 -1 1 -1 1 0 0 0 0 0 0 -1 -2 -1 1 2 1 0 0 0 0 0 0 0 0 0 0 0 0 1 -1 1 -1 1 -1 0 0 0 0 0 0 -2 -1 1 2 1 -1',
      '0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 -3 -3 0 0',
      '1 0 -1 -1 0 1 -2 0 0 1 -1 -1 0 1 1 0 2 2 0 1 -1 -1 1 0 -1 -1 0 -2 1 0 -1 -1 1 0 0 1 -2 0 -1 -1 0 1 1 0 0 1 -1 -1 -1 -1 0 1 1 0 -1 -1 1 0 0 -2 0 1 1 0 -1 -1 0 1 2 2 1 0',
      '-1 0 1 1 0 -1 2 0 0 -1 1 1 0 -1 2 0 1 1 0 -1 1 1 -1 0 1 1 0 -1 2 0 1 1 -1 0 0 -1 2 0 1 1 0 -1 -1 0 0 -1 1 1 1 1 0 -1 -1 0 1 1 2 0 0 -1 0 -1 -1 0 1 1 0 -1 1 1 2 0'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, -2, 0, 0, 0, 0, 0, 0, 0, -4, 0, 0, -4, 0, 0, -4, -2, 0, 0, 0, 0, 0, 0, -6, -4, 0, 0, -2, -10, -12, -2, 0, 0, -8, 0, 0, 0, 0, -14, -6, 0, 0, 0, 0, 0, -16, -10, -18, -8, 0, 0, -20)),
    (1, 'elem2(Irr E, realised)', 384, 6, 383941, 48600, 816480, ((1, 2), (1, 2), (0, 1), (1, 2), (1, 3), (1, 2), (0, 1), (0, 1)),
     ('3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '1 0 1 0 -1 -1 -2 0 1 0 0 1 1 0 1 0 2 2 1 0 1 0 0 1 0 1 0 -2 1 0 0 1 0 1 -1 -1 -2 0 1 0 -1 -1 1 0 1 0 0 1 1 0 1 0 -1 -1 1 0 1 0 0 -2 -1 -1 -1 -1 0 1 -1 -1 2 2 1 0',
      '0 0 0 0 0 0 1 2 -2 -1 1 -1 2 1 -1 1 -1 -2 0 0 0 0 0 0 -1 1 -1 1 -1 1 0 0 0 0 0 0 -1 -2 -1 1 2 1 0 0 0 0 0 0 0 0 0 0 0 0 1 -1 1 -1 1 -1 0 0 0 0 0 0 -2 -1 1 2 1 -1',
      '0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 -3 -3 0 0',
      '1 0 -1 -1 0 1 -2 0 0 1 -1 -1 0 1 1 0 2 2 0 1 -1 -1 1 0 -1 -1 0 -2 1 0 -1 -1 1 0 0 1 -2 0 -1 -1 0 1 1 0 0 1 -1 -1 -1 -1 0 1 1 0 -1 -1 1 0 0 -2 0 1 1 0 -1 -1 0 1 2 2 1 0',
      '-1 0 1 1 0 -1 2 0 0 -1 1 1 0 -1 2 0 1 1 0 -1 1 1 -1 0 1 1 0 -1 2 0 1 1 -1 0 0 -1 2 0 1 1 0 -1 -1 0 0 -1 1 1 1 1 0 -1 -1 0 1 1 2 0 0 -1 0 -1 -1 0 1 1 0 -1 1 1 2 0'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, -2, -2, 0, 0, 0, 0, 0, 0, -1, -1, -1, -1, 0, 0, -3, -3, 0, 0, 0, 0, 0, 0, -7, -7, 0, 0, -6, -6, -5, -5, 0, 0, -10, 0, 0, 0, 0, -8, -8, 0, 0, 0, 0, 0, -14, -14, -14, -14, 0, 0, -19)),
    (2, 'elem2(Irr E, realised)', 384, 6, 383941, 48600, 816480, ((1, 2), (1, 2), (1, 2), (1, 2), (1, 3), (1, 2), (0, 1), (0, 1)),
     ('3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '1 0 1 0 -1 -1 -2 0 1 0 0 1 1 0 1 0 2 2 1 0 1 0 0 1 0 1 0 -2 1 0 0 1 0 1 -1 -1 -2 0 1 0 -1 -1 1 0 1 0 0 1 1 0 1 0 -1 -1 1 0 1 0 0 -2 -1 -1 -1 -1 0 1 -1 -1 2 2 1 0',
      '0 0 0 0 0 0 1 2 -2 -1 1 -1 2 1 -1 1 -1 -2 0 0 0 0 0 0 -1 1 -1 1 -1 1 0 0 0 0 0 0 -1 -2 -1 1 2 1 0 0 0 0 0 0 0 0 0 0 0 0 1 -1 1 -1 1 -1 0 0 0 0 0 0 -2 -1 1 2 1 -1',
      '0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 -3 -3 0 0',
      '1 0 -1 -1 0 1 -2 0 0 1 -1 -1 0 1 1 0 2 2 0 1 -1 -1 1 0 -1 -1 0 -2 1 0 -1 -1 1 0 0 1 -2 0 -1 -1 0 1 1 0 0 1 -1 -1 -1 -1 0 1 1 0 -1 -1 1 0 0 -2 0 1 1 0 -1 -1 0 1 2 2 1 0',
      '-1 0 1 1 0 -1 2 0 0 -1 1 1 0 -1 2 0 1 1 0 -1 1 1 -1 0 1 1 0 -1 2 0 1 1 -1 0 0 -1 2 0 1 1 0 -1 -1 0 0 -1 1 1 1 1 0 -1 -1 0 1 1 2 0 0 -1 0 -1 -1 0 1 1 0 -1 1 1 2 0'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0, 0, 0, -2, -2, -2, -2, 0, 0, -3, -3, 0, 0, 0, 0, 0, 0, -5, -5, 0, 0, -6, -6, -7, -7, 0, 0, -8, 0, 0, 0, 0, -10, -10, 0, 0, 0, 0, 0, -13, -13, -13, -13, 0, 0, -20)),
    (1, 'elem2(Irr E, realised)', 60, 3, 2586817, 0, 5173632, ((0, 1), (0, 1), (1, 3)),
     ('-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '2 0 1 1 -1 0 1 1 1 1 -1 0 0 -1 2 0 0 -1 -1 0 -1 0 0 -1 -1 0 1 1 2 0 1 1 1 1 -1 0 0 -1 -1 0 0 -1 2 0 -1 0 0 -1 0 -1 -1 0 0 -1 -1 0 2 0 0 -1 -1 0 1 1 -1 0 1 1 1 1 2 0',
      '0 -1 -1 0 -1 0 1 1 0 -1 -2 -2 0 -1 -1 0 2 0 1 1 0 -1 1 1 0 -1 -1 0 -1 0 1 1 0 2 1 1 2 0 1 1 1 1 0 -1 -1 0 0 -1 0 -1 -1 0 -1 0 -2 -2 0 -1 1 1 1 1 0 2 0 -1 -1 0 1 1 -1 0'),
     (0, 0, 1, 2, 0, 1, 4, 0, 0, 0, 0, 7, 8, 13, 14, 10, 11, 0, 0, 0, 0, 16, 26, 0, 0, 0, 0, 36, 27, 40, 28, 0, 0, 44, 32, 0, 0, 0, 0, 40, 44, 0, 0, 0, 60, 66, 0, 0, 72, 81, 64, 72, 80, 0, 0, 0, 0, 90, 99, 0)),
    (-3, 'elem2(Irr E, realised)', 60, 15, 2586817, 0, 5173632, ((0, 1), (0, 1), (7, 15)),
     ('-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '2 0 1 1 -1 0 1 1 1 1 -1 0 0 -1 2 0 0 -1 -1 0 -1 0 0 -1 -1 0 1 1 2 0 1 1 1 1 -1 0 0 -1 -1 0 0 -1 2 0 -1 0 0 -1 0 -1 -1 0 0 -1 -1 0 2 0 0 -1 -1 0 1 1 -1 0 1 1 1 1 2 0',
      '0 -1 -1 0 -1 0 1 1 0 -1 -2 -2 0 -1 -1 0 2 0 1 1 0 -1 1 1 0 -1 -1 0 -1 0 1 1 0 2 1 1 2 0 1 1 1 1 0 -1 -1 0 0 -1 0 -1 -1 0 -1 0 -2 -2 0 -1 1 1 1 1 0 2 0 -1 -1 0 1 1 -1 0'),
     (0, 0, -1, -2, 0, -1, -3, 0, 0, 0, 0, -7, -8, -13, -14, -10, -11, 0, 0, 0, 0, -16, -26, 0, 0, 0, 0, -36, -27, -40, -27, 0, 0, -45, -32, 0, 0, 0, 0, -40, -44, 0, 0, 0, -60, -66, 0, 0, -72, -81, -65, -72, -79, 0, 0, 0, 0, -90, -99, 0)),
    (1, 'elem2(Irr E, realised)', 48, 6, 3168721, 259200, 6596640, ((1, 2), (0, 1), (0, 1), (0, 1), (1, 3)),
     ('3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0',
      '-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0',
      '0 1 1 0 2 2 0 1 0 1 0 1 0 1 1 0 -1 -1 0 -2 0 1 0 1 -2 0 -1 -1 0 1 1 0 1 0 1 0 1 0 2 2 0 1 1 0 1 0 1 0 -1 -1 0 1 1 0 -1 -1 -1 -1 2 2 -1 -1 0 1 1 0 -1 -1 2 2 -1 -1'),
     (0, 0, 0, -1, 0, 0, -1, 0, 0, 0, 0, -1, 1, -1, 1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 2, -1, 1, 0, 0, 0, -1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
    (1, 'elem2(Irr E, realised)', 48, 6, 3168721, 129600, 6467040, ((1, 2), (1, 2), (0, 1), (1, 2), (2, 3)),
     ('3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0',
      '-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0',
      '0 1 1 0 2 2 0 1 0 1 0 1 0 1 1 0 -1 -1 0 -2 0 1 0 1 -2 0 -1 -1 0 1 1 0 1 0 1 0 1 0 2 2 0 1 1 0 1 0 1 0 -1 -1 0 1 1 0 -1 -1 -1 -1 2 2 -1 -1 0 1 1 0 -1 -1 2 2 -1 -1'),
     (1, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, -1, 0, -1, 2, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, -1, 1, -1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, -1)),
    (1, 'elem2(Irr E, realised)', 48, 6, 3168721, 129600, 6467040, ((1, 2), (0, 1), (0, 1), (1, 2), (1, 3)),
     ('3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0',
      '-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0',
      '0 1 1 0 2 2 0 1 0 1 0 1 0 1 1 0 -1 -1 0 -2 0 1 0 1 -2 0 -1 -1 0 1 1 0 1 0 1 0 1 0 2 2 0 1 1 0 1 0 1 0 -1 -1 0 1 1 0 -1 -1 -1 -1 2 2 -1 -1 0 1 1 0 -1 -1 2 2 -1 -1'),
     (0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, -1, 1, -1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, -2, 0, -1, 0, 0, -1, 1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
    (-1, 'elem2(Irr E, realised)', 96, 6, 1600561, 64800, 3265920, ((0, 1), (0, 1), (0, 1), (0, 1), (1, 2), (1, 3)),
     ('2 1 2 1 0 0 0 0 -1 -2 0 0 -1 1 -1 -2 0 0 0 0 -1 -2 0 0 0 0 0 0 1 -1 -2 -1 0 0 -2 -1 0 0 0 0 1 -1 1 2 0 0 1 -1 2 1 -1 -2 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 1 -1',
      '2 1 -1 1 0 0 0 0 -1 -2 0 0 2 1 -1 -2 0 0 0 0 -1 1 0 0 0 0 0 0 1 -1 1 2 0 0 -2 -1 0 0 0 0 1 2 1 2 0 0 1 2 2 1 2 1 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 1 2 0 0 1 -1',
      '0 0 0 0 0 0 0 0 0 -3 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 -3 0 0 0 0 0 3 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0',
      '0 0 0 0 0 0 0 0 0 3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '-1 -2 0 0 0 0 -1 -2 -1 1 0 0 0 0 1 -1 -2 -1 0 0 0 0 -2 -1 0 0 -2 -1 1 -1 0 0 0 0 -2 -1 -1 1 0 0 0 0 -1 -2 -1 -2 0 0 -1 -2 0 0 0 0 -1 1 -1 -2 0 0 0 0 -2 -1 -2 -1 0 0 0 0 1 -1'),
     (-1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, -2, -2, 0, 0, 1, 2, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, -2, -1, 1, 2, 0, 0, -3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2, -1, 0, 0, 0, -2)),
    (-1, 'elem2(Irr E, realised)', 48, 12, 3201121, 129600, 6531840, ((1, 2), (0, 1), (1, 4), (1, 3), (1, 2)),
     ('0 0 0 0 0 0 0 0 0 3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0',
      '2 1 -1 1 0 0 0 0 -1 -2 0 0 2 1 -1 -2 0 0 0 0 -1 1 0 0 0 0 0 0 1 -1 1 2 0 0 -2 -1 0 0 0 0 1 2 1 2 0 0 1 2 2 1 2 1 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 1 2 0 0 1 -1',
      '-1 -2 0 0 0 0 -1 -2 -1 1 0 0 0 0 1 -1 -2 -1 0 0 0 0 -2 -1 0 0 -2 -1 1 -1 0 0 0 0 -2 -1 -1 1 0 0 0 0 -1 -2 -1 -2 0 0 -1 -2 0 0 0 0 -1 1 -1 -2 0 0 0 0 -2 -1 -2 -1 0 0 0 0 1 -1',
      '0 0 0 0 0 0 0 0 0 -3 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 -3 0 0 0 0 0 3 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0'),
     (0, 0, -1, 0, 0, -1, 0, 0, 0, 0, 0, 1, -1, -2, 2, -1, -3, 0, 0, 0, 0, -1, 0, 0, 0, 3, -3, 5, 5, 0, 1, 0, 0, -2, -4, 0, 0, 0, 0, -3, -5, 0, 0, 3, 0, -3, 0, 0, 5, 0, 0, -3, -3, 0, 0, 0, 0, 3, 3, 0)),
    (1, 'elem2(Irr E, realised)', 48, 12, 3201121, 129600, 6531840, ((0, 1), (1, 2), (3, 4), (2, 3), (1, 2)),
     ('0 0 0 0 0 0 0 0 0 3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0',
      '2 1 -1 1 0 0 0 0 -1 -2 0 0 2 1 -1 -2 0 0 0 0 -1 1 0 0 0 0 0 0 1 -1 1 2 0 0 -2 -1 0 0 0 0 1 2 1 2 0 0 1 2 2 1 2 1 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 1 2 0 0 1 -1',
      '-1 -2 0 0 0 0 -1 -2 -1 1 0 0 0 0 1 -1 -2 -1 0 0 0 0 -2 -1 0 0 -2 -1 1 -1 0 0 0 0 -2 -1 -1 1 0 0 0 0 -1 -2 -1 -2 0 0 -1 -2 0 0 0 0 -1 1 -1 -2 0 0 0 0 -2 -1 -2 -1 0 0 0 0 1 -1',
      '0 0 0 0 0 0 0 0 0 -3 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 -3 0 0 0 0 0 3 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0'),
     (0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, -2, 2, 1, -1, 3, 1, 0, 0, 0, 0, 0, 1, 0, 0, 3, -3, -5, -5, -1, 0, 0, 0, 4, 2, 0, 0, 0, 0, 5, 3, 0, 0, 3, 3, 0, 0, 0, -5, 0, 0, 3, 3, 0, 0, 0, 0, -3, -3, 0)),
    (1, 'elem2(Irr E, realised)', 48, 12, 3201121, 259200, 6661440, ((1, 2), (1, 2), (3, 4), (1, 3), (1, 2)),
     ('0 0 0 0 0 0 0 0 0 3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0',
      '2 1 -1 1 0 0 0 0 -1 -2 0 0 2 1 -1 -2 0 0 0 0 -1 1 0 0 0 0 0 0 1 -1 1 2 0 0 -2 -1 0 0 0 0 1 2 1 2 0 0 1 2 2 1 2 1 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 1 2 0 0 1 -1',
      '-1 -2 0 0 0 0 -1 -2 -1 1 0 0 0 0 1 -1 -2 -1 0 0 0 0 -2 -1 0 0 -2 -1 1 -1 0 0 0 0 -2 -1 -1 1 0 0 0 0 -1 -2 -1 -2 0 0 -1 -2 0 0 0 0 -1 1 -1 -2 0 0 0 0 -2 -1 -2 -1 0 0 0 0 1 -1',
      '0 0 0 0 0 0 0 0 0 -3 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 -3 0 0 0 0 0 3 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0'),
     (0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 1, -2, -2, 0, 0, 5, 1, 0, 0, 0, 0, 0, 0, 3, -2, 0, 0, -4, -2, 2, 4, 0, 0, -6, 0, 0, 0, 0, 0, -3, 0, 0, 0, 0, 0, 5, 6, -3, -1, 0, 0, -2)),
    (-1, 'elem2(Irr E, realised)', 96, 6, 1600561, 64800, 3265920, ((0, 1), (0, 1), (0, 1), (1, 2), (0, 1), (1, 3)),
     ('2 1 0 0 -1 -2 0 0 -1 -2 0 0 0 0 1 -1 0 0 1 -1 0 0 -2 -1 -1 -2 0 0 -1 -2 0 0 2 1 0 0 0 0 -2 -1 0 0 1 2 0 0 -2 -1 2 1 0 0 -1 1 0 0 2 1 0 0 0 0 -2 -1 0 0 1 -1 0 0 1 -1',
      '2 1 0 0 -1 1 0 0 -1 -2 0 0 0 0 1 -1 0 0 1 2 0 0 -2 -1 2 1 0 0 -1 -2 0 0 -1 1 0 0 0 0 1 2 0 0 1 2 0 0 1 2 2 1 0 0 2 1 0 0 2 1 0 0 0 0 -2 -1 0 0 1 2 0 0 1 -1',
      '0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 3 3 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0',
      '0 0 0 0 0 0 0 0 0 3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '-1 1 0 0 0 0 -1 1 2 1 0 0 0 0 -2 -1 1 2 0 0 0 0 1 2 0 0 1 2 -2 -1 0 0 0 0 1 2 2 1 0 0 0 0 -1 1 -1 1 0 0 -1 1 0 0 0 0 2 1 -1 1 0 0 0 0 1 2 1 2 0 0 0 0 -2 -1'),
     (-1, -1, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1, -1, 1, 0, 0, 0, -3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, -1, 1, 0, 0, 0)),
    (-1, 'elem2(Irr E, realised)', 48, 6, 3201121, 0, 6402240, ((1, 2), (0, 1), (0, 1), (0, 1), (2, 3)),
     ('3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 -3 -3 0 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0',
      '-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '1 1 2 0 1 1 1 1 0 -1 1 1 -2 -2 -1 0 1 1 1 1 0 -1 1 1 0 -1 1 1 0 2 0 -1 -1 0 0 -1 0 -1 1 1 0 -1 0 2 -1 0 0 -1 1 1 -1 0 1 1 1 1 0 2 1 1 0 -1 1 1 0 -1 0 -1 -1 0 0 2'),
     (0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 2, 1, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 1, 2, 0, 0, 0, 0, -1, 0, 0, 0, 0, -1, -2, 0, 0, -2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
    (1, 'elem2(Irr E, realised)', 48, 6, 3201121, 0, 6402240, ((0, 1), (0, 1), (0, 1), (1, 2), (1, 3)),
     ('3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 -3 -3 0 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0',
      '-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '1 1 2 0 1 1 1 1 0 -1 1 1 -2 -2 -1 0 1 1 1 1 0 -1 1 1 0 -1 1 1 0 2 0 -1 -1 0 0 -1 0 -1 1 1 0 -1 0 2 -1 0 0 -1 1 1 -1 0 1 1 1 1 0 2 1 1 0 -1 1 1 0 -1 0 -1 -1 0 0 2'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -2, 0, 0, 0, 0, 0, 0, -2, -1, -1, -2, 0, 0, 2, 1, 0, 0, 0, 0, 0, 0, -1, -2, 0, 0, -2, -1, -2, -1, 0, 0, 0, 0, 0, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 3)),
    (1, 'elem2(Irr E, realised)', 48, 3, 3201121, 0, 6402240, ((0, 1), (0, 1), (0, 1), (0, 1), (1, 3)),
     ('3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 -3 -3 0 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0',
      '-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '1 1 2 0 1 1 1 1 0 -1 1 1 -2 -2 -1 0 1 1 1 1 0 -1 1 1 0 -1 1 1 0 2 0 -1 -1 0 0 -1 0 -1 1 1 0 -1 0 2 -1 0 0 -1 1 1 -1 0 1 1 1 1 0 2 1 1 0 -1 1 1 0 -1 0 -1 -1 0 0 2'),
     (0, 0, 0, 0, 0, -1, -2, 0, 0, 0, 0, -1, -1, -2, -2, 0, 0, 0, 0, 0, 0, -2, -1, 0, 0, 0, 0, -1, -2, -1, 1, 0, 0, -1, -2, 0, 0, 0, 0, 2, 1, 0, 0, 0, -1, 1, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
    (-1, 'elem2(Irr E, realised)', 24, 6, 6402241, 259200, 13063680, ((0, 1), (1, 2), (1, 3), (1, 2)),
     ('-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0',
      '1 1 2 0 1 1 1 1 0 -1 1 1 -2 -2 -1 0 1 1 1 1 0 -1 1 1 0 -1 1 1 0 2 0 -1 -1 0 0 -1 0 -1 1 1 0 -1 0 2 -1 0 0 -1 1 1 -1 0 1 1 1 1 0 2 1 1 0 -1 1 1 0 -1 0 -1 -1 0 0 2',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0'),
     (0, 0, -1, -1, 0, -1, -1, 0, 0, 0, 0, -3, 0, 0, -3, -1, -1, 0, 0, 0, 0, -4, -4, 0, 0, 0, 0, -2, -2, -2, -2, 0, 0, -3, -3, 0, 0, 0, 0, 1, 1, 0, 0, 0, 3, 3, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
    (-1, 'elem2(Irr E, realised)', 36, 6, 4311361, 172800, 8795520, ((1, 2), (1, 2), (1, 3)),
     ('0 0 -3 -3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '-1 1 -1 1 0 0 0 0 2 1 0 0 2 1 -1 1 0 0 0 0 -1 1 0 0 0 0 0 0 -2 -1 1 2 0 0 1 2 2 1 -1 -2 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 1 -1 0 0 0 0 1 2 -2 -1 0 0 1 2'),
     (1, 0, 0, 0, 1, 0, 0, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, -1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0, 1, 0, 0, 0)),
    (2, 'elem2(Irr E, realised)', 36, 18, 4311361, 0, 8622720, ((0, 1), (1, 2), (7, 9)),
     ('0 0 -3 -3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '-1 1 -1 1 0 0 0 0 2 1 0 0 2 1 -1 1 0 0 0 0 -1 1 0 0 0 0 0 0 -2 -1 1 2 0 0 1 2 2 1 -1 -2 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 1 -1 0 0 0 0 1 2 -2 -1 0 0 1 2'),
     (-1, 0, 0, 0, 1, 0, 0, 1, -1, 4, 1, 0, 0, 0, 0, 0, 0, 2, 0, -3, -3, 0, 0, 2, 6, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, -4, -4, 4, 3, 0, 0, -9, 3, 0, 0, 0, -3, 0, 0, 0, 0, 0, 0, 8, 6, -2, -2, 0, 0, -3)),
    (3, 'elem2(Irr E, realised)', 36, 6, 4311361, 172800, 8795520, ((1, 2), (1, 2), (1, 3)),
     ('0 0 -3 -3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '2 1 2 1 0 0 0 0 -1 -2 0 0 -1 -2 2 1 0 0 0 0 2 1 0 0 0 0 0 0 1 2 1 -1 0 0 1 -1 -1 -2 -1 1 0 0 0 0 -1 -2 0 0 0 0 0 0 1 2 1 2 0 0 -2 -1 0 0 0 0 1 -1 1 2 0 0 1 -1'),
     (0, -1, 0, 0, 1, 0, 0, 1, 2, -1, -1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, -1, 0, 0, 0)),
    (-2, 'elem3(Irr E, realised)', 729, 3, 215041, 0, 430080, ((0, 1), (0, 1), (1, 3), (1, 3), (1, 3), (1, 3)),
     ('-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3'),
     (1, -1, 0, 0, 0, -1, -1, 0, 0, -2, -2, -3, 0, 0, -3, 0, 0, -3, -3, -1, -1, -3, -3, -1, -1, 0, 0, -4, -4, -2, -2, -2, -2, -2, -2, -2, -2, -4, -4, 0, 0, 0, 0, 0, -1, -1, -1, -1, -2, -3, -3, -2, -2, -5, -5, -4, -4, -5, -5, -2)),
    (3, 'elem3(Irr E, realised)', 4374, 3, 35841, 0, 71680, ((0, 1), (2, 3), (2, 3), (2, 3), (1, 3), (2, 3), (0, 1), (0, 1)),
     ('3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 0 0 0 -3 -3 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 -3 -3 0 0 0 0 0 0',
      '0 0 0 0 0 0 0 3 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0',
      '0 0 0 0 0 0 3 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
    (17, 'elem3(Irr E, realised)', 1458, 6, 107521, 0, 215040, ((1, 2), (2, 3), (2, 3), (0, 1), (1, 3), (0, 1), (1, 3)),
     ('-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -2, -2, -2, -2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -2, -2, 0, 0, -4, -4, -2, -2, 0, 0, -4, 0, 0, 0, 0, -2, -2, 0, 0, 0, 0, 0, -2, -2, -4, -4, 0, 0, -4)),
    (-29, 'elem3(Irr E, realised)', 1458, 6, 107521, 0, 215040, ((1, 2), (2, 3), (0, 1), (0, 1), (0, 1), (0, 1), (2, 3)),
     ('-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 2, 2, 1, 1, 0, 0, 4, 0, 0, 0, 0, 3, 3, 0, 0, 0, 0, 0, 2, 2, 4, 4, 0, 0, 6)),
    (-26, 'elem3(Irr E, realised)', 1458, 6, 107521, 0, 215040, ((1, 2), (0, 1), (2, 3), (0, 1), (2, 3), (0, 1), (2, 3)),
     ('-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 1, 1, 3, 3, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 5, 5, 3, 3, 0, 0, 4)),
    (22, 'elem3(Irr E, realised)', 1458, 3, 107521, 0, 215040, ((0, 1), (0, 1), (0, 1), (0, 1), (0, 1), (0, 1), (2, 3)),
     ('-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 2, 2, 0, 0, 0, 3, 3, 0, 0, 4, 3, 3, 3, 3, 0, 0, 0, 0, 4, 4, 0)),
    (-3, 'elem3(Irr E, realised)', 486, 3, 322561, 0, 645120, ((0, 1), (2, 3), (2, 3), (0, 1), (0, 1), (0, 1)),
     ('2 1 2 1 0 0 0 0 2 1 0 0 -1 -2 2 1 0 0 0 0 -1 1 0 0 0 0 0 0 1 2 1 2 0 0 1 2 0 0 0 0 -2 -1 1 2 0 0 1 -1 -1 -2 -1 1 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 1 -1 0 0 1 2',
      '1 1 1 1 0 -1 1 1 2 0 1 1 0 -1 0 2 -1 0 0 -1 1 1 0 -1 1 1 1 1 0 2 1 1 -1 0 1 1 0 -1 0 -1 -1 0 0 2 1 1 0 -1 -2 -2 1 1 0 -1 1 1 -1 0 1 1 0 -1 0 -1 -1 0 0 -1 1 1 0 2',
      '0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0',
      '0 0 0 0 0 0 0 0 0 3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-2 0 -1 -1 1 0 -1 -1 -1 -1 1 0 0 1 -2 0 0 1 1 0 1 0 0 1 1 0 -1 -1 -2 0 -1 -1 -1 -1 1 0 0 1 1 0 0 1 -2 0 1 0 0 1 0 1 1 0 0 1 1 0 -2 0 0 1 1 0 -1 -1 1 0 -1 -1 -1 -1 -2 0'),
     (0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
    (-3, 'elem3(Irr E, realised)', 486, 3, 322561, 0, 645120, ((1, 3), (0, 1), (1, 3), (2, 3), (2, 3), (0, 1)),
     ('2 1 2 1 0 0 0 0 2 1 0 0 -1 -2 2 1 0 0 0 0 -1 1 0 0 0 0 0 0 1 2 1 2 0 0 1 2 0 0 0 0 -2 -1 1 2 0 0 1 -1 -1 -2 -1 1 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 1 -1 0 0 1 2',
      '1 1 1 1 0 -1 1 1 2 0 1 1 0 -1 0 2 -1 0 0 -1 1 1 0 -1 1 1 1 1 0 2 1 1 -1 0 1 1 0 -1 0 -1 -1 0 0 2 1 1 0 -1 -2 -2 1 1 0 -1 1 1 -1 0 1 1 0 -1 0 -1 -1 0 0 -1 1 1 0 2',
      '0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0',
      '0 0 0 0 0 0 0 0 0 3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-2 0 -1 -1 1 0 -1 -1 -1 -1 1 0 0 1 -2 0 0 1 1 0 1 0 0 1 1 0 -1 -1 -2 0 -1 -1 -1 -1 1 0 0 1 1 0 0 1 -2 0 1 0 0 1 0 1 1 0 0 1 1 0 -2 0 0 1 1 0 -1 -1 1 0 -1 -1 -1 -1 -2 0'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, -1, 0, -1, -1, 0, -1, -1, -1, -1, 0, -1, -2, -2, -2, 0, 0, -3, -3, -3, -2, -3, -2, -2, -2, -2, -2, -3, -4, -1, -2, -2, 0, 0, -3, -4, -3, -4, -5, -5, -4, -4, -4, -6, -6, -4, -6, -6, -7, -7)),
    (-1, 'elem3(Irr E, realised)', 486, 6, 322561, 0, 645120, ((2, 3), (0, 1), (0, 1), (1, 3), (1, 3), (1, 2)),
     ('2 1 2 1 0 0 0 0 2 1 0 0 -1 -2 2 1 0 0 0 0 -1 1 0 0 0 0 0 0 1 2 1 2 0 0 1 2 0 0 0 0 -2 -1 1 2 0 0 1 -1 -1 -2 -1 1 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 1 -1 0 0 1 2',
      '1 1 1 1 0 -1 1 1 2 0 1 1 0 -1 0 2 -1 0 0 -1 1 1 0 -1 1 1 1 1 0 2 1 1 -1 0 1 1 0 -1 0 -1 -1 0 0 2 1 1 0 -1 -2 -2 1 1 0 -1 1 1 -1 0 1 1 0 -1 0 -1 -1 0 0 -1 1 1 0 2',
      '0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0',
      '0 0 0 0 0 0 0 0 0 3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-2 0 -1 -1 1 0 -1 -1 -1 -1 1 0 0 1 -2 0 0 1 1 0 1 0 0 1 1 0 -1 -1 -2 0 -1 -1 -1 -1 1 0 0 1 1 0 0 1 -2 0 1 0 0 1 0 1 1 0 0 1 1 0 -2 0 0 1 1 0 -1 -1 1 0 -1 -1 -1 -1 -2 0'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 2, 2, 0, 0, 2, 3, 2, 2, 2, 2, 1, 2, 1, 2, 3, 2, 2, 2, 2, 0, 0, 4, 4, 4, 4, 6, 4, 5, 4, 4, 7, 6, 5, 4, 7, 6, 8)),
    (-5, 'elem3(Irr E, realised)', 162, 3, 967681, 0, 1935360, ((0, 1), (1, 3), (0, 1), (0, 1), (1, 3)),
     ('-2 0 -1 -1 1 0 -1 -1 -1 -1 1 0 0 1 -2 0 0 1 1 0 1 0 0 1 1 0 -1 -1 -2 0 -1 -1 -1 -1 1 0 0 1 1 0 0 1 -2 0 1 0 0 1 0 1 1 0 0 1 1 0 -2 0 0 1 1 0 -1 -1 1 0 -1 -1 -1 -1 -2 0',
      '0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0',
      '2 1 2 1 0 0 0 0 2 1 0 0 -1 -2 2 1 0 0 0 0 -1 1 0 0 0 0 0 0 1 2 1 2 0 0 1 2 0 0 0 0 -2 -1 1 2 0 0 1 -1 -1 -2 -1 1 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 1 -1 0 0 1 2',
      '0 0 0 0 0 0 0 0 -3 -3 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '1 2 -2 -1 0 0 0 0 -2 -1 0 0 1 2 1 2 0 0 0 0 1 -1 0 0 0 0 0 0 2 1 -1 -2 0 0 -1 -2 0 0 0 0 2 1 2 1 0 0 -1 1 1 2 1 -1 0 0 0 0 1 2 0 0 0 0 0 0 2 1 -1 1 0 0 2 1'),
     (0, 0, 0, -1, 0, 0, -1, 0, 0, -1, -1, -1, -2, -3, -2, -3, -2, -1, -3, -4, -2, -3, -5, -3, -3, 0, 0, -5, -4, -7, -5, -5, -7, -10, -6, -10, -6, -6, -8, -9, -9, -12, 0, 0, -12, -12, -11, -13, -12, -15, -12, -14, -16, -13, -15, -15, -17, -16, -17, -24)),
    (7, 'elem3(Irr E, realised)', 162, 6, 967681, 0, 1935360, ((1, 2), (2, 3), (2, 3), (0, 1), (2, 3)),
     ('-2 0 -1 -1 1 0 -1 -1 -1 -1 1 0 0 1 -2 0 0 1 1 0 1 0 0 1 1 0 -1 -1 -2 0 -1 -1 -1 -1 1 0 0 1 1 0 0 1 -2 0 1 0 0 1 0 1 1 0 0 1 1 0 -2 0 0 1 1 0 -1 -1 1 0 -1 -1 -1 -1 -2 0',
      '0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0',
      '2 1 2 1 0 0 0 0 2 1 0 0 -1 -2 2 1 0 0 0 0 -1 1 0 0 0 0 0 0 1 2 1 2 0 0 1 2 0 0 0 0 -2 -1 1 2 0 0 1 -1 -1 -2 -1 1 0 0 0 0 2 1 0 0 0 0 0 0 -2 -1 1 -1 0 0 1 2',
      '0 0 0 0 0 0 0 0 -3 -3 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '1 2 -2 -1 0 0 0 0 -2 -1 0 0 1 2 1 2 0 0 0 0 1 -1 0 0 0 0 0 0 2 1 -1 -2 0 0 -1 -2 0 0 0 0 2 1 2 1 0 0 -1 1 1 2 1 -1 0 0 0 0 1 2 0 0 0 0 0 0 2 1 -1 1 0 0 2 1'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, -2, -1, -2, -2, -1, -1, -2, -1, -2, -1, -1, -2, -4, -2, -5, -4, 0, 0, -5, -7, -5, -7, -6, -6, -5, -7, -5, -7, -9, -6, -8, -7, -9, 0, 0, -13, -11, -13, -11, -15, -12, -15, -14, -13, -17, -16, -17, -13, -19, -17, -24)),
    (-3, 'elem3(Irr E, realised)', 486, 6, 319361, 12800, 651520, ((0, 1), (2, 3), (0, 1), (2, 3), (0, 1), (1, 2)),
     ('-1 1 -1 1 0 0 0 0 -1 1 0 0 2 1 -1 1 0 0 0 0 -1 -2 0 0 0 0 0 0 -2 -1 1 2 0 0 1 -1 0 0 0 0 1 2 -2 -1 0 0 1 -1 2 1 -1 -2 0 0 0 0 -1 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 -2 -1',
      '0 -1 -2 -2 1 1 1 1 0 -1 0 -1 0 2 1 1 1 1 1 1 0 -1 0 -1 1 1 -1 0 2 0 -1 0 1 1 1 1 1 1 -1 0 -1 0 2 0 1 1 1 1 -1 0 0 -1 0 -1 0 -1 2 0 -1 0 -1 0 0 -1 0 -1 0 -1 -1 0 2 0',
      '0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 0 0 0 0 0 -3 -3 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '2 0 1 1 -1 0 1 1 1 1 -1 0 0 -1 2 0 0 -1 -1 0 -1 0 0 -1 -1 0 1 1 2 0 1 1 1 1 -1 0 0 -1 -1 0 0 -1 2 0 -1 0 0 -1 0 -1 -1 0 0 -1 -1 0 2 0 0 -1 -1 0 1 1 -1 0 1 1 1 1 2 0'),
     (0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
    (2, 'elem3(Irr E, realised)', 486, 3, 319361, 0, 638720, ((2, 3), (0, 1), (2, 3), (0, 1), (1, 3), (0, 1)),
     ('-1 1 -1 1 0 0 0 0 -1 1 0 0 2 1 -1 1 0 0 0 0 -1 -2 0 0 0 0 0 0 -2 -1 1 2 0 0 1 -1 0 0 0 0 1 2 -2 -1 0 0 1 -1 2 1 -1 -2 0 0 0 0 -1 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 -2 -1',
      '0 -1 -2 -2 1 1 1 1 0 -1 0 -1 0 2 1 1 1 1 1 1 0 -1 0 -1 1 1 -1 0 2 0 -1 0 1 1 1 1 1 1 -1 0 -1 0 2 0 1 1 1 1 -1 0 0 -1 0 -1 0 -1 2 0 -1 0 -1 0 0 -1 0 -1 0 -1 -1 0 2 0',
      '0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 0 0 0 0 0 -3 -3 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '2 0 1 1 -1 0 1 1 1 1 -1 0 0 -1 2 0 0 -1 -1 0 -1 0 0 -1 -1 0 1 1 2 0 1 1 1 1 -1 0 0 -1 -1 0 0 -1 2 0 -1 0 0 -1 0 -1 -1 0 0 -1 -1 0 2 0 0 -1 -1 0 1 1 -1 0 1 1 1 1 2 0'),
     (1, -1, -1, 0, 0, -1, -2, 0, 0, -2, -2, -3, 0, -1, -4, 0, -1, -4, -4, -1, -3, -4, -4, -1, -1, 0, 0, -4, -5, -4, -2, -2, -4, -4, -4, -4, -4, -6, -4, 0, -2, -2, 0, 0, -2, -2, -3, -1, -2, -5, -4, -4, -4, -6, -6, -6, -6, -6, -7, -4)),
    (-6, 'elem3(Irr E, realised)', 486, 6, 319361, 12800, 651520, ((2, 3), (2, 3), (2, 3), (0, 1), (1, 3), (1, 2)),
     ('-1 1 -1 1 0 0 0 0 -1 1 0 0 2 1 -1 1 0 0 0 0 -1 -2 0 0 0 0 0 0 -2 -1 1 2 0 0 1 -1 0 0 0 0 1 2 -2 -1 0 0 1 -1 2 1 -1 -2 0 0 0 0 -1 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 -2 -1',
      '0 -1 -2 -2 1 1 1 1 0 -1 0 -1 0 2 1 1 1 1 1 1 0 -1 0 -1 1 1 -1 0 2 0 -1 0 1 1 1 1 1 1 -1 0 -1 0 2 0 1 1 1 1 -1 0 0 -1 0 -1 0 -1 2 0 -1 0 -1 0 0 -1 0 -1 0 -1 -1 0 2 0',
      '0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 0 0 0 0 0 -3 -3 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '2 0 1 1 -1 0 1 1 1 1 -1 0 0 -1 2 0 0 -1 -1 0 -1 0 0 -1 -1 0 1 1 2 0 1 1 1 1 -1 0 0 -1 -1 0 0 -1 2 0 -1 0 0 -1 0 -1 -1 0 0 -1 -1 0 2 0 0 -1 -1 0 1 1 -1 0 1 1 1 1 2 0'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, -1, -1, 0, -1, -1, 0, -1, -1, -1, 0, -2, -1, -2, -2, 0, 0, -3, -3, -2, -3, -3, -2, -2, -2, -2, -2, -3, -4, -2, -1, -2, 0, 0, -4, -3, -3, -4, -5, -4, -5, -4, -4, -6, -6, -4, -6, -7, -6, -7)),
    (2, 'elem3(Irr E, realised)', 486, 3, 319361, 0, 638720, ((2, 3), (2, 3), (2, 3), (0, 1), (1, 3), (0, 1)),
     ('-1 1 -1 1 0 0 0 0 -1 1 0 0 2 1 -1 1 0 0 0 0 -1 -2 0 0 0 0 0 0 -2 -1 1 2 0 0 1 -1 0 0 0 0 1 2 -2 -1 0 0 1 -1 2 1 -1 -2 0 0 0 0 -1 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 -2 -1',
      '0 -1 -2 -2 1 1 1 1 0 -1 0 -1 0 2 1 1 1 1 1 1 0 -1 0 -1 1 1 -1 0 2 0 -1 0 1 1 1 1 1 1 -1 0 -1 0 2 0 1 1 1 1 -1 0 0 -1 0 -1 0 -1 2 0 -1 0 -1 0 0 -1 0 -1 0 -1 -1 0 2 0',
      '0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 0 0 0 0 0 -3 -3 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '2 0 1 1 -1 0 1 1 1 1 -1 0 0 -1 2 0 0 -1 -1 0 -1 0 0 -1 -1 0 1 1 2 0 1 1 1 1 -1 0 0 -1 -1 0 0 -1 2 0 -1 0 0 -1 0 -1 -1 0 0 -1 -1 0 2 0 0 -1 -1 0 1 1 -1 0 1 1 1 1 2 0'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, -1, 0, -1, -1, 0, -1, -1, -1, 0, -1, -1, -2, -2, -2, 0, 0, -3, -3, -3, -2, -2, -3, -2, -2, -2, -2, -4, -3, -1, -2, -2, 0, 0, -3, -4, -4, -3, -5, -5, -4, -4, -4, -6, -6, -6, -4, -6, -7, -7)),
    (-5, 'elem3(Irr E, realised)', 486, 6, 319361, 12800, 651520, ((2, 3), (0, 1), (2, 3), (2, 3), (1, 3), (1, 2)),
     ('-1 1 -1 1 0 0 0 0 -1 1 0 0 2 1 -1 1 0 0 0 0 -1 -2 0 0 0 0 0 0 -2 -1 1 2 0 0 1 -1 0 0 0 0 1 2 -2 -1 0 0 1 -1 2 1 -1 -2 0 0 0 0 -1 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 -2 -1',
      '0 -1 -2 -2 1 1 1 1 0 -1 0 -1 0 2 1 1 1 1 1 1 0 -1 0 -1 1 1 -1 0 2 0 -1 0 1 1 1 1 1 1 -1 0 -1 0 2 0 1 1 1 1 -1 0 0 -1 0 -1 0 -1 2 0 -1 0 -1 0 0 -1 0 -1 0 -1 -1 0 2 0',
      '0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 0 0 0 0 0 -3 -3 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '2 0 1 1 -1 0 1 1 1 1 -1 0 0 -1 2 0 0 -1 -1 0 -1 0 0 -1 -1 0 1 1 2 0 1 1 1 1 -1 0 0 -1 -1 0 0 -1 2 0 -1 0 0 -1 0 -1 -1 0 0 -1 -1 0 2 0 0 -1 -1 0 1 1 -1 0 1 1 1 1 2 0'),
     (0, 0, -1, -1, 0, -1, -1, 0, 0, -1, 0, -2, -2, -1, -1, -1, -2, -2, -3, -3, -2, -3, -3, 0, -1, 0, 0, -2, -2, -2, -4, -3, -3, -5, -5, -5, -5, -3, -4, -3, -2, -5, 0, 0, -3, -3, -2, -4, -1, -4, -5, -6, -5, -3, -4, -6, -6, -5, -5, -6)),
    (6, 'elem3(Irr E, realised)', 486, 6, 319361, 12800, 651520, ((1, 3), (1, 3), (1, 3), (1, 3), (2, 3), (1, 2)),
     ('-1 1 -1 1 0 0 0 0 -1 1 0 0 2 1 -1 1 0 0 0 0 -1 -2 0 0 0 0 0 0 -2 -1 1 2 0 0 1 -1 0 0 0 0 1 2 -2 -1 0 0 1 -1 2 1 -1 -2 0 0 0 0 -1 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 -2 -1',
      '0 -1 -2 -2 1 1 1 1 0 -1 0 -1 0 2 1 1 1 1 1 1 0 -1 0 -1 1 1 -1 0 2 0 -1 0 1 1 1 1 1 1 -1 0 -1 0 2 0 1 1 1 1 -1 0 0 -1 0 -1 0 -1 2 0 -1 0 -1 0 0 -1 0 -1 0 -1 -1 0 2 0',
      '0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 0 0 0 0 0 -3 -3 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '2 0 1 1 -1 0 1 1 1 1 -1 0 0 -1 2 0 0 -1 -1 0 -1 0 0 -1 -1 0 1 1 2 0 1 1 1 1 -1 0 0 -1 -1 0 0 -1 2 0 -1 0 0 -1 0 -1 -1 0 0 -1 -1 0 2 0 0 -1 -1 0 1 1 -1 0 1 1 1 1 2 0'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 2, 1, 2, 2, 3, 3, 2, 1, 2, 4, 4, 5, 0, 0, 5, 4, 4, 5, 4, 4, 5, 6, 5, 4, 4, 5, 6, 5, 5, 9)),
    (2, 'elem3(Irr E, realised)', 486, 3, 319361, 0, 638720, ((2, 3), (2, 3), (2, 3), (2, 3), (1, 3), (0, 1)),
     ('-1 1 -1 1 0 0 0 0 -1 1 0 0 2 1 -1 1 0 0 0 0 -1 -2 0 0 0 0 0 0 -2 -1 1 2 0 0 1 -1 0 0 0 0 1 2 -2 -1 0 0 1 -1 2 1 -1 -2 0 0 0 0 -1 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 -2 -1',
      '0 -1 -2 -2 1 1 1 1 0 -1 0 -1 0 2 1 1 1 1 1 1 0 -1 0 -1 1 1 -1 0 2 0 -1 0 1 1 1 1 1 1 -1 0 -1 0 2 0 1 1 1 1 -1 0 0 -1 0 -1 0 -1 2 0 -1 0 -1 0 0 -1 0 -1 0 -1 -1 0 2 0',
      '0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 0 0 0 0 0 -3 -3 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '2 0 1 1 -1 0 1 1 1 1 -1 0 0 -1 2 0 0 -1 -1 0 -1 0 0 -1 -1 0 1 1 2 0 1 1 1 1 -1 0 0 -1 -1 0 0 -1 2 0 -1 0 0 -1 0 -1 -1 0 0 -1 -1 0 2 0 0 -1 -1 0 1 1 -1 0 1 1 1 1 2 0'),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0, -1, -1, 0, 0, -1, -1, -1, -1, -1, 0, 0, 0, -1, 0, -2, -1, -2, -1, -3, -2, -2, -3, -2, -1, -4, -4, -5, 0, 0, -4, -5, -5, -4, -4, -5, -4, -5, -6, -4, -4, -6, -5, -5, -5, -9)),
    (-2, 'elem3(Irr E, realised)', 486, 3, 319361, 0, 638720, ((1, 3), (0, 1), (1, 3), (2, 3), (2, 3), (0, 1)),
     ('-1 1 -1 1 0 0 0 0 -1 1 0 0 2 1 -1 1 0 0 0 0 -1 -2 0 0 0 0 0 0 -2 -1 1 2 0 0 1 -1 0 0 0 0 1 2 -2 -1 0 0 1 -1 2 1 -1 -2 0 0 0 0 -1 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 -2 -1',
      '0 -1 -2 -2 1 1 1 1 0 -1 0 -1 0 2 1 1 1 1 1 1 0 -1 0 -1 1 1 -1 0 2 0 -1 0 1 1 1 1 1 1 -1 0 -1 0 2 0 1 1 1 1 -1 0 0 -1 0 -1 0 -1 2 0 -1 0 -1 0 0 -1 0 -1 0 -1 -1 0 2 0',
      '0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 0 0 0 0 0 -3 -3 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '2 0 1 1 -1 0 1 1 1 1 -1 0 0 -1 2 0 0 -1 -1 0 -1 0 0 -1 -1 0 1 1 2 0 1 1 1 1 -1 0 0 -1 -1 0 0 -1 2 0 -1 0 0 -1 0 -1 -1 0 0 -1 -1 0 2 0 0 -1 -1 0 1 1 -1 0 1 1 1 1 2 0'),
     (-1, 0, 0, 0, 0, 0, 1, 0, 0, 2, 2, 2, 1, 1, 3, 1, 1, 3, 2, 1, 2, 3, 4, 1, 2, 0, 0, 4, 4, 4, 2, 3, 3, 3, 3, 3, 3, 6, 4, 1, 1, 2, 0, 0, 3, 2, 3, 2, 3, 5, 4, 4, 4, 6, 5, 6, 6, 6, 7, 5)),
    (-5, 'elem3(Irr E, realised)', 162, 6, 958081, 38400, 1954560, ((1, 2), (0, 1), (0, 1), (2, 3), (1, 3)),
     ('2 0 1 1 -1 0 1 1 1 1 -1 0 0 -1 2 0 0 -1 -1 0 -1 0 0 -1 -1 0 1 1 2 0 1 1 1 1 -1 0 0 -1 -1 0 0 -1 2 0 -1 0 0 -1 0 -1 -1 0 0 -1 -1 0 2 0 0 -1 -1 0 1 1 -1 0 1 1 1 1 2 0',
      '0 0 0 0 0 0 0 0 -3 -3 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0',
      '-1 1 -1 1 0 0 0 0 -1 1 0 0 2 1 -1 1 0 0 0 0 -1 -2 0 0 0 0 0 0 -2 -1 1 2 0 0 1 -1 0 0 0 0 1 2 -2 -1 0 0 1 -1 2 1 -1 -2 0 0 0 0 -1 1 0 0 0 0 0 0 -2 -1 -2 -1 0 0 -2 -1',
      '1 -1 -2 -1 0 0 0 0 1 -1 0 0 -2 -1 1 -1 0 0 0 0 1 -1 0 0 0 0 0 0 2 1 -1 1 0 0 2 1 0 0 0 0 -1 1 2 1 0 0 2 1 1 2 1 2 0 0 0 0 1 -1 0 0 0 0 0 0 -1 -2 -1 -2 0 0 2 1',
      '-1 -2 -1 -2 0 0 0 0 -1 -2 0 0 -1 1 -1 -2 0 0 0 0 2 1 0 0 0 0 0 0 1 -1 -2 -1 0 0 1 2 0 0 0 0 -2 -1 1 -1 0 0 1 2 -1 1 2 1 0 0 0 0 -1 -2 0 0 0 0 0 0 1 -1 1 -1 0 0 1 -1'),
     (0, 0, -1, 0, 0, -1, 0, 0, 0, -1, -1, -2, -3, -2, -1, -2, -3, -1, -3, -4, -2, -5, -3, -3, -3, 0, 0, -4, -5, -5, -7, -5, -7, -6, -10, -10, -6, -6, -8, -9, -9, -12, 0, 0, -12, -12, -11, -13, -12, -12, -15, -16, -14, -13, -15, -15, -17, -17, -16, -24)),
    (-1, 'elem3(Irr E, realised)', 54, 3, 2903041, 0, 5806080, ((1, 3), (0, 1), (2, 3), (0, 1)),
     ('3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '1 2 0 0 1 2 0 0 0 0 1 2 0 0 -1 -2 0 0 -1 1 2 1 0 0 -2 -1 0 0 1 2 0 0 0 0 1 -1 0 0 -1 -2 0 0 -1 -2 -1 -2 0 0 0 0 2 1 0 0 -1 1 -1 -2 0 0 -2 -1 0 0 1 -1 0 0 0 0 1 2',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0'),
     (0, 0, -3, -3, 0, -3, -3, 0, 0, -2, -2, -5, -11, -11, -5, -9, -9, -8, -8, -12, -12, -14, -14, -6, -6, 0, 0, -11, -11, -18, -18, -18, -18, -28, -28, -28, -28, -20, -20, -30, -30, -40, 0, 0, -36, -36, -38, -38, -32, -41, -41, -48, -48, -36, -36, -50, -50, -45, -45, -72)),
    (-1, 'elem3(Irr E, realised)', 54, 3, 2903041, 0, 5806080, ((0, 1), (0, 1), (1, 3), (0, 1)),
     ('-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 3 3 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0'),
     (1, -1, 0, 0, 0, -2, -2, 0, 0, -7, -7, -9, -5, -5, -9, -4, -4, -9, -9, -5, -5, -13, -13, -14, -14, 0, 0, -22, -22, -21, -21, -21, -21, -20, -20, -20, -20, -26, -26, -19, -19, -24, 0, 0, -34, -34, -32, -32, -42, -41, -41, -38, -38, -51, -51, -47, -47, -55, -55, -66)),
    (-1, 'elem3(Irr E, realised)', 54, 6, 2903041, 0, 5806080, ((1, 3), (0, 1), (1, 3), (1, 2)),
     ('-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 3 3 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0'),
     (0, 0, -1, -1, 0, -1, -1, 0, 0, -3, -3, -4, -6, -6, -4, -7, -7, -6, -6, -8, -8, -11, -11, -11, -11, 0, 0, -15, -15, -17, -17, -17, -17, -22, -22, -22, -22, -22, -22, -25, -25, -32, 0, 0, -36, -36, -37, -37, -38, -40, -40, -44, -44, -44, -44, -47, -47, -52, -52, -72)),
    (2, 'elem3(Irr E, realised)', 54, 3, 2903041, 0, 5806080, ((2, 3), (0, 1), (2, 3), (0, 1)),
     ('-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '-3 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 0 3 3 0 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0 0 -3 0 0 0 0 0 0 0'),
     (0, 0, 1, 1, 0, 1, 1, 0, 0, 4, 4, 5, 7, 7, 5, 6, 6, 5, 5, 7, 7, 11, 11, 10, 10, 0, 0, 15, 15, 19, 19, 19, 19, 22, 22, 22, 22, 21, 21, 26, 26, 34, 0, 0, 36, 36, 35, 35, 40, 41, 41, 43, 43, 45, 45, 47, 47, 50, 50, 72)),
    (-1, 'elem3(Irr E, realised)', 36, 3, 4354561, 0, 8709120, ((0, 1), (2, 3), (0, 1)),
     ('-2 -1 0 0 0 0 1 2 1 -1 0 0 0 0 -1 1 -1 1 0 0 0 0 -1 1 0 0 2 1 -1 1 0 0 0 0 -1 -2 1 2 0 0 0 0 -2 -1 1 -1 0 0 -2 -1 0 0 0 0 -2 -1 -2 -1 0 0 0 0 2 1 -1 -2 0 0 0 0 -1 1',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-1 -2 0 0 -1 1 0 0 0 0 -1 1 0 0 1 2 0 0 1 2 1 -1 0 0 2 1 0 0 2 1 0 0 0 0 -1 1 0 0 1 2 0 0 1 -1 1 2 0 0 0 0 -2 -1 0 0 1 -1 1 -1 0 0 2 1 0 0 -1 1 0 0 0 0 2 1'),
     (0, 0, -3, -3, 0, -3, -3, 0, 0, -6, -6, -7, -13, -13, -7, -11, -11, -8, -8, -14, -14, -18, -18, -14, -14, 0, 0, -21, -21, -28, -28, -28, -28, -36, -36, -36, -36, -30, -30, -42, -42, -56, 0, 0, -54, -54, -52, -52, -56, -61, -61, -66, -66, -64, -64, -72, -72, -73, -73, -108)),
    (-1, 'elem3(Irr E, realised)', 36, 12, 4354561, 0, 8709120, ((0, 1), (2, 3), (3, 4)),
     ('-2 -1 0 0 0 0 1 2 1 -1 0 0 0 0 -1 1 -1 1 0 0 0 0 -1 1 0 0 2 1 -1 1 0 0 0 0 -1 -2 1 2 0 0 0 0 -2 -1 1 -1 0 0 -2 -1 0 0 0 0 -2 -1 -2 -1 0 0 0 0 2 1 -1 -2 0 0 0 0 -1 1',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-1 -2 0 0 -1 1 0 0 0 0 -1 1 0 0 1 2 0 0 1 2 1 -1 0 0 2 1 0 0 2 1 0 0 0 0 -1 1 0 0 1 2 0 0 1 -1 1 2 0 0 0 0 -2 -1 0 0 1 -1 1 -1 0 0 2 1 0 0 -1 1 0 0 0 0 2 1'),
     (0, 0, -2, -2, 0, -2, -2, 0, 0, -4, -4, -6, -10, -10, -6, -12, -12, -10, -10, -14, -14, -18, -18, -14, -14, 0, 0, -20, -20, -26, -26, -26, -26, -36, -36, -36, -36, -32, -32, -40, -40, -52, 0, 0, -54, -54, -56, -56, -52, -60, -60, -68, -68, -62, -62, -72, -72, -76, -76, -108)),
    (-1, 'elem3(Irr E, realised)', 36, 3, 4354561, 0, 8709120, ((2, 3), (1, 3), (0, 1)),
     ('-2 -1 0 0 0 0 1 2 1 -1 0 0 0 0 -1 1 -1 1 0 0 0 0 -1 1 0 0 2 1 -1 1 0 0 0 0 -1 -2 1 2 0 0 0 0 -2 -1 1 -1 0 0 -2 -1 0 0 0 0 -2 -1 -2 -1 0 0 0 0 2 1 -1 -2 0 0 0 0 -1 1',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '1 2 0 0 1 -1 0 0 0 0 1 -1 0 0 -1 -2 0 0 -1 -2 -1 1 0 0 -2 -1 0 0 -2 -1 0 0 0 0 1 -1 0 0 -1 -2 0 0 -1 1 -1 -2 0 0 0 0 2 1 0 0 -1 1 -1 1 0 0 -2 -1 0 0 1 -1 0 0 0 0 -2 -1'),
     (0, 0, 1, 1, 0, 2, 2, 0, 0, 8, 8, 11, 8, 8, 11, 8, 8, 10, 10, 8, 8, 17, 17, 18, 18, 0, 0, 29, 29, 30, 30, 30, 30, 30, 30, 30, 30, 36, 36, 33, 33, 40, 0, 0, 53, 53, 50, 50, 64, 61, 61, 59, 59, 74, 74, 70, 70, 80, 80, 104)),
    (1, 'elem3(Irr E, realised)', 36, 3, 4354561, 0, 8709120, ((2, 3), (1, 3), (0, 1)),
     ('2 0 1 1 -1 0 1 1 1 1 -1 0 1 1 0 -1 1 1 0 -1 0 2 1 1 -1 0 1 1 2 0 1 1 1 1 -1 0 0 -1 -1 0 0 -1 2 0 -1 0 0 -1 -1 0 -2 -2 -1 0 1 1 1 1 -1 0 -1 0 1 1 -1 0 1 1 1 1 2 0',
      '0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3',
      '1 0 -1 -1 0 -2 -1 -1 1 0 0 1 0 1 1 0 -1 -1 1 0 0 -2 -1 -1 -1 -1 0 1 1 0 0 -2 -1 -1 1 0 0 1 1 0 -1 -1 1 0 0 1 2 2 1 0 2 2 0 1 -1 -1 1 0 0 1 2 2 0 1 1 0 0 1 -1 -1 1 0'),
     (1, 0, -1, -1, 0, -1, -2, 0, 0, -6, -6, -8, -9, -9, -9, -8, -8, -10, -9, -10, -11, -16, -17, -19, -18, 0, 0, -25, -25, -29, -29, -26, -26, -31, -31, -31, -31, -35, -35, -36, -36, -44, 0, 0, -53, -54, -54, -55, -63, -61, -62, -62, -62, -69, -70, -69, -69, -78, -77, -107)),
    (2, 'elem3(Irr E, realised)', 36, 6, 4354561, 0, 8709120, ((0, 1), (2, 3), (1, 2)),
     ('1 -1 0 0 0 0 1 2 -2 -1 0 0 0 0 2 1 2 1 0 0 0 0 2 1 0 0 -1 -2 2 1 0 0 0 0 -1 1 1 -1 0 0 0 0 1 -1 1 -1 0 0 -2 -1 0 0 0 0 1 2 1 -1 0 0 0 0 -1 -2 -1 1 0 0 0 0 2 1',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-1 0 1 1 0 2 1 1 -1 0 0 -1 0 -1 -1 0 1 1 -1 0 0 2 1 1 1 1 0 -1 -1 0 0 2 1 1 -1 0 0 -1 -1 0 1 1 -1 0 0 -1 -2 -2 -1 0 -2 -2 0 -1 1 1 -1 0 0 -1 -2 -2 0 -1 -1 0 0 -1 1 1 -1 0'),
     (1, -1, -2, -1, 0, -4, -3, 0, 0, -8, -8, -12, -11, -10, -11, -9, -8, -14, -12, -13, -13, -20, -20, -17, -17, 0, 0, -27, -28, -30, -30, -28, -28, -34, -34, -34, -34, -38, -38, -34, -34, -44, 0, 0, -52, -52, -53, -53, -58, -62, -61, -62, -62, -68, -70, -70, -70, -77, -78, -102)),
    (1, 'elem3(Irr E, realised)', 36, 3, 4354561, 0, 8709120, ((0, 1), (2, 3), (0, 1)),
     ('1 -1 0 0 0 0 1 2 -2 -1 0 0 0 0 2 1 2 1 0 0 0 0 2 1 0 0 -1 -2 2 1 0 0 0 0 -1 1 1 -1 0 0 0 0 1 -1 1 -1 0 0 -2 -1 0 0 0 0 1 2 1 -1 0 0 0 0 -1 -2 -1 1 0 0 0 0 2 1',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '-1 0 1 1 0 2 1 1 -1 0 0 -1 0 -1 -1 0 1 1 -1 0 0 2 1 1 1 1 0 -1 -1 0 0 2 1 1 -1 0 0 -1 -1 0 1 1 -1 0 0 -1 -2 -2 -1 0 -2 -2 0 -1 1 1 -1 0 0 -1 -2 -2 0 -1 -1 0 0 -1 1 1 -1 0'),
     (1, -1, -1, -2, 0, -3, -4, 0, 0, -8, -8, -11, -10, -11, -12, -8, -9, -12, -14, -13, -13, -20, -20, -17, -17, 0, 0, -28, -27, -30, -30, -28, -28, -34, -34, -34, -34, -38, -38, -34, -34, -44, 0, 0, -52, -52, -53, -53, -58, -61, -62, -62, -62, -70, -68, -70, -70, -78, -77, -102)),
    (-1, 'elem3(Irr E, realised)', 36, 6, 4354561, 0, 8709120, ((0, 1), (2, 3), (1, 2)),
     ('-1 1 0 0 0 0 0 0 -1 1 2 1 0 0 -2 -1 1 2 1 2 0 0 0 0 0 0 1 2 -2 -1 1 2 0 0 0 0 0 0 1 2 1 2 -2 -1 0 0 0 0 2 1 0 0 0 0 0 0 -1 1 -1 1 -1 1 0 0 0 0 0 0 2 1 -1 1',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 0 0 0 2 1 -1 1 -1 -2 -2 -1 1 2 1 -1 0 0 0 0 0 0 0 0 0 0 0 0 2 1 -1 -2 -1 1 -2 -1 1 -1 1 2 0 0 0 0 0 0 1 -1 1 -1 1 -1 0 0 0 0 0 0 0 0 0 0 0 0 -1 -2 -1 -2 -1 -2'),
     (0, 0, -2, -3, 0, -2, -3, 0, 0, -5, -5, -8, -13, -12, -7, -11, -10, -8, -8, -13, -13, -18, -18, -13, -13, 0, 0, -21, -20, -28, -28, -28, -28, -36, -36, -36, -36, -31, -31, -40, -42, -56, 0, 0, -54, -54, -52, -52, -56, -62, -61, -68, -66, -64, -64, -72, -72, -73, -72, -108)),
    (-1, 'elem3(Irr E, realised)', 36, 6, 4354561, 0, 8709120, ((1, 3), (1, 3), (1, 2)),
     ('-1 1 0 0 0 0 0 0 -1 1 2 1 0 0 -2 -1 1 2 1 2 0 0 0 0 0 0 1 2 -2 -1 1 2 0 0 0 0 0 0 1 2 1 2 -2 -1 0 0 0 0 2 1 0 0 0 0 0 0 -1 1 -1 1 -1 1 0 0 0 0 0 0 2 1 -1 1',
      '-3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 -3 -3',
      '0 0 0 0 0 0 2 1 -1 1 -1 -2 -2 -1 1 2 1 -1 0 0 0 0 0 0 0 0 0 0 0 0 2 1 -1 -2 -1 1 -2 -1 1 -1 1 2 0 0 0 0 0 0 1 -1 1 -1 1 -1 0 0 0 0 0 0 0 0 0 0 0 0 -1 -2 -1 -2 -1 -2'),
     (-1, 0, 1, 0, 0, 2, 2, 0, 0, 9, 8, 11, 8, 8, 10, 7, 7, 10, 10, 8, 8, 17, 18, 19, 19, 0, 0, 29, 28, 30, 30, 30, 30, 30, 30, 30, 30, 35, 36, 32, 33, 41, 0, 0, 53, 52, 51, 50, 64, 62, 61, 60, 59, 74, 74, 70, 70, 81, 79, 103)),
]
# LOGROWS: the 84 "row" lines of rebuild_rerun.log: (row, n, kind, |H|, m, q, s, h, ok)
LOGROWS = [
    (1, -1, 'cyclic', 6, 3, 26127361, 0, 52254720, True),
    (2, -1, 'cyclic', 6, 3, 26127361, 0, 52254720, True),
    (3, -1, 'cyclic', 15, 15, 10450945, 0, 20901888, True),
    (4, -1, 'cyclic', 30, 30, 5225473, 0, 10450944, True),
    (5, -1, 'cyclic', 42, 42, 3732481, 0, 7464960, True),
    (6, 2, 'cyclic', 3, 3, 52254721, 0, 104509440, True),
    (7, 1, 'cyclic', 6, 6, 26127361, 0, 52254720, True),
    (8, 1, 'cyclic', 6, 3, 26127361, 0, 52254720, True),
    (9, -1, 'cyclic', 12, 12, 13063681, 0, 26127360, True),
    (10, -1, 'cyclic', 6, 6, 26127361, 0, 52254720, True),
    (11, -1, 'cyclic', 12, 12, 13063681, 0, 26127360, True),
    (12, -1, 'cyclic', 12, 6, 13063681, 0, 26127360, True),
    (13, -1, 'cyclic', 6, 6, 26127361, 0, 52254720, True),
    (14, 1, 'cyclic', 6, 6, 26127361, 0, 52254720, True),
    (15, 1, 'cyclic', 12, 6, 13063681, 0, 26127360, True),
    (16, 1, 'cyclic', 18, 6, 8709121, 0, 17418240, True),
    (17, -1, 'cyclic', 18, 3, 8709121, 0, 17418240, True),
    (18, 1, 'cyclic', 9, 9, 17418241, 0, 34836480, True),
    (19, -1, 'cyclic', 9, 3, 17418241, 0, 34836480, True),
    (20, 1, 'cyclic', 9, 3, 17418241, 0, 34836480, True),
    (21, -2, 'cyclic', 9, 3, 17418241, 0, 34836480, True),
    (22, -2, 'cyclic', 18, 6, 8709121, 0, 17418240, True),
    (23, 2, 'cyclic', 18, 18, 8622721, 345600, 17591040, True),
    (24, 1, 'cyclic', 18, 6, 8622721, 345600, 17591040, True),
    (25, -1, 'cyclic', 18, 3, 8622721, 0, 17245440, True),
    (26, 1, 'cyclic', 12, 6, 13063681, 0, 26127360, True),
    (27, -1, 'cyclic', 12, 6, 13063681, 0, 26127360, True),
    (28, -3, 'cyclic', 6, 3, 25868161, 0, 51736320, True),
    (29, 1, 'cyclic', 6, 6, 26127361, 0, 52254720, True),
    (30, 1, 'cyclic', 6, 3, 25868161, 0, 51736320, True),
    (31, 3, 'elem2(Irr E, realised)', 768, 6, 191971, 40500, 424440, True),
    (32, 1, 'elem2(Irr E, realised)', 384, 6, 383941, 16200, 784080, True),
    (33, -1, 'elem2(Irr E, realised)', 384, 6, 383941, 16200, 784080, True),
    (34, 1, 'elem2(Irr E, realised)', 384, 6, 383941, 48600, 816480, True),
    (35, 2, 'elem2(Irr E, realised)', 384, 6, 383941, 48600, 816480, True),
    (36, 1, 'elem2(Irr E, realised)', 60, 3, 2586817, 0, 5173632, True),
    (37, -3, 'elem2(Irr E, realised)', 60, 15, 2586817, 0, 5173632, True),
    (38, 1, 'elem2(Irr E, realised)', 48, 6, 3168721, 259200, 6596640, True),
    (39, 1, 'elem2(Irr E, realised)', 48, 6, 3168721, 129600, 6467040, True),
    (40, 1, 'elem2(Irr E, realised)', 48, 6, 3168721, 129600, 6467040, True),
    (41, -1, 'elem2(Irr E, realised)', 96, 6, 1600561, 64800, 3265920, True),
    (42, -1, 'elem2(Irr E, realised)', 48, 12, 3201121, 129600, 6531840, True),
    (43, 1, 'elem2(Irr E, realised)', 48, 12, 3201121, 129600, 6531840, True),
    (44, 1, 'elem2(Irr E, realised)', 48, 12, 3201121, 259200, 6661440, True),
    (45, -1, 'elem2(Irr E, realised)', 96, 6, 1600561, 64800, 3265920, True),
    (46, -1, 'elem2(Irr E, realised)', 48, 6, 3201121, 0, 6402240, True),
    (47, 1, 'elem2(Irr E, realised)', 48, 6, 3201121, 0, 6402240, True),
    (48, 1, 'elem2(Irr E, realised)', 48, 3, 3201121, 0, 6402240, True),
    (49, -1, 'elem2(Irr E, realised)', 24, 6, 6402241, 259200, 13063680, True),
    (50, -1, 'elem2(Irr E, realised)', 36, 6, 4311361, 172800, 8795520, True),
    (51, 2, 'elem2(Irr E, realised)', 36, 18, 4311361, 0, 8622720, True),
    (52, 3, 'elem2(Irr E, realised)', 36, 6, 4311361, 172800, 8795520, True),
    (53, -2, 'elem3(Irr E, realised)', 729, 3, 215041, 0, 430080, True),
    (54, 3, 'elem3(Irr E, realised)', 4374, 3, 35841, 0, 71680, True),
    (55, 17, 'elem3(Irr E, realised)', 1458, 6, 107521, 0, 215040, True),
    (56, -29, 'elem3(Irr E, realised)', 1458, 6, 107521, 0, 215040, True),
    (57, -26, 'elem3(Irr E, realised)', 1458, 6, 107521, 0, 215040, True),
    (58, 22, 'elem3(Irr E, realised)', 1458, 3, 107521, 0, 215040, True),
    (59, -3, 'elem3(Irr E, realised)', 486, 3, 322561, 0, 645120, True),
    (60, -3, 'elem3(Irr E, realised)', 486, 3, 322561, 0, 645120, True),
    (61, -1, 'elem3(Irr E, realised)', 486, 6, 322561, 0, 645120, True),
    (62, -5, 'elem3(Irr E, realised)', 162, 3, 967681, 0, 1935360, True),
    (63, 7, 'elem3(Irr E, realised)', 162, 6, 967681, 0, 1935360, True),
    (64, -3, 'elem3(Irr E, realised)', 486, 6, 319361, 12800, 651520, True),
    (65, 2, 'elem3(Irr E, realised)', 486, 3, 319361, 0, 638720, True),
    (66, -6, 'elem3(Irr E, realised)', 486, 6, 319361, 12800, 651520, True),
    (67, 2, 'elem3(Irr E, realised)', 486, 3, 319361, 0, 638720, True),
    (68, -5, 'elem3(Irr E, realised)', 486, 6, 319361, 12800, 651520, True),
    (69, 6, 'elem3(Irr E, realised)', 486, 6, 319361, 12800, 651520, True),
    (70, 2, 'elem3(Irr E, realised)', 486, 3, 319361, 0, 638720, True),
    (71, -2, 'elem3(Irr E, realised)', 486, 3, 319361, 0, 638720, True),
    (72, -5, 'elem3(Irr E, realised)', 162, 6, 958081, 38400, 1954560, True),
    (73, -1, 'elem3(Irr E, realised)', 54, 3, 2903041, 0, 5806080, True),
    (74, -1, 'elem3(Irr E, realised)', 54, 3, 2903041, 0, 5806080, True),
    (75, -1, 'elem3(Irr E, realised)', 54, 6, 2903041, 0, 5806080, True),
    (76, 2, 'elem3(Irr E, realised)', 54, 3, 2903041, 0, 5806080, True),
    (77, -1, 'elem3(Irr E, realised)', 36, 3, 4354561, 0, 8709120, True),
    (78, -1, 'elem3(Irr E, realised)', 36, 12, 4354561, 0, 8709120, True),
    (79, -1, 'elem3(Irr E, realised)', 36, 3, 4354561, 0, 8709120, True),
    (80, 1, 'elem3(Irr E, realised)', 36, 3, 4354561, 0, 8709120, True),
    (81, 2, 'elem3(Irr E, realised)', 36, 6, 4354561, 0, 8709120, True),
    (82, 1, 'elem3(Irr E, realised)', 36, 3, 4354561, 0, 8709120, True),
    (83, -1, 'elem3(Irr E, realised)', 36, 6, 4354561, 0, 8709120, True),
    (84, -1, 'elem3(Irr E, realised)', 36, 6, 4354561, 0, 8709120, True),
]
# TUPLE_L: the 20 matrices of record 3 (DATUM 3) of tuples/g34_tuples.g, same encoding as the generators
TUPLE_L = (
    '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0',
    '0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0',
    '2 0 0 -1 1 1 0 -1 -1 0 1 1 1 1 2 0 0 -1 -1 0 1 1 0 -1 0 -1 1 1 2 0 1 1 0 -1 -1 0 1 1 -1 0 0 -1 2 0 1 1 0 -1 -1 0 0 -1 1 1 0 -1 2 0 1 1 0 -1 1 1 -1 0 1 1 0 -1 2 0',
    '2 0 1 1 0 -1 0 -1 -1 0 1 1 0 -1 2 0 1 1 1 1 0 -1 -1 0 1 1 0 -1 2 0 -1 0 1 1 0 -1 1 1 0 -1 -1 0 2 0 1 1 0 -1 -1 0 1 1 0 -1 0 -1 2 0 1 1 0 -1 -1 0 1 1 1 1 0 -1 2 0',
    '2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0',
    '2 0 0 -1 0 -1 0 -1 1 1 0 -1 1 1 2 0 -1 0 -1 0 0 -1 -1 0 1 1 -1 0 2 0 -1 0 0 -1 -1 0 1 1 -1 0 -1 0 2 0 0 -1 -1 0 0 -1 1 1 1 1 1 1 2 0 1 1 1 1 -1 0 -1 0 -1 0 0 -1 2 0',
    '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0',
    '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0',
    '2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0',
    '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
    '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0',
    '2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0',
    '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0',
    '3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 -3 -3 0 0 0 0',
    '2 0 0 -1 0 -1 0 -1 1 1 0 -1 1 1 2 0 -1 0 -1 0 0 -1 -1 0 1 1 -1 0 2 0 -1 0 0 -1 -1 0 1 1 -1 0 -1 0 2 0 0 -1 -1 0 0 -1 1 1 1 1 1 1 2 0 1 1 1 1 -1 0 -1 0 -1 0 0 -1 2 0',
    '2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0 -1 0 -1 0 -1 0 -1 0 -1 0 -1 0 2 0',
    '2 0 1 1 0 -1 0 -1 -1 0 1 1 0 -1 2 0 1 1 1 1 0 -1 -1 0 1 1 0 -1 2 0 -1 0 1 1 0 -1 1 1 0 -1 -1 0 2 0 1 1 0 -1 -1 0 1 1 0 -1 0 -1 2 0 1 1 0 -1 -1 0 1 1 1 1 0 -1 2 0',
    '2 0 0 -1 1 1 0 -1 -1 0 1 1 1 1 2 0 0 -1 -1 0 1 1 0 -1 0 -1 1 1 2 0 1 1 0 -1 -1 0 1 1 -1 0 0 -1 2 0 1 1 0 -1 -1 0 0 -1 1 1 0 -1 2 0 1 1 0 -1 1 1 -1 0 1 1 0 -1 2 0',
    '0 0 0 0 0 0 0 0 0 0 -3 -3 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0',
    '3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 3 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0',
)

if __name__ == "__main__":
    main()
