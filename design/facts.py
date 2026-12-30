"""Collects the numbers on the page: commits and languages of each project. Writes facts.json."""

import json
import subprocess
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
OWNER = "khaled-saiful-islam"
PROJECTS = {
    "mentora": "mentora", "spendid": "spendid", "learnosaur": "learnosaur",
    "tailr": "tailr", "pelita": "pelita", "inventory": "inventory-reservation",
}


def git(repo: str, *words: str) -> str:
    return subprocess.run(["git", "-C", str(HERE.parent.parent / repo), *words], check=True, capture_output=True, text=True).stdout


def languages(repo: str) -> list[list]:
    """The three biggest languages, in whole percent."""
    with urllib.request.urlopen(f"https://api.github.com/repos/{OWNER}/{repo}/languages") as answer:
        sizes = json.load(answer)
    total = sum(sizes.values())
    shares = [[name, round(100 * size / total)] for name, size in sizes.items()]
    return [share for share in shares[:3] if share[1] >= 1]


def main() -> None:
    facts = {
        key: {"commits": int(git(repo, "rev-list", "--count", "origin/main")), "languages": languages(repo)}
        for key, repo in PROJECTS.items()
    }
    (HERE / "facts.json").write_text(json.dumps(facts, indent=2) + "\n")


if __name__ == "__main__":
    main()
