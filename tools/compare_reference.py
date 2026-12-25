#!/usr/bin/env python3
"""Create a reference/render comparison board without modifying either input."""
import argparse
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference", required=True, type=Path)
    p.add_argument("--render", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--alpha", type=float, default=0.5, help="Render opacity in overlay (0..1)")
    args = p.parse_args()
    if not 0.0 <= args.alpha <= 1.0:
        p.error("--alpha must be between 0 and 1")
    for f in (args.reference, args.render):
        if not f.is_file():
            p.error(f"Input file does not exist: {f}")
    ref = Image.open(args.reference).convert("RGB")
    ren = Image.open(args.render).convert("RGB")
    # Fit both into a shared canvas while preserving aspect ratio.
    w = max(ref.width, ren.width)
    h = max(ref.height, ren.height)
    def fit(img):
        scale = min(w / img.width, h / img.height)
        size = (max(1, round(img.width * scale)), max(1, round(img.height * scale)))
        resized = img.resize(size, Image.Resampling.LANCZOS)
        canvas = Image.new("RGB", (w, h), (32, 32, 32))
        canvas.paste(resized, ((w-size[0])//2, (h-size[1])//2))
        return canvas
    a, b = fit(ref), fit(ren)
    overlay = Image.blend(a, b, args.alpha)
    diff = ImageChops.difference(a, b)
    # Amplify subtle differences for visibility; keep original inputs untouched.
    diff = diff.point(lambda v: min(255, v * 3))
    label_h = 42
    board = Image.new("RGB", (w * 2, (h + label_h) * 2), (18, 18, 18))
    draw = ImageDraw.Draw(board)
    panels = [(a, "REFERENCE", 0, 0), (b, "RENDER", w, 0),
              (overlay, f"OVERLAY alpha={args.alpha:.2f}", 0, h+label_h),
              (diff, "AMPLIFIED PIXEL DIFFERENCE (3x)", w, h+label_h)]
    for img, label, x, y in panels:
        draw.text((x+12, y+12), label, fill=(245, 245, 245))
        board.paste(img, (x, y+label_h))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    board.save(args.output)
    mae = sum(sum(px) for px in ImageChops.difference(a, b).getdata()) / (w*h*3)
    print(f"Saved: {args.output}")
    print(f"Aligned canvas: {w}x{h}; mean absolute RGB difference: {mae:.3f}/255")
    print("Note: pixel difference is not a geometry or quality score.")

if __name__ == "__main__":
    main()
