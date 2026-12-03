#!/usr/bin/env python3
"""Allinea il labiale di una clip generata alla voce continua del finale, senza toccare l'audio.

Seedance 2.5 riceve la battuta come riferimento ma la ripronuncia un po' più lenta (10-20%). Qui si
trascrivono con Whisper la clip e la battuta originale, si appaiano le parole e si ricampiona il tempo del
video a tratti lineari (setpts), in modo che ogni parola della clip cada dove cade nella battuta.
Il risultato parte all'inizio della battuta: nel montaggio vale tempo nella clip = tempo del finale - inizio.

Uso: python3 allinea_labiale.py N1 [N2 ...]   (cartella materiali/sergio/nuovi)
Scrive clip/<nome>w.mp4 e aggiorna sync.json con <nome>w → inizio della battuta.
"""
import csv, difflib, glob, json, os, re, subprocess, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = os.path.join(R, "materiali/sergio/nuovi")
MODELLO = os.path.expanduser("~/.cache/whisper/ggml-large-v3-turbo.bin")
TMP = "/tmp/claude-501"


def parole(src):
    wav = os.path.join(TMP, "al.wav")
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", src, "-ar", "16000", "-ac", "1", wav], check=True)
    subprocess.run(["whisper-cli", "-m", MODELLO, "-l", "it", "-ml", "1", "-sow", "-ocsv", "-of", os.path.join(TMP, "al"),
                    "-np", "-f", wav], capture_output=True, check=True)
    out = []
    for r in csv.DictReader(open(os.path.join(TMP, "al.csv"))):
        w = re.sub(r"[^a-zàèéìòù]", "", r["text"].lower())
        if w:
            out.append((w, int(r["start"]) / 1000, int(r["end"]) / 1000))
    return out


def spettro(src):
    """Bande log-mel (24) a 100 fotogrammi/s, normalizzate per banda."""
    import numpy as np
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "16000",
                                      "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    win, hop = 400, 160
    n = (len(x) - win) // hop
    fr = np.stack([x[i * hop:i * hop + win] * np.hanning(win) for i in range(n)])
    sp = np.abs(np.fft.rfft(fr, axis=1)) ** 2
    f = np.fft.rfftfreq(win, 1 / 16000)
    bordi = np.geomspace(80, 7000, 25)
    B = np.stack([sp[:, (f >= bordi[k]) & (f < bordi[k + 1])].sum(1) for k in range(24)], 1)
    B = np.log(B + 1e-8)
    B = (B - B.mean(0)) / (B.std(0) + 1e-6)
    en = np.log(sp.sum(1) + 1e-8)
    return B, en


def mappa_dtw(clip, rif):
    """Allineamento DTW tra lo spettro della voce nella clip e quello della battuta: mappa tempo clip → tempo battuta,
    levigata e con velocità limitata (0,6x-1,8x), espressa a tratti ogni 0,2 s per setpts."""
    import numpy as np
    A, ea = spettro(clip)
    R, er = spettro(rif)
    # solo il tratto parlato della clip (+0,3 s), il resto segue a velocità normale
    voce = np.where(ea > ea.max() - 35)[0]
    a0, a1 = max(0, voce[0] - 30), min(len(A), voce[-1] + 30)
    A = A[a0:a1]
    D = ((A[:, None, :] - R[None, :, :]) ** 2).sum(2)
    n, m = D.shape
    C = np.full((n + 1, m + 1), np.inf); C[0, 0] = 0
    for i in range(1, n + 1):
        Ci, Cp, Di = C[i], C[i - 1], D[i - 1]
        for j in range(1, m + 1):
            Ci[j] = Di[j - 1] + min(Cp[j - 1], Cp[j], Ci[j - 1])
    i, j, path = n, m, []
    while i > 0 and j > 0:
        path.append((i - 1, j - 1))
        k = np.argmin([C[i - 1, j - 1], C[i - 1, j], C[i, j - 1]])
        i, j = (i - 1, j - 1) if k == 0 else (i - 1, j) if k == 1 else (i, j - 1)
    path = np.array(path[::-1], float)
    tc, tr = (path[:, 0] + a0) / 100, path[:, 1] / 100
    # una sola corrispondenza per istante della clip, levigata
    uc = np.unique(tc); ur = np.array([tr[tc == u].mean() for u in uc])
    k = 15
    ur = np.convolve(np.pad(ur, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), "valid")
    xs = np.arange(uc[0], uc[-1], 0.2)
    ys = np.interp(xs, uc, ur)
    for q in range(1, len(ys)):   # velocità tra 0,6x e 1,8x
        ys[q] = ys[q - 1] + min(max(ys[q] - ys[q - 1], 0.2 / 1.8), 0.2 / 0.6)
    pts = [(0.0, max(0.0, ys[0] - xs[0]))] + list(zip(xs, ys))
    expr = f"({pts[-1][1]:.4f}+(T-{pts[-1][0]:.4f}))"
    for q in range(len(pts) - 2, -1, -1):
        (c0, r0), (c1, r1) = pts[q], pts[q + 1]
        if c1 <= c0:
            continue
        expr = f"if(lt(T,{c1:.4f}),{r0:.4f}+(T-{c0:.4f})*{(r1 - r0) / (c1 - c0):.5f},{expr})"
    v = [(pts[q + 1][0] - pts[q][0]) / max(1e-6, pts[q + 1][1] - pts[q][1]) for q in range(1, len(pts) - 1)]
    print(f"   DTW: {len(pts)} punti, velocità tra {min(v):.2f}x e {max(v):.2f}x")
    return expr, pts


def verifica(clip, rif, pts, nome):
    """Audio della clip deformato con la stessa mappa del video (campione per campione), confrontato con la battuta
    a finestre di 0,6 s: stampa lo scarto residuo in ms (positivo = video in ritardo)."""
    import numpy as np
    def audio(src):
        return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "8000",
                                             "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    a, r = audio(clip), audio(rif)
    pc, pr = np.array([p[0] for p in pts]), np.array([p[1] for p in pts])
    tr = np.arange(len(r)) / 8000
    tc = np.interp(tr, pr, pc)                     # mappa inversa: tempo battuta → tempo clip
    w = np.interp(tc * 8000, np.arange(len(a)), a)
    def env(x):
        n = len(x) // 80; return np.log(np.sqrt((x[:n * 80].reshape(n, 80) ** 2).mean(1)) + 1e-7)
    W, R = env(w), env(r)
    out = []
    for s0 in np.arange(0.2, len(R) / 100 - 0.6, 0.5):
        i = int(s0 * 100); seg = W[i:i + 60]; best = (-9, 0)
        for lag in range(-35, 36):
            j = i + lag
            if j < 0 or j + 60 > len(R):
                continue
            c = np.corrcoef(seg, R[j:j + 60])[0, 1]
            if c > best[0]:
                best = (c, lag)
        out.append(f"{s0:.1f}s:{-best[1] * 10:+d}ms(r{best[0]:.2f})")
    print("   verifica:", " ".join(out))


def allinea(nome):
    """nome = «N10» (battuta N10_*.wav) oppure «N11@C5»: clip N11 allineata alla battuta C5_*.wav → N11_C5w.mp4."""
    clip_n, _, rif_n = nome.partition("@")
    clip = os.path.join(N, "clip", clip_n + ".mp4")
    rif = glob.glob(os.path.join(N, "audio", (rif_n or clip_n) + "_*.wav"))[0]
    nome = clip_n + ("_" + rif_n if rif_n else "")
    inizio = float(os.path.basename(rif)[:-4].split("_")[2])
    pc, pr = parole(clip), parole(rif)
    sm = difflib.SequenceMatcher(None, [w for w, _, _ in pc], [w for w, _, _ in pr], autojunk=False)
    ancore = []
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            ancore.append((pc[blk.a + k][1], pr[blk.b + k][1]))
    # fine dell'ultima parola appaiata, poi velocità normale
    ultimo_c = next((pc[b.a + b.size - 1][2] for b in reversed(sm.get_matching_blocks()) if b.size), None)
    ultimo_r = next((pr[b.b + b.size - 1][2] for b in reversed(sm.get_matching_blocks()) if b.size), None)
    if ultimo_c:
        ancore.append((ultimo_c, ultimo_r))
    # una sola velocità per clip (retta ai minimi quadrati sulle parole): niente scatti nel movimento.
    # La prima parola di Whisper è spesso anticipata, quindi non entra nella stima.
    import numpy as np
    usa = sorted(ancore)[1:] if len(ancore) > 3 else sorted(ancore)
    c = np.array([x for x, _ in usa]); r = np.array([y for _, y in usa])
    k, q = np.polyfit(c, r, 1)
    res = r - (k * c + q)
    print(f"{nome}: {len(ancore)} parole appaiate, velocità {1 / k:.2f}x, scarto {q:+.2f}s, "
          f"errore residuo medio {np.abs(res).mean() * 1000:.0f} ms, massimo {np.abs(res).max() * 1000:.0f} ms")
    expr = f"({q:.4f}+T*{k:.5f})"
    pts = [(0.0, q), (10.0, q + 10 * k)]
    if TRATTI and (np.abs(res).mean() > 0.12 or "--forza" in sys.argv):
        # parlato non uniforme: pochi tratti lineari (ancore distanti almeno 0,9 s), velocità tra 0,75x e 1,5x
        a = [sorted(ancore)[0]]
        for c_, r_ in sorted(ancore)[1:]:
            if c_ - a[-1][0] >= (0.7 if "--forza" in sys.argv else 0.9):
                a.append((c_, r_))
        a[0] = (0.0, max(0.0, a[0][1] - a[0][0]))
        b = [a[0]]
        for c_, r_ in a[1:]:
            pend = (r_ - b[-1][1]) / (c_ - b[-1][0])
            pend = min(max(pend, 1 / VMAX), 1 / 0.75)
            b.append((c_, b[-1][1] + pend * (c_ - b[-1][0])))
        err = [abs(bb[1] - aa[1]) for aa, bb in zip(a, b)]
        print(f"   a tratti: velocità " + " ".join(f"{(b[i + 1][0] - b[i][0]) / (b[i + 1][1] - b[i][1]):.2f}x" for i in range(len(b) - 1))
              + f", errore sulle ancore {np.mean(err) * 1000:.0f} ms")
        pts = list(b) + [(b[-1][0] + 10, b[-1][1] + 10)]
        expr = f"({b[-1][1]:.4f}+(T-{b[-1][0]:.4f}))"
        for i in range(len(b) - 2, -1, -1):
            pend = (b[i + 1][1] - b[i][1]) / (b[i + 1][0] - b[i][0])
            expr = f"if(lt(T,{b[i + 1][0]:.4f}),{b[i][1]:.4f}+(T-{b[i][0]:.4f})*{pend:.5f},{expr})"
    if "--dtw" in sys.argv:
        expr, pts = mappa_dtw(clip, rif)
        pts = list(pts) + [(pts[-1][0] + 10, pts[-1][1] + 10)]
    if "--verifica" in sys.argv:
        verifica(clip, rif, pts, nome)
    out = os.path.join(N, "clip", nome + "w.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", clip, "-an",
                    "-vf", f"setpts='({expr})/TB',fps=30", "-c:v", "libx264", "-crf", "14", "-preset", "medium", out],
                   check=True)
    sync_p = os.path.join(N, "sync.json")
    sync = json.load(open(sync_p)) if os.path.exists(sync_p) else {}
    sync[nome + "w"] = inizio
    json.dump(sync, open(sync_p, "w"), indent=1)


TRATTI = "--tratti" in sys.argv
VMAX = 1.7 if "--forza" in sys.argv else 1.5   # accelerazione massima di un tratto
if __name__ == "__main__":
    for nome in [x for x in sys.argv[1:] if not x.startswith("--")]:
        allinea(nome)
