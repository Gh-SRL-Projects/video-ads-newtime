# Stile «ignorante» e «boomer»

Ads volutamente esagerate: pop-up, esplosioni, scritte grandi, effetti sonori. Valgono solo quando l'utente le chiede.

## «Ignorante» pop
- Pop-up a scatto con rimbalzo. È un'eccezione alla regola della comparsa lenta, valida solo per questo stile.
- Elementi:
  - `boom` (esplosione da fumetto con scritta, font Bangers);
  - `raggiera`;
  - timbri dritti a fondo pieno;
  - chiusura con `slam` (il logo sbatte) e `raggi`.
- Effetti visivi: `fx` di `monta_locale.py` (clip su fondo nero fuse con `screen`), per esempio esplosioni e anelli di energia Pixabay.
  - Le esplosioni sul prodotto e sul logo durano meno di 1 s: dopo restano come fumo colorato sopra il testo.
  - L'esplosione parte da dietro la scritta, mai sopra il prodotto.
- **Musica sui battiti:**
  - si calcola il battito (es. 90 BPM = 0,6675 s);
  - si spostano i tagli sui battiti (errore sotto i 50 ms);
  - l'impatto principale cade su un battito;
  - prima della ripartenza la musica è filtrata e più bassa.
- I sottotitoli si nascondono solo sulle parole già scritte nei pop-up (intervalli `ESCLUDI` espliciti).
- Nel 4:5 ogni elemento ha valori dedicati (`in_45`, `larghezza_45`, `cy_45`), perché altrimenti esce dall'alto.

## «Boomer» (Windows Movie Maker)
- Richiesta originale: «roba da boomer tipo esplosioni o animazioni del testo antiquate alla windows movie maker».
- WordArt animato (`wordart`), stelline e `fuochi` d'artificio.
- Transizioni xfade da Movie Maker su quasi tutti i tagli.
- Fumetti «KABOOM!», «CRASH!», «BOOM!».
- Chiusura con il logo che sbatte e la raggiera.
- Sottotitoli in Comic Neue Bold. Mai Comic Sans o Impact (font Microsoft).
- **Voci gasate, da pubblicità vera** (feedback dell'utente, 03/12/2026): energia alta, entusiasmo da televendita, sorriso nella voce, mai fredde o neutre. `eleven_v4` con tag come `[excited]`, `[enthusiastic]`, `[shouting]` sulle parole chiave e punti esclamativi nel testo.

## Esempi
- `kit/costruisci_ignorante1.py` → `ads/2026-11-coppo-ignorante-s1/`: coppo, voce del copione 1, musica Mixkit 90 BPM.
- `kit/costruisci_pavimento_canzone.py` → `ads/2026-11-pavimento-canzone-ignorante/`: pavimento, sulla canzone.
- `kit/costruisci_pavimento_rap.py` → `ads/2026-11-pavimento-rap-luce/`: pavimento, stile «boomer».
