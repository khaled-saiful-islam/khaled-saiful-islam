"""The tools as a keyboard. It plays chords: each product presses the keys it is built with."""

import re
from pathlib import Path

from letters import BOLD, READ, STRONG, code, prose, text
from picture import frames
from theme import BACK, CYAN, DEEP, EDGE, GREEN, SOFT, TEXT, window

HERE = Path(__file__).parent
CAP, SIDE, INK = "#2b3050", "#10111a", "#d5dcff"

KEYS = [
    ("python", "Python"), ("typescript", "TypeScript"), ("javascript", "JavaScript"), ("php", "PHP"),
    ("fastapi", "FastAPI"), ("nodedotjs", "Node.js"), ("fastify", "Fastify"), ("laravel", "Laravel"),
    ("react", "React"), ("nextdotjs", "Next.js"), ("tailwindcss", "Tailwind"), ("vite", "Vite"),
    ("claude", "Claude"), ("googlegemini", "Gemini"), ("langchain", "LangChain"), ("modelcontextprotocol", "MCP"),
    ("postgresql", "PostgreSQL"), ("redis", "Redis"), ("mysql", "MySQL"), ("mongodb", "MongoDB"),
    ("docker", "Docker"), ("githubactions", "Actions"), ("playwright", "Playwright"), ("cloudflare", "Cloudflare"),
]
CHORDS = [
    ("Mentora", "#bb9af7", ["Python", "FastAPI", "TypeScript", "React", "Tailwind", "Vite", "PostgreSQL", "Docker", "Playwright", "Cloudflare"]),
    ("Spendid", "#7aa2f7", ["TypeScript", "Node.js", "Fastify", "React", "Tailwind", "Vite", "LangChain", "PostgreSQL", "Redis", "Docker", "Actions", "Playwright", "Cloudflare"]),
    ("Learnosaur", "#9ece6a", ["Python", "FastAPI", "TypeScript", "React", "Tailwind", "Vite", "PostgreSQL", "Docker", "Playwright"]),
    ("Tailr", "#ff7ac6", ["Python", "FastAPI", "TypeScript", "React", "Tailwind", "Vite", "PostgreSQL", "Redis", "Docker", "Playwright"]),
    ("Pelita", "#ff9e64", ["Python", "FastAPI", "TypeScript", "React", "Tailwind", "Vite", "MCP", "PostgreSQL", "Docker", "Playwright"]),
    ("Cikgu ILMU", "#7dcfff", ["Python", "FastAPI", "TypeScript", "React", "Next.js"]),
    ("Starboard", "#f7768e", ["PHP", "Laravel", "JavaScript", "React", "MySQL"]),
    ("Synergy", "#e9bd6c", ["PHP", "Laravel", "JavaScript", "MySQL", "MongoDB"]),
]
ALSO = "I also use **ILMU**, **GPT**, **Llama**, **vLLM**, **Langfuse**, **pgvector** and **Pinecone**."
BEAT = 2.0  # seconds for each chord


def icon(name: str) -> str:
    return re.search(r' d="([^"]+)"', (HERE / "icons" / "tech" / f"{name}.svg").read_text()).group(1)


def moves(label: str, index: int) -> str:
    """When this key goes down, and in whose colour."""
    slot = 100 / len(CHORDS)
    press, light, mark = {}, {}, {}
    for n, (_, colour, tools) in enumerate(CHORDS):
        start = n * slot
        if label not in tools:
            continue
        strum = tools.index(label) * 0.22
        at = [f"{start + d:.2f}" for d in (0.6 + strum, 1.6 + strum, slot - 1.6, slot - 0.4)]
        for steps, up, down in ((press, "transform:none", "transform:translateY(6px)"), (light, f"fill:{CAP}", f"fill:{colour}"), (mark, f"fill:{INK}", f"fill:{BACK}")):
            steps[at[0]], steps[at[1]], steps[at[2]], steps[at[3]] = up, down, down, up
    if not press:
        return ""
    ends = {"0,100": "transform:none"}, {"0,100": f"fill:{CAP}"}, {"0,100": f"fill:{INK}"}
    names = f"p{index}", f"l{index}", f"m{index}"
    out = "".join(frames(name, {**end, **steps}) for name, end, steps in zip(names, ends, (press, light, mark)))
    return out + f".k{index} .top{{animation-name:p{index}}}.k{index} .cap{{animation-name:l{index}}}.k{index} .ink>*{{animation-name:m{index}}}"


def key(index: int, x: float, y: float, wide: float, high: float) -> str:
    name, label = KEYS[index]
    size = 28
    middle = x + wide / 2
    return (
        f'<g class="k{index}"><rect x="{x:g}" y="{y + 9:g}" width="{wide:g}" height="{high - 9:g}" rx="13" fill="{SIDE}" stroke="{EDGE}"/>'
        f'<g class="top"><rect class="cap" x="{x:g}" y="{y:g}" width="{wide:g}" height="{high - 9:g}" rx="13" fill="{CAP}"/>'
        f'<g class="ink"><path fill="{INK}" transform="translate({middle - size / 2:g} {y + 11:g}) scale({size / 24:.3f})" d="{icon(name)}"/>'
        f'{text(label, middle, y + high - 21, 14, INK, style=STRONG, anchor="middle")}</g></g></g>'
    )


def board(width: int, columns: int, wide: float, high: float, gap: float, shift: float, phone: bool) -> str:
    total = BEAT * len(CHORDS)
    slot = 100 / len(CHORDS)
    rows = len(KEYS) // columns
    left = (width - columns * wide - (columns - 1) * gap - shift * (rows - 1)) / 2
    top = 96
    under = top + rows * (high + gap) + 26
    also, lines = prose(ALSO, left, under, width - 2 * left, 17, 25, SOFT, TEXT)
    height = int(under + lines * 25 + 3)
    css = [
        f".top,.cap,.ink>*,.now{{animation-duration:{total:g}s;animation-iteration-count:infinite;animation-timing-function:ease-out}}",
        "@media (prefers-reduced-motion:reduce){.n0{opacity:1!important}}",
    ]
    keys = [key(i, left + (i % columns) * (wide + gap) + shift * (i // columns), top + (i // columns) * (high + gap), wide, high) for i in range(len(KEYS))]
    css += [moves(label, i) for i, (_, label) in enumerate(KEYS)]
    screen = []
    for n, (name, colour, tools) in enumerate(CHORDS):
        a, b = n * slot, (n + 1) * slot
        css.append(f".n{n}{{animation-name:n{n}}}" + frames(f"n{n}", {f"0,{a:.2f}": "opacity:0", f"{a + 1:.2f},{b - 0.8:.2f}": "opacity:1", f"{b - 0.1:.2f},100": "opacity:0"}))
        shown = code([("~", CYAN), (" $ ", GREEN), ("stack ", TEXT)], left, 68, 15)
        shown += text(name.lower(), left + 90, 68, 15, colour, style=BOLD)
        shown += text(f"{len(tools)} tools", width - left, 68, 15.5, SOFT, style=READ, anchor="end")
        screen.append(f'<g class="now n{n}" opacity="0">{shown}</g>')
    names = ", ".join(label for _, label in KEYS)
    return window(width, height, "stack.json", "".join(screen) + "".join(keys) + also, "".join(css), f"Tools: {names}")


def wide() -> str:
    return board(828, 8, 88, 82, 8, 6, False)


def phone() -> str:
    return board(412, 4, 88, 82, 8, 0, True)
