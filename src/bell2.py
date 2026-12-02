#!/usr/bin/env python3
"""Candele di altri colori, campana senza scritta con qualcosa sotto (regali, Babbo, candela)."""
import math
import random
import bled
import gled
import nled
from vled import W, H, Frame, tw

SEQ = [0, 1, 2, 2, 1, 0, -1, -2, -2, -1]


def candela_colori(body, shade, drip, plate, plate2):
    def n():
        fr = []
        for i in range(24):
            rng = random.Random(1000 + i)
            f = Frame()
            tw(f, i, n=10, seed=501, region=(0, 0, W, 14))
            for _ in range(6):
                a = rng.random() * 2 * math.pi
                r = 6 + rng.random() * 2
                f.px(int(7.5 + math.cos(a) * r), int(22 + math.sin(a) * r), (90, 35, 0))
            h = 10 + rng.choice([0, 1, 1, 2])
            sway = rng.choice([-1, 0, 0, 1]) * 0.8
            nled.flame(f, 8.0, 28, h, sway, rng)
            f.px(7, 29, (60, 60, 60)); f.px(8, 29, (60, 60, 60))
            for y in range(30, 58):
                for x in range(4, 12):
                    c = body
                    if x == 4 or (x == 10 and y > 34):
                        c = shade
                    if y < 33 + (2 if x in (6, 7) else 0) and x in (5, 6, 7, 9):
                        c = drip
                    f.px(x, y, c)
            for x in range(1, 15):
                f.px(x, 58, plate); f.px(x, 59, plate2)
            for (x, y) in [(0, 61), (1, 60), (2, 61), (3, 60), (12, 60), (13, 61), (14, 60), (15, 61),
                           (1, 62), (2, 62), (13, 62), (14, 62)]:
                f.px(x, y, 'G')
            for (x, y) in [(4, 61), (5, 62), (11, 61), (10, 62)]:
                f.px(x, y, 'R')
            fr.append(f)
        return fr, 100
    return n


CREMA = ((245, 232, 195), (190, 170, 120), 'w', 'Y', (180, 120, 0))
BLU = ('B', (0, 40, 150), 'w', 'W', (120, 120, 140))
VERDE = ('G', (0, 120, 25), 'w', 'Y', (180, 120, 0))
ORO = ((255, 190, 0), (170, 110, 0), (255, 240, 170), 'W', (120, 120, 140))

n12 = candela_colori(*CREMA)
n13 = candela_colori(*BLU)
n14 = candela_colori(*VERDE)
n15 = candela_colori(*ORO)


def bell_top(f, i):
    s = SEQ[i % 10]
    for (x, y) in [(5, 2), (6, 3), (7, 3), (8, 3), (9, 3), (10, 2), (4, 1), (11, 1), (4, 3), (11, 3),
                   (5, 4), (10, 4), (7, 4), (8, 4), (7, 5), (8, 5)]:
        f.px(x, y, 'R')
    for y in range(5, 8):
        f.px(7 + (s > 0), y, (150, 0, 0))
    nled.bell(f, 8 + s, 8, i)
    f.px(int(8 - s * 0.7), 23, 'O'); f.px(int(8 - s * 0.7), 24, 'O'); f.px(int(8 - s * 0.7) - 1, 24, 'O')
    if abs(s) == 2:
        side = 1 if s > 0 else -1
        for k, r in enumerate((3, 5)):
            for a in range(-2, 3):
                x = int(8 + side * (6 + r))
                f.px(min(15, max(0, x)), 16 + a * 2 + k, 'C')


def under_regali(f, i):
    f.blit(gled.gift_rows(1, 16, 13), 0, 51)
    f.blit(gled.gift_rows(0, 13, 11), 1, 43 - (1 if i % 10 in (3, 4) else 0))
    f.blit(gled.gift_rows(2, 9, 9), 3, 37 - (2 if i % 10 in (7, 8) else 0))


def under_babbo(f, i):
    y0 = 40
    f.blit(bled.TESTONE, 0, y0)
    if i % 12 in (10, 11):
        for x in (4, 5, 10, 11):
            f.px(x, y0 + 11, 'S'); f.px(x, y0 + 12, 'S')
    if (i // 4) % 2 == 1:
        for x in range(6, 10):
            f.px(x, y0 + 18, 'K'); f.px(x, y0 + 19, 'R')


def under_candela(f, i):
    rng = random.Random(3000 + i)
    h = 8 + rng.choice([0, 1, 1, 2])
    sway = rng.choice([-1, 0, 0, 1]) * 0.8
    nled.flame(f, 8.0, 44, h, sway, rng, wmax=2.4)
    f.px(7, 45, (60, 60, 60)); f.px(8, 45, (60, 60, 60))
    body, shade, drip = CREMA[0], CREMA[1], CREMA[2]
    for y in range(46, 59):
        for x in range(5, 11):
            c = body
            if x == 5 or (x == 9 and y > 49):
                c = shade
            if y < 49 + (2 if x in (6, 7) else 0) and x in (6, 8):
                c = drip
            f.px(x, y, c)
    for x in range(2, 14):
        f.px(x, 59, 'Y'); f.px(x, 60, (180, 120, 0))
    for (x, y) in [(0, 62), (1, 61), (2, 62), (3, 61), (12, 61), (13, 62), (14, 61), (15, 62)]:
        f.px(x, y, 'G')
    for (x, y) in [(4, 62), (11, 62)]:
        f.px(x, y, 'R')


def campana_con(under, seed):
    def n():
        fr = []
        for i in range(30):
            f = Frame()
            tw(f, i, n=10, seed=seed)
            under(f, i)
            bell_top(f, i)
            fr.append(f)
        return fr, 110
    return n


n16 = campana_con(under_regali, 520)
n17 = campana_con(under_babbo, 521)
n18 = campana_con(under_candela, 522)

SCENES = [
    ("N12_candela_crema", n12, "06_Decorazioni_inverno"),
    ("N13_candela_blu", n13, "06_Decorazioni_inverno"),
    ("N14_candela_verde", n14, "06_Decorazioni_inverno"),
    ("N15_candela_oro", n15, "06_Decorazioni_inverno"),
    ("N16_campana_e_regali", n16, "06_Decorazioni_inverno"),
    ("N17_campana_e_babbo", n17, "06_Decorazioni_inverno"),
    ("N18_campana_e_candela", n18, "06_Decorazioni_inverno"),
]
