# Preferenze di lavoro

Impostazioni di chi usa il progetto. Claude le legge a ogni sessione, insieme a `CLAUDE.md`.
**Qui non vanno mai chiavi API, password, token o dati di accesso:** gli account si collegano come connettori di Claude, non si scrivono nei file.

## 1. Impostazioni: il file `.env`

Le impostazioni stanno nel file **`.env`** nella cartella principale del progetto. È incluso nella repository GitHub, quindi arriva a tutti con il pull.
- **L'utente non lo tocca.** Lo compila e lo aggiorna solo Claude.
- **Se manca un valore che serve, Claude lo chiede all'utente in chat** e lo scrive con `python3 kit/config.py CHIAVE "valore"`. `python3 kit/config.py` mostra i valori e quelli vuoti.
- Nel `.env` **non vanno mai chiavi API, password o token**: il file è condiviso.
- Se serve un'impostazione nuova (per esempio una cartella di consegna o un ID), Claude la aggiunge al `.env` con una riga di commento che spiega a cosa serve.

| Chiave | Cosa contiene |
|---|---|
| `ASSET_DRIVE_ID`, `ASSET_DRIVE_URL` | la cartella **asset** su Google Drive: tutto il materiale pesante (riprese, personaggi, musica, effetti, clip e video delle ads) |
| `CARTELLA_ASSET` | dove si trova la cartella asset su questo computer (Google Drive per desktop). di solito **resta vuoto**: la cartella si trova da sola dal suo ID su Drive. Si compila solo se non si trova, chiedendo all'utente |
| `REPO_DRIVE` | copia del progetto su Google Drive, se si tiene (percorso su questo computer). Vuoto = nessuna copia |
| `ACCOUNT_GOOGLE_DRIVE`, `ACCOUNT_HIGGSFIELD`, `ACCOUNT_ELEVENLABS` | gli account da usare per ogni servizio |
| `DESTINAZIONE_VIDEO` | dove consegnare i video finiti (cartella o link Drive) |

## 2. Controlli a inizio sessione (obbligatori)

1. **Cartella asset.** Si lancia `python3 kit/collega_asset.py --verifica`: trova da solo la cartella asset sul computer a partire da `ASSET_DRIVE_ID`. Se non la trova, **prima di salvare o generare qualsiasi cosa** si chiede all'utente se Google Drive per desktop è installato e la cartella è sincronizzata, oppure dove si trova. La risposta si scrive nel `.env` (`CARTELLA_ASSET`). Poi si lancia `python3 kit/collega_asset.py`, che collega il progetto agli asset.
2. **Connettori.** Si controlla quali connettori sono collegati a Claude:
   - **Google Drive:** serve per leggere i materiali del cliente e consegnare i video;
   - **Higgsfield:** serve per immagini, clip con persone, musica;
   - **ElevenLabs:** serve per voci, voci dei personaggi, effetti sonori.
   Se uno manca, si chiede all'utente:
   - quale account usare;
   - di collegarlo come connettore di Claude;
   - dove salvare i risultati.
   Non si va avanti con un lavoro che ha bisogno di quel servizio finché l'utente non risponde. Account e destinazione si scrivono nel `.env`.
3. **Saldo crediti.** Prima di ogni generazione si controlla il saldo del servizio e si stima il costo.
4. **Programmi mancanti.** Se per un lavoro manca un programma (ffmpeg, Python 3.10+, Pillow, numpy, whisper.cpp e il suo modello, Demucs, rea-video, yt-dlp, Remotion…):
   - si dice all'utente cosa manca, a cosa serve e quanto pesa più o meno;
   - **si chiede il permesso di installarlo**;
   - con il sì, **lo installa Claude** (Homebrew, pip, npm) e controlla che funzioni, poi riprende il lavoro.
   Fa eccezione solo **Homebrew**: se manca, la sua installazione chiede la password del Mac, che Claude non può scrivere. Claude dà all'utente il comando da incollare nel Terminale e aspetta che finisca.

## 3. Dove si salvano i file

Il lavoro è diviso in due cartelle:
- **`progetto`**, leggera, sul computer: testi, istruzioni, codice, montaggi (`*.md`, `*.py`, `montaggio.json`);
- **`asset`**, pesante, su Drive: tutti i media.

**Struttura della cartella asset:**
```
asset/
  comuni/                     per tutti i funnel: vfx/, effetti-sonori/, musica/
  brand/<brand>/              per brand: logo/, foto-prodotto/ (new-time, enersun, bvs, …)
  prodotti/<prodotto>/          per prodotto: riprese-cliente/, personaggi/, repertorio/, canzoni/, …
  prodotti/<prodotto>/ads/<ad>/ lavoro/ (clip, voci, mix) e video/ (video finiti) di ogni ad
```

**Collegamenti:**
- Nel progetto, `materiali/…`, `materiali-bvs`, `cast/…`, `cast-bvs`, `brand/<brand>/logo` e `ads/<ad>/lavoro|video` sono **collegamenti** alla cartella asset. Li crea `python3 kit/collega_asset.py`, seguendo la mappa in `kit/asset.json`.
- **Asset nuovi:** vanno messi direttamente nella cartella asset, nella sottocartella giusta: `comuni` se servono a tutti, `brand/<brand>` se sono del brand, `prodotti/<prodotto>` se sono del prodotto. Se serve un percorso nuovo nel progetto, si aggiunge una riga a `kit/asset.json` e si rilancia `collega_asset.py`.
- **Media creati dentro il progetto per errore** (per esempio un render finito in una cartella vera): `python3 kit/sposta_media.py` per la prova a vuoto, poi `--esegui`. Lo script li sposta nella cartella asset e lascia il collegamento.
- **File temporanei**, prove e download si cancellano a fine lavoro.
- Prima di cancellare file che non sono del lavoro in corso si chiede sempre.

## 4. Lingua e comunicazione

- Si lavora e si risponde **in italiano**.
- Se una nuova indicazione contraddice una regola già scritta, si mostrano la vecchia e la nuova e si sovrascrive solo dopo la conferma.
- Durante i lavori lunghi (render, copie, generazioni) si dà una stima del tempo che manca.

## 5. Crediti e generazioni

- Si usano i crediti del piano, mai il pagamento a consumo.
- Si provano bozze economiche prima dei render finali e si riusano gli asset già fatti.
- **Approvazioni: solo per le spese grosse** *(richiesta dell'utente, 03/12/2026, vale per tutto il progetto)*. Claude chiede l'ok solo prima di un lotto che costa **più di 50 crediti** (di solito le clip) e, come prima, prima di scaricare file o di cose irreversibili. Tutto il resto lo fa da solo e lo mostra a cose fatte, con il costo: script e tabelle, scelte creative, fotogrammi, prove di stile, voci, musica, montaggi.
- **I fotogrammi restano obbligatori prima delle clip.** Si generano (circa 1,5-2 crediti l'uno), Claude li controlla per gli errori visivi (`istruzioni/metodo/flusso-di-lavoro.md`, sezione 3) e li mostra all'utente **insieme** alla richiesta di ok per le clip, con costo del lotto e saldo. Nessuna clip parte da un fotogramma con errori.
- Dopo ogni lotto si annotano in `memoria.md` cosa è stato generato e quanti crediti ha usato.

## 6. Pull da GitHub e copia del progetto su Drive (automatici)

**Pull:** a inizio sessione l'hook di avvio fa da solo `git pull --ff-only` da GitHub. Se il pull non riesce (modifiche locali non salvate o storie divergenti), Claude lo dice all'utente e risolve prima di lavorare.

**Copia su Drive:** si aggiorna **automaticamente, senza chiedere**:
- a inizio sessione, subito dopo il pull;
- dopo la generazione di video o clip (a fine `/monta` o `/fotogrammi`);
- quando l'utente aggiunge asset: materiali, personaggi, musica, loghi;
- quando cambiano istruzioni, regole, dati di prodotto o funnel.

Comando: `python3 kit/sincronizza_repo.py --esegui`. Poi si dice all'utente in una riga quanti file sono stati aggiornati. Se `REPO_DRIVE` nel `.env` è vuoto o non esiste su questo computer, si chiede dove si trova la copia (o se non c'è).

Lo script copia solo testi, istruzioni e codice, e solo se più nuovi di quelli su Drive. Non cancella niente. Gli asset nuovi vanno nella cartella asset (sezione 3), che è già su Drive: non serve sincronizzarli. Se sono nuovi materiali di un funnel, si annotano nel README del funnel, così la sincronizzazione porta anche l'inventario. Per vedere prima cosa cambierebbe: `python3 kit/sincronizza_repo.py` (prova a vuoto).

## 7. Librerie gratuite (royalty free)

Si usano solo fonti con licenza che permette l'uso commerciale nelle ads. Per ogni file scaricato si annotano autore, link e licenza in un `CREDITI.md` nella sua cartella.

### Video e animazioni
| Fonte | Licenza | Note |
|---|---|---|
| **Pixabay** (pixabay.com) | Pixabay Content License | Uso commerciale e modifiche senza attribuzione. Vietato rivendere il file così com'è e usarlo per propaganda politica. Le clip si scaricano da `cdn.pixabay.com/video/...`. Usata per esplosioni e anelli di energia (`materiali/vfx-gratis/pixabay/`). |
| **Freepik / Magnific** (stock) | licenza Freepik del piano | Usata per il repertorio senza prodotto: terrazzi, giardini, panni, sole (`materiali/stock-pavimento/`, licenze in `CREDITI.md`). Con `orientation=portrait` la ricerca video fallisce spesso: usare query brevi e specifiche, senza filtro. |
| **Mixkit** (mixkit.co), video | **Restricted License**: solo uso personale | **Non usare** le esplosioni e i video gratuiti di Mixkit nelle ads. |

### Musica
| Fonte | Licenza | Note |
|---|---|---|
| **Mixkit**, musica | Mixkit Stock Music Free License | Va bene per le ads online (es. «Basketball Training» #349). |
| **ElevenLabs Music v2.5** (anche via Higgsfield, modello `elevenlabs_music_v2_5`) | generata, uso commerciale col piano | Musiche di sottofondo e canzoni con testo personalizzato. Nei prompt non si citano nomi di band: si descrive il suono. |

### Effetti sonori
| Fonte | Licenza | Note |
|---|---|---|
| Effetti **CC0** (pubblico dominio), per esempio il pacchetto motion-pack di ANVE | CC0 | Passi e foley in `materiali/sfx-extra/` (crediti in `CREDITI.md`). |
| **ElevenLabs Sound Effects** (`eleven_text_to_sound_v3`) | generati, uso commerciale col piano | Pioggia, vento, TV, ambienti. |

### Font
| Fonte | Licenza | Note |
|---|---|---|
| **Google Fonts** | SIL Open Font License (Permanent Marker: Apache 2.0) | Tutti i font in `kit/font/`, con le licenze. |
| Comic Sans MS, Impact | font Microsoft | **Non usarli** nelle ads: al loro posto Comic Neue (OFL). |

### Da non usare
- Materiale di terzi trovato nelle cartelle del cliente (per esempio «Severe hail storm Colorado»).
- Volti o voci di persone reali senza consenso scritto (regola del DPO del cliente).
- Pannelli o pavimenti fotovoltaici presi dal repertorio: il prodotto si mostra solo dalle riprese del cliente.
