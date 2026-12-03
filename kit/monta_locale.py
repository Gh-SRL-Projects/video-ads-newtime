#!/usr/bin/env python3
"""Montaggio locale di una video ad (ffmpeg di Homebrew + Pillow, niente libass/drawtext).

Uso:  python3 monta_locale.py montaggio.json [9x16|4x5]

Il JSON descrive tagli, testi e audio (vedi ads/2026-10-coppo-centro-storico-s1/montaggio.json).
Tutti i tempi dei testi sono sul montaggio finale, in secondi.
- tagli:  [{"src": file, "in": s, "dur": s, "speed": 1.0}]  nell'ordine
- testi:  [{"t0", "t1", "testo", "stile": "sub" | "grafica" | "cta", "y": 0-1 (centro verticale, 9:16)}]
- logo:   {"file", "t0", "larghezza": frazione della larghezza, "y"}
Regole del cliente applicate qui: font senza grazie, testi centrati, comparsa lenta (fade ≥ 0,4 s),
frasi intere e mai parola per parola.
"""
import json, os, shutil, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FPS = 30
FORMATI = {"9x16": (1080, 1920), "4x5": (1080, 1350)}


def sh(args):
    subprocess.run(args, check=True)


def font(path, size):
    return ImageFont.truetype(path, size)


def parole(testo):
    """'[parola]' = parola evidenziata nel colore accento. Restituisce righe di (parola, accento)."""
    righe = []
    for par in testo.split("\n"):
        r, acc = [], False
        for w in par.split():
            a = acc or "[" in w
            if "[" in w:
                acc = True
            if "]" in w:
                acc = False
            r.append((w.replace("[", "").replace("]", ""), a))
        righe.append(r)
    return righe


def wrap(draw, testo, f, maxw):
    out = []
    for riga in parole(testo):
        cur = []
        for w in riga:
            prova = " ".join(x for x, _ in cur + [w])
            if cur and draw.textlength(prova, font=f) > maxw:
                out.append(cur)
                cur = [w]
            else:
                cur.append(w)
        out.append(cur)
    return out


def png_testo(item, W, H, cfg, out):
    """Disegna un testo centrato su una tela trasparente grande quanto il video."""
    stile = cfg["stili"][item.get("stile", "sub")]
    f = font(stile["font"], stile["size"])
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    testo = item["testo"].upper() if stile.get("maiuscolo") else item["testo"]
    righe = wrap(d, testo, f, W * stile.get("maxw", 0.82))
    testo_riga = lambda r: " ".join(x for x, _ in r)
    lh = int(stile["size"] * stile.get("interlinea", 1.18))
    tot_h = lh * len(righe)
    cy = int(item.get("y", stile.get("y", 0.68)) * H)
    y0 = cy - tot_h // 2
    larg = max(d.textlength(testo_riga(r), font=f) for r in righe)
    if stile.get("box"):  # riquadro arrotondato dietro il testo
        px, py = stile.get("pad", (36, 22))
        x0, x1 = (W - larg) / 2 - px, (W + larg) / 2 + px
        ya, yb = y0 - py, y0 + tot_h + py - lh * 0.12
        box = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        db = ImageDraw.Draw(box)
        db.rounded_rectangle([x0, ya, x1, yb], radius=stile.get("radius", 28), fill=tuple(stile["box"]))
        if stile.get("barra"):  # barretta colore accento sul lato sinistro
            db.rounded_rectangle([x0, ya, x0 + 10, yb], radius=5, fill=tuple(stile["barra"]))
        img = Image.alpha_composite(img, box)
        d = ImageDraw.Draw(img)
    acc = tuple(stile.get("accento", stile["colore"]))
    sp = d.textlength(" ", font=f)

    contorno = stile.get("contorno")  # [spessore, [r,g,b,a]]: testo bordato, senza riquadro
    box_acc = stile.get("box_accento")  # [r,g,b,a]: rettangolo dietro le parole chiave

    def disegna(dr, dy, col_fn, ombra=False):
        for i, r in enumerate(righe):
            x = (W - d.textlength(testo_riga(r), font=f)) / 2
            for w, a in r:
                wl = d.textlength(w, font=f)
                if a and box_acc and not ombra:
                    yy = y0 + i * lh + dy
                    dr.rounded_rectangle([x - 12, yy + f.size * 0.08, x + wl + 12, yy + f.size * 1.12],
                                         radius=10, fill=tuple(box_acc))
                kw = {}
                if contorno and not ombra:
                    kw = dict(stroke_width=contorno[0], stroke_fill=tuple(contorno[1]))
                dr.text((x, y0 + i * lh + dy), w, font=f, fill=col_fn(a), **kw)
                x += wl + sp

    if stile.get("ombra"):  # ombra morbida per leggibilità sul video
        ombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        disegna(ImageDraw.Draw(ombra), 3, lambda a: (0, 0, 0, stile["ombra"]), ombra=True)
        img = Image.alpha_composite(ombra.filter(ImageFilter.GaussianBlur(8)), img)
        d = ImageDraw.Draw(img)
    disegna(d, 0, lambda a: (tuple(stile.get("colore_accento_box", stile["colore"])) if box_acc else acc)
            if a else tuple(stile["colore"]))
    img.save(out)


def cartello(cfg, W, H, tmp):
    """Cartello finale: fondo colore brand (o foto, o video sfocato), logo, punti chiave e pulsante, con entrate scalate."""
    c = cfg["cartello"]
    livelli = []
    fondo = Image.new("RGBA", (W, H), tuple(c["fondo"]))
    if c.get("foto"):  # foto a tutto schermo, ritagliata al centro e velata col colore di fondo
        ft = Image.open(c["foto"]).convert("RGBA")
        sc = max(W / ft.width, H / ft.height)
        ft = ft.resize((int(ft.width * sc) + 1, int(ft.height * sc) + 1), Image.LANCZOS)
        ft = ft.crop(((ft.width - W) // 2, (ft.height - H) // 2, (ft.width - W) // 2 + W, (ft.height - H) // 2 + H))
        velo = Image.new("RGBA", (W, H), tuple(c["fondo"][:3]) + (int(255 * c.get("velo_foto", 0.72)),))
        fondo = Image.alpha_composite(ft, velo)
    p = os.path.join(tmp, "card_bg.png"); fondo.save(p); livelli.append((p, 0.0))
    lg = Image.open(c["logo"]).convert("RGBA")
    lw = int(W * c.get("larghezza_logo", 0.62))
    lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
    y = int(H * c.get("y_logo", 0.30))
    t = Image.new("RGBA", (W, H), (0, 0, 0, 0)); t.paste(lg, ((W - lw) // 2, y), lg)
    p = os.path.join(tmp, "card_logo.png"); t.save(p); livelli.append((p, 0.15))
    f = font(c["font"], c.get("size_punti", 46))
    fb = font(c["font_bold"], c.get("size_bottone", 50))
    y += lg.height + int(H * 0.06)
    larg = max(ImageDraw.Draw(t).textlength("✓  " + x, font=f) for x in c["punti"])
    x0 = (W - larg) / 2
    for k, testo in enumerate(c["punti"]):
        t = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
        d.ellipse([x0, y + 8, x0 + 40, y + 48], fill=tuple(c["accento"]))
        d.line([(x0 + 10, y + 29), (x0 + 18, y + 37), (x0 + 31, y + 19)], fill=(255, 255, 255), width=5)
        d.text((x0 + 62, y), testo, font=f, fill=tuple(c.get("testo", [255, 255, 255])))
        p = os.path.join(tmp, f"card_p{k}.png"); t.save(p); livelli.append((p, 0.55 + 0.3 * k))
        y += int(f.size * 1.55)
    y += int(H * 0.035)
    t = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    freccia = 52 if c.get("freccia", True) else 0  # Poppins non ha «→»: la freccia si disegna
    tw = d.textlength(c["bottone"], font=fb)
    bw = tw + freccia + 120
    bh = fb.size + 56
    d.rounded_rectangle([(W - bw) / 2, y, (W + bw) / 2, y + bh], radius=bh // 2, fill=tuple(c["accento"]))
    tx = (W - tw - freccia) / 2
    d.text((tx, y + 22), c["bottone"], font=fb, fill=(255, 255, 255))
    if freccia:
        ax, ay = tx + tw + 22, y + bh / 2 + 2
        d.line([(ax, ay), (ax + 30, ay)], fill=(255, 255, 255), width=6)
        d.polygon([(ax + 22, ay - 12), (ax + 38, ay), (ax + 22, ay + 12)], fill=(255, 255, 255))
    if c.get("sotto"):
        fs = font(c["font"], 36)
        d.text(((W - d.textlength(c["sotto"], font=fs)) / 2, y + fb.size + 80), c["sotto"], font=fs,
               fill=tuple(c.get("testo", [255, 255, 255])[:3]) + (190,))
    p = os.path.join(tmp, "card_btn.png"); t.save(p); livelli.append((p, 0.55 + 0.3 * len(c["punti"]) + 0.1))
    D = c["dur"]
    ins, fl, last = [], [], None
    for k, (p, t0) in enumerate(livelli):
        if k == 0 and c.get("video"):
            # sfondo in movimento (es. Sergio che cammina e indica il pulsante), sfocato e velato: si vede il gesto,
            # non il labiale
            v = c["video"]
            ins += ["-ss", f"{v.get('in', 0)}", "-i", v["src"]]
            fl.append(f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
                      f"tpad=stop_mode=clone:stop_duration={D},trim=0:{D},setpts=PTS-STARTPTS,"
                      f"gblur=sigma={v.get('sfocatura', 5)},eq=brightness={-v.get('scurisci', 0.18)},format=rgba[b0];"
                      f"color=c={'#%02x%02x%02x' % tuple(c['fondo'][:3])}@{v.get('velo', 0.45)}:s={W}x{H}:d={D}[vl];"
                      f"[b0][vl]overlay=0:0[bg]")
            last = "bg"
            continue
        ins += ["-loop", "1", "-t", f"{D}", "-framerate", str(FPS), "-i", p]
        if k == 0:
            last = "0:v"
            continue
        fl.append(f"[{k}:v]format=rgba,fade=t=in:st={t0}:d=0.45:alpha=1[l{k}]")
        fl.append(f"[{last}][l{k}]overlay=0:0[c{k}]")
        last = f"c{k}"
    out = os.path.join(tmp, "card.mp4")
    sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *ins, "-filter_complex",
        ";".join(fl) + f";[{last}]fps={FPS},format=yuv420p[v]", "-map", "[v]", "-t", f"{D}",
        "-c:v", "libx264", "-crf", "15", "-preset", "medium", out])
    return out


def sostituisci_voce(a, T, tmp):
    """Per una frase (di solito la chiamata finale) usa la voce della clip al posto di quella del mix: labiale perfetto.
    Nel tratto sostituito la musica viene dalla traccia senza voce (Demucs) dello stesso finale, quindi resta continua;
    la voce della clip è portata allo stesso livello della voce originale; giunte di 60 ms nei silenzi.
    a["sostituisci"] = [{"clip", "at" (s sul montaggio = inizio della clip), "dur", "no_vocals", "vocals"}]"""
    import numpy as np
    SR = 48000
    def leggi(src, ss=0.0, t=None):
        arg = ["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", f"{ss:.3f}"] + (["-t", f"{t:.3f}"] if t else []) + \
              ["-i", src, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
        return np.frombuffer(subprocess.run(arg, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
    mix = leggi(a["mix"], 0, T)
    for s_ in a["sostituisci"]:
        at, dur = s_["at"], s_["dur"]
        i0, i1 = int(at * SR), min(len(mix), int((at + dur) * SR))
        musica = leggi(s_["no_vocals"], at, dur)[: i1 - i0]
        voce = leggi(s_["clip"], 0, dur)[: i1 - i0]
        orig = leggi(s_["vocals"], at, dur)[: i1 - i0]
        rms = lambda x: np.sqrt((x[np.abs(x).max(1) > 0.01] ** 2).mean() + 1e-12)
        voce = voce * (rms(orig) / rms(voce))
        nuovo = np.zeros((i1 - i0, 2), np.float32)
        nuovo[: len(musica)] += musica
        nuovo[: len(voce)] += voce
        f = int(0.06 * SR)
        g = np.ones(i1 - i0, np.float32); g[:f] = np.linspace(0, 1, f); g[-f:] = np.linspace(1, 0, f) if i1 < len(mix) else 1
        mix[i0:i1] = mix[i0:i1] * (1 - g[:, None]) + nuovo * g[:, None]
    out = os.path.join(tmp, "mix_sostituito.wav")
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", out], input=mix.astype(np.float32).tobytes(), check=True)
    return out


def y_formato(y, H, fmt):
    """Le y sono pensate sul 9:16; nel 4:5 le riporto dentro l'area visibile del ritaglio centrale."""
    if fmt == "9x16":
        return y
    top = (1920 - H) / 2
    yy = min(max(y * 1920, top + 0.12 * H), top + 0.86 * H)
    return (yy - top) / H


def main():
    cfg_path = sys.argv[1]
    fmt = sys.argv[2] if len(sys.argv) > 2 else "9x16"
    cfg = json.load(open(cfg_path))
    base = os.path.dirname(os.path.abspath(cfg_path))
    os.chdir(base)
    W, H = FORMATI[fmt]
    tmp = tempfile.mkdtemp(prefix="monta_", dir=cfg.get("tmp", None))
    import atexit
    atexit.register(shutil.rmtree, tmp, True)   # pulisce anche se il render fallisce: niente resti sul disco

    # 1. tagli normalizzati a 1080x1920, 30 fps, poi ritaglio centrale per il formato
    parti = []
    tagli = cfg["tagli"]
    for i, c in enumerate(tagli):
        out = os.path.join(tmp, f"p{i:02d}.mp4")
        sp = c.get("speed", 1.0)
        nxt = tagli[i + 1] if i + 1 < len(tagli) else (cfg.get("cartello") or {})
        coda = (nxt.get("transizione") or {}).get("dur", 0) if isinstance(nxt, dict) else 0
        c = dict(c, dur=c["dur"] + coda)
        src_dur = c["dur"] * sp
        zoom = ""
        if c.get("zoom"):
            n = max(int(c["dur"] * FPS), 1)
            zoom = (f"zoompan=z='1+{c['zoom']}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                    f":d=1:s=1080x1920:fps={FPS},")
        # "telefono": finitura anti-«pelle AI» per le clip generate (micro-nitidezza, grana temporale
        # da sensore, lieve rumore di crominanza). Le riprese vere hanno già la loro grana.
        if c.get("punch"):  # ingrandimento fisso: nasconde il salto tra due pezzi della stessa clip
            pw, ph = int(1080 / c["punch"]) // 2 * 2, int(1920 / c["punch"]) // 2 * 2
            zoom += f"crop={pw}:{ph}:(iw-{pw})/2:(ih-{ph})*0.4,scale=1080:1920:flags=lanczos,"
        if c.get("scossa") is not None:  # scossa all'impatto: tremolio che si smorza in 0,5 s (secondi dall'inizio del taglio)
            s0 = c["scossa"]
            zoom += (f"crop=1032:1872:'24+20*sin(t*95)*exp(-(t-{s0})*7)*gte(t,{s0})':"
                     f"'24+16*cos(t*83)*exp(-(t-{s0})*7)*gte(t,{s0})',scale=1080:1920:flags=lanczos,")
        tel = ""
        if c.get("telefono"):
            g = c["telefono"] if isinstance(c["telefono"], (int, float)) and c["telefono"] is not True else 6
            tel = (f"unsharp=5:5:0.55:5:5:0,noise=c0s={g}:c0f=t+u:c1s={g // 2}:c1f=t:c2s={g // 2}:c2f=t,")
        vf = (f"setpts=PTS/{sp},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,"
              f"crop=1080:1920,fps={FPS},{zoom}{tel}crop={W}:{H}:(iw-{W})/2:(ih-{H})/2,"
              f"{c.get('grade') or cfg.get('grade') or 'eq=contrast=1.04:saturation=1.03'},tpad=stop_mode=clone:stop_duration=2,format=yuv420p")
        sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(c["in"]), "-t", f"{src_dur:.3f}",
            "-i", c["src"], "-an", "-vf", vf, "-t", f"{c['dur']:.3f}", "-c:v", "libx264", "-crf", "15",
            "-preset", "medium", out])
        parti.append(out)
    if cfg.get("cartello"):
        parti.append(cartello(cfg, W, H, tmp))
    joined = os.path.join(tmp, "joined.mp4")
    seq = list(tagli) + ([cfg["cartello"]] if cfg.get("cartello") else [])
    if not any(x.get("transizione") for x in seq):
        lista = os.path.join(tmp, "lista.txt")
        open(lista, "w").write("".join(f"file '{p}'\n" for p in parti))
        sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista,
            "-c", "copy", joined])
    else:
        # xfade dove c'è una transizione (fade, fadewhite, slideup, zoomin, smoothleft, ...), concat altrove
        ins, fl, cur, B = [], [], "i0", 0.0
        for k, p in enumerate(parti):
            ins += ["-i", p]
            fl.append(f"[{k}:v]fps={FPS},format=yuv420p,setsar=1,settb=AVTB[i{k}]")  # basi temporali e pixel quadrati uguali per xfade e concat
        for k in range(1, len(parti)):
            B += seq[k - 1]["dur"]
            tr = seq[k].get("transizione")
            if tr:
                fl.append(f"[{cur}][i{k}]xfade=transition={tr.get('tipo', 'fade')}:duration={tr['dur']}:"
                          f"offset={B:.3f},settb=AVTB[x{k}]")
            else:
                fl.append(f"[{cur}][i{k}]concat=n=2:v=1:a=0,settb=AVTB[x{k}]")
            cur = f"x{k}"
        sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *ins, "-filter_complex", ";".join(fl),
            "-map", f"[{cur}]", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p",
            joined])
    T = sum(c["dur"] for c in cfg["tagli"]) + (cfg["cartello"]["dur"] if cfg.get("cartello") else 0)

    # 2. testi e logo come PNG, sovrapposti con dissolvenze
    inputs, filtri, last = ["-i", joined], [], "0:v"
    # 1b. effetti video su fondo nero o bianco (esplosioni, linee cinetiche) fusi sul montaggio in RGB:
    #     «screen» per i fondi neri (il nero non cambia nulla), «multiply» per i fondi bianchi.
    #     fx: [{src, in, dur, t0, modo, opacita, speed, larghezza (px sul 9:16; assente = tutto schermo),
    #           cx, cy (px sul 9:16), stira (deforma a tutto schermo), inverti, colore (filtro ffmpeg extra)}]
    fx = cfg.get("fx", [])
    if fx:
        dy = (1920 - H) / 2
        filtri.append(f"[0:v]fps={FPS},format=gbrp[g0]")
        for j, e in enumerate(fx):
            sp = e.get("speed", 1.0)
            inputs += ["-ss", f"{e.get('in', 0)}", "-t", f"{e['dur'] * sp + 0.2:.3f}", "-i", e["src"]]
            modo = e.get("modo", "screen")
            bg = "white" if modo == "multiply" else "black"
            pre = f"[{j + 1}:v]setpts=(PTS-STARTPTS)/{sp},fps={FPS}," + ("negate," if e.get("inverti") else "") + \
                  (f"{e['colore']}," if e.get("colore") else "")
            if e.get("larghezza"):
                lw = int(e.get("larghezza_45", e["larghezza"]) if H != 1920 else e["larghezza"]) // 2 * 2
                filtri.append(pre + f"scale={lw}:-2[fs{j}]")
                filtri.append(f"color=c={bg}:s={W}x{H}:r={FPS}:d={e['dur']:.3f}[cv{j}]")
                cy = e.get("cy_45", e.get("cy", 960)) if H != 1920 else e.get("cy", 960)   # cy_45: posizione nel 4:5
                filtri.append(f"[cv{j}][fs{j}]overlay=x={e.get('cx', 540) - lw / 2:.0f}:y={cy - dy:.0f}-h/2"
                              f":shortest=1,format=gbrp[fp{j}]")
            elif e.get("stira"):
                filtri.append(pre + f"scale={W}:{H},format=gbrp[fp{j}]")
            else:
                filtri.append(pre + f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},format=gbrp[fp{j}]")
            filtri.append(f"[fp{j}]trim=duration={e['dur']:.3f},setpts=PTS-STARTPTS,"
                          f"tpad=start_duration={e['t0']:.3f}:color={bg},tpad=stop_mode=add:stop_duration={T:.3f}:color={bg},"
                          f"trim=duration={T:.3f},setpts=PTS-STARTPTS[f{j}]")
            filtri.append(f"[g{j}][f{j}]blend=all_mode={modo}:all_opacity={e.get('opacita', 1.0)}[g{j + 1}]")
        filtri.append(f"[g{len(fx)}]format=yuv420p[fxout]")
        last = "fxout"
    F = len(fx)
    # 1c. grafiche animate con trasparenza (MOV ProRes 4444 con trasparenza), fatte sul 9:16:
    #     nel 4:5 si ritagliano al centro come il girato, così restano allineate (tenerle tra y 285 e 1635).
    #     sovrapposizioni: [{src, t0 (secondi sul montaggio)}]
    for j, s in enumerate(cfg.get("sovrapposizioni", [])):
        inputs += ["-i", s["src"]]
        filtri.append(f"[{1 + F + j}:v]format=yuva444p,crop={W}:{H}:(iw-{W})/2:(ih-{H})/2,"
                      f"setpts=PTS-STARTPTS+{s['t0']}/TB[sv{j}]")
        filtri.append(f"[{last}][sv{j}]overlay=0:0:eof_action=pass:format=auto[so{j}]")
        last = f"so{j}"
    F += len(cfg.get("sovrapposizioni", []))
    fade = cfg.get("fade", 0.45)
    overlays = []
    for j, t in enumerate(cfg["testi"]):
        p = os.path.join(tmp, f"t{j:02d}.png")
        t = dict(t, y=y_formato(t.get("y", cfg["stili"][t.get("stile", "sub")].get("y", 0.68)), H, fmt))
        png_testo(t, W, H, cfg, p)
        overlays.append((p, t["t0"], t["t1"], t.get("fade", fade), cfg["stili"][t.get("stile", "sub")].get("sale", 0)))
    if cfg.get("logo"):
        lg = cfg["logo"]
        im = Image.open(lg["file"]).convert("RGBA")
        lw = int(W * lg["larghezza"])
        im = im.resize((lw, int(im.height * lw / im.width)), Image.LANCZOS)
        tela = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tela.paste(im, ((W - lw) // 2, int(y_formato(lg["y"], H, fmt) * H - im.height / 2)), im)
        p = os.path.join(tmp, "logo.png")
        tela.save(p)
        overlays.append((p, lg["t0"], lg.get("t1", T), lg.get("fade", 0.6), 0))
    if cfg.get("velo"):  # scurisce il finale sotto logo e CTA
        v = cfg["velo"]
        p = os.path.join(tmp, "velo.png")
        Image.new("RGBA", (W, H), (0, 0, 0, int(255 * v["opacita"]))).save(p)
        overlays.insert(0, (p, v["t0"], v.get("t1", T), v.get("fade", 0.8), 0))
    for k, (p, t0, t1, fd, sale) in enumerate(overlays):
        inputs += ["-loop", "1", "-t", f"{T:.3f}", "-i", p]
        idx = k + 1 + F
        fo = max(t1 - fd, t0)
        fades = f"fade=t=in:st={t0}:d={fd}:alpha=1"
        if t1 < T - 0.01:
            fades += f",fade=t=out:st={fo}:d={fd}:alpha=1"
        filtri.append(f"[{idx}:v]format=rgba,{fades}[o{k}]")
        oy = f"'{sale}*max(0,1-(t-{t0})/{fd})'" if sale else "0"
        filtri.append(f"[{last}][o{k}]overlay=x=0:y={oy}:enable='between(t,{t0},{t1})'[v{k}]")
        last = f"v{k}"
    if cfg.get("livello"):  # sottotitoli e grafiche animati, generati fotogramma per fotogramma (kit/livello_testi.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import livello_testi as lt
        lv = cfg["livello"]
        mov = lt.genera(os.path.join(tmp, "livello.mov"), W, H, T, [tuple(x) for x in lv["parole"]], lv["grafiche"],
                        lv["stili"], escludi=lv.get("escludi", []), **lv.get("opzioni", {}))
        inputs += ["-i", mov]
        filtri.append(f"[{last}][{len(overlays) + 1 + F}:v]overlay=0:0:format=auto[vl]")
        last = "vl"
    video = os.path.join(tmp, "video.mp4")
    sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(filtri),
        "-map", f"[{last}]", "-t", f"{T:.3f}", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
        "-pix_fmt", "yuv420p", video])

    # 3. audio: voce in primo piano, musica sotto con sidechain, -14 LUFS
    a = cfg["audio"]
    if isinstance(a.get("voce"), list):
        # collage della voce: pezzi {src, in, dur, at} (at = secondi sul montaggio), ognuno livellato a -16 LUFS,
        # così la voce fuori campo e l'audio delle clip col presentatore suonano allo stesso volume
        ins, fl = [], []
        for k, pz in enumerate(a["voce"]):
            ins += ["-i", pz["src"]]
            ms = int(pz["at"] * 1000)
            fl.append(f"[{k}:a]aformat=sample_rates=48000:channel_layouts=mono,atrim={pz['in']}:{pz['in'] + pz['dur']},"
                      f"asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-2,afade=t=in:d=0.02,"
                      f"afade=t=out:st={max(pz['dur'] - 0.04, 0)}:d=0.04,adelay={ms}|{ms}[p{k}]")
        fl.append("".join(f"[p{k}]" for k in range(len(a["voce"]))) +
                  f"amix=inputs={len(a['voce'])}:normalize=0:duration=longest[vx]")
        voce = os.path.join(tmp, "voce_collage.wav")
        sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *ins, "-filter_complex", ";".join(fl),
            "-map", "[vx]", "-ar", "48000", voce])
        a = dict(a, voce=voce, voce_offset=0)
    vms = int(a.get("voce_offset", 0.3) * 1000)
    fade_mus = max(T - 1.5, 0)
    out = os.path.join(base, cfg.get("uscita", "video/ad") + f"_{fmt}.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if a.get("mix") and a.get("sostituisci"):
        a = dict(a, mix=sostituisci_voce(a, T, tmp))
    if a.get("mix"):
        # guadagno fisso (niente compressione né loudnorm dinamico): il mix resta identico, solo portato a -14 LUFS
        mis = subprocess.run(["ffmpeg", "-nostdin", "-i", a["mix"], "-t", f"{T:.3f}", "-af", "ebur128", "-f", "null", "-"],
                             capture_output=True, text=True).stderr
        lufs = float(mis.rsplit("I:", 1)[1].split("LUFS")[0])
        fc = (f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{T},asetpts=PTS-STARTPTS,"
              f"volume={-14 - lufs:.2f}dB,alimiter=limit=0.84:attack=2:release=60:level=false,"
              f"afade=t=out:st={max(T - 0.6, 0)}:d=0.6[a]")
        ain = ["-i", a["mix"]]
    elif a.get("musica"):
        fc = (f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={vms}|{vms},highpass=f=80,"
              f"acompressor=threshold=-18dB:ratio=3:makeup=2,apad=whole_dur={T},asplit=2[voce][key];"
              f"[2:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{T},"
              f"afade=t=out:st={fade_mus}:d=1.5,volume={a.get('volume_musica', 0.22)}[mus];"
              f"[mus][key]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=350[musd];"
              f"[voce][musd]amix=inputs=2:normalize=0:duration=longest,atrim=0:{T},"
              f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
        ain = ["-i", a["voce"], "-stream_loop", "-1", "-i", a["musica"]]
    else:
        fc = (f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={vms}|{vms},highpass=f=80,"
              f"acompressor=threshold=-18dB:ratio=3:makeup=2,apad=whole_dur={T},atrim=0:{T},"
              f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
        ain = ["-i", a["voce"]]
    sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", video, *ain, "-filter_complex", fc,
        "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-b:v", "8M", "-maxrate", "10M",
        "-bufsize", "16M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{T:.3f}",
        "-movflags", "+faststart", out])
    shutil.rmtree(tmp, ignore_errors=True)  # i file intermedi (livello testi in PNG) pesano più di 1 GB per render
    print(out, f"{T:.2f}s")


if __name__ == "__main__":
    main()
