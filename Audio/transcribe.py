#!/usr/bin/env python3
"""كلام -> ملف ترجمة SRT بالعربي، على جهازك من غير إنترنت.

التثبيت:
    pip install faster-whisper

أمثلة:
    python transcribe.py --audio voice_clean.wav --out subs.srt
    python transcribe.py --audio voice_clean.wav --out subs.srt --model medium
"""
import argparse
import sys

try:
    from faster_whisper import WhisperModel
except ImportError:
    sys.exit("مش لاقي faster-whisper. اكتب: pip install faster-whisper")


def srt_time(seconds: float) -> str:
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    if millis == 1000:
        millis = 999
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def main() -> None:
    parser = argparse.ArgumentParser(description="تحويل الصوت لملف ترجمة SRT")
    parser.add_argument("--audio", required=True, help="ملف الصوت أو الفيديو")
    parser.add_argument("--out", default="subs.srt", help="ملف الترجمة الناتج")
    parser.add_argument("--model", default="small",
                        help="tiny / base / small / medium / large-v3")
    parser.add_argument("--language", default="ar", help="لغة الكلام")
    args = parser.parse_args()

    print(f"بنحمّل موديل {args.model} أول مرة بس، ممكن ياخد شوية...")
    model = WhisperModel(args.model, device="auto", compute_type="auto")
    segments, info = model.transcribe(args.audio, language=args.language, vad_filter=True)

    blocks = []
    for index, segment in enumerate(segments, start=1):
        text = segment.text.strip()
        if not text:
            continue
        blocks.append(f"{index}\n{srt_time(segment.start)} --> {srt_time(segment.end)}\n{text}\n")

    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write("\n".join(blocks))

    print(f"تم: {args.out}  ({len(blocks)} سطر ترجمة، اللغة: {info.language})")


if __name__ == "__main__":
    main()
