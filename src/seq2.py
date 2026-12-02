#!/usr/bin/env python3
"""L02: sequenza di Natale lunga e bilanciata (48 fotogrammi max, i momenti fermi durano di piu')."""
import os
import sys
import kombo
import seq
from kombo import sc, sub, dim


def parte(key, n=5, hold=1500, step=150):
    fr = sc(key)
    peak = max(range(8, len(fr)), key=lambda k: fr[k].lit())
    f = sub(fr, n, 0, peak) + [fr[peak]]
    return f, [step] * n + [hold]


def l02():
    fr, d = [], []
    for k, key in enumerate(["babbo_saluta", "albero_costr", "campana_regali", "pupazzo", "rudolph"]):
        f, dd = parte(key)
        if k:
            fr.append(dim(f[0], 0.4)); d.append(90)
        fr += f; d += dd
    fr.append(dim(fr[-1], 0.4)); d.append(90)
    a, b = seq.word_hold("BUON", ['R', 'w', 'R', 'w'], True, 1500)
    fr += a; d += b
    a, b = seq.word_hold("NATALE", ['R', 'G', 'R', 'G', 'R', 'G'], False, 2500)
    fr += a; d += b
    fr.append(dim(fr[-1], 0.4)); d.append(90)
    return fr, d


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    kombo.write(os.path.join(out, "L02_natale_lunga.gif"), *l02())
