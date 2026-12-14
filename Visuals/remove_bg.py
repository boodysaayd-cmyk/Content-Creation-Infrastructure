#!/usr/bin/env python3
"""شيل خلفية كل صور مجلد مرة واحدة (rembg).

التثبيت:
    pip install "rembg[cli]" pillow

الاستخدام:
    python remove_bg.py --indir shots --outdir shots_cutout
"""
import argparse
import pathlib
import sys

try:
    from PIL import Image
    from rembg import remove
except ImportError:
    sys.exit('مش لاقي المكتبات. اكتب: pip install "rembg[cli]" pillow')

SUPPORTED = {".png", ".jpg", ".jpeg", ".webp"}


def main():
    parser = argparse.ArgumentParser(description="شيل خلفية الصور")
    parser.add_argument("--indir", required=True, help="مجلد الصور الأصلية")
    parser.add_argument("--outdir", default="shots_cutout", help="مجلد الصور بعد شيل الخلفية")
    args = parser.parse_args()

    indir = pathlib.Path(args.indir)
    outdir = pathlib.Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    files = sorted(p for p in indir.iterdir() if p.suffix.lower() in SUPPORTED)
    if not files:
        sys.exit(f"مفيش صور في {indir}")

    for index, path in enumerate(files, start=1):
        print(f"[{index}/{len(files)}] {path.name}")
        image = Image.open(path)
        result = remove(image)
        result.save(outdir / f"{path.stem}.png")

    print(f"خلصت {len(files)} صورة في {outdir}")


if __name__ == "__main__":
    main()
