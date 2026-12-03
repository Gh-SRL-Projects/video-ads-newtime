# Ads con canzone

L'ad è una canzone di 60 s che dice il prodotto, con le immagini montate sulle parole cantate.

## Regole della canzone
- **Cantata dall'inizio alla fine:** niente intro, stacchi o code strumentali. Serve per una pubblicità.
- **Struttura breve:** una strofa (problema + dati) e un ritornello (nome del prodotto + CTA). La strofa rappata ha molte sillabe; per una strofa melodica bisogna accorciare il testo.
- **Testo approvato dall'utente prima di generare.** Il copy segue gli script del cliente: domanda, problema, nome del prodotto, cosa fa, CTA.
- **Dati solo da `prodotti/<prodotto>/dati-prodotto.md`.** Mai far intendere cose false (per esempio che i passi producano energia).
- **Pronuncia del brand:**
  - nei testi cantati si scrive come si pronuncia, nelle scritte a schermo come si scrive (es. Enersun → «Enersan»);
  - si scartano le versioni in cui il brand si capisce male o somiglia a un altro marchio (es. «Enel Sun»).
- **Nei prompt non si nominano band né artisti:** si descrive il suono (genere, BPM, voce, arrangiamento).

## Generazione
- ElevenLabs Music v2.5 (anche via Higgsfield `elevenlabs_music_v2_5`), 60 s, testo personalizzato, 2 versioni alla volta.
- **Aspettative realistiche:** su 7 versioni nessuna era senza intro (da 0,6 a 9,4 s) e solo 1 pronunciava bene il brand. Si prevedono quindi già:
  - il taglio dell'intro;
  - un leggero rallentamento (`atempo`, fino al 6-7%) per tornare a 60 s.
- Ogni versione si controlla con Whisper:
  - testo completo;
  - brand chiaro;
  - parole critiche (es. il «non» di «non teme la grandine»: se non si sente, il claim si ribalta).

## Tempi delle parole (metodo da usare sempre)
1. Voce isolata con Demucs: `python -m demucs --two-stems vocals -n htdemucs`.
2. Whisper con DTW sulla voce isolata (`-dtw large.v3.turbo -nfa -ojf`; con la flash attention il DTW non funziona).
3. Il DTW cade circa 0,1-0,4 s dopo l'attacco: l'inizio di ogni parola si aggancia al picco di flusso spettrale della voce più vicino.
4. Controllo a occhio sullo spettro della voce, con le parole sovrapposte.
5. Si salva un CSV con le parole esatte del testo (es. `materiali/musica/canzoni-pavimento/parole_*_voce.csv`).

Whisper sul mix, senza DTW, sbaglia anche di 3 s: i tagli montati su quei tempi risultano fuori sincrono.

## Montaggio
- **Una scena per ogni riga cantata.** Se la canzone nomina qualcosa (panni, tetto, clic, consulenza), quella cosa si vede, sincronizzata alla parola.
- **Il prodotto entra solo quando la canzone lo nomina.** Prima si mostrano le cose normali, per esempio un pavimento qualsiasi su «la luce va persa per terra».
- I tagli si agganciano agli indici delle parole del CSV: per cambiare canzone basta cambiare il CSV.
- I dati del prodotto vanno nei pop-up, se la canzone non li canta.
- Si calcolano battito e fase della canzone. Tagli e colpi vanno sul battito: drop, «BOOM» e cursore che clicca su «scopri».
- Nel cantato la fine di ogni parola si porta all'inizio della successiva (massimo 1,6 s), altrimenti i sottotitoli scartano le frasi corte.
- Esempi: `kit/costruisci_pavimento_canzone.py`, `kit/costruisci_pavimento_rap.py`.
