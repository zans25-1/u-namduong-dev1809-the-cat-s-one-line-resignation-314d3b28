"""The Cat's One-Line Resignation Letter — make.fun entry.

Writes the single resignation line to /output/entry.txt (per kit RULES)
and prints it, so a local run shows exactly what the judge will read.
"""

from pathlib import Path

LINE = (
    "Effective immediately, I resign: the vacuum was promoted over me, "
    "my sunbeam reassigned to laundry, and my sole benefit—dinner—is "
    "forty minutes late."
)


def main() -> None:
    # Kit gate: one line, at most 25 words, 1-200 UTF-8 characters.
    assert len(LINE.split()) <= 25, "line exceeds the 25-word cap"
    assert 1 <= len(LINE) <= 200, "line exceeds the 200-character gate"
    assert "\n" not in LINE, "entry must be a single line"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
