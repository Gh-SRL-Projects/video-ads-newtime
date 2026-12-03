#!/usr/bin/env python3
"""Fondo «blueprint» per le scene grafiche dell'infografica: blu disegno tecnico, quadrettatura chiara, vignetta.
Esce un MP4 1080x1920 (il 4:5 lo ritaglia al centro) con una lenta deriva della griglia, così non sembra un fermo immagine.

Uso: python3 fondo_blueprint.py uscita.mp4 [durata=14]
"""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H, FPS = 1080, 1920, 30


def lastra(W=W, H=H + 120):
    y, x = np.mgrid[0:H, 0:W]
    r = np.sqrt(((x - W / 2) / W) ** 2 + ((y - H / 2) / H) ** 2)
    k = np.clip(1 - r * 1.25, 0, 1)[..., None]
    c0, c1 = np.array([7, 18, 36]), np.array([16, 40, 74])
    im = Image.fromarray((c0 + (c1 - c0) * k).astype(np.uint8)).convert("RGBA")
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for i, xx in enumerate(range(0, W + 1, 30)):
        d.line([(xx, 0), (xx, H)], fill=(150, 190, 235, 34 if i % 5 == 0 else 13), width=2 if i % 5 == 0 else 1)
    for i, yy in enumerate(range(0, H + 1, 30)):
        d.line([(0, yy), (W, yy)], fill=(150, 190, 235, 34 if i % 5 == 0 else 13), width=2 if i % 5 == 0 else 1)
    im.alpha_composite(g)
    return im.convert("RGB")


def main(out, dur=14.0):
    L = lastra()
    n = int(dur * FPS)
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", out],
                         stdin=subprocess.PIPE)
    for i in range(n):
        dy = int(round(120 * i / n))          # deriva lenta verso l'alto: 120 px in tutta la durata
        p.stdin.write(L.crop((0, dy, W, dy + H)).tobytes())
    p.stdin.close(); p.wait()


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 14.0)
