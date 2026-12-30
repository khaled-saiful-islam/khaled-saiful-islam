# How the profile page is drawn

Everything in `../assets` is an SVG drawn by the scripts here. There is no JavaScript, and nothing is loaded from other sites.

- **`theme.py`** holds the colours and the window frame, and **`letters.py`** draws the text.
- **`hero.py`** draws the code editor at the top.
- **`words.py`** draws the written parts.
- **`cards.py` and `scenes.py`** draw the project terminals.
- **`career.py`** draws the git graph, and **`keyboard.py`** the tools.
- **`facts.py`** counts commits and languages, and saves them in `facts.json`.

To update the numbers and redraw, run this next to clones of the projects. You need [uv](https://docs.astral.sh/uv/).

```bash
python3 facts.py
./build.sh
```

The typeface is [Recursive](https://www.recursive.design), under the SIL Open Font License. GitHub doesn't load fonts, so every letter is drawn as a shape. `fonts/cut.py` cuts the six styles used here. The tool icons are from [Simple Icons](https://simpleicons.org).
