"""Legge e scrive la configurazione del progetto (.env nella cartella principale, incluso nella repository).
Uso da riga di comando:
  python3 kit/config.py                      mostra i valori (vuoti = da chiedere all'utente)
  python3 kit/config.py CHIAVE valore        scrive un valore (lo usa Claude dopo averlo chiesto)
  python3 kit/config.py --asset              stampa il percorso della cartella asset su questo computer
Nel .env non vanno mai chiavi API, password o token."""
import ctypes, ctypes.util, glob, os, re, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV = os.path.join(R, ".env")


def leggi():
    v = {}
    if os.path.exists(ENV):
        for riga in open(ENV, encoding="utf-8"):
            m = re.match(r"^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$", riga)
            if m:
                v[m.group(1)] = m.group(2).strip('"').strip("'")
    return v


def scrivi(chiave, valore):
    testo = open(ENV, encoding="utf-8").read() if os.path.exists(ENV) else ""
    riga = f"{chiave}={valore}"
    if re.search(rf"^{chiave}=.*$", testo, re.M):
        testo = re.sub(rf"^{chiave}=.*$", lambda _: riga, testo, flags=re.M)
    else:
        testo = testo.rstrip("\n") + "\n" + riga + "\n"
    open(ENV, "w", encoding="utf-8").write(testo)


def _id_drive(percorso):
    try:
        libc = ctypes.CDLL(ctypes.util.find_library("c"))
        b = ctypes.create_string_buffer(256)
        n = libc.getxattr(percorso.encode(), b"com.google.drivefs.item-id#S", b, 256, 0, 0)
        return b.raw[:n].decode() if n > 0 else None
    except Exception:
        return None


def trova_su_drive(id_cartella, profondita=4):
    """Cerca nelle cartelle di Google Drive per desktop la cartella con questo ID."""
    basi = sorted(glob.glob(os.path.expanduser("~/Library/CloudStorage/GoogleDrive-*")), key=lambda p: " (" in p)
    for base in basi:
        for radice in sorted(glob.glob(os.path.join(base, "*"))):
            livello = [radice]
            for _ in range(profondita):
                prossimo = []
                for d in livello:
                    if _id_drive(d) == id_cartella:
                        return d
                    try:
                        prossimo += [e.path for e in os.scandir(d) if e.is_dir(follow_symlinks=False) and not e.name.startswith(".")]
                    except OSError:
                        pass
                livello = prossimo
    return None


def cartella_asset():
    """Percorso della cartella asset su questo computer, o '' se non si trova.
    Se CARTELLA_ASSET è vuota o non esiste su questo computer, la cerca ogni volta da ASSET_DRIVE_ID
    senza scriverla nel .env: il percorso cambia da computer a computer e il .env è condiviso."""
    v = leggi()
    a = os.path.expanduser(v.get("CARTELLA_ASSET", ""))
    if a and os.path.isdir(a):
        return a
    if v.get("ASSET_DRIVE_ID"):
        trovata = trova_su_drive(v["ASSET_DRIVE_ID"])
        if trovata:
            return trovata
    return ""


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--asset"]:
        print(cartella_asset() or "")
    elif len(a) >= 2:
        scrivi(a[0], " ".join(a[1:])); print(f"{a[0]} scritto nel .env")
    else:
        for k, val in leggi().items():
            if k == "CARTELLA_ASSET" and not val:
                trovata = cartella_asset()
                print(f"{k}=   (trovata da sola: {trovata})" if trovata else f"{k}=   <- vuoto e non trovata: chiedere all'utente")
                continue
            print(f"{k}={val}" if val else f"{k}=   <- vuoto: chiedere all'utente se serve")
