#!/usr/bin/env python3
"""Serie D (dicembre): figure nuove, alte e larghe 16 pixel, sempre in movimento.
Uso: python3 dled.py CARTELLA_USCITA"""
import math
import os
import random
import sys
import nled
from vled import W, H, Frame, PAL, tw

GOLD, GOLD2 = (255, 190, 0), (190, 115, 0)
SKIN, SKIN2 = (255, 130, 80), (220, 80, 50)
WHITE, SNOW, GREY = (255, 255, 255), (215, 225, 240), (110, 115, 135)
RED, RED2 = (255, 0, 0), (150, 0, 0)
GREEN, GREEN2 = (0, 200, 40), (0, 110, 25)
BLUE, BLUE2 = (0, 80, 255), (0, 35, 130)
BROWN, BROWN2 = (180, 75, 10), (100, 40, 5)
BOOT = (70, 60, 95)
CREAM = (245, 225, 180)
BLACK = (0, 0, 0)

EXT = {'R': RED, 'r': RED2, 'G': GREEN, 'g': GREEN2, 'B': BLUE, 'b': BLUE2, 'Y': GOLD, 'y': GOLD2, 'S': SKIN,
       's': SKIN2, 'W': WHITE, 'w': SNOW, 'N': BROWN, 'n': BROWN2, 'K': BLACK, 'O': (255, 90, 0), 'C': (0, 210, 255),
       'k': BOOT, 'M': CREAM, 'P': (255, 0, 140), 'q': GREY}


def mix(a, b, t):
    return tuple(int(a[k] + (b[k] - a[k]) * t) for k in range(3))


def rect(f, x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            f.px(x, y, c)


def paint(f, rows, x, y, sub=None, flip=False):
    for j, row in enumerate(rows):
        r = row[::-1] if flip else row
        for i, ch in enumerate(r):
            if ch != '.':
                c = (sub or {}).get(ch) or EXT[ch]
                f.px(x + i, y + j, c)


def snowfall(f, i, n, seed, period, c=SNOW, region=(0, 63), free=True):
    """neve che cade e si richiude dopo 'period' fotogrammi"""
    rng = random.Random(seed)
    y0, y1 = region
    h = y1 - y0 + 1
    for _ in range(n):
        x, y, v = rng.randrange(W), rng.randrange(h), rng.choice([1, 1, 2])
        yy = y0 + int(y + i * v * h / float(period)) % h
        xx = (x + int(round(math.sin((i / float(period) + rng.random()) * 2 * math.pi)))) % W
        if not free or f.p[yy][xx] == BLACK:
            f.px(xx, yy, c)


# ------------------------------------------------------------------ D01 schiaccianoci che marcia
def d01():
    fr = []
    for i in range(32):
        f = Frame()
        tw(f, i, n=8, seed=701, region=(0, 0, W, 50))
        step = (i // 4) % 2
        bob = 1 if i % 4 == 0 else 0
        mouth = (i // 2) % 4 in (1, 2)
        o = bob
        # pennacchio, colbacco, visiera
        rect(f, 7, 0 + o, 8, 3 + o, RED); f.px(6, 1 + o + i % 2, RED); f.px(9, 2 + o - i % 2, RED)
        rect(f, 4, 4 + o, 11, 13 + o, BLUE); rect(f, 3, 5 + o, 3, 12 + o, BLUE2); rect(f, 12, 5 + o, 12, 12 + o, BLUE2)
        rect(f, 6, 7 + o, 9, 10 + o, GOLD); rect(f, 7, 8 + o, 8, 9 + o, RED)
        rect(f, 2, 13 + o, 13, 14 + o, GOLD)
        # viso
        rect(f, 4, 15 + o, 11, 24 + o, SKIN)
        rect(f, 2, 15 + o, 3, 23 + o, WHITE); rect(f, 12, 15 + o, 13, 23 + o, WHITE)
        for x in (5, 9):
            rect(f, x, 16 + o, x + 1, 17 + o, WHITE)
        f.px(6 if step else 5, 17 + o, BLACK); f.px(10 if step else 9, 17 + o, BLACK)
        f.px(6 if step else 5, 16 + o, BLACK); f.px(10 if step else 9, 16 + o, BLACK)
        rect(f, 7, 18 + o, 8, 19 + o, SKIN2)
        f.px(4, 19 + o, RED); f.px(11, 19 + o, RED)
        rect(f, 4, 20 + o, 11, 20 + o, BROWN); f.px(3, 19 + o, BROWN); f.px(12, 19 + o, BROWN)
        d = 2 if mouth else 0                                     # la mandibola scende
        rect(f, 5, 21 + o, 10, 21 + o, WHITE)
        if d:
            rect(f, 5, 22 + o, 10, 23 + o, (90, 0, 0)); rect(f, 5, 24 + o, 10, 24 + o, WHITE)
        # giacca
        rect(f, 3, 26 + o, 12, 43 + o, RED)
        for y in (29, 33, 37):
            rect(f, 5, y + o, 10, y + o, GOLD); rect(f, 7, y - 1 + o, 8, y + 1 + o, GOLD)
        rect(f, 3, 40 + o, 12, 41 + o, WHITE); rect(f, 7, 40 + o, 8, 41 + o, GOLD)
        rect(f, 5, 22 + d + o, 10, 25 + d + o, WHITE) if not d else rect(f, 5, 25 + o, 10, 27 + o, WHITE)
        rect(f, 6, 26 + d + o, 9, 27 + d + o, WHITE)              # barba
        # braccia: una sale, l'altra scende
        for side in (0, 1):
            up = (side == step)
            xa, xb = (0, 2) if side == 0 else (13, 15)
            y0 = 27 + o
            rect(f, xa, y0, xb, y0 + 1, GOLD)
            le = 7 if up else 12
            xi, xo = (1, 2) if side == 0 else (13, 14)
            rect(f, xi, y0 + 2, xo, y0 + le, RED)
            rect(f, xi, y0 + le + 1, xo, y0 + le + 2, WHITE)
        # gambe in marcia
        for side in (0, 1):
            up = 3 if side != step else 0
            x0 = 4 if side == 0 else 9
            rect(f, x0, 44 + o, x0 + 2, 53 - up, SNOW)
            rect(f, x0, 54 - up, x0 + 2, 60 - up, BOOT)
            rect(f, x0 - (side == 0), 59 - up, x0 + 2 + (side == 1), 60 - up, BOOT)
            rect(f, x0, 54 - up, x0 + 2, 54 - up, GOLD)
        rect(f, 1, 61, 14, 61, GREEN); rect(f, 0, 62, 15, 63, GREEN2)
        fr.append(f)
    return fr, 120


# ------------------------------------------------------------------ D02 cupola di vetro con albero e neve
def _tree(f, cx, top, h, wmax, i, lights=True, seed=5):
    rng = random.Random(seed)
    pts = []
    for r in range(h):
        seg = r % 9
        w = 1 + (r / float(h)) * wmax * 0.62 + seg * wmax * 0.055
        for x in range(W):
            if abs(x + .5 - cx) <= w / 2.0 + 0.2:
                f.px(x, top + r, GREEN if (x + r) % 5 else GREEN2)
                pts.append((x, top + r))
    if lights:
        cols = [RED, GOLD, (0, 210, 255), (255, 0, 140), WHITE]
        for k in range(len(pts) // 9):
            x, y = pts[rng.randrange(len(pts))]
            if (i // 3 + k) % 3:
                f.px(x, y, cols[k % 5])


def d02():
    fr, n = [], 36
    rng = random.Random(77)
    fl = [(rng.uniform(0, 6.283), rng.uniform(1.5, 6.2), rng.uniform(12, 46), rng.choice([1, 1, 2])) for _ in range(34)]
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        _tree(f, 8.0, 17, 29, 12, i)
        paint(f, ["..YY..", "YYYYYY", ".YYYY.", ".Y..Y."], 5, 13, {'Y': GOLD if i % 6 < 3 else (255, 240, 150)})
        rect(f, 7, 46, 8, 48, BROWN)
        for x in range(1, 15):                                     # neve sul fondo
            rect(f, x, 49 - (1 if 3 < x < 12 else 0) - (1 if x in (2, 3, 12, 13) and i % 12 < 6 else 0), x, 50, WHITE)
        for (p, r, y, v) in fl:                                    # vortice
            x = 8 + r * math.cos(p + a * v)
            yy = y + 3 * math.sin(p * 2 + a)
            if math.sin(p + a * v) > -0.35 and 1 <= x < 15:
                f.px(int(x), int(yy), WHITE)
        glass = (70, 130, 170)
        for y in range(4, 51):                                     # vetro
            dy = 12 - y
            hw = 7.6 if y >= 12 else math.sqrt(max(0, 1 - (dy / 8.6) ** 2)) * 7.6
            xl, xr = int(8 - hw), int(7.99 + hw)
            f.px(xl, y, glass); f.px(xr, y, glass)
            if y < 12:
                hw2 = 7.6 if y >= 11 else math.sqrt(max(0, 1 - ((dy - 1) / 8.6) ** 2)) * 7.6
                for x in range(int(8 - hw2), xl):
                    f.px(x, y, glass)
                for x in range(xr + 1, int(7.99 + hw2) + 1):
                    f.px(x, y, glass)
        rect(f, 6, 3, 9, 3, glass); rect(f, 7, 1, 8, 2, GOLD)
        g = 14 + int(30 * i / float(n))                            # riflesso che scende
        rect(f, 0, g, 0, g + 5, WHITE); rect(f, 15, 58 - g, 15, 61 - g, WHITE)
        rect(f, 0, 51, 15, 52, GOLD); rect(f, 1, 53, 14, 58, RED); rect(f, 0, 59, 15, 61, RED2); rect(f, 0, 62, 15, 62, GOLD2)
        for k in range(4):
            c = GOLD if (k + i // 3) % 2 else (255, 240, 170)
            rect(f, 2 + k * 3 + (k > 1), 55, 3 + k * 3 + (k > 1), 56, c)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ D03 lanterna sotto la neve
def d03():
    fr, n = [], 32
    for i in range(n):
        rng = random.Random(8100 + i)
        f = Frame()
        glow = 0.75 + 0.25 * rng.random()
        for y in range(20, 49):                                    # luce calda dentro
            for x in range(3, 13):
                d = math.hypot((x + .5 - 8) * 1.3, y - 31)
                k = max(0.0, 1 - d / 21.0) * glow
                f.px(x, y, (int(120 * k), int(42 * k), 0))
        rect(f, 6, 38, 9, 48, CREAM); rect(f, 6, 38, 6, 48, (190, 160, 110)); f.px(8, 39, WHITE); f.px(8, 40, WHITE)
        nled.flame(f, 8.0, 36, 10 + rng.choice([0, 1, 1, 2]), rng.choice([-1, 0, 0, 1]) * .8, rng, wmax=2.6)
        f.px(7, 37, (70, 60, 60)); f.px(8, 37, (70, 60, 60))
        for (x, y) in [(6, 2), (7, 1), (8, 1), (9, 2), (5, 3), (10, 3), (5, 4), (10, 4), (5, 5), (10, 5), (6, 6), (9, 6)]:
            f.px(x, y, GOLD)                                       # maniglia
        rect(f, 6, 7, 9, 8, RED)
        for k in range(8):                                         # tetto con la neve
            w = 2 + k
            rect(f, 8 - w if w < 8 else 0, 9 + k, min(15, 7 + w), 9 + k, RED if k < 6 else GOLD)
        for (x, y) in [(6, 8), (7, 8), (8, 8), (9, 8), (5, 9), (6, 9), (9, 9), (10, 9), (4, 10), (5, 10), (10, 10), (11, 10),
                       (3, 11), (4, 11), (11, 11), (12, 11), (2, 12), (13, 12), (3, 12), (12, 12), (2, 13), (13, 13), (1, 14), (14, 14)]:
            f.px(x, y, WHITE)
        for y in range(17, 51):                                    # telaio
            f.px(1, y, RED); f.px(2, y, RED2); f.px(13, y, RED2); f.px(14, y, RED)
        rect(f, 1, 17, 14, 19, RED); rect(f, 2, 18, 13, 18, GOLD)
        rect(f, 0, 49, 15, 50, GOLD); rect(f, 1, 51, 14, 53, RED); rect(f, 0, 54, 15, 55, RED2)
        paint(f, ["GG....GG", "GGGRRGGG", ".GGRRGG.", "..G..G.."], 4, 51)
        snowfall(f, i, 16, 83, n)
        for x in range(W):                                         # cumulo di neve
            t = 57 + [2, 2, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 2, 2][x]
            rect(f, x, t, x, 63, SNOW); f.px(x, t, WHITE)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ D04 torre di pinguini
PING = [
    "....HHHHHH....",
    "...HHHHHHHH...",
    "..WWWWWWWWWW..",
    "..BBBBBBBBBB..",
    ".BBWWBBBBWWBB.",
    ".BWEEWBBWEEWB.",
    ".BWEEWOOWEEWB.",
    ".BBWWOOOOWWBB.",
    ".BBBBBOOBBBBB.",
    ".TTTTTTTTTTTT.",
    ".BBTTWWWWWWBB.",
    "BBBTTWWWWWWBBB",
    "BBBWWWWWWWWBBB",
    "BBBWWWWWWWWBBB",
    ".BBWWWWWWWWBB.",
    ".BBBWWWWWWBBB.",
    "..OOOO..OOOO..",
]


def d04():
    fr, n = [], 32
    hats = [(RED, GREEN), (GREEN, RED), ((255, 0, 140), GOLD)]
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        for lev in range(3):
            hat, sc = hats[lev]
            amp = [0, 1.0, 1.5][lev]
            dx = int(round(amp * math.sin(a * 2 - lev * 0.5)))
            y = 44 - lev * 17
            y -= (1 if lev == 2 and i % 8 in (2, 3) else 0)
            blink = (i + lev * 7) % 16 in (0, 1)
            look = -1 if math.sin(a) > 0 else 1
            sub = {'H': hat, 'T': sc, 'B': (0, 60, 190), 'E': BLACK if not blink else (0, 60, 190), 'W': WHITE}
            paint(f, PING, 1 + dx, y, sub)
            if (i // 2 + lev) % 4 == 0 and lev != 1:               # ali che battono
                for yy in (9, 10):
                    f.px(dx, y + yy, (0, 60, 190)); f.px(15 + dx, y + yy, (0, 60, 190))
        dx = int(round(1.5 * math.sin(a * 2 - 1.0)))
        f.px(7 + dx, 8 - (1 if i % 8 in (2, 3) else 0), WHITE); rect(f, 7 + dx, 7, 8 + dx, 8, WHITE)
        snowfall(f, i, 14, 84, n)
        rect(f, 0, 61, 15, 63, SNOW); rect(f, 0, 61, 15, 61, WHITE)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ D05 il regalo si apre: salta fuori l'orsetto
BEAR = [
    ".NNN......NNN.",
    "NNMNN....NNMNN",
    "NNMNNNNNNNNMNN",
    ".NNNNNNNNNNNN.",
    ".NNNNNNNNNNNN.",
    ".NNKKNNNNKKNN.",
    ".NNKKNNNNKKNN.",
    ".NNNNMMMMNNNN.",
    ".NNNMMKKMMNNN.",
    ".NNNMMKKMMNNN.",
    "..NNMMMMMMNN..",
    "...NNMMMMNN...",
    "...RRRRRRRR...",
    "..NNRRNNRRNN..",
    "..NNNMMMMNNN..",
    "..NNMMMMMMNN..",
    "..NNMMMMMMNN..",
    "..NNMMMMMMNN..",
    "..NNMMMMMMNN..",
    "..NNNMMMMNNN..",
]


def _box(f, y0, dx=0):
    rect(f, 1 + dx, y0, 14 + dx, 63, (0, 70, 230)); rect(f, 1 + dx, y0, 1 + dx, 63, BLUE2); rect(f, 14 + dx, y0, 14 + dx, 63, BLUE2)
    rect(f, 7 + dx, y0, 8 + dx, 63, GOLD)
    for (x, y) in [(3, 3), (11, 3), (4, 8), (12, 8), (3, 13), (11, 13)]:
        f.px(x + dx, y0 + y, WHITE)


def _lid(f, y, dx=0):
    rect(f, 0 + dx, y, 15 + dx, y + 3, (60, 130, 255)); rect(f, 7 + dx, y, 8 + dx, y + 3, GOLD)
    paint(f, [".YYY..YYY.", "YY.YYYY.YY", "Y...YY...Y", ".YYYYYYYY."], 3 + dx, y - 4)


def d05():
    fr = []
    n = 46
    top = 46
    cols = [RED, GOLD, GREEN, (0, 210, 255), (255, 0, 140), WHITE]
    rng0 = random.Random(9)
    conf = [(rng0.randrange(W), rng0.uniform(0, 40), rng0.choice([1, 1.5, 2]), rng0.choice(cols)) for _ in range(26)]
    for i in range(n):
        f = Frame()
        tw(f, i, n=8, seed=705, region=(0, 0, W, 34))
        if i < 10:                                                 # il pacco trema
            dx = [0, 1, 0, -1][i % 4] if i > 2 else 0
            _box(f, top, dx); _lid(f, top - 4 - (1 if i % 4 == 1 and i > 2 else 0), dx)
        else:
            t = i - 10
            out = min(1.0, t / 5.0) if i < 38 else max(0.0, 1 - (i - 38) / 5.0)
            hop = [0, 1, 2, 1][t % 4] if 5 <= t < 28 else 0
            by = int(round(46 - out * 20)) - hop
            if t < 8:                                              # raggi di luce
                for k in range(-3, 4):
                    for r in range(4, 26 - abs(k) * 3, 2):
                        x = 8 + k * r * 0.28
                        f.px(int(x), top - r, (255, 210, 80) if (r // 2 + t) % 2 else (150, 90, 0))
            if 2 <= t < 30:
                for (x, y, v, c) in conf:
                    yy = (y + (t - 2) * v) if t < 40 else 99
                    if yy < top - 1:
                        f.px(int(x), int(yy), c)
            if out > 0:
                paint(f, BEAR, 1, by)
                wave = (t // 2) % 2
                for sx in (0, 1):                                  # braccia che salutano
                    u = 2 * (wave if sx == 0 else 1 - wave)
                    xa = 1 if sx == 0 else 13
                    xo = 0 if sx == 0 else 14
                    rect(f, xa, by + 13 - u // 2, xa + 1, by + 15, BROWN)
                    rect(f, xo, by + 10 - u, xo + 1, by + 14 - u // 2, BROWN)
                    rect(f, xo, by + 9 - u, xo + 1, by + 9 - u, CREAM)
            rect(f, 0, top, 0, 63, BLACK); rect(f, 15, top, 15, 63, BLACK)
            _box(f, top)
            if t < 5:
                _lid(f, max(4, top - 4 - t * 11))
            elif i >= 40:
                _lid(f, min(top - 4, 8 + (i - 40) * 8))
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ D06 folletto che balla
def d06():
    fr, n = [], 32
    for i in range(n):
        f = Frame()
        tw(f, i, n=8, seed=706, region=(0, 0, W, 60))
        ph = i % 8
        jump = [0, 1, 3, 4, 3, 1, 0, 0][ph]
        side = (i // 8) % 2
        o = 3 - jump
        sg = 1 if side else -1
        # cappello lungo con sonaglio
        rows = [(7, 8)] * 2 + [(6, 9)] * 3 + [(5, 10)] * 3 + [(4, 11)] * 3
        for r, (a, b) in enumerate(rows):
            lean = int(round((1 - r / 10.0) ** 2 * 3 * sg * (1 if ph < 5 else -0.4)))
            rect(f, a + lean, 2 + r + o, b + lean, 2 + r + o, GREEN)
            if r == 0:
                rect(f, 7 + lean, o, 8 + lean, 1 + o, GOLD)
        rect(f, 3, 13 + o, 12, 14 + o, RED)
        # viso con orecchie a punta
        rect(f, 4, 15 + o, 11, 22 + o, SKIN)
        for (x, y) in [(3, 17), (2, 16), (3, 18), (1, 15), (2, 17), (12, 17), (13, 16), (12, 18), (14, 15), (13, 17)]:
            f.px(x, y + o, SKIN)
        blink = i % 16 in (12, 13)
        for x in (5, 9):
            rect(f, x, 17 + o, x + 1, 18 + o, SKIN2 if blink else BLACK)
            if not blink:
                f.px(x, 17 + o, WHITE)
        f.px(4, 20 + o, RED); f.px(11, 20 + o, RED); rect(f, 7, 19 + o, 8, 19 + o, SKIN2)
        rect(f, 6, 21 + o, 9, 21 + o, RED2)
        f.px(5, 20 + o, RED2); f.px(10, 20 + o, RED2)
        # colletto a punte, giacca, cintura
        rect(f, 4, 23 + o, 11, 23 + o, RED)
        for x in (3, 5, 7, 8, 10, 12):
            f.px(x, 24 + o, RED)
        rect(f, 4, 24 + o, 11, 36 + o, GREEN)
        for x in (4, 6, 9, 11):
            f.px(x, 24 + o, RED)
        rect(f, 7, 26 + o, 8, 26 + o, GOLD); rect(f, 7, 29 + o, 8, 29 + o, GOLD)
        rect(f, 4, 32 + o, 11, 33 + o, BROWN2); rect(f, 7, 32 + o, 8, 33 + o, GOLD)
        for x in range(3, 13):
            f.px(x, 37 + o, GREEN if x % 3 else RED)
        # braccia: una su e una giu', si alternano
        for s in (0, 1):
            up = (s == side)
            x0 = 2 if s == 0 else 12
            xo = 0 if s == 0 else 14
            if up and jump:
                rect(f, x0, 24 + o, x0 + 1, 26 + o, GREEN); rect(f, xo, 19 + o, xo + 1, 25 + o, GREEN)
                rect(f, xo, 17 + o, xo + 1, 18 + o, SKIN)
            else:
                rect(f, x0, 24 + o, x0 + 1, 31 + o, GREEN); rect(f, x0 - (s == 0), 32 + o, x0 + 1 - (s == 0) + (s == 1) - 0, 33 + o, SKIN)
        # gambe a righe: una calcia di lato
        for s in (0, 1):
            kick = (s != side) and jump >= 1
            x0 = 5 if s == 0 else 9
            L = 17 if not kick else 12
            for r in range(L):
                y = 38 + o + r
                dx = 0
                if kick:
                    dx = int(round(r * 0.28)) * (-1 if s == 0 else 1)
                c = RED if (r // 2) % 2 == 0 else WHITE
                rect(f, x0 + dx, y, x0 + 1 + dx, y, c)
            y = 38 + o + L
            dx = (int(round(L * 0.28)) * (-1 if s == 0 else 1)) if kick else 0
            d = -1 if s == 0 else 1
            xa = x0 + dx + (0 if s == 0 else 1)
            for (ax, ay) in [(0, 0), (d, 0), (2 * d, 0), (-d, 0), (0, 1), (d, 1), (2 * d, 1), (-d, 1), (3 * d, 0), (3 * d, -1)]:
                f.px(xa + ax, y + ay, GREEN)
            f.px(xa + 3 * d, y - 2, GOLD)
        rect(f, 0, 61, 15, 63, SNOW); rect(f, 0, 61, 15, 61, WHITE)
        for x in range(4 + jump // 2, 12 - jump // 2):
            f.px(x, 61, (150, 165, 200))                           # ombra
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ D07 campanile nella notte
def d07():
    fr, n = [], 40
    seq = [0, 1, 2, 2, 1, 0, -1, -2, -2, -1]
    stone, stone2 = (170, 105, 60), (110, 62, 35)
    for i in range(n):
        f = Frame()
        s = seq[i % 10]
        paint(f, ["..Y..", ".YYY.", "YYYYY", ".YYY.", ".Y.Y."], 5, 0, {'Y': GOLD if i % 8 < 4 else (255, 245, 170)})
        f.px(7, 5, GOLD2)
        for k in range(11):                                        # tetto a punta con la neve
            hw = 0.8 + k * 0.62
            for x in range(W):
                d = abs(x + .5 - 7.5)
                if d <= hw:
                    f.px(x, 6 + k, WHITE if d > hw - 1.2 and k > 1 else RED)
        rect(f, 0, 17, 14, 18, WHITE)
        rect(f, 1, 19, 13, 60, stone); rect(f, 1, 19, 1, 60, stone2); rect(f, 13, 19, 13, 60, stone2)
        # cella campanaria: arco illuminato con la campana che dondola
        for y in range(20, 34):
            hw = 5.0 if y > 22 else [2.6, 3.9, 4.6][y - 20]
            for x in range(2, 13):
                if abs(x + .5 - 7.5) <= hw:
                    f.px(x, y, (45, 16, 0))
        for r, w in enumerate([2, 4, 5, 5, 6, 6, 7, 8]):
            for x in range(3, 12):
                sh = s * (0.35 + r * 0.12)
                if abs(x + .5 - 7.5 - sh) <= w / 2.0:
                    f.px(x, 22 + r, GOLD if r != 6 else (255, 235, 130))
        f.px(int(7 - s * 1.0), 30, (255, 90, 0)); f.px(int(7 - s * 1.0), 31, (255, 90, 0))
        rect(f, 0, 34, 14, 34, SNOW); rect(f, 1, 35, 13, 35, stone2)
        # orologio
        for y in range(37, 46):
            for x in range(2, 13):
                d = math.hypot(x + .5 - 7.5, y + .5 - 41.5)
                if d <= 4.6:
                    f.px(x, y, CREAM if d < 3.7 else GOLD2)
        rect(f, 7, 39, 7, 41, BLACK)
        hx, hy = [(0, -2), (1, -1), (2, 0), (1, 1), (0, 2), (-1, 1), (-2, 0), (-1, -1)][(i // 5) % 8]
        f.px(7 + hx, 41 + hy, RED2); f.px(7 + (hx > 1) - (hx < -1), 41 + (hy > 1) - (hy < -1), RED2); f.px(7, 41, BLACK)
        for (x, y, k) in [(4, 48, 0), (9, 48, 1)]:                 # finestrelle
            c = GOLD if (i // 10 + k) % 4 else (150, 80, 0)
            rect(f, x, y, x + 1, y + 3, c)
        rect(f, 5, 54, 9, 60, BROWN2); rect(f, 6, 53, 8, 53, BROWN2); f.px(8, 57, GOLD)
        for y in (37, 47, 52, 57):
            f.px(2, y, stone2); f.px(12, y - 1, stone2)
        if abs(s) == 2:                                            # rintocchi
            x = 15 if s > 0 else 0
            for y in (22, 24, 26, 28, 30):
                f.px(x, y, (0, 210, 255))
        snowfall(f, i, 18, 87, n)
        for x in range(W):
            t = 60 + [0, 0, 1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 1, 0, 0, 0][x]
            rect(f, x, t, x, 63, SNOW); f.px(x, t, WHITE)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ D08 stelle di Natale che sbocciano
def _petal(f, cx, cy, ang, L, wid, c, edge):
    ca, sa = math.cos(ang), math.sin(ang)
    for y in range(int(cy - L - 2), int(cy + L + 3)):
        for x in range(W):
            dx, dy = x + .5 - cx, y + .5 - cy
            u, v = dx * ca + dy * sa, -dx * sa + dy * ca
            if 0 <= u <= L:
                w = wid * math.sin(math.pi * min(1, (u / L) ** 0.8 * 0.94 + 0.06)) ** 0.85
                if abs(v) <= w:
                    f.px(x, y, edge if (v > w - 0.9 and w > 1.2) else c)


def _flower(f, cx, cy, R, rot, i, k):
    if R > 5:
        for q in range(6):                                         # foglie
            _petal(f, cx, cy, rot + (q + .5) * math.pi / 3, R + 0.6, 1.7, GREEN, GREEN2)
    p = 0.5 + 0.5 * math.sin(i * 0.45 + k * 2)
    for q in range(6):
        _petal(f, cx, cy, rot + q * math.pi / 3, R + 0.4, max(0.8, R * 0.32),
               mix((255, 200, 190), WHITE, p) if k == 1 else mix(RED, (255, 45, 30), p), (255, 40, 90) if k == 1 else (120, 0, 0))
    if R > 3:
        g = GOLD if (i // 3 + k) % 2 else ((255, 120, 0) if k == 1 else (255, 240, 150))
        rect(f, int(cx) - 1, int(cy) - 1, int(cx), int(cy), g)
    if R > 6 and (i + k * 5) % 12 < 2:
        f.px(int(cx) + 3, int(cy) - 3, WHITE); f.px(int(cx) - 4, int(cy) + 2, WHITE)


def d08():
    fr, n = [], 46
    pos = [(8, 42, math.pi / 2), (8, 25, math.pi / 2), (8, 8, math.pi / 2)]
    for i in range(n):
        f = Frame()
        tw(f, i, n=8, seed=708, region=(0, 0, W, 50))
        g = min(1.0, i / 14.0) if i < 38 else max(0.0, 1 - (i - 38) / 7.0)
        ytop = int(50 - g * 40)
        for y in range(ytop, 51):
            f.px(7, y, GREEN); f.px(8, y, GREEN2)
        for (y, d) in [(46, -1), (34, 1), (33, -1), (18, -1), (17, 1)]:
            if y > ytop:
                for r in range(1, 7):
                    f.px(7 + d * r, y - r // 2, GREEN); f.px(7 + d * r, y - r // 2 + 1, GREEN2)
        for k, (cx, cy, rot) in enumerate(pos):
            t = i - 4 - k * 5
            o = max(0.0, min(1.0, t / 9.0)) if i < 38 else max(0.0, 1 - (i - 38 + k * 0.6) / 6.0)
            if o > 0.05:
                R = 8.0 * (1 - (1 - o) ** 2) + (0.35 if (i + k * 4) % 10 < 5 and o >= 1 else 0)
                _flower(f, cx, cy, R, rot, i, k)
        rect(f, 1, 50, 14, 52, GOLD); rect(f, 2, 53, 13, 62, GOLD2); rect(f, 3, 63, 12, 63, GOLD2)
        rect(f, 3, 53, 5, 62, GOLD)
        paint(f, ["RRR..RRR", "R.RRRR.R", "RRRRRRRR", "..RRRR..", ".RR..RR.", "RR....RR"], 4, 54)
        fr.append(f)
    return fr, 120


# ------------------------------------------------------------------ D09 quattro palline che girano
def d09():
    fr, n = [], 32
    base = [(RED, (120, 0, 0)), ((255, 180, 0), (140, 75, 0)), (GREEN, (0, 85, 20)), (BLUE, (0, 30, 120))]
    for i in range(n):
        f = Frame()
        for b in range(4):
            cy = 9 + b * 16
            col, dark = base[b]
            rect(f, 7, cy - 9, 8, cy - 8, (150, 150, 165) if b else GOLD2)
            rect(f, 6, cy - 7, 9, cy - 7, GOLD)
            sgn = 1 if b % 2 == 0 else -1
            for y in range(cy - 6, cy + 7):
                for x in range(W):
                    dx, dy = (x + .5 - 8) / 6.9, (y + .5 - cy - .5) / 6.6
                    d2 = dx * dx + dy * dy
                    if d2 > 1:
                        continue
                    lon = math.asin(max(-1, min(1, dx / math.sqrt(max(1e-6, 1 - dy * dy)))))
                    u = (lon / (2 * math.pi) * 8 + sgn * i / float(n) * 4) % 1.0     # 4 giri del motivo
                    v = y - cy
                    c = col
                    if b == 0 and v in (-1, 0, 1):
                        c = WHITE if (abs(u - .5) * 6 < 2.1 - abs(v) * 0.8) else GOLD
                    elif b == 1:
                        z = abs(u - .5) * 10 - 2.5
                        if abs(v - z) < 1.3:
                            c = RED
                    elif b == 2:
                        if abs(v) % 4 == 0 and (u + (0.5 if (v // 4) % 2 else 0)) % 1.0 < 0.42:
                            c = WHITE
                        if v in (-2, 2):
                            c = RED
                    elif b == 3:
                        if u < 0.45:
                            c = WHITE if u < 0.3 else (0, 210, 255)
                    if d2 > 0.72 and dx + dy > 0.1:
                        c = mix(c, dark, 0.7)
                    f.px(x, y, c)
            f.px(4, cy - 3, WHITE); f.px(5, cy - 4, WHITE)
            if (i + b * 8) % n in (0, 1, 2, 3):                    # luccichio
                k = (i + b * 8) % n
                for (ax, ay) in ([(0, 0)] if k in (0, 3) else [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]):
                    f.px(11 + ax, cy - 4 + ay, WHITE)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ D10 angelo che vola
def d10():
    fr, n = [], 32
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        tw(f, i, n=12, seed=710)
        o = 9 + int(round(3 * math.sin(a)))
        wing = math.sin(a * 4)
        # ali grandi
        wc, wc2 = WHITE, (130, 160, 200)
        for s in (0, 1):
            for r in range(17):
                ln = [3, 5, 6, 7, 7, 7, 7, 7, 7, 7, 6, 6, 5, 5, 4, 4, 3][r]
                lift = wing * 3
                for k in range(ln):
                    x = (6 - k) if s == 0 else (9 + k)
                    y = o + 11 + r - int(round(lift * k / 6.0)) - (2 if k > 3 else 0)
                    f.px(x, y, wc2 if (k == ln - 1 or r % 4 == 3) else wc)
        # aureola
        hy = o - 1 + (1 if i % 8 < 4 else 0)
        rect(f, 5, hy - 1, 10, hy - 1, GOLD); f.px(4, hy, GOLD); f.px(11, hy, GOLD); rect(f, 5, hy + 1, 10, hy + 1, GOLD2)
        # capelli e viso
        rect(f, 4, o + 3, 11, o + 12, (255, 170, 0)); rect(f, 5, o + 2, 10, o + 2, (255, 170, 0))
        rect(f, 5, o + 5, 10, o + 11, SKIN); rect(f, 5, o + 5, 6, o + 5, (255, 170, 0))
        blink = i % 16 in (6, 7)
        for x in (6, 9):
            rect(f, x, o + 7, x, o + 8, SKIN2 if blink else BLACK)
        f.px(5, o + 9, RED); f.px(10, o + 9, RED); rect(f, 7, o + 10, 8, o + 10, RED2)
        # veste a campana
        for r in range(28):
            hw = 2.6 + r * 0.17 + (0.5 if r > 23 else 0)
            sway = math.sin(a * 2 - r * 0.12) * (r / 28.0) * 1.2
            for x in range(W):
                d = x + .5 - 8 - sway
                if abs(d) <= hw:
                    c = (0, 90, 255)
                    if int(d + 20) % 3 == 0 and r > 9:
                        c = (0, 45, 160)
                    if r in (25, 26):
                        c = GOLD
                    f.px(x, o + 13 + r, c)
        rect(f, 5, o + 13, 10, o + 13, GOLD)
        # mani con la stella che brilla
        rect(f, 4, o + 17, 5, o + 19, (0, 45, 160)); rect(f, 10, o + 17, 11, o + 19, (0, 45, 160))
        f.px(6, o + 19, SKIN); f.px(9, o + 19, SKIN)
        g = GOLD if i % 6 < 3 else (255, 245, 170)
        paint(f, ["..YY..", "YYYYYY", ".YYYY.", ".Y..Y."], 5, o + 16, {'Y': g})
        # piedini e polvere di stelle
        rect(f, 6, o + 41, 6, o + 42, SKIN); rect(f, 9, o + 41, 9, o + 42, SKIN)
        rng = random.Random(500 + i)
        for _ in range(8):
            y = o + 43 + rng.randrange(12)
            f.px(8 + int(rng.gauss(0, 3)), y, rng.choice([GOLD, GOLD2, (255, 240, 170)]))
        fr.append(f)
    return fr, 110


SCENES = [
    ("D01_schiaccianoci_marcia", d01),
    ("D02_cupola_vetro_albero", d02),
    ("D03_lanterna_nella_neve", d03),
    ("D04_torre_di_pinguini", d04),
    ("D05_regalo_con_orsetto", d05),
    ("D06_folletto_che_balla", d06),
    ("D07_campanile_di_notte", d07),
    ("D08_stelle_di_natale", d08),
    ("D09_palline_che_girano", d09),
    ("D10_angelo_che_vola", d10),
]

if __name__ == '__main__':
    import kombo
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, fn in SCENES:
        fr, ms = fn()
        kombo.write(os.path.join(sys.argv[1], name + ".gif"), fr, [ms] * len(fr))
