#!/usr/bin/env bash
# يحرق الترجمة على الفيديو بخط عربي واضح.
#
# الاستخدام:
#   ./burn_subtitles.sh input.mp4 subs.srt output.mp4
#   FONT_NAME=Cairo ./burn_subtitles.sh input.mp4 subs.srt output.mp4
#   MARGIN_PX=260 ./burn_subtitles.sh input.mp4 subs.srt output.mp4
#
# ملاحظة: FFmpeg بيحسب حجم الخط والمسافة من تحت بوحدات نسبة،
# سكربت الترجمة الافتراضي طوله 288 وحدة. السكربت هنا بيحوّل البكسل لوحدات لوحده.
set -euo pipefail

IN="${1:?الاستخدام: ./burn_subtitles.sh input.mp4 subs.srt output.mp4}"
SUBS="${2:?محتاج ملف الترجمة subs.srt}"
OUT="${3:-final_subs.mp4}"
FONT_NAME="${FONT_NAME:-Cairo}"
FONT_SIZE_PX="${FONT_SIZE_PX:-64}"
MARGIN_PX="${MARGIN_PX:-220}"

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "مش لاقي ffmpeg. نصّبه الأول: winget install Gyan.FFmpeg" >&2
  exit 1
fi

HEIGHT=$(ffprobe -v error -select_streams v:0 -show_entries stream=height \
  -of default=nw=1:nk=1 "$IN" | head -1)
HEIGHT="${HEIGHT:-1920}"

# تحويل من بكسل لوحدات سكربت الترجمة (288 = طول الفيديو بالكامل)
FONT_SIZE=$(( FONT_SIZE_PX * 288 / HEIGHT ))
MARGIN_V=$(( MARGIN_PX * 288 / HEIGHT ))
[ "$FONT_SIZE" -lt 1 ] && FONT_SIZE=1
[ "$MARGIN_V" -lt 0 ] && MARGIN_V=0

# تهريب المسار عشان يشتغل جوه فلتر subtitles (ويندوز فيه : و \)
ESCAPED=$(printf '%s' "$SUBS" | sed -e 's/\\/\//g' -e 's/:/\\:/g')

echo "خط: $FONT_NAME | حجم: ${FONT_SIZE_PX}px | مسافة من تحت: ${MARGIN_PX}px"

ffmpeg -y -i "$IN" \
  -vf "subtitles='${ESCAPED}':force_style='FontName=${FONT_NAME},FontSize=${FONT_SIZE},PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=${MARGIN_V}'" \
  -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
  -c:a copy -movflags +faststart \
  "$OUT"

echo "تم: $OUT"
