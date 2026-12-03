"""Aggiorna la copia del progetto su Drive (REPO_DRIVE nel .env) con testi, istruzioni e codice.
Non copia i media: video, lavorazioni, materiali e personaggi stanno già nella cartella asset su Drive.
Copia solo i file più nuovi di quelli su Drive (non sovrascrive modifiche più recenti fatte là) e non cancella niente.
Uso: python3 kit/sincronizza_repo.py            (prova a vuoto: elenca cosa verrebbe aggiornato)
     python3 kit/sincronizza_repo.py --esegui"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import leggi
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.expanduser(leggi().get("REPO_DRIVE", ""))
if not D:
    sys.exit("REPO_DRIVE vuoto nel .env: chiedi all'utente se tiene una copia del progetto su Drive e dove si trova (python3 kit/config.py REPO_DRIVE \"<percorso>\").")
if os.path.realpath(D) == os.path.realpath(R):
    sys.exit("REPO_DRIVE è questa stessa cartella: non c'è niente da sincronizzare.")
if not os.path.isdir(D):
    sys.exit(f"REPO_DRIVE non esiste: {D}. Chiedi all'utente se crearla o dove si trova.")
ESCLUDI = [".git", ".DS_Store", "Icon?", "__pycache__", "materiali", "materiali-*", "cast", "cast-*",
           "ads/*/video", "ads/*/lavoro", "ads/*/voce", "*.mp4", "*.mov", "*.wav", "*.mp3", "*.m4a", "*.webm"]
cmd = ["rsync", "-a", "--update", "--no-links", "--itemize-changes"]
for e in ESCLUDI:
    cmd += ["--exclude", e]
if "--esegui" not in sys.argv:
    cmd.append("--dry-run")
cmd += [R + "/", D + "/"]
out = subprocess.run(cmd, capture_output=True, text=True)
righe = [l for l in out.stdout.splitlines() if l[:2] in (">f", "cd") and not l.startswith("cd+++++++++ ./")]
for l in righe:
    print(("nuovo     " if "+++++" in l else "aggiornato") + "  " + l.split(" ", 1)[1])
print(f"{len(righe)} file/cartelle", "AGGIORNATI su Drive" if "--esegui" in sys.argv else "da aggiornare (prova a vuoto)", "→", D)
if out.returncode not in (0, 23, 24):
    sys.exit(out.stderr)
