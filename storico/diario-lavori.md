# Diario dei lavori (ottobre-novembre 2026)

> Storico completo delle decisioni, prove e correzioni fino al 27/11/2026. Le regole valide oggi sono riassunte in `istruzioni/` e `funnel/`: se qualcosa qui le contraddice, valgono quelle.

## Stato (2026-10-20)
- Progetto creato con struttura, regole, kit di prompt realistici, script di montaggio (`kit/monta_ad.sh`) e sottotitoli (`kit/crea_sottotitoli.py`), modello di ad (`ads/_template/`).
- 2026-10-20: ricevuta la cartella Drive dei materiali del **coppo**, inventariata in `funnel/enersun-coppo/materiali-cliente.md`. Solo video (render esploso, riprese drone, test grandine, 4 ads già pubblicate 4:5, clip AI): niente schede tecniche né foto.
- **Da ricevere dall'utente:** nome e identità del brand (`brand/enersun/brand.json`), logo (`brand/logo/`), schede tecniche reali dei due prodotti (`funnel/<funnel>/prodotti.md`), foto reali dei prodotti (`brand/enersun/foto-prodotto/`), target e budget per la prima ad.

## Dalla chat col cliente (WhatsApp, letta il 2026-10-20)
- Il coppo è ora la priorità: il cliente dice che «il materiale scarseggia» e cita «4 script pronti» nella cartella Drive. Nella cartella però gli script non ci sono, ci sono solo video: da chiedere.
- Feedback ricevuti sulle ads del pavimento, da applicare anche al coppo:
  - immagini reali al posto dei render; scegliere solo installazioni e inquadrature belle e pulite;
  - i callout devono puntare davvero sul prodotto;
  - variare titoli, hook e montaggio (es. prima il prodotto, poi l'avatar) e valutare di togliere i sottotitoli;
  - font leggibili, frasi non troppo veloci, CTA finale con logo più accattivante;
  - niente scatti tra una scena e l'altra; curare l'intonazione della voce, soprattutto sulla CTA;
  - l'avatar ambientato è piaciuto moltissimo.
- **Privacy (DPO del cliente, 15/10):** niente nuovi upload di persone reali (volti o voci dei collaboratori) su Higgsfield. Il 16/10 è rimasto aperto se proseguire con Higgsfield; il cliente doveva rispondere lunedì 20/10.

## Lavori in corso (2026-10-20)
- **Script del coppo:** trovati nel Google Doc «Script coppo» (seconda pagina dell'elenco Drive), copiati in `funnel/enersun-coppo/script-cliente.md`. Sono 4, tutti sul tema centro storico. Si parte dallo Script 1 → `ads/2026-10-coppo-centro-storico-s1/`.
- **Audio WhatsApp:** trascritti in locale con whisper.cpp (`whisper-cli`, modello large-v3-turbo). Non contengono indicazioni sul coppo.
- **Avatar protagonista:** uomo di 35 anni, sintetico e generato solo da testo (nessuna persona reale caricata) da un JSON dell'utente. 4 varianti in `cast/protagonista/v1-v4.png` (928×1152). Higgsfield le riporta come `nano_banana_2` anche se è stato chiesto `nano_banana_pro`. Da scegliere.
- **Test voce:** stessa battuta (hook + CTA dello Script 1), modello eleven_v4, in `ads/2026-10-coppo-centro-storico-s1/voce/`: A Tommy `m89dRj4KHNccJf6fsDYV`, B GianP `SpoXt7BywHwFLisCTpQ3`, C Alfio `3arxYWHh1h73mJX4m0Fi`. Flow ElevenLabs `I6hxUR6yazePWRPE0Y83`. In tutti e tre Whisper sente «Enersan»: va verificata la pronuncia corretta del brand.
- **Voce scelta: Alfio** (`3arxYWHh1h73mJX4m0Fi`, eleven_v4), approvata dall'utente il 2026-10-20. Voice-over completo dello Script 1 in `ads/2026-10-coppo-centro-storico-s1/voce/voce_take1.mp3` (39,7 s) e `voce_take2.mp3` (40,1 s).
- **Ad S1 v1 consegnata (2026-10-20):** `ads/2026-10-coppo-centro-storico-s1/video/coppo-centro-storico-s1_v1_9x16.mp4` e `_4x5.mp4`, 42,5 s, -14,2 LUFS. Avatar v3, voce Alfio take 1. Prevalgono riprese reali e asset già esistenti; generate solo 3 scene col protagonista. Montaggio descritto in `montaggio.json`.
- **Materiale del Drive scaricato** dall'utente ed estratto in `materiali/coppo/` (escluso da git). Logo estratto dal finale della ad «Lancio Coppo» → `brand/logo/logo-colori.png` e `logo-bianco.png`. Il render esploso riporta «vetro temprato 5 mm»: dato da confermare con la scheda tecnica prima di usarlo.
- **Montaggio in locale:** nuovo `kit/monta_locale.py` (ffmpeg di Homebrew + Pillow). Il ffmpeg locale non ha libass né drawtext, quindi i testi si renderizzano come PNG con font Poppins (`kit/font/`, licenza OFL). Una bozza completa si renderizza in circa 2 minuti.
- **Ad S1 v2 (2026-10-20):** `video/coppo-centro-storico-s1_v2_9x16.mp4` e `_4x5.mp4`, 40,4 s, -14,2 LUFS. Il protagonista parla in camera con il labiale in 3 blocchi (vicolo 4-8,5 s, altana 18,9-25,7 s, altana golden hour 33-36 s); stile v2 e cartello finale. Montaggio in `montaggio_v2.json`.
- **Ad S1 v3 (2026-10-20):** `video/coppo-centro-storico-s1_v3_9x16.mp4` e `_4x5.mp4`, 42 s, -14,1 LUFS. Protagonista in stile smartphone (Seedance 2.5) che cammina nel vicolo, parla sull'altana e chiude con una domanda in camera. Nei 3 blocchi parlati si usa l'audio della clip (scelta dell'utente); Seedance 2.5 parla più lento della nostra traccia (+17-48%), quindi non si sovrappone ad Alfio.
- **Skill installate a livello di progetto (richiesta utente 2026-10-20):**
  - `.claude/skills/remotion-motion-graphics` (haidrrrry/claude-remotion-skill @1dcbe5e);
  - `.claude/skills/clipify` (louisedesadeleer/clipify @5f6b75e);
  - plugin `remotion@remotion` (marketplace remotion-dev/claude-code-plugin, scope project, in `.claude/settings.json`).
  Lette prima dell'installazione: solo Markdown e script locali, senza hook né MCP.
- **Ad S1 v4 (2026-10-20):** `video/coppo-centro-storico-s1_v4_9x16.mp4` e `_4x5.mp4`, 42 s, -14,0 LUFS. Clip del protagonista rigenerate dai fotogrammi ritoccati, con finitura «telefono». Nella clip del vicolo il brand ora si sente «Enersun» con la u. In movimento la pelle resta un po' più liscia che nelle foto: è il limite attuale di Seedance.
- **2026-10-22:** su richiesta dell'utente cancellati i video vecchi di S1 (v1-v4 in `video/` e le bozze .mp4 in `lavoro/`, circa 490 MB). Restano i montaggi JSON, le voci e le immagini. Superati dalle ads con Sergio.
- Il lip-sync ElevenLabs è la lavorazione più cara: circa 800 crediti al secondo.

## Avatar che parla (richiesta utente 2026-10-20: «deve essere l'avatar che parla»)
- Riferimento: le ads del pavimento T2-1…T2-5. Il presentatore parla in camera con il labiale in 1-2 blocchi da 3-7 s (dopo l'hook, a metà, prima della CTA), in luoghi reali, a mezza figura con gesti; il resto è voce fuori campo sulle riprese vere. Anche lì la voce dice «Enersan»: pronuncia già accettata dal cliente.
- **Seedance 2.0 con `audio_references` NON sincronizza sulla nostra traccia:** risintetizza la frase con una voce sua e tempi diversi (test del 20/10).
- **Procedura che funziona:**
  1. Seedance 2.0 fast 720p, muto, prompt «talking to camera»;
  2. su ElevenLabs `sync-lipsync-v3` con il pezzo esatto della voce (clip video + audio caricati come asset sul flow `I6hxUR6yazePWRPE0Y83`);
  3. in montaggio l'`in` della clip si allinea all'inizio dell'audio (voce_offset compreso).
  Costo: circa 800 crediti ElevenLabs al secondo (4 s = 3230), tempi 4-6 minuti.
- Stile v2 (richiesta utente «stilizza sottotitoli e montaggio, logo alla fine»):
  - sottotitoli e grafiche in riquadro blu notte con barretta arancione, parole chiave `[così]` in arancione, entrata con salita;
  - push-in lento sulle riprese ferme;
  - cartello finale blu notte con logo, 3 punti chiave e pulsante «Scopri di più».

- **Feedback utente sulla v2 (2026-10-20):** avatar «robotici nei movimenti, aspetto per niente realistico». Causa: look da spot cinema (golden hour, bokeh, pose ferme) e Seedance 2.0.
- **Metodo del vecchio avatar Enersun** (storico Higgsfield, ottobre; 3 esempi in `materiali/avatar-vecchio/`, che mostrano il pavimento, cioè il prodotto sbagliato per il coppo):
  - Seedance **2.5** `omni_reference`, 1080p, `generate_audio: true`;
  - media: start_image + 2 foto identità (`image_references`) + battuta audio (`audio_references`);
  - prompt in stile «Vertical 9:16 smartphone/iPhone video, natural daylight», camera a mano su gimbal che arretra mentre lui cammina, frase esatta tra virgolette, «says the whole line within the first X s… then closes his mouth and smiles», gesti legati a parole precise, «not theatrical»;
  - Seedance 2.5 rispetta parole e tempi dell'audio, Seedance 2.0 no;
  - le loro foto identità (media 8cc42b50, 43aaef41) sono di una persona reale: non vanno riusate (richiesta del DPO).
- Costi Seedance 2.5: 1080p 80 crediti per 5 s; bozza `draft: true` 480p 15 crediti per 5 s, da finalizzare con `draft_job_id`.
- Fotogrammi in stile smartphone (iPhone 24 mm, tutto a fuoco, luce piena) del nostro avatar: 682eb781 (vicolo), d087f272 (altana), 6f3f36cd (primo piano altana).

- **Feedback utente sulla v3 (2026-10-20): l'avatar sembra ancora «plasticoso», serve più dettaglio.** Cosa ho provato su un fotogramma:
  - Soul 2.0 cambia persona: scartato;
  - l'upscale bytedance leviga ancora di più: scartato;
  - Kling O1 dà una buona texture ma distorce;
  - **vince Nano Banana 2.1 a 4K come ritocco**, con un prompt «real unretouched iPhone photo: pores, fine lines, redness, uneven tone, stubble, flyaway, oily shine, sensor noise; do not beautify».
  Nuova foto base: `cast/protagonista/v3_realistico.png` (job bef13ac6). Fotogrammi ritoccati: 4e69af6c (vicolo), 6cd13b6b (altana), dd6cf274 (primo piano). In montaggio la chiave `"telefono": 6` aggiunge grana, nitidezza e rumore di crominanza alle clip AI.


## Sergio, il nuovo avatar (dal 2026-10-21, creato da un collega)
- Ads del collega con Sergio, copioni 1-4: V1-V6. Le ultime: V5 «vlog dal tetto» (copione 1), V6 «le carte del vincolo» (copione 2), V3 «presentatore protagonista» (copione 3).
- **Sergio** ha capelli e barba grigi, camicia bianca, gilet blu imbottito, microfono DJI. Le sue clip su Higgsfield (Seedance 2.5 / minimax_h3, 20-22/10) sono scaricate in `materiali/sergio/clip/` (escluso da git). Ognuna è sincronizzata su una battuta audio (`materiali/sergio/audio/`) ritagliata dalla voce continua del collega. La voce completa non è su Higgsfield: c'è solo dentro le ads finali.
- **Metodo del 22/10, zero crediti (sostituisce il collage di pezzi di voce, che dava stacchi):** richiesta dell'utente: «la cosa più importante è che l'audio si senta bene e sia coerente per tutto il video senza stacchi, e i sottotitoli devono essere ben animati e dinamici».
  1. audio = il finale del collega (`materiali/sergio/finali/V*.mp4`) **intero**, voce e musica, solo con guadagno fisso a -14 LUFS e limitatore; nessun taglio;
  2. il video si ricostruisce sulla stessa timeline. Sergio va solo dove la sua voce è nel finale, con lo scarto misurato:
     - prima scelta: correlazione dell'inviluppo audio clip ↔ voce isolata, `materiali/sergio/sync_audio.json`; è affidabile solo con molte finestre di fila allo stesso scarto;
     - seconda scelta: confronto dei fotogrammi con i finali, `materiali/sergio/match_video.json`;
     - l'audio ha mostrato che in V3 la frase «Da fuori sembra…» viene dalla clip 16b8bb21, non dalla ec0ce74a montata dal collega; in V5 la c6124387 ha un solo scarto (17,71), non i due tagli del collega;
  3. sottotitoli e grafiche sono un livello RGBA animato, generato fotogramma per fotogramma (`kit/livello_testi.py`):
     - frase intera, con la parola pronunciata evidenziata;
     - entrata con salita, pop o scala; righe bilanciate;
     - niente sottotitoli sotto le grafiche e sul cartello.
  Costruttore: `kit/costruisci_sergio2.py` → `ads/2026-10-coppo-sergio-c{1,2,3}/montaggio.json`, con le opzioni `audio.mix`, `livello` e `punch` di `monta_locale.py`. Render: circa 2,5 min per formato. Il vecchio `kit/costruisci_sergio.py` (collage) resta solo come riferimento.
- **Grafiche e grandine (2026-10-22, richiesta utente):**
  - elementi animati in `kit/elementi_grafici.py`: barra di avanzamento, cornice REC (solo A), etichette con icona animata, timbro «ULTRA RESISTENTE», lampo; all'impatto la ripresa trema (`scossa` in `monta_locale.py`);
  - la ripresa giusta dell'impatto è `Test Resistenza/Coppo resistenza grandine/iphone mari stretta/IMG_0374.MOV`, con il chicco che colpisce a circa 9,93 s (è quella usata dal collega), non la DJI 0203;
  - i finali del collega hanno già un suono d'impatto (V5 a 11,85 s, V3 a 16,95 s; V6 nessuno): l'impatto visivo va sul suono, il timbro sulla parola «ultra».
- **Tre stili davvero diversi (2026-10-22, richiesta utente: «non solo colori diversi»):**
  - A, vlog: Poppins in stile TikTok, cornice REC, adesivi, pennarello, zoom a scatto, colori caldi;
  - B, documentario: Barlow Condensed centrato in riquadro scuro, sottopancia centrati, barrato rosso, fascia «ultima ora»; bianco e nero solo sul primo spezzone (hook), il resto a colori;
  - C, spot TV: Anton enorme a metà schermo, cartelli a tutto schermo, badge con anello, onda d'urto, barra a segmenti, colori saturi.
  Font scaricati da Google Fonts in `kit/font/` (OFL; Permanent Marker con licenza Apache). Gradazione colore per ad o per taglio con `grade` in `monta_locale.py`.
- `kit/monta_locale.py` ora gestisce anche:
  - transizioni xfade (fade, fadewhite, smoothleft, slideup, circleopen, zoomin, wipeup, fadeblack), con basi temporali uniformate e tpad;
  - testi con contorno, maiuscolo e riquadro sulle parole chiave;
  - cartello finale con foto di sfondo e colore del testo;
  - musica in loop.

## Decisioni
- Stile: **realistico**, come uno spot girato dal vero. Niente filtri pellicola o look cartone.
- Formato principale 9:16 a tutto schermo (1080×1920), con versione 4:5 (1080×1350) ricavata per il feed Meta.
- Prodotti mostrati sempre a partire da **foto reali** del brand usate come riferimento, per non rappresentare un prodotto diverso da quello venduto.

## Note tecniche (ereditate dalla pipeline già collaudata)
- **Higgsfield:**
  - usare i crediti del piano (`use_unlim: false`), controllare il saldo con `balance` prima di ogni lotto;
  - rifiutare i preset proposti passando `declined_preset_id`: IN THE DARK `24bae836-2c4a-48e0-89b6-49fcc0b21612`, DROWN IN MUSIC `f1821f84-945b-4cd1-9085-1f479db0028e`;
  - se un lotto va in timeout, controllare con `show_generations` (only_completed false) prima di reinviare;
  - errori ricorrenti risolti riprovando: «Sandbox lifecycle busy», ECONNRESET.
- **Montaggio nella macchina remota Higgsfield** (`sandbox_exec`):
  - in locale ffmpeg non è installato;
  - i comandi in primo piano scadono a 120 s: montaggi e upload grandi vanno in background, poi si controlla il log;
  - upload: `media_upload` → curl PUT dalla sandbox → `media_confirm`; download locale con curl dall'URL cloudfront.
- **Immagini:** Nano Banana Pro su Higgsfield, 2 crediti a immagine a 1k.
- **ElevenLabs:** i link audio scadono dopo circa 2 ore, quindi si scaricano subito. La voce del brand è ancora da scegliere.

## Preferenze dell'utente
- Comunicazione in italiano.
- Avvisare prima di sovrascrivere informazioni contraddette.
- Spendere il meno possibile.
- Richieste del cliente sui testi (2026-10-20): font senza grazie, comparsa più lenta, niente sottotitoli una parola alla volta, elementi grafici chiave centrati senza coprire il prodotto, chiusura d'impatto, niente sottotitoli dove il testo è già in un elemento grafico. Quelle che non contraddicono le regole sono già in `istruzioni/generali/regole-creative.md` (n. 7, 17, 18, 19); le altre aspettano conferma.
- Testi asciutti, si arriva dritti al punto. Niente salti logici o temporali. Testo a schermo breve e mai ridondante con voce e sottotitoli.

## Dal riepilogo della chat precedente del team (incollato dall'utente il 2026-10-23)
Informazioni che non contraddicono questo file:
- **Sergio:** nome solo interno, non deve mai dirlo nei video. Voce scelta il 20/10: la take «voce1_Stefano_emiliano» (voce ElevenLabs «Stefano»), da uomo normale con microfono DJI, non da doppiatore.
- **Regole di default coppo (22/10):**
  - mai scene finali con Sergio in primo piano frontale con lo sfondo «da avatar AI»: anche nel finale va tenuto più lontano o con angolature particolari;
  - dove si vede il coppo fotovoltaico sul tetto, il prodotto deve essere pulito e come nuovo.
- **Note dal meet col cliente del 14/10 (16/10):**
  - testi più lunghi a schermo, mai di una o due parole;
  - video più «tamarri», ma effetti solo sui punti chiave e non sempre appariscenti;
  - testi informativi (finale, tabelle, spiegazioni) centrati, **non inclinati**, senza movimenti strani;
  - quando lo script spiega tanto, meno testo: solo i punti chiave.
- **Feedback del 21/10 sui coppo:**
  - stile V2 (blocchi Anton) ma più piccolo, senza coprire lo schermo;
  - in basso sempre i sottotitoli di tutto il parlato; solo nei popup o sulle parole chiave pochi testi senza sottotitoli;
  - interfaccia HUD dello stile V3.
- **Riferimento di qualità:** il V3 Sergio 9:16. Stili e hook molto diversi tra un video e l'altro.
- **Varietà:** riferimento le ads del pavimento T2 v2 («varianti»).
- **Pavimento:** clip solo con pavimento pulito, asciutto e senza foglie; per la grandine, i fotogrammi in cui cade davvero.
- **Font: confermato senza grazie** (utente, 2026-10-23). Il «testi serif» del riepilogo è un errore di traduzione di «senza grazie»; la regola 17 resta com'è.
- **Voce di Sergio:** voce di libreria ElevenLabs **«Stefano - Accento Emiliano»** `phmCOLF8U7RfPITZbJUs` (60 anni, Bologna), che corrisponde alla take «voce1_Stefano_emiliano». È una voce pubblica: si aggiunge alla propria libreria ElevenLabs con questo ID. Immagini di riferimento di Sergio in `cast/sergio/`.
- **Correzioni del 2026-10-23 sulle ads Sergio A/B/C:**
  - testi dritti, senza oscillazioni;
  - sottotitoli di tutto il parlato sempre in basso (y circa 0,71), frasi fino a 6 parole;
  - nel finale Sergio è in campo largo sotto i portici (clip 1022_84441695), mai in primo piano frontale.

## Ads coppo script 1-2-3 con Sergio più presente (2026-10-23)
- Voce: Stefano. Si usa l'audio continuo dei finali V5, V6 e V3, intero; non si rigenera il voiceover.
- Clip nuove in `materiali/sergio/nuovi/`:
  - 9 fotogrammi di partenza nano_banana_2 a 1,5 crediti l'uno, più 2 rifatti; riferimenti Sergio `750c96c7`, `6aaa6b74`, `ea5a5a9f` (Sergio col coppo) e coppi puliti `1784bbba`;
  - 9 clip parlate Seedance 2.5 720p (7 crediti al secondo): N1-N4 per lo script 1 (terrazza col coppo, vicolo, cestello col casco ×2), N5-N8 per lo script 2 (portici, piazza, altana, cestello), N9 per lo script 3 (via, carrellata laterale);
  - 2 clip del flusso di energia, E1 (coppi → casa, luci che si accendono) ed E2 (tetto al tramonto).
- Le battute audio sono ritagliate da `vocals.wav` nei silenzi (`nuovi/audio/`).
- **Seedance 2.5 ripronuncia la battuta più lenta (1,02-1,32x):** `kit/allinea_labiale.py` ricampiona il video con una sola velocità per clip (minimi quadrati sui tempi delle parole di Whisper) → file `N*w.mp4`; errore residuo medio 30-110 ms. Audio intatto.
- Montaggi: `kit/costruisci_sergio3.py` → `ads/2026-10-coppo-sergio2-c{1,2,3}/`.
- Higgsfield: Seedance a volte rifiuta l'invio e propone il preset «IN THE DARK»; si risolve con `declined_preset_id`.

## Preferenze dell'utente
- **Niente bande nere** sopra e sotto. **Testi ed elementi sempre centrati**, mai attaccati al bordo: sottotitoli entro l'80-82% della larghezza, grafiche entro l'84% (utente, 2026-10-23).
- **Mai video in bianco e nero** (2026-10-23: «assolutamente no! al massimo il primo spezzone»). Il bianco e nero si usa al massimo sul primo spezzone.

## Ad «Dentro il coppo» (script 3, stile futuristico, 2026-10-26)
- Asset del brand nel Drive cliente, cartella Render (`1N4ETNBiu6jNSO_PFlFV-Xx5n1e5k_K_n`):
  - esploso animato DEF e versione per la landing page;
  - cartella IMG con l'esploso e i singoli strati, i più grandi da 80 MB, non scaricabili col collegamento Drive (limite 10 MB).
- La composizione del coppo è registrata in `funnel/<funnel>/prodotti.md`, con il render come fonte.
- **L'utente non vuole il render incollato sul video:** va usato come riferimento per **generare scene nuove** (Seedance 2.5):
  - R1: il coppo si solleva dal tetto e si apre;
  - R2: strati sospesi sopra il centro storico, il sole accende la cella, l'energia scende in casa;
  - R3: il coppo si ricompone e si posa tra gli altri.
- **Chiamata finale:** niente Sergio fermo. Clip N10: Sergio cammina sotto i portici e indica in basso, labiale allineato.
- **Sottotitoli:** moderni ma semplici (Space Grotesk, ombra, parola detta in azzurro, niente riquadro). Etichette in Orbitron, che non ha il carattere «·» (usare «-»).
- Costruttore: `kit/costruisci_sergio4.py` → `ads/2026-10-coppo-sergio-futuro/`.

## Rimontaggio del 2026-10-26 (indicazioni utente sulle ads di venerdì: niente scene brevi, chiusura migliore, labiale migliore)
- **Scene:** le riprese senza Sergio durano almeno 5 s; le clip di Sergio restano intere (3,3-6,5 s, durata fissata dalla generazione), mai spezzate. Via le clip col sincrono incerto o che finiscono a metà frase.
- **Labiale delle clip generate:** Seedance e MiniMax ripronunciano la battuta con un ritmo irregolare (pause, rallentamenti). Allinearle a una voce diversa lascia scarti di 200-350 ms anche con DTW. Misura affidabile: audio della clip deformato campione per campione (`allinea_labiale.py --verifica`). La misura dalla bocca con MediaPipe (`kit/misura_labiale.py`) qui NON è affidabile.
- **Soluzione per la frase finale:** usare la voce della clip stessa (labiale perfetto), con la musica dalla traccia senza voce dello stesso finale (`audio.sostituisci` in `monta_locale.py`, opzione `sostituisci` di `costruisci`). La voce MiniMax ha il timbro di Stefano (misurato). Vale solo se la clip dice esattamente il testo dello script: N11 = chiamata finale dello script 3.
- **Chiusure:**
  - script 3 e video futuristico: N11 (Sergio cammina sotto i portici) con la sua voce ed elemento `chiusura` (logo, pulsante che pulsa) da «Clicca»;
  - script 1 e 2: cartello con sfondo video N11 sfocato (`cartello.video`), così il labiale non si legge.
- N11 è fatta con MiniMax H3: 10 crediti per 5 s a 2K; non accetta start_image insieme ai riferimenti.

## Ad tecnica sullo script 2 (2026-10-26)
- Richiesta: «uno degli script, magari il 2, fallo più tecnico, con più render 3d e degli schemi sul funzionamento».
- `kit/costruisci_sergio5.py` → `ads/2026-10-coppo-sergio-tecnico/` (V6, voce Stefano, stile documentario B). Riusa R1/R2/R3, N7w, N8w e le clip di Sergio.
- 26,6-42,3 s: tre scene 3D di fila. R1 il coppo si apre negli strati, R2 il sole accende la cella, R3 si ricompone tra i coppi (velocità 0,89).
- Nuovi elementi in `elementi_grafici.py`, stile tavola tecnica:
  - `sezione`: coppi e un pannello che sporge, con etichette a tempo;
  - `flusso`: SOLE → CELLA → CASA, con impulsi lungo le frecce.
  - Nuova icona `cella`.
  - Il campo `testo` di questi elementi serve solo a togliere i sottotitoli mentre le parole sono già nello schema.
- Cartello: «Vetro temprato 5 mm», «Cella fotovoltaica nel coppo», «Aspetto dei coppi tradizionali» (fonte: prodotti.md / render del brand).

## Labiale «video + voce» su tutte le ads (2026-10-26, richiesta «sistemare il lip sync un po' ovunque»)
- Nuovo passo `kit/labiale_audio.py ads/<nome>/montaggio.json`. Va lanciato **dopo** `costruisci_*.py` e **prima** di `monta_locale.py`.
- Per ogni taglio con Sergio:
  1. velocità e scarto globali, poi correlazione a finestre di 0,8 s tra lo spettro della voce nella clip originale (anche N* al posto di N*w) e la voce isolata del finale;
  2. il video segue la retta media (`in` + `speed`);
  3. la voce del finale segue lo scarto residuo con WSOLA (tono invariato, velocità 0,8-1,25x). Lo scarto torna a zero nei 0,6 s di ripresa vicina senza Sergio.
- La musica resta quella del finale (no_vocals di Demucs nei tratti corretti). Il risultato è `ads/<nome>/mix_labiale.wav`, con i sottotitoli riallineati.
- Scarti corretti: fino a 250 ms. Scarto residuo dopo la correzione: in genere <10 ms. Eccezione: V3 25,6-29,55 (clip d3523be8), con media 54 ms e massimo 284 ms per il limite di velocità.
- Le clip del collega con la voce identica al finale (c6124387, 1be7c503, 38f98c2c, 16b8bb21, e1acdfb7) risultano già a 0 ms. Gli hook (c0ef3b0e, d9036541, d1c40950) e d3523be8/678016ea erano invece take diverse.
- **Fotogrammi di Whisper sulle clip:** i tempi delle parole non sono affidabili per il labiale. Meglio la correlazione degli spettri.
- **Whisper:** il modello q5 in ~/.cache/whisper risultava troncato (194 MB, crash); ora si usa `ggml-large-v3-turbo.bin`.
- **Pausa nella chiamata finale N11:** 0,9 s di silenzio dopo «Scopri di più». Nella nuova clip `N11c.mp4` la pausa scende a ~0,3 s (video 3x in quel tratto, silenzio tagliato). Ads script 3 (c3 e futuristico) ora durano 44,07 s.
- **Chiusura nel 4:5:** pulsante e riga sotto erano sovrapposti (y_formato le schiacciava entrambe a 0,86). Ora logo, pulsante e riga sono una pila ancorata in basso con distanze fisse in px.

## Ad senza Sergio, script 4 «Emilia-Romagna» (2026-10-27)
- Richiesta: variante senza Sergio, solo b-roll e render 3D, anche su sfondo neutro per effetto tech, su uno script non ancora nel Drive → **script 4**.
- Audio: finale **V4** del collega (21/10, copione 4). È la voce Stefano (profilo spettrale come V3/V5/V6). Parole: `materiali/sergio/parole/voc_V4.csv` (Whisper sul mix; Demucs non è più installato).
- `kit/costruisci_broll4.py` → `ads/2026-10-coppo-broll-script4/`, 43,62 s.
- Scene nuove su fondo grafite (Seedance 2.5, 720p) in `materiali/sergio/nuovi/clip/`:
  - T1: coppo con lama di luce; T1r è T1 al contrario, per la chiusura;
  - T2: strati esplosi;
  - T3: il sole accende la cella e l'energia corre lungo il cavo. Il coppo diventa semitrasparente: effetto «visto da dentro».
  - Fotogrammi di partenza T1-T3.png (nano_banana_2).
- «L'unica soluzione…» (testo del cliente) resta solo nella voce e nei sottotitoli, non nelle grafiche: superlativo da far confermare al cliente.

## Canzoni metal demenziali sul pavimento fotovoltaico (2026-11-16)
- Richiesta: canzone metal demenziale sui pavimenti calpestabili, 1 minuto. Stili: nu metal alla Linkin Park e heavy demenziale alla Atroci. I nomi delle band non vanno nei prompt (ElevenLabs/Suno li bloccano): si descrive il suono.
- Testi senza nome del brand e senza dati: la scheda pavimenti in `funnel/<funnel>/prodotti.md` è vuota. Si dice solo che è calpestabile e fa energia dal sole. Mai far intendere che i passi producano energia.
- Generate su ElevenLabs Music v2.5 (connettore «ElevenLabs (2)», il primo connettore non fa musica). Flow «Canzoni metal - pavimento fotovoltaico» (x2SmvSRPK8NAZsmJRzPw), 60 s, testo custom, 2 varianti per canzone.
- File in `materiali/musica/canzoni-pavimento/`. Controllo del testo con Whisper: nu metal **B** e heavy **A** sono complete; nu metal A salta l'intro e metà del primo ritornello; heavy B storpia alcune parole e perde il «MAI!».
- **Ad cantata «Calpesta il sole» (testo approvato dall'utente, 16/11):** copy sul modello degli script del cliente (domanda → problema → Pavimento Fotovoltaico Enersun → cosa fa → CTA «Scopri di più» + consulenza gratuita). Metal leggero/hard rock melodico 120 BPM, voce in primo piano. Niente bollette/risparmio: per il pavimento non c'è fonte. Da confermare col cliente: nome «Pavimento Fotovoltaico Enersun», uso «terrazzo», CTA «consulenza gratuita».
  - 2 versioni. File `ad-cantata_calpesta-il-sole_A/B.mp3`. Whisper: entrambe complete. A: «Enersun» poco chiaro («e nel sun»). B: «Enersun» chiaro ma «Clicca scopri di più» senza «su».
- **Pronuncia del brand: «Enersun» si legge «Enersan»** (utente, 16/11). Nei testi cantati e nelle voci generate si scrive «Enersan» per farlo pronunciare bene; nelle scritte a schermo resta «Enersun». Le versioni A/B della canzone (cantavano «Enersun») sono state rigenerate con «Enersan».
  - Esito con «Enersan»: file `ad-cantata_enersan_C/D.mp3`. **D consigliata**: Whisper sente «Enersan» esatto, testo completo fino a 57 s. C: «Enersan» poco chiaro («e il senso»), finisce di cantare a 42 s e poi 12 s di sola musica.
- **Versione indie pop italiano (utente, 17/11):** cantato per tutta la canzone, parti strumentali al minimo. Nuovo nodo «Ad cantata - Calpesta il sole (indie pop)» (N02VrAHkUxo8lAXqPJ7G) nello stesso flow. Stesso testo approvato; cambiano solo le etichette delle sezioni (intro cantata, non parlata) e il «Calpesta il sole!» finale ha l'eco dei cori, come nel ritornello. Prompt: indie pop italiano 108 BPM, arrangiamento leggero e basso nel mix, voce maschile ironica e colloquiale, niente intro/stacchi/assoli/coda strumentali. 2 versioni.
  - File `ad-cantata_indiepop_E/F.mp3`. Entrambe cantano da 0 s. **F consigliata**: testo completo con «Clicca su» ed «è adatto», «Enersan» chiaro più l'eco; canta fino a 55 s, poi circa 5 s di coda strumentale da tagliare al montaggio. Whisper sente male due volte «ogni» («a miei fini a settimana», «a migiorno»): va verificato a orecchio. E: canta fino a 58 s ma salta «Clicca su» e la «è» di «se è adatto», e la strofa è molto veloce.
- **Indie pop più movimentata e meno rappata (utente, 17/11):** nuovo nodo «Ad cantata - Calpesta il sole (indie pop movimentata)» (KbjJZhabSb4ao42HHLIG). Stesso testo, 128 BPM, prompt «tutto cantato, niente rap». 2 versioni. File `ad-cantata_indiepop-mossa_G/H.mp3`.
  - **H scartata:** il brand si sente «Enel Sun» (rischio di confusione con Enel).
  - **G migliore:** «Enersan» chiaro, testo completo con «Clicca su». Canta fino a 49 s, poi circa 6 s di musica e il finale quasi muto da 55 s. Whisper sente «Calpesta **al** sole» e due parole storpiate nella strofa («tu meno anche la bevi»): da verificare a orecchio.
  - **Perché suona rappato:** la strofa ha troppe sillabe. Intro e strofa (circa 67 sillabe) vanno a 6,2 sillabe al secondo in F, 5,2 in G; il ritornello di G va a 3,3, che è un ritmo cantato. Per una strofa davvero melodica bisogna accorciare il testo (serve l'approvazione dell'utente) oppure dare più tempo alla strofa.

## Ad «ignorante» senza avatar, script 1 (2026-11-17)
- Richiesta: ad senza avatar con gli asset già pronti, stile «ignorante» con pop-up, esplosioni e scritte, asset presi da librerie gratuite online. Cartella `ads/2026-11-coppo-ignorante-s1/` (brief e scaletta in `script.md`).
- **17/11: l'utente ha dato il via («generamene una»)**, quindi scaletta approvata, compresa l'eccezione alla regola 19 (pop-up a scatto con rimbalzo) **solo per questa ad**.
- Costruttore `kit/costruisci_ignorante1.py`: scrive `montaggio.json` e il mix audio `lavoro/mix.wav` (voce V5 + musica + effetti). Render con `kit/monta_locale.py montaggio.json 9x16|4x5`.
- Musica a 90 BPM (battito 0,6675 s). Il brano parte da 28,27 s, così la ripartenza della batteria (32,01 s nel brano) cade su «Adesso» (3,74 s). Prima di quel punto la musica è filtrata e più bassa. Tagli spostati sui battiti: 3,74 · 8,41 · 14,41 · 18,41 · 24,41 · 32,42 · 35,09 (errore sotto i 50 ms). L'impatto della grandine è a 12,41 s, sul battito (la parola «ultra» arriva a 12,67). Ducking della musica di 6 dB sotto la voce, solo 2 dB nei 0,7 s dopo la ripartenza.
- Novità nel kit:
  - `elementi_grafici.py`: `boom` (esplosione da fumetto con scritta, font Bangers OFL in `kit/font/`), `raggiera`, timbro dritto a fondo pieno (`fondo`, `colore_testo`, `font`, `size`), chiusura con `slam` (il logo sbatte) e `raggi`. Sticker, timbro e slam accettano `font` e `size`.
  - `monta_locale.py`: `fx` = clip su fondo nero o bianco fuse sul montaggio in RGB (`screen`/`multiply`), a tutto schermo, `stira` o in posizione (`larghezza`, `cx`, `cy`, `cy_45`).
- Sottotitoli nascosti solo sulle parole già scritte nei pop-up (intervalli espliciti `ESCLUDI`), così per esempio «ti bloccano il fotovoltaico?» resta sotto il timbro «VINCOLI?».
- **Lezioni dal primo render (17/11):**
  - Le code di 4 s dei colpi «cinematici» (micheal-bay-hit, cinematic-impact) coprivano «Enersan» (Whisper sentiva «Enersa»): i colpi vanno tagliati a 0,7-1,2 s con sfumatura (opzione `taglia`). Nessun whoosh sopra la fine di una frase.
  - Ducking portato a 8 dB (musica -19 LUFS nelle pause): la voce resta circa 10 dB sopra musica ed effetti sulle parole critiche. Mix finale -14,1 LUFS.
  - L'esplosione Pixabay della ripartenza copriva il coppo: ora parte da dietro il «BOOM!», sopra il prodotto. Le esplosioni su grandine e logo durano meno di 1 s, perché poi restano come fumo colorato sopra il testo.
  - Nel 4:5 «BOOM!» e titolo uscivano dall'alto: ogni elemento accetta `in_45` (valori dedicati al 4:5) e le fx `larghezza_45`/`cy_45`.
- **Consegnati il 17/11:** `ads/2026-11-coppo-ignorante-s1/video/2026-11-coppo-ignorante-s1_9x16.mp4` e `_4x5.mp4`, 40,3 s, -14,0 LUFS, picco -1,5 dBFS. Da sentire a orecchio: «coppo in cotto» (Whisper sul mix sente «cocco») e «bolletta» (sente «bollette»). Sulla voce da sola Whisper li sente giusti, e il margine voce/sfondo lì è di circa 10 dB. Non ancora caricati su Drive. Non va consegnata insieme alla versione con Sergio dello stesso script.
- Voce: V5 (Stefano, script 1), solo la traccia della voce separata con Demucs. Musica Mixkit «Basketball Training» (#349, Mixkit Stock Music Free License). Effetti sonori CC0 della skill sound-effects.
- **Librerie gratuite verificate il 17/11:**
  - Pixabay: le clip si scaricano direttamente da `cdn.pixabay.com/video/...`. La Pixabay Content License permette uso commerciale e modifiche senza attribuzione. Vieta di rivendere il file così com'è e di usarlo per la propaganda politica.
  - Mixkit: le esplosioni **video** gratuite sono in «Restricted License» (solo uso personale), quindi non si usano. La musica Mixkit invece va bene per le ads online.
- Niente fuoco realistico sopra il prodotto (richiama il rischio incendio): sul coppo solo flash, onde d'urto e fumetti. Sulla frase della bolletta solo sottotitoli.
- Scene da 2,7 a 7,6 s (indicazione del 26/10: niente scene brevi).

## Ad «ignorante» con la canzone, pavimento (2026-11-17)
- **Correzione dell'utente:** l'ad «ignorante» doveva avere **la canzone al posto della voce** (non lo script 1 del coppo con la voce di Stefano). Quindi è un'ad del **pavimento**, con il materiale del cliente e **senza persone** (utente). L'ad coppo `2026-11-coppo-ignorante-s1` resta com'è, ma non era quello che l'utente voleva.
- Poi l'utente ha chiesto una **nuova canzone con le info del prodotto**. Bozza: `materiali/musica/canzoni-pavimento/testo_calpesta-il-sole_v2.md`, stile indie pop movimentato come G, strofe più corte. **Aspetta l'approvazione del testo.**
- Dati del pavimento presi dagli script del cliente (2ª e 3ª tranche) e scritti in `funnel/<funnel>/prodotti.md`: vetro temprato 1 cm, grandine fino a 10 cm, calpestabile e carrabile, giardini/terrazzi/cortili, posa come un pavimento da esterno senza toccare il tetto, su misura, colore personalizzabile.
- **Da confermare con l'utente (contraddizione):** il 16/11 si era deciso «niente bollette/risparmio per il pavimento: non c'è fonte». Gli script del cliente però dicono «ridurre il peso delle bollette» e «detrai il 50% fino a fine anno». Per ora restano fuori dalla canzone. Il 50% richiede comunque norma e data di validità verificate (CONFORMITA).
- **Materiale del pavimento:** Drive del cliente «Materiale Enersun Pavimento». Sottocartelle: Terrazzo (Carpani, Ballardini, Corazza, Melandri, Gallesi, Golden_Hour_Terrace_Reflection, FAENZA OSMO), Giardino (Luccarini, FORLÌ OSMO, clip AI), Vialetto (Parrilla, ZOLA PREDOSA drone), Installazioni (timelapse e posa: probabilmente con persone), Calpestabilità / macchina, Grandine (dettagli grandine, Grandine DJI; «Severe hail storm Colorado» è materiale di terzi: non usarlo), Test resistenza (rottura vaso, resistenza DJI), Render (piastrella esplosa), VIDEO ENS PAV (ads già fatte), Video Reference (ads di riferimento), Matteo Gentili x Avatar (persona: non usare). File da 5 a 550 MB.
- **Canzone v2 generata (17/11):** nodo «Ad cantata - Calpesta il sole v2 (dati prodotto)» (UUUhEoVJRLUEWZHdDqlD). File `ad-cantata_v2-prodotto_I/J.mp3` (60 s).
  - **I:** canta tutto, compresa la seconda strofa (vetro, grandine, auto), ma di corsa (4 righe in 8 s). Senza suggerimenti Whisper sente il brand come «e nel sun» / «enerzano» (rischio «Enel Sun», come H) e «piastrelle» come «castrelle». Il «non» di «non teme la grandine» è incerto: se non si sente, il claim si ribalta.
  - **J:** «Enersan» chiaro, struttura pulita (strofa 0-14 s, ritornello 19-38 s, ponte 38-45 s, finale con CTA 45-57 s), ma **salta la seconda strofa** (niente vetro, grandine, auto).
- **17/11, scelte dell'utente:** canzone **J** con i dati del prodotto (vetro 1 cm, grandine fino a 10 cm, auto) nei pop-up. Le 27 clip senza persone (circa 2,2 GB) sono in `materiali/pavimento/`. Prefissi: TER terrazzi, GIA giardini, VIA vialetti, GRA grandine, RES resistenza, CAL calpestabilità/macchina, REN render.
- Canzone J: 127,7 BPM (battito 0,4695 s, cassa su ogni battito da 0,01 s). Strofa 0-14,4 · pre 14,4-19,5 · «Calpesta il sole!» 19,46 · «Enersan» 27,35 · «Le piastrelle prendono la luce» 28,4-32,7 · «Calpesta il sole» 35,9 · ponte 38,1-45,3 · «Calpesta il sole» 45,3 · «Vuoi sapere se è adatto a te?» 47,2 · «Clicca su Scopri di più» 50,4 · «consulenza gratuita» 51,8-54,6 · «Calpesta il sole» 54,6-56,8 · fine 60.
- **Ad pavimento sulla canzone consegnata (17/11):** `ads/2026-11-pavimento-canzone-ignorante/video/2026-11-pavimento-canzone-ignorante_9x16.mp4` e `_4x5.mp4`, 60 s, -14,1 LUFS, picco -2,0 dBFS. Costruttore `kit/costruisci_pavimento_canzone.py` (tabella in `script.md`, approvata dall'utente con «generalo»). Audio: canzone J + effetti CC0 bassi. Riprese del cliente senza persone; cucciolo (CAL_3) e auto (CAL_2) sono clip AI del cliente. Titolo su 3 righe; nel 4:5 timbri abbassati con `in_45`. Non ancora caricata su Drive.

## Ad pavimento sulla canzone, v2 (2026-11-18)
- **Nota dell'utente sulla v1:** «quello che viene detto nella canzone non corrisponde a quello che si vede». L'importante: **i prodotti devono essere quelli degli assets del cliente**. Mai pannelli o pavimenti fotovoltaici presi da repertorio.
- **Lezioni:**
  - Una scena per ogni riga cantata.
  - Nella prima strofa («la luce va persa per terra») **non** si mostra il prodotto, ma pavimenti normali. Il prodotto entra solo su «E se quel pavimento…».
  - Se la canzone nomina qualcosa (panni, tetto, clic, consulenza), quella cosa si vede, sincronizzata alla parola.
  - Niente riprese che la canzone non nomina: la grandine resta solo come pop-up.
- **Tabella approvata dall'utente con «OK»:** è in `ads/2026-11-pavimento-canzone-ignorante/script.md`. La v1 è archiviata in `video/v1/`, con il suo costruttore.
- **Repertorio:** 6 clip Freepik scaricate da Magnific in `materiali/stock-pavimento/`, autori e licenze in `CREDITI.md`.
  - Contenuto: terrazzo, giardino, cortile, vialetto, panni, sole su piastrelle.
  - Controllate: niente persone, pannelli o loghi.
- **Passi** (terzo «Calpesta il sole»): `materiali/sfx-extra/snd.foley.footstep_concrete.mp3`, CC0 (pacchetto motion-pack di ANVE). Nella libreria SFX non c'erano passi.
- **Kit motion del generatore:** scena `ads/…/motion/flusso-energia.html` (Sole → Pavimento → Casa, colonna senza card, icona «pavimento» aggiunta in `M.ICONE`). Render `--alpha` → `motion/flusso-energia.mov`.
- **Nuove opzioni del kit:**
  - `monta_locale.py` accetta `sovrapposizioni: [{src, t0}]`: MOV con alpha, ritagliato al centro nel 4:5, quindi tenerlo tra y 285 e 1635. Ora mette anche `setsar=1` prima di xfade/concat, perché una clip con SAR 1216:1215 faceva fallire la transizione.
  - `elementi_grafici.py`:
    - `cerchio` ha `traccia` (segue un punto del girato), `segno` (bollino ✗/✓) e `lato_segno`;
    - `chiusura` ha `cursore` (clic sul pulsante), `t_sotto` e `size_sotto`.
- **Riprese utili, tempi verificati sui fotogrammi:**

  | Clip | Tempi (s) | Cosa si vede |
  |---|---|---|
  | GIA_Luccarini | 80,5-84 | drone: tetto rosso in alto a destra, pavimento in giardino al centro (≈ 495, 975) |
  | GIA_Luccarini | 20-28 | casa + pavimento |
  | GIA_Luccarini | 0-12 | macro blu del prodotto |
  | GIA_Forli | 18-20 | solo sole tra gli alberi |
  | GIA_Forli | 22-23,5 | pavimento con sole |
  | GIA_Forli | 24-29 | vialetto in mattoni normale |
  | GIA_Forli | 30-32,5 | riflesso del sole sul pavimento |
  | TER_Faenza | 2,7-5 | pergolato + pavimento |
  | VIA_ZolaPredosa | 0-3 | cortile con striscia di pavimento lungo il muro; in basso c'è una bici da bambino, si toglie con `punch` 1,2 |
  | VIA_ZolaPredosa | 53-56 | radente sul pavimento bagnato |
  | VIA_Vialetto2 | | test del vaso che si rompe |
  | TER_Corazza2 | 94+ | pannelli tradizionali su un tetto: **evitare** |
- **v2 consegnata (18/11):** `ads/2026-11-pavimento-canzone-ignorante/video/2026-11-pavimento-canzone-ignorante_9x16.mp4` e `_4x5.mp4`.
  - 60 s, -14,1 LUFS, picco -2,0 dBFS.
  - Controllate sui fotogrammi in tutti e due i formati.
  - Nel 4:5 il tetto del drone è sul bordo alto: cerchio e ✗ abbassati con `in_45`.
  - I passi sono in controtempo a +4 dB, ma restano discreti (+1-2 dB sulla canzone).
  - Non ancora caricata su Drive.

## Ad pavimento sulla canzone, v2.1: sottotitoli sincronizzati (2026-11-18)
- **Nota dell'utente:** «sincronizza bene i sottotitoli con la canzone».
- **Causa:** i tempi di `parole_J.csv` venivano da whisper.cpp sul mix, senza DTW: ogni parola iniziava dove finiva la precedente. Sbagliavano fino a 3,3 s:
  - «Calpesta» risultava a 19,46 s, ma si canta a 21,05 s;
  - «Si posa come un pavimento» risultava a 38,1 s, ma si canta a 41,4 s (38,6-41,35 è solo musica).
  - Su quei tempi erano montati anche **tagli, pop-up ed effetti della v2**.
- **Metodo nuovo per le canzoni (0 crediti), da usare sempre:**
  1. voce isolata con Demucs: `~/.cache/venv-demucs` (Python 3.9, torch 2.8, demucs 4.0.1, reinstallato oggi), con `python -m demucs --two-stems vocals -n htdemucs`; circa 2 min per 60 s;
  2. `whisper-cli … -dtw large.v3.turbo -nfa -ojf` sulla voce isolata (**con flash attention attiva il DTW non funziona**: `t_dtw` = -1);
  3. il DTW cade circa 0,1-0,4 s dopo l'attacco: l'inizio va agganciato al picco di flusso spettrale della voce più vicino;
  4. controllo a occhio sullo spettro della voce, con le parole sovrapposte.
- **Tempi giusti:** `materiali/musica/canzoni-pavimento/parole_J_voce.csv`, con le parole esatte del testo.
- **Struttura della canzone J:**
  - battito 0,4689 s, fase 0,455 (128 BPM);
  - la musica si ferma a 20,85 s, «Cal-» a cappella da 21,05 s, drop a 21,55 s;
  - stacco strumentale 38,6-41,35 s.
- **Rimontaggio:** stessa tabella, tagli ed elementi spostati sulle parole vere.
  - BOOM sul drop (21,55 s).
  - «Prima» (massetto) va sullo stacco strumentale, «Dopo ✓» su «Si posa come un pavimento».
  - Il nodo «Casa» dello schema compare su «casa» (overlay da 33,44 s).
  - Il cursore clicca su «scopri», «Consulenza gratuita» compare su «consulenza» (`t_sotto` 1,80).
- La v2 è archiviata in `video/v2/`.
- **Bug corretto in `elementi_grafici.py` (`chiusura` con `cursore`, c'era anche nella v2):** cursore e onda del clic erano disegnati con `ImageDraw` direttamente sulla tela RGBA. Con alpha < 255 i pixel venivano sostituiti, non fusi: dopo la dissolvenza restava un «buco» a forma di cursore nei raggi, visibile in blu sotto il pulsante fino alla fine. Ora si disegnano su un livello a parte con `alpha_composite`. Regola generale: niente `ImageDraw` semitrasparente sulla tela condivisa.
- **v2.1 consegnata (18/11):** stessi nomi file in `ads/2026-11-pavimento-canzone-ignorante/video/` (9:16 e 4:5).
  - 60 s, -14,1 LUFS, picco -1,4 dBFS.
  - Parola evidenziata e tagli controllati sui fotogrammi in tutti e due i formati.
  - Render: 9:16 circa 8,7 min, 4:5 circa 5,7 min.
## Canzone rap-rock «La luce che calpesti» + nuovo video (2026-11-19)
- Richiesta dell'utente: nuova canzone in stile «In the End» (nu metal / rap-rock), 1 minuto, con una parte rappata e una cantata, e un nuovo video.
- Bozza del testo: `materiali/musica/canzoni-pavimento/testo_la-luce-che-calpesti.md`.
  - Struttura: strofa rap → ritornello cantato → strofa rap con i dati → finale cantato con la CTA.
  - Il prompt di stile non nomina la band.
- **Correzioni dell'utente (19/11):**
  1. «deve durare 1 minuto il video, e per tutto il tempo deve essere cantato (no parti solo strumentali perché serve per una pubblicità)»;
  2. «come struttura vorrei 1 strofa rappata + ritornello e basta».
  - **Regola per le canzoni delle ads:** voce dall'inizio alla fine, niente intro, stacchi o code strumentali.
- **Struttura finale:** una strofa rap (problema + dati) e un ritornello cantato (nome del prodotto + CTA). Le frasi sono quelle della bozza, riordinate. L'utente ha corretto la struttura senza obiettare sul testo.
- **Generazioni ElevenLabs** (flow x2SmvSRPK8NAZsmJRzPw):
  - **K/L:** nodo H7LFjz0E6HW2TCphNtkp, struttura vecchia rap → cantato → rap → cantato. Scartate dopo la correzione 2.
    - Cantano tutte e due da 0,5 a circa 57 s, senza buchi.
    - Brand: K «è nel sun» (rischio Enel), L «Ener-Sun».
  - **M/N:** nodo tm9igWrkrpSipIK8o2ZW.
- Il video si fa dopo:
  1. si sceglie la versione;
  2. si ricavano i tempi delle parole con il metodo della v2.1 (Demucs + DTW + spettro);
  3. si mostra la tabella prima del render.
- **Versione scelta: M** (19/11).
  - **M e N:** cantano tutto il testo senza buchi tra strofa e ritornello e tengono l'ultima nota fino a circa 59,8 s. Partono però con un pezzo di solo pianoforte: 1,8 s M, 2,4 s N.
  - **Brand secondo Whisper:** M «e nersan» (buono), N «inersa»; a N manca anche la prima eco.
  - **Per avere 60 s tutti cantati:** taglio a 1,55 s (0,25 s prima della prima parola) e `atempo=0.974167` (105 → 102,24 BPM), sia sul mix sia sulla voce isolata.
    - File: `materiali/musica/canzoni-pavimento/rap-rock_strofa-ritornello_M_60s.wav`.
    - Tempi delle parole: `parole_M60_voce.csv`, 122 parole, controllati sullo spettro. Nel rap, se due parole sono troppo vicine, la prima viene anticipata (minimo 0,11 s per sillaba).
  - **Battito:** 0,5869 s, fase 0,135. Il ritornello parte a 29,48 s, con un vuoto della base a 28,3 s.
  - Struttura: «Ora ci sono celle…» a 14,40 · «Il tuo pavimento» a 29,48 · «Pavimento fotovoltaico Enersun» a 34,17 · «Clicca» a 46,46 · «Scopri» a 47,31 · «consulenza» a 49,34 · finale «La luce…» a 52,22.
- **Nuova ad:** `ads/2026-11-pavimento-rap-luce/`. La tabella in `script.md` aspetta l'approvazione dell'utente.
  - Stile cupo e cinematografico: niente sticker né esplosioni, due scritte con i dati, colore freddo nella strofa e caldo nel ritornello.
- **Clip con persone, da non usare:**
  - GRA_grandine (gambe);
  - RES_vaso e RES_resistenza2 (braccio);
  - CAL_1 e CAL_4 (piedi);
  - TER_Corazza_drone (operai);
  - TER_Carpani a circa 10 s (una persona in basso).
- **Clip buone:**
  - GRA_dettaglio4: la grandine cade a circa 0,5 s;
  - RES_dettaglio: il vaso si frantuma a 0,7 s;
  - RES_DJI: impatto a circa 2,1 s;
  - TER_Gallesi: tetti storici;
  - TER_Melandri: 27 s dall'alto, 63 s piante e riflessi.

## Grandine 7 cm e canzone rigenerata (2026-11-19)

### Grandine: 7 cm
- **Correzione dell'utente:** «la grandine è 7cm non 10». Prima valeva 10 cm, dagli script del cliente (2ª e 3ª tranche).
- Con conferma esplicita dell'utente, `funnel/<funnel>/prodotti.md` ora dice **7 cm**, con fonte l'indicazione dell'utente del 19/11.
- **Ad J (v2.2):** il timbro ora dice «GRANDINE FINO A 7 CM». Corretti anche `script.md` e il costruttore.
  - La v2.1 è archiviata in `video/v2.1/`.
  - L'utente ha chiesto di sostituire i file sul Drive.

### Canzone rigenerata con «sette»
- La M cantava «dieci centimetri», quindi l'utente ha scelto di rigenerare con «sette».
- **ElevenLabs:** in quel momento non era disponibile («Insufficient funds»).
- **Higgsfield:** stesso modello `elevenlabs_music_v2_5` con testo personalizzato.
  - Attenzione: `batch_size` 2 addebita 2 versioni (17,44 crediti) ma ne restituisce una sola. Usare `generate_audio_batch` con richieste da 1 (8,72 crediti l'una).
- **Versioni:**
  - **P:** 9,4 s di intro e 4,6 s di coda, canta solo 46 s. Scartata.
  - **Q:** brand «e nel sun» (rischio Enel). Scartata.
  - **R:** «Enersan» chiaro, «7 centimetri» giusto. Però ha 4,2 s di intro di pianoforte; la voce va da 4,2 a 59,4 s, con due respiri da 0,7 s (37,0 e 45,8 s) e senza la prima eco «Diventa energia».
    - File di prova: `rap-rock_sette_R_60s_prova.wav` (taglio a 3,95 s + `atempo=0.93467`, cioè 6,6% più lenta).
- **Limiti incontrati:**
  - Rubber Band non è installato e l'installazione con brew è stata bloccata dai permessi.
  - Altre generazioni Higgsfield sono state bloccate dai permessi: servono l'ok dell'utente.
- **Altre 4 versioni Higgsfield**, approvate dall'utente in due giri:
  - **S:** 9 s di intro, brand «e nel sun»;
  - **T:** brand «Ederson», coda strumentale;
  - **U:** brand «e nel sun»;
  - **V:** brand «è nel sun» e testo ripetuto.
- **Regola pratica:** in 7 versioni ElevenLabs Music nessuna parte senza intro (da 0,6 a 9,4 s), e solo 1 su 7 pronuncia bene «Enersan». Conviene prevedere già il taglio dell'intro e un leggero rallentamento.
- **Scelta: R.** È tagliata e rallentata del 6,6% (`rap-rock_sette_R_60s.wav`, 98,16 BPM, battito 0,6112 s, fase 0,360).
  - Tempi: `parole_R60_voce.csv`.
  - L'utente può ascoltare il file. Se il rallentamento si sente, l'alternativa è tenere 1 s di pianoforte e rallentare del 5,3%.
- **Ad rap:** costruttore `kit/costruisci_pavimento_rap.py`.
  - Tagli agganciati agli indici delle parole del CSV: per cambiare canzone basta cambiare il CSV.
  - Nuovo elemento `titolo` in `elementi_grafici.py`: righe da film, entrata di 0,6 s, linea d'accento, riflesso.
  - Nel cantato la fine di ogni parola è portata all'inizio della successiva (massimo 1,6 s). Senza, `frasi()` scartava «Terrazzo, giardino, cortile?» come frasi da una parola.
- **Correzione sulle riprese:** in GIA_Forli il vialetto in mattoni SENZA prodotto è a 27-29 s. Tra 25 e 27 s si vedono le piastrelle del prodotto.
- TER_Melandri: 83-88 s fioriere e alberi riflessi nelle piastrelle, 90-106 s drone dall'alto (in basso ci sono auto parcheggiate).
- **Ad rap consegnata (19/11):** `ads/2026-11-pavimento-rap-luce/video/2026-11-pavimento-rap-luce_9x16.mp4` e `_4x5.mp4`.
  - 60 s, -14,2 LUFS, picco -3,1 dBFS.
  - Render: 9:16 circa 5,5 min, 4:5 circa 4 min.
  - Fotogrammi controllati in tutti e due i formati: nessuna persona, prodotto solo da «Ora ci sono celle» (14,9 s) in poi, dati 1 cm e 7 cm.
  - Non ancora caricata su Drive.
  - Da sentire a orecchio: il rallentamento del 6,6% e «Enersan».

### Ad rap v2 «boomer» (19/11)
- **Richieste dell'utente:**
  - «bella la canzone ma per il montaggio vorrei roba da boomer tipo esplosioni o animazioni del testo antiquate alla windows movie maker»;
  - «magari usa anche assets diversi, parlo di video stock».
- La v1 «cinema» è archiviata in `ads/2026-11-pavimento-rap-luce/video/v1/` con `costruisci_v1_cinema.py`.
- **Stile v2:**
  - WordArt animato (nuovi elementi `wordart`, `fuochi` e stelline in `elementi_grafici.py`);
  - transizioni xfade di Movie Maker su quasi tutti i tagli;
  - esplosioni da fumetto «KABOOM!», «CRASH!», «BOOM!» e anelli di energia Pixabay;
  - fuochi d'artificio;
  - chiusura con il logo che sbatte e la raggiera;
  - sottotitoli in Comic Neue.
- **Eccezione alla regola 19** (comparsa lenta) per questa ad: lo stile Movie Maker l'ha chiesto l'utente.
- Niente fuoco realistico sopra il prodotto.
- **Font:** Comic Neue Bold (OFL), scaricato da google/fonts in `kit/font/ComicNeue-Bold.ttf`. Comic Sans MS e Impact sono font Microsoft: non usarli nelle ads.
- **Repertorio nuovo per la strofa:** 7 clip Freepik `STK2_*` in `materiali/stock-pavimento/` (sole, margherite, sassi, bocce, panni, tramonto in time-lapse, raggi nella polvere), crediti in `CREDITI.md`.
  - Terrazzo e cortile: riprese del cliente senza prodotto (Melandri 9 s e 18 s «prima», Forlì 28 s).
- **Ricerca stock Magnific:** con `orientation=portrait` la ricerca video fallisce spesso. Senza filtro restituisce 50 risultati lunghi, quindi conviene usare query brevi e specifiche.
- **Lezione tecnica:** nel 4:5 gli elementi con `in_45` sono dizionari nuovi a ogni fotogramma. Le cache non vanno indicizzate con `id(e)` (la cache di WordArt sarebbe esplosa in memoria): usare una chiave sul contenuto.

## Ad rap v2 «boomer»: consegna (19/11)
- Consegnata in 9:16 e 4:5: 60 s, -14,2 LUFS, picco -3,1 dBFS. Fotogrammi controllati in tutti e due i formati.
- La v1 «cinema» è in `ads/2026-11-pavimento-rap-luce/video/v1/`.

---

# Belle Vetrate Scorrevoli (BVS) · secondo brand, separato dal solare (dal 26/11/2026)

## Stato
- [26/11] Nuovo lavoro dello stesso cliente (New Time S.p.A.) per il brand **Belle Vetrate Scorrevoli**: vetrate panoramiche per chiudere portici, terrazzi e balconi. Non c'entra con coppo e pavimento.
- Struttura approvata dall'utente («vai», 26/11):
  - `brand/bvs/brand.json` e `funnel/bvs-vetrate/prodotti.md` (identità e dati con fonte);
  - `funnel/bvs-vetrate/conformita.md`;
  - ads `ads/2026-11-bvs-poco-spazio/` e `ads/2026-11-bvs-portico-sprecato/`;
  - media in `materiali-bvs/` (riprese del cliente) e `cast-bvs/` (personaggi);
- Lavoro: due video-storie con personaggi AI («Poco spazio in casa», «Un portico sprecato ogni inverno»), dialoghi in italiano e voce narrante finale, 9:16 e 4:5, 45-60 s.
- [26/11] Script v1 delle due storie **approvati** dall'utente («ok per gli script»).
  - Narratore in prima persona lasciato a me: aggiunto solo nella storia 2 (v1.1, due frasi fuori campo del protagonista). Serve a far crescere il disagio, come nel riferimento rif-B.
- [26/11] 13 immagini proposte (personaggi e portici aperti) in `cast-bvs/proposte/`, in attesa della scelta dell'utente.
  - Riferimenti caricati su Higgsfield, presi dalle riprese vere:
    - interno Polverelli a 87 s `a323bd88` e a 17 s `60d518e7`;
    - Parmigiani prima della posa `de7154b4`;
    - Ciani prima della posa `b9b8f19c`.

## Materiali
- Modello di stile: rif-B «Uomo Moderno»:
  - micro-film AI con inquadrature brevi e cinematografiche e luce calda;
  - dialoghi recitati e narratore in prima persona;
  - sottotitoli piccoli e bianchi in basso, 2-3 parole;
  - il prodotto arriva come consiglio dell'amico.
- Riprese vere del cliente, in `materiali-bvs/`:

  | File | Contenuto |
  |---|---|
  | `prima-dopo_zaramella.mp4` | 8 s, 16:9 |
  | `timelapse_ciani_9x16.mp4` | 50 s, installazione da portico aperto a chiuso |
  | `timelapse_parmigiani_9x16.mp4` | 54 s, cartelli col logo all'inizio e alla fine |
  | `installazione_polverelli_osmo_9x16.mp4` | 157 s, interno di un portico chiuso: travi, mattoni, calcetto, fuori nebbia |
  | `installazione_polverelli_drone_9x16.mp4` | 128 s, villa nella nebbia di novembre |
  | `fabbrica_budrio_9x16.mp4` | 299 s: aereo a 0 s, vetro sulla linea a 16 s, operaio di spalle a 66 s |
  | `logo_bvs_sito.png` | 2622×1474, trasparente |

- Colori del logo: blu notte #1C2434 e azzurro #3399C4.

## Decisioni e regole (utente, 26/11)
- Vetrate, portici chiusi, installazioni e fabbrica solo da riprese vere, mai AI. L'AI solo per le scene con persone. Dentro un portico chiuso si parte da un fotogramma reale (Polverelli).
- Personaggi nuovi, di fantasia, solo da testo: **non** usare i volti dei video di riferimento del cliente.
- Claim:
  - «fino al 33%»;
  - «senza permessi nei casi previsti»;
  - mai «isolato» o «isolamento»;
  - «ambiente in più», mai «stanza in più».
  Dettaglio in `funnel/bvs-vetrate/prodotti.md`.
- Clip: Seedance 2.5 `omni_reference`, 720p, con audio, battute esatte tra virgolette. Supporta `audio_references` (si può dare la voce della prima clip alle successive, così i personaggi hanno sempre la stessa voce). Durata da 4 a 30 s.
- Voce narrante: ElevenLabs `eleven_v4`, voce italiana. Niente accelerazioni o tagli; se è lunga si accorcia il testo.

## Problema: pronuncia italiana di Seedance (26/11)
- Le 10 clip sono buone come immagini e recitazione, ma l'audio nativo di Seedance 2.5 sbaglia molte parole italiane. Verificato con Whisper anche con il testo giusto come suggerimento.
- Clip con pronuncia sbagliata:

  | Clip | Parole sentite | Parole giuste |
  |---|---|---|
  | 101 | «ragazzine», «portaglio» | ragazze, portico |
  | 102 | «vetutre», «muratieri», «murile» | vetrate, muratori, murarie |
  | 103 | «permissi», «gella», «piuggia», «riscendamento» | permessi, gela, pioggia, riscaldamento |
  | 104 | «chiamiamolo» | chiamiamoli |
  | 202 | «ripirisci» | ripulisci |
  | 203 | «piuggia» | pioggia |
  | 204 | «belle vetture scorribili», «rivollati» | il nome del brand, rivolti |

- Clip corrette: 105, 201, 205.
- La voce narrante ElevenLabs invece è perfetta.
- Regola per il futuro: con Seedance in italiano conviene generare i dialoghi con ElevenLabs (una voce fissa per personaggio) e darli a Seedance come `audio_references`, che segue parole e tempi dell'audio.

## Voci dei personaggi (26/11, scelta lasciata a me dall'utente)
- Le voci sono ElevenLabs eleven_v4, una fissa per ogni personaggio:

  | Storia | Personaggio | Voce | Voice id |
  |---|---|---|---|
  | 1 | Lei | Giulia | uC9VI5XrTxXRNlCzGSKR |
  | 1 | Lui | Giova Mila | 8qMQzGZVwHIN16TjIzGj |
  | 2 | Lui (anche fuori campo) | Corrado Noventa | J098KweijcPPrlgo1irz |
  | 2 | Lei | Rossana | MuTiG4dbrEGYEy3XP4iP |
  | 2 | Amico | pap | EgL698ysMZ8wysqxqSEz |
  | 2 | Amica | Simona | HKiPKi8GDXhcIoBzK4ZE |

- Narratore: Tommy, m89dRj4KHNccJf6fsDYV.
- Flow ElevenLabs: bEIEEaDLt9WbW4E5tNe6.
- Con il riferimento audio Seedance 2.5 muove le labbra sulla battuta, ma **ripronuncia** l'audio con errori (per esempio «scolorevoli») e con uno scarto di 0,1-1,3 s.
  - Si tiene il video e si rimette l'audio ElevenLabs battuta per battuta, nel punto in cui il personaggio della clip inizia a parlare. Lo fa `kit/doppia_battute.py`, con la mediana degli scarti parola per parola calcolati con Whisper DTW.
  - Tra personaggi diversi le battute possono accavallarsi di 0,22 s.
- Clip 105, 201 e 205: avevano già l'italiano giusto. Ho tenuto l'audio originale e cambiato la voce con Voice Changer, un personaggio alla volta, con il taglio sul cambio di chi parla. Il labiale resta perfetto.
- Montaggio: `kit/costruisci_bvs.py <storia>` → `montaggio.json` e `lavoro/mix.wav`, poi `kit/monta_locale.py`.
  - Sottotitoli piccoli e bianchi (Poppins SemiBold 48, y 0,64).
  - Due scritte: «Fino al 33% di risparmio sul riscaldamento» e «Installate in una giornata».
  - Cartello: blu notte con il logo bianco ricavato dal PNG (`materiali-bvs/logo_bvs_bianco.png`), 3 punti e il pulsante «Richiedi il preventivo gratuito».
- Durate: storia 1 49,7 s, storia 2 57,6 s.

## Aperto col cliente
- Logo bianco o vettoriale: per ora si ricava dal PNG.
- URL della landing del preventivo.
- Formati e durata definitivi: il suo riferimento è un film di 5'30", noi facciamo 45-60 s.
- Numero di recensioni su Trustpilot: per ora si dice «migliaia».
- Sconto del 40% e detrazioni: non si usano.

## Consegna v1 (26/11)
- Durate: storia 1 «Poco spazio in casa» 49,7 s, storia 2 «Un portico sprecato ogni inverno» 57,6 s.

- Volume -14,5 / -14,3 LUFS.
- Correzioni prima della consegna:
  - fabbrica: il vetro sulla linea è a 22 s, non a 16 s (a 16 s c'è ancora la vista aerea);
  - timelapse Parmigiani: si parte da 5 s, perché fino a circa 4 s c'è il cartello col logo del cliente.
- Da fare se il cliente approva: confermare landing, URL e durata.

## v1.1 (26/11): audio degli attori e sottotitoli
- Feedback utente: «l'audio degli attori ha problemi, in alcuni momenti è molto sgranato». Le cause:
  1. **Saturazione.** Portando ogni battuta a -18 LUFS, quelle basse superavano 0 dBFS (storia 1: 419 campioni saturi).
  2. **Voice Changer** sull'audio originale delle clip 105, 201 e 205: aveva trasformato in «voce» anche rumori e risate.
- Correzioni in `kit/costruisci_bvs.py`:
  - guadagno di ogni battuta limitato dal picco (-3 dBFS);
  - compressione leggera e limitatore sulla voce;
  - delle voci convertite si tengono solo i tratti con le parole, ripuliti con afftdn;
  - le risate della 105 vengono dall'audio originale;
  - mix con picco massimo -1,5 dBFS. Il picco ora è -2,8 dBFS.
- **Sottotitoli sempre** in queste storie (utente: «i sottotitoli mettili sempre in questo caso»):
  - anche sotto le scritte e sul cartello finale;
  - anche le frasi di una parola. Nuovo parametro `min_parole` in `kit/livello_testi.py`: il valore predefinito resta 3, per BVS è 1.
  - Le scritte informative ora sono `testi` del montatore, quindi non tolgono più parole ai sottotitoli.
