#!/usr/bin/env python3
"""Saltillo en verbos con vocal y -an: ixak'an (tú diste) / ix'ak'an (quien dio), según tu_quien.tsv.
Uso: fix_tu_quien.py entrada.xml tu_quien.tsv salida.xml"""
import sys, re, collections

ent, tsv, sal = sys.argv[1:4]
D = collections.defaultdict(list)
for l in open(tsv, encoding='utf8'):
    if l.startswith('#'): continue
    b, c, v, a, d, _ = l.rstrip('\n').split('\t')
    D[b, c, v].append((a, d))
s = open(ent, encoding='utf8').read()
out, b, c, n, faltan = [], None, None, 0, []
for p in re.split(r'(<(?:BIBLEBOOK|CHAPTER)\b[^>]*>|<VERS\b[^>]*>.*?</VERS>)', s, flags=re.S):
    if p.startswith('<BIBLEBOOK'): b = re.search(r'bnumber="(\d+)"', p)[1]
    elif p.startswith('<CHAPTER'): c = re.search(r'cnumber="(\d+)"', p)[1]
    elif p.startswith('<VERS'):
        v, i = re.search(r'vnumber="(\d+)"', p)[1], 0
        for a, d in D.get((b, c, v), ()):
            m = re.compile(rf"(?<![\w']){re.escape(a)}(?![\w'])").search(p, i)
            if not m: faltan.append((b, c, v, a)); continue
            p = p[:m.start()] + d + p[m.end():]
            i = m.start() + len(d); n += a != d
    out.append(p)
open(sal, 'w', encoding='utf8').write(''.join(out))
print(n, 'cambios;', len(faltan), 'no encontrados', faltan[:5])
