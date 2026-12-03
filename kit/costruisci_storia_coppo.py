#!/usr/bin/env python3
"""Storia «Matteo ed Elena» (coppo Enersun), v1 03/12/2026: montaggio.json + lavoro/mix.wav.

Uso:  python3 kit/costruisci_storia_coppo.py
      python3 kit/monta_locale.py ads/2026-12-coppo-storia-matteo-elena/montaggio.json 9x16   (poi 4x5)

- Clip AI: Seedance 2.5 (lavoro/clip/). Riprese vere del cliente tagliate in lavoro/riprese/. Il coppo non è mai AI.
- Voci: battute Higgsfield TTS (Matteo «Andre», Elena «Gia») in lavoro/voce/, rimesse sopra le clip frase per frase:
  ogni frase della battuta (separata dalle pause) è spostata della mediana degli scarti parola per parola fra Whisper
  della battuta e Whisper della clip; se due frasi si accavallano la prima è accelerata un poco (atempo ≤ 1,25).
  Le frasi fuori campo seguono lo scarto della frase vicina.
- Scena 8: la landing vera (Chrome headless, 03/12/2026), solo titolo e scheda «Non si vede» (scelta dell'utente:
  la scheda «Si installa senza permessi» non si mostra, regola del funnel sui permessi).
- Musica: Mixkit #235 (Mixkit Stock Music Free License), scelta dell'utente al posto di una musica generata.
- Ambiente: audio originale delle clip senza dialogo (C03c esclusa: borbottio).
- Chiusura senza voce: «SCOPRI DI PIÙ» sullo zoom out, poi logo (regola del brief).
"""
import json, os, re, subprocess, sys, difflib, statistics
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from livello_testi import allinea, frasi
from costruisci_bvs import leggi, lufs, a_livello, comprimi, scrivi, SR

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(R, "ads", "2026-12-coppo-storia-matteo-elena")
F = "../../kit/font/"
NAVY, ARANCIO = [14, 42, 71], [247, 92, 3]
TRASCRIVI = os.path.join(R, "kit", "trascrivi.sh")
WH = os.path.join(AD, "lavoro", "wh")       # json di Whisper (clip e battute)
TELEFONO = 2


def tg(src, inn, dur, **kw):
    return dict(src=src, **{"in": inn}, dur=dur, **kw)


# tagli in ordine; "voci": battute rimesse sulla clip (allineate), "fc": battute fuori campo (at = s dall'inizio del taglio)
TAGLI = [
    tg("lavoro/riprese/R01_alba.mp4", 0.0, 2.3),
    tg("lavoro/clip/C02.mp4", 2.1, 2.9, telefono=TELEFONO, voci=["V01_matteo"]),
    tg("lavoro/clip/C03a.mp4", 0.5, 1.3, telefono=TELEFONO, amb=-33, fc=[("V03_matteo", 0.25)]),
    tg("lavoro/clip/C03b.mp4", 0.5, 1.3, telefono=TELEFONO, amb=-33),
    tg("lavoro/clip/C03c.mp4", 0.5, 1.3, telefono=TELEFONO),
    tg("lavoro/clip/C03d.mp4", 0.5, 1.3, telefono=TELEFONO, amb=-33),
    tg("lavoro/clip/C04a.mp4", 0.3, 3.3, telefono=TELEFONO, amb=-36, fc=[("V04_matteo", 0.2)]),
    tg("lavoro/clip/C04b.mp4", 0.3, 3.6, telefono=TELEFONO, amb=-36),
    tg("lavoro/clip/C05.mp4", 0.15, 7.85, telefono=TELEFONO, voci=["V05_matteo"]),
    tg("lavoro/clip/C06.mp4", 0.45, 3.5, telefono=TELEFONO, voci=["V06_elena"]),
    tg("lavoro/clip/C07.mp4", 1.0, 4.0, telefono=TELEFONO, voci=["V07a_elena", "V07b_matteo"]),
    tg("lavoro/landing/landing_scroll.mp4", 0.0, 2.4, fc=[("V08_elena", 0.25)]),
    tg("lavoro/clip/C09.mp4", 0.4, 6.5, telefono=TELEFONO, voci=["V09_matteo"]),
    tg("lavoro/clip/C10.mp4", 0.35, 1.85, telefono=TELEFONO, voci=["V10a_elena", "V10b_matteo"]),
    tg("lavoro/clip/C11a.mp4", 0.0, 2.15, telefono=TELEFONO, voci=["V11_matteo"]),
    tg("lavoro/riprese/R11b_curva.mp4", 0.0, 3.6),
    tg("lavoro/riprese/R12_superficie.mp4", 0.0, 3.9, fc=[("V12_matteo", 0.3)]),
    tg("lavoro/riprese/R13a_posa.mp4", 0.0, 3.0, fc=[("V13_matteo", 0.1)]),
    tg("lavoro/riprese/R13b_fila.mp4", 0.0, 3.0),
    tg("lavoro/clip/C14.mp4", 0.3, 6.7, telefono=TELEFONO, voci=["V14_elena"]),
    tg("lavoro/riprese/R15_zoomout.mp4", 0.0, 4.0, transizione=dict(tipo="fade", dur=0.4)),
    tg("lavoro/landing/chiusura_logo.mp4", 0.0, 3.0, transizione=dict(tipo="fade", dur=0.5)),
]

# testo esatto per i sottotitoli (a schermo «Enersun»; la voce dice «Enersan»)
TESTO = ("Sono Matteo, ho 50 anni e vivo in centro storico con mia moglie Elena. "
         "Sono anni che vediamo le bollette aumentare, mese dopo mese. "
         "Ci siamo informati sul fotovoltaico, ma sul nostro tetto i pannelli tradizionali non si possono installare. "
         "Per via dei vincoli paesaggistici ci hanno sempre detto di no. E quindi, niente. Noi restavamo bloccati. "
         "Matteo, di questo passo altro che vacanza... "
         "Ancora così alte... Aspetta, aspetta. Guarda qua. "
         "Che cos'è? "
         "Il coppo fotovoltaico! È pensato anche per i centri storici, senza i classici pannelli sul tetto. "
         "Davvero? Sì! "
         "Il Coppo Fotovoltaico Enersun è un coppo curvo, fatto in vetro temprato. "
         "Ha la stessa estetica del coppo in cotto... "
         "ma produce energia per casa nostra e ci aiuta a ridurre il peso delle bollette. "
         "Sì, siamo proprio contenti. Finalmente abbiamo trovato una soluzione adatta alla nostra casa.")

STILI = {
    "sub": dict(font=F + "Poppins-SemiBold.ttf", size=50, colore=[255, 255, 255, 255], colore_attiva=[255, 255, 255, 255],
                contorno=[5, [0, 0, 0, 170]], y=0.66, y_45=0.80, maxw=0.80, interlinea=1.15),
    # il livello animato vuole anche uno stile «grafica» (qui le grafiche sono testi del montatore)
    "grafica": dict(font=F + "Poppins-Bold.ttf", size=72, colore=[255, 255, 255, 255], chiave=ARANCIO + [255],
                    contorno=[6, [0, 0, 0, 150]], y=0.2),
}
STILI_TESTI = {
    "grafica": dict(font=F + "Poppins-Bold.ttf", size=72, colore=[255, 255, 255, 255], accento=ARANCIO + [255],
                    contorno=[6, [0, 0, 0, 150]], ombra=150, y=0.2, maxw=0.84, interlinea=1.12, sale=24),
    "cta": dict(font=F + "Poppins-ExtraBold.ttf", size=92, colore=[255, 255, 255, 255], accento=ARANCIO + [255],
                contorno=[7, [0, 0, 0, 140]], ombra=170, y=0.5, maxw=0.84, interlinea=1.1, sale=0),
}


# ---------- Whisper
def whisper(src, nome):
    j = os.path.join(WH, nome + ".json")
    if not os.path.exists(j):
        subprocess.run(["zsh", TRASCRIVI, os.path.abspath(src), nome], capture_output=True, check=True,
                       env={**os.environ, "DOPPIA_DIR": os.path.join(AD, "lavoro")})
    out = []
    for s in json.load(open(j))["transcription"]:
        for t in s["tokens"]:
            x = t["text"]
            if x.startswith("[_") or not x.strip():
                continue
            if x.startswith(" ") or not out:
                out.append([x.strip(), t["t_dtw"] / 100])
            else:
                out[-1][0] += x.strip()
    norm = lambda w: re.sub(r"[^a-zàèéìòù0-9]", "", w.lower())
    return [(norm(w), t) for w, t in out if norm(w)]


def segmenti(x, gap=0.16, soglia=-38):
    """Frasi della battuta separate dalle pause: [(t0, t1)] in secondi."""
    hop = SR // 100
    m = x.mean(1)
    e = 20 * np.log10(np.sqrt(np.add.reduceat(m ** 2, np.arange(0, len(m), hop)) / hop) + 1e-9)
    on = e > (e.max() + soglia)
    seg, i, n = [], 0, len(on)
    while i < n:
        if on[i]:
            j = i
            while j < n and on[j]:
                j += 1
            seg.append([i / 100, j / 100]); i = j
        else:
            i += 1
    out = []
    for a, b in seg:
        if out and a - out[-1][1] < gap:
            out[-1][1] = b
        else:
            out.append([a, b])
    return [(max(0, a - 0.03), b + 0.05) for a, b in out if b - a > 0.08]


def atempo(x, r):
    p = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-af", f"atempo={r:.4f}", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(),
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).reshape(-1, 2).copy()


def fade(x, ms=12):
    k = min(len(x) // 2, int(ms / 1000 * SR))
    x = x.copy(); x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]
    return x


def costruisci():
    os.chdir(AD)
    os.makedirs(WH, exist_ok=True)
    t = 0.0
    for c in TAGLI:
        c["_t0"] = t
        nxt = TAGLI.index(c) + 1
        t += c["dur"]
    # le transizioni xfade accorciano il montaggio: il montatore somma le durate e sovrappone, quindi
    # i tempi «_t0» restano quelli della somma (la dissolvenza parte dalla fine del taglio precedente)
    T = round(t, 3)
    n = int(T * SR)
    voce = np.zeros((n, 2), np.float32)
    pezzi = []   # (inizio sul montaggio, audio) per controllo sovrapposizioni

    def metti(x, at, buf):
        s = int(round(at * SR))
        if s < 0:
            x, s = x[-s:], 0
        x = x[: n - s]; buf[s:s + len(x)] += x

    # --- battute sulle clip (allineate frase per frase)
    for c in TAGLI:
        if not c.get("voci"):
            continue
        nome_clip = os.path.basename(c["src"]).replace(".mp4", "")
        Wc = whisper(c["src"], "clip_" + nome_clip)
        for v in c["voci"]:
            f = f"lavoro/voce/{v}.mp3"
            x = a_livello(leggi(f), -18, picco=-3)
            Wv = whisper(f, "voce_" + v)
            m = difflib.SequenceMatcher(None, [w for w, _ in Wv], [w for w, _ in Wc], autojunk=False)
            coppie = [(Wv[b.a + k][1], Wc[b.b + k][1]) for b in m.get_matching_blocks() for k in range(b.size)]
            segs = segmenti(x)
            off = []
            for a, b in segs:
                dd = [tc - tv for tv, tc in coppie if a - 0.05 <= tv <= b]
                off.append(statistics.median(dd) if dd else None)
            # frasi senza corrispondenza: scarto della vicina
            for k in range(len(off)):
                if off[k] is None:
                    vic = [o for o in off[k + 1:] + off[:k][::-1] if o is not None]
                    off[k] = vic[0] if vic else 0.0
            base = c["_t0"] - c["in"]
            pos = [base + a + o for (a, _), o in zip(segs, off)]
            for k, ((a, b), p) in enumerate(zip(segs, pos)):
                pz = x[int(a * SR):int(b * SR)]
                if k + 1 < len(segs):
                    spazio = pos[k + 1] - p - 0.04
                    if len(pz) / SR > spazio:
                        r = min(1.25, (len(pz) / SR) / max(spazio, 0.05))
                        pz = atempo(pz, r)
                        if len(pz) / SR > spazio:   # ancora lunga: sposto avanti la frase dopo
                            pos[k + 1] = p + len(pz) / SR + 0.04
                metti(fade(pz), p, voce)
                pezzi.append((p, len(pz) / SR, v))
            print(f"  {v:12s} su {nome_clip}: " + ", ".join(f"{p:.2f}({o:+.2f})" for p, o in zip(pos, off)))
    # --- battute fuori campo
    for c in TAGLI:
        for v, dt in c.get("fc", []):
            x = a_livello(leggi(f"lavoro/voce/{v}.mp3"), -18, picco=-3)
            metti(x, c["_t0"] + dt, voce)
            pezzi.append((c["_t0"] + dt, len(x) / SR, v))
            print(f"  {v:12s} fuori campo da {c['_t0'] + dt:.2f}")
    pezzi.sort()
    for (a, d, v), (b, _, w) in zip(pezzi, pezzi[1:]):
        if a + d > b + 0.15:
            print(f"  ATTENZIONE: {v} finisce a {a + d:.2f}, {w} parte a {b:.2f}")
    voce = comprimi(voce)
    # --- ambiente dalle clip senza dialogo
    amb = np.zeros((n, 2), np.float32)
    for c in TAGLI:
        if c.get("amb") is not None:
            x = leggi(c["src"], c["in"], c["dur"] + 0.3)
            k = int(0.15 * SR); x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]
            metti(a_livello(x, c["amb"], picco=-14), c["_t0"], amb)
    # --- musica Mixkit #235 con ducking; sale sul finale senza voce
    mus = leggi("../../materiali/musica/mixkit/mk_235.mp3", 0, T)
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
    t_fin = TAGLI[-2]["_t0"]
    f0 = int((t_fin - 0.3) * SR); mus[f0:] *= 10 ** (4 / 20)
    f1 = int((T - 1.5) * SR); mus[f1:] *= np.linspace(1, 0, n - f1)[:, None]
    mix = voce + amb + mus
    p = np.abs(mix).max()
    if p > 10 ** (-1.5 / 20):
        mix *= 10 ** (-1.5 / 20) / p
    scrivi(mix, "lavoro/mix.wav"); scrivi(voce, "lavoro/voce_totale.wav")
    print(f"mix: voce {lufs(voce):.1f} LUFS, ambiente {lufs(amb):.1f}, musica {lufs(mus):.1f}, totale {lufs(mix):.1f}, "
          f"picco {20 * np.log10(np.abs(mix).max()):.1f} dBFS, durata {T:.2f} s")
    # --- sottotitoli: Whisper DTW sulla voce montata, allineato al testo esatto
    pw = whisper("lavoro/voce_totale.wav", "voce_totale_v1")
    os.remove(os.path.join(WH, "voce_totale_v1.json"))   # si rifà a ogni costruzione
    parole = allinea(TESTO, pw)
    t_r11 = next(c["_t0"] for c in TAGLI if "R11b" in c["src"])
    t_cta = TAGLI[-2]["_t0"]
    testi = [dict(t0=round(t_r11 + 0.2, 2), t1=round(t_r11 + 3.4, 2), testo="Coppo Fotovoltaico\n[Enersun]",
                  stile="grafica", fade=0.4),
             dict(t0=round(t_cta + 0.6, 2), t1=round(T - 3.0 + 0.3, 2), testo="SCOPRI [DI PIÙ]", stile="cta", fade=0.5)]
    lv = dict(parole=[[w, round(a, 3), round(e, 3)] for w, a, e in parole], grafiche=[], stili=STILI, escludi=[],
              opzioni=dict(sale=18, scala0=0.97, fade_in=0.2, max_parole=6, max_car=34, min_parole=1))
    tagli = [{k: v for k, v in c.items() if not k.startswith("_") and k not in ("voci", "fc", "amb")} for c in TAGLI]
    cfg = dict(uscita="video/2026-12-coppo-storia-matteo-elena_v1", grade="eq=contrast=1.04:saturation=1.03",
               tagli=tagli, stili=STILI_TESTI, testi=testi, livello=lv, audio=dict(mix="lavoro/mix.wav"))
    json.dump(cfg, open("montaggio.json", "w"), ensure_ascii=False, indent=1)
    print(f"\n{T} s · sottotitoli:")
    for fr in frasi(parole, escludi=[], max_parole=6, max_car=34, min_parole=1):
        print(f"  {fr[0][1]:6.2f}  {' '.join(w for w, _, _ in fr)}")


def landing():
    """Scena 8: titolo e scheda «Non si vede» della landing vera, con un lento avvicinamento."""
    full = Image.open(os.path.join(AD, "lavoro/landing/landing_full.png")).convert("RGB")
    im = np.asarray(full.resize((1080, round(full.height * 1080 / full.width)), Image.LANCZOS))
    y0 = round(1940 * 1080 / 1170)
    sez, testa = Image.fromarray(im[y0 + 60:y0 + 1000]), im[0:115]

    def frame(z):
        tela = np.empty((1920, 1080, 3), np.uint8); tela[:] = (247, 247, 247)
        w, h = round(1080 * z), round(sez.height * z)
        s = np.asarray(sez.resize((w, h), Image.LANCZOS)); x = (w - 1080) // 2
        top = (1920 - h) // 2 - 230;   # più in alto: sotto resta il posto per il sottotitolo
        tela[top:top + h] = s[:, x:x + 1080]; tela[:115] = testa
        return tela
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920",
                          "-r", "30", "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16",
                          os.path.join(AD, "lavoro/landing/landing_scroll.mp4")], stdin=subprocess.PIPE)
    N = 78
    for k in range(N):
        u = k / (N - 1); e = u * u * (3 - 2 * u); p.stdin.write(frame(1.07 + 0.06 * e).tobytes())
    p.stdin.close(); p.wait()


def chiusura():
    """Cartello finale: fondo blu notte, logo Enersun bianco centrato che si avvicina piano."""
    lg = Image.open(os.path.join(R, "brand/enersun/logo/logo-bianco.png")).convert("RGBA")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920",
                          "-r", "30", "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16",
                          os.path.join(AD, "lavoro/landing/chiusura_logo.mp4")], stdin=subprocess.PIPE)
    N = 105
    for k in range(N):
        u = k / (N - 1)
        tela = Image.new("RGBA", (1080, 1920), tuple(NAVY) + (255,))
        lw = int(1080 * (0.58 + 0.04 * u))
        l2 = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
        tela.alpha_composite(l2, ((1080 - lw) // 2, int(1920 * 0.5 - l2.height / 2)))
        p.stdin.write(np.asarray(tela.convert("RGB")).tobytes())
    p.stdin.close(); p.wait()


if __name__ == "__main__":
    if "--grafica" in sys.argv:
        landing(); chiusura()
    costruisci()
