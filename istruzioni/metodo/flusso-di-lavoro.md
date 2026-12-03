# Flusso di lavoro di un'ad

Vale per ogni funnel e ogni tipo di video. L'utente approva solo le spese sopra i 50 crediti (di solito le clip); il resto si fa e si mostra a cose fatte (`PREFERENZE.md`, sezione 5).

## 1. Preparazione
1. Controlli di `PREFERENZE.md` (destinazione, connettori, saldo).
2. Scegliere il funnel e leggere `prodotti/<prodotto>/README.md`, `dati-prodotto.md` e l'eventuale `conformita.md`.
3. Scegliere il tipo di video e leggere il suo file in `istruzioni/tipi-video/`.
4. Nuova cartella: `cp -R ads/_template ads/AAAA-MM-<prodotto>-<nome>`, poi `python3 kit/collega_asset.py`, che crea `lavoro/` e `video/` nella cartella asset. Infine compilare `brief.md`.

## 2. Testo
1. Script in `script.md`. Testi asciutti, dritti al punto, senza salti logici o temporali. Ogni dato viene da `dati-prodotto.md`.
2. Tabella *# | tempo | voce | scena | testo a schermo*, mostrata all'utente. Se l'utente non chiede modifiche si va avanti.

## 3. Fotogrammi delle scene (obbligatorio prima di Higgsfield)
1. Per ogni scena che andrà generata, si prepara **un fotogramma**:
   - immagine a basso costo (Nano Banana Pro 1k, circa 2 crediti);
   - oppure un fotogramma delle riprese vere del cliente.
2. **Controllo degli errori visivi, prima di mostrarli** *(regola globale dell'utente, 03/12/2026: vale per tutti i brand, prodotti e tipi di video)*. Ogni fotogramma si guarda ingrandito, a zone, e si scarta o si rifà se ha:
   - persone o oggetti che si compenetrano (mani dentro il divano, corpi fusi, oggetti che attraversano mobili o muri);
   - errori anatomici: dita in più o in meno, arti storti, occhi o denti strani, pelle di plastica;
   - oggetti deformi, galleggianti, tagliati male o fisicamente impossibili; scritte inventate;
   - errori di coerenza con gli altri fotogrammi della stessa ad: stessi volti, capelli, abiti e corporatura; stessa casa, stessi mobili, stessa luce e stessa ora;
   - il prodotto diverso da quello vero.
   Il fotogramma con un errore non si mostra come buono: si rifà, o si segnala all'utente con l'errore indicato. **Nessuna clip parte da un fotogramma con errori visivi**, anche se l'utente non li ha notati.
3. Si mostrano all'utente tutti i fotogrammi controllati, numerati come le scene della tabella, **insieme al costo delle clip e alla richiesta di ok** (spesa sopra i 50 crediti).
4. **Le clip partono solo dopo quell'ok e solo da fotogrammi senza errori.** Se l'utente scarta un fotogramma, si rifà.
5. I personaggi si scelgono prima, tra proposte mostrate all'utente (vedi `istruzioni/tipi-video/con-avatar/`).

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
