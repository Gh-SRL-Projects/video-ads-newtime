"""Sposta nella cartella asset i media finiti per errore dentro il progetto e lascia un collegamento al loro posto.
- ads/<ad>/video/ e ads/<ad>/lavoro/ se sono cartelle vere: vanno in <asset>/prodotti/<prodotto>/ads/<ad>/;
- altri file media dentro un'ad (voce/, motion/*.mov, mix_labiale.wav…): stesso posto, stesso percorso relativo.
Cartella asset e funnel: PREFERENZE.md (cartella_asset) e kit/asset.json (funnel).
Uso: python3 kit/sposta_media.py            (prova a vuoto)
     python3 kit/sposta_media.py --esegui"""
import json, os, re, sys, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FUNNEL = json.load(open(os.path.join(R, "kit", "asset.json")))["funnel"]
MEDIA = (".mp4", ".mov", ".wav", ".mp3", ".m4a", ".webm", ".png", ".jpg", ".jpeg")
m = re.search(r"^- cartella_asset:[ \t]*(.*)$", open(os.path.join(R, "PREFERENZE.md")).read(), re.M)
A = os.path.expanduser(m.group(1).strip()) if m else ""
if not A or not os.path.isdir(A):
    sys.exit("cartella_asset non impostata o inesistente in PREFERENZE.md: chiedi all'utente dove si trova la cartella asset.")
esegui = "--esegui" in sys.argv
azioni = []
for ad in sorted(os.listdir(os.path.join(R, "ads"))):
    pa = os.path.join(R, "ads", ad)
    if not os.path.isdir(pa) or ad.startswith("_"):
        continue
    funnel = next((f for k, f in FUNNEL.items() if k in ad), None)
    if funnel is None:
        print(f"!! {ad}: funnel sconosciuto, aggiungilo a 'funnel' in kit/asset.json"); continue
    dest_ad = os.path.join(A, "prodotti", funnel, "ads", ad)
    for sub in ("video", "lavoro"):
        p = os.path.join(pa, sub)
        if os.path.isdir(p) and not os.path.islink(p):
            azioni.append(("cartella", p, os.path.join(dest_ad, sub)))
    for base, dirs, files in os.walk(pa):
        dirs[:] = [d for d in dirs if not (base == pa and d in ("video", "lavoro")) and not os.path.islink(os.path.join(base, d))]
        for f in files:
            src = os.path.join(base, f)
            if f.lower().endswith(MEDIA) and not os.path.islink(src):
                azioni.append(("file", src, os.path.join(dest_ad, os.path.relpath(src, pa))))
for tipo, src, dst in azioni:
    print(f"{tipo:8s} {os.path.relpath(src, R)}  ->  {os.path.relpath(dst, A)}")
    if not esegui:
        continue
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if tipo == "cartella" and os.path.isdir(dst):
        for x in os.listdir(src):
            if os.path.exists(os.path.join(dst, x)):
                raise SystemExit(f"esiste già: {os.path.join(dst, x)}")
            shutil.move(os.path.join(src, x), os.path.join(dst, x))
        os.rmdir(src)
    else:
        if os.path.exists(dst):
            raise SystemExit(f"esiste già: {dst}")
        shutil.move(src, dst)
    os.symlink(dst, src)
print(len(azioni), "spostamenti", "ESEGUITI" if esegui else "(prova a vuoto)")
