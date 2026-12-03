# Video con avatar o personaggi

Video in cui compaiono persone generate con l'AI. Ci sono due formati:

| Formato | File | Esempi |
|---|---|---|
| **Presentatore:** una persona fissa (tipo Sergio) parla in camera e accompagna lo spettatore, con riprese vere del prodotto fra un intervento e l'altro | `presentatore.md` | ads coppo con Sergio (`ads/2026-10-coppo-sergio*`) |
| **Storia con personaggi:** micro-film con dialoghi recitati fra più personaggi, il prodotto arriva come soluzione, narratore finale | `storie-con-personaggi.md` | ads BVS (`ads/2026-11-bvs-*`) |

Catalogo dei personaggi già creati (aspetto, file, voce): `personaggi.md`.

## Regole comuni
1. **Persone solo inventate, generate da testo.** Niente foto, volti o voci di persone reali (regola del DPO del cliente). Niente volti presi dai video di riferimento del cliente. Mai persone che somigliano a personaggi famosi.
2. **Il prodotto non si genera mai con l'AI.** Si mostra con le riprese vere del cliente. Se una persona generata deve stare dentro o accanto al prodotto, si parte da un fotogramma vero (`start_image`). Le regole precise sono nel README del funnel.
3. **Una voce fissa per personaggio**, sempre la stessa in tutte le ads (vedi `personaggi.md`).
4. **Personaggi nuovi:** si propongono 2 varianti per ruolo (Nano Banana Pro, circa 2 crediti l'una). L'utente sceglie e si annota la scelta in `personaggi.md`.
5. **Prima delle clip, un fotogramma controllato per ogni scena**, mostrato con la richiesta di ok sul costo (vedi `istruzioni/metodo/flusso-di-lavoro.md`).
6. **Realismo:**
   - stile smartphone (iPhone 24 mm, tutto a fuoco, luce naturale, camera a mano);
   - niente look da spot cinema con bokeh e pose ferme: rende gli avatar «robotici» e «plasticosi»;
   - in montaggio, `"telefono": 6` aggiunge grana e rumore da smartphone.
7. **Pronuncia italiana:** Seedance sbaglia molte parole italiane. Ogni clip si controlla con Whisper e la voce si sistema con uno dei due metodi dei file `presentatore.md` e `storie-con-personaggi.md`. Le clip non si consegnano con l'audio originale non controllato.
8. **Labiale:** lo scarto tra voce e bocca deve stare sotto i 100 ms circa. Le clip col sincrono incerto si tolgono.
