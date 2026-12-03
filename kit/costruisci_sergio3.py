#!/usr/bin/env python3
"""Le 3 ads coppo (script 1, 2, 3) con Sergio più presente: clip nuove generate su Higgsfield il 2026-10-23
(Seedance 2.5, battute ritagliate dalla voce Stefano dei finali, quindi labiale sincronizzato) al posto
delle riprese di copertura, più due clip sul flusso dell'energia. Audio, stili ed elementi come
kit/costruisci_sergio2.py (A vlog, B documentario, C spot TV).

Uso: python3 costruisci_sergio3.py   → scrive ads/2026-10-coppo-sergio2-c{1,2,3}/montaggio.json
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import costruisci_sergio2 as k
from costruisci_sergio2 import (b, s, tr, gra, grandine, cart, costruisci, F, M, NAVY, ORANGE, BN,
                                TETTI_PULITI, DRONE, BORGO, COPPI, POSA2, POSA3)

NU = M + "sergio/nuovi/clip/"
# inizio di ogni battuta nel finale (secondi): tempo nella clip = tempo del finale - inizio
# (verificato sulla correlazione dell'audio delle clip, materiali/sergio/nuovi/sync.json)
SYNC = json.load(open(os.path.join(k.R, "materiali/sergio/nuovi/sync.json")))


def n(t0, t1, nome, **kw):
    """Clip nuova di Sergio."""
    return dict(t0=t0, t1=t1, src=NU + nome + ".mp4", **{"in": round(t0 - SYNC.get(nome, t0), 3)}, telefono=kw.pop("telefono", 5), **kw)


def e(t0, t1, nome, inn=0.0, **kw):
    """Clip nuova senza persone (flusso dell'energia)."""
    return b(t0, t1, NU + nome + ".mp4", inn, telefono=3, **kw)


# ---------------------------------------------------------------- 1 · script 1 (V5) · vlog in movimento
# rimontata il 2026-10-26 (indicazioni utente): niente scene brevi, riprese senza Sergio di almeno 5 s, clip di Sergio
# sempre intere e solo dove il labiale è sicuro, chiusura con Sergio che cammina (clip N11 allineata alla voce di V5)
A = [
    s(0.00, 3.95, "1021_c0ef3b0e", -0.10),
    n(3.95, 8.14, "N1w", **tr("smoothleft", 0.3)),
    grandine(8.14, 13.20, 11.85, **tr("fadewhite", 0.2)),
    e(13.20, 18.20, "E1", **tr("fade", 0.3)),
    s(18.20, 22.88, "1021_c6124387", 17.71, **tr("smoothleft", 0.25)),
    b(22.88, 31.56, POSA2, 1, zoom=0.06, **tr("slideup", 0.3)),
    s(31.56, 36.00, "1021_1be7c503", 31.56, **tr("smoothleft", 0.25)),   # fino a «Clicca su Scopri di più», sincronizzata
]
# grafiche: sopra Sergio vanno in basso, per non coprirgli il viso
GRA_A = [gra(5.30, 7.85, "Coppo Fotovoltaico\n[Enersun]", y=0.62), gra(10.70, 12.55, "Vetro\n[temprato]")]
EL_A = [x for x in k.EL_A if x["tipo"] != "cerchio"]
EL_A.append(dict(tipo="sticker", t0=28.4, t1=29.75, icona="check", testo="Senza forare la copertura", y=0.50, **k.ST_A))

# ---------------------------------------------------------------- 2 · script 2 (V6) · documentario
B = [
    s(0.00, 3.95, "1021_d9036541", -0.10, zoom=0.08, grade=BN),
    b(3.95, 11.16, BORGO, 1.0, zoom=0.05, telefono=3, **tr("fadeblack", 0.3)),
    n(11.16, 15.71, "N7w", **tr("fadeblack", 0.3)),
    s(15.71, 20.13, "1021_38f98c2c", 15.71, **tr("fade", 0.4)),
    n(20.13, 26.60, "N8w"),
    s(26.60, 31.60, "1021_16b8bb21", 26.43),
    e(31.60, 37.70, "E2", 0.0, speed=0.83, **tr("fade", 0.3)),
    s(37.70, 42.26, "1021_e1acdfb7", 37.70, **tr("fadeblack", 0.3)),
]

# ---------------------------------------------------------------- 3 · script 3 (V3) · spot TV
C = [
    s(0.00, 4.76, "1021_d1c40950", 0.00),
    n(4.76, 9.59, "N9w", **tr("zoomin", 0.3)),
    b(9.59, 14.60, COPPI, 8, zoom=0.05, **tr("zoomin", 0.3)),
    grandine(14.60, 19.60, 17.00, **tr("fadewhite", 0.15)),
    e(19.60, 25.60, "E1", 0.0, speed=0.84, **tr("wipeup", 0.3)),
    s(25.60, 29.55, "1021_d3523be8", 25.60, **tr("fade", 0.3)),
    s(29.55, 33.61, "1021_678016ea", 29.55, **tr("zoomin", 0.3)),
    b(33.61, 38.66, POSA3, 3, zoom=0.05, **tr("fade", 0.3)),
    b(38.66, 44.07, NU + "N11c.mp4", 0.0, telefono=5, **tr("zoomin", 0.3)),   # chiusura: Sergio cammina e indica, con la sua voce
]
# Sergio ora dice lui il nome del prodotto: niente cartello a tutto schermo all'inizio, resta quello dei pannelli
EL_C = [x for x in k.EL_C if not (x["tipo"] == "cartone" and x["t0"] < 5)]
EL_C.append(dict(tipo="chiusura", t0=38.9, t1=44.07, logo="../../brand/enersun/logo/logo-bianco.png", bottone="Scopri di più",
                 sotto="Consulenza gratuita e senza impegno", accento=ORANGE, font=F + "Anton-Regular.ttf"))
# chiusura in movimento per le ads 1 e 2: Sergio che cammina e indica, sfocato dietro il cartello (la loro frase finale
# non è quella della clip, quindi il labiale non deve leggersi)
SFONDO_CHIUSURA = dict(src=NU + "N11.mp4", sfocatura=6, scurisci=0.15, velo=0.5)

if __name__ == "__main__":
    quali = sys.argv[1:] or ["1", "2", "3"]   # es. «python3 costruisci_sergio3.py 1» per una sola ad
if __name__ == "__main__" and "1" in quali:
    costruisci("2026-10-coppo-sergio2-c1", "V5", 40.3, A, k.SCRIPT_A, GRA_A, k.STILI_A,
               dict(sale=30, scala0=0.85, fade_in=0.3, max_parole=6, max_car=32),
               cart(punti=["Aspetto del coppo in cotto", "Vetro temprato", "Posa senza forare"], video=SFONDO_CHIUSURA,
                    transizione=dict(tipo="fade", dur=0.3)), EL_A, k.GRADE_A)
if __name__ == "__main__" and "2" in quali:
    costruisci("2026-10-coppo-sergio2-c2", "V6", 48.7, B, k.SCRIPT_B, k.GRA_B, k.STILI_B,
               dict(sale=0, scala0=1.0, fade_in=0.45, max_parole=7, max_car=38),
               cart(fondo=[244, 239, 230, 255], logo="../../brand/enersun/logo/logo-colori.png", testo=NAVY,
                    punti=["Niente pannelli a vista", "Aspetto dei coppi tradizionali", "Consulenza gratuita"],
                    sotto="Scopri se è adatto al tuo tetto", video=dict(SFONDO_CHIUSURA, velo=0.62),
                    transizione=dict(tipo="fadeblack", dur=0.35)), k.EL_B, k.GRADE_B)
if __name__ == "__main__" and "3" in quali:
    costruisci("2026-10-coppo-sergio2-c3", "V3", 44.07, C, k.SCRIPT_C, k.GRA_C, k.STILI_C,
               dict(sale=0, scala0=1.15, fade_in=0.3, maiuscolo_sub=True, maiuscolo_gra=True, max_parole=6, max_car=28),
               None, EL_C, k.GRADE_C, sostituisci=[dict(clip=NU + "N11c.mp4", at=38.66)])
