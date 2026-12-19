"""AD.1(b) exact discriminant classes for the records of the full faithful scan, and Schur-index certificates.

Run (from the repo root):
    python3 research/experiments/ad1b-disc.py research/experiments/gap/ad1b-faithful-1.txt.gz research/experiments/gap/ad1b-faithful-2.txt.gz research/experiments/gap/ad1b-p96.txt.gz research/experiments/gap/ad1b-noS.txt > research/experiments/ad1b-disc.out

Records with a subgroup S (dim rho^S = 1) are analysed by research/experiments/ac2-disc.py (imported unchanged:
cover, integral homology, intersection form, deck matrices, V = (e_chi + e_chibar) a_S H_1, det_K H, Hilbert-symbol
norm test, and its Silaev self-test).

Characters without such S ([168,21], [168,23] over Q(sqrt-7); [96,123] over Q(sqrt-2)) get a certificate that the
simple component of Q[G] is not M_d(K), i.e. that the Schur index is not 1. Take S with dim rho^S = 2. If the
component were M_d(K), the self-adjoint part of the corner e a_S Q[G] a_S would be all self-adjoint endomorphisms of
the K-plane rho^S for a positive definite Hermitian form, and would contain a rank-one projection, whose two
eigenvalues 1, 0 on rho^S give (lam1 - lam2)^2 = 1. For b = c_0 a_S + sum c_i h_i, (lam1 - lam2)^2 = 2 tr(b^2) - tr(b)^2
is a positive definite ternary rational form in (c_1, c_2, c_3); so the quaternary form Q(c) - w^2 would be isotropic
over Q. The script diagonalises Q exactly and finds a prime p where Q(c) - w^2 is anisotropic over Q_p
(Serre, A Course in Arithmetic, Ch. IV, Thm 6), which is the certificate.
"""
import gzip, importlib.util, json, re, sys
from fractions import Fraction as Fr
import flint

_spec = importlib.util.spec_from_file_location('ac2disc', 'research/experiments/ac2-disc.py')
disc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(disc)


# ---------- sparse rational group algebra Q[G] ----------
class QG:
    def __init__(self, rec):
        self.mt = [[x - 1 for x in row] for row in rec['mult']]
        self.n = len(self.mt)
        self.e = next(x for x in range(self.n) if all(self.mt[x][y] == y for y in range(self.n)))
        self.inv = [next(y for y in range(self.n) if self.mt[x][y] == self.e) for x in range(self.n)]
        self.chi = [(Fr(a, b), Fr(c, f)) for (a, b), (c, f) in zip(rec['chi_re'], rec['chi_im'])]
    def mul(self, a, b):
        c = {}
        for x, ax in a.items():
            row = self.mt[x]
            for y, by in b.items():
                z = row[y]
                c[z] = c.get(z, 0) + ax * by
        return {z: v for z, v in c.items() if v != 0}
    def tr(self, a):
        """trace of rho(a) = sum_x a_x chi(x), as a pair (rational part, sqrt(-D) part)."""
        return (sum(v * self.chi[x][0] for x, v in a.items()), sum(v * self.chi[x][1] for x, v in a.items()))
    def avg(self, S):
        return {x: Fr(1, len(S)) for x in S}

def corner(A, S):
    """aS and three self-adjoint corner elements h_1..h_3 that with aS span the self-adjoint part of
    e aS Q[G] aS (checked: their trace Gram matrix has rank 4); t1_i = tr rho(h_i), t2_ij = tr rho(h_i h_j)."""
    aS = A.avg(S)
    assert A.tr(aS) == (2, 0)                              # dim rho^S = 2
    gram = lambda xs: [[A.tr(A.mul(x, y))[0] for y in xs] for x in xs]
    chosen = [aS]
    for g in range(A.n):
        h = A.mul(A.mul(aS, {g: Fr(1), A.inv[g]: Fr(1)} if g != A.inv[g] else {g: Fr(2)}), aS)
        if not h:
            continue
        assert A.tr(h)[1] == 0                             # self-adjoint: rational trace
        trial = chosen + [h]
        gm = gram(trial)
        M = flint.fmpq_mat(len(trial), len(trial), [flint.fmpq(v.numerator, v.denominator) for r in gm for v in r])
        if M.rank() == len(trial):
            chosen = trial
        if len(chosen) == 4:
            break
    assert len(chosen) == 4
    hs = chosen[1:]
    return aS, hs, [A.tr(h)[0] for h in hs], gram(hs)

def disc_form(t1, t2):
    """b = sum c_i h_i acts on rho^S with eigenvalues lam1, lam2; (lam1 - lam2)^2 = 2 tr(b^2) - tr(b)^2 = c^T Q c."""
    return [[2 * t2[i][j] - t1[i] * t1[j] for j in range(3)] for i in range(3)]

def diagonal(Q):
    M = [row[:] for row in Q]
    d = []
    for k in range(len(M)):
        piv = M[k][k]
        assert piv > 0                                     # (lam1 - lam2)^2 > 0 off the scalars: positive definite
        d.append(piv)
        for i in range(k + 1, len(M)):
            for j in range(k + 1, len(M)):
                M[i][j] -= M[i][k] * M[k][j] / piv
    return d

def is_square_Qp(x, p):
    num, den, v = x.numerator, x.denominator, 0
    while num % p == 0:
        num //= p; v += 1
    while den % p == 0:
        den //= p; v -= 1
    if v % 2:
        return False
    u = num * den                                          # same square class as num/den
    return u % 8 == 1 if p == 2 else disc.legendre(u, p) == 1

def hilbert_q(a, b, p):
    return disc.hilbert(a.numerator * a.denominator, b.numerator * b.denominator, p)

def anisotropic_primes(qs):
    """Primes p at which the diagonal quaternary form sum q_i x_i^2 is anisotropic over Q_p (Serre, Ch. IV, Thm 6:
    rank 4 is anisotropic iff the discriminant is a square and the Hasse invariant is -(-1,-1)_p)."""
    ps = {2}
    for q in qs:
        ps |= disc.primes_of(q.numerator) | disc.primes_of(q.denominator)
    out = []
    d = Fr(1)
    for q in qs:
        d *= q
    for p in sorted(ps):
        eps = 1
        for i in range(4):
            for j in range(i + 1, 4):
                eps *= hilbert_q(qs[i], qs[j], p)
        if is_square_Qp(d, p) and eps == -hilbert_q(Fr(-1), Fr(-1), p):
            out.append(p)
    return out

_cert_cache = {}
def index_not_one(rec):
    """Certificate that the simple component of Q[G] for chi is not M_d(K). If it were, a self-adjoint rank-one
    idempotent b of the corner would have eigenvalues 1, 0 on rho^S, so c^T Q c = 1 for its coordinates c (the a_S
    coordinate does not enter), i.e. q1 x^2 + q2 y^2 + q3 z^2 - w^2 would be isotropic over Q. Returns (S order,
    diagonal of Q, primes where that form is anisotropic); a nonempty list of primes is the certificate."""
    key = (tuple(rec['id']), rec['chi'])
    if key not in _cert_cache:
        A = QG(rec)
        S = [x - 1 for x in sorted(rec['S2'], key=len, reverse=True)[0]]
        aS, hs, t1, t2 = corner(A, S)
        qs = diagonal(disc_form(t1, t2))
        _cert_cache[key] = (len(S), qs, anisotropic_primes(qs + [Fr(-1)]))
    return _cert_cache[key]

if __name__ == '__main__':
    t1 = disc.analyse(disc.cyclic_record(6, (1, 1, 1, 3, 4, 4, 5, 5), 3, 1), 'SELFTEST Z/6 Silaev (1,1,1,3,4,4,5,5)')
    assert not t1['split']
    recs = []
    for path in sys.argv[1:]:
        opener = gzip.open if path.endswith('.gz') else open
        raw = opener(path, 'rt').read().replace('\\\n', '')
        recs += [json.loads(chunk) for chunk in re.split(r'\n(?=\{"field")', raw.strip()) if chunk.strip()]
    print('records:', len(recs))
    per, contradictions = {}, 0
    excluded = {}
    for k, rec in enumerate(recs):
        if rec.get('certificate') or not rec['S']:
            sz, qs, ps = index_not_one(rec)
            ck = (tuple(rec['id']), rec['chi'])
            if ck not in excluded:
                excluded[ck] = 0
                print('SCHUR id=%s chi=%s deg=%s: corner of S of order %d, disc form diagonal %s, '
                      'q1x^2+q2y^2+q3z^2-w^2 anisotropic at %s -> %s'
                      % (rec['id'], rec['chi'], rec['deg'], sz, [str(q) for q in qs], ps,
                         'Schur index is not 1 (certified)' if ps else 'no certificate'))
            if rec.get('certificate'):
                continue
            if ps:
                excluded[ck] += 1
                continue
        key = (rec['field'], tuple(rec['id']), rec['chi'], rec['deg'], rec['mode'])
        row = per.setdefault(key, [0, 0, 0])
        if not rec['S']:
            raise RuntimeError('record without S and without a Schur-index certificate: %d' % k)
        out = disc.analyse(rec, 'RECORD %d field=%s id=%s chi=%s deg=%s mode=%s classes=%s generating_tuples=%s' % (
            k, rec['field'], rec['id'], rec['chi'], rec['deg'], rec['mode'], rec['classes'],
            rec['generating_tuples']))
        row[0] += 1
        row[1 if out['split'] else 2] += 1
        if rec['mode'] == 'lemmaC' and not out['split']:
            contradictions += 1
            print('CONTRADICTION with Corollary C on record %d' % k)
    for (field, gid, chi, deg, mode), (tot, sp, ns) in sorted(per.items()):
        print('GROUP field=%s id=%s chi=%s deg=%s mode=%s records=%d split=%d nonsplit=%d'
              % (field, list(gid), chi, deg, mode, tot, sp, ns))
    tot = sum(r[0] for r in per.values()); sp = sum(r[1] for r in per.values()); ns = sum(r[2] for r in per.values())
    for (gid, chi), cnt in sorted(excluded.items()):
        print('EXCLUDED id=%s chi=%s data_records=%d (Schur index not 1: no Weil sixfold through Lemma B)'
              % (list(gid), chi, cnt))
    print('SUMMARY records=%d split=%d nonsplit=%d corollary_C_contradictions=%d excluded_records=%d' % (
        tot, sp, ns, contradictions, sum(excluded.values())))
