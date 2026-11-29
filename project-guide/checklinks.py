import re, sys

d = open(sys.argv[1], 'rb').read().decode('latin-1')
objs = {int(m.group(1)): m.group(2) for m in re.finditer(r'(?<!\d)(\d+) 0 obj\b(.*?)endobj', d, re.S)}


def kids(n):
    o = objs[n]
    if re.search(r'/Type\s*/Pages\b', o):
        arr = re.search(r'/Kids\s*\[(.*?)\]', o, re.S).group(1)
        out = []
        for k in re.findall(r'(\d+) 0 R', arr):
            out += kids(int(k))
        return out
    return [n]


cat = next(o for o in objs.values() if re.search(r'/Type\s*/Catalog\b', o))
pages = kids(int(re.search(r'/Pages\s+(\d+) 0 R', cat).group(1)))
page_no = {obj: i + 1 for i, obj in enumerate(pages)}
dm = re.search(r'/Dests\s+(\d+) 0 R', cat)
dbody = objs[int(dm.group(1))] if dm else cat
dests = {name: page_no[int(ref)] for name, ref in re.findall(r'/([A-Za-z0-9_\-]+)\s*\[\s*(\d+) 0 R\s*/XYZ', dbody)}

links = []
for p in pages:
    ar = re.search(r'/Annots\s*\[(.*?)\]', objs[p], re.S)
    refs = re.findall(r'(\d+) 0 R', ar.group(1)) if ar else []
    if not ar:
        ar2 = re.search(r'/Annots\s+(\d+) 0 R', objs[p])
        refs = re.findall(r'(\d+) 0 R', objs[int(ar2.group(1))]) if ar2 else []
    for r in refs:
        a = objs[int(r)]
        if '/Link' in a:
            m = re.search(r'/Dest\s*/([A-Za-z0-9_\-]+)', a)
            links.append((page_no[p], m.group(1) if m else None, 'URI' if '/URI' in a else ''))

internal = [l for l in links if l[1]]
broken = [l for l in internal if l[1] not in dests]
print('pages:', len(pages), '| link areas:', len(links), '| internal:', len(internal),
      '| external:', sum(1 for l in links if l[2] == 'URI'), '| broken internal:', len(broken))
if broken:
    print(broken[:10])
want = ['map', 'context', 'problem', 'idea', 'pipeline', 'build', 'data', 'measure', 'cheaper', 'better', 'safety',
        'research', 'limits', 'glossary', 'refs', 'testing', 'why', 'qa', 't-sweep', 't-browser', 't-models', 't-mlp', 't-code', 's-train', 's-input', 's-scale', 's-keys', 's-encrypt', 's-gate',
        's-compute', 's-return', 's-decrypt', 's-result', 'c-browser', 'c-gateway', 'c-service', 'c-model']
print({k: dests.get(k) for k in want})
print('contents page targets (page 2):', [(n, dests.get(n)) for _, n, _ in [l for l in internal if l[0] == 2]])
print('pipeline diagram targets (page 6):', sorted({(n, dests.get(n)) for p, n, _ in internal if p == 6}, key=lambda x: x[1] or 0))
print('glossary links to wrong place:', sum(1 for _, n, _ in internal if n.startswith('g-') and dests.get(n) not in (37, 38, 39)))
