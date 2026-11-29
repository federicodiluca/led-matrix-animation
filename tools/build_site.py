#!/usr/bin/env python3
"""Genera il sito a partire dalle GIF in gif/<cartella>/<CODICE_nome>.gif.

- anteprime/<CODICE>.gif : anteprima dritta (come appare la rete appesa), con i LED disegnati a puntini
- index.html             : catalogo diviso per cartella

Uso (dalla radice del repository):  python3 tools/build_site.py
"""
import html
import json
import os
import shutil
from PIL import Image, ImageDraw, ImageSequence

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GIF_DIR = os.path.join(ROOT, "gif")
PREV_DIR = os.path.join(ROOT, "anteprime")
CELL = 8           # pixel per LED nell'anteprima
DOT = 0.40         # raggio del puntino rispetto alla cella
OFF = (20, 20, 24)


def pretty(s):
    return s.replace("_", " ").strip()


def label_folder(folder):
    parts = folder.split("_", 1)
    return pretty(parts[1]) if len(parts) == 2 and parts[0].isdigit() else pretty(folder)


def split_name(stem):
    code, _, rest = stem.partition("_")
    name = pretty(rest) if rest else stem
    return code, name[:1].upper() + name[1:]


def led_frame(fr):
    """fr: immagine 64x16 ruotata in senso orario -> anteprima dritta 16x64 a puntini"""
    up = fr.convert("RGB").transpose(Image.ROTATE_90)
    w, h = up.size
    im = Image.new("RGB", (w * CELL, h * CELL), (0, 0, 0))
    d = ImageDraw.Draw(im)
    r = CELL * DOT
    px = up.load()
    for y in range(h):
        for x in range(w):
            c = px[x, y]
            cx, cy = x * CELL + CELL / 2, y * CELL + CELL / 2
            if c == (0, 0, 0):
                d.ellipse([cx - 1, cy - 1, cx + 1, cy + 1], fill=OFF)
            else:
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    return im


def make_preview(src, dst):
    g = Image.open(src)
    frames, durs = [], []
    for fr in ImageSequence.Iterator(g):
        frames.append(led_frame(fr))
        durs.append(fr.info.get("duration", g.info.get("duration", 100)))
    pal = [f.convert("P", palette=Image.ADAPTIVE, colors=64, dither=Image.NONE) for f in frames]
    pal[0].save(dst, save_all=True, append_images=pal[1:], duration=durs, loop=0, optimize=False, disposal=1)
    return len(frames), sum(durs)


def main():
    if os.path.exists(PREV_DIR):
        shutil.rmtree(PREV_DIR)
    os.makedirs(PREV_DIR)
    cats = []
    for folder in sorted(os.listdir(GIF_DIR)):
        fdir = os.path.join(GIF_DIR, folder)
        if not os.path.isdir(fdir):
            continue
        items = []
        for fn in sorted(os.listdir(fdir)):
            if not fn.lower().endswith(".gif") or fn.startswith("_"):
                continue
            stem = fn[:-4]
            code, name = split_name(stem)
            n, ms = make_preview(os.path.join(fdir, fn), os.path.join(PREV_DIR, code + ".gif"))
            items.append({"code": code, "name": name, "file": fn, "folder": folder,
                          "frames": n, "secs": round(ms / 1000.0, 1)})
        if items:
            cats.append({"folder": folder, "label": label_folder(folder), "items": items})
    total = sum(len(c["items"]) for c in cats)
    with open(os.path.join(ROOT, "catalogo.json"), "w", encoding="utf-8") as fh:
        json.dump(cats, fh, ensure_ascii=False, indent=1)
    tpl = open(os.path.join(ROOT, "tools", "template.html"), encoding="utf-8").read()
    nav = "\n".join('<a class="chip" href="#%s">%s <span>%d</span></a>' % (c["folder"], html.escape(c["label"]),
                                                                       len(c["items"])) for c in cats)
    secs = []
    for c in cats:
        cards = []
        for it in c["items"]:
            cards.append(
                '<figure class="card" data-code="{code}">'
                '<button class="pv" aria-label="Ingrandisci {name}"><img src="anteprime/{code}.gif" alt="{name}" '
                'loading="lazy" width="128" height="512"></button>'
                '<figcaption><b>{code}</b><span class="nm">{name}</span>'
                '<span class="meta">{frames} fotogrammi · {secs} s</span>'
                '<a class="dl" href="gif/{folder}/{file}" download>Scarica GIF</a></figcaption></figure>'.format(
                    code=html.escape(it["code"]), name=html.escape(it["name"]), frames=it["frames"],
                    secs=str(it["secs"]).replace(".", ","), folder=html.escape(it["folder"]),
                    file=html.escape(it["file"])))
        secs.append('<section id="{f}"><h2>{l} <small>cartella {f}</small></h2><div class="grid">{cards}</div>'
                    '</section>'.format(f=html.escape(c["folder"]), l=html.escape(c["label"]), cards="".join(cards)))
    out = tpl.replace("{{NAV}}", nav).replace("{{SECTIONS}}", "\n".join(secs)).replace("{{TOTAL}}", str(total))
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(out)
    print("ok:", total, "animazioni in", len(cats), "cartelle")


if __name__ == "__main__":
    main()
