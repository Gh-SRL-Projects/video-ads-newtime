#!/usr/bin/env python3
"""Ad Sergio presentatore sullo script 2 (voce V6), dicembre 2026, asset da zero.

Clip nuove (Seedance 2.5, 03/12/2026) in ads/2026-12-coppo-sergio-s2/lavoro/clip: S1 altana, B1 pannelli tradizionali,
S2 cortile, S3 mura al tramonto. Prodotto solo da riprese vere del cliente (lavoro/riprese: R4 file di coppi,
R5a superficie, R5b posa a mano, R6 file sul tetto). Audio: traccia V6 intera (voce + base), labiale poi rifinito
con kit/labiale_audio.py. Stile: sottotitoli bianchi bordati con parola detta in arancio Enersun, grafiche in pillola.
«ultra resistente» resta solo a voce e nei sottotitoli (brief, regole solo per questo video).

Uso: python3 costruisci_sergio_s2.py
     python3 labiale_audio.py ads/2026-12-coppo-sergio-s2/montaggio.json
     python3 monta_locale.py ads/2026-12-coppo-sergio-s2/montaggio.json 9x16   (poi 4x5)
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import costruisci_sergio2 as k
from costruisci_sergio2 import tr, gra, cart, costruisci, F, NAVY

NOME = "2026-12-coppo-sergio-s2"
CLIP, RIP = "lavoro/clip/", "lavoro/riprese/"
ARANCIO = [247, 92, 3]
GRANDINE = k.M + "coppo/Materiale Enersun Coppo/Test Resistenza/Coppo resistenza grandine/iphone mari stretta/IMG_0374.MOV"


def sg(t0, t1, nome, off, **kw):
    """Sergio: tempo nella clip = tempo del montaggio - off (off = inizio della battuta di riferimento)."""
    return dict(t0=t0, t1=t1, src=CLIP + nome + ".mp4", **{"in": round(t0 - off, 3)}, telefono=kw.pop("telefono", 5), **kw)


def rp(t0, t1, src, inn, **kw):
    return dict(t0=t0, t1=t1, src=src, **{"in": inn}, **kw)


TAGLI = [
    sg(0.00, 6.10, "S1", 0.0),                                                 # hook: altana sopra i tetti
    rp(6.10, 15.40, CLIP + "B1.mp4", 0.3, telefono=4, **tr("fade", 0.3)),       # pannelli tradizionali (AI, non è il prodotto)
    sg(15.40, 20.20, "S2", 15.40, **tr("fade", 0.3)),                           # cortile: «senza pannelli a vista»
    rp(20.20, 27.00, RIP + "R4_file.mp4", 0.2, zoom=0.04, **tr("smoothleft", 0.25)),
    dict(k.grandine(27.00, 31.80, 30.55, **tr("fade", 0.3)), src=GRANDINE),   # test grandine vero del cliente: il chicco colpisce su «vetro»
    rp(31.80, 36.10, RIP + "R5b_posa.mp4", 0.05, zoom=0.03),
    rp(36.10, 42.40, RIP + "R6_tetto.mp4", 0.2, zoom=0.04, **tr("slideup", 0.3)),
    sg(42.40, 48.40, "S3", 42.40, **tr("fade", 0.3)),   # CTA: Sergio sulle mura al tramonto, con la voce della clip (labiale esatto)
]

SCRIPT = k.SCRIPT_B
STILI = {
    "sub": dict(font=F + "Poppins-ExtraBold.ttf", size=58, colore=[255, 255, 255, 255], colore_attiva=ARANCIO + [255],
                contorno=[8, [0, 0, 0, 255]], y=0.71, maxw=0.82, interlinea=1.15),
    "grafica": dict(font=F + "Poppins-ExtraBold.ttf", size=68, colore=NAVY + [255], chiave=ARANCIO + [255],
                    box=[255, 255, 255, 240], pad=[48, 26], radius=44, y=0.19),
}
# sopra Sergio le grafiche vanno in basso, per non coprirgli il viso
GRAFICHE = [gra(0.15, 2.85, "Fotovoltaico in\n[centro storico]?", y=0.62),
            gra(17.95, 19.95, "Senza [pannelli]\na vista", y=0.62),
            gra(20.25, 22.00, "Coppo Fotovoltaico\n[Enersun]"),
            gra(30.45, 31.45, "Vetro\n[temprato]")]
ELEMENTI = [
    dict(tipo="barrato", t0=7.1, t1=8.65, testo="Pannelli tradizionali", y=0.50),
    dict(tipo="chiusura", t0=42.4, t1=48.4, logo="../../brand/enersun/logo/logo-bianco.png", bottone="Scopri di più",
         accento=ARANCIO, font=F + "Poppins-ExtraBold.ttf"),
]
GRADE = "eq=contrast=1.05:saturation=1.06:gamma_r=1.02:gamma_b=0.98"

if __name__ == "__main__":
    costruisci(NOME, "V6", 50.4, TAGLI, SCRIPT, GRAFICHE, STILI,
               dict(sale=30, scala0=0.85, fade_in=0.3, max_parole=6, max_car=32),
               cart(accento=ARANCIO + [255], punti=["Niente pannelli a vista", "Aspetto dei coppi tradizionali"],
                    sotto="Scopri se è adatto al tuo tetto", transizione=dict(tipo="fadeblack", dur=0.35)),
               ELEMENTI, GRADE, sostituisci=[dict(clip=CLIP + "S3.mp4", at=42.40)])
    # audio: la traccia V6 intera (copia locale, il nome «V6» serve a labiale_audio.py per trovare le tracce separate)
    p = os.path.join(k.R, "ads", NOME, "montaggio.json")
    cfg = json.load(open(p))
    cfg["audio"]["mix"] = "lavoro/voce/V6.mp3"
    json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=1)
