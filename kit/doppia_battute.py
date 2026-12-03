"""Doppiaggio per battuta. Allinea le parole della clip (Whisper) a quelle della traccia ElevenLabs data a Seedance
(Whisper su battute/tracce/cNNN.wav, tempi delle battute in tracce/tempi.json) e sposta ogni battuta della mediana degli scarti.
uso: python3 doppia.py clip.mp4 nome_whisper_clip NNN out.wav  -> stampa gli inizi; scrive la voce doppiata lunga quanto serve"""
import json, re, subprocess, sys, difflib, statistics
import os
S = os.environ.get("DOPPIA_DIR", os.getcwd())   # cartella di lavoro: battute/pulite/<id>.wav, wh/
TRASCRIVI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "trascrivi.sh")
norm = lambda w: re.sub(r"[^a-zàèéìòù]", "", w.lower())
def parole(nome):
    d = json.load(open(f"{S}/wh/{nome}.json")); out = []; cur = None
    for s in d["transcription"]:
        cur = None
        for t in s["tokens"]:
            x = t["text"]
            if x.startswith("[_") or not x.strip(): continue
            if x.startswith(" ") or cur is None:
                cur = [x.strip(), t["t_dtw"] / 100]; out.append(cur)
            else: cur[0] += x.strip()
    return [(norm(w), t) for w, t in out if norm(w)]
clip, nc, c, out = sys.argv[1:5]
tr = f"{S}/battute/tracce/c{c}.wav"
if not __import__("os").path.exists(f"{S}/wh/t{c}.json"):
    subprocess.run([TRASCRIVI, tr, f"t{c}"], capture_output=True)
A, B = parole(f"t{c}"), parole(nc)
m = difflib.SequenceMatcher(None, [w for w, _ in A], [w for w, _ in B], autojunk=False)
coppie = [(A[b.a + k][1], B[b.b + k][1]) for b in m.get_matching_blocks() for k in range(b.size)]
righe = json.load(open(f"{S}/battute/tracce/tempi.json"))[c]["battute"]
dur = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
T = dur(clip); ins, fl, fine, ult = [], [], 0, 0
for k, (i, a, e) in enumerate(righe):
    dd = [cb - ta for ta, cb in coppie if a - 0.1 <= ta <= e + 0.1]
    delta = statistics.median(dd) if dd else ult
    ult = delta
    t = max(a + delta, fine + 0.04, 0)
    f = f"{S}/battute/pulite/{i}.wav"; fine = t + dur(f)
    ins += ["-i", f]; ms = int(t * 1000); fl.append(f"[{k}:a]adelay={ms}|{ms}[p{k}]")
    print(f"  {i}: {a:5.2f} → {t:5.2f} s (scarto {delta:+.2f}, {len(dd)} parole)  fine {fine:5.2f}")
L = max(T, fine + 0.05)
fl.append("".join(f"[p{k}]" for k in range(len(righe))) + f"amix=inputs={len(righe)}:normalize=0,apad=whole_dur={L},atrim=0:{L}[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "[a]", "-ar", "48000", "-ac", "1", out], check=True)
print(f"  clip {T:.2f} s, voce fino a {fine:.2f} s")
