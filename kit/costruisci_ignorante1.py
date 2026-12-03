#!/usr/bin/env python3
"""Ad «ignorante» senza avatar sullo script 1 del cliente (voce V5 di Stefano), 2026-11-17.

Solo riprese e render già pronti (zero crediti). Stile fumetto: pop-up che entrano a scatto con rimbalzo
(eccezione alla regola 19 approvata per questa ad), timbri, «BOOM!», raggiere, linee cinetiche, flash, tremolii.
Esplosioni e linee cinetiche video da Pixabay (Pixabay Content License: uso commerciale e modifiche consentiti,
senza attribuzione), fuse sul montaggio con «screen» (fondo nero) o «multiply» (fondo bianco).
Niente fuoco realistico sul prodotto; sulla frase della bolletta solo sottotitoli.

Audio (mix fatto qui, poi monta_locale lo porta a -14 LUFS):
- voce: traccia della voce del finale V5 separata con Demucs;
- musica: Mixkit «Basketball Training» (#349, Mixkit Stock Music Free License), 90 BPM. La ripartenza della
  batteria (32,01 s nel brano) cade su «Adesso» (3,74 s); prima la musica è filtrata e bassa. Tagli e colpi
  grossi sono sulla griglia dei battiti (0,6675 s);
- effetti: libreria CC0 della skill sound-effects, un suono per evento.

Uso: python3 costruisci_ignorante1.py   → ads/2026-11-coppo-ignorante-s1/montaggio.json + lavoro/mix.wav
"""
import json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from costruisci_sergio2 import (b, tr, parole_whisper, SCRIPT_A, F, M, NAVY, ORANGE, DRONE, BORGO, GRANDINE,
                                IMPATTO, POSA1, R)
from livello_testi import allinea, frasi

NOME = "2026-11-coppo-ignorante-s1"
T = 40.30
NU = M + "sergio/nuovi/clip/"
T1, T1R, R2, E2 = NU + "T1.mp4", NU + "T1r.mp4", NU + "R2.mp4", NU + "E2.mp4"
PX = M + "vfx-gratis/pixabay/"
ESPLOSIONE = PX + "212968_large.mp4"   # anello di energia su fondo nero
LINEE = PX + "245502_large.mp4"        # linee cinetiche da manga, nere su fondo bianco
GIALLO = [255, 214, 0]
SFX_DIR = os.path.expanduser("~/.claude/skills/sound-effects/sfx/")

# griglia della musica sul montaggio: battito ogni 0,6675 s a partire da «Adesso» (3,74 s)
DROP, BATTITO = 3.74, 0.6675
MUS_IN = 32.01 - DROP          # da dove parte il brano perché la ripartenza cada su DROP
IMPATTO_M = 12.41              # chicco di grandine sul battito (la parola «ultra» è a 12,67)

TAGLI = [
    b(0.00, 1.26, DRONE, 0.0, telefono=3, zoom=0.03),
    b(1.26, 3.74, DRONE, 1.26, telefono=3, zoom=0.05, punch=1.28, scossa=0.0),        # zoom a scatto su «vincoli»
    b(3.74, 8.41, T1, 0.0, speed=0.8, scossa=0.0),                                    # BOOM: il coppo appare
    b(8.41, 14.41, GRANDINE, round(IMPATTO - (IMPATTO_M - 8.41), 3), scossa=round(IMPATTO_M - 8.41, 3),
      **tr("smoothleft", 0.2)),
    b(14.41, 18.41, R2, 0.0, **tr("zoomin", 0.25)),                                   # il sole accende la cella
    b(18.41, 21.05, BORGO, 1.0, telefono=3, zoom=0.04, **tr("slideup", 0.25)),
    b(21.05, 24.41, BORGO, 3.64, telefono=3, zoom=0.04, punch=1.15, scossa=0.0),      # «pannelli a vista» barrato
    b(24.41, 28.42, POSA1, 3.0, telefono=2, zoom=0.06, **tr("smoothleft", 0.2)),
    b(28.42, 32.42, POSA1, 7.01, telefono=2, zoom=0.05, punch=1.2, scossa=0.0),       # timbro «senza forare»
    b(32.42, 35.09, E2, 0.0, **tr("zoomin", 0.25)),
    b(35.09, 40.30, T1R, 0.0, speed=0.9, scossa=0.0),                                 # chiusura: il logo sbatte
]

POP = dict(fondo=[255, 255, 255, 255], colore=NAVY + [255], accento=ORANGE + [255], bordo=[20, 20, 20, 255],
           font=F + "Poppins-ExtraBold.ttf", size=54)
ANTON = F + "Anton-Regular.ttf"
ELEMENTI = [
    # 1 · hook
    dict(tipo="sticker", t0=0.12, t1=1.18, icona="pin", testo="Centro storico?", y=0.42, **POP),
    dict(tipo="flash", t0=1.26, dur=0.14),
    dict(tipo="timbro", t0=1.30, t1=3.55, testo="VINCOLI?", y=0.42, fondo=[255, 255, 255, 240],
         colore=[220, 30, 30, 255], font=ANTON, size=124),
    # 2 · BOOM e titolo
    dict(tipo="flash", t0=DROP, dur=0.3),
    dict(tipo="boom", t0=DROP, t1=5.35, testo="BOOM!", y=0.22, r=300, font=F + "Bangers-Regular.ttf", size=190,
         in_45=dict(y=0.273, r=210, size=135)),
    dict(tipo="raggiera", t0=5.74, t1=8.25, y=0.20, r=560, colore_raggi=GIALLO, alpha_raggi=0.33, in_45=dict(y=0.263)),
    dict(tipo="slam", t0=5.74, t1=8.25, testo="COPPO FOTOVOLTAICO\nENERSUN", y=0.20, font=ANTON, size=128,
         colore=[255, 255, 255, 255], chiave=ORANGE + [255], in_45=dict(y=0.263)),
    # 3 · grandine
    dict(tipo="sticker", t0=8.55, t1=10.75, icona="check", testo="Identico a un coppo in cotto", y=0.30, **POP),
    dict(tipo="flash", t0=IMPATTO_M, dur=0.25),
    dict(tipo="onda", t0=IMPATTO_M, t1=IMPATTO_M + 0.8, cx=560, cy=1000),
    dict(tipo="azione", t0=IMPATTO_M, t1=IMPATTO_M + 0.5, cx=560, cy=1000),
    dict(tipo="timbro", t0=IMPATTO_M + 0.04, t1=14.05, testo="ULTRA RESISTENTE", y=0.22, fondo=GIALLO + [255],
         colore=[20, 20, 20, 255], colore_testo=NAVY + [255], font=ANTON, size=96, in_45=dict(y=0.255)),
    dict(tipo="sticker", t0=12.75, t1=14.05, testo="Vetro temprato 5 mm", y=0.335, in_45=dict(y=0.345),
         **dict(POP, fondo=NAVY + [255], colore=[255, 255, 255, 255], bordo=[255, 255, 255, 255])),
    # 4 · dal sole all'energia
    dict(tipo="sticker", t0=14.55, t1=15.95, icona="sole", testo="Luce del sole", y=0.17, **POP),
    dict(tipo="sticker", t0=16.0, t1=18.25, icona="fulmine", testo="Energia per casa", y=0.17, **POP),
    # 5 · stesso aspetto, niente pannelli a vista (sulla bolletta solo sottotitoli)
    dict(tipo="sticker", t0=18.85, t1=20.45, icona="check", testo="Stesso aspetto di sempre", y=0.42, **POP),
    dict(tipo="barrato", t0=20.55, t1=22.4, testo="Pannelli a vista", y=0.42, font=ANTON, size=92),
    # 6 · posa
    dict(tipo="sticker", t0=26.7, t1=28.3, icona="check", testo="Sui coppi esistenti", y=0.62, **POP),
    dict(tipo="flash", t0=28.42, dur=0.15),
    dict(tipo="timbro", t0=28.42, t1=29.72, testo="SENZA FORARE", y=0.62, fondo=ORANGE + [255],
         colore=[255, 255, 255, 255], colore_testo=[255, 255, 255, 255], font=ANTON, size=110),
    dict(tipo="sticker", t0=29.8, t1=31.95, icona="check", testo="Niente lavori invasivi", y=0.62, **POP),
    # 8 · chiusura
    dict(tipo="flash", t0=35.09, dur=0.22),
    dict(tipo="chiusura", t0=35.09, t1=T, logo="../../brand/enersun/logo/logo-bianco.png", bottone="Scopri di più",
         sotto="Consulenza gratuita", accento=ORANGE, font=F + "Poppins-Bold.ttf", slam=True, raggi=True,
         r=470, colore_raggi=GIALLO, alpha_raggi=0.4),
]

FX = [
    dict(src=LINEE, **{"in": 0.0}, dur=1.15, t0=1.26, modo="multiply", opacita=0.55, stira=True),
    # l'esplosione della ripartenza parte da dietro il «BOOM!», sopra il coppo (non lo copre)
    dict(src=ESPLOSIONE, **{"in": 0.0}, dur=1.8, t0=DROP, modo="screen", opacita=0.95, speed=1.3,
         larghezza=1600, larghezza_45=1200, cx=540, cy=422, cy_45=525),
    dict(src=LINEE, **{"in": 3.0}, dur=0.75, t0=11.68, modo="multiply", opacita=0.5, stira=True),
    dict(src=ESPLOSIONE, **{"in": 0.0}, dur=0.9, t0=IMPATTO_M, modo="screen", opacita=0.7, speed=1.5,
         larghezza=1700, cx=560, cy=1000),
    dict(src=LINEE, **{"in": 6.0}, dur=0.6, t0=28.42, modo="multiply", opacita=0.45, stira=True),
    dict(src=ESPLOSIONE, **{"in": 0.0}, dur=0.8, t0=35.09, modo="screen", opacita=0.55, speed=1.5,
         larghezza=2200, cx=540, cy=1344, cy_45=1091),
    dict(src=LINEE, **{"in": 8.0}, dur=0.8, t0=35.09, modo="screen", opacita=0.5, stira=True, inverti=True),
]

# sottotitoli nascosti mentre a schermo c'è la stessa frase (regola del cliente), negli altri momenti sempre visibili
ESCLUDI = [[0.30, 1.14], [1.20, 1.66], [5.66, 8.41], [8.10, 10.70], [12.35, 14.15], [15.17, 15.95], [15.95, 18.10],
           [18.80, 20.50], [20.50, 22.45], [26.62, 28.40], [28.40, 29.75], [29.75, 32.0], [34.80, T]]

STILI = {
    "sub": dict(font=F + "Poppins-ExtraBold.ttf", size=58, colore=[255, 255, 255, 255], colore_attiva=GIALLO + [255],
                contorno=[8, [0, 0, 0, 255]], y=0.79, y_45=0.88, maxw=0.82, interlinea=1.15),
    "grafica": dict(font=ANTON, size=96, colore=[255, 255, 255, 255], chiave=ORANGE + [255]),
}
GRADE = "eq=contrast=1.08:saturation=1.12"

# effetti sonori: (file, secondo sul montaggio, guadagno dB, opzioni). «fine»: il suono finisce in quel punto
# (salite); «dur»: tengo solo gli ultimi secondi; «taglia»: tengo solo i primi secondi, con sfumatura (le code
# lunghe dei colpi coprivano «Enersan»)
SFX = [
    ("pop/fs-824189-pop-in-sfx.ogg", 0.12, -12, {}),
    ("whoosh/fs-683101-quick-woosh.ogg", 1.19, -12, {}),
    ("impact/kenney-impact-impactpunch-heavy-000.ogg", 1.30, -6, {}),
    ("riser/fs-685256-riser-sound-effect-short-wav.ogg", DROP, -14, {"fine": True}),
    ("impact/fs-347561-micheal-bay-hit.ogg", DROP, -5, {"taglia": 1.0}),
    ("impact/fs-177242-cinematic-impact.ogg", 5.74, -11, {"taglia": 0.7}),
    ("whoosh/fs-264777-swoosh.ogg", 8.35, -12, {}),
    ("pop/fs527522.ogg", 8.55, -12, {}),
    ("riser/fs867126.ogg", IMPATTO_M, -14, {"fine": True}),
    ("impact/kenney-sci-lowfrequency-explosion-001.ogg", IMPATTO_M, -4, {}),
    ("pop/kenney-interface-drop-001.ogg", 12.75, -12, {}),
    ("whoosh/fs-169867-swoosh.ogg", 14.35, -12, {}),
    ("pop/fs202230.ogg", 14.55, -12, {}),
    ("riser/kenney-digital-powerup2.ogg", 16.0, -12, {}),
    ("transition/fs-702773-swipe-wav.ogg", 18.35, -12, {}),
    ("pop/fs323738.ogg", 18.85, -12, {}),
    ("pop/fs-447910-plop.ogg", 20.55, -13, {}),
    ("ui-blip/kenney-digital-twotone1.ogg", 21.05, -12, {}),
    ("impact/kenney-impact-impactsoft-heavy-000.ogg", 21.05, -10, {}),
    ("whoosh/fs-127197-fast-simple-chop-5-aif.ogg", 24.38, -16, {}),
    ("pop/fs-824189-pop-in-sfx.ogg", 26.7, -12, {}),
    ("impact/kenney-impact-impactpunch-heavy-001.ogg", 28.42, -6, {}),
    ("pop/kenney-interface-drop-002.ogg", 29.8, -12, {}),
    ("transition/fs-786514-swoosh-v2.ogg", 32.36, -12, {}),
    ("riser/fs-685256-riser-sound-effect-short-wav.ogg", 35.09, -14, {"fine": True}),
    ("impact/fs-222517-dramatic-hit.ogg", 35.09, -5, {"taglia": 1.2}),
    ("click/kenney-interface-click-001.ogg", 35.55, -10, {}),
    ("ding/kenney-interface-confirmation-001.ogg", 35.9, -14, {}),
]

SR = 48000


def leggi(src, ss=0.0, t=None, af=None):
    arg = ["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", f"{ss:.3f}"] + (["-t", f"{t:.3f}"] if t else []) + \
          ["-i", src] + (["-af", af] if af else []) + ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(arg, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def lufs(x):
    r = subprocess.run(["ffmpeg", "-nostdin", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128",
                        "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True)
    return float(r.stderr.decode().rsplit("I:", 1)[1].split("LUFS")[0])


def a_lunghezza(x, n):
    return np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n]


def mixa(out, musica_lufs=-19.0, duck_db=8.0):
    n = int(T * SR)
    d = os.path.join(R, "ads", NOME)
    voce = a_lunghezza(leggi(os.path.join(d, M, "sergio/separati/htdemucs/V5/vocals.wav")), n)
    mp = os.path.join(d, M, "musica/mixkit/mk_349.mp3")
    piena = a_lunghezza(leggi(mp, MUS_IN, T), n)
    filtrata = a_lunghezza(leggi(mp, MUS_IN, T, "lowpass=f=420,lowpass=f=420"), n)
    i, xf = int(DROP * SR), int(0.03 * SR)
    w = np.zeros(n, np.float32); w[i:] = 1; w[i - xf:i] = np.linspace(0, 1, xf)
    mus = piena * w[:, None] + filtrata * (1 - w[:, None]) * 10 ** (-3 / 20)   # prima della ripartenza: filtrata e più bassa
    mus *= 10 ** ((musica_lufs - lufs(piena[i:])) / 20)
    # ducking: la musica scende di duck_db (8 dB) quando parla la voce (attacco 40 ms, rilascio 300 ms, anticipo 30 ms);
    # sulla ripartenza scende solo di 2 dB per non spegnere il colpo
    hop = SR // 100
    mono = voce.mean(1)
    env = np.sqrt(np.add.reduceat(mono ** 2, np.arange(0, n, hop)) / hop + 1e-12)
    tempi = np.arange(len(env)) * 0.01
    prof = np.where((tempi >= DROP) & (tempi < DROP + 0.7), 2.0, duck_db)
    target = np.where(20 * np.log10(env) > -38, 10 ** (-prof / 20), 1.0)
    g, cur = np.empty_like(target), 1.0
    a_att, a_rel = 1 - np.exp(-0.01 / 0.04), 1 - np.exp(-0.01 / 0.30)
    for k, tg in enumerate(target):
        cur += (tg - cur) * (a_att if tg < cur else a_rel)
        g[k] = cur
    g = np.roll(g, -3); g[-3:] = g[-4]
    mus *= np.repeat(g, hop)[:n, None]
    f0 = int((T - 1.6) * SR)
    mus[f0:] *= np.linspace(1, 0, n - f0)[:, None]
    eff = np.zeros((n, 2), np.float32)
    for fn, t, db, op in SFX:
        x = leggi(SFX_DIR + fn)
        if op.get("dur"):
            x = x[-int(op["dur"] * SR):]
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
    parole = allinea(SCRIPT_A, parole_whisper("V5"))
    lv = dict(parole=[[w, round(a, 3), round(e, 3)] for w, a, e in parole], grafiche=[], stili=STILI, escludi=ESCLUDI,
              opzioni=dict(sale=30, scala0=0.85, fade_in=0.25, max_parole=6, max_car=32, elementi=ELEMENTI))
    cfg = dict(uscita=f"video/{NOME}", grade=GRADE, tagli=out, stili={}, testi=[], cartello=None, livello=lv, fx=FX,
               audio=dict(mix="lavoro/mix.wav"))
    d = os.path.join(R, "ads", NOME)
    json.dump(cfg, open(os.path.join(d, "montaggio.json"), "w"), ensure_ascii=False, indent=1)
    mixa(os.path.join(d, "lavoro/mix.wav"))
    print(f"\n{NOME}: {T} s · sottotitoli:")
    for fr in frasi(parole, escludi=[tuple(e) for e in ESCLUDI], max_parole=6, max_car=32):
        print(f"  {fr[0][1]:6.2f}  {' '.join(w for w, _, _ in fr)}")
    print("tagli sui battiti (errore in ms):",
          ", ".join(f"{x['t0']:.2f}={((x['t0'] - DROP) / BATTITO - round((x['t0'] - DROP) / BATTITO)) * BATTITO * 1000:+.0f}"
                    for x in TAGLI[2:]))


if __name__ == "__main__":
    costruisci()
