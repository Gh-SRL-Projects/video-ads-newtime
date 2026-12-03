#!/usr/bin/env python3
"""Ad cantata del coppo (script 1 del cliente in canzone), beat pop italiano anni '60, 60 s. 2026-12-03.

Canzone: versione B, ElevenLabs Music v2.5 su Higgsfield (ads/2026-12-coppo-canzone-s1/lavoro/canzone/beat60_B.mp3),
brand scritto «Ener-san» nel testo per farlo cantare chiaro. Tempi delle parole: lavoro/canzone/parole_B_voce.csv
(kit/tempi_canzone.py + correzioni dopo 43 s sull'inviluppo della voce). Una scena per riga cantata, il prodotto solo da
riprese vere e scene 3D dal render del brand; nessuna persona. Stile «Carosello»: grana, colori caldi, vignetta, scritte
Bebas Neue crema con la parola cantata in arancio. Zero crediti per le immagini.

Uso: python3 costruisci_canzone_coppo.py → ads/2026-12-coppo-canzone-s1/montaggio.json + lavoro/mix.wav
"""
import csv, json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from costruisci_sergio2 import b, F, M, NAVY, R, DRONE, BORGO, COPPI, LAMPADINA
from costruisci_ignorante1 import leggi, lufs, a_lunghezza, SR
from livello_testi import allinea, frasi

NOME = "2026-12-coppo-canzone-s1"
T = 60.0
D = os.path.join(R, "ads", NOME)
CANZONE = os.path.join(D, "lavoro/canzone/beat60_B.mp3")
TESTO = open(os.path.join(D, "lavoro/canzone/testo_B.txt")).read()
PW = [(r["text"].strip(), int(r["start"]) / 1000, int(r["end"]) / 1000)
      for r in csv.DictReader(open(os.path.join(D, "lavoro/canzone/parole_B_voce.csv")))]
NU = M + "sergio/nuovi/clip/"
T1, T1R, T2, T3, R2, R3, E1, E2 = (NU + f"{x}.mp4" for x in ("T1", "T1r", "T2", "T3", "R2", "R3", "E1", "E2"))
GRANDINE = M + "coppo/Materiale Enersun Coppo/Test Resistenza/Coppo resistenza grandine/iphone mari stretta/IMG_0374.MOV"
SFX_DIR = os.path.join(R, "materiali/sfx-extra/sintetici")
ARANCIO, CREMA = [247, 92, 3], [250, 240, 215]
BEBAS, ANTON = F + "BebasNeue-Regular.ttf", F + "Anton-Regular.ttf"


def w(k, n=1, dopo=0.0, prima=0.03):
    """Inizio della n-esima parola uguale a k (maiuscole comprese, senza punteggiatura) dopo il secondo «dopo»,
    meno un piccolo anticipo."""
    tr = [a for x, a, _ in PW if x.strip("«»!?,.:") == k and a >= dopo]
    return round(tr[n - 1] - prima, 3)


def tr(tipo, dur):
    return dict(transizione=dict(tipo=tipo, dur=dur))


VETRO = w("vetro") + 0.03          # il chicco colpisce su «vetro»
C1, C2, C3, C4 = (w("Coppo", k) for k in (1, 2, 3, 4))
CTA = w("Clicca")

TAGLI = [
    b(0.00, w("vuoi"), DRONE, 0.0, telefono=3, zoom=0.04),                                   # 1 centro storico
    b(w("vuoi"), w("Adesso"), BORGO, 1.0, telefono=3, zoom=0.04, **tr("fade", 0.3)),          # 2 vincoli
    b(w("Adesso"), w("da"), T1, 0.0, **tr("fadewhite", 0.25)),                                # 3 il coppo appare
    b(w("da"), w("È"), COPPI, 2.0, zoom=0.04, **tr("fade", 0.3)),                             # 4 come il cotto
    b(w("È"), w("con"), GRANDINE, round(9.93 - (VETRO - w("È")), 3), scossa=round(VETRO - w("È"), 3),
      **tr("fade", 0.2)),                                                                     # 5a vetro temprato
    b(w("con"), w("prende"), T2, 0.5, **tr("dissolve", 0.25)),                                # 5b la cella là sotto
    b(w("prende"), w("e", dopo=21.0), T3, 2.5, **tr("fadeblack", 0.25)),                              # 6a la luce del giorno
    b(w("e", dopo=21.0), C1, E1, 1.5, **tr("dissolve", 0.3)),                                         # 6b nel salotto
    b(C1, w("Il"), R3, 0.5, **tr("fadewhite", 0.25)),                                         # 7 ritornello: titolo
    b(w("Il"), C2, E2, 0.0, **tr("fade", 0.3)),                                               # 8 niente pannelli a vista
    b(C2, w("Il", 2), COPPI, 18.0, zoom=0.03, **tr("fade", 0.3)),                             # 9
    b(w("Il", 2), C3, DRONE, 2.8, telefono=3, zoom=0.04, **tr("fade", 0.3)),                  # 10
    b(C3, w("Energia"), R2, 0.0, **tr("fadewhite", 0.25)),                                    # 11
    b(w("Energia"), CTA, LAMPADINA, 0.5, telefono=3, **tr("fade", 0.3)),                      # 12 energia per la casa
    b(CTA, w("il", dopo=50.0), T1R, 0.0, speed=0.85, **tr("fadewhite", 0.25)),                        # 13 Clicca
    b(w("il", dopo=50.0), C4, COPPI, 7.0, zoom=0.03, **tr("fade", 0.3)),                              # 14 il tuo tetto
    b(C4, T, T1, 0.0, speed=0.9, **tr("fade", 0.3)),                                          # 15 finale
]

ELEMENTI = [
    dict(tipo="vignetta", forza=0.75),
    dict(tipo="timbro", t0=w("vincoli"), t1=w("Adesso") - 0.05, testo="VINCOLI?", y=0.30, fondo=CREMA + [240],
         colore=[200, 40, 30, 255], font=ANTON, size=120, in_45=dict(y=0.33)),
    dict(tipo="tag", t0=VETRO - 0.05, t1=w("con") - 0.05, testo="VETRO TEMPRATO", y=0.20, colore=CREMA),
    dict(tipo="slam", t0=C1, t1=w("Il") - 0.05, testo="COPPO FOTOVOLTAICO\nENERSUN", y=0.22, font=BEBAS, size=150,
         colore=CREMA + [255], chiave=ARANCIO + [255], in_45=dict(y=0.27, size=120)),
    dict(tipo="sticker", t0=w("i", dopo=28.5) - 0.07, t1=C2 - 0.05, icona="check", testo="Niente pannelli a vista", y=0.30,
         fondo=CREMA + [255], colore=NAVY + [255], accento=ARANCIO + [255], bordo=[60, 40, 30, 255],
         font=F + "Poppins-ExtraBold.ttf", size=54),
    dict(tipo="slam", t0=C3, t1=w("Energia") - 0.05, testo="COPPO FOTOVOLTAICO\nENERSUN", y=0.22, font=BEBAS, size=150,
         colore=CREMA + [255], chiave=ARANCIO + [255], in_45=dict(y=0.27, size=120)),
    dict(tipo="flash", t0=CTA, dur=0.2),
    dict(tipo="chiusura", t0=CTA, t1=T, logo="../../brand/enersun/logo/logo-bianco.png", bottone="Scopri di più",
         accento=ARANCIO, font=F + "Poppins-Bold.ttf", cursore=round(w("Scopri") + 0.03 - CTA, 2)),
    dict(tipo="fuochi", t0=C4 + 0.3, t1=T, scoppi=[[C4 + 0.3, 0.25, 0.08], [C4 + 1.1, 0.75, 0.07], [C4 + 2.2, 0.45, 0.07]]),
]
ESCLUDI = [[w("vincoli"), w("Adesso")], [VETRO - 0.1, w("con")], [C1 + 0.05, w("Il")], [w("i", dopo=28.5) - 0.07, C2],
           [C3 + 0.05, w("Energia")], [CTA - 0.05, T]]

STILI = {
    "sub": dict(font=BEBAS, size=84, colore=CREMA + [255], colore_attiva=ARANCIO + [255],
                contorno=[6, [40, 25, 15, 255]], y=0.78, y_45=0.87, maxw=0.84, interlinea=1.05),
    "grafica": dict(font=BEBAS, size=110, colore=CREMA + [255], chiave=ARANCIO + [255]),
}
# «Carosello»: caldo, contrasto morbido, grana di pellicola
GRADE = ("eq=contrast=1.06:saturation=0.92:gamma=1.02,colorbalance=rs=0.06:gs=0.02:bs=-0.06:rm=0.04:bm=-0.04,"
         "noise=c0s=10:c0f=t+u")

SFX = [   # pochi e bassi: la canzone è piena
    ("whoosh", C1, -20, {}),
    ("ding", C1 + 0.5, -24, {}),
    ("whoosh", C3, -20, {}),
    ("ding", C3 + 0.5, -24, {}),
    ("click", w("Scopri") + 0.03, -14, {}),
]


def mixa(out):
    n = int(T * SR)
    canzone = a_lunghezza(leggi(CANZONE), n)
    f0 = int((T - 0.5) * SR)
    canzone[f0:] *= np.linspace(1, 0, n - f0)[:, None]
    eff = np.zeros((n, 2), np.float32)
    for fn, t, db, op in SFX:
        x = leggi(os.path.join(SFX_DIR, fn + ".wav"))
        s = int(t * SR)
        x = x[: n - s] * 10 ** (db / 20)
        eff[s:s + len(x)] += x
    mix = canzone + eff
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_f32le", out], input=mix.astype(np.float32).tobytes(), check=True)
    print(f"mix: canzone {lufs(canzone):.1f} LUFS, totale {lufs(mix):.1f}, picco {20 * np.log10(np.abs(mix).max()):.1f} dBFS")


def costruisci():
    t, out = 0.0, []
    for c in TAGLI:
        assert abs(c["t0"] - t) < 0.005, ("buco o sovrapposizione a", t, c)
        c = dict(c); t0, t1 = c.pop("t0"), c.pop("t1"); c["dur"] = round(t1 - t0, 3); out.append(c); t = t1
        print(f"  {t0:6.2f}-{t1:6.2f} ({t1 - t0:4.2f} s)  {os.path.basename(c['src'])} da {c['in']}")
    assert abs(T - t) < 0.01
    parole = allinea(TESTO, [(x, a) for x, a, _ in PW])
    # nel cantato le note sono lunghe: ogni parola dura fino all'inizio della successiva (massimo 1,6 s)
    parole = [(x, a, max(e, min(parole[i + 1][1] - 0.02 if i + 1 < len(parole) else 58.0, a + 1.6)))
              for i, (x, a, e) in enumerate(parole)]
    lv = dict(parole=[[x, round(a, 3), round(e, 3)] for x, a, e in parole], grafiche=[], stili=STILI, escludi=ESCLUDI,
              opzioni=dict(sale=24, scala0=0.9, fade_in=0.25, max_parole=6, max_car=34, maiuscolo_sub=True,
                           elementi=ELEMENTI))
    cfg = dict(uscita=f"video/{NOME}", grade=GRADE, tagli=out, stili={}, testi=[], cartello=None, livello=lv,
               sovrapposizioni=[], audio=dict(mix="lavoro/mix.wav"))
    json.dump(cfg, open(os.path.join(D, "montaggio.json"), "w"), ensure_ascii=False, indent=1)
    mixa(os.path.join(D, "lavoro/mix.wav"))
    print(f"\n{NOME}: {T} s · sottotitoli:")
    for fr in frasi(parole, escludi=[tuple(e) for e in ESCLUDI], max_parole=6, max_car=34):
        print(f"  {fr[0][1]:6.2f}  {' '.join(x for x, _, _ in fr)}")


if __name__ == "__main__":
    costruisci()
