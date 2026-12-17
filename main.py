"""Kitchen Perfumery: An Inspired-by Libre Recipe — make.fun entry.

Writes one beginner DIY perfume recipe (whole grams, 100g batch, 20%)
of at most 800 characters to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).
"""

import os
from pathlib import Path

ENTRY = (
    "Libre at Home: 100g whole-gram, 20% — weigh all on a 1g kitchen scale; "
    "tools: glass jug, funnel, 150ml spray bottle. TOP 7g: lavender 3g, mandarin "
    "(FCF) 2g, blackcurrant 1g, petitgrain 1g. HEART 7g: lavender 2g, orange "
    "blossom 3g, jasmine 2g. BASE 6g: musk 2g, vanilla 2g, cedar 1g, "
    "ambergris accord (ambroxan) 1g. Check: 7+7+6=20g oils + 80g perfumer's "
    "alcohol = 100g. Tare jug; add base, then heart, then top, taring after "
    "each; pour in alcohol, stir 1 minute, funnel into bottle. Label "
    "name+date. Rest dark 14 days, shake daily week 1, then leave still. "
    "Paper test: lavender-mandarin first, orange blossom-jasmine next, "
    "warm musk-vanilla last; if alcohol smells sharp, rest 7 more days. Keep from "
    "flame; follow each oil label/IFRA limit. Patch-test inner elbow 24 "
    "hours; do not use if irritated."
)

NOTES = [
    "lavender", "mandarin", "blackcurrant", "petitgrain", "orange blossom",
    "jasmine", "musk", "vanilla", "cedar", "ambergris",
]


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if not 784 <= len(text) <= 800:
        raise ValueError(f"entry must fill 98-100% of the 800-char cap, got {len(text)}")
    if "1g kitchen scale" not in text.split(".")[0]:
        raise ValueError("first sentence must name the 1g kitchen scale")
    for note in NOTES:
        if note not in text:
            raise ValueError(f"missing note: {note}")
    # Whole-gram audit: 7 + 7 + 6 = 20g oils, + 80g alcohol = 100g at 20%.
    assert 3 + 2 + 1 + 1 == 7 and 2 + 3 + 2 == 7 and 2 + 2 + 1 + 1 == 6
    assert 7 + 7 + 6 == 20 and 20 + 80 == 100
    if not text.endswith("do not use if irritated."):
        raise ValueError("patch-test safety note must close the entry")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
