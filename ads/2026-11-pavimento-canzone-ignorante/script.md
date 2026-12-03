# Script · Pavimento «ignorante» sulla canzone «Calpesta il sole» v2.1 (versione J)

**Versione 2 (2026-11-18).** Rimontata dopo la nota dell'utente: «quello che viene detto nella canzone non corrisponde a quello che si vede». Ora ogni riga cantata ha la sua immagine. La v1 è in `video/v1/`.

**Versione 2.1 (2026-11-18).** Nota dell'utente: «sincronizza bene i sottotitoli con la canzone». I tempi delle parole della v2 venivano da Whisper sul mix e sbagliavano fino a 3,3 s. Esempi: «Calpesta» risultava a 19,5 s ma si canta a 21,05 s; «Si posa come un pavimento» risultava a 38,1 s ma si canta a 41,4 s. Nuovi tempi in `materiali/musica/canzoni-pavimento/parole_J_voce.csv`, ricavati così:
1. voce isolata con Demucs;
2. Whisper con DTW;
3. attacco di ogni parola controllato sullo spettro.

Sono stati riallineati alla voce sia i sottotitoli sia tagli, pop-up ed effetti. La v2 è in `video/v2/`.

- **Audio:** canzone J (`materiali/musica/canzoni-pavimento/ad-cantata_v2-prodotto_J.mp3`, 60 s, 128 BPM) + effetti sonori CC0. I passi sono CC0 e stanno in `materiali/sfx-extra/`.
- **Struttura della canzone:**
  - a 20,85 s la musica si ferma e «Cal-» parte a cappella a 21,05 s;
  - il drop è a 21,55 s;
  - tra 38,6 e 41,35 s c'è uno stacco solo strumentale.
- **Riprese:**
  - **Prodotto:** solo materiale del cliente (Drive «Materiale Enersun Pavimento», copia in `materiali/pavimento/`).
  - **Prima strofa:** i pavimenti normali, dove «la luce va persa», sono clip di repertorio Freepik/Magnific in `materiali/stock-pavimento/`, con le licenze in `CREDITI.md`.
  - Mai pannelli o pavimenti fotovoltaici da repertorio.
  - **Nessuna persona.**
- **Grafiche:**
  - pop-up e timbri disegnati con Pillow;
  - schema animato Sole → Pavimento → Casa fatto con un kit di animazione HTML esterno, non incluso nel progetto (`motion/flusso-energia.html`). Il MOV già esportato è nella cartella asset.
- **Sottotitoli:** il testo cantato, in basso, tranne dove la stessa parola è già a schermo.
- **Dati a schermo** (fonte: script del cliente, in `prodotti/enersun-pavimento/dati-prodotto.md`):
  - vetro temprato 1 cm;
  - celle fotovoltaiche integrate;
  - calpestabile e carrabile;
  - grandine fino a 7 cm (v2.2: prima 10 cm, corretto su indicazione dell'utente del 19/11);
  - terrazzi, giardini, cortili;
  - si posa come un pavimento, senza toccare il tetto.

| # | Tempo | Canzone | Scena | Testo a schermo ed effetti |
|---|---|---|---|---|
| 1 | 0,0-3,4 | Hai un terrazzo pieno di sole, | terrazzo in legno al tramonto (repertorio) | solo sottotitoli |
| 2 | 3,4-4,1 | un giardino, | giardino con prato e fiori (repertorio) | solo sottotitoli |
| 3 | 4,1-7,2 | un cortile davanti a casa. | cortile con lastre grigie (repertorio) | solo sottotitoli |
| 4 | 7,2-9,0 | Ci passi ogni giorno, | la camera avanza su un vialetto di cotto al sole (repertorio) | solo sottotitoli |
| 5 | 9,0-11,0 | ci stendi i panni, | panni stesi su una ringhiera (repertorio) | solo sottotitoli |
| 6 | 11,0-12,9 | e tutta la luce | sole tra gli alberi (Forlì, senza prodotto) | solo sottotitoli |
| 7 | 12,9-15,2 | va persa per terra. E se quel… | sole su piastrelle normali di un balcone (repertorio) | timbro rosso «LUCE SPRECATA?» |
| 8 | 15,2-21,55 | …pavimento facesse energia per te? (pausa) «Cal-» | su «pavimento» lampo bianco: le piastrelle diventano il pavimento fotovoltaico (macro Luccarini, poi il drone sale); una linea di luce gialla lo percorre | pop-up «⚡ Energia?» su «energia» (18,1 s) |
| 9 | 21,55-24,8 | …pesta il sole! | cucciolo sul pavimento (cliente) | sul drop: flash, esplosione e «BOOM!» |
| 10 | 24,8-29,2 | Pavimento fotovoltaico Enersan | terrazzo Melandri | titolone «PAVIMENTO FOTOVOLTAICO ENERSUN» con raggiera |
| 11 | 29,2-30,4 | Le piastrelle | piastrella esplosa negli strati (render del cliente) | «Vetro temprato 1 cm» |
| 12 | 30,4-33,0 | prendono la luce | sole che si riflette sul pavimento (Forlì) | tre raggi di sole che scendono nelle piastrelle + «Celle fotovoltaiche integrate» |
| 13 | 33,0-36,0 | e la portano in casa tua. | casa con il pavimento in giardino (Luccarini) | schema animato Sole → Pavimento → Casa; il nodo «Casa» compare su «casa» (35,0 s) |
| 14 | 36,0-38,55 | Calpesta il sole! | auto sul pavimento (cliente) | timbro «CALPESTABILE E CARRABILE» |
| 15 | 38,55-41,3 | (stacco strumentale) | Melandri prima (massetto) | «Prima» |
| 16 | 41,3-43,3 | Si posa come un pavimento, | Melandri dopo | «Dopo ✓» |
| 17 | 43,3-45,6 | e sul tetto non metti mano. | drone Luccarini: tetto in alto, pavimento in giardino | cerchio rosso ✗ sul tetto su «tetto» (segue il drone); cerchio verde ✓ sul pavimento e «🏠 Il tetto non si tocca» su «non» |
| 18 | 45,6-47,95 | Calpesta il sole! | ripresa radente sul pavimento (Zola Predosa) | passi in controtempo, timbro «GRANDINE FINO A 7 CM» |
| 19 | 47,95-50,3 | Vuoi sapere se è adatto a te? | tre stacchi del cliente: terrazzo (Faenza), giardino (Forlì), cortile (Zola Predosa) | «✓ Terrazzi», «✓ Giardini», «✓ Cortili», uno per stacco |
| 20 | 50,3-60,0 | Clicca su «Scopri di più», la consulenza è gratuita! Calpesta il sole! | terrazzo Corazza nel sole | chiusura: logo con raggiera, un cursore clicca «Scopri di più» su «scopri» (51,1 s), «Consulenza gratuita» compare su «consulenza» (52,1 s); scritta finale «CALPESTA IL SOLE!» su «Calpesta» (54,8 s) |
