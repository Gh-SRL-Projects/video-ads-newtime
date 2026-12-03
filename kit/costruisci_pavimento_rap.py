#!/usr/bin/env python3
"""Ad del pavimento sulla canzone rap-rock «La luce che calpesti» (versione R). v2 «boomer», 2026-11-19.

v2: l'utente ha chiesto un montaggio «da boomer»: esplosioni e animazioni del testo antiquate, alla Windows Movie
Maker. La v1 (stile «cinema») è in `ads/2026-11-pavimento-rap-luce/video/v1/` con il suo costruttore.
Canzone e tempi sono gli stessi della v1; cambiano grafiche, transizioni, effetti sonori e (su richiesta
dell'utente) il repertorio della strofa: clip nuove `STK2_*`, nessuna in comune con l'ad della canzone J.

Canzone: una strofa rappata e il ritornello, tutto cantato per 60 s.
- File generato su Higgsfield con elevenlabs_music_v2_5: `materiali/musica/canzoni-pavimento/rap-rock_sette_R.mp3`.
- Tagliata a 3,95 s (al posto di 4,2 s di pianoforte) e rallentata del 6,6% (`atempo=0.93467`, 98,16 BPM):
  `rap-rock_sette_R_60s.wav`.
- Tempi delle parole: `parole_R60_voce.csv` (Demucs + Whisper DTW + attacchi della voce).

Stile «boomer»:
- scritte WordArt (sfumature arcobaleno, oro e argento, estrusione 3D, ombra, stelline) che entrano volando, girando,
  zoomando o rimbalzando, poi dondolano;
- transizioni da Movie Maker (cerchio, orologio, pixel, tendine, rombi…) su quasi tutti i tagli;
- esplosioni da fumetto («BOOM!», «CRASH!») e anelli di energia, fuochi d'artificio;
- chiusura con il logo che sbatte e la raggiera.
- Niente fuoco realistico sopra il prodotto (richiama il rischio incendio).
- Eccezione alla regola 19 (comparsa lenta) solo per questa ad, perché l'utente ha chiesto lo stile Movie Maker.

Riprese:
- pavimenti normali: repertorio Freepik/Magnific (`materiali/stock-pavimento/`, licenze in CREDITI.md);
- prodotto: SOLO riprese del cliente (`materiali/pavimento/`);
- nessuna persona.

Dati (`prodotti/enersun-pavimento/dati-prodotto.md`):
- vetro temprato 1 cm;
- grandine fino a 7 cm (indicazione dell'utente del 19/11);
- carrabile;
- posa senza toccare il tetto;
- terrazzi, giardini e cortili.

Tagli e grafiche sono agganciati all'inizio delle parole (indice nel CSV).

Uso: python3 costruisci_pavimento_rap.py → ads/2026-11-pavimento-rap-luce/montaggio.json + lavoro/mix.wav
"""
import csv, json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from costruisci_sergio2 import b, F, M, ORANGE, R
from costruisci_ignorante1 import leggi, lufs, a_lunghezza, SFX_DIR, STILI, SR, ESPLOSIONE
from livello_testi import allinea, frasi

NOME = "2026-11-pavimento-rap-luce"
T = 60.0
P = M + "pavimento/"
S = M + "stock-pavimento/"
CANZONE = "materiali/musica/canzoni-pavimento/rap-rock_sette_R_60s.wav"
CSV_PAROLE = "materiali/musica/canzoni-pavimento/parole_R60_voce.csv"
TESTO = ("Ogni giorno il sole picchia sul terrazzo, sul cortile, sul giardino, su ogni sasso. "
         "Ci passi, ci giochi, ci stendi i panni, e quella luce si perde da anni. "
         "Tutta quell'energia che cade per terra: la guardi, la pesti, nessuno l'afferra. "
         "Ora ci sono celle fotovoltaiche sotto il vetro, vetro temprato, spesso un centimetro. "
         "Grandine fino a 7 centimetri? Questo pavimento non fa un passo indietro. "
         "Ci passi con l'auto, regge da veterano, si posa come un pavimento: sul tetto non metti mano. "
         "Il tuo pavimento prende il sole per te! Pavimento fotovoltaico Enersun: "
         "la luce che calpesti diventa energia! Terrazzo, giardino, cortile? "
         "Clicca su «Scopri di più»: la consulenza è gratuita. La luce che calpesti diventa energia! Diventa energia!")

PW = [(r["text"].strip(), int(r["start"]) / 1000)
      for r in csv.DictReader(open(os.path.join(R, CSV_PAROLE))) if r["text"].strip()]


def w(i, prima=0.04):
    """Inizio della parola i del CSV, meno un piccolo anticipo: lo stacco arriva appena prima della parola."""
    return round(PW[i][1] - prima, 3)


def tr(tipo, dur):
    return dict(transizione=dict(tipo=tipo, dur=dur))


# --- colore: freddo sui pavimenti normali, naturale col prodotto, caldo e saturo nel ritornello
FREDDO = "eq=contrast=1.08:saturation=0.70:brightness=-0.02,colorbalance=rs=-0.04:bs=0.07:rm=-0.02:bm=0.04"
SPEGNI = ("eq=contrast=1.08:saturation='0.70-0.12*t':brightness='-0.02-0.09*t':eval=frame,"
          "colorbalance=rs=-0.04:bs=0.07:rm=-0.02:bm=0.04")                 # «la luce si perde»: si spegne in 2,3 s
NEUTRO = "eq=contrast=1.08:saturation=1.08,colorbalance=bs=0.02"
CALDO = ("eq=contrast=1.08:saturation=1.25:brightness=0.01,"
         "colorbalance=rs=0.05:gs=0.01:bs=-0.04:rm=0.06:gm=0.02:bm=-0.05")

# indici delle parole nel CSV (0 «Ogni» … 119 «energia!»)
TERRAZZO, CORTILE, GIARDINO, OGNI2, CI1, CI3, E_QUELLA, TUTTA, LA1, ORA = 6, 8, 10, 12, 14, 18, 22, 29, 35, 41
VETRO2, GRANDINE, SETTE, QUESTO, NON1, CI4, SI_POSA, SUL_TETTO = 49, 54, 57, 59, 61, 66, 73, 78
IL_TUO, PRENDE, PAVIMENTO_FV, LA_LUCE, DIVENTA, ENERGIA = 83, 86, 91, 94, 98, 99
TERRAZZO2, GIARDINO2, CORTILE2, CLICCA, SCOPRI, CONSULENZA, LA_LUCE2, DIVENTA3 = 100, 101, 102, 103, 105, 109, 112, 118

TURN, RITORNELLO, CTA, FINALE = w(ORA), w(IL_TUO), w(CLICCA), w(LA_LUCE2)
GRANDINE_CADE = w(GRANDINE) + 0.50     # in GRA_dettaglio4 la grandine colpisce la piastrella a +0,5 s
VASO = w(QUESTO) + 0.70                # in RES_dettaglio il vaso tocca la piastrella a 0,7 s

TAGLI = [
    # --- strofa: i pavimenti di tutti i giorni. Repertorio nuovo (seconda serie Freepik, `STK2_*`, crediti in
    #     CREDITI.md) e riprese del cliente SENZA prodotto; nessuna clip in comune con l'ad della canzone J
    b(0.0, w(TERRAZZO), S + "STK2_sole-nuvole_3417207_916.mp4", 0.5, zoom=0.08,
      grade="eq=contrast=1.10:saturation=1.20"),                                           # «Ogni giorno il sole picchia»
    b(w(TERRAZZO), w(CORTILE), P + "TER_Melandri_9x16.mp4", 9.0, grade=FREDDO,
      **tr("circleopen", 0.25)),                                                            # «…sul terrazzo»: terrazzo «prima»
    b(w(CORTILE), w(GIARDINO), P + "GIA_Forli_9x16.mp4", 28.0, grade=FREDDO,
      **tr("wipeleft", 0.2)),                                                               # «sul cortile»: vialetto senza prodotto
    b(w(GIARDINO), w(OGNI2), S + "STK2_margherite_50687.mp4", 1.0, grade=FREDDO,
      **tr("radial", 0.25)),                                                                # «sul giardino»: margherite
    b(w(OGNI2), w(CI1), S + "STK2_sassi_5063.mp4", 5.0, grade=FREDDO,
      **tr("slideup", 0.2)),                                                                # «su ogni sasso»
    b(w(CI1), w(CI3), S + "STK2_bocce_477034.mp4", 0.3, punch=1.18, grade=FREDDO,
      **tr("pixelize", 0.3)),                                                               # «Ci passi, ci giochi»: bocce
    b(w(CI3), w(E_QUELLA), S + "STK2_panni_476841.mp4", 2.0, grade=FREDDO,
      **tr("diagtl", 0.3)),                                                                 # «ci stendi i panni»
    b(w(E_QUELLA), w(TUTTA), S + "STK2_tramonto_4857.mp4", 1.0, speed=4.0, grade=FREDDO,
      **tr("dissolve", 0.4)),                                                               # «e quella luce si perde»: tramonto veloce
    b(w(TUTTA), w(LA1), S + "STK2_raggi-polvere_5958.mp4", 1.0, zoom=0.05, grade=FREDDO,
      **tr("circlecrop", 0.4)),                                                             # «…energia che cade per terra»: raggi
    b(w(LA1), TURN, P + "TER_Melandri_9x16.mp4", 18.0, zoom=0.04, grade=FREDDO,
      **tr("rectcrop", 0.35)),                                                              # «nessuno l'afferra»: terrazzo vuoto al sole
    # --- «Ora ci sono celle fotovoltaiche…»: KABOOM, entra il prodotto (solo riprese del cliente da qui)
    b(TURN, w(VETRO2), P + "REN_piastrella_esploso.mp4", 3.0, grade=NEUTRO, **tr("fadewhite", 0.3)),
    b(w(VETRO2), w(GRANDINE), P + "GIA_Luccarini_9x16.mp4", 2.0, zoom=0.05, grade=NEUTRO,
      **tr("squeezeh", 0.3)),                                                               # «vetro temprato…»: macro
    b(w(GRANDINE), w(QUESTO), P + "GRA_dettaglio4.mp4", 0.0, grade=NEUTRO, scossa=0.5,
      **tr("hlslice", 0.3)),                                                                # «Grandine fino a 7 cm?»
    b(w(QUESTO), w(CI4), P + "RES_dettaglio.mp4", 0.0, scossa=0.70, grade=NEUTRO,
      **tr("zoomin", 0.25)),                                                                # il vaso si frantuma: CRASH!
    b(w(CI4), w(SI_POSA), P + "CAL_2.mp4", 0.3, telefono=3, grade=NEUTRO,
      **tr("slideleft", 0.3)),                                                              # «Ci passi con l'auto»
    b(w(SI_POSA), w(SUL_TETTO), P + "TER_Melandri_9x16.mp4", 27.1, grade=NEUTRO,
      **tr("vertopen", 0.3)),                                                               # «si posa come un pavimento»
    b(w(SUL_TETTO), RITORNELLO, P + "GIA_Luccarini_9x16.mp4", 80.5, grade=NEUTRO,
      **tr("radial", 0.3)),                                                                 # «sul tetto non metti mano»: drone
    # --- ritornello: colore caldo e saturo
    b(RITORNELLO, w(PRENDE), P + "TER_Gallesi_9x16.mp4", 13.0, zoom=0.05, grade=CALDO,
      **tr("fadewhite", 0.25)),                                                             # «Il tuo pavimento»: BOOM!
    b(w(PRENDE), w(PAVIMENTO_FV), P + "TER_Gallesi_9x16.mp4", 1.5, zoom=0.04, grade=CALDO,
      **tr("circleopen", 0.35)),                                                            # «prende il sole per te»
    b(w(PAVIMENTO_FV), w(LA_LUCE), P + "TER_Carpani.mp4", 95.0, zoom=0.04, grade=CALDO,
      **tr("pixelize", 0.35)),                                                              # WordArt «PAVIMENTO FOTOVOLTAICO ENERSUN»
    b(w(LA_LUCE), w(ENERGIA), P + "GIA_Forli_9x16.mp4", 30.0, grade=CALDO,
      **tr("diagbr", 0.35)),                                                                # «la luce che calpesti diventa…»
    b(w(ENERGIA), w(TERRAZZO2), P + "GIA_Luccarini_9x16.mp4", 20.5, grade=CALDO,
      **tr("wiperight", 0.3)),                                                              # «…energia»: la casa
    b(w(TERRAZZO2), w(GIARDINO2), P + "TER_Corazza.mp4", 65.9, grade=CALDO,
      **tr("slideright", 0.25)),                                                            # «Terrazzo»
    b(w(GIARDINO2), w(CORTILE2), P + "GIA_Forli_9x16.mp4", 21.9, grade=CALDO,
      **tr("slidedown", 0.25)),                                                             # «giardino»
    b(w(CORTILE2), CTA, P + "VIA_ZolaPredosa_drone_9x16.mp4", 0.3, punch=1.2, grade=CALDO,
      **tr("circlecrop", 0.25)),                                                            # «cortile» (in basso c'è una bici)
    b(CTA, FINALE, P + "TER_Melandri_9x16.mp4", 83.5, zoom=0.04, grade=CALDO,
      **tr("radial", 0.35)),                                                                # «Clicca su Scopri di più…»
    b(FINALE, T, P + "TER_Gallesi_9x16.mp4", 20.0, zoom=0.05, grade=CALDO,
      **tr("fadewhite", 0.3)),                                                              # finale: fuochi d'artificio
]

# --- grafiche «boomer»
ARCHIVO, COMIC, BANGERS = F + "ArchivoBlack-Regular.ttf", F + "ComicNeue-Bold.ttf", F + "Bangers-Regular.ttf"
GIALLO = [255, 214, 0]


def wa(t0, t1, testo, **kw):
    return dict(tipo="wordart", t0=t0, t1=t1, testo=testo, **kw)


def boom(t0, t1, testo, **kw):
    return dict(tipo="boom", t0=t0, t1=t1, testo=testo, font=BANGERS, **kw)


ELEMENTI = [
    # KABOOM all'ingresso del prodotto (in alto, lontano dal render della piastrella)
    dict(tipo="flash", t0=TURN, dur=0.35),
    boom(TURN + 0.02, TURN + 1.6, "KABOOM!", y=0.20, r=280, size=170, in_45=dict(y=0.26, r=200, size=125)),
    # dato 1: «VETRO TEMPRATO» vola da sinistra, «1 CM!» entra girando
    wa(w(VETRO2) + 0.05, w(GRANDINE) - 0.12, "VETRO TEMPRATO", font=ARCHIVO, size=100, y=0.20, riempimento="argento",
       entrata="vola_sx", dur_in=0.5, in_45=dict(y=0.26)),
    wa(w(VETRO2) + 0.45, w(GRANDINE) - 0.12, "1 CM!", font=ARCHIVO, size=250, y=0.31, riempimento="fuoco",
       entrata="gira", dur_in=0.8, stelline=True, in_45=dict(y=0.36)),
    # dato 2: «GRANDINE FINO A» vola da destra, «7 CM!» cade e rimbalza su «sette»
    wa(w(GRANDINE) + 0.05, w(QUESTO) - 0.12, "GRANDINE FINO A", font=ARCHIVO, size=100, y=0.20, riempimento="argento",
       entrata="vola_dx", dur_in=0.5, in_45=dict(y=0.26)),
    wa(w(SETTE) - 0.10, w(QUESTO) - 0.12, "7 CM!", font=ARCHIVO, size=250, y=0.31, riempimento="oro",
       entrata="rimbalzo", dur_in=0.9, stelline=True, in_45=dict(y=0.36)),
    # il vaso si frantuma: CRASH! (in alto, il vaso è al centro)
    dict(tipo="flash", t0=VASO, dur=0.15),
    boom(VASO, VASO + 1.2, "CRASH!", y=0.17, r=230, size=140, in_45=dict(y=0.25, r=180, size=110)),
    # ritornello: BOOM! e fuochi d'artificio
    dict(tipo="flash", t0=RITORNELLO, dur=0.3),
    boom(RITORNELLO + 0.02, RITORNELLO + 1.5, "BOOM!", y=0.20, r=290, size=180, in_45=dict(y=0.26, r=210, size=130)),
    dict(tipo="fuochi", t0=RITORNELLO + 0.3, t1=RITORNELLO + 3.6,
         scoppi=[[RITORNELLO + 0.3, 0.22, 0.13], [RITORNELLO + 0.9, 0.78, 0.10], [RITORNELLO + 1.6, 0.50, 0.08]]),
    # titolo WordArt arcobaleno a onda
    wa(w(PAVIMENTO_FV) + 0.05, w(LA_LUCE) - 0.12, "PAVIMENTO\nFOTOVOLTAICO\nENERSUN", font=ARCHIVO, size=120, y=0.29,
       riempimento="arcobaleno", forma="onda", entrata="zoom", dur_in=0.6, stelline=True, n_stelline=12,
       in_45=dict(y=0.33)),
    # «diventa energia»: fuochi d'artificio sopra il pavimento
    dict(tipo="fuochi", t0=w(DIVENTA), t1=w(DIVENTA) + 3.3,
         scoppi=[[w(DIVENTA), 0.30, 0.14], [w(DIVENTA) + 0.7, 0.72, 0.11], [w(ENERGIA) + 0.1, 0.50, 0.09]]),
    # terrazzo, giardino, cortile: una parola WordArt per stacco (al posto dei sottotitoli)
    wa(w(TERRAZZO2), w(GIARDINO2) - 0.05, "TERRAZZO!", font=ARCHIVO, size=150, y=0.25, riempimento="oro",
       entrata="vola_sx", dur_in=0.35, in_45=dict(y=0.30)),
    wa(w(GIARDINO2), w(CORTILE2) - 0.05, "GIARDINO!", font=ARCHIVO, size=150, y=0.25, riempimento="verde",
       entrata="vola_dx", dur_in=0.35, in_45=dict(y=0.30)),
    wa(w(CORTILE2), CTA - 0.05, "CORTILE!", font=ARCHIVO, size=150, y=0.25, riempimento="blu",
       entrata="rimbalzo", dur_in=0.6, in_45=dict(y=0.30)),
    # chiusura: il logo sbatte con la raggiera; il cursore clicca «Scopri di più» su «Scopri»
    dict(tipo="flash", t0=CTA, dur=0.25),
    dict(tipo="chiusura", t0=CTA, t1=T, logo="../../brand/enersun/logo/logo-bianco.png", bottone="Scopri di più",
         sotto="Consulenza gratuita", accento=ORANGE, font=F + "Poppins-Bold.ttf", slam=True, raggi=True,
         r=470, colore_raggi=GIALLO, alpha_raggi=0.4,
         cursore=round(w(SCOPRI) + 0.04 - CTA, 2), t_sotto=round(w(CONSULENZA) + 0.04 - CTA, 2), size_sotto=46),
    # finale: il claim in WordArt dorato ad arco e fuochi d'artificio
    wa(FINALE + 0.05, T, "LA LUCE CHE CALPESTI\nDIVENTA ENERGIA!", font=COMIC, size=110, y=0.25, riempimento="oro",
       forma="arco", entrata="vola_sx", dur_in=0.7, stelline=True, n_stelline=12, in_45=dict(y=0.29)),
    dict(tipo="fuochi", t0=FINALE + 0.4, t1=T,
         scoppi=[[FINALE + 0.4, 0.20, 0.08], [FINALE + 1.1, 0.80, 0.07], [FINALE + 2.0, 0.35, 0.06],
                 [w(DIVENTA3), 0.70, 0.07], [w(DIVENTA3) + 0.5, 0.25, 0.09]]),
]

# esplosioni «anello di energia» (Pixabay, licenza Pixabay) fuse in «screen» sopra il quadro
FX = [
    dict(src=ESPLOSIONE, **{"in": 0.0}, dur=1.6, t0=TURN, modo="screen", opacita=0.9, speed=1.3,
         larghezza=1500, larghezza_45=1150, cx=540, cy=420, cy_45=480),
    dict(src=ESPLOSIONE, **{"in": 0.0}, dur=1.6, t0=RITORNELLO, modo="screen", opacita=0.9, speed=1.3,
         larghezza=1600, larghezza_45=1200, cx=540, cy=420, cy_45=480),
    dict(src=ESPLOSIONE, **{"in": 0.0}, dur=0.8, t0=CTA, modo="screen", opacita=0.55, speed=1.5,
         larghezza=2200, cx=540, cy=1344, cy_45=1091),
]

# sottotitoli nascosti dove la stessa cosa è già scritta a schermo
ESCLUDI = [[w(VETRO2), w(QUESTO)], [w(PAVIMENTO_FV), w(LA_LUCE)], [w(TERRAZZO2), T]]

# sottotitoli «da DVD anni 2000»: Comic Neue, bianco con bordo nero, parola cantata in giallo
STILI_BOOMER = dict(STILI, sub=dict(STILI["sub"], font=COMIC, size=64))

SFX = [   # pochi e sotto la voce; colpi tagliati con sfumatura (le code lunghe coprono le parole)
    ("impact/kenney-sci-lowfrequency-explosion-001.ogg", TURN, -12, {"taglia": 1.0}),            # KABOOM
    ("whoosh/fs-683101-quick-woosh.ogg", w(VETRO2) + 0.05, -16, {}),                            # «VETRO TEMPRATO» vola
    ("ding/fs-571513-soft-notifications-bell-ding-d.ogg", w(VETRO2) + 1.2, -18, {}),           # stelline
    ("whoosh/fs-683101-quick-woosh.ogg", w(GRANDINE) + 0.05, -16, {}),                          # «GRANDINE FINO A» vola
    ("pop/fs-447910-plop.ogg", w(SETTE) + 0.25, -14, {}),                                       # «7 CM!» atterra
    ("impact/kenney-impact-impactpunch-heavy-000.ogg", VASO, -13, {}),                          # CRASH
    ("impact/fs-347561-micheal-bay-hit.ogg", RITORNELLO, -11, {"taglia": 1.0}),                 # BOOM del ritornello
    ("whoosh/fs-264777-swoosh.ogg", w(PAVIMENTO_FV), -16, {}),                                  # titolo WordArt
    ("ding/fs-571513-soft-notifications-bell-ding-d.ogg", w(PAVIMENTO_FV) + 0.6, -18, {}),
    ("whoosh/fs-683101-quick-woosh.ogg", w(TERRAZZO2), -17, {}),
    ("whoosh/fs-683101-quick-woosh.ogg", w(GIARDINO2), -17, {}),
    ("pop/fs-447910-plop.ogg", w(CORTILE2) + 0.35, -16, {}),
    ("impact/fs-222517-dramatic-hit.ogg", CTA, -12, {"taglia": 1.0}),                           # il logo sbatte
    ("click/kenney-interface-click-001.ogg", w(SCOPRI) + 0.04, -10, {}),                        # clic del cursore
    ("ding/kenney-interface-confirmation-002.ogg", w(CONSULENZA) + 0.04, -16, {}),
    ("whoosh/fs-683101-quick-woosh.ogg", FINALE + 0.05, -16, {}),                               # claim finale
]


def mixa(out):
    n = int(T * SR)
    canzone = a_lunghezza(leggi(os.path.join(R, CANZONE)), n)
    f0 = int((T - 0.4) * SR)
    canzone[f0:] *= np.linspace(1, 0, n - f0)[:, None]
    eff = np.zeros((n, 2), np.float32)
    for fn, t, db, op in SFX:
        x = leggi(SFX_DIR + fn)
        if op.get("taglia"):
            x = x[:int(op["taglia"] * SR)].copy()
            k = min(len(x), int(0.35 * SR))
            x[-k:] *= np.linspace(1, 0, k)[:, None]
        s = int(t * SR)
        x = x[: n - s] * 10 ** (db / 20)
        eff[s:s + len(x)] += x
    mix = canzone + eff
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_f32le", out], input=mix.astype(np.float32).tobytes(), check=True)
    print(f"mix: canzone {lufs(canzone):.1f} LUFS, effetti {lufs(eff):.1f}, totale {lufs(mix):.1f}, "
          f"picco {20 * np.log10(np.abs(mix).max()):.1f} dBFS")


def costruisci():
    t, out = 0.0, []
    for c in TAGLI:
        assert abs(c["t0"] - t) < 0.005, ("buco o sovrapposizione a", t, c)
        c = dict(c); t0, t1 = c.pop("t0"), c.pop("t1"); c["dur"] = round(t1 - t0, 3); out.append(c); t = t1
        tr_ = (c.get("transizione") or {}).get("tipo", "")
        print(f"  {t0:6.2f}-{t1:6.2f} ({t1 - t0:4.2f} s)  {os.path.basename(c['src'])} da {c['in']}  {tr_}")
    assert abs(T - t) < 0.01
    parole = allinea(TESTO, PW)
    # nel cantato le note sono lunghe: ogni parola dura fino all'inizio della successiva (massimo 1,6 s), così
    # le parole del ritornello restano unite in frase invece di essere scartate come frasi da una parola
    parole = [(x, a, max(e, min(parole[i + 1][1] - 0.02 if i + 1 < len(parole) else 59.3, a + 1.6)))
              for i, (x, a, e) in enumerate(parole)]
    lv = dict(parole=[[x, round(a, 3), round(e, 3)] for x, a, e in parole], grafiche=[], stili=STILI_BOOMER,
              escludi=ESCLUDI,
              opzioni=dict(sale=30, scala0=0.85, fade_in=0.25, max_parole=6, max_car=33, elementi=ELEMENTI))
    cfg = dict(uscita=f"video/{NOME}", grade=NEUTRO, tagli=out, stili={}, testi=[], cartello=None, livello=lv,
               fx=FX, sovrapposizioni=[], audio=dict(mix="lavoro/mix.wav"))
    d = os.path.join(R, "ads", NOME)
    json.dump(cfg, open(os.path.join(d, "montaggio.json"), "w"), ensure_ascii=False, indent=1)
    mixa(os.path.join(d, "lavoro/mix.wav"))
    print(f"\n{NOME}: {T} s · sottotitoli:")
    for fr in frasi(parole, escludi=[tuple(e) for e in ESCLUDI], max_parole=6, max_car=33):
        print(f"  {fr[0][1]:6.2f}  {' '.join(x for x, _, _ in fr)}")


if __name__ == "__main__":
    costruisci()
