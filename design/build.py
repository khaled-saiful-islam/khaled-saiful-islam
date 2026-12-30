"""Draws everything in assets/. Run it through build.sh."""

from pathlib import Path

import cards
import career
import hero
import keyboard
import words

ASSETS = Path(__file__).parent.parent / "assets"


def main() -> None:
    files = {"header.svg": hero.wide(), "header-phone.svg": hero.phone(), **cards.all_cards(),
             "career.svg": career.wide(), "career-phone.svg": career.phone(), "tools.svg": keyboard.wide(), "tools-phone.svg": keyboard.phone(), **words.files()}
    for name, content in files.items():
        (ASSETS / name).write_text(content)
        print(f"{name}: {len(content) // 1024} KB")


if __name__ == "__main__":
    main()
