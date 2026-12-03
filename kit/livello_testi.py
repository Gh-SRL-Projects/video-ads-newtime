#!/usr/bin/env python3
"""Livello testi animato: sottotitoli e grafiche disegnati fotogramma per fotogramma con Pillow
e codificati come video trasparente (PNG in .mov), da sovrapporre al montaggio in un solo passaggio.

Animazioni
- sottotitoli a frase intera (mai una parola alla volta): entrata con salita, dissolvenza e leggero
  ingrandimento, uscita rapida; la parola pronunciata si accende in sincrono con la voce;
- grafiche (frasi chiave): entrata «a molla» (0,6 → 1,06 → 1), uscita in dissolvenza; mentre una grafica
  è a schermo le parole che contiene non compaiono nei sottotitoli.
"""
import difflib, re, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FPS = 30
DEBOLI = set("il lo la i gli le un una e o ma di a da in con su per tra fra che del della dei delle al alla ai "
             "sul sui nel nei se si ti tu non è tuo tua hai".split())


def norm(w):
    return re.sub(r"[^a-zàèéìòù0-9]", "", w.lower().replace("'", ""))


def allinea(script, parole_whisper):
    """Assegna a ogni parola dello script (testo esatto del cliente) i tempi delle parole di Whisper.
    parole_whisper: [(parola, inizio_s)]. Ritorna [(parola_script, inizio, fine)]."""
    sw = script.split()
    a, b = [norm(w) for w in sw], [norm(w) for w, _ in parole_whisper]
    t = [None] * len(sw)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            t[blk.a + k] = parole_whisper[blk.b + k][1]
    # parole senza corrispondenza: interpolate tra le vicine
    for i in range(len(t)):
        if t[i] is None:
            j = i
            while j < len(t) and t[j] is None:
                j += 1
            t0 = t[i - 1] if i > 0 else 0.0
            t1 = t[j] if j < len(t) else t0 + 0.4 * (j - i + 1)
            for k in range(i, j):
                t[k] = t0 + (t1 - t0) * (k - i + 1) / (j - i + 1)
    # Whisper a volte dà lo stesso inizio a 2-3 parole di fila: le distribuisco (in base alla lunghezza)
    # fino alla parola successiva, così l'evidenziazione scorre invece di saltare
    i = 0
    while i < len(t):
        j = i
        while j + 1 < len(t) and t[j + 1] - t[i] < 0.06:
            j += 1
        if j > i:
            t_fine = t[j + 1] if j + 1 < len(t) else t[i] + 0.25 * (j - i + 1)
            lung = [len(norm(w)) + 1 for w in sw[i:j + 1]]
            acc = 0
            for k in range(i, j + 1):
                t[k] = t[i] + (t_fine - t[i]) * 0.9 * acc / sum(lung)
                acc += lung[k - i]
        i = j + 1
    out = []
    for i, w in enumerate(sw):
        fine = t[i + 1] if i + 1 < len(t) and t[i + 1] - t[i] < 1.2 else t[i] + 0.45
        out.append((w, t[i], fine))
    return out


def frasi(parole, escludi=(), max_parole=6, max_car=34, min_parole=3, max_unione=1.45):
    """Spezza le parole in frasi brevi; salta quelle coperte da una grafica (escludi = [(t0, t1)])."""
    out, cur = [], []
    for w, a, b in parole:
        coperta = any(e0 - 0.05 <= a < e1 for e0, e1 in escludi)
        if coperta:
            if cur:
                out.append(cur); cur = []
            continue
        cur.append((w, a, b))
        lung = len(" ".join(x[0] for x in cur))
        # a capo sulla punteggiatura o quando la frase è lunga, ma mai dopo un articolo o una preposizione
        if w[-1] in ".?!,:;" or ((len(cur) >= max_parole or lung >= max_car) and norm(w) not in DEBOLI):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    # frasi di una o due parole (es. «in cotto,») unite alla precedente se attaccate e se ci stanno
    unite = []
    for fr in out:
        prev = unite[-1] if unite else None
        if (prev and len(fr) <= 2 and fr[0][1] - prev[-1][2] < 0.4 and prev[-1][0][-1] not in ".?!"
                and len(" ".join(x[0] for x in prev + fr)) <= max_car * max_unione):
            unite[-1] = prev + fr
        else:
            unite.append(fr)
    # niente sottotitoli di una o due parole sole (richiesta del cliente del solare); min_parole=1 li tiene tutti
    return [fr for fr in unite if len(fr) >= min_parole]


def _tacche(d, x0, y0, x1, y1, col, L, w):
    for x, y, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        d.line([(x, y), (x + sx * L, y)], fill=col, width=w)
        d.line([(x, y), (x, y + sy * L)], fill=col, width=w)


def ease_out(p):
    p = max(0.0, min(1.0, p)); return 1 - (1 - p) ** 3


def molla(p):  # 0 → 1 con piccolo superamento
    p = max(0.0, min(1.0, p))
    return 0.6 + 0.46 * ease_out(p / 0.7) if p < 0.7 else 1.06 - 0.06 * ease_out((p - 0.7) / 0.3)


def carica_font(path, size, peso=None):
    """Font, anche variabile: peso = valore dell'asse Weight (es. 600 per Space Grotesk, 800 per Orbitron)."""
    f = ImageFont.truetype(path, size)
    if peso:
        try:
            f.set_variation_by_axes([peso])
        except Exception:
            pass
    return f


class Stile:
    def __init__(self, d):
        self.d = d
        self.f = carica_font(d["font"], d["size"], d.get("peso"))

    def __getitem__(self, k):
        return self.d[k]

    def get(self, k, v=None):
        return self.d.get(k, v)


def _righe(draw, parole, f, maxw):
    """Una riga se ci sta, altrimenti due righe bilanciate (la prima mai più corta della seconda di molto)."""
    lung = lambda r: draw.textlength(" ".join(x[0] for x in r), font=f)
    if lung(parole) <= maxw or len(parole) < 2:
        return [parole]
    tagli = [k for k in range(1, len(parole)) if norm(parole[k - 1][0]) not in DEBOLI] or list(range(1, len(parole)))
    k = min(tagli, key=lambda k: (max(lung(parole[:k]), lung(parole[k:])) > maxw,
                                  abs(lung(parole[:k]) - lung(parole[k:]) * 1.08)))
    return [parole[:k], parole[k:]]


def disegna_frase(parole, st, W, t, chiavi, maiuscolo):
    """Immagine RGBA della frase al tempo t, con la parola pronunciata evidenziata."""
    f = st.f
    tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    tok = [((w.upper() if maiuscolo else w), a, b) for w, a, b in parole]
    righe = _righe(tmp, tok, f, W * st.get("maxw", 0.82))
    lh = int(f.size * st.get("interlinea", 1.2))
    sp = tmp.textlength(" ", font=f) + (10 if st.get("box_attiva") else 0)
    larg = max(tmp.textlength(" ".join(x[0] for x in r), font=f) + sp * len(r) for r in righe)
    px, py = st.get("pad", (34, 20))
    if st.get("barra"):
        larg += 16
    asc, desc = f.getmetrics()  # alcuni font (Anton) disegnano le lettere più in basso della riga: serve più tela
    Wi, Hi = int(larg + 2 * px + 40), int(lh * (len(righe) - 1) + max(lh, asc + desc) + 2 * py + 30)
    img = Image.new("RGBA", (Wi, Hi), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if st.get("box"):
        d.rounded_rectangle([20, 15, Wi - 20, Hi - 15], radius=st.get("radius", 16), fill=tuple(st["box"]))
    if st.get("barra"):  # filetto verticale a sinistra, da sottopancia
        d.rectangle([20, 15, 30, Hi - 15], fill=tuple(st["barra"]))
    if st.get("cornice"):  # tacche agli angoli del riquadro, stile interfaccia
        _tacche(d, 20, 15, Wi - 20, Hi - 15, tuple(st["cornice"]), 22, 4)
    ombra = Image.new("RGBA", (Wi, Hi), (0, 0, 0, 0)) if st.get("ombra") else None
    do = ImageDraw.Draw(ombra) if ombra else None
    y = 15 + py
    for r in righe:
        x = (Wi - sum(tmp.textlength(w, font=f) for w, _, _ in r) - sp * (len(r) - 1)) / 2
        if st.get("allinea") == "sinistra":
            x = 20 + px + (16 if st.get("barra") else 0)
        for w, a, b in r:
            wl = tmp.textlength(w, font=f)
            attiva = a <= t < b
            if attiva and st.get("sottolinea_attiva"):
                d.rectangle([x, y + f.size * 1.1, x + wl, y + f.size * 1.1 + 7], fill=tuple(st["sottolinea_attiva"]))
            chiave = norm(w) in chiavi
            col = tuple(st["colore"])
            if chiave:
                col = tuple(st.get("chiave", st["colore"]))
            if attiva:
                if st.get("box_attiva"):
                    d.rounded_rectangle([x - 8, y + f.size * 0.06, x + wl + 8, y + f.size * 1.16], radius=10,
                                        fill=tuple(st["box_attiva"]))
                    col = tuple(st.get("colore_attiva", col))
                else:
                    col = tuple(st.get("colore_attiva", col))
            kw = dict(stroke_width=st["contorno"][0], stroke_fill=tuple(st["contorno"][1])) if st.get("contorno") else {}
            if do is not None:
                do.text((x, y + 4), w, font=f, fill=(0, 0, 0, st["ombra"]))
            d.text((x, y), w, font=f, fill=col, **kw)
            x += wl + sp
        y += lh
    if ombra is not None:
        img = Image.alpha_composite(ombra.filter(ImageFilter.GaussianBlur(7)), img)
    return img


def disegna_grafica(testo, st, W, maiuscolo):
    f = st.f
    # rimpicciolisce il font finché la riga più lunga sta nell'84% della larghezza (margini laterali ampi)
    tmp0 = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    righe0 = [r.replace("[", "").replace("]", "") for r in testo.split("\n")]
    righe0 = [r.upper() if maiuscolo else r for r in righe0]
    while max(tmp0.textlength(r, font=f) for r in righe0) + 2 * st.get("pad", (44, 24))[0] > W * 0.84 and f.size > 30:
        f = carica_font(st["font"], f.size - 2, st.get("peso"))
    tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    righe = []
    for riga in testo.split("\n"):
        parti, acc = [], False
        for w in riga.split():
            a = acc or "[" in w
            acc = (acc or "[" in w) and "]" not in w
            parti.append((w.replace("[", "").replace("]", "").upper() if maiuscolo else w.replace("[", "").replace("]", ""), a))
        righe.append(parti)
    lh = int(f.size * st.get("interlinea", 1.1))
    sp = tmp.textlength(" ", font=f)
    larg = max(tmp.textlength(" ".join(w for w, _ in r), font=f) for r in righe)
    px, py = st.get("pad", (44, 24))
    asc, desc = f.getmetrics()
    Wi, Hi = int(larg + 2 * px + 40), int(lh * (len(righe) - 1) + max(lh, asc + desc) + 2 * py + 30)
    img = Image.new("RGBA", (Wi, Hi), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if st.get("box"):
        d.rounded_rectangle([20, 15, Wi - 20, Hi - 15], radius=st.get("radius", 18), fill=tuple(st["box"]),
                            outline=tuple(st["bordo"]) if st.get("bordo") else None, width=3)
        if st.get("cornice"):
            _tacche(d, 20, 15, Wi - 20, Hi - 15, tuple(st["cornice"]), 30, 6)
        if st.get("barra"):
            d.rounded_rectangle([20, 15, 32, Hi - 15], radius=6, fill=tuple(st["barra"]))
    if st.get("ombra"):
        om = Image.new("RGBA", (Wi, Hi), (0, 0, 0, 0)); dd = ImageDraw.Draw(om)
    y = 15 + py
    for r in righe:
        x = (Wi - tmp.textlength(" ".join(w for w, _ in r), font=f)) / 2
        if st.get("allinea") == "sinistra":
            x = 20 + px + (14 if st.get("barra") else 0)
        for w, a in r:
            wl = tmp.textlength(w, font=f)
            if a and st.get("box_chiave"):
                d.rounded_rectangle([x - 14, y + f.size * 0.04, x + wl + 14, y + f.size * 1.2], radius=12,
                                    fill=tuple(st["box_chiave"]))
            elif st.get("ombra"):
                dd.text((x, y + 4), w, font=f, fill=(0, 0, 0, st["ombra"]))
            d.text((x, y), w, font=f, fill=tuple(st["chiave"] if a else st["colore"]))
            x += wl + sp
        y += lh
    if st.get("ombra"):
        img = Image.alpha_composite(om.filter(ImageFilter.GaussianBlur(8)), img)
    return img


def y_formato(y, H):
    if H == 1920:
        return y
    top = (1920 - H) / 2
    yy = min(max(y * 1920, top + 0.12 * H), top + 0.86 * H)
    return (yy - top) / H


def incolla(canvas, img, cx, cy, scala, alpha):
    if scala != 1:
        img = img.resize((max(1, int(img.width * scala)), max(1, int(img.height * scala))), Image.BILINEAR)
    if alpha < 1:
        a = img.getchannel("A").point(lambda v: int(v * alpha)); img = img.copy(); img.putalpha(a)
    canvas.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))


def genera(out, W, H, T, parole, grafiche, stili, escludi=(), chiavi=(), maiuscolo_sub=False, maiuscolo_gra=False,
           fade_in=0.32, fade_out=0.16, sale=36, scala0=0.94, max_parole=6, max_car=34, elementi=(), min_parole=3,
           max_unione=1.45):
    """parole: [(parola, inizio, fine)] dello script; grafiche: [dict(t0, t1, testo)];
    escludi: altri intervalli senza sottotitoli (es. il cartello finale, che ha già il suo testo)."""
    sub, gra = Stile(stili["sub"]), Stile(stili["grafica"])
    chiavi = {norm(c) for c in chiavi}
    fr = frasi(parole, escludi=[(g["t0"], g["t1"]) for g in grafiche] + [tuple(e) for e in escludi],
               max_parole=max_parole, max_car=max_car, min_parole=min_parole,
               max_unione=max_unione)
    # ogni frase resta fino all'arrivo della successiva (massimo 0,6 s di coda), senza sovrapporsi
    eventi = []
    for i, p in enumerate(fr):
        t0 = p[0][1] - 0.08
        t1 = p[-1][2] + 0.6
        if i + 1 < len(fr):
            t1 = min(t1, fr[i + 1][0][1] - 0.08 - fade_out)
        for e0, e1 in list(escludi) + [(g["t0"], g["t1"]) for g in grafiche]:
            if t0 < e0 < t1:
                t1 = e0 - fade_out
        eventi.append((t0, max(t1, t0 + 0.5), p))
    cache = {}
    gimg = [(g, disegna_grafica(g["testo"], gra, W, maiuscolo_gra)) for g in grafiche]
    ys = y_formato(stili["sub"].get("y", 0.63), H) * H
    if H != 1920 and stili["sub"].get("y_45"):  # posizione dedicata nel 4:5
        ys = stili["sub"]["y_45"] * H
    proc = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba",
                             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "png", "-pix_fmt", "rgba", out],
                            stdin=subprocess.PIPE)
    vuoto = Image.new("RGBA", (W, H), (0, 0, 0, 0)).tobytes()
    from elementi_grafici import Elementi
    el = Elementi(list(elementi), W, H, T, stili["grafica"]["font"], y_formato)
    for n in range(int(round(T * FPS))):
        t = n / FPS
        attivi = [e for e in eventi if e[0] <= t < e[1] + fade_out]
        ga = [(g, im) for g, im in gimg if g["t0"] <= t < g["t1"] + 0.25]
        if not attivi and not ga and not el.attivi(t):
            proc.stdin.write(vuoto); continue
        c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        el.disegna(c, t)
        for t0, t1, p in attivi:
            pin = ease_out((t - t0) / fade_in)
            pout = 1 - max(0.0, (t - t1) / fade_out)
            k = (t0, next((j for j, (_, a, b) in enumerate(p) if a <= t < b), -1))
            if k not in cache:
                cache[k] = disegna_frase(p, sub, W, t, chiavi, maiuscolo_sub)
            cx = W / 2 if sub.get("allinea") != "sinistra" else sub.get("margine", 40) + cache[k].width / 2 - 40 * (1 - pin)
            incolla(c, cache[k], cx, ys + (sale if sub.get("allinea") != "sinistra" else 0) * (1 - pin),
                    scala0 + (1 - scala0) * pin, max(0.0, min(pin, pout)))
        for g, im in ga:
            p = (t - g["t0"]) / 0.42
            pout = 1 - max(0.0, (t - g["t1"]) / 0.25)
            gx = W / 2 if gra.get("allinea") != "sinistra" else gra.get("margine", 40) + im.width / 2 * molla(p)
            incolla(c, im, gx, y_formato(g.get("y", stili["grafica"].get("y", 0.19)), H) * H,
                    molla(p), max(0.0, min(ease_out(p * 2.2), pout)))
        proc.stdin.write(c.tobytes())
    proc.stdin.close(); proc.wait()
    return out
