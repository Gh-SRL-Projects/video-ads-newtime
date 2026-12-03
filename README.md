# Video ads New Time

Progetto per produrre video ads realistiche con Claude Code per i prodotti di New Time S.p.A.:
- coppo fotovoltaico Enersun;
- pavimento fotovoltaico Enersun;
- Belle Vetrate Scorrevoli.

## Struttura
Il lavoro è diviso in due cartelle su Drive:
- **`progetto/`**, leggera, da scaricare sul computer: istruzioni e codice;
- **`asset/`**, pesante, resta su Drive, in streaming: riprese, personaggi, musica, effetti, clip e video.

```
progetto/
  CLAUDE.md               istruzioni per Claude (lette a ogni sessione)
  PREFERENZE.md           regole: impostazioni, connettori, salvataggi, crediti, librerie gratuite
  .env                    impostazioni (cartella asset su Drive, account, destinazione): lo aggiorna Claude
  memoria.md              stato dei lavori
  azienda/                New Time: regole valide per tutti i brand e prodotti
  brand/<brand>/          identità e regole di ogni brand (enersun, bvs)
  prodotti/<prodotto>/    dati, regole, materiali e ads di ogni prodotto (enersun-coppo, enersun-pavimento, bvs-vetrate, _modello)
  istruzioni/metodo/      flusso di lavoro, montaggio e audio, strumenti AI, stili grafici
  istruzioni/tipi-video/  con-avatar, senza-avatar, copia-video, cartone-animato, infografica
  kit/                    script (montaggio, sottotitoli, labiale, doppiaggio, collegamento agli asset)
  ads/                    una cartella per ogni ad (brief, script, prompt, montaggio)
  storico/                diario dei lavori di ottobre-novembre 2026
  .claude/                skill (/nuova-ad, /copia-video, /fotogrammi, /monta, /nuovo-prodotto), hook e plugin (rea-video, remotion)

asset/
  comuni/                 per tutti: vfx, effetti sonori, musica
  brand/<brand>/          per brand: logo, foto (new-time, enersun, bvs)
  prodotti/<prodotto>/    per prodotto: riprese del cliente, personaggi, repertorio, canzoni, ads/<ad>/lavoro e video
```

## Per partire
1. Installare [Claude Code](https://claude.com/claude-code) e [Homebrew](https://brew.sh) (chiede la password del Mac). Il resto lo installa Claude quando serve, dopo aver chiesto il permesso:
   - ffmpeg (`brew install ffmpeg`);
   - Python 3 con `pip install pillow numpy`;
   - whisper.cpp con il modello `ggml-large-v3-turbo.bin` in `~/.cache/whisper/`;
   - Demucs, solo per le canzoni;
   - Python 3.10 o più recente (`brew install python@3.12`), solo per copiare un video di riferimento con rea-video.
2. Collegare a Claude i connettori **Google Drive**, **Higgsfield** ed **ElevenLabs** con gli account aziendali.
3. Scaricare il progetto da GitHub (`git clone https://github.com/Gh-SRL-Projects/video-ads-newtime.git`) e aprirlo nell'app di Claude, sezione **Code**. Installare Google Drive per desktop con l'account che vede la cartella `asset`. Alla prima sessione Claude trova la cartella asset sul computer, chiede in chat quello che manca (account, destinazione) e lo scrive nel `.env`, poi collega gli asset con `kit/collega_asset.py`. Il `.env` non va modificato a mano.
4. Chiedere a Claude, per esempio: `/nuova-ad`, oppure «nuova ad per le vetrate BVS, storia con personaggi, tema terrazzo d'inverno».

## Flusso
brief → script → tabella approvata → **un fotogramma per scena, approvato** → clip → voce e sottotitoli → montaggio 9:16 e 4:5 → controlli di conformità → consegna.

I video finiti delle ads già fatte non sono inclusi: ci sono i montaggi (`montaggio.json`) e i materiali per rifarli o modificarli.
