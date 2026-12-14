# fonts — الخطوط العربية للترجمة

حط هنا ملفات الخطوط اللي عايز تستخدمها في حرق الترجمة (ملفات `.ttf` أو `.otf`).

## خطوط مجانية مقترحة

| الخط | الشكل | الترخيص | من فين |
|---|---|---|---|
| Cairo | خط عربي حديث، واضح جداً على الموبايل | SIL OFL 1.1 | https://fonts.google.com/specimen/Cairo |
| Amiri | خط نسخ كلاسيكي أنيق | SIL OFL 1.1 | https://fonts.google.com/specimen/Amiri |
| Noto Naskh Arabic | خط نسخ واضح ومقروء | SIL OFL 1.1 | https://fonts.google.com/noto/specimen/Noto+Naskh+Arabic |

## إزاي تستخدمه

1. نزّل الخط وثبّته على الجهاز (كليك يمين على الملف ← Install).
2. شغّل الحرق باسم الخط:

```powershell
FONT_NAME=Cairo bash burn_subtitles.sh output/base.mp4 subs.srt output/final_subs.mp4
```

> ملفات الخطوط نفسها مش مرفوعة في المستودع، وكل واحد ليه ترخيصه الخاص. نزّلها من المصدر الرسمي.
