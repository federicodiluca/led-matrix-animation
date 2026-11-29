#!/usr/bin/env python3
"""COMBO: piu' scene in una sola GIF (max 48 fotogrammi), ogni scena tenuta in movimento.
Uso: python3 kombo.py CARTELLA_USCITA"""
import os
import sys
import random
from PIL import Image
import vled, cled, bled, tled, gifw
from vled import Frame, W, H

MAXF = 48


def sub(frames, n, start=0, end=None):
    """n fotogrammi presi a intervalli regolari (l'animazione resta fluida ma piu' rapida)"""
    fr = frames[start:end]
    if n >= len(fr):
        return fr[:]
    return [fr[int(k * len(fr) / n)] for k in range(n)]


def chunk(frames, start, n):
    return frames[start:start + n]


def sparkle(seed):
    """fotogramma di passaggio: una pioggia di stelline"""
    f = Frame()
    rng = random.Random(seed)
    for _ in range(26):
        f.px(rng.randrange(W), rng.randrange(H), rng.choice(['w', 'Y', 'C', 'P', 'R', 'G']))
    return f


S = {}  # cache scene


def sc(key):
    if key not in S:
        S[key] = {
            'testone': bled.t1, 'babbo_saluta': bled.t2, 'babbo_sale': bled.t3,
            'albero': vled.scene_albero, 'albero_costr': tled.a1, 'albero_spirale': tled.a2,
            'albero_arcob': tled.a4, 'albero_vento': tled.a5, 'albero_contorno': tled.a7, 'albero_neve': tled.a8,
            'pupazzo': vled.scene_pupazzo, 'regali': vled.scene_regali, 'slitta': vled.scene_luna_slitta,
            'cometa': vled.scene_cometa, 'bastoncino': cled.c06, 'pallina': cled.c07, 'rudolph': cled.c08,
            'fiocco': cled.c10, 'pioggia': cled.c11, 'camino': cled.c05,
        }[key]()[0]
    return S[key]


def combo(parts, ms=110, trans=True):
    fr = []
    for pi, p in enumerate(parts):
        if trans and pi > 0:
            fr.append(sparkle(pi * 17))
        fr += p
    return fr, [ms] * len(fr)


# --------------------------------------------------------------- le combo di Natale
# 3 scene da ~15 fotogrammi a 140 ms = circa 2 secondi a scena, 6,5 secondi in tutto
def k01():   # Babbo testone -> albero -> pupazzo
    return combo([sub(sc('testone'), 15), sub(sc('albero'), 15), sub(sc('pupazzo'), 16)], 140)


def k02():   # l'albero si costruisce -> Babbo grande saluta -> slitta sotto la luna
    return combo([sub(sc('albero_costr'), 17), sub(sc('babbo_saluta'), 14), chunk(sc('slitta'), 0, 14)], 140)


def k03():   # fiocco -> pallina -> albero con la neve sui rami
    return combo([sub(sc('fiocco'), 12), sub(sc('pallina'), 16), sub(sc('albero_neve'), 18)], 140)


def k04():   # Babbo grande sale -> Rudolph -> albero arcobaleno
    return combo([sub(sc('babbo_sale'), 16, 0, 32), sub(sc('rudolph'), 14), sub(sc('albero_arcob'), 16)], 140)


def k05():   # notte: cometa -> slitta -> albero contorno
    return combo([sub(sc('cometa'), 14, 0, 42), chunk(sc('slitta'), 14, 14), sub(sc('albero_contorno'), 18)], 140)


def k06():   # torre di regali -> bastoncino -> albero con festone
    return combo([sub(sc('regali'), 15, 7, 48), sub(sc('bastoncino'), 14), sub(sc('albero_spirale'), 17)], 140)


def k07():   # giro veloce: 5 scene brevi
    return combo([sub(sc('testone'), 9), sub(sc('albero_spirale'), 8), sub(sc('pupazzo'), 8),
                  sub(sc('rudolph'), 8), sub(sc('pallina'), 10)], 110)


COMBO_NATALE = [
    ("K01_babbo_albero_pupazzo", k01),
    ("K02_albero_si_accende_babbo_slitta", k02),
    ("K03_fiocco_pallina_albero_neve", k03),
    ("K04_babbo_sale_rudolph_albero_arcobaleno", k04),
    ("K05_notte_cometa_slitta_albero", k05),
    ("K06_regali_bastoncino_albero_festone", k06),
    ("K07_giro_veloce_5_scene", k07),
]


def write(path, frames, delays):
    assert len(frames) <= MAXF, (path, len(frames))
    for k in range(len(frames)):
        assert frames[k].p != frames[(k + 1) % len(frames)].p, (path, k)
    imgs = [f.img().transpose(Image.ROTATE_270) for f in frames]
    cols, idx = [], {}
    for im in imgs:
        for c in set(im.getdata()):
            if c not in idx:
                idx[c] = len(cols); cols.append(c)
    gifw.write_gif(path, [[idx[c] for c in im.getdata()] for im in imgs], cols, imgs[0].size, delays)
    g = Image.open(path)
    assert g.n_frames == len(frames)
    for k in range(g.n_frames):
        g.seek(k)
        assert list(g.convert('RGB').getdata()) == list(imgs[k].getdata())
    print("%-44s %2d fotogrammi  %4.1f s" % (os.path.basename(path), len(frames), sum(delays) / 1000))


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for name, fn in COMBO_NATALE:
        write(os.path.join(out, name + ".gif"), *fn())
