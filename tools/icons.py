"""Icone del sito, tutte disegnate a pixel come la rete LED (SVG generati, niente emoji)."""

COL = {
    'R': '#ff3b3b', 'W': '#f4f6fb', 'G': '#22c55e', 'Y': '#ffbe1a', 'N': '#c2611a', 'S': '#ff8a5c',
    'P': '#ff2d95', 'C': '#22d3ee', 'B': '#3b82f6', 'V': '#a855f7', 'D': '#15803d',
}

# icone delle categorie, 8x8
CAT = {
    'babbo': [
        ".....WW.",
        "....RRWW",
        "...RRR..",
        "..RRRR..",
        ".RRRRRR.",
        "WWWWWWWW",
        "SSSSSSSS",
        "WWWWWWWW",
    ],
    'alber': [
        "...YY...",
        "...GG...",
        "..GGGG..",
        "..GRGG..",
        ".GGGGYG.",
        "GGBGGGGG",
        "...NN...",
        "...NN...",
    ],
    'scritt': [
        ".YYYY...",
        "YY..YY..",
        "YY..YY..",
        "YYYYYY.W",
        "YY..YY..",
        "YY..YY.W",
        "......W.",
        "........",
    ],
    'capodanno': [
        "...Y....",
        ".R.Y.C..",
        "..RYC...",
        "YYYWYYY.",
        "..CYR...",
        ".C.Y.R..",
        "...Y....",
        "........",
    ],
    'befana': [
        "......NN",
        ".....NN.",
        "....NN..",
        "...NN...",
        ".YYY....",
        "YYYY....",
        "YYY.....",
        "Y.Y.....",
    ],
    'decoraz': [
        "...C....",
        ".C.C.C..",
        "..CCC...",
        "CCCWCCC.",
        "..CCC...",
        ".C.C.C..",
        "...C....",
        "........",
    ],
    'sequen': [
        "W.W.W.W.",
        "........",
        ".YY.....",
        ".YYYY...",
        ".YYYYYY.",
        ".YYYY...",
        ".YY.....",
        "W.W.W.W.",
    ],
    'combo': [
        "RRR.....",
        "RRR.GGG.",
        "RRR.GGG.",
        "....GGG.",
        ".YYY....",
        ".YYY.BBB",
        ".YYY.BBB",
        ".....BBB",
    ],
    'altro': [
        "...Y....",
        "...Y....",
        "YYYYYYY.",
        ".YYYYY..",
        "..YYY...",
        ".YY.YY..",
        ".Y...Y..",
        "........",
    ],
}

# icone dell'interfaccia (colore del testo)
UI = {
    'scarica': [
        "...##...",
        "...##...",
        "...##...",
        ".######.",
        "..####..",
        "...##...",
        "........",
        "########",
    ],
    'chiudi': [
        "##....##",
        ".##..##.",
        "..####..",
        "...##...",
        "..####..",
        ".##..##.",
        "##....##",
        "........",
    ],
    'github': [
        ".######.",
        "##.##.##",
        "########",
        "#.#..#.#",
        "########",
        ".######.",
        "..#..#..",
        "..#..#..",
    ],
}


def svg(rows, size=20, cls="ico", title=None, round_px=False):
    h, w = len(rows), len(rows[0])
    parts = []
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == '.':
                continue
            fill = 'currentColor' if ch == '#' else COL[ch]
            if round_px:
                parts.append('<circle cx="%.1f" cy="%.1f" r="0.42" fill="%s"/>' % (x + .5, y + .5, fill))
            else:
                parts.append('<rect x="%d" y="%d" width="1" height="1" fill="%s"/>' % (x, y, fill))
    t = '<title>%s</title>' % title if title else ''
    aria = 'role="img"' if title else 'aria-hidden="true"'
    return ('<svg class="%s" %s width="%d" height="%d" viewBox="0 0 %d %d" shape-rendering="crispEdges">%s%s</svg>'
            % (cls, aria, size, size * h // w, w, h, t, ''.join(parts)))


def cat_icon(folder, size=22):
    f = folder.lower()
    for key, rows in CAT.items():
        if key in f:
            return svg(rows, size, "ico cat")
    return svg(CAT['altro'], size, "ico cat")


def favicon_svg():
    """albero a puntini LED su fondo scuro arrotondato"""
    rows = CAT['alber']
    dots = []
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != '.':
                dots.append('<circle cx="%.1f" cy="%.1f" r="0.44" fill="%s"/>' % (x + 1.5, y + 1.5, COL[ch]))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 11 11">'
            '<rect width="11" height="11" rx="2.2" fill="#0b0d12"/>%s</svg>' % ''.join(dots))
