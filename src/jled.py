#!/usr/bin/env python3
"""Serie G: figure semplici, a tutta rete, pensate per leggersi da lontano.
Uso: python3 jled.py CARTELLA_USCITA"""
import colorsys
import math
import os
import random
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


# ------------------------------------------------------------------ G04 pioggia di luce
def g04():
    fr, n = [], 48
    conf = [(1, 0, 3, (60, 140, 255)), (4, 9, 3, GOLD), (7, 4, 3, (60, 140, 255)), (10, 13, 3, GOLD), (13, 6, 3, (60, 140, 255))]
    for i in range(n):
        f = Frame()
        for (x, ph, laps, col) in conf:
            per = n // laps
            t = ((i + ph) % per) / float(per)
            head = -2 + t * 64
            for q in range(26):
                y = (int(head) - q) % 64
                k = (1 - q / 26.0) ** 1.6
                c = mix(BLACK, WHITE if q < 3 else mix(col, WHITE, max(0, .5 - q * .06)), k)
                rect(f, x, y, x + 1, y, c)
        fr.append(f)
    return fr, 70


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


# ------------------------------------------------------------------ G06 fiamma
def g06():
    n = 40
    heat = [[0.0] * W for _ in range(H + 2)]
    fr = []

    def col(h):
        st = [(0, BLACK), (.14, (70, 0, 0)), (.34, (225, 20, 0)), (.58, (255, 100, 0)), (.8, (255, 190, 20)), (1.0, (255, 245, 180))]
        for (a, c1), (b, c2) in zip(st, st[1:]):
            if h <= b:
                return mix(c1, c2, (h - a) / (b - a))
        return st[-1][1]
    for cyc in range(4):
        for i in range(n):
            rng = random.Random(6000 + i)
            for step in range(3):
                for x in range(W):
                    e = 1 - (abs(x + .5 - 8) / 8.0) ** 3
                    heat[H + 1][x] = heat[H][x] = min(1.0, e * rng.uniform(.75, 1.25))
                new = [row[:] for row in heat]
                for y in range(H):
                    for x in range(W):
                        s = rng.choice([-1, 0, 0, 1])
                        a = heat[y + 1][min(W - 1, max(0, x + s))]
                        b = heat[y + 2][x] if y + 2 < H + 2 else a
                        edge = (abs(x + .5 - 8) / 8.0) ** 2 * .022
                        new[y][x] = max(0.0, (a * .62 + b * .38) - rng.uniform(.002, .028) - edge)
                heat = new
            if cyc == 3:
                f = Frame()
                for y in range(H):
                    for x in range(W):
                        h = heat[y][x]
                        if h > .05:
                            f.px(x, y, col(min(1, round(h * 24) / 24.0)))
                fr.append(f)
    return fr, 80


# ------------------------------------------------------------------ G07 lampada lava
def g07():
    fr, n = [], 48
    balls = [(5.5, 14, 5.4, 1, 0.0, 26), (10.5, 46, 4.8, 1, 2.1, 24), (8, 30, 4.4, 2, 4.0, 20), (4.5, 40, 3.8, 1, 3.6, 27), (11.5, 24, 3.9, 1, 5.2, 27)]
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        pos = [(bx + 1.8 * math.sin(a * k + ph * 1.7), 32 + A * math.sin(a * k + ph), r) for (bx, by, r, k, ph, A) in balls]
        for y in range(H):
            for x in range(W):
                v = 0.0
                for (cx, cy, r) in pos:
                    v += r * r / ((x + .5 - cx) ** 2 + ((y + .5 - cy) * .82) ** 2 + .6)
                v += 5.0 / ((63.5 - y) ** 2 * .5 + 1.6) + 3.4 / ((y + .5) ** 2 * .5 + 1.6)
                t = y / 63.0
                c1 = mix(ROSA, (255, 60, 0), min(1, t * 1.5)) if t < .66 else mix((255, 60, 0), GOLD, (t - .66) * 3)
                if v > 1.35:
                    f.px(x, y, c1)
                elif v > 1.0:
                    f.px(x, y, mix(c1, BLACK, .5))
                else:
                    f.px(x, y, (22, 0, 48))
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ G08 onde arcobaleno
def g08():
    fr, n = [], 40
    for i in range(n):
        f = Frame()
        p = i / float(n)
        for y in range(H):
            for x in range(W):
                w = y / 48.0 + .10 * math.sin(x * .42 + 2 * math.pi * p) - p
                h = (math.floor((w % 1) * 12) / 12.0)
                b = .5 + .5 * math.sin(2 * math.pi * (y / 16.0 + .10 * math.sin(x * .42 + 2 * math.pi * p) - 3 * p))
                v = [.12, .55, 1.0][min(2, int(b * 3))]
                r, g, bl = colorsys.hsv_to_rgb(h, 1, v)
                f.px(x, y, (int(r * 255), int(g * 235), int(bl * 255)))
        fr.append(f)
    return fr, 90


CUORI = [
    ["..###..###..", ".##########.", "############", "############", "############", ".##########.", "..########..", "...######...", "....####....", ".....##....."],
    ["..####..####..", ".######.#####.".replace(".#####.", "######."), "##############", "##############", "##############", "##############", ".############.", "..##########..",
     "...########...", "....######....", ".....####.....", "......##......"],
    ["..#####..#####..", ".#######.######.".replace(".######.", "#######."), "################", "################", "################", "################", "################",
     ".##############.", "..############..", "...##########...", "....########....", ".....######.....", "......####......", ".......##......."],
]


# ------------------------------------------------------------------ G09 tre cuori che battono
def g09():
    fr, n = [], 32
    cols = [RED, ROSA, RED]
    for i in range(n):
        f = Frame()
        for k in range(3):
            t = (i - (2 - k) * 2) % 16
            sz = [0, 1, 2, 2, 1, 1, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0][t]
            c = mix(BLACK, cols[k], [.55, .8, 1][sz] - (.06 if t % 2 else 0))
            rows = CUORI[sz]
            x0, y0 = 8 - len(rows[0]) // 2, 11 + k * 21 - len(rows) // 2
            paint(f, rows, x0, y0, {'#': c})
            if sz:
                rect(f, x0 + 2, y0 + 2, x0 + 3, y0 + 3, mix(c, WHITE, .7))
        fr.append(f)
    return fr, 85


# ------------------------------------------------------------------ G10 occhioni che cambiano espressione
def g10():
    fr = []
    seqs = ([('dx', 'riso')] * 7 + [('sx', 'riso')] * 7 + [('chiusi', 'riso')] * 2 + [('su', 'oh')] * 7 + [('chiusi', 'riso')] * 2 +
            [('occhiolino', 'riso')] * 6 + [('chiusi', 'riso')] * 1 + [('cuori', 'riso')] * 12 + [('chiusi', 'riso')] * 2)
    for i, (oc, bo) in enumerate(seqs):
        f = Frame()
        tw(f, i, n=5, seed=1010)
        for y in range(0, 64):
            for x in range(W):
                if f.p[y][x] != BLACK:
                    f.p[y][x] = (0, 40, 90)
        up = 2 if oc == 'su' else (1 if oc == 'cuori' and (i // 2) % 2 else 0)
        for s, cx in ((0, 3.5), (1, 12.5)):
            chiuso = oc == 'chiusi' or (oc == 'occhiolino' and s == 1)
            if oc == 'cuori':
                j = (i // 2) % 2
                paint(f, [".##.##.", ".##.##.", "#######", "#######", "#######", "#######", ".#####.", ".#####.", "..###..", "..###..", "...#..."] if j else
                      [".......", ".##.##.", "#######", "#######", "#######", ".#####.", ".#####.", "..###..", "...#..."], int(cx - 3.5), 17, {'#': RED})
            elif chiuso:
                rect(f, int(cx - 3), 24, int(cx + 2.9), 26, BIANCO)
                f.px(int(cx - 3), 23, BIANCO); f.px(int(cx + 2.9), 23, BIANCO)
            else:
                disc(f, cx, 23, 3.55, 9, lambda x, y, dx, dy: BIANCO)
                px = {'dx': 1.0, 'sx': -1.0, 'su': 0, 'occhiolino': 0}[oc]
                py = {'su': -4}.get(oc, 1)
                disc(f, cx + px, 23 + py, 2.05, 4.6, lambda x, y, dx, dy: BLACK)
            rect(f, int(cx - 3), 9 - up, int(cx + 2.9), 10 - up, ARANCIO)   # sopracciglia
        if bo == 'riso':
            for x in range(1, 15):
                d = ((x + .5 - 8) / 7.0) ** 2
                y1 = int(51 - 8 * d)
                y0 = 42 if oc in ('cuori', 'occhiolino') else y1 - 2
                rect(f, x, min(y0, y1), x, y1, RED)
            if oc in ('cuori', 'occhiolino'):
                rect(f, 2, 42, 13, 43, WHITE)
        else:
            disc(f, 8, 47, 4.2, 6, lambda x, y, dx, dy: (120, 0, 0) if dx * dx + dy * dy < .45 else RED)
        for q in range(4):                                                 # filo di luci che corre
            f.px((i + q * 4) % 16, 63, [RED, GOLD, GREEN, AZZ][q])
            f.px((i + q * 4) % 16, 0, [RED, GOLD, GREEN, AZZ][q])
        fr.append(f)
    return fr, 120


# ------------------------------------------------------------------ G11 la luna che dorme
def g11():
    fr, n = [], 40
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        tw(f, i, n=9, seed=1011, region=(0, 0, W, 34))
        for q in range(2):                                                 # Z che salgono e crescono
            t = ((i + q * n // 2) % n) / float(n)
            y = int(22 - t * 26)
            c = mix(CYAN, BLACK, max(0, (t - .8) * 4))
            z = ["ZZZZ", "..Z.", ".Z..", "ZZZZ"] if t < .33 else ["ZZZZZZ", "ZZZZZZ", "...ZZ.", "..ZZ..", ".ZZ...", "ZZZZZZ", "ZZZZZZ"]
            paint(f, z, (7 if t < .33 else 5) + int(round(2 * math.sin(t * 7 + q))), y, {'Z': c})
        o = int(round(1.0 * math.sin(a * 2)))
        disc(f, 8, 43 + o, 7.95, 7.95 + .3 * math.sin(a * 2), lambda x, y, dx, dy: (255, 200, 40) if dx + dy < .85 else (225, 145, 10))
        for x0 in (2, 9):                                                  # occhi chiusi
            rect(f, x0, 43 + o, x0 + 4, 43 + o, MARR2); rect(f, x0 + 1, 44 + o, x0 + 3, 44 + o, MARR2)
        rect(f, 1, 46 + o, 2, 47 + o, (255, 110, 40)); rect(f, 13, 46 + o, 14, 47 + o, (255, 110, 40))
        k = 1 if math.sin(a * 2) > 0 else 0
        rect(f, 7, 47 + o, 8, 47 + o + k, (150, 40, 0))
        rect(f, 1, 36 + o, 14, 38 + o, BIANCO)                             # berretto
        for r in range(9):
            rect(f, 2 + r // 2, 35 - r + o, 13 - r // 3, 35 - r + o, RED)
        rect(f, 9, 26 + o, 13, 28 + o, RED); rect(f, 12, 28 + o, 14, 31 + o, RED)
        disc(f, 13.6, 33 + o + k, 2.4, 2.4, lambda x, y, dx, dy: BIANCO)
        d = int(round(1.2 * math.sin(a)))                                  # nuvola
        for (cx, cy, r) in [(2, 55, 3.6), (8, 54, 4.2), (14, 55, 3.8)]:
            disc(f, cx + d, cy + 1, r, r, lambda x, y, dx, dy: (95, 125, 190))
        rect(f, 0, 56, 15, 63, (95, 125, 190)); rect(f, 0, 61, 15, 63, (55, 75, 135))
        fr.append(f)
    return fr, 120


# ------------------------------------------------------------------ G12 farfalla sui fiori
def g12():
    fr, n = [], 48
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        rect(f, 0, 60, 15, 63, (0, 130, 30))
        for (cx, cy, c, ph) in [(4, 51, RED, 0), (12, 46, GOLD, 2)]:       # fiori grandi
            sw = .8 * math.sin(a * 2 + ph)
            for y in range(int(cy), 61):
                f.px(int(cx + sw * (60 - y) / 14.0), y, GREEN)
            for q in range(5):
                an = q * 2 * math.pi / 5 + sw * .2 - math.pi / 2
                disc(f, cx + sw + 2.4 * math.cos(an), cy + 2.4 * math.sin(an), 1.7, 1.7, lambda x, y, dx, dy: c)
            disc(f, cx + sw, cy, 1.3, 1.3, lambda x, y, dx, dy: WHITE if c != WHITE else GOLD)
        cy = 21 + 11 * math.sin(a) + 1.5 * math.sin(a * 4)
        cx = 8 + 1.2 * math.sin(a * 2)
        fl = [1.0, .72, .38, .72][i % 4]                                   # apertura delle ali
        for y in range(int(cy) - 12, int(cy) + 13):
            for x in range(W):
                u = abs(x + .5 - cx) / fl
                v = y + .5 - cy
                su = ((u - 4.4) / 4.4) ** 2 + ((v + 4.5 + u * .35) / 6.6) ** 2
                giu = ((u - 3.4) / 3.4) ** 2 + ((v - 6) / 5.2) ** 2
                if su <= 1:
                    f.px(x, y, ROSA if su > .45 else GOLD)
                elif giu <= 1:
                    f.px(x, y, VIOLA if giu > .4 else CYAN)
        rect(f, int(cx) - 1, int(cy) - 7, int(cx), int(cy) + 8, (110, 60, 20))
        for s in (-1, 1):
            f.px(int(cx - .5 + s * 1.6), int(cy) - 8, (190, 120, 50)); f.px(int(cx - .5 + s * 2.6), int(cy) - 10, (190, 120, 50)); f.px(int(cx - .5 + s * 2.1), int(cy) - 9, (190, 120, 50))
        fr.append(f)
    return fr, 90


SCENES = [
    ("G01_babbo_a_tutta_rete", g01),
    ("G02_renna_a_tutta_rete", g02),
    ("G03_albero_si_riempie_di_colore", g03),
    ("G04_pioggia_di_luce", g04),
    ("G05_bastoncino_a_tutta_rete", g05),
    ("G06_fiamma", g06),
    ("G07_lampada_lava", g07),
    ("G08_onde_arcobaleno", g08),
    ("G09_tre_cuori_che_battono", g09),
    ("G10_occhioni", g10),
    ("G11_luna_che_dorme", g11),
    ("G12_farfalla", g12),
]

if __name__ == '__main__':
    import kombo
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, fn in SCENES:
        fr, ms = fn()
        kombo.write(os.path.join(sys.argv[1], name + ".gif"), fr, [ms] * len(fr))
