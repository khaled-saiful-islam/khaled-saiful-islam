"""Small helpers for putting drawings together."""

import base64
import re
from pathlib import Path

HERE = Path(__file__).parent


def art(name: str, x: float, y: float, width: float, *, folder: str = "art") -> str:
    """A drawing from art/ or icons/, at a place and a width."""
    source = re.sub(r"<!--(?!label).*?-->|<title>.*?</title>", "", (HERE / folder / f"{name}.svg").read_text(), flags=re.S)
    box = re.search(r'viewBox="([^"]+)"', source).group(1)
    inner = re.search(r"<svg[^>]*>(.*)</svg>", source, re.S).group(1)
    _, _, wide, high = map(float, box.split())
    return (
        f'<svg x="{x:g}" y="{y:g}" width="{width:g}" height="{width * high / wide:g}" viewBox="{box}" overflow="visible">{inner}</svg>'
    )


def photo(name: str, x: float, y: float, width: float, height: float) -> str:
    data = base64.b64encode((HERE / "shots" / f"{name}.webp").read_bytes()).decode()
    return (
        f'<image x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" preserveAspectRatio="xMidYMin slice" '
        f'href="data:image/webp;base64,{data}"/>'
    )


def frames(name: str, steps: dict[str, str]) -> str:
    """A CSS @keyframes rule. Keys are percentages: "0,100"."""
    body = "".join(f"{','.join(f'{at}%' for at in str(key).split(','))}{{{rule}}}" for key, rule in steps.items())
    return f"@keyframes {name}{{{body}}}"
