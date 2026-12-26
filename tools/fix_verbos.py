#!/usr/bin/env python3
"""Une tiempo + persona + verbo en una palabra (Gramática normativa ALMG, 3.6.3.1): ixinwayi, olachb'at, tzink'ulej, ixyal, ix'och.
La persona pierde la h al ligarse al tiempo. Con max/maj/wan la negación queda aparte: max hinxiwlaj.
«ix» = mujer no se toca. Lo que no se puede decidir se escribe en el informe y queda separado.
Correr una sola vez sobre texto con las marcas separadas. Uso: fix_verbos.py entrada.xml salida.xml informe.tsv
"""
import re, sys, os, collections
import xml.etree.ElementTree as ET
AQUI = os.path.dirname(os.path.abspath(__file__))
VOC = 'aeiouáéíóú'
PERS = {'hin','hach','honh','hex','ha','ko','he'}; ERG = {'hin','ha','ko','he'}
TZ = {'tzin','tzach','tzonh','tzex','tza','tze','sko','ske'}
NOVERBO = set(open(os.path.join(AQUI,'ix_mujer.txt'),encoding='utf-8').read().split())
ADV = {'te','komon','wach','wach\'','am','xo'}
DOBLE = set(open(os.path.join(AQUI,'ix_doble.txt'),encoding='utf-8').read().split('\n'))
PASADO = set("yil stanhwej yuk' swa scha' xit' stup yik'elta smuk skolkanel schonh k'anab'ajan yak'xikan mak'jipoj b'ochaj b'ochajk'e alchajel tz'ib'chajb'at sat smilchamok slo syumkanel ik'chajkot smak skol sch'oxo' awtajkot".split())
def pasado(w, prev):
    if w in PASADO: return True
    if w == "sb'i'ej": return prev not in ("yak'", 'ix', "heb'")
    if w == "sk'ub'ejel": return prev != "heb'"
    if w == 'sman': return prev == "k'e'en"
    if w == "sik'an": return prev == 'winh'
    return False
SINT = {'^','.',',',':',';','?','!','-','”','“','(','¿','¡',"chi'",'tik','ayik','tas','toxo','haxo','yujto',"hata'",'icha','to','tato','palta','ichato','masanto','haton','mach','elanhchamel','tastak','jehová','dios','jesús','tonhej','pax','wal',"b'aj",'yik',"ha'in","ha'ach","ha'","ta'",'ajtil','aytil',"b'ak'inh",'jaye\'','jantak','hato'}
src, dst, inf = sys.argv[1:4]
texto = open(src, encoding='utf-8', newline='').read()
TOK = re.compile(r"[\w']+|[^\w\s]")
versos = [m for m in re.finditer(r"<VERS\b[^>]*?(?<!/)>(.*?)</VERS>|<VERS\b[^>]*/>", texto, re.S)]
refs = [(b.get('bname').title(), c.get('cnumber'), v.get('vnumber')) for b in ET.fromstring(texto.encode('utf-8')).iter('BIBLEBOOK') for c in b.iter('CHAPTER') for v in c.iter('VERS')]
assert len(refs) == len(versos)
Z = [TOK.findall(m[1] or '') for m in versos]
uni = collections.Counter(w.lower() for t in Z for w in t)
seg = {a: collections.Counter() for a in ('ix','ol','max','maj','winh','fr')}
for t in Z:
    for i in range(len(t)-1):
        a, w = t[i].lower(), t[i+1].lower()
        if a in seg: seg[a][w] += 1
        if a in TZ or (a in PERS and i and t[i-1].lower() in ('ol','max','maj')): seg['fr'][w] += 1
glot, plano = collections.Counter(), collections.Counter()
for w, n in uni.items():
    for pre, c in (("tz'", glot), ('tz', plano)):
        if w.startswith(pre) and w[len(pre):len(pre)+1] in VOC and len(w) > len(pre):
            r = w[len(pre):]
            for j in range(1, len(r)+1): c[r[:j]] += n
            c[r+'$'] += n
def saltillo(r):
    if glot[r+'$'] or plano[r+'$']: return glot[r+'$'] >= plano[r+'$']
    for j in range(len(r), 1, -1):
        if glot[r[:j]] or plano[r[:j]]: return glot[r[:j]] >= plano[r[:j]]
    return True
def pega(pre, w):
    l = w.lower()
    if re.match(r"h(?:ey[aeiou]|alan|ilan)", l): return pre + w[1:]
    if l.startswith('helx'): return pre + "'" + w[1:]
    if l[0] in VOC: return pre + ("'" if saltillo(l) else '') + w
    return pre + w
def base(w):
    for p in ('hey','hin','ko','ha'):
        if w.startswith(p) and len(w) > len(p)+2: return w[len(p):]
    if w[0] in 'ywk' and w[1:2] and w[1] in VOC: return w[1:]
    if w[0] == 's' and w[1:2] and w[1] not in VOC+"'": return w[1:]
    return w
ev = collections.Counter()
for a in ('ol','max','maj','fr'):
    for w, n in seg[a].items():
        if w not in PERS and w[0].isalpha(): ev[base(w)] += n
n, dudas, uniones = collections.Counter(), [], []
def une_verso(k, s):
    T = [(m.start(), m.end(), m.group()) for m in TOK.finditer(s)]
    L = [t[2].lower() for t in T]; out, fin, i = [], 0, 0
    def pal(j): return j < len(T) and T[j][2][0].isalpha() and s[T[j-1][1]:T[j][0]].isspace()
    def duda(a, b, por): dudas.append((*refs[k], por, s[T[a][0]:T[min(b, len(T)-1)][1]], ' '.join(s.split()))); n['duda '+por] += 1
    while i < len(T):
        a, j, por = L[i], i+1, None
        if a not in ('ix','ol','max','maj','wan') and a not in TZ or not pal(j): i += 1; continue
        ps = []
        if a in TZ: ps = [a]
        if a not in TZ and L[j] in PERS and pal(j+1): ps.append(L[j]); j += 1
        if ps and L[j] in ERG and pal(j+1): ps.append(L[j]); j += 1
        w = L[j]
        if not ps:
            if a not in ('ix','ol'): i += 1; continue
            if T[j][2][0].isupper(): i += 1; continue
            if a == 'ix':
                if w in NOVERBO or w == 'ix' or w in TZ or w in PERS: n['ix mujer'] += 1; i += 1; continue
                if i and L[i-1] == 'ix' and (i < 2 or L[i-2] != 'ix'): por = None if f'{refs[k][0]} {refs[k][1]}:{refs[k][2]}' in DOBLE else 'ix ix'
                if w == 'aj' and j+1 < len(T) and T[j+1][2][0].isupper(): n['ix mujer'] += 1; i += 1; continue
                p = .15*seg['winh'][w]/seg['ix'][w]
                if p > .03 and w not in ('aj','wal') and (L[i-1] if i else '^') not in SINT and por is None:
                    if not pasado(w, L[i-1]) and f'{refs[k][0]} {refs[k][1]}:{refs[k][2]}' not in DOBLE: n['ix mujer'] += 1; i += 1; continue
            if w in ADV or (w == 'wal' and pal(j+1) and ev[base(L[j+1])] >= 5 and L[j+1] not in ('t\'a',)): por = 'adverbio'
        else:
            if a == 'ix' and (w in NOVERBO or T[j][2][0].isupper()): n['ix mujer'] += 1; i += 1; continue
            if w in ADV or w == 'wal' and pal(j+1) and ev[base(L[j+1])] >= 5: por = 'adverbio'
            elif T[j][2][0].isupper() or w == "swach'": por = 'no verbo'
        if por: duda(i, j, por); i += 1; continue
        ori = s[T[i][0]:T[i][1]]
        uniones.append((k, i, a, len(ps), L[i-1] if i else '^', w, s[max(0,T[i][0]-45):T[j][1]+30]))
        if a in ('max','maj','wan'):
            pre = s[T[i+1][0]:T[i+1][1]] + ''.join(p[1:] if p[0] == 'h' else p for p in ps[1:]); ini = T[i+1][0]
        else:
            r = ps if a not in TZ else ps[1:]
            pre = ori + ''.join(p[1:] if p[0] == 'h' else p for p in r); ini = T[i][0]
        out.append(s[fin:ini] + pega(pre, T[j][2])); fin = T[j][1]
        n[a if a not in TZ else 'tz/s'] += 1; n['con persona' if ps else '3.ª persona'] += 1; i = j+1
    return ''.join(out) + s[fin:]
sal, f = [], 0
for k, m in enumerate(versos):
    if m[1] is None: continue
    sal.append(texto[f:m.start(1)] + une_verso(k, m[1])); f = m.end(1)
open(dst, 'w', encoding='utf-8', newline='').write(''.join(sal) + texto[f:])
with open(inf, 'w', encoding='utf-8') as h:
    for d in dudas: h.write('\t'.join(d)+'\n')
print(dict(n))
