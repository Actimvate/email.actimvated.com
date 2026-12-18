# -*- coding: utf-8 -*-
"""Bake a visible Actimvated watermark into the complete email design assets.

Clean masters live outside the public repo at:
    C:\\Users\\user\\actimvated-email-masters

Do not copy those masters into the repo, the web root or the deploy zip. The
repo is public, so anything placed here is downloadable by anyone.

Usage:
    python -X utf8 research/watermark_designs.py
    python -X utf8 research/watermark_designs.py "D:\\path\\to\\masters"
"""
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT_PATH = ROOT / "assets" / "fonts" / "InterTight-var.woff2"
OUT_DIR = ROOT / "assets" / "img"
DEFAULT_MASTERS = Path.home() / "actimvated-email-masters"

MAIN_TEXT = "ACTIMVATED"
SUB_TEXT = "EMAIL.ACTIMVATED.COM"
MAIN_SIZE = 36
SUB_SIZE = 12
TRACK_MAIN = 5
TRACK_SUB = 3
ROTATE = 28  # degrees clockwise so the mark climbs left to right
STEP_X = 430
STEP_Y = 560
FILL_ALPHA = 94
STROKE_ALPHA = 40


def load_font(size, weight=600):
    font = ImageFont.truetype(str(FONT_PATH), size)
    try:
        font.set_variation_by_axes([weight])
    except Exception:
        pass
    return font


def tracked_width(draw, text, font, tracking):
    return sum(draw.textlength(ch, font=font) + tracking for ch in text) - tracking


def draw_tracked(draw, text, x, y, font, tracking, fill, stroke_width=0, stroke_fill=None):
    cursor = x
    for ch in text:
        draw.text((cursor, y), ch, font=font, fill=fill, stroke_width=stroke_width, stroke_fill=stroke_fill)
        cursor += draw.textlength(ch, font=font) + tracking


def make_stamp():
    """Return one rotated RGBA watermark stamp.

    A white fill gives the mark weight on dark and photographic areas; a thin
    dark outline keeps it readable on white and cream areas where the fill
    blends into the background.
    """
    main_font = load_font(MAIN_SIZE, 600)
    sub_font = load_font(SUB_SIZE, 600)
    scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    main_w = tracked_width(scratch, MAIN_TEXT, main_font, TRACK_MAIN)
    sub_w = tracked_width(scratch, SUB_TEXT, sub_font, TRACK_SUB)
    box_w = int(max(main_w, sub_w)) + 60
    box_h = int(MAIN_SIZE * 1.25 + SUB_SIZE * 1.5 + 30)
    stamp = Image.new("RGBA", (box_w, box_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(stamp)
    draw_tracked(
        draw, MAIN_TEXT, (box_w - main_w) / 2, 10, main_font, TRACK_MAIN,
        (255, 255, 255, FILL_ALPHA), 1, (0, 0, 0, STROKE_ALPHA),
    )
    draw_tracked(
        draw, SUB_TEXT, (box_w - sub_w) / 2, 10 + MAIN_SIZE * 1.28, sub_font, TRACK_SUB,
        (255, 255, 255, FILL_ALPHA - 10), 1, (0, 0, 0, STROKE_ALPHA),
    )
    return stamp.rotate(ROTATE, expand=True, resample=Image.Resampling.BICUBIC)


def apply_watermark(image, stamp):
    base = image.convert("RGBA")
    width, height = base.size
    layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    stamp_w, stamp_h = stamp.size
    row = 0
    y = -stamp_h // 2
    while y < height + stamp_h:
        offset = stamp_w // 2 if row % 2 else 0
        x = -stamp_w // 2 - offset
        while x < width + stamp_w:
            layer.alpha_composite(stamp, (int(x), int(y)))
            x += STEP_X
        y += STEP_Y
        row += 1
    return Image.alpha_composite(base, layer).convert("RGB")


def main():
    masters = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT_MASTERS
    if not masters.is_dir():
        raise SystemExit(f"Masters folder not found: {masters}")
    files = sorted(masters.glob("work-*-full.webp"))
    if len(files) != 8:
        raise SystemExit(f"Expected 8 work-*-full.webp masters, found {len(files)} in {masters}")
    stamp = make_stamp()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for src in files:
        with Image.open(src) as image:
            marked = apply_watermark(image, stamp)
        dst = OUT_DIR / src.name
        marked.save(dst, "WEBP", quality=90, method=6)
        print(f"{src.name}: {src.stat().st_size // 1024}KB -> {dst.stat().st_size // 1024}KB ({marked.size[0]}x{marked.size[1]})")


if __name__ == "__main__":
    main()
