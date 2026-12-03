#!/usr/bin/env python3
"""Ad «tecnica» sullo script 2 (V6, voce Stefano, Sergio), 2026-10-26: più render 3D e schemi sul funzionamento.

Stessa partenza della ad documentario (kit/costruisci_sergio3.py, lista B), poi:
- sui tetti del centro storico, lo schema in sezione: coppi e pannello tradizionale che sporge;
- da «Da fuori sembra un normale coppo» in poi, 15 s di scene 3D generate dal render del brand (R1 il coppo si solleva
  e si apre negli strati, R2 il sole accende la cella, R3 si ricompone tra i coppi), con lo schema SOLE → CELLA → CASA;
- cartello finale con i punti tecnici (dati da prodotti/<prodotto>/dati-prodotto.md, fonte: render del brand).
Nessun credito speso: scene e clip già generate.

Uso: python3 costruisci_sergio5.py   → ads/2026-10-coppo-sergio-tecnico/montaggio.json
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import costruisci_sergio2 as k
import costruisci_sergio3 as k3
from costruisci_sergio2 import b, s, tr, gra, cart, costruisci, M, NAVY, BN, BORGO

NU = M + "sergio/nuovi/clip/"
R1, R2, R3 = NU + "R1.mp4", NU + "R2.mp4", NU + "R3.mp4"
n = k3.n
GIALLO = [255, 206, 64]

TAGLI = [
    s(0.00, 3.95, "1021_d9036541", -0.10, zoom=0.08, grade=BN),
    b(3.95, 11.16, BORGO, 1.0, zoom=0.05, telefono=3, **tr("fadeblack", 0.3)),   # sotto lo schema in sezione
    n(11.16, 15.71, "N7w", **tr("fadeblack", 0.3)),
    s(15.71, 20.13, "1021_38f98c2c", 15.71, **tr("fade", 0.4)),
    n(20.13, 26.60, "N8w"),
    b(26.60, 31.60, R1, 0.0, **tr("fade", 0.3)),                  # sembra un coppo normale, poi si apre negli strati
    b(31.60, 36.60, R2, 0.5, **tr("fadewhite", 0.15)),            # il sole accende la cella
    b(36.60, 42.26, R3, 0.0, speed=0.89, **tr("dissolve", 0.3)),  # si ricompone: il tetto conserva la sua estetica
]

SP = k.SP_B
ELEMENTI = [
    dict(tipo="vignetta", forza=0.7),
    dict(tipo="sezione", t0=5.85, t1=11.0, y=0.40, colore=[255, 255, 255], accento=GIALLO,
         testo="pannelli tradizionali invasivi",   # solo per togliere i sottotitoli: le parole sono nello schema
         etichette=[[6.2, "CENTRI STORICI"], [7.2, "PANNELLI TRADIZIONALI"], [9.6, "TROPPO INVASIVI"]]),
    dict(tipo="sottopancia", t0=11.3, t1=12.9, testo="L'estetica del tetto", y=0.57, **SP),
    dict(tipo="sottopancia", t0=22.1, t1=24.1, testo="Sul tuo tetto", y=0.57, **SP),
    dict(tipo="flash", t0=31.52, dur=0.15),
    dict(tipo="fascia", t0=31.52, t1=32.55, testo="ULTRA RESISTENTE", y=0.42),
    dict(tipo="flusso", t0=32.6, t1=35.95, y=0.80, colore=[255, 255, 255], accento=GIALLO,
         testo="luce sole energia casa",
         nodi=[["sole", "LUCE DEL SOLE"], ["cella", "CELLA\nFOTOVOLTAICA"], ["casa", "ENERGIA\nPER LA CASA"]]),
    dict(tipo="sottopancia", t0=40.35, t1=42.2, testo="Peso delle bollette", y=0.57, **SP),
]
GRAFICHE = [gra(0.15, 2.75, "Fotovoltaico in\n[centro storico]?", y=0.70), gra(18.00, 19.95, "Senza [pannelli]\na vista"),
            gra(20.10, 22.0, "Con il coppo fotovoltaico\n[Enersun]"), gra(30.40, 31.45, "Vetro temprato\n[5 mm]")]

if __name__ == "__main__":
    costruisci("2026-10-coppo-sergio-tecnico", "V6", 48.7, TAGLI, k.SCRIPT_B, GRAFICHE, k.STILI_B,
               dict(sale=0, scala0=1.0, fade_in=0.45, max_parole=7, max_car=38),
               cart(fondo=[244, 239, 230, 255], logo="../../brand/enersun/logo/logo-colori.png", testo=NAVY,
                    punti=["Vetro temprato 5 mm", "Cella fotovoltaica nel coppo", "Aspetto dei coppi tradizionali"],
                    sotto="Consulenza gratuita", video=dict(k3.SFONDO_CHIUSURA, velo=0.62),
                    transizione=dict(tipo="fadeblack", dur=0.35)), ELEMENTI, k.GRADE_B)
