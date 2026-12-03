# Prompt e generazioni · [nome ad]

Tenere traccia di ogni generazione: serve per riusare gli asset e per sapere quanto si è speso.

| Scena | Tipo | Modello e parametri | Prompt (sintesi) | Job id | Esito | Crediti |
|---|---|---|---|---|---|---|
| 1 | fotogramma | nano_banana_pro 1k 9:16 | | | | 2 |
| 1 | clip | seedance_2_0 fast 720p 5 s | | | | 12,5 |

**Saldo prima:** · **Saldo dopo:** · **Totale speso:**

## Fotogrammi (03/12/2026)
Nano Banana Pro 1k, 9:16 (Higgsfield lo registra come `nano_banana_2`). Riferimenti di Sergio caricati: `riferimento_1.jpg` → `04cf6062-89fd-4d9b-8dec-7ac2c0fcb07a`, `riferimento_2.jpg` → `4fef0e9d-3279-43ab-8f10-54794a0c9d2d`.

| Scena | File | Job id | Prompt (sintesi) |
|---|---|---|---|
| 1 | `lavoro/fotogrammi/S1.png` | a0ea182a-bfdb-48c9-b19a-3972b556df99 | Sergio su un'altana di legno sopra i tetti in coppi, mezza figura, parla con la mano aperta |
| 2 | `lavoro/fotogrammi/B1.png` | c57a8ff3-faed-4131-857e-58a66c23567d | drone a 45° sui tetti in coppi, un solo tetto con un grande impianto a pannelli blu tradizionali |
| 3 | `lavoro/fotogrammi/S2.png` | e81139be-aa8d-47ce-bb29-fd485d8beca2 | Sergio nel cortile di un palazzo, loggia in mattoni, pozzo, limoni in vaso, fa un passo verso la camera |
| 7 | `lavoro/fotogrammi/S3.png` | c6f89f13-0c69-44b9-94a9-d893036b0a0d | Sergio sulle mura merlate al tramonto, figura quasi intera, indica in basso |

Controllo errori visivi: mani (5 dita, nessuna compenetrazione), microfono, impianto appoggiato sul tetto, nessuna scritta: tutti a posto. Circa 8 crediti (saldo prima: 6.751).

## Clip (03/12/2026)
Seedance 2.5, `omni_reference`, 720p, 9:16. `start_image` = fotogramma approvato, `image_references` = riferimenti di Sergio, `audio_references` = pezzo della voce V6 (da `htdemucs/V6/vocals.wav`, tagliato nei silenzi): rif_S1 0-6,42 s `d0b8cf55-bd12-4727-a1e3-c7680edf534a`, rif_S2 15,48-20,10 s `8a97d885-5d16-4a7f-bf78-a5b079a46117`, rif_S3 42,24-46,94 s `f60572ac-d690-4995-9a20-42f4f326e0d1`.

| Scena | File | Job id | Durata | Controllo |
|---|---|---|---|---|
| 1 | `lavoro/clip/S1.mp4` | 9ba587b4 | 7 s | ok; labiale buono (al montaggio si usa la voce V6) |
| 2 | `lavoro/clip/B1.mp4` | 3785643d | 10 s | ok |
| 3 | `lavoro/clip/S2.mp4` | 4aabdf70 | 5 s | ok; si avvicina alla camera nel cortile, mani a posto |
| 7 | `lavoro/clip/S3.mp4` | 4ddd8195 | 6 s | ok; arriva da lontano e finisce in mezza figura frontale |

**Saldo prima:** 6.751,54 · **Saldo dopo:** 6.547,54 · **Totale speso (fotogrammi + clip):** 204 crediti.
