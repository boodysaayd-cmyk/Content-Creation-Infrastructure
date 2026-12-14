#!/usr/bin/env python3
"""نص عربي -> صوت MP3 مجاني، بأصوات مصرية طبيعية.

التثبيت:
    pip install edge-tts

أمثلة:
    python tts_edge.py --text script.txt --out voice_raw.mp3
    python tts_edge.py --text script.txt --out voice_raw.mp3 --voice ar-EG-ShakirNeural --rate -8%
    python tts_edge.py --text script.txt --out voice_raw.mp3 --list-voices
"""
import argparse
import asyncio
import pathlib
import sys

try:
    import edge_tts
except ImportError:
    sys.exit("مش لاقي مكتبة edge-tts. اكتب: pip install edge-tts")

EGYPTIAN_VOICES = {
    "female": "ar-EG-SalmaNeural",
    "male": "ar-EG-ShakirNeural",
}


async def synth(text: str, out: str, voice: str, rate: str, pitch: str, volume: str) -> None:
    communicate = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, volume=volume)
    await communicate.save(out)


async def show_voices() -> None:
    voices = await edge_tts.list_voices()
    for v in voices:
        if v["Locale"].startswith("ar-"):
            print(f'{v["ShortName"]:32} {v["Gender"]:8} {v["Locale"]}')


def main() -> None:
    parser = argparse.ArgumentParser(description="تحويل نص عربي لصوت MP3")
    parser.add_argument("--text", help="ملف السكريبت (نص UTF-8)")
    parser.add_argument("--out", default="voice_raw.mp3", help="ملف الصوت الناتج")
    parser.add_argument("--voice", default=EGYPTIAN_VOICES["female"],
                        help="اسم الصوت، أو female / male")
    parser.add_argument("--rate", default="-5%", help="سرعة الكلام، مثال: -8%% أو +10%%")
    parser.add_argument("--pitch", default="+0Hz", help="درجة الصوت، مثال: -20Hz")
    parser.add_argument("--volume", default="+0%", help="مستوى الصوت، مثال: +10%%")
    parser.add_argument("--list-voices", action="store_true", help="يعرض الأصوات العربية المتاحة")
    args = parser.parse_args()

    if args.list_voices:
        asyncio.run(show_voices())
        return

    if not args.text:
        sys.exit("اكتب مسار ملف النص: --text script.txt")

    source = pathlib.Path(args.text)
    if not source.exists():
        sys.exit(f"مش لاقي الملف: {source}")

    text = source.read_text(encoding="utf-8").strip()
    if not text:
        sys.exit("ملف النص فاضي")

    voice = EGYPTIAN_VOICES.get(args.voice.lower(), args.voice)
    asyncio.run(synth(text, args.out, voice, args.rate, args.pitch, args.volume))
    print(f"تم: {args.out}  (الصوت: {voice})")


if __name__ == "__main__":
    main()
