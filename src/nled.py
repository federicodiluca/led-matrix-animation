#!/usr/bin/env python3
"""Nuove idee: figure grandi (tutta la larghezza), movimento continuo. Verticali 16x64, max 48 fotogrammi."""
import math
import random
import vled
import bled
from vled import W, H, Frame, PAL, tw, vword, burst, scale_c, GIFT, RAINBOW

GREY = (140, 140, 160)
DARKG = (0, 110, 25)


def dist(x, y, cx, cy):
    return math.hypot(x + 0.5 - cx, y + 0.5 - cy)


def flame(f, cx, ybase, h, sway, rng, wmax=3.0):
    """fiamma a goccia: base a ybase, punta in alto"""
    for r in range(h + 1):
        t = r / float(h)                      # 0 punta, 1 base
        w = wmax * (math.sin(math.pi * min(1, t * 1.15) / 2) ** 0.9) * (1 - 0.35 * max(0, t - 0.75) / 0.25)
        c0 = cx + sway * (1 - t)
        y = ybase - h + r
        for x in range(W):
            d = abs(x + 0.5 - c0)
            if d <= w + 0.3:
                rel = d / (w + 0.3)
                if t < 0.25:
                    col = 'R' if rel > 0.5 else 'O'
                elif rel < 0.45 and t > 0.45:
                    col = 'w' if t > 0.7 and rel < 0.3 else 'Y'
                elif rel < 0.75:
                    col = 'Y' if t > 0.35 else 'O'
                else:
                    col = 'O' if rng.random() < 0.7 else 'R'
                f.px(x, y, col)


# ------------------------------------------------------------------ N01 candela
def n01():
    fr = []
    for i in range(24):
        rng = random.Random(1000 + i)
        f = Frame()
        tw(f, i, n=10, seed=501, region=(0, 0, W, 14))
        # alone
        for _ in range(6):
            a = rng.random() * 2 * math.pi
            r = 6 + rng.random() * 2
            f.px(int(7.5 + math.cos(a) * r), int(22 + math.sin(a) * r), (90, 35, 0))
        h = 10 + rng.choice([0, 1, 1, 2])
        sway = rng.choice([-1, 0, 0, 1]) * 0.8
        flame(f, 8.0, 28, h, sway, rng)
        f.px(7, 29, (60, 60, 60)); f.px(8, 29, (60, 60, 60))          # stoppino
        for y in range(30, 58):
            for x in range(4, 12):
                c = 'R'
                if x == 4 or (x == 10 and y > 34):
                    c = (170, 0, 0)
                if y < 33 + (2 if x in (6, 7) else 0) and x in (5, 6, 7, 9):
                    c = 'w'                                               # colature di cera
                f.px(x, y, c)
        for x in range(1, 15):                                            # piattino
            f.px(x, 58, 'Y'); f.px(x, 59, (180, 120, 0))
        for (x, y) in [(0, 61), (1, 60), (2, 61), (3, 60), (12, 60), (13, 61), (14, 60), (15, 61),
                       (1, 62), (2, 62), (13, 62), (14, 62)]:
            f.px(x, y, 'G')                                               # agrifoglio
        for (x, y) in [(4, 61), (5, 62), (11, 61), (10, 62)]:
            f.px(x, y, 'R')
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ N02 campana DIN DON
BELL_W = [2, 4, 6, 8, 8, 10, 10, 10, 10, 12, 12, 12, 14, 14, 14]


def bell(f, cx, y0, i):
    for r, w in enumerate(BELL_W):
        for x in range(W):
            d = x + 0.5 - cx
            if abs(d) <= w / 2.0:
                c = 'Y'
                if d < -w / 2.0 + 1.5:
                    c = (200, 120, 0)
                if r in (11, 12) :
                    c = (255, 230, 120) if abs(d) < w / 2.0 - 1 else c
                f.px(x, y0 + r, c)
    f.px(int(cx), y0 - 1, 'Y'); f.px(int(cx) - 1, y0 - 1, 'Y')


def n02():
    fr = []
    seq = [0, 1, 2, 2, 1, 0, -1, -2, -2, -1]
    for i in range(30):
        f = Frame()
        tw(f, i, n=10, seed=502, region=(0, 30, W, 34))
        s = seq[i % len(seq)]
        # fiocco rosso in alto
        for (x, y) in [(5, 2), (6, 3), (7, 3), (8, 3), (9, 3), (10, 2), (4, 1), (11, 1), (4, 3), (11, 3),
                       (5, 4), (10, 4), (7, 4), (8, 4), (7, 5), (8, 5)]:
            f.px(x, y, 'R')
        for y in range(5, 8):
            f.px(7 + (s > 0) - (s < 0) * 0, y, (150, 0, 0))
        cx = 8 + s
        bell(f, cx, 8, i)
        # battacchio dalla parte opposta
        f.px(int(8 - s * 0.7), 23, 'O'); f.px(int(8 - s * 0.7), 24, 'O'); f.px(int(8 - s * 0.7) - 1, 24, 'O')
        # onde del suono
        if abs(s) == 2:
            side = 1 if s > 0 else -1
            for k, r in enumerate((3, 5)):
                for a in range(-2, 3):
                    x = int(8 + side * (6 + r))
                    f.px(min(15, max(0, x)), 16 + a * 2 + k, 'C')
        word = "DIN" if (i // 5) % 2 == 0 else "DON"
        vword(f, word, ['Y', 'w', 'Y'] if word == "DIN" else ['C', 'w', 'C'], False, y0=32)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ N03 stella grande che pulsa con i raggi
def star_poly(cx, cy, R, r, rot=0.0):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + rot + k * math.pi / 5
        rr = R if k % 2 == 0 else r
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def inside(px, py, poly):
    c = False
    n = len(poly)
    for k in range(n):
        x1, y1 = poly[k]; x2, y2 = poly[(k + 1) % n]
        if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1:
            c = not c
    return c


def n03():
    fr = []
    cx, cy = 8.0, 30.0
    for i in range(24):
        f = Frame()
        tw(f, i, n=14, seed=503)
        pulse = 0.5 + 0.5 * math.sin(2 * math.pi * i / 12)
        R = 7.4 + 0.6 * pulse
        # raggi lunghi alternati, sopra e sotto
        for k in range(8):
            a = math.pi / 2 * (k % 4) + (math.pi / 4 if k >= 4 else 0)
            on = (k + i // 3) % 2 == 0
            L = 18 + 10 * pulse if on else 12
            for s in range(9, int(L)):
                x = int(round(cx - 0.5 + math.cos(a) * s)); y = int(round(cy - 0.5 + math.sin(a) * s))
                f.px(x, y, scale_c(PAL['Y'], max(0.35, 1 - 0.8 * (s - 9) / (L - 9 + 0.1))))
        poly = star_poly(cx, cy, R, R * 0.45)
        for y in range(H):
            for x in range(W):
                if inside(x + 0.5, y + 0.5, poly):
                    d = dist(x, y, cx, cy)
                    f.px(x, y, 'w' if d < 2.2 + pulse else 'Y')
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ N04 ghirlanda con luci che girano e fiocco
def n04():
    fr = []
    cx, cy = 8.0, 26.0
    ring = [(x, y) for y in range(H) for x in range(W) if 3.6 <= dist(x, y, cx, cy) <= 7.9]
    lights = []
    for k in range(14):
        a = 2 * math.pi * k / 14
        lights.append((int(cx - 0.5 + math.cos(a) * 5.8 + 0.5), int(cy - 0.5 + math.sin(a) * 5.8 + 0.5)))
    rng = random.Random(504)
    flakes = [[rng.randrange(W), rng.randrange(H), rng.choice([1, 2])] for _ in range(14)]
    for i in range(28):
        f = Frame()
        for fl in flakes:
            p = (fl[0], (fl[1] + i * fl[2]) % H)
            if dist(p[0], p[1], cx, cy) > 8.2:
                f.px(p[0], p[1], GREY)
        for (x, y) in ring:
            f.px(x, y, 'G' if (x * 3 + y * 5) % 7 else DARKG)
        for k, (x, y) in enumerate(lights):
            if (k + i) % 4 != 3:
                f.px(x, y, ['R', 'Y', 'C', 'P', 'w'][(k + i // 2) % 5])
        # fiocco rosso in basso, con code che ondeggiano
        for (x, y) in [(5, 33), (6, 33), (6, 34), (7, 34), (8, 34), (9, 34), (9, 33), (10, 33),
                       (5, 35), (6, 35), (9, 35), (10, 35), (7, 35), (8, 35), (7, 33), (8, 33)]:
            f.px(x, y, 'R')
        sw = 1 if (i // 4) % 2 else 0
        for k in range(6):
            f.px(6 - k // 3 - sw * (k > 2), 36 + k, 'R'); f.px(9 + k // 3 + sw * (k > 2), 36 + k, 'R')
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ N05 omino di pan di zenzero che balla
GB = (200, 95, 20)


def ginger(f, x0, y0, up):
    for y in range(9):
        for x in range(16):
            if dist(x, y, 8.0, 4.6) <= 4.6:
                f.px(x0 + x, y0 + y, GB)
    f.px(x0 + 6, y0 + 3, 'K'); f.px(x0 + 9, y0 + 3, 'K')                  # occhi
    for x in (6, 7, 8, 9):
        f.px(x0 + x, y0 + 6, 'w')                                          # sorriso
    f.px(x0 + 5, y0 + 5, 'w'); f.px(x0 + 10, y0 + 5, 'w')
    for y in range(9, 22):
        for x in range(4, 12):
            f.px(x0 + x, y0 + y, GB)
    for y in (12, 16):
        f.px(x0 + 7, y0 + y, 'R'); f.px(x0 + 8, y0 + y, 'R'); f.px(x0 + 7, y0 + y + 1, 'R'); f.px(x0 + 8, y0 + y + 1, 'R')
    # braccia
    if up:
        for k in range(6):
            for t in (0, 1):
                f.px(x0 + 3 - k // 2, y0 + 10 - k + t, GB); f.px(x0 + 12 + k // 2, y0 + 10 - k + t, GB)
        f.px(x0 + 1, y0 + 6, 'w'); f.px(x0 + 14, y0 + 6, 'w')
    else:
        for x in range(0, 4):
            for t in (0, 1):
                f.px(x0 + x, y0 + 10 + t, GB); f.px(x0 + 15 - x, y0 + 10 + t, GB)
        f.px(x0 + 1, y0 + 10, 'w'); f.px(x0 + 1, y0 + 11, 'w'); f.px(x0 + 14, y0 + 10, 'w'); f.px(x0 + 14, y0 + 11, 'w')
    # gambe
    spread = 1 if up else 0
    for y in range(22, 30):
        for x in range(4 - spread * (y - 22) // 4, 7 - spread * (y - 22) // 4):
            f.px(x0 + x, y0 + y, GB)
        for x in range(9 + spread * (y - 22) // 4, 12 + spread * (y - 22) // 4):
            f.px(x0 + x, y0 + y, GB)
    for x in range(3, 7):
        f.px(x0 + x - spread * 2, y0 + 28, 'w')
    for x in range(9, 13):
        f.px(x0 + x + spread * 2, y0 + 28, 'w')


def n05():
    fr = []
    for i in range(24):
        f = Frame()
        tw(f, i, n=12, seed=505, region=(0, 0, W, 26))
        up = (i // 3) % 2 == 1
        jump = [0, 2, 3, 2, 0, 0][i % 6]
        ginger(f, 0, 28 - jump, up)
        for x in range(W):
            f.px(x, 63, GREY)
        if up:
            for (x, y) in [(1, 20), (14, 18), (3, 14), (12, 12)]:
                f.px(x, y, RAINBOW[(x + i) % len(RAINBOW)])
        fr.append(f)
    return fr, 120


# ------------------------------------------------------------------ N06 tazza di cioccolata calda col vapore
def n06():
    fr = []
    for i in range(24):
        f = Frame()
        tw(f, i, n=8, seed=506, region=(0, 0, W, 10))
        for k, x0 in enumerate((4.5, 7.5, 10.5)):                       # tre riccioli di vapore
            for y in range(12, 40):
                ph = (y + i * 2 + k * 7) / 5.0
                x = int(round(x0 + 1.4 * math.sin(ph)))
                fade = (y - 12) / 28.0
                if (y + i + k * 3) % 9 < 6:
                    f.px(x, y, scale_c((200, 200, 220), 0.35 + 0.65 * fade))
        for y in range(42, 58):                                          # tazza
            for x in range(2, 13):
                c = 'R'
                if y in (47, 48, 52, 53) and x % 3 == 1:
                    c = 'w'
                f.px(x, y, c)
        for x in range(3, 12):
            f.px(x, 42, (120, 50, 10))                                   # cioccolata
        for (x, y) in [(4, 41), (5, 41), (9, 41), (10, 41), (7, 41)]:
            f.px(x, y, 'w')                                              # marshmallow
        for y in range(45, 54):                                          # manico
            if y in (45, 53):
                f.px(13, y, 'R'); f.px(14, y, 'R')
            else:
                f.px(15, y, 'R')
        for x in range(0, 16):
            f.px(x, 58, 'Y' if x % 4 else 'w'); f.px(x, 59, (180, 120, 0))  # piattino
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ N07 caminetto acceso con le calze
BRICK = (200, 40, 20)
MORTAR = (90, 20, 10)


def n07():
    fr = []
    for i in range(24):
        rng = random.Random(2000 + i)
        f = Frame()
        tw(f, i, n=10, seed=507, region=(0, 0, W, 18))
        for y in range(22, 64):
            for x in range(W):
                opening = 3 <= x <= 12 and y >= 34
                if opening:
                    continue
                if y < 25:
                    f.px(x, y, 'w')                                      # mensola innevata
                else:
                    row = (y - 25) // 3
                    if (y - 25) % 3 == 2 or (x + (2 if row % 2 else 0)) % 5 == 0:
                        f.px(x, y, MORTAR)
                    else:
                        f.px(x, y, BRICK)
        # fuoco: tre fiamme che tremolano
        for cx, hb in ((5.5, 10), (8.0, 14), (10.5, 10)):
            flame(f, cx, 59, hb + rng.choice([-1, 0, 1, 2]), rng.choice([-1, 0, 1]) * 0.6, rng, wmax=2.2)
        for x in range(3, 13):
            f.px(x, 60, 'N'); f.px(x, 61, (120, 50, 0))                  # ceppi
        for x in range(4, 12, 2):
            if rng.random() < 0.6:
                f.px(x, 62, 'O')                                         # braci
        for (sx, c2) in ():                                              # (calze tolte: poco leggibili)
            for y in range(25, 33):
                for x in range(sx, sx + 4):
                    f.px(x, y, 'w' if y < 27 else ('R' if (y // 2) % 2 else c2))
            for x in range(sx, sx + 6 if sx == 1 else sx + 5):
                f.px(min(15, x), 33, 'R'); f.px(min(15, x), 34, 'R')
        # scintille che salgono
        for k in range(3):
            y = 34 - ((i * 2 + k * 9) % 14)
            f.px(6 + k * 2, y, 'Y') if y < 34 else None
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ N08 festoni di lampadine che ondeggiano
def n08():
    fr = []
    bases = [6, 20, 34, 48]
    cols = ['R', 'Y', 'G', 'B', 'P', 'C', 'O']
    for i in range(24):
        f = Frame()
        for si, b in enumerate(bases):
            sag = 4 + 1.5 * math.sin(2 * math.pi * (i / 24.0 + si * 0.25))
            ys = []
            for x in range(W):
                t = (x + 0.5) / W
                y = b + sag * 4 * t * (1 - t)
                ys.append(y)
                f.px(x, int(round(y)), DARKG)
            for k, x in enumerate(range(1, W, 3)):
                y = int(round(ys[x])) + 1
                c = cols[(k + si * 2) % len(cols)]
                on = (k + i + si) % 3 != 0
                col = PAL[c] if on else scale_c(PAL[c], 0.25)
                f.px(x, y, col); f.px(x, y + 1, col)
                if on:
                    f.px(x, y + 2, scale_c(PAL[c], 0.5))
        fr.append(f)
    return fr, 120


# ------------------------------------------------------------------ N09 Babbo grande che lancia regali
def n09():
    fr = []
    cols = [('R', 'Y'), ('B', 'w'), ('G', 'Y'), ('P', 'w'), ('O', 'w'), ('C', 'Y')]
    land = [(1, 57), (8, 57), (4, 50), (1, 43), (8, 50), (5, 43)]
    for i in range(48):
        f = Frame()
        throw = i % 8 < 2
        bled.babbo(f, 0, 0, left='giu', right='saluto' if throw else 'su', blink=(i % 16 == 12))
        for g in range(len(cols)):
            t0 = g * 8
            t = i - t0
            if t < 0:
                continue
            tx, ty = land[g]
            y = min(ty, 20 + t * t // 2 + t * 2)
            x = int(round(14 + (tx - 14) * min(1.0, (y - 20) / float(max(1, ty - 20)))))
            gc, rc = cols[g]
            spr = [r.replace('R', '#').replace('Y', '@').replace('#', gc).replace('@', rc) for r in GIFT]
            f.blit(spr, x, y)
        for x in range(W):
            f.px(x, 63, GREY) if (x + i) % 2 else f.px(x, 63, (110, 110, 130))
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ N10 spumante che stappa (Capodanno)
def bottle(f, x0, y0):
    for r in range(34):
        if r < 10:
            xs = range(6, 10)
        elif r < 14:
            half = 2 + (r - 9)
            xs = range(8 - half, 8 + half)
        else:
            xs = range(4, 12)
        for x in xs:
            c = (0, 140, 40)
            if r < 7:
                c = 'Y'
            elif 19 <= r <= 27 and 5 <= x <= 10:
                c = 'w' if r not in (22, 23) else 'R'
            elif x in (5,) and r > 14:
                c = (90, 230, 120)
            f.px(x0 + x - 8 + 8, y0 + r, c)


def n10():
    fr = []
    rng = random.Random(510)
    conf = [(rng.randrange(W), rng.randrange(-40, 0), rng.choice(['R', 'Y', 'G', 'C', 'P', 'w', 'B'])) for _ in range(30)]
    for i in range(46):
        f = Frame()
        shake = [0, 1, 0, -1][i % 4] if i < 14 else 0
        bottle(f, shake, 30)
        if i < 14:
            for x in range(6, 10):
                for y in (27, 28, 29):
                    f.px(x + shake, y, 'N')                              # tappo
            if i >= 8:
                for (x, y) in [(5, 26), (10, 26), (4, 28), (11, 28)]:
                    f.px(x + shake, y, 'w')                              # sta per saltare
        else:
            t = i - 14
            cy = 26 - t * 6
            if cy > -4:
                for x in range(6, 10):
                    f.px(x, cy, 'N'); f.px(x, cy + 1, 'N')
            # fontana di schiuma
            h = min(24, 4 + t * 3) if t < 14 else max(6, 24 - (t - 14) * 2)
            for k in range(h):
                y = 29 - k
                spread = 1 + k * 0.35
                for _ in range(2):
                    x = int(round(8 + (rng.random() * 2 - 1) * spread))
                    f.px(x, y, 'w' if rng.random() < 0.6 else 'Y')
            # coriandoli che cadono
            for (x, y0, c) in conf:
                y = y0 + t * 3
                if 0 <= y < 30:
                    f.px(x, y, c)
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ N11 orologio che arriva a mezzanotte (Capodanno)
def clock(f, minute_angle, flash=False):
    cx, cy = 8.0, 9.0
    for y in range(18):
        for x in range(W):
            d = dist(x, y, cx, cy)
            if 7.0 <= d <= 8.0:
                f.px(x, y, 'w' if flash else 'Y')
    for k in range(12):
        a = -math.pi / 2 + k * math.pi / 6
        f.px(int(cx - 0.5 + math.cos(a) * 5.8 + 0.5), int(cy - 0.5 + math.sin(a) * 5.8 + 0.5),
             'R' if k == 0 else 'C')
    for s in range(1, 6):                                                  # lancetta lunga
        f.px(int(round(cx - 0.5 + math.cos(minute_angle) * s)), int(round(cy - 0.5 + math.sin(minute_angle) * s)), 'w')
    ha = -math.pi / 2 - 0.05
    for s in range(1, 4):                                                  # lancetta corta
        f.px(int(round(cx - 0.5 + math.cos(ha) * s)), int(round(cy - 0.5 + math.sin(ha) * s)), 'w')
    f.px(7, 8, 'R'); f.px(8, 8, 'R'); f.px(7, 9, 'R'); f.px(8, 9, 'R')


def n11():
    fr = []
    steps = 20
    for i in range(steps):                                                 # 23:50 -> 24:00
        f = Frame()
        a = -math.pi / 2 - (math.pi / 3) * (1 - i / float(steps - 1))
        clock(f, a)
        n = 10 - i // 2                                                    # conto alla rovescia 10..1
        vword(f, str(n), 'C' if i % 2 == 0 else 'w', True, y0=30 if n < 10 else 26)
        fr.append(f)
    fw = [(8, 30, 'R', 0), (4, 22, 'Y', 3), (11, 40, 'C', 5), (5, 50, 'G', 8), (10, 26, 'P', 11),
          (6, 56, 'Y', 14), (9, 36, 'w', 17)]
    for t in range(28):
        f = Frame()
        clock(f, -math.pi / 2, flash=t % 2 == 0)
        for (cx, cy, c, t0) in fw:
            burst(f, cx, cy, c, t - t0, T=12, n=12)
        if t >= 8:
            vword(f, "2027", lambda k: ['Y', 'w', 'C', 'w'][(k + t // 2) % 4], False, shown=min(4, (t - 8) // 2 + 1),
                  y0=24)
        fr.append(f)
    return fr, 120


SCENES = [
    ("N01_candela", n01, "06_Decorazioni_inverno"),
    ("N02_campana_din_don", n02, "06_Decorazioni_inverno"),
    ("N03_stella_grande_raggi", n03, "06_Decorazioni_inverno"),
    ("N04_ghirlanda_luci", n04, "06_Decorazioni_inverno"),
    ("N05_omino_pan_di_zenzero", n05, "06_Decorazioni_inverno"),
    ("N06_tazza_cioccolata", n06, "06_Decorazioni_inverno"),
    ("N07_caminetto_acceso", n07, "06_Decorazioni_inverno"),
    ("N08_festoni_lampadine", n08, "06_Decorazioni_inverno"),
    ("N09_babbo_lancia_regali", n09, "01_Babbo_Natale"),
    ("N10_spumante_stappa", n10, "04_Capodanno"),
    ("N11_orologio_mezzanotte", n11, "04_Capodanno"),
]
