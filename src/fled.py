#!/usr/bin/env python3
"""Variazioni sui soggetti preferiti: palline, alberi, regali, bastoncini, campane, stelle (D11-D22).
Uso: python3 fled.py CARTELLA_USCITA"""
import math
import os
import random
import sys
import nled
from vled import W, H, Frame, tw
from dled import (rect, paint, mix, snowfall, GOLD, GOLD2, WHITE, SNOW, RED, RED2, GREEN, GREEN2, BLUE, BLUE2, BROWN,
                  BROWN2, BLACK)
from eled import disc, CYAN, PINK, VIOLET, LUCI

PALE = (255, 245, 170)
AZZ = (0, 90, 255)
COLB = [RED, GOLD, GREEN, AZZ, PINK, CYAN]


def pallina(f, cx, cy, r, col, deco=0, ry=None, cap=True, rot=0.0):
    ry = ry or r
    dark = mix(col, BLACK, 0.55)

    def fn(x, y, dx, dy):
        c = col
        if deco == 1 and abs(dy) < 0.24:
            c = WHITE if abs(dy) < 0.12 else mix(col, WHITE, 0.55)
        elif deco == 2 and abs(dy - 0.35 * math.sin(dx * 5 + rot)) < 0.2:
            c = WHITE
        elif deco == 3 and (int(x + rot) + y) % 4 == 0:
            c = GOLD if col != GOLD else RED
        if dx + dy > 0.95:
            c = mix(c, BLACK, 0.5) if c != col else dark
        return c
    disc(f, cx, cy, r, ry, fn)
    k = 0.45
    f.px(int(cx - r * k), int(cy - ry * k), WHITE)
    if r > 5:
        f.px(int(cx - r * k) - 1, int(cy - ry * k) + 1, WHITE); f.px(int(cx - r * k), int(cy - ry * k) + 1, WHITE)
    if cap:
        w = 1 if r < 6 else 2
        rect(f, int(cx - w), int(math.floor(cy - ry)) - 1, int(cx + w - 1), int(math.floor(cy - ry)), GOLD if col != GOLD else WHITE)


def stella(f, cx, cy, i, big=True):
    g = GOLD if i % 6 < 3 else PALE
    rows = ["...YY...", "...YY...", "YYYYYYYY", ".YYYYYY.", "..YYYY..", ".YY..YY.", ".Y....Y."] if big else \
        ["..YY..", "YYYYYY", ".YYYY.", ".Y..Y."]
    paint(f, rows, cx - len(rows[0]) // 2, cy, {'Y': g})


# ------------------------------------------------------------------ D11 le palline cadono e riempiono la rete
def d11():
    layout = [(4, 60, 4, AZZ, 0), (12, 60, 4, RED, 0), (8, 48, 7.9, GOLD, 1), (4, 36, 4, GREEN, 0), (12, 36, 4, PINK, 0),
              (8, 24, 7.9, RED, 2), (4, 12, 4, GOLD, 0), (12, 12, 4, CYAN, 0), (4, 4, 4, PINK, 0), (12, 4, 4, GREEN, 0)]
    fr = []
    for i in range(48):
        f = Frame()
        tw(f, i, n=8, seed=731)
        for k, (x, y, r, col, deco) in enumerate(layout):
            t = i - k * 3
            if t < 0:
                continue
            yy = -r + t * 9 + t * t * 0.8
            if yy >= y:
                over = t - next(q for q in range(60) if -r + q * 9 + q * q * 0.8 >= y)
                yy = y - ([0, 2, 1][over] if over < 3 else 0)
            if i >= 40:                                                    # si apre il fondo
                yy = y + (i - 39) ** 2 * 1.3
            c = col
            if 31 <= i < 40 and (k + i) % 3 == 0:                          # lampeggiano tutte
                c = mix(col, WHITE, 0.35)
            pallina(f, x, yy, r, c, deco)
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ D12 pallina che rimbalza e cambia colore
def d12():
    fr = []
    cols = [(RED, 1), (GOLD, 2), (GREEN, 1), (AZZ, 2)]
    P = 12
    for i in range(48):
        f = Frame()
        tw(f, i, n=10, seed=732)
        b, t = i // P, (i % P) / float(P)
        col, deco = cols[b]
        y = 54 - 43 * 4 * t * (1 - t)
        r, ry = 7.6, 7.6
        if i % P == 0:
            r, ry, y = 8.4, 5.6, 56.0
        elif i % P in (1, P - 1):
            r, ry = 7.0, 8.4
        if i % P < 7:                                                      # schizzo di stelline all'impatto
            q = i % P
            rng = random.Random(b)
            for k in range(14):
                an = math.pi + rng.random() * math.pi; v = rng.uniform(1.2, 3.2)
                f.px(int(8 + math.cos(an) * v * (q + 1)), int(60 + math.sin(an) * v * (q + 1) + q * q * 0.25),
                     mix(rng.choice([col, WHITE, GOLD]), BLACK, q / 9.0))
        up = 1 if t < 0.5 else -1                                          # scia
        for q in (2, 1):
            yy = y + up * q * 5 * abs(1 - 2 * t)
            if abs(1 - 2 * t) > 0.25 and i % P:
                disc(f, 8, yy, 6.4 - q, 6.4, lambda x, yp, dx, dy: mix(col, BLACK, 0.6 + 0.15 * q))
        pallina(f, 8, y, r, col, deco, ry=ry, rot=i * 0.5)
        sh = int(3 + 4 * (y - 11) / 43.0)
        rect(f, 0, 62, 15, 63, (70, 80, 110)); rect(f, 8 - sh, 62, 7 + sh, 62, mix(col, BLACK, 0.45))
        fr.append(f)
    return fr, 90


# ------------------------------------------------------------------ D13 tre palline appese che dondolano
def d13():
    fr, n = [], 40
    for i in range(n):
        f = Frame()
        a = i / float(n) * 2 * math.pi
        tw(f, i, n=9, seed=733, region=(0, 6, W, 58))
        for (y, col, deco, ph, k) in [(55, GREEN, 1, 1.6, 2), (36, GOLD, 2, 0.8, 2), (17, RED, 1, 0.0, 2)]:
            s = 2.6 * math.sin(a * k - ph)
            for q in range(3, int(y - 7)):
                f.px(int(8 + s * q / float(y)), q, (120, 120, 135))
            pallina(f, 8 + s, y - abs(s) * 0.2, 6.0, col, deco, rot=2)
        for x in range(W):                                                 # ramo d'abete
            f.px(x, 0, GREEN); f.px(x, 1, GREEN2 if x % 3 else GREEN); f.px(x, 2, GREEN if x % 2 else GREEN2)
            if x % 3 == 0:
                f.px(x, 3, GREEN2); f.px(x, 4, GREEN2)
        for q, x in enumerate((1, 5, 10, 14)):
            f.px(x, 2, LUCI[(q + i // 5) % 5])
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ D14 albero fatto di palline
def d14():
    counts = [1, 2, 1, 2, 3, 2, 3, 4, 3, 4]
    balls = []
    for r, c in enumerate(counts):
        for k in range(c):
            balls.append((8 - 2 * c + 4 * k, 11 + r * 4, r, k))
    seqb = sorted(range(len(balls)), key=lambda q: (-balls[q][2], balls[q][3]))
    rank = {q: p for p, q in enumerate(seqb)}
    fr = []
    for i in range(48):
        f = Frame()
        tw(f, i, n=8, seed=734, region=(0, 0, W, 50))
        rect(f, 6, 51, 9, 56, BROWN)
        rect(f, 3, 57, 12, 61, RED); rect(f, 3, 57, 12, 57, GOLD); rect(f, 7, 57, 8, 61, GOLD)
        rect(f, 0, 62, 15, 63, SNOW)
        for q, (x, y, r, k) in enumerate(balls):
            t0 = rank[q] * 0.8
            if i < t0:
                continue
            c = COLB[(r * 2 + k) % 5]
            if i >= 24:
                c = COLB[(r + (i - 24) // 2) % 5] if i < 40 else c          # onda di colore che sale
            dy = 0
            if i >= 41:                                                    # si staccano dall'alto
                dy = max(0, (i - 41) * 4 - r) ** 2 * 0.25
                if dy and y + dy > 63:
                    continue
            y2 = int(y + dy)
            fresh = 0 <= i - t0 < 1.5
            for (ax, ay) in [(1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (1, 2), (2, 2), (3, 2), (1, 3), (2, 3)]:
                sh = ay == 3 or (ax == 3 and ay == 2)
                f.px(x + ax, y2 + ay, WHITE if fresh else (mix(c, BLACK, 0.5) if sh else c))
            f.px(x + 1, y2 + 1, WHITE)
        if 21 <= i < 45:
            stella(f, 8, 3, i)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ D15 albero di nastro luminoso che gira
def d15():
    fr, n = [], 36
    turns = 6.0
    for i in range(n):
        f = Frame()
        tw(f, i, n=9, seed=735)
        rot = i / float(n) * 2 * math.pi
        pts = []
        N = 900
        for k in range(N):
            s = k / float(N)
            th = 2 * math.pi * turns * s ** 0.85 + rot
            R = 0.6 + 7.2 * s
            pts.append((math.sin(th), 8 + R * math.cos(th), 11 + 43 * s + 1.6 * math.sin(th), s))
        for front in (False, True):
            for (d, x, y, s) in pts:
                if (d > 0) != front:
                    continue
                if front:
                    c = mix((0, 235, 50), (190, 255, 60), max(0, d) ** 3 * 0.7)
                    f.px(int(x), int(y), c); f.px(int(x), int(y) + 1, c); f.px(int(x), int(y) + 2, (0, 140, 25))
                else:
                    f.px(int(x), int(y), (0, 75, 18)); f.px(int(x), int(y) + 1, (0, 55, 12))
        for q in range(15):                                                # palline attaccate al nastro
            s = (q + .7) / 15.0
            k = int(s * (N - 1))
            d, x, y, _ = pts[k]
            c = [RED, GOLD, PINK, CYAN][q % 4]
            if d > -0.1:
                rect(f, int(x), int(y), int(x) + 1, int(y) + 1, c)
        rect(f, 7, 55, 8, 59, BROWN); rect(f, 4, 60, 11, 61, GOLD2); rect(f, 0, 62, 15, 63, SNOW)
        stella(f, 8, 3, i)
        fr.append(f)
    return fr, 90


def _tiers(y):
    """mezza larghezza dell'albero a tre balze, y da 0 a 43"""
    b = [(0, 14, 0.8, 5.0), (12, 28, 2.6, 6.6), (26, 44, 3.6, 7.9)]
    return max([a0 + (a1 - a0) * (y - y0) / float(y1 - y0) for (y0, y1, a0, a1) in b if y0 <= y < y1] or [0])


# ------------------------------------------------------------------ D16 albero di zucchero a strisce
def d16():
    fr, n = [], 24
    for i in range(n):
        f = Frame()
        tw(f, i, n=9, seed=736)
        for y in range(44):
            hw = _tiers(y)
            for x in range(W):
                d = abs(x + .5 - 8)
                if d <= hw:
                    q = (x + y * 1 - i) % 12
                    c = RED if q < 5 else (WHITE if q in (5, 11) else GREEN)
                    f.px(x, 9 + y, c)
        for k, (yy, hw) in enumerate([(22, 5), (36, 6), (52, 7)]):         # lampadine sul bordo delle balze
            for x in range(8 - hw, 8 + hw + 1, 2):
                if (x // 2 + k + i // 3) % 2:
                    f.px(x, yy, GOLD)
        for y in range(53, 60):                                            # tronco bastoncino
            for x in range(6, 10):
                f.px(x, y, RED if (x + y + i // 2) % 4 < 2 else WHITE)
        rect(f, 0, 60, 15, 63, SNOW); rect(f, 0, 60, 15, 60, WHITE)
        stella(f, 8, 2, i)
        fr.append(f)
    return fr, 90


# ------------------------------------------------------------------ D17 due bastoncini che formano un cuore
def _cane_path():
    P = []
    cx, cy, rx, ry = 4.4, 18.5, 3.1, 6.0
    for k in range(60):                                                    # uncino: dal centro, su e a sinistra
        an = math.radians(-28 - k * 152 / 59.0)
        P.append((cx + rx * math.cos(an), cy + ry * math.sin(an)))
    x0, y0 = P[-1]
    for k in range(1, 90):                                                 # gambo verso il basso, incrocia
        t = k / 89.0
        P.append((x0 + (12.6 - x0) * t ** 1.45, y0 + (58 - y0) * t))
    return P


def d17():
    fr, n = [], 24
    P = _cane_path()
    L = [0.0]
    for k in range(1, len(P)):
        L.append(L[-1] + math.hypot(P[k][0] - P[k - 1][0], P[k][1] - P[k - 1][1]))
    for i in range(n):
        f = Frame()
        tw(f, i, n=10, seed=737)
        beat = 1 if i % 12 in (0, 1, 3, 4) else 0
        if beat:                                                           # cuoricino che batte in mezzo
            paint(f, ["PP.PP", "PPPPP", "PPPPP", ".PPP.", "..P.."], 6 - 0, 27, {'P': (255, 0, 60)})
        else:
            paint(f, ["P.P", "PPP", ".P."], 7, 28, {'P': (200, 0, 50)})
        for mir in (True, False):
            for (x, y), l in zip(P, L):
                q = (l + i * 0.5) % 6
                c = RED if q < 3.4 else WHITE
                xx = 16 - x if mir else x
                for ax in (-1.0, 0.0, 0.9):
                    f.px(int(xx + ax), int(y), c if ax < 0.8 or c == WHITE else (190, 0, 0))
                f.px(int(xx), int(y - 0.8), c)
        o = i % 12 < 6
        paint(f, ["GG....GG", "GGG..GGG", "GGGYYGGG", ".GGYYGG.", "GG.GG.GG", "G..GG..G"] if o else
              ["........", "GGG..GGG", "GGGYYGGG", "GGGYYGGG", ".GGGGGG.", "GG.GG.GG"], 4, 44)
        for (x, y, k) in [(2, 6, 0), (13, 6, 4), (8, 8, 8), (1, 54, 6), (14, 54, 2), (8, 61, 10)]:
            q = (i + k) % 12
            if q < 5:
                f.px(x, y, WHITE)
                if q in (1, 2, 3):
                    for (ax, ay) in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        f.px(x + ax, y + ay, GOLD)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ D18 tutta la rete e' un pacco regalo
def d18():
    fr = []
    papers = [((170, 0, 0), GOLD, 0), ((0, 45, 165), (190, 200, 220), 1), ((0, 115, 24), RED, 2)]
    P = 16

    def paper(x, y, k):
        c, _, pat = papers[k % 3]
        lite = mix(c, WHITE, 0.45)
        if pat == 0 and (x % 5 == 1 and y % 6 == 2 or x % 5 == 3 and y % 6 == 5):
            return lite
        if pat == 1 and (x + y) % 6 == 0:
            return lite
        if pat == 2 and ((x % 6 == 2 and y % 7 in (2, 3, 4)) or (x % 6 in (1, 3) and y % 7 == 3)):
            return lite
        return c
    for i in range(48):
        f = Frame()
        k, t = i // P, i % P
        edge = (t + 1) * 13 if t < 5 else 99                               # la carta nuova scende
        for y in range(H):
            for x in range(W):
                kk = k if y < edge else k - 1
                f.px(x, y, paper(x, y, kk))
        for (kk, a, b) in ([(k - 1, edge, 63), (k, 0, min(63, edge - 1))]):
            rb = papers[kk % 3][1]
            dk = mix(rb, BLACK, 0.45)
            for y in range(max(0, a), b + 1):
                rect(f, 6, y, 9, y, rb); f.px(9, y, dk)
                if 36 <= y <= 39:
                    rect(f, 0, y, 15, y, rb if y < 39 else dk)
        if edge < 64:
            rect(f, 0, edge, 15, edge, WHITE)
        rb = papers[k % 3][1] if edge > 37 else papers[(k - 1) % 3][1]
        dk = mix(rb, BLACK, 0.5)
        w = 1 if t % 4 < 2 else 0                                          # fiocco grande che si muove
        rows = ["..RRR....RRR..", ".RRRRR..RRRRR.", "RRRDRRRRRRDRRR", "RRDDDRRRRDDDRR", "RRRDDRRRRDDRRR", ".RRRRRDDRRRRR.",
                "...RRRDDRRR...", "..RRR.RR.RRR..", ".RRR..RR..RRR.", "RRR...RR...RRR", "RR....RR....RR"]
        if w:
            rows = [".RRR......RRR.", "RRRRR....RRRRR", "RRRDRR..RRDRRR", "RRDDRRRRRRDDRR", ".RRDDRRRRDDRR.", "..RRRRDDRRRR..",
                    "...RRRDDRRR...", "..RRR.RR.RRR..", "..RRR.RR.RRR..", ".RRR..RR..RRR.", ".RR...RR...RR."]
        bg = {'R': rb, 'D': dk}
        paint(f, rows, 1, 31, bg)
        r2 = random.Random(1800 + i)                                       # brillantini sulla carta
        for _ in range(4):
            f.px(r2.choice([1, 2, 3, 4, 11, 12, 13, 14]), r2.randrange(64), WHITE)
        if 6 <= t < 15:                                                    # riflesso diagonale
            for y in range(H):
                for x in range(W):
                    q = x + y - (t - 6) * 10
                    if 0 <= q < 3:
                        f.p[y][x] = mix(f.p[y][x], WHITE, 0.65)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ D19 dal regalo esce l'albero
def _pacco(f, x0, x1, y0, y1, col, rib):
    rect(f, x0, y0, x1, y1, col); rect(f, x1, y0, x1, y1, mix(col, BLACK, 0.5)); rect(f, x0, y0, x0, y1, mix(col, WHITE, 0.25))
    c = (x0 + x1 + 1) // 2
    rect(f, c - 1, y0, c, y1, rib); rect(f, x0, (y0 + y1) // 2, x1, (y0 + y1) // 2, rib)


def d19():
    fr = []
    top = 48
    rng0 = random.Random(19)
    lt = [(rng0.uniform(-.85, .85), rng0.randrange(4, 43), rng0.randrange(5)) for _ in range(26)]
    for i in range(48):
        f = Frame()
        tw(f, i, n=9, seed=739, region=(0, 0, W, 46))
        if i < 8:
            out = 0.0
        elif i < 42:
            out = min(1.0, (i - 8) / 9.0); out = 1 - (1 - out) ** 2
        else:
            out = max(0.0, 1 - (i - 41) / 5.0)
        if 8 <= i < 14:                                                    # lampo di luce
            for k in range(-4, 5):
                for r in range(3, 24, 2):
                    f.px(int(8 + k * r * 0.24), top - r, (255, 200, 70) if (r // 2 + i) % 2 else (150, 90, 0))
        if out > 0:
            ty = int(round(top - out * 43))
            for y in range(44):
                yy = ty + 3 + y
                if yy >= top:
                    break
                hw = _tiers(y)
                for x in range(W):
                    if abs(x + .5 - 8) <= hw:
                        f.px(x, yy, GREEN if abs(x + .5 - 8) < hw - 1 or y % 3 else GREEN2)
            for (u, y, c) in lt:
                if ty + 3 + y < top and (c + i // 3) % 3:
                    f.px(int(8 + u * _tiers(y)), ty + 3 + y, LUCI[c])
            stella(f, 8, ty - 3, i)
        if out >= 1:                                                       # scintille attorno
            r2 = random.Random(i)
            for _ in range(5):
                x, y = r2.choice([0, 1, 2, 13, 14, 15]), r2.randrange(2, 34)
                if f.p[y][x] == BLACK:
                    f.px(x, y, r2.choice([GOLD, WHITE, PINK]))
        dx = [0, 1, 0, -1][i % 4] if 2 <= i < 8 else 0
        rect(f, 0, top, 15, 63, BLACK)
        _pacco(f, 1 + dx, 14 + dx, top, 63, RED, GOLD)
        ly = top - 4 if i < 8 else (top - 4 - (i - 7) * 12 if i < 42 else min(top - 4, -8 + (i - 42) * 11))
        if ly > -10:
            rect(f, 0 + dx, ly, 15 + dx, ly + 3, (255, 50, 40)); rect(f, 7 + dx, ly, 8 + dx, ly + 3, GOLD)
            paint(f, [".YYY..YYY.", "YY.YYYY.YY", "YY..YY..YY", ".YYYYYYYY."], 3 + dx, ly - 4)
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ D20 torre di regali che balla
def d20():
    fr, n = [], 32
    conf = [(16, 12, RED, GOLD), (14, 12, AZZ, WHITE), (12, 11, GREEN, RED), (10, 10, PINK, GOLD)]
    for i in range(n):
        f = Frame()
        a = i / float(n) * 4 * math.pi
        tw(f, i, n=9, seed=740, region=(0, 0, W, 40))
        y = 62
        for k, (w, h, col, rib) in enumerate(conf):
            sq = 1 if math.sin(a * 2 - k * 1.1) > 0.45 else 0               # si schiaccia e si allunga
            dx = 0 if k == 0 else int(round([0, 1.0, 1.7, 2.4][k] * math.sin(a - k * 0.55)))
            hh = h - sq
            jump = 1 if math.sin(a * 2 - k * 1.1) < -0.6 and k else 0
            y0 = y - hh + 1 - jump
            x0 = 8 - w // 2 + dx
            _pacco(f, x0, x0 + w - 1, y0, y - jump, col, rib)
            rect(f, x0, y0, x0 + w - 1, y0 + 1, mix(col, WHITE, 0.3)); rect(f, x0 + w // 2 - 1, y0, x0 + w // 2, y0 + 1, rib)
            y = y0 - 1
        bx = 8 + int(round(2.4 * math.sin(a - 1.65)))
        fl = (i // 2) % 2
        paint(f, ["YYY..YYY", "Y.YYYY.Y", "YYYYYYYY", "..YYYY.."] if fl else ["YY....YY", "YYYYYYYY", "Y.YYYY.Y", "..YYYY.."], bx - 4, y - 3)
        stella(f, bx, y - 11 - (1 if fl else 0), i)
        rect(f, 0, 63, 15, 63, SNOW)
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ D21 tre campane che suonano a turno
def d21():
    fr, n = [], 40
    seq = [0, 1, 2, 2, 1, 0, -1, -2, -2, -1]
    for i in range(n):
        f = Frame()
        tw(f, i, n=9, seed=741)
        for k in range(3):
            y0 = 5 + k * 21
            s = seq[(i + [0, 5, 0][k]) % 10]
            nled.bell(f, 8 + s, y0, i)
            bx = int(8 - s * 0.7)
            f.px(bx, y0 + 15, (255, 80, 0)); f.px(bx - 1, y0 + 15, (255, 80, 0))
            rib = [RED, GREEN, RED][k]
            paint(f, ["RR....RR", "RRRRRRRR", "RR.RR.RR"], 4 + s // 2, y0 - 4, {'R': rib})
            f.px(7 + s // 2, y0 - 3, WHITE); f.px(8 + s // 2, y0 - 3, WHITE)
            if abs(s) == 2:
                x = 15 if s > 0 else 0
                for q in (4, 6, 8, 10):
                    f.px(x, y0 + q, CYAN)
        fr.append(f)
    return fr, 100


# ------------------------------------------------------------------ D22 stelle grandi che girano su se stesse
def d22():
    fr, n = [], 32
    conf = [(10, GOLD, (255, 90, 0), 0.0), (32, WHITE, (0, 120, 255), 1.05), (54, GOLD, (255, 90, 0), 2.1)]
    for i in range(n):
        f = Frame()
        tw(f, i, n=14, seed=742)
        for (cy, c1, c2, ph) in conf:
            th = i / float(n) * 2 * math.pi + ph
            k = math.cos(th)
            poly = nled.star_poly(0, 0, 10.2, 4.6)
            poly = [(px * max(0.12, abs(k)) * 0.86, py) for (px, py) in poly]
            col = c1 if k > 0 else c2
            for y in range(cy - 11, cy + 12):
                for x in range(W):
                    if nled.inside(x + .5 - 8, y + .5 - cy, poly):
                        d = math.hypot(x + .5 - 8, y + .5 - cy)
                        c = mix(col, WHITE, 0.55) if (x + .5 - 8) * (1 if math.sin(th) > 0 else -1) < -0.4 else col
                        if d < 1.8 and abs(k) > 0.5:
                            c = WHITE
                        f.px(x, y, c)
            if abs(k) > 0.93:
                for (ax, ay) in [(-7, -8), (7, -8), (-7, 7), (7, 7)]:
                    f.px(8 + ax, cy + ay, WHITE)
        fr.append(f)
    return fr, 90


SCENES = [
    ("D11_palline_che_riempiono", d11),
    ("D12_pallina_che_rimbalza", d12),
    ("D13_tre_palline_appese", d13),
    ("D14_albero_di_palline", d14),
    ("D15_albero_di_nastro_che_gira", d15),
    ("D16_albero_di_zucchero", d16),
    ("D17_bastoncini_a_cuore", d17),
    ("D18_rete_pacco_regalo", d18),
    ("D19_albero_esce_dal_regalo", d19),
    ("D20_regali_che_ballano", d20),
    ("D21_tre_campane", d21),
    ("D22_stelle_che_girano", d22),
]

if __name__ == '__main__':
    import kombo
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, fn in SCENES:
        fr, ms = fn()
        kombo.write(os.path.join(sys.argv[1], name + ".gif"), fr, [ms] * len(fr))
