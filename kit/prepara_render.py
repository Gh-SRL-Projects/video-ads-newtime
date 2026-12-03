#!/usr/bin/env python3
"""Clip verticali (1080x1920) dal render esploso del brand, per lo stile «futuristico nel centro storico».

Dal render 16:9 su fondo grigio (226) si toglie lo sfondo (colorkey); il coppo diventa un ologramma con alone
azzurro sopra il centro storico sfocato, scurito e con una griglia luminosa. Un'inquadratura virtuale segue il
coppo, perché nel render la camera si sposta (centro ~958 px da chiuso, ~1418 px da aperto).

Uscite in materiali/coppo/render2/verticali/:
  apre.mp4       coppo intero che ruota → si apre negli strati (sorgente 0,6-4,6 s), poi fermo aperto
  chiude.mp4     gli strati si richiudono (sorgente 12,5-17,3 s, accelerato 3x)
  colori.mp4     le 5 varianti di colore (sorgente 17,4-20,0 s), inquadrate per intero
  coppo_ologramma.png  coppo chiuso scontornato (per le grafiche e il cartello)
  sfondo_cartello.png  sfondo del cartello finale
Le posizioni degli strati nel fotogramma verticale (coppo aperto) sono in strati.json.
"""
import json, os, subprocess

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(R, "materiali/coppo/render2/Animazione Coppo Esploso Tecnico_DEF 140926.mp4")
SFONDO = os.path.join(R, "materiali/sergio/clip/1020_5ebd7887.mp4")   # volo sul centro storico
OUT = os.path.join(R, "materiali/coppo/render2/verticali")
CW, SC, Y0 = 1000, 1.08, 250          # finestra di 1000 px della sorgente → 1080 px, coppo a y=250
GRIGLIA = "0x50E6FF@0.10"


def sh(args):
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y"] + args, check=True)


def sfondo(dur):
    return (f"[0:v]trim=0:{dur},setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
            f"gblur=sigma=9,eq=brightness=-0.17:saturation=0.85:contrast=1.05,"
            f"colorbalance=rs=-0.04:bs=0.12:bm=0.06,"
            f"drawgrid=w=72:h=72:t=1:c={GRIGLIA},vignette=PI/4,fps=30,format=yuv420p[bg]")


def ologramma(src_filtro, w, x, y):
    """Render scontornato con alone azzurro, sovrapposto allo sfondo."""
    return (f"{src_filtro},colorkey=0xE2E2E2:0.055:0.10,format=rgba,split[r][g];"
            f"[g]gblur=sigma=22,colorchannelmixer=rr=0.2:gg=0.9:bb=1.2:aa=0.7[alone];"
            f"[bg][alone]overlay={x}:{y}[b1];[b1][r]overlay={x}:{y},format=yuv420p[v]")


def clip(nome, t0, t1, speed, crop_x, dur_out, coda=4.0, cw=CW, y0=Y0):
    """crop_x: espressione in funzione di t (tempo della sorgente, già rifasato da t0)."""
    sc = 1080 / cw
    src = (f"[1:v]trim={t0}:{t1},setpts=(PTS-STARTPTS)/{speed},fps=30,"
           f"crop={cw}:1080:'{crop_x}':0,scale=1080:{int(1080 * sc) // 2 * 2},tpad=stop_mode=clone:stop_duration={coda}")
    sh(["-stream_loop", "-1", "-i", SFONDO, "-i", SRC, "-filter_complex",
        sfondo(dur_out) + ";" + ologramma(src, 1080, 0, y0), "-map", "[v]", "-t", f"{dur_out}",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", os.path.join(OUT, nome)])


def lin(t, a, b, va, vb):
    return f"if(lt({t},{a}),{va},if(gt({t},{b}),{vb},{va}+({vb}-{va})*({t}-{a})/({b}-{a})))"


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    # apre: centro 958 fino a 3,5 s sorgente, poi verso 1418 entro 4,5 s (t qui = tempo sorgente - 0,6)
    cx = lin("t*1", 2.9, 3.9, 958 - CW // 2, 1418 - CW // 2)
    clip("apre.mp4", 0.6, 4.6, 1.0, cx, 9.0, coda=6.0)
    # chiude: da 1418 a 962 tra 12,5 e 15 s sorgente; accelerato 3x (t in uscita = (sorgente-12,5)/3)
    cx = lin("t*3", 0.0, 2.5, 1418 - CW // 2, 962 - CW // 2)
    clip("chiude.mp4", 12.5, 17.3, 3.0, cx, 2.0, coda=0.5)
    # colori: tutta la larghezza
    clip("colori.mp4", 17.4, 20.0, 1.0, "0", 4.0, coda=2.0, cw=1920, y0=560)
    # ologramma del coppo chiuso
    sh(["-ss", "1.5", "-i", SRC, "-frames:v", "1", "-vf", "crop=900:600:510:280,colorkey=0xE2E2E2:0.055:0.10,format=rgba",
        os.path.join(OUT, "coppo_ologramma.png")])
    # sfondo del cartello: centro storico scuro con griglia e il coppo aperto in basso, sotto pulsante e testi
    sh(["-stream_loop", "-1", "-i", SFONDO, "-ss", "4.5", "-i", SRC, "-filter_complex",
        sfondo(1) + ";" + ologramma(f"[1:v]trim=0:0.04,crop={CW}:1080:{1418 - CW // 2}:0,scale=1080:1166,"
                                    f"colorchannelmixer=aa=0.35", 1080, 0, 1400).replace("[v]", "[v0]")
        + ";[v0]format=rgb24[v]", "-map", "[v]", "-frames:v", "1", os.path.join(OUT, "sfondo_cartello.png")])
    # posizioni degli strati (y al centro, coppo aperto): y_finale = Y0 + y_sorgente * 1080/CW
    k = 1080 / CW
    strati = {"vetro": 165, "vernice": 322, "pellicola_sup": 470, "cella": 587, "pellicola_inf": 705,
              "eva": 845, "junction": 967}
    alt = {"vetro": 115, "vernice": 110, "pellicola_sup": 100, "cella": 90, "pellicola_inf": 95, "eva": 125, "junction": 40}
    x0, x1 = (1014 - (1418 - CW // 2)) * k, (1817 - (1418 - CW // 2)) * k
    json.dump({n: dict(y=round(Y0 + y * k), h=round(alt[n] * k), x0=round(x0), x1=round(x1)) for n, y in strati.items()},
              open(os.path.join(OUT, "strati.json"), "w"), indent=1)
    print("ok")
