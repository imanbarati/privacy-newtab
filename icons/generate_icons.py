#!/usr/bin/env python3
"""Generate the SI monogram extension icons (16/32/48/128 px PNG) and the
blank (fully transparent) new-tab favicon.

Run from anywhere; output goes next to this script (icons/).

    pip install pillow
    python3 icons/generate_icons.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent

BG = (15, 23, 42, 255)           # #0f172a dark slate (matches extension palette)
FG = (56, 189, 248, 255)         # #38bdf8 light blue (matches extension accent)
FG_SMALL = (125, 211, 252, 255)  # lighter blue for tiny sizes

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/Library/Fonts/Arial Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
]


def font_for(size):
    for path in FONT_CANDIDATES:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    raise SystemExit("No bold sans font found; add a TTF path to FONT_CANDIDATES.")


def make_si_icon(px: int):
    """Render the SI monogram. Small sizes get a simplified treatment
    (no inner ring, larger + lighter lettering) to stay legible."""
    S = 512  # master render size
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # rounded-square background with a small margin
    margin = S // 16
    d.rounded_rectangle(
        [margin, margin, S - margin, S - margin],
        radius=S // 6,
        fill=BG,
    )

    small = px <= 32

    if not small:
        # subtle privacy shield hint: thin inner border in accent color
        inner = margin + S // 22
        d.rounded_rectangle(
            [inner, inner, S - inner, S - inner],
            radius=S // 7,
            outline=(56, 189, 248, 70),
            width=max(2, S // 160),
        )

    # "SI" lettering, centered and large
    font = font_for(int(S * (0.66 if small else 0.56)))
    text = "SI"
    bbox = d.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = (S - tw) / 2 - bbox[0]
    y = (S - th) / 2 - bbox[1]
    d.text((x, y), text, font=font, fill=FG_SMALL if small else FG)

    img.resize((px, px), Image.LANCZOS).save(OUT / f"icon{px}.png", "PNG")


def main():
    for size in (16, 32, 48, 128):
        make_si_icon(size)
        print(f"wrote icon{size}.png")

    # blank favicon: fully transparent 1x1 PNG
    Image.new("RGBA", (1, 1), (0, 0, 0, 0)).save(OUT / "favicon.png", "PNG")
    print("wrote favicon.png")


if __name__ == "__main__":
    main()
