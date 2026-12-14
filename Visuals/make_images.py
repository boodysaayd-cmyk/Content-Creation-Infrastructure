#!/usr/bin/env python3
"""توليد صور المشاهد عن طريق واجهة Stable Diffusion WebUI (AUTOMATIC1111).

قبل التشغيل:
    شغّل WebUI بباراميتر --api (شوف Visuals/README.md)

ملف البرومبتات ممكن يكون قائمة بسيطة:
    ["a dark alley at night, cinematic", "an old notebook on a table, cinematic"]

أو قائمة فيها تفاصيل:
    [{"prompt": "...", "negative": "...", "seed": 1234}]

الاستخدام:
    python make_images.py --prompts prompts.json --outdir shots
    python make_images.py --prompts prompts.json --outdir shots --width 832 --height 1216
"""
import argparse
import base64
import json
import pathlib
import sys
import urllib.error
import urllib.request

DEFAULT_NEGATIVE = (
    "text, watermark, logo, signature, extra fingers, deformed hands, "
    "blurry, low quality, duplicate"
)


def generate(api_url, prompt, negative, width, height, steps, cfg, seed, timeout):
    payload = json.dumps({
        "prompt": prompt,
        "negative_prompt": negative,
        "width": width,
        "height": height,
        "steps": steps,
        "cfg_scale": cfg,
        "seed": seed,
    }).encode("utf-8")
    request = urllib.request.Request(
        api_url, data=payload, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = json.load(response)
    return base64.b64decode(data["images"][0])


def main():
    parser = argparse.ArgumentParser(description="توليد صور المشاهد من WebUI")
    parser.add_argument("--prompts", required=True, help="ملف JSON فيه برومبتات المشاهد")
    parser.add_argument("--outdir", default="shots", help="مجلد الصور الناتجة")
    parser.add_argument("--api", default="http://127.0.0.1:7860/sdapi/v1/txt2img")
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)
    parser.add_argument("--steps", type=int, default=28)
    parser.add_argument("--cfg", type=float, default=6.5)
    parser.add_argument("--seed", type=int, default=-1, help="-1 يعني عشوائي")
    parser.add_argument("--timeout", type=int, default=900)
    args = parser.parse_args()

    prompts = json.loads(pathlib.Path(args.prompts).read_text(encoding="utf-8"))
    if isinstance(prompts, dict):
        prompts = prompts.get("prompts", [])
    if not prompts:
        sys.exit("ملف البرومبتات فاضي")

    outdir = pathlib.Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    for index, item in enumerate(prompts, start=1):
        if isinstance(item, str):
            item = {"prompt": item}
        prompt = item["prompt"]
        negative = item.get("negative", DEFAULT_NEGATIVE)
        seed = item.get("seed", args.seed)
        target = outdir / f"{index:02d}.png"
        print(f"[{index}/{len(prompts)}] {prompt[:70]}...")
        try:
            image_bytes = generate(
                args.api, prompt, negative, args.width, args.height,
                args.steps, args.cfg, seed, args.timeout,
            )
        except urllib.error.URLError as error:
            sys.exit(
                f"مش قادر أوصل لـ WebUI على {args.api}\n"
                f"اتأكد إنه شغال بباراميتر --api. الخطأ: {error}"
            )
        target.write_bytes(image_bytes)
        print(f"      تم: {target}")

    print(f"خلصت {len(prompts)} صورة في {outdir}")


if __name__ == "__main__":
    main()
