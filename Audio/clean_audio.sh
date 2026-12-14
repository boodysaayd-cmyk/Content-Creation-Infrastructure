#!/usr/bin/env bash
# تنضيف الصوت: شيل الزن والضوضاء، قص الترددات الزايدة، وظبط مستوى الصوت.
#
# الاستخدام:
#   ./clean_audio.sh voice_raw.mp3 voice_clean.wav
set -euo pipefail

IN="${1:?اكتب ملف الصوت الأصلي: ./clean_audio.sh voice_raw.mp3 voice_clean.wav}"
OUT="${2:-voice_clean.wav}"

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "مش لاقي ffmpeg. نصّبه الأول: winget install Gyan.FFmpeg" >&2
  exit 1
fi

ffmpeg -y -i "$IN" \
  -af "highpass=f=80,lowpass=f=12000,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" \
  -ar 48000 -ac 1 \
  "$OUT"

echo "تم: $OUT"
