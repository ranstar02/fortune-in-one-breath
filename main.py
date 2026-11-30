"""Fortune in One Breath — make.fun entry.

Writes one fortune-cookie line to /output/entry.txt (or ./output/entry.txt
as a fallback). The line is a single sentence of wisdom for a person living
in 2026: it speaks to the attention economy without naming a phone or a
feed, and its quiet rhythm ("today ... quietly becoming") makes it easy to
remember. The program self-checks the competition gate (UTF-8 text of 1-80
characters, not only whitespace) before writing.

Standard library only, fully deterministic, no network, no random.
"""

import os

LINE = "What you give your attention to today is quietly becoming your life."


def main() -> None:
    """Write LINE to /output/entry.txt, asserting the 1-80 character gate."""
    assert 1 <= len(LINE) <= 80, f"line must be 1-80 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    try:
        target = "/output/entry.txt"
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Sandbox without a writable /output: fall back to a local one.
        target = "./output/entry.txt"
        os.makedirs("./output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
