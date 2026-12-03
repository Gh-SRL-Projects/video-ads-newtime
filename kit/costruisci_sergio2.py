#!/usr/bin/env python3
"""Montaggi delle ads con Sergio sulla timeline dei finali del collega (zero crediti).

L'audio è quello del finale del collega, intero e senza tagli (voce + musica, solo livellato a -14 LUFS):
niente collage di pezzi, quindi niente stacchi. Il video si ricostruisce sopra la stessa timeline:
- le clip di Sergio vanno dove la sua voce è davvero nel finale, con lo scarto misurato
  (correlazione dell'inviluppo audio, materiali/sergio/sync_audio.json, o il confronto dei fotogrammi
  materiali/sergio/match_video.json) → labiale sincronizzato;
- altrove riprese del materiale del cliente e clip AI senza persone.
Sottotitoli e grafiche sono un livello animato unico (kit/livello_testi.py): frase intera che entra,
parola pronunciata evidenziata, grafiche che entrano «a molla»; niente sottotitoli sotto le grafiche.

Uso: python3 costruisci_sergio2.py   → scrive ads/2026-10-coppo-sergio-c{1,2,3}/montaggio.json
"""
import csv, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from livello_testi import allinea, frasi

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = "../../materiali/"
CL = M + "sergio/clip/"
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
GRANDINE = HD + "../iphone mari stretta/IMG_0374.MOV"  # test grandine ravvicinato: il chicco colpisce il coppo a 10,0 s
IMPATTO = 9.93
COPPI = MV + "DJI_20260706151610_0198_D_A001.MP4"
POSA1, POSA2, POSA3 = (MV + f"DJI_20260716{n}_D_A001.MP4" for n in ("145440_0049", "145536_0050", "145652_0051"))


BN = "hue=s=0,eq=contrast=1.18:brightness=-0.03,noise=c0s=9:c0f=t+u"  # B: bianco e nero solo sul primo spezzone (richiesta utente)


def s(t0, t1, clip, off, **kw):
    """Sergio: clip mostrata da t0 a t1 del finale; tempo nella clip = tempo del finale - off."""
    return dict(t0=t0, t1=t1, src=CL + clip + ".mp4", **{"in": round(t0 - off, 3)}, telefono=kw.pop("telefono", 5), **kw)


def b(t0, t1, src, inn, **kw):
    """Ripresa di copertura (b-roll) da t0 a t1 del finale."""
    return dict(t0=t0, t1=t1, src=src, **{"in": inn}, **kw)


def tr(tipo, dur):
    return dict(transizione=dict(tipo=tipo, dur=dur))


def grandine(t0, t1, impatto, **kw):
    """Ripresa del test grandine con l'impatto a «impatto» (secondi sul montaggio), con scossa."""
    return b(t0, t1, GRANDINE, round(IMPATTO - (impatto - t0), 3), scossa=round(impatto - t0, 3), **kw)


def gra(t0, t1, testo, **kw):
    return dict(t0=t0, t1=t1, testo=testo, **kw)


def cart(**kw):
    base = dict(fondo=NAVY + [255], accento=ORANGE + [255], logo="../../brand/enersun/logo/logo-bianco.png",
                larghezza_logo=0.6, y_logo=0.33, font=F + "Poppins-SemiBold.ttf", font_bold=F + "Poppins-Bold.ttf",
                size_punti=44, bottone="Scopri di più", sotto="Consulenza gratuita")
    base.update(kw)
    return base


def parole_whisper(finale):
    p = os.path.join(R, "materiali/sergio/parole", f"voc_{finale}.csv")
    out = []
    for r in csv.DictReader(open(p)):
        if r["text"].strip():
            out.append((r["text"].strip(), int(r["start"]) / 1000))
    return out


def costruisci(nome, finale, T, tagli, script, grafiche, stili, opzioni, cartello, elementi=(), grade=None, sostituisci=()):
    """sostituisci: [dict(clip=percorso, at=s)]: da «at» in poi la voce è quella della clip (labiale perfetto), la musica
    resta quella del finale; i sottotitoli seguono i tempi della voce della clip. cartello=None: niente cartello finale."""
    t = 0.0
    out = []
    for c in tagli:
        assert abs(c["t0"] - t) < 0.005, (nome, "buco o sovrapposizione a", t, c)
        c = dict(c)
        t0, t1 = c.pop("t0"), c.pop("t1")
        c["dur"] = round(t1 - t0, 3)
        out.append(c)
        t = t1
    if cartello is None:
        assert abs(T - t) < 0.05, (nome, "senza cartello l'ultimo taglio deve arrivare alla fine", t, T)
    else:
        cartello = dict(cartello, dur=round(T - t, 3))
    parole = allinea(script, parole_whisper(finale))
    for so in sostituisci:   # tempi delle parole dalla voce della clip
        from allinea_labiale import parole as trascrivi
        pc = [(w, a + so["at"]) for w, a, _ in trascrivi(os.path.join(R, "ads", nome, so["clip"]))]
        i = next(k for k, (_, a, _) in enumerate(parole) if a >= so["at"] - 0.05)
        coda = " ".join(w for w, _, _ in parole[i:])
        parole = parole[:i] + allinea(coda, pc)
    # regola del cliente: se una parola chiave è già in un elemento grafico, niente sottotitoli in quel momento
    from livello_testi import norm
    # le etichette con parole dette restano solo attorno a quelle parole (≥ 1,5 s), poi tornano i sottotitoli
    escl = [[t, T]]
    elementi = [dict(el) for el in elementi]
    for el in elementi:
        testo = el.get("testo") or " ".join(r[0] for r in el.get("righe", []))
        if not testo or el["tipo"] in ("hud", "rec"):
            continue
        chiavi = {norm(w) for w in testo.split() if len(norm(w)) > 3}
        dette = [(a, b) for w, a, b in parole if el["t0"] - 0.6 <= a <= el["t1"] + 0.3 and norm(w) in chiavi]
        dette = [d for d in dette if d[0] - dette[0][0] < 1.5]   # solo la prima volta che le parole vengono dette
        if dette and el["tipo"] in ("sticker", "chip", "badge", "sottopancia", "barrato") and not el.get("grande"):
            t0 = max(el["t0"] - 0.3, dette[0][0] - 0.25)
            el["t0"], el["t1"] = round(t0, 2), round(max(dette[-1][1] + 0.5, t0 + 1.5), 2)
    # etichette dello stesso tipo mai sovrapposte
    etich = sorted([el for el in elementi if el["tipo"] in ("sticker", "chip", "badge", "sottopancia", "barrato")],
                   key=lambda el: el["t0"])
    for a_, b_ in zip(etich, etich[1:]):
        a_["t1"] = round(min(a_["t1"], b_["t0"] - 0.15), 2)
    for el in elementi:
        if el["tipo"] in ("hud", "rec"):   # cornici d'interfaccia: il loro testo non conta come parola chiave
            continue
        testo = el.get("testo") or " ".join(r[0] for r in el.get("righe", []))
        chiavi = {norm(w) for w in testo.split() if len(norm(w)) > 3}
        dette = [w for w, a, _ in parole if el.get("t0", 0) - 0.3 <= a <= el.get("t1", 0) and norm(w) in chiavi]
        if el["tipo"] in ("timbro", "fascia", "slam", "cartone", "chiusura") or el.get("grande") or dette:
            escl.append([el["t0"] - 0.1, el["t1"]])
    lv = dict(parole=[[w, round(a, 3), round(e, 3)] for w, a, e in parole], grafiche=grafiche, stili=stili,
              escludi=escl,
              opzioni=dict(opzioni, elementi=list(elementi)))
    cfg = dict(uscita=f"video/{nome}", grade=grade, tagli=out, stili={}, testi=[], cartello=cartello, livello=lv,
               audio=dict(mix=M + f"sergio/finali/{finale}.mp4",
                          sostituisci=[dict(clip=so["clip"], at=so["at"], dur=round(T - so["at"], 3),
                                            no_vocals=M + f"sergio/separati/htdemucs/{finale}/no_vocals.wav",
                                            vocals=M + f"sergio/separati/htdemucs/{finale}/vocals.wav") for so in sostituisci]))
    d = os.path.join(R, "ads", nome)
    os.makedirs(d, exist_ok=True)
    json.dump(cfg, open(os.path.join(d, "montaggio.json"), "w"), ensure_ascii=False, indent=1)
    print(f"\n{nome}: {T} s, cartello da {t:.2f} s")
    for fr in frasi(parole, escludi=[(g["t0"], g["t1"]) for g in grafiche] + [tuple(e) for e in lv["escludi"]],
                    max_parole=opzioni.get("max_parole", 6), max_car=opzioni.get("max_car", 34)):
        print(f"  {fr[0][1]:6.2f}  {' '.join(w for w, _, _ in fr)}")
    for g in grafiche:
        print(f"  {g['t0']:6.2f}  [GRAFICA] {g['testo']!r}")


# ---------------------------------------------------------------- A · copione 1 (V5) · «la prova sul tetto»
# hook: coppi nuovi nel sole e poi Sergio; sottotitoli bianchi bordati, parola detta in arancio, entrata dal basso;
# grafiche in pillola bianca; transizioni morbide
SCRIPT_A = ("Vivi in centro storico e i vincoli ti bloccano il fotovoltaico? Adesso puoi produrre energia con il "
            "coppo fotovoltaico Enersun. Da fuori è identico a un normale coppo in cotto, ma è realizzato in vetro "
            "temprato ultra resistente, capace di trasformare la luce del sole in energia per casa tua. Così il tetto "
            "mantiene lo stesso aspetto di sempre, senza pannelli solari a vista, ma ti aiuta a risparmiare in "
            "bolletta. E anche l'installazione è semplice: si posa sui coppi esistenti, senza forare la copertura e "
            "senza lavori invasivi. Vuoi scoprire se puoi installarlo anche sul tuo tetto? Clicca su «Scopri di più» "
            "e richiedi la tua consulenza gratuita.")
STILI_A = {  # sottotitoli «da TikTok»: bianco con bordo nero spesso, parola detta in giallo, frasi corte al centro
    "sub": dict(font=F + "Poppins-ExtraBold.ttf", size=58, colore=[255, 255, 255, 255], colore_attiva=[255, 225, 77, 255],
                contorno=[8, [0, 0, 0, 255]], y=0.71, maxw=0.82, interlinea=1.15),
    "grafica": dict(font=F + "Poppins-ExtraBold.ttf", size=68, colore=NAVY + [255], chiave=ORANGE + [255],
                    box=[255, 255, 255, 240], pad=[48, 26], radius=44, y=0.19),
}
A = [
    b(0.00, 0.90, TETTI_PULITI, 0, telefono=4, zoom=0.05),
    s(0.90, 2.25, "1021_c0ef3b0e", -0.10, **tr("fade", 0.2)),
    s(2.25, 3.65, "1021_c0ef3b0e", -0.10, punch=1.2),
    b(3.65, 5.65, COPPI, 4, zoom=0.05, **tr("smoothleft", 0.25)),
    b(5.65, 7.75, POSA1, 3, zoom=0.04),
    s(7.75, 8.90, "1021_3dc6cdd1", 7.60, punch=1.18, **tr("fade", 0.2)),
    s(8.90, 10.95, "1021_3dc6cdd1", 7.60),
    grandine(10.95, 14.15, 11.85, **tr("fadewhite", 0.2)),
    b(14.15, 15.95, SOLE_TETTI, 0, telefono=4),
    b(15.95, 17.71, LAMPADINA, 0, speed=2.0, telefono=3),
    s(17.71, 20.50, "1021_c6124387", 17.71, **tr("smoothleft", 0.25)),
    s(20.50, 22.40, "1021_c6124387", 17.71, punch=1.18),
    b(22.40, 24.50, DRONE, 0.5, telefono=4),
    b(24.50, 27.00, POSA2, 1, zoom=0.04, **tr("slideup", 0.3)),
    b(27.00, 29.50, POSA3, 4, zoom=0.04),
    b(29.50, 31.56, BORGO, 1.0, telefono=3, zoom=0.04),
    s(31.56, 33.45, "1021_1be7c503", 31.56, **tr("smoothleft", 0.25)),
    s(33.45, 34.80, "1021_1be7c503", 31.56, punch=1.22),
    s(34.80, 36.00, "1022_84441695", 34.48, telefono=4),  # finale: Sergio in campo largo sotto i portici
]
# A · vlog fatto a mano: adesivi inclinati, pennarello, linee da fumetto, cornice REC, colori caldi
ST_A = dict(fondo=[255, 255, 255, 255], colore=[20, 20, 20, 255], accento=ORANGE + [255])
EL_A = [dict(tipo="rec", t0=0.0, t1=35.9),
        dict(tipo="sticker", t0=0.35, t1=3.5, icona="pin", testo="Centro storico", y=0.50, **ST_A),
        dict(tipo="cerchio", t0=9.55, t1=10.9, cx=270, cy=870, rx=230, ry=390, colore=[255, 214, 0, 255]),
        dict(tipo="flash", t0=11.85, dur=0.22), dict(tipo="azione", t0=11.85, cx=560, cy=1080),
        dict(tipo="sticker", t0=12.62, t1=13.95, testo="ULTRA RESISTENTE", grande=True, y=0.40,
             fondo=[255, 214, 0, 255], colore=[20, 20, 20, 255], bordo=[20, 20, 20, 255]),
        dict(tipo="sticker", t0=15.1, t1=17.5, icona="sole", testo="Luce del sole", y=0.50, **ST_A),
        dict(tipo="sticker", t0=22.55, t1=24.4, icona="freccia_giu", testo="Risparmio in bolletta", y=0.50, **ST_A),
        dict(tipo="sticker", t0=26.7, t1=28.3, icona="check", testo="Sui coppi esistenti", y=0.50, **ST_A),
        dict(tipo="sticker", t0=29.8, t1=31.5, icona="check", testo="Niente lavori invasivi", y=0.50, **ST_A)]
GRADE_A = "eq=contrast=1.05:saturation=1.08:gamma_r=1.03:gamma_b=0.96"
GRA_A = [gra(5.30, 7.85, "Coppo Fotovoltaico\n[Enersun]"), gra(10.70, 12.55, "Vetro\n[temprato]"),
         gra(28.40, 29.70, "[Senza forare]\nla copertura")]

# ---------------------------------------------------------------- B · copione 2 (V6) · «il peso dei vincoli»
# hook: Sergio con le carte e push-in, domanda in grafica grande; sottotitoli in riquadro scuro con la parola detta
# in un riquadro giallo, entrata «pop»; grafiche maiuscole con parola chiave in riquadro arancio; tagli netti e flash
SCRIPT_B = ("Vorresti il fotovoltaico ma abiti in centro storico? Allora sai bene quanto possa essere complicato. Nei "
            "centri storici i pannelli tradizionali possono risultare troppo invasivi, cambiano l'estetica del tetto e "
            "spesso non si adattano alle coperture in coppo. Da oggi però puoi produrre energia senza pannelli solari "
            "a vista. Con il coppo fotovoltaico Enersun porti il fotovoltaico sul tuo tetto mantenendo l'aspetto dei "
            "coppi tradizionali. Da fuori sembra un normale coppo in cotto ma è realizzato in vetro temprato ultra "
            "resistente e trasforma la luce del sole in energia per la tua casa. Così il tetto conserva la sua "
            "estetica originale e tu inizi finalmente a ridurre il peso delle bollette. Clicca su «Scopri di più» e "
            "richiedi la tua consulenza gratuita.")
STILI_B = {  # editoriale: condensato, centrato in riquadro scuro, parola detta sottolineata
    "sub": dict(font=F + "BarlowCondensed-SemiBold.ttf", size=66, colore=[255, 255, 255, 255], box=[0, 0, 0, 150],
                radius=10, pad=[30, 14], sottolinea_attiva=[255, 206, 64, 255], y=0.72, maxw=0.80, interlinea=1.12),
    "grafica": dict(font=F + "BarlowCondensed-ExtraBold.ttf", size=112, colore=[255, 255, 255, 255],
                    chiave=[255, 206, 64, 255], box=[10, 12, 18, 200], barra=[255, 206, 64, 255], radius=2,
                    pad=[40, 18], interlinea=1.0, y=0.22),
}
B = [
    s(0.00, 2.75, "1021_d9036541", -0.10, zoom=0.08, grade=BN),
    b(2.75, 6.05, BORGO, 4.2, zoom=0.05, telefono=3, **tr("fadeblack", 0.3)),
    b(6.05, 9.10, COPPI, 6, zoom=0.05),
    b(9.10, 12.20, SOLE_TETTI, 0, telefono=4, **tr("fadeblack", 0.3)),
    b(12.20, 15.71, DRONE, 2, telefono=4),
    s(15.71, 19.95, "1021_38f98c2c", 15.71, **tr("fade", 0.6)),
    b(19.95, 23.25, TETTI_PULITI, 0, zoom=0.04, telefono=4),
    b(23.25, 26.60, POSA1, 3, zoom=0.04),
    s(26.60, 30.90, "1021_16b8bb21", 26.43),
    grandine(30.90, 34.30, 31.52),
    b(34.30, 36.00, LAMPADINA, 0, speed=2.0, telefono=3),
    b(36.00, 37.95, BORGO, 6.3, speed=0.55, **tr("fadeblack", 0.3)),
    s(37.95, 40.30, "1021_e1acdfb7", 37.70),
    b(40.30, 42.90, DRONE, 4.0, telefono=4, zoom=0.04),
    s(42.90, 44.60, "1022_84441695", 42.90, telefono=4),  # finale: Sergio in campo largo sotto i portici
]
# B · documentario: vignetta, sottopancia, barrato rosso, fascia «ultima ora», colori freddi e grana
SP_B = dict(fondo=[10, 12, 18, 230], colore=[255, 255, 255, 255], accento=[255, 206, 64, 255])
EL_B = [dict(tipo="vignetta", forza=0.7),
        dict(tipo="sottopancia", t0=3.0, t1=5.9, testo="Centro storico · vincoli", y=0.57, **SP_B),
        dict(tipo="barrato", t0=6.2, t1=10.9, testo="Pannelli tradizionali", y=0.57),
        dict(tipo="sottopancia", t0=11.3, t1=12.9, testo="L'estetica del tetto", y=0.57, **SP_B),
        dict(tipo="sottopancia", t0=22.1, t1=24.1, testo="Sul tuo tetto", y=0.57, **SP_B),
        dict(tipo="flash", t0=31.52, dur=0.15),
        dict(tipo="fascia", t0=31.52, t1=32.55, testo="ULTRA RESISTENTE", y=0.42),
        dict(tipo="sottopancia", t0=32.65, t1=35.5, testo="Dal sole all’energia", y=0.57, **SP_B),
        dict(tipo="sottopancia", t0=40.35, t1=42.2, testo="Peso delle bollette", y=0.57, **SP_B)]
GRADE_B = "eq=contrast=1.12:saturation=0.82:brightness=-0.02:gamma_b=1.04,noise=c0s=7:c0f=t+u"
GRA_B = [gra(0.15, 2.75, "Fotovoltaico in\n[centro storico]?", y=0.70), gra(18.00, 19.95, "Senza [pannelli]\na vista"),
         gra(20.10, 22.0, "Con il coppo fotovoltaico\n[Enersun]"), gra(30.40, 31.45, "Vetro\n[temprato]")]

# ---------------------------------------------------------------- C · copione 3 (V3) · «dal drone al cantiere»
# hook: volo sul centro storico, poi Sergio in strada; testo maiuscolo con ombra, parola detta in ambra, entrata
# con salita lunga; grafiche in riquadro arancio; transizioni a cerchio, zoom e tendina
SCRIPT_C = ("Vivi in centro storico e cerchi una soluzione fotovoltaica adatta al tuo tetto? Con il coppo fotovoltaico "
            "Enersun puoi trasformare il tuo tetto in una fonte di energia senza installare i pannelli fotovoltaici "
            "tradizionali. Da fuori sembra un normale coppo in cotto, ma è realizzato in vetro temprato ultra "
            "resistente, capace di trasformare la luce del sole in energia per la tua casa. Così il tetto mantiene lo "
            "stesso aspetto di sempre, mentre tu inizi a produrre energia e a ridurre il peso delle bollette. Anche "
            "l'installazione è pensata per rispettare la struttura esistente. Il sistema si posa sui coppi che hai "
            "già e si fissa senza forare il tetto. Clicca su «Scopri di più» e richiedi una consulenza gratuita e "
            "senza impegno.")
STILI_C = {  # spot TV: Anton enorme, maiuscolo, a metà schermo, due-tre parole per riga
    "sub": dict(font=F + "Anton-Regular.ttf", size=74, colore=[255, 255, 255, 255], colore_attiva=[255, 176, 59, 255],
                ombra=255, interlinea=1.05, y=0.71, maxw=0.82),
    "grafica": dict(font=F + "Anton-Regular.ttf", size=104, colore=[255, 255, 255, 255], chiave=[22, 32, 56, 255],
                    box=ORANGE + [245], pad=[44, 16], radius=6, interlinea=1.02, y=0.19),
}
C = [
    b(0.00, 1.30, DRONE, 0, telefono=4),
    s(1.30, 2.60, "1021_d1c40950", 0.00, **tr("fade", 0.2)),
    s(2.60, 4.40, "1021_d1c40950", -0.60, punch=1.12),
    b(4.40, 6.80, TETTI_PULITI, 0, zoom=0.05, telefono=4, **tr("circleopen", 0.3)),
    s(6.80, 10.40, "1021_63909f8a", 6.80),
    b(10.40, 12.66, COPPI, 8, zoom=0.05, **tr("zoomin", 0.3)),
    s(12.66, 16.60, "1021_16b8bb21", 12.37),
    grandine(16.60, 18.65, 17.00, **tr("fadewhite", 0.15)),
    b(18.65, 20.75, SOLE_TETTI, 0, telefono=4, **tr("wipeup", 0.3)),
    b(20.75, 22.90, LAMPADINA, 0, speed=2.0, telefono=3),
    s(22.90, 25.60, "1021_c6124387", 22.52, **tr("fade", 0.3)),
    s(25.60, 29.55, "1021_d3523be8", 25.60),
    s(29.55, 33.62, "1021_678016ea", 29.55, **tr("zoomin", 0.3)),
    s(33.62, 36.55, "1021_0412d589", 33.60),
    b(36.55, 38.50, POSA3, 4, zoom=0.04),
    s(38.50, 40.00, "1021_712b39be", 38.50, telefono=4),
]
# C · spot TV: barra a segmenti, badge con anello, onda d'urto e schegge, scritta che sbatte, colori saturi
BG_C = dict(fondo=ORANGE + [255], colore=[255, 255, 255, 255])
EL_C = [dict(tipo="segmenti", n=6, colore=[255, 176, 59, 255], h=9),
        dict(tipo="cartone", t0=4.45, t1=6.15, font=F + "Anton-Regular.ttf", fondo=ORANGE + [255],
             righe=[["CON IL COPPO", 120, [255, 255, 255]], ["FOTOVOLTAICO", 190, [255, 255, 255]], ["ENERSUN", 230, NAVY]]),
        dict(tipo="cartone", t0=10.35, t1=12.55, font=F + "Anton-Regular.ttf", fondo=NAVY + [255],
             righe=[["SENZA", 130, [255, 255, 255]], ["PANNELLI", 220, ORANGE], ["TRADIZIONALI", 150, [255, 255, 255]]]),
        dict(tipo="badge", t0=0.3, t1=3.4, icona="pin", testo="Centro storico", y=0.45, **BG_C),
        dict(tipo="badge", t0=7.7, t1=9.3, icona="fulmine", testo="Fonte di energia", y=0.45, **BG_C),
        dict(tipo="flash", t0=17.0, dur=0.25), dict(tipo="onda", t0=17.0, cx=560, cy=1080),
        dict(tipo="slam", t0=17.25, t1=18.6, testo="ULTRA\nRESISTENTE", y=0.36),
        dict(tipo="badge", t0=18.8, t1=21.7, icona="sole", testo="Luce del sole", y=0.45, **BG_C),
        dict(tipo="badge", t0=27.45, t1=29.3, icona="freccia_giu", testo="Peso delle bollette", y=0.45, **BG_C),
        dict(tipo="badge", t0=34.3, t1=36.5, icona="check", testo="Sui coppi che hai già", y=0.45, **BG_C)]
GRADE_C = "eq=contrast=1.08:saturation=1.22"
GRA_C = [gra(16.25, 16.95, "Vetro\n[temprato]"),
         gra(36.6, 38.4, "[Senza forare]\nil tetto")]

if __name__ == "__main__":
    costruisci("2026-10-coppo-sergio-c1", "V5", 40.3, A, SCRIPT_A, GRA_A, STILI_A,
               dict(sale=30, scala0=0.85, fade_in=0.3, max_parole=6, max_car=32),
               cart(punti=["Aspetto del coppo in cotto", "Vetro temprato", "Posa senza forare"],
                    transizione=dict(tipo="fade", dur=0.3)), EL_A, GRADE_A)
    costruisci("2026-10-coppo-sergio-c2", "V6", 48.7, B, SCRIPT_B, GRA_B, STILI_B,
               dict(sale=0, scala0=1.0, fade_in=0.45, max_parole=7, max_car=38),
               cart(fondo=[244, 239, 230, 255], logo="../../brand/enersun/logo/logo-colori.png", testo=NAVY,
                    punti=["Niente pannelli a vista", "Aspetto dei coppi tradizionali", "Consulenza gratuita"],
                    sotto="Scopri se è adatto al tuo tetto", transizione=dict(tipo="fadeblack", dur=0.35)), EL_B, GRADE_B)
    costruisci("2026-10-coppo-sergio-c3", "V3", 44.6, C, SCRIPT_C, GRA_C, STILI_C,
               dict(sale=0, scala0=1.15, fade_in=0.3, maiuscolo_sub=True, maiuscolo_gra=True, max_parole=6, max_car=28),
               cart(foto=M + "sergio/cartello_c3.png", velo_foto=0.74,
                    punti=["Per i centri storici", "Si posa sui coppi esistenti", "Senza forare il tetto"],
                    sotto="Consulenza gratuita e senza impegno", transizione=dict(tipo="fadeblack", dur=0.35)), EL_C, GRADE_C)
