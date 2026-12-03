#!/usr/bin/env python3
"""Ad «boomer» (stile ignorante, Windows Movie Maker) sullo script 4 del coppo, voce V4 di Sergio. 2026-12-03, zero crediti.

Voce: traccia V4 presa dalla ad b-roll di ottobre e separata con Demucs (materiali/sergio/separati/htdemucs/V4),
tempi delle parole in materiali/sergio/parole/voc_V4b.csv. Musica: Mixkit #267 (circa 109,8 BPM); la parte piena
del brano (11,85 s) cade su «nasce» (KABOOM), prima l'intro più bassa e filtrata. Il logo sbatte su «Clicca», sul battito.
Scene: volo sul centro storico e borgo (AI già generate), B1 del video 2 (pannelli tradizionali, non il prodotto),
T1/R1/R3/R2/E1/E2/T1r (scene 3D di ottobre dal render del brand), riprese vere 0198 e 0049 (solo il tratto senza mani).
Claim senza fonte («l'unica», «senza fori», «consulenza gratuita») solo a voce e nei sottotitoli.

Uso: python3 costruisci_boomer_s4.py → ads/2026-12-coppo-boomer-s4/montaggio.json + lavoro/mix.wav
"""
import csv, json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from costruisci_sergio2 import b, F, M, ORANGE, NAVY, R, DRONE, BORGO, COPPI, POSA1
from costruisci_ignorante1 import leggi, lufs, a_lunghezza, SR, ESPLOSIONE, LINEE
from livello_testi import allinea, frasi

NOME = "2026-12-coppo-boomer-s4"
T = 46.4
NU = M + "sergio/nuovi/clip/"
T1, T1R, R1, R2, R3, E1, E2 = (NU + f"{x}.mp4" for x in ("T1", "T1r", "R1", "R2", "R3", "E1", "E2"))
SFX_DIR = os.path.join(R, "materiali/sfx-extra/sintetici")   # effetti sintetici: kit/sfx_sintetici.py
B1 = "../2026-12-coppo-sergio-s2/lavoro/clip/B1.mp4"
TESTO = ("Abiti in centro storico in Emilia-Romagna? Per chi vive in un borgo o in una zona vincolata, installare i "
         "pannelli fotovoltaici tradizionali può essere complicato. Per questo nasce il coppo fotovoltaico Enersun: "
         "l'unica soluzione fotovoltaica pensata per produrre energia nei centri storici. Si integra con la copertura "
         "esistente, mantiene l'aspetto dei coppi tradizionali e non crea l'impatto visivo dei pannelli solari a "
         "vista. Così il tuo tetto conserva la sua estetica originale, ma inizia finalmente a produrre energia per la "
         "tua casa. E grazie al fissaggio senza fori, l'installazione è semplice e pensata per non stravolgere la "
         "copertura. Vuoi scoprire se è adatto al tuo tetto? Clicca su «Scopri di più» e richiedi una consulenza "
         "gratuita.")
PW = [(r["text"].strip(), int(r["start"]) / 1000)
      for r in csv.DictReader(open(os.path.join(R, "materiali/sergio/parole/voc_V4b.csv"))) if r["text"].strip()]

# musica: battito 0,5465 s; la parte piena del brano (11,85 s) cade su DROP
MUSICA = M + "musica/mixkit/mk_267.mp3"
DROP, BATTITO = 10.06, 0.5465
MUS_IN = 11.85 - DROP
CTA = DROP + 57 * BATTITO          # 41,21 s, sul battito: «Clicca» è a 41,28


def tr(tipo, dur):
    return dict(transizione=dict(tipo=tipo, dur=dur))


TAGLI = [
    b(0.00, 2.04, DRONE, 0.0, telefono=3, zoom=0.05),                                     # «Abiti in centro storico…»
    b(2.04, 5.48, BORGO, 1.0, telefono=3, zoom=0.04, **tr("circleopen", 0.3)),           # borgo, zona vincolata
    b(5.48, DROP, B1, 0.4, telefono=3, scossa=2.8, **tr("pixelize", 0.3)),                # pannelli tradizionali: CRASH
    b(DROP, 12.62, T1, 0.0, scossa=0.0, **tr("fadewhite", 0.25)),                        # KABOOM: nasce il coppo
    b(12.62, 17.78, R1, 0.0, speed=0.97, **tr("radial", 0.35)),                          # «l'unica soluzione…»
    b(17.78, 22.46, COPPI, 2.0, zoom=0.05, **tr("diagtl", 0.3)),                         # coppi veri: aspetto tradizionale
    b(22.46, 26.03, R3, 0.8, **tr("rectcrop", 0.35)),                                    # si ricompone: niente pannelli a vista
    b(26.03, 29.20, R2, 2.8, **tr("circlecrop", 0.35)),                                  # il sole accende la cella
    b(29.20, 32.44, E1, 1.5, **tr("wiperight", 0.3)),                                    # energia per la casa
    b(32.44, 35.40, COPPI, 18.0, zoom=0.03, **tr("vertopen", 0.3)),                     # fissaggio: il supporto sotto il bordo
    b(35.40, 38.64, POSA1, 7.0, speed=0.77, zoom=0.03, **tr("slideleft", 0.3)),          # posa, tratto senza mani
    b(38.64, CTA, E2, 0.0, **tr("diagbr", 0.35)),                                        # «Vuoi scoprire…?»
    b(CTA, T, T1R, 0.0, speed=0.9, scossa=0.0, **tr("fadewhite", 0.25)),                # chiusura: il logo sbatte
]

ARCHIVO, COMIC, BANGERS, ANTON = (F + x for x in ("ArchivoBlack-Regular.ttf", "ComicNeue-Bold.ttf",
                                                   "Bangers-Regular.ttf", "Anton-Regular.ttf"))
GIALLO = [255, 214, 0]
POP = dict(fondo=[255, 255, 255, 255], colore=NAVY + [255], accento=ORANGE + [255], bordo=[20, 20, 20, 255],
           font=F + "Poppins-ExtraBold.ttf", size=54)


def wa(t0, t1, testo, **kw):
    return dict(tipo="wordart", t0=t0, t1=t1, testo=testo, **kw)


def boom(t0, t1, testo, **kw):
    return dict(tipo="boom", t0=t0, t1=t1, testo=testo, font=BANGERS, **kw)


ELEMENTI = [
    # 1 · hook
    wa(0.10, 1.98, "CENTRO\nSTORICO?", font=ARCHIVO, size=150, y=0.25, riempimento="arcobaleno", entrata="gira",
       dur_in=0.6, stelline=True, in_45=dict(y=0.30)),
    # 2 · zona vincolata
    dict(tipo="timbro", t0=4.30, t1=5.45, testo="ZONA VINCOLATA", y=0.28, fondo=[255, 255, 255, 240],
         colore=[220, 30, 30, 255], font=ANTON, size=110, in_45=dict(y=0.32)),
    # 3 · pannelli tradizionali barrati, poi CRASH su «complicato»
    dict(tipo="barrato", t0=5.80, t1=7.85, testo="Pannelli tradizionali", y=0.30, font=ANTON, size=92),
    dict(tipo="flash", t0=8.26, dur=0.15),
    boom(8.26, 9.70, "CRASH!", y=0.22, r=240, size=150, in_45=dict(y=0.27, r=180, size=115)),
    # 4 · KABOOM, titolo WordArt d'oro a onda, fuochi d'artificio
    dict(tipo="flash", t0=DROP, dur=0.35),
    boom(DROP + 0.02, 10.80, "KABOOM!", y=0.20, r=280, size=170, in_45=dict(y=0.26, r=200, size=125)),
    wa(10.84, 12.58, "COPPO\nFOTOVOLTAICO\nENERSUN", font=ARCHIVO, size=84, y=0.24, riempimento="oro",
       forma="onda", entrata="zoom", dur_in=0.5, stelline=True, n_stelline=12, in_45=dict(y=0.31, size=70)),
    dict(tipo="fuochi", t0=10.3, t1=13.4, scoppi=[[10.3, 0.22, 0.12], [10.9, 0.78, 0.10], [11.7, 0.50, 0.08]]),
    # 6 · aspetto dei coppi tradizionali
    dict(tipo="sticker", t0=20.40, t1=22.40, icona="check", testo="Aspetto dei coppi tradizionali", y=0.30, **POP),
    # 7 · pannelli a vista barrati
    dict(tipo="barrato", t0=24.30, t1=25.95, testo="Pannelli a vista", y=0.30, font=ANTON, size=92),
    # 8 · ENERGIA! con stelline
    wa(30.45, 32.40, "ENERGIA!", font=ARCHIVO, size=170, y=0.24, riempimento="fuoco", entrata="rimbalzo",
       dur_in=0.7, stelline=True, n_stelline=10, in_45=dict(y=0.29)),
    # 10 · il tuo tetto?
    wa(39.70, CTA - 0.05, "IL TUO\nTETTO?", font=COMIC, size=140, y=0.24, riempimento="blu", entrata="vola_sx",
       dur_in=0.45, in_45=dict(y=0.29)),
    # 11 · il logo sbatte con la raggiera, il cursore clicca «Scopri di più» su «Scopri», fuochi
    dict(tipo="flash", t0=CTA, dur=0.25),
    dict(tipo="chiusura", t0=CTA, t1=T, logo="../../brand/enersun/logo/logo-bianco.png", bottone="Scopri di più",
         accento=ORANGE, font=F + "Poppins-Bold.ttf", slam=True, raggi=True, r=470, colore_raggi=GIALLO,
         alpha_raggi=0.4, cursore=round(41.80 + 0.04 - CTA, 2)),
    dict(tipo="fuochi", t0=42.6, t1=T, scoppi=[[42.6, 0.22, 0.08], [43.4, 0.78, 0.07], [44.6, 0.40, 0.07]]),
]

FX = [
    dict(src=LINEE, **{"in": 3.0}, dur=0.6, t0=8.20, modo="multiply", opacita=0.5, stira=True),
    dict(src=ESPLOSIONE, **{"in": 0.0}, dur=1.6, t0=DROP, modo="screen", opacita=0.9, speed=1.3,
         larghezza=1500, larghezza_45=1150, cx=540, cy=420, cy_45=480),
    dict(src=ESPLOSIONE, **{"in": 0.0}, dur=0.8, t0=CTA, modo="screen", opacita=0.55, speed=1.5,
         larghezza=2200, cx=540, cy=1344, cy_45=1091),
]

# sottotitoli nascosti solo dove le stesse parole sono già scritte a schermo
ESCLUDI = [[0.03, 1.98], [4.30, 5.45], [5.75, 7.85], [10.60, 12.58], [20.40, 22.40], [24.30, 25.95], [CTA - 0.05, T]]

STILI = {
    "sub": dict(font=COMIC, size=64, colore=[255, 255, 255, 255], colore_attiva=GIALLO + [255],
                contorno=[8, [0, 0, 0, 255]], y=0.79, y_45=0.88, maxw=0.82, interlinea=1.15),
    "grafica": dict(font=ANTON, size=96, colore=[255, 255, 255, 255], chiave=ORANGE + [255]),
}
GRADE = "eq=contrast=1.08:saturation=1.15"

SFX = [   # effetti sintetici (kit/sfx_sintetici.py), uno per evento, sotto la voce; colpi tagliati corti
    ("whoosh", 0.10, -14, {}),
    ("ding", 0.70, -18, {}),
    ("punch", 4.30, -10, {}),          # timbro
    ("plop", 5.80, -14, {}),                                  # barrato
    ("punch", 8.26, -9, {}),           # CRASH
    ("riser", DROP, -15, {"fine": True}),
    ("kaboom", DROP, -6, {"taglia": 0.9}),        # KABOOM
    ("whoosh", 10.84, -15, {}),                            # titolo WordArt
    ("ding", 11.4, -18, {}),
    ("pop", 20.40, -13, {}),                           # sticker
    ("plop", 24.30, -14, {}),                                 # barrato
    ("plop", 30.75, -13, {}),                                 # ENERGIA! rimbalza
    ("conferma", 31.2, -18, {}),
    ("whoosh", 39.70, -15, {}),                       # IL TUO TETTO?
    ("riser", CTA, -15, {"fine": True}),
    ("hit", CTA, -7, {"taglia": 1.0}),            # il logo sbatte
    ("click", 41.84, -10, {}),                   # clic del cursore
]


def mixa(out, musica_lufs=-19.5, duck_db=8.0):
    n = int(T * SR)
    voce = a_lunghezza(leggi(os.path.join(R, "materiali/sergio/separati/htdemucs/V4/vocals.wav")), n)
    mp = os.path.join(R, "materiali/musica/mixkit/mk_267.mp3")
    piena = a_lunghezza(leggi(mp, MUS_IN, T), n)
    filtrata = a_lunghezza(leggi(mp, MUS_IN, T, "lowpass=f=600"), n)
    i, xf = int(DROP * SR), int(0.03 * SR)
    w = np.zeros(n, np.float32); w[i:] = 1; w[i - xf:i] = np.linspace(0, 1, xf)
    mus = piena * w[:, None] + filtrata * (1 - w[:, None]) * 10 ** (-4 / 20)   # prima del KABOOM: filtrata e più bassa
    mus *= 10 ** ((musica_lufs - lufs(piena[i:])) / 20)
    hop = SR // 100
    mono = voce.mean(1)
    env = np.sqrt(np.add.reduceat(mono ** 2, np.arange(0, n, hop)) / hop + 1e-12)
    tempi = np.arange(len(env)) * 0.01
    prof = np.where(((tempi >= DROP) & (tempi < DROP + 0.6)) | ((tempi >= CTA) & (tempi < CTA + 0.5)), 2.0, duck_db)
    target = np.where(20 * np.log10(env) > -38, 10 ** (-prof / 20), 1.0)
    g, cur = np.empty_like(target), 1.0
    a_att, a_rel = 1 - np.exp(-0.01 / 0.04), 1 - np.exp(-0.01 / 0.30)
    for k, tg in enumerate(target):
        cur += (tg - cur) * (a_att if tg < cur else a_rel)
        g[k] = cur
    g = np.roll(g, -3); g[-3:] = g[-4]
    mus *= np.repeat(g, hop)[:n, None]
    f0 = int((T - 1.4) * SR)
    mus[f0:] *= np.linspace(1, 0, n - f0)[:, None]
    eff = np.zeros((n, 2), np.float32)
    for fn, t, db, op in SFX:
        x = leggi(os.path.join(SFX_DIR, fn + ".wav"))
        if op.get("taglia"):
            x = x[:int(op["taglia"] * SR)].copy()
            k = min(len(x), int(0.35 * SR))
            x[-k:] *= np.linspace(1, 0, k)[:, None]
        s = int((t - (len(x) / SR if op.get("fine") else 0)) * SR)
        if s < 0:
            x, s = x[-s:], 0
        x = x[: n - s] * 10 ** (db / 20)
        eff[s:s + len(x)] += x
    mix = voce + mus + eff
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_f32le", out], input=mix.astype(np.float32).tobytes(), check=True)
    print(f"mix: voce {lufs(voce):.1f} LUFS, musica {lufs(mus):.1f}, effetti {lufs(eff):.1f}, totale {lufs(mix):.1f}, "
          f"picco {20 * np.log10(np.abs(mix).max()):.1f} dBFS")


def costruisci():
    t, out = 0.0, []
    for c in TAGLI:
        assert abs(c["t0"] - t) < 0.005, ("buco o sovrapposizione a", t, c)
        c = dict(c); t0, t1 = c.pop("t0"), c.pop("t1"); c["dur"] = round(t1 - t0, 3); out.append(c); t = t1
    assert abs(T - t) < 0.01
    parole = allinea(TESTO, PW)
    lv = dict(parole=[[x, round(a, 3), round(e, 3)] for x, a, e in parole], grafiche=[], stili=STILI, escludi=ESCLUDI,
              opzioni=dict(sale=30, scala0=0.85, fade_in=0.25, max_parole=5, max_car=30, elementi=ELEMENTI))
    cfg = dict(uscita=f"video/{NOME}", grade=GRADE, tagli=out, stili={}, testi=[], cartello=None, livello=lv, fx=FX,
               sovrapposizioni=[], audio=dict(mix="lavoro/mix.wav"))
    d = os.path.join(R, "ads", NOME)
    json.dump(cfg, open(os.path.join(d, "montaggio.json"), "w"), ensure_ascii=False, indent=1)
    mixa(os.path.join(d, "lavoro/mix.wav"))
    print(f"\n{NOME}: {T} s · sottotitoli:")
    for fr in frasi(parole, escludi=[tuple(e) for e in ESCLUDI], max_parole=5, max_car=30):
        print(f"  {fr[0][1]:6.2f}  {' '.join(x for x, _, _ in fr)}")


if __name__ == "__main__":
    costruisci()
