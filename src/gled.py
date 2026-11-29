#!/usr/bin/env python3
"""Regali GRANDI (larghi quasi quanto la rete) e scene che li usano."""
import random
import vled
import bled
from vled import W, H, Frame, PAL, tw

GREY = (110, 110, 130)


def big_gift(box, ribbon, w=16, h=13):
    """pacco largo w, alto h: fiocco a due anelli in cima, nastro a croce"""
    rows = []
    cx = w // 2
    bow = [
        "." * (cx - 5) + "RR...RR" + "." * (w - cx - 2),
        "." * (cx - 5) + "R.R.R.R" + "." * (w - cx - 2),
        "." * (cx - 5) + ".RRRRR." + "." * (w - cx - 2),
    ]
    rows += [r[:w].replace('R', ribbon) for r in bow]
    for y in range(h - 3):
        r = ""
        for x in range(w):
            edge = x in (0, w - 1)
            if y == 0:
                r += ribbon if x in (cx - 1, cx) else ('w' if not edge else box)   # coperchio chiaro
            elif x in (cx - 1, cx) or y == (h - 3) // 2:
                r += ribbon
            else:
                r += box
        rows.append(r)
    return rows


GIFTS = [('R', 'Y'), ('B', 'w'), ('G', 'Y'), ('P', 'w'), ('O', 'w'), ('C', 'Y')]


def gift_rows(k, w=16, h=13):
    box, rib = GIFTS[k % len(GIFTS)]
    return big_gift(box, rib, w, h)


# ------------------------------------------------------------------ V10 (nuovo): torre di regali grandi
def v10():
    fr = []
    hs = [13, 12, 11, 11]
    ws = [16, 14, 12, 10]
    tops = []
    y = 63
    for k in range(4):
        y -= hs[k]
        tops.append(y + 1)
    for i in range(46):
        f = Frame()
        tw(f, i, n=10, seed=610, region=(0, 0, W, 14))
        for k in range(4):
            t0 = k * 9
            t = i - t0
            if t < 0:
                continue
            ty = tops[k]
            y = min(ty, -hs[k] + t * 7)
            bounce = 1 if (y == ty and t * 7 - hs[k] - ty < 7 and t > 0) else 0
            f.blit(gift_rows(k, ws[k], hs[k]), (W - ws[k]) // 2, y - bounce)
        if i >= 38:
            rng = random.Random(i)
            for _ in range(7):
                f.px(rng.randrange(W), rng.randrange(0, 18), rng.choice(['w', 'Y', 'C', 'P']))
        fr.append(f)
    return fr, 110


# ------------------------------------------------------------------ N09 (nuovo): Babbo grande che lancia regali grandi
def n09():
    fr = []
    land = [50, 37]
    for i in range(44):
        f = Frame()
        tw(f, i, n=6, seed=611, region=(0, 30, W, 30))
        throw = i % 14 < 2
        bled.babbo(f, 0, 0, left='giu', right='saluto' if throw else 'su', blink=(i % 16 == 12))
        for g in range(2):
            t = i - 4 - g * 14
            if t < 0:
                continue
            y = min(land[g], 18 + t * t // 2 + t * 2)
            f.blit(gift_rows(g * 2, 16 - g * 2, 13), g, y)
        if i >= 36:
            rng = random.Random(i)
            for _ in range(5):
                f.px(rng.randrange(W), rng.randrange(28, 36), rng.choice(['w', 'Y', 'C']))
        for x in range(W):
            f.px(x, 63, GREY)
        fr.append(f)
    return fr, 110
