#!/usr/bin/env python3
"""Scarica le clip nuove di Sergio e misura dove cade il loro audio nella voce del finale.

Uso: python3 sincronizza_clip.py urls.json
urls.json = {"N1": "https://...mp4", ...}. Scrive materiali/sergio/nuovi/clip/*.mp4 e materiali/sergio/nuovi/sync.json
({nome: inizio}, con tempo nella clip = tempo del finale - inizio). La battuta è cercata attorno al punto del
taglio (il nome del file audio porta il finale e l'inizio, es. N1_V5_3.61).
"""
import glob, json, os, subprocess, sys, urllib.request
import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = os.path.join(R, "materiali/sergio/nuovi")
SR = 8000


def env(p):
    b = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True).stdout
    x = np.frombuffer(b, np.float32); n = len(x) // 80
    return np.log(np.sqrt((x[:n * 80].reshape(n, 80) ** 2).mean(1) + 1e-7))


urls = json.load(open(sys.argv[1]))
os.makedirs(os.path.join(N, "clip"), exist_ok=True)
sync = json.load(open(os.path.join(N, "sync.json"))) if os.path.exists(os.path.join(N, "sync.json")) else {}
for nome, url in urls.items():
    dst = os.path.join(N, "clip", nome + ".mp4")
    if not os.path.exists(dst):
        urllib.request.urlretrieve(url, dst)
    rif = glob.glob(os.path.join(N, "audio", nome + "_*.wav"))
    if not rif:
        print(nome, "scaricata (senza voce)")
        continue
    _, fin, t = os.path.basename(rif[0])[:-4].split("_")
    F = env(os.path.join(R, f"materiali/sergio/separati/htdemucs/{fin}/vocals.wav"))
    C = env(dst)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", dst],
                               capture_output=True, text=True).stdout)
    Rf = env(rif[0]); L = len(Rf)
    best = (-1, 0)
    for lag in range(0, min(len(C) - L, 150)):     # la battuta parte entro 1,5 s dall'inizio della clip
        c = C[lag:lag + L]
        r = float(np.corrcoef(c, Rf)[0, 1])
        if r > best[0]:
            best = (r, lag)
    inizio = round(float(t) - best[1] / 100, 3)
    sync[nome] = inizio
    print(f"{nome}: durata {dur:.2f}s, battuta a {best[1] / 100:.2f}s nella clip (r={best[0]:.2f}) → inizio {inizio}")
json.dump(sync, open(os.path.join(N, "sync.json"), "w"), indent=1)
