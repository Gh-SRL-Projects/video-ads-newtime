# Infografica e motion graphics

**Stato: da definire.** Video fatto di grafiche animate: dati, schemi, icone, testi in movimento, eventualmente sopra le riprese del prodotto.

## Cosa esiste già nel kit
- `kit/elementi_grafici.py`:
  - `sezione` (spaccato del prodotto con etichette a tempo);
  - `flusso` (SOLE → CELLA → CASA con impulsi);
  - `barra`, `cerchio`, `titolo`, `chiusura`.
- Scena animata HTML con trasparenza: esempio in `ads/2026-11-pavimento-canzone-ignorante/motion/flusso-energia.html` (Sole → Pavimento → Casa), esportata in MOV con trasparenza e sovrapposta con `sovrapposizioni` di `monta_locale.py`. Quella scena usa una libreria di animazione esterna che non è inclusa nel progetto: il MOV già esportato è negli asset; per scene nuove si usa la skill `remotion-motion-graphics`.
- Skill del progetto `remotion-motion-graphics` (in `.claude/skills/`) per animazioni fatte con il codice.
- Stile «tavola tecnica» in `istruzioni/metodo/stili-grafici.md`.

## Punti fermi
- **Ogni numero mostrato viene da `dati-prodotto.md`,** con la sua condizione («fino a», «nei casi previsti»).
- Testi centrati, dritti, leggibili; comparsa morbida (vedi `azienda/regole-creative.md`).

## Da decidere alla prima ad (chiedere all'utente)
- Solo grafica o grafica sopra riprese.
- Voce fuori campo o solo musica.
- Palette e font del brand.
