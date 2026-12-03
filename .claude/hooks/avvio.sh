#!/bin/bash
# Hook di avvio (SessionStart) del progetto video ads New Time.
# Quello che scrive questo script arriva a Claude come contesto all'inizio di ogni sessione.
P="${CLAUDE_PROJECT_DIR:-$PWD}"
echo "PROMEMORIA DI AVVIO (progetto video ads New Time). Prima di qualsiasi altro lavoro:"
stato=$(cd "$P" && python3 kit/collega_asset.py --verifica 2>&1)
echo "$stato" | sed 's/^/- /'
if echo "$stato" | grep -q "non impostata\|non esiste"; then
  echo "- ATTENZIONE: chiedi all'utente dove si trova la cartella asset su Drive PRIMA di salvare o generare qualcosa, scrivila in PREFERENZE.md (cartella_asset) e lancia python3 kit/collega_asset.py."
fi
echo "- Controlla quali connettori sono collegati: Google Drive, Higgsfield, ElevenLabs. Se ne manca uno, avvisa l'utente e chiedi quale account usare, di collegarlo e dove salvare. Non iniziare lavori che ne hanno bisogno finché non risponde."
echo "- Prima di spendere crediti Higgsfield: un fotogramma per scena, approvato dall'utente, e costo mostrato."
echo "- Se manca un programma necessario (ffmpeg, Python, whisper, rea-video, yt-dlp...): di' all'utente cosa manca, chiedi il permesso di installarlo e con il sì installalo tu (PREFERENZE.md, sezione 2, punto 4)."
echo "- Dopo ogni video generato, asset aggiunto o istruzione cambiata: chiedi se aggiornare anche la copia del progetto su Drive (PREFERENZE.md, sezione 6)."
echo "- Informazioni nuove dall'utente: chiedi se valgono per tutta l'azienda, per un brand, per un prodotto, solo per una serie di video o solo per un video (salvo che sia ovvio) e scrivile al livello giusto (azienda/, brand/<brand>/, prodotti/<prodotto>/, prodotti/<prodotto>/serie/, ads/<ad>/brief.md, istruzioni/tipi-video/<tipo>/)."
echo "- Leggi memoria.md e azienda/README.md. Per lavorare su un prodotto o un tipo di video, leggi i file indicati in CLAUDE.md (azienda > brand > prodotto > serie > video, più il tipo di video)."
exit 0
