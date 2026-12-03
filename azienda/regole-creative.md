# Regole creative delle video ads

Si rileggono **prima di ogni script** e si ripassano punto per punto prima della consegna.

## 1. Struttura e ritmo
1. **Un'ad, un'idea.** Un solo problema, una sola promessa, una sola CTA. Mai i due prodotti nella stessa ad, salvo ad di brand dichiarata.
2. **Hook nei primi 2 secondi:** un'immagine che ferma lo scroll (un tetto storico che produce energia, un terrazzo su cui si cammina e che si accende) e una frase che apre una domanda. Niente logo o nome del brand nei primi 3 secondi.
3. **Schema base:** hook → problema o desiderio → prodotto in azione → prova (un dato verificato, una persona reale, una dimostrazione) → CTA.
4. **Arrivare dritti al punto.** Niente salti logici o temporali, niente parentesi. Se una scena non serve alla promessa, si toglie.
5. **Ritmo:** un cambio di inquadratura ogni 1,5-3 secondi.
6. **Durate:** 15 s (formato principale), 6 s (bumper con solo hook e prodotto), 30 s (solo se c'è una storia vera da raccontare).
7. **Finale:** prodotto in uso, poi cartello con logo e CTA per 2-3 secondi. La CTA si dice anche a voce. La chiusura deve essere **davvero d'impatto** (la scena più forte, il logo che entra con presenza, la CTA ben leggibile), mai un cartello piatto. *(richiesta del cliente, 2026-10-20)*

## 2. Realismo
8. **Deve sembrare girato dal vero:** luce naturale coerente con l'ora, ottiche reali (24-85 mm), piccoli movimenti di macchina, niente effetti «da AI» (pelle di plastica, mani deformi, scritte inventate).
9. **Il prodotto è sempre quello vero.** Si parte dalle foto reali in `brand/enersun/foto-prodotto/` come riferimento. Forma, colore, giunture e posa devono corrispondere al prodotto in vendita.
10. **Niente inquadrature che il prodotto non può fare davvero.** Per esempio un pavimento che si illumina, se non ha LED, o un tetto senza nessun cavo, se non è così.
11. **Persone credibili e varie:** età, abiti, case e paesaggi italiani realistici. Mai persone che somigliano a personaggi famosi.
12. **Testo generato dentro le immagini vietato:** cartelli, insegne e scritte si aggiungono in montaggio.

## 3. Testo a schermo e audio
13. **Sottotitoli sempre,** perché la maggior parte guarda senza audio: parola per parola, 2-5 parole per volta, testo esatto dello script.
14. **Al massimo due scritte informative per ad** (oltre a sottotitoli e cartello finale), per esempio la cifra chiave con la sua condizione. Mai una scritta che ripete quello che dicono già la voce o i sottotitoli.
15. **Zone sicure 9:16:** testo importante fuori dal 14% superiore e dal 35% inferiore dello schermo, e lontano dal bordo destro, dove ci sono i pulsanti di Reels e TikTok. Da ricontrollare sulle linee guida aggiornate di ogni piattaforma.
16. **Voce sempre in primo piano.** Musica sotto la voce, volume finale -14 LUFS.
17. **Font senza grazie** (sans serif) per tutti i testi: sottotitoli, scritte, cartello finale. *(richiesta del cliente, 2026-10-20)*
18. **Elementi grafici chiave centrati** nell'inquadratura, senza mai coprire il prodotto: se il prodotto è al centro, la scritta va sopra o sotto. *(richiesta del cliente, 2026-10-20)*
19. **Comparsa lenta:** testi ed elementi grafici entrano con dissolvenze morbide (almeno 0,4 s), mai a scatto, e restano a schermo il tempo di essere letti con calma. *(richiesta del cliente, 2026-10-20)*

## 4. Testi
20. **Riferimenti mai ambigui:** si dice «questo coppo», «questo terrazzo», non «questa cosa».
21. **Niente gergo nei primi 5 secondi.** Termini come Wp, kWh o inverter si spiegano con un'immagine o si traducono («l'energia di una lavatrice al giorno»), solo se il dato è verificato.
22. **Ogni numero ha fonte e condizione** in `prodotti/<prodotto>/dati-prodotto.md`. Se la condizione serve a renderlo vero, va a schermo («fino a», «in condizioni standard», «a Roma, tetto a sud»).
23. **Varietà:** hook, frase finale e scena di chiusura cambiano da un'ad all'altra.

## 5. Formato dei file di ogni ad
24. Cartella `ads/AAAA-MM-nome-ad/` copiata da `ads/_template/`.
25. Dentro: `brief.md`, `script.md` (tabella `# | Tempo | Voce | Scena | Testo a schermo`), `prompt.md` (prompt di immagini e clip con gli id generati), `video/` (output).


Dettagli su testi, sottotitoli e audio in `istruzioni/metodo/montaggio-e-audio.md`; stili pronti in `istruzioni/metodo/stili-grafici.md`. Le regole e i feedback di ogni brand sono in `brand/<brand>/README.md`.
