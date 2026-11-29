#!/usr/bin/env python3
"""Babbo Natale GRANDE (tutta la larghezza della rete, 16 pixel): tre prove."""
import random
import vled
from vled import W, H, Frame, PAL, tw, vword

BEARD = (235, 235, 235)

TESTONE = [
    "...........ww...",
    "..........RRww..",
    ".........RRR....",
    "........RRRR....",
    ".......RRRRR....",
    ".....RRRRRRR....",
    "...RRRRRRRRRR...",
    "..RRRRRRRRRRRR..",
    ".wwwwwwwwwwwwww.",
    ".wwwwwwwwwwwwww.",
    "..SSSSSSSSSSSS..",
    "..SSKKSSSSKKSS..",
    "..SSKKSSSSKKSS..",
    "..SRSSSSSSSSRS..",
    ".wSSSSSRRSSSSSw.",
    ".wwwwwwwwwwwwww.",
    "wwwwww....wwwwww",
    "wwwwwwRRRRwwwwww",
    "wwwwwwwwwwwwwwww",
    ".wwwwwwwwwwwwww.",
    "..wwwwwwwwwwww..",
    "....wwwwwwww....",
    "......wwww......",
]

# corpo intero senza braccia (le braccia si disegnano a parte)
CORPO = [
    ".........ww.....",
    "........Rww.....",
    ".......RRR......",
    "......RRRR......",
    "....RRRRRRR.....",
    "...RRRRRRRRRR...",
    "...wwwwwwwwww...",
    "...SSSSSSSSSS...",
    "...SKKSSSSKKS...",
    "...SSSSRRSSSS...",
    "..wwwwwwwwwwww..",
    "..wwww....wwww..",
    "..wwwwwwwwwwww..",
    "...wwwwwwwwww...",
    "...RRwwwwwwRR...",
    "..RRRRwwwwRRRR..",
    "..RRRRRwwRRRRR..",
    "...RRRRwwRRRR...",
    "...RRRRwwRRRR...",
    "...RRRRwwRRRR...",
    "...KKKKYYKKKK...",
    "...RRRRwwRRRR...",
    "...RRRRwwRRRR...",
    "...wwwwwwwwww...",
    "...RRRR..RRRR...",
    "...RRRR..RRRR...",
    "...NNNN..NNNN...",
    "..NNNNN..NNNNN..",
]


def arms(f, x0, y0, left, right):
    """left/right: 'giu' (lungo il corpo), 'su' (alzato), 'saluto' (alzato e aperto)"""
    for side, pose in (('L', left), ('R', right)):
        xs = (0, 1) if side == 'L' else (14, 15)
        if pose == 'giu':
            for y in range(15, 20):
                for x in xs:
                    f.px(x0 + x, y0 + y, 'R')
            for x in xs:
                f.px(x0 + x, y0 + 20, 'w'); f.px(x0 + x, y0 + 21, 'w')
        else:
            top = 9 if pose == 'su' else 7
            for y in range(top + 2, 16):
                for x in xs:
                    f.px(x0 + x, y0 + y, 'R')
            gx = xs if pose == 'su' else ((0, 1) if side == 'L' else (14, 15))
            for x in gx:
                f.px(x0 + x, y0 + top, 'w'); f.px(x0 + x, y0 + top + 1, 'w')


def babbo(f, x, y, left='giu', right='giu', blink=False):
    f.blit(CORPO, x, y)
    if blink:
        f.px(x + 4, y + 8, 'S'); f.px(x + 5, y + 8, 'S'); f.px(x + 10, y + 8, 'S'); f.px(x + 11, y + 8, 'S')
    arms(f, x, y, left, right)


# ------------------------------------------------------------------ T1: testone che fa HO HO
def t1():
    fr = []
    for i in range(32):
        f = Frame()
        tw(f, i, n=10, seed=201, region=(0, 0, W, 4))
        f.blit(TESTONE, 0, 2)
        if i % 12 in (10, 11):                         # occhiolino
            for x in (4, 5, 10, 11):
                f.px(x, 13, 'S'); f.px(x, 14, 'S')
        if (i // 4) % 2 == 1:                          # bocca aperta: HO
            for x in range(6, 10):
                f.px(x, 2 + 18, 'K'); f.px(x, 2 + 19, 'R')
        k = i - 2
        if k >= 0:
            vword(f, "HO", lambda j: ['R', 'G'][(j + i // 4) % 2], True, shown=min(2, k // 4 + 1), y0=29)
        fr.append(f)
    return fr, 120


# ------------------------------------------------------------------ T2: Babbo intero che saluta
def t2():
    fr = []
    for i in range(32):
        f = Frame()
        tw(f, i, n=12, seed=202, region=(0, 0, W, 30))
        wave = (i // 3) % 2
        babbo(f, 0, 34, left='giu', right='saluto' if wave else 'su', blink=(i % 16 in (12, 13)))
        for x in range(W):
            f.px(x, 62, (110, 110, 130)); f.px(x, 63, (110, 110, 130))
        if i >= 4:
            vword(f, "HO", lambda j: ['R', 'G'][(j + i // 4) % 2], False, shown=min(2, (i - 4) // 4 + 1), y0=8)
        fr.append(f)
    return fr, 120


# ------------------------------------------------------------------ T3: Babbo grande si arrampica sul muro, saluta e ridiscende
CANOPY = [
    "....RRRRRRRR....",
    "..RRwwRRRRwwRR..",
    ".RRRwwRRRRwwRRR.",
    "RRRRwwRRRRwwRRRR",
    "R..R..R..R..R..R",
]


def t3():
    fr = []
    i = 0
    for y in range(H, -1, -4):                       # arrampicata libera, braccia alternate
        f = Frame(); tw(f, i, seed=203)
        a = i % 2 == 0
        babbo(f, 0, y, left='su' if a else 'giu', right='giu' if a else 'su')
        fr.append(f); i += 1
    for k in range(5):                               # in cima saluta
        f = Frame(); tw(f, i, seed=203)
        babbo(f, 0, 0, left='su', right='saluto' if k % 2 else 'su')
        fr.append(f); i += 1
    for y in range(4, H + 1, 4):                     # ridiscende arrampicandosi, braccia alternate
        f = Frame(); tw(f, i, seed=203)
        a = i % 2 == 0
        babbo(f, 0, y, left='su' if a else 'giu', right='giu' if a else 'su')
        fr.append(f); i += 1
    return fr, 100


SCENES = [
    ("B01_babbo_testone_HO", t1),
    ("B02_babbo_grande_saluta", t2),
    ("B03_babbo_grande_sale_scende", t3),
]
