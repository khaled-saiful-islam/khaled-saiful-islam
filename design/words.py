"""The written parts of the page: headings, the introduction, links, a panel for each project, and work."""

from dataclasses import dataclass
from html import escape

from letters import CODE, STRONG, TITLE, advance, measure, prose, shapes, text
from picture import art
from theme import ACCENTS, BLUE, CYAN, GREEN, PURPLE, RAISED, SOFT, TEXT, YELLOW, panel, window

WIDE, PHONE = 828, 412
HEADINGS = {"projects": "My own projects", "work": "At work", "career": "Career", "tools": "What I work with"}
HELLO = "Hi, I'm Khaled."
ABOUT = [
    "I'm an AI Product Engineer at **YTL AI Labs**, building AI features for **ILMUchat**, Malaysia's homegrown AI assistant. "
    "Outside work I make my own AI products, from the first sketch to the server they run on. Two of them are live.",
    "I mostly build **tool-calling agents** and **RAG**, with prompt and context engineering, guardrails, and tests on the real model before anything ships.",
    "Behind that are **14 years** of software engineering and leading teams, for clients in Malaysia, Japan, Canada and the US.",
]
WORK = [
    ("Cikgu ILMU", GREEN, "An AI study assistant for Malaysian pupils and teachers. I work on the part that writes quizzes, flashcards, study guides and SPM practice papers from the national curriculum, in English, Malay and Chinese."),
    ("ILMUchat Slides and Posters", CYAN, "I built version 2, which goes from an idea to an outline to a finished deck, with themes, version history and editing by chat."),
    ("Starboard", YELLOW, "FrogAsia's AI teaching and learning tool. I led the team that built it, and it ran in schools."),
    ("Synergy and Bifrost", PURPLE, "The procurement platform used by most Sunway Group companies, and the server that connects it to other software."),
]
BOX = '<g fill="none" stroke="{c}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M17 3 30 9.500V24L17 31 4 24V9.500z"/><path d="M4 9.500 17 16l13-6.500M17 16v15M10.500 6.200l13 6.500"/></g>'
ROCKET = '<g fill="none" stroke="{c}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M17 2c6 5 8 11 7 19H10C9 13 11 7 17 2z"/><circle cx="17" cy="12" r="3"/><path d="M10 15l-5 6v5l6-3M24 15l5 6v5l-6-3M14 26l3 6 3-6"/></g>'


@dataclass(frozen=True)
class Project:
    key: str
    name: str
    about: str
    tools: tuple[str, ...]
    icon: str = ""  # a file in icons/
    drawn: str = ""  # or a drawing, 34 wide


PYTHON = ("Python", "FastAPI", "React", "PostgreSQL")
PROJECTS = [
    Project("mentora", "Mentora", "An AI tutor teaches live group lessons out loud, and each student's buddy grows as they learn. Several of its features were later adopted into Cikgu ILMU. About **3,000 automated tests**.", PYTHON, "mentora-mark"),
    Project("spendid", "Spendid", "Every figure in an answer comes from **your own records**, never from the model. Families share only when both people agree.", ("TypeScript", "Fastify", "LangChain", "React", "PostgreSQL", "Redis"), "spendid-mark"),
    Project("learnosaur", "Learnosaur", "Maths, English and Science for Cambridge Primary Years 1 to 6. The app checks every answer the AI writes, and **126 ready-made games** need no AI at all.", PYTHON, "learnosaur-mark"),
    Project("tailr", "Tailr", "Writes your CV, cover letter and interview prep only from your **real experience**, and checks every line against your profile. You always send the application yourself.", (*PYTHON, "Redis", "Playwright"), "tailr"),
    Project("pelita", "Pelita", "Move from OpenAI to Groq, Ollama or vLLM by editing **three lines** of settings. It tries the apps it makes in a real browser and sends what broke back to the model.", PYTHON, "pelita-mark"),
    Project("inventory", "Inventory Reservation", "Holds stock during a flash sale without overselling, using **one lock per product**. 109 tests, 100% coverage.", ("Python", "FastAPI"), drawn=BOX),
    Project("passenger", "Passenger Resource Management", "Decides who may use what on a ship to Mars, and **records every attempt**. 280 tests, 100% coverage.", ("Python", "FastAPI"), drawn=ROCKET),
]


def heading(words: str, dark: bool) -> str:
    """A section heading. It sits straight on GitHub's page, so there is one for each of GitHub's themes."""
    marks = 2 * advance(27) + 12
    drawing = text("##", 0, 30, 27, PURPLE if dark else "#8250df", style=CODE) + text(words, marks, 30, 30, TEXT if dark else "#1a1b26", style=TITLE)
    wide = int(marks + measure(words, 30, TITLE)) + 4
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {wide} 42" width="{wide}" height="42" role="img"><title>{words}</title><defs>{shapes(drawing)}</defs>{drawing}</svg>'


def chips(names: tuple[str, ...], x: float, y: float, right: float, colour: str) -> tuple[str, float]:
    """The tools of a project, in small boxes that wrap. Also gives the last line's y."""
    out, at = [], x
    for name in names:
        wide = measure(name, 13, CODE) + 18
        if at + wide > right and at > x:
            at, y = x, y + 32
        out.append(f'<rect x="{at:.1f}" y="{y}" width="{wide:.1f}" height="25" rx="7" fill="{RAISED}"/>{text(name, at + 9, y + 17, 13, colour)}')
        at += wide + 7
    return "".join(out), y


def project(item: Project, width: int) -> str:
    wide, colour = width == WIDE, ACCENTS[item.key]
    size, leading = (16.5, 24) if wide else (17.5, 25)
    mark = art(item.icon, 24, 21, 34, folder="icons") if item.icon else f'<g transform="translate(24 21)">{item.drawn.format(c=colour)}</g>'
    head = f'<path d="M0 0H5V999H0z" fill="{colour}"/>{mark}'
    left = 76 if wide else 24
    if wide:
        head += text(item.name, left, 45, 24, colour, style=TITLE)
        taken = sum(measure(name, 13, CODE) + 18 for name in item.tools) + 7 * (len(item.tools) - 1)
        tools, _ = chips(item.tools, width - 22 - taken, 25, width, SOFT)
        words, lines = prose(item.about, left, 76, width - left - 26, size, leading, SOFT, TEXT)
        height = int(76 + (lines - 1) * leading + 24)
    else:
        names = fold(item.name, width - 90, 23)
        head += "".join(text(line, 72, (45 if len(names) == 1 else 34) + i * 26, 23, colour, style=TITLE) for i, line in enumerate(names))
        top = 88 if len(names) == 1 else 97
        words, lines = prose(item.about, left, top, width - 2 * left, size, leading, SOFT, TEXT)
        tools, last = chips(item.tools, left, top + (lines - 1) * leading + 17, width - 20, SOFT)
        height = int(last + 25 + 22)
    return panel(width, height, head + words + tools, "", escape(f"{item.name}: {item.about.replace('**', '')} Built with {', '.join(item.tools)}."))


def fold(words: str, width: float, size: float) -> list[str]:
    lines = [""]
    for word in words.split():
        longer = f"{lines[-1]} {word}".strip()
        lines = [*lines[:-1], longer] if measure(longer, size, TITLE) <= width else [*lines, word]
    return lines


def about(width: int) -> str:
    wide = width == WIDE
    left, size, leading = (32, 18.5, 28) if wide else (24, 18, 26.5)
    out, y = [text(HELLO, left, 88, 36 if wide else 32, TEXT, style=TITLE)], 128.0
    for words in ABOUT:
        drawing, lines = prose(words, left, y, width - 2 * left, size, leading, SOFT, TEXT)
        out.append(drawing)
        y += lines * leading + 13
    return window(width, int(y - 13), "about.md", "".join(out), "", escape(" ".join([HELLO, *ABOUT]).replace("**", "")))


def work(width: int) -> str:
    wide = width == WIDE
    left, size, leading = (32, 17.5, 26) if wide else (24, 17.5, 25)
    out, y = [], 78.0
    for name, colour, words in WORK:
        out.append(text(name, left, y, 23, colour, style=TITLE))
        drawing, lines = prose(words, left, y + 29, width - 2 * left, size, leading, SOFT, TEXT)
        out.append(drawing)
        y += 29 + lines * leading + 22
    return window(width, int(y - 20), "work.md", "".join(out), "", escape(" ".join(f"{name}: {words}" for name, _, words in WORK)))


def button(words: str, icon: str, width: int = 272) -> str:
    """A link. The whole picture is wrapped in one on the page."""
    size = 18
    mark = art(icon, 0, 0, 24, folder="icons") if icon else f'<rect width="24" height="24" rx="5" fill="{BLUE}"/>{text("in", 12, 18, 17, "#14151f", style=TITLE, anchor="middle")}'
    whole = 24 + 11 + measure(words, size, STRONG)
    left = (width - whole) / 2
    return panel(width, 54, f'<g transform="translate({left:.1f} 15)">{mark}</g>{text(words, left + 35, 33.5, size, TEXT, style=STRONG)}', "", words)


def files() -> dict[str, str]:
    out = {
        "about.svg": about(WIDE), "about-phone.svg": about(PHONE), "work.svg": work(WIDE), "work-phone.svg": work(PHONE),
        "link-linkedin.svg": button("LinkedIn", ""), "link-mentora.svg": button("mentora.stream", "mentora-mark"),
        "link-spendid.svg": button("spendid.stream", "spendid-mark"),
    }
    for name, words in HEADINGS.items():
        out |= {f"heading-{name}.svg": heading(words, False), f"heading-{name}-dark.svg": heading(words, True)}
    for item in PROJECTS:
        out |= {f"project-{item.key}.svg": project(item, WIDE), f"project-{item.key}-phone.svg": project(item, PHONE)}
    return out
