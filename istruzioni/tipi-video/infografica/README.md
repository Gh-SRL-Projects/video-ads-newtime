# Infografica e motion graphics

**Stato: prima ad fatta** (`ads/2026-12-coppo-infografica-s3`, 03/12/2026). Le regole sotto vengono da quella ad; si aggiornano con le prossime.

Video fatto di grafiche animate: dati, schemi, icone, testi in movimento, alternati alle riprese del prodotto.

## Punti fermi
- **Ogni numero mostrato viene da `dati-prodotto.md`,** con la sua condizione («fino a», «nei casi previsti»).
- **Il prodotto vero non si genera.** Negli schemi è disegnato a linee, come in una tavola tecnica (è un diagramma, non un'immagine del prodotto); dove si vede il prodotto vero si usano le scene 3D dal render del brand e le riprese del cliente.
- Testi centrati, dritti, leggibili; comparsa morbida (vedi `azienda/regole-creative.md`).
- Claim senza fonte solo a voce e nei sottotitoli, mai nelle etichette degli schemi.

## Cosa c'è nel kit
- `kit/elementi_grafici.py`, stile «infografica blueprint»:
  - `tavola` (cornice con tacche e cartiglio «TAV. 01» + titolo);
  - `skyline` (centro storico a linee che si disegna, segnaposto che cade su un tetto);
  - `confronto` (due coppi uguali affiancati con «=»);
  - `strati` (spaccato del coppo: gli strati scendono uno alla volta con l'etichetta, il sole accende la cella, impulsi fino alla scatola di giunzione);
  - già prima: `sezione` (tetto con il pannello che sporge), `flusso` (SOLE → CELLA → CASA), `titolo`, `barrato`, `chiusura`.
- `kit/fondo_blueprint.py`: fondo blu da disegno tecnico con quadrettatura che scorre piano (MP4 1080x1920, il 4:5 lo ritaglia). Le scene grafiche sono tagli su questo fondo con gli elementi sopra.
- Scena animata HTML con trasparenza: esempio in `ads/2026-11-pavimento-canzone-ignorante/motion/flusso-energia.html`; per scene nuove con il codice c'è la skill `remotion-motion-graphics` (Remotion non è installato: con Pillow si è fatto tutto).

## Come si fa (prima ad, dicembre 2026)
- **Grafica e riprese alternate:** circa metà del video sono tavole grafiche (5 tavole numerate), l'altra metà scene 3D dal render e riprese vere della posa. Le tavole entrano con uno scorrimento laterale, le scene vere con un lampo o una dissolvenza.
- **Voce:** quella già registrata del presentatore (Sergio V3, solo la traccia della voce separata con Demucs), con musica nuova: zero crediti. Una voce narrante nuova costa circa 2 crediti.
- **Font e colori:** Oswald per etichette, titoli e sottotitoli; bianco e arancio Enersun su blu notte.
- **Sottotitoli:** tolti solo dove le stesse parole sono scritte a schermo (titolo del prodotto, «pannelli tradizionali», «coppo in cotto»).
- **Costruttore:** `kit/costruisci_infografica_s3.py` (si parte da lì per la prossima).
- **Costo della prima ad:** 0 crediti.
