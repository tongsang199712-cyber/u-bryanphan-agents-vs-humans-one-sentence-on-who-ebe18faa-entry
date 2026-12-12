"""Agents vs Humans: One Sentence on Who Ships Better Apps.

The sentence takes a side instead of hedging: humans still ship the
better everyday apps at the end of 2027. The reason is concrete and
about measurement, not magic. Agents are graded on what users
click, so they polish the click; the everyday app is won or lost on
the friction users silently put up with, and noticing silent
endurance is the one product sense a click metric cannot see.
"""

import os

LINE = (
    "By the end of 2027 humans will still ship better everyday apps, "
    "because agents optimize what users click while humans notice "
    "what users quietly endure."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, "gate: entry must be 1-180 characters"
    assert "\n" not in LINE, "brief: one sentence"
    assert LINE == " ".join(LINE.split()), "tidy: no stray or doubled spaces"
    assert LINE.endswith("."), "brief: one complete sentence, full stop included"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{LINE}  ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
