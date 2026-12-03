# Cartone animato (stile Disney/Pixar o 2D)

**Stato: prima ad fatta** (`ads/2026-12-coppo-cartone-s2`, 03/12/2026). Le regole sotto vengono da quella ad; si aggiornano con le prossime.

## Punti fermi (vengono dalle regole dell'azienda)
- **Il prodotto vero si riconosce:** forma, colore e posa sono quelli del prodotto in vendita (foto in `brand/<brand>/foto-prodotto/` e riprese del cliente come riferimento). In stile cartone si può semplificare, ma non cambiare.
- **Personaggi inventati,** mai somiglianti a persone reali o a personaggi di film esistenti. Lo stile si può ispirare al 3D «alla Pixar», ma niente personaggi, nomi o marchi di altri.
- **Dati e claim** solo da `dati-prodotto.md`.
- **Un fotogramma per scena, controllato,** prima di generare le clip (ok dell'utente sul costo delle clip).

## Da decidere alla prima ad (chiedere all'utente)
- Stile: 3D tipo film d'animazione, 2D piatto, acquerello…
- Personaggi ricorrenti (si aggiungono a `istruzioni/tipi-video/con-avatar/personaggi.md` o a un catalogo qui).
- Voci (ElevenLabs) e musica.
- Strumenti: modelli di immagine e video adatti allo stile, con prove a basso costo prima.

## Come si fa (prima ad, dicembre 2026)
- **Stile scelto:** 3D da film d'animazione (luce calda, forme arrotondate). Provati anche 2D piatto e acquerello: lo stile 3D si anima meglio e si lega alle scene 3D vere del prodotto. Prove in `ads/2026-12-coppo-cartone-s2/lavoro/fotogrammi/stile/`.
- **Il prodotto non si disegna:** nelle scene a cartone ci sono solo coppi normali in cotto; quando entra il prodotto si passa alle scene 3D dal render del brand (`materiali/sergio/nuovi/clip/` T1, R3, T3, R2), con un lampo bianco o una dissolvenza.
- **Personaggio:** inventato, non parla; racconta una voce narrante. Così non serve il labiale. Primo personaggio: Ottavio (circa 65 anni, baffi bianchi, gilet beige, camicia azzurra), riferimento job `517ccc2a` su Higgsfield.
- **Strumenti:** fotogrammi Nano Banana Pro 1k (`nano_banana_2`, 1,5 crediti) con il primo fotogramma come `image_references` per tenere uguale il personaggio; clip Seedance 2.5 720p con `start_image`, 7 crediti al secondo. Il filtro di Higgsfield a volte blocca per sbaglio («nsfw»): si rifà con un prompt più semplice («grandfather», «family film»), di solito senza addebito.
- **Voce:** sempre `eleven_v4` espressivo (regola in `istruzioni/metodo/strumenti-ai.md`). Nella prima ad si era usato `text2speech_v2` di Higgsfield (voce «Orion»): era un test, non si rifà così. Alcune voci sono lentissime: fare 2 prove insieme e tenere la più svelta.
- **Montaggio:** `kit/costruisci_cartone_s2.py`. Scritte su sticker bianchi Poppins ExtraBold, sottotitoli Poppins ExtraBold con contorno scuro e parola detta in arancio.
- **Costo della prima ad:** circa 250 crediti (6 clip, 33 s).
