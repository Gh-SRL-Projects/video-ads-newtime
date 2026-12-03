# Catalogo dei personaggi

Tutti i personaggi sono inventati e generati da testo. Quando se ne crea uno nuovo, si aggiunge qui con aspetto, file e voce.

## Sergio: presentatore del funnel coppo (in uso)
- **Aspetto:** uomo sulla sessantina, capelli e barba grigi, occhi chiari, camicia bianca, gilet blu imbottito, microfono DJI sul gilet.
- **Foto di riferimento:** `cast/sergio/riferimento_1.jpg` (ritratto), `riferimento_2.jpg` (in piazza col gilet), `riferimento_3.jpg` (sul tetto col coppo). Si usano come `image_references` su Seedance.
- **Fotogrammi e clip già fatti:**
  - fotogrammi in `materiali/sergio/nuovi/fotogrammi/`: N1-N10 scene, R1-R3 render, T1-T3 fondo grafite;
  - clip in `materiali/sergio/nuovi/clip/` (le `*w.mp4` hanno il labiale allineato) e `materiali/sergio/clip/`;
  - battute audio in `materiali/sergio/audio/` e `materiali/sergio/nuovi/audio/`.
- **Voce:** ElevenLabs, voce di libreria **«Stefano - Accento Emiliano»**, `voice_id` `phmCOLF8U7RfPITZbJUs` (60 anni, Bologna). È una voce pubblica: si aggiunge alla propria libreria ElevenLabs con questo ID. Tono da uomo normale, non da doppiatore.
  - Le voci complete degli script 1-4 sono nelle tracce separate in `materiali/sergio/separati/`; le parole con i tempi sono in `materiali/sergio/parole/`.
- **Regole:** vedi `presentatore.md`. Il nome «Sergio» è solo interno.

## Protagonista 35 anni: primo avatar del coppo (superato da Sergio)
- Uomo di 35 anni, sintetico, generato da testo.
- Foto: `cast/protagonista/v1-v4.png`; versione più realistica `v3_realistico.png`.
- Voce usata: ElevenLabs «Alfio», `3arxYWHh1h73mJX4m0Fi`.
- Feedback ricevuto: movimenti «robotici» e aspetto «plasticoso» con lo stile da spot. Da usare solo in stile smartphone, se mai si riprende.

## Personaggi BVS: storie con personaggi
Proposte in `cast-bvs/proposte/`, fotogrammi delle scene in `cast-bvs/fotogrammi/`. Voci ElevenLabs `eleven_v4`:

| Storia | Personaggio | Immagine scelta | Voce | voice_id |
|---|---|---|---|---|
| 1 «Poco spazio in casa» | Lei | `01_s1-lei-A.png` | Giulia | `uC9VI5XrTxXRNlCzGSKR` |
| 1 | Lui | `03_s1-lui-A.png` | Giova Mila | `8qMQzGZVwHIN16TjIzGj` |
| 1 | Amiche | `05_s1-amiche.png` | (dall'audio della clip) | |
| 2 «Un portico sprecato ogni inverno» | Lui (anche fuori campo) | `06_s2-lui-A.png` | Corrado Noventa | `J098KweijcPPrlgo1irz` |
| 2 | Lei | `09_s2-lei-B.png` | Rossana | `MuTiG4dbrEGYEy3XP4iP` |
| 2 | Amico | `10_s2-amico.png` | pap | `EgL698ysMZ8wysqxqSEz` |
| 2 | Amica | `11_s2-amica.png` | Simona | `HKiPKi8GDXhcIoBzK4ZE` |
| tutte | Narratore | | Tommy | `m89dRj4KHNccJf6fsDYV` |

Descrizioni delle voci da tenere uguali nei prompt di Seedance:

| Storia | Personaggio | Descrizione |
|---|---|---|
| 1 | Lei | «warm mid-range female voice, light Northern Italian accent, quick and ironic» |
| 1 | Lui | «relaxed lazy baritone» |
| 2 | Lui | «gravelly mature baritone, around 55» |
| 2 | Lei | «soft mature alto» |
| 2 | Amico | «warm cheerful tenor» |
| 2 | Amica | «bright warm mezzo» |
