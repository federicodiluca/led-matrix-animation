#!/usr/bin/env python3
"""Varianti dell'albero grande, con piu' movimento. Verticali 16x64, max 48 fotogrammi."""
import math
import random
import colorsys
import vled
from vled import W, H, Frame, PAL, tw, scale_spr, GIFT, STAR5, RAINBOW

TIERS = [(8, 18, 0.5, 4.0), (15, 30, 2.0, 6.0), (26, 42, 3.0, 7.5), (38, 53, 4.0, 8.0)]
GREEN = PAL['G']
DARKG = (0, 120, 30)
TRUNK = PAL['N']
LCOLS = ['R', 'Y', 'B', 'P', 'C', 'w']


def tree_mask(sway=0.0, scale=1.0, base=53):
    """insieme dei pixel verdi; sway sposta la punta (vento), scale rimpicciolisce (crescita)"""
    g = set()
    for (ys, ye, a, b) in TIERS:
        for y in range(ys, ye):
            w = a + (b - a) * (y - ys) / (ye - ys - 1)
            yy = base - (53 - y) * scale
            ww = w * scale
            sh = sway * (53 - y) / 45.0
            for x in range(W):
                if abs(x + 0.5 - 8 - sh) <= ww:
                    g.add((x, int(round(yy))))
    return g


GL = sorted(tree_mask())
TOPS = [(ys, ye) for (ys, ye, a, b) in TIERS]


def trunk(f, y0=53, h=4):
    for y in range(y0, y0 + h):
        for x in range(6, 10):
            f.px(x, y, TRUNK)


def star(f, i, y=3, x=6):
    f.blit([r.replace('Y', 'Y' if (i // 2) % 2 == 0 else 'w') for r in STAR5], x, y)


def gifts(f):
    f.blit(GIFT, 0, 57)
    f.blit([r.replace('R', 'B').replace('Y', 'w') for r in GIFT], 9, 57)


def snow(f, i, flakes, avoid=()):
    for fl in flakes:
        p = (fl[0], (fl[1] + i * fl[2]) % H)
        if p not in avoid:
            f.px(p[0], p[1], (150, 150, 180))


def mkflakes(seed, n=16):
    rng = random.Random(seed)
    return [[rng.randrange(W), rng.randrange(H), rng.choice([1, 2])] for _ in range(n)]


# ------------------------------------------------------------------ A1: l'albero si costruisce e si accende
def a1():
    fr = []
    tiers_px = []
    for (ys, ye, a, b) in TIERS:
        s = set()
        for y in range(ys, ye):
            w = a + (b - a) * (y - ys) / (ye - ys - 1)
            for x in range(W):
                if abs(x + 0.5 - 8) <= w:
                    s.add((x, y))
        tiers_px.append(s)
    lights = random.Random(8).sample(GL, 26)
    for i in range(48):
        f = Frame()
        tw(f, i, n=8, seed=301, region=(0, 0, W, 8))
        if i >= 0:
            trunk(f)
        built = min(4, i // 5)                          # un piano ogni 5 fotogrammi, dal basso
        for k in range(built):
            for (x, y) in tiers_px[3 - k]:
                f.px(x, y, GREEN)
        if i < 20:                                      # piano che sta scendendo in posizione
            k = built
            drop = (5 - i % 5) * 4
            for (x, y) in tiers_px[3 - k]:
                f.px(x, y - drop, GREEN)
        if i >= 22:                                     # luci che si accendono una a una
            n_on = min(len(lights), (i - 22) * 2)
            for li, (x, y) in enumerate(lights[:n_on]):
                if (li + i // 2) % 4 != 0:
                    f.px(x, y, LCOLS[li % len(LCOLS)])
        if i >= 36:
            sy = max(3, -6 + (i - 36) * 3)              # la stella cala in cima
            star(f, i, sy)
            if sy == 3 and i % 2 == 0:
                for (x, y) in [(3, 2), (12, 4), (2, 7), (13, 1)]:
                    f.px(x, y, 'w')
        if i >= 40:
            gifts(f)
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ A2: festone a spirale che sale
def a2():
    fr = []
    flakes = mkflakes(302)
    G = set(GL)
    for i in range(24):
        f = Frame()
        snow(f, i, flakes, G)
        for (x, y) in GL:
            v = (y - x + i) % 12
            if v == 0:
                f.px(x, y, 'Y')                                  # festone dorato che sale a spirale
            elif v == 6 and (x + i) % 3 == 0:
                f.px(x, y, 'R')                                  # palline rosse tra un giro e l'altro
            else:
                f.px(x, y, GREEN)
        trunk(f); star(f, i); gifts(f)
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ A3: l'albero cresce da piantina
def a3():
    fr = []
    lights = random.Random(9).sample(GL, 24)
    flakes = mkflakes(303, 12)
    for i in range(44):
        f = Frame()
        sc = min(1.0, 0.12 + i * 0.035)
        g = tree_mask(scale=sc)
        snow(f, i, flakes, g)
        for (x, y) in g:
            f.px(x, y, GREEN)
        trunk(f, 53, max(1, int(4 * sc)))
        if sc >= 1.0:
            k = i - 26
            for li, (x, y) in enumerate(lights[:k * 3]):
                if (li + i // 2) % 3:
                    f.px(x, y, LCOLS[li % len(LCOLS)])
            star(f, i)
        else:
            top = int(round(53 - 45 * sc))
            f.px(8, top - 1, 'Y')                        # gemma in punta
        for x in range(W):
            f.px(x, 57, (110, 110, 130))
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ A4: albero arcobaleno (onda di colore che sale)
def a4():
    fr = []
    for i in range(32):
        f = Frame()
        for (x, y) in GL:
            h = ((y - i * 2) / 64.0) % 1.0
            r, g, b = colorsys.hsv_to_rgb(h, 1.0, 1.0)
            f.px(x, y, (int(r * 255), int(g * 255), int(b * 255)))
        trunk(f)
        star(f, i)
        fr.append(f)
    return fr, 80


# ------------------------------------------------------------------ A5: albero nel vento che ondeggia, neve di traverso
def a5():
    fr = []
    lights_rel = random.Random(10).sample(GL, 22)
    rng = random.Random(305)
    flakes = [[rng.randrange(W), rng.randrange(H)] for _ in range(20)]
    for i in range(32):
        f = Frame()
        sway = 2.6 * math.sin(2 * math.pi * i / 32)
        g = tree_mask(sway=sway)
        for fl in flakes:
            x = (fl[0] + i) % W
            y = (fl[1] + i * 2) % H
            if (x, y) not in g:
                f.px(x, y, (160, 160, 190))
        for (x, y) in g:
            f.px(x, y, GREEN)
        for li, (x, y) in enumerate(lights_rel):
            sh = sway * (53 - y) / 45.0
            xx = int(round(x + sh))
            if (xx, y) in g and (li + i // 2) % 3:
                f.px(xx, y, LCOLS[li % len(LCOLS)])
        trunk(f)
        star(f, i, 3, 6 + int(round(sway)))
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ A6: luci a onde dall'alto in basso (effetto discoteca)
def a6():
    fr = []
    for i in range(24):
        f = Frame()
        band = (i * 3) % 48
        for (x, y) in GL:
            d = (y - 8 - band) % 48
            if d < 3:
                f.px(x, y, ['R', 'Y', 'C', 'P'][(i // 6) % 4])
            elif (x + y) % 4 == 0:
                f.px(x, y, LCOLS[(x + y + i) % len(LCOLS)])
            else:
                f.px(x, y, DARKG)
        trunk(f); star(f, i); gifts(f)
        fr.append(f)
    return fr, 90


# ------------------------------------------------------------------ A7: albero solo contorno (consuma poco), luci che corrono sul bordo
def a7():
    G = set(GL)
    edge = [(x, y) for (x, y) in GL if any((x + dx, y + dy) not in G for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    edge.sort(key=lambda p: (p[1], p[0]))
    left = sorted([p for p in edge if p[0] < 8], key=lambda p: p[1])
    right = sorted([p for p in edge if p[0] >= 8], key=lambda p: p[1])
    fr = []
    flakes = mkflakes(307, 12)
    for i in range(24):
        f = Frame()
        snow(f, i, flakes, G)
        for (x, y) in edge:
            f.px(x, y, GREEN)
        for seq in (left, right):
            for k, (x, y) in enumerate(seq):
                if (k - i) % 6 == 0:
                    f.px(x, y, LCOLS[(k // 6) % len(LCOLS)])
        trunk(f); star(f, i)
        fr.append(f)
    return fr, 90


# ------------------------------------------------------------------ A8: neve che si posa sui rami
def a8():
    fr = []
    lights = random.Random(11).sample(GL, 20)
    G = set(GL)
    # pixel "di cima" di ogni colonna per ogni piano: dove la neve si posa
    rest = [(x, y) for (x, y) in GL if (x, y - 1) not in G]
    rng = random.Random(308)
    order = rest[:]
    rng.shuffle(order)
    flakes = mkflakes(318, 14)
    for i in range(40):
        f = Frame()
        snow(f, i, flakes, G)
        for (x, y) in GL:
            f.px(x, y, GREEN)
        for li, (x, y) in enumerate(lights):
            if (li + i // 2) % 3:
                f.px(x, y, LCOLS[li % len(LCOLS)])
        settled = order[:min(len(order), i * 2)]
        for (x, y) in settled:
            f.px(x, y, 'w')
        trunk(f); star(f, i)
        for x in range(W):
            f.px(x, 57, (200, 200, 220) if i > 20 else (110, 110, 130))
        fr.append(f)
    return fr, 110


SCENES = [
    ("A01_albero_si_costruisce", a1),
    ("A02_albero_festone_spirale", a2),
    ("A03_albero_che_cresce", a3),
    ("A04_albero_arcobaleno", a4),
    ("A05_albero_nel_vento", a5),
    ("A06_albero_luci_a_onde", a6),
    ("A07_albero_contorno", a7),
    ("A08_albero_neve_sui_rami", a8),
]
