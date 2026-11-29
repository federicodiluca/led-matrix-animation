#!/usr/bin/env python3
"""Sequenze lunghe in pochi fotogrammi: i momenti fermi durano tanto ma costano un solo fotogramma."""
import os, sys, random
from PIL import Image
import vled, bled, cled, gifw
from vled import Frame, tw, vword, burst, rope, RAINBOW, W, H

def write(path, frames, delays):
    assert len(frames) <= 48, (path, len(frames))
    for k in range(len(frames)):
        assert frames[k].p != frames[(k + 1) % len(frames)].p, (path, k)
    imgs = [f.img().transpose(Image.ROTATE_270) for f in frames]
    cols, idx = [], {}
    for im in imgs:
        for c in set(im.getdata()):
            if c not in idx: idx[c] = len(cols); cols.append(c)
    gifw.write_gif(path, [[idx[c] for c in im.getdata()] for im in imgs], cols, imgs[0].size, delays)
    g = Image.open(path); assert g.n_frames == len(frames)
    print("%-34s %2d fotogrammi  %5.1f s" % (os.path.basename(path), len(frames), sum(delays) / 1000))

def prova_tempi():
    fr, d = [], []
    f = Frame(); vword(f, "1", 'R', True); fr.append(f); d.append(3000)          # fermo 3 s
    for k in range(10):                                                          # 10 veloci = 1 s
        f = Frame(); [f.px(x, k * 6 + j, 'w') for x in range(W) for j in range(3)]; fr.append(f); d.append(100)
    f = Frame(); vword(f, "2", 'G', True); fr.append(f); d.append(3000)
    for k in range(10):
        f = Frame(); [f.px(x, 60 - k * 6 + j, 'C') for x in range(W) for j in range(3)]; fr.append(f); d.append(100)
    return fr, d

def word_hold(word, colors, big, hold_ms, step_ms=150):
    """lettere che compaiono una per fotogramma, poi l'ultima resta ferma a lungo"""
    fr, d = [], []
    for k in range(1, len(word)):
        f = Frame(); vword(f, word, colors, big, shown=k); fr.append(f); d.append(step_ms)
    f = Frame(); vword(f, word, colors, big); fr.append(f); d.append(hold_ms)
    return fr, d

def seq_babbo_natale_2027():
    fr, d = [], []
    # Babbo grande sale (salita a passi di 6 px)
    i = 0
    for y in range(H, -1, -6):
        f = Frame(); tw(f, i, seed=401)
        a = i % 2 == 0
        bled.babbo(f, 0, y, left='su' if a else 'giu', right='giu' if a else 'su')
        fr.append(f); d.append(120); i += 1
    for k in range(4):   # saluta in cima
        f = Frame(); tw(f, i, seed=401)
        bled.babbo(f, 0, 0, left='su', right='saluto' if k % 2 else 'su'); fr.append(f); d.append(250); i += 1
    # BUON NATALE: due parole tenute ferme
    a, b = word_hold("BUON", ['R', 'w', 'R', 'w'], True, 1500)
    fr += a; d += b
    a, b = word_hold("NATALE", ['R', 'G', 'R', 'G', 'R', 'G'], False, 2500)
    fr += a; d += b
    # fuochi (pochi fotogrammi, scoppi sovrapposti)
    fw = [(8, 14, 'R', 0), (4, 40, 'C', 2), (11, 26, 'Y', 4), (6, 52, 'P', 6), (10, 8, 'G', 8)]
    for t in range(0, 20, 2):
        f = Frame()
        for (cx, cy, c, t0) in fw:
            burst(f, cx, cy, c, t - t0, T=12, n=12)
        fr.append(f); d.append(120)
    a, b = word_hold("2027", ['Y', 'w', 'C', 'w'], True, 3000)
    fr += a; d += b
    return fr, d

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    write(os.path.join(out, "PROVA_TEMPI.gif"), *prova_tempi())
    write(os.path.join(out, "L01_babbo_natale_fuochi_2027_lunga.gif"), *seq_babbo_natale_2027())
