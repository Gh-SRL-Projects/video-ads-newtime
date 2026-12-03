# Kit di stile: video ads realistiche

## Il look in una frase
Spot girato dal vero, con **luce naturale**, case e paesaggi italiani credibili, persone comuni e il **prodotto vero** in primo piano. Niente effetti, niente «look AI».

---

## 1. Flusso di lavoro
1. **Brief** (`ads/…/brief.md`): prodotto, target, una sola promessa, CTA, durata, budget in crediti.
2. **Script** (`script.md`): tabella `# | Tempo | Voce | Scena | Testo a schermo`, mostrata all'utente **prima** di generare.
3. **Voce** (ElevenLabs), scaricata subito. Poi trascrizione parola per parola per sincronizzare scene e sottotitoli.
4. **Fotogrammi chiave** (immagini, 2 crediti l'una) per ogni scena, con le foto reali del prodotto come riferimento. Si approvano prima di animarli.
5. **Bozza di movimento** economica sulle scene difficili.
6. **Clip finali**, animando i fotogrammi chiave approvati (`start_image`).
7. **Verifica clip per clip** con un fotogramma al secondo, confrontato con la frase che copre. Prima si prova a riordinare, che non costa nulla; si rigenera solo se non basta.
8. **Sottotitoli** → **montaggio** (`kit/monta_ad.sh`) → **controlli** → consegna con i crediti spesi.

## 2. Modelli e costi (Higgsfield, preventivi del 20/10/2026, clip da 5 s in 9:16)
| Uso | Modello e parametri | Costo |
|---|---|---|
| Fotogrammi chiave | `nano_banana_pro`, `resolution: 1k`, `aspect_ratio: 9:16`, foto prodotto come `image_references` | 2 crediti a immagine |
| Bozza economica del movimento | `seedance_2_0_mini`, 720p | 5 crediti (1 al secondo) |
| Clip finale, buon rapporto qualità/prezzo | `seedance_2_0`, `mode: fast`, 720p | 12,5 crediti (2,5 al secondo) |
| Clip finale di qualità alta | `seedance_2_5`, `mode: omni_reference`, 720p | 35 crediti (7 al secondo) |
| Bozza Seedance 2.5 da rifinire poi a 1080p | `seedance_2_5`, `draft: true` (480p) | 15 crediti |
| Ad «pronta» automatica | `marketing_studio_video`, 15 s | 75 crediti (da valutare: meno controllo su testo e prodotto) |

Parametri sempre uguali: `aspect_ratio: 9:16`, `generate_audio: false` (voce, musica ed effetti si fanno a parte), `use_unlim: false`. Prima di ogni lotto: `balance` e `get_cost: true`. Per lotti di più clip si usa `generate_video_batch`.

## 3. Prompt del fotogramma chiave
```
Photorealistic vertical 9:16 frame from a premium TV commercial, shot on a full-frame cinema
camera with a [35/50/85] mm lens, natural [morning/golden-hour/overcast] light, realistic
colors, fine natural skin texture, shallow depth of field where useful.
Scene: [UNA SOLA AZIONE, legata alla frase della voce: chi, dove, cosa fa].
Location: [luogo italiano credibile: casa colonica in Toscana, villetta di periferia nel Nord,
terrazzo di un condominio al Sud, centro storico con tetti in coppi].
Product: use the reference photos as the exact product: same shape, size, color, surface,
joints and installation pattern. Do not invent features the product does not have.
People: ordinary people, natural poses, not resembling any celebrity.
No text, no letters, no logos, no watermarks anywhere in the image.
```

## 4. Prompt della clip (animazione del fotogramma chiave)
```
Animate the start image as a realistic live-action commercial shot. [MOVIMENTO DI MACCHINA:
slow push-in / gentle handheld / slow aerial descent / static locked-off]. [AZIONE: una sola,
con inizio e fine, descritta passo per passo]. Natural motion, real-world physics, consistent
lighting, the product keeps exactly the same shape and color throughout.
No text, no logos, no morphing, no extra fingers, no flicker.
```
- Media: `{role: start_image, value: <job_id del fotogramma approvato>}`; aggiungere le foto prodotto come `image_references` se il modello le accetta.
- Una clip = una azione = una frase della voce.
- Da evitare: più azioni nella stessa clip, scritte e cartelli dentro la scena, transizioni chieste al modello (si fanno in montaggio).

## 5. Inquadrature tipiche per questi prodotti
- **Coppi:** discesa aerea lenta su un tetto in coppi di un borgo, dove i coppi fotovoltaici sono indistinguibili da quelli tradizionali; macro di una mano che posa un coppo; proprietario che guarda il tetto dal cortile; inverter o app che mostrano la produzione (schermo vuoto, i numeri si aggiungono in montaggio solo se verificati).
- **Pavimenti:** bambini o persone che camminano su un terrazzo al sole; carrello o auto su un vialetto, solo se la portata è certificata; ripresa dall'alto del pavimento con l'ombra delle persone che passa; famiglia a cena sul terrazzo al tramonto.
- **Prova:** tecnico che misura, scheda o certificazione inquadrata di sfuggita (testo aggiunto in montaggio), cliente che racconta, solo se è un cliente reale con consenso.

## 6. Voce, musica, effetti (ElevenLabs)
- **Voce:** da scegliere con l'utente (`brand/enersun/brand.json` → `voce`). Calda, credibile, ritmo naturale. Niente toni da televendita.
- **Musica** (`eleven_music_v2_5`), prompt base:
  ```
  Instrumental only, no vocals. Modern, warm, optimistic commercial underscore: soft piano and
  plucked guitar, light percussion building gently, airy pads. Clean, contemporary, not cheesy.
  Kept understated so a narrator is clearly audible. About [15/30] seconds, with a clean ending.
  ```
- **Effetti** (`eleven_text_to_sound_v2`), solo se servono: vento leggero sul tetto, passi sul terrazzo, clic della posa.
- I link audio scadono dopo circa 2 ore: scaricare subito.

## 7. Montaggio: specifiche
| Elemento | Specifica |
|---|---|
| Formato | 1080×1920 a tutto schermo; versione 4:5 (1080×1350) ritagliata dal centro con `FORMATO=4x5` |
| Sottotitoli | sans serif bold, bianco con riquadro nero semitrasparente, 2-5 parole per volta, dentro la zona sicura |
| Scritte informative | massimo due per ad, brevi, con condizione o fonte se servono |
| Cartello finale | 2,5 s: logo su colore del brand e CTA, anche a voce |
| Audio | voce in primo piano, musica abbassata sotto la voce (sidechain), **-14 LUFS**, true peak -1,5 |
| Export | H.264 8 Mbps, AAC 192k, faststart |
