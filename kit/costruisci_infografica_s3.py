#!/usr/bin/env python3
"""Infografica sullo script 3 del cliente, dicembre 2026. Video 8 del piano, prima ad di tipo infografica. Zero crediti.

Stile «infografica blueprint»: scene grafiche disegnate dal kit (kit/elementi_grafici.py: tavola, skyline, sezione,
confronto, strati, flusso) su fondo blu da disegno tecnico (kit/fondo_blueprint.py), alternate alle scene 3D dal render
del brand (T1, E1, E2, R3, T1r) e alle riprese vere del cliente (posa). Il prodotto vero non è mai generato: negli schemi
è disegnato a linee, come in una tavola tecnica; gli strati e il «vetro temprato 5 mm» vengono da dati-prodotto.md.
Voce di Sergio fuori campo (V3, solo voce separata con Demucs) e musica Mixkit nuova. Etichette e sottotitoli Oswald.

Uso: python3 costruisci_infografica_s3.py → ads/2026-12-coppo-infografica-s3/montaggio.json + lavoro/mix.wav
"""
import csv, json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from costruisci_sergio2 import b, F, M, R, POSA1, POSA3, SCRIPT_C
from costruisci_ignorante1 import leggi, lufs, a_lunghezza, SR
from livello_testi import allinea, frasi

NOME = "2026-12-coppo-infografica-s3"
T = 44.6
D = os.path.join(R, "ads", NOME)
VOCE = os.path.join(R, "materiali/sergio/separati/htdemucs/V3/vocals.wav")
PW = [(r["text"].strip(), int(r["start"]) / 1000) for r in csv.DictReader(open(os.path.join(R, "materiali/sergio/parole/voc_V3.csv")))
      if r["text"].strip()]
PAROLE = allinea(SCRIPT_C, PW)
FONDO = "lavoro/fondo_blueprint.mp4"
NU = M + "sergio/nuovi/clip/"
T1, T1R, E1, E2, R3 = (NU + f"{x}.mp4" for x in ("T1", "T1r", "E1", "E2", "R3"))
SFX_DIR = os.path.join(R, "materiali/sfx-extra/sintetici")
MUSICA = os.path.join(R, "materiali/musica/mixkit/mk_349.mp3")
ARANCIO, BIANCO, BLU = [247, 92, 3], [255, 255, 255], [10, 26, 46]
OSWALD = F + "Oswald[wght].ttf"


def w(k, n=1, dopo=0.0, prima=0.12):
    """Inizio della n-esima parola del testo uguale a k (senza punteggiatura) dopo «dopo», con un piccolo anticipo."""
    tr = [a for x, a, _ in PAROLE if x.strip("«»!?,.:") == k and a >= dopo]
    return round(tr[n - 1] - prima, 3)


def tr(tipo, dur):
    return dict(transizione=dict(tipo=tipo, dur=dur))


CON, SENZA, DA, MA, PER, COSI, MENTRE, ANCHE, IL, SI2, CTA = (
    w("Con"), w("senza"), w("Da"), w("ma"), w("per", dopo=20), w("Così"), w("mentre"), w("Anche"), w("Il"),
    w("si", dopo=35.5), w("Clicca"))

TAGLI = [
    b(0.00, CON, FONDO, 0.0),                                                  # TAV. 01 centro storico a linee
    b(CON, SENZA, T1, 0.0, **tr("fadewhite", 0.3)),                            # il coppo vero (render)
    b(SENZA, DA, FONDO, 4.0, **tr("smoothleft", 0.3)),                         # TAV. 02 il pannello che sporge
    b(DA, MA, FONDO, 8.0, **tr("smoothleft", 0.3)),                            # TAV. 03 da fuori: due coppi uguali
    b(MA, PER, FONDO, 0.5, **tr("smoothleft", 0.3)),                           # TAV. 04 gli strati, la luce, la cella
    b(PER, COSI, E1, 0.0, **tr("fadewhite", 0.3)),                             # energia per la casa
    b(COSI, MENTRE, E2, 0.0, **tr("dissolve", 0.35)),                          # il tetto di sempre, al tramonto
    b(MENTRE, ANCHE, FONDO, 7.0, **tr("smoothleft", 0.3)),                     # TAV. 05 sole → cella → casa
    b(ANCHE, IL, R3, 0.0, **tr("fadeblack", 0.3)),                             # si ricompone tra i coppi
    b(IL, SI2, POSA3, 0.0, zoom=0.03, **tr("dissolve", 0.3)),                  # posa vera, mani del cliente
    b(SI2, CTA, POSA1, 2.0, zoom=0.03, **tr("dissolve", 0.3)),
    b(CTA, T, T1R, 0.0, speed=0.84, **tr("fadeblack", 0.3)),                   # chiusura
]

TAV = dict(tipo="tavola", colore=[150, 190, 235], accento=ARANCIO)
STRATI = [   # dati-prodotto.md, «Composizione (strati, dall'alto)»
    ["GUARNIZIONE", [200, 205, 215], 10], ["VETRO TEMPRATO 5 mm", [170, 215, 245], 22], ["VERNICE", [196, 98, 58], 16],
    ["PELLICOLA PROTETTIVA", [230, 235, 240], 10], ["CELLA FOTOVOLTAICA", "cella", 20],
    ["PELLICOLA PROTETTIVA", [230, 235, 240], 10], ["EVA BACKSHEET", [60, 66, 78], 16], ["JUNCTION BOX", "box", 0]]
T_STR = MA + 0.25
ELEMENTI = [
    dict(TAV, t0=0.0, t1=CON, numero="01", titolo="Centro storico"),
    dict(tipo="skyline", t0=0.05, t1=CON, y=0.50, t_pin=w("centro") + 0.45, dur_disegno=1.5),
    dict(tipo="titolo", t0=CON + 0.15, t1=SENZA - 0.15, y=0.17, linea=ARANCIO + [255], entrata=0.5,
         righe=[["COPPO FOTOVOLTAICO", 84, OSWALD, BIANCO], ["ENERSUN", 128, OSWALD, ARANCIO]]),
    dict(TAV, t0=SENZA, t1=DA, numero="02", titolo="Fotovoltaico tradizionale"),
    dict(tipo="sezione", t0=SENZA + 0.1, t1=DA, y=0.45, colore=[235, 242, 252], accento=ARANCIO, etichette=[]),
    dict(tipo="barrato", t0=w("pannelli") - 0.05, t1=DA - 0.1, testo="Pannelli tradizionali", y=0.66),
    dict(TAV, t0=DA, t1=MA, numero="03", titolo="Da fuori"),
    dict(tipo="confronto", t0=DA + 0.1, t1=MA, y=0.45, sinistra="COPPO IN COTTO", destra="COPPO ENERSUN",
         t_uguale=w("normale")),
    dict(TAV, t0=MA, t1=PER, numero="04", titolo="Composizione del coppo"),
    dict(tipo="strati", t0=MA, t1=PER, y=0.47, passo=104, in_45=dict(passo=92), cella=4,
         strati=[[round(T_STR + k * 0.3, 2)] + s for k, s in enumerate(STRATI)],
         evidenzia=[[w("vetro") + 0.05, w("capace"), 1]], t_luce=w("luce"), t_energia=w("energia", dopo=20)),
    dict(TAV, t0=MENTRE, t1=ANCHE, numero="05", titolo="Come funziona"),
    dict(tipo="flusso", t0=MENTRE + 0.1, t1=ANCHE, y=0.45, colore=[235, 242, 252], accento=ARANCIO,
         nodi=[["sole", "LUCE DEL SOLE"], ["cella", "CELLA\nFOTOVOLTAICA"], ["casa", "ENERGIA\nPER LA CASA"]]),
    dict(tipo="flash", t0=CTA, dur=0.2),
    dict(tipo="chiusura", t0=CTA + 0.1, t1=T, logo="../../brand/enersun/logo/logo-bianco.png", bottone="Scopri di più",
         accento=ARANCIO, font=OSWALD, peso=600, cursore=round(w("Scopri", prima=0) - CTA, 2)),
]
# parole già scritte a schermo: lì niente sottotitoli; dalla CTA c'è il cartello
ESCLUDI = [[CON, w("puoi") - 0.05], [w("i", dopo=10) - 0.02, DA - 0.05], [w("coppo", dopo=14) - 0.02, MA - 0.05],
           [CTA, T]]

STILI = {
    "sub": dict(font=OSWALD, peso=600, size=62, colore=BIANCO + [255], colore_attiva=ARANCIO + [255],
                contorno=[5, BLU + [255]], y=0.80, y_45=0.86, maxw=0.84, interlinea=1.08),
    "grafica": dict(font=OSWALD, peso=700, size=80, colore=BIANCO + [255], chiave=ARANCIO + [255]),
}
GRADE = "eq=contrast=1.03:saturation=1.03"
OPZ = dict(max_parole=5, max_car=30, min_parole=3, max_unione=1.7)

SFX = [("pop", w("centro") + 0.45, -20, {}), ("whoosh", CON - 0.15, -22, {}), ("whoosh", SENZA - 0.15, -24, {}),
       ("punch", w("pannelli"), -22, {}), ("whoosh", DA - 0.15, -24, {}), ("ding", w("normale") + 0.05, -26, {}),
       ("whoosh", MA - 0.15, -24, {})] + \
      [("click", T_STR + k * 0.3, -30, {}) for k in range(len(STRATI))] + \
      [("riser", w("luce") - 0.6, -28, {}), ("ding", w("luce") + 0.45, -24, {}), ("whoosh", MENTRE - 0.15, -24, {}),
       ("whoosh", ANCHE - 0.15, -24, {}), ("pop", CTA, -20, {}), ("click", w("Scopri", prima=0), -14, {})]


def mixa(out, musica_lufs=-22.0, duck_db=6.0):
    n = int(T * SR)
    voce = a_lunghezza(leggi(VOCE), n)
    voce *= 10 ** ((-16.0 - lufs(voce)) / 20)
    mus = a_lunghezza(leggi(MUSICA), n)
    mus *= 10 ** ((musica_lufs - lufs(mus)) / 20)
    hop = SR // 100
    env = np.sqrt(np.add.reduceat(voce.mean(1) ** 2, np.arange(0, n, hop)) / hop + 1e-12)
    target = np.where(20 * np.log10(env) > -40, 10 ** (-duck_db / 20), 1.0)
    g, cur = np.empty_like(target), 1.0
    a_att, a_rel = 1 - np.exp(-0.01 / 0.08), 1 - np.exp(-0.01 / 0.6)
    for k, tg in enumerate(target):
        cur += (tg - cur) * (a_att if tg < cur else a_rel)
        g[k] = cur
    mus *= np.repeat(g, hop)[:n, None]
    f0 = int((T - 1.6) * SR)
    mus[f0:] *= np.linspace(1, 0, n - f0)[:, None]
    eff = np.zeros((n, 2), np.float32)
    for fn, t, db, op in SFX:
        x = leggi(os.path.join(SFX_DIR, fn + ".wav"))
        s = int(max(0, t) * SR)
        x = x[: n - s] * 10 ** (db / 20)
        eff[s:s + len(x)] += x
    mix = voce + mus + eff
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_f32le", out], input=mix.astype(np.float32).tobytes(), check=True)
    print(f"mix: voce {lufs(voce):.1f} LUFS, musica {lufs(mus):.1f}, totale {lufs(mix):.1f}, "
          f"picco {20 * np.log10(np.abs(mix).max()):.1f} dBFS")


def costruisci():
    t, out = 0.0, []
    for c in TAGLI:
        assert abs(c["t0"] - t) < 0.005, ("buco o sovrapposizione a", t, c)
        c = dict(c); t0, t1 = c.pop("t0"), c.pop("t1"); c["dur"] = round(t1 - t0, 3); out.append(c); t = t1
        assert c["dur"] > 0.5, c
        print(f"  {t0:6.2f}-{t1:6.2f} ({t1 - t0:4.2f} s)  {os.path.basename(c['src'])} da {c['in']}")
    assert abs(T - t) < 0.01
    lv = dict(parole=[[x, round(a, 3), round(e, 3)] for x, a, e in PAROLE], grafiche=[], stili=STILI, escludi=ESCLUDI,
              opzioni=dict(sale=18, scala0=0.94, fade_in=0.22, elementi=ELEMENTI, **OPZ))
    cfg = dict(uscita=f"video/{NOME}", grade=GRADE, tagli=out, stili={}, testi=[], cartello=None, livello=lv,
               sovrapposizioni=[], audio=dict(mix="lavoro/mix.wav"))
    json.dump(cfg, open(os.path.join(D, "montaggio.json"), "w"), ensure_ascii=False, indent=1)
    mixa(os.path.join(D, "lavoro/mix.wav"))
    print(f"\n{NOME}: {T} s · sottotitoli:")
    for fr in frasi(PAROLE, escludi=[tuple(e) for e in ESCLUDI], **OPZ):
        print(f"  {fr[0][1]:6.2f}  {' '.join(x for x, _, _ in fr)}")


if __name__ == "__main__":
    costruisci()
