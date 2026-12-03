# Come creare un prodotto (funnel) nuovo

Un prodotto (funnel) ha i suoi dati, le sue regole e i suoi asset, nella sua cartella in `prodotti/`, separata dalle altre. Le regole che valgono per tutto il brand vanno in `brand/<brand>/README.md`, quelle per tutta l'azienda in `azienda/README.md`. Si scrive solo quello che è specifico del prodotto.

## Passi
1. **Nome della cartella:** `prodotti/<brand>-<prodotto>/`, per esempio `prodotti/enersun-batteria/`.
2. **Copiare i file del modello:**
   - `README.md`, da riscrivere con la struttura qui sotto;
   - `dati-prodotto.md`, con lo schema qui sotto;
   - `conformita.md`, solo se il funnel ha regole in più.
3. **Brand:**
   - se il brand è nuovo, creare `brand/<brand>/README.md` (identità, tono, pronuncia, regole e feedback del brand) e `brand.json` (copiato da `brand/_modello-brand.json`); logo e foto nella cartella asset `brand/<brand>/`; aggiungere il brand alla tabella di `azienda/README.md`;
   - se il brand c'è già (es. Enersun), si usa il suo.
4. **Asset del funnel:** nella cartella asset, in `prodotti/<prodotto>/`, con sottocartelle come `riprese-cliente/`, `personaggi/`, `repertorio/`. Gli asset del brand vanno in `brand/<brand>/`. Si annota l'inventario nel README del funnel.
5. **Collegamenti:** in `kit/asset.json` si aggiunge:
   - il funnel in `funnel` (la chiave è una parola che compare nel nome delle cartelle delle ads);
   - le righe in `collegamenti` (per esempio `"materiali/<prodotto>": "prodotti/<prodotto>/riprese-cliente"`).
   Poi si lancia `python3 kit/collega_asset.py`.
6. **Ads:** cartelle `ads/AAAA-MM-<prodotto>-<nome>/`. I gruppi di video fatti insieme hanno un file in `prodotti/<prodotto>/serie/` (modello: `serie-modello.md`).
7. **Elenco:** aggiungere il prodotto alla tabella di `CLAUDE.md`.

## Struttura del README del funnel
- Cosa vende, in una riga.
- File del funnel e del brand.
- Regole del funnel: claim ammessi e vietati, cosa si può generare con l'AI e cosa solo dalle riprese vere, pronuncia del brand.
- Tipo o tipi di video, con il rimando a `istruzioni/tipi-video/`.
- Materiali del cliente: clip buone e da evitare, con i tempi.
- Ads fatte.
- Da chiedere al cliente.

## Schema di `dati-prodotto.md`
```
# <Prodotto> · dati e claim usabili
> Unica fonte dei dati. Ogni dato ha fonte e data. Un dato che non è qui non si usa.

## Prodotto
| Voce | Valore | Fonte e data |

## Claim
| Claim | Condizione / nota obbligatoria | Fonte |

## Incentivi e detrazioni
| Incentivo | Valido fino a | Norma / fonte | Verificato il |
```

## Prima di cominciare le ads
Chiedere all'utente:
- i materiali del cliente (riprese, foto, script, brief);
- il tipo di video;
- il budget di crediti;
- dove consegnare.
