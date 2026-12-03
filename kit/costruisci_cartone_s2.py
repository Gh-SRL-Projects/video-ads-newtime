#!/usr/bin/env python3
"""Cartone animato sullo script 2 del cliente, dicembre 2026. Video 7 del piano, prima ad a cartone.

Scene a cartone 3D (stile film d'animazione) con il personaggio inventato Ottavio, generate su Higgsfield (Nano Banana
Pro + Seedance 2.5) in ads/2026-12-coppo-cartone-s2/lavoro/clip/C<n>.mp4. Il prodotto non è disegnato: quando entra in
scena il coppo si passa alle scene 3D dal render del brand (T1, R3, T3, R2). Voce narrante «Orion» (text2speech_v2 /
ElevenLabs). Musica Mixkit. Scritte allegre (Poppins ExtraBold su sticker), sottotitoli Poppins con la parola detta in arancio.

Uso: python3 costruisci_cartone_s2.py → ads/2026-12-coppo-cartone-s2/montaggio.json + lavoro/mix.wav
"""
import json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from costruisci_sergio2 import b, F, M, R, NAVY
from costruisci_ignorante1 import leggi, lufs, a_lunghezza, SR
from livello_testi import allinea, frasi
from allinea_labiale import parole as trascrivi

NOME = "2026-12-coppo-cartone-s2"
T = 51.0
D = os.path.join(R, "ads", NOME)
VOCE = os.path.join(D, "lavoro/voce/voce.wav")
TESTO = open(os.path.join(D, "lavoro/voce/testo.txt")).read()
C = "lavoro/clip/"
NU = M + "sergio/nuovi/clip/"
T1, T3, R2, R3 = (NU + f"{x}.mp4" for x in ("T1", "T3", "R2", "R3"))
SFX_DIR = os.path.join(R, "materiali/sfx-extra/sintetici")
MUSICA = os.path.join(R, "materiali/musica/mixkit/mk_739.mp3")
ARANCIO, BIANCO, SCURO = [247, 92, 3], [255, 255, 255], [40, 28, 20]
PB, PX = F + "Poppins-Bold.ttf", F + "Poppins-ExtraBold.ttf"

PAROLE = allinea(TESTO, [(w, a) for w, a, _ in trascrivi(VOCE)])


def w(k, n=1, dopo=0.0, prima=0.12):
    tr = [a for x, a, _ in PAROLE if x.strip("«»!?,.:") == k and a >= dopo]
    return round(tr[n - 1] - prima, 3)


def tr(tipo, dur):
    return dict(transizione=dict(tipo=tipo, dur=dur))


ALL, NEI, DA, CON, DA2, COSI, CTA = (w("Allora"), w("Nei"), w("Da"), w("Con"), w("Da", 2), w("Così"), w("Clicca"))
MID5, MID6 = round((CON + DA2) / 2, 3), round((DA2 + COSI) / 2 + 0.4, 3)

TAGLI = [
    b(0.00, ALL, C + "C1.mp4", 0.0),                                           # 1 Ottavio sogna il sole
    b(ALL, NEI, C + "C2.mp4", 0.0, **tr("smoothleft", 0.3)),                   # 2 fogli e timbri
    b(NEI, DA, C + "C3.mp4", 0.0, speed=0.8, **tr("smoothleft", 0.3)),          # 3 i pannelli non ci stanno
    b(DA, CON, C + "C4.mp4", 0.0, **tr("fadewhite", 0.3)),                     # 4 puf: il tetto torna libero
    b(CON, MID5, T1, 0.0, **tr("fadewhite", 0.35)),                            # 5 il coppo vero
    b(MID5, DA2, R3, 0.0, **tr("dissolve", 0.35)),                             # 5 si ricompone tra i coppi
    b(DA2, MID6, T3, 0.0, speed=0.9, **tr("fadeblack", 0.3)),                  # 6 la luce accende la cella
    b(MID6, COSI, R2, 0.5, **tr("dissolve", 0.35)),                            # 6 energia per la casa
    b(COSI, CTA, C + "C7.mp4", 0.0, **tr("fadewhite", 0.35)),                  # 7 la poltrona, le bollette volano via
    b(CTA, T, C + "C8.mp4", 0.0, speed=0.88, **tr("smoothleft", 0.3)),         # 8 occhiolino + chiusura
]

STICK = dict(fondo=BIANCO + [255], colore=SCURO + [255], accento=ARANCIO + [255], bordo=SCURO + [255], font=PX, size=58)
ELEMENTI = [
    dict(tipo="sticker", t0=w("centro") - 0.05, t1=ALL - 0.1, icona="pin", testo="Centro storico?", y=0.14, **STICK),
    dict(tipo="barrato", t0=w("pannelli") - 0.05, t1=w("cambiano") + 1.2, testo="Pannelli tradizionali", y=0.14),
    dict(tipo="slam", t0=w("Coppo") - 0.05, t1=MID5 - 0.1, testo="COPPO FOTOVOLTAICO\nENERSUN", y=0.16, font=PX, size=96,
         colore=BIANCO + [255], chiave=ARANCIO + [255], in_45=dict(y=0.2, size=80)),
    dict(tipo="sticker", t0=w("vetro") - 0.05, t1=MID6 - 0.1, icona="check", testo="Vetro temprato", y=0.14, **STICK),
    dict(tipo="flash", t0=CTA, dur=0.2),
    dict(tipo="chiusura", t0=CTA + 0.1, t1=T, logo="../../brand/enersun/logo/logo-bianco.png", bottone="Scopri di più",
         accento=ARANCIO, font=PB, cursore=round(w("Scopri", prima=0) - CTA, 2)),
]
# parole già scritte sugli sticker: lì niente sottotitoli; dalla CTA c'è il cartello
ESCLUDI = [[w("Coppo") - 0.05, w("porti") - 0.05], [CTA, T]]

STILI = {
    "sub": dict(font=PX, size=56, colore=BIANCO + [255], colore_attiva=ARANCIO + [255],
                contorno=[6, SCURO + [255]], y=0.80, y_45=0.86, maxw=0.82, interlinea=1.1),
    "grafica": dict(font=PX, size=80, colore=BIANCO + [255], chiave=ARANCIO + [255]),
}
GRADE = "eq=contrast=1.03:saturation=1.05"

SFX = [("whoosh", ALL - 0.1, -22, {}), ("whoosh", NEI - 0.1, -22, {}), ("punch", w("pannelli"), -20, {}),
       ("plop", DA, -16, {}), ("whoosh", CON - 0.15, -20, {}), ("ding", w("Coppo") + 0.1, -24, {}),
       ("whoosh", COSI - 0.15, -22, {}), ("pop", CTA, -18, {}), ("click", w("Scopri", prima=0), -14, {})]


def mixa(out, musica_lufs=-21.0, duck_db=7.0):
    n = int(T * SR)
    voce = a_lunghezza(leggi(VOCE), n)
    voce *= 10 ** ((-16.0 - lufs(voce)) / 20)
    mus = a_lunghezza(leggi(MUSICA), n)
    mus *= 10 ** ((musica_lufs - lufs(mus)) / 20)
    hop = SR // 100
    env = np.sqrt(np.add.reduceat(voce.mean(1) ** 2, np.arange(0, n, hop)) / hop + 1e-12)
    target = np.where(20 * np.log10(env) > -40, 10 ** (-duck_db / 20), 1.0)
    g, cur = np.empty_like(target), 1.0
    a_att, a_rel = 1 - np.exp(-0.01 / 0.06), 1 - np.exp(-0.01 / 0.5)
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
              opzioni=dict(sale=20, scala0=0.9, fade_in=0.2, max_parole=6, max_car=30, min_parole=3, max_unione=1.7, elementi=ELEMENTI))
    cfg = dict(uscita=f"video/{NOME}", grade=GRADE, tagli=out, stili={}, testi=[], cartello=None, livello=lv,
               sovrapposizioni=[], audio=dict(mix="lavoro/mix.wav"))
    json.dump(cfg, open(os.path.join(D, "montaggio.json"), "w"), ensure_ascii=False, indent=1)
    mixa(os.path.join(D, "lavoro/mix.wav"))
    print(f"\n{NOME}: {T} s · sottotitoli:")
    for fr in frasi(PAROLE, escludi=[tuple(e) for e in ESCLUDI], max_parole=6, max_car=30, min_parole=3, max_unione=1.7):
        print(f"  {fr[0][1]:6.2f}  {' '.join(x for x, _, _ in fr)}")


if __name__ == "__main__":
    costruisci()
