"""The project cards: each is a terminal with a command, what it does, a moving scene, and its languages."""

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Callable

import scenes
from picture import art
from letters import READ, TITLE, code, measure, text
from theme import ACCENTS, DEEP, DIM, GREEN, SOFT, TEXT, window

WIDTH, HEIGHT = 412, 420
FACTS = json.loads((Path(__file__).parent / "facts.json").read_text())
LANGUAGES = {"Python": "#f2c744", "TypeScript": "#3178c6", "JavaScript": "#e8823a", "CSS": "#a371f7", "Shell": "#89e051", "Makefile": "#6d8f2c"}


@dataclass(frozen=True)
class Card:
    key: str
    title: str
    command: str
    lines: tuple[str, str]
    scene: Callable[[], scenes.Scene]
    icon: str = ""


CARDS = [
    Card("mentora", "Mentora", "open mentora.stream", ("Teachers turn their own files into", "quizzes, games and live lessons."), scenes.mentora, "mentora-mark"),
    Card("spendid", "Spendid", "open spendid.stream", ("Know what you can safely spend today.", "Just say what you spent."), scenes.spendid, "spendid-mark"),
    Card("learnosaur", "Learnosaur", "make up", ("Parents make practice games with AI,", "then share them with their children."), scenes.learnosaur, "learnosaur-mark"),
    Card("tailr", "Tailr", "make up", ("Finds jobs that match your CV, then", "prepares an application for each."), scenes.tailr, "tailr"),
    Card("pelita", "Pelita", "make up", ("An open-source chatbot for any model.", "It makes posters, slides and games."), scenes.pelita, "pelita-mark"),
    Card("inventory", "Inventory Reservation", "make load-test", ("500 people want the last one in stock.", "Exactly one of them gets it."), scenes.inventory),
]


def footer(key: str) -> str:
    """The language bar, like the one on a repository's page."""
    top = scenes.HEM
    shares = FACTS[key]["languages"]
    whole = sum(share for _, share in shares)
    out, at = [f'<path d="M0 {top}H{WIDTH}V{HEIGHT}H0z" fill="{DEEP}"/>'], 0.0
    for name, share in shares:
        wide = WIDTH * share / whole
        out.append(f'<rect x="{at:.1f}" y="{top}" width="{wide:.1f}" height="4" fill="{LANGUAGES[name]}"/>')
        at += wide
    x = 24.0
    for name, share in shares[:2]:
        words = f"{name} {share}%"
        out.append(f'<circle cx="{x + 4:.1f}" cy="{top + 27}" r="4.500" fill="{LANGUAGES[name]}"/>{text(words, x + 15, top + 31.5, 13.6, SOFT, style=READ)}')
        x += 15 + measure(words, 13.6, READ) + 16
    commits = f"{FACTS[key]['commits']} commits"
    out.append(text(commits, WIDTH - 22, top + 31.5, 13.6, DIM, style=READ, anchor="end"))
    return "".join(out)


def draw(card: Card) -> str:
    drawing, css = card.scene()
    accent = ACCENTS[card.key]
    folder = {"inventory": "inventory-reservation"}.get(card.key, card.key)
    left = 62 if card.icon else 24
    head = art(card.icon, 24, 74, 28, folder="icons") if card.icon else ""
    head += code([("$ ", GREEN), (card.command, TEXT)], 24, 61, 14)
    head += text(card.title, left, 98, 26, accent, style=TITLE)
    head += "".join(text(line, 24, 127 + i * 21, 16.2, SOFT, style=READ) for i, line in enumerate(card.lines))
    return window(WIDTH, HEIGHT, f"~/{folder}", drawing + footer(card.key) + head, css, f"{card.title}: {' '.join(card.lines)}", margin=4)


def all_cards() -> dict[str, str]:
    return {f"card-{card.key}.svg": draw(card) for card in CARDS}
