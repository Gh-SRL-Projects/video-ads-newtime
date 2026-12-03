#!/bin/zsh
# uso: trascrivi.sh file_audio_o_video nome  -> $DOPPIA_DIR/wh/nome.json (parole con tempi DTW) e testo a schermo
# DOPPIA_DIR: cartella di lavoro (predefinita: la cartella corrente). Serve whisper-cli con il modello
# ~/.cache/whisper/ggml-large-v3-turbo.bin (con -nfa: con la flash attention il DTW non funziona).
S="${DOPPIA_DIR:-$PWD}"; mkdir -p "$S/wh"; in="$1"; n="$2"
ffmpeg -v error -y -i "$in" -vn -ac 1 -ar 16000 "$S/wh/$n.wav"
whisper-cli -m ~/.cache/whisper/ggml-large-v3-turbo.bin -l it -dtw large.v3.turbo -nfa -ojf -of "$S/wh/$n" -np "$S/wh/$n.wav" >/dev/null 2>&1
python3 -c "
import json;d=json.load(open('$S/wh/$n.json'))
print('$n:', ' '.join(s['text'].strip() for s in d['transcription']))"
