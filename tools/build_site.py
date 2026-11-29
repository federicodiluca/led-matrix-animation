#!/usr/bin/env python3
"""Genera il sito a partire dalle GIF in gif/<cartella>/<CODICE_nome>.gif.

- anteprime/<CODICE>.gif     anteprima dritta (come appare la rete appesa), LED disegnati a puntini
- index.html                 catalogo diviso per cartella
- favicon.svg, favicon-32.png, apple-touch-icon.png, og.png (immagine per la condivisione)

Uso (dalla radice del repository):  python3 tools/build_site.py
"""
import html
import json
import os
import random
import shutil
import sys
from PIL import Image, ImageDraw, ImageFont, ImageSequence

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icons  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GIF_DIR = os.path.join(ROOT, "gif")
PREV_DIR = os.path.join(ROOT, "anteprime")
SITE = "https://led-matrix-animation.federicodiluca.com"
CELL = 8           # pixel per LED nell'anteprima
DOT = 0.40         # raggio del puntino rispetto alla cella
OFF = (20, 20, 24)
BG = (11, 13, 18)


def pretty(s):
    return s.replace("_", " ").strip()


def label_folder(folder):
    parts = folder.split("_", 1)
    return pretty(parts[1]) if len(parts) == 2 and parts[0].isdigit() else pretty(folder)


def split_name(stem):
    code, _, rest = stem.partition("_")
    name = pretty(rest) if rest else stem
    return code, name[:1].upper() + name[1:]


def upright(fr):
    return fr.convert("RGB").transpose(Image.ROTATE_90)


def led_frame(up, cell=CELL, bg=(0, 0, 0)):
    w, h = up.size
    im = Image.new("RGB", (w * cell, h * cell), bg)
    d = ImageDraw.Draw(im)
    r = cell * DOT
    px = up.load()
    for y in range(h):
        for x in range(w):
            c = px[x, y]
            cx, cy = x * cell + cell / 2, y * cell + cell / 2
            if c == (0, 0, 0):
                d.ellipse([cx - 1, cy - 1, cx + 1, cy + 1], fill=OFF)
            else:
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    return im


def make_preview(src, dst):
    g = Image.open(src)
    frames, durs, ups = [], [], []
    for fr in ImageSequence.Iterator(g):
        up = upright(fr)
        ups.append(up)
        frames.append(led_frame(up))
        durs.append(fr.info.get("duration", g.info.get("duration", 100)))
    pal = [f.convert("P", palette=Image.ADAPTIVE, colors=64, dither=Image.NONE) for f in frames]
    pal[0].save(dst, save_all=True, append_images=pal[1:], duration=durs, loop=0, optimize=False, disposal=1)
    # fotogramma piu' "pieno" (per l'immagine di condivisione)
    best = max(ups, key=lambda u: sum(1 for c in u.getdata() if c != (0, 0, 0)))
    return len(frames), sum(durs), best


# ------------------------------------------------------------------ icone e immagini del sito
def draw_pattern(rows, size, bg=BG, pad=0.12, radius=0.2):
    n = len(rows) + 3
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * radius), fill=bg)
    cell = size / float(n)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == '.':
                continue
            c = icons.COL[ch]
            cx, cy = (x + 1.5 + .5) * cell, (y + 1.5 + .5) * cell
            r = cell * 0.44
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    return im


def font(size, bold=True):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def led_text(d, text, x0, y0, cell, colors):
    """scritta con il font 5x7 delle animazioni, a puntini"""
    sys.path.insert(0, os.path.join(ROOT, "src"))
    from led import FONT
    x = x0
    for k, ch in enumerate(text):
        if ch == ' ':
            x += 4 * cell
            continue
        g = FONT[ch]
        c = colors[k % len(colors)]
        for j, row in enumerate(g):
            for i, b in enumerate(row):
                cx, cy = x + i * cell + cell / 2, y0 + j * cell + cell / 2
                if b == '#':
                    d.ellipse([cx - cell * .42, cy - cell * .42, cx + cell * .42, cy + cell * .42], fill=c)
        x += (len(g[0]) + 1) * cell
    return x


def make_og(samples, path):
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    for y in range(0, H, 16):                                   # griglia di puntini spenti
        for x in range(0, W, 16):
            d.point((x + 8, y + 8), fill=(28, 32, 42))
    led_text(d, "ANIMAZIONI LED", 64, 56, 11, [(255, 59, 59), (255, 190, 26), (34, 197, 94), (34, 211, 238)])
    d.text((66, 156), "GIF natalizie per una rete LED 16×64 appesa in verticale", font=font(30, False),
           fill=(200, 205, 216))
    n = len(samples)
    cell = 5
    w1, h1 = 16 * cell, 64 * cell
    gap = (W - 2 * 64 - n * w1) / float(max(1, n - 1))
    for k, up in enumerate(samples):
        x = int(64 + k * (w1 + gap))
        im.paste(led_frame(up, cell), (x, 230))
    d.text((66, H - 52), "led-matrix-animation.federicodiluca.com", font=font(22, False), fill=(141, 149, 167))
    im.save(path, optimize=True)


def led_strip(n=48, seed=7):
    rng = random.Random(seed)
    cols = ['#ff3b3b', '#ffbe1a', '#22c55e', '#22d3ee', '#ff2d95', '#3b82f6', '#f4f6fb']
    return "".join('<i style="--c:%s;--d:%.2fs"></i>' % (cols[k % len(cols)], rng.random() * 2.4) for k in range(n))


def main():
    if os.path.exists(PREV_DIR):
        shutil.rmtree(PREV_DIR)
    os.makedirs(PREV_DIR)
    cats, best = [], {}
    for folder in sorted(os.listdir(GIF_DIR)):
        fdir = os.path.join(GIF_DIR, folder)
        if not os.path.isdir(fdir) or folder.startswith(("_", ".")):
            continue                     # le cartelle che iniziano con _ sono private: mai sul sito
        items = []
        for fn in sorted(os.listdir(fdir)):
            if not fn.lower().endswith(".gif") or fn.startswith("_"):
                continue
            stem = fn[:-4]
            code, name = split_name(stem)
            n, ms, b = make_preview(os.path.join(fdir, fn), os.path.join(PREV_DIR, code + ".gif"))
            best[code] = b
            items.append({"code": code, "name": name, "file": fn, "folder": folder,
                          "frames": n, "secs": round(ms / 1000.0, 1)})
        if items:
            cats.append({"folder": folder, "label": label_folder(folder), "items": items})
    total = sum(len(c["items"]) for c in cats)
    with open(os.path.join(ROOT, "catalogo.json"), "w", encoding="utf-8") as fh:
        json.dump(cats, fh, ensure_ascii=False, indent=1)

    # favicon e immagine di condivisione
    with open(os.path.join(ROOT, "favicon.svg"), "w") as fh:
        fh.write(icons.favicon_svg())
    draw_pattern(icons.CAT['alber'], 32 * 4).resize((32, 32), Image.LANCZOS).save(os.path.join(ROOT, "favicon-32.png"))
    draw_pattern(icons.CAT['alber'], 180, radius=0.0).convert("RGB").save(os.path.join(ROOT, "apple-touch-icon.png"))
    prefer = ["B01", "A04", "N07", "V08", "N10", "A02", "N01", "C08", "N05", "N04"]
    samples = [best[c] for c in prefer if c in best]
    for c in best:
        if len(samples) >= 10:
            break
        if best[c] not in samples:
            samples.append(best[c])
    make_og(samples[:10], os.path.join(ROOT, "og.png"))

    tpl = open(os.path.join(ROOT, "tools", "template.html"), encoding="utf-8").read()
    nav = "\n".join('<a class="chip" href="#%s">%s%s <span>%d</span></a>' % (
        c["folder"], icons.cat_icon(c["folder"], 16), html.escape(c["label"]), len(c["items"])) for c in cats)
    dl = icons.svg(icons.UI['scarica'], 12)
    secs = []
    for c in cats:
        cards = []
        for it in c["items"]:
            cards.append(
                '<figure class="card" data-code="{code}" data-href="gif/{folder}/{file}">'
                '<button class="pv" aria-label="Ingrandisci {name}"><img src="anteprime/{code}.gif" alt="{name}" '
                'loading="lazy" width="128" height="512"></button>'
                '<figcaption><b>{code}</b><span class="nm">{name}</span>'
                '<span class="meta">{secs} s · {frames} fot.</span>'
                '<a class="dl" href="gif/{folder}/{file}" download>{dl}Scarica</a></figcaption></figure>'.format(
                    code=html.escape(it["code"]), name=html.escape(it["name"]), frames=it["frames"],
                    secs=str(it["secs"]).replace(".", ","), folder=html.escape(it["folder"]),
                    file=html.escape(it["file"]), dl=dl))
        secs.append('<section id="{f}"><h2>{ico}{l} <small>cartella {f}</small></h2><div class="grid">{cards}</div>'
                    '</section>'.format(f=html.escape(c["folder"]), l=html.escape(c["label"]),
                                        ico=icons.cat_icon(c["folder"], 22), cards="".join(cards)))
    rep = {"{{NAV}}": nav, "{{SECTIONS}}": "\n".join(secs), "{{TOTAL}}": str(total), "{{SITE}}": SITE,
           "{{STRIP}}": led_strip(), "{{ICO_DL}}": icons.svg(icons.UI['scarica'], 12),
           "{{ICO_X}}": icons.svg(icons.UI['chiudi'], 12), "{{ICO_GH}}": icons.svg(icons.UI['github'], 14),
           "{{NCAT}}": str(len(cats))}
    out = tpl
    for k, v in rep.items():
        out = out.replace(k, v)
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(out)
    print("ok:", total, "animazioni in", len(cats), "cartelle")


if __name__ == "__main__":
    main()
