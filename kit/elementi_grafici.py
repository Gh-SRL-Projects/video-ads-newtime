"""Elementi grafici animati per il livello testi (kit/livello_testi.py), disegnati con Pillow.

Tipi (tempi in secondi sul montaggio, y = centro verticale pensato sul 9:16):
- barra:  barra di avanzamento in alto per tutta la durata          {tipo, colore, h}
- rec:    angoli da inquadratura, pallino REC che lampeggia, timecode {tipo, t0, t1}
- chip:   etichetta a pillola con icona animata                       {tipo, t0, t1, icona, testo, y, fondo, colore, accento}
          icone: pin, sole, check, croce, freccia_giu, casa, fulmine
- timbro: timbro che «sbatte» sullo schermo, inclinato                {tipo, t0, t1, testo, colore}
- flash:  lampo bianco (impatto)                                      {tipo, t0, dur}
Stile «vlog» (A):
- sticker:  adesivo bianco inclinato con icona, entra con rimbalzo e oscillazione   {testo, icona, y, angolo, size}
- cerchio:  cerchio a pennarello che si disegna attorno a un punto   {cx, cy, rx, ry (px sul 9:16), colore}
            traccia: [[t, cx, cy], ...] lo fa seguire un punto che si muove nel girato; segno: «croce» | «check»
            aggiunge un bollino ✗/✓ in alto a destra (colore_segno, r_segno)
- azione:   linee d'azione da fumetto attorno a un punto (impatto)   {cx, cy, colore}
Stile «documentario» (B):
- bande:     bande nere cinematografiche (non usarle: il cliente non le vuole)   {h}
- vignetta:  bordi scuri
- sottopancia: barra che scorre da sinistra con testo maiuscolo      {testo, y, fondo, colore, accento}
- barrato:  testo che viene barrato da una linea rossa               {testo, y}
- fascia:   fascia a tutta larghezza tipo «ultima ora» (impatto)     {testo, y, fondo, colore}
Stile «spot TV» (C):
- segmenti: barra di avanzamento a segmenti                          {n, colore}
- badge:    cerchio con icona, anello che si espande, etichetta sotto {icona, testo, y, fondo, colore}
- onda:     onde d'urto e schegge di ghiaccio (impatto)              {cx, cy}
- slam:     scritta enorme che «sbatte» con scie                      {testo, y, colore, chiave}
- cartone:  cartello a tutto schermo che entra a tendina diagonale, righe giganti scalate  {righe, fondo, colori, font}
Stile «futuristico» (D):
- hud:        angoli da mirino, riga di stato in alto, linea di scansione lenta   {testo, colore}
- scansione:  linea luminosa che attraversa lo schermo dall'alto in basso lasciando una griglia   {dur, colore}
- strato:     riquadro luminoso attorno a uno strato del coppo + etichetta collegata sotto lo stack
              {x0, x1, y, h (px sul 9:16), testo, y_etichetta, colore}
- raggio:     raggio di sole che scende fino a un punto, con particelle   {da: [x, y], a: [x, y], colore}
- ologramma:  immagine PNG che fluttua con alone e righe di scansione   {file, cx, cy, larghezza}
- tag:        etichetta a vetro con bordo e tacche, testo tecnico ed eventuale icona   {testo, icona, y, colore}
Schemi tecnici (stile progetto: linee sottili su pannello scuro, si disegnano progressivamente):
- sezione:  sezione del tetto: fila di coppi e un pannello tradizionale che sporge; etichette che si accendono a tempo
            {y, colore, accento, etichette: [[t, testo], ...]}
- flusso:   schema del funzionamento SOLE → CELLA FOTOVOLTAICA → CASA con impulsi di energia lungo le frecce
            {y, colore, accento, nodi: [[icona, testo], ...]}
Stile «infografica blueprint» (schemi a linee chiare su fondo blu disegno tecnico, etichette Oswald):
- tavola:    cornice con tacche agli angoli e cartiglio in alto a destra («TAV. 01» + titolo)   {numero, titolo, colore, accento}
- skyline:   centro storico a linee (case con tetti a coppi, campanile, cupola) che si disegna da sinistra a destra;
             a «t_pin» cade un segnaposto sul tetto centrale   {y, colore, accento, t_pin, dur_disegno}
- strati:    spaccato del coppo: strati ad arco che scendono uno alla volta con l'etichetta a destra; «evidenzia» accende
             un'etichetta, a «t_luce» il sole manda la luce fino alla cella che si accende, a «t_energia» gli impulsi
             scendono dalla cella alla scatola di giunzione
             {y, passo, strati: [[t, testo, colore | "cella" | "box", spessore]], evidenzia: [[t0, t1, k]], cella (indice),
              t_luce, t_energia, colore, accento}
- confronto: due coppi affiancati, uguali, con etichetta sotto e segno «=» tra i due   {y, sinistra, destra, t_uguale}
Stile «ignorante» (fumetto):
- boom:       esplosione da fumetto a punte con scritta (es. «BOOM!»), entra di colpo e respira   {testo, font, size, r, y, fuori, dentro, colore}
- raggiera:   raggi che ruotano piano dietro un titolo, sfumati al bordo   {y, r, colore_raggi, alpha_raggi, n_raggi, vel_raggi}
- timbro con «fondo»: timbro dritto a fondo pieno   {testo, fondo, colore (bordo), colore_testo, font, size}
Stile «boomer» (Windows Movie Maker, WordArt anni 2000):
- wordart:    scritta WordArt (riempimento arcobaleno|oro|blu|fuoco|argento|verde, bordo, estrusione 3D, ombra, lucido;
              forma dritta|onda|arco) che entra con zoom|gira|vola_sx|vola_dx|vola_su|rimbalzo|macchina, poi dondola;
              stelline: brillantini attorno   {testo, font, size, y, x, riempimento, forma, entrata, dur_in, stelline}
- fuochi:     fuochi d'artificio con scia e gravità   {scoppi: [[t, x, y], ...], raggio}
Stile «cinema» (rap-rock):
- titolo:     righe da film che entrano lente (0,6 s), salgono e stringono la spaziatura; linea d'accento tra le righe,
              riflesso di luce che passa una volta   {righe: [[testo, size, font, colore], ...], y, linea, riflesso, entrata}
Chiusura (tutti gli stili):
- chiusura:   sopra l'ultima scena: sfumatura scura in basso, logo, pulsante «Scopri di più» con freccia che pulsa, riga sotto
              {logo, bottone, sotto, accento, font, slam (il logo sbatte), raggi (raggiera dietro il logo)}
              cursore: secondi da t0 del clic di un cursore sul pulsante (arriva da destra, il pulsante si abbassa);
              t_sotto: secondi da t0 in cui compare la riga sotto (default 0,8); size_sotto (default 38)
"""
import random
import math, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SS = 2  # supercampionamento delle icone


def _ease(p):
    p = max(0.0, min(1.0, p)); return 1 - (1 - p) ** 3


def _molla(p):
    p = max(0.0, min(1.0, p))
    return 0.5 + 0.58 * _ease(p / 0.65) if p < 0.65 else 1.08 - 0.08 * _ease((p - 0.65) / 0.35)


def icona(nome, s, col, acc, fase):
    """Icona quadrata s×s; fase = secondi dall'entrata (per le animazioni interne)."""
    S = s * SS
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2
    w = max(3, S // 14)
    if nome == "sole":
        r = S * 0.2
        d.ellipse([c - r, c - r, c + r, c + r], fill=acc)
        rot = fase * 0.9
        for k in range(8):
            a = rot + k * math.pi / 4
            l0, l1 = S * 0.3, S * (0.42 + 0.03 * math.sin(fase * 6 + k))
            d.line([(c + l0 * math.cos(a), c + l0 * math.sin(a)), (c + l1 * math.cos(a), c + l1 * math.sin(a))],
                   fill=acc, width=w)
    elif nome == "pin":
        dy = -S * 0.06 * abs(math.sin(fase * 5)) * max(0.0, 1 - fase / 1.2)
        r = S * 0.26
        cy = S * 0.4 + dy
        d.ellipse([c - r, cy - r, c + r, cy + r], fill=acc)
        d.polygon([(c - r * 0.82, cy + r * 0.5), (c + r * 0.82, cy + r * 0.5), (c, S * 0.88 + dy)], fill=acc)
        d.ellipse([c - r * 0.42, cy - r * 0.42, c + r * 0.42, cy + r * 0.42], fill=col)
    elif nome in ("check", "croce"):
        d.ellipse([S * 0.08, S * 0.08, S * 0.92, S * 0.92], fill=acc)
        p = _ease(fase / 0.35)
        if nome == "check":
            pts = [(S * 0.28, S * 0.52), (S * 0.44, S * 0.67), (S * 0.73, S * 0.36)]
            seg1 = min(1.0, p * 2); seg2 = max(0.0, p * 2 - 1)
            a, b, e = pts
            d.line([a, (a[0] + (b[0] - a[0]) * seg1, a[1] + (b[1] - a[1]) * seg1)], fill=col, width=w * 2)
            if seg2 > 0:
                d.line([b, (b[0] + (e[0] - b[0]) * seg2, b[1] + (e[1] - b[1]) * seg2)], fill=col, width=w * 2)
        else:
            k = S * 0.2 * p
            d.line([(c - k, c - k), (c + k, c + k)], fill=col, width=w * 2)
            d.line([(c - k, c + k), (c + k, c - k)], fill=col, width=w * 2)
    elif nome == "freccia_giu":
        dy = S * 0.08 * math.sin(fase * 7)
        d.rectangle([c - S * 0.08, S * 0.14 + dy, c + S * 0.08, S * 0.58 + dy], fill=acc)
        d.polygon([(c - S * 0.3, S * 0.52 + dy), (c + S * 0.3, S * 0.52 + dy), (c, S * 0.88 + dy)], fill=acc)
    elif nome == "casa":
        d.polygon([(S * 0.12, S * 0.5), (c, S * 0.14), (S * 0.88, S * 0.5)], fill=acc)
        d.rectangle([S * 0.24, S * 0.48, S * 0.76, S * 0.86], fill=acc)
        on = 0.5 + 0.5 * math.sin(fase * 5)
        d.rectangle([S * 0.42, S * 0.6, S * 0.58, S * 0.86], fill=tuple(col[:3]) + (int(140 + 115 * on),))
    elif nome == "fulmine":
        g = 1 + 0.08 * math.sin(fase * 9)
        pts = [(0.58, 0.08), (0.24, 0.55), (0.48, 0.55), (0.38, 0.92), (0.78, 0.42), (0.53, 0.42), (0.66, 0.08)]
        d.polygon([(c + (x - 0.5) * S * g, c + (y - 0.5) * S * g) for x, y in pts], fill=acc)
    elif nome == "cella":
        # modulo fotovoltaico: griglia di celle che si accendono una dopo l'altra
        d.rectangle([S * 0.12, S * 0.2, S * 0.88, S * 0.8], outline=acc, width=w)
        for i in range(3):
            for j in range(3):
                x0, y0 = S * (0.18 + i * 0.235), S * (0.26 + j * 0.18)
                on = (fase * 3 - (i + j * 3) * 0.25) % 3 < 1.5
                d.rectangle([x0, y0, x0 + S * 0.19, y0 + S * 0.13], fill=acc if on else tuple(acc[:3]) + (90,))
    return im.resize((s, s), Image.LANCZOS)


def chip(e, W, fase, font):
    f = font
    tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    testo = e["testo"].upper() if e.get("maiuscolo") else e["testo"]
    tw = tmp.textlength(testo, font=f)
    s = int(f.size * 1.5)
    h = s + 24
    Wi = int(tw + s + 70)
    im = Image.new("RGBA", (Wi, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, Wi - 1, h - 1], radius=h // 2, fill=tuple(e.get("fondo", [255, 255, 255, 240])))
    ic = icona(e["icona"], s, tuple(e.get("fondo", [255, 255, 255, 255])), tuple(e.get("accento", [234, 91, 40, 255])), fase)
    im.alpha_composite(ic, (14, 12))
    d.text((s + 34, (h - f.size * 1.18) / 2), testo, font=f, fill=tuple(e.get("colore", [22, 32, 56, 255])))
    return im


def timbro_pieno(e, font):
    """Timbro con fondo pieno e testo centrato sull'inchiostro (righe misurate col bbox reale, va bene anche Anton)."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    righe = e["testo"].split("\n")
    bb = [tmp.textbbox((0, 0), r, font=font) for r in righe]
    gap = int(font.size * 0.16)
    tw = max(b[2] - b[0] for b in bb)
    th = sum(b[3] - b[1] for b in bb) + gap * (len(righe) - 1)
    px, py = e.get("pad", (56, 40))
    Wi, Hi = int(tw + 2 * px), int(th + 2 * py)
    im = Image.new("RGBA", (Wi + 24, Hi + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    col = tuple(e.get("colore", [234, 91, 40, 255]))
    d.rounded_rectangle([12, 14, Wi + 12, Hi + 14], radius=18, fill=(0, 0, 0, 90))   # ombra
    d.rounded_rectangle([4, 4, Wi + 4, Hi + 4], radius=18, fill=tuple(e["fondo"]), outline=col, width=10)
    d.rounded_rectangle([20, 20, Wi - 12, Hi - 12], radius=10, outline=col, width=3)
    y = 4 + py
    for r, b in zip(righe, bb):
        d.text((4 + (Wi - (b[2] - b[0])) / 2 - b[0], y - b[1]), r, font=font, fill=tuple(e.get("colore_testo", col)))
        y += b[3] - b[1] + gap
    return im


def boom(e, font):
    """Esplosione da fumetto: stella a punte (arancio fuori, giallo dentro) con la scritta al centro, dritta."""
    R = e.get("r", 330)
    S = 2 * R + 60
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rnd = random.Random(e.get("seme", 11))
    n = e.get("punte", 15)
    jit = [rnd.uniform(0.80, 1.0) for _ in range(n)]
    def stella(k, dx=0, dy=0):
        pts = []
        for i in range(2 * n):
            a = -math.pi / 2 + i * math.pi / n
            rr = R * k * (jit[i // 2] if i % 2 == 0 else 0.6)
            pts.append((S / 2 + dx + rr * math.cos(a), S / 2 + dy + rr * math.sin(a)))
        return pts
    d.polygon(stella(1.0, 10, 14), fill=(0, 0, 0, 110))
    d.polygon(stella(1.0), fill=tuple(e.get("fuori", [234, 91, 40, 255])), outline=(20, 20, 20, 255), width=8)
    d.polygon(stella(0.80), fill=tuple(e.get("dentro", [255, 214, 0, 255])))
    testo = e.get("testo", "BOOM!")
    f = font
    while d.textlength(testo, font=f) > R * 1.5 and f.size > 40:
        f = ImageFont.truetype(f.path, f.size - 6)
    d.text((S / 2 + 8, S / 2 + 10), testo, font=f, fill=(20, 20, 20, 255), anchor="mm")
    d.text((S / 2, S / 2), testo, font=f, fill=tuple(e.get("colore", [225, 30, 30, 255])), anchor="mm",
           stroke_width=e.get("bordo", 9), stroke_fill=(20, 20, 20, 255))
    return im


def timbro(e, font, fase):
    tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    righe = e["testo"].split("\n")
    lh = int(font.size * 1.05)
    tw = max(tmp.textlength(r, font=font) for r in righe)
    Wi, Hi = int(tw + 90), int(lh * len(righe) + 70)
    im = Image.new("RGBA", (Wi, Hi), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    col = tuple(e.get("colore", [234, 91, 40, 255]))
    d.rounded_rectangle([8, 8, Wi - 8, Hi - 8], radius=16, outline=col, width=9)
    d.rounded_rectangle([22, 22, Wi - 22, Hi - 22], radius=10, outline=col, width=3)
    y = 35
    for r in righe:
        d.text(((Wi - tmp.textlength(r, font=font)) / 2, y), r, font=font, fill=col)
        y += lh
    return im.rotate(e.get("angolo", -9), resample=Image.BICUBIC, expand=True)


def _fumetto_testo(d, xy, testo, font, col):
    d.text(xy, testo, font=font, fill=col)


def sticker(e, font, fase):
    tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    testo = e["testo"]
    tw = tmp.textlength(testo, font=font)
    s = int(font.size * 1.25) if e.get("icona") else 0
    pad = 30
    Wi, Hi = int(tw + s + (18 if s else 0) + 2 * pad), int(font.size * 1.25 + 2 * 22)
    im = Image.new("RGBA", (Wi + 24, Hi + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([14, 16, Wi + 14, Hi + 16], radius=22, fill=(0, 0, 0, 70))  # ombra
    d.rounded_rectangle([8, 8, Wi + 8, Hi + 8], radius=22, fill=tuple(e.get("fondo", [255, 255, 255, 255])),
                        outline=tuple(e.get("bordo", [255, 255, 255, 255])), width=4)
    x = 8 + pad
    if s:
        ic = icona(e["icona"], s, tuple(e.get("fondo", [255, 255, 255, 255])), tuple(e.get("accento", [234, 91, 40, 255])), fase)
        im.alpha_composite(ic, (int(x), int(8 + (Hi - s) / 2)))
        x += s + 18
    d.text((x, 8 + (Hi - font.size * 1.22) / 2), testo, font=font, fill=tuple(e.get("colore", [20, 20, 20, 255])))
    # testi dritti (richiesta del cliente: niente testi inclinati né movimenti strani); oscillazione solo se chiesta
    ang = e.get("angolo", 0) + (5 * math.exp(-fase * 5) * math.sin(fase * 22) if e.get("oscilla") else 0)
    return im.rotate(ang, resample=Image.BICUBIC, expand=True)


def _pennarello(d, pts, col, w):
    for a, b in zip(pts, pts[1:]):
        d.line([a, b], fill=col, width=w)
    for x, y in pts[:: max(1, len(pts) // 60)]:
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=col)


def _font(path, size, peso=None):
    f = ImageFont.truetype(path, size)
    if peso:
        try:
            f.set_variation_by_axes([peso])
        except Exception:
            pass
    return f


def _tacche(d, x0, y0, x1, y1, col, L, w):
    for x, y, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        d.line([(x, y), (x + sx * L, y)], fill=col, width=w)
        d.line([(x, y), (x, y + sy * L)], fill=col, width=w)


# --- stile «boomer» (Windows Movie Maker / WordArt anni 2000)
WORDART_COLORI = {
    "oro": [(255, 247, 170), (243, 190, 40), (255, 226, 92), (176, 104, 8)],
    "blu": [(225, 248, 255), (90, 190, 255), (20, 90, 220), (8, 40, 140)],
    "fuoco": [(255, 250, 150), (255, 200, 40), (255, 110, 20), (200, 20, 10)],
    "argento": [(255, 255, 255), (190, 196, 206), (245, 247, 250), (110, 116, 128)],
    "verde": [(220, 255, 180), (110, 220, 60), (40, 160, 40), (10, 90, 20)],
}
WORDART_ESTRUSIONE = {"arcobaleno": (45, 20, 95), "oro": (110, 60, 0), "blu": (10, 25, 90), "fuoco": (110, 10, 0),
                      "argento": (60, 64, 75), "verde": (10, 60, 10)}


def _gradiente(w, h, stile):
    """Riempimento WordArt: «arcobaleno» va dal rosso al viola da sinistra a destra, gli altri sono verticali."""
    if stile == "arcobaleno":
        import colorsys
        row = Image.new("RGB", (w, 1)); px = row.load()
        for x in range(w):
            r, g, b_ = colorsys.hsv_to_rgb(0.80 * x / max(1, w - 1), 0.85, 1.0)
            px[x, 0] = (int(r * 255), int(g * 255), int(b_ * 255))
        return row.resize((w, h))
    cols = WORDART_COLORI.get(stile, WORDART_COLORI["oro"])
    col = Image.new("RGB", (1, h)); px = col.load(); n = len(cols) - 1
    for y in range(h):
        u = y / max(1, h - 1) * n; i = min(int(u), n - 1); f = u - i
        a, b_ = cols[i], cols[i + 1]
        px[0, y] = tuple(int(a[k] + (b_[k] - a[k]) * f) for k in range(3))
    return col.resize((w, h))


def wordart(e, font, n=None):
    """Scritta WordArt: riempimento sfumato, bordo, estrusione 3D, ombra e riflesso lucido.
    forma: dritta | onda | arco. n = quante lettere mostrare (macchina da scrivere); None = tutte."""
    from PIL import ImageChops
    righe = e["testo"].split("\n")
    size = font.size
    bordo = e.get("bordo_px", max(4, size // 13))
    prof = e.get("estrusione", max(6, size // 9))
    forma = e.get("forma", "dritta")
    amp = size * e.get("ampiezza", 0.18) if forma in ("onda", "arco") else 0
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    larg = [tmp.textlength(r, font=font) for r in righe]
    lh = size * 1.08
    pad = bordo + prof + 50
    Wi, Hi = int(max(larg) + 2 * pad), int(lh * len(righe) + 2 * pad + 2 * amp)
    m, mo = Image.new("L", (Wi, Hi), 0), Image.new("L", (Wi, Hi), 0)
    dm, do = ImageDraw.Draw(m), ImageDraw.Draw(mo)
    k = 0
    for j, r in enumerate(righe):
        x = (Wi - larg[j]) / 2
        y0 = pad + amp + j * lh
        for ch in r:
            wch = tmp.textlength(ch, font=font)
            u = ((x + wch / 2) - Wi / 2) / max(1.0, larg[j] / 2)        # -1 … 1 lungo la riga
            dy = amp * math.sin(u * math.pi * 1.5) if forma == "onda" else (amp * (u * u - 1) if forma == "arco" else 0)
            if n is None or k < n:
                dm.text((x, y0 + dy), ch, font=font, fill=255)
                do.text((x, y0 + dy), ch, font=font, fill=255, stroke_width=bordo, stroke_fill=255)
            x += wch; k += 1
    out = Image.new("RGBA", (Wi, Hi), (0, 0, 0, 0))
    stile = e.get("riempimento", "arcobaleno")
    # ombra morbida in basso a destra
    sh = ImageChops.offset(mo, prof + size // 12, prof + size // 9).filter(ImageFilter.GaussianBlur(max(4, size // 16)))
    out.paste((0, 0, 0, 255), (0, 0), sh.point(lambda v: int(v * 0.55)))
    # estrusione 3D: copie del contorno spostate in diagonale, più chiare verso il fronte
    ex = e.get("colore_estrusione", WORDART_ESTRUSIONE.get(stile, (40, 40, 40)))
    for i in range(prof, 0, -1):
        f_ = 0.55 + 0.45 * (1 - i / prof)
        out.paste(tuple(int(c_ * f_) for c_ in ex) + (255,), (0, 0), ImageChops.offset(mo, i, i))
    # bordo e riempimento
    out.paste(tuple(e.get("colore_bordo", [255, 255, 255]))[:3] + (255,), (0, 0), mo)
    out.paste(_gradiente(Wi, Hi, stile), (0, 0), m)
    # riflesso lucido sulla metà alta delle lettere
    gl = Image.new("L", (1, Hi)); px = gl.load()
    for y in range(Hi):
        px[0, y] = int(120 * max(0.0, 1 - y / (Hi * 0.5)))
    out.paste((255, 255, 255, 255), (0, 0), ImageChops.multiply(gl.resize((Wi, Hi)), m))
    return out


def _rimbalzo(p):
    """0 → 1 con rimbalzi (caduta e tre saltelli)."""
    p = max(0.0, min(1.0, p)); n1, d1 = 7.5625, 2.75
    if p < 1 / d1:
        return n1 * p * p
    if p < 2 / d1:
        p -= 1.5 / d1; return n1 * p * p + 0.75
    if p < 2.5 / d1:
        p -= 2.25 / d1; return n1 * p * p + 0.9375
    p -= 2.625 / d1; return n1 * p * p + 0.984375


def _incolla(c, im, x, y):
    """alpha_composite che accetta coordinate negative o fuori dal quadro (ritaglia la parte visibile)."""
    x, y = int(x), int(y)
    x0, y0 = max(0, -x), max(0, -y)
    x1, y1 = min(im.width, c.width - x), min(im.height, c.height - y)
    if x1 > x0 and y1 > y0:
        c.alpha_composite(im.crop((x0, y0, x1, y1)), (x + x0, y + y0))


def _stella(d, x, y, r, col):
    """Stellina a quattro punte (brillantino)."""
    q = r * 0.22
    d.polygon([(x, y - r), (x + q, y - q), (x + r, y), (x + q, y + q), (x, y + r), (x - q, y + q), (x - r, y), (x - q, y - q)], fill=col)


# --- stile «infografica blueprint»
KIT_FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "font")
OSWALD = os.path.join(KIT_FONT, "Oswald[wght].ttf")


def _arco(xa, xb, y, h, n=48):
    """Punti dell'arco di un coppo visto di testa: da xa a xb, sommità h px sopra la base y."""
    return [(xa + (xb - xa) * i / n, y - h * math.sin(math.pi * i / n)) for i in range(n + 1)]


def _banda(xa, xb, y, h, sp):
    """Poligono di una banda ad arco spessa sp (strato del coppo)."""
    su = _arco(xa, xb, y, h)
    giu = [(x, yy + sp) for x, yy in _arco(xa + 4, xb - 4, y, h - 2)][::-1]
    return su + giu


def _skyline(W, col, acc):
    """Centro storico a linee su livello trasparente W x 720; restituisce (immagine, punto del segnaposto)."""
    H = 720
    S = 2
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lw = 4 * S
    base = 660 * S
    L = col + (235,)
    A = acc + (255,)
    pin = None

    def coppi(poly, passo=26):
        """Riempie il triangolo del tetto con file di coppi (archetti) in colore accento."""
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).polygon(poly, fill=255)
        t = Image.new("RGBA", im.size, (0, 0, 0, 0))
        td = ImageDraw.Draw(t)
        y0 = min(p[1] for p in poly); y1 = max(p[1] for p in poly)
        x0 = min(p[0] for p in poly); x1 = max(p[0] for p in poly)
        r = 0
        yy = y0 + 8 * S
        while yy < y1:
            off = (r % 2) * passo * S / 2
            xx = x0 - passo * S + off
            while xx < x1:
                td.arc([xx, yy - 9 * S, xx + passo * S, yy + 9 * S], 180, 360, fill=acc + (200,), width=3 * S)
                xx += passo * S
            yy += 20 * S; r += 1
        t.putalpha(Image.composite(t.getchannel("A"), Image.new("L", im.size, 0), m))
        im.alpha_composite(t)

    def casa(x, w, h, tetto=0.32, finestre=2, piani=2):
        nonlocal pin
        x, w, h = x * S, w * S, h * S
        top = base - h
        d.rectangle([x, top, x + w, base], outline=L, width=lw)
        rh = w * tetto
        poly = [(x - 14 * S, top), (x + w / 2, top - rh), (x + w + 14 * S, top)]
        coppi(poly)
        d.line(poly + [poly[0]], fill=A, width=lw)
        for pz in range(piani):
            for f in range(finestre):
                fw = w / (finestre * 2 + 1)
                fx = x + fw * (1 + 2 * f)
                fy = top + h * (0.14 + pz * 0.42)
                fh = h * 0.24
                d.rectangle([fx, fy + fw / 2, fx + fw, fy + fh], outline=L, width=3 * S)
                d.arc([fx, fy, fx + fw, fy + fw], 180, 360, fill=L, width=3 * S)
        return (x + w / 2) / S, (top - rh) / S

    casa(30, 150, 250, finestre=2)
    # campanile
    x, w = 200 * S, 90 * S
    top = base - 470 * S
    d.rectangle([x, top, x + w, base], outline=L, width=lw)
    d.rectangle([x - 8 * S, top - 14 * S, x + w + 8 * S, top], outline=L, width=lw)
    for k in range(2):
        d.arc([x + 14 * S + k * 34 * S, top + 40 * S, x + 42 * S + k * 34 * S, top + 70 * S], 180, 360, fill=L, width=3 * S)
        d.line([(x + 14 * S + k * 34 * S, top + 55 * S), (x + 14 * S + k * 34 * S, top + 110 * S)], fill=L, width=3 * S)
        d.line([(x + 42 * S + k * 34 * S, top + 55 * S), (x + 42 * S + k * 34 * S, top + 110 * S)], fill=L, width=3 * S)
    d.line([(x - 8 * S, top - 14 * S), (x + w / 2, top - 120 * S), (x + w + 8 * S, top - 14 * S)], fill=A, width=lw)
    d.line([(x + w / 2, top - 120 * S), (x + w / 2, top - 160 * S)], fill=L, width=3 * S)
    d.line([(x + w / 2 - 14 * S, top - 145 * S), (x + w / 2 + 14 * S, top - 145 * S)], fill=L, width=3 * S)
    pin = casa(310, 230, 300, tetto=0.36, finestre=3)
    # cupola su tamburo
    cx, r = 690 * S, 110 * S
    tb = base - 260 * S
    d.rectangle([cx - r, tb, cx + r, base], outline=L, width=lw)
    for k in range(4):
        fx = cx - r + (k + 0.6) * r / 2.2
        d.arc([fx, tb + 40 * S, fx + 30 * S, tb + 70 * S], 180, 360, fill=L, width=3 * S)
        d.line([(fx, tb + 55 * S), (fx, tb + 120 * S)], fill=L, width=3 * S)
        d.line([(fx + 30 * S, tb + 55 * S), (fx + 30 * S, tb + 120 * S)], fill=L, width=3 * S)
    d.chord([cx - r, tb - r, cx + r, tb + r], 180, 360, outline=A, width=lw)
    for k in (-0.5, 0, 0.5):
        d.arc([cx - r * abs(k) - 2, tb - r, cx + r * abs(k) + 2, tb + r], 180, 360, fill=acc + (150,), width=2 * S) if k else \
            d.line([(cx, tb - r), (cx, tb)], fill=acc + (150,), width=2 * S)
    d.rectangle([cx - 16 * S, tb - r - 46 * S, cx + 16 * S, tb - r], outline=L, width=3 * S)
    d.line([(cx, tb - r - 46 * S), (cx, tb - r - 80 * S)], fill=L, width=3 * S)
    casa(812, 140, 220, finestre=2)
    casa(968, 112, 330, finestre=1, piani=2)
    d.line([(0, base), (W * S, base)], fill=L, width=lw)
    return im.resize((W, H), Image.LANCZOS), pin


class Elementi:
    def __init__(self, elementi, W, H, T, font_bold, y_formato):
        self.el, self.W, self.H, self.T = elementi, W, H, T
        self.fb = font_bold
        self.yf = y_formato
        self.f_chip = ImageFont.truetype(font_bold, 46)
        self.f_rec = ImageFont.truetype(font_bold, 30)
        self.f_timbro = ImageFont.truetype(font_bold, 96)
        self.f_sticker = ImageFont.truetype(font_bold, 50)
        self.f_sticker_big = ImageFont.truetype(font_bold, 92)
        self.f_sotto = ImageFont.truetype(font_bold, 54)
        self.f_fascia = ImageFont.truetype(font_bold, 104)
        self.f_badge = ImageFont.truetype(font_bold, 42)
        self.f_slam = ImageFont.truetype(font_bold, 150)
        self.dy = (1920 - H) / 2  # le coordinate in pixel sono pensate sul 9:16
        self.vign = None
        self.cache = {}
        k = os.path.join(os.path.dirname(os.path.abspath(__file__)), "font")
        self.f_tec = _font(os.path.join(k, "Orbitron[wght].ttf"), 40, 800)
        self.f_tec_s = _font(os.path.join(k, "Orbitron[wght].ttf"), 26, 600)
        rnd = random.Random(7)
        self.schegge = [(rnd.uniform(0, 2 * math.pi), rnd.uniform(500, 1300), rnd.uniform(10, 26), rnd.uniform(-1, 1))
                        for _ in range(26)]

    def _fnt(self, path, size, peso=None):
        k = ("font", path, size, peso)
        if k not in self.cache:
            self.cache[k] = _font(path, size, peso)
        return self.cache[k]

    def _raggi(self, c, cx, cy, R, fase, alpha, e):
        """Raggiera da fumetto che ruota piano, sfumata verso il bordo (dietro titoli e logo)."""
        k = ("maschera_raggi", R)
        if k not in self.cache:
            m = Image.new("L", (2 * R, 2 * R), 0)
            md = ImageDraw.Draw(m)
            for i in range(60, 0, -1):   # sfumatura radiale: piena al centro, nulla al bordo
                rr = R * i / 60
                md.ellipse([R - rr, R - rr, R + rr, R + rr], fill=int(255 * min(1.0, (1 - i / 60) * 2.2)))
            self.cache[k] = m
        p = _ease(fase / 0.35)
        if p <= 0 or alpha <= 0:
            return
        n = e.get("n_raggi", 18)
        rot = e.get("vel_raggi", 0.35) * fase
        col = tuple(e.get("colore_raggi", [255, 214, 0]))[:3]
        g = Image.new("RGBA", (2 * R, 2 * R), col + (0,))
        gd = ImageDraw.Draw(g)
        for i in range(n):
            a0 = rot + i * 2 * math.pi / n
            a1 = a0 + math.pi / n * 0.85
            gd.polygon([(R, R), (R + 1.5 * R * math.cos(a0), R + 1.5 * R * math.sin(a0)),
                        (R + 1.5 * R * math.cos(a1), R + 1.5 * R * math.sin(a1))],
                       fill=col + (int(255 * e.get("alpha_raggi", 0.45)),))
        from PIL import ImageChops
        g.putalpha(ImageChops.multiply(g.getchannel("A"), self.cache[k]).point(lambda v: int(v * alpha)))
        s = max(1, int(2 * R * (0.3 + 0.7 * p)))
        g = g.resize((s, s), Image.BILINEAR)
        c.alpha_composite(g, (int(cx - s / 2), int(cy - s / 2)))

    def attivi(self, t):
        return any(e["tipo"] in ("barra", "segmenti", "vignetta") or e.get("t0", 0) <= t < e.get("t1", e.get("t0", 0) + e.get("dur", 0)) + 0.3
                   for e in self.el)

    def disegna(self, c, t):
        W, H = self.W, self.H
        d = ImageDraw.Draw(c)
        for e in self.el:
            if H != 1920 and e.get("in_45"):   # valori dedicati al 4:5 (y sempre in coordinate 9:16, r, size...)
                e = dict(e, **e["in_45"])
            tp = e["tipo"]
            if tp == "vignetta":
                if self.vign is None:
                    v = Image.new("L", (W // 8, H // 8), 0)
                    px = v.load()
                    for yy in range(H // 8):
                        for xx in range(W // 8):
                            dx, dy_ = (xx / (W / 8) - 0.5) * 2, (yy / (H / 8) - 0.5) * 2
                            px[xx, yy] = int(min(255, max(0, (math.hypot(dx * 0.9, dy_ * 0.7) - 0.55) * 300)) * e.get("forza", 0.75))
                    v = v.resize((W, H), Image.BILINEAR)
                    self.vign = Image.new("RGBA", (W, H), (0, 0, 0, 255)); self.vign.putalpha(v)
                c.alpha_composite(self.vign)
                continue
            if tp == "segmenti":
                n, gap, hh = e.get("n", 6), 10, e.get("h", 8)
                sw = (W - 80 - gap * (n - 1)) / n
                p = t / self.T * n
                for k in range(n):
                    x0 = 40 + k * (sw + gap)
                    d.rounded_rectangle([x0, 30, x0 + sw, 30 + hh], radius=hh // 2, fill=(255, 255, 255, 80))
                    f = max(0.0, min(1.0, p - k))
                    if f > 0:
                        d.rounded_rectangle([x0, 30, x0 + max(hh, sw * f), 30 + hh], radius=hh // 2, fill=tuple(e["colore"]))
                continue
            if tp == "barra":
                p = min(1.0, t / self.T)
                hh = e.get("h", 8)
                d.rectangle([0, 0, W, hh], fill=(255, 255, 255, 60))
                d.rectangle([0, 0, int(W * p), hh], fill=tuple(e["colore"]))
                continue
            t0, t1 = e.get("t0", 0), e.get("t1", self.T)
            if tp == "flash":
                p = (t - t0) / e.get("dur", 0.3)
                if 0 <= p < 1:
                    c.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(210 * (1 - p) ** 2))))
                continue
            if not (t0 <= t < t1 + 0.3):
                continue
            fase = t - t0
            alpha = min(_ease(fase / 0.3), 1 - max(0.0, (t - t1) / 0.3))
            if alpha <= 0:
                continue
            if tp == "boom":
                k = ("boom", e.get("testo", "BOOM!"), e.get("r", 330))
                if k not in self.cache:
                    self.cache[k] = boom(e, self._fnt(e["font"], e.get("size", 170)))
                im = self.cache[k]
                # entra di colpo (0,2 → 1,2 → 1 in 0,25 s), poi «respira»; esce gonfiandosi
                if fase < 0.25:
                    sc = 0.2 + 1.0 * _ease(fase / 0.25)
                else:
                    sc = 1.2 - 0.2 * _ease((fase - 0.25) / 0.2) + 0.025 * math.sin((fase - 0.25) * 9)
                if t > t1:
                    sc *= 1 + 0.6 * (t - t1) / 0.3
                im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
                if alpha < 1:
                    im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
                cy = self.yf(e.get("y", 0.25), H) * H
                jx = 14 * math.exp(-fase * 8) * math.sin(fase * 70)   # scossone all'arrivo
                c.alpha_composite(im, (int(W * e.get("x", 0.5) - im.width / 2 + jx), int(cy - im.height / 2)))
            elif tp == "raggiera":
                self._raggi(c, W * e.get("x", 0.5), self.yf(e.get("y", 0.5), H) * H, e.get("r", 520), fase, alpha, e)
            elif tp == "sticker":
                big = e.get("grande")
                if e.get("font"):
                    im = sticker(e, self._fnt(e["font"], e.get("size", 92 if big else 50)), fase)
                else:
                    im = sticker(e, self.f_sticker_big if big else self.f_sticker, fase)
                p = _molla(fase / (0.35 if big else 0.45))
                if big and fase < 0.12:
                    p = 1.8 - 0.8 * (fase / 0.12)
                im = im.resize((max(1, int(im.width * p)), max(1, int(im.height * p))), Image.BILINEAR)
                if alpha < 1:
                    a = im.getchannel("A").point(lambda v: int(v * alpha)); im.putalpha(a)
                cy = self.yf(e.get("y", 0.56), H) * H
                c.alpha_composite(im, (int(W * e.get("x", 0.5) - im.width / 2), int(cy - im.height / 2)))
            elif tp == "cerchio":
                p = _ease(fase / 0.55)
                cx, cy = e["cx"], e["cy"]
                if e.get("traccia"):   # segue un punto che si sposta nel girato: [[t (montaggio), cx, cy], ...]
                    tr = e["traccia"]
                    cx, cy = tr[0][1:] if t <= tr[0][0] else tr[-1][1:]
                    for (ta, xa, ya), (tb, xb, yb) in zip(tr, tr[1:]):
                        if ta <= t <= tb:
                            u = (t - ta) / (tb - ta)
                            cx, cy = xa + (xb - xa) * u, ya + (yb - ya) * u
                            break
                cy -= self.dy
                rx, ry = e["rx"], e["ry"]
                n = int(80 * p * 1.12)
                rnd = random.Random(3)
                pts = []
                for k in range(n):
                    a = -2.2 + k / 80 * 2 * math.pi
                    j = 1 + 0.035 * math.sin(k * 0.37) + 0.06 * k / 80
                    pts.append((cx + rx * j * math.cos(a), cy + ry * j * math.sin(a)))
                if len(pts) > 1:
                    col = tuple(e.get("colore", [255, 214, 0, 255])[:3]) + (int(255 * alpha),)
                    _pennarello(d, pts, col, e.get("w", 12))
                if e.get("segno") and fase > 0.45:   # bollino ✗ («croce») o ✓ («check») in alto a destra del cerchio
                    s_ = e.get("r_segno", 110)
                    q = _molla((fase - 0.45) / 0.4)
                    acc = tuple(e.get("colore_segno", e.get("colore", [230, 40, 40, 255]))[:3]) + (255,)
                    b = Image.new("RGBA", (s_ + 12, s_ + 12), (0, 0, 0, 0))
                    ImageDraw.Draw(b).ellipse([0, 0, s_ + 11, s_ + 11], fill=(255, 255, 255, 255))
                    b.alpha_composite(icona(e["segno"], s_, (255, 255, 255, 255), acc, fase - 0.45), (6, 6))
                    b = b.resize((max(1, int(b.width * q)), max(1, int(b.height * q))), Image.BILINEAR)
                    b.putalpha(b.getchannel("A").point(lambda v: int(v * alpha)))
                    sx = -1 if e.get("lato_segno") == "sinistra" else 1   # «sinistra» se a destra finirebbe sul bordo
                    c.alpha_composite(b, (int(cx + sx * rx * 0.74 - b.width / 2), int(cy - ry * 0.74 - b.height / 2)))
            elif tp == "azione":
                p = fase / 0.45
                if p < 1:
                    cx, cy = e["cx"], e["cy"] - self.dy
                    col = tuple(e.get("colore", [255, 255, 255, 255])[:3]) + (int(255 * (1 - p)),)
                    for k in range(14):
                        a = k / 14 * 2 * math.pi + 0.2
                        r0 = 120 + 260 * _ease(p)
                        r1 = r0 + 110 * (1 - p) + 30
                        d.line([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * math.sin(a))],
                               fill=col, width=12)
            elif tp == "bande":
                hh = int(e.get("h", 130) * _ease(fase / 0.8))
                d.rectangle([0, 0, W, hh], fill=(0, 0, 0, 255))
                d.rectangle([0, H - hh, W, H], fill=(0, 0, 0, 255))
            elif tp == "sottopancia":
                f = self.f_sotto
                testo = e["testo"].upper()
                tw = d.textlength(testo, font=f)
                p = _ease(fase / 0.5)
                pout = 1 - _ease(max(0.0, t - t1) / 0.3)
                cy = self.yf(e.get("y", 0.56), H) * H
                bw = (tw + 70) * p * pout
                x0 = (W - (tw + 70 + 14)) / 2   # centrato: il cliente vuole gli elementi al centro, lontani dal bordo
                d.rectangle([x0, cy - 38, x0 + 10, cy + 38], fill=tuple(e.get("accento", [255, 206, 64, 255])))
                if bw > 12:
                    d.rectangle([x0 + 14, cy - 38, x0 + 14 + bw, cy + 38], fill=tuple(e.get("fondo", [10, 12, 18, 225])))
                    tl = Image.new("RGBA", (int(bw), 76), (0, 0, 0, 0))
                    ImageDraw.Draw(tl).text((32, 76 / 2 - f.size * 0.62), testo, font=f, fill=tuple(e.get("colore", [255, 255, 255, 255])))
                    c.alpha_composite(tl, (int(x0 + 14), int(cy - 38)))
            elif tp == "barrato":
                f = self._fnt(e["font"], e.get("size", 54)) if e.get("font") or e.get("size") else self.f_sotto
                k_ = f.size / 54   # riquadro e linea crescono col testo
                testo = e["testo"].upper()
                tw = d.textlength(testo, font=f)
                cy = self.yf(e.get("y", 0.56), H) * H
                x0 = (W - tw) / 2
                d.rectangle([x0 - 28 * k_, cy - 44 * k_, x0 + tw + 28 * k_, cy + 44 * k_], fill=(10, 12, 18, int(215 * alpha)))
                d.text((x0, cy - f.size * 0.62), testo, font=f, fill=(255, 255, 255, int(255 * alpha)))
                p = _ease((fase - 0.5) / 0.4)
                if p > 0:
                    d.line([(x0 - 12 * k_, cy + 4 * k_), (x0 - 12 * k_ + (tw + 24 * k_) * p, cy - 6 * k_ * p)],
                           fill=(230, 40, 40, int(255 * alpha)), width=int(10 * k_))
            elif tp == "fascia":
                f = self.f_fascia
                testo = e["testo"]
                cy = self.yf(e.get("y", 0.42), H) * H
                p = _ease(fase / 0.28)
                x = -W + W * p
                hh = int(f.size * 1.5)
                band = Image.new("RGBA", (W, hh), tuple(e.get("fondo", [255, 206, 64, 255])))
                bd = ImageDraw.Draw(band)
                tw = bd.textlength(testo, font=f)
                ox = 30 * math.exp(-fase * 3) * (1 if fase > 0.28 else 0)
                bd.text(((W - tw) / 2 + ox, hh / 2 - f.size * 0.62), testo, font=f, fill=tuple(e.get("colore", [10, 12, 18, 255])))
                if alpha < 1:
                    band.putalpha(band.getchannel("A").point(lambda v: int(v * alpha)))
                c.alpha_composite(band, (int(x), int(cy - hh / 2)))
                d.rectangle([x, cy - hh / 2 - 10, x + W, cy - hh / 2 - 4], fill=(10, 12, 18, int(255 * alpha)))
                d.rectangle([x, cy + hh / 2 + 4, x + W, cy + hh / 2 + 10], fill=(10, 12, 18, int(255 * alpha)))
            elif tp == "badge":
                cy = self.yf(e.get("y", 0.5), H) * H
                R = 74
                p = _molla(fase / 0.45)
                col = tuple(e.get("fondo", [234, 91, 40, 255]))
                # anello che si espande
                q = fase / 0.6
                if q < 1:
                    rr = R * (1 + 1.3 * _ease(q))
                    d.ellipse([W / 2 - rr, cy - rr, W / 2 + rr, cy + rr], outline=col[:3] + (int(255 * (1 - q)),), width=8)
                r = R * p
                d.ellipse([W / 2 - r, cy - r, W / 2 + r, cy + r], fill=col[:3] + (int(col[3] * alpha),))
                ic = icona(e["icona"], int(R * 1.15), col, tuple(e.get("colore", [255, 255, 255, 255])), fase)
                if p != 1:
                    ic = ic.resize((max(1, int(ic.width * p)), max(1, int(ic.height * p))), Image.BILINEAR)
                if alpha < 1:
                    ic.putalpha(ic.getchannel("A").point(lambda v: int(v * alpha)))
                c.alpha_composite(ic, (int(W / 2 - ic.width / 2), int(cy - ic.height / 2)))
                f = self.f_badge
                testo = e["testo"].upper()
                tw = d.textlength(testo, font=f)
                q2 = _ease((fase - 0.15) / 0.35)
                if q2 > 0:
                    ty = cy + R + 22 + 20 * (1 - q2)
                    d.rounded_rectangle([(W - tw) / 2 - 22, ty - 6, (W + tw) / 2 + 22, ty + f.size * 1.3],
                                        radius=10, fill=(0, 0, 0, int(150 * q2 * alpha)))
                    d.text(((W - tw) / 2, ty), testo, font=f, fill=(255, 255, 255, int(255 * q2 * alpha)))
            elif tp == "onda":
                cx, cy = e["cx"], e["cy"] - self.dy
                for k in range(3):
                    q = (fase - k * 0.09) / 0.55
                    if 0 < q < 1:
                        rr = 60 + 700 * _ease(q)
                        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(255, 255, 255, int(230 * (1 - q))),
                                  width=int(16 * (1 - q)) + 2)
                q = fase / 0.7
                if q < 1:
                    for a, v, sz, rot in self.schegge:
                        dist = v * q - 300 * q * q * rot
                        x, y = cx + dist * math.cos(a), cy + dist * math.sin(a) + 900 * q * q
                        k = sz * (1 - q * 0.5)
                        d.polygon([(x, y - k), (x + k * 0.6, y), (x, y + k * 0.8), (x - k * 0.5, y)],
                                  fill=(235, 245, 255, int(255 * (1 - q))))
            elif tp == "slam":
                f = self._fnt(e.get("font", self.fb), e.get("size", 150))
                righe = e["testo"].split("\n")
                cy = self.yf(e.get("y", 0.4), H) * H
                p = min(1.0, fase / 0.14)
                sc = 2.4 - 1.4 * p ** 2 if p < 1 else 1 + 0.04 * math.exp(-(fase - 0.14) * 9) * math.sin((fase - 0.14) * 45)
                lh = f.size * 1.02
                hh = int(lh * len(righe) + 40)
                tl = Image.new("RGBA", (W, hh), (0, 0, 0, 0))
                td = ImageDraw.Draw(tl)
                for k, r in enumerate(righe):
                    fz = f
                    while td.textlength(r, font=fz) > W * 0.84:
                        fz = ImageFont.truetype(f.path, fz.size - 6)
                    col = tuple(e.get("chiave", [255, 176, 59, 255])) if k == len(righe) - 1 else tuple(e.get("colore", [255, 255, 255, 255]))
                    td.text(((W - td.textlength(r, font=fz)) / 2 + 6, 20 + k * lh + 8), r, font=fz, fill=(0, 0, 0, 160))
                    td.text(((W - td.textlength(r, font=fz)) / 2, 20 + k * lh), r, font=fz, fill=col)
                if fase < 0.4:  # scie
                    for k, (o, a) in enumerate(((1.25, 0.25), (1.12, 0.4))):
                        g = tl.resize((int(W * sc * o), int(hh * sc * o)), Image.BILINEAR)
                        g.putalpha(g.getchannel("A").point(lambda v, a=a: int(v * a * (1 - fase / 0.4))))
                        c.alpha_composite(g, (int(W / 2 - g.width / 2), int(cy - g.height / 2)))
                g = tl.resize((max(1, int(W * sc)), max(1, int(hh * sc))), Image.BILINEAR)
                if alpha < 1:
                    g.putalpha(g.getchannel("A").point(lambda v: int(v * alpha)))
                c.alpha_composite(g, (int(W / 2 - g.width / 2), int(cy - g.height / 2)))
            elif tp == "cartone":
                fondo = tuple(e.get("fondo", [234, 91, 40, 255]))
                pin, pout = _ease(fase / 0.28), _ease(max(0.0, t - t1 + 0.3) / 0.28)
                sk = 420
                xa = -sk + (W + 2 * sk) * pin          # bordo d'ingresso
                xb = -sk + (W + 2 * sk) * pout         # bordo d'uscita
                tela = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                td = ImageDraw.Draw(tela)
                td.rectangle([0, 0, W, H], fill=fondo)
                righe = e["righe"]
                fpath = e.get("font", self.fb)
                ytot = sum(r[1] * 0.95 for r in righe)
                y = H / 2 - ytot / 2
                for k, (testo, size, col) in enumerate(righe):
                    f = ImageFont.truetype(fpath, size)
                    while td.textlength(testo, font=f) > W * 0.84:
                        f = ImageFont.truetype(fpath, f.size - 6)
                    q = _ease((fase - 0.18 - k * 0.2) / 0.3)
                    if q > 0:
                        tw = td.textlength(testo, font=f)
                        td.text(((W - tw) / 2, y + 60 * (1 - q) - f.size * 0.12), testo, font=f,
                                fill=tuple(col[:3]) + (int(255 * q),))
                    y += size * 0.95
                m = Image.new("L", (W, H), 0)
                ImageDraw.Draw(m).polygon([(xb, 0), (xa, 0), (xa - sk, H), (xb - sk, H)], fill=255)
                tela.putalpha(Image.composite(tela.getchannel("A"), Image.new("L", (W, H), 0), m))
                c.alpha_composite(tela)
            elif tp == "hud":
                col = tuple(e.get("colore", [80, 230, 255])[:3])
                a = int(200 * alpha)
                m, L = 70, 64
                _tacche(d, m, 150, W - m, H - 150 if H > 1500 else H - 90, col + (a,), L, 4)
                f = self.f_tec_s
                testo = e.get("testo", "")
                if testo:
                    tw = d.textlength(testo, font=f)
                    d.text(((W - tw) / 2, 92), testo, font=f, fill=col + (a,))
                    if int(t * 2.5) % 2 == 0:
                        d.ellipse([(W - tw) / 2 - 30, 100, (W - tw) / 2 - 14, 116], fill=col + (a,))
                ys = 150 + ((t * 260) % (H - 300))
                d.line([(m + 10, ys), (W - m - 10, ys)], fill=col + (int(45 * alpha),), width=2)
            elif tp == "scansione":
                col = tuple(e.get("colore", [80, 230, 255])[:3])
                p = fase / e.get("dur", 0.9)
                if p <= 1.25:
                    y = -40 + (H + 80) * _ease(min(p, 1))
                    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
                    ag = int(70 * max(0.0, 1 - max(0.0, p - 1) * 4))
                    for x in range(0, W, 72):
                        gd.line([(x, 0), (x, y)], fill=col + (ag,), width=1)
                    for yy in range(0, int(y), 72):
                        gd.line([(0, yy), (W, yy)], fill=col + (ag,), width=1)
                    for k_, (w_, a_) in enumerate(((40, 40), (16, 110), (4, 255))):
                        gd.rectangle([0, y - w_ / 2, W, y + w_ / 2], fill=col + (int(a_ * max(0.0, 1.2 - p)),))
                    c.alpha_composite(g)
            elif tp == "strato":
                col = tuple(e.get("colore", [80, 230, 255])[:3])
                x0, x1 = e["x0"] - 18, e["x1"] + 18
                y0, y1 = e["y"] - e["h"] / 2 - 12 - self.dy, e["y"] + e["h"] / 2 + 12 - self.dy
                p = _ease(fase / 0.35)
                pulse = 0.75 + 0.25 * math.sin(fase * 6)
                a = int(255 * alpha)
                # bagliore attorno allo strato
                g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
                gd.rectangle([x0, y0, x1, y1], fill=col + (int(38 * alpha * pulse),), outline=col + (int(160 * alpha),), width=3)
                c.alpha_composite(g)
                cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
                hx, hy = (x1 - x0) / 2 * (0.6 + 0.4 * p), (y1 - y0) / 2 * (0.6 + 0.4 * p)
                _tacche(d, cx - hx, cy - hy, cx + hx, cy + hy, col + (a,), 34, 6)
                # etichetta sotto lo stack, collegata da una linea che corre a destra
                f = self.f_tec
                testo = e["testo"]
                tw = d.textlength(testo, font=f)
                ye = e.get("y_etichetta", 1440) - self.dy
                bw, bh = tw + 70, 76
                bx0, by0 = (W - bw) / 2, ye - bh / 2
                q = _ease((fase - 0.15) / 0.35)
                if q > 0:
                    xl = x1 + 26
                    pts = [(x1, cy), (xl, cy), (xl, by0 + bh / 2), ((W + bw) / 2, by0 + bh / 2)]
                    tot = sum(math.dist(pts[i], pts[i + 1]) for i in range(3)); fatto = tot * q
                    for i in range(3):
                        sl = math.dist(pts[i], pts[i + 1])
                        if fatto <= 0:
                            break
                        u = min(1.0, fatto / sl)
                        d.line([pts[i], (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u)],
                               fill=col + (int(220 * alpha),), width=3)
                        fatto -= sl
                    d.ellipse([x1 - 7, cy - 7, x1 + 7, cy + 7], fill=col + (a,))
                r_ = _ease((fase - 0.35) / 0.35)
                if r_ > 0:
                    lab = Image.new("RGBA", (int(bw) + 8, bh + 8), (0, 0, 0, 0)); ld = ImageDraw.Draw(lab)
                    ld.rectangle([4, 4, bw + 4, bh + 4], fill=(6, 18, 28, 215), outline=col + (255,), width=3)
                    _tacche(ld, 4, 4, bw + 4, bh + 4, (255, 255, 255, 255), 16, 4)
                    ld.text((39, 4 + (bh - 46) / 2), testo, font=f, fill=(255, 255, 255, 255))
                    lab.putalpha(lab.getchannel("A").point(lambda v: int(v * r_ * alpha)))
                    c.alpha_composite(lab, (int(bx0 - 4), int(by0 - 4 + 18 * (1 - r_))))
            elif tp == "raggio":
                col = tuple(e.get("colore", [255, 214, 120])[:3])
                (xa, ya), (xb, yb) = e["da"], e["a"]
                ya -= self.dy; yb -= self.dy
                p = _ease(fase / 0.6)
                xe, ye = xa + (xb - xa) * p, ya + (yb - ya) * p
                g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
                for w_, a_ in ((46, 40), (22, 90), (7, 230)):
                    gd.line([(xa, ya), (xe, ye)], fill=col + (int(a_ * alpha),), width=w_)
                for k_ in range(10):
                    u = ((fase * 0.9 + k_ / 10) % 1.0) * p
                    px, py = xa + (xb - xa) * u, ya + (yb - ya) * u
                    d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(255, 255, 255, int(220 * alpha)))
                if p > 0.95:
                    rr = 30 + 10 * math.sin(fase * 8)
                    gd.ellipse([xb - rr * 2, yb - rr, xb + rr * 2, yb + rr], fill=col + (int(80 * alpha),))
                c.alpha_composite(g)
            elif tp == "ologramma":
                if e["file"] not in self.cache:
                    im = Image.open(e["file"]).convert("RGBA")
                    w_ = int(e.get("larghezza", 560)); im = im.resize((w_, int(im.height * w_ / im.width)), Image.LANCZOS)
                    alone = im.copy(); alone = Image.merge("RGBA", (*[Image.new("L", im.size, v) for v in (80, 230, 255)], im.getchannel("A")))
                    alone = alone.filter(ImageFilter.GaussianBlur(18))
                    self.cache[e["file"]] = (im, alone)
                im, alone = self.cache[e["file"]]
                cx, cy = e["cx"], e["cy"] - self.dy + 12 * math.sin(fase * 1.6)
                p = _ease(fase / 0.5)
                for layer, k_ in ((alone, 0.9), (im, 1.0)):
                    l2 = layer.copy()
                    l2.putalpha(l2.getchannel("A").point(lambda v: int(v * alpha * p * k_)))
                    c.alpha_composite(l2, (int(cx - im.width / 2), int(cy - im.height / 2)))
                for yy in range(int(cy - im.height / 2), int(cy + im.height / 2), 6):
                    d.line([(cx - im.width / 2, yy), (cx + im.width / 2, yy)], fill=(80, 230, 255, int(18 * alpha)), width=1)
            elif tp == "tag":
                col = tuple(e.get("colore", [80, 230, 255])[:3])
                f = self.f_tec
                testo = e["testo"]
                tw = d.textlength(testo, font=f)
                s_ = 52 if e.get("icona") else 0
                bw, bh = tw + 80 + (s_ + 20 if s_ else 0), 86
                p = _ease(fase / 0.35)
                lab = Image.new("RGBA", (int(bw) + 8, bh + 8), (0, 0, 0, 0)); ld = ImageDraw.Draw(lab)
                ld.rectangle([4, 4, bw + 4, bh + 4], fill=(6, 18, 28, 205), outline=col + (230,), width=3)
                _tacche(ld, 4, 4, bw + 4, bh + 4, (255, 255, 255, 255), 18, 4)
                x = 44
                if s_:
                    ic = icona(e["icona"], s_, (6, 18, 28, 255), col + (255,), fase)
                    lab.alpha_composite(ic, (x, int(4 + (bh - s_) / 2))); x += s_ + 20
                ld.text((x, 4 + (bh - 46) / 2), testo, font=f, fill=(255, 255, 255, 255))
                sc = 0.92 + 0.08 * p
                lab = lab.resize((max(1, int(lab.width * sc)), max(1, int(lab.height * sc))), Image.BILINEAR)
                lab.putalpha(lab.getchannel("A").point(lambda v: int(v * p * alpha)))
                cy = self.yf(e.get("y", 0.5), H) * H
                c.alpha_composite(lab, (int((W - lab.width) / 2), int(cy - lab.height / 2)))
            elif tp in ("sezione", "flusso"):
                col = tuple(e.get("colore", [255, 255, 255]))[:3]
                acc = tuple(e.get("accento", [255, 206, 64]))[:3]
                cy = self.yf(e.get("y", 0.45), H) * H
                pw, ph = 900, 560 if tp == "sezione" else 400
                x0, y0 = (W - pw) / 2, cy - ph / 2
                q = _ease(fase / 0.5)
                pan = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pan)
                pd.rectangle([x0, y0, x0 + pw, y0 + ph], fill=(8, 12, 20, int(205 * q * alpha)),
                             outline=col + (int(120 * q * alpha),), width=2)
                for gx in range(int(x0) + 30, int(x0 + pw), 60):     # quadrettatura da tavola tecnica
                    pd.line([(gx, y0 + 4), (gx, y0 + ph - 4)], fill=col + (int(16 * q * alpha),), width=1)
                for gy in range(int(y0) + 30, int(y0 + ph), 60):
                    pd.line([(x0 + 4, gy), (x0 + pw - 4, gy)], fill=col + (int(16 * q * alpha),), width=1)
                c.alpha_composite(pan)
                a = int(255 * alpha)
                ft = self.f_tec_s
                if tp == "sezione":
                    # fila di coppi (archi) e trave del tetto, disegnati da sinistra a destra
                    yb = y0 + ph * 0.80
                    p1 = _ease((fase - 0.2) / 0.9)
                    n_c, cw = 7, (pw - 120) / 7
                    for k in range(n_c):
                        if k / n_c > p1:
                            break
                        cx0 = x0 + 60 + k * cw
                        d.arc([cx0, yb - cw * 0.45, cx0 + cw, yb + cw * 0.45], 180, 360, fill=col + (a,), width=5)
                    d.line([(x0 + 50, yb + 4), (x0 + 50 + (pw - 100) * p1, yb + 4)], fill=col + (a,), width=4)
                    # pannello tradizionale che sporge sopra i coppi, sostenuto da staffe
                    p2 = _ease((fase - 1.1) / 0.6)
                    if p2 > 0:
                        px0, px1 = x0 + 190, x0 + pw - 190
                        py = yb - cw * 0.45 - 110 - 30 * (1 - p2)
                        cpan = (230, 70, 60)
                        d.rectangle([px0, py, px1, py + 34], outline=cpan + (int(a * p2),), width=5)
                        for sx in (px0 + 40, px1 - 40):
                            d.line([(sx, py + 34), (sx, yb - cw * 0.35)], fill=cpan + (int(a * p2),), width=4)
                        # quota: di quanto sporge (solo la freccia, senza numeri)
                        qx = px1 + 40
                        d.line([(qx, py), (qx, yb - cw * 0.45)], fill=acc + (int(a * p2),), width=3)
                        for yy, dy_ in ((py, 1), (yb - cw * 0.45, -1)):
                            d.polygon([(qx - 9, yy + 14 * dy_), (qx + 9, yy + 14 * dy_), (qx, yy)], fill=acc + (int(a * p2),))
                    # etichette a tempo
                    for k, (tt, testo) in enumerate(e.get("etichette", [])):
                        r_ = _ease((t - tt) / 0.35)
                        if r_ <= 0:
                            continue
                        tw = d.textlength(testo, font=self.f_tec)
                        ly = y0 + 30 + k * 68
                        etq = e["etichette"]
                        attiva = k + 1 == len(etq) or t < etq[k + 1][0]   # l'ultima accesa è evidenziata
                        fondo = acc if attiva else (40, 46, 60)
                        d.rounded_rectangle([(W - tw) / 2 - 18, ly - 8, (W + tw) / 2 + 18, ly + 54], radius=6,
                                            fill=fondo + (int(a * r_),))
                        d.text(((W - tw) / 2, ly), testo, font=self.f_tec,
                               fill=((12, 14, 20) if attiva else (255, 255, 255)) + (int(a * r_),))
                else:
                    nodi = e["nodi"]
                    n = len(nodi)
                    ys = y0 + ph * 0.38
                    xs = [x0 + pw * (k + 0.5) / n for k in range(n)]
                    R = 74
                    for k, (ic, testo) in enumerate(nodi):
                        r_ = _ease((fase - 0.25 - k * 0.45) / 0.4)
                        if r_ <= 0:
                            continue
                        d.ellipse([xs[k] - R, ys - R, xs[k] + R, ys + R], outline=acc + (int(a * r_),), width=5)
                        ic_im = icona(ic, int(R * 1.1), (8, 12, 20, 255), acc + (255,), fase)
                        ic_im.putalpha(ic_im.getchannel("A").point(lambda v, rr=r_: int(v * rr * alpha)))
                        c.alpha_composite(ic_im, (int(xs[k] - ic_im.width / 2), int(ys - ic_im.height / 2)))
                        for li, riga in enumerate(testo.split("\n")):
                            tw = d.textlength(riga, font=ft)
                            d.text((xs[k] - tw / 2, ys + R + 22 + li * 34), riga, font=ft, fill=col + (int(a * r_),))
                        if k + 1 < n:
                            pa = _ease((fase - 0.55 - k * 0.45) / 0.35)
                            if pa > 0:
                                xa, xb = xs[k] + R + 14, xs[k + 1] - R - 14
                                xe = xa + (xb - xa) * pa
                                d.line([(xa, ys), (xe, ys)], fill=col + (int(a * 0.8),), width=4)
                                if pa >= 1:
                                    d.polygon([(xb - 16, ys - 11), (xb, ys), (xb - 16, ys + 11)], fill=col + (a,))
                                    for m in range(3):   # impulsi di energia che scorrono
                                        u = ((fase * 0.9 + m / 3) % 1.0)
                                        px = xa + (xb - xa) * u
                                        d.ellipse([px - 8, ys - 8, px + 8, ys + 8], fill=acc + (a,))
            elif tp == "tavola":
                col = tuple(e.get("colore", [150, 190, 235]))[:3]
                acc = tuple(e.get("accento", [247, 92, 3]))[:3]
                q = _ease(fase / 0.4) * alpha
                _tacche(d, 34, 34, W - 34, H - 34, col + (int(170 * q),), 70, 3)
                ft = self._fnt(OSWALD, 46, 700)
                fs = self._fnt(OSWALD, 28, 500)
                yt = self.yf(e.get("y", 0.07), H) * H
                n_ = f"TAV. {e.get('numero', '01')}"
                tit = e.get("titolo", "").upper()
                wn, wt = d.textlength(n_, font=ft), d.textlength(tit, font=fs)
                xr = W - 70
                d.rectangle([xr - max(wn, wt) - 24, yt - 12, xr + 14, yt + 102], outline=col + (int(150 * q),), width=2)
                d.line([(xr - max(wn, wt) - 24, yt + 58), (xr + 14, yt + 58)], fill=col + (int(150 * q),), width=2)
                d.text((xr - wn, yt - 4), n_, font=ft, fill=acc + (int(255 * q),))
                d.text((xr - wt, yt + 64), tit, font=fs, fill=(235, 242, 252, int(255 * q)))
            elif tp == "skyline":
                col = tuple(e.get("colore", [235, 242, 252]))[:3]
                acc = tuple(e.get("accento", [247, 92, 3]))[:3]
                k_ = ("skyline", W)
                if k_ not in self.cache:
                    self.cache[k_] = _skyline(W, col, acc)
                im, (px, py) = self.cache[k_]
                p = _ease(fase / e.get("dur_disegno", 1.6))
                cy = self.yf(e.get("y", 0.5), H) * H
                y0 = int(cy - im.height / 2)
                from PIL import ImageChops
                m = Image.new("L", im.size, 0)
                ImageDraw.Draw(m).rectangle([0, 0, int(im.width * p), im.height], fill=int(255 * alpha))
                l2 = im.copy(); l2.putalpha(ImageChops.multiply(im.getchannel("A"), m))
                c.alpha_composite(l2, (0, y0))
                if p < 1:   # punta della «matita» che disegna
                    xp = im.width * p
                    d.line([(xp, y0 + 20), (xp, y0 + im.height - 30)], fill=acc + (int(160 * alpha),), width=3)
                tp_ = e.get("t_pin")
                if tp_ is not None and t >= tp_:
                    r_ = _ease((t - tp_) / 0.35)
                    s_ = 150
                    ic = icona("pin", s_, (10, 26, 46, 255), acc + (255,), t - tp_)
                    ic.putalpha(ic.getchannel("A").point(lambda v: int(v * r_ * alpha)))
                    yy = y0 + py - s_ * 0.92 - 160 * (1 - r_)
                    d.ellipse([px - 46 * r_, y0 + py - 10, px + 46 * r_, y0 + py + 10], fill=(0, 0, 0, int(90 * r_ * alpha)))
                    c.alpha_composite(ic, (int(px - s_ / 2), int(yy)))
            elif tp == "strati":
                col = tuple(e.get("colore", [235, 242, 252]))[:3]
                acc = tuple(e.get("accento", [247, 92, 3]))[:3]
                strati = e["strati"]
                n = len(strati)
                passo = e.get("passo", 100)
                cy = self.yf(e.get("y", 0.47), H) * H
                top = cy - passo * (n - 1) / 2
                xa, xb, ha = e.get("x0", 70), e.get("x1", 500), e.get("h_arco", 62)
                xl = e.get("x_etichette", 590)
                fl = self._fnt(OSWALD, e.get("size", 40), 600)
                ev = e.get("evidenzia", [])
                kc = e.get("cella", 4)
                tl, te = e.get("t_luce"), e.get("t_energia")
                glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
                lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
                pos = []
                for k, (tt, testo, cs, sp) in enumerate(strati):
                    r_ = _ease((t - tt) / 0.4)
                    yk = top + k * passo - 70 * (1 - r_)
                    pos.append(yk)
                    if r_ <= 0:
                        continue
                    a = int(255 * r_ * alpha)
                    if cs == "box":   # scatola di giunzione con i due cavi
                        bx, bw = (xa + xb) / 2, 90
                        ld.rectangle([bx - bw / 2, yk - 34, bx + bw / 2, yk + 6], fill=(30, 36, 46, a), outline=col + (a,), width=3)
                        for sx in (-1, 1):
                            ld.line([(bx + sx * bw / 2, yk - 14), (bx + sx * 190, yk - 14)], fill=col + (a,), width=5)
                            ld.rectangle([bx + sx * 190 - 14, yk - 24, bx + sx * 190 + 14, yk - 4], fill=col + (a,))
                        ye = yk - 14
                    else:
                        fc = (22, 52, 160) if cs == "cella" else tuple(cs)[:3]
                        fa = 235 if cs == "cella" else (110 if sum(fc) > 600 else 230)
                        acceso = cs == "cella" and tl is not None and t >= tl + 0.45
                        if acceso:
                            pul = 0.7 + 0.3 * math.sin((t - tl) * 7)
                            gd.polygon(_banda(xa - 14, xb + 14, yk + 6, ha + 8, sp + 16), fill=acc + (int(150 * pul * alpha),))
                            fc = tuple(int(fc[i] + (acc[i] - fc[i]) * 0.25 * pul) for i in range(3))
                        ld.polygon(_banda(xa, xb, yk, ha, sp), fill=fc + (int(fa * r_ * alpha),), outline=col + (a,))
                        if cs == "cella":   # celle: trattini sulla banda
                            for xx in range(int(xa) + 30, int(xb) - 20, 36):
                                yy = yk - ha * math.sin(math.pi * (xx - xa) / (xb - xa))
                                ld.line([(xx, yy + 2), (xx, yy + sp - 2)], fill=(140, 170, 255, a), width=2)
                        ye = yk + sp / 2
                    # linea di richiamo ed etichetta
                    q = _ease((t - tt - 0.15) / 0.35)
                    if q > 0:
                        x_ = xb + 12 + (xl - 20 - xb - 12) * q
                        ld.line([(xb + 12, ye), (x_, ye)], fill=col + (int(170 * alpha),), width=2)
                        ld.ellipse([xb + 6, ye - 6, xb + 18, ye + 6], fill=col + (int(230 * alpha),))
                        on = any(a0 <= t < a1 and kk == k for a0, a1, kk in ev)
                        tw = ld.textlength(testo, font=fl)
                        bh = fl.size * 1.45
                        if on:
                            ld.rectangle([xl - 12, ye - bh / 2, xl + tw + 12, ye + bh / 2], fill=acc + (int(255 * q * alpha),))
                        ld.text((xl, ye - fl.size * 0.72), testo, font=fl,
                                fill=((10, 20, 36) if on else (235, 242, 252)) + (int(255 * q * alpha),))
                if tl is not None and t >= tl:   # il sole manda la luce attraverso gli strati fino alla cella
                    p = _ease((t - tl) / 0.5)
                    sx_, sy_ = (xa + xb) / 2, top - ha - e.get("sole_dy", 120)
                    ic = icona("sole", 130, (10, 26, 46, 255), (255, 206, 64, 255), t - tl)
                    ic.putalpha(ic.getchannel("A").point(lambda v: int(v * min(1, p * 2) * alpha)))
                    c.alpha_composite(ic, (int(sx_ - 65), int(sy_ - 65)))
                    yc = pos[kc] - ha
                    for dx in (-110, 0, 110):
                        xe, ye_ = sx_ + dx, sy_ + 60 + (yc - sy_ - 60) * p
                        for w_, a_ in ((26, 50), (10, 120), (4, 240)):
                            gd.line([(sx_ + dx * 0.3, sy_ + 60), (xe, ye_)], fill=(255, 214, 120, int(a_ * alpha)), width=w_)
                if te is not None and t >= te:   # impulsi dalla cella alla scatola di giunzione
                    ya_, yb_ = pos[kc] + 10, pos[-1] - 30
                    xm = (xa + xb) / 2
                    for m_ in range(4):
                        u = ((t - te) * 0.9 + m_ / 4) % 1.0
                        yy = ya_ + (yb_ - ya_) * u
                        gd.ellipse([xm - 9, yy - 9, xm + 9, yy + 9], fill=acc + (int(255 * alpha),))
                c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(2)))
                c.alpha_composite(lay)
            elif tp == "confronto":
                col = tuple(e.get("colore", [235, 242, 252]))[:3]
                acc = tuple(e.get("accento", [247, 92, 3]))[:3]
                cy = self.yf(e.get("y", 0.47), H) * H
                fl = self._fnt(OSWALD, 46, 600)
                cotto = (196, 98, 58)
                for k, (cx, testo) in enumerate(((W * 0.27, e["sinistra"]), (W * 0.73, e["destra"]))):
                    r_ = _ease((fase - k * 0.35) / 0.45)
                    if r_ <= 0:
                        continue
                    a = int(255 * r_ * alpha)
                    hw = 190
                    yk = cy + 40 * (1 - r_)
                    d.polygon(_banda(cx - hw, cx + hw, yk, 120, 34), fill=cotto + (a,), outline=col + (a,))
                    d.line(_arco(cx - hw * 0.7, cx + hw * 0.7, yk - 6, 100)[6:-6], fill=(255, 210, 180, int(a * 0.6)), width=4)
                    tw = d.textlength(testo, font=fl)
                    d.text((cx - tw / 2, yk + 70), testo, font=fl, fill=col + (a,))
                    if k == 1:
                        d.rectangle([cx - tw / 2, yk + 140, cx - tw / 2 + tw * r_, yk + 146], fill=acc + (a,))
                tu = e.get("t_uguale")
                if tu is not None and t >= tu:
                    q = _molla((t - tu) / 0.4)
                    w_ = 46 * q
                    for dy_ in (-16, 16):
                        d.rounded_rectangle([W / 2 - w_, cy - 50 + dy_ - 6, W / 2 + w_, cy - 50 + dy_ + 6], radius=4,
                                            fill=acc + (int(255 * alpha),))
            elif tp == "chiusura":
                g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
                y_g = int(H * 0.52)
                for yy in range(y_g, H, 4):
                    q = (yy - y_g) / (H - y_g)
                    gd.rectangle([0, yy, W, yy + 4], fill=(8, 12, 20, int(205 * min(1, q * 1.4) * alpha)))
                c.alpha_composite(g)
                if "logo_img" not in self.cache:
                    lg = Image.open(e["logo"]).convert("RGBA"); lw = int(W * 0.5)
                    self.cache["logo_img"] = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
                lg = self.cache["logo_img"]
                # pila logo / pulsante / riga ancorata in basso, con distanze fisse in px (nel 4:5 lo spazio è minore)
                y_sotto = self.yf(0.885, H) * H
                y_bott = y_sotto - 144
                y_logo = y_bott - 211
                if e.get("raggi"):   # raggiera dietro il logo
                    self._raggi(c, W / 2, y_logo, e.get("r", 470), fase, alpha, e)
                if e.get("slam"):    # il logo sbatte: 1,9 → 1 in 0,16 s, poi un piccolo rimbalzo
                    p = min(1.0, fase / 0.16)
                    sc = 1.9 - 0.9 * p ** 2 if p < 1 else 1 + 0.035 * math.exp(-(fase - 0.16) * 9) * math.sin((fase - 0.16) * 40)
                    l2 = lg.resize((max(1, int(lg.width * sc)), max(1, int(lg.height * sc))), Image.BILINEAR)
                    qa = min(alpha, _ease(fase / 0.08))
                    l2.putalpha(l2.getchannel("A").point(lambda v: int(v * qa)))
                    c.alpha_composite(l2, (int((W - l2.width) / 2), int(y_logo - l2.height / 2)))
                else:
                    q1 = _ease((fase - 0.1) / 0.5)
                    if q1 > 0:
                        l2 = lg.copy(); l2.putalpha(l2.getchannel("A").point(lambda v: int(v * q1 * alpha)))
                        c.alpha_composite(l2, (int((W - lg.width) / 2), int(y_logo - lg.height / 2 + 30 * (1 - q1))))
                fb = _font(e.get("font", self.fb), 54, e.get("peso"))
                testo = e.get("bottone", "Scopri di più")
                tw = d.textlength(testo, font=fb)
                bw, bh = tw + 150, 104
                q2 = _ease((fase - 0.45) / 0.45)
                if q2 > 0:
                    pul = 1 + 0.035 * math.sin(max(0.0, fase - 0.9) * 5.5)
                    bt = Image.new("RGBA", (int(bw) + 40, bh + 40), (0, 0, 0, 0)); bd = ImageDraw.Draw(bt)
                    col = tuple(e.get("accento", [234, 91, 40]))[:3]
                    bd.rounded_rectangle([20, 20, bw + 20, bh + 20], radius=bh // 2, fill=col + (255,))
                    bd.text((20 + (bw - tw - 50) / 2, 20 + (bh - fb.size * 1.25) / 2), testo, font=fb, fill=(255, 255, 255, 255))
                    ax, ay = 20 + (bw - tw - 50) / 2 + tw + 22, 20 + bh / 2 + 2
                    bd.line([(ax, ay), (ax + 30, ay)], fill=(255, 255, 255, 255), width=6)
                    bd.polygon([(ax + 22, ay - 12), (ax + 38, ay), (ax + 22, ay + 12)], fill=(255, 255, 255, 255))
                    sc = (0.85 + 0.15 * q2) * pul
                    tc = e.get("cursore")
                    if tc is not None and 0 <= fase - tc < 0.25:   # il pulsante si abbassa sotto il clic
                        sc *= 1 - 0.09 * math.sin(math.pi * (fase - tc) / 0.25)
                    bt = bt.resize((max(1, int(bt.width * sc)), max(1, int(bt.height * sc))), Image.BILINEAR)
                    bt.putalpha(bt.getchannel("A").point(lambda v: int(v * q2 * alpha)))
                    c.alpha_composite(bt, (int((W - bt.width) / 2), int(y_bott - bt.height / 2)))
                tc = e.get("cursore")
                if tc is not None and fase > tc - 0.5:
                    # cursore che arriva dal basso a destra, clicca il pulsante a «cursore» secondi da t0, poi si dissolve
                    px, py = W / 2 + bw * 0.22, y_bott + 18                       # punta sul pulsante
                    m = _ease((fase - (tc - 0.5)) / 0.5)
                    x0_, y0_ = px + 260 * (1 - m), py + 380 * (1 - m)
                    k_ = fase - tc
                    sc_ = 1 - 0.12 * math.sin(math.pi * k_ / 0.25) if 0 <= k_ < 0.25 else 1.0
                    ac = alpha * min(1.0, (fase - (tc - 0.5)) / 0.2) * (1 - max(0.0, min(1.0, (fase - tc - 1.0) / 0.3)))
                    # onda e cursore su un livello a parte: disegnati direttamente su c con alpha < 255 lo «bucavano»
                    # (dopo la dissolvenza restava la sagoma del cursore, trasparente, sopra i raggi)
                    lv = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lv)
                    if k_ > 0 and k_ < 0.5:   # onda del clic
                        rr = 20 + 120 * _ease(k_ / 0.5)
                        dl.ellipse([px - rr, py - rr, px + rr, py + rr], outline=(255, 255, 255, int(230 * (1 - k_ / 0.5) * alpha)), width=8)
                    if ac > 0.004:
                        Sz = 128 * sc_
                        forma = [(0, 0), (0, 0.80), (0.21, 0.62), (0.36, 0.94), (0.49, 0.88), (0.34, 0.57), (0.60, 0.57)]
                        pts_ = [(x0_ + u * Sz, y0_ + v * Sz) for u, v in forma]
                        om = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                        ImageDraw.Draw(om).polygon([(x + 6, y + 8) for x, y in pts_], fill=(0, 0, 0, int(110 * ac)))
                        c.alpha_composite(om.filter(ImageFilter.GaussianBlur(5)))
                        cur = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                        ImageDraw.Draw(cur).polygon(pts_, fill=(255, 255, 255, 255), outline=(22, 32, 56, 255), width=7)
                        cur.putalpha(cur.getchannel("A").point(lambda v: int(v * ac)))
                        lv.alpha_composite(cur)
                    c.alpha_composite(lv)
                q3 = _ease((fase - e.get("t_sotto", 0.8)) / 0.4)
                if q3 > 0 and e.get("sotto"):
                    fs = _font(e.get("font", self.fb), e.get("size_sotto", 38), e.get("peso"))
                    sw = d.textlength(e["sotto"], font=fs)
                    d.text(((W - sw) / 2, y_sotto + 14 * (1 - q3)), e["sotto"], font=fs, fill=(255, 255, 255, int(240 * q3 * alpha)))
            elif tp == "rec":
                m, L, w = 44, 70, 5
                col = (255, 255, 255, int(220 * alpha))
                top = 40
                for x0, y0, sx, sy in ((m, top + m, 1, 1), (W - m, top + m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)):
                    d.line([(x0, y0), (x0 + sx * L, y0)], fill=col, width=w)
                    d.line([(x0, y0), (x0, y0 + sy * L)], fill=col, width=w)
                if int(t * 2) % 2 == 0:
                    d.ellipse([m + 26, top + m + 26, m + 50, top + m + 50], fill=(235, 40, 40, int(255 * alpha)))
                d.text((m + 62, top + m + 20), "REC", font=self.f_rec, fill=col)
                tc = f"00:{int(t):02d}:{int((t % 1) * 30):02d}"
                d.text((W - m - 26 - d.textlength(tc, font=self.f_rec), top + m + 20), tc, font=self.f_rec, fill=col)
            elif tp == "chip":
                im = chip(e, W, fase, self.f_chip)
                p = _molla(fase / 0.45)
                im = im.resize((max(1, int(im.width * p)), max(1, int(im.height * p))), Image.BILINEAR)
                if alpha < 1:
                    a = im.getchannel("A").point(lambda v: int(v * alpha)); im.putalpha(a)
                cy = self.yf(e.get("y", 0.56), H) * H
                c.alpha_composite(im, (int(W / 2 - im.width / 2), int(cy - im.height / 2)))
            elif tp == "titolo":
                # titolo da film: dissolvenza lenta («entrata», 0,6 s), sale di poco e la spaziatura delle lettere si
                # chiude; una linea d'accento si allunga tra le righe; un riflesso di luce passa una volta sul testo
                q = _ease(fase / e.get("entrata", 0.6))
                a_ = max(0.0, min(q, 1 - max(0.0, (t - t1) / 0.3)))
                if a_ <= 0:
                    continue
                righe = []
                for testo, size, fpath, col in e["righe"]:
                    f = self._fnt(fpath, size)
                    while True:
                        sp = f.size * (e.get("spazio", 0.03) + e.get("spazio_in", 0.12) * (1 - q))
                        ws = [d.textlength(ch, font=f) for ch in testo]
                        tw = sum(ws) + sp * (len(testo) - 1)
                        if tw <= W * 0.86 or f.size <= 24:
                            break
                        f = self._fnt(fpath, f.size - 4)
                    righe.append((testo, f, ws, sp, tw, tuple(col)))
                gap = e.get("gap", 40 if e.get("linea") else 22)
                hs = [r[1].size * 1.12 for r in righe]
                lay = Image.new("RGBA", (W, int(sum(hs) + gap * (len(hs) - 1)) + 60), (0, 0, 0, 0))
                ld = ImageDraw.Draw(lay)
                yy, y_linee = 30, []
                for k, ((testo, f, ws, sp, tw, col), h_) in enumerate(zip(righe, hs)):
                    x = (W - tw) / 2
                    for ch, w_ in zip(testo, ws):
                        ld.text((x, yy - f.size * 0.08), ch, font=f, fill=col)
                        x += w_ + sp
                    yy += h_ + gap
                    y_linee.append(yy - gap / 2)
                if e.get("linea") and len(righe) > 1:   # linea d'accento tra la prima e la seconda riga
                    lw = W * 0.30 * _ease((fase - 0.2) / 0.6)
                    if lw > 2:
                        yl = y_linee[0]
                        ld.rectangle([W / 2 - lw / 2, yl - 3, W / 2 + lw / 2, yl + 3], fill=tuple(e["linea"]))
                ps = (fase - e.get("riflesso", 0.45)) / 0.9
                if 0 < ps < 1:   # riflesso: banda inclinata chiara, solo dentro le lettere
                    band = Image.new("L", lay.size, 0)
                    xc = -300 + (W + 600) * _ease(ps)
                    hh_ = lay.height
                    ImageDraw.Draw(band).polygon([(xc, 0), (xc + 110, 0), (xc + 110 - hh_ * 0.45, hh_), (xc - hh_ * 0.45, hh_)], fill=200)
                    band = band.filter(ImageFilter.GaussianBlur(18))
                    from PIL import ImageChops
                    lum = ImageChops.multiply(band, lay.getchannel("A"))
                    lay.alpha_composite(Image.merge("RGBA", (Image.new("L", lay.size, 255),) * 3 + (lum,)))
                ombra = lay.getchannel("A").filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.8))
                comp = Image.new("RGBA", lay.size, (0, 0, 0, 0))
                comp.alpha_composite(Image.merge("RGBA", (Image.new("L", lay.size, 0),) * 3 + (ombra,)), (0, 0))
                comp.alpha_composite(lay)
                if a_ < 1:
                    comp.putalpha(comp.getchannel("A").point(lambda v: int(v * a_)))
                cy = self.yf(e.get("y", 0.35), H) * H - 26 * (1 - q)
                c.alpha_composite(comp, (0, int(cy - lay.height / 2)))
            elif tp == "wordart":
                # scritta WordArt che entra alla Movie Maker: zoom | gira | vola_sx | vola_dx | vola_su | rimbalzo | macchina
                f = self._fnt(e.get("font", self.fb), e.get("size", 120))
                anim = e.get("entrata", "zoom")
                p = max(0.0, min(1.0, fase / e.get("dur_in", 0.7)))
                n = None
                if anim == "macchina":
                    tot = len(e["testo"].replace("\n", ""))
                    n = int(tot * p)
                    if n <= 0:
                        continue
                    n = None if n >= tot else n
                kid = (e["testo"], e.get("size"), e.get("font"), e.get("riempimento"), e.get("forma"), e.get("t0"))
                key = ("wordart", kid, n)   # chiave stabile: nel 4:5 «e» è un dizionario nuovo a ogni fotogramma
                if key not in self.cache:
                    self.cache[key] = wordart(e, f, n)
                im = self.cache[key]
                cx, cy = e.get("x", 0.5) * W, self.yf(e.get("y", 0.4), H) * H
                k_fit = ("wordart_fit", kid)   # la scritta intera deve stare nel 92% della larghezza
                if k_fit not in self.cache:
                    self.cache[k_fit] = min(1.0, W * e.get("max_larghezza", 0.92) / max(1, wordart(e, f).width - 100))
                sc, rot, dx, dy = self.cache[k_fit], e.get("angolo", 0.0), 0.0, 0.0
                q = _ease(p)
                if anim == "zoom":
                    sc = 3.0 - 2.0 * q
                elif anim == "gira":
                    rot += -720 * (1 - q); sc = 0.08 + 0.92 * q
                elif anim == "vola_sx":
                    dx = -W * 1.1 * (1 - q); rot += 12 * (1 - q)
                elif anim == "vola_dx":
                    dx = W * 1.1 * (1 - q); rot += -12 * (1 - q)
                elif anim == "vola_su":
                    dy = H * 0.7 * (1 - q)
                elif anim == "rimbalzo":
                    dy = -H * 0.55 * (1 - _rimbalzo(p))
                if p >= 1:   # dopo l'entrata: respira e dondola piano
                    sc *= 1 + 0.035 * math.sin((fase - e.get("dur_in", 0.7)) * 5.0)
                    rot += e.get("dondola", 2.5) * math.sin((fase - e.get("dur_in", 0.7)) * 2.6)
                if t > t1:   # uscita: si ingrandisce mentre sfuma
                    sc *= 1 + 1.2 * (t - t1) / 0.3
                a_ = alpha if anim not in ("zoom", "gira") else min(alpha, _ease(p * 2.5))
                im2 = im
                if abs(sc - 1) > 0.002:
                    im2 = im2.resize((max(1, int(im2.width * sc)), max(1, int(im2.height * sc))), Image.BILINEAR)
                if abs(rot) > 0.05:
                    im2 = im2.rotate(rot, resample=Image.BICUBIC, expand=True)
                if a_ < 1:
                    im2 = im2.copy(); im2.putalpha(im2.getchannel("A").point(lambda v: int(v * a_)))
                _incolla(c, im2, cx + dx - im2.width / 2, cy + dy - im2.height / 2)
                if e.get("stelline") and p >= 0.6 and t <= t1:   # brillantini attorno alla scritta
                    lv = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lv)
                    rnd = random.Random(int(e.get("t0", 0) * 1000))
                    bw_, bh_ = im.width * 0.5 * self.cache[k_fit], im.height * 0.42 * self.cache[k_fit]
                    for s_ in range(e.get("n_stelline", 9)):
                        sx_, sy_ = cx + dx + rnd.uniform(-bw_, bw_), cy + dy + rnd.uniform(-bh_, bh_)
                        ph_ = rnd.uniform(0, 6.28)
                        k_ = max(0.0, math.sin(fase * 5.5 + ph_))
                        if k_ > 0.05:
                            _stella(dl, sx_, sy_, 10 + 26 * k_, (255, 255, 255, int(235 * k_ * a_)))
                    c.alpha_composite(lv.filter(ImageFilter.GaussianBlur(3)))
                    c.alpha_composite(lv)
            elif tp == "fuochi":
                # fuochi d'artificio: scoppi di particelle colorate con scia, gravità e bagliore. scoppi: [[t, x, y], ...]
                lv = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lv)
                pal = [(255, 80, 80), (255, 210, 60), (80, 220, 255), (170, 110, 255), (120, 255, 120), (255, 140, 220)]
                for i_, (ts, xr, yr) in enumerate(e["scoppi"]):
                    q_ = t - ts
                    if q_ < 0 or q_ > 1.7:
                        continue
                    rnd = random.Random(int(ts * 1000) + i_)
                    col = pal[rnd.randrange(len(pal))]
                    x0_, y0_ = xr * W, self.yf(yr, H) * H
                    R_ = e.get("raggio", 300) * rnd.uniform(0.8, 1.1)
                    a0 = max(0.0, 1 - q_ / 1.7) * alpha
                    for k in range(80):
                        ang = 6.2832 * k / 80 + rnd.uniform(-0.06, 0.06)
                        v = R_ * (rnd.uniform(0.85, 1.0) if k % 2 else rnd.uniform(0.45, 0.7))   # due anelli
                        def pos(qq):
                            rr = v * (1 - math.exp(-qq * 3.4))
                            return x0_ + math.cos(ang) * rr, y0_ + math.sin(ang) * rr + 170 * qq * qq
                        xa, ya = pos(max(0.0, q_ - 0.16)); xb, yb = pos(q_)
                        dl.line([(xa, ya), (xb, yb)], fill=col + (int(235 * a0),), width=7)
                        if (k + int(q_ * 30)) % 4:   # scintillio
                            dl.ellipse([xb - 7, yb - 7, xb + 7, yb + 7], fill=(255, 255, 240, int(255 * a0)))
                    if q_ < 0.15:   # piccolo lampo al centro dello scoppio
                        rr = 30 + 80 * q_
                        dl.ellipse([x0_ - rr, y0_ - rr, x0_ + rr, y0_ + rr], fill=(255, 255, 240, int(200 * (1 - q_ / 0.15) * alpha)))
                c.alpha_composite(lv.filter(ImageFilter.GaussianBlur(7)))
                c.alpha_composite(lv)
            elif tp == "timbro":
                ft = self._fnt(e["font"], e.get("size", 96)) if e.get("font") else self.f_timbro
                if e.get("fondo"):
                    k = ("timbro", e["testo"], tuple(e["fondo"]), ft.size)
                    if k not in self.cache:
                        self.cache[k] = timbro_pieno(e, ft)
                    im = self.cache[k]
                else:
                    im = timbro(e, ft, fase)
                p = min(1.0, fase / 0.16)
                sc = 1.9 - 0.9 * p ** 2 if p < 1 else 1 + 0.03 * math.exp(-(fase - 0.16) * 10) * math.sin((fase - 0.16) * 40)
                im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
                a = im.getchannel("A").point(lambda v: int(v * min(alpha, _ease(fase / 0.1)))); im.putalpha(a)
                cy = self.yf(e.get("y", 0.42), H) * H
                c.alpha_composite(im, (int(W / 2 - im.width / 2), int(cy - im.height / 2)))
