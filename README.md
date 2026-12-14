# Content-Creation-Infrastructure

ورشة صناعة المحتوى بتاعتك. كل الأدوات اللي بتحتاجها عشان تعمل فيديو ستوري من الفكرة لحد الفيديو الجاهز موجودة هنا، وكلها **مجانية ومفتوحة المصدر**، من غير اشتراك ولا مفتاح API مدفوع.

## المجلدات

```
Content-Creation-Infrastructure/
├── Scripts/            الأفكار والسكريبت والقصة
├── Audio/              التعليق الصوتي وتنضيفه وتفريغ الكلام
├── Visuals/            صور المشاهد
├── Video_Automation/   المونتاج وحرق الترجمة
└── README.md
```

## خط الإنتاج: الفيديو بيتعمل إزاي؟

```
فكرة  →  سكريبت  →  صوت  →  صور  →  مونتاج + ترجمة  →  فيديو
        Scripts     Audio    Visuals      Video_Automation
```

1. **الفكرة والسكريبت** في `Scripts`: تكتب الفكرة في `story_template.md` وتستخدم `idea_to_script_prompt.md` مع أي موديل ذكاء اصطناعي عشان يطلع سكريبت كامل: هوك من أول ثانية، تصعيد، وحكمة في الآخر.
2. **الصوت** في `Audio`: `tts_edge.py` يحوّل السكريبت لصوت مصري طبيعي، `clean_audio.sh` ينضّف الصوت ويظبط مستواه، و`transcribe.py` يطلع ملف ترجمة SRT من الصوت.
3. **الصور** في `Visuals`: `make_images.py` يعمل صورة لكل مشهد، و`remove_bg.py` يشيل خلفية الصور لو محتاج.
4. **المونتاج** في `Video_Automation`: `make_video.py` يجمع الصور والصوت في فيديو عمودي 1080×1920، و`burn_subtitles.sh` يحرق الترجمة على الفيديو.

## كل الأدوات والتراخيص

### Scripts (الأفكار والسكريبت)

| الأداة | بتعمل إيه | الترخيص |
|---|---|---|
| [Ollama](https://github.com/ollama/ollama) | تشغّل موديل ذكاء اصطناعي على جهازك من غير إنترنت ولا فلوس | MIT |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | تشغيل الموديلات على المعالج العادي، من غير كارت رسومات | MIT |
| [Aider](https://github.com/Aider-AI/aider) | مساعد كتابة في الترمنال، كويس لبناء أدوات صغيرة | Apache-2.0 |
| [LLM](https://github.com/simonw/llm) | سطر أوامر بسيط تبعت بيه نص لأي موديل وترجع الرد | Apache-2.0 |
| [Transformers](https://github.com/huggingface/transformers) | مكتبة بتشغّل معظم موديلات النصوص والصور والصوت | Apache-2.0 |

### Audio (الصوت)

| الأداة | بتعمل إيه | الترخيص |
|---|---|---|
| [edge-tts](https://github.com/rany2/edge-tts) | يحوّل النص لصوت طبيعي بأصوات مصرية، من غير مفتاح API | LGPL-3.0 |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | تحويل نص لكلام على جهازك بسرعة، شغال على الراسبيري باي كمان | GPL-3.0 |
| [Coqui TTS](https://github.com/coqui-ai/TTS) | تقليد صوت معين (XTTS) بأقل من دقيقة تسجيل. آخر تحديث 2024 بس لسه أفضل خيار مجاني | MPL-2.0 |
| [Whisper](https://github.com/openai/whisper) | يحوّل الكلام لنص بدقة عالية، وأصله بيفهم العربي | MIT |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | نفس Whisper بس أسرع وأخف على الجهاز | MIT |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | نفس Whisper بلغة C++، يشتغل على أجهزة ضعيفة | MIT |
| [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | يشيل ضوضاء الخلفية من التسجيل الصوتي | MIT / Apache-2.0 |
| [RNNoise](https://github.com/xiph/rnnoise) | تنضيف ضوضاء خفيف وسريع | BSD-3-Clause |
| [ffmpeg-normalize](https://github.com/slhck/ffmpeg-normalize) | يوحّد مستوى صوت كل الفيديوهات على نفس الحد | MIT |

### Visuals (الصور)

| الأداة | بتعمل إيه | الترخيص |
|---|---|---|
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | أشهر واجهة لتوليد الصور، شغل بعُقد وسلسلة | GPL-3.0 |
| [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | واجهة سهلة لتوليد الصور، وفيها API نستخدمه | AGPL-3.0 |
| [InvokeAI](https://github.com/invoke-ai/InvokeAI) | واجهة توليد صور مرتبة للمشاريع الطويلة | Apache-2.0 |
| [Diffusers](https://github.com/huggingface/diffusers) | مكتبة بايثون لتشغيل موديلات الصور والفيديو | Apache-2.0 |
| [rembg](https://github.com/danielgatis/rembg) | يشيل خلفية الصورة ويخليها شفافة | MIT |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | يكبّر الصورة الواطية ويوضّحها | BSD-3-Clause |
| [Pillow](https://github.com/python-pillow/Pillow) | تعديل الصور بالكود: قص، كتابة، تحجيم | MIT-CMU (HPND) |
| [Wan2.1](https://github.com/Wan-Video/Wan2.1) | توليد فيديو قصير من نص أو صورة | Apache-2.0 |

### Video_Automation (المونتاج)

| الأداة | بتعمل إيه | الترخيص |
|---|---|---|
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | المحرك الأساسي: تجميع، قص، دمج، ترجمة، صوت | LGPL-2.1+ |
| [MoviePy](https://github.com/Zulko/moviepy) | تعديل الفيديو من بايثون بسهولة | MIT |
| [ffmpeg-python](https://github.com/kkroening/ffmpeg-python) | تكتب أوامر FFmpeg من بايثون | Apache-2.0 |
| [Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit) | برنامج ترجمة قوي، بيفهم العربي و RTL | MIT |
| [Kdenlive](https://github.com/KDE/kdenlive) | برنامج مونتاج كامل مجاني، بديل Premiere | GPL-3.0 |

> التراخيص دي خاصة بكود الأدوات. الموديلات نفسها (زي موديلات الصور والصوت) ليها تراخيص لوحدها، وبتختلف من موديل للتاني، فاقرا ترخيص الموديل قبل ما تستخدمه في شغل تجاري.

## إزاي تبدأ من الصفر (مفيش خبرة برمجة مطلوبة)

### 1) نزّل برنامجين بس

- **Python 3.11** من [python.org/downloads](https://www.python.org/downloads/). وقت التثبيت علّم على مربع **Add python.exe to PATH**، وبعدين Next لحد الآخر.
- **FFmpeg**: افتح PowerShell واكتب:
  ```powershell
  winget install Gyan.FFmpeg
  ```
  لو `winget` مش موجود، نزّل النسخة من [gyan.dev](https://www.gyan.dev/ffmpeg/builds/) وفك الضغط وحط مجلد `bin` في الـ PATH.

اتأكد إنهم اشتغلوا: افتح PowerShell واكتب `python --version` و`ffmpeg -version`. لو طلعوا أرقام، تمام.

### 2) نزّل المستودع

دوس على الزرار الأخضر **Code** فوق ← **Download ZIP** ← فك الضغط في أي مكان تحبه (مثلاً `D:\content`).

### 3) جهّز بيئة بايثون مرة واحدة

في PowerShell، وانت جوه مجلد المستودع:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install edge-tts faster-whisper rembg pillow
```

(لو ظهرلك خطأ في تفعيل البيئة، اكتب الأول: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` وبعدين جرّب تاني.)

### 4) اعمل أول فيديو

```powershell
# 1) حط السكريبت بتاعك في ملف نصي اسمه script.txt
python Audio\tts_edge.py --text script.txt --out voice_raw.mp3
bash Audio\clean_audio.sh voice_raw.mp3 voice_clean.wav
python Audio\transcribe.py --audio voice_clean.wav --out subs.srt

# 2) حط صور المشاهد في مجلد shots وسمّيها 01.png 02.png 03.png
# 3) عدّل الملف Video_Automation\project.example.json على مساراتك
python Video_Automation\make_video.py --config Video_Automation\project.example.json
```

هتلاقي الفيديو النهائي في `output/final.mp4`.

**ملاحظة لويندوز:** الأوامر اللي بتبدأ بـ `bash` محتاجة **Git for Windows** ([git-scm.com](https://git-scm.com/download/win))، وهو بيديك bash و git مع بعض. كل أمر bash في المستودع مكتوب جنبه بديل FFmpeg يشتغل في PowerShell على طول.

> على ماك أو لينكس نفس الخطوات، بدل `python` اكتب `python3`، وبدل `.\.venv\Scripts\Activate.ps1` اكتب `source .venv/bin/activate`.

## حاجات لازم تعرفها قبل ما تبدأ

- **توليد الصور محتاج كارت رسومات.** من غير كارت رسومات NVIDIA (تقريباً 6 جيجا رام للكارت أو أكتر، والأرقام دي بتختلف حسب الموديل) التوليد المحلي هيبقى بطيء جداً. البديل المجاني: Google Colab (نسخة مجانية) وتشغل عليه ComfyUI أو WebUI.
- **الصوت مش محتاج كارت رسومات.** `edge-tts` بيشتغل على أي جهاز، بس محتاج إنترنت وقت التوليد.
- **الترجمة العربية محتاجة خط عربي.** نزّل خط زي Cairo أو Amiri (مجانيين بترخيص SIL OFL)، حطه في `Video_Automation/fonts` وحدد اسمه في `burn_subtitles.sh`.
- **مفيش أسرار في المستودع.** الملف `.gitignore` بيمنع رفع الفيديوهات والموديلات والمفاتيح. متحطش باسوردات ولا توكنات في أي ملف هنا.
- **الأدوات مش كلها هتشتغل على أي جهاز.** بعضها محتاج كارت رسومات، وبعضها محتاج لينكس. ابدأ باللي محتاجه بس: `edge-tts` و FFmpeg و`rembg` بيكفوا فيديو كامل.

## المساهمة والتحديث

كل أداة ليها صفحتها على جيت هاب، وبتتحدث باستمرار. لو أداة بقت قديمة، شوف صفحتها وخد النسخة الأحدث. القوالب هنا مكتوبة بأوامر ثابتة عشان تشتغل معاك من غير تعديل كل مرة.
