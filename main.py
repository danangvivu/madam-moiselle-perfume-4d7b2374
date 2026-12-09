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

No input, no network, no dependencies. Deterministic.
"""

import os

ENTRY = (
    "Madam Moiselle: T: orange 4 mandarin 3 bergamot 3 orange blossom 2. "
    "H: Turkish rose 3 jasmine 2 ylang-ylang 2 mimosa 1. "
    "B: patchouli 2 vetiver 2 vanilla 1 tonka 1 opoponax 1 white musk 1 "
    "drops in 30ml alcohol. Macerate 14 days; Elena shakes nightly till "
    "citrus soft. Patch-test"
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert text == text.strip() and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
