"""The career as a git graph: jobs on the main branch, own products branching off it."""

import json
from pathlib import Path

from letters import READ, STRONG, Span, code, measure, text
from picture import frames
from theme import ACCENTS, BACK, CYAN, DIM, GREEN, SOFT, TEXT, YELLOW, window

FACTS = json.loads((Path(__file__).parent / "facts.json").read_text())
COMMAND = "git log --graph career"

# Newest first. Dates of the branches are the first commits.
BRANCHES = [
    ("learnosaur", "Dec 2026", "Practice games made by parents"),
    ("spendid", "Oct 2026", "What you can safely spend today"),
    ("tailr", "Oct 2026", "Jobs that match your CV"),
    ("mentora", "Sep 2026", "Teachers, students and buddies"),
    ("pelita", "Sep 2026", "A chatbot for any model"),
]
JOBS = [
    ("2025", "AI Product Engineer", "YTL AI Labs"),
    ("2022", "Senior Software Engineer", "FrogAsia, a YTL company"),
    ("2018", "Software Engineer", "MetaCloud, Sunway Group"),
    ("2017", "Senior Software Engineer, Technical Lead", "BJIT, Dhaka"),
    ("2014", "Software Engineer", "BJIT, Dhaka"),
    ("2012", "Software Developer", "Instalogic, Dhaka"),
    ("2010", "IT Officer", "Apex Pharma and Transcom"),
    ("2006", "Initial commit: CSE degree", "East West University"),
]


def style(rows: int) -> str:
    shown = "".join(f".w{i}{{animation-delay:{(rows - 1 - i) * 0.13:.2f}s}}" for i in range(rows))
    return (
        ".trunk,.limb{stroke-dasharray:1;animation:grow 1.4s cubic-bezier(.4,0,.3,1) both}.limb{animation-duration:1s}"
        ".dot{animation:show .5s both;transform-box:fill-box;transform-origin:center}" + shown
        + ".pulse{stroke-dasharray:.035 2;animation:run 7s linear infinite both}"
        + ".head{opacity:0;animation:beat 2s ease-in-out 1.4s infinite;transform-box:fill-box;transform-origin:center}"
        + frames("grow", {"0": "stroke-dashoffset:1", "100": "stroke-dashoffset:0"})
        + frames("show", {"0": "transform:scale(0)", "100": "transform:none"})
        + frames("run", {"0": "stroke-dashoffset:.04", "62,100": "stroke-dashoffset:-1.040"})
        + frames("beat", {"0,100": "transform:none;opacity:.55", "50": "transform:scale(1.500);opacity:0"})
        + "@media (prefers-reduced-motion:reduce){.pulse{display:none}}"
    )


def graph(width: int, step: float, lane: float, wide: bool) -> str:
    rows = len(BRANCHES) + len(JOBS)
    top, trunk = 108.0, 38.0
    y, place = [], top
    for i in range(rows):
        place += 14 if i == len(BRANCHES) else 0
        y.append(place)
        folded = not wide and i >= len(BRANCHES) and len(split(JOBS[i - len(BRANCHES)][1], 26)) > 1
        place += step + (19 if folded else 0)
    fork, root = y[len(BRANCHES)], y[-1]
    height = int(root + (36 if wide else 70))
    words = trunk + lane * len(BRANCHES) + (30 if wide else 22)
    lines, pulses, dots, labels = [], [], [], []

    lines.append(f'<path class="trunk" pathLength="1" d="M{trunk} {root}V{fork}" stroke="{YELLOW}"/>')
    for i, (key, when, what) in enumerate(BRANCHES):
        order = len(BRANCHES) - 1 - i
        x = trunk + lane * (order + 1)
        curve = f"C{trunk} {fork - 34:g} {x:g} {fork - 14:g} {x:g} {fork - 52:g}V{y[i]:g}"
        delay = 1.3 + order * 0.16
        lines.append(f'<path class="limb" pathLength="1" style="animation-delay:{delay:.2f}s" d="M{trunk} {fork:g}{curve}" stroke="{ACCENTS[key]}"/>')
        pulses.append(f'<path class="pulse" pathLength="1" style="animation-delay:{3 + order * 1.4:.1f}s" d="M{trunk} {root:g}V{fork:g}{curve}"/>')
        dots.append(f'<circle class="dot w{i}" cx="{x:g}" cy="{y[i]:g}" r="7.500" fill="{BACK}" stroke="{ACCENTS[key]}" stroke-width="4"/>')
        total = FACTS[key]["commits"]
        labels.append(row(i, y[i], words, width, wide, when, key.capitalize(), what, ACCENTS[key], f"{total} commits"))
    for j, (when, role, place) in enumerate(JOBS):
        i = j + len(BRANCHES)
        dots.append(f'<circle class="dot w{i}" cx="{trunk}" cy="{y[i]:g}" r="7.500" fill="{BACK}" stroke="{YELLOW}" stroke-width="4"/>')
        labels.append(row(i, y[i], words, width, wide, when, role, place, TEXT, place))
    beat = f'<circle class="head" cx="{trunk}" cy="{fork:g}" r="13" fill="{YELLOW}"/>'
    title = "Career. " + ". ".join(f"{a}: {b}, {c}" for a, b, c in JOBS)
    prompt = code([("~", CYAN), (" $ ", GREEN), (COMMAND, TEXT)], 26, 68, 15 if wide else 14)
    drawing = (
        f'<g fill="none" stroke-width="3.500" stroke-linecap="round">{"".join(lines)}<g stroke="#fff" stroke-width="4.500">{"".join(pulses)}</g></g>'
        f'{beat}{"".join(dots)}{"".join(labels)}{prompt}'
    )
    return window(width, height, "career.log", drawing, style(rows), title)


def row(i: int, y: float, x: float, width: int, wide: bool, when: str, main: str, detail: str, colour: str, right: str) -> str:
    branch = i < len(BRANCHES)
    if wide:
        name = text(main, x + 88, y + 5, 16.5, colour, style=STRONG)
        if i == len(BRANCHES):
            head: list[Span] = [("(", YELLOW), ("HEAD -> ", CYAN), ("main", GREEN), (")", YELLOW)]
            name += code(head, x + 88 + measure(main, 16.5, STRONG) + 14, y + 5, 14)
        if branch:
            name += text(detail, x + 196, y + 5, 16, SOFT, style=READ)
        return f'<g>{text(when, x, y + 5, 14, DIM)}{name}{text(right, width - 26, y + 5, 16, SOFT, style=READ, anchor="end")}</g>'
    lines = split(main, 26)
    out = [text(line, x, y + 5 + n * 20, 17.5, colour, style=STRONG) for n, line in enumerate(lines)]
    out.append(text(f"{when}, {right}", x, y + 5 + len(lines) * 20, 15.5, SOFT, style=READ))
    return f'<g>{"".join(out)}</g>'


def split(words: str, most: int) -> list[str]:
    lines = [""]
    for word in words.split():
        longer = f"{lines[-1]} {word}".strip()
        if len(longer) <= most:
            lines[-1] = longer
        else:
            lines.append(word)
    return lines


def wide() -> str:
    return graph(828, 38, 23, True)


def phone() -> str:
    return graph(412, 62, 17, False)
