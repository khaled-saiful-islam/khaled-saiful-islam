"""Draws the banner and the tools panel as SVG, each in a wide and a phone version.

Text becomes outlines, so it looks the same on every device without loading a font.
Run it through build.sh.
"""

import re
from functools import lru_cache
from io import BytesIO
from pathlib import Path

import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

Command = tuple[str, tuple[float, ...]]

HERE = Path(__file__).parent
ASSETS = HERE.parent / "assets"
FONT = HERE / "fonts" / "BricolageGrotesque.ttf"

INK = "#17151f"
WHITE = "#ffffff"
SOFT = "#bdb8d0"

PURPLE, BLUE, GREEN = "#4a2dc2", "#2563eb", "#2f5a4f"
PAPER, AMBER, RED = "#f2f0ea", "#f59e0b", "#c9302c"

TOOLS = [
    ("python", "Python"), ("typescript", "TypeScript"), ("javascript", "JavaScript"), ("php", "PHP"),
    ("fastapi", "FastAPI"), ("nodedotjs", "Node.js"), ("fastify", "Fastify"), ("laravel", "Laravel"),
    ("react", "React"), ("nextdotjs", "Next.js"), ("tailwindcss", "Tailwind"), ("vite", "Vite"),
    ("claude", "Claude"), ("googlegemini", "Gemini"), ("langchain", "LangChain"), ("modelcontextprotocol", "MCP"),
    ("postgresql", "PostgreSQL"), ("redis", "Redis"), ("mysql", "MySQL"), ("mongodb", "MongoDB"),
    ("docker", "Docker"), ("githubactions", "Actions"), ("playwright", "Playwright"), ("cloudflare", "Cloudflare"),
]


@lru_cache
def load_font(weight: int, size: int) -> hb.Font:
    optical = max(12, min(96, size))
    font = instantiateVariableFont(TTFont(FONT), {"wght": weight, "wdth": 100, "opsz": optical})
    data = BytesIO()
    font.save(data)
    return hb.Font(hb.Face(data.getvalue()))


def text(
    value: str,
    x: float,
    y: float,
    size: float,
    *,
    weight: int = 500,
    fill: str = WHITE,
    tracking: float = 0.0,
    anchor: str = "start",
) -> str:
    """One line of text as a single outlined path."""
    font = load_font(weight, int(size))
    buffer = hb.Buffer()
    buffer.add_str(value)
    buffer.guess_segment_properties()
    hb.shape(font, buffer)
    scale = size / font.face.upem
    pieces, pen = [], 0.0
    for info, pos in zip(buffer.glyph_infos, buffer.glyph_positions):
        path = glyph_path(font, info.codepoint)
        if path:
            pieces.append(shift(path, x + pen, y, scale))
        pen += pos.x_advance * scale + tracking * size
    width = pen - tracking * size
    offset = {"start": 0, "middle": -width / 2, "end": -width}[anchor]
    move = f' transform="translate({offset:.2f} 0)"' if offset else ""
    return f'<path fill="{fill}"{move} d="{"".join(pieces)}"/>'


def glyph_path(font: hb.Font, glyph: int) -> list[Command]:
    commands = []
    draw = hb.DrawFuncs()
    draw.set_move_to_func(lambda x, y, c: c.append(("M", (x, y))))
    draw.set_line_to_func(lambda x, y, c: c.append(("L", (x, y))))
    draw.set_quadratic_to_func(lambda a, b, x, y, c: c.append(("Q", (a, b, x, y))))
    draw.set_cubic_to_func(lambda a, b, d, e, x, y, c: c.append(("C", (a, b, d, e, x, y))))
    draw.set_close_path_func(lambda c: c.append(("Z", ())))
    font.draw_glyph(glyph, draw, commands)
    return commands


def shift(commands: list[Command], dx: float, dy: float, scale: float) -> str:
    out = []
    for name, points in commands:
        numbers = [
            f"{dx + value * scale:.1f}" if i % 2 == 0 else f"{dy - value * scale:.1f}"
            for i, value in enumerate(points)
        ]
        out.append(name + " ".join(numbers))
    return "".join(out)


def nested(name: str, x: float, y: float, size: float, css: str) -> str:
    """A product's own icon, placed inside the banner."""
    source = re.sub(r"<!--.*?-->", "", (HERE / "icons" / f"{name}.svg").read_text(), flags=re.S)
    source = re.sub(r"<title>.*?</title>", "", source)
    view = re.search(r'viewBox="([^"]+)"', source).group(1)
    inner = re.search(r"<svg[^>]*>(.*)</svg>", source, re.S).group(1)
    return f'<g class="{css}"><svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{view}">{inner}</svg></g>'


STYLE = """
.k{transform-box:fill-box;transform-origin:center;animation:8s cubic-bezier(.3,0,.1,1) infinite}
.pop{animation-name:pop}.flip{animation-name:flip;animation-delay:.7s}
.rock{animation-name:rock;animation-delay:1.4s;transform-origin:50% 90%}
.slip{animation-name:slip;animation-delay:2.1s}.turn{animation-name:turn;animation-delay:2.8s}
.win{animation-name:win;animation-delay:3.5s}
@keyframes pop{0%,14%,100%{transform:none}6%{transform:scale(1.13)}}
@keyframes flip{0%,16%,100%{transform:none}8%{transform:scaleX(-1)}}
@keyframes rock{0%,18%,100%{transform:none}4%{transform:rotate(-11deg)}9%{transform:rotate(9deg)}14%{transform:rotate(-4deg)}}
@keyframes slip{0%,18%,100%{transform:none}7%{transform:translate(-3.5px,-2.5px)}}
@keyframes turn{0%{transform:none}16%,100%{transform:rotate(90deg)}}
@keyframes win{0%,20%,100%{transform:none}8%{transform:scale(1.7)}}
@media (prefers-reduced-motion:reduce){.k{animation:none}}
"""


def tiles(x: float, y: float, size: float) -> str:
    """The six projects as a 3 by 2 wall, in the same order as the cards."""
    pad, mark = size * 0.23, size * 0.54

    def at(col: int, row: int) -> tuple[float, float]:
        return x + col * size, y + row * size

    def ground(col: int, row: int, fill: str) -> str:
        gx, gy = at(col, row)
        return f'<rect x="{gx}" y="{gy}" width="{size + .5}" height="{size + .5}" fill="{fill}"/>'

    out = [
        ground(0, 0, PURPLE), ground(1, 0, BLUE), ground(2, 0, GREEN),
        ground(0, 1, PAPER), ground(1, 1, AMBER), ground(2, 1, RED),
    ]
    gx, gy = at(0, 0)
    out.append(nested("mentora-mark", gx + pad, gy + pad, mark, "k pop"))
    gx, gy = at(1, 0)
    out.append(nested("spendid-mark", gx + pad, gy + pad, mark, "k flip"))
    gx, gy = at(2, 0)
    out.append(nested("learnosaur-mark", gx + pad * 0.72, gy + pad * 0.72, size - pad * 1.44, "k rock"))

    gx, gy = at(0, 1)
    glyph = "M11 12h40v12H37v29H25V24H11z"
    s = mark / 44
    place = f"translate({gx + pad - 10 * s:.2f} {gy + pad - 11 * s:.2f}) scale({s:.3f})"
    out.append(
        f'<g transform="{place}" style="isolation:isolate"><path d="{glyph}" fill="#00838a"/>'
        f'<g style="mix-blend-mode:multiply" transform="translate(3.5 2.5)"><path class="k slip" d="{glyph}" fill="#ff48b0"/></g></g>'
    )
    gx, gy = at(1, 1)
    out.append(nested("pelita-mark", gx + pad, gy + pad, mark, "k turn"))

    gx, gy = at(2, 1)
    step = mark / 5
    for i in range(36):
        cx, cy = gx + pad + (i % 6) * step, gy + pad + (i // 6) * step
        if i == 21:
            winner = f'<circle class="k win" cx="{cx:.1f}" cy="{cy:.1f}" r="{size * .06:.1f}" fill="#ffd23f"/>'
        else:
            out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{size * .021:.1f}" fill="#fff" opacity=".6"/>')
    out.append(winner)
    return "".join(out)


def svg(width: int, height: int, title: str, body: str, style: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img">'
        f"<title>{title}</title><style>{style}</style>"
        f'<clipPath id="frame"><rect width="{width}" height="{height}" rx="22"/></clipPath>'
        f'<g clip-path="url(#frame)"><rect width="{width}" height="{height}" fill="{INK}"/>{body}</g></svg>'
    )


NAME = "Khaled Saiful Islam"
ROLE = "AI product engineer, Kuala Lumpur"


def banner_wide() -> str:
    size = 134
    left = 828 - size * 3
    body = [
        text("Khaled", 34, 92, 70, weight=800, tracking=-0.025),
        text("Saiful Islam", 34, 160, 70, weight=800, tracking=-0.025),
        text("AI product engineer in Kuala Lumpur.", 36, 207, 19, weight=500, fill=SOFT),
        text("I design, build and run my own products.", 36, 233, 19, weight=500, fill=SOFT),
        tiles(left, 0, size),
    ]
    return svg(828, 268, f"{NAME}. {ROLE}", "".join(body), STYLE)


def banner_phone() -> str:
    size = 412 / 3
    body = [
        tiles(0, 0, size),
        text("Khaled", 26, 350, 68, weight=800, tracking=-0.025),
        text("Saiful Islam", 26, 416, 68, weight=800, tracking=-0.025),
        text("AI product engineer in Kuala Lumpur.", 28, 457, 18.5, weight=500, fill=SOFT),
        text("I design, build and run my own products.", 28, 482, 18.5, weight=500, fill=SOFT),
    ]
    return svg(412, 516, f"{NAME}. {ROLE}", "".join(body), STYLE)


def tools(columns: int, width: int, cell_height: int, icon: int, label_size: float) -> str:
    cell = (width - 24) / columns
    rows = len(TOOLS) // columns
    body = []
    for i, (name, label) in enumerate(TOOLS):
        cx = 12 + (i % columns + 0.5) * cell
        top = 26 + (i // columns) * cell_height
        path = re.search(r' d="([^"]+)"', (HERE / "icons" / "tech" / f"{name}.svg").read_text()).group(1)
        scale = icon / 24
        body.append(f'<path fill="{WHITE}" transform="translate({cx - icon / 2:.1f} {top}) scale({scale:.3f})" d="{path}"/>')
        body.append(text(label, cx, top + icon + 24, label_size, weight=500, fill=SOFT, anchor="middle"))
    names = ", ".join(label for _, label in TOOLS)
    return svg(width, 26 + rows * cell_height, f"Tools: {names}", "".join(body))


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    files = {
        "banner.svg": banner_wide(),
        "banner-phone.svg": banner_phone(),
        "tools.svg": tools(8, 828, 96, 32, 15.5),
        "tools-phone.svg": tools(4, 412, 98, 34, 16.5),
    }
    for name, content in files.items():
        (ASSETS / name).write_text(content)
        print(f"{name}: {len(content) // 1024} KB")


if __name__ == "__main__":
    main()
