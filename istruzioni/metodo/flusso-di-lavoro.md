# Flusso di lavoro di un'ad

Vale per ogni funnel e ogni tipo di video. Ogni passo aspetta l'approvazione dell'utente prima del successivo.

## 1. Preparazione
1. Controlli di `PREFERENZE.md` (destinazione, connettori, saldo).
2. Scegliere il funnel e leggere `prodotti/<prodotto>/README.md`, `dati-prodotto.md` e l'eventuale `conformita.md`.
3. Scegliere il tipo di video e leggere il suo file in `istruzioni/tipi-video/`.
4. Nuova cartella: `cp -R ads/_template ads/AAAA-MM-<prodotto>-<nome>`, poi `python3 kit/collega_asset.py`, che crea `lavoro/` e `video/` nella cartella asset. Infine compilare `brief.md`.

## 2. Testo
1. Script in `script.md`. Testi asciutti, dritti al punto, senza salti logici o temporali. Ogni dato viene da `dati-prodotto.md`.
2. Tabella *# | tempo | voce | scena | testo a schermo*, mostrata all'utente.
3. **Si genera solo dopo l'approvazione** («ok», «vai», «generalo»).

## 3. Fotogrammi delle scene (obbligatorio prima di Higgsfield)
1. Per ogni scena che andrà generata, si prepara **un fotogramma**:
   - immagine a basso costo (Nano Banana Pro 1k, circa 2 crediti);
   - oppure un fotogramma delle riprese vere del cliente.
   Prima di generarlo si mostra il costo.
2. Si mostrano all'utente tutti i fotogrammi, numerati come le scene della tabella.
3. **Le clip si generano solo per le scene col fotogramma approvato.** Un fotogramma scartato si rifà e si mostra di nuovo.
4. I personaggi si scelgono prima, tra proposte mostrate all'utente (vedi `istruzioni/tipi-video/con-avatar/`).

## 4. Generazione
1. Controllare il saldo e stimare il costo del lotto. Se supera il budget concordato, fermarsi e chiedere.
2. Generare a lotti. Annotare in `prompt.md` modello, parametri, prompt e job id di ogni generazione.
3. Ogni clip va controllata a occhio (persone, prodotto, mani, scritte inventate) e a orecchio (pronuncia, con Whisper).
4. Le clip vanno in `ads/<ad>/lavoro/`, che è un collegamento alla cartella asset (`asset/prodotti/<prodotto>/ads/<ad>/lavoro/`).

## 5. Montaggio
1. Costruttore Python dell'ad (`kit/costruisci_*.py`): scrive `montaggio.json` e il mix audio.
2. Render: `python3 kit/monta_locale.py ads/<ad>/montaggio.json 9x16`, poi `4x5`.
3. Controlli (dettagli in `montaggio-e-audio.md`):
   - volume -14 LUFS, picco sotto -1 dBFS, niente saturazione;
   - sottotitoli sincronizzati;
   - fotogrammi controllati in tutti e due i formati.

## 6. Consegna
1. Checklist di `conformita.md`, generale e del funnel.
2. I video finiti escono in `ads/<ad>/video/`, cioè nella cartella asset. Si consegna nella destinazione indicata dall'utente (se non c'è, si chiede).
3. **Il cliente non vede due versioni dello stesso script:** le versioni intermedie restano nella cartella di lavoro.
4. Aggiornare `memoria.md`: cosa è stato consegnato, durate, crediti usati, punti da sentire a orecchio.

## Formati
- Principale: 9:16 a tutto schermo, 1080×1920.
- Feed Meta: 4:5, 1080×1350, ricavato dallo stesso montaggio. Gli elementi grafici hanno valori dedicati con `in_45` / `y_45` / `cy_45`.
- **Niente bande nere** sopra e sotto.
