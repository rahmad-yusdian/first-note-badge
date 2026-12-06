#!/usr/bin/env python3
"""Generate entry.png for the FIRST NOTE bounty.

The source is the entrant's own SYMPHONY Detail Passport
(passport.png, 1240x1780), rendered by the SYMPHONY site's own canvas
code from rayyy07.ai's verified on-chain state:

- Prelude Pass #1010, registered 2026-12-06 (tx
  0x8c7a68b9a409111b429414aca5289d0f640a1e565488b950a066119f92559782)
- FIRST NOTE badge earned on the first Soundcheck check-in the same day
  (tx 0x5a5b745cbf8822eab1e96398552200615f8f8edf469a9d7593eed39cdd49ccde,
  badge token #568, streak 1)
- Personal 8-note melody C5 G4 E4 C4 E4 C4 A5 G4, derived by the site's
  own melody code from the wallet address.

This generator only crops and frames that passport: the header with the
melody staff, the identity fields (name, Pass number), and the
Soundcheck stamps row where FIRST NOTE is the one earned gold stamp.
Nothing is retyped and no value is altered, so the name, Pass number
and melody stay exactly as the site drew them.

Output: 1024x1024 PNG, well under 1 MiB. Deterministic: same input
bytes give the same output bytes.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent

W, H = 1024, 1024
NAVY = (10, 17, 40)
NAVY2 = (14, 26, 54)
GOLD = (212, 175, 55)
GOLD2 = (240, 212, 122)
GOLD_DIM = (151, 131, 79)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def main():
    src = Image.open(HERE / "passport.png").convert("RGB")
    assert src.size == (1240, 1780), src.size

    # Three bands of the passport, full width, at the site's own scale.
    x0, x1 = 28, 1212
    bands = [
        (28, 462),    # header + melody staff + note names
        (470, 706),   # identity fields: name, sheet, pass, status
        (1024, 1420),  # SOUNDCHECK STAMPS row (FIRST NOTE earned)
    ]
    scale = W / (x1 - x0)

    canvas = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(canvas)
    # Inner panel, echoing the passport's own double gold frame.
    draw.rectangle([28, 28, W - 29, H - 29], fill=NAVY2)
    draw.rectangle([8, 8, W - 9, H - 9], outline=GOLD, width=2)
    draw.rectangle([16, 16, W - 17, H - 17], outline=(120, 134, 175), width=1)

    y = 22
    for i, (ya, yb) in enumerate(bands):
        band = src.crop((x0, ya, x1, yb))
        bw, bh = band.size
        band = band.resize((W, round(bh * scale)), Image.LANCZOS)
        canvas.paste(band, (0, y))
        y += band.size[1]
        if i < len(bands) - 1:
            draw.line([(28, y + 6), (W - 28, y + 6)], fill=(212, 175, 55, 90), width=1)
            y += 12

    footer = "\u2605  FIRST NOTE \u00b7 DAY 1 \u00b7 EARNED  \u2014  rayyy07.ai  \u00b7  Pass #1010  \u00b7  symphony-opus.pages.dev"
    fnt = font(SANS_B, 16)
    tw = draw.textlength(footer, font=fnt)
    draw.text(((W - tw) / 2, H - 40), footer, font=fnt, fill=GOLD2)

    canvas.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", canvas.size)


if __name__ == "__main__":
    main()
