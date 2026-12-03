#!/usr/bin/env python3
"""Scarto del labiale nelle ads montate: per ogni taglio con Sergio confronta l'inviluppo della voce nella clip
(per le clip N*w l'audio della N originale, con la retta di allinea_labiale) con la voce isolata del finale.
Stampa lo scarto per finestre di 0,6 s (positivo = bocca in ritardo sulla voce).

Uso: python3 misura_sync_ads.py ads/<nome>/montaggio.json [...]
"""
import json, os, subprocess, sys
import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = os.path.join(R, "materiali/")


def audio(src, t0=0, dur=None):
    a = ["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", str(max(0, t0)), "-i", src]
    if dur:
        a += ["-t", str(dur)]
    return np.frombuffer(subprocess.run(a + ["-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)


def env(x):
    n = len(x) // 80
    return np.log(np.sqrt((x[:n * 80].reshape(n, 80) ** 2).mean(1)) + 1e-7)


def scarti(V, C):
    out = []
    for s0 in np.arange(0.0, min(len(V), len(C)) / 100 - 0.6, 0.5):
        i = int(s0 * 100); seg = C[i:i + 60]
        if seg.std() < 0.3:
            continue
        best = (-9, 0)
        for lag in range(-40, 41):
            j = i + lag
            if j < 0 or j + 60 > len(V):
                continue
            c = np.corrcoef(seg, V[j:j + 60])[0, 1]
            if c > best[0]:
                best = (c, lag)
        out.append((s0, -best[1] * 10, best[0]))
    return out


for p in sys.argv[1:]:
    cfg = json.load(open(p))
    base = os.path.dirname(p)
    fin = os.path.basename(os.path.dirname(cfg["audio"]["mix"].replace("finali/", "finali/x/")))
    mix = os.path.normpath(os.path.join(base, cfg["audio"]["mix"]))
    nome = os.path.splitext(os.path.basename(mix))[0]
    voc = os.path.join(M, "sergio/separati/htdemucs", nome, "vocals.wav")
    print(f"\n== {p}  ({nome})")
    t = 0.0
    for c in cfg["tagli"]:
        t0, dur = t, c["dur"] if "dur" in c else None
        src = os.path.normpath(os.path.join(base, c["src"]))
        t = t0 + c.get("dur", 0)
        b = os.path.basename(src)
        if not (b.startswith("1021_") or b.startswith("1020_") or b.startswith("1022_") or b.startswith("N")):
            continue
        if b.endswith("w.mp4"):
            print(f"  {t0:6.2f}-{t:6.2f} {b}: clip deformata (senza audio), vedi verifica di allinea_labiale")
            continue
        sp = float(c.get("speed", 1))
        V = env(audio(voc, t0, c["dur"]))
        C = env(audio(src, c["in"], c["dur"] * sp))
        sc = scarti(V, C)
        txt = " ".join(f"{s:.1f}:{ms:+d}" + ("?" if r < 0.6 else "") for s, ms, r in sc)
        print(f"  {t0:6.2f}-{t:6.2f} {b} in={c['in']}: {txt}")
