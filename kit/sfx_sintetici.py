#!/usr/bin/env python3
"""Effetti sonori sintetici (nessuna licenza: generati qui con numpy) per le ads in stile «ignorante»/«boomer».

Servono quando la libreria della skill sound-effects (~/.claude/skills/sound-effects/sfx/) non è installata.
Scrive materiali/sfx-extra/sintetici/<nome>.wav (48 kHz, stereo). Nomi: whoosh, pop, plop, punch, kaboom, hit,
riser, ding, click, conferma.

Uso: python3 sfx_sintetici.py
"""
import os, subprocess
import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(R, "materiali/sfx-extra/sintetici")
SR = 48000
rng = np.random.default_rng(7)


def t(d):
    return np.arange(int(d * SR)) / SR


def chirp(f0, f1, d):
    f = np.linspace(f0, f1, int(d * SR))
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def lp(x, a):
    """Passa-basso a un polo; a (0-1) può variare nel tempo."""
    a = np.broadcast_to(a, x.shape)
    y, s = np.empty_like(x), 0.0
    for i in range(len(x)):
        s += a[i] * (x[i] - s)
        y[i] = s
    return y


def env(d, att, dec):
    tt = t(d)
    return np.minimum(1, tt / max(att, 1e-4)) * np.exp(-np.maximum(0, tt - att) / dec)


def whoosh(d=0.5):
    n = rng.standard_normal(int(d * SR))
    tt = t(d) / d
    a = 0.02 + 0.25 * np.sin(np.pi * tt) ** 2       # il filtro si apre e si chiude
    x = lp(n, a) - lp(n, a * 0.15)
    return x * np.sin(np.pi * tt) ** 1.5


def pop():
    return chirp(900, 180, 0.09) * env(0.09, 0.002, 0.03)


def plop():
    return chirp(260, 950, 0.13) * env(0.13, 0.003, 0.05)


def punch():
    d = 0.45
    corpo = chirp(140, 55, d) * env(d, 0.003, 0.12)
    colpo = lp(rng.standard_normal(int(d * SR)), 0.3) * env(d, 0.001, 0.025)
    return corpo + 0.7 * colpo


def kaboom():
    d = 1.4
    basso = chirp(90, 32, d) * env(d, 0.005, 0.45)
    rombo = lp(rng.standard_normal(int(d * SR)), np.linspace(0.25, 0.02, int(d * SR))) * env(d, 0.004, 0.35)
    return basso + 1.6 * rombo


def hit():
    d = 1.0
    return chirp(110, 45, d) * env(d, 0.004, 0.25) + 0.8 * lp(rng.standard_normal(int(d * SR)), 0.12) * env(d, 0.002, 0.08)


def riser(d=1.2):
    tt = t(d) / d
    tono = chirp(220, 1400, d) * 0.35
    sibilo = lp(rng.standard_normal(int(d * SR)), 0.05 + 0.4 * tt) - lp(rng.standard_normal(int(d * SR)), 0.01)
    return (tono + sibilo) * tt ** 2


def ding():
    d = 0.9
    tt = t(d)
    return (np.sin(2 * np.pi * 1318.5 * tt) + 0.4 * np.sin(2 * np.pi * 2637 * tt)) * env(d, 0.002, 0.25)


def click():
    d = 0.03
    return lp(rng.standard_normal(int(d * SR)), 0.6) * env(d, 0.0005, 0.004)


def conferma():
    a = np.sin(2 * np.pi * 880 * t(0.12)) * env(0.12, 0.002, 0.05)
    b = np.sin(2 * np.pi * 1318.5 * t(0.3)) * env(0.3, 0.002, 0.1)
    return np.concatenate([a, b])


def salva(nome, x, picco_db=-3.0):
    x = x / (np.abs(x).max() + 1e-9) * 10 ** (picco_db / 20)
    st = np.stack([x, x], 1).astype(np.float32)
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s16le", os.path.join(OUT, nome + ".wav")], input=st.tobytes(), check=True)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for nome, f in [("whoosh", whoosh), ("pop", pop), ("plop", plop), ("punch", punch), ("kaboom", kaboom),
                    ("hit", hit), ("riser", riser), ("ding", ding), ("click", click), ("conferma", conferma)]:
        salva(nome, f())
    print("scritti in", OUT, sorted(os.listdir(OUT)))
