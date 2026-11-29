# Animazioni LED 16×64

Catalogo di animazioni natalizie in GIF per una rete LED da **16×64 pixel** (1,6 × 6,4 m, un LED ogni 10 cm)
appesa in verticale e comandata da app via Bluetooth.

**Sito con le anteprime:** https://federicodiluca.github.io/led-matrix-animation/

## Come sono fatte le GIF

- Disegnate in verticale (16 di larghezza × 64 di altezza) e salvate **già ruotate di 90° in senso orario** (64×16),
  perché l'app vede la rete come una striscia orizzontale.
- Al massimo **48 fotogrammi**: l'app ne accetta 50.
- Ogni fotogramma è a schermo intero, con una sola tavolozza di colori e nessun fotogramma uguale al precedente.

## Struttura

| Cartella | Contenuto |
|---|---|
| `gif/` | le GIF da caricare nell'app, divise per categoria (stessa struttura della cartella Drive di lavoro) |
| `anteprime/` | anteprime dritte, con i LED disegnati a puntini (generate) |
| `src/` | script Python che disegnano le animazioni |
| `tools/` | generatore del sito (`build_site.py`) e modello della pagina |

Il codice all'inizio del nome (es. `A04_albero_arcobaleno.gif` → **A04**) è quello mostrato sul sito.

## Rigenerare il sito

```bash
pip install pillow
python3 tools/build_site.py
```

Legge `gif/`, rigenera `anteprime/`, `index.html` e `catalogo.json`.
