#!/usr/bin/env python3
"""Libreria minima per disegnare animazioni a 64x16 pixel (rete LED 1,6 x 6,4 m, passo 10 cm)."""
import math
import random
from PIL import Image

W, H = 64, 16
K = (0, 0, 0)

PAL = {
    'R': (255, 0, 0),
    'W': (230, 230, 230),
    'w': (255, 255, 255),
    'S': (255, 120, 80),
    'Y': (255, 190, 0),
    'G': (0, 200, 40),
    'B': (0, 80, 255),
    'C': (0, 210, 255),
    'O': (255, 80, 0),
    'N': (190, 80, 0),
    'P': (255, 0, 140),
    'V': (140, 0, 255),
    'K': (0, 0, 0),
}

# ---------------------------------------------------------------- font 5x7
FONT = {
    'A': [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    'B': ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    'C': [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    'D': ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    'E': ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    'F': ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    'G': [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".###."],
    'H': ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    'I': [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    'L': ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    'M': ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    'N': ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    'O': [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    'P': ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    'R': ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    'S': [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    'T': ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    'U': ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    'V': ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    'Z': ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    '0': [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    '1': ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    '2': [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    '3': [".###.", "#...#", "....#", "..##.", "....#", "#...#", ".###."],
    '4': ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    '5': ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    '6': ["..##.", ".#...", "#....", "####.", "#...#", "#...#", ".###."],
    '7': ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    '8': [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    '9': [".###.", "#...#", "#...#", ".####", "....#", "...#.", ".##.."],
    '!': ["#", "#", "#", "#", "#", ".", "#"],
}


def text_w(s):
    w = 0
    for i, ch in enumerate(s):
        w += 3 if ch == ' ' else len(FONT[ch][0])
        if i < len(s) - 1:
            w += 1
    return w


def scale_c(c, k):
    return (int(c[0] * k), int(c[1] * k), int(c[2] * k))


class Frame:
    def __init__(self):
        self.p = [[K] * W for _ in range(H)]

    def copy(self):
        f = Frame()
        f.p = [r[:] for r in self.p]
        return f

    def px(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            self.p[y][x] = PAL[c] if isinstance(c, str) else c

    def blit(self, spr, x, y, flip=False):
        for j, row in enumerate(spr):
            r = row[::-1] if flip else row
            for i, ch in enumerate(r):
                if ch != '.':
                    self.px(x + i, y + j, PAL[ch])

    def text(self, s, x, y, colors):
        cx = x
        for i, ch in enumerate(s):
            if ch == ' ':
                cx += 4
                continue
            g = FONT[ch]
            if callable(colors):
                c = colors(i)
            elif isinstance(colors, list):
                c = colors[i % len(colors)]
            else:
                c = colors
            for j, row in enumerate(g):
                for k, b in enumerate(row):
                    if b == '#':
                        self.px(cx + k, y + j, c)
            cx += len(g[0]) + 1
        return cx - 1 - x

    def img(self):
        im = Image.new('RGB', (W, H))
        im.putdata([c for row in self.p for c in row])
        return im

    def lit(self):
        return sum(1 for row in self.p for c in row if c != K)

    def load(self):
        """carico rispetto a tutti i LED bianchi al massimo (0..1)"""
        return sum(sum(c) for row in self.p for c in row) / (765.0 * W * H)


def compose(w, h, parts):
    g = [['.'] * w for _ in range(h)]
    for spr, x, y in parts:
        for j, row in enumerate(spr):
            for i, ch in enumerate(row):
                if ch != '.' and 0 <= y + j < h and 0 <= x + i < w:
                    g[y + j][x + i] = ch
    return [''.join(r) for r in g]


def twinkle(f, fr, n=14, seed=1, region=(0, 0, W, H)):
    rng = random.Random(seed)
    for _ in range(n):
        x = rng.randrange(region[0], region[0] + region[2])
        y = rng.randrange(region[1], region[1] + region[3])
        ph = rng.randrange(8)
        s = (fr + ph) % 8
        if s == 0:
            f.px(x, y, (255, 255, 255))
        elif s in (1, 7):
            f.px(x, y, (70, 70, 100))


# ---------------------------------------------------------------- sprite
TREE = [
    "....Y....",
    "....G....",
    "...GGG...",
    "..GGGGG..",
    "...GGG...",
    "..GGGGG..",
    ".GGGGGGG.",
    "..GGGGG..",
    ".GGGGGGG.",
    "GGGGGGGGG",
    "....N....",
    "....N....",
]
TREE_LIGHTS = [(4, 2), (3, 3), (5, 5), (2, 6), (6, 8), (1, 9), (4, 9), (7, 9), (3, 7)]

HEAD7 = [
    "..W....",
    ".RRRR..",
    "RRRRRR.",
    "WWWWWWW",
    "WSKSKSW",
    ".SSOSS.",
    ".WWWWW.",
    "..WWW..",
]
SACK = [
    ".Y.C",
    "NNNN",
    "NNNN",
    "NNNN",
    "NNNN",
]
SLEIGH_BODY = [
    "RRRRRRRRRRRRRR.R",
    "RRRRRRRRRRRRRRRR",
    ".RRRRRRRRRRRRRR.",
    "..RRRRRRRRRRRR..",
    "YYYYYYYYYYYYYYYY",
]
SLEIGH_BIG = compose(16, 13, [(SACK, 0, 3), (HEAD7, 5, 0), (SLEIGH_BODY, 0, 8)])

RD_TOP = [
    "......Y.Y.",
    ".......YY.",
    ".....NNNN.",
    ".....NNNNR",
    "NN....NN..",
    "NNNNNNNN..",
    "NNNNNNNN..",
]
RD_LEGS_A = ["N.N..N.N..", "N.N..N.N.."]
RD_LEGS_B = [".NN..NN...", "..........",]


def reindeer(legs):
    return RD_TOP + (RD_LEGS_A if legs == 0 else RD_LEGS_B)


def train_big(legs):
    r = reindeer(legs)
    return compose(39, 13, [
        (SLEIGH_BIG, 0, 0),
        (r, 18, 4),
        (r, 29, 4),
        (["YY"], 16, 9),
        (["Y"], 28, 9),
    ])


# versione semplice (sagome piccole)
SL_SMALL = [
    "..W......",
    ".RRR.....",
    ".SSS....R",
    "RRRRRRRRR",
    ".RRRRRRR.",
    "YYYYYYYYY",
]
RS_TOP = [
    "....Y.Y",
    "....NNR",
    "N...NN.",
    "NNNNNN.",
    "NNNNNN.",
]
RS_LEGS_A = ["N.N.N.N"]
RS_LEGS_B = [".NN.NN."]


def train_small(legs):
    r = RS_TOP + (RS_LEGS_A if legs == 0 else RS_LEGS_B)
    return compose(25, 6, [
        (SL_SMALL, 0, 0),
        (r, 10, 0),
        (r, 18, 0),
        (["Y"], 9, 3),
        (["Y"], 17, 3),
    ])


SANTA_BIG = [
    "....WW......",
    "...RRRR.....",
    "..RRRRRR....",
    "..RRRRRR....",
    ".WWWWWWWW...",
    "..SSSSSS....",
    "..SKSSKS....",
    "..SSOOSS....",
    ".WWWWWWWW...",
    ".WWWWWWWW...",
    "..WWWWWW....",
    "RRRRRRRRRR..",
    "RRRRRRRRRR..",
    "NNNNYYNNNN..",
    "RRRRRRRRRR..",
    ".NNN..NNN...",
]
ARM_A = [(10, 11, 'R'), (11, 11, 'R'), (11, 10, 'R'), (12, 10, 'R'), (12, 9, 'R'),
         (12, 8, 'W'), (13, 8, 'W'), (12, 7, 'W'), (13, 7, 'W')]
ARM_B = [(10, 11, 'R'), (11, 11, 'R'), (11, 10, 'R'), (11, 9, 'R'), (12, 8, 'R'), (12, 7, 'R'),
         (12, 6, 'W'), (13, 6, 'W'), (12, 5, 'W'), (13, 5, 'W')]

SNOWMAN = [
    "..BBBB..",
    "BBBBBBBB",
    ".WWWWWW.",
    ".WKWWKW.",
    ".WWOOWW.",
    "..WWWW..",
    "RRRRRRRR",
    ".WWWWWW.",
    "NWWBWWWN",
    ".WWWWWW.",
    ".WWBWWW.",
    "WWWWWWWW",
    "WWWWWWWW",
]

GIFT = [
    ".Y...Y.",
    "..YYY..",
    "RRRYRRR",
    "RRRYRRR",
    "YYYYYYY",
    "RRRYRRR",
    "RRRYRRR",
]

STAR5 = [
    "..Y..",
    ".YYY.",
    "YYYYY",
    ".YYY.",
    ".Y.Y.",
]

# Babbo che scala (vista frontale) 9x12
CLF_BODY = [
    "RRRRRRR",
    "NNNYNNN",
    "RRRRRRR",
    ".NN.NN.",
]


def climber(frame_idx):
    base = compose(9, 12, [(HEAD7, 1, 0), (CLF_BODY, 1, 8)])
    g = [list(r) for r in base]
    if frame_idx % 2 == 0:
        g[3][0] = 'W'
        for y in range(4, 9):
            g[y][0] = 'R'
        g[8][8] = 'R'; g[9][8] = 'R'; g[10][8] = 'W'
        g[11][2] = '.'; g[11][5] = '.'; g[11][6] = '.'
    else:
        g[3][8] = 'W'
        for y in range(4, 9):
            g[y][8] = 'R'
        g[8][0] = 'R'; g[9][0] = 'R'; g[10][0] = 'W'
        g[11][1] = '.'; g[11][2] = '.'; g[11][5] = '.'
    return [''.join(r) for r in g]


# ================================================================ scene
RAINBOW = ['R', 'O', 'Y', 'G', 'C', 'B', 'V', 'P']


def scene_test():
    fr = []
    for k in range(8):
        f = Frame()
        # angoli 3x3: rosso alto-sx, verde alto-dx, blu basso-sx, giallo basso-dx
        for dx in range(3):
            for dy in range(3):
                f.px(dx, dy, 'R')
                f.px(W - 1 - dx, dy, 'G')
                f.px(dx, H - 1 - dy, 'B')
                f.px(W - 1 - dx, H - 1 - dy, 'Y')
        f.text("ABC 123", 8, 4, 'w')
        # freccia verso destra
        for x in range(50, 57):
            f.px(x, 8, 'C')
        for (x, y) in [(55, 6), (56, 7), (57, 8), (56, 9), (55, 10)]:
            f.px(x, y, 'C')
        # puntino bianco sulla riga in alto (sx->dx) e ciano in basso (dx->sx)
        f.px(5 + k * 7, 0, 'w')
        f.px(58 - k * 7, H - 1, 'C')
        fr.append(f)
    return fr, 400


def scene_slitta(big=True):
    fr = []
    tw = 39 if big else 25
    step = 2
    xs = list(range(-tw, W + 1, step))
    seq = [(x, False) for x in xs] + [(x, True) for x in reversed(xs)]
    for i, (x, back) in enumerate(seq):
        f = Frame()
        twinkle(f, i, n=16, seed=3)
        legs = (i // 2) % 2
        if big:
            spr = train_big(legs)
            y = 1 + ((i // 2) % 2)
        else:
            spr = train_small(legs)
            y = 4 + ((i // 2) % 2)
        f.blit(spr, x, y, flip=back)
        fr.append(f)
    return fr, 80


def scene_babbo_saluta():
    fr = []
    n = 26
    word_cols = ['R', 'G', 'Y']
    for i in range(n):
        f = Frame()
        twinkle(f, i, n=8, seed=5, region=(16, 0, 48, 16))
        f.blit(SANTA_BIG, 2, 0)
        arm = ARM_A if (i // 2) % 2 == 0 else ARM_B
        for (x, y, c) in arm:
            f.px(2 + x, y, c)
        f.px(2, 14, 'W')
        # HO HO HO: una lettera ogni 2 fotogrammi
        s = "HO HO HO"
        shown = max(0, (i - 4) // 2 + 1)
        flash = i >= 22
        def colors(k):
            c = word_cols[(k // 3) % 3]
            if flash and (i % 2 == 0):
                c = word_cols[((k // 3) + 1) % 3]
            return c
        f.text(s[:min(shown, len(s))], 18, 4, colors) if shown > 0 else None
        fr.append(f)
    return fr, 120


def scene_alberi():
    fr = []
    xs = [3, 15, 27, 39, 51]
    cols = ['R', 'Y', 'B', 'P', 'C']
    rng = random.Random(7)
    flakes = [[rng.randrange(W), rng.randrange(H)] for _ in range(12)]
    for i in range(24):
        f = Frame()
        for fl in flakes:
            f.px(fl[0], (fl[1] + i) % H, (150, 150, 180))
        for ti, x in enumerate(xs):
            f.blit(TREE, x, 2)
            for li, (lx, ly) in enumerate(TREE_LIGHTS):
                if (li + ti + i // 2) % 2 == 0:
                    f.px(x + lx, 2 + ly, cols[(li + ti + i // 2) % len(cols)])
            # stella che brilla
            f.px(x + 4, 2, 'w' if (i // 2 + ti) % 2 == 0 else 'Y')
        fr.append(f)
    return fr, 120


def scene_auguri():
    fr = []
    s = "AUGURI!"
    x0 = (W - text_w(s)) // 2
    for i in range(30):
        f = Frame()
        twinkle(f, i, n=10, seed=11, region=(0, 0, W, 3))
        twinkle(f, i, n=10, seed=12, region=(0, 13, W, 3))
        f.blit(TREE, 2, 2)
        f.blit(TREE, 53, 2)
        for t_x in (2, 53):
            for li in range(0, len(TREE_LIGHTS), 2):
                lx, ly = TREE_LIGHTS[li]
                if (li + i // 2) % 3 == 0:
                    f.px(t_x + lx, 2 + ly, RAINBOW[(li + i // 2) % len(RAINBOW)])
        f.text(s, x0, 4, lambda k: RAINBOW[(k + i // 3) % len(RAINBOW)])
        fr.append(f)
    return fr, 100


def scene_buon_natale():
    fr = []
    s = "BUON NATALE"
    x0 = max(0, (W - text_w(s)) // 2)
    chase = ['R', 'Y', 'G', 'B']
    for i in range(24):
        f = Frame()
        for x in range(W):
            if (x - i) % 4 == 0:
                c = chase[(x // 4 + i // 4) % len(chase)]
                f.px(x, 0, c)
            if (x + i) % 4 == 0:
                c = chase[(x // 4 + i // 4 + 2) % len(chase)]
                f.px(x, H - 1, c)
        f.text(s, x0, 4, lambda k: ('R' if (k + i // 6) % 2 == 0 else 'G'))
        # scintille gialle sulle lettere
        if i % 2 == 0:
            f.px(x0 + (i * 5) % 60, 3, 'Y')
        fr.append(f)
    return fr, 100


def scene_scala():
    fr = []
    rope_x = 9
    sx = 5
    climb = 30
    word = "HO HO HO"
    for i in range(72):
        f = Frame()
        twinkle(f, i, n=10, seed=21, region=(18, 0, 46, 16))
        for y in range(H):
            f.px(rope_x, y, 'Y' if y % 3 == 0 else (150, 90, 0))
        if i < climb:
            y = 16 - i
            f.blit(climber(i // 2), sx, y)
        else:
            k = i - climb
            shown = min(len(word), k // 2 + 1)
            cols = ['R', 'G', 'Y']
            blink = 18 <= k < 30 and (k // 2) % 2 == 1
            if not blink:
                f.text(word[:shown], 18, 4, lambda j: cols[(j // 3) % 3])
        fr.append(f)
    return fr, 100


def scene_pupazzo():
    fr = []
    rng = random.Random(9)
    flakes = [[rng.randrange(W), rng.randrange(H), rng.choice([1, 1, 2])] for _ in range(14)]
    for i in range(24):
        f = Frame()
        for fl in flakes:
            f.px(fl[0], (fl[1] + i * fl[2]) % H, (170, 170, 200))
        for x in range(W):
            if x % 3 != 2:
                f.px(x, H - 1, (110, 110, 130))
        f.blit(SNOWMAN, 22, 2)
        f.blit(SNOWMAN, 40, 2)
        # sciarpa che sventola
        if (i // 3) % 2 == 0:
            f.px(30, 8, 'R'); f.px(48, 8, 'R')
        else:
            f.px(30, 9, 'R'); f.px(48, 9, 'R')
        fr.append(f)
    return fr, 120


def scene_luna():
    fr = []
    step = 2
    tw = 25
    xs = list(range(-tw, W + 1, step))
    for i, x in enumerate(xs + [W + 2] * 3):
        f = Frame()
        twinkle(f, i, n=14, seed=33)
        # falce di luna
        for yy in range(H):
            for xx in range(W):
                d1 = math.hypot(xx - 50, yy - 6)
                d2 = math.hypot(xx - 52.5, yy - 5)
                if d1 <= 5.2 and d2 > 4.6:
                    f.px(xx, yy, (255, 210, 40))
        legs = (i // 2) % 2
        y = 5 + int(round(2 * math.sin(x / 7.0)))
        f.blit(train_small(legs), x, y)
        fr.append(f)
    return fr, 100


def scene_cometa():
    fr = []
    tail = [(255, 190, 0), (255, 190, 0), (255, 110, 0), (255, 110, 0), (255, 40, 0),
            (255, 40, 0), (170, 0, 0), (170, 0, 0), (100, 0, 0), (60, 0, 0)]
    pts = list(range(-6, 72, 2))
    def ypos(x):
        return 8 + int(round(3 * math.sin(x / 9.0)))
    for i in range(len(pts) + 6):
        f = Frame()
        twinkle(f, i, n=16, seed=44)
        if i < len(pts):
            x = pts[i]
            for k in range(1, len(tail) + 1):
                if i - k >= 0:
                    px_ = pts[i - k]
                    rng = random.Random(i * 31 + k)
                    for _ in range(2):
                        f.px(px_ + 2 + rng.randrange(-1, 2), ypos(px_) + rng.randrange(-1, 2), tail[k - 1])
            f.blit(STAR5, x, ypos(x) - 2)
        fr.append(f)
    return fr, 90


def scene_regali():
    fr = []
    cols = ['R', 'G', 'B', 'P']
    ribs = ['Y', 'w', 'Y', 'w']
    xs = [6, 20, 34, 48]
    bounce = [0, 2, 3, 4, 3, 2, 0]
    for i in range(40):
        f = Frame()
        twinkle(f, i, n=12, seed=55, region=(0, 0, W, 5))
        for gi, x in enumerate(xs):
            t = i - (3 + gi * 6)
            up = bounce[t] if 0 <= t < len(bounce) else 0
            g2 = [r.replace('R', '#').replace('Y', '@').replace('#', cols[gi]).replace('@', ribs[gi])
                  for r in GIFT]
            f.blit(g2, x, 9 - up)
        if i >= 30:
            rng = random.Random(i)
            for _ in range(8):
                f.px(rng.randrange(W), rng.randrange(4, 12), rng.choice(['w', 'Y', 'C', 'P']))
        fr.append(f)
    return fr, 100


def burst(f, cx, cy, color, t, T=16, n=14):
    if t < 0 or t >= T:
        return
    c = PAL[color] if isinstance(color, str) else color
    fade = 1 - t / T
    r = 1 + t * 0.6
    if t == 0:
        f.px(cx, cy, (255, 255, 255))
    for k in range(n):
        a = 2 * math.pi * k / n
        f.px(int(round(cx + math.cos(a) * r)), int(round(cy + math.sin(a) * r * 0.9)),
             scale_c(c, 0.6 + 0.4 * fade))
    if t >= 3:
        for k in range(n // 2):
            a = 2 * math.pi * (k + 0.5) / (n // 2)
            f.px(int(round(cx + math.cos(a) * r * 0.55)), int(round(cy + math.sin(a) * r * 0.5)),
                 scale_c(c, 0.5 + 0.4 * fade))


def scene_buon_anno():
    fr = []
    bursts = [(10, 6, 'R', 0), (50, 8, 'C', 5), (30, 5, 'Y', 10), (18, 9, 'P', 15),
              (56, 5, 'G', 20), (38, 8, 'B', 25), (8, 8, 'Y', 30)]
    # parte 1: fuochi
    for i in range(40):
        f = Frame()
        for (cx, cy, c, t0) in bursts:
            burst(f, cx, cy, c, i - t0)
        fr.append(f)
    # parte 2: BUON ANNO
    s = "BUON ANNO"
    x0 = (W - text_w(s)) // 2
    for i in range(24):
        f = Frame()
        rng = random.Random(100 + i)
        for _ in range(10):
            f.px(rng.randrange(W), rng.randrange(H), rng.choice(['R', 'G', 'Y', 'C', 'P', 'B']))
        f.text(s, x0, 4, lambda k: RAINBOW[(k + i // 2) % len(RAINBOW)])
        fr.append(f)
    # parte 3: 2027 con fuochi ai lati
    s = "2027"
    x0 = (W - text_w(s)) // 2
    for i in range(24):
        f = Frame()
        burst(f, 10, 7, 'G', i % 16)
        burst(f, 54, 7, 'P', (i + 8) % 16)
        f.text(s, x0, 4, lambda k: ['Y', 'w', 'Y', 'w'][(k + i // 3) % 4])
        fr.append(f)
    return fr, 100


SCENES = [
    ("01a_slitta_semplice", lambda: scene_slitta(False)),
    ("01b_slitta_dettagliata", lambda: scene_slitta(True)),
    ("02_babbo_saluta", scene_babbo_saluta),
    ("03_alberi_luci", scene_alberi),
    ("04_auguri", scene_auguri),
    ("05_buon_natale", scene_buon_natale),
    ("06_babbo_scala", scene_scala),
    ("07_pupazzi_neve", scene_pupazzo),
    ("08_luna_e_slitta", scene_luna),
    ("09_stella_cometa", scene_cometa),
    ("10_regali", scene_regali),
    ("11_buon_anno_fuochi", scene_buon_anno),
]
