# Audio — الصوت

من السكريبت لصوت نضيف جاهز للمونتاج، ومن الكلام لملف ترجمة.

## الأدوات

| الأداة | بتعمل إيه | الترخيص | الرابط |
|---|---|---|---|
| edge-tts | نص عربي ← صوت طبيعي بأصوات مصرية، مجاني ومن غير مفتاح | LGPL-3.0 | https://github.com/rany2/edge-tts |
| Piper | تحويل نص لكلام على جهازك بسرعة | GPL-3.0 | https://github.com/OHF-Voice/piper1-gpl |
| Coqui TTS | تقليد صوت معين (XTTS). آخر تحديث 2024 | MPL-2.0 | https://github.com/coqui-ai/TTS |
| Whisper | كلام ← نص بدقة عالية | MIT | https://github.com/openai/whisper |
| faster-whisper | نفس Whisper بس أسرع | MIT | https://github.com/SYSTRAN/faster-whisper |
| whisper.cpp | Whisper على أجهزة ضعيفة | MIT | https://github.com/ggml-org/whisper.cpp |
| DeepFilterNet | يشيل ضوضاء الخلفية | MIT / Apache-2.0 | https://github.com/Rikorose/DeepFilterNet |
| RNNoise | تنضيف ضوضاء خفيف | BSD-3-Clause | https://github.com/xiph/rnnoise |
| ffmpeg-normalize | يوحّد مستوى الصوت | MIT | https://github.com/slhck/ffmpeg-normalize |

## الملفات الجاهزة هنا

- `tts_edge.py` — يحوّل ملف نصي لصوت مصري (mp3).
- `clean_audio.sh` — يشيل الضوضاء ويظبط مستوى الصوت.
- `transcribe.py` — يطلع ملف ترجمة SRT من الصوت.

## التثبيت

```powershell
pip install edge-tts faster-whisper
```

## الاستخدام

```powershell
python tts_edge.py --text script.txt --out voice_raw.mp3
python tts_edge.py --text script.txt --out voice_raw.mp3 --voice ar-EG-ShakirNeural --rate -8%
bash clean_audio.sh voice_raw.mp3 voice_clean.wav
python transcribe.py --audio voice_clean.wav --out subs.srt --model small
```

## لو مش عندك bash على ويندوز

نزّل **Git for Windows** من [git-scm.com](https://git-scm.com/download/win)، أو نفّذ نفس التنضيف بأمر FFmpeg ده في PowerShell:

```powershell
ffmpeg -y -i voice_raw.mp3 -af "highpass=f=80,lowpass=f=12000,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -ac 1 voice_clean.wav
```

## الأصوات المصرية المتاحة في edge-tts

| الصوت | النوع |
|---|---|
| `ar-EG-SalmaNeural` | بنت |
| `ar-EG-ShakirNeural` | ولد |

تشوف كل الأصوات بأمر: `edge-tts --list-voices`

## نصائح صوت

- اكتب السكريبت بجمل قصيرة. الصوت الآلي بيبان طبيعي أكتر مع الجمل القصيرة.
- خلي السرعة `-5%` أو `-8%` في الستوري، بتدي إحساس حكي مش قراءة.
- نضّف الصوت بعد التوليد دايماً، الفرق واضح في السماعات.
- الترجمة من `faster-whisper` بموديل `small` كفاية للعربي، و`medium` أدق لو الجهاز يتحمل.
