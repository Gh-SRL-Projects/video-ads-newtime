#!/usr/bin/env python3
"""Ad «Dentro il coppo» (script 3, voce Stefano, Sergio) in stile futuristico nel centro storico (2026-10-26).

Il render esploso del brand è il riferimento per 3 scene generate su Higgsfield (Seedance 2.5): il coppo si solleva
dal tetto e si apre negli strati, il sole accende la cella, gli strati si ricompongono tra i coppi. Le etichette degli
strati vengono dal render del brand (fonte in prodotti/<prodotto>/dati-prodotto.md). Audio: il finale V3 intero.
Font: Space Grotesk per i sottotitoli (semplici, senza riquadro), Orbitron per etichette e grafiche (OFL).

Uso: python3 costruisci_sergio4.py   → ads/2026-10-coppo-sergio-futuro/montaggio.json
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import costruisci_sergio2 as k
import costruisci_sergio3 as k3
from costruisci_sergio2 import b, s, tr, gra, grandine, cart, costruisci, F, M, DRONE, COPPI, POSA3

RV = M + "coppo/render2/verticali/"
NU = M + "sergio/nuovi/clip/"
# scene generate su Higgsfield (Seedance 2.5) usando il render del brand come riferimento, 2026-10-26
R1, R2, R3 = NU + "R1.mp4", NU + "R2.mp4", NU + "R3.mp4"   # si solleva e si apre · strati e cella · si ricompone
CIANO = [90, 230, 255]
n = k3.n


TAGLI = [
    b(0.00, 1.30, DRONE, 0, telefono=4),
    s(1.30, 2.60, "1021_d1c40950", 0.00, **tr("hblur", 0.25)),
    s(2.60, 4.76, "1021_d1c40950", -0.60, punch=1.12),
    n(4.76, 9.36, "N9w", **tr("pixelize", 0.3)),
    s(9.36, 10.40, "1021_63909f8a", 6.80),
    b(10.40, 12.66, COPPI, 8, zoom=0.05, **tr("hblur", 0.25)),
    s(12.66, 15.30, "1021_16b8bb21", 12.37),
    b(15.30, 16.75, R1, 1.0, speed=1.5, **tr("pixelize", 0.35)),   # il coppo si solleva dal tetto e si apre
    grandine(16.75, 17.55, 16.95, **tr("fadewhite", 0.12)),          # sull'effetto d'impatto già presente nell'audio
    b(17.55, 22.90, R2, 0.0, **tr("fadewhite", 0.15)),             # strati sospesi, il sole accende la cella
    b(22.90, 25.60, R3, 0.0, speed=1.6, **tr("dissolve", 0.3)),    # si ricompone e si posa tra i coppi
    s(25.60, 29.55, "1021_d3523be8", 25.60, **tr("hblur", 0.25)),
    s(29.55, 33.62, "1021_678016ea", 29.55, **tr("pixelize", 0.3)),
    s(33.62, 36.55, "1021_0412d589", 33.60),
    b(36.55, 38.66, POSA3, 4, zoom=0.04, **tr("hblur", 0.25)),
    b(38.66, 44.07, NU + "N11c.mp4", 0.0, telefono=5, **tr("hblur", 0.25)),  # chiusura: Sergio cammina e indica, con la sua voce
]

ELEMENTI = [
    dict(tipo="hud", t0=0.0, t1=39.6, colore=CIANO),   # senza testo (utente, 26/10)
    dict(tipo="scansione", t0=0.15, dur=1.0, colore=CIANO),
    dict(tipo="tag", t0=4.9, t1=6.1, testo="COPPO FOTOVOLTAICO", y=0.62, colore=CIANO),
    dict(tipo="scansione", t0=10.45, dur=1.1, colore=CIANO),
    dict(tipo="tag", t0=10.5, t1=12.3, icona="croce", testo="NIENTE PANNELLI", y=0.45, colore=CIANO),
    dict(tipo="scansione", t0=14.85, dur=0.55, colore=CIANO),
    dict(tipo="flash", t0=16.95, dur=0.22),
    dict(tipo="tag", t0=17.65, t1=19.0, testo="VETRO TEMPRATO 5 MM", y=0.16, colore=CIANO),
    dict(tipo="tag", t0=19.75, t1=21.25, testo="CELLA FOTOVOLTAICA", y=0.16, colore=CIANO),
    dict(tipo="tag", t0=21.35, t1=22.8, testo="BACKSHEET - JUNCTION BOX", y=0.16, colore=CIANO),
    dict(tipo="tag", t0=27.9, t1=29.45, icona="freccia_giu", testo="PESO DELLE BOLLETTE", y=0.45, colore=CIANO),
    dict(tipo="chiusura", t0=38.9, t1=44.07, logo="../../brand/enersun/logo/logo-bianco.png", bottone="Scopri di più",
         sotto="Consulenza gratuita e senza impegno", accento=[30, 190, 225], font=F + "SpaceGrotesk[wght].ttf", peso=700),
]

GRAFICHE = [gra(36.6, 38.4, "[Senza forare]\nil tetto")]

STILI = {
    "sub": dict(font=F + "SpaceGrotesk[wght].ttf", peso=700, size=58, colore=[255, 255, 255, 255],
                colore_attiva=CIANO + [255], ombra=210, y=0.80, y_45=0.89, maxw=0.80, interlinea=1.12),
    "grafica": dict(font=F + "Orbitron[wght].ttf", peso=900, size=72, colore=[255, 255, 255, 255], chiave=CIANO + [255],
                    box=[6, 16, 26, 215], bordo=CIANO + [255], cornice=[255, 255, 255, 255], radius=2, pad=[46, 24],
                    interlinea=1.08, y=0.20),
}
GRADE = "eq=contrast=1.08:saturation=1.0,colorbalance=rs=-0.03:bs=0.05:rh=0.05:bh=-0.03"

if __name__ == "__main__":
    costruisci("2026-10-coppo-sergio-futuro", "V3", 44.07, TAGLI, k.SCRIPT_C, GRAFICHE, STILI,
               dict(sale=18, scala0=0.96, fade_in=0.35, maiuscolo_gra=True, max_parole=6, max_car=32),
               None, ELEMENTI, GRADE, sostituisci=[dict(clip=NU + "N11c.mp4", at=38.66)])
