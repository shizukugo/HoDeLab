"""AD.1(b) aggregates quoted in research/notes/splitness-note.md, read from the committed outputs.

Run (from the repo root):
    python3 research/experiments/ad1b-summary.py > research/experiments/ad1b-summary.out
"""
import re

def lines(path, keys):
    txt = open(path).read().replace('\\\n', '')
    txt = re.sub(r'\n(?!(%s))' % '|'.join(keys), ' ', txt)
    return [l for l in txt.split('\n') if l.strip()]

def field(line, k):
    return re.search(k + r'=\s*(\[[^\]]*\]|\S+)', line).group(1)

modes = {}
for f in (1, 2):
    for l in lines('research/experiments/gap/ad1b-faithful-%d.out' % f, ['CHAR', 'TOTAL', 'CAPPED']):
        if l.startswith('CHAR'):
            m = (f, field(l, 'mode'))
            row = modes.setdefault(m, [0, 0, 0, 0, []])
            row[0] += 1
            row[1] += int(field(l, 'weil_data'))
            row[2] += int(field(l, 'realizable'))
            row[3] += int(field(l, 'records'))
            row[4].append(field(l, 'id').replace(' ', ''))
        elif l.startswith('TOTAL'):
            print(re.sub(r'\s+', ' ', l))
for (f, mode), (nch, weil, real, rec, ids) in sorted(modes.items()):
    print('FIELD %d mode=%s characters=%d weil_data=%d realizable=%d records=%d groups=%d ids=%s'
          % (f, mode, nch, weil, real, rec, len(set(ids)), ' '.join(ids)))
groups = {}
for l in open('research/experiments/ad1b-disc.out'):
    if l.startswith('GROUP'):
        key = (field(l, 'field'), field(l, 'mode'))
        g = groups.setdefault(key, [0, 0, 0])
        g[0] += int(field(l, 'records')); g[1] += int(field(l, 'split')); g[2] += int(field(l, 'nonsplit'))
for (fld, mode), (rec, sp, ns) in sorted(groups.items()):
    print('CLASSES field=%s mode=%s records=%d split=%d nonsplit=%d' % (fld, mode, rec, sp, ns))
