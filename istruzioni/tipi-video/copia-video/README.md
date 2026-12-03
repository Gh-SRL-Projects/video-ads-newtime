# Copia di un video di riferimento

Si prende un video che funziona (di un concorrente, di un'altra azienda, trovato sui social) e se ne fa una versione nostra. Si tengono **struttura, ritmo, inquadrature, movimenti di macchina, transizioni e idea**. Si cambia **tutto il resto**: prodotto, persone, voci, ambienti, testi, musica.

Lo strumento per smontare il video è **rea-video** (open source, licenza Apache 2.0, https://github.com/JuneYaooo/rea-video). Analizza il video inquadratura per inquadratura e dice:
- come è stata fatta ogni inquadratura: ripresa vera, AI, 3D, grafica, registrazione dello schermo;
- tagli, ritmo e transizioni;
- sottotitoli e scritte;
- voce, musica ed effetti sonori;
- come rifarla.

Comando del progetto: `/copia-video`.

## Cosa si tiene e cosa si cambia

| Del video di riferimento | Nella nostra versione |
|---|---|
| Struttura, durata, ritmo, punti di taglio | si tengono |
| Inquadrature, angoli, movimenti di macchina, transizioni | si tengono come riferimento |
| Hook e idea narrativa | si tengono, riscritti con il nostro prodotto |
| **Prodotto** | **il nostro, solo dalle riprese vere del cliente** (`materiali…/` del prodotto), scegliendo le clip con inquadratura e movimento più simili. Mai generato con l'AI |
| **Persone** | **personaggi nuovi**, generati su Higgsfield solo da testo, diversi da quelli del video (aspetto, età, abiti). Mai volti del video di riferimento (regola del DPO) |
| **Voci** | **voci diverse** (ElevenLabs, voci fisse dei nostri personaggi). Mai la voce originale né una sua imitazione |
| **Ambienti** | **ambienti diversi**, generati su Higgsfield (o le riprese vere del cliente) |
| **Testi, dati, claim** | riscritti; dati solo da `dati-prodotto.md` del prodotto |
| **Musica** | nuova (generata o con licenza), con lo stesso BPM e la stessa atmosfera. Mai la musica originale |
| Loghi, marchi, scritte del video originale | mai |

Il video di riferimento non entra mai nel video finito: né un fotogramma né un secondo di audio.

## Flusso
1. **Video di riferimento:** il file o il link dall'utente, salvato nella cartella asset in `prodotti/<prodotto>/riferimenti/`. Un link si scarica con `yt-dlp` (`brew install yt-dlp`). Se è privato o il download non riesce, l'utente scarica il file e lo manda.
2. **Smontaggio con rea-video** (vedi la sezione «Installazione»):
   ```
   rea-video decompose <video> -o <cartella asset>/prodotti/<prodotto>/riferimenti/<nome> --lang it
   rea-video summary <…>/breakdown.json
   ```
   Si leggono `VIDEO.md` e `video/timeline.md` (una riga per inquadratura). Il rapporto per le persone è `report.html`. Le inquadrature segnate come incerte si ricontrollano guardando i fotogrammi (`rea-video review`, poi `apply-review`).
3. **Tabella di adattamento:** una riga per inquadratura del riferimento.

   | # | Tempo | Inquadratura originale | Nostra versione | Fonte | Voce / testo |
   |---|---|---|---|---|---|

   Nella colonna «Fonte»:
   - **ripresa del cliente**: file e secondi;
   - **AI Higgsfield**: personaggio nuovo e ambiente nuovo;
   - **grafica**: kit.

   Si mostra all'utente e si aspetta l'approvazione.
4. **Riprese del prodotto:** per ogni inquadratura col prodotto si cerca nelle riprese del cliente quella più simile (inquadratura, movimento, luce). Se non c'è, si dice all'utente cosa manca e si propone un'alternativa. Il prodotto non si genera.
5. **Personaggi e ambienti nuovi:** proposte su Higgsfield (`/fotogrammi`).
6. **Fotogrammi:** un fotogramma per ogni inquadratura AI, controllato e mostrato con la richiesta di ok sul costo delle clip (`/fotogrammi`). Per il movimento si descrive a parole quello dell'originale (inquadratura, movimento di macchina, durata). Come riferimento di movimento si può usare la clip originale **solo** se il modello lo accetta e sullo schermo restano soltanto i nostri personaggi e ambienti.
7. **Voci e musica:** voci nuove ElevenLabs, musica nuova con lo stesso BPM (rea-video lo misura).
8. **Montaggio** (`/monta`): stessa timeline del riferimento (tagli e durate da `video/rhythm.md`), sottotitoli e scritte rifatti con i nostri testi e il nostro stile, poi controlli e consegna.

## Installazione di rea-video
- **Plugin:** è già nelle impostazioni del progetto (`.claude/settings.json`). Alla prima apertura l'app chiede di installarlo: va accettato.
- **Programma** (la prima volta che serve): richiede **Python 3.10 o più recente**, ffmpeg e, per i link, yt-dlp. Se mancano, Claude chiede il permesso e li installa (`brew install python@3.12 ffmpeg yt-dlp`). Poi installa rea-video seguendo la skill rea-video (`references/setup.md`), con `PYTHON_BIN=python3.12` se il Python di sistema è più vecchio.
- **Modello che guarda le immagini (facoltativo):** rea-video funziona anche senza, perché Claude ricontrolla da solo le inquadrature incerte. Se si collega un modello (Gemini o altri), la chiave va in un file `.env` **fuori dal progetto** e si passa con `--env-file`. Mai chiavi nei file del progetto.
- **Generazione automatica di rea-video** (capsule-cinema, ChatCut): **non si usa.** Le clip si generano su Higgsfield con le nostre regole (fotogrammi controllati, ok sulle spese sopra i 50 crediti).
