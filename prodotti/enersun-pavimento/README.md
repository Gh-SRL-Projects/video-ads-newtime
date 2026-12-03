# Prodotto: pavimento fotovoltaico Enersun

Pavimento fotovoltaico calpestabile (e carrabile) per giardini, terrazzi e cortili: piastrelle in vetro temprato con celle fotovoltaiche, posate come un pavimento da esterno, senza toccare il tetto.

## File del prodotto
- `dati-prodotto.md`: **unica fonte** dei dati, presi dagli script del cliente (2ª e 3ª tranche):
  - vetro temprato 1 cm;
  - **grandine fino a 7 cm** (non 10: correzione dell'utente);
  - calpestabile e carrabile;
  - su misura, colore personalizzabile.
- Brand: `brand/enersun/README.md`. Conformità: `azienda/conformita.md`.
- Materiali in `materiali/pavimento/` (27 clip senza persone, circa 2,2 GB), con questi prefissi:

  | Prefisso | Contenuto |
  |---|---|
  | TER | terrazzi |
  | GIA | giardini |
  | VIA | vialetti |
  | GRA | grandine |
  | RES | resistenza |
  | CAL | calpestabilità e macchina |
  | REN | render |

  La cartella originale del cliente si chiama «Materiale Enersun Pavimento».

## Regole del funnel
1. **Il prodotto solo dalle riprese del cliente.** Mai pannelli o pavimenti presi dal repertorio. Il repertorio gratuito si usa solo per pavimenti normali, panni, sole (`materiali/stock-pavimento/`).
2. **Pavimento pulito, asciutto e senza foglie.** Grandine solo nei fotogrammi in cui cade davvero.
3. **Mai far intendere che i passi producano energia.**
4. **Bollette e risparmio, punto aperto:**
   - il 16/11 si è deciso «niente bollette o risparmio, non c'è fonte»;
   - gli script del cliente però dicono «ridurre il peso delle bollette» e «detrai il 50% fino a fine anno».
   Finché non c'è conferma con una fonte, restano fuori. Il 50% richiede comunque norma e data di validità verificate.
5. **Pronuncia del brand:** vedi `brand/enersun/README.md`. Nelle canzoni si scartano le versioni in cui si sente «Enel Sun».
6. **Non usare:** «Severe hail storm Colorado» (materiale di terzi) e «Matteo Gentili x Avatar» (persona reale).

## Clip
**Con persone, da non usare:**
- GRA_grandine (gambe);
- RES_vaso e RES_resistenza2 (braccio);
- CAL_1 e CAL_4 (piedi);
- TER_Corazza_drone (operai);
- TER_Carpani a circa 10 s (una persona in basso);
- TER_Corazza2 da 94 s: pannelli tradizionali su un tetto, da evitare.

**Buone, con i tempi verificati sui fotogrammi:**

| Clip | Tempi (s) | Cosa si vede |
|---|---|---|
| GIA_Luccarini | 0-12 | macro blu del prodotto |
| GIA_Luccarini | 20-28 | casa e pavimento |
| GIA_Luccarini | 80,5-84 | drone: tetto rosso in alto a destra, pavimento in giardino al centro |
| GIA_Forli | 18-20 | solo sole fra gli alberi |
| GIA_Forli | 22-23,5 | pavimento col sole |
| GIA_Forli | 25-27 | piastrelle del prodotto |
| GIA_Forli | 27-29 | vialetto in mattoni **senza** prodotto |
| GIA_Forli | 30-32,5 | riflesso del sole sul pavimento |
| TER_Faenza | 2,7-5 | pergolato e pavimento |
| TER_Melandri | 9 e 18 | terrazzo «prima», senza prodotto |
| TER_Melandri | 27 | dall'alto |
| TER_Melandri | 63 | piante e riflessi |
| TER_Melandri | 83-88 | fioriere e alberi riflessi nelle piastrelle |
| TER_Melandri | 90-106 | drone dall'alto (in basso auto parcheggiate) |
| TER_Gallesi | | tetti storici |
| VIA_ZolaPredosa | 0-3 | cortile con striscia di pavimento; bici da bambino in basso, si toglie con `punch` 1,2 |
| VIA_ZolaPredosa | 53-56 | radente sul pavimento bagnato |
| VIA_Vialetto2 | | test del vaso che si rompe |
| GRA_dettaglio4 | 0,5 | la grandine cade |
| RES_dettaglio | 0,7 | il vaso si frantuma |
| RES_DJI | 2,1 | impatto |
| CAL_2 | | auto (clip AI del cliente) |
| CAL_3 | | cucciolo (clip AI del cliente) |

## Tipi di video fatti
- **Senza avatar, con canzone:** `istruzioni/tipi-video/senza-avatar/canzoni.md`. Testi e tempi in `materiali/musica/canzoni-pavimento/`.
- **Stile «ignorante» e «boomer»:** `istruzioni/tipi-video/senza-avatar/stile-ignorante.md`.

## Serie di video
Regole e decisioni che valgono solo per un gruppo di video:
- `serie/canzoni-2026-11.md`

## Ads fatte
| Cartella | Contenuto |
|---|---|
| `ads/2026-11-pavimento-canzone-ignorante` | canzone «Calpesta il sole» (versione J), pop-up con i dati |
| `ads/2026-11-pavimento-rap-luce` | canzone rap-rock «La luce che calpesti» (versione R), stile «boomer» (v1 «cinema» archiviata) |

## Da chiedere al cliente
- Conferma di «consulenza gratuita» nella CTA, del nome «Pavimento Fotovoltaico Enersun» e dell'uso «terrazzo».
- Fonte per bollette e risparmio; norma e data del 50%.
- Scheda tecnica: potenza, certificazioni, garanzie.
