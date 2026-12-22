#!/usr/bin/env python3
"""Serie D, terza parte (D23-D27): soggetti piu' insoliti, alti e larghi 16 pixel.
Uso: python3 eled.py CARTELLA_USCITA"""
import math
import os
import random
import sys
import nled
from vled import W, H, Frame, tw
from dled import (rect, paint, mix, snowfall, GOLD, GOLD2, SKIN, SKIN2, WHITE, SNOW, GREY, RED, RED2, GREEN, GREEN2,
                  BLUE, BLUE2, BROWN, BROWN2, BOOT, CREAM, BLACK)

CYAN, PINK, VIOLET = (0, 210, 255), (255, 0, 140), (140, 0, 255)
LUCI = [RED, GOLD, CYAN, PINK, GREEN, WHITE]


def disc(f, cx, cy, rx, ry, fn):
    for y in range(int(cy - ry - 1), int(cy + ry + 2)):
        for x in range(W):
            dx, dy = (x + .5 - cx) / rx, (y + .5 - cy) / ry
            if dx * dx + dy * dy <= 1.0:
                c = fn(x, y, dx, dy)
                if c is not None:
                    f.px(x, y, c)


FACCIA = [
    "..RRRR..",
    ".RRRRRR.",
    "WWWWWWWW",
    ".SKSSKS.",
    ".SSssSS.",
    "WWWWWWWW",
    "WWWrrWWW",
    ".WWWWWW.",
    "..WWWW..",
]


# ------------------------------------------------------------------ D23 mongolfiera di Babbo
def d23():
    fr, n = [], 40
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        tw(f, i, n=8, seed=711)
        for (x0, y0, w) in [(-2, 6, 8), (10, 30, 9), (-3, 52, 8)]:         # nuvole che scendono = si sale
            y = (y0 + int(i * 80 / float(n))) % 80 - 8
            c = (60, 75, 110)
            rect(f, x0 + 1, y, x0 + w - 2, y, c); rect(f, x0, y + 1, x0 + w, y + 2, c); rect(f, x0 + 2, y - 1, x0 + w - 4, y - 1, c)
        o = 2 + int(round(1.6 * math.sin(a)))

        def pallone(x, y, dx, dy):
            lon = math.asin(max(-1, min(1, dx / math.sqrt(max(1e-6, 1 - dy * dy)))))
            u = (lon / math.pi * 5 + 2.0 * i / n) % 2.0
            c = RED if u < 1 else WHITE
            if abs(dy) < 0.13:
                c = GOLD if (x + i // 3) % 3 else (255, 245, 170)
            elif abs(dy) < 0.22:
                c = GREEN
            if dx > 0.72:
                c = mix(c, BLACK, 0.45)
            return c
        disc(f, 8, o + 14, 8.0, 13.5, pallone)
        for r in range(6):                                                 # parte bassa a imbuto
            hw = 5.4 - r * 0.55
            for x in range(W):
                if abs(x + .5 - 8) <= hw:
                    f.px(x, o + 25 + r, RED if (x // 2) % 2 else WHITE)
        rect(f, 5, o + 31, 10, o + 31, GOLD)
        rng = random.Random(1100 + i)
        h = rng.choice([1, 2, 3])
        rect(f, 7, o + 35 - h, 8, o + 35, (255, 150, 0)); rect(f, 7, o + 35, 8, o + 35, (255, 240, 160))
        for r in range(10):                                                # funi
            f.px(4, o + 32 + r, GOLD2); f.px(11, o + 32 + r, GOLD2)
        paint(f, FACCIA, 4, o + 37)
        if (i // 4) % 2:                                                   # saluta
            rect(f, 12, o + 40, 13, o + 44, RED); rect(f, 12, o + 38, 13, o + 39, WHITE)
        else:
            rect(f, 12, o + 42, 14, o + 43, RED); rect(f, 14, o + 40, 15, o + 41, WHITE)
        rect(f, 2, o + 45, 13, o + 46, GOLD)
        for y in range(o + 47, o + 55):
            for x in range(3, 13):
                f.px(x, y, BROWN if (x // 2 + y // 2) % 2 else (120, 48, 5))
        rect(f, 4, o + 55, 11, o + 55, BROWN2)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ D24 Babbo incastrato nel camino a testa in giu'
def d24():
    fr = []
    for i in range(46):
        f = Frame()
        tw(f, i, n=8, seed=712, region=(0, 0, W, 34))
        snowfall(f, i, 12, 92, 46)
        if i < 26:
            sink = -1 if i % 6 in (3, 4) else 0
            sw = math.sin(i * 0.9) * 2.6
        elif i < 34:
            sink = (i - 26) * 5; sw = math.sin(i * 1.6) * 3.2              # scivola dentro
        elif i < 41:
            sink = 60; sw = 0
        else:
            sink = max(0, (45 - i) * 8); sw = 2                           # rispunta: ricomincia
        for s in (0, 1):
            bx = 3 if s == 0 else 9
            for r in range(26):                                            # gamba dal basso verso l'alto
                y = 37 - r + sink
                bend = (sw if s == 0 else -sw) * max(0, (r - 6) / 14.0)
                x = bx + int(round(bend))
                if y > 38:
                    continue
                if r < 17:
                    rect(f, x, y, x + 3, y, RED); f.px(x + (3 if s else 0), y, (190, 0, 0))
                elif r < 19:
                    rect(f, x - 1, y, x + 4, y, WHITE)
                elif r < 24:
                    rect(f, x, y, x + 3, y, (120, 70, 40))
                    if r > 20:
                        d = 1 if s else -1
                        rect(f, min(x, x + 2 * d), y, max(x + 3, x + 3 + 2 * d), y, (120, 70, 40))
                elif r < 25:
                    d = 1 if s else -1
                    rect(f, min(x, x + 2 * d), y, max(x + 3, x + 3 + 2 * d), y, (60, 40, 40))
        if sink < 12:                                                      # sedere e cintura
            rect(f, 3, 33 + sink, 12, 38, RED); rect(f, 7, 32 + sink, 8, 32 + sink, RED)
            rect(f, 2, 36 + sink, 13, 37 + sink, BROWN2); rect(f, 7, 36 + sink, 8, 37 + sink, GOLD)
        if 31 <= i < 41:                                                   # sbuffo di fuliggine e neve
            t = i - 31
            rng = random.Random(31)
            for _ in range(26):
                an = rng.uniform(math.pi * 1.1, math.pi * 1.9); v = rng.uniform(1.2, 3.4)
                x, y = 8 + math.cos(an) * v * t, 37 + math.sin(an) * v * t + t * t * 0.12
                if y < 37:
                    f.px(int(x), int(y), mix(rng.choice([WHITE, SNOW, GOLD]), BLACK, min(0.8, t / 11.0)))
        for y in range(40, 64):                                            # mattoni
            row = (y - 40) // 4
            for x in range(1, 15):
                m = (y - 40) % 4 == 3 or (x + (3 if row % 2 else 0)) % 6 == 0
                f.px(x, y, (75, 30, 22) if m else (190, 45, 15))
        rect(f, 0, 38, 15, 41, (150, 60, 35))
        for x in range(W):
            t = [0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0][x]
            rect(f, x, 37 + t, x, 39 + (x * 7 % 3), WHITE)
        rect(f, 0, 62, 15, 63, SNOW)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ D25 il pupazzo si costruisce
def _palla(f, cx, cy, r):
    disc(f, cx, cy, r, r, lambda x, y, dx, dy: (150, 175, 220) if dx + dy * 0.6 > 0.72 else WHITE)


def d25():
    fr = []
    n = 48
    for i in range(n):
        f = Frame()
        tw(f, i, n=8, seed=713, region=(0, 0, W, 40))
        snowfall(f, i, 14, 93, n)
        off = 0 if i < 43 else (i - 42) * 13                               # alla fine sprofonda nella neve
        fall = lambda t0, end, v=8: None if i < t0 else min(end, -10 + (i - t0 + 1) * v)
        a, b, c = fall(0, 53), fall(6, 39, 9), fall(11, 27, 9)
        squash = 1 if i in (8, 12) else 0
        wig = int(round(math.sin(i * 0.8))) if i >= 30 else 0
        if a is not None:
            _palla(f, 8, a + off, 7.9)
        if b is not None:
            _palla(f, 8, b + off, 6.3)
        if c is not None:
            _palla(f, 8 + wig * 0.6, c + off, 5.4)
        o = off
        if i >= 16:                                                        # sciarpa
            k = min(12, (i - 15) * 4)
            rect(f, 2, 32 + o, 2 + k - 1, 33 + o, RED)
            if i >= 19:
                rect(f, 10, 34 + o, 11, 38 + o + (i // 3) % 2, RED); f.px(10, 36 + o, GOLD); f.px(11, 36 + o, GOLD)
        if i >= 20:
            for q, y in enumerate((40, 48, 54)):
                if i >= 20 + q:
                    rect(f, 7, y + o, 8, y + 1 + o, (0, 80, 255))
        hx = wig
        if i >= 24:                                                        # occhi e bocca
            bl = i % 12 in (8,)
            for x in (5, 9):
                rect(f, x + hx, 24 + o + bl, x + 1 + hx, 25 + o, (40, 40, 60))
        if i >= 26:
            rect(f, 7 + hx, 27 + o, 8 + hx, 28 + o, (255, 90, 0)); rect(f, 9 + hx, 28 + o, 11 + hx, 28 + o, (255, 90, 0))
        if i >= 28:
            for (x, y) in [(5, 29), (6, 30), (7, 30), (8, 30)]:
                f.px(x + hx, y + o, (150, 0, 0))
        if i >= 22:                                                        # braccia
            up = (i // 3) % 2 if i >= 30 else 0
            for (x, y) in [(1, 37), (0, 36), (0, 35)]:
                f.px(x, y + o - up * 2, BROWN)
            for (x, y) in [(14, 37), (15, 36), (15, 35)]:
                f.px(x, y + o - (1 - up if i >= 30 else 0) * 2, BROWN)
        if i >= 27:                                                        # cilindro che cade in testa
            y = min(9, -14 + (i - 26) * 8) + o
            rect(f, 4 + hx, y, 11 + hx, y + 10, GREEN); rect(f, 4 + hx, y, 4 + hx, y + 10, GREEN2)
            rect(f, 4 + hx, y + 7, 11 + hx, y + 8, RED); rect(f, 9 + hx, y + 6, 10 + hx, y + 8, GOLD)
            rect(f, 2 + hx, y + 11, 13 + hx, y + 12, GREEN)
        rect(f, 0, 60, 15, 63, SNOW); rect(f, 0, 60, 15, 60, WHITE)
        for x in (2, 3, 12, 13):
            f.px(x, 59, WHITE)
        fr.append(f)
    return fr, 120


# ------------------------------------------------------------------ D26 il gatto e la pallina
def d26():
    fr, n = [], 32
    ga, ga2, st = (255, 120, 10), (190, 75, 0), (150, 50, 0)
    for i in range(n):
        f = Frame()
        a = i / float(n) * 4 * math.pi                                     # due oscillazioni per ciclo
        tw(f, i, n=8, seed=716, region=(0, 0, W, 30))
        sx = 3.6 * math.sin(a)
        for x in range(0, W):                                              # ramo in alto
            f.px(x, 0, GREEN if x % 3 else GREEN2); f.px(x, 1, GREEN2 if x % 2 else GREEN)
            if x % 4 == 1:
                f.px(x, 2, GREEN2)
        for y in range(2, 15):
            f.px(int(8 + sx * y / 19.0), y, (150, 150, 160))
        cx, cy = 8 + sx, 19 - abs(sx) * 0.25
        rect(f, int(cx) - 1, int(cy) - 5, int(cx), int(cy) - 5, GOLD)
        disc(f, cx, cy, 4.4, 4.4, lambda x, y, dx, dy: GOLD if abs(dy) < 0.2 else ((130, 0, 0) if dx + dy > 0.95 else RED))
        f.px(int(cx) - 2, int(cy) - 2, WHITE)
        # coda
        for r in range(12):
            x = 14 + 1.2 * math.sin(a + r * 0.5)
            f.px(int(x), 58 - r, ga if r % 4 else st); f.px(int(x) + 1, 58 - r, ga)
        # corpo seduto
        for y in range(45, 62):
            hw = 3.6 + (y - 45) * 0.16
            for x in range(W):
                d = x + .5 - 7.5
                if abs(d) <= hw:
                    c = ga
                    if abs(d) < 1.8 and y < 58:
                        c = CREAM
                    elif (y % 5 == 0) and abs(d) > hw - 2.2:
                        c = st
                    f.px(x, y, c)
        rect(f, 3, 60, 6, 62, CREAM); rect(f, 9, 60, 12, 62, CREAM)
        # testa
        look = -1 if sx < -1.2 else (1 if sx > 1.2 else 0)
        rect(f, 2, 34, 13, 43, ga); rect(f, 3, 33, 12, 44, ga); rect(f, 1, 36, 1, 41, ga); rect(f, 14, 36, 14, 41, ga)
        for (x, y) in [(2, 33), (2, 32), (3, 32), (2, 31), (3, 31), (2, 30), (4, 32), (13, 33), (13, 32), (12, 32), (13, 31), (12, 31), (13, 30), (11, 32)]:
            f.px(x, y, ga)
        f.px(3, 33, PINK); f.px(12, 33, PINK); f.px(3, 32, PINK); f.px(12, 32, PINK)
        for (x, y) in [(6, 33), (7, 33), (8, 33), (9, 33), (7, 34), (8, 34), (2, 39), (13, 39), (1, 39), (14, 39)]:
            f.px(x, y, st)
        for x in (3, 9):                                                   # occhi verdi che seguono la pallina
            if i % 16 == 9:
                rect(f, x, 38, x + 3, 38, st)
            else:
                rect(f, x, 36, x + 3, 39, (60, 255, 80))
                rect(f, x + 1 + look, 36, x + 2 + look, 38, BLACK)
        rect(f, 6, 40, 9, 42, CREAM); rect(f, 7, 40, 8, 40, PINK); f.px(7, 41, st); f.px(8, 41, st); f.px(6, 42, st); f.px(9, 42, st)
        rect(f, 4, 45, 11, 46, RED); rect(f, 7, 46, 8, 47, GOLD)
        # zampa che prova a prenderla
        if abs(sx) > 2.2:
            s = 1 if sx > 0 else -1
            px = 12 if s > 0 else 2
            lift = int(round((abs(sx) - 2.2) * 2))
            rect(f, px, 27 - lift, px + 1, 47, ga)
            rect(f, px - (s < 0), 25 - lift, px + 1 + (s > 0), 27 - lift, CREAM)
        rect(f, 0, 63, 15, 63, (120, 20, 20)); rect(f, 1, 62, 2, 62, (120, 20, 20))
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ D27 il razzo di Babbo
def d27():
    fr, n = [], 30
    rng0 = random.Random(17)
    stars = [(rng0.randrange(W), rng0.randrange(64), rng0.choice([1, 2])) for _ in range(20)]
    for i in range(n):
        f = Frame()
        rng = random.Random(1700 + i)
        for (x, y, v) in stars:                                            # stelle che scorrono verso il basso
            yy = (y + int(i * v * 64 / float(n))) % 64
            for q in range(2 * v):
                f.px(x, yy - q, mix(WHITE, BLACK, q * 0.28))
        o = 1 + [0, 0, 1, 1, 0, 0][i % 6]
        # fiamma
        h = 15 + rng.choice([-2, 0, 1, 3])
        for r in range(h):
            t = r / float(h)
            w = 4.6 * (1 - t) ** 0.7 + rng.uniform(-.5, .5)
            for x in range(W):
                d = abs(x + .5 - 8)
                if d <= w:
                    c = WHITE if d < w * 0.4 and t < 0.35 else (GOLD if d < w * 0.65 and t < 0.7 else ((255, 90, 0) if t < 0.85 else RED))
                    f.px(x, o + 45 + r, c)
        # cappello-punta con pompon e bordo di pelo
        rect(f, 7, o, 8, o + 1, WHITE); rect(f, 6, o + 1, 9, o + 1, WHITE)
        for r in range(11):
            hw = 1 + r * 0.42
            for x in range(W):
                if abs(x + .5 - 8) <= hw:
                    f.px(x, o + 2 + r, RED if x + .5 - 8 < hw - 1.1 or r < 3 else (170, 0, 0))
        rect(f, 2, o + 13, 13, o + 15, WHITE)
        # fusoliera
        rect(f, 3, o + 16, 12, o + 41, (205, 215, 235)); rect(f, 12, o + 16, 12, o + 41, (120, 130, 165)); rect(f, 3, o + 16, 3, o + 41, WHITE)
        disc(f, 8, o + 24, 5.6, 6.6, lambda x, y, dx, dy: GOLD if dx * dx + dy * dy > 0.66 else (0, 30, 90))
        paint(f, FACCIA, 4, o + 20)
        if i % 14 in (6, 7):
            f.px(6, o + 23, SKIN2); f.px(9, o + 23, SKIN2)
        rect(f, 3, o + 33, 12, o + 34, GREEN); rect(f, 3, o + 35, 12, o + 35, RED)
        paint(f, ["..Y..", "YYYYY", ".YYY.", ".Y.Y."], 5, o + 37, {'Y': GOLD if i % 6 < 3 else (255, 245, 170)})
        # alette
        for r in range(12):
            k = min(3, r // 2)
            rect(f, 3 - k, o + 33 + r, 2, o + 33 + r, RED); rect(f, 13, o + 33 + r, 12 + k, o + 33 + r, RED)
        rect(f, 5, o + 42, 10, o + 44, GREY); rect(f, 4, o + 44, 11, o + 44, GREY)
        for _ in range(6):                                                 # scintille
            f.px(8 + int(rng.gauss(0, 4)), o + 55 + rng.randrange(8), rng.choice([GOLD, (255, 90, 0), GREY]))
        fr.append(f)
    return fr, 100


SCENES = [
    ("D23_mongolfiera_di_babbo", d23),
    ("D24_babbo_incastrato_camino", d24),
    ("D25_pupazzo_si_costruisce", d25),
    ("D26_gatto_e_pallina", d26),
    ("D27_razzo_di_babbo", d27),
]

if __name__ == '__main__':
    import kombo
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, fn in SCENES:
        fr, ms = fn()
        kombo.write(os.path.join(sys.argv[1], name + ".gif"), fr, [ms] * len(fr))
