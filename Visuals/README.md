# Visuals — صور المشاهد

كل مشهد في الفيديو محتاج صورة. المجلد ده فيه الأدوات اللي بتعمل الصور وتظبطها.

## الأدوات

| الأداة | بتعمل إيه | الترخيص | الرابط |
|---|---|---|---|
| ComfyUI | واجهة توليد صور بعُقد، أشهر وأقوى واجهة مجانية | GPL-3.0 | https://github.com/Comfy-Org/ComfyUI |
| Stable Diffusion WebUI | واجهة سهلة لتوليد الصور وفيها API بنستخدمه | AGPL-3.0 | https://github.com/AUTOMATIC1111/stable-diffusion-webui |
| InvokeAI | واجهة توليد صور منظمة للمشاريع الطويلة | Apache-2.0 | https://github.com/invoke-ai/InvokeAI |
| Diffusers | مكتبة بايثون لتشغيل موديلات الصور والفيديو | Apache-2.0 | https://github.com/huggingface/diffusers |
| rembg | يشيل خلفية الصورة ويخليها شفافة | MIT | https://github.com/danielgatis/rembg |
| Real-ESRGAN | يكبّر الصورة ويوضّحها | BSD-3-Clause | https://github.com/xinntao/Real-ESRGAN |
| Pillow | تعديل الصور بالكود | MIT-CMU (HPND) | https://github.com/python-pillow/Pillow |
| Wan2.1 | توليد فيديو قصير من نص أو صورة | Apache-2.0 | https://github.com/Wan-Video/Wan2.1 |

## الملفات الجاهزة هنا

- `make_images.py` — يقرا `prompts.json` ويعمل صورة لكل مشهد عن طريق API بتاع WebUI.
- `remove_bg.py` — يشيل خلفية كل صور مجلد مرة واحدة.
- `prompts.example.json` — شكل ملف البرومبتات.

## التثبيت

```powershell
pip install pillow "rembg[cli]"
```

## الخطوات

1. نزّل **Stable Diffusion WebUI** أو **ComfyUI** وشغّله على جهازك (محتاج كارت رسومات).
2. شغّل WebUI بباراميتر `--api`، يعني في ملف `webui-user.bat` خلي السطر:
   `set COMMANDLINE_ARGS=--api`
3. جهّز `prompts.json` بوصف كل مشهد.
4. شغّل:
   ```powershell
   python make_images.py --prompts prompts.json --outdir shots
   ```
5. لو محتاج تشيل خلفية صور الشخصيات:
   ```powershell
   python remove_bg.py --indir shots --outdir shots_cutout
   ```

## لو مفيش كارت رسومات

استخدم Google Colab المجاني وشغّل عليه WebUI أو ComfyUI، ونزّل الصور على جهازك. باقي المراحل (الصوت والمونتاج) بتشتغل على جهاز عادي.

## نصائح للصور

- خلّي البرومبت إنجليزي لو الموديل إنجليزي، الوصف الإنجليزي بيطلع نتيجة أدق.
- خلي المقاس عمودي زي الفيديو: 1080×1920 أو 832×1216 لو الموديل SDXL.
- خلّي نفس الستايل في كل المشاهد (نفس الكلمات الوصفية) عشان الفيديو يبان مترابط.
- اكتب في البرومبت: `no text, no watermark` عشان تتجنب كتابة غلط على الصورة.
