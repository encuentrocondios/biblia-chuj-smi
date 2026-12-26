#!/usr/bin/env python3
"""Une persona + verbo cuando no hay marca de tiempo (manh halo', syal hink'anan).
Uso: fix_persona.py entrada.xml verbos_evidencia.tsv salida.xml informe.tsv
evidencia.tsv: verbo<TAB>veces con persona ergativa<TAB>veces con absolutiva."""
import sys, re

ERG = {'ha', 'ko', 'he'}
PERS = ERG | {'hin', 'hach', 'honh', 'hex'}
AUX = set("manh manhxo manto mantzak maxtzak mokab' syal syalnhej yal olyal ol'aj ollaj tz'aj ix'aj laj slaj ixlaj "
          "tzul ixul b'ajtil b'aj ayik yiktax masanto ijan tzutej ixutej olutej swutej ixwutej olwutej tzeyutej ixeyutej "
          "oleyutej skutej ixkutej olkutej".split())
FUERA = set("te komon wach' wal diosal tik jax aj ja na jul chek k'exanh wila' b'ab'laj lino kotak k'ex tz'anh laj".split())
EK = re.compile(r"ek(cham(laj)?|och|koti?|k'e|ta)?$")
VOC = 'aeiouáéíóú'

ent, evf, sal, inf = sys.argv[1:5]
ev = {}
for l in open(evf, encoding='utf8'):
    w, a, b = l.rstrip('\n').split('\t'); ev[w] = (int(a), int(b))
uniones = []

def verso(t):
    P = re.split(r"([\w']+)", t)
    i = 1
    while i < len(P) - 2:
        p = P[i].lower()
        if p in PERS and P[i + 1] == ' ':
            prev = P[i - 2].lower() if i > 2 and P[i - 1] == ' ' else ''
            j, marcas = i, [p]
            q = P[i + 2].lower()
            if p not in ERG and q in ERG | {'hin'} and i + 4 < len(P) and P[i + 3] == ' ':
                marcas.append(q); j = i + 2
            w = P[j + 2]
            a, b = ev.get(w, (0, 0))
            u = marcas[-1]
            ok = w[:1].islower() and w not in FUERA and w not in PERS
            if u == 'ko' and EK.search(w):
                ok = ok and w != 'kachek'
            elif u in ERG:
                ok = ok and a > 0 and (len(marcas) == 2 or prev in AUX or (u != 'ha' and prev != ''))
            elif len(marcas) == 2:
                ok = ok and a > 0
            else:
                ok = ok and a + b > 0 and prev in AUX
            if ok:
                r = P[i] + ''.join(m.removeprefix('h') for m in marcas[1:])
                r += ("'" if w[0] in VOC else '') + (w[1:] if w[0] == 'h' else w)
                uniones.append((prev, ''.join(P[i:j + 3]), r))
                P[i:j + 3] = [r]
        i += 2
    return ''.join(P)

s = open(ent, encoding='utf8').read()
s = re.sub(r'(<VERS\b[^>]*>)(.*?)(</VERS>)', lambda m: m[1] + verso(m[2]) + m[3], s, flags=re.S)
open(sal, 'w', encoding='utf8').write(s)
with open(inf, 'w', encoding='utf8') as f:
    for u in uniones: f.write('\t'.join(u) + '\n')
print(len(uniones))
