#!/usr/bin/env python3
"""Sottotitoli sincronizzati parola per parola per video ads realistiche.

Uso:
  1) python3 crea_sottotitoli.py trascrivi voce.mp3
       -> crea words.json e stampa le parole numerate (indice:parola[secondi])
  2) scrivi chunks.json: lista di [indice_prima_parola, indice_ultima_parola, "testo"]
       - testo ESATTO dello script (il trascrittore sbaglia nomi e numeri)
       - 2-5 parole per blocco, max ~22 caratteri per riga, a capo con \\N, max 2 righe
  3) python3 crea_sottotitoli.py ass words.json chunks.json subs.ass [offset_voce_s] [formato]
       - offset_voce_s: ritardo della voce nel montaggio (default 0.3)
       - formato: 9x16 (default) oppure 4x5
"""
import json
import sys

# Posizione: centro-basso, sopra la zona occupata dai pulsanti e dalle didascalie delle app.
FORMATI = {
    "9x16": {"w": 1080, "h": 1920, "margin_v": 700},   # sottotitolo intorno a y ≈ 1220
    "4x5": {"w": 1080, "h": 1350, "margin_v": 260},
}


def stile(margin_v):
    # Bianco, grassetto, riquadro nero semitrasparente (BorderStyle 3), allineato in basso al centro.
    return ("Style: Sub,Arial,62,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,"
            f"-1,0,0,0,100,100,0,0,3,14,0,2,80,80,{margin_v},1")


def trascrivi(audio):
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(audio, language="it", word_timestamps=True)
    W = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)}
         for s in segs for w in s.words]
    json.dump(W, open("words.json", "w"), ensure_ascii=False)
    print(" ".join(f"{i}:{x['w']}[{x['s']}]" for i, x in enumerate(W)))


def ts(x):
    return f"0:{int(x // 60):02d}:{x % 60:05.2f}"


def ass(words, chunks, out, off=0.3, formato="9x16"):
    f = FORMATI[formato]
    W = json.load(open(words))
    C = json.load(open(chunks))
    L = []
    for i, (a, b, t) in enumerate(C):
        st = W[a]["s"] + off
        en = (W[C[i + 1][0]]["s"] + off - 0.04) if i + 1 < len(C) else W[b]["e"] + off + 0.5
        en = min(en, W[b]["e"] + off + 0.6)
        L.append(f"Dialogue: 0,{ts(st)},{ts(en)},Sub,,0,0,0,,{t}")
    hdr = (f"[Script Info]\nScriptType: v4.00+\nPlayResX: {f['w']}\nPlayResY: {f['h']}\n\n"
           "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, "
           "OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, "
           "Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, "
           f"Encoding\n{stile(f['margin_v'])}\n\n[Events]\nFormat: Layer, Start, End, Style, Name, "
           "MarginL, MarginR, MarginV, Effect, Text\n")
    open(out, "w").write(hdr + "\n".join(L) + "\n")
    print(f"{len(L)} sottotitoli scritti in {out} ({formato})")


if __name__ == "__main__":
    if sys.argv[1] == "trascrivi":
        trascrivi(sys.argv[2])
    else:
        ass(sys.argv[2], sys.argv[3], sys.argv[4],
            float(sys.argv[5]) if len(sys.argv) > 5 else 0.3,
            sys.argv[6] if len(sys.argv) > 6 else "9x16")
