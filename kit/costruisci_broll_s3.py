#!/usr/bin/env python3
"""Ad senza avatar sullo script 3 (voce V3 di Sergio fuori campo), dicembre 2026. Zero crediti.

Scene: volo sul centro storico (AI già generata), T1/T3/R3/E1/E2 (scene 3D di ottobre generate dal render del brand),
B1 (pannelli tradizionali, clip del video 2), riprese vere del cliente (0198, 0049 solo nel tratto senza mani, test
grandine IMG_0374). Nessuna persona. Stile chiaro da «tavola tecnica»: Montserrat, fascia bianca, arancio Enersun.
Claim senza fonte solo a voce e nei sottotitoli (brief, regole solo per questo video).

Uso: python3 costruisci_broll_s3.py   → ads/2026-12-coppo-broll-s3/montaggio.json, poi monta_locale.py 9x16 / 4x5
"""
import json, os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import costruisci_sergio2 as k
from costruisci_sergio2 import b, tr, gra, costruisci, F, M, NAVY, DRONE, COPPI, POSA1

NOME = "2026-12-coppo-broll-s3"
NU = M + "sergio/nuovi/clip/"
T1, T3, R3, E1, E2 = (NU + f"{x}.mp4" for x in ("T1", "T3", "R3", "E1", "E2"))
B1 = "../2026-12-coppo-sergio-s2/lavoro/clip/B1.mp4"
GRANDINE = M + "coppo/Materiale Enersun Coppo/Test Resistenza/Coppo resistenza grandine/iphone mari stretta/IMG_0374.MOV"
IMPATTO = 9.93
ARANCIO = [247, 92, 3]
MONT = F + "Montserrat[wght].ttf"


def grandine(t0, t1, impatto, **kw):
    return b(t0, t1, GRANDINE, round(IMPATTO - (impatto - t0), 3), scossa=round(impatto - t0, 3), **kw)


TAGLI = [
    b(0.00, 4.60, DRONE, 0.0, telefono=3, zoom=0.04),                       # hook: volo sul centro storico
    b(4.60, 9.30, T1, 0.0, **tr("fadewhite", 0.25)),                       # il coppo appare, lama di luce
    b(9.30, 12.90, B1, 0.4, telefono=3, **tr("fade", 0.3)),                 # pannelli tradizionali (non è il prodotto)
    b(12.90, 16.20, COPPI, 2.0, zoom=0.04, **tr("smoothleft", 0.25)),      # file di coppi veri
    grandine(16.20, 18.70, 17.35, **tr("fade", 0.2)),                      # il chicco colpisce su «ultra»
    b(18.70, 22.80, T3, 1.5, **tr("fadeblack", 0.3)),                      # il sole accende la cella
    b(22.80, 25.40, R3, 1.0, **tr("dissolve", 0.3)),                       # si ricompone tra i coppi
    b(25.40, 29.90, E1, 0.3, **tr("fade", 0.3)),                           # dai coppi alla casa, luci accese
    b(29.90, 33.80, COPPI, 18.0, zoom=0.03, **tr("fade", 0.3)),            # coppi posati, supporto sotto il bordo
    b(33.80, 36.30, POSA1, 7.0, zoom=0.03, **tr("smoothleft", 0.25)),      # posa: tratto senza mani
    b(36.30, 38.60, COPPI, 22.0, zoom=0.03, **tr("fade", 0.25)),
    b(38.60, 44.60, E2, 0.0, speed=0.84, **tr("fadewhite", 0.25)),        # CTA: tetto al tramonto
]

STILI = {
    "sub": dict(font=MONT, peso=700, size=54, colore=[20, 24, 32, 255], colore_attiva=ARANCIO + [255],
                box=[255, 255, 255, 235], radius=8, pad=[28, 14], y=0.74, maxw=0.80, interlinea=1.12),
    "grafica": dict(font=MONT, peso=800, size=76, colore=NAVY + [255], chiave=ARANCIO + [255],
                    box=[255, 255, 255, 240], barra=ARANCIO + [255], radius=6, pad=[44, 22], interlinea=1.04, y=0.20),
}
GRAFICHE = [gra(4.75, 6.15, "Coppo Fotovoltaico\n[Enersun]")]   # «vetro temprato» resta nei sottotitoli: una grafica qui toglierebbe la frase intera
ELEMENTI = [
    dict(tipo="sticker", t0=0.1, t1=2.6, icona="pin", testo="Centro storico", y=0.50,
         fondo=[255, 255, 255, 255], colore=[20, 24, 32, 255], accento=ARANCIO + [255]),
    dict(tipo="barrato", t0=10.3, t1=12.6, testo="Pannelli tradizionali", y=0.50),
    dict(tipo="flusso", t0=19.7, t1=22.7, y=0.80, colore=[255, 255, 255], accento=ARANCIO,
         testo="luce sole energia casa",
         nodi=[["sole", "LUCE DEL SOLE"], ["cella", "CELLA\nFOTOVOLTAICA"], ["casa", "ENERGIA\nPER LA CASA"]]),
    dict(tipo="chiusura", t0=38.74, t1=44.6, logo="../../brand/enersun/logo/logo-bianco.png", bottone="Scopri di più",
         accento=ARANCIO, font=MONT, peso=800),
]
GRADE = "eq=contrast=1.05:saturation=1.04:brightness=0.01"

if __name__ == "__main__":
    costruisci(NOME, "V3", 44.6, TAGLI, k.SCRIPT_C, GRAFICHE, STILI,
               dict(sale=24, scala0=0.94, fade_in=0.3, max_parole=5, max_car=30), None, ELEMENTI, GRADE)
    # audio: voce V3 + la sua base, rimesse insieme dalle tracce separate
    d = os.path.join(k.R, "ads", NOME)
    sep = os.path.join(k.R, "materiali/sergio/separati/htdemucs/V3")
    mix = os.path.join(d, "lavoro/voce/V3.wav")
    os.makedirs(os.path.dirname(mix), exist_ok=True)
    if not os.path.exists(mix):
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", os.path.join(sep, "vocals.wav"),
                        "-i", os.path.join(sep, "no_vocals.wav"), "-filter_complex", "amix=inputs=2:normalize=0",
                        mix], check=True)
    p = os.path.join(d, "montaggio.json")
    cfg = json.load(open(p))
    cfg["audio"]["mix"] = "lavoro/voce/V3.wav"
    json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=1)
