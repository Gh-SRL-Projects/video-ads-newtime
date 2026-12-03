#!/usr/bin/env python3
"""Storie BVS (Belle Vetrate Scorrevoli) v1, 26/11/2026: montaggio.json + lavoro/mix.wav per le due storie.

Uso:  python3 kit/costruisci_bvs.py poco-spazio|portico-sprecato
      python3 kit/monta_locale.py ads/2026-11-bvs-<storia>/montaggio.json 9x16   (poi 4x5)

Regole BVS (prodotti/bvs-vetrate/conformita.md): vetrate, portici chiusi e fabbrica solo da riprese vere del cliente
(materiali-bvs/); AI solo per le scene con i personaggi. Dati solo da prodotti/bvs-vetrate/dati-prodotto.md.
Audio dei dialoghi: battute ElevenLabs eleven_v4 (una voce fissa per personaggio), rimesse battuta per battuta dove il
personaggio della clip Seedance inizia a parlare (kit/doppia_battute.py → lavoro/voce/cNNN.wav). Clip 105, 201, 205:
audio originale di Seedance con la voce cambiata (ElevenLabs Voice Changer) → lavoro/voce/vNNN.wav, labiale intatto.
Narratore: ElevenLabs eleven_v4 «Tommy» (m89dRj4KHNccJf6fsDYV), mai accelerato.
Musica: ElevenLabs Music v2.5 via Higgsfield (lavoro/musica.mp3). Effetti: ElevenLabs Sound Effects (lavoro/sfx/).
"""
import json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from livello_testi import allinea, frasi

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
MB = "../../materiali-bvs/"
F = "../../kit/font/"
NAVY, AZZURRO = [28, 36, 52], [51, 153, 196]
TRASCRIVI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "trascrivi.sh")   # whisper con DTW: file nome → $DOPPIA_DIR/wh/nome.json

STILI = {
    # sottotitoli piccoli e bianchi come nel riferimento rif-B, sopra la zona dei pulsanti (35% in basso)
    "sub": dict(font=F + "Poppins-SemiBold.ttf", size=48, colore=[255, 255, 255, 255], colore_attiva=[255, 255, 255, 255],
                contorno=[5, [0, 0, 0, 170]], y=0.64, y_45=0.79, maxw=0.80, interlinea=1.15),
    "grafica": dict(font=F + "Poppins-Bold.ttf", size=80, colore=[255, 255, 255, 255], chiave=AZZURRO + [255],
                    contorno=[7, [0, 0, 0, 150]], y=0.22),
}
TELEFONO = 2   # finitura anti «pelle AI» sulle clip generate


def tg(src, inn, dur, **kw):
    return dict(src=src, **{"in": inn}, dur=dur, **kw)


STORIE = {
    "poco-spazio": dict(
        nome="2026-11-bvs-poco-spazio",
        tagli=[
            tg("lavoro/clip/c111.mp4", 0.75, 6.29, telefono=TELEFONO, voce=("lavoro/voce/c111.wav", 0)),
            tg("lavoro/clip/c112.mp4", 0.0, 8.05, telefono=TELEFONO, voce=("lavoro/voce/c112.wav", 0)),
            tg("lavoro/clip/c113.mp4", 1.2, 9.84, telefono=TELEFONO, voce=("lavoro/voce/c113.wav", 0)),
            tg("lavoro/clip/c114.mp4", 0.85, 3.19, telefono=TELEFONO, voce=("lavoro/voce/c114.wav", 0)),
            tg(MB + "timelapse_ciani_9x16.mp4", 0.0, 4.3, speed=11.5, transizione=dict(tipo="fade", dur=0.3)),
            tg("lavoro/clip/c105.mp4", 1.0, 5.0, telefono=TELEFONO, voce=("lavoro/voce/v105.wav", 0, [(1.3, 4.7)]),
               originale=(4.55, 6.04, -27)),   # dopo la battuta: le risate vere della clip
            # chiusura: solo riprese vere del cliente
            tg(MB + "installazione_polverelli_drone_9x16.mp4", 43.0, 1.96, transizione=dict(tipo="fade", dur=0.3)),
            tg(MB + "installazione_polverelli_osmo_9x16.mp4", 85.0, 3.36, zoom=0.05),
            tg(MB + "fabbrica_budrio_9x16.mp4", 0.5, 1.6),
            tg(MB + "fabbrica_budrio_9x16.mp4", 22.0, 2.32),
        ],
        narratore=("lavoro/voce/narratore_B.mp3", "drone", -0.1),   # «Belle» 0,24 s dopo l'inizio del drone
        sfx=[("lavoro/sfx/tv.mp3", 0.0, 6.3, -30), ("lavoro/sfx/pioggia_portico.mp3", 0.0, 6.3, -34),
             ("lavoro/sfx/pioggia_vetri.mp3", 14.3, 13.0, -36), ("lavoro/sfx/pioggia_vetri.mp3", 31.7, 5.0, -38)],
        grafiche=[("Fino al [33%] di risparmio\nsul riscaldamento", "c113", 7.9, 3.2),
                  ("Installate in\n[una giornata]", "timelapse_ciani_9x16", 0.25, 3.8)],
        cartello=dict(punti=["Installazione in una giornata", "Su misura, dalla nostra fabbrica",
                             "Oltre 30.000 famiglie in Italia"], dur=3.8,
                      video=dict(src=MB + "installazione_polverelli_osmo_9x16.mp4", **{"in": 88.5})),
        testo=("Sabato vengono le ragazze. Sabato c'è il derby. E il portico lo usiamo per stendere. "
               "Chiudiamolo con le vetrate. Così abbiamo i muratori in casa per mesi. Si montano in una giornata. "
               "Senza opere murarie. E i permessi? Nei casi previsti non servono. D'inverno lì fuori si gela. "
               "È protetto da pioggia, vento e freddo. E si risparmia sul riscaldamento. E va bene. Chiamiamoli. "
               "Allora, la partita... Amore, qui siamo al completo. Belle Vetrate Scorrevoli. Oltre 30.000 famiglie "
               "in Italia, le hanno già scelte. Le produciamo nella nostra fabbrica, su misura per il tuo spazio. "
               "Richiedi il preventivo gratuito."),
    ),
    "portico-sprecato": dict(
        nome="2026-11-bvs-portico-sprecato",
        tagli=[
            # attacco: il primo quinto di secondo della clip rallentato, per dare spazio alla voce fuori campo
            tg("lavoro/clip/c201.mp4", 0.0, 0.8, speed=0.25, telefono=TELEFONO),
            tg("lavoro/clip/c201.mp4", 0.2, 6.8, telefono=TELEFONO, voce=("lavoro/voce/v201.wav", 0, [(2.0, 3.6), (4.7, 7.05)])),
            tg("lavoro/clip/c212.mp4", 0.45, 3.59, telefono=TELEFONO, voce=("lavoro/voce/c212.wav", 0)),
            # «Poi, una sera, siamo andati a cena da amici»: la casa vera degli amici, scurita verso sera
            tg(MB + "installazione_polverelli_drone_9x16.mp4", 43.0, 3.71, transizione=dict(tipo="fade", dur=0.3),
               grade="eq=brightness=-0.13:saturation=0.75:contrast=1.05,colorbalance=bs=0.10:bm=0.05:rs=-0.04"),
            tg("lavoro/clip/c213.mp4", 0.75, 11.29, telefono=TELEFONO, voce=("lavoro/voce/c213.wav", 0)),
            tg("lavoro/clip/c214.mp4", 0.0, 9.05, telefono=TELEFONO, voce=("lavoro/voce/c214.wav", 0)),
            tg("lavoro/clip/c205.mp4", 0.4, 3.64, telefono=TELEFONO, voce=("lavoro/voce/v205.wav", 0, [(0.4, 1.95), (2.1, 4.04)])),
            # il loro portico si chiude (timelapse vero, senza i cartelli col logo all'inizio e alla fine)
            tg(MB + "timelapse_parmigiani_9x16.mp4", 5.0, 4.3, speed=10.0, transizione=dict(tipo="fade", dur=0.3)),
            # chiusura: solo riprese vere del cliente
            tg(MB + "installazione_polverelli_osmo_9x16.mp4", 80.0, 2.47, zoom=0.05),
            tg(MB + "fabbrica_budrio_9x16.mp4", 0.5, 1.75),
            tg(MB + "fabbrica_budrio_9x16.mp4", 22.0, 3.14),
            tg(MB + "installazione_polverelli_drone_9x16.mp4", 50.0, 3.26),
        ],
        voci_extra=[("lavoro/voce/201a.wav", "c201", 0.0),     # «Ogni inverno, la stessa storia» (fuori campo)
                    ("lavoro/voce/203a.wav", "drone", 0.1)],      # «Poi, una sera, siamo andati a cena da amici»
        voce_offset={"lavoro/voce/v201.wav": 0.0},
        narratore=("lavoro/voce/narratore_B.mp3", "osmo", -0.1),
        sfx=[("lavoro/sfx/raffica.mp3", 4.5, 4.0, -22), ("lavoro/sfx/pioggia_portico.mp3", 7.6, 3.6, -27),
             ("lavoro/sfx/pioggia_portico.mp3", 11.2, 3.7, -32), ("lavoro/sfx/pioggia_vetri.mp3", 14.9, 20.3, -33),
             ("lavoro/sfx/pioggia_portico.mp3", 35.2, 3.7, -27)],
        grafiche=[("Fino al [33%] di risparmio\nsul riscaldamento", "c213", 8.0, 3.1),
                  ("Installate in\n[una giornata]", "timelapse_parmigiani_9x16", 0.25, 3.8)],
        cartello=dict(punti=["Su misura, dalla nostra fabbrica", "Vetro temperato da 10 mm",
                             "20 anni di garanzia sui vetri"], dur=3.8,
                      video=dict(src=MB + "installazione_polverelli_osmo_9x16.mp4", **{"in": 20.0})),
        testo=("Ogni inverno, la stessa storia. Ecco. Finalmente pulito. No... no, no, no. Lo ripulisci domani? "
               "Tanto domani piove di nuovo. Poi, una sera, siamo andati a cena da amici. Ma qui non entra niente? "
               "Niente. Né pioggia, né foglie. E d'inverno ci state? Sempre. E in casa spendiamo meno di riscaldamento. "
               "E noi lì fuori a spazzare. A chi vi siete rivolti? Belle Vetrate Scorrevoli. Su misura, montate in una "
               "giornata. Un altro inverno così? No. Domani li chiamo. Non passare un altro inverno così. Belle Vetrate "
               "Scorrevoli le produce nella sua fabbrica, una per una, su misura. Le hanno già scelte oltre 30.000 "
               "famiglie in Italia. Richiedi il preventivo gratuito."),
    ),
}


def leggi(src, ss=0.0, t=None):
    arg = ["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", f"{ss:.3f}"] + (["-t", f"{t:.3f}"] if t else []) + \
          ["-i", src, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(arg, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def lufs(x):
    r = subprocess.run(["ffmpeg", "-nostdin", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128",
                        "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True)
    return float(r.stderr.decode().rsplit("I:", 1)[1].split("LUFS")[0])


def a_livello(x, target, picco=None):
    """Porta x a target LUFS; con picco (dBFS) il guadagno si ferma prima che i picchi superino quel valore."""
    g = target - lufs(x)
    if picco is not None:
        g = min(g, picco - 20 * np.log10(np.abs(x).max() + 1e-9))
    return x * 10 ** (g / 20)


def comprimi(x):
    """Compressione leggera e limitatore sulla voce (niente saturazione, livello più uniforme tra le battute)."""
    r = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-af", "acompressor=threshold=-22dB:ratio=2.5:attack=6:release=120:makeup=2,"
                               "alimiter=limit=0.7:attack=3:release=50:level=false",
                        "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()[: len(x)]


def pulisci(x, tratti):
    """Tiene solo i tratti [(t0, t1)] (s) con dissolvenze di 30 ms e toglie il rumore di fondo (afftdn)."""
    m = np.zeros(len(x), np.float32); f = int(0.03 * SR)
    for a, b in tratti:
        i, j = int(a * SR), min(len(x), int(b * SR))
        m[i:j] = 1; m[i:i + f] = np.linspace(0, 1, min(f, j - i)); m[max(i, j - f):j] = np.linspace(1, 0, j - max(i, j - f))
    x = x * m[:, None]
    r = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-af", "afftdn=nr=12:nf=-50,highpass=f=90", "-f", "f32le", "-"],
                       input=x.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()[: len(x)]


def scrivi(x, out):
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", out], input=x.astype(np.float32).tobytes(), check=True)


def costruisci(chiave):
    st = STORIE[chiave]
    d = os.path.join(R, "ads", st["nome"]); os.chdir(d)
    # tempi dei tagli sul montaggio
    t, inizio, out = 0.0, {}, []
    for c in st["tagli"]:
        c = dict(c)
        nome = os.path.basename(c["src"]).replace(".mp4", "")
        if "drone" in nome: nome2 = "drone"
        elif "osmo" in nome: nome2 = "osmo"
        else: nome2 = nome
        inizio.setdefault(nome, (t, c["in"], c.get("speed", 1.0)))
        inizio.setdefault(nome2, (t, c["in"], c.get("speed", 1.0)))
        c["_t0"] = t
        t += c["dur"]
        out.append(c)
    Tc = st["cartello"]["dur"]
    T = round(t + Tc, 3)
    n = int(T * SR)
    pos = lambda x: np.pad(x, ((0, 0), (0, 0)))
    # --- voce: dialoghi (pezzi allineati alla clip), voci fuori campo, narratore
    voce = np.zeros((n, 2), np.float32)
    def metti(x, at, buf):
        s = int(at * SR)
        if s < 0: x, s = x[-s:], 0
        x = x[: n - s]; buf[s:s + len(x)] += x
    for c in out:
        if c.get("voce"):
            f, tratti = c["voce"][0], (c["voce"][2] if len(c["voce"]) > 2 else None)
            # la traccia è sul tempo della clip: inizio del taglio meno il punto d'ingresso nella clip
            x = leggi(f)
            if tratti:
                x = pulisci(x, tratti)
            x = a_livello(x, -18, picco=-3)
            at = c["_t0"] - c["in"] + st.get("voce_offset", {}).get(f, 0.0)
            # solo la parte che cade dentro questa clip e un po' dopo (le battute possono finire sul taglio seguente)
            metti(x, at, voce)
    for f, rif, dt in st.get("voci_extra", []):
        t0, _, _ = inizio[rif]
        metti(a_livello(leggi(f), -18, picco=-3), t0 + dt, voce)
    f, rif, dt = st["narratore"]
    t_nar = inizio[rif][0] + dt
    nar = a_livello(leggi(f), -16.5, picco=-2)
    metti(nar, t_nar, voce)
    for c in out:   # suoni originali della clip (risate), solo dove non ci sono parole
        if c.get("originale"):
            a, b, db = c["originale"]
            x = leggi(c["src"], a, b - a)
            k = int(0.25 * SR); x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]
            metti(a_livello(x, db, picco=-8), c["_t0"] - c["in"] + a, voce)
    voce = comprimi(voce)
    # --- effetti
    eff = np.zeros((n, 2), np.float32)
    for f, at, dur, db in st["sfx"]:
        x = leggi(f)
        while len(x) < dur * SR: x = np.concatenate([x, x])
        x = x[: int(dur * SR)].copy()
        k = min(len(x) // 3, int(0.4 * SR)); x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]
        metti(a_livello(x, db, picco=-10), at, eff)
    # --- musica sotto, con ducking sulla voce; sale un poco sul finale
    mus = leggi("lavoro/musica.mp3", 0, T)
    mus = np.pad(mus, ((0, max(0, n - len(mus))), (0, 0)))[:n]
    mus = a_livello(mus, -25)
    hop = SR // 100
    env = np.sqrt(np.add.reduceat(voce.mean(1) ** 2, np.arange(0, n, hop)) / hop + 1e-12)
    target = np.where(20 * np.log10(env) > -40, 10 ** (-6 / 20), 1.0)
    g, cur = np.empty_like(target), 1.0
    aa, ar = 1 - np.exp(-0.01 / 0.05), 1 - np.exp(-0.01 / 0.35)
    for k, tg_ in enumerate(target):
        cur += (tg_ - cur) * (aa if tg_ < cur else ar); g[k] = cur
    mus *= np.repeat(g, hop)[:n, None]
    f0 = int((T - Tc - 0.5) * SR); mus[f0:] *= 10 ** (3 / 20)           # finale un po' più pieno
    f1 = int((T - 1.2) * SR); mus[f1:] *= np.linspace(1, 0, n - f1)[:, None]
    mix = voce + eff + mus
    p = np.abs(mix).max()
    if p > 10 ** (-1.5 / 20):   # margine per il -14 LUFS finale: niente saturazione nel file di mix
        mix *= 10 ** (-1.5 / 20) / p
    os.makedirs("lavoro", exist_ok=True)
    scrivi(mix, "lavoro/mix.wav"); scrivi(voce, "lavoro/voce_totale.wav")
    print(f"mix: voce {lufs(voce):.1f} LUFS, effetti {lufs(eff):.1f}, musica {lufs(mus):.1f}, "
          f"totale {lufs(mix):.1f}, picco {20 * np.log10(np.abs(mix).max()):.1f} dBFS, durata {T:.2f} s")
    # --- sottotitoli: Whisper con DTW sulla sola voce, allineato al testo esatto
    nome_wh = f"bvs_{chiave}"
    subprocess.run([TRASCRIVI, os.path.abspath("lavoro/voce_totale.wav"), nome_wh], capture_output=True, check=True,
                   env={**os.environ, "DOPPIA_DIR": os.path.abspath("lavoro")})
    wj = json.load(open(os.path.join("lavoro", "wh", nome_wh + ".json")))
    pw = []   # parole intere: i pezzi senza spazio iniziale (es. « ch» + «iamo») si attaccano alla parola prima
    for s in wj["transcription"]:
        for tk in s["tokens"]:
            x = tk["text"]
            if not x.strip() or x.strip().startswith("[_"):
                continue
            if x.startswith(" ") or not pw:
                pw.append([x.strip(), tk["t_dtw"] / 100])
            else:
                pw[-1][0] += x.strip()
    pw = [tuple(p) for p in pw]
    parole = allinea(st["testo"], pw)
    # grafiche: tempo relativo alla clip di riferimento
    gra = []
    for testo, rif, dt, dur in st["grafiche"]:
        t0 = inizio[rif][0] + dt
        gra.append(dict(t0=round(t0, 2), t1=round(t0 + dur, 2), testo=testo))
    escludi = []   # sottotitoli sempre, anche sotto le scritte e sul cartello (richiesta utente 26/11)
    lv = dict(parole=[[w, round(a, 3), round(e, 3)] for w, a, e in parole], grafiche=[], stili=STILI, escludi=escludi,
              opzioni=dict(sale=18, scala0=0.97, fade_in=0.2, max_parole=6, max_car=34, min_parole=1))
    testi = [dict(t0=g_["t0"], t1=g_["t1"], testo=g_["testo"], stile="grafica", fade=0.4) for g_ in gra]
    tagli = []
    for c in out:
        c = {k: v for k, v in c.items() if not k.startswith("_") and k not in ("voce", "originale")}
        tagli.append(c)
    cart = dict(fondo=NAVY + [255], logo="../../brand/bvs/logo/logo_bvs_bianco.png", larghezza_logo=0.60, y_logo=0.15,
                font=F + "Poppins-SemiBold.ttf", font_bold=F + "Poppins-Bold.ttf", size_punti=46, size_bottone=48,
                accento=AZZURRO + [255], testo=[255, 255, 255, 255], bottone="Richiedi il preventivo gratuito",
                freccia=False, transizione=dict(tipo="fade", dur=0.4), **st["cartello"])
    cart["video"] = dict(cart["video"], sfocatura=9, scurisci=0.1, velo=0.72)
    cfg = dict(uscita=f"video/{st['nome']}_v1", grade="eq=contrast=1.04:saturation=1.04", tagli=tagli,
               stili={"grafica": dict(font=F + "Poppins-Bold.ttf", size=64, colore=[255, 255, 255, 255],
                                      accento=AZZURRO + [255], contorno=[6, [0, 0, 0, 160]], ombra=150, y=0.2,
                                      maxw=0.84, interlinea=1.12, sale=24)},
               testi=testi, cartello=cart, livello=lv, audio=dict(mix="lavoro/mix.wav"))
    json.dump(cfg, open("montaggio.json", "w"), ensure_ascii=False, indent=1)
    print(f"\n{st['nome']}: {T} s · narratore da {t_nar:.2f} s · sottotitoli:")
    for fr in frasi(parole, escludi=[], max_parole=6, max_car=34, min_parole=1):
        print(f"  {fr[0][1]:6.2f}  {' '.join(w for w, _, _ in fr)}")
    for g_ in gra:
        print(f"  grafica {g_['t0']}-{g_['t1']}: {g_['testo']!r}")


if __name__ == "__main__":
    costruisci(sys.argv[1])
