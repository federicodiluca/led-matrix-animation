#!/usr/bin/env python3
"""Anteprima a LED (puntini su sfondo nero) di alcuni fotogrammi di ogni scena, per controllo visivo."""
import sys
from PIL import Image, ImageDraw, ImageFont
import led

CELL = 10


def led_img(frame, cell=CELL, r=None):
    r = r if r is not None else cell * 0.36
    im = Image.new('RGB', (led.W * cell, led.H * cell), (0, 0, 0))
    d = ImageDraw.Draw(im)
    for y in range(led.H):
        for x in range(led.W):
            c = frame.p[y][x]
            cx, cy = x * cell + cell / 2, y * cell + cell / 2
            if c == led.K:
                d.ellipse([cx - 1, cy - 1, cx + 1, cy + 1], fill=(22, 22, 22))
            else:
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    return im


def sheet(names, picks, path):
    font = ImageFont.load_default()
    rows = []
    for name, scene in led.SCENES:
        if names and name not in names:
            continue
        frames, dur = scene()
        n = len(frames)
        idx = [int(p * (n - 1)) for p in picks]
        rows.append((name, [led_img(frames[i], 6) for i in idx], idx, n))
    wcell = led.W * 6
    out = Image.new('RGB', (wcell * len(picks) + 6 * (len(picks) - 1), (led.H * 6 + 16) * len(rows)), (40, 40, 40))
    d = ImageDraw.Draw(out)
    for ri, (name, ims, idx, n) in enumerate(rows):
        y0 = ri * (led.H * 6 + 16)
        d.text((2, y0 + 2), "%s  (frames %d: %s)" % (name, n, idx), fill=(255, 255, 255), font=font)
        for ci, im in enumerate(ims):
            out.paste(im, (ci * (wcell + 6), y0 + 14))
    out.save(path)


if __name__ == '__main__':
    path = sys.argv[1]
    names = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] else None
    picks = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [0.15, 0.5, 0.85]
    sheet(names, picks, path)
