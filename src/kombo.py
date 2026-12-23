#!/usr/bin/env python3
"""COMBO: piu' scene in una sola GIF (max 48 fotogrammi), ogni scena tenuta in movimento.
Uso: python3 kombo.py CARTELLA_USCITA"""
import os
import sys
import random
from PIL import Image
import vled, cled, bled, tled, nled, gled, bell2, gifw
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
            'pupazzo': vled.scene_pupazzo, 'regali': gled.v10, 'slitta': vled.scene_luna_slitta,
            'cometa': vled.scene_cometa, 'bastoncino': cled.c06, 'pallina': cled.c07, 'rudolph': cled.c08,
            'fiocco': cled.c10,  'pioggia': cled.c11, 'camino': cled.c05,
            'candela': nled.n01, 'caminetto': nled.n07, 'tazza': nled.n06, 'ghirlanda': nled.n04,
            'campana': nled.n02, 'campana_regali': bell2.n16, 'campana_babbo': bell2.n17, 'campana_candela': bell2.n18, 'stella': nled.n03,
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
# 2 scene per combo, circa 3 secondi l'una, con una dissolvenza di 2 fotogrammi tra le due
def dim(f, k):
    g = Frame()
    for y in range(H):
        for x in range(W):
            r, gg, b = f.p[y][x]
            g.p[y][x] = (int(r * k), int(gg * k), int(b * k))
    return g


def combo2(a, b, ms=130):
    fr = a + [dim(a[-1], 0.45), dim(b[0], 0.45)] + b + [dim(b[-1], 0.45), dim(a[0], 0.45)]
    return fr, [ms] * len(fr)


def k01():   # Babbo testone -> albero con le luci
    return combo2(sub(sc('testone'), 20), sub(sc('albero'), 20))


def k02():   # l'albero si costruisce -> Babbo grande saluta
    return combo2(sub(sc('albero_costr'), 22), sub(sc('babbo_saluta'), 18))


def k03():   # pupazzo -> albero con la neve sui rami
    return combo2(sub(sc('pupazzo'), 20), sub(sc('albero_neve'), 20))


def k04():   # Rudolph -> albero arcobaleno
    return combo2(sub(sc('rudolph'), 20), sub(sc('albero_arcob'), 20))


def k05():   # notte: stella cometa -> candela
    return combo2(sub(sc('cometa'), 20, 0, 42), sub(sc('candela'), 20))


def k06():   # regali grandi -> albero col festone
    return combo2(sub(sc('regali'), 20, 0, 46), sub(sc('albero_spirale'), 20))


def k07():   # caminetto -> cioccolata calda
    return combo2(sub(sc('caminetto'), 20), sub(sc('tazza'), 20))


def k08():   # albero col festone (A02) -> pallina che oscilla (C07)
    return combo2(sub(sc('albero_spirale'), 20), sub(sc('pallina'), 20))


def k09():   # Rudolph -> albero col festone (A02)
    return combo2(sub(sc('rudolph'), 20), sub(sc('albero_spirale'), 20))


def k10():   # Rudolph -> albero al vento (A05)
    return combo2(sub(sc('rudolph'), 20), sub(sc('albero_vento'), 20))


def k12():   # campana DIN DON (N02) -> albero col festone (A02)
    return combo2(sub(sc('campana'), 20), sub(sc('albero_spirale'), 20))


def k13():   # albero col festone (A02) -> slitta e luna (V11)
    return combo2(sub(sc('albero_spirale'), 20), sub(sc('slitta'), 20))


def k14():   # albero col festone (A02) -> stella grande (N03)
    return combo2(sub(sc('albero_spirale'), 20), sub(sc('stella'), 20))


def k15():   # stella grande (N03) -> albero al vento (A05)
    return combo2(sub(sc('stella'), 20), sub(sc('albero_vento'), 20))


def k16():   # stella cometa (V09) -> albero al vento (A05)
    return combo2(sub(sc('cometa'), 20, 0, 42), sub(sc('albero_vento'), 20))


def k17():   # candela (N01) -> regali grandi che si impilano (V10)
    return combo2(sub(sc('candela'), 20), sub(sc('regali'), 20, 0, 46))

def k18():   # regali che si impilano -> bastoncino di zucchero
    return combo2(sub(sc('regali'), 20, 0, 46), sub(sc('bastoncino'), 20))


def k19():   # campana e regali -> pallina che oscilla
    return combo2(sub(sc('campana_regali'), 20), sub(sc('pallina'), 20))


def k20():   # campana e regali -> slitta e luna
    return combo2(sub(sc('campana_regali'), 20), sub(sc('slitta'), 20))


def k21():   # campana e Babbo -> pallina
    return combo2(sub(sc('campana_babbo'), 20), sub(sc('pallina'), 20))


def k22():   # campana e Babbo -> slitta e luna
    return combo2(sub(sc('campana_babbo'), 20), sub(sc('slitta'), 20))


def k23():   # campana e candela -> pallina
    return combo2(sub(sc('campana_candela'), 20), sub(sc('pallina'), 20))


def k24():   # campana e candela -> slitta e luna
    return combo2(sub(sc('campana_candela'), 20), sub(sc('slitta'), 20))

def k25():   # pallina che oscilla (C07) -> albero al vento (A05)
    return combo2(sub(sc('pallina'), 20), sub(sc('albero_vento'), 20))


# ------------------------------------------------------------ combo con le scene nuove (serie D, E)
def pick(frames, idx):
    return [frames[k] for k in idx]


def k26():   # pupazzo che si costruisce (D25) -> albero di nastro che gira (D15)
    import eled, fled
    a = pick(eled.d25()[0], [1, 3, 5, 7, 8, 10, 12, 13, 15, 17, 19, 21, 23, 25, 27, 28, 30, 32, 33, 35, 36, 38, 39])
    return combo2(a, chunk(fled.d15()[0], 0, 21), 120)


def k27():   # pallina che rimbalza (D12) -> schiaccianoci che marcia (D01)
    import dled, fled
    return combo2(chunk(fled.d12()[0], 0, 24), chunk(dled.d01()[0], 0, 20), 105)


def k28():   # lanterna nella neve (D03) -> tre palline appese (D13)
    import dled, fled
    return combo2(chunk(dled.d03()[0], 0, 22), chunk(fled.d13()[0], 0, 22), 110)


def k29():   # 3-2-1 (C04) -> il 2026 diventa 2027 (E01)
    import hled
    a = pick(cled.c04()[0], [d * 10 + k for d in range(3) for k in (0, 2, 4, 6, 8, 9)])
    b = pick(hled.e01()[0], [6, 8] + list(range(9, 19)) + list(range(20, 34)))
    return combo2(a, b, 125)


def k30():   # fuochi grandi (E02) -> brindisi (E03)
    import hled
    return combo2(sub(hled.e02()[0], 24, 0, 46), chunk(hled.e03()[0], 12, 20), 110)


def k31():   # spumante che stappa (N10) -> il calice si riempie (E07)
    import hled
    return combo2(pick(nled.n10()[0], [4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 16, 18, 21, 24, 27, 30, 33, 36, 39, 42]), sub(hled.e07()[0], 24, 0, 42), 120)


def k32():   # cupola di vetro (D02) -> schiaccianoci che marcia (D01)
    import dled
    return combo2(chunk(dled.d02()[0], 0, 24), chunk(dled.d01()[0], 0, 20), 115)


def k33():   # folletto che balla (D06) -> campanile di notte (D07)
    import dled
    return combo2(chunk(dled.d06()[0], 0, 24), chunk(dled.d07()[0], 0, 20), 105)


def k34():   # regali che ballano (D20) -> pupazzo che si costruisce (D25)
    import eled, fled
    b = pick(eled.d25()[0], [1, 3, 5, 7, 8, 10, 12, 13, 15, 17, 19, 21, 23, 25, 27, 28, 30, 32, 33, 35, 36, 38, 39])
    return combo2(chunk(fled.d20()[0], 0, 20), b, 115)


COMBO_NATALE = [
    ("K01_babbo_testone_albero", k01),
    ("K02_albero_si_costruisce_babbo_saluta", k02),
    ("K03_pupazzo_albero_neve", k03),
    ("K05_cometa_candela", k05),
    ("K08_albero_festone_pallina", k08),
    ("K09_rudolph_albero_festone", k09),
    ("K10_rudolph_albero_vento", k10),
    ("K12_campana_albero_festone", k12),
    ("K13_albero_festone_slitta_luna", k13),
    ("K14_albero_festone_stella", k14),
    ("K15_stella_albero_vento", k15),
    ("K16_cometa_albero_vento", k16),
    ("K17_candela_regali", k17),
    ("K18_regali_bastoncino", k18),
    ("K19_campana_regali_pallina", k19),
    ("K20_campana_regali_slitta", k20),
    ("K21_campana_babbo_pallina", k21),
    ("K22_campana_babbo_slitta", k22),
    ("K23_campana_candela_pallina", k23),
    ("K24_campana_candela_slitta", k24),
    ("K25_pallina_albero_vento", k25),
    ("K26_pupazzo_albero_di_nastro", k26),
    ("K27_pallina_rimbalza_schiaccianoci", k27),
    ("K28_lanterna_palline_appese", k28),
    ("K32_cupola_schiaccianoci", k32),
    ("K33_folletto_campanile", k33),
    ("K34_regali_pupazzo", k34),
]
COMBO_CAPODANNO = [
    ("K29_321_e_2027", k29),
    ("K30_fuochi_brindisi", k30),
    ("K31_spumante_calice", k31),
]


def write(path, frames, delays):
    assert len(frames) <= MAXF, (path, len(frames))
    for k in range(len(frames)):
        assert frames[k].p != frames[(k + 1) % len(frames)].p, (path, k)
    imgs = [f.img().transpose(Image.ROTATE_270) for f in frames]
    step = 1                                                               # max 256 colori: si arrotondano le sfumature
    while len(set(c for im in imgs for c in im.getdata())) > 255:
        step = 4 if step == 1 else step + 2
        imgs = [f.img().transpose(Image.ROTATE_270).point(lambda v: min(255, int(round(v / float(step))) * step)) for f in frames]
    for k in range(len(imgs)):
        assert imgs[k].tobytes() != imgs[(k + 1) % len(imgs)].tobytes(), (path, 'arrotondato', k)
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
    for name, fn in COMBO_NATALE + COMBO_CAPODANNO:
        write(os.path.join(out, name + ".gif"), *fn())
