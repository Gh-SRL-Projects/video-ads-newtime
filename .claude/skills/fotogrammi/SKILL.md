---
name: fotogrammi
description: Prepara un fotogramma per ogni scena di un'ad e lo fa approvare all'utente prima di spendere crediti Higgsfield per le clip. Poi genera le clip solo delle scene approvate. Da usare dopo che la tabella dell'ad è stata approvata, o quando l'utente chiede di generare immagini, scene o clip.
---

# Fotogrammi e clip

**Regola fissa:** nessuna clip su Higgsfield senza il fotogramma della scena approvato dall'utente. Prima di ogni generazione, anche di un'immagine, si mostra il costo.

## 1. Preparazione
1. Controlla che `script.md` dell'ad abbia la tabella approvata. Se non c'è, fermati e proponi `/nuova-ad`.
2. Controlla che il connettore Higgsfield sia collegato. Se manca, chiedi all'utente l'account e di collegarlo.
3. Leggi le regole di brand, prodotto, serie e video (`brand/<brand>/README.md`, `prodotti/<prodotto>/README.md`, il file della serie, il `brief.md` dell'ad) e del tipo di video (`istruzioni/tipi-video/`), e `istruzioni/metodo/strumenti-ai.md`.
4. Fai l'elenco delle scene con fonte **AI**. Le scene da riprese vere non si generano: per quelle prendi un fotogramma dal file del cliente, al secondo indicato, con ffmpeg.

## 2. Personaggi (solo video con avatar)
1. Se i personaggi esistono già in `istruzioni/tipi-video/con-avatar/personaggi.md`, usa le loro foto di riferimento.
2. Se sono nuovi:
   - proponi 2 varianti per ruolo (Nano Banana Pro 1k, circa 2 crediti l'una), generate solo da testo, mai da foto di persone reali;
   - mostra il costo totale e aspetta l'ok;
   - fai scegliere all'utente e annota la scelta in `personaggi.md`, con la voce ElevenLabs.

## 3. Fotogrammi
1. Controlla il saldo (`balance`) e mostra all'utente:
   - quante immagini;
   - il costo stimato;
   - il saldo.
   Aspetta l'ok.
2. Genera un fotogramma per ogni scena AI, in stile smartphone realistico. Se la scena è dentro un ambiente del prodotto, parti da un fotogramma delle riprese vere (`start_image`).
3. Salva i fotogrammi in `ads/<ad>/lavoro/fotogrammi/` (collegamento alla cartella asset), numerati come le scene. Annota job id e prompt in `prompt.md`.
4. Mostra all'utente **tutti i fotogrammi**, uno per scena, con numero e descrizione della tabella.
5. Per ogni scena l'utente approva o chiede di rifare. Rifai solo quelle scartate, mostrando di nuovo il costo.

## 4. Clip
1. Solo per le scene con il fotogramma approvato. Mostra il costo del lotto, di solito Seedance 2.5 720p a 7 crediti al secondo, e il saldo. Aspetta l'ok.
   - Se il lotto supera il budget del brief, fermati e chiedi.
2. Genera seguendo `strumenti-ai.md` e il file del tipo di video:
   - frasi esatte tra virgolette;
   - `audio_references` con la voce fissa del personaggio;
   - foto di riferimento come `image_references`.
3. Scarica le clip in `lavoro/clip/`. Controllale:
   - a occhio: persone, mani, prodotto, scritte inventate;
   - a orecchio, con Whisper (`kit/trascrivi.sh`): pronuncia delle parole italiane.
4. Riferisci all'utente le clip buone e quelle con problemi (pronuncia, labiale), con la soluzione proposta: doppiaggio o allineamento del labiale. Non rigenerare senza ok.
5. Annota in `prompt.md` e in `memoria.md` cosa hai generato e quanti crediti hai usato.
6. Se sono stati creati personaggi nuovi o asset riusabili, aggiorna la copia del progetto su Drive senza chiedere (`PREFERENZE.md`, sezione 6: `python3 kit/sincronizza_repo.py --esegui`).

Passo successivo: `/monta`.
