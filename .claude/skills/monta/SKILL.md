---
name: monta
description: Monta un'ad del progetto video ads New Time in 9:16 e 4:5. Prepara voce e sottotitoli, scrive il montaggio, fa il render, controlla volume e fotogrammi e salva i video nella cartella giusta. Da usare quando le clip di un'ad sono pronte o quando l'utente chiede di montare, rimontare o correggere un video.
---

# Montaggio

## 1. Preparazione
1. Leggi il `brief.md` dell'ad (sezione «Regole solo per questo video») e il file della sua serie, poi `istruzioni/metodo/montaggio-e-audio.md` e `stili-grafici.md`, il file del tipo di video e i README di brand e prodotto (`brand/<brand>/README.md`, `prodotti/<prodotto>/README.md`): alcuni hanno regole proprie, per esempio BVS vuole i sottotitoli sempre.
2. Controlla che ci siano `ffmpeg`, `python3` con Pillow e numpy, e `whisper-cli` con il modello `~/.cache/whisper/ggml-large-v3-turbo.bin`. Se manca qualcosa, di' all'utente cosa manca e chiedi il permesso di installarlo; con il sì installalo tu e controlla che funzioni (`PREFERENZE.md`, sezione 2, punto 4).
3. Controlla gli asset con `python3 kit/collega_asset.py --verifica`. Se la cartella asset non si trova, chiedi all'utente dove si trova e scrivila nel `.env` (`python3 kit/config.py CARTELLA_ASSET "<percorso>"`); se mancano collegamenti, lancia `python3 kit/collega_asset.py`.

## 2. Audio
1. **Voce:**
   - presentatore: voce continua del personaggio;
   - storia con personaggi: battute ElevenLabs, rimesse con `kit/doppia_battute.py` dove la pronuncia della clip è sbagliata;
   - canzone: la traccia scelta.
2. **Labiale:** se serve, allinealo come in `istruzioni/tipi-video/con-avatar/presentatore.md`.
3. **Tempi delle parole** con Whisper e DTW (`kit/trascrivi.sh`). Per le canzoni, prima la voce isolata con Demucs.
4. **Mix:**
   - voce sempre in primo piano;
   - musica con ducking;
   - effetti tagliati corti;
   - nessuna saturazione (picco del mix entro -1,5 dBFS).

## 3. Montaggio e render
1. Scrivi o adatta un costruttore `kit/costruisci_<ad>.py` partendo dal più simile già esistente (elenco nei file del tipo di video). Deve scrivere `ads/<ad>/montaggio.json` e `lavoro/mix.wav`.
2. Render: `python3 kit/monta_locale.py ads/<ad>/montaggio.json 9x16`, poi `4x5`. Sono lavori lunghi (3-9 minuti a formato): lanciali in background e dai all'utente una stima del tempo.
3. I video escono in `ads/<ad>/video/`, collegamento alla cartella asset. Se per errore è una cartella vera, alla fine lancia `python3 kit/sposta_media.py`, poi `--esegui`.

## 4. Controlli prima di consegnare
- **Volume:** -14 LUFS integrati (±0,5), picco vero sotto -1 dBFS, nessun campione saturo. Misura con `ffmpeg -af ebur128=peak=true` sul file finale.
- **Fotogrammi:** estrai un fotogramma ogni 2-3 secondi, in tutti e due i formati, e guardali:
  - testi dentro le zone sicure e mai sul bordo;
  - niente bande nere;
  - prodotto vero;
  - nessuna persona dove non deve esserci;
  - nel 4:5 niente elementi tagliati.
- **Sottotitoli:** sincronizzati alla voce e completi secondo le regole del brand e del prodotto.
- **Conformità:** checklist di `azienda/conformita.md` e dell'eventuale `conformita.md` del prodotto.

## 5. Consegna
1. Riferisci all'utente:
   - durata, volume, picco;
   - punti da sentire a orecchio (parole che Whisper sente diverse).
2. Chiedi dove consegnare, se non è scritto. Il cliente finale non deve vedere due versioni dello stesso script.
3. Aggiorna `memoria.md` (registro) e la tabella «Ads fatte» del README del prodotto.
4. Chiedi all'utente se aggiornare anche la copia del progetto su Drive (`PREFERENZE.md`, sezione 6): prima `python3 kit/sincronizza_repo.py` (prova a vuoto, mostra l'elenco), poi `--esegui` dopo l'ok.
