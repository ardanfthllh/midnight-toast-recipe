"""The Midnight Toast Recipe Contest — make.fun Mini entry.

The program writes one short toast recipe to /output/entry.txt. The
gate requires UTF-8 text of 1 to 600 characters, not only white space.

The recipe: Midnight Honey-Soy Butter Toast. One slice of bread and
exactly four ordinary pantry ingredients — butter, honey, soy sauce,
chilli flakes. The twist is the glaze: butter melted with honey and
a dash of soy sauce turns salty-sweet and glossy, brushed over hot
toast so it soaks in, with chilli flakes for a slow warm kick. No
special equipment, one pan or toaster, ready in about three minutes.
Quantities and order are spelled out so a first-time cook gets it
right the first time.
"""

import os
from pathlib import Path

# The midnight toast recipe. One slice of bread, 4 pantry ingredients.
ENTRY = (
    "Midnight Honey-Soy Butter Toast\n"
    "\n"
    "Toast 1 thick slice of bread until golden and crisp at the edges. "
    "Melt 1 tbsp butter, stir in 1 tsp honey and 1/2 tsp soy sauce until "
    "glossy. Brush generously over the hot toast so it soaks in. Finish "
    "with a pinch of chilli flakes. Salty, sweet, buttery, with a slow "
    "warm kick — eat it standing in the kitchen, straight off the board."
)


def output_path() -> Path:
    """Where the entry goes: the grader's /output mount, or ./output locally."""
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return preferred / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry is {len(text)} chars, must be 1-600"
    assert text.strip(), "entry must not be only whitespace"
    target = output_path()
    target.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars to {target}")
    print(text)


if __name__ == "__main__":
    main()
