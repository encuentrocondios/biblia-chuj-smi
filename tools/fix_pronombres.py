#!/usr/bin/env python3
"""Pronombres libres en una palabra (ALMG, Gramática normativa): ha hin -> ha'in, ha hach -> ha'ach,
ha honh -> ha'onh, ha hex -> ha'ex, también con clíticos (ha honhxo -> ha'onhxo).
Uso: fix_pronombres.py CHSM.xml
"""
import re, sys
AGUA = "tzeyuk' ha' hex"
PRON = re.compile(r"(?<![\w'])([Hh]a)'? h((?:in|ach|onh|ex)(?:(?:xo|nhej|to|ton|okab|taxon|ochi)[\w']*)?)(?![\w'])")
p = sys.argv[1]
t = open(p, encoding='utf-8', newline='').read()
partes = [PRON.subn(r"\1'\2", x) for x in t.split(AGUA)]
open(p, 'w', encoding='utf-8', newline='').write(AGUA.join(x for x, _ in partes))
print(sum(n for _, n in partes), 'usos')
