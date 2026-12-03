---
name: nuovo-prodotto
description: Crea un nuovo prodotto (funnel) nel progetto video ads New Time, ed eventualmente un nuovo brand, separati dagli altri, con dati, regole e asset. Da usare quando arriva un prodotto o un brand nuovo da pubblicizzare.
---

# Nuovo prodotto (e brand)

Segui `prodotti/_modello/README.md`. In sintesi:

## 1. Raccolta
Chiedi all'utente, se non l'ha già detto:
- nome del brand e del prodotto;
- brief o documenti del cliente (Google Doc, PDF, cartella Drive): leggili con il connettore Google Drive;
- riprese, foto, logo e script del cliente;
- claim ammessi e vietati, persone o volti da non usare, regole del DPO. Per ogni regola chiedi se vale per tutta l'azienda, per il brand o solo per il prodotto, e scrivila al livello giusto;
- tipo di video previsto;
- budget di crediti;
- dove consegnare.

Se il connettore Google Drive non è collegato, chiedi l'account e di collegarlo.

## 2. Cartelle e file
1. `prodotti/<brand>-<prodotto>/`, con:
   - `README.md`, seguendo la struttura del modello;
   - `dati-prodotto.md`, seguendo lo schema del modello. **Ogni dato con fonte e data**: niente dati inventati, i campi che non si sanno restano vuoti e vanno in «Da chiedere al cliente»;
   - `conformita.md`, solo se ci sono regole in più.
2. Brand nuovo: `brand/<brand>/README.md` (identità, tono, pronuncia, regole e feedback del brand, sul modello di `brand/bvs/README.md`) e `brand/<brand>/brand.json` (da `brand/_modello-brand.json`). Logo e foto vanno nella cartella asset `brand/<brand>/`, collegati con `kit/asset.json`. Aggiungi il brand alla tabella di `azienda/README.md`.
3. Materiali: nella cartella asset, in `prodotti/<prodotto>/` (asset del prodotto) e `brand/<brand>/` (asset del brand); vedi `PREFERENZE.md`, sezione 3. Annota l'inventario nel README del prodotto: clip buone, clip con persone da evitare, tempi utili.
4. Aggiungi il prodotto:
   - a `kit/asset.json` (sezioni `funnel` e `collegamenti`), poi lancia `python3 kit/collega_asset.py`;
   - alla tabella di `CLAUDE.md`.

## 3. Verifica
1. Mostra all'utente i README (brand e prodotto) e il `dati-prodotto.md`, e aspetta la conferma.
2. Annota in `memoria.md` la creazione del prodotto e i punti aperti col cliente.
3. Aggiorna la copia del progetto su Drive senza chiedere (`PREFERENZE.md`, sezione 6: `python3 kit/sincronizza_repo.py --esegui`).
4. Proponi `/nuova-ad` per la prima ad.
