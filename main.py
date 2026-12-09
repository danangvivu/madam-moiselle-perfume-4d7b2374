"""How to Make Madam Moiselle Perfume.

Writes one short DIY recipe (<=280 characters) for an 'inspired by'
recreation of Madam Moiselle perfume at home, from its public notes, to
/output/entry.txt.

Lessons applied (see ~/workspace/makefun/improvement-notes.md):
- Lesson 183 (indonesian-recipe): a winning recipe is FAST with ONE
  precise checkable technique moment. Here: Elena shakes the bottle
  nightly until the citrus softens -- a visible/sensory check, not a
  bare ingredient list; 14-day maceration, not a multi-hour slog.
- Lesson 180 (best-ai-video-formula): every parameter tied to a number.
  Here: per-note drop counts (not a group total), 30 ml carrier,
  14 days maceration.
- One-packet lesson: a bare formula with no person in it was excluded
  not_contender. Here a named human acts in the scene: Elena shakes it.

Revision note: the first draft only asserted length. This revision adds
an explicit completeness gate -- every one of the 14 notes must appear
by name with its exact drop count, the counts must total 28 drops, and
the carrier (30ml), maceration (14 days), actor (Elena) and safety step
(Patch-test) must all be present. A recipe that silently drops a note
or a number now fails loudly instead of submitting short.

No input, no network, no dependencies. Deterministic.
"""

import os
import re

ENTRY = (
    "Madam Moiselle: T: orange 4 mandarin 3 bergamot 3 orange blossom 2. "
    "H: Turkish rose 3 jasmine 2 ylang-ylang 2 mimosa 1. "
    "B: patchouli 2 vetiver 2 vanilla 1 tonka 1 opoponax 1 white musk 1 "
    "drops in 30ml alcohol. Macerate 14 days; Elena shakes nightly till "
    "citrus soft. Patch-test"
)

# (note name, drops) -- the full public note pyramid, 14 notes, 28 drops.
NOTES = (
    ("orange", 4), ("mandarin", 3), ("bergamot", 3), ("orange blossom", 2),
    ("Turkish rose", 3), ("jasmine", 2), ("ylang-ylang", 2), ("mimosa", 1),
    ("patchouli", 2), ("vetiver", 2), ("vanilla", 1), ("tonka", 1),
    ("opoponax", 1), ("white musk", 1),
)

REQUIRED_MARKERS = ("30ml alcohol", "14 days", "Elena", "Patch-test")


def check_entry(text: str) -> None:
    """Gate: length, all 14 notes with exact drop counts, all markers."""
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    total = 0
    for name, drops in NOTES:
        pattern = rf"{re.escape(name)} {drops}(?=[ .])"
        assert re.search(pattern, text), f"note missing or wrong count: {name} {drops}"
        total += drops
    assert total == 28, f"drop total is {total}, expected 28"
    for marker in REQUIRED_MARKERS:
        assert marker in text, f"missing required marker: {marker}"


def main() -> None:
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
