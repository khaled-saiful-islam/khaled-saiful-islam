"""The look of the page: an editor's colours, and windows to put things in."""

from letters import shapes, text

BACK, DEEP, RAISED, EDGE = "#1a1b26", "#14151f", "#262a40", "#343a56"
TEXT, SOFT, DIM = "#d5dcff", "#a9b3dc", "#7680a8"
BLUE, CYAN, GREEN, PURPLE = "#7aa2f7", "#7dcfff", "#9ece6a", "#bb9af7"
ORANGE, YELLOW, RED, PINK = "#ff9e64", "#e9bd6c", "#f7768e", "#ff7ac6"

ACCENTS = {
    "mentora": PURPLE, "spendid": BLUE, "learnosaur": GREEN, "tailr": PINK, "pelita": ORANGE, "inventory": RED, "passenger": CYAN,
}


def panel(width: int, height: int, drawing: str, css: str, label: str, *, margin: int = 0) -> str:
    """A finished picture: a rounded dark box, and the letters it needs."""
    wide, high = width + 2 * margin, height + 2 * margin
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-margin} {-margin} {wide} {high}" width="{wide}" height="{high}" role="img">
<title>{label}</title>
<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs>{shapes(drawing)}<clipPath id="frame"><rect width="{width}" height="{height}" rx="12"/></clipPath></defs>
<g clip-path="url(#frame)"><rect width="{width}" height="{height}" fill="{BACK}"/>{drawing}</g>
<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="11.5" fill="none" stroke="{EDGE}"/>
</svg>"""


def window(width: int, height: int, title: str, body: str, css: str, label: str, *, margin: int = 0) -> str:
    """A panel with a title bar."""
    dots = "".join(f'<circle cx="{22 + i * 20}" cy="18" r="6" fill="{c}"/>' for i, c in enumerate((RED, YELLOW, GREEN)))
    bar = f'<path d="M0 0H{width}V36H0z" fill="{DEEP}"/>{dots}{text(title, width / 2, 23, 13.5, SOFT, anchor="middle")}'
    return panel(width, height, f"{body}{bar}", css, label, margin=margin)


def typed(name: str, characters: int, start: float, speed: float = 0.011) -> tuple[str, float]:
    """Styles that type a line out. Also gives the time it's done."""
    lasts = max(0.05, characters * speed)
    return f".{name}{{animation:type {lasts / .7:.2f}s steps({max(1, characters)}) {start:.2f}s both}}", start + lasts


# The line is fully open at 70%, well before the end: some browsers skip drawing an animation's very last step.
TYPE = "@keyframes type{from{clip-path:inset(-4px 100% -6px 0)}70%,to{clip-path:inset(-4px -20px -6px 0)}}"
BLINK = ".caret{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%{opacity:0}}"
