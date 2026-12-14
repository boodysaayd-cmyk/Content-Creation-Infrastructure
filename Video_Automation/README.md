# Video_Automation — المونتاج وحرق الترجمة

هنا بتتجمع كل حاجة: الصور + الصوت + الترجمة = فيديو واحد جاهز للنشر.

## الأدوات

| الأداة | بتعمل إيه | الترخيص | الرابط |
|---|---|---|---|
| FFmpeg | المحرك الأساسي: تجميع، قص، دمج، حرق ترجمة، صوت | LGPL-2.1+ | https://github.com/FFmpeg/FFmpeg |
| MoviePy | تعديل الفيديو من بايثون بسهولة | MIT | https://github.com/Zulko/moviepy |
| ffmpeg-python | تكتب أوامر FFmpeg من بايثون | Apache-2.0 | https://github.com/kkroening/ffmpeg-python |
| Subtitle Edit | برنامج ترجمة قوي، بيفهم العربي و RTL | MIT | https://github.com/SubtitleEdit/subtitleedit |
| Kdenlive | برنامج مونتاج كامل مجاني | GPL-3.0 | https://github.com/KDE/kdenlive |

## الملفات الجاهزة هنا

- `make_video.py` — يجمع الصور والصوت في فيديو عمودي، مع زوم خفيف وفيد إن/أوت.
- `burn_subtitles.sh` — يحرق الترجمة على الفيديو بخط عربي واضح.
- `project.example.json` — ملف الإعدادات اللي بتعدله لكل فيديو.

## التثبيت

محتاج FFmpeg بس. اتأكد:

```powershell
ffmpeg -version
```

لو مش موجود: `winget install Gyan.FFmpeg`

## تشغيل أول فيديو

1. حط صور المشاهد في مجلد `shots` وسمّيها `01.png` `02.png` `03.png`.
2. حط الصوت في `voice_clean.wav`.
3. عدّل `project.example.json` على مساراتك.
4. شغّل:

```powershell
python make_video.py --config project.example.json
```

هتلاقي الفيديو في `output/final.mp4`.

## حرق الترجمة

```powershell
bash burn_subtitles.sh output/base.mp4 subs.srt output/final_subs.mp4
```

المقاسات بتتظبط بالبكسل، والسكربت بيحوّلها لوحدها:

```powershell
FONT_SIZE_PX=72 MARGIN_PX=240 bash burn_subtitles.sh output/base.mp4 subs.srt output/final_subs.mp4
```

### الخط العربي مهم

FFmpeg بيستخدم خط من النظام. لو الترجمة العربية طلعت مربعات، نزّل خط عربي زي **Cairo** أو **Amiri** (مجانيين بترخيص SIL OFL)، ثبّته على ويندوز (كليك يمين على ملف الخط ← Install)، وبعدها:

```powershell
FONT_NAME=Cairo bash burn_subtitles.sh output/base.mp4 subs.srt output/final_subs.mp4
```

### لو مش عندك bash على ويندوز

نزّل **Git for Windows** من [git-scm.com](https://git-scm.com/download/win) وهتلاقي bash جاهز. أو استخدم أمر FFmpeg ده في PowerShell على طول:

```powershell
ffmpeg -y -i output/base.mp4 -vf "subtitles=subs.srt:force_style='FontName=Cairo,FontSize=11,Outline=2,Alignment=2,MarginV=33'" -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a copy output/final_subs.mp4
```

> الأرقام في `FontSize` و`MarginV` مش بكسل: وحدة السكربت = 288، فـ `FontSize=11` معناها حوالي 73 بكسل في فيديو 1920، و`MarginV=33` معناها حوالي 220 بكسل من تحت.

## إعدادات ملف project.json

| المفتاح | معناه |
|---|---|
| `images` | قائمة مسارات الصور بالترتيب |
| `audio` | ملف التعليق الصوتي |
| `subtitles` | ملف الترجمة (اختياري، سيبه فاضي لو مش عايز) |
| `out` | مسار الفيديو الناتج |
| `width` / `height` | مقاس الفيديو (1080×1920 للريلز) |
| `fps` | عدد الإطارات في الثانية |
| `zoom` | مقدار الزوم الخفيف (1.0 يعني مفيش زوم) |
| `fade` | مدة الفيد إن/أوت بالثواني |
| `durations` | مدة كل صورة بالثواني (اختياري، لو سبتها فاضية الصور بتتقسم بالتساوي على طول الصوت) |
