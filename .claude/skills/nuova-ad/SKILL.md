---
name: nuova-ad
description: Avvia una nuova video ad nel progetto video ads New Time. Chiede funnel e tipo di video, crea la cartella dell'ad dal modello, legge le istruzioni giuste e guida brief, script e tabella fino all'approvazione. Da usare quando l'utente chiede una nuova ad, un nuovo video o una variante di un video esistente.
---

# Nuova ad

Segui i passi in ordine. Non saltarne nessuno e non generare immagini o clip in questa skill: quelle si fanno con `/fotogrammi`, dopo l'approvazione della tabella.

## 1. Controlli iniziali
1. Leggi `PREFERENZE.md` e il `.env` (`python3 kit/config.py`) e fai i controlli della sezione 2:
   - cartella asset trovata e collegamenti a posto (`python3 kit/collega_asset.py --verifica`);
   - connettori Google Drive, Higgsfield ed ElevenLabs collegati.
   Se manca qualcosa, avvisa l'utente e chiedi account e destinazione. Scrivi le risposte nel `.env` con `python3 kit/config.py CHIAVE "valore"`.
2. Leggi `memoria.md`.

## 2. Prodotto e tipo di video
1. Se l'utente non l'ha detto, chiedi:
   - **prodotto:** l'elenco è nella tabella di `CLAUDE.md`. Se il prodotto non c'è, proponi `/nuovo-prodotto`. Se l'utente vuole rifare un video che ha visto, usa `/copia-video`;
   - **serie:** se il video fa parte di una serie già esistente (`prodotti/<prodotto>/serie/`) o di una nuova serie (si crea da `prodotti/_modello/serie-modello.md`), oppure se è un video singolo;
   - **tipo di video:** l'elenco è in `istruzioni/tipi-video/README.md` (con avatar, senza avatar, cartone animato, infografica…). Se il tipo è «da definire», avvisa l'utente che è la prima ad di quel tipo: le regole si scrivono man mano che le approva.
2. Leggi, nell'ordine:
   - azienda: `azienda/README.md`, `regole-creative.md`, `conformita.md`;
   - brand: `brand/<brand>/README.md` e `brand.json`;
   - prodotto: `prodotti/<prodotto>/README.md`, `dati-prodotto.md` e l'eventuale `conformita.md`;
   - serie: il file della serie, se c'è;
   - metodo: `istruzioni/metodo/flusso-di-lavoro.md`;
   - il README della cartella del tipo di video e il suo file specifico in `istruzioni/tipi-video/`;
   - per i video con avatar, anche `istruzioni/tipi-video/con-avatar/personaggi.md`.
3. Guarda le ads già fatte per lo stesso prodotto (tabella «Ads fatte» del suo README), per non ripetere hook e stile.

## 3. Cartella dell'ad
1. Nome: `ads/AAAA-MM-<prodotto>-<nome-breve>` (anno e mese di oggi; il prodotto abbreviato come nelle ads esistenti, es. `coppo`, `pavimento`, `bvs`).
2. `cp -R ads/_template ads/<nome>`, poi `python3 kit/collega_asset.py` (crea `lavoro/` e `video/` nella cartella asset).
3. Compila `brief.md` con l'utente, compresi il campo «Serie» e la sezione «Regole solo per questo video»: target, problema, promessa (solo da `dati-prodotto.md`), CTA, durata, budget crediti, data di pubblicazione.

## 4. Script e tabella
1. Scrivi lo script in `script.md`:
   - un'idea sola, hook nei primi 2 secondi, testi asciutti;
   - dati e claim solo da `dati-prodotto.md`, con le loro condizioni;
   - regole e parole vietate di brand e prodotto.
2. Prepara la tabella `# | tempo | voce | scena | fonte | testo a schermo`. Nella colonna **fonte** scrivi per ogni scena da dove arriva: ripresa vera del cliente (file e secondi), repertorio gratuito, oppure **AI**. Il prodotto non è mai AI.
3. Mostra all'utente script e tabella. Aspetta l'approvazione esplicita («ok», «vai»). Se ci sono correzioni, aggiorna e mostra di nuovo.

## 5. Chiusura
1. Annota in `memoria.md`: ad creata, prodotto, tipo, stato (in attesa dei fotogrammi).
2. Di' all'utente che il passo successivo è `/fotogrammi`, e quante scene AI ci sono con la stima dei crediti (fotogrammi circa 2 crediti l'uno; clip Seedance 720p 7 crediti al secondo).

## Informazioni nuove durante il lavoro
Se l'utente dà un'informazione nuova (regola, feedback, dato), chiedi se vale per tutta l'azienda, per il brand, per il prodotto, solo per questa serie o solo per questo video, a meno che non sia ovvio. Poi scrivila nel file del livello giusto (tabella in `CLAUDE.md`).
