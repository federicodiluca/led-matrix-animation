#!/usr/bin/env python3
"""Serie G: figure semplici, a tutta rete, pensate per leggersi da lontano.
Uso: python3 jled.py CARTELLA_USCITA"""
import math
import os
import sys
from vled import W, H, Frame, tw
from dled import rect, paint, mix, BLACK, RED, GREEN, GOLD, WHITE, SKIN
from eled import disc
from fled import _tiers, stella

BIANCO = (205, 210, 225)
MARR, MARR2, CUOIO = (150, 62, 8), (85, 32, 3), (235, 150, 70)
VIOLA, ROSA, CYAN, AZZ, ARANCIO = (130, 0, 235), (255, 0, 140), (0, 210, 255), (0, 80, 255), (255, 90, 0)


# ------------------------------------------------------------------ G01 tutta la rete e' Babbo Natale
def g01():
    fr, n = [], 32
    for i in range(n):
        f = Frame()
        ho = (i % 16) in (0, 1, 2, 5, 6, 7)
        o = 1 if ho else 0
        rect(f, 0, 36, 15, 63, RED)                                        # giacca
        for y in range(5 + o, 19 + o):                                     # cappello
            hw = 2.0 + (y - 5 - o) * 0.47
            for x in range(W):
                if abs(x + .5 - 8) <= hw:
                    f.px(x, y, RED)
        sx = [0, 1, 1, 0, 0, -1, -1, 0][(i // 2) % 8]
        disc(f, 8 + sx, 3 + o, 3.1, 3.1, lambda x, y, dx, dy: BIANCO)
        rect(f, 0, 18 + o, 15, 22 + o, BIANCO)
        rect(f, 1, 23 + o, 14, 34 + o, SKIN)
        for x in (3, 10):                                                  # occhi
            if i % 16 in (11, 12):
                rect(f, x, 27 + o, x + 2, 27 + o, (110, 40, 20))
            else:
                rect(f, x, 24 + o, x + 2, 28 + o, BLACK); f.px(x, 24 + o, WHITE)
        for y in range(33 + o, 53 + o):                                    # barba
            t = (y - 33 - o) / 20.0
            hw = 8 if t < .35 else 8 - ((t - .35) / .65) ** 1.7 * 6.5
            for x in range(W):
                if abs(x + .5 - 8) <= hw:
                    f.px(x, y, BIANCO)
        disc(f, 8, 31 + o, 2.6, 2.6, lambda x, y, dx, dy: (255, 40, 25))
        rect(f, 6, 37 + o, 9, 37 + o + (3 if ho else 1), (130, 0, 0))
        rect(f, 0, 56, 15, 60, (55, 28, 10)); rect(f, 5, 55, 10, 61, GOLD)
        rect(f, 7, 57, 8, 59, (55, 28, 10) if i % 8 else WHITE)
        f.px((i * 2) % 16, 63, (255, 90, 80))
        fr.append(f)
    return fr, 120


# ------------------------------------------------------------------ G02 tutta la rete e' una renna
def g02():
    fr, n = [], 32
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        o = 1 if i % 8 < 4 else 0
        for s in (0, 1):                                                   # corna spesse
            m = (lambda x: x) if s == 0 else (lambda x: 15 - x)
            for (x0, y0, x1, y1) in [(4, 8, 5, 18), (1, 8, 4, 9), (1, 2, 2, 9), (4, 1, 5, 8)]:
                for y in range(y0, y1 + 1):
                    for x in range(x0, x1 + 1):
                        f.px(m(x), y + o, (255, 170, 60))
        ear = 1 if i % 16 in (4, 5, 6) else 0
        for s in (0, 1):
            for r in range(4):
                for x in range(0, 4 - r // 2):
                    xx = x if s == 0 else 15 - x
                    f.px(xx, 20 + r + o + ear, MARR)
        for y in range(17 + o, 62 + o):                                    # muso
            t = (y - 17 - o) / 44.0
            hw = 5.6 + 1.6 * math.sin(math.pi * min(1, t * 1.05)) if t < .55 else 7.2
            if t > .85:
                hw = 7.2 - (t - .85) * 18
            for x in range(W):
                if abs(x + .5 - 8) <= hw:
                    f.px(x, y, MARR if t < .5 else CUOIO)
        for x in (2, 9):                                                   # occhioni
            if i % 16 in (10, 11):
                rect(f, x + 0, 30 + o, x + 4, 31 + o, MARR2)
            else:
                rect(f, x, 26 + o, x + 4, 33 + o, WHITE)
                p = 1 + (1 if math.sin(a) > 0 else 0)
                rect(f, x + p, 28 + o, x + p + 2, 33 + o, BLACK)
        k = 0.5 + 0.5 * math.sin(a * 4)                                    # naso che si accende
        r = 4.6 + 0.9 * k
        disc(f, 8, 46 + o, r, r, lambda x, y, dx, dy: mix((150, 0, 0), RED, k) if dx + dy > -.75 else mix(RED, WHITE, .55 * k))
        rect(f, 5, 56 + o, 10, 56 + o, MARR2); f.px(4, 55 + o, MARR2); f.px(11, 55 + o, MARR2)
        rect(f, 0, 62, 15, 63, GREEN)
        f.px((i * 3) % 16, 63, GOLD)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ G03 l'albero si riempie di colore
def g03():
    fr = []
    cols = [GREEN, RED, GOLD, (0, 120, 255)]
    P = 12
    for i in range(48):
        f = Frame()
        k, t = i // P, i % P
        cur, prev = cols[k], cols[k - 1]
        lev = 55 - min(1.0, (t + 1) / 9.0) * 50
        for y in range(44):
            hw = _tiers(y)
            yy = 9 + y
            for x in range(W):
                if abs(x + .5 - 8) <= hw:
                    surf = lev + 1.6 * math.sin(x * .8 + i * 1.1)
                    c = cur if yy >= surf else mix(prev, BLACK, .45)
                    if abs(yy - surf) < 1:
                        c = WHITE
                    f.px(x, yy, c)
        rect(f, 6, 53, 9, 59, MARR); rect(f, 1, 60, 14, 63, BIANCO); rect(f, 0, 62, 15, 63, BIANCO)
        full = t >= 9
        paint(f, ["...YY...", "...YY...", "YYYYYYYY", ".YYYYYY.", "..YYYY..", ".YY..YY.", ".Y....Y."], 4, 2,
              {'Y': (WHITE if t % 2 else GOLD) if full else (170, 105, 0)})
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ G05 bastoncino di zucchero a tutta rete
def g05():
    fr, n = [], 32
    for i in range(n):
        f = Frame()
        for y in range(H):
            for x in range(W):
                u = (x + .5 - 8) / 8.0
                q = (x * .75 + y - i) % 16
                c = RED if q < 6 else (BIANCO if q < 8 else (GREEN if q < 14 else BIANCO))
                sh = math.sqrt(max(0.0, 1 - u * u)) ** .8                  # tondo: piu' scuro ai lati
                c = mix(BLACK, c, .18 + .82 * sh)
                if x == 5:
                    c = mix(c, WHITE, .35)
                f.px(x, y, c)
        fr.append(f)
    return fr, 80


SCENES = [
    ("G01_babbo_a_tutta_rete", g01),
    ("G02_renna_a_tutta_rete", g02),
    ("G03_albero_si_riempie_di_colore", g03),
    ("G05_bastoncino_a_tutta_rete", g05),
]

if __name__ == '__main__':
    import kombo
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, fn in SCENES:
        fr, ms = fn()
        kombo.write(os.path.join(sys.argv[1], name + ".gif"), fr, [ms] * len(fr))
