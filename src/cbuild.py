#!/usr/bin/env python3
"""Genera le GIF finali: disegnate in verticale 16x64 e salvate RUOTATE in senso orario (64x16) per l'app.
Uso: python3 cbuild.py CARTELLA_USCITA [prefissi,separati,da,virgola]"""
import os, sys, shutil
from PIL import Image, ImageDraw, ImageFont
import vled, cled, bled, tled, led, gifw
from preview import led_img

OUT = sys.argv[1]
ONLY = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] else None
ROT = Image.ROTATE_270          # rotazione oraria
MAXF = 48

def to_gif(path, frames, dur):
    imgs = [fr.img().transpose(ROT) for fr in frames]
    cols, idx = [], {}
    for im in imgs:
        for c in set(im.getdata()):
            if c not in idx:
                idx[c] = len(cols); cols.append(c)
    gifw.write_gif(path, [[idx[c] for c in im.getdata()] for im in imgs], cols, imgs[0].size, dur)
    g = Image.open(path)
    assert g.n_frames == len(imgs)
    for k in range(g.n_frames):
        g.seek(k)
        assert list(g.convert('RGB').getdata()) == list(imgs[k].getdata()), (path, k)

os.makedirs(OUT, exist_ok=True)
scenes = []
for name, fn in vled.SCENES + cled.SCENES + bled.SCENES + tled.SCENES:
    if ONLY and not any(name.startswith(p) for p in ONLY):
        continue
    frames, dur = fn()
    assert len(frames) <= MAXF, (name, len(frames))
    for k in range(len(frames)):
        assert frames[k].p != frames[(k + 1) % len(frames)].p, (name, k)
    to_gif(os.path.join(OUT, name + ".gif"), frames, dur)
    lit = sum(f.lit() for f in frames) / len(frames) / (16 * 64) * 100
    print("%-28s %2d fotogrammi  %4.1f s  LED accesi %4.1f%%" % (name, len(frames), len(frames) * dur / 1000, lit))
    scenes.append((name, frames, dur))

# anteprima dritta (come si vede la rete appesa)
cell, gap, lab = 5, 8, 12
wc, hc = 16 * cell, 64 * cell
per_row = 10
rows = (len(scenes) + per_row - 1) // per_row
Wp = per_row * (wc + gap) + gap
Hp = rows * (hc + lab + gap) + gap
steps = max(int(len(fr) * d / 100) for _, fr, d in scenes)
pre, cache = [], {}
for t in range(steps):
    im = Image.new('RGB', (Wp, Hp), (30, 30, 30))
    dr = ImageDraw.Draw(im)
    for si, (name, frames, dur) in enumerate(scenes):
        i = (t * 100 // dur) % len(frames)
        if (si, i) not in cache:
            cache[(si, i)] = led_img(frames[i], cell, cell * 0.38)
        r, c = divmod(si, per_row)
        x0, y0 = gap + c * (wc + gap), gap + r * (hc + lab + gap)
        dr.text((x0, y0), name[:3], fill=(255, 255, 255))
        im.paste(cache[(si, i)], (x0, y0 + lab))
    pre.append(im.convert('P', palette=Image.ADAPTIVE, colors=128, dither=Image.NONE))
pre[0].save(os.path.join(OUT, "_anteprima.gif"), save_all=True, append_images=pre[1:], duration=100, loop=0)
print("ok", len(scenes))
