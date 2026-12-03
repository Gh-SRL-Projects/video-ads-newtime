# Prompt e generazioni · [nome ad]

Tenere traccia di ogni generazione: serve per riusare gli asset e per sapere quanto si è speso.

| Scena | Tipo | Modello e parametri | Prompt (sintesi) | Job id | Esito | Crediti |
|---|---|---|---|---|---|---|
| 1 | fotogramma | nano_banana_pro 1k 9:16 | | | | 2 |
| 1 | clip | seedance_2_0 fast 720p 5 s | | | | 12,5 |

**Saldo prima:** · **Saldo dopo:** · **Totale speso:**

## Prove di stile (03/12/2026)
Nano Banana Pro 1k (`nano_banana_2`), 9:16, 1,5 crediti l'una. Stessa scena 1 (Ottavio sul terrazzo), tre stili: A 3D da film d'animazione (job 517ccc2a, **scelto**), B 2D piatto (8b47a8b9), C acquerello (1f25b0ae). File in `lavoro/fotogrammi/stile/`.

## Fotogrammi (03/12/2026)
Nano Banana Pro 1k, 9:16, riferimento = prova A (`image_references`), 1,5 crediti l'uno (7,5 in tutto). F1 = prova A. F2 cucina con fogli e timbri (a3647030), F3 pannelli sul tetto e gatto (aec93ba7), F4 tetto libero e nuvoletta (15e626f1), F7 poltrona e sacco che vola (56cd2d4d), F8 occhiolino e dito in basso (f3e0fd7a). Controllati: mani a 5 dita, nessuna scritta, nessun pannello con marchio, nessuna compenetrazione.

## Voce narrante (03/12/2026)
`text2speech_v2`/ElevenLabs, 1,95 crediti l'una. «Caspian» (155f152d) 71,8 s, troppo lenta, scartata (`voce/caspian_lenta.mp3`). «Orion» `ed69c516-92d2-4b30-a967-617737a342e5` (df2960ce) 48,9 s, **scelta** (`voce/orion.mp3`). «Gideon» (4e903be1) 53,9 s, di riserva.

## Clip (03/12/2026)
Seedance 2.5 `omni_reference`, 720p, 9:16, `start_image` = fotogramma; 7 crediti al secondo, 33 s = 231 crediti (ok dell'utente).

| Scena | Durata | Job id |
|---|---|---|
| 1 | 4 s | a346f2e2-d210-4500-a523-574301f410f4 |
| 2 | 4 s | a4007822-dec2-4b41-bd65-c13989e73ace |
| 3 | 8 s | b9b49f3a-eece-496f-932e-31aaae65cada |
| 4 | 5 s | 5d2bafa2-f5f2-4c15-94f5-ddbf324660fc |
| 7 | 7 s | 1eb4ebcd-ae1c-42c9-bb96-8c172d0f551b |
| 8 | 5 s | f084a781-4c41-45b8-af8c-215270b9bb89 |
- Scena 4 e scena 1: la prima prova è stata bloccata dal filtro di Higgsfield (falso positivo, «nsfw»); rifatte con prompt più semplici: scena 4 job 7d8bb04f-9bcd-4b38-9673-6012d6944087, scena 1 job 75991373-6f77-4ee3-8e79-0a3216a50bb1. Clip in `lavoro/clip/C1-C8.mp4`, tutte controllate (mani, compenetrazioni, scritte).
