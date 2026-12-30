"""Cuts the six styles used on the page out of the Recursive variable font. Usage: python cut.py Recursive.ttf"""

import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

STYLES = {
    "code": {"MONO": 1, "CASL": 1, "wght": 450, "slnt": 0, "CRSV": 0},
    "code-bold": {"MONO": 1, "CASL": 1, "wght": 750, "slnt": 0, "CRSV": 0},
    "code-cursive": {"MONO": 1, "CASL": 1, "wght": 480, "slnt": -15, "CRSV": 1},
    "read": {"MONO": 0, "CASL": 1, "wght": 430, "slnt": 0, "CRSV": 0},
    "read-bold": {"MONO": 0, "CASL": 1, "wght": 720, "slnt": 0, "CRSV": 0},
    "title": {"MONO": 0, "CASL": 1, "wght": 850, "slnt": 0, "CRSV": 0},
}


def cut(source: str, name: str, axes: dict[str, float]) -> None:
    face = instancer.instantiateVariableFont(TTFont(source), axes)
    options = subset.Options(layout_features=["kern", "rvrn", "calt", "ccmp"], hinting=False)
    cutter = subset.Subsetter(options)
    cutter.populate(unicodes=range(32, 127))
    cutter.subset(face)
    face.save(Path(__file__).parent / f"Recursive-{name}.ttf")


if __name__ == "__main__":
    for style, places in STYLES.items():
        cut(sys.argv[1], style, places)
