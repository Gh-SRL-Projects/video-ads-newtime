---
name: fotogrammi
description: Prepara e controlla un fotogramma per ogni scena di un'ad, poi chiede l'ok all'utente sul costo delle clip (spesa grossa) mostrando i fotogrammi. Poi genera le clip. Da usare dopo che la tabella dell'ad è stata approvata, o quando l'utente chiede di generare immagini, scene o clip.
---

# Fotogrammi e clip

**Regola fissa:** nessuna clip su Higgsfield senza il fotogramma della scena, controllato per gli errori visivi. L'utente approva solo le spese sopra i 50 crediti (di solito le clip); fotogrammi, prove e voci si fanno da soli e si mostrano a cose fatte con il costo (`PREFERENZE.md`, sezione 5).

## 1. Preparazione
1. Controlla che `script.md` dell'ad abbia la tabella approvata. Se non c'è, fermati e proponi `/nuova-ad`.
2. Controlla che il connettore Higgsfield sia collegato. Se manca, chiedi all'utente l'account e di collegarlo.
3. Leggi le regole di brand, prodotto, serie e video (`brand/<brand>/README.md`, `prodotti/<prodotto>/README.md`, il file della serie, il `brief.md` dell'ad) e del tipo di video (`istruzioni/tipi-video/`), e `istruzioni/metodo/strumenti-ai.md`.
4. Fai l'elenco delle scene con fonte **AI**. Le scene da riprese vere non si generano: per quelle prendi un fotogramma dal file del cliente, al secondo indicato, con ffmpeg.

## 2. Personaggi (solo video con avatar)
1. Se i personaggi esistono già in `istruzioni/tipi-video/con-avatar/personaggi.md`, usa le loro foto di riferimento.
2. Se sono nuovi:
   - proponi 2 varianti per ruolo (Nano Banana Pro 1k, circa 2 crediti l'una), generate solo da testo, mai da foto di persone reali;
   - se il costo supera i 50 crediti, mostralo e aspetta l'ok;
   - scegli tu la variante migliore (l'utente può cambiarla quando vede i fotogrammi) e annota la scelta in `personaggi.md`, con la voce ElevenLabs.

## 3. Fotogrammi
1. Controlla il saldo (`balance`) e stima il costo. Se supera i 50 crediti, mostralo e aspetta l'ok; altrimenti procedi.
2. Genera un fotogramma per ogni scena AI, in stile smartphone realistico. Se la scena è dentro un ambiente del prodotto, parti da un fotogramma delle riprese vere (`start_image`).
3. Salva i fotogrammi in `ads/<ad>/lavoro/fotogrammi/` (collegamento alla cartella asset), numerati come le scene. Annota job id e prompt in `prompt.md`.
4. **Controlla ogni fotogramma per gli errori visivi** (compenetrazioni, anatomia, oggetti impossibili, scritte, coerenza fra le scene, prodotto): elenco completo in `istruzioni/metodo/flusso-di-lavoro.md`, sezione 3, punto 2. Rifai quelli con errori prima di mostrarli; se un difetto resta, segnalalo all'utente. Nessuna clip parte da un fotogramma con errori.
5. Mostra all'utente **tutti i fotogrammi**, uno per scena, con numero e descrizione della tabella, insieme al costo delle clip (passo 4.1).
6. Se l'utente chiede di rifare qualche scena, rifai solo quelle.

## 4. Clip
1. Solo per le scene con il fotogramma approvato e senza errori visivi (ricontrollalo subito prima di lanciare la clip). Mostra all'utente i fotogrammi, il costo del lotto (di solito Seedance 2.5 720p a 7 crediti al secondo) e il saldo. Aspetta l'ok.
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
