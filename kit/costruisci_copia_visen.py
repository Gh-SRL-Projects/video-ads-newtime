#!/usr/bin/env python3
"""Copia della ad VISEN (secondi 0-26) con lo script 1 del cliente, dicembre 2026. Video 6 del piano.

Struttura del riferimento a 4 blocchi lenti (coppo su fondo scuro → diventa trasparente e accende la cella → strati
separati che si ricompongono → mani che lo posano sul tetto), più la chiusura Enersun. Niente del video VISEN nel
montaggio. Prodotto solo da scene 3D generate dal render del brand e riprese vere del cliente (mani del cliente nella posa).
Voce narrante nuova «Julian» (Higgsfield text2speech_v2/ElevenLabs, prova A). Musica Mixkit #267 portata a circa
115 BPM come il riferimento. Sottotitoli piccoli e sobri come il riferimento, parola detta in arancio Enersun.

Uso: python3 costruisci_copia_visen.py → ads/2026-12-coppo-copia-visen/montaggio.json + lavoro/mix.wav
"""
import json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from costruisci_sergio2 import b, F, M, R, POSA1, POSA3
from costruisci_ignorante1 import leggi, lufs, a_lunghezza, SR
from livello_testi import allinea, frasi
from allinea_labiale import parole as trascrivi

NOME = "2026-12-coppo-copia-visen"
T = 41.6
D = os.path.join(R, "ads", NOME)
VOCE = os.path.join(D, "lavoro/voce/voce.wav")
TESTO = open(os.path.join(D, "lavoro/voce/testo.txt")).read()
NU = M + "sergio/nuovi/clip/"
T1, T1R, T2, T3, R2, R3, E1, E2 = (NU + f"{x}.mp4" for x in ("T1", "T1r", "T2", "T3", "R2", "R3", "E1", "E2"))
SFX_DIR = os.path.join(R, "materiali/sfx-extra/sintetici")
MUSICA = os.path.join(R, "materiali/musica/mixkit/mk_267.mp3")
TEMPO = 115.0 / 109.8                      # mk_267 (109,8 BPM) → 115 BPM come il riferimento
ARANCIO, BIANCO = [247, 92, 3], [255, 255, 255]
POPPINS = F + "Poppins-SemiBold.ttf"

PW = [(w, a) for w, a, _ in trascrivi(VOCE)]
PAROLE = allinea(TESTO, PW)


def w(k, n=1, dopo=0.0, prima=0.12):
    """Inizio della n-esima parola del testo uguale a k (senza punteggiatura) dopo «dopo», con un piccolo anticipo."""
    tr = [a for x, a, _ in PAROLE if x.strip("«»!?,.:") == k and a >= dopo]
    return round(tr[n - 1] - prima, 3)


def tr(tipo, dur):
    return dict(transizione=dict(tipo=tipo, dur=dur))


A, DA, MA, CAP, COSI, MA2, E_, VUOI, CTA = (w("Adesso"), w("Da"), w("ma"), w("capace"), w("Così"), w("ma", dopo=23),
                                           w("E", dopo=25), w("Vuoi"), w("Clicca"))

TAGLI = [
    b(0.00, A, T1, 0.0),                                                      # 1 il coppo avanza dal buio
    b(A, MA, T3, 0.0, speed=0.82, **tr("fadeblack", 0.35)),                   # 2 la luce lo rende trasparente
    b(MA, CAP, T2, 0.3, **tr("dissolve", 0.4)),                               # 3a strati separati
    b(CAP, COSI, R2, 1.0, **tr("dissolve", 0.4)),                             # 3a luce → energia per la casa
    b(COSI, MA2, R3, 0.0, speed=0.98, **tr("dissolve", 0.4)),                 # 3b si ricompone tra i coppi
    b(MA2, E_, E1, 2.6, **tr("dissolve", 0.4)),                               # 3b le luci della casa
    b(E_, w("si"), POSA3, 0.0, zoom=0.03, **tr("fadeblack", 0.35)),           # 4 mani del cliente che posano
    b(w("si"), VUOI, POSA1, 2.0, zoom=0.03, **tr("dissolve", 0.3)),           # 4 posa sui coppi
    b(VUOI, CTA, E2, 0.0, **tr("dissolve", 0.4)),                             # 5 il tuo tetto al tramonto
    b(CTA, T, T1R, 0.0, speed=0.9, **tr("fadeblack", 0.3)),                   # 5 chiusura
]

ETI = dict(fondo=[12, 14, 18, 200], colore=BIANCO, y=0.16)
ELEMENTI = [
    dict(tipo="tag", t0=0.4, t1=A - 0.3, testo="CENTRO STORICO", **ETI),
    dict(tipo="tag", t0=w("Coppo") - 0.1, t1=DA - 0.1, testo="COPPO FOTOVOLTAICO ENERSUN", **ETI),
    dict(tipo="tag", t0=w("vetro") - 0.05, t1=CAP - 0.3, testo="VETRO TEMPRATO", **ETI),
    dict(tipo="sticker", t0=w("senza") - 0.05, t1=MA2 - 0.1, icona="check", testo="Niente pannelli a vista", y=0.16,
         fondo=BIANCO + [255], colore=[20, 24, 32, 255], accento=ARANCIO + [255], font=F + "Poppins-Bold.ttf", size=50),
    dict(tipo="chiusura", t0=CTA + 0.1, t1=T, logo="../../brand/enersun/logo/logo-bianco.png", bottone="Scopri di più",
         accento=ARANCIO, font=F + "Poppins-Bold.ttf", cursore=round(w("Scopri", prima=0) - CTA, 2)),
]
# «senza pannelli solari a vista» è già nell'etichetta: lì niente sottotitoli; dalla CTA in poi c'è il cartello
ESCLUDI = [[w("senza") - 0.05, MA2 - 0.05], [CTA, T]]

STILI = {
    "sub": dict(font=POPPINS, size=46, colore=BIANCO + [255], colore_attiva=ARANCIO + [255],
                contorno=[3, [0, 0, 0, 200]], y=0.80, y_45=0.86, maxw=0.80, interlinea=1.15),
    "grafica": dict(font=POPPINS, size=60, colore=BIANCO + [255], chiave=ARANCIO + [255]),
}
GRADE = "eq=contrast=1.04:saturation=1.02"

SFX = [("whoosh", MA, -24, {}), ("whoosh", E_, -24, {}), ("click", w("Scopri", prima=0), -14, {})]


def mixa(out, musica_lufs=-22.0, duck_db=6.0):
    n = int(T * SR)
    voce = a_lunghezza(leggi(VOCE), n)
    voce *= 10 ** ((-16.0 - lufs(voce)) / 20)
    mus = a_lunghezza(leggi(MUSICA, 0.0, None, f"atempo={TEMPO:.5f}"), n)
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
        s = int(t * SR)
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
              opzioni=dict(sale=12, scala0=0.97, fade_in=0.2, max_parole=5, max_car=30, min_parole=2, elementi=ELEMENTI))
    cfg = dict(uscita=f"video/{NOME}", grade=GRADE, tagli=out, stili={}, testi=[], cartello=None, livello=lv,
               sovrapposizioni=[], audio=dict(mix="lavoro/mix.wav"))
    json.dump(cfg, open(os.path.join(D, "montaggio.json"), "w"), ensure_ascii=False, indent=1)
    mixa(os.path.join(D, "lavoro/mix.wav"))
    print(f"\n{NOME}: {T} s · sottotitoli:")
    for fr in frasi(PAROLE, escludi=[tuple(e) for e in ESCLUDI], max_parole=5, max_car=30, min_parole=2):
        print(f"  {fr[0][1]:6.2f}  {' '.join(x for x, _, _ in fr)}")


if __name__ == "__main__":
    costruisci()
