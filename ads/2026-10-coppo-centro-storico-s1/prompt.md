# Prompt e generazioni · Coppo · Centro storico · S1

| Scena | Tipo | Modello e parametri | Prompt (sintesi) | Job id | Esito |
|---|---|---|---|---|---|
| cast | 4 ritratti avatar | nano_banana_pro 1k 4:5 (registrato come nano_banana_2) | JSON utente, studio grigio | a410dd9f / e489010a / a9aa4fc7 (v3, scelta) / 71c02f28 | ok |
| 2 | fotogramma | nano_banana_pro 1k 9:16, ref v3 | protagonista sull'altana, tetti in coppi, mattino | 6e819545-ea11-44b9-b9d3-f933f22e73fb | ok |
| 7 | fotogramma | idem | protagonista in cucina col telefono | 029017a0-73c3-489a-b39d-a29aa0c50d55 | ok |
| 9 | fotogramma | idem | protagonista in camera, golden hour | 2e8026dc-216c-478a-b777-d523e4df3d08 | ok |
| 2 | clip 5 s | seedance_2_0 fast 720p, start_image | push-in lento, si gira verso camera | a4789e34-85fd-45cd-a4b5-a4e114eacd49 | ok |
| 7 | clip 4 s | idem | scorre il telefono, sorride | fcce9520-78a2-47bf-a266-9b78570695a3 | ok |
| 9 | clip 4 s | idem | sguardo in camera, cenno | b7ec576a-d38e-4a42-b8fe-6d02d65d291d | ok |

Riprese reali e asset riusati (costo zero): `materiali/coppo/…` → Video AI «Italy_s_Golden_Energy_Dawn» (hook, tetti, chiusura), «Golden_Sun,_Amber_Glow» (sole → casa); DJI 0198 Materiali Vari (coppi); test grandine DJI 0203 (impatto) e DJI 0198; posa DJI 0049, 0050, 0051.



## v2 · protagonista che parla in camera (2026-10-20)
| Scena | Tipo | Modello e parametri | Sintesi | Job id | Esito |
|---|---|---|---|---|---|
| 9 | test labiale | seedance_2_0 fast 720p 4 s, start k9 + audio_references | risintetizza la frase con un'altra voce: scartato come labiale, tenuto come movimento | 59f80479-693c-448f-ac68-d63efc5a2c03 | parziale |
| 2 | fotogramma | nano_banana_pro 1k 9:16, ref v3 | parla in camera camminando in un vicolo | 4ddd2776-f2e5-41b4-9883-f4b71657e1fb | ok |
| 6-7 | fotogramma | idem | parla in camera sull'altana, gesto verso i tetti | 77e89b66-fb46-446a-9aa6-33eaa6ef9908 | ok |
| 2 | clip 5 s | seedance_2_0 fast 720p, muta | «talking to camera» | 5c2c49d0-ce11-4e48-8e54-f683235b26fe | ok |
| 6-7 | clip 7 s | idem | idem | e925de2a-c86b-4e52-a015-c2c078f91600 | ok |
| 2, 6-7, 9 | lip-sync | ElevenLabs sync-lipsync-v3 (flow I6hxUR6yazePWRPE0Y83) | clip + pezzo esatto della voce Alfio | JCCEa8F744NPKXjbXf2X / 8fku8bO8s7iDALY3bWje / sc0KAHjrwyg8twbyln2d | ok |


## v3 · protagonista realistico, metodo del vecchio avatar (2026-10-20)
| Scena | Tipo | Modello e parametri | Job id |
|---|---|---|---|
| 2 / 6-7 / 9 | fotogrammi stile smartphone | nano_banana_pro 2k 9:16, ref v3 | 682eb781 / d087f272 / 6f3f36cd |
| 2 / 6-7 / 9 | bozze 480p | seedance_2_5 omni_reference draft, start + 2 ref + audio | e82fbd5d / 49e62196 / 55490ea1 |
| 2 / 6-7 / 9 | finali 1080p | seedance_2_5 da draft_job_id (serve ripetere prompt e media) | a07b4841 / 9ba9b769 / 5e95488c |

Nei punti in cui parla il protagonista si usa l'audio della clip (voce clonata da Alfio, labiale perfetto): scelta dell'utente. Il montaggio è in `montaggio_v3.json`, con la voce come collage di pezzi livellati a -16 LUFS.

## v4 · pelle meno «plasticosa» (2026-10-20)
- Test pelle sul primo piano: soul_2 f7362433 (cambia persona, scartato), nano_banana_2_1 4k dd6cf274 (**scelto**), kling_omni_image de56ff04 (distorce), upscale bytedance 3441cd0a (leviga, scartato).
- Ritocchi NB 2.1 4k: 4e69af6c (vicolo), 6cd13b6b (altana), bef13ac6 (foto base → `cast/protagonista/v3_realistico.png`).
- Bozze Seedance 2.5 dai ritocchi: ebf54960 / ad900bab / 0558ac4e → finali 1080p: b5a9d04b / 8879fd8c / 086b318f (`lavoro/g2.mp4`, `g67.mp4`, `g9.mp4`).
- Montaggio `montaggio_v4.json`: finitura `telefono` 6 sulle clip del protagonista e 4 sulle clip AI di contorno.
