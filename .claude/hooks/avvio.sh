#!/bin/bash
# Hook di avvio (SessionStart) del progetto video ads New Time.
# Quello che scrive questo script arriva a Claude come contesto all'inizio di ogni sessione.
P="${CLAUDE_PROJECT_DIR:-$PWD}"
echo "PROMEMORIA DI AVVIO (progetto video ads New Time). Prima di qualsiasi altro lavoro:"
if [ -d "$P/.git" ]; then
  # macOS può mettere file icona "Icon\r" nelle cartelle, anche dentro .git: rompono git, si tolgono
  find "$P/.git" -name $'Icon\r' -delete 2>/dev/null
  pull=$(cd "$P" && GIT_TERMINAL_PROMPT=0 git -c http.lowSpeedLimit=1000 -c http.lowSpeedTime=30 pull --ff-only 2>&1)
  if [ $? -eq 0 ]; then
    echo "- Pull da GitHub fatto: $(echo "$pull" | tail -1)"
  else
    echo "- ATTENZIONE: pull da GitHub NON riuscito. Dillo all'utente e risolvi prima di lavorare (PREFERENZE.md, sezione 6). Errore: $(echo "$pull" | tail -3 | tr '\n' ' ')"
  fi
fi
stato=$(cd "$P" && python3 kit/collega_asset.py --verifica 2>&1)
echo "$stato" | sed 's/^/- /'
if echo "$stato" | grep -q "non impostata\|non esiste"; then
  echo "- ATTENZIONE: cartella asset non trovata. PRIMA di salvare o generare qualcosa chiedi all'utente se Google Drive per desktop è installato e la cartella asset è sincronizzata, o dove si trova; scrivila con python3 kit/config.py CARTELLA_ASSET \"<percorso>\" e lancia python3 kit/collega_asset.py."
fi
vuoti=$(cd "$P" && python3 kit/config.py 2>/dev/null | grep "vuoto" | cut -d= -f1 | tr '\n' ' ')
[ -n "$vuoti" ] && echo "- Impostazioni vuote nel .env: $vuoti. Quando servono, chiedile all'utente in chat e scrivile con python3 kit/config.py CHIAVE \"valore\" (l'utente non modifica il .env a mano; mai chiavi API o password nel .env)."
echo "- Controlla quali connettori sono collegati: Google Drive, Higgsfield, ElevenLabs. Se ne manca uno, avvisa l'utente e chiedi quale account usare, di collegarlo e dove salvare. Non iniziare lavori che ne hanno bisogno finché non risponde."
echo "- Prima di spendere crediti Higgsfield: un fotogramma per scena, approvato dall'utente, e costo mostrato."
echo "- Se manca un programma necessario (ffmpeg, Python, whisper, rea-video, yt-dlp...): di' all'utente cosa manca, chiedi il permesso di installarlo e con il sì installalo tu (PREFERENZE.md, sezione 2, punto 4)."
echo "- Copia del progetto su Drive: aggiornala ora, senza chiedere, con python3 kit/sincronizza_repo.py --esegui; poi di nuovo dopo ogni video generato, asset aggiunto o istruzione cambiata (PREFERENZE.md, sezione 6)."
echo "- Informazioni nuove dall'utente: chiedi se valgono per tutta l'azienda, per un brand, per un prodotto, solo per una serie di video o solo per un video (salvo che sia ovvio) e scrivile al livello giusto (azienda/, brand/<brand>/, prodotti/<prodotto>/, prodotti/<prodotto>/serie/, ads/<ad>/brief.md, istruzioni/tipi-video/<tipo>/)."
echo "- Leggi memoria.md e azienda/README.md. Per lavorare su un prodotto o un tipo di video, leggi i file indicati in CLAUDE.md (azienda > brand > prodotto > serie > video, più il tipo di video)."
exit 0
