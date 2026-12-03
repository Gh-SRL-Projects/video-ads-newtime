# Storie con personaggi (micro-film)

Micro-film AI di 45-60 s: inquadrature brevi e cinematografiche, luce calda, dialoghi recitati fra più personaggi e narratore finale. Il prodotto arriva come consiglio di un amico. Il primo esempio è il funnel BVS (riferimento del cliente «rif-B, Uomo Moderno»).

## Struttura
1. **Problema quotidiano** recitato (tensione leggera in famiglia, ironia sì ma non al centro).
2. **Scoperta:** il prodotto visto da amici o vicini, che rispondono in modo naturale, non tecnico.
3. **Soluzione** con le riprese vere del cliente: installazione, prodotto finito, fabbrica.
4. **Chiusura con narratore:** prova sociale, dati con fonte, CTA.
5. **Cartello finale:** logo, 3 punti e pulsante.

## Dialoghi
- Frasi brevi e spontanee, come parla la gente. Mai frasi da brochure in bocca ai personaggi.
- I claim dentro i dialoghi seguono le stesse regole del funnel (per esempio per BVS «fino al 33%», «nei casi previsti»).
- Un narratore in prima persona fuori campo (il protagonista che racconta) può far crescere il disagio. Si usa solo se serve alla storia.

## Voci: una voce ElevenLabs fissa per personaggio
- Ogni personaggio ha la sua voce `eleven_v4`, scelta una volta e annotata in `personaggi.md`.
- **Narratore:** ElevenLabs `eleven_v4`, mai accelerato e senza pause tagliate. Se è lungo si accorcia il testo.
- Le battute si generano prima, una per una (`battute/pulite/<id>.wav`).

## Clip
- Seedance 2.5 `omni_reference`, 720p, con audio:
  - fotogramma di partenza approvato;
  - battute esatte tra virgolette;
  - le battute ElevenLabs come `audio_references`.
- Dentro un ambiente del prodotto (es. un portico chiuso) si parte da un fotogramma delle riprese vere del cliente.

## Doppiaggio battuta per battuta (pronuncia italiana)
Con il riferimento audio Seedance muove bene le labbra sulla battuta, ma **ripronuncia** con errori (es. «belle vetture scorribili», «piuggia») e con uno scarto di 0,1-1,3 s. Si tiene il video e si rimette la battuta ElevenLabs dove il personaggio inizia a parlare:

```
DOPPIA_DIR=<cartella di lavoro> python3 kit/doppia_battute.py clip.mp4 <nome_whisper_clip> out.wav 101a 101b 101c
```

- Le battute stanno in `<DOPPIA_DIR>/battute/pulite/<id>.wav`; i testi in `TESTI`, dentro lo script.
- Lo scarto di ogni battuta è la mediana degli scarti parola per parola (Whisper DTW, `kit/trascrivi.sh`).
- Fra personaggi diversi le battute possono accavallarsi di 0,22 s.

**Clip che hanno già l'italiano giusto:**
- si tiene l'audio originale e si cambia la voce con il Voice Changer di ElevenLabs, un personaggio alla volta, con il taglio sul cambio di chi parla;
- il labiale resta perfetto;
- delle voci convertite si tengono solo i tratti con le parole: risate e rumori si prendono dall'audio originale.

## Montaggio
- Costruttore di esempio: `kit/costruisci_bvs.py <storia>` → `montaggio.json` e `lavoro/mix.wav`, poi `kit/monta_locale.py`.
- Livelli audio:
  - voci a -18 LUFS, picco -3;
  - narratore a -16,5, picco -2;
  - effetti con picco -10;
  - musica a -25 LUFS con ducking di 6 dB, +3 dB sul cartello e sfumatura finale.
- Sottotitoli piccoli e bianchi (Poppins SemiBold 48), sopra la zona dei pulsanti.
- Effetti sonori d'ambiente (pioggia, vento, TV) generati con ElevenLabs.
