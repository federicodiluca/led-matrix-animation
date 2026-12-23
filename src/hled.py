#!/usr/bin/env python3
"""Capodanno in grande (E01-E09). Uso: python3 hled.py CARTELLA_USCITA"""
import math
import os
import random
import sys
from vled import W, H, Frame, tw
from dled import rect, paint, mix, GOLD, GOLD2, WHITE, SNOW, RED, GREEN, BROWN, BLACK, GREY
from eled import disc, CYAN, PINK, VIOLET

PALE = (255, 240, 160)
AZZ = (0, 100, 255)
FESTA = [GOLD, PINK, CYAN, GREEN, RED, VIOLET]

CIFRE = {
    '0': [".#####.", "##...##", "##...##", "##...##", "##...##", "##...##", ".#####."],
    '1': ["...##..", "..###..", ".####..", "...##..", "...##..", "...##..", ".######"],
    '2': [".#####.", "##...##", ".....##", "..####.", ".##....", "##.....", "#######"],
    '3': [".#####.", "##...##", ".....##", "..####.", ".....##", "##...##", ".#####."],
    '4': ["...###.", "..####.", ".##.##.", "##..##.", "#######", "....##.", "....##."],
    '5': ["#######", "##.....", "######.", ".....##", ".....##", "##...##", ".#####."],
    '6': [".#####.", "##.....", "##.....", "######.", "##...##", "##...##", ".#####."],
    '7': ["#######", "##...##", "....##.", "...##..", "..##...", "..##...", "..##..."],
}


def cifra(f, ch, x0, y0, sx, sy, fn, y1=0, y2=63):
    for r, row in enumerate(CIFRE[ch]):
        for c, b in enumerate(row):
            if b == '#':
                for a in range(sy):
                    for d in range(sx):
                        y = y0 + r * sy + a
                        if y1 <= y <= y2:
                            f.px(x0 + c * sx + d, y, fn(x0 + c * sx + d, y))


def fuoco(f, cx, cy, t, T, R, c1, c2, rays=16, tail=5, drop=5.0, seed=0):
    """fuoco d'artificio pieno: raggi luminosi che si aprono, poi si svuotano dal centro"""
    if not 0 <= t < T:
        return
    rng = random.Random(seed)
    k = (t + 1) / float(T)
    glow = 1.0 if k < 0.72 else max(0.0, (1.06 - k) / 0.34)
    willow = tail > 6
    for q in range(rays):
        a = 2 * math.pi * (q + rng.uniform(-.12, .12)) / rays
        v = R * (1.05 if q % 2 == 0 else 0.68)
        head = v * (1 - (1 - min(1, k * 1.25)) ** 2.2)
        inner = head * (0.0 if k < 0.4 else min(0.75, (k - 0.4) * (0.6 if willow else 1.3)))
        m = int((head - inner) * 1.6) + 1
        for s in range(m + 1):
            r = inner + (head - inner) * s / float(m)
            g = drop * k * k * (r / v) ** 1.5
            x, y = cx + math.cos(a) * r, cy + math.sin(a) * r + g
            u = s / float(m)
            c = WHITE if s == m and k < 0.7 else mix(c2, c1, u)
            f.px(int(math.floor(x)), int(math.floor(y)), mix(BLACK, c, glow * (0.35 + 0.65 * u)))
        if k > 0.5 and (q + t) % 3 == 0:                                   # crepitio finale
            f.px(int(cx + math.cos(a) * v * 1.12), int(cy + math.sin(a) * v * 1.12 + drop * k * k), mix(BLACK, WHITE, glow))
    if t < 2:
        disc(f, cx, cy, 2.4 + t, 2.4 + t, lambda x, y, dx, dy: WHITE)


def razzo(f, cx, cy, t, rise=7):
    if -rise <= t < 0:
        y = cy + int((63 - cy) * (-t / float(rise)) ** 1.5)
        for q, c in enumerate([WHITE, PALE, GOLD, (200, 90, 0), (110, 40, 0)]):
            f.px(cx + (q % 2 if q > 2 else 0), y + q, c); f.px(cx - 1, y + q + 1, mix(c, BLACK, .4))


def coriandoli(f, i, n, N, seed, only_black=True, y1=63):
    rng = random.Random(seed)
    for _ in range(N):
        x, y, v, c, ph = rng.randrange(W), rng.randrange(64), rng.choice([1, 1, 2]), rng.choice(FESTA), rng.randrange(4)
        yy = (y + int(i * v * 64 / float(n))) % 64
        xx = (x + [0, 1, 0, -1][(i // 2 + ph) % 4]) % W
        if yy <= y1 and (not only_black or f.p[yy][xx] == BLACK):
            f.px(xx, yy, c)
            if (i + ph) % 4 < 2 and yy < y1 and (not only_black or f.p[yy + 1][xx] == BLACK):
                f.px(xx, yy + 1, mix(c, BLACK, .3))


# ------------------------------------------------------------------ E01 il 2026 diventa 2027
def e01():
    fr = []
    for i in range(48):
        f = Frame()
        Y = [1, 17, 33, 49]
        festa = i >= 20
        if festa:
            coriandoli(f, i, 48, 26, 801)
        else:
            tw(f, i, n=8, seed=801)

        def col(k):
            def fn(x, y):
                if not festa:
                    return mix((0, 90, 255), (120, 190, 255), (y - Y[min(k, 3)]) / 14.0) if (x + y - i * 2) % 40 > 3 else WHITE
                if i < 22:
                    return WHITE
                p = (y * 0.10 - (i - 20) * 0.42) % 6
                a, b = FESTA[int(p) % 6], FESTA[(int(p) + 1) % 6]
                return mix(a, b, max(0, (p % 1 - .6) / .4))
            return fn
        for k, ch in enumerate("202"):
            cifra(f, ch, 1, Y[k] + (1 if 10 <= i < 19 and i % 2 else 0) * 0, 2, 2, col(k))
        if i < 9:
            cifra(f, '6', 1 + (1 if i in (6, 8) else 0), Y[3], 2, 2, col(3))
        elif i < 20:                                                       # il 6 scorre via, arriva il 7
            t = min(1.0, (i - 8) / 8.0)
            o = int(round(16 * (1 - (1 - t) ** 2))) + (1 if i == 16 else 0)
            cifra(f, '6', 1, Y[3] - o, 2, 2, lambda x, y: (0, 90, 255), 48, 63)
            cifra(f, '7', 1, Y[3] + 16 - o, 2, 2, lambda x, y: GOLD, 48, 63)
            rect(f, 0, 48, 15, 48, (60, 60, 90))
        else:
            cifra(f, '7', 1, Y[3], 2, 2, col(3))
        if i >= 45:
            f = _dim(f, [0.6, 0.3, 0.12][i - 45])
        fr.append(f)
    return fr, 110


def _dim(f, k):
    g = Frame()
    for y in range(H):
        for x in range(W):
            g.p[y][x] = tuple(int(v * k) for v in f.p[y][x])
    return g


# ------------------------------------------------------------------ E02 fuochi grandi
def e02():
    fr, n = [], 48
    ev = [(8, 17, 6, 19, 13, RED, GOLD, 16, 5, 5), (8, 45, 16, 19, 13, CYAN, AZZ, 16, 5, 5),
          (8, 18, 27, 24, 15, GOLD, (255, 110, 0), 20, 9, 18), (8, 46, 38, 19, 13, PINK, VIOLET, 16, 5, 5)]
    for i in range(n):
        f = Frame()
        tw(f, i, n=7, seed=802)
        for k, (cx, cy, t0, T, R, c1, c2, rays, tail, drop) in enumerate(ev):
            for w in (0, n):
                razzo(f, cx, cy, i + w - t0)
                fuoco(f, cx, cy, i + w - t0, T, R, c1, c2, rays, tail, drop, 20 + k)
        fr.append(f)
    return fr, 90


# ------------------------------------------------------------------ E03 brindisi
def e03():
    fr, n = [], 32
    for i in range(n):
        f = Frame()
        tw(f, i, n=9, seed=803, region=(0, 0, W, 60))
        t = i % 16
        gap = [2, 2, 2, 1, 0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2][t]
        for s in (0, 1):
            for r in range(40):                                            # 0 bordo, 39 base
                y = 24 + r - [0, 0, 2, 5, 8, 8, 8, 7, 6, 5, 4, 3, 2, 1, 0, 0][t]
                sh = (gap - 1.5) * (r / 39.0 - 0.15) * 0.55                # inclinazione
                cx = (4.0 - gap * 0.5 * (1 - r / 39.0) - max(0, sh)) if s == 0 else (12.0 + gap * 0.5 * (1 - r / 39.0) + max(0, sh))
                if r < 24:
                    hw = 3.5 if r < 15 else 3.5 - (r - 14) * 0.3
                    liq = r >= 5 + (1 if (i // 2 + s) % 2 and t in (4, 5, 6, 7) else 0)
                    for x in range(W):
                        d = x + .5 - cx
                        if abs(d) <= hw:
                            edge = abs(d) > hw - 1
                            c = (140, 190, 225) if edge else None
                            if liq and not edge:
                                c = GOLD if r > 6 else PALE
                            elif liq and edge:
                                c = (230, 150, 20)
                            if c:
                                f.px(x, y, c)
                elif r < 36:
                    f.px(int(cx), y, (170, 205, 235))
                else:
                    if r >= 37:
                        rect(f, int(cx) - 2, y, int(cx) + 2, y, (170, 205, 235) if r == 37 else (90, 120, 160))
                        if r > 38:
                            rect(f, int(cx) - 2, y, int(cx) + 2, y, BLACK)
            for b in range(5):                                             # bollicine
                yy = 46 - [0, 0, 2, 5, 8, 8, 8, 7, 6, 5, 4, 3, 2, 1, 0, 0][t] - (i * 1 + b * 4 + s * 2) % 16
                xx = int((3.6 if s == 0 else 11.6) + [0, 1, -1, 1, 0][b])
                if f.p[yy][xx] == GOLD:
                    f.px(xx, yy, WHITE)
        if 4 <= t < 11:                                                    # tin! scintille e gocce
            q = t - 4
            rng = random.Random(33 + i // 16)
            for k in range(16):
                a = math.pi + rng.random() * math.pi; v = rng.uniform(1.0, 2.6)
                x, y = 8 + math.cos(a) * v * (q + 1) * .9, 16 + math.sin(a) * v * (q + 1) + q * q * .18
                f.px(int(x), int(y), mix(rng.choice([GOLD, WHITE, PALE, PINK]), BLACK, q / 9.0))
            if q < 3:
                for (ax, ay) in [(0, -1), (-1, -1), (0, -2), (-1, -2), (0, -4), (-1, -4), (-3, -3), (2, -3), (-4, -1), (3, -1)]:
                    f.px(8 + ax, 16 + ay - q, WHITE)
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ E04 clessidra che si svuota e si gira
def _cles(k, i):
    f = Frame()
    rect(f, 0, 2, 15, 5, GOLD); rect(f, 0, 5, 15, 5, GOLD2); rect(f, 0, 58, 15, 61, GOLD); rect(f, 0, 58, 15, 58, GOLD2)
    for x in (2, 6, 10, 13):
        f.px(x, 3, RED); f.px(x, 60, RED)
    hwf = lambda y: 1.2 + 6.0 * min(1, (abs(y - 31.5) / 20.0)) ** 1.15
    full = 22
    top_y = 9 + int(round(k * full))                                       # livello sopra scende
    bot_y = 57 - int(round((1 - (1 - k) ** 1.3) * full))
    for y in range(6, 58):
        hw = hwf(y)
        for x in range(W):
            d = abs(x + .5 - 8)
            if d <= hw:
                if d > hw - 1.0:
                    f.px(x, y, (90, 150, 190))
                elif y < 32 and y >= top_y + (1 if d < 1.6 and k < .97 else 0) and k < 1:
                    f.px(x, y, GOLD if (x * 3 + y * 5) % 7 else PALE)
                elif y >= 32 and y >= bot_y + d * 0.55 and k > 0:
                    f.px(x, y, GOLD if (x * 5 + y * 3 + i) % 7 else PALE)
    if 0 < k < 1:
        for y in range(29, bot_y + 1):
            f.px(7 + (y + i) % 2, y, PALE if (y + i) % 3 else (255, 140, 0))
    for (x, y) in [(3, 12), (3, 13), (3, 14), (3, 48), (3, 49)]:
        f.px(x, y, WHITE)
    return f


def e04():
    fr = []
    for i in range(48):
        if i < 38:
            f = _cles(min(1.0, i / 35.0), i)
            tw(f, i, n=5, seed=804, region=(0, 24, 3, 16)); tw(f, i, n=5, seed=814, region=(13, 24, 3, 16))
            if i >= 35:
                rng = random.Random(i)
                for _ in range(8):
                    f.px(rng.randrange(W), rng.randrange(20, 44), rng.choice(FESTA))
        else:                                                              # giravolta
            a = (i - 37) / 11.0 * math.pi
            c = math.cos(a)
            src = _cles(1.0, 37)
            f = Frame()
            tw(f, i, n=10, seed=805)
            for y in range(H):
                if abs(c) > 0.06:
                    v = (y - 31.5) / c + 31.5
                    if 0 <= v <= 63:
                        for x in range(W):
                            q = src.p[int(round(v))][x]
                            if q != BLACK:
                                f.px(x, y, q)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ E05 conto alla rovescia gigante
def e05():
    fr = []
    cols = [CYAN, GREEN, GOLD, (255, 90, 0), RED]
    per = [(x, 0) for x in range(8, 16)] + [(15, y) for y in range(1, 64)] + [(x, 63) for x in range(14, -1, -1)] + \
          [(0, y) for y in range(62, -1, -1)] + [(x, 0) for x in range(1, 8)]
    for i in range(48):
        f = Frame()
        if i < 35:
            k, t = i // 7, i % 7
            c = cols[k]
            left = 1 - i / 35.0
            for q, (x, y) in enumerate(per):
                if q >= len(per) * (1 - left):
                    f.px(x, y, c if (q + i) % 6 else WHITE)
            tw(f, i, n=6, seed=806, region=(1, 1, 14, 62))
            dy = [-3, -1, 0, 0, 0, 0, 1][t]
            cc = WHITE if t == 0 else c
            cifra(f, "54321"[k], 1 if "54321"[k] != '1' else 1, 18 + dy, 2, 4, lambda x, y: mix(cc, WHITE, max(0, .5 - (y - 18) / 30.0)))
            if t < 3:                                                      # colpo
                for s in (-1, 1):
                    y = 31 + s * (18 + t * 4)
                    rect(f, 4 - t, y, 11 + t, y, mix(c, BLACK, t * .3))
        else:
            t = i - 35
            fuoco(f, 8, 32, t, 13, 30, GOLD, PINK, 26, 7, 6, 9)
            fuoco(f, 8, 32, t - 1, 12, 20, CYAN, WHITE, 18, 5, 4, 10)
            fuoco(f, 8, 14, t - 4, 9, 11, RED, GOLD, 14, 4, 3, 11)
            fuoco(f, 8, 50, t - 4, 9, 11, GREEN, GOLD, 14, 4, 3, 12)
            if t == 0:
                rect(f, 0, 24, 15, 40, WHITE)
        fr.append(f)
    return fr, 130


# ------------------------------------------------------------------ E06 palla da discoteca con equalizzatore
def e06():
    fr, n = [], 40
    rng0 = random.Random(6)
    amp = [(rng0.uniform(.4, 1), rng0.choice([1, 2, 3]), rng0.uniform(0, 6.28), rng0.choice([4, 5])) for _ in range(5)]
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        for b in range(6):                                                 # fasci di luce che girano
            ang = math.pi / 2 + 1.25 * math.sin(a + b * math.pi / 3)
            c = FESTA[b]
            for r in range(8, 46):
                x, y = 8 + math.cos(ang) * r, 17 + math.sin(ang) * r
                for w in range(-1, 2):
                    k = (1 - r / 60.0) * (0.85 if w == 0 else 0.32)
                    xx, yy = int(math.floor(x)) + w, int(y)
                    if 0 <= xx < W and 0 <= yy < H:
                        o = f.p[yy][xx]
                        f.px(xx, yy, tuple(min(255, int(o[q] + c[q] * k)) for q in range(3)))
        for y in range(0, 10):
            f.px(7, y, GREY); f.px(8, y, GREY)

        def tile(x, y, dx, dy):
            lat = math.asin(max(-1, min(1, dy)))
            lon = math.asin(max(-1, min(1, dx / math.sqrt(max(1e-6, 1 - dy * dy)))))
            u = int(math.floor((lon / math.pi + .5) * 8 + i * 8.0 / n * 2)); v = int(math.floor((lat / math.pi + .5) * 7))
            h = (u * 7 + v * 13) % 11
            if ((lon / math.pi + .5) * 8 + i * 16.0 / n) % 1 < 0.12:
                return (40, 45, 70)
            c = [(190, 200, 225), (110, 120, 160), (230, 235, 250), (80, 90, 130), PINK, (150, 160, 200), CYAN, (210, 215, 235), GOLD, (95, 105, 145), VIOLET][h]
            return mix(c, BLACK, max(0, (dx + dy - .5) * .6))
        disc(f, 8, 17, 7.9, 7.9, tile)
        k = i % 10
        for (x, y, q) in [(4, 12, 0), (11, 15, 3), (6, 20, 6)]:            # luccichii
            if k in (q, q + 1):
                for (ax, ay) in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)] + ([(2, 0), (-2, 0), (0, 2), (0, -2)] if k == q else []):
                    f.px(x + ax, y + ay, WHITE)
        for b in range(5):                                                 # barre che ballano
            A, m, ph, bw = amp[b]
            hgt = 5 + int(15 * abs(math.sin(a * 5 + ph) * .6 + math.sin(a * m * 2 + ph * 2) * .4) * (.6 + .4 * A))
            x0 = b * 3 + (1 if b > 0 else 0)
            for r in range(hgt):
                c = GREEN if r < 7 else (GOLD if r < 13 else (255, 0, 60))
                rect(f, x0, 63 - r, x0 + 2 - (b > 0) * 0, 63 - r, c if r % 3 != 2 else BLACK)
            for q in (0, 1, 2):
                f.px(x0 + q, 63 - hgt - 1, WHITE)
            if b < 4:
                for y in range(40, 64):
                    pass
        fr.append(f)
    return fr, 90


# ------------------------------------------------------------------ E07 il calice si riempie
def e07():
    fr = []
    for i in range(48):
        f = Frame()
        tw(f, i, n=9, seed=807)
        if i < 28:
            lev = i / 27.0
        elif i < 40:
            lev = 1.0
        else:
            lev = max(0.0, 1 - (i - 39) / 8.0)
        y0, y1 = 10, 46
        ly = y1 - lev * (y1 - y0 - 3)
        for y in range(y0, y1 + 1):
            t = (y - y0) / float(y1 - y0)
            hw = 6.9 + 0.9 * t if t < .55 else 7.4 - ((t - .55) / .45) ** 1.6 * 6.0
            for x in range(W):
                d = abs(x + .5 - 8)
                if d <= hw:
                    if d > hw - 1:
                        f.px(x, y, (150, 200, 235) if y < ly else (235, 160, 30))
                    elif y >= ly:
                        c = mix(PALE, GOLD, min(1, (y - ly) / 9.0))
                        if y - ly < 3 and lev > .05:
                            c = WHITE if (x + i) % 3 or y - ly < 1 else PALE
                        f.px(x, y, c)
        rng = random.Random(7)
        for _ in range(14):                                                # bollicine
            x, ph, v = rng.randrange(4, 12), rng.randrange(40), rng.choice([1, 2])
            y = 45 - (ph + i * v) % 36
            if y > ly + 3 and f.p[y][x] != BLACK and f.p[y][x] != (235, 160, 30):
                f.px(x, y, WHITE)
        rect(f, 7, 47, 8, 57, (170, 210, 240)); rect(f, 6, 52, 9, 52, GOLD)
        rect(f, 4, 58, 11, 58, (170, 210, 240)); rect(f, 2, 59, 13, 60, (110, 150, 195))
        for y in range(14, 30):
            if y % 5:
                f.px(3, y, WHITE if y < ly else PALE)
        if i < 26 and i > 0:                                               # versata dall'alto
            for y in range(0, int(ly)):
                f.px(7, y, GOLD); f.px(8, y, PALE if (y - i * 3) % 5 else WHITE)
        if 26 <= i < 42:                                                   # trabocca e fa festa
            t = i - 26
            r2 = random.Random(71)
            for _ in range(24):
                a = math.pi * r2.uniform(1.08, 1.92); v = r2.uniform(1.0, 3.4); t0 = r2.randrange(6)
                q = t - t0
                if q >= 0:
                    x, y = 8 + math.cos(a) * v * q * .55, 10 + math.sin(a) * v * q + q * q * .33
                    c = r2.choice([GOLD, PALE, WHITE, PINK, CYAN])
                    if 0 <= y < 58:
                        f.px(int(x), int(y), c)
        rect(f, 0, 62, 15, 63, (110, 0, 55))
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ E08 fontana di scintille
def e08():
    fr, n = [], 40
    rng0 = random.Random(8)
    ps = [(rng0.randrange(n), rng0.gauss(0, .24), rng0.uniform(.72, 1.05), rng0.randrange(3)) for _ in range(300)]
    for i in range(n):
        f = Frame()
        tw(f, i, n=6, seed=808, region=(0, 0, W, 40))
        cset = FESTA[(i // 8) % 5]
        for (t0, vx, vy, q) in ps:
            t = (i - t0) % n
            if t >= 22:
                continue
            for s in (1, 0):
                tt = t - s * .7
                if tt < 0:
                    continue
                x, y = 8 + vx * tt * 1.15, 53 - vy * (8.3 * tt - 0.37 * tt * tt)
                k = t / 22.0
                base = FESTA[((i - t) % n // 8) % 5]
                c = mix(WHITE, base, min(1, k * 3.2)) if q else mix(WHITE, GOLD, min(1, k * 3))
                f.px(int(math.floor(x)), int(y), mix(c, BLACK, (k ** 2) * .6 + s * .4))
        for y in range(54, 62):                                            # candelotto
            for x in range(5, 11):
                f.px(x, y, RED if (x + y) % 4 < 2 else GOLD)
        rect(f, 4, 54, 11, 54, WHITE); rect(f, 0, 62, 15, 63, (45, 50, 85))
        disc(f, 8, 53, 2.2 + i % 2, 2.2, lambda x, y, dx, dy: WHITE)
        fr.append(f)
    return fr, 90


LETT = {
    'A': ["..###..", ".#####.", "##...##", "##...##", "#######", "#######", "##...##", "##...##", "##...##"],
    'U': ["##...##", "##...##", "##...##", "##...##", "##...##", "##...##", "##...##", "#######", ".#####."],
    'G': [".#####.", "#######", "##.....", "##.....", "##.####", "##.####", "##...##", "#######", ".#####."],
    'R': ["######.", "#######", "##...##", "##...##", "######.", "#####..", "##.###.", "##..###", "##...##"],
    'I': ["######", "######", "..##..", "..##..", "..##..", "..##..", "..##..", "######", "######"],
}


# ------------------------------------------------------------------ E09 AUGURI a lettere grandi
def e09():
    fr = []
    word = "AUGURI"
    for i in range(44):
        f = Frame()
        coriandoli(f, i, 44, 22, 809) if i >= 14 else tw(f, i, n=8, seed=809)
        for k, ch in enumerate(word):
            t = i - k * 2
            if t < 0:
                continue
            g = LETT[ch]
            wd = len(g[0])
            y0 = 1 + int(k * 10.6)
            off = int(max(0, (3 - t)) * 6) * (1 if k % 2 else -1)
            sx = 2
            tot = wd * sx
            for y in range(9):
                row = g[y]
                for x in range(tot):
                    if row[x // sx] == '#':
                        p = (k * 1.0 + i // 4) % 6
                        c = FESTA[int(p)]
                        if t == 3 or (i >= 16 and (x + k * 10 + y - (i - 16) * 5) % 90 < 6):
                            c = WHITE
                        f.px(8 - tot // 2 + x + off - (1 if tot > 15 else 0) * 0, y0 + y, c)
        if i >= 41:
            f = _dim(f, [.6, .3, .1][i - 41])
        fr.append(f)
    return fr, 110


SCENES = [
    ("E01_2026_diventa_2027", e01),
    ("E02_fuochi_grandi", e02),
    ("E03_brindisi", e03),
    ("E04_clessidra_che_si_gira", e04),
    ("E05_conto_rovescia_gigante", e05),
    ("E06_palla_da_discoteca", e06),
    ("E07_calice_che_si_riempie", e07),
    ("E08_fontana_di_scintille", e08),
    ("E09_auguri_grande", e09),
]

if __name__ == '__main__':
    import kombo
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, fn in SCENES:
        fr, ms = fn()
        kombo.write(os.path.join(sys.argv[1], name + ".gif"), fr, [ms] * len(fr))
