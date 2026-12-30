"""Cuts the screenshot of cards.html into one picture per card."""

import sys
from pathlib import Path

from PIL import Image

NAMES = ["mentora", "spendid", "learnosaur", "tailr", "pelita", "inventory"]
WIDTH, HEIGHT, SCALE = 412, 420, 2
MARGIN = 4  # clear space around each card, so they never touch on the page


def main(sheet: str) -> None:
    assets = Path(__file__).parent.parent / "assets"
    image = Image.open(sheet).convert("RGBA")
    for i, name in enumerate(NAMES):
        left, top = (i % 2) * WIDTH * SCALE, (i // 2) * HEIGHT * SCALE
        card = image.crop((left, top, left + WIDTH * SCALE, top + HEIGHT * SCALE))
        framed = Image.new("RGBA", ((WIDTH + 2 * MARGIN) * SCALE, (HEIGHT + 2 * MARGIN) * SCALE))
        framed.paste(card, (MARGIN * SCALE, MARGIN * SCALE))
        target = assets / f"card-{name}.webp"
        framed.save(target, quality=88, method=6)
        print(f"{target.name}: {target.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main(sys.argv[1])
