#!/usr/bin/env python3
"""Serie G, seconda parte (G13-G18): personaggi a tutta rete e forme che si riempiono di colore.
Uso: python3 lled.py CARTELLA_USCITA"""
import math
import sys
import os
from vled import W, H, Frame, tw
from dled import rect, paint, mix, BLACK, RED, GREEN, GOLD, WHITE, SKIN
from eled import disc
from jled import BIANCO, MARR, MARR2, CUOIO

NEVE, NEVE2 = (150, 170, 210), (95, 115, 165)
VIOLA, AZZ, ARANCIO = (130, 0, 235), (0, 80, 255), (255, 90, 0)
BLUP = (0, 45, 160)
ARG = (150, 155, 180)


def occhi(f, i, y, x0=3, x1=10, h=5, w=3, chiuso=(110, 40, 20), fondo=None, per=16, ph=11):
    for x in (x0, x1):
        if i % per in (ph, ph + 1):
            rect(f, x, y + h // 2, x + w - 1, y + h // 2, chiuso)
        else:
            if fondo:
                rect(f, x - 1, y - 1, x + w, y + h, fondo)
            rect(f, x, y, x + w - 1, y + h - 1, BLACK); f.px(x, y, WHITE)


# G13 pupazzo di neve
def g13():
    fr, n = [], 32
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        hop = [0, 1, 2, 1, 0, 0, 0, 0][i % 8]
        for y in range(38, 64):                                            # corpo
            hw = 8 if 43 < y else 8 - (43 - y) * .5
            for x in range(W):
                if abs(x + .5 - 8) <= hw:
                    f.px(x, y, NEVE if x < 13 else NEVE2)
        for y in (46, 53, 60):
            rect(f, 5, y, 7, y + 2, AZZ)
        disc(f, 8, 25, 8.2, 12, lambda x, y, dx, dy: NEVE if dx + dy * .3 < .72 else NEVE2)
        occhi(f, i, 19, chiuso=(40, 50, 90))
        for r, (x0, x1) in enumerate([(7, 10), (7, 13), (7, 15), (7, 12), (7, 9)]):
            rect(f, x0, 24 + r, x1, 24 + r, ARANCIO)
        for (x, y) in [(2, 29), (4, 31), (7, 32), (10, 31)]:
            rect(f, x, y, x + 1, y + 1, (40, 50, 90))
        rect(f, 0, 35, 15, 39, RED)                                        # sciarpa
        for x in range(0, 16, 4):
            rect(f, x, 35, x + 1, 39, GREEN)
        sw = int(round(1.4 * math.sin(a * 2)))
        for r in range(13):
            s = int(round(sw * r / 12.0))
            rect(f, 10 + s, 40 + r, 13 + s, 40 + r, GREEN if (r // 3) % 2 else RED)
        o = 1 - hop                                                        # cilindro che saltella
        rect(f, 3, 1 + o, 12, 12 + o, (120, 0, 200)); rect(f, 3, 9 + o, 12, 11 + o, GOLD); rect(f, 0, 13 + o, 15, 15 + o, (120, 0, 200))
        f.px((i * 2) % 16, 63, WHITE)
        fr.append(f)
    return fr, 110


# G14 pinguino
def g14():
    fr, n = [], 32
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        dx = [0, 1, 0, -1][(i // 4) % 4]
        for y in range(12, 60):
            hw = 7.0 if y < 34 else 8
            for x in range(W):
                if abs(x + .5 - 8 - (dx if y < 34 else 0)) <= hw:
                    f.px(x, y, BLUP)
        for s in (0, 1):                                                   # faccia bianca
            disc(f, 8 + dx + (-3.4 if s == 0 else 3.4), 23, 3.7, 6.2, lambda x, y, u, v: BIANCO)
        rect(f, 5 + dx, 24, 10 + dx, 30, BIANCO)
        occhi(f, i, 20, 3 + dx, 10 + dx, 5, chiuso=BLUP)
        op = 1 if i % 16 in (2, 3, 6, 7) else 0
        rect(f, 5 + dx, 26, 10 + dx, 28, ARANCIO); rect(f, 6 + dx, 29 + op, 9 + dx, 30 + op, (220, 60, 0))
        disc(f, 8, 47, 5.4, 11.5, lambda x, y, u, v: BIANCO)
        fl = [0, 1, 2, 1][(i // 2) % 4]                                    # ali
        for r in range(15):
            rect(f, 0, 36 + r - fl, 1, 36 + r - fl, (0, 80, 230)); rect(f, 14, 36 + r - fl, 15, 36 + r - fl, (0, 80, 230))
        rect(f, 1 + (1 if dx > 0 else 0), 60, 6, 63, ARANCIO); rect(f, 9, 60, 14 - (1 if dx < 0 else 0), 63, ARANCIO)
        for y in range(3, 13):                                             # cappello
            hw = 1.5 + (y - 3) * .62
            for x in range(W):
                if abs(x + .5 - 8 - dx) <= hw:
                    f.px(x, y, RED)
        disc(f, 8 + dx * 2, 2.4, 2.5, 2.5, lambda x, y, u, v: WHITE)
        rect(f, 0, 12, 15, 15, WHITE)
        f.px((i * 3) % 16, 15, (170, 190, 230))
        fr.append(f)
    return fr, 110


# G15 folletto
def g15():
    fr, n = [], 32
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        for r in range(18):                                                # cappello a punta che si piega
            hw = 1 + r * .42
            sh = 2.6 * math.sin(a * 2) * ((17 - r) / 17.0) ** 2
            for x in range(W):
                if abs(x + .5 - 8 - sh) <= hw:
                    f.px(x, 3 + r, GREEN)
        disc(f, 8 + 2.6 * math.sin(a * 2), 2.6, 2.3, 2.3, lambda x, y, u, v: GOLD)
        rect(f, 1, 19, 14, 22, RED)
        rect(f, 3, 23, 12, 40, SKIN); rect(f, 4, 41, 11, 42, SKIN)
        e = 1 if i % 8 < 3 else 0                                          # orecchie
        for s in (0, 1):
            for r, w in enumerate([1, 2, 3, 3, 2]):
                for q in range(w):
                    x = 2 - q
                    f.px(x if s == 0 else 15 - x, 25 + r - (e if q else 0), SKIN)
        for x in (4, 9):
            if (x == 9 and i % 32 in range(18, 25)) or i % 16 in (6, 7):
                rect(f, x, 28, x + 2, 29, (110, 40, 20))
            else:
                rect(f, x, 25, x + 2, 30, BLACK); f.px(x, 25, WHITE)
        rect(f, 7, 31, 8, 33, (255, 50, 30))
        rect(f, 3, 32, 4, 34, (255, 60, 60)); rect(f, 11, 32, 12, 34, (255, 60, 60))
        rect(f, 5, 36, 10, 36, (130, 0, 0)); rect(f, 6, 37, 9, 38, (130, 0, 0))
        rect(f, 0, 46, 15, 63, GREEN)
        for x in range(W):                                                 # colletto a punte
            h = [1, 3, 5, 3][x % 4]
            rect(f, x, 43, x, 44 + h, RED)
        rect(f, 0, 57, 15, 60, MARR); rect(f, 5, 56, 10, 61, GOLD); rect(f, 7, 58, 8, 59, MARR if i % 8 else WHITE)
        rect(f, 7, 52, 8, 53, GOLD)
        f.px((i * 2) % 16, 63, (120, 255, 140))
        fr.append(f)
    return fr, 110


# G16 befana
def g16():
    fr, n = [], 32
    for i in range(n):
        f = Frame()
        ride = i % 16 < 8
        o = 1 if ride and i % 4 < 2 else 0
        for y in range(48, 64):                                            # scialle
            rect(f, 0, y, 15, y, ARANCIO if (y // 4) % 2 else (200, 45, 0))
        disc(f, 8, 14 + o, 8.2, 14, lambda x, y, u, v: VIOLA)              # fazzoletto
        rect(f, 0, 14 + o, 15, 40 + o, VIOLA)
        for (x, y) in [(3, 5), (8, 2), (12, 6), (6, 8), (0, 17), (14, 20), (0, 30), (14, 33)]:
            rect(f, x, y + o, x + 1, y + 1 + o, GOLD)
        for y in range(13, 43):                                            # viso
            hw = 6 if y < 36 else 6 - (y - 35) * .55
            for x in range(W):
                if abs(x + .5 - 8) <= hw:
                    f.px(x, y + o, SKIN)
        rect(f, 2, 12 + o, 13, 14 + o, ARG); rect(f, 2, 15 + o, 2, 24 + o, ARG); rect(f, 13, 15 + o, 13, 24 + o, ARG)
        for x in (3, 10):
            if ride:
                rect(f, x, 20 + o, x + 2, 21 + o, (110, 40, 20))
            else:
                rect(f, x, 18 + o, x + 2, 23 + o, WHITE); rect(f, x + (1 if i % 32 < 16 else 0), 19 + o, x + 1 + (1 if i % 32 < 16 else 0), 22 + o, BLACK)
        rect(f, 3, 16 + o, 5, 16 + o, ARG); rect(f, 10, 16 + o, 12, 16 + o, ARG)
        for r, (x0, x1) in enumerate([(7, 8), (7, 8), (6, 8), (6, 9), (6, 9), (6, 10), (6, 10), (7, 10), (8, 10)]):   # nasone
            rect(f, x0, 21 + r + o, x1, 21 + r + o, (240, 70, 25))
        rect(f, 9, 25 + o, 9, 25 + o, (90, 15, 0))
        if ride:
            rect(f, 4, 32 + o, 11, 36 + o, (120, 0, 0)); rect(f, 6, 32 + o, 7, 34 + o, WHITE)
        else:
            rect(f, 4, 33 + o, 11, 34 + o, (120, 0, 0)); rect(f, 6, 34 + o, 7, 35 + o, WHITE)
        rect(f, 3, 42 + o, 12, 47, VIOLA); rect(f, 6, 43 + o, 9, 46 + o, GOLD)
        for r in range(6):
            rect(f, 1 + r // 3, 47 + r, 4 + r // 3, 47 + r, VIOLA); rect(f, 11 - r // 3, 47 + r, 14 - r // 3, 47 + r, VIOLA)
        f.px((i * 2) % 16, 63, GOLD)
        fr.append(f)
    return fr, 120


COLS = [RED, GOLD, GREEN, (0, 120, 255)]


# G17 tre palline che si riempiono
def g17():
    fr = []
    P = 12
    for i in range(48):
        f = Frame()
        for b, cy in enumerate((11, 32.5, 54)):
            j = (i - (2 - b) * 3) % 48
            k, t = j // P, j % P
            cur, prev = COLS[(k + b) % 4], COLS[(k + b - 1) % 4]
            lev = cy + 8 - min(1.0, (t + 1) / 8.0) * 17

            def fn(x, y, u, v):
                s = lev + 1.2 * math.sin(x * .9 + i * 1.2)
                if abs(y - s) < .8:
                    return WHITE
                c = cur if y >= s else mix(prev, BLACK, .5)
                return mix(c, BLACK, .4) if u + v > .95 else c
            disc(f, 8, cy, 7.7, 7.7, fn)
            rect(f, 4, int(cy) - 4, 5, int(cy) - 3, WHITE)
            rect(f, 6, int(cy - 10), 9, int(cy - 8), GOLD if t < 9 or t % 2 else WHITE)
        fr.append(f)
    return fr, 110


# G18 campana d'oro: suona e la luce sale e scende
def g18():
    fr = []
    seq = [0, 1, 2, 1, 0, -1, -2, -1]
    for i in range(32):
        f = Frame()
        tw(f, i, n=6, seed=1118)
        cur, prev = GOLD, GOLD
        s = seq[i % 8]
        t = i / 32.0
        lev = 57 - min(1.0, max(0.0, 1.25 * math.sin(math.pi * t))) * 38
        disc(f, 8 - s * 1.4, 57, 3.0, 3.4, lambda x, y, u, v: ARANCIO)     # batacchio
        for y in range(21, 56):
            q = (y - 21) / 34.0
            hw = 2.8 + 3.0 * min(1, q * 3.2) ** .5 + .5 * q + (max(0, q - .7) / .3) ** 1.5 * 1.7
            sh = s * .45 * q
            for x in range(W):
                if abs(x + .5 - 8 - sh) <= hw:
                    su = lev + 1.4 * math.sin(x * .8 + i * 1.1)
                    c = cur if y >= su else mix(prev, BLACK, .62)
                    if abs(y - su) < 1:
                        c = WHITE
                    if 47 <= y <= 48:
                        c = mix(c, WHITE, .55)
                    f.px(x, y, c)
        b = i % 4 < 2                                                      # fiocco
        paint(f, ["RRR........RRR", "RRRRR....RRRRR", "RRRRRRRRRRRRRR", "RRRRRRRRRRRRRR", "RRRRRRRRRRRRRR", "RRRRR....RRRRR", "RRR........RRR"] if b else
              ["..............", "RRRR......RRRR", "RRRRRRRRRRRRRR", "RRRRRRRRRRRRRR", "RRRRRRRRRRRRRR", "RRRR......RRRR", ".............."], 1, 8)
        rect(f, 6, 9, 9, 14, (255, 90, 80)); rect(f, 3, 15, 5, 20, RED); rect(f, 10, 15, 12, 20, RED)
        fr.append(f)
    return fr, 110


SCENES = [("G13_pupazzo_a_tutta_rete", g13), ("G14_pinguino_a_tutta_rete", g14), ("G15_folletto_a_tutta_rete", g15),
          ("G16_befana_a_tutta_rete", g16), ("G17_tre_palline_si_riempiono", g17), ("G18_campana_d_oro", g18)]

if __name__ == '__main__':
    import kombo
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, fn in SCENES:
        fr, ms = fn()
        kombo.write(os.path.join(sys.argv[1], name + ".gif"), fr, [ms] * len(fr))
