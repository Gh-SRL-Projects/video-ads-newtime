#!/usr/bin/env bash
# Montaggio di una video ad realistica (9:16 o 4:5).
# Uso: bash monta_ad.sh
# Richiede nella cartella: le clip (CLIPS), voce.mp3, musica.mp3, subs.ass,
#   facoltativi: scritte.ass (scritte informative), logo-bianco.png (cartello finale).
# Gira nella macchina remota Higgsfield (sandbox_exec), dove ci sono ffmpeg e i font Liberation.
set -e

# ---------- PARAMETRI DA ADATTARE ----------
# Ogni voce: file[:inizio_s:durata_s]  (senza tempi = clip intera). Nell'ordine dello script.
CLIPS="c1.mp4:0:2.5 c2.mp4:0.5:3 c3.mp4 c4.mp4:1:2"
FORMATO=9x16              # 9x16 (1080x1920) oppure 4x5 (1080x1350, ritaglio centrale)
VOICE_OFFSET=0.3          # secondi prima che entri la voce
MUSIC_VOL=0.22            # volume musica (poi abbassata sotto la voce)
CARD_SEC=2.5              # durata cartello finale (0 = niente cartello)
CARD_BG=0x111111          # colore di fondo del cartello (colore del brand)
LOGO=logo-bianco.png      # logo per il cartello finale
CTA_1="{CTA}"             # prima riga del cartello (es. «Richiedi il sopralluogo»)
CTA_2="{SITO}"            # seconda riga (es. il sito)
# Nei testi del cartello evitare apostrofi e due punti (drawtext): «Richiedi il sopralluogo», non «L'energia: ...».
FONT_BOLD=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf
FONT_REG=/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf
OUT=ad_${FORMATO}.mp4
# -------------------------------------------

if [ "$FORMATO" = "4x5" ]; then W=1080; H=1350; else W=1080; H=1920; fi
for f in voce.mp3 musica.mp3 subs.ass; do [ -f "$f" ] || { echo "Manca $f"; exit 1; }; done

echo "1/5 Normalizzo e taglio le clip"
: > list.txt; i=0
for voce in $CLIPS; do
  IFS=: read -r file start dur <<< "$voce"
  [ -f "$file" ] || { echo "Manca $file"; exit 1; }
  i=$((i+1)); part=$(printf "part%02d.mp4" $i)
  CUT=""; [ -n "$start" ] && CUT="-ss $start"; [ -n "$dur" ] && CUT="$CUT -t $dur"
  ffmpeg -y -loglevel error $CUT -i "$file" -an -vf "\
scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,\
crop=${W}:${H}:(iw-${W})/2:(ih-${H})/2,fps=30,format=yuv420p" -c:v libx264 -crf 14 -preset medium "$part"
  echo "file '$part'" >> list.txt
done
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy joined.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 joined.mp4)

echo "2/5 Ritocco colore leggero + sottotitoli + scritte"
SCRITTE=""; [ -f scritte.ass ] && SCRITTE=",ass=scritte.ass"
ffmpeg -y -loglevel error -i joined.mp4 -vf "eq=contrast=1.04:saturation=1.03,ass=subs.ass${SCRITTE},format=yuv420p" \
  -t "$D" -c:v libx264 -crf 16 -preset medium main.mp4

echo "3/5 Cartello finale"
if [ "$CARD_SEC" != "0" ]; then
  LOGO_IN=""; LOGO_FX="[0:v]null[bg]"
  if [ -f "$LOGO" ]; then
    LOGO_IN="-loop 1 -framerate 30 -i $LOGO"
    LOGO_FX="[1:v]scale=${W}*0.62:-1,format=rgba,fade=in:st=0.15:d=0.4:alpha=1[l];[0:v][l]overlay=(W-w)/2:(H-h)/2-${H}*0.08:shortest=1[bg]"
  fi
  ffmpeg -y -loglevel error -f lavfi -i "color=c=${CARD_BG}:s=${W}x${H}:r=30:d=${CARD_SEC}" $LOGO_IN -filter_complex "\
${LOGO_FX};[bg]drawtext=fontfile=${FONT_BOLD}:text='${CTA_1}':fontsize=64:fontcolor=white:x=(w-text_w)/2:y=h*0.62,\
drawtext=fontfile=${FONT_REG}:text='${CTA_2}':fontsize=46:fontcolor=white@0.85:x=(w-text_w)/2:y=h*0.62+90,format=yuv420p[v]" \
    -map "[v]" -t "$CARD_SEC" -c:v libx264 -crf 16 card.mp4
  printf "file 'main.mp4'\nfile 'card.mp4'\n" > vlist.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i vlist.txt -c copy vid.mp4
else
  cp main.mp4 vid.mp4
fi
T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 vid.mp4)
VMS=$(python3 -c "print(int($VOICE_OFFSET*1000))")
FADE=$(python3 -c "print(round(max($T-1.5,0),2))")

echo "4/5 Mix audio (voce in primo piano) + export"
ffmpeg -y -loglevel error -i vid.mp4 -i voce.mp3 -i musica.mp3 -filter_complex "\
[1:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay=${VMS}|${VMS},highpass=f=80,acompressor=threshold=-18dB:ratio=3:makeup=2,apad=whole_dur=${T},asplit=2[voce][key];\
[2:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:${T},afade=t=out:st=${FADE}:d=1.5,volume=${MUSIC_VOL}[mus];\
[mus][key]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=350[musd];\
[voce][musd]amix=inputs=2:normalize=0:duration=longest,atrim=0:${T},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" \
  -map 0:v -map "[a]" -c:v libx264 -preset medium -b:v 8M -maxrate 10M -bufsize 16M -pix_fmt yuv420p \
  -c:a aac -b:a 192k -t "$T" -movflags +faststart "$OUT"

echo "5/5 Verifica"
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of compact "$OUT"
ffmpeg -hide_banner -i "$OUT" -af ebur128 -f null - 2>&1 | grep " I:" | tail -1
ls -lh "$OUT"
