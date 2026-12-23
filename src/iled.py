#!/usr/bin/env python3
"""Befana ed Epifania in grande (F01-F09). Uso: python3 iled.py CARTELLA_USCITA"""
import math
import os
import random
import sys
from vled import W, H, Frame, tw
from dled import rect, paint, mix, snowfall, GOLD, GOLD2, SKIN, SKIN2, WHITE, SNOW, RED, RED2, GREEN, GREEN2, BROWN, BROWN2, BLACK, GREY, CREAM
from eled import disc, CYAN, PINK, VIOLET

PALE = (255, 240, 160)
VIOLA, VIOLA2 = (130, 0, 230), (70, 0, 130)
AZZ = (0, 90, 255)
ARG = (175, 180, 200)
ARANCIO = (255, 95, 0)
CARB, CARB2 = (85, 80, 125), (45, 42, 75)
PAGLIA, PAGLIA2 = (255, 190, 40), (185, 105, 5)


# ------------------------------------------------------------------ dolci
def caramella(f, cx, cy, c1, c2, i=0, small=False):
    """incartata: 16x9 (o 12x7)"""
    rx, ry = (5.0, 4.4) if not small else (3.6, 3.4)
    for s in (-1, 1):
        for q in range(3 if not small else 2):
            x = cx + s * (rx + .5 + q) - (0 if s > 0 else 0)
            h = 1.2 + q * 1.3
            for y in range(int(cy - h), int(cy + h + 1)):
                f.px(int(math.floor(x)), y, c2 if (y + q) % 2 else c1)
    disc(f, cx, cy, rx, ry, lambda x, y, dx, dy: (c2 if (x + y + i) % 5 < 2 else c1) if dx + dy < 1.05 else mix(c1, BLACK, .5))
    f.px(int(cx - 2), int(cy - 2), WHITE)


def spirale(f, cx, cy, r, c1, c2, ph):
    def fn(x, y, dx, dy):
        d = math.hypot(dx, dy); a = math.atan2(dy, dx)
        if d > .93:
            return mix(c1, WHITE, .35)
        return c1 if math.sin(a * 2 + d * 6.5 - ph) > 0 else c2
    disc(f, cx, cy, r, r, fn)
    f.px(int(cx - r * .4), int(cy - r * .55), WHITE)


def tondo(f, cx, cy, kind, i=0):
    if kind == 'mandarino':
        disc(f, cx, cy, 3.95, 3.95, lambda x, y, dx, dy: ARANCIO if dx + dy < .9 else (170, 50, 0))
        f.px(int(cx) - 1, int(cy) - 4, GREEN); f.px(int(cx), int(cy) - 4, GREEN); f.px(int(cx) + 1, int(cy) - 3, GREEN)
        f.px(int(cx) - 2, int(cy) - 1, (255, 190, 90))
    elif kind == 'carbone':
        disc(f, cx, cy, 3.95, 3.95, lambda x, y, dx, dy: CARB if (x * 3 + y * 5) % 7 > 1 else CARB2)
        f.px(int(cx) - 2, int(cy) - 2, WHITE)
    elif kind == 'rosa':
        spirale(f, cx, cy, 3.95, PINK, WHITE, 0)
    elif kind == 'menta':
        spirale(f, cx, cy, 3.95, GREEN, WHITE, 1.5)
    elif kind == 'biscotto':
        disc(f, cx, cy, 3.95, 3.95, lambda x, y, dx, dy: (190, 95, 25) if (x * 3 + y * 7) % 8 > 1 else (70, 25, 0))


# ------------------------------------------------------------------ F01 la Befana saluta e ride
def f01():
    fr, n = [], 32
    for i in range(n):
        f = Frame()
        tw(f, i, n=8, seed=901)
        ridere = i % 16 < 10
        o = [0, 2][(i // 2) % 2] if ridere else 1
        occh = ridere and (i // 2) % 2 == 0
        # scopa a destra: sale, scende e perde qualche filo
        b = [0, -1, -2, -3, -3, -2, -1, 0][(i // 2) % 8]
        rect(f, 14, 16 + b, 14, 58 + b, BROWN); rect(f, 15, 16 + b, 15, 58 + b, BROWN2)
        for r in range(14):
            hw = 0.9 + r * 0.17
            for x in range(W):
                if abs(x + .5 - 14.4) <= hw:
                    f.px(x, 17 - r + b, PAGLIA if (x + r + i % 2) % 3 else PAGLIA2)
        rect(f, 13, 17 + b, 15, 18 + b, RED)
        # gonna verde a toppe, grembiule, scarponi
        for y in range(42, 62):
            hw = 4.6 + (y - 42) * 0.12
            for x in range(W):
                if abs(x + .5 - 7) <= hw:
                    f.px(x, y, GREEN if abs(x + .5 - 7) < hw - 1 else GREEN2)
        for (x, y, c, c2) in [(2, 50, ARANCIO, GOLD), (9, 47, PINK, WHITE), (6, 55, GOLD, RED), (11, 55, ARANCIO, GOLD)]:
            for yy in range(4):
                for xx in range(3):
                    f.px(x + xx, y + yy, c if (xx + yy) % 2 else c2)
        rect(f, 1, 61, 5, 63, (120, 55, 15)); rect(f, 8, 61, 12, 63, (120, 55, 15))
        # scialle arancio con la frangia
        for r in range(12):
            rect(f, 1 + r // 3, 33 + r + o // 2, 12 - r // 3, 33 + r + o // 2, ARANCIO if (r // 2) % 2 else (200, 45, 0))
        for x in range(2, 12):
            if x % 2:
                f.px(x, 45 + o // 2, GOLD)
        # testa lunga col mento
        rect(f, 3, 12 + o, 11, 28 + o, SKIN); rect(f, 4, 29 + o, 10, 30 + o, SKIN); rect(f, 5, 31 + o, 9, 32 + o, SKIN)
        for y in range(13, 28):                                            # capelli grigi ai lati
            rect(f, 2, y + o, 3 - (y > 18), y + o, ARG if y % 3 else (120, 125, 150)); rect(f, 11 + (y > 18), y + o, 12, y + o, ARG if y % 3 else (120, 125, 150))
        rect(f, 4, 12 + o, 10, 12 + o, ARG); rect(f, 4, 13 + o, 5, 13 + o, ARG); rect(f, 9, 13 + o, 10, 13 + o, ARG)
        # fazzoletto viola a pois
        for (y, x0, x1) in [(3, 5, 9), (4, 4, 10), (5, 3, 11), (6, 2, 12), (7, 2, 12), (8, 1, 13), (9, 1, 13), (10, 1, 13), (11, 1, 13)]:
            rect(f, x0, y + o, x1, y + o, VIOLA)
        for y in range(12, 32):
            x0 = 1 if y < 28 else y - 27
            f.px(x0, y + o, VIOLA); f.px(14 - x0, y + o, VIOLA); f.px(x0 - 1, y + o, VIOLA2 if y < 28 else VIOLA)
        for (x, y) in [(4, 6), (8, 5), (11, 8), (6, 9), (2, 10), (10, 11), (1, 16), (1, 23), (13, 14), (13, 21)]:
            f.px(x, y + o, GOLD)
        paint(f, ["VV..VV", ".VGGV.", "VV..VV"], 4, 33 + o, {'V': VIOLA, 'G': GOLD})
        # occhi
        for x in (4, 9):
            if occh:                                                       # strizzati dalle risate
                f.px(x, 18 + o, (90, 25, 10)); f.px(x + 1, 17 + o, (90, 25, 10)); f.px(x + (2 if x == 4 else -1), 18 + o, (90, 25, 10))
            else:
                rect(f, x, 16 + o, x + 1, 18 + o, WHITE); f.px(x + (1 if i % 32 < 16 else 0), 17 + o, BLACK); f.px(x + (1 if i % 32 < 16 else 0), 18 + o, BLACK)
            rect(f, x, 14 + o, x + 1, 14 + o, (120, 125, 150))
        # naso lungo e adunco col neo
        for (y, x0, x1) in [(17, 7, 7), (18, 7, 7), (19, 7, 8), (20, 6, 8), (21, 6, 9), (22, 6, 9), (23, 7, 10), (24, 8, 10), (25, 9, 10)]:
            rect(f, x0, y + o, x1, y + o, (240, 85, 35))
        f.px(7, 20 + o, (255, 170, 130)); f.px(9, 21 + o, (110, 20, 0))
        f.px(4, 22 + o, (255, 60, 70)); f.px(4, 23 + o, (255, 60, 70)); f.px(11, 21 + o, (255, 60, 70))
        # bocca
        if occh:
            rect(f, 5, 26 + o, 8, 26 + o, (100, 0, 0)); rect(f, 5, 27 + o, 9, 28 + o, (100, 0, 0)); f.px(6, 26 + o, WHITE); f.px(6, 27 + o, WHITE)
        else:
            rect(f, 5, 27 + o, 9, 27 + o, (100, 0, 0)); f.px(4, 26 + o, (100, 0, 0)); f.px(6, 28 + o, WHITE)
        # braccia: una saluta con una caramella, l'altra tiene la scopa
        u = [0, 2, 4, 2][(i // 2) % 4]
        rect(f, 0, 38 - u, 1, 42, (200, 45, 0)); rect(f, 0, 35 - u, 1, 37 - u, SKIN)
        rect(f, 12, 38, 13, 41, (200, 45, 0)); rect(f, 13, 38 + b, 15, 40 + b, SKIN)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ F02 la Befana passa davanti alla luna
BEF = [
    "......RRR......",
    ".....RRRRR.....",
    "R...RRRWRR.....",
    ".RRRRRgSSS.....",
    "..RRRgSKSSN....",
    "....RgSSSNNN...",
    ".....RSSRS.....",
    "....GGGGG......",
    "MM.GGGGGGG.....",
    "MMMVVGGGGGSS...",
    "MMMVVVVVV.SS...",
    "MMMVVVVVVV.....",
    "PPPPPNNNNNNNNNN",
    "PPPPPVVVV......",
    "PPPP..BBBB.....",
    "PP......BB.....",
    ".......BBB.....",
]
BSUB = {'R': VIOLA, 'W': GOLD, 'g': ARG, 'S': SKIN, 'K': BLACK, 'N': (190, 80, 15), 'G': ARANCIO, 'V': GREEN, 'P': PAGLIA, 'B': (150, 70, 20), 'M': (200, 120, 50)}


def f02():
    fr = []
    tetti = [54, 53, 52, 51, 52, 53, 54, 55, 55, 53, 51, 49, 48, 50, 52, 54]
    for i in range(48):
        f = Frame()
        tw(f, i, n=12, seed=902, region=(0, 0, W, 48))
        disc(f, 8, 13, 7.95, 7.95, lambda x, y, dx, dy: (235, 185, 60) if (x, y) in [(4, 8), (5, 8), (4, 9), (11, 16), (12, 16), (11, 17), (6, 18), (10, 7)] else
             ((255, 225, 120) if dx + dy < .75 else (225, 165, 50)))
        if i < 24:                                                         # passa davanti alla luna
            x0 = -16 + int(i * 33 / 23.0); y0 = 5 + int(round(1.5 * math.sin(i * .5)))
            for j, row in enumerate(BEF):                                  # contorno nero, cosi' si stacca dalla luna
                for k, ch in enumerate(row):
                    if ch != '.':
                        for (ax, ay) in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                            f.px(x0 + k + ax, y0 + j + ay, BLACK)
            paint(f, BEF, x0, y0, BSUB)
            hx, d = x0 - 1, 1
            ty = y0 + 13
        else:                                                              # ripassa piu' in basso, a colori
            j0 = i - 24
            x0 = 17 - int(j0 * 34 / 23.0); y0 = 28 + int(round(1.5 * math.sin(j0 * .5)))
            paint(f, BEF, x0, y0, BSUB, flip=True)
            hx, d = x0 + 15, -1
            ty = y0 + 13
        rng = random.Random(i)
        for q in range(12):                                                # scia di stelline
            x = hx - d * (q + rng.randrange(2)); y = ty + rng.randrange(-2, 3)
            if 0 <= x < W and f.p[max(0, min(63, y))][x] == BLACK:
                f.px(x, y, mix(rng.choice([GOLD, PALE, PINK, CYAN]), BLACK, q / 16.0))
        for x in range(W):                                                 # tetti innevati
            t = tetti[x]
            rect(f, x, t, x, 63, (60, 35, 95)); rect(f, x, t, x, t + 1, SNOW)
        rect(f, 11, 44, 13, 49, (120, 45, 30)); rect(f, 10, 43, 14, 43, WHITE)
        for q in range(3):
            f.px(12 + (q + i // 4) % 2, 42 - (i // 3 + q * 2) % 5, GREY)
        for (x, y, k) in [(2, 57, 0), (6, 58, 1), (11, 56, 2), (13, 60, 3)]:
            c = GOLD if (i // 8 + k) % 4 else (120, 60, 0)
            rect(f, x, y, x + 1, y + 2, c)
        fr.append(f)
    return fr, 90


# ------------------------------------------------------------------ F03 calza a sorpresa: lecca-lecca o carbone?
def _calza(f, x0, y0, c1, c2, w=9, leg=22, foot=7, dx=0.0, cuff=WHITE):
    """calza: gamba larga w, alta leg, piede sporgente a destra"""
    tot = leg + 9
    for r in range(tot):
        y = y0 + 5 + r
        sh = int(round(dx * r / tot))
        a, b = x0, x0 + w - 1
        if r >= leg - 1:
            q = r - leg + 1
            b = x0 + w - 1 + min(foot, 2 + q * 2) - (2 if r == tot - 1 else 0)
            a = x0 + (1 if r >= tot - 2 else 0) + (1 if r == tot - 1 else 0)
        c = c2 if (r // 3) % 3 == 2 else c1
        for x in range(a, b + 1):
            cc = c
            if r >= leg and x > x0 + w + foot - 4 - (1 if r < leg + 2 else 0):
                cc = c2
            if r >= leg + 4 and x < x0 + 4:
                cc = c2
            f.px(x + sh, y, mix(cc, BLACK, .35) if x == a else cc)
    rect(f, x0 - 1, y0, x0 + w, y0 + 4, cuff)
    for x in range(x0 - 1, x0 + w + 1, 2):
        f.px(x, y0 + 5, cuff); f.px(x, y0 + 3, mix(cuff, BLACK, .25))


def f03():
    fr = []
    for i in range(48):
        f = Frame()
        tw(f, i, n=8, seed=903, region=(0, 0, W, 30))
        half, t = i // 24, i % 24
        shake = [0, 1, 0, -1][t % 4] if 1 <= t < 7 else 0
        if t < 7:
            up = 0
        elif t < 20:
            up = [6, 14, 20, 23, 22, 21, 22, 22, 21, 22, 22, 21, 22][t - 7]
        else:
            up = max(0, 22 - (t - 19) * 7)
        cy = 32 - up
        if up > 0:
            if half == 0:
                rect(f, 7, int(cy) + 6, 8, 34, WHITE)
                for y in range(int(cy) + 6, 34):
                    if (y + i) % 4 < 2:
                        rect(f, 7, y, 8, y, (255, 120, 180))
                spirale(f, 8, cy, 7.0, PINK, WHITE, i * .8)
            else:
                disc(f, 8, cy + 1, 7.4, 6.8, lambda x, y, dx, dy: None if (x * 7 + y * 3) % 23 == 0 and dx * dx + dy * dy > .8 else
                     (CARB if (x * 3 + y * 5) % 9 > 2 and dx + dy < .7 else CARB2))
                for (x, y) in [(3, -3), (4, -4), (11, -3)]:
                    f.px(x, cy + y, (170, 165, 215))
                bl = t in (13, 14)
                for x in (3, 9):                                           # occhi imbronciati
                    if bl:
                        rect(f, x, cy + 1, x + 3, cy + 1, WHITE)
                    else:
                        rect(f, x, cy, x + 3, cy + 2, WHITE); rect(f, x + 1 + (t // 3) % 2, cy + 1, x + 1 + (t // 3) % 2, cy + 2, BLACK)
                f.px(3, cy - 2, RED); f.px(4, cy - 2, RED); f.px(5, cy - 1, RED); f.px(6, cy - 1, RED)
                f.px(12, cy - 2, RED); f.px(11, cy - 2, RED); f.px(10, cy - 1, RED); f.px(9, cy - 1, RED)
                rect(f, 6, cy + 5, 9, cy + 5, (255, 90, 60)); f.px(5, cy + 6, (255, 90, 60)); f.px(10, cy + 6, (255, 90, 60))
        if 7 <= t < 13:
            rng = random.Random(half * 7 + 1)
            for _ in range(12):
                a = math.pi * rng.uniform(1.1, 1.9); v = rng.uniform(1.5, 4)
                q = t - 6
                c = rng.choice([GOLD, PINK, CYAN, WHITE]) if half == 0 else rng.choice([CARB, GREY, (120, 115, 170)])
                f.px(int(8 + math.cos(a) * v * q), int(32 + math.sin(a) * v * q + q * q * .3), mix(c, BLACK, q / 9.0))
        rect(f, 0, 33, 15, 63, BLACK)
        _calza(f, 2 + shake, 31, RED, GREEN, w=9, leg=18, foot=5)
        rect(f, 0, 63, 15, 63, (60, 65, 95))
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ F04 lecca-lecca giganti che girano
def f04():
    fr, n = [], 24
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        tw(f, i, n=10, seed=904)
        for (cy, c1, c2, sg, y1) in [(41, GREEN, WHITE, -1, 63), (9, RED, WHITE, 1, 32)]:
            for y in range(int(cy) + 8, y1 + 1):
                c = WHITE if (y + i // 2) % 4 < 2 else (255, 110, 170)
                rect(f, 7, y, 8, y, c)
            spirale(f, 8, cy, 7.95, c1, c2, sg * a * 1)
            w = (i // 3) % 2
            rows = ["YY....YY", "YYY..YYY", "YYYYYYYY", "YYY..YYY", "YY....YY"] if w else ["........", "YYY..YYY", "YYYYYYYY", "YYY..YYY", ".Y....Y."]
            paint(f, rows, 4, int(cy) + 10, {'Y': GOLD if cy < 20 else PINK})
        for (x, y, k) in [(2, 27, 0), (13, 29, 5), (1, 59, 9), (14, 57, 3)]:
            if (i + k) % 12 < 4:
                f.px(x, y, WHITE)
                if (i + k) % 12 in (1, 2):
                    for (ax, ay) in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        f.px(x + ax, y + ay, GOLD)
        fr.append(f)
    return fr, 90


# ------------------------------------------------------------------ F05 pioggia di dolci che riempie la rete
def f05():
    lay = [('c', 8, 58.5, RED, WHITE), ('t', 4, 50, 'mandarino'), ('t', 12, 50, 'rosa'), ('c', 8, 40.5, GREEN, GOLD),
           ('t', 4, 32, 'menta'), ('t', 12, 32, 'biscotto'), ('c', 8, 22.5, PINK, WHITE), ('t', 4, 14, 'carbone'),
           ('t', 12, 14, 'mandarino'), ('c', 8, 4.5, AZZ, GOLD)]
    fr = []
    for i in range(48):
        f = Frame()
        tw(f, i, n=8, seed=905)
        for k, it in enumerate(lay):
            t = i - k * 3
            if t < 0:
                continue
            g = lambda q: -5 + q * 9 + q * q * .8
            y = g(t)
            if y >= it[2]:
                over = t - next(q for q in range(60) if g(q) >= it[2])
                y = it[2] - ([0, 2, 1][over] if over < 3 else 0)
            if 32 <= i < 41 and (i // 1 + k) % 5 == 0:
                y -= 1                                                     # saltellano
            if i >= 41:
                y = it[2] + (i - 40) ** 2 * 1.5
            if it[0] == 'c':
                caramella(f, it[1], y, it[3], it[4], i // 2)
            else:
                tondo(f, it[1], y, it[3])
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ F06 la scopa spazza via le feste
def f06():
    fr = []
    P = 12
    items = ['pallina', 'stella', 'regalo', 'albero']

    def cosa(f, k, cx, cy, i):
        if k == 'pallina':
            disc(f, cx, cy, 3.6, 3.6, lambda x, y, dx, dy: RED if dx + dy < .9 else (130, 0, 0))
            f.px(int(cx), int(cy - 4), GOLD); f.px(int(cx) - 1, int(cy - 4), GOLD); f.px(int(cx - 2), int(cy - 1), WHITE)
        elif k == 'stella':
            paint(f, ["...Y...", "...Y...", "YYYYYYY", ".YYYYY.", "..YYY..", ".YY.YY.", ".Y...Y."], int(cx) - 3, int(cy) - 3, {'Y': GOLD})
        elif k == 'regalo':
            rect(f, int(cx) - 3, int(cy) - 2, int(cx) + 3, int(cy) + 3, AZZ); rect(f, int(cx), int(cy) - 2, int(cx), int(cy) + 3, GOLD)
            rect(f, int(cx) - 3, int(cy), int(cx) + 3, int(cy), GOLD); f.px(int(cx) - 1, int(cy) - 3, GOLD); f.px(int(cx) + 1, int(cy) - 3, GOLD)
        else:
            for r in range(7):
                rect(f, int(cx) - r // 2, int(cy) - 4 + r, int(cx) + r // 2, int(cy) - 4 + r, GREEN if r % 3 else (80, 255, 80))
            rect(f, int(cx), int(cy) + 3, int(cx), int(cy) + 3, BROWN); f.px(int(cx), int(cy) - 5, GOLD)
    for i in range(48):
        f = Frame()
        tw(f, i, n=8, seed=906, region=(0, 0, W, 40))
        k, t = i // P, i % P
        s = 1 if k % 2 == 0 else -1                                        # verso dove spazza
        # posizione della scopa: da -1 (lato opposto) a +1
        pos = [-1, -1, -1, -.95, -.5, .3, .9, 1.0, 1.0, 1.0, 1.0, 1.0][t] * s
        ang = -pos * 0.20
        px, py = 8 + pos * -1.0, 2
        tipx = px + math.sin(-ang) * 0
        bx = 8 + pos * 3.4                                                 # centro delle setole
        # oggetto: cade sul lato verso cui verra' spazzato
        ox = 8 + s * 4.4
        if t < 6:
            oy = min(57, 20 + t * 15) if t < 4 else 57
            if t == 3:
                oy = 56
            cosa(f, items[k], ox + (0 if t < 5 else s), oy, i)
        else:
            q = t - 5
            cosa(f, items[k], ox + s * q * 3.2, 57 - q * 5 + q * q * .5, i)
        # manico
        for y in range(1, 45):
            u = y / 45.0
            x = px + (bx - px) * u
            c = BROWN if y % 7 else (240, 130, 40)
            f.px(int(math.floor(x)) - 1, y, c); f.px(int(math.floor(x)), y, mix(c, BLACK, .35))
        # legatura e setole inclinate, piegate in ritardo
        vel = [0, 0, 0, .3, 1, 1, .7, .3, 0, 0, 0, 0][t] * s
        for r in range(18):
            u = r / 17.0
            cx = bx + pos * u * 1.2 - vel * u * u * 3
            hw = 1.6 + u * 3.6
            for x in range(W):
                d = x + .5 - cx
                if abs(d) <= hw:
                    c = PAGLIA if int(d * 1.0 + 50 + (r // 6)) % 3 else PAGLIA2
                    if r < 3:
                        c = RED
                    elif r == 7:
                        c = RED2
                    f.px(x, 44 + r, c)
        if 4 <= t < 10:                                                    # polvere
            rng = random.Random(k * 31 + t)
            for _ in range(9 - (t - 4)):
                f.px(int(bx + s * (3 + rng.random() * 7)), 61 - rng.randrange(1 + (t - 3) * 2), rng.choice([GREY, SNOW, (150, 140, 170)]))
        rect(f, 0, 62, 15, 63, (75, 40, 95))
        fr.append(f)
    return fr, 90


# ------------------------------------------------------------------ F07 tre calze appese al camino
def f07():
    fr, n = [], 40
    conf = [(1, RED, WHITE, GREEN), (22, GREEN, GOLD, RED), (43, AZZ, WHITE, PINK)]
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        tw(f, i, n=8, seed=907)
        for k, (y0, c1, c2, c3) in enumerate(conf):
            rect(f, 0, y0 - 1, 15, y0 - 1, BROWN)
            pk = max(0, math.sin(a * 2 - k * 2.09))                        # i dolci fanno capolino
            h = int(round(pk * 4))
            yc = y0 + 4 - h
            if h:
                if k == 0:
                    spirale(f, 4, yc, 3.0, PINK, WHITE, i * .6)
                    rect(f, 7, yc - 1, 7, y0 + 4, WHITE); rect(f, 7, yc - 2, 9, yc - 2, RED); f.px(9, yc - 1, RED)
                elif k == 1:
                    disc(f, 4, yc, 3, 3, lambda x, y, dx, dy: ARANCIO); f.px(4, yc - 3, GREEN)
                    disc(f, 7.6, yc + 1, 2.4, 2.4, lambda x, y, dx, dy: GOLD)
                else:
                    disc(f, 4, yc, 3, 3, lambda x, y, dx, dy: CARB if (x + y) % 3 else CARB2)
                    disc(f, 7.6, yc + 1, 2.4, 2.4, lambda x, y, dx, dy: RED)
            sw = 2.0 * math.sin(a * 2 - k * 1.2)
            for r in range(14):                                            # calza che dondola
                y = y0 + 6 + r
                sh = int(round(sw * r / 14.0))
                x0, x1 = 2, 8
                if r >= 7:
                    x1 = min(14, 8 + (r - 6) * 2)
                if r == 13:
                    x0, x1 = 3, 13
                for x in range(x0, x1 + 1):
                    c = c2 if r in (3, 4) else (c3 if (r >= 7 and x > 10) or (r >= 10 and x < 5) else c1)
                    f.px(min(15, max(0, x + sh)), y, c)
            rect(f, 1, y0 + 3, 9, y0 + 5, WHITE); rect(f, 1, y0 + 5, 9, y0 + 5, (185, 190, 215))
            f.px(1, y0, GOLD); f.px(1, y0 + 1, GOLD); f.px(1, y0 + 2, GOLD)
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ F08 i tre Re Magi seguono la stella
def f08():
    fr, n = [], 40
    re = [(SKIN, WHITE, RED, (0, 210, 255)), ((225, 105, 50), (140, 55, 10), GREEN, RED), ((125, 52, 16), (60, 25, 10), VIOLA, GREEN)]
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        tw(f, i, n=6, seed=908, region=(0, 0, W, 10))
        sx = 11 + int(round(1.2 * math.sin(a)))                            # cometa
        for q in range(12):
            for w in (0, 1):
                y = 3 + q // 4 + w - 1
                f.px(sx - 1 - q, y, mix(GOLD if (q + i) % 3 else PALE, BLACK, q / 13.0))
        paint(f, ["..Y..", "YYYYY", ".YYY.", ".Y.Y."] if i % 6 < 3 else [".Y.Y.", ".YYY.", "YYYYY", "..Y.."], sx - 2, 1, {'Y': PALE})
        for k, (sk, ba, ro, ge) in enumerate(re):
            o = 7 + k * 19 + (1 if math.sin(a * 2 - k * 2.09) > .3 else 0)
            # corona
            for x in (3, 4, 7, 8, 11, 12):
                f.px(x, o, GOLD)
            for x in (3, 7, 8, 12):
                f.px(x, o - 0, PALE)
            rect(f, 3, o + 1, 12, o + 3, GOLD); rect(f, 3, o + 3, 12, o + 3, GOLD2)
            c = ge if (i // 5 + k) % 2 else WHITE
            rect(f, 7, o + 1, 8, o + 2, c); f.px(4, o + 2, RED); f.px(11, o + 2, RED)
            # viso
            rect(f, 3, o + 4, 12, o + 10, sk); rect(f, 2, o + 5, 2, o + 9, ba); rect(f, 13, o + 5, 13, o + 9, ba)
            bl = (i + k * 9) % 20 in (0, 1)
            for x in (4, 9):
                if bl:
                    rect(f, x, o + 7, x + 2, o + 7, mix(sk, BLACK, .6))
                else:
                    rect(f, x, o + 6, x + 2, o + 7, WHITE); rect(f, x + 1, o + 6, x + 1, o + 7, BLACK)
            rect(f, 4, o + 5, 6, o + 5, ba); rect(f, 9, o + 5, 11, o + 5, ba)
            rect(f, 7, o + 7, 8, o + 9, mix(sk, RED, .35))
            # baffi e barba
            rect(f, 2, o + 10, 13, o + 12, ba); rect(f, 3, o + 13, 12, o + 13, ba); rect(f, 5, o + 14, 10, o + 14, ba)
            rect(f, 6, o + 11, 9, o + 11, (200, 30, 20))
            if k == 2:
                rect(f, 3, o + 10, 12, o + 10, sk); rect(f, 6, o + 11, 9, o + 11, WHITE)
            # mantello
            rect(f, 0, o + 14, 4, o + 17, ro); rect(f, 11, o + 14, 15, o + 17, ro); rect(f, 4, o + 15, 11, o + 17, ro)
            rect(f, 0, o + 13, 1, o + 13, ro); rect(f, 14, o + 13, 15, o + 13, ro)
            rect(f, 6, o + 15, 9, o + 17, GOLD if k == 0 else ((220, 225, 240) if k == 1 else (255, 130, 0)))
            f.px(7 + (i // 3) % 2, o + 15, WHITE)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ F09 la Befana decolla sulla scopa come un razzo
def f09():
    fr, n = [], 30
    rng0 = random.Random(9)
    stars = [(rng0.randrange(W), rng0.randrange(64), rng0.choice([1, 2])) for _ in range(20)]
    for i in range(n):
        f = Frame()
        rng = random.Random(900 + i)
        for (x, y, v) in stars:
            yy = (y + int(i * v * 64 / float(n))) % 64
            for q in range(2 * v):
                f.px(x, yy - q, mix(WHITE, BLACK, q * .28))
        o = [0, 1, 1, 2, 1, 1][i % 6]
        flap = (i // 2) % 2
        # scia magica dalle setole
        for q in range(16):
            for _ in range(3):
                x = 8 + int(rng.gauss(0, 1.2 + q * .16)); y = 50 + o + q
                f.px(x, y, mix(rng.choice([GOLD, PINK, CYAN, PALE]), BLACK, q / 20.0))
        # manico davanti, setole sotto
        rect(f, 7, 0 + o, 8, 8 + o, BROWN); f.px(7, o, (240, 130, 40)); f.px(8, o, (240, 130, 40))
        for r in range(12):
            hw = 1.6 + r * .42
            for x in range(W):
                if abs(x + .5 - 8) <= hw:
                    f.px(x, 42 + r + o, PAGLIA if (x + r // 5) % 3 else PAGLIA2)
        rect(f, 5, 42 + o, 10, 43 + o, RED)
        # mantello che sventola
        for r in range(18):
            hw = 3.6 + r * .24 + (.6 if flap and r > 9 else 0)
            for x in range(W):
                if abs(x + .5 - 8) <= hw:
                    f.px(x, 26 + r + o, GREEN if abs(x + .5 - 8) < hw - 1 else GREEN2)
        for r in range(6):
            rect(f, 4 + r // 2, 26 + r + o, 11 - r // 2, 26 + r + o, ARANCIO)
        for (x, y) in [(3, 38), (12, 36), (5, 41), (10, 40)]:
            f.px(x, y + o, GOLD)
        # mani sul manico
        rect(f, 5, 30 + o, 10, 33 + o, SKIN); rect(f, 7, 28 + o, 8, 42 + o, BROWN); rect(f, 5, 31 + o, 6, 32 + o, SKIN); rect(f, 9, 31 + o, 10, 32 + o, SKIN)
        # testa col fazzoletto che vola
        disc(f, 8, 16 + o, 6.9, 8.6, lambda x, y, dx, dy: VIOLA)
        disc(f, 8, 18 + o, 5.2, 6.6, lambda x, y, dx, dy: SKIN)
        for (x, y) in [(4, 13), (5, 12), (6, 12), (9, 12), (10, 12), (11, 13), (4, 14), (11, 14)]:
            f.px(x, y + o, ARG)
        for (x, y) in [(4, 9), (8, 9), (11, 11), (2, 14), (13, 17), (2, 19)]:
            f.px(x, y + o, GOLD)
        bl = i % 15 in (8, 9)
        for x in (4, 9):
            if bl:
                rect(f, x, 16 + o, x + 2, 16 + o, (120, 40, 20))
            else:
                rect(f, x, 15 + o, x + 2, 17 + o, WHITE); rect(f, x + 1, 15 + o, x + 1, 16 + o, (0, 50, 140))
        rect(f, 7, 16 + o, 8, 18 + o, (240, 85, 35)); rect(f, 6, 19 + o, 9, 20 + o, (240, 85, 35)); f.px(9, 19 + o, (120, 20, 0))
        rect(f, 6, 22 + o, 9, 22 + o, (110, 0, 0)); f.px(5, 21 + o, (110, 0, 0)); f.px(10, 21 + o, (110, 0, 0)); f.px(7, 22 + o, WHITE)
        for (x, y) in ([(1, 24), (0, 26), (1, 27)] if flap else [(2, 25), (1, 26), (0, 28)]):
            f.px(x, y + o, VIOLA); f.px(x + 1, y + o, VIOLA); f.px(15 - x, y + o, VIOLA); f.px(14 - x, y + o, VIOLA)
        fr.append(f)
    return fr, 100


SCENES = [
    ("F01_befana_saluta_e_ride", f01),
    ("F02_befana_e_la_luna", f02),
    ("F03_calza_lecca_lecca_o_carbone", f03),
    ("F04_lecca_lecca_giganti", f04),
    ("F05_pioggia_di_dolci", f05),
    ("F06_scopa_spazza_le_feste", f06),
    ("F07_tre_calze_appese", f07),
    ("F08_re_magi_e_stella", f08),
    ("F09_befana_razzo", f09),
]

if __name__ == '__main__':
    import kombo
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, fn in SCENES:
        fr, ms = fn()
        kombo.write(os.path.join(sys.argv[1], name + ".gif"), fr, [ms] * len(fr))
