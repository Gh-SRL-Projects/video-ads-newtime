# B-roll e render 3D

Voce fuori campo (o voce di un finale esistente) su riprese vere, render del prodotto e scene generate su fondo neutro, per un effetto «tech».

## Render del prodotto
- **Il render del brand non si incolla sul video:** si usa come riferimento per **generare scene nuove** con Seedance 2.5. Esempi del coppo:
  - R1: il coppo si solleva dal tetto e si apre negli strati;
  - R2: gli strati sospesi sopra il centro storico, il sole accende la cella, l'energia scende in casa;
  - R3: il coppo si ricompone e si posa tra gli altri.
- **Su fondo grafite** (effetto tech):
  - T1: prodotto con lama di luce (T1r è la stessa clip al contrario, per la chiusura);
  - T2: strati esplosi;
  - T3: il sole accende la cella e l'energia corre lungo il cavo, con il prodotto semitrasparente («visto da dentro»).
- **Flusso di energia:** E1 (prodotto → casa, luci che si accendono), E2 (tetto al tramonto).
- La composizione del prodotto (strati, materiali) si prende da `prodotti/<prodotto>/dati-prodotto.md`, con il render come fonte.
- Prima delle clip, i fotogrammi di partenza si controllano e si mostrano all'utente con la richiesta di ok sul costo.

## Schemi
- Elementi `sezione` e `flusso` in `kit/elementi_grafici.py`, in stile tavola tecnica.
- Mentre lo schema mostra le parole, i sottotitoli si tolgono (campo `testo` dell'elemento).

## Esempio
`kit/costruisci_broll4.py` → `ads/2026-10-coppo-broll-script4/`, 43,6 s, sulla voce del copione 4.
