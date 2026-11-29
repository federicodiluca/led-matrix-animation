#!/usr/bin/env python3
"""Varianti creative verticali 16x64, massimo 48 fotogrammi ciascuna."""
import math
import random
import vled
from vled import (W, H, Frame, PAL, scale_c, tw, vword, glyph, scale_spr, rope, climber, befana, burst, rocket,
                  GIFT, STAR5, RAINBOW)

GROUND = (110, 110, 130)


def flash_cols(a, b, i, k, every=4):
    return a if (k + i // every) % 2 == 0 else b


# ------------------------------------------------------------------ C01 / C02: personaggio in cima + scritta sotto
def top_and_word(spr_fn, sx, rope_x, h, word, colfn, seed):
    fr = []
    i = 0
    for y in range(H, -1, -4):                       # sale veloce
        f = Frame(); tw(f, i, seed=seed); rope(f, rope_x)
        f.blit(spr_fn(i), sx, y)
        fr.append(f); i += 1
    n = len(word)
    y0 = h + 1 + (H - h - 1 - (n * 9 - 2)) // 2
    k = 0
    while len(fr) < 46:
        f = Frame(); tw(f, i, seed=seed)
        f.blit(spr_fn(k // 2), sx, 0)                # in cima si agita
        shown = min(n, k // 2 + 1)
        vword(f, word, lambda j: colfn(j, k), False, shown=shown, y0=y0)
        fr.append(f); i += 1; k += 1
    return fr, 100


def c01():
    return top_and_word(climber, 3, 7, 12, "NATALE", lambda j, k: flash_cols('R', 'G', k, j), 101)


def c02():
    return top_and_word(vled.befana, 2, 6, 15, "FESTE", lambda j, k: RAINBOW[(j + k // 3) % len(RAINBOW)], 102)


# ------------------------------------------------------------------ C03: fuochi sopra, 2027 sotto
def c03():
    fw = [(5, 10, 'R', 0), (11, 18, 'C', 5), (4, 22, 'Y', 10), (10, 8, 'P', 15), (6, 14, 'G', 20),
          (11, 22, 'B', 25), (5, 9, 'Y', 30), (10, 16, 'R', 35)]
    fr = []
    for i in range(48):
        f = Frame()
        for (cx, cy, c, t0) in fw:
            burst(f, cx, cy, c, i - t0, T=12, n=10)
        if i >= 6:
            vword(f, "2027", lambda k: ['Y', 'w', 'C', 'w'][(k + i // 3) % 4], False, shown=min(4, (i - 6) // 2 + 1),
                  y0=29)
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ C04: conto alla rovescia 3 2 1 + fuochi
def c04():
    fr = []
    cols = {'3': 'C', '2': 'Y', '1': 'R'}
    for d in "321":
        g = scale_spr(vled.FONT[d], 3, 3)          # 15 x 21
        for k in range(10):
            f = Frame()
            if k < 8 or k % 2 == 0:
                c = PAL[cols[d]] if k < 6 else PAL['w']
                for j, row in enumerate(g):
                    for x, b in enumerate(row):
                        if b == '#':
                            f.px(x, 21 + j, c)
            # puntini che si accendono in alto e in basso: avanzamento del secondo
            for p in range(k + 1):
                f.px(3 + p, 10, 'w'); f.px(3 + p, 53, 'w')
            fr.append(f)
    fw = [(8, 32, 'R', 0), (4, 14, 'Y', 2), (11, 50, 'C', 3), (8, 20, 'G', 6), (5, 42, 'P', 8)]
    for i in range(18):
        f = Frame()
        if i < 2:
            for y in range(H):
                for x in range(W):
                    f.px(x, y, (90, 90, 90) if i == 0 else (40, 40, 40))
        for (cx, cy, c, t0) in fw:
            burst(f, cx, cy, c, i - t0, T=12, n=12)
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ C05: Babbo che si cala nel camino
BRICK = (200, 40, 20)
MORTAR = (90, 20, 10)


def chimney(f):
    for y in range(46, H):
        for x in range(2, 14):
            if y < 48:
                f.px(x, y, 'w')                       # neve sul camino
            else:
                row = (y - 48) // 3
                if (y - 48) % 3 == 2 or (x + (2 if row % 2 else 0)) % 5 == 0:
                    f.px(x, y, MORTAR)
                else:
                    f.px(x, y, BRICK)
    f.px(1, 46, 'w'); f.px(14, 46, 'w')


def c05():
    fr = []
    i = 0
    for y in range(-12, 47, 3):                      # scende sulla corda
        f = Frame(); tw(f, i, seed=105, region=(0, 0, W, 40)); rope(f, 7)
        f.blit(climber(i), 3, y)
        chimney(f)
        fr.append(f); i += 1
    for k in range(10):                               # sbuffi di fumo / stelline
        f = Frame(); tw(f, i, seed=105, region=(0, 0, W, 40))
        chimney(f)
        rng = random.Random(700 + k)
        for _ in range(3 + k):
            f.px(rng.randrange(4, 12), 44 - rng.randrange(0, 3 + k * 2), rng.choice([(200, 200, 200), 'Y', 'w']))
        fr.append(f); i += 1
    # esce un regalo che salta e ricade
    jump = [0, 5, 9, 12, 14, 15, 14, 12, 9, 5, 0]
    for k, up in enumerate(jump):
        f = Frame(); tw(f, i, seed=105, region=(0, 0, W, 40))
        f.blit(GIFT, 4, 40 - up)
        chimney(f)
        if up >= 12:
            f.px(2, 30, 'Y'); f.px(13, 28, 'w'); f.px(1, 24, 'C'); f.px(14, 22, 'P')
        fr.append(f); i += 1
    return fr, 100


# ------------------------------------------------------------------ C06: bastoncino di zucchero a strisce che scorrono
def cane_mask():
    m = set()
    cx, cy, ro, ri = 7.5, 12.0, 6.6, 2.4
    for y in range(H):
        for x in range(W):
            px, py = x + 0.5, y + 0.5
            d = math.hypot(px - cx, py - cy)
            if py <= cy and ri <= d <= ro:
                m.add((x, y))
            if py > cy and cx + ri <= px <= cx + ro and py <= 62:
                m.add((x, y))
            if py > cy and cx - ro <= px <= cx - ri and py <= 18:
                m.add((x, y))
    return m


def c06():
    m = cane_mask()
    fr = []
    for i in range(24):
        f = Frame()
        tw(f, i, n=10, seed=106, region=(0, 20, 8, 44))
        for (x, y) in m:
            red = ((x + y - i) // 3) % 2 == 0
            f.px(x, y, 'R' if red else 'w')
        # fiocco verde con nodo
        for (x, y) in [(10, 30), (11, 30), (12, 30), (13, 30), (14, 29), (15, 28), (14, 31), (15, 32),
                       (9, 29), (8, 28), (9, 31), (8, 32)]:
            f.px(x, y, 'G')
        f.px(11, 30, 'Y') if (i // 4) % 2 else None
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ C07: pallina che oscilla
def c07():
    fr = []
    L = 36
    rng = random.Random(107)
    flakes = [[rng.randrange(W), rng.randrange(H), rng.choice([1, 2])] for _ in range(14)]
    for i in range(32):
        f = Frame()
        for fl in flakes:
            f.px(fl[0], (fl[1] + i * fl[2]) % H, (150, 150, 180))
        a = 0.06 * math.sin(2 * math.pi * i / 32)
        bx = 8 + L * math.sin(a)
        by = L * math.cos(a)
        for t in range(int(by) - 7):
            f.px(int(round(8 + t * math.sin(a))), t, (200, 160, 0))
        cx, cy = bx, by + 1
        for y in range(int(cy) - 8, int(cy) + 9):
            for x in range(W):
                d = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
                if d <= 7.2:
                    c = 'R'
                    if abs((y + 0.5) - cy) < 1.2:
                        c = 'Y'                       # fascia dorata
                    f.px(x, y, c)
        # riflesso che gira
        hx = int(round(cx - 3 + 2 * math.cos(2 * math.pi * i / 16)))
        f.px(hx, int(cy) - 4, 'w'); f.px(hx + 1, int(cy) - 4, 'w'); f.px(hx, int(cy) - 3, 'w')
        # cappuccio
        for x in range(int(round(cx)) - 2, int(round(cx)) + 2):
            f.px(x, int(cy) - 8, 'Y'); f.px(x, int(cy) - 9, 'Y')
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ C08: Rudolph, la renna dal naso rosso
RUDOLPH = [
    "N..N........N..N",
    "N..N........N..N",
    "NNNN........NNNN",
    ".NN..........NN.",
    "..N..........N..",
    "..NN........NN..",
    "...N........N...",
    "...NNNNNNNNNN...",
    "OO.NNNNNNNNNN.OO",
    ".OONNNNNNNNNNOO.",
    "...NNNNNNNNNN...",
    "...NWWNNNNWWN...",
    "...NWKNNNNWKN...",
    "...NNNNNNNNNN...",
    "....NNNNNNNN....",
    "....NNNNNNNN....",
    "....NSSSSSSN....",
    ".....SSSSSS.....",
    "....SS....SS....",
    "....S......S....",
    "....S......S....",
    ".....S....S.....",
    "......SSSS......",
    ".....NNNNNN.....",
    "....GGGGGGGG....",
    "....GGGYYGGG....",
    ".......YY.......",
]


def c08():
    fr = []
    y0 = 14
    rng = random.Random(108)
    flakes = [[rng.randrange(W), rng.randrange(H), rng.choice([1, 2])] for _ in range(12)]
    for i in range(24):
        f = Frame()
        for fl in flakes:
            f.px(fl[0], (fl[1] + i * fl[2]) % H, (150, 150, 180))
        f.blit(RUDOLPH, 0, y0)
        if i in (10, 11):                             # occhiolino
            for x in (4, 5, 10, 11):
                f.px(x, y0 + 11, 'N'); f.px(x, y0 + 12, 'N')
        on = (i // 3) % 2 == 0
        nose = PAL['R'] if on else (110, 0, 0)
        for (x, y) in [(6, 18), (7, 18), (8, 18), (9, 18), (5, 19), (6, 19), (7, 19), (8, 19), (9, 19), (10, 19),
                       (5, 20), (6, 20), (7, 20), (8, 20), (9, 20), (10, 20), (6, 21), (7, 21), (8, 21), (9, 21)]:
            f.px(x, y0 + y, nose)
        if on:
            f.px(6, y0 + 19, 'w')
            for (x, y) in [(3, 19), (12, 19), (7, 16), (8, 16)]:
                f.px(x, y0 + y, (120, 0, 0))
        for x in range(W):
            f.px(x, 62, GROUND); f.px(x, 63, GROUND)
        fr.append(f)
    return fr, 120


# ------------------------------------------------------------------ C09: calza della Befana che si riempie
def stocking_mask():
    body, cuff = set(), set()
    for y in range(18, 22):
        for x in range(1, 11):
            cuff.add((x, y))
    for y in range(22, 50):
        for x in range(2, 10):
            body.add((x, y))
    for y in range(44, 56):
        x1 = 9 + min(5, (y - 44) + 1)
        x0 = 2 if y < 53 else 3 + (y - 53)
        for x in range(x0, min(x1, 15) + 1):
            body.add((x, y))
    return body, cuff


def c09():
    body, cuff = stocking_mask()
    fr = []
    sweets = []
    rng = random.Random(109)
    for k in range(9):
        sweets.append((rng.randrange(3, 9), k * 4, rng.choice(['Y', 'C', 'P', 'G', 'O', 'V'])))
    for i in range(48):
        f = Frame()
        tw(f, i, n=8, seed=109, region=(0, 0, W, 16))
        for y in range(0, 18):
            f.px(6, y, (200, 160, 0))                 # filo
        for (x, y) in body:
            stripe = (y - 22) % 8 in (5, 6)
            f.px(x, y, 'G' if stripe else 'R')
        for (x, y) in cuff:
            f.px(x, y, 'w')
        # dolcetti che cadono dentro
        for (x, t0, c) in sweets:
            t = i - t0
            if 0 <= t:
                y = -2 + t * 5
                if y < 18:
                    f.px(x, y, c); f.px(x + 1, y, c); f.px(x, y + 1, c); f.px(x + 1, y + 1, c)
        if i >= 40:
            rng2 = random.Random(i)
            for _ in range(6):
                f.px(rng2.randrange(W), rng2.randrange(10, 24), rng2.choice(['w', 'Y', 'C']))
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ C10: fiocco di neve gigante che cresce e brilla
def c10():
    fr = []
    cx, cy = 7.5, 30.5
    rng = random.Random(110)
    flakes = [[rng.randrange(W), rng.randrange(H), rng.choice([1, 2])] for _ in range(14)]
    seq = list(range(1, 9)) + [8] * 12 + list(range(8, 0, -1))
    for i, r in enumerate(seq):
        f = Frame()
        for fl in flakes:
            f.px(fl[0], (fl[1] + i * fl[2]) % H, (120, 120, 160))
        col = PAL['C'] if (i // 2) % 2 == 0 or r < 8 else PAL['w']
        for k in range(6):
            a = math.pi / 2 + k * math.pi / 3
            for s in range(r + 1):
                f.px(int(round(cx + math.cos(a) * s)), int(round(cy - math.sin(a) * s * 1.0)), col)
            if r >= 5:                                # rametti
                for side in (-1, 1):
                    b = a + side * math.pi / 4
                    bx0, by0 = cx + math.cos(a) * 4, cy - math.sin(a) * 4
                    for s in range(1, 3):
                        f.px(int(round(bx0 + math.cos(b) * s)), int(round(by0 - math.sin(b) * s)), col)
        f.px(7, 30, 'w'); f.px(8, 30, 'w'); f.px(7, 31, 'w'); f.px(8, 31, 'w')
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ C11: pioggia di luci colorate
def c11():
    fr = []
    rng = random.Random(111)
    drops = [(x, rng.randrange(80), rng.choice(['R', 'Y', 'G', 'C', 'B', 'P', 'V', 'w'])) for x in range(0, W, 2)]
    drops += [(x, rng.randrange(80), rng.choice(['R', 'Y', 'G', 'C', 'P'])) for x in range(1, W, 4)]
    for i in range(40):
        f = Frame()
        for (x, ph, c) in drops:
            y = (ph + 2 * i) % 80 - 8
            base = PAL[c]
            for t, k in enumerate((1.0, 0.45, 0.2, 0.08)):
                f.px(x, y - t * 2, scale_c(base, k)); f.px(x, y - t * 2 - 1, scale_c(base, k * 0.7))
        fr.append(f)
    return fr, 80


# ------------------------------------------------------------------ C12: Babbo col paracadute
CANOPY = [
    "....RRRRRRRR....",
    "..RRWWRRRRWWRR..",
    ".RRRWWRRRRWWRRR.",
    "RRRRWWRRRRWWRRRR",
    "R..R..R..R..R..R",
]


def c12():
    fr = []
    land = 50
    ys = list(range(-30, land + 1, 3))
    i = 0
    for y in ys:
        f = Frame(); tw(f, i, seed=112)
        sway = int(round(1.5 * math.sin(i / 3.0)))
        f.blit(CANOPY, sway, y)
        for t in range(5, 9):                         # fili
            f.px(3 + sway + (t - 5), y + t, (180, 180, 180))
            f.px(12 + sway - (t - 5), y + t, (180, 180, 180))
        f.blit(climber(0), 3 + sway, y + 9)
        for x in range(W):
            f.px(x, 62, GROUND); f.px(x, 63, GROUND)
        fr.append(f); i += 1
    # atterrato: il paracadute si affloscia, lui saluta, HO
    for k in range(48 - len(fr)):
        f = Frame(); tw(f, i, seed=112)
        f.blit(climber(k // 2), 3, land + 0)
        for x in range(0, W, 1):
            if x < 3 or x > 12:
                f.px(x, 61, 'R' if x % 3 else 'w')
        for x in range(W):
            f.px(x, 62, GROUND); f.px(x, 63, GROUND)
        if k >= 3:
            vword(f, "HO", lambda j: ['R', 'G'][(j + k // 3) % 2], True, shown=min(2, (k - 3) // 3 + 1), y0=10)
        fr.append(f); i += 1
    return fr, 100


# ------------------------------------------------------------------ C13: AUGURI a lettere che cadono e si impilano
def c13():
    word = "AUGURI"
    fr = []
    n = len(word)
    y0 = (H - (n * 9 - 2)) // 2
    targets = [y0 + k * 9 for k in range(n)]
    order = list(range(n - 1, -1, -1))               # prima l'ultima lettera (in basso)
    per = 5
    for i in range(n * per + 18):
        f = Frame()
        tw(f, i, n=6, seed=113, region=(0, 0, 2, H)); tw(f, i, n=6, seed=114, region=(14, 0, 2, H))
        for oi, k in enumerate(order):
            t = i - oi * per
            if t < 0:
                continue
            y = min(targets[k], -7 + t * 14)
            g = glyph(word[k], False)
            c = PAL[RAINBOW[(k + (i // 3 if i >= n * per else 0)) % len(RAINBOW)]]
            for j, row in enumerate(g):
                for x, b in enumerate(row):
                    if b == '#':
                        f.px(3 + x, y + j, c)
        if i >= n * per:
            rng = random.Random(i)
            for _ in range(5):
                f.px(rng.choice([0, 1, 14, 15]), rng.randrange(H), rng.choice(['w', 'Y', 'C', 'P']))
        fr.append(f)
    return fr, 100


SCENES = [
    ("C01_babbo_in_cima_natale", c01),
    ("C02_befana_in_cima_feste", c02),
    ("C03_fuochi_e_2027", c03),
    ("C04_conto_alla_rovescia", c04),
    ("C05_babbo_nel_camino", c05),
    ("C06_bastoncino_zucchero", c06),
    ("C07_pallina_che_oscilla", c07),
    ("C08_rudolph_naso_rosso", c08),
    ("C09_calza_befana", c09),
    ("C10_fiocco_di_neve", c10),
    ("C11_pioggia_di_luci", c11),
    ("C12_babbo_paracadute", c12),
    ("C13_auguri_che_cadono", c13),
]
