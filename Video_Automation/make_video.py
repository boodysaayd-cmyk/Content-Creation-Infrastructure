#!/usr/bin/env python3
"""تجميع فيديو ستوري من صور + تعليق صوتي (+ ترجمة) باستخدام FFmpeg.

محتاج FFmpeg مثبت على الجهاز.

الاستخدام:
    python make_video.py --config project.example.json

شكل ملف الإعدادات: شوف project.example.json
"""
import argparse
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile


def require_ffmpeg():
    for tool in ("ffmpeg", "ffprobe"):
        if shutil.which(tool) is None:
            sys.exit(
                f"مش لاقي {tool}. نصّبه الأول: winget install Gyan.FFmpeg"
            )


def run(cmd):
    subprocess.run(cmd, check=True)


def media_duration(path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(result.stdout.strip())


def escape_for_filter(path):
    """تهريب مسار الملف عشان يشتغل جوه فلتر subtitles."""
    text = str(path).replace("\\", "/")
    for old, new in ((":", "\\:"), ("'", "\\'"), ("[", "\\["), ("]", "\\]")):
        text = text.replace(old, new)
    return text


def build_clip(image, out_path, seconds, width, height, fps, zoom, fade):
    frames = max(2, int(round(seconds * fps)))
    zoom_step = (zoom - 1.0) / (frames - 1)
    zoom_expr = f"min(1+{zoom_step:.8f}*on,{zoom})"
    filters = [
        f"scale={width}:{height}:force_original_aspect_ratio=increase",
        f"crop={width}:{height}",
        (
            f"zoompan=z='{zoom_expr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
            f":d={frames}:s={width}x{height}:fps={fps}"
        ),
        f"fade=t=in:st=0:d={fade}",
        f"fade=t=out:st={max(seconds - fade, 0):.3f}:d={fade}",
        "format=yuv420p",
    ]
    run([
        "ffmpeg", "-y",
        "-loop", "1", "-i", str(image),
        "-t", f"{seconds:.3f}",
        "-vf", ",".join(filters),
        "-r", str(fps), "-an",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
        str(out_path),
    ])


def main():
    parser = argparse.ArgumentParser(description="تجميع فيديو من صور وصوت")
    parser.add_argument("--config", required=True, help="ملف الإعدادات JSON")
    parser.add_argument("--keep-temp", action="store_true", help="يسيب ملفات الشغل المؤقتة")
    args = parser.parse_args()

    require_ffmpeg()

    config_path = pathlib.Path(args.config)
    config = json.loads(config_path.read_text(encoding="utf-8"))

    base_dir = config_path.parent
    images = [pathlib.Path(p) for p in config.get("images", [])]
    if not images:
        sys.exit("مفيش صور في الإعدادات (images)")
    for image in images:
        if not image.exists():
            sys.exit(f"مش لاقي الصورة: {image}")

    audio = pathlib.Path(config["audio"])
    if not audio.exists():
        sys.exit(f"مش لاقي ملف الصوت: {audio}")

    out = pathlib.Path(config.get("out", "output/final.mp4"))
    out.parent.mkdir(parents=True, exist_ok=True)

    width = int(config.get("width", 1080))
    height = int(config.get("height", 1920))
    fps = int(config.get("fps", 30))
    zoom = float(config.get("zoom", 1.08))
    fade = float(config.get("fade", 0.4))
    subtitles = config.get("subtitles")
    total = media_duration(audio)

    durations = config.get("durations")
    if durations:
        if len(durations) != len(images):
            sys.exit("عدد المدد في durations لازم يساوي عدد الصور")
        durations = [float(d) for d in durations]
    else:
        each = total / len(images)
        durations = [each] * len(images)

    temp_dir = pathlib.Path(tempfile.mkdtemp(prefix="video_"))
    try:
        clips = []
        for index, (image, seconds) in enumerate(zip(images, durations), start=1):
            clip = temp_dir / f"clip_{index:02d}.mp4"
            print(f"[{index}/{len(images)}] {image.name}  ({seconds:.2f} ثانية)")
            build_clip(image, clip, seconds, width, height, fps, zoom, fade)
            clips.append(clip)

        list_file = temp_dir / "clips.txt"
        list_file.write_text(
            "\n".join(f"file '{c.as_posix()}'" for c in clips), encoding="utf-8"
        )
        silent = temp_dir / "silent.mp4"
        run([
            "ffmpeg", "-y", "-f", "concat", "-safe", "0",
            "-i", str(list_file), "-c", "copy", str(silent),
        ])

        command = ["ffmpeg", "-y", "-i", str(silent), "-i", str(audio)]
        if subtitles:
            subs_path = pathlib.Path(subtitles)
            if not subs_path.exists():
                sys.exit(f"مش لاقي ملف الترجمة: {subs_path}")
            command += ["-vf", f"subtitles={escape_for_filter(subs_path)}"]
        command += [
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-preset", "medium", "-crf", "20",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart", "-shortest", str(out),
        ]
        print("بنعمل الفيديو النهائي...")
        run(command)
        print(f"تم: {out}")
    finally:
        if args.keep_temp:
            print(f"ملفات الشغل: {temp_dir}")
        else:
            shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
