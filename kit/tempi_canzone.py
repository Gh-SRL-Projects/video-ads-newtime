#!/usr/bin/env python3
"""Tempi delle parole di una canzone, metodo di istruzioni/tipi-video/senza-avatar/canzoni.md.

1. voce isolata (Demucs) → 2. Whisper con DTW (kit/trascrivi.sh) → 3. l'inizio di ogni parola si aggancia al picco di
flusso spettrale della voce più vicino, cercato da 0,45 s prima a 0,10 s dopo il tempo DTW (il DTW cade 0,1-0,4 s dopo
l'attacco) → 4. le parole di Whisper si allineano al testo esatto → CSV start,end,text in millisecondi.

Uso: python3 tempi_canzone.py voce.wav testo.txt uscita.csv
"""
import csv, difflib, json, os, re, subprocess, sys
import numpy as np

KIT = os.path.dirname(os.path.abspath(__file__))


def norm(w):
    return re.sub(r"[^a-zàèéìòù0-9]", "", w.lower())


def flusso(src, sr=16000):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(sr),
                                      "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    win, hop = 1024, 160
    n = (len(x) - win) // hop
    S = np.abs(np.fft.rfft(np.stack([x[i * hop:i * hop + win] * np.hanning(win) for i in range(n)]), axis=1))
    S = np.log1p(S)
    f = np.maximum(0, np.diff(S, axis=0)).sum(1)
    return np.concatenate([[0], f]) / (f.max() + 1e-9)   # un valore ogni 10 ms


def main(voce, testo_txt, out):
    tmp = os.path.join(os.path.dirname(os.path.abspath(out)), "wh_tmp")
    os.makedirs(tmp, exist_ok=True)
    subprocess.run(["zsh", os.path.join(KIT, "trascrivi.sh"), voce, "canzone"], env=dict(os.environ, DOPPIA_DIR=tmp),
                   capture_output=True, check=True)
    d = json.load(open(os.path.join(tmp, "wh", "canzone.json")))
    wh, cur = [], None
    for s in d["transcription"]:
        for t in s["tokens"]:
            x = t["text"]
            if x.startswith("[_") or not x.strip():
                continue
            if x.startswith(" ") or cur is None:
                cur = [x.strip(), t["t_dtw"] / 100]; wh.append(cur)
            else:
                cur[0] += x.strip()
    wh = [(norm(w), t) for w, t in wh if norm(w)]
    fl = flusso(voce)
    agganciati = []
    for w, t in wh:
        i0, i1 = max(0, int((t - 0.45) * 100)), min(len(fl), int((t + 0.10) * 100))
        k = i0 + int(np.argmax(fl[i0:i1])) if i1 > i0 else int(t * 100)
        agganciati.append((w, k / 100))
    parole = open(testo_txt).read().split()
    m = difflib.SequenceMatcher(None, [norm(p) for p in parole], [w for w, _ in agganciati], autojunk=False)
    tempi = [None] * len(parole)
    for blk in m.get_matching_blocks():
        for j in range(blk.size):
            tempi[blk.a + j] = agganciati[blk.b + j][1]
    # parole non riconosciute: interpolate tra le vicine
    noti = [i for i, x in enumerate(tempi) if x is not None]
    for i in range(len(tempi)):
        if tempi[i] is None:
            a = max([j for j in noti if j < i], default=None); b = min([j for j in noti if j > i], default=None)
            if a is not None and b is not None:
                tempi[i] = tempi[a] + (tempi[b] - tempi[a]) * (i - a) / (b - a)
            else:
                tempi[i] = tempi[a] + 0.3 * (i - a) if a is not None else 0.0
    # monotòni
    for i in range(1, len(tempi)):
        tempi[i] = max(tempi[i], tempi[i - 1] + 0.05)
    with open(out, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["start", "end", "text"])
        for i, p in enumerate(parole):
            fine = tempi[i + 1] - 0.02 if i + 1 < len(parole) else tempi[i] + 0.8
            w.writerow([int(tempi[i] * 1000), int(min(fine, tempi[i] + 1.6) * 1000), " " + p])
    mancanti = sum(1 for blk in [0] for i in range(len(parole)) if i not in {b.a + j for b in m.get_matching_blocks() for j in range(b.size)})
    print(f"{len(parole)} parole, {len(parole) - mancanti} trovate da Whisper, {mancanti} interpolate → {out}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
