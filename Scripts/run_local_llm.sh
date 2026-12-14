#!/usr/bin/env bash
# يشغّل موديل محلي عن طريق Ollama ويبعتله ملف نصي.
#
# التثبيت مرة واحدة: من https://ollama.com/download
# بعدها نزّل موديل:  ollama pull qwen2.5:7b
#
# الاستخدام:
#   ./run_local_llm.sh script_input.txt > script_output.txt
set -euo pipefail

MODEL="${MODEL:-qwen2.5:7b}"
INPUT="${1:?الاستخدام: ./run_local_llm.sh idea.txt}"

if ! command -v ollama >/dev/null 2>&1; then
  echo "مش لاقي ollama. نزّله من https://ollama.com/download" >&2
  exit 1
fi

SYSTEM_PROMPT='انت كاتب ستوري محترف بيكتب بالعامية المصرية. بتكتب قصص قصيرة فيها هوك قوي من أول سطر، وتصعيد، وحكمة حقيقية في الآخر. بترد بالسكريبت بس من غير أي كلام زيادة.'

ollama run "$MODEL" "$(printf '%s\n\nالفكرة:\n%s' "$SYSTEM_PROMPT" "$(cat "$INPUT")")"
