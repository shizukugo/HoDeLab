# Phase BA (orchestrator task BA-3): exact sha256 / size manifest and a mechanical floating-point audit of the
# committed experiment scripts and outputs of Phases AK-BA, for handoff/v3/EXPERIMENTS_MANIFEST.md.
#
# Run from the repository root:
#   python3 research/experiments/ba3-handoff-manifest.py > research/experiments/ba3-handoff-manifest.out
#
# What it does (integers and strings only; no floating point anywhere):
#   1. lists every file research/experiments/<prefix>... with prefix ak..az or ba..bz and suffix .py or .out
#      (this script and its own output are excluded), with sha256, size in bytes and line count;
#   2. parses every listed .py with the Python `ast` module and reports, with line numbers and the source line,
#      every construct that can produce a floating-point value in Python:
#        float literals; calls float(...); true division '/' (BinOp or AugAssign); powers with a negative
#        exponent literal; math/cmath functions other than gcd, lcm, comb, factorial, isqrt, prod, perm
#        (attribute access or `from math import ...`); numpy float functions, constants and dtypes (np.sqrt, np.pi,
#        np.linalg, np.float64, dtype=float, astype(float), ...); calls round(...); float-valued random draws
#        (x.random(), x.uniform(), x.gauss(), ...); wall-clock timing calls (time.time, perf_counter, monotonic,
#        process_time);
#   3. reports whether numpy is imported.
# The audit is mechanical: a flagged '/' is exact when both operands are Fractions or python-flint rationals, and a
# flagged timing call is harmless when its value only goes to stderr. That classification is done by reading the
# flagged lines (printed below) and is recorded in handoff/v3/EXPERIMENTS_MANIFEST.md, not decided here.
# GAP code embedded in strings is not parsed (GAP's '/' is exact on its integers, rationals and cyclotomics).
import ast, hashlib, os, re, sys

EXP = 'research/experiments'
PREFIX = re.compile(r'^(a[k-z]|b[a-z])[0-9]')
SELF = 'ba3-handoff-manifest'
assert os.path.isdir(EXP), 'run from the repository root'

OKMATH = {'gcd', 'lcm', 'comb', 'factorial', 'isqrt', 'prod', 'perm'}
RANDF = {'random', 'uniform', 'gauss', 'normalvariate', 'expovariate', 'betavariate', 'triangular',
         'lognormvariate', 'vonmisesvariate', 'paretovariate', 'weibullvariate'}
NPF = {'sqrt', 'exp', 'log', 'log2', 'log10', 'sin', 'cos', 'tan', 'pi', 'e', 'mean', 'std', 'var', 'true_divide',
       'divide', 'float64', 'float32', 'float16', 'floating', 'float_', 'average', 'linspace', 'inf', 'nan', 'complex128'}
TIMING = {'time.time', 'time.perf_counter', 'time.monotonic', 'time.process_time', 'perf_counter', 'monotonic',
          'process_time', 'time.perf_counter_ns', 'time.monotonic_ns', 'time.time_ns'}
CATS = ['float literal', 'float() call', "true division '/'", 'negative power', 'math/cmath non-integer',
        'numpy float op', 'round() call', 'float-valued random draw', 'timing call']


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        h.update(fh.read())
    return h.hexdigest()


def dotted(n):
    if isinstance(n, ast.Name):
        return n.id
    if isinstance(n, ast.Attribute):
        d = dotted(n.value)
        return (d + '.' if d else '') + n.attr
    if isinstance(n, ast.Call):
        return dotted(n.func) + '()'
    return ''


def is_neg_const(n):
    if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub) and isinstance(n.operand, ast.Constant):
        return True
    return isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool) and n.value < 0


def audit(src):
    tree = ast.parse(src)
    hits = {c: set() for c in CATS}
    numpy_imported = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            if any(a.name.split('.')[0] == 'numpy' for a in node.names):
                numpy_imported = True
        if isinstance(node, ast.ImportFrom):
            if (node.module or '').split('.')[0] == 'numpy':
                numpy_imported = True
            if node.module in ('math', 'cmath') and any(a.name not in OKMATH for a in node.names):
                hits['math/cmath non-integer'].add(node.lineno)
        if isinstance(node, ast.Constant) and type(node.value) in (float, complex):
            hits['float literal'].add(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            hits["true division '/'"].add(node.lineno)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            hits["true division '/'"].add(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow) and is_neg_const(node.right):
            hits['negative power'].add(node.lineno)
        if isinstance(node, ast.Attribute):
            d = dotted(node)
            if (d.startswith('math.') and node.attr not in OKMATH) or d.startswith('cmath.'):
                hits['math/cmath non-integer'].add(node.lineno)
            if (d.startswith('np.') or d.startswith('numpy.')) and (node.attr in NPF or '.linalg' in d):
                hits['numpy float op'].add(node.lineno)
        if isinstance(node, ast.Call):
            d = dotted(node.func)
            last = d.split('.')[-1]
            if d == 'float':
                hits['float() call'].add(node.lineno)
            if d == 'round':
                hits['round() call'].add(node.lineno)
            if d in TIMING:
                hits['timing call'].add(node.lineno)
            if last in RANDF and '.' in d:
                hits['float-valued random draw'].add(node.lineno)
            for kw in node.keywords:
                if kw.arg == 'dtype' and ('float' in ast.dump(kw.value) or 'complex' in ast.dump(kw.value)):
                    hits['numpy float op'].add(node.lineno)
            if last == 'astype' and node.args and ('float' in ast.dump(node.args[0]) or 'complex' in ast.dump(node.args[0])):
                hits['numpy float op'].add(node.lineno)
    return hits, numpy_imported


files = sorted(f for f in os.listdir(EXP)
               if PREFIX.match(f) and (f.endswith('.py') or f.endswith('.out')) and not f.startswith(SELF))
assert files, 'no files found'
print('Phase BA manifest of research/experiments/, prefixes ak..az and ba..bz (this script and its output excluded)')
print('files: %d (.py: %d, .out: %d)' % (len(files), sum(f.endswith('.py') for f in files), sum(f.endswith('.out') for f in files)))
print()
print('== FILES (sha256, bytes, lines) ==')
for f in files:
    p = os.path.join(EXP, f)
    with open(p, 'rb') as fh:
        data = fh.read()
    print('%s  %8d bytes  %7d lines  %s' % (sha(p), len(data), data.count(b'\n'), f))
print()
print('== FLOATING-POINT AUDIT OF THE .py FILES (mechanical; see the header for how flags are classified) ==')
summary = []
for f in files:
    if not f.endswith('.py'):
        continue
    src = open(os.path.join(EXP, f), encoding='utf-8').read()
    lines = src.split('\n')
    hits, npi = audit(src)
    flagged = [c for c in CATS if hits[c]]
    summary.append((f, [len(hits[c]) for c in CATS], npi))
    print('-- %s : numpy imported: %s ; flags: %s' % (f, 'yes' if npi else 'no',
          ', '.join('%s %d' % (c, len(hits[c])) for c in flagged) if flagged else 'none'))
    for c in flagged:
        for n in sorted(hits[c]):
            print('   [%s] line %d: %s' % (c, n, lines[n - 1].strip()[:160]))
print()
print('== SUMMARY (counts of flagged lines per category) ==')
print('script | ' + ' | '.join(CATS) + ' | numpy')
for f, counts, npi in summary:
    print('%s | %s | %s' % (f, ' | '.join(str(k) for k in counts), 'yes' if npi else 'no'))
print()
pys = [f[:-3] for f in files if f.endswith('.py')]
outs = [f[:-4] for f in files if f.endswith('.out')]
for o in outs:   # every output belongs to a script: same stem, or stem + '-' + argument (e.g. ax1-d-g31mu8-II.1)
    assert any(o == s or o.startswith(s + '-') for s in pys), o
for s in pys:    # every script has at least one committed output
    assert any(o == s or o.startswith(s + '-') for o in outs), s
print('every .out file belongs to a listed script, and every listed script has a committed .out file: True')
print('ALL ASSERTIONS PASSED')
