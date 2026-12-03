"""Aggiorna la copia del progetto su Drive (campo repo_drive di PREFERENZE.md) con testi, istruzioni e codice.
Non copia i media: video, lavorazioni, materiali e personaggi stanno già nella cartella asset su Drive.
Non tocca PREFERENZE.md, che è diverso su ogni computer.
Copia solo i file più nuovi di quelli su Drive (non sovrascrive modifiche più recenti fatte là) e non cancella niente.
Uso: python3 kit/sincronizza_repo.py            (prova a vuoto: elenca cosa verrebbe aggiornato)
     python3 kit/sincronizza_repo.py --esegui"""
import os, re, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
m = re.search(r"^- repo_drive:[ \t]*(.*)$", open(os.path.join(R, "PREFERENZE.md")).read(), re.M)
D = os.path.expanduser(m.group(1).strip()) if m else ""
if not D:
    sys.exit("repo_drive non impostato in PREFERENZE.md: chiedi all'utente dove si trova la copia del progetto su Drive.")
if os.path.realpath(D) == os.path.realpath(R):
    sys.exit("repo_drive è questa stessa cartella: non c'è niente da sincronizzare.")
if not os.path.isdir(D):
    sys.exit(f"repo_drive non esiste: {D}. Chiedi all'utente se crearla o dove si trova.")
ESCLUDI = ["PREFERENZE.md", ".git", ".DS_Store", "__pycache__", "materiali", "materiali-*", "cast", "cast-*",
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
