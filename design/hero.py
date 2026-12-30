"""The header: a code editor that types the profile, and a terminal that prints the name."""

from letters import CURSIVE, Span, advance, code, length, text
from theme import (
    BACK, BLINK, BLUE, CYAN, DEEP, DIM, EDGE, GREEN, ORANGE, PINK, PURPLE, RAISED, RED, SOFT, TEXT, TYPE, YELLOW, typed, window,
)

LABEL = "Khaled Saiful Islam, AI Product Engineer at YTL AI Labs, Kuala Lumpur"
BLOCKS = [  # "KHALED", as a terminal prints it
    "██╗  ██╗██╗  ██╗ █████╗ ██╗     ███████╗██████╗ ",
    "██║ ██╔╝██║  ██║██╔══██╗██║     ██╔════╝██╔══██╗",
    "█████╔╝ ███████║███████║██║     █████╗  ██║  ██║",
    "██╔═██╗ ██╔══██║██╔══██║██║     ██╔══╝  ██║  ██║",
    "██║  ██╗██║  ██║██║  ██║███████╗███████╗██████╔╝",
    "╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝╚═════╝ ",
]


def key(name: str, value: list[Span]) -> list[Span]:
    return [(f"  {name}", RED), (": ", CYAN), *value, (",", SOFT)]


def string(value: str) -> Span:
    return (f'"{value}"', GREEN)


WIDE = [
    [("import", PURPLE, CURSIVE), (" { ", CYAN), ("agents, rag, evals", TEXT), (" } ", CYAN), ("from", PURPLE, CURSIVE), (" ", TEXT), string("./toolbox"), (";", SOFT)],
    [],
    [("export const", PURPLE, CURSIVE), (" khaled", BLUE), (": ", CYAN), ("Engineer", YELLOW), (" = {", CYAN)],
    key("name", [string("Khaled Saiful Islam")]),
    key("role", [string("AI Product Engineer")]),
    key("work", [string("YTL AI Labs, Kuala Lumpur")]),
    key("years", [("14", ORANGE)]),
    key("builds", [("[", CYAN), ("agents, rag, evals", TEXT), ("]", CYAN)]),
    key("live", [("[", CYAN), string("mentora.stream"), (", ", SOFT), string("spendid.stream"), ("]", CYAN)]),
    [("};", CYAN)],
    [],
    [("khaled", BLUE), (".", CYAN), ("ship", YELLOW), ("();", CYAN), ("  // design it, build it, run it", DIM, CURSIVE)],
]
PHONE = [
    *WIDE[2:8],
    [("  live", RED), (": [", CYAN)],
    [("    ", TEXT), string("mentora.stream"), (",", SOFT)],
    [("    ", TEXT), string("spendid.stream"), (",", SOFT)],
    [("  ]", CYAN), (",", SOFT)],
    [("};", CYAN)],
    [("khaled", BLUE), (".", CYAN), ("ship", YELLOW), ("();", CYAN)],
]
TREE = [  # depth, name, colour, mark
    (0, "khaled-saiful-islam", TEXT, "v"), (1, "projects", SOFT, "v"),
    (2, "mentora", PURPLE, ">"), (2, "spendid", BLUE, ">"), (2, "learnosaur", GREEN, ">"), (2, "tailr", PINK, ">"), (2, "pelita", ORANGE, ">"),
    (1, "career.log", SOFT, ""), (1, "khaled.ts", TEXT, "*"), (1, "stack.json", SOFT, ""), (1, "toolbox.ts", SOFT, ""),
]


def name_blocks(x: float, y: float, w: float, h: float) -> tuple[str, str]:
    """The big name: solid blocks, and the thin double lines behind them."""
    solid, lines = [], []
    a, b = 0.36, 0.64
    strokes = {
        "═": [(0, a, 1, a), (0, b, 1, b)], "║": [(a, 0, a, 1), (b, 0, b, 1)],
        "╗": [(0, a, b, a), (b, a, b, 1), (0, b, a, b), (a, b, a, 1)], "╔": [(1, a, a, a), (a, a, a, 1), (1, b, b, b), (b, b, b, 1)],
        "╝": [(0, b, b, b), (b, b, b, 0), (0, a, a, a), (a, a, a, 0)], "╚": [(1, b, a, b), (a, b, a, 0), (1, a, b, a), (b, a, b, 0)],
    }
    for r, line in enumerate(BLOCKS):
        for c, mark in enumerate(line):
            left, top = x + c * w, y + r * h
            if mark == "█":
                solid.append(f"M{left:.1f} {top:.1f}h{w + .3:.1f}v{h + .3:.1f}h-{w + .3:.1f}z")
            for x1, y1, x2, y2 in strokes.get(mark, []):
                lines.append(f"M{left + x1 * w:.1f} {top + y1 * h:.1f}L{left + x2 * w:.1f} {top + y2 * h:.1f}")
    return "".join(solid), "".join(lines)


def editor(lines: list[list[Span]], gutter: float, x: float, y: float, step: float, size: float, right: float) -> tuple[str, str, float]:
    """The code, typed line by line, with the line being typed lit up."""
    out, css, clock = [], [TYPE], 0.3
    for i, line in enumerate(lines):
        base = y + i * step
        out.append(text(str(i + 1), gutter, base, size, DIM, anchor="end"))
        if not line:
            continue
        style, done = typed(f"c{i}", length(line), clock)
        css.append(style + f".h{i}{{opacity:0;animation:lit {done - clock + .05:.2f}s steps(1) {clock:.2f}s}}")
        out.insert(0, f'<rect class="h{i}" x="{x - 8:g}" y="{base - step * .72:.1f}" width="{right - x + 8:g}" height="{step:g}" fill="{RAISED}"/>')
        out.append(f'<g class="c{i}">{code(line, x, base, size)}</g>')
        clock = done + 0.04
    last = lines[-1]
    out.append(f'<rect class="caret" x="{x + advance(size) * length(last) + 3:.1f}" y="{y + (len(lines) - 1) * step - size * .85:.1f}" width="2" height="{size * 1.15:.1f}" fill="{BLUE}"/>')
    css.append("@keyframes lit{0%,100%{opacity:1}}")
    return "".join(out), "".join(css), clock


def terminal(x: float, y: float, w: float, h: float, size: float) -> tuple[str, str]:
    """$ whoami, and the answer in very big letters."""
    solid, lines = name_blocks(x, y + 18, w, h)
    wide, high = w * len(BLOCKS[0]), h * len(BLOCKS)
    prompt: list[Span] = [("~", CYAN), (" $ ", GREEN)]
    style, done = typed("who", 6, 0.3, 0.06)
    after = y + 18 + high + 22
    css = (
        style
        + f".name{{animation:print .5s steps({len(BLOCKS)}) {done + .15:.2f}s both}}.flow{{animation:flow 7s linear infinite}}"
        + "@keyframes print{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 0 0)}}"
        + f"@keyframes flow{{to{{transform:translateX(-{wide:.0f}px)}}}}"
    )
    stops = "".join(f'<stop offset="{i / 8}" stop-color="{c}"/>' for i, c in enumerate([BLUE, PURPLE, PINK, ORANGE, BLUE, PURPLE, PINK, ORANGE, BLUE]))
    body = (
        f'<linearGradient id="rainbow">{stops}</linearGradient><clipPath id="blocks"><path d="{solid}"/></clipPath>'
        + code(prompt, x, y, size) + f'<g class="who">{text("whoami", x + advance(size) * 4, y, size, TEXT, bold=True)}</g>'
        + f'<g class="name"><path d="{lines}" stroke="{PURPLE}" stroke-opacity=".55" stroke-width="1.1" fill="none"/>'
        + f'<g clip-path="url(#blocks)"><rect class="flow" x="{x:g}" y="{y:g}" width="{wide * 2:.0f}" height="{high + 30:.0f}" fill="url(#rainbow)"/></g></g>'
        + code(prompt, x, after, size) + f'<rect class="caret" x="{x + advance(size) * 4:.1f}" y="{after - size * .85:.1f}" width="{advance(size):.1f}" height="{size * 1.1:.1f}" fill="{TEXT}"/>'
    )
    return body, css


def explorer(width: int, bottom: int) -> str:
    out = [f'<path d="M0 36H{width}V{bottom}H0z" fill="{DEEP}"/>', text("EXPLORER", 18, 60, 11.5, DIM)]
    for i, (depth, name, colour, mark) in enumerate(TREE):
        x, y = 18 + depth * 13, 86 + i * 24
        if mark == "*":
            out.append(f'<rect y="{y - 16}" width="{width}" height="24" fill="{RAISED}"/>')
        if mark in "v>" and mark:
            shape = "M0-3.5 4 1 8-3.5" if mark == "v" else "M2-5 6.500-1 2 3"
            out.append(f'<path transform="translate({x} {y - 3})" d="{shape}" fill="none" stroke="{SOFT}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>')
        else:
            out.append(f'<rect x="{x}" y="{y - 9}" width="8" height="10" rx="1.5" fill="{BLUE if name.endswith(".ts") else YELLOW if name.endswith("json") else DIM}"/>')
        out.append(text(name, x + 15, y, 12.8, colour))
    return "".join(out)


def tabs(x: float, names: list[str], right: float) -> str:
    out, at = [f'<path d="M{x} 36H{right}V68H{x}z" fill="{DEEP}"/>'], x
    for i, name in enumerate(names):
        wide = advance(13) * len(name) + 46
        if i == 0:
            out.append(f'<path d="M{at} 36h{wide:.1f}v32h-{wide:.1f}z" fill="{BACK}"/><path d="M{at} 36h{wide:.1f}v2h-{wide:.1f}z" fill="{BLUE}"/>')
        out.append(f'<rect x="{at + 14:.1f}" y="47" width="8" height="10" rx="1.5" fill="{BLUE if name.endswith(".ts") else YELLOW if name.endswith("json") else DIM}"/>')
        out.append(text(name, at + 29, 57, 13, TEXT if i == 0 else DIM))
        at += wide
    return "".join(out)


def status(width: int, y: int, right: str) -> str:
    branch = f'<g transform="translate(18 {y + 6})" fill="none" stroke="{DEEP}" stroke-width="1.6"><circle cx="3" cy="2.500" r="2"/><circle cx="3" cy="11.500" r="2"/><circle cx="10" cy="4" r="2"/><path d="M3 4.500v5M10 6c0 2.500-4 2-6.200 3.800"/></g>'
    return f'<path d="M0 {y}H{width}v26H0z" fill="{BLUE}"/>{branch}{text("main", 38, y + 17, 12.5, DEEP, bold=True)}{text("0 errors", 90, y + 17, 12.5, DEEP)}{text(right, width - 18, y + 17, 12.5, DEEP, anchor="end")}'


def minimap(x: float, y: float, lines: list[list[Span]]) -> str:
    out = []
    for i, line in enumerate(lines):
        at = x
        for value, colour, *_ in line:
            blank = len(value) - len(value.lstrip())
            wide = len(value.strip()) * 1.15
            if wide:
                out.append(f'<rect x="{at + blank * 1.15:.1f}" y="{y + i * 4:g}" width="{wide:.1f}" height="2" fill="{colour}" opacity=".6"/>')
            at += len(value) * 1.15
    return "".join(out)


def wide() -> str:
    side, right, split, bottom = 192, 828, 354, 526
    lines, typing, _ = editor(WIDE, side + 34, side + 52, 94, 22, 15, right)
    shell, printing = terminal(side + 22, split + 28, 11.6, 16, 14.5)
    body = (
        lines + explorer(side, bottom) + tabs(side, ["khaled.ts", "stack.json", "career.log"], right) + minimap(752, 84, WIDE)
        + f'<path d="M{side} {split}H{right}" stroke="{EDGE}"/>' + shell + status(right, bottom, "TypeScript")
    )
    return window(right, bottom + 26, "khaled-saiful-islam", body, typing + printing + BLINK, LABEL)


def phone() -> str:
    right, split, bottom = 412, 376, 540
    lines, typing, _ = editor(PHONE, 30, 44, 94, 21, 14, right)
    shell, printing = terminal(18, split + 26, 7.8, 14, 14)
    body = lines + tabs(0, ["khaled.ts", "stack.json"], right) + f'<path d="M0 {split}H{right}" stroke="{EDGE}"/>' + shell + status(right, bottom, "TypeScript")
    return window(right, bottom + 26, "khaled-saiful-islam", body, typing + printing + BLINK, LABEL)
