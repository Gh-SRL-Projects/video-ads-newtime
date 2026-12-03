#!/usr/bin/env python3
"""Ad «ignorante» del pavimento sulla canzone «Calpesta il sole» v2 (versione J). v2 del 2026-11-18.

v2 = rimontaggio dopo la nota dell'utente «quello che viene detto nella canzone non corrisponde a quello che si vede»:
ogni riga cantata ha la sua immagine. La v1 è in `ads/2026-11-pavimento-canzone-ignorante/video/v1/`.

Audio: la canzone J intera (60 s, 128 BPM) + effetti sonori CC0, niente voce fuori campo.
Riprese:
- prima strofa (pavimenti NORMALI dove la luce va persa): clip di repertorio Freepik/Magnific, `materiali/stock-pavimento/`
  (licenze in CREDITI.md). Mai il prodotto da repertorio;
- il prodotto: SOLO riprese del cliente, `materiali/pavimento/`. Nessuna persona (richiesta dell'utente).
Grafiche: elementi Pillow (kit/elementi_grafici.py) + schema animato Sole → Pavimento → Casa fatto col kit motion di
un kit di animazione HTML esterno (`motion/flusso-energia.html` → MOV con alpha, sovrapposto dal montatore).
Sottotitoli: il testo cantato, nascosti dove la stessa parola è già a schermo. Tempi da `parole_J_voce.csv` (v2.1):
voce isolata con Demucs, Whisper con DTW, inizio di ogni parola agganciato all'attacco sullo spettro. I tempi vecchi
(`parole_J.csv`, Whisper sul mix) sbagliavano fino a 3,3 s: tagli e grafiche della v2 erano montati su quelli.
Dati a schermo solo da `prodotti/enersun-pavimento/dati-prodotto.md`: vetro temprato 1 cm, celle fotovoltaiche integrate, calpestabile e carrabile,
grandine fino a 7 cm (indicazione dell'utente del 19/11, prima 10 cm), terrazzi/giardini/cortili, posa come un pavimento senza toccare il tetto.

Uso: python3 costruisci_pavimento_canzone.py → ads/2026-11-pavimento-canzone-ignorante/montaggio.json + lavoro/mix.wav
"""
import csv, json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from costruisci_sergio2 import b, F, M, NAVY, ORANGE, R
from costruisci_ignorante1 import leggi, lufs, a_lunghezza, SFX_DIR, POP, ANTON, STILI, GIALLO, ESPLOSIONE, LINEE, SR
from livello_testi import allinea, frasi

NOME = "2026-11-pavimento-canzone-ignorante"
T = 60.0
P = M + "pavimento/"          # riprese del cliente (prodotto)
S = M + "stock-pavimento/"    # repertorio: solo pavimenti normali, senza prodotto
CANZONE = "materiali/musica/canzoni-pavimento/ad-cantata_v2-prodotto_J.mp3"
TESTO = ("Hai un terrazzo pieno di sole, un giardino, un cortile davanti a casa. Ci passi ogni giorno, ci stendi i "
         "panni, e tutta la luce va persa per terra. E se quel pavimento facesse energia per te? Calpesta il sole! "
         "Pavimento fotovoltaico Enersun. Le piastrelle prendono la luce e la portano in casa tua. Calpesta il sole! "
         "Si posa come un pavimento, e sul tetto non metti mano. Calpesta il sole! Vuoi sapere se è adatto a te? "
         "Clicca su «Scopri di più», la consulenza è gratuita! Calpesta il sole!")
# tempi verificati sulla voce isolata (parole_J_voce.csv) e sulla base (128 BPM, battito 0,4689 s, fase 0,455):
# «pavimento» 15,25 · la musica si ferma a 20,85, «Cal-» a cappella da 21,05, DROP a 21,55 · «Pavimento fotovoltaico» 24,82
# «Le piastrelle» 29,29 · «e la portano» 33,03, «casa» 34,99 · «Calpesta» 36,03 · strumentale 38,6-41,35
# «Si posa» 41,39 · «e sul tetto» 43,33 · «Calpesta» 45,66 · «Vuoi sapere» 48,00 · «Clicca» 50,35 · «scopri» 50,86
# «consulenza» 52,17 · «Calpesta» 54,79
TRASFORMA, BOOM_T, TITOLO_T, GRANDINE_T, LOGO_T, FINALE_T = 15.22, 21.55, 24.80, 45.66, 50.33, 54.79
BATTITO, FASE = 0.4689, 0.455

TAGLI = [
    # --- strofa: i pavimenti di tutti i giorni (repertorio, nessun prodotto). Ogni stacco ~0,05 s prima della parola
    b(0.00, 3.43, S + "STK_terrazzo-tramonto_10688481.mp4", 2.40, zoom=0.04),   # «Hai un terrazzo pieno di sole»
    b(3.43, 4.14, S + "STK_giardino_9207494.mp4", 4.5),                         # «un giardino»
    b(4.14, 7.18, S + "STK_cortile_10487678.mp4", 1.0),                         # «un cortile davanti a casa»
    b(7.18, 9.03, S + "STK_vialetto_9502225.mp4", 0.6),                         # «Ci passi ogni giorno»: si avanza sul vialetto
    b(9.03, 10.97, S + "STK_panni_6821118.mp4", 6.0),                           # «ci stendi i panni»
    b(10.97, 12.86, P + "GIA_Forli_9x16.mp4", 18.0),                            # «e tutta la luce»: sole tra gli alberi
    b(12.86, TRASFORMA, S + "STK_luce-piastrelle_7673194.mp4", 0.5),            # «va persa per terra»: sole su piastrelle normali
    # --- «E se quel pavimento…»: lampo e le piastrelle diventano il pavimento fotovoltaico (cliente da qui in poi)
    b(TRASFORMA, BOOM_T, P + "GIA_Luccarini_9x16.mp4", 0.0, speed=0.8, zoom=0.15,
      transizione=dict(tipo="fadewhite", dur=0.3)),                            # macro delle piastrelle, poi il drone sale
    b(BOOM_T, TITOLO_T, P + "CAL_3.mp4", 0.0, telefono=3, scossa=0.0),          # «Calpesta il sole!»: cucciolo, BOOM sul drop
    b(TITOLO_T, 29.24, P + "TER_Melandri_9x16.mp4", 40.0, zoom=0.04),           # «Pavimento fotovoltaico Enersun»
    b(29.24, 30.38, P + "REN_piastrella_esploso.mp4", 3.0),                     # «Le piastrelle»: strati della piastrella
    b(30.38, 32.98, P + "GIA_Forli_9x16.mp4", 30.0),                            # «prendono la luce»: sole sul pavimento
    b(32.98, 35.98, P + "GIA_Luccarini_9x16.mp4", 20.5),                        # «e la portano in casa tua»: casa + pavimento
    b(35.98, 38.55, P + "CAL_2.mp4", 0.5, telefono=3, scossa=0.0),              # «Calpesta il sole!»: auto, carrabile
    b(38.55, 41.34, P + "TER_Melandri_9x16.mp4", 18.0),                         # strumentale: prima (massetto)
    b(41.34, 43.28, P + "TER_Melandri_9x16.mp4", 29.0, scossa=0.0),             # «Si posa come un pavimento»: dopo
    b(43.28, 45.61, P + "GIA_Luccarini_9x16.mp4", 80.5),                        # «e sul tetto non metti mano»: drone, tetto + giardino
    b(45.61, 47.95, P + "VIA_ZolaPredosa_drone_9x16.mp4", 53.2),                # «Calpesta il sole!»: radente sul pavimento, passi
    b(47.95, 48.74, P + "TER_Faenza_9x16.mp4", 2.9),                            # «Vuoi sapere se è adatto a te?»: terrazzo
    b(48.74, 49.54, P + "GIA_Forli_9x16.mp4", 22.1),                            # giardino
    b(49.54, LOGO_T, P + "VIA_ZolaPredosa_drone_9x16.mp4", 0.3, punch=1.2),     # cortile (ingrandito: in basso c'è una bici)
    b(LOGO_T, T, P + "TER_Corazza.mp4", 60.0, zoom=0.06),                       # chiusura
]

NAVY_POP = dict(POP, fondo=NAVY + [255], colore=[255, 255, 255, 255], bordo=[255, 255, 255, 255])
GRIGIO_POP = dict(POP, fondo=[90, 90, 90, 255], colore=[255, 255, 255, 255], bordo=[255, 255, 255, 255])
ROSSO, VERDE = [235, 40, 40, 255], [40, 200, 90, 255]
ELEMENTI = [
    dict(tipo="timbro", t0=13.40, t1=14.52, testo="LUCE SPRECATA?", y=0.40, fondo=[255, 255, 255, 240],
         colore=[220, 30, 30, 255], font=ANTON, size=110),
    # trasformazione su «pavimento»: lampo e una linea di luce che «accende» le piastrelle
    dict(tipo="flash", t0=TRASFORMA + 0.08, dur=0.35),
    dict(tipo="scansione", t0=TRASFORMA + 0.15, t1=TRASFORMA + 1.6, dur=1.1, colore=GIALLO),
    dict(tipo="sticker", t0=18.12, t1=20.85, icona="fulmine", testo="Energia?", y=0.40, **POP),   # su «energia»
    dict(tipo="flash", t0=BOOM_T, dur=0.3),
    dict(tipo="boom", t0=BOOM_T, t1=23.2, testo="BOOM!", y=0.25, r=300, font=F + "Bangers-Regular.ttf", size=190,
         in_45=dict(y=0.273, r=210, size=135)),
    dict(tipo="flash", t0=TITOLO_T, dur=0.15),
    dict(tipo="raggiera", t0=TITOLO_T, t1=29.12, y=0.20, r=560, colore_raggi=GIALLO, alpha_raggi=0.33, in_45=dict(y=0.263)),
    dict(tipo="slam", t0=TITOLO_T, t1=29.12, testo="PAVIMENTO\nFOTOVOLTAICO\nENERSUN", y=0.21, font=ANTON, size=120,
         colore=[255, 255, 255, 255], chiave=ORANGE + [255], in_45=dict(y=0.275, size=104)),
    dict(tipo="sticker", t0=29.30, t1=30.32, testo="Vetro temprato 1 cm", y=0.22, **NAVY_POP),   # «Le piastrelle»
    # «prendono la luce»: raggi di sole che scendono dentro le piastrelle
    # (diagonali, dal sole in alto a destra come nel girato: dritti sembravano pali)
    dict(tipo="raggio", t0=30.45, t1=32.85, da=[1000, 300], a=[330, 1240], colore=[255, 214, 120]),
    dict(tipo="raggio", t0=30.60, t1=32.85, da=[1080, 380], a=[590, 1330], colore=[255, 214, 120]),
    dict(tipo="raggio", t0=30.75, t1=32.85, da=[1080, 560], a=[850, 1240], colore=[255, 214, 120]),
    dict(tipo="sticker", t0=30.50, t1=32.88, testo="Celle fotovoltaiche integrate", y=0.22, **NAVY_POP),
    # 32,98-35,98: schema Sole → Pavimento → Casa (sovrapposizione MOV, vedi SOVRAPPOSIZIONI)
    dict(tipo="flash", t0=35.98, dur=0.15),
    dict(tipo="timbro", t0=36.03, t1=38.45, testo="CALPESTABILE\nE CARRABILE", y=0.24, fondo=GIALLO + [255],
         colore=[20, 20, 20, 255], colore_testo=NAVY + [255], font=ANTON, size=100, in_45=dict(y=0.30)),
    dict(tipo="sticker", t0=38.65, t1=41.25, testo="Prima", y=0.25, **GRIGIO_POP),                 # strumentale
    dict(tipo="sticker", t0=41.39, t1=43.20, icona="check", testo="Dopo", y=0.25, **POP),          # «Si posa…»
    # «e sul tetto non metti mano»: ✗ rosso sul tetto (segue il drone) su «tetto», ✓ verde sul pavimento su «non»
    dict(tipo="cerchio", t0=43.78, t1=45.50, cx=830, cy=372, rx=250, ry=125, colore=ROSSO, segno="croce", w=13,
         lato_segno="sinistra",
         traccia=[[43.28, 830, 372], [44.48, 826, 356], [45.68, 826, 324]],
         in_45=dict(rx=235, ry=95, traccia=[[43.28, 830, 430], [45.68, 830, 430]])),   # nel 4:5 il tetto è sul bordo alto
    dict(tipo="cerchio", t0=44.51, t1=45.50, cx=495, cy=975, rx=255, ry=150, colore=VERDE, segno="check", w=13),
    dict(tipo="sticker", t0=44.55, t1=45.50, icona="casa", testo="Il tetto non si tocca", y=0.66, **POP),
    dict(tipo="flash", t0=GRANDINE_T, dur=0.22),
    dict(tipo="timbro", t0=GRANDINE_T + 0.05, t1=47.85, testo="GRANDINE FINO A 7 CM", y=0.24, fondo=GIALLO + [255],
         colore=[20, 20, 20, 255], colore_testo=NAVY + [255], font=ANTON, size=92, in_45=dict(y=0.28)),
    # «Vuoi sapere se è adatto a te?»: i tre posti dove si posa, uno per stacco
    dict(tipo="sticker", t0=48.00, t1=50.25, icona="check", testo="Terrazzi", y=0.25, **POP),
    dict(tipo="sticker", t0=48.79, t1=50.25, icona="check", testo="Giardini", y=0.315, **POP),
    dict(tipo="sticker", t0=49.59, t1=50.25, icona="check", testo="Cortili", y=0.38, **POP),
    dict(tipo="flash", t0=LOGO_T, dur=0.22),
    # chiusura: il cursore clicca «Scopri di più» su «scopri» (50,86-51,43); «Consulenza gratuita» su «consulenza» (52,17)
    dict(tipo="chiusura", t0=LOGO_T, t1=T, logo="../../brand/enersun/logo/logo-bianco.png", bottone="Scopri di più",
         sotto="Consulenza gratuita", accento=ORANGE, font=F + "Poppins-Bold.ttf", slam=True, raggi=True,
         r=470, colore_raggi=GIALLO, alpha_raggi=0.4, cursore=0.80, t_sotto=1.80, size_sotto=46),
    dict(tipo="slam", t0=FINALE_T, t1=58.8, testo="CALPESTA IL SOLE!", y=0.22, font=ANTON, size=130,
         colore=GIALLO + [255], chiave=GIALLO + [255], in_45=dict(y=0.263)),
]

# grafiche animate (MOV ProRes 4444 con alpha, 1080x1920)
# parte 1,55 s prima di «casa» (34,99): il nodo Casa compare sulla parola; il MOV sfuma a +2,5 s (35,94), prima del taglio
SOVRAPPOSIZIONI = [dict(src="motion/flusso-energia.mov", t0=33.44)]

FX = [
    dict(src=ESPLOSIONE, **{"in": 0.0}, dur=1.8, t0=BOOM_T, modo="screen", opacita=0.95, speed=1.3,
         larghezza=1600, larghezza_45=1200, cx=540, cy=480, cy_45=525),
    dict(src=LINEE, **{"in": 1.0}, dur=0.7, t0=TITOLO_T, modo="multiply", opacita=0.45, stira=True),
    dict(src=LINEE, **{"in": 4.0}, dur=0.9, t0=35.98, modo="multiply", opacita=0.5, stira=True),
    dict(src=ESPLOSIONE, **{"in": 0.0}, dur=0.8, t0=LOGO_T, modo="screen", opacita=0.55, speed=1.5,
         larghezza=2200, cx=540, cy=1344, cy_45=1091),
    dict(src=LINEE, **{"in": 7.0}, dur=0.6, t0=FINALE_T, modo="multiply", opacita=0.45, stira=True),
]

# sottotitoli nascosti dove la stessa parola è già a schermo (regola del cliente)
ESCLUDI = [[13.7, 14.52], [18.07, 20.9], [24.75, 29.2], [32.93, 35.95], [43.25, 45.6], [50.28, T]]

PASSI = os.path.join(R, "materiali/sfx-extra/snd.foley.footstep_concrete.mp3")   # CC0, vedi CREDITI.md lì accanto
SFX = [
    ("impact/kenney-impact-impactpunch-heavy-000.ogg", 13.4, -10, {}),
    ("riser/kenney-digital-phaserup2.ogg", 15.25, -15, {"fine": True}),          # sale fino a «pavimento»
    ("transition/fs-856168-cyberpunk-glitch-hologram-tran.ogg", TRASFORMA, -16, {"taglia": 1.0}),
    ("pop/fs-824189-pop-in-sfx.ogg", 18.12, -14, {}),
    # il riser finisce dove la musica si ferma (20,85): la pausa resta pulita per «Cal-» a cappella, il colpo è sul drop
    ("riser/fs-685256-riser-sound-effect-short-wav.ogg", 20.85, -16, {"fine": True}),
    ("impact/fs-347561-micheal-bay-hit.ogg", BOOM_T, -8, {"taglia": 1.0}),
    ("impact/fs-177242-cinematic-impact.ogg", TITOLO_T, -12, {"taglia": 0.7}),
    ("pop/fs527522.ogg", 29.30, -14, {}),
    ("riser/kenney-digital-powerup1.ogg", 30.45, -17, {}),                        # raggi
    ("pop/fs202230.ogg", 30.50, -14, {}),
    ("riser/kenney-digital-powerup2.ogg", 33.50, -14, {}),                        # energia che scorre
    ("pop/kenney-interface-drop-001.ogg", 34.99, -14, {}),                        # nodo «Casa» su «casa»
    ("whoosh/fs-264777-swoosh.ogg", 35.92, -13, {}),
    ("impact/kenney-impact-impactpunch-heavy-001.ogg", 36.03, -10, {}),
    ("pop/kenney-interface-drop-001.ogg", 38.65, -14, {}),
    ("pop/kenney-interface-drop-002.ogg", 41.39, -14, {}),
    ("ding/kenney-interface-bong-001.ogg", 43.81, -12, {}),                       # ✗ sul tetto, su «tetto»
    ("ding/kenney-interface-confirmation-001.ogg", 44.51, -12, {}),               # ✓ sul pavimento, su «non»
    ("pop/fs323738.ogg", 44.55, -14, {}),
    # passi in controtempo (sulla cassa si perdevano): a metà tra un battito e l'altro, dal battito 97 (45,94 s)
    *[(PASSI, FASE + (97 + k) * BATTITO + BATTITO / 2, 4, {}) for k in range(4)],
    ("impact/kenney-impact-impactpunch-heavy-000.ogg", GRANDINE_T, -10, {}),
    ("pop/fs527522.ogg", 48.00, -14, {}),
    ("pop/fs202230.ogg", 48.79, -14, {}),
    ("pop/fs323738.ogg", 49.59, -14, {}),
    ("impact/fs-222517-dramatic-hit.ogg", LOGO_T, -8, {"taglia": 1.2}),
    ("click/kenney-interface-click-001.ogg", LOGO_T + 0.80, -9, {}),               # clic del cursore, su «scopri»
    ("ding/kenney-interface-confirmation-002.ogg", LOGO_T + 1.80, -14, {}),        # «Consulenza gratuita»
    ("impact/kenney-impact-impactpunch-heavy-000.ogg", FINALE_T, -10, {}),
]


def mixa(out):
    n = int(T * SR)
    canzone = a_lunghezza(leggi(os.path.join(R, CANZONE)), n)
    f0 = int((T - 0.6) * SR)
    canzone[f0:] *= np.linspace(1, 0, n - f0)[:, None]
    eff = np.zeros((n, 2), np.float32)
    for fn, t, db, op in SFX:
        x = leggi(fn if os.path.isabs(fn) else SFX_DIR + fn)
        if op.get("taglia"):
            x = x[:int(op["taglia"] * SR)].copy()
            k = min(len(x), int(0.35 * SR))
            x[-k:] *= np.linspace(1, 0, k)[:, None]
        s = int((t - (len(x) / SR if op.get("fine") else 0)) * SR)
        if s < 0:
            x, s = x[-s:], 0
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
    assert abs(T - t) < 0.01
    pw = [(r["text"].strip(), int(r["start"]) / 1000)
          for r in csv.DictReader(open(os.path.join(R, "materiali/musica/canzoni-pavimento/parole_J_voce.csv")))
          if r["text"].strip()]
    parole = allinea(TESTO, pw)
    lv = dict(parole=[[w, round(a, 3), round(e, 3)] for w, a, e in parole], grafiche=[], stili=STILI, escludi=ESCLUDI,
              opzioni=dict(sale=30, scala0=0.85, fade_in=0.25, max_parole=6, max_car=32, elementi=ELEMENTI))
    cfg = dict(uscita=f"video/{NOME}", grade="eq=contrast=1.06:saturation=1.1", tagli=out, stili={}, testi=[],
               cartello=None, livello=lv, fx=FX, sovrapposizioni=SOVRAPPOSIZIONI, audio=dict(mix="lavoro/mix.wav"))
    d = os.path.join(R, "ads", NOME)
    json.dump(cfg, open(os.path.join(d, "montaggio.json"), "w"), ensure_ascii=False, indent=1)
    mixa(os.path.join(d, "lavoro/mix.wav"))
    print(f"\n{NOME}: {T} s · sottotitoli:")
    for fr in frasi(parole, escludi=[tuple(e) for e in ESCLUDI], max_parole=6, max_car=32):
        print(f"  {fr[0][1]:6.2f}  {' '.join(w for w, _, _ in fr)}")


if __name__ == "__main__":
    costruisci()
