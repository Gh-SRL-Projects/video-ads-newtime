# Strumenti AI: modelli, costi indicativi, trucchi

Account e connettori: vedi `PREFERENZE.md`. I prezzi sono quelli visti a ottobre-novembre 2026 e vanno ricontrollati.

## Higgsfield
- **Regole d'uso:**
  - crediti del piano (`use_unlim: false`);
  - saldo con `balance` prima di ogni lotto;
  - **fotogramma controllato prima di ogni clip, ok dell'utente sul costo delle clip** (vedi `flusso-di-lavoro.md`).
- **Immagini:** Nano Banana Pro a 1k, circa 2 crediti l'una. Higgsfield la registra come `nano_banana_2`.
  - Per un look più realistico della pelle funziona il ritocco con Nano Banana a 4K e un prompt tipo «real unretouched iPhone photo: pores, fine lines, redness, uneven tone, stubble, flyaway, oily shine, sensor noise; do not beautify».
  - Soul 2.0 cambia la persona. Kling O1 deforma. L'upscale bytedance leviga troppo.
- **Clip con persone:** Seedance 2.5 `omni_reference`.
  - Costi: 720p 7 crediti al secondo; 1080p 80 crediti per 5 s; bozza `draft: true` a 480p 15 crediti per 5 s, da finalizzare con `draft_job_id`.
  - Ruoli dei media: `start_image` (fotogramma di partenza), `image_references` (foto d'identità), `audio_references` (battuta). Durata da 4 a 30 s.
  - Prompt in stile «Vertical 9:16 smartphone/iPhone video, natural daylight», camera a mano, frase esatta tra virgolette, «says the whole line within the first X s… then closes his mouth and smiles», gesti legati a parole precise, «not theatrical».
  - **Pronuncia italiana:** Seedance 2.5 sbaglia molte parole italiane, anche con `audio_references`. Ripronuncia la battuta più lenta (1,02-1,32x) e con uno scarto di 0,1-1,3 s. Si risolve con il doppiaggio (`kit/doppia_battute.py`) o con l'allineamento del labiale (vedi `istruzioni/tipi-video/con-avatar/`).
  - Seedance 2.0 non segue la nostra traccia audio: non usarlo per il labiale.
- **MiniMax H3:** 10 crediti per 5 s a 2K. Non accetta `start_image` insieme ai riferimenti. Il timbro della voce segue il riferimento.
- **Musica:** `elevenlabs_music_v2_5`, 8,72 crediti a canzone da 60 s. **Usare `generate_audio_batch` con richieste da 1:** `batch_size` 2 addebita 2 versioni ma ne restituisce una.
- **Errori ricorrenti:**
  - Seedance a volte rifiuta l'invio e propone un preset («IN THE DARK» `24bae836-2c4a-48e0-89b6-49fcc0b21612`, «DROWN IN MUSIC» `f1821f84-945b-4cd1-9085-1f479db0028e`): si rifiuta con `declined_preset_id`;
  - se un lotto va in timeout, controllare con `show_generations` prima di reinviare;
  - «Sandbox lifecycle busy» ed ECONNRESET: si riprova.
- **Caricare un file:** `media_upload`, poi PUT del file, poi `media_confirm`. L'audio si carica come mp3 con tipo `audio/mpeg`.

## ElevenLabs
- **Voci: sempre `eleven_v4`, il modello espressivo, per tutte le voci** (personaggi, narratori, presentatori, battute). Regola globale dell'utente, 03/12/2026.
  - Le voci devono essere **espressive**, recitate come in una pubblicità vera: mai piatte o fredde. Si usano i tag di intonazione tra parentesi quadre (`[excited]`, `[warm]`, `[ironic]`, `[surprised]`…) e la punteggiatura per dare ritmo; nella prova si sceglie la presa più viva.
  - **Dove si generano, in quest'ordine** (regola globale dell'utente, 03/12/2026): 1) **ElevenLabs** direttamente; 2) **ElevenLabs via Higgsfield** (`elevenlabs_v4`), solo se il primo non si può usare. Sempre v4.
  - **Su Higgsfield la voce deve essere la stessa di ElevenLabs:** prima di generare si cerca la voce corrispondente (`list_voices`: preset con lo stesso nome, o un elemento voce del workspace fatto da quella voce, come per Sergio) e si confronta all'ascolto con un campione ElevenLabs. Se non c'è, si crea l'elemento voce da un campione della voce ElevenLabs (`create_voice`). Mai sostituirla in silenzio con un'altra voce: se non si trova, si chiede all'utente.
  - **Su Higgsfield c'è:** modello `elevenlabs_v4` (verificato il 03/12/2026), parametro `dialogue` = elenco di battute `{text, voice_type: preset|element, voice_id}`, fino a 10 voci nella stessa richiesta, opzionali `stability` e `similarity_boost`. Circa 0,5 crediti per una battuta breve. Accetta le voci preset di Higgsfield (es. «Andre» e «Gia»). Esiste anche `elevenlabs_v4_turbo` (una voce sola): si usa il modello pieno.
  - **Non usare `text2speech_v2`** (motore generico di Higgsfield: non dice quale versione di ElevenLabs usa). Se né ElevenLabs né Higgsfield danno `eleven_v4`, si chiede all'utente prima di ripiegare su altro.
  - Una voce fissa per ogni personaggio, scelta dalla libreria con il suo `voice_id`. Catalogo in `istruzioni/tipi-video/con-avatar/personaggi.md`.
- **Mai accelerare la voce o tagliare le pause** dopo la generazione: se è lunga si accorcia il testo.
- **Voice Changer** (`eleven_multilingual_sts_v2`): cambia la voce di una clip tenendo il labiale.
  - Converte in «voce» anche rumori e risate: si tengono solo i tratti con le parole, ripuliti.
  - Si converte un personaggio alla volta.
- **Effetti sonori:** `eleven_text_to_sound_v3`.
- **Musica:** ElevenLabs Music v2.5, circa 1.800 crediti per 60 s.
- **Lip-sync** (`sync-lipsync-v3`): circa 800 crediti al secondo, 4-6 minuti. È la lavorazione più cara.
- I link audio scadono dopo circa 2 ore: si scaricano subito.
- **Caricare un file:** `creative_create_asset_upload`, poi PUT, poi `creative_finalize_asset_upload`.

## Strumenti locali (gratuiti)
- **rea-video** (plugin del progetto, Apache 2.0): smonta un video di riferimento inquadratura per inquadratura (come è fatto, ritmo, testi, audio, BPM). Serve Python 3.10 o più recente. Uso e regole: `istruzioni/tipi-video/copia-video/README.md`. Le sue funzioni di generazione automatica (capsule-cinema, ChatCut) non si usano: si genera su Higgsfield.
- **Whisper** (whisper.cpp, `whisper-cli`), modello `~/.cache/whisper/ggml-large-v3-turbo.bin`.
  - Per i tempi delle parole: `-dtw large.v3.turbo -nfa -ojf` (vedi `kit/trascrivi.sh`).
  - Serve anche a controllare la pronuncia: si confronta il testo sentito con quello dello script.
- **Demucs** per separare la voce dalla musica: `python -m demucs --two-stems vocals -n htdemucs`, circa 2 minuti ogni 60 s.
- **ffmpeg** e **Pillow** per il montaggio (vedi `montaggio-e-audio.md`).
