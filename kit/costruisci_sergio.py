#!/usr/bin/env python3
"""Costruisce i montaggi delle ads con Sergio usando solo asset già esistenti (zero crediti).

Ogni segmento è o una clip di Sergio con il suo audio (labiale sincronizzato), o un pezzo di voce fuori
campo preso dalla traccia voce isolata (Demucs) delle ads del collega, coperto da riprese.
I tempi dei sottotitoli sono relativi all'inizio del segmento.

Uso: python3 costruisci_sergio.py   → scrive ads/2026-10-coppo-sergio-c{1,2,3}/montaggio.json
"""
import json, os

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = "../../materiali/"
CL = M + "sergio/clip/"
VOX = M + "sergio/separati/htdemucs/{}/vocals.wav"
MV = M + "coppo/Materiale Enersun Coppo/Materiali Vari/"
HD = M + "coppo/Materiale Enersun Coppo/Test Resistenza/Coppo resistenza grandine/DJI/"
AI = M + "coppo/Materiale Enersun Coppo/Video AI/"
F = "../../kit/font/"
NAVY, ORANGE = [22, 32, 56], [234, 91, 40]

TETTI_PULITI = CL + "1022_fce1c531.mp4"   # coppi nuovi col sole radente (AI, 4 s)
SOLE_TETTI = CL + "1020_b9eb7dab.mp4"     # sole dietro il colmo (AI, 5 s)
DRONE = CL + "1020_5ebd7887.mp4"          # volo sul centro storico (AI, 7 s)
BORGO = AI + "Italy_s_Golden_Energy_Dawn.mp4"
LAMPADINA = AI + "Golden_Sun,_Amber_Glow.mp4"
GRANDINE = HD + "DJI_20260909112349_0203_D_A001.MP4"
COPPI = MV + "DJI_20260706151610_0198_D_A001.MP4"
POSA1, POSA2, POSA3 = (MV + f"DJI_20260716{n}_D_A001.MP4" for n in ("145440_0049", "145536_0050", "145652_0051"))
GRU = CL + "1021_678016ea.mp4"


def clip(nome, a_in, a_out, video=None, testi=(), **kw):
    return dict(tipo="clip", src=CL + nome + ".mp4", a_in=a_in, a_out=a_out, video=video, testi=list(testi), **kw)


def vo(a_in, a_out, video, testi=(), **kw):
    return dict(tipo="vo", a_in=a_in, a_out=a_out, video=video, testi=list(testi), **kw)


def v(src, inn, dur, **kw):
    return dict(src=src, **{"in": inn}, dur=dur, **kw)


def costruisci(nome, finale, segmenti, stili, cartello, musica, fade=0.5):
    tagli, voce, testi, t = [], [], [], 0.0
    for s in segmenti:
        d = round(s["a_out"] - s["a_in"], 3)
        voce.append(dict(src=s["src"] if s["tipo"] == "clip" else VOX.format(finale), **{"in": s["a_in"]}, dur=d, at=round(t, 3)))
        vid = s["video"] or [v(s["src"], s["a_in"], d)]
        tot = sum(x["dur"] for x in vid)
        assert abs(tot - d) < 0.02, (nome, s, tot, d)
        if s.get("transizione"):
            vid[0] = dict(vid[0], transizione=s["transizione"])
        tagli += vid
        for x in s["testi"]:
            testi.append(dict(x, t0=round(t + x["t0"], 3), t1=round(t + x["t1"], 3)))
        t += d
    cfg = dict(uscita=f"video/{nome}", fade=fade, tagli=tagli, stili=stili, testi=testi, cartello=cartello,
               audio=dict(voce=voce, musica=musica, volume_musica=0.2))
    d = os.path.join(R, "ads", nome)
    os.makedirs(d, exist_ok=True)
    json.dump(cfg, open(os.path.join(d, "montaggio.json"), "w"), ensure_ascii=False, indent=1)
    print(nome, round(t + cartello["dur"], 2), "s")


def sub(t0, t1, testo, stile="sub", **kw):
    return dict(t0=t0, t1=t1, testo=testo, stile=stile, **kw)


def gra(t0, t1, testo, **kw):
    return dict(t0=t0, t1=t1, testo=testo, stile="grafica", **kw)


def cart(**kw):
    base = dict(dur=3.2, fondo=NAVY + [255], accento=ORANGE + [255], logo="../../brand/enersun/logo/logo-bianco.png",
                larghezza_logo=0.6, y_logo=0.33, font=F + "Poppins-SemiBold.ttf", font_bold=F + "Poppins-Bold.ttf",
                size_punti=44, bottone="Scopri di più", sotto="Consulenza gratuita")
    base.update(kw)
    return base


# ---------------------------------------------------------------- A · copione 1 · «la prova sul tetto»
# hook: coppi nuovi nel sole, poi Sergio sul tetto; sottotitoli bordati senza riquadro; transizioni morbide
STILI_A = {
    "sub": dict(font=F + "Poppins-Bold.ttf", size=54, colore=[255, 255, 255, 255], accento=ORANGE + [255],
                contorno=[5, NAVY + [255]], ombra=150, y=0.63, maxw=0.82, sale=18),
    "grafica": dict(font=F + "Poppins-ExtraBold.ttf", size=66, colore=NAVY + [255], accento=ORANGE + [255],
                    box=[255, 255, 255, 238], pad=[46, 26], radius=40, y=0.19, maxw=0.82, sale=30),
}
A = [
    clip("1020_601d9e5e", 0.55, 4.5, video=[v(TETTI_PULITI, 0, 1.0, telefono=4, zoom=0.04),
                                            v(CL + "1020_601d9e5e.mp4", 1.55, 2.95, telefono=5)],
         testi=[sub(0.0, 1.6, "Vivi in [centro storico]"), sub(1.6, 3.95, "e i vincoli ti bloccano\nil [fotovoltaico]?")]),
    vo(3.60, 8.12, [v(COPPI, 4, 2.3, zoom=0.05), v(POSA1, 3, 2.22, zoom=0.04)],
       testi=[sub(0.1, 2.05, "Adesso puoi [produrre energia]"), gra(2.1, 4.52, "Coppo Fotovoltaico\n[Enersun]")]),
    clip("1021_3dc6cdd1", 0.30, 3.20, testi=[sub(0.0, 2.9, "Da fuori è identico a un normale\n[coppo in cotto],")],
         video=[v(CL + "1021_3dc6cdd1.mp4", 0.30, 2.9, telefono=5)]),
    vo(10.85, 18.10, [v(GRANDINE, 10.2, 3.75), v(SOLE_TETTI, 0, 3.5, telefono=4)],
       testi=[sub(0.0, 1.1, "ma è realizzato in"), gra(1.1, 3.3, "Vetro temprato\n[ultra resistente]"),
              sub(3.45, 7.25, "capace di trasformare la [luce del sole]\nin energia per casa tua.")],
       transizione=dict(tipo="fadewhite", dur=0.2)),
    clip("1021_c6124387", 0.37, 5.06, video=[v(CL + "1021_c6124387.mp4", 0.37, 4.69, telefono=5)],
         testi=[sub(0.05, 3.0, "Così il tetto mantiene\nlo [stesso aspetto] di sempre,"), sub(3.0, 4.69, "[senza pannelli solari] a vista,")],
         transizione=dict(tipo="smoothleft", dur=0.25)),
    vo(22.45, 24.52, [v(DRONE, 0.5, 2.07, telefono=4)], testi=[sub(0.05, 2.07, "ma ti aiuta a [risparmiare]\nin bolletta.")]),
    vo(24.54, 31.45, [v(POSA2, 1, 2.5, zoom=0.04), v(POSA3, 4, 2.5, zoom=0.04), v(GRU, 0, 1.91, telefono=4)],
       testi=[sub(0.04, 2.1, "E anche l'installazione è [semplice]:"), sub(2.1, 3.9, "si posa sui [coppi esistenti],"),
              gra(3.9, 5.2, "[Senza forare]\nla copertura"), sub(5.2, 6.91, "e senza [lavori invasivi].")],
       transizione=dict(tipo="slideup", dur=0.3)),
    clip("1020_e29206e0", 1.55, 4.45, video=[v(CL + "1020_e29206e0.mp4", 1.55, 2.9, telefono=5)],
         testi=[sub(0.0, 2.9, "Vuoi scoprire se puoi installarlo\nanche sul [tuo tetto]?")],
         transizione=dict(tipo="smoothleft", dur=0.25)),
    clip("1021_5ec3dc4f", 0.43, 4.95, video=[v(CL + "1021_5ec3dc4f.mp4", 0.43, 4.52, telefono=5)],
         testi=[sub(0.0, 1.4, "Clicca su «Scopri di più»"), sub(1.4, 4.52, "e richiedi la tua\n[consulenza gratuita].")]),
]

# ---------------------------------------------------------------- B · copione 2 · «il peso dei vincoli»
# hook: la pila di permessi con push-in; sottotitoli in riquadro scuro con parole chiave evidenziate; tagli netti e flash
STILI_B = {
    "sub": dict(font=F + "Poppins-SemiBold.ttf", size=50, colore=[255, 255, 255, 255], box=[10, 12, 18, 170],
                pad=[34, 20], radius=14, box_accento=[255, 206, 64, 255], colore_accento_box=[20, 20, 20, 255],
                y=0.64, maxw=0.80, sale=0),
    "grafica": dict(font=F + "Poppins-ExtraBold.ttf", size=80, colore=[255, 255, 255, 255], maiuscolo=True,
                    box_accento=ORANGE + [255], colore_accento_box=[255, 255, 255, 255], ombra=230,
                    interlinea=1.12, y=0.18, maxw=0.86, sale=0),
}
B = [
    clip("1021_d9036541", 0.14, 3.45, video=[v(CL + "1021_d9036541.mp4", 0.14, 3.31, zoom=0.08, telefono=5)],
         testi=[sub(0.0, 3.31, "Vorresti il [fotovoltaico],\nma abiti in [centro storico]?")]),
    vo(3.33, 6.48, [v(BORGO, 4.2, 3.15, zoom=0.05, telefono=3)],
       testi=[sub(0.05, 3.15, "Allora sai bene quanto\npossa essere [complicato].")], transizione=dict(tipo="fadewhite", dur=0.15)),
    vo(6.50, 15.92, [v(COPPI, 6, 3.1, zoom=0.05), v(SOLE_TETTI, 0, 3.1, telefono=4), v(DRONE, 2, 3.22, telefono=4)],
       testi=[sub(0.04, 1.9, "Nei centri storici i pannelli tradizionali"), sub(1.9, 4.7, "possono risultare [troppo invasivi]:"),
              sub(4.74, 6.0, "cambiano l'[estetica] del tetto"), sub(6.0, 9.42, "e spesso non si adattano\nalle [coperture in cotto].")]),
    clip("1021_38f98c2c", 0.17, 4.35, video=[v(CL + "1021_38f98c2c.mp4", 0.17, 4.18, telefono=5)],
         testi=[sub(0.05, 2.45, "Da oggi però puoi [produrre energia]"), gra(2.45, 4.18, "Senza [pannelli]\na vista")],
         transizione=dict(tipo="fadewhite", dur=0.15)),
    vo(20.12, 26.72, [v(TETTI_PULITI, 0, 3.3, telefono=4, zoom=0.04), v(POSA1, 3, 3.3, zoom=0.04)],
       testi=[gra(0.0, 1.6, "Coppo Fotovoltaico\n[Enersun]"), sub(1.6, 4.25, "porti il fotovoltaico sul [tuo tetto],"),
              sub(4.25, 6.6, "mantenendo l'aspetto\ndei [coppi tradizionali].")]),
    clip("1021_16b8bb21", 0.58, 5.17, video=[v(CL + "1021_16b8bb21.mp4", 0.58, 4.59, telefono=5)],
         testi=[sub(0.0, 2.6, "Da fuori sembra un normale\n[coppo in cotto], ma è"), sub(2.6, 4.59, "realizzato in [vetro temprato]")]),
    vo(31.29, 36.32, [v(GRANDINE, 10.0, 3.63), v(LAMPADINA, 0, 1.4, speed=2.0, telefono=3)],
       testi=[gra(0.0, 1.25, "Ultra\n[resistente]"), sub(1.3, 5.03, "e trasforma la [luce del sole]\nin energia per la tua casa.")],
       transizione=dict(tipo="fadewhite", dur=0.15)),
    vo(36.34, 37.93, [v(BORGO, 6.3, 1.59, speed=0.55)], testi=[sub(0.0, 1.59, "Così il tetto conserva la sua")]),
    clip("1021_e1acdfb7", 0.18, 4.75, video=[v(CL + "1021_e1acdfb7.mp4", 0.18, 4.57, telefono=5)],
         testi=[sub(0.0, 2.4, "[estetica originale] e tu inizi finalmente"), sub(2.4, 4.57, "a ridurre il [peso delle bollette].")]),
    clip("1021_b1c79e11", 0.12, 4.0, video=[v(CL + "1021_b1c79e11.mp4", 0.12, 3.88, telefono=5)],
         testi=[sub(0.0, 1.3, "Clicca su «Scopri di più»"), sub(1.3, 3.88, "e richiedi la tua [consulenza gratuita].")]),
]

# ---------------------------------------------------------------- C · copione 3 · «dal drone al cantiere»
# hook: volo sul centro storico, poi Sergio in strada; testo maiuscolo bordato; transizioni a cerchio e zoom
STILI_C = {
    "sub": dict(font=F + "Poppins-ExtraBold.ttf", size=50, colore=[255, 255, 255, 255], accento=[255, 176, 59, 255],
                maiuscolo=True, ombra=235, interlinea=1.12, y=0.63, maxw=0.84, sale=14),
    "grafica": dict(font=F + "Poppins-ExtraBold.ttf", size=64, colore=[255, 255, 255, 255], accento=[255, 226, 190, 255],
                    maiuscolo=True, box=ORANGE + [240], pad=[44, 24], radius=18, interlinea=1.1, y=0.18, maxw=0.82, sale=26),
}
C = [
    clip("1021_d1c40950", 0.0, 4.96, video=[v(DRONE, 0, 1.3, telefono=4), v(CL + "1021_d1c40950.mp4", 1.3, 3.66, telefono=5)],
         testi=[sub(0.1, 1.9, "Vivi in [centro storico] e cerchi"), sub(1.9, 4.96, "una soluzione fotovoltaica\nadatta al [tuo tetto]?")]),
    vo(4.62, 6.52, [v(TETTI_PULITI, 0, 1.9, telefono=4, zoom=0.05)], testi=[gra(0.0, 1.9, "Con il Coppo Fotovoltaico\n[Enersun]")],
       transizione=dict(tipo="circleopen", dur=0.3)),
    clip("1021_63909f8a", 0.0, 4.07, video=[v(CL + "1021_63909f8a.mp4", 0, 4.07, telefono=5)],
         testi=[sub(0.05, 2.8, "puoi trasformare il tuo tetto\nin una [fonte di energia],"), sub(2.8, 4.07, "senza installare")]),
    vo(10.19, 13.05, [v(COPPI, 8, 2.86, zoom=0.05)], testi=[sub(0.05, 2.86, "i [pannelli fotovoltaici]\ntradizionali.")],
       transizione=dict(tipo="zoomin", dur=0.3)),
    clip("1021_ec0ce74a", 0.13, 5.96, video=[v(CL + "1021_ec0ce74a.mp4", 0.13, 5.83, telefono=5)],
         testi=[sub(0.0, 2.65, "Da fuori sembra un normale\n[coppo in cotto], ma è"), gra(2.65, 5.83, "realizzato in vetro temprato\n[ultra resistente]")]),
    vo(18.70, 22.88, [v(SOLE_TETTI, 0, 2.06, telefono=4), v(LAMPADINA, 0, 2.12, speed=2.0, telefono=3)],
       testi=[sub(0.02, 2.0, "capace di trasformare\nla [luce del sole]"), sub(2.0, 4.18, "in energia per la tua casa.")],
       transizione=dict(tipo="wipeup", dur=0.3)),
    vo(22.90, 25.70, [v(BORGO, 4.2, 2.8, telefono=3)], testi=[sub(0.02, 2.8, "Così il tetto mantiene\nlo [stesso aspetto] di sempre,")],
       transizione=dict(tipo="fade", dur=0.3)),
    clip("1021_d3523be8", 0.0, 4.07, video=[v(CL + "1021_d3523be8.mp4", 0, 4.07, telefono=5)],
         testi=[sub(0.1, 1.95, "mentre tu inizi a\n[produrre energia]"), sub(1.95, 4.07, "e a ridurre il\n[peso delle bollette].")]),
    clip("1021_678016ea", 0.27, 4.07, video=[v(GRU, 0.27, 3.8, telefono=4)],
         testi=[sub(0.0, 3.8, "Anche l'installazione è pensata\nper rispettare la [struttura esistente].")],
         transizione=dict(tipo="zoomin", dur=0.3)),
    clip("1021_0412d589", 0.29, 4.07, video=[v(CL + "1021_0412d589.mp4", 0.29, 3.78, telefono=5)],
         testi=[sub(0.0, 2.9, "Il sistema si posa\nsui [coppi che hai già]"), sub(2.9, 3.78, "e si fissa")]),
    vo(36.92, 38.30, [v(POSA3, 4, 1.38, zoom=0.04)], testi=[gra(0.0, 1.38, "[Senza forare]\nil tetto")]),
    clip("1022_f26cd363", 0.13, 4.8, video=[v(CL + "1022_f26cd363.mp4", 0.13, 4.67, telefono=4)],
         testi=[sub(0.0, 1.9, "Clicca su «Scopri di più»"), sub(1.9, 4.67, "e richiedi una [consulenza gratuita]\ne senza impegno.")],
         transizione=dict(tipo="fade", dur=0.3)),
]

if __name__ == "__main__":
    costruisci("2026-10-coppo-sergio-c1", "V5", A, STILI_A,
               cart(punti=["Aspetto del coppo in cotto", "Vetro temprato", "Posa senza forare"],
                    transizione=dict(tipo="fade", dur=0.25)),
               M + "../ads/2026-10-coppo-centro-storico-s1/voce/musica.mp3")
    costruisci("2026-10-coppo-sergio-c2", "V6", B, STILI_B,
               cart(fondo=[244, 239, 230, 255], logo="../../brand/enersun/logo/logo-colori.png", testo=NAVY,
                    punti=["Niente pannelli a vista", "Aspetto dei coppi tradizionali", "Consulenza gratuita"],
                    sotto="Scopri se è adatto al tuo tetto", transizione=dict(tipo="fadeblack", dur=0.35)),
               M + "sergio/separati/htdemucs/V6/no_vocals.wav")
    costruisci("2026-10-coppo-sergio-c3", "V3", C, STILI_C,
               cart(foto=M + "sergio/cartello_c3.png", velo_foto=0.74,
                    punti=["Per i centri storici", "Si posa sui coppi esistenti", "Senza forare il tetto"],
                    sotto="Consulenza gratuita e senza impegno", transizione=dict(tipo="fadeblack", dur=0.35)),
               M + "sergio/separati/htdemucs/V3/no_vocals.wav")
