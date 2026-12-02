#!/usr/bin/env python3
"""The Worst Excuse for Replying k: one line, 280 characters or fewer.

Writes one original excuse for replying "k" to a three-paragraph message
to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``). Python 3.13
standard library only; no network, no randomness, deterministic output.

Draft line: I had a beautiful three-paragraph reply ready, and then the
cat walked across the keyboard, deleted all of it, and sent k — and the
closer admits the cat's edit was tighter, which is the joke: the cat
edited my feelings down to one letter and did a better job than I would
have. Concrete scene (cat crossing the keyboard), specific detail (the
whole reply deleted), punchline twist (her edit was tighter).

Revision 2: v1 was solid but soft in the middle — "sat on the keyboard"
is a static image and "left only the k" is passive, so the cat feels
like furniture rather than the culprit. "Walked across the keyboard"
puts the cat in motion doing the damage, "sent k" makes the cat the
one who actually replied, and "her edit was tighter" sharpens the
closer by casting the cat as an editor who improved the draft. Same
scene, same joke, but every verb now works and the punchline lands
harder in fewer words.
"""

import os

LINE = (
    "I wrote you a beautiful three-paragraph reply, then my cat walked "
    "across the keyboard, deleted all of it, and sent k — honestly, "
    "her edit was tighter."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    assert "\n" not in text, "entry must be one line"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
