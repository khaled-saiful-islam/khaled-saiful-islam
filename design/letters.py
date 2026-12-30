"""Text as drawn shapes, because GitHub doesn't load fonts. The typeface is Recursive, in six styles."""

import re
from functools import lru_cache
from pathlib import Path
from typing import NamedTuple

import uharfbuzz as hb

FONTS = Path(__file__).parent / "fonts"
CODE, BOLD, CURSIVE, READ, STRONG, TITLE = "c", "b", "i", "s", "m", "t"
FILES = {CODE: "code", BOLD: "code-bold", CURSIVE: "code-cursive", READ: "read", STRONG: "read-bold", TITLE: "title"}
Span = tuple[str, ...]  # some code, its colour, and its style if that isn't CODE


class Letter(NamedTuple):
    glyph: int
    x: int


@lru_cache
def face(style: str) -> hb.Font:
    return hb.Font(hb.Face(hb.Blob.from_file_path(str(FONTS / f"Recursive-{FILES[style]}.ttf"))))


@lru_cache(maxsize=None)
def shape(value: str, style: str) -> tuple[tuple[Letter, ...], int]:
    """The letters with their places, and the full width, in font units."""
    line = hb.Buffer()
    line.add_str(value)
    line.guess_segment_properties()
    hb.shape(face(style), line, {"dlig": False, "liga": False})
    out, at = [], 0
    for info, place in zip(line.glyph_infos, line.glyph_positions):
        out.append(Letter(info.codepoint, at + place.x_offset))
        at += place.x_advance
    return tuple(out), at


@lru_cache(maxsize=None)
def outline(style: str, glyph: int) -> str:
    """The shape of one letter, the right way up for SVG."""
    pen = hb.DrawFuncs()
    out: list[str] = []
    pen.set_move_to_func(lambda x, y, _: out.append(f"M{x:.0f} {-y:.0f}"))
    pen.set_line_to_func(lambda x, y, _: out.append(f"L{x:.0f} {-y:.0f}"))
    pen.set_quadratic_to_func(lambda a, b, x, y, _: out.append(f"Q{a:.0f} {-b:.0f} {x:.0f} {-y:.0f}"))
    pen.set_cubic_to_func(lambda a, b, c, d, x, y, _: out.append(f"C{a:.0f} {-b:.0f} {c:.0f} {-d:.0f} {x:.0f} {-y:.0f}"))
    pen.set_close_path_func(lambda _: out.append("Z"))
    face(style).draw_glyph(glyph, pen, None)
    return "".join(out)


def measure(value: str, size: float, style: str = CODE) -> float:
    return shape(value, style)[1] * size / face(style).face.upem


def advance(size: float) -> float:
    """How wide one character of code is. The same for all of them."""
    return measure("a", size)


def text(value: str, x: float, y: float, size: float, fill: str, *, bold: bool = False, style: str = "", anchor: str = "start") -> str:
    """A line of text, drawn from shared letter shapes so files stay small."""
    style = style or (BOLD if bold else CODE)
    left = x - {"start": 0, "middle": 0.5, "end": 1}[anchor] * measure(value, size, style)
    uses = "".join(f'<use href="#{style}{glyph}" x="{at}"/>' for glyph, at in shape(value, style)[0] if outline(style, glyph))
    return f'<g fill="{fill}" transform="translate({left:.1f} {y:.1f}) scale({size / face(style).face.upem:.5f})">{uses}</g>'


def code(spans: list[Span], x: float, y: float, size: float) -> str:
    """One line of code in several colours."""
    out, at = [], x
    for value, colour, *style in spans:
        out.append(text(value, at, y, size, colour, style=style[0] if style else CODE))
        at += advance(size) * len(value)
    return "".join(out)


def length(spans: list[Span]) -> int:
    return sum(len(span[0]) for span in spans)


def prose(words: str, x: float, y: float, width: float, size: float, leading: float, fill: str, strong: str) -> tuple[str, int]:
    """A wrapped paragraph. **Two stars** make words bold. Also gives the number of lines."""
    pieces = [(piece, STRONG if i % 2 else READ) for i, piece in enumerate(words.split("**"))]
    atoms = [(atom, style) for piece, style in pieces for atom in re.findall(r"\s+|\S+", piece)]
    lines: list[list[tuple[str, str]]] = [[]]
    room = width
    for i, (atom, style) in enumerate(atoms):
        if atom.isspace():
            continue
        spaced = bool(lines[-1]) and i > 0 and atoms[i - 1][0].isspace()
        need = measure(f" {atom}" if spaced else atom, size, style)
        if spaced and need > room:
            lines, room, spaced = [*lines, []], width, False
        lines[-1].append((f" {atom}" if spaced else atom, style))
        room -= need
    out = []
    for n, line in enumerate(lines):
        at = x
        for run, style in line:
            out.append(text(run, at, y + n * leading, size, strong if style == STRONG else fill, style=style))
            at += measure(run, size, style)
    return "".join(out), len(lines)


def shapes(drawing: str) -> str:
    """The letter shapes a drawing uses, for its <defs>."""
    used = sorted(set(re.findall(r'href="#([a-z])(\d+)"', drawing)))
    return "".join(f'<path id="{style}{glyph}" d="{outline(style, int(glyph))}"/>' for style, glyph in used)
