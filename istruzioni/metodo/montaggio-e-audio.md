# Montaggio, testi e audio

Regole e strumenti del montaggio in locale. Valgono per tutti i tipi di video.

## Strumenti
- **Requisiti:** ffmpeg (Homebrew) e Python 3 con Pillow e numpy.
  - L'ffmpeg di Homebrew non ha libass né drawtext: i testi si disegnano come immagini con i font di `kit/font/`.
  - Opzione: `-fps_mode vfr` invece di `-vsync`.
- `kit/monta_locale.py <montaggio.json> 9x16|4x5`: montatore. Gestisce:
  - **tagli:** `in`, `dur`, `speed`, `zoom`, `punch`, `grade` (colore), `telefono` (grana da smartphone sulle clip AI);
  - **transizioni xfade:** fade, fadewhite, smoothleft, slideup, circleopen, zoomin, wipeup, fadeblack;
  - **testi** con stili: contorno, maiuscolo, riquadro sulle parole chiave;
  - **cartello finale** con foto o video di sfondo;
  - **livello animato** di sottotitoli e grafiche (`livello`);
  - **effetti:** `fx` (clip su fondo nero o bianco fuse con `screen`/`multiply`) e `sovrapposizioni` (MOV con trasparenza);
  - **audio:** `audio.mix` portato a -14 LUFS; `audio.sostituisci`.
  - Cancella da solo le cartelle temporanee, anche se il render fallisce.
- `kit/livello_testi.py`: sottotitoli animati fotogramma per fotogramma, con la parola detta evidenziata. Il parametro `min_parole` (predefinito 3) scarta le frasi più corte: si mette 1 quando i sottotitoli devono esserci sempre.
- `kit/elementi_grafici.py`: elementi animati:
  - `barra`, cornice REC, etichette con icona, timbro, lampo;
  - `sezione`, `flusso` (schemi tecnici), `cerchio` con `traccia`/`segno`;
  - `boom`, `raggiera`, `wordart`, `fuochi`, `titolo`;
  - `chiusura` (logo, pulsante che pulsa, `cursore`, `slam`, `raggi`).
- `kit/trascrivi.sh`: Whisper con tempi parola per parola (DTW).
- Render: circa 2,5-9 minuti a formato, secondo la durata e il numero di livelli.

## Testi a schermo
- **Font senza grazie** per tutti i testi (eccezione: gli stili «ignorante»/«boomer» chiesti apposta).
- **Testi ed elementi sempre centrati**, mai attaccati al bordo:
  - sottotitoli entro l'80-82% della larghezza;
  - grafiche entro l'84%.
- **Testi dritti**, mai inclinati e senza oscillazioni. I testi informativi (finale, tabelle, spiegazioni) sono centrati e fermi.
- Comparsa morbida, almeno 0,4 s, e tempo di lettura sufficiente. Eccezioni solo se lo chiede l'utente per uno stile (pop-up a scatto).
- Testi mai di una o due parole sole. Quando lo script spiega tanto: meno testo, solo i punti chiave.
- Effetti forti solo sui punti chiave.
- Al massimo due scritte informative per ad, oltre a sottotitoli e cartello. Mai una scritta che ripete la voce.

## Sottotitoli
- In basso, **sempre, di tutto il parlato**. Frasi fino a 6 parole; mai una parola alla volta.
- Frase intera con la parola pronunciata evidenziata.
- Di solito non si mettono sotto le grafiche che dicono già le stesse parole (intervalli `escludi`). Alcuni funnel li vogliono sempre: vedi il loro README.
- **Tempi giusti:** Whisper (`whisper-cli`, modello `ggml-large-v3-turbo.bin`) con `-dtw large.v3.turbo -nfa -ojf`. **Con la flash attention attiva il DTW non funziona.**
  - Si allinea il testo esatto dello script ai tempi di Whisper.
  - I pezzi di parola senza spazio iniziale (« ch» + «iamo») si attaccano alla parola prima.
- Sulle canzoni: prima la voce isolata (Demucs), poi Whisper con DTW (vedi `istruzioni/tipi-video/senza-avatar/canzoni.md`).

## Audio
- **Volume finale -14 LUFS**, picco sotto -1 dBFS. Si misura sul file finale.
- **La voce sempre in primo piano:**
  - musica sotto la voce, con ducking di 6-8 dB;
  - sulle parole critiche (nome del brand, dati) la voce sta circa 10 dB sopra musica ed effetti.
- **Niente saturazione:**
  - il guadagno di ogni battuta è limitato dal picco (per esempio -3 dBFS);
  - compressione leggera e limitatore sulla voce;
  - il mix ha un picco massimo di -1,5 dBFS prima della normalizzazione.
- **Effetti sonori:**
  - i colpi «cinematici» si tagliano a 0,7-1,2 s con sfumatura (le code lunghe coprono le parole);
  - niente whoosh sopra la fine di una frase.
- **Audio continuo:** quando esiste una voce intera, si usa intera, con un guadagno fisso, senza collage di pezzi (danno stacchi).

## Scene e ritmo
- Le riprese senza avatar durano almeno 5 s. Le clip generate restano intere e non si spezzano.
- Si tolgono le clip con sincrono incerto o che finiscono a metà frase.
- Il bianco e nero si usa al massimo sul primo spezzone.
- La chiusura deve essere d'impatto: logo con presenza, CTA leggibile, mai un cartello piatto.

## Lezioni tecniche
- **Trasparenza:** niente `ImageDraw` semitrasparente sulla tela condivisa. Si disegna su un livello a parte con `alpha_composite`, altrimenti restano «buchi».
- **Prima di xfade/concat:** `setsar=1`. Una clip con SAR diverso fa fallire la transizione.
- **Cache degli elementi:** chiave sul contenuto, mai `id()` (nel 4:5 gli elementi sono dizionari nuovi a ogni fotogramma).
- **Sovrapposizioni MOV nel 4:5:** sono ritagliate al centro, quindi il contenuto va tenuto tra y 285 e 1635.
- **Chiusura nel 4:5:** logo, pulsante e riga sotto sono una pila ancorata in basso con distanze fisse in px.
