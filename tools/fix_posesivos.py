#!/usr/bin/env python3
"""Une el posesivo a la palabra chuj (ALMG: hinmam, hak'o'ol, kochonhab', hemul). Palabras: posesivos.txt.
Los préstamos sin adaptar (ko Diosal, hin gana) van separados. «ha» también es enfoque («Ha chonhab' Betel»):
esos casos están en posesivos_separados.tsv y no se tocan. Correr una sola vez sobre texto con posesivo separado.
Uso: fix_posesivos.py CHSM.xml
"""
import re, sys, os, collections
import xml.etree.ElementTree as ET
AQUI = os.path.dirname(os.path.abspath(__file__))
palabras = open(os.path.join(AQUI, 'posesivos.txt'), encoding='utf-8').read().split()
sep = {tuple(l.split('\t')[:4]) for l in open(os.path.join(AQUI, 'posesivos_separados.tsv'), encoding='utf-8') if l.strip() and l[0] != '#'}
alt = '|'.join(sorted(map(re.escape, palabras), key=len, reverse=True))
RX = re.compile(rf"(?<![\w'])(hin|ha|ko|he) ((?:{alt})(?:ok|xo|nhej|ton|to)*(?:laj|okab'|okxo)?)(?![\w'])", re.I)
p = sys.argv[1]
texto = open(p, encoding='utf-8', newline='').read()
refs = iter([(b.get('bname').title(), c.get('cnumber'), v.get('vnumber')) for b in ET.parse(p).iter('BIBLEBOOK') for c in b.iter('CHAPTER') for v in c.iter('VERS')])
n = collections.Counter()
def verso(m):
    if m.group(2) is None: next(refs); return m.group(0)
    ref = next(refs); k = 0
    def une(x):
        nonlocal k
        q = x.group(1).lower()
        if q == 'ha':
            k += 1
            if (*ref, str(k)) in sep: n['ha separado'] += 1; return x.group(0)
        n[q] += 1
        return x.group(1) + x.group(2)
    return m.group(1) + RX.sub(une, m.group(2)) + m.group(3)
texto = re.sub(r"(<VERS\b[^>]*?(?<!/)>)(.*?)(</VERS>)|<VERS\b[^>]*/>", verso, texto, flags=re.S)
assert next(refs, None) is None
open(p, 'w', encoding='utf-8', newline='').write(texto)
print(dict(n))
