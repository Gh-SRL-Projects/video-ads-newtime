# Prodotto: vetrate panoramiche BVS

Vetrate panoramiche amovibili per chiudere portici, terrazzi e balconi. Brand separato dal solare, sempre di New Time S.p.A.

## File del prodotto
- `dati-prodotto.md`: **unica fonte** dei dati e dei claim (brief generale del cliente e documento «BVS: storie con AI»).
- `conformita.md`: regole in più del funnel. Prevalgono su quelle generali.
- Brand (identità, logo, colori, tono, narratore, sottotitoli sempre): `brand/bvs/README.md`.

## Regole principali (dettaglio in `conformita.md`)
1. **Vetrate, portici chiusi, installazioni e fabbrica solo dalle riprese vere del cliente**, mai generati con l'AI. L'AI solo per le scene con persone. Dentro un portico chiuso si parte da un fotogramma vero.
2. **Personaggi inventati, solo da testo.** Mai i volti dei video di riferimento del cliente.
3. **Claim:**
   - «fino al 33%» di risparmio sul riscaldamento;
   - «senza permessi **nei casi previsti**»;
   - mai «isolato» o «isolamento»: si dice «protetto da pioggia, vento e freddo»;
   - «ambiente in più», mai «stanza in più».
4. **Sottotitoli sempre,** su ogni parola: anche sotto le scritte, sul cartello finale e nelle frasi di una parola (`min_parole=1`).
5. **Narratore** ElevenLabs `eleven_v4`, mai accelerato.
6. **Sconto del 40% e detrazioni:** non si usano.

## Tipo di video
**Storie con personaggi** (micro-film, riferimento del cliente «rif-B, Uomo Moderno»): `istruzioni/tipi-video/con-avatar/storie-con-personaggi.md`. Personaggi e voci in `istruzioni/tipi-video/con-avatar/personaggi.md`.

## Riprese del cliente (`materiali-bvs/`)
| File | Contenuto |
|---|---|
| `prima-dopo_zaramella.mp4` | 8 s, 16:9 |
| `timelapse_ciani_9x16.mp4` | 50 s, installazione da portico aperto a chiuso |
| `timelapse_parmigiani_9x16.mp4` | 54 s; cartelli col logo all'inizio (fino a circa 4-5 s) e alla fine |
| `installazione_polverelli_osmo_9x16.mp4` | 157 s, interno di un portico chiuso: travi, mattoni, calcetto, fuori nebbia |
| `installazione_polverelli_drone_9x16.mp4` | 128 s, villa nella nebbia di novembre |
| `fabbrica_budrio_9x16.mp4` | 299 s: aereo a 0 s, vetro sulla linea **a 22 s** (a 16 s c'è ancora la vista aerea), operaio di spalle a 66 s |

## Serie di video
Regole e decisioni che valgono solo per un gruppo di video:
- `serie/storie-ai-2026-11.md`

## Ads fatte
| Cartella | Contenuto |
|---|---|
| `ads/2026-11-bvs-poco-spazio` | storia 1 «Poco spazio in casa», 49,7 s, solo dialogo |
| `ads/2026-11-bvs-portico-sprecato` | storia 2 «Un portico sprecato ogni inverno», 57,6 s, con il protagonista narratore fuori campo |

**Cartello finale:**
- blu notte, logo bianco;
- 3 punti: oltre 30.000 famiglie, fabbrica dedicata, su misura;
- pulsante «Richiedi il preventivo gratuito»;
- sfondo: video dell'installazione sfocato.

**Due scritte:** «Fino al 33% di risparmio sul riscaldamento» e «Installate in una giornata».

## Da chiedere al cliente
- Logo vettoriale o bianco ufficiale.
- URL della landing del preventivo.
- Formati e durata definitivi: il loro riferimento è un film di 5'30"; noi facciamo 45-60 s.
- Numero esatto di recensioni su Trustpilot (per ora si dice «migliaia»).
