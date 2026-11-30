"""Generate the companion figure with Pillow and system Arial on macOS."""
from math import sqrt
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

TITLE_FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
BODY_FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"

frames = []
for disc, name, real, imag, norms in [
    (-3, "Eisenstein lattice", .5, sqrt(3) / 2, (1, 1)),
    (-4, "Gaussian lattice", 0, 1, (1, 2)),
    (-7, "Quadratic integer ring", .5, sqrt(7) / 2, (2, 2)),
]:
    frame = Image.new("RGB", (780, 490), "#14243e")
    draw = ImageDraw.Draw(frame)

    def coord(x, y):
        return 390 + 50 * x, 258 - 50 * y

    draw.line((30, 258, 750, 258), fill="#395574")
    draw.line((390, 102, 390, 413), fill="#395574")
    draw.polygon(
        [coord(0, 0), coord(1, 0), coord(1 + real, imag), coord(real, imag)],
        fill="#224c65", outline="#4dd7ca", width=2,
    )
    for n in range(-3, 4):
        for m in range(-8, 9):
            x, y = coord(m + n * real, n * imag)
            if 32 < x < 748 and 100 < y < 418:
                draw.ellipse((x-3, y-3, x+3, y+3), fill="#a7b7cf")
    for a, b, label in [(0, 0, "0"), (1, 0, "1"), (real, imag, "λ")]:
        x, y = coord(a, b)
        draw.ellipse((x-6, y-6, x+6, y+6), fill="#f9bc69")
        draw.text((x+8, y-21), label, font=ImageFont.truetype(BODY_FONT, 18), fill="#f9bc69")
    draw.text((30, 25), name, font=ImageFont.truetype(TITLE_FONT, 38), fill="white")
    draw.text(
        (30, 73), f"Discriminant {disc}", font=ImageFont.truetype(BODY_FONT, 20),
        fill="#a7b7cf",
    )
    draw.text(
        (30, 450), f"Quotient sizes |λ|² = {norms[0]} and |1−λ|² = {norms[1]}",
        font=ImageFont.truetype(BODY_FONT, 23), fill="#4dd7ca",
    )
    frames.append(frame)
outfile = Path(__file__).with_name("lattices.gif")
frames[0].save(outfile, save_all=True, append_images=frames[1:], duration=1550, loop=0)
