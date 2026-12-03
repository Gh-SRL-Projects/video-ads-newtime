#!/usr/bin/env python3
"""Misura lo sfasamento reale tra labiale e voce in un tratto di video.

Con MediaPipe (FaceLandmarker) si misura l'apertura della bocca a ogni fotogramma; la si confronta con l'energia
della voce (dall'audio del video stesso o da un file a parte). Ritorna di quanto il video è in ritardo (+) o in
anticipo (-) rispetto all'audio. Gira nell'ambiente ~/.cache/venv-labiale (mediapipe, opencv).

Uso: ~/.cache/venv-labiale/bin/python misura_labiale.py video.mp4 [inizio durata] [audio.wav inizio_audio]
"""
import os, subprocess, sys
import cv2, numpy as np
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions

MODELLO = os.path.expanduser("~/.cache/mediapipe/face_landmarker.task")
CROP = [float(v) for v in os.environ.get("CROP", "0.2,0.8,0.05,0.6").split(",")]   # x0,x1,y0,y1 in frazioni
ZOOM = float(os.environ.get("ZOOM", "2.5"))


def bocca(video, t0, dur):
    cap = cv2.VideoCapture(video)
    fps = cap.get(cv2.CAP_PROP_FPS)
    cap.set(cv2.CAP_PROP_POS_MSEC, t0 * 1000)
    det = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=MODELLO), running_mode=vision.RunningMode.IMAGE, num_faces=1))
    out = []
    for _ in range(int(dur * fps)):
        ok, fr = cap.read()
        if not ok:
            break
        h, w = fr.shape[:2]
        x0, x1, y0, y1 = int(w * CROP[0]), int(w * CROP[1]), int(h * CROP[2]), int(h * CROP[3])
        fr = cv2.resize(fr[y0:y1, x0:x1], None, fx=ZOOM, fy=ZOOM, interpolation=cv2.INTER_CUBIC)
        r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)))
        if not r.face_landmarks:
            out.append(np.nan); continue
        l = r.face_landmarks[0]
        alt = abs(l[152].y - l[10].y) + 1e-6
        out.append(abs(l[14].y - l[13].y) / alt)
    return np.array(out), fps


def energia(src, t0, dur, fps):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", str(t0), "-t", str(dur), "-i", src,
                                      "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    hop = int(16000 / fps)
    n = len(x) // hop
    return np.log(np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-6)


if __name__ == "__main__":
    v = sys.argv[1]
    t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    dur = float(sys.argv[3]) if len(sys.argv) > 3 else 30.0
    a_src = sys.argv[4] if len(sys.argv) > 4 else v
    a_t0 = float(sys.argv[5]) if len(sys.argv) > 5 else t0
    m, fps = bocca(v, t0, dur)
    e = energia(a_src, a_t0, dur, fps)
    n = min(len(m), len(e))
    m, e = m[:n], e[:n]
    ok = ~np.isnan(m)
    print(f"fotogrammi {n}, volto trovato in {ok.mean() * 100:.0f}%")
    mz = np.where(ok, m, np.nanmean(m))
    # segnali levigati e normalizzati: bocca aperta ↔ energia della voce
    k = np.ones(3) / 3
    mz = np.convolve((mz - mz.mean()) / (mz.std() + 1e-9), k, "same")
    e = np.convolve((e - e.mean()) / (e.std() + 1e-9), k, "same")
    best = []
    for lag in range(-int(0.6 * fps), int(0.6 * fps) + 1):   # lag>0: la bocca si muove dopo il suono
        a, b = (mz[lag:], e[:n - lag]) if lag >= 0 else (mz[:n + lag], e[-lag:])
        best.append((np.corrcoef(a, b)[0, 1], lag))
    r, lag = max(best)
    curva = " ".join(f"{l / fps * 1000:+.0f}:{c:.2f}" for c, l in best[::2])
    if os.environ.get("CURVA"):
        print(curva)
    print(f"sfasamento: il video è {'in ritardo' if lag > 0 else 'in anticipo'} di {abs(lag) / fps * 1000:.0f} ms (r={r:.2f})")
