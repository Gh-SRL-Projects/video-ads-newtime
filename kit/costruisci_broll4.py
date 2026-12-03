#!/usr/bin/env python3
"""Ad senza Sergio sullo script 4 («Abiti in centro storico in Emilia-Romagna?»), 2026-10-27.

Solo riprese e render 3D del prodotto: il volo sul centro storico, i tetti del borgo con lo schema in sezione,
tre scene generate su fondo grafite neutro (effetto tech: T1 il coppo appare con una lama di luce, T2 gli strati
esplosi, T3 il sole accende la cella e l'energia esce dal cavo), R3 tra i coppi veri, la posa vera con i guanti.
Voce e musica: il finale V4 del collega (voce Stefano), intero. Etichette degli strati dal render del brand
(fonte in prodotti/<prodotto>/dati-prodotto.md). «L'unica soluzione» resta solo nella voce e nei sottotitoli: da far confermare.

Uso: python3 costruisci_broll4.py   → ads/2026-10-coppo-broll-script4/montaggio.json
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from costruisci_sergio2 import b, tr, gra, costruisci, F, M, DRONE, BORGO, POSA1

NU = M + "sergio/nuovi/clip/"
T1, T2, T3, R3 = NU + "T1.mp4", NU + "T2.mp4", NU + "T3.mp4", NU + "R3.mp4"
T1R = NU + "T1r.mp4"   # T1 al contrario: per la chiusura la camera si allontana
AMBRA = [255, 190, 90]
BIANCO = [235, 240, 245]

SCRIPT_D = ("Abiti in centro storico in Emilia-Romagna? Per chi vive in un borgo o in una zona vincolata, installare i "
            "pannelli fotovoltaici tradizionali può essere complicato. Per questo nasce il coppo fotovoltaico Enersun: "
            "l'unica soluzione fotovoltaica pensata per produrre energia nei centri storici. Si integra con la copertura "
            "esistente, mantiene l'aspetto dei coppi tradizionali e non crea l'impatto visivo dei pannelli solari a "
            "vista. Così il tuo tetto conserva la sua estetica originale, ma inizia finalmente a produrre energia per la "
            "tua casa. E grazie al fissaggio senza fori, l'installazione è semplice e pensata per non stravolgere la "
            "copertura. Vuoi scoprire se è adatto al tuo tetto? Clicca su «Scopri di più» e richiedi una consulenza "
            "gratuita.")

TAGLI = [
    b(0.00, 5.00, DRONE, 0.0, telefono=3, zoom=0.04),
    b(5.00, 9.90, BORGO, 1.0, zoom=0.05, telefono=3, **tr("fade", 0.3)),       # sotto lo schema in sezione
    b(9.90, 15.20, T1, 0.0, speed=0.94, **tr("fadeblack", 0.35)),              # il coppo appare su fondo grafite
    b(15.20, 20.90, T2, 0.0, speed=0.88, **tr("dissolve", 0.3)),               # gli strati
    b(20.90, 25.90, R3, 0.0, **tr("fadewhite", 0.2)),                          # si ricompone tra i coppi veri
    b(25.90, 31.50, T3, 0.0, speed=1.07, **tr("fadeblack", 0.3)),              # il sole accende la cella
    b(31.50, 37.40, POSA1, 1.0, zoom=0.04, telefono=2, **tr("dissolve", 0.3)), # posa vera sui coppi
    b(37.40, 43.62, T1R, 0.0, speed=0.8, **tr("fadeblack", 0.35)),   # chiusura: il coppo su fondo neutro, la camera si allontana
]

ELEMENTI = [
    dict(tipo="hud", t0=0.0, t1=37.4, colore=BIANCO),
    dict(tipo="sezione", t0=5.3, t1=9.8, y=0.40, colore=[255, 255, 255], accento=AMBRA,
         testo="pannelli tradizionali complicato",
         etichette=[[5.9, "PANNELLI TRADIZIONALI"], [8.4, "COMPLICATO"]]),
    dict(tipo="scansione", t0=9.95, dur=1.0, colore=BIANCO),
    dict(tipo="tag", t0=15.5, t1=17.3, testo="VETRO TEMPRATO 5 MM", y=0.16, colore=AMBRA),
    dict(tipo="tag", t0=17.4, t1=19.1, testo="CELLA FOTOVOLTAICA", y=0.16, colore=AMBRA),
    dict(tipo="tag", t0=19.2, t1=20.8, testo="BACKSHEET - JUNCTION BOX", y=0.16, colore=AMBRA),
    dict(tipo="tag", t0=22.0, t1=24.7, icona="croce", testo="NIENTE PANNELLI A VISTA", y=0.62, colore=AMBRA),
    dict(tipo="flusso", t0=28.4, t1=31.3, y=0.80, colore=[255, 255, 255], accento=AMBRA,
         testo="produrre energia casa",
         nodi=[["sole", "LUCE DEL SOLE"], ["cella", "CELLA\nFOTOVOLTAICA"], ["casa", "ENERGIA\nPER LA CASA"]]),
    dict(tipo="chiusura", t0=39.2, t1=43.62, logo="../../brand/enersun/logo/logo-bianco.png", bottone="Scopri di più",
         sotto="Consulenza gratuita", accento=[234, 91, 40], font=F + "SpaceGrotesk[wght].ttf", peso=700),
]

GRAFICHE = [gra(0.10, 2.55, "Centro storico in\n[Emilia-Romagna]?", y=0.68),
            gra(10.40, 12.50, "Coppo Fotovoltaico\n[Enersun]", y=0.20),
            gra(31.80, 34.20, "Fissaggio\n[senza fori]", y=0.20)]

STILI = {
    "sub": dict(font=F + "SpaceGrotesk[wght].ttf", peso=700, size=58, colore=[255, 255, 255, 255],
                colore_attiva=AMBRA + [255], ombra=210, y=0.80, y_45=0.89, maxw=0.80, interlinea=1.12),
    "grafica": dict(font=F + "SpaceGrotesk[wght].ttf", peso=700, size=82, colore=[255, 255, 255, 255],
                    chiave=AMBRA + [255], box=[14, 16, 20, 215], bordo=[255, 255, 255, 90], radius=4,
                    pad=[46, 24], interlinea=1.06, y=0.20),
}
GRADE = "eq=contrast=1.06:saturation=1.02,colorbalance=bs=0.02:bh=-0.02"

if __name__ == "__main__":
    costruisci("2026-10-coppo-broll-script4", "V4", 43.62, TAGLI, SCRIPT_D, GRAFICHE, STILI,
               dict(sale=14, scala0=0.97, fade_in=0.35, max_parole=6, max_car=32),
               None, ELEMENTI, GRADE)
