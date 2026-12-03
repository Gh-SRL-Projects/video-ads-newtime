# CLAUDE.md · video ads New Time

## Progetto
Produzione di video ads realistiche per New Time S.p.A. e i suoi brand, per Meta (Reels, Stories, Feed), TikTok e YouTube Shorts.

Le informazioni sono divise su **cinque livelli**, più il **metodo** e i **tipi di video**:

| Livello | Cartella | Cosa contiene |
|---|---|---|
| **Azienda** | `azienda/` | New Time: regole valide per tutti i brand e i prodotti (privacy, conformità, regole creative, richieste generali del cliente) |
| **Brand** | `brand/<brand>/` | identità, tono, pronuncia, regole e feedback del singolo brand: `enersun/`, `bvs/` |
| **Prodotto** | `prodotti/<prodotto>/` | dati con fonte, regole, materiali e ads del singolo prodotto (funnel): `enersun-coppo/`, `enersun-pavimento/`, `bvs-vetrate/` |
| **Serie di video** | `prodotti/<prodotto>/serie/<serie>.md` | regole solo per un gruppo di video fatti insieme (es. «storie AI novembre 2026») |
| **Singolo video** | `ads/<ad>/brief.md`, sezione «Regole solo per questo video» | eccezioni e indicazioni solo per quel video |
| **Tipo di video** | `istruzioni/tipi-video/<tipo>/` | come si fa ogni tipo: `con-avatar/`, `senza-avatar/`, `copia-video/`, `cartone-animato/`, `infografica/` |
| **Metodo** | `istruzioni/metodo/` | flusso di lavoro, montaggio e audio, strumenti AI, stili grafici |

Brand e prodotti attivi:

| Prodotto | Brand | Cosa |
|---|---|---|
| `prodotti/enersun-coppo/` | Enersun | coppi fotovoltaici |
| `prodotti/enersun-pavimento/` | Enersun | pavimenti fotovoltaici calpestabili |
| `prodotti/bvs-vetrate/` | Belle Vetrate Scorrevoli | vetrate panoramiche per portici, terrazzi e balconi |

**Precedenza:** singolo video > serie > prodotto > brand > azienda: vince il livello più specifico. Le regole del tipo di video e del metodo si sommano.

## Altri file
| Dove | Cosa c'è |
|---|---|
| `PREFERENZE.md` | regole su impostazioni, connettori, salvataggi, crediti, librerie gratuite |
| `.env` | impostazioni (cartella asset su Drive, copia su Drive, account, destinazione). Nella repository; lo aggiorna solo Claude, chiedendo in chat i valori mancanti |
| `kit/` | script di montaggio, sottotitoli, labiale, doppiaggio, collegamento agli asset, font |
| `ads/AAAA-MM-<prodotto>-<nome>/` | una cartella per ogni ad: brief, script, prompt, montaggio |
| `memoria.md` | stato dei lavori in corso |
| `storico/diario-lavori.md` | diario completo di ottobre-novembre 2026 |
| `.claude/skills/` | comandi `/nuova-ad`, `/copia-video`, `/fotogrammi`, `/monta`, `/nuovo-prodotto`; plugin `rea-video` (smontare un video di riferimento) e `remotion` |

## A inizio sessione
1. L'hook di avvio ha già fatto `git pull`: se è fallito, risolvere prima di lavorare. Aggiornare la copia su Drive (`python3 kit/sincronizza_repo.py --esegui`).
2. Leggere `PREFERENZE.md` e il `.env` (`python3 kit/config.py`) e fare i controlli della sezione 2: cartella asset e collegamenti (`python3 kit/collega_asset.py --verifica`), connettori (Google Drive, Higgsfield, ElevenLabs), saldo. **Se manca qualcosa si chiede all'utente prima di lavorare.**
3. Leggere `memoria.md` e `azienda/README.md`.
4. Per un lavoro su un prodotto, leggere nell'ordine:
   - `brand/<brand>/README.md`;
   - `prodotti/<prodotto>/README.md`, `dati-prodotto.md` e l'eventuale `conformita.md`;
   - il file del tipo di video in `istruzioni/tipi-video/`;
   - per un video di una serie, il file della serie; per un video già esistente, il suo `brief.md`.

## Informazioni nuove: a quale livello vanno
Quando l'utente dà un'informazione nuova (regola, preferenza, feedback, dato, correzione), **si chiede se vale per tutta l'azienda, per uno specifico brand, per uno specifico prodotto, solo per questa serie di video o solo per questo video**, a meno che la risposta non sia ovvia. È ovvia per esempio con un dato tecnico di un solo prodotto, o quando l'utente lo dice. Se riguarda un tipo di video, si chiede anche se vale per tutti i tipi o solo per quello.

Dove si scrive:

| Livello | File |
|---|---|
| azienda | `azienda/README.md`, `azienda/regole-creative.md` o `azienda/conformita.md` |
| brand | `brand/<brand>/README.md` |
| prodotto | `prodotti/<prodotto>/README.md`; i dati in `dati-prodotto.md`, con fonte e data |
| serie di video | `prodotti/<prodotto>/serie/<serie>.md` (si crea da `prodotti/_modello/serie-modello.md`) |
| singolo video | `ads/<ad>/brief.md`, sezione «Regole solo per questo video» |
| tipo di video | `istruzioni/tipi-video/<tipo>/` |
| metodo | `istruzioni/metodo/` |

Ogni informazione si scrive **una volta sola**, al livello giusto: gli altri file rimandano lì. Si annota anche in `memoria.md`.

## Regole di lavoro
- Lingua: italiano.
- **Prima il testo, poi le immagini.** Ordine:
  1. script;
  2. tabella *tempo | voce | scena | fonte | testo a schermo*;
  3. un fotogramma per ogni scena, controllato per gli errori visivi;
  4. solo dopo si generano le clip.
  Dettagli in `istruzioni/metodo/flusso-di-lavoro.md`.
- **L'utente approva solo le spese grosse:** prima di un lotto sopra i 50 crediti (di solito le clip) si mostrano fotogrammi, costo e saldo e si aspetta l'ok. Il resto Claude lo fa da solo e lo mostra a cose fatte (`PREFERENZE.md`, sezione 5).
- **Mai inventare dati di prodotto** (potenza, rendimento, risparmio, garanzie, incentivi): si usano solo quelli in `prodotti/<prodotto>/dati-prodotto.md`, con la loro fonte.
- Se una nuova informazione contraddice una regola già scritta:
  1. avvisare l'utente, mostrando la vecchia e la nuova;
  2. sovrascrivere solo dopo la conferma. Mai versioni contraddittorie.
- **Asset:** tutto il materiale pesante sta nella cartella asset su Drive, divisa in `comuni/`, `brand/<brand>/` e `prodotti/<prodotto>/` (vedi `PREFERENZE.md`, sezione 3). Nel progetto ci sono solo collegamenti.
- **Se manca un programma necessario, si chiede all'utente il permesso di installarlo e poi lo installa Claude** (`PREFERENZE.md`, sezione 2, punto 4).
- **Pull da GitHub e copia del progetto su Drive sono automatici:** a inizio sessione (l'hook fa il pull), dopo ogni generazione di video, quando l'utente aggiunge asset o quando cambiano le istruzioni si aggiorna la copia su Drive senza chiedere (`PREFERENZE.md`, sezione 6; `python3 kit/sincronizza_repo.py --esegui`).
- Aggiornare `memoria.md` con decisioni, stato dei lavori e crediti usati.
