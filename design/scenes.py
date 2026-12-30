"""One moving scene for each project card. Every scene is 412 wide and stands on the line at y = HEM.

A browser starts a picture when it scrolls into view, so a scene that builds something up starts part of
the way through its loop (OPEN). Nobody is met by an empty card.
"""

import math

from theme import BACK, BLUE, DIM, EDGE, GREEN, PINK, RAISED, SOFT, TEXT, YELLOW
from letters import TITLE, text
from picture import art, frames, photo

HEM = 372
OPEN = {"spendid": 5.2, "tailr": 4.4, "pelita": 6.2, "inventory": 2.8}  # seconds into the loop
Scene = tuple[str, str]  # the drawing, and its styles


def mentora() -> Scene:
    """The buddies jump up and hit the answer blocks, one after another."""
    names = ["kiko", "tompok", "ollie", "momo", "rimau"]
    blocks = [
        ("#ff8f8f", '<path d="M0-8 8.5 7h-17z"/>'),
        ("#7cc4ff", '<path d="M0-9 9 0 0 9-9 0z"/>'),
        ("#ffc93d", '<circle r="8"/>'),
        ("#3ddc97", '<rect x="-7.5" y="-7.5" width="15" height="15" rx="1.5"/>'),
        ("#ffa24d", '<path d="M0-10 2.9-3.2 10-2.6 4.6 2.2 6.3 9.2 0 5.4-6.3 9.2-4.6 2.2-10-2.6-2.9-3.2z"/>'),
    ]
    out, css = [], [
        ".hop,.hit,.spark{animation:hop 5s infinite}.hit{animation-name:hit}.spark{animation-name:spark;opacity:0}",
        ".earL,.armL,.earR,.armR{animation:flapL 5s infinite}.earR,.armR{animation-name:flapR}",
        frames("hop", {"0,24,100": "transform:none", "3": "transform:scale(1.08,.88)", "10": "transform:translateY(-34px) scale(.96,1.05)", "17": "transform:none", "19": "transform:scale(1.07,.92)"}),
        frames("hit", {"0,8,20,100": "transform:none", "11": "transform:translateY(-13px)"}),
        frames("spark", {"0,9": "opacity:0;transform:translateY(0) scale(.4)", "13": "opacity:1;transform:translateY(-24px) scale(1)", "24,100": "opacity:0;transform:translateY(-34px) scale(.8)"}),
        frames("flapL", {"0,3,20,100": "transform:none", "10": "transform:rotate(26deg)"}),
        frames("flapR", {"0,3,20,100": "transform:none", "10": "transform:rotate(-26deg)"}),
    ]
    for i, (name, (colour, shape)) in enumerate(zip(names, blocks)):
        middle = 50 + i * 78
        css.append(f".b{i} *,.b{i}{{animation-delay:{i * 0.42:.2f}s}}")
        out.append(
            f'<g class="b{i}"><g class="spark" style="transform-origin:{middle}px 200px"><path fill="#ffc23d" d="M{middle} 184c1.6 9 5 12.400 14 14-9 1.600-12.400 5-14 14-1.600-9-5-12.400-14-14 9-1.600 12.400-5 14-14z"/></g>'
            f'<g class="hit"><rect x="{middle - 21}" y="207" width="42" height="42" rx="9" fill="{RAISED}" stroke="{EDGE}" stroke-width="1.5"/>'
            f'<g transform="translate({middle} 228)" fill="{colour}">{shape}</g></g>'
            f'<g class="hop" style="transform-origin:{middle}px {HEM}px">{art(name, middle - 60, HEM - 112, 120)}</g></g>'
        )
    return "".join(out), "".join(css)


def spendid() -> Scene:
    """You say it, and each item is logged as you pause."""
    items = [("nasi lemak", "8.50"), ("grab", "12.00"), ("dinner with Sam", "40.00")]
    bars = []
    for i in range(44):
        tall = 6 + 26 * abs(math.sin(i * 0.9) * math.cos(i * 0.37 + 0.6))
        bars.append(f'<rect class="bar" style="animation-delay:{-(i * 0.137) % 1.1:.2f}s" x="{76 + i * 7}" y="{191 - tall / 2:.1f}" width="3.600" height="{tall:.1f}" rx="1.800"/>')
    rows, css = [], [
        ".bar{transform-box:fill-box;transform-origin:center;animation:talk 1.1s ease-in-out infinite alternate}",
        ".voice{animation:voice 9s infinite}.row,.sum{animation:9s infinite both}.sum{animation-name:sum}",
        f".voice,.row,.sum{{animation-delay:-{OPEN['spendid']}s}}",
        frames("talk", {"0": "transform:scaleY(.25)", "100": "transform:scaleY(1.150)"}),
        frames("voice", {"0,44": "opacity:1", "50,94": "opacity:.3", "100": "opacity:1"}),
        frames("sum", {"0,50": "opacity:0;transform:translateY(8px)", "56,95": "opacity:1;transform:none", "99,100": "opacity:0"}),
    ]
    for i, (what, amount) in enumerate(items):
        y, start = 254 + i * 31, 8 + i * 14
        css.append(f".r{i}{{animation-name:r{i}}}" + frames(f"r{i}", {f"0,{start}": "opacity:0;transform:translateX(-18px)", f"{start + 5},95": "opacity:1;transform:none", "99,100": "opacity:0"}))
        rows.append(f'<g class="row r{i}">{text(what, 52, y, 16, TEXT)}{text(amount, 360, y, 16, TEXT, bold=True, anchor="end")}</g>')
    mic = f'<circle cx="49" cy="191" r="17" fill="{BLUE}"/><path d="M49 181a4 4 0 0 1 4 4v6a4 4 0 0 1-8 0v-6a4 4 0 0 1 4-4zM41.500 191a7.500 7.500 0 0 0 15 0M49 198.500v3.500" fill="none" stroke="{BACK}" stroke-width="2.200" stroke-linecap="round"/>'
    total = f'<g class="sum"><path d="M52 328H360" stroke="{EDGE}"/>{text("RM 60.50", 360, 357, 23, BLUE, bold=True, anchor="end")}{text("logged", 52, 355, 16, TEXT)}</g>'
    return f'{mic}<g class="voice" fill="{BLUE}">{"".join(bars)}</g><path d="M32 {HEM}V240a14 14 0 0 1 14-14H366a14 14 0 0 1 14 14V{HEM}z" fill="{RAISED}"/>{"".join(rows)}{total}', "".join(css)


def neck_path(shoulder: tuple[float, float], head: tuple[float, float], scale: float) -> str:
    """The same curve as in the game (learnosaur, place.ts)."""
    (sx, sy), (hx, hy) = shoulder, head
    low = max(0.0, min(1.0, (hy - sy) / (260 * scale) + 0.75))
    reach, way, top = abs(hx - sx), math.copysign(1, hx - sx), min(sy, hy)
    spare = max(0.0, 330 * scale - math.hypot(reach, hy - sy))
    arch = min(spare * 0.8, 34)
    points = [
        sx + 14 * scale - way * arch * 0.3, top - (30 + reach * 0.1) * scale - arch,
        hx - (130 + (36 - 130) * low) * scale + way * arch * 0.35, hy - (6 + 164 * low) * scale - arch * 0.5,
        hx, hy,
    ]
    return f"M{sx:.1f} {sy:.1f}C{' '.join(f'{p:.1f}' for p in points)}"


def learnosaur() -> Scene:
    """53 rounds to 50, so the long-neck carries the egg there and lets go."""
    size, length = 0.5, "9s"
    body = (104, 262)
    shoulder = (body[0] + 146 * size, body[1] + 62 * size)
    nests = {"40": 262, "50": 358}
    # Where the egg hangs, and when (in parts of the loop)
    path = [(0, 306, 208), (0.08, 306, 208), (0.2, 262, 224), (0.32, 262, 224), (0.46, 356, 222), (0.56, 356, 222), (0.72, 356, 214), (0.86, 306, 208), (1, 306, 208)]
    times = ";".join(f"{t:g}" for t, *_ in path)
    ease = ";".join([".4 0 .2 1"] * (len(path) - 1))
    timing = f'dur="{length}" repeatCount="indefinite" calcMode="spline" keyTimes="{times}" keySplines="{ease}"'
    heads = [(x - 40 * size, y - 12 * size) for _, x, y in path]
    curves = ";".join(neck_path(shoulder, head, size) for head in heads)
    slides = ";".join(f"{x:g} {y:g}" for x, y in heads)
    first = neck_path(shoulder, heads[4], size)
    stripes = [("#45364f", 48, "", "round", 0), ("#c9634a", 48, "0 58 5 9 5 13", "butt", 0), ("#efc06a", 48, "0 65 5 20", "butt", 0), ("#efc3b3", 9, "0 45", "round", -39)]

    def neck(moving: bool) -> str:
        move = f'<animate attributeName="d" values="{curves}" {timing}/>' if moving else ""
        return "".join(
            f'<path d="{first}" fill="none" stroke="{c}" stroke-width="{w * size}" stroke-linecap="{cap}" '
            f'stroke-dasharray="{" ".join(str(float(d) * size) for d in dash.split())}" stroke-dashoffset="{shift * size}">{move}</path>'
            for c, w, dash, cap, shift in stripes
        )

    def head(name: str, css: str = "") -> str:
        return f'<g class="{css}">{art(name, -60 * size, -70 * size, 140 * size)}</g>'

    label = text("53", 50, 81, 34, "#21423d", style=TITLE, anchor="middle")
    egg = art("egg", -25, -5, 50).replace("<!--label-->", label)
    falling = (
        f'<g>{egg}<animateTransform attributeName="transform" type="translate" dur="{length}" repeatCount="indefinite" calcMode="spline" '
        f'keyTimes="0;.08;.2;.32;.46;.56;.62;.86;.861;1" keySplines="{";".join([".4 0 .2 1"] * 5 + [".5 0 1 .6"] + ["0 0 1 1"] * 3)}" '
        f'values="306 208;306 208;262 224;262 224;356 222;356 222;358 278;358 278;306 208;306 208"/>'
        f'<animate attributeName="opacity" dur="{length}" repeatCount="indefinite" keyTimes="0;.8;.84;.88;.93;1" values="1;1;0;0;1;1"/></g>'
    )
    bowls = "".join(
        f'<ellipse cx="{x}" cy="{321}" rx="38" ry="7" fill="#45364f"/>' for x in nests.values()
    )
    fronts = "".join(art("nest", x - 42, 311, 84) + text(label, x, 364, 18, "#fbf6ea", style=TITLE, anchor="middle") for label, x in nests.items())
    land = (
        '<path d="M0 166H412V372H0z" fill="#d5e4d8"/><circle cx="206" cy="292" r="54" fill="#f6dda0"/><path d="M0 306C90 262 180 274 250 296S370 306 412 278V372H0z" fill="#a9ccb8"/>'
        '<path d="M0 334C110 306 250 312 412 326V372H0z" fill="#2f5a4f"/>'
    )
    dino = art("long-body", body[0] - 180 * size, body[1], 380 * size)
    faces = head("long-head", "calm") + head("long-head-happy", "glad")
    moving = (
        f'<g class="moving">{neck(True)}<g>{faces}<animateTransform attributeName="transform" type="translate" values="{slides}" {timing}/></g>{bowls}{falling}</g>'
    )
    hx, hy = heads[4]
    still = f'<g class="still">{neck(False)}<g transform="translate({hx:g} {hy:g})">{head("long-head")}</g>{bowls}<g transform="translate(356 222)">{egg}</g></g>'
    css = (
        f".glad{{animation:glad {length} infinite;opacity:0}}.calm{{animation:calm {length} infinite}}.still{{display:none}}"
        + frames("glad", {"0,59": "opacity:0", "60,84": "opacity:1", "85,100": "opacity:0"})
        + frames("calm", {"0,59": "opacity:1", "60,84": "opacity:0", "85,100": "opacity:1"})
        + "@media (prefers-reduced-motion:reduce){.moving{display:none}.still{display:inline}}"
    )
    return land + dino + moving + still + fronts, css


def tailr() -> Scene:
    """A tape measures each job against your CV, and the best one is picked."""
    ink, pink, teal = "#1b1030", PINK, "#2ac3b4"
    jobs = [("Senior AI Engineer", 93), ("AI Engineer, GenAI Platform", 90), ("Generative AI Engineer", 89)]
    out = [f'<path d="M26 {HEM}V178h360V{HEM}z" fill="{RAISED}"/>']
    css = [
        ".tape,.score,.best{animation:8s cubic-bezier(.2,.8,.2,1) infinite both}.best{animation-name:best;transform-origin:44px 0}",
        f".tape,.score,.best{{animation-delay:-{OPEN['tailr']}s}}",
        frames("best", {"0,46": "transform:scaleX(0)", "54,95": "transform:none", "99,100": "transform:scaleX(0)"}),
    ]
    for i, (job, score) in enumerate(jobs):
        y = 204 + i * 58
        wide = 268 * score / 100
        start = 3 + i * 7
        css.append(
            f".t{i}{{animation-name:t{i};transform-origin:46px 0}}.s{i}{{animation-name:s{i}}}"
            + frames(f"t{i}", {f"0,{start}": "clip-path:inset(0 100% 0 0)", f"{start + 16},96": "clip-path:inset(0 0 0 0)", "100": "clip-path:inset(0 100% 0 0)"})
            + frames(f"s{i}", {f"0,{start + 12}": "opacity:0", f"{start + 17},96": "opacity:1", "100": "opacity:0"})
        )
        if i == 0:
            out.append(f'<path class="best" d="M46 {y + 8}H213" stroke="{YELLOW}" stroke-width="2.500"/>')
        ticks = "".join(f'<path d="M{46 + t * 6.7:.1f} {y + 12}v{11 if t % 5 == 0 else 6}"/>' for t in range(1, int(wide / 6.7) + 1))
        out.append(
            text(job, 46, y + 2, 15.5, TEXT, bold=i == 0)
            + f'<g class="tape t{i}"><rect x="48" y="{y + 14}" width="{wide:.0f}" height="20" fill="{teal}"/><rect x="46" y="{y + 12}" width="{wide:.0f}" height="20" fill="{pink}"/><g stroke="{ink}" stroke-width="1.300">{ticks}</g></g>'
            + f'<g class="score s{i}">{text(f"{score}%", 366, y + 29, 17, TEXT, bold=True, anchor="end")}</g>'
        )
    return "".join(out), "".join(css)


def pelita() -> Scene:
    """The lamp deals out things it has made, one at a time."""
    things = [("website", 26, 192, 214, 148, -5), ("app", 176, 190, 210, 145, 4), ("game", 62, 214, 214, 148, -2), ("poster", 254, 178, 130, 163, 6), ("slides", 38, 232, 226, 128, -4)]
    out, css = [], [f".deal{{animation:10s cubic-bezier(.2,1.1,.4,1) -{OPEN['pelita']}s infinite both}}"]
    for i, (name, x, y, w, h, turn) in enumerate(things):
        start = 2 + i * 11
        away = f"transform:translateY(230px) rotate({turn * 4}deg)"
        css.append(
            f".d{i}{{animation-name:d{i};transform-origin:{x + w / 2}px {y + h / 2}px}}"
            + frames(f"d{i}", {f"0,{start}": away, f"{start + 9},{92 + i}": f"transform:rotate({turn}deg)", "100": away})
        )
        out.append(
            f'<g class="deal d{i}"><rect x="{x - 4}" y="{y - 4}" width="{w + 8}" height="{h + 8}" rx="9" fill="{TEXT}"/>'
            f'<clipPath id="c{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/></clipPath><g clip-path="url(#c{i})">{photo("pelita-" + name, x, y, w, h)}</g></g>'
        )
    return f'<clipPath id="table"><rect y="150" width="412" height="{HEM - 150}"/></clipPath><g clip-path="url(#table)">{"".join(out)}</g>', "".join(css)


def inventory() -> Scene:
    """500 requests close in on the last item. One gets it."""
    columns, rows, rings = 25, 20, 12
    win = (16, 11)
    groups: list[list[str]] = [[] for _ in range(rings)]
    far = max(math.dist(win, (c, r * 0.72)) for c in (0, columns) for r in (0, rows))
    for c in range(columns):
        for r in range(rows):
            if (c, r) != win:
                ring = min(rings - 1, int(math.dist((win[0], win[1] * 0.72), (c, r * 0.72)) / far * rings))
                groups[ring].append(f"M{33 + c * 14.4:.1f} {172 + r * 8.2:.1f}h0")
    x, y = 33 + win[0] * 14.4, 172 + win[1] * 8.2
    css = [
        ".q{animation:rush 6s infinite both}.win{animation:win 6s infinite;transform-box:fill-box;transform-origin:center}.said{animation:said 6s infinite both}",
        f".win,.said{{animation-delay:-{OPEN['inventory']}s}}",
        frames("rush", {"0,26,100": "stroke-width:4.800px;stroke-opacity:.55", "8": "stroke-width:9px;stroke-opacity:1", "60,92": "stroke-width:4.800px;stroke-opacity:.28"}),
        frames("win", {"0,26,100": "transform:scale(.42)", "34": "transform:scale(1.700)", "42,92": "transform:scale(1.150)"}),
        frames("said", {"0,34,100": "opacity:0", "42,92": "opacity:1"}),
    ]
    dots = []
    for ring, group in enumerate(groups):
        delay = (rings - ring) * 0.11 - OPEN["inventory"]
        dots.append(f'<path class="q" style="animation-delay:{delay:.2f}s" d="{"".join(group)}"/>')
    said = f'<g class="said">{text("1 reserved", 27, 361, 16, YELLOW, bold=True)}{text("499 refused", 386, 361, 16, SOFT, anchor="end")}</g>'
    return f'<g stroke="{TEXT}" stroke-width="4.800" stroke-linecap="round" fill="none">{"".join(dots)}</g><circle class="win" cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{YELLOW}"/>{said}', "".join(css)
