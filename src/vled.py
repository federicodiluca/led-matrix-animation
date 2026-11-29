#!/usr/bin/env python3
"""Animazioni VERTICALI 16 x 64 (rete appesa con il lato lungo in verticale: 1,6 m di larghezza, 6,4 m di altezza)."""
import math
import random
import led

led.W, led.H = 16, 64
W, H = 16, 64
from led import (Frame, PAL, FONT, compose, scale_c, TREE, GIFT, STAR5, SNOWMAN, SANTA_BIG, ARM_A, ARM_B,
                 climber, train_small, RAINBOW)

ALL = (0, 0, W, H)


def tw(f, i, n=10, seed=1, region=ALL):
    led.twinkle(f, i, n=n, seed=seed, region=region)


def scale_spr(spr, sx, sy):
    out = []
    for row in spr:
        r = ''.join(ch * sx for ch in row)
        out += [r] * sy
    return out


# ------------------------------------------------------------- testo verticale (lettere impilate)
def glyph(ch, big):
    g = FONT[ch]
    return scale_spr(g, 2, 2 if big else 1)


def vword(f, word, colors, big=False, shown=None, y0=None, hide=()):
    pitch = 16 if big else 9
    gh = 14 if big else 7
    n = len(word)
    total = n * pitch - (pitch - gh)
    y = (H - total) // 2 if y0 is None else y0
    for k, ch in enumerate(word):
        if shown is not None and k >= shown:
            break
        if k in hide:
            y += pitch
            continue
        g = glyph(ch, big)
        c = colors(k) if callable(colors) else (colors[k % len(colors)] if isinstance(colors, list) else colors)
        x = (W - len(g[0])) // 2
        for j, row in enumerate(g):
            for i2, b in enumerate(row):
                if b == '#':
                    f.px(x + i2, y + j, c)
        y += pitch


def text_seg(word, big, colfn, n_hold, seed, step=2, sparkle=True):
    fr = []
    n = len(word)
    for i in range(n * step + n_hold):
        f = Frame()
        tw(f, i, n=8, seed=seed)
        shown = i // step + 1
        vword(f, word, lambda k: colfn(k, i), big, shown=min(n, shown))
        fr.append(f)
    return fr


# ------------------------------------------------------------- personaggi che scalano
def rope(f, x):
    for y in range(H):
        f.px(x, y, 'Y' if y % 3 == 0 else (150, 90, 0))


BEFANA = [
    "....V.......",
    "...VVV....Y.",
    "...VYV...YYY",
    "..VVVVV..YYY",
    "VVVVVVVVV.N.",
    ".WSSSSSW..N.",
    ".WSKSKSW..N.",
    ".WSSSSSW..N.",
    "..SSSSS...N.",
    ".RRRRRRR..N.",
    ".BBBBBBB..N.",
    ".GGPGGGG..N.",
    "GGGGGGYGG.N.",
    "GYGGGGGGG.N.",
    "..N...N.....",
]


def befana(frame_idx):
    g = [list(r) for r in BEFANA]
    if frame_idx % 2 == 0:
        g[4][0] = 'S'
        for y in range(5, 10):
            g[y][0] = 'B'
        g[10][8] = 'B'; g[11][8] = 'B'; g[12][8] = 'S'
        g[14][2] = '.'
    else:
        g[4][8] = 'S'
        for y in range(5, 10):
            g[y][8] = 'B'
        g[10][0] = 'B'; g[11][0] = 'B'; g[12][0] = 'S'
        g[14][6] = '.'
    return [''.join(r) for r in g]


def climb_seg(spr_fn, sx, rope_x, h, seed):
    """si arrampica sul muro (senza corda), saluta in cima, scende volando con una scia di stelline"""
    fr = []
    i = 0
    ys = list(range(H, -1, -3))           # salita 3 px per fotogramma
    for y in ys:
        f = Frame(); tw(f, i, seed=seed)
        f.blit(spr_fn(i), sx, y)
        fr.append(f); i += 1
    for k in range(6):                     # in cima: si agita e brillano stelline
        f = Frame(); tw(f, i, seed=seed)
        f.blit(spr_fn(k), sx, 0 if k % 4 < 2 else 1)
        rng = random.Random(500 + k)
        for _ in range(4):
            f.px(rng.randrange(W), rng.randrange(h + 1, h + 8), rng.choice(['w', 'Y', 'C']))
        fr.append(f); i += 1
    for y in range(1, H + 1, 5):           # discesa: scivola giu' veloce
        f = Frame(); tw(f, i, seed=seed)
        f.blit(spr_fn(0), sx, y)
        rng = random.Random(800 + y)
        for _ in range(5):
            f.px(rng.randrange(2, 14), y - rng.randrange(1, 10), rng.choice(['w', 'Y', 'C', 'P']))
        fr.append(f); i += 1
    for k in range(2):
        f = Frame(); tw(f, i, seed=seed)
        fr.append(f); i += 1
    return fr


def seg_babbo():
    fr = climb_seg(climber, 3, 7, 12, seed=61)
    fr += text_seg("BUON", True, lambda k, i: 'R' if (k + i // 4) % 2 == 0 else 'w', 10, seed=62)
    fr += text_seg("NATALE", False, lambda k, i: 'R' if (k + i // 4) % 2 == 0 else 'G', 16, seed=63)
    return fr


def seg_befana():
    fr = climb_seg(befana, 2, 6, 15, seed=71)
    fr += text_seg("BUONE", False, lambda k, i: RAINBOW[(k + i // 3) % len(RAINBOW)], 12, seed=72)
    fr += text_seg("FESTE", False, lambda k, i: RAINBOW[(k + 4 + i // 3) % len(RAINBOW)], 16, seed=73)
    return fr


# ------------------------------------------------------------- fuochi d'artificio verticali
def burst(f, cx, cy, color, t, T=14, n=12):
    if t < 0 or t >= T:
        return
    c = PAL[color]
    fade = 1 - t / T
    r = 1 + t * 0.55
    if t == 0:
        f.px(cx, cy, (255, 255, 255))
    for k in range(n):
        a = 2 * math.pi * k / n
        f.px(int(round(cx + math.cos(a) * r)), int(round(cy + math.sin(a) * r)), scale_c(c, 0.6 + 0.4 * fade))
    if t >= 3:
        for k in range(6):
            a = 2 * math.pi * (k + 0.5) / 6
            f.px(int(round(cx + math.cos(a) * r * 0.5)), int(round(cy + math.sin(a) * r * 0.5)),
                 scale_c(c, 0.5 + 0.4 * fade))


def rocket(f, cx, cy, t, rise=6):
    """t da -rise a -1: il razzo sale dal basso verso (cx, cy)"""
    if -rise <= t < 0:
        y = cy + int((-t) * (H - cy) / rise)
        f.px(cx, y, (255, 255, 255))
        for k in range(1, 4):
            f.px(cx, y + k * 2, scale_c((255, 160, 0), 1 - k * 0.25))


FW = [(8, 14, 'R', 5), (4, 40, 'C', 10), (11, 26, 'Y', 15), (6, 52, 'P', 20),
      (10, 8, 'G', 25), (5, 32, 'B', 29), (10, 46, 'Y', 33)]


def seg_fuochi(nframes=47):
    fr = []
    for i in range(nframes):
        f = Frame()
        for (cx, cy, c, t0) in FW:
            rocket(f, cx, cy, i - t0)
            burst(f, cx, cy, c, i - t0)
        fr.append(f)
    return fr


def seg_buon_2027():
    fr = seg_fuochi()
    fr += text_seg("BUON", True, lambda k, i: ['Y', 'w'][(k + i // 3) % 2], 8, seed=81)
    base = len(fr)
    for i in range(30):
        f = Frame()
        rng = random.Random(900 + i)
        for _ in range(6):
            f.px(rng.randrange(W), rng.randrange(H), rng.choice(['R', 'G', 'Y', 'C', 'P', 'B']))
        vword(f, "2027", lambda k: ['Y', 'w', 'C', 'w'][(k + i // 3) % 4], True)
        fr.append(f)
    return fr


def seq_completa():
    return seg_babbo() + seg_buon_2027() + seg_befana(), 100


# ------------------------------------------------------------- scene singole
def scene_test():
    fr = []
    for k in range(8):
        f = Frame()
        for dx in range(3):
            for dy in range(3):
                f.px(dx, dy, 'R')
                f.px(W - 1 - dx, dy, 'G')
                f.px(dx, H - 1 - dy, 'B')
                f.px(W - 1 - dx, H - 1 - dy, 'Y')
        # freccia verso l'ALTO
        for y in range(6, 15):
            f.px(7, y, 'C'); f.px(8, y, 'C')
        for (x, y) in [(6, 7), (5, 8), (4, 9), (9, 7), (10, 8), (11, 9)]:
            f.px(x, y, 'C')
        vword(f, "ABC", "w", False, y0=18)
        vword(f, "12", "P", False, y0=45)
        # puntino che scende lungo il bordo sinistro
        f.px(0, 4 + k * 7, 'w')
        fr.append(f)
    return fr, 400


def scene_albero():
    fr = []
    rng = random.Random(7)
    flakes = [[rng.randrange(W), rng.randrange(H), rng.choice([1, 2])] for _ in range(16)]
    tiers = [(8, 18, 0.5, 4.0), (15, 30, 2.0, 6.0), (26, 42, 3.0, 7.5), (38, 53, 4.0, 8.0)]
    green = set()
    for (ys, ye, a, b) in tiers:
        for y in range(ys, ye):
            w = a + (b - a) * (y - ys) / (ye - ys - 1)
            for x in range(W):
                if abs(x + 0.5 - 8) <= w:
                    green.add((x, y))
    gl = sorted(green)
    lights = random.Random(8).sample(gl, 26)
    cols = ['R', 'Y', 'B', 'P', 'C', 'w']
    for i in range(24):
        f = Frame()
        for fl in flakes:
            p = (fl[0], (fl[1] + i * fl[2]) % H)
            if p not in green:
                f.px(p[0], p[1], (150, 150, 180))
        for (x, y) in gl:
            f.px(x, y, 'G')
        for y in range(53, 57):
            for x in range(6, 10):
                f.px(x, y, 'N')
        for li, (x, y) in enumerate(lights):
            if (li + i // 2) % 3 != 0:
                f.px(x, y, cols[(li + i // 2) % len(cols)])
        f.blit(STAR5, 6, 2 if (i // 3) % 2 == 0 else 3) if False else None
        star = scale_spr(STAR5, 1, 1)
        f.blit([r.replace('Y', 'Y' if (i // 2) % 2 == 0 else 'w') for r in star], 6, 3)
        f.blit(GIFT, 0, 57)
        f.blit([r.replace('R', 'B').replace('Y', 'w') for r in GIFT], 9, 57)
        fr.append(f)
    return fr, 120


def scene_babbo_saluta():
    fr = []
    for i in range(28):
        f = Frame()
        tw(f, i, n=8, seed=5, region=(0, 18, W, 46))
        f.blit(SANTA_BIG, 1, 1)
        arm = ARM_A if (i // 2) % 2 == 0 else ARM_B
        for (x, y, c) in arm:
            f.px(1 + x, 1 + y, c)
        shown = max(0, (i - 4) // 2 + 1)
        if shown:
            flash = i >= 18 and i % 2 == 0
            vword(f, "HOHO", lambda k: (['R', 'G'] if not flash else ['G', 'R'])[k // 2 % 2] if True else 'R',
                  False, shown=min(4, shown), y0=22, hide=())
        fr.append(f)
    # sistemazione: spazio tra i due HO
    return fr, 120


def scene_auguri():
    fr = []
    for i in range(30):
        f = Frame()
        for y in range(H):
            if (y - i) % 4 == 0:
                f.px(0, y, RAINBOW[(y // 4) % len(RAINBOW)])
            if (y + i) % 4 == 0:
                f.px(W - 1, y, RAINBOW[(y // 4 + 3) % len(RAINBOW)])
        vword(f, "AUGURI!", lambda k: RAINBOW[(k + i // 3) % len(RAINBOW)], False)
        fr.append(f)
    return fr, 100


def scene_buon_natale():
    fr = text_seg("BUON", True, lambda k, i: 'R' if (k + i // 4) % 2 == 0 else 'w', 10, seed=91)
    fr += text_seg("NATALE", False, lambda k, i: 'R' if (k + i // 4) % 2 == 0 else 'G', 16, seed=92)
    # luci che corrono sui bordi
    for i, f in enumerate(fr):
        for y in range(H):
            if (y - i) % 4 == 0:
                f.px(0, y, ['R', 'Y', 'G', 'B'][(y // 4) % 4])
            if (y + i) % 4 == 0:
                f.px(W - 1, y, ['G', 'B', 'R', 'Y'][(y // 4) % 4])
    return fr, 100


def scene_pupazzo():
    fr = []
    big = scale_spr(SNOWMAN, 2, 2)
    rng = random.Random(9)
    flakes = [[rng.randrange(W), rng.randrange(H), rng.choice([1, 1, 2])] for _ in range(22)]
    for i in range(32):
        f = Frame()
        for fl in flakes:
            f.px(fl[0], (fl[1] + i * fl[2]) % H, (170, 170, 200))
        # luna in alto
        for yy in range(12):
            for xx in range(W):
                if math.hypot(xx - 8, yy - 6) <= 4.6 and math.hypot(xx - 10, yy - 5) > 4.0:
                    f.px(xx, yy, (255, 210, 40))
        f.blit(big, 0, 36)
        for x in range(W):
            f.px(x, 62, (110, 110, 130)); f.px(x, 63, (110, 110, 130))
        # sciarpa che sventola
        if (i // 3) % 2 == 0:
            f.px(15, 49, 'R'); f.px(15, 50, 'R')
        fr.append(f)
    return fr, 120


def scene_cometa():
    fr = []
    tail = [(255, 190, 0), (255, 190, 0), (255, 110, 0), (255, 110, 0), (255, 40, 0),
            (255, 40, 0), (170, 0, 0), (170, 0, 0), (100, 0, 0), (60, 0, 0)]
    pts = list(range(-6, H + 8, 2))

    def xpos(y):
        return 5 + int(round(3 * math.sin(y / 10.0)))
    for i in range(len(pts) + 8):
        f = Frame()
        tw(f, i, n=18, seed=44)
        if i < len(pts):
            y = pts[i]
            for k in range(1, len(tail) + 1):
                if i - k >= 0:
                    py = pts[i - k]
                    r = random.Random(i * 31 + k)
                    for _ in range(2):
                        f.px(xpos(py) + 2 + r.randrange(-1, 2), py + r.randrange(-1, 2), tail[k - 1])
            f.blit(STAR5, xpos(y), y - 2)
        fr.append(f)
    return fr, 90


def scene_regali():
    fr = []
    cols = ['R', 'G', 'B', 'P', 'O', 'C']
    ribs = ['Y', 'w', 'Y', 'w', 'Y', 'w']
    xs = [1, 8, 4, 2, 7, 4]
    n = len(cols)
    land = [H - 7 - 7 * k - (1 if k else 0) * 0 for k in range(n)]   # torre di regali
    t = 0
    frames_per = 7
    for i in range(n * frames_per + 6):
        f = Frame()
        tw(f, i, n=10, seed=55, region=(0, 0, W, 20))
        for gi in range(n):
            start = gi * frames_per
            if i < start:
                continue
            y_end = land[gi]
            y = min(y_end, -7 + (i - start) * 10)
            g2 = [r.replace('R', '#').replace('Y', '@').replace('#', cols[gi]).replace('@', ribs[gi]) for r in GIFT]
            f.blit(g2, xs[gi], y)
        if i >= n * frames_per:
            rng = random.Random(i)
            for _ in range(8):
                f.px(rng.randrange(W), rng.randrange(H), rng.choice(['w', 'Y', 'C', 'P']))
        fr.append(f)
    return fr, 100


def scene_luna_slitta():
    """la slitta piccola attraversa la rete a varie altezze, andata e ritorno"""
    fr = []
    i = 0
    passes = [(10, False), (34, True), (50, False)]
    for (y, back) in passes:
        xs = list(range(-25, W + 1, 3))
        if back:
            xs = xs[::-1]
        for x in xs:
            f = Frame()
            tw(f, i, n=16, seed=33)
            for yy in range(12):
                for xx in range(W):
                    if math.hypot(xx - 8, yy - 6) <= 4.6 and math.hypot(xx - 10, yy - 5) > 4.0:
                        f.px(xx, yy, (255, 210, 40))
            f.blit(train_small((i // 2) % 2), x, y + ((i // 2) % 2), flip=back)
            fr.append(f)
            i += 1
    return fr, 90


def p_buon_natale():
    fr = text_seg("BUON", True, lambda k, i: 'R' if (k + i // 4) % 2 == 0 else 'w', 8, seed=62)
    fr += text_seg("NATALE", False, lambda k, i: 'R' if (k + i // 4) % 2 == 0 else 'G', 16, seed=63)
    return fr, 100


def p_buon_2027():
    fr = text_seg("BUON", True, lambda k, i: ['Y', 'w'][(k + i // 3) % 2], 8, seed=81)
    for i in range(30):
        f = Frame()
        rng = random.Random(900 + i)
        for _ in range(6):
            f.px(rng.randrange(W), rng.randrange(H), rng.choice(['R', 'G', 'Y', 'C', 'P', 'B']))
        vword(f, "2027", lambda k: ['Y', 'w', 'C', 'w'][(k + i // 3) % 4], True)
        fr.append(f)
    return fr, 100


def p_buone_feste():
    fr = text_seg("BUONE", False, lambda k, i: RAINBOW[(k + i // 3) % len(RAINBOW)], 12, seed=72)
    fr += text_seg("FESTE", False, lambda k, i: RAINBOW[(k + 4 + i // 3) % len(RAINBOW)], 16, seed=73)
    return fr, 100


SCENES = [
    ("S1_babbo_sale_scende", lambda: (climb_seg(climber, 3, 7, 12, seed=61), 100)),
    ("S2_buon_natale", p_buon_natale),
    ("S3_fuochi", lambda: (seg_fuochi(), 100)),
    ("S4_buon_2027", p_buon_2027),
    ("S5_befana_sale_scende", lambda: (climb_seg(befana, 2, 6, 15, seed=71), 100)),
    ("S6_buone_feste", p_buone_feste),
    ("V04_albero_grande", scene_albero),
    ("V05_babbo_saluta", scene_babbo_saluta),
    ("V06_auguri", scene_auguri),
    ("V07_buon_natale", scene_buon_natale),
    ("V08_pupazzo_neve", scene_pupazzo),
    ("V09_stella_cometa", scene_cometa),
    ("V10_regali_torre", scene_regali),
    ("V11_slitta_e_luna", scene_luna_slitta),
]
