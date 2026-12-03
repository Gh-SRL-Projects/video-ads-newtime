# Presentatore che parla in camera (tipo Sergio)

Una persona fissa racconta il prodotto, spesso in un luogo reale, con le riprese del prodotto fra un intervento e l'altro. Il riferimento di qualità è la ad «V3 Sergio» in 9:16 del funnel coppo.

## Regole di scena
- Il presentatore parla in camera a mezza figura, con gesti, in 1-3 blocchi da 3-7 s: dopo l'hook, a metà, prima della CTA. Il resto è voce fuori campo sulle riprese vere.
- **Nel finale mai in primo piano frontale con lo sfondo «da avatar AI».** Si tiene più lontano o con angolature particolari. Per esempio Sergio in campo largo che cammina sotto i portici e indica in basso.
- Il nome interno del presentatore (es. «Sergio») **non si dice mai** nei video.
- Le clip del presentatore restano intere e non si spezzano. Le riprese senza di lui durano almeno 5 s.
- Niente chiusura con il presentatore fermo.

## Voce
- Voce fissa del personaggio (Sergio: «Stefano - Accento Emiliano», vedi `personaggi.md`). Deve sembrare un uomo normale con microfono DJI, non un doppiatore.
- **Audio continuo:** la voce di tutto lo script si genera (o si prende) in un solo pezzo, con la musica, e si usa intera, con un guadagno fisso fino a -14 LUFS. Niente collage di pezzi di voce, che danno stacchi.
- Il video si ricostruisce sulla timeline della voce: il presentatore va solo dove la sua voce dice quelle parole.

## Generare le clip del presentatore
1. Fotogramma di partenza in stile smartphone (Nano Banana Pro, con le foto di riferimento del personaggio), approvato dall'utente.
2. Seedance 2.5 `omni_reference`, 720p:
   - `start_image` = fotogramma;
   - `image_references` = 2-3 foto del personaggio (Sergio: `cast/sergio/riferimento_*.jpg`);
   - `audio_references` = la battuta esatta, ritagliata nei silenzi della voce continua;
   - frase esatta tra virgolette nel prompt.
3. Controllare la pronuncia e il ritmo con Whisper.

## Allineare il labiale alla voce continua
Seedance ripronuncia la battuta con un ritmo suo, più lento del 2-32% e con pause. Ci sono tre metodi, dal più semplice:
1. **Velocità unica per clip:** `kit/allinea_labiale.py` ricampiona il video con una sola velocità (minimi quadrati sui tempi delle parole) e scrive `N*w.mp4`. L'audio resta intatto. Errore residuo medio 30-110 ms.
2. **Video + voce:** `kit/labiale_audio.py ads/<nome>/montaggio.json`, da lanciare **dopo** `costruisci_*.py` e **prima** di `monta_locale.py`.
   - Correla, a finestre di 0,8 s, lo spettro della voce nella clip con la voce isolata.
   - Il video segue la velocità media; la voce segue lo scarto residuo con WSOLA (tono invariato, velocità 0,8-1,25x).
   - Risultato: `ads/<nome>/mix_labiale.wav`, scarto residuo in genere sotto i 10 ms.
3. **Voce della clip:** per una frase che la clip dice esattamente come nello script (per esempio la chiamata finale), si usa la voce della clip stessa (labiale perfetto) con la musica della traccia senza voce (`audio.sostituisci`).

**Misure:**
- affidabile: la correlazione degli spettri e l'audio della clip deformato (`allinea_labiale.py --verifica`);
- non affidabili per il labiale: i tempi delle parole di Whisper e la misura della bocca con MediaPipe (`kit/misura_labiale.py`).

## Chiusure usate
- Presentatore in campo largo con la sua voce, poi l'elemento `chiusura` (logo e pulsante che pulsa) dalla parola «Clicca».
- Oppure cartello con sfondo video del presentatore sfocato (`cartello.video`), così il labiale non si legge.

## Costruttori di esempio (funnel coppo)
- `kit/costruisci_sergio2.py`: tre stili diversi sugli script 1-3. A vlog, B documentario, C spot TV (dettagli in `istruzioni/metodo/stili-grafici.md`).
- `kit/costruisci_sergio3.py`: Sergio più presente, clip nuove N1-N9.
- `kit/costruisci_sergio4.py`: stile futuristico con render 3D (script 3).
- `kit/costruisci_sergio5.py`: versione tecnica dello script 2, con schemi e render.
