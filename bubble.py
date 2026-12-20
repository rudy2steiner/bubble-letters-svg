"""Draw rounded, hollow block letters using a two-pass SVG stroke."""
import argparse
import string
from pathlib import Path

# Centerlines on a 6 by 10 grid, in alphabetical order.
GLYPHS = dict(zip(string.ascii_uppercase, (
    "M0 10L3 0 6 10M1.5 6H4.5",
    "M0 0V10H3C7 10 7 5 3 5H0 3C7 5 7 0 3 0Z",
    "M6 1Q0 -3 0 5T6 9",
    "M0 0V10H2Q6 10 6 5T2 0Z",
    "M6 0H0V10H6M0 5H5",
    "M6 0H0V10M0 5H5",
    "M6 1Q0 -3 0 5T6 9V6H4",
    "M0 0V10M6 0V10M0 5H6",
    "M1 0H5M3 0V10M1 10H5",
    "M6 0V7C6 11 0 11 0 7",
    "M0 0V10M6 0L0 5 6 10",
    "M0 0V10H6",
    "M0 10V0L3 6 6 0V10",
    "M0 10V0L6 10V0",
    "M3 0C-1 0 -1 10 3 10S7 0 3 0Z",
    "M0 10V0H3C7 0 7 5 3 5H0",
    "M3 0C-1 0 -1 10 3 10S7 0 3 0ZM4 8L6 10",
    "M0 10V0H3C7 0 7 5 3 5H0L6 10",
    "M6 1C1 -2 -3 3 3 5S5 12 0 9",
    "M0 0H6M3 0V10",
    "M0 0V7C0 11 6 11 6 7V0",
    "M0 0L3 10 6 0",
    "M0 0L1 10 3 4 5 10 6 0",
    "M0 0L6 10M6 0L0 10",
    "M0 0L3 5 6 0M3 5V10",
    "M0 0H6L0 10H6",
)))


def render(text, gap=2):
    if not text.isascii() or not text.strip() or any(
        c not in string.ascii_letters + " " for c in text
    ):
        raise ValueError("Use A-Z and spaces only.")
    if not isinstance(gap, int) or gap < 0:
        raise ValueError("Gap must be a nonnegative integer.")
    word = text.strip().upper()
    pitch = 9 + gap
    width = (len(word) - 1) * pitch + 13
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 18" '
        'fill="none" stroke-linejoin="round" stroke-linecap="round">',
        f'<title>{word}</title>',
    ]
    for i, letter in enumerate(word):
        if letter == " ":
            continue
        lines.append(f'<g transform="translate({4 + i * pitch} 4)">')
        for color, weight in (("#192538", 3), ("white", 2.3)):
            lines.append(f'<path d="{GLYPHS[letter]}" stroke="{color}" stroke-width="{weight}"/>')
        lines.append("</g>")
    return "\n".join(lines + ["</svg>"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("word")
    parser.add_argument("--gap", type=int, default=2)
    parser.add_argument("--out", type=Path, default=Path("letters.svg"))
    args = parser.parse_args()
    try:
        svg = render(args.word, args.gap)
    except ValueError as error:
        parser.error(str(error))
    with args.out.open("x", encoding="utf-8") as output:
        output.write(svg)
