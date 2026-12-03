#!/usr/bin/env python3
"""Labiale delle clip di Sergio: video e voce si vengono incontro (2026-10-26).

Le clip (Seedance, MiniMax, quelle del collega) ripronunciano la battuta con un ritmo diverso dalla voce continua
del finale. Ricampionare solo il video lascia scarti di 200-350 ms a metà frase. Qui, per ogni taglio con Sergio:
1. DTW tra lo spettro della voce nella clip (clip originale, con audio) e la voce isolata del finale (Demucs);
2. il video segue la retta media (in + speed sul taglio, sempre la clip originale: niente setpts a tratti);
3. la voce del finale segue lo scarto che resta (WSOLA: tempo cambiato senza cambiare il tono, al massimo ±25 %),
   che torna a zero ai bordi del taglio o nelle riprese vicine senza Sergio. La musica resta quella del finale.
Aggiorna montaggio.json: tagli di Sergio (src, in, speed), audio.mix → mix_labiale.wav, tempi dei sottotitoli.

Uso: python3 labiale_audio.py ads/<nome>/montaggio.json   (dopo costruisci_*.py, prima di monta_locale.py)
"""
import json, os, re, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from allinea_labiale import spettro

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
SERGIO = re.compile(r"^(10\d\d_[0-9a-f]{8}|N\d+|S\d+)(w)?\.mp4$")
MARGINE = 0.6   # s di raccordo nelle riprese vicine senza Sergio
RMAX = 1.25     # velocità massima della voce rispetto all'originale (e 1/RMAX la minima)


def leggi(src, ss=0.0, t=None, ch=2, sr=SR):
    arg = ["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", f"{max(0.0, ss):.3f}"] + (["-t", f"{t:.3f}"] if t else []) + \
          ["-i", src, "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(arg, capture_output=True).stdout, np.float32)
    return x.reshape(-1, ch).copy() if ch > 1 else x.copy()


def spettro_x(x):
    """Come allinea_labiale.spettro, ma da un array a 16 kHz."""
    win, hop = 400, 160
    n = (len(x) - win) // hop
    fr = np.stack([x[i * hop:i * hop + win] * np.hanning(win) for i in range(n)])
    sp = np.abs(np.fft.rfft(fr, axis=1)) ** 2
    f = np.fft.rfftfreq(win, 1 / 16000)
    bordi = np.geomspace(80, 7000, 25)
    B = np.log(np.stack([sp[:, (f >= bordi[k]) & (f < bordi[k + 1])].sum(1) for k in range(24)], 1) + 1e-8)
    return (B - B.mean(0)) / (B.std(0) + 1e-6), np.log(sp.sum(1) + 1e-8)


def dtw_sub(A, B):
    """DTW con inizio e fine liberi su B (A intera dentro un tratto di B). Restituisce il percorso (i, j)."""
    D = ((A[:, None, :] - B[None, :, :]) ** 2).sum(2)
    n, m = D.shape
    C = np.full((n + 1, m + 1), np.inf)
    C[0, :] = 0
    for i in range(1, n + 1):
        Ci, Cp, Di = C[i], C[i - 1], D[i - 1]
        diag = np.minimum(Cp[:-1], Cp[1:]) + Di          # da (i-1, j-1) o (i-1, j)
        Ci[1:] = diag
        for j in range(2, m + 1):                         # da (i, j-1): pochi passi, ma sequenziale
            v = Ci[j - 1] + Di[j - 1] * 1.0
            if v < Ci[j]:
                Ci[j] = v
    j = int(np.argmin(C[n, 1:])) + 1
    i, path = n, []
    while i > 0 and j > 0:
        path.append((i - 1, j - 1))
        opz = [C[i - 1, j - 1], C[i - 1, j], C[i, j - 1]]
        k = int(np.argmin(opz))
        i, j = (i - 1, j - 1) if k == 0 else (i - 1, j) if k == 1 else (i, j - 1)
    return np.array(path[::-1], float)


def wsola(x, mappa, t_out):
    """x mono/stereo a SR; mappa: tempo d'uscita → tempo di lettura (s). Restituisce x riletto lungo la mappa,
    senza cambiare il tono (WSOLA, finestre di 32 ms al 50 %)."""
    N, H, TOL = 1536, 768, 360
    win = np.hanning(N).astype(np.float32)
    n_out = int(len(t_out))
    y = np.zeros((n_out + N, x.shape[1]), np.float32)
    w = np.zeros(n_out + N, np.float32)
    mono = x.mean(1)
    prec = None
    for o in range(0, n_out, H):
        a = int(mappa(o / SR) * SR) - N // 2
        if prec is not None:
            # scelgo lo spostamento che continua meglio la forma d'onda del pezzo precedente
            rif = mono[prec + H: prec + H + N]
            lo, hi = max(0, a - TOL), min(len(mono) - N, a + TOL)
            if hi > lo and len(rif) == N:
                seg = mono[lo: hi + N]
                cc = np.correlate(seg, rif, "valid")
                a = lo + int(np.argmax(cc))
        a = min(max(0, a), len(x) - N)
        y[o:o + N] += x[a:a + N] * win[:, None]
        w[o:o + N] += win
        prec = a
    w[w < 1e-3] = 1
    return (y / w[:, None])[:n_out]


def _zn(x):
    return (x - x.mean(0)) / (x.std(0) + 1e-6)


def analizza(src, t0, dur, inn, sp, voc16, lagmax=None):
    """Corrispondenza clip → finale sul taglio [t0, t0+dur]: prima velocità e scarto globali (ricerca su tutte le
    velocità 0,72-1,4 e tutti gli scarti), poi correlazione locale a finestre di 0,8 s (±0,3 s attorno alla retta).
    Restituisce (tempi clip, tempi finale, alfa, beta) con finale ≈ alfa·clip + beta."""
    clip16 = leggi(src, 0, None, 1, 16000)
    A, ea = spettro_x(clip16)
    c0, c1 = inn, inn + dur * sp
    i0, i1 = max(0, int((c0 - 0.3) * 100)), min(len(A), int((c1 + 0.3) * 100))
    soglia = np.percentile(ea, 90) - 6
    parla = np.where(ea[i0:i1] > soglia)[0]
    if len(parla) < 30:
        return None
    i0, i1 = i0 + max(0, parla[0] - 10), min(len(A), i0 + parla[-1] + 10)
    f0 = max(0.0, t0 - (lagmax or 1.0))
    V = voc16[int(f0 * 16000): int((t0 + dur + (lagmax or 1.0)) * 16000)]
    B, eb = spettro_x(V)
    Ac = np.hstack([A, ea[:, None]])[i0:i1]
    Bc = np.hstack([B, eb[:, None]])
    Bz = _zn(Bc)
    best = (-9, 1.0, 0)
    for r in np.arange(0.72, 1.401, 0.02):
        n = int(len(Ac) * r)
        if n < 20 or n >= len(Bc):
            continue
        Ar = _zn(np.stack([np.interp(np.arange(n) / r, np.arange(len(Ac)), Ac[:, k]) for k in range(Ac.shape[1])], 1))
        cc = sum(np.correlate(Bz[:, k], Ar[:, k], "valid") for k in range(Ac.shape[1])) / (n * Ac.shape[1])
        j = int(np.argmax(cc))
        if cc[j] > best[0]:
            best = (cc[j], r, j)
    sc, al, j = best
    be = f0 + j / 100 - al * i0 / 100            # finale = al * clip + be
    # correlazione locale
    pc, pf, pw = [], [], []
    L = 80
    for i in range(i0, i1 - L, 10):
        seg = np.hstack([A, ea[:, None]])[i:i + L]
        if ea[i:i + L].mean() < soglia - 6:
            continue
        cm = (i + L / 2) / 100
        fp = al * cm + be
        segz = _zn(np.stack([np.interp(np.arange(int(L * al)) / al, np.arange(L), seg[:, k]) for k in range(seg.shape[1])], 1))
        n = len(segz)
        jc = int(round((fp - f0) * 100 - n / 2))
        lo, hi = max(0, jc - 30), min(len(Bc) - n, jc + 30)
        if hi <= lo:
            continue
        cc = np.array([(segz * Bz[q:q + n]).mean() for q in range(lo, hi + 1)])
        q = int(np.argmax(cc))
        if cc[q] < 0.25 or q in (0, len(cc) - 1):
            continue
        pc.append(cm); pf.append(f0 + (lo + q + n / 2) / 100); pw.append(cc[q])
    if len(pc) < 4:
        return None
    pc, pf, pw = map(np.array, (pc, pf, pw))
    al2, be2 = np.polyfit(pc, pf, 1, w=pw)
    ok = np.abs(pf - (al2 * pc + be2)) < 0.25
    if ok.sum() >= 4:
        al2, be2 = np.polyfit(pc[ok], pf[ok], 1, w=pw[ok])
        pc, pf = pc[ok], pf[ok]
    print(f"      globale r={al:.2f} corr={sc:.2f}; locale {len(pc)} finestre, alfa {al2:.3f}")
    return pc, pf, al2, be2


def main(p):
    cfg = json.load(open(p))
    base = os.path.dirname(os.path.abspath(p))
    pa = lambda x: os.path.normpath(os.path.join(base, x))
    mix_src = cfg["audio"].get("mix_originale") or cfg["audio"]["mix"]
    fin = os.path.splitext(os.path.basename(mix_src))[0]
    sep = os.path.join(R, "materiali/sergio/separati/htdemucs", fin)
    voc16 = leggi(os.path.join(sep, "vocals.wav"), 0, None, 1, 16000)
    sost = [(s_["at"], s_["at"] + s_["dur"]) for s_ in cfg["audio"].get("sostituisci", [])]
    tagli = cfg["tagli"]
    t, info = 0.0, []
    for c in tagli:
        info.append((t, t + c["dur"]))
        t += c["dur"]
    T = t + (cfg.get("cartello") or {}).get("dur", 0)
    sergio = []
    for k, c in enumerate(tagli):
        m = SERGIO.match(os.path.basename(c["src"]))
        t0, t1 = info[k]
        if not m or any(a <= t0 + 0.05 and t1 <= b + 0.05 for a, b in sost):
            continue
        sergio.append(k)
    # per ogni taglio: clip originale, retta e scarto
    curve = []   # (t0, t1, tempi montaggio, scarto)
    print(f"\n{p}")
    for k in sergio:
        c = tagli[k]
        t0, t1 = info[k]
        nome = os.path.basename(c["src"])
        orig = re.sub(r"w\.mp4$", ".mp4", nome) if re.match(r"^N\d+w\.mp4$", nome) else nome
        src = os.path.join(os.path.dirname(c["src"]), orig)
        if orig != nome:
            # la clip deformata partiva dall'inizio della battuta: stimo il punto di partenza dalla DTW stessa
            inn, sp = 0.0, 1.0
            r = analizza(pa(src), t0, (t1 - t0) * 1.4, 0.0, 1.0, voc16)
        else:
            inn, sp = c["in"], c.get("speed", 1.0)
            r = analizza(pa(src), t0, t1 - t0, inn, sp, voc16)
        if r is None:
            print(f"  {t0:6.2f}-{t1:6.2f} {nome}: voce non trovata, invariato")
            continue
        uc, uf, al, be = r
        sp_n = min(max(1 / al, 0.8), 1.35)
        al = 1 / sp_n
        be = float(np.median(uf - al * uc))
        in_n = (t0 - be) / al
        if in_n < 0:
            in_n = 0.0
        c.update(src=src, speed=round(sp_n, 4), **{"in": round(in_n, 3)})
        tm = np.arange(t0, t1, 0.01)                         # tempo del montaggio
        cm = in_n + (tm - t0) * sp_n                         # tempo nella clip
        fm = np.interp(cm, uc, uf, left=np.nan, right=np.nan)  # dove il finale dice quel suono
        d = fm - tm
        dent = ~np.isnan(d)
        d = np.interp(tm, tm[dent], d[dent]) if dent.any() else np.zeros_like(tm)
        print(f"  {t0:6.2f}-{t1:6.2f} {nome} → {orig} in {in_n:.2f} speed {sp_n:.3f}: scarto della voce "
              f"medio {np.abs(d).mean() * 1000:.0f} ms, max {np.abs(d).max() * 1000:.0f} ms")
        curve.append((k, t0, t1, tm, d, uc, uf, in_n, sp_n))
    # scarto globale D(t) sul montaggio: zero fuori dai tagli di Sergio, raccordato nei margini
    tg = np.arange(0, T, 0.01)
    D = np.zeros_like(tg)
    peso = np.zeros_like(tg)
    for k, t0, t1, tm, d, *_ in curve:
        prima = k > 0 and (k - 1) in [x[0] for x in curve]
        dopo = (k + 1) in [x[0] for x in curve]
        a0 = t0 if prima else max(0.0, t0 - MARGINE)
        a1 = t1 if dopo else min(T, t1 + MARGINE)
        sel = (tg >= a0) & (tg < a1)
        dd = np.interp(tg[sel], tm, d)                       # fuori dal taglio resta il valore del bordo
        # verso zero ai bordi: nel margine (riprese senza Sergio) o negli ultimi 0,3 s se c'è un altro Sergio
        rampa = np.ones_like(dd)
        x = tg[sel]
        r0 = 0.3 if prima else MARGINE
        r1 = 0.3 if dopo else MARGINE
        rampa = np.minimum(rampa, np.clip((x - a0) / r0, 0, 1))
        rampa = np.minimum(rampa, np.clip((a1 - x) / r1, 0, 1))
        D[sel] += dd * rampa
        peso[sel] = 1
    # levigatura e velocità limitata: la mappa a(t) = t + D(t) deve avere pendenza tra 1/RMAX e RMAX
    k_ = 8
    D = np.convolve(np.pad(D, k_, mode="edge"), np.ones(2 * k_ + 1) / (2 * k_ + 1), "valid")
    lo, hi = (1 / RMAX - 1) * 0.01, (RMAX - 1) * 0.01
    for _ in range(3):   # limitatore di pendenza in avanti e all'indietro (lo zero è sempre ammesso)
        for i in range(1, len(D)):
            D[i] = min(max(D[i], D[i - 1] + lo), D[i - 1] + hi)
        for i in range(len(D) - 2, -1, -1):
            D[i] = min(max(D[i], D[i + 1] - hi), D[i + 1] - lo)
    D[np.abs(D) < 1e-4] = 0
    peso = (D != 0).astype(float)
    mappa = lambda tt: tt + np.interp(tt, tg, D)
    for k, t0, t1, tm, d, uc, uf, in_n, sp_n in curve:   # verifica: dove cade ogni suono della clip dopo la correzione
        tt = t0 + (uc - in_n) / sp_n
        dent = (tt >= t0) & (tt <= t1)
        res = (uf - mappa(tt))[dent]
        if len(res):
            print(f"  verifica {t0:6.2f}-{t1:6.2f}: scarto residuo medio {np.abs(res).mean() * 1000:.0f} ms, "
                  f"max {np.abs(res).max() * 1000:.0f} ms")
    # nuova voce: finale riletto lungo la mappa nei tratti con Sergio, mix originale altrove
    mix = leggi(pa(mix_src), 0, T)
    voc = leggi(os.path.join(sep, "vocals.wav"))
    nov = leggi(os.path.join(sep, "no_vocals.wav"))
    out = mix.copy()
    attivi = np.where(peso > 0)[0]
    if len(attivi):
        # tratti contigui
        tratti = np.split(attivi, np.where(np.diff(attivi) > 1)[0] + 1)
        for tr in tratti:
            a, b = max(0.0, tg[tr[0]] - 0.05), tg[tr[-1]] + 0.06   # 50 ms con D = 0 per le giunte
            i0, i1 = int(a * SR), min(len(out), int(b * SR))
            v = wsola(voc, lambda u, a=a: mappa(a + u), np.arange(i1 - i0))   # mappa: tempo relativo → assoluto
            nuovo = nov[i0:i1, :][: i1 - i0] + v[: i1 - i0]
            f = int(0.04 * SR)
            g = np.ones(i1 - i0, np.float32); g[:f] = np.linspace(0, 1, f); g[-f:] = np.linspace(1, 0, f)
            out[i0:i1] = out[i0:i1] * (1 - g[:, None]) + nuovo * g[:, None]
    dst = os.path.join(base, "mix_labiale.wav")
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", dst], input=out.astype(np.float32).tobytes(), check=True)
    cfg["audio"]["mix_originale"] = mix_src
    cfg["audio"]["mix"] = "mix_labiale.wav"
    # sottotitoli: una parola detta al tempo f del finale ora si sente quando a(t) = f
    inv = lambda f: float(np.interp(f, tg + D, tg))
    lv = cfg.get("livello")
    if lv:
        lv["parole"] = [[w, round(inv(a), 3), round(inv(e), 3)] for w, a, e in lv["parole"]]
    json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=1)
    print(f"  scarto massimo della voce applicato {np.abs(D).max() * 1000:.0f} ms → {dst}")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        main(p)
