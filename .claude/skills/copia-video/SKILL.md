---
name: copia-video
description: Rifà un video di riferimento (di un concorrente o trovato sui social) per un prodotto New Time. Tiene struttura, ritmo e inquadrature e cambia prodotto, persone, voci, ambienti, testi e musica. Smonta il video con rea-video e genera le parti nuove su Higgsfield. Da usare quando l'utente manda un video e chiede di copiarlo, rifarlo, farne una versione nostra o «fare uno uguale».
---

# Copia di un video

Le regole complete sono in `istruzioni/tipi-video/copia-video/README.md`: leggile prima di tutto. Le più importanti:
- il prodotto si prende **solo** dalle riprese vere del cliente;
- personaggi, ambienti e voci sono **nuovi**;
- niente dal video originale finisce nel video finito: fotogrammi, audio, loghi, testi.

## 1. Controlli
1. Controlli di `PREFERENZE.md`, sezione 2: cartella asset, connettori Google Drive, Higgsfield ed ElevenLabs.
2. Controlla i programmi: `rea-video --help`, `python3 --version` (serve 3.10 o più recente), `ffmpeg -version` e, se l'utente manda un link, `yt-dlp --version`. Se manca qualcosa, di' all'utente cosa manca e chiedi il permesso di installarlo (`PREFERENZE.md`, sezione 2, punto 4). Con il sì installalo tu:
   - Python: `brew install python@3.12`, poi usa `PYTHON_BIN=python3.12`;
   - ffmpeg e yt-dlp: `brew install ffmpeg yt-dlp`;
   - rea-video: controlla che il plugin sia attivo (`.claude/settings.json`) e installa il programma seguendo la skill rea-video, `references/setup.md`.
   Alla fine controlla che `rea-video --help` risponda.
3. Chiedi, se non è detto:
   - il video di riferimento;
   - il prodotto;
   - la serie (o video singolo);
   - cosa cambiare oltre al minimo obbligatorio.

## 2. Smontaggio
1. Copia il video in `<cartella asset>/prodotti/<prodotto>/riferimenti/<nome>/`. Se l'utente manda un link (TikTok, Instagram, YouTube, Facebook), scaricalo con `yt-dlp -o "<cartella>/originale.%(ext)s" "<link>"`. Se il download non riesce (video privato, accesso richiesto), chiedi all'utente di scaricarlo e mandare il file. Meglio il file originale della piattaforma che una registrazione dello schermo: rea-video legge anche i dati della piattaforma.
2. Lancia:
   ```
   rea-video decompose <video> -o <…>/riferimenti/<nome> --lang it
   rea-video summary <…>/riferimenti/<nome>/breakdown.json
   ```
3. Se puoi guardare le immagini, fai il controllo delle inquadrature incerte come dice la skill rea-video (`rea-video review`, poi `apply-review`).
4. Leggi `VIDEO.md`, `video/timeline.md` e `video/rhythm.md`. Non leggere `breakdown.json` intero.
5. Riassumi all'utente:
   - durata e numero di inquadrature;
   - come è fatto (ripresa vera, AI, grafica);
   - hook, ritmo, musica (BPM);
   - cosa lo rende efficace.

## 3. Adattamento
1. Crea l'ad con il flusso di `/nuova-ad`: cartella in `ads/`, brief. Nel brief scrivi il video di riferimento e, in «Regole solo per questo video», cosa si tiene e cosa si cambia.
2. Scrivi la **tabella di adattamento** in `script.md`, una riga per inquadratura:

   | # | Tempo | Inquadratura originale | Nostra versione | Fonte | Voce / testo |
   |---|---|---|---|---|---|

   - Prodotto: cerca nelle riprese del cliente (README del prodotto, elenco delle clip buone) quella più simile, con file e secondi. Se non c'è, segnalalo.
   - Persone: personaggio nuovo (descrizione diversa dall'originale).
   - Ambiente: nuovo.
   - Testi: riscritti, con i dati solo da `dati-prodotto.md` e le regole di brand e prodotto.
3. Mostra la tabella e aspetta l'approvazione.

## 4. Generazione e montaggio
1. `/fotogrammi`:
   - personaggi nuovi e un fotogramma per ogni inquadratura AI, controllati prima delle clip;
   - nel prompt delle clip descrivi il movimento dell'originale (inquadratura, movimento di macchina, durata).
2. Voci nuove (ElevenLabs) e musica nuova con lo stesso BPM.
3. `/monta`, sulla timeline del riferimento: tagli e durate da `video/rhythm.md`; sottotitoli e scritte con i nostri testi e il nostro stile.
4. Controllo finale: confronta il nostro video con l'originale e verifica che non ci sia niente dell'originale. Riferisci all'utente le differenze che restano rispetto al riferimento.

## Informazioni nuove
Se l'utente dà indicazioni nuove, chiedi a quale livello valgono: azienda, brand, prodotto, serie o solo questo video. Scrivile nel file giusto.
