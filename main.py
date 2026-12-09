"""15ml, 21 Days Dark — one text for make.fun bounty u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.

Standard library only. Fully deterministic: the same bytes on every run.
All public notes in top/heart/base proportions, maceration step and safety
notes inside 280 chars; original inspired-by recipe, not the proprietary
formula.
"""

import os
from pathlib import Path

LINE = "15ml EDP: 3ml oils (top 20% orange/mandarin/bergamot/orange blossom; heart 35% Turkish rose/jasmine/ylang/mimosa; base 45% patchouli/white musk/vanilla/vetiver/tonka/opoponax) + 12ml perfumer's alcohol; rest dark 21 days, shake daily; patch-test, avoid sun/eyes."
MAX_CHARS = 280


def validate(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"text is {len(text)} characters, must be 1-{MAX_CHARS}")
    if not any(not c.isspace() for c in text):
        raise ValueError("text must contain a non-whitespace character")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")


def main() -> None:
    validate(LINE)
    # Gate-checked above; write exactly LINE, with no trailing newline.
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the text")


if __name__ == "__main__":
    main()
